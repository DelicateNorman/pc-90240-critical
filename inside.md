# The Gaussian trial inside the core

Write $v=v_*+h w$ with $w$ fixed and $c$ the quadratic coefficient for the current torus. Define
$$
 H_h=G_v/(c h^2),\qquad Y_h=Y_v/(\sqrt2\, c h),
 \qquad B_h=Y_h H_h^{-1/2}.
$$
These satisfy $H_h\ge c_2 I$ and $\|B_h\|\le C$ by [the representation bounds](localize.md). On every finite number vector,
$$
 H_h\longrightarrow H_w=W_w(N+1) W_w^\dagger,\qquad
 Y_h\longrightarrow Y_w=W_w(-a^\dagger) W_w^\dagger ,
$$
where $N=a^\dagger a$ on this oscillator. Indeed the two scaled symbols at $z$ converge to $|w-z|^2$ and $\bar w-\bar z$ respectively, since $V=\sqrt2\partial_v F$. They are dominated by constants times $|w-z|^2$ and $|w-z|$ respectively. Apply dominated convergence to the coherent integral on the vector, using Gaussian decay with a polynomial factor. Quantization of $z,\bar z,|z|^2$ gives $a,a^\dagger,N+1$ by integrating number coefficients. This proves both limits and fixes the shift direction.

## Convergence for the inverse in the derivative formula

Finite number vectors form a core for $H_w$. Indeed $W_w$ preserves Schwartz space and $H_w=N+1$ plus terms at most linear in the ladder operators and a scalar. Approximate the displaced number basis core by Hermite truncation in the Schwartz topology. Consequently $H_h$ converges in strong resolvent sense: apply $(H_h+1)^{-1}$ first to the dense range of $H_w+1$ on the core. Thus $e^{-s\sqrt{H_h}}$ converges strongly for $s>0$ by continuous functional calculus. Also $\sqrt{H_h}v\to\sqrt{H_w}v$ for each vector in this core, by continuous truncation and the uniform bound on $\|H_h v\|$.

Since $B_h\sqrt{H_h}v=Y_h v$ on that core, uniform boundedness of $B_h$ gives strong convergence to $B_w=Y_w H_w^{-1/2}$ on the dense set $\sqrt{H_w}v$, hence everywhere. Under the scaling, the integral formula becomes
$$
 \frac{h}{\sqrt2} K_v
 =\int_0^\infty e^{-s\sqrt{H_h}} B_h e^{-s\sqrt{H_h}}\,ds .
$$
The uniform gap gives an integrable common majorant. Thus the scaled operator converges strongly to the same integral for $H_w,B_w$.

## Same shift and same constant

Write $S e_n=e_{n+1}$. Then $B_w=-W_w S W_w^\dagger$ and the limiting scaled operator is $W_w K_0 W_w^\dagger$ with
$$
 K_0 e_n=-\frac{e_{n+1}}{\sqrt{n+2}+\sqrt{n+1}} .
$$
The squared weights are exactly the $d_n$ of [the lower comparison](shift.md). Since $d\nu=h^2\,d^2 w/(2\pi)$, dominated convergence on a fixed disk gives
$$
 \lim_{\epsilon\to0}\int_{r<hR}\|K_v e_0\|^2\,d\nu
 =\int_{|w|\le R}\|K_0|-w\rangle\|^2\,\frac{d^2w}{\pi}
 =\sum_n p_n(R)d_n.
$$
Add [the exterior](away.md), first sending $\epsilon\to0$ and then $R\to\infty$. The logarithmic $R$ terms cancel, leaving exactly
$$
 M_{\rm polar}=L/4+c_{\rm core}-\tfrac14\log2+\mathcal R+o(1).
$$
The lower and upper scalings were $d=\sqrt{2\epsilon/(1+\epsilon)}$ and $h=\sqrt{2\epsilon}$ respectively; their logarithms differ by $o(1)$. With (8) this proves that the optimum has the same expansion, and that the polar construction is optimal within $o(1)$ photons. Convergence is uniform on each compact family of shapes: a contradicting sequence has a convergent subsequence of representatives to which both comparisons apply.
