# Spin-resolved nuclear deletion and insertion in mobile Coulomb systems

**Alfonso Villar García**  
Independent Researcher, Santiago de Compostela, A Coruña, Spain

## Abstract

Particle deletion at fixed total spin can give several precursor spin sectors. We resolve a common virial budget into nuclear insertion and electronic ionization branches. For identical spin-\(\tfrac12\) protons, exact weights give size-uniform insertion bounds at positive proton fraction and bounded nuclear charges, independently of net charge, except for the upper branch near maximal polarization. Deletion by blocks does not improve the one-step bound for the fully polarized precursor of a product one spin unit below maximal polarization. For higher spins, a finite hierarchy of moments gives the branch weights. For spin one, the additional moment is governed by the cubic \(SU(3)\supset SO(3)\) missing-label operator. Exact spectra give positive lower bounds on both extreme weights at \((n,S)=(6,2)\) and \((12,3)\), where the first moment controls neither. No coordinate exchange between different nuclear species is used.

**Keywords:** Coulomb systems; proton insertion; fermionic symmetry; spin sectors; virial bounds; ionization

## 1. Sectors and admissible deletions

Consider a finite isolated Coulomb system with equal-mass spin-\(\tfrac12\) protons, fermionic in their joint position-spin variables, and antisymmetric electrons. There are \(n\ge1\) identical protons of the inserted species in the product. Other nuclei, if present, are labeled or obey the usual bosonic or fermionic statistics separately by species, with no restriction on total spin. No spin-dependent terms are included. We leave the electron spin unrestricted and impose the product condition \(\mathbf J^2=S(S+1)\) on the \(n\) protons of the inserted species, in units \(\hbar=1\). All magnetic substates are available.

The species-level deletion budget comes from [2, Appendix A.1], and the electronic form estimate used below comes from [2, Sec. 3.2]. The contribution here is to resolve the budget by retained spin and use the branch weights to bound the corresponding Coulomb spectral differences. The spin weights themselves are not claimed as new representation-theoretic results. We derive the spin-\(\tfrac12\) formula directly and relate it to standard Young branching in Sec. 2.1; Secs. 4 and 5 apply the budget to a spin-one species and to successive proton deletions, respectively.

Let \(E_+(S)\) be the product spectral bottom and \(E_-(J)\) the precursor bottom after deleting one inserted-species proton, keeping electron count fixed and prescribing total spin \(J\) for the \(n-1\) retained protons. Define \(G_J=E_-(J)-E_+(S)\). Standard angular-momentum addition allows \(J=S-\tfrac12\) or \(S+\tfrac12\), omitting nonexistent sectors [4]. For each allowed \(J\), \(G_J\ge0\): take compactly supported precursor trials, add a remote proton, couple its spin with the precursor's multiplet to total spin \(S\), then antisymmetrize across the disjoint spatial supports. Spin rotations preserve the precursor energy and localization of a full spin multiplet. Distinct assignments of the remote proton have disjoint supports and the same form value, so antisymmetrization leaves the normalized trial comparison unchanged in the separation limit. This argument proves the sign for each allowed \(J\) without assuming bound ground states.

## 2. Branch weights and the virial estimate

On a normalized product trial of spin \(S\), let \(s_i\) be the spin operator of proton \(i\). Permutation symmetry in expectations implies

$$
\big\langle\mathbf J\cdot s_i\big\rangle
=\frac{S(S+1)}{n},\qquad
\big\langle(\mathbf J-s_i)^2\big\rangle
= S(S+1)+\tfrac34-\frac{2S(S+1)}n.
$$

The first identity follows by summing \(\mathbf J\cdot s_i\) over the labels to obtain \(\mathbf J^2\); the expectations agree because a permutation changes the trial only by a sign. The reduced state has support only on the two allowed parent spins. For \(S>0\) with both branches available, their Casimir eigenvalues are \(S^2-1/4\) and \(S^2+2S+3/4\), with difference \(2S+1\). Subtracting the lower eigenvalue from the retained Casimir mean and dividing by this difference gives

$$
w_+=\frac{(S+1)(1-2S/n)}{2S+1},
\qquad w_-=1-w_+,
\tag{1}
$$

where \(+\) denotes \(J=S+\tfrac12\). Formula (1) assigns zero weight to the nonexistent branch in either endpoint case; \(S=0\) has \(w_+=1\), and \(S=n/2\) has \(w_+=0\). We omit zero-weight terms throughout.

Let \(N\) be the electron count. If \(N\ge1\), let \(E_{\rm ion}(S)\) be the spectral bottom with one electron removed, all nuclei retained, and the same proton spin \(S\). Electron spin is unrestricted in both systems. Set \(I=E_{\rm ion}(S)-E_+(S)\).

**Proposition.** The spin-resolved deletion costs obey

$$
n\sum_J w_J G_J+ NI\le 3|E_+(S)|.
\tag{2}
$$

The electronic term is omitted when \(N=0\).

*Proof.* For deletion of proton \(i\), project the trial onto the eigenspaces of \((\mathbf J-s_i)^2\) before tracing out \(i\). Each projection commutes with the permutations of the retained protons, so it preserves their joint spatial-spin antisymmetry. It also commutes with the retained quadratic form. Thus there are no cross terms between the projected components in that form. Tracing over the deleted coordinate and spin gives a positive reduced state of trace \(w_J\) in each sector \(J\). The retained form expectation is at least \(\sum_J w_J E_-(J)\) by the variational principle in these sectors.

The same retained expectation is \(h-T_i-V_i\), where \(h\) is the trial energy, \(T_i\) the kinetic expectation of proton \(i\), and \(V_i\) the expectation of all pair terms containing it. Thus \(\sum_J w_J G_J\le -(T_i+V_i)+(h-E_+(S))\). The same single-label argument applies when the deleted label is an electron. Since electron spin is unrestricted, tracing out one electron leaves an admissible state for the ion with the same proton spin \(S\), whose form expectation is at least \(E_{\rm ion}(S)\); hence each of the \(N\) electron inequalities contributes the gain \(I\). For any other species, the corresponding deletion gains are nonnegative by separation and may be discarded. Summing over all particles gives \(-T-2V\) on the right, since each kinetic term occurs once and each pair twice, plus one trial error per particle.

