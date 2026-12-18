"""Seed-sensitivity spot check for the mobile-proton Hartree-Fock pilot."""

import csv
import sys

from pilot_defect_hf import integrals, proton_chain, uhf
from pilot_mobile_defect_hf import basis_at, mobile_energy


def main():
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow([
        "M", "spacing", "width", "seed_pure", "seed_doped", "pure_mobile_hf",
        "doped_mobile_hf", "helium_ghost_hf", "defect_trial_counterpoise",
    ])
    he_seeds = (101, 202, 303, 404, 505)
    for m in (2, 4, 6):
        protons = proton_chain(m, 8.0)
        basis = basis_at(protons)
        h, g, nuclear, _, _ = integrals(basis, ((2, 0.0, 0.0),))
        helium_ghost = uhf(h, g, nuclear, 2, seed=2026 + m)[0]
        for seed in he_seeds:
            pure = mobile_energy(protons, m, 0.16, False, seed)[0]
            doped = mobile_energy(protons, m + 2, 0.16, True, seed + 1000)[0]
            defect = pure + helium_ghost - doped
            writer.writerow([
                m, "8.000000", "0.160000", seed, seed + 1000,
                f"{pure:.12f}", f"{doped:.12f}", f"{helium_ghost:.12f}",
                f"{defect:.12f}",
            ])


if __name__ == "__main__":
    main()
