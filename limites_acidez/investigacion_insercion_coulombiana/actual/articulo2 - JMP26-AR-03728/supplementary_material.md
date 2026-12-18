# Supplementary material

**Nuclear insertion in mobile Coulomb systems: Ionization budgets and higher-charge bounds**  
Alfonso Villar García

Numbered sections, equations, and references without an S prefix refer to the article named above. Reference [1] in that article identifies the companion manuscript: A. Villar García, “A Uniform Bound on Proton Insertion in Finite Coulomb Systems with Mobile, Labeled Nuclei,” *Journal of Mathematical Physics*, manuscript no. JMP26-AR-03716 (under review).

### S.1 Illustrative proton-insertion constants

Take \(Z_{\max}=9\) and \(m_j\le20m_p\) for nuclei of charge at least two. Then \(k\le39\) and \(F(k)\le F(39)=147/13\). In (1), the illustrative choice \(B_{\rm el}=1444\) Ha gives about \(444{,}316\) eV. Using (6) with \(r=1\) gives approximately \(365{,}088\) eV for \(K=1\) or \(296{,}692\) eV for \(K=K_0\). These are existence bounds, not estimates of chemical protonation energies.

For an illustration specific to \(\mathrm H_2\), the atomic ionization energy \(I(\mathrm H)\simeq13.598\) eV is tabulated by NIST [S3]. The molecular dissociation and first ionization energies, \(D_0(\mathrm H_2)\simeq4.478\) eV and \(I(\mathrm H_2)\simeq15.426\) eV, come from [S4]. Used as inputs to (9), they give \(3[2(13.598)+4.478]/2-15.426\simeq32.1\) eV. Neither this spectroscopic illustration nor the certified but conservative interval (A3) proves a \(32\) eV bound for the exact Hamiltonian.

### S.2 The third electron around one proton

For a fixed proton, Lieb's strict bound \(N_c<2Z+1\) [2] and the one-electron dissociation threshold give \(E_3^{\rm fix}=E_2^{\rm fix}\). For a mobile proton, (31) gives \(E_3^{\rm mob}\ge E_3^{\rm fix}\) and \(E_2^{\rm mob}-E_2^{\rm fix}\le2|E_2^{\rm fix}|/(m_p+2)\). Dropping electron repulsion gives \(E_2^{\rm fix}\ge-1\) Ha. Together with separation, this yields \(0\le E_2^{\rm mob}-E_3^{\rm mob}\le2/(m_p+2)\) Ha, less than \(0.030\) eV. This controls only the third electron's contribution, not the total \(a_1\).

### S.3 Fixed-proton diagnostic

**Scope.** This diagnostic uses clamped nuclei and finite Gaussian bases. The reported energies are finite-basis variational estimates, not certified numerical enclosures of the exact spectral bottoms; their differences do not bound \(a_2\). No proof in the paper uses these values.

For \(M=2\) the four-electron precursor can have channels \(\mathrm H_2+2e^-\), \(\mathrm H_2^-+e^-\), or two separated hydrides, among others. The fixed-center atomic theorem does not exclude a four-electron bottom in the two-center problem. We diagonalized the clamped-proton Hamiltonian including \(1/R\) in all determinants with \(S_z=0,\tfrac12,0\) for \(n=2,3,4\), respectively, using the same spatial basis for each electron count at a given \(R\). The local basis contains uncontracted \(s\)-Gaussians of exponents \(0.16885540,\ 0.62391373,\ 3.42525091\) at each proton, plus \(0.035\) at each proton in the expanded basis. Diffuse functions are either at the midpoint with exponents \(\alpha,4\alpha,16\alpha\), or at \(z=\pm\alpha^{-1/2}\) with exponent \(\alpha\), with both nuclei on the \(z\)-axis. The integrals are analytic; we orthonormalize the local orbitals and the orthogonal diffuse complement before diagonalization. Diffuse occupation is the expectation of the electron number in that complement.

