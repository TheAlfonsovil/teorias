---
title: "Local Response in Coulomb Systems with Fixed Nuclei: Quantum and Thomas-Fermi Bounds"
author:
  - Alfonso Villar García
affiliation: "Independent Researcher, Santiago de Compostela, A Coruña, Spain"
date: ""
abstract: |
  We study the response of a Coulomb system to insertion of a positive point charge while the original nuclei remain at a prescribed geometry. First, we prove the variational infinite-mass limit: the mobile-nucleus spectral bottom converges to the infimum of the fixed-geometry Born-Oppenheimer energy, not to the energy of an arbitrary prescribed geometry. The resulting deformation penalty can diverge and cannot be omitted from a fixed-geometry estimate. For the electronic Schrödinger problem, we establish a pointwise field bound with explicit dependence on total nuclear charge, and a charge-uniform bound under a uniform quadratic-form bound on the nuclear potential. We give a geometric criterion for that form hypothesis and explain why minimum separation alone does not provide it. In Thomas-Fermi theory, a separate argument yields a geometry-independent local response estimate and the corresponding insertion bound. The quantum theorem for unrestricted, arbitrarily dense geometries remains open; no Thomas-Fermi estimate is presented as a theorem for the exact Hamiltonian.
keywords:
  - fixed nuclei
  - Coulomb systems
  - local response
  - Thomas-Fermi theory
  - Lieb-Thirring inequality
---

**Keywords:** fixed nuclei; Coulomb systems; local response; Thomas-Fermi theory; Lieb-Thirring inequality

# Introduction

The fixed-nuclei problem asks how much the electronic energy can decrease when a positive point source is added at a prescribed point, without moving any of the original nuclei. The reference energy must be the energy of the same nuclear geometry. Replacing it by the minimum over geometries changes the question: the difference is a deformation penalty, which can be large even when the nuclear masses are arbitrarily large.

This paper separates three statements that should not be conflated.

1. The infinite-mass limit of a mobile-nucleus problem selects the infimum over admissible geometries.
2. For the exact electronic Schrödinger operator, a pointwise response estimate is available for all finite geometries with an explicit total-charge term. A stronger, charge-uniform estimate follows under a uniform form bound on the nuclear potential.
3. In Thomas-Fermi theory, the corresponding local response estimate is uniform over all finite geometries, without that form hypothesis.

The main limitation is important: the quantum estimate below does not prove a geometry-uniform bound for arbitrary dense nuclear configurations. A minimum separation condition by itself does not solve this problem. The Thomas-Fermi result is a separate theorem for a density functional and is not an assertion about the exact many-body Hamiltonian.

The closest mobile-nucleus comparisons are the charge-two insertion problem [4] and the mobile Coulomb local-response estimate [5]. Their variational references differ from the fixed-geometry reference used here. A relevant 2026 preprint proves strict-binding excess-charge and neutral-atom radius estimates for fixed Coulomb nuclei [3]. Those conclusions are not, by themselves, the pointwise response estimate proved here: the energy reference, orientation of the field, and spatial scale in the two questions differ. We make no priority claim, and the distinctions are spelled out in Section 6.

## Main results

For nuclei with charges \(Z_j>0\) at distinct positions \(R_j\in\mathbb R^3\), let

$$
V_R(x)=\sum_{j=1}^M\frac{Z_j}{|x-R_j|},\qquad
U_{nn}(R)=\sum_{j<k}\frac{Z_jZ_k}{|R_j-R_k|}.
$$

The electronic Hamiltonian with \(N\) antisymmetric electrons of fixed finite spin degeneracy is

$$
H_R^{(N)}
=\sum_{i=1}^N-\frac{\Delta_i}{2}
+\sum_{i<j}\frac1{|x_i-x_j|}
-\sum_{i=1}^N V_R(x_i).
\tag{1}
$$

The nuclear-nuclear constant is omitted in (1), since it cancels in a fixed-geometry electronic insertion comparison. Write \(e_R(N)=\inf\sigma(H_R^{(N)})\), and set

