# Nuclear Insertion in Finite Coulomb Systems: Refined Bounds, Ionization, and the High-Charge Obstruction

**Alfonso Villar García**  
Independent Researcher

## Abstract

Manuscript I establishes the existence of a size-independent bound on proton insertion within a specified class of Coulomb Hamiltonians. Here we sharpen that bound and ask how far it extends to higher nuclear charge. The model is nonrelativistic, with mobile, labeled nuclei and antisymmetric electrons. A common energy budget for nuclear removal and electronic ionization refines the explicit proton-insertion bound, extends uniformity to precursors of arbitrary net charge, and gives a linear bound for neutralization by a variable number of protons. For a negative precursor the final spectral bottom lies strictly below the entrance channel (precursor plus free nucleus), but it need not lie below every dissociation channel. For a neutral product the gain is bounded by that of a single internally bound fragment.

For insertion of one nucleus of integer charge \(q>1\), a comparison argument gives a size-independent estimate when a sufficient fraction of the final nuclear charge belongs to nuclei meeting explicit charge and mass conditions. Without a composition restriction, splitting the source variationally into \(q\) proton packets gives \(O(L^{6/11})\) for fixed \(q\) and \(L\) nuclei under common charge and mass bounds on the original nuclei. This improves the \(O(N^{2/3})\) estimate from Manuscript I in the neutral bounded-charge class, where \(N\) and \(L\) are comparable. The composition-independent \(O(1)\) question for fixed \(q>1\) remains open in this series; the benchmark is a point nucleus of charge two in pure hydrogen. We identify an equivalent integrated short-range estimate and show why extensive energy bounds alone do not control the corresponding signed local moment.

**Keywords:** Coulomb systems; proton insertion; ionization energy; stability of matter; fragmentation; high-charge nuclei

## 1. Scope and model

Theorem 4 of Manuscript I [18] settles the original proton-insertion problem: for precursors of charge \(-1\), the bound is uniform in size and geometry, including when the precursor has no hydrogen. Its constant depends on the common charge and mass bounds defining the Hamiltonian class. The present work refines that result, extends it to arbitrary net charge, and asks a separate question about insertion of one nucleus of higher charge. All energies below are spectral bottoms, which may be dissociation thresholds rather than eigenvalues.

Classical maximum-ionization results bound how many electrons a prescribed nuclear system can bind. Lieb's fixed-nuclei bound [9] is used here only to control electronic slices at fixed nuclear coordinates; [9] also gives a related, weaker result for dynamical nuclei. Nam [10] surveys the ionization problem and distinguishes it from bounds on first ionization energies. Our insertion problem changes the nuclear composition by adding a mobile nucleus at a fixed electron count. It compares relaxed spectral bottoms and does not require a bound product or resolve the maximum-ionization problem.

Sections 2 and 3 establish the proton and ionization estimates used in the main higher-charge result, the composition-independent \(O(L^{6/11})\) bound in Section 4.2. Sections 4.3 and 5 then show how far fragmentation and source softening reduce the remaining uniform-bound problem. Appendix A collects the separate symmetry-sector result and the small-system checks.

We consider finite systems in vacuum, in atomic units, with \(N\) spin-\(1/2\) electrons and \(L\) mobile nuclei of positive integer charge. Electrons are antisymmetric in their joint position-spin variables. Nuclei are labeled and have no imposed permutation symmetry, except in Appendix A.1. The Coulomb Hamiltonian contains the usual kinetic energies, electron-electron repulsion, electron-nucleus attraction, and nucleus-nucleus repulsion. Its form domain is the spatial \(H^1\) subspace with the indicated symmetry; for each finite system, the Coulomb terms are infinitesimally form-bounded relative to the total kinetic energy. All nuclear masses are finite and positive. The proton-exchange estimates in Sections 2 and 3 additionally assume that all nuclear masses are at least the proton mass \(m_p\). Bounds uniform over a family in those estimates require a common upper bound on charges and on masses of nuclei of charge greater than one.

For a precursor with \(N\) electrons and a list \(\mathcal Z_-\) of nuclear charges and masses, let \(E_-\) be its spectral bottom. Let \(E_+\) be the bottom after adding a proton at the same electron count. In the baseline problem of Section 2 the precursor has net charge \(-1\) and the final product is neutral. Define the insertion gain

$$
S=E_--E_+.
$$

Sending the added proton to infinity gives \(S\ge0\). The insertion energy in the sign convention of the companion manuscript is \(E_+-E_-=-S\). We do not assume that either spectral bottom is attained. Partial traces, separation of particles to infinity, and virialized minimizing sequences are used in their quadratic-form sense.

We use \(T=T_e+T_{\rm nuc}\) for total kinetic energy and \(V\) for total Coulomb potential energy. A common stability estimate has the form

$$
T+V\ge -BN,
$$

for neutral systems in the bounded-charge class. More generally, where the composition requires it, we use a geometry-uniform electronic lower bound \(T_e+V\ge-D\). Constants are displayed when their dependence matters.

## 2. A refined composition-independent bound for one added proton

### 2.1 Statement

Let the final neutral product have \(L\) nuclei with charges \(z_j\), so that
\(\sum_{j=1}^L z_j=N\) and \(L\le N\). The added proton has label \(y\). Let \(B_{\rm el}>0\) satisfy

$$
T_e+V\ge -B_{\rm el}N
$$
uniformly over the final nuclear configurations. For each final nucleus of charge \(z_j\ge2\) and mass \(m_j\), set

$$
\lambda_j=\frac{z_j(m_j/m_p-1)}{z_j-1},
\qquad
k=\max_{j:z_j\ge2}(1+\lambda_j),
$$

with \(k=0\) if there is no nucleus of charge greater than one. Put
\(e_+=-E_+/N\). Then

$$
0\le S\le (3+k)e_+-k\frac{e_+^2}{B_{\rm el}}
\le B_{\rm el}F(k),
\tag{1}
$$

where

$$
F(k)=
\begin{cases}
3,&0\le k\le3,\\[1mm]
\dfrac{(k+3)^2}{4k},&k>3.
\end{cases}
\tag{2}
$$

Thus a common upper bound on \(k\) and \(B_{\rm el}\) gives a composition-independent insertion bound. The energy-dependent form in (1) can be sharper for a specified product.

### 2.2 Removal and exchange budget

If \(E_+=0\), the deletion costs vanish by separation. Otherwise use a normalized virialized trial state of energy at most \(E_++\varepsilon\), as constructed in Section 3.1. Write \(d_a=-(T_a+V_a)\), where \(V_a\) is the sum of the expected pair interactions involving particle \(a\). The deletion inequality established there gives \(G_a\le d_a+\varepsilon\), where \(G_a\) is the spectral cost of deleting \(a\); in particular \(d_a\ge-\varepsilon\).

Deleting one electron and summing over its labels gives

$$
T_e+2V_{ee}+V_{en}\le N\varepsilon.
\tag{3}
$$

