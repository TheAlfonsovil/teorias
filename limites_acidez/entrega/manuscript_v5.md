# A Uniform Bound on Proton Insertion in Finite Coulomb Systems with Mobile, Labeled Nuclei

**Alfonso Villar García**  
Independent Researcher  
Santiago de Compostela, A Coruña, Spain

## Abstract

We prove a lower bound, independent of size and geometry, on the proton insertion energy of finite, isolated Coulomb clusters of initial net charge −1. The insertion energy is the difference between the final and initial spectral bottoms; either may be a dissociation threshold rather than a bound-state energy. The model is nonrelativistic, with bounded nuclear charges, bounded masses for nuclei of charge greater than one, and mobile, labeled nuclei with no nuclear exchange symmetry imposed. The proof combines stability of matter, averaging over neutral-atom removal, and a variational exchange of the proton and a more highly charged nucleus. It does not assume local screening and includes clusters that initially contain no hydrogen. The explicit constant is deliberately conservative: it establishes finiteness, not a chemically realistic energy scale. For comparison, gas-phase insertion energies of −17.32 eV for hydride and −16.06 eV for fluoride rule out the hydrogen ground-state energy (approximately −13.6 eV) as a lower bound on chemical protonation. The theorem concerns vacuum-referenced insertion energies, not empirical acidity scales.

**Keywords:** proton insertion; proton affinity; Coulomb systems; electronic screening; stability of matter

## 1. Model and main result

### 1.1 Hamiltonians and state spaces

Consider a finite cluster in vacuum with $M$ mobile, labeled nuclei and $N=\sum_{j=1}^M Z_j+1$ spin-$1/2$ electrons. Its total charge is $-e$. The nuclear charges $Z_j$ are positive integers bounded by $Z_{\max}$, and the finite nuclear masses $m_j$ satisfy $m_j\ge m_p$, where $m_p$ is the proton mass. Only nuclei of charge at least two require a common upper mass bound. There is no common upper limit on $M$ or $N$. The final system contains the same particles plus one proton, so it is neutral. Each Hamiltonian holds the identities of its particles fixed while allowing their spatial rearrangement. There are no external fields, confining walls, charge reservoirs, or periodic backgrounds.

For $n$ nuclei the laboratory-coordinate Hilbert space is

$$
\mathcal H_{N,n}=
\bigwedge\nolimits^N L^2(\mathbb R^3;\mathbb C^2)
\otimes L^2(\mathbb R^{3n}).
$$

Antisymmetry is imposed on the joint electron position and spin variables. No permutation symmetry is imposed on the nuclear factor, even for nuclei of the same isotope. The form domain is the spatial $H^1$ subspace of $\mathcal H_{N,n}$. In atomic units ($\hbar=m_e=e=4\pi\varepsilon_0=1$), the initial Hamiltonian on $\mathcal H_{N,M}$ is

$$
\begin{aligned}
H_-&=-\frac12\sum_{i=1}^N\Delta_{x_i}
-\sum_{j=1}^M\frac{\Delta_{R_j}}{2m_j}+V_-,\\
V_-&=\sum_{i<k}\frac1{|x_i-x_k|}
-\sum_{i,j}\frac{Z_j}{|x_i-R_j|}
+\sum_{j<\ell}\frac{Z_jZ_\ell}{|R_j-R_\ell|}.
\end{aligned}
$$

On $\mathcal H_{N,M+1}$, with $y$ the added proton coordinate, the final Hamiltonian is

$$
H_+=H_-\otimes I_y+T_p+
\sum_{j=1}^M\frac{Z_j}{|R_j-y|}-\sum_{i=1}^N\frac1{|x_i-y|},
\qquad T_p=-\frac{\Delta_y}{2m_p}.
$$

All masses in these formulas are in electron-mass units. Each finite-system Coulomb potential is infinitesimally form-bounded relative to the total kinetic energy by Hardy's inequality and Cauchy–Schwarz. Thus the kinetic and potential forms define closed, lower-semibounded forms on the stated domain and associated self-adjoint Hamiltonians [6]. Form boundedness here concerns each fixed system; stability of matter supplies a separate estimate uniform in the particle number. We suppress the tensor identity below.

### 1.2 Insertion energy and proof outline

Let $E_\pm=\inf\sigma(H_\pm)$, with the energy of a free proton at rest taken to be zero. The insertion energy is

$$
\Delta E_{\mathrm{ins}}=E_+-E_-.
$$

The definition includes nuclear motion and allows complete relaxation. The spectral bottom may be a dissociation threshold, not a bound molecule; in that case the difference measures the energetically optimal outcome, not the proton affinity of a specified product structure. The class of bound gas-phase anions is included in the estimates below. Restricting the final state to a particular site or bound product cannot lower its energy below $E_+$. The overall center-of-mass kinetic energy has infimum zero and does not affect these differences. Separating the extra proton to infinity gives $E_+\le E_-$; this need not hold for a *specified* product constrained above the entrance threshold.

At finite temperature the standard gas-phase proton affinity is $-\Delta_{\mathrm r}H^\circ_{\mathrm{prot}}$, whereas gas-phase basicity is $-\Delta_{\mathrm r}G^\circ_{\mathrm{prot}}$ [1]. Neither is the ground-state insertion energy.

