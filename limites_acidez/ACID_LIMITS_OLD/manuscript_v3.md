# Proton Insertion in Coulombic Matter: The Hydrogen Benchmark and Its Limits

**Alfonso Villar García**  
Independent Researcher

## Abstract

The ground-state energy of hydrogen sets a natural scale for proton binding, but does it bound the energy released when a proton is added to an existing chemical system? We distinguish the one-electron binding problem from the many-body insertion energy, defined as the difference between the ground-state energy of the protonated system and that of the separated reactants. The nonrelativistic hydrogen Hamiltonian gives a binding energy of approximately 13.6 eV. In contrast, gas-phase ion-pair thresholds give ground-state insertion energies of approximately −17.32 eV for hydride and −16.06 eV for fluoride. These comparisons are made at 0 K and do not rely on identifying room-temperature proton affinities with ground-state energies. Thus, the hydrogen energy cannot serve as a universal lower bound for chemical proton insertion when stable gas-phase anions are included. The corresponding logarithmic energy comparison at room temperature does not imply a bound on the Hammett acidity function. Whether a different lower bound exists for a specified class of Coulomb systems remains open here.

**Keywords:** proton insertion; proton affinity; gas-phase thermochemistry; hydrogen atom; Hammett acidity function; stability of matter

## 1. Introduction

Brønsted acidity describes proton donation to an acceptor. Its measurement therefore involves a reference, such as a solvent or an indicator base. The Hammett acidity function $H_0$, for example, describes the protonating power of a medium toward a class of indicators [1]. It is not a direct measurement of the energy of an isolated proton.

Referencing proton insertion to a free proton in vacuum poses a different question: how much energy can be released when a proton binds to an initially stable chemical species? Hydrogen provides an exact benchmark in a simple model, but the comparison with chemical protonation requires care. In hydrogen formation, the starting acceptor is a free electron. In chemical protonation, the electrons are already bound and the nuclei and electrons can reorganize. We formulate the distinction and test the proposed hydrogenic bound against two gas-phase reactions for which ground-state thresholds are available.

## 2. Ground-state insertion energy

Let $S$ be an isolated species with fixed electron number, nuclear composition and charge $q$ in units of the elementary charge. We take $S$ to have a bound ground state. The product, denoted $SH$, has one additional proton, the same number of electrons, and charge $q+1$. For a bound, fully relaxed product, the insertion energy per particle is

$$
\Delta E_{\mathrm{ins}}(S)
= E_0(SH)-E_0(S)-E_0(\mathrm{H}^+).
$$

Here $E_0$ is the internal ground-state energy with center-of-mass motion removed, using a common energy convention. For comparison with spectroscopic thresholds it includes nuclear motion and molecular zero-point energy; it is not merely the minimum of a clamped-nuclei electronic potential. We set $E_0(\mathrm{H}^+)=0$ for a proton at rest and at infinite separation. A negative value measures stabilization relative to that entrance channel. Zero is the separated-reactant reference, not a universal upper bound for a prescribed insertion process: a constrained configuration or a specified product above the entrance threshold can have a positive energy change.

For a finite species this quantity is a ground-state energy difference, not a bulk chemical potential or a finite-temperature reversible work. In the gas phase the standard molar proton affinity is $\mathrm{PA}(S,T)=-\Delta_{\mathrm r}H^\circ_{\mathrm{prot}}(T)$, and the standard molar gas-phase basicity is $-\Delta_{\mathrm r}G^\circ_{\mathrm{prot}}(T)$ [2]. At finite temperature the former includes thermal enthalpy corrections, and the latter also includes entropy. Neither is interchangeable with $\Delta E_{\mathrm{ins}}$.

## 3. The one-electron hydrogen benchmark

After separating center-of-mass motion, the nonrelativistic Coulomb Hamiltonian of a proton and an electron is

$$
\widehat H_{\mathrm{rel}}
=-\frac{\hbar^2}{2\mu}\nabla^2-\frac{k}{r},
\qquad
\mu=\frac{m_e m_p}{m_e+m_p},
\qquad
k=\frac{e^2}{4\pi\varepsilon_0}.
$$

For the normalized exponential $\psi_a(r)=(\pi a^3)^{-1/2}\exp(-r/a)$ with $a>0$,