For a nucleus \(j\), write \(T_j\) for its kinetic energy and \(U_j\) for its electrostatic potential due to all other particles. Deleting it gives \(T_j+z_jU_j\le\varepsilon\). The Coulomb identity

$$
\sum_j z_jU_j=2V-(2V_{ee}+V_{en})
$$
then controls the sum of nuclear interaction energies.

For each \(j\) with \(z_j\ge2\), exchange the coordinates of the inserted proton and nucleus \(j\) in the trial wavefunction, while keeping charges and masses attached to their labels. This is an admissible change of trial state because no nuclear symmetry sector is imposed; it is not assumed to be a symmetry of the Hamiltonian. If \(I_{yj}=\langle |y-R_j|^{-1}\rangle\), the changes in kinetic and potential energy are

$$
\delta T=(m_j/m_p-1)T_j+(m_p/m_j-1)T_y,
\qquad
\delta V=(z_j-1)\big[U_y-U_j-(z_j-1)I_{yj}\big].
\tag{4}
$$

For \(z_j=1\), deleting \(j\) leaves the inserted proton in place of a nucleus of mass \(m_j\ge m_p\). Identifying the retained labels, the bottom after deleting \(y\) is no higher, by monotonicity in the retained mass. Thus \(S\le G_j\le d_j+\varepsilon\), including \(j=y\). For \(z_j>1\), substitute the lower bound on \(U_y\) from \(\delta T+\delta V\ge-\varepsilon\) into \(S\le-T_y-U_y+\varepsilon\). Dropping the nonpositive contributions from \(T_y\) and \(I_{yj}\) gives

$$
z_j S\le d_j+(1+\lambda_j)T_j
+z_j\left(1+\frac{1}{z_j-1}\right)\varepsilon.
$$

Summing in the same trial state and using (3) gives

$$
NS\le 3T+kT_{\rm nuc}+O(N\varepsilon).
\tag{5}
$$

The \(O(N\varepsilon)\) term vanishes after the minimizing-sequence limit; it is not a size-dependent constant in the conclusion.

To control the nuclear kinetic energy, homogeneity and the electronic bound imply

$$
sT_e+V\ge-\frac{B_{\rm el}N}{s}\qquad(s>0).
$$

Optimizing in \(s\) gives \(-V\le2\sqrt{B_{\rm el}NT_e}\). Combining this with the virial identity yields

$$
T_{\rm nuc}\le T-\frac{T^2}{B_{\rm el}N},
\qquad
0\le T\le B_{\rm el}N.
$$

Substitution into (5), followed by \(T/N\to e_+\), proves the first inequality in (1). Maximizing \((3+k)u-ku^2\) for \(0\le u\le1\) gives (2).

### 2.3 Explicit stability constant

For comparison with the companion manuscript, set \(A=2Z_{\max}+1\), \(r=L/N\), and \(c=\frac{\pi^2}{2}(3/5)^{3/2}\). The Baxter–Lieb–Thirring estimate gives the admissible choice

$$
B_{\rm el}(r)=\frac{3A^2}{K}\left(\frac{cr}{2}\right)^{2/3},
\tag{6}
$$

where \(K\) is a Lieb–Thirring kinetic constant for spin-\(1/2\) electrons with the usual kinetic prefactor. One may use \(B_{\rm el}(1)\) as a common bound since \(L\le N\). The direct estimate \(K_0=\frac{9}{35}(6\pi^2)^{2/3}/(2\,2^{2/3})\simeq1.23053\) is available from the direct Lieb–Thirring argument cited in [8].

With the illustrative assumptions \(Z_{\max}=9\) and \(m_j\le20m_p\) for nuclei of charge at least two, \(k\le39\), so \(F(k)\le F(39)=147/13\). The original choice \(B_{\rm el}=1444\) Ha gives about \(444{,}316\) eV. Optimizing (6) gives approximately \(365{,}088\) eV with \(K=1\), or \(296{,}692\) eV with \(K=K_0\). These are explicit existence bounds, not estimates of chemical protonation energies.

## 3. A shared budget for insertion and ionization

### 3.1 Sum rule

For a system with spectral bottom \(E=E(N,\mathcal Z)\), define

$$
I=E(N-1,\mathcal Z)-E,
\qquad
G_j=E(N,\mathcal Z\setminus j)-E.
$$

Here \(I\) is the first electronic ionization energy when \(N\ge1\), and \(G_j\) is the cost of removing nucleus \(j\), with all other particles retained. Both are nonnegative by separation at infinity. For every finite Coulomb system in the model,

$$
\boxed{\displaystyle \sum_jG_j+NI\le-3E.}
\tag{7}
$$

For \(N=0\) omit the electronic term. To prove (7), let \(\Psi\) be a normalized form-domain state with energy \(h\le E+\varepsilon\). If \(H_{\widehat a}\) is the Hamiltonian with label \(a\) deleted, the partial trace over that label is a positive trace-one state on the reduced space. Equivalently, it is the integral of the unnormalized slices of \(\Psi\) over the deleted coordinate (and sum over its spin, if applicable). Almost every slice has finite retained kinetic energy and the original symmetry in the retained electrons. Applying the reduced form lower bound to each slice and integrating gives

$$
E_{\widehat a}\le \langle H_{\widehat a}\rangle_\Psi
=h-T_a-V_a,
\qquad E_{\widehat a}-E\le d_a+\varepsilon.
$$

The energy of all particles at infinite separation is zero, so \(E\le0\). Also, \(E\le E_{\widehat a}\le0\) by separating the deleted particle and by complete separation in the reduced system. These inequalities follow from compactly supported trials with separated supports, antisymmetrized when the particles are electrons. They do not require the bottoms to be attained. Thus if \(E=0\), all deletion costs vanish. Otherwise choose \(\varepsilon<-E\). Dilating all positions by a factor \(\ell>0\) gives energy \(T/\ell^2+V/\ell\); minimizing at \(\ell=2T/(-V)\) (since \(h<0\)) keeps the energy between \(E\) and \(E+\varepsilon\) and imposes \(2T+V=0\). Summing the deletion bounds in this dilated state counts each kinetic term once and each pair twice. Every electronic deletion costs the same \(I\), hence

$$
\sum_jG_j+NI\le -T-2V+(N+L)\varepsilon
=3T+(N+L)\varepsilon.
$$

For this fixed system, \(T=-h\to-E\) as \(\varepsilon\downarrow0\), giving (7). The terms are differences from the same initial composition, not sequential removal costs.

For a single-proton insertion at arbitrary final net charge, let \(E=E_+\) and \(Q=\sum_j z_j\). If \(E=0\), \(S\) and, when defined, \(I\) vanish by separation. As in (7), omit the term \(NI\) if \(N=0\). For \(E<0\), sum the comparison inequalities in Section 2.2 in one virialized \(\varepsilon\)-minimizer. Each charge-one nucleus contributes an error \(\varepsilon\); a nucleus with \(z_j>1\) contributes \(z_j(1+1/(z_j-1))\varepsilon\le 2z_j\varepsilon\). Hence

