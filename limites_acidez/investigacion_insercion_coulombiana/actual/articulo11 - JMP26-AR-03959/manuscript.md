---
title: "Local Response Bounds for Positive-Charge Insertion in Mobile Coulomb Systems"
author:
  - Alfonso Villar García
affiliation: "Independent Researcher, Santiago de Compostela, A Coruña, Spain"
date: ""
abstract: |
  We study the insertion of a positive point charge into a mobile Coulomb system without a neutrality assumption. For every normalized precursor state with energy excess \(\mathcal A\) above its spectral bottom and every point \(b\), we prove the local response bound \(-\langle\Phi(b)\rangle\le C(1+\mathcal A)^{4/7}\). It implies the uniform insertion estimate \(0\le D-B(q)\le C(q+q^{7/3})\) for every \(q\ge0\), for either a fixed source or a mobile source of positive mass. The exponent \(7/3\) is sharp in the full class considered. The proof combines a species-balanced stability estimate, a fermionic two-channel comparison, and a scale-dependent decomposition of the Yukawa kernel. The fixed charge-two problem for hydrogen is an immediate corollary. No minimizing eigenstate, neutrality condition, or prior particle separation is assumed.
keywords:
  - Coulomb systems
  - nuclear insertion
  - local response
  - stability of matter
  - Lieb--Thirring inequality
---

**Keywords:** Coulomb systems; nuclear insertion; local response; stability of matter; Lieb–Thirring inequality

## 1 Model and main results

Let \(D\) be the spectral bottom of the mobile precursor and \(\mathcal A=\langle H\rangle-D\) the excess energy of a normalized state. For every point \(b\in\mathbb R^3\), the expected attractive part of the signed Coulomb field obeys

$$
 -\langle\Phi(b)\rangle\le C(1+\mathcal A)^{4/7}.
$$

The constant depends only on the lower nuclear mass bound \(m_0\), the charge bounds \(z_-,z_+\), the fixed electronic spin degeneracy \(g_s\), and the fixed auxiliary profiles. It is independent of \(M,N\), the geometry, the state, \(b\), and the inserted charge. Here \(\Phi(b)\) is the potential of the mobile signed charge distribution at \(b\), defined below.

**Theorem 1 (positive-charge insertion).** Let \(B(q)\) be the spectral bottom after adding a fixed point source of charge \(q\ge0\), with all mobile particle counts unchanged. Then

$$
0\le D-B(q)\le C\bigl(q+q^{7/3}\bigr).
\tag{1}
$$

The same estimate holds for a mobile source of any fixed positive mass. For hydrogen with \(M\) labeled protons and \(N=M+2\) electrons, taking \(q=2\), \(z_j=1\), and \(m_0=m_p\) gives the uniform charge-two insertion bound.

In particular, for every finite \(Q\),
\[
\sup_{\mathcal S}\ \sup_{0\le q\le Q}
\bigl(D_{\mathcal S}-B_{\mathcal S}(q)\bigr)
\le C\bigl(Q+Q^{7/3}\bigr)<\infty,
\]
where \(\mathcal S\) ranges over all precursors satisfying the hypotheses above. At \(Q=2\), this is a size-independent \(O(1)\) bound; it neither asserts that the gain tends to zero with system size nor supplies a numerical value for \(C\).

The charge \(q\) enters only after the local response estimate has been proved. A large attractive field at a point must be paid for by the precursor state's excess energy. The proof first establishes this response bound for arbitrary states, then optimizes the scalar inequality in \(q\). In the local comparison, positive-field branches receive electrons and negative-field branches receive minimal-charge nuclei. The number of auxiliary particles is proportional to the field fluctuation; their quadratic Coulomb cost competes with the Pauli kinetic cost \(k^{5/3}\). The construction preserves full electronic antisymmetry through a two-channel Fock-space rotation.

Earlier work established uniform proton-insertion bounds, higher-charge estimates, and related deletion and chemical-potential comparisons [1,2,4,5]. The fixed-source charge-two question was isolated in [3]. The result here strengthens that setting by deriving a local response estimate for arbitrary precursor ionization and then allowing arbitrary positive inserted charge.

## 2 Model and notation

We use atomic units in \(\mathbb R^3\) and the \(H^1\) form domain. The precursor contains \(M\) labeled mobile nuclei with charges \(0<z_-\le Z_j\le z_+<\infty\) and masses \(m_j\ge m_0>0\), and \(N\) electrons of mass one with a fixed finite spin degeneracy \(g_s\). The integers \(M,N\ge0\) are arbitrary, with no neutrality condition. The wave function is fully antisymmetric in the electronic variables; no exchange symmetry is imposed on nuclei. Write \(v(x)=|x|^{-1}\), \(z_i=-1\) for electrons, and \(z_i=Z_j\) for nucleus \(j\). Let

$$
H=T+U,\qquad
T=\sum_i\frac{-\Delta_i}{2m_i},\qquad
U=\sum_{i<j}z_i z_jv(x_i-x_j),
\tag{2}
$$

and define the signed mobile charge measure and its potential by

$$
 D=\inf\sigma(H),\qquad \mu=\sum_i z_i\delta_{x_i},\qquad
\Phi(b)=\int v(x-b)\,d\mu(x).
\tag{3}
$$

For a fixed source of charge \(q\ge0\) at the origin, set
\(B(q)=\inf\sigma(H+q\Phi(0))\). A mobile source of mass \(m>0\) is described by adding its kinetic energy and the interaction \(q\Phi(y)\), where \(y\) is its position. Self-energies of inserted sources are excluded. The infima may be dissociation thresholds and need not be eigenvalues. Separation of compactly supported trials gives \(B(q)\le D\).

For a normalized precursor state \(\Psi\), write

$$
\mathcal A=\langle H\rangle_\Psi-D\ge0.
\tag{4}
$$

For the relative estimates, set

$$
L=1+\mathcal A.
\tag{5}
$$

Brackets denote expectations over spins and all mobile coordinates. Positive constants \(c,C\) may change from line to line and depend only on \(m_0,z_-,z_+,g_s\) and fixed auxiliary profiles unless stated otherwise. In particular, no uniform constant depends on \(M,N\), the geometry, the state, \(b\), or \(q\).

## 3 Smooth weights and local fields

Let \(b\in\mathbb R^3\) be any center. First choose \(R\ge1\) sufficiently large and then \(0<t<1/4\) sufficiently small. Set

$$
g(x)=\left(1+\frac{|x-b|^2}{R^2}\right)^{-4},
\qquad f=tg,\qquad d=\sqrt f,\qquad s=\sqrt{1-f}.
\tag{6}
$$

We have \(|\nabla g|\le Cg/R\), \(|\nabla^2g|\le Cg/R^2\), and on cubes of fixed side length the ratio of the maximum to the minimum of \(g\) is bounded uniformly in \(b\) and \(R\). The survival amplitude of each particle is \(s\); for a pair of old particles, the fraction no longer counted is

$$
L_{ij}=f_i+f_j-f_if_j.
\tag{7}
$$

The point measure of the mobile charges, excluding the source, is

$$
\mu=\sum_i z_i\delta_{x_i}.
\tag{8}
$$

We split the Coulomb kernel into a regular part and a Yukawa part with screening length one:

$$
Y(r)=\frac{e^{-r}}r,\qquad K=v-Y,\qquad K(0)=1,
\qquad \phi=K*\mu,\qquad \psi=Y*\mu=-\Delta\phi.
\tag{9}
$$

In the distributional sense, \(4\pi\mu=(1-\Delta)\psi\). For each finite system, \(\phi\) is bounded and \(\nabla\phi,\psi\in L^2(\mathbb R^3)\). Indeed, \(\nabla K\) is bounded near the origin and \(O(r^{-2})\) at infinity, while \(Y\in L^2\).

Define

$$
F=\int g\bigl(|\nabla\phi|^2+\psi^2\bigr),\qquad
H_b=\int g\phi^2,
\tag{10}
$$

$$
n=\sum_i g_i,\qquad
P=\sum_{j\in{\rm nuc}}\frac{g(R_j)}{\operatorname{dist}_j},
\qquad
T[g]=\sum_i\int g_i\frac{|\nabla_i\Psi|^2}{2m_i}.
\tag{11}
$$

