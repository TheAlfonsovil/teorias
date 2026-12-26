---
title: "Logarithmic Divergence of Coulomb Insertion at Positive Temperature"
author: "Alfonso Villar García"
affiliation: "Independent Researcher, Santiago de Compostela, A Coruña, Spain"
abstract: |
  We study the unscaled difference of grand potentials before and after adding a fixed positive point charge to a finite clamped Coulomb cluster in a growing Dirichlet cube. Electrons obey Fermi statistics, the chemical potential is fixed and finite, and no positive background or neutrality constraint is imposed. At every fixed positive temperature, the insertion gain diverges logarithmically with the box side. We identify its coefficient by combining a capacity-controlled macroscopic equilibrium measure with a thermal electron-removal inequality that controls the singular field at a fixed point. We also prove a finite limit for differences between two fixed insertion sites of equal charge and give a sufficient joint cooling-and-volume limit that recovers the vacuum grand-potential difference.
keywords:
  - Coulomb insertion
  - quantum grand-canonical ensemble
  - positive temperature
  - Newtonian capacity
  - thermal charge selection
  - fermionic localization
---

**Keywords:** Coulomb insertion; quantum grand-canonical ensemble; positive temperature; Newtonian capacity; thermal charge selection; fermionic localization.

# The question left by the vacuum limit

In the vacuum setting of Villar García [1], the precursor and product select their own electron counts at the same chemical potential. For \(\mu<0\), cooling a fixed box first and then removing the walls recovers a finite vacuum insertion gain. Here we reverse the order. At every fixed positive temperature, even at very negative fixed \(\mu\), rare occupation of an increasing number of states competes with electronic repulsion. A divergent vacuum one-electron trace alone says nothing about cancellation in the ratio of grand partition functions; we study that ratio directly.

Throughout, the Coulomb kernel is the free-space kernel. The hard wall acts on wave functions, not on electrostatic field lines. There are no image charges, moving nuclei, electrolyte, or extensive host. Energies and lengths are in atomic units, and \(\log L\) is the natural logarithm of the side length in Bohr radii.

Section 3 proves divergence independently of the argument for the coefficient. Section 4 identifies the equilibrium measure. Section 5 establishes the localized thermal inequality, and Sections 6--7 control the singular potential. Section 8 compares the orders of limits. Appendices A--F give sector and trace estimates, path bounds, finite-temperature identities, charge-switch examples, and a comparison for different cores.

## Relation to Coulomb thermodynamics

The distinction between an extensive free energy and an insertion difference is essential without a compensating background. The work of Lieb and Lebowitz [5] on Coulomb matter and of Hainzl, Lewin, and Solovej [6] on quantum Coulomb systems concerns thermodynamic limits for bulk quantities. Here only the negative charge is exchanged with a reservoir; the positive charge is finite and independent of the vessel size. Neither division by volume nor prescription of a positive electron density produces the observable studied here.

The theorem gives \(\log\Xi_t=O(L(\log L)^2)\), so both grand potentials divided by \(L^3\) tend to zero. Even an asymptotic equivalent for each grand potential on its natural scale leaves an error much larger than the insertion difference. We avoid subtracting two large asymptotic expansions by testing the two endpoint Gibbs states against the same insertion potential.

## Macroscopic measures and singular observables

In classical Gibbs models with singular repulsions, truncation and compactness arguments for empirical measures are standard; see Chafaï, Gozlan, and Zitt [7]. Here the particle number fluctuates and position measurements are taken in a fermionic Gibbs state. The trace proof must recover the entropy of the correct order in the permutation expansion; it does not replace the quantum state by a classical probability law.

At the scale \(N=mL\log L\), the positional entropy contributes \(2mL(\log L)^2\) to leading order, whereas the repulsion has size \(m^2L(\log L)^2\). Their balance leaves a variational problem over finite measures of unrestricted mass. The classical Newtonian equilibrium potential [2] is constant in the interior, which explains why capacity determines the total count but not the leading insertion coefficient. The equilibrium measure is supported on the boundary of the rescaled conductor; it describes the limiting positions after rescaling, not particles constrained to the Dirichlet wall.

Weak convergence does not control the inverse-distance observable at a fixed point. A small number of particles near the singularity can change the normalized potential while leaving the limiting empirical measure unchanged. The removal inequality below is a local energy--entropy comparison derived from spectral weights and the canonical anticommutation relations. A second estimate retains the mutual repulsion of the residual interior population rather than charging each local cell separately.

# System and conclusions

Let
\[
K=[-1/2,1/2]^3,\qquad \Lambda_L=LK^\circ,
\]
and fix a finite list of distinct clamped nuclear positions \(R_a\) with charges \(Z_a>0\), possibly empty. Define
\[
U(x)=\sum_a\frac{Z_a}{|x-R_a|},\qquad
B=\sum_{a<b}\frac{Z_aZ_b}{|R_a-R_b|}.
\]
Fix an insertion site \(y\) distinct from the nuclei. For \(t\in[0,q]\), set
\[
H_{t,N}=T_N+\sum_{i<j}\frac1{|x_i-x_j|}
-\sum_i\left(U(x_i)+\frac{t}{|x_i-y|}\right)+B+tU(y),
\]
where \(T_N=\sum_i(-\Delta_i/2)\) acts on the antisymmetric Dirichlet space with a fixed finite spin multiplicity \(g\ge1\). For \(N=0\), only the constant term remains. The positive scalar electron field at \(y\) is
\[
F_y=\sum_i\frac1{|x_i-y|}.
\]
The grand partition function, grand potential, and insertion gain are
\[
\Xi_t=\sum_{N\ge0}\operatorname{Tr}_N
e^{-\beta(H_{t,N}-\mu N)},\qquad
\Phi_t=-\beta^{-1}\log\Xi_t,\qquad
\Delta\Phi_L=\Phi_0-\Phi_q.
\]
Expectations \(\langle\cdot\rangle_t\) are in the normalized grand Gibbs state; in particular, \(N\) is random. The vacuum reference for \(\mu\) is the same in both systems.

Let \(D(\pi)=\iint_{K\times K}|u-v|^{-1}\,d\pi(u)\,d\pi(v)\) and define
\[
C_K=\left(\inf_{\pi\in\mathcal P(K)}D(\pi)\right)^{-1},
\]
where the infimum is over probability measures on \(K\), without a factor \(1/2\). Let \(\pi_K\) be the unique minimizing probability measure.

**Theorem A (charge and field).** For each fixed core, \(\beta>0\), \(\mu\in\mathbb R\), and fixed \(t\),
\[
\frac{\log\Xi_t}{L(\log L)^2}\longrightarrow\frac{2C_K}{\beta},
\qquad
\frac{\langle N\rangle_t}{L\log L}\longrightarrow\frac{2C_K}{\beta},
\qquad
\frac{\langle F_y\rangle_t}{\log L}\longrightarrow\frac2\beta.
\]
The field limit holds at any fixed test point, including a nucleus; in that case it refers only to the electronic field. For any two fixed points \(y,z\),
\[
\big\langle |F_y-F_z|\big\rangle_t\longrightarrow0.
\]

**Theorem B (insertion).** For every fixed \(q>0\),
\[
\frac{\Delta\Phi_L}{\log L}\longrightarrow\frac{2q}{\beta}.
\]
For two distinct allowed sites \(y,z\) at the same charge,
\[
\Delta\Phi_L(y)-\Delta\Phi_L(z)
\longrightarrow-q\bigl(U(y)-U(z)\bigr).
\]
Here both product systems are compared with the same precursor. Finite site contrasts survive although a single insertion has no finite limit. No finite remainder after subtracting only the leading logarithm is asserted.

