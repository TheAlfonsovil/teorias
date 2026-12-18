# Auxiliary Supplementary Material: The Charge-Two Insertion Problem

**The Charge-Two Insertion Problem: Short-range stability and particle restoration in hydrogen**
Alfonso Villar García

This auxiliary supplement accompanies the manuscript and the proof supplement. It collects alternative sector and source comparisons, confined models, and numerical diagnostics. None is needed for the proof of (S6), and none establishes (7) or (9) for the unrestricted systems. The complete scripts and reproduction commands are included below so the diagnostics can be rerun without a separate code archive.

## Restoration without separated same-spin holes: kinetic tests

With the removed-to-retained separation still imposed, one can fit same-spin packets around arbitrary distinct removed centers using radii \(\ell_a=\tau\min\{h,\delta_a^\sigma\}\), where \(\delta_a^\sigma\) is distance to the nearest other removed electron of that spin (infinity for a singleton) and \(0<\tau<1/2\). The same-spin balls are disjoint and different spins are orthogonal. The fermionic nearest-neighbor kinetic inequality (Lieb, Seiringer and Solovej, equation (62) of [Ground-state energy of the low-density Fermi gas](https://doi.org/10.1103/PhysRevA.71.053605)), applied to the removed electrons separately in each spin component and integrated over the retained coordinates, bounds \(\langle\sum_a(\delta_a^\sigma)^{-2}\rangle_U\) by \(C K_{A,e}\). The total restored kinetic cost is thus at most \(C_{\tau,\phi}(k h^{-2}\|U\|^2+K_{A,e})\). This bound supplies neither a small kinetic coefficient nor the common radial density used in Proposition 4; it does not extend (4a) to these packets.

A different construction does not require spatial separation. In a one-spin sector with at most \(n\) particles in a space \(P\) of \(m=n+k\) orthonormal modes, let \(\mathcal N_P\) count their occupations. For a set \(S\) of \(k\) distinct mode indices, write \(A_S^\dagger\) for the ordered product of the creation operators. The CAR give \(A_S A_S^\dagger=\prod_{i\in S}(1-a_i^\dagger a_i)\). On every occupation vector the sum of these projections counts the \(k\)-subsets of vacant modes. Hence it is \(B=\binom{m-\mathcal N_P}{k}\), which is at least one on the input sector. The maps \(K_S=A_S^\dagger B^{-1/2}\) satisfy \(\sum_S K_S^\dagger K_S=1\) there. They define a trace-preserving mixture with exactly \(k\) more electrons and preserve expectations of even observables acting only on \(P^\perp\): such observables commute with every \(K_S\). Normalizing just the total output trace without the factor \(B^{-1/2}\) would in general reweight the input occupations.

For kinetic energy diagonal in the active modes and decoupled from their complement, the increment is at most \(k\lambda_m/2\), where \(\lambda_m\) is the largest active Laplacian eigenvalue: each occupation vector gains precisely the energies of the \(k\) vacant modes filled by the map. For instance, a Dirichlet ball of radius \(\mathcal L\) has \(\lambda_m\le C m^{2/3}/\mathcal L^2\), by testing with \(m\) disjoint cubes of side comparable to \(\mathcal L m^{-1/3}\). This gives the scale \(\mathcal L^{-2}(n^{5/3}+k^{5/3})\) after using \(k(n+k)^{2/3}\le(n+k)^{5/3}\). It is a bound for the decoupled kinetic form, not for the full-space kinetic change with overlapping retained modes. Nor does it control Coulomb repulsion alone: creating \(k\) electrons in an otherwise empty ball of radius \(\mathcal L\) gives repulsion at least \(k(k-1)/(4\mathcal L)\), since every pair distance is at most \(2\mathcal L\). At fixed radius this exceeds the kinetic scale in \(k\). A Coulomb comparison must use cancellation with other terms and control of localization, not just vacancy of the modes.

## Localizing the regularized Coulomb field

Use the weights \(a(x)=f_R(x)^2\) from the main text, and put \(b=1-a\). Let \(\mu=\sum_i z_i\delta_{x_i}\) include the fixed source, and let \(\nu=\rho_s*\mu\), where \(\rho_s\) is a smooth radial probability density supported in \(B_s\), obtained by dilation from a fixed profile. Write \(\nu_a=\rho_s*(a\mu)\) and \(\nu_b=\rho_s*(b\mu)\). For a smooth density \(\sigma\), use \(\|\sigma\|_C^2=\mathcal D(\sigma,\sigma)=(4\pi)^{-1}\|\nabla(v*\sigma)\|_2^2\), with \(\mathcal D(\sigma,\tau)=\iint \sigma(x)v(x-y)\tau(y)\,dx\,dy\).

**Relative identity.** Let \(V_s^{(a)}\) and \(V_s^{(b)}\) denote the weighted unordered pair energies with kernel \(v*\rho_s*\rho_s\), and \(V_s\) its unweighted version. With \(c_s=(v*\rho_s*\rho_s)(0)\),
\[
V_s-V_s^{(a)}-V_s^{(b)}
=\mathcal D(\nu_a,\nu_b)-c_s\sum_i z_i^2 a(x_i)b(x_i).
\]
Indeed, \(\nu=\nu_a+\nu_b\), and the self-energy difference uses \(1-a^2-b^2=2ab\). Only labels in the transition annulus contribute to that difference; the fixed source has \(b(0)=0\). This cancels the exterior self-energies exactly. It does not control the sign of the mixed field term or the point-to-smeared short-range remainder.

**Local-field estimate.** For \(0<s\le R/4\), let \(Q_{\rm tr}=\sum_{R-s\le |x_i|\le2R+s}|z_i|\). There is a constant independent of \(R,s\) and the particle counts such that
\[
\|\nu_a\|_C
\le C\|\nabla(v*\nu)\|_{L^2(B_{2R})}
+C\,s^{1/2}R^{-1}Q_{\rm tr}.
\]
To prove this, put \(u=v*\nu\). The dual gradient formula for the Coulomb norm is \(\|\sigma\|_C=\sqrt{4\pi}\sup_{\|\nabla t\|_2=1}|\langle \sigma,t\rangle|\). Integration by parts gives \(4\pi\langle a\nu,t\rangle=\int_{B_{2R}}\nabla u\cdot\nabla(at)\). Hölder and Sobolev bound \(\|\nabla(at)\|_2\le(\|a\|_\infty+C\|\nabla a\|_3)\|\nabla t\|_2\); the coefficient is scale invariant. This controls \(a\nu\) by the field on \(B_{2R}\), rather than by the full-space field norm.

Smearing and multiplying do not commute. Their difference is the sum of \(z_i[a(x_i)-a(x)]\rho_s(x-x_i)\), which vanishes for labels outside the enlarged transition annulus. On each packet support, \(|a(x_i)-a(x)|\le C s/R\). The Coulomb norm of that single summand is bounded by \(C|z_i|(s/R)\|\rho_s\|_C\), by majorizing the absolute integrand in its Coulomb energy. Since \(\|\rho_s\|_C=s^{-1/2}\|\rho_1\|_C\), the triangle inequality proves the estimate. The transition term can be quadratic in the local count after squaring; the bound does not imply (7a).

**Obstruction for arbitrary neutral densities.** Fix \(R\) and take radial smooth nonnegative probability densities \(u_1,u_2\) supported strictly inside \(B_R\) and strictly outside \(B_{2R}\), respectively, with \(u_2\) compactly supported. Consider the neutral signed density \(\sigma_t=t(u_1-u_2)\), \(t>0\). Then \(a\sigma_t=tu_1\), and Newton's theorem gives \(\mathcal D(u_1,u_2)=\int |y|^{-1}u_2(y)\,dy\). The same theorem gives \(\mathcal D(u_2,u_2)\le\int |y|^{-1}u_2(y)\,dy\), since the potential of the radial unit density never exceeds \(1/|y|\). Consequently
\[
\|\sigma_t\|_C^2-\|a\sigma_t\|_C^2
\le -t^2\int |y|^{-1}u_2(y)\,dy .
\]
There is no charge in the transition annulus and the total variation is \(2t\). Positivity of the total field energy and neutrality therefore do not give a lower bound on this difference with an error linear in the charge count. This is a field example, not a Coulombic minimizing sequence or a counterexample to (7). A relative localization argument must use some additional information about the signed field in low-energy states.

## Radial replacement and the relative energy balance

Use the sectors of (5) of the main text, with \(R\ge\ell>2h\), \(U_A=J_A\Psi\), and \(E=B_M\). Write \(p=|A_p|\), \(e=|A_e|\), and choose
$$k_A=\min\{2,\max\{0,e-p\}\}.$$
Let \(E_A^{\rm out}(q)\) be the bottom for the retained labels with a source of charge \(q\), on the exterior of \(B_R\) with Dirichlet boundary and antisymmetry within the retained electrons. Write \(H_A^{\rm out}(q)\) for this Hamiltonian. Fix a normalized smooth radial orbital supported strictly inside \(B_{\ell/2}\); use it with one spin for \(k_A=1\) and with both spins for \(k_A=2\). Let \(\sigma_{k_A}\) be the negative charge density of this core and \(e_{k_A}\) its internal energy including the original source (both zero for \(k_A=0\)). The comparison is valid for any \(0\le k\le\min(2,e)\); this choice minimizes the absolute residual interior charge among the admissible core sizes.

For each sector, \(E\le E_A^{\rm out}(2-k_A)+e_{k_A}\). Indeed, start with a compactly supported trial for the exterior bottom and take its product with the core. Put the remaining removed particles in packets whose widths and mutual separations tend to infinity, with widths negligible relative to separations and all supports receding from the core and exterior trial. Their total kinetic and interaction costs tend to zero for each fixed system. Antisymmetrize across the three disjoint spatial regions (using individual disjoint supports for packets at infinity). Distinct assignments of labels have disjoint supports, so normalized antisymmetrization preserves the energy and norm. The retained particles see the core potential \(-k_A/|x|\) exactly by Newton's theorem and the tensor product in this trial. Taking the infimum over compact exterior trials proves the comparison. No restriction on the positions of the original removed electrons or on nuclear multiplicity is used. The retained slices of \(U_A\) obey the exterior Dirichlet condition because the exterior cutoff vanishes in \(B_R\).

The smoothed residual field charge is exactly
$$Q_A=\int \tau_A=p-e+k_A=\begin{cases}p-e,&p\ge e,\\0,&0<e-p\le2,\\2-(e-p),&e-p>2.\end{cases}$$
Thus the monopole of \(\tau_A\) vanishes in every sector with one or two excess removed electrons, as well as sectors with equal removed counts. In sectors with excess protons it remains positive; with more than two excess electrons it remains negative. This is a choice of reference, not a new neutralization theorem: the effective source charge \(2-k_A\) plus \(Q_A\) is always \(2+p-e\), so the physical long-range charge has not changed.

Here is an energy balance that retains the interior field rather than estimating the cross attraction alone. For a set of labels \(S\), let \(\mu_S=\sum_{i\in S}z_i\delta_{x_i}\). Use \(v_h=v*\rho_h*\rho_h\), with the density of Theorem 1, and write \(\nu_A=\rho_h*\mu_A\), \(\nu_b=\rho_h*\mu_{A^c}\) and \(\tau_A=\nu_A-\sigma_{k_A}\). The exact cross term relative to the radial reference is
$$V_{\rm cross}+k_A\sum_{i\in A^c}z_i v(x_i)=\mathcal D(\tau_A,\nu_b)+V_{\rm cross}^{\rm short},\qquad V_{\rm cross}^{\rm short}=\sum_{i\in A,\,j\in A^c}z_i z_j(v-v_h)(x_i-x_j).$$
In this identity \(\mathcal D(\sigma_{k_A},\nu_b)=-k_A\sum_{i\in A^c}z_i/|x_i|\) for \(R>\ell/2+h\), by Newton's theorem on the retained packet supports.

The regularized mobile interior pair energy is \(\tfrac12\|\nu_A\|_C^2-\tfrac12v_h(0)|A|\). Its field term differs from \(\tfrac12\|\tau_A\|_C^2\) by at most \(C(1+|A|)\): the difference is a fixed core self-energy and a pairing of \(\nu_A\) with the bounded potential \(v*\sigma_{k_A}\). The long-range interior source term \(2\sum_{i\in A}z_i(v*\rho_h)(x_i)\) is also bounded in absolute value by \(C|A|\). Apply Theorem 1 to the remaining short-range interior form with \(\alpha=1/2\). This gives the following sector bound, where \(K_{A,e},K_{A,p}\) are the removed kinetic forms on \(U_A\) and \(S_A=\sum_{j\in A_p}\delta_{j,A}^{-1}\):
$$
\begin{aligned}
\langle U_A,(H-E)U_A\rangle
&\ge \tfrac12 K_{A,e}+K_{A,p}+c\langle S_A\rangle_{U_A}\\
&\quad +\mathcal B_A[U_A]-C(1+|A|)\|U_A\|^2,\\
\mathcal B_A[U_A]
&=\langle H_A^{\rm out}(2-k_A)-E_A^{\rm out}(2-k_A)\rangle_{U_A}\\
&\quad+\left\langle\tfrac12\|\tau_A\|_C^2
+\mathcal D(\tau_A,\nu_b)+V_{\rm cross}^{\rm short}\right\rangle_{U_A}.
\end{aligned}
$$
All sector expectations are unnormalized. The comparison and field split retain their validity for charged sectors; \(\tau_A\) need not be neutral. The short cross term is supported on pairs at separation at most \(2h\), with both positions in \(B_{2R+2h}\setminus B_{R-2h}\). Simply dropping the exterior field after completing the square would subtract \(\tfrac12\|\nu_b\|_C^2\) from the already referenced exterior Hamiltonian. The resulting bound is not relative to its bottom.

There is a quantitative benefit to the sectorwise neutral choice. If \(\tau_A\) is supported in \(B_L\), Newton's theorem for the unit surface measure \(\omega_L\) on \(\partial B_L\) gives
$$\|\tau_A\|_C^2\ge Q_A^2/L.$$
Indeed, \(\tau_A-Q_A\omega_L\) has zero total charge and is Coulomb-orthogonal to \(\omega_L\), whose potential is the constant \(1/L\) throughout \(B_L\). If \(p_A=\int x\,d\tau_A(x)\), the centered shell has zero dipole, and a cutoff linear test function \(\phi(x)=(u\cdot x)\chi(|x|/L)\), equal to \(u\cdot x\) on \(B_L\), gives by Coulomb duality \(\|\tau_A-Q_A\omega_L\|_C^2\ge c|p_A|^2/L^3\). Consequently
$$\|\tau_A\|_C^2\ge Q_A^2/L+c|p_A|^2/L^3$$
with a universal \(c>0\). For these sectors one may take \(L=2R+h\). Hence the interior self-field term \(\|\tau_A\|_C^2/2\) in \(\mathcal B_A\) pays for both the interior monopole and dipole moments. This does not control the cross term: completing the square still introduces the unreferenced exterior self-field \(-\|\nu_b\|_C^2/2\), and the gapless, correlated exterior may respond to the remaining neutral multipoles. The estimate isolates the charged-sector contribution but does not close it.

For clarity, a bound \(\sum_A\mathcal B_A[U_A]\ge -C(1+R)^p(1+\langle N_e(B_{4R})+N_p(B_{4R})\rangle_\Psi)\) on a common minimizing sequence would **directly** imply the uniform insertion bound, without proving (7) as written. Take \(\ell>2h\). Sum the sector estimate, use IMS and \(\sum_A |A|\|U_A\|^2\le\langle N_e(B_{2R})+N_p(B_{2R})\rangle_\Psi\). The packing bound used for (6) gives \(\sum_A\langle S_A\rangle_{U_A}\ge \langle N_p(B_R)^{4/3}\rangle_\Psi/(3R)\). The result is the dyadic recursion used after (7) with no linear \(Y_{j+2}\) term, and with positive coefficients on \(K_{f_R}\) and the proton moment. Thus it gives the same endpoint control. What remains is the displayed lower bound on the joint residual, not an estimate on a bare, unsigned cross attraction.

For smooth occupation weights \(p_j,e_i\in[0,1]\) in a ball one may also apply (3) to independent Bernoulli selections with those probabilities and then average. The mean pair count is exactly the weighted pair count, and its lower bound is \(\tfrac14\mathbb E[P_{\rm sel}\mathbf1_{P_{\rm sel}\ge2}]-\tfrac32(\sum_i e_i)\mathbb P(P_{\rm sel}\ge1)\), where \(P_{\rm sel}\) is the selected proton count. This preserves a positive contribution as well as a linear error. It is an electrostatic counting identity, not a bound on the relative exterior form after removing its short-range terms.

## A separated dipole model for the exterior term

The \(r^{-3}\) shell sum cannot in general be estimated absolutely by a uniform constant at bounded center density. A quadratic cost can avoid this problem in a separated dipole model, including the mutual dipole interactions. Let the centers \(R_j\), \(j\ge1\), have mutual distances at least \(d>0\), and \(|R_j|\ge R_{\min}\ge d\). Give each a dipole \(p_j\in\mathbb R^3\), and let \(p_0\) be a defect dipole at \(R_0=0\). Write
\[
V_{ij}=\frac{p_i\cdot p_j-3(p_i\cdot\widehat r_{ij})(p_j\cdot\widehat r_{ij})}{|r_{ij}|^3},
\qquad r_{ij}=R_i-R_j.
\]
In fact, for lattice centers, choose each unit \(p_j\) opposite to \(p_0-3(p_0\cdot\widehat r_{0j})\widehat r_{0j}\), with \(p_0\ne0\). This vector has norm at least \(|p_0|\), so \(V_{0j}\le-|p_0|/|R_j|^3\). Each sufficiently large dyadic shell of the lattice then makes a negative contribution bounded away from zero. This concerns the cross term alone, with no polarization cost.

There is a universal \(C_*\) such that \(\sum_{1\le i<j}V_{ij}\ge-C_*d^{-3}\sum_j|p_j|^2\). To prove this, choose a fixed smooth radial probability density rescaled to \(B_{d/3}\) and replace each dipole by the signed density \(-p_j\cdot\nabla\rho(x-R_j)\). Outside its ball its potential is exactly the point-dipole potential by Newton's theorem and differentiation. This potential and its gradient are harmonic throughout every other ball. Integration by parts and the radial mean-value property therefore give the exact point-dipole interaction between distinct balls. Fourier positivity bounds the total Coulomb energy below by zero. Subtracting the self-energies gives the claimed lower bound, since each self-energy is \(C_*d^{-3}|p_j|^2\) by scaling and rotational symmetry.

Consequently, in the model with local cost at least \(\kappa\sum_j|p_j|^2\) and \(\kappa_{\rm eff}=\kappa-C_*d^{-3}>0\), completing squares gives
\[
\kappa\sum_j|p_j|^2+\sum_{1\le i<j}V_{ij}+\sum_jV_{0j}
\ge -\frac{|p_0|^2}{\kappa_{\rm eff}}\sum_j|R_j|^{-6}
\ge -\frac{C|p_0|^2}{\kappa_{\rm eff}d^3R_{\min}^3}.
\]
The last bound follows by packing disjoint radius-\(d/2\) balls in dyadic shells: a shell at radius \(2^sR_{\min}\) contains at most \(C(2^sR_{\min}/d)^3\) centers. The argument also works if coercivity is given directly for the collective energy including mutual interactions. This is a sufficient mechanism in the model, not a result about polarization of the Coulomb aggregate. Applying it to (7) would require a decomposition into suitable neutral groups, control of any pre-existing dipoles, and a uniform relative polarization cost on the relevant states; none is established here.

Even a single unconfined hydrogen atom does not supply a quadratic cost for the **untruncated expected dipole**. Take a normalized radial cutoff of its electronic ground state in \(B_{L/3}\), with energy \(E_0+o(L^{-1})\) by exponential decay, and a normalized real radial packet of fixed radius translated to \(Le_1\), with energy bounded independently of \(L\). Their disjoint supports give zero mixed energy and dipole forms. The normalized superposition with squared weights \(1-L^{-1}\) and \(L^{-1}\) has energy excess \(O(L^{-1})\) but expected electronic position \(e_1\). Thus a spectral gap alone cannot control the unbounded dipole observable. For a bounded, centered directional observable \(D\), a simple ground state with gap \(g>0\) does give \(\langle H\rangle-E_0\ge g|\langle D\rangle|^2/(9\|D\|^2)\): decompose a normalized state into the ground state and an orthogonal remainder of norm \(t\), use \(|\langle D\rangle|\le3\|D\|t\), and apply the gap bound \(gt^2\). Using this for truncated group dipoles would still require control of spatial tails and collective correlations. If the defect carries net charge, the monopole–dipole field instead scales as \(r^{-2}\); its square remains summable for separated centers, but this does not identify the effective charge or control monopole–monopole terms.

The neutral-block section below treats the exact Coulomb interaction in confined neutral-block sectors. It separates the permanent field from the connected response and gives a coupled-block example showing why isolated-block gaps do not control the interacting excess energy. These arguments do not supply a block decomposition of the mobile system or bound its transition collar.

## Far-field response of localized neutral blocks

**Multipole estimate.** Let \(\nu,\sigma\) be finite signed measures of mass zero, supported in balls of radii \(a,b\) about \(0,c\), respectively, with \(r=|c|\ge2(a+b)>0\). Write \(p_\nu,p_\sigma\) for their dipoles and \(m_k\) for their \(k\)-th absolute moments about the respective centers. Then, with \(H(\hat c)=I-3\hat c\otimes\hat c\),
\[
\mathcal D(\nu,\sigma)=r^{-3}p_\nu\cdot H(\hat c)p_\sigma+\mathcal R,
\qquad
|\mathcal R|\le Cr^{-4}\big[m_2(\nu)m_1(\sigma)+m_1(\nu)m_2(\sigma)\big].
\]
Indeed, set \(z=-c\), \(x=\xi\), \(y=c+\zeta\). Neutrality permits replacing \(v(z+\xi-\zeta)\) by \(v(z+\xi-\zeta)-v(z+\xi)-v(z-\zeta)+v(z)\). This difference equals \(-\int_0^1\int_0^1 \xi^{\mathsf T}\nabla^2v(z+s\xi-t\zeta)\zeta\,ds\,dt\). Replacing the Hessian by its value at \(z\) gives the dipole term and costs at most \(Cr^{-4}|\xi||\zeta|(|\xi|+|\zeta|)\), since \(|z+s\xi-t\zeta|\ge r/2\). Integration against total variation proves the claim. For centers separated by \(d\) and beyond \(R_*\ge\max\{d,2(a+b)\}\), dyadic packing gives \(\sum_j |c_j|^{-4}\le C/(d^3 R_*)\). With uniformly bounded cell moments the remainder is therefore summable, unlike the dipole term discussed in the main text. In particular, zero defect dipole **in each configuration** eliminates that term. A radial marginal density or a zero mean dipole for a correlated quantum state does not do so: the interaction uses joint positions, not the product of the marginals.

**An operator estimate without a multipole remainder.** Consider a fixed spatial sector with a defect supported in \(B_a(0)\) and neutral exterior blocks supported in \(B_b(c_j)\) with fixed particle counts and \(d\)-separated centers. Assume the block form acts in a tensor factor for its confined particles, with the appropriate electronic antisymmetry within that factor. Other factors, including the defect, need not be in product states. Let \(\nu\) be the signed defect charge in each configuration with total variation uniformly bounded by \(q_*\), and let \(\sum_{i\in j}|z_i|\le Z_*\) in each block. The defect may carry net charge. Its exact interaction with block \(j\) is the bounded multiplication operator
\[
W_j=\sum_{i\in j}z_i[V_\nu(x_i)-V_\nu(c_j)],\qquad V_\nu=v*\nu .
\]
Neutrality justifies subtracting the constant. Uniformly in the defect variables, \(\|W_j\|\le w_j=C Z_* b q_*|c_j|^{-2}\) for \(|c_j|\ge2(a+b)\), by the derivative bound for \(v\). If the defect is neutral in each configuration, subtract \(\nabla v(z)\) from \(\nabla v(z-x)\) in the field integral and use \(|x|\le a\); one may then take \(w_j=C Z_* b q_*a|c_j|^{-3}\). In either case \(\sum_j w_j^2\) is bounded independently of the number of blocks by packing.

Let \(P_j\) project onto a normalized confined block ground state, and suppose its mean signed charge density is radial about \(c_j\). This holds, for example, for a simple ground state of a rotation-invariant block Hamiltonian. Its radial mean density is neutral and supported in \(B_b(c_j)\), so its potential vanishes outside that ball by Newton's theorem. Integrating only the block coordinates at fixed defect configuration thus gives \(P_jW_jP_j=0\) as an operator on the block and defect factors. This compression is not a factorization of the original state's charge density. It is exact for the full Coulomb interaction, even when the defect is charged. For a nonradial reference, the compression need not vanish; the same argument below bounds only \(W_j-P_jW_jP_j\), with operator norm bound \(2w_j\).

For any normalized state \(\Psi\) in the sector, let \(t_j=\|(1-P_j)\Psi\|\). Splitting into the projected and complementary components gives \(|\langle W_j\rangle_\Psi|\le w_j(2t_j+t_j^2)\le 3w_j t_j\). In particular,
\[
|\langle W_{\rm far}\rangle_\Psi|
\le 3\Big(\sum_j w_j^2\Big)^{1/2}\Big(\sum_j t_j^2\Big)^{1/2},
\qquad W_{\rm far}=\sum_j W_j .
\]
If \(H_j-e_j\ge\Delta(1-P_j)\) uniformly, the same estimate and Young's inequality give the form bound, for any \(\eta>0\),
\[
\pm W_{\rm far}\ \le\ \eta\sum_j(H_j-e_j)+\frac{9}{4\eta\Delta}\sum_j w_j^2.
\]
No small-field condition is needed. For a neutral defect there is also a weaker shellwise sufficient condition: with \(r_k=2^k R_*\), let \(U_k=\sum_{r_k\le |c_j|<2r_k}t_j^2\). Cauchy–Schwarz on each shell bounds its contribution by \(C d^{-3/2}r_k^{-3/2}\sqrt{U_k}\), with the fixed block and defect parameters absorbed in \(C\). Hence \(U_k\le A r_k^{3-\delta}\) for any fixed \(\delta>0\) suffices, without requiring a uniformly bounded sum of excitations. For a charged defect the same calculation gives \(C d^{-3/2}r_k^{-1/2}\sqrt{U_k}\), requiring \(U_k\le A r_k^{1-\delta}\) for this argument. These bounds apply to exact interactions in the stated neutral-block sector, not to charged exterior sectors, where the omitted constant equals the block charge times \(V_\nu(c_j)\).

**Why an isolated-block gap does not close the relative estimate.** Let \(A=|1\rangle\langle1|\) on a two-level space and let \(X\) exchange \(|0\rangle\) and \(|1\rangle\). For a pair of blocks take \(H_{\rm pair}=\Delta(A\otimes I+I\otimes A)-J X\otimes X\), with \(\Delta>0\) and \(J>0\). The local Hamiltonians have gap \(\Delta\) and the isolated ground state has zero expectation of \(X\). The lowest eigenvalue in the even sector is \(\Delta-\sqrt{\Delta^2+J^2}\), strictly below the odd-sector bottom \(\Delta-J\). The even ground state has a nonzero \(|11\rangle\) component, so its expected sum of isolated excitation energies is strictly positive. Taking a tensor product of \(n\) such pairs leaves the global energy excess zero while the sum of isolated excitation energies grows linearly in \(n\). Thus a bound of that sum by a uniform constant plus a multiple of the global energy excess does not follow even from uniform local gaps and arbitrarily weak fixed pair couplings. This is a model counterexample to that inference, not a Coulomb counterexample to (7).

To use the estimate in the mobile system one needs a localization and restoration comparison that controls the exterior response **relative to the interacting precursor**, rather than to a product of isolated block grounds. For instance, a uniform bound on its centered excitation cost by \(A(\langle H_{\rm ref}\rangle-E_{\rm ref})+B\) would absorb the far term with \(\eta A<1\), provided the corresponding permanent interaction is also controlled. Freezing the exterior can change the ground state and introduce a permanent field; redefining the block reference alone does not establish either bound. The existence of suitable neutral blocks, the treatment of charged exterior sectors, and the near-field and restoration costs in (7a) are not supplied by the operator estimate.

### Connected response of the interacting exterior

The comparison above suggests using the exterior *interacting* spectral bottom, not counting excitations relative to isolated atoms. The following test separates a permanent field from the part produced by the perturbation. It applies to a fixed interior charge distribution, not directly to the joint residual for arbitrary sectors.

Let \(H_t=H_0+tW\) with the exterior kinetic energy \(-\sum_i\Delta_i/(2m_i)\), multiplication interactions, and a real bounded smooth multiplication perturbation \(W\) with bounded gradients, symmetric under exchange of identical particles. Suppose first that the lowest eigenvalue \(E(t)\) is simple and isolated along the path and let \(\Omega_t\) be its normalized eigenvector. Write \(W_t^\circ=W-\langle W\rangle_{\Omega_t}\) and let \(\mu_t\) be the spectral measure of \(W_t^\circ\Omega_t\) for \(H_t-E(t)\). The weak eigenvalue equation tested against \(W^2\Omega_t\) and the kinetic product rule give the sum rule
$$
\int_0^\infty s\,d\mu_t(s)
=\langle W\Omega_t,(H_t-E(t))W\Omega_t\rangle_{\rm form}
=\tfrac12\sum_i m_i^{-1}\langle|\nabla_i W|^2\rangle_{\Omega_t}.
$$
The test is valid also for exterior Dirichlet boundaries: bounded multiplication with bounded gradient preserves the form domain and its zero trace. The potentials cancel rather than being estimated. Subtracting a constant from \(W\) leaves the rule unchanged. Differentiation of the eigenvalue equation gives
$$
E(1)-E(0)=\langle W\rangle_{\Omega_0}-\int_0^1(1-t)\chi_t(W)\,dt,
\qquad \chi_t(W)=2\int_0^\infty s^{-1}\,d\mu_t(s).
$$
At any fixed cutoff \(\omega>0\), the part of \(\chi_t\) at \(s\ge\omega\) is bounded by \(\omega^{-2}\sum_i m_i^{-1}\langle|\nabla_i W|^2\rangle_{\Omega_t}\). This bound needs no uniform spectral gap. Only the inverse moment at \(s<\omega\) needs a separate response estimate. For instance, a uniform bound \(\mu_t((0,s])\le A s^{1+\delta}\) for \(0<s\le\omega\), with \(\delta>0\), would bound that part by \(2A(1+1/\delta)\omega^\delta\), by integration by parts. Alternatively a gap \(g\) throughout the path gives the lower bound \(E(1)-E(0)\ge \langle W\rangle_{\Omega_0}-\sup_t\sum_i m_i^{-1}\langle|\nabla_i W|^2\rangle_{\Omega_t}/(2g^2)\). These conclusions require the path hypotheses; a response bound only at \(t=0\) does not bound the energy change at \(t=1\).

There is a useful relative version for a separated neutral-block exterior. Let the fixed defect charge \(\tau\) be supported in \(B_L\), and let each block have zero total charge, radius \(b_0\le d/16\), and center \(c_j\) with pairwise separation at least \(d\) and \(|c_j|\ge L+d/2\). Assume at most \(Z_*\) unit charges per block, all with masses at least \(m_*\), and take
$$W=\sum_j\sum_{i\in j}z_i\big[(v*\tau)(x_i)-(v*\tau)(c_j)\big].$$
Each component of \(\nabla(v*\tau)\) is harmonic off \(B_L\), so \(F=|\nabla(v*\tau)|^2\) is subharmonic there. The mean-value inequality on balls of radius \(d/8\), followed by disjointness of \(B(c_j,d/4)\), gives
$$\sum_j\sup_{x\in B_{b_0}(c_j)}|\nabla(v*\tau)(x)|^2\le C d^{-3}\int_{\mathbb R^3\setminus B_{L+d/4}}|\nabla(v*\tau)|^2\,dx\le C d^{-3}\|\tau\|_C^2.$$
Consequently the sum rule gives, uniformly in the number of blocks and in \(t\),
$$\chi_t^{\ge\omega}(W)\le \frac{C Z_*}{m_*d^3\omega^2}\|\tau\|_C^2.$$
Combining with the exact energy interpolation shows
$$\frac12\|\tau\|_C^2+E(1)-E(0)\ge \langle W\rangle_{\Omega_0}+\frac12\left(1-\frac{C Z_*}{m_*d^3\omega^2}\right)\|\tau\|_C^2-\int_0^1(1-t)\chi_t^{<\omega}(W)\,dt.$$
Thus, after choosing a fixed sufficiently large cutoff, **the high-energy response is absorbed by the interior Coulomb self-energy without any uniform gap**. This is stronger than merely proving that the high-energy response is summable in space. It still leaves the permanent field \(\langle W\rangle_{\Omega_0}\) and the inverse spectral moment below \(\omega\). The estimate also assumes a separated decomposition into neutral blocks; it does not apply to the mobile exterior across the transition collar or to charged blocks.

For example, in the confined block setting let \(W\) be the exact interaction with a fixed charge distribution of total variation \(Q_*\) supported in \(B_b\). Assume at most \(Z_*\) unit charges in each block, masses at least \(m_*>0\), block radius \(h_*\), and \(d\)-separated centers at radii at least \(R_*\ge\max(4b,2h_*,d)\). For neutral defect charge the mean-value theorem gives a field of size \(CQ_* b/r^3\); for general charge the bound is \(CQ_*/r^2\). Each particle derivative acts only on its own scalar potential. The number of centers in a dyadic shell of inner radius \(r\) is at most \(C(r/d)^3\) by packing balls of radius \(d/2\). The sum-rule bound is therefore \(CZ_* Q_*^2/(m_*d^3)\) times \(b^2/R_*^3\) in the neutral case and \(1/R_*\) in the general case, uniformly in the number of blocks. This controls the high-energy response even with interblock interactions and without a product ground state. It does not control the permanent field. In charged block sectors the monopole term has spatially constant coefficients within fixed charge sectors and hence is invisible to the gradient bound there; summing its effect across different sectors is not justified by the sum rule. Likewise the short-range cross term in the transition collar is not controlled by this far-field argument.

Even a small first spectral moment **uniformly along the interpolation** does not imply a small energy change. For \(H_0=\operatorname{diag}(0,\delta)\), \(W=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\), the gap of \(H_t\) is \(\sqrt{\delta^2+4t^2}\) and the squared transition matrix element of \(W\) is \(\delta^2/(\delta^2+4t^2)\). Their product, the first spectral moment, is at most \(\delta\) for all \(t\), yet \(E(1)-E(0)=(\delta-\sqrt{\delta^2+4})/2\to-1\). Also, replacing \(W\) by \(W+cI\) leaves all centered moments unchanged while shifting the energy increment by \(c\). These are limitations of the spectral argument, not Coulomb counterexamples.

## Point-to-soft interpolation without a gradient sum rule

For \(H_t=H_0+2tW_r\) let \(E(t)=\inf\sigma(H_t)\), with \(H_0\) the point-source Hamiltonian. This is concave by the variational principle, which already gives \(E(1)-E(0)\le2 C_r[\Psi]+\varepsilon\) on a point-source \(\varepsilon\)-minimizer. If there is a simple isolated ground state \(\Omega_t\) throughout the path, the Coulomb perturbation is infinitesimally operator-bounded relative to the kinetic energy at fixed composition by Hardy's inequality. The eigenvalue differentiation formula gives \(E'(t)=2C_r[\Omega_t]\) and \(E''(t)=-8\int s^{-1}d\mu_t(s)\), with \(\mu_t\) the spectral measure of \((W_r-C_r[\Omega_t])\Omega_t\) for \(H_t-E(t)\). Consequently the endpoint difference \(C_r[\Omega_0]-C_r[\Omega_1]\) equals \(4\int_0^1\int s^{-1}d\mu_t(s)\,dt\) under these branch hypotheses. This is not a general substitute for the variational inequality.

The gradient \(\nabla w_r\) behaves as \(|x|^{-2}\) at zero; its squared expectation is not guaranteed finite, so the first-moment sum rule for smooth probes cannot simply be taken to the point limit. There is instead a high-energy estimate using only the **zeroth** spectral moment:
$$
\int_{[\omega,\infty)}s^{-1}d\mu_t(s)
\le \omega^{-1}\operatorname{Var}_{\Omega_t}(W_r)
\le \omega^{-1}\left\langle n_r\sum_a w_r(x_a)^2\right\rangle_{\Omega_t},
\qquad n_r=\sum_a\mathbf1_{B_r}(x_a).
$$
The last inequality is configurationwise Cauchy–Schwarz, so it holds without any factorization. This bound is finite without extra smearing at fixed composition: bound \(n_r\) by the total count, use \(w_r\le v\), and apply Hardy to the wavefunction cut off in each coordinate around \(B_r\). It provides no uniform size bound without an estimate on the displayed local product, and gives no bound on the inverse moment below \(\omega\). In particular, a gap-free proof of the insertion bound cannot be obtained by invoking this spectral representation alone.

## Reproduce the results

Save each code listing in the appendix below as a `.py` file with the displayed filename, keeping all files in one directory. With Python 3.14.0, install the two dependencies using `python -m pip install numpy==2.4.1 scipy==1.17.1`, then run `python reproduce.py` in that directory. To save the generated CSV files, run `python reproduce.py --output-dir outputs`; to run one pilot, pass its script name without `.py`, for example `python reproduce.py pilot_short_range_fci`. The pilots generate their outputs and require no input CSV files. Running all pilots can take several minutes.

| Diagnostic | Output rows |
|---|---:|
| Local deletion and signed energy balance | 18 |
| Initial mixed-count and exterior-field scan | 20 |
| Refined field bracket and shell split | 8 |
| Proton dispersal by label | 200 |
| Position-selected proton dispersal and IMS cost | 1,820 |
| Retained spin-resolved FCI excess | 504 |
| Clamped neutral-defect scan | 24 |
| Mobile-packet neutral-defect scan | 27 |
| Mobile-packet seed check | 15 |

The driver's output is one line per pilot, for example `pilot_short_range_fci: 18 output rows generated`. A full run generates 2,636 data rows across the nine pilots. The tables and sample numerical values reported above are illustrative outputs; none is input to an analytical result.

## Numerical diagnostics of restoration

The diagnostics below distinguish the bare cross-attraction loss, the electronic relaxation available at fixed nuclear field, and the net energy recovered by a specified nuclear move. Compact configurations can release energy even after paying the nuclear IMS cost, but that cost reverses the sign of some small gross gains. These finite-basis and packet calculations neither control overlapping sectors nor certify (7). The exploratory Hartree–Fock scans likewise do not bound the exact neutral defect.

### Fixed-nucleus single-electron deletion

We used full configuration interaction **within two finite Gaussian bases** for the electronic Hamiltonian with a fixed \(+2\) source, \(M=0,1,2\) fixed protons and \(M+2\) electrons. The protons lie at \(d\) for \(M=1\) and at \(\pm d\) for \(M=2\), on one axis, with \(d=0.4,1,2,4\) bohr. The basis consists of two \(s\) primitives per center; the augmented basis adds a tight and a diffuse \(s\) primitive at the source. Nuclear repulsions are omitted from the tabulated energy since they are common to each comparison and cancel in \(G\). This is a weighted **single-electron deletion** diagnostic, not the multi-particle IMS restoration of Proposition 2.

For each electron \(i\), use \(f(x_i)=e^{-|x_i|^2/2}\), put \(s_i=f(x_i)^2\), and sum over deleted labels. Compute \(K=\frac12\sum_i\|\nabla_i(f_i\Psi)\|^2\), \(I=\frac12\sum_i\langle|\nabla f_i|^2\rangle\) and \(G=\sum_i\langle f_i\Psi,(H_{\widehat i}-E_{\rm FCI})f_i\Psi\rangle\). Here \(H_{\widehat i}\) acts on the retained electrons and \(G\) uses the marginal of the original state, not a reoptimized retained state. The signed \(W\) sums the \(s_i\)-weighted incident Coulomb interaction, including nuclear attraction and electron repulsion. The bare loss \(\mathcal L\) sums the weighted nuclear attractions weakened by a Gaussian restoration density of width \(h=0.5\) bohr, i.e. with the loss kernel \(\operatorname{erfc}(r/h)/r\). The Gaussian probe and packet are for the diagnostic only; unlike the cutoffs and packets in the proofs, they are not compactly supported.

| \(M\) | \(d\) (bohr) | \(\mathcal L\) | \(W\) | \(G\) | \(G+W\) | Score |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | — | 1.495 | −3.406 | 0.928 | −2.478 | 0.574 |
| 1 | 0.4 | 3.119 | −6.944 | 2.558 | −4.385 | 0.667 |
| 2 | 0.4 | 4.700 | −10.312 | 4.212 | −6.100 | 0.683 |
| 2 | 1.0 | 1.877 | −5.068 | 1.802 | −3.265 | 0.484 |
| 2 | 4.0 | 1.502 | −3.418 | 0.927 | −2.490 | 0.575 |

*Selected augmented-basis cases. Energy columns and score are in Hartree. The score is \([-(G+W)-K/2]_+/(1+\sum_i\langle s_i\rangle+\sum_j s(R_j))\).*

The close geometries increased the bare loss; in every sampled case the retained excess partly offsets the negative signed interaction. At \(d=4\) bohr the local score approaches the source-only value within this basis. Across the nine augmented cases the score ranged from \(0.484\) to \(0.683\) Hartree. For an exact eigenstate the single-deletion identity is \(G+W+K-I=0\). Its maximum absolute residual fell from \(0.1562\) to \(0.0531\) Hartree on adding the two primitives. The calculation reproduces the unweighted deletion identity to within \(2\times10^{-9}\) Hartree in both bases.

The score is tied to \(K/2-I\) by that identity; the finite-size range is not independent evidence for a relative inequality. The data expose the separate terms and basis sensitivity, but neither establish basis convergence nor test uniformity in particle number or moving protons.

### Retained electronic relaxation and proton dispersal

**Mixed counts and exterior field.** We sampled the joint distribution of the deleted coordinate and retained electrons in the fixed-nucleus FCI states. For the refined diagnostic we used 32,768 proposal samples per geometry, split over four seeds, and evaluated both packet radii on the same samples. The field supremum on the packet ball was bounded at each sampled configuration by a 98-point sphere cover and a Lipschitz bound for the exterior field. At proton centers \(\pm1\) and packet radius \(h=0.5\) bohr, the resulting bracket for the count-weighted field estimate was \([2.057,3.973]\), with endpoint standard errors \(0.018,0.030\); the earlier upper estimate on those same samples was \(6.697\). These errors quantify sampling, not basis error or a certified interval for the spectral problem. The refined calculation also resolves the signed cross term between the fields of the inner and outer shells: for centers \(\pm4\) at \(h=1\), it is \(-0.00741\) in the center mean square, compared with squared contributions \(0.01071\) and \(0.00296\). Keeping the joint orientation matters; these small geometries do not test decay across shells as \(M\) grows.

**Electronic relaxation at a frozen nuclear field.** In each surviving spin sector \(\sigma\) form the unnormalized retained marginal \(\Gamma_\sigma\) from the Gaussian-weighted deletion of one electron from the FCI state. If \(H_{{\rm ret},\sigma}\) is the retained FCI matrix and \(E^0_{{\rm ret},\sigma}\) its bottom, then

$$
\mathcal X_{\rm ret}=
\frac{\sum_\sigma\operatorname{Tr}\big[(H_{{\rm ret},\sigma}-E^0_{{\rm ret},\sigma})\Gamma_\sigma\big]}
{\sum_\sigma\operatorname{Tr}\Gamma_\sigma}
\tag{S1}
$$

is the maximum release if each spin branch can be independently reoptimized within that basis, with its weight and the nuclear field unchanged. It is a lower estimate of the corresponding full-space relaxation of the same trial marginal, because enlarging the retained space can only lower its bottom. In the augmented point-nucleus basis, with window \(e^{-|x|^2}\), (S1) gives \(2.572\) Ha for centers \(\pm0.4\) and \(1.268\) Ha for \(\pm1\); the raw mixed-count terms at \(h=1\) are \(10.695\) and \(9.685\) Ha, respectively, before unspecified constants or subtraction of linear and kinetic budgets. Thus the measured electronic excess is not a numerical replacement for the entire raw mixed term. It also does not measure the retained energy change of a nuclear move.

**Nuclear dispersal and its IMS cost.** Give each labeled proton an independent Gaussian packet, solve for the electrons in the averaged field, and freeze their weighted deletion marginal while translating selected protons by independent random Gaussian displacements. At fixed labels the move preserves their kinetic energy. To select by position instead, first apply a two-way partition to each proton, with \(\chi_1^2=e^{-u}\), \(\chi_0^2=1-e^{-u}\), and \(u(x)=|x-q|^2/R^2\), then translate only the protons assigned to \(\chi_1\) in each branch. Summing the kinetic energies across branches gives the exact localization cost

$$
 I_{\rm nuc}(q,R)=
 \sum_j\frac{1}{2m_jR^2}\left\langle
 \frac{u(R_j)}{e^{u(R_j)}-1}\right\rangle
 \le \frac{1}{2m_pR^2}\left\langle\sum_j e^{-u(R_j)/2}\right\rangle .
\tag{S2}
$$

Here the quotient has its continuous value at zero. The identity follows from \(|\nabla\chi_0|^2+|\nabla\chi_1|^2\), and the bound from \(2\sinh(u/2)\ge u\). The net release is the decrease in source and pair repulsions minus the attraction lost and \(I_{\rm nuc}\). At packet width \(0.15\) bohr in the augmented basis, with \(R\) and the displacement width both \(0.5\) bohr, the results are:

| Proton centers (bohr) | Selector center (bohr) | Gross release (Ha) | IMS cost (Ha) | Net release (Ha) |
|---|---:|---:|---:|---:|
| \(\pm0.4\) | 0 | 1.281482 | 0.001464 | 1.280018 |
| \(0.85,1.15\) | 1 | 1.044021 | 0.001948 | 1.042074 |
| \(\pm1\) | 0 | −0.007522 | 0.000176 | −0.007699 |

For the off-center clump the unselected all-label move releases \(1.086\) Ha, mostly through the decrease in proton–proton repulsion; position selection retains most of that gain. Across 1,820 comparisons, in 13 cases a gross gain above \(10^{-6}\) Ha becomes a net loss below \(-10^{-6}\) Ha. The untouched state is always a separate zero-cost option. A positive net release from an admissible retained-state channel is a **lower** bound on the retained excitation of that state above its own bottom. This does not prove a lower bound on the release for general sectors, and the nuclear gains are not to be subtracted from the fixed-field electronic excess in (S1). To use these effects in (7) of the manuscript one needs a joint comparison conditioned on the sector, accounting for the signed exterior interaction and the electronic restoration cost.

## Exploratory neutral-defect screens

The three UHF pilots use a symmetric linear chain with proton centers at \(\pm(j+\tfrac12)d\) and a fixed \(+2\) source at the origin in the doped system. At matched geometry the pure and doped trials use the same finite electronic basis. The ghost-referenced difference adds the pure trial energy and the isolated He trial energy calculated with the chain basis functions available, then subtracts the doped trial energy. The clamped grid uses \(M=2,4,6,8,10,12\) and \(d=1.4,2,3,4\) bohr. Its apparent rise at \(d=4\) bohr is not a trend for the mobile spectral bottoms.

The mobile-packet model uses independent proton densities proportional to \(e^{-|x-R_j|^2/\sigma^2}\). The kinetic expectation of the square root of this density is \(3/(4m_p\sigma^2)\) per proton. It is included in both individual energies and cancels in the matched-width difference. The grid uses \(M=2,4,6\), \(d=2,4,8\) bohr and \(\sigma=0.08,0.16,0.32\) bohr. The additional five starts use \(d=8\) and \(\sigma=0.16\) bohr:

| \(M\) | Range on the mobile grid (Ha) | Range over five paired starts (Ha) | Difference from the lowest sampled component energies (Ha) |
|---:|---:|---:|---:|
| 2 | [−0.936179, −0.006433] | [−0.235719, −0.006839] | −0.006839 |
| 4 | [−0.778850, −0.170634] | [−0.461537, −0.202608] | −0.461537 |
| 6 | [−0.913180, −0.006403] | [−0.070052, +0.226080] | −0.006812 |

The last column takes the pure and doped minima independently over the five extra starts and the original run at that geometry, keeping the He ghost reference fixed. These ranges are not error bars. The mobile trials omit joint electron–proton correlations and do not optimize the chain centers. Even global minimization over the sampled UHF ansatz would not turn the difference of individual variational upper estimates into a one-sided spectral bound.

For the same fixed-source model as in the manuscript, let \(A_M\) and \(B_M\) be the pure and doped neutral bottoms, and let \(E_{\rm He}\) be the isolated helium bottom. The neutral defect is \(b_M=A_M+E_{\rm He}-B_M\). Given certified bounds \(L_A\le A_M\le U_A\), \(L_{\rm He}\le E_{\rm He}\le U_{\rm He}\), and \(L_B\le B_M\le U_B\), the relevant comparisons would be

$$
L_A+L_{\rm He}-U_B\le b_M\le U_A+U_{\rm He}-L_B .
$$

The packet trials supply individual upper estimates, not lower bounds in this comparison; clamped energies are not trial energies for the mobile-proton Hamiltonian. Consequently the scans neither prove a uniform bound nor exhibit a divergent sequence.

## Alternative source comparisons

These two comparisons seek a uniform bound directly for a **mobile** charge-two nucleus of mass \(m\), unlike the fixed-source localization argument of the main text. In this section \(B_M=B_M(m)\) is the mobile doped bottom, \(D_M\) is the common precursor bottom, and \(S_2=D_M-B_M(m)\). Article II is reference [4] of the main text. Neither comparison gives a new uniform bound.

### Conditional duplication

Let \(P\) be the bottom obtained by adding two protons instead of one charge-two nucleus to the same pure-hydrogen precursor. Applying Eq. (11) of Article II twice gives \(0\le D_M-P\le 2C_p\) with \(C_p\) independent of \(M\) and the isotope masses. Thus \(S_2\) is uniformly bounded if and only if \(P-B_M\) is uniformly bounded above. For the neutral product and \(m\ge m_p/2\), Sections 4.2–4.3 of Article II give \(P>B_M\), without controlling the size of the gap.

For a normalized mobile-source trial \(\Psi(X,y)\) of energy at most \(B_M+\varepsilon\), let \(X\) contain all precursor coordinates and spins, \(p(X)=\int|\Psi(X,y)|^2dy\), and \(a_X=|\Psi(X,\cdot)|/\sqrt{p(X)}\) on \(\{p>0\}\). The two-proton trial \(\Phi(X,z_1,z_2)=\Psi(X,z_1)a_X(z_2)\), extended by zero, is electronically antisymmetric. Both added protons have conditional density \(a_X^2\), so the interaction with the precursor and the precursor's internal potential are unchanged. Let \(J\) be the mutual proton repulsion in this trial. Write \(T_y^{\rm abs}=\|\nabla_y|\Psi|\|_2^2/(2m)\le T_y\) and, with \(\mu_j\) the mass of precursor particle \(j\), let

$$
F_X=\sum_j\frac{1}{2\mu_j}\int p(X)\|\nabla_j a_X\|_2^2\,dX .
$$

The precursor kinetic form increases by exactly \(F_X\) because \(\int a_X\nabla_j a_X\,dy=0\). The weighted derivative \(\sqrt p\,\nabla_j a_X=\nabla_j|\Psi|-a_X\nabla_j\sqrt p\) is square integrable; the second term is the radial projection of the first in \(L^2_y\). The product rule is valid in the weak sense: the map \(u\mapsto u\otimes |u|/\|u\|_2\), extended by zero, is Lipschitz between the corresponding \(L^2\) spaces, by the triangle inequality and the Lipschitz property of modulus and norm. These facts give admissibility and

$$
P-B_M\le\varepsilon+F_X+
\left(\frac m{m_p}-1\right)T_y+\frac m{m_p}T_y^{\rm abs}+J,
\qquad J\le2\sqrt{2mT_y^{\rm abs}} .
\tag{S3}
$$

The last inequality is Hardy's inequality in \(z_2\). At fixed \(m\), (S3) would give a size-independent bound if both \(F_X\) and \(T_y\) were bounded in near-minimizers. Testing the same state at mass \(2m\) lowers its energy by \(T_y/2\), so \(T_y\le2[B_M(m)-B_M(2m)+\varepsilon]\). This reduces control of \(T_y\) to a bound on the mass increment, which is not proved here. If \(m<m_p/2\), set \(c=1-2m/m_p>0\); the combined source kinetic terms and \(J\) are at most \(2m/c\), by maximizing \(-ct+2\sqrt{2mt}\) over \(t=T_y^{\rm abs}\ge0\). This avoids a separate source kinetic estimate at those masses but leaves \(F_X\) uncontrolled.

In fact \(F_X\) can grow linearly in trial states with bounded \(T_y\) and extensive total kinetic and potential estimates. Take separated unit-size nuclear packets and an electronic determinant of translated copies of one compact smooth orbital \(f\), with all precursor supports at least \(N^3\) apart and remote from the origin. Multiply this precursor state by \(g(y-d\sin\Theta(X)\mathbf e_1)\), where \(g\) is a fixed smooth normalized packet, \(d>0\) is fixed, \(\mathbf e_1\) is the first coordinate direction, and \(\Theta(X)=\sum_i(x_i)_1\) is electron-permutation invariant. This adds \(Nd^2\|\partial_1g\|_2^2\langle\cos^2\Theta\rangle/2\) to \(F_X\). The expectation tends to \(1/2\), because disjoint electronic supports reduce \(|\langle e^{2i\Theta}\rangle|\) to \(|\int |f|^2 e^{2ix_1}dx|^N\to0\). The source kinetic term is fixed, the total kinetic term is \(O(N)\), and the potential is \(O(N^{-1})\) in absolute value by support separation. This tests only estimates on arbitrary form-domain states, not near-minimizers.

### Exchange with a proton block

For original protons of mass \(m_p\), select a block \(B\) of \(k>2\) protons, with center \(C\) and internal displacements \(\rho_j=R_j-C\), so \(\sum_{j\in B}\rho_j=0\). Exchange \(y\) and \(C\) and reflect the displacements: \((y,C,\rho)\mapsto(C,y,-\rho)\). This is a volume-preserving change in the form domain. The internal block kinetic term is invariant; the kinetic change is

$$
\delta T=(km_p/m-1)T_C+(m/(km_p)-1)T_y .
$$

Here \(T_C\le\sum_{j\in B}T_j\), by Cauchy–Schwarz for the total block momentum. If \(km_p\ge m\), averaging over uniform \(k\)-subsets gives \(\mathbb E_B\delta T\le(km_p/m-1)(k/M)T_p=O(1)\) at fixed \(k,m\) in virialized near-minimizers, where \(T_p\) is the original proton kinetic energy.

Let \(\Phi_B\) be the Coulomb potential of all particles except the block and the source, and let \(R_B^\pm(x)=\sum_{j\in B}[\Phi_B(x\pm\rho_j)-\Phi_B(x)]\). The block's internal distances and its distances to the source are preserved. The remaining change is

$$
\delta V=(k-2)\langle\Phi_B(y)-\Phi_B(C)\rangle
+\langle R_B^-(y)-R_B^+(C)\rangle .
$$

Let \(U_y\) be the expected Coulomb potential at the source from all other particles, per unit source charge. Deleting the source from an \(\varepsilon\)-minimizer gives \(S_2\le -T_y-2U_y+\varepsilon\) by the partial-trace comparison of Article II, Sec. 1.1. The omitted protons repel the source, so \(U_y\ge\mathbb E_B\langle\Phi_B(y)\rangle\). Rearranging \(\delta T+\delta V\ge-\varepsilon\) and averaging yields

$$
U_y\ge
\mathbb E_B\left\langle\Phi_B(C)
+\frac{R_B^+(C)-R_B^-(y)}{k-2}\right\rangle
-\frac{\mathbb E_B\delta T+\varepsilon}{k-2}.
$$

At fixed \(m\), choose \(k>2\) with \(km_p\ge m\). A size-independent lower bound \(-C_0\) on the averaged potential term along virialized minimizing sequences would then give \(U_y\ge -C_0-(C_T+\varepsilon)/(k-2)\), where \(C_T\) is the size-independent upper bound on \(\mathbb E_B\delta T\). Substituting into the deletion estimate, dropping \(-T_y\le0\), and taking \(\varepsilon\downarrow0\) would give \(S_2\le2C_0+2C_T/(k-2)\). The sizes \(M<k\) are already controlled by Article II, Eq. (19). The identity \(\sum_{j\in B}\rho_j=0\) cancels the dipole term in a far-field expansion, but does not control the near field or the displacements of a uniformly sampled block. No such lower bound is proved here.



## Reproducibility code listings

The following complete source listings correspond to the commands above. Save each listing under its filename in the same directory before running the driver.

### `reproduce.py`

```python
"""Run the numerical pilots and optionally save their generated CSV outputs."""

import argparse
import csv
import io
import os
from pathlib import Path
import subprocess
import sys


PILOTS = {
    "pilot_short_range_fci": 18,
    "pilot_restoration_moments": 20,
    "pilot_restoration_refined": 8,
    "pilot_mobile_disperse": 200,
    "pilot_mobile_ims": 1820,
    "pilot_retained_excess": 504,
    "pilot_defect_hf": 24,
    "pilot_mobile_defect_hf": 27,
    "pilot_mobile_defect_hf_multiseed": 15,
}


def run_pilot(name, directory, env, output_dir):
    result = subprocess.run(
        [sys.executable, str(directory / f"{name}.py")],
        capture_output=True,
        check=True,
        env=env,
        text=True,
    )
    rows = list(csv.reader(io.StringIO(result.stdout)))
    expected_rows = PILOTS[name]
    if not rows or len(rows) - 1 != expected_rows:
        raise ValueError(
            f"{name}: expected {expected_rows} data rows, got {max(0, len(rows) - 1)}"
        )
    if output_dir is not None:
        (output_dir / f"{name}.csv").write_text(
            result.stdout, encoding="utf-8", newline=""
        )
    print(f"{name}: {expected_rows} output rows generated", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pilots", nargs="*", metavar="PILOT", help="script stems; defaults to all")
    parser.add_argument(
        "--output-dir",
        type=Path,
        help="directory in which to save generated CSV outputs",
    )
    args = parser.parse_args()
    if unknown := set(args.pilots) - PILOTS.keys():
        parser.error(f"unknown pilot(s): {', '.join(sorted(unknown))}")
    directory = Path(__file__).resolve().parent
    output_dir = args.output_dir.resolve() if args.output_dir else None
    if output_dir is not None:
        output_dir.mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    env["OPENBLAS_NUM_THREADS"] = "1"
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    for name in args.pilots or PILOTS:
        run_pilot(name, directory, env, output_dir)


if __name__ == "__main__":
    main()
```

### `fci_h2_dianion.py`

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

### `pilot_short_range_fci.py`

```python
"""Fixed-nucleus FCI diagnostic for weighted single-electron deletion."""

import csv
import sys
from itertools import combinations

import numpy as np
from scipy.linalg import eigh

from fci_h2_dianion import boys0, inverse_root, spin_block


def gaussian_pairs(exponents, centers):
    p = exponents[:, None] + exponents
    mu = exponents[:, None] * exponents / p
    d2 = (centers[:, None] - centers) ** 2
    x = (exponents[:, None] * centers[:, None] + exponents * centers) / p
    norm = (2 * exponents / np.pi) ** 0.75
    w = norm[:, None] * norm * np.exp(-mu * d2)
    return p, x, w, w * (np.pi / p) ** 1.5, mu * d2


def coulomb(pairs, nuclei, beta=np.inf):
    p, x, w, _, _ = pairs
    frac = np.ones_like(p) if np.isinf(beta) else beta / (p + beta)
    return sum(
        z * 2 * np.pi * w / p * np.sqrt(frac) * boys0(p * frac * (x - y) ** 2)
        for z, y in nuclei
    )


def repulsion(left, right):
    p, x, w, _, _ = (a[:, :, None, None] for a in left)
    q, y, u, _, _ = right
    return 2 * np.pi**2.5 * w * u / (p * q * np.sqrt(p + q)) * boys0(
        p * q / (p + q) * (x - y) ** 2
    )


def fci_matrix(h, g, na, nb):
    a, x, _ = spin_block(h, g, na, 0)
    b, y, _ = spin_block(h, g, nb, 0)
    cross = np.einsum("ipj,pq,kql->ikjl", x, g.reshape(h.size, h.size), y, optimize=True)
    return cross.reshape(len(a) * len(b), -1) + np.kron(a, np.eye(len(b))) + np.kron(
        np.eye(len(a)), b
    )


def deletion_amplitudes(coeff, norb, na, nb, axis):
    n = (na, nb)[axis]
    reduced = {occ: i for i, occ in enumerate(combinations(range(norb), n - 1))}
    arranged = coeff if axis == 0 else coeff.T
    out = np.zeros((len(reduced), arranged.shape[1], norb))
    for j, occ in enumerate(combinations(range(norb), n)):
        for i, q in enumerate(occ):
            out[reduced[occ[:i] + occ[i + 1 :]], :, q] += (-1) ** i * arranged[j]
    if axis == 1:
        out = out.transpose(1, 0, 2)
    return out.reshape(-1, norb)


def ground_state(protons, basis, proton_width=None):
    nuclei = [(2, 0.0), *((1, p) for p in protons)]
    centers = [y for _, y in nuclei for _ in range(2)]
    exponents = [2.4, 0.42] + [1.2, 0.24] * len(protons)
    if basis == "aug":
        centers += [0.0, 0.0]
        exponents += [9.0, 0.075]
    a, x = np.array(exponents), np.array(centers)
    raw = gaussian_pairs(a, x)
    p, _, _, s, md = raw
    c = inverse_root(s)

    def one(mat):
        return c.T @ mat @ c

    def two(mat):
        return np.einsum("ia,jb,kc,ld,ijkl->abcd", c, c, c, c, mat, optimize=True)

    attraction = (
        coulomb(raw, nuclei) if proton_width is None else
        coulomb(raw, nuclei[:1]) + coulomb(raw, nuclei[1:], proton_width**-2)
    )
    h = one(s * (a[:, None] * a / p) * (3 - 2 * md) - attraction)
    g = two(repulsion(raw, raw))
    na, nb = (len(protons) + 3) // 2, (len(protons) + 2) // 2
    matrix = fci_matrix(h, g, na, nb)
    np.testing.assert_allclose(matrix, matrix.T, atol=1e-10)
    energies, vectors = eigh(matrix, subset_by_index=(0, 0))
    energy, vec = energies[0], vectors[:, 0]
    np.testing.assert_allclose(matrix @ vec, energy * vec, atol=2e-10)
    coeff = vec.reshape(len(tuple(combinations(range(len(a)), na))), -1)
    return nuclei, a, x, c, h, g, na, nb, energy, coeff


def solve_case(protons, basis, radius=1.0, h_packet=0.5):
    nuclei, a, x, c, h, g, na, nb, energy, coeff = ground_state(protons, basis)
    raw = gaussian_pairs(a, x)
    vec = coeff.ravel()

    def one(mat):
        return c.T @ mat @ c

    def two(mat):
        return np.einsum("ia,jb,kc,ld,ijkl->abcd", c, c, c, c, mat, optimize=True)

    amplitudes = [
        deletion_amplitudes(coeff, len(a), na, nb, axis) for axis in (0, 1)
    ]
    dm = sum(v.T @ v for v in amplitudes)
    np.testing.assert_allclose(np.trace(dm), na + nb, atol=1e-10)

    def measure(r):
        b = 0.0 if np.isinf(r) else 0.5 / r**2
        af = a + b
        xf = a * x / af
        norm = (a / af) ** 0.75 * np.exp(-a * b / af * x**2)
        pf, xx, wf, sf, mf = gaussian_pairs(af, xf)
        scale = norm[:, None] * norm
        weighted = pf, xx, wf * scale, sf * scale, mf
        weight = one(sf * scale)
        k = np.sum(dm * one(sf * scale * (af[:, None] * af / pf) * (3 - 2 * mf)))
        ims = np.sum(dm * one(2 * b**2 * sf * scale * (xx**2 + 1.5 / pf)))
        loss = np.sum(dm * one(coulomb(weighted, nuclei) - coulomb(weighted, nuclei, h_packet**-2)))
        cross_g = repulsion(weighted, raw)
        # The sum over deleted labels weights each unordered pair by s_i+s_j.
        cross = fci_matrix(
            one(-coulomb(weighted, nuclei)),
            two(cross_g + cross_g.transpose(2, 3, 0, 1)),
            na,
            nb,
        )
        w = vec @ cross @ vec
        retained = 0.0
        for v, (ra, rb) in zip(amplitudes, ((na - 1, nb), (na, nb - 1)), strict=True):
            retained += np.sum(weight * (v.T @ (fci_matrix(h, g, ra, rb) @ v - energy * v)))
        return np.array([np.sum(dm * weight), k, ims, loss, w, retained, retained + w + k - ims])

    # An unweighted deletion remains entirely in the basis: the identity is exact.
    np.testing.assert_allclose(measure(np.inf)[-1], 0, atol=2e-9)
    occ, k, ims, loss, w, excess, residual = measure(radius)
    nloc = occ + sum(np.exp(-((p / radius) ** 2)) for p in protons)
    return [energy, occ, k, ims, loss, w, excess, residual, max(0, -excess - w - 0.5 * k) / (1 + nloc)]


def main():
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(
        ["M", "d", "basis", "energy", "occupation", "K", "I", "loss", "W", "G", "residual", "score"]
    )
    for basis in ("base", "aug"):
        for m in (0, 1, 2):
            for d in ((0.0,) if m == 0 else (0.4, 1.0, 2.0, 4.0)):
                protons = () if m == 0 else (d,) if m == 1 else (-d, d)
                writer.writerow([m, d, basis, *(f"{v:.9f}" for v in solve_case(protons, basis))])


if __name__ == "__main__":
    main()
```

### `pilot_restoration_moments.py`

```python
"""Measure the count and exterior-field terms of (60) on fixed-nucleus FCI states."""

import csv
import sys
from itertools import combinations
from math import factorial

import numpy as np

from pilot_short_range_fci import ground_state


METRICS = (
    "occupation", "kinetic_53", "mixed", "mixed_factorized", "signed_count",
    "force_center", "force_grid_lower", "force_upper", "force_unsigned_center",
)


def determinant_values(orbitals, count):
    occ = np.array(list(combinations(range(orbitals.shape[-1]), count)))
    return np.linalg.det(orbitals[:, :, occ].transpose(0, 2, 1, 3)) / np.sqrt(factorial(count))


def sample_density(rng, state, size):
    nuclei, a, centers, c, _, _, na, nb, _, coeff = state
    n = na + nb
    positions = np.array([y for _, y in nuclei])
    scales = np.array([0.18, 0.66, 2.0, 6.0])
    chosen_centers = rng.choice(positions, (size, n))
    chosen_scales = rng.choice(scales, (size, n))
    xyz = rng.normal(size=(size, n, 3)) / np.sqrt(2 * chosen_scales[..., None])
    xyz[..., 0] += chosen_centers
    yz2 = np.sum(xyz[..., 1:] ** 2, axis=-1, keepdims=True)
    r2 = (xyz[..., :1] - centers) ** 2 + yz2
    orbitals = ((2 * a / np.pi) ** 0.75 * np.exp(-r2 * a)) @ c
    da = determinant_values(orbitals[:, :na], na)
    db = determinant_values(orbitals[:, na:], nb)
    psi = np.sum((da @ coeff) * db, axis=1)
    proposal_r2 = (xyz[..., :1] - positions) ** 2 + yz2
    proposal = np.mean(
        (scales / np.pi) ** 1.5 * np.exp(-proposal_r2[..., None] * scales),
        axis=(-1, -2),
    ).prod(axis=1)
    return xyz, psi**2 / proposal


def exterior_bounds(offsets, charges, h):
    """Bounds for ||field||_infinity in a packet ball centered at zero."""
    distance = np.linalg.norm(offsets, axis=-1)
    active = distance >= 2 * h
    q = np.broadcast_to(charges, distance.shape) * active

    def magnitude(point):
        delta = offsets - point
        d = np.where(active, np.linalg.norm(delta, axis=-1), 1)
        return np.linalg.norm(np.sum(q[..., None] * delta / d[..., None] ** 3, axis=-2), axis=-1)

    center = magnitude(0)
    grid = center.copy()
    for point in np.concatenate([np.eye(3), -np.eye(3)]) * h:
        grid = np.maximum(grid, magnitude(point))
    lower_distance = np.where(active, distance - h, 1)
    upper = center + 2 * h * np.sum(np.abs(q) / lower_distance**3, axis=-1)
    unsigned = np.sum(np.abs(q) / np.where(active, distance, 1) ** 2, axis=-1)
    return center, grid, upper, unsigned


def moments(xyz, weights, protons, h):
    target = xyz[:, :, None, :]
    ed = xyz[:, None, :, :] - target
    nuclear = np.zeros((len(protons), 3))
    nuclear[:, 0] = protons
    pd = nuclear[None, None, :, :] - target
    edist = np.linalg.norm(ed, axis=-1)
    pdist = np.linalg.norm(pd, axis=-1)
    local = (edist < h).sum(axis=-1) - 1
    near_e = (edist < 2 * h).sum(axis=-1) - 1
    near_p = (pdist < 2 * h).sum(axis=-1)
    total = 2 + near_e + near_p
    signed = np.abs(2 * (np.linalg.norm(xyz, axis=-1) < 2 * h) + near_p - near_e)
    counts = 1 + local
    offsets = np.concatenate([ed, pd], axis=2)
    charge = np.array([-1] * xyz.shape[1] + [1] * len(protons))
    forces = exterior_bounds(offsets, charge, h)
    window = weights[:, None] * np.exp(-np.sum(xyz**2, axis=-1))
    fields = [
        np.ones_like(window), counts, total, counts**(5 / 3), counts * total,
        counts * signed, *(counts * f for f in forces),
    ]
    return np.array([np.sum(window * f) for f in fields])


def measure(protons, basis, seed, batches=24, size=4096):
    state = ground_state(protons, basis)
    rng = np.random.default_rng(seed)
    radii = (0.5, 1.0)
    block_rows, normalization, squared = [], [], []
    for _ in range(batches):
        xyz, weights = sample_density(rng, state, size)
        normalization.append(np.sum(weights))
        squared.append(weights @ weights)
        block_rows.append([moments(xyz, weights, protons, h) for h in radii])
    blocks = np.asarray(block_rows)
    norm = np.sum(normalization) / (batches * size)
    ess = np.sum(normalization)**2 / np.sum(squared)

    def evaluate(t):
        values = t[1:] / t[0]
        occ, near, k, mix, signed, *forces = values
        return np.array([occ - 1, k, mix, occ * near, signed, *forces])

    for h, block in zip(radii, blocks.transpose(1, 0, 2), strict=True):
        total = block.sum(axis=0)
        values = evaluate(total)
        loo = np.array([evaluate(total - row) for row in block])
        sem = np.sqrt((batches - 1) * np.mean((loo - loo.mean(axis=0))**2, axis=0))
        yield [h, norm, ess, total[0] / (batches * size), *values, *sem]


def main():
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow([
        "M", "d", "basis", "h", "normalization", "ess", "probe_weight", *METRICS,
        *(f"{name}_se" for name in METRICS),
    ])
    for basis in ("base", "aug"):
        for i, (protons, d) in enumerate([
            ((), 0.0), ((0.4,), 0.4), ((-0.4, 0.4), 0.4),
            ((-1.0, 1.0), 1.0), ((-4.0, 4.0), 4.0),
        ]):
            for row in measure(protons, basis, 20261208 + i):
                writer.writerow([len(protons), d, basis, *(f"{v:.8f}" for v in row)])


if __name__ == "__main__":
    main()
```

### `pilot_restoration_refined.py`

```python
"""Refine the force bracket and measure shell and repulsion budgets."""

import csv
import sys
from itertools import product

import numpy as np

from pilot_restoration_moments import sample_density
from pilot_short_range_fci import ground_state


NAMES = (
    "mixed_per_h", "like_repulsion", "field_lower", "field_upper", "old_upper",
    "field_52_lower", "field_52_upper", "inner_field_sq", "outer_field_sq",
    "shell_cross", "center_field_sq",
)


def field_metrics(offsets, charges, h):
    d = np.linalg.norm(offsets, axis=-1)
    active = d >= 2 * h
    q = np.broadcast_to(charges, d.shape) * active
    vector = q[..., None] * offsets / np.where(active, d, 1)[..., None] ** 3
    inner = np.sum(vector * (d < 4 * h)[..., None], axis=-2)
    outer = np.sum(vector * (d >= 4 * h)[..., None], axis=-2)
    center = np.linalg.norm(inner + outer, axis=-1)
    best = center.copy()
    axis = np.linspace(-1, 1, 5)
    for direction in product(axis, repeat=3):
        if max(map(abs, direction)) != 1:
            continue
        point = h * np.asarray(direction) / np.linalg.norm(direction)
        delta = offsets - point
        dist = np.where(active, np.linalg.norm(delta, axis=-1), 1)
        field = np.linalg.norm(np.sum(q[..., None] * delta / dist[..., None] ** 3, axis=-2), axis=-1)
        best = np.maximum(best, field)
    gap = np.where(active, d - h, 1)
    lip = 2 * np.sum(np.abs(q) / gap**3, axis=-1)
    old_upper = center + h * lip
    # The norm of a harmonic vector field takes its maximum on the boundary.
    # The normalized cube-face grid covers that sphere within h*sqrt(2)/4.
    upper = np.minimum.reduce([old_upper, best + h * np.sqrt(2) / 4 * lip,
                               np.sum(np.abs(q) / gap**2, axis=-1)])
    return best, upper, old_upper, np.sum(inner**2, axis=-1), np.sum(outer**2, axis=-1), 2 * np.sum(
        inner * outer, axis=-1
    ), center**2


def block_observables(xyz, weights, protons, h):
    n = xyz.shape[1]
    target = xyz[:, :, None, :]
    centers = np.zeros((len(protons), 3))
    centers[:, 0] = protons
    ed = xyz[:, None, :, :] - target
    pd = centers[None, None, :, :] - target
    er = np.linalg.norm(ed, axis=-1)
    pr = np.linalg.norm(pd, axis=-1)
    count = (er < h).sum(axis=-1)
    near_e = er < 2 * h
    near_p = pr < 2 * h
    mixed = count * (1 + near_e.sum(axis=-1) + near_p.sum(axis=-1)) / h
    repulsion = np.zeros_like(mixed)
    for i in range(n):
        for j in range(i + 1, n):
            included = near_e[..., i] & near_e[..., j]
            included[:, i] = included[:, j] = False
            repulsion += included / er[:, i, j, None]
    for i in range(len(protons)):
        for j in range(i + 1, len(protons)):
            repulsion += (near_p[..., i] & near_p[..., j]) / abs(protons[i] - protons[j])
    lo, hi, old, inner, outer, cross, total = field_metrics(
        np.concatenate([ed, pd], axis=2), np.array([-1] * n + [1] * len(protons)), h
    )
    window = weights[:, None] * np.exp(-np.sum(xyz**2, axis=-1))
    values = (mixed, repulsion, count * lo, count * hi, count * old, lo**2.5, hi**2.5,
              inner, outer, cross, total)
    return np.array([window.sum(), *(np.sum(window * v) for v in values)])


def main():
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["M", "d", "h", "samples", "ess", *NAMES, *(f"{k}_se" for k in NAMES)])
    for i, (protons, d) in enumerate((((), 0), ((-.4, .4), .4), ((-1., 1.), 1), ((-4., 4.), 4))):
        state = ground_state(protons, "aug")
        blocks, sw, sw2 = [], 0.0, 0.0
        for repeat in range(4):
            rng = np.random.default_rng(20261209 + 10 * i + repeat)
            for _ in range(8):
                xyz, w = sample_density(rng, state, 1024)
                sw += w.sum()
                sw2 += w @ w
                blocks.append([block_observables(xyz, w, protons, h) for h in (.5, 1.)])
        for h, block in zip((.5, 1.), np.asarray(blocks).transpose(1, 0, 2), strict=True):
            total = block.sum(axis=0)
            leave_one = total - block
            loo = leave_one[:, 1:] / leave_one[:, :1]
            se = np.sqrt((len(block) - 1) * np.mean((loo - loo.mean(axis=0))**2, axis=0))
            writer.writerow([len(protons), d, h, len(block) * 1024, f"{sw**2/sw2:.2f}",
                             *(f"{v:.9f}" for v in (*tuple(total[1:] / total[0]), *se))])


if __name__ == "__main__":
    main()
```

### `pilot_mobile_disperse.py`

```python
"""Frozen-electron variational energy release from dispersing mobile protons."""

import csv
from itertools import combinations
from math import erf, hypot, pi, sqrt
import sys

import numpy as np

from fci_h2_dianion import spin_block
from pilot_short_range_fci import (
    coulomb, deletion_amplitudes, gaussian_pairs, ground_state,
)

GEOMETRIES = (
    ("one", .4, (.4,)), ("one", 1., (1.,)),
    ("symmetric", .4, (-.4, .4)), ("symmetric", 1., (-1., 1.)),
    ("symmetric", 4., (-4., 4.)), ("cluster", 1., (.85, 1.15)),
)


def gaussian_coulomb(distance, width):
    return erf(distance / width) / distance if distance else 2 / (sqrt(pi) * width)


def nuclear_release(centers, before, after):
    source = 2 * sum(
        gaussian_coulomb(abs(x), b) - gaussian_coulomb(abs(x), a)
        for x, b, a in zip(centers, before, after, strict=True)
    )
    pairs = sum(
        gaussian_coulomb(abs(centers[i] - centers[j]), hypot(before[i], before[j]))
        - gaussian_coulomb(abs(centers[i] - centers[j]), hypot(after[i], after[j]))
        for i, j in combinations(range(len(centers)), 2)
    )
    return source, pairs


def release_slope(centers, width, moved, raw, coefficients, density):
    p, x, _, overlap, _ = raw
    beta = width**-2
    source = 2 * sum((beta / pi)**1.5 * np.exp(-beta * centers[j]**2) for j in moved)
    pairs = sum(
        ((i in moved) + (j in moved)) * (beta / (2 * pi))**1.5
        * np.exp(-beta / 2 * (centers[i] - centers[j])**2)
        for i, j in combinations(range(len(centers)), 2)
    )
    electron = sum(
        np.sum(density * (coefficients.T @ (
            overlap * (beta / pi)**1.5 * (p / (p + beta))**1.5
            * np.exp(-p * beta / (p + beta) * (x - centers[j])**2)
        ) @ coefficients))
        for j in moved
    )
    return pi * (source + pairs - electron)


def retained_density(a, x, c, na, nb, coeff, radius):
    b = 0.5 / radius**2
    af = a + b
    norm = (a / af)**0.75 * np.exp(-a * b / af * x**2)
    weighted = gaussian_pairs(af, a * x / af)[3] * norm[:, None] * norm
    w = c.T @ weighted @ c
    n = len(a)
    density = np.zeros((n, n))
    occupation = 0.0
    zeros = np.zeros((n, n))
    eri = np.zeros((n, n, n, n))
    for axis, (ra, rb) in enumerate(((na - 1, nb), (na, nb - 1))):
        v = deletion_amplitudes(coeff, n, na, nb, axis)
        marginal = (v @ w) @ v.T
        occupation += np.trace(marginal)
        _, ta, _ = spin_block(zeros, eri, ra, 0)
        _, tb, _ = spin_block(zeros, eri, rb, 0)
        ma = marginal.reshape(ta.shape[0], tb.shape[0], ta.shape[0], tb.shape[0])
        density += (
            np.einsum("ipj,ikjk->p", ta, ma, optimize=True)
            + np.einsum("kpl,ikil->p", tb, ma, optimize=True)
        ).reshape(n, n)
    density /= occupation
    np.testing.assert_allclose(np.trace(density), na + nb - 1, atol=1e-10)
    return density, occupation


def measure(centers, width, basis, radius=1.0, displacements=(0.0, 0.125, 0.25, 0.5, 1.0)):
    _, a, x, c, _, _, na, nb, _, coeff = ground_state(centers, basis, proton_width=width)
    density, occupation = retained_density(a, x, c, na, nb, coeff, radius)
    raw = gaussian_pairs(a, x)
    before = [width] * len(centers)

    def attraction(center, sigma):
        return np.sum(density * (c.T @ coulomb(raw, [(1, center)], sigma**-2) @ c))

    initial = [attraction(p, width) for p in centers]
    for scope in ("one", "all") if len(centers) > 1 else ("all",):
        moved = [0] if scope == "one" else list(range(len(centers)))
        slope = release_slope(centers, width, moved, raw, c, density)
        for displacement in displacements:
            after = before.copy()
            for i in moved:
                after[i] = hypot(width, displacement)
            source, pp = nuclear_release(centers, before, after)
            loss = sum(initial[i] - attraction(centers[i], after[i]) for i in moved)
            assert min(source, pp, loss) >= -1e-10
            yield scope, displacement, occupation, source, pp, loss, source + pp - loss, slope


def main():
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["M", "geometry", "d", "width", "basis", "scope", "displacement",
                     "deletion_weight", "source_release", "pp_release", "attraction_loss",
                     "net", "slope_b2"])
    for basis in ("base", "aug"):
        for geometry, d, centers in GEOMETRIES:
            for width in (.15, .35):
                for scope, b, *metrics in measure(centers, width, basis):
                    writer.writerow([len(centers), geometry, d, width, basis, scope, b,
                                     *(f"{v:.9f}" for v in metrics)])


if __name__ == "__main__":
    main()
```

### `pilot_mobile_ims.py`

```python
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
```

### `pilot_retained_excess.py`

```python
"""Exact finite-basis retained spectral excess after localized electron deletion."""

import csv
import sys
from itertools import combinations

import numpy as np
from scipy.linalg import eigh

from fci_h2_dianion import spin_block
from pilot_short_range_fci import coulomb, deletion_amplitudes, fci_matrix, gaussian_pairs, ground_state


def prepare(protons, basis, proton_width=None):
    state = ground_state(protons, basis, proton_width=proton_width)
    _, a, _, _, h, g, na, nb, _, coeff = state
    sectors = []
    n = len(a)
    for axis, (ra, rb) in enumerate(((na - 1, nb), (na, nb - 1))):
        amplitudes = deletion_amplitudes(coeff, n, na, nb, axis)
        matrix = fci_matrix(h, g, ra, rb)
        da = len(tuple(combinations(range(n), ra)))
        db = len(tuple(combinations(range(n), rb)))
        if matrix.shape != (da * db, da * db):
            raise ArithmeticError("Unexpected retained Hamiltonian shape")
        bottom = eigh(matrix, subset_by_index=(0, 0), eigvals_only=True)[0]
        sectors.append((axis, ra, rb, amplitudes, matrix, bottom, da, db))
    return state, sectors


def measure(state, sectors, radius, probe):
    _, a, x, c, _, _, _, _, _, _ = state
    raw = gaussian_pairs(a, x)
    beta = 1.0 / radius**2
    af = a + beta
    xf = (a * x + beta * probe) / af
    norm = (a / af)**0.75 * np.exp(-a * beta / af * (x - probe)**2)
    _, _, _, overlap, _ = gaussian_pairs(af, xf)
    weight = c.T @ (overlap * norm[:, None] * norm) @ c
    n = len(a)
    rows = []

    for axis, ra, rb, amplitudes, matrix, bottom, da, db in sectors:
        marginal = (amplitudes @ weight) @ amplitudes.T
        if marginal.shape != (da * db, da * db):
            raise ArithmeticError("Unexpected retained FCI density-matrix shape")
        norm_sector = np.trace(marginal)
        if norm_sector <= 0:
            continue

        expectation = np.sum(marginal * matrix)
        excess = expectation - norm_sector * bottom
        if excess < -1e-9:
            raise ArithmeticError(f"Negative retained spectral excess: {excess}")
        rows.append((axis, norm_sector, expectation / norm_sector, bottom,
                     max(0., excess) / norm_sector))

    total_weight = sum(row[1] for row in rows)
    weighted_excess = sum(row[1] * row[4] for row in rows)
    weighted_energy = sum(row[1] * row[2] for row in rows)
    weighted_bottom = sum(row[1] * row[3] for row in rows)
    return total_weight, weighted_energy / total_weight, weighted_bottom / total_weight, (
        weighted_excess / total_weight
    ), rows


def main():
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["M", "geometry", "d", "model", "proton_width", "basis", "probe", "radius",
                     "deleted_spin", "deletion_weight", "retained_energy", "retained_ground",
                     "spectral_excess"])
    cases = (
        ("source", (), 0.),
        ("one", (.4,), .4), ("one", (1.,), 1.),
        ("symmetric", (-.4, .4), .4), ("symmetric", (-1., 1.), 1.),
        ("symmetric", (-4., 4.), 4.), ("cluster", (.85, 1.15), 1.),
    )
    for geometry, protons, d in cases:
        models = (("point", None), ("packet", .15), ("packet", .35))
        for model, proton_width in models:
            for basis in ("base", "aug"):
                state, sectors = prepare(protons, basis, proton_width)
                probes = dict.fromkeys((0., sum(protons) / len(protons) if protons else 0.,
                                        max(protons) if protons else 0.))
                for probe in probes:
                    for radius in (.5, 1., 2.):
                        _, _, _, _, rows = measure(state, sectors, radius, probe)
                        for axis, weight, energy, bottom, excess in rows:
                            writer.writerow([len(protons), geometry, d, model, proton_width, basis,
                                             probe, radius, "alpha" if axis == 0 else "beta",
                                             f"{weight:.12f}", f"{energy:.12f}", f"{bottom:.12f}",
                                             f"{excess:.12f}"])


if __name__ == "__main__":
    main()
```

### `pilot_defect_hf.py`

```python
"""Born-Oppenheimer UHF screen of the neutral charge-two defect b_M."""

import csv
import sys
from itertools import product

import numpy as np
from scipy.linalg import eigh
from scipy.special import erf

H_EXPONENTS = (0.16885540, 0.62391373, 3.42525091)
HE_EXPONENTS = (0.16885540, 0.62391373, 3.42525091, 9.0, 0.075)
OVERLAP_CUTOFF = 1e-9


def boys0(t):
    z = np.sqrt(np.maximum(t, 0.0))
    return np.divide(
        np.sqrt(np.pi) * erf(z) / 2, z, out=np.ones_like(z), where=z != 0
    )


def integrals(basis, nuclei):
    exponents = np.asarray([a for _, a in basis])
    centers = np.asarray([x for x, _ in basis])

    p = exponents[:, None] + exponents
    mu = exponents[:, None] * exponents / p
    d2 = (centers[:, None] - centers) ** 2
    product_centers = (
        exponents[:, None] * centers[:, None] + exponents * centers
    ) / p
    norm = (2 * exponents / np.pi) ** 0.75
    pair_weight = norm[:, None] * norm * np.exp(-mu * d2)
    overlap = pair_weight * (np.pi / p) ** 1.5
    kinetic = overlap * mu * (3 - 2 * mu * d2)

    attraction = np.zeros_like(overlap)
    normalized_nuclei = [
        (item[0], item[1], item[2] if len(item) > 2 else 0.0)
        for item in nuclei
    ]
    for charge, center, width in normalized_nuclei:
        fraction = np.ones_like(p) if width == 0 else 1 / (1 + p * width**2)
        attraction += charge * pair_weight * (2 * np.pi / p) * boys0(
            p * fraction * (product_centers - center) ** 2
        ) * np.sqrt(fraction)
    one_body = kinetic - attraction

    pp = p[:, :, None, None]
    qq = p[None, None, :, :]
    pair_sum = pp + qq
    pair_distance = product_centers[:, :, None, None] - product_centers[None, None, :, :]
    eri = (
        2 * np.pi**2.5 * pair_weight[:, :, None, None]
        * pair_weight[None, None, :, :]
        / (pp * qq * np.sqrt(pair_sum))
        * boys0(pp * qq / pair_sum * pair_distance**2)
    )
    nuclear_repulsion = 0.0
    for i, (z1, x1, width1) in enumerate(normalized_nuclei):
        for z2, x2, width2 in normalized_nuclei[i + 1:]:
            combined = np.sqrt(width1**2 + width2**2)
            distance = abs(x1 - x2)
            if combined == 0:
                nuclear_repulsion += z1 * z2 / distance
            elif distance == 0:
                nuclear_repulsion += z1 * z2 * 2 / (np.sqrt(np.pi) * combined)
            else:
                nuclear_repulsion += z1 * z2 * erf(distance / combined) / distance

    values, vectors = eigh(overlap)
    keep = values > OVERLAP_CUTOFF
    if keep.sum() < 2:
        raise ArithmeticError("Overlap matrix lost too much rank")
    transform = vectors[:, keep] / np.sqrt(values[keep])
    h = transform.T @ one_body @ transform
    g = np.einsum(
        "ia,jb,kc,ld,ijkl->abcd", transform, transform, transform, transform,
        eri, optimize=True,
    )
    np.testing.assert_allclose(transform.T @ overlap @ transform,
                               np.eye(keep.sum()), atol=2e-8)
    return h, g, nuclear_repulsion, int(keep.sum()), float(values[0])


def build_fock(h, g, pa, pb):
    total = pa + pb
    coulomb = np.einsum("ls,mnls->mn", total, g, optimize=True)
    fa = h + coulomb - np.einsum("ls,mlns->mn", pa, g, optimize=True)
    fb = h + coulomb - np.einsum("ls,mlns->mn", pb, g, optimize=True)
    return fa, fb


def energy(h, g, nuclear, pa, pb):
    fa, fb = build_fock(h, g, pa, pb)
    return nuclear + 0.5 * (np.sum(pa * (h + fa)) + np.sum(pb * (h + fb)))


def occupied_density(fock, count):
    _, vectors = eigh(fock)
    occupied = vectors[:, :count]
    return occupied @ occupied.T


def diis_extrapolate(focks, residuals):
    count = len(focks)
    matrix = np.empty((count + 1, count + 1))
    matrix[:count, :count] = np.asarray([
        [np.vdot(a, b).real for b in residuals] for a in residuals
    ])
    matrix[:count, :count] += np.eye(count) * 1e-12
    matrix[count, :count] = -1
    matrix[:count, count] = -1
    matrix[count, count] = 0
    rhs = np.zeros(count + 1)
    rhs[count] = -1
    coefficients = np.linalg.solve(matrix, rhs)[:count]
    return sum(c * f[0] for c, f in zip(coefficients, focks)), sum(
        c * f[1] for c, f in zip(coefficients, focks)
    )


def uhf(h, g, nuclear, electrons, seed=0, max_iter=250):
    na = (electrons + 1) // 2
    nb = electrons // 2
    if na > h.shape[0]:
        raise ValueError(f"{h.shape[0]} active orbitals cannot hold {electrons} electrons")
    rng = np.random.default_rng(seed)
    core_values, core_vectors = eigh(h)
    base = core_vectors[:, :na] @ core_vectors[:, :na].T
    best = None

    for restart in range(3):
        if restart:
            noise_a = rng.normal(size=h.shape)
            noise_b = rng.normal(size=h.shape)
            noise_a = (noise_a + noise_a.T) * 0.5 * 0.03
            noise_b = (noise_b + noise_b.T) * 0.5 * 0.03
            pa = occupied_density(h + noise_a, na)
            pb = occupied_density(h + noise_b, nb)
        else:
            pa = base.copy()
            pb = core_vectors[:, :nb] @ core_vectors[:, :nb].T

        focks, residuals = [], []
        converged = False
        old_energy = energy(h, g, nuclear, pa, pb)
        for _ in range(max_iter):
            fa, fb = build_fock(h, g, pa, pb)
            residual = np.concatenate(((fa @ pa - pa @ fa).ravel(),
                                       (fb @ pb - pb @ fb).ravel()))
            focks.append((fa.copy(), fb.copy()))
            residuals.append(residual)
            if len(focks) > 8:
                focks.pop(0)
                residuals.pop(0)
            if len(focks) >= 3:
                try:
                    fa, fb = diis_extrapolate(focks, residuals)
                except np.linalg.LinAlgError:
                    pass
            new_pa = occupied_density(fa, na)
            new_pb = occupied_density(fb, nb)
            new_energy = energy(h, g, nuclear, new_pa, new_pb)
            density_error = max(np.linalg.norm(new_pa - pa), np.linalg.norm(new_pb - pb))
            energy_error = abs(new_energy - old_energy)
            if density_error < 2e-7 and energy_error < 2e-9:
                pa, pb = new_pa, new_pb
                converged = True
                break
            pa, pb = 0.75 * new_pa + 0.25 * pa, 0.75 * new_pb + 0.25 * pb
            old_energy = new_energy

        final_energy = energy(h, g, nuclear, pa, pb)
        if converged and (best is None or final_energy < best[0]):
            best = (final_energy, _ + 1, restart)

    if best is None:
        raise ArithmeticError(f"UHF failed to converge for {electrons} electrons")
    return best


def proton_chain(count, spacing):
    half = count // 2
    return tuple(
        sign * (j + 0.5) * spacing
        for j in range(half)
        for sign in (-1, 1)
    )


def basis_for(protons, with_helium):
    basis = [(center, exponent) for center in protons for exponent in H_EXPONENTS]
    basis += [(0.0, exponent) for exponent in HE_EXPONENTS]
    nuclei = [(1, center) for center in protons]
    if with_helium:
        nuclei.append((2, 0.0))
    return basis, nuclei


def solve(protons, electrons, with_helium, seed):
    basis, nuclei = basis_for(protons, with_helium)
    h, g, nuclear, rank, smallest_overlap = integrals(basis, nuclei)
    value, iterations, restart = uhf(h, g, nuclear, electrons, seed=seed)
    return value, rank, smallest_overlap, iterations, restart


def main():
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["M", "spacing", "pure_hf", "doped_hf", "helium_hf",
                     "helium_ghost_hf", "defect_b_raw", "defect_b_counterpoise",
                     "pure_rank", "doped_rank", "he_ghost_rank", "smallest_overlap",
                     "pure_iters", "doped_iters", "pure_restart", "doped_restart"])
    spacings = (1.4, 2.0, 3.0, 4.0)
    sizes = (2, 4, 6, 8, 10, 12)
    he_basis, he_nuclei = basis_for((), True)
    he_h, he_g, he_nuclear, he_rank, he_overlap = integrals(he_basis, he_nuclei)
    helium, he_iterations, he_restart = uhf(he_h, he_g, he_nuclear, 2, seed=2026)
    for m, spacing in product(sizes, spacings):
        protons = proton_chain(m, spacing)
        common_basis, _ = basis_for(protons, True)
        he_ghost_h, he_ghost_g, he_ghost_nuclear, he_ghost_rank, he_ghost_overlap = integrals(
            common_basis, ((2, 0.0),)
        )
        he_ghost, _, _ = uhf(he_ghost_h, he_ghost_g, he_ghost_nuclear, 2, seed=2026 + m)
        pure, pure_rank, pure_overlap, pure_iterations, pure_restart = solve(
            protons, m, False, seed=2026 + m
        )
        doped, doped_rank, doped_overlap, doped_iterations, doped_restart = solve(
            protons, m + 2, True, seed=2026 + m
        )
        writer.writerow([
            m, f"{spacing:.6f}", f"{pure:.12f}", f"{doped:.12f}",
            f"{helium:.12f}", f"{he_ghost:.12f}",
            f"{pure + helium - doped:.12f}", f"{pure + he_ghost - doped:.12f}",
            pure_rank, doped_rank, he_ghost_rank,
            f"{min(pure_overlap, doped_overlap, he_ghost_overlap):.4e}",
            pure_iterations, doped_iterations, pure_restart, doped_restart,
        ])


if __name__ == "__main__":
    main()
```

### `pilot_mobile_defect_hf.py`

```python
"""Gaussian-nuclear UHF screening of the charge-two neutral defect."""

import csv
import sys
from itertools import product

from pilot_defect_hf import (
    H_EXPONENTS,
    HE_EXPONENTS,
    basis_for,
    integrals,
    proton_chain,
    uhf,
)

PROTON_MASS = 1836.15267343
SIZES = (2, 4, 6)
SPACINGS = (2.0, 4.0, 8.0)
WIDTHS = (0.08, 0.16, 0.32)


def basis_at(protons):
    basis = [(center, exponent) for center in protons for exponent in H_EXPONENTS]
    basis.extend((0.0, exponent) for exponent in HE_EXPONENTS)
    return basis


def mobile_energy(protons, electrons, width, doped, seed):
    basis = basis_at(protons)
    nuclei = [(1, center, width) for center in protons]
    if doped:
        nuclei.append((2, 0.0, 0.0))
    h, g, nuclear_repulsion, rank, smallest_overlap = integrals(basis, nuclei)
    electronic, iterations, restart = uhf(h, g, nuclear_repulsion, electrons, seed=seed)
    nuclear_kinetic = len(protons) * 3 / (4 * PROTON_MASS * width**2)
    return (
        electronic + nuclear_kinetic,
        nuclear_kinetic,
        rank,
        smallest_overlap,
        iterations,
        restart,
    )


def main():
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow([
        "M", "spacing", "width", "pure_mobile_hf", "doped_mobile_hf",
        "helium_central_hf", "helium_ghost_hf", "nuclear_kinetic",
        "defect_trial_raw", "defect_trial_counterpoise", "pure_rank", "doped_rank",
        "he_ghost_rank", "smallest_overlap", "pure_iters", "doped_iters",
        "pure_restart", "doped_restart",
    ])
    he_basis, _ = basis_for((), True)
    he_h, he_g, he_nuclear, _, _ = integrals(he_basis, ((2, 0.0, 0.0),))
    helium_central, _, _ = uhf(he_h, he_g, he_nuclear, 2, seed=2026)

    for m, spacing in product(SIZES, SPACINGS):
        protons = proton_chain(m, spacing)
        basis = basis_at(protons)
        he_h, he_g, he_nuclear, he_rank, he_overlap = integrals(
            basis, ((2, 0.0, 0.0),)
        )
        helium_ghost, _, _ = uhf(he_h, he_g, he_nuclear, 2, seed=2026 + m)
        for width in WIDTHS:
            pure = mobile_energy(protons, m, width, False, seed=2026 + m)
            doped = mobile_energy(protons, m + 2, width, True, seed=4026 + m)
            writer.writerow([
                m, f"{spacing:.6f}", f"{width:.6f}",
                f"{pure[0]:.12f}", f"{doped[0]:.12f}",
                f"{helium_central:.12f}", f"{helium_ghost:.12f}",
                f"{pure[1]:.12f}",
                f"{pure[0] + helium_central - doped[0]:.12f}",
                f"{pure[0] + helium_ghost - doped[0]:.12f}",
                pure[2], doped[2], he_rank, f"{min(pure[3], doped[3], he_overlap):.4e}",
                pure[4], doped[4], pure[5], doped[5],
            ])


if __name__ == "__main__":
    main()
```

### `pilot_mobile_defect_hf_multiseed.py`

```python
"""Seed-sensitivity spot check for the mobile-proton Hartree-Fock pilot."""

import csv
import sys

from pilot_defect_hf import integrals, proton_chain, uhf
from pilot_mobile_defect_hf import basis_at, mobile_energy


def main():
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow([
        "M", "spacing", "width", "seed_pure", "seed_doped", "pure_mobile_hf",
        "doped_mobile_hf", "helium_ghost_hf", "defect_trial_counterpoise",
    ])
    he_seeds = (101, 202, 303, 404, 505)
    for m in (2, 4, 6):
        protons = proton_chain(m, 8.0)
        basis = basis_at(protons)
        h, g, nuclear, _, _ = integrals(basis, ((2, 0.0, 0.0),))
        helium_ghost = uhf(h, g, nuclear, 2, seed=2026 + m)[0]
        for seed in he_seeds:
            pure = mobile_energy(protons, m, 0.16, False, seed)[0]
            doped = mobile_energy(protons, m + 2, 0.16, True, seed + 1000)[0]
            defect = pure + helium_ghost - doped
            writer.writerow([
                m, "8.000000", "0.160000", seed, seed + 1000,
                f"{pure:.12f}", f"{doped:.12f}", f"{helium_ghost:.12f}",
                f"{defect:.12f}",
            ])


if __name__ == "__main__":
    main()
```
