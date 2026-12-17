# Extracting a plane core

Continue with the [auxiliary transfer](lift.md), [energy budget](budget.md) and [near-optimal structure](structure.md). Take any sequence with $\epsilon\downarrow0$ and $M=\|a\psi\|^2\le L/4+A$, $A$ fixed. After rotating and passing to a subsequence the critical lattices converge with their reduced bases to a nondegenerate limit. Physical tori thus have injectivity radius bounded below. We write
$$
 d=\sqrt2\,t,\qquad t=\sqrt{\epsilon/(1+\epsilon)},\qquad
 E_{\rm tot}=\sum_{j\ge0}\int |Du_j|^2\,d\nu
 =(1+\epsilon)(2M+1)+\epsilon\le\log(1/d)+O(1).
$$
Here $d$ is a length; $d\nu$ is normalized area. In particular $S$ is bounded. The charged disk and the other disks given by the structure result have total radii $O(d)$, with all constants allowed to depend on $A$. Center coordinates at the charged disk center $p_\epsilon$.

## A sharp annulus bound

For $K$ sufficiently large and $r_0$ sufficiently small, and any $K d\le a_0<b_0\le r_0$, we have
$$
 \int_{a_0<|v-p_\epsilon|<b_0}|Du_0|^2\,d\nu
 \ge\log(b_0/a_0)-C(b_0^2+d/a_0). \tag{2}
$$
Discard radii meeting a bad disk; their total length is $O(d)$. Each remaining circle encloses the charged disk and possibly neutral disks, all entirely inside or outside. Its circulation is $-2\pi+\pi r^2$ by Stokes on the punctured disk. As in the [growth calculation](winding.md), the energy rate with respect to $\log r$ is at least $1-r^2-4\operatorname{avg}_{\partial B_r}\eta$, with $\eta=1-|u_0|^2$. The discarded logarithmic length is $O(d/a_0)$ and the last term integrated on good radii is at most
$$
 C\int_{|v-p_\epsilon|\ge a_0}\frac{\eta}{|v-p_\epsilon|^2}\,d\nu\le C d/a_0
$$
on the chart by Cauchy–Schwarz and (1). This proves (2). It also holds for centers shifted by any fixed multiple of $d$, with $K,C$ adjusted.

## Two compactness scales

Use the symmetric gauge around $p_\epsilon$ and identify the plane with $\mathbb C$. At $v=p_\epsilon+dz$ set $C_j^\epsilon(z)=(-1)^j u_j(v)$ in this gauge. The identities $v_{j+1}=t a^\dagger v_j/\sqrt{j+1}$ give exactly
$$
 \sqrt{j+1}\, C_{j+1}^\epsilon
 =(\partial_{\bar z}-t^2 z/2) C_j^\epsilon ,
 \qquad \partial_{\bar z}=(\partial_{\Re z}+i\partial_{\Im z})/2 .
$$
Indeed $a^\dagger=(-D_1-iD_2)/\sqrt2$, and the rescaled connection is $i t^2(-\Im z,\Re z)$ in the two real directions. On every fixed disk the rescaled fields have bounded $H^1$ norms, summed over $j$: use (2) from its outer boundary (enlarged if necessary) to a fixed physical radius, subtract from $E_{\rm tot}$, and use $\sum |C_j^\epsilon|^2=1$.

There is no loss of mass to large $j$. At each input index $n$, with $x=\epsilon(n+1)$, the mean of $j\mathbf 1_{j\ge2}$ is bounded by both $x$ and $2x^2$ by the two factorial moments. Since $\min(x,2x^2)\le4x^2/(1+x)$, the energy budget shows
$$
 \sum_{j\ge2} j\|v_j\|^2\le4\epsilon S .
$$
After rescaling, this still bounds the local weighted sum by a constant, since $d\nu=t^2\,d^2z/\pi$. Rellich compactness on each disk, diagonal extraction and this tail bound give strong local $L^2(\ell^2)$ convergence along a subsequence to $C=(C_j)$ of unit length a.e., with weak local $H^1$ convergence. In particular
$$
 \partial_{\bar z} C_j=\sqrt{j+1}\,C_{j+1}.
$$

With $\partial_z$ the conjugate differential operator, define for a plane region $\Omega$
$$
 \mathcal D(C;\Omega)=\int_\Omega(\|\partial_z C\|^2+\|\partial_{\bar z} C\|^2)\,d^2z/\pi .
$$
This is the lower-semicontinuity bound for total rescaled energy there, since the integrand in parentheses is half the squared ordinary gradient and the connection tends to zero locally. Hence
$$
 \mathcal D(C;B_R)\le\log R+O(1)\quad(R\ge 2),\qquad
 \sum_{j\ge1}\mathcal D(C_j;\mathbb C)<\infty,\qquad
 \int_{\mathbb C}(1-|C_0|^2)^2\,d^2z<\infty . \tag{3}
$$
For the first bound use (2) from $Rd$ outward, for the second use $S=O(1)$ and for the third use (1). The local rescaled $W^{1,4}$ bounds on $C_0^\epsilon$ from (1) also give local uniform convergence by Morrey compactness.

After another subsequence the centers of all the neutral disks in plane coordinates have finite limits or escape to infinity. The rescaled disks have bounded radii. Thus on each fixed circle of sufficiently large radius the limiting scalar $u=C_0$ has modulus at least $1/2$ and winding $-1$: on that circle these statements hold before the limit and the convergence is uniform. This works about any fixed plane center, with the threshold radius adjusted.
