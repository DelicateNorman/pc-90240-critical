# A necessary structure for near-optimal inputs

Assume the **actual input** satisfies $\|a\psi\|^2\le L/4+A$ for a fixed constant $A$. In particular this includes global optimizers and all probes within bounded additive cost of them. Constants below may depend on $A$. We obtain the following for the auxiliary transfer in [the lower bound](lift.md):

* The discarded energy $S$ stays bounded, and
$$
 \sum_{n\ge0} |c_n|^2 (n+1)\min(1,\epsilon(n+1))=O(1),\qquad
 \|\psi-v_0\|_2=O(\sqrt\epsilon).
$$
* For the smooth scalar section $u$ of $v_0$, the set $\{|u|\le1/2\}$ is contained in a bounded number of disjoint disks of total radius $O(\sqrt\epsilon)$. Exactly one of these disks has nonzero boundary winding in a disk gauge, namely $-1$. This describes **net winding**, not the number of individual zeros.

Indeed the [shape estimate](winding.md) bounds $\ell$ below. Retaining $S/2-\log S$ in that proof gives
$$
 \mathcal E\ge L/2+S/2-\log S-O(1).
$$
Thus $S$ and $N$ are bounded. The sum follows by $x/(1+x)\ge\tfrac12\min(1,x)$ in the [energy budget](budget.md). For the distance use
$$
 (1-q^m)^2\le\min(1,(\epsilon m)^2)
 \le \epsilon m\min(1,\epsilon m)
$$
since $q^m=(1+\epsilon)^{-m/2}$.

During the growth argument, count also a second charged disk whenever one exists. Its rate obeys the same lower bound and the integrated losses are again $O(1)$ by the same radius bounds. Thus the time for which there are two or more nonzero windings is $O(1)$; otherwise the assumed energy bound fails. The total logarithmic growth time is $L/2+O(1)$. Consequently some regular time bounded independently of $\epsilon$ has exactly one charged disk. Its winding is $-1$ by the sum rule. The radii at that time sum to $3N\sqrt\epsilon$ times a bounded factor, giving the claim.