$$
QS\le\sum_j d_j+kT_{\rm nuc}+2Q\varepsilon,
\qquad
NI\le -T_e-2V_{ee}-V_{en}+N\varepsilon.
$$

Here \(\sum_j d_j=-T_{\rm nuc}-2V_{nn}-V_{en}\), where \(V_{nn}\) denotes the nuclear repulsion: every nuclear pair is counted twice and every electron-nucleus pair once. Adding the two inequalities gives

$$
QS+NI\le -T-2V+kT_{\rm nuc}+(2Q+N)\varepsilon
=3T+kT_{\rm nuc}+(2Q+N)\varepsilon.
$$

With \(D>0\) such that \(T_e+V\ge-D\), the kinetic estimate of Section 2.2 gives \(T_{\rm nuc}\le T-T^2/D\) and \(0\le T\le D\). Taking \(\varepsilon\downarrow0\) at fixed composition sends \(T\) to \(-E\) and removes the error. Maximizing over \(-E/D\in[0,1]\) as in (2) yields

$$
QS+NI\le (3+k)(-E)-k\frac{E^2}{D}\le F(k)D,
\tag{8}
$$

For a neutral single-proton product, \(Q=N\). If all nuclei are hydrogen isotopes, \(k=0\), and

$$
\boxed{\displaystyle S+I\le3\,\frac{-E}{N}.}
\tag{9}
$$

This can give a system-specific bound if the required spectral quantities are certified; Appendix A.2 contrasts a spectroscopic illustration with an analytic bound for \(\mathrm H_2\).

Equation (7) also gives \(I\le3(-E)/N\). In neutral products with bounded nuclear charges, stability therefore gives an \(O(1)\) first-ionization bound, uniformly in nuclear masses. This does not apply to a non-virialized, clamped geometry and does not resolve the atomic ionization problem when a single nuclear charge is unbounded.

### 3.2 Proton insertion for arbitrary net charge

When \(N=0\), insertion has zero gain by repulsion and separation. For fixed nuclei and \(n\ge1\) electrons, a Baxter–Lieb–Thirring estimate can be written

$$
T_e+V\ge-b\,n^{1/3}L^{2/3},
\qquad
b=\frac{3(2Z_{\max}+1)^2}{K}\left(\frac{c}{2}\right)^{2/3}.
\tag{10}
$$

When there are many excess electrons, use the fixed-nuclei maximum-ionization theorem and HVZ to replace \(N\) by

$$
n_*=\min\{N,2Q+L\}.
$$

Indeed, for fixed nuclear positions, HVZ identifies the essential threshold of the \(n\)-electron Hamiltonian with its \((n-1)\)-electron bottom (including the same constant nuclear repulsion). By [9], for \(n>2Q+L\) the \(n\)-electron bottom cannot be strictly below this threshold. Iterating equality of the bottoms down to \(n_*\) gives a bound by (10) with \(n=n_*\), still for the form on the original \(N\)-electron space. Integrating over nuclear coordinates then yields the mobile-system form bound. The fixed-nuclei theorem is not asserted for mobile nuclei.

Combining (8) and (10), and discarding \(NI\), gives

$$
\boxed{\displaystyle
0\le S\le bF(k)\,
\left(\frac{\min\{N,2Q+L\}}{Q}\right)^{1/3}
\left(\frac LQ\right)^{2/3}}
\tag{11}
$$

Since
\(L\le Q\) and \(\min\{N,2Q+L\}\le3Q\), this implies

$$
S\le3^{1/3}bF(k).
$$

The bound is uniform in the precursor's net charge, including highly negative ions. For a neutral product it improves to \(S\le bF(k)\). The constants still depend on the assumed charge and mass bounds.

If \(p\le N\) protons neutralize a precursor of charge \(-p\), applying the per-proton estimate along the sequence of intermediate charge states yields

$$
\begin{aligned}
0\le E_{\rm initial}-E_{\rm final}
&\le bF(k)\sum_{s=1}^p
\min\left\{
\left(\frac{N}{N-p+s}\right)^{1/3},\,3^{1/3}
\right\}\\
&\le bF(k)\,p\left(\frac32-\frac12\,3^{-2/3}\right).
\end{aligned}
\tag{12}
$$

For the second inequality, the sum samples the last \(p\) right endpoints of the \(N\) equal subintervals of \([0,1]\) in the decreasing function \(f(x)=\min\{x^{-1/3},3^{1/3}\}\). Their average is at most the average of all \(N\) samples, which is bounded by \(\int_0^1 f(x)\,dx=3/2-3^{-2/3}/2\). Thus the total gain is \(O(p)\), even if \(p\) grows with system size. This is a sequential estimate for adding \(p\) protons; it does not replace them by one nucleus of charge \(p\).

## 4. Inserting a single nucleus of charge \(q>1\)

### 4.1 Composition-favorable comparison

Let a single mobile nucleus of integer charge \(q\ge1\) and mass \(m>0\) be inserted into a precursor of net charge \(-q\), keeping the number \(N\) of electrons fixed. The insertion gain is \(S_q=E_--E_+\), where \(E_+\) is the neutral product bottom in this subsection. For the final nuclei define

$$
J_q=\{j:z_j\ge q,\ m_j z_j\ge m q\},
\qquad
W_q=\sum_{j\in J_q}z_j,
$$

and

$$
k_q=\max_{\substack{j\in J_q\\z_j>q}}
\left(1+\frac{z_j(m_j/m-1)_+}{z_j-q}\right),
\tag{13}
$$

with an empty maximum equal to zero. The inserted nucleus itself belongs to \(J_q\), so \(W_q>0\). With the same \(B_{\rm el}\) and \(F\) as in Section 2,

$$
\boxed{\displaystyle 0\le S_q\le\frac{qN}{W_q}B_{\rm el}F(k_q).}
\tag{14}
$$

Consequently, a family with \(W_q/N\ge f>0\), fixed \(q\), and uniformly bounded \(B_{\rm el}\) and \(k_q\) has a size-independent bound.

To prove (14), use a virialized final trial state of energy at most \(E_++\varepsilon\), and write \(d_j=-T_j-z_jU_j\). If \(E_+=0\), \(S_q=0\) by separation, so assume \(E_+<0\). There are two cases:

