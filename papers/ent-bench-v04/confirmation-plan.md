# ENT-Bench v0.4 • fixed comparison near the simulated transition

19 December 2026 · Protocol for 100 additional draws · ENT Program

**Question.** In this shared synthetic generator, does the historical seven-axis score beat the order parameter more often than half the time in the region where classification is difficult?

The original seed 8404 and the subsequent 8405–8454 results have already been inspected. An exploratory diagnostic used the generator’s own sigmoid scale. The composite beat order in 47 of those 50 near-boundary comparisons. The geometric mean performed better on average. This motivated the following one primary test on unused draws in this review. We publish this plan and [analysis script](confirm.py) before running the new draws. This project record has no external registry or third-party blinding.

1. Use [the existing generator and replay code](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/tree/995f89c19e8106281ad707e3060a0954d2bee8c9/Simulationa/evidence-2026-12-19/replay) with no changes, Python 3.12.16, NumPy 2.3.5, pandas 2.2.3. Take every integer seed 8455 through 8554 exactly once. Keep all eight suites and use only the designated test positions. No tuning or stopping early.
2. For the primary comparison include all ordinary test rows with absolute control minus family boundary at most 0.075. This uses known simulator information to define an evaluation subset. The score never sees that distance as an extra input. Keep all cutoffs and fitted weights in the historical replay summary. Equal or higher scores call a positive.
3. At each seed compute balanced accuracy (BA), the mean of sensitivity and specificity. The unit is a seed. A win requires strictly higher BA for the composite than order, compared with integer arithmetic. Count ties as nonwins. A missing class or failed run makes this protocol incomplete. Never replace a seed.
4. Under independent generator draws with common win probability at most 0.5, use the upper tail of Binomial(100, 0.5) at the observed win count. Reject at one-sided 0.05 (at least 59 wins). Otherwise the directional test is inconclusive. Report mean paired differences and Monte Carlo standard errors, sample SD divided by ten, separately. A nonpositive mean difference precludes a claim of average improvement even if the win criterion passes.
5. Report geometric and fitted linear controls, all test rows, ordinary rows, far rows, trap errors, all confusion counts and per-seed values as descriptive checks. A stronger simpler control weighs against any distinctive advantage of the formula. No other confirmatory comparisons or pooled tests with the exploratory draws.

This analysis can support repeatability of relative classification inside one construction. These examples have assigned labels. This cannot establish an independent physical transition, early warning, a universal cutoff or SERI performance.
