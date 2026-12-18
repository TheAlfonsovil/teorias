# Coulomb insertion: Preparation-dependent statistics and geometry

**Alfonso Villar García**  
Independent Researcher, Santiago de Compostela, A Coruña, Spain

## Abstract

We extend a clamped helium-defect scan on hydrogen chains and quantify how three explicitly defined finite-grid weighting schemes change the distribution of the computed formation gains. At \(10{,}000\) K, the nominal weight of favorable grid geometries is \(3.25\times10^{-7}\) under pure-host Boltzmann weights and \(0.369\) under doped weights. The pure-host and doped favorable-mass enclosures obtained in the sampled-branch stress test are disjoint. These are conditional weighted-grid summaries, not physical formation probabilities or estimates for a continuous geometry space. Across 90 combinations of positive reference temperatures, size priors, and spacing measures, the nominal doped favorable mass exceeds the pure-host mass in every tested case. In a separate clamped proton-insertion benchmark on \(\mathrm H_2\), polarized finite-basis full configuration interaction gives a \(0.068\)-hartree gain variation at fixed source–proton distances, with bond length and insertion angle varying together. A complementary Born-law result concerns a different probability space: the grid cube containing a uniformly selected mobile proton in a near-minimizing charge-two state has a size-uniform \(k^{-1/3}\) occupancy tail bound. This follows by size bias from a previously established occupation moment, for which we give a direct proof with the unsmeared interaction. It does not bound crowding at the fixed source.

**Keywords:** Coulomb systems; nuclear insertion; configuration measures; upper quantiles; Born–Oppenheimer ensembles; rare events

## 1. Preparation weights and typical configurations

An energy gain evaluated at one geometry does not tell us how much weight similar gains carry under a specified preparation. Building on the clamped charge-two scan in [3], the primary contribution of this work is a systematic statistical analysis of how preparation weights reshape the finite-grid distribution of computed gains. Whereas [3] focuses on energetic stability and an occupation moment, we compare outcomes under different preparation weights and geometry-sampling rules. We expand its four-spacing grid to seven spacings over six chain sizes, retaining 42 geometries; 24 new or recomputed points are evaluated using six UHF seeds. On this grid we compare a spacing-quadrature reference measure with pure-host and doped Boltzmann reweightings, using the same size prior and normalizing the two Boltzmann laws separately at each size. We quantify both the weighted mass of favorable gains and their quantiles and upper-tail means, then assess conditional weight concentration and separation through effective grid size, overlap, and relative entropy. Sampled-branch substitution and a helium-fragment FCI correction probe how sensitive the sign and weights are to the electronic energies. Together, these comparisons show which features of the finite-grid gain distribution change with the preparation weights and which are fragile to the sampled electronic branches. They do not estimate a continuous-geometry law or physical thermal probabilities.

The clamped \(\mathrm H_2\) benchmark and the Born-law occupancy estimate are complementary analyses, not parts of the same ensemble calculation. The benchmark isolates geometric variation of a clamped gain even when both source–proton distances are fixed. The Born-law estimate (6) in Section 3.1 concerns a different probability space: occupancy seen by a uniformly selected mobile proton. Neither numerical study samples that law or tests the bound.

The first article [1] bounds the gain from adding a mobile proton to a net-charge-\(-1\) precursor, uniformly over the stated class of sizes and nuclear compositions. The second [2] extends the comparison to higher charge, giving an \(O(L^{6/11})\) bound for fixed inserted charge, and identifies the relative neutral helium defect as a criterion for uniform charge-two insertion in pure hydrogen. The third [3] reduces the fixed-source problem to an upper bound on a signed, short-range charge moment evaluated along minimizing sequences. None of these spectral results selects a preparation law for clamped geometries.

For fixed particle identities and masses, the relaxed gain \(S_q=E_--E_+\) is a single spectral difference. The nuclei can rearrange and either bottom may be a dissociation threshold. There is no nontrivial geometry percentile of that number. One can put a distribution on systems and take a percentile of their \(S_q\), but that is a population statistic and requires a distribution on sizes, compositions, and environments. Here we instead ask two separate questions:

1. For a specified sampling protocol, how large is the insertion gain before the sampled nuclei rearrange?
2. For a fixed-source quantum state, what does suppressing rare position outcomes tell us about the signed mean that enters the spectral bound?

