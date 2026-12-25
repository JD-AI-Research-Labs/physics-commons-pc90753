# A localized exponential estimate

We prove (4) in [the main argument](proof.md) under the stationary input law $P$ with plus probability $p$. This uses the moving average of [Xinyi Bai, #6896, Theorem 2](https://github.com/wwwbxy123/physics-commons-solutions/blob/8f3ac30ec2d5ebd425948f7398e489e5db48d115/pc-90753/PROOF.md) and the count projection from [#6925, window appendix](https://github.com/JD-AI-Research-Labs/physics-commons-pc90753/blob/0f7a24c9f95a4c180d60d6c171b9157630d3244e/window.md). Here the exponential integral must be controlled on the one-sided run event alone. We average two adjacent count projections before doubling, then estimate their quadratic difference by swaps on each fixed-count slice. This avoids discarding paths with atypical count profiles.

Write $\pi$ for the stationary product law on configurations. Take $W=\lceil n^{3/4}\rceil$, $R=\lceil C_\lambda\log n\rceil$ as in (2), and

$$
 \phi(x)=\frac{(W-|x|)_+}{W^2},\qquad
 \phi_y(u)=\phi(y-vu),\qquad
 A(u)=\sum_y\phi_y(u)(H_y(u)-py).
$$

The weights sum to one by linear interpolation of integer translates. All blocks below stay in the box for large $n$. The endpoint errors $A(0)$ and $A(t)-Z_n$ are each sums of $O(W)$ independent centered occupations with deterministic coefficients of absolute value at most one. For either sign, their exponential moments at parameter $r$ are at most $\exp(Cr^2 W)$ by Hoeffding.

## One-sided truncation

At each active bulk clock the jump in the height equals minus the clock sign on all cuts from that site up to but excluding its exchange partner, or up to the end of the box in case of emission. Replace this by a jump on just the first $R$ affected cuts, or on all affected cuts if fewer. Treat an input the same way starting at the left boundary. Its truncated jump never reaches the weights. This modifies the observable jump, leaving the dynamics unchanged. On $\mathcal G_+$ every omitted contribution to $A$ is nonnegative. On $\mathcal G_-$ every omitted contribution is nonpositive.

The compensated sum $L$ of truncated jumps in $A$ up to $t$ satisfies

$$
 E_P e^{r L}\le \exp(Cr^2 n R^2/W),\qquad |r|\le W/R .
$$

Indeed jumps are bounded by $R/W$, at total relevant rate at most $CW$. The exponential compensator uses $e^x-1-x\le x^2$ for $|x|\le1$. The drift from truncated jumps is $-\sum_y\phi_y j_y$, where

$$
 j_y=\sum_{d=1}^{R}\left(
 \lambda\mathbf1_{\{\text{last }d\text{ spins through }y\text{ all plus}\}}
 -\mathbf1_{\{\text{last }d\text{ spins through }y\text{ all minus}\}}\right).
$$

Translation of the weights contributes $v\sum_x\phi(x-\lfloor vu\rfloor-1)(\eta_x-p)$ almost everywhere, by taking the difference of two successive averaged heights. Replacing the translate by $\phi_x(u)$ costs at most $C/W$ per unit time in absolute value by the sum of absolute coefficient differences. Hence on $\mathcal G_+$, $-Z_n$ is bounded above by a sum of the signed endpoint errors, $-L$, $Cn/W$, and

$$
 I=\int_0^t\sum_y\phi_y(u) F_y(\eta(u))\,du,\qquad
 F_y=j_y-v(\eta_y-p).
$$

The analogous upper bound on $Z_n$ holds on $\mathcal G_-$ with signs reversed on the random terms. We next use one more one-sided comparison. The ensuing exponential estimates for its majorants use the original stationary law.

## A one-sided replacement with bounded curvature

The estimates below improve the logarithmic loss. Put $\delta=\min(p,1-p)/8$. On a block of length $R$ ending at $y$, let $k$ count the plus spins and put $z=k/R$. The conditional expectation of $F_y$ given $k$ is
$$
 B_R(z)=\lambda\frac{z}{1-z+1/R}-\frac{1-z}{z+1/R}-v(z-p).
$$
Indeed the $k$ pluses are distributed uniformly into the $R-k+1$ ordered gaps between minuses, including the two ends. Their expected number in the last gap is $k/(R-k+1)$. The other sign gives the second fraction. Set $g^0_y=F_y-B_R(z)$, which is centered on each such slice and bounded by $C R$.

Choose a twice continuously differentiable function $m$ on $[0,1]$ equal to $x$ on $[\delta,1]$, with $m(x)\ge x$ and $\inf m>0$. For example take $m(x)=x+(\delta-x)_+^3$. In the two denominators replace $1-z,z$ by $m(1-z),m(z)$, respectively, keeping the $1/R$ terms. Call the resulting function $Q_R(z)$. Its first two derivatives and its absolute value are bounded independently of $R$.

* On $\mathcal G_+$ one has $z\le1-\delta$, so only the negative term can change, and $B_R\le Q_R$.
* On $\mathcal G_-$ one has $z\ge\delta$, so $B_R\ge Q_R$.

We may thus use $g^0_y+Q_R$ in both upper bounds with their respective signs. Write $E_a$ for expectation here under independent Bernoulli occupations of density $a$. The quantity
$$
 E_a B_R=\sum_{d=1}^R(\lambda a^d-(1-a)^d)-v(a-p)
$$
and its first derivative at $a=p$ are exponentially small in $R$ since the infinite sum vanishes to second order. The same holds for $E_a Q_R$ at $p$ by binomial concentration outside $[\delta,1-\delta]$, since the density derivative costs only another factor $O(R)$ there. Increase the constant in $R$ so these errors are at most $n^{-30}$.

## Two halves of a block

For each $b\ge R$ let $Q_b(k/b)$ denote the conditional mean of $Q_R$ given the count $k$ on a containing block of length $b$. Write $Q_{b,y}$ for this value on the block ending at $y$. Its second forward differences in $k$ are bounded by $C/b^2$. Couple three nested sets of pluses of sizes $k,k+1,k+2$ with the same uniform sample of $R$ positions. In the mixed difference for adding the two distinguished sites, the term vanishes unless both are sampled. That probability is $R(R-1)/(b(b-1))$, and the remaining difference is bounded by $C/R^2$.

Uniformly up to $b\le n$ it follows that
$$
               |Q_b(z)|\le C((z-p)^2+1/b).                    \tag{7}
$$
In detail, for $K\sim\operatorname{Bin}(b-1,p)$, $E[b\,\Delta Q_b(K)]$ is the derivative at $p$ of the binomial average with $b$ trials, hence has absolute value at most $n^{-30}$. Here $\Delta$ is the forward difference in the count index. The second difference bound gives $b|\Delta Q_b(\lfloor bp\rfloor)|\le C/\sqrt b$ by comparison to $K$. Sum differences from $\lfloor bp\rfloor$ to any count. The variation is at most $C((z-p)^2+1/b)$. Averaging over $\operatorname{Bin}(b,p)$ and using the mean bound gives (7).

Double $b=R,2R,\ldots$ to the last scale $B$ of this form at most $\sqrt n$. At each doubling the difference
$$
     g_y=\tfrac12(Q_{b,y}+Q_{b,y-b})-Q_{2b,y}
$$
is centered given the count in its full block of length $l=2b$. If $z_1,z_2$ are the half-block densities put $D=z_1-z_2$. Then
$$
             |g_y|\le C(D^2+1/l),\qquad E(g_y^2\mid\text{count})\le C/l^2.
$$
Indeed at fixed total count, the average of the two $Q_b$ values differs from its value at the most even split by at most $C D^2$ by summing the second difference bound. For an odd total take either of the nearest splits. Subtract the conditional mean and use the hypergeometric tails $\Pr(\sqrt l |D|>u\mid\text{count})\le 2e^{-c u^2}$ by Hoeffding's inequality for sampling without replacement.

In the weighted sum each doubling also leaves the correction
$$
               \frac12\sum_y(\phi_y-\phi_{y+b}) Q_{b,y}.          \tag{8}
$$
Thus the full replacement consists of the initial centered differences $g^0$, all weighted doubling differences, the corrections (8) and the final weighted $Q_B$.

## A quadratic estimate on a fixed-count slice

Use $E$ for the uniform law with a prescribed count on $l$ sites and
$$
           \mathcal E(f)=\sum_{i=1}^{l-1} E[(f(\eta^{i,i+1})-f(\eta))^2],
$$
where $\eta^{i,j}$ exchanges two sites. We use the elementary Poincaré bound
$$
                 \operatorname{Var}(f)\le C l^2\mathcal E(f).
$$
To verify it, label the spins distinctly and reveal a uniform permutation in order. With $m$ labels left at position $i$, couple two choices by transposing the label at $i$ with the alternative label. By Jensen's inequality, averaging the conditional variance of the next conditional mean costs at most $(2m)^{-1}\sum_{j=i}^l E[(f(\eta^{i,j})-f(\eta))^2]$. Every such transposition uses at most $2l$ adjacent swaps, each bond at most twice. By invariance of the uniform law and Cauchy–Schwarz its cost is at most $4l\mathcal E(f)$. Sum the martingale variances over the $l$ positions.

For a doubling block the crucial bound is
$$
             E[D^2 f^2]\le C l^{-1} E f^2 + C l\mathcal E(f).      \tag{9}
$$
Average over pairs $i,j$ from the first and second halves, respectively. The average of $\eta_i-\eta_j$ is $D$. By swap invariance, $E[D^2 f^2]$ equals the pair average of
$$
 \tfrac12 E[(\eta_i-\eta_j)(D f^2-D^{ij}(f^{ij})^2)] .
$$
Here superscripts indicate transposition. The change in $D$ is at most $4/l$. Splitting off $(D-D^{ij})(f^{ij})^2$ costs $C E f^2/l$. For the other term use $|f^2-(f^{ij})^2|\le |f-f^{ij}|(|f|+|f^{ij}|)$ and Cauchy–Schwarz. This costs at most
$$
 C\left(E[D^2 f^2]+l^{-2}E f^2\right)^{1/2}
       \sqrt{l\mathcal E(f)}
$$
by the preceding transposition bound and $E[D^2(f^{ij})^2]=E[(D^{ij})^2 f^2]$. Absorption proves (9).

Write $f=Ef+u$. The constant term in $E[g_y f^2]$ vanishes. By (9), Poincaré and the pointwise estimate, $|E[g_y u^2]|\le C l\mathcal E(f)$. The cross term costs $C\sqrt{E f^2}\sqrt{\mathcal E(f)}$ by the second moment and Poincaré. For $g^0$ of length $R$ the same conclusion holds with both bounds multiplied by $C R^2$, just using the supremum $C R$ and Poincaré.

## Integrating the centered differences

Return to the product law $\pi$. Normalize $\pi f^2=1$ and write $\mathcal D(f)=-\pi(f\mathcal L f)$ with generator $\mathcal L$. Condition on the exterior and count for each block, apply the last estimates and average. The sum of block energies over $y$ is at most $C_\lambda l\mathcal D(f)$, since each unlike neighboring pair exchanges at rate at least $\lambda$ and the stationary form is half the mean sum of rates times squared changes. Using the weights, whose maximum is $1/W$, gives
$$
 \left|\pi\left(f^2\sum_y\phi_y g_y\right)\right|
 \le C_\lambda K_l\left(\sqrt{l\mathcal D(f)/W}+l^2\mathcal D(f)/W\right),
$$
where $K_l=1$ at the doublings and $K_R=R^2$ at the initial difference. For $|r|K_l l^2/W\le c_\lambda$ absorb the linear energy cost with half of $\mathcal D(f)$ and maximize over the square root. Finite-state Feynman–Kac gives
$$
 \log E_P\exp\left(r\int_0^t\sum_y\phi_y(u)g_y(\eta(u))\,du\right)
 \le C_\lambda n r^2 K_l^2 l/W .                                  \tag{10}
$$
Indeed differentiate the squared $L^2(\pi)$ norm along the backward evolution from terminal function one and use the variational bound just proved on its normalized solutions. No reversibility is required.

## Corrections and final scale

By (7) and binomial concentration, for a product block of length $b$,
$$
 \log \pi\exp(q(Q_{b,y}-\pi Q_{b,y}))\le C q^2/b^2,\qquad |q|\le c b.
$$
In fact the centered variable times $b$ has a uniformly bounded absolute exponential moment at a sufficiently small positive parameter. Expand the exponential through the linear term for the bound. At each time separate disjoint blocks into the $b$ classes of endpoints modulo $b$. For weights $w_y(u)$ use Hölder across classes, independence within each class, and Jensen in normalized time. The log moment at $r$ of the centered weighted time integral is at most
$$
 C_\lambda r^2 n^2 b^{-1}\sup_u\sum_y w_y(u)^2,\qquad
 |r| n \sup_{u,y}|w_y(u)|\le c_\lambda.                          \tag{11}
$$
The final weights have supremum $1/W$ and squared sum at most $1/W$. Correction weights have supremum at most $b/W^2$ and squared sum at most $C b^2/W^3$. The omitted mean costs at most $O(n^{-29})$ in the time integral.

To combine the terms let $0\le q\le c_\lambda n^{-1/4}$. Use generalized Hölder, with a fixed positive fraction of the budget on each endpoint term, the martingale and the final projection. For each centered difference and correction of scale $l$ or $b$ use a fraction proportional to the fourth root of that scale divided by $B$, meaning $(l/B)^{1/4}$ or $(b/B)^{1/4}$. The geometric sum is bounded, so the common proportionality constant can be bounded above and below by positive constants. In (10) and (11) use $|r|$ equal to $q$ divided by its fraction. The caps hold, since the largest doubling needs only $C q B^2/W\le c$, the initial difference needs $C q R^4(B/R)^{1/4}/W\le c$, and the last scale needs $C q n/W\le c$. Here and below choose the original constant in the range of $q$ sufficiently small.

After multiplication by the Hölder fractions and summation, the centered differences cost at most
$$
 C q^2 n\big(B+R^5(B/R)^{1/4}\big)/W\le C q^2 n^{3/4}.
$$
The final projection and corrections cost at most $C q^2 n^2(1/(BW)+B/W^3)$, again at most $C q^2 n^{3/4}$. The martingale and endpoint bounds obey the same estimate. The deterministic errors cost $C q n/W+O(q n^{-29})=O(1)$. Applying the one-sided comparisons and removing the indicators on the positive upper bounds gives, for the range of $q$ above,
$$
 E_P[e^{-q Z_n}\mathbf1_{\mathcal G_+}]
 +E_P[e^{q Z_n}\mathbf1_{\mathcal G_-}]\le C_\lambda \exp(C_\lambda n^{3/4}q^2).
$$
