# A sharp core inequality via number prefixes

Use $T,h,f_n=T e_n$ from [the isometry argument](isometry.md) after centering, and write $V=\|ah\|^2$. Set
$$
 E_n=\|a f_n\|^2,\quad b_n=|\langle h,a^\dagger f_n\rangle|^2,\quad
 d_n=(\sqrt{n+2}-\sqrt{n+1})^2,\qquad w_n=1-\sqrt{(n+1)/(n+2)}.
$$
Then $\sum b_n=V$ since the $f_n$ span $h^\perp$ and $\langle h,ah\rangle=0$. For every $k\ge0$,
$$
 \sum_{n=0}^k(E_n-n-1)\ge -V .
$$
Indeed the orthonormal list $h,f_0,\ldots,f_k$ has number trace at least $0+1+\cdots+(k+1)$, by expanding in the number basis: the occupations are at most one and sum to $k+2$.

## Creation, rather than annihilation

Use the creation commutator in (5). Since $f_{n+1}\perp h$, we have
$$
 \begin{aligned}
 \|A_+e_n\|^2&=\|\sqrt{n+1} f_{n+1}-a^\dagger f_n\|^2\\
 &\ge n+1+E_n+1-2\sqrt{(n+1)(E_n+1-b_n)}\\
 &\ge d_n+w_n(E_n-n-1)+(1-w_n)b_n .
 \end{aligned}
$$
Use the upper tangent of the square root at $n+2$. The choice of creation is essential for this estimate: $0<w_n\le w_0<1/2$, and the leakage into the missing direction has coefficient at least $1-w_0$.

On a radius-$R$ disk the coherent resolution has diagonal weights
$$
 p_n(R)=\int_0^{R^2} e^{-x}x^n/n!\,dx=\Pr\{\operatorname{Poisson}(R^2)>n\}
$$
by angular integration. They decrease with $n$, as do $w_n$. Summation by parts and the prefix bound give
$$
 \int_{B_R}\|\partial_z C\|^2\,\frac{d^2z}{\pi}
 \ge\sum_{n\ge0}p_n(R)d_n-w_0 V+(1-w_0)\sum_{n\ge0}p_n(R)b_n .
$$
All sums at fixed $R$ converge by factorial decay and $E_n=O(n+1)$ from the commutator bound. Therefore the excess above the first sum has limit inferior at least $(1-2w_0)V$. The unilateral shift $e_n\mapsto e_{n+1}$ attains the first sum exactly with $V=0$.

## Restoring both derivatives

Set
$$
 c_{\rm core}=\frac{\gamma_{\rm E}}4+\sum_{n\ge0}\left(d_n-\frac1{4(n+1)}\right),
$$
with Euler's constant $\gamma_{\rm E}$. The series is absolutely convergent by rationalizing the square root difference. Then
$$
 \sum p_n(R)d_n=\tfrac12\log R+c_{\rm core}+o(1).
$$
Indeed the harmonic part is one quarter of the expected harmonic number of a Poisson variable of mean $R^2$. This expectation is $\log(R^2)+\gamma_{\rm E}+o(1)$: on deviations at most $(R^2)^{3/4}$ use the uniform harmonic asymptotic, and on the complement use Cauchy–Schwarz with the exponential Poisson tail (or use the integral for $p_n$ to integrate $(1-e^{-x})/x$). The summable remainder passes by dominated convergence.

Along a sequence $R\to\infty$, the integrated difference of $\partial_{\bar z}$ and $\partial_z$ squared norms for the **whole vector** $C$ tends to one in measure $d^2z/\pi$. For its zeroth component this was proved by Stokes in [the isometry argument](isometry.md). For every $j\ge1$ the two whole-plane derivative norms of $C_j$ agree by the Fourier multiplier argument, and their squared norms are summable by (3). Consequently
$$
 \mathcal D(C;B_R)\ge \log R+2c_{\rm core}+1+2(1-2w_0)V-o(1) \tag{6}
$$
along this sequence. The extra one here is in the $2M+1$ normalization, not the photon normalization.