The core, inserted charge, sites, spin multiplicity, \(\beta\), and \(\mu\) are fixed in Theorems A and B; only \(L\) tends to infinity. A test point at a nucleus refers to the electronic potential, not to insertion on top of that nucleus.

# A first test: why divergence is unavoidable

Write \(\ell=\log L\) and \(s=L\ell^2\). Constants may depend on the fixed data. For all sufficiently large \(L\), we prove
\[
c s\le \log\Xi_0\le C s,\qquad \langle N\rangle_0\ge c'L\ell.
\]
The lower bound counts an extensive family of mutually orthogonal trial states, rather than a single low-energy vector.

## An extensive family of dilute configurations

Choose \(M\asymp L^3\) translates of a fixed smooth normalized orbital on a lattice of spacing two, with supports in balls of radius \(1/4\) inside the cube. Use one spin state. For a uniformly chosen subset of \(n\) distinct centers, the expected direct repulsion is at most \(Cn^2/L\): the sum of inverse distances to all other lattice sites from one site is \(O(L^2)\). Disjoint supports eliminate exchange between different orbitals. Dropping the attractive terms gives the upper bound on the trial energy needed for a lower bound on the trace. Jensen's inequality for each determinant and then over subsets yields
\[
\log\Xi_0\ge \log\binom{M}{n}
-\beta\left(B+Cn+C\frac{n^2}{L}-\mu n\right).
\]
For \(n=\lfloor aL\ell\rfloor\), the lower limit after division by \(s\) is at least \(2a-C\beta a^2\), which is positive for a sufficiently small fixed \(a>0\).

## Too few electrons cannot produce that trace

Hardy and Cauchy--Schwarz, applied in each coordinate with the fixed total nuclear charge, give the form bound
\[
H_{t,N}\ge \frac{T_N}{2}+\frac{N(N-1)}{2\sqrt3\,L}-CN.
\]
The free fermion heat trace of \(T_N/2\) is bounded by the \(N\)-th power of the corresponding one-particle trace divided by \(N!\). Hence the sector contribution \(Z_N\) to \(\Xi_t\) satisfies
\[
Z_N\le \frac{(CL^3)^N}{N!}
\exp\left(-c\,\frac{N(N-1)}{L}\right).
\tag{1}
\]
For \(N\le bL\ell\), the sum has logarithm at most \((3b+o(1))s\); choose \(b\) below the positive lower bound above. Thus \(N>bL\ell\) with probability tending to one in the precursor. For \(N>AL\ell\), (1) gives a summable Gaussian tail, also after multiplication by any fixed polynomial in \(N\).

Since \(y\) lies in the expanding cube for large \(L\), \(F_y\ge N/(\sqrt3L)\). Testing the precursor Gibbs state in the product gives
\[
\Delta\Phi_L\ge q\bigl(\langle F_y\rangle_0-U(y)\bigr)\longrightarrow+\infty.
\]
This proves divergence without capacity or local estimates. In particular, the argument counts thermal states, including states whose electrons would not be bound in vacuum.

# Which charge distribution is selected?

For a position measurement in the Gibbs state, define the finite positive measure
\[
\nu_L=\frac1{L\ell}\sum_i\delta_{x_i/L}
\]
on \(K\), with mass \(\|\nu_L\|\). For finite positive measures put
\[
J(\nu)=2\|\nu\|-\frac{\beta}{2}D(\nu),\qquad
\nu_*=\frac{2C_K}{\beta}\pi_K,\qquad
J_*=\frac{2C_K}{\beta}.
\]
At mass \(m\), \(D(\nu)\ge m^2/C_K\), so the scalar quadratic is uniquely maximized by \(\nu_*\). Newtonian equilibrium theory [2] gives uniqueness of \(\pi_K\), support on the boundary, and constant potential \(C_K^{-1}\) in the interior.

**Lemma 1 (concentration at box scale).** For every open weak neighborhood \(G\) of \(\nu_*\) and every fixed \(k\ge0\), there is \(c_G>0\) such that, for all sufficiently large \(L\),
\[
\left\langle(1+N)^k\mathbf 1_{\{\nu_L\notin G\}}\right\rangle_t
\le e^{-c_Gs},\qquad
\frac1s\log\Xi_t\longrightarrow J_*.
\]

**Lower bound.** Approximate \(\pi_K\) by a smooth bounded probability density \(f\) supported in the open cube. First contract the conductor slightly toward the origin and then convolve with a radial smooth probability density of smaller radius than the resulting clearance. Contraction changes the Coulomb energy by its inverse scale, and radial averaging does not increase it, by Newton's theorem.

On the lattice from Section 3, assign weights proportional to \(f(x/L)\), draw \(n=\lfloor mL\ell\rfloor\) independent sites, and condition on all sites being distinct. The discarded probability is \(O(n^2/L^3)=o(1)\). Each unordered subset has probability at most \(n!\,L^{-3n}C_f^n(1+o(1))\), so its Shannon entropy is at least \((2m-o(1))s\). The average pair energy per pair is at most \(D(f)/L+o(L^{-1})\): use Riemann sums away from the diagonal and a scaled shell bound \(C\varepsilon+o(1)\) near it. The Gibbs variational principle applied to the mixture of determinants gives the lower rate
\[
2m-\frac{\beta m^2}{2}D(f).
\]
Approximate equilibrium and optimize over \(m\).

For clarity, if \(p_j\) are the lattice probabilities, then \(\max_jp_j\le C_fL^{-3}\). A shell of lattice radius \(k\) has at most \(Ck^2\) sites and interaction at most \(C/k\); the contribution inside scaled distance \(\varepsilon\) is bounded by \(C_f(\varepsilon+L^{-1})\). The distinctness conditioning factor is \(1+o(1)\) at each fixed \(f,m\). Kinetic, chemical-potential, and fixed-core terms are \(O(n+1)=o(s)\).

**Upper bound.** Restrict the measured empirical measure to a closed set \(A\). In each sector expand the antisymmetrizer and take absolute values. The scalar Feynman--Kac formula [3] bounds the restricted trace by a positive permutation sum with spin factor \(g^{c(\sigma)}\), where \(c(\sigma)\) is the number of cycles. Drop the killing at the walls for an upper bound. Uniform endpoint exponential integrability of the integrated one-body nuclear attraction costs at most \(CN\); Appendix B proves this estimate.

Fix \(N\le A_0L\ell\) and a truncation \(M\), and let \(D_M\) use the bounded Lipschitz kernel \(\min(M,|u-v|^{-1})\). On paths whose particles move by at most \(\delta L\), the repulsion is bounded below by
\[
\frac{s}{2}\left(D_M(\nu_L)-C_{M,A_0}\delta\right)-\frac{MN}{2L}.
\]
The diagonal is subtracted explicitly. A bridge with a displacement exceeding \(\delta L\) contributes at most \(C e^{-c\delta^2L^2}\) times a free kernel at doubled time; the union bound makes all such terms negligible at speed \(s\). Appendix C supplies the details.