Spatial dilation preserves spin and exchange symmetry. Under dilation by an inverse length \(t>0\) the normalized trial energy is \(t^2T+tV\). For a negative-energy trial this is minimized at \(t=-V/(2T)>0\). Dilating each sufficiently late member of a minimizing sequence in this way preserves its minimizing property, because its energy can only decrease and remains above the bottom. For the dilated trials \(2T+V=0\), so \(-T-2V=3T=-3h\to 3|E_+(S)|\). The summed trial error tends to zero at each fixed composition. If the bottom is zero, the precursor bottoms are at most zero by full separation and at least zero by nonnegativity of the gains. This proves (2). \(\square\)

### 2.1 Interpretation by Young branching

For \(n\) spin-\(\tfrac12\) particles, Schur--Weyl duality identifies the spin-\(S\) subspace of the proton spin tensor product with \(V_S\otimes M_\lambda\), where \(V_S\) is the spin multiplet and \(M_\lambda\) is the symmetric-group representation of shape \(\lambda=(n/2+S,n/2-S)\) [5,6]. Tracing out everything except the proton spins leaves a density operator invariant under proton permutations: the sign acquired by the joint spatial-spin state cancels in its density operator. By Schur's lemma the spin density operator on \(V_S\otimes M_\lambda\) is therefore of the form \(\rho_S\otimes \mathbf 1_{M_\lambda}/f^\lambda\), with \(\operatorname{Tr}\rho_S=1\) and \(f^\lambda=\dim M_\lambda\).

Restricting \(M_\lambda\) to the permutations of the \(n-1\) retained labels gives one copy of each representation obtained by removing a corner box [6]. The shape \(\mu_J=((n-1)/2+J,(n-1)/2-J)\) corresponds to retained spin \(J\). Its probability is \(f^{\mu_J}/f^\lambda\), because the permutation factor is maximally mixed. For \(a=n/2+S\) and \(b=n/2-S\), the two-row hook-length formula gives \(f^{(a,b)}=n!(a-b+1)/[(a+1)!\,b!]\). The upper branch removes a box from the second row when \(b>0\); its dimension ratio is \(b(a-b+2)/[n(a-b+1)]\), exactly \(w_+\) in (1). The lower branch has the complementary weight. This identifies the weights as dimension fractions, not as an assumption about the spatial part of a minimizing state.

### 2.2 Joint nuclear and electronic spin budget

If the \(N\) electrons have prescribed total spin \(R\), write \(E_+(S,R)\) for the product bottom. In \(G_J\) keep \(R\) fixed. Let \(E_{\rm ion}(S,K)\) be the bottom with one electron removed, retained electron spin \(K\), and nuclear spin \(S\) unchanged; set \(I_K=E_{\rm ion}(S,K)-E_+(S,R)\). Then

$$
n\sum_J w_J G_J+N\sum_K v_K I_K\le 3|E_+(S,R)|,
\qquad v_+=\frac{(R+1)(1-2R/N)}{2R+1},\quad v_-=1-v_+,
$$

where \(v_\pm\) correspond to \(K=R\pm\tfrac12\). As in (2), omit the electronic term if \(N=0\), and omit nonexistent branches.

More generally, index by \(a\) the species with prescribed total spins, including electrons if desired. With \(n_a\) particles of species \(a\), the budget is

$$
\sum_a n_a\sum_J w_{a,J}G_{a,J}\le 3|E|.
$$

Here only the spin of the deleted species changes; \(E\) is the product bottom with all prescribed spins. These statements use sectors defined by total spin and joint exchange symmetry within each species. To prove them, repeat the projection and trace in (2) for each deleted label, using its own retained-spin projectors. They commute with the spin constraints on other species. Each nonempty compatible precursor embeds into the product by adding a distant particle and coupling its spin, then imposing the exchange character on the disjoint spatial assignments. Thus each branch gain is nonnegative. Terms for unselected species may be discarded by the same separation argument. One common virialized sequence suffices: for spin-\(\tfrac12\) the weights are state-independent by (1), and for other spins a common subsequence gives limiting weights in all finitely many branches. For spin-\(\tfrac12\) electrons, (1) with \(n,S\) replaced by \(N,R\) gives the displayed \(v_\pm\). The form estimate in Sec. 3 gives \(I_K\le3CL/(Nv_K)\) for \(v_K>0\); this argument gives a size-uniform bound whenever \(N/L\) and \(v_K\) are bounded below by positive constants. In a neutral product \(N=Q\ge L\), but at arbitrary net charge a lower bound on \(N/L\) is an additional condition for this inference.

In particular, under the charge bound of Sec. 3, \(N/L\ge f_e>0\) and \(v_K\ge v_0>0\) give \(I_K\le3C/(f_ev_0)\).

## 3. What the bound controls

**Electronic form bound (arbitrary net charge).** In atomic units let \(L\ge1\) nuclei have positive integer charges at most \(Z_{\max}\) and total charge \(Q\). With \(N\) antisymmetric spin-\(\tfrac12\) electrons, write \(T_e\) for electronic kinetic energy and \(V\) for the full Coulomb potential including nuclear repulsion. On normalized form-domain states,

$$
T_e+V\ge -b\,\min\{N,2Q+L\}^{1/3}L^{2/3},
$$

where \(b\) depends only on \(Z_{\max}\) and the electronic kinetic constant. The estimate from [2, Sec. 3.2] is proved here in the form needed below.

*Proof.* Fix a collision-free nuclear configuration and first consider \(M\ge1\) electrons, with density \(\rho\). Baxter's inequality [13] bounds the potential below by \(-(2Z_{\max}+1)\sum_e d(x_e)^{-1}\), where \(d\) is the distance to the nearest nucleus. For any \(a>0\), split the expectation at \(d=a\). The part with \(d\ge a\) is at most \(M/a\). On the other part, Hölder's inequality and \(\int_{d<a}d^{-5/2}\le8\pi L a^{1/2}\) give an upper bound \((8\pi L a^{1/2})^{2/5}\|\rho\|_{5/3}\). The integral estimate follows by partitioning into nearest-nucleus cells and integrating over each ball. The Lieb--Thirring kinetic inequality [3] gives \(\|\rho\|_{5/3}\le(T_e/K)^{3/5}\) for a universal \(K>0\). Optimizing \(T_e\) against this last term yields \(T_e+V\ge -(2Z_{\max}+1)M/a-b_0 L a^{1/2}\), with \(b_0\) depending only on \(Z_{\max},K\). Taking \(a=(M/L)^{2/3}\) proves the fixed-configuration bound \(-b M^{1/3}L^{2/3}\).

