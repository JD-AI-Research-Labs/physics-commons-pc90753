# A variance lower bound at the characteristic power

Use the stationary input law $P$ of [the setup](proof.md). The length is $n$, time $t=n/v$, and $Z_n$ is the centered current in the characteristic direction. Use $D_n,g,h_\pm$ from [influence.md](influence.md) and $Q_u,M_j(u)$ from [gluing.md](gluing.md). These two distance variables refer to different experiments. $Q_u$ is the nonnegative displacement of an initial discrepancy. $D_n$ combines responses to spin changes and insertions at the boundary, and takes values in $[0,n]$.

**Theorem.** For $0<\lambda<1$ and all sufficiently large $n$,
$$
             \operatorname{Var}_P Z_n\ge c_\lambda n^{2/3}.
$$

## Matching the two distance laws

Use the same model on $n$ sites at a general time $u\ge0$. Write $\widetilde Z$ for the centered terminal block count minus the signed input. Write $X,U$ for centered initial and terminal counts, $Y,V$ for signed input and output totals, so $\widetilde Z=X-V=U-Y$. Write $A_+=\max(A,0)$. By retention of a single discrepancy as in the [influence proof](influence.md),
$$
 \operatorname{Cov}(\widetilde Z,X)
 =\chi\sum_{i=1}^n\Pr(Q_u\le n-i)=\chi E(n-Q_u)_+ .
$$
Also $\operatorname{Var}X=\operatorname{Var}U=\chi n$ and $\operatorname{Var}Y=\operatorname{Var}V=\chi vu$. Subtracting the two covariance expressions formed from the representations of $\widetilde Z$ gives
$$
 \operatorname{Cov}(\widetilde Z,-Y)
 =\operatorname{Cov}(\widetilde Z,X)+\chi(vu-n)=\chi E(Q_u-n)_+ ,
$$
since $E Q_u=vu$. With $u=t$, adding yields
$$
              V_n:=\operatorname{Var} Z_n=\chi M_1(t).
$$
For $0\le r\le n$, use $u=(n-r)/v$ in the input formula. By stationarity and independent future clocks, the responses to arrivals in this shorter experiment are exactly those for insertions between $r/v$ and $t$ in the longer one. Poisson integration by parts as in the influence argument thus gives
$$
 \int_r^n(h_+(z)+h_-(z))\,dz=2E(Q_{(n-r)/v}-n)_+ .
$$
For initial discrepancies $\int_r^n g(z)\,dz=E(n-r-Q_t)_+$, using linear interpolation between integer endpoints. Consequently
$$
 E(D_n-r)_+=
 \tfrac12 E(n-r-Q_t)_++\tfrac12 E(Q_{(n-r)/v}-n)_+.               \tag{S}
$$
In particular the input term involves a **shorter** time and the same length.

## Curvature forces a large response scale

Let $m=M_1(t)$ for $t=n/v\ge1$. By [the displacement comparison (S1)](sharp.md), $m$ is bounded below by a strictly positive constant. For every integer $k\ge8$,
$$
 g_i\le C_{k,\lambda}\min(1,(m/i)^k),\qquad
 h_\pm(r)\le C_{k,\lambda}\min(1,(m/r)^k)\quad (r>0).
$$
Indeed $g_i=\Pr(Q_t\le n-i)$. For the input terms use monotonicity and the integrated formula above,
$$
 \frac r2 h_\pm(r)\le\int_{r/2}^n(h_++h_-)(z)\,dz
 =2E(Q_{(n-r/2)/v}-n)_+\le C_{k,\lambda}\frac{m^k}{r^{k-1}} .
$$
Here the drift at this shorter time is $n-r/2$ and (S1) is uniform up to $t$.

Apply Cauchy–Schwarz to the jump expansion following [identity (II)](influence.md). For any response event $A$,
$$
 E[|S_{r-}|\mathbf1_A]\le C_\lambda\sqrt{r\Pr(A)}
$$
by independence of the centered score increments. The remainder in the expansion costs at most $V_n=\chi m$. Taking $k=8$ gives
$$
 n\chi(2p-1)
 \le \chi m+
 C_\lambda\left(\sum_{i=1}^n\sqrt i\min(1,(m/i)^4)
 +\int_0^n\sqrt r\min(1,(m/r)^4)\,dr\right)
 \le C'_\lambda m^{3/2}.
$$
The final estimate follows by splitting at $m$. Since $2p-1>0$, this proves the claim. In particular no logarithmic cutoff of the partial scores is required.
