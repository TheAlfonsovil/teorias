"""Measure the count and exterior-field terms of (60) on fixed-nucleus FCI states."""

import csv
import sys
from itertools import combinations
from math import factorial

import numpy as np

from pilot_short_range_fci import ground_state


METRICS = (
    "occupation", "kinetic_53", "mixed", "mixed_factorized", "signed_count",
    "force_center", "force_grid_lower", "force_upper", "force_unsigned_center",
)


def determinant_values(orbitals, count):
    occ = np.array(list(combinations(range(orbitals.shape[-1]), count)))
    return np.linalg.det(orbitals[:, :, occ].transpose(0, 2, 1, 3)) / np.sqrt(factorial(count))


def sample_density(rng, state, size):
    nuclei, a, centers, c, _, _, na, nb, _, coeff = state
    n = na + nb
    positions = np.array([y for _, y in nuclei])
    scales = np.array([0.18, 0.66, 2.0, 6.0])
    chosen_centers = rng.choice(positions, (size, n))
    chosen_scales = rng.choice(scales, (size, n))
    xyz = rng.normal(size=(size, n, 3)) / np.sqrt(2 * chosen_scales[..., None])
    xyz[..., 0] += chosen_centers
    yz2 = np.sum(xyz[..., 1:] ** 2, axis=-1, keepdims=True)
    r2 = (xyz[..., :1] - centers) ** 2 + yz2
    orbitals = ((2 * a / np.pi) ** 0.75 * np.exp(-r2 * a)) @ c
    da = determinant_values(orbitals[:, :na], na)
    db = determinant_values(orbitals[:, na:], nb)
    psi = np.sum((da @ coeff) * db, axis=1)
    proposal_r2 = (xyz[..., :1] - positions) ** 2 + yz2
    proposal = np.mean(
        (scales / np.pi) ** 1.5 * np.exp(-proposal_r2[..., None] * scales),
        axis=(-1, -2),
    ).prod(axis=1)
    return xyz, psi**2 / proposal


def exterior_bounds(offsets, charges, h):
    """Bounds for ||field||_infinity in a packet ball centered at zero."""
    distance = np.linalg.norm(offsets, axis=-1)
    active = distance >= 2 * h
    q = np.broadcast_to(charges, distance.shape) * active

    def magnitude(point):
        delta = offsets - point
        d = np.where(active, np.linalg.norm(delta, axis=-1), 1)
        return np.linalg.norm(np.sum(q[..., None] * delta / d[..., None] ** 3, axis=-2), axis=-1)

    center = magnitude(0)
    grid = center.copy()
    for point in np.concatenate([np.eye(3), -np.eye(3)]) * h:
        grid = np.maximum(grid, magnitude(point))
    lower_distance = np.where(active, distance - h, 1)
    upper = center + 2 * h * np.sum(np.abs(q) / lower_distance**3, axis=-1)
    unsigned = np.sum(np.abs(q) / np.where(active, distance, 1) ** 2, axis=-1)
    return center, grid, upper, unsigned


def moments(xyz, weights, protons, h):
    target = xyz[:, :, None, :]
    ed = xyz[:, None, :, :] - target
    nuclear = np.zeros((len(protons), 3))
    nuclear[:, 0] = protons
    pd = nuclear[None, None, :, :] - target
    edist = np.linalg.norm(ed, axis=-1)
    pdist = np.linalg.norm(pd, axis=-1)
    local = (edist < h).sum(axis=-1) - 1
    near_e = (edist < 2 * h).sum(axis=-1) - 1
    near_p = (pdist < 2 * h).sum(axis=-1)
    total = 2 + near_e + near_p
    signed = np.abs(2 * (np.linalg.norm(xyz, axis=-1) < 2 * h) + near_p - near_e)
    counts = 1 + local
    offsets = np.concatenate([ed, pd], axis=2)
    charge = np.array([-1] * xyz.shape[1] + [1] * len(protons))
    forces = exterior_bounds(offsets, charge, h)
    window = weights[:, None] * np.exp(-np.sum(xyz**2, axis=-1))
    fields = [
        np.ones_like(window), counts, total, counts**(5 / 3), counts * total,
        counts * signed, *(counts * f for f in forces),
    ]
    return np.array([np.sum(window * f) for f in fields])


def measure(protons, basis, seed, batches=24, size=4096):
    state = ground_state(protons, basis)
    rng = np.random.default_rng(seed)
    radii = (0.5, 1.0)
    block_rows, normalization, squared = [], [], []
    for _ in range(batches):
        xyz, weights = sample_density(rng, state, size)
        normalization.append(np.sum(weights))
        squared.append(weights @ weights)
        block_rows.append([moments(xyz, weights, protons, h) for h in radii])
    blocks = np.asarray(block_rows)
    norm = np.sum(normalization) / (batches * size)
    ess = np.sum(normalization)**2 / np.sum(squared)

    def evaluate(t):
        values = t[1:] / t[0]
        occ, near, k, mix, signed, *forces = values
        return np.array([occ - 1, k, mix, occ * near, signed, *forces])

    for h, block in zip(radii, blocks.transpose(1, 0, 2), strict=True):
        total = block.sum(axis=0)
        values = evaluate(total)
        loo = np.array([evaluate(total - row) for row in block])
        sem = np.sqrt((batches - 1) * np.mean((loo - loo.mean(axis=0))**2, axis=0))
        yield [h, norm, ess, total[0] / (batches * size), *values, *sem]


def main():
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow([
        "M", "d", "basis", "h", "normalization", "ess", "probe_weight", *METRICS,
        *(f"{name}_se" for name in METRICS),
    ])
    for basis in ("base", "aug"):
        for i, (protons, d) in enumerate([
            ((), 0.0), ((0.4,), 0.4), ((-0.4, 0.4), 0.4),
            ((-1.0, 1.0), 1.0), ((-4.0, 4.0), 4.0),
        ]):
            for row in measure(protons, basis, 20261208 + i):
                writer.writerow([len(protons), d, basis, *(f"{v:.8f}" for v in row)])


if __name__ == "__main__":
    main()
