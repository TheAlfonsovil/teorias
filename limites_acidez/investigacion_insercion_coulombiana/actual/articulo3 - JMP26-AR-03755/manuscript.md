# The Charge-Two Insertion Problem: Short-range stability and particle restoration in hydrogen

**Alfonso Villar García**  
Independent Researcher, Santiago de Compostela, A Coruña, Spain

## Abstract

We prove a short-range stability inequality for mobile, labeled protons and antisymmetric electrons in the presence of a fixed charge-two point source. A Yukawa representation by ball overlaps retains a positive nearest-proton repulsion term and yields an extensive \(4/3\)-moment bound on nuclear occupation in fixed-size cubes. Under explicit electronic separation hypotheses, we also prove particle-restoration estimates, including one for electron-only removal that requires no bound on local nuclear multiplicity. For the insertion problem, a radial proton probe bounds the softened signed source field, leaving a compact signed charge moment as a sufficient target for a uniform insertion bound. A localized virial identity expresses this moment on minimizing sequences in terms of the Coulomb stress, kinetic energy, and transport Jacobian, without assuming a ground-state eigenvector. The compact moment is not bounded uniformly here, and uniform charge-two insertion remains open.

**Keywords:** Coulomb systems; stability of matter; IMS localization; mobile nuclei; nuclear insertion

## 1. Model and scope

**The open charge-two problem.** Compare pure mobile hydrogen with \(M\) protons and \(M+2\) electrons to the same system with a fixed \(+2\) point source at the origin. If \(D_M\) and \(B_M\) are the respective spectral bottoms, is \(D_M-B_M\) bounded above by a constant independent of \(M\) and of the proton masses \(m_j\ge m_p\)? The precursor has charge \(-2\), the product is neutral, and the electron count is unchanged. No bound is asserted for a clamped arrangement of the original protons.

The companion article [4] bounds the higher-charge insertion gain by \(O(L^{6/11})\), with \(L\) the final number of nuclei. Its estimate is uniform in the inserted mass and passes to a fixed source by taking the infinite-mass limit at each fixed system size. This leaves the size-uniform question open. Here we prove short-range estimates for the point-source model and identify a signed local observable whose control would answer the question.

- **Proved estimates.** Theorem 1 obtains nearest-neighbor repulsion for the difference of point and packet interactions, yielding the extensive occupation bound (8). Its full-Coulomb precedent is the electrostatic inequality of Lieb and Yau [3]; the classical equal-charge formulation we use below is given in [2, Theorem 1]. Propositions 2 and 4 give restoration estimates under their stated separation hypotheses; Proposition 4 needs no bound on local nuclear multiplicity. Proposition 3 shows why controlling the bare cross attraction is not a substitute for the relative energy comparison.
- **Proved reductions.** The sector estimate (7) would imply the uniform insertion bound if its kinetic coefficient \(\lambda\) satisfies the smallness condition in Section 5. Independently of (7), a radial proton probe controls the softened signed field. The localized virial identity in the Supplementary Material, (S6), expresses the remaining compact correction on minimizing sequences without requiring an eigenstate.
- **Open estimate.** A size-independent upper bound in (9) would suffice to finish the direct comparison. Neither (9) nor the sector hypothesis (7) is proved here.

Use atomic units. There are \(M\) labeled mobile protons of masses \(m_j\ge m_p>0\), \(N=M+2\) spin-\(\tfrac12\) electrons, and a fixed \(+2\) source at the origin. On the electronic antisymmetric subspace of the joint position-spin space we use the \(H^1\) quadratic-form domain, with no proton exchange restriction. The Hamiltonian \(H\) contains the kinetic energies \(-\Delta_a/(2m_a)\), the Coulomb interactions \(z_a z_b/|x_a-x_b|\) between mobile charges \(z_a=\pm1\), and \(2z_a/|x_a|\) from the source; \(m_a=1\) for an electron. At fixed particle counts, Hardy's inequality gives infinitesimal kinetic form bounds for the Coulomb terms, both at fixed centers and in relative pair coordinates. Write \(E=B_M=\inf\sigma(H)\); the main results do not assume that \(E\) is an eigenvalue. Theorem 1 applies to subsystems with arbitrary proton and electron counts, without a neutrality hypothesis.

## 2. Short-range stability

Fix \(h>0\) and a smooth radial nonnegative probability density \(\rho_h\) supported in \(B_h\). Set \(v(x)=|x|^{-1}\), \(w=v-v*\rho_h\), and \(D=v-v*\rho_h*\rho_h\). Newton's theorem gives \(0\le w\le v\) and \(0\le D\le v\), supported in \(B_h\) and \(B_{2h}\), respectively, up to the boundary. For a subsystem of \(n\) protons and \(k\) electrons let

$$
V_{\rm short}=\sum_{a<b}z_a z_bD(x_a-x_b)+2\sum_a z_a w(x_a).
$$

**Theorem 1.** Let \(\delta_j\) be the distance from proton \(j\) to the nearest other proton or to the source, whichever is closer. For every \(\alpha>0\) there are a universal \(c>0\) and \(C_{\alpha,\rho_h}<\infty\), independent of \(n,k\) and the nuclear geometry, such that on electronically antisymmetric states,

$$
\alpha T_e+V_{\rm short}
\ge c\sum_{j=1}^n\delta_j^{-1}-C_{\alpha,\rho_h}(n+k+1).
\tag{1}
$$

The same conclusion holds with \(D(\delta_j)\) in place of \(\delta_j^{-1}\).

*Proof.* In the Fourier convention \(\widehat v(\xi)=4\pi/|\xi|^2\), put \(m(\xi)=|\widehat\rho_h(\xi)|^2\). Equality in \(|\widehat\rho_h(\xi)|\le1\) would force the phase \(e^{-ix\cdot\xi}\) to be constant almost everywhere where \(\rho_h>0\). This set contains an open ball, so equality is impossible for \(\xi\ne0\). By radial symmetry and Taylor expansion,
\(1-m(\xi)=\sigma_h^2|\xi|^2+O(|\xi|^4)\), where \(\sigma_h^2=\tfrac13\int |x|^2\rho_h(x)\,dx>0\). This controls \(|\xi|^2m(\xi)/(1-m(\xi))\) near zero; continuity controls it on compact annuli and smooth compact support gives rapid decay at infinity. Choose \(a>0\) small enough that \(m(\xi)\le(1+a^2|\xi|^2)^{-1}\). For \(Y_a(r)=e^{-r/a}/r\), the difference \(D-Y_a\) then has Fourier transform

