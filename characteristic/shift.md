# A quadratic response rules out a random time shift

Set $m=n^{2/3}$, $t=n/v$, $T=4n$, $a=-n^{-1/3}$ and
$$
 r_+=\alpha_a=se^a,\qquad r_-=\beta_a=se^{-a},\qquad
 j_a=r_+-r_-,\qquad \chi_a=p_a(1-p_a),\qquad
 v_a=(r_++r_-)/\chi_a .
$$
The same argument works for $a=-\gamma n^{-1/3}$ with any fixed $\gamma>0$.
Start the input system in product law $p_a$ at time $-T$. Couple it by the same bulk clocks to the stationary anchored chain. Initial states are independent of future clocks and arrivals. The anchored chain uses no arrivals. Let $J_0(b,c]$ denote the signed input from $b$ to $c$, extended by orientation. On any fixed compact interval of $u$ and for sufficiently large $n$, put
$$
 W_n(u)= -J_0(-t,-t+mu]/\sqrt m,\qquad
 D_n(u)=\frac{\sum_{i=1}^n(\eta_i(mu)-1/2)-J_0(-t,mu]-M_n(mu)/2}{\sqrt m},
$$
where $M_n$ is the anchored spin sum. These heights are measured in half spin units. Continue the clocks and inputs past time zero.

**Claim.** For any joint finite-dimensional limit of $(W_n,D_n)$ at rational times, the mixed moment in (R3) below is strictly negative for sufficiently large fixed integer $K$. This rules out the random shift in [the path lemma](limit.md).

We use [the uniform displacement estimate](uniform.md) and [the upper bound at the anchor](anchor.md),
$$
 \sup_{0\le u\le T} E|Q_u-v_a u|^8\le C m^8,\qquad
 E(M_n(0)-\mu n)^2\le C m.
$$
Here $Q$ uses the tilted stationary law. Define
$$
 Z=\sum_{i=1}^n(\eta_i(0)-p)-J_0(-t,0],\qquad
 A=(M_n(0)-\mu n)/2 .
$$
Then $\sqrt m D_n(0)=Z-A$. The general-time covariance calculation of [spread.md](spread.md) applies with $\chi_a,v_a$ and centered currents, since signed current variance per unit time is $r_++r_-=\chi_a v_a$. Thus
$\operatorname{Var}Z=\chi_a E|Q_t-n|=O(m)$, as $|v_at-n|=O(m)$.
Also $EZ=n(p_a-p)-t j_a=O(\sqrt m)$ by Taylor expansion and $\chi v=2s$. Hence $\sup_n E D_n(0)^2<\infty$.

## Curvature in a local input score

For $R>0$ let $I_R=[-T,0]\cap[-t-R,-t+R]$ and let $S_R$ be the signed input on $I_R$ minus $j_a|I_R|$. Set $L_R=S_R^2-(r_++r_-)|I_R|$. We first show
$$
 E[(Z-A)L_T]=n\chi_a(1-2p_a)-t j_a+O(e^{-c_0 n}).                 \tag{R1}
$$
The anchored term vanishes by independence. For $Z$ alone, tilt the input parameter and the initial product parameter from $a$ to $a+b$ over $[-T,0]$. The mean becomes $n(p_{a+b}-p)-t j_{a+b}$ by stationarity. Differentiating twice at zero is justified by finite exponential moments. With $X=\sum_i(\eta_i(-T)-p_a)$ the second derivative of the likelihood is
$$
 L_T+2XS_T+X^2-n\chi_a.
$$
In the last three terms together we may replace $Z$ by the same observable started from a deterministic configuration, at an exponentially small cost. Indeed, a clock of either sign at sites $1,\ldots,n$ successively before time zero erases the entire initial configuration, by the ordered-clock coupling of [upper.md](upper.md). Failure has probability exponentially small in $n$. The change in $Z$ is at most $n$ and the scores have polynomially bounded fixed moments. After replacement the expectation against $2XS_T+X^2-n\chi_a$ is zero by conditioning on the clocks and inputs. This proves (R1).

Let $\mathcal F_R$ reveal the initial configurations, all bulk clocks throughout $[-T,0]$, and only the inputs on $I_R$. For $R\ge K_0m$ with $K_0$ a sufficiently large constant,
$$
 \|Z-E[Z\mid\mathcal F_R]\|_2^2\le C m(m/R)^7 .                 \tag{R2}
$$
This is [the localization estimate (B2)](boundary.md) with unequal rates. Explicitly, let $e_\pm(u)$ denote the exit probabilities for an insertion at age $u$, including immediate passage. The centered covariance identities just used give
$$
 \int_0^w\sum_{\pm}r_\pm e_\pm(u)\,du=\chi_a E(Q_w-n)_+,\qquad
 \int_0^w\sum_{\pm}r_\pm(1-e_\pm(u))\,du=\chi_a[n-E(n-Q_w)_+].
$$
The first identity is Poisson insertion for the covariance with negative input. The second follows by subtraction using $EQ_w=v_aw$. As in (B2), the Poisson variance bound on unrevealed arrivals costs at most
$\chi_a[E(Q_{t-R}-n)_++E(n-Q_{t+R})_+]$, omitting a term when its interval is empty. The deviations required are at least $v_aR-|v_at-n|\ge c_1R$. The eighth moment gives (R2).

Given $\mathcal F_R$, the additional score $S_{2R}-S_R$ is independent and centered. Thus $E[L_{2R}-L_R\mid\mathcal F_R]=0$, and $\|L_{2R}-L_R\|_2\le C R$ for $R\ge1$ by the Poisson fourth moment. Since $A$ is revealed,
$$
 |E[(Z-A)(L_{2R}-L_R)]|
 \le C\sqrt m(m/R)^{7/2}R=Cn(m/R)^{5/2}.
$$
Double $R$ from $Km$ until $I_R$ is full. Summing and applying (R1),
$$
 \frac1n E[(Z-A)L_{Km}]
 =\chi(1-2p)+o(1)+O(K^{-5/2}).
$$
Choose $K$ fixed and sufficiently large. Since $p>1/2$ this mixed moment stays strictly negative, bounded away from zero.

## Passing to the limit

By the Poisson invariance principle $W$ is a two-sided Brownian motion of variance rate $2s$ and drift $2s$ (drift $2s\gamma$ for the general choice). For fixed $K$ the score $S_{Km}/\sqrt m$ is minus the centered increment $W_n(K)-W_n(-K)$ for all sufficiently large $n$. Also $L_{Km}/m$ has uniformly bounded fourth moments by the centered Poisson eighth moment. Together with the second moment bound for $D_n(0)$ this gives uniform integrability of their product by Hölder. Since $m^{3/2}=n$, any such joint limit satisfies, with $U=W(K)-W(-K)-E[W(K)-W(-K)]$,
$$
                   E[D(0)(U^2-4sK)]<0.                        \tag{R3}
$$

Under the conclusion $D(u)=W(u+\tau)$ of [the path lemma](limit.md), the shift $\tau$ is independent of $W$. Conditional on $\tau$, $D(0)=W(\tau)$ and $U$ are jointly Gaussian, with $U$ centered and of variance $4sK$. The conditional expectation in (R3) would vanish by the centered Gaussian third moment. This proves the claimed incompatibility.