After extracting this repulsion, the remaining unsigned free permutation integral is at most \(\exp(2N\ell+CL)\). To see the factorial saving, bound a fixed coefficient by the bosonic grand trace at fugacity \(L^{-2}\); Appendix C gives the cycle expansion. Thus the upper rate on \(A\), for \(\|\nu\|\le A_0\), is bounded by
\[
\sup_{\nu\in A,\,\|\nu\|\le A_0}J_M(\nu)+C_{M,A_0}\delta.
\]
The contribution of \(N>A_0L\ell\) is exponentially negligible by (1), once \(A_0\) is large. For the retained sectors, first let \(L\to\infty\) with \(M,\delta\) fixed. Then send \(\delta\downarrow0\) while \(M\) remains fixed: the normalized Lipschitz error is \(O(M^2\delta A_0^2)\), so it would not be controlled if \(M\) grew first. Finally let \(M\to\infty\); monotone convergence removes the Coulomb truncation. Compactness of bounded positive measures shows that the limiting upper bound is \(\sup_{\nu\in A}J(\nu)\). The full-space lower bound identifies the limit as \(J_*\); uniqueness of its maximizer gives a strict gap outside every neighborhood of \(\nu_*\). Dividing the restricted trace by \(\Xi_t\) proves the stated concentration, including every fixed polynomial weight.

For bounded continuous \(f\) on \(K\), the concentration lemma and the polynomial moment bound imply convergence of \(\langle\int f\,d\nu_L\rangle_t\) to \(\int f\,d\nu_*\). Taking \(f=1\) gives the mean-count limit in Theorem A. The inverse-distance field needs the separate local estimates below.

# A thermal electron-removal inequality

Write \(\mathcal K=H_t-\mu N\) on Fock space, \(\gamma\) for the one-electron density matrix, and \(h=-\Delta/2\) with Dirichlet boundary conditions. For a real smooth multiplier \(\chi\), put \(w=\chi^2\),
\[
m=\left\langle\sum_iw(x_i)\right\rangle,\qquad
K_\chi=\operatorname{Tr}\bigl(h^{1/2}\chi\gamma\chi h^{1/2}\bigr),\qquad
P_\chi=\left\langle\sum_iw(x_i)\sum_{j\ne i}\frac1{|x_i-x_j|}\right\rangle.
\]

**Lemma 2 (local entropy cost).** For every real \(a\), there are constants independent of \(L,\chi,a\) such that
\[
\frac12K_\chi+P_\chi
\le\left(C+\frac a\beta\right)m
+\frac12\left\langle\sum_i|\nabla\chi(x_i)|^2\right\rangle
+Ce^{-a}\int_{\Lambda_L}w(x)\,dx.
\tag{2}
\]
The inequality applies separately to every multiplier, including multipliers depending on \(L\). Localized kinetic traces are interpreted in the form sense.

## Domains in each sector

Use the spin-inclusive one-coordinate space and the kinetic operator on the full tensor product before restricting to the antisymmetric subspace. The commuting one-coordinate kinetic operators are diagonal in the product basis. Hardy's inequality, with the other coordinates fixed, gives a relative operator bound for the Coulomb multiplication potential at each fixed particle number. Kato--Rellich then gives \(D(\mathcal K_N)=D(T_N)\). The constants need not be uniform in \(N\).

For a normalized eigenvector of energy \(k\), let \(R=1+N+|k|\). Appendix A combines Hardy estimates with the sector form bound and eigenvalue equation to obtain
\[
\|T_N\Psi\|_2+\|V_{t,N}\Psi\|_2+\|W_N\Psi\|_2\le C R^{5/2},
\]
where \(V_{t,N}=\sum_iV_t(x_i)\), \(W_N=\sum_{i<j}|x_i-x_j|^{-1}\), and \(C\) is independent of \(N,k\) for the fixed core and box. Consequently the localized kinetic trace is finite for smooth \(\chi\) with bounded first derivatives, and the coordinate identities below extend from finite linear combinations by form approximation.

## Removal of one coordinate

Let \(e_j\) be an orthonormal eigenbasis of \(h\), including spin, with eigenvalues \(\lambda_j\), and let \(A_j\) annihilate \(\chi e_j\). If \(\Psi\) is a normalized \(N\)-electron eigenstate of \(\mathcal K\) with eigenvalue \(k\), then in coordinates
\[
(A_j\Psi)(X')=\sqrt N\int e_j(x)\chi(x)\Psi(x,X')\,dx.
\]
The \((N-1)\)-electron operator contains the same nuclear constant as the \(N\)-electron operator. The eigenvalue equation therefore gives
\[
(k-\mathcal K_{N-1})A_j\Psi
=\sqrt N\,\langle e_j,\chi G\rangle_x,\qquad
G=\left(h_x-V_t(x)-\mu+\sum_{i=2}^N|x-x_i|^{-1}\right)\Psi,
\]
where \(V_t(x)=U(x)+t|x-y|^{-1}\). Projection in the first variable maps the kinetic form domain into the remaining sector; Hardy's inequality controls the multiplication terms. Absolute summability follows from the estimate below.

More precisely, let \(\{\Psi_r\}\) and \(\{\Phi_d\}\) be complete orthonormal eigenbases in the \(N\)- and \((N-1)\)-electron sectors, with eigenvalues \(k_r\) and \(k_d\), and set \(a_{jdr}=\langle\Phi_d,A_j\Psi_r\rangle\). Taking the \(\Phi_d\) component of the coordinate identity gives
\[
(k_r-k_d)a_{jdr}
=\sqrt N\,\left\langle\Phi_d,\langle e_j,\chi G_r\rangle_x\right\rangle.
\]
Parseval's identity in the final sector and in the one-coordinate basis gives
\[
\sum_{j,d}|a_{jdr}|^2=N\|\chi\Psi_r\|_2^2,\qquad
\sum_{j,d}\left|\left\langle\Phi_d,\langle e_j,\chi G_r\rangle_x\right\rangle\right|^2
=\|\chi G_r\|_2^2.
\]
Cauchy--Schwarz therefore yields the absolute estimate
\[
\sum_{j,d}|k_r-k_d|\,|a_{jdr}|^2
\le N\|\chi\Psi_r\|_2\,\|\chi G_r\|_2.
\]
Appendix A proves \(\|\chi G_r\|_2\le C_{\chi,L}(1+N+|k_r|)^{5/2}\) and finiteness of every polynomial Gibbs moment of \(1+N+|k_r|\). With \(p_{Nr}=e^{-\beta k_{Nr}}/\Xi_t\), the estimate above therefore gives
\[
\sum_{N,r}p_{Nr}\sum_{j,d}|k_r-k_d|\,|a_{jdr}|^2
\le C_{\chi,L}\sum_{N,r}p_{Nr}(1+N+|k_r|)^{7/2}<\infty.
\]
The spectral and mode cutoffs can consequently be removed by absolute convergence and Tonelli's theorem; in particular, the detailed-balance and Jensen argument in Section 5.3 applies to the full mode sum.

The product rule and integration by parts with Dirichlet trace give
\[
\operatorname{Re}\langle\chi^2\Psi,h_x\Psi\rangle
=\frac12\|\nabla_x(\chi\Psi)\|_2^2
-\frac12\|(\nabla\chi)\Psi\|_2^2.
\]
This identity remains valid when \(\chi\) does not vanish at the boundary, since \(\Psi\) has zero trace.

## Entropy and summation over modes

