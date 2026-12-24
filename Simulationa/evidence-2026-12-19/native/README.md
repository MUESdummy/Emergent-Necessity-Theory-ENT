# What the early ENT-Bench scores showed

19 December 2026 • Retrospective audit of synthetic experiments

The early scores sometimes distinguished working systems from frozen or repetitive ones better than a single measure of order. Other tests favored ordinary measures. We applied each archive’s **own recorded cutoffs** to its original test rows. All 126 balanced accuracies matched within 1e-10. These are separate from later experiments that apply the v0.4 composite to old data.

Balanced accuracy averages the fractions correctly classified among positives and negatives. A trap is an intentionally misleading negative. Gate means the smallest of seven measurements. Geometric means their geometric aggregation. CRD measures aspects of response to perturbation. Its implementation and the input measurements vary by version.

> **Reading aid · 24 December 2026.** v0.1 to v0.4 are successive versions of ENT-Bench, the program that generates the made-up systems. Their inputs and targets differ, so the rows below are not a progress curve. CRD stands for Counterfactual Regime Divergence, the share of small disturbances after which a system ends up in a different final state. *Held-out* rows were kept aside and not used to set a cutoff. A *suite* is one parameter setting of the generator, named after a well-known kind of model. [Glossary](https://emergent-necessity.org/glossary.html#ent-bench) · [Study codes](https://emergent-necessity.org/glossary.html#study-codes).

## Decisions on held-out seeds

| Source and test scope | Test size | Gate | Geometric | CRD | Other comparison |
|---|---:|---:|---:|---:|---|
| v0.1 graph | 164 | 88.44% | 87.46% | 59.98% | Order 99.19% |
| v0.1 Ising | 28 | 92.86% | 92.86% | 64.29% | Order 90.48% |
| v0.1 Kuramoto | 32 | 96.88% | 96.88% | 81.25% | Order 87.50% |
| v0.2 six suites, common cutoff per score | 504 | 86.32% | 85.01% | 63.89% | Arithmetic mean 84.81% |
| v0.3 seven suites, common cutoff per score | 662 | 83.29% | 88.21% | 73.68% | Arithmetic mean 88.19% |
| v0.3 symbolic AI, separate cutoff per score | 262 | 88.94% | 80.31% | 58.03% | Arithmetic mean 77.35% |

In six-suite v0.2 the gate mislabeled 14 of 68 traps, compared with 46 for CRD. In v0.3 the geometric score rejected all 76 test traps while the arithmetic mean missed eight. Their overall balanced accuracies differed by only **0.0123 percentage points** before rounding. False alarms and aggregate performance answer different questions. The symbolic AI rows were simulated, with zero language models evaluated in that suite.

A different five-suite v0.2 archive reported separately calibrated cutoffs. Gate scores reached 100% for cellular automata and reaction–diffusion, 95.41% for graphs, 92.50% for Ising and 98.44% for Kuramoto. Only **three** cellular-automaton test examples were positive. Ordinary order scored 100% for graphs. The Kuramoto control parameter also scored 100%. The five-suite archive supplied no common holdout cutoff in this table. In v0.3 its 1,172 raw rows reappear as a byte-identical input file. Reuse limits independent confirmation.

[All 126 comparisons with counts, thresholds and trap errors](native.csv) · [Source identifiers](sources.txt)

## Adding measurement noise

[Projection checks](projections.csv) cover both gate and geometric scores. On the full synthetic tables, the geometric score's mean AUROC fell from 0.914 to 0.901 under Gaussian feature noise increasing from 0.02 to 0.15 standard deviation in six-suite v0.2. In v0.3 it fell from 0.952 at 0.02 to 0.924 at 0.20. Independent recomputation matched all 18 score-by-noise means within 1e-12 using 50 repeats per level. The five-suite archive reports 0.976 at 0.20 for its geometric score. Its exact perturbation schedule was unavailable for this replay. Blank replay cells mark that gap.

These tests assess ranking robustness to artificial noise on the recorded features. They cannot establish performance on unseen real systems. Some labels and predictors depend on the same trajectory summaries. For example, the five-suite cellular-automaton label and features share activity, block entropy and row diversity. Holding out seeds does not remove this dependency.

## Source and reproduction notes

The source hashes list each raw CSV followed by its native threshold CSV. The original ZIP inputs are required for full replay. The tables on this page are sufficient to check balanced accuracy from positive and negative counts. No archive code is executed.

| Argument | Archive with row count | Threshold table suffix | Test rule |
|---|---|---|---|
| v01 | v0.1, 470 | holdout_thresholds.csv | Odd seeds in a later post-analysis |
| v02_six | v0.2, 1,035 | holdout_thresholds.csv | Odd seeds |
| v02_five | v0.2, 1,172 | even_odd_holdout.csv | Odd seeds |
| v03 | v0.3, 2,072 | cal_val_test_thresholds.csv | Stored blind_test split |

Pass the four source ZIP paths in this order to [original.py](original.py) or [noise.py](noise.py). The first uses standard Python 3.10+ and the second also requires NumPy. Scores were read from saved rows. This verifies the arithmetic conditional on the recorded data and fixed cutoffs. It does not independently regenerate the underlying systems, establish external blinding or select a winner across versions.

The four linked ZIP files contain only the original synthetic CSV inputs required for the two checks. They contain no executable files. To replay from this directory, use [v01](v01.zip), [v02_six](v02_six.zip), [v02_five](v02_five.zip) and [v03](v03.zip) in that order.

```sh
python original.py v01.zip v02_six.zip v02_five.zip v03.zip
python noise.py v01.zip v02_six.zip v02_five.zip v03.zip
```
