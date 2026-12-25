# The long exchanges of the TASEP comparison function

We prove (C5) of [the comparison argument](commuting.md) for its particular function $f$ on the stationary Bernoulli ring of length $L$. This is an estimate on a function constructed from left TASEP. No uniform comparison of the two Dirichlet forms on arbitrary functions is assumed.

## 1. Response to raising an interval

Use unwrapped integer indices and initial heights $h_i$ with $h_i-h_{i-1}=\eta_i$ and $h_{i+L}=h_i+K$, where $K$ is the total number of particles. A left TASEP clock at bond $i,i+1$ updates
$$
             h_i\ \longleftarrow\ \min(h_{i-1}+1,h_{i+1})
$$
and likewise at all periodic copies. This increases the height by one on a $01$ pair, with no change otherwise. The total signed current is minus the sum of the height changes over a period.

For $a<b<a+L$ with $\eta_a=0,\eta_b=1$, exchanging these endpoints raises the heights on $[a,b)$ and its copies by one. Use identical left TASEP clocks in the original and modified systems. Define $B_{a,b}(\eta)$ to be the expected sum over one period of the height differences at time $u$, averaged uniformly over $0\le u\le t$. Then
$$
 0\le B_{a,b}\le L,\qquad
 B_{a,b}=(b-a)-\sqrt L\,\big(f(\eta^{a,b})-f(\eta)\big).           \tag{E1}
$$
Indeed the update preserves both height order and the bound of one on the difference. Also $f$ is the conditional expectation given the initial state of the time average of the centered total current $A_u$ for left TASEP. This follows by integrating the instantaneous drift with weight $1-u/t$. The subtracted terms in that current agree because the exchange preserves $K$. Write $B_i=B_{i,i+1}$ on a $01$ pair.

Suppose two initial configurations agree outside the block $[a,b]$ and have the same counts on $[a,i]$ and $[i+1,b]$. Suppose the first has a $01$ pair at $i,i+1$ and the second has occupations $0,1$ at $a,b$. Then
$$
                       B_i(\eta)\le B_{a,b}(\widetilde\eta).       \tag{E2}
$$
To see this align the initial heights outside $[a,b)$, so they also agree at $i$ and all copies. For any fixed sequence of clocks each height at any later time is the minimum of finitely many initial heights plus integer offsets determined solely by the clocks. This follows by iterating the update on the lifted lattice. A single-height raise in the first system increases this minimum exactly if all minimizing indices are copies of $i$. In that case the minimum in the second system is no larger, since the terms indexed by copies of $i$ are unchanged. Every term from outside $[a,b)$ and its copies is still strictly larger. Thus raising the whole indicated interval in the second system increases its minimum too. Average this implication over sites, times and clocks to obtain (E2).

The unconditional cost of the large-interval response satisfies
$$
 E[\mathbf1_{\{\eta_a=0,\eta_b=1\}}B_{a,b}^2]
                \le C(b-a)^2(1+D_T(f)).                          \tag{E3}
$$
Indeed express an endpoint transposition as at most $2(b-a)$ adjacent transpositions. The intermediate configurations have the product law before any conditioning. By translation invariance of $f$, the unconditional mean squared difference across each adjacent bond is $4D_T(f)/L$. Apply Cauchy–Schwarz and (E1).

## 2. A prescribed string near a swap

Let $\mathcal E$ require a particular word on $d+1$ consecutive sites, including a $01$ at $i,i+1$ inside the word, where $1\le d<L$. We prove, uniformly in the word,
$$
 E[\mathbf1_{\mathcal E} B_i^2]\le
                C_\lambda e^{-c_\lambda d}(1+D_T(f)).             \tag{E4}
$$
For $d+1>L/8$ use $B_i\le L$ and the probability at most $p^{d+1}$, since $p>1/2$. Otherwise use lengths $l_j=2^j(d+1)$ for $j=0,\ldots,J$, with $J$ maximal such that $l_J\le L/4$. The two halves at level $j$ are $[i-l_j+1,i]$ and $[i+1,i+l_j]$. Call the level good when the two densities are both within
$$
           \delta_j=\delta\left(1+\frac1{j+1}\right)
                 \quad\text{of }p,\qquad \delta=\min(p,1-p)/8 .
$$
If no level is good then the final level fails, an event of probability at most $4e^{-c_\lambda L}$ by concentration of each half. The crude bound $L^2$ on the squared response suffices on this event.

Fix $j$ and condition on the exterior and the two counts at this level. If the level is good, the conditional probability of $\eta_a=0,\eta_b=1$ at the outermost sites $a=i-l_j+1,b=i+l_j$ is at least $c_\lambda>0$, since the halves are independent uniform arrangements with their fixed counts. By (E2) every value of $B_i^2$ on the required pair is bounded by the conditional expectation of $\mathbf1_{\{\eta_a=0,\eta_b=1\}}B_{a,b}^2$ divided by $c_\lambda$.

On those same good counts the conditional probability of $\mathcal E$ and of $j$ being the first good level is bounded as follows.
* At $j=0$ the probability of the specified word is at most $C e^{-c_\lambda d}$. Among its prescribed sites at least $(d+1)/4$ have the same bit and lie in the same half. Sampling without replacement gives the bound since both bit proportions are bounded away from one.
* At $j\ge1$ a half at the preceding level must have density differing from its present half's density by more than $\delta_{j-1}-\delta_j=\delta/(j(j+1))$. By the sampling-without-replacement Hoeffding bound this costs at most $4\exp(-c_\lambda l_{j-1}/(j+1)^4)$.

Multiply the conditional bound on the response by the corresponding conditional probability bound and integrate. By (E3) the cost at level $j$ is at most a constant times $l_j^2(1+D_T(f))$ multiplied by that probability bound. The sum satisfies (E4), since $2^j/(j+1)^4\ge c\,2^{j/2}$ with some absolute $c>0$. This proof does not treat the exceptional word and the response as independent.

## 3. Summing the exchanges

For a successful jump of length $d$ the word on its $d+1$ sites, in increasing order, is $1^d0$ for $P$ or $10^d$ for $Q$. Perform the swap by $d$ adjacent exchanges of $10$ into $01$, moving the final hole to the left or the first particle to the right, respectively. At each step the *new* configuration has a prescribed word containing $01$ at that step's bond. Before conditioning, each intermediate configuration is obtained by a deterministic permutation and hence has the product law. On the specified initial event use (E1) in the reverse direction of that step. By (E4) the mean squared change of $f$ for the step, multiplied by the event indicator, is bounded by $C_\lambda L^{-1}e^{-c_\lambda d}(1+D_T(f))$.

The full exchange costs at most $d$ times the sum over its $d$ steps by Cauchy–Schwarz. Sum over the $L$ possible positions and all lengths $1\le d<L$. The convergent sum of $d^2e^{-c_\lambda d}$ proves (C5).