Theorem 4 gives $-C_*\le\Delta E_{\mathrm{ins}}\le0$ with the same $C_*$ for all clusters in the model, including arbitrarily large hydrogen-free precursors. When hydrogen nuclei account for a substantial fraction of the final nuclear charge, the proof bounds the insertion energy by averaging removal energies (Theorem 3). Otherwise, it compares the proton's interaction energy with that of the more highly charged nuclei by exchanging their coordinates in a trial state. Theorems 1 and 2 give complementary estimates in terms of system size and local screening; they are not required for the main bound.

## 2. Why the hydrogen energy is not the bound

For a proton and a free electron the relative Hamiltonian is $-\hbar^2\nabla^2/(2\mu)-k/r$, with reduced mass $\mu=m_e m_p/(m_e+m_p)$ and $k=e^2/(4\pi\varepsilon_0)$. The normalized exponential $(\pi a^3)^{-1/2}\exp(-r/a)$ has energy expectation $\hbar^2/(2\mu a^2)-k/a$. Its minimum at $a=\hbar^2/(\mu k)$ gives the exact $1s$ ground state and energy $-\mu k^2/(2\hbar^2)\simeq-13.598\ \mathrm{eV}$ in this model [2]. This is a bound for the two-body Hamiltonian, not for differences between energies of many-body systems.

**Table 1.** Gas-phase protonation enthalpies and ground-state insertion energies. Energies in eV are per reaction event.

| Protonation reaction | Proton affinity near 298 K (kJ/mol) | Insertion energy at 0 K (eV) |
| --- | ---: | ---: |
| $\mathrm{H}^-+\mathrm{H}^+\to\mathrm{H}_2$ | 1675.3 [3] | −17.32 [3,5] |
| $\mathrm{F}^-+\mathrm{H}^+\to\mathrm{HF}$ | $1555\pm5$ [4] | −16.06 [4] |

The energies in the last column are the negatives of the ground-state ion-pair dissociation thresholds. For $\mathrm H_2$, the measured threshold is $139\,714.8\pm1.0\ \mathrm{cm}^{-1}$ [3,5]. For $\mathrm{HF}$, the NIST Chemistry WebBook gives a 0 K value of $370.422\ \mathrm{kcal\,mol^{-1}}$ in its entry citing Martin and Hepburn [4]. These are 17.322 and 16.063 eV, respectively, using $8065.54\ \mathrm{cm^{-1}}$ per eV and $96.485\ \mathrm{kJ\,mol^{-1}}$ per eV per particle. The room-temperature enthalpies are not used to obtain the ground-state values.

More generally, for a bound anion $X^-$ and a product $XH$ that realizes the final spectral bottom and has a neutral dissociation channel $X+\mathrm H$, energy conservation gives

$$
-\Delta E_{\mathrm{ins}}
=D_0(XH)+\mathrm{IE}(\mathrm H)-\mathrm{EA}(X).
$$

Here $D_0$ is the ground-state dissociation energy relative to that channel, $\mathrm{IE}$ the atomic ionization energy, and $\mathrm{EA}$ the ground-state electron affinity. Protonation releases more energy than hydrogen formation exactly when $D_0(XH)>\mathrm{EA}(X)$. The comparison is governed by the energy gained by forming the bond relative to the cost of detaching the extra electron, not by the net charge alone.

## 3. A general sublinear bound

We use atomic units throughout the estimates below. The laboratory-coordinate form in Section 1 gives $H_-\otimes I_y\ge E_-$ on the final state space without requiring the initial and final centers of mass to coincide.

**Theorem 1.** For the entire class in Section 1 there is a constant $C_0$, depending on the nuclear charge bound and the kinetic-energy and stability constants below, but not on system geometry or size, such that

$$
-C_0N^{2/3}\le\Delta E_{\mathrm{ins}}\le 0.
$$

**Proof.** The stability-of-matter inequality gives $H_+\ge -BN$ for a constant $B=B(Z_{\max})>0$ [6,7]: the usual bound proportional to $N+M+1$ has this form because $M+1\le N$. The inequality for fixed nuclear positions extends to mobile nuclei by applying it at each nuclear configuration and retaining nonnegative nuclear kinetic energy. Write $H_+=T_e+T_{\mathrm{nuc}}+V$, with $T_e$ the electronic kinetic energy. The Coulomb homogeneity implies that $(T_e+T_{\mathrm{nuc}})/2+V$ is unitarily equivalent to $2H_+$ (dilate all coordinates by a factor of two). Thus

$$
H_+\ge \tfrac12 T_e-2BN .
$$

Because $E_+\le0$, a normalized final state with energy at most $E_++\varepsilon$ has $\langle T_e\rangle\le4BN+2\varepsilon$. Use such states to approach $E_+$; a bound ground state is not required.

