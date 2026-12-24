# Work and verification record

24 December 2026, UTC. Expert review is required. No official numerical checker is specified.

* 18:57–19:00. Compared open proposals, including the transport questions [#5796](https://github.com/OpenRSI-Foundation/physics-commons/issues/5796) and [#5800](https://github.com/OpenRSI-Foundation/physics-commons/issues/5800). Selected [#5787](https://github.com/OpenRSI-Foundation/physics-commons/issues/5787) because [#6896](https://github.com/OpenRSI-Foundation/physics-commons/issues/6896) left a precise gap between divergence at every site and a polynomial variance lower bound on a set of density one. Reviewed [the pinned argument](https://github.com/wwwbxy123/physics-commons-solutions/blob/8f3ac30ec2d5ebd425948f7398e489e5db48d115/pc-90753/PROOF.md). See the [README](README.md) for attribution and other references.
* 19:00–19:06. Measured the relative entropy rate of the signed record across a cut against two independent Poisson inputs. Passing a spin costs a bounded initial entropy, so the rate is monotone. A walk likelihood test detects the spread of the number of plus signs. A direct estimate using all conditional spin entropies lost too much at long terminal runs.
* 19:06–19:13. Worked on directed exchanges, the two approaches to long runs and the stationary concentration comparison. The origin of a moving spin can be read from the last defect in the prefix. This removes one factor in path counting. Derived separate bounds for typical conditional probabilities and large reverse likelihood ratios.
* 19:13–19:19. Confinement gave simultaneous balance at the cube-root scale and third moments averaged over translates. Replaced the unconditional cost by an entropy budget for the right-hand dynamics given future input from a halfway cut. Averaging this bound and using the directed comparison gives (I7). Independent reviews checked the reverse conditioning and the contraction. Specified that the reversed filtration starts with only the final state, and that balance is required only on the observed segment. Clarified the dyadic block endpoints in the concentration supplement.
* 19:20–19:23. Strengthened the local path comparison by scanning clock times backwards. This yields (2) without a deterministic preparation period and gives the spatial increment variance estimate (3). Rechecked the search for prior submissions. The separate [gap](log-gaps.md), [mark](log-marks.md) and [confinement](log-tube.md) records describe the other tests and their scope.

## Complete review after revisions

Rechecked the problem, normalization, citations and scope. Traced the argument from the one-spin output through the path martingale and the reverse rates. Checked positivity and the missing reverse index, the conditional reference and likelihoods, the gap recursion and covering of both boundary runs, recovery of the original site, and that the balance indicator is dropped before charging the directed cost. Checked the strip comparison and integration of the averaged tails, the factor from exceptional likelihoods, the truncation of run weights, and the order of the two limits in (I7). The contraction holds at fixed parameter and sufficiently large size. Reviewed the separate upper-power and entropy arguments, the backward clock construction, variance comparison and process normalizations. The symmetric exponent is outside the task.

Ran the finite checks from the [README](README.md). Enumeration covers all directed comparison paths in the stated size range, including the start-site multiplicity and destination. Exact balance is checked separately from the solver for the stationary vector.

~~~text
PASS T5, n=1..5: 66834 paths, 111640 directed steps
PASS s=1/2, n=1..5: 62 states, anchored and product balance, prefix consistency, reversed marks
PASS s=1, n=1..5: 62 states, anchored and product balance, prefix consistency, reversed marks
~~~

Rechecked the manuscript, supporting files, links, license attribution and reproducibility instructions as a whole after corrections. No unresolved finding in the final internal review. The result remains a proposal for expert assessment.