Set \(n_j=\langle A_j^\dagger A_j\rangle\) and \(b_j=\|\chi e_j\|_2^2\). Let \(p_r=e^{-\beta k_r}/\Xi_t\), \(p_d=e^{-\beta k_d}/\Xi_t\), and \(a_{jdr}=\langle\Phi_d,A_j\Psi_r\rangle\), using the eigenbases from the preceding subsection. Work first with finite spectral cutoffs; the absolute-convergence estimate above permits removing them, so the sums below range over the full eigenbases. Detailed balance gives
\[
\begin{aligned}
\beta\langle A_j^\dagger[A_j,\mathcal K]\rangle
&=\beta\sum_{r,d}p_r(k_r-k_d)|a_{jdr}|^2\\
&=\sum_{r,d}p_r|a_{jdr}|^2\log\frac{p_d}{p_r}\\
&\le n_j\log\frac{\sum_{r,d}p_d|a_{jdr}|^2}{\sum_{r,d}p_r|a_{jdr}|^2}\\
&=n_j\log\frac{\langle A_jA_j^\dagger\rangle}{n_j}
=n_j\log\frac{b_j-n_j}{n_j}\\
&\le n_j\log\frac{b_j}{n_j}.
\end{aligned}
\]
Here \(n_j=\sum_{r,d}p_r|a_{jdr}|^2\), and Jensen's inequality gives the first bound by the reversed Gibbs sum. Completeness in the \(N\)-electron sector identifies that sum with \(\langle A_jA_j^\dagger\rangle\); the CAR give \(A_jA_j^\dagger=b_j-A_j^\dagger A_j\). The last inequality uses \(b_j-n_j\le b_j\). Zero-occupation cases are understood by continuity. Finally, maximizing \(x\log(b_j/x)-vx\) over \(x\ge0\), with \(v=a+\beta\lambda_j/4\), gives
\[
\beta\langle A_j^\dagger[A_j,\mathcal K]\rangle
\le n_j\log\frac{b_j}{n_j}
\le \left(a+\frac{\beta\lambda_j}{4}\right)n_j
+b_j\exp\left(-1-a-\frac{\beta\lambda_j}{4}\right).
\]

Sum first over a finite mode cutoff and then pass to the limit. Parseval and Tonelli give \(\sum_jn_j=m\), \(\sum_j\lambda_jn_j=K_\chi\), and
\[
\sum_j b_j e^{-\beta\lambda_j/4}
\le C\beta^{-3/2}\int_{\Lambda_L}w.
\]
The last estimate follows by integrating \(w\) against the diagonal Dirichlet heat kernel, bounded by the free kernel. By the coordinate identity above and the definition of \(K_\chi\), the kinetic part of the mode sum is \(K_\chi-\frac12\langle\sum_i|\nabla\chi(x_i)|^2\rangle\), while the pair part is \(P_\chi\). Set \(\mathcal A_\chi=\langle\sum_iw(x_i)V_t(x_i)\rangle\). Since the modal estimate contributes \(K_\chi/4\) on its right-hand side, the commutator identity gives
\[
\begin{aligned}
\frac34K_\chi+P_\chi
&\le\left(C+\frac a\beta\right)m\\
&\quad+\frac12\left\langle\sum_i|\nabla\chi(x_i)|^2\right\rangle\\
&\quad+\mathcal A_\chi\\
&\quad+Ce^{-a}\int_{\Lambda_L}w.
\end{aligned}
\]
Hardy's inequality gives \(\mathcal A_\chi\le K_\chi/4+Cm\), leaving precisely (2). Appendix A records the trace and domain bounds that justify these sums.

# Removing the interior singularity

Fix a test point \(b\), put \(r_i=|x_i-b|\), and choose \(d=1/10\). For every sufficiently small \(\varepsilon>0\), except on an event whose Gibbs weight has the concentration bound of Lemma 1, simultaneously for all \(|x-b|\le dL\),
\[
\sum_{j:r_j\ge2dL}\frac1{|x-x_j|}
\ge h_L,\qquad
h_L=\left(\frac2\beta-\varepsilon\right)\ell.
\tag{3}
\]

## One event for all interior centers

Rescale \(u=x/L\), \(v=b/L\), and \(z=x_{\mathrm{test}}/L\). Choose a continuous mask \(\theta\) equal to zero on \([0,2d]\), one on \([3d,\infty)\), and between zero and one elsewhere. For \(|v|\le d/2\) and \(|z-v|\le d\), define
\[
f_{v,z}(u)=\frac{\theta(|u-v|)}{|u-z|},
\]
with value zero where the numerator vanishes. The denominators on the nonzero region are bounded below by \(d\), so this is a compact family in the uniform norm. On \(\partial K\) the mask is one and \(z\) lies strictly inside \(K\); hence
\[
\int f_{v,z}\,d\nu_*=\frac2\beta
\]
for every parameter pair, by the constant equilibrium potential in the interior.

Set \(M_0=\|\nu_*\|+1\), take a finite uniform net for this family, and require \(\|\nu_L\|<M_0\) and that the integrals of all net functions differ from their equilibrium values by less than a fixed tolerance. This is a weak neighborhood of \(\nu_*\). The triangle inequality transfers the estimate to the full family. Since the exterior sum in (3) is bounded below by \(\ell\int f_{v,z}\,d\nu_L\), the concentration lemma proves (3) for all sufficiently large \(L\). There is no union bound over a growing set of centers.

## Exceptional weights

Let \(E_L\) be the complement of this neighborhood event. For every fixed \(p,k\ge0\), Lemma 1 gives
\[
L^p(1+\ell)^k\left\langle(1+N)^2\mathbf1_{E_L}\right\rangle
\longrightarrow0.
\]
In applications of (3), retain the nonnegative exterior interaction on good configurations and discard it on bad ones. The error is a bounded weight times \(h_LN\), not a singular potential times an indicator. This avoids inferring uniform integrability of inverse distances from a probability estimate alone.

## A uniform microscopic estimate

For any \(|c-b|\le dL/2\), set
\[
\chi_c(x)=\exp\bigl(-\sqrt{1+|x-c|^2}\bigr),\qquad
w_c=\chi_c^2,\qquad
m_c=\left\langle\sum_iw_c(x_i)\right\rangle.
\]
Then \(|\nabla\chi_c|\le\chi_c\) and \(\int w_c\le C\) uniformly. If \(r_i>dL\), then \(w_c(x_i)\le e^{-dL}\). On the good event, (3) applied to the electrons in the inner ball gives
\[
P_{\chi_c}\ge h_Lm_c-R_L,\qquad
R_L=h_L\left(e^{-dL}\langle N\rangle+\langle N\mathbf1_{E_L}\rangle\right),
\]
where \(R_L=o(L^{-p})\) for every fixed \(p\), uniformly in \(c\).

In (2), take \(a=\beta h_L-A_0\), with \(A_0\) a sufficiently large fixed constant. The term \(e^{-a}\int w_c\) is \(O_\varepsilon(L^{-2+\beta\varepsilon})\); the gradient term is at most \(Cm_c\). Absorbing the linear \(m_c\) term yields, for every fixed \(0<\eta<1\) (choose \(\varepsilon=\eta/\beta\)),
\[
\sup_{|c-b|\le dL/2}(K_{\chi_c}+m_c)
\le C_\eta L^{-2+\eta}.
\tag{4}
\]
On \(|x-c|\le1\), \(w_c\ge e^{-2\sqrt2}\). Hardy's inequality applied to the localized wave functions and Cauchy--Schwarz over coordinates and Gibbs weights therefore give
\[
\left\langle\sum_{i:|x_i-c|\le1}\frac1{|x_i-c|}\right\rangle
\le C\sqrt{K_{\chi_c}m_c}
\le C_\eta L^{-2+\eta}.
\]
The expected number in the same ball is at most \(C_\eta L^{-2+\eta}\). These estimates also hold when \(c\) coincides with a nucleus; their constants do not depend on distances to the fixed core.

