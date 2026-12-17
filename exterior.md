# The outer constant and the uniform lower comparison

Let the limiting physical torus have the Gaussian intensity $F$ of [the symbol calculation](symbol.md). Translate its zero to the limiting core center, taken as the origin by a choice of coordinates. Write $F(v)=c|v|^2+O(|v|^4)$ there, and put
$$
 \mathcal R=\tfrac14\left(\int \log F\,d\nu-\log c\right).
$$
This number is unchanged by translating or rescaling the function $F$ by a positive constant. Define $\Phi=\tfrac12\log F$ and $q=(\partial_2\Phi,-\partial_1\Phi)$. Away from zero the local antiholomorphic representation of the vacuum gives $\Delta\Phi=-1$, so $\operatorname{curl} q=1$. Integration by parts gives
$$
 \int_{\mathbb T\setminus B_r}|q|^2\,d\nu
 =-\log r+2\mathcal R+o(1). \tag{7}
$$
Indeed the volume term is $\int\Phi\,d\nu+o(1)$, and the inner boundary term equals $-\log r-\tfrac12\log c+o(1)$ by $\partial_r\Phi=1/r+O(r)$.

## Lower bound outside the core

Fix a small physical radius $r>0$. The energy away from $B_{r/2}$ about the recentered core is bounded independently of $\epsilon$ by (2), using the annulus from $K d$ to $r/2$. Pass to a subsequence so that the scalar sections $u_0$ converge locally weakly in $H^1$ and strongly in $L^2$ off the limiting center. This can be done in the original unit-square section coordinates with the same transitions and converging coordinate matrices, since the limiting lattice is nondegenerate. The core centers converge after extraction, and the recentering by $O(d)$ leaves this limit unchanged. Diagonal extraction works for all compact subsets of the punctured torus. The limit has unit modulus by (1) and bounded $S$.

Let $j$ be its current, the local phase derivative plus the connection. The limit energy density is $|j|^2$, and distributionally $\operatorname{curl} j=1$ there. Indeed the ordinary current of a unit $H^1$ scalar has curl twice the Jacobian of the component pair, zero because the derivatives are tangent to a circle; justify the identity by strong local $H^1$ approximation with unconstrained smooth maps. Hence $j-q$ pairs to zero with rotated gradients of smooth test functions supported off zero.

Choose $\Phi_r$ equal to the constant $\log r+\tfrac12\log c$ inside $B_r$ and to $\Phi$ outside $B_{2r}$. In the intervening annulus add to $\Phi$ the correction $\chi(|v|/r)(\log|v|+\tfrac12\log c-\Phi)$, with $\chi$ smooth, one near 1 and zero near 2. This function is continuous, piecewise smooth; subtract the constant to use it as an $H^1$ test supported away from zero. Its rotated gradient $q_r$ is zero inside $B_r$ and differs from $q$ on the exterior by $O(r)$ supported on the annulus. Therefore
$$
 \int_{\mathbb T\setminus B_r}|j|^2\,d\nu
 \ge\int(2j\cdot q_r-|q_r|^2)\,d\nu
 =\int_{\mathbb T\setminus B_r}(|q|^2-|q-q_r|^2)\,d\nu
 \ge-\log r+2\mathcal R-o(1).
$$
The left side is a lower bound on the limiting inferior exterior energy by weak lower semicontinuity, exhausting the open exterior by compact subsets to allow the moving centers and metrics.

## Matching

Use three disjoint regions: the physical disk of radius $Rd$, the annulus to $r$, and the exterior, all about the same recentered point. In the disk use the lower bound $\mathcal D(C;B_R)$ by [rescaled compactness](planes.md), after the fixed plane translation used to center $h$. The annulus contributes at least $\log(r/(Rd))-C(r^2+1/R)$ by (2). In the exterior use the last comparison. First take $\epsilon\downarrow0$ at fixed $r,R$, then $r\downarrow0$ and $R\to\infty$ along (6). Since $-\log d=L/2-\tfrac12\log 2+o(1)$, we obtain
$$
 \liminf_{\epsilon\downarrow0}(M-L/4)\ge
 c_{\rm core}-\tfrac14\log 2+\mathcal R . \tag{8}
$$
Here the extra one from (6) cancels the one in $E_{\rm tot}=2M+1+o(1)$. No energy in discarded components outside the disk is needed. For a liminf assertion start with a subsequence realizing it before compactness extractions. Formula (8) applies to every converging nondegenerate sequence of shapes and feasible probes with $M\le L/4+A$; if testing a lower bound, a sequence violating it would already satisfy such a cap.
