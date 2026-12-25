# Removing the time loss in the displacement estimate

We strengthen [the intermediate-time coupling](gluing.md). With its notation, for each fixed integer $k\ge 8$ and every $t\ge1$,
$$
 M_k(t)^{1/k}\le C_{k,\lambda}M_1(t),\qquad
 \sup_{0\le u\le t} M_k(u)^{1/k}\le C_{k,\lambda}M_1(t).            \tag{S1}
$$
The improvement comes from reflection symmetry in the **linear** component of a conditional mean. Higher-order components need no symmetry.

## 1. Linear coefficients

In (G3) take $u=w$, use $h(a)=a-vu$ and $k(b)=b-vu$ in the notation of §4 there, and denote the conditional means by $F,G$. The identities extend to these square-integrable functions by truncation, since conditional averaging contracts $L^2$. Both means are centered and their squared $L^2$ norms are at most $M_2(u)$. By reflection of the reversed process, $F$ is $G$ with the sites $i$ and $-i$ interchanged for all $i$.

Extend $g_j$ by zero for negative $j$. For any integer $i\ne0$ and integer $j$ define
$$
 c_i(j)= E[(\xi_i-p)g_j(\xi)].
$$
Equivalently, on any stationary interval containing $i,0,j$ we have
$$
 c_i(j)=\frac{1}{\chi}
 E[(\eta_i(0)-p)(\eta_0(0)-p)\eta_j(u)].                          \tag{S2}
$$
For $j\ge0$ this follows by conditioning on the initial occupation at zero and using the single-discrepancy experiment for the difference. Extending the interval upstream beyond the indicated sites supplies stationary Poisson inputs upon averaging, so it leaves the expectation unchanged. For $j<0$ the expectation vanishes by autonomy of prefixes. The same autonomy covers $i>j$.

Translate the whole finite experiment in (S2) by $-i$. Interchanging the two initial factors then shows
$$
                     c_i(j)=c_{-i}(j-i).
$$
Also $\sum_j c_i(j)=0$ since $\sum_j g_j=1$ almost surely. All first-moment sums converge absolutely by $|c_i(j)|\le p_u(j)$ on nonnegative indices. It follows that
$$
 E[(\xi_i-p)G]
     =\sum_j j c_i(j)=\sum_l (l+i)c_{-i}(l)
     =\sum_l l c_{-i}(l)=E[(\xi_{-i}-p)G].
$$
Thus $F$ and $G$ have identical projections onto the span of the centered single-site functions.

## 2. Growth of the second moment

The averaged operator $\int_0^1 T_\rho\,d\rho$ multiplies the degree-$d$ component in the product basis by $1/(d+1)$. In the pairing of $F$ and $G$ the degree-one contribution is nonnegative by §1. The constant component vanishes. The operator norm on all remaining degrees is at most $1/3$. Consequently, for the pair of displacements coupled by (G3),
$$
 \operatorname{Cov}(A,B)\ge -\tfrac13 M_2(u),\qquad
 M_2(2u)\ge\tfrac43 M_2(u).                                      \tag{S3}
$$
The second inequality uses the sum law in (G3). The second moment is uniformly bounded below on $1\le u\le2$. Indeed $p_u(0)\ge e^{-(1+\lambda+2s)u}$ by running just site zero and requiring no clock or input there, so $M_2(u)\ge(vu)^2 p_u(0)$. Iterating (S3) gives a positive lower bound for all $u\ge1$.

## 3. Moment comparison

By §5 of [the coupling proof](gluing.md) and $M_1(u)\le\sqrt{M_2(u)}$,
$$
 M_k(2u)\le3M_k(u)+C_{k,\lambda} M_2(u)^{k/2},\qquad u\ge1 .
$$
Divide by $M_2(2u)^{k/2}$ and use (S3). The coefficient of $M_k(u)/M_2(u)^{k/2}$ is at most $3(3/4)^{k/2}<1$ for $k\ge8$. The ratio is bounded on $[1,2]$ by the bounded-time estimate and the lower bound above. Dyadic iteration gives
$$
              \|D(t)\|_k\le C_{k,\lambda}\|D(t)\|_2\qquad(t\ge1).
$$
Interpolating between $L^1$ and $L^k$ at $L^2$ now gives the first assertion of (S1). The uniform assertion follows from the first inequality of (G1) for $u\ge1$. For $u<1$ use the bounded-time estimate and the resulting positive lower bound on $M_1(t)$ for $t\ge1$.
