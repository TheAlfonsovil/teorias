# Reproducibility supplement: charge-two insertion

**The Charge-Two Insertion Problem: Short-range stability and particle restoration in hydrogen**
Alfonso Villar García

This working directory contains the standalone scripts and their individual outputs. The calculations illustrate the estimates and their limitations; none is an input to the proofs. For PDF-only submission, the auxiliary supplement reproduces the commands and complete source listings; no separate code archive is required.

## Reproduce the results

With Python 3.14.0, install the two dependencies with `python -m pip install numpy==2.4.1 scipy==1.17.1`, then run `python reproduce.py` from this directory. The driver runs all pilots and checks their output row counts. Use `python reproduce.py --output-dir outputs` to save the generated CSV files, or pass one or more script names without `.py` to run selected pilots, for example `python reproduce.py pilot_short_range_fci`. The full run can take several minutes.

| Diagnostic | Code | Full output |
|---|---|---|
| Local deletion and signed energy balance | [Python](pilot_short_range_fci.py) | [18 rows](pilot_short_range_fci.csv) |
| Initial mixed-count and exterior-field scan | [Python](pilot_restoration_moments.py) | [20 rows](pilot_restoration_moments.csv) |
| Refined field bracket and shell split | [Python](pilot_restoration_refined.py) | [8 rows](pilot_restoration_refined.csv) |
| Proton dispersal by label | [Python](pilot_mobile_disperse.py) | [200 rows](pilot_mobile_disperse.csv) |
| Position-selected proton dispersal and IMS cost | [Python](pilot_mobile_ims.py) | [1,820 rows](pilot_mobile_ims.csv) |
| Retained spin-resolved FCI excess | [Python](pilot_retained_excess.py) | [504 rows](pilot_retained_excess.csv) |
| Clamped neutral-defect scan | [Python](pilot_defect_hf.py) | [24 rows](pilot_defect_hf.csv) |
| Mobile-packet neutral-defect scan | [Python](pilot_mobile_defect_hf.py) | [27 rows](pilot_mobile_defect_hf.csv) |
| Mobile-packet seed check | [Python](pilot_mobile_defect_hf_multiseed.py) | [15 rows](pilot_mobile_defect_hf_multiseed.csv) |

## Numerical diagnostics of restoration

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

Let \(P\) be the bottom obtained by adding two protons instead of one charge-two nucleus to the same pure-hydrogen precursor. Applying Eq. (11) of Article II twice gives \(0\le D_M-P\le 2C_p\) with \(C_p\) independent of \(M\) and the isotope masses. Thus \(S_2\) is uniformly bounded if and only if \(P-B_M\) is uniformly bounded above. For \(m\ge m_p/2\), Section 4.3 of Article II gives \(P>B_M\), without controlling the size of the gap.

For a normalized point-source trial \(\Psi(X,y)\) of energy at most \(B_M+\varepsilon\), let \(X\) contain all precursor coordinates and spins, \(p(X)=\int|\Psi(X,y)|^2dy\), and \(a_X=|\Psi(X,\cdot)|/\sqrt{p(X)}\) on \(\{p>0\}\). The two-proton trial \(\Phi(X,z_1,z_2)=\Psi(X,z_1)a_X(z_2)\), extended by zero, is electronically antisymmetric. Both added protons have conditional density \(a_X^2\), so the interaction with the precursor and the precursor's internal potential are unchanged. Let \(J\) be the mutual proton repulsion in this trial. Write \(T_y^{\rm abs}=\|\nabla_y|\Psi|\|_2^2/(2m)\le T_y\) and, with \(\mu_j\) the mass of precursor particle \(j\), let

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
