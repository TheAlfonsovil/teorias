"""Gaussian-nuclear UHF screening of the charge-two neutral defect."""

import csv
import sys
from itertools import product

from pilot_defect_hf import (
    H_EXPONENTS,
    HE_EXPONENTS,
    basis_for,
    integrals,
    proton_chain,
    uhf,
)

PROTON_MASS = 1836.15267343
SIZES = (2, 4, 6)
SPACINGS = (2.0, 4.0, 8.0)
WIDTHS = (0.08, 0.16, 0.32)


def basis_at(protons):
    basis = [(center, exponent) for center in protons for exponent in H_EXPONENTS]
    basis.extend((0.0, exponent) for exponent in HE_EXPONENTS)
    return basis


def mobile_energy(protons, electrons, width, doped, seed):
    basis = basis_at(protons)
    nuclei = [(1, center, width) for center in protons]
    if doped:
        nuclei.append((2, 0.0, 0.0))
    h, g, nuclear_repulsion, rank, smallest_overlap = integrals(basis, nuclei)
    electronic, iterations, restart = uhf(h, g, nuclear_repulsion, electrons, seed=seed)
    nuclear_kinetic = len(protons) * 3 / (4 * PROTON_MASS * width**2)
    return (
        electronic + nuclear_kinetic,
        nuclear_kinetic,
        rank,
        smallest_overlap,
        iterations,
        restart,
    )


def main():
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow([
        "M", "spacing", "width", "pure_mobile_hf", "doped_mobile_hf",
        "helium_central_hf", "helium_ghost_hf", "nuclear_kinetic",
        "defect_trial_raw", "defect_trial_counterpoise", "pure_rank", "doped_rank",
        "he_ghost_rank", "smallest_overlap", "pure_iters", "doped_iters",
        "pure_restart", "doped_restart",
    ])
    he_basis, _ = basis_for((), True)
    he_h, he_g, he_nuclear, _, _ = integrals(he_basis, ((2, 0.0, 0.0),))
    helium_central, _, _ = uhf(he_h, he_g, he_nuclear, 2, seed=2026)

    for m, spacing in product(SIZES, SPACINGS):
        protons = proton_chain(m, spacing)
        basis = basis_at(protons)
        he_h, he_g, he_nuclear, he_rank, he_overlap = integrals(
            basis, ((2, 0.0, 0.0),)
        )
        helium_ghost, _, _ = uhf(he_h, he_g, he_nuclear, 2, seed=2026 + m)
        for width in WIDTHS:
            pure = mobile_energy(protons, m, width, False, seed=2026 + m)
            doped = mobile_energy(protons, m + 2, width, True, seed=4026 + m)
            writer.writerow([
                m, f"{spacing:.6f}", f"{width:.6f}",
                f"{pure[0]:.12f}", f"{doped[0]:.12f}",
                f"{helium_central:.12f}", f"{helium_ghost:.12f}",
                f"{pure[1]:.12f}",
                f"{pure[0] + helium_central - doped[0]:.12f}",
                f"{pure[0] + helium_ghost - doped[0]:.12f}",
                pure[2], doped[2], he_rank, f"{min(pure[3], doped[3], he_overlap):.4e}",
                pure[4], doped[4], pure[5], doped[5],
            ])


if __name__ == "__main__":
    main()
