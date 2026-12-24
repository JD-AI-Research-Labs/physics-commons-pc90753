# Long terminal runs by marking one site

We use the anchored Toom chain of [PC-90753](https://github.com/OpenRSI-Foundation/physics-commons/issues/5787), with fixed $0<\lambda<1$. Write $p=1/(1+\sqrt\lambda)$, $\mu_0=2p-1$ and $\pi$ for the Bernoulli product law of plus density $p$. Let $\ell_j$ be the length of the constant run ending at site $j$ in the prefix $[1,j]$.

**Estimate.** Take $R=\lceil A_\lambda n^{3/8}(\log n)^{7/8}\rceil$ with $A_\lambda$ sufficiently large. For all $n\ge2$ and $h\ge1$,

$$
 \sum_{j=1}^n\mathbb E_{\nu_n}\!\left[\ell_j\,\mathbf1_{\{\ell_j\ge h\}}\right]
 \ \le\ \mathbb E_{\nu_n}\sum_{\text{maximal runs of length }s\text{ in }[1,n]}
             s^2\mathbf1_{\{s\ge h\}}
 \ \le\ C_\lambda\big(R^2+n e^{-c_\lambda h}\big). \tag{M1}
$$

In particular $h\ge C_\lambda'\log n$ gives a bound of order $R^2$. The first inequality follows by summing $1,\dots,s$ in each run. The second uses a directed path of Toom exchanges. A single marked site in a long run becomes an isolated defect at the first exchange and remains identifiable during later exchanges. We bound the cost of the final configurations by entropy at fixed block counts. A proof of the required entropy inequality is included. We assume $n$ sufficiently large throughout, as bounded $n$ can be absorbed in the constants.

## 1. Inputs and normalization

Work under $\nu=\nu_{2n}$ and the corresponding $\pi$ on $[1,2n]$. Projection gives the desired law on $[1,n]$. Put $g=\sqrt{d\nu/d\pi}$. For a configuration $x$ and site $u$, let $T_u x$ exchange $u$ with the first opposite spin to its right if such a site exists. Denote the eligible sites by $I(x)$. We use the bound

$$
 \mathcal D=\sum_x\pi(x)\sum_{u\in I(x)}(g(T_u x)-g(x))^2
 \le 2/\sqrt\lambda. \tag{M2}
$$

This is the directed exchange part of the argument of Xinyi Bai, [submission #6896](https://github.com/OpenRSI-Foundation/physics-commons/issues/6896), [proof, Section 5, (5.1)–(5.2)](https://github.com/wwwbxy123/physics-commons-solutions/blob/8f3ac30ec2d5ebd425948f7398e489e5db48d115/pc-90753/PROOF.md). To check the normalization, let $Q$ be the full anchored generator, including terminal single flips. Test stationarity with $\log(g^2)$ and use $a\log(b/a)\le b-a-(\sqrt b-\sqrt a)^2$ for positive $a,b$. This bounds $\lambda\mathcal D$ by $\sum_y g(y)^2(\pi Q)(y)$. For a given output $y$, each possible right endpoint $v$ of an exchange has at most one predecessor, obtained by swapping $v$ with the rightmost opposite spin to its left. Its product weight is unchanged and its rate is the clock rate of $y_v$. Summing these terms costs at most the total outgoing rate times $\pi(y)$. The single-flip predecessors can only flip the last site or the site just before the terminal run. Each incoming rate times the weight ratio is $\sqrt\lambda$. This proves (M2). In particular the sum of all adjacent transposition costs is at most $\mathcal D$.

For some $\delta>0$ depending only on $\lambda$, let $\mathcal G$ be the event that **every** interval of length $R$ in $[1,2n]$ has at least $\delta R$ spins of each sign. We use $\nu(\mathcal G^c)=O(n^{-10})$. Indeed [Bai, Theorem 2(1), (1.6)](https://github.com/wwwbxy123/physics-commons-solutions/blob/8f3ac30ec2d5ebd425948f7398e489e5db48d115/pc-90753/PROOF.md) at power $48$, applied to prefixes of length $j\ge n^{1/4}$, bounds the maximum of $|M_j-\mu_0 j|$ by $C_\lambda n^{3/8}(\log n)^{7/8}$ except on a set of probability at most $2n^{-11}$. Shorter prefixes obey this deterministically for large $n$. Subtraction at the interval endpoints proves the claim upon choosing $A_\lambda$ large.

## 2. A fixed-count entropy inequality

Let $U$ be uniform on words of length $b\ge2$ with a prescribed count of each sign. Write $q_0$ for the fraction of plus signs and $x^{ij}$ for transposition. For $f\ge0$, let $\operatorname{Ent}_U(f^2)=U(f^2\log f^2)-U(f^2)\log U(f^2)$ with $0\log0=0$. If $\min(q_0,1-q_0)\ge\epsilon>0$, then

$$
 \operatorname{Ent}_U(f^2)
 \le C_\epsilon b^2
    \sum_{i=1}^{b-1} U\!\left[(f(x^{i,i+1})-f(x))^2\right].
 \tag{M3}
$$

For unrestricted counts $C_\epsilon$ may be replaced by $C\log(eb)$.

To prove this, reveal the sites in a fixed order. With $m$ sites left before revealing site $i$, denote the remaining plus fraction by $q$. Conditional on the revealed prefix, let $r_\pm$ be the conditional root mean square of $f$ given $x_i=\pm1$. The entropy chain rule, obtained by telescoping the expectations of $z\log z$ for successive conditional means $z$ of $f^2$, sums the expected two-point entropies of $r_\pm^2$. A deterministic next sign contributes zero. Otherwise the two-point entropy is bounded by

$$
 C\log\!\left(\frac e{\min(q,1-q)}\right) q(1-q)(r_+-r_-)^2.
$$

Indeed normalize the two-point mean of $r^2$ to one when it is positive. For $0\le r\le2$, $r^2\log r^2-r^2+1\le C(r-1)^2$ by continuity of the ratio. For $r>2$, use $r^2\le1/\min(q,1-q)$ and $r^2\le4(r-1)^2$. The mean of $(r-1)^2$ is at most twice the variance of $r$.

Couple the two conditional laws by starting with $x_i=+1$ and swapping it with a uniformly chosen remaining minus. The image is uniform with $x_i=-1$. The reverse triangle inequality for the two $L^2$ norms gives

$$
 q(1-q)(r_+-r_-)^2
 \le \frac1{2m}\sum_{\substack{j\ne i\\j\text{ still unrevealed}}}
 \mathbb E_U\!\left[(f(x^{ij})-f(x))^2\mid\text{revealed prefix}\right].
$$

Indeed both orientations contribute equally to the sum and the plus-first contribution is $q\,m(1-q)$ times the mean squared difference in the coupling.

Now average over the order, a uniform permutation independent of $x$. For each fixed $x$, ordered pair $i,j$ of opposite spins and step with $m\ge2$ sites left, the probability of revealing $i$ next with $j$ still unrevealed is $(m-1)/(b(b-1))$. Conditional on this event the other $m-2$ remaining sites form a uniform sample from the $b-2$ other positions. In a balanced sector the conditional expectation of $\log(e/\min(q,1-q))$ is bounded by $C_\epsilon$. In fact $|\mathbb E q-q_0|\le C/m$ and $\operatorname{Var}(q)\le C/m$ by sampling without replacement (the sampled indicators have nonpositive pairwise covariance). For sufficiently large $m$ the probability of leaving $[\epsilon/2,1-\epsilon/2]$ is therefore $O_\epsilon(1/m)$, while the logarithm is at most $\log(em)$ because the pair is opposite. Small $m$ are immediate. For general sectors one simply uses $\log(eb)$ throughout.

Summing the pair probabilities times $1/(2m)$ gives at most $1/(2b)$ per ordered pair. This bounds the entropy by $C_\epsilon/b$ times the sum over all transpositions of their mean squared differences. Each transposition uses a path of at most $2b$ adjacent transpositions going out and back, each bond at most twice. By Cauchy–Schwarz and invariance of $U$ under the intermediate permutations, each pair cost is at most $4b$ times the sum of all adjacent costs. Summing proves (M3), also in the stated unrestricted version.

## 3. The expected number of sites in long runs

Take any integer $16\le m\le R\le n$. Let $V$ count sites in $[1,2n]$ belonging to maximal runs of length at least $m$. We show

$$
 \mathbb E_\nu V\le C_\lambda(1+n e^{-c_\lambda m}+R^2\mathcal D). \tag{M4}
$$

Partition $[1,2n]$ into blocks $I$ of lengths in $[R,2R)$ by adding the last remainder to the preceding block. Set $d=\lfloor m/16\rfloor\ge1$. In each block use disjoint consecutive cells of length $d$, discarding its final remainder. Let $W_I$ be $d$ times the number of constant cells. A run of length $s\ge m$ meets at most $s/R+2$ blocks, losing at most $2d$ sites per block when restricted to complete cells. The total loss is below $s/2$, so $V\le 2\sum_I W_I$.

Call a block balanced if each sign has fraction at least $\delta/2$, which holds for all blocks on $\mathcal G$. Under the uniform law $U$ at any such counts,

$$
 \log U(e^{t W_I})\le C |I| e^{-c d}
$$

for some $t,c>0$ depending only on $\delta$. To see this, treat the all-plus and all-minus cells separately and use Cauchy–Schwarz at twice the exponent. The probability that $k$ specified cells are all plus is at most $(1-\delta/2)^{kd}$ by sampling without replacement. Expanding the product of factors $1+(e^{2td}-1)\mathbf1_{\{\text{cell all plus}\}}$ now gives the bound for $2t<-\log(1-\delta/2)$, and the minus case is identical.

Condition $\pi$ on the exterior of $I$ and its spin count, so its conditional law is $U$. On balanced sectors apply the entropy inequality

$$
 t U(g^2 W_I)\le \operatorname{Ent}_U(g^2)+U(g^2)\log U(e^{t W_I}),
$$

which follows by Jensen under the density $g^2/U(g^2)$. Integrate over the conditioning variables under $\pi$, use (M3), then sum over blocks. Their adjacent bonds are disjoint, and the integrated $U(g^2)$ for each block is one before restriction. Unbalanced blocks contribute at most $2n\,\nu(\mathcal G^c)$ in total. This proves (M4) since $d\ge m/32$.

## 4. A directed transposition path with an isolated defect

For $i\le n$, let $d_i(x)$ be the largest integer radius such that $[i-d_i,i+d_i]$ lies in $[1,n]$ and is constant in $x$. We will bound the expected value of

$$
 S(x)=\sum_{i\le n}d_i(x)\mathbf1_{\{d_i(x)\ge m\}}.
$$

On $\mathcal G$ every $d_i<R$. For each contributing $i$ there are at least $\delta R$ sites $k$ in $[i+1,i+R]\subset[1,2n]$ of opposite sign. List all sites of that sign between $i+1$ and the selected $k$ as $p_1<\cdots<p_a=k$, and put $p_0=i$. Make successive directed exchanges at $p_0,\dots,p_{a-1}$. Immediately before the move at $u=p_j$ the configuration is $z=x^{iu}$, interpreting $x^{ii}=x$. The site $u$ carries the original sign at $i$, and the first opposite site to its right is $p_{j+1}$. This proves the description by induction. The terminal state is $x^{ik}$.

For any configuration $z$ call $i$ a defect of radius $r$ if $[i-r,i+r]\subset[1,2n]$ and every site in the interval except $i$ has sign opposite to $z_i$. Write $r_i(z)$ for the largest such radius capped at $R$, allowing zero. After the first move and through the terminal state, $r_i(z)\ge d_i(x)$ because every $p_j$ for $j\ge1$ is outside the original constant interval.

For any two distinct sites with $r_i,r_{i'}\ge m\ge2$ the distance between them exceeds both radii. Otherwise one defect lies inside the opposite-sign region of the other, with a neighbor there of its own sign. Consequently the intervals $[i+1,i+r_i]$ of these defects are disjoint and lie in runs of length at least $m$. We have the two deterministic bounds

$$
 \sum_{i:r_i(z)\ge m}r_i(z)\le V(z),\qquad
 \sum_{\substack{u-R\le i<u\\ r_i(z)\ge m}}r_i(z)\le2R. \tag{M5}
$$

For each path, telescoping and Cauchy–Schwarz give

$$
 g(x)^2\le2g(x^{ik})^2+2R\sum_{(z,u)\text{ on path}}
                    (g(T_u z)-g(z))^2.
$$

Multiply by $\pi(x)d_i(x)/(\delta R)$ and sum over $x\in\mathcal G$, contributing $i$ and all the allowed $k$. The left side dominates $\mathbb E_\nu[S\mathbf1_{\mathcal G}]$. The product weight is invariant under every transposition.

* For a fixed terminal state $y$ and mark $i$, at most $R$ choices of $k$ are possible and each determines $x=y^{ik}$. The first bound in (M5) therefore makes the endpoint contribution at most $2\mathbb E_\nu V/\delta$. No good-event assumption on $y$ is needed.
* For a fixed directed step $(z,u)$ at the start of a path, $x=z$ and $i=u$. There are at most $R$ choices of $k$, each with $d_i(x)\le R$. At a later step the possible origins lie in $[u-R,u)$ and $x=z^{iu}$. Their weights $d_i(x)$ sum to at most $2R$ by (M5). Each has at most $R$ possible targets, and the path for given $x,i,k$ uses $u$ at most once. Thus the sum of origin weights for all paths through $(z,u)$, including initial steps, is at most $3R^2$. The full step contribution is at most $6R^2\mathcal D/\delta$.

On $\mathcal G^c$ use $S\le n^2$. Equations (M2) and (M4) give $\mathbb E_\nu S\le C_\lambda(R^2+n e^{-c_\lambda m})$. In every maximal run of length $s\ge8m$ in $[1,n]$, at least half the sites have depth at least $\lfloor s/4\rfloor\ge\max(m,s/8)$. For $h\ge128$ choose $m=\min(R,\lfloor h/8\rfloor)$. This proves (M1), decreasing the exponential constant if needed and using $n e^{-c_\lambda R}=O(1)$. For $h<128$ the additional runs below length $128$ contribute at most $128n$, absorbed by increasing the constant.

The proof uses the concentration bound only to supply $\mathcal G$. In particular the same estimate with its corresponding $R$ holds at $\lambda=1$ by [Bai, (1.8)](https://github.com/wwwbxy123/physics-commons-solutions/blob/8f3ac30ec2d5ebd425948f7398e489e5db48d115/pc-90753/PROOF.md), using $R=\lceil A n^{1/4}(\log n)^{5/2}\rceil$. The bound is a sum over prefixes and does not by itself provide a pointwise estimate at the last site.
