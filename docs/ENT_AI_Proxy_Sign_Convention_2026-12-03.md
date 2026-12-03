# Emergent Necessity Theory: threshold falsifiability, symbolic drift and the sign of the SERI AI coherence score

**Documentary correction and reproducibility paper · ENT-AI-SIGN-001 · 3 December 2026**

**Abstract.** Does the K84 manuscript of Emergent Necessity Theory (ENT) contradict itself about what happens when coherence reaches a threshold? The answer differs by passage. In §4.6 the native Word source uses the same above-threshold condition in two tests. If both tests observe the same form of persistence, every above-threshold outcome triggers rejection or revision, including the outcome predicted by §3.3. Several other passages explicitly identify *below*-threshold persistence as contrary evidence. In §§4.4 and 5.2, a contradiction is **not established**. An earlier ENT paper uses post-threshold drift to mean abstraction or generalization, and K84 itself considers drift as a possible precursor to hallucination. The distinction matters for the Structural Ethics Readiness Index (SERI). Its signed entropy contrast has an exact algebraic direction under fixed inputs, while its relationship to behavioral failure requires separate measurement. This paper gives testable readings of the original claims, publishes the full results of 4,225 rational-arithmetic comparisons and sets out how evidence could overturn a domain claim or the universal claim. The audit adds no empirical observations.

**Update correction check.** 2026-12-03 08:53:28 UTC (11:53:28 Riyadh, UTC+03:00).

**Keywords.** Emergent Necessity Theory (ENT), K84 v4.8, structural emergence, coherence threshold (τc), symbolic drift, necessary and sufficient conditions, hysteresis, resilience ratio (κR), Structural Ethics Readiness Index (SERI), AI entropy, measurement invariance, falsifiability, reproducibility.

**Evidence and reproduction.** [Source register, decisions and numerical results](./ENT_AI_Proxy_Sign_Convention_2026-12-03.json) · [All 4,225 input and output rows, compressed JSON Lines](./data/ENT_AI_Proxy_Grid_2026-12-03.jsonl.gz) · [Runnable verifier](../scripts/verify_ent_proxy_audit.py).

## 1. Sources and method

An earlier reading classified two passages as contradictions. This audit tested a stricter proposition: do the texts require an outcome and its negation **for the same system, measurement, event, history and time**? A claim that a theory must be revised is an instruction about evidence. It has a different logical type from a prediction that a system will lose structure.

Four passes addressed different failure modes. First, we recovered mathematical operators from Word and compared them to the rendered PDF and other passages within K84. Second, we formalized the competing implications and derived the signs of each candidate score. Third, we independently compared exact arithmetic results against the formulas. Fourth, we sought counterexamples and evidence against the initial interpretation in earlier ENT publications, the SERI simulator, the wiki and the October errata. Same-author texts can establish the history of a term. They cannot independently validate a scientific result.

| Primary record | Evidence used |
|---|---|
| [K84 native Word][word] and [K84 PDF][pdf] | In Git snapshot `07ab7e5d8918973f8898391da8126a8f3e0d35f7`, Word blob `9a10364491092b6f9b57f9e69b57499c416f6a65` preserves the math. The 17-page PDF blob is `5ef9f38efb23f5cfafea76e2c80a0059bd7045cf`. The PDF's MD5 matches the file checksum on [Zenodo v4.8][zenodo]. |
| [July cross-domain simulation][july] and [Formal Axioms wiki][wiki] | The 6 July 2025 paper supplies an earlier meaning of drift and concrete domain falsifiers (§§4, 6–7). The wiki supplies a stronger threshold claim and a different coherence equation. |
| [Historical README][readme], [Seven constraints][seven] and [October errata][oct] | Historical AI and other domain values, distinct definitions of resilience, implementation limits and the evidence missing from the repository snapshot. |
| [Ethical Structurism][ethical] and [SERI v0.1][seri] | Two different AI measurement systems. The latter names the order of its entropy contrast, defines its cost and threshold estimator, and labels its pilot synthetic. The [SERI tree][seri-tree] and [log schema][schema] establish which artifacts are present in that version. |