$$
\Phi_R(b)=V_R(b)-\sum_{i=1}^N\frac1{|x_i-b|},\qquad
S_\Psi(b)=\left\langle\sum_{i=1}^N\frac1{|x_i-b|}\right\rangle_\Psi.
\tag{2}
$$

For \(b\ne R_j\), adding a fixed source of charge \(q\ge0\) changes the Hamiltonian by \(q\Phi_R(b)\). Its fixed-geometry energy decrease is

$$
G_R(q;b)=e_R(N)-\inf\sigma\bigl(H_R^{(N)}+q\Phi_R(b)\bigr).
\tag{3}
$$

This quantity need not be nonnegative: the prescribed source-nucleus repulsion can dominate the electronic attraction. All energy estimates below are one-sided upper bounds on \(G_R\).

# Infinite nuclear mass and the geometry penalty

Let \(\mathcal C\) be the set of collision-free nuclear configurations and define the Born-Oppenheimer energy at a fixed geometry by

$$
\mathcal E(R)=U_{nn}(R)+e_R(N),\qquad
\mathcal E_*=\inf_{R\in\mathcal C}\mathcal E(R).
\tag{4}
$$

For nuclear masses \(m_j>0\), let

$$
\mathbb H_{\boldsymbol m}
=\sum_{j=1}^M\frac{-\Delta_{R_j}}{2m_j}
+H_R^{(N)}+U_{nn}(R),\qquad
E_{\boldsymbol m}=\inf\sigma(\mathbb H_{\boldsymbol m}).
\tag{5}
$$

**Proposition 1 (variational infinite-mass limit).** For fixed finite particle numbers and fixed positive charges,

$$
\lim_{\min_j m_j\to\infty}E_{\boldsymbol m}=\mathcal E_*.
\tag{6}
$$

No condition on ratios of the masses is required.

*Proof.* The lower bound is immediate from fiber decomposition. For almost every \(R\), the electronic section of a form-domain state is antisymmetric and has electronic energy at least \(e_R(N)\). The nuclear kinetic energy is nonnegative, so \(E_{\boldsymbol m}\ge\mathcal E_*\).

For the upper bound, fix any collision-free \(R^0\) and any normalized electronic trial state \(\psi\) of finite kinetic energy. Let \(\eta\) be a smooth normalized compactly supported function and set \(\eta_\varepsilon(R)=\varepsilon^{-3M/2}\eta((R-R^0)/\varepsilon)\). The product trial \(\eta_\varepsilon\psi\) has nuclear kinetic energy

$$
\frac{\|\nabla\eta\|_2^2}{2\varepsilon^2}\sum_{j=1}^M m_j^{-1}.
$$

Take \(\varepsilon=(\min_jm_j)^{-1/4}\). This term tends to zero, while the support remains away from nuclear collisions for sufficiently large masses. On this support the nuclear repulsion is continuous. The electron-nucleus expectations converge to their values at \(R^0\); for each electron this follows from Hardy's inequality and

$$
\left|\frac1{|x-a|}-\frac1{|x-c|}\right|
\le |a-c|\frac1{|x-a|\,|x-c|}.
$$

Thus \(\limsup E_{\boldsymbol m}\le\langle\psi,H_{R^0}^{(N)}\psi\rangle+U_{nn}(R^0)\). Taking the electronic variational infimum and then the infimum over \(R^0\) proves (6). The argument uses trials, not existence of an optimizing geometry or eigenstate. \(\square\)

For a prescribed geometry define

$$
\Delta_R=\mathcal E(R)-\mathcal E_*\ge0.
\tag{7}
$$

Consequently, \( \mathcal E(R)-E_{\boldsymbol m}\to\Delta_R\). The infinite-mass limit removes localization kinetic energy but does not remove \(\Delta_R\). This is not merely a formal distinction. For two unit nuclei at separation \(d\), \(U_{nn}=d^{-1}\), whereas the electronic energy for fixed electron number is bounded below uniformly as \(d\downarrow0\): Hardy's inequality absorbs the attraction to total charge two into a fraction of the electronic kinetic energy with a constant independent of the centers. Hence \(\mathcal E(R)\to+\infty\) as \(d\downarrow0\), while \(\mathcal E_*\) is finite. Thus the deformation penalty diverges even with a fixed number of electrons and unit nuclear charges.

