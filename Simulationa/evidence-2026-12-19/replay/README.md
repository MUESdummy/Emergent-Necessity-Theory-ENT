# ENT-Bench v0.4 • original generator and fixed-rule replay

## Reproducing ENT-Bench v0.4 · 19 December 2026

[Technical report](https://emergent-necessity.org/papers/ent-bench-v04/) · [Read on GitHub](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/170fc4de287a0037124dd7eb99d7ed85f9b5ff70/papers/ent-bench-v04/paper.md) · [PDF](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/170fc4de287a0037124dd7eb99d7ed85f9b5ff70/papers/ent-bench-v04/ENT-Bench-v0.4-Reproducibility.pdf) · [5,110 synthetic rows](https://raw.githubusercontent.com/MUESdummy/Emergent-Necessity-Theory-ENT/170fc4de287a0037124dd7eb99d7ed85f9b5ff70/papers/ent-bench-v04/rows.csv) · [Code and checks](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/tree/main/papers/ent-bench-v04/) · [Results in JSON](https://emergent-necessity.org/papers/ent-bench-v04/results.json)

The recovered generator reproduced the archived CSV byte for byte. **Does combining measurements help close to a simulated transition, even without misleading examples?** In a [test specified before 100 new draws](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/tree/652805f66d8b9165ac50afd5dc6166d036763510/papers/ent-bench-v04/), the seven-axis score beat order alone on 98 draws. Mean balanced accuracy near the boundary was **81.40% versus 75.51%**. A simpler geometric mean reached **84.09%**. These are classifications inside one simulator. The [separate SERI check](https://emergent-necessity.org/papers/ent-bench-v04/seri_check.json) reproduced 64 paired calculations on stored AI records. Its ability to forecast failure remains open.

> **Reading aid · 24 December 2026.** "Seven-axis score", "Structurist composite" and "composite" are one rule, stored in the column `S_structurist`. "Order" is the single measurement of how regular a system looks. A *trap* is an example built to look orderly while being labelled a failure. A *seed* is the starting number for the program's random choices, and a *draw* is one fresh run with a new seed. [Glossary](https://emergent-necessity.org/glossary.html) · [The scoring rules compared](https://emergent-necessity.org/glossary.html#rules).

**Correction to the earlier recount, 19 December 2026.** The source ZIP does include the generator in `src/generate_ent_bench_v0_4_reference_slow.py`. An earlier review relied on an incomplete extract and a package note. Its missing-generator conclusion was wrong. The original file SHA-256 is `dad8ffb40a77dd90c2554ce471474c6f86ec086a8714b22bebdd522ff37a1c82`. The package manifest also listed its own checksum incorrectly. The other 45 listed entries matched. We supply the [numerical section](generator.py), original lines 11–206 with required imports and without the file-writing setup. It recreates all 5,110 CSV rows byte for byte. SHA-256 for that CSV is `e8c78c3e2e03e0a40cd8cb34081723661c09f95e571176eb8cc2c151d74c4f10`.

## How much is reproducible?

A system can repeat itself perfectly and still be useless. ENT-Bench includes deliberately misleading negative examples called traps. On the original 2,044 test positions the order measure flagged 223 of the 224 traps as successes. The seven-axis score flagged one. This is the clearest demonstration of the design's intended use.

| Test measure | Balanced accuracy | Trap errors / 224 |
|---|---:|---:|
| Structurist composite | 97.04% | 1 |
| Strict geometric mean | 96.69% | 0 |
| Minimum | 96.40% | 0 |
| Arithmetic mean | 95.24% | 30 |
| Control parameter | 88.47% | 104 |
| CRD score | 86.64% | 224 |
| Order parameter | 86.60% | 223 |

> **Reading note · 24 December 2026.** "Strict geometric mean" in this table is the geometric mean of five axes (`S_strict_geo`). Coherence and modal tightness are left out. The [ENT-Bench report](https://emergent-necessity.org/papers/ent-bench-v04/) lists the geometric mean of all seven axes (`S_geo`) at 96.73% with five trap errors. Both rows are correct. They are different rules. "Minimum" is the rule other pages call the gate. The helper mentioned below is a third formula and did not produce this table. [Two similar labels](https://emergent-necessity.org/glossary.html#note-geometric-labels) · [Three seven-measure scores](https://emergent-necessity.org/glossary.html#note-three-scores).

The composite is the square root of the product of the minimum and the geometric mean across the seven axes. Floor each axis at 0.000001 for the geometric mean only. The minimum retains zeros. Calibration takes the first maximum of balanced accuracy over 97 quantiles from 0.02 through 0.98. The cutoff was 0.29867192887087274. The test result is (716/740 + 1269/1304)/2 = 0.9703635384. Removing traps from the evaluation gives 96.80% versus 94.60% for order. Traps explain much of the gap. The strict version drops two direct axes but retains coherence inside efficiency.

**What the code resolves.** The separate helper that blends the minimum and geometric score with 55/45 weights and handles near-zero inputs differently would change 15 test decisions at the fixed cutoff. Its CRD convention differs on 4,849 full-table rows at tolerance 1e-10. We use the generator convention because it recreates the archived table. No alternative equation or recalibrated threshold is substituted.

## Why this works in the simulation

Of 5,110 rows, 4,550 ordinary labels use a control at or above a family boundary. Their measurements are noisy functions of the same margin, including a sigmoid with scale 0.075. The other 560 are negatives with specially constructed measurements. Nothing requires the scoring function to read the label. Nonetheless its inputs and the target share a designed cause. Suite names indicate parameter choices. The code does not run eight different physical theories. Of 57 suite–family combinations, 37 are ordinary and 20 are trap groups. There are 56 unique family strings. They recur across the 2,044 calibration, 1,022 validation and 2,044 test positions.

On the test positions, the score has Pearson r = 0.8952 with the binary generated target and r = 0.7745 with order, with AUROC 0.99535. These are three different descriptive statistics. When calibrating on all other suites and testing each omitted suite, the eight equally weighted accuracies average 96.83%. Leaving out each two-class family within its own suite gives 96.51% averaged over 37 eligible folds. Negative-only trap families are ineligible for that calculation. Both procedures reuse the original data and recalibrate within folds. See the [additional descriptive checks](comparisons.json).

## Fifty new draws, original cutoffs

The [local design](plan.md) followed inspection of the original seed 8404. The local hash is not an external time stamp. We fixed all cutoffs, including a linear combination fitted once by least squares on the original calibration positions. We then repeated the same generator using seeds 8405–8454. We kept every result.

| Model | Mean test balanced accuracy | Mean traps called successes |
|---|---:|---:|
| Composite | 97.03% | 2.16 |
| Geometric mean | 97.18% | 2.98 |
| Strict geometric mean | 97.17% | 0.58 |
| Fitted linear combination | 97.16% | 0.02 |
| Arithmetic mean | 95.60% | 25.1 |

The composite range was 96.21–97.88%. It beat each separate axis on all 50 draws. The strongest single axis on average, efficiency, reached 94.43% and itself combines several inputs. The composite won 15 of 50 against the geometric mean and 17 against the fitted linear rule. With labels shuffled inside each suite its mean dropped to 50.16%. Order alone averaged 222.78 false alarms among 224 traps. This supports combining information in this construction. It leaves the special value of this particular combination unresolved.

[All metrics](summary.json) · [All 900 predictor–seed results](replicates.csv) · [Fixed-cutoff transfer to two receivers](../bench/README.md) · [Earlier versions](../archive/README.md)

## Reproduce

In this directory, use Python 3.12.16, NumPy 2.3.5 and pandas 2.2.3 for the archived CSV byte check. Choose an unused directory. The first command emits the original CSV and the full audit including every repeat. Last digits of fitted weights can depend on the numerical library.

```sh
python run.py new_run --repeat > reproduced.json
python comparisons.py new_run > new_comparisons.json
```
