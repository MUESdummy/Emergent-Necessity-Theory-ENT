# Does the July score predict a future transmission?

19 December 2026 · New simulations · Research use only

**Both receivers showed some ability to rank future successes. A simpler check based on past delivery was better in both.** The 97.04% balanced accuracy seen in the ENT-Bench v0.4 table did not carry over under these two new measurement definitions. This result concerns simulated digital communication. No physical equipment, neural observations or language models were tested here.

> **Reading aid · 24 December 2026.** The "July score" is the ENT-Bench v0.4 composite, with its cutoff of 0.29867 left unchanged. A *receiver* here is a simulated device that takes in a 64-bit message. *Balanced accuracy* averages the share of successes caught and the share of failures rejected, so guessing scores 50%. *AUROC* is how often a success gets a higher score than a failure, with 0.5 as chance. It is not a percentage of correct predictions. *Transfer* means applying a rule, unchanged, to a system it was not built on. [Glossary](https://emergent-necessity.org/glossary.html#ent-bench).

## What changed and what stayed fixed

A low-pass resistor–capacitor circuit can smooth brief glitches but can also lag behind changing bits. A digital majority filter can correct isolated mistakes but can repeat an old bit for too long. Both were asked to transmit a 64-bit message, then a new independent one after resetting. We predicted whether the next message would arrive with **every bit correct**. The outcome was read directly from the next message. There was no assigned success threshold on a system parameter, and no built-in category of negative examples.

The [protocol](protocol.md) defines seven measurements of the first transmission. These are **new choices**. The score uses the same seven transformations, minimum, floored geometric mean, square root and cutoff 0.29867192887087274 as the July reference generator and stored table. The two implementations here matched the earlier score on all 5,110 archived rows to within 1e-12 when given the original inputs. No threshold was fitted here. The composite and comparator both have access to the correct historical message. Neither sees the future message during prediction.

This tests a particular transfer of the scoring rule to independently specified dynamics. The new measurements, system families and task differ from July. A failure here cannot identify which of those differences mattered. It does not contradict the arithmetic of the historical 97.04% or test a universal physical transition.

## Results

Each panel uses 64 independent pairs of messages. Each pair was reused over 72 conditions and both panels. There are 4,608 trials per panel, with 64 independent clusters. All conditions count equally.

| Receiver | Successful future messages | Fixed score balanced accuracy | Previous delivery rule | Score AUROC | Previous fraction correct AUROC |
|---|---:|---:|---:|---:|---:|
| RC circuit model | 1,144 / 4,608 | 55.77% | 87.64% | 0.728 | 0.949 |
| Digital majority filter | 934 / 4,608 | 77.68% | 90.72% | 0.884 | 0.971 |

The simple rule predicts success if the last message was perfect. Balanced accuracy gives equal weight to detecting successes and failures. The continuous measure AUROC ranks the scores of randomly paired successes and failures with ties worth half. A constant score produces 0.5 on both measures.

| Receiver | Correct predictions of success | False predictions of success | Missed successes | Correct predictions of failure |
|---|---:|---:|---:|---:|
| RC, composite | 1,144 | 3,064 | 0 | 400 |
| RC, previous delivery | 928 | 202 | 216 | 3,262 |
| Majority, composite | 934 | 1,640 | 0 | 2,034 |
| Majority, previous delivery | 799 | 151 | 135 | 3,523 |

The fixed rule captured every observed success, while recognizing only 11.55% and 55.36% of failures respectively. The strongest positive finding is the majority receiver's continuous ranking. Past bit accuracy still ranks future outcomes more accurately.

Across 4,000 paired cluster bootstrap resamples, the approximate simultaneous 95% intervals for balanced accuracy were 54.47–57.15% and 76.77–78.66%. For the advantage over the simple rule they were −34.78 to −28.90 and −15.07 to −10.81 percentage points. No resamples lacked a class. These percentile intervals describe packet variability at fixed settings only. They give no population coverage guarantee for a new type of receiver.

## Two mathematical limits checked after the experiment

**Could moving the threshold recover 97.04%?** At any deterministic cutoff with larger values predicting success, let s denote sensitivity and t specificity. Every pair of a correctly classified success and a correctly classified failure is strictly ordered. Thus AUROC ≥ st ≥ s + t − 1 = 2 × balanced accuracy − 1. The second inequality follows from (1 − s)(1 − t) ≥ 0. The observed AUROCs therefore bound balanced accuracy by approximately 86.40% and 94.21%, respectively. These are upper bounds on this sample, without fitting another cutoff. They exclude a single-cutoff recovery of 97.04% for these scores. They say nothing about alternative instruments.

**Is crossing necessary?** Zero missed successes cannot establish that. In the majority model with memory width one and tick error probability 1/16, the first packet can arrive as all zeros with positive probability. This gives zero update fraction and a zero composite. A fresh second packet can still arrive intact with positive probability. This is a logical counterexample on the support of the model. It estimates no practical frequency.

## Reproduction and scope

The local [digest record](preflight.sha256) was made before the first receiver evaluation. This was an internal development check after the historical result was known. The digest does not independently timestamp the work. The mathematical limits and scalar verification were added afterward.

Use Python 3.10 or later and NumPy. The reference run used Python 3.12.16 and NumPy 2.3.5. From this directory, choose an output directory that does not yet exist.

```sh
python receiver.py new_run
python independent_check.py
```

The first command emits both complete per-trial tables and a summary. [Published results](results.json) contain all panel metrics. The second command compares vectorized trajectories with direct state calculations, separate counterfactual replays and pairwise rankings for all 9,216 trials. Supplying the July raw CSV path as an optional argument also checks both historical score implementations against its stored column.

The receiver equations follow directly from integrating a constant-input first-order differential equation and counting bits in a sliding window. The score inherits v0.4's fixed cost preference, which may penalize efficient switching. The seven observations have shared inputs. Their new definitions have no independent claim to unique physical meaning. The success rule measures future reliability under known simulated conditions. Studying the onset of persistent organization is a separate question.
