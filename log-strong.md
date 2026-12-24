# Work and verification record for Beyond (b)

24 December 2026, Vienna time. All results in [strong.md](strong.md) have a written proof. Numerical checks below are diagnostics.

- 14:04–14:07. Checked the [participation instructions](https://openrsi.foundation/openrsi-physics/join.txt), current catalogue, [problem #5824 and comments](https://github.com/OpenRSI-Foundation/physics-commons/issues/5824), contribution index and repository issue searches for PC-90803 and 90803. Expert assessment, no machine checker or other solution found. The target here is fixed large $J$ as $L$ grows. [Assaad, Eq. (1) and Fig. 6](https://arxiv.org/pdf/cond-mat/9904178) supply the model and numerical context. The localized spin is independent of conduction charge. The unperturbed ground state has one conduction electron per site.
- 14:06–14:10. Reviewed the creation-operator equations in [Bravyi, DiVincenzo and Loss](https://arxiv.org/pdf/0707.1894). In the graded basis the creators in the neutral expansion are even. Translation symmetry converts the support count in the per-site norm into the factor canceled by the unperturbed energy denominator. Kept terms hitting both endpoints of an edge separately. A search over local weights suggested $1/3$ for triplets and $\sqrt{2/7}$ for charged states. The proof uses exact bounds for these choices. Checked [Zheng and Oitmaa, Table I](https://arxiv.org/pdf/cond-mat/0209305) for the existing second-order spin-gap coefficients. The explicit estimates and uniform control are the purpose of this calculation.
- 14:10–14:14. Verified the full and half-filled gaps from the transformed columns, the on-site spin commutator and the band calculation. Compared the general product-state stability result in [Teufel, Theorem 3.9(a)](https://arxiv.org/pdf/2610.40299). The local parity dimensions agree with three fermionic modes, and parity leaves the singlet state functional invariant. A general qualitative stability mechanism is thus already available. The argument here is self-contained.
- 14:14–14:17. Checked the uniform expansion of the static and band weights. The odd moments through degree nine require sources of bounded range. For the residual polynomial the derivative at unperturbed energy $5/2$ cancels since $(5/2-1)^{-1}=2/3$. The amplitude outside the band at energy $3/2$ has multiplier $4/3$. Squaring and using $Nz/2$ bonds gives $8z/9$ per site at second order. The equal-time correction per component is $5z/18$, so the band coefficient is $-11z/18$.

## Independent local checks

Reconstructed the 64-dimensional two-site matrix in NumPy. In the on-site occupation order empty, up, down, double, use $c_\uparrow=|0\rangle\langle\uparrow|+|\downarrow\rangle\langle2|$ and $c_\downarrow=|0\rangle\langle\downarrow|-|\uparrow\rangle\langle2|$, each tensored with the localized identity. With electron parity $P$ form $-\sum_\sigma c_\sigma^\dagger P\otimes c_\sigma$ plus its adjoint. Rotate to the singlet, triplets and four charged states. For all 64 input columns divide by the input weight and sum absolute outputs with the additional factor $4/3$ at every outgoing singlet. For forced output singlets restrict the rows and omit their factor.

| Input | Largest weighted sum | Largest with first output fixed to singlet |
|---|---:|---:|
| $oo$ | 0.571429 | 0 |
| $To$ | 1.714286 | 0 |
| $Co$ | 1.069036 | 0.5 |
| $TT$ | 5.142857 | 0 |
| $CT$ | 3.535534 | 2.121320 |
| $CC$ | 5.25 | 2.916667 |

Both outputs forced gave at most $1.75$. The squared hop on the one-triplet subspace has diagonal blocks $I_3$ and off-diagonal blocks $-I_3$. Its vacuum entry is one. Rational arithmetic gives the two endpoint values $193/84,65/28$ for (S5), and the one-endpoint commutator bounds $1495/378,626/189$. At $J=65z/14$ the full and half-filled lower bounds divided by $z$ are $25/168$ and $25/84$.

As a check of the second-order factors, diagonalized $H_0+\lambda V$ on a **single bond** and used $M=S_1^3-S_2^3$. For $\lambda=0.0025$, subtracting the zeroth-order values and dividing by $\lambda^2$ gave $0.833335$ for $3\|Mg\|^2/2$, $-0.611017$ for its single-component band weight and $-3.333231$ for the scaled triplet gap. The predicted coefficients at coordination one are $5/6,-11/18,-10/3$. This test checks a bond normalization. The volume-uniform conclusions use the estimates in the proof.