Control on unit balls alone is not enough: summing (4) with weight \(1/r\) to distances of order \(L\) yields only \(O(L^\eta)\). The next estimate retains repulsion between interior electrons and controls this entire intermediate range.

# From the weighted population to the gain

Let \(\zeta\) be smooth, between zero and one, equal to one on \([0,1/2]\), and zero on \([1,\infty)\). With \(r=|x-b|\), define
\[
\chi(x)=(1+r^2)^{-1/4}\zeta\left(\frac{r}{dL}\right),\qquad
w=\chi^2,\qquad W=\sum_iw(x_i),\qquad m=\langle W\rangle.
\]
Then \(0\le w\le1\) and \(\int_{\Lambda_L}w\le CL^2\). Differentiating the first factor costs at most \(C\chi\); the cutoff derivative is supported where \(r\asymp L\) and is \(O(L^{-3/2})\) after multiplication by the first factor. Hence
\[
\frac12\left\langle\sum_i|\nabla\chi(x_i)|^2\right\rangle
\le Cm+CL^{-3}\langle N\rangle=Cm+o(1).
\]

For \(w_i=w(x_i)\), the triangle inequality and \(r_iw_i\le1\) imply
\[
\frac{w_i+w_j}{|x_i-x_j|}\ge w_iw_j.
\]
On good configurations, (3) supplies an exterior interaction of at least \(h_LW\). The pair estimate holds on every configuration, while the exceptional contribution to the first term is negligible by the weighted bound on \(E_L\). Thus
\[
P_\chi\ge h_Lm+\frac12(m^2-m)-o(1),
\]
where Jensen gives \(\langle W^2\rangle\ge m^2\) and \(\sum_iw_i^2\le W\).

Apply (2) with \(a=2\ell\). Since \(e^{-a}\int w=O(1)\), drop the nonnegative kinetic term and combine the upper and lower bounds on \(P_\chi\). For each fixed \(\varepsilon>0\), eventually
\[
\frac{m^2}{2}\le(\varepsilon\ell+C_1)m+C_2.
\]
The positive root is \(O(\varepsilon\ell+1)\), so \(\limsup m/\ell\le2\varepsilon\). The cutoff defining \(m\) does not depend on \(\varepsilon\); letting \(\varepsilon\downarrow0\) proves \(m=o(\ell)\).

## Matching the distance ranges

Inside radius one, (4) and Hardy give an expected potential \(O_\eta(L^{-2+\eta})\). For \(1\le r\le dL/2\), \(1/r\le Cw(x)\), so the contribution is \(o(\ell)\). For the remaining region, choose a continuous mask \(\xi\) which is zero for scaled distance at most \(d/4\) and one for scaled distance at least \(d/2\). Then
\[
\frac1\ell\sum_i\frac{\xi(r_i/(dL))}{r_i}
=\int_K g_L(u)\,d\nu_L(u),\qquad
g_L(u)=\frac{\xi(|u-b/L|/d)}{|u-b/L|}.
\]
Extend by zero at the center. Since \(b\) is fixed, \(g_L\) converges uniformly on \(K\) to \(g(u)=\xi(|u|/d)/|u|\). The expected mass of \(\nu_L\) is bounded, so replacing \(g_L\) by \(g\) costs \(o(1)\). Theorem A's concentration gives
\[
\left\langle\int g\,d\nu_L\right\rangle_t
\longrightarrow\int g\,d\nu_*=\frac2\beta.
\]
The mask discards only the first two distance ranges, already controlled. This proves the field limit in Theorem A without testing weak convergence against a singular function.

## Two points in the same system

Let \(D_L\) be the union of balls of radius \(L^{1/4}\) around fixed \(y,z\). Cover it by \(O(L^{3/4})\) unit balls whose centers lie in the range of (4). The expected count there is \(O_\eta(L^{-5/4+\eta})\). Near either singularity, use the unit-ball Hardy estimate; elsewhere in \(D_L\), use this count and the bounded inverse distance. Outside \(D_L\), the reverse triangle inequality gives
\[
\left|\frac1{|x-y|}-\frac1{|x-z|}\right|
\le C|y-z|\frac{L^{-1/4}}{|x-y|}.
\]
Its expected sum is \(O(L^{-1/4}\log L)\). Both errors vanish, proving \(\langle|F_y-F_z|\rangle_t\to0\).

## Proof of Theorem B

On each sector, the product-minus-precursor Hamiltonian is \(q(U(y)-F_y)\). The Gibbs variational principle, applied in the two endpoint states, gives
\[
q\bigl(\langle F_y\rangle_0-U(y)\bigr)
\le\Delta\Phi_L
\le q\bigl(\langle F_y\rangle_q-U(y)\bigr).
\]
The same chemical potential is used on both sides, so the particle-number term cancels in the operator difference; the separate mean counts need not agree. Divide by \(\log L\) and use Theorem A to obtain the first assertion. Comparing the two product states at \(y,z\) bounds
\[
\Delta\Phi_L(y)-\Delta\Phi_L(z)+q(U(y)-U(z))
\]
between expectations of \(q(F_y-F_z)\), which tend to zero in absolute mean. No differentiation of asymptotics or interchange of limits is used.

# Cooling while removing the walls

For either clamped system, let \(E_L(N)\) and \(E(N)\) be the box and vacuum spectral bottoms, including nuclear repulsion, and set
\[
b_L(\mu)=\min_N(E_L(N)-\mu N),\qquad
\Omega(\mu)=\inf_N(E(N)-\mu N).
\]

**Theorem C (a sufficient joint limit).** Let \(I\Subset(-\infty,0)\). If \(\beta=\beta_L\) and \(\beta_L/\log L\to\infty\), then
\[
\Phi_L(\beta_L,\mu)\longrightarrow\Omega(\mu)
\]
uniformly for \(\mu\in I\). On compact subsets of \(I\) avoiding vacuum crossings, the Gibbs electron count converges in probability and in every fixed moment to the unique vacuum count, uniformly in \(\mu\). Apply both statements separately to the precursor and product.

**Proof.** Write \(\delta=-\max I>0\). The vacuum stability estimate in [1, 4] gives, for every \(\eta>0\), \(E(N)\ge-\eta N-C_\eta\) for either fixed finite core. Zero extension gives the same lower bound for \(E_L(N)\). Choose \(\eta=\delta/2\). Since \(\mu\le-\delta\),
\[
E_L(N)-\mu N\ge\frac{\delta N}{2}-C_{\delta/2}.
\]
The vacuum sector gives a uniform upper bound on \(b_L(\mu)\), so there is a fixed \(M\) such that
\[
g_N=E_L(N)-\mu N-b_L(\mu)\ge\frac{\delta N}{4},\qquad N>M,
\]
uniformly for \(\mu\in I\) and all sufficiently large boxes. For each fixed count, compactly supported form trials and zero extension give \(E_L(N)\downarrow E(N)\). The same finite list therefore contains every minimizer of \(E_L(N)-\mu N\) and \(E(N)-\mu N\) throughout \(I\).

