# Nuclear insertion in mobile Coulomb systems: Ionization budgets and higher-charge bounds

**Alfonso Villar García**  
Independent Researcher, Santiago de Compostela, A Coruña, Spain

## Abstract

For fixed integer charge \(q>1\), the energy gain from inserting a mobile point nucleus into a finite Coulomb system is at most \(O(L^{6/11})\), where \(L\) is the number of nuclei in the final system. We assume bounded original nuclear charges, original nuclear masses at least the proton mass, and a common upper mass bound only for original nuclei of charge greater than one. The bound is independent of the precursor net charge and the inserted nucleus's positive mass; no upper mass bound is required for original nuclei of charge one. The proof compares relaxed spectral bottoms in a model with labeled nuclei and antisymmetric electrons. A shared virial budget couples nuclear-removal costs to electronic ionization, while a variational splitting comparison transfers proton-insertion estimates to a single nucleus of charge \(q\). For neutral products, a separate exchange estimate gives an \(O(1)\) bound when enough nuclear charge belongs to nuclei satisfying explicit charge and mass conditions. The exponent reflects the optimization used and is not asserted to be optimal. These results do not settle whether the charge-two insertion gain in pure hydrogen is uniformly bounded in system size. We identify the missing input as a suitable short-range spectral-response bound or, equivalently in this case, a bound on the relative energy of the neutral helium defect.

**Keywords:** Coulomb systems; proton insertion; ionization energy; stability of matter; fragmentation; high-charge nuclei

## 1. Scope and model

Theorem 4 of the companion manuscript [1] bounds the gain from inserting a proton into a precursor of charge \(-1\), uniformly in size and geometry and without requiring hydrogen in the precursor. It applies to mobile, labeled nuclei with charges bounded above, all masses at least \(m_p\), and a common upper mass bound for nuclei of charge greater than one. The present proofs do not require that theorem: Sections 2 and 3 establish the proton estimates used below within this paper. The question here is what changes when one inserts a single nucleus of charge \(q>1\) rather than \(q\) protons. All energies are spectral bottoms, which may be dissociation thresholds rather than eigenvalues.

Classical maximum-ionization results bound how many electrons a prescribed nuclear system can bind. Lieb's fixed-nuclei bound [2] is used here only to control electronic slices at fixed nuclear coordinates; [2] also gives a related, weaker result for dynamical nuclei. Nam [3] surveys the ionization problem and distinguishes it from bounds on first ionization energies. Our insertion problem changes the nuclear composition by adding a mobile nucleus at a fixed electron count. It compares relaxed spectral bottoms and does not require a bound product or resolve the maximum-ionization problem.

**What can be proved for \(q>1\)?** The main result is (19): for fixed \(q\), the gain is \(O(L^{6/11})\) for arbitrary precursor net charge under the bounds in Section 4.2, uniformly over positive source masses. The exponent comes from balancing the electronic attraction lost by smearing the source, \(O(L^{3/5}a^{1/5})\), with the localization cost \(O(a^{-2})\); the mutual proton repulsion then contributes \(O(L^{3/11})\). For neutral products, (14) gives \(O(1)\) when enough nuclear charge belongs to qualifying nuclei. The key tool is the shared budget (7), \(\sum_j G_j+NI\le-3E\): nuclear deletion costs and first ionization draw on the same virial estimate. Sections 2 and 3 use it and the coordinate comparison to control each proton insertion, including at arbitrary net charge.

**Why is \(q=2\) in pure hydrogen still open?** The general splitting bound applies, but grows with \(L\). The exchange bound also fails to give uniformity because only the inserted nucleus qualifies. Sections 5 and 6 show what additional control would suffice: a bound on the short-range response or, equivalently in this case, on the excess gain beyond isolated helium formation. The result is a reduction, not a claim that either estimate is impossible.

We consider finite systems in vacuum, in atomic units, with \(N\) spin-\(1/2\) electrons and \(L\) mobile nuclei of positive integer charge. Electrons are antisymmetric in their joint position-spin variables. Nuclei are labeled and have no imposed permutation symmetry, except in Appendix A.1. The form domain is the spatial \(H^1\) subspace with the indicated symmetry; for each finite system, the Coulomb terms are infinitesimally form-bounded relative to the total kinetic energy. All nuclear masses are finite and positive. The proton-exchange estimates in Sections 2 and 3 additionally assume that all nuclear masses are at least the proton mass \(m_p\). Bounds uniform over a family in those estimates require a common upper bound on charges and on masses of nuclei of charge greater than one.

More explicitly, with electronic positions \(x_i\) and nuclear positions \(R_j\), the Hilbert space and Hamiltonian are

$$
\mathcal H_{N,L}=\bigwedge\nolimits^N L^2(\mathbb R^3;\mathbb C^2)
\otimes L^2(\mathbb R^{3L}),\qquad H=T+V,
$$

