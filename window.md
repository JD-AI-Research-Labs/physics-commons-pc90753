# A self-contained power-exponent version of the height window

The concentration theorem is due to [Xinyi Bai, #6896, Theorem 2](https://github.com/wwwbxy123/physics-commons-solutions/blob/8f3ac30ec2d5ebd425948f7398e489e5db48d115/pc-90753/PROOF.md). We give a verification of the powers sufficient here, following its boundary comparison, moving average and time-dependent exponential method. We use conditional projection of the **whole truncated current** on block counts instead of expanding in marked endpoints. We allow extra logarithms. This appendix gives no priority claim for sublinear variance.

For fixed $0<\lambda\le1$ let $a=3/8$ for $\lambda<1$ and $a=1/4$ at $\lambda=1$. For any $K>0$ we prove

$$
 \nu_n(|M_n-\mu n|>C_{\lambda,K}n^a(\log n)^{10})\le n^{-K},
 \qquad n\ge2,\qquad \mu=2p-1,\quad p=(1+\sqrt\lambda)^{-1}. \tag{W1}
$$

Throughout, bounds denoted by $\lesssim$ can depend on $\lambda,K$. Take $n$ sufficiently large. Probability budgets in the proof may use any prescribed extra fixed powers of $n^{-1}$.

## Stationary comparison

Use independent plus and minus clocks at each site of rates $\lambda,1$. Each acts only at a spin of its sign. Add independent Poisson inputs of each sign at rate $s=\sqrt\lambda$. A mark sets the first site to its sign if different, continuing right past equal signs. Start from independent spins of law $p$. As in [the one-site calculation](current.md), the first spin is stationary, independent at the terminal time of its past output, since the reversed output has deterministic rates even given the initial state of the reversed chain. Induction therefore gives the product law at every fixed time. Every cut sees the same Poisson pair from the left independent of the initial spins and clocks strictly to its right.

Use a height with increments equal to spins, whose left endpoint moves by minus twice the sign of each input. A plus clock at $i$ takes the minimum of each height at $x\ge i$ with $h(i-1)+x-i-1$, leaving earlier heights unchanged. This follows by testing if the string from $i$ through $x$ is all plus. A minus clock is its sign reversal. A plus boundary arrival does the same minimum with the **new** left height plus the distance from that boundary, and a minus arrival uses the maximum with the new left height minus the distance. Thus height order is preserved for common bulk clocks if boundary order is maintained. At an unmatched input this uses the unit bound on the other profile's slopes.

Set $v=2(1+s)^2$ and $t=n/v$. On $[-4n,0]$ run the stationary input model on $1,\ldots,n$ with its boundary height normalized to zero at $-t$. The event that the whole boundary path is nonnegative has probability at least $c_\lambda/n$, as does the nonpositive event. On each side of $-t$ read outward. The walks are independent symmetric Poissonized walks. Given $k$ steps the probability to stay nonnegative is $2^{-k}\binom{k}{\lfloor k/2\rfloor}\ge c/\sqrt{1+k}$ by reflection and the central binomial estimate. Average by Jensen.

Start an anchored copy with the same initial slopes and use the height comparison. It agrees at time zero with any other anchored copy except on a bulk-clock event of probability at most $e^{-cn}$. Indeed waiting in order for one clock of either sign at sites $1,\ldots,n$ takes a sum of independent exponentials of rate $1+\lambda$. Each step permanently couples the next site because a local clock sets it to the opposite of its clock sign and earlier influences coincide. A second anchored copy started independently in stationarity, and the clock event, are independent of the boundary path. Consequently the tail probability on the left of (W1), at any threshold, is bounded by $C n$ times the same two-sided tail for the centered terminal height of the comparison process plus $e^{-cn}$.

We may thus work on $[0,t]$ with a stationary input system on $[-2n,3n]$ normalized by $h(0,0)=0$ and estimate $h(n,t)-\mu n$. The law agrees by the Poisson property at cut zero and the product law at the start of the final interval.

## A moving average

Write $W=\lceil n^{2a}\rceil$, $\phi(z)=(W-|z|)_+/W^2$ and

$$
 U(u)=\sum_y\phi(y-vu)(h(y,u)-\mu y).
$$

The weights sum to one by linear interpolation of integer translates. At the two endpoints replacing the point heights by $U$ costs at most $C\sqrt{W\log n}$ with failure probability below $n^{-K-6}$ by Hoeffding on the product slopes.

Take $R=\lceil C_0\log n\rceil$ with $C_0$ sufficiently large. With arbitrarily high polynomial probability there is no homogeneous string of length $R$ at any time. Indeed under stationarity at a fixed time the failure probability is at most $C n p^R$. For any bad set of states, its probability of being visited during $[0,t]$ is bounded by $1+C n^2$ times its stationary probability, by counting entrances, whose mean equals that of exits. We will also use this estimate for other fixed state tests.

Until the first bad state a jump changes $U$ by at most $2R/W$, at total relevant rate at most $C W$. The compensated jump term at time $t$ is therefore bounded by

$$
 C R\left(\sqrt{n\log n/W}+\log n/W\right)
$$

except with probability at most $n^{-K-6}$. For example, for the stopped martingale the exponential moment at parameter $|\theta|\le W/(2R)$ is at most $\exp(C\theta^2 n R^2/W)$ by the jump compensator and $e^x-1-x\le x^2$ for $|x|\le1$. Optimize with the parameter capped at that endpoint. The starting bad event is included in the discarded probability.

On the good event the drift from jumps is $-\sum_y\phi(y-vu)j_y$, with

$$
 j_y=2\sum_{d=1}^R
    \big(\lambda\mathbf1_{\{\text{last }d\text{ spins through } y \text{ all plus}\}}
              -\mathbf1_{\{\text{same all minus}\}}\big).
$$

The derivative from translating the weight is, almost everywhere, $v\sum_x\phi(x-\lfloor vu\rfloor-1)(\sigma_x-\mu)$, by the difference of two successive averaged heights. Replacing the translate here by $\phi(x-vu)$ costs at most $C\sqrt{\log n}/W^{3/2}$ at every time with the same type of probability. For integer translates the difference coefficients have size at most $W^{-2}$ on $O(W)$ sites. Use Hoeffding, a union over all needed translates, the entrance bound, and linear interpolation.

It remains to integrate, up to sign, a weighted average of

$$
 F_y=j_y-v(\sigma_y-\mu).
$$

We show the necessary cancellation using only the number of plus spins on larger intervals.

## Conditional projections

For an interval ending at $y$ with length $b\ge R$, let $F_{y,b}$ be the product-law conditional expectation of $F_y$ given its plus count $k$. With $z=k/b$ and falling factorials,

$$
 F_{y,b}=2\sum_{d=1}^R
     \left(\lambda\frac{(k)_d}{(b)_d}
               -\frac{(b-k)_d}{(b)_d}\right)-2v(z-p).
$$

Let $\gamma=1$ for $\lambda<1$, $\gamma=3/2$ at $\lambda=1$. For $|z-p|\le C_1\sqrt{\log n/b}$ we have, uniformly for $R\le b\le 2\sqrt n$,

$$
 |F_{y,b}|\lesssim (\log n)^4 b^{-\gamma}. \tag{W2}
$$

For $b\le(\log n)^2$ this follows from the bound $O(R)$, enlarging the constant. Otherwise $z$ is in a fixed compact subinterval of $(0,1)$ for large $n$. The products $(bz)_d/(b)_d$ differ from $z^d$ in value and first derivative by $O(d^3 c^d/b)$ for some $c<1$. Indeed the factors $(z-i/b)/(1-i/b)$ are positive and bounded above by a constant strictly below one, their errors are $O(i/b)$ and the same holds for the errors of their derivatives. Telescope products and differentiate, absorbing a bounded number of missing factors. The geometric tails and their derivatives past $R$ are negligible (at most $n^{-10}$ by increasing $C_0$). The limiting flux $2(\lambda z/(1-z)-(1-z)/z)$ is zero at $p$ and has derivative $2v$ there. Thus the remainder is $O((z-p)^2+1/b+n^{-10})$. In the symmetric case the flux and finite correction are odd about $1/2$. Taylor's theorem and the derivative estimate improve this to $O(|z-p|^3+|z-p|/b+n^{-10})$, proving (W2).

Take dyadic lengths $b=2^j R$ up to $B$ with $B$ the largest such length at most $\sqrt n$. The conditional expectation of $F_{y,b}$ given the $2b$ count equals $F_{y,2b}$, by uniform sampling conditional on either count. Use the telescoping expansion with terms $F_y-F_{y,R}$, $F_{y,b}-F_{y,2b}$ and $F_{y,B}$. In the following bound the first term has length $R$ and is bounded by $O(R)$. Each middle term is a function on its length $l=2b$ with zero conditional mean given the count. To use (W2) everywhere, clip the middle term to the interval $[-A_l,A_l]$ for $A_l=C(\log n)^4 l^{-\gamma}$ and subtract its conditional mean given that count. This gives a centered variable of absolute size at most $2A_l$. At good counts in both blocks the clipping does nothing. At good larger counts the subtracted mean is negligible: restrict the larger count deviation to $C_2\sqrt{\log n/l}$ and allow a larger constant $C_1$ for the smaller count in (W2). Sampling without replacement has Hoeffding tails, so the conditional probability of an excessive smaller deviation is at most $n^{-K-20}$ if $C_1$ is sufficiently large relative to $C_2,K$. The original variable is $O(R)$. Take $C_2$ large enough that all actual counts obey its bound simultaneously throughout the time interval except on probability $n^{-K-6}$ by the entrance argument. These changes therefore cost less than one in the time integral for large $n$. The first term also fits $A_R$ by enlargement.

## Time integral of a block difference

Write $g_y$ for one modified centered term of length $l$. For a unit vector $f$ in the stationary product $L^2$, condition first on the exterior and on the count in this block. Subtract the square of the conditional mean of $f$ from $|f|^2$ (use the modulus squared in the complex case). Cauchy–Schwarz gives

$$
 |\pi(g_y |f|^2)|\le 4 A_l
       \big(\pi\,\mathrm{Var}(f\mid\text{exterior, count})\big)^{1/2}
 \lesssim A_l l\,\sqrt{D_y(f)}.
$$

Here $D_y$ is the sum of mean squared differences for adjacent transpositions inside that block. For the last step one needs only the canonical path Poincaré inequality. Reveal the spin labels in uniformly permuted order of a fixed list, reading positions from left to right. At each position with $m$ labels left, the variance of the conditional means over the next label is bounded by $(2m)^{-1}$ times the sum over remaining positions of the mean square change under their transposition with this position, by coupling choices by a swap and applying Jensen. Summing the martingale variances and writing each transposition as at most $2l$ adjacent swaps gives at most $C l^2$ times the mean sum of adjacent costs: each adjacent bond occurs at most twice per path, the measure is invariant, and the sum of weights $1/m$ over choices at each starting position is one.

The full stationary Dirichlet form $\mathcal D(f)=-\operatorname{Re}\pi(\bar f\,\mathcal L f)$ controls the sum of adjacent costs since every opposite adjacent pair can exchange at rate at least $\lambda$. With overlaps counted, $\sum_y D_y(f)\le C_\lambda l\mathcal D(f)$. Since $\sum_y\phi(y-vu)^2\le C/W$,

$$
 \left|\pi\left(|f|^2\sum_y\phi(y-vu)g_y\right)\right|
 \le C A_l\sqrt{l^3/W}\sqrt{\mathcal D(f)}.
$$

The finite-state Feynman–Kac equation, by differentiating the squared $L^2$ norm along the backward evolution started from one at the terminal time, now bounds the exponential moment of the time integral at parameter $\theta$ by $\exp(C t\theta^2 A_l^2 l^3/W)$. Indeed maximizing $-x^2+C|\theta| A_l\sqrt{l^3/W}\,x$ suffices for the norm growth. Both tails therefore cost at most $C A_l\sqrt{n l^3\log n/W}$ each in magnitude at failure probability $n^{-K-6}$ per length.

Finally clip $F_{y,B}$ at $A_B$. Its unconditional mean is negligible by the product expectation of the current, which differs from zero by $O(p^R)$, and the count tails. At fixed time split the sites by residue modulo $B$ to obtain independent blocks in each class. Hoeffding within classes and summing bounds over them gives a weighted sum of size at most $C A_B\sqrt{B\log n/W}$ plus the negligible mean. Indeed each class contains at most $C W/B$ nonzero coefficients of size at most $1/W$. Union over integer translates, interpolate and use the entrance estimate as before. The time integral thus costs at most $C n A_B\sqrt{B\log n/W}+1$.

For $\lambda<1$ the power in the largest block-difference bound is $\sqrt{n B/W}$ and that in the last bound is $n/\sqrt{BW}$, both of order $n^{3/8}$. For $\lambda=1$ they are $\sqrt{n/W}$ and $n/(B\sqrt W)$, both of order $n^{1/4}$. The martingale, smoothing and linear errors satisfy the same power bounds. The stated logarithmic slack absorbs the dyadic sum and all unions, including the comparison loss. This proves (W1).
