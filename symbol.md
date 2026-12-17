# The critical Gaussian and a positive quantization

For the upper bound hold $\Gamma$ fixed. Constants may now depend on it. Use the [critical torus](torus.md) of area $2\pi$ and the normalized vacuum $g(q)=\pi^{-1/4}e^{-q^2/2}$. Write $u_g$ for its section and $F=|u_g|^2$. The Weyl law and vacuum overlap are
$$
 W_zW_w=e^{i\Im(z\bar w)}W_{z+w},\qquad
 \langle g,W_zg\rangle=e^{-|z|^2/2}
$$
by the position formula. Hence the $\chi_p$ coefficient of $F$ is $(-1)^{jl}\exp(-|\gamma_p|^2/2)$, $p=(j,l)$.

## One isotropic zero

The smooth section $u_g$ solves $(D_1-iD_2)u_g=0$ since this operator is $\sqrt2 a$. In local coordinates centered at any point, a gauge makes $D=(\partial_1-i v_2/2,\partial_2+i v_1/2)$. Thus $e^{|v|^2/4}u_g$ is antiholomorphic in $v_1+i v_2$. Zeros are isolated by local analytic continuation and nonzero total norm. At each zero of order $k$ the phase winding is $-k$. The same Stokes calculation as in [the lower bound](winding.md), with disjoint disks around all the zeros, gives total winding $-1$. So there is just one zero $v_*$ and it is simple.

The Fourier formula shows $F(-v)=F(v)$, hence $v_*=-v_*$ modulo periods and the expansion about that point is even. With $w=v-v_*$ and a constant $c>0$,
$$
 F(v)=c|w|^2+O(|w|^4),\qquad
 \tfrac12|\nabla F|^2=2cF+O(F^2).
$$
Here $\nabla$ is the ordinary physical gradient; the second bound extends over the torus. It follows by polar integration that, as $s\downarrow0$,
$$
 \int\frac{d\nu}{F+s}=\frac{\log(1/s)}{2c}+O(1),\qquad \nu(F\le s)=O(s).
$$
Indeed replacement by the quadratic in a fixed small disk changes the integrand by a bounded quantity.

## Twisted shifts

On $\ell^2(\mathbb Z^2)$ use the unitaries
$$
 (U_p v)_i=e^{-i\pi\epsilon\det(i,p)}v_{i-p},\qquad
 U_p U_q=e^{i\pi\epsilon\det(p,q)}U_{p+q}.
$$
Here $i$ as an index denotes a lattice pair. Use the von Neumann algebra they generate and its probability trace $\tau(A)=\langle e_0,Ae_0\rangle$, with $e_i$ the coordinate vectors. To see traciality, each operator commutes with the right shifts with the opposite phase, so the entries in its zeroth row have the magnitudes of its zeroth column reflected about zero. Thus $\tau(A^*A)=\tau(AA^*)$; polarize. This vector trace is normal and faithful since the right shifts generate the basis from $e_0$.

For a continuous scalar symbol define the map
$$
 \mathcal T(\chi_p)=e^{-\epsilon|\gamma_p|^2/2} U_p.
$$
This is a unital positive compression. In fact send $e_i$ isometrically to $\chi_i\otimes W_{\sqrt\epsilon\,\gamma_i}g$ in $L^2(\nu)\otimes L^2(\mathbb R)$ and compress multiplication by the symbol. For the $(i,j)$ entry of a character the multiplier integral gives $i-j=p$, and the vacuum overlap contributes the stated weight and phase $e^{i\pi\epsilon\det(i,j)}$. The map preserves integrals as traces. In particular
$$
 \mathcal T(v)^*\mathcal T(v)\le\mathcal T(|v|^2).
$$
For fixed smooth symbols $v,w$ we also have
$$
 \|\mathcal T(v)\mathcal T(w)-\mathcal T(v w)\|=O(\epsilon).
$$
On characters use $|e^{it}-1|\le |t|$ and $|e^{-s}-e^{-t}|\le|s-t|$ for $s,t\ge0$. The resulting bound $C\epsilon |p||q|$ is summable against the rapidly decreasing Fourier coefficients.