At \(R=1.40\) bohr, the three-function local basis gives four-minus-two-electron gaps of \(0.852615874\) Ha without diffuse functions and \(0.000863912\) Ha with midpoint functions at \(\alpha=10^{-6}\). In the expanded basis with displaced functions the gap decreases from \(0.000488970\) Ha at \(\alpha=10^{-6}\) to \(0.000004859\) Ha at \(10^{-10}\) (about \(0.132\) meV), with diffuse occupation close to two. This is consistent with two continuum-like electrons, not a certified energy error. The expanded neutral value, about \(-1.14629316\) Ha, differs by about \(0.028\) Ha from the benchmark at nearby \(R=1.4011\) bohr [S1].

At \(R=4,8,32\) bohr in the expanded basis with \(\alpha=10^{-6}\), the four-electron energy lies below the neutral energy at the same separation but above the three-electron energy, with about one diffuse electron. At \(128\) bohr it lies below both, at \(-1.009413\) Ha, with diffuse occupation about \(0.000012\), consistent with two separated hydrides with residual repulsion. Neither stretched branch reaches the lowest neutral trial found in the scan (about \(-1.14709\) Ha).

For the exact fixed-proton bottoms \(u_n=\inf_{R>0}U_n(R)\), positivity of nuclear kinetic energy gives \(0\le a_2\le(A_2-u_2)+(u_2-u_4)\). Finite-basis values at sampled separations give no lower bound on \(u_4\), and even \(u_4=u_2\) would leave the first term. These calculations neither determine the mobile precursor bottom nor estimate \(b_2\). For scale only, the effective \({}^4\mathrm{He}\)–\(\mathrm H_2\) potential well depth is about \(1.37\) meV [S2]. Keeping \(k\) intact molecules with an unchanged internal Hamiltonian and adding \(k\) pair potentials bounded below by minus that depth gives an upper estimate of about \(1.37k\) meV **in that model**. This is neither a binding energy nor a bound or size trend for the full Coulomb Hamiltonian.

### S.4 Short-range response and the fixed-radius probe

This section supplies details for Section 5 of the manuscript. Equations (25)–(28) are numbered to complement the main text; the display tagged (29) repeats the identity stated there.

#### Signed moment and a limitation of extensive energy estimates

For the signed moment (16a), the electrostatic cost of replacing the point potential by the softened potential in the same state is exactly \(q\mathcal M_a\). Dropping \(T_y\) and comparing each softened slice after translating \(y\) to the origin gives

$$
E_{q,a}^{\rm soft}\le\langle H_q\rangle_\Psi-T_y+q\mathcal M_a[\Psi].
\tag{25}
$$

Newton's theorem gives, with \(F_a(r)=\int_{|x|\le r}\rho_a(x)\,dx\),

$$
\mathcal M_a=
\int_0^a\frac{1-F_a(r)}{r^2}
\big[n_e(r)-Q_{\rm orig}(r)\big]\,dr,
\tag{26}
$$

where \(n_e(r)\) and \(Q_{\rm orig}(r)\) are the expected electron count and original nuclear charge within radius \(r\) of \(y\). The integral follows by writing \(w_a(r)=\int_r^a(1-F_a(s))\,ds/s^2\) for \(r<a\) and integrating each sign separately. A uniform upper bound on \(\mathcal M_a\) along a minimizing sequence for each system would suffice for (24). For example, a uniform estimate

$$
n_e(r)-Q_{\rm orig}(r)\le Cr^{1+\delta},
\qquad 0<r<a,\quad \delta>0,
\tag{27}
$$

would give \(\mathcal M_a\le Ca^\delta/\delta\).

The global Lieb–Thirring estimate controls the electronic contribution by \(O(N^{3/5})\) at fixed radius on states with \(T_e=O(N)\), but does not prove the local cancellation in (26). In fact, for fixed \(q,m\) and each fixed \(a>0\), consider a neutral system with \(N-q\) original protons and localize \(y\) by a smooth packet in the ball of radius \(a/16\). Put \(k=\lfloor N^{1/2}\rfloor\) electron orbitals on a grid of spacing comparable to \(a k^{-1/3}\) in the annulus \(a/8\le |x|\le 3a/16\), with disjoint supports of radii less than one quarter of the spacing. Each selected electron has \(a/16\le |x-y|\le a/4\) on its support. Place all other particles in unit-size packets separated from one another and the central group by at least \(N^3\), and use a Slater determinant for the electrons.

