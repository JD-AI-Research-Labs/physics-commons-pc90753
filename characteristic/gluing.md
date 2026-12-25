# A coupling across an intermediate time

Use the stationary input model from [the characteristic argument](proof.md) at parameter zero. Write $p$ for the plus probability, $\chi=p(1-p)$, $s=\sqrt\lambda$ and $v=2(1+s)^2$. All dynamics below can be run on finite intervals. An auxiliary countable product of independent Bernoulli variables is used to couple probabilities from those intervals.

Start a discrepancy at site zero by setting that occupation to one in one copy and zero in another. All other initial occupations are independent with parameter $p$ and common to the copies, as are the clocks and the two input streams. Let $Q_t$ denote its displacement after time $t$ in the sense defined below. Put
$$
 D(t)=Q_t-vt,\qquad M_j(t)=E|D(t)|^j .
$$
Here $D(t)$ is a signed displacement, distinct from the nonnegative mixture $D_n$ in [the influence argument](influence.md).

**Claim.** $E Q_t=vt$. For every fixed integer $k\ge2$,
$$
 \sup_{0\le u\le t} M_1(u)\le 2 M_1(t),\qquad
 \sup_{0\le u\le t} M_k(u)
 \le C_{k,\lambda}(1+t)^{\log_2 3}(1+M_1(t))^k.                  \tag{G1}
$$
In particular the loss in the $L^k$ norm is at most a constant times $(1+t)^{(\log_2 3)/k}$, with arbitrarily large fixed $k$ allowed.

## 1. The probability kernel

The common-clock updates preserve order and a single discrepancy either remains a single discrepancy, moving only to the right, or leaves the interval. Indeed a ring acting differently in the two copies either removes the difference or transfers it to the next affected site. An input acts by the same search. Let $p_t(j)$ be the probability of a discrepancy at $j\ge0$ at time $t$, using any interval containing $0,j$. This does not depend on the endpoints. The prefix before site zero supplies a common pair of independent Poisson inputs at rates $s,s$, independent of the initial occupations and clocks at zero and to its right, by the stationary output property. Sites beyond $j$ cannot affect the answer. Bernoulli conditioning gives for any $i,i+j$ in a stationary interval
$$
 \operatorname{Cov}(\eta_i(0),\eta_{i+j}(t))=\chi p_t(j).
$$

Write $H_m(t)=1-\sum_{j=0}^m p_t(j)$, the exit probability by time $t$ from $[0,m]$. We record a uniform bound on bounded time intervals. In each copy on $[0,m]$ the initial law has density bounded by $1/\min(p,1-p)$ relative to the stationary product law. Up to any fixed time $T$ the probability of seeing a constant run of length $R$ in either copy is at most $C_{\lambda,T}(m+1)^2 p^R$, since $p>1/2$. This follows by the stationary union bound at time zero and by counting entrances into the exceptional set using the total rate $O_\lambda(m+1)$ and stationarity.

Without such a run a discrepancy can move by at most $R+1$ at any update (count exit as arrival at $m+1$). The initiating site must lie within $R+1$ places to its left or at its position, or the update must be a boundary input. Indeed an update reaching the discrepancy from farther left would have to search through a longer constant string. Beyond the discrepancy the search for the new position also crosses a constant string. Count all rings in this moving range and both inputs, using the pre-event position until exit. The count $N$ up to $T$ has intensity bounded by $C_\lambda(R+1)$, so $E e^N\le \exp((e-1)C_\lambda(R+1)T)$ by exponential compensation. Hence
$$
 H_m(T)\le C_{\lambda,T}(m+1)^2p^R+
 \exp\left((e-1)C_\lambda(R+1)T-\frac{m+1}{R+1}\right).
$$
Taking $R=\lceil(m+1)^{1/3}\rceil$ gives decay faster than any power. Thus $p_t$ is a probability law on the nonnegative integers. Write $Q_t$ for a variable with this law. All moments are bounded uniformly on $0\le t\le T$.

## 2. Coupling the two pieces

For every $u,w\ge0$ there is a joint law of $A,B$ with respective marginals $Q_u,Q_w$ for which $A+B$ has law $Q_{u+w}$. We will need quantitative information on this coupling.

For independent Bernoulli occupations $\xi$, let $\xi^\rho$ be obtained by keeping each coordinate independently with probability $\rho$ and resampling the rest independently with parameter $p$. For functions of finitely many coordinates,
$$
 \operatorname{Cov}(f,g)=\chi\sum_i\int_0^1
 E\big[\nabla_i f(\xi)\nabla_i g(\xi^\rho)\big]\,d\rho,             \tag{G2}
