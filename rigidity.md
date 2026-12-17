# Two-scale rigidity of inputs

For any converging nondegenerate sequence of critical bases as above, assume the actual cost is within $o(1)$ photons of the **fixed-lattice** optimum at those parameters. This includes the polar trial. We record what sharpness in the lower comparison forces.

## In the core

All profile limits from [the extraction](planes.md) are, after the allowed plane recentering and up to constant phase,
$$
 C(z)=W_z^\dagger S |z\rangle,\qquad S e_n=e_{n+1}.
$$
Indeed the nonnegative term $2(1-2w_0)V$ in (6) must vanish, or (8) would improve strictly, contradicting the matching upper bound. Hence the centered missing vector is a vacuum up to phase.

In [the prefix calculation](shift.md), all partial sums $D_k=\sum_{n=0}^k(E_n-n-1)$ are now nonnegative. For any fixed $k$ the lower bound can retain $(p_k w_k-p_{k+1}w_{k+1})D_k$ from summation by parts, with strictly positive limiting coefficient. Thus each $D_k=0$. Equality in the occupation bound implies $h,f_0,\ldots,f_k$ span precisely the number space through $k+1$ by the strict gap to the next level. Hence each $f_n$ is $e_{n+1}$ times a phase. A phase difference between successive columns would give strict slack at that index in the real-part bound for $\|A_+e_n\|^2$, with weight tending to one. So the phases are common. This identifies the subsequential core limits in local $L^2(\ell^2)$, not a choice of finite-$\epsilon$ zeros.

## In the exterior

Use the unit-square section identification for each critical basis. The input sections converge in $L^2$ up to phase to $u_g/|u_g|$ for the limiting critical vacuum section of [the symbol calculation](symbol.md). This limiting section is defined arbitrarily at its single zero; it is not claimed to have finite form energy.

Indeed the [outer comparison](exterior.md) can retain $\int|j-q_r|^2\,d\nu$ on any compact set away from the limiting center. There $q_r=q$ for small $r$, so sharpness forces $j=q$. By $(D_1-iD_2)u_g=0$ the current of $u_g/|u_g|$ equals $(\partial_2\Phi,-\partial_1\Phi)$ with $\Phi=\log|u_g|$ away from its zero. Thus $j$ is the translate of this current by the difference $p$ between the limiting center and the vacuum zero.

There is no arbitrary translation of the limiting current. For a primitive period $b$ use loops along it with transverse coordinate $y$ increasing to its left. As in [the loop argument](winding.md), circulation of either unit-section current along such loops equals $\alpha_b-|b|y$ modulo $2\pi$ for almost every $y$, with $\alpha_b$ fixed by the connection alone. The argument applies by $H^1$ slicing off the singular point: almost every such circle carries an $H^1$ unit phase in a periodic frame, with integer winding. Translation changes this residue by $\det(b,p)$. Thus $\det(b,p)\in2\pi\mathbb Z$ for both period generators, forcing $p$ itself to be a period by area $2\pi$.

The ratio of the two unit sections now has zero derivative on the connected punctured torus and hence is constant. The local $L^2$ convergence of the zeroth component extends across the puncture since its modulus is bounded by one, and the actual input is within $O(\sqrt\epsilon)$ in norm by [the transfer estimate](structure.md). Since the argument applies after extraction from every subsequence, this proves the asserted convergence modulo phase.