Let $n_e(r)$ be the expected number of electrons within distance $r$ of the proton. Write $\mathbf R$ for the full nuclear configuration (including $y$) and set $w(\mathbf R)=\|\Psi(\cdot,\mathbf R)\|_{L^2_e}^2$, where the electronic norm sums over spins. The nuclear probability measure is $d\nu(\mathbf R)=w(\mathbf R)\,d\mathbf R$. For $\nu$-almost every $\mathbf R$, the normalized electronic slice $\psi_{\mathbf R}=\Psi(\cdot,\mathbf R)/\sqrt{w(\mathbf R)}$ is antisymmetric and has finite electronic kinetic energy by Fubini's theorem. The normalization depends only on the nuclear coordinates, so it introduces no derivatives in the electronic kinetic form. Denote that form's value on $\psi_{\mathbf R}$ by $t_{\mathbf R}$ and the spin-summed electron density by $\rho_{\mathbf R}$. The Lieb–Thirring inequality applies to each such slice with the same constant $K$, giving $K\int\rho_{\mathbf R}^{5/3}\le t_{\mathbf R}$ [6,8,14]. By Hölder's inequality on the radius-$r$ ball centered at $y$,

$$
\int_{|x-y|<r}\rho_{\mathbf R}(x)\,dx
\le (4\pi r^3/3)^{2/5}(t_{\mathbf R}/K)^{3/5}.
$$

Integrating the left-hand side over $d\nu$ gives $n_e(r)$, and integrating $t_{\mathbf R}$ over the same measure gives $\langle T_e\rangle$. Jensen's inequality for $t^{3/5}$ and the count bound $n_e(r)\le N$ therefore give

$$
n_e(r)\le
\min\{N,Ar^{6/5}\},
\qquad A=(4\pi/3)^{2/5}(\langle T_e\rangle/K)^{3/5}.
$$

The identity $1/d=\int_d^\infty r^{-2}\,dr$ expresses the expected proton–electron attraction in magnitude as $\int_0^\infty n_e(r)r^{-2}\,dr$. Splitting that integral at $a>0$ gives at most $5Aa^{1/5}+N/a$, minimized at $a=(N/A)^{5/6}$. Dropping the nonnegative proton kinetic energy and nuclear repulsion yields

$$
\langle H_+\rangle-E_-
\ge -6 A^{5/6}N^{1/6}.
$$

Letting $\varepsilon\to0$ proves the claim with $C_0=6(4\pi/3)^{1/3}(4B/K)^{1/2}$. The proof bounds an insertion energy directly; subtracting separate lower bounds on total energies would not justify it.

## 4. A size-independent bound under local screening

The preceding bound discards proton–nucleus repulsion. Retaining it shows precisely what additional control can give an energy scale independent of $N$. Define $q_n(r)$ as the expected total charge, in units of $e$, of *original* nuclei within distance $r$ of the added proton. In any final state with finite kinetic energy, the expected net attraction in atomic units is

$$
\int_0^\infty \frac{n_e(r)-q_n(r)}{r^2}\,dr.
$$

As $r\to\infty$, $n_e(r)-q_n(r)$ approaches $1$ for each finite cluster. This limit alone does not control the excess at intermediate radii uniformly as cluster size increases.

**Theorem 2.** Fix a radius $a>0$ and nonnegative constants $A_*$ and $Q_*$ common to a class of clusters. Suppose each final system has a sequence of normalized states approaching $E_+$ (or a ground state) for which

$$
n_e(r)\le A_* r^{6/5}\quad (0<r<a),
\qquad
n_e(r)-q_n(r)\le Q_*\quad (r\ge a).
$$

Then throughout that class,

$$
\Delta E_{\mathrm{ins}}\ge -\bigl(5A_*a^{1/5}+Q_*/a\bigr).
$$

**Proof.** Below $a$, discard the nonnegative $q_n(r)$ and integrate the electron-count bound. At and above $a$, integrate the excess-charge bound. These integrals give $5A_*a^{1/5}$ and $Q_*/a$, respectively. Use $H_-\ge E_-$ and $T_p\ge0$ in the Hamiltonian comparison, then take the sequence limit.

The first hypothesis controls electron concentration at the proton. The second requires the same $Q_*$ at **every** radius $r\ge a$, including intermediate radii; convergence of the excess charge to $1$ at infinity is not enough. These conditions concern the final trial states, not just their total charge, and are not assumed in Theorem 4.

## 5. A size-independent bound at positive hydrogen fraction

There is another way to bound proton insertion that does not require estimating the charge profile around the proton. Compare with the energy of removing a *neutral* hydrogen atom and then average neutral-atom removal over the product nuclei.

**Theorem 3.** Suppose the final neutral product has $L=M+1$ nuclei, of which $h\ge1$ have charge $+1$ (hydrogen nuclei of any isotope). With $B$ the stability constant of Section 3, in atomic units,

$$
0\le -\Delta E_{\mathrm{ins}}\le
\frac{L}{h}\left[3B Z_{\max}
+Z_{\max}(Z_{\max}-1)\sqrt{2B}\right].
$$

In particular, the estimate is uniform for any family with $h/L\ge f>0$. For systems containing only hydrogen nuclei, including isotope mixtures, $h/L=1$ and the estimate reduces to $-\Delta E_{\mathrm{ins}}\le3B$ with $B=B(1)$.

**Proof.** Denote the final charges by $z_1,\ldots,z_L$, so that $\sum_j z_j=N$. Let $E_{\mathrm{del},j}$ be the spectral bottom of the neutral remainder after deleting nucleus $j$ and $z_j$ electrons. Set $D_j=E_{\mathrm{del},j}-E_+$. Restoring the deleted particles at infinity gives $D_j\ge0$ (Appendix A.1). If $j$ is the added proton, restoring only a free electron to the neutral remainder gives $E_-\le E_{\mathrm{del},j}$.

