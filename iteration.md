# Conditioning on future input and iterating the entropy bound

We prove the stronger bound

$$
                    h_n\le C_\lambda n^{-1/2},\qquad 0<\lambda\le1. \tag{I1}
$$

Here $h_n$ is the relative entropy rate in time of the marked current across the $n$-th cut, relative to the pair of independent Poisson processes of rate $s=\sqrt\lambda$ each. The proof uses (C1)–(C4) of [current.md](current.md), the directed path of (T5) in [transport.md](transport.md), the local inequality (Ga4) of [gaps.md](gaps.md) and the [boundary confinement estimates](tube.md). It does not use a prior estimate for the variance exponent.

Set $l=\lfloor n/2\rfloor$ and let $j$ run from $\lceil3n/4\rceil$ through $n$. We work at large $n$. Constants are uniform in the locations and may depend on $\lambda$. At any fixed observation time take the chain on $[1,2n]$ in stationarity. Let $Y_v$ be the full record of times and signs crossing cut $l$ in the following $v$ units of time. Let $\rho^v$ be the conditional law of the spins on $(l,2n]$ at the observation time given $Y_v$. Write $\rho^v_j$ for its marginal on $(l,j]$. We will average over the record and over $v$ uniform in $[0,T]$, denoting this average by an overline. In particular averaging any one-time state event in this conditional law gives back its original probability. For each fixed $T$, conditioning statements are interpreted almost everywhere.

## 1. The future-input budget

There is a useful improvement over the global bound (T3). With $\mathcal D$ the directed internal exchange sum in (Ga8) on $(l,2n]$,

$$
                 \overline{\mathcal D(\rho^v)}
                    \le h_l+C n/T. \tag{I2}
$$

To prove this, compare the following two path laws of duration $T$.

* Retain the right interval, all marks at its input, and all its actual internal transitions, including single flips. Keep input marks even if they traverse the entire interval.
* In the reference model use the product initial law on the interval, independent Poisson input with rates $s,s$, and the same bulk clock mechanism.

Include in the record the initial spin state and the transition types, distinguishing an input from a clock event. Do not retain inactive clock rings. The law of the first input together with the initial right state has entropy relative to the second of at most $b_l(T)+C n$, by the same argument as (C1). The independent bulk clocks add nothing. Thus the same upper bound holds for the record, also when read backwards including the end state and reversed transitions. In the reverse filtration only the terminal state is given initially. The original starting state is recovered after reading the entire reversed record.

In reverse order use the chain rule for marked jumps including their state changes, as in the likelihood calculation for (C4). Relative entropy is the initial-state entropy plus the integral of the expected sum of the nonnegative terms $a\log(a/b)-a+b$ for reverse rates $a$ and their reference rates $b$. Types can be labeled by the forward pre-state, post-state and acting site or input sign. Types forbidden in the reference have zero true rate. This finite-state calculation uses the conditional jump rates given the observed reverse history. At forward time $T-v$, that history includes the spin state $x$ and the future input record $Y_v$.

For an internal exchange $z\to x$ at forward rate $c$, the true reverse rate for this event is

$$
                       c\,\rho^v(z)/\rho^v(x). \tag{I3}
$$

Indeed condition first on the whole state at the forward time. The likelihood of the future input depends only on the left prefix state. Given the right state and that input record, the rest of the future observed on the right uses fresh independent clocks, so it provides no further information about the past. In the stationary reversal of the full chain the exchange leaves the left state unchanged. Multiplying its reversed flux by the likelihood of $Y_v$ and summing over left states therefore gives exactly (I3). Equivalently, if $w$ is a left state and $K_w$ the law of the input record from that state, the two measures in the ratio are $\sum_w\nu_{2n}(w,z)K_w$ and $\sum_w\nu_{2n}(w,x)K_w$. The conditional densities are positive by full support of $\nu_{2n}$. The reference reverse rate is $c$, since the two states have equal product weight. Using $a\log(a/b)-a+b\ge(\sqrt a-\sqrt b)^2$ gives the contribution $c(\sqrt{\rho^v(z)}-\sqrt{\rho^v(x)})^2$ after averaging over $x$. Sum over exchanges and integrate to prove (I2).

Exactly the same conditioning reasoning on $(l,j]$ bounds $b_j(T)/T$ by the averaged reverse emission cost of (C4) computed with $\rho^v_j$. More precisely, the enlarged reverse history of this shorter record contains the future output at $j$, so conditional Jensen for $\Psi$ bounds the output entropy by this cost. For the last opposite spin in $(l,j]$ the reversed single flip has rate (I3) using $\rho^v_j$ and the forward flip rate $c$. If there is no such spin, the corresponding output could come from a passing input mark. In all cases the total reverse emission intensity is at most $j$ by projection from the reversed full prefix $[1,j]$, whose exit rate is at most $j$. The reverse history used for this projection records no new randomness from the past. All marks at $l$ are determined by the jumps in the full prefix. These facts are why the conditioning is on future input, with length averaged from zero to $T$.

## 2. Two spatial scales