$$
\frac{4\pi}{|\xi|^2}\left[(1+a^2|\xi|^2)^{-1}-m(\xi)\right].
$$

The transform is nonnegative, \(O(1)\) near zero and \(O(|\xi|^{-4})\) at infinity, hence integrable in three dimensions. Its inverse \(D-Y_a\) is bounded, continuous and of positive type. In the signed energy including the diagonal, the Fourier integrand is proportional to the transform times \(\big|\sum_a z_a e^{ix_a\cdot\xi}\big|^2\). Passing to unordered off-diagonal pairs therefore gives a lower bound of \(-(n+k)(D-Y_a)(0)/2\). It remains to estimate the mobile Yukawa pair energy; the source will be treated separately.

Let \(\Omega_s(r)\) be the volume of intersection of balls of diameter \(s\) with center separation \(r\). It is \(\pi(2s+r)(s-r)^2/12\) for \(r<s\), and zero for \(r\ge s\). The identity

$$
Y_a(r)=\int_r^\infty b_a(s)\Omega_s(r)\,ds,\qquad
b_a(s)=-\frac2\pi\frac{d}{ds}\left(\frac{Y_a''(s)}s\right),
\tag{2}
$$

holds for every \(r>0\). Indeed,
\(b_a(s)=(2/\pi)s^{-5}e^{-s/a}(8+8s/a+4(s/a)^2+(s/a)^3)\), so \(b_a\le C s^{-5}\) on \((0,\infty)\) and \(b_a\ge c_1s^{-5}\) on \((0,a]\). For \(0<r<s\), the overlap and its first two \(r\)-derivatives are bounded in absolute value by \(Cs^3,Cs^2,Cs\), respectively. These bounds justify differentiation under the integral on compact subsets of \(r>0\). At the moving endpoint \(s=r\), both the overlap and its first derivative vanish, so neither differentiation produces a boundary term. Writing \(F(r)\) for the integral in (2), the second derivative of the overlap is \(\pi r/2\), hence

$$
F''(r)=\frac{\pi r}{2}\int_r^\infty b_a(s)\,ds=Y_a''(r),
$$

where \(Y_a''(s)/s\to0\) as \(s\to\infty\). The same bounds give \(F(r)=O(r^{-1})\) and \(F'(r)=O(r^{-2})\) as \(r\to\infty\); \(Y_a\) and \(Y_a'\) also vanish there. Thus the affine difference is zero. At \(r=0\), \(\Omega_s(0)=\pi s^3/6\) and the integral diverges at its lower endpoint like the integral of \(s^{-2}\). The identity is used only off the pair diagonals. For positive \(r\) its \(O(r^{-1})\) singularity is locally integrable in three dimensions and Coulomb form-bounded by Hardy's inequality.

For a ball containing \(p\) protons and \(e\) electrons the signed pair count is \(((p-e)^2-p-e)/2\). The integer inequality

$$
(p-e)^2-p-e\ge \tfrac12p\,\mathbf 1_{p\ge2}-3e\,\mathbf 1_{p\ge1}
\tag{3}
$$

holds because the left side is \(e(e-1)\) at \(p=0\), and otherwise is \((p-e)(p-e-1)-2e\). If \(e\ge p/2\) the integer product is nonnegative; if \(e<p/2\) and \(p\ge2\) it is at least \(p/2\). The remaining case is \(p=1,e=0\).

For each \(s\), integrate the signed pair count over the centers \(y\) of \(B(y,s/2)\), then integrate against \(b_a(s)\,ds\). This gives exactly the unordered Yukawa pair energy: each pair contributes its overlap volume, and there are finitely many pairs, each with a finite integral off the diagonals. After dividing (3) by two, the positive term has coefficient \(1/4\) and counts **proton labels**, since

$$
p\,\mathbf 1_{p\ge2}
=\sum_j\mathbf 1_{\{|y-R_j|<s/2\}}\mathbf 1_{\{p\ge2\}}.
$$

Choose one nearest proton for each \(j\) with \(d_j\le a/4\). Centers whose balls contain both protons contribute to the summand for \(j\). On \(2d_j\le s\le4d_j\), one has \(s-d_j\ge s/2\) and \(2s+d_j\ge2s\), so \(\Omega_s(d_j)\ge\pi s^3/24\). Including the factor \(1/4\), this gives at least \((\pi c_1/96)\int_{2d_j}^{4d_j}s^{-2}\,ds=c_3/d_j\) for that label. Here \(c_1\) and \(c_3\) are universal: the lower bound for \(b_a(s)s^5\) uses only \(s/a\le1\). A mutual nearest pair may contribute to both labels: both are already counted in \(p\), and no extra pair term is added. Extending to \(d_j>a/4\) costs at most \(4c_3n/a\), which may depend on the smoothing profile through \(a\); set \(d_j^{-1}=0\) if there is no other proton.

The negative term has coefficient \(-3/2\) and counts each electron once per center whenever the ball contains any proton. If \(d\) is the distance from the electron to the nearest proton, these centers occur only for \(s\ge d\) and have volume at most \(\pi s^3/6\). Integrating the volume bound against \(b_a\) gives a loss at most \(C/d\); it is zero if there is no proton.

The proton–source term \(2w(R_j)\ge 2/|R_j|-2\|v*\rho_h\|_\infty\) combines with the latter repulsion since \(\delta_j^{-1}=\max(d_j^{-1},|R_j|^{-1})\). The net negative electronic term is bounded below by \(-C\sum_i d_*(x_i)^{-1}\), with \(d_*\) the distance to the nearest proton or the source. At fixed nuclear coordinates, split \(d_*^{-1}\le b+(d_*^{-1}-b)_+\) for a fixed \(b>0\). The \(L^{5/2}\) integral of the positive part is bounded by \(C_b(n+1)\) by summing the single-center integrals. Lieb–Thirring [1] with the kinetic fraction \(\alpha\) then controls this negative term up to \(-C_{\alpha,\rho_h}(n+k+1)\). Integrate in the nuclear coordinates to obtain (1). All electrostatic estimates apply off the pair diagonals, and the resulting inequalities extend as quadratic-form estimates. \(\square\)