The same issue appears in comparisons with a source. The mobile-nucleus mass limit compares minima over geometries before and after insertion; a clamped-geometry estimate compares both energies at the same \(R\). These experiments have different zeroes of energy. A mobile-source estimate cannot be transferred to a prescribed geometry by simply sending masses to infinity unless the deformation term is retained.

# A direct quantum estimate with explicit charge dependence

For a normalized \(N\)-electron state \(\Psi\), write

$$
T=\left\langle\sum_i-\frac{\Delta_i}{2}\right\rangle,\qquad
P=\left\langle\sum_{i<j}|x_i-x_j|^{-1}\right\rangle,\qquad
A=\langle H_R^{(N)}\rangle-e_R(N)\ge0,
$$

and \(Z=\sum_j Z_j\).

**Lemma 2 (local Coulomb field from kinetic energy and pair repulsion).** For fixed finite spin degeneracy,

$$
\sup_{b\in\mathbb R^3}S_\Psi(b)\le C(1+T+P)^{4/7}.
\tag{8}
$$

The constant is independent of \(N\), the nuclear configuration, and \(b\).

*Proof.* On \(B_r(b)\), Hölder's inequality and the Lieb-Thirring inequality give

$$
\int_{B_r(b)}\frac{\rho_\Psi(x)}{|x-b|}\,dx
\le C T^{3/5}\left(\int_{B_r}|x-b|^{-5/2}\,dx\right)^{2/5}
\le C T^{3/5}r^{1/5}.
\tag{9}
$$

For a particle configuration \(X\), let \(n_X(s)\) be the number of electrons in \(B_s(b)\), and \(P_X\) their full pair repulsion. Each pair in that ball has distance at most \(2s\), hence

$$
n_X(s)(n_X(s)-1)\le4sP_X,\qquad
\langle n_X(s)\rangle\le1+2\sqrt{sP}.
\tag{10}
$$

The second inequality follows by solving the quadratic inequality and applying Jensen's inequality. By Tonelli,

$$
\int_{|x-b|\ge r}\frac{\rho_\Psi(x)}{|x-b|}\,dx
\le\int_r^\infty\langle n_X(s)\rangle s^{-2}\,ds
\le r^{-1}+4\sqrt P\,r^{-1/2}.
\tag{11}
$$

With \(L=1+T+P\) and \(r=L^{-1/7}\), every term in (9)--(11) is at most \(CL^{4/7}\). \(\square\)

**Theorem 3 (all geometries, explicit total charge).** There is a constant \(C\), depending only on the spin degeneracy, such that

$$
S_\Psi(b)\le C(1+A)^{4/7}+CZ^{4/3}.
\tag{12}
$$

Therefore

$$
-\langle\Phi_R(b)\rangle_\Psi
\le C(1+A)^{4/7}+CZ^{4/3}-V_R(b),
\tag{13}
$$
and

$$
G_R(q;b)\le C(q+q^{7/3})+CqZ^{4/3}.
\tag{14}
$$

*Proof.* Since \(e_R(N)\le0\), as \(N\) electrons can be dispersed with energy tending to zero, the definition of \(A\) and positivity of the nuclear potential give

$$
1+T+P\le1+A+\sum_jZ_jS_\Psi(R_j)
\le1+A+Z\sup_bS_\Psi(b).
$$

Combining this with (8), and writing \(L=1+T+P\), yields \(L\le1+A+CZL^{4/7}\). If \(L\le2(1+A)\), then (8) gives the first term of (12). Otherwise \(L/2\le CZL^{4/7}\), so \(L\le C Z^{7/3}\), and (8) gives \(S_\Psi(b)\le CZ^{4/3}\). Adding the two cases proves (12). Since \(V_R(b)\ge0\), (13) follows. Finally,

$$
G_R(q;b)=\sup_{\|\Psi\|=1}\bigl\{q[-\langle\Phi_R(b)\rangle_\Psi]-A_\Psi\bigr\},
\tag{15}
$$

and optimizing \(Cq(1+A)^{4/7}-A\) over \(A\ge0\) proves (14). \(\square\)

