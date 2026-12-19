# What survives a second look at the earlier ENT-Bench experiments?

19 December 2026 · Retrospective analysis of synthetic records · Emergent Necessity Theory

The strongest repeatable result is that several measurements together distinguish simulated success from misleading order. A simpler combination of those same measurements often does even better. The earlier data help identify which errors change, where reuse matters and which hypotheses deserve a trial in a new system.

## Four earlier archives

We recounted all **126** reported test balanced accuracies from the [four source archives][native] using their own saved scores and cutoffs. All agreed within 10⁻¹⁰. Balanced accuracy gives equal weight to the fraction of actual positives recognized and the fraction of actual negatives rejected. A trap is a deliberately misleading negative. The gate takes the weakest of seven measurements. The geometric and arithmetic means combine them in different ways.

We also checked whether a test case had exactly the same seven input numbers as any calibration case in that version. We compared all seven values as parsed floating-point numbers before any rounding and ignored labels. Equal measurements can arise from different simulated events. A matching vector is a reason to check sensitivity, without implying that a test label was used during calibration. The original results stand. We kept the same cutoffs when excluding matches.

| Archive | Test cases with a calibration match | Trap subset with a match | Results before and after excluding matches |
|---|---:|---:|---|
| v0.1 | 41/224 | 8/36 | In Kuramoto, none of 32 matched. The gate kept its **96.88% vs 87.50%** lead over order. In graphs, order won 99.19% vs 88.44%, then 99.11% vs 84.11%. |
| v0.2, six suites | 29/504 | 29/68 | At common cutoffs the gate led the arithmetic mean **86.32% vs 84.81%**, then **87.87% vs 87.29%**. With separate suite cutoffs the geometric score retained 100% in Ising, Kuramoto and reaction–diffusion on 44, 48 and 50 remaining cases. |
| v0.2, five suites | 77/586 | 69/92 | Reaction–diffusion retained **100% vs 97.22%** for order on 40 remaining cases. On graphs order stayed at 100%. Cellular automata had only three positive test cases before exclusion. |
| v0.3 | 71/662 | 61/76 | At common cutoffs geometric and arithmetic scored 88.21% vs 88.19%, then 86.90% vs 88.05%. Their trap errors went from 0 vs 8 to **0 vs 0** on the 15 remaining traps. |
| [v0.4][rows] | **0/2,044** | **0/224** | All 2,044 test vectors are distinct. The composite kept **97.04%** balanced accuracy. Exact calibration-vector repetition cannot explain this result. Shared construction of scores and labels remains relevant. |

**An important qualification to the older trap result.** In v0.3, using the geometric mean avoided eight trap false alarms compared with the arithmetic mean. It also produced five more ordinary false alarms and two more misses. All eight avoided trap errors were on vectors that had appeared in calibration. Fifteen nonmatching traps are too few to claim equivalence. The filter changes the composition of the test set.

**What was new in v0.3?** Its [ZIP][v03] includes a byte-identical copy of the five-suite v0.2 input. Of the 662 test positions, 364 came from those suites and 298 from the new symbolic AI and Wilson–Cowan suites. At the same global geometric cutoff, balanced accuracy was **96.58%** and **77.91%** respectively. This compares different tasks. It cannot isolate the effect of reuse. The order column equals the label on all 900 added rows across splits, so it cannot provide an independent baseline. The symbolic rows contain no language-model observations.

**Why the older percentages differ between reports.** Applying the later v0.4 combination and cutoff to the earlier measurement columns gives [85.30%, 84.72%, 92.61% and 82.58%][transfer] over the four full tables in order. These are retrospective calculations on different tasks, with some reused rows. A separate [noise experiment][noise] found that v0.3 geometric-mean ranking, measured by AUROC, declined from 0.952 to 0.924 when simulated measurement noise rose from 0.02 to 0.20. Eighteen means in the six-suite v0.2 and v0.3 tables can be reproduced with their published schedules. The five-suite v0.2 schedule remains unavailable. Ranking under added noise and classification at a cutoff answer different questions.

## Where the later gain comes from

The [published plan][plan] specified the near-boundary comparison against order. The other comparisons below help interpret it. The [100 draws][draws] use the same simulator. These four groups overlap, and the win counts are comparisons across draws. They are not percentages of cases classified correctly.

| Evaluation group | Composite | Order | Geometric mean | Fitted linear rule | Composite wins vs order | vs geometric | vs linear |
|---|---:|---:|---:|---:|---:|---:|---:|
| Entire test | 96.87% | 87.03% | 97.11% | 97.07% | 100 | 21 | 28 |
| All ordinary cases | 96.70% | 95.12% | 97.07% | 96.72% | 99 | 11 | 48 |
| Ordinary, near the boundary | **81.40%** | 75.51% | **84.09%** | 80.41% | **98** | 6 | 67 |
| Ordinary, farther away | 99.78% | 98.92% | 99.91% | 99.80% | 100 | 9 | 37 |

Each percentage averages balanced accuracy over 100 draws with equal weights. Ties do not count as wins. Only the farther group had ties, 14 against the geometric mean and three against the linear rule.

**The practical gain was mostly fewer false alarms.** Among 30,110 ordinary near-boundary cases, the composite made 5,596 errors and order made 7,374. That amounts to **1,778 fewer errors, a 24.11% relative reduction** in pooled error count. Fewer false alarms contributed 1,698 of those 1,778, or 95.50% of the net reduction. The remaining 80 came from fewer missed positives. The mean balanced accuracy rose by **5.90 percentage points** using unrounded scores. The relative reduction and percentage-point difference measure different effects.

