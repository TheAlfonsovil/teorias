# A Single Charge-Two Defect in Mobile Coulomb Hydrogen

## Abstract

We study whether adding one point nucleus of charge two to a purely hydrogenic dianion can lower its fully relaxed Coulomb energy by an arbitrarily large amount. Electrons are antisymmetric, nuclei are mobile and labeled, and energies are spectral bottoms. Removing the two excess electrons changes the reference energy by a uniformly bounded amount. Subtracting the isolated helium energy then reduces the problem to the energy gained relative to a separated neutral helium atom and neutral hydrogen aggregate. We give an exact variational splitting into two protons that preserves the interaction with the precursor but adds a conditional kinetic cost and proton–proton repulsion. An explicit trial family shows that extensive energy bounds and bounded source kinetic energy alone do not control this conditional cost. A finite-basis calculation with two fixed protons illustrates how electrons escaping to infinity can mimic a molecular dianion; it does not determine the mobile spectral bottom. No uniform bound or divergent spectral sequence is obtained for the unrestricted point-source problem.

## 1. The comparison to be proved

Work in atomic units and in the model of [1,2]. Write \(\boldsymbol m=(m_1,\ldots,m_M)\) for the masses of the original charge-one nuclei, where \(m_j\ge m_p\). Write \(E_{\rm H}(n;\boldsymbol m)\) for the hydrogen-only bottom with \(n\) electrons. In the insertion problem \(N=M+2\), and the inserted nucleus has charge \(+2\) and mass \(m>0\). Define

$$
A=E_{\rm H}(M;\boldsymbol m),\qquad
D=E_{\rm H}(M+2;\boldsymbol m),\qquad
B(m)=E_2(m),\qquad
S_2(m)=D-B(m).
$$

Here \(B(m)\) is the neutral product bottom, not the energy of a prescribed molecular structure. Let \(P\) be the bottom with \(N\) electrons and two added protons in place of the charge-two nucleus. The one-proton bounds in [2, §3.2] give

$$
0\le D-P\le 2C_p ,
\tag{1}
$$

with \(C_p\) independent of \(M\) and the isotope masses. Indeed, the intermediate and final proton products have only charge-one nuclei. In particular, \(S_2(m)\) is uniformly bounded if and only if \(P-B(m)\) is uniformly bounded **above**, even when the latter difference can be negative. For \(m\ge m_p/2\) it is strictly positive by [2, §4.3]. That strict comparison does not control its size. The unconditional estimate from [2] is \(S_2(m)=O((M+1)^{6/11})\).

## 2. A neutral reference and a criterion for counterexamples

### 2.1 The two excess electrons cost at most a constant

Let \(b_{\rm H}\) be a stability constant such that \(E_{\rm H}(n;\boldsymbol m)\ge-b_{\rm H}n\) for \(n\ge M\), with no upper bound on the masses. Such a constant follows from stability with charge-one nuclei, uniformly over nuclear configurations, and nonnegative nuclear kinetic energy. By the virial deletion sum rule of [2, Eq. (7)], for \(n=M+1,M+2\) we have

$$
0\le E_{\rm H}(n-1;\boldsymbol m)-E_{\rm H}(n;\boldsymbol m)
\le \frac{3|E_{\rm H}(n;\boldsymbol m)|}{n}\le 3b_{\rm H}.
$$

The first inequality uses a free electron at infinity; the last two do not require an eigenstate or binding of the extra electron. Consequently

$$
0\le A-D\le 6b_{\rm H},
\qquad
A-B(m)-6b_{\rm H}\le S_2(m)\le A-B(m).
\tag{2}
$$

Thus it is enough to study a *neutral-to-neutral* difference: add the charge-two nucleus and two electrons to neutral hydrogen. A diverging neutral-reference difference would prove divergence for the original dianion problem as well.

### 2.2 The defect energy after subtracting isolated helium

