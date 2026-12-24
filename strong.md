# The disordered side of the half-filled Kondo lattice

This proves **Beyond (b)** of [Physics Commons PC-90803](https://github.com/OpenRSI-Foundation/physics-commons/issues/5824). The weak-coupling question is separate.

Let $d=2$ or $3$, $N=L^d$, $z=2d$, with even $L\ge4$. Each unordered nearest-neighbour edge of the periodic lattice contributes
$V_{xy}=-\sum_\sigma(c^\dagger_{x\sigma}c_{y\sigma}+c^\dagger_{y\sigma}c_{x\sigma})$.
The remaining term is $J\sum_x\mathbf S_x\cdot\mathbf s_x$ with localized and conduction spins as in the question. Write $Q=(\pi,\ldots,\pi)$.

**Theorem.** For $J\ge65z/14$ the ground state on the entire Fock space with the localized spins is simple, half-filled and a spin singlet. The gap there is at least $3J/4-10z/3$. In the half-filled sector the gap, hence also the spin gap, is at least

$$
\delta=\min\{J-4z,\ 3J/2-20z/3\}>0.
$$

The localized-spin order parameter satisfies

$$
 m^2(L;J)=N^{-2}\sum_{x,y}e^{iQ\cdot(x-y)}
 \langle\mathbf S_x\cdot\mathbf S_y\rangle
 \ \le\ \frac{3J}{4N\delta}. \tag{S1}
$$

Thus every fixed $J\ge130/7$ on the square lattice and $J\ge195/7$ on the simple cubic lattice gives the stated disordered behavior. These are sufficient couplings. For all sufficiently large $J$ the first excited level at half filling is a triplet at momentum $Q$ relative to the ground state. Its gap converges exponentially in $L$ at fixed such $J$ and satisfies, uniformly in $L$,

$$
 \Delta_s(L;J)=J-\frac{10z}{3J}+O_z(J^{-3}). \tag{S2}
$$

The first correction to the staggered structure factor and the weight carried by the triplet are given in (S13) below.

The coefficient in (S2) agrees with the series of [Zheng and Oitmaa, Table I](https://arxiv.org/pdf/cond-mat/0209305). The point of the proof is uniform control of the finite tori, including the remainder and the minimizing momentum. We use a fermionic version of the Kirkwood–Thomas construction, compare [Bravyi, DiVincenzo and Loss, §§2–4](https://arxiv.org/pdf/0707.1894). Our estimates use translation invariance and two weights for the local excitations.

The qualitative large-$J$ gap can also be understood from [Teufel, Theorem 3.9(a)](https://arxiv.org/pdf/2610.40299), a general stability result for fermionic product states. Indeed the graded local matrix algebra has parity dimensions $4|4$ and so is graded-isomorphic to that of three fermionic modes. The singlet vector is odd but its pure state is even. The scaled on-site Hamiltonian shifted to ground energy zero dominates $3/4$ times the excitation projector. The tori are countable metric spaces with uniform polynomial ball growth and the finite-range perturbation has uniformly bounded interaction norm. In finite volume the pure-state GNS representation is the usual irreducible matrix representation. Thus a qualitative uniform gap for small hopping follows in that framework, with half filling preserved by continuity of a simple ground state. The proof below derives explicit constants and the band statements independently.

## 1. Product coordinates

Shift and scale the Hamiltonian to $H_0+\lambda V$, where $\lambda=1/J$, $V=\sum_b V_b$ and $H_0=\sum_x(\mathbf S_x\cdot\mathbf s_x+3/4)$. On a site the reference state $o$ is the spin singlet with one electron. The other seven orthonormal states are the three standard triplets $T$ of energy $1$ and the four states $C$ of energy $3/4$ with zero or two electrons and either localized spin. We use the spin-$z$ basis, with $o,T_0$ the difference and sum of the two opposite-spin products divided by $\sqrt2$.

Let $\Omega$ be the product of reference states. A configuration $X$ specifies one excitation at each site of its support. We also use $X$ for that support in intersections and cardinalities. Define $a_X$ as an ordered product of on-site matrix units $|\alpha\rangle\langle o|$ for the labels of $X$, and $|X\rangle=a_X\Omega$. The empty product is the identity. Write $e_X$ for the sum of the excitation energies. Thus $[H_0,a_X]=e_Xa_X$.

These are graded products in the physical local algebras. A $C$ matrix unit is odd and a $T$ matrix unit is even. Disjoint factors commute up to the parity sign, and two creations on the same site give zero in either order. To see the coefficient conventions explicitly, order the sites and represent each odd local matrix with the product of the preceding electron parities. The resulting vectors $|X\rangle$ are the usual orthonormal products up to signs, including the signs from the odd reference states. Site permutations act on the creations by signed permutations and on $\Omega$ by a scalar sign. A two-site hopping column has the same absolute entries as for adjacent sites in the ordering, by bringing the two sites together. In particular no estimate counts the sites along a parity string.

Give a $T$ weight $m=1/3$, a $C$ weight $h=\sqrt{2/7}$, and a configuration the product weight $w_X$. Use the vector norm $\|\sum u_X|X\rangle\|_w=\sum w_X|u_X|$. A creation $a_X$ has induced norm $w_X$. Let $S=\sum_{X\ne\varnothing}s_Xa_X$ be translation invariant and charge neutral, meaning that each included $X$ has as many holes as double occupancies. All its terms are even and commute with every creation. The exponentials of $S$ are finite polynomials. By translation invariance,

$$
 r(S)=\sum_{X\ni x}|s_X|w_X=\frac1N\sum_X |X|\,|s_X|w_X
 \qquad \text{at every }x. \tag{S3}
$$

We work in the ball $r(S)\le r=1/3$. For an edge $b=xy$ let $S_b$ contain exactly the terms meeting $b$. Terms outside $S_b$ commute with $V_b$. Hence

$$
 e^{-S}(H_0+\lambda V)e^S
 =H_0+[H_0,S]+\lambda\sum_b W_b,\qquad
 W_b=e^{-S_b}V_b e^{S_b}. \tag{S4}
$$

## 2. Two-site estimates

For $e^{S_b}$ split the terms of $S_b$ into those meeting $x$ only, $y$ only, or both endpoints, with the last group's total weighted mass denoted by $u$. Each of the first two masses is at most $q=r-u$. In the exponential the only possible quadratic product uses one term from each of the first two groups, with coefficient one. Thus on $\Omega$ the total masses with zero, one specified, or both endpoints excited are bounded by $1,q,u+q^2$, respectively. For the left factor $e^{-S_b}$ one can simply charge a factor $v=1+r=4/3$ for each endpoint left in $o$ after hopping. Indeed for two free endpoints the sum is at most $1+2q+u+q^2\le v^2$, and for one it is at most $1+r$.

Here are upper bounds for the weighted absolute column sum of a hop, divided by the input weight, with the $v$ factors already included. The table allows interchanging endpoints. Put $a=2h^2=4/7$ and $B=(v+(1+\sqrt2)m)/2$.

| Input | Bound |
|---|---:|
| $oo$ | $a$ |
| $To$ | $a/m=12/7$ |
| $Co$ | $B<15/14$ |
| $TT$ | $a/m^2=36/7$ |
| $TC$ | $\max\{B,(v+m)/\sqrt2\}/m$ |
| $CC$ | $(v^2+2mv+3m^2)/a=21/4$ |

For two singly occupied sites only opposite conduction spins hop. The sum of the two opposite-spin input amplitudes in modulus is at most $1$ by Cauchy–Schwarz on the local coefficient pairs. Each allows two hopping directions. For $Co$ or $CT_0$, the electron spin superposition gives one final opposite-spin product and one parallel product at the formerly charged site, each with amplitude of modulus $1/\sqrt2$. Resolving the former into $o,T_0$ gives $B$ before dividing by the incoming triplet weight, if present. For $CT_\pm$ the corresponding numerator is at most $\max\{m,(v+m)/\sqrt2\}$. This works for holes and doubles by exchanging the two conduction spins as appropriate. For $CC$ a hop requires one double and one hole. Opposite localized spins give one output with two opposite-spin products and one with two parallel products, for a weighted sum $((v+m)^2/2+m^2)/h^2$. Equal localized spins give $\sqrt2 m(v+m)/h^2$, at most the same by a square.

We will also need the part with a specified output $x$ forced to be $o$, **without** its $v$ factor. For one excited input endpoint the bound is $1/2$, since a $C$ at $x$ is necessary. For two excited input endpoints the bound is

$$
 P_*=\max\{1/(\sqrt2 m),(v+m)/a\}=35/12.
$$

Indeed $CT$ gives at most $1/(\sqrt2 m)$ and $CC$ gives at most $\max\{(v+m)/2,m/\sqrt2\}/h^2$. For both outputs forced to be $o$ without either $v$ factor, only $CC$ contributes, with bound $1/a$.

Set $M=12/7$ and $R=21/4$, the maxima for one and two excited inputs. By the table,

$$
 \|W_b\Omega\|_w\le a+2qM+(u+q^2)R\le 65/28. \tag{S5}
$$

The expression is convex in $u\in[0,r]$ and its maximum is at $u=r$. In particular a single creation term meeting both ends is counted at first order.

## 3. Existence and separation of the ground state

Require the image of $\Omega$ in (S4) to have only its vacuum coefficient. This gives the fixed point equation

$$
 s_X=-\frac{\lambda}{e_X}\sum_b \langle X|W_b|\Omega\rangle,\qquad X\ne\varnothing. \tag{S6}
$$

The right side preserves charge neutrality and translation invariance by covariance of (S4), with the same vacuum sign on both sides. By (S3), $e_X\ge3|X|/4$, and the $Nz/2$ edges, its norm is at most

$$
 |\lambda|\frac43\frac{z}{2}\frac{65}{28}\le\frac13
 \qquad\text{if}\quad |\lambda|\le\frac{14}{65z}.
$$

Brouwer's theorem on the closed ball of this finite-dimensional space, viewed as real even for complex coefficients, gives a fixed point. Thus $e^S\Omega$ is a half-filled eigenvector with vacuum amplitude one. Denote the scaled eigenvalue by $E$.

For the other columns commute (S4) past $a_X$ and subtract $E$. The result on $|X\rangle$ is exactly

$$
 e_X|X\rangle+
 \lambda\sum_{b\cap X\ne\varnothing}e^{-S_b}[V_b,a_X]e^{S_b}\Omega. \tag{S7}
$$

The vacuum column vanishes. We can drop the vacuum row and column, obtaining an operator $D$ whose eigenvalues account for the rest of the spectrum with algebraic multiplicity. All estimates below divide column norms by $w_X$.

If just $x$ of the edge is in $X$, the $V_b a_X$ term costs at most $M_x+qR$, with $M_T=12/7$ and $M_C=15/14$. Indeed a right creation touching $x$ is killed. In the $a_X V_b$ term, $x$ must come out of the hop in $o$ and is blocked for the left exponential. This costs at most $q/2+(u+q^2)P_*$. Together the cost is bounded by

$$
 M_x+q(R+1/2)+(u+q^2)P_*
 \ \le\ M_x+r(R+1/2)+r^2P_*
 \ \le\ \begin{cases}4 & (T),\\ 10/3 & (C).\end{cases}
$$

The middle bound follows from $P_*\le R+1/2$. If both ends are in $X$, the first term costs at most $R$ and the second at most $(u+q^2)/a\le r/a$. Their sum is $35/6$ or less, covered by the two endpoint allowances. All bounds ignore any additional killing from overlap outside the edge.

Write $n_T,n_C$ for the two counts in $X$. By column Gershgorin after diagonal weight scaling, every eigenvalue of $D$ lies in one of the discs

$$
 \left|w-e_X\right|\le|\lambda|z(4n_T+10n_C/3),
 \qquad e_X=n_T+3n_C/4,\qquad X\ne\varnothing. \tag{S8}
$$

Every disc is in the open right half-plane, including at the stated endpoint for $|\lambda|$. Thus $E$ is simple with strictly smallest real part. For positive real $\lambda$ we have found the unique ground state, necessarily a singlet by spin symmetry. Multiplying back by $J$ gives the full gap bound. In the half-filled block charged sites come in pairs, which gives the stronger bound $\delta$.

For $M^\alpha=\sum_x e^{iQ\cdot x} S_x^\alpha$ the expectation vanishes by singlet symmetry. The gap implies

$$
 \delta\sum_\alpha\langle(M^\alpha)^2\rangle
 \le\frac12\sum_\alpha\langle[M^\alpha,[H_L(J),M^\alpha]]\rangle
 =-J\sum_x\langle\mathbf S_x\cdot\mathbf s_x\rangle
 \le\frac34 JN.
$$

Only the on-site exchange contributes, with $\sum_\alpha[S^\alpha,[S^\alpha,S^\beta]]=2S^\beta$. This proves (S1) and the entire requested strong-coupling assertion.

## 4. A uniformly analytic triplet band

We now prove (S2). Work in the half-filled block of $D$. The construction above holds throughout the complex disc $|\lambda|<14/(65z)$. The simple eigenvalue with smallest real part and its eigenvector normalized at $\Omega$ are holomorphic there, by the local contour projection and uniqueness. So is $S$. Indeed the vector is $U\Omega$ for a unique polynomial $U=I+\sum_{X\ne\varnothing}u_X a_X$, and $S=\log U$ is a finite polynomial in $U-I$. The vacuum is invariant under spin rotations and the eigenvector is a singlet, since $\mathrm{SU}(2)$ has no nontrivial one-dimensional character. Hence $S$ and $D$ respect spin rotations, translations and lattice reflections. For a spatial symmetry the vacuum sign cancels under conjugation. We measure momentum relative to the reference, which is also the ground-state momentum.

Let $P$ project onto the one-triplet basis at scaled unperturbed energy $1$. Other unperturbed energies of $D$ are at least $3/2$. Write $D_0$ for the unperturbed diagonal. The column bound giving (S8) shows

$$
 \|(D-D_0)D_0^{-1}\|_w\le(40/9)z|\lambda|.
$$

On $|w-1|=1/5$ one has $\|D_0(w-D_0)^{-1}\|_w\le5$. For $|\lambda|\le\rho=1/(100z)$ the Neumann expansion of the resolvent therefore converges, with ratio at most $2/9$. Let $\Pi$ be its contour projection around $1$. Integrating the series and using $\|(w-D_0)^{-1}\|_w\le5$ gives $\|\Pi-P\|_w\le2/7$. Thus $P\Pi P$ is invertible on $P$, and the band is represented on $P$ by

$$
 F=P(D-I)\Pi P(P\Pi P)^{-1}. \tag{S9}
$$

More precisely, $P$ maps $\operatorname{ran}\Pi$ bijectively to $\operatorname{ran}P$ with inverse $\Pi P(P\Pi P)^{-1}$. In (S9) we have subtracted the band center $1$. The contour formula with factor $w-1$ gives $\|F\|_w\le(1/5)(9/7)(7/5)<1$. For real $|\lambda|\le\rho$ the discs (S8) also put all levels outside the band above it. The band has one spin triplet per momentum, by the intertwiner just given.

Spin symmetry and translations make $F$ a scalar convolution times the identity on the triplet spin index. The sublattice gauge transformation $c_x\mapsto e^{iQ\cdot x}c_x$ changes $\lambda$ to $-\lambda$, conjugates $S$ accordingly by uniqueness, and acts on $P$ by a scalar. Hence $F$ is even. For $F=\sum_{n\ge2,\ n\ {\rm even}}\lambda^n F_n$ let $f_{n,L}(y)$ denote the convolution kernel of $F_n$. By Cauchy's bound in the induced norm, since all weights on $P$ are equal,

$$
 \sum_y|f_{n,L}(y)|\le\rho^{-n}. \tag{S10}
$$

## 5. Coefficient, momentum and volume dependence

Write $D=D_0+\lambda D_1+\lambda^2 D_2+\cdots$ and use $S_1$ for the coefficient of $\lambda$ in $S$. We have

$$
 S_1\Omega=-\tfrac23\sum_b V_b\Omega,\qquad
 D_1|x,\alpha\rangle=\sum_{b\ni x}V_b|x,\alpha\rangle.
$$

Here $|x,\alpha\rangle$ denotes one triplet. The first identity uses the energy $3/2$ of the two charged sites. For the second, $a_{\{x,\alpha\}}V_b\Omega=0$ on incident edges in (S7). Thus $PD_1P=0$. Expanding (S9) to second order yields, with $\bar P=I-P$ on the quotient,

$$
 F_2=PD_2P-PD_1\bar P(D_0-1)^{-1}\bar P D_1P, \tag{S11}
$$

where the inverse is on $\bar P$. Indeed the first derivative of the inverse intertwiner from $P$ to the band is $-\bar P(D_0-1)^{-1}\bar P D_1P$, by expanding the contour resolvent.

In $PD_2P$, for $b\ni x$ the only returning term is $-a_{\{x,\alpha\}}V_b(S_1)_b\Omega$. The left creation in (S7) would meet the charged output of the first hop, while a pair on the right can disappear only on its own edge and is killed if the triplet is created there first. Hence $PD_2P=(2z/3)P$, since $\langle\Omega|V_b^2|\Omega\rangle=1$. In the second term of (S11) the intermediate energy is $3/2$, and the second hop must again be on the same edge to remove both charges. In (S7) the reversed order $a_XV_b\Omega$ vanishes for this charged pair. The contribution before the minus sign is therefore twice the sum of $V_b^2$ projected onto one triplet **on that edge**.

On two singly occupied sites $V_b^2=1-4\mathbf s_x\cdot\mathbf s_y$, since hopping annihilates the conduction triplet and maps the conduction singlet to a vector of norm $2$. In the orthonormal Cartesian triplet basis $2s^\alpha|o\rangle$ the projected matrix on the two ends has diagonal $1$, off-diagonal $-1$ and is scalar in spin. Thus for adjacency $A$,

$$
 F_2=(2z/3)I-2(zI-A)=2A-(4z/3)I. \tag{S12}
$$

To control the minimum even when momenta become arbitrarily close, we record the spatial range of the coefficients. Every order-$n$ term in (S6) comes from a connected family of at most $n$ edges containing its output support. This follows by induction from the outer hop and the lower-order creation terms in $S_b$, each meeting that hop. The family can include sites no longer excited in the output. In (S7) an order-$j$ insertion similarly adds at most $j$ connected edges meeting the *current* support, and its output is in their union with that support. All unperturbed resolvents and projections in the Neumann series are diagonal. Consequently a path from a one-triplet column at $0$ in (S9) stays in the radius-$n$ graph ball at order $n$, including for products in the inverse of $P\Pi P$ expanded about $I$. Indeed each successive family attaches to the union already reached. Empty configurations are dropped in the quotient. This proves

$$
 f_{n,L}(y)=0\quad\text{for }\operatorname{dist}(0,y)>n.
$$

For $L>2n+2$ the coefficients in this ball are independent of $L$. Its rooted lattice and local input states agree, all denominators concern just the excited sites, and the same products can be evaluated with the ball ordered first. Reordering the exterior cannot affect the resulting matrix elements between one-triplet states. This argument uses the even graded local products, so no sign from a periodic seam is omitted.

Let $F(k)$ denote the Fourier eigenvalue and $A(k)=2\sum_i\cos k_i$. Reflection symmetry gives $f_{n,L}(-y)=f_{n,L}(y)$. For a representative $y$ of graph length at most $n$,

$$
 1-\cos((k-Q)\cdot y)\le n^2\sum_i (1-\cos(k_i-Q_i))
 =\tfrac12 n^2(A(k)+z),
$$

by telescoping the phases along a shortest path. Using (S10)–(S12), for real $0<\lambda<\rho$ we get

$$
 F(k)-F(Q)\ \ge\ (A(k)+z)
 \left(2\lambda^2-\tfrac12\sum_{n\ge4} n^2(\lambda/\rho)^n\right).
$$

For all sufficiently small positive $\lambda$ at fixed $z$ the parenthesis is positive uniformly in $L$, and $Q$ is allowed on every even torus. This proves the unique minimizing momentum. At $Q$ the coefficients stabilize for $2n+2<L$ and the remaining tail is exponentially small in $L$ by (S10). Multiplying $1+F(Q)$ by $J$ gives (S2).

## 6. Staggered structure factor and pole weight

We give a quantitative check that the localized spin sees the triplet. Take $M=M^3$ from §3. Let $g$ be the normalized ground vector, $K=H_0+\lambda V-E$ in the physical half-filled space, and $\omega_j$ its positive eigenvalues for real $\lambda$ near zero. Put $p_j=N^{-1}|\langle j|M|g\rangle|^2$. Then, uniformly in $L$,

$$
 N m^2=3\sum_j p_j=\frac34+\frac{5z}{6J^2}+O_z(J^{-4}),\qquad
 p_*=\frac14-\frac{11z}{18J^2}+O_z(J^{-4}), \tag{S13}
$$

where $p_*$ is the combined weight in the triplet band. Momentum conservation restricts it to the triplet at relative momentum $Q$.

First, the odd moments $\sum_j p_j\omega_j^l$ for fixed positive odd $l$ are even analytic functions of $\lambda$ with a common disc and bound for all $L$ at fixed $l,z$. Indeed they equal $\langle g|B_l|g\rangle/N$ for

$$
 B_l=\tfrac12[M,\operatorname{ad}_{H_0+\lambda V}^{\,l} M],\qquad
 \operatorname{ad}_H A=[H,A],
$$

by inserting energy eigenvectors. This is a translation-invariant sum of bounded local terms. In the commutator expansion every added term meets the previous support, so support size, number of terms per site, and their weighted induced norms are bounded in terms of $l,z$ for $|\lambda|\le\rho$. Each term is even and charge neutral.

For detail on uniform analyticity, add $\eta B_l$ to the scaled Hamiltonian. For any term $B$ of support $Y$ the two exponentials restricted to creations meeting $Y$ have norms at most $\exp(|Y|r)$ each. Its contribution to the vacuum column is bounded by $e^{2|Y|r}\|B\|_w$, and to the commutator column divided by $w_X$ by twice this bound, zero if $Y\cap X=\varnothing$. Thus the right side norm in (S6) increases by at most $C_{l,z}|\eta|$ and the radii in (S8) by at most $C_{l,z}|\eta||X|$. Both bounds have strict slack on $|\lambda|\le\rho$. The same proof gives a simple analytic lowest-real-part eigenvalue for sufficiently small complex $|\eta|$ uniformly in $L$. Its value divided by $N$ is uniformly bounded by the vacuum estimate. Its derivative in $\eta$ at zero gives the stated moment for real $\lambda$, so Cauchy estimates and the sublattice gauge symmetry give the claim.

Set $R(u)=(u-1)(u-9/4)$. At fixed volume the vector $R(K^2)Mg$ vanishes through first order. In fact $g(0)=\Omega$, $g'(0)=-2V\Omega/3$ in the reference phase, $E'(0)=0$, and $[V,M]=0$. The vector $VM\Omega$ has energies $e=3/2,5/2$ under $H_0$, according as the edge meets the triplet or misses it. Differentiating the polynomial at $H_0$ on $M\Omega$ of energy $1$ gives the total derivative in each such sector as the corresponding component of $VM\Omega$ times

$$
 R(e^2)\left((e-1)^{-1}-2/3\right)=0.
$$

Consequently $\sum_j p_j\omega_j R(\omega_j^2)^2=O_z(\lambda^4)$ uniformly, since the sum is a combination of odd moments and its coefficients below order four vanish at each volume.

This also gives uniform expansions through second order for the two weights in (S13). To see this, take the function $f(\omega)=1$ for total weight, or $f(\omega)=\mathbf1_{\omega<5/4}$ for band weight. By (S8) on $|\lambda|\le\rho$ the band lies below $5/4$ and all other positive energies are at least $7/5$. Let $q$ be the cubic matching $f(\sqrt u)/\sqrt u$ and its first derivative at $u=1,9/4$. For $\omega\ge1/2$,

$$
 |f(\omega)-\omega q(\omega^2)|\le C\omega R(\omega^2)^2,
$$

by the double zeros and polynomial growth. Summing reduces each weight to odd moments up to a uniform $O_z(\lambda^4)$ error. It remains to calculate its first coefficients at fixed volume.

For distinct $x,y$ the order-$\lambda^2$ term of $\langle\mathbf S_x\cdot\mathbf S_y\rangle$ vanishes unless $b=xy$ is an edge. In the product of first derivatives, the two charge configurations must coincide and both spins must be on that edge. In the second derivative against $\Omega$ only a return to singly occupied sites with triplets at $x,y$ contributes, requiring the same edge twice. The coefficient of this two-triplet vector in $g$ is the projection of $V_b^2\Omega/3$ at order two, by the intermediate and final denominators $3/2,2$. Hence with $O=\mathbf S_x\cdot\mathbf S_y$ the edge coefficient is

$$
 \tfrac49\langle\Omega|V_b O V_b|\Omega\rangle+
 \tfrac23\langle\Omega|O V_b^2|\Omega\rangle=-5/6.
$$

Both matrix elements are $-3/4$ by $[V_b,O]=0$, the formula for $V_b^2$ in §5 and $\langle o|S^\alpha s^\beta|o\rangle=-\delta_{\alpha\beta}/4$. Each oriented edge has staggered sign $-1$ and the diagonal is $3/4$, giving the first formula of (S13).

Finally let $\mathcal P$ be the physical orthogonal band projection, and $P_e$ the energy-$e$ projector of $H_0$. The derivative of $(I-\mathcal P)Mg$ at zero is

$$
 \sum_{e=3/2,5/2}\left((e-1)^{-1}-2/3\right)P_eVM\Omega,
$$

since differentiating the contour projection gives $P_e\mathcal P'(0)M\Omega=(1-e)^{-1}P_eVM\Omega$. Only $e=3/2$ survives. For this component only the two triplet amplitudes at an edge matter. They are opposite, each of modulus $1/2$, so the matrix for $V_b^2$ in §5 gives unit squared norm per edge. Distinct edges have orthogonal charge configurations. The weight outside the band therefore has quadratic coefficient $(4/3)^2 z/2=8z/9$, proving the second formula of (S13) by subtraction.
