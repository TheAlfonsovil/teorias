"""Born-Oppenheimer UHF screen of the neutral charge-two defect b_M."""

import csv
import sys
from itertools import product

import numpy as np
from scipy.linalg import eigh
from scipy.special import erf

H_EXPONENTS = (0.16885540, 0.62391373, 3.42525091)
HE_EXPONENTS = (0.16885540, 0.62391373, 3.42525091, 9.0, 0.075)
OVERLAP_CUTOFF = 1e-9


def boys0(t):
    z = np.sqrt(np.maximum(t, 0.0))
    return np.divide(
        np.sqrt(np.pi) * erf(z) / 2, z, out=np.ones_like(z), where=z != 0
    )


def integrals(basis, nuclei):
    exponents = np.asarray([a for _, a in basis])
    centers = np.asarray([x for x, _ in basis])

    p = exponents[:, None] + exponents
    mu = exponents[:, None] * exponents / p
    d2 = (centers[:, None] - centers) ** 2
    product_centers = (
        exponents[:, None] * centers[:, None] + exponents * centers
    ) / p
    norm = (2 * exponents / np.pi) ** 0.75
    pair_weight = norm[:, None] * norm * np.exp(-mu * d2)
    overlap = pair_weight * (np.pi / p) ** 1.5
    kinetic = overlap * mu * (3 - 2 * mu * d2)

    attraction = np.zeros_like(overlap)
    normalized_nuclei = [
        (item[0], item[1], item[2] if len(item) > 2 else 0.0)
        for item in nuclei
    ]
    for charge, center, width in normalized_nuclei:
        fraction = np.ones_like(p) if width == 0 else 1 / (1 + p * width**2)
        attraction += charge * pair_weight * (2 * np.pi / p) * boys0(
            p * fraction * (product_centers - center) ** 2
        ) * np.sqrt(fraction)
    one_body = kinetic - attraction

    pp = p[:, :, None, None]
    qq = p[None, None, :, :]
    pair_sum = pp + qq
    pair_distance = product_centers[:, :, None, None] - product_centers[None, None, :, :]
    eri = (
        2 * np.pi**2.5 * pair_weight[:, :, None, None]
        * pair_weight[None, None, :, :]
        / (pp * qq * np.sqrt(pair_sum))
        * boys0(pp * qq / pair_sum * pair_distance**2)
    )
    nuclear_repulsion = 0.0
    for i, (z1, x1, width1) in enumerate(normalized_nuclei):
        for z2, x2, width2 in normalized_nuclei[i + 1:]:
            combined = np.sqrt(width1**2 + width2**2)
            distance = abs(x1 - x2)
            if combined == 0:
                nuclear_repulsion += z1 * z2 / distance
            elif distance == 0:
                nuclear_repulsion += z1 * z2 * 2 / (np.sqrt(np.pi) * combined)
            else:
                nuclear_repulsion += z1 * z2 * erf(distance / combined) / distance

    values, vectors = eigh(overlap)
    keep = values > OVERLAP_CUTOFF
    if keep.sum() < 2:
        raise ArithmeticError("Overlap matrix lost too much rank")
    transform = vectors[:, keep] / np.sqrt(values[keep])
    h = transform.T @ one_body @ transform
    g = np.einsum(
        "ia,jb,kc,ld,ijkl->abcd", transform, transform, transform, transform,
        eri, optimize=True,
    )
    np.testing.assert_allclose(transform.T @ overlap @ transform,
                               np.eye(keep.sum()), atol=2e-8)
    return h, g, nuclear_repulsion, int(keep.sum()), float(values[0])


def build_fock(h, g, pa, pb):
    total = pa + pb
    coulomb = np.einsum("ls,mnls->mn", total, g, optimize=True)
    fa = h + coulomb - np.einsum("ls,mlns->mn", pa, g, optimize=True)
    fb = h + coulomb - np.einsum("ls,mlns->mn", pb, g, optimize=True)
    return fa, fb


def energy(h, g, nuclear, pa, pb):
    fa, fb = build_fock(h, g, pa, pb)
    return nuclear + 0.5 * (np.sum(pa * (h + fa)) + np.sum(pb * (h + fb)))


def occupied_density(fock, count):
    _, vectors = eigh(fock)
    occupied = vectors[:, :count]
    return occupied @ occupied.T


def diis_extrapolate(focks, residuals):
    count = len(focks)
    matrix = np.empty((count + 1, count + 1))
    matrix[:count, :count] = np.asarray([
        [np.vdot(a, b).real for b in residuals] for a in residuals
    ])
    matrix[:count, :count] += np.eye(count) * 1e-12
    matrix[count, :count] = -1
    matrix[:count, count] = -1
    matrix[count, count] = 0
    rhs = np.zeros(count + 1)
    rhs[count] = -1
    coefficients = np.linalg.solve(matrix, rhs)[:count]
    return sum(c * f[0] for c, f in zip(coefficients, focks)), sum(
        c * f[1] for c, f in zip(coefficients, focks)
    )


