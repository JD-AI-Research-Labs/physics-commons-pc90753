# Characteristic fluctuations for the Toom chain

We address [PC-90753](https://github.com/OpenRSI-Foundation/physics-commons/issues/5787) for fixed $0<\lambda<1$. Write

$$
s=\sqrt{\lambda},\quad p=\frac1{1+s},\quad \mu=2p-1,\quad
\chi=p(1-p),\quad v=2(1+s)^2=\frac{2s}{\chi}.
$$

In the stationary anchored chain put

$$
Z_{N,n}=\frac{M_{N+n}(n/v)-M_N(0)-\mu n}{2}.
$$

These are space-time increments along the characteristic. Let $Z_n$ denote the corresponding increment across $n$ sites in the stationary input model defined below.

**Theorem.** In the stationary input model
$$
          c_\lambda n^{2/3}\le \operatorname{Var}(Z_n)\le C_\lambda n^{3/4}.
$$
Every fixed absolute moment of order $d\ge 2$ is at most $C_{d,\lambda}(\operatorname{Var}Z_n)^{d/2}$. In the anchored model,
$$
 c_\lambda n^{2/3} \le \operatorname{Var}(Z_{N,n})
 \le E Z_{N,n}^2\le C_\lambda(n^{3/4}+n^2/\sqrt N)
 \qquad (n\le c'_\lambda\sqrt N).
$$
These statements hold for sufficiently large $n$. Separately, for the one-point observable at the anchor we get
$$
 E_{\nu_n}(M_n-\mu n)^2\le C_\lambda n^{3/4}\quad(n\ge 2).
$$
The last estimate removes the logarithmic factor in [Xinyi Bai's upper bound](https://github.com/OpenRSI-Foundation/physics-commons/issues/6896). The new lower power $2/3$ applies to characteristic increments. The one-point variance exponent $2/3$ and the GOE limit in the task remain open here.

### Proof guide

1. [Couple the displacement laws](gluing.md) of one discrepancy across an intermediate time by integrating a Bernoulli covariance identity. [Compare all its moments](sharp.md) to its first absolute centered moment using reflection of its linear coefficients.
2. [Differentiate a simultaneous density and input tilt twice](influence.md). This detects a nonzero curvature of order $n$. [Relate both types of response to the discrepancy](spread.md). The moment comparison confines the response to a scale controlled by the variance. The curvature forces that variance to be at least of order $n^{2/3}$.
3. [Transfer the lower bound](height.md) using fourth moments and the entropy estimate below.
4. For a first upper bound, [bound the exponential moments](moment.md) on high-probability events, then [derive the upper bounds](upper.md) by entropy and boundary comparison.
5. [Condition the comparison on successive intervals](boundary.md) around the characteristic time. Combining this localization with steps 1–3 removes the logarithm in the one-point upper bound and gives bounds on all fixed moments.

## Stationary input

Use occupations $\eta_i=(1+\sigma_i)/2$. Run the original exchanges on a finite interval, with extra independent plus and minus Poisson inputs from the left of rates

$$
\alpha_a=s e^a,\qquad \beta_a=s e^{-a}.
$$

An arrival walks through like spins, changing the first opposite spin to its own sign. If no such spin exists, the arrival passes through as a mark of the same sign at the right boundary. An unmatched bulk exchange flips the ringing spin and sends its old sign through the right boundary. Record all marks, including passes that leave the state unchanged. Throughout we use independent clocks for both signs at each site, ignoring rings with a nonmatching sign. This common-clock coupling preserves order. For two active plus rings the first minus of the lower configuration lies no farther away than the first minus of the higher configuration. If only the higher ring is active, it drops its spin to the lower spin and can only increase a spin farther on. Minus rings are symmetric. Extra plus arrivals increase the configuration and removing minus arrivals has the same effect. Write $J_x(u)$ for the signed sum of marks through cut $x$ up to time $u$.

At parameter $a$ the stationary spins are independent with plus probability $p_a=pe^a/(1-p+pe^a)$. Under time reversal the model is the same after spatial reflection, with outputs reversed in time serving as inputs of the same signs. To see this, reverse each transition with the ratio of its old to new product weight. An internal exchange in reverse starts at the other end with the same sign and rate. A plus emission becomes a plus arrival at rate $\lambda p_a/(1-p_a)=\alpha_a$ and a minus emission a minus arrival at rate $(1-p_a)/p_a=\beta_a$. The converse rates and passes agree as well. Total marked rates out of each state agree before and after reflection, since only the counts of each sign and the two input rates matter. This verifies stationarity and path reversal, including the marks. By autonomy of prefixes, the output at each cut is a pair of independent Poisson streams, independent of the initial spins and future clocks strictly to its right. This is the Burke property used in [#6896](https://github.com/OpenRSI-Foundation/physics-commons/issues/6896).

Use sites $-2n+1,\ldots,3n$, time $t=n/v$, and $a=0$. Call this law $P$. Set $H_0(0)=0$, use spatial increments $\eta_i$, and set $H_x(u)=H_x(0)-J_x(u)$. These heights are consistent by conservation. In particular

$$
 Z_n=H_n(t)-pn=\sum_{i=1}^n(\eta_i(0)-p)-J_n(t)
     =\sum_{i=1}^n(\eta_i(t)-p)-J_0(t).
$$

Thus $E_P Z_n=0$, $E_P Z_n^2=O(n)$ and $E_P Z_n^4=O(n^2)$, using just the separate binomial and Poisson moments.

For real $\theta$ put

$$
 F(\theta)=\log(1-p+pe^\theta),\qquad G(\theta)=2s(\cosh\theta-1).
$$

The following estimates are used for the upper bounds only.

Let $R=\lceil C_\lambda\log n\rceil$. Use $\mathcal G_+$ for the event that there is no block of $R$ consecutive sites with plus density greater than $1-\delta$ anywhere in the interval throughout $[0,t]$, where $\delta=\min(p,1-p)/8$, and $\mathcal G_-$ for the analogous minus event. We have
$$
 P(\mathcal G_+^c\cup\mathcal G_-^c)\le n^{-20}.                         \tag{2}
$$
In the stationary model any such block at a fixed time costs at most $C n e^{-cR}$ by Hoeffding and a union bound. Visiting the bad set costs at most $1+C n^2$ times this probability by counting entrances, whose mean equals the mean number of exits, and using total rate $O(n)$. The exponent 20 can be replaced by any prescribed fixed power by increasing the constant in $R$.

The [exponential estimate](moment.md) proves for $0\le q\le c_\lambda n^{-1/4}$ that

$$
 E_P[e^{-q Z_n}\mathbf1_{\mathcal G_+}]
 +E_P[e^{q Z_n}\mathbf1_{\mathcal G_-}]\le C_\lambda e^{C_\lambda n^{3/4} q^2}. \tag{4}
$$
The indicators exclude long runs of the sign that contributes in the adverse direction. For the upper tail bound one can also use the intersection of the two good events.

## Transfer to the anchored chain

The path comparison in [#6925, equation (2)](https://github.com/JD-AI-Research-Labs/physics-commons-pc90753/blob/0f7a24c9f95a4c180d60d6c171b9157630d3244e/proof.md) gives, by data processing for the input at $N$ and the trajectory of the next $n$ spins, the following bound on the anchored increment law $A$ relative to the stationary input increment law $S$,

$$
 D(A\Vert S)\le C_\lambda (t+n)/\sqrt N.
$$

Indeed $Z_{N,n}$ equals the terminal centered count in that block minus the signed input through cut $N$. The product model at cut zero supplies exactly the reference law used there.
