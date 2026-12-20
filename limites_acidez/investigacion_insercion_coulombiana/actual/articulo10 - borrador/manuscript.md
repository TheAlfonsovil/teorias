# Sublinear insertion of a charge-\(q\) nucleus in low-charge Coulomb hosts

## Abstract

For integer \(q>1\), adding a mobile nucleus of charge \(q\) at fixed electron number to a host with nuclear charges at most \(q\) lowers the spectral bottom by at most \(C_q L^{6/11}\), where \(L\) is the final number of nuclei. The constant is independent of the precursor's net charge and the inserted nucleus's positive mass. We give the low-charge specialization of the splitting theorem of Article 2, retaining the separate \(L^{6/11}\) and \(L^{3/11}\) costs, its explicit \(O(q^3)\) prefactor under a uniform host mass-ratio bound, and the precise remaining question for helium in pure hydrogen. The exponent is an upper-bound exponent, not a sharp asymptotic law.

## 1. Statement and inputs

Use atomic units. Let \(M\) labeled host nuclei have integer charges \(1\le Z_j\le q\), masses \(m_j\ge m_p>0\), and \(m_j\le\bar m\) only for \(Z_j>1\). Electrons of spin \(\tfrac12\) are antisymmetric. Hold the electron count \(N\) fixed when inserting a nucleus of charge \(q\in\mathbb N\), \(q>1\), and mass \(m>0\). Write \(L=M+1\), \(Q=q+\sum_jZ_j\), \(E_-\) and \(E_q(m)\) for the precursor and product spectral bottoms, and \(S_q=E_--E_q(m)\).

Let \(K>0\) satisfy the Lieb–Thirring inequality \(T_e\ge K\int\rho_e^{5/3}\) for the kinetic form \(-\tfrac12\Delta\) and spin degeneracy two. Define
\[
c=\frac{\pi^2}{2}(3/5)^{3/2},\qquad
b_q=\frac{3(2q+1)^2}{K}(c/2)^{2/3},\qquad
F(k)=
\begin{cases}3,&0\le k\le3,\\ (k+3)^2/(4k),&k>3.\end{cases}
\]
Set \(\bar k=1+2(\bar m/m_p-1)\) if there are host nuclei of charge greater than one, and \(\bar k=0\) otherwise. With \(\eta=26574848/79676025\), put
\[
A_*=q(8\pi\eta)^{2/5}\left[b_q(2q+1)^{1/3}/K\right]^{3/5},
\qquad P=\frac{5q}{m_p},\qquad R=\binom q2\frac{25}{14}.
\]

**Theorem (Article 2, Theorem 2, specialized to \(Z_j\le q\)).** One has
\[
0\le S_q\le
q\,3^{1/3}b_qF(\bar k)
+\frac{11}{10}(10P)^{1/11}A_*^{10/11} L^{6/11}
+R\left(\frac{A_*}{10P}\right)^{5/11}L^{3/11}.
\tag{1}
\]
In particular \(S_q\le C_q L^{6/11}\), with \(C_q\) the sum of the three coefficients. For \(N=0\), the gain is zero by repulsion and separation.