In \(P\), \(\operatorname{dist}_j\) is the distance from nucleus \(j\) to its nearest other mobile nucleus; if there is no other nucleus, its reciprocal is defined to be zero. The main quantity is

$$
X(b)=T[g]+\langle P+F\rangle,\qquad
X_*=\sup_b X(b),\quad H_*=\sup_b\langle H_b\rangle,\quad
n_*=\sup_b\langle n\rangle.
\tag{12}
$$

For each fixed system and state these suprema are finite; this preliminary finiteness is not used as a uniform bound.

### 3.1 The count is lower order

For every \(\delta>0\), we have

$$
n_*\le\delta X_*+C_{\delta,R}.
\tag{13}
$$

For the nuclei, in each unit cube containing \(q\ge2\) particles, subdividing each edge into \(\lfloor(q/2)^{1/3}\rfloor\) parts leaves at least \(q/2\) labels accompanied in their subcube. The sum of reciprocal distances is at least \(cq^{4/3}\). Local comparability of \(g\), together with \(q\le\delta' q^{4/3}+C_{\delta'}\), allows us to sum over cubes and pay for the count with an arbitrarily small multiple of \(P\), plus a constant.

For the electrons, use a cutoff equal to one on each unit cube and supported in the triple cube. The Lieb–Thirring inequality applied to the localized electronic density matrix controls the \(5/3\)-moment of the mean count by the localized kinetic energy plus the mean count in the triple cube. The density matrix remains between zero and one. Hölder on the cube, local comparability of \(g\), finite overlap, and Young's inequality with an arbitrary coefficient yield (13); the sum of the maxima of \(g\) over the cubes is \(O(R^3)\).

## 4 The regular part of the potential

For \(W=K\) or \(Y\), let

$$
Q(W)=\sum_{i<j}L_{ij}z_i z_jW(x_i-x_j).
\tag{14}
$$

For \(R\) sufficiently large and \(t\) sufficiently small, with independent thresholds, we prove

$$
Q(K)\ge ctF-Ct\frac{H_b}{R^2}-Ctn.
\tag{15}
$$

Let

$$
D_K(\nu)=\iint K(x-y)\,d\nu(x)\,d\nu(y),
$$

so the exact expansion, including the diagonal correction, is

$$
Q(K)=t\int g\phi\,d\mu-\frac{t^2}{2}D_K(g\mu)
-\frac12\sum_i z_i^2(2f_i-f_i^2).
\tag{16}
$$

Since the nuclear charges are uniformly bounded, the final sum is bounded below by \(-Cn\). Integrating the equation for \(\phi\) by parts in the first term gives

$$
4\pi\int g\phi\,d\mu
=F+\int\phi\,\nabla g\cdot\nabla\phi
-\int\psi(2\nabla g\cdot\nabla\phi+\phi\Delta g).
\tag{17}
$$

By Cauchy–Schwarz and the derivative bounds on \(g\), the first error is bounded by \(F/8+CH_b/R^2\); the other two cost \(CF/R\) and \(F/8+CH_b/R^4\). For \(R\) sufficiently large, a positive fraction of \(F\) remains.

The second-order term cannot be paid for by \(H_b\). For smooth, compactly supported \(u\), define

$$
\mathcal E(u)=\int\bigl(|\nabla u|^2+|\Delta u|^2\bigr).
$$

The product rule and Hardy's inequality centered at \(b\) imply

$$
\int \frac{|\nabla(gu)|^2+|\Delta(gu)|^2}{g}\le C\mathcal E(u).
\tag{18}
$$

Terms without derivatives of \(u\) are controlled by \(\int g|u|^2/R^2\) and \(g/R^2\le |x-b|^{-2}\). Testing the equation for \(\phi\) against \(gu\) gives

$$
4\pi\left|\int gu\,d\mu\right|
\le C\sqrt F\sqrt{\mathcal E(u)}.
\tag{19}
$$

Taking \(u=K*(g\mu)\) gives \(\mathcal E(u)=4\pi D_K(g\mu)\) and \(D_K(g\mu)\le CF\). This choice is justified by approximation in the \(\mathcal E\)-norm through truncation at infinity and regularization; point evaluations are continuous in this norm because \((|\xi|^2+|\xi|^4)^{-1}\) is integrable in three dimensions. Thus, for small \(t\), the term \(t^2D_K(g\mu)\) is absorbed, proving (15).

## 5 The Yukawa singularity and pair signs

### 5.1 A commutator identity

Set \(h=\sqrt{2f-f^2}\). Then

$$
L_{ij}=h_i h_j+\frac12(f_i-f_j)^2+\frac12(h_i-h_j)^2.
\tag{20}
$$

The two squared differences, weighted by \(z_i z_j\), have no fixed sign; estimating them term by term in absolute value could cost the square of the local count. For \(u=f\) or \(u=h\), define

$$
J(u)=\sum_{i<j}z_i z_j(u_i-u_j)^2Y_{ij}.
\tag{21}
$$

With \(A=1-\Delta\), the fundamental identity is

$$
4\pi J(u)=\int|\nabla u|^2\psi^2-\|[A,u]\psi\|_{-1}^2,
\tag{22}
$$

where the squared norm is the pairing with \(A^{-1}\). To prove it, regularize \(\mu\) by convolution. Since \(A\psi=4\pi\mu\), the regularized pair side is

$$
\langle u^2\psi,A\psi\rangle-\langle uA\psi,A^{-1}uA\psi\rangle.
$$

Substitute \(uA\psi=A(u\psi)-[A,u]\psi\). Integration by parts gives
\(\langle u\psi,[A,u]\psi\rangle=\int|\nabla u|^2\psi^2\), and
\([A,u]\psi=-2\nabla\cdot(\psi\nabla u)+\psi\Delta u\). Duality with \(H^1\) yields

$$
\|[A,u]\psi\|_{-1}^2
\le C\int\bigl(|\nabla u|^2+|\Delta u|^2\bigr)\psi^2.
\tag{23}
$$

For \(u=f,h\), \(|\nabla u|+|\Delta u|\le C\sqrt{tg}/R\), hence \(J(u)\ge-CtF/R^2\). Removing the regularization, \(\psi\) converges in \(L^2\), and the compensated pair kernel converges by continuity.

### 5.2 Representation by ball overlaps

For the pairs \(h_i h_j\), use the representation of Yukawa as a positive mixture of ball-overlap kernels. If \(\Omega_l(r)\) is the common volume of two balls of diameter \(l\) whose centers are separated by \(r\), then

$$
Y(r)=\int_r^\infty\beta(l)\Omega_l(r)\,dl,\qquad
\beta(l)=\frac{2e^{-l}(8+8l+4l^2+l^3)}{\pi l^5},
\tag{24}
$$

where

$$
\Omega_l(r)=\frac{\pi(2l+r)(l-r)^2}{12}\quad (r<l),
\qquad \Omega_l(r)=0\quad(r\ge l).
$$

