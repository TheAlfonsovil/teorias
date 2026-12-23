---
title: "Local Response Bounds for Yukawa and Riesz Interactions with Fixed Nuclei"
author:
  - Alfonso Villar García
affiliation: "Independent Researcher, Santiago de Compostela, A Coruña, Spain"
date: ""
abstract: |
  We extend a fixed-geometry local-response argument from Coulomb interactions to screened Yukawa and power-law Riesz kernels. The proof uses a weighted deletion of electrons, the actual repulsion between electron pairs, and comparison with the bottom of the same fixed-nuclei, fixed-electron-number sector. In three dimensions, a uniform bound on nuclear charge in unit balls gives the Coulomb exponents \(4/7\) and \(7/3\) for every fixed Yukawa screening parameter \(\lambda>0\); the constants are not uniform as \(\lambda\) tends to zero. For Riesz interactions in dimensions two and three, a uniform quadratic-form bound on the nuclear potential yields explicit local-response exponents and the associated insertion powers. At the two-dimensional endpoint with kernel \(1/r\), the method gives a square-root logarithmic loss and an insertion bound of order \(q^2\log(2+q)\). This endpoint is a Riesz interaction in the plane, not the logarithmic fundamental solution of the two-dimensional Laplacian. We make no finite-temperature claim and do not assert sharpness of the general Riesz exponents.
keywords:
  - Yukawa interaction
  - Riesz potential
  - fixed nuclei
  - local response
  - electronic insertion
---

**Keywords:** Yukawa interaction; Riesz potential; fixed nuclei; local response; electronic insertion

# Introduction

The local-response estimate for a fixed Coulomb geometry relies on three ingredients: the repulsion between the actual electron pairs, the kinetic cost of localizing electrons, and a comparison with the energy bottom for the same fixed nuclei and electron number. It does not require the Poisson equation. This suggests extensions to other repulsive kernels, provided that the pair interaction still controls the weighted number of electrons near a probe.

We establish two such extensions. For the three-dimensional Yukawa kernel \(e^{-\lambda r}/r\), a uniform bound on nuclear charge in unit balls suffices, with constants depending on the fixed screening parameter \(\lambda>0\). For Riesz kernels \(r^{-s}\) in dimensions two and three, the same method gives explicit exponents under a uniform quadratic-form bound on the nuclear potential. The endpoint \(d=2,\ s=1\) requires a logarithmic loss because \(1/r\notin L^2_{\mathrm{loc}}(\mathbb R^2)\).

The closest mobile-system antecedent is the Coulomb local-response estimate [4], which also uses weighted electron deletion and the actual pair repulsion.

A companion manuscript treats the three-dimensional fixed-nuclei Coulomb problem: it gives an explicit-total-charge quantum bound, a charge-uniform quantum result under a form hypothesis, and a separate geometry-uniform Thomas--Fermi theorem [6]. The present paper does not repeat those Coulomb conclusions. Its additional results are the Yukawa estimate from a local nuclear-charge condition and the dimension-dependent Riesz estimates, including the critical planar endpoint. These results require kernel-specific hypotheses and establish conclusions distinct from both Coulomb estimates.

All statements are at zero temperature, for fixed nuclei and a fixed electron number within each energy comparison. The proofs use the actual pair repulsion, not a Hartree replacement of the many-body state. No unrestricted quantum result for arbitrary unscreened geometries is claimed. In particular, the Yukawa constants diverge as \(\lambda\downarrow0\), and the Riesz theorem assumes a uniform form bound.

The 2026 fixed-nuclei preprint on strict binding and neutral-atom radii is relevant background [2], but it has a different energy reference and a different observable from the pointwise field considered here.

# Model and response functional

Let \(d\in\{2,3\}\), let the electron spin degeneracy be finite and fixed, and let \(R=(R_1,\ldots,R_M)\) be a finite list of distinct fixed nuclear positions with charges \(Z_j>0\). For \(0<s<d\) and \(\lambda\ge0\), write