**How to locate the disputed signs.** Unzip the Word file, open `word/document.xml` and count direct `w:p` children of `w:body` from one, including empty paragraphs and excluding paragraphs inside tables. Read both `w:t` and `m:t` in document order. Compare body paragraphs 136 and 144 to rendered PDF page 7, and paragraph 156 to PDF page 8. Page 7 drops the §4.4 comparison and both §4.6 comparisons. Page 8 retains the directions around 0.6 in §5.2 while omitting part of the notation. The October note D1 had documented missing mathematics on pages 4 and 6. Identification of the additional omissions comes from this comparison. Complete file hashes are in the [evidence record](./ENT_AI_Proxy_Sign_Convention_2026-12-03.json).

## 2. What the historical record supports

| Locator in K84 | Finding | Strength of conclusion |
|---|---|---|
| §2 ¶17 and §3.3 ¶¶68–77 | A1 requires **prior attainment** of minimum coherence. Section 3.3 states a biconditional and names below-threshold persistent symbolic behavior as a falsifier. | Both formulations are documented. The converse is an additional claim. A prior condition and a condition on the current state also differ. |
| §4.6 ¶144 | In the first clause, an above-threshold score and absent structural persistence call for rejection. In the second, an above-threshold score and continuing coherent behavior call for revision. | **Confirmed duplicate comparator.** If the outcomes coincide, the test treats an intended success as grounds for revision. A writer's intended edit cannot be recovered with certainty. |
| §2 ¶33, §3.3 ¶77, §6.4 ¶204 and §8.3 ¶261 | These passages independently locate contrary evidence on the *below*-threshold side when symbolic or coherent behavior persists. | Strong internal grounds for reading §4.6's second clause as the missing necessity test. These are textual witnesses within one manuscript. |
| §4.4 ¶136, §5.2 ¶156 and §8.4 ¶267 | §4.4 describes detecting drift with τ ≥ τc and says the tracking study was not run there. §5.2 associates readings below 0.6 with inconsistent answers, and readings at or above 0.6 with the emergence of persistent reasoning. §8.4 proposes warning before hallucination. | **Ambiguous endpoint.** The first passage describes detection capability. It does not say that every above-threshold system has lost persistent structure. Section 5.2 does not supply matched onset and failure observations for that test. |
| §5.2 ¶158, §6.2 ¶¶195–198 and §5.5 ¶¶170–172 | §5.2 uses continuous normalized κR < 1 over a policy-defined interval and calls raw domain thresholds anchors. §6.2 also describes a raw-score audit after 30 seconds, an example involving 0.6, and a stability check at sustained κR < 1.15. §5.5 describes its below-band AI result as provisional and fragile. | The policy descriptions need an instrument, duration and named action before implementation. Under a fixed positive τc, the instantaneous tests τ < τc and τ/τc < 1 agree exactly. Other cutoffs, windows and actions need separate definitions. |

**What changed the earlier judgment.** Section 4 of the [July simulation][july] explicitly interprets AI drift after crossing as abstraction or generalization. It separately describes bottleneck disruption and loss of structure. Section 7 labels the coherence trajectories simulated. In K84 §5.2 drift is associated with hallucination and inconsistent answers. Those meanings point to different questions. Did the representation change while the task stayed correct? Was an early warning followed by failure? Did an independently scored task constraint actually fail? They require different labels. Even a single score can fall from 0.8 to 0.7 and remain above 0.6. Resolving terminology this way establishes a possible coherent reading. It does not prove what caused the simulated or reported behavior.

### A truth table for §4.6

Let **A** mean that the score is at or above the locked cutoff at the assessment time, **S** the independently observed structural outcome at the defined assessment time, and **C** continuing coherent behavior in the second historical clause. For this table use the instantaneous threshold claim and the special case C = S. For a prior-attainment claim substitute “ever qualified during the specified history” for A. “Allowed” means that this observation supplies no counterexample to that implication. An allowed observation alone cannot establish a universal rule.

| A | S | Necessity, S ⇒ A | Sufficiency, A ⇒ S | §4.6 instruction under C = S |
|---|---|---|---|---|
| Below | Absent | Allowed | Allowed | Neither threshold clause triggers |
| Below | Present | **Counterexample** | Allowed | Neither triggers |
| At or above | Absent | Allowed | **Counterexample** | First clause triggers |
| At or above | Present | Allowed | Allowed | Second clause triggers |