Indeed, two derivatives in \(r\) give \(\pi r/2\) for \(r<l\), with no boundary terms because \(\Omega_l\) and its first derivative vanish at contact. Also, \(\beta(l)=-(2/\pi)(Y''(l)/l)'\); both expressions decay at infinity.

Suppose a ball contains \(p\) nuclei and \(e\) electrons. The weighted pair sum is one half the square of the weighted charge minus one half the sum of \(z_i^2h_i^2\). For \(l\le1\) and \(R\) large, the largest \(h_i\) in the ball is at most \(1.1\) times the smallest, by the bound on \(|\nabla\log h|\). After dividing the weights by their minimum, the effective nuclear charges lie in a fixed positive interval depending only on \(z_-,z_+\); the electron weights lie in a fixed bounded interval. A three-case count gives

$$
\sum_{i<j}z_i z_jh_ih_j
\ge c\,\mathbf1_{\{p\ge2\}}\sum_{j\in p}h_j^2
-C\,\mathbf1_{\{p\ge1\}}\sum_{i\in e}h_i^2.
\tag{25}
$$

For \(p\ge2\) and \(e\le\alpha p\), with \(\alpha>0\) sufficiently small depending only on the charge bounds, the nuclear repulsion dominates and gives the positive term in (25). If \(e\ge A p\), for \(A\) sufficiently large the electronic repulsion dominates the nuclear attraction. In the intermediate range \(e\) and \(p\) are comparable, so the negative contribution is bounded by the electron-count term in (25). The cases \(p=0\) and \(p=1,e=0\) are immediate. For \(l>1\), it suffices to use the negative diagonal \(-C\sum_i z_i^2h_i^2\), whose integrated cost is \(O(tn)\) by the decay of \(\beta\).

Integrate over the ball centers and then over \(l\) with weight \(\beta\). If a nucleus has a neighbor at distance \(a\le1/4\), the centers containing the pair have volume at least \(cl^3\) when \(2a\le l\le4a\), and \(\beta(l)\ge cl^{-5}\) there. The contribution per label is at least \(h_j^2/a\). Mutual pairs may count for both labels because the local term sums over nuclei. For \(a>1/4\), the cost is absorbed into \(Ctn\). For an electron at distance \(\rho\) from its nearest nucleus, unfavorable centers require \(l\ge\rho\), have volume at most \(Cl^3\), and satisfy \(\beta(l)\le Cl^{-5}\). Their cost is at most \(Ch_i^2/\rho\); if there are no nuclei, set \(1/\rho=0\). Using \(tg\le h^2\le2tg\) and (22), we obtain

$$
Q(Y)\ge ctP-Ct\left(n+\frac{F}{R^2}
+\sum_{i\in e}\frac{g_i}{\rho_i}\right).
\tag{26}
$$

### 5.3 Absorbing the electronic singularities

For every \(\alpha>0\),

$$
\left\langle\sum_{i\in e}
\frac{g_i}{\operatorname{dist}_{\rm nuc}(x_i)}\right\rangle
\le\alpha T[g]+C_\alpha(1+\langle n\rangle).
\tag{27}
$$

Fix the nuclear coordinates and apply the Lieb–Thirring inequality to the conditional electronic density matrix, localized by cutoffs equal to one on each unit cube and vanishing outside the triple cube. For \(W=(1/\operatorname{dist}_{\rm nuc}-1)_+\), the local integral of \(W^{5/2}\) is bounded by a constant per nucleus at distance at most one, by summing integrals of \((v-1)_+^{5/2}\). Hölder's and Young's inequalities pay for the potential with an arbitrary fraction of the localized kinetic energy and the cube count. Multiply by the local maximum of \(g\) and sum; the triple cutoffs have bounded overlap and each nucleus contributes at most a constant times its own weight. If there are no nuclei, the left side vanishes. Integrating the fibers proves (27), including for correlated states.

Combining (15), (26), and (27), and choosing \(\alpha\) small and \(R\) large enough to absorb \(F/R^2\), gives

$$
T[g]+t^{-1}\langle Q(v)\rangle
\ge cX(b)-C\left(1+\langle n\rangle+\frac{\langle H_b\rangle}{R^2}\right),
\tag{28}
$$

where \(Q(v)=Q(K)+Q(Y)\).

## 6 Variational comparison for both signs

### 6.1 Smoothed field and scalar localization

Let \(\omega\) be the translate to the unit cube centered at \(b\) of the product of three one-dimensional densities, each the normalized square of a smooth nonnegative function compactly supported in \((-1/2,1/2)\). Define

$$
 \eta=\frac{g\omega}{\int g\omega},\qquad V=v*\eta,\qquad
D_\eta=\int\eta V,\qquad
B_b=\int s^2V\,d\mu.
\tag{29}
$$

\(B_b\) is a configuration variable, not an insertion energy. The inserted charge does not enter this definition. Smoothness gives \(|V(x)|\le C/(1+|x-b|)\), \(|\nabla V(x)|\le C/(1+|x-b|)^2\), and \(|\nabla g|\le C/(1+|x-b|)\). On the cube, \(g\ge c>0\); hence \(\eta\), its first two derivatives, \(\|\nabla\sqrt\eta\|_2\), and \(D_\eta\) are uniformly bounded for \(R\ge1\). The stated bounds on \(V\) follow from local integration and decay at infinity.

Choose a smooth quadratic partition of unity \(\chi_l^2\) on the real line, indexed by \(l\in\mathbb Z\), with support \(|u-l|\le1\). It can be obtained by translating a positive cutoff supported in \((-1,1)\) and equal to one on \([-\tfrac12,\tfrac12]\), then normalizing by the square root of the sum of squares. Let \(\Psi_l=\chi_l(B_b)\Psi\). Each branch remains antisymmetric, and only finitely many branches are nonzero for a finite system. The IMS formula gives the cost

$$
I\le C\left\langle\sum_i(1+|x_i-b|)^{-4}\right\rangle
\le Cn_*.
\tag{30}
$$

The first inequality follows by differentiating \(B_b\) with respect to one coordinate at a time and using the boundedness of \(\sum_l|\chi_l'|^2\). The second follows by partitioning into unit cubes: the mean count in each cube is bounded by \(Cn_*\), and the maxima of the weight with exponent four are summable.

### 6.2 Two-channel lemma

Apply the lemma of Appendix A to each normalized branch. For every \(k\ge0\) and incoming charge \(u\in\{-1,z_-\}\), there is a mixed output state with mean energy \(E'\) satisfying

$$
D-Ck\le E',
\tag{31}
$$

$$
E'\le K_s+\langle U_a\rangle_l+uk\langle B_b\rangle_l
+\frac{u^2k^2D_\eta}{2}+Ck+Ct^{-2/3}k^{5/3}.
\tag{32}
$$

\(U_a\) is the original potential with each mobile charge \(z_i\) replaced by \(a_i z_i\), where \(a_i=1-tg_i=s_i^2\). \(K_s\) sums the kinetic energies of \(\nabla_i(s_i\Psi_l)\) in the normalized branch. The quadratic Coulomb cost is \(u^2k^2D_\eta/2\); the \(Ck\) term includes the uniform spectral cost and the positive-species packet cost. The lower bound \(D-Ck\), uniform in \(t\), follows from the sectorwise excess estimate in Appendix A.

For \(l>0\), take \(u=-1\); for \(l<0\), take \(u=z_-\). Set

$$
k=\left\lfloor\frac{|l|}{|u|(1+D_\eta)}\right\rfloor,
\tag{33}
$$

and set \(k=0\) if \(l=0\). The support condition gives \(uk\langle B_b\rangle_l\le-|u|k|l|+|u|k\), up to a rounding error of linear order. Combining the linear and quadratic terms leaves a negative quadratic contribution with coefficient \(-(2+D_\eta)/(2(1+D_\eta)^2)\), independent of \(u\). Since \(5/3<2\), Young's inequality absorbs \(Ct^{-2/3}|l|^{5/3}\le\lambda l^2+C_\lambda t^{-4}\); the \(Ck\) and rounding terms are also of linear order. This yields \(-c\langle B_b^2\rangle_l+C_t\), with \(c>0\) independent of \(t\). We do not replace the mean of a square by the square of a mean; we use \(|B_b-l|\le1\) on each branch.

### 6.3 Summing the branches

Multiply the inequalities by the squared branch norms and sum. The potential terms reconstruct the original state exactly. For the kinetic energy,

$$
K_s(\Psi)=T-tT[g]
+\sum_i\left\langle
\frac{|\nabla s_i|^2+t\Delta_i g/2}{2m_i}
\right\rangle.
\tag{34}
$$

The final term has absolute value at most \(Ct\langle n\rangle/R^2\). The loss in the old potential is \(Q(v)\). Moving this loss to the other side, applying (28), using \(\langle H\rangle=D+\mathcal A\), and including the IMS cost gives

$$
ctX(b)+c'\langle B_b^2\rangle
\le \mathcal A+Ct\frac{\langle H_b\rangle}{R^2}+Cn_*+C_t.
\tag{35}
$$

The coefficients \(c,c'>0\) are uniform for sufficiently large \(R\) and sufficiently small \(t\). Appendix A gives the fermionic construction and spectral cost that justify (31)–(32).

## 7 Absorption and control of the compact moment

### 7.1 The mean field controls the local constant

Write

$$
Z_*=\sup_b\langle B_b^2\rangle,\qquad
\overline B_b=\int V\,d\mu.
$$

By the equation for \(\phi\), or by using \(v=K+Y\),

$$
\overline B_b=\int(\eta-\Delta\eta)\phi.
\tag{36}
$$

The weight \(\eta-\Delta\eta\) is supported in the unit cube centered at \(b\), has mass one, and has fixed \(L^2\) norm. Subtracting the mean of \(\phi\) on the cube and applying Poincaré's and Cauchy–Schwarz inequalities gives, for each unit cube \(Q\) centered at \(y\),

$$
\int_Q\phi^2\le C\left(\overline B_y^2+\int_Q|\nabla\phi|^2\right).
\tag{37}
$$

Since \(B_b=\int(1-tg)V\,d\mu\), the difference \(\overline B_b-B_b=t\int gV\,d\mu\). The dual estimate (19), applied to \(V\), gives \(|\int gV\,d\mu|^2\le CF\), since \(\mathcal E(V)\) is finite and translation invariant. Therefore,

$$
\sup_b\langle\overline B_b^2\rangle\le C(Z_*+t^2X_*).
\tag{38}
$$

For a fixed center \(b\), multiply (37) by the maximum of \(g\) on each cube. The gradient integrals sum to at most \(CF\), by local comparability of \(g\); the squared means cost at most \(CR^3\) times their supremum. Hence,

$$
H_*\le CX_*+CR^3(Z_*+t^2X_*).
\tag{39}
$$

### 7.2 Order of parameter choices

The terms on the left of (35) are nonnegative. Taking suprema separately, at a cost of at most a factor two, dividing by \(t\), and substituting (39) gives

$$
X_*+\frac{Z_*}{t}
\le C(R^{-2}+Rt^2)X_*+CRZ_*
+C\frac{n_*}{t}+\frac{\mathcal A}{t}+C_{t,R}.
\tag{40}
$$

The unsubscripted constant \(C\) does not grow with \(R\) or \(1/t\). First choose \(R\) large enough that \(C/R^2\le1/4\) and the preceding conditions hold. Next choose \(t\) small enough that \(CRt^2\le1/4\), \(CRt\le1/2\), and the estimates in Sections 4 and 5 apply. Finally, apply (13) with \(\delta\) small enough that \(C\delta/t\le1/4\). After absorption, \(X_*,Z_*,n_*,H_*\le CL\). The constants \(R,t\) are fixed in this order and do not depend on the state or the particle counts. For each fixed finite system, the suprema are finite before absorption by Hardy's inequality, boundedness of \(K\), integrability of the weights, and finiteness of the kinetic energy.

### 7.3 Intermediate-scale charge control

Let \(N_{\rm nuc}(Q)\) and \(N_e(Q)\) be the nuclear and electron counts in a unit cube \(Q\). The nearest-neighbor estimate and the localized Lieb–Thirring inequality used in (13) give

$$
\langle N_{\rm nuc}(Q)^{4/3}\rangle\le CL,\qquad
\langle N_e(Q)\rangle^{5/3}\le CL.
\tag{41}
$$

Summing the weighted cube counts, whose weights have finite total mass for fixed \(R\), yields \(n_*\le CL^{3/4}\). This sublinear count controls the diagonal term in the next scale decomposition.

### 7.4 The single-scale response bound

The local estimates already obtained give a direct, weaker response bound that suffices when the inserted charge is restricted to a bounded interval. Write \(\Phi=\phi+\psi\), where \(\phi=K*\mu\) and \(\psi=Y*\mu\). On the ball of radius two centered at \(b\), the weight \(g\) is bounded below. Equations (35) and (40) therefore control, in expectation, the local \(H^2\)-norm of \(\phi\) by \(CL\). Multiplying by a smooth cutoff supported in that ball and using \(H^2(\mathbb R^3)\hookrightarrow L^\infty(\mathbb R^3)\) gives
\[
\langle|\phi(b)|^2\rangle\le CL,\qquad
|\langle\phi(b)\rangle|\le C\sqrt L.
\]

Let \(\rho_e\) be the one-particle electronic density. The localized Lieb--Thirring estimate used in Section 7.3 gives \(\int_Q\rho_e^{5/3}\le CL\) on every unit cube \(Q\). Hölder's inequality and the exponential decay of \(Y(r)=e^{-r}/r\) yield
\[
\int_{\mathbb R^3}Y(x-b)\rho_e(x)\,dx
\le CL^{3/5}\sum_Q\|Y(\cdot-b)\|_{L^{5/2}(Q)}
\le CL^{3/5}.
\]
The sum is finite uniformly in \(b\): the singularity is locally in \(L^{5/2}\), and the norms on distant cube layers decay exponentially. The nuclear part of \(\psi\) is nonnegative, so discarding it proves the single-scale estimate
\[
-\langle\Phi(b)\rangle\le C(1+\mathcal A)^{3/5}.
\]
For a fixed source, this alone gives
\[
D-B(q)
=\sup_{\|\Psi\|=1}\bigl(D-\langle H+q\Phi(0)\rangle_\Psi\bigr)
\le\sup_{x\ge0}\{Cq(1+x)^{3/5}-x\}
\le C(q+q^{5/2}).
\]
The same fiber argument applies to a mobile source. This is the one-scale uniform-in-size conclusion; the next subsection refines the local exponent and hence the large-\(q\) power.

### 7.5 Scale-dependent response at a point

For \(0<a\le1/2\), split the Yukawa kernel as

$$
Y=Y_a+W_a,\qquad
Y_a(r)=\frac{e^{-r/a}}r,\qquad
W_a(r)=\frac{e^{-r}-e^{-r/a}}r.
$$

The Fourier transform of \(W_a\) is
\(4\pi[(|\xi|^2+1)^{-1}-(|\xi|^2+a^{-2})^{-1}]\ge0\), and \(W_a(0)=a^{-1}-1\). Define
\(\mathcal D_a(\nu)=\iint W_a(x-y)\,d\nu(x)\,d\nu(y)\). Apply this split only to the \(h_i h_j\) term after the commutator identity (22). In particular, keep the difference terms from (20) together as the original commutators \(J(f)\) and \(J(h)\). With
\[
Q_a^{\rm short}=\sum_{i<j}z_i z_jh_ih_jY_a(x_i-x_j),
\]
the exact decomposition of the Yukawa contribution is
\[
Q(Y)=\frac12\mathcal D_a(h\mu)-\frac{W_a(0)}2\sum_i z_i^2h_i^2
+Q_a^{\rm short}+\frac12J(f)+\frac12J(h).
\]
The diagonal is bounded below by \(-Ct\,n/a\), since \(W_a(0)\le a^{-1}\), \(h_i^2\le2tg_i\), and the charges are uniformly bounded. For the \(Y_a\) pair term, the ball-overlap argument from (26) applies to these \(h_i h_j\) weights: discard the nonnegative nuclear--nuclear and electron--electron contributions, and bound the electron--nucleus loss from balls of radius \(l\) by \(C g_i/\rho_i\) after integration in \(l\). Indeed, unfavorable balls must have \(l\ge\rho_i\), and \(\beta_a(l)\le Cl^{-5}\), so their integrated weight is bounded by \(C\int_{\rho_i}^1l^{-2}\,dl\le C/\rho_i\); the \(l>1\) contribution is \(O(n)\), since \(\int_1^\infty l^3\beta_a(l)\,dl\le C\). Thus
\[
\langle Q_a^{\rm short}\rangle
\ge-Ct\left(\langle n\rangle+
\left\langle\sum_{i\in e}\frac{g_i}{\rho_i}\right\rangle\right).
\]
By (27), the electronic loss costs at most an arbitrarily small multiple of \(\langle T[g]\rangle\), plus \(C(1+\langle n\rangle)\), and hence is \(O(L)\) in expectation. The commutator terms remain those for \(Y\), not \(Y_a\); (22)--(23) give \(J(f)+J(h)\ge-CtF/R^2\). Together with (15), these estimates give
\[
\langle Q(v)\rangle\ge \frac12\langle\mathcal D_a(h\mu)\rangle
-Ct\left(\frac{\langle n\rangle}{a}+\langle n\rangle
+\frac{\langle F\rangle+\langle H_b\rangle}{R^2}
+\left\langle\sum_{i\in e}\frac{g_i}{\rho_i}\right\rangle\right)
+ct\langle F\rangle.
\]

For the complementary upper bound on \(\langle Q(v)\rangle\), attenuate the precursor without injecting particles using the two-channel construction in A.2 with an empty auxiliary channel. After tracing out the deleted channel, sum over the retained nuclear-label sets and the electronic particle-number sectors. This gives a normalized mixture of antisymmetric sector states. Each sector contains a subset of the original labels, so restoring the missing particles by separation shows that its spectral bottom is at least \(D\). Averaging their trial energies therefore gives
\[
D\le K_s+\langle U-Q(v)\rangle.
\]
The kinetic trace is \(K_s\), and each old pair is retained with weight \(s_i^2s_j^2=1-L_{ij}\), which gives the displayed potential. By (34),
\(K_s=\langle T\rangle-t\langle T[g]\rangle+O(t\langle n\rangle/R^2)\).
Since \(\langle H\rangle=D+\mathcal A\), it follows that
\(\langle Q(v)\rangle\le\mathcal A+Ct\langle n\rangle/R^2\le CL\).
Now use the preceding lower bound, (27), and the established bounds
\(\langle T[g]\rangle,\langle F\rangle,\langle H_b\rangle,\langle n\rangle\le CL\).
After dividing by the fixed \(t>0\), the diagonal term contributes
\(C\langle n\rangle/a\). Equation (41) gives
\(\langle n\rangle\le CL^{3/4}\). Consequently,

$$
\langle\mathcal D_a(h\mu)\rangle
\le C\left(L+\frac{L^{3/4}}a\right).
\tag{42}
$$

Positive definiteness and Cauchy–Schwarz for \(\mathcal D_a\), applied to \(h\mu\) and \(\delta_b\), give

$$
\left\langle\left|\int W_a(x-b)h(x)\,d\mu(x)\right|^2\right\rangle
\le Ca^{-1}\left(L+\frac{L^{3/4}}a\right).
\tag{43}
$$

To remove \(h\), set
\[
u_a(x)=\frac{[h(x)-h(b)]W_a(x-b)}{g(x)},
\]
so that \(g(x)u_a(x)=[h(x)-h(b)]W_a(x-b)\), as required by the dual estimate (19). For fixed \(R,t\),
\[
\sup_{0<a\le1/2}\mathcal E(u_a)<\infty.
\]
Indeed, near \(b\), \(h(x)-h(b)=O(|x-b|^2)\) with derivatives of order \(j\le2\) of size \(O(|x-b|^{2-j})\), while derivatives of \(W_a\) of order \(j\le2\) are \(O(|x-b|^{-1-j})\), uniformly in \(a\). Since \(1/g\) and its first two derivatives are bounded near \(b\), the second derivatives of \(u_a\) are \(O(|x-b|^{-1})\), hence locally square integrable. The gradient has vanishing flux through spheres shrinking to \(b\), so the distributional Laplacian has no point mass there. Away from \(b\), the exponential decay of \(W_a\) and its derivatives, uniformly for \(a\le1/2\), dominates the polynomial growth of \(1/g\) and its derivatives. Cutoff and regularization approximations therefore converge in the \(\mathcal E\)-norm, as in (19).

Applying (19) configuration-wise and then taking expectations gives the stronger residual estimate
\[
\left\langle\left|\int W_a(x-b)[h(x)-h(b)]\,d\mu(x)\right|^2\right\rangle
\le C\langle F\rangle\le CL.
\]
This controls only the replacement remainder; no second moment of the full field is needed. By (43), Cauchy--Schwarz controls the first moment of the weighted field. Using \(h(b)=\sqrt{2t-t^2}>0\) in
\[
h(b)\int W_a(x-b)\,d\mu(x)
=\int W_a(x-b)h(x)\,d\mu(x)
-\int W_a(x-b)[h(x)-h(b)]\,d\mu(x)
\]
and noting that \(\sqrt L\le \sqrt{L/a}\) for \(a\le1/2\), we obtain

$$
\left\langle\left|\int W_a(x-b)\,d\mu(x)\right|\right\rangle
\le C\left(\sqrt{\frac La}+\frac{L^{3/8}}a\right).
\tag{44}
$$

The regular part satisfies \(\langle|\phi(b)|\rangle\le C\sqrt L\). Indeed, \(H_*,X_*\le CL\) control the local \(H^2\)-norm of a cutoff of \(\phi\), and \(H^2(\mathbb R^3)\hookrightarrow L^\infty(\mathbb R^3)\). For the short-range Yukawa part, the localized Lieb–Thirring estimate gives \(\int_Q\rho_e^{5/3}\le CL\) on each unit cube. Hölder's inequality and \(\|Y_a\|_{L^{5/2}(Q)}\le Ca^{1/5}\) on cubes near \(b\), followed by exponential decay on the remaining cubes, yield
\(\langle\int Y_a(x-b)\rho_e(x)\,dx\rangle\le CL^{3/5}a^{1/5}\).
The nuclear contribution to the signed field has the favorable sign. Choosing \(a=\tfrac12L^{-1/7}\), the terms in (44) and the Yukawa estimate are \(O(L^{4/7})\); the remaining term \(L^{3/8}/a=O(L^{29/56})\) is smaller. Thus

$$
-\langle\Phi(b)\rangle\le C(1+\mathcal A)^{4/7}.
$$

The estimate is uniform in the precursor state, the point \(b\), and both particle counts.

## 8 Consequences for inserted sources

For a normalized precursor state with excess \(\mathcal A\), Theorem 1's local bound gives
\[
\langle H+q\Phi(0)\rangle-D
\ge \mathcal A-Cq(1+\mathcal A)^{4/7}
\ge \frac{\mathcal A}{2}-C'\bigl(q+q^{7/3}\bigr),
\]
where the last step is Young's inequality with conjugate exponents \(7/4\) and \(7/3\). Taking the infimum over precursor states proves the upper bound in (1). The lower bound follows by separating a compactly supported precursor trial from the fixed source. For a mobile source of mass \(m>0\), discard its nonnegative kinetic energy and apply the fixed-source form bound in each fiber; separation of a source packet gives the reverse comparison \(B_m(q)\le D\).

### 8.1 Distributed and multiple sources

Let \(\nu\) be any positive finite measure of total mass \(q\), representing a fixed source distribution, and omit its self-energy. For \(q>0\),
\[
H+\int\Phi(y)\,d\nu(y)
=\frac1q\int\bigl(H+q\Phi(y)\bigr)\,d\nu(y).
\]
Translation invariance gives the same spectral bottom \(B(q)\) for every integrand, so the bottom \(B(\nu)\) satisfies \(B(\nu)\ge B(q)\). Thus a point source is at least as favorable for the insertion gain as any fixed positive source distribution of the same total charge. The opposite inequality \(B(\nu)\le D\) follows by translating a compactly supported precursor trial to infinity and using dominated convergence.

If \(s\) mobile nuclei of charges \(q_j\in[z_-,z_+]\) and masses at least \(m_0\) are added successively, the same estimate at each step gives
\[
0\le D-B_{\rm final}
\le C\sum_{j=1}^s(q_j+q_j^{7/3})\le C's.
\]
Their mutual repulsions are included in the mobile Hamiltonian. For nuclei at prescribed distinct positions, the corresponding energy is bounded below by \(D-C's\), by approximation with increasingly concentrated, disjoint mobile packets and a passage to the infinite-mass limit. Nonnegativity of the insertion gain need not hold for prescribed positions because their mutual repulsion may dominate.

### 8.2 Incremental response to charge

For a fixed point source, let \(G(q)=D-B(q)\). It is convex as a supremum of affine functions, satisfies \(G(0)=0\), and is nonnegative. For \(0\le q_1<q_2\), convexity and (1), with \(u=\max(1,q_2)\), imply
\[
0\le G(q_2)-G(q_1)
\le C(q_2-q_1)(1+q_2^{4/3}).
\]
This estimate does not require differentiability or a ground-state eigenvector. The same argument applies to a fixed source profile scaled by its total charge.

## 9 Sharpness and scope

The power \(7/3\) in (1) cannot be lowered uniformly over the stated class. Take \(M=0\), \(N=n\), and insert a fixed source of charge \(q=n\). The precursor contains only electrons, so \(D=0\) by positivity and separation. To bound the product energy from above, divide a cube of side \(R\) into \(k=m^3\) subcubes and place one normalized smooth orbital, supported in the concentric half-cube, in each. The corresponding determinant has kinetic energy at most \(Ck^{5/3}/R^2\), electron repulsion at most \(Ck^2/R\), and source attraction at most \(-cnk/R\). Choose \(m=\lfloor(\alpha n)^{1/3}\rfloor\) with \(\alpha>0\) sufficiently small, and then \(R=A n^{-1/3}\) with \(A\) sufficiently large. The repulsion and kinetic terms are absorbed by the attraction, giving
\[
c n^{7/3}\le G(n)\le C n^{7/3}
\]
for all sufficiently large \(n\). The lower estimate is a scaling obstruction, not an asymptotic formula for a molecule.

The local exponent \(4/7\) is likewise optimal for a bound uniform over all states and particle counts. If it were replaced by \(\theta<4/7\), optimizing the source-charge comparison would yield \(G(n)\le C(n+n^{1/(1-\theta)})\), contradicting the preceding lower bound.

The positive sign of the inserted charge is essential. If a negative source is allowed and nuclear masses have no common upper bound, a single mobile nucleus of charge one and mass \(m\), with no electrons, has precursor bottom zero, whereas a fixed source of charge \(-q\) gives the hydrogenic energy \(-mq^2/2\). The insertion gain therefore diverges as \(m\to\infty\). The theorem also does not claim nonnegative insertion gain for prescribed source geometries.

## 10 Conclusion

The local response estimate converts an arbitrary precursor energy excess into a pointwise bound on its attractive Coulomb field. The inserted charge then appears only in a scalar optimization, yielding a uniform positive-charge insertion law that includes the charge-two hydrogen problem and has a sharp large-charge exponent. The argument relies on the species-balanced stability and channel estimates detailed in Appendix A; those estimates are stated with their full charge, mass, and spin hypotheses.

## Data availability

Data sharing is not applicable to this article as no new data were created or analyzed in this study.

## Conflict of interest

The author declares no conflict of interest.

## Appendix A Trial-state construction and spectral cost

### A.1 Two-channel Fock-space lemma

Let \(\Psi\) be a normalized \(H^1\) state of the source-free precursor with arbitrary \(M,N\) and nuclear charges \(Z_j\in[z_-,z_+]\). Fix \(b\), \(R>0\), \(0<t<1/4\), and an integer \(k\ge0\). Let \(\eta\) be the density from Section 6, translated to the unit cube centered at \(b\), with a smooth square root and compact support. Set \(V=v*\eta\) and \(D_\eta=\int\eta V\). For incoming charge \(u=-1\) (an electron) or \(u=z_-\) (a nucleus of mass \(m_0\)), the construction gives a mixed output state with mean energy \(E'\) such that

$$
D-Ck\le E',
\tag{A1}
$$

$$
E'\le K_s+\langle U_a\rangle+ukF_b+\frac{u^2k^2D_\eta}{2}
+Ck+Ct^{-2/3}k^{5/3},
\tag{A2}
$$

$$
F_b=\langle B_b\rangle_\Psi,\qquad a=1-tg=s^2.
\tag{A3}
$$

\(U_a\) is the precursor potential with each mobile charge replaced by \(a(x_i)z_i\). \(K_s\) sums \(\|\nabla_i(s(x_i)\Psi)\|_2^2/(2m_i)\) over the mobile particles. The constant \(C\) is independent of \(t,R,b,k,M,N\) and the individual nuclear masses; it depends only on \(m_0,z_-,z_+,g_s\) and the fixed profiles. \(D_\eta\) is uniformly bounded for the profiles in Section 6.

### A.2 Electronic channels and antisymmetry

For each nucleus, use the branches \(s\) (retain) and \(d\) (trace), summing without renormalization. For the electrons, take two orthogonal copies of the one-particle space, including position and spin. Put the original state, possibly entangled with the nuclei, in the first copy; put an auxiliary determinant of \(n\) orbitals, independent of it, or the vacuum, in the second. Apply the pointwise rotation

$$
\begin{pmatrix}s&d\\-d&s\end{pmatrix}
\tag{A4}
$$

and its exterior power, then trace out the second channel. The rotation is unitary in each total-number sector: the resulting state is fermionic and yields a mixture on physical antisymmetric spaces, not a product of distinguishable electrons.

The output field is \(c(X)=s(x)e(X)+d(x)h(X)\), where \(X\) includes spin. The canonical anticommutation relations are preserved because \(s^2+d^2=1\) and distinct channels anticommute. Since each input has fixed particle number, creation and annihilation numbers agree in each channel. If \(\gamma\) is the original reduced electronic density matrix, with \(\operatorname{Tr}\gamma=N\), and \(P\) is the auxiliary rank-\(n\) projector, the output density matrices are

$$
\gamma_1=s\gamma s+dPd=:A+L,\qquad
\gamma_2=d\gamma d+sPs.
\tag{A5}
$$

In particular, \(0\le\gamma_j\le1\), and for the first output,

$$
0\le A+L\le1.
$$

Indeed, for every test orbital \(u\), the expected number is \(\langle su,\gamma su\rangle+\langle du,Pdu\rangle\le\|su\|^2+\|du\|^2=\|u\|^2\). This one-particle check does not replace the exterior-power construction needed to compute the two-body term.

In \(c^\dagger(X)c^\dagger(Y)c(Y)c(X)\), the term with four old fields preserves the original ordered-pair density and acquires the factor \(a(x)a(y)\). Old nuclei carry the same weight. For an electron–nucleus pair, expanding \(c^\dagger c\) together with the nuclear observable preserves the original correlation: the old part carries both factors \(a\), while the auxiliary contribution is averaged independently only in the new channel. This gives \(\langle U_a\rangle\).

For terms with two fields from each channel, write \(A_{xy}=A(X,Y)\) and \(L_{xy}=L(X,Y)\). Two reorderings are direct and two exchange annihilators, with a minus sign; their sum is

$$
A_{xx}L_{yy}+L_{xx}A_{yy}-2\operatorname{Re}(A_{xy}L_{yx}).
\tag{A6}
$$

After integration against \(v(x-y)/2\) and summation over spins, the exchange term subtracts a nonnegative Coulomb form of products of orbitals, by positivity of \(4\pi/|\xi|^2\). The same holds for distinct auxiliary orbitals; there are no self-pairs. First justify the identities for bounded kernels and then take the limit: Hardy's inequality controls the direct terms, and Cauchy–Schwarz controls the exchange terms by the direct terms.

The kinetic trace of \(A\) gives exactly the electronic part of \(K_s\). For a retained nucleus, the electronic rotation and the other branches are independent of its coordinate and give the nuclear part of \(K_s\). Defining \(K_d\) analogously in the traced channel, the product rule gives

$$
K_s=T-K_d+I,\qquad
I=\sum_i\left\langle
\frac{|\nabla s|^2+|\nabla d|^2}{2m_i}
\right\rangle.
\tag{A7}
$$

In particular,

$$
|\nabla s|^2+|\nabla d|^2
=\frac{t|\nabla g|^2}{4g(1-tg)}
\le\frac{4tg}{R^2(1-tg)}.
\tag{A8}
$$

This error is not assumed to be uniformly bounded; it is controlled within the weighted estimate.

### A.3 Auxiliary orbitals and the upper bound

Choose \(\omega\) to be the translate to the unit cube of the product of three one-dimensional densities, each the normalized square of a smooth nonnegative function compactly supported in \((-1/2,1/2)\). For example, before normalization, the square root may be

$$
\exp\left(-\frac{1}{1-4x^2}\right)\mathbf1_{\{|x|<1/2\}}.
\tag{A9}
$$

Let \(u_j\) be the cumulative distribution functions of the three factors. Under \(\omega\), they are independent and uniform on \([0,1]\), and their first derivatives are bounded. With fixed spin, the orbitals

$$
\varphi_\ell=\sqrt\omega\,e^{2\pi i\ell\cdot u},\qquad \ell\in\mathbb Z^3,
\tag{A10}
$$

are orthonormal; a cubic grid suffices to select \(n\) of them with \(|\ell|\le Cn^{1/3}\). For the probe in Section 6,

$$
p=t\int g\omega,\qquad \eta=\frac{g\omega}{\int g\omega},\qquad
d^2\omega=p\eta,\qquad ct\le p\le t.
\tag{A11}
$$

The bounds on \(g\) and its first two derivatives on the cube show that \(\eta\), its derivatives through order two, \(\|\nabla\sqrt\eta\|_2\), and \(D_\eta\) are uniformly bounded for \(R\ge1\). By the product rule,

$$
\|\nabla(d\varphi_\ell)\|_2^2\le Ct(1+|\ell|^2).
\tag{A12}
$$

For \(u=-1\), mix the two integers adjacent to \(k/p\): if \(k/p=j+r\), with \(j\in\mathbb N_0\) and \(0\le r<1\), choose \(j\) with probability \(1-r\) and \(j+1\) with probability \(r\). The auxiliary density transmitted in the branch with \(n\) orbitals is \(np\eta\). The mean number of pairs is

$$
p^2\mathbb E[n(n-1)]
=k^2-p^2\left(\left\lfloor\frac{k}{p}\right\rfloor+r^2\right)
\le k^2.
\tag{A13}
$$

Thus, the direct terms with the old particles give \(-k\langle B_b\rangle\), and the new pairs cost at most \(D_\eta k^2/2\). The additional kinetic energy is at most

$$
Ct\,\mathbb E[n^{5/3}]
\le Ct^{-2/3}k^{5/3},
\tag{A14}
$$

because \(n\le Ck/t\) for \(k\ge1\), and \(n=0\) if \(k=0\). For \(u=z_-\), leave the auxiliary electronic channel empty and add \(k\) labeled nuclei of charge \(z_-\) and mass \(m_0\), in a product of square roots of \(\eta\). They contribute \(z_-k\langle B_b\rangle\), \(z_-^2D_\eta k(k-1)/2\), and a kinetic cost \(O(k)\). This proves the upper bound (A2).

### A.4 Particle restoration and bounds on the spectral bottoms

Let \(D_e(r)\) be the spectral bottom with the original nuclei and \(N+r\) electrons, and let \(D_n(r)\) be the bottom with the original \(N\) electrons and \(M+r\) nuclei, the added nuclei having charge \(z_-\) and mass \(m_0\). Thus

$$
D_e(0)=D_n(0)=D.
\tag{A15}
$$

**Monotonicity by separation.** Adding mobile labels cannot raise the spectral bottom. Take a compactly supported trial state for the smaller system, arbitrarily close to its infimum, and add each missing particle in a normalized packet of scale \(L\), centered at distance at least \(L^2\) from the original support and from the other packet centers. The added kinetic energy is \(O(L^{-2})\), and the new interactions tend to zero at fixed particle counts. For electrons, disjoint supports allow the same construction in the normalized exterior product. Consequently, restoring missing electrons or nuclei gives a comparison system whose infimum is no greater than that of the sector. No separation is required in the state that generated the sector.

**Uniform cost of one increment.** At any step in either chain, let \(E\) be the new infimum, \(J=M'+N'\) the total number of mobile labels in that system, and \(U\) its pair potential. Deleting label \(i\) from a normalized trial state of energy at most \(E+\varepsilon\), by partial trace, produces a mixed trial state for the reduced-system infimum \(E_i\). If \(U_i\) is the sum of pairs incident to label \(i\), then

$$
0\le E_i-E\le\varepsilon-\langle T_i+U_i\rangle,\qquad
\sum_{i=1}^{J}(E_i-E)\le J\varepsilon-\langle T+2U\rangle.
\tag{A16}
$$

The first inequality follows by separation. In the sum, each kinetic term appears once and each pair twice.

The stability estimate needed here is species-balanced. Maxima over empty index sets below are defined to be zero:

$$
\frac12T+U\ge-C\min(M',N').
\tag{A17}
$$

For the Coulomb kernel, the ball-overlap representation has weight \(\beta(\ell)=16/(\pi\ell^5)\). If a ball contains \(p\) nuclei with charges \(Z_j\) and \(e\) electrons, its signed pair sum \(W\) satisfies
\[
2W=\left(\sum_{j=1}^{p}Z_j-e\right)^2-\sum_{j=1}^{p}Z_j^2-e.
\]
The bounds \(z_-\le Z_j\le z_+\) imply
\[
W\ge-C\min(p,e),\qquad
W\ge c\,p\,\mathbf 1_{\{p\ge2\}}-C e\,\mathbf 1_{\{p\ge1\}}.
\]
For \(\ell>1\), integrate the first inequality over ball centers: the integrals of \(p\) and \(e\) are proportional to \(\ell^3M'\) and \(\ell^3N'\), respectively, while \(\int_1^\infty\beta(\ell)\ell^3\,d\ell<\infty\). For \(\ell\le1\), the second inequality and nearest-neighbor geometry give
\[
U\ge cP_c-C\sum_{i\in e:\rho_i\le1}\rho_i^{-1}
-C\min(M',N'),\qquad
P_c=\sum_{j:a_j\le1/4}a_j^{-1}.
\tag{A18}
\]
Here \(a_j\) is the distance from nucleus \(j\) to its nearest other nucleus, and \(\rho_i\) is the distance from electron \(i\) to its nearest nucleus. To see the electron loss in this bound, integrate the ball estimate in the centers and radii: a nucleus with a neighbor at distance \(a_j\le1/4\) gives a positive contribution \(c/a_j\) from radii \(2a_j\le\ell\le4a_j\). An electron at distance \(\rho_i\le1\) can contribute negatively only for \(\ell\ge\rho_i\); with \(\beta(\ell)=16/(\pi\ell^5)\), its integrated loss is bounded by \(C\int_{\rho_i}^1\ell^{-2}\,d\ell\le C/\rho_i\). Radii above one contribute at most \(C\min(M',N')\), as already estimated.

The singular electronic term in (A18) has two different bounds, each used to obtain one side of the minimum in (A17). First, for the \(M'\)-bound, let \(W_e(x)=\max_j(|x-R_j|^{-1}-1)_+\). Pointwise \(W_e^{5/2}\le\sum_j(|x-R_j|^{-1}-1)_+^{5/2}\), so \(\int W_e^{5/2}\le CM'\). Also \(\mathbf1_{\{\rho_i\le1\}}/\rho_i\le W_e(x_i)+1\). The fermionic Lieb--Thirring inequality and Young's inequality give, for any fixed \(\varepsilon>0\),
\[
\left\langle\sum_{i\in e}W_e(x_i)\right\rangle
\le\varepsilon T_e+C_\varepsilon M'.
\]
Taking \(\varepsilon\) small leaves at least \(\tfrac12T\) in (A17), and the nonnegative \(cP_c\) can be discarded. This proves \(\tfrac12T+U\ge-CM'\).

For the \(N'\)-bound, choose \(0<r_0<1/16\) and split the electrons according to their nearest nucleus \(j(i)\). The region \(\rho_i\ge r_0\) costs at most \(N'/r_0\). For a nearest nucleus with \(a_{j(i)}>1/4\), use cutoffs \(\chi_j\) equal to one on the radius-\(r_0\) ball and supported in the radius-\(1/8\) ball about \(R_j\). These supports are disjoint. Hardy's inequality on each cutoff state gives
\[
\sum_{i\in e}\left\langle
\frac{\mathbf 1_{\{\text{nearest }j:\,a_j>1/4\}}\,\mathbf 1_{\{\rho_i<r_0\}}}
{|x_i-R_j|^2}\right\rangle
\le C(T_e+N').
\]
Cauchy--Schwarz followed by Young's inequality therefore bounds the corresponding inverse-distance sum by \(\varepsilon T_e+C_\varepsilon N'\). The crowded nuclei, those with \(a_j\le1/4\), number at most \(P_c/4\). For them set
\(W_c(x)=\max_{j:\,a_j\le1/4}(|x-R_j|^{-1}-r_0^{-1})_+\).
Then
\[
\int W_c^{5/2}\le
C\,\#\{j:a_j\le1/4\}\int_0^{r_0}r^{-1/2}\,dr
\le C\sqrt{r_0}\,P_c.
\]
Lieb--Thirring and Young give an electronic cost
\(\varepsilon T_e+C_\varepsilon\sqrt{r_0}\,P_c\). First choose \(\varepsilon\) small enough to preserve the kinetic coefficient, then \(r_0\) small enough to absorb the last term into the positive \(cP_c\) in (A18). This proves \(\tfrac12T+U\ge-CN'\). Combining the two bounds gives (A17); if either species is absent, \(U\ge0\) and the result is immediate.

This stability estimate is independent of the insertion conclusion. By (A16)--(A17), the sum of deletion costs is at most \(J\varepsilon+C\min(M',N')\). In the electron chain, deleting any added electron recovers the preceding infimum. By permutation symmetry of the electronic variables, the reduced-system infimum is independent of the deleted electron label, so all \(N+r+1\) deletion costs coincide. The total budget is at most \(J\varepsilon+C\min(M,N+r+1)\le J\varepsilon+C(N+r+1)\). Averaging over the \(N+r+1\) electron labels and letting \(\varepsilon\downarrow0\) shows that each electron increment lowers the bottom by at most \(C\).

In the nuclear chain, deleting an added nucleus recovers the preceding infimum. If an original nucleus \(i\) is deleted, replace the newly added nucleus by a variable-charge nucleus of mass \(m_0\), keeping the other \(r-1\) added nuclei. At zero charge its bottom is that of a system with one fewer original nucleus and is no lower than the preceding bottom, by separation. At charge \(Z_i\), it is no lower because \(m_0\le m_i\). The spectral bottom is concave in this variable charge, being an infimum of affine forms; since \(0<z_-\le Z_i\), its value at \(z_-\) is also no lower than the preceding bottom. Put \(E=D_n(r)\), \(E_{\rm prev}=D_n(r-1)\), and \(\Delta=E_{\rm prev}-E\ge0\) by separation. For each of the \(r\) added nuclei, \(E_i-E=\Delta\); for each original nucleus, the preceding charge comparison gives \(E_i-E\ge\Delta\). The remaining electron deletion costs are nonnegative by separation. With \(J=M+r+N\), (A16)--(A17) therefore yield

$$
\begin{aligned}
(M+r)\Delta
&\le\sum_{i\in{\rm nuc}}(E_i-E)\\
&\le\sum_{i=1}^{J}(E_i-E)\\
&\le J\varepsilon+C\min(M+r,N).
\end{aligned}
$$

Letting \(\varepsilon\downarrow0\) and using \(\min(M+r,N)\le M+r\) gives \(\Delta\le C\). Summing the increments yields

$$
D_e(r)\ge D-Cr,\qquad D_n(r)\ge D-Cr.
\tag{A19}
$$

### A.5 Counting holes rather than prepared orbitals

The lower bound (A1) cannot be obtained by comparing every output with the system enlarged by all \(n\) prepared auxiliary orbitals: that would give a cost \(Cn\), not \(Cpn\). Nor do we assign an origin to indistinguishable electrons or postulate a binomial distribution. Instead, we count the actual electronic excess in each sector.

**1. Comparison with the sector excess.** Fix \(n\) in the electronic branch. Let \(I\) be the set of retained nuclear labels and \(m\) the electron number in the first output. The sector may have any correlation compatible with these data. Its energy is bounded below by its own infimum \(E(I,m)\). Set

$$
r_m=(m-N)_+,
$$

so (A19) implies

$$
E(I,m)\ge D_e(r_m)\ge D-C(m-N)_+.
\tag{A20}
$$

To justify the first inequality, restore the missing nuclei with their original masses and add exactly \((N-m)_+\) electrons. If \(m>N\), add no electrons: the comparison system already has \(N+r_m=m\) electrons. We do not restore the full reserve of \(n\) orbitals. The mean spectral cost of the branch is therefore bounded by \(C\,\mathbb E_n[(N_1-N)_+]\), where \(N_1\) is the electron number in the first output and \(\mathbb E_n\) keeps the prepared number \(n\) fixed.

**2. Dominate the excess by observable holes.** Before tracing out the second output, the total number is \(N+n\), so

$$
N_1+N_2=N+n,\qquad (N_1-N)_+=(n-N_2)_+.
\tag{A21}
$$

In the second copy, let \(S=s\,\operatorname{Ran}(P)\) be the image subspace of the \(n\) auxiliary orbitals, and let \(\Pi_S\) be its orthogonal projection. Since \(s\ge1-t>0\), \(\dim S=n\). Define the occupation-number operator

$$
N_{2,S}=d\Gamma_2(\Pi_S).
\tag{A22}
$$

This operator commutes with \(N_1,N_2\); by the Pauli principle, \(0\le N_{2,S}\le n\), and also \(N_{2,S}\le N_2\). Joint spectral calculus gives

$$
(N_1-N)_+=(n-N_2)_+\le n-N_{2,S}.
\tag{A23}
$$

It is not necessary for \(N_{2,S}\) to commute with the second-channel Hamiltonian, which is not evaluated.

**3. Expected number of holes.** By the reduced density matrix of the second output,

$$
\mathbb E_nN_{2,S}
=\operatorname{Tr}(\Pi_S\gamma_2)
\ge\operatorname{Tr}(\Pi_SsPs)
=\operatorname{Tr}(Ps^2)
=n-\sum_{j=1}^n\|d\varphi_j\|_2^2
=n-pn.
\tag{A24}
$$

The inequality uses \(\gamma_2=d\gamma d+sPs\) and \(d\gamma d\ge0\). All nuclear branches have been summed with their probabilities; no independence between the set \(I\) and the number \(m\) is assumed. Equations (A23)–(A24) imply

$$
\mathbb E_n[(N_1-N)_+]\le pn.
\tag{A25}
$$

Mixing the two adjacent values of \(n\) with mean \(k/p\) gives \(\mathbb E[(N_1-N)_+]\le k\). In the nuclear branch, \(N_1\le N\), and each sector is completed to the system \(D_n(k)\). Thus, for both signs,

$$
E'\ge D-Ck,
\tag{A26}
$$

with \(C\) independent of \(t\). For \(k=0\), there is no spectral cost. The kinetic cost in (A14), distinct from the spectral cost, does grow as \(t\) decreases and is absorbed by the optimization in Section 6.

### A.6 Example of the sector count

Suppose \(N=10\) original electrons and \(n=100\) auxiliary orbitals with \(p=0.02\). The reserve contributes \(pn=2\) electrons on average, but the rotation can also transfer old electrons out of the first output, so \(\mathbb E N_1\) need not equal \(12\). Moreover, knowing the mean of \(N_1\) is insufficient: if a random variable takes values \(8\) and \(12\) with equal probability, its mean is \(10\), but its mean positive excess above \(10\) is \(1\).

In a sector with \(N_1=13\), necessarily \(N_2=97\). At most 97 of the 100 modes in \(S\) are occupied, so there are at least three holes, enough to dominate the excess of three electrons. If \(N_1=8\), the excess is zero; the missing electrons can be restored far from the system at no cost in the variational limit. The reduced density matrix of the second output guarantees at least 98 occupations in \(S\) on average; hence the mean spectral cost is at most \(2C\), not \(100C\). We do not assume that transfers are independent trials.

## References

1. A. Villar García, “A Uniform Bound on Proton Insertion in Finite Coulomb Systems with Mobile, Labeled Nuclei,” *Journal of Mathematical Physics*, manuscript JMP26-AR-03716 (under review).
2. A. Villar García, “Nuclear insertion in mobile Coulomb systems: Ionization budgets and higher-charge bounds,” *Journal of Mathematical Physics*, manuscript JMP26-AR-03728 (under review).
3. A. Villar García, “The Charge-Two Insertion Problem: Short-range stability and particle restoration in hydrogen,” *Journal of Mathematical Physics*, manuscript JMP26-AR-03755 (under review).
4. A. Villar García, “Spin-resolved nuclear deletion and insertion in mobile Coulomb systems,” *Journal of Mathematical Physics*, manuscript JMP26-AR-03794 (under review).
5. A. Villar García, “Coulomb insertion at a prescribed electron chemical potential,” *Journal of Mathematical Physics*, manuscript JMP26-AR-03796 (under review).
6. E. H. Lieb and W. E. Thirring, “Inequalities for the moments of the eigenvalues of the Schrödinger Hamiltonian and their relation to Sobolev inequalities,” in *Studies in Mathematical Physics* (Princeton University Press, Princeton, 1976), pp. 269–303.
7. C. Hainzl, M. Lewin, and J. P. Solovej, “The Thermodynamic Limit of Quantum Coulomb Systems. Part II. Applications,” *Advances in Mathematics* **221**, 488–546 (2009), [doi:10.1016/j.aim.2008.12.011](https://doi.org/10.1016/j.aim.2008.12.011).