At the same nuclear configuration, let \(U_M\) denote this electronic spectral bottom, including the constant nuclear repulsion. When \(M>2Q+L\), the bound on negative ionization [14] excludes a bound state below the first breakup threshold. Since the fixed-nuclei HVZ threshold is \(U_{M-1}\) [15] and \(U_M\le U_{M-1}\) by separation, \(U_M=U_{M-1}\). Iterating gives \(U_N=U_{\min\{N,2Q+L\}}\). This argument uses unrestricted electronic spin and hence gives a valid lower bound on any restricted electronic spin sector. Applying that bound on each electronic slice and integrating over nuclear positions and summing over nuclear spin proves the mobile form estimate. For \(N=0\), the potential is nonnegative. \(\square\)

**Corollary (arbitrary net charge).** Put \(C=b(2Z_{\max}+1)^{1/3}\). If \(n/L\ge f>0\), then for every proton branch of positive weight,

$$
G_J\le \frac{3C L}{n w_J}\le \frac{3C}{f w_J}.
$$

In particular, \(G_-\le12C/f\) for \(S>0\), and \(G_+\le6C/(f\delta)\) when \(2S/n\le1-\delta\) for a fixed \(0<\delta\le1\). At either endpoint \(S=0\) or \(S=n/2\), the unique compatible precursor has gain at most \(3C/f\); for \(S=0\) it has \(J=\tfrac12\).

*Proof.* Since \(Q\le Z_{\max}L\) and nuclear kinetic energy is nonnegative, the form bound gives \(E_+(S)\ge-CL\). Apply (2) and drop the other nonnegative terms. By (1), \(w_-\ge S/(2S+1)\ge1/4\) for \(S>0\) (the smallest positive spin is \(\tfrac12\)), and \(w_+\ge(1-2S/n)/2\). At the endpoints the surviving weight is one. \(\square\)

For neutral products one can alternatively use \(|E_+(S)|\le BN\) from stability of matter [3], giving the same branch estimates with \(B\) in place of \(C\) if \(n/N\ge f\). The arbitrary-charge argument needs no comparison of coordinates or masses between different nuclear species.

No estimate follows here for a parent spin incompatible with addition of one proton, or for a regime in which the inserted isotope is a vanishing fraction of nuclei. In particular all charge-one isotopes cannot be counted together in (2), and the labeled-nucleus exchange argument of [1] is not asserted in these sectors.

| \(n\) | \(S\) | \(w_-\) | \(w_+\) |
| ---: | ---: | ---: | ---: |
| 4 | 0 | 0 | 1 |
| 5 | \(1/2\) | \(2/5\) | \(3/5\) |
| 8 | 3 | \(6/7\) | \(1/7\) |
| 20 | 9 | \(18/19\) | \(1/19\) |
| 20 | 10 | 1 | 0 |

Write \(r=n/2-S\). Equation (1) gives \(nw_+=r(n-2r+2)/(n-2r+1)\). At fixed \(r>0\) this tends to \(r\) as \(n\) grows. Thus the extensive bound \(3CL\), with \(n/L\ge f\), yields only an \(O(n/r)\) bound on \(G_+\) in this regime. For \(r=1\) and \(n\ge3\), the upper precursor is fully polarized and its coefficient in (2) is \(n/(n-1)\), of order one rather than order \(n\). The lower coefficient remains of order \(n\); at \(r=0\) the upper branch is absent.

### 3.1 Minimizing over the spin sectors

Let \(E_+^{\rm all}=\min_S E_+(S)\), \(E_-^{\rm all}=\min_J E_-(J)\), and \(E_{\rm ion}^{\rm all}=\min_S E_{\rm ion}(S)\), where \(E_{\rm ion}(S)\) is the product bottom with one electron deleted and the proton spin held at \(S\). These equalities follow from the finite direct sums of the spin-invariant forms. Choose \(S_*\) minimizing \(E_+\). Each parent energy in (2) is at least \(E_-^{\rm all}\), and \(E_{\rm ion}(S_*)\ge E_{\rm ion}^{\rm all}\). Since the weights sum to one, (2) implies

$$
n(E_-^{\rm all}-E_+^{\rm all})
+N(E_{\rm ion}^{\rm all}-E_+^{\rm all})\le3|E_+^{\rm all}|.
$$

When \(N=0\), the electronic term is omitted and the ion bottom is not defined. This recovers the same-species budget of [2, Appendix A.1] without a total-spin restriction; the fermionic exchange restriction is still imposed. An unrestricted parent minimizer need not be compatible with \(S_*\); the argument uses a lower bound, not an identification of the minimizing sectors.

### 3.2 The spectral comparison needed near maximal polarization

For \(n\ge3\), the products of spin \(n/2-1\) and \(n/2\) share the same fully polarized precursor, of spin \((n-1)/2\). Let \(G_{\rm pol}=E_-((n-1)/2)-E_+(n/2)\) denote the insertion gain into the fully polarized product. Then the upper-branch gain into the nearly polarized product is exactly

$$
G_+=G_{\rm pol}+\big[E_+(n/2)-E_+(n/2-1)\big].
$$

At fixed positive proton fraction and bounded nuclear charges, \(0\le G_{\rm pol}\le3C/f\). A size-uniform upper bound on \(G_+\) is therefore equivalent to a size-uniform upper bound on the signed difference of these two product bottoms at the same composition. Equation (2) alone does not give this: with \(H=3|E_+(n/2-1)|-NI\), it permits \(G_-=0\) and \(G_+=(n-1)H/n\), which may grow linearly with size. This is an algebraic limitation, not an example of growth in a Coulomb system.

## 4. What extends to higher spins

For \(s>\tfrac12\), parentage coefficients and permutation-adapted spin weights are established tools. Jahn developed fractional-parentage methods based on Young operators [7]; Katriel studied total-spin weights in permutation-adapted spin-one systems [8]. These are algebraic antecedents, distinct from the Coulomb spectral estimate below. The proposition transfers the weighted budget to admissible sectors; it does not compute all their weights or give a uniform bound for every branch.

**Proposition (conditional on sector admissibility).** For a species of single-particle spin \(s\), fix a nonempty product sector of total spin \(S\) with the required joint spatial-spin exchange symmetry. The weighted deletion budget (2) extends provided every retained-spin component with positive weight belongs to a nonempty precursor variational sector satisfying the required joint exchange symmetry and any retained constraints, and the other deletions discarded in (2) still have nonnegative gains. A nonnegative branch gain \(G_J\) additionally uses the remote-particle embedding of the precursor trials into the prescribed product sector (Section 1). The angular-momentum condition \(|J-s|\le S\le J+s\) is necessary, not an admissibility test: the retained spin representation must pair with a compatible spatial permutation representation. One cannot substitute a narrower precursor sector without proving compatibility with the deletion.