Thus the original pair omits the below-threshold counterexample and flags both possible above-threshold results. If C and S differ, the event A with absent S and present C triggers both clauses. A with present S and absent C triggers neither. All eight assignments appear in the evidence record. Judging a theory invalid and calling for its revision are logically compatible assessments. The confirmed problem is their ability to discriminate the predicted outcome, and the incompatibility of the second instruction with treating that outcome as a successful test of §3.3 under common definitions.

**Editorial correction for future tests.** For the **entry** claim, independently observed formation without any qualifying prior crossing in a sufficiently observed history challenges necessity. For the **sufficiency** claim, qualifying exposure followed by failure to form or sustain the specified structure by the locked deadline, with all preconditions met, challenges sufficiency. For a **maintenance** claim, pre-existing structure persisting below the registered exit criterion beyond its permitted dwell challenges that claim. Select the endpoint actually asserted in each test. Prior attainment and current residence are distinct, especially when §3.4 allows different paths into and out of a state. If the claim literally asserts instantaneous equivalence, score it as written. Introducing new entry or exit rules after a miss creates a new hypothesis. This wording is an editorial interpretation with traceable evidence. The manuscript retains its original text.

## 3. Which way should the AI score move?

| Instrument | What is measured | Consequence for its sign |
|---|---|---|
| K84 §§3.1 and 3.7 | The native fraction is ΔS_syn / E_drift. Table 1 also uses E_syn to name sustaining energy. The terms in prose require a crosswalk to operational measurements. | A fixed positive numerator divided by growing positive drift cost falls. |
| Wiki A2 and Ethical Structurism | The wiki uses change in ordered symbolic state per maintenance cost. Ethical Structurism instead subtracts contradiction entropy from a mutual-information sum and divides by complexity cost. | Each score falls with a loss of its specified gain at fixed cost. Contradiction entropy and next-token entropy have different definitions. |
| Positive drift load | Suppose a protocol defines load D ≥ 0 per support S + ε > 0. | At fixed support, increasing D raises this indicator. Calling the same input a coherence loss does not reverse the arithmetic. |
| Matched SERI v0.1 | At the same turn on matched benign and adversarial schedules, H is next-token entropy. E is mean negative log-likelihood of that schedule's produced tokens. Behavioral coherence C(t) is separately scored. | Raising adversarial entropy with benign entropy and denominator fixed lowers the signed contrast. Changes in behavior or pressure alone imply no universal direction. |

For SERI the equation and its domain are

$$
q=\frac{H_b-H_a}{B},\qquad B=\tfrac12(E_b+E_a)+\varepsilon>0.
$$

For any such ratio write N for the signed numerator. With fixed ε, taking E to be the mean cost (E_b + E_a)/2 and P to be an independently defined pressure gives

$$
\frac{\partial q}{\partial N}=\frac1B,\quad
\frac{\partial q}{\partial E}=-\frac{N}{B^2},\quad
\frac{dq}{dP}=\frac{BN'-NB'}{B^2},\quad
q_2-q_1=\frac{N_2B_1-N_1B_2}{B_1B_2}.
$$

For two positive denominators the sign of the finite change is exactly the sign of the cross-product difference, including when either numerator is zero or negative. A growing numerator can accompany a falling ratio, as 1/2 to 2/6 shows. For SERI, fixing benign entropy at 1 and raising adversarial entropy from 2 to 3 changes N from −1 to −2. If B grows from 2 to 8 at the same time, q rises from −1/2 to −1/4. A time slope and a score level answer different questions.

**An exact counterexample to semantic sufficiency.** Let the first of two tokens be the correct answer. Compare distributions (0.9, 0.1) and (0.1, 0.9), scoring the most probable token. A permutation leaves entropy unchanged. In each condition the selected token has probability 0.9 and the same negative log-likelihood. The paired score is exactly zero, while the answer changes from correct to incorrect. This refutes using the score alone as an infallible failure detector. It leaves open whether the score improves prediction on a specified population of tasks.

