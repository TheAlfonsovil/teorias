# Supplementary Material: The Charge-Two Insertion Problem

**The Charge-Two Insertion Problem: Short-range stability and particle restoration in hydrogen**
Alfonso Villar García

This supplement accompanies the manuscript. It develops the signed endpoint comparison and proves the localized virial identity (S6) on minimizing sequences. The bound (9) in the manuscript remains open. Equations (S1)–(S3), exploratory comparisons, and numerical diagnostics are in the Auxiliary Supplementary Material.

## S.1 Exact bookkeeping by deleting two electrons

Let \(\Psi\) be any normalized form-domain state of the augmented system with \(N=M+2\) antisymmetric electrons, \(M\) mobile protons, and the fixed \(+2\) source. Denote by \(T_e\) the total electronic kinetic energy, by \(V_{ep}\le0\) the electron–proton interaction, by \(V_{ee}\ge0\) the electron repulsion, and by \(V_{sp}\ge0\), \(V_{se}\le0\) the source–proton and source–electron interactions. All symbols in this paragraph mean expectations in \(\Psi\). Let \(\Gamma_M\) be the normalized joint marginal on the proton variables and any \(M\) of the \(N\) electron variables, obtained by tracing out two electrons. Antisymmetry makes the choice of labels immaterial. The marginal is admissible for the neutral hydrogen Hamiltonian \(H_{\rm neutral}\) with bottom \(A_M\), not for the precursor bottom \(D_M\), which has \(M+2\) electrons. Its exact energy is
$$\operatorname{Tr}(H_{\rm neutral}\Gamma_M)=T_p+V_{pp}+\frac{M}{N}(T_e+V_{ep})+\frac{M(M-1)}{N(N-1)}V_{ee}.$$
The factors are inclusion probabilities: a specified electron survives with probability \(M/N\), and a specified pair survives with probability \(M(M-1)/(N(N-1))\). Since \(D_M\le A_M\le\operatorname{Tr}(H_{\rm neutral}\Gamma_M)\) (the first inequality follows by sending two electrons to infinity), direct subtraction of the augmented energy \(\mathcal E_\Psi\) gives the deletion-budget bound
$$D_M-\mathcal E_\Psi\le-\frac{2}{N}(T_e+V_{ep})-\frac{4N-6}{N(N-1)}V_{ee}-V_{sp}-V_{se}.\tag{S4}$$
Here \(1-M/N=2/N\) and \(1-M(M-1)/(N(N-1))=(4N-6)/(N(N-1))\). No product-state or mean-field approximation is used; in particular, \(V_{ep}\) is computed from the joint electron–proton pair density.

Writing \(\mathcal A_{ep}=-V_{ep}\) and \(\mathcal A_{se}=-V_{se}=2\sum_{i=1}^{N}\langle |x_i|^{-1}\rangle_\Psi\), the signs \(T_e,V_{ee},V_{sp}\ge0\) yield the simpler but weaker estimate
$$D_M-\mathcal E_\Psi\le \mathcal A_{se}+\frac{2}{N}\mathcal A_{ep}.\tag{S5}$$
This identifies what a term-by-term proof must actually control. The \(2/N\) factor makes an extensive bound \(\mathcal A_{ep}=O(N)\) sufficient for the electron–proton correction, but such an absolute-attraction estimate must be proved; stability of the signed total potential alone is not that estimate. The source attraction splits at any fixed radius into
\[
\mathcal A_{se}=2\sum_i\left\langle \frac{\mathbf 1_{\{|x_i|\le R\}}}{|x_i|}\right\rangle_\Psi+2\sum_i\left\langle \frac{\mathbf 1_{\{|x_i|>R\}}}{|x_i|}\right\rangle_\Psi .
\]
The second term cannot be bounded uniformly by replacing each \(1/|x_i|\) with \(1/R\), since that gives \(2N/R\). The signed comparison below avoids this loss.

### The signed source field and the scope of the deletion comparison

