# The plane constraint is an isometry

Use a fresh oscillator with number basis $e_j$, lowering operator $a$ and displacements $W_z$. Put $|z\rangle=W_z e_0$. We will prove from [the rescaled identities](planes.md) that there exists an isometry $T$ with
$$
 C(z)=W_z^\dagger T |z\rangle,\qquad
 u(z)=\langle z|T|z\rangle ,
$$
and its range has codimension exactly one.

## Representation and bounded derivatives

Consider $B(z)=e^{|z|^2/2}W_z C(z)$. It is weakly holomorphic. Indeed $\partial_{\bar z} C=aC$ in local $L^2$, including the domain assertion by summing the component equations. Also $\partial_{\bar z} W_z=-W_z(a+z/2)$ on number vectors by normal ordering. Truncate $C$ in the number basis, differentiate, and pass in distributions: the truncations converge locally in $H^1$ and after applying $a$ in local $L^2$. This gives $\partial_{\bar z}B=0$. By the scalar Weyl lemma and the local essential bound on its norm this has a Hilbert-space holomorphic representative (apply the disk Cauchy formula componentwise and use the norm bound). Its squared norm is $e^{|z|^2}$ everywhere. Matching the $z^j\bar z^k$ coefficients in the squared norm of its Taylor series gives
$$
 B(z)=\sum_{j\ge0} f_j z^j/\sqrt{j!}
$$
for an orthonormal sequence $f_j$. Set $T e_j=f_j$. This proves the representation, using the coherent expansion of $|z\rangle$. The scalar $u$ and each fixed component are smooth by the representation.

For any bounded operator $B_0$ the $j$-th component of $W_z^\dagger B_0|z\rangle$ is $\partial_{\bar z}^j\langle z|B_0|z\rangle/\sqrt{j!}$, by differentiating the coherent matrix element (equivalently use $W_z e_j=(a^\dagger-\bar z)^j|z\rangle/\sqrt{j!}$). Taking $B_0=T,T^\dagger$ shows
$$
 \sum_{j\ge0}|\partial_{\bar z}^j u|^2/j!=1,\qquad
 \sum_{j\ge0}|\partial_z^j u|^2/j!=\|T^\dagger|z\rangle\|^2\le1 . \tag{4}
$$
In particular both first derivatives have modulus at most one.

We will need the following domain detail. Both $A_+=T a^\dagger-a^\dagger T$ and $A_-=aT-Ta$ are bounded commutators, with
$$
 W_z^\dagger A_+ |z\rangle=\partial_z C(z),\qquad
 W_z^\dagger A_- |z\rangle=\partial_{\bar z} C(z). \tag{5}
$$
First read these as weak matrix-element formulas against number vectors and their displacements: differentiate $W_z^\dagger T W_z$ by the two Weyl derivatives. Equivalently the two columns on the left before applying $W_z^\dagger$ are, as forms on number vectors, $W_z\partial_z C$ and $W_z\partial_{\bar z}C$. To see the latter identities directly, differentiate $T|z\rangle=W_z C(z)$ in distributions as above, using $\partial_z W_z=W_z(a^\dagger+\bar z/2)$ and $\partial_z |z\rangle=(a^\dagger-\bar z/2)|z\rangle$. The domain of $a^\dagger$ equals that of $a$, and both graph norms are controlled in local $L^2$ here.

For each column $W_z\partial C$ just obtained, its $j=0$ part is $|z\rangle$ times a bounded function by (4); its $j\ge1$ part is an $L^2(d^2z/\pi)$ vector field by (3). Integrating the column against $\langle z|v\rangle\,d^2z/\pi$ therefore defines a bounded operator, by the coherent resolution of the identity and Cauchy–Schwarz. For finite number vectors $v$ this reproduces the weak commutator: use $\int |z\rangle\langle z|v\rangle\,d^2z/\pi=v$ also in the graph norm, by Gaussian decay of these coefficients and polynomial growth of $\|a^\dagger|z\rangle\|$. This proves boundedness as forms on the number core. By the adjoint definition and graph approximation, $T$ and $T^\dagger$ preserve the form domain $\operatorname{Dom} a$ and the identities hold as bounded commutators. Formula (5) then holds everywhere by continuity.

## A single missing direction

Let $P=I-TT^\dagger$. Its coherent expectation is the first sum in (4) minus the second. All terms with $j\ge2$ are integrable in both series, and cancel in the whole-plane integral. Indeed
$$
 \sum_{j\ge2}\int_{\mathbb C}\frac{|\partial_{\bar z}^j u|^2}{j!}\,d^2z
 \le \sum_{j\ge1}\int_{\mathbb C}|\partial_{\bar z} C_j|^2\,d^2z<\infty .
$$
For each $j\ge2$ the two derivative $L^2$ norms agree: their Fourier symbols have equal magnitude, and off the origin the ratio maps the known $L^2$ transform to an $L^2$ transform for the other derivative. Any discrepancy is a polynomial in physical space. It vanishes, since a positive-order derivative of a bounded function tested against $R^{-2}\varphi(\cdot/R)$ tends to zero as $R\to\infty$ for every smooth compactly supported $\varphi$, as does an $L^2$ function on the same tests.

The first derivative difference satisfies
$$
 \int_{B_r} (|\partial_{\bar z}u|^2-|\partial_z u|^2)\,\frac{d^2z}{\pi}
 =-\frac{1}{2\pi}\oint_{\partial B_r}\Im(\bar u\,du)
$$
by the Jacobian formula and Stokes. Along a sequence of radii tending to infinity the right side tends to one. Here and below the disks can have any fixed center. Indeed the degree on all large circles is $-1$, with $|u|\ge 1/2$. The error from replacing $\Im(\bar u\,du)$ by the phase differential is at most $2\oint(1-|u|^2)|\nabla u|\,ds$. Its average in $r\in[R,2R]$ is $O(\sqrt{\log R}/R)$ by (3).

Since $P$ is positive, its trace is the increasing plane integral of its coherent expectation by the coherent resolution. The higher terms just treated have integral difference tending to zero; along the chosen subsequence the first terms give one. Thus $\operatorname{Tr}P=1$. Its unit spanning vector $h$ is in $\operatorname{Dom}a$, since $P$ preserves that domain and does not vanish on all number vectors.

We may replace $T$ by $W_c^\dagger T W_c$ for a fixed $c$: this translates $C(z)$ to $C(z+c)$ by the Weyl law, exactly the allowed recentering in (2). With $c=\langle h,ah\rangle$ the new missing vector satisfies $\langle h,ah\rangle=0$. From now on use these centered coordinates.
