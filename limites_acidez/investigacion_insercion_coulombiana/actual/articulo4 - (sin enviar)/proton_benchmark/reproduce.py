"""Two-electron finite-basis benchmark for a clamped proton approaching H2."""

import csv
import os
from pathlib import Path
import sys

os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "articulo3" /
                       "followup2_supplement"))

import numpy as np
from scipy.linalg import eigh
from pilot_defect_hf import H_EXPONENTS, boys0, uhf


def integrals(centers, exponents, charges):
    r = np.repeat(centers, len(exponents), axis=0)
    a = np.tile(exponents, len(centers))
    return primitive_integrals(r, a, centers, charges)


def primitive_integrals(r, a, centers, charges, contraction=None):
    p = a[:, None] + a
    reduced = a[:, None] * a / p
    d2 = np.sum((r[:, None] - r)**2, axis=-1)
    c = (a[:, None, None] * r[:, None] + a[None, :, None] * r) / p[..., None]
    w = np.outer((2*a/np.pi)**0.75, (2*a/np.pi)**0.75) * np.exp(-reduced*d2)
    overlap = w * (np.pi/p)**1.5
    h = overlap * reduced * (3 - 2*reduced*d2)
    for center, z in zip(centers, charges):
        h -= z*w*(2*np.pi/p)*boys0(p*np.sum((c-center)**2, axis=-1))
    pp, qq = p[:, :, None, None], p[None, None, :, :]
    separation2 = np.sum((c[:, :, None, None] - c[None, None, :, :])**2, axis=-1)
    g = (2*np.pi**2.5*w[:, :, None, None]*w[None, None, :, :] /
         (pp*qq*np.sqrt(pp+qq))*boys0(pp*qq/(pp+qq)*separation2))
    repulsion = sum(charges[i]*charges[j]/np.linalg.norm(centers[i]-centers[j])
                    for i in range(len(centers)) for j in range(i))
    metric = overlap if contraction is None else contraction.T @ overlap @ contraction
    eigenvalues, vectors = eigh(metric)
    keep = eigenvalues > 1e-9
    u = vectors[:, keep]/np.sqrt(eigenvalues[keep])
    if contraction is not None:
        u = contraction @ u
    return u.T@h@u, np.einsum("ia,jb,kc,ld,ijkl->abcd", u,u,u,u,g,optimize=True), repulsion


def fci_energy(h, g, repulsion):
    n = len(h)
    identity = np.eye(n)
    matrix = np.kron(h,identity) + np.kron(identity,h)
    matrix += g.transpose(0,2,1,3).reshape(n*n,n*n)
    return eigh(matrix, subset_by_index=(0,0), eigvals_only=True)[0]+repulsion


def energies(centers, exponents, charges):
    h,g,v = integrals(centers, exponents, charges)
    exact = fci_energy(h, g, v)
    mean_field = uhf(h,g,v,2,seed=2026)[0]
    if exact > mean_field + 1e-8:
        raise ArithmeticError("FCI violates variational ordering")
    return exact, mean_field


def geometries():
    for bond in (1.4, 2.0, 3.0):
        for label, site in (("midpoint",(0.,0.,0.)), ("axial",(.25,0.,0.)),
                            ("off-axis",(0.,.8,0.)), ("outside",(bond/2+1.5,0.,0.))):
            yield label,bond,np.array([(-bond/2,0,0),(bond/2,0,0),site])
    for bond in (1.4, 2.0, 3.0):
        height = np.sqrt(1.6**2-(bond/2)**2)
        yield "equal-distance",bond,np.array([(-bond/2,0,0),(bond/2,0,0),(0,height,0)])


def main():
    writer=csv.writer(sys.stdout,lineterminator="\n")
    writer.writerow(("basis","geometry","bond","left_distance","right_distance",
                     "gain_fci","gain_uhf","fci_minus_uhf_gain"))
    for basis, exponents in (("3s", H_EXPONENTS), ("4s", (*H_EXPONENTS,.075))):
        for label,bond,centers in geometries():
            a,ah=energies(centers,exponents,(1,1,0))
            b,bh=energies(centers,exponents,(1,1,1))
            gain=a-b
            gain_hf=ah-bh
            distances=np.linalg.norm(centers[:2]-centers[2],axis=1)
            writer.writerow((basis,label,*(f"{x:.9f}" for x in
                            (bond,*distances,gain,gain_hf,gain-gain_hf))))


if __name__=="__main__":
    main()