- If \(z_j=q\), no comparison of potentials follows from exchanging coordinates. After deleting \(y\), the retained charge-\(q\) nucleus has mass \(m_j\); after deleting \(j\) it has mass \(m\). Since \(m_j\ge m\), the former Hamiltonian has no larger kinetic form upon identifying those labels, with identical potential. Hence \(S_q\le G_j\le d_j+\varepsilon\). For \(j=y\) the two reduced systems coincide.
- If \(b_j=z_j-q>0\), let \(r_j=m_j/m\). The coordinate exchange gives \(\delta T=(r_j-1)T_j+(r_j^{-1}-1)T_y\) and \(\delta V=b_j(U_y-U_j-b_j I_{yj})\). Substitute \(\delta T+\delta V\ge-\varepsilon\) into the upper bound \((z_j/q)S_q\le(z_j/q)(-T_y-qU_y+\varepsilon)\) to obtain

$$
\frac{z_j}{q}S_q
\le d_j+\left(1+\frac{z_j(r_j-1)}{b_j}\right)T_j
+z_j\left(\frac{r_j^{-1}-1}{b_j}-\frac1q\right)T_y
-z_j b_j I_{yj}
+z_j\left(\frac1q+\frac{1}{b_j}\right)\varepsilon.
$$

The coefficient of \(T_y\) in the combined inequality is nonpositive exactly when \(r_j\ge q/z_j\), the condition defining \(J_q\) for \(z_j>q\). The raw exchange term \(\delta T\) need not be nonpositive in \(T_y\); the sign is used only after combining the exchange and deletion estimates. Dropping the nonpositive terms in the combined inequality and bounding the \(T_j\) coefficient by \(k_q\) gives the desired comparison.

Write \(J_{=}\) and \(J_{>}\) for the subsets of \(J_q\) with \(z_j=q\) and \(z_j>q\), respectively. Summing the two cases gives

$$
\frac{W_q}{q} S_q\le
\sum_{j\in J_q} d_j+k_q\sum_{j\in J_{>}}T_j+
\left[|J_{=}|+\sum_{j\in J_{>}}z_j\left(\frac1q+\frac1{b_j}\right)\right]\varepsilon .
$$

For \(j\notin J_q\), the deletion inequality and nonnegativity of \(G_j\) give \(d_j\ge-\varepsilon\). Thus \(\sum_{j\in J_q}d_j\le\sum_j d_j+(L-|J_q|)\varepsilon\). The coefficient of \(\varepsilon\) after this replacement is at most \(2N\): the terms for \(J_{>}\) are at most \(2z_j\) since \(q,b_j\ge1\), while each remaining label contributes at most one, and \(\sum_j z_j=N\). Bounding the kinetic sum by \(T_{\rm nuc}\) and adding the electronic deletion inequality as in (8) yields

$$
\frac{W_q}{q}S_q+NI\le 3T+k_qT_{\rm nuc}+3N\varepsilon.
$$

With \(D=B_{\rm el}N\), substitute \(T_{\rm nuc}\le T-T^2/D\). For the fixed final system, let \(\varepsilon\downarrow0\), so \(T\to-E_+\) and \(3N\varepsilon\to0\). By (2), the right-hand side in the limit is at most \(DF(k_q)\). Dropping \(NI\ge0\) and multiplying by \(q/W_q\) gives (14); no limit in system size is taken in this proof.

For \(q=2\) in an all-hydrogen precursor, \(W_2=2\), so (14) grows with \(N\). This is a limitation of the comparison, not a counterexample to a uniform bound. A common bound for arbitrarily large \(q\) is in any case impossible: a precursor of \(q\) free electrons has \(E_-=0\), while a trial state with one electron bound to the charge-\(q\) nucleus gives

$$
S_q\ge\frac{\mu(m)q^2}{2},
\qquad \mu(m)=\frac{m}{1+m}.
\tag{15}
$$

This diverges as \(q\to\infty\) for masses bounded below.

### 4.2 Variational splitting and the \(L^{6/11}\) estimate

For arbitrary precursor composition and net charge, compare the charge-\(q\) nucleus with \(q\) mobile protons. For a uniform estimate, the original nuclear charges have a common upper bound, all original nuclear masses are at least \(m_p\), and those with charge greater than one have a common upper mass bound. The inserted charge-\(q\) nucleus may have any positive mass. Let \(E_{\rm sep}\) be the bottom with the same electrons and \(q\) separate protons, \(S_{\rm sep}=E_--E_{\rm sep}\), and \(E_q\) the bottom with one added nucleus of charge \(q\). Write \(S_q=E_--E_q\) and let \(L\) be the final number of nuclei in the charge-\(q\) system. For \(N=0\) both gains vanish by repulsion and separation, so assume \(N\ge1\). A packet \(g_a(x)=a^{-3/2}g(x/a)\), with

$$
g(x)=\sqrt{\frac{15}{2\pi}}(1-|x|)_+,
\tag{16}
$$

is attached to the charge-\(q\) center. Given a normalized trial state \(\Psi(X,y)\) of the point-nucleus system, where \(X\) comprises all other coordinates, take the mixture of the unnormalized states \(\Psi(X,y)\prod_{\ell=1}^q g_a(z_\ell-y)\) integrated over \(dy\), with \(z_\ell\) the new proton coordinates. It has trace one and preserves electronic antisymmetry. The center \(y\) is a parameter, not a dynamical coordinate in the proton system, so the trial energy loses the charge-\(q\) nucleus's kinetic contribution \(T_y\).

Let \(\rho_a=|g_a|^2\), \(w_a(r)=r^{-1}-(\rho_a*|\cdot|^{-1})(r)\), and let \(D>0\) bound the charge-\(q\) system by \(T_e+V\ge-D\), uniformly in the nuclear coordinates. For every \(a>0\),

$$
S_q\le S_{\rm sep}
+A a^{1/5}+\frac{P}{a^2}+\frac{R}{a},
\tag{17}
$$

where

$$
A=q(8\pi\eta)^{2/5}(D/K)^{3/5},\quad
P=\frac{5q}{m_p},\quad
R=\binom q2\frac{25}{14},\quad
\eta=\frac{26574848}{79676025}.
\tag{18}
$$

For the constants, \(\int|\nabla g|^2=10\). Newton's theorem gives the potential of \(\rho_1\) at \(0\le s\le1\) as \(5/2-5s^2+5s^3-3s^4/2\); averaging this against \(30s^2(1-s)^2\,ds\) gives \(25/14\), the mean repulsion of two independent unit packets. Scaling gives the terms \(P/a^2\) and \(R/a\). The softened potential is Coulombic outside radius \(a\). For \(s=r/a<1\), \(r w_a(r)=(1-s)^4(1+3s/2)\), giving

$$
0\le w_a(r)\le\frac{\mathbf 1_{\{r<a\}}}{r},
\qquad
\|w_a\|_{5/2}^{5/2}\le8\pi\eta\,a^{1/2}.
$$

Here \(\eta=\int_0^1(1-t^2)^{10}(1+3t^2/2)^3\,dt\): the radial norm integral uses the substitution \(s=t^2\) and bounds the power \(5/2\) of the last factor by \(3\).

