# Winding energy with bounded loss

We work in the range $\mathcal E\le2L$, so $\ell^{-1}=O(\sqrt L)$ and $S\le 3L$ for large $L$. Keep $u$ from the [transfer](lift.md), and $\rho,\eta$ from the [energy budget](budget.md). A bad point is one with $|u|\le1/2$. On the good set the current
$$
 j=\Im(\bar u\,D u)/|u|^2
$$
is a global real one-form, locally the derivative of the argument plus the connection form. Thus $dj$ is the area form. At least one bad point must exist by Stokes on the torus.

## Initial disks

A radius-$\rho$ disk about a bad point consumes at least an absolute positive amount of the left side of (1). Indeed rescale the disk to unit radius. The two integrals in (1) bound, up to universal factors, the integrals of $(1-|u|^2)^2$ and $|\nabla |u||^4$ on that unit disk, by $|\nabla |u||\le |Du|$. If both were arbitrarily small, $|u|$ would be uniformly close to one by the ordinary $W^{1,4}$ Morrey and Poincaré inequalities on the unit disk, contradicting its central value. All disks here are well below the injectivity radius.

Choose a maximal disjoint collection of such open disks. Their count $N$ obeys $1\le N\le C S$ by (1). Triple their radii to put every bad point strictly in their union. Put $R=\min(\ell,1)/10$. The initial total radius $3N\rho$ is less than $R$ uniformly for large $L$.

Merge intersecting closed disks until disjoint, replacing each pair by a containing disk of radius the sum. Grow all disks by a common multiplicative factor until two touch, merge and continue until total radius $R$. This uses only Euclidean geometry since even the sum of radii is below the injectivity radius; a new center can be taken on a shortest geodesic. At logarithmic growth time $s$, the sum of radii is $3N\rho e^s$ and every radius is at least $3\rho e^s$. All boundaries away from contact times are good.

## One charged boundary suffices at each time

For a disk of radius $r$ the counterclockwise circulation is $2\pi n+\pi r^2$ for an integer $n$, by a local gauge and winding of the boundary phase. Stokes on the complement with opposite orientations gives $\sum n=-1$ at every regular time. Choose any one disk with $n\ne0$. This choice may change with time.

By (1), for some absolute $\sigma>0$,
$$
 \mathcal E_0+S\ge \int\left(|Du|^2+\sigma\rho^{-2}\eta^2\right)d\nu+S/2 .
$$
On the chosen circle put $h=\operatorname{avg}\eta$, using arclength. There $1/|u|^2\le 1+4\eta$. By $|Du|^2\ge |u|^2|j|^2$, weighted Cauchy–Schwarz and the circulation bound, the rate per unit logarithmic time satisfies
$$
\begin{aligned}
 \frac{r}{2\pi}\int_{\partial B_r} (|Du|^2+\sigma\rho^{-2}\eta^2)\,ds_{\rm arc}
 &\ge \frac{(1-r^2/2)^2}{1+4h}+\sigma r^2 h^2/\rho^2\\
 &\ge 1-r^2-4h+\sigma r^2 h^2/\rho^2
 \ge 1-r^2-\frac{4\rho^2}{\sigma r^2}.
\end{aligned}
$$
The first factor $r$ is $dr/ds$. The two losses integrate to $O(1)$ uniformly: use $r\le3N\rho e^s$ for the first and $r\ge 3\rho e^s$ for the second. The swept annuli have disjoint interiors since disk unions are nested. Mergers have zero time and require no extra energy.

We have therefore used only the integral on the **final disk union** and the reserved $S/2$ to obtain at least
$$
 \log\frac{R}{3N\rho}-O(1)+S/2\ge L/2+\log R-O(1).
$$
Indeed $N\le C S$ and $S/2-\log S$ is bounded below. The initial disk counting used (1) only to relate $N$ to $S$, not as another additive energy contribution.

## Untouched loops

Take oriented orthonormal coordinates with periods $(\ell,0)$ and $(s_0,2\pi/\ell)$. Horizontal loops have transverse coordinate $0\le y<2\pi/\ell$. Where an entire loop is good its circulation modulo $2\pi$ is $\alpha_0-\ell y$ for one fixed $\alpha_0$. Indeed cut the torus open along a horizontal loop and trivialize on the cylinder. A periodic unit frame is obtained on its first circle by parallel transport with endpoint phase compensated uniformly, then extended transversely by transport. Stokes on the cylinder gives the variation $-\ell y$ of the connection integral; phase winding in the periodic frame gives a multiple of $2\pi$ on each good loop. This conclusion does not require a phase field on the intervening bad loops.

Delete all loops touching any final disk. This removes at most $2R$ in transverse measure, also for projections wrapping across the seam. For each remaining loop, putting $a(y)=\operatorname{dist}(\alpha_0-\ell y,2\pi\mathbb Z)$, we have
$$
 \int_{\rm loop}|Du|^2\,dx\ge\frac{a(y)^2}{\ell+4\int_{\rm loop}\eta\,dx}
 \ge\frac{a(y)^2}{\ell}-\frac{4\pi^2}{\ell^2}\int_{\rm loop}\eta\,dx .
$$

The first lower-bound term, integrated over **all** transverse positions with factor $1/(2\pi)$, gives $\pi^2/(3\ell^2)$ since the phase runs through one period. The extra energy outside the final disks is therefore at least
$$
 \frac{\pi^2}{3\ell^2}-\frac{\pi R}{\ell}
 -\frac{4\pi^2}{\ell^2}\int\eta\,d\nu\ \ge\ \frac{\pi^2}{3\ell^2}-O(1).
$$
Here $\int\eta\,d\nu\le C\rho\sqrt S$, $\ell^{-2}=O(L)$ and $S=O(L)$. Adding to the disjoint winding estimate, and using [the transfer budget](lift.md), proves
$$
 \mathcal E\ge L/2+\log R+\frac{\pi^2}{3\ell^2}-O(1).
$$
Since $\log R+\pi^2/(6\ell^2)$ is bounded below absolutely, we have the desired uniform estimate for $\mathcal E\le2L$, including the case of shrinking periods.
