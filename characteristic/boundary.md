# Removing the logarithm at the anchor

We compare the stationary anchored height to the stationary input current on its natural scale. Put $m=M_1(t)=E|Q_t-n|$, $t=n/v$, as in [the displacement estimate](sharp.md). For all fixed real $d\ge2$,
$$
          E_{\nu_n}|M_n-\mu n|^d \le C_{d,\lambda}m^{d/2}.          \tag{B1}
$$
In particular this transfers the variance upper bound of order $n^{3/4}$ **without** a logarithm. This argument uses the single-discrepancy estimates. The elementary survival comparison alone in [upper.md](upper.md) gives a logarithmic loss.

Assume $n$ sufficiently large. Use the stationary input process on $1,\ldots,n$ over $[-4n,0]$. Normalize the left boundary height to zero at time $-t$. Work in units of half the spin height, so the boundary walk $W$ has jumps minus the input signs. Start at time $-4n$ with independent product slopes independent of all clocks and inputs. Denote the centered terminal height by $Z$, subtracting $\mu n/2$. Its law is that of $Z_n$.

## Localization in boundary time

For $R>0$ let $\mathcal F_R$ reveal all initial slopes, all bulk clocks and the inputs within time distance $R$ of $-t$. Put $Z_R=E[Z\mid\mathcal F_R]$. We show that for every integer $k\ge8$,
$$
              \|Z-Z_R\|_2^2\le C_{k,\lambda}m(m/R)^{k-1}.           \tag{B2}
$$

To see this, fix a time $u$ before the terminal observation, $0\le u\le4n$. Let $e_\pm(u)$ be the exit probabilities of the discrepancies from inserting one input of either sign at time $-u$, including immediate passage. By stationarity these are the same in an experiment of duration $u$ with insertion at its start. The general-time covariance formula of [spread.md](spread.md) and Poisson insertion give
$$
 s\int_0^u(e_+(z)+e_-(z))\,dz=\chi E(Q_u-n)_+.
$$
Since $EQ_u=vu$ and $\chi v=2s$,
$$
 s\int_0^u(2-e_+(z)-e_-(z))\,dz=\chi\{n-E(n-Q_u)_+\}.
$$

Inserting after the normalization time changes $Z$ by one in absolute value exactly on exit. Inserting before it changes $Z$ by one in absolute value exactly on **retention**, since the subtracted input in the formula for $Z$ starts at $-t$. The integral of the expected squared differences against the two input rates outside the revealed interval is therefore at most
$$
             \chi E(Q_{t-R}-n)_+ +\chi E(n-Q_{t+R})_+,
$$
where a term is omitted when its corresponding interval is empty. The second term uses the difference of the retention formula at $4n$ and $t+R$. By (S1), $\sup_{u\le4n}E|Q_u-vu|^k\le C_{k,\lambda}m^k$. Indeed divide any such $u$ into at most $\lceil4v\rceil$ equal pieces of duration at most $t$, and use the sum law (G3) and Minkowski successively. Both positive parts require deviation at least $vR$. This gives the right side of (B2).

For completeness this integrated squared difference bounds the expected conditional variance by the Poisson Poincaré inequality. Here it follows directly by subdividing the hidden input intervals into short cells and using independent resampling in each cell. The variance is bounded by half the sum of expected squared resampling differences by the martingale difference decomposition. For a cell of mean count $a$, two or more marks in the old and new copies together contribute $O(a^2)$ since every insertion or deletion costs at most one. For one mark, the two resampling directions cancel the factor one half, giving the rate integral of the expected squared insertion difference with this cell originally empty, times $e^{-2a}$. Removing that conditioning and the exponential costs $O(a^2)$ as the insertion difference is bounded. Refining the partition proves the asserted bound.

## Conditioning by scales

Take $b=\lceil\sqrt m\rceil$. For the event $\mathcal E$ that $W\ge-b$ throughout the interval, let $L_R=\Pr(\mathcal E\mid\mathcal F_R)/\Pr(\mathcal E)$. We claim that
$$
                      \|L_R\|_2\le C_\lambda(1+R/m).             \tag{B3}
$$
The same holds for $W\le b$. On either side of $-t$ read outward, $W$ is a symmetric walk of total rate $2s$, independent of the other side. Its survival probability over duration $T$ started at an integer $a\ge0$ above the absorbing threshold (survival includes zero) is comparable with
$\min(1,(a+1)/\sqrt{1+T})$.
Indeed after $j$ jumps reflection gives the probability that a simple symmetric walk ends in $[-a,a+1]$. The upper bound follows from the largest binomial atom. For the lower bound sum the atoms of the correct parity within distance $\sqrt j$ of zero in this interval, using Stirling's bounds. Conditioning on the Poisson count gives the estimate, using the exponential lower tail for the upper bound and Markov's inequality for the lower bound.

For each side $T$ is a fixed positive multiple of $n$ and $m\le 2n$. Hence the unconditional survival probability on that side is at least $c_\lambda\sqrt{m/n}$. When $R\le T/2$ the conditional probability is bounded by $C_\lambda(b+1+|W(-t\pm R)|)/\sqrt n$ with the sign for that side. The $L^2$ norm of the ratio is at most $C_\lambda(1+\sqrt{R/m})$, since the endpoint has variance $2sR$. For $R>T/2$ the bound one on the conditional probability gives the same estimate. Multiply the two norms using independence to get (B3).

By [the height moments (H2)](height.md) and Jensen, $\|Z_R\|_q\le C_{q,\lambda}\sqrt m$ at every fixed $q\ge2$. For the first scale $R=m$, Hölder and (B3) give $\|Z_m\|_{L^d(\mathcal E)}\le C_{d,\lambda}\sqrt m$, where the norm uses the probability law conditional on $\mathcal E$. Double $R$ until the full interval is revealed. At each step, by interpolation between $L^2$ and $L^{4d}$, with $\theta=1/(2d-1)$,
$$
 \|Z_{2R}-Z_R\|_{2d}
 \le C_{k,d,\lambda}\sqrt m\,(m/R)^{(k-1)\theta/2}.
$$
By (B3), the conditional $L^d$ norm of this difference is at most its $L^{2d}$ norm times $C_\lambda(1+2R/m)^{1/d}$. Choose $k$ so that $(k-1)\theta/2>1/d$. Summing the geometric series yields
$$
                     E[|Z|^d\mid\mathcal E]\le C_{d,\lambda}m^{d/2}.
$$

## Comparison

Add the constant $b$ to the entire comparison height. On $\mathcal E$ it dominates the anchored chain started with the same initial slopes and using the same bulk clocks, by the height comparison in [upper.md](upper.md). That chain is independent of the boundary event. Consequently the positive part of its centered terminal height in half units has $d$th moment at most $C_{d,\lambda}m^{d/2}$ by the conditional estimate. Use $W\le b$ and subtract $b$ to treat the negative part. Coupling to the stationary anchored law costs at most $C_d n^d e^{-c_\lambda n}$ by the same ordered-clock argument as in [upper.md](upper.md). This proves (B1), enlarging the constant to include small sizes.