If $j$ is another nucleus of charge $+1$, compare the remainder Hamiltonian $H_{\mathrm{del},j}$ with the Hamiltonian $\widetilde H_j$ obtained by replacing the mass of its proton at coordinate $y$ by $m_j$. The charge and all Coulomb terms are unchanged. On the common form domain, for any vector $\psi$,

$$
q_{\mathrm{del},j}[\psi]-\widetilde q_j[\psi]
=\left(\frac1{2m_p}-\frac1{2m_j}\right)\|\nabla_y\psi\|_2^2\ge0 .
$$

The modified neutral remainder has the initial nuclear composition up to relabeling, with one fewer electron than the initial cluster. Adding that electron at infinity yields $E_-\le\inf\sigma(\widetilde H_j)\le E_{\mathrm{del},j}$. Thus $D_j\ge-\Delta E_{\mathrm{ins}}$ for each of the $h$ charge-one nuclei. Since the other $D_j$ are nonnegative, $h(-\Delta E_{\mathrm{ins}})\le\sum_jD_j$.

For $N=1$ the initial system is a free electron and the final system is hydrogen, so stability gives $-\Delta E_{\mathrm{ins}}\le B$ directly. Assume $N\ge2$. Take a normalized final trial state. Choose nucleus $j$ uniformly and discard it together with $z_j$ electrons chosen uniformly without replacement. Partial tracing gives an admissible trial density matrix for the neutral remainder (Appendix A.1). Write the original energy expectation as $T+V$, with $V=V_{ee}+V_{en}+V_{nn}$ and the three terms denoting electron–electron, electron–nucleus and nucleus–nucleus interactions. The mean removed kinetic energy is $T/L$. Each nucleus pair is hit with probability $2/L$. Each electron pair is hit with probability $2/L-\beta$, where

$$
\beta=\frac{\sum_j z_j(z_j-1)}{LN(N-1)}.
$$

Each electron–nucleus pair involving nucleus $j$ is hit with probability $2/L-z_j/(LN)$. Writing $V_{en,j}\le0$ for the sum of electron interactions with nucleus $j$, the expected removed energy is $(T+2V)/L-\beta V_{ee}-\sum_j z_j V_{en,j}/(LN)$. The last term is nonnegative. Dropping it and using the variational bound for each reduced state gives

$$
\frac1L\sum_j E_{\mathrm{del},j}\le
E_{\mathrm{trial}}-\frac{T+2V}{L}+\beta V_{ee}.
$$

Take the dilated minimizing sequence constructed in Appendix A.2. Each trial state satisfies $2T+V=0$, and stability gives $T=-E_{\mathrm{trial}}\le BN$. Thus $-(T+2V)/L\le3BN/L\le3BZ_{\max}$.

Hardy's inequality in the coordinate $x_i$, with $x_j$ fixed, followed by Cauchy–Schwarz, gives $\langle |x_i-x_j|^{-1}\rangle\le2\sqrt{2T_e/N}$. Electron permutation symmetry makes the per-electron kinetic energy $T_e/N$. Consequently, $V_{ee}\le N(N-1)\sqrt{2B}$ and $\beta V_{ee}\le Z_{\max}(Z_{\max}-1)\sqrt{2B}$. Taking the minimizing-sequence limit proves the stated bound.

The factor $L/h$ is what converts the mean removal cost into a bound specific to hydrogen. It is not controlled when the hydrogen fraction tends to zero. The next comparison handles that case.

## 6. The uniform bound without a composition restriction

**Theorem 4 (main result).** For the finite, isolated clusters of Section 1, with mobile, labeled nuclei and no nuclear exchange symmetry imposed,

$$
-C_*\le\Delta E_{\mathrm{ins}}\le0,
\qquad
C_*=\max\!\left\{
6BZ_{\max}+2Z_{\max}(Z_{\max}-1)\sqrt{2B},
\;2B(4+\Lambda)
\right\},
$$

in atomic units. Here $\Lambda$ is an upper bound for $z(m/m_p-1)/(z-1)$ over the allowed nuclei of charge $z\ge2$ and mass $m$ (take $\Lambda=0$ if no such nucleus is allowed). Both $B$ and $\Lambda$ are independent of the number and arrangement of the nuclei.

**Proof.** Let $W=\sum_{j:z_j\ge2}z_j$ be the total nuclear charge carried by nuclei of charge at least two in the final product.

*Case $W<N/2$.* The number of hydrogen nuclei is $h=N-W>N/2$. Since $L\le N$, the factor $L/h$ in Theorem 3 is at most two. Substitution gives the first constant in $C_*$. This step applies to hydrogen isotopes of any finite mass at least $m_p$; it needs no upper mass bound for charge-one nuclei.

*Case $W\ge N/2$.* Use a normalized state from the sequence in Appendix A.2. Let its energy be $E_{\mathrm{trial}}=E_++\varepsilon$, with $\varepsilon\to0$. Thus $V=-2T$ and $T\le BN$.

Let $T_j$ be the kinetic energy expectation of nucleus $j$, $T_e$ the total electronic kinetic energy expectation, and $U_j$ the expected electrostatic potential at nucleus $j$ due to all other particles. Thus $z_jU_j$ is its interaction with the rest. Write $y$ for the inserted proton's label.