$$
v_{s,\lambda}(x)=\frac{e^{-\lambda|x|}}{|x|^s},\qquad
V_{R,s,\lambda}(x)=\sum_{j=1}^M Z_jv_{s,\lambda}(x-R_j).
\tag{1}
$$

The electronic Hamiltonian in the \(N\)-electron antisymmetric sector is

$$
H_{R,s,\lambda}^{(N)}
=\sum_{i=1}^N-\frac{\Delta_i}{2}
+\sum_{i<j}v_{s,\lambda}(x_i-x_j)
-\sum_{i=1}^N V_{R,s,\lambda}(x_i).
\tag{2}
$$

The same kernel is used for electron-electron, electron-nucleus, and source interactions. The constant nuclear-nuclear energy is omitted because it cancels in a fixed-geometry insertion comparison. Set \(e_R(N)=\inf\sigma(H_{R,s,\lambda}^{(N)})\). For a normalized form-domain state \(\Psi\), define its excess energy and local electron field by

$$
A_\Psi=\langle H_{R,s,\lambda}^{(N)}\rangle_\Psi-e_R(N)\ge0,\qquad
S_\Psi(b)=\left\langle\sum_{i=1}^Nv_{s,\lambda}(x_i-b)\right\rangle_\Psi.
\tag{3}
$$

For \(b\ne R_j\), the field of the fixed nuclei minus the electronic field is

$$
\Phi_R(b)=V_{R,s,\lambda}(b)-\sum_{i=1}^Nv_{s,\lambda}(x_i-b).
\tag{4}
$$

Adding a fixed source of charge \(q\ge0\) changes the Hamiltonian by \(q\Phi_R(b)\). Its one-sided energy decrease is

$$
G_R(q;b)
=e_R(N)-\inf\sigma\bigl(H_{R,s,\lambda}^{(N)}+q\Phi_R(b)\bigr)
=\sup_{\|\Psi\|=1}\{-q\langle\Phi_R(b)\rangle_\Psi-A_\Psi\}.
\tag{5}
$$

No positivity of \(G_R(q;b)\) is assumed; a prescribed source can have a net repulsive effect.

For the Riesz results we assume a uniform form bound

$$
\int_{\mathbb R^d}V_{R,s,0}(x)|f(x)|^2\,dx
\le\frac18\int|\nabla f|^2+B\int|f|^2,
\qquad f\in H^1(\mathbb R^d),
\tag{F}
$$

with a common finite \(B\) for the family of geometries. For finite nuclear lists this is a form bound with a geometry-dependent constant in the stated range of \(s\); uniformity across a family is an additional hypothesis. In the screened case, the same inequality is understood with \(V_{R,s,\lambda}\) in place of \(V_{R,s,0}\).

# Weighted deletion estimate

The common estimate below is the part of the proof that uses the many-body structure. It compares each branch after deletion with the original fixed-\(N\) bottom; it does not change the nuclear geometry.

**Lemma 1 (weighted count and local kinetic control).** Assume the corresponding uniform form inequality in Section 2 for the kernel under consideration, and let \(0<r\le1\). Put

$$
\ell_i=\bigl(r^2+|x_i-b|^2\bigr)^{1/2},\qquad
w_i=\left(\frac r{\ell_i}\right)^s,\qquad
Q=\sum_iw_i,\qquad
T_w=\frac12\sum_i\int w_i|\nabla_i\Psi|^2.
\tag{6}
$$

For \(\lambda=0\), with constants depending only on \(d,s,B\), the weighted deletion argument gives

$$
\frac{\langle Q\rangle}{r^s}
\le C\left(\sqrt{\frac{1+A_\Psi}{r^s}}+r^{-2}\right),
\qquad
T_w+\frac{\langle Q\rangle}{r^2}
\le C\left(1+A_\Psi+r^{s-4}\right).
\tag{7}
$$

