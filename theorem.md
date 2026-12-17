# Near the critical area: a common logarithmic cost

**Xinglang Zhang and Zhiqing Cui**. Proposed partial result for [PC-90240](https://github.com/OpenRSI-Foundation/physics-commons/issues/2450). All lattices below are in the complex displacement plane and all logarithms are natural.

Put $a=(Q+iP)/\sqrt 2$, $Q=q$, $P=-i\partial_q$, $H=Q^2+P^2=2a^\dagger a+1$, and $W_z=\exp(z a^\dagger-\bar z a)$. A feasible probe is any unit vector of finite oscillator form satisfying $\langle\psi,W_z\psi\rangle=0$ for every nonzero $z$ in the lattice. Minimize $\|a\psi\|^2$ over these probes to define $m(\Lambda)$. Inner products are linear in their second argument.

Let $0<\epsilon\downarrow0$, $L=\log(1/\epsilon)$ and let $\Gamma$ have area $\pi$. We study $\Lambda=\sqrt{1+\epsilon}\,\Gamma$. The excess area need not be rational. We impose no symmetry on the probe.

**First results.** For every fixed shape,
$$
 m(\sqrt{1+\epsilon}\,\Gamma)=\tfrac14 L+O_\Gamma(1).
$$
The lower bound is uniform over moving shapes. For each fixed shape the canonical orthogonalization of lattice-displaced vacua gives cost at most $\tfrac14 L+O_\Gamma(1)$. Hence the minimum over shapes has the same leading term. In particular the ratio of triangular cost to best cost tends to one; so does the ratio for any other fixed shape. The [second part](sharp.md) identifies the finite term and the limiting optimal shape.

In fact, with $b$ the shortest length of $\Gamma$, we obtain
$$
 m(\Lambda)\ \ge\ \frac L4+\frac{\pi^2}{24(1+\epsilon)b^2}-C
$$
with absolute $C$ for all sufficiently large $L$. Hence $b^{-2}=O(1)$ on **all** globally minimizing shapes. Any sequence with cost ratio tending to one has $b^{-2}=o(L)$.

More precisely, along any sequence $\epsilon\to0$, a lattice's optimized cost differs from the optimum over shapes by $O(1)$ **if and only if** $b$ stays bounded away from zero. Equivalently the shapes stay in a compact part of lattice space modulo rotations.

The logarithm comes from one unit of winding on a torus of area $2\pi$. An auxiliary oscillator transfers the orthogonality conditions to exact unit length in a family of sections; the energy outside the first component pays for loss of modulus in it. For the upper bound the displaced vacua are orthogonalized by a noncommuting Gram matrix. The exact leading coefficient needs both its small spectral values and a derivative estimate.

## Scope and prior work

The [original question](https://github.com/OpenRSI-Foundation/physics-commons/issues/2450) concerns **exact** orthogonality of the full infinite displacement alphabet. Our separate [fixed area argument](https://github.com/OpenRSI-Foundation/physics-commons/issues/2490) treats $\epsilon=1$; none of its results are assumed here. We give no explicit density cutoff. Limiting selection does not imply exact optimality at each finite area.

* [Nitzan and Olsen, Theorem 1](https://arxiv.org/pdf/1205.0163v1) give a quantitative tail obstruction for Gabor Riesz bases at critical density. [Park, Theorems 1.1 and 4.1](https://arxiv.org/pdf/2612.12331v1) is particularly relevant: logarithmic optimality of finite Hermite windows on a finite critical grid, using winding and growing balls. We use that geometric idea in the continuum. Here the small parameter is the **real excess area** on the line. A unit-modulus scalar phase is not given, and the torus can degenerate.
* [Korevaar et al.](https://doi.org/10.1109/TCOMM.2016.2535333), abstract only, discuss high-density designs allowing residual correlations. [Luef and Manin](https://arxiv.org/pdf/0809.2716v2) give background on Gaussian Gabor systems and twisted algebras. Orthogonalizing coherent translates is not itself new; see for example [Abdollahpour, Bagarello and Triolo](https://arxiv.org/pdf/0904.3211v1), (2.11). We include the needed identities and estimates for the noncommuting case.

The arguments are analytical. Numerical examples in the accompanying materials are diagnostic only.
