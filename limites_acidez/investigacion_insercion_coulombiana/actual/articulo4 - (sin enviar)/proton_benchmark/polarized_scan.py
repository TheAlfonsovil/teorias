"""FCI in a ghost-matched basis with contracted Cartesian polarization lobes."""

import csv
import sys

from reproduce import H_EXPONENTS, fci_energy, np, primitive_integrals


def polarized_energy(centers, charges, delta):
    exponents = (*H_EXPONENTS, .075)
    a_p = .6
    r, a = [], []
    contraction = np.zeros((10 * len(centers), 7 * len(centers)))
    for i, center in enumerate(centers):
        start, column = 10 * i, 7 * i
        r.extend([center]*len(exponents))
        a.extend(exponents)
        contraction[start:start+4, column:column+4] = np.eye(4)
        for j, axis in enumerate(np.eye(3)):
            r.extend((center+delta*axis, center-delta*axis))
            a.extend((a_p,a_p))
            # Norm of the difference of the two normalized s primitives.
            norm = np.sqrt(-2*np.expm1(-2*a_p*delta**2))
            contraction[start+4+2*j:start+6+2*j, column+4+j] = (1/norm,-1/norm)
    return fci_energy(*primitive_integrals(np.array(r), np.array(a), centers, charges,
                                          contraction=contraction))


def location_grid():
    for d in (1.4, 2., 3.):
        for x in (0., .25, .5, .75, 1., 1.25, 1.5, 2.):
            for y in (0., .4, .8, 1.2, 1.6):
                if min(np.hypot(x-d/2,y), np.hypot(x+d/2,y)) >= .3:
                    yield "map", d, x, y
        yield "fixed-radius", d, 0., np.sqrt(1.6**2-d**2/4)


def main():
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(("test","bond","x","y","angle_deg","gain_delta_0.08","gain_delta_0.04"))
    for label, d, x, y in location_grid():
        centers = np.array([(-d/2,0,0),(d/2,0,0),(x,y,0)])
        r, s = centers[:2] - centers[2]
        angle = np.degrees(np.arccos(np.clip(r @ s/(np.linalg.norm(r)*np.linalg.norm(s)), -1, 1)))
        gains = [polarized_energy(centers,(1,1,0),delta)
                 - polarized_energy(centers,(1,1,1),delta) for delta in (.08,.04)]
        writer.writerow((label, *(f"{value:.9f}" for value in (d,x,y,angle,*gains))))


if __name__ == "__main__":
    main()
