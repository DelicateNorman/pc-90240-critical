# The finite part selects the triangular shape

We strengthen the [bounded-error result](theorem.md) to a two-term asymptotic formula. The area parameter remains real. Use a critical lattice of area $\pi$ with shape represented by $\tau=x+iy$, $y>0$, meaning a complex multiple of $\mathbb Z+\tau\mathbb Z$. Put
$$
 \begin{aligned}
 d_n&=(\sqrt{n+2}-\sqrt{n+1})^2,\qquad
 c_{\rm core}=\frac{\gamma_{\rm E}}4+
 \sum_{n\ge0}\left(d_n-\frac1{4(n+1)}\right),\\
 B(\tau)&=\log\left(y|\eta(\tau)|^4\right),\qquad
 \eta(\tau)=e^{\pi i\tau/12}\prod_{k\ge1}(1-e^{2\pi i k\tau}).
 \end{aligned}
$$
Here $\gamma_{\rm E}$ is Euler's constant. From here on $\eta(\tau)$ denotes the Dedekind function; $\eta$ without an argument in a modulus estimate still means $1-|u_0|^2$.

**Theorem.** Uniformly on compact sets of shapes, as $\epsilon\downarrow0$,
$$
 \boxed{\displaystyle m(\sqrt{1+\epsilon}\,\Gamma)
  =\frac14\log(1/\epsilon)+c_{\rm core}
   -\frac14\log(4\pi)-\frac14 B(\tau)+o(1).}
$$
The polar orthogonalization of the displaced vacua attains this value within $o(1)$ photons. The minima over shapes are controlled by the same formula: the global minimum has the expansion with $\tau_0=e^{i\pi/3}$, and **a sequence of lattices is within $o(1)$ of the global minimum if and only if its shapes converge to triangular modulo rotations**. In particular every globally optimal shape converges to triangular. We do not prove exact optimality for all sufficiently small positive $\epsilon$.

## Outline and conventions

The lower bound uses the direction of winding as well as its magnitude. We resolve the vortex at scale $\sqrt{2\epsilon/(1+\epsilon)}$. The resulting plane field is the coherent column of an isometry whose range misses exactly one dimension. A number-basis comparison gives the minimum core energy including its constant term. On the exterior we use only curvature and obtain a finite part of the Green energy. The upper bound identifies the same two contributions for the Gaussian construction without assuming commutativity or using a finite model.

We give [input rigidity](rigidity.md) and [two independent numerical enclosures](numeric.md) after proving selection. The shape extremum of $B$ itself is classical. See [Faulhuber, p. 2 and the section on the determinant](https://arxiv.org/pdf/1709.06006v3), reporting the result of Osgood, Phillips and Sarnak. We include a direct proof. The energy here is that of the input vector; it differs from the projection functional in [Dabrowski, Jakobsen, Landi and Luef, §6](https://arxiv.org/pdf/1801.08596v1).

The plane oscillator, abbreviations for local coordinates and operators in the Gaussian upper estimate are introduced separately in their respective sections. In particular the letter $S$ for the nonnegative discarded energy is not a shift or a synthesis operator when used in the estimates (1)–(3).