The sum of all proton repulsions cannot replace the nearest-neighbor term in (1). Place \(n\) neutral proton–electron groups in a small fixed ball in disjoint real orbitals of diameter comparable to \(n^{-1/3}\), with the two species in each group having identical densities. All intergroup signed pair terms cancel in expectation, as do the source terms. The kinetic energy is \(O(n^{5/3})\), while the sum of the proton repulsions for \(D\) is bounded below by a positive multiple of \(n^2\) by taking the fixed ball sufficiently small.

## 3. Restoration with bounded nuclear multiplicity

Take smooth real radial cutoffs \(f_R,g_R\) with \(0\le f_R,g_R\le1\), \(f_R^2+g_R^2=1\), \(f_R=1\) on \(B_R\), and \(f_R=0\) outside \(B_{2R}\), all obtained by dilation of fixed profiles. Write \(J_A=\prod_{a\in A} f_R(x_a)\prod_{a\notin A}g_R(x_a)\), using \(x_a\) for any mobile coordinate. For \(U=J_A\Psi\), call the labels in \(A\) removed and the others retained. Write \(A_e,A_p\) for its electron and proton subsets, and \(K_{A,e},K_{A,p}\) for their unnormalized kinetic expectations. Set \(E^{\rm ret}_{A,e}=\frac12\sum_{i\notin A,\ i\ {\rm electronic}}\|\nabla_i(f_{4R}(x_i)U)\|_2^2\). For restoration, choose a real radial \(\phi_h\in C_c^\infty(B_h)\) with \(\|\phi_h\|_2=1\) and use \(\rho_h=|\phi_h|^2\) in Theorem 1, with \(0<h\le R\).

**Proposition 2.** Assume that for almost every configuration where \(U\ne0\), one has \(|x_i-x_l|\ge 2h\) for distinct \(i,l\in A_e\), and \(|x_i-x_l|\ge h\) for \(i\in A_e\) and any retained electron \(l\). Assume also that \(\sum_j\mathbf1_{B(R_j,2h)}(y)\le L\) for almost every \(y\) at such configurations, where \(R_j\) ranges over all proton coordinates. Then, for every \(\alpha>0\),

$$
\begin{aligned}
\langle U,(H-E)U\rangle\ge{}&
(1-\alpha-CLh)K_{A,e}+K_{A,p}
+c\left\langle U,\sum_{j\in A_p}\delta_{j,A}^{-1}U\right\rangle\\
&-CLh E^{\rm ret}_{A,e}
-C_{\alpha,\rho_h,m_p}(|A|+1)\|U\|^2
-\frac{CL}{h}\langle U,N_e(B_{4R})U\rangle ,
\end{aligned}
\tag{4}
$$

where \(N_e(B)\) counts all electrons in \(B\) and \(\delta_{j,A}\) is computed only among the removed protons and the source. There is no empty-buffer or minimum-separation hypothesis on the protons. To retain a positive coefficient on \(K_{A,e}\), choose parameters with \(\alpha+CLh<1\); inequality (4) itself does not require this choice.

*Proof.* Fix the removed coordinates \(q_A\), including the removed electron spins. For almost every \(q_A\) the unnormalized retained fiber \(U_{q_A}\) is \(H^1\) and antisymmetric in its retained electrons: permuting only retained electron labels leaves \(J_A\) invariant. Form
\[
F_{q_A}(Y_A,X_{A^c})=U_{q_A}(X_{A^c})\prod_{a\in A}\phi_h(y_a-q_a),
\]
with each restored electron in the spin fixed by \(q_A\); in the packet factors only spatial coordinates are used. The product is in the form domain before imposing full antisymmetry, by slicing, smoothness of the packets and the Coulomb form bounds. Its squared norm is \(\|U_{q_A}\|^2\).

**Antisymmetrization lemma.** For this fiber product there is a fully antisymmetric state of the same norm and \(H\)-form value. To see this, let \(P_\sigma\) permute electronic labels (position and spin together), with the image of original label \(i\) placed at \(\sigma(i)\). The subgroup \(G\subset S_N\) fixing all restored electron labels pointwise permutes only the retained labels, so \(P_\tau F_{q_A}=\operatorname{sgn}(\tau)F_{q_A}\) for \(\tau\in G\). The left cosets \(\sigma G\) correspond to the \(D_A=N!/(N-|A_e|)!\) ordered assignments of distinct labels to the restored packets. Choose one representative from each coset and sum \(\operatorname{sgn}(\sigma)P_\sigma F_{q_A}/\sqrt{D_A}\). The signed summand is independent of the representative, since the signs from \(\tau\) and its action on \(F_{q_A}\) cancel. Left multiplication of the representatives by any permutation \(\pi\) permutes the cosets and gives the resulting sum the factor \(\operatorname{sgn}(\pi)\).

For example, if one assignment puts label \(i\) in the packet centered at \(x_a\) and another leaves \(i\) among the retained labels, the first term requires \(x_i\in B(x_a,h)\) and the second requires \(x_i\notin B(x_a,h)\), up to null sets. This is where removed-to-retained separation is used. If both assignments prescribe a packet for \(i\) but prescribe different packets, removed-to-removed separation makes their balls disjoint. Each pair of distinct assignments has at least one of these two conflicts.

The two images thus have product zero almost everywhere, which kills the inner product and mixed multiplication forms. For the kinetic form, on the set where one image is nonzero the other has weak gradient zero almost everywhere, since an \(H^1\) function has weak gradient zero almost everywhere on its zero set. On the common zero set both gradients vanish. This applies to proton derivatives as well. Every diagonal term has the same norm and energy form by permutation invariance of \(H\), and the factor \(D_A^{-1/2}\) gives the claimed equalities. The zero fiber is included. This proves the lemma.

