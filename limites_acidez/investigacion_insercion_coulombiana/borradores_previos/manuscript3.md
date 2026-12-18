# A Single Charge-Two Defect in Mobile Coulomb Hydrogen

**Alfonso Villar García**  
Independent Researcher

## Abstract

We study whether inserting one point nucleus of charge two into a pure-hydrogen system of net charge \(-2\) has a size-independent energy bound. Electrons are antisymmetric, nuclei are mobile and labeled, and energies are relaxed spectral bottoms. The two excess electrons change the neutral hydrogen reference by a uniformly bounded amount. The question is then whether the neutral product can gain arbitrarily large energy relative to separated helium and neutral hydrogen. Removing a fixed number of neutral hydrogen atoms from a homogeneous reference has bounded cost; a telescoping identity identifies the additional comparison needed for the doped system. We also give a variational splitting into two protons that preserves the interaction with the precursor and adds a conditional kinetic cost and proton–proton repulsion. Extensive energy estimates and bounded source kinetic energy alone do not control that conditional cost, as shown by explicit trial states. Fixed-proton finite-basis calculations distinguish continuum-like electrons from a stretched hydride channel but do not determine the mobile spectral bottom. Neither a uniform bound nor a divergent spectral sequence is established.

**Keywords:** Coulomb systems; charge-two insertion; mobile nuclei; hydrogen aggregates; dissociation thresholds

## 1. The comparison to be proved

Theorem 4 of Manuscript I [1] settles the original one-proton insertion problem in its stated Hamiltonian class, including precursors without hydrogen. Manuscript II [2] refines that bound and extends it to higher charge, giving \(O(1)\) under a favorable composition condition and \(O(L^{6/11})\) without that condition for fixed charge and common bounds on the original nuclei. Pure hydrogen is outside the favorable composition class for \(q=2\) as the system grows: only the inserted nucleus contributes to \(W_2\) in [2, §4.1]. The question studied here is an open extension of the proton theorem, not a missing case of that theorem.

Work in atomic units, without an imposed nuclear exchange symmetry. Write \(\boldsymbol m=(m_1,\ldots,m_M)\) for the masses of the original charge-one nuclei, with \(m_j\ge m_p\), and \(E_{\rm H}(n;\boldsymbol m)\) for the hydrogen-only bottom with \(n\) electrons. In the insertion problem \(N=M+2\), and the inserted nucleus has charge \(+2\) and mass \(m>0\). Define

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

with \(C_p\) independent of \(M\) and the isotope masses. Indeed, the intermediate and final proton products have only charge-one nuclei. In particular, \(S_2(m)\) is uniformly bounded if and only if \(P-B(m)\) is uniformly bounded **above**, even when the latter difference can be negative. For \(m\ge m_p/2\), it is strictly positive by [2, §4.3]. That strict comparison does not control its size. The general bound from [2] is \(S_2(m)=O((M+1)^{6/11})\) in this class.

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

### 2.4 Neutral block deletion and the doped increment

For the homogeneous reference, deleting \(k\) protons and \(k\) electrons has a bounded cost per neutral pair:

$$
0\le A_{L-k}-A_L\le 3k b_{\rm H},\qquad 1\le k<L .
\tag{3a}
$$

To prove this, choose \(k\) labels uniformly without replacement within each species, independently between species. The probability that a pair loses at least one label is \(p=k(2L-k-1)/[L(L-1)]\) for a same-species pair and \(r=1-(1-k/L)^2\le p\) for an electron–proton pair. The mean deleted kinetic energy is \(kT/L\); the mean deleted potential energy is \(pV+(r-p)V_{ep}\ge pV\), since \(V_{ep}\le0\). Each partial trace is an admissible reduced trial with the same spectral bottom \(A_{L-k}\). Thus \(A_{L-k}\le h-kT/L-pV\) for the original trial energy \(h\). In a virialized minimizing sequence this gives \(A_{L-k}-A_L\le(2p-k/L)(-A_L)\le3k b_{\rm H}\), using \(2p-k/L\le3k/L\) and stability. Separation gives \(A_L\le A_{L-k}\le0\) directly and covers the case \(A_L=0\). The bound extends to \(k=L\) by stability and \(A_0=0\).

When all original nuclei have mass \(m_p\), the two-proton comparison has \(P=A_{M+2}\), so (3a) gives \(0\le A_M-P\le6b_{\rm H}\). This controls the pure reference, not the difference \(P-B_M(m)\). To state what would suffice, fix the isotope and \(m\), and define \(\delta_A(M)=A_{M-2}-A_M\), \(\delta_B(M)=B_{M-2}(m)-B_M(m)\) for \(M\ge2\). Then