$$
where $\nabla_i$ is the difference of the function with coordinate $i$ set to one and zero. To check this expand both functions in the orthonormal basis of products of $(\xi_i-p)/\sqrt\chi$ over subsets of indices. Different subsets give zero and an equal nonempty subset of size $d$ contributes its coefficient product times $\int_0^1 d\,\rho^{d-1}\,d\rho=1$.

Use a Bernoulli product indexed by $\mathbb Z\setminus\{0\}$. Define $f_a$ on this product as the conditional probability of a discrepancy at $-a$ after duration $u$ in the reversed, left-moving dynamics with discrepancy initially at zero. Define $g_b$ as the analogous probability at $b$ after duration $w$ in the forward dynamics. Here $a,b\ge0$. More precisely first compute $f_{a,L}$ on $[-a,L]$ and $g_{b,L}$ on $[-L,b]$ with fresh clocks and separate boundary inputs on the upstream sides. In each definition condition only on the initial occupations other than zero. Reversal in stationarity is the reflected dynamics by the marked path calculation of [the characteristic argument](proof.md).

For fixed $a$, the functions $f_{a,L}$ form a bounded martingale as $L$ increases. Averaging over the extra upstream occupations gives the original input law by the stationary output property, with the same input in both copies since there is no discrepancy upstream. The same holds for $g_{b,L}$. Their limits $f_a,g_b$ exist in $L^2$ and almost surely. They are nonnegative, with means $p_u(a),p_w(b)$. In each direction a finite sum over displacements is at most one by realizing the experiments in one interval, since extending the downstream endpoint does not change any earlier occupation. Consequently
$$
           \sum_a f_a=\sum_b g_b=1\quad\text{almost surely},
$$
using also that the means sum to one.

We claim that the desired joint probabilities are
$$
 \Pr(A=a,B=b)=\int_0^1 E[f_a(\xi)g_b(\xi^\rho)]\,d\rho.             \tag{G3}
$$
They have the stated marginals. To check the sum law, fix $j\ge0$ and use a stationary interval $[-L,j+L]$ at times $0,u,u+w$. Condition on the configuration at time $u$. By the Markov property the covariance of $\eta_0(0)$ and $\eta_j(u+w)$ equals the covariance of their conditional means. Use (G2) on these two functions. The first is computed by reversed dynamics and the second by forward dynamics, so only indices $i=0,\ldots,j$ contribute. After shifting site $i$ to zero the two differences are exactly $f_{i,j+L-i}$ and $g_{j-i,L+i}$, because a single changed spin gives the discrepancy experiment. The same shift preserves the joint noise law. Divide by $\chi$ and let $L$ tend to infinity using bounded convergence in the integrated expectations. The result is
$$
                     p_{u+w}(j)=\sum_{i=0}^j\Pr(A=i,B=j-i).
$$
This specifies a coupling of displacement laws. No independence of successive displacements in the original dynamics is required.

## 3. The velocity

The sum law implies that $E Q_t$ is additive and nonnegative, hence linear in $t$. To compute its slope, on $[0,m]$ tilt the initial occupations and both input rates simultaneously to parameter $a$ as in [the characteristic argument](proof.md). The mean signed output through $m$ is $2st\sinh a$. Differentiating at zero, each initial site $i$ contributes $\chi H_{m-i}(t)$, since an initial increase changes the signed output by one exactly upon exit. The input contribution is nonnegative. Inserting a plus input changes the signed output by zero or one and inserting a minus by zero or minus one, by conservation and the single-discrepancy property. The rate derivatives have opposite signs. This calculation follows by Bernoulli conditioning and Poisson insertion, with finite exponential moments on every finite interval. Therefore
$$
               \chi\sum_{j=0}^m H_j(t)\le 2st,\qquad E Q_t\le vt.
$$
Conversely for each fixed $m$ the one-update rates give
$$
 H_m'(0)=(\lambda+s)p^m+(1+s)(1-p)^m .
$$
Indeed the clock of the plus copy at zero or a plus input can send the discrepancy past $m$ if all $m$ sites ahead are plus. The minus copy and minus input give the other term. No other single event can produce exit. Summing these derivatives over $m\ge0$ gives $(\lambda+s)/(1-p)+(1+s)/p=v$. Fatou's lemma for $\sum_m H_m(t)/t$ as $t\downarrow0$ gives the opposite inequality for the slope. This proves $E Q_t=vt$.

## 4. Two consequences of noise averaging

For bounded scalar functions $h,k$ of the two displacements put
$$
 F(\xi)=\sum_a h(a)f_a(\xi),\qquad G(\xi)=\sum_b k(b)g_b(\xi).
