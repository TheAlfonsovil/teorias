# Coulomb insertion at a prescribed electron chemical potential

**Alfonso Villar García**  
Independent Researcher, Santiago de Compostela, A Coruña, Spain

## Abstract

We analyze nuclear insertion in finite Coulomb systems in vacuum, allowing net charge without a compensating background. The precursor and product independently minimize over electron counts at the same chemical potential, measured relative to a free electron at rest. Coulomb form bounds reduce each zero-temperature minimization to finitely many sectors, uniformly on compact negative chemical-potential intervals. The insertion gain is the difference of the two lower envelopes: it need not be concave, its slope away from crossings gives the change in electron count, and it is bracketed by the fixed-count gains at the two selected counts. For clamped nuclei, we establish uniform recovery of the vacuum gain on compact negative chemical-potential intervals by taking zero temperature in a Dirichlet box before removing the walls, together with recovery of the selected electron counts away from vacuum crossings. No infinite-volume defect free energy at positive temperature is established.

**Keywords:** Coulomb systems; electron chemical potential; charge-state transitions; grand potential; finite-temperature partition function; ionization

## 1. Definition and vacuum reference

Let \(E_-(N),E_+(N)\) be spectral bottoms of two finite vacuum Coulomb systems, before and after adding one nucleus; each pair at \(N\) has the same \(N\) electrons. Use the same zero of energy for a free electron at rest in both systems. Electrons are antisymmetric with spin; nuclear charges are bounded and the nuclei may be clamped or mobile. There is no compensating background. For chemical potential \(\mu\), define

$$
\Omega_\pm(\mu)=\inf_{N\in\mathbb N_0}\{E_\pm(N)-\mu N\},\qquad
S_{\rm res}(\mu)=\Omega_-(\mu)-\Omega_+(\mu).
$$

The comparison is a zero-temperature particle-number selection rule, not the Gibbs free energy of a cluster plus an explicit reservoir. In either system, take a compactly supported form trial near \(E(N)\) and add a normalized electron packet far from its support and from the clamped nuclei, if any. The packet can be dilated to make its kinetic energy arbitrarily small and translated farther out to make its interactions vanish. Antisymmetrization across the disjoint supports preserves the normalized trial energy comparison. This gives \(E(N+1)\le E(N)\), hence \(E(N)-\mu N\le E(0)-\mu N\to-\infty\) for \(\mu>0\). We restrict to \(\mu<0\); the argument below does not address attainment at \(\mu=0\).

Ensemble density-functional theory relates changes in electron count to chemical-potential thresholds for a given external potential [8]. Grand-canonical electrochemistry uses fixed-potential comparisons in the presence of an electrolyte [9]; charged-defect thermodynamics treats charge selection relative to the Fermi level of a crystalline host [10]. Here the systems can carry net charge without either a host medium or a compensating background. The variational envelope is standard. The point of the analysis is to justify the reduction from infinitely many electron sectors for these vacuum Hamiltonians (Sec. 2), relate the difference of the two envelopes to fixed-count insertion gains (Sec. 3), and control the box-to-vacuum passage for clamped nuclei (Sec. 5). This last limit keeps the nuclei fixed and concerns an unscaled energy difference, not a bulk free energy per unit volume [11].

## 2. Finiteness and charge switches

Let \(L\) be the number of nuclei in the given sector and \(d(x)\) the distance to the nearest one. At fixed distinct nuclear positions \(R_1,\ldots,R_L\), Baxter's Coulomb inequality bounds the full potential, including nuclear repulsion, below by \(-A\sum_i d(x_i)^{-1}\), with \(A\) depending on the charge bound [6]. For \(\eta>0\), split \(A/d\le\eta+W\), where \(W=(A/d-\eta)_+\). Explicitly,

$$
W(x)^{5/2}
=\max_{1\le a\le L}\left(\frac{A}{|x-R_a|}-\eta\right)_+^{5/2}
\le\sum_{a=1}^L\left(\frac{A}{|x-R_a|}-\eta\right)_+^{5/2}.
$$

