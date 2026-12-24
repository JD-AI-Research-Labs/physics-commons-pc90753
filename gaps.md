# Quadratic tails of monochromatic runs

We use the finite chain in [PC-90753](https://github.com/OpenRSI-Foundation/physics-commons/issues/5787), with the rate at a plus site equal to $\lambda$ and at a minus site equal to one. Write $\ell_j$ for the length of the constant run ending at $j$, counted backwards and including site $j$. For any law $\nu$ on the first $n$ spins, write
$$
     \mathcal R_h(\sigma)
        =\sum_{I\text{ maximal constant run}} |I|^2
                                    \mathbf 1_{\{|I|\ge h\}} .
$$
This includes runs meeting either endpoint. We will prove, for the anchored stationary law $\nu_n$ and $0<\lambda<1$,
$$
  \sum_{j=1}^n \mathbb E_{\nu_n}
        [\ell_j\mathbf 1_{\{\ell_j\ge h\}}]
  \ \le\ \mathbb E_{\nu_n}\mathcal R_h
  \ \le\ C_\lambda\big(n^{3/4}(\log n)^{7/4}+n e^{-c_\lambda h}\big)
       \qquad(n\ge2,\ h\ge1).                                    \tag{Ga1}
$$
At $\lambda=1$ the same assertion holds with $n^{1/2}(\log n)^5$ in place of $n^{3/4}(\log n)^{7/4}$, and with constants independent of $n,h$. In particular it suffices to take $h=C'_\lambda\log n$ to retain only the polynomial term on the right. The first inequality is deterministic upon removing expectations, since a run of length $k$ contributes at most $k(k+1)/2\le k^2$. The new estimate uses heat-bath redistribution of adjacent gap lengths. It requires no global entropy estimate.

We use two inputs of [Bai, submission #6896](https://github.com/OpenRSI-Foundation/physics-commons/issues/6896), specifically [Theorem 2 and §5, immediately after (5.2)](https://github.com/wwwbxy123/physics-commons-solutions/blob/8f3ac30ec2d5ebd425948f7398e489e5db48d115/pc-90753/PROOF.md). We state the inputs separately in §4. Sections 1–3 apply also to laws other than the stationary one.

## 1. Conditional gap coordinates

Fix an interval of $m$ sites and a sign $a$. Condition on all exterior spins and the number $q$ of opposite spins in this interval. Suppose that $q\ge\zeta m$ with $\zeta>0$. List the numbers of consecutive $a$ spins before, between and after the $q$ opposite spins as
$$
        g=(g_0,\ldots,g_q),\qquad g_i\ge0,\quad\sum_i g_i=m-q .
$$
Zeros are allowed. Each gap vector gives exactly one configuration. Denote the conditional probabilities by $\omega(g)$ and conditional expectations by $\mathbb E$. Constants in §§1–2 may depend only on $\zeta$.

For $0\le k<q$ fix the gaps except $g_k,g_{k+1}$, whose sum $S$ is then fixed. Call this set of possible vectors a fiber. In the fiber write $\omega_x$ for the probability of the vector with $(g_k,g_{k+1})=(x,S-x)$, $0\le x\le S$. These are the original conditional weights, without renormalizing in the fiber. Define
$$
  D_k=\sum_{\text{fibers at }k}\,
           \sum_{0\le x<y\le S}(\sqrt{\omega_x}-\sqrt{\omega_y})^2,
                 \qquad D=\sum_{k=0}^{q-1}D_k.                    \tag{Ga2}
$$
For every $x<y$ the vector with first gap $y$ moves to that with first gap $x$ by a single allowed clock at sign $a$. The starting site is the $(x+1)$-st site of the first gap, and the next opposite spin is its separator from the second gap. This works also for the first and last pairs. Each such directed move occurs just once in (Ga2) for this sign and interval. A clock moving the separator in the opposite direction is unnecessary.

For each $i$ choose the longer side among the index sets $\{0,\ldots,i-1\}$ and $\{i+1,\ldots,q\}$, choosing the right side in a tie. Denote it by $J_i$ and its index nearest to $i$ by $j_i$. It has at least $q/2$ elements. For any nonnegative functions $A_i=A_i(g_i)$ we claim
$$
 \mathbb E\sum_i A_i g_{j_i}
      \le \frac2\zeta\mathbb E\sum_i A_i
                   +6m\left(D\,\mathbb E\sum_i A_i^2\right)^{1/2}.
                                                                    \tag{Ga3}
$$

To prove this, if $i\notin\{k,k+1\}$ then $A_i$ is fixed on each fiber at $k$. The identity
$$
 \sum_{x=0}^S(2x-S)\omega_x
   =\frac{2}{S+1}\sum_{x<y}(x-y)(\omega_x-\omega_y)
$$
and Cauchy–Schwarz imply
$$
 \big|\mathbb E[A_i(g_k-g_{k+1})]\big|
       \le\left(8D_k\,\mathbb E[A_i^2(g_k+g_{k+1})]\right)^{1/2}.
$$
Indeed $2|x-y|/(S+1)\le2$ and $\sum_{x<y}(\sqrt{\omega_x}+\sqrt{\omega_y})^2\le2S\sum_x\omega_x$. Compare $g_{j_i}$ with the mean on $J_i$ by telescoping over consecutive indices of $J_i$. The coefficient of each difference has absolute value at most one, and the mean itself is bounded by $2/\zeta$. Sum the difference bounds over $i,k$ by Cauchy–Schwarz, using at most $m+1$ appearances of each $D_k$ and $\sum_k(g_k+g_{k+1})\le2m$. This proves (Ga3) since $\sqrt{8(m+1)2m}\le6m$.

## 2. A tail estimate on one interval

For integers $h\ge0$ set
$$
 N(h)=\mathbb E\sum_i\mathbf 1_{\{g_i\ge h\}},\qquad
 G(h)=\mathbb E\sum_i g_i^2\mathbf 1_{\{g_i\ge h\}} .
$$
We will show
$$
              G(h)\le C\big(m^2D+m e^{-ch}\big)\qquad(h\ge1).     \tag{Ga4}
$$
In the local comparisons below we freely use $x=g_i$ on a fiber of the pair $i,j_i$, including when $i$ is the right index. This just reverses the order of the splits in (Ga2). For subsets $X,Y$ of the splits with $Y$ nonempty,
$$
  \sum_{x\in X}\omega_x
       \le 2\frac{|X|}{|Y|}\sum_{y\in Y}\omega_y
          +\frac4{|Y|}\sum_{x<y}(\sqrt{\omega_x}-\sqrt{\omega_y})^2 .
                                                                    \tag{Ga5}
$$
Indeed use $\omega_x\le2\omega_y+2(\sqrt{\omega_x}-\sqrt{\omega_y})^2$, averaging over $Y$. Even with overlap each unordered pair occurs at most twice.

**Counting gaps.** Fix an even integer $b$ with $2\le b\le h\le m$. On a fiber where $S\ge h$ choose
$$
         X=\{x:x\ge h\},\qquad
         Y=\{y:h-b\le y\le S-b/2\}.
$$
Then $|Y|\ge|X|$, $|Y|\ge b/2$, and each split in $Y$ has $g_{j_i}\ge b/2$. Apply (Ga5), sum over these fibers and then over $i$. Each neighboring pair is used at most twice, so
$$
 N(h)\le \frac4b \mathbb E\sum_i
                 \mathbf 1_{\{g_i\ge h-b\}}g_{j_i}+\frac{16}b D .
$$
By (Ga3), the first term is at most
$8N(h-b)/(\zeta b)+(24m/b)\sqrt{D N(h-b)}$. Choose an even $b_0$ so large that $8/(\zeta b_0)\le1/16$. By Young's inequality, using also $b\le m$,
$$
       N(h)\le \tfrac18 N(h-b)+C m^2D/b^2
               \qquad(b_0\le b\le h\le m,\quad b\ \text{even}).   \tag{Ga6}
$$

With $b=b_0$ fixed and $N(0)\le m+1$, iteration gives
$N(h)\le C(m e^{-ch}+m^2D)$. To gain the needed factor $h^{-2}$ in the second term, take $h\ge 2b_0$ and use the largest $J$ with
$\sum_{j=0}^J b_j\le h/2$ for $b_j=2^j b_0$. Thus $b_J>h/8$. Start at $h-\sum_{j=0}^J b_j$ using the fixed-step bound, and increase the threshold by the successive $b_0,b_1,\ldots,b_J$ in (Ga6). Since
$$
   \sum_{j=0}^J 8^{-(J-j)} b_j^{-2}\le 2 b_J^{-2},
     \qquad 8^{-(J+1)}\le b_0^2/b_J^2 ,
$$
we obtain, decreasing $c$ to absorb $h^2$ into the exponential,
$$
                h^2 N(h)\le C\big(m e^{-ch}+m^2 D\big).          \tag{Ga7}
$$
Increase $C$ for $h<2b_0$. Above $m$ the count vanishes.

**Weighting by the square of the length.** Gaps in $[h,4h)$ contribute at most $16h^2 N(h)$. For the larger gaps take $h\ge3$ and on each fiber with $S\ge4h$ choose $X=\{x:x\ge4h\}$ and $Y=\{y:S/3\le y\le2S/3\}$. Now $|Y|\ge S/4$ and $g_i g_{j_i}\ge S^2/9$ on $Y$, where also $g_i\ge h$. Multiply (Ga5) by $S^2$ and use $S\le m$ in its last term. Thus
$$
 G(h)\le 16h^2 N(h)
    +C\mathbb E\sum_i g_i\mathbf 1_{\{g_i\ge h\}}g_{j_i}+Cm D .
$$
This time (Ga3) bounds the middle term by
$C G(h)/h+C m\sqrt{D G(h)}$. The first term of this last bound can be absorbed for $h$ above a fixed threshold, and the second by Young's inequality. Equation (Ga7) proves (Ga4) for all these $h$. For smaller $h$, the additional gaps below the fixed threshold cost at most a constant times $\sum_i g_i\le m$, proving (Ga4) in full.

## 3. Returning to the spin law

Write $\pi$ for a Bernoulli product law of any fixed parameter in $(0,1)$, $f=d\nu/d\pi$, and let $\sigma^{ij}$ exchange sites $i,j$. Define the bulk cost
$$
 \mathcal D_n=\sum_\sigma \pi(\sigma)
   \sum_{\substack{i<j\le n\\
       \sigma_i=\cdots=\sigma_{j-1}=-\sigma_j}}
      c_{\sigma_i}\left(\sqrt{f(\sigma^{ij})}-\sqrt{f(\sigma)}\right)^2,
       \qquad c_{+}=\lambda,\quad c_-=1.                         \tag{Ga8}
$$
Single flips with no partner are omitted. Write $\mathcal D_B$ for the same sum restricted to $i,j$ in an interval $B$ of $m$ sites.

For each choice of sign $a$, average the conditional (Ga4) over the exterior spins and the number $q$ of opposite spins, retaining $q\ge\zeta m$. Weighted by the corresponding conditioning probabilities, the sum of the $D$ in (Ga2) over these cases is bounded by $\mathcal D_B/c_a$. Indeed the two configurations of each split pair have identical $\pi$ weight. If $p_{\rm cond}>0$ denotes the probability of the conditioning event, then for that pair
$$
      p_{\rm cond}(\sqrt{\omega_x}-\sqrt{\omega_y})^2
       =\pi(\sigma)(\sqrt{f(\sigma^{ij})}-\sqrt{f(\sigma)})^2.
$$
The directed move with rate $c_a$ identified in §1 occurs in (Ga8). Cases with zero conditioning probability can be discarded. This proves the claimed comparison without requiring a reverse transition at the same rate.

Put $M_j=\sum_{i\le j}\sigma_i$, $M_0=0$ and let $-1<\mu<1$. Suppose
$$
       \mathcal G=\{\max_{0\le j\le n}|M_j-\mu j|\le H\},
       \qquad 16H/(1-|\mu|)\le m\le n,\qquad m\ge2.
$$
On $\mathcal G$, each interval of $m$ sites has at least $\zeta m$ of each sign with $\zeta=(1-|\mu|)/4$, since its spin sum differs from $\mu m$ by at most $2H$. Also every constant run has length at most $2H/(1-|\mu|)\le m/8$ by applying the same bound to the run itself.

Cover the chain by intervals of $m$ sites, starting at $1$ with spacing $\lfloor m/2\rfloor$ while the interval fits. Include the last $m$ sites if necessary. Each site belongs to at most four intervals, and each run of length at most $m/8$ lies wholly in one of them. To see the latter, take the last interval starting no later than the run. Either it extends to the end of the chain or the start of the run lies less than $\lfloor m/2\rfloor$ from its start. Each full maximal run so covered occurs as a gap for its sign in that interval.

Use this cover on $\mathcal G$. Enlarge the event in each nonnegative interval contribution to the count condition $q\ge\zeta m$ for that sign only. This avoids conditioning on a height event inside (Ga2). There are at most $4n/m$ intervals, and $\sum_B\mathcal D_B\le4\mathcal D_n$. The complement of $\mathcal G$ costs at most $n^2\nu(\mathcal G^c)$. With constants depending only on $\lambda,\mu$, this proves
$$
    \mathbb E_\nu\mathcal R_h
       \le C\big(m^2\mathcal D_n+n e^{-ch}\big)
                                +n^2\nu(\mathcal G^c).             \tag{Ga9}
$$
Real $h\ge1$ is allowed by rounding up.

## 4. Inputs for the anchored chain

We specify the dependence on [Bai's proof](https://github.com/wwwbxy123/physics-commons-solutions/blob/8f3ac30ec2d5ebd425948f7398e489e5db48d115/pc-90753/PROOF.md). Take $p=(1+\sqrt\lambda)^{-1}$ for $\pi$ and $\mu=2p-1$.

* The bound after (5.2) there is for the sum over **all** directed moves with their rates, before restricting to adjacent transpositions. Hence $\mathcal D_n\le2\sqrt\lambda$ by nonnegativity. For clarity, the entropy test there uses $a\log(b/a)\le b-a-(\sqrt b-\sqrt a)^2$ in stationarity with test function $\log f$. The resulting cost is bounded above by $\sum_\sigma f(\sigma)(\pi L_{\rm anc})(\sigma)$, where $L_{\rm anc}$ is the anchored generator. The product law is invariant with the two additional input clocks of rates $\sqrt\lambda$ by Bai's Theorem 1. Subtracting these clocks gives $(\pi L_{\rm anc})(\sigma)\le2\sqrt\lambda\,\pi(\sigma)$, since their incoming rates are nonnegative.
* Theorem 2 there, including its symmetric case, with polynomial failure exponent $24$, and consistency under restriction to the first $j$ sites, imply $\nu_n(\mathcal G^c)\le n^{-5}$ for all sufficiently large $n$ at $H=C_\lambda n^{3/8}(\log n)^{7/8}$ if $0<\lambda<1$, and $H=C n^{1/4}(\log n)^{5/2}$ if $\lambda=1$. Indeed for $j\le n^{1/4}$ the discrepancy is at most $2n^{1/4}$. For the other $j$ take the union bound with $j^{-24}\le n^{-6}$.

Taking $m=\lceil16H/(1-|\mu|)\rceil$ for sufficiently large $n$ in (Ga9) now proves (Ga1) and the symmetric bound. A change in the constant covers the finitely many smaller $n$. The same argument applies with any stronger height window in (Ga9), without changing the gap comparison.