$$
b_M-b_{M-2}=\delta_B(M)-\delta_A(M).
\tag{3b}
$$

A uniform bound on \(b_M\) is equivalent to an upper bound on the partial sums of these signed differences along the two parity classes, starting from \(b_0\) and \(b_1\). A sufficient, not necessary, condition is \(\sum_{M\ge2}(\delta_B(M)-\delta_A(M))_+<\infty\), where \(x_+=\max(x,0)\). For example, an upper bound \(C M^{-1-\epsilon}\), \(\epsilon>0\), on the difference would suffice; no such decay is proved. Equation (3a) bounds \(\delta_A\) but does not establish this relative estimate. In the doped system, deleting two original protons and two electrons leaves the charge-two source in place and removes, on average, the source interactions \((2/M)V_{py}+(2/(M+2))V_{ey}\), where the two terms are respectively its repulsion from the original protons and attraction to the electrons. They have opposite signs and are not weighted as a single species-independent multiple of the total potential. The deletion budget does not compare their combined contribution with that of the pure reference at the summable accuracy required by this route.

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

## 4. Small-system checks

### 4.1 Zero and one proton: analytic comparisons

For \(M=0\), \(a_0=b_0=0\) and the gain is exactly \(-E_{\rm He}(m)\). The analytic bounds in [2, Eq. (35)] give \(729\mu/256\le S_2(m)\le4\) Ha, with \(\mu=m/(1+m)\). For scale, the sum of the two measured ionization energies of \({}^4\mathrm{He}\) is about \(79.005\) eV [3], not an exact value for this nonrelativistic Hamiltonian.

For \(M=1\), take the original nucleus to have mass \(m_p\). Write \(E_n^{\rm fix}\) and \(E_n^{\rm mob}\) for the bottom with \(n\) electrons around a fixed or mobile proton. The fixed-center atomic maximum-ionization bound [2, Ref. 9] excludes a three-electron bottom below the two-electron threshold, so \(E_3^{\rm fix}=E_2^{\rm fix}\). This theorem is not applied to the mobile proton. The recoil comparison [2, Eq. (31)] gives \(E_n^{\rm mob}\ge E_n^{\rm fix}\) and \(E_2^{\rm mob}-E_2^{\rm fix}\le 2|E_2^{\rm fix}|/(m_p+2)\). Since \(E_2^{\rm fix}\ge-1\) Ha by dropping electron repulsion, we obtain

$$
0\le E_2^{\rm mob}-E_3^{\rm mob}\le\frac{2}{m_p+2}\ {\rm Ha}<0.030\ {\rm eV}.
$$

Thus the extra stabilization relative to \(\mathrm H^-+e^-\) is small, but not proved to be zero. This is a bound on the **third** electron's contribution, not on \(a_1\), which also includes the affinity of neutral hydrogen. Independently, the separated \(\mathrm{He}+\mathrm H\) trial gives \(B_1(m)\le E_{\rm He}(m)-\mu_p/2\), where \(\mu_p=m_p/(1+m_p)\), and \(D_1\ge-1\) Ha. Therefore \(S_2(m)\ge729\mu/256-1+\mu_p/2\) Ha for this precursor; the bound does not imply binding below \(\mathrm{He}+\mathrm H\).

### 4.2 Two protons: channels and a fixed-proton calculation

The four-electron precursor can dissociate into \(\mathrm H_2+2e^-\), \(\mathrm H_2^-+e^-\) (itself possibly a threshold), or \(\mathrm H^-+\mathrm H^-\), among other channels. The atomic comparison in §4.1 does not exclude a four-electron bottom below these channels. Spectroscopic values give a useful scale: relative to \(2\mathrm H+2e^-\), \(\mathrm H_2+2e^-\) gains \(D_0(\mathrm H_2)\simeq4.478\) eV, whereas two separated hydrides gain twice the hydrogen electron affinity, \(2(0.7542)\) eV [1, §2; 4]. Their separation of about \(2.97\) eV is a comparison of channels, not a lower bound on \(D_2\).

