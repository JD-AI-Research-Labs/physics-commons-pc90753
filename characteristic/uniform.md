# Uniformity for the tilted density

We need the stationary input displacement bound not only at $p$ but at $\rho=p_a$, $a=-n^{-1/3}$, with the **same** Toom clock rates. Use the notation in [the stationary input setup](proof.md). The input rates at $\rho$ are $\alpha=\lambda\rho/(1-\rho)$ and $\beta=(1-\rho)/\rho$. The flux is $j(\rho)=\alpha-\beta$, with derivative
$$
   v_\rho=j'(\rho)=\lambda/(1-\rho)^2+1/\rho^2
                 =(\alpha+\beta)/(\rho(1-\rho)).
$$
We prove that for $n$ sufficiently large and any such $\rho$ (including $p$)
$$
       \sup_{0\le u\le4n} E_\rho|Q_u-v_\rho u|^8\le C_\lambda n^{16/3}. \tag{U1}
$$

## Moment comparison for Toom

The results [G3–G5](gluing.md) and [S1](sharp.md) for the Toom displacement hold uniformly for $\rho$ in a closed interval in $(1/2,1)$ containing $p$ in its interior, using $v_\rho$ in place of $v$. Indeed all estimates for bounded times use only geometric run tails and bounded rates. The countable Bernoulli comparison uses only a lower bound on both one-site probabilities. The reversed dynamics are still a reflection by the marked path argument. The lower bound on the second moment at times in $[1,2]$ uses no change at site zero with probability at least $\exp(-(1+\lambda+\alpha+\beta)u)$ and the velocity bounded away from zero. For the velocity argument in §3 of [gluing.md](gluing.md), varying the log odds by a small increment gives derivative of the signed output mean equal to $(\alpha+\beta)t$. Input contributions again have nonnegative signs. The one-event exit derivatives are now $(\lambda+\alpha)\rho^m+(1+\beta)(1-\rho)^m$, summing over $m\ge0$ to $v_\rho$. This proves the claimed uniformity of the argument, with the loss-free moment bound
$$
    \big(E_\rho |Q_u-v_\rho u|^8\big)^{1/8}
                 \le C_\lambda E_\rho |Q_u-v_\rho u|\quad(u\ge1).
$$

## The TASEP input

The reflected [Balázs–Seppäläinen theorem, (1.4) and (1.5)](https://arxiv.org/pdf/0806.0829#page=3) in [ring.md](ring.md) has a continuous upper constant in the density. Thus the TASEP displacement centered at $(2\rho-1)u$ has $L^2$ norm at most $C_\lambda(1+u)^{2/3}$ uniformly on our compact density interval, using also the bounded jump rates at times below one.

## Transfer to Toom

Apply [the commuting comparison](commuting.md) at the given density $\rho$, evaluating both derivatives in the projections there at $\rho$. The ring limit is taken separately for each $n$, at fixed time, so no ring approximation at times diverging with the ring size is needed. The TASEP input just established holds up to time $4n$. The local monomial tails, their derivatives through degree two, the projection bound and the energy comparison in [exchange.md](exchange.md) use only geometric estimates uniform on the chosen density interval. All the remaining constants are uniform there as well. This gives
$$
             \|Q_u-v_\rho u\|_2\le C_\lambda(1+u)^{2/3}\quad(0\le u\le4n).
$$
Use the Toom moment comparison above and the bounded-time bound to obtain (U1).