Therefore \(\int W^{5/2}\le L\int_{\mathbb R^3}(A/|x|-\eta)_+^{5/2}\,dx<\infty\). The Lieb–Thirring inequality [7] bounds \(T_e/2-\sum_i W(x_i)\) below by \(-C_{\eta,A}L\) on the electronic antisymmetric space, with the fixed spin multiplicity absorbed into \(C_{\eta,A}\). Thus the kinetic energy \(T_e\) and full potential \(V\) satisfy the form bound

$$
T_e+V\ge \tfrac12 T_e-\eta N-C_{\eta,A}L.
$$

The estimate is uniform in nuclear positions; for mobile nuclei apply it to each electronic slice at almost every nuclear configuration and retain the nonnegative nuclear kinetic energy. With no nuclei there is only nonnegative free electronic energy. In either case \(E(N)\ge-\eta N-C_{\eta,A}L\). On an interval with \(\mu\le-\delta<0\), choose \(\eta=\delta/2\). Then \(E(N)-\mu N\ge\delta N/2-C_{\delta/2,A}L\). The count \(N=0\) gives the finite trial value \(E(0)\), so counts with \(\delta N/2>E(0)+C_{\delta/2,A}L\) cannot minimize. The infimum is therefore attained over one finite list on the entire interval; no sector needs to have a bound-state eigenvector. A finite minimum of affine functions is continuous, concave and piecewise affine. A unique minimizing line has a strict gap to the other lines in that list and hence remains minimizing in a neighborhood. Where both selected counts \(N_\pm\) are unique, differentiation gives

$$
S_{\rm res}'(\mu)=N_+-N_-.
$$

