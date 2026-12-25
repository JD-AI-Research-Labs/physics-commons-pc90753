# Equality in an ordered path comparison

This lemma is about continuous paths on the whole real line. Let $W(0)=0$ and suppose $W$ and $D-D(0)$ each have the law of a two-sided Brownian motion of variance rate $\sigma^2>0$ with the same positive drift $b$. They may be dependent. Assume $E|D(0)|<\infty$ and that for each deterministic $r$ the pair
$$
           (W(r+\cdot)-W(r),\,D(r+\cdot)-W(r))
$$
has the law of $(W,D)$. Finally assume that almost surely every finite increasing list of rational times $u_i$ admits nondecreasing real times $v_i$ such that
$$
                         W(v_i)=D(u_i).
$$

**Lemma.** There is a finite random $\tau$, independent of $W$, such that
$$
                         D(u)=W(u+\tau)\qquad (u\in\mathbb R).       \tag{L1}
$$

## Counts of downward crossings

For $h>0$ let $N_X(a,h)$ be the largest number of ordered downward crossings of $[a,a+h]$ by $X$ on the whole line. A crossing uses a time of value strictly above $a+h$ followed by a time of value strictly below $a$. The next crossing must start later. We can use rational times by continuity, so the counts are measurable. They are finite since both paths tend to the two appropriate infinities by the law of large numbers and are uniformly continuous on every compact interval. The ordered-list hypothesis gives $N_D(a,h)\le N_W(a,h)$ simultaneously for all $a,h$.

Fix a positive rational $h$ and integer $k\ge1$. Write
$$
 g(a)=\min(k,N_W(a,h))-\min(k,N_D(a,h)),\qquad
 B_j=\sup_{u\le j}W(u).
$$
The variable $B_j-W(j)$ is integrable with a law independent of $j$, by the maximal bound for Brownian motion with negative drift. For example apply the exponential martingale with parameter $2b/\sigma^2$ to the path read backward from $j$ relative to $W(j)$ to bound its supremum tail by $\exp(-2bx/\sigma^2)$ for $x>0$. By joint stationarity after recentering, each integral of $g$ on $[B_j,B_{j+1}]$ has the same expectation. For positive integers $l$,
$$
 l\,E\int_{B_0}^{B_1}g(a)\,da
     =E\int_{B_0}^{B_l}g(a)\,da = O_k(1+\sqrt l).
$$
Indeed replacing the integration interval by $[0,bl]$ costs at most $kE(|B_0|+|B_l-bl|)=O_k(1+\sqrt l)$. Replacing $D$ by $D-D(0)$ in the second count then costs at most $2k E|D(0)|$, since this just translates its interval of integration. The two remaining expectations cancel by equality of the marginal path laws. Therefore the nonnegative integral over every $[B_j,B_{j+1}]$ vanishes almost surely. Their union for integer $j$ covers the line. Taking all $k$ and rational $h>0$ proves equality of the counts for almost every $a$ for each such $h$, simultaneously almost surely.

## No skipped intervals

Fix good paths. For each rational $u$ the preimage $W^{-1}(D(u))$ is compact and nonempty. The finite-list condition and a diagonal subsequence give a single nondecreasing choice $v(u)$ on the rationals. It tends to both infinities at the corresponding ends. At every real $t$ the left and right limits $v_-,v_+$ are finite and
$$
                   W(v_-)=W(v_+)=D(t)
$$
by continuity. If $v_-<v_+$, $W$ is nonconstant between them almost surely, since a Brownian path has no constant interval. Suppose it reaches a value strictly above $\ell=D(t)$. Take a rational $h>0$ so small that an open set of bands $[a,a+h]$ lies strictly between $\ell$ and that value. Each such band admits an additional downward crossing on $[v_-,v_+]$. In fact take a maximal ordered list for $D$, moving its witness times off $t$ by continuity. If a crossing straddles $t$, end it at value $\ell$ at $v_-$ in $W$. Every other witness maps via $v$ to the appropriate side of the gap. This leaves the entire excursion available for one further crossing. When the path goes below $\ell$, instead choose bands strictly below $\ell$ and start any straddling crossing at $v_+$ after the excursion. In both cases the additional crossing contradicts equality almost everywhere in $a$.

Hence $v$ extends continuously to $\mathbb R$ and $D=W\circ v$. It must be strictly increasing since $D$ has no constant interval. It is onto by its limits at infinity.

## The time parametrization

We include a pathwise clock argument so that no adaptedness of $v$ is necessary. For a continuous path $X$ on $[s,t]$, count the maximum number $C_\delta(X;s,t)$ of time-ordered intervals with disjoint interiors on each of which its range (maximum minus minimum) is at least $\delta$. Greedily end the first interval as soon as the range reaches $\delta$, restart there and repeat. This realizes the maximum by induction on the earliest possible end of each interval. The count is unchanged by a continuous strictly increasing change of time, with the endpoints changed accordingly, and by adding constants.

For the Brownian law above, almost surely for **all** real $s<t$,
$$
 \lim_{j\to\infty} 2^{-2j} C_{2^{-j}}(X;s,t)
     =\frac{t-s}{m_\sigma},                                      \tag{L2}
$$
where $0<m_\sigma<\infty$ is the expected time for a driftless Brownian motion of variance rate $\sigma^2$ to reach range one. Indeed on a fixed deterministic interval (using increments from $s$) the durations in the greedy construction continued indefinitely are independent and identically distributed by the strong Markov property. After dividing durations by $\delta^2$ they have the range-one law with drift $b\delta$ by Brownian scaling. Their second moments are uniformly bounded for $0<\delta\le1$, since each unit time step has a uniformly positive probability of an increment exceeding one. Their means converge to $m_\sigma$ by convergence in total variation of the drifted Brownian laws on every bounded interval to the driftless law, and the uniform geometric tails. For that convergence one can use the density $\exp(b\delta X(T)/\sigma^2-(b\delta)^2T/(2\sigma^2))$ under the driftless law up to time $T$, immediately verified on Gaussian increments.

For fixed rational endpoints, bound the count above and below by comparing the elapsed time for $\lfloor c/\delta^2\rfloor$ intervals with $t-s$, for positive rational $c$ on either side of $(t-s)/m_\sigma$. Chebyshev's inequality gives failure probability $O_c(\delta^2)$ at small $\delta$. Sum on the dyadic sequence and apply Borel–Cantelli. Monotonicity in the interval extends the limit to all real endpoints. This proves (L2) and it holds for both paths, including the possibly dependent vertical shift in $D$. Applying it to the matched intervals gives $v(t)-v(s)=t-s$, so $v(t)=t+\tau$.

The shift is unique by the drift to infinity, and measurable. For example it is the unique zero in $r$ of the continuous function $\sum_{j\ge1}2^{-j}\min(1,|W(u_j+r)-D(u_j)|)$ where $(u_j)$ enumerates the rationals. Existence of a zero on a compact rational interval is a measurable minimum test. The shift is unchanged by the joint recentering in the hypothesis. Thus conditioning the law of $W$ on any positive-probability event of $\tau$ gives a law invariant under recentering at integer times, absolutely continuous with respect to the original law. That law is ergodic under the invertible unit shift since the path is encoded by its independent identically distributed unit segments of increments. The invariant density is constant almost surely. This proves independence and (L1).