Tracing out an electron gives a trial state for the system with one fewer electron. Its spectral bottom is no lower than $E_+$, since a free electron can be returned at infinity (Appendix A.1). Thus the energy removed by deleting one electron is at most $\varepsilon$. Summing this inequality over all $N$ electron labels counts each electron–electron term twice and each electron–nucleus term once:

$$
T_e+2V_{ee}+V_{en}\le N\varepsilon.
$$

The same argument, now tracing out nucleus $j$ and comparing to a free nucleus at infinity, gives $T_j+z_j U_j\le\varepsilon$. In particular, the contribution from all $h$ charge-one nuclei to $\sum_j z_jU_j$ is at most $h\varepsilon$. Since $\sum_j z_jU_j=2V_{nn}+V_{en}=2V-(2V_{ee}+V_{en})$, it follows that

$$
\sum_{j:z_j\ge2} z_jU_j
\ge -4BN-(N+h)\varepsilon.
$$

For $z_j\ge2$, let $\tau_{yj}$ swap the nuclear slots $y$ and $R_j$, and set $P_{yj}\Psi=\Psi\circ\tau_{yj}$, with electron coordinates and spins untouched. This coordinate permutation preserves the norm and spatial $H^1$, and commutes with electron permutations. Thus $P_{yj}\Psi$ is an admissible trial state on the domain in Section 1.1. It need not belong to a prescribed nuclear symmetry sector, and we do not assume that $P_{yj}$ is a symmetry of $H_+$. The charges and masses stay attached to their slots. Let $I_{yj}$ be the expectation of $|y-R_j|^{-1}$ in the original state. The kinetic and potential changes are

$$
\delta T=(m_j/m_p-1)T_j+(m_p/m_j-1)T_y,
\qquad
\delta V=(z_j-1)\bigl[U_y-U_j-(z_j-1)I_{yj}\bigr].
$$

Appendix A.3 derives both identities, including the cancellation of the mutual proton–nucleus interaction. The exchanged state has energy at least $E_+$, so $\delta T+\delta V\ge-\varepsilon$. Dropping the nonnegative term $(z_j-1)I_{yj}$ from the resulting lower bound on $U_y$, and using $m_j\ge m_p$, gives

$$
U_y\ge U_j-\frac{\varepsilon+(m_j/m_p-1)T_j}{z_j-1}.
$$

The same two estimates apply to all $j$ in the *same* trial state, with the same $T_j$ and $\varepsilon$. Multiplying by $z_j$ and summing over $J=\{j:z_j\ge2\}$ therefore gives

$$
W U_y\ge \sum_{j\in J}z_j U_j
-\sum_{j\in J}\frac{z_j(m_j/m_p-1)}{z_j-1}\,T_j
-\varepsilon\sum_{j\in J}\frac{z_j}{z_j-1}.
$$

The mass-weighted sum is at most $\Lambda\sum_{j\in J}T_j\le\Lambda BN$, not $\Lambda BN$ per nucleus. Since $z_j-1\ge1$, the final sum is at most $W$. Substituting the lower bound on the heavy-nucleus potential sum yields

$$
W U_y\ge -(4+\Lambda)BN-(N+h+W)\varepsilon.
$$

Since $W\ge N/2$ and $h+W=N$, division by $W$ gives $U_y\ge-2B(4+\Lambda)-4\varepsilon$. Also $E_{\mathrm{trial}}=\langle H_-\rangle+T_y+U_y\ge E_-+U_y$. Thus $\Delta E_{\mathrm{ins}}\ge -2B(4+\Lambda)-5\varepsilon$. Let $\varepsilon\to0$ for this fixed cluster. The resulting constant is the same for all clusters satisfying the charge and mass bounds. No bound state, fixed geometry, or decay of the charge profile is required.

In a hydrogen-free precursor every original nucleus has charge at least two, so this exchange argument applies directly whenever the precursor has at least one nucleus. The opposite case, with only hydrogen isotopes, is covered by Theorem 3 with $h/L=1$. The exchange proof compares *relaxed* spectral bottoms: it does not extend to a fixed nuclear configuration or to a nuclear symmetry sector without a separate admissibility argument.

## 7. Connection to acidity and scope of the results

The Hammett function $H_0$ measures protonating power relative to indicators in a medium [9], not the vacuum-referenced energy studied here. At 298.15 K, dividing the molar Rydberg energy by $RT\ln 10$ gives about 230. This is an energy expressed in units of the free-energy change associated with a decade in an equilibrium constant, not a value, interval, or bound for $H_0$.

The measured hydride and fluoride thresholds rule out a 13.6 eV cap for actual gas-phase protonation; any empirical cap covering hydride must allow at least about 17.32 eV of stabilization. These measurements are not inputs to the nonrelativistic theorems. Theorem 4 establishes finiteness uniformly across the model. The illustrative value $C_*\simeq3.30\times10^6$ eV in Appendix A.4 is deliberately conservative: its scale reflects the crude stability constant and the mass-ratio estimate for exchange, not a realistic chemical energy. Sharper stability constants would lower the explicit estimate but are not needed for the existence proof. The auxiliary estimates in Sections 3–5 may give smaller bounds in particular cases.

### Relation to stability and ionization bounds

