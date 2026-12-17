# Gram estimates at small positive excess area

Let $S e_p=W_{\lambda_p} g$, $\lambda_p=\sqrt{1+\epsilon}\,\gamma_p$. This synthesis is bounded by absolute summability of the Gaussian row majorant for its Gram matrix $G=S^*S$. We have
$$
 G_{ij}=e^{i\pi(1+\epsilon)\det(i,j)}e^{-(1+\epsilon)|\gamma_{i-j}|^2/2}.
$$
There is a sign convention to address. Conjugate on the coefficient side by $e_p\mapsto(-1)^{p_1p_2}e_p$, changing both the synthesis columns and the Gram matrix. The $\epsilon$-independent phase after this change is $(-1)^{(i_1-j_1)(i_2-j_2)}$, since the exponents agree modulo two. **Use these rephased $S,G$ from now on.** Then $G=\mathcal T(F)$ exactly by [the symbol formula](symbol.md). This rephasing does not affect diagonal position operators or the column at zero.

## Trace estimates

For constants depending only on $\Gamma$, as $\epsilon\downarrow0$,
$$
 G\ge c_0\epsilon I,\qquad \tau(G^{-2})=O(1/\epsilon),\qquad
 \tau(G^{-1})\le L/(2c)+O(1).
$$
For the first assertion, the simple zero implies $F(v)\ge c_1(1-\Re\chi_p(v-v_*))$ for any one fixed nonzero $p$ and some $c_1>0$. Positivity and damping of that character give $G\ge c_1(1-e^{-\epsilon|\gamma_p|^2/2})I$.

For $P_s=\mathbf1_{[0,s]}(G)$ use $F\ge2s-2s(1-F/(2s))_+$ and take the trace after compression against $P_s$. It follows that
$$
 s\,\tau(P_s)\ge 2s\,\tau(P_s)-2s\,\nu(F\le 2s).
$$
Thus $\tau(P_s)\le C s$; summing $G^{-2}$ over dyadic bands starting at $c_0\epsilon$ gives the second assertion.

For the third, use the inverse compression inequality
$$
 (G+\epsilon I)^{-1}\le \mathcal T((F+\epsilon)^{-1}).
$$
Indeed in the variational formula for a positive inverse $\langle x,A^{-1}x\rangle=\sup_y(2\Re\langle x,y\rangle-\langle y,Ay\rangle)$, restricting the supremum to the compression subspace gives the inverse of the compression. Take traces, use the scalar integral and $0\le G^{-1}-(G+\epsilon I)^{-1}\le\epsilon G^{-2}$.

## First derivatives and a commutator

Write $Z e_p=\lambda_p e_p$, $Y=[Z,G]$. Then
$$
 Y=\sqrt{1+\epsilon}\,\mathcal T(v),\qquad
 v=\sum_p \gamma_p F_p\chi_p,\qquad |v|^2=\tfrac12|\nabla F|^2 ,
$$
where $F_p$ are the Fourier coefficients. This follows from $[Z,U_p]=\lambda_p U_p$ and the frequency normalization, since $F$ is real. The compression inequality gives $Y^*Y\le C G$ and
$$
 \tau(G^{-2}Y^*Y)\le (1+\epsilon)\left(2c\,\tau(G^{-1})
              +C\,\tau(G^{-2}\mathcal T(F^2))\right)\le L+O(1).
$$
Use $\mathcal T(F^2)=G^2+O(\epsilon)$ in operator norm and $\tau(G^{-2})=O(\epsilon^{-1})$.

We need the stronger weighted bound
$$
 [G,Y]^*[G,Y]\le C\epsilon^2 G.
$$
Expand by the twisted product law:
$$
 [G,Y]=\epsilon\sqrt{1+\epsilon}\,\mathcal T(w)+O(\epsilon^2),\qquad
 w=\sum_{p,q}2\pi i\det(p,q) F_p v_q\,\chi_{p+q}.
$$
Indeed on a pair of characters replace $2i\sin(\pi\epsilon\det(p,q))$ by its linear term and replace the product of dampings by the damping at $p+q$. The errors are bounded by $\epsilon^2$ times a polynomial in the two indices, sufficient by smoothness. By bilinearity of the determinant, $w$ is a constant times the Jacobian of $F,v$ in square coordinates. In particular $w(v_*)=0$, so $|w|^2\le C F$ by smoothness and the quadratic zero. The compression inequality and $G\ge c_0\epsilon I$ absorb both terms, using $(A+B)^*(A+B)\le2A^*A+2B^*B$.

## Independent check on the leading trace coefficient

There is also a matching lower estimate for the last trace, not needed for the optimization proof. In fact
$$
 \tau(G^{-1})=\frac{L}{2c}+O(1),\qquad
 \tau(G^{-2}Y^*Y)=L+O(1).
$$
To see the first, set $s=\epsilon$ and take the real scalar function $h=1/(F+s)$. Nonnegativity of the trace of $(G^{-1}-\mathcal T(h))G(G^{-1}-\mathcal T(h))$ gives
$$
 \tau(G^{-1})\ge 2\int h\,d\nu-\tau(G\mathcal T(h^2))
$$
using compression for $\mathcal T(h)^2$. In the last trace, pairing Fourier coefficients gives $\int F_s h^2\,d\nu$, where $F_s$ has coefficients $e^{-s|\gamma_p|^2}F_p$. This is because opposite shift indices have trivial product phase. We have $\|F_s-F\|_\infty=O(s)$ by summability, and $\int h^2\,d\nu=O(1/s)$ by the quadratic zero. Thus the lower bound is at least $\int h\,d\nu-O(1)$. For the second conclusion note $Y^*Y=(1+\epsilon)\mathcal T(|v|^2)+O(\epsilon)$ by the smooth product estimate. Both sides of $|v|^2=2cF+O(F^2)$ can now be used with the same trace error bounds as above. This argument never requires a product estimate uniform in the singular symbols $h$.