Apply the variational principle to the antisymmetrized state to bound the product's form value below by \(E\|U_{q_A}\|^2\). Integrate over \(q_A\), summing the spin values.

The retained kinetic and potential forms are unchanged and the restored kinetic cost is bounded by \(C_{\phi_h,m_p}|A|\|U\|^2\) after integration. Indeed, each added packet contributes \(\|\nabla\phi_h\|_2^2/(2m_a)\) per unit squared fiber norm. A pair of restored labels changes its kernel from \(v\) to \(v*\rho_h*\rho_h\), since the packet displacements are independent and \(\rho_h\) is even. A restored label interacting with the source changes from \(v\) to \(v*\rho_h\). With the original charge factors, the original minus restored internal and source potential is exactly \(V_{\rm short}\) on \(A\). For a cross pair only one label is restored. Its kernel decreases by \(w\), so same-sign pairs do not increase the trial energy and the only unfavorable changes are
\[
\mathcal L_1=\left\langle U,\sum_{i\in A_e,\ j\notin A_p}w(x_i-R_j)U\right\rangle,
\qquad
\mathcal L_2=\left\langle U,\sum_{\substack{i\ {\rm retained}\\i\ {\rm electronic}}}
\sum_{j\in A_p}w(x_i-R_j)U\right\rangle ,
\]
where both sums over \(j\) run over proton labels.

For each electronic coordinate fix all other variables (including its spin) and write \(u\) for its spatial slice. Choose \(\chi_j(x)=\chi((x-R_j)/h)\) with \(0\le\chi\le1\), \(\chi=1\) on \(B_1\), \(\chi\in C_c^\infty(B_2)\), and \(D_\chi=\|\nabla\chi\|_\infty\). On \(B(R_j,h)\), \(|x-R_j|^{-1}\le h|x-R_j|^{-2}\). Because \(0\le w\le\mathbf1_{B_h}v\), Hardy's inequality and the product rule yield
\[
\int w(x-R_j)|u(x)|^2\,dx
\le 4h\|\nabla(\chi_j u)\|_2^2
\le 8h\int\big(\chi_j^2|\nabla u|^2+|\nabla\chi_j|^2|u|^2\big)\,dx.
\]
For almost every nonzero slice the fixed nuclear positions satisfy the multiplicity bound for almost every test point \(y\): this follows by Fubini, since the bound depends on the nuclear positions but not on the electronic variable being sliced. Consequently the sums of the squared cutoffs and their squared gradients over any subset of proton labels are at most \(L\) and \(D_\chi^2L/h^2\). Zero slices and their gradients contribute nothing.

For \(\mathcal L_1\), sum over retained proton cutoffs and removed electrons; \(u\) vanishes outside \(B_{2R}\). The derivative cost is at most \(16Lh K_{A,e}\), with the factor two from the electronic kinetic convention. The cutoff cost is at most \(8D_\chi^2L/h\) times the unnormalized count of removed electrons in \(B_{2R}\). For \(\mathcal L_2\), each removed proton center is in \(B_{2R}\) on nonzero slices, and \(2R+2h\le4R\). Thus \(\chi_j u=\chi_j f_{4R}u\), as \(f_{4R}=1\) on \(B_{4R}\). Apply the same bound to \(f_{4R}u\) and sum over removed protons and retained electrons. The derivative cost is at most \(16Lh E^{\rm ret}_{A,e}\) (the derivative of \(f_{4R}\) is included in that form), and the cutoff cost is at most \(8D_\chi^2L/h\) times the unnormalized count of retained electrons in \(B_{4R}\). The electron label sets are disjoint, so the two count costs together are at most \((8D_\chi^2L/h)\langle U,N_e(B_{4R})U\rangle\). These constants are independent of \(R,h,L\) and the particle numbers, apart from the displayed factors.

Subtract the integrated trial energy from the original sector energy. The preceding comparison gives
\[
\langle U,(H-E)U\rangle
\ge K_{A,e}+K_{A,p}+\langle U,V_{\rm short}U\rangle
-C_{\phi_h,m_p}|A|\|U\|^2-\mathcal L_1-\mathcal L_2 .
\]
Apply (1) to the removed subsystem at fixed retained coordinates, where the electronic slice is antisymmetric in the removed electrons, and integrate. Inserting the two Hardy bounds proves (4). \(\square\)

## 4. Why bare cross attraction cannot be controlled

**Proposition 3.** An estimate of the bare loss of cross attraction by a fixed multiple of localized electronic kinetic energy plus the local particle count fails without the multiplicity restriction, even for one removed electron with disjoint electronic supports.

*Proof.* Fix an open ball where \(f_R,g_R>0\). Put one removed electron and \(n\) retained protons in packets supported in the same ball of radius \(a_n=n^{-1/2}\) inside this open ball. Put the remaining electrons sufficiently far away that their packet supports miss \(B_{4R}\) and the restored electronic packet. This is realized by a normalized sector of an electronic determinant and a product of labeled proton orbitals. Cutoff multiplication and normalization preserve the support and leave the removed kinetic energy \(O(a_n^{-2})\), since \(f_R\) is bounded away from zero on the small ball. The retained localized electronic kinetic energy vanishes. The lost attraction is at least

$$
n\left(\frac1{2a_n}-\|v*\rho_h\|_\infty\right),
$$

whereas both the electronic kinetic energy and the local count are \(O(n)\). \(\square\)

## 5. Localization and the uniform insertion criterion

The charge-two insertion problem asks whether \(S_{2,\mathrm{fix}}=D_M-B_M\) is uniformly bounded in \(M\), where \(D_M\) is the bottom without the source and with the same mobile particles. A fixed-source upper bound also bounds the gain for a mobile source of any positive mass, since the source-frame Hamiltonian adds a nonnegative recoil form [4].

Proposition 3 concerns arbitrary localization sectors; its construction does not control the retained nuclear repulsion or the sector's energy excess. With \(H_{A^c}\) the retained Hamiltonian (including the source), \(V_{\rm in}\) the interactions within \(A\) and between \(A\) and the source, and \(V_{\rm cross}\) the signed pair interactions between \(A\) and \(A^c\), the sector energy relative to \(E\) splits as