Stability of matter [6,7] bounds a total energy below by a term proportional to particle number. Two such lower bounds do not control the difference $E_+-E_-$: a lower bound on $E_-$ only gives an upper bound on $-E_-$. Here stability controls the total kinetic energy of a minimizing sequence; the removal and exchange comparisons then yield a bound on the energy increment from one added proton. Thermodynamic-limit results concern a limiting free energy *per volume* [10], not a uniform estimate on that increment. The ionization problem [11], including the uniform atomic bounds in Hartree–Fock theory [12], instead varies the electron count at fixed nuclear charge. Theorem 4 varies the nuclear composition at fixed electron count in the many-body Coulomb Hamiltonian.

Work on local defects in crystals also studies energy changes due to local perturbations [16]. It uses a prescribed perturbation of a periodic host in reduced Hartree–Fock theory. In contrast, Theorem 4 compares two spectral bottoms of finite, fully mobile systems without a prescribed host geometry or a mean-field approximation.

The uniform estimate is an existence bound for this Hamiltonian class, not an approximation to any particular molecular or atomic insertion energy. Clamped nuclei, protonation at a prescribed site in a metastable precursor, bulk media with charge reservoirs, and relativistic Hamiltonians are outside its scope.

Appendix B illustrates why a divergent electrostatic potential in a frozen geometry need not produce a divergent relaxed insertion energy. That model is not used in the proof of Theorem 4.

## Appendix A. Variational details

### A.1 Reduced states and separation thresholds

For a normalized trial vector $\Psi$, write $S$ for the retained particle labels and $D$ for the deleted labels. The positive, trace-one operator $\gamma_S=\operatorname{Tr}_D|\Psi\rangle\langle\Psi|$ acts on the retained coordinates and spins. It is supported on the antisymmetric subspace under exchanges of retained electrons: for almost every fixed value of the deleted variables, the conditional vector is antisymmetric in the retained electron variables. Expectations of operators involving retained particles alone coincide with their expectations in $\Psi$. In particular, for the retained Hamiltonian $H_S$,

$$
E_S\le\operatorname{Tr}(H_S\gamma_S)
=E_{\mathrm{trial}}-\langle H_+-H_S\otimes I_D\rangle_\Psi .
$$

The trace here denotes a quadratic-form expectation. It is finite for finite-kinetic-energy trial vectors because the Coulomb terms are form-bounded. The difference on the right contains exactly the kinetic terms of deleted particles and each interaction pair with at least one deleted endpoint, counted once.

Conversely, for any $\eta>0$, choose a normalized, smooth, compactly supported form-core vector for $H_S$ with energy at most $E_S+\eta$. Hold it fixed and put each deleted particle in a normalized smooth packet of radius $R$, with centers separated from one another and from the retained support by distances of order $R^2$. The added kinetic energies are $O(R^{-2})$. Every Coulomb term involving a restored particle is bounded in absolute value on the product support by a constant times $R^{-2}$, with the constant allowed to depend on the fixed cluster.

If $k$ electrons are retained, the product is already antisymmetric in those $k$ slots. Full antisymmetrization gives a signed sum of $N!/k!$ distinct assignments of the electron labels to the retained spatial region and the individual restored electron packets. Permutations within the retained slots contribute identical signed terms, since the retained vector is antisymmetric. Distinct assignments have disjoint supports separated by positive distance: at least one electron slot must belong to different spatial regions. Hence their $L^2$ cross terms and the cross terms of the kinetic and Coulomb forms vanish. Each assignment has the same diagonal energy by electron permutation invariance of $H_+$. The normalized antisymmetrization is therefore nonzero and has the same energy expectation as the original product, evaluated with the same kinetic and potential forms before imposing electronic symmetry.

The variational principle now gives $E_+\le E_S+\eta$ in the limit $R\to\infty$, and then $E_+\le E_S$ as $\eta\to0$. If no particles remain, set $E_S=0$ and use only the separated packets.

This construction never uses a bound eigenvector of $H_S$ or $H_+$. It covers spectral bottoms that are dissociation thresholds. Combined with the partial-trace inequality it gives $\langle H_+-H_S\otimes I_D\rangle_\Psi\le\varepsilon$ for an $\varepsilon$-minimizer of $H_+$. The same packet argument justifies returning a free electron to a neutral remainder when comparing with $E_-$.

### A.2 Minimizing sequences with exact virial identity

The spectral bottom $E_+$ is negative: one can bind an electron to the inserted proton and send all other particles apart. Choose normalized form-domain states $\Psi_n$ with $E_+\le T_n+V_n<0$ and $T_n+V_n\to E_+$. Their kinetic energies are strictly positive and $V_n<0$. Under the normalized dilation $\Psi_{n,\lambda}(\mathbf X)=\lambda^{3(N+L)/2}\Psi_n(\lambda\mathbf X)$ of all spatial coordinates, the energy becomes $\lambda^2T_n+\lambda V_n$. Its minimum occurs at $\lambda_n=-V_n/(2T_n)>0$. The new energy lies between $E_+$ and the original trial energy, so the sequence is still minimizing. Its new expectations satisfy $2\lambda_n^2T_n+\lambda_n V_n=0$. No eigenstate or virial theorem for an eigenstate is needed.

