# Field-Energy Coercivity for Charge-Two Insertion

## A program for mobile hydrogen based on radial response and neutral blocks

**Working manuscript — exploratory.** The article reorganizes existing reductions, proves several field and confined-block estimates, and develops candidate proof routes. It proves centered response bounds for confined Coulomb blocks, a uniform active-gap and susceptibility bound for a dilute two-level chain, and a uniform gap and susceptibility theorem for a one-dimensional chain of fixed-center, finite-dimensional neutral blocks. For the latter class, a separate centered energy-response bound includes the exact Coulomb interaction between blocks. A collective cutoff-dipole estimate also controls entangled states when host blocks do not interact with one another. A product-state gap estimate gives length-uniform susceptibility for square-summable localized fields with finite dipole second moments, while uniform fields produce linear growth; the interacting mobile Coulomb chain remains open. A further conditional lemma proves uniform response from a pathwise low-energy spectral-weight bound, without a global gap; a finite-dimensional counterexample shows that this bound does not follow from the TRK sum rule and bounded probes alone. A proton-packet comparison reduces the charge-\(2\)-to-\(3\) energy step to a localized electron Coulomb moment; the required uniform local-density estimate is not proved. A confined two-block perturbation theorem also gives a response bound when every charge-transfer channel has a positive gap and the full interblock perturbation is small in operator norm. For HeH, the fixed-nuclei collision barrier is established, but the finite-mass derivative estimates and exact-curve intermediate criterion remain conditional; a repulsion-retaining Birman--Schwinger estimate gives \(\kappa\simeq0.586\) only for the reported rational BO fit. For finite-dimensional dipolar blocks, the first derivative of the connected covariance has a block-count-uniform operator bound. In the two-level dipolar model, the exact second- and third-order coefficients have uniform squared-row bounds under the established dipolar matrix estimates; the higher-order Taylor remainder is not controlled uniformly. For mobile-source deletion, conditioning on nuclear coordinates and Lieb--Thirring improve the near-minimizer residual lower bound to \(-C_mN^{2/3}\); an exact Coulomb reorganization isolates the remaining collective screening term, whose required bound is open. A shrinking-shell trial rules out assuming a quadratic penalty based only on sharp local charge; balancing shell field and kinetic scales suggests a \(k^{9/5}\) trial scale, but no matching lower bound is proved. Additional conditional results include a parity-based permanent-field bound for inversion-symmetric neutral blocks, a gap-plus-covariance response theorem, and charged-defect extensions for independent mobile atoms and fixed-center one-dimensional chains. These do not resolve the full Coulomb transfer channels or collective response of the interacting mobile host, and none proves a uniform charge-two insertion bound.

## Abstract

Consider \(M\) mobile protons and \(M+2\) antisymmetric electrons, and insert a charge-two point source without changing the electron count. A size-uniform upper bound on the relaxed spectral gain is open; a single uniform comparison between source charges \(2\) and \(3\) would suffice, but is not established. A connected-cluster response estimate, a charge-three ionization route, and a proton-packet comparison reducing the charge step to a localized electron Coulomb moment are formulated; the uniform local-density input remains open. Exact one-electron deletion plus fixed-nuclei stability gives a uniform \(O(k)\) lower comparison for adding any fixed \(k\) electrons to the mobile host, and extends to a canonical envelope for the full mobile source Hamiltonian. Separately, a Thomas--Fermi comparison bounds the host screening offset of a distinguished positive source under the standard TF mass estimate. Neither result supplies the conditional quantum comparison needed to prove the insertion bound. Existing work reduces the question to a relative neutral-defect energy and gives short-range stability, a signed endpoint criterion, and localized field-energy comparisons. A new cavity lemma proves that the interaction of a neutral localized core with any separated exterior field can be paid by a fixed fraction of the field energy in the empty cavity, with a constant independent of the number and correlations of exterior charges. It reduces one neutral-sector route to a uniform spectral bound on the host's field energy in a cavity; the cavity-sector localization and that spectral bound remain open. We replace pointwise control of the excess enclosed charge by control of the electrostatic field energy of its radial mean. A source-centered overlap refinement adds a quadratic charge penalty and controls only the outer radial scales. Fermionic Lieb--Thirring estimates also pay the singular radial core and the microscopic part of the smoothed potential by localized kinetic energy plus scale-dependent constants; they do not supply a uniform kinetic bound on minimizing sequences. A separate shrinking-shell trial shows why a quadratic penalty based only on sharp local charge cannot be assumed; the balance of shell field and fermionic kinetic scales suggests a \(k^{9/5}\) trial energy, not a proved lower bound. A neutral Thomas--Fermi comparison gives uniform screening for fixed nuclei, but transfer to the quantum state reduces to a singular weighted density error; that error is unbounded on general states with \(O(N)\) energy excess and remains open for exact ground states. Conditional on a recent, unrefereed sharp-ionization preprint, a sectorwise helium comparison yields a local core inequality without an occupation factor, with explicit field-coercivity constant (114); it does not pay the full core--host interaction. Exact electron-deletion identities isolate a helium fragment and a Coulomb cross term, but the canonical random deletion fails for arbitrary states and the proposed universal bound on the adaptive cross term is false without kinetic control. For the mobile-source problem, a second exact random-deletion identity reduces the spectral-bottom comparison to a low-energy residual bound. Conditioning on nuclear coordinates and Lieb--Thirring improve the near-minimizer residual lower bound to \(-C_mN^{2/3}\), while an exact Coulomb reorganization isolates a stronger collective screening estimate that remains open; thus no uniform \(O(1)\) bound follows. For separated charge distributions, an optimized field-space estimate has angle \(O((L/R)^{3/8})\); after removing the core monopole, the neutral multipole error decays as \(O((L/R)^3)\) in energy. A source-field estimate closes the centered response bound for two confined neutral blocks with their full Coulomb interaction. A separate confined two-block perturbation argument gives a uniform susceptibility only when the full charge-sector gap is positive and the interblock perturbation is small in operator norm; this does not establish those conditions for the unconfined HeH pair. For HeH, a fixed-nuclei collision barrier is available, and a repulsion-retaining Birman--Schwinger test gives \(\kappa\simeq0.586\) on the reported rational BO fit, but no certified error connects that fit to the exact curve; finite-mass nonadiabatic estimates also remain conditional. For independent product blocks, finite dipole second moments give a length-uniform susceptibility under a localized square-summable field, whereas a uniform field has linear response growth; this does not extend to an interacting Coulomb host. A discrete high-temperature path expansion proves a uniform active gap and susceptibility for a dilute one-dimensional ferromagnetic two-level dipole chain, without implying a full odd-sector gap. Teufel's finite-dimensional block stability theorem and Wang--Hazzard correlation decay yield a centered energy-response bound for a one-dimensional chain of fixed-center, finite-dimensional neutral blocks with exact Coulomb interactions. Conditional extensions give a parity-based permanent-field bound in inversion-symmetric neutral-block sectors, a gap-plus-covariance response theorem, and charged-defect estimates for independent mobile atoms and fixed-center one-dimensional chains. A fixed-nuclei coherent-state trial and exact-particle-number rounding give a quantum--TF upper comparison, while the standard Lieb--Thirring coefficient leaves an explicit kinetic deficit in the lower comparison. For mobile protons, a Voronoi interface bound controls source proximity and proton collisions, and a relative form estimate absorbs the exterior charge perturbation. Configurationwise capacity bounds give a quadratic field cost for central occupation, and a hard-sector comparison reduces the remaining core estimate to an exterior insertion spectral bound; the IMS cost and that uniform bound remain open. These remain partial or model results; the full Coulomb host response and charge-two problem are not solved.

For a fixed source of arbitrary charge \(Z\), a new local form estimate gives \(H_Z^{(k)}\ge \frac12 X_{Z,k}+\frac14T_k-C_{Z,R,h}\) for every electron number \(k\) confined to a fixed ball; its proof uses only the Coulomb-field identity, fermionic Lieb--Thirring, and finite-volume kinetic coercivity, not a sharp ionization theorem. This does not yet pay the full mobile core--host interaction: the exterior must still pay its field increment relative to its own ground-state reference, and the needed multipole fluctuation estimate remains open.

**Keywords:** Coulomb systems; charge-two insertion; radial charge response; electrostatic field energy; mobile nuclei; polarization

## 1. Problem and established reductions

Work in atomic units. Let \(D_M\) be the spectral bottom of the pure hydrogen system with \(M\) mobile protons and \(M+2\) electrons. Let \(B_M(m)\) be the bottom after adding one mobile nucleus of charge \(+2\) and mass \(m>0\), at the same electron count. Define

$$
S_2(M,m)=D_M-B_M(m)\ge0.
\tag{1}
$$

Write \(B_M^{\rm fix}\) for the corresponding bottom with a fixed charge-two source at the origin. For each fixed \(M\), the mobile bottom converges to the fixed-source bottom as \(m\to\infty\). In the source frame, finite source mass adds a nonnegative recoil form. Thus a uniform fixed-source bound implies a uniform mobile-source bound, while a bound uniform over all \(m>0\) passes to the fixed-source limit.

The higher-charge comparison already gives \(S_2=O(L^{6/11})\), with \(L=M+1\), uniformly in the source mass. It does not imply a size-independent bound. In the neutral-product exchange estimate, the favorable weight is the charge carried by nuclei satisfying the exchange hypotheses. In pure hydrogen only the inserted charge-two source qualifies, so this estimate leaves a factor growing with \(M\).

There is a sharper exact reduction. Let \(A_M\) be the neutral hydrogen bottom with \(M\) protons and \(M\) electrons, and let \(E_{\rm He}(m)\) be the two-electron bottom of an isolated charge-two nucleus. Set

$$
a_M=A_M-D_M,\qquad
b_M(m)=A_M+E_{\rm He}(m)-B_M(m).
\tag{2}
$$

The established deletion estimate gives \(0\le a_M\le 6b_{\rm H}\), separation gives \(b_M(m)\ge0\), and

$$
S_2(M,m)=-E_{\rm He}(m)+b_M(m)-a_M.
\tag{3}
$$

Since the isolated helium energy is uniformly bounded in \(m\), uniform insertion is equivalent to

$$
\sup_{M,m} b_M(m)<\infty.
\tag{4}
$$

The problem is therefore a relative-energy problem: can the relaxation of a neutral charge-two defect release an amount growing with the size of the correlated hydrogen host? A source-centered ball-count refinement gives a quadratic penalty for charge outside a neutralization window; it controls the larger radial scales of the insertion observable, but not the singular core or the correlated microscopic field of the exterior.

## 2. A radial response bound

### 2.1 Interpolation in source charge

For fixed \(M\), keep the \(M\) protons and \(M+2\) electrons and define

$$
H_M(\lambda)=H_M(0)+\lambda W,\qquad
W=\sum_{j=1}^{M}\frac1{|R_j|}
-\sum_{i=1}^{M+2}\frac1{|x_i|},\qquad
E_M(\lambda)=\inf\sigma H_M(\lambda),
\quad 0\le\lambda\le2.
\tag{5}
$$

Here \(E_M(0)=D_M\) and \(E_M(2)=B_M^{\rm fix}\). For each fixed system, Coulomb form bounds make \(E_M\) finite and locally absolutely continuous; as an infimum of affine form expectations it is concave. Hence, whenever the one-sided endpoint derivative is finite,

$$
S_2(M,\infty)
=E_M(0)-E_M(2)
\le -2E'_{M,-}(2).
\tag{6}
$$

Indeed, concavity makes the derivative nonincreasing, so \(E'_M(\lambda)\ge E'_{M,-}(2)\) for almost every \(\lambda<2\). The derivative is a signed source response. At points where the spectral bottom is differentiable and represented by a ground state,

$$
-E'_M(2)=
\left\langle \sum_i\frac1{|x_i|}-\sum_j\frac1{|R_j|}\right\rangle.
\tag{7}
$$

At a nondifferentiable endpoint or a dissociation threshold, (7) must be interpreted using the appropriate one-sided subgradient and limiting minimizing states. No uniformity in \(M\) follows from concavity alone.

### 2.2 Enclosed charge and its field energy

For a normalized fixed-source trial state \(\Psi\), let \(\rho_e\) and \(\rho_p\) be its one-body electron and proton number densities. Define the expected enclosed charge excess

$$
Q_M(r)=\int_{B_r}\bigl(\rho_e(x)-\rho_p(x)\bigr)\,dx,
\qquad Q_M(\infty)=2,
\qquad F_M(r)=2-Q_M(r).
\tag{8}
$$

The total system, including the source, is neutral; \(F_M(r)\) is the enclosed charge including the \(+2\) source. The layer-cake representation of \(1/r\) gives, when the endpoint response is represented by these densities,

$$
-E'_{M,-}(2)=\int_0^\infty \frac{Q_M(r)}{r^2}\,dr.
\tag{9}
$$

For \(R>0\), set

$$
\mathcal D_M(R)=\frac12\int_R^\infty\frac{F_M(r)^2}{r^2}\,dr,
\qquad
I_{\rm core}(R)=\int_0^R\frac{[Q_M(r)]_+}{r^2}\,dr.
\tag{10}
$$

The quantity \(\mathcal D_M(R)\) has a direct electrostatic interpretation. Let

$$
d\nu_M(x)=2\delta_0+\rho_p(x)\,dx-\rho_e(x)\,dx
$$

and take its spherical average about the source. Its radial field is \(F_M(r)/r^2\), so

$$
\mathcal D_M(R)
=\frac1{8\pi}\int_{|x|>R}|\mathcal E_M(x)|^2\,dx.
\tag{11}
$$

This is the Coulomb field energy of the **spherically averaged mean charge**. It is not, in general, the expectation of the configuration-wise electrostatic field energy, and it is not bounded by stability of matter without an additional comparison.

Since \(Q_M(r)=2-F_M(r)\), Cauchy–Schwarz gives

$$
\int_R^\infty\frac{[Q_M(r)]_+}{r^2}\,dr
\le \frac2R+\sqrt{\frac{2\mathcal D_M(R)}R}.
\tag{12}
$$

Combining (6), (9), and (12) yields the conditional endpoint estimate

$$
S_2(M,\infty)
\le 2I_{\rm core}(R)+\frac4R
+2\sqrt{\frac{2\mathcal D_M(R)}R}.
\tag{13}
$$

Thus a uniform bound on \(I_{\rm core}(R)\) and on \(\mathcal D_M(R)\), at one fixed \(R>0\), would prove the desired result. The reduction weakens a pointwise charge-count target to an integrated field-energy target, but both uniform estimates remain open.

**Endpoint qualification.** Formula (13) is rigorous when the left derivative in (6) is represented by a limiting endpoint state for which (9) holds and the integrals are finite. A general proof must establish this representation at spectral thresholds, or formulate (13) directly using endpoint subgradients and minimizing sequences.

### 2.3 A monopole-only bound for the source interaction

For the mobile-source Hamiltonian, let \(R_0\) be the charge-two source position and define the source-relative mean densities
\[
\rho_e^{\rm rel}(y)=
\left\langle\sum_{i=1}^{M+2}\delta\bigl(y-(x_i-R_0)\bigr)\right\rangle_\Psi,
\qquad
\rho_p^{\rm rel}(y)=
\left\langle\sum_{a=1}^{M}\delta\bigl(y-(R_a-R_0)\bigr)\right\rangle_\Psi.
\]
The interaction per unit source charge is \(U=V_{0p}-V_{0e}\); the physical source contributes \(2U\) to the Hamiltonian, but the charge measure for \(U\) is \(\rho_p^{\rm rel}-\rho_e^{\rm rel}\), with no factor \(2\). Put
\[
Q^{\rm rel}(r)=\int_{B_r}(\rho_p^{\rm rel}-\rho_e^{\rm rel}),\qquad
Q^{\rm rel}(\infty)=-2,\qquad
F^{\rm rel}(r)=2+Q^{\rm rel}(r).
\]
Applying \(s^{-1}=\int_s^\infty r^{-2}\,dr\) to each source interaction gives the exact radial identity and its split at any fixed \(R>0\):
\[
\boxed{
\langle U\rangle_\Psi
=\int_0^\infty\frac{Q^{\rm rel}(r)}{r^2}\,dr
=-\frac2R+\int_0^R\frac{Q^{\rm rel}(r)}{r^2}\,dr
+\int_R^\infty\frac{F^{\rm rel}(r)}{r^2}\,dr.
}
\tag{358}
\]
Define the local electron moment and the exterior monopole-field energy by
\[
L_R^{\rm rel}=\int_{B_R}(\rho_e^{\rm rel})^{5/3},\qquad
\mathfrak F_R^{\rm rel}=\int_R^\infty\frac{|F^{\rm rel}(r)|^2}{r^2}\,dr.
\]
For \(r\le R\), Hölder gives
\[
\int_{B_r}\rho_e^{\rm rel}
\le C r^{6/5}(L_R^{\rm rel})^{3/5}.
\]
Conditioning on all nuclear coordinates preserves electronic antisymmetry; Lieb--Thirring in each nuclear fiber, followed by Jensen's inequality over those fibers, gives \(L_R^{\rm rel}\le C\langle T_e\rangle_\Psi\). The available near-minimizer estimate (180) yields only \(O(N)\), not the uniform \(O(1)\) bound needed in (359).
Since \(Q^{\rm rel}(r)\ge-\int_{B_r}\rho_e^{\rm rel}\), integration against \(r^{-2}\) bounds the interior contribution below by \(-C R^{1/5}(L_R^{\rm rel})^{3/5}\). Cauchy--Schwarz bounds the exterior term in (358) in absolute value by \((\mathfrak F_R^{\rm rel}/R)^{1/2}\). Thus
\[
\boxed{
\langle U\rangle_\Psi
\ge-\frac2R-C R^{1/5}(L_R^{\rm rel})^{3/5}
-\sqrt{\frac{\mathfrak F_R^{\rm rel}}{R}}.
}
\tag{359}
\]
Here \(\mathfrak F_R^{\rm rel}\) is twice the field energy of the spherically averaged mean charge outside \(B_R\); it is not the expected full microscopic field energy. Uniform \(O(1)\) bounds on \(L_R^{\rm rel}\) and \(\mathfrak F_R^{\rm rel}\), for one fixed \(R\), would imply \(\langle U\rangle\ge-C_m\) and hence (186), since \(M=N-2\). Neither bound follows from the extensive kinetic estimate or ordinary stability.

The normalization of a proposed coercivity must also match the energy being used. For actual \(\varepsilon_M\)-minimizers, a sufficient target would be \(L_R^{\rm rel}+\mathfrak F_R^{\rm rel}\le C_{m,R}+C_{m,R}N\varepsilon_M\); choosing \(\varepsilon_M\le N^{-1}\) would make the right side uniform. If the target is instead written using the residual \(\mathcal R_M\) in (184), its electronic kinetic coefficient is \(2/N\); an \(N\)-scaled residual bound is therefore the relevant scale, and one must separately prove that the physical near-minimizers satisfy the required residual hypothesis. The attached argument does not establish that identification, nor the coercivity itself.

## 3. The relative coercivity target

The most useful stronger target is an energy inequality that pays for the radial field rather than estimating it after the fact. Let \(\mathcal E_M[\Psi]\) denote the fixed-source product energy of a normalized near-minimizer, and define \(\mathcal D_M[\Psi]\) from its expected densities as in (10). A sufficient estimate would be

$$
\mathcal E_M[\Psi]\ge
A_M+E_{\rm He}^{\rm fix}
+c\,\mathcal D_M[\Psi]-C,
\qquad c>0,
\tag{14}
$$

with \(C,c\) independent of \(M\), uniformly on sufficiently accurate minimizing sequences. Define \(b_M^{\rm fix}=A_M+E_{\rm He}^{\rm fix}-B_M^{\rm fix}\). Since \(\mathcal E_M[\Psi]\le B_M^{\rm fix}+\varepsilon\), (14) would imply

$$
b_M^{\rm fix}+c\,\mathcal D_M[\Psi]\le C+\varepsilon.
\tag{15}
$$

In particular, it would bound the neutral-defect energy and the exterior mean-field energy simultaneously. Estimate (14) is a proposed coercivity statement, not a consequence of the existing short-range theorem.

### 3.1 A sectorwise version

The short-range analysis already localizes near-minimizers into sectors \(A\). Let \(p_A,e_A\) be the removed proton and electron counts. Replacing up to two removed electrons by a fixed radial core with

$$
k_A=\min\{2,\max\{0,e_A-p_A\}\}
\tag{16}
$$

cancels the interior residual monopole whenever \(e_A-p_A\in\{0,1,2\}\). The interior Coulomb self-field controls the remaining monopole and dipole moments. It does not control the signed cross term with the exterior: completing a square introduces an exterior field energy that is not measured relative to the exterior spectral bottom.

For normalized conditional sector states \(\psi_A=U_A/\|U_A\|\), let \(p_A^{\rm prob}=\|U_A\|^2\), and let \(F_A(r)\) be the conditional radial enclosed charge including the source and chosen core. The mean profile is

$$
F_M(r)=\sum_A p_A^{\rm prob}F_A(r).
\tag{17}
$$

Convexity of the square yields

$$
\mathcal D_M(R)
\le \sum_A p_A^{\rm prob}\,
\frac12\int_R^\infty\frac{F_A(r)^2}{r^2}\,dr.
\tag{18}
$$

This points to a relative exterior inequality of the form

For precision, let \(H^0_{{\rm ext},A}\) be the interacting exterior Hamiltonian in sector \(A\) with the defect-to-exterior coupling removed, and let \(E^0_{{\rm ext},A}=\inf\sigma H^0_{{\rm ext},A}\). Write

$$
\mathcal R_A(\psi_A)=
\left\langle\psi_A,
\bigl(H^0_{{\rm ext},A}-E^0_{{\rm ext},A}
+W_{{\rm defect-ext},A}+W_{{\rm collar},A}\bigr)\psi_A
\right\rangle .
$$

Thus \(\mathcal R_A\) is a **net response energy**, including the signed defect interaction and collar terms; it is not the nonnegative excitation energy of the bare exterior. Replacing it by only \(\langle H^0_{{\rm ext},A}-E^0_{{\rm ext},A}\rangle\) would make the proposed lower bound below automatic and would leave the cross term uncontrolled. The candidate inequality is

$$
\sum_A p_A^{\rm prob}\bigg[
\mathcal R_A(\psi_A)+c\mathcal D_A(R)
\bigg]
\ge
-C(1+R)^p\bigl(1+\langle N_e(B_{4R})+N_p(B_{4R})\rangle\bigr).
\tag{19}
$$

A version in terms of the same net response energy and a linear field term can also suffice:

$$
\mathcal R_{\rm ext}
\ge c\sum_{k\ge0}\int_{2^kR}^{2^{k+1}R}
\frac{F(r)^2}{r^2}\,dr
-C\sum_{k\ge0}\int_{2^kR}^{2^{k+1}R}
\frac{|F(r)|}{r^2}\,dr-C_0.
\tag{20}
$$

Cauchy–Schwarz bounds the linear term by a constant times \(\sqrt{\mathcal D}\); completing the square then leaves a positive multiple of \(\mathcal D\) minus a constant. Jensen's inequality in (18) transfers conditional control to the radial mean.

The crucial missing step is deriving (19) or (20) for the mobile Coulomb system while retaining the signed collar interaction and the exterior correlations. The existence of the sector decomposition does not itself imply either inequality. Existing short-range stability controls nearest-proton repulsion and an extensive occupation moment; it does not yet provide uniform control of \(I_{\rm core}(R)\) or of the relative exterior energy.

### 3.2 Shrinking-shell scale and a revised charge-coercivity target

A sharp-sector penalty quadratic in the net charge cannot be assumed without a separation condition. Electrons can be placed just inside a sphere and compensating protons just outside it, in layers whose width decreases with the charge. For a shell of radius \(R\) and width \(\ell\), the shell volume is of order \(R^2\ell\). A radial mean-field profile carrying charge \(k\) across this shell has field-energy scale
\[
E_{\rm field}\sim \frac{k^2\ell}{R^2}.
\]
Filling fermionic modes in the shell gives the Lieb--Thirring kinetic scale
\[
T_{\rm LT}\sim \frac{k^{5/3}}{(R^2\ell)^{2/3}},
\]
while transverse localization contributes \(T_{\rm rad}\sim k\ell^{-2}\). Balancing the first two scales gives
\[
\ell_*\sim R^{2/5}k^{-1/5},\qquad
E_{\rm field}\sim T_{\rm LT}\sim R^{-8/5}k^{9/5},\qquad
T_{\rm rad}\sim R^{-4/5}k^{7/5}.
\]
For a roughly uniform shell density, the Lieb--Oxford correction has the same lower-order scale \(R^{-4/5}k^{7/5}\). These are variational scaling estimates, consistent with the shrinking-shell trial; they do not prove a lower bound of order \(k^{9/5}\), its optimality, or any uniform bound on the ground-state radial response. Here \(K_R=N_e(B_R)-N_p(B_R)\), and \(\mathcal E_R(k)\) denotes the infimum of the fixed-source Coulomb quadratic form at fixed particle numbers over states supported on configurations with \(K_R=k\). For this natural sharp-sector definition, the claim
\[
\mathcal E_R(k)-\mathcal E_R(0)\ge c_R k^2-C_R|k|-C_R
\]
is not valid without additional hypotheses preventing charge compensation across a shrinking boundary layer. This failure does not contradict (186), which concerns the actual near-minimizing state rather than every vector in a sharp local-charge sector.

The obstruction can be seen along a sequence \(k=n\), \(M=n-2\), \(N=n\): place the electrons in a layer just inside \(r=R\) and the protons in a disjoint layer just outside it, filling angular modes and using complete multiplets. The layer mode count gives
\[
T_{\rm trial}\le C_R\left(\frac{n^{5/3}}{(R^2\ell)^{2/3}}+\frac{n}{\ell^2}\right).
\]
For radial trial densities, the Coulomb energy with the fixed \(+2\) source, with its point self-energy omitted, is
\[
V_{\rm H}=\int_0^\infty\frac{\frac12Q_n(r)^2-2Q_n(r)}{r^2}\,dr.
\]
Here \(Q_n=0\) before the layers, rises from \(0\) to \(n\) across the inner electron layer, falls from \(n\) to \(2\) across the outer proton layer, and equals \(2\) outside; the last region contributes a nonpositive tail. Removing the positive same-species self terms only lowers the trial potential energy, so its positive contribution is at most \(C_R n^2\ell\). Taking \(\ell=R^{2/5}n^{-1/5}\) yields a trial energy at most \(C_R n^{9/5}\). Stability gives \(\mathcal E_R(0)\ge-C_R n\), hence \(\mathcal E_R(n)-\mathcal E_R(0)\le C_R n^{9/5}\). This contradicts a uniform positive quadratic lower bound for these natural sharp sectors. The construction is a counterexample to that sectorwise claim, not to the insertion estimate or to a statement restricted to ground states.

The corresponding form inequality for a smoothed charge observable is only a research target. With
\[
\mathcal K_{R,\ell}=
\sum_i\chi_{R,\ell}(x_i)-\sum_a\chi_{R,\ell}(R_a),
\]
one might seek a lower bound whose leading positive term is \(aR^{-8/5}|\mathcal K_{R,\ell}|^{9/5}\), with corrections of order \(R^{-4/5}|\mathcal K_{R,\ell}|^{7/5}\), plus an explicitly controlled neutral reference energy and boundary error. No such inequality is established here: the neutral reference and error form must be defined on the same form domain, and \(\mathcal K_{R,\ell}\) does not commute with the kinetic Hamiltonian. A configuration-space IMS localization is required, with its cost of order \(\ell^{-2}\langle N_{\rm shell}\rangle\) controlled rather than discarded.

If such a form estimate were proved, and if the near-ground-state comparison energy and the expectation of the boundary error were uniformly \(O(1)\), absorbing the lower power into the leading term would suggest a moment bound \(\langle|\mathcal K_{R,\ell}|^{9/5}\rangle\le C(R)\). This implication is conditional on those energy and error bounds; it does not follow from the proposed scaling alone. One would then still need to relate smoothed charges at a sequence of radii to \(Q_M(r)\), and sum the resulting estimates to control both radial quantities in (13).

There is a further correlation obstacle. The Lieb--Oxford inequality [LO] controls the indirect part of repulsive Coulomb energy, but it does not by itself control the attractive electron--proton correlation in a signed, multicomponent charge layer. Applying it directly to the signed density would be unjustified. The needed result is a multicomponent local stability estimate that combines fermionic kinetic energy, same-species repulsion, attractive cross-correlations, and the signed interactions with the interior and exterior, while controlling the IMS boundary term. Even a resulting moment bound for \(\mathcal K_{R,\ell}\) would have to be related to \(Q_M(r)\) and summed over radial scales to obtain the uniform \(I_{\rm core}(R)\) and \(\mathcal D_M(R)\) required by (13). Thus the \(k^{9/5}\) balance is a concrete scale for investigation, not a closure of the radial route or of (186).

### 3.3 Thomas--Fermi screening and the state-specific quantum error

For fixed nuclear positions \(R_a\ne0\), let
\[
\nu_M=2\delta_0+\sum_{a=1}^M\delta_{R_a}
\]
and let \(\rho_M^{\rm TF}\) minimize the neutral Thomas--Fermi functional at electron number \(M+2\), with the standard Euler--Lagrange characterization for neutral TF matter [LS1]. Write
\[
W_M^{\rm TF}=|\cdot|^{-1}*(\nu_M-\rho_M^{\rm TF}),\qquad
\rho_M^{\rm TF}=k(W_M^{\rm TF})_+^{3/2},\qquad
-\Delta W_M^{\rm TF}=4\pi(\nu_M-\rho_M^{\rm TF}),
\]
where \(k=(5c_{\rm TF}/3)^{-3/2}\). For the neutral single-center TF atom of charge \(2\), denote the corresponding quantities by \(W_2^{\rm TF}\) and \(\rho_2^{\rm TF}\). Setting \(u=W_M^{\rm TF}-W_2^{\rm TF}\) and taking the difference of the TF equations gives, weakly,
\[
-\Delta u+4\pi k\,a(x)u
=4\pi\sum_{a=1}^M\delta_{R_a},
\qquad
a(x)=\frac{(W_M^{\rm TF})_+^{3/2}-(W_2^{\rm TF})_+^{3/2}}
{W_M^{\rm TF}-W_2^{\rm TF}}\ge0,
\]
with the derivative value used when the denominator vanishes. The central \(2/|x|\) singularities cancel, and \(u\to0\) at infinity. The weak maximum principle for \(-\Delta+4\pi k a(x)\) therefore gives \(u\ge0\). Taking the regular limit at the origin cancels the common singularity and yields
\[
\int\frac{\rho_M^{\rm TF}(x)}{|x|}\,dx
-\sum_{a=1}^M\frac1{|R_a|}
\le \int\frac{\rho_2^{\rm TF}(x)}{|x|}\,dx.
\]
Since \(0\le W_2^{\rm TF}(x)\le2/|x|\), the TF equation and \(\int\rho_2^{\rm TF}=2\) imply
\[
\int\frac{\rho_2^{\rm TF}(x)}{|x|}\,dx
\le 8\pi k\,2^{3/2}+2.
\]
For the spin-two constant \(k=2^{3/2}/(3\pi^2)\), this gives the explicit, non-optimal bound \(C_{\rm TF}=2+64/(3\pi)\). Thus the total TF screening difference is uniformly bounded for arbitrary fixed positions of the other nuclei. This is a Thomas--Fermi result, not yet a quantum estimate.

For a conditional quantum density \(\rho_M^Q(\cdot\mid\mathcal R)\) at the same nuclear configuration, the exact decomposition is
\[
\int\frac{\rho_M^Q(x\mid\mathcal R)}{|x|}\,dx-\sum_a\frac1{|R_a|}
=
\left(\int\frac{\rho_M^{\rm TF}(x\mid\mathcal R)}{|x|}\,dx-\sum_a\frac1{|R_a|}\right)
+\int\frac{\rho_M^Q(x\mid\mathcal R)-\rho_M^{\rm TF}(x\mid\mathcal R)}{|x|}\,dx.
\]
Consequently, a uniform upper bound \(C_Q\) on the expected last term for the relevant ground states would imply
\[
\langle V_{0e}-V_{0p}\rangle\le C_{\rm TF}+C_Q.
\]
Because \(V_{0e}\) and \(V_{0p}\) are total interactions, this \(O(1)\) bound is sufficient for (186). However, the proposed comparison estimate for all states with only \(O(N)\) energy excess is false. To see the limitation, place two central electrons in disjoint orbitals \(h\) and \(\phi_\delta(x)=\delta^{-3/2}\phi(x/\delta)\), with \(h\) in a fixed annulus and \(\phi\) smooth and supported near the origin. Put the remaining \(M\) electrons and mobile protons into separated neutral packets with identical densities, centered at \(a_j=L2^je_1\). Antisymmetrization is compatible with the disjoint supports. The singular orbital contributes
\[
\int\frac{|\phi_\delta(x)|^2}{|x|}\,dx=\frac{a_\phi}{\delta},
\qquad
a_\phi=\int\frac{|\phi(y)|^2}{|y|}\,dy>0,
\]
whereas the other source terms and the TF proton sum are uniformly bounded. Thus the expected quantum--TF correction is at least \(a_\phi/\delta-C\). The trial energy is at most \(C(M+\delta^{-2})\): the localized electron costs \(O(\delta^{-2})\), each neutral packet has bounded internal energy, and mean cross interactions cancel. Taking \(\delta=N^{-1/2}\) gives energy excess \(O(N)\) by stability but a correction of order \(\sqrt N\). This rules out the uniform comparison for that broad near-minimizer class; it is not a counterexample for the exact ground state.

For a ground-state-specific route, Lieb--Thirring and Hölder would give the local implication
\[
\int_{B_{R_*}}\frac{\rho_Q(x)}{|x|}\,dx
\le C R_*^{1/5}T_{e,\mathrm{loc}}^{3/5},
\]
for a suitably localized electronic kinetic energy \(T_{e,\mathrm{loc}}\). A uniform bound on its expectation would control the singular core contribution, but it is not supplied by global stability. The needed next step is a ground-state localization identity that retains the signed interactions with protons outside the core and proves local kinetic control; the exterior part of the quantum--TF correction must also be handled. No such estimate, and hence no proof of (66) or (186), is claimed here.

#### Exact-particle-number coherent comparison

The fixed-nuclei comparison can be made with exactly \(n\) electrons in every trial component, rather than by minimizing over particle-number sectors. Let \(\gamma\) be a positive trace-class contraction with integer trace \(n\), finite kinetic energy, and spectral decomposition
\[
\gamma=\sum_j\lambda_j|u_j\rangle\langle u_j|,\qquad
0\le\lambda_j\le1,\qquad \sum_j\lambda_j=n,
\]
where the \(u_j\) are orthonormal spin orbitals. There is a probability distribution on \(n\)-element subsets \(S\) of the orbital indices such that
\[
\mathbb P(j\in S)=\lambda_j,\qquad
\mathbb P(i,j\in S)\le\lambda_i\lambda_j\quad(i\ne j).
\tag{236}
\]
To see this first in finite rank, repeatedly choose two fractional occupations \(\lambda_i,\lambda_j\), and set
\[
a=\min(1-\lambda_i,\lambda_j),\qquad
b=\min(\lambda_i,1-\lambda_j).
\]
Replace \((\lambda_i,\lambda_j)\) by \((\lambda_i+t,\lambda_j-t)\), where \(t=a\) with probability \(b/(a+b)\) and \(t=-b\) with probability \(a/(a+b)\). Then \(\mathbb E t=0\), the sum and the individual expectations are preserved, and at least one occupation reaches \(0\) or \(1\). Moreover,
\[
\mathbb E[(\lambda_i+t)(\lambda_j-t)]
=\lambda_i\lambda_j-\mathbb E[t^2]\le\lambda_i\lambda_j.
\]
Products involving any third occupation keep their conditional expectation. After finitely many steps all occupations are \(0\) or \(1\), since their sum is the integer \(n\); iterating the conditional product relation proves (236).

For countably many nonzero eigenvalues, choose \(K\) so that \(s_K=\sum_{j>K}\lambda_j<1\). Apply the finite construction to \(\lambda_1,\ldots,\lambda_K,s_K\). If the last, tail occupation is selected, replace it by one index \(j>K\), sampled with probability \(\lambda_j/s_K\). This preserves every marginal and the exact particle count. Two tail indices are never selected together, while for a retained index \(i\le K\) and \(j>K\),
\[
\mathbb P(i,j\in S)
=\mathbb P(i\in S,\text{tail selected})\frac{\lambda_j}{s_K}
\le\lambda_i\lambda_j.
\]
The case \(s_K=0\) is immediate. Thus no limiting argument or noninteger-trace truncation is needed.

Let \(\Phi_S=\bigwedge_{j\in S}u_j\) and form the mixture with these probabilities. Its one-particle density matrix is \(\gamma\), and linearity gives \(\mathbb E T(\Phi_S)=\operatorname{Tr}(T\gamma)\). For Coulomb matrix elements \(J_{ij}\) and exchange elements \(K_{ij}\), antisymmetry gives \(J_{ij}-K_{ij}\ge0\), and hence
\[
\mathbb E V_{ee}(\Phi_S)
=\sum_{i<j}\mathbb P(i,j\in S)(J_{ij}-K_{ij})
\le\sum_{i<j}\lambda_i\lambda_jJ_{ij}
\le D(\rho_\gamma,\rho_\gamma).
\tag{237}
\]
For spin orbitals, the nonnegativity follows from
\[
J_{ij}-K_{ij}
=\frac12\iint
\frac{|u_i(x)\otimes u_j(y)-u_j(x)\otimes u_i(y)|^2}{|x-y|}\,dx\,dy\ge0,
\]
with spin variables included in the tensor products. The first inequality in (237) uses (236); the last follows by expanding \(D(\rho_\gamma,\rho_\gamma)=\frac12\sum_{i,j}\lambda_i\lambda_jJ_{ij}\), including its nonnegative diagonal terms. This proves the exact-number rounding lemma for any such \(\gamma\).

Now fix nuclear positions \(\mathbf R=(R_j)_{j=0}^M\), charges \(Z_j>0\), and \(\sum_j Z_j=N\). Write \(V_{\mathbf R}(x)=\sum_jZ_j|x-R_j|^{-1}\), and let \(\rho_{\rm TF}\) minimize
\[
\mathcal F_{\mathbf R}(\rho)
=c_{\rm TF}\int\rho^{5/3}+D(\rho,\rho)
-\int V_{\mathbf R}\rho+U_{nn},
\qquad \rho\ge0,\quad\int\rho=N,
\]
where \(U_{nn}\) is the fixed nuclear repulsion. Choose a real radial \(g_b\in C_c^\infty(B_b)\) with \(\|g_b\|_2=1\), define \(p_F(y)=(3\pi^2\rho_{\rm TF}(y))^{1/3}\), and set
\[
\gamma_b=
\sum_{\sigma=\uparrow,\downarrow}\int dy
\int_{|p|\le p_F(y)}\frac{dp}{(2\pi)^3}
|g_b(\cdot-y)e^{ip\cdot(\cdot)}\sigma\rangle
\langle g_b(\cdot-y)e^{ip\cdot(\cdot)}\sigma|.
\]
The full coherent-state resolution of the identity in each spin sector, with the momentum integral restricted to a subset, gives \(0\le\gamma_b\le1\). Integrating the momentum balls gives
\[
\operatorname{Tr}\gamma_b=N,\qquad
\rho_{\gamma_b}=|g_b|^2*\rho_{\rm TF},\qquad
\operatorname{Tr}\!\left(-\frac{\Delta}{2}\gamma_b\right)
=c_{\rm TF}\int\rho_{\rm TF}^{5/3}+C_gNb^{-2}.
\tag{238}
\]
Indeed, for each spin the full resolution is \(\int dy\,dp\,(2\pi)^{-3}|g_b(\cdot-y)e^{ip\cdot(\cdot)}\rangle\langle g_b(\cdot-y)e^{ip\cdot(\cdot)}|=I\); restricting the momentum region preserves the operator upper bound. The momentum integrals satisfy
\[
2\int_{|p|\le p_F(y)}\frac{dp}{(2\pi)^3}=\rho_{\rm TF}(y),\qquad
2\int_{|p|\le p_F(y)}\frac{|p|^2}{2}\frac{dp}{(2\pi)^3}
=c_{\rm TF}\rho_{\rm TF}(y)^{5/3}.
\]
The remaining kinetic contribution is \(\frac12\|\nabla g_b\|_2^2\int\rho_{\rm TF}=C_gNb^{-2}\). These identities prove (238). Applying the rounding lemma gives a mixture with exactly \(N\) electrons in every component and mean repulsion at most \(D(\rho_{\gamma_b},\rho_{\gamma_b})\).

Because \(|g_b|^2\) is radial, Newton's theorem gives
\[
\mathcal S_b(\mathbf R)
=\sum_j Z_j\int \rho_{\rm TF}(y)
\left[
\frac1{|y-R_j|}
-\left(\frac1{|\cdot|}*|g_b|^2\right)(y-R_j)
\right]dy\ge0,
\tag{239}
\]
and the integrand in each bracket vanishes for \(|y-R_j|\ge b\). Also
\(D(|g_b|^2*\rho_{\rm TF},|g_b|^2*\rho_{\rm TF})
\le D(\rho_{\rm TF},\rho_{\rm TF})\), since the Fourier multiplier of convolution by the probability density \(|g_b|^2\) has modulus at most one. Testing the fixed-nuclei electronic Hamiltonian with the rounded mixture therefore proves
\[
E_Q(\mathbf R)\le
\mathcal F_{\mathbf R}(\rho_{\rm TF})+C_gNb^{-2}
+\mathcal S_b(\mathbf R).
\tag{240}
\]
This is a variational upper bound with the exact total electron number; it does not yet have a uniform error.

There is a convexity remainder at fixed mass. For every \(\rho_Q\ge0\) with \(\int\rho_Q=N\), set \(\delta\rho=\rho_Q-\rho_{\rm TF}\). Pointwise convexity gives
\[
t^{5/3}-s^{5/3}-\frac53s^{2/3}(t-s)
\ge \frac{5c_{\rm TF}}9\frac{(t-s)^2}{(t+s)^{1/3}}
\qquad(t,s\ge0).
\]
In the TF first variation, the Euler--Lagrange residual vanishes where \(\rho_{\rm TF}>0\) and is nonnegative where \(\rho_{\rm TF}=0\). Its pairing with \(\rho_Q-\rho_{\rm TF}\) is therefore nonnegative; the constant chemical-potential term vanishes because the masses agree. Expanding the Coulomb quadratic form and applying this convexity inequality give
\[
\mathcal F_{\mathbf R}(\rho_Q)-\mathcal F_{\mathbf R}(\rho_{\rm TF})
\ge D(\delta\rho,\delta\rho)
+\frac{5c_{\rm TF}}9\int\frac{|\delta\rho|^2}{(\rho_Q+\rho_{\rm TF})^{1/3}},
\tag{241}
\]
where the integrand is defined to be zero where both densities vanish. This proves the proposed TF convexity estimate.

However, the usual Lieb--Thirring inequality does not justify replacing the kinetic energy in a quantum lower bound by \(c_{\rm TF}\int\rho_Q^{5/3}\) with the exact semiclassical coefficient. Let \(c_{\rm LT}\le c_{\rm TF}\) be a coefficient for which the available universal Lieb--Thirring inequality is valid. Adding that kinetic lower bound and the Lieb--Oxford lower bound for \(V_{ee}\) to the exact external and nuclear terms gives only
\[
E_Q(\mathbf R)\ge
\mathcal F_{\mathbf R}(\rho_Q)
-(c_{\rm TF}-c_{\rm LT})\int\rho_Q^{5/3}
-C_{\rm LO}\int\rho_Q^{4/3}.
\tag{242}
\]
Combining (240)--(242) yields the valid comparison
\[
\begin{aligned}
D(\delta\rho,\delta\rho)
+\frac{5c_{\rm TF}}9\int\frac{|\delta\rho|^2}{(\rho_Q+\rho_{\rm TF})^{1/3}}
\le{}&
(c_{\rm TF}-c_{\rm LT})\int\rho_Q^{5/3}
+C_{\rm LO}\int\rho_Q^{4/3}\\
&+C_gNb^{-2}+\mathcal S_b(\mathbf R).
\end{aligned}
\tag{243}
\]
In particular, a comparison with only \(C_{\rm LO}\int\rho_Q^{4/3}+C_gNb^{-2}+\mathcal S_b(\mathbf R)\) on the right would require a sharp-leading-coefficient kinetic lower bound (or another estimate that controls the displayed kinetic deficit); it does not follow from the standard Lieb--Thirring and Lieb--Oxford inequalities alone. The other errors in (243) are also not uniform by themselves. Thus (243) is a useful exact-\(N\) comparison, but not yet the claimed uniform local-residual estimate.

The weighted Cauchy--Schwarz step is valid. For any ball \(B_R\) centered at the insertion site,
\[
\left|\int_{B_R}\frac{\delta\rho(x)}{|x|}\,dx\right|
\le
\left(\int_{B_R}\frac{|\delta\rho|^2}{(\rho_Q+\rho_{\rm TF})^{1/3}}\right)^{1/2}
\left(\int_{B_R}\frac{(\rho_Q+\rho_{\rm TF})^{1/3}}{|x|^2}\right)^{1/2}.
\tag{244}
\]
If both factors squared have uniformly bounded expectation over the nuclear configurations, Cauchy--Schwarz in that probability measure gives a uniform expected bound on the local weighted density error. Neither uniform factor bound follows from (243) as it stands.

The proposed sector-local estimate remains a target, not a result. In a ball \(\Omega\) containing no mobile proton, the exterior nuclear potential is harmonic in \(\Omega\), but the electron--exterior interaction, the boundary localization cost, and the conditioning on the integer local electron number must still be controlled. Write the conditional quantum and canonical TF densities in that sector as \(\rho_{Q,\Omega,n}\) and \(\rho_{{\rm TF},\Omega,n}\), and set \(\delta\rho_{\Omega,n}=\rho_{Q,\Omega,n}-\rho_{{\rm TF},\Omega,n}\). Also let
\[
D_\Omega(f,f)=\frac12\iint_{\Omega\times\Omega}
\frac{f(x)f(y)}{|x-y|}\,dx\,dy.
\]
A precise version to prove is
\[
\begin{aligned}
D_\Omega(\delta\rho_{\Omega,n},\delta\rho_{\Omega,n})
+\frac{5c_{\rm TF}}9\int_\Omega\frac{|\delta\rho_{\Omega,n}|^2}{(\rho_{Q,\Omega,n}+\rho_{{\rm TF},\Omega,n})^{1/3}}
\le C\bigl(&\text{boundary/IMS cost}\\
&+\text{local excess energy}\bigr),
\end{aligned}
\tag{245}
\]
with constants independent of the exterior and of \(M\), and with the local TF reference and Coulomb form specified on the same number sector. Extending from proton-free balls to configurations with a mobile proton in the localization region would require an additional argument; the positive Voronoi interface identity above is only a candidate ingredient. Hence the exact-number rounding and the fixed-nuclei trial comparison are proved, but the uniform local comparison, (66), and (186) remain open.

#### Voronoi coercivity and the exterior response

The interface measure also yields explicit geometric coercivity. Fix \(R_0=0\), \(Z_0=2\), and pairwise distinct mobile proton positions \(R_a\ne0\), \(Z_a=1\). Set
\[
v_j(x)=\frac{Z_j}{|x-R_j|},\qquad
W(x)=\max_{0\le j\le M}v_j(x),\qquad
\Phi(x)=\sum_{j=0}^M v_j(x)-W(x).
\]
The maximum of harmonic functions is subharmonic away from the nuclei. Its distributional Laplacian consists of the nuclear point masses and a positive measure on the interfaces \(\Sigma_{jk}=\{v_j=v_k=W\}\):
\[
-\frac1{4\pi}\Delta\Phi
=\nu
=\frac1{4\pi}\sum_{j<k}
|\nabla v_j-\nabla v_k|\,dS\big|_{\Sigma_{jk}}\ge0,
\qquad \Phi=|\cdot|^{-1}*\nu.
\tag{246}
\]
The nuclear singularities cancel in \(\Phi\), which tends to zero at infinity; hence the Poisson equation identifies it with the Coulomb potential of \(\nu\). At each nucleus, \(\Phi(R_j)=\sum_{k\ne j}Z_k|R_j-R_k|^{-1}\), so \(\frac12\sum_jZ_j\Phi(R_j)=U_{nn}\); also \(D(\nu,\nu)=\frac12\int\Phi\,d\nu\), and \(\int\sum_jv_j\,d\nu=\sum_jZ_j\Phi(R_j)=2U_{nn}\). Define
\[
U_{nn}=\sum_{j<k}\frac{Z_jZ_k}{|R_j-R_k|},
\qquad
S=U_{nn}-D(\nu,\nu),
\]
Therefore
\[
S=\frac12\int W\,d\nu
=\frac1{8\pi}\sum_{j<k}
\int_{\Sigma_{jk}}v_j|\nabla v_j-\nabla v_k|\,dS\ge0.
\tag{247}
\]

For each mobile proton let \(\Gamma_a=\{x:v_a(x)\ge v_j(x)\ \text{for all }j\}\). The central comparison \(v_a\ge v_0\) implies
\[
\Gamma_a\subset
B\!\left(\frac43R_a,\frac23|R_a|\right),
\qquad
|x|\ge\frac23|R_a|\quad(x\in\Gamma_a).
\tag{248}
\]
Indeed, squaring \(|x|\ge2|x-R_a|\) gives the displayed ball. The other mobile-proton comparisons are half-space constraints, so \(\Gamma_a\) is a bounded convex set containing \(R_a\). In particular, every interface carrying \(\nu\) lies outside \(B_{2d/3}\), where \(d=\min_a|R_a|\).

On a proton--proton interface, let \(n_a,n_b\) be the outward normals of the two cells and \(\alpha_a=-n_a\cdot\nabla v_a\), \(\alpha_b=-n_b\cdot\nabla v_b\). Then \(|\nabla v_a-\nabla v_b|=\alpha_a+\alpha_b\). On a central--proton interface, \(|x-R_a|=|x|/2\), so
\[
|\nabla v_a-\nabla v_0|
\ge\bigl||\nabla v_a|-|\nabla v_0|\bigr|
=\frac2{|x|^2}\ge\frac12\alpha_a.
\]
Summing the interface contributions in (247), with junctions omitted since they have surface measure zero, yields
\[
S\ge\frac1{16\pi}\sum_{a=1}^M
\int_{\partial\Gamma_a}v_a(-n_a\cdot\nabla v_a)\,dS.
\tag{249}
\]
Since \(\Gamma_a\) is convex and contains \(R_a\), write its radial boundary as \(x=R_a+h_a(\omega)\omega\). The radial-graph area formula gives \((n_a\cdot\omega)dS=h_a(\omega)^2d\omega\); using \(v_a=1/h_a\) and \(-\nabla v_a=\omega/h_a^2\) gives the exact identity
\[
\int_{\partial\Gamma_a}v_a(-n_a\cdot\nabla v_a)\,dS
=\int_{S^2}\frac{d\omega}{h_a(\omega)}.
\tag{250}
\]
The ball inclusion (248) implies \(h_a(\omega)\le|R_a|\). Thus (249)--(250) prove
\[
S\ge\frac14\sum_{a=1}^M\frac1{|R_a|}.
\tag{251}
\]

The same surface integral controls proton collisions. The distance from \(R_a\) to the boundary of \(\Gamma_a\) is
\[
D_a=\operatorname{dist}(R_a,\partial\Gamma_a)
=\min\left\{\frac{|R_a|}{3},
\frac12\min_{b\ne a}|R_a-R_b|\right\}.
\]
This follows by expressing \(\Gamma_a\) as the intersection of the central-comparison ball and the proton-comparison half-spaces: the distance to the complement of an intersection is the minimum of the distances to the individual complements. A supporting plane at a closest boundary point has distance \(D_a\) from \(R_a\); if \(n\) is its outward normal, convexity gives \(h_a(\omega)\le D_a/(n\cdot\omega)\) when \(n\cdot\omega>0\). Consequently,
\[
\int_{S^2}\frac{d\omega}{h_a(\omega)}
\ge\frac1{D_a}\int_{n\cdot\omega>0}n\cdot\omega\,d\omega
=\frac{\pi}{D_a},
\qquad
S\ge\frac1{16}\sum_a\frac1{D_a}.
\tag{252}
\]
Combining (251) and (252), \(S\) is at least the average of their right sides:
\[
S\ge\frac18\sum_a\frac1{|R_a|}
+\frac1{32}\sum_a\frac1{D_a}.
\tag{253}
\]
Thus the interface energy controls both approach to the inserted center and close proton pairs, for every fixed configuration.

There is also an exact decomposition of the Coulomb potential energy. For an electron configuration \(X=(x_i)_{i=1}^N\), let
\[
d_i=\min_j|x_i-R_j|>0,\qquad
\mu_i=\text{uniform probability measure on }\partial B(x_i,d_i/2),
\qquad
\mu_e=\sum_i\mu_i,\qquad \eta=\mu_e-\nu.
\]
The shell theorem gives \(\int |x-R_j|^{-1}\,d\mu_i(x)=|x_i-R_j|^{-1}\) for every nucleus. Define
\[
\begin{aligned}
\mathcal R_C={}&D(\eta,\eta)
+\sum_{i<j}\left[
\frac1{|x_i-x_j|}-2D(\mu_i,\mu_j)\right]\\
&+\sum_i\left[
W(x_i)+\frac4{d_i}-\int W\,d\mu_i\right].
\end{aligned}
\tag{254}
\]
Every term is nonnegative. For the pair term, the convolution of two spherical probability measures is radial, and Newton's theorem bounds its potential at separation \(r\) by \(1/r\); hence \(2D(\mu_i,\mu_j)\le|x_i-x_j|^{-1}\). For the last term, throughout \(B(x_i,d_i/2)\) every nucleus is at distance at least \(d_i/2\), so each \(v_j\), and therefore their maximum \(W\), is \(8d_i^{-2}\)-Lipschitz there. Thus \(W(y)\le W(x_i)+4/d_i\) on the shell.

Let
\[
V_C=U_{nn}+\sum_{i<j}\frac1{|x_i-x_j|}
-\sum_i\sum_j\frac{Z_j}{|x_i-R_j|}
\]
be the full Coulomb potential energy. Since \(2D(\mu_i,\nu)=\int\Phi\,d\mu_i
=\sum_j Z_j|x_i-R_j|^{-1}-\int W\,d\mu_i\), and a shell of radius \(d_i/2\) has self-energy \(D(\mu_i,\mu_i)=1/d_i\), expansion of \(D(\mu_e-\nu,\mu_e-\nu)\) gives
\[
V_C
=S-\sum_iW(x_i)-5\sum_i\frac1{d_i}+\mathcal R_C.
\tag{255}
\]
For clarity, the expansion used here is
\[
\begin{aligned}
S+D(\eta,\eta)
={}&U_{nn}+\sum_i\frac1{d_i}
+2\sum_{i<j}D(\mu_i,\mu_j)\\
&-\sum_i\sum_j\frac{Z_j}{|x_i-R_j|}
+\sum_i\int W\,d\mu_i.
\end{aligned}
\]
It follows from \(D(\mu_e-\nu,\mu_e-\nu)=D(\mu_e,\mu_e)+D(\nu,\nu)-2D(\mu_e,\nu)\) and the shell-potential identities above; substituting the definition of \(\mathcal R_C\) in (254) gives (255).
This identity explicitly retains the positive field discrepancy, the pair-smearing corrections, and the electronic shell/Lipschitz correction. It is an algebraic decomposition, not an \(O(N)\) bound on \(\mathcal R_C\) or on its expectation.

The exterior part of the insertion observable admits a relative form estimate. Let \(d=\min_a|R_a|\) and
\[
I_{\rm ext}=\sum_{|x_i|\ge2d/3}\frac1{|x_i|}
-\sum_a\frac1{|R_a|}.
\]
Choose a smooth radial \(f_d(x)=\chi_d(|x|)/|x|\) with \(\chi_d=0\) for \(r\le d/6\) and \(\chi_d=1\) for \(r\ge d/3\). For an exterior electron, \(d_i\le|x_i|\), so its smearing sphere lies in \(\{|x|\ge d/3\}\); the mean-value property gives \(\int f_d\,d\mu_i=|x_i|^{-1}\). Also \(\nu\) is supported outside \(B_{2d/3}\), where \(f_d=|x|^{-1}\), and \(\int |x|^{-1}d\nu=\Phi(0)=\sum_a|R_a|^{-1}\). The remaining, interior-shell contributions to \(\int f_d\,d\mu_e\) are nonnegative; explicitly,
\[
\int f_d\,d\eta
=I_{\rm ext}+\sum_{|x_i|<2d/3}\int f_d\,d\mu_i.
\]
Hence
\[
I_{\rm ext}\le\int f_d\,d\eta
\le\left|\int f_d\,d\eta\right|,
\qquad
\|\nabla f_d\|_2^2\le\frac{C}{d}.
\tag{256}
\]
Coulomb duality, (251), and \(d^{-1}\le\sum_a|R_a|^{-1}\le4S\) now imply
\[
I_{\rm ext}\le C\sqrt{D(\eta,\eta)S}.
\tag{257}
\]
For a charge increment \(\varepsilon>0\), \(H(2+\varepsilon)=H(2)-\varepsilon(V_{0e}-V_{0p})\). Thus the exterior perturbation can be absorbed into the positive terms of (255):
\[
D(\eta,\eta)+S-\varepsilon I_{\rm ext}
\ge(1-C\varepsilon)\bigl(D(\eta,\eta)+S\bigr).
\tag{258}
\]
This is a form-relative estimate for the exterior piece when \(\varepsilon\) is sufficiently small; it is not by itself a bound on the difference of the two ground-state energies.

The remaining term is the central core contribution,
\[
I_{\rm core}=\sum_{|x_i|<2d/3}\frac1{|x_i|},
\qquad
V_{0e}-V_{0p}=I_{\rm core}+I_{\rm ext}.
\tag{259}
\]
There is no mobile proton in \(B_{2d/3}\), so their potential is harmonic there, but its magnitude and its coupling to the conditional electronic state are not controlled uniformly by (253) or (258). A uniform bound on the expectation of \(I_{\rm core}\), with the local energy comparison and boundary terms retained, remains open. Therefore these geometric and exterior estimates sharpen the reduction but do not prove (66) or (186).

#### Configurationwise capacity and the exterior insertion problem

The smoothed-charge field also gives a capacity estimate at every core scale. For \(M\ge1\), put \(d=\min_a|R_a|\) and, for \(0<s\le d/3\), let \(n_s\) be the number of electrons with \(|x_i|\le s\). Each such electron has the central nucleus as its nearest nucleus, so its smoothing sphere \(\mu_i\) is contained in \(B_{3s/2}\). Since \(\nu\) is supported outside \(B_{2d/3}\), the radial function
\[
F_s(r)=
\begin{cases}
1,&r\le a_s,\\
\dfrac{r^{-1}-b^{-1}}{a_s^{-1}-b^{-1}},&a_s<r<b,\\
0,&r\ge b,
\end{cases}
\qquad a_s=\frac{3s}{2},\quad b=\frac{2d}{3},
\tag{260}
\]
equals one on those electron shells and vanishes on the support of \(\nu\). Thus \(\int F_s\,d\eta\ge n_s\). Direct integration gives
\[
\int_{\mathbb R^3}|\nabla F_s|^2
=4\pi\frac{a_sb}{b-a_s}\le C s,
\tag{261}
\]
where the last inequality uses \(s\le d/3\). Coulomb duality with the convention \(D(f,f)=\frac12\iint f(x)f(y)|x-y|^{-1}\,dx\,dy\) yields
\[
D(\eta,\eta)\ge c\,\frac{n_s^2}{s}.
\tag{262}
\]
This estimate is configurationwise; it does not require independence or a sector decomposition.

There is a sharper estimate at the fixed core radius \(d/4\). Set \(n_c=\#\{i:|x_i|\le d/4\}\). All corresponding smoothing shells lie in \(B_{3d/8}\), while \(\nu\) is supported outside \(B_{2d/3}\). Rotational averaging about the origin cannot increase the Coulomb norm. On the annulus \(3d/8<r<2d/3\), the enclosed charge of the radialized signed measure is therefore at least \(n_c\), and the radial Coulomb-energy formula gives
\[
D(\eta,\eta)\ge
\frac{n_c^2}{2}\int_{3d/8}^{2d/3}\frac{dr}{r^2}
=\frac{7n_c^2}{12d}.
\tag{263}
\]
Also \(W(x)\ge2/|x|\), so the interface identity (247) and \(\Phi(0)=\sum_a|R_a|^{-1}\) imply the stronger geometric bound
\[
S=\frac12\int W\,d\nu
\ge\int\frac{d\nu(x)}{|x|}
=\sum_a\frac1{|R_a|}
\ge\frac1d.
\tag{264}
\]
Consequently,
\[
D(\eta,\eta)+S\ge\frac{7n_c^2+12}{12d}.
\tag{265}
\]
In particular, if a separate argument established \(\mathbb E[D(\eta,\eta)+S]\le CN\) for the ensemble under consideration, then (265) would give \(\mathbb E[(n_c^2+1)/d]\le C'N\). That expected upper bound is not proved here; the pointwise coercivity (263)--(265) must not be confused with it.

For completeness, the \(N^{4/7}\) estimate applies to the smaller-core observable \(I_{d/4}:=\sum_{|x_i|\le d/4}|x_i|^{-1}\), not to the full \(I_{\rm core}\) in (259). Suppose the ensemble satisfies \(\mathbb E D(\eta,\eta)\le CN\) and \(\mathbb E T_e\le CN\), with \(T_e\) the electronic kinetic energy. In the following integrals set \(n_s=0\) when \(3s>d\). Equation (262), Cauchy--Schwarz, Lieb--Thirring, and Hölder then give
\[
\mathbb E n_s\le C\min\{N^{1/2}s^{1/2},\,N^{3/5}s^{6/5}\}.
\tag{266}
\]
The second bound uses the averaged one-particle density \(\bar\rho\), for which \(\int\bar\rho^{5/3}\le CN\). Layer cake gives, configuration by configuration,
\[
I_{d/4}
=\int_0^{d/4}\frac{n_s}{s^2}\,ds+\frac{4n_{d/4}}d
\le4\int_0^{d/3}\frac{n_s}{s^2}\,ds.
\tag{267}
\]
For the inequality, use \(n_s\ge n_{d/4}\) on \(d/4\le s\le d/3\). Taking expectations and extending the integrand by zero beyond \(d/3\),
\[
\mathbb E I_{d/4}
\le C\int_0^\infty
\min\{N^{3/5}s^{-4/5},\,N^{1/2}s^{-3/2}\}\,ds
\le C N^{4/7},
\qquad s_*=N^{-1/7}.
\tag{268}
\]
The small-scale integral uses the first term up to \(s_*\), and the large-scale integral the second term above \(s_*\). This recovers the earlier balance with an explicit capacity proof, but remains conditional on the two global \(O(N)\) inputs and does not control the annulus \(d/4<|x|<2d/3\) or give a uniform full-core bound.

One can also make the proposed comparison with the exterior precise in a hard-sector localization. Fix the proton positions, set \(a=d/4\), and consider an \(n\)-electron core wavefunction supported in \(B_a\) with Dirichlet boundary conditions. Write
\[
H_c^{(n)}=T_c+V_{ee}^{c}-2\sum_{i=1}^n|x_i|^{-1}.
\]
For a small fixed \(\theta>0\), stability of the fixed atom of charge \(2/\theta\) gives
\[
\theta T_c+\theta V_{ee}^{c}-2\sum_i|x_i|^{-1}\ge-C_\theta.
\tag{269}
\]
Lieb--Oxford, Coulomb--Sobolev, Lieb--Thirring, and interpolation imply
\[
\int\rho_c^{4/3}\le C D(\rho_c,\rho_c)^{3/7}T_c^{2/7}
\le\epsilon_DD(\rho_c,\rho_c)+\epsilon_TT_c+C_{\epsilon_D,\epsilon_T}.
\tag{270}
\]
Choosing \(\theta,\epsilon_D\) so that \(1-\theta-\epsilon_D=17/18\), and retaining a positive kinetic coefficient \(\beta\), yields
\[
H_c^{(n)}\ge\frac{17}{18}D(\rho_c,\rho_c)+\beta T_c-C_0
\ge\frac{17n^2}{9d}+\beta T_c-C_0.
\tag{271}
\]
Here the last step uses the Newtonian capacity of \(B_a\), \(D(\rho_c,\rho_c)\ge n^2/(2a)\). The constants are independent of \(n,M,d\), and the proton positions.

Let \(P=\sum_a|R_a|^{-1}\), and retain the proton--proton repulsion
\(U_{pp}=\sum_{a<b}|R_a-R_b|^{-1}\) exactly once. Since \(|R_a-x_i|\ge3|R_a|/4\),
\[
\sum_{a,i}|R_a-x_i|^{-1}\le\frac{4n}{3}P,\qquad
U_{pp}\ge\frac d4P^2-\frac14P.
\tag{272}
\]
Minimizing the resulting quadratic in \(P\) gives a loss at most
\[
\frac1d\left(\frac{4n}{3}+\frac14\right)^2.
\tag{273}
\]
For \(n\ge7\), the difference between the \(n^2/d\) term in (271) and (273) is at least \((n-2)^2/(40d)\). For \(1\le n\le6\), the retained Dirichlet kinetic term satisfies \(T_c\ge c n/d^2\); it absorbs any negative \(O(d^{-1})\) coefficient when \(d\le1\), while that coefficient is bounded when \(d\ge1\). The case \(n=0\) is immediate. Thus the hard-sector core form obeys
\[
H_c^{(n)}+U_{pp}-\sum_{a,i}|R_a-x_i|^{-1}
\ge\frac{(n-2)_+^2}{40d}-C.
\tag{274}
\]
This is a local form estimate with a specified Dirichlet domain, not yet a decomposition theorem for the unrestricted molecular ground state.

To state the remaining exterior problem without double-counting \(U_{pp}\), define the exterior electronic Hamiltonian with no nuclear--nuclear term,
\[
A_{\mathbf R,m}=
\sum_{j=1}^m-\frac12\Delta_{y_j}
+\sum_{j<k}\frac1{|y_j-y_k|}
-\sum_{a,j}\frac1{|R_a-y_j|},
\qquad
P=\sum_a|R_a|^{-1}.
\tag{275}
\]
On a hard sector with \(m=M+2-n\) exterior electrons, the cross potential is exactly
\[
V_{\rm cross}
=2P-\sum_{a,i}|R_a-x_i|^{-1}
-2\sum_j|y_j|^{-1}
+\sum_{i,j}|x_i-y_j|^{-1}.
\tag{276}
\]
Let \(H_{\mathbf R}(2)\) be the clamped-proton electronic Hamiltonian including \(U_{pp}\), but no proton kinetic energy. On the hard sector, the core and exterior electronic coordinates have disjoint supports, so their kinetic and same-region interaction terms split as above. The last term in (276) is nonnegative. Combining (274) with this identity gives the form bound
\[
H_{\mathbf R}(2)\ge A_{\mathbf R,m}
+2\left(P-\sum_j|y_j|^{-1}\right)
+\frac{(n-2)_+^2}{40d}-C
\tag{277}
\]
on that localized sector. A smooth localization of the full state must add and control its actual IMS boundary cost; (277) does not assert such a uniform control.

Finally set
\[
e_0(\mathbf R,m)=\inf\sigma(A_{\mathbf R,m}),\qquad
e_1(\mathbf R,m)=\inf\sigma\!\left(A_{\mathbf R,m}
+2P-2\sum_j|y_j|^{-1}\right).
\tag{278}
\]
The uniform exterior estimate needed to finish this route is
\[
e_1(\mathbf R,m)-e_0(\mathbf R,m)\ge-C_{\rm scr},
\tag{279}
\]
uniformly in \(M,\mathbf R,m\) in the sectors in question. This is exactly the infimum of the excess-energy inequality for all normalized exterior states, not a consequence of stability's \(O(M)\) lower bound. At \(n=2\), \(m=M\), and a ground state \(\psi_0\) of the neutral \(M\)-proton, \(M\)-electron exterior Hamiltonian, (279) would imply
\[
\left\langle\sum_{j=1}^M|y_j|^{-1}\right\rangle_{\psi_0}
-\sum_{a=1}^M|R_a|^{-1}\le\frac12C_{\rm scr}.
\tag{280}
\]
Thus even the neutral-host case asks for a uniform bound on the insertion potential at a vacant point. A more flexible target with a loss \(-\vartheta S(\mathbf R)\) could suffice if the full decomposition leaves that interface energy available, but this must be proved with each proton--proton term assigned only once. The core penalty (274) is established for the hard sector; the IMS payment and the exterior screening estimate (279) remain open.

The geometry already proved in (252) yields two partial regimes for (279). If \(S(\mathbf R)\le s_0\), then
\[
|R_a|\ge\frac{3}{16s_0},\qquad
|R_a-R_b|\ge\frac1{8s_0}\quad(a\ne b).
\tag{289}
\]
Thus small interface energy forces both distance from the inserted center and mutual separation. At the opposite extreme, fixed-charge stability gives \(e_1(\mathbf R,m)\ge-C_{\rm st}(M+1)\), while \(e_0(\mathbf R,m)\le0\) by sending all electrons to infinity. Hence, for any fixed \(\vartheta>0\),
\[
S(\mathbf R)\ge\frac{C_{\rm st}}{\vartheta}(M+1)
\quad\Longrightarrow\quad
e_1(\mathbf R,m)-e_0(\mathbf R,m)\ge-\vartheta S(\mathbf R).
\tag{290}
\]
This proves the interface-loss estimate in the high-penalty regime, but says nothing uniform about the intermediate regime.

There is also a fixed-\(M\) dissociation-limit comparison. Let \(E_{\rm H}(k)\) and \(E_{\rm He}(q)\) be the atomic spectral bottoms with \(k\) and \(q\) electrons, and define \(F_M(m)=\min_{\sum_a n_a=m}\sum_aE_{\rm H}(n_a)\). Adding a diffuse electron shows \(E_{\rm H}(k+1)\le E_{\rm H}(k)\), hence \(F_M(m-q)\ge F_M(m)\). Under the standard atomic cluster-threshold formula for infinitely separated centers,
\[
e_0^\infty(M,m)=F_M(m),\qquad
e_1^\infty(M,m)=
\min_{\substack{q,n_a\in\mathbb Z_{\ge0}\\q+\sum_a n_a=m}}
\left[E_{\rm He}(q)+\sum_aE_{\rm H}(n_a)\right].
\tag{291}
\]
Since fixed-charge helium stability gives \(E_{\rm He}(q)\ge-C_{\rm He}\) uniformly in \(q\), it follows that
\[
e_1^\infty(M,m)-e_0^\infty(M,m)\ge-C_{\rm He}.
\tag{292}
\]
This is only the threshold limit at each fixed \(M\), not a finite-separation estimate uniform in \(M\).

For \(M\ge2\), put \(L=\min\{\min_a|R_a|,\min_{a<b}|R_a-R_b|\}\) and \(\delta_a=\min_{b\ne a}|R_a-R_b|\). Packing in shells of width \(L\) about \(R_a\) gives
\[
\sum_{b\ne a}|R_a-R_b|^{-6}
\le C L^{-3}\delta_a^{-3}
\le C L^{-5}\delta_a^{-1}
\le C L^{-5}D_a^{-1}.
\]
The last step uses \(D_a\le\delta_a/2\). Summing over \(a\) and applying (252) yields
\[
\sum_{a<b}|R_a-R_b|^{-6}
\le C L^{-5}\sum_aD_a^{-1}
\le C L^{-5}S(\mathbf R).
\tag{293}
\]
Consequently, a finite-separation remainder bounded by \(C_{\rm vdW}\sum_{a<b}|R_a-R_b|^{-6}\), with \(C_{\rm vdW}\) independent of \(M\), would be absorbable into \(\vartheta S\) when \(L\) is sufficiently large. Ionic channels require separate care: neutral--ion polarization can have order \(R^{-4}\), not \(R^{-6}\). The elementary geometric estimate
\[
\sum_a(1+|R_a|)^{-4}
\le C\left(1+\sum_{a<b}|R_a-R_b|^{-6}\right)
\tag{294}
\]
is proved by grouping centers into unit cubes: multiple centers in one cube pay through their pair terms, while the weighted single-cube sum converges in three dimensions. This can absorb such a radial \(R^{-4}\) contribution up to a constant, but it does not prove that the quantum energy remainder has this form.

In particular, a second-order Feshbach estimate is not yet a proof of a uniform remainder. Pair-excitation vectors for neutral--neutral dipole couplings may be orthogonal, but ion--neutral channels can excite the same neutral fragment and need not be orthogonal. More importantly, gaps of isolated atoms do not imply a uniform lower bound on the full many-fragment \(Q\)-block, nor a uniform bound on \(QV_{\rm int}Q\). Thus the finite-\(M\) atomization limit and the large-\(S\) stability estimate do not close (279) or the intermediate finite-separation regime.

#### Neutral-core cavity estimate

The electrostatic interaction of a localized neutral core with a separated exterior field can be bounded without summing contributions from individual exterior particles. Let \(\mu_c\) and \(\mu_H\) be finite-energy signed charge distributions with
\[
\operatorname{supp}\mu_c\subset B_a,\qquad
\operatorname{supp}\mu_H\subset\mathbb R^3\setminus \overline{B_{R+\delta}}
\quad\text{for some }\delta>0,\qquad
\mu_c(\mathbb R^3)=0,\qquad 0<a\le R/2.
\]
Write
\[
\Phi_H(x)=\int\frac{d\mu_H(y)}{|x-y|},\qquad
\mathcal E_H=-\nabla\Phi_H,\qquad
F_H(s)=\frac1{8\pi}\int_{B_s}|\mathcal E_H(x)|^2\,dx,
\]
and use the bilinear convention
\(\mathcal D(\mu_c,\mu_H)=\iint |x-y|^{-1}\,d\mu_c(x)d\mu_H(y)\).
Then, for every \(\theta>0\),
\[
\boxed{
\mathcal D(\mu_c,\mu_H)+\theta F_H(R)
\ge
-\frac{C}{\theta}\|\mu_c\|_{\rm TV}^2\frac{a^2}{R^3}.
}
\tag{331}
\]
Indeed, \(\Phi_H\) and each component of \(\mathcal E_H\) are harmonic in \(B_R\). Neutrality removes the constant term in the core--exterior interaction:
\[
\mathcal D(\mu_c,\mu_H)
=\int_{B_a}\bigl(\Phi_H(x)-\Phi_H(0)\bigr)\,d\mu_c(x).
\]
For \(x\in B_a\), the ball \(B_{R/2}(x)\) lies in \(B_R\); the mean-value inequality for the harmonic components gives
\[
|\mathcal E_H(x)|^2
\le \frac{C}{R^3}\int_{B_R}|\mathcal E_H(z)|^2\,dz.
\]
Integrating the field along the segment from \(0\) to \(x\) therefore yields
\[
|\mathcal D(\mu_c,\mu_H)|
\le C\|\mu_c\|_{\rm TV}\,aR^{-3/2}
\left(\int_{B_R}|\mathcal E_H|^2\right)^{1/2}.
\]
Young's inequality, with \(F_H(R)=(8\pi)^{-1}\int_{B_R}|\mathcal E_H|^2\), proves (331). Its constant is independent of the number, positions, and correlations of the exterior charges; the support gap and the field-energy payment are essential hypotheses.

There is a sharper version when the exterior has a positive support gap beyond \(\overline{B_{2R}}\), so \(\Phi_H\) is harmonic in a neighborhood of that closed ball. For orthonormal spherical harmonics, write
\[
\Phi_H(r,\omega)=A_{00}+
\sum_{\ell\ge1}\sum_{m=-\ell}^{\ell}
A_{\ell m}r^\ell Y_{\ell m}(\omega).
\]
Green's identity and orthogonality give the exact field-energy formula
\[
F_H(s)=\frac1{8\pi}
\sum_{\ell\ge1,m}\ell |A_{\ell m}|^2s^{2\ell+1}.
\tag{332}
\]
The constant mode makes no field and hence does not enter this identity. Since \(2^{2\ell+1}-1\ge7\) for \(\ell\ge1\),
\[
F_H(R)\le\frac17\bigl(F_H(2R)-F_H(R)\bigr).
\tag{333}
\]
Combining (331) with (333), for any \(\eta>0\),
\[
\mathcal D(\mu_c,\mu_H)
+\frac{\eta}{7}\bigl(F_H(2R)-F_H(R)\bigr)
\ge-\frac{C_{\rm cav}}{\eta}\|\mu_c\|_{\rm TV}^2\frac{a^2}{R^3}.
\tag{334}
\]
For the neutral atomic core \(\mu_c=q\delta_0-\sum_{i=1}^q\delta_{z_i}\), with \(|z_i|\le a\) and \(q\in\{2,3\}\), one has \(\|\mu_c\|_{\rm TV}\le2q\); thus this error is uniform in the size of the host. Formula (334) shows that the interaction with the core can be paid by a small fraction of the field energy in a vacuum corona, provided that energy remains available in the host comparison.

This is a form estimate, not yet a lower bound on the full molecular energy: the required empty cavity and localized neutral core have not been established uniformly, and \(F_H\) must be retained consistently in the exterior energy on both sides of any comparison. Charge-transfer sectors, particles in the localization collar, exchange, and the associated IMS costs are not covered by (331)--(334).

#### A restricted exterior-field hypothesis for conditioned neutral sectors

The global relative spectral estimate (353) is stronger than needed for the cavity payment in a neutral, separated channel. Fix \(a<R\). For each relevant near-minimizer and each nonzero neutral separated sector \(\alpha\), let \(\Phi^{(\alpha)}\) be its normalized state, and let \(F_{H,\alpha}(s)\) be the field energy in \(B_s\) generated by the exterior charge, with the localized core omitted. The restricted hypothesis is
\[
\boxed{
\text{(ER)}\qquad
\sup_{M,\varepsilon,\alpha}
\left\langle F_{H,\alpha}(2R)-F_{H,\alpha}(R)\right\rangle_{\Phi^{(\alpha)}}
\le C_{\rm resp}<\infty .
}
\tag{360}
\]
The supremum is only over sectors satisfying the support separation for (334), with a neutral core in \(B_a\); no bound is assumed for arbitrary host states. In particular, (ER) is a state-restricted input, not the operator estimate (353).

**Proposition (conditional interaction payment).** If (ER) holds and the neutral core has support in \(B_a\) and \(\|\mu_c\|_{\rm TV}\le Q_c\), then
\[
\boxed{
\left\langle\mathcal D(\mu_c,\mu_H)\right\rangle_{\Phi^{(\alpha)}}
\ge
-2Q_c\frac{a}{R^{3/2}}
\sqrt{\frac{C_{\rm cav}C_{\rm resp}}7}.
}
\tag{361}
\]
For the cores with \(q\in\{2,3\}\), \(Q_c=6\) is admissible. Indeed, taking expectations in (334), with \(G_H=F_{H,\alpha}(2R)-F_{H,\alpha}(R)\ge0\), gives for every \(\eta>0\)
\[
\left\langle\mathcal D(\mu_c,\mu_H)\right\rangle
\ge-\frac{C_{\rm cav}Q_c^2a^2}{\eta R^3}
-\frac{\eta C_{\rm resp}}7.
\]
Minimizing this loss over \(\eta\) proves (361); if \(C_{\rm resp}=0\), take \(\eta\to\infty\). This conditional result pays the neutral core--exterior interaction uniformly in \(M\), but leaves charge-transfer sectors, collar particles, exchange, and IMS costs untreated. Neither (ER) nor those remaining comparisons are established, so (361) does not imply (335) or (186).

One sufficient route to the charge-two insertion bound is a neutralized charge comparison. Let \(E_M(q,n)\) denote the fixed-source bottom with source charge \(q\), \(M\) mobile protons, and \(n\) electrons. Adding a diffuse electron shows \(E_M(3,M+2)\ge E_M(3,M+3)\). Consequently,
\[
\boxed{
E_M(3,M+3)\ge E_M(2,M+2)-C
}
\tag{335}
\]
with \(C\) independent of \(M\) would imply the same lower comparison at equal electron number, and hence the sufficient one-step energy bound used in (316)--(317). The cavity estimate supplies a uniform interaction payment only in the neutral, separated sector; it does not prove (335), because the common-host spectral comparison, all other charge sectors, and removal of the localization remain open.

For clarity, the suggested exact Feshbach reduction is conditional on constructing such a localized, antisymmetrized channel. If its channel Hamiltonian has the form
\[
H_{q,M}=h_q+H_H^{(M)}+T_{\rm sep}+W_q,
\]
let \(e_q=\inf\sigma h_q\), \(K_H=H_H^{(M)}-E_H(M)\ge0\), and let \(P_q\) project onto the full atomic ground multiplet, \(Q_q=1-P_q\). At \(E=e_q+E_H(M)+\varepsilon\), whenever the \(Q_q\)-block is strictly positive and the Schur complement is defined, the exact Feshbach operator is
\[
\begin{aligned}
\mathcal F_q(\varepsilon)
={}&K_H+T_{\rm sep}+P_qW_qP_q-\varepsilon P_q\\
&-P_qW_qQ_q
\bigl[Q_q(h_q-e_q+K_H+T_{\rm sep}+W_q-\varepsilon)Q_q\bigr]^{-1}
Q_qW_qP_q .
\end{aligned}
\tag{336}
\]
This identity keeps the interacting host intact. The atomic gap
\(Q_q(h_q-e_q)Q_q\ge g_qQ_q\) bounds the resolvent with \(W_q\) omitted, but does not prove positivity of the full \(Q_q\)-block or control the exact Feshbach term. Establishing that block bound, estimating the resulting field-square and higher-multipole terms in the correlated host, and paying the channel localization and exchange costs are additional open steps; thus (336) is a reduction framework, not a proof of (335) or (186).

## 4. Conditioning electrons without freezing protons

A possible way to construct useful localization events is to condition on electronic coordinates while leaving proton coordinates unconditioned. Let \(f(X)\) be a bounded real Lipschitz function of the electron coordinates \(X=(x_1,\ldots,x_{M+2})\), symmetric under electron permutations and independent of all proton coordinates. Then \(f\Psi\) remains electronically antisymmetric.

For an exact eigenstate \(H\Psi=E\Psi\), the eigenstate multiplication identity is

$$
\mathfrak h[f\Psi]-E\|f\Psi\|^2
=\frac12\sum_{i=1}^{M+2}
\int |\Psi|^2|\nabla_{x_i}f|^2.
\tag{21}
$$

No nuclear localization term appears because \(f\) is independent of the proton coordinates. For a state in a spectral window \([E,E+\varepsilon]\), the corresponding identity has an additional residual term bounded by \(\varepsilon\|f\|_\infty^2\). An energy expectation bound alone does not control this residual; the spectral-window formulation or a separate residual estimate is needed.

This offers a mobile-nuclei adaptation of noisy electronic conditioning: smooth, permutation-symmetric observations may create sectors without paying proton IMS energy. It does **not** by itself select nearby protons, restore electrons, or control the probability cost of rare events. No noisy-observation probability-cost lemma is assumed here: a separate result would need a complete citation and hypotheses verified for the present Coulomb form and spectral regime. The exact identity (21) is independent of such a lemma.

The useful combination to test is:

1. condition on electron-only events using (21);
2. select proton blocks by label-symmetric randomization or a separate proton localization;
3. compare each retained exterior with its own spectral bottom; and
4. retain the signed field and collar terms until the final relative estimate.

This avoids freezing the original proton coordinates, but it does not eliminate the cost of constructing disjoint neutral blocks.

#### Dimension-free noisy-observation conditioning for eigenstates

The electron-only identity (21) extends to observations of both electrons and mobile protons. Let \(Z=(x_1,\ldots,x_N,R_1,\ldots,R_M)\), and add independent coordinatewise noises \(Y_\gamma=Z_\gamma+\ell U_\gamma\), where the \(U_\gamma\) have the even density
\[
\zeta(u)=c_\zeta e^{-1/(1-u^2)}\mathbf 1_{\{|u|<1\}}.
\]
Let \(A\) be an event of the observations, invariant under relabeling within each identical-particle species, with joint probability \(p>0\). Set
\[
q_A(Z)=\mathbb P(A\mid Z),\qquad
\Psi_A(Z)=\sqrt{\frac{q_A(Z)}p}\,\Psi(Z).
\tag{281}
\]
Then \(\mathbb E_\Psi q_A=p\), so \(\|\Psi_A\|=1\), and the multiplier preserves the electron and proton permutation symmetries.

Assume \(\Psi\) is a normalized eigenstate of a Hamiltonian whose kinetic part is
\(-\frac12\sum_i\Delta_{x_i}-\frac1{2m_p}\sum_a\Delta_{R_a}\), with all remaining terms multiplication operators. The score of one noise variable is
\[
S(u)=-\frac{\zeta'(u)}{\zeta(u)}=\frac{2u}{(1-u^2)^2},\qquad
\|S(U)\|_{L^r}\le Cr^2\quad(r\ge2).
\tag{282}
\]
Indeed, \(T=(1-U^2)^{-1}\) has an exponentially decaying tail, hence \(\|T\|_{L^r}\le Cr\), and \(|S(U)|\le2T^2\). Since \(S(U)\) is symmetric and centered, conditioning on the absolute values and applying the Rademacher sum inequality gives, for every unit vector \(v\) in the full coordinate space,
\[
\left\|\sum_\gamma v_\gamma S(U_\gamma)\right\|_{L^r}
\le C r^{5/2}.
\tag{283}
\]
The dimension does not enter because \(\sum_\gamma|v_\gamma|^2=1\). Differentiating the observation likelihood in direction \(v\), then applying conditional Hölder, yields
\[
|D_vq_A(Z)|
\le C\ell^{-1}r^{5/2}q_A(Z)^{1-1/r}.
\]
Choosing \(r=\max\{2,\log(e/q_A(Z))\}\), and taking the supremum over unit directions, gives
\[
|\nabla q_A(Z)|
\le C\ell^{-1}q_A(Z)\log^{5/2}\!\frac e{q_A(Z)},\qquad
|\nabla\sqrt{q_A(Z)}|^2
\le C\ell^{-2}q_A(Z)\log^5\!\frac e{q_A(Z)}.
\tag{284}
\]
The second inequality follows by the chain rule, with a regularization at \(q_A=0\) and passage to the limit.

Under the observation law conditioned on \(A\), put \(X=\log(e/q_A(Z))\). For \(t\ge0\),
\[
\mathbb P(X>t\mid A)
\le\min\left\{1,\frac{e^{1-t}}p\right\},
\qquad
\mathbb E[X^5\mid A]\le C\log^5\!\frac ep.
\tag{285}
\]
The first bound follows from
\(\mathbb P(X>t\mid A)=p^{-1}\mathbb E_\Psi[q_A\mathbf1_{\{q_A<e^{1-t}\}}]\); the moment bound follows by integrating this tail, splitting at \(t=\log(e/p)\).

For any real bounded Lipschitz multiplier \(f\), the eigenvalue equation and integration by parts give the eigenstate multiplication identity
\[
\langle f\Psi,Hf\Psi\rangle-e_\Psi\|f\Psi\|^2
=\frac12\sum_i\int|\nabla_{x_i}f|^2|\Psi|^2
+\frac1{2m_p}\sum_a\int|\nabla_{R_a}f|^2|\Psi|^2.
\tag{286}
\]
All Coulomb multiplication terms cancel exactly. Taking \(f=\sqrt{q_A/p}\), using (284)--(285), and \(\max\{1,m_p^{-1}\}\le1+m_p^{-1}\), proves
\[
\boxed{\;
\langle H\rangle_{\Psi_A}
\le e_\Psi+
C\left(1+\frac1{m_p}\right)\ell^{-2}
\log^5\!\frac ep .
\;}
\tag{287}
\]
The derivation uses only the kinetic form and a multiplication potential, so electron--proton correlations and the Coulomb terms introduce no additional error. If observations at several independent scales \(\ell_h\) are included in the same event, their score variances add; consequently the right side of (287) is replaced by
\[
C\left(1+\frac1{m_p}\right)
\left(\sum_h\ell_h^{-2}\right)\log^5\!\frac ep .
\tag{288}
\]
In particular, a geometric bound \(\sum_{h=j}^{m-1}\ell_h^{-2}\le C_\ell\ell_j^{-2}\) avoids a factor proportional to the number of scales.

This proves a dimension-independent energy cost for conditioning an exact eigenstate, including mobile-proton coordinates. It does not prove that the conditioned state has a local Thomas--Fermi profile or the screening estimate (186). Nor does the identity apply with the same bound to an arbitrary near-minimizer: without an eigenvalue equation, an additional residual term remains. A two-species Thomas--Fermi functional is a possible next comparison, but its proton kinetic term depends on the proton statistics, and neither its uniform quantum comparison nor the claimed local density estimates are established here.

#### Conditioning near-minimizers and neutral-pair bookkeeping

The observation estimate does extend to a near-minimizer, with a probability-dependent penalty. Let \(H=H_M(2)\), \(E=\inf\sigma(H)\), and let \(\|\Psi\|=1\) satisfy \(\langle H\rangle_\Psi\le E+\eta\). For a permutation-invariant observation event, write \(q(Z)=\mathbb P(A\mid Z)\), \(p=\langle q\rangle_\Psi>0\), and \(\Psi_A=p^{-1/2}\sqrt q\,\Psi\). The IMS identity for \(\sqrt q,\sqrt{1-q}\), and positivity of \(H-E\), give
\[
p\bigl(\langle H\rangle_{\Psi_A}-E\bigr)
\le \eta+\frac12\mathbb E_\Psi\left[
|\nabla\sqrt q|_G^2+|\nabla\sqrt{1-q}|_G^2\right],
\tag{295}
\]
where \(G\) is the inverse-mass metric: unit weights for electrons and \(m_p^{-1}\) for protons. Indeed, the two localized excess-energy terms sum to \(\langle H\rangle_\Psi-E\) plus the IMS gradient cost, and the complementary localized excess is nonnegative.

The score estimate (284) applies both to \(q\) and to \(1-q\). On \(\{q\le1/2\}\), use the \(q\)-bound for \(|\nabla q|\) in both IMS terms; \(1-q\ge1/2\) makes the complementary denominator harmless, and \(q^2\le q\). On \(\{q>1/2\}\), use the \(1-q\) score bound for the complementary term; this event has probability at most \(2p\), and \(u\log^5(e/u)\) is bounded for \(0\le u\le1\). The \(q\)-term there is bounded in the same way. Finally,
\[
\mathbb E_\Psi\!\left[q\log^5\frac eq\right]
=p\,\mathbb E[X^5\mid A]
\le Cp\log^5\frac ep,\qquad X=\log\frac e{q(Z)},
\]
by the tail estimate (285). Therefore the IMS cost in (295) is at most
\(Cp(1+m_p^{-1})\ell^{-2}\log^5(e/p)\), and
\[
\boxed{\;
\langle H_M(2)\rangle_{\Psi_A}-E_M
\le\frac{\eta}{p}
+C\left(1+\frac1{m_p}\right)\ell^{-2}
\log^5\frac ep .
\;}
\tag{296}
\]
This result applies to the near-minimizers used in the deletion argument, but rare events can be expensive through \(\eta/p\); event probabilities and observation scales cannot be chosen independently of that term.

There is an exact neutral-pair representation that can be used without changing the physical state. Choose an auxiliary uniform injection
\(\pi:\{1,\ldots,M\}\to\{1,\ldots,M+2\}\); the two unused electron coordinates are denoted \(y_1,y_2\). For each pairing set
\[
r_a=x_{\pi(a)}-R_a,\qquad
C_a=\frac{m_pR_a+x_{\pi(a)}}{m_p+1},\qquad
\mu=\frac{m_p}{m_p+1},
\]
and define the neutral signed point measures
\[
\sigma_a=\delta_{R_a}-\delta_{x_{\pi(a)}},\qquad
\sigma_0=2\delta_0-\delta_{y_1}-\delta_{y_2}.
\tag{297}
\]
Every \(\sigma_a\) and \(\sigma_0\) has total charge zero, and their sum is the full charge distribution. Pairing is only a coordinate bookkeeping device: each fixed \(\pi\) is a permutation of the electron coordinates, so the Hamiltonian identities below hold for the original antisymmetric wavefunction. Averages of observables over \(\pi\) are permutation invariant.

The kinetic-energy change of variables is exact:
\[
-\frac{\Delta_{R_a}}{2m_p}-\frac{\Delta_{x_{\pi(a)}}}{2}
=-\frac{\Delta_{C_a}}{2(m_p+1)}-\frac{\Delta_{r_a}}{2\mu}.
\tag{298}
\]
Let \(\mathcal C(\sigma,\tau)=\iint |u-v|^{-1}\,d\sigma(u)d\tau(v)\), and set
\[
h_a=-\frac{\Delta_{C_a}}{2(m_p+1)}
-\frac{\Delta_{r_a}}{2\mu}-\frac1{|r_a|},\qquad
H_{\rm core}=-\frac12\Delta_{y_1}-\frac12\Delta_{y_2}
-\frac2{|y_1|}-\frac2{|y_2|}+\frac1{|y_1-y_2|}.
\]
For the clamped source at the origin, expanding the Coulomb pairs by their block labels gives, configurationwise and as a quadratic-form identity,
\[
\boxed{\;
H_M(2)=H_{\rm core}+\sum_{a=1}^M h_a
+\sum_{a<b}\mathcal C(\sigma_a,\sigma_b)
+\sum_{a=1}^M\mathcal C(\sigma_0,\sigma_a).
\;}
\tag{299}
\]
There are no self-energies of point measures in (299): only cross-bilinear terms between distinct neutral blocks occur. For a mobile source, the same Coulomb bookkeeping holds with \(0\) replaced by its coordinate, and its positive kinetic energy remains an additional term in laboratory coordinates; transforming to source-centered pair coordinates also produces the usual mass-polarization terms. In particular, the source-to-pair term in \(\mathcal C(\sigma_0,\sigma_a)\) is
\(2(|R_a|^{-1}-|x_{\pi(a)}|^{-1})\), while the terms involving \(y_1,y_2\) supply their interactions with that pair. The insertion observable itself decomposes as
\[
U=V_{0p}-V_{0e}
=\sum_{a=1}^M\left(\frac1{|R_a|}-\frac1{|x_{\pi(a)}|}\right)
-\frac1{|y_1|}-\frac1{|y_2|}.
\tag{300}
\]
Thus the identity is exact, but does not assert that the paired blocks are independent or close to their isolated ground states.

For separated pairs, let \(s_a=|r_a|\), \(D_{ab}=|C_a-C_b|\), and assume \(s_a+s_b\le D_{ab}/2\). Taylor expansion of the Coulomb kernel after cancellation of the zero monopoles gives
\[
\begin{aligned}
\mathcal C(\sigma_a,\sigma_b)
={}&\frac{r_a\cdot r_b-3(r_a\cdot\widehat D_{ab})
(r_b\cdot\widehat D_{ab})}{D_{ab}^3}\\
&+O\left(\frac{s_a^2s_b+s_as_b^2}{D_{ab}^4}\right),
\end{aligned}
\tag{301}
\]
and hence \(|\mathcal C(\sigma_a,\sigma_b)|\le C s_as_bD_{ab}^{-3}\). This follows by expanding each of the four point-charge interactions about \(C_a,C_b\); the constant and one-block terms cancel by neutrality, the mixed second derivative is
\(\nabla\nabla |D|^{-1}= (3\widehat D\widehat D-I)D^{-3}\), and the third-derivative remainder is bounded on the segment because all charge locations remain at distance at least \(D_{ab}/2\). Likewise, if \(s_a\le |C_a|/2\), then both endpoints \(R_a,x_{\pi(a)}\) are at distance at least \(|C_a|/2\) from the origin, and the mean-value theorem gives
\[
\left|\frac1{|R_a|}-\frac1{|x_{\pi(a)}|}\right|
\le\frac{4s_a}{|C_a|^2}.
\tag{302}
\]

These identities reduce a possible route to (186) to controlling far-pair dipole moments, pairs entering the central region, and the two residual electrons. A sufficient estimate would be
\[
\mathbb E_{\Psi,\pi}\left[
\sum_{s_a\le |C_a|/2}\frac{s_a}{|C_a|^2}
+\sum_{s_a>|C_a|/2}\frac1{|x_{\pi(a)}|}
+\frac1{|y_1|}+\frac1{|y_2|}
\right]\le C,
\tag{303}
\]
uniformly in \(M\), for the relevant near-minimizers (or their conditioned states). Since \(U\) is the sum in (300), (303) would imply \(\langle U\rangle\ge-C\), and therefore (186). But neither (295)--(296) nor the neutral-pair identities prove (303). The pair interactions in (299) have no fixed sign, so isolated hydrogen gaps cannot be applied independently; the collective dipole form must be controlled with its signs intact. For near pairs, the multipole expansion is unavailable and a local charge estimate is still required. Accordingly, neutral pairing is an exact reformulation and a candidate organization of the proof, not a screening theorem.

#### Global conditioning, transition collars, and the remaining host response

The near-minimizer estimate (296) permits a balanced global split without paying a cost proportional to the number of pairs. For any symmetric noisy-observation statistic \(b(Y)\in[0,1]\), choose a median \(t\) and randomize ties so that \(A=\{b(Y)\le t\}\) has probability \(p=1/2\). Both \(A\) and its complement then have probability \(1/2\), and (296), applied to either event, gives
\[
\langle H_M(2)\rangle_{\Psi_A}-E_M,\quad
\langle H_M(2)\rangle_{\Psi_{A^c}}-E_M
\le 2\eta+C_m\ell^{-2}.
\tag{304}
\]
This is a global two-sector partition, not a conditioning of each pair separately. It controls the energy cost, but does not imply that the median \(t\) is small.

For the pairing in (297), define the bad-pair fraction
\[
b(Z)=\mathbb E_\pi\frac1M\sum_{a=1}^M
\mathbf1_{\{F_{R_a}(x_{\pi(a)})>0\}},\qquad
F_R(x)=|x-R|-\frac{|x+m_pR|}{2(m_p+1)}.
\tag{305}
\]
Thus \(F_R(x)>0\) means \(|r|>|C|/2\), where the far-pair multipole expansion cannot be used. The statistic is invariant under relabeling because of the uniform average over injections. If each observed three-vector is displaced by at most \(\sqrt3\ell\), then \(|F_R(Y)-F_R(Z)|\le 5\sqrt3\ell/2\). Consequently,
\[
|b(Y)-b(Z)|
\le\mathbb E_\pi\frac1M\sum_a
\mathbf1_{\{|F_{R_a}(x_{\pi(a)})|\le5\sqrt3\ell/2\}}.
\tag{306}
\]
The constant becomes \(5/2\) if the observation noise is instead supported in a Euclidean ball of radius \(\ell\).

The transition collar in (306) has a dimension-free estimate from electronic kinetic energy alone. Fix \(R\), write \(m=m_p\) and \(a_0=[2(m+1)]^{-1}<1/2\). Away from \(x=R,-mR\),
\[
\nabla F_R(x)=\frac{x-R}{|x-R|}
-a_0\frac{x+mR}{|x+mR|},\qquad
|\nabla F_R|\ge1-a_0>\frac12.
\]
Set \(v_R=\nabla F_R/|\nabla F_R|^2\). Then \(v_R\cdot\nabla F_R=1\), \(\|v_R\|_\infty\le2\), and differentiation of the two unit radial fields gives
\[
|\operatorname{div}v_R(x)|
\le C_m\left(|x-R|^{-1}+|x+mR|^{-1}\right).
\tag{307}
\]
Let \(G_\delta\) be a Lipschitz primitive of \(\mathbf1_{[-\delta,\delta]}\), with \(\|G_\delta\|_\infty\le\delta\). Then
\(\mathbf1_{\{|F_R|\le\delta\}}=v_R\cdot\nabla G_\delta(F_R)\) almost everywhere. Integrating by parts against an electronic \(H^1\) function \(\psi\), using (307), Cauchy--Schwarz, and Hardy's bound
\(\int |x-z|^{-1}|\psi|^2\le2\|\psi\|_2\|\nabla_x\psi\|_2\), yields
\[
\int\mathbf1_{\{|F_R|\le\delta\}}|\psi|^2
\le C_m\delta\,\|\psi\|_2\|\nabla_x\psi\|_2.
\tag{308}
\]
The integration by parts is justified by cutting out the two singular points and a large ball, then removing the cutoffs using Hardy and the \(H^1\) norm.

Apply (308) conditionally in all coordinates other than \(x_i\), and put \(t_i=\|\nabla_{x_i}\Psi\|_2^2\). Each injection uses distinct electron indices, so Cauchy--Schwarz gives
\[
\mathbb E_{\Psi,\pi}\frac1M\sum_a
\mathbf1_{\{|F_{R_a}(x_{\pi(a)})|\le\delta\}}
\le\frac{C_m\delta}{M}\sum_{a=1}^M\sqrt{t_{\pi(a)}}
\le C_m\delta\sqrt{\frac{2\langle T_e\rangle_\Psi}{M}}.
\tag{309}
\]
For the near-minimizers with \(\langle T_e\rangle_\Psi\le C_mN\) from (180), \(N=M+2\), the right side is at most \(C_m\delta\) for \(M\ge1\). Combining (306) and (309) therefore proves
\[
\mathbb E_{\Psi,Y}|b(Y)-b(Z)|\le C_m\ell.
\tag{310}
\]
This controls only the mass in the transition collar. It does not bound the bad-pair fraction \(\mathbb E b(Z)\), which can include pairs well inside \(F_R>0\), nor the Coulomb contribution of those pairs.

There is a useful exact average of the defect--host interaction in (299). With \(W_\pi=\sum_a\mathcal C(\sigma_0,\sigma_a)\), the uniform injection has
\[
\mathbb E_\pi W_\pi
=2V_{0p}-\frac{2M}{N}V_{0e}
-\frac2N V_{pe}+\frac{4M}{N(N-1)}V_{ee},
\qquad N=M+2.
\tag{311}
\]
Indeed, a specified electron is paired with probability \(M/N\), and is residual with probability \(2/N\). For an ordered pair of distinct electrons \(i,k\), the probability that \(i\) is paired and \(k\) residual is \(2M/[N(N-1)]\); summing over ordered pairs produces the last coefficient in (311).

The host stability inequality, valid configurationwise and then in expectation, is
\[
T_p+T_e+V_{pp}+V_{ee}-V_{pe}\ge-C_mN.
\tag{312}
\]
Using it to bound \(-2V_{pe}/N\) in (311) leaves the coefficient
\[
\frac{4M}{N(N-1)}-\frac2N
=\frac{2(N-3)}{N(N-1)}\ge0
\quad(M\ge1)
\]
on \(V_{ee}\), as well as the nonnegative leftover
\(2(1-M/N)V_{0e}=4V_{0e}/N\). Hence, if \(\langle T_p+T_e+V_{pp}\rangle_\Psi\le C_mN\), then
\[
\mathbb E_\pi\langle W_\pi\rangle_\Psi
\ge2\langle V_{0p}-V_{0e}\rangle_\Psi-C_m.
\tag{313}
\]
The required extensive kinetic and proton-repulsion bounds hold for the near-minimizers considered here: fixed-nuclei electronic stability gives \(H_M^{(+2)}\ge T_p-C_mN\), while \(E_M\le0\) and \(\langle H_M^{(+2)}\rangle\le E_M+\eta\) give \(\langle T_p\rangle\le C_mN+\eta\); the electronic kinetic bound is (180), and (185) controls \(V_{pp}\). Formula (313) is a signed bookkeeping reduction, not a lower bound on \(W_\pi\) independent of \(U=V_{0p}-V_{0e}\). In particular, it does not prove (186).

The field generated by a separated neutral defect has a uniform square-sum bound under explicit geometry. Let \(\tau\) be a neutral finite signed measure supported in \(B_L\), with \(M_1(\tau)=\int|z|\,d|\tau|(z)<\infty\), and let centers satisfy \(|c_i-c_j|\ge d\), \(|c_j|\ge R_0\ge2L+d\). For \(v(x)=|x|^{-1}\), neutrality gives
\[
E_j=-\nabla V_\tau(c_j)
=-\int[\nabla v(c_j-z)-\nabla v(c_j)]\,d\tau(z),
\quad
|E_j|\le C M_1(\tau)|c_j|^{-3}.
\]
The balls \(B(c_j,d/2)\) are disjoint and lie outside \(B_{R_0/2}\). On each such ball \(|x|\) is comparable to \(|c_j|\), so comparison with the integral of \(|x|^{-6}\) yields
\[
\sum_j|E_j|^2
\le C\frac{M_1(\tau)^2}{d^3R_0^3}.
\tag{314}
\]
If, in addition, neutral block measures \(\eta_j\) are supported in \(B_a(c_j)\), have total variation at most \(Z_*\), and \(R_0\ge2(L+a)+d\), write \(p_j=\int(x-c_j)\,d\eta_j(x)\). Taylor expansion gives
\[
\int V_\tau\,d\eta_j=-E_j\cdot p_j+\mathcal R_j.
\]
The constant term vanishes by neutrality of \(\eta_j\); for the remainder, neutrality of \(\tau\) also gives
\[
D^2V_\tau(x)=\int[D^2v(x-z)-D^2v(x)]\,d\tau(z),
\quad |D^2V_\tau(x)|\le C M_1(\tau)|x|^{-4}.
\]
Therefore \(|\mathcal R_j|\le C Z_*a^2M_1(\tau)|c_j|^{-4}\). The same disjoint-ball comparison with \(|x|^{-4}\) proves
\[
\left|\sum_j\mathcal R_j\right|
\le C\frac{Z_*a^2M_1(\tau)}{d^3R_0}.
\tag{315}
\]
These estimates establish square-summability of the applied fields and a summable exact-Coulomb multipole remainder in the separated, neutral, confined regime.

To turn (314) into a uniform energy cost, one still needs the centered response estimate (192) for the *interacting* host, measured above its own spectral bottom; the independent-block inequality (4.1) pays with excitation above isolated atoms and is not interchangeable with that host excess. Under (192), spectral perturbation gives
\[
E_F(1)-E_F(0)-E_F'(0)\ge-C_{\rm resp}\sum_j|E_j|^2,
\]
so (314)--(315) control the centered polarization and the multipole remainder. A permanent linear term remains. It vanishes for an odd source field against a simple inversion-symmetric host ground state; for an even neutral source with zero dipole, its field is \(O(M_2(\tau)|c_j|^{-4})\) and is absolutely summable under the same packing hypothesis. Neither symmetry nor these separated-support assumptions hold automatically for the mobile Coulomb problem. The missing uniform interacting-host response, mobile-center separation, localization of the two residual electrons, and control of close pairs remain necessary; none of (304)--(315) alone proves (186).

## 5. Exterior polarization: a conditional block route

### 5.1 Parity separates two far-field problems

Suppose a localized neutral defect distribution \(\tau\), supported in \(B_L\), is neutral in each configuration. Decompose it about the source into

$$
\tau_{\rm o}(x)=\frac{\tau(x)-\tau(-x)}2,\qquad
\tau_{\rm e}(x)=\frac{\tau(x)+\tau(-x)}2.
\tag{22}
$$

Both components are neutral. The even component has zero dipole, so its first possible far-field moment is quadrupolar; the odd component may have a dipole. If exterior block centers \(c_j\) are separated by at least \(d\) and lie beyond \(2L\), the multipole expansion gives

$$
|\nabla V_{\tau_{\rm e}}(c_j)|
\le C\frac{M_2(\tau_{\rm e})}{|c_j|^4},
\qquad
\sum_j|\nabla V_{\tau_{\rm e}}(c_j)|
\le C\frac{M_2(\tau_{\rm e})}{d^3L}.
\tag{23}
$$

Since \(M_2(\tau_{\rm e})\le L^2\|\tau\|_{\rm TV}\), the even-field contribution is bounded by a polynomial in \(L\) times the local charge count. This is compatible with the scale-dependent error in (19), provided the block construction supplies the stated separation and moment bounds. It controls only the far field; it does not estimate the transition collar.

The odd component produces a dipole field of order \(|c_j|^{-3}\). Its squared field is summable over separated centers, but its absolute sum need not be. Reflection symmetry of the exterior Hamiltonian can make the permanent odd-field expectation vanish in an inversion-invariant reference state. It does not make the expectation vanish in each conditional sector. The deviation from the symmetric reference must be paid for by a relative excitation energy.

### 5.2 Independent mobile hydrogen blocks

For a hydrogen atom with proton mass \(m_j\ge m_p\), define its center of mass \(C_j\), relative coordinate \(r_j=x_j-R_j\), and reduced mass

$$
\mu_j=\frac{m_j}{m_j+1}.
$$

The kinetic energy separates exactly:

$$
T_j=-\frac{\Delta_{C_j}}{2(m_j+1)}
-\frac{\Delta_{r_j}}{2\mu_j}.
\tag{24}
$$

The internal ground-state energy is \(-\mu_j/2\), the first excited level is \(-\mu_j/8\), and the internal excitation gap is \(3\mu_j/8\). Thus a common lower gap is \(g_*=3\mu_p/8>0\), where \(\mu_p=m_p/(m_p+1)\). The isolated-atom static polarizability scales as \(9/(2\mu_j^3)\). The center-of-mass kinetic form is positive and may be dropped in a lower bound **after** the internal comparison is uniform in the center coordinates. This is not a clamped-proton approximation; it is an internal-coordinate estimate. Localization errors, inter-block interactions, and electron exchange must still be accounted for.

Consider first independent confined neutral blocks with internal ground projections \(P_j\), \(Q_j=1-P_j\), and bounded dipole operators \(d_j\), with \(P_jd_jP_j=0\) and \(\|d_j\|\le D_0\). Suppose

$$
h_j-e_j\ge g_*Q_j.
\tag{25}
$$

For any normalized joint state, including entangled states, put \(q_j=\langle Q_j\rangle\). Decomposing into \(P_j\) and \(Q_j\) components gives

$$
|\langle d_j\rangle|\le D_0(2\sqrt{q_j}+q_j)
\le 3D_0\sqrt{q_j}.
$$

Consequently, for an external field \(\mathbf E=(E_j)\),

$$
\left|\left\langle\sum_j E_j\cdot d_j\right\rangle\right|^2
\le \frac{9D_0^2}{g_*}\|\mathbf E\|_{\ell^2}^2
\left\langle\sum_j(h_j-e_j)\right\rangle.
\tag{26}
$$

This proves collective dipole control for independent blocks without assuming a product state. The proof uses a sum of independent internal gaps; it does not apply unchanged to interacting blocks.

### 5.3 A bilateral bound for separated dipoles

The auxiliary supplement to Article III proves the one-sided stability estimate for separated classical dipoles. A stronger **bilateral** estimate follows from the same Coulomb-smearing idea, but not from simultaneously reversing all dipoles. Let \(c_j\) be a finite family of centers with \(|c_i-c_j|\ge d\), and let

$$
V_{ij}(p_i,p_j)
=\frac{p_i\cdot p_j-3(p_i\cdot\widehat r_{ij})(p_j\cdot\widehat r_{ij})}
{|r_{ij}|^3},
\qquad r_{ij}=c_i-c_j.
\tag{27}
$$

Choose a smooth radial probability density \(\rho_s\) supported in a ball of radius \(s=d/3\), and set

$$
P(x)=\sum_jp_j\rho_s(x-c_j),\qquad \sigma=-\operatorname{div}P.
\tag{28}
$$

The supports are disjoint. Fourier representation of the Coulomb energy and \(|k\cdot\widehat P(k)|^2/|k|^2\le|\widehat P(k)|^2\) give

$$
0\le D(\sigma,\sigma)\le 4\pi\|P\|_2^2
\le C d^{-3}\sum_j|p_j|^2.
\tag{29}
$$

Outside each smearing ball, the potential is exactly the point-dipole potential by radiality and Newton's theorem. Thus the cross terms are the point-dipole interactions, while each self-energy scales as \(d^{-3}|p_j|^2\). Since

$$
D(\sigma,\sigma)=\sum_jD(\sigma_j,\sigma_j)
+2\sum_{i<j}V_{ij}(p_i,p_j),
$$
positivity and the upper bound in (29) imply

$$
\left|\sum_{i<j}V_{ij}(p_i,p_j)\right|
\le C d^{-3}\sum_j|p_j|^2.
\tag{30}
$$

Equivalently, the symmetric block matrix \(\mathbb T\) with off-diagonal blocks
\[
T_{ij}=\frac{I-3\widehat r_{ij}\otimes\widehat r_{ij}}{|r_{ij}|^3}
\]
satisfies

$$
\|\mathbb T\|_{\ell^2\to\ell^2}\le Cd^{-3},
\qquad
\|\mathbb T\|_{\rm HS}^2
=\sum_{i\ne j}\frac6{|r_{ij}|^6}
\le Cn d^{-6}.
\tag{31}
$$

The second bound follows by packing separated centers in dyadic shells. For dipole coordinates confined to the block sectors, which commute between distinct blocks, the same pointwise quadratic-form estimate applies. It is not an operator bound for unconfined, unbounded hydrogen dipoles. The earlier sign-flip argument remains invalid: the smearing proof is the independent reason a bilateral classical bound holds. Nor does (30) by itself control the energy relative to a quantum exterior ground state; a local \(\sum_j|d_j|^2\) cost cannot simply be discarded.

### 5.4 Harmonic and low-order perturbative diagnostics

The collective harmonic model shows exactly what a successful response estimate would look like. Let

$$
H_{\rm osc}
=\frac12\sum_j P_j^2
+\frac12\sum_{i,j}q_i\cdot K_{ij}q_j-\sum_jE_j\cdot q_j,
\qquad K=\Omega^2+\mathbb T,
$$

where \(\Omega^2\) is the positive diagonal matrix of local oscillator stiffnesses. If
\(\|\Omega^{-1}\mathbb T\Omega^{-1}\|\le\kappa<1\), then
\(K\ge(1-\kappa)\Omega^2\), and completing the square gives the exact ground-energy response

$$
\Delta E_{\rm osc}
=-\frac12 E^{\mathsf T}K^{-1}E
\ge-\frac{\|\Omega^{-1}E\|^2}{2(1-\kappa)}.
\tag{32}
$$

The bound is independent of the number of blocks and permits collective coupling. For the zero-field energy shift, specialize to a common local stiffness \(\Omega=\omega I\). If \(\|\mathbb T\|<\omega^2\), the exact oscillator ground energy has the expansion

$$
E_{\rm osc}(\mathbb T)-E_{\rm osc}(0)
=\frac{\omega}{2}\sum_{s=2}^{\infty}
{1/2\choose s}\omega^{-2s}\operatorname{Tr}(\mathbb T^s).
$$

The \(s=1\) term vanishes because \(\mathbb T\) has zero diagonal. The bound
\(|\operatorname{Tr}(\mathbb T^s)|\le\|\mathbb T\|^{s-2}\|\mathbb T\|_{\rm HS}^2\), together with (31), gives a total shift \(O(n d^{-6})\) when the normalized coupling is small. For unequal local stiffnesses the response formula above remains valid, but this simple trace expansion does not follow from a binomial expansion in \(\mathbb T\). These are exact checks for a quadratic model, not theorems about hydrogen.

The same model gives a direct field-versus-excitation estimate. For
\[
H_s=\frac12p^{\mathsf T}p+\frac12q^{\mathsf T}Aq-sf^{\mathsf T}q,\qquad
H_0=H_s\big|_{s=0},\qquad A=K\ge\kappa I,
\]
observe the quadratic field \(F(q)=\|Lq\|^2\), with \(\operatorname{Tr}(LL^*)\le C_L\). The displaced oscillator ground state has mean \(sA^{-1}f\) and covariance \(\frac12A^{-1/2}\), while its excitation energy relative to the zero-field ground state is \(\frac{s^2}{2}f^{\mathsf T}A^{-1}f\). Consequently,
\[
\begin{aligned}
\langle F\rangle_s
&=s^2\|LA^{-1}f\|^2
+\frac12\operatorname{Tr}(LA^{-1/2}L^*),\\
\langle H_0-E_0\rangle_s
&=\frac{s^2}{2}f^{\mathsf T}A^{-1}f .
\end{aligned}
\tag{356}
\]
Using \(\|LA^{-1}f\|^2\le\|L\|^2\kappa^{-1}f^{\mathsf T}A^{-1}f\) and the covariance bound gives
\[
\boxed{
\langle F\rangle_s
\le\frac{C_L}{2\sqrt\kappa}
+\frac{2\|L\|^2}{\kappa}\langle H_0-E_0\rangle_s,
\qquad
\langle H_0-E_0\rangle_s
\ge\frac{\kappa}{2\|L\|^2}\langle F\rangle_s
-\frac{C_L\sqrt\kappa}{4\|L\|^2}.
}
\tag{357}
\]
This proves the desired form of field control for the finite-dimensional quadratic model, including its reference-state fluctuations. The constant in the rearranged inequality follows by multiplying the covariance contribution by \(\kappa/(2\|L\|^2)\); no such estimate is established here for the interacting mobile Coulomb host.

There is a related finite-order signal in a fixed-center, confined-block perturbation calculation about the product state \(\Omega_0=\bigotimes_j\phi_j\) of isolated \(1s\) blocks. For the dipole interaction \(V=\sum_{i<j}d_i\cdot T_{ij}d_j\), radial symmetry gives \(\langle\Omega_0,V\Omega_0\rangle=0\). The second-order correction is

$$
E^{(2)}
=-\sum_{i<j}
\left\langle\phi_i\phi_j,\,
V_{ij}(\Delta_i+\Delta_j)^{-1}V_{ij}
\phi_i\phi_j\right\rangle,\qquad
\Delta_j=h_j-E_j\ \text{on the excited subspace}.
$$

Each term is nonpositive, and the gap \(\Delta_i+\Delta_j\ge2g_*\) and finite ground-state dipole moments give \(-C|r_{ij}|^{-6}\le E_{ij}^{(2)}\le0\). Packing therefore bounds the total second-order correction by \(Cn d^{-6}\). At third order, parity removes a triple interaction on the same pair; the first nonzero connected geometry is a triangle of three blocks, of Axilrod–Teller–Muto type. For completeness, with \(R=|r_{ij}|\), a dyadic split into regions near \(i\), near \(j\), and far from both gives

$$
\sum_{k\ne i,j}\frac1{|r_{ik}|^3|r_{jk}|^3}
\le C d^{-3}R^{-3}\bigl(1+\log(R/d)\bigr).
$$

Multiplying by the remaining \(R^{-3}\) edge and summing over \(j\) gives an absolute triangle sum \(O(n d^{-9})\). At fourth order, connected even-degree graphs include cycles and repeated edges; their spatial kernels are summable at that fixed order, though a full tensor-contraction proof is still required before treating the coefficient bound as established.

These are finite-order diagnostics, not a uniform expansion theorem for the mobile Coulomb exterior. The center-of-mass variables, exact multipole remainders, and the number of connected tensor contractions must be controlled; at high order that combinatorial growth could defeat the spatial decay. The proposed all-orders target

$$
|a_s|\le n C_0^s d^{-3s}\quad(s\ge2)
\tag{33}
$$

is therefore a conjectural linked-cluster estimate. The matrix bounds (31) control cycle factors but do not alone bound all higher atomic correlation tensors or prove convergence.

### 5.5 Interacting-block response: open target and a one-dimensional closure

For the full exterior, the desired estimate is a centered relative-polarization inequality. Let \(\Omega_{\rm int}\) be a normalized interacting ground state and define the permanent field response
\(m_{\mathbf E}=\langle\Omega_{\rm int},W_{\mathbf E}\Omega_{\rm int}\rangle\) and
\(W_{\mathbf E}^{\circ}=W_{\mathbf E}-m_{\mathbf E}\). A candidate estimate is

$$
\left|\left\langle W_{\mathbf E}^{\circ}\right\rangle_\Phi\right|^2
\le C_{\rm pol}\|\mathbf E\|_{\ell^2}^2
\langle\Phi,(H_{\rm int}-E_{\rm int})\Phi\rangle,
\tag{34}
$$

where \(H_{\rm int}\) is the **interacting** exterior Hamiltonian and \(E_{\rm int}\) its own bottom. Centering is necessary: with \(W_{\mathbf E}\) uncentered, (34) evaluated on \(\Phi=\Omega_{\rm int}\) would force \(m_{\mathbf E}=0\), which is not guaranteed by symmetry in a conditional sector. The centered estimate would imply

$$
\langle H_{\rm int}-E_{\rm int}+W_{\mathbf E}^{\circ}\rangle_\Phi
\ge -\frac{C_{\rm pol}}4\|\mathbf E\|_{\ell^2}^2.
\tag{35}
$$

This only controls the response about the interacting reference. The permanent term \(m_{\mathbf E}\) must be bounded or canceled separately when comparing with the defect-coupled exterior. Equation (34) is a candidate coercivity lemma, not an established consequence of the isolated hydrogen gap. A coupled-block ground state can have extensive excitation relative to isolated blocks while having zero excess relative to the interacting bottom. A proof must therefore control the *connected* response of the interacting exterior, as well as its permanent field.

The corresponding energy-shift estimate must also subtract the permanent response. For \(E(s)=\inf\sigma(H_{\rm int}+sW_\tau)\), an estimate \(E(s)-E(0)\ge-Cs^2M_1(\tau)^2\) for both signs of every neutral \(\tau\) would, by differentiability at \(s=0\), give \(\langle\Omega_{\rm int},W_\tau\Omega_{\rm int}\rangle=0\). No such symmetry is assumed here. The appropriate target is instead
\[
E(\tau)-E(0)-\langle\Omega_{\rm int},W_\tau\Omega_{\rm int}\rangle
\ge -C_{\rm pol}\sum_j\|W_{\tau,j}\|^2.
\]

A Feshbach strategy is conceivable in a sufficiently dilute, confined-block sector. With \(P=\bigotimes_jP_j\), \(Q=1-P\), and \(V\) the inter-block coupling, its formal effective operator is

$$
H_{\rm eff}(z)=PHP-PHQ\,[Q(H-z)Q]^{-1}QHP.
\tag{36}
$$

The internal gap helps control the \(Q\)-channel, and pair excitations suggest second-order \(r^{-6}\) interactions. A Schrieffer–Wolff organization could separate pair creation/annihilation from excitation-hopping terms; (31) controls the dipole-truncated hopping matrix, but not the full shifted resolvent or its higher-order remainders. The central issue is to bound that resolvent uniformly in the block count after accounting for the interacting, dressed exterior ground energy. The isolated-atom gap alone does not do this. Higher multipoles decay faster and are summable under separation, but the center motion and exact remainder still need control. For fixed-center, finite-dimensional neutral blocks on a one-dimensional chain, a centered response theorem with exact Coulomb interactions is proved below; it does not supply this estimate for the mobile exterior. The existing electrostatic result for classical separated dipoles is one-sided:

$$
\sum_{i<j}V_{ij}\ge -C_*d^{-3}\sum_j|p_j|^2.
\tag{37}
$$

Replacing every \(p_j\) by \(-p_j\) still cannot reverse this inequality; however, the independent smearing argument in Section 5.3 does establish the stronger bilateral classical matrix bound. Neither classical bound proves the required relative quantum estimate. Any Feshbach proof still needs a uniform control of connected excitation clusters and the multipole remainder.

There is already a useful exact intermediate estimate in the Article III auxiliary supplement. In a fixed sector of confined, separated neutral blocks, let \(W_j\) be the exact Coulomb interaction of block \(j\) with a localized defect, after subtracting the constant at its center. Radiality of the reference block gives \(P_jW_jP_j=0\); geometric separation gives \(\sum_jw_j^2<\infty\) for bounds \(\|W_j\|\le w_j\). For \(t_j=\|(1-P_j)\Psi\|\),

$$
|\langle W_{\rm far}\rangle_\Psi|
\le3\Big(\sum_jw_j^2\Big)^{1/2}\Big(\sum_jt_j^2\Big)^{1/2},
\qquad
\pm W_{\rm far}\le
\eta\sum_j(H_j-e_j)+\frac{9}{4\eta\Delta}\sum_jw_j^2,
\tag{38}
$$

provided \(H_j-e_j\ge\Delta(1-P_j)\). This controls the exact far-field interaction, not merely its dipole truncation, in that sector. It is still measured against isolated block energies. The two-level coupled-block example in the auxiliary supplement shows why their total excitation cost cannot be bounded by a constant plus the excess over the interacting bottom. For the original mobile precursor, the missing comparison remains a relative-response estimate together with control of permanent fields, charged sectors, and the transition collar.

There are further obstacles before (34) reaches the original system: construct the neutral blocks in the mobile, antisymmetric state; control proton blocks that are close or charged; pay the transition collar; and keep all constants uniform in the number of blocks and proton masses. The parity split and center-of-mass separation help organize these terms, but do not solve them.

#### A uniform theorem for fixed-center finite-dimensional neutral blocks

The preceding obstruction does not rule out a theorem for a truncated block model. We now state and prove such a result, carefully separating it from mobile hydrogen. Let \(\Gamma_N=\{1,\ldots,N\}\) be a one-dimensional chain with its index metric \(|i-j|\), and fix centers \(c_j=c_0+jd\,\widehat e\) on a line. Each block has a fixed finite-dimensional Hilbert space \(\mathcal H_j\) contained entirely in its neutral sector. Let \(h_j\) be a uniformly bounded self-adjoint onsite Hamiltonian, shifted so that it has a unique normalized ground vector \(\phi_j\) at energy zero, with
\[
h_j\ge g(1-P_j),\qquad P_j=|\phi_j\rangle\langle\phi_j|,
\]
uniformly in \(j\), with a uniform bound \(C_0\) on the weighted onsite interaction norm used in the stability theorem. Let \(d_j^\alpha\), \(\alpha=1,2,3\), be the bounded components of the block dipole, with \(P_jd_j^\alpha P_j=0\), and set
\[
D_{\rm blk}:=\sup_j\sup_{|u|=1}\left\|\sum_{\alpha=1}^3u_\alpha d_j^\alpha\right\|<\infty.
\]
All operators act within \(\mathcal H_j\), so the model contains no locally charged states. Define
\[
H_N=\sum_{j=1}^N h_j+\mathcal V_N,\qquad
\mathcal V_N=\sum_{i<j}V_{ij},\qquad
V_{ij}=\sum_{\alpha,\beta=1}^3
d_i^\alpha (T_{ij})_{\alpha\beta}d_j^\beta,
\quad
T_{ij}=\frac{I-3\widehat r_{ij}\otimes\widehat r_{ij}}
{d^3|i-j|^3}.
\]
The tensor has nuclear norm \(4/(d^3|i-j|^3)\). Its singular-value decomposition into rank-one tensors, each of which contracts with a dipole component \(u\cdot\mathbf d_j\) of norm at most \(D_{\rm blk}\), gives
\(\|V_{ij}\|\le4D_{\rm blk}^2d^{-3}|i-j|^{-3}\). Choose \(p=3/2\), so \(1<p<3-1\), the interval required for a two-site \(r^{-3}\) interaction on a one-dimensional geometry by the polynomial stability theorem. With \(\kappa_0\) and the cell constants of that theorem fixed for the chain geometry, assume the onsite interaction has uniform weighted norm \(\|\Phi_{0,N}\|^\#_{3/2;\kappa_0}\le C_0\). Its perturbation norm obeys
\[
\|\mathcal V_N\|^\#_{3/2;\kappa_0}
=\sup_{i\in\Gamma_N}\sum_{X\ni i}
e^{\kappa_0|X|}(1+\operatorname{diam}X)^{3/2}
\|\mathcal V_N(X)\|
\le C_{\rm dip}d^{-3},
\quad
C_{\rm dip}:=8e^{2\kappa_0}D_{\rm blk}^2
\sum_{n=1}^{\infty}\frac{(1+n)^{3/2}}{n^3}<\infty.
\tag{101}
\]
Here the diameter is in the index metric. The factor \(8\) accounts for the two directions along the chain and the tensor nuclear norm. The series converges because its summand is \(O(n^{-3/2})\).

Let \(C_*^{\rm T}\) denote the constant called \(C_*\) in Teufel's polynomial gap-stability theorem for product-ground-state spin systems, with \(p=3/2\), one-dimensional chain geometry, the uniform onsite norm \(C_0\), gap \(g\), and fixed local dimension [T1,T2]. It depends on those data but is not evaluated numerically. Set
\[
d_*:=\left(\frac{4C_*^{\rm T}C_{\rm dip}}{g}\right)^{1/3}.
\tag{102}
\]
The product ground state of \(\sum_jh_j\) has excitation-number bound \(\sum_jh_j\ge g\sum_j(1-P_j)\), so Theorem 3.9(b) applies with the stated uniform onsite norm and finite local dimension. Then, for every \(d\ge d_*\), the unique ground state of \(H_N\) has gap
\(\gamma_N:=\inf(\sigma(H_N)\setminus\{E_N\})-E_N\ge3g/4\), uniformly in \(N\). Indeed, \(C_*^{\rm T}\|\mathcal V_N\|^\#_{3/2;\kappa_0}\le g/4\). Apply the stability theorem to the path \(\sum_jh_j+\lambda\mathcal V_N\), \(0\le\lambda\le1\): its gap lower bound is \(g-C_*^{\rm T}\lambda\|\mathcal V_N\|^\#_{3/2;\kappa_0}\ge3g/4\). Since each \(\Gamma_N\) is finite, the product-state GNS representation is the usual finite-volume representation and its GNS gap is the spectral gap above \(E_N\). The geometric, onsite, and interaction-norm bounds used here are uniform over all finite intervals \(\Gamma_N\), so the resulting constant is independent of \(N\). Formula (102) is explicit in the theorem's constants, but not numerically evaluable until \(C_*^{\rm T}\) is evaluated.

We next derive the susceptibility estimate. For the one-dimensional chain, the interaction exponent is \(\alpha=3>2D\), \(D=1\). The Wang–Hazzard ground-state correlation theorem therefore gives the two-body correlation exponent \(\alpha_2=\alpha=3\) [WH1]. Applying it to the nine component pairs of the bounded dipoles and absorbing their finite-dimensional factor into \(K_{\rm WH}\), there are a fixed polynomial \(P_{\rm WH}\) (of degree at most two) and a constant \(K_{\rm WH}\), uniform in \(N\) and \(d\ge d_*\), such that
\[
\mathsf C_{ij}
:=\left(
\frac12\left\langle
\{\delta d_i^\alpha,\delta d_j^\beta\}
\right\rangle
\right)_{\alpha,\beta=1}^3,
\qquad
\|\mathsf C_{ij}\|_{\rm op}
\le K_{\rm WH}
\frac{P_{\rm WH}(\log(1+|i-j|))}
{(1+|i-j|)^3},\quad i\ne j,
\]
where \(\delta d_j^\alpha=d_j^\alpha-\langle d_j^\alpha\rangle\). For \(i\ne j\), operators on different blocks commute, so this is the connected correlation matrix. Uniformity follows because the local dimension, interaction norm, and gap lower bound are uniform. The diagonal covariance block satisfies \(\|\mathsf C_{ii}\|_{\rm op}\le3D_{\rm blk}^2\). Thus the absolute block-row sums are bounded by
\[
\sup_i\sum_j\|\mathsf C_{ij}\|_{\rm op}
\le C_{\rm row}:=
3D_{\rm blk}^2+2K_{\rm WH}\sum_{n=1}^{\infty}
\frac{P_{\rm WH}(\log(1+n))}{(1+n)^3}<\infty,
\tag{103}
\]
independently of \(N\); convergence follows from the cubic denominator and the logarithmic polynomial.

For \(\mathbf E_j\in\mathbb R^3\), put \(W_{\mathbf E}=\sum_j\mathbf E_j\cdot\mathbf d_j\), and define the static susceptibility at zero field by
\[
\chi_N(\mathbf E)
=2\left\langle W_{\mathbf E}^{\circ}\Omega_N,\,
(H_N-E_N)_{\perp}^{-1}W_{\mathbf E}^{\circ}\Omega_N\right\rangle,
\qquad
W_{\mathbf E}^{\circ}=W_{\mathbf E}
-\langle\Omega_N,W_{\mathbf E}\Omega_N\rangle.
\]
The gap gives \((H_N-E_N)_{\perp}^{-1}\le(4/3g)P_{\perp}\), so
\[
\chi_N(\mathbf E)
\le\frac{8}{3g}\operatorname{Var}_{\Omega_N}(W_{\mathbf E})
\le\frac{8C_{\rm row}}{3g}
\sum_{j=1}^N|\mathbf E_j|^2.
\tag{104}
\]
The second inequality is the Schur bound for the self-adjoint block covariance matrix \((\mathsf C_{ij})\), using (103). This proves both asserted estimates for the finite-dimensional, fixed-center, one-dimensional neutral-block chain.

The external inputs are substantive: the gap comes from Teufel's product-ground-state stability theorem and its companion polynomial-propagation result; the summable spatial covariance comes from Wang–Hazzard. We prove here the model-norm estimate, the explicit \(d_*\) reduction, and the susceptibility consequence, not the proofs of those external theorems. The two Teufel papers are arXiv preprints, not peer-reviewed publications; Wang–Hazzard is published in *PRX Quantum*. In particular, this argument does not apply to arbitrary three-dimensional center sets: for \(r^{-3}\), the required condition \(\alpha>2D\) and the above row summability hold here because the block geometry is one-dimensional.

#### Centered response for a fixed-center chain with exact Coulomb interactions

The preceding chain estimate is not limited to dipole-truncated block interactions. For each finite \(N\), take fixed centers \(c_j=c_0+jd\,\widehat e\) on a line and finite-dimensional local Hilbert spaces \(\mathcal H_j\), restricted to neutral sectors. Let \(\eta_j\) be an operator-valued block charge measure, with \(\eta_j(\mathbb R^3)=0\) as an operator and total variation bounded by \(Z_*\) in operator norm. Its support lies in \(B_a(c_j)\). Let \(h_j\) have a unique ground state at energy zero and satisfy \(h_j\ge g(1-P_j)\), with the same uniform onsite-norm and local-dimension bounds used above. Restore the exact Coulomb interaction
\[
V_{ij}=\iint\frac{d\eta_i(x)\,d\eta_j(y)}{|x-y|},
\qquad H_N(0)=\sum_jh_j+\sum_{i<j}V_{ij}.
\]
Neutrality permits subtracting the constant and linear Taylor terms in each variable. Since \(\|D^2v(x)\|\le C|x|^{-3}\), this gives
\[
\|V_{ij}\|\le C Z_*^2a^2|c_i-c_j|^{-3}.
\]
Consequently, the weighted interaction norm used in (101) is bounded by
\[
\|\mathcal V_N\|^\#_{3/2;\kappa_0}
\le C_{\rm ex}d^{-3}
\sum_{n=1}^{\infty}\frac{(1+n)^{3/2}}{n^3}.
\]
The series converges. Define
\[
d_{\rm ex,*}:=
\left(
\frac{4C_*^{\rm T}C_{\rm ex}}{g}
\sum_{n=1}^{\infty}\frac{(1+n)^{3/2}}{n^3}
\right)^{1/3}.
\]
Applying the same stability theorem as in (102) [T1,T2], every \(d\ge\max\{4a,d_{\rm ex,*}\}\) gives a simple ground state \(\Omega_N\) and a gap at least \(3g/4\), uniformly in \(N\).

Let \(\tau\) be a neutral charge distribution supported in \(B_L\), and set
\[
V_\tau(y)=\int\frac{d\tau(z)}{|y-z|},\qquad
M_1(\tau)=\int |z|\,d|\tau|(z),\qquad
W_\tau=\sum_jW_j,\quad
W_j=\int V_\tau(x)\,d\eta_j(x).
\]
If \(R_*\ge2(L+a)\) and \(|c_j|\ge R_*\), block neutrality and the mean-value theorem yield
\[
w_j:=\|W_j\|\le C Z_*aM_1(\tau)|c_j|^{-3}.
\]
For centers on a line, shell counting gives
\[
\sum_j|c_j|^{-3}\le C\left(R_*^{-3}+\frac1{dR_*^2}\right),\qquad
\sum_j|c_j|^{-6}\le C\left(R_*^{-6}+\frac1{dR_*^5}\right).
\]
Take \(R_*\ge d\), and then increase it if needed so that
\(\|W_\tau\|\le\sum_jw_j\le g/8\). The min–max principle implies
\[
\operatorname{gap}(H_N(s))\ge g/2,\qquad
H_N(s)=H_N(0)+sW_\tau,\quad 0\le s\le1.
\]
The Wang–Hazzard correlation bound [WH1] applies uniformly to these finite-dimensional one-dimensional systems: the interaction decays as \(r^{-3}\), the gap is uniform along the path, and the added field is a uniformly bounded onsite term. Thus, for a fixed polynomial \(P\) of degree at most two and a constant \(K\) independent of \(N,s\),
\[
\left|\operatorname{Cov}_{\Omega_N(s)}(W_i,W_j)\right|
\le K w_iw_j
\frac{P(\log(1+|i-j|))}{(1+|i-j|)^3},\quad i\ne j,
\qquad
\operatorname{Var}_{\Omega_N(s)}(W_i)\le w_i^2.
\]
The kernel is summable. Using \(2w_iw_j\le w_i^2+w_j^2\) therefore gives
\[
\operatorname{Var}_{\Omega_N(s)}(W_\tau)\le C_{\rm row}\sum_jw_j^2
\]
with \(C_{\rm row}\) independent of \(N,s\). For the simple ground-state energy \(E_N(s)=\inf\sigma(H_N(s))\), the second-derivative formula and the gap \(g/2\) give
\[
-E_N''(s)\le \frac4g\operatorname{Var}_{\Omega_N(s)}(W_\tau).
\]
Integrating twice, and using \(E_N'(0)=\langle\Omega_N,W_\tau\Omega_N\rangle\), proves
\[
E_N(1)-E_N(0)-\langle\Omega_N,W_\tau\Omega_N\rangle
\ge-\frac{2C_{\rm row}}g\sum_jw_j^2
\ge-C\frac{Z_*^2a^2M_1(\tau)^2}{g\,d\,R_*^5}.
\]
This is a centered, uniform response estimate for a fixed-center, one-dimensional chain of finite-dimensional neutral blocks with the *full* Coulomb interaction. It controls the energy change to all orders through the path-wide gap and correlation bounds; the pairwise second-order geometric estimates are not needed. It does not prove the statewise coercivity inequality (34), and it does not cover three-dimensional arrangements, mobile centers, locally charged sectors, electron exchange, or the original mobile hydrogen host.

### 5.6 An active dipolar gap and excitation-relative energy

A gap for the full exterior Hamiltonian may fail because of center-of-mass or other soft modes. The perturbation argument only needs a gap on the part of the spectrum seen by the relevant field observable. This distinction can be stated exactly, but the needed lower bound on that active spectrum is a new hypothesis, not a consequence of the isolated-atom gap.

Let \(H_t\) have a normalized simple ground state \(\Omega_t\) and energy \(E_t\), along a perturbation path \(H_t=H_0+tW\). Center \(W\) by setting \(W_t^\circ=W-\langle\Omega_t,W\Omega_t\rangle\), and define its spectral measure for \(H_t-E_t\):

$$
\mu_t(B)=
\left\langle W_t^\circ\Omega_t,\,
\mathbf 1_B(H_t-E_t)W_t^\circ\Omega_t\right\rangle,
\qquad B\subset(0,\infty).
\tag{39}
$$

The static susceptibility is \(\chi_t(W)=2\int s^{-1}\,d\mu_t(s)\). For a real smooth multiplication probe \(W=\sum_a q_a\varphi(z_a)\), the double-commutator (TRK) sum rule is

$$
2\int_0^\infty s\,d\mu_t(s)
=\left\langle[W,[H_t,W]]\right\rangle_{\Omega_t}
=\sum_a\frac{q_a^2}{m_a}
\left\langle|\nabla\varphi(z_a)|^2\right\rangle_{\Omega_t}.
\tag{40}
$$

If, uniformly along the path, \(\mu_t((0,\gamma_{\rm dip}))=0\) for some \(\gamma_{\rm dip}>0\), then

$$
\chi_t(W)\le
\gamma_{\rm dip}^{-2}
\sum_a\frac{q_a^2}{m_a}
\left\langle|\nabla\varphi(z_a)|^2\right\rangle_{\Omega_t}.
\tag{41}
$$

This is a sufficient response bound that does not require a gap for modes orthogonal to \(W_t^\circ\Omega_t\). The path-wide spectral assumption is essential: a gap at \(t=0\) alone does not control the full energy change. One also needs ground-state differentiability or a suitable subgradient version to integrate the susceptibility. In a mobile Coulomb system, proving an \(N\)-uniform \(\gamma_{\rm dip}\), even for a carefully projected dipole-active subspace, is open; soft internal collective polarization modes could close it.

There is a gapless alternative, but it requires quantitative suppression of the low-energy spectral weight. Write
\[
M_t(\omega)=\mu_t((0,\omega]).
\]
Assume for some \(\alpha>0\), \(\omega_*>0\), and \(K<\infty\), uniformly for \(t\in[0,1]\),
\[
M_t(\omega)\le K\mathcal F^2\omega^{1+\alpha}
\quad(0<\omega\le\omega_*),\qquad
2\int_0^\infty \omega\,d\mu_t(\omega)\le C_F\mathcal F^2,
\tag{41a}
\]
where \(\mathcal F^2\) is the field norm appearing in the response problem. Then
\[
\begin{aligned}
\int_{(0,\omega_*]}\frac{d\mu_t(\omega)}{\omega}
&=\frac{M_t(\omega_*)}{\omega_*}
+\int_0^{\omega_*}\frac{M_t(\omega)}{\omega^2}\,d\omega\\
&\le K\mathcal F^2\omega_*^\alpha
\left(1+\frac1\alpha\right).
\end{aligned}
\tag{41b}
\]
For the complementary spectrum, the TRK moment gives
\[
2\int_{(\omega_*,\infty)}\frac{d\mu_t(\omega)}{\omega}
\le \frac{C_F}{\omega_*^2}\mathcal F^2.
\tag{41c}
\]

Combining (41b) and (41c) yields \(\chi_t(W)\le C_\chi\mathcal F^2\), where
\[
C_\chi=2K\left(1+\frac1\alpha\right)\omega_*^\alpha
+\frac{C_F}{\omega_*^2}.
\]
If the ground-state branch is twice differentiable throughout the path, then \(E''(t)=-\chi_t(W)\), and
\[
\begin{aligned}
E(1)-E(0)-E'(0)
&=-\int_0^1(1-t)\chi_t(W)\,dt\\
&\ge-\frac{C_\chi}{2}\mathcal F^2.
\end{aligned}
\]
This proves the response implication under (41a) without a global gap. The low-energy bound is an additional hypothesis; it has not been established for the interacting mobile Coulomb host.

An equivalent sufficient input, up to a loss in the exponent, is a negative spectral-moment bound. For \(0<\beta<\alpha\), integration by parts gives
\[
\int_{(0,\omega_*]}\omega^{-1-\beta}\,d\mu_t(\omega)
\le K\mathcal F^2\omega_*^{\alpha-\beta}
\left(1+\frac{1+\beta}{\alpha-\beta}\right).
\]
Conversely, if this negative moment is bounded by \(C\mathcal F^2\), then for every \(0<\omega\le\omega_*\),
\[
M_t(\omega)\le
\omega^{1+\beta}
\int_{(0,\omega]}\lambda^{-1-\beta}\,d\mu_t(\lambda)
\le C\mathcal F^2\omega^{1+\beta}.
\]
Thus the missing input can be formulated as uniform control of a negative power of the dipole resolvent; the TRK identity controls only a positive moment.

The TRK moment and boundedness of the probe do not imply that hypothesis. For \(0<\delta<1\), take
\[
H_\delta=\operatorname{diag}(0,\delta,1),\qquad
\Omega_\delta=(1,0,0)^{\mathsf T},\qquad
W_\delta=\sqrt{\delta}
\begin{pmatrix}0&1&0\\1&0&0\\0&0&0\end{pmatrix}.
\tag{41d}
\]
The ground state is simple, \(\|W_\delta\|=\sqrt{\delta}\le1\), and its positive spectral moment obeys a uniform bound (take the probe scale \(\mathcal F^2=1\)):
\[
\mu_\delta=\delta\,\delta_{\omega=\delta},\qquad
\langle\Omega_\delta,[W_\delta,[H_\delta,W_\delta]]
\Omega_\delta\rangle=2\delta^2\le2.
\tag{41e}
\]
Yet \(M_\delta(\delta)=\delta\), which cannot be bounded by \(K\delta^{1+\alpha}\) with \(K\) independent of \(\delta\) for any \(\alpha>0\). This finite-dimensional example rules out deriving the low-energy decay in (41a) from a uniform TRK bound and a bounded probe alone; it is not a counterexample for the Coulomb host.

For the finite-dimensional two-level dipolar model, the active-gap implication has a particularly direct form. Let
\[
H_\Lambda(s)=g\sum_i n_i+s\sum_{i<j}J_{ij}X_iX_j,
\qquad
D_f=a\sum_i f_iX_i,
\qquad
P=\prod_i Z_i,
\]
and assume the ground state \(\Omega_s\) is simple and even under \(P\). The probe \(D_f\) is odd, so it maps \(\Omega_s\) into the odd-parity sector. If
\[
\Delta_{\rm odd}(s)
:=\inf\sigma\!\left(H_\Lambda(s)|_{\mathcal H_{\rm odd}}\right)-E_0(s)>0,
\]
the spectral representation and the double-commutator identity give
\[
\begin{aligned}
\chi_\Lambda(s;f)
&=2\sum_{n\ {\rm odd}}
\frac{|\langle\Omega_n,D_f\Omega_s\rangle|^2}{E_n-E_0}\\
&\le\frac{1}{\Delta_{\rm odd}(s)^2}
\langle\Omega_s,[D_f,[H_\Lambda(s),D_f]]\Omega_s\rangle.
\end{aligned}
\]
All interaction terms commute with \(D_f\), while
\([X_i,[g n_i,X_i]]=2gZ_i\). Hence
\[
[D_f,[H_\Lambda(s),D_f]]
=2ga^2\sum_i f_i^2Z_i,
\qquad
\chi_\Lambda(s;f)
\le\frac{2ga^2}{\Delta_{\rm odd}(s)^2}\sum_i|f_i|^2.
\tag{176}
\]
Thus a uniform active odd-sector gap \(\Delta_{\rm odd}(s)\ge cg\) would imply
\(\|\chi_\Lambda(s)\|_{\ell^2\to\ell^2}\le2a^2/(c^2g)\). The implication is exact; the required uniform gap for arbitrary separated three-dimensional dipolar configurations is not established here.

The spectral observable in (39) also distinguishes this route from the global coercivity target (34). A possible intermediate theorem would compare the energy of a localized internal excitation with the dressed exterior ground energy. In a finite, nondegenerate, confined block model, let \(\Omega_0=\bigotimes_j\phi_j\) be the uncoupled reference and \(V=\sum_{i<j}V_{ij}\) the dipole interaction. At second order, terms involving only pairs \(i,j\ne k\) are spectators to an excitation localized at \(k\); if the excitation leaves their states and energy denominators unchanged, those terms cancel in the difference between excited and ground-state corrections. Terms incident to \(k\) are connected and have square-summable pair weights \(\sum_{j\ne k}\|T_{kj}\|_{\rm HS}^2\le Cd^{-6}\). This motivates a relative self-energy target of order \(d^{-6}\), in addition to the first-order excitation-transfer operator of order \(d^{-3}\).

That cancellation is a statement about a regularized perturbation expansion under the specified isolated-state assumptions; it is not yet a theorem for the interacting exterior. Excited levels may be degenerate, the center of mass is not confined in the mobile problem, and higher orders involve processes that change the excitation channel and denominators. The second-order bookkeeping therefore motivates, but does not prove, a uniform active gap.

For the two-level model, the finite-volume second-order bookkeeping can be made explicit. Let \(P_1\) project onto the one-excitation states \(\{|i\rangle\}\), let \(Q_3\) project onto the three-excitation sector, put \(S_\Lambda=\sum_{p<q}J_{pq}^2\), and define \(D_{ij}=\delta_{ij}\sum_kJ_{ik}^2\). The interaction restricted to \(P_1\) is \(P_1VP_1=J\). Directly flipping pairs gives
\[
(P_1VQ_3VP_1)_{ii}=S_\Lambda-\sum_kJ_{ik}^2,
\qquad
(P_1VQ_3VP_1)_{ij}=(J^2)_{ij}\quad(i\ne j).
\]
Thus \(P_1VQ_3VP_1=S_\Lambda I+J^2-2D\). Since the unperturbed energy difference between the one- and three-excitation sectors is \(2g\), the second-order Feshbach coefficient on \(P_1\) is
\(-\bigl(S_\Lambda I+J^2-2D\bigr)/(2g)\). The vacuum energy has coefficient \(E_0^{(2)}=-S_\Lambda/(2g)\). Subtracting it cancels the extensive scalar term and yields the finite-volume relative effective expansion
\[
H_{\rm odd,eff}(s)-E_0(s)I
=gI+sJ+\frac{s^2}{2g}(2D-J^2)+O_\Lambda(s^3).
\tag{177}
\]
The first two correction coefficients are uniform:
\[
\|J\|\le C_Ja^2d^{-3},\qquad
\left\|\frac{2D-J^2}{2g}\right\|
\le\frac{2M_2+M_{\rm op}^2}{2g}
\le Cg\left(\frac{a^2}{gd^3}\right)^2,
\tag{178}
\]
where \(M_2=\sup_i\sum_j|J_{ij}|^2\) and \(M_{\rm op}=\|J\|\). These are coefficient bounds, not a uniform estimate on the \(O_\Lambda(s^3)\) term or a proof that the odd spectral bottom remains in \(P_1\).

Indeed, for each one-excitation vector,
\[
\|Q_3V|i\rangle\|^2
=\sum_{\substack{k<\ell\\k,\ell\ne i}}J_{k\ell}^2
=S_\Lambda-\sum_kJ_{ik}^2.
\tag{179}
\]
This quantity can grow proportionally to the volume for positive-density three-dimensional configurations. Therefore the off-diagonal block used in ordinary finite-volume Kato perturbation theory is not uniformly bounded, despite the uniform row-square and operator bounds on \(J\). The vacuum-shift cancellation closes the second-order relative coefficient, but does not control higher-order remainders or establish a uniform active gap.

### 5.7 Parity, Eulerian diagrams, and the all-orders bottleneck

For confined blocks whose isolated ground states are even, each local dipole is odd and the uncoupled resolvents preserve parity. In a diagonal perturbative matrix element whose initial and final local states have definite, identical parities, every block must receive an even number of dipole factors. Representing each dipole interaction by an edge between its two blocks, a nonzero diagonal diagram consequently has even degree at every vertex. If the diagram is connected, its multigraph is Eulerian. This applies to diagonal ground-state terms and to diagonal matrix elements within a fixed-parity excitation channel. It need not apply to off-diagonal matrix elements between channels of different local parity; those require a separate two-root estimate.

There is a useful geometric power-counting criterion for a **fixed** connected Eulerian multigraph \(G=(V,E)\). Pin one root center \(c_o\), sum the other vertex centers over a \(d\)-separated set, and omit coincident assignments. For every nonempty \(S\subset V\setminus\{o\}\), connectivity gives a positive even edge boundary \(b(S)\ge2\). If \(m(S)\) counts internal edges, then

$$
\sum_{v\in S}\deg(v)=2m(S)+b(S),\qquad
e(S):=m(S)+b(S)\ge |S|+1.
\tag{42}
$$

The strict excess of incident edge decay over the \(3|S|\) positional dimensions is the expected convergence criterion in a dyadic cluster decomposition: translating a cluster to large distance uses at least two crossing edges, and dilating a cluster uses at least \(|S|+1\) incident edges. This gives a plausible fixed-topology estimate

$$
\sup_{c_o}\ 
\sum_{\substack{c_v\in\Lambda,\ v\ne o\\\text{distinct}}}
\prod_{(u,v)\in E}|c_u-c_v|^{-3}
\le C_G d^{-3|E|}.
\tag{43}
$$

The boundary count (42) is a power-counting check, not by itself a complete proof of (43). A rigorous proof must specify a convergent multiscale decomposition, control nested and overlapping clusters, and track the constants. Even if (43) holds for each fixed graph, it provides no bound uniform in \(|E|\).

For cycles, a stronger matrix estimate is already available from (31). In particular, if a connected contribution is exactly a matrix power, a root diagonal block satisfies for \(s\ge2\)

$$
\|(\mathbb T^s)_{kk}\|
\le \|\mathbb T_{k,\cdot}\|_{\rm HS}
\|\mathbb T\|^{s-2}
\|\mathbb T_{\cdot,k}\|_{\rm HS}
\le C_0^s d^{-3s}.
\tag{44}
$$

This controls cycle contributions once their internal tensor coefficients have suitable growth. The two-tree core estimate in Section 5.8 below extends the spatial control to fixed 4-edge-connected branched cores, under explicit matrix and tensor-contraction hypotheses; it does not by itself control the full cumulant expansion.

The earlier termwise target

$$
\sup_{N,k}
\sum_{\substack{\Gamma\ni k\\|\Gamma|=n}}
|\mathcal A(\Gamma)|
\le C_*\gamma
\left(\frac{C D_0^2}{\gamma d^3}\right)^n,
\qquad n\ge2,
\tag{45}
$$

is false under the gap, parity, and bounded-dipole assumptions stated here; the two-block counterexample in Section 5.9 gives factorial growth already at fixed volume. The error is taking absolute values before summing the local Leonov--Shiryaev partitions. A viable target must first reassemble the signed terms into the connected cumulant of the complete interaction insertion. Define \(\mathcal K_{N,k}^{(n)}\) to be that fully reaggregated connected coefficient, including all local partitions, exact symmetry factors, tensor contractions, and the energy parameter \(z\). The corrected sufficient condition is

$$
\sup_{N,k}\sup_{z\in I}
\frac1{n!}\int_{\mathbb R^{n-1}}
\left|\mathcal K_{N,k}^{(n)}(0,t_2,\ldots,t_n;z)\right|
\,dt_2\cdots dt_n
\le A\delta\rho^n,\qquad
\rho=C\frac{D_0^2}{\delta d^3}<1,\quad n\ge2.
\tag{45'}
$$

This condition is still open, as is its all-orders two-root analogue. If it held, the reaggregated connected self-energy would satisfy
\(\|\Sigma_{N,\mathrm{conn}}(z)\|\le A\delta\rho^2/(1-\rho)\) uniformly in \(N,k,z\). The counterexample does not show that the full expansion diverges: in the two-block model the signed sum is analytic. It shows that the termwise absolute estimate (45) cannot be used to prove it.

Finally, the field-energy method and the TRK response method involve different random variables. The radial field in (10) is formed from the **mean charge density**, whereas (42) contains an expectation of the **microscopic field squared**. Jensen gives the mean-field square below the microscopic second moment; it does not bound the latter by the mean-field energy. A proof that uses TRK to control (10) therefore needs an additional fluctuation estimate, as well as uniform control of the defect's total variation and moments in every localization sector. The current localization analysis does not yet supply those estimates.

The spectral conclusion can be stated as a conditional theorem. Let \(E_N\) be the even ground-state energy and work in the odd-parity sector, which contains no ground-state zero mode. Let \(P_1\) project onto a specified dipole-active band in that sector and \(Q_1=1-P_1\). Suppose

$$
P_1HP_1-E_NP_1\ge(g_*-\tau)P_1,\qquad
\tau=C_1D_0^2d^{-3},
$$

and, uniformly for \(z\in I=[E_N,E_N+g_*/2]\), \(Q_1(H-z)Q_1\) is invertible with
\(\|[Q_1(H-z)Q_1]^{-1}\|\le2/\delta\). Define the Feshbach map

$$
F_N(z)=P_1HP_1-
P_1HQ_1[Q_1(H-z)Q_1]^{-1}Q_1HP_1.
\tag{46}
$$

Assume also the reaggregated self-energy bound following (45'). Then, if

$$
\tau+A\delta\frac{\rho^2}{1-\rho}\le\frac{g_*}{4},
$$

the Feshbach identity gives, throughout \(I\),
$$
F_N(z)-zP_1
\ge\left(g_*-\tau-A\delta\frac{\rho^2}{1-\rho}-(z-E_N)\right)P_1
\ge\frac{g_*}{4}P_1.
$$
Since the eliminated channel is invertible, there is no odd-parity spectrum in \(I\), and hence

$$
\inf\sigma(H|_{\rm odd})-E_N\ge\frac{g_*}{2}.
\tag{47}
$$

uniformly in \(N\). This is a conditional gap theorem, not an unconditional result: the uniform eliminated-channel resolvent and (45') are hypotheses, and neither has been proved for the many-block Coulomb system.

### 5.8 Temporal clustering and two-tree bounds for spatial cores

The local gap and the spatial tensor sums address different parts of the expansion. Let \(h\phi=0\), \(h\ge gQ\), \(Q=1-|\phi\rangle\langle\phi|\), and let \(d^\alpha\) be bounded odd operators with \(\|d^\alpha\|\le D_0\). For the time-ordered moments of a parity-even ground state, odd cumulants vanish. For ordered times \(t_1\le\cdots\le t_m\), the \(P+Q\) expansion of the intervening semigroups and the cumulant subtraction cancel terms that factor across a temporal cut. The surviving connected terms carry a \(Q\) across every adjacent gap. Consequently,

$$
|\kappa_m(t_1,\ldots,t_m)|
\le m!(C D_0)^m e^{-g(t_m-t_1)}.
\tag{48}
$$

Here \(C\) is independent of the block and of \(m\); the factorial is retained rather than suppressed. For a fixed connected cumulant partition, each local diameter factor gives a path joining the insertions at that block. Their union is connected, so it contains a spanning tree \(T\). After fixing one time by translation invariance,

$$
\int_{\mathbb R^{n-1}}
\prod_{(a,b)\in T}e^{-g|t_a-t_b|}
\,dt_2\cdots dt_n
=\left(\frac2g\right)^{n-1}.
\tag{49}
$$

The partition coefficients obey \(\sum_{\pi\in\mathcal P_m}(|\pi|-1)!\le e^m m!\), which is absorbed into \(C^m m!\) in (48). This controls the temporal integral for each fixed connected partition, but does not yet sum the remaining factorials against the expansion's symmetry factors or the number of diagrams over all orders.

For the spatial part, let \(\mathscr H=\ell^2(\Lambda;\mathbb C^3)\) and let \(\mathbb T=(\mathbb T_{ij})\) be self-adjoint with zero diagonal. Assume

$$
J:=\|\mathbb T\|\le C_0d^{-3},\qquad
J_2:=\sup_i\left(\sum_j\|\mathbb T_{ij}\|_{\rm HS}^2\right)^{1/2}
\le C_0d^{-3}.
\tag{50}
$$

For \(A_\ell(i,j)=(\mathbb T^\ell)_{ij}\), the operator and row bounds imply

$$
\sup_i\sum_j\|A_\ell(i,j)\|_{\rm HS}^2
\le J_2^2J^{2\ell-2},\qquad
\sup_{i,j}\|A_\ell(i,j)\|_{\rm HS}
\le\sqrt3\,J^\ell.
\tag{51}
$$

The first inequality follows by writing row \(i\) of \(\mathbb T^\ell\) as row \(i\) of \(\mathbb T\) multiplied by \(\mathbb T^{\ell-1}\); the second uses the dimension-three block bound \(\|A\|_{\rm HS}\le\sqrt3\|A\|\).

The need to retain the matrix contractions is genuine. On the cubic lattice \(d\mathbb Z^3\), consider the positive kernel \(K(x,y)=|x-y|^{-3}\). For a cycle of length \(n\), anchored at \(0\), its injective absolute sum is

$$
\sum_{\substack{x_1,\ldots,x_{n-1}\in d\mathbb Z^3\\
0,x_1,\ldots,x_{n-1}\ {\rm distinct}}}
\frac{1}{|x_1|^3|x_2-x_1|^3\cdots
|x_{n-1}-x_{n-2}|^3|x_{n-1}|^3}
\ge c^n(n-1)!\,d^{-3n}.
$$

To see this, write \(y_j=x_j-x_{j-1}\), \(x_0=0\), and choose \(n-1\) distinct annular scales \(R_m=Q^m d\), with \(Q\) large enough that the largest increment dominates the sum of all smaller ones. Each annulus contributes at least \(c_0d^{-3}\) to \(\sum_{y\in A_m}|y|^{-3}\); scale dominance makes all cycle vertices distinct and makes the closing edge comparable to the inverse cube of the largest scale. There are \((n-1)!\) assignments of the chosen scales to the increments, while summing over the increasing scale sets with the closing-edge weight contributes only an exponential factor in \(n\). Thus the positive absolute sum grows at least factorially. This does not contradict the matrix-power estimate: it destroys angular signs and restricts to injective embeddings.

Consider a finite connected multigraph \(H=(B,F)\), \(|B|\ge2\), in which every nontrivial edge cut has at least four edges. Give each edge \(e\) a chain length \(\ell_e\ge1\), set \(L=\sum_e\ell_e\), and associate the matrix block \((\mathbb T^{\ell_e})_{ij}\) to it. At each vertex \(v\), place a tensor \(C_v\) of rank \(\deg_H(v)\). Assume the degree-two vertices removed in forming the chains have isotropic rank-two response, so their contractions really do produce the powers \(\mathbb T^{\ell_e}\). Self-loops are first absorbed into the local tensor with a factor bounded by \(J^{\ell_e}\). Sum the remaining core-vertex positions without an injectivity constraint, with one root position fixed at \(k\). Then

$$
|\mathcal A_H(k)|
\le
\Big(\prod_{v\in B}\|C_v\|_{\rm HS}\Big)
3^{(|F|-2(|B|-1))/2}
J_2^{2(|B|-1)}J^{L-2(|B|-1)}.
\tag{52}
$$

To see this, first bound the finite-dimensional tensor contraction at fixed positions by the product of the Hilbert--Schmidt norms of its vertex and edge tensors. The Nash--Williams--Tutte criterion supplies two edge-disjoint spanning trees: for any partition into \(r\ge2\) parts, each part has at least four outgoing edges, so at least \(2r\ge2(r-1)\) edges cross the partition. Apply Cauchy--Schwarz to the products on the two trees, and eliminate their leaves successively using the row-square bound (51). Bound every remaining edge by the second estimate in (51). This gives (52). In particular,

$$
|\mathcal A_H(k)|
\le C_1^L d^{-3L}\prod_{v\in B}\|C_v\|_{\rm HS},
\tag{53}
$$

with \(C_1\) independent of the number of centers and of the system size. The estimate applies after the internal indices of each degree-two chain have been summed into \(\mathbb T^{\ell_e}\); it does not bound an injective sum in which those internal labels are constrained to be distinct.

A two-root estimate follows by working directly in \(G=H-f\). For any partition into \(r\ge2\) parts, \(H\) has at least \(2r\) crossing edges; deleting \(f\) leaves at least \(2r-1\ge2(r-1)\). Nash--Williams--Tutte therefore gives two edge-disjoint spanning trees \(T_a,T_b\) in \(G\). Test the open contraction against unit vectors \(u,v\in\ell^2(\Lambda;\mathbb C^3)\), and put the factor \(\|u(i_a)\|\) with the \(T_a\) product and \(\|v(i_b)\|\) with the \(T_b\) product before applying Cauchy--Schwarz. Root \(T_a\) at \(a\) and \(T_b\) at \(b\). In each tree, eliminate leaves with the row-square bound (51); the final root sums are \(\|u\|^2=\|v\|^2=1\). Bound the remaining edges by their block operator norms. Thus, writing \(L'=\sum_{e\ne f}\ell_e=L-\ell_f\),

$$
\|F_H\|_{\ell^2(\Lambda;\mathbb C^3)\to\ell^2(\Lambda;\mathbb C^3)}
\le C^{|F|-1}J_2^{2(|B|-1)}
J^{L'-2(|B|-1)}
\prod_{v\in B}\|C_v\|_{\rm HS}
\le C_2^{|F|-1}d^{-3L'}\prod_{v\in B}\|C_v\|_{\rm HS}.
\tag{54}
$$

This proves the fixed-core two-root estimate uniformly in the number of blocks. A serial ring of two-root transfer operators \(F_1,\ldots,F_s\), anchored at a block \(k\), incurs no volume factor:
\(\|P_kF_1\cdots F_sP_k\|\le\prod_{j=1}^s\|F_j\|\). This only covers pieces that genuinely compose as a one-port-per-side operator chain; it does not establish a bound for general multi-port cut decompositions.

Every cut of a connected Eulerian multigraph has even size. If such a graph is not 4-edge-connected, it therefore has a two-edge cut. Splitting along that cut and adding a virtual edge on each side preserves the Eulerian property; repeating produces terminal 4-edge-connected pieces. For tree-shaped or serial compositions, the fixed-core estimates can be composed. General multi-port cyclic decompositions and the all-orders cumulant sum remain open. In particular, the two-root estimate (54) does not repair the false termwise absolute bound (45).

### 5.9 A two-block counterexample to termwise absolute summation

The failure of (45) occurs already for two finite blocks. Let

$$
\mathcal H_j=\mathbb C^2,\qquad
h_j=g|1\rangle\langle1|,\qquad
\phi_j=|0\rangle,\qquad
d_j=\sigma_x,
$$

with \(g>0\). The ground state is even under \(\Pi=\operatorname{diag}(1,-1)\), the dipole is odd, \(\|d_j\|=1\), and \(h_j\ge g(1-|\phi_j\rangle\langle\phi_j|)\). For ordered times \(t_1>\cdots>t_{2m}\), put \(x_j=t_j-t_{j+1}\ge0\). The moment is
\(\exp[-g(x_1+x_3+\cdots+x_{2m-1})]\), and the moment--cumulant recurrence gives

$$
\kappa_{2m}(x_1,\ldots,x_{2m-1})
=(-1)^{m-1}\sum_{r\in\mathcal D_m}
\left(\prod_{j=1}^{2m-1}r_j\right)
\exp\left(-g\sum_{j=1}^{2m-1}r_jx_j\right).
$$

Here \(\mathcal D_m\) is the set of positive Dyck paths of length \(2m-1\), starting and ending at height one, with steps \(\pm1\). This formula follows inductively by expanding each time-ordered moment and subtracting its proper partitions. All path terms have the same sign. The path
\(r^*=(1,2,\ldots,m-1,m,m-1,\ldots,2,1)\) has
\(\prod_jr_j^*=m!(m-1)!\).

Couple the two blocks by \(V=\tau d_1d_2\), with \(\tau>0\). At order \(2m\), the Leonov--Shiryaev expansion contains the connected term with one full \(2m\)-point cumulant at each block. Its amplitude is
\(\tau^{2m}\kappa_{2m}^2\). The \((2m)!\) ordered time chambers cancel the perturbation factor \(1/(2m)!\); retaining only \(r=r^*\) in both cumulants gives

$$
\frac1{(2m)!}\int_{\mathbb R^{2m-1}}
|\mathcal A_{\Gamma_m}(0,t_2,\ldots,t_{2m})|\,dt_2\cdots dt_{2m}
\ge
\tau^{2m}\frac{[m!(m-1)!]^2}
{(2g)^{2m-1}\prod_jr_j^*}
=\tau^{2m}\frac{m!(m-1)!}{(2g)^{2m-1}}.
$$

For fixed \(\delta\asymp g\) and \(\tau\asymp d^{-3}\), this exceeds every proposed \(A\delta(CD_0^2/(\delta d^3))^{2m}\) as \(m\to\infty\), for any fixed \(A,C\). Thus (45), which takes the absolute value of each local-partition diagram before summing, is false under the block hypotheses stated in Section 5.8; no thermodynamic limit is involved.

This is not a physical instability. With \(n_j=|1\rangle\langle1|_j\), the exact two-block Hamiltonian is
\[
H(\lambda)=g(n_1+n_2)+\lambda\tau\,\sigma_x\otimes\sigma_x,
\]
whose even-sector ground energy is
\[
E_0(\lambda)=g-\sqrt{g^2+\lambda^2\tau^2}.
\]
It is analytic for \(|\lambda\tau|<g\). The signed sum of the local partitions reconstructs the cumulant of the complete insertion \(V(t)\); for this two-level global channel the ordered integrated cumulants grow like Catalan numbers, hence only exponentially. The factorial term above cancels against other Leonov--Shiryaev partitions before taking the modulus.

The same obstruction can be made rotationally covariant with a local space
\(\mathbb C|s\rangle\oplus\mathbb C^3\), gap \(g\), and
\(d^\alpha=|p_\alpha\rangle\langle s|+|s\rangle\langle p_\alpha|\).
The vector Riccati recursion generates invariant delta-pairings with the same positive height weights. For the dipole tensor \(T=\tau\operatorname{diag}(1,1,-2)\), each pair of local pairings decomposes into even cycles, contributing factors \(\operatorname{Tr}(T^{2r})=(2+2^{2r})\tau^{2r}>0\). Selecting the maximal-height path in both blocks therefore retains the factorial coefficient, up to exponential factors. Thus angular isotropy does not restore the termwise absolute estimate. For the Coulomb application, the conclusion remains limited to the block assumptions: it refutes (45), not the uniform gap or the reaggregated bound (45').

The remaining all-orders question is therefore cancellation-sensitive: prove (45') after reassembling all connected local partitions and before taking absolute values. The one-root and two-root spatial core estimates can be used only after this reaggregation has been justified; they do not justify taking moduli diagram by diagram.

## 6. A second route: exchange with proton blocks

The single-label coordinate exchange used for heavier nuclei has no qualifying original nucleus in pure hydrogen. A block exchange may still help. Select \(k>2\) protons, let \(C\) be their center of mass, and write \(R_j=C+\rho_j\) with \(\sum_{j\in B}\rho_j=0\). Exchanging the source coordinate with \(C\), while reflecting the internal displacements, cancels the leading dipole term. For fixed \(k\), the existing virial bookkeeping bounds the averaged kinetic change independently of system size.

The missing estimate is a lower bound on the averaged block potential, including its near field and the signed field of the complement. This route can be combined with the field-energy method: use block exchange for the near/charged sectors and collective polarization for the separated neutral exterior. It must not infer a uniform bound from dipole cancellation alone.

## 7. Variational and computational directions

The defect-energy identity (3) also gives a discrete route. For a common isotope,

$$
b_M(m)-b_{M-k}(m)
=\bigl(B_{M-k}(m)-B_M(m)\bigr)
-\bigl(A_{M-k}-A_M\bigr).
\tag{55}
$$

The individual deletion costs are \(O(k)\); a proof by telescoping needs a uniform one-sided bound on their *relative* partial sums. A constant bound on each one-step difference would not suffice.

The variational directions distinguish a proof from a counterexample:

| Objective | Required spectral enclosures |
|---|---|
| Prove \(S_2=D_M-B_M\le C\) | Upper bound on \(D_M\), lower bound on \(B_M\) |
| Prove \(S_2(M_j)\to\infty\) | Lower bound on \(D_{M_j}\), upper bound on \(B_{M_j}\) |

Since \(D_M\ge A_M-6b_{\rm H}\), a certified lower enclosure \(L_M\le A_M\) and a variational upper enclosure \(U_M\ge B_M(m)\) would prove divergence if

$$
L_M-6b_{\rm H}-U_M\longrightarrow+\infty.
\tag{56}
$$

Existing clamped FCI, UHF, and mobile-packet calculations are useful diagnostics, but do not supply these one-sided enclosures or establish a size-uniform trend. The highest-value numerical work would support a certified spectral bound or test a sharply stated relative-coercivity lemma, rather than extend a finite geometry grid.

## 8. Status and falsification-first proof program

The work so far supports a serious research program, but not a proof close to completion. The next step should be to stress-test the necessary intermediate claims, rather than add more layers to the proposed Feshbach architecture.

### 8.1 A charge-convexity bridge

There is an exact alternative reduction that does not use endpoint derivatives. Keep the \(M\) original protons, the same \(M+2\) antisymmetric electrons, and a source coordinate \(y\) with fixed mass \(m>0\). For real \(q\ge0\), define

$$
H_M(q,m)=H_M(0,m)+qW_y,\qquad
W_y=\sum_{j=1}^M\frac1{|R_j-y|}
-\sum_{i=1}^{M+2}\frac1{|x_i-y|},
\quad E_M(q,m)=\inf\sigma H_M(q,m),
\quad S_M(q,m)=D_M-E_M(q,m).
\tag{57}
$$

The source kinetic form is included in \(H_M(0,m)\) and is independent of \(q\). All \(H_M(q,m)\) have the same form domain for fixed \(M,m\). By the variational principle,

$$
E_M(q,m)=\inf_{\|\Psi\|=1}
\bigl(\mathfrak h_{M,0,m}[\Psi]+q\langle\Psi,W_y\Psi\rangle\bigr)
\tag{58}
$$

is an infimum of affine functions of \(q\), hence is concave; \(S_M(q,m)\) is convex. This argument concerns spectral bottoms and requires neither an eigenstate nor differentiability. At \(q=0\), the source is free and can be sent to zero momentum, so \(E_M(0,m)=D_M\) and \(S_M(0,m)=0\).

For any \(q_-<2<q_+\), convexity gives the exact chord bound

$$
S_M(2,m)\le
\frac{q_+-2}{q_+-q_-}S_M(q_-,m)
+\frac{2-q_-}{q_+-q_-}S_M(q_+,m).
\tag{59}
$$

In particular, \(S_M(2,m)\le\frac12[S_M(1,m)+S_M(3,m)]\). Thus uniform bounds at these two fixed charges, for the **same electron count and uniformly in the same source mass**, would indeed solve the charge-two problem without an endpoint limit.

The presently available estimates do not provide those two bounds:

| Endpoint | What the existing results give for this family |
|---|---|
| \(q=1\) | The arbitrary-net-charge proton estimate in Article II gives a uniform bound when the inserted unit-charge source has mass \(m_p\). By monotonicity of the spectral bottom in source mass, this also bounds \(0<m\le m_p\). It does not give a bound uniform over \(m>m_p\), which is required here. |
| \(q=3\) | Article II's fixed-charge splitting theorem applies to this precursor and gives \(S_M(3,m)\le C_3(M+1)^{6/11}\), uniformly in \(m\). It is not a size-independent bound. The composition-favorable \(O(1)\) estimate assumes a precursor of net charge \(-3\) and a neutral product, whereas this fixed-electron family has precursor charge \(-2\) and product charge \(+1\). |

There is a sharper one-sided version of this reduction. Since \(S_M(0,m)=0\), for every fixed \(q_+>2\), convexity directly gives

$$
S_M(2,m)\le \frac{2}{q_+}S_M(q_+,m).
\tag{60}
$$

Thus a single size- and mass-uniform real-charge bound above \(2\), for example at \(q_+=5/2\), is enough; no endpoint below \(2\) is needed. It still does not suffice to know that \(S_M(q,m)\) exists or is continuous for each finite \(M\): the bound at \(q_+\) must be uniform in \(M\) and \(m\).

One can partially extend the splitting proof of Article II to real \(q_+>2\). Put \(n=\lceil q_+\rceil\) and \(r=q_+/n\le1\), and replace the charge-\(q_+\) source, for the comparison only, by \(n\) mobile nuclei of charge \(r\) and mass \(m_p\), each localized in a packet of scale \(a\) around the source coordinate. The real-charge version of the arbitrary-net-charge proton estimate would give a uniform bound \(S_{\rm sep}\le n r C_p=q_+C_p\) for this separated comparison: interpolate the charge of each auxiliary nucleus from \(0\) to \(1\), using convexity and the charge-one proton bound. This extension requires the proton comparison to allow positive real charges among the pre-existing nuclei; its deletion and exchange identities are algebraic in those charges, but that real-charge hypothesis is not stated in Article II and must be checked explicitly.

Assuming that extension, the same packet calculation as in (17) gives, with constants independent of \(M,m\) at fixed \(q_+\) and \(n\),

$$
S_M(q_+,m)\le q_+C_p+
A_{q_+}L^{3/5}a^{1/5}
\frac{5n}{m_pa^2}
\frac{25}{14}\binom n2\frac{r^2}{a},
\qquad L=M+1,
\tag{61}
$$

where \(A_{q_+}\) depends on the fixed charge and the uniform electronic stability constants. The total smeared charge is still \(nr=q_+\); the last term is the mutual repulsion of the fractional-charge packets. Balancing the first \(a\)-dependent term against the packet kinetic term yields

$$
S_M(q_+,m)\le C_0+C_1L^{6/11}+C_2L^{3/11}.
\tag{62}
$$

For \(q_+=5/2\), \(n=3\) and \(r=5/6\). Substituting (62) into (60) gives only \(O(L^{6/11})\), not the desired \(O(1)\). This is a genuine diagnostic: making the charge continuous and extending the integer splitting argument does not remove its extensive short-range loss. To close the route, one must improve that loss—e.g. prove a uniform signed short-range response bound for the real endpoint \(q_+\)—so that \(S_M(q_+,m)=O(1)\). The charge-convexity step would then transfer that single endpoint bound to \(q=2\) exactly.

The integer-charge results remain useful diagnostics, not substitutes for this extension. The \(q=3\) theorem supplies only \(O(L^{6/11})\), and the \(q=1\) estimate does not control all source masses. More importantly, the fact that the Hamiltonian and convexity inequality are well-defined for real \(q\) does not by itself extend an integer-charge estimate to fractional \(q\). Under the available results, the real-charge route is therefore a conditional reduction plus a partial extension of the splitting method; the missing theorem is a size- and mass-uniform \(O(1)\) bound at one fixed real charge above \(2\), not merely continuity in \(q\).

| Component | Current status |
|---|---|
| Reduction to the neutral-defect energy and radial endpoint estimate | Established reduction, subject to the endpoint representation stated after (13) |
| Mobile-source radial screening bound | The source-relative charge convention and radial split (358) are exact; (359) reduces a uniform lower bound on \(\langle U\rangle\) to local \(L^{5/3}\) density and exterior monopole-field bounds. The required uniform controls, including the correctly normalized near-minimizer coercivity, remain open |
| Bilateral classical dipole-matrix estimate and independent confined-block response | Established under the separation/confinement hypotheses in (30)–(31) and (25)–(26) |
| TRK identity | Exact for the smooth multiplication probes and ground-state hypotheses in (39)–(41) |
| Second-order spectator cancellation | Perturbative statement for confined, isolated-state models; not a uniform interacting-exterior theorem |
| Temporal cumulant clustering | Gap controls each fixed connected-partition time integral; global reaggregation and order summation remain open |
| Fixed 4-edge-connected spatial core | Exponential one-root bound under the matrix and isotropic-chain hypotheses in (50)–(53) |
| Fixed-core two-root transfer | Exponential operator bound under the same matrix and isotropic-chain hypotheses; the two roots anchor separate spanning-tree sums |
| Multi-port cyclic cut pieces | General cyclic decompositions remain open; serial operator rings have no volume factor |
| Termwise absolute cumulant sum (45) | Refuted for the stated abstract block assumptions by the two-block example in Section 5.9 |
| Reaggregated cumulant bound (45') | Open; cancellations must be performed before taking absolute values |
| Fixed-topology Eulerian power counting | Plausible criterion outside the fixed-core lemma; the multiscale proof of (43) is not supplied |
| Active dipolar gap and susceptibility | Proved for the reduced one-dimensional ferromagnetic two-level chain when \(J_*<h\); the full odd spectrum and Coulomb-block transfer remain open |
| Fixed-center finite-dimensional neutral-block chain | Uniform gap and susceptibility proved for the dipole model; centered energy response also proved with full Coulomb interactions for sufficiently large \(d\); mobile Coulomb-block transfer remains open |
| First-order covariance response for finite-dimensional dipolar blocks | \(\|\mathsf C_N'(0)\|\le C D^4/(g d^3)\) uniformly in \(N\); the finite-\(N\) higher-order remainder is not uniform |
| Two-level dipolar model through third-order coefficient | Exact finite-volume coefficients through order three; the cubic coefficient has a uniform squared-row bound under (31); no uniform control of \(O_\Lambda(s^4)\) |
| Two-level active-gap susceptibility implication | Exact bound (176) under a simple even ground state and positive odd-sector gap; the uniform three-dimensional gap remains open |
| Finite-volume odd-sector effective expansion | Relative coefficients (177)--(178) are uniform; the remainder and exclusion of higher odd sectors are open, while (179) shows the direct Kato coupling can grow with volume |
| Conditional helium comparison and local electronic core estimate | (105)–(107) follow if the unrefereed sharp-ionization input (SH1) is valid; they leave the localized kinetic, repulsion, proton, and collar terms uncontrolled |
| Electron-deletion comparison | The random-trace identity (126) is exact but its uniform all-state comparison is refuted by (127); adaptive pair deletion gives the exact IMS reduction (128)–(130), while the all-state cross-term bound (131) is refuted by (132). Equations (337)–(339) prove a uniform \(O(k)\) loss for fixed host-electron excess, and (340)–(341) extend deletion to a canonical envelope for the full mobile source system. The kinetic-coupled adaptive target (133) and the neutral insertion comparison remain open |
| Distinguished-source Thomas--Fermi route | Under the standard TF mass bound, (342) gives a host-field lower bound of order \(-q^{4/3}\), uniform in the positive exterior charge distribution and in the chemical shift; (343) gives a positive local reaction slope for a localized source. The mobile conditional comparison (344), local observation costs, and the transfer to (186) are not proved |
| Local field coercivity at arbitrary core occupation | (345) is an exact Coulomb-field identity, and (346) proves a \(1/2\) field coefficient plus \(1/4\) localized kinetic energy for any fixed \(Z,R,h\) and every confined electron number \(k\), without SH1. The sector sum (347) is valid for electronic localization; it does not pay the proton/collar cross terms or the exterior response |
| Charge-transfer and local kinetic inputs | (348) bounds all source-occupation sectors by the neutral-host energy with a uniform \(2C_{\rm st}\) loss; (349) controls the packet moment by localized kinetic energy. A uniform near-minimizer bound on that kinetic energy still requires the unproved relative core--host estimate |
| Exterior cavity-field payment | The multipole criterion (350) would imply the excitation bound (351), which together with the cavity estimate (334) pays the neutral core interaction. The restricted condition (ER) yields the conditional payment (360)--(361), but (ER), the reference-field bound, and the energy control of multipole fluctuations remain unproved for the mobile Coulomb host |
| Relative exterior stability | The response target is equivalently the operator bound (352)--(353), comparing \(H_{\rm ext}-tF_{\rm ext}\) with the same exterior ground energy up to \(O(1)\). The collective dipole estimate (355) is a sufficient route under separated neutral-block and multipole-remainder hypotheses, not a proved host bound. Ordinary stability gives only an extensive error; the pasted pointwise kernel decay is false for ungrouped charges |
| Local field coercivity for confined helium electrons | (111)–(114) proved conditional on (105), uniformly in local electron number at fixed radii; does not include mobile protons |
| Independent mobile hydrogen-fragment response | Uniform in atom count for internally confined, separated, noninteracting mobile atoms; (195)--(196) also give length-uniform susceptibility for localized fields with finite dipole second moments, while uniform fields grow linearly by (197); interactions remain open |
| Mobile He--H two-block route | The confined all-channel response bound (204)--(205) requires a positive gap in every sector and small operator-norm coupling; (198) gives positive physical asymptotic thresholds. The fixed-\(R\) collision bound (207) is rigorous. The reported rational BO fit gives a repulsion-retaining Birman--Schwinger bound \(\kappa\le0.58619\) (while the Sobolev test fails at \(1.4506\)); neither is certified for the exact curve. The full-source response bound (223) and weighted-Feshbach route (225)--(229) are conditional. The Born--Huang criterion (232)--(233) and direct fiberwise route (234)--(235) are also conditional on exact coercivity, band regularity, and gap bounds; \(\beta<\delta_e\) remains open |
| Collective cutoff-dipole response | Bound (145) holds for entangled states of mutually noninteracting gapped host blocks; (146) gives a sum of \(R_j^{-6}\) errors, whose uniform summability needs separate occupancy/geometry control |
| Interacting-host susceptibility | Criterion (148) requires an internal-coordinate ground state and defined local dipoles; the path-uniform version (192) is needed for collar absorption, neither follows from local gaps, and the full mobile Coulomb case remains open |
| Response to arbitrary prescribed neutral sources | No uniform field-only bound: aligned external dipoles give an \(M^2\) atomic response in (144); this is not a counterexample to the full Coulomb energy problem |
| Mobile-source random deletion | Identity (152) and target (153) are exact; Lieb--Thirring and the near-minimizer kinetic bound give \(\mathcal R_M\ge-C_mN^{2/3}\), improving the \(O(N^2)\) pair estimate; the \(O(1)\) collective screening bound remains open |
| Mobile-source charge interpolation | The near-minimizer variational inequality is exact. The single-step comparison \(E_M(3)\ge E_M(2)-C_m\) would imply (186) directly, but is open. Stability and a neutral-block trial give only \(\langle U\rangle\ge-O(N)\), hence \(O(-N^2)\) after multiplication by \(M\); per-particle means control a different quantity |
| Noisy-observation conditioning | The dimension-independent cost (281)--(288) is proved for exact eigenstates; the near-minimizer extension (295)--(296) adds the explicit \(\eta/p\) penalty. Neutral-pair bookkeeping and the multipole identities (297)--(302) are exact under their stated separation assumptions. The collective moment estimate (303), local control of close pairs, and the resulting screening bound remain open |
| Global noisy split and pair collar | The balanced split (304) has no factor \(M\); the electronic Hardy estimate (307)--(310) controls only the transition collar, not the full bad-pair fraction |
| Pair-averaged defect field | The exact injection average (311) and stability reduction (312)--(313) isolate \(2\langle U\rangle\); this bookkeeping does not bound \(U\) uniformly |
| Separated neutral-defect field | Under the stated support, separation, neutrality, and response assumptions, (314)--(315) give a uniform square-summed field and total multipole remainder. The interacting-host response, permanent term, mobile-center geometry, and close pairs remain open |
| Connected cluster route | The target connected estimate (318) is not proved for the mobile Coulomb host. The operator/Hilbert--Schmidt dipole bounds (319) and geometric field estimates help only under separation; cluster convergence, permanent response, close clusters, and collar costs remain |
| Charge-three ionization route | The deletion/virial identities (322)--(324) hold under the stated eigenstate and virial hypotheses. The required electrostatic bound (325) is open. The Li/He dissociation trials are upper bounds and do not imply the needed lower cluster comparison; (321) would be an additional open input |
| Exterior insertion endpoints | The large-interface-penalty regime (290) and the fixed-\(M\) dissociation threshold comparison (291)--(292) are established. The intermediate finite-separation estimate remains open; a uniform Feshbach complement bound is not supplied by isolated-atom gaps |
| Two-species Thomas--Fermi route | Candidate only. Proton statistics, a uniform quantum--TF comparison, and the claimed local density estimates have not been established |
| Voronoi coercivity and exterior response | The geometric bounds (251)--(253), the nonnegative electrostatic residual identity (254)--(255), and the exterior form estimate (256)--(258) are proved. They do not give a uniform bound on the residual expectation or on the central-core response (259), so (186) remains open |
| Radial core/tail balance | Under the stated \(O(N)\) kinetic and radial field-energy inputs, the core/tail balance gives \(O(N^{4/7})\). This is a scale-specific estimate, not the desired uniform slope or (186), and does not replace the separate \(O(M^{6/11})\) charge-convexity benchmark |
| Configurationwise core capacity | The capacitary test gives \(D(\eta,\eta)\ge7n_c^2/(12d)\) and the interface identity gives \(S\ge d^{-1}\); the resulting joint coercivity is pointwise. An expected \(O(N)\) upper bound on \(D+S\) is not established |
| Core/exterior insertion reduction | The exact-number hard-sector core form has penalty \((n-2)_+^2/(40d)-C\), with proton repulsion assigned once. The cavity lemma (331)--(334) pays the neutral-core/exterior cross term by a fraction of the vacuum field energy, and (336) records a conditional exact Feshbach identity. The empty-cavity localization, common-host spectral comparison, charge-transfer sectors, full \(Q\)-block positivity, and IMS/exchange costs remain open; neither (335) nor (186) follows yet |
| Radial shell-charge coercivity | The shrinking-shell trial excludes an unconditional quadratic penalty for sharp local-charge sectors. The \(k^{9/5}\) balance is a trial scale only; a multicomponent lower bound, controlled IMS error, and the resulting uniform radial moments remain open |
| Thomas--Fermi screening and exact-\(N\) comparison | Fixed-nuclei TF screening gives \(W_M^{\rm TF}\ge W_2^{\rm TF}\) and \(C_{\rm TF}=2+64/(3\pi)\). Exact-\(N\) dependent rounding, the coherent-state trial upper bound (236)--(240), and the TF convexity remainder (241) are proved. The valid quantum comparison (243) retains the Lieb--Thirring kinetic deficit; the uniform local-sector estimate (245), (66), and (186) remain open |
| Smoothed-field stability/Hardy route | Fermionic stability and Hardy give (189), but the residual positive pair sums in (190) are uncontrolled; a relative field estimate remains open |
| Gap-and-covariance response | Equations (362)--(363) give an exact weighted covariance identity and a geometric Hilbert--Schmidt bound; (365) bounds covariance conditionally on product-reference excitation number. The rotor example (364) rules out inferring a global covariance bound from energy excess alone. Excitation coercivity and the weighted response bound for the 3D interacting Coulomb host remain open |
| Permanent field under inversion symmetry | The neutral-defect estimate (157) is uniform for separated neutral blocks when the full fixed-center geometry and ground state have exact inversion symmetry; it does not cover arbitrary sectors |
| Charged-defect block extensions | (158) holds for independent confined mobile atoms and (159) for the fixed-center 1D exact-Coulomb chain; neither includes the mobile interacting 3D host |
| Local core and collar costs | (114) has explicit \(c_{\rm core}\) conditional on (SH1); (160)–(161) pay the local core--collar field only under the stated assumptions; the unrestricted (79) is false without core energy |
| Many-block field response and pair reaggregation | Pair estimates cannot be summed by duplicating the helium block; the signed cross terms (139), the relative \(V_\star\) bound (140), and a uniform connected-field estimate beyond (141)–(142) remain open |
| Uniform core bound, mobile block construction, collar control, and Coulomb transfer | Open |
| Source-centered charge-window stability | Short-range estimate (69) follows from the source-including ball count; it does not bound \(\mathfrak Q_a\) on minimizing sequences |
| Outer radial part of the insertion observable | Controlled by (74) if \(\mathbb E\mathfrak Q_a\) is bounded; (329) pays the microscopic smoothed-potential part by localized kinetic energy, but no uniform near-minimizer kinetic bound is known |
| Microscopic exterior-field coercivity | The positive-type estimate (66) closes the field payment for a defect of bounded total variation under collar control (115); general sectors retain the absolute defect field (116), and the relative target remains open |
| Separated-support and collar-center field control | The center-sampling bound (191) is proved under its support gap; (193)–(194) absorb centered dipole response only conditional on the path-uniform (148), while exact Coulomb transfer remains open |
| Collective harmonic response | The field-energy absorption (85) and the quadratic-observable response (356)–(357) are proved under the stated matrix gap and trace bounds, including the reference covariance term; they do not transfer by themselves to Coulomb blocks |
| Two-block full-Coulomb response | Centered response (88) is proved for two confined neutral blocks when \(J\le g/4\); the permanent term needs a block-local field bound |
| Interacting-chain response | Uniform response is proved for the reduced two-level chain and centered energy response for fixed-center finite-dimensional neutral blocks with full Coulomb interactions in one dimension; the interacting mobile Coulomb-chain estimate remains open |
| Core response test | Lieb--Thirring bounds (330) and the conditional helium comparison (106)–(107) remove occupation factors at a localized kinetic cost; (114) controls a local smoothed field. Uniform near-minimizer kinetic, repulsion, proton, and collar bounds remain open |
| Absolute defect-field payment | The uncentered target (117) is not justified; the independent-atom example rules out radius-uniform versions, while the excess-mean-field target (118) remains open and does not control microscopic fluctuations by itself |
| Relative collar bound | The unrestricted sector estimate (79) is false without core energy; the corrected target (79') remains open, and (115)--(116) assume an independent collar lower bound |
| Uniform charge-two insertion bound | Not proved; the available \(O(M^{6/11})\) estimate does not decide whether the true gain is bounded |

The immediate tests are:

1. **Prioritize the exact-\(N\) local TF comparison and the exterior insertion test.** The rounding lemma and coherent-state trial give a fixed-nuclei upper bound without changing particle number, but the standard Lieb--Thirring inequality leaves the kinetic deficit in (243); do not drop that deficit using Lieb--Thirring and Lieb--Oxford alone. Establish a valid lower comparison and then prove the sector-local estimate (245), first in a proton-free ball while controlling the exterior electronic interaction and boundary/IMS cost. The noisy-observation estimate (281)--(288) supplies a dimension-free energy cost for conditioning exact eigenstates, but no local TF profile follows from it. The hard-sector core penalty (274) reduces the remaining comparison to both an IMS payment and the exterior spectral bound (279); neither is established. The Lieb--Thirring core estimates (329)--(330) remove occupation factors but still require kinetic energy to be paid on near-minimizers. The geometric interface estimates and exterior absorption (251)--(258) are proved, but the central-core response (259) remains open; the one-center energy slope is still an alternative sufficient route to (186).
2. **Keep the shell scale as a constrained-coercivity route.** Do not pursue an unconditional quadratic penalty for sharp local-charge sectors. Formulate a multicomponent shell lower bound at the \(k^{9/5}\) trial scale, define the neutral reference and boundary form on a common domain, and control the IMS cost \(\ell^{-2}\langle N_{\rm shell}\rangle\). The scaling and proposed form inequality in Section 3.2 are not proved and do not yet imply (186).
3. **Keep global-scale estimates in their proper scope.** The capacitary core estimate \(O(N^{4/7})\) is conditional on \(O(N)\) kinetic and field-energy inputs and applies only to \(|x|\le d/4\). The pointwise bound \(D(\eta,\eta)+S\ge(7n_c^2+12)/(12d)\) does not supply the required expected upper bound. Neither result proves the one-center slope or (186); the separate charge-convexity comparison gives the \(O(M^{6/11})\) benchmark. Stability/trial estimates at charges \(2\) and \(3\) still lose a factor \(M\).
4. **Audit the helium input.** Independently verify the computer-assisted certificate and the sharp \(N_c(2)=2\) statement in [SH1] before using (105) as a theorem rather than a conditional input.
5. **Repair the core--collar route.** The unrestricted sector bound (79) is false without core energy; investigate (79') and the collar--far-exterior estimate. The geometric bound (191) pays the centered dipole response only under (192); prove that response condition and control the permanent term and exact-Coulomb remainders. Do not use (115)--(116) as independent closure since they assume a collar lower bound.
6. **Stress-test the interacting response on small systems.** Equations (195)--(197) settle the independent-block comparison but not the interacting host. Start with two and three mobile blocks, retaining charge-transfer channels, then test whether the path-uniform response criterion (192) survives before extending to a chain. Defer the separate HeH/BO branch while pursuing the mobile-host radial estimate; its existing conditional results do not certify (186).
7. **Collective susceptibility stress test.** The finite-size two-level data show softening outside the proposed dilute criterion. Test how this behavior changes for three-dimensional configurations and Coulomb blocks; a diverging ratio would falsify that proposed route for the tested family, not prove divergence of the original insertion gain. Examine
   \[
   \chi_N=2\langle W_N^\circ,(H_N-E_N)^{-1}_{\perp}W_N^\circ\rangle,
   \qquad
   \chi_N/\|\mathbf E_N\|_{\ell^2}^2.
   \]
   The inverse is on the orthogonal complement of the ground state, and the probe is centered.
8. **Relative field response.** Do not use the absolute-field target (117). Formulate and prove a bound that controls the defect-induced field relative to the reference state and also handles the microscopic fluctuations appearing in (116).
9. **Kinetic cost of pair deletion.** The exact identity (130) reduces an adaptive helium comparison to the cross interaction minus the electron IMS cost, but the all-state estimate (131) is refuted by (132) for the source-nearest partition. Formulate a non-overcounting relative-kinetic term and prove a bound restricted to the energy regime needed for the spectral-bottom comparison; then show its cost is absorbed by the host.

Only after these tests should the program advance to the charge-convexity route's missing endpoint estimates, the path-uniform active-spectrum condition (39), the threshold-safe conditional Feshbach theorem (46)–(47), and a completed multiscale proof of (43) plus the reaggregated all-orders estimate (45'). The termwise absolute version (45) is refuted and should not be pursued. In parallel, the mobile block construction must retain electron antisymmetry, account for charged and dense sectors, and pay the transition-collar cost. These are separate gates, not consequences of the finite-block calculations.

The existing certified-enclosure route remains the appropriate way to investigate the alternative that the insertion gain diverges: use (56), not differences of unconverged variational energies.

### Source-centered charge-window stability and restoration

The restoration comparison can be written exactly before estimating any cross interaction. Let \(v(x)=|x|^{-1}\), let \(\rho_h\) be a radial probability density supported in \(B_h\), and set
\[
w_h=v-v*\rho_h,\qquad D_h=v-v*\rho_h*\rho_h,\qquad g_h=D_h-w_h.
\]
For a finite configuration \(I=A\sqcup C\) of mobile charges \(z_a\in\{+1,-1\}\), define
\[
V_{\rm short}(I)=\sum_{\substack{a<b\\a,b\in I}}z_az_bD_h(x_a-x_b)
+2\sum_{a\in I}z_aw_h(x_a),
\]
and define \(V_{\rm short}(C)\) by retaining only labels in \(C\). The source has charge \(+2\) at the origin. The change in interaction energy when \(A\) is restored, before adding packet kinetic energy, is
\[
\begin{aligned}
\Delta_A={}&
\sum_{\substack{a<b\\a,b\in A}}z_az_bD_h(x_a-x_b)
+\sum_{\substack{a\in A\\c\in C}}z_az_cw_h(x_a-x_c)
+2\sum_{a\in A}z_aw_h(x_a)\\
={}&V_{\rm short}(I)-V_{\rm short}(C)
-\sum_{\substack{a\in A\\c\in C}}z_az_cg_h(x_a-x_c).
\end{aligned}
\tag{63}
\]
This is an algebraic identity. Opposite-sign cross pairs have a favorable sign in the last term; same-sign pairs are the only potentially adverse ones, and \(g_h\) is supported in \(B_{2h}\). The short-range stability theorem applies to the first two energies when the relevant electron states retain the required antisymmetry; it cannot be applied to individually labelled electron slices without a separate antisymmetry argument.

Choose \(\rho_h=\sigma_h*\sigma_h\), with \(\sigma_h\) a radial probability density supported in \(B_{h/2}\). Then \(g_h\) is of positive type, since with \(m_h(\xi)=|\widehat{\sigma_h}(\xi)|^2\),
\[
\widehat g_h(\xi)=\frac{4\pi}{|\xi|^2}m_h(\xi)(1-m_h(\xi))\ge0,\qquad \xi\ne0,
\tag{64}
\]
For signed point measures \(\mu_A=\sum_{a\in A}z_a\delta_{x_a}\) and \(\mu_C=\sum_{c\in C}z_c\delta_{x_c}\), write
\[
\mathcal D_g(\mu,\nu)=\iint g_h(x-y)\,d\mu(x)\,d\nu(y),\qquad
\|\nu\|_C^2=\frac1{4\pi}\|\nabla(v*\nu)\|_2^2.
\]
The Coulomb norm is first used here on smooth smeared measures and extends by completion. Positivity and \(m_h(1-m_h)\le m_h\) give
\[
\left|\mathcal D_g(\mu_A,\mu_C)\right|
\le\sqrt{\mathcal D_g(\mu_A,\mu_A)\mathcal D_g(\mu_C,\mu_C)}
\le\|\sigma_h*\mu_A\|_C\,\|\sigma_h*\mu_C\|_C.
\tag{65}
\]
Consequently, for every \(\eta>0\),
\[
-\mathcal D_g(\mu_A,\mu_C)
\ge-\eta\|\sigma_h*\mu_A\|_C^2
-\frac{1}{4\eta}\|\sigma_h*\mu_C\|_C^2.
\tag{66}
\]
The second term is a configuration-wise microscopic exterior field. A bound on the field of the mean density does not bound its expectation from above; Jensen gives the mean-field square below the expected microscopic square. Thus (66) identifies a possible payment mechanism but does not itself control the exterior response.

There is also a source-centered refinement of the ball-count proof of short-range stability. Let \(\Omega_s(r)\) be the volume of intersection of two balls of diameter \(s\) whose centers are separated by \(r\), and write
\[
Y_a(r)=\frac{e^{-r/a}}r,\qquad
Y_a(r)=\int_r^\infty b_a(s)\Omega_s(r)\,ds,
\]
with the positive weight \(b_a\) used in the proof of the short-range theorem. For a configuration \(X=(R_1,\ldots,R_M,x_1,\ldots,x_{M+2})\), put
\[
p_s(y)=\#\{j:|R_j-y|<s/2\},\qquad
e_s(y)=\#\{i:|x_i-y|<s/2\},
\]
and define the nonnegative extended-valued functional
\[
\mathfrak Q_a(X)=
\int_0^\infty b_a(s)
\int_{|y|<s/2}
\operatorname{dist}\!\left(2+p_s(y)-e_s(y),[0,2]\right)^2\,dy\,ds.
\tag{67}
\]
For a ball containing the source, let
\[
C_2(p,e)=\binom p2+2p+\binom e2-pe-2e,\qquad d=2+p-e.
\]
The exact count identity and its integer lower bound are
\[
2C_2(p,e)=d^2-p-e-4
\ge \frac12p\,\mathbf1_{\{p\ge1\}}
+\frac12\operatorname{dist}(d,[0,2])^2-4e,
\qquad p,e\in\mathbb Z_{\ge0}.
\tag{68}
\]
For balls not containing the source, the original source-free count estimate applies. Integrating (68) over source-containing ball centers and scales yields the proposed source-charge penalty while retaining the source-proton repulsion.

For the same hypotheses as the short-range stability theorem (a smooth radial compactly supported profile and electronically antisymmetric form-domain states), the resulting short-range estimate is
\[
\alpha T_e+V_{\rm short}
\ge c\sum_{j=1}^M\delta_j^{-1}
+\frac14\langle\mathfrak Q_a\rangle_\Psi
-C_{\alpha,h}(M+1),\qquad
\delta_j=\min\{|R_j|,\min_{k\ne j}|R_j-R_k|\}.
\tag{69}
\]
Here \(T_e\) is the electronic kinetic energy and \(V_{\rm short}\) is the regularized product potential with the charge-two source; take \(\min\varnothing=\infty\) in \(\delta_j\). The proof follows the overlap representation in Theorem 1 of Article III: source-containing balls use (68), other balls use the source-free count bound, and the negative electron terms are controlled by the same truncated inverse-distance estimate and Lieb--Thirring inequality. For a proton at distance \(r\) from the source and nearest-neighbor distance \(d_j\), if \(r\le3d_j\), source-containing balls with \(2r\le s\le(5/2)r\) yield \(c/r\); if \(r>3d_j\), source-free balls with \(2d_j\le s\le(5/2)d_j\) yield \(c/d_j\). In the second case all such overlap centers stay outside \(B(0,s/2)\). These ranges use the uniform lower bound \(b_a(s)\ge c s^{-5}\) for \(s\le a\); distances above a fixed fraction of \(a\) cost only \(O(M+1)\). The positive counts therefore control the required \(\delta_j^{-1}\). The source potential replacement \(w_h-Y_a\) contributes only \(O(M+1)\) after its bounded and \(L^{5/2}\) parts are treated separately. The \(D_h-Y_a\) positive-type remainder has the same linear diagonal error as in the original theorem. This estimate is a short-range result, not a bound on the full product energy or on \(\mathfrak Q_a\) along minimizing sequences; those require the signed long-range response to be controlled as well.

### Radial scales controlled by the charge penalty

For a smooth radial non-increasing profile \(\rho_h\), the compact potential \(w_h\) has a positive overlap representation. With
\[
A(s)=\int_s^h\rho_h(t)t^2\,dt,\qquad \Omega_s(0)=\frac{\pi s^3}{6},
\]
one has
\[
w_h(r)=\int_r^h b_w(s)\Omega_s(r)\,ds,\qquad
b_w(s)=-\frac2\pi\frac{d}{ds}\left(\frac{w_h''(s)}s\right)
=-\frac{8\rho_h'(s)}s+\frac{24\rho_h(s)}{s^2}+\frac{64A(s)}{s^5}\ge0.
\tag{70}
\]
Define the radially averaged configuration charge
\[
q_s(X)=2+\sum_j\frac{\Omega_s(|R_j|)}{\Omega_s(0)}
-\sum_i\frac{\Omega_s(|x_i|)}{\Omega_s(0)}.
\tag{71}
\]
Fubini's theorem identifies \(q_s\) as the average of \(2+p_s(y)-e_s(y)\) over \(|y|<s/2\). Hence the signed insertion observable \(C_h[\Psi]=\langle\sum_iw_h(x_i)-\sum_jw_h(R_j)\rangle_\Psi\) obeys
\[
C_h[\Psi]=\int_0^h b_w(s)\Omega_s(0)\,
\mathbb E_\Psi[\,2-q_s(X)\,]\,ds,
\tag{72}
\]
where \(\mathbb E_\Psi\) denotes expectation in the configuration probability density \(|\Psi|^2\).

Jensen's inequality applied to (67) gives
\[
\mathbb E_\Psi\mathfrak Q_a(X)\ge
\int_0^\infty b_a(s)\Omega_s(0)\,
\mathbb E_\Psi\!\left[\operatorname{dist}(q_s(X),[0,2])^2\right]ds.
\tag{73}
\]
For any fixed \(0<s_0<h\), Cauchy--Schwarz and (72)--(73) therefore imply
\[
C_h^{(\ge s_0)}[\Psi]\le C_0(s_0,h)+C_1(s_0,h)
\sqrt{\mathbb E_\Psi\mathfrak Q_a(X)},
\qquad
C_h^{(\ge s_0)}=\int_{s_0}^h b_w(s)\Omega_s(0)
\mathbb E_\Psi[2-q_s(X)]\,ds.
\tag{74}
\]
The constants are finite when \(\int_{s_0}^h b_w(s)^2\Omega_s(0)/b_a(s)\,ds<\infty\). Thus the charge penalty controls the outer part of the radial response, not the whole observable.

The omitted small scales cannot be recovered from \(\mathfrak Q_a\) alone for arbitrary states. With \(M=0\), two opposite-spin electrons concentrated in packets of width \(\varepsilon\) around the source have \(q_s=2-e_s\in[0,2]\) in every source-containing ball, so \(\mathfrak Q_a=0\), while \(C_h\) is of order \(\varepsilon^{-1}\) and \(T_e\) is of order \(\varepsilon^{-2}\). This is not a counterexample on minimizing sequences; it shows that the core must be paid for by a separate local-energy or helium comparison.

There is an occupation-free way to pay these microscopic scales with localized kinetic energy. For \(0<s_0<h\), define
\[
w_h^{<s_0}(r)=\int_r^{s_0}b_w(s)\Omega_s(r)\,ds,
\qquad
w_h^{\ge s_0}=w_h-w_h^{<s_0},
\]
with \(w_h^{<s_0}(r)=0\) for \(r\ge s_0\). The nonnegative representation (70) and \(w_h=|x|^{-1}-|\,\cdot\,|^{-1}*\rho_h\) imply
\[
0\le w_h^{<s_0}(r)\le \frac{\mathbf 1_{\{r<s_0\}}}{r},
\qquad
\|w_h^{<s_0}\|_{5/2}\le C s_0^{1/5}.
\]
Let \(\gamma\) be the electronic one-particle density matrix, choose a smooth cutoff \(\chi_{s_0}=1\) on \(B_{s_0}\) supported in \(B_{2s_0}\), and set
\[
\gamma_{s_0}=\chi_{s_0}\gamma\chi_{s_0},
\qquad
T_{s_0}=\frac12\operatorname{Tr}(-\Delta\gamma_{s_0}).
\]
The fermionic Lieb--Thirring inequality, with the fixed electron spin multiplicity included in its constant, gives \(\int\rho_{s_0}^{5/3}\le C T_{s_0}\), where \(\rho_{s_0}=\chi_{s_0}^2\rho_e\). Since \(\chi_{s_0}=1\) on the support of \(w_h^{<s_0}\), Hölder's inequality and Young's inequality yield
\[
\begin{aligned}
\left\langle\sum_i w_h^{<s_0}(x_i)\right\rangle_\Psi
&\le C s_0^{1/5}T_{s_0}^{3/5}\\
&\le \varepsilon T_{s_0}
+C\varepsilon^{-3/2}s_0^{1/2},
\qquad \varepsilon>0.
\end{aligned}
\tag{329}
\]
No total-electron-number or local-occupation factor appears. The kinetic term is essential and is not known to be uniformly bounded on the relevant minimizing sequences; thus (329) does not by itself close the small-scale response or (186).

The positive-type estimate (66) suggests a complementary, still-open relative-coercivity target. For a sector \(A\), let \(\mathcal R_A\) retain the signed defect--exterior interaction and collar terms, let \(\mu_{A^c}\) be the exterior microscopic charge measure, and choose \(\rho_h=\sigma_h*\sigma_h\). One would need, for a fixed collar neighborhood,
\[
\mathcal R_A(\psi_A)+c\,\mathbb E_{\psi_A}
\|\sigma_h*\mu_{A^c}\|_C^2
\ge-C\bigl(1+\mathbb E_{\psi_A}N_{\rm collar}\bigr).
\tag{75}
\]
This must be proved relative to the interacting exterior and uniformly in particle number; it does not follow from the isolated-block gap, the mean-field energy (11), or the short-range estimate (69). The separated-support estimate below can replace control of a sufficiently distant field component, if its self-field is retained in the exterior energy. It does not control the transition collar. The small-scale core comparison and relative collar control are separate remaining steps before the signed criterion (9) could close the \(q=2\) problem.

### Geometric coercivity for separated Coulomb fields

Let \(\sigma,\nu\) be finite-energy charge distributions with
\[
\operatorname{supp}\sigma\subset B_L,\qquad
\operatorname{supp}\nu\subset\mathbb R^3\setminus B_R,\qquad R\ge8L.
\]
Write \(\mathcal E_\mu=-\nabla(v*\mu)\),
\(\|\mu\|_C^2=(4\pi)^{-1}\int|\mathcal E_\mu|^2\), and
\(\mathcal D(\sigma,\nu)=\iint |x-y|^{-1}\,d\sigma(x)d\nu(y)\). Then
\[
|\mathcal D(\sigma,\nu)|
\le\left(\frac1{\sqrt8}+\sqrt{\frac{2L}{R}}\right)
\|\sigma\|_C\|\nu\|_C.
\tag{76}
\]
No neutrality assumption is imposed. Indeed,
\(\mathcal D(\sigma,\nu)=(4\pi)^{-1}\int\mathcal E_\sigma\cdot\mathcal E_\nu\).
On \(B_{R/2}\), each component of \(\mathcal E_\nu\) is harmonic. Expanding in spherical harmonics shows
\(\|f\|_{L^2(B_{R/2})}^2\le\frac18\|f\|_{L^2(B_R)}^2\)
for every harmonic \(f\) on \(B_R\): the degree-\(l\) contribution has ratio \(2^{-(2l+3)}\). On the complementary region, the multipole expansion of \(\mathcal E_\sigma\) is valid because \(R/2\ge4L\). The field energy outside radius \(s\) of each degree-\(l\) multipole scales as \(s^{-2l-1}\), so orthogonality of spherical harmonics gives
\[
\|\mathcal E_\sigma\|_{L^2(\mathbb R^3\setminus B_{R/2})}^2
\le\frac{2L}{R}\|\mathcal E_\sigma\|_{L^2(\mathbb R^3)}^2.
\]
Applying Cauchy--Schwarz separately inside and outside \(B_{R/2}\) proves (76). The \(l=0\) term is included, so \(\sigma\) may have nonzero total charge.

Put \(\kappa=1/\sqrt8+\sqrt{2L/R}\). Since \(R\ge8L\), \(\kappa\le1/\sqrt8+1/2<1\). The inequality \(xy\le(x^2+y^2)/2\) then yields
\[
\frac12\|\sigma\|_C^2+\mathcal D(\sigma,\nu)+\frac12\|\nu\|_C^2
\ge c_0\bigl(\|\sigma\|_C^2+\|\nu\|_C^2\bigr),
\qquad
c_0=\frac12\left(\frac12-\frac1{\sqrt8}\right)>0.0732.
\tag{77}
\]
This is a deterministic field-space result; it uses neither a block gap nor independence or a dipole approximation.

In a sector decomposition, suppose \(\tau_A\) is supported in \(B_L\) and split the smoothed exterior charge as
\(\nu_b=\nu_{\rm near}+\nu_{\rm far}\), with
\(\operatorname{supp}\nu_{\rm far}\subset\mathbb R^3\setminus B_{8L}\). Then (77) gives
\[
\frac12\|\tau_A\|_C^2+\mathcal D(\tau_A,\nu_{\rm far})
+\frac12\|\nu_{\rm far}\|_C^2
\ge c_0\bigl(\|\tau_A\|_C^2+\|\nu_{\rm far}\|_C^2\bigr).
\tag{78}
\]
The current localization does not meet this hypothesis: it gives
\(\operatorname{supp}\tau_A\subset B_{2R+h}\) but only
\(\operatorname{supp}\nu_b\subset\mathbb R^3\setminus B_{R-h}\).
Moreover, applying (78) to the sector energy requires extracting the far-field self-energy \(\frac12\|\nu_{\rm far}\|_C^2\) from the interacting exterior relative energy without subtracting an uncontrolled term. A three-region decomposition (core, collar, far exterior) is therefore still needed; (78) handles only the core--far cross term.

For the sharp three-region picture, the collar is \(B_{8L}\setminus B_L\), \(N_{\rm collar}\) counts mobile particles there, and \(\nu_{\rm collar}\) is their smoothed charge. A smooth localization would enlarge the collar by its transition widths. The quantity \(\mathcal R_{\rm collar}\) must include the signed core--collar interactions, the collar energy relative to its own interacting bottom, and all localization corrections. One possible target, uniformly over sectors and particle number, is
\[
\mathcal R_{\rm collar}(\psi_A)
+c\,\mathbb E_{\psi_A}\|\nu_{\rm collar}\|_C^2
\ge-C(1+L)^p\bigl(1+\mathbb E_{\psi_A}N_{\rm collar}\bigr).
\tag{79}
\]
This is an open coercivity problem, not a consequence of the short-range estimate. If it can be proved together with the field-energy extraction above, the separated-support lemma would reduce the long-range part of the sector estimate to the field outside the collar; it would not, by itself, prove the signed endpoint bound or uniform charge-two insertion.

The unrestricted sector form (79) is in fact false without including the core energy. For a sector with \(k\) electrons in \(B_{L/2}\) and one collar proton near \(y=2Le_1\), the signed core--proton Coulomb term obeys
\[
\mathcal D\!\left(2\delta_0-\sum_{i\in A}\delta_{x_i},\delta_y\right)
=\frac2{|y|}-\sum_{i\in A}\frac1{|y-x_i|}
\le\frac1L-\frac{2k}{5L},
\]
while \(N_{\rm collar}=1\) and the proton's smoothed self-field is \(K_h(0)\), independent of \(k\). This rules out a sector-uniform lower bound of the form (79) for arbitrary localized sectors; it is not a counterexample restricted to almost-minimizers of the full Hamiltonian, since the core energy has been omitted. A corrected target must include that cost, for example
\[
\mathcal K_A+\mathcal R_{\rm collar}(\psi_A)
+c\,\mathbb E_{\psi_A}\|\nu_{\rm collar}\|_C^2
\ge-C_L\bigl(1+\mathbb E_{\psi_A}N_{\rm collar}\bigr),
\tag{79'}
\]
where \(\mathcal K_A\) is the core energy relative to its reference bottom. This corrected estimate is also open.

### Sharper separated-field coercivity

The fixed cut at \(R/2\) in (76) leaves a nonzero limiting angle. Optimizing the cut removes that artifact. For finite-energy charge distributions with
\(\operatorname{supp}\sigma\subset B_L\), \(\operatorname{supp}\nu\subset\mathbb R^3\setminus B_R\), and \(R\ge8L\), set \(\delta=L/R\). For \(0<t<1\), harmonic expansion of each component of \(\mathcal E_\nu\) gives
\(\|\mathcal E_\nu\|_{L^2(B_{tR})}\le t^{3/2}\|\mathcal E_\nu\|_{L^2(\mathbb R^3)}\).
The multipole expansion of \(\mathcal E_\sigma\), including its monopole, gives
\(\|\mathcal E_\sigma\|_{L^2(\mathbb R^3\setminus B_{tR})}
\le\sqrt{L/(tR)}\|\mathcal E_\sigma\|_{L^2(\mathbb R^3)}\); when \(tR<L\) this follows trivially from the full norm. Splitting the field inner product at \(tR\) and minimizing in \(t\) yields

$$
|\mathcal D(\sigma,\nu)|
\le \kappa_{L,R}\|\sigma\|_C\|\nu\|_C,\qquad
\kappa_{L,R}=\frac{4}{3^{3/4}}\left(\frac LR\right)^{3/8}.
\tag{80}
$$

The minimizer is \(t=3^{-1/2}(L/R)^{1/4}\). In particular \(\kappa_{L,R}\to0\) as \(R/L\to\infty\), without a neutrality assumption. For any \(\beta>0\), completing the square gives

$$
\frac12\|\sigma\|_C^2+\mathcal D(\sigma,\nu)
+\frac\beta2\|\nu\|_C^2
\ge \frac12\left(1-\frac{\kappa_{L,R}^2}{\beta}\right)\|\sigma\|_C^2,
\qquad \kappa_{L,R}<\sqrt\beta.
\tag{81}
$$

Thus absorption of the core cross term requires only a positive exterior-field coefficient, provided the separation is chosen accordingly. This estimate does not itself produce that coefficient from the interacting exterior energy.

There is a sharper version when the core charge is split into its monopole and neutral part. Let \(Q=\int d\sigma\), let \(\omega_L\) be the uniform probability measure on \(\partial B_L\), and set \(\sigma_0=\sigma-Q\omega_L\). Newton's theorem and orthogonality of the spherical mean give

$$
\|\sigma\|_C^2=\frac{Q^2}{L}+\|\sigma_0\|_C^2,\qquad
\mathcal D(\sigma,\nu)=QP_\nu+\mathcal D(\sigma_0,\nu),\qquad
P_\nu=\int\frac{d\nu(y)}{|y|}.
\tag{82}
$$

The neutral core has no monopole. Harmonic expansion, starting at multipole order one, yields

$$
|\mathcal D(\sigma_0,\nu)|
\le \frac{3}{\sqrt2}\left(\frac LR\right)^{3/2}
\|\sigma_0\|_C F_R(\nu),\qquad
F_R(\nu)^2=\frac1{4\pi}\int_{B_R}|\mathcal E_\nu(x)|^2\,dx.
\tag{83}
$$

For each multipole \(\ell\ge1\), the normalized coefficient is
\((2\ell+1)/\sqrt{\ell(\ell+1)}(L/R)^{\ell+1/2}\); its maximum is attained at \(\ell=1\). Applying Young's inequality to (83) leaves a positive fraction of the neutral-core energy. The monopole can be treated separately. Suppose \(\nu\) is supported outside \(B_{R_0}\), \(R_0>L\), and define \(G(r)=q+\nu(B_r)\), \(0\le q\le2\), and
\(D_0(R_0)=\frac12\int_{R_0}^\infty G(r)^2r^{-2}\,dr\).
Layer-cake integration and Cauchy–Schwarz give
\(|P_\nu+q/R_0|\le\sqrt{2D_0(R_0)/R_0}\). Consequently,

$$
\begin{aligned}
\frac12\|\sigma\|_C^2+\mathcal D(\sigma,\nu)
\ge{}&\frac{Q^2}{4L}+\frac14\|\sigma_0\|_C^2
-2q^2\frac{L}{R_0^2}
-4\frac{L}{R_0}D_0(R_0)\\
&-\frac92\left(\frac{L}{R_0}\right)^3F_{R_0}(\nu)^2.
\end{aligned}
\tag{84}
$$

This separates the radial monopole channel from the harmonic multipole channel. Its application to the insertion problem still requires a genuine support gap: the present core and exterior supports overlap in the transition collar.

For separated centers \(c_j\), \(|c_i-c_j|\ge d\), \(|c_j|\ge R_0\ge4L+d\), define the center field \(\mathcal E_j=\nabla(v*\tau)(c_j)\). Since \(|\nabla(v*\tau)|^2\) is subharmonic outside \(B_L\), the mean-value inequality on disjoint balls gives

$$
\sum_j|\mathcal E_j|^2
\le \frac{C}{d^3}
\begin{cases}
(L/R_0)\|\tau\|_C^2,&\int d\tau\ne0,\\
(L/R_0)^3\|\tau\|_C^2,&\int d\tau=0.
\end{cases}
\tag{85}
$$

There is also a center-sampling estimate for a smoothed collar charge that does not require the centers to lie outside a source-centered sphere. Let \(\mu_C\) be the microscopic collar charge, \(\rho_C=\sigma_h*\mu_C\), \(\mathcal E_C=-\nabla(v*\rho_C)\), and \(X_C=\|\rho_C\|_C^2=(4\pi)^{-1}\int|\mathcal E_C|^2\). If the centers satisfy \(|c_i-c_j|\ge d\) and each ball \(B(c_j,d/3)\) is disjoint from \(\operatorname{supp}\rho_C\), then \(\mathcal E_C\) is harmonic on these balls and \(|\mathcal E_C|^2\) is subharmonic. The mean-value inequality and disjointness give
$$
\sum_j|\mathcal E_C(c_j)|^2
\le\frac{81}{4\pi d^3}\int_{\mathbb R^3}|\mathcal E_C(x)|^2\,dx
=\frac{81}{d^3}X_C.
\tag{191}
$$
No neutrality assumption on \(\mu_C\) is used. This is a geometric field bound for the dipole amplitudes sampled at the block centers; it does not estimate the host response or the multipole remainder of the exact Coulomb interaction.

Combining (85) with the exact oscillator response (32), if
\(\|\Omega^{-1}\mathbb T\Omega^{-1}\|\le\kappa_{\rm osc}<1\) and
\(\Omega\ge\omega_*I\), gives

$$
\frac12\|\tau\|_C^2+\Delta E_{\rm osc}
\ge\frac12(1-\varepsilon_{\rm osc})\|\tau\|_C^2,\qquad
\varepsilon_{\rm osc}=
\frac{C}{(1-\kappa_{\rm osc})\omega_*^2d^3}
\begin{cases}
L/R_0,&\int d\tau\ne0,\\
(L/R_0)^3,&\int d\tau=0.
\end{cases}
\tag{86}
$$

For sufficiently large separation, \(\varepsilon_{\rm osc}<1\). This is a nonperturbative closure for the stated harmonic model, not for Coulomb blocks: the matrix bound controls the dipolar quadratic Hamiltonian but not higher quantum correlations.

### Two interacting blocks and the chain obstruction

The centered response inequality can be proved for two confined neutral blocks with their full Coulomb interaction. Let their supports lie in balls of radius \(a\), with center separation \(r\ge4a\), and let each block have total charge zero and charge variation at most \(Z_*\). Let \(H_0=h_1+h_2\) have a simple product ground state \(\Omega_0\), energy \(e\), and gap at least \(g>0\). Neutrality permits the exact double-difference representation

$$
\begin{aligned}
V_{12}=\sum_{\alpha,\beta}z_\alpha z_\beta\big[
&v(c+u_\alpha-v_\beta)-v(c+u_\alpha)\\
&-v(c-v_\beta)+v(c)\big],
\end{aligned}
\qquad J=C Z_*^2a^2r^{-3},\quad \|V_{12}\|\le J,
\tag{87}
$$

where \(c=c_1-c_2\), and \(u_\alpha,v_\beta\) are internal coordinates. The bound follows from the second finite difference and \(\|D^2v(x)\|\le C|x|^{-3}\). For \(H=H_0+V_{12}\), min–max gives
\(\operatorname{gap}(H)\ge g-2J\). If \(J\le g/4\), \(H\) has a simple ground state \(\Omega\), energy \(E\), and gap \(\gamma\ge g/2\).

Let \(d_j=\sum_{\alpha\in j}z_\alpha u_\alpha\), so \(\|d_j\|\le Z_*a\), and
\(W_{\boldsymbol{\mathcal E}}=\mathcal E_1\cdot d_1+\mathcal E_2\cdot d_2\).
For \(W^\circ=W_{\boldsymbol{\mathcal E}}-\langle\Omega,W_{\boldsymbol{\mathcal E}}\Omega\rangle\), write a normalized state as \(\Phi=b\Omega+\eta\), \(\eta\perp\Omega\). Then
\(|\langle W^\circ\rangle_\Phi|\le4\|W_{\boldsymbol{\mathcal E}}\|\|\eta\|\),
\(\|W_{\boldsymbol{\mathcal E}}\|\le\sqrt2 Z_*a\|\boldsymbol{\mathcal E}\|_{\ell^2}\), and
\(\langle H-E\rangle_\Phi\ge\gamma\|\eta\|^2\). Hence

$$
\begin{aligned}
|\langle W^\circ\rangle_\Phi|^2
&\le\frac{32Z_*^2a^2}{\gamma}\|\boldsymbol{\mathcal E}\|_{\ell^2}^2
\langle\Phi,(H-E)\Phi\rangle\\
&\le\frac{64Z_*^2a^2}{g}\|\boldsymbol{\mathcal E}\|_{\ell^2}^2
\langle\Phi,(H-E)\Phi\rangle.
\end{aligned}
\tag{88}
$$

The first inequality proves the centered response estimate for the interacting two-block Hamiltonian, not just for independent atoms or a dipole-truncated interaction. Its constant is uniform in the separation once \(J\le g/4\).

The permanent response admits a separate two-block perturbation estimate. If \(\Omega_0\) is a product of radial neutral block ground states and the defect potential is harmonic on each block, then
\(\langle\Omega_0,W_\tau\Omega_0\rangle=0\). Projection of the eigenvalue equation onto \(\Omega_0^\perp\), together with \(|E-e|\le J\), gives

$$
\|Q_0\Omega\|\le\frac{J}{g-J},\qquad
|\langle\Omega,W_\tau\Omega\rangle|
\le\frac{2\sqrt2J}{g-J}\|W_\tau\|.
\tag{89}
$$

To use (89), the exact defect-block interaction must be bounded by a field norm over each block (or by a center-field term plus an explicit higher-multipole remainder). A bound using only the field sampled at the centers does not automatically control the exact Coulomb interaction throughout the blocks. With a block-local field norm, the separated-field estimates above can make the permanent term absorbable for two blocks; this does not establish a uniform many-block bound.

For a one-dimensional chain of \(n\) such blocks with spacing \(d\), (87) gives

$$
\sup_i\sum_{j\ne i}\|V_{ij}\|
\le C Z_*^2a^2d^{-3}\zeta(3),\qquad
\sum_{i<j}|E_{ij}^{(2)}|
\le Cn d^{-6}\zeta(6).
\tag{90}
$$

Thus the local interaction sum and the total second-order pair correction are controlled (the latter extensively). But the direct global perturbation estimate gives only
\(\|V_{\rm inter}\|\le Cn d^{-3}\); the two-block min–max gap argument therefore does not imply a gap or response constant uniform in \(n\). Fixed-order triangle sums do not solve the all-orders problem either. The next target is a response bound relative to the *interacting chain ground state*, potentially after constructing a dressed reference state; the required uniform estimate remains open.

One possible formulation uses a dressed reference
\(\Omega_{\rm dr}=U_{\rm dr}\bigotimes_j\phi_j\) and transformed probe
\(\widetilde W_{\boldsymbol{\mathcal E}}=U_{\rm dr}^*W_{\boldsymbol{\mathcal E}}U_{\rm dr}\). The target would be

$$
\left|
\left\langle\widetilde W_{\boldsymbol{\mathcal E}}
-\langle\Omega_{\rm dr},
\widetilde W_{\boldsymbol{\mathcal E}}\Omega_{\rm dr}\rangle
\right\rangle_\Phi
\right|^2
\le C\|\boldsymbol{\mathcal E}\|_{\ell^2}^2
\langle\Phi,(H_{\rm int}-E_{\rm int})\Phi\rangle,
\tag{91}
$$

with \(C\) independent of chain length. Constructing \(U_{\rm dr}\) and proving this estimate, including connected higher-order correlations, remain open; the two-block result does not imply them.

### Core-scale test

The source-centered charge penalty does not by itself control the small-scale part of the radial response. Since
\([Q_M(r)]_+\le\int_{B_r}\rho_e(x)\,dx\), Fubini gives

$$
I_{\rm core}(R)
\le \int_{B_R}\left(\frac1{|x|}-\frac1R\right)\rho_e(x)\,dx.
\tag{92}
$$

Let \(\chi_R\) be a smooth cutoff equal to one on \(B_R\), supported in \(B_{2R}\), and satisfying \(\|\nabla\chi_R\|_\infty\le C/R\). For a normalized state, set
\(T_{e,\mathrm{loc}}=\frac12\sum_i\|\nabla_{x_i}(\chi_R\Psi)\|_2^2\).
Hardy's inequality, Cauchy–Schwarz, and the product rule imply

$$
I_{\rm core}(R)
\le16\varepsilon T_{e,\mathrm{loc}}
+\left(\frac{C\varepsilon}{R^2}+\frac1{4\varepsilon}\right)
\langle N_e(B_{2R})\rangle_\Psi,\qquad \varepsilon>0.
\tag{93}
$$

Thus a uniform core bound would follow from uniform local kinetic and occupation bounds on minimizing sequences. The present stability estimate does not provide either: its remainder is extensive in \(M\), and \(\mathfrak Q_a\) does not see all small-scale configurations.

This limitation can be checked explicitly with \(M=0\) and two opposite-spin electrons in the same normalized Gaussian orbital
\(\phi_\epsilon(x)=(\pi\epsilon^2)^{-3/4}e^{-|x|^2/(2\epsilon^2)}\).
Writing
\(F(t)=\operatorname{erf}(t)-2t e^{-t^2}/\sqrt\pi\), their enclosed charge is \(Q_0(r)=2F(r/\epsilon)\), and

$$
I_{\rm core}(R)=\frac2\epsilon
\int_0^{R/\epsilon}\frac{F(t)}{t^2}\,dt
\sim\frac4{\sqrt\pi\,\epsilon},\qquad
\mathfrak Q_a=0,\qquad T_e=\frac3{2\epsilon^2}.
\tag{94}
$$

The divergent kinetic cost means this is not a counterexample on minimizing sequences. It does show that the charge penalty alone cannot establish the core estimate; a local energy comparison, for example with the two-electron helium problem, is still needed. The restoration argument also leaves the relative microscopic exterior-field estimate (75) open.

For fixed \(R>0\), the same fermionic inequality improves (93) by removing its occupation term, at the price of an explicit local kinetic contribution. Let \(\gamma\) be the one-particle density matrix of a normalized electronic state, let \(\chi_R=1\) on \(B_R\) be smooth and supported in \(B_{2R}\), and put
\[
\gamma_R=\chi_R\gamma\chi_R,\qquad
T_R=\frac12\operatorname{Tr}(-\Delta\gamma_R),\qquad
\rho_R=\chi_R^2\rho_e.
\]
Since \(I_{\rm core}(R)\le\int f_R\rho_R\), where \(f_R(x)=(|x|^{-1}-R^{-1})\mathbf1_{\{|x|<R\}}\), scaling gives \(\|f_R\|_{5/2}\le C R^{1/5}\). The fermionic Lieb--Thirring bound \(\int\rho_R^{5/3}\le C T_R\) and Hölder therefore show
\[
I_{\rm core}(R)
\le C R^{1/5}T_R^{3/5}
\le \varepsilon T_R+C\varepsilon^{-3/2}R^{1/2},
\qquad \varepsilon>0.
\tag{330}
\]
The constants are independent of the total electron number. This estimate is stronger than (93) as a local form bound, but it still requires control of \(T_R\) in the actual near-minimizers; no such uniform control is proved here.

### A two-level dipolar chain: numerical test and positive path bound

Finite-size diagonalization of the reduced two-level model provides a stress test, not a proof. Take
\(g=3/8\), \(d_j=\sigma_j^x\), and

$$
H_N=g\sum_{j=1}^N |1\rangle_j\langle1|
-2\sum_{i<j}\frac{\sigma_i^x\sigma_j^x}{d^3|i-j|^3}.
\tag{95}
$$

For \(d=4\), the largest susceptibility is normalized by \(\|\mathbf E\|_2^2\), so it tests arbitrary fields rather than only the uniform probe. For comparison, \(d=2.3\) is outside the weak-coupling condition below.

| \(d\) | \(N\) | Odd-sector gap | \(\chi_{\max}/\|\mathbf E\|_2^2\) | Uniform-field response |
|---:|---:|---:|---:|---:|
| 4 | 2 | 0.3451 | 6.278 | 6.278 |
| 4 | 4 | 0.3212 | 7.223 | 7.139 |
| 4 | 8 | 0.3074 | 7.880 | 7.725 |
| 4 | 12 | 0.3030 | 8.105 | 7.943 |
| 4 | 18 | 0.3005 | 8.242 | 8.093 |
| 2.3 | 4 | 0.13199 | 33.65 | — |
| 2.3 | 8 | 0.05292 | 154.37 | — |
| 2.3 | 12 | 0.02418 | 521.70 | — |
| 2.3 | 16 | 0.01139 | 1549.37 | — |

These finite-size values are diagnostics only and do not enter a proof; their diagonalization script and reference output should accompany any reproducible release. The growth at \(d=2.3\) is a soft-mode diagnostic outside the dilute-chain criterion, not a counterexample to it. The path expansion below proves a uniform result when \(J_*<h\).

More generally, let
\(H_N=-h\sum_iX_i-\sum_{i<j}J_{ij}Z_iZ_j\),
where \(J_{ij}\ge0\), \(J_*=\sup_i\sum_{j\ne i}J_{ij}\), and \(Z_i\) is the dipole probe. For a finite one-dimensional open chain or ring, set
\(h=3/16\) and \(J_{ij}=2/(d^3r_{ij}^3)\), where \(r_{ij}\) is the line or cyclic distance. Then

$$
J_*\le\frac{4\zeta(3)}{d^3}.
\tag{96}
$$

**Theorem (uniform active response of the reduced chain).** If \(J_*<h\), the ground state is unique, and for every real \(\mathbf E\),

$$
\chi_N(\mathbf E)
=2\langle W_{\mathbf E}\Omega_N,
(H_N-E_N)_{\perp}^{-1}W_{\mathbf E}\Omega_N\rangle
\le\frac{\|\mathbf E\|_2^2}{h-J_*},
\qquad
\inf\operatorname{supp}\mu_{\mathbf E}\ge2(h-J_*),
\tag{97}
$$

uniformly in \(N\). Here \(W_{\mathbf E}=\sum_iE_iZ_i\), and
\(\mu_{\mathbf E}\) is the spectral measure of \(W_{\mathbf E}\Omega_N\) for \(H_N-E_N\). The spectral conclusion is an **active** gap for this family of probes; it does not assert a gap throughout the odd sector.

To prove the theorem, write
\(C_{ij}(t)=\langle\Omega_N,Z_i e^{-t(H_N-E_N)}Z_j\Omega_N\rangle\)
and \(f(t)=e^{-2h|t|}\). At finite inverse temperature \(\beta\), take a Trotter mesh \(\epsilon=\beta/m\). The corresponding classical Ising model on the finite space-time graph has temporal high-temperature weight \(e^{-2h\epsilon}\) and spatial weights \(\tanh(\epsilon J_{ij})\le\epsilon J_{ij}\). For a finite ferromagnetic Ising graph with edge weights \(t_e=\tanh K_e\), where \(\partial A\) denotes the set of odd-degree vertices of the edge set \(A\), its high-temperature expansion gives
\[
\langle s_us_v\rangle
=\frac{\sum_{\partial A=\{u,v\}}\prod_{e\in A}t_e}
{\sum_{\partial A=\varnothing}\prod_{e\in A}t_e}
\le \sum_{\pi:u\leadsto v}\prod_{e\in\pi}t_e.
\]
Indeed, choose a path in each subgraph \(A\) with odd boundary \(\{u,v\}\) and delete its edges; the remainder has even boundary. Summing over the chosen paths and then over all even subgraphs bounds the numerator by the path sum times the denominator. This uses positivity and does not require the chosen path to be unique.

For \(k\in\{0,\ldots,m-1\}\), periodize the temporal path weight by
\[
F_{\beta,\epsilon}(k\epsilon)
=\sum_{\ell\in\mathbb Z}e^{-2h|k\epsilon+\ell\beta|}.
\]
This dominates the sum of the two simple temporal arcs between the corresponding time slices. Define periodic discrete convolution by
\[
(F*_\epsilon G)(k\epsilon)
=\epsilon\sum_{s=0}^{m-1}F(s\epsilon)G((k-s)\epsilon\bmod\beta).
\]
Write \(C_{ij}^{(\beta,\epsilon)}(t)\) for the normalized classical spin correlation at the corresponding space-time vertices. Project a space-time path with \(n\) spatial edges onto its spatial sequence
\(\gamma=(i=i_0,i_1,\ldots,i_n=j)\). These projected spatial walks may revisit a site at distinct imaginary times; they are not restricted to be simple. Summing the temporal segments and using \(\tanh(\epsilon J_{uv})\le\epsilon J_{uv}\) gives, for mesh times \(t\),
\[
C_{ij}^{(\beta,\epsilon)}(t)
\le
\sum_{n\ge0}\ \sum_{\substack{\gamma:i\to j\\|\gamma|=n}}
\left(\prod_{(u,v)\in\gamma}J_{uv}\right)
F_{\beta,\epsilon}^{*_\epsilon(n+1)}(t).
\]
The normalization here is important: each spatial edge contributes \(\epsilon J_{uv}\), and writing the \(n\) temporal sums as discrete convolutions contributes precisely the same \(n\) factors of \(\epsilon\). Thus the displayed product contains \(\prod J_{uv}\) and the convolution, with no additional mesh factor.

The periodized kernel satisfies
\[
\epsilon\sum_{k=0}^{m-1}F_{\beta,\epsilon}(k\epsilon)
=\epsilon\coth(h\epsilon),
\qquad
\|F_{\beta,\epsilon}\|_\infty\le\coth(h\beta).
\]
Consequently, the contribution from walks with \(n\) spatial edges is bounded by
\(\coth(h\beta)[J_*\epsilon\coth(h\epsilon)]^n\).
Since \(\epsilon\coth(h\epsilon)\to h^{-1}\), when \(J_*<h\) one can choose \(\epsilon_0>0\) so that this is a geometric bound, uniform in \(n\), in the system size, and in \(\beta\ge\beta_0>0\), for all \(\epsilon\le\epsilon_0\). For any fixed \(t\), take mesh times tending to \(t\); at fixed \(\beta\), the Trotter limit then gives the finite-temperature correlation. Next let \(\beta\to\infty\). For fixed finite \(N\), positivity improvement gives a unique ground state, and the finite-temperature correlations converge to \(C_{ij}(t)\). The periodized kernel converges to \(f\); the uniform geometric majorant permits these limits in the spatial-walk sum. This proves the continuum path bound

$$
\begin{aligned}
C_{ij}(t)
&\le\sum_{n\ge0}\ \sum_{\substack{\gamma:i\to j\\|\gamma|=n}}
\left(\prod_{(u,v)\in\gamma}J_{uv}\right)
f^{*(n+1)}(t),\\
&\hspace{20mm} f(t)=e^{-2h|t|}.
\end{aligned}
\tag{98}
$$

The \(n=0\) term is present only for \(i=j\). For \(0\le\mu<2(h-J_*)\), since
\(\int_{\mathbb R}e^{\mu|t|}f(t)\,dt=2/(2h-\mu)\), each even convolution has half of its weighted full-line integral on \(t\ge0\), and the spatial walk sum of length \(n\), with origin fixed, is at most \(J_*^n\), the path estimate gives

$$
\sup_i\sum_j\int_0^\infty e^{\mu t}C_{ij}(t)\,dt
\le\frac1{2h-\mu-2J_*}.
\tag{99}
$$

For clarity, the weighted convolution estimate used here is
\(\int_{\mathbb R}e^{\mu|t|}f^{*k}(t)\,dt
\le[2/(2h-\mu)]^k\), for \(0\le\mu<2h\); evenness divides this bound equally between the positive and negative half-lines. At \(\mu=0\), the Schur bound on the nonnegative correlation matrix yields the susceptibility estimate in (97). For \(0<\mu<2(h-J_*)\), the spectral representation and the finite weighted integral imply that \(\mu_{\mathbf E}\) has no support at or below \(\mu\). Taking the supremum over such \(\mu\) gives the active-gap bound. Positivity improvement in the \(Z\)-basis, since transverse-field flips connect every spin configuration, gives uniqueness independently.

For the dipolar chain, \(J_*<h\) follows if

$$
d>\left(\frac{64\zeta(3)}3\right)^{1/3}=2.94891\ldots.
\tag{100}
$$

At \(d=4\), the theorem gives
\(\gamma_{\rm act}\ge(3-\zeta(3))/8=0.224743\ldots\) and
\(\chi_N(\mathbf E)\le16/(3-\zeta(3))\|\mathbf E\|_2^2=8.89906\ldots\|\mathbf E\|_2^2\), uniformly in \(N\). At \(d=2.3\), \(J_*<h\) fails, so the theorem makes no claim. The earlier unweighted Kirkwood–Thomas excitation expansion is not used: its translation sums were not controlled. This path argument is separate from that preliminary approach.

These bounds close the reduced two-level chain's active response at \(d=4\). They do not prove the full odd-sector gap, the arbitrary-state inequality (34), or the response of Coulomb blocks. The positive path expansion relies on scalar ferromagnetic couplings; higher internal multipoles and the mobile, antisymmetric Coulomb exterior remain outside its scope.

### Conditional helium comparison and sector decomposition

A recent Hexagon preprint claims the sharp helium ionization bound \(N_c(2)=2\) [SH1]. It is a v1 preprint, not peer reviewed; its provenance statement says the proofs in this version were primarily AI-generated and that only some parts were checked and understood by a human. We use its atomic conclusion only as an explicit external hypothesis, not as a result proved here. Let
\[
H_{\rm He}^{(n)}
=\sum_{i=1}^n\left(-\frac12\Delta_i-\frac2{|x_i|}\right)
+\sum_{1\le i<j\le n}\frac1{|x_i-x_j|},
\qquad E_n(2)=\inf\sigma(H_{\rm He}^{(n)}).
\]
The required input is
\[
H_{\rm He}^{(n)}\ge E_{\rm He}I,\qquad
E_{\rm He}:=E_2(2),\qquad n\ge0.
\tag{105}
\]
For \(n=0,1,2\), this follows from \(E_0(2)=0\), \(E_1(2)=-2\), and \(E_2(2)<-2.9\). For \(n\ge3\), it follows conditionally from the claimed sharp ionization result and the cluster threshold. The additional claim that there are no eigenstates at threshold is not needed below.

Choose a smooth radial partition \(\chi_R^2+\eta_R^2=1\), with \(\chi_R=1\) on \(B_R\) and \(\operatorname{supp}\chi_R\subset B_{2R}\). For a normalized electronic wave function \(\Psi\), retaining the proton coordinates as parameters, set
\[
\Theta_A(X)=\prod_{i\in A}\chi_R(x_i)\prod_{i\notin A}\eta_R(x_i),
\qquad \Psi_A=\Theta_A\Psi,\qquad A\subset\{1,\ldots,N\}.
\]
Then \(\sum_A\|\Psi_A\|^2=1\), and \(\Psi_A\) is antisymmetric separately in the coordinates in \(A\) and \(A^c\). Apply (105) to the \(k=|A|\) coordinates in \(A\) and sum over all \(A\). The other localization factors sum to one in each kinetic term; for an electron pair \(i,j\), the sectors with \(i,j\in A\) contribute \(\chi_R(x_i)^2\chi_R(x_j)^2\). Thus there is no further localization error in this local electronic inequality:
\[
\begin{aligned}
T_{\chi,R}
+V_{\chi\chi}
-2V_{\chi0}
&\ge E_{\rm He},\\
T_{\chi,R}
:={}&\frac12\sum_{i=1}^N
\|\nabla_{x_i}(\chi_R(x_i)\Psi)\|_2^2,\\
V_{\chi\chi}
:={}&\sum_{i<j}\left\langle
\frac{\chi_R(x_i)^2\chi_R(x_j)^2}{|x_i-x_j|}
\right\rangle_\Psi,\qquad
V_{\chi0}:=\sum_i\left\langle
\frac{\chi_R(x_i)^2}{|x_i|}
\right\rangle_\Psi .
\end{aligned}
\tag{106}
\]
Since \(\chi_R=1\) on \(B_R\), the core observable (10) satisfies
\[
I_{\rm core}(R)
\le \int_{B_R}\frac{\rho_e(x)}{|x|}\,dx
\le V_{\chi0}
\le \frac12T_{\chi,R}+\frac12V_{\chi\chi}
-\frac12E_{\rm He}.
\tag{107}
\]
The final constant is independent of the total electron number (\(-E_{\rm He}/2\simeq1.4519\)). This removes the occupation factor from the local comparison, but it is not a uniform core bound: the localized kinetic and repulsion terms still need to be controlled on minimizing sequences.

There is also a comparison of the *decoupled* fragment bottoms. Let \(D_M^{(n)}\) denote the spectral bottom for \(M\) mobile protons and \(n\) electrons without the inserted source. Adding an electron cannot raise the bottom, since it can be placed arbitrarily far away; hence \(D_M^{(n)}\ge D_M^{(M+2)}=D_M\) for \(n\le M+2\). The reduction (2) gives \(D_M=A_M-a_M\ge A_M-6b_{\rm H}\). Together with (105), for \(0\le k\le M+2\),
\[
E_k(2)+D_M^{(M+2-k)}
\ge A_M+E_{\rm He}-6b_{\rm H}.
\tag{108}
\]
This estimate is uniform in \(M\) and in the number \(k\) assigned to the source fragment, but compares only *uncoupled* fragments.

For the sector split, define the configuration measures
\[
\sigma_A=2\delta_0-\sum_{i\in A}\delta_{x_i},
\qquad
\nu_A=\sum_{j=1}^M\delta_{R_j}
-\sum_{i\notin A}\delta_{x_i}.
\]
Their exact Coulomb cross interaction is
\[
\begin{aligned}
\mathcal D(\sigma_A,\nu_A)
={}&2\sum_j\frac1{|R_j|}
-2\sum_{i\notin A}\frac1{|x_i|}
-\sum_{\substack{i\in A\\j}}\frac1{|x_i-R_j|}\\
&+\sum_{\substack{i\in A\\k\notin A}}
\frac1{|x_i-x_k|}.
\end{aligned}
\tag{109}
\]
The four terms are respectively source--proton repulsion, source--exterior-electron attraction, core-electron--proton attraction, and core--exterior-electron repulsion. Let
\[
G_R=\frac12\sum_i\left\langle
|\nabla\chi_R(x_i)|^2+|\nabla\eta_R(x_i)|^2
\right\rangle_\Psi ,
\]
which is supported in the transition collar. Applying (108) in each sector and retaining the signed cross terms gives the bookkeeping inequality
\[
\mathcal E_M[\Psi]\ge
A_M+E_{\rm He}-6b_{\rm H}
+\sum_A\langle\mathcal D(\sigma_A,\nu_A)\rangle_{\Psi_A}
-G_R.
\tag{110}
\]
Thus the local comparison and the decoupled spectral comparison isolate, rather than remove, the remaining obstruction: a relative lower bound on the signed core--host interaction and a uniform payment for the collar.

For a smooth three-region partition with \(\sum_{\ell=0,c,f}\chi_\ell^2=1\), choose the transition gradients to be supported in the collar and to satisfy \(\sum_\ell|\nabla\chi_\ell|^2\le C L^{-2}\mathbf1_{\rm collar}\). The IMS localization cost is then
\[
G_{\rm IMS}\le \frac{C}{L^2}\,\mathbb E N_{\rm collar},
\]
with the particle masses bounded below as in the Hamiltonian. For an electron-only partition, \(N_{\rm collar}\) here counts electrons and there is no nuclear IMS term. This pays the localization error by collar occupation; it does not bound the signed Coulomb interaction with the exterior or prove the relative collar coercivity (79).

### Local field coercivity and the limitation of absolute-field targets

The local electronic comparison can also control a smoothed field when all \(k\) electrons are supported in \(B_{2R}\). For a normalized state, set \(T_k=\frac12\sum_i\|\nabla_{x_i}\Psi\|_2^2\) and \(U_k=\sum_{i<j}\langle|x_i-x_j|^{-1}\rangle\). Hardy's inequality followed by Young's inequality gives
\[
2\sum_{i=1}^k\left\langle |x_i|^{-1}\right\rangle
\le \frac14T_k+32k,
\qquad
U_k\ge \frac1{8R}\binom{k}{2}.
\tag{111}
\]
Because \(32k\le \frac12U_k+C_R\) on this fixed ball, these estimates and (105) imply
\[
H_{\rm He}^{(k)}-E_{\rm He}
\ge \frac14(T_k+U_k)-C'_R.
\tag{112}
\]
For the smearing density \(\sigma_h\) used in (64)--(66), put
\[
K_h=v*\sigma_h*\sigma_h,\qquad
\mu_k=2\delta_0-\sum_{i=1}^k\delta_{x_i},\qquad
X_{k,h}=\|\sigma_h*\mu_k\|_C^2.
\]
Newton's theorem gives \(0\le K_h(x)\le |x|^{-1}\) for \(x\ne0\) and \(K_h(0)<\infty\). Expanding the Coulomb norm and discarding the nonpositive source--electron terms yields
\[
\begin{aligned}
X_{k,h}
&=4K_h(0)-4\sum_iK_h(x_i)
+\sum_{i,j}K_h(x_i-x_j)\\
&\le (k+4)K_h(0)+2U_k
\le C_{R,h}(1+U_k).
\end{aligned}
\tag{113}
\]
Here the last step uses \(k\le1+8RU_k\), also valid for \(k=0,1\). Writing \(K_0=K_h(0)\), the sharper form is
\[
X_{k,h}\le 5K_0+(8RK_0+2)U_k.
\]
Combining with (112) gives the explicit coercivity
\[
H_{\rm He}^{(k)}-E_{\rm He}
\ge c_{\rm core}(R,h)X_{k,h}-C_{\rm core}(R,h),
\qquad
c_{\rm core}(R,h)=\frac{1}{4(8RK_0+2)},
\quad
C_{\rm core}=C'_R+5K_0c_{\rm core}.
\tag{114}
\]
The constant is uniform in \(k\) at fixed radii, conditional on (105); it does not include mobile protons, cross interactions, or the collar in (110).
This is a local electronic field-coercivity estimate conditional on (105); it does not include the mobile protons in the localized sector, nor does it pay the cross term or the collar in (110).

The positive-type estimate (66) gives a separate, exact way to absorb the exterior field, but it charges the *absolute microscopic field* of the defect. Write \(X_A=\|\sigma_h*\mu_A\|_C^2\) and \(X_C=\|\sigma_h*\mu_C\|_C^2\) for the configuration-dependent fields in (66), and write \(\mathbb E_{\psi_A}\) for expectation in the sector state. If \(\tau_A\) consists only of the source and at most two localized electrons, then \(\|\tau_A\|_{\rm TV}\le4\) and \(X_A\le K_*:=16K_h(0)\). If the remaining collar term obeys \(W_{\rm collar}\ge-C_h(1+N_{\rm collar})\), then for every \(c>0\), (66), \(H_{\rm ext}-E_{\rm ext}\ge0\), and Young's inequality imply
\[
\mathcal R_A+c\,\mathbb E_{\psi_A}X_C
\ge-\frac{K_*}{2c}-C_h(1+\mathbb E_{\psi_A}N_{\rm collar}).
\tag{115}
\]
For general sectors, the same argument leaves a defect-field cost:
\[
\mathcal R_A+c\,\mathbb E_{\psi_A}X_C
\ge-\frac{1}{4c}\mathbb E_{\psi_A}X_A
-C_h(1+\mathbb E_{\psi_A}N_{\rm collar}).
\tag{116}
\]
The coefficient in (116) follows by choosing \(\eta=1/(4c)\) in (66). The bounded-variation case therefore closes the field absorption only for the restricted defect; in the full localization sectors, \(\|\tau_A\|_{\rm TV}\) grows with the number of particles assigned to \(A\).

The lower bound on \(W_{\rm collar}\) used to derive (115)--(116) is itself a collar-coercivity hypothesis of the type sought in (79). Consequently, these conditional estimates cannot be combined with (114) to prove (79) or the global insertion bound unless the collar hypothesis is established independently. The local field absorption is valid under that hypothesis, but it does not close the collar problem.

An absolute estimate of the form
\[
\langle H_{\rm core}-E_{\rm ref}\rangle_\Psi
\ge \eta\,\mathbb E_\Psi X_A
-C(1+\mathbb E_\Psi N_{\rm collar})
\tag{117}
\]
cannot be inferred just from the energy above a reference ground state. In a reference model of independent hydrogen atoms, one atom in a radial \(1s\) state has charge measure \(\mu_j=\delta_{c_j}-\delta_{x_j}\) and
\[
a_h:=\mathbb E\|\sigma_h*\mu_j\|_C^2
=2K_h(0)-2\int K_h(x-c_j)|\phi_{1s}(x-c_j)|^2\,dx>0.
\]
For well-separated centers, the cross terms of the radial mean charges can be made small, while the reference energy above the product ground state is zero. Thus the absolute field has a nonzero contribution per atom. This rules out a bound uniform simultaneously in atom number and an expanding core region; with a fixed core radius, the example alone is not a counterexample, since separated centers cannot be packed arbitrarily many into that region.

A more appropriate *candidate*, still open, is to control the excess mean field relative to a reference state:
\[
X_A^{\rm ex}
=\left\|\sigma_h*
\bigl(\mathbb E_\Psi\mu_A-\mathbb E_{\Omega_{\rm ref}}\mu_A\bigr)
\right\|_C^2,\qquad
\langle H_{\rm core}-E_{\rm ref}\rangle_\Psi
\ge\eta X_A^{\rm ex}-C(1+\langle N_{\rm collar}\rangle_\Psi).
\tag{118}
\]
This formulation avoids charging the reference state's equilibrium field, but it does not by itself pay the microscopic field \(X_A\) in (116): a separate estimate relating field fluctuations to the excess energy would still be needed. No global insertion bound follows from (114)--(118).

### Exact response of independent mobile hydrogen fragments

There is a uniform response estimate for an idealized exterior of internally confined hydrogen atoms. Let \(\tau\) be a real charge distribution supported in \(B_L\), define \(V_\tau(y)=\int|y-z|^{-1}\,d\tau(z)\), \(Z_\tau=\|\tau\|_{\rm TV}\), and \(M_1(\tau)=\int|z|\,d|\tau|(z)\). For a proton of mass \(m\ge m_p\), use center and relative coordinates
\[
C=\frac{mR+x}{m+1},\qquad r=x-R,\qquad
\mu=\frac{m}{m+1},\qquad
\mu_p:=\frac{m_p}{m_p+1},\qquad
h_{\mu,a}=-\frac{\Delta_r}{2\mu}-\frac1{|r|}
\tag{119}
\]
with Dirichlet boundary condition on \(B_a\). Its simple radial ground state \(\phi_{\mu,a}\) has energy \(\epsilon_{\mu,a}\). Compactness of \(\mu\in[\mu_p,1]\) and simplicity of the Dirichlet ground state give a uniform internal gap
\[
\Delta_*:=\min_{\mu\in[\mu_p,1]}
\bigl(\epsilon_{\mu,a}^{(1)}-\epsilon_{\mu,a}\bigr)>0.
\]
The exact Coulomb interaction with \(\tau\) is
\[
W_\tau(C,r)=
V_\tau\!\left(C-\frac r{m+1}\right)
-V_\tau\!\left(C+\frac{mr}{m+1}\right).
\tag{120}
\]
If \(|C|\ge R_*>2(L+a)\), then \(V_\tau\) is harmonic on \(B(C,a)\). The mean-value property on each sphere and radiality of \(\phi_{\mu,a}\) give the exact cancellation
\[
\langle\phi_{\mu,a},W_\tau(C,\cdot)\phi_{\mu,a}\rangle=0.
\tag{121}
\]
For \(K_\tau(C):=\|W_\tau(C,\cdot)\|_\infty\), the mean-value theorem gives
\[
K_\tau(C)\le2a\sup_{|y-C|\le a}|\nabla V_\tau(y)|
\le
\begin{cases}
C aM_1(\tau)|C|^{-3},&\tau(\mathbb R^3)=0,\\
C aZ_\tau|C|^{-2},&\text{without neutrality}.
\end{cases}
\tag{122}
\]
The first line follows by subtracting \(\nabla v(y)\) inside the charge integral and using \(\|D^2v(y)\|\le C|y|^{-3}\); the second follows directly from \(|\nabla v(y)|\le C|y|^{-2}\).

Let \(P_\mu=|\phi_{\mu,a}\rangle\langle\phi_{\mu,a}|\), \(Q_\mu=1-P_\mu\). For \(K_\tau(C)\le\Delta_*/2\), write a normalized state as \(\psi=b\phi_{\mu,a}+\zeta\), \(\zeta\perp\phi_{\mu,a}\), and \(t=\|\zeta\|\). The gap contributes at least \(\Delta_*t^2\); (121) and \(\|W_\tau\|\le K_\tau(C)\) bound the perturbation in magnitude by \(2K_\tau(C)t+K_\tau(C)t^2\). Completing the square gives the operator inequality
\[
h_{\mu,a}-\epsilon_{\mu,a}+W_\tau(C,\cdot)
\ge\frac{\Delta_*}{4}Q_\mu
-\frac{4K_\tau(C)^2}{\Delta_*}.
\tag{123}
\]
Now consider \(n\) such atoms with mobile centers restricted to \(|C_j|\ge R_*\) and \(|C_i-C_j|\ge d\), but with *all interatomic interactions omitted*. Choose \(R_*>2(L+a)\) large enough that \(\sup_{|C|\ge R_*}K_\tau(C)\le\Delta_*/2\), as is possible by (122) for neutral \(\tau\). Summing (123) and dropping the positive center-of-mass kinetic energies proves, for arbitrary joint states (including entangled states),
\[
H_{\rm ind}+\sum_jW_\tau(C_j,r_j)-E_{\rm ind}
\ge\frac{\Delta_*}{4}\sum_jQ_j
-\frac{Ca^2M_1(\tau)^2}{\Delta_*}
\sum_j|C_j|^{-6},
\tag{124}
\]
where \(E_{\rm ind}=\sum_j\epsilon_{\mu_j,a}\), and the neutral case is assumed. Disjoint-ball counting in dyadic shells gives the packing estimate
\[
\sup_{\substack{|C_j|\ge R_*\\|C_i-C_j|\ge d}}
\sum_j|C_j|^{-6}
\le C\left(R_*^{-6}+d^{-3}R_*^{-3}\right).
\]
In the common regime \(R_*\ge d\), the first term is absorbed by the second and this is \(O(d^{-3}R_*^{-3})\). Consequently, in general,
\[
E_{\rm ind}(\tau)-E_{\rm ind}(0)
\ge-\frac{Ca^2M_1(\tau)^2}{\Delta_*}
\left(R_*^{-6}+d^{-3}R_*^{-3}\right),
\tag{125}
\]
uniformly in \(n\) and in all masses \(m_j\ge m_p\). This is an exact-Coulomb response bound for independent atoms with internal Dirichlet confinement; it uses neither fixed centers nor product states. It does not include interatomic Coulomb interactions, remove the internal confinement, or cover charged sectors and the localization collar. The interacting-block analogue is the open estimate (7); the extensive norm bound on interatomic interactions and the refuted termwise absolute cumulant estimate (45) prevent a direct perturbative conclusion.

### Electron deletion: exact reduction and obstruction

There is a second exact way to compare the charge-two system with the neutral \(M\)-proton, \(M\)-electron host. Put \(N=M+2\), and let \(\Gamma_M^{\rm red}[\Psi]\) be the normalized average of the \(M\)-electron reduced density matrices obtained by tracing out each possible pair of electron coordinates from a normalized \((M+2)\)-electron state \(\Psi\). Relabel the retained coordinates in increasing order. This map preserves the retained-electron antisymmetry and the full proton marginal, including the expectation of the proton kinetic energy.
\[
\Gamma_M^{\rm red}[\Psi]
=\binom{N}{2}^{-1}
\sum_{|I|=2}\operatorname{Tr}_{x_I}|\Psi\rangle\langle\Psi|.
\]

Write
\[
T_e=-\frac12\sum_{i=1}^{N}\Delta_{x_i},\quad
V_{ee}=\sum_{i<j}|x_i-x_j|^{-1},\quad
V_{pe}=\sum_{a=1}^{M}\sum_{i=1}^{N}|R_a-x_i|^{-1},
\]
\[
V_{0e}=\sum_{i=1}^{N}|x_i|^{-1},\qquad
V_{0p}=\sum_{a=1}^{M}|R_a|^{-1}.
\]
The probabilities that a specified electron, or a specified pair, survives the random deletion are \(M/N\) and \(M(M-1)/(N(N-1))\), respectively. Since the proton-only terms are unchanged, the exact identity is
\[
\begin{aligned}
\langle H_{M+2}(+2)\rangle_\Psi
-\operatorname{Tr}\!\left(H_M(0)\Gamma_M^{\rm red}[\Psi]\right)
={}&\frac{2}{N}\langle T_e\rangle_\Psi
+\frac{4M+2}{N(N-1)}\langle V_{ee}\rangle_\Psi\\
&-\frac{2}{N}\langle V_{pe}\rangle_\Psi
+2\langle V_{0p}-V_{0e}\rangle_\Psi .
\end{aligned}
\tag{126}
\]
This identity is useful bookkeeping, but the canonical random deletion does not yield a uniform comparison for arbitrary states. To see the obstruction, place one electron in a source-centered orbital
\[
\phi_\kappa(x)=(\kappa^3/\pi)^{1/2}e^{-\kappa|x|},
\qquad
\langle T\rangle_{\phi_\kappa}=\kappa^2/2,\quad
\langle |x|^{-1}\rangle_{\phi_\kappa}=\kappa,
\]
and send the other \(N-1\) electrons and the \(M\) protons far apart, with vanishing kinetic and interaction contributions. A compact cutoff of the localized orbital and disjoint spectator supports allow antisymmetrization, with the cutoff error made arbitrarily small. For each fixed \(M\), the spectator errors can be made arbitrarily small, and
\[
\langle H_{M+2}(+2)\rangle_\Psi
-\operatorname{Tr}\!\left(H_M(0)\Gamma_M^{\rm red}[\Psi]\right)
=\frac{\kappa^2}{N}-2\kappa+o(1).
\tag{127}
\]
Taking \(\kappa=N\) makes this difference \(-N+o(1)\). Hence no \(M\)-independent constant \(C\) can make
\(\langle H_{M+2}(+2)\rangle_\Psi\ge
\operatorname{Tr}(H_M(0)\Gamma_M^{\rm red}[\Psi])+E_{\rm He}-C\)
hold for every normalized state. This high-kinetic-energy example does not refute the bound on spectral bottoms or a comparison restricted to minimizing sequences.

An adaptive pair partition gives a more useful exact reduction. Let \(\chi_I(X)\), \(|I|=2\), be state-independent, real, smooth functions of only the electron coordinates, covariant under electron permutations, and satisfy the square-partition identity
\[
\sum_{|I|=2}\chi_I(X)^2=1
\]
For this partition, set
\[
\Gamma_M^\chi[\Psi]
=\sum_{|I|=2}\operatorname{Tr}_{x_I}
|\chi_I\Psi\rangle\langle\chi_I\Psi|.
\tag{128}
\]
This is a normalized state with antisymmetric retained electrons. For every proton observable \(B(\mathbf R)\), including the proton kinetic form,
\(\operatorname{Tr}(B\Gamma_M^\chi)=\langle\Psi,B\Psi\rangle\);
this follows because \(B\) commutes with every \(\chi_I\) and the squared partition sums to one.

For \(I=\{i,j\}\), let
\[
H_{\rm He}(I)=-\frac12\Delta_{x_i}-\frac12\Delta_{x_j}
+|x_i-x_j|^{-1}-2|x_i|^{-1}-2|x_j|^{-1},
\]
\[
\sigma_I=2\delta_0-\delta_{x_i}-\delta_{x_j},\qquad
\nu_I=\sum_{a=1}^{M}\delta_{R_a}-\sum_{k\notin I}\delta_{x_k},
\qquad
W_I=\iint\frac{d\sigma_I(x)\,d\nu_I(y)}{|x-y|}.
\]
The Hamiltonian splits exactly into the neutral host on the retained electrons and protons, \(H_{\rm He}(I)\), and \(W_I\). The IMS identity for the electron-only partition is therefore
\[
\begin{aligned}
\langle H_{M+2}(+2)\rangle_\Psi
={}&\operatorname{Tr}\!\left(H_M(0)\Gamma_M^\chi[\Psi]\right)
+\sum_{|I|=2}\langle\chi_I\Psi,H_{\rm He}(I)\chi_I\Psi\rangle\\
&+\sum_{|I|=2}\langle\chi_I\Psi,W_I\chi_I\Psi\rangle
-\mathcal I_\chi,\\
\mathcal I_\chi
:={}&\frac12\sum_{|I|=2}\sum_{k=1}^{N}
\int|\Psi|^2|\nabla_{x_k}\chi_I|^2 .
\end{aligned}
\tag{129}
\]
There is no proton localization term because the partition is independent of \(\mathbf R\). Using \(H_{\rm He}(I)\ge E_{\rm He}\) gives the exact lower reduction
\[
\langle H_{M+2}(+2)\rangle_\Psi
-\operatorname{Tr}\!\left(H_M(0)\Gamma_M^\chi[\Psi]\right)-E_{\rm He}
\ge
\sum_{|I|=2}\langle\chi_I\Psi,W_I\chi_I\Psi\rangle-\mathcal I_\chi .
\tag{130}
\]

The proposed all-state bound on the right-hand side of (130) is
\[
\sum_{|I|=2}\langle\chi_I\Psi,W_I\chi_I\Psi\rangle-\mathcal I_\chi
\ge-C,\qquad C\ \text{independent of }M,\Psi,
\tag{131}
\]
for every normalized finite-energy state. It is false for the source-nearest pair partition. Already for \(M=1\), choose a fixed open set of electronic configurations, away from the origin and mutual electron collisions, where one electron is selected with weight \(\chi_{I_0}^2\ge c_0>0\). Correlate the proton with that electron so that \(R-x_i\) is concentrated at scale \(\varepsilon\), while the electronic configuration remains in that fixed region. In \(W_{I_0}\) the proton-electron attraction contributes \(-|R-x_i|^{-1}\); the other terms stay bounded. Since \(\chi_I\) depends only on electron coordinates, \(\mathcal I_\chi=O(1)\) as \(\varepsilon\to0\), whereas
\[
\sum_{|I|=2}\langle\chi_I\Psi,W_I\chi_I\Psi\rangle-\mathcal I_\chi
\le -c\,\varepsilon^{-1}+O(1)\longrightarrow-\infty .
\tag{132}
\]
The construction can be antisymmetrized using disjoint electronic supports. It disproves (131) for this partition; it is not a counterexample to a low-energy or minimizing-sequence estimate, since the omitted relative kinetic energy diverges.

The next possible estimate must retain kinetic energy jointly with the cross interaction, schematically
\[
\sum_{|I|=2}\left(
\langle\chi_I\Psi,W_I\chi_I\Psi\rangle
+\eta\,T_{{\rm rel},I}[\chi_I\Psi]\right)
-\mathcal I_\chi\ge-C_\eta,\qquad \eta>0,
\tag{133}
\]
with a precise, non-overcounting definition of \(T_{{\rm rel},I}\). This is only a target: Hardy/Kato control of an individual pair does not by itself give uniformity after summing over the \(M\) mobile protons, and it remains to show that the added kinetic cost can be absorbed in the host comparison. Thus the exact deletion identities are established, the random-trace comparison fails for arbitrary states, and the adaptive route remains blocked at the cross-interaction estimate.

#### Finite electron excess: an exact deletion bound

The host energy cannot decrease by more than a constant per fixed excess electron, uniformly in the number and positions of the mobile protons. Let \(P\ge0\) be the number of protons, \(n\ge1\) the electron number, and denote the host Hamiltonian and spectral bottom by
\[
H_{\rm H}^{(P,n)}
=T_p+T_e+V_{pp}+V_{ee}-V_{pe},
\qquad E_{\rm H}(P,n)=\inf\sigma H_{\rm H}^{(P,n)}.
\]
Here \(V_{pe}=\sum_{a=1}^P\sum_{i=1}^n|R_a-x_i|^{-1}\), while \(T_p\) and \(V_{pp}\) contain only proton coordinates. For a normalized electronically antisymmetric state \(\Psi_n\), let
\[
\Gamma_{n-1}=\frac1n\sum_{i=1}^n
\operatorname{Tr}_{x_i}|\Psi_n\rangle\langle\Psi_n|
\]
be the normalized, permutation-averaged one-electron reduced state. Counting which terms survive the trace gives the exact identity
\[
\operatorname{Tr}\!\left(H_{\rm H}^{(P,n-1)}\Gamma_{n-1}\right)
=
\langle H_{\rm H}^{(P,n)}\rangle_{\Psi_n}
-\frac1n\left\langle T_e+2V_{ee}-V_{pe}\right\rangle_{\Psi_n}.
\tag{337}
\]
Indeed, a specified electron kinetic term and proton--electron pair survive with probability \((n-1)/n\), an electron--electron pair with probability \((n-2)/n\), and every proton-only term survives unchanged.

The fixed-nuclei electronic stability bound, valid uniformly in the proton positions and hence after integration over their coordinates, states
\[
T_e+V_{ee}-V_{pe}\ge-C_{\rm st}P.
\]
Since \(V_{ee}\ge0\), it also gives \(T_e+2V_{ee}-V_{pe}\ge-C_{\rm st}P\). Thus (337) implies
\[
E_{\rm H}(P,n-1)
\le \langle H_{\rm H}^{(P,n)}\rangle_{\Psi_n}
+\frac{C_{\rm st}P}{n}.
\]
Taking a minimizing sequence for \(E_{\rm H}(P,n)\) proves
\[
E_{\rm H}(P,n)
\ge E_{\rm H}(P,n-1)-\frac{C_{\rm st}P}{n}.
\tag{338}
\]
For any fixed integer \(k\ge0\), iterate (338) from \(n=P+k\) down to \(P\):
\[
\boxed{
E_{\rm H}(P,P+k)\ge E_{\rm H}(P,P)-C_{\rm st}k.
}
\tag{339}
\]
The sum of losses is \(C_{\rm st}\sum_{j=1}^k P/(P+j)\le C_{\rm st}k\), so the constant is independent of \(P\). If \(k<0\), adding \(-k\) diffuse electrons shows \(E_{\rm H}(P,P+k)\ge E_{\rm H}(P,P)\). Equivalently, for any fixed signed imbalance \(k\), the lower comparison with the neutral host costs at most \(C_{\rm st}k_+\).

This estimate is useful for a localized channel only when the exterior has a uniformly bounded electron excess relative to its own proton count; it does not control channels with an imbalance growing with the central occupation, nor does it bound the core--host interaction, the collar, or the IMS error. It therefore supplies one ingredient for organizing charge-transfer sectors, not the neutral insertion comparison (335) or (186).

The proposed all-state proof of (PC') in the pasted note does not transfer as written to the present model. Its nearest-neighbor kinetic step assumes fermionic antisymmetry for each charged species. Here proton coordinates are labeled and no proton exchange symmetry is imposed, so electronic antisymmetry alone does not justify that two-species kinetic estimate. The established short-range stability theorem cited above remains valid under the manuscript's actual statistics, but it does not assert this separate (PC') bound.

#### Canonical mobile envelope and a distinguished-source TF comparison

The deletion argument also applies when the distinguished charge-two nucleus is mobile. Let \(N=M+2\), let \(H_n^{\rm mob}\) contain that nucleus, the \(M\) mobile protons, and \(n\) electronically antisymmetric electrons, and write \(E_n^{\rm mob}=\inf\sigma H_n^{\rm mob}\). All nuclear kinetic and nuclear--nuclear terms are included in \(H_n^{\rm mob}\). For a normalized state \(\Psi_n\), partial trace over one electron and average over the \(n\) choices. The same term-counting as in (337) gives
\[
\operatorname{Tr}\!\left(H_{n-1}^{\rm mob}\Gamma_{n-1}\right)
=\langle H_n^{\rm mob}\rangle_{\Psi_n}
-\frac1n\left\langle T_e+2V_{ee}-V_{Ne}\right\rangle_{\Psi_n},
\tag{340}
\]
where \(V_{Ne}\) is the attraction of the electrons to all positive nuclei, including the charge-two source. Fixed-nuclei electronic stability, applied pointwise in all nuclear coordinates, gives
\[
T_e+V_{ee}-V_{Ne}\ge-C_{\rm st}N.
\]
Since \(V_{ee}\ge0\), the same lower bound holds for \(T_e+2V_{ee}-V_{Ne}\). Thus, for \(n\ge N\),
\[
E_n^{\rm mob}\ge E_{n-1}^{\rm mob}-C_{\rm st}\frac{N}{n}.
\]
Iteration gives \(E_n^{\rm mob}\ge E_N^{\rm mob}-C_{\rm st}(n-N)\); for \(n\le N\), the diffuse-electron variational argument gives \(E_n^{\rm mob}\ge E_N^{\rm mob}\). Consequently, for every \(\Lambda\ge C_{\rm st}\),
\[
\boxed{
E_N^{\rm mob}
=\inf_{n\ge0}\left\{E_n^{\rm mob}+\Lambda(n-N)_+\right\}.
}
\tag{341}
\]
This envelope is uniform in \(M\) and does not freeze the protons, impose proton exchange symmetry, or invoke Born--Oppenheimer separation. In a local packet comparison, if the random inserted electron number is \(J\), the extra sector penalty is at most \(\Lambda\mathbb E J\), because \((n_c+J-N)_+\le J\) whenever the conditioned core count satisfies \(n_c\le N\). This only accounts for the number-sector penalty; it does not prove that the local packet comparison, its field terms, or its localization costs hold for the mobile Coulomb state.

There is a separate Thomas--Fermi estimate that can supply a uniform offset for the field of a distinguished positive source. Write \(K(x)=|x|^{-1}\), let \(\nu=\nu_0+\nu_H\) be finite positive measures with \(\nu_0(\mathbb R^3)=q>0\), and define the unconstrained TF functional
\[
\mathcal F_{\Lambda,\nu}(\rho)
=\mathcal T\int\rho^{5/3}+D(\rho)
-\int(K*\nu)\rho+\Lambda\int\rho,\qquad \Lambda\ge0.
\]
For its minimizer \(\rho_{\Lambda,\nu}\), put
\[
u_{\Lambda,\nu}=K*\nu-K*\rho_{\Lambda,\nu}-\Lambda,\qquad
\rho_{\Lambda,\nu}=k(u_{\Lambda,\nu})_+^{3/2},\qquad
-\Delta u_{\Lambda,\nu}+4\pi k(u_{\Lambda,\nu})_+^{3/2}=4\pi\nu,
\]
with \(u_{\Lambda,\nu}\to-\Lambda\) at infinity and \(k=((5/3)\mathcal T)^{-3/2}\). The comparison principle for this monotone equation implies
\[
u_{\Lambda,\nu_0+\nu_H}\ge u_{\Lambda,\nu_0},
\qquad
u_{\Lambda,\nu_0}\le u_{0,\nu_0}.
\]
Since \(u\mapsto u_+^{3/2}\) is increasing, \(\rho_{\Lambda,\nu_0+\nu_H}\ge\rho_{\Lambda,\nu_0}\) and \(\rho_{\Lambda,\nu_0}\le\rho_{0,\nu_0}\). Therefore
\[
\boxed{
K*\nu_H-K*\rho_{\Lambda,\nu_0+\nu_H}
\ge -K*\rho_{0,\nu_0}
\ge-C_{\rm TF}q^{4/3}.
}
\tag{342}
\]
The last bound uses the standard TF mass estimate \(\int\rho_{0,\nu_0}\le2q\) [LS1]. For completeness, \(0\le\rho_{0,\nu_0}\le k(K*\nu_0)^{3/2}\), and Minkowski's inequality gives
\[
\|K*\nu_0\|_{L^{5/2}(B(x,r))}\le Cqr^{1/5},
\qquad
\|\rho_{0,\nu_0}\|_{L^{5/3}(B(x,r))}\le Cq^{3/2}r^{3/10}.
\]
Splitting the Coulomb potential of \(\rho_{0,\nu_0}\) into \(B(x,r)\) and its complement, Hölder's inequality and the mass bound yield
\[
K*\rho_{0,\nu_0}(x)
\le Cq^{3/2}r^{1/2}+\frac{2q}{r}.
\]
Taking \(r=q^{-1/3}\) proves the final inequality in (342). Approximation extends the estimate from regularized charge measures to finite positive measures. In particular, \(q=2\) gives a constant \(C_0\) independent of the number and arrangement of host protons, and also independent of \(\Lambda\).

The same estimate gives a positive local slope for the TF reaction when the conditional source charge remains localized. Suppose \(\nu_0\) has mass \(2\) and is supported in \(B(y,\ell)\), and let \(\mathcal K_z(y)\ge0\) be supported in \(B(y,2t)\), with \(\ell\le t/2\) and \(\int\mathcal K_z(y)\,dz\ge c_{\mathcal K}>0\). Then \(K*\nu_0(z)\ge 2/(3t)\) on that support. For an offset \(s\ge-C_0\), define
\[
f_y^\Lambda(s)=4\pi k\int\mathcal K_z(y)
\big(K*\nu_0(z)+s-\Lambda\big)_+^{3/2}\,dz.
\]
If \(t\le[3(C_0+\Lambda)]^{-1}\), differentiation gives
\[
\boxed{
(f_y^\Lambda)'(s)
=6\pi k\int\mathcal K_z(y)
\big(K*\nu_0(z)+s-\Lambda\big)_+^{1/2}\,dz
\ge c\,t^{-1/2},\qquad s\ge-C_0,
}
\tag{343}
\]
where \(c>0\) depends on \(k\) and \(c_{\mathcal K}\), not on the host. This rules out flattening of this *TF reaction* at the relevant offset; it is not a response estimate for the quantum host.

To turn these static comparisons into (186), one still needs a mobile conditional energy comparison strong enough to show, for the near-minimizers in question,
\[
\boxed{
\mathbb E_{\Psi_\varepsilon}\!\left[
K*\nu_H(X)-K*\rho_{\rm obs}(X)
\right]\ge-C_0-C_{\rm loc},
}
\tag{344}
\]
with \(C_{\rm loc}\) uniform in \(M\). Here \(\rho_{\rm obs}\) denotes the electronic density after the proposed local conditioning; its relation to the TF minimizer is precisely part of the missing estimate. In particular, the source-field bound (342) concerns a TF minimizer, not this conditional quantum density. The proposed observation of only the protons in a local patch also requires a uniform local-occupation estimate and payment of the electronic/proton localization and IMS costs. Neither that occupation estimate nor (344) is proved here, so the positive TF slope (343) does not by itself establish the quantum screening estimate (186).

#### Local field coercivity and the remaining exterior-response estimate

The smoothed field of a fixed source can be paid uniformly for every localized electron number. Let \(v(x)=|x|^{-1}\), let \(\sigma_h\ge0\) be a smooth radial compactly supported profile of mass one, and set
\[
K_h=v*\sigma_h*\sigma_h,\qquad
\omega_h=v-K_h,\qquad K_0=K_h(0).
\]
Newton's theorem gives \(0\le K_h\le v\); hence \(\omega_h\ge0\), is compactly supported, and belongs to \(L^{5/2}(\mathbb R^3)\). For \(k\) antisymmetric electrons in the Dirichlet form domain of \(B_{2R}\), define
\[
H_Z^{(k)}=T_k+\sum_{i<j}v(x_i-x_j)-Z\sum_i v(x_i),\qquad
\mu_{Z,k}=Z\delta_0-\sum_{i=1}^k\delta_{x_i},\qquad
X_{Z,k}=\|\sigma_h*\mu_{Z,k}\|_C^2,
\]
where \(T_k=\frac12\sum_i(-\Delta_i)\) and \(\|\cdot\|_C^2\) is the Coulomb quadratic form. Expanding this field energy gives the exact identity
\[
\boxed{
H_Z^{(k)}-\frac12X_{Z,k}
=T_k+\sum_{i<j}\omega_h(x_i-x_j)
-Z\sum_i\omega_h(x_i)-\frac{Z^2+k}{2}K_0.
}
\tag{345}
\]
The regularized electron--electron term has a favorable sign. By fermionic Lieb--Thirring and Hölder,
\[
Z\left\langle\sum_i\omega_h(x_i)\right\rangle
\le C Z\|\omega_h\|_{5/2}T_k^{3/5}
\le \frac14T_k+C_{Z,h}.
\]
The fixed-volume Lieb--Thirring bound also gives \(T_k\ge c_R k^{5/3}\), so \(\frac12T_k-\frac12K_0k\ge-C_{R,h}\). Substitution into (345), retaining the nonnegative pair correction, proves
\[
\boxed{
H_Z^{(k)}
\ge\frac12X_{Z,k}+\frac14T_k-C_{Z,R,h}.
}
\tag{346}
\]
The estimate holds as a quadratic-form inequality, with the constant multiplied by the squared norm for unnormalized states. It is valid for each fixed \(Z,R,h\) and every \(k\); it assumes neither \(k=Z\) nor a sharp ionization theorem such as (SH1).

It also survives electronic localization. Choose \(\chi_R^2+\eta_R^2=1\), with \(\chi_R=1\) on \(B_R\) and \(\operatorname{supp}\chi_R\subset B_{2R}\). For a normalized electronically antisymmetric \(\Psi\), set
\[
\Psi_A=\prod_{i\in A}\chi_R(x_i)\prod_{i\notin A}\eta_R(x_i)\Psi.
\]
Each sector is antisymmetric in its \(A\)-electron core variables. Let \(H_{Z,A}\) be the source-plus-core-electron form, \(X_{Z,A}\) its corresponding regularized charge field, and \(T_{\chi,R}=\sum_A T_A[\Psi_A]\) the sum of the core kinetic forms. Since \(\sum_A\|\Psi_A\|^2=1\), summing (346), including its norm-scaled constant, yields
\[
\boxed{
\sum_A\langle H_{Z,A}\rangle_{\Psi_A}
\ge\frac12\sum_A\langle X_{Z,A}\rangle_{\Psi_A}
+\frac14T_{\chi,R}-C_{Z,R,h}.
}
\tag{347}
\]
This controls the localized source subsystem only; it does not include its signed interaction with the remaining electrons and mobile protons, the collar, or the full IMS payment. In applying it to the charge-three precursor, the extension of the short-range stability estimate (69) to \(Z=3\) must also be checked; that collar estimate is not asserted here.

The electron-deletion estimate (339) gives a uniform comparison for all these core-occupation sectors. In the charge-three precursor with \(M\) host protons and \(N=M+2\) electrons, a sector with \(k\) core electrons leaves \(M+2-k\) host electrons. For \(k=0,1\), (339) costs at most \(2C_{\rm st}\); for \(k\ge2\), the exterior has an electron deficit and monotonicity gives a lower bound by the neutral-host energy. Thus, for \(0\le k\le M+2\),
\[
\boxed{
E_{\rm H}(M,M+2-k)\ge E_{\rm H}(M,M)-2C_{\rm st}.
}
\tag{348}
\]
This removes a growing charge-transfer penalty, but it does not pay the core--host interaction.

The local electron moment in the proton-packet comparison can likewise be reduced to local kinetic energy, without a separate occupation bound. If \(0\le w_a(r)\le r^{-1}\mathbf1_{\{r<a\}}\), \(\|w_a\|_{5/2}\le Ca^{1/5}\). Let \(\gamma\) be the electronic one-particle density matrix, choose \(\chi_a=1\) on \(B_a\) supported in \(B_{2a}\), and put \(\gamma_a=\chi_a\gamma\chi_a\), \(T_a=\frac12\operatorname{Tr}(-\Delta\gamma_a)\). Lieb--Thirring, Hölder, and Young give
\[
\boxed{
\mathcal Q_{M,a}
=\left\langle\sum_iw_a(|x_i-X|)\right\rangle
\le Ca^{1/5}T_a^{3/5}
\le\delta T_a+C\delta^{-3/2}a^{1/2},\qquad \delta>0.
}
\tag{349}
\]
Thus a uniform bound on \(T_a\) at one fixed radius would give the missing uniform moment in (328). Such a near-minimizer kinetic bound still requires a relative core--host comparison; (346) alone is only a local subsystem estimate.

Finally, the cavity payment (334) exposes a distinct exterior spectral input. In a charge-free ball, expand the host potential as \(\Phi_H(r,\omega)=A_{00}+\sum_{\ell\ge1,m}A_{\ell m}r^\ell Y_{\ell m}(\omega)\), and let
\[
w_\ell=\frac{\ell}{8\pi}\big((2R)^{2\ell+1}-R^{2\ell+1}\big).
\]
The existing field identity (332) gives \(F_H(2R)-F_H(R)=\sum_{\ell,m}w_\ell|A_{\ell m}|^2\). If \(A_{\ell m}^{(0)}\) are the mean coefficients in a chosen host reference state, the following two uniform bounds would suffice for the relevant conditioned states:
\[
\boxed{
\sum_{\ell,m}w_\ell|A_{\ell m}^{(0)}|^2\le C_0,\qquad
\sum_{\ell,m}w_\ell
\left\langle|A_{\ell m}-A_{\ell m}^{(0)}|^2\right\rangle_\Phi
\le C_1\langle H_{\rm H}^{(M)}-E_{\rm H}(M)\rangle_\Phi.
}
\tag{350}
\]
Indeed, \(|A|^2\le2|A^{(0)}|^2+2|A-A^{(0)}|^2\), so summing with \(w_\ell\) and rearranging proves
\[
\boxed{
\langle H_{\rm H}^{(M)}-E_{\rm H}(M)\rangle_\Phi
\ge\frac{1}{2C_1}
\left\langle F_H(2R)-F_H(R)\right\rangle_\Phi-\frac{C_0}{C_1}.
}
\tag{351}
\]
With \(C_1=7/(2\eta)\), (351) pays exactly the field increment \(\eta/7\) required by (334), up to a uniform constant. Neither the reference-field bound nor the energy control of multipole fluctuations in (350) is proved for the interacting mobile host. In particular, the absolute field of the host cannot simply be added to the comparison: its fragment self-energy may be extensive. The local coercivity (346), the cavity identity (334), and the algebraic implication (350)--(351) therefore sharpen the route, but do not establish its spectral input, the full collar/IMS comparison, or (186).

There is an equivalent operator formulation of the missing response bound. For a fixed particle sector and a nonnegative field observable \(F\), the assertion
\[
\langle H-E_H\rangle_\Phi\ge t\langle F\rangle_\Phi-C
\quad\hbox{for every normalized }\Phi
\]
is exactly the variational lower bound
\[
\boxed{
\inf\sigma(H-tF)\ge E_H-C.
}
\tag{352}
\]
Thus the cavity route requires a *relative* stability estimate for the exterior, with the same particle numbers and boundary conditions on both sides:
\[
\boxed{
\inf\sigma(H_{\rm ext}-tF_{\rm ext})
\ge \inf\sigma(H_{\rm ext})-C,
\qquad C\ \text{independent of }M.
}
\tag{353}
\]
This is stronger than ordinary stability. Writing the Coulomb Hamiltonian as kinetic energy plus one half the regularized charge-field norm, minus its diagonal self-energy and plus short-range corrections shows why positivity alone is insufficient: the diagonal and stability errors are extensive, whereas (353) must retain the exterior ground-state energy and lose only \(O(1)\).

The proposed direct field-kernel route also needs a correction before it can be used. For the annulus \(\mathcal A=B_{2R}\setminus B_R\), the exact identity
\[
F_{\rm far}
=\frac12\iint G_R(y,z)\,d\mu_{\rm ext}(y)d\mu_{\rm ext}(z),\qquad
G_R(y,z)=\frac1{4\pi}\int_{\mathcal A}
\nabla_x|x-y|^{-1}\cdot\nabla_x|x-z|^{-1}\,dx
\tag{354}
\]
is valid. But the pasted pointwise estimate \(|G_R(y,z)|\le CR^3|y|^{-3}|z|^{-3}\) is not: taking \(y=z=Le_1\), \(L\gg R\), gives
\[
G_R(Le_1,Le_1)
=\frac1{4\pi}\int_{\mathcal A}|x-Le_1|^{-4}\,dx
\ge c\,\frac{R^3}{(L+2R)^4},
\]
which decays as \(L^{-4}\), not \(L^{-6}\). The subsequent neutral-block dipole reduction therefore does not follow from that pointwise bound. A corrected multipole argument after grouping neutral blocks may still be useful, but it would require its own geometric proof and a uniform bound on the blocks' dipole fluctuations by exterior excitation energy; neither is established here.

Under an additional decomposition into separated neutral exterior blocks, the intended response input can be stated directly. Let \(P_j\) be the dipole operator of block \(j\), with center \(c_j\). If the higher-multipole remainder is separately controlled, a sufficient collective estimate is
\[
\boxed{
\left\langle\left|\sum_j\frac{P_j}{|c_j|^3}\right|^2\right\rangle_\Phi
\le C_R+C_R\langle H_{\rm ext}-E_{\rm ext}\rangle_\Phi.
}
\tag{355}
\]
It controls the full correlated sum, not just individual block variances. A possible stronger route would combine a uniform \(\ell^2\)-weighted linear-susceptibility bound for the \(P_j\) with an independent quadratic-form bound on dipole fluctuations. Neither estimate follows from center separation, the TRK sum rule, Graf--Schenker localization, or ordinary stability alone, and no such bound is claimed for the mobile Coulomb host.

#### Weighted covariance and collective rotational modes

For separated neutral blocks with centers \(c_j\), let \(\mathbf P_j\) be their dipoles and define the real symmetrized covariance \(\Gamma\) by the quadratic form
\[
v^{\mathsf T}\Gamma v
=\left\langle\left(\sum_jv_j\cdot(\mathbf P_j-\langle\mathbf P_j\rangle)\right)^2\right\rangle .
\]
For the dipole-field map on the shell \(\mathcal A_R=\{x:R<|x|<2R\}\),
\[
(\mathscr T_Rp)(x)=\sum_j\mathsf K(x-c_j)p_j,\qquad
\mathsf K(z)=\frac{3\widehat z\,\widehat z^{\mathsf T}-I}{|z|^3},
\]
the exact mean--covariance decomposition is
\[
\boxed{
\left\langle\|\mathscr T_R\mathbf P\|_{L^2(\mathcal A_R)}^2\right\rangle
=\|\mathscr T_R\overline{\mathbf P}\|_{L^2(\mathcal A_R)}^2
+\operatorname{Tr}(\mathscr T_R\Gamma\mathscr T_R^*).
}
\tag{362}
\]
If \(|c_j|\ge4R\) and the centers are \(d\)-separated, packing and \(\|\mathsf K(z)\|\le C|z|^{-3}\) give
\[
\boxed{
\|\mathscr T_R\|_{\rm HS}^2
\le C R^3\sum_j|c_j|^{-6}
\le C(R^{-3}+d^{-3}).
}
\tag{363}
\]
Consequently, a uniform bound on the field-weighted covariance term follows from a uniform bound on \(\|\Gamma\|_{\rm op}\). The direct target is the weighted term in (362), however; a global covariance bound cannot be inferred merely from bounded excess energy.

The obstruction is visible in a rigid-rotor model, not in the Coulomb host. Take \(M\) dipoles \(\mathbf P_j=p\,\mathbf n\), with \(\mathbf n\in S^2\), and rotor Hamiltonian \(\mathbf L^2/(2I_M)\). Its constant ground state has zero energy and
\[
\Gamma_{j\alpha,k\beta}=\frac{p^2}{3}\delta_{\alpha\beta},
\qquad \|\Gamma\|_{\rm op}=\frac{Mp^2}{3}.
\tag{364}
\]
Thus even zero excess energy in this model does not bound the unweighted covariance uniformly. A normalized angular packet of width \(\delta\) has covariance norm \(O(Mp^2\delta^2)\) and rotor kinetic cost \(O((I_M\delta^2)^{-1})\). If \(I_M\asymp M\), choosing \(\delta=M^{-1/2}\) makes both \(O(1)\). This is only a rotor calculation; constructing and localizing the corresponding collective coordinate with controlled IMS cost for the mobile Coulomb host remains open.

There is a useful conditional covariance bound when excitations above a product reference are controlled. Let \(\Omega=\bigotimes_j\Omega_j\), let \(Q_j=1-|\Omega_j\rangle\langle\Omega_j|\), and set \(N_{\rm ex}=\sum_jQ_j\). Suppose the local vector dipoles satisfy \(\|\mathbf P_j\|\le p_*\) and \(\langle\Omega_j,\mathbf P_j\Omega_j\rangle=0\). For every normalized, possibly entangled state \(\Phi\),
\[
\boxed{
\|\Gamma_\Phi\|_{\rm op}
\le C p_*^2\bigl(1+\langle N_{\rm ex}\rangle_\Phi\bigr).
}
\tag{365}
\]
To prove it, test the covariance against real vectors \(v_j\in\mathbb R^3\), and write \(P_j(v_j)=v_j\cdot\mathbf P_j=a_j^*+a_j+c_j\), where \(a_j^*=|Q_jP_j(v_j)\Omega_j\rangle\langle\Omega_j|\), \(a_j=(a_j^*)^*\), and \(c_j=Q_jP_j(v_j)Q_j\). For \(A^*=\sum_j a_j^*\), distinct blocks commute and
\[
\|[A,A^*]\|\le p_*^2\sum_j|v_j|^2.
\]
The identity \(\|A^*\psi_n\|^2=\|A\psi_n\|^2+\langle\psi_n,[A,A^*]\psi_n\rangle\), applied inductively on the \(n\)-excitation sectors, yields \(\|A^*\psi_n\|\le p_*\|v\|\sqrt{n+1}\); the adjoint has the corresponding \(\sqrt n\) bound. For the remaining term, \(\|c_j\Phi\|\le p_*|v_j|\|Q_j\Phi\|\), so Cauchy--Schwarz gives \(\|\sum_jc_j\Phi\|\le p_*\|v\|\sqrt{\langle N_{\rm ex}\rangle}\). Combining the three pieces bounds the variance of \(\sum_jP_j(v_j)\) by the right side of (365), and taking the supremum over unit \(v\) proves the claim.

Estimate (365) does not establish (355): it needs a uniform excitation-number bound relative to the product reference, and the rotor example shows why such a bound cannot be inferred from energy excess without a separate coercivity theorem. The excitation coercivity and the transfer from fixed neutral blocks to the interacting mobile Coulomb host remain open.

### Mobile neutral blocks: two-body control and the many-body gap

The block route has useful partial estimates, but they do not establish the full mobile Coulomb comparison. Let a helium block with nucleus at \(R_0\) have electrons \(x_1,x_2\), and let the hydrogen host have charge measure
\[
\mu_H=\sum_{a=1}^M\delta_{R_a}-\sum_{i=1}^M\delta_{y_i},
\qquad
\phi_H(z)=\int |z-u|^{-1}\,d\mu_H(u).
\]
The exact interaction of the helium block with the host is
\[
W_{0H}=2\phi_H(R_0)-\phi_H(x_1)-\phi_H(x_2).
\tag{134}
\]
The constant part of the host potential cancels because the inserted block is neutral. In a localized neutral channel the leading term is the dipole coupling \(-d_A\cdot\mathcal E_H\), where \(\mathcal E_H=-\nabla\phi_H(R_0)\) and \(d_A=2\rho_{A,N}-\rho_{A,1}-\rho_{A,2}\); using only \(\phi_H(R_0)\) would miss this cancellation.

For the exact mobile He--H pair Hamiltonian, with the hydrogen nucleus at \(R_1\), Kato's inequality gives a coarse lower bound. For each of its three electrons,
\[
\frac12|p_i|^2-\frac2{|x_i-R_0|}-\frac1{|x_i-R_1|}\ge-\frac{9\pi^2}{8}.
\]
Dropping the nonnegative nuclear kinetic and repulsion terms and summing yields
\[
H_{\rm He+H}(m,\mathfrak m)\ge-\frac{27\pi^2}{8},
\qquad
H_{\rm He+H}-E_{\rm He}(m)-E_{\rm H}(\mathfrak m)
\ge-\frac{27\pi^2}{8}.
\tag{135}
\]
This is uniform in the nuclear masses, but it is only a one-pair stability bound; summing it over \(M\) host blocks would leave an error of order \(M\).

There is a sharper statement for a *cutoff dipole model*. Assume the internal helium and hydrogen blocks have simple ground-state projections \(P_A,P_B\), uniform internal gaps at least \(g_*>0\) over the mass range, and bounded radially cutoff dipoles \(d_A^{(L)},d_B^{(L)}\). With \(P=P_A\otimes P_B\), \(Q=1-P\), \(Q_{\rm single}=(1-P_A)\otimes P_B+P_A\otimes(1-P_B)\), and \(K_0=h_A+h_B-E_A-E_B\), the spherical ground states and parity-preserving cutoffs obey \(PW_3P=0\) and \(PW_3Q_{\rm single}=0\): the dipole-dipole term couples the product ground state only to double excitations. If
\[
J_R:=\frac{2\|d_A^{(L)}\|\|d_B^{(L)}\|}{R^3}
\le\frac{g_*}{2},
\]
then \(Q(K_0+W_3^{(L)})Q\ge(g_*/2)Q\), and completing the square in the \(P\oplus Q\) decomposition gives
\[
K_0+W_3^{(L)}(R)
\ge-\frac{8\|d_A^{(L)}\|^2\|d_B^{(L)}\|^2}
{g_*R^6}\,I .
\tag{136}
\]
The positive relative kinetic energy of the mobile centers can be added to this bound. This closes the confined, dipole-truncated two-block model, not the exact Coulomb problem.

For helium, the uniform internal-gap hypothesis is supported by a simple threshold estimate. A singlet \(1s^2\) trial state gives \(E_{\rm He}(m)\le-11/4+4/m\), whereas \(E_{\rm He^+}(m)=-2m/(m+1)\). Hence the ionization threshold lies above the ground energy by at least \(3/4-4/m_p>0\) for \(m\ge m_p\). With simplicity of the helium ground state and form-continuity in \(1/m\in[0,1/m_p]\), this also yields a uniform gap from the ground state to the rest of the internal spectrum. This is an internal neutral-atom gap; it does not settle the separate \(\mathrm{He}^-+\mathrm H^+\) transfer channel.

For the full Coulomb interaction, the neutral ground channel has \(|\langle\Phi,W(R)\Phi\rangle|\le Ce^{-cR}\) and \(\|QW(R)\Phi\|\le CR^{-3}\) under uniform localization of the internal atomic states. These estimates would imply an \(R^{-6}\) energy correction *if* the entire excited channel had a uniform gap:
\[
Q(K_0+W(R))Q\ge\gamma Q
\quad\Longrightarrow\quad
K_0+W(R)\ge-Ce^{-cR}-\frac{C}{\gamma R^6}.
\tag{137}
\]
That premise has not been proved. The relevant asymptotic thresholds help clarify the charge-transfer condition. For the physical \({}^4\mathrm{He}+{}^1\mathrm H\) pair, tabulated atomic data give [NIST-ASD, NIST-CW]
\[
\begin{aligned}
\Delta_{\mathrm{H}(1s\to2p)}&=10.19880615\ {\rm eV}\simeq0.3748\,E_h,\\
\Delta_{\mathrm{br}}&=I_{\mathrm H}=13.59843460\ {\rm eV}\simeq0.499733\,E_h,\\
\Delta_{\mathrm{ion}}&=I_{\mathrm{He}}-A_{\mathrm H}
=23.833194(18)\ {\rm eV}\simeq0.875854\,E_h.
\end{aligned}
\tag{198}
\]
Here \(\Delta_{\mathrm{br}}\) is the three-fragment threshold \(\mathrm{He}+\mathrm H^++e^-\), while \(\Delta_{\mathrm{ion}}\) is the bound ionic threshold \(\mathrm{He}^++\mathrm H^-\); the latter has an attractive \(-1/R\) interfragment tail. The lowest listed electronic threshold above the separated neutral ground channel is the hydrogen \(1s\to2p\) excitation. These are asymptotic thresholds for the stated physical isotopes, not a proof of a uniform gap for the molecular Hamiltonian at finite \(R\).

The reverse assignment \(\mathrm{He}^-+\mathrm H^+\) is not a bound two-fragment channel when the three-electron helium ion has no eigenvalue below \(\mathrm{He}+e^-\). For any mass \(m\) for which that absence is established, the HVZ threshold identity gives \(E_{\mathrm{He}^-}(m)=E_{\mathrm{He}}(m)\), so (138) holds with \(\eta=0\). This is a conditional, mass-specific threshold statement; physical-isotope data alone do not prove the absence uniformly over a mass interval, nor do they establish a gap for the full coupled pair. In particular, the asymptotic breakup threshold relative to \(\mathrm{He}+\mathrm H\) is \(I_{\mathrm H}(m_p)=\mu_p/2\), whereas the bound ionic threshold is \(I_{\mathrm{He}}(m)-A_{\mathrm H}(m_p)\). The physical numbers in (198) must not be used unchanged for other masses.

There is an exact form version of the Schur-complement step that isolates what a low-energy channel proof would need. Let \(A_R\) and \(C_R\) be positive self-adjoint operators (or closed positive forms) on two channel spaces, with \(A_R\ge\delta_N I\), \(C_R\ge\delta_C I\), and let \(B_R\) be their off-diagonal form. If the relative form operator extends boundedly and
\[
\rho_R=\left\|C_R^{-1/2}B_RA_R^{-1/2}\right\|<1,
\]
then for \(K_R=\begin{pmatrix}A_R&B_R^*\\B_R&C_R\end{pmatrix}\),
\[
K_R\ge(1-\rho_R)(A_R\oplus C_R),
\qquad
\|K_R^{-1}\|\le
\frac{1}{(1-\rho_R)\min\{\delta_N,\delta_C\}}.
\tag{199}
\]
Eliminating the \(A_R\) channel also gives
\[
S_C(R):=C_R-B_RA_R^{-1}B_R^*
\ge(1-\rho_R^2)C_R,
\qquad
\|S_C(R)^{-1}\|\le\frac{1}{(1-\rho_R^2)\delta_C}.
\tag{200}
\]
These are rigorous form inequalities under the stated hypotheses. They do not prove that the exact Coulomb channel operators have the diagonal lower bounds or relative coupling estimate, and a continuum channel decomposition must be defined before these expressions can be applied.

The full off-diagonal coupling cannot be assumed exponentially small merely because transfer between localized bound fragments is exponentially suppressed. For localized neutral fragments at separation \(R\), the leading interfragment operator is dipole--dipole,
\[
V_{AB}(R)=
\frac{d_A\cdot d_B-3(d_A\cdot e)(d_B\cdot e)}{R^3}
+O(R^{-4}).
\tag{201}
\]
Whenever the chosen localized channel packets have nonzero dipole transition matrix elements, this permits \(R^{-3}\) matrix elements between neutral and excitation/ionization channels. It rules out an argument for exponential decay of the coupling on the *entire* excited space based only on Agmon decay of bound-state tails. An \(R^{-3}\) bound on a precisely projected, finite-energy relative form operator is a separate estimate and is not established here; the exponential estimate for bound charge transfer, if proved, must be kept separate from it.

Let \(K_R=Q_R(H_R-E_R)Q_R\), and let \(P_{\rm low}\) be its spectral projection onto a low-energy window. If that window has a proved gap \(\gamma>0\) and the complementary spectrum is at least \(\Lambda>0\), the spectral theorem gives
\[
\chi_R\le \frac{2}{\gamma}\|P_{\rm low}Q_RW_R\Omega_R\|^2
+\frac{2}{\Lambda}\|Q_RW_R\Omega_R\|^2
\tag{202}
\]
If, in addition, \(\|Q_RW_R\Omega_R\|^2\le M_2(|E_A|^2+|E_B|^2)\), then
\[
\chi_R\le
2M_2\left(\gamma^{-1}+\Lambda^{-1}\right)
\left(|E_A|^2+|E_B|^2\right).
\tag{203}
\]
Thus a uniform response still needs a low-energy gap and uniform second-moment control of the dipole probe; neither follows from the atomic thresholds alone. The free nuclear relative coordinate also means that a fixed-\(R\) electronic estimate does not by itself provide a normalized ground state or response bound for the fully mobile pair.

In particular, the charge-transfer channel condition used above has the form
\[
E_{\mathrm{He}^-}(m)\ge E_{\rm He}(m)-\eta,
\qquad \eta<\frac{\mu_p}{2},
\tag{138}
\]
to stay uniformly above the neutral \(\mathrm{He}+\mathrm H\) threshold, where \(\mu_p=m_p/(m_p+1)\) is the smallest reduced electron--proton mass in the range considered. If absence of a bound \(\mathrm{He}^-\) state is known for the mass in question, (138) follows with \(\eta=0\); what remains unproved is a uniform finite-\(R\) spectral estimate for all coupled channels, including their relative form coupling and the dipole-active ionization continuum. Consequently, no full-Coulomb mobile two-block \(R^{-6}\) theorem is claimed here.

#### Confined all-channel comparison and its limitation

There is a simple conditional theorem for a genuinely confined two-block model. Let \(H_R^0=h_A+h_B\) have a simple neutral product ground state \(\Omega_0\), energy \(E_0\), and a gap \(\delta_0>0\) to every other state in the antisymmetrized fixed-total-electron space, including both charge-transfer sectors and ionization channels. Write \(H_R=H_R^0+U_R\), where \(U_R=V_R^{\rm Coul}+T_R\); \(T_R\) denotes any sector-mixing contribution and is assumed bounded by \(t_R\). If all block charges are confined to balls of radius \(b\) separated by \(R>2b\), then
\[
\|U_R\|\le v_R:=\frac{Q_AQ_B}{R-2b}+t_R,
\qquad
Q_A=\sum_{\alpha\in A}|q_\alpha|,\quad
Q_B=\sum_{\beta\in B}|q_\beta|.
\tag{204}
\]
If \(v_R\le\delta_0/4\), the min--max principle and the spectral susceptibility formula give
\[
\operatorname{gap}(H_R)\ge\delta_0-2v_R\ge\frac{\delta_0}{2},
\qquad
\chi_R\le\frac{8D_\infty^2}{\delta_0}
\left(|E_A|^2+|E_B|^2\right),
\tag{205}
\]
provided \(\|d_A\|,\|d_B\|\le D_\infty\) and \(W_R=-E_A\cdot d_A-E_B\cdot d_B\). This is an operator-norm perturbation result for the confined model, not an estimate for unrestricted mobile Coulomb blocks. In particular, \(\delta_0\) must include the ionic thresholds, and \(t_R\) must be independently controlled. If the uncoupled charge sectors are diagonal, the magnitude of the second-order energy shift from a transfer channel is at most \(t_R^2/\Delta_{\rm CT}\); this does not control higher orders when the channel gap closes.

The need for an all-channel gap is also visible in a two-state illustration:
\[
\chi_{\rm eff}(R)=
\frac{8\mu_d^2t_R^2}{(\delta_R^2+4t_R^2)^{3/2}},
\qquad
\delta_R=\Delta_{\rm CT}-R^{-1},
\qquad
\chi_{\rm eff}\big|_{\delta_R=0}=\frac{\mu_d^2}{|t_R|}.
\tag{206}
\]
This effective model shows that a near-resonant charge-transfer state can make the response large as the mixing tends to zero. It is not a counterexample for the exact Coulomb Hamiltonian.

#### Collision and finite-mass nuclear terms

For the fixed-nuclei three-electron HeH operator, Coulomb stability gives a constant \(C_{\rm st}\), independent of \(R\), such that
\[
H_e(R)-\frac2R\ge-C_{\rm st},
\qquad
H_e(R)\ge\frac2R-C_{\rm st}.
\]
Consequently, for the corresponding fixed-nuclei separated-atom threshold \(E_{\rm th}^{\rm el}\), one can choose \(r_c\) and \(\delta_c>0\) with
\[
H_e(R)-E_{\rm th}^{\rm el}\ge\delta_c,\qquad 0<R\le r_c.
\tag{207}
\]
This is a fixed-\(R\) collision barrier. In a nuclear IMS localization, the cutoff transition must remain within a region where the barrier holds; its kinetic localization error is \(O((\mu_N\ell^2)^{-1})\) for transition width \(\ell\). Absorbing that error requires an explicit mass/width inequality and does not by itself control the intermediate or exterior regions.

On any region where the electronic ground state \(\phi_0(R)\) is simple, twice differentiable, and separated by a gap \(\delta_e>0\), the parallel-transport gauge gives the off-diagonal nuclear kinetic coupling
\[
B_{\rm na}f=
-\frac1{\mu_N}Q(\nabla_R\phi_0)\cdot\nabla_R f
-\frac1{2\mu_N}Q(\Delta_R\phi_0)f.
\tag{208}
\]
If \(D_1=\sup\|Q\nabla_R\phi_0\|\) and \(D_2=\sup\|Q\Delta_R\phi_0\|\) are finite on that region, then
\[
B_{\rm na}^*C^{-1}B_{\rm na}
\le \eta_{\rm na}T_R+\varepsilon_{\rm na}I,\qquad
\eta_{\rm na}=\frac{4D_1^2}{\mu_N\delta_e},\quad
\varepsilon_{\rm na}=\frac{D_2^2}{2\mu_N^2\delta_e},
\tag{209}
\]
where \(C\ge\delta_e Q\) is the excited electronic block and \(T_R=-\Delta_R/(2\mu_N)\). Thus the Schur complement obeys \(S_{\mu_N}\ge(1-\eta_{\rm na})T_R+U_{\rm BO}-\varepsilon_{\rm na}\) when \(\eta_{\rm na}<1\). These estimates are conditional: uniform band regularity and a uniform electronic gap over the full range of \(R\) have not been established here. Moreover, the supremum-based \(\varepsilon_{\rm na}\) is a constant and cannot itself be treated as an \(L^{3/2}(\mathbb R^3)\) potential; a global nuclear criterion needs a threshold-subtracted, spatially decaying control of the nonadiabatic remainder.

The mass-polarization form satisfies
\[
|\mathfrak t_{\rm mp}[\Psi]|
\le\frac{3}{M_N}T_e[\Psi],
\tag{210}
\]
where \(T_e[\Psi]=\frac12\sum_i\|\nabla_{x_i}\Psi\|^2\). Converting this relative form bound into a numerical gap correction requires a uniform kinetic-energy bound in the spectral window considered. Suppose a threshold-subtracted effective nuclear operator satisfies \(S_{\mu_N}\ge(1-\eta_{\rm na})T_R+U_{\rm eff}\), with \(U_-=\max(0,-U_{\rm eff})\). A possible sufficient test is
\[
2\mu_N C_S\|U_-\|_{3/2}<1-\eta_{\rm na}
\quad\Longrightarrow\quad
S_{\mu_N}\ge
\left(1-\eta_{\rm na}-2\mu_N C_S\|U_-\|_{3/2}\right)T_R,
\tag{211}
\]
assuming \(U_-\in L^{3/2}(\mathbb R^3)\), where \(C_S\) is the three-dimensional Sobolev constant. This is an open criterion, not a verified estimate for the HeH curve; in particular, the constant error in (209) does not establish its integrability hypothesis. The collision bound, conditional derivative-coupling bound, and this intermediate-potential test do not establish a normalized molecular ground state or close the fully mobile two-block problem.

#### Retaining the repulsive core: a radial Birman--Schwinger test

The Sobolev condition (211) is sufficient, not necessary. A numerical evaluation reported for the rational Born--Oppenheimer fit of the HeH \(X\,{}^2\Sigma^+\) curve in [OT1] (see also its corrigendum [OT1C]) gives \(2\mu_NC_S\|U_-\|_{3/2}\simeq1.4506>1\), so this particular sufficient test fails on that fit; this does not imply a bound nuclear state. The following alternative keeps the repulsive part of the fitted radial potential.

For the \(l=0\) radial operator on \(R>0\), after the standard unitary radial transform and with Dirichlet condition at zero, write \(U=U_+-U_-\), with \(U_\pm\ge0\), and define
\[
L_+=-\frac{d^2}{dR^2}+2\mu_NU_+(R),
\qquad
L=L_+-2\mu_NU_-.
\]
Interpret \(L_+^{-1}\) below as its zero-energy Green form, not as a bounded inverse on \(L^2(0,\infty)\). If the resulting Birman--Schwinger form
\[
\mathcal K=2\mu_NU_-^{1/2}L_+^{-1}U_-^{1/2},
\qquad \|\mathcal K\|\le\kappa<1,
\]
extends to a bounded positive operator, the Birman--Schwinger form inequality gives
\[
L\ge(1-\kappa)L_+\ge(1-\kappa)\left(-\frac{d^2}{dR^2}\right),
\qquad
A_{\rm BO}\ge(1-\kappa)T_R.
\tag{212}
\]
This implication is rigorous whenever the stated positive-form and Birman--Schwinger hypotheses hold.

For a radial fit with \(U_+>0\) on \(0<R<R_c\) and \(U_+=0\) for \(R\ge R_c\), let \(u\) solve
\[
-u''+2\mu_NU_+u=0,\qquad u(0)=0,\quad u'(0)=1,
\qquad
\ell_c=\frac{u(R_c)}{u'(R_c)}.
\]
The zero-energy Green kernel of \(L_+\), for \(R,S\ge R_c\), is
\[
G_+(R,S)=\ell_c+\min(R-R_c,S-R_c).
\tag{213}
\]
With
\[
J_0=\int_{R_c}^\infty U_-(S)\,dS,\qquad
J_1=\int_{R_c}^\infty(S-R_c)U_-(S)\,dS,
\]
the Schur test with weight \(U_-^{1/2}\) yields
\[
\|\mathcal K\|\le2\mu_N(\ell_cJ_0+J_1).
\tag{214}
\]
Thus the core repulsion enters through \(\ell_c\), rather than being discarded before estimating the attractive tail.

For reproducibility, the rational fit reported in [OT1, Eqs. (49), (51)] is
\[
\widetilde E_{\rm OT}(R)=
\frac{4+a_1R+a_2R^2+a_3R^3-C_6R^4}
{R\left(1+\alpha_1R+\alpha_2R^2+b_3R^3+b_4R^4+b_5R^5+b_6R^6-\alpha_3R^7-\alpha_4R^8+R^9\right)},
\]
where
\[
\begin{aligned}
\alpha_1&=(a_1+\varepsilon_0)/4,&
\alpha_2&=(-a_1\varepsilon_0+\varepsilon_0^2+4a_2)/16,\\
\alpha_3&=(a_2+C_8)/C_6,&
\alpha_4&=a_3/C_6,
\end{aligned}
\]
and
\[
\begin{gathered}
\varepsilon_0=8.14972,\quad C_6=5.64268,\quad C_8=83.6728,\\
a_1=2072.1784,\quad a_2=-604.31543,\quad a_3=76.347450,\\
b_3=2075.4703,\quad b_4=-2101.4132,\quad
b_5=1152.5705,\quad b_6=-380.63678.
\end{gathered}
\]
Here \(R\) is in \(a_0\) and \(\widetilde E_{\rm OT}\) is the dissociation energy in rydbergs, as in [OT1]. Since the nuclear operator in this section uses hartrees,
\[
U_{\rm fit}(R)=\frac12\widetilde E_{\rm OT}(R).
\]
The coefficients are those reported for the analytic fit, not interval-certified data; the [OT1C] corrigendum must be checked when reproducing the fit, and no fit-error bound is asserted here.

For the supplied numerical evaluation of the rational fit, with \(\mu_N\simeq1466.90\) and \(C_S=2^{4/3}/(3\pi^{4/3})\), the reported values are
\[
\begin{aligned}
R_c&\simeq5.92101\,a_0,&
\ell_c&\simeq1.42938\,a_0,\\
J_0&\simeq5.57804\times10^{-5},&
J_1&\simeq1.20074\times10^{-4},\\
\kappa_{\rm Schur}&\le2\mu_N(\ell_cJ_0+J_1)\simeq0.58619,&
c_{\rm BO}:=1-\kappa_{\rm Schur}&\simeq0.41381.
\end{aligned}
\tag{215}
\]
The arithmetic in (215) is consistent with the displayed inputs. It proves coercivity for the fitted radial model if those input integrals and the assumed sign profile are correct; the interpolation has no certified error bound here, so (215) is not a bound for the exact Coulomb Born--Oppenheimer curve. For \(l>0\), the additional centrifugal form is nonnegative, so the \(l=0\) lower bound also supplies a lower bound in those radial sectors.

There is a corresponding conditional way to include the nonadiabatic terms in the exterior channel estimate. Write \(B=B_{\rm mult}+B_{\rm na}\). If \(A\ge c_{\rm BO}T_R\) on \(R\ge R_0\) and the multiplication part obeys \(\|B_{\rm mult}(R)\|\le C_3R^{-3}\), Hardy's inequality gives
\[
B_{\rm mult}A^{-1}B_{\rm mult}^*
\le\frac{8\mu_NC_3^2}{c_{\rm BO}R_0^4}I.
\]
Write \(B_{\rm na}f=-\mu_N^{-1}a(R)\cdot\nabla f-(2\mu_N)^{-1}b(R)f\). If \(\|a\|_\infty+\|Rb\|_\infty<\infty\), the same form-duality argument yields
\[
B_{\rm na}A^{-1}B_{\rm na}^*
\le\frac{2}{c_{\rm BO}\mu_N}
\left(\|a\|_\infty+\|Rb\|_\infty\right)^2I.
\tag{216}
\]
For any \(\varepsilon>0\), the cross term is controlled by defining
\[
\beta=(1+\varepsilon)\frac{8\mu_NC_3^2}{c_{\rm BO}R_0^4}
+(1+\varepsilon^{-1})\frac{2}{c_{\rm BO}\mu_N}
\left(\|a\|_\infty+\|Rb\|_\infty\right)^2.
\]
If the excited block satisfies \(C\ge\delta_eI\) and \(\beta<\delta_e\), then for the block operator \(K=\begin{pmatrix}A&B^*\\B&C\end{pmatrix}\) and source \(F=(0,g)\), the Schur complement gives the following bound with \(\chi=2\langle F,K^{-1}F\rangle\), interpreting the inverse at threshold as a quadratic form when \(A\) is gapless:
\[
D=C-BA^{-1}B^*\ge(\delta_e-\beta)I,\qquad
\langle F,K^{-1}F\rangle=\langle g,D^{-1}g\rangle,
\qquad
\chi\le\frac{2\|g\|^2}{\delta_e-\beta}.
\tag{217}
\]
The complement here eliminates the nuclear block \(A\), as required for a source in the electronic channel. This estimate applies only to a purely off-diagonal source \(F=(0,g)\). For a general source \(F=(f_0,g)\), the corresponding Schur identity is
\[
\langle F,K^{-1}F\rangle
=\langle f_0,A^{-1}f_0\rangle
+\left\langle g-BA^{-1}f_0,\,
D^{-1}(g-BA^{-1}f_0)\right\rangle,
\qquad D=C-BA^{-1}B^*,
\tag{218}
\]
whenever the block inverses and products are defined (or as quadratic forms at threshold). Thus (217) controls the electronically off-diagonal contribution only; any permanent-dipole or nuclear-channel component \(f_0\) requires a separate bound. In particular, heteronuclearity does not force the permanent molecular dipole to vanish. The constants \(C_3,\|a\|_\infty,\|Rb\|_\infty,\delta_e\), and the validity of \(c_{\rm BO}\) for the exact potential remain to be established; hence (217) is a conditional model estimate, not a finite-mass HeH theorem.

There is a tail limitation in the particular coefficient criterion (216). In the separated-fragment limit, the moving hydrogen \(1s\) orbital gives \(\sum_j\|Q\partial_{R_j}\phi_0\|^2\to1\), while \(e=Q\Delta_R\phi_0\) has norm tending to \(2\): for \(\phi_{1s}(r)=\pi^{-1/2}e^{-r}\), \(Q_H\Delta\phi_{1s}=2(1-r^{-1})\phi_{1s}\). Thus the condition \(\|Rb\|_\infty<\infty\) in (216) fails for the usual choice \(b=e\). Formula (216) remains a conditional estimate when its stated norms are finite, but it does not yield a global bound for this dissociation channel.

The diagonal term in (218) can itself be bounded if the nuclear block is coercive relative to its kinetic form. In three dimensions, Hardy's inequality and form duality give
\[
\langle h,T_R^{-1}h\rangle\le 8\mu_N\|R h\|_2^2,
\qquad T_R=-\frac{\Delta_R}{2\mu_N},
\tag{219}
\]
with the inverse understood as a quadratic form at threshold. Suppose \(A\ge cT_R\), \(f_0(R)=m(R)f(R)\), \(\|f\|_2=1\), and \(\Lambda=\sup_{R>0}R|m(R)|<\infty\). Then
\[
x:=\langle f_0,A^{-1}f_0\rangle
\le \frac{8\mu_N}{c}\Lambda^2\|f\|_2^2.
\tag{220}
\]
If \(D\ge(\delta_e-\beta)I\) and \(BA^{-1}B^*\le\beta I\), then
\[
\|BA^{-1}f_0\|^2\le\beta x,\qquad
\langle F,K^{-1}F\rangle
\le x+\frac{2}{\delta_e-\beta}\bigl(\|g\|^2+\beta x\bigr),
\tag{221}
\]
provided \(\beta<\delta_e\). Consequently, for \(\chi=2\langle F,K^{-1}F\rangle\),
\[
\chi\le
\frac{4}{\delta_e-\beta}\|g\|^2
+\left(2+\frac{4\beta}{\delta_e-\beta}\right)x,
\tag{222}
\]
and hence
\[
\chi\le
\frac{4}{\delta_e-\beta}\|g\|^2
+\frac{8\mu_N}{c}
\left(2+\frac{4\beta}{\delta_e-\beta}\right)
\Lambda^2\|f\|_2^2.
\tag{223}
\]
Here \(c=c_{\rm BO}\simeq0.413812\) is available only for the reported rational radial fit, not for the exact BO surface. Thus this is a full-source conditional estimate, not yet a susceptibility theorem for exact HeH: in addition to \(\beta<\delta_e\), a suitable global bound on the permanent dipole \(\Lambda\) is needed.

There is an asymptotic caveat to the rational fit above. The physical dispersion expansion quoted in [OT1] has terms \(-C_6R^{-6}-C_8R^{-8}-C_{10}R^{-10}+\cdots\), whereas the fit itself has the term \(-1207.756R^{-9}\) after its \(R^{-6}\) and \(R^{-8}\) terms [OT1, Eq. (53)]. This odd inverse power is a feature of the rational interpolation, not the physical \(C_{10}\) coefficient. It does not affect convergence of the Birman--Schwinger integrals for that fit, but its tail must not be identified with the exact multipole expansion.

#### A conditional weighted-Feshbach route for the permanent dipole

The permanent-dipole condition in (223) can be reduced to a weighted source estimate. Fix the nuclei at \(0\) and \(R\mathbf e\), let \(H_R\) be the electronic Hamiltonian, and let \(\Phi_R\) be the normalized antisymmetrized product of the isolated He and H ground states in the neutral doublet channel. Set \(P_R=|\Phi_R\rangle\langle\Phi_R|\), \(Q_R=1-P_R\), and define the distance to the neutral \(2+1\) channel by
\[
d_R(X)=\min_{j=1,2,3}
\left(\sum_{i\ne j}|x_i|^2+|x_j-R\mathbf e|^2\right)^{1/2},
\qquad X=(x_1,x_2,x_3).
\tag{224}
\]
For the molecular dipole \(\mathbf D_R=R\mathbf e-\sum_i x_i\), the triangle and Cauchy--Schwarz inequalities give \(|\mathbf D_R(X)|\le\sqrt{3}\,d_R(X)\). Choose a smooth regularization \(\widetilde d_R\) and \(W_R=(1+\widetilde d_R^2)^{1/2}\) such that \(W_R\asymp 1+d_R\), \(\|\nabla W_R\|_\infty+\|\Delta W_R\|_\infty\le C\), and \(\|W_R\Phi_R\|\le C\), uniformly for large \(R\).

Write
\[
E_R=\inf\sigma(H_R),\quad
K_R=Q_R(H_R-E_R)Q_R,\quad
f_R=Q_R(H_R-E_R)\Phi_R,\quad
u_R=K_R^{-1}f_R.
\]
Assume, for \(R\ge R_0\), the channel-gap and weighted-source bounds
\[
K_R\ge\delta Q_R,\qquad
\|W_R f_R\|\le C R^{-3},
\tag{225}
\]
with \(\delta>0\) independent of \(R\). Also assume the uniform Coulomb form bound \(H_R\ge c_0T_e-C_0\) and a uniform bound on \(|E_R|\). The source estimate is consistent with the neutral multipole expansion: on configurations whose electronic coordinates remain within \(O(R)\) of their assigned fragments, the monopole and linear Taylor terms cancel and the leading interaction is \(O(R^{-3})\); exponential atomic tails and Hardy control of Coulomb singularities are needed to make this a global weighted estimate.

Let \(w_R=Q_RW_Ru_R\), \(p_R=\langle\Phi_R,W_Ru_R\rangle\), and \(s_R=\langle f_R,u_R\rangle\). Commuting the weight through the Hamiltonian gives the exact form identity
\[
K_Rw_R
=Q_RW_Rf_R+s_RQ_RW_R\Phi_R
+Q_R[H_R,W_R]u_R-p_Rf_R,
\qquad
[H_R,W_R]=-\nabla W_R\cdot\nabla-\tfrac12\Delta W_R.
\tag{226}
\]
The identity can first be applied to bounded truncations of \(W_R\) and then passed to the form limit. The gap implies \(\|u_R\|\le\delta^{-1}\|f_R\|\). Combining the uniform form bound with \(K_Ru_R=f_R\) gives \(\|\nabla u_R\|\le C\|f_R\|\), and therefore the commutator term in (226) is bounded by \(C\|f_R\|\). Applying \(K_R\ge\delta Q_R\) to \(w_R\), and using \(\|W_R\Phi_R\|\le C\), yields
\[
\|W_Ru_R\|
\le C\left(\|W_Rf_R\|+\|f_R\|+\|f_R\|^2\right)
\le C R^{-3}.
\tag{227}
\]
Thus \(\xi_R=-a_Ru_R\) obeys \(\|\xi_R\|+\|W_R\xi_R\|\le CR^{-3}\) in the Feshbach decomposition \(\Psi_R=a_R\Phi_R+\xi_R\). The geometric dipole bound then gives \(\|\mathbf D_R\xi_R\|\le CR^{-3}\). If the product-channel dipole satisfies \(|\langle\Phi_R,\mathbf D_R\Phi_R\rangle|\le Ce^{-cR}\), it follows that
\[
|m(R)|=|\langle\Psi_R,\mathbf D_R\Psi_R\rangle|
\le Ce^{-cR}+C R^{-3}+C R^{-6}
\le C'R^{-3},
\qquad R\ge R_0.
\tag{228}
\]
This proves exterior boundedness of \(R|m(R)|\) under (225), not the hypotheses (225) themselves. A cluster IMS construction with localization scale \(R^{1/2}\) is a possible route to the complement gap; the complete partition over all excitation, ionization, and charge-transfer channels has not been established here. Likewise, the weighted-source estimate still requires a uniform proof for the untruncated Coulomb interaction. A global \(\Lambda<\infty\) also requires a compact-\(R\) moment/regularity bound. Accordingly, (223) becomes applicable to the exact electronic curve only after these separate inputs are proved; this route does not establish \(\beta<\delta_e\) or the many-body estimate (186).

Independent perturbative and electronic-structure work reports a dispersion-induced permanent dipole with leading \(R^{-7}\) behavior for HeH. In the stated axis convention, the reported asymptotic coefficients are
\[
m_{\rm disp}(R)\simeq
-117.75R^{-7}-3387.2R^{-9}-249379R^{-11},
\tag{229}
\]
with the \(R^{-11}\) coefficient fitted to numerical data [JLH1]. The leading power is consistent with the sufficient \(O(R^{-3})\) exterior estimate in (228), but this comparison is not a rigorous remainder bound and does not establish (225) for the exact Coulomb Hamiltonian.

#### Born--Huang refinement of the nonadiabatic Schur criterion

For the exact moving electronic band, set
\[
a_j(R)=Q(R)\partial_{R_j}\phi_0(R),\qquad
e(R)=Q(R)\Delta_R\phi_0(R),\qquad
\Gamma(R)=\sum_{j=1}^3\|a_j(R)\|^2.
\]
In parallel gauge, the diagonal block includes the Born--Huang term,
\[
A=A_{\rm BO}+\frac{\Gamma(R)}{2\mu_N},\qquad
Bf=-\frac1{\mu_N}\left(a\cdot\nabla_R f+\frac12ef\right).
\]
The nonzero limit \(\|e(R)\|\to2\) is not an integrable perturbation of a gapless \(T_R\) block; it must be controlled using the positive Born--Huang contribution. Suppose, conditionally, that
\[
A_{\rm BO}\ge cT_R,\qquad
\Gamma(R)\ge\Gamma_*>0,\qquad
D_1:=\mathop{\rm ess\,sup}_R\sqrt{\Gamma(R)}<\infty,\qquad
D_2:=\mathop{\rm ess\,sup}_R\|e(R)\|<\infty.
\]
Then \(A\ge cT_R+\Gamma_*/(2\mu_N)\). The distributional divergence estimate
\(\|T_R^{-1/2}\operatorname{div}F\|_2\le\sqrt{2\mu_N}\|F\|_2\) controls the derivative term in \(B^*\), while the positive constant in \(A\) controls its multiplication term. More explicitly,
\[
\|A^{-1/2}B^*\|
\le\frac1{\sqrt{\mu_N}}
\left(\sqrt{\frac2c}D_1+\frac{D_2}{\sqrt{2\Gamma_*}}\right),
\qquad
\beta=\|BA^{-1}B^*\|
\le\frac1{\mu_N}
\left(\sqrt{\frac2c}D_1+\frac{D_2}{\sqrt{2\Gamma_*}}\right)^2.
\tag{232}
\]
Consequently, a sufficient condition for the Schur complement is
\[
\sqrt{\frac2c}D_1+\frac{D_2}{\sqrt{2\Gamma_*}}
<\sqrt{\mu_N\delta_e}.
\tag{233}
\]
This avoids the global \(L^3\) requirement on \(e(R)\) and accounts for its nonzero dissociation limit. It is still only a criterion: \(c,\Gamma_*,D_1,D_2\), and the uniform electronic gap \(\delta_e\) have not been certified for the exact band. The united-atom limit is Li, whose \(2\,^2S\)-to-\(2\,^2P\) gap is about \(1.8478\) eV; the asymptotic H excitation gap alone cannot supply a global \(\delta_e\). In particular, the value \(c_{\rm BO}\) from the rational fit is not an exact-curve constant, and positivity of \(\Gamma(R)\) pointwise would not by itself provide a quantitative lower bound on \(\Gamma_*\).

#### Direct fiberwise BO form comparison

There is also a separate route that bypasses the estimate of \(\beta\) for the direct-integral Born--Oppenheimer operator \(H_{\rm fib}=T_R+H_e(R)\), where the nuclear kinetic energy is scalar in each electronic fiber and additional mass-polarization terms are omitted. Let \(H_e(R)\) be the fixed-nuclei electronic operator including nuclear repulsion, \(E_0(R)=\inf\sigma H_e(R)\), \(E_{\rm th}\) the dissociation threshold, and \(U_{\rm BO}(R)=E_0(R)-E_{\rm th}\). Fiberwise variational minimization gives, for every state \(\Psi(R,X)\),
\[
\langle\Psi,(T_R+H_e(R)-E_{\rm th})\Psi\rangle
\ge\int_{\mathbb R^3}\left(
\frac{\|\nabla_R\Psi(R)\|_X^2}{2\mu_N}
+U_{\rm BO}(R)\|\Psi(R)\|_X^2\right)\,dR.
\]
Therefore, if the exact scalar BO form satisfies \(T_R+U_{\rm BO}\ge cT_R\) with \(c>0\), then
\[
H_{\rm mol}-E_{\rm th}\ge cT_R\otimes I_{\rm el}.
\tag{234}
\]
Hardy duality, also for electronic-Hilbert-space-valued sources \(F\), then yields
\[
2\langle F,(H_{\rm mol}-E_{\rm th})^{-1}F\rangle
\le\frac{16\mu_N}{c}\|RF\|_2^2,\qquad RF\in L^2.
\tag{235}
\]
These are exact implications for \(H_{\rm fib}\) if scalar BO coercivity holds, but the available \(c_{\rm BO}\) is for the rational fit only. The finite-mass internal Hamiltonian also contains mass-polarization terms, which require separate control such as (210); this comparison alone does not establish a bound for that full operator. Nor does it establish coercivity of the exact curve, the many-body estimate (186), or the charge-two insertion theorem.

There is a separate many-block obstruction. Even if a two-block estimate
\[
H_{\rm He}+H_j+W_{0j}\ge E_{\rm He}+E_j-C_6R_{0j}^{-6}
\]
were available for every \(j\), summing it would produce \(M H_{\rm He}\), whereas the actual system contains only one helium Hamiltonian. Thus it does not imply the desired many-block bound. In a Feshbach expansion the corresponding missing pieces are the signed cross terms
\[
\sum_{i\ne j}
\langle W_{0i}P,QK^{-1}QW_{0j}P\rangle,
\tag{139}
\]
which cannot be controlled by adding diagonal two-block estimates. Nor can a mobile-center sum of \(R_{0j}^{-6}\) be bounded by fixed-packing geometry without a state-dependent occupancy/repulsion estimate for close blocks.

Likewise, ordinary stability of matter does not prove a relative bound for the proposed nearest-proton term \(V_\star\). If
\[
E_M(s)=\inf\sigma(H_M^{(0)}-sV_\star),\qquad D_M=E_M(0),
\]
then, where differentiability holds,
\[
D_M-E_M(\varepsilon)=\int_0^\varepsilon
\langle V_\star\rangle_{M,s}\,ds.
\tag{140}
\]
Uniformity would require this integral to be bounded independently of \(M\). Stability gives only an extensive lower bound of order \(-C_\varepsilon M\), and \(V_\star\), defined through the nearest proton, depends on all nuclear coordinates rather than being a fixed coupling observable. The required relative estimate remains open.

Finally, Coulomb duality does control a *smoothed far field* by the total regularized electrostatic energy, but this loses the neutral-block cancellations. Let \(\eta_h\) be a radial probability smearing, \(\mu_{H,h}=\eta_h*\mu_H\), and \(\mathcal D(\mu_{H,h},\mu_{H,h})\) its Coulomb energy. For a radial cutoff kernel \(K_L(x)=\chi_L(|x|)x/|x|^3\), define \(\mathcal E_{L,h}=\int K_L(R_0-y)\,d\mu_{H,h}(y)\). The Dirichlet norms of \(e\cdot K_L\) and its spatial derivative scale as \(L^{-3}\) and \(L^{-5}\), respectively, so
\[
|\mathcal E_{L,h}|^2\le CL^{-3}\mathcal D(\mu_{H,h},\mu_{H,h}),
\qquad
|\nabla\mathcal E_{L,h}|^2\le CL^{-5}\mathcal D(\mu_{H,h},\mu_{H,h}).
\tag{141}
\]
These bounds are for the consistently smoothed field. The energy on the right contains the diagonal self-energy of all \(2M\) charges; for widely separated neutral hydrogen atoms it is still of order \(M\). Hence (141) cannot provide a uniform response bound. After a neutral-block decomposition, a more relevant open target is a uniform bound on the connected cross-covariance of block fields,
\[
\sup_M\left|
\sum_{i\ne j}
\langle\mathcal E_{i,L}\cdot\mathcal E_{j,L}\rangle_{\rm connected}
\right|<\infty,
\tag{142}
\]
where \(\mathcal E_{i,L}\) is the smoothed far field of neutral block \(i\), and “connected” means that the product of the one-point means is subtracted. This target must be paired with control of the diagonal block responses; neither estimate has been established for the mobile Coulomb host.

### Collective response: the independent-block closure and the full-host criterion

The field-only version of a uniform response estimate needs a scope restriction. For an isolated helium ground state \(h_{\rm He}\phi=E_{\rm He}\phi\), let \(P=|\phi\rangle\langle\phi|\), \(Q=1-P\), and assume an internal gap \(g_{\rm He}>0\). Its static dipole polarizability is
\[
\alpha_{\rm He}:=\frac13\sum_{k=1}^3
\left\langle Qd_k\phi,\,[Q(h_{\rm He}-E_{\rm He})Q]^{-1}Qd_k\phi\right\rangle,
\qquad
0<\alpha_{\rm He}\le\frac{\langle\phi,|d|^2\phi\rangle}{3g_{\rm He}}.
\tag{143}
\]
For a constant prescribed field \(\mathcal E\), rotational invariance gives the exact second-order response identity
\[
\left\langle\phi,\,
(-d\cdot\mathcal E)Q[Q(h_{\rm He}-E_{\rm He})Q]^{-1}Q
(-d\cdot\mathcal E)\phi\right\rangle
=\alpha_{\rm He}|\mathcal E|^2.
\tag{144}
\]
Thus neutrality and an atomic gap alone do not bound the response to arbitrary prescribed neutral sources: \(M\) aligned dipoles \(p\mathbf e_z\), placed in a small region about \(R\mathbf e_z\), produce \(|\mathcal E_M|\ge Mp/R^3\) when the region is sufficiently small relative to \(R\). The isolated-helium response then grows like \(M^2\). This is a counterexample only to a field-only estimate for arbitrary external sources; it is not a counterexample to the energy of the mobile Coulomb host, whose dipoles have their own dynamics and energy cost.

That cost can be proved to absorb coherent response in a restricted model. Consider independent neutral host blocks with internal Hamiltonians \(h_j\), ground energies \(E_j\), projections \(P_j\), and gaps
\[
h_j-E_j\ge gQ_j,\qquad Q_j=1-P_j,\quad g>0.
\]
Assume \(P_jd_{j,\beta}P_j=0\), \(\|d_{j,\beta}\|\le b\), and \(\|Q_jd_{j,\beta}P_j\|\le b_0\). Let \(D_\alpha\) be the cutoff dipole components of the inserted block, with \(\|D_\alpha\|\le a\), and let
\[
W_j=\sum_{\alpha,\beta=1}^3D_\alpha T_{j,\alpha\beta}d_{j,\beta},
\qquad \tau_j=\|T_j\|_{\rm op},\qquad
B=9ab,\quad B_0=9ab_0,\quad \tau_*=\sup_j\tau_j.
\]
For any normalized joint state \(\Psi\), including states entangled across all blocks, the condition \(B\tau_*\le g/2\) implies
\[
\left\langle
\sum_{j=1}^M(h_j-E_j)+\sum_{j=1}^M W_j
\right\rangle_\Psi
\ge-\frac{2B_0^2}{g}\sum_{j=1}^M\tau_j^2.
\tag{145}
\]
Indeed, with \(q_j=\|Q_j\Psi\|\) and \(S=\sum_jq_j^2\), the zero ground-state dipole condition yields
\[
|\langle W_j\rangle_\Psi|
\le 2B_0\tau_jq_j+B\tau_jq_j^2.
\]
Summing and applying Cauchy--Schwarz gives a lower bound
\[
(g-B\tau_*)S-2B_0\Big(\sum_j\tau_j^2\Big)^{1/2}\sqrt S
\ge-\frac{2B_0^2}{g}\sum_j\tau_j^2.
\]
No cancellation or independence assumption on \(\Psi\)'s cross-correlations is used; the host blocks' excitation energy absorbs them. The inserted block's nonnegative internal excitation energy may also be added.

For dipole--dipole Coulomb couplings, \(\|T_j\|_{\rm op}=2R_j^{-3}\). In a separated-center sector with \(R_j\ge L\) and \(L^3\ge4B/g\), (145) becomes
\[
\sum_j(h_j-E_j)+W_{\rm dip}
\ge-\frac{8B_0^2}{g}\sum_jR_j^{-6}.
\tag{146}
\]
This is a simultaneous \(R^{-6}\) estimate for cutoff dipoles coupling one inserted block to mutually noninteracting host blocks. It is not a bound for the exact Coulomb host: host--host interactions, charge transfer, exchange, and localization-collar costs are absent. For mobile centers the estimate is pointwise in their positions; applying it after far/near localization still requires accounting for the associated IMS error.

For comparison, a precise susceptibility criterion can be stated conditionally for a chosen, simple ground eigenstate \(\Omega_M\) of a host \(H_M^{\rm host}\), with energy \(D_M\). In a translation-invariant mobile system this must first be formulated in internal coordinates after separating the free center of mass; a ground eigenstate may also fail to exist at a dissociation threshold. Put \(Q_M=1-|\Omega_M\rangle\langle\Omega_M|\), \(A_M=Q_M(H_M^{\rm host}-D_M)Q_M\), and interpret \(A_M^{-1}\) as a quadratic form on its form domain, not as an assumed bounded inverse. Given specified local dipole operators \(d_{j,\alpha}\), let \(F_f=\sum_{j,\alpha}f_{j,\alpha}d_{j,\alpha}\). The resolvent quadratic form has the exact variational representation
\[
\chi_M(f):=\langle Q_MF_f\Omega_M,A_M^{-1}Q_MF_f\Omega_M\rangle
=\sup_{\eta\perp\Omega_M}
\left\{2\operatorname{Re}\langle F_f\Omega_M,\eta\rangle
-\langle\eta,A_M\eta\rangle\right\}.
\tag{147}
\]
For complexified field profiles \(f\), the desired bound \(\chi_M(f)\le C\sum_{j,\alpha}|f_{j,\alpha}|^2\) is equivalent by Hilbert-space duality to
\[
\sum_{j,\alpha}|\langle d_{j,\alpha}\Omega_M,\eta\rangle|^2
\le C\langle\eta,A_M\eta\rangle
\quad\text{for all }\eta\perp\Omega_M.
\tag{148}
\]
For real profiles, the corresponding real-response bound implies this form with at most a universal factor. In the independent-block case, \(\Omega_M=\bigotimes_j\phi_j\); different blocks' one-block excitation spaces are orthogonal, and componentwise bounds \(\|d_{j,\alpha}\|\le b\) give
\[
\sum_{j,\alpha}|\langle d_{j,\alpha}\Omega_M,\eta\rangle|^2
\le 3b^2\sum_j\|Q_j\eta\|^2
\le\frac{3b^2}{g}
\left\langle\eta,\sum_j(h_j-E_j)\eta\right\rangle.
\tag{149}
\]
The factor \(3\) accounts for the three separately bounded dipole components. For independent product blocks, bounded dipole operators can be weakened to a finite ground-state second moment. Let \(H_n^0=\sum_jh_j\), with simple product ground state \(\Omega_n=\bigotimes_j\Omega_j\), and assume \(h_j-e_j\ge\Delta(1-P_j)\), \(\langle\Omega_j,d_j\Omega_j\rangle=0\), and \(\langle\Omega_j,|d_j|^2\Omega_j\rangle\le D^2\). For \(W_n=-\sum_jE_j\cdot d_j\), orthogonality of distinct one-block excitation vectors and the product gap give
\[
\chi_n(\mathbf E):=
2\left\langle Q_nW_n\Omega_n,
(H_n^0-E_n^0)_{\perp}^{-1}Q_nW_n\Omega_n\right\rangle
\le\frac{2D^2}{\Delta}\sum_{j=1}^n|E_j|^2,
\qquad E_n^0=\sum_je_j.
\tag{195}
\]
Thus for centers \(R_j=jae_1\) and a point source of charge \(q\) at the origin, \(E_j=qR_j/|R_j|^3\) and
\[
\sup_n\chi_n
\le\frac{2D^2q^2}{\Delta a^4}\sum_{j=1}^\infty j^{-4}
=\frac{D^2q^2\pi^4}{45\Delta a^4}.
\tag{196}
\]
By contrast, for identical independent blocks under a nonzero uniform field, \(\chi_n=n\chi_{\rm at}\), where
\[
\chi_{\rm at}
=2\left\langle Q(E\cdot d)\Omega,
(h-e)_{\perp}^{-1}Q(E\cdot d)\Omega\right\rangle.
\tag{197}
\]
If the block is polarizable, \(\chi_{\rm at}>0\), so the uniform-field susceptibility grows linearly with \(n\). This distinguishes a localized square-summable field profile from an extensive uniform perturbation. For the Coulomb-interacting host, (148) is still the exact formulation of the missing collective spectral estimate, not a consequence of isolated atomic gaps. It also requires a precise choice of the host state, resolvent, and local dipoles; indistinguishable electrons do not come with a canonical fixed assignment to blocks. No proof of (148), or of its path-uniform version (192), for the full mobile Coulomb host is supplied here.

The local assumptions alone cannot yield this estimate once arbitrary interactions between blocks are allowed. For example, in the ordered regime \(J>h>0\), the periodic transverse-field Ising chain
\[
H_M^{\rm Ising}=-J\sum_{j=1}^M\sigma_j^x\sigma_{j+1}^x-h\sum_{j=1}^M\sigma_j^z,
\qquad d_j=\sigma_j^x,
\tag{150}
\]
has uniformly gapped single-site Hamiltonians \(-h\sigma_j^z\) and bounded zero-mean dipoles, but its finite-volume parity doublet has splitting \(\delta_M\to0\) while the order-parameter matrix element of \(M^{-1/2}\sum_jd_j\) grows as \(\sqrt M\). Its susceptibility therefore diverges. This is a counterexample to inferring (148) from local gaps and bounded dipoles for general interacting block systems; it is not a counterexample for the Coulomb host.

The Thomas--Reiche--Kuhn double-commutator identity does not supply the missing inverse-energy control. For a sufficiently regular real multiplication probe \(F_f\) and an actual ground eigenstate,
\[
\langle Q_MF_f\Omega_M,A_MQ_MF_f\Omega_M\rangle
=\frac12\sum_a\frac1{m_a}
\langle|\nabla_{r_a}F_f|^2\rangle_{\Omega_M}.
\tag{151}
\]
This bounds a positive spectral moment; \(\chi_M(f)\) instead weights each transition by the reciprocal excitation energy. A separate gap estimate or correlation-decay input is needed to pass between them. With a global host gap \(\Delta_M>0\) and bounded cutoff components \(\|d_{j,\alpha}\|\le b\), the elementary bound is only \(\chi_M(f)\le 3b^2M\|f\|_2^2/\Delta_M\), which is not uniform absent additional structure.

### Direct mobile-source deletion: exact identity and low-energy target

The random-deletion construction also applies when the inserted charge-two source is mobile. Set \(N=M+2\), let \(R_0\) be its position and \(x_1,\ldots,x_N\) the electron coordinates. Write
\[
T_0=-\frac1{2m}\Delta_{R_0},\quad
T_e=-\frac12\sum_{i=1}^N\Delta_{x_i},\quad
V_{0p}=\sum_{a=1}^M\frac1{|R_0-R_a|},\quad
V_{0e}=\sum_{i=1}^N\frac1{|R_0-x_i|}.
\]
Let \(\Gamma_M^{\rm mob}[\Psi]\) be the normalized average obtained by tracing out \(R_0\) and each possible pair of electrons:
\[
\Gamma_M^{\rm mob}[\Psi]
=\binom{N}{2}^{-1}\sum_{|I|=2}
\operatorname{Tr}_{R_0,x_I}|\Psi\rangle\langle\Psi|.
\]
The retained-electron and electron-pair survival probabilities are \(M/N\) and \(M(M-1)/(N(N-1))\), while all proton-only terms, including proton kinetic energy, are preserved. Direct subtraction of the host expectation gives the exact identity
\[
\begin{aligned}
\langle H_{M,m}^{(+2)}\rangle_\Psi
-\operatorname{Tr}\!\left(H_M^{(0)}\Gamma_M^{\rm mob}[\Psi]\right)
=\left\langle T_0+\frac2N T_e
+\frac{4M+2}{N(N-1)}V_{ee}
-\frac2N V_{pe}
+2V_{0p}-2V_{0e}\right\rangle_\Psi .
\end{aligned}
\tag{152}
\]
Here \(H_M^{(0)}\) is the neutral \(M\)-proton, \(M\)-electron host Hamiltonian and \(V_{pe}\) is its proton--electron attraction summed over all \(N\) pre-deletion electrons.

Let \(B_M(m)=\inf\sigma H_{M,m}^{(+2)}\), \(A_M=\inf\sigma H_M^{(0)}\), and \(b_M(m)=A_M+E_{\rm He}(m)-B_M(m)\), as in (2). For any normalized \(\varepsilon\)-minimizer \(\Psi_\varepsilon\) of the mobile-source Hamiltonian, define the right-hand side of (152) as \(\mathcal R_M[\Psi_\varepsilon]\). Since the reduced host state has energy at least \(A_M\),
\[
b_M(m)\le E_{\rm He}(m)-\mathcal R_M[\Psi_\varepsilon]+\varepsilon.
\tag{153}
\]
Thus a uniform lower bound on \(\mathcal R_M\) for the relevant almost-minimizing states is a sufficient direct route to the insertion bound; this is a target, not an established estimate.

In particular, one cannot pay the added-source attraction by applying a two-body Coulomb bound separately and then claim a uniform constant. With \(T_i=-\tfrac12\Delta_{x_i}\), there is the exact identity
\[
T_0+\frac2N T_e-2V_{0e}
=\frac1N\sum_{i=1}^N
\left(T_0+2T_i-\frac{2N}{|R_0-x_i|}\right)
\ge-2\mu_mN^2,\qquad
\mu_m=\frac{m}{2m+1}.
\tag{154}
\]
The lower bound is the two-body Coulomb bottom for reduced mass \(\mu_m\) and charge \(2N\); it is of order \(-N^2\), not \(O(1)\). Consequently the residual terms in (152), especially the host screening and repulsion contributions, must be controlled jointly in the low-energy regime. No uniform lower bound of this kind has been proved here.

#### A subextensive low-energy bound and the remaining screening term

The almost-minimizing condition does improve the direct estimate (154). Assume the standard fermionic stability estimate, uniformly in the nuclear positions,
\[
H_{M,m}^{(+2)}\ge c_m T_e-C_mN,\qquad c_m>0.
\]
By dissociation \(B_M(m)\le0\), so a normalized \(\varepsilon\)-minimizer with \(0<\varepsilon\le1\) satisfies
\[
\langle H_{M,m}^{(+2)}\rangle_{\Psi_\varepsilon}\le\varepsilon,
\qquad
\langle T_e\rangle_{\Psi_\varepsilon}\le C_mN.
\tag{180}
\]
The constants may depend on the inserted-source mass but not on \(M\).

For any normalized antisymmetric \(N\)-electron section with density \(\rho\), the Lieb--Thirring inequality gives \(\int\rho^{5/3}\le Ct\), where \(t\) is its electronic kinetic energy. Splitting at radius \(L\), applying Hölder inside and using the total mass outside gives, uniformly in the center \(y\),
\[
\int_{\mathbb R^3}\frac{\rho(x)}{|x-y|}\,dx
\le Ct^{3/5}L^{1/5}+\frac NL
\le C N^{1/6}\sqrt t,
\]
where the last bound follows by optimizing \(L\). Condition on all nuclear coordinates, apply this estimate to each source/proton position, and integrate the sections. Cauchy--Schwarz in the nuclear variables preserves arbitrary electron--nucleus correlations and yields
\[
\langle V_{0e}\rangle_{\Psi_\varepsilon}
\le C N^{1/6}\sqrt{\langle T_e\rangle_{\Psi_\varepsilon}},
\qquad
\langle V_{pe}\rangle_{\Psi_\varepsilon}
\le C M N^{1/6}\sqrt{\langle T_e\rangle_{\Psi_\varepsilon}}.
\tag{181}
\]
All positive terms in (152) can now be discarded, including \(T_0\), \(2T_e/N\), \(\alpha_NV_{ee}\), and \(2V_{0p}\). Since \(M/N\le1\), (180)--(181) imply
\[
\mathcal R_M[\Psi_\varepsilon]
\ge -C N^{1/6}\left(1+\frac MN\right)
\sqrt{\langle T_e\rangle_{\Psi_\varepsilon}}
\ge -C_mN^{2/3}.
\tag{182}
\]
Consequently,
\[
b_M(m)\le E_{\rm He}(m)+C_mN^{2/3}+\varepsilon.
\tag{183}
\]
This improves the \(O(N^2)\) two-body loss to a subextensive \(O(N^{2/3})\) loss for almost minimizers. It is not a uniform insertion bound.

The exact Coulomb reorganization identifies what the estimate still misses. Set
\[
V_{pp}=\sum_{a<b}\frac1{|R_a-R_b|},\quad
U=V_{0p}-V_{0e},\quad
V_{\rm phys}=V_{pp}+V_{ee}-V_{pe}+2U,
\]
and
\[
c_N=\frac N2\alpha_N=2-\frac1{N-1},\qquad
\mathcal C_N=NV_{0p}-NV_{0e}+V_{pp}-V_{pe}+V_{ee}.
\]
Then (152) gives the exact identity
\[
\frac N2\mathcal R_M[\Psi]
=\left\langle \frac N2T_0+T_e+
\mathcal C_N-V_{pp}+(c_N-1)V_{ee}\right\rangle_\Psi,
\qquad
\mathcal C_N=V_{\rm phys}+(N-2)U,\quad
c_N-1=\frac{N-2}{N-1}\ge0.
\tag{184}
\]
Removing \(V_{pp}\) cannot be justified by applying the full matter-stability inequality after simply discarding a positive term. The needed input is the separate fixed-nuclei electronic stability bound
\[
T_e+V_{ee}-\sum_{j,i}\frac{Z_j}{|x_i-R_j|}
\ge-C\left(N+\sum_jZ_j^{7/3}\right),
\qquad 0\le Z_j\le2,
\]
uniformly in the fixed nuclear positions. With \(Z_0=2\), \(Z_a=1\), this is \(O(N)\); adding the nonnegative nuclear kinetic energies and the positive source--proton repulsion gives \(H_{M,m}^{(+2)}-V_{pp}\ge-C_mN\). On the same almost minimizers,
\[
\langle V_{pp}\rangle_{\Psi_\varepsilon}\le C_mN+\varepsilon.
\tag{185}
\]
Thus the proton--proton term created by the reorganization costs only \(O(1)\) after rescaling in (184). The remaining sufficient estimate is the collective near-minimizer bound
\[
\left\langle (N-2)(V_{0p}-V_{0e})\right\rangle_{\Psi_\varepsilon}
\ge-C_mN.
\tag{186}
\]
Indeed, stability and (180) also give \(\langle V_{\rm phys}\rangle_{\Psi_\varepsilon}\ge-C_mN\); (184)--(186), together with \(V_{ee}\ge0\), would then imply \(\mathcal R_M[\Psi_\varepsilon]\ge-C_m\). Estimate (186) is not proved by the kinetic/Lieb--Thirring argument: it requires collective screening of the mobile host at the source, rather than a separate bound on each electron attraction.

A variational interpolation makes one possible route to (186) explicit. Keep the particle numbers and source mass fixed, and let \(H_M(q)=H_{\rm host}+T_0+qU\), where \(U=V_{0p}-V_{0e}=\sum_{a=1}^M|R_0-R_a|^{-1}-\sum_{i=1}^{N}|R_0-x_i|^{-1}\) is the *total* interaction with the source; \(q=2\) is the physical charge. Thus the exact point-Coulomb Hamiltonian is affine in \(q\), with \(H_M(3)-H_M(2)=U\), and \(E_M(q)=\inf\sigma H_M(q)\). The states \(\Psi_\varepsilon\) used in (152) are \(\varepsilon\)-minimizers of \(H_M(2)\), so no regularization or kinetic-energy passage is needed for this variational comparison. For \(q>2\), testing \(H_M(q)\) in a near-minimizer of \(H_M(2)\) gives
\[
\langle U\rangle_{\Psi_\varepsilon}
\ge\frac{E_M(q)-E_M(2)-\varepsilon}{q-2}.
\tag{187}
\]
For \(q=3\), this follows directly from
\[
E_M(3)\le\langle H_M(3)\rangle_{\Psi_\varepsilon}
=\langle H_M(2)\rangle_{\Psi_\varepsilon}
+\langle U\rangle_{\Psi_\varepsilon}
\le E_M(2)+\varepsilon+\langle U\rangle_{\Psi_\varepsilon},
\qquad
\langle U\rangle_{\Psi_\varepsilon}
\ge E_M(3)-E_M(2)-\varepsilon.
\tag{230}
\]
Stability of matter for a source charge bounded by \(3\) gives \(E_M(3)\ge-C_{\rm st}N\). There is also an extensive variational upper bound \(E_M(2)\le C_{\rm tr}N\): choose a compactly supported normalized radial orbital \(\varphi\), localize the mobile source and two core electrons in a bounded region, and place the \(M\) host protons and one electron per proton in pairwise disjoint translated copies \(\varphi_j\) away from that core. The electron and proton densities in each mobile block agree, so its mean charge density is zero. Cross Coulomb expectations between distinct mobile blocks, and between those blocks and the source-core trial cluster, therefore vanish; disjoint supports also eliminate interblock exchange. The source kinetic energy and every internal block energy are finite and independent of \(M\), which proves the stated \(O(N)\) upper bound. These two energy estimates yield only
\[
\langle U\rangle_{\Psi_\varepsilon}
\ge-(C_{\rm st}+C_{\rm tr})N-\varepsilon,
\qquad
(N-2)\langle U\rangle_{\Psi_\varepsilon}
\ge-CNM-(N-2)\varepsilon,
\quad M=N-2.
\tag{231}
\]
The second bound is of order \(-N^2\), not the order \(-N\) required in (186). The distinction cannot be removed by switching to per-particle means: if \(v_p=M^{-1}\langle V_{0p}\rangle\) and \(v_e=N^{-1}\langle V_{0e}\rangle\), then
\[
M(v_p-v_e)=\langle U\rangle+2v_e,
\]
whereas (186) is the lower bound on \(M\langle U\rangle\). Since \(v_e\ge0\), the displayed identity only gives an \(O(N)\) lower bound for \(M(v_p-v_e)\); it does not improve the \(O(N)\) lower bound on \(\langle U\rangle\) to the \(O(1)\) bound needed before multiplication by \(M\). Thus the stability-plus-trial argument does not prove (186). A one-sided Lipschitz lower bound \(E_M(q)\ge E_M(2)-C_m(q-2)\), uniform in \(M\) for some fixed \(q>2\), would instead give \(\langle U\rangle_{\Psi_\varepsilon}\ge-C_m-\varepsilon/(q-2)\). Choosing \(\varepsilon\le(q-2)/M\) would then imply (186). Neither this energy regularity estimate nor (186) is established here.

#### One-sided charge slope and local tests

The variational reduction can be stated directly for the small charge increment relevant to the source of charge \(2\). For any \(\eta\in(0,1]\), the affine identity \(H_M(2+\eta)=H_M(2)+\eta U\), tested in an \(\varepsilon\)-minimizer \(\Psi_\varepsilon\) of \(H_M(2)\), gives
\[
E_M(2+\eta)
\le \langle H_M(2+\eta)\rangle_{\Psi_\varepsilon}
\le E_M(2)+\varepsilon+\eta\langle U\rangle_{\Psi_\varepsilon}.
\]
Rearranging and using \(U=V_{0p}-V_{0e}\),
\[
\langle V_{0e}-V_{0p}\rangle_{\Psi_\varepsilon}
\le \frac{E_M(2)-E_M(2+\eta)}{\eta}
+\frac{\varepsilon}{\eta}.
\]
Consequently, a bound \(E_M(2+\eta)\ge E_M(2)-C\eta\), uniform in \(M\), for just one fixed \(\eta>0\) implies
\[
\langle (N-2)(V_{0p}-V_{0e})\rangle_{\Psi_\varepsilon}
\ge -(N-2)\left(C+\frac{\varepsilon}{\eta}\right).
\]
In particular, for \(\varepsilon\le\eta\) this is (186), with a changed constant. This is a sufficient condition, not a proof of the required energy regularity.

#### A single charge increment and connected-cluster route

It is enough to compare the two spectral bottoms at charges \(2\) and \(3\). For the same particle numbers and source mass, write
\[
H_M(3)=H_M(2)+U,\qquad E_M(q)=\inf\sigma H_M(q),
\]
with \(U=V_{0p}-V_{0e}\) the total source interaction. If
\[
E_M(3)\ge E_M(2)-C_m
\tag{316}
\]
uniformly in \(M\), then testing \(H_M(3)\) in any \(\varepsilon\)-minimizer of \(H_M(2)\) gives
\[
E_M(3)\le E_M(2)+\varepsilon+\langle U\rangle_{\Psi_\varepsilon},
\qquad
\langle U\rangle_{\Psi_\varepsilon}\ge-C_m-\varepsilon.
\tag{317}
\]
For \(\varepsilon\le1\), multiplication by \(M=N-2\) proves (186), with a changed constant. This requires neither differentiability of \(E_M(q)\) nor a bound for a continuum of charge increments. It is a sufficient reduction; (316) itself remains open.

A possible proof is to expand only the energy contribution connected to the inserted defect, subtracting the host ground energy before estimating. Let \(H_{\rm host}\) have ground energy \(E_{\rm host}\) and a specified normalized ground state \(\Omega_{\rm host}\), and let \(W_\tau\) be the interaction with a localized neutral defect \(\tau\). The desired connected-response estimate has the form
\[
E_{\rm host+\tau}-E_{\rm host}
-\langle\Omega_{\rm host},W_\tau\Omega_{\rm host}\rangle
\ge-C\left(\sum_j|E_j|^2
+\sum_{a<b}|R_a-R_b|^{-6}\right),
\tag{318}
\]
where \(E_j\) is the field of the defect at the neutral-block centers. The linear term is the permanent response and must be retained; in degenerate ground spaces one must specify the ground-state density matrix or the appropriate one-sided spectral derivative. The right side suggests a connected cluster expansion relative to the *interacting* host bottom, not a sum of independent host--host pair corrections. Such an expansion would have to control all excitation, charge-transfer, and exchange channels uniformly in \(M\). No proof of (318) for the mobile Coulomb host is known here.

#### A proton-packet bridge and its local-density remainder

There is a different reduction using the uniform proton-insertion estimate from Article II. It replaces the connected-host response target by one local expectation near the charge-three source. The comparison below is exact, but the resulting local estimate is not established.

Fix \(m\ge m_p\). Let \(E_M^{(2)}\) be the bottom with source charge \(2\), source mass \(m\), \(M\) mobile protons, and \(N=M+2\) electrons. Let \(E_M^{(3)}\) have the same particle counts and source mass, but source charge \(3\). Let \(E_{M,\mathrm{split}}^{(2+1)}\) be the bottom after replacing the charge-three source by a charge-two source of mass \(m\) and one additional mobile proton of mass \(m_p\), leaving the electrons unchanged. This split system has net charge \(+1\). Article II's arbitrary-net-charge proton-insertion estimate (11), applied to the neutral charge-two system, gives
\[
E_{M,\mathrm{split}}^{(2+1)}
\ge E_M^{(2)}-C_{\rm p}(m),
\tag{326}
\]
with \(C_{\rm p}(m)\) independent of \(M\). Its mass hypotheses hold because the pre-existing source has mass \(m\ge m_p\), and \(m\) is fixed.

Choose a normalized radial packet \(g_a(z)=a^{-3/2}g(z/a)\), supported in \(|z|\le a\), and write \(\rho_a=|g_a|^2\),
\[
u_a(r)=(\rho_a*|\cdot|^{-1})(r),\qquad
w_a(r)=r^{-1}-u_a(r).
\]
Newton's theorem gives \(w_a\ge0\), supported in \([0,a]\). For a normalized \(\varepsilon\)-minimizer \(\Psi_\varepsilon\) of the charge-three system, use \(\Psi_\varepsilon(X,R_0)g_a(z-R_0)\) as a trial state for the split system. Here \(R_0\) is the source coordinate, \(X\) collects the original proton and electron coordinates, and \(z\) is the new proton coordinate. Because \(g_a\) is real and radial, the cross term in the source kinetic energy vanishes:
\[
\left\langle T_{R_0}\right\rangle_{\Psi_\varepsilon g_a}
=\left\langle T_{R_0}\right\rangle_{\Psi_\varepsilon}
+\frac{\|\nabla g\|_2^2}{2ma^2},
\qquad
\left\langle T_z\right\rangle_{\Psi_\varepsilon g_a}
=\frac{\|\nabla g\|_2^2}{2m_pa^2}.
\]
The averaged Coulomb difference is the electronic short-range loss minus the corresponding proton short-range repulsion reduction, plus the charge-two-source/new-proton repulsion \(2u_a(0)\). Thus, with
\[
\mathcal Q_{M,a}[\Psi]
=\left\langle\sum_{i=1}^{M+2}w_a(|x_i-R_0|)\right\rangle_\Psi,
\]
the variational principle and \(w_a\ge0\) give
\[
\begin{aligned}
E_{M,\mathrm{split}}^{(2+1)}
\le{}&E_M^{(3)}+\varepsilon
+\frac{\|\nabla g\|_2^2}{2a^2}
\left(\frac1m+\frac1{m_p}\right)
+2u_a(0)+\mathcal Q_{M,a}[\Psi_\varepsilon].
\end{aligned}
\tag{327}
\]
In particular, no proton-position or source-position derivative has been discarded; the source packet-gradient cost is the \(1/m\) term.

Define the best near-minimizer local moment
\[
q_{M,a}(\varepsilon)=
\inf\left\{\mathcal Q_{M,a}[\Psi]:
\|\Psi\|=1,\ 
\langle\Psi,H_M(3)\Psi\rangle\le E_M^{(3)}+\varepsilon\right\}.
\]
Combining (326) and (327), and then taking \(\varepsilon\downarrow0\) for each fixed \(M\), shows that a uniform estimate
\[
\sup_M\ \limsup_{\varepsilon\downarrow0}
q_{M,a}(\varepsilon)\le C_{\rm loc}(m,a)
\tag{328}
\]
at one fixed packet scale \(a>0\) would imply
\[
E_M^{(3)}\ge E_M^{(2)}
-C_{\rm p}(m)
-\frac{\|\nabla g\|_2^2}{2a^2}\left(\frac1m+\frac1{m_p}\right)
-2u_a(0)-C_{\rm loc}(m,a),
\]
uniformly in \(M\). This is (316), and hence (186). A sufficient stronger hypothesis for (328) is a uniform bound \(\rho_M^{\rm rel}(r)\le C\) on the source-relative electronic density for \(|r|\le a\): since \(w_a(r)\le r^{-1}\mathbf1_{\{r\le a\}}\), it yields \(\mathcal Q_{M,a}\le2\pi C a^2\).

The local estimate (328) is not proved here. Global stability and the extensive kinetic estimate (180) only give bounds growing with \(M\); conditioning on the mobile nuclear coordinates does not make the electronic sections ground states of their fixed-nuclei Hamiltonians. Thus this route sharpens the remaining task to a localized electron-density estimate, but does not yet close (316) or (186). The argument as stated covers \(m\ge m_p\); lighter source masses require a corresponding extension of the proton-insertion input.

The standard Lieb--Thirring estimate quantifies the remaining loss. On each fixed-nuclei electronic section, Hölder and Lieb--Thirring give
\[
\int w_a(|x-R_0|)\rho_e(x)\,dx
\le \|w_a\|_{5/2}(t_e/K)^{3/5}
\le C a^{1/5}t_e^{3/5},
\]
since \(\|w_a\|_{5/2}\le C a^{1/5}\). Averaging the sections and using Jensen, followed by the charge-three stability bound \(\langle T_e\rangle_{\Psi_\varepsilon}\le C_mN\), yields only
\[
\mathcal Q_{M,a}[\Psi_\varepsilon]
\le C_m a^{1/5}N^{3/5}.
\]
Substitution into (327) and optimization at \(a\asymp N^{-3/11}\) gives a charge-step loss \(O_m(N^{6/11})\): the electronic smearing and packet kinetic terms are both of that order, while \(u_a(0)=O(a^{-1})=O(N^{3/11})\). Thus the packet route recovers a subextensive comparison but still misses the \(O(1)\) bound needed for (186). Keeping \(a\) fixed would require precisely the unproved uniform local moment (328).

The geometric inputs for a separated-block implementation are already available. If the centers have minimum separation \(d\), the dipole matrix from (31) obeys
\[
\|\mathbb T\|_{\ell^2\to\ell^2}\le Cd^{-3},
\qquad
\|\mathbb T\|_{\rm HS}^2\le CMd^{-6}.
\tag{319}
\]
The first bound is the operator-norm packing estimate; for the second, each block satisfies
\(\sum_{b\ne a}|R_a-R_b|^{-6}\le Cd^{-6}\), by counting \(O(k^2)\) centers in the \(k\)-th annulus and summing \(k^2k^{-6}\). Summing over \(a\) proves the Hilbert--Schmidt estimate. The operator bound, rather than the absolute row sum of the \(R^{-3}\) kernel, retains the angular cancellation essential in three dimensions.

For a neutral defect supported in \(B_L\), separated centers with \(|c_j|\ge R_0\ge2L+d\) satisfy the square-summed field estimate (314). For neutral blocks supported in \(B_a(c_j)\), under the stronger support gap stated before (315), the sum of exact-Coulomb multipole remainders is bounded by (315). Thus the field and non-dipole terms are summable independently of the number of blocks. The host-pair term in (318) is not itself uniform in \(M\); in a geometry with minimum separation \(L_*\) sufficiently large, it can instead be absorbed by the available interface penalty using (293). This conditional route does not control the permanent term, the transition collar, close centers, or the validity of (318); those are separate requirements.

For the near centers, one can attempt a cluster decomposition and keep their full Coulomb Hamiltonians instead of using multipoles. The hard-core estimate (274) is established only for the charge-two source, a specified hard localization, and the stated allocation of \(U_{pp}\). Extending it uniformly to source charge \(q\in[2,3]\), adding the actual IMS collar cost, and showing that each proton--proton interaction is assigned exactly once are additional steps, not consequences of (274). The packing bounds (293)--(294) can absorb a van der Waals \(R^{-6}\) remainder and certain ion--neutral \(R^{-4}\) terms if a uniform quantum remainder of that form is proved. They do not prove that cluster expansion.

There is a tempting ionization reformulation, but the stated dissociation inequalities alone do not prove it. Write \(E_M(q,n;m)\) for the bottom with central charge \(q\), source mass \(m\), and \(n\) electrons, and let \(A_M\) be the neutral hydrogen-host bottom. Cluster trials give upper bounds
\[
E_M(2,M+2;m)\le A_M+E_{\rm He}(m),\qquad
E_M(3,M+3;m)\le A_M+E_{\rm Li}(m).
\tag{320}
\]
If \(I_M^{(3)}=E_M(3,M+2;m)-E_M(3,M+3;m)\le C_m\), these upper bounds do not give a lower bound on \(E_M(3,M+2;m)-E_M(2,M+2;m)\): the second inequality in (320) bounds the neutral charge-three energy from above, whereas the required comparison needs a lower bound. For example, the conclusion would follow if one additionally proved
\[
E_M(3,M+3;m)\ge A_M+E_{\rm Li}(m)-C_m^{\rm bind}
\tag{321}
\]
uniformly, since then the ionization bound gives
\(E_M(3,M+2;m)\ge A_M+E_{\rm Li}(m)-C_m^{\rm bind}-C_m\), which can be compared with the first inequality in (320). But (321) is itself a uniform binding-energy comparison and is not supplied by the cluster upper trial. A uniform molecular first-ionization estimate alone therefore does not close (316) through this argument.

One-electron deletion and the virial theorem provide another concrete, but still open, target. Consider a neutral molecule with a mobile center of charge \(+3\), \(M\) protons, and \(N=M+3\) electrons. Let \(V_{pe}\) denote the proton--electron attraction excluding the charge-three center; set \(V_{pp}=\sum_{a<b}|R_a-R_b|^{-1}\), \(V_{0p}=\sum_a|R_0-R_a|^{-1}\), and \(V_{0e}=\sum_i|R_0-x_i|^{-1}\). Deleting one electron uniformly from a normalized \(N\)-electron ground state leaves an admissible \((N-1)\)-electron density matrix. Each one-electron term survives with probability \((N-1)/N\), each electron pair with probability \((N-2)/N\), so the variational principle gives
\[
I_M^{(3)}
\le\frac1N\left\langle
V_{pe}+3V_{0e}-T_e-2V_{ee}
\right\rangle.
\tag{322}
\]
If the ground state is a bound eigenstate in the virial domain, Coulomb dilation gives
\[
2(T_e+T_p+T_0)+V_{pp}+V_{ee}-V_{pe}
+3V_{0p}-3V_{0e}=0.
\tag{323}
\]
Substitution into (322) yields
\[
I_M^{(3)}
\le\frac1N\left\langle
V_{pp}+3V_{0p}-V_{ee}
+T_e+2T_p+2T_0
\right\rangle.
\tag{324}
\]
Stability and a dissociative \(O(N)\) upper bound control the total energy and, by (323), the kinetic expectation by \(O(N)\). To deduce a uniform ionization bound from (324), however, one still needs
\[
\langle V_{pp}+3V_{0p}-V_{ee}\rangle\le C_mN.
\tag{325}
\]
The positive nuclear repulsion cannot be discarded separately, and ordinary stability controls a signed total combination, not (325) by itself. Thus (325) is a precise open electrostatic estimate, not a consequence already proved by the virial identity.

The global core/tail balance gives a separate scale diagnostic. Let \(I_M(R)\) denote the resulting upper bound for the core-plus-tail contribution to \(\langle V_{0e}-V_{0p}\rangle\) at cutoff \(R\). Suppose the estimates available for the states in question are
\[
I_M(R)\le C_1N^{3/5}R^{1/5}
+C_2N^{1/2}R^{-1/2}.
\]
Here the first term follows from Lieb--Thirring and \(T_e\le CN\), and the second from Coulomb duality with a radial mean-field energy bounded by \(CN\). Balancing the two terms gives \(R=N^{-1/7}\), and hence \(I_M(R)\le C N^{4/7}\). The balance is rigorous conditional on those two global \(O(N)\) inputs, but does not yield a uniform bound. In particular, the radial field-energy input must be established for the same ensemble and regularization; it is not supplied merely by the algebraic charge interpolation above.

A possible local test is an inverse-square perturbation. Let \(0\le\chi_R\le1\) be supported near the source at \(R_0\) and set
\[
S_R=\sum_{i=1}^{N}\frac{\chi_R(x_i-R_0)}{|x_i-R_0|^2}.
\]
Applying the three-dimensional Hardy inequality centered at \(R_0\) in each electronic coordinate gives, as quadratic forms,
\[
S_R\le4\sum_i\|\nabla_{x_i}\Psi\|_2^2=8T_e[\Psi],
\qquad T_e[\Psi]=\frac12\sum_i\|\nabla_{x_i}\Psi\|_2^2.
\]
Thus \(-\lambda S_R\) has relative form bound at most \(8\lambda\) with respect to \(T_e\); if the coefficient of \(T_e\) in the Hamiltonian is one, \(0<\lambda<1/8\) leaves positive electronic kinetic energy before the remaining Coulomb terms are controlled. This prevents a local inverse-square term from overwhelming the kinetic form, but alone gives no \(M\)-uniform energy shift: an extensive bound on \(T_e\) still permits an extensive perturbation expectation.

For a cutoff \(0\le\zeta_R\le1\) equal to one near the source, the exact split
\[
U=U_{\rm core}+U_{\rm ext},\qquad
U_{\rm core}=\sum_a\frac{\zeta_R(R_a-R_0)}{|R_a-R_0|}
-\sum_i\frac{\zeta_R(x_i-R_0)}{|x_i-R_0|},\qquad
U_{\rm ext}=U-U_{\rm core},
\]
keeps the positive proton contribution in the core. The inverse-square estimate addresses only the singular electronic part; the exterior response and its coupling to mobile protons still require an independent argument.

There is a useful exact geometric identity for the proposed Voronoi contribution. For distinct nuclear centers \(\mathbf R_j\) with charges \(Z_j>0\), write \(v_j(x)=Z_j/|x-\mathbf R_j|\), \(W_{\mathbf R}=\max_jv_j\), and let \(\Sigma_{jk}\) denote the regular interface where \(v_j=v_k=W_{\mathbf R}\). Define the positive interface measure
\[
d\nu_{\mathbf R}
=\frac1{4\pi}\sum_{j<k}
|\nabla v_j-\nabla v_k|\,dS\big|_{\Sigma_{jk}}.
\]
Away from the nuclei and lower-dimensional interface junctions, integration by parts on the cells where each \(v_j\) is maximal gives
\[
\Delta W_{\mathbf R}\big|_{\rm interfaces}=4\pi\nu_{\mathbf R},
\qquad
\frac12\int W_{\mathbf R}\,d\nu_{\mathbf R}
=\frac1{8\pi}\sum_{j<k}\int_{\Sigma_{jk}}
v_j|\nabla v_j-\nabla v_k|\,dS\ge0.
\]
The identities and measures needed for the pointwise electrostatic decomposition are now specified in (246)--(255). They do not prove a joint stability estimate such as
\[
\mathbb E_{\Psi_M}\!\left[D(\eta,\eta)+cT_e+S\right]\le CN.
\]
In terms of the shell measure \(\eta=\mu_e-\nu\) defined in (254), this candidate would require a uniform bound on the expected positive quantities \(D(\eta,\eta)\), \(T_e\), and \(S\). No such estimate is asserted: the geometric lower bound on \(S\) and the residual identity do not control the required upper expectation or the localized kinetic and exchange terms. Nor does positivity alone show that the interface term controls the one-center energy slope.

The normalization in this conclusion is essential. In (152) and (184), \(V_{0p}\) and \(V_{0e}\) are total source interactions, so \(U=V_{0p}-V_{0e}\) is a sum. If \(v_p=M^{-1}\langle V_{0p}\rangle\) and \(v_e=N^{-1}\langle V_{0e}\rangle\) are the corresponding per-particle means, particle symmetry gives
\[
\langle U\rangle=Mv_p-Nv_e,\qquad
M(v_p-v_e)=\langle U\rangle+2v_e.
\]
The latter is an estimate on \(M\) times a difference of per-particle means; it is not the target \(M\langle U\rangle\) in (186). Thus the charge comparison, even combined with the nonnegativity \(v_e\ge0\), cannot be converted into (186) by switching between total interactions and per-particle expectations.

The full smoothed field energy is not itself a plausible uniform target: its charge self-energies contain a term of order \(N/h\) at fixed smoothing length \(h\), even for widely separated neutral fragments, and the point-to-smoothed pair corrections have mixed signs. Any field-based completion must be relative to the neutral host or subtract fragment self-energies with controlled boundary errors. In particular, positivity of the full field energy does not prove (186).

For the smoothing calculation, let \(\nu=2\delta_{R_0}+\sum_a\delta_{R_a}-\sum_i\delta_{x_i}\), let \(\nu_h=\sigma_h*\nu\), use the radial Coulomb kernel \(K_h=v*\sigma_h*\sigma_h\) from (66), and write \(D(\nu_h)=\frac12\|\nu_h\|_C^2\). For each pair type, let \(\mathcal E_{ab,h}\) be the sum of \(v-K_h\) over those pairs, with \(0\) denoting the source position and without including its charge factor \(2\). Set
\[
A_h=\mathcal E_{pe,h}+2\mathcal E_{0e,h},\qquad
R_h=\mathcal E_{pp,h}+\mathcal E_{ee,h}+2\mathcal E_{0p,h},\qquad
S_h=\frac{M+N+4}{2}K_h(0).
\]
Expanding the field energy, including all point-charge self-energies, gives
\[
D(\nu_h)=V_{\rm phys}+A_h-R_h+S_h,\qquad
\langle D(\nu_h)\rangle_{\Psi_\varepsilon}
\le\varepsilon+\langle A_h-R_h\rangle_{\Psi_\varepsilon}+S_h.
\tag{188}
\]
The second relation uses \(\langle V_{\rm phys}\rangle_{\Psi_\varepsilon}\le\varepsilon\). A uniform upper bound on the full field obtained from this identity would require \(\langle A_h-R_h\rangle_{\Psi_\varepsilon}\le C-S_h\), not merely an extensive upper bound on that difference. Such a bound on the full field is not expected for many separated neutral fragments.

A joint fermionic stability estimate and Hardy's inequality do give useful extensive controls:
\[
V_{pe}-V_{pp}-V_{ee}\le T_e+CN,
\qquad
2V_{0e}\le\eta T_e+C_\eta N
\quad(\eta>0).
\tag{189}
\]
They do not, by themselves, bound the smoothing-error combination needed to cancel the extensive field self-energy. To see the remaining term explicitly, define
\[
K_{pp,h}=\sum_{a<b}K_h(R_a-R_b),\qquad
K_{ee,h}=\sum_{i<j}K_h(x_i-x_j).
\]
For the pair errors \(\mathcal E_{pp,h}=V_{pp}-K_{pp,h}\) and \(\mathcal E_{ee,h}=V_{ee}-K_{ee,h}\), Newton's theorem gives \(0\le\mathcal E_{ab,h}\le V_{ab}\), but
\[
\begin{aligned}
A_h-R_h
&\le (V_{pe}-V_{pp}-V_{ee})+2V_{0e}
+K_{pp,h}+K_{ee,h}\\
&\le (1+\eta)T_e+C_\eta N+K_{pp,h}+K_{ee,h}.
\end{aligned}
\tag{190}
\]
The last two positive sums have no established \(O(N)\) bound under the stated assumptions. In particular, replacing \(-\mathcal E_{pp,h}-\mathcal E_{ee,h}\) by \(-V_{pp}-V_{ee}\) has the wrong direction: \(-\mathcal E_{pp,h}=-V_{pp}+K_{pp,h}\), and likewise for the electron pairs. Thus the claimed \(O(N)\) estimate of \(A_h-R_h\) does not follow from the displayed stability and Hardy bounds; a relative estimate controlling these smoothed pair terms and the fragment-boundary contributions is still required.

### Further conditional response and collar estimates

The gap-and-covariance argument has a general finite-dimensional form. Let \(H_N(s)=H_N(0)+sW_N\), \(W_N=\sum_j\mathbf E_j\cdot\mathbf d_j\), have a simple ground state \(\Omega_N(s)\), ground energy \(E_N(s)\), and a uniform gap
\[
H_N(s)-E_N(s)\ge\Delta\bigl(1-|\Omega_N(s)\rangle\langle\Omega_N(s)|\bigr),
\qquad 0\le s\le1.
\]
Let \(\mathsf C_N(s)\) be the real symmetrized covariance matrix of the centered Hermitian dipole components, and assume \(\sup_{N,s}\|\mathsf C_N(s)\|_{\ell^2\to\ell^2}\le C_{\rm cov}\). The spectral representation of the susceptibility and the gap imply
\[
\chi_N(s;\mathbf E)
:=2\langle W_N^\circ\Omega_N(s),(H_N(s)-E_N(s))_\perp^{-1}W_N^\circ\Omega_N(s)\rangle
\le\frac{2C_{\rm cov}}{\Delta}\sum_j|\mathbf E_j|^2.
\tag{155}
\]
Since \(E_N''(s)=-\chi_N(s;\mathbf E)\), integration along the path gives the all-orders, but conditional, centered response bound
\[
E_N(1)-E_N(0)-E_N'(0)
\ge-\frac{C_{\rm cov}}{\Delta}\sum_j|\mathbf E_j|^2.
\tag{156}
\]
An absolute block-row covariance sum is a sufficient condition for the matrix norm hypothesis, by the block Schur test. The uniform covariance bound itself is not established for a three-dimensional interacting Coulomb host; the Ising example above shows it cannot be inferred merely from isolated-block gaps.

There is a separate way to pay a permanent field in an exactly inversion-symmetric sector, without assuming that block dipoles belong to \(\ell^2\). Let \(\tau\) be a finite real neutral charge measure supported in \(B_L\), and decompose it into even and odd parts under \(x\mapsto-x\). Let neutral block charge measures \(\eta_j\) satisfy \(\operatorname{supp}\eta_j\subset B_a(c_j)\), \(\|\eta_j\|_{\rm TV}\le Z_*\), \(|c_j|\ge R_*\ge2(L+a)\), and \(|c_i-c_j|\ge d\). Assume the whole host Hamiltonian and center geometry are invariant under global inversion and its ground state is simple. The odd part of \(V_\tau\) has zero expectation by parity. The even part has zero charge and dipole, so its field decays as \(M_2(\tau_{\rm e})|x|^{-4}\), where \(M_2(\tau_{\rm e})=\int|x|^2\,d|\tau_{\rm e}|(x)\). Neutrality of each block removes the constant potential at its center. Packing the separated centers then gives
\[
\left|\langle\Omega_N,W_\tau\Omega_N\rangle\right|
\le C Z_*aM_2(\tau_{\rm e})
\left(R_*^{-4}+d^{-3}R_*^{-1}\right),
\qquad
W_\tau=\sum_j\int V_\tau(x)\,d\eta_j(x).
\tag{157}
\]
For fixed centers this requires the entire arrangement to be inversion symmetric; arbitrary fixed-center sectors need not satisfy it. The estimate controls the permanent expectation of this particular neutral-defect field, not the connected susceptibility, charged sectors, or collar. It can replace an \(\ell^2\) permanent-dipole hypothesis in this symmetric class, not in the general mobile problem.

Two further extensions hold within restricted block models. For the independent, internally Dirichlet-confined mobile hydrogen fragments of (119)--(124), neutrality of the external defect is unnecessary: (122) gives \(K_\tau(C)\le CaZ_\tau|C|^{-2}\). Choose \(R_*\) large enough that \(K_\tau(C)\le\Delta_*/2\) for all allowed centers. The same one-atom gap estimate and three-dimensional packing give
\[
H_{\rm ind}+\sum_jW_\tau(C_j,r_j)-E_{\rm ind}
\ge\frac{\Delta_*}{4}\sum_jQ_j
-\frac{Ca^2Z_\tau^2}{\Delta_*}
\left(R_*^{-4}+d^{-3}R_*^{-1}\right).
\tag{158}
\]
This is uniform in atom number, masses, and entangled states, but omits interatomic interactions and confinement removal.

For the fixed-center, finite-dimensional, neutral-block chain with exact interblock Coulomb interaction in Section 5.5, the external measure \(\tau\) need not be neutral either. Block neutrality gives \(\|W_j\|\le C Z_*aZ_\tau|c_j|^{-2}\). In one dimension, \(\sum_j|c_j|^{-2}\le C(R_*^{-2}+(dR_*)^{-1})\) and \(\sum_j|c_j|^{-4}\le C(R_*^{-4}+(dR_*^3)^{-1})\). Taking \(R_*\) large enough that \(\sum_j\|W_j\|\le g/8\) preserves the path gap. The same correlation estimate as in the neutral case controls the centered response; the uncentered linear term is bounded by \(\|W_\tau\|\). Hence
\[
\begin{aligned}
E_N(1)-E_N(0)\ge{}&
-C Z_*aZ_\tau\left(R_*^{-2}+\frac1{dR_*}\right)\\
&-\frac{C Z_*^2a^2Z_\tau^2}{g}
\left(R_*^{-4}+\frac1{dR_*^3}\right).
\end{aligned}
\tag{159}
\]
This is conditional on the same stability and correlation inputs as Section 5.5 and does not cover three-dimensional or mobile hosts.

The local core--collar calculation can also be stated conditionally without conflating it with the open exterior problem. Let \(K_h=v*\sigma_h*\sigma_h\), \(D_h=v-K_h\), and \(X_C=\|\sigma_h*\mu_C\|_C^2\) for the collar charge. Suppose, for some \(0<\alpha<1\), the collar-only short-range form satisfies
\[
\alpha T_C+\sum_{\substack{a<b\\a,b\in C}}z_az_bD_h(x_a-x_b)
\ge-C_hN_C,
\tag{160}
\]
and the short-range core--collar attraction, when the localized core contains the source and at most two electrons, is bounded below by \(-\varepsilon T_C-C_{\varepsilon,h}N_C\). The Coulomb decomposition gives the collar self-field term \(\tfrac12X_C-O(N_C)\). For the core measure \(\mu_A\), \(\|\mu_A\|_{\rm TV}\le4\), hence \(X_A=\|\sigma_h*\mu_A\|_C^2\le K_*:=16K_h(0)\). Coulomb Cauchy--Schwarz and Young's inequality bound the smoothed cross term below by \(-\tfrac14X_C-K_*\). Choosing \(\varepsilon\) small enough to absorb the local kinetic cost yields
\[
H_C+W_{AC}\ge\frac14X_C-K_*-C_h'N_C.
\tag{161}
\]
If the unconfined collar bottom \(E_C\le0\), the same lower bound holds with \(H_C\) replaced by \(H_C-E_C\). Together with the IMS estimate following (110), this pays local core--collar field and localization costs under (160) and the stated finite-core hypothesis. It omits the collar--far-exterior coupling and does not prove (79) for the full system.

The center-sampling estimate (191) gives a conditional way to pay the dipole part of this remaining coupling. Let
\[
W_C=-\sum_{j,\alpha}\mathcal E_C(c_j)_\alpha d_{j,\alpha},
\qquad H_F(s)=H_F+sW_C,\qquad E_F(s)=\inf\sigma H_F(s).
\]
Assume the ground state \(\Omega_s\) is simple and remains an isolated differentiable eigenstate for \(0\le s\le1\), and assume the path-uniform response criterion
\[
\sum_{j,\alpha}|\langle d_{j,\alpha}\Omega_s,\eta\rangle|^2
\le C_{\rm resp}
\langle\eta,(H_F(s)-E_F(s))\eta\rangle,
\qquad \eta\perp\Omega_s,\quad 0\le s\le1.
\tag{192}
\]
This is the path version of (148), not a consequence of isolated block gaps. The spectral formula for \(E_F''(s)\), duality of the resolvent form, and integration along the path then imply
\[
E_F(1)-E_F(0)-E_F'(0)
\ge-C_{\rm resp}\sum_j|\mathcal E_C(c_j)|^2
\ge-81C_{\rm resp}d^{-3}X_C.
\tag{193}
\]
Combining this with (161), if the block coupling is indeed dipolar, the support/separation assumptions of (191) hold, (160)--(161) apply, and \(d^3\ge648C_{\rm resp}\), gives
\[
H_C+W_{AC}+E_F(1)-E_F(0)-E_F'(0)
\ge\frac18X_C-K_*-C_h'N_C.
\tag{194}
\]
Thus the geometric collar-to-center estimate is proved, and the centered dipole response cost is absorbed conditionally. The permanent linear term \(E_F'(0)=\langle\Omega_0,W_C\Omega_0\rangle\) must still be controlled separately. The response hypothesis (192), its validity for the interacting mobile Coulomb host, and the transfer from the dipole coupling to exact Coulomb interactions (including charge transfer, exchange, and multipole remainders) remain open.

### Parity audit and first-order connected response

The inversion cancellation used for a permanent field has a sector-level formulation, but it requires a fixed external source and a reference invariant under simultaneous inversion of its exterior coordinates. Let \(U\) denote that unitary, let \(H_{\rm ref}\) commute with \(U\), and let \(W_{\tau_{\rm o}}\) be the field of a fixed odd charge distribution. Then \(UW_{\tau_{\rm o}}U=-W_{\tau_{\rm o}}\). If the reference ground state is simple, it has definite parity and
\[
\langle\Omega,W_{\tau_{\rm o}}\Omega\rangle=0.
\]
The cancellation also holds in a localized vector \(\Theta_A\Omega\) whenever the localization operator is radial and hence commutes with \(U\); this applies to radial electronic cuts such as (106). A sector selecting labeled centers \(c_j\) is not covered unless inversion maps that sector to itself. For a degenerate ground space with projection \(P_0\), parity alone does not exclude a linear splitting between opposite-parity ground states; the sufficient first-order condition is
\[
P_0W_{\tau_{\rm o}}P_0=0.
\tag{162}
\]
An inversion-invariant density matrix has zero odd-field expectation, but that trace identity alone does not determine the one-sided derivative of the spectral bottom in a degenerate space. Finally, if the defect is also dynamic, simultaneous inversion of defect and host leaves their Coulomb interaction invariant rather than odd. Thus this argument cancels the permanent field of a frozen odd source against a symmetric reference; it does not cancel the interaction of two mobile subsystems or the connected response.

There is a finite-order result for the dipolar block model that uses the operator norm in (31) without taking absolute values of its entries. Let the local spaces be finite-dimensional, let each \(h_j\) have a simple ground vector \(\phi_j\) at energy \(e_j\), and assume
\[
h_j-e_j\ge g(1-P_j),\qquad P_jd_j^\alpha P_j=0,\qquad
\sup_{j,\alpha}\|d_j^\alpha\|\le D.
\]
For \(H_N(s)=\sum_jh_j+s\sum_{i<j,\alpha,\beta}d_i^\alpha(T_{ij})_{\alpha\beta}d_j^\beta\), define
\[
\mathsf C_{ij}^{\mu\nu}(s)
=\frac12\langle\{\delta d_i^\mu,\delta d_j^\nu\}\rangle_s,
\qquad
\delta d_j^\alpha=d_j^\alpha-\langle d_j^\alpha\rangle_s.
\]
At \(s=0\), different blocks are independent. For \(i\ne j\), first-order perturbation theory gives
\[
\left.\frac{d}{ds}\mathsf C_{ij}^{\mu\nu}(s)\right|_{s=0}
=-2\operatorname{Re}\sum_{\alpha,\beta}(T_{ij})_{\alpha\beta}
\int_0^\infty A_i^{\mu\alpha}(t)A_j^{\nu\beta}(t)\,dt,
\tag{163}
\]
where
\[
A_j^{\mu\alpha}(t)=
\langle\phi_j,d_j^\mu e^{-t(h_j-e_j)}(1-P_j)d_j^\alpha\phi_j\rangle.
\]
Only the direct \(i\)--\(j\) interaction survives: all other first-order terms contain a zero ground-state dipole expectation. The imaginary-time resolvent representation factors the pair response into local \(3\times3\) matrices. Since \(\|A_j(t)\|_{\rm op}\le3D^2e^{-gt}\), (31) yields
\[
\|\mathsf C_N'(0)\|_{\ell^2\to\ell^2}
\le \frac{9D^4}{g}\|\mathbb T\|_{\ell^2\to\ell^2}
\le C\frac{D^4}{g\,d^3},
\tag{164}
\]
with \(C\) independent of \(N\) and of the arrangement beyond its minimum separation. The diagonal covariance blocks have zero first derivative at \(s=0\).

For each fixed finite \(N\), the covariance has a local analytic expansion \(\mathsf C_N(s)=\mathsf C_N(0)+s\mathsf C_N'(0)+O_N(s^2)\). The coefficient in \(O_N(s^2)\), and the interval on which this expansion is controlled, may depend on \(N\); (164) therefore proves neither a uniform finite-\(s\) covariance bound nor the susceptibility target (A). A second-order term that has genuinely reduced to a serial matrix composition inherits \(\|\mathbb T^2\|\le C^2d^{-6}\), but this does not establish that every connected second-order contraction for general finite-dimensional blocks has that form. The two-level specialization below does close its complete second-order coefficient. The reaggregated higher-order series and a uniform interacting three-dimensional response remain open.

### A two-level dipolar model: exact covariance coefficients through third order

Let \(\Lambda\subset\mathbb R^3\) be finite, with \(|c_i-c_j|\ge d>0\), and fix a unit vector \(u\). On each site take
\[
h_i=g n_i,\qquad n_i=|1\rangle_i\langle1|,\qquad d_i=a\sigma_i^x,
\]
and set
\[
H_\Lambda(s)=g\sum_i n_i+s\sum_{i<j}J_{ij}\sigma_i^x\sigma_j^x,
\qquad
J_{ij}=a^2\frac{1-3(\widehat r_{ij}\cdot u)^2}{|r_{ij}|^3},
\quad r_{ij}=c_i-c_j.
\]
Let \(A\) be the real symmetric matrix with \(A_{ij}=J_{ij}\) for \(i\ne j\) and \(A_{ii}=0\). The unperturbed ground state is \(\Omega_0=|0\rangle^{\otimes|\Lambda|}\). Its continuation is simple and analytic in a neighborhood of \(s=0\) for each finite \(\Lambda\); the size of that neighborhood is not asserted to be uniform. The symmetry \(\prod_i\sigma_i^z\) makes \(\langle\sigma_i^x\rangle_s=0\) on this branch.

Write \(|ij\rangle\) for the state with precisely sites \(i,j\) excited. Intermediate normalization gives
\[
\Omega_1=-\frac1{2g}\sum_{p<q}J_{pq}|pq\rangle.
\]
The pair-excitation component of \(\Omega_2=RVRV\Omega_0\), with \(R=QH_0^{-1}Q\), is
\[
\langle ij|\Omega_2\rangle
=\frac1{2g^2}\sum_{k\ne i,j}J_{ik}J_{kj}.
\]
Indeed, for each \(k\), the two ordered applications of \(V_{ik}\) and \(V_{kj}\) each contribute \(J_{ik}J_{kj}/(4g^2)\). This factor is important: using \(1/(4g^2)\) for their sum would omit one ordering.
The other components of \(\Omega_2\) have four excitations and do not contribute to the second-order expectation of \(\sigma_i^x\sigma_j^x\). The two contributions that do survive are
\[
\langle\Omega_1,\sigma_i^x\sigma_j^x\Omega_1\rangle
=\frac1{2g^2}\sum_{k\ne i,j}J_{ik}J_{kj},
\qquad
2\operatorname{Re}\langle\Omega_0,\sigma_i^x\sigma_j^x\Omega_2\rangle
=\frac1{g^2}\sum_{k\ne i,j}J_{ik}J_{kj}.
\]
The normalization denominator first changes at order \(s^2\), while the zeroth-order expectation of this observable is zero, so it does not alter this second-order coefficient. Thus, for \(i\ne j\),
\[
C_{ij}(s):=\langle d_id_j\rangle_s
=a^2\left[-\frac{s}{g}A_{ij}
+\frac{3s^2}{2g^2}(A^2)_{ij}\right]+O_\Lambda(s^3).
\tag{165}
\]
This is the complete second-order coefficient for this two-level model, including both the state correction and the two-edge paths. It is not a formula for general finite-dimensional blocks.

The needed square-summability follows directly from packing. In the annulus \(kd\le |c_j-c_i|<(k+1)d\), disjoint balls of radius \(d/2\) show that there are at most \(C(k+1)^2\) centers. Hence
\[
\sup_i\sum_{j\ne i}|c_i-c_j|^{-6}
\le Cd^{-6}\sum_{k\ge1}\frac{(k+1)^2}{k^6}
\le C_{\rm geom}d^{-6},
\qquad
\sup_i\sum_{j\ne i}|A_{ij}|^2
\le C_Ra^4d^{-6}.
\tag{166}
\]
The operator bound \(\|A\|_{\ell^2\to\ell^2}\le C_Ta^2d^{-3}\) follows by compressing the full tensor estimate (31) to the fixed direction \(u\). Since \(A\) is symmetric,
\[
\|e_i^{\mathsf T}A^2\|_2
\le\|A\|_{\ell^2\to\ell^2}\|e_i^{\mathsf T}A\|_2
\le C_T\sqrt{C_R}\,a^4d^{-6}.
\]
Consequently, the second-order coefficient \(C_{ij}^{(2)}=\frac{3a^2}{2g^2}(A^2)_{ij}\) obeys
\[
\sup_i\sum_{j\ne i}|C_{ij}^{(2)}|^2
\le C\frac{a^{12}}{g^4d^{12}},
\qquad
\sup_i\left(\sum_{j\ne i}|C_{ij}^{[2]}(s)|^2\right)^{1/2}
\le C\left(\frac{|s|a^4}{gd^3}+\frac{s^2a^6}{g^2d^6}\right),
\tag{167}
\]
where \(C_{ij}^{[2]}(s)\) denotes the Taylor polynomial in (165), not the full covariance. Both constants are independent of \(\Lambda\), its shape, and the chosen site. The bound controls a Taylor coefficient and the truncated polynomial only; it does not control \(O_\Lambda(s^3)\) uniformly.

For completeness, all finite-volume coefficients can be generated without guessing the graph types. In the excitation basis \(|S\rangle=\prod_{j\in S}\sigma_j^x\Omega_0\), write \(x_S^{(m)}=\langle S,\Omega_m\rangle\) for the intermediate-normalized expansion \(\Omega(s)=\sum_{m\ge0}s^m\Omega_m\), \(E(s)=\sum_{m\ge1}s^mE_m\). For nonempty \(S\), the Schrödinger equation gives the exact recurrence
\[
g|S|x_S^{(m)}
=-\sum_{p<q}J_{pq}x_{S\triangle\{p,q\}}^{(m-1)}
+\sum_{\ell=1}^{m}E_\ell x_S^{(m-\ell)},
\qquad
E_m=\sum_{p<q}J_{pq}x_{\{p,q\}}^{(m-1)},
\tag{168}
\]
with \(x_\varnothing^{(0)}=1\), \(x_S^{(0)}=0\) for nonempty \(S\), and \(x_\varnothing^{(m)}=0\) for \(m\ge1\). Here \(\triangle\) is symmetric difference. The first energy coefficients are
\[
E_2=-\frac1{2g}\sum_{p<q}J_{pq}^2,
\qquad
E_3=\frac{3}{2g^2}\sum_{i<j<k}J_{ij}J_{jk}J_{ki}.
\tag{169}
\]
For \(E_3\), the vacuum equation in (168) reduces the calculation to \(\sum_{p<q}J_{pq}x_{\{p,q\}}^{(2)}\); each triangle contributes through its three possible final edges, giving the factor \(3/(2g^2)\).

The exact finite-volume expectation is
\[
\langle\sigma_i^x\sigma_j^x\rangle_s
=\frac{\sum_{S\subset\Lambda}x_S(s)x_{S\triangle\{i,j\}}(s)}
{\sum_{S\subset\Lambda}x_S(s)^2}.
\tag{170}
\]
In particular, its cubic coefficient is
\[
N_3
=2x_{\{i,j\}}^{(3)}
+2\sum_Sx_S^{(1)}x_{S\triangle\{i,j\}}^{(2)}
-N_1\sum_S\bigl(x_S^{(1)}\bigr)^2,
\qquad N_1=2x_{\{i,j\}}^{(1)}.
\tag{171}
\]
The last term is the normalization correction; because the numerator starts at order \(s\), it is \( -N_1\|\Omega_1\|^2\), not a term involving \(\langle\Omega_1,\Omega_2\rangle\). These identities alone do not control the higher coefficients or the Taylor remainder; the cubic coefficient is bounded after the further cancellation below, while coefficients above cubic and the remainder remain uncontrolled. In particular, no absolute-polymer convergence claim under a row-sum hypothesis is used here. A periodic cubic lattice with a specified Ewald prescription is a possible restricted next model, not a consequence of the arbitrary-center estimates.

A three-site check shows why the cubic coefficient must not be simplified without doing the full normalization algebra. Take \(\Lambda=\{1,2,3\}\), write \(x=J_{12}\), \(y=J_{13}\), \(z=J_{23}\), and use the even-parity basis \((|0\rangle,|12\rangle,|13\rangle,|23\rangle)\). The restricted Hamiltonian is
\[
H_{\rm even}(s)=
\begin{pmatrix}
0&sx&sy&sz\\
sx&2g&sz&sy\\
sy&sz&2g&sx\\
sz&sy&sx&2g
\end{pmatrix}.
\]
Solving its eigenvector equations in intermediate normalization gives
\[
x_{12}(s)=-\frac{s x}{2g}
+\frac{s^2 yz}{2g^2}
+\frac{s^3x(x^2-y^2-z^2)}{8g^3}
+O(s^4),
\]
with the other pair amplitudes obtained by permuting \(x,y,z\). Since
\[
\langle\sigma_1^x\sigma_2^x\rangle_s
=\frac{2x_{12}(s)+2x_{13}(s)x_{23}(s)}
{1+x_{12}(s)^2+x_{13}(s)^2+x_{23}(s)^2},
\]
the connected covariance is
\[
\langle d_1d_2\rangle_s
=a^2\left[
-\frac{s x}{g}
+\frac{3s^2 yz}{2g^2}
+\frac{s^3x(x^2-y^2-z^2)}{2g^3}
\right]+O(s^4).
\]
This finite three-site calculation verifies the factor \(3/2\) in (165), and exhibits third-order terms involving \(xy^2\) and \(xz^2\). Thus a proposed general cubic identity that leaves only a multiple of \(x^3\) after cancellations is false; the recurrence (168) and normalized expression (171), rather than that simplification, are the valid finite-volume formulas. The check itself gives no uniform-in-volume bound; the general coefficient estimate is derived next.

For arbitrary finite \(\Lambda\) and real symmetric \(J\) with zero diagonal, the order-two amplitudes entering the cubic coefficient are, for \(a\ne b\) and four distinct indices \(a,b,c,d\),
\[
x_{\{a,b\}}^{(2)}=\frac{(J^2)_{ab}}{2g^2},
\qquad
x_{\{a,b,c,d\}}^{(2)}
=\frac{J_{ab}J_{cd}+J_{ac}J_{bd}+J_{ad}J_{bc}}{4g^2}.
\]
The first formula sums the two possible edge orderings; the second sums the six transitions grouped into the three pairings. The recurrence then gives a closed formula for the cubic coefficient \(A_{ij}^{(3)}\) of \(\langle X_iX_j\rangle_s\). Define
\[
S_\Lambda=\sum_{p<q}J_{pq}^2,\qquad
P_{ab}=(J^2)_{ab},\qquad
R_{ij}=\sum_{\substack{k<\ell\\k,\ell\notin\{i,j\}}}
J_{k\ell}\bigl(J_{ij}J_{k\ell}+J_{ik}J_{j\ell}+J_{i\ell}J_{jk}\bigr).
\]
Substituting the pair and four-excitation amplitudes into (171) yields
\[
A_{ij}^{(3)}
=\frac1{g^3}\left[
\frac{J_{ij}}2S_\Lambda
-\sum_{k\ne i,j}\bigl(J_{ik}P_{jk}+J_{jk}P_{ik}\bigr)
-\frac12R_{ij}
\right].
\tag{172}
\]
The coefficient of \(R_{ij}\) is \(-1/2\): it receives one \(-1/4\) contribution from the pair-state correction and another \(-1/4\) from the overlap with four-excitation states. The normalization term in (171) supplies the second half of \(J_{ij}S_\Lambda\).

To simplify (172), put
\[
R_i^{(ij)}=\sum_{k\ne i,j}J_{ik}^2,\qquad
R_j^{(ij)}=\sum_{k\ne i,j}J_{jk}^2,\qquad
\Theta_{ij}=\sum_{\substack{k<\ell\\k,\ell\notin\{i,j\}}}
J_{k\ell}(J_{ik}J_{j\ell}+J_{i\ell}J_{jk}).
\]
Directly expanding the matrix products gives
\[
\begin{aligned}
S_\Lambda&=J_{ij}^2+R_i^{(ij)}+R_j^{(ij)}
+\sum_{\substack{k<\ell\\k,\ell\notin\{i,j\}}}J_{k\ell}^2,\\
R_{ij}&=J_{ij}\sum_{\substack{k<\ell\\k,\ell\notin\{i,j\}}}J_{k\ell}^2+\Theta_{ij},\\
\sum_{k\ne i,j}(J_{ik}P_{jk}+J_{jk}P_{ik})
&=J_{ij}\bigl(R_i^{(ij)}+R_j^{(ij)}\bigr)+2\Theta_{ij},\\
(J^3)_{ij}&=J_{ij}^3+J_{ij}\bigl(R_i^{(ij)}+R_j^{(ij)}\bigr)+\Theta_{ij}.
\end{aligned}
\]
Using \(D_i=(J^2)_{ii}=J_{ij}^2+R_i^{(ij)}\), formula (172) becomes
\[
A_{ij}^{(3)}
=\frac1{g^3}\left[
2J_{ij}(D_i+D_j)-\frac52(J^3)_{ij}-J_{ij}^3
\right].
\tag{173}
\]
This identity is algebraic and does not require periodicity.

It also gives a uniform row bound from three matrix quantities,
\[
M_2=\sup_i\sum_j|J_{ij}|^2,\qquad
M_\infty=\sup_{i,j}|J_{ij}|,\qquad
M_{\rm op}=\|J\|_{\ell^2\to\ell^2}.
\]
Indeed, \(\sum_j|J_{ij}|^2(D_i+D_j)^2\le4M_2^3\),
\(\sum_j|(J^3)_{ij}|^2\le M_2M_{\rm op}^4\), and
\(\sum_j|J_{ij}|^6\le M_\infty^4M_2\). Applying
\((u+v+w)^2\le3(u^2+v^2+w^2)\) to (173) yields
\[
\sup_i\sum_{j\ne i}|A_{ij}^{(3)}|^2
\le\frac{C}{g^6}\left(M_2^3+M_2M_{\rm op}^4+M_\infty^4M_2\right).
\tag{174}
\]
For the dipole kernel in (165), packing gives \(M_2\le C a^4d^{-6}\) and \(M_\infty\le2a^2d^{-3}\). Equation (31) applies to arbitrary finite configurations with minimum separation \(d\), not only periodic lattices. If \(U:\ell^2(\Lambda)\to\ell^2(\Lambda;\mathbb R^3)\) is given by \((Uv)_i=u v_i\), then \(J=a^2U^*\mathbb T U\); hence \(M_{\rm op}\le C_Ta^2d^{-3}\). Thus
\[
\sup_i\sum_{j\ne i}|A_{ij}^{(3)}|^2
\le C\frac{a^{12}}{g^6d^{18}},
\qquad
\sup_i\sum_{j\ne i}|a^2A_{ij}^{(3)}|^2
\le C\frac{a^{16}}{g^6d^{18}},
\tag{175}
\]
uniformly over the finite separated center sets. This bounds the cubic Taylor coefficient, not the \(O_\Lambda(s^4)\) remainder or the covariance at finite \(s\).

## 9. Conclusions

The radial charge-flow identity turns the charge-two gain into a core term plus a tail controlled by the field energy of the radial mean charge. For fixed nuclear positions, the neutral Thomas--Fermi equations give a uniform comparison with the charge-two TF atom and the explicit bound \(C_{\rm TF}=2+64/(3\pi)\); transferring it to the quantum problem requires a state-specific weighted density estimate. A shrinking-shell trial rules out an unconditional quadratic penalty for sharp local-charge sectors; balancing field and fermionic kinetic scales suggests \(k^{9/5}\), but a matching lower bound and control of the signed multicomponent correlations are open. The quantum--TF correction estimate fails for general states with \(O(N)\) energy excess, while its validity for exact ground states remains open. Conditional on the unrefereed sharp-ionization input (SH1), the sectorwise estimate (107) removes the local occupation factor, while (114) controls a smoothed electronic field at fixed core radius. Neither estimate controls the remaining kinetic, repulsion, proton, or collar terms on minimizing sequences. The exact pair-deletion identity (130) reduces an adaptive helium comparison to a cross interaction minus the electron IMS cost; the canonical random-trace comparison fails uniformly on arbitrary states, and counterexample (132) refutes the all-state cross-term bound (131) for the source-nearest partition. A kinetic-coupled estimate remains open. The independent mobile-atom estimate (125) gives a summable exact-Coulomb response only when the atoms are internally confined and their mutual interactions are omitted. The optimized separated-field estimate (80) tends to zero with separation, and the monopole/multipole split (82)--(84) gives faster energy decay for a neutral core. The collective harmonic model closes under its matrix-gap hypothesis. For the reduced one-dimensional ferromagnetic two-level chain, the discrete positive path argument proves uniform static susceptibility and an active gap when \(J_*<h\), including \(d=4\); the finite-size softening at \(d=2.3\) lies outside that condition. Centered response estimates are proved for two confined neutral blocks and, with exact Coulomb interactions, for fixed-center finite-dimensional neutral blocks on a sufficiently dilute one-dimensional chain. The latter does not establish a response bound for mobile hydrogen blocks. The two-block permanent-field estimate requires control throughout each block, and the response of the mobile dressed exterior remains open. The current sector supports still overlap in the collar, and the interacting exterior self-energy cannot yet be extracted uniformly. The independent charge-convexity chord remains a reduction whose endpoint bounds are unavailable. The fixed-core two-tree results are spatial only; the termwise absolute cumulant estimate (45) is false, and the reaggregated target (45') remains open. The uniform charge-two insertion theorem is therefore not proved.

The mobile He--H calculation adds a uniform Kato stability bound and closes the Feshbach estimate only for a cutoff dipole model under a uniform internal-gap hypothesis. For the physical isotopes, the first neutral excitation and the ionization/ionic thresholds are positive; if the three-electron helium ion has no bound state below \(\mathrm{He}+e^-\) for a specified mass, the threshold condition (138) holds with \(\eta=0\). The confined all-channel estimate (204)--(205) gives a genuine susceptibility theorem under an all-sector gap and a small operator-norm perturbation, but those hypotheses do not follow for the unconfined Coulomb pair. Dipole-allowed excitation/ionization matrix elements can decay as \(R^{-3}\), so an exponential estimate for the entire off-diagonal coupling is not justified. The collision estimate (207) gives a fixed-\(R\) barrier. The Sobolev criterion (211) fails on the reported rational fit, while the repulsion-retaining Birman--Schwinger test (212)--(215) gives \(\kappa\le0.58619\) and \(c_{\rm BO}\ge0.41381\) for that model; absent a certified fit error, neither number bounds the exact curve. The rational fit's \(R^{-9}\) term is not the physical \(C_{10}R^{-10}\) multipole term. The full-source Schur estimate (223) and the commutator identity (226) reduce permanent-dipole control to a complement gap and a weighted source bound, but the all-channel IMS construction, weighted Coulomb source estimate, and compact-\(R\) moment control remain unproved. The band-derivative constants in (209) and the condition \(\beta<\delta_e\) in (217) also remain open. The nuclear relative coordinate may be gapless, and the nonadiabatic and mass-polarization bounds are conditional; none establishes a normalized ground state or a uniform response for the fully mobile pair. A pairwise estimate would not by itself yield the many-block inequality: it duplicates the helium Hamiltonian and leaves signed cross terms uncontrolled. The proposed nearest-proton comparison is not a consequence of extensive stability, and the Coulomb-duality bound for the smoothed host field retains an \(O(M)\) self-energy even for separated neutral atoms. These are precise obstructions and targets, not evidence that the charge-two insertion theorem is either true or false.

The new collective estimate (145) closes the coherent-field absorption problem for cutoff dipole coupling to mutually noninteracting, gapped host blocks, even for entangled states; its Coulomb specialization (146) has a sum of \(R_j^{-6}\) errors, whose uniform summability needs additional geometry or occupancy control. It does not extend to an interacting host. For a specified isolated ground state, (148) gives the exact spectral inequality needed for a uniform susceptibility, while (149) proves it for independent blocks with componentwise constant \(3b^2/g\). The field response to arbitrary prescribed neutral sources can grow as \(M^2\), but this does not refute an energy estimate for the dynamical Coulomb host. Proving (148) with the actual host Hamiltonian, a justified local-charge decomposition, and the relevant low-energy state remains an open step, so the proposed full-host response bound and the uniform insertion theorem remain unproved.

The center-sampling estimate (191) is a new geometric result: it bounds the squared collar field at separated exterior centers by \(81d^{-3}X_C\) whenever the sampling balls avoid the smoothed collar charge. Under the path-uniform response condition (192), it yields the centered dipole absorption (193)--(194) for sufficiently large \(d\), combined with the conditional local estimate (161). It does not control the permanent term \(E_F'(0)\), prove (192) for the interacting mobile host, or transfer the dipole estimate to exact Coulomb interactions with charge transfer and exchange.

The mobile-source deletion identity (152) is exact and yields the sufficient low-energy target (153) without assigning electrons to fixed proton blocks. For almost minimizers, stability plus a conditioned Lieb--Thirring estimate improves the direct \(O(N^2)\) loss in (154) to \(\mathcal R_M\ge-C_mN^{2/3}\), and hence \(b_M(m)\le E_{\rm He}(m)+C_mN^{2/3}+\varepsilon\). The exact Coulomb reorganization (184) and stability estimate (185) reduce an \(O(1)\) residual bound to the still-open collective estimate (186). Charge interpolation (187) is exact; the stability-plus-neutral-trial comparison at charges \(2\) and \(3\) proves only \(\langle U\rangle\ge-O(N)\) for the total source interaction \(U=V_{0p}-V_{0e}\), which becomes \(O(-N^2)\) after multiplication by \(M\). The per-particle identity \(M(v_p-v_e)=\langle U\rangle+2v_e\) concerns a different quantity and does not prove (186). A uniform \(O(1)\) one-sided energy slope remains open. The full smoothed field energy is not uniformly bounded because it retains extensive fragment self-energies. Although fermionic stability and Hardy yield (189), the smoothing corrections leave the uncontrolled positive pair sums in (190), so they do not prove an extensive bound on \(A_h-R_h\); a relative field estimate remains necessary. The local-gap counterexample and the Thomas--Reiche--Kuhn observation likewise show why neither isolated-block gaps nor a positive spectral moment can substitute for the missing inverse-energy or low-energy control. The uniform charge-two insertion bound is therefore still unproved.

The parity audit sharpens the permanent-field cancellation: it applies to a frozen odd source and an inversion-invariant reference, and radial localizers preserve it; labeled asymmetric sectors, degenerate ground spaces without \(P_0W_{\tau_{\rm o}}P_0=0\), and a jointly mobile defect are not covered. For general finite-dimensional dipolar blocks, the first derivative of the connected covariance is uniformly bounded in operator norm by (164), using the imaginary-time factorization and (31). The two-level model has exact second- and third-order coefficients with uniform squared-row bounds, (165)--(167) and (172)--(175). The double-commutator argument gives the conditional active-gap implication (176); the finite-volume odd-sector effective coefficients (177)--(178) are uniform after subtracting the vacuum shift, but the Kato coupling in (179) and the higher-order remainder are not. These are coefficientwise and conditional results, so the three-dimensional susceptibility target remains open.

The independent-block polarization estimate is proved under its stated confined hypotheses. The exact two-block result uses a bounded full Coulomb interaction and a gap stable under that perturbation. The independent product-block estimate (195)--(196) gives a length-uniform susceptibility only for localized square-summable fields and finite ground-state dipole second moments; (197) shows linear growth for a uniform field. Neither result controls interactions between blocks. The two-level path theorem proves an active response bound under \(J_*<h\), but does not yield a full odd-sector gap or a Coulomb-block result. A separate application of Teufel's product-ground-state stability theorem and Wang--Hazzard correlation decay proves a uniform gap and susceptibility for a one-dimensional chain of fixed-center, finite-dimensional neutral blocks when \(d\ge d_*\); \(d_*\) is explicit in the theorem's constants but not numerically evaluable. The same gap and correlation inputs give a centered energy-response bound for that chain with the exact interblock Coulomb interaction, under the stated separation, finite-dimensionality, and neutrality hypotheses. The charged-defect version (159) remains within this same fixed-center one-dimensional class. The helium comparison and local-field estimate are conditional on (SH1), an unrefereed preprint whose computer-assisted proof has not been independently audited here. The independent mobile-atom response, including (158), assumes internal confinement and omits interatomic interactions; it does not imply the corresponding bound for the mobile interacting host. The parity estimate (157) pays the permanent field only when the full neutral-block geometry and ground state have exact inversion symmetry. The unrestricted sector estimate (79) is false without core energy; corrected target (79') remains open, and (115)--(116) assume an independent collar lower bound, so they cannot close it. The core coercivity (114), collar IMS payment, and local estimate (161) are conditional and do not control the coupling from the collar to the far exterior. The center-sampling inequality (191) and conditional absorption (193)--(194) leave the path-uniform host response (192), the permanent term, and exact-Coulomb transfer open. The classical bilateral dipole estimate is separately justified by Coulomb smearing, not by reversing dipoles. The fixed-core two-tree bounds are spatial results only; the two-block cumulant example shows why they cannot be combined with termwise absolute estimates. The reaggregated all-orders bound, a uniform response for the interacting mobile Coulomb host, full collar--far-exterior control, and transfer to mobile antisymmetric Coulomb blocks all remain open. No external theorem with unverified applicability to infinite-dimensional mobile blocks is used.

Accordingly, this manuscript does not claim that the charge-two problem is solved or that a divergent sequence exists. The fixed-nuclei TF comparison now has an exact-\(N\) coherent-state trial upper bound, a proved rounding lemma, and the fixed-mass TF convexity remainder. The immediate priority is to establish a valid lower comparison: standard Lieb--Thirring supplies a coefficient below the TF semiclassical coefficient, so a lower bound that omits the resulting kinetic deficit is not justified. After that, the sector-local estimate (245) must be proved, first for a proton-free ball while retaining the exterior electronic interaction and the boundary/IMS cost. The one-center energy slope \(E_M(2+\eta)\ge E_M(2)-C\eta\) remains an alternative sufficient route to (186); the variational reduction is exact, but the slope is open. The localized inverse-square perturbation is form-controlled by Hardy but does not by itself give a uniform energy shift. The Voronoi analysis proves geometric control of center proximity and proton collisions, the exact nonnegative Coulomb residual decomposition, and a relative form bound for the exterior response (251)--(258); it does not bound the residual expectation uniformly or control the central-core response (259). The new configurationwise capacity estimates give \(D(\eta,\eta)\ge7n_c^2/(12d)\), \(S\ge d^{-1}\), and their joint lower bound, but no expected \(O(N)\) upper bound on these positive quantities is known. The conditional \(N^{4/7}\) estimate applies only to the smaller core \(|x|\le d/4\) and does not control the remaining core annulus. A hard-sector comparison proves a quadratic interior penalty after assigning the proton repulsion exactly once; extending it to the full state requires an IMS estimate, and the exterior spectral insertion bound (279) remains open. The neutral-core cavity estimate (331)--(334) is a further uniform form bound under a vacuum-separation hypothesis, and (336) is an exact Feshbach identity in a localized antisymmetrized channel when its complementary block is positive. Neither supplies the common-host comparison (335): cavity localization, field-energy bookkeeping, transfer sectors, the full \(Q\)-block bound, and exchange/IMS costs remain outstanding. Thus this route sharpens the reduction but does not prove (186). The separate \(O(M^{6/11})\) charge-convexity benchmark is not improved by the radial balance. The earlier broad quantum--TF correction estimate remains false for states with \(O(N)\) energy excess, and its ground-state singular-core and exterior controls remain open. The \(k^{9/5}\) shell scale is also only a trial scale; any multicomponent lower bound must control IMS and signed boundary terms. Independent verification of (SH1) and payment of the full localized kinetic, repulsion, proton, and collar costs remain necessary. For the deletion route, the all-state version of (F) must be abandoned; the almost-minimizer estimate (182) is proved, but the collective source-screening bound (186) remains open. Stability and the neutral-block trial at charges \(2\) and \(3\) provide only \(O(N)\) control of the total interaction \(U=V_{0p}-V_{0e}\), insufficient after multiplying by \(M=N-2\); per-particle means do not alter this normalization. The sharp-sector quadratic penalty is invalid without a charge-separation hypothesis. The stability/Hardy estimates (189)--(190) leave uncontrolled positive smoothed pair sums, and the full-field identity (188) cannot replace a relative field bound because of its extensive self-energy. The three-dimensional active-gap route and the finite-coupling perturbative remainder remain separate open problems. The fixed-center response theorem must be extended to mobile centers, exchange, charged sectors, and the collar before it can address the mobile Coulomb host. For the two-center route, the collision barrier (207) and conditional nonadiabatic estimate (209) do not settle the gapless nuclear problem; the Born--Huang criterion (232)--(233) needs certified band constants and a uniform gap, while the direct BO form route (234)--(235) needs exact-curve coercivity. The two-block theorem, harmonic model, and reduced-chain theorems provide finite-system and model benchmarks, not the missing uniform many-body estimate.

The noisy-observation estimate (281)--(288) now extends to near-minimizers with the explicit probability cost (295)--(296); for rare events the term \(\eta/p\) must be retained. The neutral-pair representation (297)--(300) is an exact reorganization preserving the original antisymmetry, and (301)--(302) give controlled multipole estimates for well-separated pairs. The moment condition (303) needed to turn that bookkeeping into screening is not proved: the signed interactions among pairs and close-pair configurations remain uncontrolled. In the mobile-source deletion argument, \(\Psi_\varepsilon\) is already an \(\varepsilon\)-minimizer of the exact point-Coulomb \(H_M(2)\); charge interpolation therefore gives the valid bound \(\langle U\rangle_{\Psi_\varepsilon}\ge-O(N)\) without regularization. This still falls short of (186), which requires \(M\langle U\rangle_{\Psi_\varepsilon}\ge-O(N)\), or equivalently an \(O(1)\) lower bound on the total source interaction \(U\). The identity involving per-particle means controls a different quantity. The high-interface-penalty and fixed-\(M\) dissociation regimes are explicit partial results for the exterior insertion problem, while the intermediate regime and the uniform many-fragment remainder remain open.

The single-step comparison \(E_M(3)\ge E_M(2)-C_m\) would suffice for (186), and the connected-cluster estimate (318) is a candidate route; neither is proved for the mobile Coulomb host. The dipolar operator/Hilbert--Schmidt bounds and the separated-defect field estimates control geometry only under their stated separation assumptions. The proposed Li-ionization shortcut is not a reduction from the stated cluster trials: those trials are upper bounds, whereas the argument also needs the lower comparison (321). Electron deletion plus virial yields the exact conditional estimate (324), but the electrostatic bound (325) remains open. In (185), the bound after removing \(V_{pp}\) relies specifically on fixed-nuclei electronic stability uniform in nuclear positions, not on applying full matter stability after dropping a positive term. Thus neither the cluster route nor the ionization route closes (186).

The pathwise low-energy criterion (41a)--(41c) supplies a proved sufficient response estimate without a spectral gap, and the bound following (41c) gives its explicit susceptibility constant. The finite-dimensional example (41d)--(41e) shows why the required low-energy decay cannot be inferred from a bounded probe and its positive double-commutator moment alone. Neither this conditional criterion nor the counterexample settles its validity for the mobile Coulomb host; the uniform insertion bound and (186) remain open.

The proton-packet comparison (326)--(328) gives another precise route to (186) for \(m\ge m_p\): Article II controls the energy cost of replacing a charge-three source by a charge-two source plus a proton, up to the localized moment \(\mathcal Q_{M,a}\). A uniform bound on that moment at one fixed radius would close the charge-step comparison (316). The comparison itself is proved, including the source kinetic packet cost. The available Lieb--Thirring estimate gives only a charge-step loss \(O_m(N^{6/11})\) after optimizing the packet radius; it does not yield the uniform local moment needed to close (186). Lighter source masses also require an extension of the proton-insertion estimate. Thus the new route narrows the outstanding screening input, but does not claim a proof of (186).

The exact one-electron deletion formula (337), together with fixed-nuclei electronic stability, also proves (339): a fixed number of excess host electrons lowers the neutral-host energy by at most \(O(k)\), uniformly in the number and positions of mobile protons. This controls only sectors with bounded electron excess relative to the exterior proton count. The proposed smoothed two-species estimate (PC') is not imported as a theorem: its nearest-neighbor kinetic step assumes fermionic antisymmetry of each charged species, whereas the proton coordinates in the present model are labeled and need not be antisymmetric. The insertion bound (186) therefore remains open.

The mobile deletion identity also yields the exact canonical envelope (341), with no Born--Oppenheimer reduction. Independently, the Thomas--Fermi comparison (342) bounds the screened host field of a distinguished charge \(q\) below by \(-Cq^{4/3}\), using the standard TF mass estimate; for \(q=2\), the bound is uniform in the host size and distribution. The localized-source reaction has the positive slope (343), which removes a degeneracy in the static TF inversion. These facts do not compare the conditional quantum density with the TF minimizer: the required mobile estimate (344), a uniform local proton-occupation bound, and the localization/IMS payments are still missing. Thus this route sharpens the target for (186) but does not close it.

The local field identity (345) now proves the occupation-uniform coercivity (346) for any fixed source charge \(Z\), and (347) transfers it to electronically localized core sectors without an ionization assumption. Electron deletion also bounds every exterior charge-transfer sector by (348), while (349) shows that the local proton-packet moment is controlled by localized electronic kinetic energy. These are genuine local estimates, but they do not pay the signed core--host interaction or yield a uniform near-minimizer bound on that kinetic energy. The neutral cavity form (334) identifies the needed exterior payment; the reference-field and multipole-fluctuation bounds (350) would imply it by the proved algebra (351), but those spectral estimates are open for the mobile Coulomb host. The full collar/IMS comparison and (186) therefore remain unproved.

The exterior response condition has the exact operator form (352)--(353): the penalized exterior Hamiltonian must stay within \(O(1)\) of the same-sector ground energy. Electrostatic positivity and ordinary stability do not give that relative bound. The correlated dipole estimate (355) would be a sufficient route if the neutral-block multipole remainder were controlled, but its required susceptibility input remains open. In the finite-dimensional oscillator model, (356)--(357) do prove a field-versus-excitation estimate including reference-state fluctuations; this model result does not transfer to the Coulomb host. I also rejected the pasted pointwise estimate for \(G_R(y,z)\): its claimed decay fails already on the diagonal \(y=z\), so the proposed dipole reduction needs a corrected neutral-block derivation before it can be used. This identifies a flaw in that attempted route, not a counterexample to (186).

The source-relative monopole identity (358) and estimate (359) give a direct, correctly normalized reduction of (186): uniform local \(L^{5/3}\)-density and exterior mean-field bounds would suffice, but are not proved for the relevant mobile near-minimizers. The suggested coercivity must respect the \(1/N\) kinetic normalization in \(\mathcal R_M\), and the relation of its residual to actual Hamiltonian near-minimizers remains to be shown. In the separate cavity route, (ER) implies the neutral-sector interaction payment (360)--(361) only conditionally; it does not cover the omitted sectors or localization costs. Finally, (362)--(363) identify a field-weighted covariance target, (365) proves an excitation-count version for product references, and the rotor example (364) shows why a global covariance bound cannot be inferred from energy excess alone. None closes the mobile Coulomb response or proves (186).

## Project-local sources

- [Article I: Uniform proton insertion](../articulo1%20-%20JMP26-AR-03716/manuscript.md)
- [Article II: Higher-charge bounds and neutral-defect reduction](../articulo2%20-%20JMP26-AR-03728/manuscript.md)
- [Article III: Short-range stability and charge-two insertion](../articulo3%20-%20JMP26-AR-03755/manuscript.md)
- [Article III: Supplementary proofs](../articulo3%20-%20JMP26-AR-03755/supplementary_material.md)
- [Article III: Auxiliary field and block estimates](../articulo3%20-%20JMP26-AR-03755/supplementary_material_auxiliary.md)
- [Article IV: Geometry and preparation-dependent statistics](../articulo4%20-%20(sin%20enviar)/manuscript.md)
- [Article VI: Spin-resolved deletion and insertion](../articulo6%20-%20JMP26-AR-03794/manuscript.md)
- [Article VII: Charge switching at prescribed chemical potential](../articulo7%20-%20JMP26-AR-03796/manuscript.md)

## External references

- [T1] Stefan Teufel, “Bulk gap stability and spectral flow for fermions with weak long-range interactions,” [arXiv:2610.40299v2](https://arxiv.org/abs/2610.40299v2) (2026), Theorem 3.9(b) and its stated extension to quantum spin systems. Preprint; no peer-reviewed publication listed.
- [T2] Stefan Teufel, “Lossless propagation bounds for long-range fermionic interactions,” [arXiv:2611.03441](https://arxiv.org/abs/2611.03441) (2026), Theorem 2.6. Companion preprint; no peer-reviewed publication listed.
- [WH1] Zhiyuan Wang and Kaden R. A. Hazzard, “Locality of gapped ground states in systems with power-law decaying interactions,” *PRX Quantum* 4, 020348 (2023), [arXiv:2208.13057](https://arxiv.org/abs/2208.13057).
- [SH1] Alec Shelley, Charles Yang, and Daniel Tartakovsky, “Sharp Ionization Bounds for Helium and Lithium,” [Hexagon preprint hexagon:2611.00325v1](https://hexagonmath.org/2611.00325v1) (version 1, November 12, 2026). Unrefereed; the record states that proofs in this version were primarily AI-generated and that only some parts were checked and understood by a human.
- [NIST-ASD] NIST Atomic Spectra Database, [https://physics.nist.gov/asd](https://physics.nist.gov/asd), consulted for the hydrogen excitation and atomic ionization energies.
- [NIST-CW] NIST Chemistry WebBook, [https://webbook.nist.gov/chemistry/](https://webbook.nist.gov/chemistry/), consulted for the hydrogen electron affinity.
- [OT1] Horacio Olivares-Pilón and Alexander V. Turbiner, “H\(_2^+\), HeH and H\(_2\): Approximating potential curves, calculating rovibrational states,” *Annals of Physics* 393 (2018), 335–357, [doi:10.1016/j.aop.2018.04.021](https://doi.org/10.1016/j.aop.2018.04.021).
- [OT1C] Horacio Olivares-Pilón and Alexander V. Turbiner, “Corrigendum to ‘H\(_2^+\), HeH and H\(_2\): Approximating potential curves, calculating rovibrational states’,” *Annals of Physics* 408 (2019), [doi:10.1016/j.aop.2019.06.001](https://doi.org/10.1016/j.aop.2019.06.001).
- [JLH1] Nathan D. Jansen, Hua-Kuang Lee, and Katharine L. C. Hunt, “Electronic charge density distortions due to dispersion: physically meaningful DMA multipoles for H\(_2\), HeH, and He···He,” *Physical Chemistry Chemical Physics* 27 (2025), 23584–23596, [doi:10.1039/D5CP01955A](https://doi.org/10.1039/D5CP01955A).
- [LO] Elliott H. Lieb and Stephen Oxford, “Improved lower bound on the indirect Coulomb energy,” *International Journal of Quantum Chemistry* 19 (1981), 427–439, [doi:10.1002/qua.560190306](https://doi.org/10.1002/qua.560190306).
- [LS1] Elliott H. Lieb and Barry Simon, “The Thomas--Fermi theory of atoms, molecules and solids,” *Advances in Mathematics* 23 (1977), 22–116, [doi:10.1016/0001-8708(77)90001-4](https://doi.org/10.1016/0001-8708(77)90001-4).