The probabilities of the actual retained components obey

$$
\sum_J w_J=1,\qquad
\sum_J w_J J(J+1)=S(S+1)+s(s+1)-2S(S+1)/n.
$$

These identities follow from the permutation-invariant expectations of the one-label Casimir and require no exchange of distinct species. The weighted virial estimate holds with any subsequential limit of the actual reduced-state weights along a virialized minimizing sequence: there are finitely many allowed \(J\) at fixed composition and the probability simplex is compact. A single Casimir moment does not by itself determine three or more weights: for four spin-one particles at total spin one, the retained spins \(0,1,2\) have Casimir values \(0,2,6\) and the mean is 3; both \((1/2,0,1/2)\) and \((0,3/4,1/4)\) satisfy the two moment equations. This is a statement about the insufficiency of those equations, not a claim that both distributions are realizable in a given permutation sector. Additional representation data or bounds on the weights are needed to turn that moment argument into branch-specific estimates.

There is nonetheless a branch estimate when the Casimir mean forces positive weight on an extreme. Write the Casimir values of the admissible retained sectors as \(c_1<\cdots<c_r\), \(r\ge2\), with mean \(u\). Then \(u\le c_{r-1}(1-w_r)+c_rw_r\) and \(u\ge c_1w_1+c_2(1-w_1)\), so
\[
w_r\ge\max\{0,(u-c_{r-1})/(c_r-c_{r-1})\},\qquad
w_1\ge\max\{0,(c_2-u)/(c_2-c_1)\}.
\]
When all other gains are nonnegative, dividing the virial budget by a positive lower bound controls that branch without identifying the reduced-state distribution.

### 4.1 Exact weights for four spin-one nuclei

At \(n=4\), the spin-one multiplicity space for total spin \(S=1\) is \(M_{(3,1)}\oplus M_{(2,1,1)}\), each copy occurring once. One way to see this is to subtract the permutation character on magnetic weight \(2\) from that on weight \(1\): each spin multiplet of spin at least two contributes equally to both. For cycle type \(\nu\), the trace at magnetic weight \(m\) is the coefficient of \(x^m\) in \(\prod_{\ell\in\nu}(x^{-\ell}+1+x^\ell)\), since fixed spin configurations are constant on each cycle. The difference has character \((6,0,-2,0,0)\) on cycle types \((1^4,2\,1^2,2^2,3\,1,4)\), the sum of the characters of the two stated representations [6].

The three-spin singlet is one-dimensional and totally antisymmetric: the weight-zero trace minus the weight-one trace is the sign character by the same calculation. Branching from four labels to three contains that sign representation only for \(\lambda=(2,1,1)\), and its probability there is \(1/3\) by the dimension ratio, as in Sec. 2.1. With \(2w_1+6w_2=3\) and normalization, this gives:

| Spin permutation shape \(\lambda\) | \(w_0\) | \(w_1\) | \(w_2\) |
| ---: | ---: | ---: | ---: |
| \((3,1)\) | \(0\) | \(3/4\) | \(1/4\) |
| \((2,1,1)\) | \(1/3\) | \(1/4\) | \(5/12\) |

Both shapes can be realized in either joint exchange symmetry: a spatial trial supported on disjoint label boxes has a permutation orbit carrying the regular representation, and hence contains the spatial shape needed to pair with each spin shape. For bosons the shapes are the same; for fermions they are conjugate. Without fixing \(\lambda\), the permutation-invariant spin density gives a convex mixture of the two rows. Thus \((1/2,0,1/2)\) is not realizable, and \(w_2\ge1/4\) is sharp at this composition. This sharpness concerns the weight, not the insertion energy.

### 4.2 Branch bounds for a spin-one species

Consider \(n\) identical nuclei of common charge and mass and individual spin one, with joint position-spin exchange symmetry within this species. The physical spin-one nuclear case is bosonic; the fermionic case is an extension of the mathematical model. Let \(E_+(S)\) be the product spectral bottom at total spin \(S\) of this species, and \(E_-(J)\) the precursor bottom after deleting one of its nuclei at fixed electron number, with retained spin \(J\) and the same exchange character on the retained labels. Set \(G_J=E_-(J)-E_+(S)\). These bottoms minimize over all compatible spatial sectors, without a fixed spin permutation shape.

For any nonempty spin-compatible precursor sector, the remote-particle construction in Sec. 1 gives \(G_J\ge0\): couple the precursor multiplet to the added spin-one particle in a distant packet, then symmetrize or antisymmetrize the spatial assignments. Assignments of the distant packet to different labels have disjoint supports and equal form values, so this produces a nonzero admissible trial with the same limiting energy. The discarded deletion gains are nonnegative by the same separation argument without changing the selected total spin. Thus the admissibility conditions for (2) hold without a separate constraint on the spin permutation shape.

For \(S\ge1\), all retained spins except \(J=S+1\) have Casimir at most \(S(S+1)\). The Casimir mean therefore forces

$$
w_{S+1}\ge
\max\left\{0,\frac{1-S(S+1)/n}{S+1}\right\}.
$$

In particular, \(S=1\) gives \(w_2\ge \tfrac12-\tfrac1n\ge\tfrac14\) for \(n\ge4\). If the nuclear charges are bounded and \(n/L\ge f>0\), the electronic form estimate in Sec. 3 applies without change, and (2) yields \(G_{J=2}\le12C/f\) for arbitrary net charge. More generally \(G_{J=S+1}\le6C(S+1)/f\) when \(S\ge1\) and \(n\ge2S(S+1)\). This gives uniform bounds at fixed \(S\), not for all spins growing with \(n\). We do not determine all higher-spin weights or give general positive lower bounds in prescribed spin permutation or multiplicity sectors.

Conversely, for \(S\ge1\) all branches except \(S-1\) have Casimir at least \(S(S+1)\), so \(u\ge S(S+1)-2S w_{S-1}\). Hence

$$
w_{S-1}\ge \max\left\{0,\frac{S(S+1)-n}{nS}\right\}.
$$

