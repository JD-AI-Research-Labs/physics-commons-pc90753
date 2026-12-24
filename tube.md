# Confining the input current

Consider the [anchored Toom chain](https://github.com/OpenRSI-Foundation/physics-commons/issues/5787) with $0<\lambda\le1$ fixed. Write $s=\sqrt\lambda$, $p=1/(1+s)$, $\mu_0=2p-1$, and $\pi$ for the Bernoulli product law of plus density $p$. For an interval $I$ let $K_I$ be its plus count, $q_I=K_I/|I|$ and $Z_I=|q_I-p|$. All constants below may depend on $\lambda$. Consistency allows use of $\nu_N$ on every prefix of length $N$.

**Estimates for windows.** For $I\subset[1,N]$, $b=|I|$ and $0<\delta\le1$,

$$
 \nu_N(Z_I\ge\delta)
 \le 2\exp\left(\frac{C N}{\delta^2 b^2}-c\delta^2 b\right)+e^{-N}.
 \tag{Tu1}
$$

In particular for any fixed $\delta>0$ and $R=\lceil A_{\lambda,\delta} N^{1/3}\rceil$, $A_{\lambda,\delta}$ sufficiently large, there is an event of probability at least $1-C e^{-c_{\lambda,\delta}R}$ on which **every** interval of length at least $R$ satisfies $|q_I-p|<\delta$. Indeed absorb the positive exponent in (Tu1) and sum over at most $N^2$ intervals. Taking $\delta=\min(p,1-p)/2$ gives a fraction at least $\min(p,1-p)/2$ of each sign.

The averaged bound is stronger for shorter intervals. For $1\le b\le n$ let $I_j=(j,j+b]\cap\mathbb Z$. Then

$$
 \frac1n\sum_{j=0}^n \nu_{2n}(Z_{I_j}\ge\delta)
 \le C\left(e^{-c\delta^2 b}+\frac1{\delta^4 b^2}\right).
 \tag{Tu2}
$$

In particular, writing $M_j=\sum_{i=1}^j \sigma_i$ with $M_0=0$,

$$
 \begin{aligned}
 \sum_{j=0}^n\mathbb E_{\nu_{2n}} Z_{I_j}^3&\le C n b^{-3/2},\\
 \sum_{j=0}^n\mathbb E_{\nu_{2n}}
     \big(M_{j+b}-M_j-\mu_0 b\big)^2&\le C n b .
 \end{aligned} \tag{Tu3}
$$

The individual estimate (Tu1) is useful only when the negative exponent dominates. The averaged moment statements do not imply the corresponding pointwise bounds.

## 1. Coupled heights

We use the stationary product chain and height comparison from Xinyi Bai, [submission #6896](https://github.com/OpenRSI-Foundation/physics-commons/issues/6896), [Theorem 1 and Lemmas 3.1–3.2](https://github.com/wwwbxy123/physics-commons-solutions/blob/8f3ac30ec2d5ebd425948f7398e489e5db48d115/pc-90753/PROOF.md). We give the relevant arguments to specify the conditioning.

Run two chains on $[1,N]$ until time $T=4N/(1+\lambda)$. They start from the **same** sample of $\pi$. At each site both chains use the same two independent Poisson clocks of rates $\lambda,1$, whose rings act only when the spin is respectively plus, minus. The first chain is anchored. The second also receives independent plus and minus Poisson inputs $J^+,J^-$, each of rate $s$. An input sets the leftmost opposite spin to its own sign, doing nothing if there is none. The common initial sample and all individual bulk and boundary clocks are mutually independent before conditioning.

Without conditioning the second chain has law $\pi$ at every time. To check balance in a given state, incoming bulk exchanges account, after division by the product weight, for the clock rates of sites admitting an opposite spin on their left. Each such right endpoint has just one predecessor, obtained by swapping with the rightmost opposite spin on its left. The missing sites form the leading run. The boundary inputs create one predecessor for each site of this run, with weighted incoming rate $s(1-p)/p=\lambda$ at plus sites and $sp/(1-p)=1$ at minus sites. The remaining incoming bulk single flips correspond to a flip at the last site and, if present, one immediately before the terminal run. Each contributes $s$. Their number is the number of signs present, precisely the number of effective input types for the outgoing rate.

Also run a stationary anchored copy from an independent $\nu_N$ sample with the same bulk clocks. The two anchored chains agree at time $T$ except on an event of probability at most $e^{-N}$. Indeed wait for a ring of either type at site one, then one at site two, and so on. The visited prefix agrees ever after, since a ring sets its own spin to a prescribed sign and the prefix evolves autonomously. The waiting times scaled by $1+\lambda$ are independent rate-one exponentials. The exponential Markov bound at parameter $1/2$ gives $2^N e^{-2N}\le e^{-N}$. This agreement event can be chosen to depend only on bulk clocks.

Let $F_i$ be the anchored prefix height of the first chain and $G_i$ the second chain's prefix height plus $B=-2(J^+-J^-)$, including $F_0=0$, $G_0=B$. A plus clock at $k$ changes either height vector $H$ only at $i\ge k$, there replacing $H_i$ by $\min(H_i,H_{k-1}+i-k-1)$. Indeed the change is $-2$ exactly for a constant plus segment from $k$ to $i$. The minus clock uses the sign-reversed maximum. These maps are $1$-Lipschitz in the maximum norm. At a plus input, $G_i$ becomes $\min(G_i,B_{\rm new}+i)$, and at a minus input it becomes $\max(G_i,B_{\rm new}-i)$. Since $-i\le F_i\le i$, each input can increase the maximum discrepancy only up to the new absolute boundary value. Induction from equal initial states gives

$$
 \max_{0\le i\le N}|F_i(T)-G_i(T)|
 \le 2\sup_{0\le t\le T}|J^+(t)-J^-(t)|.
$$

Consequently on the event $\mathcal A_w=\{\sup_{t\le T}|J^+(t)-J^-(t)|\le w\}$, for integer $w\ge0$, all interval plus counts in the first two chains differ by at most $2w$. Indeed subtract the heights at the two endpoints and divide by two. The boundary offset cancels.

## 2. Cost of confinement and the window estimates

The symmetric walk $J^+-J^-$ killed on leaving $[-w,w]$ has eigenfunction $\cos(\pi x/(2w+2))$, where $\pi$ in this cosine denotes the circle constant. Its generator eigenvalue is $-2s(1-\cos(\pi/(2w+2)))$. This follows by adding the two shifted values, with zero at the two outside neighbors. The function equals one at the origin and lies in $[0,1]$ in the interval. Its killed expectation gives

$$
 \mathbb P(\mathcal A_w)\ge
 \exp\big(-2sT(1-\cos(\pi/(2w+2)))\big)
 \ge \exp\big(-C N/(w+1)^2\big).
$$

Conditioning on $\mathcal A_w$ leaves the stationary anchored copy and the agreement estimate unchanged. The law $\gamma$ of the second chain at time $T$ under this conditioning satisfies, by data processing from the full experiment,

$$
 D_{\rm KL}(\gamma\Vert\pi)\le -\log\mathbb P(\mathcal A_w)
                         \le C N/(w+1)^2. \tag{Tu4}
$$

For $w=\lfloor\delta b/4\rfloor$ and intervals of length at least $b$, a deviation $\ge\delta$ in the anchored copy implies one $\ge\delta/2$ in the second chain except on the agreement failure. Under $\pi$ each latter probability is at most $2e^{-\delta^2 b/2}$ by the bounded Bernoulli exponential moment. Indeed the centered single-site log moment generating function has second derivative at most $1/4$ under every tilt. Dividing this probability by $\mathbb P(\mathcal A_w)$ proves (Tu1).

For a disjoint family $\mathcal I$ of intervals in $[1,N]$ of lengths at least $b$, count the number $Y$ for which $Z_I\ge\delta/2$. These indicators are independent under $\pi$. With $t=\delta^2 b/4$, we have $\log\pi(e^{tY})\le2|\mathcal I|e^{-t}$. The entropy inequality $t\gamma(Y)\le D_{\rm KL}(\gamma\Vert\pi)+\log\pi(e^{tY})$ and the comparison give, for $t\ge1$,

$$
 \sum_{I\in\mathcal I}\nu_N(Z_I\ge\delta)
 \le C|\mathcal I| e^{-c\delta^2 b}
       +\frac{C N}{\delta^4 b^3}. \tag{Tu5}
$$

Here $|\mathcal I|e^{-N}$ was absorbed into the first term. Enlarging the constant makes the bound true also for $t<1$. For $N=2n$, group the $I_j$ by $j$ modulo $b$, producing $b$ families each consisting of disjoint intervals. This proves (Tu2).

More generally for $0<r<4$, integrate (Tu5) against $r\delta^{r-1}d\delta$ on $[b^{-1/2},1]$ and use the trivial bound below $b^{-1/2}$. Since $|\mathcal I|\le N/b$, this gives

$$
 \sum_{I\in\mathcal I}\mathbb E_{\nu_N} Z_I^r
 \le C_r \frac{N}{b^{1+r/2}}. \tag{Tu6}
$$

Summing over the same residue classes at $r=3$ and $2$ gives (Tu3) because the centered height increment is $2b(q_{I_j}-p)$.

## 3. Entropy from the averaged estimate

Let $J$ be a nonempty interval in $[1,N]$. Allow a random probability law $\eta_\omega$ on $J$ whose mean equals the marginal of $\nu_N$ on $J$. Write $\pi_J$ for the product marginal, $g_\omega=\sqrt{d\eta_\omega/d\pi_J}$, and

$$
 \mathcal D_J(\eta_\omega)=
 \sum_{i,i+1\in J}\pi_J\big[(g_\omega(x^{i,i+1})-g_\omega(x))^2\big],
$$

where $x^{ik}$ denotes transposition. For every integer $1\le b\le |J|$,

$$
 \mathbb E_\omega D_{\rm KL}(\eta_\omega\Vert\pi_J)
 \le C\left(\frac N b+b^2\mathbb E_\omega\mathcal D_J(\eta_\omega)
                        +\log(2b)\right). \tag{Tu7}
$$

In particular $D_{\rm KL}(\nu_N\Vert\pi)\le C N^{2/3}$ by taking $J=[1,N]$, $\eta_\omega=\nu_N$, $b=\lfloor N^{1/3}\rfloor$, and using the adjacent cost bound in [the marked-site proof, (M2)](marks.md). The logarithm in (Tu7) is charged only once for the last block.

Partition $J$ into successive blocks $I_1,\ldots,I_l$ of sizes $b_j\in[b,2b)$, merging the last remainder with the preceding block. Put $K_j=K_{I_j}$, $q_j=q_{I_j}$ and $K=(K_1,\ldots,K_l)$. Write $\mathbb E$ for expectation first over $\omega$ and then over $\eta_\omega$. By (Tu6),

$$
 \sum_j b\,\mathbb E(q_j-p)^2\le C N/b. \tag{Tu8}
$$

Split the relative entropy into that of $K$ relative to independent binomials and the conditional relative entropy at fixed counts. Given the counts, the reference is a product of uniform laws on each block. By the chain rule, the conditional relative entropy is at most the sum of the block entropies conditioned on all other blocks and the counts. Indeed conditioning additionally on later blocks can only increase expected relative entropy against the same fixed-count reference, by convexity.

For each balanced count, $\min(q_j,1-q_j)\ge\min(p,1-p)/2$, apply [the fixed-count inequality (M3)](marks.md) to $g_\omega$ with exterior spins fixed. The conditional density is its square divided by the conditional mean of its square under the product reference. This denominator cancels against the weight of the conditioning variables, with zero weights omitted. Thus these terms after averaging cost at most $Cb^2\mathbb E_\omega\mathcal D_J(\eta_\omega)$ by disjointness of the internal bonds. For a count outside this range use the trivial conditional entropy bound $b_j\log 2\le C b(q_j-p)^2$. By (Tu8) this costs $O(N/b)$.

It remains to control the entropy of $K$. For integers $0\le k\le a$ with $a\ge1$,

$$
 -\log\mathbb P(\operatorname{Bin}(a,p)=k)
 \le \tfrac12\log a+C+C a(k/a-p)^2 .
$$

Indeed $k$ is a mode for the binomial with parameter $k/a$, so its probability there is at least $c/\sqrt a$ by Chebyshev's inequality on an interval of radius $\sqrt a$. The log probability ratio is $a$ times the Bernoulli relative entropy, bounded by $a(k/a-p)^2/(p(1-p))$ via $\log x\le x-1$, including the two endpoints by continuity. Thus the expected negative log reference mass of $K$ is at most $\tfrac l2\log b+C N/b$ by (Tu8).

We now bound the Shannon entropy of $K$ from below to cancel this logarithm. Fix $\omega$, abbreviate $\eta=\eta_\omega$, and for each $j<l$ let $V=(K_1,\dots,K_{j-1})$. Set

$$
 P(v,k)=\eta(V=v,K_j=k),\qquad S_j=\sum_v\max_k P(v,k).
$$

Write $D_j$ for the part of $\mathcal D_J(\eta)$ using the bonds in $I_j\cup I_{j+1}$, including the joining bond. We claim

$$
 S_j\le C\left(\sqrt{bD_j}
          +\eta\big(|q_j-p|+|q_{j+1}-p|\big)\right). \tag{Tu9}
$$

To see this, average over the choice of one site in each of these blocks independently and uniformly. Each such transposition changes $\eta$ in sum of absolute masses by at most $C\sqrt{b D_j}$. Indeed factor the difference of the two squared densities, apply Cauchy–Schwarz, and bound the square-root cost by the adjacent path of length at most $8b$, using invariance of $\pi_J$ under every intermediate permutation. On the event that the first chosen site is minus and the next plus, the swap increases $K_j$ by one with $V$ unchanged. Thus the sum over $v,k$ of the absolute differences between

$$
 \eta\!\left[\mathbf1_{\{V=v,K_j=k\}}(1-q_j)q_{j+1}\right]
 \quad\text{and}\quad
 \eta\!\left[\mathbf1_{\{V=v,K_j=k+1\}}q_j(1-q_{j+1})\right]
$$

is at most $C\sqrt{b D_j}$, by change of variables under each swap and then averaging. Replacing both factors by $p(1-p)$ costs at most twice the mean absolute deviation sum in (Tu9). Summing over all integers $k$, including the two zero tails, bounds $2S_j$ by the sum of the absolute successive differences of $P(v,k)$, proving (Tu9).

The Shannon entropy of $K_j$ conditional on $V$ under $\eta$ is at least $-\log S_j$ by Jensen, since at each $v$ it is at least minus the logarithm of the largest conditional mass. Hence the deficit from $\tfrac12\log b$ is at most

$$
 \log(\sqrt b\,S_j)\le\sqrt b\,S_j
 \le C\left(1+b^2 D_j+
           b\,\eta\big[(q_j-p)^2+(q_{j+1}-p)^2\big]\right)
$$

by (Tu9) and the elementary quadratic bound. For the last block simply use nonnegative entropy. Sum the conditional entropies by the chain rule and average over $\omega$. Each bond occurs in at most two $D_j$, so (Tu8) gives the needed cancellation up to the terms in (Tu7). This proves (Tu7).