The trial energy of the mixture is \(\langle H_q\rangle_\Psi-T_y+P/a^2+R/a+q\mathcal M_a[\Psi]\), with the signed moment defined in (25). Dropping its nonpositive nuclear contribution, Hölder and Lieb–Thirring bound the electronic part, in each normalized slice at fixed nuclear coordinates, by \(\|w_a\|_{5/2}(t_e/K)^{3/5}\), where \(t_e\) is the electronic kinetic expectation in that slice. Integration with the nuclear probability measure and Jensen's inequality replace \(t_e^{3/5}\) by \(T_e^{3/5}\). In a virialized minimizing sequence \(T_e\le T=-\langle H_q\rangle_\Psi\le D\). If \(E_q=0\), \(S_q=0\) and (17) is immediate; otherwise this sequence exists by Section 3.1. The variational bound for \(E_{\rm sep}\), followed by the minimizing limit, gives (17).

Section 3 controls \(S_{\rm sep}\) by telescoping the per-proton bounds. Optimizing the \(a^{-2}\) and \(a^{1/5}\) terms with \(a=(10P/A)^{5/11}\) gives

$$
S_q\le S_{\rm sep}
+\frac{11}{10}(10P)^{1/11}A^{10/11}
+R\left(\frac{A}{10P}\right)^{5/11}.
\tag{19}
$$

For fixed \(q\) and bounded charges, \(n_*=\min\{N,2Q+L\}=O(L)\), so Section 3.2 gives \(D=O(L)\) and \(A=O(L^{3/5})\). The two terms after \(S_{\rm sep}\) in (19) are therefore \(O(L^{6/11})\) and \(O(L^{3/11})\), including for ions with \(N\gg L\). In neutral products, \(L\le N=Q\le Z_{\max}L\) with \(Z_{\max}\) including \(q\). In that class, (19) improves the \(O(N^{2/3})\) estimate obtained by applying Theorem 1 of [18] to charge \(q\): the form comparison in that proof discards the added nuclear repulsions, and the remaining attraction is \(q\) times the same electronic Coulomb moment, estimated by the same near/far decomposition. This comparison is to our own earlier estimate, not a claim about the best bound in the literature. The exponent is not asserted to be optimal. The same upper bound applies to a fixed point source by attaching the packets at the origin and dilating the original particles around that origin.

If \(m\ge m_p/q\), a reverse variational comparison gives \(E_q\le E_{\rm sep}\). In fact, for a neutral product and \(q\ge2\), fragmentation and strict attraction imply \(E_q<E_{\rm sep}\) for each fixed system. Neither result supplies a uniform gap.

### 4.3 Fragmentation and strict binding

For a cluster \(C\) of at least two particles, let \(H_C^{\rm int}\) denote its Hamiltonian after removal of the center-of-mass kinetic energy. We use the threshold statement of the HVZ theorem in the electron-antisymmetric sector [15,16]:

$$
\Sigma_C:=\inf\sigma_{\rm ess}(H_C^{\rm int})
=\min_{\mathcal P}\sum_{B\in\mathcal P}E(B),
$$

where \(\mathcal P\) ranges over partitions of \(C\) into at least two nonempty clusters, with antisymmetry imposed on the electrons in each cluster and no nuclear permutation restriction. A singleton has bottom zero. If \(E(C)<\Sigma_C\), the internal bottom is a discrete eigenvalue. If \(E(C)=\Sigma_C\), choose a minimizing partition and repeat on its fragments. Each step reduces the particle counts of the clusters being split, so the process terminates, whether or not there is an eigenstate at the threshold. The result realizes the bottom as a sum of singleton bottoms and bottoms of clusters strictly below their own thresholds. If two such terminal fragments have opposite net charges \(Q_AQ_B<0\), then

$$
E(A\cup B)<E(A)+E(B).
\tag{20}
$$

To see the strict inequality, set \(\ell=R^\alpha\), \(1/2<\alpha<1\). For each internally bound fragment \(C\), take a normalized internal eigenstate \(\psi\) at \(E(C)\). The below-threshold exponential decay theorem [17] gives \(e^{\gamma |X|}\psi\in L^2\) for some \(\gamma>0\), since \(E(C)<\Sigma_C\); here \(X\) denotes mass-scaled Jacobi coordinates in which the internal kinetic operator is \(-\Delta_X/2\). Choose a smooth radial cutoff \(\chi_\ell\) that is one for \(|X|\le\ell\), zero for \(|X|\ge2\ell\), and has gradient bounded by \(O(\ell^{-1})\). It preserves electronic antisymmetry and \(\|\chi_\ell\psi\|\to1\). Testing the eigenvalue equation with \(\chi_\ell^2\psi\) gives the exact form identity

$$
\frac{\langle\chi_\ell\psi,H_C^{\rm int}\chi_\ell\psi\rangle}
{\|\chi_\ell\psi\|^2}-E(C)
=\frac{\|\,|\nabla_X\chi_\ell|\psi\|^2}{2\|\chi_\ell\psi\|^2}
=O(\ell^{-2}e^{-2\gamma\ell})=o(R^{-1}).
$$

In fact the gradient bound and \(\|\psi\|=1\) already give \(O(\ell^{-2})=o(R^{-1})\) without the exponential estimate. Give the two centers of mass packets of scale \(\ell\) centered a distance \(R\) apart, at kinetic cost \(O(\ell^{-2})\); a singleton needs only this packet. All positions are then within \(O(\ell)\) of their respective centers. Disjoint supports allow electronic antisymmetrization without changing the form expectations. Expanding each interfragment inverse distance gives total interaction \(Q_AQ_B/R+O(\ell/R^2)\), whose negative leading term dominates all errors. The constants in this proof are for fixed fragments.

If the precursor has negative net charge, at least one terminal fragment is negative. Binding that fragment to the inserted positive nucleus by (20), while sending the other fragments to infinity, proves

$$
S_q>0
\tag{21}
$$

for every such precursor and every \(q>0\). This places the final bottom strictly below the channel consisting of the precursor and a free inserted nucleus, but does not show that the full product is bound below every channel.

If a neutral product has a terminal decomposition, every fragment in an energy-realizing decomposition is neutral; otherwise oppositely charged fragments could be combined to lower the energy. Let \(A\) be the neutral fragment containing the inserted nucleus. Dissociating \(A\setminus\{y\}\) and the other product fragments gives

$$
S_q\le E(A\setminus\{y\})-E(A).
\tag{22}
$$

Thus, for classes closed under this reduction, the supremum of the insertion gain can be studied using a single neutral fragment with internal binding. This reduction does not bound its size and does not resolve the high-charge case.

For the reverse comparison of Section 4.2, start with a trial state for \(E_{\rm sep}\). For each of the \(q\) choices of a retained proton, trace out the other \(q-1\) and assign charge \(q\) and mass \(m\) to the retained label. Averaging gives the original interactions with the precursor, deletes the mutual proton repulsions, and multiplies the total kinetic energy of the added protons by \(m_p/(qm)\le1\). Taking the minimizing limit gives \(E_q\le E_{\rm sep}\).

