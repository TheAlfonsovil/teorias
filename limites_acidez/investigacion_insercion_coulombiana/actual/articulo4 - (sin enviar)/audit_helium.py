"""Audit the helium fragment on the refined grid without rerunning chain SCF."""

import csv
import sys
from itertools import product

import refine_scan as scan
from scipy.linalg import eigh
import numpy as np


def main():
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(("M", "spacing", "helium_min", "helium_seed_spread", "helium_fci"))
    for size, spacing in product(scan.SIZES, scan.SPACINGS):
        basis, _ = scan.hf.basis_for(scan.hf.proton_chain(size, spacing), False)
        h, g, repulsion, rank, _ = scan.hf.integrals(basis, [(2, 0.0)])
        energies = [
            scan.hf.uhf(h, g, repulsion, 2, seed=2026 + size + offset)[0]
            for offset in scan.SEED_OFFSETS
        ]
        # One alpha and one beta electron: product basis |p alpha, q beta>.
        identity = np.eye(rank)
        matrix = np.kron(h, identity) + np.kron(identity, h)
        matrix += g.transpose(0, 2, 1, 3).reshape(rank**2, rank**2)
        exact = eigh(matrix, subset_by_index=(0, 0), eigvals_only=True)[0] + repulsion
        minimum = min(energies)
        writer.writerow((size, spacing, f"{minimum:.12f}",
                         f"{max(energies) - minimum:.12f}", f"{exact:.12f}"))


if __name__ == "__main__":
    main()
