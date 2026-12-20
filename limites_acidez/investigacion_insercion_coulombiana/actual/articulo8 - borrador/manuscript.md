# Local field coercivity and sharp-charge obstructions for charge-two insertion

## Abstract

We study the local field estimates needed to bound the relaxed insertion gain of a charge-two nucleus in mobile hydrogen. For confined electrons, the source subsystem pays for a regularized Coulomb field and a fixed fraction of electronic kinetic energy uniformly in local occupation. In contrast, an explicit thin-shell trial of cost \(O(n^{9/5})\) rules out a universal quadratic penalty for sharp charge sectors. An empty-cavity estimate bounds the interaction of a separated neutral core by the exterior field in an annulus. Without a separation hypothesis, a pointwise splitting using the nearest proton controls the capped part of the source attraction by electron repulsion and source–proton repulsion, leaving a Coulomb tail of effective charge one and an indirect-energy error. A source-relative radial criterion identifies a separate sufficient pair of bounds. Neither route proves uniform insertion for the mobile Coulomb system.

## 1. Model and the insertion observable

In atomic units let \(M\) labeled mobile protons, \(N=M+2\) antisymmetric spin-\(\tfrac12\) electrons, and a mobile charge-two source of mass \(m>0\) have coordinates \(R_j,x_i,y\), respectively. Let \(D_M\) be the spectral bottom before inserting the source and \(B_M(m)\) after insertion. The gain \(S_2=D_M-B_M(m)\) is nonnegative by separation. No bottom is assumed to be an eigenvalue. Where the source is held fixed we place it at the origin and say so explicitly.

In the mobile problem put \(U=\sum_j|R_j-y|^{-1}-\sum_i|x_i-y|^{-1}\). The product Hamiltonian is the precursor form plus the source kinetic form and \(2U\). For a normalized form-domain state define \(\delta_-(\Psi)=\langle H_-\rangle_\Psi-D_M\ge0\). The variational principle gives the exact identity
\[
S_2=\sup_{\|\Psi\|=1}
\left\{-\delta_-(\Psi)-\langle T_y\rangle_\Psi-2\langle U\rangle_\Psi\right\}.
\tag{0}
\]
Thus a uniform lower bound on \(\langle U\rangle_\Psi\) for a sequence of product \(\varepsilon\)-minimizers is sufficient, but not necessary: the excess precursor energy can also pay for a negative insertion interaction. For \(M\ge1\) the former route is the screening condition previously labeled (186), \(M\langle U\rangle_\Psi\ge-C_m(M+2)\), up to a change in the constant. The established global comparison \(S_2=O((M+1)^{6/11})\) is due to Article 2 and does not provide this local control.

## 2. Occupation-uniform coercivity for a confined source subsystem

Use the Coulomb bilinear form \(\mathcal D(f,g)=\iint |x-z|^{-1}\,df(x)\,dg(z)\) and write \(\|f\|_C^2=\mathcal D(f,f)\) where finite. Take a nonnegative smooth radial unit-mass profile \(\sigma_h\) of compact support. Put \(v(x)=|x|^{-1}\), \(K_h=v*\sigma_h*\sigma_h\), and \(\omega_h=v-K_h\). Newton's theorem gives \(0\le K_h\le v\) and \(\omega_h=0\) outside the support radius of \(\sigma_h*\sigma_h\), so \(\omega_h\in L^{5/2}\).

**Theorem 1.** For a fixed source of charge \(Z>0\) and \(k\) electrons in the Dirichlet form domain of \(B_{2R}\), let
\[
H_Z^{(k)}=T_k+\sum_{i<j}v(x_i-x_j)-Z\sum_i v(x_i),\qquad
X_{Z,k}=\bigl\|\sigma_h*(Z\delta_0-\textstyle\sum_i\delta_{x_i})\bigr\|_C^2.
\]
There exists \(C_{Z,R,h}\) independent of \(k\) such that, as forms,
\[
H_Z^{(k)}\ge\tfrac12 X_{Z,k}+\tfrac14 T_k-C_{Z,R,h}.
\tag{1}
\]