The central orbitals cost \(O(k^{5/3}/a^2)\) in kinetic energy; localizing \(y\) costs \(O(a^{-2})\), and the remote packets cost \(O(N)\). The central electron-nucleus attraction has magnitude \(O(k/a)\). For the central electron repulsion, at grid distance comparable to \(s\) spacings each orbital has \(O(s^2)\) neighbors, each contributing \(O(k^{1/3}/(sa))\). Summing over \(s=1,\ldots,O(k^{1/3})\) gives \(O(k^2/a)\) in total. All pairs involving remote particles contribute \(O(N^2/N^3)\) in absolute value. Thus \(T=O(N)\) and \(|\langle V\rangle|=O(N)\). No original nucleus contributes to (25), and \(u_a(r)\le u_a(0)=5/(2a)\), so \(\mathcal M_a\ge 3k/(2a)\to\infty\). These trial states are not asserted to approach the spectral bottom; they disprove only a moment bound based on the extensive energy estimates alone.

#### Fixed-radius probe and interpolation

Fix \(a>0\), \(q\ge2\), and \(m\ge m_p\). Let \(C_p(m)\) be the size-independent bound from (11) for inserting one more proton into the point-source product, retaining the original charge and mass bounds. This application includes the existing charge-\(q\) nucleus among the nuclei of charge greater than one, so \(C_p(m)\) may depend on \(m\). A common \(C_p\) follows from (11) if \(m_p\le m\le m_{\max}\) for a fixed \(m_{\max}\); uniformity over unbounded source masses is not asserted for this probe. For \(\Psi\) within \(\varepsilon\) of the point-source bottom, the trial with one extra proton gives

$$
\mathcal U_a[\Psi]\le C_p(m)+\varepsilon+
\frac{5}{a^2}\left(\frac1{m_p}+\frac1m\right)
+\frac{5q}{2a},
\tag{28}
$$

where

$$
\mathcal U_a[\Psi]=
\left\langle\sum_i u_a(|x_i-y|)
-\sum_{j\ {\rm original}}Z_j u_a(|R_j-y|)\right\rangle_\Psi.
$$

Indeed, the trial state \(\Psi(X,y)g_a(z-y)\) adds kinetic energy \(5(m_p^{-1}+m^{-1})/a^2\), since the cross term in the \(y\)-gradient integrates to zero. Its added potential expectation is \(qu_a(0)-\mathcal U_a[\Psi]\). Comparing its energy to the bottom after adding a proton and using \(u_a(0)=5/(2a)\) gives (28). Its right-hand side diverges as \(a\downarrow0\): the probe controls a smoothed potential at fixed radius, not the singular moment in (25). The following criterion does not use (28) or its mass restriction.

Interpolate the potential of the **mobile** source of mass \(m>0\) by \(u_a+t w_a\), \(0\le t\le1\), and write \(e(t)=\inf\sigma(H(t))\). Thus \(e(1)=E_q(m)\); \(e(0)\) is the mobile softened bottom, not \(E_{q,a}^{\rm soft}\). On the common form domain the expectation is affine in \(t\) with slope \(-q\mathcal M_a[\Psi]\), so \(e\) is concave.

For each fixed system, infinitesimal form boundedness of the Coulomb terms and boundedness of \(u_a\) give \(H(t)\ge T/2-C\) for all \(t\), by using the same bound for both endpoint forms and taking their convex combination. Also \(e(t)\le E_-\) by separation: use a broad source packet, offset far enough from a compact precursor trial that their interactions tend to zero. For a normalized trial within one unit of \(e(t)\), these facts give \(\langle T\rangle_\Psi\le2(E_-+1+C)\). Since \(0\le w_a(r)\le1/r\), the Coulomb form bounds then give \(|q\mathcal M_a[\Psi]|\le K_{\rm sys}\) for all such trials, independently of \(t\). For \(s,t\in[0,1]\), test \(H(s)\) with an \(\varepsilon\)-minimizer of \(H(t)\), \(0<\varepsilon\le1\), to get \(e(s)-e(t)\le\varepsilon+K_{\rm sys}|s-t|\). Let \(\varepsilon\downarrow0\) and reverse \(s,t\). This proves Lipschitz continuity on the closed interval, but not with a size-independent constant.

