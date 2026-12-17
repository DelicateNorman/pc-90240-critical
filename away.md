# The Gaussian trial away from the zero

Translate the intensity zero to the local origin and let $r$ be distance to it, $f=F(v)$ and $b_v=\sqrt{1+\epsilon}\,V(v)/\sqrt f$. In particular $f\asymp r^2$, $|b_v|\le C$. For $r\ge h=\sqrt{2\epsilon}$ we prove
$$
 \left\|K_v e_0-\frac{b_v}{2\sqrt f}e_0\right\|\le C h/r^2 . \tag{10}
$$

Suppress $v$ on operators. By the [coherent compression](localize.md) and Taylor's estimate
$$
 |F(v-hz)-f|\le C(hr|z|+h^2|z|^2),
$$
we get
$$
 \|(G-f)e_0\|\le Chr,\qquad \|(G-f)^2 e_0\|\le C h^2 r^2 .
$$
Indeed for the second inequality integrate the product of two symbol differences against the absolute overlaps $e^{-|z-w|^2/2-|w|^2/2}$ over $z,w$, with a constant unit-vector norm for $|z\rangle$. For the first use a single overlap. Likewise $\|(Y-\sqrt{1+\epsilon}\,V(v))e_0\|\le C h$ by the uniform first derivative bound on $V$. Therefore
$$
 \|(\sqrt G-\sqrt f)e_0\|\le Ch,\qquad
 \|(B-b_v)e_0\|\le C h/r .
$$
For the second assertion use $B\sqrt G=Y$ and boundedness of $B$.

## Separating small spectral values

Let $P=\mathbf1_{[f/2,\infty)}(G)$ and $D_s=e^{-s\sqrt G}$. The fourth centered moment estimate above gives
$$
 \|(1-P)e_0\|\le C h^2/r^2,
 \qquad \|K(1-P)e_0\|\le C h/r^2 .
$$
It is essential here to control a higher moment, since the global bound on $K$ costs a factor $1/h$.

In the integral for $K P e_0$, replace $D_s P e_0$ on the right by $e^{-s\sqrt f}e_0$. The change before integration is bounded in norm by
$$
 C\left(sh\,e^{-c_1 sr}+(h/r)^2 e^{-s\sqrt f}\right)
$$
by the mean value bound on the spectral support of $P$ and the bound for $(1-P)e_0$. Next replace $B e_0$ by $b_v e_0$, with additional bound $C(h/r)e^{-s\sqrt f}$. Finally replace the left $D_s e_0$ by $e^{-s\sqrt f} e_0$, with additional bound $C sh e^{-s\sqrt f}$, using the full-spectrum Lipschitz constant $s$ for the exponential of the square root as a function of the square root. Integration proves (10).

## Integrated exterior

The pointwise difference of squared costs in (10) is $O(h/r^3)$. Thus for $R\ge1$ fixed, using $|V|^2=|\nabla F|^2/2$, the exterior contribution to (9) is
$$
 \begin{aligned}
 \int_{r>hR}\|K_v e_0\|^2\,d\nu
 &=\frac{1+\epsilon}{8}\int_{r>hR}|\nabla\log F|^2\,d\nu+O(1/R)\\
 &=-\tfrac12\log(hR)+\mathcal R+O(1/R)+o(1).
 \end{aligned}
$$
Use (7), uniformly for these shapes, and $\epsilon|\log h|\to0$. For varying shapes take $\mathcal R$ on the current torus; it converges to the limiting value by uniform quadratic behavior and smooth convergence off the moving zero.