We use atomic units and take gains to be positive when the energy decreases. Neither question defines an empirical acidity scale.

| Quantity | What is compared | Probability space, if sampled |
| --- | --- | --- |
| \(S_2=E_--E_+\) | Relaxed many-body spectral bottoms at fixed electron count | No geometry law for a fixed Hamiltonian pair |
| \(X_2(g)=U_-(g)-U_+^{(2)}(g)\) | Clamped energies at fixed geometry and fixed electron count | An externally specified geometry law |
| \(b_{\rm scan}(M,d)\) | Neutral helium and neutral hydrogen fragments versus the combined neutral defect, all clamped; positive denotes favorable formation | The finite grid in Section 4 |
| \(Y_r\) | Signed short-range charge observable, not a formation energy | The Born position law of one specified quantum state |

Table 1. Insertion observables and their associated probability spaces.

The helium pilot tests only the third row. The separate proton benchmark in Section 5 computes \(X_1\), the charge-one counterpart of \(X_2\). Neither calculation samples the Born law of Section 3.

The two benchmarks isolate different sources of variation. The helium pilot holds the tabulated gain surface fixed while changing the preparation weights. The proton benchmark holds the distances from the added proton to the two host nuclei fixed while varying the host bond length and insertion angle together. The first comparison tests the law on configurations; the second tests what the energy observable retains about the geometry.

## 2. Geometry ensembles and vertical insertion

Let \(g=(R,y)\) specify the original nuclear coordinates \(R\) and the proposed insertion site \(y\). Let \(U_-(g)\) and \(U_+^{(q)}(g)\) be the clamped-nuclei electronic spectral bottoms including the nuclear repulsion appropriate to each system. Both use the same electron count; \(U_-\) does not depend on \(y\). The vertical gain is

$$
X_q(g)=U_-(g)-U_+^{(q)}(g).
\tag{1}
$$

Electrons can relax at each geometry; the nuclei do not move during the comparison. Unlike \(S_q\) in vacuum, \(X_q\) can be negative. A source held at a prescribed position cannot escape to infinity. If insertion sites are selected by optimizing over \(y\), the resulting maximum at each \(R\) is a different observable from insertion at a sampled site.

On a specified configuration space \(\Omega\) with base measure \(\nu\) (for example, weighted counting measure on a grid), define the Gibbs law for a reference energy \(U_{\rm ref}\) by

$$
d\mu_{\beta,{\rm ref}}(g)
=Z_{\beta,{\rm ref}}^{-1}e^{-\beta U_{\rm ref}(g)}\,d\nu(g),
\qquad
Z_{\beta,{\rm ref}}=\int_\Omega e^{-\beta U_{\rm ref}}\,d\nu,
\qquad
\beta=(k_{\rm B}T)^{-1}.
\tag{2}
$$

We require \(0<Z_{\beta,{\rm ref}}<\infty\); removing overall translation alone does not ensure this for an isolated cluster because fragmentation leaves unbounded relative coordinates. Equation (2) describes classical configurations on a clamped energy surface, not the quantum position law of Section 3. Equal grid weights need not represent configuration-space volume. With common \(\Omega,\nu,\beta\), the choices \(U_-\) and \(U_+^{(q)}\) give the precursor and product weights, related by

$$
\frac{d\mu_{\beta,+}}{d\mu_{\beta,-}}(g)
=\frac{e^{\beta X_q(g)}}{\mathbb E_{\beta,-}[e^{\beta X_q}]}.
\tag{3}
$$

The denominator follows by integrating \(e^{-\beta U_+^{(q)}}=e^{-\beta U_-}e^{\beta X_q}\) against \(\nu\).

The helium pilot keeps the size prior fixed and normalizes the weights separately for each \(M\). Equation (3) thus applies conditional on \(M\); a single tilt of the mixture would in general change its size prior.

### 2.1 What to report

For an observable \(X\) with law \(\mu\), use the inverse CDF

$$
Q_p(X)=\inf\{x:\mu(X\le x)\ge p\},\qquad 0<p<1.
\tag{4}
$$