For \(S(S+1)>n\), this gives \(G_{J=S-1}\le (3C/f)nS/[S(S+1)-n]\). In particular \(S=n-1\), \(n\ge3\), gives weight at least \((n-2)/(n-1)\) and \(G_{J=S-1}\le6C/f\). For \(S=n\) the sole branch has weight one. At \(n=S(S+1)\) the two moment bounds give no positive lower bound on either extreme; this does not assert that either actual weight vanishes.

### 4.3 Lowest precursor spin near maximal polarization

For a species of fixed spin \(s>0\), take \(S\ge s\) and write \(r=ns-S\). The smallest compatible spin is \(J_0=S-s\); any other compatible spin has Casimir at least \(J_0(J_0+1)+2(J_0+1)\). The excess of the known mean over \(J_0(J_0+1)\) is \(2(S+1)(s-S/n)\). Therefore

$$
w_{J_0}\ge \max\left\{0,1-\frac{(S+1)r}{n(S-s+1)}\right\}.
$$

At fixed \(r\), this gives \(1-w_{J_0}=O(n^{-1})\). For a nuclear species occupying a fraction at least \(f>0\), with the spin-only sectors and separation argument of Sec. 4.2, the insertion gain on this branch is bounded by \(3C/f\) divided by the displayed lower bound whenever it is positive. In particular the bound is uniform for sufficiently large \(n\) at fixed \(r\). This says nothing about insertion from the branches whose weights go to zero, including the upper proton branch of Sec. 3.2.

For the opposite extreme \(J_{\max}=S+s\), the other Casimirs are at most \((S+s-1)(S+s)\). Comparing this value to the mean and dividing by the top gap \(2(S+s)\) gives
$$
w_{J_{\max}}\ge\max\left\{0,1-\frac{S}{S+s}\left(s+\frac{S+1}{n}\right)\right\}.
$$
Both extreme-spin inequalities also apply if the indicated branch is absent: in that case the corresponding right-hand side is zero.

### 4.4 Parentage operators in a fixed permutation shape

Multiplicity counts do not in general determine the weight of a retained spin. Fix the product spin \(S\) and spin permutation shape \(\lambda\). Compress the retained-spin projector to this spin subspace and average its conjugates over all permutations of the product labels. The resulting positive contraction has the same expectation as the original projector in the permutation-invariant spin density. It commutes with global spin rotations and permutations, hence acts as the identity on the spin and permutation representation factors and as an operator \(W_J\) on the remaining multiplicity factor. The branch probability is \(\operatorname{Tr}(\rho W_J)\), where \(\rho\) is the reduced density on that factor. Its minimum over all multiplicity densities is \(\lambda_{\min}(W_J)\). When positive, this eigenvalue can replace \(w_J\) in the corresponding bound of Sec. 3, provided the chosen precursor sectors satisfy the admissibility and nonnegativity conditions above. This is a criterion for using parentage coefficients [7,8], not a general evaluation of their spectra.

### 4.5 A finite hierarchy of parental moments

Let \(\mathbf T=\sum_i\mathbf s_i\) be the total spin operator of the selected species and \(X_i=\mathbf T\cdot\mathbf s_i\). On the total-spin-\(S\) subspace, the retained Casimir is \(S(S+1)+s(s+1)-2X_i\). For each angular-momentum-compatible \(J\), put \(x_J=[S(S+1)+s(s+1)-J(J+1)]/2\). The retained-spin projector \(P_J^{(i)}\) is the Lagrange polynomial \(\prod_{K\ne J}(X_i-x_K)/(x_J-x_K)\), with \(K\) ranging over the compatible values (including absent branches is harmless). Write \(\overline P_J=n^{-1}\sum_i P_J^{(i)}\); its expectation in the spin density is \(w_J\). This averaged operator is a linear combination of \(\mathcal M_k=n^{-1}\sum_i X_i^k\) up to degree one less than the number of branches. Since \(\mathcal M_0=\mathbf 1\) and \(\mathcal M_1=S(S+1)\mathbf 1/n\), at most \(2s-1\) further moments suffice for \(s\ge\tfrac12\). A bound on \(w_J\) for all states of a chosen sector follows from the operator inequality \(\overline P_J\ge\varepsilon_J\mathbf 1\) there. With several nontrivial moments the inequality concerns their combined operator, not their separate spectra.

For \(s=1\) and \(S\ge1\), write \(A=\mathcal M_2\), \(a_2=\langle A\rangle\) and \(m=S(S+1)/n\). The nodes for \(J=S-1,S,S+1\) are \(S+1,1,-S\), respectively. Interpolation gives

$$
\begin{aligned}
w_{S-1}&=\frac{a_2+(S-1)m-S}{S(2S+1)},\\
w_S&=1+\frac1n-\frac{a_2}{S(S+1)},\\
w_{S+1}&=\frac{a_2-(S+2)m+S+1}{(S+1)(2S+1)}.
\end{aligned}
$$

The same identities hold for the averaged projectors after replacing \(a_2\) by \(A\) and constants by multiples of the identity. The three averaged operators therefore commute; this does not assert commutation for individual label projectors. The smallest eigenvalue of \(A\) controls the two extreme weights while its largest controls the middle weight. The two rows of Sec. 4.1 have \(a_2=1\) and \(a_2=2\), respectively.

The moment can also be built from permutations and contractions. On two spin-one sites, the operator \(\mathbf s_i\cdot\mathbf s_j\) has eigenvalues \(-2,-1,1\) at pair spin \(0,1,2\). The spin swap \(P_{ij}\) has eigenvalues \(1,-1,1\) there, so \(X_i=2\mathbf 1+\sum_{j\ne i}(P_{ij}-3P_{ij}^{(0)})\), where \(P_{ij}^{(0)}\) projects onto the pair singlet. The term \(3P_{ij}^{(0)}\) is the contraction followed by insertion of the invariant tensor in the vector representation. This expresses \(A\) in the usual permutation and contraction generators without assuming a formula for its general spectrum.

This moment has a quadrupolar contribution. Write \(q_i^{ab}=\{s_i^a,s_i^b\}/2-(2/3)\delta_{ab}\) and \(Q^{ab}=\{T^a,T^b\}/2-(\mathbf T^2/3)\delta_{ab}\), where braces denote the anticommutator. Then
$$
A=\left(\frac23+\frac1{2n}\right)\mathbf T^2
 +\frac1n\sum_{a,b}Q^{ab}\sum_i q_i^{ab}.