For a neutral product, apply this averaging within the terminal fragments of \(E_{\rm sep}\), with a center-of-mass packet of arbitrarily small kinetic energy for each bound fragment. For each choice \(i\) of the retained label, let \(B_i\) be the sum of the modified fragment bottoms, so \(E_q\le B_i\) by separation. The same average gives \(q^{-1}\sum_i B_i\le E_{\rm sep}-J\), where \(J\) is the sum of the within-fragment repulsion expectations of pairs of added protons in the original internal bound states. If a fragment contains two added protons, \(J>0\). Otherwise the modified fragment retaining the label has charge \(q-1\), and the fragments losing their added protons have charge \(-1\), since the original fragments were neutral. Refining those modified fragments into terminal ones preserves \(B_i\) and leaves at least one fragment of each sign. Combining such a pair via (20) gives \(E_q<B_i\) for each \(i\). Both cases give \(E_q<E_{\rm sep}\); the improvement is system-specific.

## 5. A uniformly controlled softened source and the remaining short-range term

### 5.1 The softened-source comparison

Fix \(q\ge2\) and \(a>0\). Let \(u_a=\rho_a*|\cdot|^{-1}\), with \(\rho_a\) from Section 4.2, and let \(E_{q,a}^{\rm soft}\) denote the bottom obtained by adding a fixed source of charge \(q\) at the origin that interacts via \(q u_a\), with no source self-energy. The original nuclei remain mobile. For precursors of charge \(-q\) under the proton-insertion hypotheses of Section 3,

$$
0\le E_--E_{q,a}^{\rm soft}
\le S_{\rm sep}
+\frac{5q}{m_pa^2}
+\frac{25}{14a}\binom q2.
\tag{23}
$$

The upper bound follows by placing \(q\) proton packets at the origin in a softened-source trial state. Their mean interaction with every original particle is exactly that of the source; only their kinetic energy and mutual repulsion remain. The proton-insertion bound makes (23) uniform in system size for fixed \(q,a\).

Let \(E_q(m)\) be the bottom with a mobile point nucleus of charge \(q\) and mass \(m\), and \(E_{q,0}^{\rm fix}\) the bottom with a fixed point source. Since the softened and point interactions differ only within radius \(a\), a uniform bound for the point insertion is reduced to an upper bound on

$$
E_{q,a}^{\rm soft}-E_q(m).
\tag{24}
$$

For each fixed system, \(E_q(m)\downarrow E_{q,0}^{\rm fix}\) as \(m\to\infty\), but this limit cannot be interchanged with the system-size limit on the basis of the estimates here.

### 5.2 The exact local moment

For a normalized state \(\Psi\) of the point-nucleus system, define

$$
\mathcal M_a[\Psi]=
\left\langle
\sum_{i=1}^Nw_a(|x_i-y|)
-\sum_{j\ {\rm original}}Z_jw_a(|R_j-y|)
\right\rangle_\Psi.
\tag{25}
$$

The electrostatic cost in replacing the point potential by the softened potential in the same state is exactly \(q\mathcal M_a\). Dropping \(T_y\) and comparing each softened slice after translating \(y\) to the origin gives \(E_{q,a}^{\rm soft}\le\langle H_q\rangle_\Psi-T_y+q\mathcal M_a[\Psi]\). Newton's theorem gives, with \(F_a(r)=\int_{|x|\le r}\rho_a(x)\,dx\),

$$
\mathcal M_a=
\int_0^a\frac{1-F_a(r)}{r^2}
\big[n_e(r)-Q_{\rm orig}(r)\big]\,dr,
\tag{26}
$$

where \(n_e(r)\) and \(Q_{\rm orig}(r)\) are the expected electron count and original nuclear charge within radius \(r\) of \(y\). The integral follows by writing \(w_a(r)=\int_r^a(1-F_a(s))\,ds/s^2\) for \(r<a\) and integrating each sign separately. A uniform upper bound on \(\mathcal M_a\) along a minimizing sequence for each system would suffice for (24). For example, a uniform estimate

$$
n_e(r)-Q_{\rm orig}(r)\le Cr^{1+\delta},
\qquad 0<r<a,\quad \delta>0,
\tag{27}
$$

would give \(\mathcal M_a\le Ca^\delta/\delta\).

The global Lieb–Thirring estimate controls the electronic contribution by \(O(N^{3/5})\) at fixed radius on states with \(T_e=O(N)\), but does not prove the local cancellation in (26). In fact, for fixed \(q,m\) and each fixed \(a>0\), consider a neutral system with \(N-q\) original protons and localize \(y\) by a smooth packet in the ball of radius \(a/16\). Put \(k=\lfloor N^{1/2}\rfloor\) electron orbitals on a grid of spacing comparable to \(a k^{-1/3}\) in the annulus \(a/8\le |x|\le 3a/16\), with disjoint supports of radii less than one quarter of the spacing. Each selected electron has \(a/16\le |x-y|\le a/4\) on its support. Place all other particles in unit-size packets separated from one another and the central group by at least \(N^3\), and use a Slater determinant for the electrons.

The central orbitals cost \(O(k^{5/3}/a^2)\) in kinetic energy; localizing \(y\) costs \(O(a^{-2})\), and the remote packets cost \(O(N)\). The central electron-nucleus attraction has magnitude \(O(k/a)\). For the central electron repulsion, at grid distance comparable to \(s\) spacings each orbital has \(O(s^2)\) neighbors, each contributing \(O(k^{1/3}/(sa))\). Summing over \(s=1,\ldots,O(k^{1/3})\) gives \(O(k^2/a)\) in total. All pairs involving remote particles contribute \(O(N^2/N^3)\) in absolute value. Thus \(T=O(N)\) and \(|\langle V\rangle|=O(N)\). No original nucleus contributes to (25), and \(u_a(r)\le u_a(0)=5/(2a)\), so \(\mathcal M_a\ge 3k/(2a)\to\infty\). These trial states are not asserted to approach the spectral bottom; they disprove only a moment bound based on the extensive energy estimates alone.

### 5.3 Fixed-radius probe and interpolation criterion

For fixed \(a>0\), let \(C_p\) be a uniform bound for inserting one more proton into the product class. Testing the system with an extra proton in the packet \(g_a(z-y)\) gives, for \(m\ge m_p\),

$$
\mathcal U_a[\Psi]\le C_p+\varepsilon+
\frac{5}{a^2}\left(\frac1{m_p}+\frac1m\right)
+\frac{5q}{2a},
\tag{28}
$$

where

$$
\mathcal U_a[\Psi]=
\left\langle\sum_i u_a(|x_i-y|)
-\sum_{j\ {\rm original}}Z_j u_a(|R_j-y|)\right\rangle_\Psi.
$$

