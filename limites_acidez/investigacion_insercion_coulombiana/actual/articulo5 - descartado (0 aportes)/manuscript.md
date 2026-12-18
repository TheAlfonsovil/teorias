# Nonadditive defect energies in rigid Coulomb and lattice response models

**Alfonso Villar García**  
Independent Researcher, Santiago de Compostela, A Coruña, Spain

## Abstract

We use mixed energy differences to separate rigid electrostatic interactions from relaxation-mediated interactions and to test when a pair description breaks down. Neutral localized Coulomb increments interact at most as \(R^{-3}\), improving to \(R^{-4}\) or \(R^{-5}\) if one or both have zero dipole. Finite-range harmonic response is exponentially local under a uniform gap. For the gapless scalar lattice Laplacian, the interaction is \(O(R^{-(d-2+m_1+m_2)})\) when the forces have vanishing moments below orders \(m_1\) and \(m_2\). The resulting absolute-summability condition \(m_1+m_2>2\) cannot in general be weakened to include all balanced force pairs: in dimension \(d\ge2\), two identical nearest-neighbor force differences give a nonsummable example. The irreducible three-defect term vanishes for the quadratic models but need not vanish under nonlinear relaxation. These results concern specified response models, not mobile Coulomb matter.

**Keywords:** Coulomb interactions; defect interactions; multipole expansion; lattice Green functions; harmonic response; nonadditivity

## 1. What the mixed difference measures

For the same box, boundary conditions, and energy convention define

$$
W_{12}=E_{12}-E_1-E_2+E_0.
$$

This is the change in the energetic cost of adding defect 2 when defect 1 is already present. Thus \(W_{12}<0\) favors joint insertion relative to independent insertion in that comparison; it is not a kinetic aggregation criterion. If the four systems exchange charge with a reservoir, specify the reservoir and reference. A term linear in the number of inserted defects cancels; a composition-dependent compensator energy need not. A defect comparison is of order one and cannot be inferred from convergence of four energy densities.

Our focus is the mixed **energy** difference and its absolute summability, rather than the displacement field of a relaxed defect. Multipole expansions for the displacement field in atomistic elasticity address a related but different problem [5]. Here the prescribed forces and scalar acoustic stiffness allow an explicit interaction bound and a counterexample to absolute summability at the balanced borderline.

In the rigid model use the Coulomb functional on smooth compact signed densities with atomic units,

$$
\mathcal E(\rho)=\tfrac12D(\rho,\rho),\qquad
D(f,g)=\iint\frac{f(x)g(y)}{|x-y|}\,dx\,dy.
$$

Set \(\rho_i=\rho_0+\delta_i\) and \(\rho_{12}=\rho_0+\delta_1+\delta_2\), with the same \(\delta_i\) in all four evaluations. Expanding the quadratic form gives \(W_{12}=D(\delta_1,\delta_2)\), independently of \(\rho_0\). This identity does not extend to increments reoptimized after each insertion.

## 2. Decay and a sufficient volume-limit condition

Let \(f,g\) be signed densities supported in balls of radius \(a\) about their respective reference centers. Write \(g_R(y)=g(y-R)\), with \(R\in\mathbb R^3\) and \(|R|>4a\). If \(\int f=\int g=0\), let \(j_f=1\) and \(j_g=1\), increasing either index to 2 if that density also has zero dipole about its center. Then

$$
|D(f,g_R)|\le C_{j_f+j_g}|R|^{-1-j_f-j_g}
\left(\int |x|^{j_f}|f(x)|\,dx\right)
\left(\int |y|^{j_g}|g(y)|\,dy\right).
\tag{1}
$$

To prove (1), Taylor subtract the \(x\)-polynomial of degree \(j_f-1\) from \(|R+y-x|^{-1}\), then Taylor subtract the \(y\)-polynomial of degree \(j_g-1\) from that remainder. Each subtracted polynomial integrates to zero against its signed density by the prescribed moments. The integral remainder involves derivatives of total order \(j_f+j_g\) evaluated at \(R+s y-t x\) for \(s,t\in[0,1]\). Those points have norm at least \(|R|/2\); derivatives of order \(n\) of the Coulomb kernel scale as \(|R|^{-1-n}\). Integrating the Taylor remainders gives (1).

The decay powers in (1) are the usual Coulomb multipole cancellations, stated here in a form that also tracks signed moments [3].