*Proof.* Expanding the smeared field gives
\[
H_Z^{(k)}-\tfrac12 X_{Z,k}
=T_k+\sum_{i<j}\omega_h(x_i-x_j)-Z\sum_i\omega_h(x_i)
-\tfrac12(Z^2+k)K_h(0).
\]
The pair correction is nonnegative. For a normalized state, Hölder and Lieb–Thirring bound \(Z\langle\sum_i\omega_h(x_i)\rangle\) by \(C_{Z,h}\langle T_k\rangle^{3/5}\le\tfrac14\langle T_k\rangle+C'_{Z,h}\). Since the density is supported in \(B_{2R}\) and has integral \(k\), the same kinetic inequality gives \(\langle T_k\rangle\ge c_R k^{5/3}\). Thus \(\tfrac12\langle T_k\rangle-\tfrac12kK_h(0)\) is bounded below independently of \(k\). Subtracting these costs leaves (1). For unnormalized states the constant multiplies the squared norm. \(\square\)

In an electronic localization with \(\chi^2+\eta^2=1\) and \(\chi\) compactly supported in \(B_{2R}\), each product sector \(\Psi_A=\prod_{i\in A}\chi(x_i)\prod_{i\notin A}\eta(x_i)\Psi\) is antisymmetric in its own core variables. Apply (1) at fixed complementary coordinates and sum over \(A\). The error is still \(C_{Z,R,h}\|\Psi\|^2\) because \(\sum_A\|\Psi_A\|^2=\|\Psi\|^2\). This estimate pays only for the electron core. It does not pay for protons inside the core, electron–proton cross terms, or the kinetic error of the partition. With a mobile source it applies to the electronic form in source-centered fibers, without accounting for source kinetic localization.

## 3. Sharp charge sectors need not pay a quadratic cost

Use the fixed \(+2\) source, with \(n\) electrons and \(n-2\) labeled protons of a fixed positive mass. For fixed \(R>0\), let \(\mathcal E_{R,n}(k)\) be the infimum of the full energy over normalized form-domain vectors supported on the sector \(N_e(B_R)-N_p(B_R)=k\).

**Theorem 2.** On an unbounded sequence of \(n\),
\[
\mathcal E_{R,n}(n)-\mathcal E_{R,n}(0)\le C_R n^{9/5}.
\tag{2}
\]
In particular there are no constants \(c_R>0,C_R<\infty\), independent of particle count, yielding a sector lower bound \(c_R k^2-C_R(1+|k|)\) for that difference for all \(n,k\).

*Proof.* Take integers \(t\ge2\), let \(n=t^5\) and \(\ell=R/t\). In the inner shell \(R-\ell<r<R\), use the first \(t\) Dirichlet sine modes \(u_s(r)\) normalized in \(dr\), and for each mode take all spherical harmonics of degrees \(0\) through \(t^2-1\). The orbitals are \(r^{-1}u_s(r)Y_{\lambda m}(\omega)\), extended by zero, with the same spin. There are exactly \(t\sum_{\lambda=0}^{t^2-1}(2\lambda+1)=n\) orthonormal orbitals. Their determinant has radial density by the addition theorem. Each orbital costs \(O_R(t^4)\) in kinetic energy: the radial eigenvalue is at most \((\pi t/\ell)^2\) and the centrifugal eigenvalue is at most \(t^4/(R-\ell)^2\). Take the protons independently in one radial packet in \(R<r<R+\ell\), built from the first Dirichlet sine mode divided by \(r\) and the constant angular function. Their kinetic cost is \(O_R(n\ell^{-2})\). The trial is wholly in sector \(k=n\).

For the resulting densities write \(Q(r)=\int_{B_r}(\rho_e-\rho_p)\). The determinant's electron repulsion is bounded above by its Hartree term because the exchange contribution is nonpositive. The proton product repulsion is also bounded above by its Hartree term, while the two species' mixed interaction is exactly the Hartree cross term. Spherical Gauss law gives the upper bound
\[
\int_0^\infty \left(\tfrac12 Q(r)^2-2Q(r)\right)\frac{dr}{r^2}
\]
for the potential energy (there is no point-source self-energy). Here \(Q(r)=0\) below the shells, \(0\le Q(r)\le n\) in them, and \(Q(r)=2\) above them. Thus the positive contribution is \(O_R(n^2\ell)\). The total trial energy is at most \(C_R(nt^4+n^2/t)\le C_R n^{9/5}\). The sector \(k=0\) is nonempty, and ordinary stability of matter with bounded nuclear charges gives \(\mathcal E_{R,n}(0)\ge-Cn\). Combining proves (2). \(\square\)

This is a variational upper bound that rules out a particular lower bound. It neither proves that \(9/5\) is sharp nor gives a counterexample on actual ground states. It shows why an argument using a sharp count needs to account for compensation across the counting surface.

## 4. Neutral core in an empty cavity

Let \(\mu_c,\mu_H\) be finite signed charge measures with \(\mu_c(\mathbb R^3)=0\), \(\operatorname{supp}\mu_c\subset B_a\), \(a\le R/2\), and \(\mu_H\) supported outside \(B_{2R+\delta}\) for some \(\delta>0\). Point charges are allowed since only the separated interaction and the field in the cavity are used. Put \(\phi_H=v*\mu_H\), \(F(s)=(8\pi)^{-1}\int_{B_s}|\nabla\phi_H|^2\), and \(G=F(2R)-F(R)\).

**Theorem 3.** One has
\[
F(R)\le\tfrac17G,\qquad
|\mathcal D(\mu_c,\mu_H)|
\le \sqrt{\tfrac{48}{7}}\,\|\mu_c\|_{\rm TV}\,\frac{a}{R^{3/2}}\sqrt G.
\tag{3}
\]
The factor \(1/7\) is sharp for harmonic cavity fields.

*Proof.* For \(x\in B_a\), apply the mean-value inequality to \(|\nabla\phi_H|^2\) on \(B_{R/2}(x)\subset B_R\). This gives \(|\nabla\phi_H(x)|^2\le48F(R)/R^3\). Neutrality permits subtraction of the constant \(\phi_H(0)\) under the integral against \(\mu_c\); integrating the gradient along the radial segment gives the bound with \(\sqrt{48F(R)}\) in place of \(\sqrt{48G/7}\). Expand the harmonic potential in solid harmonics \(r^\ell Y_{\ell m}\) with coefficients \(A_{\ell m}\). By Green's identity and angular orthogonality,
\[
8\pi F(s)=\sum_{\ell\ge1,m}\ell |A_{\ell m}|^2 s^{2\ell+1}.
\]
Every mode contributes at least seven times as much to \(G\) as to \(F(R)\); a nonconstant linear harmonic potential gives equality. \(\square\)

The estimate holds configuration by configuration in separated neutral sectors. In particular, if a localized near-minimizer has sector weights \(p_\alpha\) of total mass at most one, uniformly bounded \(\|\mu_{c,\alpha}\|_{\rm TV}\le Q_c\), and \(\sum_\alpha p_\alpha\langle G_\alpha\rangle\le C_{\rm resp}\) on these sectors, (3) and Cauchy–Schwarz give
\[
\sum_\alpha p_\alpha\langle\mathcal D(\mu_{c,\alpha},\mu_{H,\alpha})\rangle
\ge -\sqrt{48/7}\,Q_c a R^{-3/2}\sqrt{C_{\rm resp}}.
\tag{4}
\]
Thus only the average annular field bound on the contributing separated neutral sectors is needed for this part of the energy comparison; a uniform bound in every normalized sector would be stronger than necessary. Neither that average bound nor the construction of the required cavity sectors at controlled cost is established for mobile hydrogen. Equation (4) makes no estimate on charge-transfer sectors, collar particles or exchange terms.

## 5. Nearest-proton screening without a cavity

Fix a source-centered proton configuration \(R_1,\ldots,R_M\) with \(M\ge1\) and \(d_j=|R_j|>0\). Define the nearest-proton potential \(W_H=\max_j v(x-R_j)\) and split \(2v=\Theta+V_{\rm rem}\), where
\[
\Theta=\min\{2v,W_H\},\qquad V_{\rm rem}=(2v-W_H)_+.
\]
Use the Coulomb energy convention \(D(f)=\tfrac12\mathcal D(f,f)\), as distinct from the bilinear convention of Section 2.

**Theorem 4.** For any finite-energy charge distribution \(\mu\), with the pairing against \(\Theta\) understood in the Coulomb energy space,
\[
D(\mu)-\int \Theta\,d\mu+2\sum_j d_j^{-1}
\ge \frac{3\log 3}{8}\sum_j d_j^{-1}.
\tag{5}
\]

*Proof.* Let \(B_j^*=B(4R_j/3,2d_j/3)\), and let \(\Gamma_j\) be the Voronoi cell of \(R_j\), using disjoint cells up to null sets. The inequality \(v(x-R_j)>2v(x)\) holds exactly in \(B_j^*\). On \(\Gamma_j\setminus B_j^*\), \(\Theta=v(x-R_j)\) and \(|x-R_j|\ge d_j/3\), so the Dirichlet integral there is at most \(12\pi/d_j\). On \(\Gamma_j\cap B_j^*\), \(\Theta=2v(x)\). In polar coordinates about the source, with \(u\) the cosine of the angle to \(R_j\), the ball occupies \(r_-(u)<r<r_+(u)\) for \(u\ge\sqrt3/2\), where \(r_\pm=(4d_j/3)(u\pm\sqrt{u^2-3/4})\). Hence
\[
\int_{B_j^*}|\nabla(2v)|^2\,dx
=\frac{16\pi}{d_j}\int_{\sqrt3/2}^1\sqrt{u^2-3/4}\,du
=\frac{\pi(4-3\log3)}{d_j}.
\]
The min and max defining \(\Theta\) yield a continuous, locally Lipschitz function: near each Coulomb pole the singular branch is cut off, and on cell interfaces the values agree. The piecewise gradients therefore give the weak gradient. Together with decay \(O(|x|^{-1})\) this puts \(\Theta\) in the homogeneous Dirichlet space. With \(\sigma=-\Delta\Theta/(4\pi)\), the Coulomb potential of \(\sigma\) is \(\Theta\) in that space and \(D(\sigma)=(8\pi)^{-1}\int|\nabla\Theta|^2\). The two cell bounds give \(D(\sigma)\le(2-3\log3/8)\sum_j d_j^{-1}\). Completing the square, \(D(\mu)-\int\Theta\,d\mu=D(\mu-\sigma)-D(\sigma)\ge-D(\sigma)\), proves (5). \(\square\)

For conditional electronic density \(\rho\) at fixed nuclear positions, Lieb–Oxford gives \(\langle V_{ee}\rangle\ge D(\rho)-C_{\rm LO}\int\rho^{4/3}\). Apply (5) with \(\mu=\rho\,dx\) and restore the omitted part \(V_{\rm rem}\). The resulting fiber estimate is
\[
\langle V_{ee}+2U\rangle
\ge \frac{3\log3}{8}\sum_j d_j^{-1}
-\int V_{\rm rem}\rho-C_{\rm LO}\int\rho^{4/3}.
\tag{6}
\]
It can be integrated over the mobile nuclear fibers, with no Born–Oppenheimer approximation. The remainder vanishes on the union of the open balls \(B_j^*\) and on their boundaries, and \(V_{\rm rem}=|x|^{-1}+O(|x|^{-2})\) at infinity for each fixed configuration. This expansion is not uniform in the positions. More importantly, (6) borrows \(V_{ee}\) from the host energy and incurs its own indirect-energy term. It neither bounds \(U\) alone nor licenses counting that repulsion again in an unchanged host reference. A relative spectral comparison and control of the signed remainder are still needed.

## 6. A radial sufficient condition for mobile screening

Let \(\rho_e^{\rm rel},\rho_p^{\rm rel}\) be the mean number densities of \(x_i-y,R_j-y\) in a mobile trial state. Write \(Q(r)=\int_{B_r}(\rho_p^{\rm rel}-\rho_e^{\rm rel})\), so \(Q(\infty)=-2\), and \(F_{\rm enc}(r)=2+Q(r)\). The layer-cake representation of \(1/r\) gives
\[
\langle U\rangle=\int_0^\infty\frac{Q(r)}{r^2}\,dr
=-\frac2R+\int_0^R\frac{Q(r)}{r^2}\,dr+
\int_R^\infty\frac{F_{\rm enc}(r)}{r^2}\,dr.
\]
For \(L_R=\int_{B_R}(\rho_e^{\rm rel})^{5/3}\), define the one-sided field quantity
\[
F_-(r)=(-F_{\rm enc}(r))_+,\qquad
D_R^-=\int_R^\infty \frac{F_-(r)^2}{r^2}\,dr.
\]
Then
\[
\langle U\rangle\ge-\frac2R-C R^{1/5} L_R^{3/5}-\sqrt{D_R^-/R}.
\tag{7}
\]
Indeed, Hölder gives \(Q(r)\ge-\int_{B_r}\rho_e^{\rm rel}\ge-Cr^{6/5}L_R^{3/5}\) for \(r\le R\). For the exterior term use \(F_{\rm enc}\ge-F_-\) and Cauchy–Schwarz:
\[
\int_R^\infty\frac{F_{\rm enc}(r)}{r^2}\,dr
\ge-\sqrt{D_R^-}\left(\int_R^\infty r^{-2}\,dr\right)^{1/2}
=-\sqrt{D_R^-/R}.
\]
Only the excess of enclosed electronic charge can make this exterior contribution negative. The factor of two from the physical source occurs in \(2U\), not in \(Q\).

There is also a Coulomb-energy interpretation of this one-sided quantity. Let \(\mu=(\rho_p^{\rm rel}-\rho_e^{\rm rel})\,dx\), assume \(D(\mu)=\tfrac12\mathcal D(\mu,\mu)<\infty\), and let \(\bar\mu\) be its spherical average about the source. Gauss's law and spherical averaging give
\[
D(\bar\mu)=\frac12\int_0^\infty\frac{Q(r)^2}{r^2}\,dr
\le D(\mu).
\]
Since \(F_-(r)\le |Q(r)|\), it follows that
\[
D_R^-\le2D(\bar\mu)\le2D(\mu).
\tag{8}
\]
The first inequality is specific to the negative part: when \(F_{\rm enc}<0\), \(Q<-2\) and \(F_-=|Q+2|\le|Q|\). The contraction \(D(\bar\mu)\le D(\mu)\) follows because spherical averaging is the orthogonal projection onto the radial component in the Coulomb energy space. This relates the exterior screening obstruction to the Coulomb energy of the mean mobile charge; it does not bound that energy by the precursor excess \(\delta_-\).

At one fixed \(R\), size-independent bounds on \(L_R,D_R^-\) on a mobile minimizing sequence would suffice for uniform \(S_2\) by Section 1. Lieb–Thirring in nuclear fibers followed by Jensen only bounds \(L_R\) by the total electronic kinetic energy. The latter is extensive in the available stability estimate. The core theorem cannot be applied to the full energy without a relative exterior comparison, and the separated cavity field in (3) is not the radial mean field in (7). In particular, no implication from (3) or (4) to a uniform bound on \(D_R^-\) is claimed.

## 7. Relative formulation and a neutral-defect reduction

The exact identity (0) shows why a bound on \(U\) alone is stronger than needed. One possible way to exploit the relative energy is to compare charge-two insertion with charge-one insertion plus a neutral defect. The reduction below is conditional and does not bound the unrestricted spectral bottom.

Let \(H_0\) be the Hamiltonian of \(M\) mobile protons and \(M+1\) electrons, with bottom \(E_0(M)\). Label one electron \(z\), and denote the other electron coordinates by \(x_1,\ldots,x_{M+1}\) and the proton coordinates by \(R_1,\ldots,R_M\). Set
\[
\Phi(u)=\sum_{j=1}^M\frac1{|R_j-u|}
-\sum_{i=1}^{M+1}\frac1{|x_i-u|}.
\]
The charge-two system also has a source \(y\) of mass \(m\). As quadratic forms on the full antisymmetric electron space,
\[
H_2=H_0+T_y^{(m)}+T_z+2\Phi(y)-\Phi(z)-\frac2{|y-z|}.
\tag{9}
\]
Consequently,
\[
H_2=
\underbrace{H_0+T_y^{(m)}+\Phi(y)}_{H_1}
+
\underbrace{T_z-\frac2{|y-z|}+\Phi(y)-\Phi(z)}_{K_{\rm def}}.
\tag{10}
\]
Here \(H_1\) is the charge-one insertion Hamiltonian for the \((M,M+1)\) precursor. For \(m\le m_p\), the charge-one insertion theorem of Article 1 applies: replacing the inserted proton mass \(m_p\) by \(m\) only increases its kinetic form, so \(H_1\ge E_0(M)-C_1\) with the Article 1 constant \(C_1\).

Define the signed point-charge measures
\[
\mu_H=\sum_{j=1}^M\delta_{R_j}-\sum_{i=1}^{M+1}\delta_{x_i},
\qquad \mu_c=\delta_y-\delta_z.
\]
Then \(\mu_c(\mathbb R^3)=0\), \(\Phi(y)-\Phi(z)=\mathcal D(\mu_c,\mu_H)\), and \(T_z-2|y-z|^{-1}\ge-2\), by the hydrogenic lower bound with \(y\) fixed. Thus
\[
K_{\rm def}\ge-2+\mathcal D(\mu_c,\mu_H).
\tag{11}
\]

**Proposition 5 (conditional cavity comparison).** Suppose a normalized form-domain state is supported on configurations satisfying \(|z-y|\le a\), \(a\le R/2\), and \(\operatorname{supp}\mu_H\subset\mathbb R^3\setminus B_{2R+\delta}(y)\) for some \(\delta>0\). Let \(G=F(2R)-F(R)\) be the annular field energy of \(\mu_H\), centered at \(y\), as in Theorem 3. If \(\langle G\rangle\le C_{\rm resp}\), then, for \(m\le m_p\),
\[
\langle H_2\rangle\ge E_0(M)-C_1-2
-2\sqrt{\frac{48}{7}}\,\frac{a}{R^{3/2}}\sqrt{C_{\rm resp}}.
\tag{12}
\]

*Proof.* Theorem 3 applies configuration by configuration to the neutral measure \(\mu_c\), whose total variation is at most \(2\), and to the separated exterior measure \(\mu_H\). It gives
\[
|\mathcal D(\mu_c,\mu_H)|
\le2\sqrt{\frac{48}{7}}\,\frac{a}{R^{3/2}}\sqrt G.
\]
Combine (10), (11), and \(H_1\ge E_0(M)-C_1\), then take expectations. Cauchy–Schwarz yields \(\langle\sqrt G\rangle\le\sqrt{\langle G\rangle}\), proving (12). The estimate is a form bound on this supported class of states. It is not a lower bound on the unrestricted \(B_M(m)\): no construction of the required cavity-supported minimizing sequence, or control of its localization cost, is established here. \(\square\)

Let \(B_M^{\rm cav}\) be the infimum over states satisfying the support and response hypotheses of Proposition 5. Then (12) gives
\[
B_M^{\rm cav}\ge E_0(M)-C_1-2
-2\sqrt{\frac{48}{7}}\,\frac{a}{R^{3/2}}\sqrt{C_{\rm resp}},
\]
and separating one electron from \(H_0\) gives \(D_M\le E_0(M)\). Hence
\[
D_M-B_M^{\rm cav}\le C_1+2
+2\sqrt{\frac{48}{7}}\,\frac{a}{R^{3/2}}\sqrt{C_{\rm resp}}.
\]
A uniform bound for the actual \(S_2\) would additionally require a uniform reduction of arbitrary near-minimizers to this class with controlled energy error. The cavity estimate therefore supplies a conditional route, not a proof of uniform insertion.

## 8. Scope and references

The local coercivity estimate and sharp-sector obstruction show what a localization argument must retain: core kinetic control and the possibility of charge compensation across the counting sphere. The cavity and nearest-proton bounds give different field payments, with and without support separation, but neither establishes that the relaxed mobile insertion gain stays bounded in pure hydrogen.

- [Article 1: A Uniform Bound on Proton Insertion](../articulo1%20-%20JMP26-AR-03716/manuscript.md), for the charge-one insertion estimate used in the conditional reduction.
- [Article 2: Nuclear insertion in mobile Coulomb systems](../articulo2%20-%20JMP26-AR-03728/manuscript.md), for the global comparison and neutral-defect identity.
- [Article 3: The Charge-Two Insertion Problem](../articulo3%20-%20JMP26-AR-03755/manuscript.md), for short-range stability, localization and particle restoration.
- E. H. Lieb and W. E. Thirring, “Inequalities for the moments of the eigenvalues of the Schrödinger Hamiltonian and their relation to Sobolev inequalities,” in *Studies in Mathematical Physics* (1976), pp. 269–303.
- E. H. Lieb and S. Oxford, “Improved lower bound on the indirect Coulomb energy,” *International Journal of Quantum Chemistry* **19**, 427–439 (1981).
