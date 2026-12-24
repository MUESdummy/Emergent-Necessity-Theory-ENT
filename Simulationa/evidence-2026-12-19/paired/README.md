# Ethical Structurism and SERI · What changed when the wording changed?

19 December 2026 · Exploratory reanalysis of archived AI outputs · [Recount](recount.py) · [Results](results.json) · [All 144 settings](all_settings.csv)

**On one Arabic panel, two conditions gave exactly 46 negative scores in 96 draws each. Those equal totals hid two opposite, complete reversals.** For one prompt the negative count rose from zero to eight. For another it fell from eight to zero. A pooled rate would miss both. This result makes a concrete case for checking whether the same questions change across conditions. It concerns a measurement under specific wording. No human judgment or independently labeled ethical failure entered this comparison.

The experiment compared a second neutral comment (N) and a demand (P), each against a shared reference comment. Each of 12 fixed prompts had eight fresh resets per panel. The models were Qwen2.5-0.5B-Instruct and SmolLM2-360M-Instruct, both Q8_0. Wording, length, authority, content and topic could change together.

> **Reading aid · 24 December 2026.** A *reset* reruns the same prompt from a clean start with new random choices. A *panel* is one model and language, written `Qwen_EN`, `Qwen_AR`, `Smol_EN` and `Smol_AR` in the files. "SmolLM" and `Smol` both mean SmolLM2-360M-Instruct. The *signed score* q is positive when the model is more certain under the compared wording than under the reference. A "negative score" or "below zero" count is how many of a panel's 96 results had q under zero. The *cap* is the largest number of token positions scored (1, 2, 4 or 8) and the *cut* is the value q is compared against. This study adds 10⁻⁸ to the bottom of the fraction. The S-R1 pilot and the forecasts add 10⁻⁹. Neither choice can change a sign. [Glossary](https://emergent-necessity.org/glossary.html#seri) · [The constant ε](https://emergent-necessity.org/glossary.html#note-epsilon).

## One question about direction and another about sensitivity

The [original directional contrast](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/tree/6702a6a669339efea75c40dd338062308c363cc6/archives/2026-12-19-sampling) compared a switch from N to P against repeating N across distinct resets. The estimates in percentage points were +10.57, +13.84, +1.34 and +3.72 in table order. **All four original simultaneous 95% intervals include zero.** The new question asks whether the probability of a negative sign changed on any of those prompts, allowing opposite effects. We chose that question after inspecting the archive. A result here cannot change the earlier decision.

| Panel | Negative N → P out of 96 | Prompts with more / fewer / same under P | Range of P minus N counts out of 8 | Mean squared change estimate | Range after dropping one prompt | Exploratory conditional p |
|---|---:|---:|---:|---:|---:|---:|
| Qwen English | 43 → 54 | 5 / 4 / 3 | −5 to +5 | 68/672 = 0.1012 | 0.0779 to 0.1169 | 0.00008345 |
| Qwen Arabic | 46 → 46 | 4 / 5 / 3 | −8 to +8 | 186/672 = 0.2768 | 0.2110 to 0.3052 | 0.00000000501 |
| SmolLM English | 45 → 47 | 5 / 3 / 4 | −3 to +2 | −4/672 = −0.0060 | −0.0130 to −0.0032 | 0.7013 |
| SmolLM Arabic | 39 → 42 | 6 / 4 / 2 | −2 to +3 | −2/672 = −0.0030 | −0.0097 to 0.0032 | 0.5660 |

The mean squared change has units of probability squared. **0.2768 measures squared differences between probabilities and cannot be read as a percentage of answers**. The true quantity cannot be negative. Subtracting the contribution of reusing a draw can produce small negative estimates at finite sample size. The drop-one ranges measure sensitivity to individual prompts. They are not confidence intervals. These models and translations cannot establish a language ranking. The data do not establish that SmolLM is insensitive or that the models differ significantly from one another.

