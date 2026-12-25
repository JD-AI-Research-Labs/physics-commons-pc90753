# The variance of the total current on long rings

Fix the density $p$ and susceptibility $\chi=p(1-p)$ of [the setup](proof.md). Consider either of the following processes on an odd ring of length $L=2b+1$, started with independent occupations of density $p$.

* In the Toom process, each plus at rate $\lambda$ and each minus at rate one exchanges with the next opposite spin in the clockwise direction. If none exists, the ring is constant and nothing happens.
* In left TASEP, each plus at rate one attempts a single counterclockwise step into a hole. Identify the clockwise direction with increasing indices.

The product law is stationary. For each of the two kinds of Toom move the reverse transition is the move of the same sign in the opposite direction. On a nonconstant ring the total rates in either direction are equal since they count the sites of that sign. In TASEP this follows from equality of the numbers of $01$ and $10$ pairs.

Count rightward plus transport positively, so a minus crossing a cut clockwise contributes $-1$. Write $J_x(t)$ for the signed transport across cut $x$ and $j_L(p)$ for its mean per unit time. Write $K$ for the conserved number of pluses. Set
$$
 A_t=L^{-1/2}\left[\sum_x J_x(t)-Lt j_L(p)-t j_L'(p)(K-Lp)\right].
$$
In this file and the comparison proof, the derivative varies the density with all rates held fixed. For the Toom process the limiting current function is
$$
 j(\rho)=\lambda\frac{\rho}{1-\rho}-\frac{1-\rho}{\rho}
$$
and for left TASEP it is $j(\rho)=\rho^2-\rho$. The ring means and their first derivatives converge to these at $p$. In the Toom case the positive rate of transport through a cut is $\lambda$ times the length of the plus run ending there, except that a constant ring sends nothing. Thus the mean positive rate at density $\rho$ is $\lambda\sum_{d=1}^{L-1}(\rho^d-\rho^L)$, with the analogous negative part. In TASEP the formula is already exact.

**Current identity.** At fixed time $t$,
$$
 \lim_{L\to\infty} E A_t^2
   = \chi\left(E Q_t^2-t^2 j'(p)^2\right).                         \tag{C1}
$$
Here $Q_t$ is the displacement in [the coupling proof](gluing.md) for Toom and the signed position of the ordinary second class particle on the line for left TASEP started with a discrepancy at zero in independent Bernoulli surroundings. Their respective means are $vt$ and $(2p-1)t$. For the former see the velocity calculation in the coupling proof. For the latter use [Balázs and Seppäläinen, equation (1.4) and Theorem 1.1, equation (1.5)](https://arxiv.org/pdf/0806.0829#page=3), with spatial reflection. In particular (C1) equals $\chi M_2(t)$ for Toom. For TASEP it is bounded by $C(1+t)^{4/3}$, by taking moment two and rates one to the right and zero to the left before reflection. The constant in their upper bound is continuous in the density. For bounded times the nearest-neighbor displacement has bounded moments directly by the bounded rate of attempted moves.

## Proof of (C1)

Put $c(x)=\operatorname{Cov}(J_0(t),J_x(t))$ and $a(x)=\operatorname{Cov}(\eta_0(0),\eta_x(t))/\chi$. Conservation gives $J_x-J_{x-1}=\eta_x(0)-\eta_x(t)$, so
$$
 2c(x)-c(x-1)-c(x+1)=\chi(2\mathbf1_{\{x=0\}}-a(x)-a(-x)).
$$
Multiply by $x^2$ on the representatives $-b,\ldots,b$ and sum on the ring. The second difference with this sign of $x^2$ is $-2$ except at $\pm b$, where it is $L-2$. Therefore
$$
 \sum_x c(x)=\chi\sum_x x^2 a(x)+L c(b).
$$
The left side is the variance of the total current divided by $L$. The covariance of the total current with $K$ is $\chi Lt j_L'(p)$ by differentiating the initial Bernoulli weights. Thus to obtain $E A_t^2$ subtract $\chi t^2 j_L'(p)^2$.

We justify the limit, uniformly on any bounded time interval $[0,T]$. For Toom, cut the ring at a boundary and couple to the stationary input process on the resulting interval, using identical initial spins and bulk clocks and fresh boundary inputs. Any observation cut at distance at least $L/10$ from that boundary has the same current and spin history, up to a probability smaller than any inverse power of $L$. The assertion also holds on subintervals of length comparable to $L$ when both their endpoints are at that distance from the observation.

Indeed take $R=\lceil L^{1/4}\rceil$. The probability of a constant run of length $R$ at any time in any one of these systems is at most $C_T L^2 p^R$ by the stationary entrance bound in [the setup](proof.md), also counting runs across the seam on the ring. In its absence every bulk update and search involves only the sites within $R+1$ of its origin. Boundary differences can start within that distance of the boundary. An effect on the observed spin or current would require a time-ordered chain of at least $h=\lfloor L/(40(R+1))\rfloor$ bulk clocks, successive origins within $2(R+1)$, by following an altered update back to its first disagreement. For large $L$ a union bound over such sequences gives at most $L(C(R+1)T)^h/h!$, using the ordered Poisson factorial moments even at repeated sites. This too decays faster than any power. The corresponding TASEP comparison with the line uses the same argument with nearest-neighbor clocks, needing no run restriction.

For each $x$ choose a seam far from both $0$ and $x$, placing the two sites in their indicated order and separation on the integer line. The stationary input covariance at those sites is $\chi\Pr(Q_t=x)$ by Bernoulli conditioning, with negative displacements impossible for Toom. The nearest-neighbor TASEP formula follows from its common-clock coupling in exactly the same way. Hence the error in replacing $a(x)$ by this probability is smaller than every inverse power uniformly over the representatives. The line displacements have uniformly bounded higher moments for $t\le T$ as in the coupling proof or by bounded jump rates. For $c(b)$ compare the two distant cuts to separate independent copies on disjoint intervals about the cuts (to independent lines for TASEP). Their initial spins and internal clocks may be copied from disjoint parts of the ring. Each current has fourth moment at most polynomial in $L$, by counting attempted rings and inputs, or by the single bond clock in TASEP. Cauchy–Schwarz on the coupling failure event gives $L c(b)\to0$. This proves (C1).

For later use the centered total current differs from the time integral of its compensated instantaneous drift by a martingale of second moment at most $Ct$, uniformly in $L$. Indeed a successful jump of length $d$ contributes $\pm d/\sqrt L$. At equilibrium the expected rate per site of such jumps is bounded by $C p^d$ in Toom, and TASEP has only unit jumps. Sum the expected squared jump rates.
