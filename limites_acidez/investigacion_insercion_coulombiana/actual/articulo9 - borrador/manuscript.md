# Uniform insertion of a charge-\(q\) nucleus when heavier nuclei carry a positive fraction of the charge

## Abstract

We give a direct variational proof of a size-independent bound for adding a mobile nucleus of integer charge \(q\) to a precursor of charge \(-q\). If a fraction \(\theta>0\) of the final nuclear charge belongs to original nuclei with charge greater than \(q\) and mass at least that of the source, the gain is bounded by \(qB(4+\Lambda)/\theta\), where \(B\) is a stability constant and \(\Lambda\) measures the mass mismatch. A weighted version allows nuclei with a large mismatch to participate at reduced weight. The unweighted uniform regime is already covered by the broader exchange comparison in Article 2; the focus here is the direct proof, the weighted estimate, and the explicit charge dependence.

## 1. Setting and theorem

Work in atomic units with labeled mobile nuclei of positive integer charges \(z_j\) and masses \(m_j>0\), and \(N=q+\sum_{j=1}^M z_j\) antisymmetric spin-\(\tfrac12\) electrons. Let \(E_-\) and \(E_+\) be the spectral bottoms before and after the addition of a nucleus at \(y\) with charge \(q\ge1\) and mass \(m>0\). The system after insertion is neutral. Define
\[
S=E_--E_+,\qquad J=\{j\le M:z_j>q,\ m_j\ge m\},\qquad
\lambda_j=\frac{z_j}{z_j-q}\left(\frac{m_j}{m}-1\right).
\]
Assume the final Hamiltonian satisfies \(H_+\ge -BN\); for uniformly bounded charges one may use the conservative choice \(B=4(2Z_*+1)^2\) of Article 1, Appendix A.4, with \(Z_*=\max(q,\max_j z_j)\).

**Theorem.** For any \(0\le w_j\le1\) on \(J\) with \(W(w)=\sum_{j\in J}w_jz_j>0\), put \(\Lambda(w)=\max_{j\in J}w_j\lambda_j\). Then
\[
0\le S\le \frac{qBN}{W(w)}\bigl(4+\Lambda(w)\bigr).
\tag{1}
\]
In particular, if \(W=\sum_{j\in J}z_j\ge\theta N\) and \(\Lambda=\max_{j\in J}\lambda_j\), then the insertion energy \(\Delta E_q=E_+-E_-\) lies in \([-qB(4+\Lambda)/\theta,0]\).

## 2. Proof

Separation of the added nucleus gives \(E_+\le E_-\). A trial with one electron bound to the added nucleus and all remaining particles far away gives \(E_+<0\). Choose a normalized final \(\varepsilon\)-minimizer of negative energy. A common dilation scales the kinetic and Coulomb expectations as \(s^2T+sV\). Minimizing over \(s>0\) lowers the energy, enforces \(2T+V=0\), and gives \(T=-\langle H_+\rangle\le BN\). No ground-state eigenvector is needed.

In the following equations all kinetic and interaction terms denote expectations. The labeled-nucleus deletion comparison gives
\[
T_k+\zeta_k U_k\le\varepsilon
\tag{2}
\]
for any final nucleus \(k\) of charge \(\zeta_k\), where \(U_k\) is the potential of all other particles at its position. Indeed, trace out nucleus \(k\), lower-bound the reduced energy by its spectral bottom, and note that the reduced bottom is at least \(E_+\), by separation. The same argument for one electron gives \(T_e+2V_{ee}+V_{en}\le N\varepsilon\): one-electron terms are removed with probability \(1/N\), electron pairs with probability \(2/N\). The separated-electron trial is antisymmetrized using disjoint supports. Here \(V_{en}\le0\) is the signed electron–nucleus energy.

Since \(\sum_k\zeta_k U_k=2V_{nn}+V_{en}=2V-(2V_{ee}+V_{en})\), the virial and electron-deletion bounds give
\[
\sum_k\zeta_k U_k\ge -4BN-N\varepsilon.
\tag{3}
\]
Extend \(w_k=0\) to all final labels outside \(J\), including the inserted nucleus. Equation (2) bounds the omitted weighted contribution by \(\varepsilon\sum_k(1-w_k)\).