$$
\begin{aligned}
T&=-\frac12\sum_i\Delta_{x_i}-\sum_j\frac{\Delta_{R_j}}{2m_j},\\
V&=\sum_{i<i'}\frac1{|x_i-x_{i'}|}
-\sum_{i,j}\frac{z_j}{|x_i-R_j|}
+\sum_{j<j'}\frac{z_jz_{j'}}{|R_j-R_{j'}|}.
\end{aligned}
$$

For a precursor with \(N\) electrons and a list \(\mathcal Z_-\) of nuclear charges and masses, let \(E_-\) be its spectral bottom. Let \(E_+\) be the bottom after adding a proton at the same electron count. In the baseline problem of Section 2 the precursor has net charge \(-1\) and the final product is neutral. Define the insertion gain

$$
S=E_--E_+.
$$

Sending the added proton to infinity gives \(S\ge0\). The insertion energy in the sign convention of the companion manuscript is \(E_+-E_-=-S\). We do not assume that either spectral bottom is attained. Partial traces, separation of particles to infinity, and virialized minimizing sequences are used in their quadratic-form sense.

We use \(T=T_e+T_{\rm nuc}\) for total kinetic energy and \(V\) for total Coulomb potential energy. Stability of matter [4,5] gives bounds of the form

$$
T+V\ge -BN,
$$

for neutral systems in the bounded-charge class. More generally, where the composition requires it, we use a geometry-uniform electronic lower bound \(T_e+V\ge-D\). Constants are displayed when their dependence matters.

### 1.1 Deletion and virialized trial states

**Lemma (single-particle deletion).** Let \(\Psi\) be a normalized form-domain state with energy \(h\le E+\varepsilon\). If \(H_{\widehat a}\) is the Hamiltonian with label \(a\) deleted, the partial trace over that label is a positive trace-one state on the reduced space. Equivalently, write \(\Psi_\xi\) for the unnormalized slice at the deleted coordinate \(\xi\), including its spin if \(a\) is an electron. Almost every slice has finite retained kinetic energy and remains antisymmetric in the retained electrons. The reduced form on each slice is bounded below by \(E_{\widehat a}\|\Psi_\xi\|^2\); integrating (and summing over spin when applicable) gives \(E_{\widehat a}\) on the lower-bound side because the squared norms integrate to one. On the form side, precisely the kinetic term for \(a\) and the pairs involving \(a\) are absent. Thus, with \(d_a=-(T_a+V_a)\),

$$
E_{\widehat a}\le \langle H_{\widehat a}\rangle_\Psi
=h-T_a-V_a,
\qquad E_{\widehat a}-E\le d_a+(h-E)\le d_a+\varepsilon.
$$

The energy of all particles at infinite separation is zero, so \(E\le0\). Also, \(E\le E_{\widehat a}\le0\) by separating the deleted particle and by complete separation in the reduced system. These inequalities follow from compactly supported trials with separated supports, antisymmetrized when the particles are electrons. They do not require the bottoms to be attained. Thus if \(E=0\), all deletion costs vanish. Otherwise choose \(\varepsilon<-E\). Dilating all positions by a factor \(\ell>0\) gives energy \(T/\ell^2+V/\ell\); minimizing at \(\ell=2T/(-V)\) (since \(h<0\)) keeps the energy between \(E\) and \(E+\varepsilon\) and imposes \(2T+V=0\). In this state \(T=-h\), where \(h\) is now its dilated energy.

## 2. Proton-insertion tools: Removal, exchange, and stability

### 2.1 Neutral-product bound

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

If \(E_+=0\), the deletion costs vanish by separation. Otherwise use a normalized virialized trial state of energy at most \(E_++\varepsilon\), as constructed in Section 1.1. Write \(d_a=-(T_a+V_a)\), where \(V_a\) is the sum of the expected pair interactions involving particle \(a\). The deletion inequality established there gives \(G_a\le d_a+\varepsilon\), where \(G_a\) is the spectral cost of deleting \(a\); in particular \(d_a\ge-\varepsilon\).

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

For comparison with the companion manuscript, set \(A_{\rm B}=2Z_{\max}+1\), \(r=L/N\), and \(c=\frac{\pi^2}{2}(3/5)^{3/2}\). Combining Baxter's electrostatic inequality [6] with the Lieb–Thirring kinetic inequality [7] gives the admissible choice

$$
B_{\rm el}(r)=\frac{3A_{\rm B}^2}{K}\left(\frac{cr}{2}\right)^{2/3},
\tag{6}
$$

where \(K\) is a Lieb–Thirring kinetic constant for spin-\(1/2\) electrons with the usual kinetic prefactor. One may use \(B_{\rm el}(1)\) as a common bound since \(L\le N\). The direct estimate \(K_0=\frac{9}{35}(6\pi^2)^{2/3}/(2\,2^{2/3})\simeq1.23053\) is available from the direct Lieb–Thirring argument cited in [8].

Illustrative numerical values are given in [Supplement S.1](./supplementary_material.md#s1-illustrative-proton-insertion-constants). They are not used in the subsequent bounds.

## 3. A shared budget for insertion and ionization

### 3.1 Sum rule

For a system with spectral bottom \(E=E(N,\mathcal Z)\), define

$$
I=E(N-1,\mathcal Z)-E,
\qquad
G_j=E(N,\mathcal Z\setminus j)-E.
$$

Here \(I\) is the first electronic ionization energy when \(N\ge1\), and \(G_j\) is the cost of removing nucleus \(j\), with all other particles retained. Both are nonnegative by separation at infinity.

**Theorem 1 (shared deletion budget).** For every finite Coulomb system in the model,

$$
\boxed{\displaystyle \sum_jG_j+NI\le-3E.}
\tag{7}
$$

For \(N=0\) omit the electronic term. Use a single virialized trial state as in Section 1.1. Summing the deletion bounds in this dilated state counts each kinetic term once and each pair twice. Every electronic deletion costs the same \(I\), hence

$$
\sum_jG_j+NI\le -T-2V+(N+L)\varepsilon
=3T+(N+L)\varepsilon.
$$

The same dilated state is used for every deletion. The exact summed error is \((N+L)(h-E)\), bounded by \((N+L)\varepsilon\); no approximation of a reduced bottom is needed. For this fixed system, \(0\le h-E\le\varepsilon\) and \(T=-h\to-E\) as \(\varepsilon\downarrow0\), giving (7) before any comparison across system sizes. The terms are differences from the same initial composition, not sequential removal costs.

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

To see why this is a form bound, fix a collision-free nuclear configuration \(R=(R_1,\ldots,R_L)\) and let \(U_n(R)\) be the antisymmetric \(n\)-electron spectral bottom, including the constant nuclear repulsion. Fixed-nuclei HVZ [9,10] puts the threshold of the \(n\)-electron essential spectrum at \(U_{n-1}(R)\): electrons escaping the fixed centers have nonnegative kinetic and mutual repulsion energy with bottom zero. The possible retained-electron energies have minimum \(U_{n-1}(R)\), since \(U_j(R)\) is nonincreasing in \(j\) by separation. In particular, \(U_n(R)\le U_{n-1}(R)\).

A strict inequality would make \(U_n(R)\) a bound eigenvalue below the threshold. Lieb's fixed-nuclei bound \(N_c<2Q+L\) [2] excludes this for \(n>2Q+L\). Hence \(U_n(R)=U_{n-1}(R)\) at each such step, even if the bottom is not attained. Iterating at the **same** \(R\) gives \(U_N(R)=U_{n_*}(R)\), and (10) gives \(U_{n_*}(R)\ge-b\,n_*^{1/3}L^{2/3}\).

For almost every \(R\), the mobile trial state's slice \(\Psi_R\) is still an antisymmetric \(N\)-electron form-domain vector. Its electronic form, including the nuclear repulsion at \(R\), is at least \(U_N(R)\|\Psi_R\|^2\), and thus at least \(-b\,n_*^{1/3}L^{2/3}\|\Psi_R\|^2\). Integrating this inequality yields \(T_e+V\ge-b\,n_*^{1/3}L^{2/3}\) on normalized mobile trial states. Only the fixed-geometry spectral bottoms have been identified: there is no reduction of the mobile Hilbert space, no equality asserted between mobile spectral bottoms, and no maximum-ionization theorem for mobile nuclei used here.

Since \(Q\le Z_{\max}L\), we have \(n_*\le(2Z_{\max}+1)L\). The resulting electronic form bound is therefore linear in \(L\) with a coefficient independent of \(N\).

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

To prove (14), use a virialized final trial state of energy at most \(E_++\varepsilon\), and write \(d_j=-T_j-z_jU_j\). If \(E_+=0\), \(S_q=0\) by separation, so assume \(E_+<0\). The coordinate interchange below preserves the norm, form domain, and electronic antisymmetry; it need not preserve the Hamiltonian. There are two cases:

- If \(z_j=q\), no comparison of potentials follows from exchanging coordinates. After deleting \(y\), the retained charge-\(q\) nucleus has mass \(m_j\); after deleting \(j\) it has mass \(m\). Since \(m_j\ge m\), the former Hamiltonian has no larger kinetic form upon identifying those labels, with identical potential. Hence \(S_q\le G_j\le d_j+\varepsilon\). For \(j=y\) the two reduced systems coincide.
- If \(b_j=z_j-q>0\), let \(r_j=m_j/m\). The coordinate exchange gives \(\delta T=(r_j-1)T_j+(r_j^{-1}-1)T_y\) and \(\delta V=b_j(U_y-U_j-b_j I_{yj})\). Substitute \(\delta T+\delta V\ge-\varepsilon\) into the upper bound \((z_j/q)S_q\le(z_j/q)(-T_y-qU_y+\varepsilon)\) to obtain

$$
\frac{z_j}{q}S_q
\le d_j+\left(1+\frac{z_j(r_j-1)}{b_j}\right)T_j
+z_j\left(\frac{r_j^{-1}-1}{b_j}-\frac1q\right)T_y
-z_j b_j I_{yj}
+z_j\left(\frac1q+\frac{1}{b_j}\right)\varepsilon.
$$

In this substitution, \(\delta T+\delta V\ge-\varepsilon\) gives \(U_y\ge U_j+b_jI_{yj}-(\delta T+\varepsilon)/b_j\). The coefficient of \(T_y\) therefore combines the deletion contribution \(-z_j/q\) and the exchange contribution \(z_j(r_j^{-1}-1)/b_j\). Their sum is \(z_j(q-r_jz_j)/[qr_j(z_j-q)]\), nonpositive exactly when \(r_j\ge q/z_j\), the condition defining \(J_q\) for \(z_j>q\). The sign is used only in the combined inequality, not in the exchange kinetic energy alone. Dropping this term and the nonpositive term \(-z_jb_jI_{yj}\), and bounding the \(T_j\) coefficient by \(k_q\), gives the desired comparison.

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

**Theorem 2 (insertion of a nucleus of fixed charge \(q>1\)).** Fix an integer \(q>1\). Assume the original nuclear charges have a common upper bound, all original nuclear masses are at least \(m_p\), and the original nuclei of charge greater than one have a common upper mass bound. Insert a single mobile nucleus of charge \(q\) and arbitrary mass \(m>0\) without changing the electron count. Denote the product spectral bottom by \(E_q(m)\); it is the \(E_+\) of Section 4.1 when the product is neutral. If \(L\) is the final number of nuclei and \(S_q=E_--E_q(m)\), then

$$
0\le S_q\le C L^{6/11}.
$$

An explicit choice of \(C\) is given below. It depends on \(q\) and the common bounds on the original nuclei, but not on \(L\), the precursor net charge, or \(m\). No upper mass bound is required for the original nuclei of charge one.

**Proof.** The lower bound is by separation. Let \(E_{\rm sep}\) be the bottom with \(q\) added mobile protons in place of the one charge-\(q\) nucleus, and \(S_{\rm sep}=E_--E_{\rm sep}\). For \(N=0\) both gains vanish by repulsion and separation, so assume \(N\ge1\). Use a packet \(g_a(x)=a^{-3/2}g(x/a)\), with

$$
g(x)=\sqrt{\frac{15}{2\pi}}(1-|x|)_+,
\tag{16}
$$

centered at the charge-\(q\) nucleus. Given a normalized form-domain trial \(\Psi(X,y)\), with \(X\) comprising all other coordinates, set \(\Phi_y(X,z)=\Psi(X,y)\prod_{\ell=1}^q g_a(z_\ell-y)\), where \(z_\ell\) are the proton coordinates. Almost every slice belongs to the form domain and is electronically antisymmetric. The positive mixture \(\int|\Phi_y\rangle\langle\Phi_y|\,dy\) has trace \(\int\|\Phi_y\|^2dy=1\), since the packets are normalized. One can apply the variational lower bound for \(E_{\rm sep}\) to each unnormalized slice and integrate it, with no derivative in the parameter \(y\); the source kinetic term \(T_y\) is absent.

Let \(\rho_a=|g_a|^2\) and \(w_a(r)=r^{-1}-(\rho_a*|\cdot|^{-1})(r)\). For a normalized trial \(\Psi\), define the signed short-range moment

$$
\mathcal M_a[\Psi]=
\left\langle
\sum_{i=1}^Nw_a(|x_i-y|)
-\sum_{j\ {\rm original}}Z_jw_a(|R_j-y|)
\right\rangle_\Psi .
\tag{16a}
$$

Let \(D>0\) bound the charge-\(q\) system by \(T_e+V\ge-D\), uniformly in the nuclear coordinates. For every \(a>0\),

$$
S_q\le S_{\rm sep}
+A_{\rm sm}a^{1/5}+\frac{P}{a^2}+\frac{R}{a},
\tag{17}
$$

where

$$
A_{\rm sm}=q(8\pi\eta)^{2/5}(D/K)^{3/5},\quad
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

The trial energy of the mixture is \(\langle H_q\rangle_\Psi-T_y+P/a^2+R/a+q\mathcal M_a[\Psi]\). Smearing weakens the source's attraction to electrons, increasing the energy, and weakens its repulsion from the original nuclei, decreasing the energy. For an upper bound, drop the nonpositive nuclear correction. In a normalized slice at fixed nuclear coordinates let \(\rho_e\) be the electronic density and \(t_e\) the electronic kinetic expectation. Hölder and \(K\int\rho_e^{5/3}\le t_e\) give \(\int w_a(|x-y|)\rho_e(x)\,dx\le\|w_a\|_{5/2}(t_e/K)^{3/5}\). Averaging over nuclear coordinates with the squared slice norms as probability weights and applying Jensen's inequality bounds the average of \(t_e^{3/5}\) by \(T_e^{3/5}\). In a virialized minimizing sequence \(T_e\le T=-\langle H_q\rangle_\Psi\le D\). If \(E_q(m)=0\), \(S_q=0\) and (17) is immediate; otherwise this sequence exists by Section 1.1. The variational bound for \(E_{\rm sep}\), followed by the minimizing limit, gives (17).

Each of the \(q\) proton additions falls under (11), with the same charge and mass bounds on the original nuclei and with no restriction on the intermediate net charges. Thus \(S_{\rm sep}\le q\,3^{1/3}bF(k)\) using common constants from Section 3.2. The inserted charge-\(q\) source is not present in any of those comparisons. Differentiating \(A_{\rm sm}a^{1/5}+Pa^{-2}\) gives the balance \(A_{\rm sm}a^{1/5}=10Pa^{-2}\) at the unique minimizer \(a=(10P/A_{\rm sm})^{5/11}\). The sum there is \(\frac{11}{10}A_{\rm sm}a^{1/5}\). Evaluating the repulsion at this same radius, without claiming to minimize all three terms together, gives

$$
S_q\le S_{\rm sep}
+\frac{11}{10}(10P)^{1/11}A_{\rm sm}^{10/11}
+R\left(\frac{A_{\rm sm}}{10P}\right)^{5/11}.
\tag{19}
$$

Choose \(Z_{\max}\) to bound all original charges and \(q\), and use the resulting \(b\) from (10) for both comparisons. Let \(\overline m\ge m_p\) be a common upper mass bound for the original nuclei of charge greater than one, and put \(\overline k=1+2(\overline m/m_p-1)\), which bounds \(k\) in the proton comparisons by Section 2.1. Here \(Q\) includes the inserted charge \(q\), so \(n_*\le(2Z_{\max}+1)L\) and we may take \(D=b(2Z_{\max}+1)^{1/3}L\), independently of \(N\) and \(m\). Thus \(A_{\rm sm}=A_*L^{3/5}\) with

$$
A_*=q(8\pi\eta)^{2/5}\left(\frac{b(2Z_{\max}+1)^{1/3}}{K}\right)^{3/5}.
$$

The two terms after \(S_{\rm sep}\) in (19) then scale as \(L^{6/11}\) and \(L^{3/11}\). Since \(F\) is nondecreasing and \(L\ge1\), one admissible constant in Theorem 2 is

$$
C=q\,3^{1/3}bF(\overline k)
+\frac{11}{10}(10P)^{1/11}A_*^{10/11}
+R\left(\frac{A_*}{10P}\right)^{5/11},
$$

where \(P,R,\eta\) are given in (18). This proves the theorem.

The exponent \(6/11\) is the exponent of this upper bound, obtained by balancing the smearing estimate against packet localization. No matching lower bound is proved, and the argument does not rule out a smaller exponent or a uniform bound. In neutral products, \(L\le N=Q\le Z_{\max}L\) with \(Z_{\max}\) including \(q\). In that class, (19) improves on the \(O(N^{2/3})\) estimate obtained by adapting the proof of Theorem 1 of [1]: after discarding the added nuclear repulsions, the attractive term is \(q\) times the electronic Coulomb moment bounded by the same near/far decomposition. This comparison does not enter the proof of (19). The same upper bound applies to a fixed point source by attaching the packets at the origin and dilating the original particles around that origin.

If \(m\ge m_p/q\), a reverse variational comparison gives \(E_q(m)\le E_{\rm sep}\). Under the same mass condition, for a neutral product, fragmentation and strict attraction imply \(E_q(m)<E_{\rm sep}\) for each fixed system. Neither result supplies a uniform gap.

### 4.3 Fragmentation and strict binding

**Proposition (terminal fragmentation).** In the model of Section 1, every finite nonempty cluster has a terminal partition whose fragment bottoms sum to the cluster bottom. Each terminal fragment is either a singleton or has its internal bottom strictly below the essential spectrum. Any two terminal fragments of opposite net charges satisfy (20). In particular, every such partition realizing the bottom of a neutral cluster consists of neutral fragments.

**Proof.**

For a cluster \(C\) of at least two particles, let \(H_C^{\rm int}\) denote its Hamiltonian after removal of the center-of-mass kinetic energy. The Hamiltonian is a finite nonrelativistic Coulomb operator with finite positive masses, no external fields, and pair potentials that vanish at large separation and are infinitesimally form-bounded relative to the kinetic form. The internal kinetic form is positive definite in the relative coordinates. We work in the full space of electron spins, antisymmetric in the joint position-spin variables, with labeled nuclei and no nuclear permutation constraint. Electron permutations commute with the center-of-mass separation because the electron masses are equal. The removed center-of-mass kinetic operator has bottom zero, so the full and internal spectral bottoms agree. On this internal space we use the threshold statement of the HVZ theorem in the electron-antisymmetric sector [9,10]:

$$
\Sigma_C:=\inf\sigma_{\rm ess}(H_C^{\rm int})
=\min_{\mathcal P}\sum_{B\in\mathcal P}E(B),
$$

Here \(\mathcal P\) ranges over partitions into at least two nonempty clusters, including all distributions of the electrons among the fragments, subject only to their total number. Assignments that differ only by relabeling electrons give the same channel energy. The fragment spaces are antisymmetric under electron permutations within each fragment. Conversely, for fragment trials localized in disjoint spatial regions, antisymmetrizing across fragments gives orthogonal terms for distinct assignments of electrons to those regions. After normalization the energy expectation is unchanged, so no such electron distribution is excluded. A singleton has bottom zero.

Since \(E(C)\le\Sigma_C\), there are two cases. If \(E(C)<\Sigma_C\), the internal bottom is a discrete eigenvalue and the cluster is terminal. If \(E(C)=\Sigma_C\), the minimum over the finite set of partitions is attained. Replace \(C\) by the fragments of a minimizing partition: the sum of spectral bottoms is unchanged and each new fragment has strictly fewer particles than \(C\). Repeating this step terminates in singletons and clusters with bottoms strictly below their own thresholds. The iteration uses equality of energies, not existence or absence of an eigenstate at threshold. If two such terminal fragments have opposite net charges \(Q_AQ_B<0\), then

$$
E(A\cup B)<E(A)+E(B).
\tag{20}
$$

To see the strict inequality, set \(\ell=R^\alpha\), \(1/2<\alpha<1\). For each internally bound fragment \(C\), take a normalized internal eigenstate \(\psi\) at \(E(C)\). In mass-scaled Jacobi coordinates \(X\), the internal kinetic operator is \(-\Delta_X/2\). Choose a smooth radial cutoff \(\chi_\ell\) that is one for \(|X|\le\ell\), zero for \(|X|\ge2\ell\), and has gradient bounded by \(O(\ell^{-1})\). The mass-scaled internal norm is invariant under electron permutations, so the cutoff preserves electronic antisymmetry. Also \(\|\chi_\ell\psi\|\to1\) by dominated convergence. Testing the eigenvalue equation with \(\chi_\ell^2\psi\) gives

$$
\frac{\langle\chi_\ell\psi,H_C^{\rm int}\chi_\ell\psi\rangle}
{\|\chi_\ell\psi\|^2}-E(C)
=\frac{\|\,|\nabla_X\chi_\ell|\psi\|^2}{2\|\chi_\ell\psi\|^2}
=O(\ell^{-2})=o(R^{-1}).
$$

The error estimate uses only the cutoff gradient bound and normalization of \(\psi\). Give the two centers of mass packets of scale \(\ell\) centered a distance \(R\) apart, at kinetic cost \(O(\ell^{-2})\); a singleton needs only this packet. All positions are then within \(O(\ell)\) of their respective centers. Disjoint supports allow electronic antisymmetrization without changing the form expectations. Expanding each interfragment inverse distance gives total interaction \(Q_AQ_B/R+O(\ell/R^2)\), whose negative leading term dominates all errors. The constants in this proof are for fixed fragments.

If an energy-realizing terminal partition of a neutral cluster contained a charged fragment, it would contain two fragments of opposite net charge. Combining them by (20) and separating them from the other fragments would lower the total energy, a contradiction. This proves the proposition.

If the precursor has negative net charge, at least one terminal fragment is negative. Binding that fragment to the inserted positive nucleus by (20), while sending the other fragments to infinity, proves

$$
S_q>0
\tag{21}
$$

for every such precursor and every \(q>0\). This places the final bottom strictly below the channel consisting of the precursor and a free inserted nucleus, but does not show that the full product is bound below every channel.

For a neutral product, let \(A\) be the fragment containing the inserted nucleus in an energy-realizing terminal partition. Dissociating \(A\setminus\{y\}\) and the other product fragments gives

$$
S_q\le E(A\setminus\{y\})-E(A).
\tag{22}
$$

Thus, for classes closed under this reduction, the supremum of the insertion gain can be studied using a single neutral fragment with internal binding. This reduction does not bound its size and does not resolve the high-charge case.

For the reverse comparison of Section 4.2, assume \(m\ge m_p/q\) and start with a trial state for \(E_{\rm sep}\). For each of the \(q\) choices of a retained proton, trace out the other \(q-1\) and assign charge \(q\) and mass \(m\) to the retained label. Averaging gives the original interactions with the precursor, deletes the mutual proton repulsions, and multiplies the total kinetic energy of the added protons by \(m_p/(qm)\le1\). Taking the minimizing limit gives \(E_q(m)\le E_{\rm sep}\).

For a neutral product, apply this averaging within the terminal fragments of \(E_{\rm sep}\), with a center-of-mass packet of arbitrarily small kinetic energy for each bound fragment. For each choice \(i\) of the retained label, let \(B_i\) be the sum of the modified fragment bottoms, so \(E_q(m)\le B_i\) by separation. The same average gives \(q^{-1}\sum_i B_i\le E_{\rm sep}-J\), where \(J\) is the sum of the within-fragment repulsion expectations of pairs of added protons in the original internal bound states. If a fragment contains two added protons, \(J>0\). Otherwise the modified fragment retaining the label has charge \(q-1\), and the fragments losing their added protons have charge \(-1\), since the original fragments were neutral. Refining those modified fragments into terminal ones preserves \(B_i\) and leaves at least one fragment of each sign. Combining such a pair via (20) gives \(E_q(m)<B_i\) for each \(i\). Both cases give \(E_q(m)<E_{\rm sep}\); the improvement is system-specific.

## 5. A short-range response criterion for uniform insertion

This section separates a softened problem, whose insertion gain is uniformly bounded at fixed smoothing radius, from the short-range correction for a point source. It identifies an equivalent criterion for uniform insertion, including at \(q=2\) in pure hydrogen, without bounding that correction uniformly. The separate supplement contains the technical estimates (25)–(28) and the paired-deletion estimates (34)–(35).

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

Let \(E_{q,0}^{\rm fix}\) be the bottom with a fixed point source of charge \(q\). Since the softened and point interactions differ only within radius \(a\), a uniform bound for insertion of the mobile point nucleus is reduced to an upper bound on

$$
E_{q,a}^{\rm soft}-E_q(m).
\tag{24}
$$

For each fixed system, \(E_q(m)\downarrow E_{q,0}^{\rm fix}\) as \(m\to\infty\), but this limit cannot be interchanged with the system-size limit on the basis of the estimates here.

### 5.2 The missing short-range estimate

At fixed \(a\), the point and softened interactions differ only inside radius \(a\). Comparing a point-source trial state with the fixed softened problem by conditioning on the source position gives

$$
E_{q,a}^{\rm soft}\le \langle H_q\rangle_\Psi-T_y+q\mathcal M_a[\Psi].
$$

Thus an upper bound on the signed moment (16a) along point-source minimizing sequences would suffice. The extensive kinetic estimate in Section 4.2 controls only the unsigned electronic contribution by \(O(L^{3/5})\) at fixed \(a\). It does not control the electron–nucleus cancellation. Supplement S.4 also constructs trial states with extensive kinetic and potential energies but divergent signed moment; these are not near-minimizers and do not disprove a uniform insertion bound.

An equivalent formulation uses the bottom \(e(t)\) for the mobile source with interpolated interaction \(u_a+t w_a\), \(0\le t\le1\), with \(e(1)=E_q(m)\). The integrated negative spectral response is

$$
\mathcal R_a=\int_0^1(-e'(t))_+\,dt=\max_{0\le t\le1}e(t)-e(1).
\tag{29}
$$

Since \(E_{q,a}^{\rm soft}\le e(0)\le\max e\le E_-\), (23) gives \(0\le S_q-\mathcal R_a\le E_--E_{q,a}^{\rm soft}=O(1)\) at fixed \(a\). This identifies what must be bounded, without bounding it. The proof and the fixed-radius probe comparison are in Supplement S.4.

### 5.3 Mobile-source recoil

Let \(H_{\rm fix}=T+V\) be the Hamiltonian with a point source fixed at the origin and all original particles mobile. If \(P\) is the total momentum of those particles and the inserted source has mass \(m\), separation of the total center of mass gives the exact identity

$$
E_q(m)=\inf\sigma\left(H_{\rm fix}+\frac{P^2}{2m}\right).
\tag{30}
$$

For each finite system of total original mass \(\mathcal M\),

$$
0\le E_q(m)-E_{q,0}^{\rm fix}
\le\frac{\mathcal M}{\mathcal M+m}|E_{q,0}^{\rm fix}|.
\tag{31}
$$

The upper bound follows from \(P^2\le2\mathcal M T\) as forms and Coulomb scaling: the bottom of \((1+\mathcal M/m)T+V\) is \(E_{q,0}^{\rm fix}/(1+\mathcal M/m)\). This proves convergence system by system, but (31) gives no system-size-uniform recoil bound. A uniform **upper bound on the insertion gain** for the fixed source already bounds the mobile gain by (30). In the reverse direction, a mobile bound at one fixed mass does not give a fixed-source bound by (31). Uniform \(O(1)\) energy errors and \(\langle P^2\rangle=O(1)\) in fixed-source trial states would suffice to bound the recoil difference uniformly. The extensive kinetic estimate does not provide that control.

## 6. The charge-two defect in pure hydrogen

### 6.1 The neutral comparison

Let \(M\) be the number of original charge-one nuclei, all with mass at least \(m_p\). Let \(A_M\) and \(D_M\) denote the hydrogen-only bottoms with \(M\) and \(M+2\) electrons, respectively, and let \(B_M=B_M(m)\) be the neutral bottom with \(M+2\) electrons and one additional charge-two nucleus of mass \(m>0\). Until a common isotope is specified, the isotope list is implicit and only matched systems are compared. The insertion gain is \(S_2=D_M-B_M\). Write \(B_0=E_{\rm He}(m)\) for the two-electron helium bottom and \(A_0=0\).

Let \(b_{\rm H}\) be a geometry-uniform stability constant for charge-one nuclei, with an electronic lower bound \(-b_{\rm H}n\) when \(n\ge M\); (10) gives such a constant. Equation (7) applied at \(n=M+1,M+2\) bounds the change from detaching two electrons. Define

$$
a_M=A_M-D_M,\qquad b_M=A_M+E_{\rm He}(m)-B_M .
$$

Here \(b_M\) is the **relative neutral defect energy**: it measures the energy gained by allowing the neutral product to relax rather than keeping neutral helium and neutral hydrogen separated. Then

$$
0\le a_M\le 6b_{\rm H},\qquad b_M\ge0,\qquad
S_2=-E_{\rm He}(m)+b_M-a_M .
\tag{32}
$$

The nonnegativity of \(b_M\) follows by separation. Since \(-4\le E_{\rm He}(m)\le0\) in Hartrees (see Appendix A.2), a uniform bound on \(S_2\) is equivalent to a uniform bound on \(b_M\), even across source masses. If the product decomposes at its bottom, let \(J\) be the subset of original nuclei in the source-containing terminal fragment. All terminal fragments are neutral by Section 4.3. Comparing the hydrogen bottom with the corresponding separated neutral fragments gives \(b_M\le A(J)+E_{\rm He}(m)-B(J;m)\). Thus adding neutral spectators that dissociate at the bottom does not increase the relative neutral defect energy above that of the fragment containing the source.

### 6.2 Uniform paired deletion bounds

For this subsection fix a common isotope for the original nuclei. The deletion argument itself is uniform in that isotope mass and valid for every \(m>0\). There is a constant \(C_{\rm del}\), independent of \(M,k,m\), such that

$$
0\le A_{M-k}-A_M\le 3 b_{\rm H}k,\qquad
0\le B_{M-k}-B_M\le C_{\rm del}k
\quad(1\le k\le M).
\tag{33}
$$

The proof, including the removal probabilities and their Hardy bounds, is given in Supplement S.5.

### 6.3 What the paired bounds do not imply

For a fixed common isotope and \(1\le k\le M\), compare the two doped bottoms at the same source mass \(m\). The isolated helium term cancels, so the change in relative neutral defect energy is exactly the difference of deletion costs:

$$
b_M-b_{M-k}=(B_{M-k}-B_M)-(A_{M-k}-A_M).
\tag{36}
$$

By (33), this difference is bounded in absolute value by a constant times \(k\). The uniform defect bound would instead require a uniform upper bound on the right-hand side, independent of \(k\) as well as \(M\). These formulations are equivalent: set \(k=M\) for one direction and use \(b_{M-k}\ge0\) for the other. Equivalently, the signed one-step differences must have partial sums bounded above. Summability of their positive parts is sufficient, not necessary; even an upper bound of order \(1/M\) on each positive increment would not suffice by summation alone. Equation (33) provides no such relative control. The direct electrostatic alternative is the integrated response (29), not a bound on the electron and nuclear contributions separately.

For a counterexample, certified lower bounds \(L_M\le A_M\) and doped trial upper bounds \(U_M\ge B_M\) would suffice if \(L_M-U_M-6b_{\rm H}\) diverged along a subsequence. In the homogeneous case \(A_{M+K}\le A_M+A_K\) by separation; stability and subadditivity give \(e_{\rm H}=\inf_{k\ge1} A_k/k=\lim_M A_M/M\). Thus \(Me_{\rm H}\le A_M\) can be used if it has a certified lower estimate, not if \(e_{\rm H}\) is merely replaced by an upper estimate from a trial. The nonnegative remainder \(A_M-Me_{\rm H}\) need not be bounded on the basis of subadditivity alone. Neither a large short-range moment in arbitrary trial states nor a finite-basis crossing at fixed nuclear separation supplies this spectral comparison.

## 7. Conclusion

For fixed \(q>1\), the main quantitative result is the composition-independent \(O(L^{6/11})\) insertion bound (19), under the charge and mass hypotheses of Section 4.2. The comparison (14) gives the stronger \(O(1)\) bound for families with sufficient qualifying nuclear charge. The proton insertion and ionization bounds (8), (11), and (12) supply the uniform estimates used in the splitting argument, and (20)–(22) give strict favorability relative to the entrance channel and a reduction to internally bound neutral products.

For \(q=2\) in pure hydrogen, a uniform insertion bound is equivalent to a uniform bound on the relative neutral defect energy \(b_M\). For a common isotope, this is exactly a uniform upper bound on the relative deletion cost (36), over both the system size and the deleted block size. Equation (33) bounds the individual costs, but not their difference at the required scale. The integrated response (29) gives an equivalent electrostatic criterion. Neither a uniform bound nor a divergent Coulomb sequence is established; the proton result of the companion work is unaffected.

The estimates concern relaxed spectral bottoms in the stated vacuum model. They do not directly apply to insertion at a prescribed metastable site, periodic solids, finite-temperature acidity, charge reservoirs, relativistic Hamiltonians, or a restricted nuclear symmetry sector unless separately proved. The short-range and relative deletion criteria identify targets for further work on charge-two insertion; they do not require that work for any bound proved here.

## Appendix A. Nuclear symmetry sectors and analytic checks

### A.1 Species-resolved symmetry

Suppose nuclei of each species have identical charge and mass and are restricted to a bosonic or fermionic symmetry sector, including spin if modeled. Let \(h\) be the number of nuclei of the inserted species in the final product, \(S\) the insertion gain, and \(I\) the first ionization energy. The partial-trace and separation arguments preserve the symmetry of the retained labels of each species. Summing one-particle deletion inequalities in a virialized minimizing sequence gives

$$
\boxed{\displaystyle hS+NI\le3|E|.}
\tag{A1}
$$

For neutral products with bounded nuclear charges, \(|E|\le BN\); if \(h/N\ge f>0\), then \(S\le3B/f\). The count \(h\) must refer to the inserted species. Counting all charge-one nuclei together is not valid when their isotopes differ. A coordinate exchange between nuclei of distinct species is generally not admissible in a fixed nuclear symmetry sector, so the exchange proof of Section 2 does not extend automatically. This limitation of that proof does not rule out a different method.

### A.2 Small-system bounds

For one free electron, insertion of a proton gives the exact hydrogenic gain

$$
S=I=\frac{\mu_p}{2}\ {\rm Ha},\qquad \mu_p=\frac{m_p}{1+m_p}.
\tag{A2}
$$

For \(\mathrm H^-+\mathrm H^+\), a configuration-wise one-center estimate gives \(E(\mathrm H_2)\ge-4\) Ha, while dissociation gives \(E(\mathrm H^-)\le-\mu_p/2\) Ha. Thus

$$
0<S\le4-\frac{\mu_p}{2}\ {\rm Ha}\simeq95.25\ {\rm eV}.
\tag{A3}
$$

For two free electrons and an inserted charge-two nucleus of mass \(m\), a two-electron exponential trial state gives

$$
E_2(m)\le-\frac{729\mu}{256},\qquad \mu=\frac{m}{1+m},
$$

while fixing the nucleus in electronic sections and dropping electron repulsion gives \(E_2(m)\ge-4\). Hence

$$
\frac{729\mu}{256}\le S_2\le4\quad{\rm Ha}.
\tag{A4}
$$

This is an analytic check for one precursor, not a uniform result for arbitrary hydrogen aggregates.

Strict favorability relative to the entrance channel does not imply a uniform positive margin over all positive source masses. For a precursor of \(q\) free electrons, drop their kinetic energy and mutual repulsion, and allocate \(1/q\) of the source kinetic form to each source–electron attraction. In the source coordinate each resulting hydrogenic form has mass \(qm\) and charge \(q\), so is bounded below by \(-mq^3/2\). Summing gives \(E_q(m)\ge-mq^4/2\). By (21), \(0<S_q(m)\le mq^4/2\to0\) as \(m\downarrow0\). Conversely, bounded insertion gains and a common energy per particle do not by themselves imply convergence of the insertion gain; a thermodynamic or defect limit needs a specified sequence and boundary conditions.

## Data availability

The analytical results require no data. The Supplementary Material provides the spectroscopic sources cited in S.1, the illustrative fixed-proton calculation described in S.3, and additional estimates and proofs supporting Sections 5 and 6 (S.4–S.5).

## Conflict of interest

The author has no conflicts to disclose.

## References

1. A. Villar García, “A Uniform Bound on Proton Insertion in Finite Coulomb Systems with Mobile, Labeled Nuclei,” *Journal of Mathematical Physics*, manuscript no. JMP26-AR-03716 (under review).
2. E. H. Lieb, [“Bound on the Maximum Negative Ionization of Atoms and Molecules”](https://doi.org/10.1103/PhysRevA.29.3018), *Physical Review A* **29**, 3018–3028 (1984).
3. P. T. Nam, “The Ionization Problem in Quantum Mechanics,” in *The Physics and Mathematics of Elliott Lieb*, Vol. 2 (EMS Press, 2022), pp. 93–120. [doi:10.4171/90-2/34](https://doi.org/10.4171/90-2/34).
4. E. H. Lieb and R. Seiringer, *The Stability of Matter in Quantum Mechanics* (Cambridge University Press, 2010). [doi:10.1017/CBO9780511819681](https://doi.org/10.1017/CBO9780511819681).
5. E. H. Lieb, [“Quantum Mechanics, The Stability of Matter and Quantum Electrodynamics”](https://arxiv.org/abs/math-ph/0401004), arXiv:math-ph/0401004 (2004).
6. J. R. Baxter, “Inequalities for Potentials of Particle Systems,” *Illinois Journal of Mathematics* **24**, 645–652 (1980). [doi:10.1215/ijm/1256047480](https://doi.org/10.1215/ijm/1256047480).
7. E. H. Lieb and W. E. Thirring, “Bound for the Kinetic Energy of Fermions Which Proves the Stability of Matter,” *Physical Review Letters* **35**, 687–689 (1975). [doi:10.1103/PhysRevLett.35.687](https://doi.org/10.1103/PhysRevLett.35.687).
8. L. Schimmer, “The State of the Lieb–Thirring Conjecture,” in *The Physics and Mathematics of Elliott Lieb*, Vol. 2 (EMS Press, 2022), pp. 253–275. [doi:10.4171/90-2/39](https://doi.org/10.4171/90-2/39).
9. B. Simon, “Geometric Methods in Multiparticle Quantum Systems,” *Communications in Mathematical Physics* **55**, 259–274 (1977). [doi:10.1007/BF01614550](https://doi.org/10.1007/BF01614550).
10. G. Teschl, *Mathematical Methods in Quantum Mechanics: With Applications to Schrödinger Operators*, 2nd ed., Graduate Studies in Mathematics, vol. 157 (Providence, RI: American Mathematical Society, 2014), 356 pp. ISBN 978-1-4704-1704-8.