Fix \(\beta_0>0\). The sector estimate (1), with constants uniform on \(I\), gives
\[
Z_{L,N}(\beta_0,\mu)
:=\operatorname{Tr}_N e^{-\beta_0(H_{L,N}-\mu N)}
\le\frac{(CL^3)^N}{N!}e^{-cN(N-1)/L}.
\]
For \(\beta\ge\beta_0\), spectral splitting at \(g_N\) yields
\[
e^{\beta b_L}\Xi_L(\beta,\mu)
\le C\sum_{N\ge0}e^{-(\beta-\beta_0)g_N}Z_{L,N}(\beta_0,\mu),
\]
where \(C\) is uniform because \(b_L\) is bounded for \(\mu\in I\). The finitely many sectors \(N\le M\) contribute at most \(C'(1+L)^{3M}\). For \(N>M\), drop the additional Gaussian factor in (1) and use \(g_N\ge\delta N/4\). The resulting exponential series has argument \(CL^3e^{-c'(\beta-\beta_0)}\), which tends to zero when \(\beta_L/\log L\to\infty\), also after multiplication by any fixed polynomial in \(N\). Thus \(\beta_L^{-1}\log(e^{\beta_L b_L}\Xi_L)\to0\). The finite-list convergence implies \(b_L\to\Omega\) uniformly on \(I\), proving the grand-potential limit. On compact subsets avoiding vacuum crossings, the finite list has a uniform positive gap to each competing line; the same estimate gives convergence in probability and in every fixed moment of the count. \(\square\)

This is a sufficient condition, not an optimal crossover claim. For fixed \(L\), the same trace splitting gives
\[
0\le b_L-\Phi_L\le
\frac{\log\Xi_L(\beta_0,\mu)+\beta_0b_L}{\beta}
\]
uniformly on \(I\), proving the iterated cooling-first limit independently.

# What has a finite limit?

For \(\mu<0\), write \(S_{\mathrm{res}}=\Omega_--\Omega_+\). Theorems B and C distinguish the following protocols:

Table: Summary of the limiting protocols and insertion gains.

| Protocol | Limit of the gain |
|---|---|
| Cool first, then remove walls | \(S_{\mathrm{res}}(\mu)\), finite |
| Remove walls at fixed \(0<\beta<\infty\) | \(+\infty\), leading term \((2q/\beta)\log L\) |
| Cool with \(\beta_L/\log L\to\infty\) | \(S_{\mathrm{res}}(\mu)\), uniformly on \(I\) |
| Compare sites at the same \(q,\beta\) | \(q(U(z)-U(y))\) for site \(y\) minus site \(z\) |

The thermal selection rule is not a vacuum envelope. For a single proton added to empty space, the fixed-temperature gain grows even if \(\mu<-1/2\), when the vacuum product favors zero electrons. The mean count grows on the scale \(L\log L\), while its density per unit volume tends to zero. The fixed-count inequality \(F_y\ge N/(\sqrt3L)\) explains the sign but not the sharp coefficient. The long-range field of the dilute exterior population does not disappear with its mean density.

At any positive temperature the one-electron heat trace in all of space is infinite: translate a normalized smooth compactly supported orbital to infinitely many disjoint regions away from the nuclei. Its kinetic energy remains fixed and the attractions are nonpositive. Jensen's inequality in the spectral measure gives a common strictly positive lower bound on the diagonal heat-kernel matrix elements, so their sum diverges, also for fixed negative chemical potential. This is not the proof of Theorem B: two diverging sums could still have a finite ratio.

The logarithmic coefficient is insensitive to the fixed core and fixed \(\mu\). This does not justify differentiating the asymptotics to infer charge uptake. Exact finite-box derivatives, the sector comparison, and thermal rounding of crossings are given in Appendices D--E. Neither the crossover \(\beta_L\asymp\log L\) nor a neutralized, screened, or periodic thermodynamic limit follows from these results.

# Appendix A. Sector bounds and Gibbs states {.unnumbered}

Write
\[
V_t(x)=U(x)+\frac{t}{|x-y|},\qquad
Q=\sum_a Z_a+t,\qquad B_t=B+tU(y).
\]
Extending by zero and applying the three-dimensional Hardy inequality at each center gives, for normalized \(\psi\),
\[
\langle\psi,V_t(x_i)\psi\rangle
\le2Q\|\nabla_i\psi\|_2
\le\frac14\|\nabla_i\psi\|_2^2+4Q^2.
\]
The same argument with one coordinate fixed gives form continuity for pair terms. In the box, the diameter bound on pair distances yields
\[
H_{t,N}-\mu N
\ge\frac{T_N}{2}
+\frac{N(N-1)}{2\sqrt3L}
-(4Q^2+|\mu|)N+B_t.
\]
After min--max, the free trace on the antisymmetric space is bounded by the sum over strictly increasing lists of one-electron modes; dropping distinctness after symmetrization gives the factor \(1/N!\). Since
\[
\operatorname{Tr}e^{-\beta h}\le gL^3(2\pi\beta)^{-3/2},
\]
we obtain (1).

Writing \(\mathcal K_N=H_{t,N}-\mu N\) and \(Z_N(s)=\operatorname{Tr}_N e^{-s\mathcal K_N}\), the same estimate, at any \(s>0\), gives
\[
Z_N(s)\le\frac{(C_{s,L})^N}{N!}
\exp\left(-\frac{sN(N-1)}{2\sqrt3L}\right),\qquad
C_{s,L}=gL^3(\pi s)^{-3/2}e^{s(4Q^2+|\mu|)}.
\]
The positive nuclear constant \(B_t\) was dropped in this upper bound. The quadratic decay in \(N\) implies summability after multiplication by any fixed power of \(N\). For energy moments, on \(k\ge0\) absorb \((1+k)^p\) into \(e^{-sk/2}\); on \(k<0\), the form lower bound forces \(N\) to lie in a finite set, and each such sector has only finitely many negative eigenvalues. Hence, for every \(p\ge0\) and \(s>0\),
\[
\sum_{N,r}e^{-s k_{Nr}}(1+N+|k_{Nr}|)^p<\infty.
\]

For \(\psi\in D(T_N)\), summing Hardy's inequality over the finitely many nuclear terms and the \(N(N-1)/2\) pair terms gives
\[
\|V_{t,N}\psi\|_2+\|W_N\psi\|_2
\le C(1+N)^2\|T_N^{1/2}\psi\|_2,\qquad
V_{t,N}=\sum_iV_t(x_i),\quad W_N=\sum_{i<j}|x_i-x_j|^{-1}.
\]
The constant depends on the fixed core and insertion charge, not on \(N\). The form bound yields \(\mathcal K_N\ge T_N/2-C(1+N)\); thus a normalized eigenvector \(\Psi_r\) satisfies \(\|T_N^{1/2}\Psi_r\|_2^2\le C(1+N+|k_{Nr}|)\). The eigenvalue equation and the preceding Coulomb multiplication estimate then give \(\|T_N\Psi_r\|_2+\|G_r\|_2\le C(1+N+|k_{Nr}|)^{5/2}\). This is the polynomial bound used in Section 5.

At fixed \(L\), the direct-sum grand Hamiltonian is bounded below and its heat trace is finite at every positive inverse temperature. The form estimate controls kinetic expectation, Hardy controls attractions, and the energy identity then controls repulsion. For \(\tau=e^{-\beta\mathcal K}/\Xi\), the entropy
\[
-\operatorname{Tr}\tau\log\tau=\beta\langle\mathcal K\rangle+\log\Xi
\]
is finite. Testing another system in the same box with this state is legitimate by the same bounds.