Let \(E_{\rm He}(m)\) be the bottom for the charge-two nucleus and two electrons alone. Set \(a_M=A-D\) and \(b_M=A+E_{\rm He}(m)-B(m)\), with the isotope list and source mass implicit. By separation, \(b_M\ge0\), and (2) gives \(0\le a_M\le6b_{\rm H}\). The decomposition

$$
S_2(m)=-E_{\rm He}(m)+b_M-a_M
$$

separates the energy released by forming isolated helium from two corrections: \(a_M\) is the energy gained by giving the two electrons to pure hydrogen instead of leaving them free, and \(b_M\) is the additional energy gained by allowing the neutral product to relax rather than keeping helium and neutral hydrogen apart. For a fixed source mass, a uniform bound on \(S_2\) is equivalent to a uniform bound on \(b_M\). The same equivalence holds across source masses because \(-4\le E_{\rm He}(m)\le0\) Ha, by dropping the source kinetic energy and electron repulsion for the lower bound and separating all particles for the upper bound.

There is also a constraint on how \(b_M\) can grow. If the neutral product bottom is realized by a partition into neutral fragments, let \(J\) be the subset of original nuclei in the fragment containing the charge-two nucleus and \(J_\ell\) the other subsets. Write \(A(J)\) and \(B(J;m)\) for the corresponding neutral bottoms. By [2, §4.3], the pure-hydrogen terminal fragments are neutral and the product energy is \(B(J;m)+\sum_\ell A(J_\ell)\). Since \(A\le A(J)+\sum_\ell A(J_\ell)\) by separation,

$$
b_M\le A(J)+E_{\rm He}(m)-B(J;m).
$$

In particular, if the source-containing fragment has fewer than \(M\) original nuclei, this system cannot give a strictly larger defect energy than all smaller systems in the class. Increasing the number of neutral fragments that separate from the defect is not a mechanism for divergence.

### 2.3 Homogeneous isotope: what the bulk energy can certify

Fix a single isotope mass for the original nuclei and fix \(m\). Write \(A_M\) and \(B_M(m)\) for the corresponding neutral bottoms. By separating compact trials, with electronic antisymmetrization between disjoint supports,

$$
A_{M+K}\le A_M+A_K,\qquad B_{M+K}(m)\le B_M(m)+A_K.
$$

Set

$$
e_{\rm H}=\inf_{k\ge1}\frac{A_k}{k}=\lim_{k\to\infty}\frac{A_k}{k},
\qquad R_M=A_M-Me_{\rm H}\ge0,\qquad A_0=R_0=0 .
$$

For the limit, write \(M=sk+r\) with \(0\le r<k\) and bound \(A_M\) by \(sA_k+A_r\); stability makes the infimum finite. This definition optimizes over fully relaxed hydrogen clusters, including dissociation. It does not select a crystalline phase or a density. Equations (2) give the exact bracket

$$
R_M+\big[Me_{\rm H}-B_M(m)\big]-6b_{\rm H}
\ \le\ S_2(m)\ \le\
R_M+\big[Me_{\rm H}-B_M(m)\big].
\tag{3}
$$

Two distinctions matter:

1. **A sufficient counterexample certificate.** If neutral doped trials of energies \(h_M\) satisfy \(Me_{\rm H}-h_M\to+\infty\) along a subsequence, then \(S_2(m)\to+\infty\) along that subsequence. It suffices to use a certified external lower bound on \(Me_{\rm H}\) in this test. Replacing \(e_{\rm H}\) by an upper bound from an atomic or molecular trial does not certify divergence.
2. **A conditional equivalence.** If \(\sup_M R_M<\infty\), uniform insertion is equivalent to the existence of \(C\) such that \(B_M(m)\ge Me_{\rm H}-C\). For instance, if \(A_k/k=e_{\rm H}\) for some finite \(k\), then \(R_M\le\max_{0\le r<k} R_r\) by tiling with \(k\)-nucleus clusters. Neither such attainment nor a bounded remainder follows from subadditivity. The numerical sequence \(M e+\sqrt M\) is subadditive and has limiting slope \(e\), yet its remainder diverges. This is a fact about the argument, not a model of Coulomb hydrogen.