Let \(V_s=V_{sp}+V_{se}\), and let \(\Psi\) have energy excess \(\varepsilon\le1\) above \(B_M\). Write \(u_r=v*|\phi_r|^2\) for a smooth normalized radial proton packet of radius \(r\) at the source and \(w_r=v-u_r\ge0\), supported in \(B_r\). Use the fixed-source proton gain bound \(G\le C\) proved in the main text, not a mobile-source bound with a mass-dependent constant. The trial adding this packet independently to \(\Psi\) gives
$$
\left\langle\sum_i u_r(x_i)-\sum_j u_r(R_j)\right\rangle_\Psi
\le G+\varepsilon+\frac{\|\nabla\phi_r\|_2^2}{2m_p}+2u_r(0).
$$
The point field differs from this smeared field by the **signed** compact contribution \(2\langle\sum_i w_r(x_i)-\sum_j w_r(R_j)\rangle_\Psi\) in \(-V_s\). In particular the proton correction has the favorable sign and needs no local count estimate. Newton's theorem makes the equality with the point kernel exact outside \(B_r\); no separate estimate on the unsigned electronic tail is used. Thus
$$
-V_s\le C_r+2\varepsilon+2\left\langle\sum_i w_r(x_i)-\sum_j w_r(R_j)\right\rangle_\Psi.
$$
For a cutoff \(\chi_r=1\) on \(B_r\), Hardy's inequality bounds the last term above by \(16r K_{\chi_r,e}\), with \(K_{\chi_r,e}=\tfrac12\sum_i\|\nabla_i(\chi_r(x_i)\Psi)\|_2^2\). Localized Lieb–Thirring instead bounds it above by \(C\|w_r\|_{5/2}K_{\chi_r,e}^{3/5}\). These bounds are uniform in \(M\) at fixed \(r\), but \(C_r\) grows as \(r\) decreases. They test the signed field for the central source, not the permanent field of an arbitrary correlated exterior sector.

There is a direct comparison that keeps all the mobile particles: the same \(\Psi\) is admissible when only the source is deleted. Hence \(D_M-\mathcal E_\Psi\le -V_s\), with no repulsion comparison required. To see whether the two-electron deletion improves this test, let
$$
R_2=-\frac2N(T_e+V_{ep})-\frac{4N-6}{N(N-1)}V_{ee},
\qquad
d_e=-\frac{T_e+2V_{ee}+V_{ep}+V_{se}}N .
$$
The complete right-hand side of (S4) is \(R_2-V_s\), and exact algebra gives the two representations
$$
\begin{aligned}
R_2
&=\frac2N\left(T_p+V_{pp}-\frac{N-2}{N-1}V_{ee}+V_s-\mathcal E_\Psi\right)\\
&=2d_e+\frac{2V_{ee}}{N(N-1)}+\frac2N V_{se}.
\end{aligned}
$$
In the first line, (8) and stability give \(T_p=O(N)\) and \(|\mathcal E_\Psi|=O(N)\). They also give \(V_{sp}\le2\langle S_{\rm nn}\rangle_\Psi=O(N)\), while \(-V_{se}=2\sum_i\langle |x_i|^{-1}\rangle_\Psi\le C(T_e+N)=O(N)\) by Hardy and Cauchy–Schwarz. Consequently an extensive upper bound on \(V_{pp}-\frac{N-2}{N-1}V_{ee}\) would control \(R_2\), but would not itself bound \(-V_s\).

More decisively, deleting only a single electron (retaining the source) gives \(d_e\ge-\varepsilon\): the reduced trial has energy \(\mathcal E_\Psi+d_e\), and the reduced spectral bottom is no lower than \(B_M\) by separation. The second representation and \(V_{ee}\ge0\) therefore give \(R_2\ge-C-2\varepsilon\), with \(C\) independent of \(M\). The two-electron deletion bound can improve the direct source-deletion right-hand side by **at most a uniform additive constant** on near-minimizers. It cannot cancel a growing signed source field. This conclusion concerns the two variational upper bounds, not the actual insertion gain. The remaining task on this route is to control the compact signed electron-minus-proton moment (or obtain a different comparison); the repulsion difference is not a second necessary estimate.

