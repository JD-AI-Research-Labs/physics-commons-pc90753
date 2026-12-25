# Moment comparison for the height and transfer to the anchor

Use the stationary input block of length $n$ and duration $t=n/v\ge1$. Write $Z=Z_n$ and $m=M_1(t)=E|Q_t-vt|$ as in [the displacement estimate](sharp.md). Denote the centered initial and terminal counts by $X,U$ and the signed input and output totals by $Y,V$. Then
$$
                  Z=X-V=U-Y,\qquad E Z=0,\qquad E Z^2=\chi m .
$$

We use the response probabilities $g_i$ and $h_\pm(r)$ of [the influence argument](influence.md). For each fixed power $d\ge2$,
$$
        \sum_{i=1}^n g_i^{2/d}
      + \int_0^n \big(h_+(r)^{2/d}+h_-(r)^{2/d}\big)\,dr
       \le C_{d,\lambda}m.                                      \tag{H1}
$$
In fact, take an integer $k\ge8$ with $2k>d$. By the [response bounds](spread.md), the integrands and summands are bounded by $C_{k,\lambda}\min(1,(m/r)^{2k/d})$ at $r$ or $r=i$, respectively. Integrate and sum by splitting at $m$ to obtain (H1).

**Height moments.** We claim that for every fixed $d\ge2$,
$$
                   E|Z|^d\le C_{d,\lambda}m^{d/2}.                 \tag{H2}
$$
Use $f(z)=z|z|^{d-2}$, with $f(0)=0$. Under time reversal and reflection in the stationary input model the quadruple $(X,U,Y,V)$ has the same law as $(U,X,V,Y)$, by the marked path argument in [proof.md](proof.md). This transformation leaves $Z$ unchanged. Hence
$$
 E|Z|^d=E[X f(Z)]-E[V f(Z)]=E[X f(Z)]-E[Y f(Z)] .
$$
For each initial site use the Bernoulli covariance formula, and for each input sign use Poisson insertion. The absolute change of $f$ in either operation is bounded by $C_d(1+|Z|)^{d-2}$ times the indicator of the corresponding response, since the nonzero change of $Z$ has size one. In a Bernoulli comparison the actual value of $Z$ is one of the two forced values. In an insertion comparison it is the value before insertion. Thus, writing $A_i,A_{\pm,r}$ for the response events, the right side is at most
$$
 C_{d,\lambda}\left[
 \sum_i E[(1+|Z|)^{d-2}\mathbf1_{A_i}]
 +\sum_\pm\int_0^n E[(1+|Z|)^{d-2}\mathbf1_{A_{\pm,r}}]\,dr
 \right].
$$
All moments are finite by the separate count and input laws. Hölder and (H1) bound this expression by $C_{d,\lambda}(1+\|Z\|_d)^{d-2}m$. This proves (H2) since $m$ is bounded below for $t\ge1$ by [the displacement comparison](sharp.md).

**Transfer.** From (H2) at $d=4$, uniformly in $a\in\mathbb R$,
$$
 E[(Z-a)^4]\le C_\lambda(m^2+a^4)\le C'_\lambda(E[(Z-a)^2])^2 .
$$
The second moment inequality for the nonnegative variable $(Z-a)^2$ gives
$$
        \Pr((Z-a)^2\ge\chi m/2)\ge c_\lambda>0                     \tag{H3}
$$
since $E[(Z-a)^2]=\chi m+a^2$. Apply the entropy bound for the anchored window law relative to the stationary input law, $D\le C_\lambda n/\sqrt N$, to this event. By Pinsker's inequality its probability in the anchored window stays at least $c_\lambda/2$ whenever $n\le c'_\lambda\sqrt N$ for a sufficiently small fixed $c'_\lambda>0$. Choosing $a=E[Z_{N,n}]$ in (H3) therefore gives
$$
             \operatorname{Var}(Z_{N,n})\ge c''_\lambda M_1(n/v).
$$
In particular the lower bound of order $n^{2/3}$ for the stationary-input variance transfers throughout this range. The upstream distance restriction remains essential here.
