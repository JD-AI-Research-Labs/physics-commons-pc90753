# Entropy of the output and spread of the height

Write $s=\sqrt\lambda$, $p=(1+s)^{-1}$ and $q=1-p$. In this note $0<\lambda\le1$ is fixed. Write $\pi_j$ for $j$ independent spins with plus probability $p$ and $\nu_j$ for the stationary anchored law, with $f_j=d\nu_j/d\pi_j$. The empty marginal has density one. Logs are natural. Constants can depend on $\lambda$.

## 1. A decreasing sequence in the spatial direction

Observe the anchored chain in stationarity. At cut $j$, record all jumps that send a plus or a minus across the cut, with times and signs. Equivalently, on the prefix of length $j$ these are the single-site flips, marked by the **old** sign. Let $P_{j,t}$ be this marked point process on $[0,t]$, and $Q_t$ two independent Poisson streams, each of rate $s$. Define

$$
 b_j(t)=D_{\rm KL}(P_{j,t}\Vert Q_t),\qquad h_j=\lim_{t\to\infty} b_j(t)/t .
$$

Disjoint successive windows have independent reference increments. The chain rule and stationarity give $b_j(t+u)\ge b_j(t)+b_j(u)$. These quantities are finite and bounded linearly in $t$ at fixed $j$, for example by the bounded adapted intensities at most $j$ for each sign. Hence the limit exists and equals $\sup_{t>0} b_j(t)/t$, by partition into intervals of any one length and a remainder. We justify the intensity bound on entropy below.

