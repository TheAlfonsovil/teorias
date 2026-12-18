# Supplementary Material: Coulomb insertion

**Alfonso Villar García**  
Independent Researcher, Santiago de Compostela, A Coruña, Spain

Supplementary material for *Coulomb insertion: Preparation-dependent statistics and geometry*.

## S1. Geometric selectivity and electronic correlation in clamped proton insertion

We compare unrestricted Hartree–Fock (UHF) with finite-basis full configuration interaction (FCI) for a clamped proton approaching \(\mathrm H_2\), with two electrons retained in both systems. Displacing the source off the bond axis can reverse the sign of the vertical gain. At two fixed source–proton distances of 1.6 bohr, the FCI gain still changes from 0.145 to 0.209 hartree as the host bond is stretched. Thus the two source distances alone do not determine the gain even in a three-center system. One nearly neutral midpoint response changes sign between UHF and FCI in both bases tested. This is a charge-one benchmark, not a validation of the favorable helium tail in larger chains.

### S1.1 Comparison

The ensemble study described in the main manuscript changes all chain distances simultaneously. To isolate a geometric question without attempting the charge-two problem, place two protons at \((\pm d/2,0,0)\) and an inserted proton at \(y\). Let \(U_-^{(B)}(d;y)\) and \(U_+^{(B)}(d;y)\) be the finite-basis energies including nuclear repulsion, with charges \((1,1,0)\) and \((1,1,1)\), respectively. Both systems have two electrons and share the same basis at each \(y\). In the precursor only the basis depends on \(y\); the exact precursor Hamiltonian is unchanged and the complete-basis energy is independent of \(y\). The vertical gain in this calculation is \(X^{(B)}(d,y)=U_-^{(B)}(d;y)-U_+^{(B)}(d;y)\); positive means favorable, not necessarily dynamically accessible. This is neither an optimized molecular proton affinity nor a spectral assertion about mobile nuclei [1,2].

### S1.2 Electronic and geometric protocol

At each of the three sites use normalized primitive \(s\) Gaussians with exponents \(0.16885540,0.62391373,3.42525091\) (3s), and add 0.075 per center in the nested 4s basis [5]. The electronic spatial orbitals are obtained by symmetric-metric orthogonalization after discarding overlap eigenvalues below \(10^{-9}\). Integrals are evaluated for vector positions using standard Gaussian-product and Boys-function formulas [4, 6] as implemented in the companion study [3]. In the sector with one alpha and one beta electron, the Hamiltonian in the product basis has entries

$$
H_{pq,rs}=h_{pr}\delta_{qs}+\delta_{pr}h_{qs}+(pr|qs).
$$

For this spin-independent Hamiltonian, every singlet and triplet multiplet has a representative in the \(M_S=0\) sector. Diagonalizing this matrix and adding the nuclear repulsion therefore gives the lowest energy over the full two-electron finite basis [6]. The UHF comparison uses the same integrals and the three-start search of [3]; no claim of a certified UHF minimum is made. If \(\delta_\pm=U_\pm^{\rm UHF}-U_\pm^{\rm FCI}\), then \(X_{\rm FCI}-X_{\rm UHF}=\delta_+-\delta_-\). Neither variational inequality on its own fixes the sign of the gain correction.

The design includes \(d=1.4,2,3\) bohr with midpoint, axial displacement \(0.25\) bohr, perpendicular displacement \(0.8\) bohr, and an exterior site 1.5 bohr beyond the right proton. A separate test fixes both source–proton distances at \(a=1.6\) bohr by taking \(y=(0,\sqrt{a^2-d^2/4},0)\). Then the bare source repulsion \(2/a\) is constant, and the original proton pair's repulsion cancels from \(X^{(B)}\) at each \(d\). The angle and host bond length vary together: this is neither an angle-only perturbation nor a test of far-away spectators.

### S1.3 Results

Table S1 lists selected gains in the \(4s\) basis.

| Host bond (bohr) | Site | UHF | FCI |
| ---: | --- | ---: | ---: |
| 1.4 | midpoint | -0.4430 | -0.4447 |
| 1.4 | axial | -0.8368 | -0.8380 |
| 1.4 | off-axis | +0.0238 | +0.0217 |
| 2.0 | midpoint | +0.0048 | -0.0027 |
| 1.4 | both distances 1.6 | +0.1430 | +0.1449 |
| 2.0 | both distances 1.6 | +0.1815 | +0.1760 |
| 3.0 | both distances 1.6 | +0.2363 | +0.2089 |