Indeed, the trial state \(\Psi(X,y)g_a(z-y)\) adds kinetic energy \(5(m_p^{-1}+m^{-1})/a^2\), since the cross term in the \(y\)-gradient integrates to zero. Its added potential expectation is \(qu_a(0)-\mathcal U_a[\Psi]\). The variational bound and the fact that the next proton lowers the bottom by at most \(C_p\) give (28). Its right-hand side diverges as \(a\downarrow0\): the probe controls a smoothed potential at fixed radius, not the singular moment in (25).

For an exact criterion, interpolate the potential of the **mobile** source of mass \(m\) by \(u_a+t w_a\), \(0\le t\le1\), and denote the corresponding bottom by \(e(t)\). Thus \(e(1)=E_q(m)\); \(e(0)\) is the mobile softened bottom, not \(E_{q,a}^{\rm soft}\). The variational form expectation is affine in \(t\) with slope \(-q\mathcal M_a\), so \(e\) is concave. Moreover, \(e\) is Lipschitz on \([0,1]\) for each fixed system. Indeed, the Coulomb terms are infinitesimally form-bounded and \(u_a\) is bounded, so the interpolated forms obey \(H(t)\ge T/2-C\) with \(C\) independent of \(t\) for that system. Sending a compact precursor trial away from the source gives \(e(t)\le E_-\). The kinetic energies of trial states within one unit of \(e(t)\) are consequently bounded uniformly in \(t\). The same form bound for \(w_a\) bounds their slopes. Testing at a second parameter with these near-minimizers and then reversing the parameters proves the Lipschitz assertion; the constant need not be uniform in system size.

At an interior differentiability point, a trial state within \(\varepsilon\) of \(e(t)\) satisfies, for \(h>0\) with \(t\pm h\in[0,1]\),

$$
\frac{e(t-h)-e(t)-\varepsilon}{h}
\le q\mathcal M_a
\le\frac{e(t)-e(t+h)+\varepsilon}{h}.
$$

