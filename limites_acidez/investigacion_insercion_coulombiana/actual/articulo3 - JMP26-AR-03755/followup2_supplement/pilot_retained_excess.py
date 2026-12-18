"""Exact finite-basis retained spectral excess after localized electron deletion."""

import csv
import sys
from itertools import combinations

import numpy as np
from scipy.linalg import eigh

from fci_h2_dianion import spin_block
from pilot_short_range_fci import coulomb, deletion_amplitudes, fci_matrix, gaussian_pairs, ground_state


def prepare(protons, basis, proton_width=None):
    state = ground_state(protons, basis, proton_width=proton_width)
    _, a, _, _, h, g, na, nb, _, coeff = state
    sectors = []
    n = len(a)
    for axis, (ra, rb) in enumerate(((na - 1, nb), (na, nb - 1))):
        amplitudes = deletion_amplitudes(coeff, n, na, nb, axis)
        matrix = fci_matrix(h, g, ra, rb)
        da = len(tuple(combinations(range(n), ra)))
        db = len(tuple(combinations(range(n), rb)))
        if matrix.shape != (da * db, da * db):
            raise ArithmeticError("Unexpected retained Hamiltonian shape")
        bottom = eigh(matrix, subset_by_index=(0, 0), eigvals_only=True)[0]
        sectors.append((axis, ra, rb, amplitudes, matrix, bottom, da, db))
    return state, sectors


def measure(state, sectors, radius, probe):
    _, a, x, c, _, _, _, _, _, _ = state
    raw = gaussian_pairs(a, x)
    beta = 1.0 / radius**2
    af = a + beta
    xf = (a * x + beta * probe) / af
    norm = (a / af)**0.75 * np.exp(-a * beta / af * (x - probe)**2)
    _, _, _, overlap, _ = gaussian_pairs(af, xf)
    weight = c.T @ (overlap * norm[:, None] * norm) @ c
    n = len(a)
    rows = []

    for axis, ra, rb, amplitudes, matrix, bottom, da, db in sectors:
        marginal = (amplitudes @ weight) @ amplitudes.T
        if marginal.shape != (da * db, da * db):
            raise ArithmeticError("Unexpected retained FCI density-matrix shape")
        norm_sector = np.trace(marginal)
        if norm_sector <= 0:
            continue

        expectation = np.sum(marginal * matrix)
        excess = expectation - norm_sector * bottom
        if excess < -1e-9:
            raise ArithmeticError(f"Negative retained spectral excess: {excess}")
        rows.append((axis, norm_sector, expectation / norm_sector, bottom,
                     max(0., excess) / norm_sector))

    total_weight = sum(row[1] for row in rows)
    weighted_excess = sum(row[1] * row[4] for row in rows)
    weighted_energy = sum(row[1] * row[2] for row in rows)
    weighted_bottom = sum(row[1] * row[3] for row in rows)
    return total_weight, weighted_energy / total_weight, weighted_bottom / total_weight, (
        weighted_excess / total_weight
    ), rows


def main():
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["M", "geometry", "d", "model", "proton_width", "basis", "probe", "radius",
                     "deleted_spin", "deletion_weight", "retained_energy", "retained_ground",
                     "spectral_excess"])
    cases = (
        ("source", (), 0.),
        ("one", (.4,), .4), ("one", (1.,), 1.),
        ("symmetric", (-.4, .4), .4), ("symmetric", (-1., 1.), 1.),
        ("symmetric", (-4., 4.), 4.), ("cluster", (.85, 1.15), 1.),
    )
    for geometry, protons, d in cases:
        models = (("point", None), ("packet", .15), ("packet", .35))
        for model, proton_width in models:
            for basis in ("base", "aug"):
                state, sectors = prepare(protons, basis, proton_width)
                probes = dict.fromkeys((0., sum(protons) / len(protons) if protons else 0.,
                                        max(protons) if protons else 0.))
                for probe in probes:
                    for radius in (.5, 1., 2.):
                        _, _, _, _, rows = measure(state, sectors, radius, probe)
                        for axis, weight, energy, bottom, excess in rows:
                            writer.writerow([len(protons), geometry, d, model, proton_width, basis,
                                             probe, radius, "alpha" if axis == 0 else "beta",
                                             f"{weight:.12f}", f"{energy:.12f}", f"{bottom:.12f}",
                                             f"{excess:.12f}"])


if __name__ == "__main__":
    main()