Table S1. Selected counterpoise-corrected insertion gains (Ha) in the \(4s\) basis.

On this grid the off-axis gain at \(d=1.4\) is favorable under both electronic methods, while the midpoint and closer axial placement are not. The small \(d=2\) midpoint sign reversal between methods occurs in both bases. It remains too small to resolve at the complete-basis level with two compact \(s\)-only bases. In the fixed-distance test the FCI gain increases by about 0.064 Ha between the two endpoint bonds in 4s (0.066 Ha in 3s). A descriptor consisting only of source-distance counts or radial source repulsion cannot capture that variation in this model.

### S1.4 Polarized geometric map

This calculation repeats the fixed-radius comparison of S1.3 in an enlarged basis. At the endpoint bond lengths, the gain changes by \(0.06775\) Ha in the polarized basis, versus about \(0.064\) Ha in the \(4s\)-only basis. The main manuscript quotes the polarized result.

To add angular flexibility, augment each 4s center by three normalized antisymmetric pairs of primitive \(s\) lobes, displaced by \(\pm\delta\) along each Cartesian axis with common exponent 0.6. As \(\delta\to0\) the normalized difference approaches a Cartesian \(p\) Gaussian. Only the antisymmetric combinations enter the basis; the displaced centers carry no nuclear charge. The calculation orthogonalizes the contracted metric and transforms the one- and two-electron integrals before finite-basis FCI. Using \(\delta=0.08\) and \(0.04\) bohr tests the lobe representation, not convergence of the radial or higher-angular-momentum basis.

For \(d=1.4,2,3\) bohr and \(y=(x,h,0)\), the map uses \(x\in\{0,0.25,0.5,0.75,\allowbreak 1,1.25,1.5,2\}\) and \(h\in\{0,0.4,0.8,1.2,1.6\}\) bohr; sites within 0.3 bohr of a proton are omitted. Reflection and axial symmetry allow this quadrant to represent sampled geometries on the other side of the bond. It is not an integration grid for the full spatial volume. We also compute the three fixed-radius angles \(\theta=2\arcsin(d/3.2)\).

| \(d\) (bohr) | Favorable map points | Best sampled \((x,h)\) | Best gain (Ha) | Fixed-radius gain (Ha) |
| ---: | ---: | ---: | ---: | ---: |
| 1.4 | 23/38 | (0, 1.6) | 0.15557 | 0.15540 |
| 2.0 | 25/37 | (0, 1.6) | 0.18904 | 0.19041 |
| 3.0 | 30/38 | (0, 0.8) | 0.22779 | 0.22315 |

Table S2. Finite-grid and fixed-radius FCI gains in the polarized basis (\(\delta=0.04\) bohr).

Table S2 uses \(\delta=0.04\). Across the 116 geometries (including the separate fixed-radius family), halving \(\delta\) changes the gain by at most \(2.17\times10^{-5}\) Ha and preserves all sampled signs. This does not certify any continuous zero contour or stationary site. It tests stability against the lobe approximation at one \(p\) exponent; it does not certify a complete-basis sign.

### S1.5 Scope

The study establishes a controlled finite-basis example of geometry and correlation changing a vertical gain. It does not sample a thermal law, estimate a population tail, or settle complete-basis accuracy. It gives neither a collective-size trend nor a correlation correction for the helium pilot.

The Auxiliary Supplementary Material gives the benchmark scan data, complete scripts, and reproduction instructions.

## S2. Sensitivity to temperature and reference weights on the helium grid

We reuse the 42 geometries and electronic energies of main-text Sec. 4, with no new electronic calculations. At each tested finite reference temperature, both Boltzmann laws use the same size prior and spacing measure. We first normalize the spacing weights within each size, including the Boltzmann factor, and then average the resulting conditional favorable masses with the normalized size prior. We cross three size priors, \(p(M)\propto 1/M,1,M\), which favor smaller sizes, weight sizes equally, or favor larger sizes, with two spacing measures: the original spacing quadrature and equal weights per sampled point. Equal point weights give denser parts of the grid more weight per unit spacing; neither choice defines a physical preparation. For each combination we also recompute the sampled-branch enclosure of main-text Sec. 4.3 using the chosen spacing measure and size prior, leaving the energies at \(d\le3\) fixed as in that test.

