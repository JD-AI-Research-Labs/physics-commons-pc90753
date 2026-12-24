# A directed comparison for the reversed rates

We sharpen the estimate in [Current, Section 3](current.md) by using the extra spins to the **right** of a cut. The proof here uses (C1)–(C4) only. It also shows why the potentially large flux from long homogeneous runs need not be paid once per possible starting position.

Let $p=(1+\sqrt\lambda)^{-1}$ and $\mu=2p-1$. Suppose $H\ge 1$ is such that

$$
 \nu_{2n}(\mathcal G^c)\le n^{-5},\qquad
 \mathcal G=\{\max_{j\le2n}|M_j-\mu j|\le H\}. \tag{T1}
$$

We work for large $n$ and $H\le c_\lambda\sqrt n/\log(2n)$, with a sufficiently small fixed constant. We claim

$$
 \sum_{j=1}^n h_j \le C_\lambda\sqrt n\,H . \tag{T2}
$$

All probabilities in the proof refer to $\nu_{2n}$ unless otherwise specified. The prefix laws are exact. Write $\pi=\pi_{2n}$ and $f=d\nu_{2n}/d\pi$.

## Available costs

For an active site $u$, let $x^{u}$ here mean the state after the full legal clock move starting at $u$ in configuration $x$. To avoid confusion, denote transposition of two specified sites instead by $x^{[i,k]}$. Put

$$
 D_u=\sum_{x:\,\text{partner at }u\text{ exists}}\pi(x)
             \big(\sqrt{f(x^u)}-\sqrt{f(x)}\big)^2,\qquad
 \sum_u D_u\le 2\sqrt\lambda/\lambda . \tag{T3}
$$

