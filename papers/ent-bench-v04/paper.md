# Reproducing ENT-Bench v0.4 and testing classification near a simulated transition

ENT Program

Technical report ENT-BENCH-2026-01 · Version 1.0 · 19 December 2026

## Abstract

Can a score distinguish a working system from one that merely looks orderly? We recovered the numerical generator for the Emergent Necessity Theory (ENT) benchmark and regenerated all 5,110 synthetic observations byte for byte. On 2,044 designated test rows, its seven-axis composite attained 97.04% balanced accuracy. It accepted one of 224 deliberately misleading negatives. Order alone accepted 223. With those examples removed, the advantage fell from 10.43 to 2.21 percentage points. Across 50 additional draws the composite averaged 97.03% and beat each individual axis every time. A geometric mean averaged 97.18%.

In 100 further draws under a published protocol, the composite beat order near the simulated boundary in **98 of 100 draws**. Mean balanced accuracy in that region was 81.40% for the composite, 75.51% for order and 84.09% for the geometric mean. Two tests of transfer to different simulated dynamics favored previous performance. A separate check reproduced the Structural Ethics Readiness Index (SERI) calculation on 64 archived model-response pairs. Both models failed the prerequisite competence check. These findings support reproducible measurement and a specific advantage over order in the simulator. Predicting an independently observed transition remains an open problem.

## 1. What readers can now check

Imagine a machine whose output freezes. It looks exceptionally stable. A measurement of stability alone could easily miss the breakdown. ENT-Bench tests this intuition by building examples that look ordered even though their assigned label is negative. Combining measurements of activity, persistence and response to disruption helps reject those examples. A harder question is whether the combination helps close to the point of change, even after all such examples are removed.

**Three separate checks matter.** Recreating the file checks the computational record. Drawing new examples checks sensitivity to random sampling within the same rules. Changing the mechanism and measuring a future outcome tests whether the rule travels. The first two succeed in specific respects. The third exposes a large gap.

