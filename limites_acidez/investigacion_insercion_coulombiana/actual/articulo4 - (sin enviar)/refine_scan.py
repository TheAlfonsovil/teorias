"""Resolve the upper tail near the largest spacing of Article 3's grid."""

import csv
import os
import sys
from itertools import product
from pathlib import Path

os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
sys.dont_write_bytecode = True
sys.path.insert(0, str(
    Path(__file__).resolve().parents[1] / "articulo3" / "followup2_supplement"
))
import pilot_defect_hf as hf

SIZES = (2, 4, 6, 8, 10, 12)
SPACINGS = (3.5, 4.0, 4.5, 5.0)
SEED_OFFSETS = (0, 101, 202, 303, 404, 505)


def scan_geometry(size, spacing):
    protons = hf.proton_chain(size, spacing)
    basis, pure_nuclei = hf.basis_for(protons, False)
    lowest = []
    spreads = []
    for nuclei, electrons in (
        (pure_nuclei, size),
        ([*pure_nuclei, (2, 0.0)], size + 2),
        ([(2, 0.0)], 2),
    ):
        h, g, repulsion, _, _ = hf.integrals(basis, nuclei)
        energies = [
            hf.uhf(h, g, repulsion, electrons, seed=2026 + size + offset)[0]
            for offset in SEED_OFFSETS
        ]
        lowest.append(min(energies))
        spreads.append(max(energies) - min(energies))
    pure, doped, helium = lowest
    return (*lowest, pure + helium - doped, *spreads)


def main():
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow((
        "M", "spacing", "pure_hf", "doped_hf", "helium_ghost_hf",
        "defect_b_counterpoise", "pure_seed_spread", "doped_seed_spread",
        "helium_seed_spread",
    ))
    for size, spacing in product(SIZES, SPACINGS):
        writer.writerow((size, spacing, *(f"{x:.12f}" for x in scan_geometry(size, spacing))))
        sys.stdout.flush()


if __name__ == "__main__":
    main()