For fixed \(\lambda>0\) in \(d=3,s=1\), replace \(w_i\) by

$$
w_i=\frac r{\ell_i}e^{-2\lambda\ell_i}.
\tag{8}
$$

Then (7) holds with constants also depending on \(\lambda\) and on the form-bound constant.

*Proof.* Let \(p_i=w_i/2\) and \(s_i=(1-p_i)^{1/2}\). For every subset \(D\) of electron labels, multiply \(\Psi\) by

$$
\prod_{i\in D}\sqrt{p_i}\prod_{i\notin D}s_i
$$

and retain only the electrons not in \(D\). The squared norms of all branches sum to one, and each retained state remains antisymmetric. Every branch with fewer than \(N\) electrons has energy at least \(e_R(N)\): append the missing electrons in disjoint, diffuse orbitals sent to infinity. Their kinetic and mutual interaction energies tend to zero, while their attraction to the fixed nuclei does not lower the infimum in the limit.

If \(\ell_i\ge\ell_j\), then \(|x_i-x_j|\le2\ell_i\) and

$$
v_{s,\lambda}(x_i-x_j)
\ge c_{s,\lambda}r^{-s}w_i.
$$

The probability that at least one member of a pair is deleted is \(p_i+p_j-p_ip_j\ge(w_i+w_j)/4\). Since \(w_i\ge w_j\), the lost pair repulsion is at least \(c r^{-s}w_iw_j\). Summing over pairs gives a quadratic control \(c r^{-s}(Q^2-Q)\).

Integration by parts in the kinetic energy bounds the localization error using \(|\nabla w_i|\le Cw_i/r\) and \(|\Delta w_i|\le Cw_i/r^2\). The loss of nuclear attraction is bounded by applying the corresponding form inequality to \(\sqrt{w_i}\Psi\) in each coordinate. Its gradient term is absorbed by a fixed fraction of \(T_w\), and its remaining cost is \(C(B+r^{-2})\langle Q\rangle\). The linear term from \(Q^2-Q\) is absorbed into the same cost. Consequently,

$$
cT_w+c r^{-s}\langle Q^2\rangle
\le A_\Psi+C(B+r^{-2})\langle Q\rangle.
\tag{9}
$$

Jensen's inequality and Young's inequality applied to (9) give the first estimate in (7) and \(T_w\le C(1+A_\Psi+r^{s-4})\). The term \(\langle Q\rangle/r^2\) is controlled by the first estimate, again using Young's inequality. Constants depending on fixed \(B\) are absorbed into \(C\). For (8), the extra derivatives of \(e^{-2\lambda\ell_i}\) are bounded by constants depending on \(\lambda\), since \(r\le1\); the pair comparison above uses precisely this factor of \(2\lambda\). This proves the screened version as well. \(\square\)

In the ball \(B_{2r}(b)\), the weights in (6) are bounded below by a positive constant, so (7) also bounds the kinetic energy of a localized electronic density there by \(C(1+A_\Psi+r^{s-4})\). The Lieb-Thirring inequality in dimension \(d\) then yields

$$
\int_{B_{2r}(b)}\rho_\Psi^{1+2/d}
\le C(1+A_\Psi+r^{s-4}).
\tag{10}
$$

# Riesz response away from the endpoint

**Theorem 2 (Riesz local response).** Suppose \(\lambda=0\), \(d\in\{2,3\}\), \(0<s<2d/(d+2)\), and (F) holds uniformly. Then

$$
S_\Psi(b)\le C(1+A_\Psi)^\theta,\qquad
\theta=
\begin{cases}
\displaystyle\frac{6-2s}{12-5s},&d=3,\\[6pt]
\displaystyle\frac12,&d=2.
\end{cases}
\tag{11}
$$

Consequently,

$$
G_R(q;b)\le C\left(q+q^{1/(1-\theta)}\right).
\tag{12}
$$

