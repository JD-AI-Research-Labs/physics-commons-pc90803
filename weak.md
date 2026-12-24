# Weak coupling on the square lattice

We prove a leading energy asymptotic and quantitative staggered order on growing length scales in [PC-90803](https://github.com/OpenRSI-Foundation/physics-commons/issues/5824). The estimates use the quantum spins themselves. No static approximation to their dynamics is assumed.

Use the half-filled even $L\times L$ torus of the proposal. Set $N=L^2$, $Q=(\pi,\pi)$, $\gamma_x=e^{iQx}$, $\ell=\log(1/J)$. All estimates below apply for sufficiently small $J>0$. Write $o_L(1)$ for an error going to zero **at fixed $J$**, uniformly in any indicated momentum or block. Let $E_L(J)$ be the ground energy in the half-filled sector and use normalized ground-state expectation.

## Results

We obtain
$$
 \frac{E_L(J)-E_L(0)}{N}
 =-\frac{J^2\ell^2}{64\pi^2}+O(J^2\ell)+o_L(1).               \tag{W1}
$$
With $D$ any nonempty set of sites of diameter at most $R\ge1$ in the periodic metric and $JR<1$, put
$$
 m_D^2=\left\langle \left|\frac1{|D|}\sum_{x\in D}\gamma_x\mathbf S_x\right|^2\right\rangle .
$$
Here the square is the sum of the three component squares. We show
$$
 \frac14-\frac{C\ell}{\log^2(1/(JR))}-o_L(1)
 \ \le\ m_D^2\ \le\ \frac14+\frac1{|D|}.                       \tag{W2}
$$
Thus any square of side $\lfloor J^{-\alpha}\rfloor$ with $0<\alpha<1$ has limiting squared moment $1/4$ as $J\downarrow0$ after taking either thermodynamic limit inferior or superior. We also obtain a bound on the half-filled spin gap
$$
 \limsup_{L\to\infty}\Delta_s(L;J)
 \ \le\ C J^4\ell^2 \exp(C\sqrt\ell).                            \tag{W3}
$$
The scale $R$ in (W2) cannot be set equal to an arbitrarily large $L$ at a fixed coupling. The main question of order at fixed $J$ over the whole torus remains open here.

## 1. The energy comparison

Use the dispersion $\varepsilon$, regularized energy $a(k)=\max(J,|\varepsilon(k)|-3J)$ and kernel $\chi$ in [the nesting lemma](nesting.md). Define
$$
 \widehat S^i(q)=N^{-1}\sum_x e^{-iqx} S_x^i,\qquad
 \mu_L(q)=\sum_{i=1}^3\left\langle\widehat S^i(q)^*\widehat S^i(q)\right\rangle.
$$
This measure on the momentum grid has total mass $3/4$ by Parseval. The key inequalities are
$$
 -\frac{J^2}2\int\chi(q)\,d\mu_L(q)-CJ^2\ell-o_L(1)
 \ \le\ \frac{E_L(J)-E_L(0)}{N}
 \le -\frac{J^2}8\chi(Q)+CJ^2\ell+o_L(1).                       \tag{W4}
$$
The integral against $\mu_L$ is a sum. The two sides have matching leading terms after a spin constraint in Section 2.

### Upper bound

Use the localized product state with $S_x^3=\gamma_x/2$ and the half-filled electron ground state in its staggered field. At each pair $k,k+Q$ and each electron spin the energies are $\pm\sqrt{\varepsilon(k)^2+(J/4)^2}$. Filling the negative branches puts exactly $N$ electrons on the torus, including for zero modes of the original band. The difference in energy per site in the limit is
$$
 -\int_{\mathbb T^2}(\sqrt{\varepsilon(k)^2+(J/4)^2}-|\varepsilon(k)|)\,\frac{dk}{(2\pi)^2}.
$$
For $|\varepsilon|>4J$ the integrand before the minus sign equals $J^2/(32|\varepsilon|)+O(J^3/|\varepsilon|^2)$. Else it is at most $J/4$. Formula (N2) and the comparison of $a^{-1}$ and $|\varepsilon|^{-1}$ prove the stated bound.

### Lower bound with noncommuting spin coefficients

Electron labels include spin. Use the Fourier convention $c_{x\sigma}=N^{-1/2}\sum_k e^{ikx}c_{k\sigma}$. In the Fock space use particles $b_{p\sigma}=c_{p\sigma}$ for $p\in P=\{\varepsilon\ge0\}$ and holes $d_{q\tau}=c_{q\tau}^\dagger$ for $q\in M=\{\varepsilon<0\}$. This is an operator change on the full Fock space. All energy expectations can be taken in the required sector. Let $n_{\rm ex}$ count particles and holes and write
$$
 A_{p\sigma,q\tau}=\frac{1}{2N}\sum_x e^{i(q-p)x}\sum_i\sigma^i_{\sigma\tau} S_x^i .
$$
The exchange term divided by $J$ is the electron bilinear with coefficient $A$ over all momenta. Its two same-side blocks after normal ordering are bounded below by $-3 n_{\rm ex}/4$. Indeed each matrix of spin operators acting on a single electron and the entire localized spin space is a compression of the site-diagonal matrix $\sum_i \sigma^i S_x^i/2$ of norm $3/4$. For the holes one uses minus the transpose in the electron indices only, again of norm at most $3/4$ by conjugation of the transposed Pauli matrices by $\sigma^2$ and complex conjugation of the spatial Fourier basis. The contraction is zero by the spin trace. The quadratic form bound follows by applying the operator matrix to the vector of annihilated states. The kinetic energy above $E_L(0)$ counts the same excitations with weights $|\varepsilon|$.

For any normalized vector $\psi$ split the expectation of the pair-creation term
$\sum_{p\in P,q\in M} b_p^\dagger A_{pq}d_q^\dagger$
in the proportions $a_p/(a_p+a_q)$ and $a_q/(a_p+a_q)$, with $a_p=a(p)$ and spin indices suppressed in sums. In the second term interchange the two creators, including the minus sign. Completing a square for each particle and hole shows that the expectation of the pair term times $J$ plus its adjoint is bounded below by minus the excitation energy with weights $a$ and minus
$$
 J^2\left[
 \sum_p a_p\left\|\sum_q \frac{A_{pq}}{a_p+a_q} d_q^\dagger\psi\right\|^2
 +\sum_q a_q\left\|\sum_p \frac{A_{pq}}{a_p+a_q} b_p^\dagger\psi\right\|^2
 \right].                                                       \tag{W5}
$$
We now give the required upper bound on the bracket.

In the first square put $L_{pq}=A_{pq}/(a_p+a_q)$. Using the anticommutation relations gives the contraction $\sum_{p,q}a_p\langle L_{pq}^\dagger L_{pq}\rangle$ and
$$
 -\sum_{p,q,r} a_p\langle d_r^\dagger L_{pq}^\dagger L_{pr} d_q\rangle .
$$
Interchanging the two $L$ factors in this last expression gives a nonpositive term, the negative weighted squared norm of $\sum_q L_{pq}^\dagger d_q\psi$. The interchange costs at most $3\langle n_d\rangle/(16J)$, where $n_d$ counts holes.

To check the cost, fix the momentum $p$ and sum its two spin labels. The matrix in row $(r,\rho)$ and column $(q,\tau)$ of commutators of the unweighted coefficients is
$$
 \sum_\sigma[A_{p\sigma,q\tau}^\dagger,A_{p\sigma,r\rho}]
 =\frac{1}{4N^2}\sum_x e^{i(r-q)x}\sum_{ij}
             (\sigma^i\sigma^j)_{\tau\rho}[S_x^i,S_x^j].
$$
It is a compressed Fourier transform of site-diagonal blocks of norm at most $3/(4N)$, since each of the six nonzero summands involves one Pauli product and one spin of norm $1/2$. Weighting the rows and columns by $\sqrt{a_p}/(a_p+a_q)$ with their respective indices costs a factor at most $1/(4J)$ in norm. Sum over at most $N$ values of $p$ and use the vector of annihilated states. For the other square interchange the roles of the momenta. The spin sum then gives the product in the reverse order, with the same bound, and the cost is at most $3\langle n_b\rangle/(16J)$.

The combined contractions, with spin sums evaluated by $\operatorname{tr}(\sigma^i\sigma^j)=2\delta_{ij}$, give
$$
 \sum_{p,q}\frac{\langle A_{pq}^\dagger A_{pq}\rangle}{a_p+a_q}
 =\frac{N}{2}\sum_k\chi_L(k)\mu_L(k),
$$
using the finite-grid version of the nesting kernel with zero modes on the particle side. On $|\varepsilon|\ge4J$ the kinetic weight left after paying $a$ is $3J$, sufficient for both the same-side terms and the commutator costs. On the remaining modes the shortfall is at most $2J$ per spin label. Their density is $O(J\ell)+o_L(1)$ by (N2). This proves the lower half of (W4) by uniform convergence of the grid kernel. The calculation applies to mixed states by averaging, in particular to the normalized ground projection.

## 2. At most one quarter of the weight can concentrate

For any set $D$ of $n$ sites let $\mathbf A,\mathbf B$ be the total localized spins on its two sublattices, of respective sizes $n_A,n_B$. Then
$$
 (\mathbf A-\mathbf B)^2=2\mathbf A^2+2\mathbf B^2-(\mathbf A+\mathbf B)^2
 \le n^2/4+n.
$$
Indeed at fixed spins $a,b$ the maximum is $(a+b)^2+2(a+b)-|a-b|$, using the smallest total spin $|a-b|$. This is at most the claimed bound since $a+b\le n/2$. This gives the upper half of (W2).

Translation invariance of the ground expectation gives
$$
 m_D^2=\int |f_D(q-Q)|^2\,d\mu_L(q),\qquad f_D(k)=\frac{1}{n}\sum_{x\in D}e^{ikx}.
$$
For a square of side $b$ and $\operatorname{dist}(q,Q)\le r$, the integrand is at least $1-b^2r^2$ by averaging the cosines for site pairs. Taking $b=\lfloor r^{-1/2}\rfloor$ at small $r$ yields
$$
 \mu_L\{\operatorname{dist}(q,Q)\le r\}\le\frac14+Cr
                     \quad(L^{-2}\le r\le1).                    \tag{W6}
$$
This estimate alone contains no lower bound on the mass. To use it, let $\nu_L\le\mu_L$ consist of the innermost mass $1/4$ in distance to $Q$, splitting a tie if necessary. The remaining measure $\lambda_L=\mu_L-\nu_L$ has mass within $r$ bounded by $C(r+L^{-2})$ for all $0\le r\le1$. By (N1),
$$
 \int\chi(q)\,d\lambda_L(q)\le C\ell+o_L(1).
$$
Indeed use the bound $C\ell\log(2/r)$ on successive dyadic shells up to distance one, with a constant multiple of $\ell$ farther out. Stop at radius of order $1/L$ and use $\chi(Q)=O(\ell^2)$ within. The bound also follows by summing $\sum_{j\ge0}(j+1)2^{-j}<\infty$ for the main term on the shells.

Combining this with (W4) gives
$$
 0\le\int(\chi(Q)-\chi(q))\,d\nu_L(q)\le C\ell+o_L(1).
$$
It follows that the two energy bounds in (W4) give (W1), and the loss estimate in (N1) implies
$$
 \int \log_+^2(\operatorname{dist}(q,Q)/J)\,d\nu_L(q)
          \le C\ell+o_L(1).                                      \tag{W7}
$$
This is where using only the innermost quarter avoids a logarithmic loss from the other spin fluctuations.

## 3. Length scales and gap

For a set of diameter at most $R$, let $b=\log(1/(JR))>0$. Write $d=\operatorname{dist}(q,Q)$. Then
$$
 1-|f_D(q-Q)|^2\le\min(1,R^2d^2)
      \le\frac{(1+\log_+(d/J))^2}{b^2}.
$$
For the last step, when $y=\log_+(d/J)<b$ use $be^{y-b}\le y+1$. Integrate against $\nu_L$ and use positivity of the other measure to get the lower half of (W2). In the uninformative range of very small $b$, use positivity alone, so the error can be taken uniform.

Next take a square of side $\lfloor J^{-1}\exp(-A\sqrt\ell)\rfloor$ with $A$ a sufficiently large absolute constant. Its squared moment stays above $1/8$ for sufficiently small $J$ and sufficiently large $L$ depending on $J$. We use here the [singlet and uniqueness theorem of Tsunetsugu](https://doi.org/10.1103/PhysRevB.55.3042) for the half-filled bipartite Kondo lattice as in the proposal. Each component of $\mathbf M_D=\sum_{x\in D}\gamma_x\mathbf S_x$ applied to the ground vector lies in the spin-one space (or is zero), and leaves the electron number unchanged. Hence
$$
 \Delta_s(L;J)\, n^2m_D^2\le
 \tfrac12\sum_i\langle[M_D^i,[H,M_D^i]]\rangle
 =-J\sum_{x\in D}\langle\mathbf S_x\cdot\mathbf s_x\rangle.
$$
The equality uses the local spin commutators and the commutation with the hopping. Translation invariance makes the exchange expectation constant. By the variational principle it is at least $(E_L(2J)-E_L(J))/(JN)$ per site, hence at least $-CJ\ell^2-o_L(1)$ by (W1). Dividing by $n^2m_D^2$ proves (W3).

One further consequence is the exchange expectation itself. Apply the same two variational comparisons with $(1\pm h)J$ in place of $2J$, where $h=\ell^{-1/2}$. The secants of the leading term differ from its derivative by $O(hJ\ell^2)$ and the two errors in (W1) cost $O(J\ell/h)$. Therefore
$$
 \langle\mathbf S_x\cdot\mathbf s_x\rangle
 =-\frac{J\ell^2}{32\pi^2}+O(J\ell^{3/2})+o_L(1).
$$
In particular the localized spins have small on-site exchange in this limit even though their mutual staggered correlations nearly saturate (W2).

## 4. Locating the low-energy response

One may sharpen (W3) to a bound at relative momentum $Q$. For this we use the staggered sign of the localized-spin correlator. For context see [Shen's sign theorem](https://doi.org/10.1103/PhysRevB.53.14252). Here is a direct derivation of the sign needed here, using uniqueness and the singlet property above.

Represent each localized spin by two auxiliary fermion modes $f$ constrained to one particle per site. This realizes its spin matrices as the usual spin bilinears, commuting with the conduction bilinears. Transform down spins only by
$$
 c_{x\downarrow}\mapsto\gamma_x c_{x\downarrow}^\dagger,\qquad
 f_{x\downarrow}\mapsto-\gamma_x f_{x\downarrow}^\dagger .
$$
Order all up modes before all down modes. In the half-filled spin-zero-component sector each side now has $N$ fermions among $2N$ orbitals. Use real occupation bases and represent vectors by coefficient matrices $W$, with row for up and column for transformed down. The local constraint means that the two $f$ occupation patterns agree wherever $W$ is nonzero. Thus $W$ is block diagonal, with square blocks.

The hopping is identical on each side by bipartiteness. The longitudinal exchange on the constrained subspace is the sum, over the two sides, of
$(J/2)\sum_x(n_{fx}-1/2)(n_{cx}-1/2)$.
The original spin flip $S_x^+s_x^-$ becomes $-K_x\otimes K_x$, where $K_x=f_x^\dagger c_x$ on one side. This follows by reordering the two up operators together and applying the displayed signs. Both $K_x$ and its transpose are real in the chosen bases. The transformed Hamiltonian thus acts as
$$
 W\longmapsto D W+W D-\tfrac J2\sum_x(K_x W K_x^\top+K_x^\top W K_x)
$$
with a real symmetric one-side operator $D$. This action preserves the constraint and commutes with taking adjoints. Choose the unique ground matrix Hermitian. Replacing it by $|W|$ preserves the constraint, norm and contribution of $D$. For any matrix $K$ the trace $\operatorname{tr}(W K W K^\dagger)$ can only increase under this replacement, by expanding in an eigenbasis of $W$. Therefore a positive semidefinite ground matrix exists.

In these variables $S_x^+S_y^-$ becomes $\gamma_x\gamma_y F\otimes F$, where $F=f_x^\dagger f_y$, including the case $x=y$. The two minus signs in the transformation cancel. Hence
$$
 \gamma_x\gamma_y\langle S_x^+S_y^-\rangle
   =\operatorname{tr}(W F W F^\dagger)\ge0 .
$$
By spin symmetry, $\gamma_x\gamma_y\langle\mathbf S_x\cdot\mathbf S_y\rangle\ge0$. This gives $\mu_L(Q)\ge\mu_L(q)$ at every momentum.

For the square $D$ in the proof of (W3), Parseval gives
$$
 \tfrac18\le m_D^2\le\mu_L(Q)\sum_q|f_D(q-Q)|^2
                 =\frac Nn\,\mu_L(Q).
$$
Thus the staggered structure factor $N m^2(L;J)=N\mu_L(Q)$ is at least $c_0 J^{-2}\exp(-C\sqrt\ell)$ with an absolute $c_0>0$ for large enough $L$. Apply the same double commutator to the full staggered spin $\mathbf M_{\Lambda_L}$. Its three components on the ground vector have relative momentum $Q$ and total squared norm $N^2\mu_L(Q)$. This proves (W3) even for the minimum spin-one excitation at that relative momentum with nonzero localized-spin matrix element.

## 5. Two-point correlations at growing separations

For each fixed $0<\alpha<1$ and distinct sites of separation at most $J^{-\alpha}$, uniformly,
$$
 \gamma_x\gamma_y\langle\mathbf S_x\cdot\mathbf S_y\rangle
       =\tfrac14+O_\alpha(\ell^{-1/2})+o_L(1).                   \tag{W8}
$$
On the same sublattice the error improves to $O_\alpha(\ell^{-1})+o_L(1)$.

Indeed for two distinct sites on one sublattice define $d(x,y)=1/4-\langle\mathbf S_x\cdot\mathbf S_y\rangle$ and put $d(x,x)=0$. This is nonnegative and equals one quarter of $\|(1-P_{xy})\psi\|^2$ for the ground vector $\psi$ and the transposition $P_{xy}$ of the two localized spins. On one color of a square of side $\lceil 20J^{-\alpha}\rceil$, the mean of $d(x,y)$ over ordered pairs is $O_\alpha(1/\ell)+o_L(1)$ by (W2), including the correction of one half per diagonal pair in the spin sum. Every displacement of that color with sup norm at most $8J^{-\alpha}$ occurs with multiplicity at least a constant times the area. Thus the sum of the corresponding translation-invariant deficits is bounded by the same area times $O_\alpha(1/\ell)+o_L(1)$.

For same-color sites at sup distance at most $4J^{-\alpha}$ choose an intermediate site $z$ distinct from both endpoints, of that color within $2J^{-\alpha}$ of the first. There are order $J^{-2\alpha}$ choices and both displacements fall in the preceding range. Averaging gives a choice with $d(x,z)+d(z,y)=O_\alpha(1/\ell)+o_L(1)$. Now use $P_{xy}=P_{xz}P_{zy}P_{xz}$ and the triangle inequality for the changed vector to prove the same bound on $d(x,y)$.

For opposite colors, each pair in a square of side $\lceil 2J^{-\alpha}\rceil$ can be compared with any other pair there by at most two same-color transpositions. The expectations differ by $O_\alpha(\ell^{-1/2})+o_L(1)$ using the just-proved vector estimate and the spin operator norm. On the other hand, (W2), including its upper estimate, and the same-color bound show that the average opposite-color correlator in the square equals $-1/4+O_\alpha(1/\ell)+o_L(1)$. Translate the square to contain the given pair. This proves (W8).