The \(Z^{4/3}\) term cannot be discarded by this argument. In particular, (14) is not uniform over arbitrary geometries when the total nuclear charge grows.

# A charge-uniform quantum theorem under a form hypothesis

Assume the fixed-nuclei potential satisfies, for every \(f\in H^1(\mathbb R^3)\),

$$
\int_{\mathbb R^3}V_R(x)|f(x)|^2\,dx
\le \frac18\int|\nabla f|^2+B\int|f|^2,
\qquad B\ge0.
\tag{F}
$$

**Theorem 4 (conditional quantum response).** If (F) holds with the same \(B\) for the family of geometries under consideration, then

$$
S_\Psi(b)\le C\bigl((1+A)^{4/7}+B\bigr),
\qquad
G_R(q;b)\le C_B(q+q^{7/3}).
\tag{16}
$$

The constants are independent of \(N\), the number of nuclei, their positions, \(b\), and \(q\), except for the displayed dependence on \(B\).

*Proof.* Fix \(0<r\le1\), put \(t_i=|x_i-b|\), and define

$$
w_i=\frac{r}{(r^2+t_i^2)^{1/2}},\quad
p_i=\frac{w_i}{2},\quad
s_i=(1-p_i)^{1/2},\quad Q=\sum_iw_i,\quad
T_w=\frac12\sum_i\int w_i|\nabla_i\Psi|^2.
\tag{17}
$$

For every subset \(D\) of electron labels, set
\(\eta_D=\prod_{i\in D}\sqrt{p_i}\prod_{i\notin D}s_i\), multiply
\(\Psi\) by \(\eta_D\), retain the electrons not in \(D\), and integrate
out the deleted coordinates. Since \(\sum_D\eta_D^2=1\), the squared
norms of all branches sum to one. Each retained section is still
antisymmetric. Its energy, with fewer than \(N\) electrons, is at least
\(e_R(N)\): append the missing electrons in mutually disjoint,
increasingly diffuse orbitals sent to infinity. Their kinetic energy and
mutual interactions tend to zero, and their attractions do not lower the
infimum of the \(N\)-electron sector.

Summing the branch energy comparisons gives the weighted deletion inequality

$$
cT_w+\frac{c}{r}\langle Q^2\rangle
\le A+C(B+r^{-2})\langle Q\rangle.
\tag{18}
$$

Here and below \(c,C>0\) may change. The probability that a pair
\((i,j)\) is lost is \(p_i+p_j-p_ip_j\ge(w_i+w_j)/4\). Moreover,
\[
|x_i-x_j|\le t_i+t_j
\le r\left(\frac1{w_i}+\frac1{w_j}\right),
\]
so its lost repulsion is at least \(c\,w_iw_j/r\). Summing over pairs
gives
\[
\mathcal L_{\rm pair}
=\left\langle\sum_{i<j}
\frac{p_i+p_j-p_ip_j}{|x_i-x_j|}\right\rangle
\ge \frac c r\langle Q^2-Q\rangle.
\]
Summing the retained kinetic forms over branches in coordinate \(i\)
gives the form of \(s_i\Psi\). The product identity and integration by
parts yield
\[
\begin{aligned}
\frac12\int|\nabla_i(s_i\Psi)|^2
&=\frac12\int|\nabla_i\Psi|^2
-\frac12\int p_i|\nabla_i\Psi|^2\\
&\quad+\frac14\int(\Delta_i p_i)|\Psi|^2
+\frac12\int|\nabla_i s_i|^2|\Psi|^2.
\end{aligned}
\]
Summed over \(i\), the displayed deleted-kinetic term is \(T_w/2\).
The remaining localization error is at most \(Cr^{-2}\langle Q\rangle\),
since \(|\Delta_i p_i|+|\nabla_i s_i|^2\le Cr^{-2}w_i\).

