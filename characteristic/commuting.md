# A stationary upper bound from commuting ring evolutions

We use the finite rings and notation of [the current identity](ring.md). We prove, in the stationary input model at the density of [the setup](proof.md),
$$
                  M_2(t)\le C_\lambda t^{4/3}\quad (t\ge1).
$$
Hence $\operatorname{Var}Z_n=\chi M_1(n/v)\le C_\lambda n^{2/3}$ for large $n$. The only fluctuation estimate we import is the second moment bound for nearest-neighbor TASEP stated in [the current identity](ring.md).

Throughout, operators act on functions of the configuration. Norms and adjoints refer to the product probability of density $p$ on the ring. For a stationary generator $B$ put
$$
 D_B(f)=-\langle f,B f\rangle
 =\tfrac12 E\sum_{\eta'} c_B(\eta,\eta')\big(f(\eta')-f(\eta)\big)^2
$$
with $c_B$ the transition rates. Use the following three unit-rate generators.

* $T$ is left TASEP.
* $P$ sends each plus to the next minus on the right, exchanging the spins.
* $Q$ sends each minus to the next plus on the left, exchanging the spins.

The ring Toom generator is $\mathcal L=\lambda P+Q^*$. The letter $Q$ without a time subscript in the operator formulas denotes this auxiliary generator. For any of these evolutions write $w_B$ for the instantaneous drift of $A_t$ in [ring.md](ring.md). Thus take the total signed rate of transport in the current state, subtract its product mean and the linear term in $K-Lp$, and divide by $\sqrt L$. Equivalently subtract the orthogonal projection onto constants and the centered particle number before dividing. Each plus run of length $l$ contributes $l(l+1)/2$ to the total rate of $P$ and each minus run contributes the same expression positively to $Q$ and negatively to $Q^*$. Constant configurations have rate zero. Consequently
$$
                       w_{\mathcal L}=\lambda w_P-w_Q .
$$

## 1. Commutation including transport

On translation-invariant functions
$$
 [T,P]=[T,Q]=0,\qquad P w_T=T w_P,\quad Q w_T=T w_Q .               \tag{C2}
$$
We prove this directly. In each generator multiply each off-diagonal move by $z^d$ with $z>0$ and $d$ its total signed transport, leaving the original holding-rate term unchanged. Count moves returning to the same translation class in the move sum as well. Denote the resulting operators by a subscript $z$.

In a nonconstant configuration label the holes cyclically. The numbers $a_i$ of pluses immediately preceding hole $i$ form a cyclic list of piles. Translation-invariant functions give functions of this list invariant under cyclic relabeling. A $P$ move transfers any number $k=1,\ldots,a_i$ from pile $i$ to pile $i+1$ at rate one per choice. Its weight is $z^k$. A $T$ move transfers a single particle from a nonempty pile to the preceding pile, with weight $z^{-1}$. The diagonal loss of $P$ is the constant total number of particles and that of $T$ is the number of nonempty piles. For one hole the operators are scalar on each particle-number sector. Otherwise the following computation applies.

In $P_z T_z-T_z P_z$ the two move sums commute except for opposite transfers on the same pair of piles. Indeed moves with disjoint sites commute, two transfers from one source have the same feasibility condition in either order, and two transfers to the same destination do not interfere. For the transfer of $k$ from $i$ to $i+1$ and the single move back, put $l=k-1$. The difference of the two orders contributes to the final transfer of $l$ with coefficient
$$
 z^l\mathbf1_{\{a_i\ge l\}}
       \big(\mathbf1_{\{a_{i+1}=0\}}-\mathbf1_{\{a_i=l\}}\big).
$$
This compares $a_i\ge l+1$ in the first order with $a_i\ge l,\ a_{i+1}>0$ in the other. For $l>0$ this coefficient is canceled exactly by the change of the diagonal loss of $T$ in a transfer of $l$. For $l=0$ it sums to zero over $i$. This proves commutation. Simultaneous particle-hole exchange and reflection leave $T_z$ unchanged and exchange $P_z$ with $Q_z$, including the displacement weights. Constant configurations are trivial. Set $z=1$ and also differentiate the commutation identity on the constant function there. The differentiated move sums give the total transport rates. Both generators annihilate functions of the particle number, proving (C2).

## 2. A bound for the higher-order part of the current

Write $S_u=e^{uT}$. We claim that for $t\ge2$,
$$
 \limsup_{L\to\infty}
       \left\|\int_0^t S_u w_{\mathcal L}\,du\right\|_2
        \le C_\lambda t^{2/3}.                                    \tag{C3}
$$
For $w_T$ this follows by conditioning the integrated drift on the initial configuration and using (C1) and the martingale bound of [ring.md](ring.md). The same proof gives a bound $C(1+t)^{2/3}$ on the $L^2$ norm of the time integral of $w_T$ on a stationary TASEP trajectory in the limit, uniformly on bounded time intervals.

Here are details of the reduction to $w_T$. Let $R=\lceil C_\lambda\log(2+t)\rceil\ge3$. Approximate the instantaneous rate by a sum over translates of the local function
$$
              h=\sum_{d=1}^R
       \left(\lambda\prod_{i=1}^d\eta_i-\prod_{i=1}^d(1-\eta_i)\right).
$$
The error after centering, removing the linear projection and normalizing by $\sqrt L$ has norm bounded by $C\sum_{d>R}\sqrt{d}\,p^{d/2}+o_L(1)$. Indeed for the length-$d$ monomial at most $2d$ translated intervals overlap a given one, and its second moment is at most $p^d$. The exceptional constant configurations cost $O(L^{3/2}p^{L/2})$ in norm. Orthogonal projection does not increase the error. Thus the time-integrated error is bounded uniformly by contraction if the constant in $R$ is large.

Take $h_T=\eta_1\eta_2-\eta_2$ as the local rate of left TASEP. Subtract $c h_T$ and an affine function of $\eta_1$ from $h$ to give $F$ such that $E_\rho F$ and its first two derivatives vanish at $\rho=p$. This is possible since $E_\rho h_T=\rho^2-\rho$. The coefficients are bounded uniformly in $R$ by the geometric series and its derivatives at $p$. Also $\|F\|_2\le C_\lambda$ by summing the monomial norms. The normalized sum of translates of $F$ is exactly the projected approximation above minus $c w_T$.

For $b\ge R$ let $F_b$ be the conditional mean of $F$ given the count on the first $b$ sites. Then
$$
                       \|F_b\|_2\le C(R/b)^{3/2}.
$$
Indeed expand $F$ in products of the normalized centered occupations as in [the coupling proof](gluing.md). The sum of coefficients of each of degrees zero, one and two vanishes, by evaluating at density $\rho$ and using the three cancellations. Averaging over permutations of $b$ sites is the count projection. The squared norm at degree $j$ is the squared sum of coefficients divided by $\binom b j$. Relative to $b=R$ the factor for $j\ge3$ is at most $(R/b)^3$.

Use the initial difference $F-F_R$ and the successive differences $F_b-F_{2b}$ on doubling $b$ from $R$ to a last scale $B\in[t,2t)$ if $R<t$, taking $B=R$ otherwise. We work with $L>4B$. Each difference $g$ on a block of length $l=R$ or $2b$ has conditional mean zero given the count and norm at most $C(R/l)^{3/2}$. For the doubling step, given both counts on lengths $b$ and $2b$ the first block is still uniform at its prescribed count. Thus projecting $F_b$ on the larger count gives $F_{2b}$ even though the count fields are not nested. Denote a normalized sum of translates by $[g]=L^{-1/2}\sum_x \tau_x g$. Then for every function $f$,
$$
                |\langle[g],f\rangle|
                 \le C l^{3/2}\|g\|_2\sqrt{D_T(f)}.                \tag{C4}
$$
To see this condition on the exterior and block count in each summand. On the uniform fixed-count slice, variance is bounded by $C l^2$ times the sum of mean squared adjacent exchange differences in the block. Indeed expose a uniform permutation of distinctly labeled spins one position at a time. At each position, conditional variance of the next conditional mean is bounded by half the average squared change from swapping that position with a uniformly chosen remaining position, by coupling any two choices of next label by this swap and applying Jensen. After averaging, each transposition cost is at most $4l$ times the sum of adjacent costs, by writing it as at most $2l$ adjacent swaps using each bond at most twice and using uniformity at intermediate steps. Sum over the $l$ positions. Now apply Cauchy–Schwarz across translates. Each bond occurs at most $l$ times and the total squared adjacent exchange cost is $4D_T(f)$ by product symmetry. This gives (C4).

For $\|a\|_2=1$ integrate (C4) with $f=S_u^*a$. The norm derivative gives $\int_0^t D_T(S_u^*a)\,du\le1/2$. By duality each integrated difference costs at most $C R^{3/2}\sqrt t$. At the last scale, the overlap estimate gives $\|[F_B]\|_2\le C\sqrt B(R/B)^{3/2}$ and hence integrated cost at most $C R^{3/2}t/B$. Summing costs $O_\lambda(\sqrt t\,\log^{5/2}(2+t))=O_\lambda(t^{2/3})$. This proves (C3).

## 3. Comparison of the evolutions

Define the translation-invariant function
$$
         f=\int_0^t(1-u/t) S_u w_T\,du .
$$
For $t\ge2$,
$$
 \limsup_{L\to\infty}\big(\|f\|_2^2+tD_T(f)\big)\le C t^{4/3}.
$$
In fact let $f_s=\int_0^s S_u w_T\,du$. Its norm is bounded by the stationary $L^2$ norm of $\int_0^s w_T(\eta_u)\,du$ by conditioning. Also $T f_s=S_s w_T-w_T$, so
$$
 \int_0^t D_T(f_s)\,ds
 =\int_0^t\langle f_s,w_T\rangle\,ds-\tfrac12\|f_t\|_2^2
 \le \tfrac12 E_T\left(\int_0^t w_T(\eta_s)\,ds\right)^2 .
$$
The final identity for the first integral follows by stationarity. Average the $f_s$ and use convexity and the TASEP estimate at the start of §2.

The [exchange comparison](exchange.md) gives
$$
                D_P(f)+D_Q(f)\le C_\lambda(1+D_T(f)).             \tag{C5}
$$
By (C2) and integration by parts,
$$
              w_{\mathcal L}
       =-\mathcal L f+(Q+Q^*)f+
             \frac1t\int_0^t S_u w_{\mathcal L}\,du.              \tag{C6}
$$
Indeed $(\lambda P-Q)S_u w_T=\partial_u S_u w_{\mathcal L}$ and $\mathcal L=\lambda P-Q+(Q+Q^*)$.

Integrate (C6) along the stationary Toom ring trajectory for time $t$. The first term has $L^2$ norm at most $2\|f\|_2+\sqrt{2tD_{\mathcal L}(f)}$ by the generator martingale. The second has norm at most $2\sqrt{2tD_Q(f)}$. For this, keep labels on the two kinds of jumps. The sum of changes of $f$ on just the $Q^*$ jumps minus its compensator $\int_0^t Q^* f$ is a martingale at the final time with second moment $2tD_Q(f)$. Read the stationary path backwards and apply the same statement with $Q$ instead. The jump sums cancel when adding these two differences. Finally, by stationarity and (C3) the third integrated term has limiting upper norm at most $Ct^{2/3}$. Thus the whole integrated drift has limiting upper norm at most $Ct^{2/3}$ since $D_{\mathcal L}=\lambda D_P+D_Q$.

Adding the transport martingale and applying (C1) for Toom proves $\chi M_2(t)\le C_\lambda t^{4/3}$. Bounded times follow from the displacement estimate in [gluing.md](gluing.md).