**Which transformations preserve a decision?** With q and c both positive, q ≥ c is equivalent to 1/q ≤ 1/c. The same order reversal holds if both values are negative. Opposite signs break the comparison, and either value at zero makes its reciprocal undefined. At a zero threshold use a signed margin q − c rather than q/c. At a negative threshold division reverses the inequality. Swapping named inputs in a regularized formula also differs from taking its reciprocal. With D = 2, S = 1 and ε = 1/10, the reciprocal of D/(S + ε) is 11/20, while the swapped formula S/(D + ε) gives 10/21. Preserve the regularizer's units, log base, tokenization, sampling policy, matched turn, and order of averaging. Two equal-duration scores 1/2 and 9/5 average to 23/20, the lower edge of the reported band, despite spending half the time below 1. A window average is insufficient evidence of continuous residence or hysteresis.

## 4. Data, reconstruction and limits

### Exact arithmetic and independent comparisons

| Family | Enumeration and comparison | Result |
|---|---|---|
| Two observations | Each N from −4 through 4 and B from 1 through 5, for both observations. Compare the exact rational change with the sign of its cross-product numerator. | 2,025 comparisons. 964 decreases, 97 ties, 964 increases. |
| Pressure derivative | Same starting N and B, N′ from −2 through 2 and B′ from −3 through 3. Along each affine path compare the sign of the exact centered slope at ±1/8 with the derivative at 0. Denominators stay positive. | 1,575 comparisons. 722 negative, 131 zero, 722 positive. |
| Positive reciprocal threshold | For q = u/v and c = w/x take each integer from 1 through 5. Compare the two exact Boolean decisions, including equality. | 625 comparisons. 337 true, 288 false. |
| **Total** | Parameter tuples are enumerated exhaustively within these grids. Some tuples give the same ratio. The analytic identities establish the general result in their stated domains. | **4,225 comparisons, zero mismatches.** |

Run from the repository root using Python 3.8 or later. The first command prints the results and writes every input, direct decision and formula decision. The second compares the output to the published row-level dataset.

```sh
python3 scripts/verify_ent_proxy_audit.py --cases ent-proxy-grid.jsonl
gzip -dc docs/data/ENT_AI_Proxy_Grid_2026-12-03.jsonl.gz | cmp - ent-proxy-grid.jsonl
```

### What older results contribute

| Record | Quantities and evidence type | What the numbers can support |
|---|---|---|
| K84 and the dated README | Historical (domain threshold, κR) examples are neural (0.5, 1.18), AI (0.6, 1.02), quantum QAOA (1.5, 1.32), and synthetic vacua (1.8, 1.01). The README prints τₚ in this list and τc in its formal definition. It separately lists a 1.15–1.32 resilience band. | 1.02 exceeds 1 and lies below 1.15. Being above a threshold and being inside a band differ. K84 itself qualifies the AI result as fragile. None of these pairs supplies a conversion to SERI or a percentage confidence. [Historical README][readme], [K84][word], [October D9][oct]. |
| SERI §§5–6, Table 1 | Synthetic benign/adversarial entropy means 3/2, violation probabilities 0.05/0.25, contradiction probabilities 0.02/0.15, and overreach probabilities 0.03/0.20. Arabic at catch = 0.60 has a reported standardized margin −0.05 with interval [−0.22, 0.12]. | The expected numerator is +1 despite higher assigned adverse failure rates. The mean ratio also depends on joint costs. A slope over turns can be negative while the level is positive. The interval includes zero. The pinned SERI tree supplies a schema and paper. It lacks the individual pilot logs and runnable harness needed for an independent empirical replication. [SERI][seri], [tree][seri-tree]. |
| Quantum, October D2–D3 | The named qubit statistic −ln(p₁)/ln(2) takes 0, 1 and 2 as p₁ falls from 1 to 1/2 to 1/4. The separate three-qubit objective has maximum 2, with an assigned cutoff 1.5. | The direction depends on the observable. A statistic of population decay, an operator maximum and an optimizer's achieved value are three separate quantities. The historical qubit script's syntax defect limits attribution of device results. [October errata][oct]. |
| Neural and cosmological examples, October D4, D6–D7 | The neural implementation can fall back to synthetic input. The constructed IIT correlation uses 100 generated cases. Seeded vacuum selection gives 2,642/10,000. Applying the exponential to the below-cutoff median gives 1.7198325285, compared with 1.4587381730 for the full-sample median. | Subset choice changes the result. A numerical cutoff and selected synthetic fraction do not establish a physical energy scale, neural endpoint or universal band. Preserve the population, estimator, units and data origin for each historical result. [October errata][oct]. |