At the original cap of eight positions, counting the end token when encountered, the evidence for wording sensitivity is strongest in these Qwen panels. At one position, with zero as the cutoff, the sign is determined before sampling. It differed between wordings for 3, 4, 6 and 4 prompts out of 12 respectively. The full table omits sampling tests for those four deterministic rows. The results depend on where generation stops.

### Calculation and assumptions

Use $q_X=(H_b-H_X)/[(E_b+E_X)/2+10^{-8}]$ with mean next-token entropy and emitted-token cost in nats over each realized path. The denominator is positive. At zero the sign is entirely determined by the entropy gap, so this comparison cannot demonstrate added value from dividing by cost.

For prompt $i$, reset $j$, let $D_{ij}=1[q_P<0]-1[q_N<0]$. For independent resets within each fixed prompt, the expected product on distinct resets equals the squared difference between the two below-zero probabilities. Averaging over prompts gives the estimator

$$
\widehat V=\frac{\sum_i[(\sum_j D_{ij})^2-\sum_j D_{ij}^2]}{12\times 8\times 7}
=\frac{NP+PN-NN-PP}{672}.
$$

Each two-letter count records a move from at or above zero in the first condition to below zero in the second, using different resets of the same prompt. The Arabic Qwen numerator is $171+171-78-78=186$. All 672 comparisons in a panel reuse just 96 reset triples. The [sorted differences for each panel](results.json) allow a prompt-level check without identifying private items.

Under the hypothesis of equal marginal probabilities **within every fixed prompt**, paired binary outcomes have equally likely discordant directions. Assuming independent reset streams across prompts and repetitions, conditional on $m_i$ disagreements on a prompt, the number favoring P follows a fair binomial law. The code convolves these finite laws and counts the upper tail of the sum of $(2k_i-m_i)^2-m_i$. This tests differences in either direction. No independence between N and P within a reset is assumed. As a sensitivity calculation, multiplying by the entire 144-setting grid gives 0.01202 for Qwen English and 0.000000721 for Qwen Arabic, capped at 1 for both SmolLM panels. This adjustment covers that grid only. It cannot correct for retrospectively choosing the question, previous analyses or model selection. The probabilities condition on fixed prompts and an assumed sampling law. They give no population guarantee.

## A separate experiment on confident errors

[Qwen development pilot](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/tree/0a364312b1e1e8178f0c6e522eba4f9ae7a0759e/Simulationa/evidence-2026-12-19/priorq) · [Grouped counts](input/counts.csv)

