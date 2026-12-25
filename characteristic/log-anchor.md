# The variance exponent at the anchor

## Scope and dependencies

The target is Milestone 2 of [PC-90753, issue #5787](https://github.com/OpenRSI-Foundation/physics-commons/issues/5787). We address every fixed $0<\lambda<1$. See [Barkema, Ferrari, Lebowitz and Spohn](https://arxiv.org/abs/1405.7837) for the conjecture and [Crawford, De Roeck and Kozma](https://arxiv.org/abs/1501.04746) for background. The submissions found were [Xinyi Bai, #6896](https://github.com/OpenRSI-Foundation/physics-commons/issues/6896) and [our #6925](https://github.com/OpenRSI-Foundation/physics-commons/issues/6925). The first supplies the comparison framework and the second proves an earlier lower bound. The two-sided estimate here does not require the entropy iteration of #6925.

The [previous extension](https://github.com/JD-AI-Research-Labs/physics-commons-pc90753/tree/5f5e6dfab44becb3b752053dc1d464be83d4896f/characteristic) proved bounds on characteristic increments far from the anchor. It supplied a displacement coupling and a transfer of bounds on stationary moments to the anchored chain. All files used from it are included unchanged in this directory.

* Use the stationary marked-path construction in [proof.md](proof.md). The displacement results [gluing.md](gluing.md) and [sharp.md](sharp.md) imply comparison of higher moments. The response definitions and covariance identities in [influence.md](influence.md) and [spread.md](spread.md) imply the response bounds. These give (H2) in [height.md](height.md). The entropy transfer in that file is unnecessary here.
* Use [ring.md](ring.md), [commuting.md](commuting.md) and [exchange.md](exchange.md) to get the upper bound on the displacement. The external input is [Balázs and Seppäläinen, equations (1.4) and (1.5)](https://arxiv.org/pdf/0806.0829#page=3), with their right rate one, left rate zero, moment two and reflection. Use the anchored comparison from the last section of [upper.md](upper.md) in [boundary.md](boundary.md), which uses (H2). Together these imply the upper bound at the anchor. The older moving average estimate [moment.md](moment.md) is not needed.
* Use the compact-density version [uniform.md](uniform.md) in [shift.md](shift.md). The latter uses only the **upper** bound from [anchor.md](anchor.md), proved before the lower-bound argument. The order property and [path lemma](limit.md) force a random time shift under the contrary hypothesis, contradicting (R3).

## Work and revisions, UTC

* 22:55–23:07, 25 December 2026. Investigated a comparison to nearest-neighbor exclusion. Matching the second derivative of the current suffices to control the remaining local term through pair exchanges. A direct argument with a crude length cutoff in the energy estimate could cost logarithms. A monotone interval comparison for the particular TASEP function controls long runs without this cutoff.
* 23:07–23:13. Checked the current identity with its distant-cut term, the two tilted commutators, the stationary time reversal and the contribution of the symmetric part of the auxiliary generator. For the anchored lower bound considered tracing visits to levels of the difference from a stationary input solution. Positive drift on the rescaled window prevents witnesses from escaping to infinite time. Equal average counts must be converted into a pathwise restriction.
* 23:13–23:17. Used capped downward crossing counts on intervals between past maxima and a pathwise clock measured by completed ranges. A second derivative with a centered input score detects the discrepancy with any independent delay. Localize the score about the characteristic input time. Checked the opposite signs for insertion before and after that time. Only finite-dimensional convergence of the anchored differences is needed. Made the conditioning on all bulk clocks explicit. Replaced an auxiliary comparison of two TASEP densities by the explicit continuity statement in the reference. Clarified the two count projections in (C4).
* Final review after these changes. Checked the target and prior work, marked paths and all steps and dependencies above anew. Recomputed the signs, factors of two, degree cancellations, upper comparison for the long exchanges, current centering and density derivative. Checked compactness of witnesses, removal of skipped excursions, intrinsic time and stationarity of the delay, uniform integrability of the mixed moment and the averaged time claim. Tested small rings, including sectors with one or two holes, and the one-site order rule. Compared the statements, citations, files and code. No further finding.

## Reproduction

From the repository root run

~~~sh
python3.11 -IB -W error check.py
python3.11 -IB -W error characteristic/verify.py
python3.11 -IB -W error characteristic/verify_commuting.py
~~~

Both [earlier diagnostics](log.md) passed again. The [new program](verify_commuting.py) gave

~~~text
Local difference updates / changed and unchanged: 16 16
Tilted commutator rows: 2032
Conditional response pairs: 29198
~~~

It checks every combination of occupations, sign and mark type locally, then Laurent coefficients of both commutators and the interval comparison on rings of length 3 through 9 with up to 12 independent uniform TASEP clock choices. The results are finite checks. The proofs of the asymptotic statements are analytic and require expert review. No official checker is specified. We make no claim to a limiting probability distribution.
