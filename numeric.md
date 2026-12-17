# Independent enclosures of the finite part

The expansion is analytical. Here are reproducible checks on its constants. In particular, if $M_\square$ and $M_\triangle$ denote the optimized photon numbers on square and triangular shapes of the same area, we have
$$
 \begin{aligned}
 -.37672107612492226505
 &<\lim_{\epsilon\downarrow0}(M_\triangle-L/4)<-.37672107612492226504,\\
 .00529225125826419836
 &<\lim_{\epsilon\downarrow0}(M_\square-M_\triangle)<.00529225125826419837 .
 \end{aligned}
$$
No threshold on $\epsilon$ for a strict comparison is claimed by these inequalities.

## First pair of calculations

**constants.py** uses real and complex balls. For $m=n+1$ write $d_n=2m+1-2m\sqrt{1+1/m}$. Take $m=1$ separately, expand the rest by the binomial series through order $J=188$ and sum over $m\ge2$. The terms starting at $j=3$ in the core correction give
$$
 -2\binom{1/2}j(\zeta(j-1)-1).
$$
The total absolute remainder is at most $2\sum_{m\ge2}m^{-J}\le2^{1-J}(1+2/(J-1))$ by the alternating bound at each $m$ and integral comparison. For the shape use the [real Fourier series](eta.md) through $n=22$ with remainder bounded by $4q^{n+1}(n+1)/(1-q)^2$. Compare also to the modular eta routine and check the geometric series inequalities used in the maximization.

## A core check without zeta summation

**euler.py** instead sums $g(m)=1/(4m)-d_{m-1}$ through $m=59$ and applies Euler–Maclaurin starting at 60. An antiderivative at $x>0$ with $b=\sqrt{x(x+1)}$ is
$$
 \tfrac14\log x-x^2-x+(x+\tfrac12)b-\tfrac14\log(x+\tfrac12+b),
$$
with limit $1/8-(\log 2)/4$. All derivatives alternate in sign since
$$
 g(x)=\tfrac14\int_0^1\!\int_0^1
 \left(\frac1x-\frac1{\sqrt{(x+s)(x+t)}}\right)ds\,dt.
$$
Indeed in the product derivative, after removing the alternating sign, each term decreases as $s,t$ increase and at $s=t=0$ the sum is the corresponding signed derivative of $1/x$. Thus for order $2p=54$ the remainder is bounded by the magnitude of the last Bernoulli correction: apply the periodic Bernoulli polynomial sup bound $|B_{2p}|$ (by its absolutely convergent cosine series) and integrate $g^{(2p)}$ to obtain $-g^{(2p-1)}(60)$. Ball series compute the derivatives.

## A shape check without modular functions

**halves.py** uses the Gaussian Fourier coefficients in [the critical symbol](symbol.md). For the intensity translated to have its zero at zero, the function
$$
 \sum_{2w=v}\log F(w)-\log F(v)
$$
is constant: its Laplacian vanishes off zero and the singularity cancels. Its mean is three times the mean of $\log F$. Letting $v\to0$ shows that this constant equals the sum of the logarithms at the three nonzero half-periods minus $2\log2$. The unshifted intensity has its zero at a half-period by inversion; the check verifies positivity at the three other candidates, so it vanishes at square coordinates $(1/2,1/2)$. The Laplacian there divided by four gives $c$.

For the tested bases the quadratic form for $|\gamma_{j,k}|^2$ has least eigenvalue greater than one by trace and determinant. On square shell $l=\max(|j|,|k|)>18$, $8l$ terms each contribute at most $l^2e^{-l^2/2}$ in absolute value for either intensity or the quadratic coefficient. This uses decrease of $t e^{-t/2}$ there. The first omitted shell majorant doubled suffices, by a ratio less than $1/2$. Thus the two sets of computations share neither a shape evaluation nor a core summation formula.