The finite temperatures form a roughly logarithmic sensitivity sweep, not a range of claimed physical temperatures. Table S3 shows the equal-size-prior and spacing-quadrature baseline. Its endpoint columns test whether the pure-host and doped enclosures are separated; the last column counts disjoint enclosures across all six prior/measure combinations.

| \(T\) (K) | Pure-host mass | Doped mass | Pure upper | Doped lower | Disjoint / 6 |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 500 | \(5.437\times10^{-112}\) | 0.3333 | \(3.738\times10^{-37}\) | \(1.079\times10^{-13}\) | 6 |
| 1,000 | \(7.526\times10^{-57}\) | 0.3340 | \(3.917\times10^{-19}\) | \(1.897\times10^{-7}\) | 6 |
| 3,000 | \(4.339\times10^{-20}\) | 0.3630 | \(3.917\times10^{-7}\) | 0.002716 | 6 |
| 5,000 | \(9.765\times10^{-13}\) | 0.3756 | \(8.515\times10^{-5}\) | 0.01665 | 6 |
| 7,500 | \(4.652\times10^{-9}\) | 0.3749 | 0.001109 | 0.03565 | 6 |
| 10,000 | \(3.246\times10^{-7}\) | 0.3685 | 0.003824 | 0.04747 | 6 |
| 15,000 | \(2.365\times10^{-5}\) | 0.3457 | 0.01323 | 0.05616 | 4 |
| 20,000 | \(2.117\times10^{-4}\) | 0.3183 | 0.02599 | 0.05683 | 4 |
| 30,000 | \(2.017\times10^{-3}\) | 0.2725 | 0.05690 | 0.05392 | 2 |
| 50,000 | 0.01273 | 0.2227 | 0.1181 | 0.05023 | 0 |
| 75,000 | 0.03110 | 0.1950 | 0.1737 | 0.04895 | 0 |
| 100,000 | 0.04715 | 0.1807 | 0.2095 | 0.04865 | 0 |
| 250,000 | 0.09043 | 0.1529 | 0.2845 | 0.04837 | 0 |
| 500,000 | 0.1084 | 0.1415 | 0.3105 | 0.04782 | 0 |
| 1,000,000 | 0.1177 | 0.1349 | 0.3232 | 0.04723 | 0 |

Table S4. Nominal favorable masses at 10,000 K and 1,000,000 K. Sampled-branch intervals are disjoint in all six weighting combinations at 10,000 K and none at 1,000,000 K.

| \(T\) (K) | \(p(M)\) proportional to | Spacing measure | Pure-host mass | Doped mass | Disjoint / 6 |
| ---: | ---: | --- | ---: | ---: | ---: |
| 10,000 | \(1/M\) | Quadrature | \(1.972\times10^{-7}\) | 0.1916 | 6 |
| 10,000 | \(1\) | Quadrature | \(3.246\times10^{-7}\) | 0.3685 | 6 |
| 10,000 | \(M\) | Quadrature | \(3.749\times10^{-7}\) | 0.5105 | 6 |
| 10,000 | \(1/M\) | Equal points | \(3.136\times10^{-7}\) | 0.1891 | 6 |
| 10,000 | \(1\) | Equal points | \(5.183\times10^{-7}\) | 0.3595 | 6 |
| 10,000 | \(M\) | Equal points | \(6.015\times10^{-7}\) | 0.4903 | 6 |
| 1,000,000 | \(1/M\) | Quadrature | 0.05514 | 0.06320 | 0 |
| 1,000,000 | \(1\) | Quadrature | 0.1177 | 0.1349 | 0 |
| 1,000,000 | \(M\) | Quadrature | 0.1802 | 0.2063 | 0 |
| 1,000,000 | \(1/M\) | Equal points | 0.06261 | 0.07231 | 0 |
| 1,000,000 | \(1\) | Equal points | 0.1332 | 0.1537 | 0 |
| 1,000,000 | \(M\) | Equal points | 0.2027 | 0.2338 | 0 |