### A.3 Exchange of proton and nuclear coordinates

With the notation of Theorem 4, the action on the two nuclear slots is

$$
(P_{yj}\Psi)(\ldots,R_j,\ldots,y)=\Psi(\ldots,y,\ldots,R_j).
$$

The transposition has unit absolute Jacobian and interchanges the two corresponding spatial gradients. It therefore preserves the $L^2$ and spatial $H^1$ norms; the mass-weighted kinetic form generally changes. Since it acts only on the nuclear factor of $\mathcal H_{N,L}$, the transformed state remains electron-antisymmetric. This is a change of the trial wavefunction, not a symmetry of $H_+$: the masses and charges remain attached to their original labels.

Let $K_j=-\Delta_{R_j}/(2m_j)$ and $K_y=-\Delta_y/(2m_p)$ in atomic units. In the exchanged state their expectations are $(m_p/m_j)T_y$ and $(m_j/m_p)T_j$, respectively. All other kinetic terms are unchanged.

Define the potential of the particles other than $y$ and $j$ at a point $r$ by

$$
\Phi(r)=\sum_{\ell\ne y,j}\frac{z_\ell}{|r-R_\ell|}
-\sum_{i=1}^N\frac{1}{|r-x_i|}.
$$

The relevant potential before exchange is $\Phi(y)+z_j\Phi(R_j)+z_j/|y-R_j|$; afterwards it is $\Phi(R_j)+z_j\Phi(y)+z_j/|y-R_j|$. The mutual interaction is unchanged. The difference is $(z_j-1)[\Phi(y)-\Phi(R_j)]$. Since $\langle\Phi(y)\rangle=U_y-z_j I_{yj}$ and $\langle\Phi(R_j)\rangle=U_j-I_{yj}$, this yields the $\delta V$ in Theorem 4.

### A.4 An illustrative numerical constant

A conservative explicit choice is $B=4(2Z_{\max}+1)^2$ hartrees. To see this, use Baxter's electrostatic inequality [15], as presented in [6]: $V\ge-A\sum_i d(x_i)^{-1}$, with $A=2Z_{\max}+1$ and $d(x)$ the distance to the nearest nucleus. For spin-$1/2$ electrons in hartree units, one may take $K=1$ in the kinetic inequality. Indeed, the direct proof in [8, Section 2] with $f=\mathbf 1_{[0,1]}$ gives at least $\frac{9}{35}(6\pi^2)^{2/3}/(2\,2^{2/3})>1$, including spin and the kinetic prefactor $1/2$.

For fixed nuclei, split $d^{-1}$ as at most $a^{-1}+(d^{-1}-a^{-1})_+$. Using $\rho^{5/3}-u\rho\ge-\frac25(\frac35)^{3/2}u^{5/2}$ for $\rho,u\ge0$, integrate the negative part over the union of balls of radius $a$ about the nuclei. Bounding the integral by the sum over these balls gives

$$
E_{\mathrm{trial}}\ge
-\frac{AN}{a}
-\frac25\left(\frac35\right)^{3/2} A^{5/2} L\frac{5\pi^2}{4}a^{1/2}.
$$

The integral over one ball is $4\pi a^{1/2}\int_0^1 t^{-1/2}(1-t)^{5/2}\,dt=(5\pi^2/4)a^{1/2}$. The same inequality holds after averaging over mobile nuclei and retaining their nonnegative kinetic energy. Setting $a=1/A$ and using $L\le N$ gives $E_{\mathrm{trial}}\ge-A^2N[1+(\pi^2/2)(3/5)^{3/2}]\ge-4A^2N$.

For example, take $Z_{\max}=9$ and $m\le20m_p$ for nuclei of charge at least two. Then $B=1444$ hartrees and $\Lambda=38$ are admissible. The two branches of Theorem 4 are $C_1=77976+144\sqrt{2888}\simeq85\,714.58$ hartrees and $C_2=121\,296$ hartrees. Thus $C_*=\max\{C_1,C_2\}=121\,296$ hartrees, or approximately $3.30\times10^6$ eV using $1\ \mathrm{Ha}\simeq27.211386\ \mathrm{eV}$. This large value reflects the looseness of the stability and exchange estimates.

## Appendix B. Frozen and relaxed insertion in a shell model

Take spherical shells of radii $a<b$ with initial charges $-Q$ and $Q-1$ ($Q>0$) in atomic units. A positive unit charge at the center has frozen insertion energy $-Q/C-1/b$, where $C=(1/a-1/b)^{-1}$. For $a=R$, $b=2R$, and $Q=\sigma R^2$ with fixed $\sigma>0$, this energy is asymptotic to $-\sigma R/2$, despite bounded surface charge densities and fixed total initial charge $-1$.

Allow $q$ electrons to transfer from the inner shell to the outer shell, with $q$ a nonnegative integer and transfer cost $gq$ for a fixed $g\ge0$. For central charge $p=0$ or $1$, integrating the spherical electric field and subtracting the point charge self-energy gives

$$
F_p(q)=\frac{(q-Q+p)^2}{2C}+gq+\frac{(p-1)^2}{2b}-\frac{p^2}{2a}.
$$