Put $c_0=\min(p,1-p)/4$ as in (T7). Choose $r=\lceil A_\lambda n^{1/3}\rceil$ so that with failure probability at most $n^{-10}$ every length-$r$ interval in $(l,2n]$ has plus fraction within $c_0/4$ of $p$. This is the simultaneous balance estimate in [tube.md](tube.md). Denote this event by $G$. On $G$ every constant run has length less than $r$.

For $i$ among the last $r$ positions through $j$ use $E_{ija}$ from (T5) for each sign. In the conditional law $\rho^v$ take $\mathcal F_{ij}$ to specify the other sites of $(l,j]$, and put $q_i^{ij}=\mathbb P_{\rho^v}(\sigma_i=+1\mid\mathcal F_{ij})$, $z_{ij}=|q_i^{ij}-p|$. For $r\le b\le n/2$ write

$$
 Z_{jb}=\left|\frac{1}{b}\sum_{k=j+1}^{j+b}
                        \mathbf1_{\{\sigma_k=+1\}}-p\right|,\qquad
 A_T=h_l+C n/T.
$$

Applying (T5) to these conditional laws and averaging over $k$ gives

$$
 \sum_{j,i,a}\overline{\mathbb E_{\rho^v}
 \left[\mathbf1_{E_{ija}}
 \left(q_i^{ij}-\frac1b\sum_{k=j+1}^{j+b}q_k^{ij}\right)^2\right]}
 \le C_\lambda b^2 A_T . \tag{I4}
$$

Indeed the reconstruction of $i$ from the last site with sign $-a$ still works, all directed steps are in $(l,2n]$, and the unweighted sum over steps is at most $\mathcal D(\rho^v)/\lambda$. Crucially all the prefixes for fixed $v$ are marginals of the same conditional law. The Jensen bound on the square of the remaining difference to $p$, summed with the same weights, is

$$
 \sum_j\mathbb E_{\nu_{2n}}[(2+L_j) Z_{jb}^2]. \tag{I5}
$$

Here $L_j$ can be taken to be the length of the terminal run in $(l,j]$ alone. The bound follows since $E_{ija}$ is measurable with respect to the conditioning, and the sum of its indicators over $i,a$ is at most $2+L_j$.

For the exceptional part $z_{ij}>c_0$ in (T7) use $b=r$. The difference of the mean of the $q_k^{ij}$ from $p$ is bounded by $c_0/4+\mathbb P(G^c\mid\mathcal F_{ij},Y_v)$. By (I4) and Markov's inequality, the sum of the exceptional probabilities with the indicators is at most $C(r^2 A_T+n r n^{-10})$. Reverse indices farther away, including a possible passing input, cost at most $C n^2\log(2n)n^{-10}$ in total, by the bound on intensities and the length-$r$ balance event.

## 3. Averaging the run weights

For every integer $m\ge1$,

$$
 \sum_j\mathbb E_{\nu_{2n}}[L_j\mathbf1_{\{L_j\ge m\}}]
 \le C_\lambda(r^2 A_T+n e^{-c_\lambda m})+C n^{-8}. \tag{I6}
$$

In fact apply (Ga4) in the return to spins in (Ga8)–(Ga9) to the conditional law $\rho^v$. Use covering intervals of length $8r$ in $(l,2n]$. On $G$ they all have both sign counts bounded below by a fixed fraction and all runs have length below $r$. These are the only properties required of the good event in that argument. Dropping its indicator in each nonnegative balanced contribution gives the bound by the directed cost and the exponential term. The bad event costs at most $(2n)^2$ times its probability. Average over $Y_v,v$ and apply (I2). This proves (I6).

Let $m_0=\lceil C_\lambda'\log(2n)\rceil$ with the constant large enough to make $ne^{-c_\lambda m_0}\le1$. In (I5) the part with $L_j>m_0$ costs at most $C(1+r^2 A_T)$, since $Z_{jb}\le1$. For the truncated weights, summing (I6) with weights $2m$ for $m\le m_0$ bounds the sum of third moments of $(2+L_j)\mathbf1_{\{L_j\le m_0\}}$ by $C(n+m_0^2 r^2 A_T)\le C' n$ for large $T$ since $h_l\le2s$. Meanwhile [the averaged third moment estimate](tube.md) gives $\sum_j\mathbb E Z_{jb}^3\le C n b^{-3/2}$. Hölder with exponents $3$ and $3/2$ therefore bounds (I5) by $C(1+r^2 A_T+n/b)$.

## 4. Closing the estimate

Insert these bounds into (T7), summed over the reverse output costs for all $j$. Send $T$ to infinity at fixed $n$, using (C1) and the definition of $h_j$. Since $h_j\ge h_n$,

$$
 n h_n\le C_\lambda\big[(b^2+r^2\log(2n))h_l+n/b+1\big]. \tag{I7}
$$

Take $b=\lfloor\delta\sqrt n\rfloor$ for a small fixed $\delta>0$. Eventually $r\le b$ and $r^2\log(2n)=o(n)$. Choose $\delta$ and then the lower cutoff on $n$ so the coefficient of $h_l$ after division by $n$ is at most $1/4$. We get $h_n\le h_{\lfloor n/2\rfloor}/4+C'_\lambda n^{-1/2}$. Induction from the finite initial range proves (I1).
