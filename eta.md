# Which shape minimizes the finite part?

Represent the physical torus of area $2\pi$ as the plane modulo $\ell(\mathbb Z+\tau\mathbb Z)$, with $\tau=x+iy$, $y>0$ and $\ell^2=2\pi/y$. Its shape agrees with the displacement lattice up to reflection: physical angular frequencies are $\sqrt2 J\gamma_p$, and reciprocal lattice at this area is just rotation. Write
$$
 Q=e^{2\pi i\tau},\qquad \eta(\tau)=e^{\pi i\tau/12}\prod_{n\ge1}(1-Q^n).
$$
The shape term in [the comparison](exterior.md) is
$$
 \mathcal R=-\tfrac14\log\big(2\pi y|\eta(\tau)|^4\big). \tag{11}
$$

## Direct evaluation

Put $v=\ell z$ and
$$
 \Theta(z)=2 e^{\pi i\tau/4}\sin(\pi z)
 \prod_{n\ge1}(1-Q^n)(1-Q^n e^{2\pi i z})(1-Q^n e^{-2\pi i z}) .
$$
The product converges normally on compact sets, with simple zeros precisely at periods. Shifting the factors gives $\Theta(z+1)=-\Theta(z)$ and $\Theta(z+\tau)=-e^{-\pi i\tau-2\pi i z}\Theta(z)$. Thus $G(v)=e^{-2\pi(\Im z)^2/y}|\Theta(z)|^2$ is periodic with $\Delta_v\log G=-2$ off the zero. The corresponding translated $F$ has the same logarithmic equation and singularity. The difference of logarithms is bounded harmonic off the singularity, hence constant by removability and compactness. Consequently $G$ may replace $F$ in $\mathcal R$.

By $\Theta'(0)=2\pi\eta^3$ the quadratic coefficient of $G$ in physical coordinates is $2\pi y|\eta|^6$. For $z=s+t\tau$ with $0<t<1$ the average over $0<s<1$ of each $\log|1-Q^n e^{\pm 2\pi i z}|$ is zero by the power series, and that of $\log|2\sin(\pi z)|$ is $\pi t y$ by the same rule. The only boundary singularities are integrable logarithms. Thus
$$
 \int \log G\,d\nu=-2\pi y/3-\pi y/2+\pi y+2\sum_{n\ge1}\log|1-Q^n|=2\log|\eta|.
$$
This proves (11). In particular $y|\eta|^4$ is independent of the chosen oriented basis and invariant under reflection by the intrinsic expression.

## Strict selection

Reduce the basis with a shortest vector first, and use reflection, so $0\le x\le1/2$ and $|\tau|\ge1$. Then $y\ge y_0=\sqrt3/2$. Put $q=e^{-2\pi y}$, $\sigma(n)=\sum_{k\mid n}1/k\le n$. Maximizing $y|\eta|^4$ amounts to maximizing
$$
 B=\log y-\pi y/3-4\sum_{n\ge1}\sigma(n)q^n\cos(2\pi n x)
$$
by expanding the logarithm. These series can be differentiated termwise on the whole region. Here $q<1/200$ and
$$
 \sum_{n\ge1}n^2\sigma(n)q^n\le q\frac{1+4q+q^2}{(1-q)^4}<1.05 q.
$$
The first sine term in $\partial_x B$ dominates the rest since $|\sin(nu)|\le n|\sin u|$. Thus $B$ is strictly increasing for $0<x<1/2$ at fixed $y$. Also
$$
 \partial_y^2 B\le -1/y^2+16\pi^2\cdot1.05 q<0
$$
since $y^2 q$ decreases for $y\ge y_0$ and $16\pi^2\cdot1.05\,y_0^2/200<1$. At $\tau_0=1/2+i y_0$ the basis change $\tau\mapsto 1-1/\tau$ fixes the parameter with derivative $\tau_0^{-2}$, a nontrivial rotation. Thus the gradient vanishes there by invariance. The maximum is attained only at $\tau_0$, and is nondegenerate: the same series bound gives $\partial_x^2 B<0$ there and the mixed derivative vanishes.

Consequently every sequence of shapes optimal to within $o(1)$ **photons** converges to triangular modulo rotations. Indeed compactness at bounded additive loss is already proved, and the uniform expansion forces every limiting shape to minimize (11) by comparison to triangular. Conversely convergence to triangular implies loss $o(1)$. Any fixed nontriangular shape has strictly positive limiting loss. The error in the expansion is not here estimated relative to squared distance from triangular, so this conclusion alone cannot settle exact optimality at each positive excess.