If $q$ minimizes $F_1$ and $q+1$ is admissible for $F_0$, comparing $F_1(q)$ with $F_0(q+1)$ cancels the capacitor term and gives $\min F_1-\min F_0\ge-g-1/(2a)-1/(2b)$. If instead transfers are capped at $q_{\max}=\lfloor\kappa Q\rfloor$ with $0\le\kappa<1$, both minima occur at $q_{\max}$ for sufficiently large $R$, since the unconstrained continuous optima $Q-p-gC$ exceed that cap. The difference is then $-(Q-q_{\max})/C-1/b\sim-(1-\kappa)\sigma R/2$.

Electronic reconstruction at polar oxide interfaces [13] illustrates why a frozen potential need not persist under relaxation. The shell model imposes a geometry and, in the divergent case, a transfer constraint absent from the model of Theorem 4. It is neither an input to the proof nor a counterexample to it.

## Data availability

The spectroscopic and thermochemical inputs for Table 1 are available in the data records cited in [3,4]. No new experimental data were generated.

## Author Declarations

### Conflict of Interest

The author has no conflicts to disclose.

## References

1. S. G. Lias and J. E. Bartmess, [“Gas-Phase Ion Thermochemistry”](https://webbook.nist.gov/chemistry/ion/), *NIST Chemistry WebBook*, NIST Standard Reference Database 69.
2. L. D. Landau and E. M. Lifshitz, *Quantum Mechanics: Non-Relativistic Theory*, 3rd ed. (Pergamon Press, 1977).
3. National Institute of Standards and Technology, [“Hydrogen: Gas Phase Ion Energetics Data”](https://webbook.nist.gov/cgi/cbook.cgi?ID=C1333740&Units=SI&Mask=20#Ion-Energetics), *NIST Chemistry WebBook*, NIST Standard Reference Database 69.
4. National Institute of Standards and Technology, [“Hydrogen Fluoride: Gas Phase Ion Energetics Data”](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7664393&Units=SI&Mask=20#Ion-Energetics), *NIST Chemistry WebBook*, NIST Standard Reference Database 69.
5. R. C. Shiell, X. Hu, Q. J. Hu, and J. W. Hepburn, “Threshold Ion-Pair Production Spectroscopy (TIPPS) of H₂ and D₂,” *Faraday Discussions* **115**, 331–343 (2000). [doi:10.1039/a909428h](https://doi.org/10.1039/a909428h).
6. E. H. Lieb and R. Seiringer, *The Stability of Matter in Quantum Mechanics* (Cambridge University Press, 2010). [doi:10.1017/CBO9780511819681](https://doi.org/10.1017/CBO9780511819681).
7. E. H. Lieb, [“Quantum Mechanics, The Stability of Matter and Quantum Electrodynamics”](https://arxiv.org/abs/math-ph/0401004), arXiv:math-ph/0401004 (2004).
8. L. Schimmer, “The State of the Lieb–Thirring Conjecture,” in *The Physics and Mathematics of Elliott Lieb*, Vol. 2, edited by R. L. Frank, A. Laptev, M. Lewin, and R. Seiringer (EMS Press, 2022), pp. 253–275. [doi:10.4171/90-2/39](https://doi.org/10.4171/90-2/39).
9. L. P. Hammett and A. J. Deyrup, “A Series of Simple Basic Indicators. I. The Acidity Functions of Mixtures of Sulfuric and Perchloric Acids with Water,” *Journal of the American Chemical Society* **54**, 2721–2739 (1932). [doi:10.1021/ja01346a015](https://doi.org/10.1021/ja01346a015).
10. C. Hainzl, M. Lewin, and J. P. Solovej, “The Thermodynamic Limit of Quantum Coulomb Systems. Part II. Applications,” *Advances in Mathematics* **221**, 488–546 (2009). [doi:10.1016/j.aim.2008.12.011](https://doi.org/10.1016/j.aim.2008.12.011).
11. P. T. Nam, [“The Ionization Problem in Quantum Mechanics”](https://arxiv.org/abs/2206.15393), arXiv:2206.15393 (2022).
12. J. P. Solovej, [“The Ionization Conjecture in Hartree–Fock Theory”](https://arxiv.org/abs/math-ph/0012026), *Annals of Mathematics* **158**, 509–576 (2003).
13. N. Nakagawa, H. Y. Hwang, and D. A. Muller, “Why Some Interfaces Cannot Be Sharp,” *Nature Materials* **5**, 204–209 (2006). [doi:10.1038/nmat1569](https://doi.org/10.1038/nmat1569).
14. E. H. Lieb and W. E. Thirring, “Bound for the Kinetic Energy of Fermions Which Proves the Stability of Matter,” *Physical Review Letters* **35**, 687–689 (1975). [doi:10.1103/PhysRevLett.35.687](https://doi.org/10.1103/PhysRevLett.35.687).
15. J. R. Baxter, “Inequalities for potentials of particle systems,” *Illinois Journal of Mathematics* **24**, 645–652 (1980). [doi:10.1215/ijm/1256047480](https://doi.org/10.1215/ijm/1256047480).
16. É. Cancès, A. Deleurence, and M. Lewin, “A New Approach to the Modeling of Local Defects in Crystals: The Reduced Hartree-Fock Case,” *Communications in Mathematical Physics* **281**, 129–177 (2008). [doi:10.1007/s00220-008-0481-x](https://doi.org/10.1007/s00220-008-0481-x).