Without the bounded-remainder hypothesis, divergence could in principle occur even if \(B_M(m)\ge Me_{\rm H}-C\). To test the original problem directly one can instead use certified finite bounds \(L_M\le A_M\) and \(B_M(m)\le U_M\); then \(S_2(m)\ge L_M-U_M-6b_{\rm H}\). A high local Coulomb moment in a doped trial does not provide the needed energy comparison.

## 3. Exact splitting by conditional duplication

### 3.1 Construction

Let \(\Psi(X,y)\) be a normalized form-domain trial for \(B(m)\), where \(X\) contains all precursor coordinates and electron spins, and \(y\) is the added nucleus. Integrals in \(X\) include the spin sum. Set

$$
p(X)=\int |\Psi(X,y)|^2\,dy,\qquad
a_X(y)=\frac{|\Psi(X,y)|}{\sqrt{p(X)}}\quad (p(X)>0).
$$

Define a two-proton trial by

$$
\Phi(X,z_1,z_2)=\Psi(X,z_1)a_X(z_2)
$$

on \(\{p>0\}\), extending it by zero elsewhere. Both new nuclear coordinates have, conditional on \(X\), the old charge-two coordinate's distribution \(a_X^2\,dy\). The total interaction of the two protons with all precursor particles is therefore **equal** in expectation to that of the charge-two nucleus. Likewise the \(X\)-marginal, hence every precursor pair potential, is unchanged. The only new potential term is