To distinguish localized configurations from continuum-like states in a finite basis, place two protons on the \(z\)-axis at \(\pm R/2\). Compute the lowest eigenvalues \(E_n^{\rm FCI}(R)\) of the electronic Hamiltonian plus \(1/R\) by full configuration interaction (FCI), using all determinants in the \(S_z=0,\tfrac12,0\) sectors for \(n=2,3,4\), respectively. For a given row of results, all three electron counts use the same spatial basis. The local basis has uncontracted \(s\)-Gaussians on each proton, of exponents \(0.16885540,\ 0.62391373,\ 3.42525091\); the expanded local basis adds \(0.035\) on each proton. In the midpoint family the diffuse exponents are \(\alpha,4\alpha,16\alpha\) at the origin. In the two-function displaced family both exponents are \(\alpha\), at \(z=\pm\alpha^{-1/2}\). Evaluate the Gaussian overlap and Coulomb integrals analytically and assemble the determinant matrices after orthonormalizing the local basis and the diffuse complement. The reported diffuse occupation is the expectation of the number operator on that complement, summed over spin. The midpoint scan used \(R=0.65,1,1.25,1.35,1.40,1.45,1.55,1.75,2,3,4,6,8,12,20,32\) bohr; the stretched-channel check also used \(128\) bohr.

| Local functions per proton | Diffuse basis at \(R=1.40\) bohr | \(E_4^{\rm FCI}-E_2^{\rm FCI}\) (Ha) | Diffuse occupation, \(n=4\) |
| ---: | --- | ---: | ---: |
| 3 | None | 0.852615874 | 0 |
| 3 | Midpoint, \(\alpha=10^{-2}\) | 0.128760628 | 1.980893 |
| 3 | Midpoint, \(\alpha=10^{-4}\) | 0.009286225 | 2.000034 |
| 3 | Midpoint, \(\alpha=10^{-6}\) | 0.000863912 | 2.000000 |
| 4 | Displaced, \(\alpha=10^{-6}\) | 0.000488970 | 2.000000 |
| 4 | Displaced, \(\alpha=10^{-10}\) | 0.000004859 | 2.000000 |

Near the neutral equilibrium separation the difference decreases across the tested bases, reaching about \(0.132\) meV while two electrons occupy the diffuse complement. This is consistent with two electrons escaping; it is not an error estimate for \(a_2\). The expanded basis at \(R=1.40\) gives \(E_2^{\rm FCI}\simeq-1.14629316\) Ha, about \(0.028\) Ha above the high-precision neutral result at the nearby separation \(R=1.4011\) bohr [5]. Resolving a small same-basis difference does not give comparable accuracy for either absolute energy.

| \(R\) (bohr) | \(E_2^{\rm FCI}\) (Ha) | \(E_3^{\rm FCI}\) (Ha) | \(E_4^{\rm FCI}\) (Ha) | Diffuse occupation, \(n=4\) |
| ---: | ---: | ---: | ---: | ---: |
| 1.40 | -1.146293 | -1.146292 | -1.145804 | 2.000000 |
| 4 | -1.007662 | -1.019866 | -1.019010 | 1.000000 |
| 8 | -0.994301 | -1.010987 | -1.010131 | 1.000000 |
| 32 | -0.994264 | -1.005745 | -1.004889 | 1.000002 |
| 128 | -0.994264 | -1.005745 | -1.009413 | 0.000012 |

The second table uses the expanded local basis and two displaced functions with \(\alpha=10^{-6}\). At \(4\), \(8\), and \(32\) bohr the four-electron energy lies below the neutral value at the same separation, but above the three-electron value, with about one diffuse electron. At \(128\) bohr it lies below both and is consistent with two localized hydrides subject to residual repulsion. Neither branch is competitive with the lowest neutral trial found in the scan (about \(-1.14709\) Ha). A crossing at fixed separation does not establish binding after relaxation. The calculation discretizes the continuum and does not locate resonances.

For comparison with the mobile problem, write \(u_n=\inf_{R>0}U_n(R)\), where \(U_n(R)\) is the exact fixed-proton bottom with \(n\) electrons and includes nuclear repulsion. Dropping the nuclear kinetic energy and taking electronic sections yields \(A_2\ge u_2\) and \(D_2\ge u_4\), hence

$$
0\le a_2\le (A_2-u_2)+(u_2-u_4).
$$

Both terms on the right are nonnegative, the second by electron separation at fixed \(R\). Neither is bounded by the same-basis FCI difference: a finite-basis scan provides trial upper bounds, not a lower bound on \(u_4\), and does not include proton motion. Even equality \(u_4=u_2\) would leave the first term. The calculation supports using \(\mathrm H_2+2e^-\) as a working reference, not asserting \(D_2=A_2\). It does not compute the neutral defect energy \(b_2\).

### 4.3 Two, four, and six protons: a scale in an effective model

On the neutral product side, the calculated \({}^4\mathrm{He}\)–\(\mathrm H_2\) potential at the vibrationally averaged H–H length has a well depth of \(k_{\rm B}(15.870\pm0.065\ {\rm K})\), about \(1.37\) meV [6]. This is a potential depth, not the binding energy of the dimer, and not a bound on \(b_2\) for the full Hamiltonian.

