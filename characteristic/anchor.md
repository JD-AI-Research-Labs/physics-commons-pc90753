# The one-point variance at the anchor

For the stationary anchored chain of [PC-90753](https://github.com/OpenRSI-Foundation/physics-commons/issues/5787), at each fixed $0<\lambda<1$, we propose the bounds
$$
      c_\lambda n^{2/3}\le \operatorname{Var}_{\nu_n} M_n
         \le E_{\nu_n}(M_n-\mu n)^2\le C_\lambda n^{2/3}.           \tag{A1}
$$
Here $M_n$ is the sum of the first $n$ spins, $\mu=2p-1$, $p=1/(1+s)$ and $s=\sqrt\lambda$. In particular these bounds would give Milestone 2. They do not identify the distributional limit in Milestone 3.

**Upper bound.** For the auxiliary stationary input system [the ring identity](ring.md), [commutation argument](commuting.md) and [exchange comparison](exchange.md) give $E|Q_t-vt|^2\le Ct^{4/3}$ for $t\ge1$ at $v=2(1+s)^2$. Substitution in [the earlier boundary argument, (B1)](boundary.md) gives the upper bound in (A1), and more generally $E_{\nu_n}|M_n-\mu n|^d\le C_{d,\lambda} n^{d/3}$ for each fixed $d\ge2$.

**Plan for the lower bound.** Couple the anchored system to the input system with a small nonzero drift. The difference of their heights at the output can only visit values in an order already present at the input. If the anchored height were concentrated, the two ordered paths would have the same Brownian increment law in a joint limit. [Equality in the path comparison](limit.md) then forces a random time shift. A [quadratic response to changing the input rates](shift.md) rules this out. We detail the coupling and passage to the limit here.

## 1. Two height profiles

Fix $n$, put $m=n^{2/3}$, $t=n/v$, $a=-n^{-1/3}$ and use input rates $\alpha=se^a,\ \beta=se^{-a}$. Use independent Poisson clocks of both signs at each site as in [the setup](proof.md). The anchored and comparison chains use the same bulk clocks, and only the comparison chain receives the two independent input streams. Run on the whole time axis in joint stationarity. To construct this, run from the distant past. A ring of either sign at a site sets that spin to the opposite of the clock sign, even when the ring was inactive. Thus successive rings at sites $1,\ldots,n$ erase any initial state in each system. Such a sequence occurs in a finite interval before any given time almost surely. This gives a causal stationary coupling. Its comparison marginal is the product stationary law at $p_a=pe^a/(1-p+pe^a)$. Its anchored component is independent of the two input streams.

Use half-spin heights, or spatial increments $\eta_i-1/2$ with $\eta_i$ the indicator of plus. Let $H_i(u)$ be the comparison height at physical time $u$, with $H_0(-t)=0$ and boundary changes given by minus the input signs. Let $A_i(u)=M_i(u)/2$ be the anchored height, $A_0=0$. Each height changes at a cut by minus the signed transport through that cut. Define the integer differences
$$
      d_i(u)=H_i(u)-A_i(u),\qquad
      W_n(x)=d_0(-t+mx)/\sqrt m,\quad D_n(x)=d_n(mx)/\sqrt m .
$$

## 2. The order of visited levels

At every $i\ge1$, for every finite ordered list of times, the corresponding values of $d_i$ are attained by $d_{i-1}$ in that order. Repetitions and nondecreasing witness times are allowed. All paths use the post-event value at a jump.

To prove this fix the site, and write $d_i=d_{i-1}+x-y$ with $x,y$ the comparison and anchored occupations at the site. At a local clock both are set to the same occupation, so $d_i$ becomes $d_{i-1}$. These clocks occur arbitrarily far back. An arrival from the preceding cut in both systems must have the same sign, since it is a continuation of the same upstream clock. Again both occupations become equal. For a mark arriving only in the comparison system, a plus lowers $d_{i-1}$ by one and sets $x=1$ while a minus raises $d_{i-1}$ by one and sets $x=0$. Thus $d_i$ either stays unchanged or moves by one to the **old or new** value of $d_{i-1}$. For example, on a plus the old value is $d_{i-1}^{\rm old}+x-y$ and the new one is $d_{i-1}^{\rm old}-y$. If the mark reaches only the anchored system interchange the copies and change the sign. Downstream events have no effect. Poisson events at distinct origins are almost surely nonsimultaneous.

Start with a local clock before the first requested time. Keep a witness time for the current value in the input to this site. When the value stays the same, retain the witness. At a change choose a witness at the event or just before it if the old input level is used. Such a choice strictly after all earlier events under consideration is possible by local finiteness. Recording the witnesses at the requested times proves the assertion. Iterating over the $n$ sites and rescaling gives the finite-list property for $D_n,W_n$.

## 3. A Brownian pair under hypothetical concentration

Suppose along a subsequence $\operatorname{Var} M_n/m\to0$. By stationarity
$$
             (A_n(mx)-A_n(0))/\sqrt m\longrightarrow0
$$
in $L^2$ for each fixed $x$. Meanwhile $W_n$ and
$$
                 Y_n(x)=(H_n(mx)-H_n(0))/\sqrt m
$$
each have the law of the oriented increments of a signed Poisson walk with up rate $\beta$ and down rate $\alpha$, scaled by $\sqrt m$ in space and $m$ in time. For $Y_n$ use stationary marked reversal, as in [proof.md](proof.md). Since $\sqrt m(\beta-\alpha)\to 2s$ and $\alpha+\beta\to2s$, the marginal limits are two-sided Brownian motions with drift and variance rate both equal to $2s$.

Also $\sup_n E D_n(0)^2<\infty$ by [the tilted estimate](uniform.md) and the first calculation in [shift.md](shift.md), which uses only the upper bound in (A1). Pass to a joint subsequence of $W_n,Y_n,D_n(0)$ and the countably many anchored differences above at rational times, using tightness in the product of the two local Skorokhod path spaces and countably many real coordinates. The two paths have continuous limits, by the Poisson invariance principle. Write the limits as $W,Y,D(0)$ with all anchored differences zero, and set $D(x)=Y(x)+D(0)$. Thus $D_n$ converges jointly with $W_n$ at all fixed finite lists of times, including irrational times by the same $L^2$ estimate. We require no process tightness for the anchored height. Fatou's lemma gives $E|D(0)|^2<\infty$.

The pair $(W,D)$ is stationary under common time shifts followed by subtracting the new value of $W$ at zero from both paths. Indeed starting the two observation windows $mr$ later and changing the common height origin by $-d_0(-t+mr)$ preserves the joint law by stationarity of the coupled spin and mark processes. Pass this identity to finite-dimensional limits.

To pass the order property to the limit we must keep witnesses in bounded time ranges. For any fixed $K>0$,
$$
 \lim_{R\to\infty}\limsup_n
 \Pr\{\exists |x|>R:\ |W_n(x)|\le K\}=0 .
$$
For positive $x$ use $Ee^{-\theta W_n(x)}=\exp(x\,m[\beta(e^{-\theta/\sqrt m}-1)+\alpha(e^{\theta/\sqrt m}-1)])\le e^{-cx}$ for a sufficiently small fixed $\theta>0$ and large $n$. The exponential is a nonnegative supermartingale, so the probability of falling to $K$ or below after $R$ is at most $e^{\theta K-cR}$ by the maximal inequality. Apply the same estimate to the negative branch read backwards with sign reversed. Left limits at the jumps do not affect the bound, by taking a slightly larger $K$.

For a fixed finite rational list, with arbitrarily high probability all the $D_n$ values lie in $[-K,K]$ and then all their witnesses lie in $[-R,R]$, for large fixed $K$ and $R$. In taking the limit the path $W_n$ converges locally uniformly under a Skorokhod representation because its limit is continuous. Along any subsequence with witnesses in this compact interval, extract convergent witness times and obtain the ordered equalities for $W,D$. Thus the probability of a representation in the limit is at least the limsup of the probabilities with compact witnesses. Let the error go to zero and intersect over all rational lists.

## 4. Contradiction

The [path lemma](limit.md) now gives $D(x)=W(x+\tau)$ with $\tau$ independent of $W$. In particular $D(0)$ has zero mixed moment with the centered square of every fixed centered increment of $W$, by conditioning on $\tau$ and using the Gaussian third moment. But [the response calculation (R3)](shift.md) gives a strictly negative such mixed moment. This contradiction proves a positive lower limit of $\operatorname{Var}M_n/n^{2/3}$. The finite remaining sizes have positive variance by irreducibility. This completes the proof of (A1).

## Fluctuations on a time interval

In fact for every fixed $b>0$ the lower bound also holds in the averaged form
$$
      \liminf_{n\to\infty}\frac{1}{bm}
      \int_0^b E\big(M_n(mx)-M_n(0)\big)^2\,dx>0,\qquad m=n^{2/3}.
$$
Indeed write $F_n(x)$ for the mean square in this integral divided by $m$. By stationarity and the triangle inequality, $F_n(x)\le 2F_n(y)+2F_n(x-y)$ and $F_n$ is even. Integrating over $0\le y\le b$ bounds the supremum for $0\le x\le b$ by $6b^{-1}\int_0^b F_n(y)\,dy$. If the latter tends to zero on a subsequence, $F_n(x)\to0$ for every fixed $x$, by subdividing longer intervals. This is precisely the vanishing anchored difference used in §3. The second moment bound on $D_n(0)$ comes from the upper bound alone, and the term involving $A$ in (R1) vanishes by independence, regardless of concentration at time zero. Hence the same contradiction applies.