Then \(\mu(X>Q_{1-\alpha}(X))\le\alpha\), even for a discrete law. The pilot reports the median, \(Q_{0.95}\), and the expected shortfall

$$
{\rm ES}_p(X)=Q_p(X)+\frac{\mathbb E_\mu[(X-Q_p(X))_+]}{1-p}.
\tag{5}
$$

This averages the upper \(1-p\) fraction, including a fraction of any atom at the cutoff if needed. The pilot also reports \(\mu(X>0)\), the minimum mass to discard for the gain to be nonpositive on the remainder, since precisely the outcomes \(X>0\) must be excluded.

## 3. Born probabilities and the fixed charge-two source

We use the model of [3]: \(M\) labeled mobile protons of masses \(m_j\ge m_p>0\), \(N=M+2\) antisymmetric spin-\(\tfrac12\) electrons, and a fixed \(+2\) point source at the origin. In atomic units the Hamiltonian consists of \(-\Delta_a/(2m_a)\) for each mobile particle (\(m_a=1\) for electrons), pair potentials \(z_a z_b/|x_a-x_b|\) for mobile charges \(z_a=\pm1\), and source potentials \(2z_a/|x_a|\). The Coulomb terms are infinitesimally kinetic-form bounded by Hardy's inequality, so the form domain is \(H^1\) with electronic antisymmetry and no proton exchange restriction. For a normalized form-domain state \(\Psi\) let \(\mathbb P_\Psi\) be its position law, with density \(\sum_{\rm spins}|\Psi|^2\). This law samples measurement outcomes; it is neither (2) nor a law on different Coulomb Hamiltonians. The underlying state must be specified, and at a spectral threshold a minimizing sequence need not have a unique limiting position law.

For the radial packet density \(\rho_r\) of [3] supported in \(B_r\), set \(v(x)=|x|^{-1}\) and \(w_r=v-v*\rho_r\). Then \(0\le w_r\le v\), and \(w_r=0\) outside \(B_r\). The signed position observable is

$$
Y_r=\sum_{i=1}^{N}w_r(x_i)-\sum_{j=1}^{M}w_r(R_j).
$$

The endpoint comparison in [3] uses the mean \(\mathbb E_\Psi[Y_r]\), not a quantile. If \(\mathbb P_\Psi(Y_r>b)\le\alpha\), then for \(s>1\)

$$
\mathbb E_\Psi[Y_r]
\le b+\mathbb E_\Psi[(Y_r-b)_+]
\le b+\alpha^{1-1/s}\|(Y_r-b)_+\|_{L^s(\mathbb P_\Psi)}
$$

provided the moment is finite: the positive excess vanishes off the exceptional set, so Hölder gives the second inequality. For \(b=Q_{1-\alpha}(Y_r)\), the first upper bound is \(b+\alpha({\rm ES}_{1-\alpha}(Y_r)-b)\). Neither a size-uniform threshold nor the required control of the exceptional contribution at the fixed source is proved here.

### 3.1 A size-uniform bound at a typical proton

A different sampling rule does yield a size-uniform bound. Tile space by half-open cubes of side \(h\). Draw a configuration from \(\mathbb P_\Psi\); independently choose a label uniformly among the \(M\ge1\) mobile protons. Let \(K_h\) be the number of mobile protons in the chosen proton's cube, including that proton. Equation (8) of [3] already bounds the \(4/3\)-moment of cube occupations for near-minimizers of the same model with variable proton masses. The tail below follows from that estimate by size bias and Markov's inequality; neither the moment exponent nor the class of states is new here. We give a self-contained derivation using the unsmeared interaction directly, without the short- and long-range decomposition in [3]. The sampling rule identifies the local law controlled by the extensive moment, rather than controlling the most crowded cube.

**Proposition (typical-proton crowding).** Let \(B_M\) be the fixed-source spectral bottom and \(\Psi\) a normalized trial with energy at most \(B_M+\varepsilon\), where \(0\le\varepsilon\le1\). For \(k\ge1\),

$$
\mathbb P(K_h\ge k)\le
\min\!\left\{1,\frac{C_h(M+1+\varepsilon)}{M k^{1/3}}\right\}
\le \min\{1,A_h k^{-1/3}\},\qquad A_h=3C_h. \tag{6}
$$