$$
\langle \widehat H_{\mathrm{rel}}\rangle_a
= \frac{\hbar^2}{2\mu a^2}-\frac{k}{a}.
$$

Minimization gives $a=\hbar^2/(\mu k)$ and $E_{1s}=-\mu k^2/(2\hbar^2)$. At this value of $a$, the trial function is the nodeless $1s$ eigenfunction, so the result is exact for this Hamiltonian, not merely a variational estimate [3]. In the infinite-nuclear-mass limit, $a$ is the Bohr radius and $E_{1s}$ is minus one Rydberg (approximately −13.606 eV). With the proton's finite mass the energy is approximately −13.598 eV in the nonrelativistic model. Replacing the proton by a deuteron increases the reduced mass and deepens the binding by about 0.0037 eV in that model.

The competition between kinetic localization and Coulomb attraction explains the scale of atomic hydrogen binding. The result is a lower bound on the energy expectation for the *one-proton, one-electron Hamiltonian* relative to the free-particle threshold. It is not an inequality for differences between two many-body ground-state energies. In particular, an anion of net charge $-e$ need not contain only one electron: the net charge says nothing about how many electrons and nuclei participate in the binding and relaxation.

## 4. Hydride and fluoride: comparison at 0 K

For $\mathrm{H}^-+\mathrm{H}^+\to\mathrm{H}_2$ and $\mathrm{F}^-+\mathrm{H}^+\to\mathrm{HF}$, the separated proton and anion define the ion-pair dissociation threshold of the neutral product. The threshold from the molecular ground state is positive; reversing the process gives a negative insertion energy of the same magnitude. Table 1 distinguishes these ground-state quantities from the finite-temperature enthalpies tabulated by the NIST Chemistry WebBook [4,5].

**Table 1.** Gas-phase protonation enthalpies and ground-state insertion energies. Energies in eV are per protonation event.

| Protonation reaction | $\mathrm{PA}$ near 298 K (kJ/mol) | Ground-state ion-pair threshold (eV) | $\Delta E_{\mathrm{ins}}$ at 0 K (eV) |
| --- | ---: | ---: | ---: |
| $\mathrm{H}^-+\mathrm{H}^+\to\mathrm{H}_2$ | 1675.3 [4] | 17.32 [4,6] | −17.32 |
| $\mathrm{F}^-+\mathrm{H}^+\to\mathrm{HF}$ | $1555\pm5$ [5] | 16.06 [5] | −16.06 |

For $\mathrm H_2$, the spectroscopic 0 K threshold reported by Shiell et al. and reproduced in the WebBook is $139\,714.8\ \mathrm{cm}^{-1}$ [4,6]. For $\mathrm{HF}$, the WebBook gives a 0 K value of $370.422\ \mathrm{kcal\,mol^{-1}}$ in its entry citing Martin and Hepburn [5]. These convert to approximately 17.322 and 16.063 eV, respectively, using $1\ \mathrm{eV}\simeq8065.54\ \mathrm{cm}^{-1}$ and a molar equivalent of $96.485\ \mathrm{kJ\,mol^{-1}}$. The room-temperature proton affinities are listed separately and are not used to obtain the ground-state energies.

One way to see why these energies can exceed the hydrogen binding scale is to decompose the dissociation into atomic thresholds. Let $X$ be $\mathrm H$ or $\mathrm F$, let $D_0(XH)$ be the molecular ground-state dissociation energy into neutral atoms, and let $\mathrm{IE}(\mathrm H)$ and $\mathrm{EA}(X)$ be the ground-state hydrogen ionization energy and atomic electron affinity, respectively. With the electron energy cancelling between ionization and attachment,

$$
-\Delta E_{\mathrm{ins}}(X^-)
= D_0(XH)+\mathrm{IE}(\mathrm H)-\mathrm{EA}(X).
$$

The hydrogen ionization energy is only one term in the reaction energy. For these two species, the molecular bond contribution exceeds the atomic electron affinity, so the insertion releases more energy than forming hydrogen from a free proton and electron. The measured ground-state insertion energies fall below the proposed lower bound of −13.6 eV by about 3.7 eV for hydride and 2.5 eV for fluoride. Excluding anions would change the class of admissible systems; it would not establish the same bound for the remaining class.

## 5. What the logarithmic comparison with Hammett acidity means

For an indicator base $B$ and its conjugate acid $BH^+$, the operational Hammett expression is