### A localized virial identity for the compact correction

Put \(C_r[\Psi]=\langle W_r\rangle_\Psi\), where \(W_r=-\sum_a z_a w_r(x_a)\) and the index \(a\) runs over the mobile particles. The softened probe and \(C_r\) are distinct observables. Indeed, on \((0,r)\), the bounded function \(u_r^{\rm soft}=v*|\phi_r|^2\) is nonconstant and \(1/s\) is not in the span of \(1,u_r^{\rm soft}(s)\), since it diverges at zero. There are therefore three radii in \((0,r)\) at which the three evaluation vectors are linearly independent. Choose signed coefficients on the corresponding normalized spherical measures to annihilate \(1,u_r^{\rm soft}\), but not \(1/s\). Scaling this signed measure makes its \(w_r\)-moment arbitrarily positive while keeping the total charge and probe moment zero. This is a statement about signed measures, not about near-minimizing Coulomb states.

Define the mobile deformation field \(b(x)=-|x|w_r(x)x\), with value zero at the origin. It is supported in \(\overline B_r\). For a normalized trial \(\Psi\) let
$$
\begin{aligned}
\mathcal P_b &= -\left\langle\sum_{a<c} z_a z_c
\frac{(b(x_a)-b(x_c))\cdot(x_a-x_c)}{|x_a-x_c|^3}\right\rangle_\Psi,\\
\mathcal T_b &= \sum_a m_a^{-1}\operatorname{Re}\langle\nabla_a\Psi,Db(x_a)\nabla_a\Psi\rangle,\qquad
\mathcal J_b = \sum_a (4m_a)^{-1}\langle\Delta\operatorname{div}b(x_a)\rangle_\Psi .
\end{aligned}
$$
For each fixed system and every normalized minimizing sequence \((\Psi_n)\),
$$2C_r[\Psi_n]=\mathcal P_b-\mathcal T_b+\mathcal J_b+o(1).\tag{S6}$$
The values on the right are taken on \(\Psi_n\); the error need not be uniform in system size before taking the minimizing limit. The \(\mathcal J_b\) term comes from the Jacobian in the normalized transport and cannot be omitted.

First take a smooth compactly supported field \(b_0\), with flow \(\Phi_t\). Transport all mobile coordinates by the same flow and multiply the transported wavefunction by the inverse square root of the product Jacobian, leaving spins unchanged. This is unitary and preserves electronic antisymmetry. To compute the kinetic derivative, write \(j_t(x)=\det D\Phi_t(x)\). In the original coordinates the contribution of particle \(a\) is
\[
\frac{1}{2m_a}\int\left|D\Phi_t(x_a)^{-\mathsf T}
\left(\nabla_a\Psi-\tfrac12\Psi\nabla_a\log j_t(x_a)\right)\right|^2\,dX,
\]
with a sum over spin understood. The Jacobian in the integration measure cancels the squared transport normalization. The derivatives at zero of \(D\Phi_t^{-\mathsf T}\) and \(\log j_t\) are \(-Db_0^{\mathsf T}\) and \(\operatorname{div}b_0\), respectively. The real kinetic pairing is unchanged by transposing the real matrix \(Db_0\). This gives \(-\mathcal T_{b_0}\) and the cross term \(-\sum_a(2m_a)^{-1}\operatorname{Re}\langle\nabla_a\Psi,\Psi\nabla_a\operatorname{div}b_0\rangle\), which integrates by parts to \(+\mathcal J_{b_0}\). Mobile pair terms give \(\mathcal P_{b_0}\) by differentiating the inverse distance. The source derivative along \(b\) is \(\sum_a 2z_aw_r(x_a)=-2W_r\).

For fixed composition the minimizing sequence is bounded in the kinetic form by infinitesimal Coulomb form boundedness. For smooth \(b_0\) with \(b_0(0)=0\), the energy after transport has a Taylor remainder \(O(t^2)\) uniformly on this sequence: the kinetic coefficients and their first two time derivatives are bounded near \(t=0\), and the first two time derivatives of each transported Coulomb kernel are bounded by a constant times its original inverse distance. The latter follows from the bi-Lipschitz flow and the Lipschitz bounds on its velocity and acceleration, including comparison with the stationary origin. Applying the variational inequality for both signs of \(t\) shows that the first derivative tends to zero (one may take \(|t|\) of order the square root of the energy excess). No eigenvector or gap is needed.