The lost nuclear attraction is
\(\mathcal L_{\rm nuc}=\langle\sum_i p_iV_R(x_i)\rangle
=\frac12\langle\sum_iw_iV_R(x_i)\rangle\). Apply (F), for each fixed
choice of the other coordinates, to \(f=\sqrt{w_i}\Psi\) in coordinate
\(i\). This gives
\[
\begin{aligned}
\mathcal L_{\rm nuc}
&\le \frac1{16}
\left\langle\sum_i\int
|\nabla_i(\sqrt{w_i}\Psi)|^2\right\rangle
+\frac B2\langle Q\rangle\\
&\le \frac14T_w+C(B+r^{-2})\langle Q\rangle,
\end{aligned}
\]
where \(|\nabla_i\sqrt{w_i}|^2\le Cr^{-2}w_i\). The branch energy
comparison therefore yields
\[
\mathcal L_{\rm pair}+\frac12T_w
\le A+\mathcal L_{\rm nuc}+Cr^{-2}\langle Q\rangle.
\]
Absorbing the \(T_w/4\) part of \(\mathcal L_{\rm nuc}\), and using
\(Q/r\le Q/r^2\) for \(r\le1\), gives (18). These estimates also
justify the comparison by approximation from smooth form-domain states.

Let \(D_r=B+r^{-2}\). Jensen's inequality in (18), followed by Young's inequality, yields

$$
\frac{\langle Q\rangle}{r}
\le C\left(\sqrt{\frac{A}{r}}+D_r\right),
\qquad
T_w\le C(A+rD_r^2).
\tag{19}
$$

On \(B_{2r}(b)\), \(w_i\ge c\), so localization of the one-particle density and the Lieb-Thirring inequality give

$$
\int_{B_{2r}(b)}\rho_\Psi^{5/3}
\le C(A+rD_r^2).
\tag{20}
$$

The field outside \(B_r(b)\) is at most \(C\langle Q\rangle/r\). Inside \(B_r(b)\), Hölder's inequality, (20), and \(\||x-b|^{-1}\|_{L^{5/2}(B_r)}=Cr^{1/5}\) apply. Consequently,

$$
S_\Psi(b)\le C\left[
\sqrt{\frac{A}{r}}+D_r
+r^{1/5}(A+rD_r^2)^{3/5}\right].
\tag{21}
$$

Set \(\Lambda=1+A+B^{7/4}\) and \(r=\Lambda^{-1/7}\). Then \(D_r\le2\Lambda^{4/7}\), \(rD_r^2\le4\Lambda\), and each term in (21) is bounded by \(C\Lambda^{4/7}\). Since

$$
\Lambda^{4/7}\le C\bigl((1+A)^{4/7}+B\bigr),
$$
the first estimate in (16) follows. Subtracting \(V_R(b)\ge0\) and optimizing (15) proves the insertion estimate. \(\square\)

## A geometric sufficient condition

Condition (F) is implied uniformly by the following hypotheses:

$$
Z_j\le Z_+,\qquad |R_j-R_k|\ge d_0>0\ (j\ne k),\qquad
K:=\sup_j\sum_{k\ne j}\frac{Z_k}{|R_j-R_k|}<\infty.
\tag{22}
$$

Indeed, for each \(x\), choose a nearest nucleus \(R_j\). If \(k\ne j\), then \(|R_j-R_k|\le2|x-R_k|\), so the contribution of the other nuclei to \(V_R(x)\) is at most \(2K\). The nearest-center term is at most \(Z_+/|x-R_j|\). Use disjoint cutoffs supported in balls of radius \(d_0/2\), equal to one on balls of radius \(d_0/4\). Hardy's inequality controls the singular terms:

$$
\sum_j\int \frac{Z_+|\chi_jf|^2}{|x-R_j|}
\le C Z_+\|f\|_2\bigl(\|\nabla f\|_2+d_0^{-1}\|f\|_2\bigr).
$$

Young's inequality absorbs an arbitrarily small fraction of \(\|\nabla f\|_2^2\), giving (F) with

$$
B\le C\left(K+Z_+^2+\frac{Z_+}{d_0}\right).
\tag{23}
$$

For example, the one-dimensional family \(R_j=(j^2,0,0)\), \(Z_j=1\), has uniform \(d_0\) and \(K\), so the theorem applies uniformly in the number of nuclei. By contrast, a cubic lattice of unit charges has a potential of order \(k^2\) in a fixed-size interior region when the side length is \(k\). A translated normalized bump in (F) then forces \(B\) to grow at least on that scale. This shows that minimum separation alone does not yield a uniform form constant; it is not a counterexample to a direct response theorem without (F).