$$
These are conditional averages. In particular $\operatorname{Var}F\le\operatorname{Var}h(A)$, and likewise for $G$. On centered functions the noise operator $T_\rho G(\xi)=E[G(\xi^\rho)\mid\xi]$ contracts the $L^2$ norm by a factor at most $\rho$, by the same subset basis as in (G2). The bound extends from finite-coordinate functions by $L^2$ approximation. Integrating $\rho$ in (G3) yields
$$
 |\operatorname{Cov}(h(A),k(B))|\le
 \tfrac12\sqrt{\operatorname{Var}h(A)\operatorname{Var}k(B)}.        \tag{G4}
$$
For $X=A-vu$, $Y=B-vw$ compare their sum with $X+Y'$ where $Y'$ is independent of $X$ and distributed as $Y$. At every $z$ take the two indicators of $X>z$ and $-Y>z$. Their expected squared difference is at least half the corresponding independent value by (G4), since it equals the sum of variances plus the squared difference of means minus twice the covariance. Integrating over $z$ gives
$$
 E|X+Y|\ge \tfrac12 E|X+Y'|\ge \tfrac12 E|X|
$$
by $E Y'=0$. This proves the first part of (G1).

For any fixed $0<\delta<1$, displacement events $C,D$ have the joint bound
$$
 \Pr(A\in C,B\in D)\le
 \delta\min(\alpha,\beta)+(\alpha\beta)^{1/q},
 \qquad \alpha=\Pr(A\in C),\quad\beta=\Pr(B\in D),                \tag{G5}
$$
for some $1<q<2$ depending only on $\delta,p$. The first term bounds the part $\rho>1-\delta$ in (G3). For the rest we verify $\|T_{\sqrt\rho}F\|_2\le\|F\|_q$ for nonnegative $F$. On one site normalize $E F=1$ unless $F$ vanishes. Then $0\le F\le K=1/\min(p,1-p)$ and Taylor's lower bound on $[0,K]$ gives
$$
 \|F\|_q^2\ge 1+(q-1)K^{q-2}\operatorname{Var}F
 \ \ge\ 1+\rho\operatorname{Var}F=\|T_{\sqrt\rho} F\|_2^2
$$
by choosing $q$ sufficiently close to two. The first inequality uses the lower bound $q(q-1)K^{q-2}$ for the second derivative of $x^q$, then convexity of $x^{2/q}$. The one-site bound tensorizes by positivity and Minkowski. In detail, separating one coordinate $x$ and the others $y$, apply the one-site estimate at fixed $y$ after applying the $y$ operator. Bound the resulting $L^2_y(L^q_x)$ norm by the $L^q_x(L^2_y)$ norm by Minkowski, then apply induction for $y$. Finite-coordinate approximation gives the countable version. Since $T_\rho=T_{\sqrt\rho}^2$ and the operator is self-adjoint, Cauchy–Schwarz bounds the remaining integrand by $\|F\|_q\|G\|_q$ for the conditional probabilities of the two events. These are bounded by $\alpha^{1/q}$ and $\beta^{1/q}$, proving (G5).

## 5. Iteration

Take $u=w=t/2$ and use the same centered $X,Y$. For $z\ge0$ put $\alpha(z)=\Pr(|X|>z)=\Pr(|Y|>z)$. By (G5),
$$
 \Pr(\min(|X|,|Y|)>z)\le \delta\alpha(z)+\alpha(z)^{2/q}.
$$
For $z\ge K_\delta(1+M_1(t/2))$ this is at most $2\delta\alpha(z)$ by Markov's inequality, since $2/q>1$ and $K_\delta$ can be chosen arbitrarily large depending only on $p,\delta$. Integrating the tail,
$$
 E\min(|X|,|Y|)^k
 \le K_\delta^k(1+M_1(t/2))^k+2\delta M_k(t/2).
$$
For $a,b\ge0$ there is a finite $C_k$ such that
$(a+b)^k\le(5/4)(a^k+b^k)+C_k\min(a,b)^k$,
by considering the ratio of smaller to larger and using continuity near zero. Choose $\delta$ so that $2\delta C_k\le1/2$. The sum law gives
$$
 M_k(t)\le 3M_k(t/2)+C_{k,\lambda}(1+M_1(t/2))^k .
$$
Apply this to any duration $u\le t$, iterating until the duration is at most one. Every first moment in this iteration is at most $2M_1(t)$ by (G4) and the first part of (G1). The depth is at most $\lceil\log_2(\max(1,t))\rceil$. The bounded-time estimate of §1 and summation of the geometric progression give (G1).