Taking \(\varepsilon\downarrow0\) and then \(h\downarrow0\) shows that \(q\mathcal M_a\to-e'(t)\) along every minimizing sequence at that \(t\). Nondifferentiability points require no choice of minimizing state or derivative: they form a null set, and the Lipschitz property gives absolute continuity through the endpoints.

By concavity, \(e\) is nondecreasing up to a maximum and nonincreasing thereafter. In particular, the integrated positive part of \(e'\) is \(\max e-e(0)\), and the integrated negative response is

$$
\int_0^1(-e'(t))_+\,dt=\max_{0\le t\le1}e(t)-e(1).
\tag{29}
$$

Dropping the mobile center's kinetic form and translating each slice to the origin gives \(E_{q,a}^{\rm soft}\le e(0)\). Together with \(e(t)\le E_-\), this gives \(0\le\max e-E_{q,a}^{\rm soft}\le E_--E_{q,a}^{\rm soft}\), uniformly bounded by (23). Thus (29) exceeds the spectral difference (24) by a nonnegative, uniformly bounded amount. Equivalently, \(S_q\) exceeds (29) by \(E_--\max e\), also between zero and the bound in (23). A uniform upper bound on any of these three quantities therefore gives one on the others. No control of every minimizer at \(t=1\) is required. Concavity and systemwise Lipschitz continuity alone do not bound the drop uniformly: for example, \(e_n(t)=-n^2(t-1+1/n)_+\) is flat on every compact subinterval of \([0,1)\) for sufficiently large \(n\), but its drop is \(n\).

### 5.4 Mobile-source recoil

Let \(H_{\rm fix}=T+V\) be the Hamiltonian with a point source fixed at the origin and all original particles mobile. If \(P\) is the total momentum of those particles and the inserted source has mass \(m\), separation of the total center of mass gives the exact identity

$$
E_q(m)=\inf\sigma\left(H_{\rm fix}+\frac{P^2}{2m}\right).
\tag{30}
$$

For each finite system of total original mass \(M\),

$$
0\le E_q(m)-E_{q,0}^{\rm fix}
\le\frac{M}{M+m}|E_{q,0}^{\rm fix}|.
\tag{31}
$$

The upper bound follows from \(P^2\le2MT\) as forms and Coulomb scaling: the bottom of \((1+M/m)T+V\) is \(E_{q,0}^{\rm fix}/(1+M/m)\). This proves convergence system by system, but the right-hand side is not uniform as \(M\) grows. A uniform **upper bound on the insertion gain** for the fixed source already bounds the mobile gain by (30). In the reverse direction, a mobile bound at one fixed mass does not give a fixed-source bound by (31). Uniform \(O(1)\) energy errors and \(\langle P^2\rangle=O(1)\) in fixed-source trial states would suffice to bound the recoil difference uniformly. The extensive kinetic estimate does not provide that control.

## 6. Conclusion and open problem

For fixed \(q>1\), the main quantitative result is the composition-independent \(O(L^{6/11})\) insertion bound (19), under the charge and mass hypotheses of Section 4.2. The comparison (14) gives the stronger \(O(1)\) bound for families with sufficient qualifying nuclear charge. The proton insertion and ionization bounds (8), (11), and (12) supply the uniform estimates used in the splitting argument, and (20)–(22) give strict favorability relative to the entrance channel and a reduction to internally bound neutral products.

The composition-independent \(O(1)\) question is left open for fixed \(q>1\). Its benchmark is a point nucleus of charge \(q=2\) inserted into a pure-hydrogen precursor of net charge \(-2\). The unresolved estimate is a uniform bound on the integrated short-range response (29), or equivalently a uniform upper bound on (24). Manuscript III [19] focuses on this benchmark, isolates the energy gained beyond separated neutral helium and hydrogen, and examines a complementary splitting argument. That open extension does not affect the proton theorem of Manuscript I.

No claim of bibliographic priority is made. The estimates concern relaxed spectral bottoms in the stated vacuum model. They do not directly apply to clamped nuclei, insertion at a prescribed metastable site, periodic solids, finite-temperature acidity, charge reservoirs, relativistic Hamiltonians, or a restricted nuclear symmetry sector unless separately proved.

## Appendix A. Nuclear symmetry sectors and analytic checks

### A.1 Species-resolved symmetry

Suppose nuclei of each species have identical charge and mass and are restricted to a bosonic or fermionic symmetry sector, including spin if modeled. Let \(h\) be the number of nuclei of the inserted species in the final product, \(S\) the insertion gain, and \(I\) the first ionization energy. The partial-trace and separation arguments preserve the symmetry of the retained labels of each species. Summing one-particle deletion inequalities in a virialized minimizing sequence gives

$$
\boxed{\displaystyle hS+NI\le3|E|.}
\tag{32}
$$

For neutral products with bounded nuclear charges, \(|E|\le BN\); if \(h/N\ge f>0\), then \(S\le3B/f\). The count \(h\) must refer to the inserted species. Counting all charge-one nuclei together is not valid when their isotopes differ. A coordinate exchange between nuclei of distinct species is generally not admissible in a fixed nuclear symmetry sector, so the exchange proof of Section 2 does not extend automatically. This limitation of that proof does not rule out a different method.

### A.2 Small-system bounds

For one free electron, insertion of a proton gives the exact hydrogenic gain

$$
S=I=\frac{\mu_p}{2}\ {\rm Ha},\qquad \mu_p=\frac{m_p}{1+m_p}.
\tag{33}
$$

For \(\mathrm H^-+\mathrm H^+\), a configuration-wise one-center estimate gives \(E(\mathrm H_2)\ge-4\) Ha, while dissociation gives \(E(\mathrm H^-)\le-\mu_p/2\) Ha. Thus

$$
0<S\le4-\frac{\mu_p}{2}\ {\rm Ha}\simeq95.25\ {\rm eV}.
\tag{34}
$$

For comparison, the spectroscopic estimates \(D_0(\mathrm H_2)\simeq4.478\) eV, \(|E(\mathrm H)|\simeq13.598\) eV, and \(I(\mathrm H_2)\simeq15.426\) eV [3,5; 18, §2] give \(3[2(13.598)+4.478]/2-15.426\simeq32.1\) eV when inserted into (9). This number is illustrative: neither the use of experimental data in (9) nor the certified but conservative interval (34) proves a \(32\) eV bound for the exact Hamiltonian or for hydrogen aggregates.

For two free electrons and an inserted charge-two nucleus of mass \(m\), a two-electron exponential trial state gives

$$
E_2(m)\le-\frac{729\mu}{256},\qquad \mu=\frac{m}{1+m},
$$

while fixing the nucleus in electronic sections and dropping electron repulsion gives \(E_2(m)\ge-4\). Hence

$$
\frac{729\mu}{256}\le S_2\le4\quad{\rm Ha}.
\tag{35}
$$

This is an analytic check for one precursor, not a uniform result for arbitrary hydrogen aggregates.

Strict binding for each system does not imply a uniform positive binding margin if all positive masses are allowed. For a precursor of \(q\) free electrons, a one-center form decomposition gives \(E_q(m)\ge-mq^4/2\), hence \(0<S_q(m)\le mq^4/2\to0\) as \(m\downarrow0\). Conversely, bounded insertion gains and a common energy per particle do not by themselves imply convergence of the insertion gain; a thermodynamic or defect limit needs a specified sequence and boundary conditions.

## References

1. S. G. Lias and J. E. Bartmess, [“Gas-Phase Ion Thermochemistry”](https://webbook.nist.gov/chemistry/ion/), *NIST Chemistry WebBook*, SRD 69.
2. L. D. Landau and E. M. Lifshitz, *Quantum Mechanics: Non-Relativistic Theory*, 3rd ed. (Pergamon Press, 1977).
3. National Institute of Standards and Technology, [“Hydrogen: Gas Phase Ion Energetics Data”](https://webbook.nist.gov/cgi/cbook.cgi?ID=C1333740&Units=SI&Mask=20#Ion-Energetics), *NIST Chemistry WebBook*, SRD 69.
4. National Institute of Standards and Technology, [“Hydrogen Fluoride: Gas Phase Ion Energetics Data”](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7664393&Units=SI&Mask=20#Ion-Energetics), *NIST Chemistry WebBook*, SRD 69.
5. R. C. Shiell, X. Hu, Q. J. Hu, and J. W. Hepburn, “Threshold Ion-Pair Production Spectroscopy (TIPPS) of H₂ and D₂,” *Faraday Discussions* **115**, 331–343 (2000). [doi:10.1039/a909428h](https://doi.org/10.1039/a909428h).
6. E. H. Lieb and R. Seiringer, *The Stability of Matter in Quantum Mechanics* (Cambridge University Press, 2010). [doi:10.1017/CBO9780511819681](https://doi.org/10.1017/CBO9780511819681).
7. E. H. Lieb, [“Quantum Mechanics, The Stability of Matter and Quantum Electrodynamics”](https://arxiv.org/abs/math-ph/0401004), arXiv:math-ph/0401004 (2004).
8. L. Schimmer, “The State of the Lieb–Thirring Conjecture,” in *The Physics and Mathematics of Elliott Lieb*, Vol. 2 (EMS Press, 2022), pp. 253–275. [doi:10.4171/90-2/39](https://doi.org/10.4171/90-2/39).
9. E. H. Lieb, [“Bound on the Maximum Negative Ionization of Atoms and Molecules”](https://doi.org/10.1103/PhysRevA.29.3018), *Physical Review A* **29**, 3018–3028 (1984).
10. P. T. Nam, “The Ionization Problem in Quantum Mechanics,” in *The Physics and Mathematics of Elliott Lieb*, Vol. 2 (EMS Press, 2022), pp. 93–120. [doi:10.4171/90-2/34](https://doi.org/10.4171/90-2/34).
11. C. Hainzl, M. Lewin, and J. P. Solovej, “The Thermodynamic Limit of Quantum Coulomb Systems. Part II. Applications,” *Advances in Mathematics* **221**, 488–546 (2009). [doi:10.1016/j.aim.2008.12.011](https://doi.org/10.1016/j.aim.2008.12.011).
12. É. Cancès, A. Deleurence, and M. Lewin, “A New Approach to the Modeling of Local Defects in Crystals: The Reduced Hartree-Fock Case,” *Communications in Mathematical Physics* **281**, 129–177 (2008). [doi:10.1007/s00220-008-0481-x](https://doi.org/10.1007/s00220-008-0481-x).
13. J. R. Baxter, “Inequalities for Potentials of Particle Systems,” *Illinois Journal of Mathematics* **24**, 645–652 (1980). [doi:10.1215/ijm/1256047480](https://doi.org/10.1215/ijm/1256047480).
14. E. H. Lieb and W. E. Thirring, “Bound for the Kinetic Energy of Fermions Which Proves the Stability of Matter,” *Physical Review Letters* **35**, 687–689 (1975). [doi:10.1103/PhysRevLett.35.687](https://doi.org/10.1103/PhysRevLett.35.687).
15. B. Simon, “Geometric Methods in Multiparticle Quantum Systems,” *Communications in Mathematical Physics* **55**, 259–274 (1977). [doi:10.1007/BF01614550](https://doi.org/10.1007/BF01614550).
16. G. Teschl, *Mathematical Methods in Quantum Mechanics*, 2nd ed. (American Mathematical Society, 2014).
17. S. Agmon, *Lectures on Exponential Decay of Solutions of Second-Order Elliptic Equations* (Princeton University Press, 1982).
18. A. Villar García, [“A Uniform Bound on Proton Insertion in Finite Coulomb Systems with Mobile, Labeled Nuclei”](./manuscript.md), Manuscript I.
19. A. Villar García, [“A Single Charge-Two Defect in Mobile Coulomb Hydrogen”](./manuscript3.md), Manuscript III.