# Thomas-Fermi response without a geometry hypothesis

Let \(a>0\), and define the admissible class

$$
\mathcal A_N^{\mathrm{TF}}
=\left\{\rho\in L^1(\mathbb R^3)\cap L^{5/3}(\mathbb R^3):
\rho\ge0,\ \int_{\mathbb R^3}\rho\le N\right\}.
$$

For \(\rho\in\mathcal A_N^{\mathrm{TF}}\), define

$$
\mathcal F_R(\rho)
=a\int\rho^{5/3}-\int V_R\rho
+\frac12\mathcal D(\rho,\rho),\qquad
\mathcal D(f,g)=\iint\frac{f(x)g(y)}{|x-y|}\,dx\,dy.
\tag{24}
$$

The relaxed mass constraint allows missing electrons to be sent to infinity; it has the same infimum as the exact mass constraint. Let \(\rho_0\) be a minimizer and
\[
f_R^{\mathrm{TF}}=\inf_{\rho\in\mathcal A_N^{\mathrm{TF}}}\mathcal F_R(\rho).
\]
For a competitor \(\rho\), write \(A=\mathcal F_R(\rho)-f_R^{\mathrm{TF}}\).

For \(q\ge0\) and \(b\notin\{R_j\}\), define the source-perturbed functional

$$
\mathcal F_{R,q,b}^{\mathrm{TF}}(\rho)
=\mathcal F_R(\rho)+qV_R(b)
-q\int_{\mathbb R^3}\frac{\rho(x)}{|x-b|}\,dx,
\qquad \rho\in\mathcal A_N^{\mathrm{TF}}.
$$

Its infimum and the corresponding insertion energy decrease are

$$
\begin{aligned}
f_{R,q,b}^{\mathrm{TF}}
&=\inf_{\rho\in\mathcal A_N^{\mathrm{TF}}}
\mathcal F_{R,q,b}^{\mathrm{TF}}(\rho),\\
G_R^{\mathrm{TF}}(q;b)
&=f_R^{\mathrm{TF}}-f_{R,q,b}^{\mathrm{TF}}\\
&=\sup_{\rho\in\mathcal A_N^{\mathrm{TF}}}
\left\{q\left[(|\cdot|^{-1}*\rho)(b)-V_R(b)\right]
-\left[\mathcal F_R(\rho)-f_R^{\mathrm{TF}}\right]\right\}.
\end{aligned}
$$

**Theorem 5 (uniform Thomas-Fermi local response).** There is a constant \(C_a\), independent of the number, charges, and positions of the nuclei, of \(N\), and of \(b\), such that

$$
(\,|\cdot|^{-1}*\rho\,)(b)-V_R(b)\le C_a A^{4/7}.
\tag{25}
$$

The associated fixed-geometry insertion energy decrease satisfies

$$
G_R^{\mathrm{TF}}(q;b)\le C_a(q+q^{7/3}).
\tag{26}
$$

*Proof.* Set

$$
\phi=V_R-|\cdot|^{-1}*\rho_0,\qquad
h=|\cdot|^{-1}*(\rho-\rho_0),\qquad u=h-\phi.
$$

Set \(g=(5a/3)\rho_0^{2/3}-\phi\). The Kuhn--Tucker conditions for the
relaxed constraint \(0\le\int\rho\le N\) give a constant
\(\mu_{\rm TF}\le0\) such that \(g=\mu_{\rm TF}\) on
\(\{\rho_0>0\}\), \(g\ge\mu_{\rm TF}\) on \(\{\rho_0=0\}\), and
\(\mu_{\rm TF}(\int\rho_0-N)=0\). In particular,
\((5a/3)\rho_0^{2/3}\le\phi\) on the support of \(\rho_0\). Moreover
\(\phi\ge0\): if \(\phi<0\), then \(\rho_0=0\), and \(\phi\) is
harmonic there away from the nuclei. The minimum principle, together
with \(\phi\to0\) at infinity and \(\phi\to+\infty\) at each nucleus,
excludes a negative minimum.