Thus the slope counts the net electrons selected upon insertion at the same chemical potential: \(N_+-N_->0\) means uptake from the reservoir, and \(N_+-N_-<0\) means release. A switch between \(N\) and \(N'\) requires \(\mu=[E(N')-E(N)]/(N'-N)\) and that their common affine value is minimal among *all* counts. Adjacent-sector ionization thresholds alone need not describe an envelope without a separate convexity statement.

As \(\mu\) increases, each selected count can only jump upward, by concavity of its own envelope. But the slope jump of \(S_{\rm res}\) is \(\Delta N_+-\Delta N_-\): a product-only switch increases the slope, a precursor-only switch decreases it, and simultaneous equal jumps leave it unchanged. Thus the difference does not inherit concavity, as the clamped-proton example in Sec. 4.1 shows. The illustrative example in Sec. 4.2 exhibits both signs of slope jump.

## 3. Relation to fixed-count comparisons and site selection

Write \(S_N=E_-(N)-E_+(N)\). Inserting \(N_+\) as a trial count for \(\Omega_-\), and \(N_-\) for \(\Omega_+\), gives

$$
 S_{N_-}\ \le\ S_{\rm res}(\mu)\ \le\ S_{N_+}.
$$

For the lower bound, \(\Omega_+\le E_+(N_-)-\mu N_-\) while \(\Omega_-=E_-(N_-)-\mu N_-\). For the upper bound the inequality is \(\Omega_-\le E_-(N_+)-\mu N_+\) while \(\Omega_+=E_+(N_+)-\mu N_+\). This works for any choice of minimizers at ties. In particular, if they share a minimizing count then the reservoir gain equals the fixed-count gain there. A bound proved under particular fixed-count hypotheses [1,2] cannot be transferred to the reservoir comparison without checking those hypotheses on the selected sector used in the bound. A nucleus free to escape gives \(S_N\ge0\), hence \(S_{\rm res}\ge0\); a prescribed site need not.

For fixed host geometry, suppose all candidate sites \(y\) use the same precursor \(E_-(N)\). Then optimizing the reservoir gain over sites is equivalent to minimizing \(E_+(N,y)-\mu N\) jointly in \((y,N)\):

$$
\sup_y\big[\Omega_-(\mu)-\inf_N(E_+(N,y)-\mu N)\big]
=\Omega_-(\mu)-\inf_{(y,N)}(E_+(N,y)-\mu N).
$$

This identity does not assign a probability to a site or guarantee that a minimizing site exists. It also does not justify changing the precursor discretization with \(y\) and treating it as the same reference. Site statistics under a specified geometrical law are a separate question; the present identity makes no probabilistic statement about site selection.

## 4. Charge-switching examples

### 4.1 A clamped proton in vacuum

Start with no nuclei and insert a clamped proton. The precursor has \(E_-(N)=0\) at every count, so at \(\mu<0\) it selects \(N_-=0\). The product has \(E_+(0)=0\), \(E_+(1)=-1/2\) Ha, and \(E_+(2)=-1/2-A_{\rm H}\), where \(A_{\rm H}\) is the electron affinity in the infinite-nuclear-mass Hamiltonian. The hydride variational bound [3] gives \(A_{\rm H}>0\). Since this two-electron bottom is below the one-electron threshold, it has an eigenstate by the fixed-nuclei HVZ theorem [4]. The sum of two one-electron Hamiltonians is at least \(-1\) Ha and the electron repulsion has strictly positive expectation in that eigenstate; hence \(A_{\rm H}<1/2\) Ha.

For \(N\ge3\), the fixed-nucleus bound \(N_{\rm c}<2Z+1=3\) excludes a bottom strictly below \(E_+(N-1)\) [5]: by HVZ such a bottom would be a bound eigenvalue below the ionization threshold. Separation gives \(E_+(N)\le E_+(N-1)\), so \(E_+(N)=E_+(2)\) for all \(N\ge2\). At negative chemical potential the counts \(N>2\) therefore cannot minimize. The exact gain is

$$
S_{\rm res}(\mu)=\max\{0,\ 1/2+\mu,\ 1/2+A_{\rm H}+2\mu\}
\qquad(\mu<0),
$$

in hartrees. The selected product is a bare proton for \(\mu<-1/2\), neutral hydrogen for \(-1/2<\mu<-A_{\rm H}\), and hydride for \(-A_{\rm H}<\mu<0\). Adjacent counts tie at the two switches; the respective slopes \(0,1,2\) count the electrons taken up upon insertion in this example.

### 4.2 Staggered switches of the precursor and product

Take the illustrative sector energies, in hartrees, for \(N=0,1,2,3\):

$$
\begin{aligned}
E_-&=(0,-1,-1.25,-1.35),\\
E_+&=(0,-1.50,-2.20,-2.40).
\end{aligned}
$$

This is a finite envelope example, not calculated Coulomb data. In either series, the difference between the line for \(N+1\) and that for \(N\) is \(E(N+1)-E(N)-\mu\). Since these differences increase with \(N\), a count between two successive switches is minimal against all counts, by summing the differences to its left or right. The resulting slopes are

Table: Minimizing electron counts in the precursor and product, and the corresponding insertion-gain slope on each open chemical-potential interval (Ha).

| Open interval for \(\mu\) (Ha) | \(N_-\) | \(N_+\) | \(S_{\rm res}'\) |
| --- | ---: | ---: | ---: |
| \((-\infty,-1.50)\) | 0 | 0 | 0 |
| \((-1.50,-1.00)\) | 0 | 1 | 1 |
| \((-1.00,-0.70)\) | 1 | 1 | 0 |
| \((-0.70,-0.25)\) | 1 | 2 | 1 |
| \((-0.25,-0.20)\) | 2 | 2 | 0 |
| \((-0.20,-0.10)\) | 2 | 3 | 1 |
| \((-0.10,0)\) | 3 | 3 | 0 |

At a listed boundary the corresponding adjacent counts tie. The gain is continuous, e.g. \(S_{\rm res}(-0.50)=0.70\) Ha, between the one-electron gain \(0.50\) Ha and the two-electron gain \(0.95\) Ha. For clamped added charge \(q\), the selected product-minus-precursor net charge in units of \(e\) is \(q-(N_+-N_-)\), not just \(q\).

![Charge-switching envelopes for the precursor and product (top) and their insertion gain (bottom). Vertical guides mark sector switches.](./charge_switch.svg){ width=85% }

In Figure 1, horizontal portions of the gain correspond to equal selected counts; rising portions correspond to uptake of one electron.

## 5. Finite temperature in a bounded box

For this section the nuclei are clamped and distinct. Let \(\Lambda\) be a bounded cube containing them, with Dirichlet electronic conditions. For either system and \(\beta>0\), define

$$
\Xi_\Lambda(\beta,\mu)=\sum_{N\ge0}\operatorname{Tr}_{N,\Lambda}e^{-\beta(H_{\Lambda,N}-\mu N)},
\qquad
\Phi_\Lambda=-\beta^{-1}\log\Xi_\Lambda.
$$

The trace is on the antisymmetric position-spin space and includes the \(N=0\) sector, with its nuclear repulsion. At fixed \(N\), the Coulomb terms are infinitesimally form bounded relative to the kinetic energy by the three-dimensional Hardy inequality in the electron-nucleus and relative electron-pair coordinates, followed by Cauchy–Schwarz. Thus the boxed form domain is the antisymmetric \(H^1_0\) domain (including spin), which embeds compactly in \(L^2\). Zero extension gives the form estimate of Sec. 2, \(H_{\Lambda,N}\ge T_{\Lambda,N}/2-\eta N-C_{\eta,A}L\). The min–max principle bounds each sector trace by the corresponding free trace times \(e^{\beta(\eta N+C_{\eta,A}L)}\). If \(\epsilon_j\) are the one-electron Dirichlet kinetic eigenvalues including spin multiplicity, summing over subsets of occupied orbitals gives

$$
\Xi_\Lambda(\beta,\mu)
\le e^{\beta C_{\eta,A}L}\prod_j\left(1+e^{\beta(\mu+\eta)-\beta\epsilon_j/2}\right)<\infty.
$$

The product is finite because the one-particle heat trace is finite on a bounded cube. This holds for every finite \(\mu\) at fixed volume. The boxed insertion gain is \(\Phi_{\Lambda,-}-\Phi_{\Lambda,+}\). For fixed box and \(\mu\), let \(b_\Lambda=\inf_N(E_\Lambda(N)-\mu N)\), finite by the same kinetic comparison or by finiteness of \(\Xi_\Lambda(\beta_0,\mu)\) at any \(\beta_0>0\). For \(\beta\ge\beta_0\), the trace estimates

$$
e^{-\beta b_\Lambda}\le\Xi_\Lambda(\beta,\mu)
\le e^{-(\beta-\beta_0)b_\Lambda}\Xi_\Lambda(\beta_0,\mu)
$$

give \(0\le b_\Lambda-\Phi_\Lambda\le[\log\Xi_\Lambda(\beta_0,\mu)+\beta_0b_\Lambda]/\beta\). The lower trace bound follows by taking sector ground energies approaching \(b_\Lambda\); the upper bound follows by splitting the exponential for each eigenvalue. For fixed \(\Lambda\) this error tends to zero uniformly on a compact interval \(I\) of negative chemical potentials: bound the trace at \(\max I\) and use \(b_\Lambda\le E_\Lambda(0)\). The error bound is not asserted to be uniform in volume.

Along nested cubes exhausting space, \(E_\Lambda(N)\downarrow E(N)\) at each fixed count by zero extension and compactly supported form trials. Let \(F\) be the finite list from Sec. 2 for \(I\), and set \(r_\Lambda=\max_{N\in F}[E_\Lambda(N)-E(N)]\). The same list suffices in every box containing the clamped nuclei: \(E_\Lambda(N)\ge E(N)\) and \(E_\Lambda(0)=E(0)\). Testing a vacuum minimizing count gives \(0\le b_\Lambda(\mu)-\Omega(\mu)\le r_\Lambda\to0\) uniformly on \(I\). Let \(K\subset I\) be compact and suppose the vacuum minimizer \(N_*(\mu)\) is unique for every \(\mu\in K\). Define its uniform gap to every other candidate line by

$$
\gamma_K=\inf_{\mu\in K}\ \min_{N\in F\setminus\{N_*(\mu)\}}
\left[(E(N)-\mu N)-(E(N_*(\mu))-\mu N_*(\mu))\right],
$$

with \(\gamma_K=+\infty\) if \(F\) contains no competitor. Finiteness of \(F\) and uniqueness at every point of the compact set imply \(\gamma_K>0\). For any box with \(r_\Lambda<\gamma_K\), the box energy of each competitor exceeds that of the vacuum minimizer: its vacuum excess is at least \(\gamma_K\), while the minimizing sector's box correction is at most \(r_\Lambda\). Hence \(N_*(\mu)\) remains the unique boxed minimizer throughout \(K\). Apply this argument separately to the precursor and product; on compact sets avoiding both systems' vacuum crossings, both selected counts stabilize. Together with the uniform energy estimate above, this gives uniform recovery of the vacuum insertion gain by taking zero temperature **first**, then removing the walls.

At fixed positive temperature the vacuum one-electron trace is already infinite: choose infinitely many disjoint translates of one normalized smooth packet outside the nuclear region. Its energy expectations are uniformly bounded above, including fixed nuclear repulsion; Jensen's inequality in the spectral measure gives a positive common lower bound on each diagonal matrix element of the heat operator. The sum over this orthonormal family diverges. A finite-volume **difference** could behave differently from its two traces, but no cancellation or thermodynamic limit of that difference is proved here. No explicit electron reservoir is simulated.

## Data and code availability

The Supplementary Material contains the complete Python script and its reference output. With Python 3.8 or later, run `python reproduce.py` from the manuscript folder to reproduce the four-sector illustrative switch table and regenerate the SVG source of Figure 1. This script checks only that finite illustrative example; the analytical results are established in the manuscript and are not numerically tested by the script.

## Conflict of interest

The author declares no conflict of interest.

## References

1. A. Villar García, “A Uniform Bound on Proton Insertion in Finite Coulomb Systems with Mobile, Labeled Nuclei,” *Journal of Mathematical Physics*, manuscript no. JMP26-AR-03716 (under review).
2. A. Villar García, “Nuclear insertion in mobile Coulomb systems: Ionization budgets and higher-charge bounds,” *Journal of Mathematical Physics*, manuscript no. JMP26-AR-03728 (under review).
3. S. Chandrasekhar, “Some Remarks on the Negative Hydrogen Ion and its Absorption Coefficient,” *Astrophysical Journal* **100**, 176 (1944). [doi:10.1086/144654](https://doi.org/10.1086/144654).
4. B. Simon, “Geometric Methods in Multiparticle Quantum Systems,” *Communications in Mathematical Physics* **55**, 259–274 (1977). [doi:10.1007/BF01614550](https://doi.org/10.1007/BF01614550).
5. E. H. Lieb, “Bound on the Maximum Negative Ionization of Atoms and Molecules,” *Physical Review A* **29**, 3018–3028 (1984). [doi:10.1103/PhysRevA.29.3018](https://doi.org/10.1103/PhysRevA.29.3018).
6. E. H. Lieb and R. Seiringer, *The Stability of Matter in Quantum Mechanics* (Cambridge University Press, Cambridge, 2009).
7. E. H. Lieb and W. E. Thirring, “Inequalities for the moments of the eigenvalues of the Schrödinger Hamiltonian and their relation to Sobolev inequalities,” in *Studies in Mathematical Physics* (Princeton University Press, Princeton, 1976), pp. 269–303.
8. J. P. Perdew, R. G. Parr, M. Levy, and J. L. Balduz, Jr., “Density-functional theory for fractional particle number: Derivative discontinuities of the energy,” *Physical Review Letters* **49**, 1691–1694 (1982), [doi:10.1103/PhysRevLett.49.1691](https://doi.org/10.1103/PhysRevLett.49.1691).
9. R. Sundararaman, W. A. Goddard III, and T. A. Arias, “Grand canonical electronic density-functional theory: Algorithms and applications to electrochemistry,” *Journal of Chemical Physics* **146**, 114104 (2017), [doi:10.1063/1.4978411](https://doi.org/10.1063/1.4978411).
10. C. Freysoldt, B. Grabowski, T. Hickel, J. Neugebauer, G. Kresse, A. Janotti, and C. G. Van de Walle, “First-principles calculations for point defects in solids,” *Reviews of Modern Physics* **86**, 253–305 (2014), [doi:10.1103/RevModPhys.86.253](https://doi.org/10.1103/RevModPhys.86.253).
11. C. Hainzl, M. Lewin, and J. P. Solovej, “The thermodynamic limit of quantum Coulomb systems. Part II. Applications,” *Advances in Mathematics* **221**, 488–546 (2009), [doi:10.1016/j.aim.2008.12.011](https://doi.org/10.1016/j.aim.2008.12.011).