Table S5. Exact \(T\to0^+\) and \(T\to\infty\) limits of nominal favorable mass. For \(T\to0^+\), within each size the measure is restricted to minima of the corresponding reference energy and renormalized there, retaining the relative base spacing weights when minima are degenerate. For \(T\to\infty\), the common law is the selected spacing measure within each size.

| Limit | \(p(M)\) proportional to | Spacing measure | Pure-host mass | Doped mass |
| --- | ---: | --- | ---: | ---: |
| \(T\to0^+\) | \(1/M\) | Quadrature | 0 | 0.1837 |
| \(T\to0^+\) | \(1\) | Quadrature | 0 | 0.3333 |
| \(T\to0^+\) | \(M\) | Quadrature | 0 | 0.4286 |
| \(T\to0^+\) | \(1/M\) | Equal points | 0 | 0.1837 |
| \(T\to0^+\) | \(1\) | Equal points | 0 | 0.3333 |
| \(T\to0^+\) | \(M\) | Equal points | 0 | 0.4286 |
| \(T\to\infty\) | \(1/M\) | Quadrature | 0.05952 | 0.05952 |
| \(T\to\infty\) | \(1\) | Quadrature | 0.1273 | 0.1273 |
| \(T\to\infty\) | \(M\) | Quadrature | 0.1951 | 0.1951 |
| \(T\to\infty\) | \(1/M\) | Equal points | 0.06706 | 0.06706 |
| \(T\to\infty\) | \(1\) | Equal points | 0.1429 | 0.1429 |
| \(T\to\infty\) | \(M\) | Equal points | 0.2177 | 0.2177 |

The nominal doped mass exceeds the pure-host mass in all 90 tested finite-temperature combinations. At 10,000 K the nominal doped mass ranges from 0.1891 to 0.5105, with the size prior having a larger effect than the spacing measure. The nominal ordering persists throughout the tested sweep, but the sampled-branch test ceases to certify separation: the number of disjoint enclosures across all six weighting choices is \(6,6,6,6,6,6,4,4,2,0,0,0,0,0,0\), in the temperature order in Table S3. Overlap does not imply a reversal; it means the sampled-branch stress test does not certify the ordering.

The \(T\to0^+\) and \(T\to\infty\) entries are exact limits of the finite-grid weighting formulas, not attainable temperatures. In particular, \(T\to\infty\) gives the common reference measure selected by the size prior and spacing rule, so 0.1273 is specific to equal size weights and spacing quadrature. A logarithmic temperature axis can approach but cannot contain infinity; the limiting row is evaluated separately. At \(10^6\) K, \(k_{\rm B}T\) is about 86 eV, far beyond atomic binding-energy scales, so the high-temperature sweep is a formal sensitivity analysis of fixed clamped geometries, not a model of intact hydrogen chains in thermal equilibrium. None of these grid-weighted quantities is a physical formation probability or continuous-geometry estimate. The reproduction output includes both endpoints for all 90 finite-temperature combinations and the two limits for all six weighting schemes.

## References

1. A. Villar García, “A Uniform Bound on Proton Insertion in Finite Coulomb Systems with Mobile, Labeled Nuclei,” *Journal of Mathematical Physics*, manuscript no. JMP26-AR-03716 (under review).
2. A. Villar García, “Nuclear insertion in mobile Coulomb systems: Ionization budgets and higher-charge bounds,” *Journal of Mathematical Physics*, manuscript no. JMP26-AR-03728 (under review).
3. A. Villar García, “The Charge-Two Insertion Problem: Short-range stability and particle restoration in hydrogen,” *Journal of Mathematical Physics*, manuscript no. JMP26-AR-03755 (under review).
4. S. F. Boys, “Electronic wave functions. I. A general method of calculation for the stationary states of any molecular system,” *Proceedings of the Royal Society A* **200**, 542–554 (1950). [doi:10.1098/rspa.1950.0036](https://doi.org/10.1098/rspa.1950.0036).
5. W. J. Hehre, R. F. Stewart, and J. A. Pople, “Self-Consistent Molecular-Orbital Methods. I. Use of Gaussian Expansions of Slater-Type Atomic Orbitals,” *The Journal of Chemical Physics* **51**, 2657–2664 (1969). [doi:10.1063/1.1672392](https://doi.org/10.1063/1.1672392).
6. T. Helgaker, P. Jørgensen, and J. Olsen, *Molecular Electronic-Structure Theory* (Wiley, Chichester, 2000).