For \(N\ge1\), use two results of Article 2. First, its single-proton estimate (11) gives a gain at most \(3^{1/3}b_qF(\bar k)\) at arbitrary net charge: for any such proton comparison with final nuclear counts \(Q',L'\), \(L'\le Q'\) and \(\min(N,2Q'+L')/Q'\le3\). Second, its electronic lower bound (10)–(11) gives
\[
T_e+V\ge -D,\qquad
D=b_q\,\min(N,2Q+L)^{1/3}L^{2/3}.
\tag{2}
\]
Here \(V\) includes all Coulomb terms, **including nuclear repulsion**. For fixed nuclear positions, Baxter's estimate and Lieb–Thirring give the bound with \(N\) in place of the minimum. The fixed-nuclei maximum-ionization bound and the fixed-geometry ionization threshold identify the electronic spectral bottom with that for at most \(2Q+L\) electrons if more are present. The resulting bound is uniform in the nuclear positions and is integrated over the nuclear coordinates. It does not assert an ionization theorem for mobile nuclei. Since \(Q\le qL\), \(D\le b_q(2q+1)^{1/3}L\); one may retain the smaller value in (2) when the electron count is known.

## 2. Splitting proof

Write \(E_{\rm sep}\) for the bottom after adding \(q\) independent labeled protons of mass \(m_p\) instead of the charge-\(q\) nucleus. Applying the single-proton comparison \(q\) times yields
\[
E_--E_{\rm sep}\le q\,3^{1/3}b_qF(\bar k).
\tag{3}
\]
Adding protons changes neither the upper bound on the charges nor that on the masses for charges greater than one.

Take a normalized product \(\varepsilon\)-minimizer \(\Psi(X,y)\) for \(E_q(m)\), where \(y\) is the new nuclear coordinate, and use dilation to enforce \(2T+V=0\). This is possible on a minimizing sequence because the product admits a negative one-electron dissociation trial. By (2), \(T_e+2T_{\rm nuc}\le D\).

Set \(g(x)=\sqrt{15/(2\pi)}(1-|x|)_+\), \(g_a(x)=a^{-3/2}g(x/a)\), and let \(u_a=|g_a|^2*|\cdot|^{-1}\). In the split system use the positive mixture with unnormalized fibers
\[
\Phi_y(X,z_1,\ldots,z_q)=\Psi(X,y)\prod_{\ell=1}^q g_a(z_\ell-y).
\]
The integrated squared norm is one. Applying the variational bound for \(E_{\rm sep}\) to each fiber does not differentiate the mixing parameter \(y\): the product-source kinetic expectation is therefore discarded with a favorable sign. The packets yield kinetic energy \(P/a^2\) and pair repulsion \(R/a\). Indeed, \(\int|\nabla g|^2=10\) and the radial probability measure is \(30s^2(1-s)^2\,ds\) on \([0,1]\). Newton's theorem gives \(u_1(s)=5/2-5s^2+5s^3-3s^4/2\) there; integrating it against that measure gives \(25/14\).

Writing \(w_a(r)=r^{-1}-u_a(r)\), Newton's theorem gives \(w_a=0\) for \(r\ge a\) and \(rw_a(r)=(1-s)^4(1+3s/2)\ge0\), \(s=r/a<1\). Consequently
\[
\|w_a\|_{5/2}^{5/2}
=4\pi a^{1/2}\int_0^1 s^{-1/2}(1-s)^{10}(1+3s/2)^{5/2}\,ds
\le8\pi\eta a^{1/2}.
\]
For the last inequality, substitute \(s=t^2\) and bound \((1+3t^2/2)^{5/2}\) by \((1+3t^2/2)^3\). Integrating the resulting polynomial gives \(\int_0^1(1-t^2)^{10}(1+3t^2/2)^3\,dt=\eta\).

Replacing the point potential by \(u_a\) decreases repulsion against host nuclei. The electronic cost is at most \(q\|w_a\|_{5/2}(T_e/K)^{3/5}\), by Hölder and Lieb–Thirring in each nuclear fiber and Jensen over those fibers. Combining the terms and letting \(\varepsilon\downarrow0\) gives
\[
S_q\le (E_--E_{\rm sep})+A_*L^{3/5}a^{1/5}+P a^{-2}+R a^{-1}.
\]
At \(a=(10P/(A_*L^{3/5}))^{5/11}\), the smearing cost is ten times the kinetic cost. Their sum and the remaining packet repulsion give exactly (1). The lower bound \(S_q\ge0\) follows by moving the source to infinity. None of the comparison costs contains \(m\).

## 3. Dependence on \(q\) and the hydrogen boundary case

For fixed \(\bar m/m_p\) and \(m_p\), \(b_q=O(q^2)\), \(A_*=O(q^{12/5})\), \(P=O(q)\), and \(R=O(q^2)\). The three coefficients in (1) are respectively \(O(q^3)\), \(O(q^{25/11})\), and \(O(q^{29/11})\), so \(C_q=O(q^3)\). In the empty-host family with \(q\) free precursor electrons, a one-electron bound-state trial and \(q-1\) diffuse electrons give \(S_q\ge[m/(1+m)]q^2/2\). Thus any bound covering that family needs a prefactor at least quadratic when \(m\) stays bounded below. This observation does not determine the size exponent.

For \(q=2\) and \(M\) protons, (1) gives \(S_2\le C_2(M+1)^{6/11}\). Let \(A_M,D_M\) be the hydrogen-only bottoms with \(M,M+2\) electrons, and \(B_M(m)\) the doped neutral bottom. With isolated helium energy \(E_{\rm He}(m)\), define \(a_M=A_M-D_M\) and \(b_M=A_M+E_{\rm He}(m)-B_M(m)\). Then
\[
S_2=-E_{\rm He}(m)+b_M-a_M.
\]
Article 2, Section 6, proves \(0\le a_M\le6b_{\rm H}\) and \(-4\le E_{\rm He}(m)\le0\), and separation gives \(b_M\ge0\). Hence controlling \(S_2\) uniformly is equivalent to controlling \(b_M\) uniformly, also across source masses. The paired deletion bounds in that article control the two terms in \(b_M-b_{M-k}=(B_{M-k}-B_M)-(A_{M-k}-A_M)\) by \(O(k)\) separately; they do not prove an \(O(1)\) bound on the signed difference. The uniform hydrogen problem remains open.

## Related manuscripts

- [Article 2: Nuclear insertion in mobile Coulomb systems](../articulo2%20-%20JMP26-AR-03728/manuscript.md), Sections 3, 4.2 and 6. The parent theorem applies beyond \(Z_j\le q\) by using a common upper bound for the host and inserted charges.
- [Article 8: local field estimates for charge-two insertion](../articulo8%20-%20borrador/manuscript.md).
- [Article 9: the uniform heavy-charge regime](../articulo9%20-%20borrador/manuscript.md).