Writing \(\delta\rho=\rho-\rho_0\), the exact expansion of (24) is
\[
A=\frac1{8\pi}\int|\nabla h|^2
+a\int J(\rho,\rho_0)+\int g\,\delta\rho.
\]
The Euler conditions and the mass constraint show that the last term is
nonnegative:
\[
\int g\,\delta\rho
=\mu_{\rm TF}\left(\int\rho-\int\rho_0\right)
+\int_{\{\rho_0=0\}}(g-\mu_{\rm TF})\rho\ge0.
\]
Indeed, when \(\mu_{\rm TF}<0\), complementarity gives
\(\int\rho_0=N\), so the first term is nonnegative; when
\(\mu_{\rm TF}=0\), it vanishes. The second term is nonnegative by the
Euler condition. Hence

$$
A\ge \frac1{8\pi}\int|\nabla h|^2
+a\int J(\rho,\rho_0),\qquad
J(x,y)=x^{5/3}-y^{5/3}-\frac53y^{2/3}(x-y).
\tag{27}
$$

Thus \(\|h\|_6\le C\sqrt A\), by Sobolev's inequality. On
\(\Omega=\{u>0\}\), \(0\le\phi<h\); the Euler inequality then gives
\(\rho_0^{5/3}\le C_a|h|^{5/2}\), also trivially where \(\rho_0=0\).
Convexity gives
\(\rho^{5/3}\le C(J(\rho,\rho_0)+\rho_0^{5/3})\). Since (27) implies
\(\int J\le A/a\), Hölder's inequality yields
\[
\int_{B_r(b)}|h|^{5/2}
\le |B_r|^{7/12}\|h\|_6^{5/2}
\le Cr^{7/4}A^{5/4}.
\]
Consequently, for every ball \(B_r(b)\),

$$
\int_{B_r(b)\cap\Omega}\rho^{5/3}
\le C_a\left(A+r^{7/4}A^{5/4}\right).
\tag{28}
$$

Here the second term follows from Hölder and \(\|h\|_6\le C\sqrt A\).

Since \(-\Delta u=4\pi\rho-4\pi\sum_jZ_j\delta_{R_j}\), and \(u\le0\) near each nucleus, the positive part \(u_+\) satisfies, in distributions,

$$
-\Delta u_+\le4\pi\rho\,\mathbf 1_\Omega.
\tag{29}
$$

This is the positive-part form of Kato's inequality; \(\Omega\) contains
no nuclei because \(u\le0\) near each nucleus. A local Green-function
and mean-value estimate gives
\[
u_+(b)\le Cr^{-3}\int_{B_r(b)}u_+(x)\,dx
+C\int_{B_r(b)}\frac{\rho(x)\mathbf1_\Omega(x)}{|x-b|}\,dx.
\]
Since \(\phi\ge0\), \(u_+\le|h|\), and the first term is at most
\(Cr^{-1/2}\sqrt A\). Hölder's inequality and
\(\||x-b|^{-1}\|_{L^{5/2}(B_r)}=Cr^{1/5}\) bound the second term using
(28), giving

$$
u_+(b)\le C r^{-1/2}\sqrt A
+C_a r^{1/5}\left(A+r^{7/4}A^{5/4}\right)^{3/5}.
\tag{30}
$$

For every \(A>0\), take \(r=A^{-1/7}\), which is allowed to exceed
one in this Thomas--Fermi argument. Then
\(r^{-1/2}\sqrt A=A^{4/7}\), and the second term in (30) is also at
most \(C_aA^{4/7}\). If \(A=0\), (27) gives \(h=0\), hence
\(u=-\phi\le0\). Since \(u(b)=(|\cdot|^{-1}*\rho)(b)-V_R(b)\), (25)
follows. The variational representation above and optimization in \(A\)
give (26). \(\square\)

## Scale of the Thomas-Fermi insertion bound

The power \(7/3\) in (26) is consistent with the Thomas-Fermi scaling and cannot be replaced by a smaller power uniformly over all source charges. With no original nuclei, take a trial density

$$
\rho(x)=\alpha q R^{-3}f(x/R),
\qquad f\ge0,\quad\int f=1,
$$

