# A uniform one-sided nesting estimate

This lemma concerns the conduction band in [PC-90803](https://github.com/OpenRSI-Foundation/physics-commons/issues/5824). For context, the singular static response at the nesting vector enters the weak-coupling mean-field discussion in [Assaad, p. 2](https://arxiv.org/pdf/cond-mat/9904178). The estimates below refer to the specific regularized integral defined here. By themselves they do not prove an atom in the spin structure factor at fixed coupling.

Give the momentum torus $\mathbb T^2=(\mathbb R/2\pi\mathbb Z)^2$ its normalized Haar measure $d\mu=dk/(2\pi)^2$ and periodic Euclidean distance. Write
$$
 \varepsilon(k)=-2(\cos k_1+\cos k_2),\quad
 Q=(\pi,\pi),\qquad a(k)=\max\{J,|\varepsilon(k)|-3J\},
$$
$$
 \chi(q)=\int_{\varepsilon(k)>0,\ \varepsilon(k-q)<0}
 \frac{d\mu(k)}{a(k)+a(k-q)} .
$$
Let $0<J\le1/8$, $\ell=\log(1/J)$ and $\log_+ x=\max(0,\log x)$, with $\log_+0=0$. All constants below are absolute. Uniformly in $q$, with $R=\operatorname{dist}(q,Q)$,
$$
 \begin{aligned}
 0\le\chi(q)&\le\chi(Q)=\frac{\ell^2}{8\pi^2}+O(\ell),\\
 \chi(q)&\le C\ell\log(2/r)\qquad(0<r\le1,\ R\ge r),\\
 \chi(Q)-\chi(q)&\ge
 \frac{\log_+^2(R/J)}{8\pi^2}-C\ell .
 \end{aligned}                                                    \tag{N1}
$$
In particular the coefficient in the last line can be the full leading coefficient in the first. The proof gives a more precise directional formula below.

## Band measure and the maximum

For independent uniform angles $x,y$ modulo $2\pi$, take $k=(x+y,x-y)$. The map is a surjective homomorphism of degree two, so the normalized measure pushes forward to $\mu$. Now
$$
 \varepsilon(k)=-4\cos x\cos y,\qquad X=|\cos x|,\quad Y=|\cos y|.
$$
Each of $X,Y$ has density $2w(s)/\pi$ on $(0,1)$, with $w(s)=(1-s^2)^{-1/2}$. For $0<\delta\le1/2$ this gives
$$
 \begin{aligned}
 \mu\{|\varepsilon|\le\delta\}
   &=\frac{\delta}{\pi^2}\log(1/\delta)+O(\delta),\\
 \int_{|\varepsilon|>\delta}\frac{d\mu}{|\varepsilon|^2}
   &\le C\delta^{-1}\log(1/\delta),\\
 \int_{|\varepsilon|>\delta}\frac{d\mu}{|\varepsilon|}
   &=\frac{1}{2\pi^2}\log^2(1/\delta)+O(\log(1/\delta)).
 \end{aligned}                                                    \tag{N2}
$$
Indeed $\int_0^1(w(s)-1)\,ds/s<\infty$ and $\int_0^b w(s)\,ds\le\pi b/2$ for $0\le b\le1$. On $XY\le t=\delta/4$ replacing $w(X)w(Y)$ by 1 costs $O(t)$ in area, by expanding the difference as $(w(X)-1)w(Y)+(w(Y)-1)$ and integrating first in the other variable. The unweighted area is $t(1+\log(1/t))$. Dyadic shells give the second bound. For the third, on $XY>t$ the same replacement with measure $dX\,dY/(XY)$ costs $O(\log(1/t))$, since the integral of each remaining weight divided by its variable from $t$ to 1 is $O(\log(1/t))$. The unweighted integral is $\tfrac12\log^2(1/t)$.

For positive $a,b$ use $(a+b)^{-1}\le(a^{-1}+b^{-1})/4$. After shifting the second integral, dropping the other sign condition from each gives
$$
 \chi(q)\le\tfrac14\int a^{-1}d\mu=\chi(Q).
$$
Equality at $Q$ uses $\varepsilon(k-Q)=-\varepsilon(k)$ and the nullity of the zero set. The factor $1/4$ accounts for both the one-sided sign condition and the denominator $2a$. On $|\varepsilon|>4J$ we have $0\le a^{-1}-|\varepsilon|^{-1}\le 12J/|\varepsilon|^2$. Below the threshold $a=J$. Hence (N2) gives the first line of (N1), and the replacement
$$
 a^{-1}\ \longrightarrow\ \mathbf 1_{\{XY>J\}}/(4XY)
$$
costs $O(\ell)$ in the integral over **any** measurable subset.

## Dependence on momentum

Choose a lift of $q$ and reduce its two diagonal coordinates as
$$
 (q_1+q_2)/2=n_1\pi+\alpha,\qquad
 (q_1-q_2)/2=n_2\pi+\beta,\qquad
 |\alpha|,|\beta|\le\pi/2.
$$
Write $d_1=|\alpha|$, $d_2=|\beta|$, $b_i=\min(1,2d_i)$ and
$$
 L_i=\log_+(b_i/J),\qquad L_{12}=\log_+(b_1b_2/J).
$$
Away from ties the parity of $n_1+n_2$ is unchanged by a different lift. In a tie either nearest integer may be used, since then at least one $b_i=1$. We claim
$$
 \chi(q)=
 \begin{cases}
 \displaystyle\frac{\ell^2-L_1^2-L_2^2+L_{12}^2}{8\pi^2}+O(\ell),
     &n_1+n_2\text{ odd},\\
 O(\ell), &n_1+n_2\text{ even}.
 \end{cases}                                                       \tag{N3}
$$

To prove this, put $X'=|\cos(x-\alpha)|$, $Y'=|\cos(y-\beta)|$. First discard the two strips $X\le2d_1$ or $Y\le2d_2$. Their total contribution to $\chi$ is $O(\ell)$. For the first strip with $d_1>0$, its measure in $x$ is at most $C d_1$, and
$$
 \max(X,X')\ge\tfrac12 |\sin\alpha|\ge d_1/\pi
$$
by the sine difference formula. Also $a(k)\ge (J+|\varepsilon(k)|)/5$. At each fixed $x$, according to which cosine is larger, the reciprocal denominator is bounded by $C/(J+d_1Y)$ or $C/(J+d_1Y')$. Either bound integrates in $y$ to at most
$$
 \frac C{d_1}\log(1+d_1/J).
$$
This follows by splitting the cosine density at $1/2$ and using $d_1/(J+d_1)\le\log(1+d_1/J)$. The strip for $d_1=0$ is null. The second strip obeys the same estimate with the variables exchanged.

On the remaining set $\mathcal R=\{X>2d_1,\ Y>2d_2\}$ neither reduced shift reverses the sign of its cosine. Therefore $\varepsilon(k-q)$ and $\varepsilon(k)$ have the same sign for even parity, and opposite signs for odd parity. In the odd case we may replace the denominator by $2a(k)$ at integrated cost $O(\ell)$. Indeed $|X'-X|\le d_1$, $|Y'-Y|\le d_2$, and the cutoff is Lipschitz in the absolute energy, giving on $\mathcal R$
$$
 \left|\frac1{a(k)+a(k-q)}-\frac1{2a(k)}\right|
 \le \frac{C}{J+XY}\left(\frac{d_1}X+\frac{d_2}Y\right).
$$
For the first summand integrate first in $y$ as above. The remaining estimate uses $d_1\int_{2d_1}^1 w(X)\,dX/X^2\le1/2$ for $0<2d_1<1$. A zero numerator contributes zero, and an empty region needs no estimate. The second summand is identical after exchange.

The set $\mathcal R$ and $a(k)$ are invariant under $x\mapsto x+\pi$, which reverses the energy sign. Thus for odd parity
$$
 \chi(q)=\frac14\int_{\mathcal R}\frac{d\mu}{a(k)}+O(\ell)
 =\frac1{4\pi^2}\int_{\substack{X>b_1,\ Y>b_2\\XY>J}}
       \frac{dX\,dY}{XY}+O(\ell),
$$
using the two replacements justified in the proof of (N2) and just after it. In $(-\log X,-\log Y)$ the original triangle has area $\ell^2/2$. Removing the two pieces beyond the coordinate cutoffs and adding back the intersection gives (N3).

For odd parity, $R=\sqrt{2(d_1^2+d_2^2)}$, since $q-Q$ is represented by $(\alpha+\beta,\alpha-\beta)$ in $[-\pi,\pi]^2$. Thus $\max_i b_i\ge\min(1,R)$. As $L_{12}\le\min_i L_i$, the loss in (N3) is at least $\max_i L_i^2/(8\pi^2)-O(\ell)$. Since $R\le\sqrt2\pi$, this proves the third line of (N1), also for even parity by its $O(\ell)$ estimate. If $R\ge r$ with $0<r\le1$, use $\ell^2-\log_+^2(r/J)\le2\ell\log(1/r)$ to obtain the second line.

## Even finite tori

Use the normalized sum over $(2\pi/L)(\mathbb Z/L\mathbb Z)^2$, counting zero energies on the nonnegative side, so the signs defining $\chi_L$ are $\varepsilon(k)\ge0$, $\varepsilon(k-q)<0$. Then, at fixed $J$,
$$
 \sup_q|\chi_L(q)-\chi(q)|\le C\left(\frac1{JL}+\frac1{J^2L}\right).
$$
Indeed the zero sets are a fixed number of straight segments up to periodic translation. Only $O(L)$ grid cells meet either boundary, uniformly in $q$. On these cells use the bound $1/(2J)$, and elsewhere use the Lipschitz bound $C/J^2$. This gives (N1) and (N3) for the sums with an additional uniform $o_L(1)$ at fixed $J$. For grid momenta the reciprocal inequality also gives directly
$$
 \chi_L(q)\le\frac1{4L^2}\sum_k a(k)^{-1}
 =\chi_L(Q)+\frac{2L-2}{4JL^2}.
$$
The correction counts the union of the two zero lines $k_1\pm k_2=\pi$ modulo $2\pi$, with their two intersections. The continuum maximum comparison is therefore used with a vanishing correction at finite size. The estimates in (N2) pass to normalized sums with $o_L(1)$ at each fixed $\delta$, by Riemann integrability. These statements take the thermodynamic limit first.
