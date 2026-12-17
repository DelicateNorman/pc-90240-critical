# Paying for the loss of unit modulus

Use the [transfer identity](lift.md) and write $\rho=\sqrt\epsilon$, $\eta=1-|u|^2$. We prove with an absolute constant, for $0<\epsilon\le1$,
$$
 \int\left(\rho^{-2}\eta^2+\rho^2|Du|^4\right)\,d\nu\le C S .
 \tag{1}
$$
Neither a uniform lower frame bound nor an estimate on the aspect ratio enters (1).

## Two discarded-component estimates

Let $m=n+1$ and $x=\epsilon m$. By the binomial inequality, $1-q^{2m}\ge x/(1+x)$. Each excited auxiliary index puts the first oscillator at number at least $n+1$. Thus
$$
 S\ge\sum_{n\ge0}|c_n|^2 m\frac{x}{1+x}.
$$
For the mass with auxiliary index at least two, the probability at each input number is at most $\min(1,x^2)$ by the second factorial moment. As $\min(1,x^2)\le 2x^2/(1+x)$,
$$
 \sum_{j\ge2}\|v_j\|_2^2\le 2\epsilon S .
$$
On the other hand,
$$
 \epsilon\|Hv_0\|_2^2\le 4\epsilon\sum_n m^2 q^{2m}|c_n|^2\le4 S .
$$
These arguments do not assume a finite second moment of the input number distribution.

## A fourth-power estimate

For smooth $u$ integration by parts gives
$$
 \int|Du|^4\,d\nu
 \le C\|u\|_\infty
 \left(\int|Du|^4\,d\nu\right)^{1/2}
 \left(\int |D^2u|^2\,d\nu\right)^{1/2}.
$$
Indeed integrate one $D_i u$ off $|Du|^2 D_i u$ in their pairing and sum; the scalar derivative of $|Du|^2$ is bounded by $2|Du||D^2u|$. Unitary transitions cancel the boundary terms.

Using $[D_1,D_2]=i$ as operators and $H=-D_1^2-D_2^2$ in these coordinates gives
$$
 \sum_{i,j}\|D_iD_j u\|_2^2=\|Hv_0\|_2^2+2\|v_0\|_2^2 .
$$
Commute $H$ past $D_1,D_2$ in $\sum_j\langle D_j u,H D_j u\rangle$; the commutators are $2iD_2,-2iD_1$, giving the extra $-2i[D_1,D_2]=2$. Since $H\ge1$ and $|u|\le1$, this proves the derivative part of (1).

Finally $v_1=t a^\dagger v_0$, with $a^\dagger=(-D_1-iD_2)/\sqrt2$ on sections, hence $|u_1|\le t|Du|$. Put $R=\sum_{j\ge2}|u_j|^2$. Then $0\le R\le1$ and
$$
 \eta^2=(|u_1|^2+R)^2\le2\epsilon^2 |Du|^4+2R.
$$
Integrate and use the two bounds above. This proves (1).
