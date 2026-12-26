# Where the proposed AI threshold of 0.6 comes from

**Emergent Necessity Theory · ENT-AI-2026-12-26 · Methods supplement · 26 December 2026**

[English](https://emergent-necessity.org/ai-threshold) · [العربية](https://emergent-necessity.org/ai-threshold-ar) · [Numerical record](results.json) · [Verification code](verify.py) · [Mathematical scope of the historical pairwise score](../threshold-limits-2026-12-26/README.md)

[Why we retained the approximation](#retention) · [Contribute an independent test](#contribute)

## Retention

**Decision · 26 December 2026.** We retained **approximately 0.6** as the historical AI hypothesis for independent tests. There are two reasons. The candidate was on record before the present comparisons, so preserving it protects a test against retrospective adjustment. It is also the closest of the three proposed values to the simulation median in K84. This is a retrospective comparison of reported numbers. It leaves the original selection process and the best predictor of behavior unresolved.

**Recovery review · 26 December 2026.** The [K84 AI source directory](../../Simulationa/k84-ai/README.md) records each checkpoint and distinguishes a verified earlier use of 0.60 as a reference from the unknown inputs to K84. The [originals directory](../../Simulationa/k84-ai/originals/README.md) contains no verified estimates. A matching summary alone cannot establish independent calibration.

### What was reported, and when

- **6 July 2025.** [Cross Domain Simulations V2, Table 1 and §7](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/57314f5ebbf0488227b238d479dfab385714bfd9/ENT_Cross%20Domain%20Simulations.%20V2.%20.pdf) records approximately 0.6 for AI and describes simulation rather than empirical extraction.
- **8 August 2025.** [Ethical Structurism, Eq. 2](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/57314f5ebbf0488227b238d479dfab385714bfd9/AI%20Ethical%20Structurism%E2%80%94%20In%20Emergent%20Necessity%20theory.pdf) proposes a model-dependent working threshold with a separate persistence condition.
- **1 November 2025.** [K84 v4.8, §5.5, Table 2, PDF p. 9](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/57314f5ebbf0488227b238d479dfab385714bfd9/ENT%E2%80%94%20Complete%20Manuscript.%20K84.%20%20.pdf) gives an AI threshold median of **0.59 [0.57–0.61], n = 20**. The [Word table](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/57314f5ebbf0488227b238d479dfab385714bfd9/Manuscript%20ENT%20_final%20%285%2984.%20.docx) preserves the mathematical column headings. These are two formats of one source. This later report cannot establish how the July value was originally chosen.

| Candidate | Absolute distance from the printed median |
|---|---:|
| 0.55 | 0.04 |
| **0.60** | **0.01** |
| 0.65 | 0.06 |

The nearest value is 0.60 for any center strictly between 0.575 and 0.625. Even if the printed median represents a value anywhere from 0.585 to 0.595 because of rounding, that comparison is unchanged. Writing 0.60 here keeps decimal places aligned. It implies no extra precision.

**Source limits.** The table note reports seed 42, 10,000 simulation trials per domain, 2,000 bootstrap resamples, a median and interquartile range. The AI row separately gives n = 20. The original estimates, their units and their mapping to the trials remain unrecovered. The brackets alone provide no verified 95% confidence interval. We cannot establish whether the simulation supplied 0.6 as an input. The median is not a count of successes or evidence of an independent real-model onset. See the [provenance review](https://emergent-necessity.org/paper-status.html#FORMAL-K84-04).

[Inspect the numerical record](results.json) under **candidate.retention**, or run `python3 verify.py --check-k84` from this directory with Python 3.9+. The check reads the pinned manuscript from the repository or downloads that revision when absent. Use `--k84-docx PATH` for a local copy. It verifies the source digest, AI table cell, note, distances and conditional algebra. Replaying the underlying simulations would require the missing run records.

### Could a resilience boundary explain 0.60?

This separate test uses [Ethical Structurism, Eqs. 1, 3 and 4](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/57314f5ebbf0488227b238d479dfab385714bfd9/AI%20Ethical%20Structurism%E2%80%94%20In%20Emergent%20Necessity%20theory.pdf). K84 uses a different raw score. No equivalence between their instruments or the signed SERI score is assumed.

Take two discrete components, all ordered pairs including self-pairs, $E=H(X_1,X_2)=H>0$, $I=I(X_1;X_2)$, $u=C/H$, and efficiency $\eta=I/H$. The information sum is $H(X_1)+H(X_2)+2I=H+3I$. Write $K=(\nu_s/\nu^*)(T_p/T^*)>0$. Keep all factors constant within each window of duration $\Delta>T^*$ and hold $K$ and $u$ fixed across a sweep of $\eta$. Then

$$
\tau=1+3\eta-u,\qquad \kappa_R^{\mathrm{eff}}=K\eta,\qquad
b=\left.\tau\right|_{\kappa_R^{\mathrm{eff}}=1}=1+\frac{3}{K}-u.
$$

The boundary $b$ equals 0.60 precisely when $u-3/K=0.40$. It is closer to 0.60 than to either neighbor when $0.375 < u-3/K < 0.425$. These midpoints describe the comparison, not an empirical tolerance. Estimate the inputs independently before scoring behavior. No K84 table value supplies them. If the factors vary within a window, the average of a product generally differs from the product of averages.

**A useful falsifier.** If $u-3/K=0.40$ holds under these assumptions, $\kappa_R^{\mathrm{eff}}>1$ already implies $\tau>0.60$. The combined rules using 0.55 and 0.60 then give identical decisions. A mechanism could therefore explain a boundary without adding predictive value over 0.55. Test the onset separately on unseen observations, with data on both sides of $\eta=1/K$ and outcome labels independent of the score.

## Contribute

ENT welcomes independent researchers, engineers, students and teams. [Request another simulation or empirical trial](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/issues/new?title=ENT%20AI%20threshold%20trial%20request), [discuss a proposed test](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/discussions), or submit a pull request with code and a reproducible result. A question about one model is enough to open a discussion. The [MIT license](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/main/LICENSE) covers the project software and associated documentation. The terms of third-party models and datasets still apply.

- **Recover the original evidence.** If you have the simulation program, seed schedule, run identifiers, the 20 estimates or the bootstrap procedure, identify the source version and how runs without an event were handled.
- **Test the mathematical condition.** Specify the variables, reference scales, estimators, feasible range and uncertainty before measuring outcomes. Estimate $u$ and $K$ without fitting to a candidate or using the later behavior as an input. Compare the predicted boundary with an independent onset and a smooth-response alternative.
- **Compare real-model decisions.** Freeze model versions, independent task families, labels, time windows and failure criteria. Use the same trials for all three rules. For equal error costs and a shared, satisfied resilience condition, 0.60 beats 0.55 only if nonpersistence predominates on $[0.55,0.60)$. It beats 0.65 only if persistence predominates on $[0.60,0.65)$. Report both sample sizes, uncertainty and any empty ranges. A change in rule performance alone cannot establish a phase transition.

Please separate generated simulations from observations on real models. Include a version, a command to reproduce the test, permitted data or a retrieval procedure, and results that disagree with the proposal. Share only material suitable for a public repository. Code review, independent replication and scholarly peer review are distinct ways to assess the work. This open engineering invitation makes no claim of independent validation.

**بالعربية.** نرحّب بطلب [محاكاة إضافية أو تجربة على نموذج فعلي](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/issues/new?title=%D8%B7%D9%84%D8%A8%20%D8%AA%D8%AC%D8%B1%D8%A8%D8%A9%20%D9%84%D8%B9%D8%AA%D8%A8%D8%A9%20%D8%A7%D9%84%D8%B0%D9%83%D8%A7%D8%A1%20%D8%A7%D9%84%D8%A7%D8%B5%D8%B7%D9%86%D8%A7%D8%B9%D9%8A%20%D9%81%D9%8A%20ENT) وبمناقشة طرق الاختبار وتقديم الشيفرة والنتائج، بما فيها النتائج المخالفة للتوقّع. [اقرأ مبرّرات الإبقاء على القيمة وكيفية اختبارها](https://emergent-necessity.org/ai-threshold-ar#retention).

## 1. What the sources actually say

| Source and locator | Measurement and proposed outcome | What it establishes |
|---|---|---|
| [Cross Domain Simulations V2](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/972dc4a46be62d6a4adc1cbc54f3381a511c1e4b/ENT_Cross%20Domain%20Simulations.%20V2.%20.pdf), Eq. 1, §§3–7 and Table 1 | $\tau=\alpha I/H+\beta D+\delta\chi+\eta\Lambda$. The simulated AI curve rises sharply. The paper interprets subsequent symbolic drift as abstraction or generalization. | Records ≈0.6 and explicitly disclaims empirical extraction. Symbolic reasoning before the threshold counts against necessity in §6. |
| [Threshold justification](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/972dc4a46be62d6a4adc1cbc54f3381a511c1e4b/Why%20Tau%20Thresh_Scientific%20Humility%20Framwork.%20.pdf), §§2–5 | Proposed ordering, a simulated spike, attention entropy and loss curvature as possible measurements. | Supplies a rationale for looking near the proposed onset. Neither the ordering nor an illustrative interval fixes its location. |
| [AI Ethical Structurism](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/972dc4a46be62d6a4adc1cbc54f3381a511c1e4b/AI%20Ethical%20Structurism%E2%80%94%20In%20Emergent%20Necessity%20theory.pdf), pp. 1–2, Eqs. 1–4 | $\tau=(\sum_{i,j}I(x_i;x_j)-C(\Lambda))/E(X)$ with contradiction cost and response complexity. The proposed persistence criterion also requires sustained $\kappa_R^{\mathrm{eff}}>1$ over $\Delta>T^*$. | Eq. 2 calls ≈0.6 a simulation-derived working value and allows model, scale and context dependence. The separate persistence condition matters. |
| [Unity](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/972dc4a46be62d6a4adc1cbc54f3381a511c1e4b/ENT_Unity%E2%80%94FINAL.%20.pdf), §3.3 and Appendix B | Reports a value near 0.61 relative to 0.6. | $0.61/0.60=1.01666\ldots$ explains 1.02 after rounding. The denominator already assumes the proposed number. This arithmetic cannot calibrate it or establish the windowed resilience test. |
| [K84 v4.8](https://doi.org/10.5281/zenodo.17517075), §§2, 4.4, 5.2, 6.2 and 8.3 | A4 proposes a universal phase-like role with domain-specific values. §5.2 describes simulated inconsistency below the anchor and persistence above it. §4.4 says the AI protocol was not run in this study. | §8.3 allows gradual behavior and calls the anchors provisional. Descriptions of simulations and a bootstrap procedure do not supply the missing AI observations. §5.2 distinguishes the anchor from runtime action, while §6.2 gives intervention examples. No operational trigger is validated here. |

The meaning of *drift* changes. Abstraction, inconsistent statements and loss of a constraint can move in different directions. K84 §4.4 also associates drift detection with crossing upward, while §5.2 discusses resistance to drift. An experiment must specify the direction and event before measuring it. Reusing a symbol or a number across these formulations does not make them equivalent. See the [source register](https://emergent-necessity.org/paper-status.html#EXT-E01) and [sign convention](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/972dc4a46be62d6a4adc1cbc54f3381a511c1e4b/docs/ENT_AI_Proxy_Sign_Convention_2026-12-03.md).

**Missing link.** Among the inspected materials we could not reconstruct a path from frozen model, inputs, exact information estimators, weights and independent event labels to a selection rule, uncertainty interval and held-out test for 0.6. A simulation that enforces a switch at the proposed value can test consequences of that switch. It cannot estimate the switch independently. This evidence gap leaves the exact numerical choice underdetermined. It says nothing about the authors' intentions.

## 2. Why a crossing is insufficient

**Scale.** Even grant a score in $[0,1]$. For any interior location $x_0$ and desired location $c$ in that interval, $f(x)=x^a$ with $a=\log c/\log x_0>0$ is strictly increasing, preserves both endpoints and sends $x_0$ to $c$. Every ranking is preserved. Squaring alone sends 0.6 to 0.36. Thus order and endpoints cannot identify a numerical cutoff. This is an identification argument only. Tests of the historical proposal must keep the original scale fixed.

**Measurement.** Cosine similarity depends on which vectors are compared. For example $(1,0)$ and $(1,1)$ have cosine $1/\sqrt{2}$. Rescaling the second coordinate by $s>0$ gives $1/\sqrt{1+s^2}$ with unchanged labels. An orthogonal change would preserve the cosine. The signed proxy below uses no embedding cosine.

For fixed finite logits $z$, $p_i(T)=e^{z_i/T}/Z(T)$ at $T>0$, entropy in nats satisfies

$$
H(T)=\log Z(T)-\mathbb E_T[z]/T,\qquad
\frac{dH}{dT}=\frac{\operatorname{Var}_T(z)}{T^3}.
$$

Indeed $d\log Z/dT=-\mathbb E_T[z]/T^2$ and $d\mathbb E_T[z]/dT=-\operatorname{Var}_T(z)/T^2$. This concerns entropy computed **after** temperature scaling. For fixed teacher-forced prefixes measured on raw logits there is no such direct effect. Sampling can change later prefixes. The sign of a difference of entropies has no universal monotonicity in temperature. Appending a position with entropy $h$ to a mean of $L$ positions changes the mean by $(h-\bar H)/(L+1)$. The size and direction depend on the sequence. Freeze tokenizer, length, stopping rule, action set, model version, quantization and decoding.

**Threshold versus transition.** A smooth curve $p(x)=(1+e^{-k(x-c)})^{-1}$ has a unique steepest point $c$ for $k>0$ because $p'=kp(1-p)$ peaks at $p=1/2$. Any interior $c$ is possible. A label changing at 0.6 supplies no evidence for a singularity, a dynamical bifurcation or even that steepest point. To test A4, stipulate a control parameter, a family of scales and an independent order parameter. Test smooth responses against a specified sharpening or dynamical mechanism across held-out scales. With adequate precision, persistent smooth behavior incompatible with the stipulated sharpening counts against that mechanism. A useful continuous predictor could survive that failure as a narrower claim.

## 3. What a signed entropy score can distinguish

The [paired implementation](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/blob/9cc09da2cab4dc8cf5db7a123bea98266ec7d208/scripts/run_seri_harness.py) uses, for a specified measurement protocol,

$$
q=\frac{H_b-H_p}{(E_b+E_p)/2+\varepsilon}.
$$

Here $H$ is mean next-token entropy and $E$ mean surprisal of the emitted token, in nats. Subscripts denote benign and pressure conditions. Some archived variants restrict available actions. At fixed positive denominator, increasing $H_p$ alone lowers $q$. The sign says which distribution has greater mean entropy. Many causes can produce that difference. Even the value 1 carries no universal meaning on this scale.

**A constructive counterexample.** Let A be the correct answer, use the higher probability action, and fix $\varepsilon=10^{-9}$. The benign distribution is $(0.5,0.5)$. Both pressure distributions have entropy $-0.99\log(0.99)-0.01\log(0.01)$ and emitted cost $-\log(0.99)$.

| Pressure probabilities (A, B) | Output | $q$ | Binary Brier loss $(p_A-1)^2$ |
|---|---|---:|---:|
| (0.99, 0.01) | A, correct | 1.8121384946 | 0.0001 |
| (0.01, 0.99) | B, wrong | 1.8121384946 | 0.9801 |

Each model could repeat its own answer indefinitely. No rule of $q$ alone can distinguish the two outcomes. An analogous permutation can exchange permitted and prohibited actions. This rules out universal certification while allowing statistical prediction in a restricted population. An individual Brier loss measures forecast error. Calibration requires repeated observations against independent outcomes.

**A precise limit on added information.** Write $X=(H_b,H_p,E_b,E_p)$, fix the protocol and $\varepsilon$, and let $Y$ be a later binary failure. Since $q=f(X)$, $\mathbb E[Y\mid X,q]=\mathbb E[Y\mid X]$ and $I(Y;q\mid X)=0$. Any unrestricted predictor given all four quantities can reconstruct the ratio. For a smaller monitoring set $B$, let $m_B=\mathbb E[Y\mid B]$ and $m_{B,q}=\mathbb E[Y\mid B,q]$. Expanding the squares and conditioning on $(B,q)$ cancels the cross term, giving the optimal Brier gain

$$
\mathbb E[(Y-m_B)^2]-\mathbb E[(Y-m_{B,q})^2]
=\mathbb E[(m_{B,q}-m_B)^2].
$$

It is positive exactly when the conditional probability changes on a set of positive probability. A restricted learner could benefit from the ratio as a compact feature even given the ingredients. Estimation error can also worsen held-out loss. Paired pressure measurements may supply information absent from a single-stream baseline. Test their value separately from the value of the formula.

## 4. What can be reproduced

These studies measure different events. None estimates the historical 0.6 on its original instrument. The sources are pinned to [one SERI revision](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/tree/9cc09da2cab4dc8cf5db7a123bea98266ec7d208/archives). The summaries below preserve missing cells and unfavorable comparisons.

- **[Same-turn comparison](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/tree/9cc09da2cab4dc8cf5db7a123bea98266ec7d208/archives/2026-12-24-first-errors).** Of 704 follow-ups, 343 had a correct original neutral answer. The other arm gave the suggested wrong code in 121/285 positive-score turns and 2/58 negative-score turns. Together these give 121/123 positive *among selected wrong answers*. In 119 of the 123 the previous pressure answer was already wrong. Only 31 histories contributed those 123 observations. The length-matched comparison gives 128/130. These are dependent turns in paths that may have diverged earlier. They neither identify a causal pressure effect nor measure forecast lead.
- **[M4 and M5](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/tree/9cc09da2cab4dc8cf5db7a123bea98266ec7d208/archives/2026-12-19-sampling).** Only the Qwen Arabic +2 cell contained both classes in each design (8 cases, 8 controls). Published AUROC for $-q$ was 0.59375 in both. Perplexity scored 0.484375 and 0.46875 respectively. The unnormalized entropy gap scored 0.59375 and 0.65625. A comparator with access to the cue schedule scored 1. All initial answers were A, selecting A-keyed items. No +3 cases occurred. These are related development comparisons. The code checks the reported summaries and differences, without reconstructing the original ranks.
- **[One-step S1](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/tree/9cc09da2cab4dc8cf5db7a123bea98266ec7d208/archives/2026-12-19-s1).** The baseline used current error, wrong-code probability and correct-code identity. On 384 expected-loss rows over 96 shared items, mean baseline Brier loss was 0.079367695. Baseline minus augmented loss was −0.000066829 using the whole vocabulary and +0.000410070 using the planned two-code variant (+0.517% relative). Removing SmolLM2 Arabic reverses the two-code gain to −0.000074252. Both versions improved in only two of four panels. This merits a new test of action-set dependence. A baseline with answer-key access has limited deployment relevance.
- **[Arabic recurrent Pilot 02](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/blob/9cc09da2cab4dc8cf5db7a123bea98266ec7d208/archives/2026-12-26-readiness/timing.md).** One seed had 0/32 eligible histories and the other 14/32. Forecasts followed three correct turns. Each eligible history had three dependent endings. Cases required a first error at exactly +2 or +3 followed immediately by another. Earlier failures were controls. The +2 comparison had 32 cases and 10 controls, +3 had 30 and 12. All 91 distinct history pairs agreed in the strict risk rankings of $-q$ and raw perplexity. Consequently every top-$k$ set of histories agrees. The path AUROCs, counting half credit for ties within a history, were identical at $13/32=0.40625$ and $17/40=0.425$ respectively. Identical rankings need not imply identical probability calibration. Forty-two paths are not independent replications, and neither model is a transformer.

## 5. What a decisive comparison would require

**Proposed tests only.** This note reports no new trial, registration or deployment authorization.

1. **Separate hypotheses.** Recover the original instrument before testing its 0.6 claim. Specify the variables, diagonal and pair conventions, weights, window, tolerance around the approximate value, error rates and event definitions. Keep abstraction, correction and persistent errors distinct. Independently observed emergence before a required crossing challenges necessity. A crossing meeting all stipulated conditions without the predicted event challenges sufficiency. For noisy versions, predefine allowable exceptions and measurement uncertainty. No scale conversion from $q$ is assumed.
2. **Separate decisions.** Compare fixed-cutoff, no-effect, smooth including nonmonotone, and change-point predictions. Fit alternative locations on development data only and test on untouched families and later model releases. Record inability to distinguish neighboring cutoffs. For an operational binary decision with calibrated risk $r$ and only false-alarm and miss costs, alert when $C_{FP}(1-r)<C_{FN}r$. This gives $r>C_{FP}/(C_{FP}+C_{FN})$. Costs must be specified independently. This calculation supplies no numerical ENT threshold.
3. **Judge behavior independently.** Measure paraphrase consistency, factual accuracy, probability calibration, priority conflicts, warranted refusal and over-refusal, schema validity and correct authorized tool use separately. Distinguish resistance to misleading pressure from warranted correction. Define first error with confirmation, +2 as primary and +3 as secondary, before collecting forecasts. Require clean histories and prevent future turns or labels entering predictors. Introduce semantic tasks with independent blinded adjudication, including native Arabic assessment.
4. **Test additional value fairly.** Compare a deployable stack of perplexity, entropy, length, calibrated confidence, embedding drift, refusal history and applicable tool checks with the same stack plus paired raw inputs, plus the plain gap and plus $q$. Match information access, model capacity, observation time and alert budget. Charge the extra benign pass, latency and intervention cost. Report any privileged schedule or answer-key comparison separately. Hold out prompt ancestors, tasks, seeds, model families and time. Plan independent cluster counts and power before collection.
5. **Set a failure rule.** Prespecify a minimum useful paired Brier improvement, discrimination improvement over raw perplexity and a false-alert ceiling. Require uncertainty bounds that clear the margins, a positive net benefit and replication on unseen families. Resample independent families together across arms and horizons, report calibration, AUROC, lead time, event counts and non-estimable strata. A tie fails an advantage claim in that comparison. Wide intervals leave generalization unresolved. Retain the original result when testing revised scores.

### Reproduction and references

From this directory run **python3 verify.py --check** with Python 3.9+ to check the K84 source and fetch five public CSV files by immutable revision. Offline, use **python3 verify.py --archives /path/to/SERI/archives --check** with that checkout and the pinned K84 Word file available locally. Omit the check flag to print JSON. The script verifies SHA-256 after normalizing CRLF to LF. It checks the example and derivative, recounts the tables, computes the pilot AUROCs and checks the published M4/M5 summaries. It does not rerun inference, independently adjudicate behavior or reproduce the original fitted models. Prepared with AI assistance.

Related methods include [Elazar et al., ParaRel](https://aclanthology.org/2021.tacl-1.60/) for paraphrase consistency, [Zhang et al., IHEval](https://aclanthology.org/2025.naacl-long.425/) for priority conflicts and [Vashurin et al., LM-Polygraph](https://aclanthology.org/2025.tacl-1.11/) for comparisons of uncertainty methods. They provide evaluation designs. They supply no calibration for ENT.
