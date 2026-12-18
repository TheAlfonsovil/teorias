"""Fixed-nucleus FCI diagnostic for weighted single-electron deletion."""

import csv
import sys
from itertools import combinations

import numpy as np
from scipy.linalg import eigh

from fci_h2_dianion import boys0, inverse_root, spin_block


def gaussian_pairs(exponents, centers):
    p = exponents[:, None] + exponents
    mu = exponents[:, None] * exponents / p
    d2 = (centers[:, None] - centers) ** 2
    x = (exponents[:, None] * centers[:, None] + exponents * centers) / p
    norm = (2 * exponents / np.pi) ** 0.75
    w = norm[:, None] * norm * np.exp(-mu * d2)
    return p, x, w, w * (np.pi / p) ** 1.5, mu * d2


def coulomb(pairs, nuclei, beta=np.inf):
    p, x, w, _, _ = pairs
    frac = np.ones_like(p) if np.isinf(beta) else beta / (p + beta)
    return sum(
        z * 2 * np.pi * w / p * np.sqrt(frac) * boys0(p * frac * (x - y) ** 2)
        for z, y in nuclei
    )


def repulsion(left, right):
    p, x, w, _, _ = (a[:, :, None, None] for a in left)
    q, y, u, _, _ = right
    return 2 * np.pi**2.5 * w * u / (p * q * np.sqrt(p + q)) * boys0(
        p * q / (p + q) * (x - y) ** 2
    )


def fci_matrix(h, g, na, nb):
    a, x, _ = spin_block(h, g, na, 0)
    b, y, _ = spin_block(h, g, nb, 0)
    cross = np.einsum("ipj,pq,kql->ikjl", x, g.reshape(h.size, h.size), y, optimize=True)
    return cross.reshape(len(a) * len(b), -1) + np.kron(a, np.eye(len(b))) + np.kron(
        np.eye(len(a)), b
    )


def deletion_amplitudes(coeff, norb, na, nb, axis):
    n = (na, nb)[axis]
    reduced = {occ: i for i, occ in enumerate(combinations(range(norb), n - 1))}
    arranged = coeff if axis == 0 else coeff.T
    out = np.zeros((len(reduced), arranged.shape[1], norb))
    for j, occ in enumerate(combinations(range(norb), n)):
        for i, q in enumerate(occ):
            out[reduced[occ[:i] + occ[i + 1 :]], :, q] += (-1) ** i * arranged[j]
    if axis == 1:
        out = out.transpose(1, 0, 2)
    return out.reshape(-1, norb)


def ground_state(protons, basis, proton_width=None):
    nuclei = [(2, 0.0), *((1, p) for p in protons)]
    centers = [y for _, y in nuclei for _ in range(2)]
    exponents = [2.4, 0.42] + [1.2, 0.24] * len(protons)
    if basis == "aug":
        centers += [0.0, 0.0]
        exponents += [9.0, 0.075]
    a, x = np.array(exponents), np.array(centers)
    raw = gaussian_pairs(a, x)
    p, _, _, s, md = raw
    c = inverse_root(s)

    def one(mat):
        return c.T @ mat @ c

    def two(mat):
        return np.einsum("ia,jb,kc,ld,ijkl->abcd", c, c, c, c, mat, optimize=True)

    attraction = (
        coulomb(raw, nuclei) if proton_width is None else
        coulomb(raw, nuclei[:1]) + coulomb(raw, nuclei[1:], proton_width**-2)
    )
    h = one(s * (a[:, None] * a / p) * (3 - 2 * md) - attraction)
    g = two(repulsion(raw, raw))
    na, nb = (len(protons) + 3) // 2, (len(protons) + 2) // 2
    matrix = fci_matrix(h, g, na, nb)
    np.testing.assert_allclose(matrix, matrix.T, atol=1e-10)
    energies, vectors = eigh(matrix, subset_by_index=(0, 0))
    energy, vec = energies[0], vectors[:, 0]
    np.testing.assert_allclose(matrix @ vec, energy * vec, atol=2e-10)
    coeff = vec.reshape(len(tuple(combinations(range(len(a)), na))), -1)
    return nuclei, a, x, c, h, g, na, nb, energy, coeff


def solve_case(protons, basis, radius=1.0, h_packet=0.5):
    nuclei, a, x, c, h, g, na, nb, energy, coeff = ground_state(protons, basis)
    raw = gaussian_pairs(a, x)
    vec = coeff.ravel()

    def one(mat):
        return c.T @ mat @ c

    def two(mat):
        return np.einsum("ia,jb,kc,ld,ijkl->abcd", c, c, c, c, mat, optimize=True)

    amplitudes = [
        deletion_amplitudes(coeff, len(a), na, nb, axis) for axis in (0, 1)
    ]
    dm = sum(v.T @ v for v in amplitudes)
    np.testing.assert_allclose(np.trace(dm), na + nb, atol=1e-10)

    def measure(r):
        b = 0.0 if np.isinf(r) else 0.5 / r**2
        af = a + b
        xf = a * x / af
        norm = (a / af) ** 0.75 * np.exp(-a * b / af * x**2)
        pf, xx, wf, sf, mf = gaussian_pairs(af, xf)
        scale = norm[:, None] * norm
        weighted = pf, xx, wf * scale, sf * scale, mf
        weight = one(sf * scale)
        k = np.sum(dm * one(sf * scale * (af[:, None] * af / pf) * (3 - 2 * mf)))
        ims = np.sum(dm * one(2 * b**2 * sf * scale * (xx**2 + 1.5 / pf)))
        loss = np.sum(dm * one(coulomb(weighted, nuclei) - coulomb(weighted, nuclei, h_packet**-2)))
        cross_g = repulsion(weighted, raw)
        # The sum over deleted labels weights each unordered pair by s_i+s_j.
        cross = fci_matrix(
            one(-coulomb(weighted, nuclei)),
            two(cross_g + cross_g.transpose(2, 3, 0, 1)),
            na,
            nb,
        )
        w = vec @ cross @ vec
        retained = 0.0
        for v, (ra, rb) in zip(amplitudes, ((na - 1, nb), (na, nb - 1)), strict=True):
            retained += np.sum(weight * (v.T @ (fci_matrix(h, g, ra, rb) @ v - energy * v)))
        return np.array([np.sum(dm * weight), k, ims, loss, w, retained, retained + w + k - ims])

    # An unweighted deletion remains entirely in the basis: the identity is exact.
    np.testing.assert_allclose(measure(np.inf)[-1], 0, atol=2e-9)
    occ, k, ims, loss, w, excess, residual = measure(radius)
    nloc = occ + sum(np.exp(-((p / radius) ** 2)) for p in protons)
    return [energy, occ, k, ims, loss, w, excess, residual, max(0, -excess - w - 0.5 * k) / (1 + nloc)]


def main():
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(
        ["M", "d", "basis", "energy", "occupation", "K", "I", "loss", "W", "G", "residual", "score"]
    )
    for basis in ("base", "aug"):
        for m in (0, 1, 2):
            for d in ((0.0,) if m == 0 else (0.4, 1.0, 2.0, 4.0)):
                protons = () if m == 0 else (d,) if m == 1 else (-d, d)
                writer.writerow([m, d, basis, *(f"{v:.9f}" for v in solve_case(protons, basis))])


if __name__ == "__main__":
    main()
