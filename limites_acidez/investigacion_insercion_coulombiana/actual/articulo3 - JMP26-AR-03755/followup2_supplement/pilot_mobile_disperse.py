"""Frozen-electron variational energy release from dispersing mobile protons."""

import csv
from itertools import combinations
from math import erf, hypot, pi, sqrt
import sys

import numpy as np

from fci_h2_dianion import spin_block
from pilot_short_range_fci import (
    coulomb, deletion_amplitudes, gaussian_pairs, ground_state,
)

GEOMETRIES = (
    ("one", .4, (.4,)), ("one", 1., (1.,)),
    ("symmetric", .4, (-.4, .4)), ("symmetric", 1., (-1., 1.)),
    ("symmetric", 4., (-4., 4.)), ("cluster", 1., (.85, 1.15)),
)


def gaussian_coulomb(distance, width):
    return erf(distance / width) / distance if distance else 2 / (sqrt(pi) * width)


def nuclear_release(centers, before, after):
    source = 2 * sum(
        gaussian_coulomb(abs(x), b) - gaussian_coulomb(abs(x), a)
        for x, b, a in zip(centers, before, after, strict=True)
    )
    pairs = sum(
        gaussian_coulomb(abs(centers[i] - centers[j]), hypot(before[i], before[j]))
        - gaussian_coulomb(abs(centers[i] - centers[j]), hypot(after[i], after[j]))
        for i, j in combinations(range(len(centers)), 2)
    )
    return source, pairs


def release_slope(centers, width, moved, raw, coefficients, density):
    p, x, _, overlap, _ = raw
    beta = width**-2
    source = 2 * sum((beta / pi)**1.5 * np.exp(-beta * centers[j]**2) for j in moved)
    pairs = sum(
        ((i in moved) + (j in moved)) * (beta / (2 * pi))**1.5
        * np.exp(-beta / 2 * (centers[i] - centers[j])**2)
        for i, j in combinations(range(len(centers)), 2)
    )
    electron = sum(
        np.sum(density * (coefficients.T @ (
            overlap * (beta / pi)**1.5 * (p / (p + beta))**1.5
            * np.exp(-p * beta / (p + beta) * (x - centers[j])**2)
        ) @ coefficients))
        for j in moved
    )
    return pi * (source + pairs - electron)


def retained_density(a, x, c, na, nb, coeff, radius):
    b = 0.5 / radius**2
    af = a + b
    norm = (a / af)**0.75 * np.exp(-a * b / af * x**2)
    weighted = gaussian_pairs(af, a * x / af)[3] * norm[:, None] * norm
    w = c.T @ weighted @ c
    n = len(a)
    density = np.zeros((n, n))
    occupation = 0.0
    zeros = np.zeros((n, n))
    eri = np.zeros((n, n, n, n))
    for axis, (ra, rb) in enumerate(((na - 1, nb), (na, nb - 1))):
        v = deletion_amplitudes(coeff, n, na, nb, axis)
        marginal = (v @ w) @ v.T
        occupation += np.trace(marginal)
        _, ta, _ = spin_block(zeros, eri, ra, 0)
        _, tb, _ = spin_block(zeros, eri, rb, 0)
        ma = marginal.reshape(ta.shape[0], tb.shape[0], ta.shape[0], tb.shape[0])
        density += (
            np.einsum("ipj,ikjk->p", ta, ma, optimize=True)
            + np.einsum("kpl,ikil->p", tb, ma, optimize=True)
        ).reshape(n, n)
    density /= occupation
    np.testing.assert_allclose(np.trace(density), na + nb - 1, atol=1e-10)
    return density, occupation


def measure(centers, width, basis, radius=1.0, displacements=(0.0, 0.125, 0.25, 0.5, 1.0)):
    _, a, x, c, _, _, na, nb, _, coeff = ground_state(centers, basis, proton_width=width)
    density, occupation = retained_density(a, x, c, na, nb, coeff, radius)
    raw = gaussian_pairs(a, x)
    before = [width] * len(centers)

    def attraction(center, sigma):
        return np.sum(density * (c.T @ coulomb(raw, [(1, center)], sigma**-2) @ c))

    initial = [attraction(p, width) for p in centers]
    for scope in ("one", "all") if len(centers) > 1 else ("all",):
        moved = [0] if scope == "one" else list(range(len(centers)))
        slope = release_slope(centers, width, moved, raw, c, density)
        for displacement in displacements:
            after = before.copy()
            for i in moved:
                after[i] = hypot(width, displacement)
            source, pp = nuclear_release(centers, before, after)
            loss = sum(initial[i] - attraction(centers[i], after[i]) for i in moved)
            assert min(source, pp, loss) >= -1e-10
            yield scope, displacement, occupation, source, pp, loss, source + pp - loss, slope


def main():
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["M", "geometry", "d", "width", "basis", "scope", "displacement",
                     "deletion_weight", "source_release", "pp_release", "attraction_loss",
                     "net", "slope_b2"])
    for basis in ("base", "aug"):
        for geometry, d, centers in GEOMETRIES:
            for width in (.15, .35):
                for scope, b, *metrics in measure(centers, width, basis):
                    writer.writerow([len(centers), geometry, d, width, basis, scope, b,
                                     *(f"{v:.9f}" for v in metrics)])


if __name__ == "__main__":
    main()