$$
Indeed, commuting \(s_i^a\) past \(T^b\) in \(X_i^2\) contributes \(X_i\); the antisymmetric parts of \(T^aT^b\) and \(s_i^as_i^b\) then contract to \(-X_i/2\). The trace and symmetric traceless parts give \((2/3)\mathbf T^2\) and the displayed tensor contraction. This identity concerns parental probabilities and makes no claim about quadrupolar order in the Coulomb ground state.

Write \(\mathcal Q^{ab}=\sum_i q_i^{ab}\). Its tensor trace and rotational divergence \(\sum_a[T^a,\mathcal Q^{ab}]\) vanish. Thus, with \(D=\mathbf T^2\) and \(\bar x_{\rm VG}=\sum_{a,b}T^a\mathcal Q^{ab}T^b\), the preceding identity gives
$$
B=nA=\left(\frac{2n}{3}+\frac12\right)D+\bar x_{\rm VG}.
\tag{4}
$$
Our one-site convention in Cartesian coordinates is \((s^a)_{bc}=-i\epsilon_{abc}\), hence \(q^{ab}=\delta_{ab}\mathbf 1/3-(E_{ab}+E_{ba})/2\), with \(E_{ab}\) the elementary matrix. These three spin and five quadrupole generators span the traceless generators. The contraction is the cubic \(SO(3)\)-scalar missing-label operator of \(SU(3)\) in this convention, corresponding to the cubic \(x\), not the quartic \(y\) [9,11,12]. The shifted and rescaled operator called \(x\) in [9] is not numerically identified with \(\bar x_{\rm VG}\). Reference [10] concerns the related quartic and Bethe-algebra construction. Here \(SU(3)\) is auxiliary to the spin algebra, not a physical symmetry imposed on the Coulomb Hamiltonian. Schur--Weyl duality [5] reduces the calculation to the \(SU(3)\) factor of each permutation shape \(\lambda\), of highest weight \((\lambda_1-\lambda_2,\lambda_2-\lambda_3)\). We use the spectrum of this known operator to bound parental probabilities and hence Coulomb insertion gains.

### 4.6 The exceptional curve beyond the first moment

On \(n=S(S+1)\), \(m=1\), so the two extreme weights are proportional to \(a_2-1\) and obey \(S w_{S-1}=(S+1)w_{S+1}\). At \(n=2,S=1\) both extreme branches are absent, and \(A=\mathbf 1\). A size-uniform estimate obtained by this method over the whole curve would require a uniform positive lower bound on \((\lambda_{\min}(A)-1)/[S(S+1)]\) beyond this endpoint. For a completely symmetric spin factor and even \(S\ge2\) on the curve, \(n\) is even and the retained symmetric spin tensor has odd degree. The symmetric degree-\(d\) tensor of the spin-one vector representation decomposes into spins \(d,d-2,\ldots\) by removing tensor traces. Thus \(w_S=0\), and the first moment fixes \(w_{S-1}=(S+1)/(2S+1)\), \(w_{S+1}=S/(2S+1)\). This is a statement about the symmetric spin factor, not a bound for all permutation shapes.

At \(n=6,S=2\), one can bound both weights without fixing a permutation shape. The following finite calculation is reproduced with integer matrices in the accompanying script. Use magnetic weight \(2\), in the tensor basis with one-particle weights \(-1,0,1\). The diagonal of \(X_i\) is \(2+m_i\sum_{j\ne i}m_j\); off the diagonal it has entry one for an allowed transfer of one magnetic unit between \(i\) and another site, and zero otherwise. Set \(D=\sum_i X_i\), \(B=\sum_i X_i^2\), and \(F=(D-12)(D-20)(D-30)(D-42)\). In magnetic weight two the possible total spins are \(2,\ldots,6\); the range of \(F\) is precisely the spin-two part. Direct integer multiplication gives
$$
(B-27)(B-36)(B-42)(B^2-54B+624)F=0.
$$
Here scalar shifts denote multiples of the identity. Since \(B\) commutes with \(D=\mathbf T^2\), the restriction to \(\operatorname{Ran} F\) is well defined. The projector is \(\Pi=F/72576\), since \(D=6\) on its range. For \(k=0,1,2,3,4\) the exact traces \(\operatorname{tr}(\Pi B^k)\) are \(40,1140,34920,1129680,38044080\), respectively. These determine multiplicities at the five distinct candidate roots by Vandermonde inversion. The resulting characteristic polynomial is
$$
(t-42)(t-36)^5(t-27)^{16}(t^2-54t+624)^9.
$$
The smallest eigenvalue of \(B\) is \(27-\sqrt{105}\); the scalar term of (4) is \(27\), so \(\min\bar x_{\rm VG}=-\sqrt{105}\). As a cross-check, the cubic \(x\) matrix in the Bargmann--Moshinsky basis of [9,12] at highest weight \((2,2)\) and spin two has diagonal \((-11/8,11/8)\) and off-diagonal product \(-1/4\). Its two eigenvalues are \(\pm\sqrt{105}/8\), consistent with the centered quadratic factor above after accounting for the normalization. The weight bounds are \(w_1\ge(21-\sqrt{105})/60\) and \(w_3\ge(21-\sqrt{105})/90\). They are sharp on the spin space, not necessarily for Coulomb minimizers.

### 4.7 The next point: twelve spin-one particles at total spin three

The cubic representation avoids constructing the twelve-particle tensor matrix. Put \(V=\mathbb C^3\). For \(p+2q=12\), use \(\operatorname{Sym}^p V\otimes\operatorname{Sym}^q V^*\) as a computational module. Its highest-weight factors are \((p-j,q-j)\), for \(0\le j\le\min(p,q)\): iterating contraction between a vector and a covector splits off the lower pairs, with the traceless component giving the highest weight \((p,q)\) [5]. The bijection with Young shapes is \(\lambda=(p+q-j,q,j)\), with inverse \(p=\lambda_1-\lambda_2+\lambda_3,\ q=\lambda_2,\ j=\lambda_3\). Thus each shape of twelve boxes and at most three rows occurs once in this collection of modules, before including its permutation multiplicity.