*Proof.* Let \(L=1+A_\Psi\). The weighted count estimate (7) implies, for the region \(|x-b|\ge r\),

$$
\int_{|x-b|\ge r}\frac{\rho_\Psi(x)}{|x-b|^s}\,dx
\le C\left(\sqrt{L}\,r^{-s/2}+r^{-2}\right).
\tag{13}
$$

For the near region, Hölder's inequality with conjugate exponents \((d+2)/2\) and \((d+2)/d\), (10), and the condition \(s(d+2)/2<d\) give

$$
\int_{B_r(b)}\frac{\rho_\Psi(x)}{|x-b|^s}\,dx
\le C(L+r^{s-4})^{d/(d+2)}
r^{\,2d/(d+2)-s}.
\tag{14}
$$

When \(d=2\), take \(r=1\). Since \(s<1\), the kernel belongs to \(L^2(B_1)\), and (13)--(14) give \(S_\Psi(b)\le C L^{1/2}\).

When \(d=3\), take \(r=L^{-1/(12-5s)}\). The leading near-field term has power

$$
L^{3/5}r^{6/5-s}=L^{(6-2s)/(12-5s)}.
$$

The cutoff contribution from \(r^{s-4}\), the two terms in (13), and the remaining near-field contribution are no larger, since \(s<6/5<2\). This proves (11). Finally, \(V_R(b)\ge0\) and (5) imply

$$
G_R(q;b)\le
\sup_{A\ge0}\{Cq(1+A)^\theta-A\}
\le C'\left(q+q^{1/(1-\theta)}\right),
$$

as claimed. \(\square\)

For \(d=3,s=1\), \(\theta=4/7\) and \(1/(1-\theta)=7/3\), recovering the Coulomb powers under (F). For \(d=2,0<s<1\), the insertion power is \(2\). The restriction \(s<2d/(d+2)\) is exactly the local integrability condition needed for the Hölder step; the endpoint in two dimensions is treated separately below.

# Three-dimensional Yukawa screening

**Theorem 3 (Yukawa response for locally bounded nuclear charge).** Let \(d=3\), \(s=1\), and fix \(\lambda>0\). Suppose

$$
\sup_{y\in\mathbb R^3}\sum_{j:\,R_j\in B_1(y)}Z_j\le K
\tag{15}
$$

uniformly over the family of geometries. Then

$$
S_\Psi(b)\le C_{K,\lambda}(1+A_\Psi)^{4/7},
\qquad
G_R(q;b)\le C_{K,\lambda}(q+q^{7/3}).
\tag{16}
$$

No minimum separation between nuclei is required. The constants are not uniform as \(\lambda\downarrow0\).

*Proof.* First, (15) implies a uniform form bound for the Yukawa nuclear potential. For centers at distance at least one from \(x\), cover the shell \(n\le|x-R_j|<n+1\) by \(C(n+1)^2\) unit balls. Their contribution is bounded by

$$
CK\sum_{n\ge1}(n+1)^2\frac{e^{-\lambda n}}{n}<\infty.
\tag{17}
$$

Thus the far part of \(V_{R,1,\lambda}(x)\) is bounded pointwise by a
constant uniform in \(x\) and in the geometry family.

For the nearby centers, choose a smooth partition of unity \(\{\eta_k\}\)
with \(\sum_k\eta_k^2=1\), subordinate to unit cubes with uniformly
bounded overlap and gradients. The nuclei within distance one of the
support of any \(\eta_k\) lie in a fixed finite union of unit balls, so
their total charge is at most \(CK\). For \(g=\eta_k f\), the
three-dimensional Hardy inequality and Cauchy--Schwarz give
\[
\int\frac{|g(x)|^2}{|x-R_j|}\,dx
\le 2\|g\|_2\|\nabla g\|_2.
\]
Since \(e^{-\lambda|x-R_j|}\le1\), summing this bound with weights
\(Z_j\), whose local sum is at most \(CK\), and applying Young's
inequality yields an arbitrarily small multiple of
\(\|\nabla g\|_2^2\) plus \(C_{\varepsilon,K}\|g\|_2^2\). The partition
obeys the IMS estimate
\[
\sum_k\|\nabla(\eta_k f)\|_2^2
=\|\nabla f\|_2^2
+\int\sum_k|\nabla\eta_k|^2|f|^2
\le\|\nabla f\|_2^2+C\|f\|_2^2.
\]
Summing the local bounds and adding the far-field multiplication bound
therefore gives, for every \(\varepsilon>0\),

