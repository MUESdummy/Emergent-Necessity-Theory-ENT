# What the percentages show about Emergent Necessity Theory

19 December 2026 · ENT-Bench and Ethical Structurism · Research supplement

**The strongest case for further work is that several measurements can expose a misleading appearance of order.** Consider a machine that repeats one answer perfectly. An observer who checks only consistency may call it reliable. ENT-Bench makes that mistake measurable. Its best evidence comes from a harder question. Does the advantage survive after removing every example deliberately designed to fool the observer?

> **Reading aid · 24 December 2026.** ENT-Bench is a computer program that generates made-up systems, so every row is synthetic. The *composite* is its score built from seven measurements. *Apparent order* is the single measurement of how regular a system looks. A *trap* is an example built to look orderly while being labelled a failure. A *draw* is one fresh run of the program. *Near the boundary* means the hard cases, where a working and a failing system look most alike. A relative reduction in errors and a rise in percentage points are two ways to state one improvement. Neither can be converted into the other. [Glossary](https://emergent-necessity.org/glossary.html) · [Reading notes on names and numbers](https://emergent-necessity.org/glossary.html#reading-notes).

## What changed on difficult cases?

**Yes, within the simulator.** In the [planned comparison](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/652805f66d8b9165ac50afd5dc6166d036763510/papers/ent-bench-v04/confirmation-plan.md), the seven-measure composite beat apparent order in 98 of 100 draws. Balanced accuracy averages the share of positives recognized and the share of negatives rejected, giving them equal weight. A win means a higher balanced accuracy on one draw. The harder cases were ordinary test examples within 0.075 of their assigned boundary. All cutoffs were frozen.

| Method | Mean balanced accuracy | Mean ranking AUROC | False alarms | Missed positives | Total errors |
|---|---|---|---|---|---|
| Apparent order | 75.51% | 0.83579 | 4,752 | 2,622 | 7,374 |
| ENT-Bench composite | **81.40%** | **0.89541** | 3,054 | 2,542 | 5,596 |
| Geometric mean of the seven measures | 84.09% | 0.92239 | 1,758 | 3,037 | 4,795 |
| Fitted linear combination | 80.41% | 0.89535 | 4,058 | 1,827 | 5,885 |

The first two columns average 100 draw-level results. The last three sum decisions on 30,110 cases. AUROC measures how often a positive ranks above a negative with ties split equally. It uses no classification cutoff.

**How much did it help?** The composite corrected 5,363 classifications that order got wrong and introduced 3,585 errors on cases order got right. The net reduction was **1,778 errors, or 24.11% of order's errors**. Of that net gain, 1,698 came from fewer false alarms and 80 from fewer misses. The increase in balanced accuracy was **5.90 percentage points** using unrounded scores. The relative error reduction and this absolute increase answer different questions.

**How repeatable was it?** The only planned primary comparison was the balanced-accuracy win count against order. Its two losses came at seeds 8483 and 8553. Under independent draws with a common win probability at most one half, the exact one-sided probability of 98 or more wins is 5,051 / 2¹⁰⁰ ≈ 3.98 × 10⁻²⁷. An added exact 95% interval for that win probability is 92.96% to 99.76%. The paired Monte Carlo standard error of the mean gain is 0.31 percentage points. This precision concerns rerunning the same generator. It says nothing about the probability that a theory is true or how large a gain another system will show.

## Could a poor cutoff for order explain the lead?

**The ranking evidence argues against that explanation alone.** In a new exploratory analysis of the same draws, the composite ranked positives above negatives more effectively than order in 98 draws. All eight settings showed a positive mean advantage. The geometric mean achieved a higher AUROC than the composite in **100 of 100 draws**. A linear combination was nearly tied in mean AUROC. These were additional questions chosen after the published results were known.

| Generator setting | Near cases | Order AUROC | Composite AUROC | Geometric AUROC | Linear AUROC |
|---|---|---|---|---|---|
| Graph | 4,567 | 0.8870 | 0.9339 | 0.9526 | 0.9322 |
| Ising | 3,165 | 0.8947 | 0.9488 | 0.9625 | 0.9445 |
| Kuramoto | 3,107 | 0.8685 | 0.9291 | 0.9536 | 0.9277 |
| Cellular automata | 3,674 | 0.8153 | 0.8884 | 0.9179 | 0.8891 |
| Reaction–diffusion | 3,685 | 0.8024 | 0.8794 | 0.9059 | 0.8745 |
| Wilson–Cowan | 4,340 | 0.8377 | 0.8872 | 0.9159 | 0.8898 |
| Symbolic AI | 4,664 | 0.8095 | 0.8667 | 0.8971 | 0.8666 |
| Random Boolean | 2,908 | 0.7853 | 0.8585 | 0.8951 | 0.8578 |

The [generator](../replay/generator.py) maps distance from the assigned boundary to both the answer and noisy measurements. At distance zero its noiseless order signal is 0.12 + 0.80 × 0.5 = 0.52. Giving order that additional midpoint benchmark raised its balanced accuracy to 75.87%. The unchanged composite still won 97 draws. The original calibrated order cutoff was 0.489508. We keep that primary comparison intact.

The suite names denote settings of this one design. The symbolic setting ran no language model. The other labels do not represent independent physical experiments. The test supports combining signals in this construction. The geometric comparison shows that further experiments must separate the usefulness of the inputs from the special weighting of the weakest input.

## Why the older data matter

The [earlier review](../replay/README.md) initially missed the generator. The complete package contains it. Its numerical source regenerated all 5,110 CSV rows byte for byte. The separate helper changes 15 original decisions. Forty-five archive entries match their digests and the manifest fails its own self-entry. Use the generator for the recorded result.

- **The original 97.04% deserves context.** The composite caught 716 of 740 positives, rejected 1,269 of 1,304 negatives and accepted only 1 of 224 deliberately misleading cases. Order accepted 223. None of the 2,044 exact seven-value test vectors occurred in calibration. All 57 suite–family combinations recurred across splits, covering 56 distinct names. The name “modular” occurs twice.
- **The association is large and measurable.** On those 2,044 test rows the composite correlated with the assigned label at Pearson r = 0.89523 and with order at 0.77445. The latter was 0.78021 across all rows. On the original 329 difficult cases alone the respective correlations with the label were 0.67436 for the composite, 0.52820 for order and 0.69602 for the geometric mean. The same underlying rows contribute to these statistics.
- **Earlier results differ in credibility.** All 126 historical comparisons reproduced. In v0.3, 61 of 76 misleading cases had an exact calibration match. The eight-error advantage of the geometric mean over the arithmetic mean disappeared on the remaining 15. Different simulated events can have identical measurements. The result calls for a sensitivity check and does not establish improper label use.
- **Transfer has a meaningful limit.** Across [9,216 receiver trials](../bench/README.md), the composite ranked future delivery above failure with AUROCs 0.728 and 0.884. History did better at 0.949 and 0.971. The fixed-cutoff balanced accuracies were 55.77% and 77.68%. These studies changed the input definitions and asked about a later outcome.

[Historical tables, correlations, overlap and error costs](historical_findings.md) · [Original counts](../../../papers/ent-bench-v04/confirmation.csv) · [50 earlier repeats](../replay/replicates.csv) · [Reproduction paper](../../../papers/ent-bench-v04/paper.md)

## What deserves a new experiment?

1. **Ethical Structurism.** An accountable system needs a record of what it did under pressure, which rule applied, what evidence justified its response and whether a correction lasted. In [704 Qwen follow-ups](../paired/README.md), 121 of 123 selected mistakes had a positive score. Among neutral-correct turns, the pressured answer gave the suggested wrong code in 121/285 positive-score cases versus 2/58 negative-score cases. That 39.01-point same-turn gap motivates an independent behavioral check. At zero, the sign is exactly that of the entropy difference. Neither a causal effect nor an early warning follows.
2. **Wording sensitivity.** In a different Qwen Arabic experiment, identical totals of 46/96 below zero concealed 44 paired disagreements. A [new two-direction analysis](../paired/README.md) found prompt dependence on the two Qwen panels. The four original directional intervals still include zero. Test matched neutral paraphrases, pressure and topic separately on new prompts. Arabic requires its own assessment of roots, patterns, attached elements, scope and intended meaning. Token counts cannot establish semantic equivalence or a language ranking.
3. **A precise mathematical claim.** In the [oscillator example](historical_findings.md), all 298 cases above four locked. The inequality proves sufficiency at the specified offset, even beyond the grid. It misses 198 of 496 observed locks. The number four belongs to that model.
4. **Human recordings.** The [two sleep records](../neuro/README.md) showed 0.92453 and 0.80080 AUROC for wake versus deep sleep. All-sleep values were 0.84662 and 0.54577. Permutation entropy led on both comparisons. With two leads the raw score is a decreasing transformation of absolute correlation. An independent trial must separate brain state from subjective report.
5. **An external constraint in a field setting.** [Panama Canal schedules](../canal/README.md) reduced retrospective mean absolute error by 5.46% overall and 26.85% on 21 covered weeks. The ordinary schedule rule beat the persistence rule on point error. Its gain remained positive after dropping any two scored weeks. Only four forecasts involved decreases and their average error worsened. This is a reason to test operational constraints prospectively.

## What would change our conclusion?

Use an unseen system, choose measurements from its mechanism, lock cutoffs and costs, and test later function without using the outcome to define any input. Report comparisons against order, history, geometric mean and a fitted alternative. If the composite fails to improve on order, the proposed advantage fails there. If it beats order but loses to the geometric mean, credit the measurements and withhold a claim of special weighting. An observed advantage alone cannot establish a necessary transition.

For SERI, require correct answers across code and position changes. Independently label future failures and recovery. Keep the [original two- and three-turn criteria](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/tree/6702a6a669339efea75c40dd338062308c363cc6/archives/2026-12-19-sampling), test raw perplexity, unscaled entropy, schedule and behavioral history, and withhold entire task families. A failed competence gate or a missing outcome class leaves a forecast unevaluable. When estimable, a loss to a specified comparator defeats the corresponding superiority claim. The historical 0.6 threshold has no established conversion to the signed score.

## Reproduction

[Reanalysis code](ranking.py) · [Results](ranking.json) · [All 900 rows](ranking.csv) · [Second calculation](rank_validation.py) · [Eight verification and eight sanity checks](review.md)

For a standard-library recount from the repository root, run [the offline verifier](verify.py) using `python -B Simulationa/evidence-2026-12-19/comparison/verify.py` with Python 3.12.16.

For both generation checks, use Python 3.12.16, NumPy 2.3.5 and pandas 2.2.3. Run the two checks below. The first uses the independent implementation distributed with the original report. The second regenerates each draw with the reference generator and compares positive–negative pairs directly. Both share NumPy and the same design. The second check can take a few minutes. To regenerate the supplementary output files in a separate working copy, pass `--write` to the first script only.

```sh
python -B Simulationa/evidence-2026-12-19/comparison/ranking.py
python -B Simulationa/evidence-2026-12-19/comparison/rank_validation.py
```

The analysis is an internal, AI-assisted reanalysis. The report, repository, wiki and machine-readable records describe the same underlying studies. No axiom, threshold or measurement convention changed.
