# Localizing the exact Gaussian cost

We now match (8) with the polar orthogonalization of the vacuum from [the upper bound](probe.md). Everything here is uniform along a sequence of shapes converging with bounded bases and inverses. Let $G,Y=[Z,G],X=[Z,\sqrt G]$ be as before, and set
$$
 K=XG^{-1/2},\qquad
 B=YG^{-1/2},\qquad
 \sqrt G\,K+K\sqrt G=B .
$$
The trial photon cost is $\tau(K^*K)$. Use the following family of representations of the twisted shifts on another oscillator:
$$
 U_p\ \longmapsto\ \chi_p(v) W_{\sqrt\epsilon\,\overline{\gamma_p}},\qquad v\in\mathbb T .
$$
Complex conjugation gives precisely the sign $+i\pi\epsilon\det(p,q)$ in the product exponent. Use subscripts $v$ on operators evaluated this way. With vacuum $e_0$,
$$
 \tau(K^*K)=\int \|K_v e_0\|^2\,d\nu(v). \tag{9}
$$
Indeed on finite shift sums the vacuum average extracts the constant coefficient. This extends first to absolutely summable Fourier series and then to the operators in (9) by polynomial approximation. In detail, $G_v$ and $G$ have common positive lower and finite upper spectral bounds for fixed $\epsilon$ by the compression below and the original gap estimate. The same continuous scalar functional calculus can thus be approximated uniformly on their spectra. The unique solution of the displayed equation is
$$
 K_v=\int_0^\infty e^{-s\sqrt{G_v}}B_v e^{-s\sqrt{G_v}}\,ds
$$
and likewise for $K$, as follows by differentiation. Truncate and use Riemann sums to reduce this also to polynomial approximation. No continuity at zero flux is assumed.

## Coherent compression

Use physical coordinates identified with complex numbers and set $h=\sqrt{2\epsilon}$. For any smooth scalar symbol $H$ the represented quantization is
$$
 \mathcal T_v(H)=\int H(v-hz)|z\rangle\langle z|\,\frac{d^2z}{\pi}.
$$
For $\chi_p$ the multiplier relative to $\chi_p(v)$ is $\exp(-2i\sqrt\epsilon\,\Im(\gamma_p z))$. Integrating the coherent series gives $e^{-\epsilon|\gamma_p|^2/2}W_{\sqrt\epsilon\,\overline{\gamma_p}}$: indeed for $w=\sqrt\epsilon\,\overline{\gamma_p}$ the exponent is $w\bar z-\bar w z$ and the Gaussian generating integral with extra $X z+Y\bar z$ gives $\exp((X-\bar w)(Y+w))$. This proves the formula. In particular it is a positive compression via the coherent analysis isometry.
Write $V=\sqrt2\partial_v F$ (Wirtinger derivative); this is the symbol with coefficients $\gamma_p F_p$ by the angular frequencies. Thus
$$
 G_v=\mathcal T_v(F),\qquad Y_v=\sqrt{1+\epsilon}\,\mathcal T_v(V).
$$
The first-character gap argument gives $G_v\ge c_0\epsilon I$, and compression with $|V|^2\le C F$ gives $\|B_v\|\le C$. Hence $\|K_v\|\le C/\sqrt\epsilon$. Constants here and below may depend on the compact family.