$$
\int V_{R,1,\lambda}|f|^2
\le\varepsilon\|\nabla f\|_2^2+C_{\varepsilon,K,\lambda}\|f\|_2^2.
\tag{18}
$$

Thus Lemma 1 applies with common constants.

Take \(L=1+A_\Psi\) and \(r=L^{-1/7}\). On \(B_{2r}(b)\), the Yukawa weight (8) is bounded below by \(c_\lambda\). Equations (7) and (10) imply that the localized kinetic energy and the local \(L^{5/3}\) density integral are at most \(C_\lambda L\). Hölder's inequality therefore bounds the field inside \(B_r(b)\) by \(C_\lambda L^{3/5}r^{1/5}=C_\lambda L^{4/7}\). For \(r\le|x-b|\le1\), \(v_{1,\lambda}(x-b)\le C_\lambda w_i/r\), so (7) gives the same bound.

It remains to control the Yukawa tail. Fix a unit ball \(B_1(y)\) in a shell around \(b\), and apply Lemma 1 with probe center \(y\) and \(r=1\). The weight (8), now centered at \(y\), is bounded below by \(c_\lambda>0\) on \(B_1(y)\). The first estimate in (7), with \(L=1+A_\Psi\), therefore bounds the expected electron count in that ball by

$$
C_\lambda\sqrt L.
$$

Cover the shells \(n\le|x-b|<n+1\) by \(C(n+1)^2\) unit balls and use the Yukawa factor \(e^{-\lambda n}/n\). The resulting series converges and bounds the exterior field by \(C_{K,\lambda}\sqrt L\le C_{K,\lambda}L^{4/7}\). This proves the local estimate; optimization in (5) gives the insertion bound. The series in (17) is not uniformly summable as \(\lambda\downarrow0\), explaining the stated dependence. \(\square\)

# The two-dimensional endpoint \(1/r\)

In \(d=2\), the kernel \(1/|x|\) is the Riesz kernel with \(s=1\). It is not the logarithmic fundamental solution of the two-dimensional Poisson equation.

**Theorem 4 (critical planar Riesz bound).** Assume \(d=2\), \(s=1\), \(\lambda=0\), and the uniform form bound (F). Then

$$
S_\Psi(b)\le C\sqrt{L\log(2+L)},\qquad L=1+A_\Psi,
\tag{19}
$$

and

$$
G_R(q;b)\le C\left(q+q^2\log(2+q)\right).
\tag{20}
$$

*Proof.* Apply the weighted deletion estimate with \(r=1\), and localize to \(B_2(b)\). The two-dimensional Lieb-Thirring inequality gives

$$
\int_{B_1(b)}\rho_\Psi^2\le CL.
\tag{21}
$$

For \(0<\delta<1\), Cauchy-Schwarz on the annulus yields

$$
\int_{\delta<|x-b|<1}\frac{\rho_\Psi(x)}{|x-b|}\,dx
\le C\sqrt{L\log(1/\delta)}.
\tag{22}
$$

For the inner ball, the Hoffmann-Ostenhof inequality and the local
kinetic estimate from (7) give
\(\|\sqrt{\rho_\Psi}\|_{H^1(B_1)}^2\le CL\). The bounded-domain
embedding \(H^1(B_1)\hookrightarrow L^6(B_1)\) therefore gives
\[
\|\rho_\Psi\|_{L^3(B_1)}
=\|\sqrt{\rho_\Psi}\|_{L^6(B_1)}^2
\le C\|\sqrt{\rho_\Psi}\|_{H^1(B_1)}^2
\le CL.
\]
This is the density estimate used for the inner-ball potential:

