"""Refine the force bracket and measure shell and repulsion budgets."""

import csv
import sys
from itertools import product

import numpy as np

from pilot_restoration_moments import sample_density
from pilot_short_range_fci import ground_state


NAMES = (
    "mixed_per_h", "like_repulsion", "field_lower", "field_upper", "old_upper",
    "field_52_lower", "field_52_upper", "inner_field_sq", "outer_field_sq",
    "shell_cross", "center_field_sq",
)


def field_metrics(offsets, charges, h):
    d = np.linalg.norm(offsets, axis=-1)
    active = d >= 2 * h
    q = np.broadcast_to(charges, d.shape) * active
    vector = q[..., None] * offsets / np.where(active, d, 1)[..., None] ** 3
    inner = np.sum(vector * (d < 4 * h)[..., None], axis=-2)
    outer = np.sum(vector * (d >= 4 * h)[..., None], axis=-2)
    center = np.linalg.norm(inner + outer, axis=-1)
    best = center.copy()
    axis = np.linspace(-1, 1, 5)
    for direction in product(axis, repeat=3):
        if max(map(abs, direction)) != 1:
            continue
        point = h * np.asarray(direction) / np.linalg.norm(direction)
        delta = offsets - point
        dist = np.where(active, np.linalg.norm(delta, axis=-1), 1)
        field = np.linalg.norm(np.sum(q[..., None] * delta / dist[..., None] ** 3, axis=-2), axis=-1)
        best = np.maximum(best, field)
    gap = np.where(active, d - h, 1)
    lip = 2 * np.sum(np.abs(q) / gap**3, axis=-1)
    old_upper = center + h * lip
    # The norm of a harmonic vector field takes its maximum on the boundary.
    # The normalized cube-face grid covers that sphere within h*sqrt(2)/4.
    upper = np.minimum.reduce([old_upper, best + h * np.sqrt(2) / 4 * lip,
                               np.sum(np.abs(q) / gap**2, axis=-1)])
    return best, upper, old_upper, np.sum(inner**2, axis=-1), np.sum(outer**2, axis=-1), 2 * np.sum(
        inner * outer, axis=-1
    ), center**2


def block_observables(xyz, weights, protons, h):
    n = xyz.shape[1]
    target = xyz[:, :, None, :]
    centers = np.zeros((len(protons), 3))
    centers[:, 0] = protons
    ed = xyz[:, None, :, :] - target
    pd = centers[None, None, :, :] - target
    er = np.linalg.norm(ed, axis=-1)
    pr = np.linalg.norm(pd, axis=-1)
    count = (er < h).sum(axis=-1)
    near_e = er < 2 * h
    near_p = pr < 2 * h
    mixed = count * (1 + near_e.sum(axis=-1) + near_p.sum(axis=-1)) / h
    repulsion = np.zeros_like(mixed)
    for i in range(n):
        for j in range(i + 1, n):
            included = near_e[..., i] & near_e[..., j]
            included[:, i] = included[:, j] = False
            repulsion += included / er[:, i, j, None]
    for i in range(len(protons)):
        for j in range(i + 1, len(protons)):
            repulsion += (near_p[..., i] & near_p[..., j]) / abs(protons[i] - protons[j])
    lo, hi, old, inner, outer, cross, total = field_metrics(
        np.concatenate([ed, pd], axis=2), np.array([-1] * n + [1] * len(protons)), h
    )
    window = weights[:, None] * np.exp(-np.sum(xyz**2, axis=-1))
    values = (mixed, repulsion, count * lo, count * hi, count * old, lo**2.5, hi**2.5,
              inner, outer, cross, total)
    return np.array([window.sum(), *(np.sum(window * v) for v in values)])


def main():
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["M", "d", "h", "samples", "ess", *NAMES, *(f"{k}_se" for k in NAMES)])
    for i, (protons, d) in enumerate((((), 0), ((-.4, .4), .4), ((-1., 1.), 1), ((-4., 4.), 4))):
        state = ground_state(protons, "aug")
        blocks, sw, sw2 = [], 0.0, 0.0
        for repeat in range(4):
            rng = np.random.default_rng(20261209 + 10 * i + repeat)
            for _ in range(8):
                xyz, w = sample_density(rng, state, 1024)
                sw += w.sum()
                sw2 += w @ w
                blocks.append([block_observables(xyz, w, protons, h) for h in (.5, 1.)])
        for h, block in zip((.5, 1.), np.asarray(blocks).transpose(1, 0, 2), strict=True):
            total = block.sum(axis=0)
            leave_one = total - block
            loo = leave_one[:, 1:] / leave_one[:, :1]
            se = np.sqrt((len(block) - 1) * np.mean((loo - loo.mean(axis=0))**2, axis=0))
            writer.writerow([len(protons), d, h, len(block) * 1024, f"{sw**2/sw2:.2f}",
                             *(f"{v:.9f}" for v in (*tuple(total[1:] / total[0]), *se))])


if __name__ == "__main__":
    main()