| Near-boundary decisions | False positives | Missed positives | Total errors |
|---|---:|---:|---:|
| Order | 4,752 | 2,622 | 7,374 |
| Composite | 3,054 | 2,542 | 5,596 |
| Geometric mean | 1,758 | 3,037 | 4,795 |
| Fitted linear rule | 4,058 | 1,827 | 5,885 |

**Would weighting the two errors differently make the composite the best choice?** For these pooled cases and fixed cutoffs, no. Let a false positive cost one unit and a missed positive cost r units. To beat the geometric mean requires 3,054 + 2,542r < 1,758 + 3,037r, hence r > 1,296/495 ≈ 2.62. To beat the linear rule requires 3,054 + 2,542r < 4,058 + 1,827r, hence r < 1,004/715 ≈ 1.40. Both cannot hold. This exploratory comparison applies to constant positive costs on this subset. Different operating points, settings or costs require separate tests.

**Correlation is worth reporting with its origin.** On the original 2,044 v0.4 test rows, the composite had Pearson r = 0.89523 with the binary target and r = 0.77445 with order. Its AUROC was 0.99535. Here is the same association with the target for each comparison group, before applying any classification cutoff.

| Original test group | Cases | Composite vs target | Order vs target | Geometric mean vs target |
|---|---:|---:|---:|---:|
| All | 2,044 | 0.89523 | 0.69386 | 0.88150 |
| Ordinary | 1,820 | 0.90295 | 0.86966 | 0.90643 |
| Ordinary, near | 329 | 0.67436 | 0.52820 | 0.69602 |
| Ordinary, farther away | 1,491 | 0.95486 | 0.93158 | 0.95897 |

Removing traps shrinks the composite’s correlation advantage over order, but the advantage is still visible on the harder near-boundary rows. The composite and geometric mean themselves correlate at 0.98493 on the full test. Both use the same seven inputs. These overlapping comparisons count as descriptions of one experiment.

The [generator][generator] uses the same distance from a family boundary to assign the ordinary label and drive noisy measurements. The joint signal is real inside that design. A prospective external test needs measurements taken before a separately observed outcome. The [two receiver tests][receiver] illustrate why history and simpler combinations must remain in that comparison.

## An exact partial result outside ENT-Bench

In the [two-oscillator example][osc], the score at the fixed offset is k/(d²/4 + 1/16). A score strictly above four means k > d² + 1/4 ≥ d because (d − 1/2)² ≥ 0. Thus the score is sufficient for locking in this model. On the [992-case grid][grid], all 298 cases above four locked. The condition captured only 298 of 496 locks, or **60.08%**. Ten distinct scores occurred with both outcomes. A deterministic classifier using only this score must err on at least 12 grid cases. This is a useful one-sided result with a clear mathematical boundary.

## Reproduction

Run [historical_audit.py](historical_audit.py) with Python 3.10 or later, passing the path to the [source checkout][root]. [The output](historical_results.json) includes all original and filtered denominators, confusion counts, cutoffs, per-group comparisons and input digests. The script uses only the Python standard library. For the separate noise and common-aggregation replays, follow the [native archive][native] and [retrospective archive][archive] instructions. This is an internal reanalysis of published numerical records. It supplies no independent peer review, new model inference or physical measurements.

[root]: https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/tree/170fc4de287a0037124dd7eb99d7ed85f9b5ff70
[native]: https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/tree/170fc4de287a0037124dd7eb99d7ed85f9b5ff70/Simulationa/evidence-2026-12-19/native
[v03]: https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/170fc4de287a0037124dd7eb99d7ed85f9b5ff70/Simulationa/evidence-2026-12-19/native/v03.zip
[noise]: https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/170fc4de287a0037124dd7eb99d7ed85f9b5ff70/Simulationa/evidence-2026-12-19/native/projections.csv
[archive]: https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/tree/170fc4de287a0037124dd7eb99d7ed85f9b5ff70/Simulationa/evidence-2026-12-19/archive
[transfer]: https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/170fc4de287a0037124dd7eb99d7ed85f9b5ff70/Simulationa/evidence-2026-12-19/archive/results.csv
[rows]: https://raw.githubusercontent.com/MUESdummy/Emergent-Necessity-Theory-ENT/170fc4de287a0037124dd7eb99d7ed85f9b5ff70/papers/ent-bench-v04/rows.csv
[plan]: https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/652805f66d8b9165ac50afd5dc6166d036763510/papers/ent-bench-v04/confirmation-plan.md
[draws]: https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/170fc4de287a0037124dd7eb99d7ed85f9b5ff70/papers/ent-bench-v04/confirmation.csv
[generator]: https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/170fc4de287a0037124dd7eb99d7ed85f9b5ff70/papers/ent-bench-v04/generator.py.txt#L108-L206
[receiver]: https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/tree/170fc4de287a0037124dd7eb99d7ed85f9b5ff70/Simulationa/evidence-2026-12-19/bench
[osc]: https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/170fc4de287a0037124dd7eb99d7ed85f9b5ff70/docs/integrity-2026-12-16/falsifiers/ENT_falsification_and_prediction.md
[grid]: https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/170fc4de287a0037124dd7eb99d7ed85f9b5ff70/docs/integrity-2026-12-16/falsifiers/results/oscillator_cases.csv