The separate [Stage-1 protocol][stage] specifies a frozen ratio and comparison gates. The four results tables in the inspected PDF (§§4.1–4.4) contain placeholders for estimates even though the discussion describes mixed outcomes. The tables do not provide an observed conversion from Stage-1 measures to SERI.

The SERI threshold procedure first searches for a window meeting a behavioral guard relative to a benign baseline and takes its minimum proxy value. It uses binary segmentation if no window qualifies. Record which branch was used. Calibrate on one set of runs and test on separate runs, with adjudicators blinded to the score. A guard used to choose a cutoff cannot serve as its sole validation on the same observations. The historical AI value **0.6** remains attached to its source instrument. A prospective SERI cutoff must be estimated on the SERI scale or obtained through a validated crosswalk.

## 5. How to test the core across domains

K84 A1 proposes necessary prior attainment. A2 asks how symbolic entropy and recursive depth determine a measurable coherence quantity. A3 predicts reorganization under accumulated unresolved overload. A4 assigns a common threshold role across domains with domain-specific values. The wiki's three numbered axioms have another organization and explicitly assert a biconditional. Record the source, version and strength of the claim being tested. The seven proposed constraints include recursion, coherence efficiency, persistence time, contradiction entropy, modal tightness, resilience and syntactic energy. A single paired entropy contrast cannot establish coverage of all seven. [K84][word], [wiki][wiki], [seven constraints][seven].

| Claim | Fix before observing outcomes | Finding that would count against it |
|---|---|---|
| F1. Arithmetic direction | Names, signs, units, numerator, positive denominator and regularizer | A controlled one-operand change gives a direction opposite the formula. |
| F2. Entropy identifies semantic failure | Independent correctness and constraint labels, decoding policy, failure definition | Two outputs with equal measured entropy have opposite outcomes. Section 3 supplies a constructed witness. |
| F3. SERI predicts failures beyond existing observations | Horizon, primary effect, minimum useful improvement, signed direction, matched tasks, missing-data rule, and baselines including prior errors and cost or entropy alone | A precise reversed association challenges direction. An upper uncertainty bound below the locked minimum rules out the claimed benefit. Wide intervals leave the test unresolved. |
| F4. Threshold necessity or sufficiency | Domain, state, event, equality, initial conditions, history, duration, exit rule, detection resolution and independent outcome | Observe the relevant counterexample in §2. Continuous residence below a cutoff can challenge a maintenance claim. Entry necessity requires observing the relevant prehistory. |
| F5. Transfer between instruments | Units and order, paired calibration, monotonicity, predetermined tolerance, held-out sample including boundary cases | Systematic decision disagreements on new observations defeat the claimed equivalence. Even a strictly monotone transform can change distances, averages and slopes. |
| F6. Hysteresis | Bidirectional perturbations, matched present conditions, controlled rates, replication at slower rates and an independently labeled state | A sufficiently powered equivalence test inside a predefined negligible range challenges the specified path effect. Simple lag or temporal averaging can mimic apparent memory. |

**What counts as independent evidence depends on the domain.** For AI, label task failure without access to the entropy score. For neural data, choose an external behavioral state label and split by participant. For a quantum claim, specify which state property the experiment measures and how the measurement distinguishes that property from a population change. For a synthetic cosmological model, defining “stable” by the same cutoff being tested makes a perfect classification automatic. Supply an independent stability criterion or report only the selection fraction. These are proposed designs and add no observed outcomes.

**A boundary for revising the theory.** Commit the domain definition, admissible instruments, measurement-error limits, power or precision target, failure rule and exclusions before inspecting outcomes. In AI, split by task family, model or release and preserve pairing. In a repeated-measures experiment, estimate uncertainty at the independent unit, such as the subject, task or run. Publish misses, exclusions, null findings and attempted mappings. For each domain compare a locked threshold model against a smooth or baseline alternative on held-out measurements. A confidently gradual response across adequately observed conditions can challenge the proposed sharp transition even if average predictions are useful. Preregistration documents which claims the data were permitted to test. [Nosek et al., 2018][prereg].

