# Receiver transfer protocol • 19 December 2026

Question. Can the recorded ENT-Bench v0.4 composite and its exact cutoff identify reliable receivers from historical dynamics, once a separate future message defines success?

**Status.** New, deterministic simulation study planned after the July result was known. The local lock covers the protocol and program before the first evaluation of these receivers. There is no independent preregistration. Neither suite is a July suite. The feature measurements below are new. The score transformation, geometric floor and global cutoff are copied from the historical generator and calibration table. Keep every outcome. Do not change the cutoff, select a channel, relabel errors, pool suites or substitute a better endpoint.

## Experimental design

- Generate 64 independent packet pairs using NumPy PCG64 with seed sequence [19122026, pair ID, stage]. Historical and future messages use stage 0 and 1 respectively. Each packet is a random permutation of 32 zeros and 32 ones. Hold each symbol for eight clock ticks. At each tick independently flip the input when its uniform draw is less than p. Cross p = 0, 1/16, …, 5/16 with m = 1, …, 12. The same draws are used across settings and receivers within a pair. Settings weight equally. This grid spans low noise through substantial corruption and memories shorter and longer than one symbol. It represents no measured deployment population.
- **RC**. Ideal unit-gain low-pass resistor–capacitor circuit model. Each tick under constant input u maps the voltage v to u + (v − u) exp(−1/m), the exact solution of m dv/dt = u − v. Output one if v ≥ 1/2. Here m is a time constant in ticks.
- **Majority**. Digital shift register. At each tick output the majority of the last 2m − 1 input ticks, including the current one. Ties are impossible.
- Initialize to zero before each packet. The task is predicting delivery on a fresh reset with unchanged receiver and corruption probability. Read one bit at the end of each symbol. The only success label is every one of the 64 future bit decisions matching the intended packet. It uses no score or parameter cutoff. This demanding digital delivery contract tests reliability. It does not identify a thermodynamic phase transition. Future labels remain synthetic.

## Measurements from the history packet only

Use seven bounded inputs for the generator. These operational choices were absent in July. Their substantive validity is under test.

1. Dynamic update fraction. Among adjacent intended symbol changes, the fraction accompanied by a readout change in the same direction.
2. Coherence. Empirical mutual information in bits between intended and read symbols. The input entropy is one bit by construction.
3. Persistence. Among adjacent identical intended symbols, the fraction of readouts that do not change.
4. Contradiction. Fraction of all 512 ticks whose binary output disagrees with the intended level, including transient disagreement.
5. Terminal entropy. Conditional entropy of the final readout in bits given the intended bit. For balanced inputs this is in [0, 1]. It shares information with coherence.
6. Counterfactual regime divergence. For each symbol in isolation flip the fourth drive tick from its recorded value and measure the fraction of final decisions changed. Rejoin the original history after each measurement.
7. Cost. Fraction of all ticks with a binary output transition, including start from zero. This measures switching activity. It has no physical energy units.

Pass these values through the unchanged v0.4 reference transformations in receiver.py. In particular apply the inherited cost preference centered at 0.52 even though this benchmark provides no reason for that calibration. Use the minimum times the floored geometric mean, square rooted, and the fixed cutoff 0.29867192887087274. Do not use the alternative blend from the July helper. The receiver parameters, corruption probabilities and future packet are inaccessible to the scoring function. Historical labels are accessible to all predictors.

## Analysis fixed before the receiver run

- Report confusion counts, sensitivity, specificity and balanced accuracy separately for each suite. The mandatory comparator forecasts success if and only if the historical packet was error free. Also report the constant positive reference. Report AUROC with ties worth half for the continuous composite and historical fraction of correct bits. No fitted thresholds or estimates of a universal constant.
- Descriptive transfer target. Both suites must attain at least the archived 0.9703635383850108 balanced accuracy and outperform the historical packet rule. Independently report the continuous comparison even if the primary target is missed. This development criterion tests a numerical target only, with no equivalence claim. No subgroup rescues the result.
- Resample 64 packet IDs as whole clusters 4,000 times with PCG64 seed 19122027. Preserve shared packets across settings. For the two primary comparisons per suite (balanced accuracy and paired advantage), use percentile 0.00625 and 0.99375 for approximate Bonferroni 95% family coverage over four intervals. Record any degenerate resamples. Intervals concern simulated packet variability at fixed parameter grid only. No confidence statement about unseen systems. Include every grid point in an auditable output.
