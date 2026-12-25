# Upper bound in anchored windows

For comparison with the [main lower bound](proof.md), for $2\le n\le\sqrt N$ we have

$$
 E[Z_{N,n}^2]\ \le\ C_\lambda
 \left(n^{3/4} + \frac{n^2}{\sqrt N}\right).
$$

In particular the $3/4$ power upper bound holds for $n\le N^{2/5}$. The square is taken around the product slope. Both bounds concern the anchored chain in its stationary law.

Write $S$ for the stationary input law of $Z_n$ and $A$ for the anchored law of $Z_{N,n}$. First

$$
 E_S Z_n^4\le C n^{3/2}.
$$

On the intersection of the two good events use (4) at $q=n^{-3/8}$ and $x^4\le C(e^x+e^{-x})$. On the complement use (2), Cauchy–Schwarz and $E_S Z_n^8=O(n^4)$ from the centered binomial and Poisson moments. Adjust constants at small $n$.

By [#6925, window estimate (W1)](https://github.com/JD-AI-Research-Labs/physics-commons-pc90753/blob/0f7a24c9f95a4c180d60d6c171b9157630d3244e/window.md) applied to $M_N(0)$ and $M_{N+n}(t)$, we may take

$$
 L=C_\lambda N^{3/8}(\log N)^{10}
$$

so that $A(|z|>L)\le C N^{-10}$. Since the anchored increment is deterministically $O(N)$ its second moment on this tail is $O(N^{-8})$.

Put $B=n+L$ and $f(z)=z^2\mathbf1_{\{|z|\le L\}}/B$. The elementary centered binomial and Poisson estimates give

$$
 S(|z|>x)\le C\exp(-c\min(x^2/n,x)).
$$

Here it suffices to use the sum representation for $Z_n$ and a union bound, applying the log moment bound $C n r^2$ for $|r|\le1$ separately to each component. For $0\le x\le L$ the minimum in the exponent is at least $x^2/B$. Thus $E_S\exp(2c' f)\le C$ for a sufficiently small fixed $c'>0$ by integrating the tail. Using $e^x-1\le xe^x$ for $x\ge0$ and Cauchy–Schwarz,

$$
 \log E_S e^{c' f}\le C(E_S Z_n^4)^{1/2}/B.
$$

The entropy inequality and $D(A\Vert S)\le C n/\sqrt N$ from the main argument now give

$$
 E_A z^2\le C\left(N^{-8}+n^{3/4}+B n/\sqrt N\right).
$$

Finally $Ln/\sqrt N\le C n^{3/4}$ for $n\le N^{2/5}$, since $n^{1/4}\le N^{1/10}$ and $N^{-1/40}(\log N)^{10}$ is bounded. For larger $n$ use $L\le C N^{2/5}\le C n$. This gives the claim, enlarging the constant over the finite initial range.

## Preliminary one-point consequence at the anchor

This argument gives a high-probability estimate. The [localized comparison](boundary.md) removes the logarithmic factor in the moment bound.

For every fixed $0<\lambda<1$ and $K>0$ the stationary anchored chain satisfies
$$
 \nu_n\left( |M_n-\mu n|>C_{\lambda,K} n^{3/8}\sqrt{\log n}\right)
                 \le n^{-K}\qquad(n\ge2).                         \tag{12}
$$
In particular $E_{\nu_n}(M_n-\mu n)^2\le C_\lambda n^{3/4}\log n$, using $K=3$ and the deterministic bound $2n$. This reduces the logarithmic factor in the variance upper estimate of [#6896, Theorem 2](https://github.com/wwwbxy123/physics-commons-solutions/blob/8f3ac30ec2d5ebd425948f7398e489e5db48d115/pc-90753/PROOF.md). The power is unchanged.

Indeed (2) with failure power $K+4$ and (4) at $q=n^{-3/8}\sqrt{\log n}$ give this tail estimate for $2Z_n$ with power $K+3$ and a sufficiently large constant. Apply the boundary comparison in [the earlier proof, window appendix](https://github.com/JD-AI-Research-Labs/physics-commons-pc90753/blob/0f7a24c9f95a4c180d60d6c171b9157630d3244e/window.md). Here are details of the transfer.

Use the stationary input model on $1,\ldots,n$ over $[-4n,0]$, with boundary height zero at time $-n/v$, increments equal to spins, and boundary jumps minus twice the input sign. The centered terminal height has the law of $2Z_n$. The boundary stays nonnegative during the entire period with probability at least $c_\lambda/n$. On either side of the normalization time the path read outward is a symmetric Poissonized walk, the two sides being independent. With $k$ jumps the nonnegative survival probability is $2^{-k}\binom{k}{\lfloor k/2\rfloor}$ by reflection. Its lower bound $c/\sqrt{k+1}$ and Jensen give the assertion. The same holds for nonpositive survival.

Start an anchored chain with the same initial slopes at time $-4n$ and use the same local clocks. On nonnegative survival the comparison height stays above the anchored height. In fact a plus ring at site $i$ takes the minimum of each height at $x\ge i$ with $h(i-1)+x-i-1$, by the unit slope restriction. A minus ring is the sign reversal. At an unmatched input use the new boundary height plus or minus the distance from the boundary and the unit slope restriction in the anchored profile. The inequalities reverse on nonpositive survival. The anchored chain is independent of the boundary event. It couples by time zero to a stationary anchored copy except with probability $e^{-cn}$, since one clock of either sign at each site in order from left to right suffices and the needed time is a sum of $n$ independent exponentials of rate $1+\lambda$. Each such clock forces its own spin and a coupled prefix remains coupled. Thus each one-sided anchored probability is bounded by $C_\lambda n$ times the corresponding comparison tail plus $e^{-cn}$. This proves (12).