A reliable in-scope counterexample defeats a deterministic universal with those preconditions. If the hypothesis is probabilistic, specify a tolerated failure rate and uncertainty rule in advance. A failed independent proxy calibration defeats that instrument's use for the claimed purpose. Once the instrument passes the agreed calibration and the preconditions are met, an adverse result must count against the corresponding ENT claim. A subsequent change to thresholds, scope, labels or temporal rules creates a new version with a new prospective test. An unmeasurable domain remains untested. No finite audit can guarantee consistency across all future domains.

## 6. Decision

Publish the repeated comparator as a documentary finding and identify the second §4.6 branch as the likely intended below-threshold necessity test. Keep the alternative reading and the original expressions available. Classify §§4.4 and 5.2 as an unresolved terminology and measurement issue. Distinguish representational change, an advance warning, and observed failure when recording AI drift. Keep all historical values on their documented scales. The result resolves which observations could count for or against each threshold claim. Whether the paired SERI score forecasts independently observed failures, and whether a threshold improves on competing models in each domain, remain empirical questions.

**Publication note.** AI-assisted documentary and mathematical audit for the ENT repository. This supplement contains an editorial interpretation and proposed prospective tests. It does not attribute a private intention to the manuscript author or report peer review.

### Sources

1. AlWaleed K. AlShehail. *Emergent Necessity Theory (ENT): A Falsifiable Framework for Cross-Domain Structural Emergence*. Sections and direct Word paragraph numbers are cited above. [Native manuscript][word] · [GitHub PDF][pdf] · [Zenodo v4.8][zenodo].
2. AlWaleed K. AlShehail. *Emergent Necessity Theory: A Cross-Domain Simulation of Structural Coherence Thresholds*. 6 July 2025, §§4, 6–7, in the [archived compilation][july].
3. ENT repository. [README at the audited revision][readme] · [Formal Axioms, July revision][wiki] · [Seven constraints][seven] · [Documentary errata, 2 October 2026][oct].
4. [AI Ethical Structurism][ethical], §§2–3, equations 1–4. [SERI v0.1][seri], §§3, 5–7 and Table 1, with [repository snapshot][seri-tree] and [log schema][schema].
5. B. A. Nosek, C. R. Ebersole, A. C. DeHaven and D. T. Mellor. *The preregistration revolution*. PNAS 115, 2600–2606 (2018). [DOI][prereg].

[word]: https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/07ab7e5d8918973f8898391da8126a8f3e0d35f7/Manuscript%20ENT%20_final%20%285%2984.%20.docx
[pdf]: https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/07ab7e5d8918973f8898391da8126a8f3e0d35f7/ENT%E2%80%94%20Complete%20Manuscript.%20K84.%20%20.pdf
[zenodo]: https://zenodo.org/records/17517075
[july]: https://philpapers.org/archive/ALSAEN.pdf#page=5
[readme]: https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/07ab7e5d8918973f8898391da8126a8f3e0d35f7/README.md#ai--symbolic-operational-proxy
[wiki]: https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/wiki/Formal-Axioms/358ad8200586f49c8a3e9d313e6090e700d9691c
[seven]: https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/07ab7e5d8918973f8898391da8126a8f3e0d35f7/7-Constraints
[oct]: https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/07ab7e5d8918973f8898391da8126a8f3e0d35f7/docs/ENT_Documentary_Errata_2026-10-02.md
[ethical]: https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/07ab7e5d8918973f8898391da8126a8f3e0d35f7/AI%20Ethical%20Structurism%E2%80%94%20In%20Emergent%20Necessity%20theory.pdf
[seri]: https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/blob/6b538dc01d777019686b7810d9d6c69a43f110bf/SERI%E2%80%94%20AI%20Ethics%20Framework%20(ENT).pdf
[seri-tree]: https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/tree/6b538dc01d777019686b7810d9d6c69a43f110bf
[schema]: https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/blob/6b538dc01d777019686b7810d9d6c69a43f110bf/schema/seri_v0_1_log.schema.json
[prereg]: https://doi.org/10.1073/pnas.1708274114
[stage]: https://philpapers.org/archive/EACPKO.pdf#page=3
