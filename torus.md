# A critical torus attached to a subcritical alphabet

We measure $\psi$ at the critical lattice $\Gamma$ although feasibility is for the larger cell. Write $\gamma_p=\sqrt\pi\,T p$, identifying vectors with complex numbers, $p=(j,l)\in\mathbb Z^2$, $\det T=1$. Put $b=\min_{p\ne0}|\gamma_p|$. We write $D_1,D_2$ for $iP,iQ$ in section coordinates.

## Normalization

Choose $U_T$ with $U_T^\dagger (Q,P)^\top U_T=T(Q,P)^\top$, so $U_T W_z U_T^\dagger=W_{Tz}$ by the area form in the exponent. These relations follow from rotations $e^{i\theta a^\dagger a}$ and dilations $g(q)\mapsto d^{-1/2}g(q/d)$ by singular value decomposition; both preserve the oscillator form domain and Schwartz class. Apply $U_T^\dagger$ then scale $q=\sqrt{2\pi}\,t$ unitarily to obtain $g(t)$. Use
$$
 u(X,Y)=\sum_{n\in\mathbb Z}g(X+n)e^{2\pi i nY}.
$$
This map is unitary to the unit square by Parseval and coefficient extraction. Continue with $u(X+1,Y)=e^{-2\pi iY}u(X,Y)$ and $u(X,Y+1)=u(X,Y)$. The operators $(-1)^{jl}W_{\gamma_p}$ multiply by $\chi_p=e^{2\pi i(jY+lX)}$: in position,
$$
 (W_{x+iy}\psi)(q)=e^{i\sqrt2 y(q-x/\sqrt2)}\psi(q-\sqrt2 x).
$$

With $J$ interchanging the two coordinates and $B=(2\pi)^{-1/2}JTJ$ we have
$$
 D=B(\partial_X,\partial_Y+2\pi i X)^\top,\qquad [D_1,D_2]=i.
$$
Indeed the two entries before applying $T$ are the indicated derivative and multiplication operators. In physical torus coordinates $v=B^{-\top}(X,Y)^\top$ this is an ordinary Euclidean derivative with a scalar imaginary connection of curvature $i\,dv_1\wedge dv_2$. The flat torus has area $2\pi$. Thus
$$
 \mathcal E=2\|a\psi\|^2+1=\int |Du|^2\,d\nu,\qquad d\nu=dv/(2\pi).
$$
Schwartz inputs give smooth sections by termwise differentiation. One can pass by form density to locally $H^1$ sections with the indicated transitions. Indeed cutoff and smoothing approximate in oscillator form, which for fixed $T$ controls local section norms on bounded patches. In these coordinates the frequencies are $\xi_p=\sqrt2 J\gamma_p$. The shortest period has length $\ell=\sqrt2 b$: the reciprocal lattice in angular frequencies is a right-angle rotation of the period lattice in dimension two at area $2\pi$, by the two dual basis formulas.

## A priori noncollapse at logarithmic energies

For the lower bound rotate a shortest generator of the actual lattice to $i\sqrt{1+\epsilon}\,b$. Its integer multiples test all nonconstant Fourier coefficients of the position law modulo $p=\sqrt2\pi/(\sqrt{1+\epsilon}\,b)$. Thus the reduced law is uniform; using representatives in $[-p/2,p/2]$ gives
$$
 \mathcal E\ge p^2/12=\pi^2/(3(1+\epsilon)\ell^2).
$$
For $\mathcal E\ge2L$ split the energy in half, obtaining
$$
 \mathcal E\ge L/2+\frac{\pi^2}{6(1+\epsilon)\ell^2}.
$$
In the remaining case $\mathcal E\le2L$ we have $\ell^{-1}=O(\sqrt L)$ uniformly. This guarantees ample injectivity radius compared with exponentially small scales. The next three sections prove the same lower estimate up to an additive absolute constant in this case.
