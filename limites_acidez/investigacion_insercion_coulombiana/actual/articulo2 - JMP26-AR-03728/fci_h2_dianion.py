"""Reproduce the fixed-proton s-Gaussian FCI diagnostic in Supplement S.3."""

from itertools import combinations

import numpy as np
from scipy.linalg import eigh
from scipy.special import erf

COMPACT = (0.16885540, 0.62391373, 3.42525091)


def inverse_root(s):
    values, vectors = eigh(s)
    if values[0] < 1e-9:
        raise ValueError(f"Ill-conditioned overlap: {values[0]:g}")
    return (vectors * values**-0.5) @ vectors.T


def boys0(t):
    z = np.sqrt(t)
    return np.divide(
        np.sqrt(np.pi) * erf(z) / 2, z, out=np.ones_like(z), where=z != 0
    )


def integrals(r, diffuse, diffuse_centers, compact):
    per_nucleus = len(compact)
    count = 2 * per_nucleus
    a = np.array((*compact, *compact, *diffuse))
    center = np.repeat((-r / 2, r / 2, 0), (per_nucleus, per_nucleus, len(diffuse)))
    if diffuse_centers:
        center[count:] = diffuse_centers
    p = a[:, None] + a
    mu = a[:, None] * a / p
    d2 = (center[:, None] - center) ** 2
    x = (a[:, None] * center[:, None] + a * center) / p
    norm = (2 * a / np.pi) ** 0.75
    w = norm[:, None] * norm * np.exp(-mu * d2)
    s = w * (np.pi / p) ** 1.5
    h = s * mu * (3 - 2 * mu * d2)
    for nucleus in (-r / 2, r / 2):
        h -= w * (2 * np.pi / p) * boys0(p * (x - nucleus) ** 2)
    p12 = p[:, :, None, None]
    p_sum = p12 + p
    g = (
        2 * np.pi**2.5 * w[:, :, None, None] * w
        / (p12 * p * np.sqrt(p_sum))
        * boys0(p12 * p / p_sum * (x[:, :, None, None] - x) ** 2)
    )

    c = np.eye(len(a))
    c[:count, :count] = inverse_root(s[:count, :count])
    if diffuse:
        c[:count, count:] = -np.linalg.solve(s[:count, :count], s[:count, count:])
        tail = c[:, count:]
        tail[:] = tail @ inverse_root(tail.T @ s @ tail)
    np.testing.assert_allclose(c.T @ s @ c, np.eye(len(a)), atol=1e-10)
    return c.T @ h @ c, np.einsum("ia,jb,kc,ld,ijkl->abcd", c, c, c, c, g, optimize=True)


def spin_block(h, g, n, compact_count):
    size = len(h)
    occupations = list(combinations(range(size), n))
    index = {occ: i for i, occ in enumerate(occupations)}
    transitions = np.zeros((len(index), size**2, len(index)))
    for j, occ in enumerate(occupations):
        for position, q in enumerate(occ):
            rest = occ[:position] + occ[position + 1:]
            for p in range(size):
                if p not in rest:
                    i = index[tuple(sorted((*rest, p)))]
                    sign = (-1) ** (position + sum(x < p for x in rest))
                    transitions[i, p * size + q, j] += sign
    block = np.einsum("ipj,p->ij", transitions, h.ravel())
    if n == 2:
        left, right = np.array(occupations).T
        i, j = left[:, None], right[:, None]
        block += g[i, left, j, right] - g[i, right, j, left]
    outside = np.array([sum(p >= compact_count for p in occ) for occ in occupations])
    return block, transitions, outside


def fci(r, diffuse=(), diffuse_centers=(), compact=COMPACT):
    h, g = integrals(r, diffuse, diffuse_centers, compact)
    blocks = [spin_block(h, g, n, 2 * len(compact)) for n in (1, 2)]
    g = g.reshape(h.size, h.size)
    results = []
    for ia, ib in ((0, 0), (1, 0), (1, 1)):
        a, x, oa = blocks[ia]
        b, y, ob = blocks[ib]
        cross = np.einsum("ipj,pq,kql->ikjl", x, g, y, optimize=True)
        matrix = cross.reshape(a.shape[0] * b.shape[0], -1)
        matrix += np.kron(a, np.eye(len(b))) + np.kron(np.eye(len(a)), b)
        np.testing.assert_allclose(matrix, matrix.T, atol=1e-10)
        value, vector = eigh(matrix, subset_by_index=(0, 0))
        coeff = vector[:, 0]
        assert np.linalg.norm(matrix @ coeff - value[0] * coeff) < 1e-9
        outside = np.sum(coeff.reshape(len(a), len(b)) ** 2 * (oa[:, None] + ob))
        results.append((value[0] + 1 / r, outside))
    return np.array(results)


def report(distances, diffuse=(), centers=(), compact=COMPACT):
    print("R       E2           E3           E4         E4-E2       outside4")
    for r in distances:
        (e2, _), (e3, _), (e4, outside) = fci(r, diffuse, centers, compact)
        print(
            f"{r:5.2f}  {e2: .9f} {e3: .9f} {e4: .9f} {e4-e2: .9f} {outside: .6f}",
            flush=True,
        )


def main():
    distances = (0.65, 1.0, 1.25, 1.35, 1.40, 1.45, 1.55, 1.75, 2, 3, 4, 6, 8, 12, 20, 32)
    for scale in (None, 1e-2, 1e-4, 1e-6):
        diffuse = () if scale is None else tuple(scale * f for f in (1, 4, 16))
        print(f"midpoint diffuse family, base exponent: {scale}", flush=True)
        report(distances, diffuse)
    for scale in (1e-4, 1e-6):
        shift = scale**-0.5
        print(f"displaced diffuse family, exponent: {scale}", flush=True)
        report((1.4, 1.45, 4, 8), (scale,) * 3, (-shift, 0, shift))
    expanded = (*COMPACT, 0.035)
    print("expanded compact basis, two displaced diffuse functions", flush=True)
    report((1.4, 1.45, 4, 8, 32, 128), (1e-6, 1e-6), (-1000, 1000), expanded)
    print("expanded compact basis, two ultra-diffuse functions", flush=True)
    report((1.4,), (1e-10, 1e-10), (-100000, 100000), expanded)


if __name__ == "__main__":
    main()