For \(j\in J\), let \(r_j=m_j/m\), \(b_j=z_j-q>0\), and \(I_{yj}=\langle |y-R_j|^{-1}\rangle\). Swapping the two nuclear coordinates changes the kinetic and potential expectations by
\[
\delta T=(r_j-1)T_j+(r_j^{-1}-1)T_y,\qquad
\delta V=b_j(U_y-U_j-b_j I_{yj}).
\]
The second identity follows by omitting the two exchanged charges from the background potential: their mutual pair interaction is unchanged. The transposition preserves the form domain and electronic antisymmetry, so \(\delta T+\delta V\ge-\varepsilon\). Using \(r_j\ge1\) and \(I_{yj}\ge0\) gives
\[
U_y\ge U_j-\frac{\varepsilon+(r_j-1)T_j}{b_j}.
\]
Multiplying by \(w_jz_j\) and summing, then applying (3), yields
\[
W(w)U_y\ge -BN(4+\Lambda(w))
-\varepsilon\left[N+\sum_k(1-w_k)+\sum_{j\in J}\frac{w_jz_j}{b_j}\right].
\]
The bracket is at most \(2N\): the last two sums are at most \(\sum_k(1-w_k)\zeta_k+\sum_{j\in J}w_j z_j=N\), since \(b_j,\zeta_k\ge1\). Finally \(H_+=H_-+T_y+qU_y\) as forms, with \(U_y\) now interpreted as multiplication before taking its expectation. Thus \(S\le -qU_y+\varepsilon\). Sending \(\varepsilon\) to zero proves (1).

## 3. Weighted choice and charge dependence

At any fixed cap \(t\ge0\) on \(\Lambda(w)\), the largest possible denominator in (1) is
\[
W_t=\sum_{j\in J}z_j\min\{1,t/\lambda_j\},
\]
with weight one when \(\lambda_j=0\). This follows by maximizing each weight separately under \(w_j\lambda_j\le t\). Thus one can minimize \(qBN(4+t)/W_t\) over \(t\) with \(W_t>0\). For the same cap, \(W_t\) is at least the charge from keeping only the labels with \(\lambda_j\le t\). For example, take three groups of equal charge \(W_0\) with mismatch values \(0,4,8\). The best hard-cutoff factor \((4+t)/W(w)\) is \(4/W_0\), whereas capping at \(t=4\) with weights \(1,1,\tfrac12\) gives \(16/(5W_0)\). This improves the hard-cutoff choice within the direct estimate (1); it is not a claim of improvement over the distinct shared-virial estimate of Article 2.

For the unweighted choice, \(z_j/(z_j-q)\le q+1\), so \(\Lambda\le(q+1)(\sup_{j\in J}m_j/m-1)\). With \(\theta\) bounded below, \(Z_*=O(q)\), and a uniform bound on those mass ratios, (1) gives \(O(q^4)\). If instead \(m_j/m-1\le\gamma(z_j-q)/q\) and \(Z_*\le\kappa q\), then \(\Lambda\le\gamma\kappa\) and the bound is \(O(q^3)\). Neither power is claimed optimal. At \(q=1\), \(m=m_p\) and \(\theta=1/2\), the direct bound recovers the constant \(2B(4+\Lambda)\) of the exchange branch in Article 1. For a purely protonic host and \(q=2\), \(J\) is empty and (1) gives no bound.

## Related manuscripts

- [Article 1: A Uniform Bound on Proton Insertion in Finite Coulomb Systems with Mobile, Labeled Nuclei](../articulo1%20-%20JMP26-AR-03716/manuscript.md), Theorem 4 and Appendix A.
- [Article 2: Nuclear insertion in mobile Coulomb systems](../articulo2%20-%20JMP26-AR-03728/manuscript.md), Section 4.1. Its criterion also allows eligible nuclei of charge \(q\) and some lighter nuclei with charge greater than \(q\).
- [Article 10: the complementary splitting estimate](../articulo10%20-%20borrador/manuscript.md).