To pass from cut $j$ to $j+1$, use one spin and independent fresh clocks. An arriving mark of sign $a$ sets the spin to $a$ and passes through precisely when the old spin was $a$. A local ring at an active spin emits its old sign and flips the spin. The input is autonomous from the right, and the initial spin may be correlated with the input. Under the reference use an independent spin with law $\pi_1$. Its output law is exactly $Q_t$, by the Burke property in [Bai, Theorem 1](https://github.com/wwwbxy123/physics-commons-solutions/blob/8f3ac30ec2d5ebd425948f7398e489e5db48d115/pc-90753/PROOF.md). For completeness the two-state verification follows. In state plus the rate of switching to minus is $s+\lambda$, in state minus the reverse is $s+1$, so $\pi_1$ is invariant. Under stationary time reversal, in state plus the possible reversed emissions are a plus self-event at rate $s$ and a minus-to-plus flip read backwards at rate $q/p=s$ from the local minus clock. In state minus the reversed emissions are a minus self-event at rate $s$ and the other local flip at rate $p\lambda/q=s$. Other transitions are silent. Thus the reversed output has deterministic intensity $s$ for each sign even in the enlarged history including the spin, giving the stated Poisson law by the waiting time formula.

Adding the initial spin to the original input costs at most $\log(1/\min(p,q))$ in relative entropy regardless of their dependence. The future local clocks are independent of both. Data processing through this one-site construction proves

$$
 b_{j+1}(t)\le b_j(t)+\log(1/\min(p,q)),\qquad h_{j+1}\le h_j. \tag{C1}
$$

In particular $h_j\le2s$ by starting at the empty input. This step uses a rate in **time** to remove the unknown initial spin. A bound on one fixed observation window alone would pay for every downstream site.

## 2. A discrete Fisher estimate for every prefix

Let $X=(j+M_j)/2$ be the number of plus spins and $\rho_j$ its stationary probability mass function, extended by zero to $\mathbb Z$. The marked path together with $X(0)$ determines $X(t)$ by subtracting one for each plus and adding one for each minus. Under the reference start independently with law $\rho_j$. The reconstruction gives a continuous-time symmetric random walk on $\mathbb Z$ with rate $s$ in each direction and generator $L_0$. Under the anchored law, adding $X(0)$ to the path costs mutual information at most $\log(j+1)$.

For any strictly positive function $u$ equal to a positive constant off a finite set,

$$
 \frac{u(X(t))}{u(X(0))}
 \exp\left(-\int_0^t\frac{L_0u}{u}(X(v))\,dv\right)
$$

has reference mean one, by the jump generator formula (all factors are bounded at fixed $t$). Jensen's inequality for the log likelihood gives that the mean log of this test under the anchored law is at most the enlarged relative entropy. By stationarity the two endpoint terms cancel. Dividing by $t$ and sending $t$ to infinity gives $h_j\ge-\sum_k\rho_j(k)(L_0u/u)(k)$. Use $u=\sqrt{\rho_j}+\varepsilon$ and decrease $\varepsilon$ to zero. The sum is finite on the support, hence

$$
 s\sum_k(\sqrt{\rho_j(k+1)}-\sqrt{\rho_j(k)})^2\le h_j. \tag{C2}
$$

Cauchy–Schwarz applied to the difference of the squares now gives

$$
 \sup_k\rho_j(k)\le\tfrac12\sum_k|\rho_j(k+1)-\rho_j(k)|
 \le\sqrt{h_j/s}. \tag{C3}
$$

The first inequality uses the two zero tails. In particular for $h_j$ small the variance of $M_j$ is at least $c_\lambda/h_j$: an interval about its mean of radius $c\sqrt{s/h_j}$ contains fewer than half the mass for a sufficiently small fixed $c$.

## 3. Estimating the entropy from the reversed chain

For the forward clock at $i$ to emit plus across $j$, spins $i,\ldots,j$ must all be plus. In a post-jump state $\sigma$ the only possible $i$ for such a transition is the last minus. With $\sigma^i$ denoting a single flip, the reverse emission intensity is thus

$$
 a_+(\sigma)=s\, f_j(\sigma^i)/f_j(\sigma)
$$

if that last minus exists, and zero otherwise. The factor is $\lambda p/q=s$. Likewise $a_-$ uses the last plus with multiplier $q/p=s$. These formulas follow by reversing the stationary transition fluxes. The sum of the reverse rates is at most the total exit rate in the reversed chain, equal to the original exit rate at the state and at most $j$. Every $f_j$ is positive by irreducibility. The Poisson reference is invariant under reversal of the times, leaving labels as recorded.

For $\Psi(a)=a\log(a/s)-a+s$ with $\Psi(0)=s$, we have

$$
 h_j\le\mathbb E_{\nu_j}[\Psi(a_+)+\Psi(a_-)]. \tag{C4}
$$

Indeed the two intensities given only the past marks are the predictable conditional expectations of the enlarged intensities. This follows by conditioning the infinitesimal probabilities, with error $O_j(dt^2)$ for multiple jumps. Between successive marks, conditional survival up to time $v$ is obtained by exponentiating minus the integral of the sum of those conditional intensities along the no-mark history. Multiplying by the appropriate intensity at each mark yields the density relative to the reference, with log equal to the sum of log intensity ratios at the marks minus the integrated rate differences. Taking expectation replaces the sums by intensity integrals (truncate the logarithm at zero and use boundedness of $a|\log a|$ near zero). Conditional Jensen and stationarity give (C4). This reasoning applies also to the forward record and proves the finite linear bound of Section 1.

Write $L_j$ for the length of the constant run ending at $j$, and put

$$
 I_n=D_{\rm KL}(\nu_n\Vert\pi_n).
$$

For integers $1\le m\le n$ we claim

$$
 \sum_{j=1}^n h_j
 \le C_\lambda\left[m+\log(2n)
 \left(m^2 I_n+\sum_{j=1}^n\mathbb E_{\nu_n}[L_j\mathbf1_{\{L_j\ge m\}}]\right)\right]. \tag{C5}
$$

For $j<m$ use $h_j\le2s$. For $j\ge m$ separate each sign in (C4) according as its reverse flip index belongs to the last $m$ sites or not. If it does not, the state has a homogeneous suffix of length at least $m$. Use $\Psi(a)\le s+C_\lambda a\log(2n)$. The expected intensities restricted to these events equal forward fluxes from homogeneous runs of length at least $m+1$, with the case of absent reverse index having rate zero. Their sum is bounded by the tail expectation in (C5).

For an index in the last $m$ sites use $\Psi(a)\le C_\lambda\log(2n)(\sqrt a-\sqrt s)^2$ for $0\le a\le n$, by the bounded quotient at $a=s$ and logarithmic growth at infinity. Integrating gives at most a constant times $\log(2n)$ times

$$
 \sum_{i=j-m+1}^j\sum_\sigma\pi_j(\sigma)
             \big(\sqrt{f_j(\sigma^i)}-\sqrt{f_j(\sigma)}\big)^2.
$$

In each difference subtract the same $\sqrt{f_{j-m}}$ on the prefix. The product mass ratio for a single flip is bounded by a fixed constant. Each inner sum is therefore at most $C_\lambda (I_j-I_{j-m})$, since the squared Hellinger distance to $\nu_{j-m}\otimes\pi_m$ is bounded by relative entropy and the entropy chain rule gives the difference. Finally $\sum_{j=m}^n (I_j-I_{j-m})\le m I_n$. This proves (C5).