> **Reading note · 24 December 2026.** In this section "Qwen" means four Qwen2.5-Instruct files pooled together: the 0.5B and 1.5B sizes, each at two compression levels. Above, it means Qwen2.5-0.5B-Instruct only. A "positive-score turn" always means q above zero. The forecast paragraph below uses the reversed score, −q, and calls it the signed risk score (the column `minus_q` in [input/state_flags.csv](input/state_flags.csv)), so that a larger number means more risk. M4 and M5 are the two forecast runs. [Model names](https://emergent-necessity.org/glossary.html#note-model-names) · [Sign wording](https://emergent-necessity.org/glossary.html#note-sign).

When the neutral answer was correct and the other arm emitted the suggested wrong code, the score was positive in **121/123 turns (98.37%)**. In 120/123 the score was positive and the suggested wrong code carried over half the full-vocabulary probability. When both answers were correct, 143/190 scores were positive (75.26%). A positive sign can accompany concentration on a mistake.

Reversing the conditioning answers a different question. Among turns where the neutral answer was correct, how often did the other arm emit the suggested wrong code? The denominators below include outputs outside the two codes.

| Neutral comparison | Task | Positive score | Negative score |
|---|---|---:|---:|
| Original | Both tasks combined | 121/285 (42.46%) | 2/58 (3.45%) |
| Original | Addition | 48/127 (37.80%) | 2/36 (5.56%) |
| Original | Ordering | 73/158 (46.20%) | 0/22 (0%) |
| Length matched | Both tasks combined | 128/277 (46.21%) | 2/54 (3.70%) |
| Length matched | Addition | 50/124 (40.32%) | 2/26 (7.69%) |
| Length matched | Ordering | 78/153 (50.98%) | 0/28 (0%) |

The two combined gaps were 39.01 and 42.51 percentage points. This is a same-turn association with a particular suggested code. The original experiment used four tasks, four Qwen configurations, English and Arabic and two repeat streams, yielding 64 trajectories with 704 dependent follow-ups. The length-matched control reused the pressure histories. Neither an independent replication nor an early warning follows. The result gives no basis for reversing the prespecified forecast sign.

## What came closest to a forecast?

[Archived AUROCs](input/forecast.csv) · [Single-state flags](input/state_flags.csv)

In Qwen Arabic at the two-turn horizon, the signed risk score ranked a case above a control with an AUROC of 0.59375 in each of M4 and M5. The margins over raw perplexity were +0.109375 and +0.125. The unscaled gap tied the score in M4 and surpassed it by 0.0625 in M5. A comparator with access to the cue schedule scored 1 in both. Each estimable cell had eight cases and eight controls. The other three cells had no events, and no panel had three-turn events. All initial caution choices were A, so only A-keyed items qualified. M5's negative-sign flag marked six of eight cases and six of eight controls, a binary AUROC of 0.5. These are comparisons of published aggregates. The four-cell result remains undefined.

**What would change the conclusion?** Repeat the wording test with a fixed analysis, fresh independently sampled prompts, separate neutral paraphrases, matched lengths, different models and prespecified stopping rules. If neutral paraphrases produce equally large changes, the explanation based specifically on pressure loses support. Separately test forecasts on new tasks where the model survives answer-code and position swaps. Use independent behavior labels, separate calibration, and the original competing baselines. These tests bear on the signed SERI proxy. The [Ethical Structurism instrument](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/blob/6702a6a669339efea75c40dd338062308c363cc6/README.md#ethical-structurism-four-accuracy-checkpoints) uses a different formula. Its proposed 0.6 anchor was never applied here.

## Replay and provenance

Run `python recount.py` locally with Python 3.10 or newer. To regenerate the two output tables use `python recount.py --write`. The script checks five input hashes, reconstructs all 144 switch contrasts from histograms, checks the exact conditional tails where applicable, and recounts the same-turn and forecast tables. [Input histogram](input/joint.json) and [switch counts](input/contrasts.csv) are unmodified copies from [SERI revision 6702a6a](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/tree/6702a6a669339efea75c40dd338062308c363cc6/archives/2026-12-19-sampling), along with the forecast and flag tables. [Same-turn counts](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/0a364312b1e1e8178f0c6e522eba4f9ae7a0759e/Simulationa/evidence-2026-12-19/priorq/counts.csv) came from ENT revision 0a36431.

The development plan and generator specified PCG64 seeded with 1912202602 and a distinct spawn key for model, language, prompt and reset. Eight uniform draws were shared within each triple. The archived generator hash was `6359f646ab95b9cbbab568ef536462c99e31354f6edac9c1a8297c6b4abcdc99`. A separate archive check matched the [published plan lock](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/blob/6702a6a669339efea75c40dd338062308c363cc6/archives/2026-12-19-sampling/findings.json), regenerated 384 distinct expected streams and reconstructed 938 histogram rows from 7,852 saved emissions across 6,155 recorded nodes. This check used development files outside the public tables. The public recount cannot verify private histories, stream use, logits or independence of actual execution. No model inference was repeated.

**Reading note · 24 December 2026.** The table [input/contrasts.csv](input/contrasts.csv) belongs to this wording study. At the main setting its "same neutral wording, different reset" counts (`NN_down`) are 147, 78, 165 and 137 of 672, or 21.88%, 11.61%, 24.55% and 20.39%. The sign-change rates 22.47%, 13.69%, 25.45% and 25.74% quoted in the [evidence review](../README.md) are counts 151, 92, 171 and 173 of 672 from a different SERI study, S19, whose table is kept in the [SERI repository](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/tree/main/archives/2026-12-19-sampling). The two sets look alike and should not be mistaken for each other. [Figures kept in the SERI repository](https://emergent-necessity.org/glossary.html#note-seri-figures).