If \(\tau_i\) is the Gibbs state of \(\mathcal K_i\), the variational inequality is
\[
\Phi_j\le\Phi_i+\operatorname{Tr}\tau_i(\mathcal K_j-\mathcal K_i).
\]
It follows from nonnegativity of relative entropy, or from evaluating the Gibbs functional of \(j\) on \(\tau_i\). The trace is a form expectation. Constant nuclear repulsions retain their actual signs, including in the vacuum sector.

# Appendix B. Position restrictions and paths {.unnumbered}

For a permutation-invariant measurable event \(A\) on positions, its unnormalized weight is a positive restricted diagonal trace. In a fixed sector expand the fermionic projection in the distinguishable-particle space. The free kernel is
\[
p_u(x,z)=(2\pi u)^{-3/2}\exp\left(-\frac{|x-z|^2}{2u}\right).
\]
Dropping permutation signs and the wall killing gives an upper bound by
\[
\frac{e^{\beta(\mu N-B_t)}}{N!}
\sum_{\sigma\in S_N}g^{c(\sigma)}
\int_A\left(\prod_i p_\beta(x_i,x_{\sigma(i)})\right)
\mathbb E_{X,\sigma X}[\mathcal W]\,dX,
\]
where \(c(\sigma)\) counts cycles and the bridge factor is
\[
\mathcal W=\mathbf1_{\mathrm{survival}}
\exp\left\{\int_0^\beta
\left(\sum_iV_t(B_i(u))-\sum_{i<j}|B_i(u)-B_j(u)|^{-1}\right)du\right\}.
\]
The indicator is at the initial positions, not at a path-averaged density.

At time \(u\) in a bridge of duration \(h\), the covariance is \(vI\), with \(v=u(h-u)/h\). Uniformly over its mean, the expected inverse distance to a fixed point is at most \(Cv^{-1/2}\): use the maximal Gaussian density inside radius \(\sqrt v\) and the inverse-radius bound outside. Therefore
\[
\sup_{x,z}\mathbb E_{h}^{x,z}\int_0^h\lambda V_t(B(u))\,du
\le C\lambda Q\sqrt h.
\]
Choose \(h_0\) so the right side is below a number \(\rho<1\) for all \(h\le h_0\). The ordered \(k\)-fold integral in the exponential series is at most \(\rho^k\), by conditioning successively at the marked times. Subdivide \(\beta\) into intervals of length at most \(h_0\); this gives a uniform endpoint bound on the exponential moment. The same argument applies at twice the attraction strength.

These estimates justify Feynman--Kac by truncating the singular potentials first. Relative bridges have finite integrated pair singularities almost surely. At fixed \(N,L\), the attractive exponential dominates, so the truncated kernels converge by dominated convergence; equivalently use the standard Kato-class formula [3]. Form-norm convergence of truncated Coulomb terms follows from Hardy's inequality.

# Appendix C. Exponential accuracy in box scale {.unnumbered}

Here \(\ell=\log L\), \(s=L\ell^2\), and \(N\le A_0L\ell\). The good path event requires each bridge to stay within \(\delta L\) of its own starting point. If the endpoints of a bridge are separated by at least \(\delta L/2\), its kernel is at most \(C e^{-c\delta^2L^2}p_{2\beta}\). Otherwise a traveling path has a centered fluctuation of at least \(\delta L/2\). The centered bridge \(W_u-(u/\beta)W_\beta\) has a Gaussian maximum tail \(Ce^{-c\delta^2L^2}\). Cauchy--Schwarz and Appendix B preserve such a bound with a smaller positive \(c\); drop repulsion on these bad-path terms.

Let \(B_N(2\beta)\) be the free unsigned permutation coefficient at time \(2\beta\), including the factor \(1/N!\) and the spin weight \(g^{c(\sigma)}\). For each permutation, the union bound over its \(N\) bridges gives the factor \(N\). Summing the resulting doubled-time kernels over all permutations with their original spin weights and \(1/N!\) therefore bounds the bad-path part of the \(N\)-sector trace by
\[
Z_{N,\mathrm{bad}}
\le C N e^{-c\delta^2L^2}e^{CN}B_N(2\beta).
\tag{C1}
\]
The factor \(e^{CN}\) includes the chemical-potential and one-body attraction bounds; the latter also holds at doubled strength by Appendix B. This estimate sums over permutations before estimating the sectors, rather than multiplying a one-path bound by an uncontrolled number of permutations.

The cycle expansion gives, for \(0<z\le1/2\),
\[
\sum_Nz^NB_N(2\beta)
\le\exp\left(\sum_{k\ge1}\frac{z^kb_k}{k}\right)
\le\exp(CL^3z),
\qquad b_k=gL^3(4\pi k\beta)^{-3/2}.
\tag{C2}
\]
Thus \(B_N(2\beta)\le \exp(2N\ell+CL)\) on taking \(z=L^{-2}\). Summing (C1) over \(N\le A_0L\ell\) costs at most
\[
\exp\left(-c\delta^2L^2+2A_0s+o(s)\right),
\]
which is superexponentially small at speed \(s\), since \(s=o(L^2)\). The sectors \(N>A_0L\ell\) are controlled separately by the count tail (1).

On good paths the truncated kernel has Lipschitz constant \(O(M^2)\), so
\[
\sum_{i<j}|x_i-x_j|^{-1}
\ge\frac{s}{2}D_M(\nu_L)-\frac{MN}{2L}
-CM^2\delta\,\frac{N^2}{L}.
\]
The last error divided by \(s\) is \(O(M^2\delta A_0^2)\). The diagonal correction \(MN/(2L)\), divided by \(s\), tends to zero as \(L\to\infty\) for each fixed \(M\). Accordingly, take \(L\to\infty\), then \(\delta\downarrow0\) with \(M\) fixed, and only then \(M\to\infty\). This order both removes the displacement error and allows monotone convergence of the truncated Coulomb energies.

# Appendix D. The finite-temperature sector comparison {.unnumbered}

For a fixed box, label precursor and product by \(-\) and \(+\). Define canonical free energies and count laws by
\[
F_{\pm,N}=-\beta^{-1}\log\operatorname{Tr}_N e^{-\beta H_{\pm,N}},
\qquad
p_{\pm,N}=e^{-\beta(F_{\pm,N}-\mu N-\Phi_\pm)}.
\]
Let \(G_N=F_{-,N}-F_{+,N}\). Direct substitution gives
\[
\Delta\Phi_L
=\beta^{-1}\log\mathbb E_-\!e^{\beta G_N}
=-\beta^{-1}\log\mathbb E_+\!e^{-\beta G_N}.
\]
Consequently,
\[
\mathbb E_-G_N\le\Delta\Phi_L\le\mathbb E_+G_N.
\]
The exact slacks are \(\beta^{-1}D(p_-\|p_+)\) and \(\beta^{-1}D(p_+\|p_-)\), respectively, where \(D(p\|r)=\sum_Np_N\log(p_N/r_N)\). These sums converge: at fixed box, separated subcube trial determinants give polynomial upper bounds on canonical energies; Appendix A gives lower bounds and Gaussian count tails. This is an averaged comparison, not a bound by the gain at the mean count.