For the inequality use the entropy argument of [Bai, (5.1)–(5.2)](https://github.com/wwwbxy123/physics-commons-solutions/blob/8f3ac30ec2d5ebd425948f7398e489e5db48d115/pc-90753/PROOF.md). Indeed test anchored stationarity by $\log f$ and use $a\log(b/a)\le b-a-(\sqrt b-\sqrt a)^2$. The full rate-weighted sum of squares is bounded by the pairing of $f$ with $\pi L_{\rm anc}$. Adding two boundary streams of rate $\sqrt\lambda$ each preserves $\pi$, by iteration of the one-spin construction in (C1), including independence from past output at each step. Hence $\pi L_{\rm anc}\le 2\sqrt\lambda\,\pi$ componentwise. Discarding single flips and using the minimal rate $\lambda$ proves (T3).

Also, with $L_j$ the run length at the right end of prefix $j$,

$$
 \sup_j\mathbb E L_j\le C_\lambda. \tag{T4}
$$

In fact (C1) bounds the one-unit-window relative entropy by $2\sqrt\lambda$. Test it with the total number of output marks. By the Poisson exponential moment, the expected count is at most $2\sqrt\lambda+2\sqrt\lambda(e-1)$. Its conditional instantaneous forward rate is at least $\lambda L_j$. Stationarity gives (T4).

## Comparing a conditional spin to future sites

Fix an integer $b\le n$, and consider $j\le n$, $i\in[\max(1,j-b+1),j]$, $a\in\{+1,-1\}$. Define

$$
 E_{ija}=\{\sigma_{i+1}=\cdots=\sigma_j=a\},\qquad
 \mathcal F_{ij}=\sigma(\sigma_l:1\le l\le j,\ l\ne i),\qquad
 q_l^{ij}=\mathbb P(\sigma_l=+1\mid\mathcal F_{ij}).
$$

The event is sure if $i=j$. For $k>j$,

$$
 \mathbb E\big[\mathbf1_{E_{ija}}(q_i^{ij}-q_k^{ij})^2\big]
 \le\sum_x\pi(x)\mathbf1_{E_{ija}}(x)
               \big(\sqrt{f(x)}-\sqrt{f(x^{[i,k]})}\big)^2. \tag{T5}
$$

Indeed condition on $\mathcal F_{ij}$ and compare the two conditional laws interchanged at $i,k$. Their conditioning variables coincide and the one-event probability difference is bounded by total variation, in turn at most the square root of the squared Hellinger sum with no factor $1/2$. Integrate and use product symmetry under that transposition.

Sum (T5) over $j,i,a$ in these ranges and average over $k=j+1,\ldots,j+b$. We claim that the result is at most $C b^2\sum_u D_u$. On the right one may double the part where $x_i=a$, $x_k=-a$ because equal spins give zero and the summand is invariant under transposition. List the sites of sign $-a$ in $(i,k]$ as $v_1<\cdots<v_d=k$, and set $v_0=i$. All the listed sites lie strictly to the right of $j$. Move successively from $v_l$ to $v_{l+1}$, $0\le l<d$, by a clock at $v_l$. The moving spin is $a$, all sites it skips are $a$, and each move is legal. The intermediate configuration before a step is $z=x^{[i,v_l]}$ with the first configuration equal to $x$. The final one is $x^{[i,k]}$. The reference mass is unchanged. By telescoping, a cost on the right of (T5) is at most $b$ times the sum of step costs.

For fixed $j,a$, a directed step with state $z$ and clock $u$ has at most $b$ possible preimages including the choice of destination $k$. If $u\le j$ it is the first step, $i=u$, $x=z$. Otherwise $i$ is the **last site of sign $-a$ through $j$ in $z$**, so $x=z^{[i,u]}$ is recovered uniquely. In both cases only $k$ remains, with at most $b$ choices. This count avoids a further factor from the sum over possible starting sites. The averaging over $k$ cancels this multiplicity, and the step sites lie between $j-b+1$ and $j+b$. Thus their averaged cost for fixed $j,a$ is at most $2b\sum_{|u-j|\le b}D_u$, proving the claim by summation.

Define $z_{ij}=|q_i^{ij}-p|$ and $r_{ij}=\mathbb P(\mathcal G^c\mid\mathcal F_{ij})$. The mean plus fraction on $(j,j+b]$ differs from $p$ by at most $H/b$ on $\mathcal G$. Conditioning this statement bounds the difference of the mean of the $q_k^{ij}$ from $p$ by $H/b+r_{ij}$. By Jensen, (T3), (T5) and the preimage count,

$$
 \sum_{j,i,a}\mathbb E\left[\mathbf1_{E_{ija}}
                 (z_{ij}-H/b)_+^2\right]\le C_\lambda(b^2+nb\,n^{-5}). \tag{T6}
$$

Here $\mathbb E r_{ij}^2\le n^{-5}$. The sum of the probabilities of the events in (T6) is at most $\sum_{j=1}^n\mathbb E(2+L_j)\le C_\lambda n$ by (T4).

## Paying for large likelihood ratios only at the shorter scale

Choose $c_0=\min(p,1-p)/4$ and $b_0=\lceil 4H/c_0\rceil$. For the reverse intensity $a_+$ of (C4), the event identifying the index $i$ consists of $E_{ij,+}$ and $\sigma_i=-1$. On this event the rate is $\lambda q_i^{ij}/(1-q_i^{ij})$. Similarly the rate $a_-$ is $(1-q_i^{ij})/q_i^{ij}$ on $E_{ij,-}$ and $\sigma_i=+1$. The rates are $\sqrt\lambda$ at $q_i^{ij}=p$. Integrating over $\sigma_i$ conditionally, the contribution for each $i,a$ is bounded by

$$
 C_\lambda\mathbb E\left[\mathbf1_{E_{ija}}
   \left(z_{ij}^2+\log(2n)\mathbf1_{\{z_{ij}>c_0\}}\right)\right]. \tag{T7}
$$

For $z_{ij}\le c_0$ use Taylor's theorem for $\Psi$ on a compact positive interval. Outside, use the rate bound $n$ inside the logarithm and the cancellation of the denominator of the rate with the conditional probability of the indicated sign.

Use (T7) only for the last $b_0$ possible indices, including all positions if the prefix is shorter. Farther indices require a homogeneous string of length $b_0$, impossible on $\mathcal G$ since $(1-|\mu|)b_0>2H$. With (C4) the total cost of those indices is at most $C_\lambda n^2\log(2n)n^{-5}$. When no reverse index exists, the missing rate costs just $s$. This contributes at most $C_\lambda(b_0+n n^{-5})$ by the same reasoning for $j\ge b_0$.

For the exceptional event $z_{ij}>c_0$ in (T7), use (T6) with $b=b_0$, where $H/b\le c_0/4$. For the quadratic term use the larger $b=\lceil n^{1/4}\sqrt H\rceil$, which is between $b_0$ and $n$ for sufficiently large $n$ under the stated restriction on $H$. Enlarge the nonnegative sum accordingly. By (T6) and (T4) this costs at most $C_\lambda(b^2+nH^2/b^2)$. In total,

$$
 \sum_{j=1}^n h_j
 \le C_\lambda\big(1+b_0^2\log(2n)+b^2+nH^2/b^2\big)
 \le C_\lambda'\sqrt n\,H.
$$

This proves (T2). In particular there is no logarithmic loss beyond the one in the input window.