Use symmetrized occupation monomials in the modes \(m=-1,0,1\) for both factors. In a rescaled basis \(s_z|m\rangle=m|m\rangle\), \(s_\pm|m\rangle=(1\mp m)|m\pm1\rangle\), with squared norms \(g_{-1}=g_1=1,\ g_0=1/2\). Identify \(V^*\) with \(V\) via the invariant bilinear matrix \(K_{m,m'}=(-1)^{1-m}g_m\delta_{m',-m}\). For a traceless fundamental generator \(O\), the dual matrix in that basis is \(-K^{-1}O^{\mathsf T}K\); it is \(O\) for spin generators and \(-O\) for quadrupole generators. The collective action is \(d\Gamma_p(O)\otimes\mathbf 1+\mathbf 1\otimes d\Gamma_q(-K^{-1}O^{\mathsf T}K)\). Here \(d\Gamma_d\) replaces one occupied mode by the matrix output, weighted by its occupation. The induced inner product is diagonal on occupation triples \((k_{-1},k_0,k_1)\) of degree \(d\), with squared norms \(\prod_m(k_m!g_m^{k_m})/d!\), and the tensor-product norms multiply. Thus passing to an orthonormal basis is a diagonal similarity; the rotational scalar \(B\) is self-adjoint in the induced inner product and its eigenvalues are real.

Use the unnormalized ladder components \(s_0=s_z\), \(s_{+1}=s_+\), and \(s_{-1}=s_-\), with collective counterparts \(T_0=T_z\), \(T_{+1}=T_+\), and \(T_{-1}=T_-\). Set \(c_0=1\) and \(c_{+1}=c_{-1}=1/2\), and write \(\{A,B\}=AB+BA\). For a computational module \(\operatorname{Sym}^p V\otimes\operatorname{Sym}^q V^*\), define the operator at the fixed physical particle number \(n=12\) by
$$
8B=\left(\frac{16}{3}(n-p+q)+4\right)D+4\sum_{a,b=0,\pm1}
c_a c_b T_aT_b\,\Sigma(\{s_{-a},s_{-b}\}).
$$
Here \(\Sigma(O)=d\Gamma_p(O)\otimes\mathbf 1-\mathbf 1\otimes d\Gamma_q(O)\) is the signed action of the symmetric one-site products before trace subtraction. On the physical modules, \(p+2q=n=12\), so the coefficient of \(D\) reduces to \(16q+4\), as in (4). On a contracted module \((p-1,q-1)\), keep \(n=12\) in this expression; \(n-(p-1)+(q-1)=n-p+q\), so the same operator is used on the contraction target rather than an operator for a nine-particle system.

For each power of \(B\), subtracting the trace at magnetic weight \(4\) from that at weight \(3\) leaves exactly the trace over spin-three multiplicities. Newton's identities give the characteristic polynomials. For \(p,q\ge1\), the contraction \(\operatorname{Sym}^p V\otimes\operatorname{Sym}^q V^*\to\operatorname{Sym}^{p-1}V\otimes\operatorname{Sym}^{q-1}V^*\) is \(SU(3)\)-equivariant, and its kernel is the irreducible highest-weight factor \((p,q)\). Since \(B\) is built from the collective \(SU(3)\) generators, this contraction intertwines the same \(B\) at fixed \(n=12\). Thus the characteristic polynomial on the source is the product of the polynomial on the kernel and that on the target; dividing by the target polynomial isolates the \((p,q)\) factor. If \(\min(p,q)=0\), the module is already irreducible and no quotient is needed. Repeating the quotient isolates the factor for each Young shape. The script verifies the factors in integer arithmetic.

| \((p,q)\) | Nonconstant factors in increasing order of \(\lambda_3\) | Weighted multiplicity |
| ---: | :--- | ---: |
| \((12,0),(0,6)\) | none | \(0\) |
| \((10,1)\) | \(t-132,\ t-144\) | \(66\) |
| \((8,2)\) | \(t-102,\ t-135\) | \(374\) |
| \((6,3)\) | \(t^2-174t+6624,\ t^2-234t+13344,\ t-114,\ t-120\) | \(5665\) |
| \((4,4)\) | \(t-102,\ t^2-204t+9459,\ t-102\) | \(5764\) |
| \((2,5)\) | \(t^2-174t+7224,\ t-90,\ t-84\) | \(3069\) |

In each nonempty row, the factors start at \(\lambda_3=0\) and are consecutive; remaining shapes in the row contain no spin three. Weighting each factor's degree by the hook-length dimension \(f^\lambda\) gives the last column. As an independent completeness check, the sum \(14938\) equals the difference of the coefficients of \(x^3\) and \(x^4\) in \((x^{-1}+1+x)^{12}\), namely \(43252-28314\).

The smallest root among these factors is \(87-3\sqrt{105}\), from shape \((9,3,0)\). The scalar term in (4) is \(102\), giving \(\min\bar x_{\rm VG}=-15-3\sqrt{105}\). Since \(B=12A\), the sharp algebraic weight bounds, without a restriction on permutation shape, are
$$
w_2\ge\frac{25-\sqrt{105}}{84},
\qquad
w_4\ge\frac{25-\sqrt{105}}{112}.
$$
In both finite examples the corresponding insertion bounds are \(G_J\le 3C/(f\,\underline w_J)\) under the spin-only assumptions of Sec. 4.2, using the indicated lower weight \(\underline w_J\). These examples do not establish a uniform bound over the rest of the exceptional curve.

## 5. Removing several protons at fixed electron number

Return to the spin-\(\tfrac12\) species. For \(1\le k<n\), let \(E_k(J)\) be the bottom after deleting \(k\) protons of that species at fixed electron number, with spin \(J\) on the \(n-k\) remaining protons; thus \(E_0(S)=E_+(S)\). The endpoint spin probabilities are dimension fractions for restricting the spin permutation representation:

$$
p_k(J)=\frac{f^{\mu_J} f^{\lambda/\mu_J}}{f^\lambda},
\qquad
\mu_J=((n-k)/2+J,(n-k)/2-J),
$$

where \(\lambda=(n/2+S,n/2-S)\) and \(f^{\lambda/\mu_J}\) is the number of successive corner removals from \(\lambda\) to \(\mu_J\) (zero if no such path exists) [6]. Indeed, each allowed one-step transition has probability equal to the ratio of the two dimensions by Sec. 2.1. Along a path the ratios telescope, and summing over paths gives \(p_k(J)\). Equivalently, this is the probability of the final spin in the restriction to the retained labels, since each path contributes one copy of \(M_{\mu_J}\).

For two-row shapes \(\lambda=(a,b)\), \(\mu_J=(c,d)\) with \(\mu_J\subseteq\lambda\), one can evaluate the path count explicitly:

$$
f^{\lambda/\mu_J}=\binom{k}{b-d}-\binom{k}{b-c-1}.
$$

