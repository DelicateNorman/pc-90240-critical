# Exact transfer to critical density

We prove the lower bound by an auxiliary two-oscillator identity. No auxiliary system is available to the probe in the problem. The identity is applied to each given pure input.

Write $\alpha=\sqrt{1+\epsilon}$, $\beta=\sqrt\epsilon$, $q=1/\alpha$ and $t=\beta/\alpha$. Use $b_2$ for the auxiliary lowering operator. There is a unitary $U$ with
$$
 U^\dagger a U=\alpha a+\beta b_2^\dagger,\qquad
 U^\dagger b_2 U=\alpha b_2+\beta a^\dagger .
$$
Indeed in two position coordinates take $U g(x)=g(A^{-1}x)$ with $A$ the symmetric matrix of diagonal entries $\alpha$ and off-diagonal entries $\beta$. It has determinant one. Positions transform by $A$ and momenta by $A^{-1}$, giving the stated formulas. In particular
$$
 U^\dagger(W_z\otimes I) U=W_{\alpha z}\otimes W_{-\beta\bar z}.
$$
This also follows by direct substitution into the position formula.

Expand $U(\psi\otimes |0\rangle)=\sum_{j\ge0} v_j\otimes |j\rangle$. If $c_n=\langle n|\psi\rangle$, then
$$
 v_j=\sum_{n\ge0} c_n q^{n+1}t^j\sqrt{\binom{n+j}{j}}\,|n+j\rangle .
$$
Indeed the transformed joint vacuum is annihilated by $a-t b_2^\dagger$ and $b_2-t a^\dagger$. Equating number coefficients sets all off-diagonal terms to zero and yields $q\sum_{j\ge0}t^j|j,j\rangle$ by normalization and positive vacuum overlap. The transformed creation operator $\alpha a^\dagger-\beta b_2$ acts on images with auxiliary vacuum input as $q a^\dagger$ since $(b_2-t a^\dagger)$ annihilates them. This proves the formula first on number states and then by continuity.

Write $u_j$ for the [critical sections](torus.md) of $v_j$, with $u=u_0$. Then
$$
 \boxed{\qquad\sum_{j\ge0}|u_j|^2=1\quad\text{a.e.}\qquad}
$$
Indeed the left side is in $L^1$ of mean one, and its integral against $\chi_p$ is, up to the index sign $(-1)^{p_1p_2}$,
$$
 \sum_j\langle v_j,W_{\gamma_p}v_j\rangle=
 e^{-\epsilon|\gamma_p|^2/2}\langle\psi,W_{\alpha\gamma_p}\psi\rangle .
$$
All nonconstant coefficients vanish by feasibility, so Fourier uniqueness applies. Each fixed component is Schwartz by exponential decay of its number coefficients for fixed positive $\epsilon$. In particular $|u|\le1$ everywhere.

## Energy budget

For fixed $n$ the probability generating function of the auxiliary index is $[1+\epsilon(1-z)]^{-n-1}$ by the binomial series. Its mean is $(n+1)\epsilon$, and its second factorial moment is $(n+1)(n+2)\epsilon^2$. Summing nonnegative contributions,
$$
 \mathcal E_0+S:=\int|Du|^2\,d\nu+\sum_{j\ge1}\langle v_j,Hv_j\rangle
 =(1+\epsilon)\mathcal E+\epsilon .
$$
Here and throughout, quadratic-form evaluations suffice. In particular if $\mathcal E\le2L$, then $\mathcal E=\mathcal E_0+S-o(1)$ uniformly.