$$
\int_{|x-b|<\delta}\frac{\rho_\Psi(x)}{|x-b|}\,dx
\le CL\,\delta^{1/3}.
\tag{23}
$$

The exterior \(|x-b|\ge1\) is bounded by \(C\sqrt L\) using (13) with \(r=1\). Taking \(\delta=L^{-2}\) for \(L\ge2\), and enlarging the constant for \(1\le L<2\), proves (19).

For (20), set \(A=A_\Psi\) in (5). If \(0<q\le1\), use \(\sqrt{A\log(3+A)}\le\varepsilon A+C_\varepsilon\) with fixed sufficiently small \(\varepsilon\); the supremum is then \(O(q)\). If \(q\ge1\), the range \(A\le1\) again contributes \(O(q)\). For \(A\ge1\), positivity of \(Cq\sqrt{(1+A)\log(3+A)}-A\) implies \(A\le C'q^2\log(3+A)\). Using \(\log(3+A)\le C\sqrt A\) first gives \(A\le C''q^4\), hence \(\log(3+A)\le C'''\log(2+q)\). Substituting this back gives \(A\le C''''q^2\log(2+q)\). Maximizing with this bound gives (20). The square root in (19) covers the product \(L\log(2+L)\); this is why the energy estimate has one logarithm, not its square. \(\square\)

# Discussion and limitations

The exponents in Theorem 2 are the powers produced by the weighted local-kinetic estimate and the Riesz-kernel Hölder step. We do not prove that these exponents are optimal outside the three-dimensional Coulomb scaling case, and we do not claim that the logarithm in Theorem 4 is necessary.

The local unit-ball charge condition in Theorem 3 supplies two distinct controls: a uniform form bound near the nuclei and an exponentially summable far field. Neither is uniform in the unscreened limit. The Riesz theorem instead assumes the form bound directly, so it applies to unscreened interactions but does not cover arbitrary families whose form constants diverge.

The present paper does not address positive temperature. In particular, none of the zero-temperature variational estimates above is asserted for a Gibbs state or a thermodynamic limit.

## Data availability {.unnumbered}

No numerical or computational data were generated or used in this analytical work.

## Conflict of interest {.unnumbered}

The author declares no conflict of interest.

## References {.unnumbered}

1. E. H. Lieb and W. E. Thirring, “Bound for the Kinetic Energy of Fermions Which Proves the Stability of Matter,” *Physical Review Letters* **35**, 687–689 (1975), doi:10.1103/PhysRevLett.35.687.
2. OpenAI, “Uniform excess charge for Coulomb molecules and the outer radius of neutral atoms,” preprint (2026), doi:10.83295/yt26-7h7t.
3. N. S. Landkof, *Foundations of Modern Potential Theory*, translated by A. P. Doohovskoy, Grundlehren der mathematischen Wissenschaften, vol. 180 (Springer-Verlag, Berlin, 1972).
4. A. Villar García, “Local Response Bounds for Positive-Charge Insertion in Mobile Coulomb Systems,” *Journal of Mathematical Physics*, manuscript no. JMP26-AR-03959 (under review).
5. E. H. Lieb and W. E. Thirring, “Inequalities for the moments of the eigenvalues of the Schrödinger Hamiltonian and their relation to Sobolev inequalities,” in *Studies in Mathematical Physics* (Princeton University Press, Princeton, 1976), pp. 269–303.
6. A. Villar García, “Local Response in Coulomb Systems with Fixed Nuclei: Quantum and Thomas-Fermi Bounds,” *Journal of Mathematical Physics*, manuscript no. JMP26-AR-03974 (under review).
