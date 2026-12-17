# Cost of the orthogonalized probe

Use the rephased synthesis and Gram matrix of [the previous section](gram.md). The map $B=S G^{-1/2}$ is an isometry. Its column $\psi=B e_0$ is feasible. Indeed $W_{\lambda_p}S=S R_p$ with a phase-weighted shift $R_p e_q=\omega_{p,q}e_{p+q}$ by the Weyl law and the column signs. Thus $R_p^* G R_p=G$ and $W_{\lambda_p} B=B R_p$. This gives orthogonality of all the outputs and normalization.

On finitely supported inputs $a S=S Z$ by the coherent eigenvector identity. This extends to $\operatorname{Dom}Z$ by truncating and using closedness of $a$. Write $X=[Z,\sqrt G]$. Then
$$
 a\psi=S[Z,G^{-1/2}]e_0=-B X G^{-1/2}e_0,\qquad
 \|a\psi\|^2=\tau(G^{-1}X^* X).
$$
Here all commutators are bounded elements of the twisted algebra, and the functions of $G$ shown preserve $\operatorname{Dom}Z$. To see this, conjugate by the two one-parameter unitary groups of $\Re Z,\Im Z$. The resulting translates of $G$ are norm smooth by its Gaussian series, with each shift multiplied by a phase. The same holds for the two square root powers by holomorphic functional calculus around the positive spectrum (differentiate the resolvent). Taking difference quotients on the domains of the two generators gives domain invariance and the commutators. Their intersection is $\operatorname{Dom}Z$.

## The factor one quarter

In the Hilbert space with norm $\|A\|_\tau^2=\tau(A^*A)$, left and right multiplication by $G$ are commuting bounded positive operators. Write $x,y$ for their joint spectral variables, $d\mu$ for the joint scalar spectral measure of the vector $Y=[Z,G]$. Because $\sqrt G\,X+X\sqrt G=Y$,
$$
 \|a\psi\|^2=\int \frac{1}{y(\sqrt x+\sqrt y)^2}\,d\mu(x,y).
$$

We can replace the integrand by $1/(4y^2)$ with total error $O(1)$. Indeed for $t\ge0$,
$$
 |(1+\sqrt t)^{-2}-1/4|
 =\frac{(3+\sqrt t)|1-t|}{4(1+\sqrt t)^3}\le |1-t| .
$$
The integral of the absolute error is bounded by
$$
 \int \frac{|x-y|}{y^3}\,d\mu
 \le \tfrac12\left(
   \epsilon\,\tau(G^{-3}Y^*Y)+
   \epsilon^{-1}\tau(G^{-3}[G,Y]^*[G,Y])
 \right)
 \le C\epsilon\,\tau(G^{-2})=O(1).
$$
Use $2|x-y|\le\epsilon+(x-y)^2/\epsilon$ and the two weighted bounds. This estimate does not commute the derivative through a noncommuting square root. Consequently
$$
 m(\Lambda)\le\|a\psi\|^2
 =\tfrac14\tau(G^{-2}Y^*Y)+O(1)
 \le L/4+O_\Gamma(1),
$$
as required.

The fixed-shape upper bound compared with the uniform lower bound proves all the asymptotic claims. To see existence of a globally optimal shape, take a minimizing sequence at fixed $\epsilon>0$ with bounded oscillator energy. The probes have a strongly convergent subsequence by the number-basis tail bound; the shortest lengths stay bounded below by the periodized position estimate. Reduced bases, after rotation, have a convergent subsequence of the same area by the height and projection bounds. Pass to each fixed displacement index by strong continuity and use lower semicontinuity of energy. For fixed $\epsilon$ outside the small-parameter range feasibility still follows from the strictly positive Gram lower bound with $1-e^{-\epsilon|\gamma_p|^2/2}>0$.

## Uniformity on compact families

All upper constants can be taken uniform when $b$ stays bounded below. Indeed choose reduced bases, up to rotation. They have uniformly bounded matrices and inverses by the fixed area. In square coordinates the Fourier series of $F$ and all derivatives converge uniformly in these bases, by a common Gaussian majorant. Its unique zero varies continuously by compactness and uniqueness (in fact it belongs to the finite two-torsion set). The positive quadratic coefficient in physical coordinates thus has a positive minimum by continuity. The lower bound on $F$ away from a fixed small neighborhood of the zero is also uniform by compactness. This makes the scalar integral estimate, sublevel estimate, fixed-character gap bound and smooth symbol estimates uniform, and the remaining arguments use just those estimates. Together with the shape penalty this proves the asserted characterization of bounded additive loss.