Here \(C_h\) is an occupation constant for the fixed cube scale, independent of \(M\) and the allowed proton masses.

*Proof.* Let \(d_j\) be the distance from proton \(j\) to its nearest other mobile proton (infinity for a singleton), and set \(d_p(x)=\min_j|x-R_j|\). The Lieb–Yau electrostatic inequality [4, Theorem 1] applies to the mobile charges alone, giving

$$
V_{\rm mob}\ge \tfrac14\sum_j d_j^{-1}-\tfrac72\sum_i d_p(x_i)^{-1}.
$$

Here \(7/2\) bounds the unit-charge coefficient \(1+\sqrt{2}+1/2\). For \(M=1\) the displayed bound follows by dropping electron repulsion. The source adds \(2\sum_j |R_j|^{-1}-2\sum_i |x_i|^{-1}\). The first term is nonnegative. With \(d_*(x)=\min\{d_p(x),|x|\}\), both inverse distances in the electronic attraction are bounded by \(d_*^{-1}\), so

$$
V\ge \tfrac14\sum_j d_j^{-1}-\tfrac{11}{2}\sum_i d_*(x_i)^{-1}.
$$

For fixed nuclear positions, put \(W=(d_*^{-1}-1)_+\). Then \(d_*^{-1}\le 1+W\), and \(W^{5/2}\) is the maximum of the translates of \((|x|^{-1}-1)_+^{5/2}\) over the \(M+1\) centers. Its integral is at most \(M+1\) times the single-center integral, which is finite because the radial integrand is \(O(r^{-1/2})\) at zero and vanishes outside the unit ball.

On each electronic fiber, fermionic occupation bounds the sum of one-electron kinetic and truncated attraction energies below by minus the sum of the negative eigenvalue magnitudes, counted with spin. Lieb–Thirring [5] bounds that sum by \(C(M+1)\) using the preceding integral. The constant part of the attraction costs \(\tfrac{11}{2}N\), also \(O(M+1)\). Integrate the form bound over the nuclear coordinates and discard their nonnegative kinetic energy.