def uhf(h, g, nuclear, electrons, seed=0, max_iter=250):
    na = (electrons + 1) // 2
    nb = electrons // 2
    if na > h.shape[0]:
        raise ValueError(f"{h.shape[0]} active orbitals cannot hold {electrons} electrons")
    rng = np.random.default_rng(seed)
    core_values, core_vectors = eigh(h)
    base = core_vectors[:, :na] @ core_vectors[:, :na].T
    best = None

    for restart in range(3):
        if restart:
            noise_a = rng.normal(size=h.shape)
            noise_b = rng.normal(size=h.shape)
            noise_a = (noise_a + noise_a.T) * 0.5 * 0.03
            noise_b = (noise_b + noise_b.T) * 0.5 * 0.03
            pa = occupied_density(h + noise_a, na)
            pb = occupied_density(h + noise_b, nb)
        else:
            pa = base.copy()
            pb = core_vectors[:, :nb] @ core_vectors[:, :nb].T

        focks, residuals = [], []
        converged = False
        old_energy = energy(h, g, nuclear, pa, pb)
        for _ in range(max_iter):
            fa, fb = build_fock(h, g, pa, pb)
            residual = np.concatenate(((fa @ pa - pa @ fa).ravel(),
                                       (fb @ pb - pb @ fb).ravel()))
            focks.append((fa.copy(), fb.copy()))
            residuals.append(residual)
            if len(focks) > 8:
                focks.pop(0)
                residuals.pop(0)
            if len(focks) >= 3:
                try:
                    fa, fb = diis_extrapolate(focks, residuals)
                except np.linalg.LinAlgError:
                    pass
            new_pa = occupied_density(fa, na)
            new_pb = occupied_density(fb, nb)
            new_energy = energy(h, g, nuclear, new_pa, new_pb)
            density_error = max(np.linalg.norm(new_pa - pa), np.linalg.norm(new_pb - pb))
            energy_error = abs(new_energy - old_energy)
            if density_error < 2e-7 and energy_error < 2e-9:
                pa, pb = new_pa, new_pb
                converged = True
                break
            pa, pb = 0.75 * new_pa + 0.25 * pa, 0.75 * new_pb + 0.25 * pb
            old_energy = new_energy

        final_energy = energy(h, g, nuclear, pa, pb)
        if converged and (best is None or final_energy < best[0]):
            best = (final_energy, _ + 1, restart)

    if best is None:
        raise ArithmeticError(f"UHF failed to converge for {electrons} electrons")
    return best


def proton_chain(count, spacing):
    half = count // 2
    return tuple(
        sign * (j + 0.5) * spacing
        for j in range(half)
        for sign in (-1, 1)
    )


def basis_for(protons, with_helium):
    basis = [(center, exponent) for center in protons for exponent in H_EXPONENTS]
    basis += [(0.0, exponent) for exponent in HE_EXPONENTS]
    nuclei = [(1, center) for center in protons]
    if with_helium:
        nuclei.append((2, 0.0))
    return basis, nuclei


def solve(protons, electrons, with_helium, seed):
    basis, nuclei = basis_for(protons, with_helium)
    h, g, nuclear, rank, smallest_overlap = integrals(basis, nuclei)
    value, iterations, restart = uhf(h, g, nuclear, electrons, seed=seed)
    return value, rank, smallest_overlap, iterations, restart


def main():
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["M", "spacing", "pure_hf", "doped_hf", "helium_hf",
                     "helium_ghost_hf", "defect_b_raw", "defect_b_counterpoise",
                     "pure_rank", "doped_rank", "he_ghost_rank", "smallest_overlap",
                     "pure_iters", "doped_iters", "pure_restart", "doped_restart"])
    spacings = (1.4, 2.0, 3.0, 4.0)
    sizes = (2, 4, 6, 8, 10, 12)
    he_basis, he_nuclei = basis_for((), True)
    he_h, he_g, he_nuclear, he_rank, he_overlap = integrals(he_basis, he_nuclei)
    helium, he_iterations, he_restart = uhf(he_h, he_g, he_nuclear, 2, seed=2026)
    for m, spacing in product(sizes, spacings):
        protons = proton_chain(m, spacing)
        common_basis, _ = basis_for(protons, True)
        he_ghost_h, he_ghost_g, he_ghost_nuclear, he_ghost_rank, he_ghost_overlap = integrals(
            common_basis, ((2, 0.0),)
        )
        he_ghost, _, _ = uhf(he_ghost_h, he_ghost_g, he_ghost_nuclear, 2, seed=2026 + m)
        pure, pure_rank, pure_overlap, pure_iterations, pure_restart = solve(
            protons, m, False, seed=2026 + m
        )
        doped, doped_rank, doped_overlap, doped_iterations, doped_restart = solve(
            protons, m + 2, True, seed=2026 + m
        )
        writer.writerow([
            m, f"{spacing:.6f}", f"{pure:.12f}", f"{doped:.12f}",
            f"{helium:.12f}", f"{he_ghost:.12f}",
            f"{pure + helium - doped:.12f}", f"{pure + he_ghost - doped:.12f}",
            pure_rank, doped_rank, he_ghost_rank,
            f"{min(pure_overlap, doped_overlap, he_ghost_overlap):.4e}",
            pure_iterations, doped_iterations, pure_restart, doped_restart,
        ])


if __name__ == "__main__":
    main()
