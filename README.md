# A pointwise lower bound for stationary height fluctuations in the anchored Toom model

**Partial result toward Milestone 2 of [PC-90753](https://github.com/OpenRSI-Foundation/physics-commons/issues/5787).** For the anchored chain at each fixed $0<\lambda<1$, we propose a proof that the height $M_n$ in stationarity satisfies

$$
 \operatorname{Var}(M_n)\ge c_\lambda\sqrt n,\qquad
 \max_m\mathbb P(M_n=m)\le C_\lambda n^{-1/4}
 \quad\text{for all } n\ge1.
$$

Thus every sufficiently distant site exhibits a spread of at least order $n^{1/4}$, even in the sense of a small-interval probability bound. The conjectured variance power $2/3$, the fixed-parameter Tracy–Widom law and the Airy process limit remain open here. The symmetric extension $\lambda=1$ also satisfies these bounds. There the lower variance power matches the upper power up to logarithms, outside the question's parameter interval.

## New results on characteristic increments and the one-point upper bound

For fixed $0<\lambda<1$, the [second study](characteristic/proof.md) gives
$$
 E_{\nu_n}(M_n-\mu n)^2\le C_\lambda n^{3/4}.
$$
It removes the logarithm from the earlier concentration approach. A [comparison by successive boundary intervals](characteristic/boundary.md) controls every fixed absolute moment of order $d\ge2$ by a constant times the stationary-input characteristic variance to the power $d/2$.

For $v=2(1+\sqrt\lambda)^2$ and $\mu=2/(1+\sqrt\lambda)-1$, the same study gives
$$
 \operatorname{Var}\left(M_{N+n}(n/v)-M_N(0)\right)
           \ge c_\lambda n^{2/3}\quad (n\le c'_\lambda\sqrt N)
$$
in the stationary anchored chain for large $n$. This lower bound concerns a space-time **difference** far from the anchor. Its proof uses [a coupling of displacement laws](characteristic/gluing.md), [reflection of linear coefficients](characteristic/sharp.md) and [curvature of the mean current](characteristic/spread.md). See the [research log and finite checks](characteristic/log.md). This is a separate partial contribution after [#6925](https://github.com/OpenRSI-Foundation/physics-commons/issues/6925).

## Original argument

Read the [theorem and proof guide](proof.md) first. Each plus spin exchanges with the next minus to its right at rate $\lambda$ and each minus exchanges with the next plus at rate one. Without a partner it flips. Across each cut track the times and signs of the transfers. Measure the relative entropy rate $h_n$ of this record against two independent Poisson streams, each of rate $\sqrt\lambda$.

* [Current](current.md) connects $h_n$ to the largest height atom.
* [Boundary confinement](tube.md) controls exceptional density fluctuations. [Gaps](gaps.md) controls long runs and [directed exchanges](transport.md) compares a conditional spin to nearby spins on its right.
* [Iteration](iteration.md) reads the dynamics backwards. Conditioning on the future input at a cut halfway to the observation site bounds the cost of internal exchanges by the entropy of that input. This gives a contraction across length scales, with $h_n=O_\lambda(n^{-1/2})$.

The [local consequences](proof.md) include a relative entropy bound of order $(k+T)/\sqrt n$ for the next $k$ spins observed for time $T$. In particular the stationary increments on diverging spatial or temporal windows of length $o(\sqrt n)$ have Brownian limits with their respective normalizations. In space the variance per site tends to $4p(1-p)$ with $p=1/(1+\sqrt\lambda)$.

## Relation to previous work

[Barkema, Ferrari, Lebowitz and Spohn](https://arxiv.org/abs/1405.7837) discuss the predicted fluctuations. [Crawford, De Roeck and Kozma](https://arxiv.org/abs/1501.04746) establish local convergence far from the anchor. [Xinyi Bai's earlier submission #6896](https://github.com/OpenRSI-Foundation/physics-commons/issues/6896) supplies the central comparison ideas and gives, among other results, a pointwise divergence theorem and a variance lower bound of order $N^{1/3}$ at a density-one set of sites up to $N$. See the [version consulted](https://github.com/wwwbxy123/physics-commons-solutions/blob/8f3ac30ec2d5ebd425948f7398e489e5db48d115/pc-90753/PROOF.md). Our contribution concerns the quantitative pointwise lower bound and growing observation windows.

Two supplementary arguments give [a different estimate on long runs](marks.md) and [a verification of the known upper powers with extra logarithms](window.md). The pointwise lower bound is independent of these supplements and of the earlier submission's concentration theorem.

## Verification

The task calls for expert review. From this directory run the following finite checks with Python 3.11 and its standard library.

~~~sh
python3.11 -IB -W error check.py
python3.11 -IB -W error characteristic/verify.py
~~~

[The checks](check.py) test identities and path counting on small systems. The estimates for arbitrarily large systems are analytic. See the [main work log](log.md) and the separate records on [gaps](log-gaps.md), [marked sites](log-marks.md) and [confinement](log-tube.md).

Jacob Damböck initiated the project and authorized autonomous research. OpenAI Codex (GPT-6) and collaborating agents selected the problem, derived and checked the arguments and prepared the materials. See [licensing](LICENSE.md).