where \(f\) is smooth and compactly supported and \(0<\alpha\le1\). Its kinetic, pair, and source terms scale as

$$
a(\alpha q)^{5/3}R^{-2}\int f^{5/3}
+\frac{(\alpha q)^2}{2R}\mathcal D(f,f)
-\frac{\alpha q^2}{R}\int\frac{f(x)}{|x|}\,dx.
$$

Choose \(\alpha\) small enough that the coefficient of \(R^{-1}q^2\) is negative, and then choose \(R\) proportional to \(q^{-1/3}\). The resulting energy decrease is at least \(cq^{7/3}\) for large \(q\). This is a Thomas-Fermi scaling example, not a sharpness claim for the quantum theorem.

# Scope and open quantum question

The fixed-nuclei Schrödinger results leave a specific gap. The direct bound (12) grows like \(Z^{4/3}\); the charge-uniform theorem (16) requires a family-uniform form bound. Neither proves a uniform quantum response estimate for arbitrary dense geometries with only a minimum separation condition. One sufficient route, identified by the Thomas-Fermi comparison, would be a uniform local bound on the \(L^{5/3}\) density and on the relevant Sobolev norm of the net potential on the set where it is positive. We do not establish those estimates for the exact many-body problem.

The fixed-nuclei preprint [3] is relevant but has a different target. Its stated conclusions concern strict binding of excess electrons and the exterior mass of neutral atoms. The present results concern a pointwise field \(S_\Psi(b)-V_R(b)\), for a state measured against the fixed-\(N\) spectral bottom \(e_R(N)\). In particular:

- an infimum over particle-number sectors, \(\inf_k e_R(k)\), is not the fixed-sector reference \(e_R(N)\);
- a bound on the positive part of \(V_R-S_\Psi\) does not bound the positive part of \(S_\Psi-V_R\);
- a radius or center-based estimate does not automatically give a uniform pointwise estimate for every \(b\).

These are scope distinctions, not a claim that the preprint cannot imply other results. A line-by-line novelty comparison and independent verification of all cited arguments remain necessary before making a priority statement.

# Conclusion

The infinite-mass limit and the fixed-geometry response problem have different variational reference energies. The deformation penalty \(\Delta_R\) is real and may diverge, so a mobile-nucleus theorem does not automatically yield a clamped-geometry theorem. For fixed nuclei, the exact quantum theory gives a \(4/7\) response exponent with an explicit total-charge cost, and removes that cost under a form-boundedness hypothesis. Thomas-Fermi theory admits a geometry-uniform result by a distinct screened-potential argument. Extending the uniform bound to arbitrary dense quantum geometries remains open.

## Data availability {.unnumbered}

No numerical or computational data were generated or used in this analytical work.

## Conflict of interest {.unnumbered}

The author declares no conflict of interest.

## References {.unnumbered}

1. E. H. Lieb and W. E. Thirring, “Bound for the Kinetic Energy of Fermions Which Proves the Stability of Matter,” *Physical Review Letters* **35**, 687–689 (1975), doi:10.1103/PhysRevLett.35.687.
2. E. H. Lieb and W. E. Thirring, “Inequalities for the moments of the eigenvalues of the Schrödinger Hamiltonian and their relation to Sobolev inequalities,” in *Studies in Mathematical Physics* (Princeton University Press, Princeton, 1976), pp. 269–303.
3. OpenAI, “Uniform excess charge for Coulomb molecules and the outer radius of neutral atoms,” preprint (2026), doi:10.83295/yt26-7h7t.
4. A. Villar García, “The Charge-Two Insertion Problem: Short-range stability and particle restoration in hydrogen,” *Journal of Mathematical Physics*, manuscript no. JMP26-AR-03755 (under review).
5. A. Villar García, “Local Response Bounds for Positive-Charge Insertion in Mobile Coulomb Systems,” *Journal of Mathematical Physics*, manuscript no. JMP26-AR-03959 (under review).
6. E. H. Lieb and B. Simon, “The Thomas-Fermi Theory of Atoms, Molecules and Solids,” *Advances in Mathematics* **23**, 22–116 (1977), doi:10.1016/0001-8708(77)90108-6.