Appendix A permits differentiation of the positive series on compact real \(\mu\)-intervals, including polynomial weights. Thus
\[
\partial_\mu\Delta\Phi_L=\mathbb E_+N-\mathbb E_-N,\qquad
\partial_\mu^2\Delta\Phi_L
=\beta(\operatorname{Var}_+N-\operatorname{Var}_-N).
\]
Each mean count is increasing, but the gain need not be concave. The selected mean net charge changes by \(q-\partial_\mu\Delta\Phi_L\). At fixed \(\mu\),
\[
\partial_\beta(\beta\Delta\Phi_L)
=\langle H_--\mu N\rangle_--\langle H_+-\mu N\rangle_+.
\]
This follows directly from the heat trace, using Appendix A at half the inverse temperature.

The grand state is the orthogonal sum of normalized canonical states \(\tau_N\) with probabilities \(p_N\). Its entropy decomposes as
\[
S(\tau)=-\sum_Np_N\log p_N+\sum_Np_NS(\tau_N).
\]
Both terms are finite. Replacing canonical free energies by ground-state energies at positive temperature is an additional approximation, not an identity.

# Appendix E. Rounding a charge switch {.unnumbered}

In a fixed box, suppose the minimum at \(\mu_0\) is attained by a finite set \(A\) of counts with ground multiplicities \(d_n\) and common grand energy \(b\). Let \(\Delta>0\) be the gap to the next distinct grand energy. If \(\mu=\mu_0+u/\beta\) and \(|u|\le M\), then
\[
\Xi(\beta,\mu)
=e^{-\beta b}\left(\sum_{n\in A}d_ne^{un}
+O_M(e^{-\beta\Delta/2})\right).
\]
For a nonminimal level \(k\), use
\[
e^{-\beta(k-b)+uN}
\le e^{-\beta\Delta/2}e^{-\beta_0(k-b)+MN}
\]
for \(\beta\ge2\beta_0\). The last factor is summable by Appendix A, also with polynomial weights. The count law therefore converges uniformly on this window to weights proportional to \(d_ne^{un}\). For a tie \(n_1<n_2\), the limiting probability of the larger count is
\[
p_2(u)=\frac1{1+(d_1/d_2)e^{-(n_2-n_1)u}},
\]
with midpoint at \(u=\log(d_1/d_2)/(n_2-n_1)\). This is a fixed-box crossover, not an estimate uniform in box size.

## E.1 An exact four-sector example {.unnumbered}

Take one level per count \(N=0,1,2,3\), with precursor energies \((0,-1,-1.25,-1.35)\) and product energies \((0,-1.50,-2.20,-2.40)\) hartrees. At \(\mu=-0.50\), the two minimum grand energies are \(-0.50\) and \(-1.20\) Ha. Factoring them out gives
\[
\Delta\Phi
=0.70+\beta^{-1}\log
\frac{1+e^{-0.20\beta}+e^{-0.30\beta}+e^{-1.20\beta}}
{1+e^{-0.25\beta}+e^{-0.50\beta}+e^{-0.65\beta}}.
\]
This tends to \(0.70\) Ha. At the product crossing \(\mu_0=-0.70\), counts 1 and 2 tie and the precursor count is 1; the limiting uptake slope in the scaled window is \(1/(1+e^{-u})\). This finite example uses no Coulomb spectral computation and does not test the asymptotic theorems.

![Finite four-sector example; \(\beta\) is in inverse hartrees. The dashed zero-temperature curve is defined only away from switches. Lines connecting jumps are guides.](figure1.png)

# Appendix F. Scope of the cancellation {.unnumbered}

## F.1 Equal-total-charge generalization {.unnumbered}

Consider two finite clamped cores \(A,B\), with potentials \(U_A,U_B\), nuclear constants \(B_A,B_B\), and total charges \(Q_A,Q_B\). For a fixed point \(b\), let \(F_b=\sum_i|x_i-b|^{-1}\). Theorem A and the two-point estimate imply, in either endpoint Gibbs state,
\[
\left\langle\left|
\sum_i(U_B(x_i)-U_A(x_i))-(Q_B-Q_A)F_b
\right|\right\rangle\longrightarrow0.
\]
Indeed, expand the far-field difference about \(F_b\), use the triangle inequality, and apply the two-point estimate to the finitely many core sites. The grand-canonical variational comparison then gives
\[
\Phi_A-\Phi_B=B_A-B_B+o(1),\qquad Q_A=Q_B,
\]
while for unequal total charges,
\[
\frac{\Phi_A-\Phi_B}{\log L}\longrightarrow\frac{2(Q_B-Q_A)}{\beta}.
\]
A matched reference of the same total charge removes the leading electronic difference. It is not equivalent to subtracting the leading logarithm for a single isolated insertion; a smaller divergent remainder is not excluded.

## F.2 Neutral ensembles and matched references {.unnumbered}

At fixed temperature, \(\langle N\rangle\asymp L\log L\), not a fixed count and not a positive density. The nuclear charge here is \(O(1)\). An \(O(L^3)\) background, a constraint tying electron number to nuclear charge, or a screened kernel changes the variational balance. No conclusion about divergence or finiteness in those modified models follows.

For example, a core of two unit charges at separation \(r\) and a single center of charge two have equal total charge. The limiting grand-potential difference is \(1/r\) for each fixed \(r>0\), using the nuclear repulsion of the two-center system. This statement is not uniform as \(r\downarrow0\). Likewise, site comparisons do not apply when the site separation grows with the box.

# Data and methods {.unnumbered}

All results are analytic. The finite four-sector example in Appendix E uses only the energies listed there. For each sign and count, set \(a_N=E(N)-\mu N\) and \(a_*=\min_Na_N\); the grand potential is \(a_*-\beta^{-1}\log\sum_Ne^{-\beta(a_N-a_*)}\), and the mean count uses the same normalized weights. No experimental data are used.

# Data availability {.unnumbered}

No new data were generated or analyzed in this theoretical study. The illustrative finite-sector example is specified in Appendix E.

# Conflict of interest {.unnumbered}

The author declares no conflict of interest.

# References {.unnumbered}

1. A. Villar García, “Coulomb insertion at a prescribed electron chemical potential,” *Journal of Mathematical Physics*, manuscript no. JMP26-AR-03796 (under review).
2. N. S. Landkof, *Foundations of Modern Potential Theory*, Grundlehren der mathematischen Wissenschaften 180, Springer, Berlin (1972).
3. B. Simon, *Functional Integration and Quantum Physics*, 2nd ed., AMS Chelsea Publishing, Providence, RI (2005).
4. E. H. Lieb and R. Seiringer, *The Stability of Matter in Quantum Mechanics*, Cambridge University Press, Cambridge (2009).
5. E. H. Lieb and J. L. Lebowitz, “The constitution of matter: Existence of thermodynamics for systems composed of electrons and nuclei,” *Advances in Mathematics* **9** (1972), 316--398. doi:10.1016/0001-8708(72)90023-0.
6. C. Hainzl, M. Lewin, and J. P. Solovej, “The thermodynamic limit of quantum Coulomb systems. Part II. Applications,” *Advances in Mathematics* **221** (2009), 488--546. doi:10.1016/j.aim.2008.12.011.
7. D. Chafaï, N. Gozlan, and P.-A. Zitt, “First-order global asymptotics for confined particles with singular pair repulsion,” *Annals of Applied Probability* **24** (2014), 2371--2413. doi:10.1214/13-AAP980.

