# Earlier ENT-Bench versions • common aggregation check

**Question.** What happens if the July v0.4 final aggregation and cutoff are applied to seven already-computed columns in older synthetic tables? This is a retrospective calculation. The versions use different measurements and targets. The results below cannot establish a trend or be substituted for the original performance of an older method.

> **Reading aid · 24 December 2026.** The "July v0.4 final aggregation and cutoff" is the ENT-Bench composite: the square root of (weakest axis × geometric mean of the seven axes), called working at or above 0.29867. *Retrospective* means calculated on existing tables after their outcomes were known. In the table, "17/72" means 17 of 72 traps were wrongly called working. A *trap* is an example built to look orderly while being labelled a failure. [Glossary](https://emergent-necessity.org/glossary.html#rules).

| Saved input | All rows | Balanced accuracy | Trap errors |
|---|---:|---:|---:|
| v0.1 | 470 | 85.30% | 17/72 |
| v0.2 with six suites | 1,035 | 84.72% | 32/139 |
| v0.2 with five suites | 1,172 | 92.61% | 0/184 |
| v0.3 | 2,072 | 82.58% | 8/244 |
| v0.3 designated test positions only | 662 | 82.99% | 2/76 |

Both v0.2 packages are retained. The six-suite copy carried a (1) filename suffix. v0.3 explicitly reuses the five-suite input. All 1,172 earlier combinations of suite, label, trap and seven axes occur in v0.3 to ten decimal places. The v0.3 test subset also appears in its full table. Do not add the sample sizes or count these as replications.

There are informative failures. In the six-suite archive the transferred rule predicted every cellular automaton positive, with balanced accuracy 50%, while the graph task reached 96.11%. Some older tasks also used the same trajectory summaries to help define a feature and an outcome. For example, the v0.3 symbolic routine used the future stability comparison in its disruption measure. In that routine and the neural-mass routine, the ordinary order comparator was assigned the label. Those columns cannot serve as independent forecasts. A more informative design separates the measured past from the future outcome, as in the [receiver trial](../bench/README.md).

[Source CSV digests](sources.sha256) · [Projected rows, gzip CSV](rows.csv.gz) · [Every suite and count](results.csv) · [Column mappings and calculations](archive.py)

Run `python archive.py` with NumPy and pandas from this directory to reproduce the table from the projection. The projection retains source order, seven numeric axes, label, trap, suite and a split field. The first three have a common archive marker. The mapping is documented in the code. The table uses exactly the v0.4 aggregation and cutoff, without recomputing upstream observations. No human or physical observations are in this archive.
