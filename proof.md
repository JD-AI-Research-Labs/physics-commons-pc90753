# Pointwise spread of the anchored Toom interface

Fix $0<\lambda\le1$. Use exactly the chain of [PC-90753](https://github.com/OpenRSI-Foundation/physics-commons/issues/5787). Each site with spin $+1$ rings at rate $\lambda$ and each with spin $-1$ at rate one. Exchange with the first opposite spin to the right, or flip the ringing site alone if there is none. Write $M_n$ for the sum in the stationary law $\nu_n$ on the first $n$ sites. The finite laws are consistent because prefix dynamics are autonomous. Put $s=\sqrt\lambda$, $p=1/(1+s)$ and $\mu=2p-1$.

**Theorem.** There exist $c_\lambda,C_\lambda>0$ such that at **every** $n\ge1$,

$$
 \operatorname{Var}_{\nu_n}(M_n)\ge c_\lambda\sqrt n,\qquad
 \max_m \nu_n(M_n=m)\le C_\lambda n^{-1/4}. \tag{1}
$$

There is a quantitative local limit on growing spatial and temporal windows, described below. The result at $\lambda=1$ concerns the symmetric extension. For $0<\lambda<1$ we do not reach the predicted variance exponent $2/3$ or identify a limiting one-point distribution.

## Proof of (1)

At cut $j$ record the signs and times of the transfers across it. Each plus mark decreases $M_j$ by two and each minus mark increases it by two. With $Q$ the reference pair of independent Poisson streams, each of rate $s$, write $h_j$ for the relative entropy rate in time of this record with respect to $Q$.

The following is a dependency guide to the proofs. In particular (1) does not assume the concentration estimate of the other submission on this problem.

1. [Current, Sections 1–3](current.md) proves by passing the input through a single spin that $h_j$ decreases with $j$, meaning nonincreasing. The stationary mass function $\rho_j$ of $(j+M_j)/2$ satisfies
   $s\sum_k(\sqrt{\rho_j(k+1)}-\sqrt{\rho_j(k)})^2\le h_j$.
   This follows by testing the entire marked path against the positive-function martingale for a simple random walk. The same file gives a reverse-intensity formula.
2. [Confinement](tube.md) compares the anchored chain to the product chain with its boundary walk restricted to a strip. It gives simultaneous balance on all intervals of length $A_\lambda n^{1/3}$ and an averaged third moment bound for block densities.
3. [Gaps, Sections 1–3](gaps.md) controls the square lengths of long constant runs using all directed exchanges. It applies to arbitrary laws given a balance event. [Directed comparison](transport.md) at (T5) explains how to transport a single conditional spin to any of the next $b$ sites without losing a factor for the possible positions of the last opposite spin. Its two cases for the reverse likelihood at (T7) will be used with a conditional law.
4. [Entropy iteration](iteration.md) observes the right segment backwards, conditioning at each time on **future input to that segment**. Relative entropy of the complete record bounds the averaged internal exchange cost in the conditional laws by the input entropy rate. This is the step that enables repeated improvement. The resulting recurrence for large $n$ is
   $h_n\le \frac14 h_{\lfloor n/2\rfloor}+C_\lambda/\sqrt n$,
   yielding (I1). The global estimate (T2) alone gives a weaker power.

By (C3) the largest atom is at most $\sqrt{h_n/s}$. Hence an interval of radius $\delta n^{1/4}$ about any point has mass at most $C_\lambda(\delta+n^{-1/4})$, taking the spacing two into account. Choose $\delta$ sufficiently small and center at the mean. This gives the variance bound for sufficiently large $n$. Decrease the constant for the remaining sizes, using irreducibility. The same reasoning gives lower bounds of order $n^{r/4}$ on the $r$-th absolute moment about any center, for each fixed $r>0$.

## Local consequences

**Height shifts.** By (C3) and telescoping, the total variation distance from the law of $M_n$ to its translate by $2k$ is at most $C_\lambda |k| n^{-1/4}$. It follows that $(n+M_n)/2$ modulo any integer $m=o(n^{1/4})$ is asymptotically uniform in total variation. Indeed average the translates through $m-1$ and then project to residues.

**Output windows.** For any time $T>0$, the total variation distance between the mark record on $[0,T]$ and $Q_T$ is at most $C_\lambda\sqrt{T/\sqrt n}$ by the entropy bound $b_n(T)\le T h_n$ and Pinsker's inequality. In particular if $T_n\to\infty$ and $T_n=o(\sqrt n)$, the process

$$
 \frac{M_n(tT_n)-M_n(0)}{\sqrt{8sT_n}},\qquad 0\le t\le1,
$$

converges to standard Brownian motion in the usual Skorokhod topology. This is the elementary functional central limit theorem for the difference of two independent rate-$s$ Poisson processes, transferred by total variation. For instance apply the random-walk invariance principle at integer times. The maximum number of marks in any one intervening unit interval divided by $\sqrt{T_n}$ tends to zero by the Poisson tail and a union bound. The time scale here is shorter than the conjectured Airy scale.

**Growing blocks.** Observe sites $n+1,\ldots,n+k$ over $[0,T]$, where $k\ge1$ and $T\ge0$. Compare the anchored stationary process with the stationary one driven at cut $n$ by independent rate-$s$ inputs of each sign and initialized in the product law $\pi_k$. In both cases retain the local spin trajectory, and optionally the input during $[0,T]$. The relative entropy of the first observation law $P$ with respect to the second $Q$ satisfies

$$
 D_{\rm KL}(P\Vert Q)\le \left(T+\frac{k}{1+\lambda}\right)h_n
 \le C_\lambda\frac{T+k}{\sqrt n}. \tag{2}
$$

To see this, use stationary histories extending to negative times. Scan the local clocks backwards from time zero. Find the last clock of either type at site $n+k$, then the last at $n+k-1$ before it, and continue down to site $n+1$. The time back to this last selected point is $\tau$, a sum of $k$ independent rate-$(1+\lambda)$ exponential times. Use both active and inactive rings. In forward order the selected rings couple the spins permanently from left to right whenever the two evolutions have the same input and clocks. Each ring sets its own spin to a prescribed sign, and an already coupled prefix evolves autonomously. Hence the trajectory on $[0,T]$ is a function of the local clocks and the input on $[-\tau,T]$, irrespective of the state just before $-\tau$. This construction gives the claimed stationary reference law by starting in product equilibrium at a deterministic time $-L$ and letting $L\to\infty$.

The local clocks have the same law in both models and are independent of their respective input processes. Conditional on the clocks, the input relative entropy on this random interval is $b_n(T+\tau)\le (T+\tau)h_n$. Averaging and applying data processing proves (2). In particular $D_{\rm KL}(\nu_{(n,n+k]}\Vert\pi_k)\le k h_n/(1+\lambda)$. By Pinsker's inequality the path laws converge in total variation whenever $k+T=o(\sqrt n)$. The estimate concerns unconditioned observations in stationarity.

**Spatial increments.** In particular,

$$
 \operatorname{Var}(M_{n+k}-M_n)
 = 4p(1-p) k + O_\lambda\big(k\sqrt{k/\sqrt n}\big),
 \qquad 1\le k\le\sqrt n . \tag{3}
$$

Indeed let $V=(M_{n+k}-M_n-\mu k)/\sqrt k$. Under $\pi_k$ it is uniformly sub-Gaussian by Hoeffding, so both $U=V$ and $U=V^2$ satisfy $\log\pi_k(\exp(t(U-\pi_k U)))\le C t^2$ for $|t|\le t_0$ with uniform positive constants. This follows by Taylor expansion with remainder bounded by a constant times $t^2(1+V^4)e^{2t_0(1+V^2)}$ for sufficiently small $t_0$. Apply the entropy inequality with both signs of $t=t_0\sqrt{k/\sqrt n}$ and use (2) with $T=0$. Each expectation differs from the product value by $O_\lambda(\sqrt{k/\sqrt n})$, proving (3). For $k\to\infty$ with $k=o(\sqrt n)$ the centered spatial partial sums on the block divided by $\sqrt{4p(1-p)k}$ converge to Brownian motion by the product invariance principle and total variation. Centering here means subtracting the product mean at every step.

## Scope and dependencies

The Burke property, height comparison, concentration exponents and the global entropy test originate in [Xinyi Bai, #6896](https://github.com/OpenRSI-Foundation/physics-commons/issues/6896). The [fixed version](https://github.com/wwwbxy123/physics-commons-solutions/blob/8f3ac30ec2d5ebd425948f7398e489e5db48d115/pc-90753/PROOF.md) is used for comparison and for stated sharper logarithms in auxiliary discussions. The required Burke and comparison facts are proved here. The arguments in [the alternative marked-site proof](marks.md) and [the verification of the concentration powers](window.md) are supplementary. Neither is required to assume a power-law lower bound. Combining (1) with the latter window argument gives variance exponent $1/2$ at $\lambda=1$, in the sense $\lim\log\operatorname{Var}(M_n)/\log n=1/2$. This equality is outside the open interval in the task.
