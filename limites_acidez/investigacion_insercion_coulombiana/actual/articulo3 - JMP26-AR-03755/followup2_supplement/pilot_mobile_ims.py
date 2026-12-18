"""Position-selected proton dispersal with the nuclear IMS cost included."""

import csv
from itertools import combinations, product
from math import exp, expm1, hypot, pi, sqrt
import sys

import numpy as np
from scipy.integrate import quad

from pilot_mobile_disperse import GEOMETRIES, gaussian_coulomb, retained_density
from pilot_short_range_fci import coulomb, gaussian_pairs, ground_state

PROTON_MASS = 1836.15267343
RADII = (.1, .2, .35, .5, .75, 1., 1.5)
DISPLACEMENTS = (0., .125, .25, .5, 1.)


def selected_packet(center, width, probe, radius):
    variance_ratio = (width / radius)**2
    scale = 1 + variance_ratio
    weight = scale**-1.5 * exp(-((center - probe) / radius)**2 / scale)
    return weight, (center + variance_ratio * probe) / scale, width / sqrt(scale)


def ims_cost(center, width, probe, radius):
    offset = abs(center - probe) / width

    def integrand(r):
        if offset:
            density = r / (sqrt(pi) * offset) * exp(-(r - offset)**2) * -expm1(-4*r*offset)
        else:
            density = 4 / sqrt(pi) * r**2 * exp(-r**2)
        u = (r * width / radius)**2
        factor = u * exp(-u) / -expm1(-u) if u else 1.
        return density * factor

    value, error = quad(integrand, 0, offset + 12, epsabs=1e-12, epsrel=1e-10,
                        points=[offset] if offset else None)
    scale = 1 / (2 * PROTON_MASS * radius**2)
    if error * scale > 1e-10:
        raise ArithmeticError(f"IMS integral error estimate too large: {error * scale}")
    return value * scale


def pair_energy(first, second):
    return sum(w * z * gaussian_coulomb(abs(x - y), hypot(a, b))
               for (w, x, a), (z, y, b) in product(first, second))


def measure(centers, width, basis):
    _, a, x, c, _, _, na, nb, _, coeff = ground_state(centers, basis, proton_width=width)
    density, _ = retained_density(a, x, c, na, nb, coeff, 1.)
    raw = gaussian_pairs(a, x)

    def attraction(center, sigma):
        return np.sum(density * (c.T @ coulomb(raw, [(1, center)], sigma**-2) @ c))

    original = [((1., p, width),) for p in centers]
    probes = dict.fromkeys((0., sum(centers) / len(centers), max(centers)))
    for probe, radius in product(probes, RADII):
        selected = [selected_packet(p, width, probe, radius) for p in centers]
        count = sum(w for w, _, _ in selected)
        cost = sum(ims_cost(p, width, probe, radius) for p in centers)
        bound = sum(selected_packet(p, width, probe, sqrt(2) * radius)[0]
                    for p in centers) / (2 * PROTON_MASS * radius**2)
        assert 0 <= cost <= bound + 1e-12
        before_attraction = [attraction(x, s) for _, x, s in selected]
        for b in DISPLACEMENTS:
            shifted = [hypot(s, b) for _, _, s in selected]
            source = 2 * sum(w * (gaussian_coulomb(abs(x), s) - gaussian_coulomb(abs(x), t))
                             for (w, x, s), t in zip(selected, shifted, strict=True))
            loss = sum(w * (before - attraction(x, t))
                       for (w, x, _), t, before in zip(selected, shifted, before_attraction, strict=True))
            # Unconditional density change after measuring each label and moving the selected branch.
            changes = [((-w, x, s), (w, x, t))
                       for (w, x, s), t in zip(selected, shifted, strict=True)]
            pairs = -sum(
                pair_energy(changes[i], original[j]) + pair_energy(original[i], changes[j])
                + pair_energy(changes[i], changes[j])
                for i, j in combinations(range(len(centers)), 2)
            )
            if min(source, pairs, loss) < -1e-10:
                raise ArithmeticError("A Coulomb term increased under Gaussian dispersal")
            gross = source + pairs - loss
            yield probe, radius, b, count, cost, bound, source, pairs, loss, gross, gross - cost


def main():
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["M", "geometry", "d", "width", "basis", "probe", "radius", "displacement",
                     "selected_count", "ims_cost", "ims_bound", "source_release", "pp_release",
                     "attraction_loss", "gross", "net"])
    for (geometry, d, centers), width, basis in product(GEOMETRIES, (.15, .35), ("base", "aug")):
        for row in measure(centers, width, basis):
            writer.writerow([len(centers), geometry, d, width, basis, *(f"{v:.12f}" for v in row)])


if __name__ == "__main__":
    main()