For an illustrative pair-additive model with \(k=M/2\) intact \(\mathrm H_2\) molecules, keep their aggregate Hamiltonian unchanged and add helium kinetic energy and the potentials \(\sum_{j=1}^k v_j\). If \(v_j\ge-v_0\) and \(v_j\to0\) on separation, the energy gained relative to the isolated aggregate and helium satisfies \(0\le b^{\rm pair}_{2k}\le kv_0\). The lower bound is by separation, and the upper bound follows by dropping the helium kinetic energy and applying the pair lower bounds. Taking \(v_0=k_{\rm B}(15.870\ {\rm K})\) in this model gives ceilings of \(1.37,\ 2.74,\ 4.10\) meV for \(M=2,4,6\), respectively. These are neither calculated cluster binding energies nor bounds for the full Coulomb model. The model excludes bond breaking, electron transfer, and nonadditive changes in the electronic energy. It does not determine \(a_4,a_6\) or show saturation. For the full Hamiltonian, the exact comparison in §2.2 applies: if an energy-realizing partition is a helium-containing fragment with two protons plus separated neutral spectators, then \(b_M\le b_2\).

## 5. Conclusion

The quantity that could diverge is the energy gained *beyond* isolated helium formation, \(b_M\). The two excess electrons change the reference by at most \(6b_{\rm H}\), and separated neutral spectators cannot increase the defect energy relative to that of the fragment containing the source. In the homogeneous case, neutral block deletion bounds the undoped energy increment; the remaining question is whether the excess stabilization of the doped increments has bounded signed partial sums. These are statements about relaxed spectral bottoms, not assumptions about the fate of extra electrons in a given geometry.

The exact splitting in (5) identifies one route to a bound: control the conditional kinetic cost and source kinetic energy in final trials within a common additive error of the bottom. The trial family in §3.3 shows why bounds on extensive kinetic and potential energies alone, even with bounded source kinetic energy, cannot supply the conditional estimate. It says nothing about whether that estimate holds in near-minimizing states. In the opposite direction, (3) explains what would certify a counterexample: a sequence of doped trial energies separated by a diverging amount from certified lower bounds on the pure-hydrogen reference, or the corresponding bounds on the finite-system energies when the bulk comparison is inconclusive.

Two possible directions are to estimate the signed electron–nuclear imbalance in the short-range response of [2, §5], or to replace independent conditional duplication by a correlated two-proton trial. For the latter, keeping the two conditional marginals would preserve the mean interaction with the precursor, but would not by itself control the derivatives of the new trial or the proton–proton repulsion. Concavity in the source charge at fixed mass and particle counts does not give the required upper bound: at charges \(0,1,2\), \(E(2)\le2E(1)-E(0)\) bounds \(E(0)-E(2)\) from below, not above.

For the unrestricted point nucleus of charge two in pure hydrogen, the \(O((M+1)^{6/11})\) estimate from [2] remains the general bound established in this series. The fixed-proton calculations and the effective molecular model do not strengthen it. Neither an \(O(1)\) bound nor a divergent sequence of spectral gains is established here; Theorem 4 of Manuscript I is independent of this open question.

## References

1. A. Villar García, [*A Uniform Bound on Proton Insertion in Finite Coulomb Systems with Mobile, Labeled Nuclei*](./manuscript.md), Manuscript I.
2. A. Villar García, [*Nuclear Insertion in Finite Coulomb Systems: Refined Bounds, Ionization, and the High-Charge Obstruction*](./manuscript2.md), Manuscript II.
3. National Institute of Standards and Technology, [*Atomic Data for Helium*](https://physics.nist.gov/PhysRefData/Handbook/Tables/heliumtable1.htm), ionization energies of \({}^4\mathrm{He}\).
4. National Institute of Standards and Technology, [*Hydrogen, Atomic: Ion Energetics*](https://webbook.nist.gov/cgi/cbook.cgi?ID=C12385136&Units=SI&Mask=20#Ion-Energetics), NIST Chemistry WebBook, SRD 69.
5. K. Pachucki, “Born–Oppenheimer Potential for H₂,” *Physical Review A* **82**, 032509 (2010). [doi:10.1103/PhysRevA.82.032509](https://doi.org/10.1103/PhysRevA.82.032509).
6. B. W. Bakr, D. G. A. Smith, and K. Patkowski, “Highly Accurate Potential Energy Surface for the He–H₂ Dimer,” *Journal of Chemical Physics* **139**, 144305 (2013). [doi:10.1063/1.4824299](https://doi.org/10.1063/1.4824299).