To show \(B_M\le0\), fix \(M\) and a normalized smooth packet supported in the unit ball. For \(L>1\), give each particle a rescaled copy of radius \(L\) centered at \(4aL\,\mathbf e_1\) for distinct indices \(a=1,\ldots,M+N\). Use a product for the labeled protons and a normalized Slater determinant of the disjoint electronic spin orbitals. Every nonzero term has one particle in each occupied ball, so pair distances are at least \(2L\) and source distances at least \(3L\). For fixed particle counts the Coulomb expectation is \(O(L^{-1})\), and the kinetic expectation is \(O(L^{-2})\), the latter from dilation and orthonormality of the orbitals. This gives \(B_M\le0\) by the variational principle. The near-minimizing hypothesis now gives \(\langle\sum_j d_j^{-1}\rangle_\Psi\le C'(M+1+\varepsilon)\).

For a cube \(Q\) with occupation \(N_Q=n\ge2\), subdivide its edges into \(m=\lfloor(n/2)^{1/3}\rfloor\) equal parts. At most \(m^3\le n/2\) protons can be alone in their subcube; the others have \(d_j\le\sqrt{3}h/m\). Since \(m\ge(n/2)^{1/3}/2\), their contribution gives \(\sum_{j:R_j\in Q}d_j^{-1}\ge c n^{4/3}/h\) for a numerical \(c>0\). Singleton cubes contribute at most \(M\) to \(\sum_Q N_Q^{4/3}\). Taking the expectation and using the preceding bound yields \(\sum_Q\langle N_Q^{4/3}\rangle_\Psi\le C_h(M+1+\varepsilon)\).

Conditioned on a configuration, the probability of choosing cube \(Q\) is \(N_Q/M\). Hence

$$
\mathbb E[K_h^{1/3}]
=\frac{1}{M}\sum_Q\langle N_Q^{4/3}\rangle_\Psi
\le \frac{C_h(M+1+\varepsilon)}{M}\le 3C_h.
$$

Apply Markov's inequality. \(\square\)

The cube repulsion controls a \(4/3\)-moment, but choosing a proton weights each cube by its occupation, leaving a \(1/3\)-moment of \(K_h\). Thus at any fixed cube scale one can choose an occupancy threshold for a prescribed tail probability independently of system size, even along minimizing sequences without a limiting state. This is a bound for a typical proton, not for the most crowded cube or a cube at the fixed source, and it does not bound the signed moment \(\mathbb E_\Psi[Y_r]\).

## 4. Pilot: Reweighting the clamped neutral-defect scan

The prior clamped scan [3] places a charge-two center at the midpoint of an equally spaced proton chain. It supplies \(M\in\{2,4,6,8,10,12\}\) and spacings \(d\in\{1.4,2,3,4\}\) bohr. We use the counterpoise-corrected diagnostic

$$
b_{\rm scan}(M,d)=U_{\rm H}^{\rm UHF}(M,d)
+E_{\rm He}^{\rm ghost}(M,d)-U_{\rm doped}^{\rm UHF}(M,d).
\tag{7}
$$

Equation (7) uses symmetric Boys–Bernardi counterpoise [6]. The combined basis has three functions at each proton site and five at the helium center. Hydrogen alone keeps the five center functions as ghosts; helium alone keeps the proton-site functions as ghosts. The same basis and linear-dependence cutoff are used for all three energies. A negative gain is a penalty relative to the separated neutral fragments as defined by this clamped comparison, not an unfavorable spectral insertion from a charged precursor.

### 4.1 Grid, weights, and results

We retain the original energies at \(d=1.4,2,3\), recompute \(d=4\), and add \(d=3.5,4.5,5\) bohr at each size, giving 42 geometries. At each of the 24 new or recomputed points, we use six seeds in the original three-start unrestricted Hartree–Fock (UHF) algorithm. We take the lowest sampled energy independently for each of the three components in (7); these energies are not certified global UHF minima.

We fix the size prior at \(1/6\). The base weight at a spacing is half the sum of its two adjacent gaps (only one gap at the endpoints), approximating uniform spacing on \([1.4,5]\) bohr without giving extra weight to regions just because the grid is denser there. We compare this base law with two Gibbs laws at the same reference temperature of 10,000 K, using either the pure hydrogen or the doped energy within each size. These are discrete reweightings of a clamped model, not a simulation of thermal equilibrium.

| Preparation | Median (Ha) | \(Q_{0.95}\) (Ha) | \({\rm ES}_{0.95}\) (Ha) | \(P(b_{\rm scan}>0)\) |
| --- | ---: | ---: | ---: | ---: |
| Uniform spacing | -0.207 | +0.070 | +0.231 | \(0.127\) |
| Pure H, 10,000 K | -0.752 | -0.669 | -0.561 | \(3.25\times10^{-7}\) |
| Doped, 10,000 K | -0.067 | +0.142 | +0.254 | \(0.369\) |

Table 2. Nominal helium-defect summaries on the finite grid.

On the nominal grid, all six favorable points have \(M\ge8\) and \(d\ge3.5\) bohr. Their energies are \(0.402\)–\(0.894\) Ha above the sampled pure-hydrogen minima at the same size, versus \(0\)–\(0.077\) Ha above the doped minima. This separation explains why the favorable geometries are heavily suppressed by pure-hydrogen weights but need not be rare under doped weights. The table is an enumeration, not a statistical estimate of a continuous tail.

### 4.2 Conditional weights and overlap

For this pilot the tilt in each size stratum is generated by \(G_M=U_{\rm H}^{\rm UHF}-U_{\rm doped}^{\rm UHF}=b_{\rm scan}-E_{\rm He}^{\rm ghost}\), **not** by \(b_{\rm scan}\); the ghost energy depends on \(d\). We compare the conditional laws using \(N_{\rm eff}^{\rm grid}=1/\sum_d w_d^2\) and \(\mathcal O=\sum_d\min(w^-_d,w^+_d)\). The former measures concentration of deterministic weights, not an independent sample size. The latter equals one minus the total variation distance. With the same spacing weights under both laws, the conditional divergence in nats satisfies

$$
D_{\rm KL}(\mu_{+,M}\Vert\mu_{-,M})
=\beta\mathbb E_{+,M}[G_M]-\log\mathbb E_{-,M}[e^{\beta G_M}].
$$

| \(M\) | Pure H: \(P(b>0)\) | Doped: \(P(b>0)\) | Pure / doped \(N_{\rm eff}^{\rm grid}\) | \(\mathcal O\) | \(D_{\rm KL}(+\Vert-)\) |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 0 | 0 | 2.19 / 2.62 | 0.04146 | 3.53 |
| 4 | 0 | 0 | 1.62 / 2.38 | 0.00837 | 6.10 |
| 6 | 0 | 0 | 1.14 / 1.63 | 0.00154 | 7.51 |
| 8 | \(1.886\times10^{-6}\) | 0.961 | 1.03 / 1.08 | 0.00067 | 12.86 |
| 10 | \(4.269\times10^{-8}\) | 0.626 | 1.01 / 3.79 | 0.00010 | 14.44 |
| 12 | \(1.920\times10^{-8}\) | 0.625 | 1.00 / 3.09 | 0.00415 | 17.40 |

Table 3. Conditional favorable probabilities and weight diagnostics by chain size at \(10{,}000\) K.

All rows use the refined spacing weights at 10,000 K and the lowest sampled energies. The median, p95 and upper 5% mean for each conditional law are included in the reproduction output. Despite the negative median for the pooled doped law (\(-0.067\) Ha), the conditional doped medians at \(M=8,10,12\) are \(+0.007\), \(+0.067\) and \(+0.029\) Ha, respectively. Thus the pooled median hides a reversal of sign in the three largest strata. Even the sizes with no favorable point have little overlap between the two preparations. The divergence increases from 3.53 to 17.40 nats over the six sampled sizes, but the overlap is nonmonotone and neither statistic supports an extrapolation. A simulation launched only from the pure law would rarely visit configurations carrying most of the doped weight; the table uses exact enumeration, so this is a warning for future sampling, not a failure of numerical integration here.

### 4.3 Electronic sensitivity of the sign and of the thermal weights

The maximum seed-run energy spreads were 0.9111 Ha for pure hydrogen and 0.8927 Ha for the doped chain, compared with \(k_{\rm B}T=0.03167\) Ha at 10,000 K. The helium spread was zero to the precision of the stored data. These spreads are not error bars on the lowest sampled energies, but they show why substituting other sampled solutions in the Boltzmann exponent can change the weights.

At fixed geometry let \(b_*\) use the independently lowest energies for all three components and write \(s_{\rm H},s_{\rm doped},s_{\rm He}\) for their seed spreads. The endpoints attained by independently substituting sampled energies are

$$
[b_*-s_{\rm doped},\ b_*+s_{\rm H}+s_{\rm He}].
$$

Only two of the six nominally favorable points stay positive throughout that range: \(M=12\) at \(d=4\) and 4.5 bohr.

To include changes in the weights, at each \(M\) let \(F\) contain the points whose lower endpoint is positive and \(P\) the points whose upper endpoint is positive. For the chosen reference surface, define \(\ell_d=a_d e^{-\beta(U_d+s_d)}\) and \(u_d=a_d e^{-\beta U_d}\), with \(U_d\) the lowest sampled reference energy. At each point the unnormalized weight is between these limits. Since the favorable set contains \(F\) and is contained in \(P\), its conditional probability lies between

$$
\frac{\sum_F\ell_d}{\sum_F\ell_d+\sum_{F^c}u_d}
\quad\text{and}\quad
\frac{\sum_P u_d}{\sum_P u_d+\sum_{P^c}\ell_d}.
$$

For the lower bound, keep only the guaranteed favorable points \(F\), decrease their weights to \(\ell_d\), and raise the weights outside \(F\) to \(u_d\). The resulting mass can only decrease: \(a/(a+b)\) is increasing in the selected weight \(a\) and decreasing in its complement \(b\). For the upper bound, use all the possibly favorable points \(P\) and reverse those weight choices. Averaging these endpoints over sizes with the common prior gives the following sampled-branch enclosures. Their endpoints need not be attained: the same substituted energies set both the sign and the weight.

| Reference | Lowest sampled components | Sampled-branch enclosure |
| --- | ---: | ---: |
| Pure H, 10,000 K | \(3.25\times10^{-7}\) | \([3.48\times10^{-15},\,3.83\times10^{-3}]\) |
| Doped, 10,000 K | 0.369 | \([0.0474,\,0.782]\) |

Table 4. Favorable probabilities at \(10{,}000\) K for the lowest sampled UHF components and for the sampled-branch stress test.

The pure-host probability varies by orders of magnitude, but the upper endpoint of its sampled-branch enclosure is below 1%. At 10,000 K the pure and doped sampled-branch enclosures do not overlap. This supports the **direction** of the preparation effect within this stress test, not the nominal probabilities as physical predictions. The sampled-branch enclosures use only sampled seed spreads and leave the original \(d\le3\) energies fixed. They do not control orbital instability, unvisited SCF solutions, basis error, or missing electronic correlation.

**FCI fragment correction.** Diagonalizing the two-electron Hamiltonian of helium in the same ghost basis lowers its energy by \(0.01601\)–\(0.01676\) Ha across the 24 new or recomputed points. Replacing only this reference changes the gain at \(M=8,d=4.5\) from \(+0.00716\) to \(-0.00894\) Ha. This point is the nominally favorable geometry closest to a sampled pure-hydrogen minimum at its size, across all sizes. The other five favorable signs do not change under this substitution. This is not a correlated defect calculation: the pure and doped chains are still UHF.

### 4.4 Sensitivity to temperature and reference weights

On the same grid we cross fifteen reference temperatures from \(500\) to \(10^6\) K with three size priors (\(p(M)\propto 1/M,1,M\)) and two spacing measures (quadrature and equal point weights); see Supplementary Material, Sec. S2. The nominal doped favorable mass exceeds the pure-host mass in all 90 tested combinations. At \(10{,}000\) K the nominal doped mass ranges from 0.1891 to 0.5105 across weights. The sampled-branch enclosures are disjoint for all six weight choices at each tested temperature through \(10{,}000\) K, but separate for only two of six at \(30{,}000\) K and none of six from \(50{,}000\) K onward. At \(10^6\) K the original equal-size, quadrature-weighted masses are 0.1177 and 0.1349. As \(T\to0^+\), the same convention gives limiting masses 0 and \(1/3\), respectively. As \(T\to\infty\), both laws converge to the chosen reference measure; the common favorable mass is 0.1273 for equal size priors and spacing quadrature, not for every prior or spacing measure. These extremes are formal limits of the finite-grid reweighting, not physical temperatures for intact hydrogen chains.

## 5. Charge-one benchmark: angular selectivity and correlation

Section S1 of the Supplementary Material studies a clamped proton approaching \(\mathrm H_2\), with two electrons retained in both the precursor and product. At each site \(y\) the calculations share a finite basis \(B\), with the site's functions ghosted in the precursor. Thus the projected precursor energy \(U_-^{(B)}(d;y)\) can depend on \(y\), even though its physical Hamiltonian and the exact \(U_-(d)\) in Section 2 do not. This dependence disappears in the complete-basis limit, where ghost functions do not enlarge the variational space. A distribution on sites therefore acts on a specified response surface, which can change with the electronic approximation. The Gaussian-basis integrals and finite-basis FCI diagonalization follow established methods [7–9]. This is not the helium formation gain in (7).

In the smaller \(s\)-only bases at bond length \(d=2\) bohr, the midpoint gain has opposite signs in UHF and FCI. With added Cartesian polarization lobes the FCI gain there is \(-0.00046\) Ha; the small magnitude precludes a complete-basis sign claim. At \(d=1.4\), moving off-axis by 0.8 bohr instead gives \(+0.02928\) Ha compared with \(-0.44683\) Ha at the midpoint. A separate scan varies the angular geometry at fixed proton–source distances \(a=1.6\) bohr. The angle at the source, \(\theta=2\arcsin[d/(2a)]\), changes together with the host bond length \(d\); this is not an angle-only perturbation. From \(51.9^\circ\) to \(139.3^\circ\) the polarized FCI gain changes from 0.15540 to 0.22315 Ha although the bare source repulsion \(2/a\) is fixed.

The quoted \(0.068\) Ha variation is from the enlarged polarized basis (Supplementary Material, Sec. S1.4). The separate \(4s\)-only calculation (Sec. S1.3) gives a variation of about \(0.064\) Ha.

**Random versus best site on the map.** Uniformly weighting the sampled points of the symmetry-reduced quadrant gives favorable masses \(23/38,\ 25/37,\ 30/38\) at \(d=1.4,2,3\) bohr. Searching the same grid gives at least one favorable site at each bond length, with best sampled gains \(0.15557,\ 0.18904,\ 0.22779\) Ha. This compares random and optimal selection *within the same finite candidate set*. Equal grid weights are not uniform three-dimensional volume weights, which would require a sampling region and, in cylindrical coordinates, the radial Jacobian. No continuous optimum or thermal site probability is inferred.

## 6. Conclusions

On the extended helium-defect grid, changing the preparation weights changes how much of the gain distribution lies above zero, even when the sampled UHF branches are varied on the refined part of the grid. Reporting that mass and the magnitude of the upper tail separately distinguishes how often favorable gains occur under the chosen law from how large the upper gains are on the grid. The helium fragment check changes one favorable sign and neither the branch analysis nor that check controls errors from the chain calculations. The separate proton benchmark shows that the two distances to the inserted proton do not determine the gain across the host geometries tested. Neither study supports a bulk or size extrapolation.

The complementary Born-law result converts the extensive occupation moment into a size-uniform tail bound seen by a uniformly selected proton. It does not require a ground-state eigenvector. Neither clamped study samples the Born law; the bound does not control crowding or the signed charge moment at the fixed source, and does not settle the charge-two insertion problem.

## Supplementary Material

See the Supplementary Material for the clamped-proton benchmark and the helium-grid sensitivity analysis, and the Auxiliary Supplementary Material for the full scripts, CSV data, and reproduction instructions.

## Author Declarations

### Conflict of Interest

The author declares no conflict of interest.

## Data Availability

The data and code supporting the numerical results are included as listings in the Auxiliary Supplementary Material. No external repository or separate archive is required.

## References

1. A. Villar García, “A Uniform Bound on Proton Insertion in Finite Coulomb Systems with Mobile, Labeled Nuclei,” *Journal of Mathematical Physics*, manuscript no. JMP26-AR-03716 (under review).
2. A. Villar García, “Nuclear insertion in mobile Coulomb systems: Ionization budgets and higher-charge bounds,” *Journal of Mathematical Physics*, manuscript no. JMP26-AR-03728 (under review).
3. A. Villar García, “The Charge-Two Insertion Problem: Short-range stability and particle restoration in hydrogen,” *Journal of Mathematical Physics*, manuscript no. JMP26-AR-03755 (under review).
4. C. Hainzl, M. Lewin, and J. P. Solovej, “The thermodynamic limit of quantum Coulomb systems. Part II. Applications,” *Advances in Mathematics* **221**, 488–546 (2009), [doi:10.1016/j.aim.2008.12.011](https://doi.org/10.1016/j.aim.2008.12.011).
5. E. H. Lieb and W. E. Thirring, “Inequalities for the moments of the eigenvalues of the Schrödinger Hamiltonian and their relation to Sobolev inequalities,” in *Studies in Mathematical Physics*, Princeton University Press, pp. 269–303 (1976).
6. S. F. Boys and F. Bernardi, “The calculation of small molecular interactions by the differences of separate total energies. Some procedures with reduced errors,” *Molecular Physics* **19**, 553–566 (1970). [doi:10.1080/00268977000101561](https://doi.org/10.1080/00268977000101561).
7. S. F. Boys, “Electronic wave functions. I. A general method of calculation for the stationary states of any molecular system,” *Proceedings of the Royal Society A* **200**, 542–554 (1950). [doi:10.1098/rspa.1950.0036](https://doi.org/10.1098/rspa.1950.0036).
8. W. J. Hehre, R. F. Stewart, and J. A. Pople, “Self-Consistent Molecular-Orbital Methods. I. Use of Gaussian Expansions of Slater-Type Atomic Orbitals,” *The Journal of Chemical Physics* **51**, 2657–2664 (1969). [doi:10.1063/1.1672392](https://doi.org/10.1063/1.1672392).
9. T. Helgaker, P. Jørgensen, and J. Olsen, *Molecular Electronic-Structure Theory* (Wiley, Chichester, 2000).