Read the paths in reverse, adding boxes from \((c,d)\) to \((a,b)\). The first binomial counts all orders. For paths crossing below row difference zero, swapping the two kinds of step up to the first crossing reflects the initial difference \(c-d\) to \(-c+d-2\). The reflected starting point is \((d-1,c+1)\), giving the second binomial. Binomial coefficients with lower index outside \([0,k]\) are zero.

**Proposition.** For the compositions of Sec. 3 with bounded nuclear charges,

$$
\sum_{J:\,p_k(J)>0} p_k(J)\big[E_k(J)-E_0(S)\big]
\le 3C\sum_{j=0}^{k-1}\frac{L-j}{n-j}.
\tag{3}
$$

*Proof.* Start a spin path at \(S\) and use the one-step probabilities above. At step \(j\), conditional on the current spin, (2) bounds the mean next-step gain by \(3C(L-j)/(n-j)\): discard the nonnegative ionization term and use the form bound on the current bottom. The charge bound and electron number are unchanged, so the same \(C\) works at every step, irrespective of net charge. The sum of energy differences along the path is \(E_k(J)-E_0(S)\). Every step is nonnegative by separation, hence so is each endpoint gain on a path of positive probability. Taking expectations and summing the one-step estimates gives (3). The proof uses sector bottoms at successive compositions, not a simultaneous deletion estimate on a single trial state. \(\square\)

For example, if \(n/L\ge f\) and \(k\le\theta n\) with \(0<\theta<1\), the right-hand side is at most \(3Ck/[f(1-\theta)]\). A branch with \(p_k(J)>0\) can be bounded by dividing by its probability. Different \(k\) give different precursor compositions, so these bounds need not be estimates of the same energy difference.

For \(S=n/2-1\), the fully polarized endpoint has shape \((n-k)\) and \(p_k=k/(n-1)\). The resulting numerical bound from (3) is \(3C(n-1)\) times the average of \((L-j)/(n-j)\) over \(0\le j<k\). Since

$$
\frac{L-j}{n-j}=1+\frac{L-n}{n-j},
$$

this average is nondecreasing in \(k\), and strictly increasing if \(L>n\). Thus the one-step estimate already gives the smallest numerical bound in this family for fully polarized endpoints; for \(L=n\) all block sizes tie. This limitation concerns (3), not the actual gains or a different variational method.

## Data and code availability

The Supplementary Material contains the complete Python script, reproduction instructions, and reference output for the branch weights, characteristic polynomials, trace, and multiplicity checks. The script uses exact arithmetic and only the Python standard library; it requires no external data, packages, or network access. Save the code listing as `reproduce.py` and run:

```text
python reproduce.py
```

Use Python 3.8 or later and do not pass `-O`, which disables the verification assertions.

## Conflict of interest

The author declares no conflict of interest.

## References

1. A. Villar García, “A Uniform Bound on Proton Insertion in Finite Coulomb Systems with Mobile, Labeled Nuclei,” *Journal of Mathematical Physics*, manuscript no. JMP26-AR-03716 (under review).
2. A. Villar García, “Nuclear insertion in mobile Coulomb systems: Ionization budgets and higher-charge bounds,” *Journal of Mathematical Physics*, manuscript no. JMP26-AR-03728 (under review).
3. E. H. Lieb and R. Seiringer, *The Stability of Matter in Quantum Mechanics* (Cambridge University Press, Cambridge, 2009).
4. A. R. Edmonds, *Angular Momentum in Quantum Mechanics*, 2nd ed. (Princeton University Press, Princeton, 1960).
5. W. Fulton and J. Harris, *Representation Theory: A First Course* (Springer, New York, 1991).
6. B. E. Sagan, *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*, 2nd ed. (Springer, New York, 2001).
7. H. A. Jahn, “Direct Evaluation of Fractional Parentage Coefficients Using Young Operators. General Theory and \(\langle4|2,2\rangle\) Coefficients,” *Phys. Rev.* **96**, 989–995 (1954). [doi:10.1103/PhysRev.96.989](https://doi.org/10.1103/PhysRev.96.989).
8. J. Katriel, “Weights of the total spins for systems of permutational symmetry adapted spin-1 particles,” *J. Mol. Struct. THEOCHEM* **547**, 1–11 (2001). [doi:10.1016/S0166-1280(01)00454-7](https://doi.org/10.1016/S0166-1280(01)00454-7).
9. N. Crampé, D. Shaaban Kabakibo, and L. Vinet, “The \(SU(3)\supset SO(3)\) missing label problem and the analytical Bethe ansatz,” *Int. J. Mod. Phys. A* **37**, 2250038 (2022). [doi:10.1142/S0217751X22500385](https://doi.org/10.1142/S0217751X22500385).
10. P. D. Jarvis and R. B. Zhang, “Resolution of the \(GL(3)\supset O(3)\) state labelling problem via the \(O(3)\)-invariant Bethe subalgebra of the twisted Yangian,” *J. Phys. A* **38**, L219–L226 (2005). [doi:10.1088/0305-4470/38/14/L03](https://doi.org/10.1088/0305-4470/38/14/L03).
11. B. R. Judd, W. Miller, J. Patera, and P. Winternitz, “Complete sets of commuting operators and \(O(3)\) scalars in the enveloping algebra of \(SU(3)\),” *J. Math. Phys.* **15**, 1787–1799 (1974). [doi:10.1063/1.1666542](https://doi.org/10.1063/1.1666542).
12. V. Bargmann and M. Moshinsky, “Group theory of harmonic oscillators (II). The integrals of motion for the quadrupole-quadrupole interaction,” *Nucl. Phys.* **23**, 177–199 (1961). [doi:10.1016/0029-5582(61)90253-X](https://doi.org/10.1016/0029-5582(61)90253-X).
13. J. R. Baxter, “Inequalities for Potentials of Particle Systems,” *Illinois J. Math.* **24**, 645–652 (1980). [doi:10.1215/ijm/1256047480](https://doi.org/10.1215/ijm/1256047480).
14. E. H. Lieb, “Bound on the Maximum Negative Ionization of Atoms and Molecules,” *Phys. Rev. A* **29**, 3018–3028 (1984). [doi:10.1103/PhysRevA.29.3018](https://doi.org/10.1103/PhysRevA.29.3018).
15. B. Simon, “Geometric Methods in Multiparticle Quantum Systems,” *Commun. Math. Phys.* **55**, 259–274 (1977). [doi:10.1007/BF01614550](https://doi.org/10.1007/BF01614550).