$$
H_0=pK_a(BH^+)+\log_{10}\!\left(\frac{[B]}{[BH^+]}\right),
$$

where the indicator $pK_a$ is taken on the reference scale and the concentration ratio is measured in the medium [1]. Differences in how the medium stabilizes the indicator and its conjugate acid affect the result. There is no general identity equating this index to a vacuum-referenced insertion energy.

At 298.15 K, one decade in an equilibrium constant corresponds to a molar standard free-energy difference of $RT\ln 10\simeq5.708\ \mathrm{kJ\,mol^{-1}}$ in magnitude. Dividing the molar Rydberg energy (approximately $1312\ \mathrm{kJ\,mol^{-1}}$) by that factor gives about 230. This expresses the atomic benchmark in units of $RT\ln 10$; it is not an $H_0$ value, a range of $H_0$, or a prediction of the strongest possible acid.

## 6. The remaining bound question

A broader question is whether some finite constant $C$ satisfies

$$
E_0(SH)-E_0(S)-E_0(\mathrm{H}^+)\geq -C
$$

uniformly over a specified class of systems. For a nonrelativistic Coulomb model, this requires a consistent choice of nuclear charges and masses, allowed net charges, boundary conditions, and admissible relaxation and dissociation channels. Extending the problem to solids or bulk phases additionally requires a prescription for the electrostatic reference and for compensating the added charge.

Stability-of-matter estimates bound total ground-state energies from below, typically by a quantity proportional to system size for bounded nuclear charges [7]. Separate lower bounds on $E_0(SH)$ and $E_0(S)$ do not bound their difference uniformly: $E_0(S)$ enters with the opposite sign. A proof would need an estimate that directly compares the two systems, or control of the electrostatic and relaxation terms associated with insertion. The two anions rule out the numerical choice $C=13.6$ eV for any class including them; they do not decide whether a larger finite $C$ exists.

## 7. Conclusion

The hydrogen ground-state energy is an exact benchmark within the nonrelativistic two-body Coulomb model. It is not a universal lower bound for chemical proton insertion: ground-state gas-phase data for hydride and fluoride exceed the hydrogen binding energy in magnitude, even without finite-temperature corrections. This distinction leaves a well-defined many-body question about insertion bounds in specified classes of matter. It does not imply a universal interval for empirical acidity scales.

## Data availability

The numerical inputs are available in the NIST Chemistry WebBook records cited in [4,5]. Table 1 uses those data and the unit conversions stated in Section 4.

## References

1. L. P. Hammett and A. J. Deyrup, “A Series of Simple Basic Indicators. I. The Acidity Functions of Mixtures of Sulfuric and Perchloric Acids with Water,” *Journal of the American Chemical Society* **54**, 2721–2739 (1932). [doi:10.1021/ja01346a015](https://doi.org/10.1021/ja01346a015).
2. S. G. Lias and J. E. Bartmess, [“Gas-Phase Ion Thermochemistry”](https://webbook.nist.gov/chemistry/ion/), *NIST Chemistry WebBook*, NIST Standard Reference Database 69.
3. L. D. Landau and E. M. Lifshitz, *Quantum Mechanics: Non-Relativistic Theory*, 3rd ed. (Pergamon Press, 1977).
4. National Institute of Standards and Technology, [“Hydrogen: Gas Phase Ion Energetics Data”](https://webbook.nist.gov/cgi/cbook.cgi?ID=C1333740&Units=SI&Mask=20#Ion-Energetics), *NIST Chemistry WebBook*, NIST Standard Reference Database 69.
5. National Institute of Standards and Technology, [“Hydrogen Fluoride: Gas Phase Ion Energetics Data”](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7664393&Units=SI&Mask=20#Ion-Energetics), *NIST Chemistry WebBook*, NIST Standard Reference Database 69.
6. R. C. Shiell, X. Hu, Q. J. Hu, and J. W. Hepburn, “Threshold Ion-Pair Production Spectroscopy (TIPPS) of H₂ and D₂,” *Faraday Discussions* **115**, 331–343 (2000). [doi:10.1039/a909428h](https://doi.org/10.1039/a909428h).
7. E. H. Lieb and R. Seiringer, *The Stability of Matter in Quantum Mechanics* (Cambridge University Press, 2010).