At an interior differentiability point \(t\), testing the same \(\varepsilon\)-minimizer at \(t-h\) and \(t+h\) gives, for \(h>0\) with \(t\pm h\in[0,1]\),

$$
\frac{e(t-h)-e(t)-\varepsilon}{h}
\le q\mathcal M_a
\le\frac{e(t)-e(t+h)+\varepsilon}{h}.
$$

For any minimizing sequence at this fixed \(t\), first take the lower and upper limits along the sequence with \(h\) fixed, so that \(\varepsilon/h\to0\). Then let \(h\downarrow0\): both secants tend to \(-e'(t)\), so \(q\mathcal M_a\to-e'(t)\). This is a pointwise statement, with no selection of minimizers as a function of \(t\) and no interchange of a minimizing limit with an integral. The integrated identity uses the almost-everywhere derivative of the Lipschitz function \(e\).

Choose any maximizing \(t_*\in[0,1]\). By concavity, \(e'\ge0\) almost everywhere before \(t_*\) and \(e'\le0\) almost everywhere after it. Absolute continuity gives the integrated negative response, including when the maximum is an endpoint:

$$
\int_0^1(-e'(t))_+\,dt=\max_{0\le t\le1}e(t)-e(1).
\tag{29}
$$

Dropping the mobile source's kinetic form and translating each slice to the origin gives \(E_{q,a}^{\rm soft}\le e(0)\). Hence \(E_{q,a}^{\rm soft}\le\max e\le E_-\). Writing \(\mathcal R_a=\max e-e(1)\) for (29), we obtain

$$
E_{q,a}^{\rm soft}-E_q(m)\le\mathcal R_a\le S_q,
\qquad 0\le S_q-\mathcal R_a\le E_--E_{q,a}^{\rm soft}.
$$

By (23), the last difference is uniformly bounded, as is \(S_q-(E_{q,a}^{\rm soft}-E_q(m))\). Thus uniform upper bounds on (24), (29), and \(S_q\) are equivalent under the hypotheses of (23). This is a reduction, not a bound on \(\mathcal R_a\): for example, the concave Lipschitz functions \(e_n(t)=-n^2(t-1+1/n)_+\) are eventually flat on every compact subinterval of \([0,1)\), yet have drops of size \(n\). No assertion about all minimizers at \(t=1\) is needed for the equivalence.

### S.5 Proof of the paired deletion bounds

Use the notation and common-isotope hypothesis of Section 6.2. The estimates below establish (33).

The lower bounds follow by placing the removed particles at infinity. To prove the upper bounds, select \(k\) original nuclear labels and \(k\) electronic labels uniformly without replacement within each species, independently between species. Trace out those particles. Homogeneity ensures that every choice gives an admissible reduced trial for the same bottom. If \(h\) is the original trial energy, \(T_{\rm del}\) and \(V_{\rm del}\) are the mean removed kinetic and potential expectations, then the reduced bottom is at most \(h-T_{\rm del}-V_{\rm del}\). In a virialized minimizing sequence the total kinetic expectation is \(-h\). If a bottom is zero, the deletion costs from it vanish and no virialized sequence is required.

For the pure system with \(M\ge2\), same-species pairs are removed with probability \(p=k(2M-k-1)/[M(M-1)]\), whereas mixed pairs are removed with probability \(r=1-(1-k/M)^2\le p\). Thus \(T_{\rm del}=kT/M\) and \(V_{\rm del}=pV+(r-p)V_{ep}\ge pV\), since \(V_{ep}\le0\). Using \(2p-k/M\le3k/M\) and \(T\le b_{\rm H}M\) proves the bound. The case \(M=k=1\) follows from stability and \(A_0=0\).

For the doped system write \(N=M+2\). With \(V_{pp},V_{ee},V_{ep}\) the bulk pair expectations and \(V_{py},V_{ey}\) the interactions with the retained source, set \(V_{\rm bulk}=V_{pp}+V_{ee}+V_{ep}\). The mixed-pair removal probability is \(r=1-(M-k)(N-k)/(MN)\). For same-species pairs the probabilities are \(p_p=1-(M-k)(M-k-1)/[M(M-1)]\) and \(p_e=1-(N-k)(N-k-1)/[N(N-1)]\), whenever the corresponding pairs exist. The identities

$$
p_p-r=\frac{3k(M-k)}{M(M-1)N},\qquad
r-p_e=\frac{k(N-k)}{MN(N-1)}
\tag{34}
$$

show \(p_p\ge r\ge p_e\) when \(M\ge2\). At \(M=1\) there is no proton–proton term, and the identity for \(r-p_e\) still holds. The removed potential is

$$
V_{\rm del}
=rV_{\rm bulk}+(p_p-r)V_{pp}-(r-p_e)V_{ee}
+\frac{k}{M}V_{py}+\frac{k}{N}V_{ey},
\tag{35}
$$

omitting the nonexistent proton–proton term. Both proton repulsions have nonnegative coefficients. The electronic stability bound in the hydrogen-only subsystem gives \(V_{\rm bulk}\ge -T_e-b_{\rm H}N\). In virialized near-minimizers of \(B_M\), stability for nuclear charges at most two gives \(T_e\le T\le b_2^{\rm stab}N\), where \(b_2^{\rm stab}\) is independent of the nuclear masses. Hardy's inequality in an electron coordinate, followed by Cauchy–Schwarz and summation, yields

$$
|V_{ey}|\le 4\sqrt{2NT_e},\qquad
V_{ee}\le (N-1)\sqrt{2NT_e}.
$$

Indeed \(\langle |x_i-z|^{-1}\rangle\le 2\|\nabla_i\Psi\|_2\) with \(z=y\) or \(z=x_j\); sum over \(i\) for the source and count ordered electron pairs with weight \(1/2\) for \(V_{ee}\). Dropping the two nonnegative proton repulsion terms in (35) gives

$$
-V_{\rm del}\le r(T_e+b_{\rm H}N)+(r-p_e)V_{ee}+\frac{k}{N}|V_{ey}|
\le \big[6(b_2^{\rm stab}+b_{\rm H})+7\sqrt{2b_2^{\rm stab}}\big]k,
$$

where the last inequality uses \(r\le2k/M\), \(r-p_e\le k/[M(N-1)]\), and \(N/M\le3\). Dropping \(T_{\rm del}\ge0\) and taking the minimizing limit proves (33), including \(k=M\). Hardy's inequality is used only in electron coordinates, so this constant does not require a lower bound on the source mass.

### S.6 Reproducibility code for the fixed-proton diagnostic

To reproduce the diagnostic in S.3, run the Python code below with NumPy and SciPy installed. It prints the sampled energies, gaps, and diffuse occupations.

<!-- BEGIN FCI SCRIPT -->
```python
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
```
<!-- END FCI SCRIPT -->

**Supplementary references**

- [S1] K. Pachucki, “Born–Oppenheimer Potential for H₂,” *Physical Review A* **82**, 032509 (2010). [doi:10.1103/PhysRevA.82.032509](https://doi.org/10.1103/PhysRevA.82.032509).
- [S2] B. W. Bakr, D. G. A. Smith, and K. Patkowski, “Highly Accurate Potential Energy Surface for the He–H₂ Dimer,” *Journal of Chemical Physics* **139**, 144305 (2013). [doi:10.1063/1.4824299](https://doi.org/10.1063/1.4824299).
- [S3] National Institute of Standards and Technology, [*Atomic Data for Hydrogen*](https://physics.nist.gov/PhysRefData/Handbook/Tables/hydrogentable1.htm), *Handbook of Basic Atomic Spectroscopic Data*.
- [S4] J. Liu, E. J. Salumbides, U. Hollenstein, J. C. J. Koelemeij, K. S. E. Eikema, W. Ubachs, and F. Merkt, “Determination of the Ionization and Dissociation Energies of the Hydrogen Molecule,” *Journal of Chemical Physics* **130**, 174306 (2009). [doi:10.1063/1.3120443](https://doi.org/10.1063/1.3120443).