To pass to \(b\), use the smooth fields \(b_\delta(x)=\big[-1+\eta(|x|/\delta)|x|u_r^{\rm soft}(x)\big]x\), where \(\eta\) is smooth, zero below 1 and one above 2, and \(2\delta<r\). They equal \(-x\) on \(B_\delta\) and coincide with \(b\) outside \(B_{2\delta}\). Since \(u_r^{\rm soft}\) is smooth and radial, \(\|D(b_\delta-b)\|_\infty=O_r(\delta)\) and \(|\Delta\operatorname{div}(b_\delta-b)|\le C_r|x|^{-1}\mathbf1_{B_{2\delta}}\) off zero. The latter bound follows by differentiating the radial correction, which is \(O_r(|x|^2)\) with derivatives of order \(j\le3\) bounded by \(C_r|x|^{2-j}\); derivatives of the cutoff are confined to \(\delta\le |x|\le2\delta\). There is no distributional point term, since the second derivatives are bounded and the boundary area tends to zero.

The kinetic and Coulomb first-derivative errors are bounded by \(O_r(\delta)\) times, respectively, the kinetic energy and the sum of absolute Coulomb expectations. For the source term use \(b_\delta(0)-b(0)=0\) in the same Lipschitz estimate as for pairs. The Jacobian error is bounded by \(C_r\delta T\), using \(\mathbf1_{B_{2\delta}}/|x|\le 2\delta/|x|^2\) and the one-coordinate Hardy inequality, with the masses already included in \(\mathcal J_b\). All these bounds are uniform along the fixed-system sequence. First take the minimizing limit with \(\delta\) fixed, for which the derivative along \(b_\delta\) tends to zero, and then send \(\delta\downarrow0\). This proves (S6).

The identity gives an equivalent upper-bound target **for the compact moment along these sequences**, not a necessary condition for the insertion bound. In particular, \(\mathcal P_b\) still contains interactions with arbitrarily distant particles; short-range stability is a lower bound on an energy, not an upper bound on its directional derivative. The Jacobian term satisfies \(|\mathcal J_b|\le C_r\langle\sum_a m_a^{-1}\mathbf1_{B_r}(x_a)/|x_a|\rangle_\Psi\). One can also use a smooth field \(b_0=-x\) on \(B_r\), supported in \(B_{2r}\). Then
$$2C_r[\Psi_n]=\mathcal P_{b_0}-\mathcal T_{b_0}+O_r(\langle n_{2r}\rangle_{\Psi_n})+o(1),\qquad n_{2r}=\sum_a\mathbf1_{B_{2r}}(x_a).$$
Indeed, the Jacobian term is bounded and supported in the collar, and the discrepancy between the source derivative and \(-2W_r\) is a bounded multiplication kernel supported in \(B_{2r}\). This version makes clear that the singular Jacobian is not the main obstacle.

For example, \(Db=-I+O_r(|x|)\) near zero. Place \(M\) labeled protons in copies of one fixed smooth packet in a sufficiently small ball there, and place all \(M+2\) electrons in disjoint unit-size orbitals at distances at least \(M^2\) from the origin (and outside the support of \(b\)), taking their determinant. The proton–proton stress is positive and bounded below by \(c_r M(M-1)\), since \(-(b(x)-b(y))\cdot(x-y)\ge |x-y|^2/2\) on the small ball. The mixed stress costs at most \(C_r M(M+2)/M^4\); the electronic stress vanishes and all kinetic, Jacobian and count terms are at most linear. Thus a kinetic-plus-linear-count upper estimate for the stress on arbitrary trials cannot prove (S6)'s desired bound. These trials are not near-minimizers; the estimate must exploit energy minimization, not just the form domain.