Now embed a fixed localized neutral defect \(f\) at the origin in a rigid host of localized neutral cells \(g_j\), each centered at \(R_j\). Assume common support radii and uniform absolute moments as in (1), finitely many nearby cells, and at most \(C(1+n)^2\) centers in each unit shell \(n\le |R_j|<n+1\). For any host truncation containing all cells of radius at most \(L\), the mixed interaction omitted from the defect energy is at most \(C'\sum_{n\ge \lfloor L\rfloor} n^{1-j_f-j_g}\), where one common \(j_g\) is used for all cells. If \(j_f+j_g>2\), this gives an exhaustion-independent limit with error \(O(L^{2-j_f-j_g})\). The same argument bounds a fixed pair's periodic image correction

$$
\left|\sum_{n\in\mathbb Z^3\setminus\{0\}}D(f,g_{R+Ln})\right|
= O(L^{-1-j_f-j_g})
$$

as \(L\to\infty\) at fixed \(R\), since for sufficiently large \(L\), \(|R+Ln|\ge L|n|/2\). This is a sum of isolated pair images, not a statement about every definition of periodic electrostatic energy. For \(j_f=j_g=1\) the bound is only \(R^{-3}\); the estimate alone does not justify absolute summation in three dimensions. Control then requires more structure, a prescribed summation convention with cancellation, or screening. Nonneutral increments are outside the theorem.

## 3. An exactly soluble relaxation correction

For a separate finite-dimensional model let \(x\) be a common displacement, \(K>0\) a symmetric stiffness matrix, and \(f_i\) the force exerted by defect \(i\) on that coordinate. With binary occupancies \(n_1,n_2\), minimize

$$
E_{\rm rigid}(n_1,n_2)+\tfrac12 x^\mathsf T Kx
- (n_1 f_1+n_2 f_2)^\mathsf T x .
$$

Completing the square lowers the energy by \(\tfrac12\|K^{-1/2}(n_1 f_1+n_2 f_2)\|^2\). In the mixed difference the two squared norms of the individual forces cancel, while the cross term occurs only in the doubly occupied system. Consequently \(W_{12}^{\rm relaxed}=W_{12}^{\rm rigid}-f_1^\mathsf T K^{-1}f_2\). Identical forces lower the interaction, opposite forces raise it, and forces orthogonal in the \(K^{-1}\) inner product leave it unchanged. The algebra isolates a relaxation mechanism, but no spatial decay follows without hypotheses on \(K^{-1}\) and the forces.

## 4. Locality in a responding lattice

Let the displacements now lie in \(\ell^2(\mathbb Z^3;\mathbb R^d)\). Assume a bounded self-adjoint stiffness \(K\) of range at most \(r\ge1\), in nearest-neighbor graph distance, and a uniform gap \(0<\kappa I\le K\le\Lambda I\). For a finite region use the compression \(K_V=P_VK P_V\) acting on displacements in \(V\) (zero exterior displacement). The same bounds hold for each compression. Define \(B=I-K/\Lambda\), so \(\|B\|\le\rho=1-\kappa/\Lambda<1\). The inverse is \(\Lambda^{-1}\sum_{j\ge0}B^j\) in operator norm.

For forces \(f_1,f_2\) of finite support separated by graph distance \(D\), \(\langle f_1,B^j f_2\rangle=0\) for \(jr<D\), because a nonzero matrix product follows a chain of steps of length at most \(r\). This is a finite-range Neumann-series version of exponential off-diagonal decay for gapped resolvents [4]. Thus the relaxation part of the mixed difference obeys

$$
|\langle f_1,K^{-1}f_2\rangle|
\le \kappa^{-1}\|f_1\|_2\|f_2\|_2\,\rho^{\lceil D/r\rceil}.
$$

For \(D=0\) the power is taken as 1 even when \(\rho=0\). This bound also holds in every compression containing both supports. For a force \(f\) at graph distance \(b\ge1\) from the complement of \(V\), the terms in
\(\langle f,(I-K_V/\Lambda)^j f\rangle\) equal the infinite-lattice terms for \(jr<b\): no contributing path can reach the complement. Bounding the two series tails gives

$$
\left|\tfrac12\langle f,K_V^{-1}f\rangle-\tfrac12\langle f,K^{-1}f\rangle\right|
\le \kappa^{-1}\|f\|_2^2\,\rho^{\lceil b/r\rceil}.
$$

Consequently the single-defect relaxation energy has a volume limit with an explicit boundary error under these assumptions. Together with Section 2 this supplies separate sufficient conditions for the rigid and relaxation terms. The gap hypothesis excludes acoustic modes; it cannot be assumed merely because the stiffness has finite range.

## 5. Acoustic response without a gap

For an explicit gapless model take scalar nearest-neighbor stiffness \(K=-\Delta_{\rm lat}\) on \(\mathbb Z^d\), whose Fourier symbol is \(\lambda(k)=4\sum_{\ell=1}^d\sin^2(k_\ell/2)\) on \([-\pi,\pi]^d\). Suppose a real, finitely supported force \(f_i\) has vanishing moments \(\sum_x x^\alpha f_i(x)=0\) for all multi-indices \(|\alpha|<m_i\), where \(m_i\ge0\) is an integer. Thus \(m_i=1\) means zero total force and \(m_i=2\) also imposes zero first moment. Require \(d+2m_i>2\) for each force. Then \(\int|\widehat f_i|^2/\lambda<\infty\), since near zero the integrand is \(O(|k|^{2m_i-2})\).

The relaxation energy is defined by minimizing over the completion of finitely supported displacements in the energy norm \(\langle u,Ku\rangle^{1/2}\), not by assuming a bounded inverse on \(\ell^2\). The Fourier norm identifies this completion with the closure of trigonometric polynomials in \(L^2(\lambda\,dk)\). This is the full weighted space: continuous functions are dense for the finite measure \(\lambda\,dk\), and trigonometric polynomials approximate continuous periodic functions uniformly. The force functional is continuous in this norm by Cauchy–Schwarz, with squared dual norm \((2\pi)^{-d}\int |\widehat f_i|^2/\lambda\). Its representing displacement has transform \(\widehat f_i/\lambda\) in the weighted space, which need not be in unweighted \(L^2\). Completing the square thus gives the minimum \(-\tfrac12(2\pi)^{-d}\int |\widehat f_i|^2/\lambda\). The finite-support minimizations on nested exhausting boxes converge to this value by density; the mixed interaction follows by polarization. For force 2 translated by \(R\in\mathbb Z^d\), its relaxation contribution is the negative of

$$
\mathcal I(R)=(2\pi)^{-d}\int_{[-\pi,\pi]^d}e^{-ik\cdot R}
\frac{\overline{\widehat f_1(k)}\,\widehat f_2(k)}{\lambda(k)}\,dk.
$$

**Proposition.** With \(p=d-2+m_1+m_2>0\),
\[
|\mathcal I(R)|\le C(1+|R|)^{-p}.
\]
In addition to the individual finite-energy conditions \(d+2m_i>2\), the condition \(m_1+m_2>2\) ensures \(\sum_{R\in\mathbb Z^d}|\mathcal I(R)|<\infty\).

*Proof.* Away from the origin the multiplier is smooth and periodic, hence integration by parts gives decay of any fixed power. Near zero use a smooth dyadic partition with annular radii \(t=2^{-j}\). On an annulus all derivatives of order \(\ell\) of the localized multiplier are bounded by \(C_\ell t^{m_1+m_2-2-\ell}\). This follows from the moment Taylor expansions of the Fourier polynomials, \(\lambda(k)\asymp |k|^2\), and the derivative bounds on the rescaled cutoff and on \(1/\lambda\). The annular integral is therefore bounded by \(C_L t^p\min\{1,(t|R|)^{-L}\}\), by integration by parts \(L\) times in a coordinate with \(|R_\ell|\ge |R|/\sqrt d\). Sum separately over \(t|R|\le1\) and \(t|R|>1\), taking \(L>p\). Both sums are \(O(|R|^{-p})\). \(\square\)

For absolute summation, lattice shells at integer max-norm radius \(r\ge1\) contain \(O(r^{d-1})\) points; equivalence of norms reduces the comparison to \(\sum_{r\ge1}r^{d-1-p}\), which converges for \(p>d\), i.e. \(m_1+m_2>2\). In three dimensions the bound gives \(O(|R|^{-1})\) for unrestricted forces, \(O(|R|^{-3})\) for two balanced forces, and \(O(|R|^{-4})\) when both are balanced and one also has vanishing first moment.

**Failure at the balanced borderline.** For \(d\ge2\), take \(f_1=f_2=\delta_0-\delta_{e_1}\), where \(e_1\) is the first lattice unit vector. The Fourier multiplier for \(\mathcal I\) is \(4\sin^2(k_1/2)/\lambda(k)\). It equals 1 on the punctured first coordinate axis and 0 on the punctured second axis, so it has no continuous extension at zero. If \(\sum_R|\mathcal I(R)|<\infty\), the Fourier series would converge uniformly to a continuous function with the same coefficients as the multiplier. Uniqueness of Fourier coefficients would make the two equal almost everywhere and hence, by continuity, everywhere off zero. The two directional limits rule this out. Thus force balance alone does not guarantee absolute summability in these dimensions.

The moment condition is sufficient, not necessary for individual pairs. In one dimension each balanced finite-support force is a finite difference of a finitely supported primitive (its cumulative sum). The factor \(|1-e^{ik}|^2=\lambda(k)\) then cancels, and \(\mathcal I(R)\) vanishes beyond the overlap range of the two primitives. These comparisons are for the scalar lattice model, not a general theorem for acoustic elasticity or mobile Coulomb matter.

## 6. Irreducible three-defect terms

Write \(W_{123}=\Delta_1\Delta_2\Delta_3 E\), where \(\Delta_i\) inserts defect \(i\) and subtracts the value without it. Equivalently it is \(E_{123}-E_{12}-E_{13}-E_{23}+E_1+E_2+E_3-E_0\). This vanishes for any polynomial of degree at most two in the three binary occupancies. In particular it vanishes for the rigid Coulomb energy and also for harmonic relaxation with fixed stiffness and additive forces.

Nonlinear relaxation can generate a nonzero term even with additive forces. For \(m=n_1+n_2+n_3\) let

$$
F_\lambda(m)=\min_x\big\{x^2/2+\lambda x^4/4-mx\big\},\qquad \lambda\ge0.
$$

The unique minimizer solves \(x+\lambda x^3=m\), so \(x(0)=m\) and \(\left.\partial_\lambda F_\lambda(m)\right|_{\lambda=0}=m^4/4\) by differentiation at the stationary point. Hence \(W_{123}(0)=0\) but \(\partial_\lambda W_{123}(0)=(3^4-3\cdot2^4+3)/4=9\). In this model \(W_{123}=9\lambda+O(\lambda^2)\) for small positive \(\lambda\). This is a genuine three-defect term, not repeated counting of the pair terms.

## 7. Scope

The volume results concern prescribed neutral increments and specified harmonic responses. They do not establish a thermodynamic insertion limit for mobile many-body Coulomb Hamiltonians [1,2]. Such a result would require controlling the rearranged charge, the response spectrum, and the boundary or compensation law. Reservoir-driven charge selection is a distinct change of ensemble and is not considered here.

## Data and code availability

Run `python .\articulo5\reproduce.py` from the parent directory to check the one-dimensional acoustic cancellation and the coefficient of the three-defect example. These are exact checks of examples; the general decay and summability statements are proved in Section 5. The script is included in `article5_reproducibility.zip`.

## Conflict of interest

The author declares no conflict of interest.

## References

1. A. Villar García, “A Uniform Bound on Proton Insertion in Finite Coulomb Systems with Mobile, Labeled Nuclei,” submitted to the *Journal of Mathematical Physics* (2026).
2. A. Villar García, “Nuclear insertion in mobile Coulomb systems: Ionization budgets and higher-charge bounds,” *Journal of Mathematical Physics*, manuscript no. JMP26-AR-03728 (under review).
3. J. D. Jackson, *Classical Electrodynamics*, 3rd ed. (Wiley, New York, 1998).
4. J.-M. Combes and L. Thomas, “Asymptotic behaviour of eigenfunctions for multiparticle Schrödinger operators,” *Communications in Mathematical Physics* **34**, 251–270 (1973).
5. J. Braun, T. Hudson, and C. Ortner, “Asymptotic expansion of the elastic far-field of a crystalline defect,” *Archive for Rational Mechanics and Analysis* **245**, 1437–1490 (2022), [doi:10.1007/s00205-022-01810-3](https://doi.org/10.1007/s00205-022-01810-3).