$$
\langle U,(H-E)U\rangle
=K_{A,e}+K_{A,p}+\langle V_{\rm in}\rangle_U
+\big[\langle U,(H_{A^c}-E)U\rangle+\langle V_{\rm cross}\rangle_U\big].
$$

### Local dispersal with several separated electronic holes

**Proposition 4.** Suppose the sector removes \(k=|A_e|\ge1\) electrons and no protons. Assume every removed electron is at distance at least \(h\) from every retained electron, and that same-spin removed electrons are at distance at least \(h/2\) from each other, almost everywhere on each nonzero spin component of \(U\). Opposite-spin removed electrons need not be separated. Then for \(0<\epsilon<1\),

$$
\langle U,(H-E)U\rangle
\ge (1-\epsilon)K_{A,e}
-C_{\epsilon,h,m_p}\langle U,(1+k+N_p(B_{2R+2h}))U\rangle .
\tag{4a}
$$

The constant is independent of \(k\), the total system size, and the nuclear multiplicity.

*Proof.* Set \(s=h/4\) and choose the packet \(\phi_s\) as in Proposition 2, with \(\rho_s=|\phi_s|^2\). Fix the removed coordinates and spins. Put \(d_A(z)=\min_{a\in A_e}|z-x_a|\) and use the two-way partition \(\cos\vartheta(d_A),\sin\vartheta(d_A)\) for each proton, with \(\vartheta=0\) on \([0,s]\), \(\vartheta=\pi/2\) on \([2s,\infty)\), and \(|\vartheta'|\le C/s\). Since \(d_A\) is 1-Lipschitz, the weak gradients give a summed proton IMS cost bounded by \(C/(m_ps^2)\) times the unnormalized count in \(B_{2R+2s}\), independent of \(k\). A proton is marked in a branch if it carries the cosine. In each branch and for each choice of displacements, translate the marked proton coordinates unitarily and restore each removed electron in \(\phi_s\) with its original spin. Apply the variational principle to each resulting state before averaging its energy over independent displacements of density \(\rho_s\). The antisymmetrization lemma applies with disjoint regions in position-spin space instead of position space; the multiplication and derivative forms are local in each spin component. Proton translations preserve the kinetic form of each branch. The retained electronic kinetic energy is unchanged after summing branches because the branch factors are independent of the retained electronic coordinates. The added electron kinetic cost is \(k\|\nabla\phi_s\|_2^2/2\) per unit squared norm. No derivatives in the removed coordinates enter these trial forms; those coordinates are fixed fiber parameters.

The branch weights are products of bounded Lipschitz factors in the retained proton coordinates, so they preserve the retained \(H^1\) form domain and antisymmetry. At fixed removed coordinates and spins, each restored ball is paired with one spin. Two packets of opposite spin are disjoint as subsets of position-spin space even when their spatial balls overlap, and same-spin balls are disjoint by the \(2s\) separation. The retained electrons avoid every packet ball before and after proton translation, since the translation acts only on proton coordinates. These are the support conditions for the lemma.

The changed interactions within the marked-proton and restored-electron subsystem, including its interactions with the source, give exactly \(V_{\rm short}\) in the original-minus-trial comparison. An unmarked proton is at distance at least \(s\) from every hole, so its attraction to the restored electrons is unchanged by Newton's theorem. Before translation, a marked proton is at distance at least \(h-2s=2s\) from every retained electron. The displacement has support in \(B_s\), so averaging preserves the Coulomb kernel by Newton's theorem (the final separation is at least \(h-3s=s\)). The remaining changed cross interactions are marked–unmarked proton repulsions and restored–retained electron repulsions; neither increases on averaging since \(v*\rho_s\le v\).

Use the **pointwise electrostatic part** of the proof of Theorem 1 at scale \(s\), with the positive nearest-proton term dropped. In each branch the negative term is bounded below by \(-C_s\sum_a d_{\rm loc}(x_a)^{-1}-C_s(1+k+N_p(B_{2R+2h}))\), where \(d_{\rm loc}\) is distance to the source or nearest proton in \(B_{2R+2h}\). This holds since every marked proton lies there. The bound is independent of the branch; summing its squared weights recovers the original density. Integrate over the removed coordinates and spins, then apply Lieb–Thirring to the original joint antisymmetric removed-electron slice at fixed retained coordinates. Truncation of the inverse distance as in Theorem 1 gives a linear cost in \(1+k+N_p(B_{2R+2h})\) after absorbing the singular term in \(\epsilon K_{A,e}\). The variational comparison with \(E\), together with the partition and packet costs, proves (4a). \(\square\)

This comparison allows opposite-spin holes to overlap and removes the multiplicity hypothesis even when the number of holes grows. It does not treat same-spin overlap, contact with retained electrons, or sectors that also remove protons.

### Interior estimate and the conditional implication

The bracket contains the **signed** cross interaction, not just the loss of attraction. Let \(\mathcal Q_R\) denote the sum of these brackets over all sectors and \(K_{f_R}=K_{f_R,e}+K_{f_R,p}=\sum_a\|\nabla_a(f_R(x_a)\Psi)\|_2^2/(2m_a)\). The product partition satisfies \(\sum_A J_A^2=1\) and gives the IMS error \(I_R=\sum_a\langle|\nabla f_R(x_a)|^2+|\nabla g_R(x_a)|^2\rangle_\Psi/(2m_a)\). For a normalized trial with energy excess \(\varepsilon\), summing the sector identity and applying IMS gives

$$
\varepsilon+I_R=K_{f_R}+\sum_A\langle V_{\rm in}\rangle_{J_A\Psi}+\mathcal Q_R.
\tag{5}
$$

Write \(a_i=f_R(x_i)^2\) for each mobile label and \(a_0=1\) for the source at the origin. Let \(V_C^{(a)}\) be the unordered Coulomb pair potential with charges \(a_i z_i\), excluding the diagonal as usual. Summing the sector probabilities gives weight \(a_i a_j\) to each interior pair, including the weight \(a_i\) for a source pair. Thus \(\sum_A\langle V_{\rm in}\rangle_{J_A\Psi}=\langle V_C^{(a)}\rangle_\Psi\). Equivalently, the potential part of \(\mathcal Q_R\) is \(\langle V_C-V_C^{(a)}\rangle_\Psi\): the retained and crossed weights sum to \(1-a_i a_j\). Its kinetic part before subtracting \(E\) is \(K_{g_R}=\sum_i\|\nabla_i(g_R(x_i)\Psi)\|_2^2/(2m_i)\).

The classical Coulomb bound [2, Theorem 1] applied to the removed mobile particles, followed by adding the fixed-source terms separately, controls the interior term: for each \(0<\eta<1\),

$$
(1-\eta)K_{f_R,e}+\sum_A\langle V_{\rm in}\rangle_{J_A\Psi}
\ge \frac{\langle N_p(B_R)^{4/3}\rangle_\Psi}{12R}
-C_\eta\big(1+\langle N_e(B_{2R})+N_p(B_{2R})\rangle_\Psi\big).
\tag{6}
$$

Indeed, for the removed mobile particles alone, the equal-charge Coulomb bound [2, Theorem 1] gives a repulsive term \(\tfrac14\sum_{j\in A_p}d_j^{-1}\), where \(d_j\) is distance to the nearest other removed proton, and an attractive term bounded below by \(-\tfrac72\sum_{i\in A_e}d_p(x_i)^{-1}\), where \(d_p\) is distance to the nearest removed proton. Use inverse distance zero for an empty set; for zero or one removed proton the bounds follow directly from nonnegative electron repulsion and the single-center attraction. Adding the source terms gives the intermediate pointwise inequality
\[
V_{\rm in}\ge
\frac14\sum_{j\in A_p}\delta_{j,A}^{-1}
-\frac{11}{2}\sum_{i\in A_e}d_+(x_i)^{-1},
\qquad
d_+(x)=\min\{d_p(x),|x|\}.
\]
In fact \(d_j^{-1}/4+2/|R_j|\ge\delta_{j,A}^{-1}/4\), and the two electronic attractions have coefficients \(7/2\) and \(2\), with both inverse distances bounded by \(d_+^{-1}\). At fixed nuclear coordinates split \(d_+^{-1}\le t+(d_+^{-1}-t)_+\) for fixed \(t>0\). The truncated potential has \(5/2\)-power integral at most
\[
(|A_p|+1)\int_{\mathbb R^3} (|x|^{-1}-t)_+^{5/2}\,dx<\infty.
\]
The constant term costs \(11t|A_e|/2\); Lieb–Thirring with \((1-\eta)T_e\) absorbs the truncated part with a cost \(C_\eta(|A_p|+1)\). Apply this in each sector to the antisymmetric removed-electron slice and integrate the other coordinates.

All protons in \(B_R\) belong to \(A_p\) wherever \(J_A\Psi\ne0\). Their balls of radii \(\delta_{j,A}/2\) are disjoint and contained in \(B_{3R/2}\), since \(\delta_{j,A}\le |R_j|\). For \(n_R=N_p(B_R)>0\) this gives \(\sum_j\delta_{j,A}^3\le27R^3\) over those protons and, by Jensen's inequality, \(\sum_j\delta_{j,A}^{-1}\ge n_R^{4/3}/(3R)\); the bound is trivial if \(n_R=0\). Sum over sectors using \(\sum_A J_A^2=1\), \(\sum_A K_{A,e}=K_{f_R,e}\), and the fact that removed particles lie in \(B_{2R}\). This proves (6).

**Unproved hypothesis for the conditional implication.** The interior estimate (6) does not control the signed bracket \(\mathcal Q_R\). Fix one base radius \(\ell>0\). For each system (particle number and allowed proton masses), suppose there exists a normalized point-source minimizing sequence such that every sufficiently late member \(\Psi\) satisfies the following estimate simultaneously at all dyadic scales \(R=2^j\ell\), \(j\ge0\):

$$
\mathcal Q_R\ge -\theta K_{f_R,e}-\lambda K_{f_{4R},e}
-C(1+R)^p\big(1+\langle N_e(B_{4R})+N_p(B_{4R})\rangle_\Psi\big),
\tag{7}
$$

with \(0\le\theta<\eta\), \(p\ge0\), and parameters \(C,p,\theta,\lambda\) common to all sizes, proton masses, scales and sequence members. The starting index may depend on the system, but not on the scale.

By (5), this is exactly the upper bound
\[
(1-\theta)K_{f_R,e}+K_{f_R,p}+\langle V_C^{(a)}\rangle_\Psi
\le \varepsilon+I_R+\lambda K_{f_{4R},e}
+C(1+R)^p\big(1+\langle N_e(B_{4R})+N_p(B_{4R})\rangle_\Psi\big).
\tag{7a}
\]
In particular, an upper bound on \(V_C^{(a)}\) alone with a positive coefficient on the interior kinetic energy does not suffice. One must control the interior kinetic and potential energy together with the sign and coefficients in (7a). The Auxiliary Supplementary Material gives an alternative sector comparison: replace up to two removed electrons by a fixed radial core and send the other removed particles to infinity. Choosing the core size from the local proton–electron imbalance cancels the interior monopole whenever there are at most two excess removed electrons. No separation among the original removed electrons or bound on nuclear multiplicity is needed for this comparison. Keeping the regularized interior field energy then isolates a joint estimate on the exterior energy excess, the signed regularized interaction, and the short-range cross interaction. That joint estimate is not proved.

**Conditional implication (proved).** Set \(\gamma=\min\{1,\eta-\theta,1/12\}\) and \(a=4p+3\). If (7) holds with \(0\le\lambda<\gamma 2^{-2a}\), it implies the uniform insertion bound. Let \(X_R=K_{f_R}+\langle N_p(B_R)^{4/3}\rangle_\Psi/R\). Localized Lieb–Thirring bounds electronic occupation of \(B_{4R}\) by \(C R^{6/5}X_{4R}^{3/5}\); Hölder bounds proton occupation by \((4R X_{4R})^{3/4}\). These also control \(I_R\), bounded by a constant times \(R^{-2}\) times the counts in \(B_{2R}\). From (5)–(7) with \(\varepsilon\le1\), \(Y_j=1+X_{2^j\ell}\) satisfies
\[
Y_j\le(\lambda/\gamma)Y_{j+2}
+A\left(2^{(p+6/5)j}Y_{j+2}^{3/5}
+2^{(p+3/4)j}Y_{j+2}^{3/4}\right).
\]
For \(Z_j=2^{-aj}Y_j\), the scale exponents of the two nonlinear terms are \(p+6/5-2a/5=-3p/5\) and \(p+3/4-a/4=0\), respectively. Thus \(Z_*=\sup_j Z_j\) satisfies
\((1-2^{2a}\lambda/\gamma)Z_*\le A(2^{6a/5}Z_*^{3/5}+2^{3a/2}Z_*^{3/4})\).
At fixed state and size the supremum is finite: the product rule gives \(K_{f_R}\le 2T+C R^{-2}\sum_a m_a^{-1}\), and \(N_p(B_R)\le M\). This bound is used only for finiteness, not for uniformity. Since both powers are sublinear and \(1-2^{2a}\lambda/\gamma>0\), the displayed inequality gives a common bound on \(Z_*\), depending only on the fixed profiles, \(m_p,\ell,\eta\) and the uniform parameters of (7). Apply it separately to each sufficiently late member of the chosen sequence, so \(K_{f_\ell,e}\le Z_*\) is bounded uniformly before passing to the minimizing limit.

For the endpoint, use (9) below with \(r=\ell\). The proton part of \(C_\ell\) has the favorable sign. For the electron part, let \(\rho_e\) be the electronic density of \(\Psi\). Since \(f_\ell=1\) on the support of \(w_\ell\), Hölder and localized Lieb–Thirring bound
\(\int w_\ell\rho_e\le\|w_\ell\|_{5/2}\|f_\ell^2\rho_e\|_{5/3}\le C\|w_\ell\|_{5/2} K_{f_\ell,e}^{3/5}\).
For clarity, the localized Lieb–Thirring inequality used here and in the dyadic step applies to the one-electron density matrix \(f_R\gamma_e f_R\), where \(\gamma_e\) is the reduced electronic density matrix of the normalized antisymmetric trial, of trace \(N\). Since \(0\le\gamma_e\le1\) and \(0\le f_R\le1\), the localized matrix also lies between zero and one, has density \(f_R^2\rho_e\) after summing over spin, and has kinetic trace \(K_{f_R,e}\). Thus \(\int(f_R^2\rho_e)^{5/3}\le C K_{f_R,e}\). In particular, Hölder on \(B_{4R}\), where \(f_{4R}=1\), gives the stated occupation bound with the factor \(|B_{4R}|^{2/5}\).
This proves (9) on the same minimizing sequence if (7) holds. Proposition 3 rules out discarding the retained contribution; it does not contradict (7) on near-minimizers.

The sector estimates proved here do not yield (7). Overlapping electronic supports prevent the separated-packet comparison, and neither short-range stability nor neutrality bounds the signed interaction relative to the retained energy. The following endpoint comparison does not require a sector decomposition.

### The signed endpoint criterion

Let \(G\) be the gain from adding a mobile proton of mass \(m_p\) to the fixed-source system while keeping all electrons. The deletion argument of [4] can be applied directly here, without treating the fixed source as a mobile nucleus of bounded mass. For a normalized augmented trial of energy \(h\le E_++\varepsilon\), deletion of a mobile label \(a\) gives the variational inequality \(E_{\widehat a}\le h-\langle T_a+V_a\rangle\), by tracing over that label. Here \(V_a\) is the sum of all pairs involving \(a\). For deletion of the fixed source the same inequality uses the original trial, with \(T_a=0\) and its source potential dropped. Thus each deletion gain is bounded above by \(-\langle T_a+V_a\rangle+\varepsilon\). All deletion gains are nonnegative: restore a mobile particle at infinity, or, for source deletion, translate the remaining system away from the origin. There are \(2N\) labels including the source. Every pair is counted twice in the sum, which is therefore bounded above by \(-T-2V+2N\varepsilon\), where \(T,V\) now denote trial expectations.

Deleting the probe gives \(B_M\). Deleting another mobile proton leaves the lighter or equal-mass probe in its place; relabeling the surviving protons then gives a kinetic form at least as large as in the original system. Thus the \(M+1\) mobile nuclear deletions each contribute at least \(G=B_M-E_+\). The pointwise electrostatic inequality in the proof of (6) also applies to the entire augmented cluster. Dropping its positive nearest-neighbor term and repeating the truncation and Lieb–Thirring estimate with half the electronic kinetic energy gives \(T/2+V\ge-CN\) because there are \(N\) electrons and \(N\) nuclei including the source. The constant is independent of proton masses and \(M\). Consequently \((M+1)G\le 2CN+2N\varepsilon\); letting \(\varepsilon\downarrow0\) gives \(0\le G\le4C\).

Fix a smooth normalized radial packet \(\phi_r\) supported in \(B_r\). Set \(u_r=v*|\phi_r|^2\), \(w_r=v-u_r\), and \(C_r[\Psi]=\langle\sum_i w_r(x_i)-\sum_j w_r(R_j)\rangle_\Psi\), with \(i,j\) ranging over electrons and protons, respectively. Write \(V_s\) for the signed source potential. The independent probe trial in an original \(\varepsilon\)-minimizer has energy increment \(\|\nabla\phi_r\|_2^2/(2m_p)+2u_r(0)+\langle\sum_j u_r(R_j)-\sum_i u_r(x_i)\rangle_\Psi\). This increment is at least \(-G-\varepsilon\) by the variational principle. Since \(-\langle V_s\rangle_\Psi=2\langle\sum_i u_r(x_i)-\sum_j u_r(R_j)\rangle_\Psi+2C_r[\Psi]\), deleting only the source gives
$$
0\le D_M-B_M\le C(r)+2C_r[\Psi]+3\varepsilon .
$$
Indeed, \(D_M\le h-\langle V_s\rangle_\Psi\) for the original trial, since the form after deleting only the source is precisely the precursor form. The probe inequality bounds the softened contribution to \(-\langle V_s\rangle_\Psi\) by \(2(G+\varepsilon+\|\nabla\phi_r\|_2^2/(2m_p)+2u_r(0))\), which gives the stated upper bound. The lower bound is by translation away from the source. By Newton's theorem the correction is supported in \(B_r\); there is no unsigned exterior tail to estimate.

**Open sufficient estimate.** The direct route only requires a single radius \(r>0\), common to all systems, and the existence, for each system, of a normalized minimizing sequence \((\Psi_n)\) satisfying
$$
\limsup_{n\to\infty} C_r[\Psi_n]\le C_*,
\qquad C_* \text{ independent of size and proton masses.}
\tag{9}
$$
Supplementary equation (S6) gives \(2C_r[\Psi_n]=\mathcal P_b[\Psi_n]-\mathcal T_b[\Psi_n]+\mathcal J_b[\Psi_n]+o(1)\) for each fixed system. Here \(\mathcal P_b\) is the mobile pair stress under the localized deformation, \(\mathcal T_b\) is its kinetic term, and \(\mathcal J_b\) comes from the transport Jacobian. Thus an upper bound on this combination in the minimizing limit is equivalent to (9), not to uniform insertion itself. Short-range stability does not bound that directional derivative from above. The supplement also shows that deleting two electrons together with the source can improve the direct deletion bound by at most a uniform additive constant on near-minimizers.

### Nuclear concentration on near-minimizing states

Fix the smearing scale \(h\), and tile space by half-open cubes \(Q\) of side \(h\). Write \(N_Q=N_p(Q)\) and \(S_{\rm nn}=\sum_j\delta_j^{-1}\), with \(\delta_j\) as in Theorem 1. There is a universal \(C\) such that pointwise
\[
\sum_Q N_Q^{4/3}\le M+ChS_{\rm nn}.
\]
Indeed, in a cube containing \(n\ge2\) protons, divide each edge into \(m=\lfloor(n/2)^{1/3}\rfloor\) parts. At most \(m^3\le n/2\) protons can be alone in their subcube. Every other proton has a neighbor at distance at most \(\sqrt3 h/m\), giving a contribution at least \(nm/(2\sqrt3 h)\ge c n^{4/3}/h\) from the cube. Allowing closer neighbors across cube faces only increases \(S_{\rm nn}\); singly occupied cubes contribute at most \(M\).

To control the expectation in a near-minimizer, write \(H=T_e+T_p+V_{\rm short}+V_{\rm long}\) for the full fixed-source system. The long part has pair kernel \(v*\rho_h*\rho_h\) and source kernel \(v*\rho_h\). Smearing the source once more gives the Coulomb energy of all smeared charges minus their self-energies. The total Coulomb energy of that signed density is nonnegative by Fourier positivity; the subtracted self-energies cost \((M+N+4)(v*\rho_h*\rho_h)(0)/2\). Undoing the additional source smearing changes the energy by at most \(2(M+N)\|v*\rho_h-v*\rho_h*\rho_h\|_\infty\). Thus \(V_{\rm long}\ge-C_h(M+1)\). Applying (1) with \(\alpha=1/2\) now gives

$$
\tfrac12 T_e+T_p+cS_{\rm nn}\le H+C_h(M+1),\qquad
\sum_Q\langle N_Q^{4/3}\rangle_\Psi\le C_h(M+1+\varepsilon)
\tag{8}
$$

for normalized trials of energy at most \(E+\varepsilon\) in the second inequality; here \(E\le0\) by separation. In particular, the bound uses the full Hamiltonian, not an assumed upper bound on one term of its decomposition.

The moment in (8) is extensive and does not control multiplicity-weighted electronic gradients. In the Hardy estimate of Proposition 2, keeping the local overlap \(\sum_j\mathbf1_{B(R_j,2h)}\) inside the integrals weights both the kinetic density and the electron density. A proton occupation moment alone provides no bound on their correlations. Proposition 4 avoids this weighting in its restricted class by paying the attraction with an actual release of repulsion, not by absorbing a variable multiplicity in the Hardy estimate.

## 6. Conclusion

The short-range stability estimate yields an extensive nuclear occupation bound and supports the restoration comparisons under their stated separation hypotheses. The radial proton probe controls the softened signed field, leaving only the compact correction (9) in the direct insertion comparison. The localized virial identity identifies the corresponding upper bound on the relative mobile stress, including the kinetic and Jacobian terms. We do not prove that bound on minimizing sequences. The trial-state obstructions rule out particular estimates, not uniformity of the charge-two insertion gain. A proof of (9) would give uniformity for the fixed source and hence, by nonnegative recoil, for a mobile source of any positive mass.

## Data availability

The analytic results require no numerical input data. The Supplementary Material develops the signed endpoint comparison and proves the localized virial identity. The Auxiliary Supplementary Material collects alternative comparisons, model calculations, numerical diagnostics, reproduction commands, and the complete Python source listings. The pilot scripts require no external input datasets; they generate the tabulated outputs when run.

## Conflict of interest

The author has no conflicts to disclose.

## References

1. E. H. Lieb and W. E. Thirring, “Inequalities for the moments of the eigenvalues of the Schrödinger Hamiltonian and their relation to Sobolev inequalities,” in *Studies in Mathematical Physics*, Princeton University Press, pp. 269–303 (1976).
2. C. Hainzl, M. Lewin, and J. P. Solovej, “The Thermodynamic Limit of Quantum Coulomb Systems. Part II. Applications,” *Advances in Mathematics* **221**, 488–546 (2009), [doi:10.1016/j.aim.2008.12.011](https://doi.org/10.1016/j.aim.2008.12.011).
3. E. H. Lieb and H.-T. Yau, “The Stability and Instability of Relativistic Matter,” *Communications in Mathematical Physics* **118**, 177–213 (1988), [doi:10.1007/BF01218577](https://doi.org/10.1007/BF01218577).
4. A. Villar García, “Nuclear insertion in mobile Coulomb systems: Ionization budgets and higher-charge bounds,” *Journal of Mathematical Physics*, manuscript no. JMP26-AR-03728 (under review).