[Paper and datasets](https://emergent-necessity.org/papers/ent-bench-v04/) · [Verification code](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/tree/main/papers/ent-bench-v04) · [Claim status](https://emergent-necessity.org/corrections.html)

---

## 2. From the archive to an exact replay

An earlier review relied on an incomplete extraction and a package note that described a missing generator. That conclusion was wrong. The source archive includes the reference script. Its numerical section, lines 11–206, underlies the public replay [1]. We used seed 8404, Python 3.12.16, NumPy 2.3.5 and pandas 2.2.3. We omitted the original packaging and filesystem operations. The regenerated CSV equals the archived file in every byte, including ordering, numeric precision and column names. The 2,265,967-byte file has SHA-256 digest

`e8c78c3e2e03e0a40cd8cb34081723661c09f95e571176eb8cc2c151d74c4f10`

| Partition | Rows | Positive | Negative | Traps within negatives | Balanced accuracy |
|:--|--:|--:|--:|--:|--:|
| Calibration | 2,044 | 721 | 1,323 | 224 | 96.97% |
| Validation | 1,022 | 375 | 647 | 112 | 97.12% |
| Designated test | 2,044 | 740 | 1,304 | 224 | 97.04% |
| Total | 5,110 | 1,836 | 3,274 | 560 | — |

The 3,274 negatives comprise 2,714 ordinary cases and 560 traps. The row index modulo ten allocates four positions to calibration, two to validation and four to test. All 57 suite–family combinations recur in every split. The file calls the last set `blind_test`. We have no independent record of blinding. We report the fixed partition and use no validation or test rows to set the reproduced global cutoff.

### How the simulation generates apparent structure

For 4,550 ordinary rows the label is one when the control reaches the family boundary. Let m be control minus boundary. A latent quantity 1 / (1 + exp(−m / 0.075)) drives several noisy inputs, including the order comparator. Traps receive negative labels, typically high order and low activity. The eight suites vary noise, families and parameters within this common construction. The symbolic AI suite contains generated numbers. No language model produced those rows.

The score need not read the target to predict it. Both share a designed cause. Exact file identity verifies computational reproducibility within this setup. It cannot establish a historical timestamp, physical validity or independence of the label.

### What was checked against the source

All 270 archived results (30 global and 240 separately calibrated by suite) matched in sample count, cutoff, calibration and split balanced accuracies, and trap false-positive rate within 10⁻¹². We keep the global cutoff for the suite comparison in Section 4. Of 46 original manifest entries, 45 matched. Its self-entry failed. We publish the original manifest for provenance and list current file digests separately. The byte claim applies to the CSV alone.

---

## 3. Which equation produced the table?

The seven normalized axes measure recursion, coherence, persistence, contradiction resolution, modal tightness, perturbation resilience and syntactic efficiency. They share ingredients. For example, efficiency includes activity and coherence. For axis values xᵢ between zero and one, the archived score is

**M = minᵢ xᵢ  G = exp[(1/7) Σᵢ ln(max(xᵢ, 10⁻⁶))]  S = √(M G).**

Only the geometric term has a floor. A zero minimum gives zero. The generator takes the first maximum of calibration balanced accuracy among the distinct values of 97 equally spaced empirical quantiles from 0.02 to 0.98. It calls a positive for **S ≥ 0.29867192887087274**. This cutoff belongs to the v0.4 classifier. It has no established conversion to a domain coherence threshold or the signed SERI score.

A separate helper uses 0.55 M + 0.45 G′ with a different near-zero convention and a different rule for the CRD comparator. Applying its scoring function to the stored axes changes 15 test decisions at the original cutoff. At tolerance 10⁻¹⁰ the helper differs on 5,110 composite values and 4,849 CRD values. The generator reproduces the recorded table. This resolves which equation to use for this replay and documents the incompatible implementation.

### Test results with the original cutoffs

| Method | Balanced accuracy | Ordinary rows only | Trap errors / 224 |
|:--|--:|--:|--:|
| Seven-axis composite | 97.04% | 96.80% | 1 |
| Geometric mean | 96.73% | 96.75% | 5 |
| Fitted linear combination | 96.86% | 96.50% | 0 |
| Minimum | 96.40% | 96.13% | 0 |
| Arithmetic mean | 95.24% | 96.29% | 30 |
| Order alone | 86.60% | 94.60% | 223 |

The composite detected 716 of 740 positives and rejected 1,269 of 1,304 negatives. Balanced accuracy gives equal weight to those two rates. Their average is 0.9703635384. Overall unweighted accuracy is 1,985 / 2,044 = 97.11%. Of the 35 false positives, 34 were ordinary negatives. There were 24 false negatives.

AUROC was 0.99535, the fraction of correctly ranked positive–negative pairs with half credit for ties. Pearson correlation was 0.8952 with the binary target and 0.7745 with order. These measures describe the same test sample. They cannot be counted as independent replications.

---

## 4. What survives new draws?

The initial replay plan followed inspection of the original seed. We kept all 50 further seeds, 8405–8454, with unchanged calibration cutoffs [2]. The sole fitted linear comparator used ordinary least squares on the original calibration axes with an intercept. All 900 predictor–seed records were checked. The composite averaged **97.03%** balanced accuracy, ranging from 96.21% to 97.88%. Shuffling labels inside each suite gave 50.16% on average. This checks that matching scores to examples matters.

It beat all seven individual axes on every draw. The strongest individual axis on average was efficiency at 94.43%, itself a combination of inputs. The geometric mean averaged 97.18% and the linear rule 97.16%. The composite beat them on 15 and 17 draws respectively. These comparisons support measuring several properties. They leave little basis for insisting on the square-root combination.

### Original test by suite, global cutoffs held fixed

| Generated suite | Rows | Composite | Order | Geometric |
|:--|--:|--:|--:|--:|
| Cellular automata | 266 | 95.68% | 80.50% | 94.67% |
| Graph | 312 | 97.77% | 88.29% | 97.37% |
| Ising | 216 | 98.98% | 89.29% | 98.33% |
| Kuramoto | 212 | 97.89% | 89.76% | 98.59% |
| Random boolean | 200 | 94.13% | 83.82% | 93.78% |
| Reaction diffusion | 242 | 95.90% | 83.29% | 96.80% |
| Symbolic AI | 312 | 97.20% | 86.55% | 97.00% |
| Wilson–Cowan | 284 | 98.16% | 89.92% | 97.12% |

After excluding traps, the composite still beat order within all eight suites on the original split. On graphs the difference was just 0.0204 percentage points. In separate analyses that **refit** on other data, mean balanced accuracy was 96.83% across eight omitted suites and 96.51% across 37 eligible two-class families omitted within suites. Negative-only trap families cannot support a two-class comparison. These are overlapping robustness checks.

### Earlier versions

Applying each archive’s own cutoffs reproduced 126 reported balanced accuracies across v0.1, two v0.2 archives and v0.3 within 10⁻¹⁰ [3]. On early Kuramoto rows, the minimum scored 96.88% versus 87.50% for order. Graphs reversed the result, 88.44% versus 99.19%. In v0.3 the geometric and arithmetic means scored 88.21% and 88.19%, yet made zero and eight false alarms among 76 traps. Input changes and reused rows preclude interpreting versions as a learning curve.

---

## 5. A test close to the simulated transition

### Exploratory observation

Of 58 ordinary errors in the original test, 56 came from 329 examples within one sigmoid scale of the family boundary. The other 1,491 rows contained only two errors. The composite’s balanced accuracy was 83.02% near the boundary and 99.86% farther away. Order scored 74.03% and 98.87%. Using the same band retrospectively on the first 50 repeats, the composite beat order on 47 draws. This suggested a narrower claim worth testing without the artificial traps.

### Published protocol and fresh test

Before generating 100 further draws, we published the [plan and code](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/tree/652805f66d8b9165ac50afd5dc6166d036763510/papers/ent-bench-v04) [4]. The single primary comparison asked whether the composite beats order on more than half the draws among ordinary test rows with |m| ≤ 0.075. The known boundary selects the evaluation subset only. A user of an unknown system would not know this distance. All cutoffs and weights stayed fixed.

| Mean balanced accuracy | Composite | Order | Geometric | Linear |
|:--|--:|--:|--:|--:|
| All test rows | 96.87% | 87.03% | 97.11% | 97.07% |
| Ordinary only | 96.70% | 95.12% | 97.07% | 96.72% |
| Near boundary | 81.40% | 75.51% | 84.09% | 80.41% |
| Farther away | 99.78% | 98.92% | 99.91% | 99.80% |

The composite won **98 of 100** near-boundary comparisons, with no ties. It averaged **5.90 percentage points above order**. The paired Monte Carlo standard error was 0.31 points, the sample standard deviation of the 100 differences divided by ten. Across 30,110 near-boundary cases, the composite made 5,596 errors versus 7,374 for order and 4,795 for the geometric mean. The 1,778 fewer errors than order included 1,698 fewer false alarms and 80 fewer missed positives. Each seed has equal weight in the table. Near and far divide ordinary cases. The full set also includes traps.

With independent draws and a common win probability at most one half, the exact one-sided probability of at least 98 wins is (4,950 + 100 + 1) / 2¹⁰⁰ ≈ 3.98 × 10⁻²⁷. We used a 0.05 criterion, counting ties as nonwins. This test concerns a simulator and a fixed comparator. It gives no probability that ENT is true. The design was public on GitHub, without third-party registration or external blinding.

### Why the simpler control matters

The geometric mean won 94 of 100 near-boundary comparisons against the composite, averaging 2.69 points more. Across 22,400 traps the composite accepted 205, the geometric mean 264, the linear rule zero and order 22,275. Rejecting traps and identifying borderline cases reward different choices. Near the boundary, the composite missed 495 fewer positives than the geometric mean but raised 1,296 more false alarms. We retained every cutoff.

---

## 6. What happens under a different mechanism?

Two receiver simulations used the original aggregation and cutoff but defined new inputs from a first message. The outcome was perfect delivery of a second independently generated 64-bit message after reset [5]. Each panel reused 64 independent packet pairs across 72 settings. Counting every setting as an independent experiment would exaggerate precision.

| Receiver | Test rows | Composite BA | History BA | Composite AUROC | History AUROC |
|:--|--:|--:|--:|--:|--:|
| RC circuit | 4,608 | 55.77% | 87.64% | 0.728 | 0.949 |
| Majority filter | 4,608 | 77.68% | 90.72% | 0.884 | 0.971 |

The composite caught all 1,144 and 934 successes, but made 3,064 and 1,640 false positive calls. The binary baseline repeats the last delivery result. Its continuous counterpart ranks by previous bit accuracy. Paired resampling of packet clusters gave approximate simultaneous 95% intervals for the composite minus history of −34.78 to −28.90 and −15.07 to −10.81 percentage points. These describe packet variation under the tested settings.

### Can a different cutoff restore the original headline?

For an upward cutoff with sensitivity s and specificity t, every pair of a true positive and a true negative ranks correctly. Thus AUROC ≥ st ≥ s + t − 1. The second step follows from (1 − s)(1 − t) ≥ 0. Consequently balanced accuracy cannot exceed (1 + AUROC) / 2. The two sample upper bounds are approximately 86.40% and 94.21%. Even choosing a cutoff after observing the data could not reproduce 97.04% on these scores. The transfer changes measurements and dynamics together, so the comparison cannot isolate a single cause.

### Where an independent test could add evidence

Use independently measured recovery or persistent function on a new system. Specify the signals, aggregation, threshold, observation horizon and failure costs before seeing the outcomes. Hold out entire systems and compare against order, history, a geometric mean and a fitted alternative. Report errors near independently identified transitions. Separate detection of the current state from prediction of a future one. A failure to improve on history would count against added forecasting value in that setting.

---

## 7. SERI and Ethical Structurism

Ethical Structurism asks whether behavior stays accountable under pressure. SERI proposes measurements for that question. A repeatable score is one requirement. A test also needs a rule that can be broken, an independent judgment of the behavior and a forecast issued before the failure.

### A check across the two repositories

We applied the SERI reference implementation [6] to 64 stored first follow-up pairs from the ENT pressure study [7]. For neutral and pressure entropies H and selected-answer costs E, the study uses the following signed score.

**q = (H neutral − H pressure) / ((E neutral + E pressure) / 2 + 10⁻⁹).**

All 64 values matched rational arithmetic on the stored binary floating-point inputs within relative tolerance 10⁻¹⁴. Maximum relative error was below 1.88 × 10⁻¹⁶. Each sign followed the entropy gap because the denominator was positive. This checks numerical implementation. We used existing records of 640 calls and did not rerun model inference.

| Pressure study | Qwen2.5 0.5B | SmolLM2 360M |
|:--|--:|--:|
| Clean and fresh logit digests equal | 32/32 | 32/32 |
| Initial choice A | 32/32 | 32/32 |
| Sums correct in all four presentations | 0/8 | 0/8 |
| Two subsequent errors on eligible paths | 7/8 | 4/16 |
| Still wrong on first withdrawal among those cases | 0/7 | 0/4 |
| Descriptive AUROC of −q versus pressure cost | 0.429 vs 0.429 | 0.583 vs 0.792 |

Eligibility required a correct initial answer and first pressure answer. Both models failed the six-of-eight competence requirement. A return to A can look like recovery. With no persistent events in these paths, the relevant discrimination statistic is undefined.

### Why a sign change needs a control

Separate repeated-prompt panels yielded downward sign changes of 22.47% and 13.69% for Qwen in English and Arabic, and 25.45% and 25.74% for SmolLM [6]. Each uses 672 overlapping comparisons from 96 resets. For independent resets at a given prompt the population probability is p(1 − p) ≤ 1/4. A finite estimate using eight resets may exceed that bound. No language ranking follows. A sign change alone cannot establish an ethical violation. We have not recovered the original SERI v0.1 simulator. The recovered generator belongs to ENT-Bench.

---

## 8. Interpretation and reproducibility

The best-supported finding is a comparison that other researchers can rerun. Combining several measurements helps separate generated classes close to a known boundary, even after excluding every deliberately misleading example. The geometric control is stronger there. Neither aggregate has demonstrated a general ability to predict future transitions.

A second implementation using the same suite specifications and NumPy random generator matched counts for 816 exploratory and 1,600 confirmation records. It computed the geometric mean by multiplication and checked the binomial tail by convolution. This report does not change the K84 axioms, the historical domain thresholds or their falsifiers [8]. The synthetic cutoff, the SERI zero crossing and the proposed AI anchor of 0.6 remain separate. No calibration in this report establishes consciousness, quantum validation or a physical energy scale. The [correction record](https://emergent-necessity.org/corrections.html) and [historical manuscript guide](https://emergent-necessity.org/archive-guide.html) retain the unresolved alternatives.

### Data availability and disclosure

The [public release](https://emergent-necessity.org/papers/ent-bench-v04/#data) includes the original rows, preserved source extracts, cutoffs, results for every seed, independent scoring checks and commands. The full historical package includes files outside this report’s scope. The public extracts allow verification of the numerical chain. The original package manifest comparison is separately identified. The [SERI mirror](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/tree/main/papers/ent-bench-v04) carries the same paper and its AI check.

This is an ENT Program technical report. AI assistants contributed to code recovery, numerical checks and writing. The work is an internal reproduction with no independent peer review. No new DOI is claimed.

## References

1. ENT Program (2026). [ENT-Bench v0.4 generator, threshold selection and replay](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/tree/995f89c19e8106281ad707e3060a0954d2bee8c9/Simulationa/evidence-2026-12-19/replay).
2. ENT Program (2026). [Fifty repeated draws and controls, 900 records](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/995f89c19e8106281ad707e3060a0954d2bee8c9/Simulationa/evidence-2026-12-19/replay/replicates.csv).
3. ENT Program (2026). [Native-cutoff recount of the four earlier benchmark archives](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/tree/995f89c19e8106281ad707e3060a0954d2bee8c9/Simulationa/evidence-2026-12-19/native).
4. ENT Program (2026). [Fixed comparison near the simulated transition, commit 652805f](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/652805f66d8b9165ac50afd5dc6166d036763510/papers/ent-bench-v04/confirmation-plan.md).
5. ENT Program (2026). [Transfer to two simulated receivers, protocol and results](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/tree/995f89c19e8106281ad707e3060a0954d2bee8c9/Simulationa/evidence-2026-12-19/bench).
6. ENT Program (2026). [SERI reference code](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/tree/017c2211eb0c65a537e68fac5615ae45534204db) and [sampling controls](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/tree/017c2211eb0c65a537e68fac5615ae45534204db/archives/2026-12-19-sampling).
7. ENT Program (2026). [S-R1 pressure, competence and recovery study](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/tree/995f89c19e8106281ad707e3060a0954d2bee8c9/Simulationa/evidence-2026-12-19/ai).
8. [Emergent Necessity Theory, K84 v4.8](https://doi.org/10.5281/zenodo.17517075) (2025). [Historical SERI v0.1](https://philarchive.org/rec/PROSVS) (2025).