$$
J[\Psi]=\int p(X)\iint
\frac{a_X(z)^2a_X(z')^2}{|z-z'|}\,dz\,dz'\,dX.
$$

The modulus in \(a_X\) is essential: it is invariant under electron permutations, whereas \(\Psi\) changes sign. Thus \(\Phi\) retains electronic antisymmetry. No exchange symmetry of the new proton labels is needed.

### 3.2 The exact kinetic cost

For each spatial precursor coordinate \(X_b\), write \(\mu_b\) for its particle's mass (one for an electron). Define

$$
\begin{aligned}
F_X[\Psi]&=\sum_b\frac{1}{2\mu_b}\int p(X)
       \|\nabla_b a_X\|_{L^2_y}^2\,dX,\\
T_y[\Psi]&=\frac{1}{2m}\int|\nabla_y\Psi|^2\,dX\,dy,\qquad
T_y^{\rm abs}[\Psi]=\frac{1}{2m}\int|\nabla_y|\Psi||^2\,dX\,dy .
\end{aligned}
$$

The weighted derivative defining \(F_X\) can equivalently be taken as \(\nabla_b|\Psi|-a_X\nabla_b\sqrt p\) on \(\{p>0\}\), with zero on \(\{p=0\}\). Indeed the derivative of \(\|\Psi(X,\cdot)\|_{L^2_y}\) is the projection on the unit vector in the radial direction of this Hilbert space. The norm and modulus maps are Lipschitz, and the map \(u\mapsto u\otimes |u|/\|u\|\) with value zero at \(u=0\) is Lipschitz from \(L^2_y\) to \(L^2_{z_1,z_2}\): splitting the difference of two tensors and using \(|\|u\|-\|v\||\le\|u-v\|\) gives a Lipschitz constant at most three. Thus the construction preserves the weak \(X\)-derivatives; on \(\{p>0\}\) the ordinary product and norm derivative rules apply, and on the zero set the weak derivatives of the vanishing functions are zero almost everywhere. The resulting identity is

$$
F_X[\Psi]=
\sum_b\frac{1}{2\mu_b}
\left(\int|\nabla_b|\Psi||^2\,dX\,dy-\int|\nabla_b\sqrt p|^2\,dX\right).
\tag{4}
$$

In differentiating \(\Phi\), the cross term vanishes because \(\int a_X\nabla_b a_X\,dy=0\). The precursor kinetic energy increases by exactly \(F_X\); the two proton kinetic energies are \(mT_y/m_p\) and \(mT_y^{\rm abs}/m_p\), respectively. These finite terms prove \(\Phi\) is admissible. This yields the variational inequality

$$
\boxed{\displaystyle
P-B(m)\le \varepsilon+F_X[\Psi]
+\left(\frac{m}{m_p}-1\right)T_y
+\frac{m}{m_p}T_y^{\rm abs}+J[\Psi]}
\tag{5}
$$

for every trial \(\Psi\) of energy at most \(B(m)+\varepsilon\). Hardy's inequality in the second proton coordinate, with \(X,z_1\) fixed and then integrated, gives \(J\le 2\sqrt{2mT_y^{\rm abs}}\) by Cauchy–Schwarz. Also \(T_y^{\rm abs}\le T_y\). In particular, for fixed \(m\) and a uniformly bounded energy error, bounds on both \(F_X\) and \(T_y\) in such trials would suffice for uniform insertion. This is an alternative to the signed short-range response criterion of [2, §5], not an estimate of that response. It requires no spatial cut-off for the electrostatic potentials.

There is a one-sided spectral estimate for the source kinetic term. Testing the same \(\Psi\) after doubling the source mass gives

$$
T_y[\Psi]\le 2\big[B(m)-B(2m)+\varepsilon\big].
\tag{6}
$$

Thus a uniform bound on this *finite mass increment*, together with a bound on \(F_X\) in trials within a fixed energy error, would imply the desired estimate at \(m\). The right-hand side of (6) is not bounded by the extensive virial estimate. Nor does (6) use or justify interchanging the infinite-mass and large-system limits.

For \(0<m<m_p/2\), one can eliminate the mass-increment requirement altogether. Put \(c=1-2m/m_p>0\) and \(t=T_y^{\rm abs}\). The two kinetic terms in (5) sum to at most \(-ct\), since \(T_y\ge t\) and \(m/m_p-1<0\). Completing the square gives \(-ct+J\le -ct+2\sqrt{2mt}\le 2m/c\), so

$$
S_2(m)\le 2C_p+\varepsilon+F_X[\Psi]+\frac{2m}{1-2m/m_p}.
\tag{7}
$$

This removes one obstruction for sufficiently light sources, but it neither controls \(F_X\) nor bounds the physical-mass gain by monotonicity: the gain is nondecreasing in the source mass.

### 3.3 Bounded source kinetic energy does not control the conditional derivative

Here is an obstruction to estimating \(F_X\) by total energy growth and bounded \(T_y\) alone. Take a product of compactly supported unit-size nuclear packets and a Slater determinant \(\psi_0(X)\) of translated copies of a single smooth unit-size electron orbital \(f\) with a fixed spin, all precursor packets separated by at least \(N^3\) from each other and from the origin. Let \(g\) be a smooth nonnegative normalized packet near the origin, \(d>0\) a fixed displacement, \(\mathbf e_1\) the first spatial unit vector, and set

$$
\Theta(X)=\sum_{i=1}^{N} (x_i)_1,\qquad
\Psi(X,y)=\psi_0(X)\,g\big(y-d\sin\Theta(X)\,\mathbf e_1\big).
$$

The spin-orbital supports are disjoint and the modulation is electron-permutation invariant. We have \(p=|\psi_0|^2\), \(T_y=\|\nabla g\|_2^2/(2m)\), and

$$
F_X=\frac{Nd^2}{2}\|\partial_1 g\|_2^2
\int p(X)\cos^2\Theta(X)\,dX .
$$

In the last integral, disjointness of the orbitals reduces the expectation of the symmetric product \(e^{2i\Theta}\) to a product of one-orbital expectations. Its modulus is \(\left|\int |f(x)|^2 e^{2ix_1}\,dx\right|^N\to0\), since a nonzero smooth packet cannot be supported on a level set of that phase. Thus the integral tends to \(1/2\) and \(F_X\) grows linearly. Total kinetic energy is \(O(N)\), by the same product differentiation as in (4), and all Coulomb-pair distances are \(\gtrsim N^3\) on the support for large \(N\), so the total potential expectation is \(O(N^{-1})\) in absolute value. These are only form-domain trials, not approximate ground states. The example rules out deducing a bound on \(F_X\) from those kinetic and potential estimates, not a bound on \(F_X\) in energetically selected trials.

## 4. Small-system check: two protons and four electrons

The case \(M=0\) is exactly isolated helium formation: \(a_0=b_0=0\). For \(M=2\), the separate [small-aggregate note](./agregados_pequenos_q2.md) identifies the relevant dissociation channels. The follow-up [calculation](./h2_dianion.md) tests the hydrogen-only precursor with two fixed protons. It compares full configuration interaction (FCI) energies with two, three, and four electrons in the same finite Gaussian basis, including diffuse functions to represent electrons escaping to infinity.

Near the neutral equilibrium separation, \(R=1.40\) bohr in the calculation, the four-electron energy approaches the two-electron energy from above as the diffuse functions are broadened and moved away from the nuclei. In the most diffuse basis tested, the difference is \(4.859\times10^{-6}\) Ha (\(0.132\) meV), and approximately two electrons occupy the diffuse subspace. That difference measures the residual cost of representing the two extra electrons in this calculation; it is not an error bound for \(a_2\). The neutral energy itself differs from the high-precision fixed-nuclei benchmark at a nearby separation by about \(0.028\) Ha. At large separations a different branch is consistent with two hydrides: it falls below the neutral energy *at the same separation*, but not below the minimum neutral energy found in the scan. A fixed-separation crossing is not a bound state below the relaxed dissociation threshold.

For comparison with the mobile problem, write \(u_n=\inf_{R>0}U_n(R)\), where \(U_n(R)\) is the exact fixed-proton bottom with \(n\) electrons and includes nuclear repulsion. Dropping the nuclear kinetic energy and taking electronic sections yields \(A_2\ge u_2\) and \(D_2\ge u_4\), hence

$$
0\le a_2\le (A_2-u_2)+(u_2-u_4).
$$

Neither term is bounded by the small same-basis FCI difference: a finite-basis scan provides trial upper bounds, not a lower bound on \(u_4\), and does not include proton motion. Even equality \(u_4=u_2\) would leave the first term in this comparison. The calculation supports using \(\mathrm H_2+2e^-\) as a working reference for this small precursor, not asserting \(D_2=A_2\). It does not compute the neutral defect energy \(b_2\) or establish a trend with \(M\).

## 5. Conclusion

The quantity that could diverge is the energy gained *beyond* isolated helium formation, \(b_M\). The two excess electrons change the reference by at most \(6b_{\rm H}\), and separated neutral spectators cannot increase the defect energy relative to that of the fragment containing the source. These are statements about relaxed spectral bottoms, not assumptions about the fate of extra electrons in a given geometry.

The exact splitting in (5) identifies one route to a bound: control the conditional kinetic cost and source kinetic energy in final trials within a common additive error of the bottom. The trial family in §3.3 shows why bounds on extensive kinetic and potential energies alone, even with bounded source kinetic energy, cannot supply the conditional estimate. It says nothing about whether that estimate holds in near-minimizing states. In the opposite direction, (3) explains what would certify a counterexample: a sequence of doped trial energies separated by a diverging amount from certified lower bounds on the pure-hydrogen reference, or the corresponding bounds on the finite-system energies when the bulk comparison is inconclusive.

For the unrestricted point nucleus of charge two in pure hydrogen, the \(O((M+1)^{6/11})\) estimate from [2] remains the general bound established in this series. The small-system calculation does not strengthen it. Neither an \(O(1)\) bound nor a divergent sequence of spectral gains is established here.

## References

1. A. Villar García, [*A Uniform Bound on Proton Insertion in Finite Coulomb Systems with Mobile, Labeled Nuclei*](./manuscript.md), companion manuscript.
2. A. Villar García, [*Nuclear Insertion in Finite Coulomb Systems: Refined Bounds, Ionization, and the High-Charge Obstruction*](./manuscript2.md), §§3–5, companion manuscript.
