# ENT mathematical review · 16 December 2026

**Source corrections and limits of inference**
[Current manuscript · K84 v4.8](https://doi.org/10.5281/zenodo.17517075) · [Earlier register](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/eca3a0769b47d771de25a5f256e2db67ba7818d2/ent-claims.json) · [Current register](../../ent-claims.json) · [Reproduction code](mathematical_checks.py)

[Checked simulation results](https://emergent-necessity.org/simulations.html) · [PhilArchive and Zenodo guide](https://emergent-necessity.org/archive-guide.html) · [Numerical checks and source hashes](https://emergent-necessity.org/Simulationa/results.json)

This dated supplement preserves the source equations, outputs, thresholds and failure rules. It addresses eight questions. Two new K84 entries document the gravity figure and the sign of the neural implementation. The note also corrects a condition in our own earlier comparison of ratios. Every assertion below has a defined scope. No new detector measurement, neural experiment, physical energy calibration or empirical confirmation is reported. The existing quantum integrity pause continues.

## 1. Which gravity statements have compatible units?

[Phase 2.1](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/eca3a0769b47d771de25a5f256e2db67ba7818d2/ENT%E2%80%94%20Phase2.1%20%28time%2C%20materialization%2C%20hierarchical%20Structure%29.pdf), p. 2, §§3.1 and 3.3, treats N as a layer count. With ℓₚ a length, Eq. 7 gives χ = ℓₚ²/N² with dimension L². The test following Eq. 8 uses 10⁻³⁵ m kg⁻¹ᐟ², with dimension L M⁻¹ᐟ². These cannot be compared as the same quantity. Even with c = G = 1, the length powers are 2 and 1/2. No physical relation converting them is specified. Retain the inequality as historical wording. It cannot supply an experimental exclusion as printed.

### K84 figure and caption

Read [K84](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/eca3a0769b47d771de25a5f256e2db67ba7818d2/ENT%E2%80%94%20Complete%20Manuscript.%20K84.%20%20.pdf), pp. 8–9, 13 and 15, alongside the [native Word file](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/eca3a0769b47d771de25a5f256e2db67ba7818d2/Manuscript%20ENT%20_final%20%285%2984.%20.docx). Paragraphs here count direct body paragraphs, including blanks and excluding table cells.

| Source | Printed role | Printed value or convention |
|---|---|---|
| Figure 4(c), p. 13, embedded image | Constraint | χ < 1.27 × 10⁻¹⁹ m² |
| Same panel | Prediction | < 1.13 × 10⁻¹⁹ m² |
| Figure 4 caption and §7.5 | Constraint in the caption | χ < 1.13 × 10⁻¹⁹, dimensionless, c = G = 1 |
| Native ¶268, corresponding to the gap on rendered p. 15 | Detectability condition | χ < 1.13 × 10⁻¹⁹ m² |

Predictions and constraints can legitimately differ. Here the role and unit of the 1.13 value change within the manuscript. Native ¶¶124–125, 239 and 241 describe a dimensionless quantity. Page 8 calls detectability hypothetical. The p. 15 inline inequality is absent in the inspected PDF. The native text preserves another historical statement and supplies no missing physical calibration.

The [numerical profile](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/eca3a0769b47d771de25a5f256e2db67ba7818d2/ENT_Py.Code%20for%20Complete%20Simulations.py#L41-L68) uses τ = 2 exp(−u²/2) with u = (x−5)/1.5. Then τ″ = (2/1.5²)(u²−1) exp(−u²/2). Its largest absolute second derivative is 8/9 at x = 5, where the slope vanishes. At x = 3.5 and 6.5 the slope magnitude is maximal and the second derivative vanishes. A curvature peak is distinct from the fastest change.

On the 1,000-point grid, the maximum is approximately 0.8888344614. The script inserts 10⁻¹⁹ and divides by this maximum, giving 1.125068889 × 10⁻¹⁹ in its numerical convention. That rounds to 1.13 × 10⁻¹⁹. It does not reproduce the panel’s 1.27 label. The calculation has no detector observations. With dimensionless τ and x in Mpc, the second derivative has units Mpc⁻². A dimensionless reference would give Mpc² for the quotient. A curvature reference could give dimensionless χ. Neither interpretation alone provides a calibrated response in strain. The [GW150914 study](https://arxiv.org/abs/1602.03837) reports a strain signal. An independently specified field model and detector response are needed to derive a bound on this coupling. No experimental bound is inferred here.

## 2. Does the vacuum calculation give an energy?

The [simulation report](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/eca3a0769b47d771de25a5f256e2db67ba7818d2/ENT-%20Simulation%E2%80%94Py.pdf.pdf), pp. 1–2, and [source](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/eca3a0769b47d771de25a5f256e2db67ba7818d2/ENT_Py.Code%20for%20Complete%20Simulations.py#L14-L34) use c = 1.8 and the median of the subset T < c. The exponential exp(c − median) equals 1.7198325285 in the stated sample. It has no physical unit. Using the full-sample median instead gives exp(c − median_all) ≈ 1.4587381730. That different estimator cannot establish how the historical 1.46 arose.

[Roadmap](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/eca3a0769b47d771de25a5f256e2db67ba7818d2/ENT_Roadmap.dynamics%3Ap.mapping.pdf), p. 1 Eq. 5, includes a mass scale Λ in a separate relation. It gives no calibrated numerical bridge from this sample. For positive κ and a common positive gap, its exponential of −κ times the gap is less than one while the code exponentiates the positive gap. No identity of variables, units or coefficients can be presumed. The historical energy labels 1.46 and 2.18 TeV remain unestablished. No replacement energy is assigned.

## 3. Does fixed ε preserve the scale law?

[Practical Application](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/eca3a0769b47d771de25a5f256e2db67ba7818d2/ENT%20Practical%20Application.%20.pdf), p. 2 Definition 1 and Proposition 1. The proposition names rescaling of s and d without specifying how ε transforms. Take s,d ≥ 0, ε > 0 and a,b > 0. Under the literal fixed-ε reading, the discrepancy is

    as/(bd + ε) − (a/b) s/(d + ε) = as(b−1)ε / [b(d+ε)(bd+ε)].

Equality holds when b = 1 or s = 0 on this domain. With s = 2, d = ε = 1 and a = b = 2, the score moves from 1 to 4/3. With ε = 1 and inputs (4,1) and (5.9,2), the scores are 2 and 59/30. Only the first meets c = 2. Scaling d by 1/2 gives 8/3 and 59/20, reversing their order. No common “at least” cutoff can select just the first after that change. The example uses constructed values.

Scaling ε along with d yields the claimed factor as a conditional mathematical identity. This would be appropriate when converting the units of both together. Preserving the corresponding decision also requires c′ = (a/b)c for a universal rescaling over the full nonnegative score domain. The paper requires c′ > 1 for its threshold convention. This conditional result does not establish how an old run treated ε.

## 4. Can negative KL yield the positive table?

[Unifying Theory](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/eca3a0769b47d771de25a5f256e2db67ba7818d2/Unifying%20Theory_ENT..pdf), p. 1 Eq. 1 and p. 3 Table 1. Both probability measures must be normalized on the same measurable space, with P absolutely continuous relative to Q and finite divergence for a finite score. With natural logs, KL(P‖Q) ≥ 0. The displayed τ = −k₀ KL(P‖Q) is nonpositive for k₀ > 0. It cannot yield those positive ranges under that convention. The equation does not fix the sign of k₀. Inferring a negative sign, an offset or an absolute value solely from the range would change what is being tested.

### Separate result for the neural script

K84 §4.2 names neural_validation.py. Section 5.1 attributes a rise from about 0.3 to 0.8 through 0.5 to that script. The linked tree contains [Neural_validation.py](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/eca3a0769b47d771de25a5f256e2db67ba7818d2/Simulationa/Neural_validation.py#L17-L44). For a finite d × d correlation matrix R with diagonal one, pⱼ = Σᵢ |Rᵢⱼ|/d ≥ 1/d. Consequently every summand in −Σⱼ pⱼ ln(dpⱼ) is nonpositive. Equality holds only at R = I. These column masses generally do not sum to one. The direct proof applies without identifying this quantity with a probability divergence. A normalized ratio can be positive even though raw τ cannot. The positive raw crossing cannot be credited to the pinned implementation. An original run or distinct transformation would need its own provenance.

## 5. Which statistics exist for the vacuum generator?

The continuous interpretation of the printed generator uses independent X = |N(1,0.3²)| and Y = |N(0.5,0.2²)| with T = X/√Y. The density of Y is positive and continuous from the right at zero, with f_Y(0+) ≈ 0.175283. For r > 0,

    E[Tʳ] = E[Xʳ] E[Y^(−r/2)].

Near zero, the second factor has the same convergence criterion as the integral of y^(−r/2) from zero to one. At infinity the folded-normal tail is integrable. Therefore positive moments exist exactly for r < 2. The mean exists, the second moment diverges logarithmically and population standardized skewness is undefined. This result depends on the specified law. For example, the density 2y on (0,1) has finite E[1/Y] even without a positive lower cutoff. That example changes no source model.

| Quantity | Report, p. 2 | Reproduced sample, seed 42 | Continuous model |
|---|---:|---:|---:|
| Mean | 1.42 | 1.57577359 | ≈ 1.58564518 |
| Standard deviation | 0.31 | 1.03909269, divisor N | Infinite |
| Standardized skewness | 0.52 | 9.22302041, unadjusted sample moment | Undefined |
| Fraction at or above 1.8 | 17.92% | 2,642 / 10,000 = 26.42% | ≈ 26.36790% |

The threshold indicator is bounded. Conditioning on each variable gives two integrals for the same probability,

    p = ∫ f_X(x) F_Y((x/1.8)²) dx = ∫ 2u f_Y(u²) P(X ≥ 1.8u) du,

both over the positive half-line. Both give approximately 0.26367901656. The model-based standard error of the proportion in 10,000 independent draws is √[p(1−p)/10000] ≈ 0.441 percentage points. The printed lognormal parameters give about 17.0765%, separately. None of these fractions measures observed physical stability. Keep the generator intact. A floor, truncation, prior change or alternative fit would be a new model.

## 6. Which Table 1 entries fail arithmetic?

[STSR Part 1](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/eca3a0769b47d771de25a5f256e2db67ba7818d2/Consciousness_Structure_Calibration/ENT_STSR_Part1.pdf), Eq. 4 p. 2 and Table 1 p. 3, uses κ_inst = (ν_s / 100 Hz) η_c (T_p / 1 s). This is the table with the arithmetic discrepancy. K84 Table 1 is a different table.

| Row | Printed | Recomputed from printed inputs |
|---|---:|---:|
| Rock | 0 | Indeterminate without a convention for vanishing rates and infinite time |
| Ant | 0.02 | 0.02 |
| Honey-bee | 0.18 | 0.175, rounds to 0.18 |
| Frog | 0.48 | 0.48 |
| Octopus | 2.40 | 2.40 |
| Human, awake | 34.0 | 34 |
| GPT-4 | 0.08 | (800/100) × 0.10 × 0.01 = 0.008 |
| MUES AEFL | 4.05 | (500/100) × 0.90 × 3 = 13.5 |

The two disputed rows would require different reference products. Even allowing ±50 Hz for both frequencies and half a last displayed unit for each other input and output, the first row requires a reference product at most 850 × 0.105 × 0.015 / 0.075 = 17.85. The second requires at least 450 × 0.895 × 2.5 / 4.055 > 248.30. They cannot share one scale under those tolerances. The recalculation establishes no empirical ranking, consciousness measurement or AI capability.

## 7. Can all τ scores be converted from one scalar?

**Clarification to FORMAL-UNITY-01.** Our earlier basis required numerator equality too generally. For two ratios N₁/D₁ and N₂/D₂ with nonzero denominators, equality on their common domain is equivalent to N₁D₂ = N₂D₁ throughout that domain. Equal numerators are required if the denominators are equal. For example, 1/2 and 2/4 are equal despite different numerators. No general identity has been established for the two [Unity](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/eca3a0769b47d771de25a5f256e2db67ba7818d2/ENT_Unity%E2%80%94FINAL.%20.pdf) p. 3 expressions. This correction concerns the review criterion. It leaves the printed formulas intact.

There is a stronger counterexample for [the all-pair expression](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/eca3a0769b47d771de25a5f256e2db67ba7818d2/Emergent%20Necessity%20Theory%20%28ENT%29-%20LaTex.pdf), pp. 1–2, and [the off-diagonal expression](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/eca3a0769b47d771de25a5f256e2db67ba7818d2/Universal%20coherence%20threshold%20for%20structured%20reality.pdf), p. 2 Eq. 1. Take the indices literally as ordered pairs and E(X) as positive joint Shannon entropy H. Including diagonal terms adds Σ H(Xᵢ)/H(X) to the score since I(Xᵢ,Xᵢ) = H(Xᵢ). For independent fair bits A,B,C,D, the seven-component vectors below give exact values.

| Vector | Joint bits | Sum off diagonal | τ off | τ all |
|---|---:|---:|---:|---:|
| (A,A,A,B,B,C,D) | 4 | 8 | 1 | 11/4 |
| (A,A,B,B,C,C,A XOR B) | 3 | 6 | 1 | 10/3 |

The same τ off has two distinct τ all values. No function of τ off alone recovers τ all on this class. This result does not exclude a restricted relation using additional information. Preserve each indexing rule, input domain and threshold separately.

## 8. What does the terminal observation establish?

[Operational Dynamics](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/eca3a0769b47d771de25a5f256e2db67ba7818d2/Simulationa/ENT%E2%80%94%20operational%20dynamics.%20.pdf), p. 2 Listing 1 lines 59–64 and p. 3 §2.3. When c = τ_last is finite and nonzero, κ_last = τ_last/c = 1. At zero it is undefined. Repetition under the same rule yields a constant terminal ratio wherever defined. An interval 0.98 ± 0.02 containing one cannot demonstrate an independent endpoint measurement. An estimator producing that dispersion needs separate documentation. Earlier forecasts normalized using a future endpoint would use unavailable information.

For future predictive tests, fix the instrument, units, cutoff, averaging, inequality, time of forecast and failure conditions in advance. Have an independent measurement or blinded scoring procedure establish the later outcome. A failed original test remains a failed test. Neither a positive nor an adverse finding transfers to another proposition without an explicit logical or empirical link.

## Reproduction and scope

Run `python docs/integrity-2026-12-16/mathematical_checks.py` and `python scripts/verify_ent_corrections.py` from the repository root with Python 3.12 and NumPy 2.3.5. The comparisons use isolated equations and do not run the historical simulation suite. The image labels were read visually against the hashed K84 copy. The source files and every prior finding remain available. This is a targeted AI-assisted review. It adds no external peer review or new empirical data.
