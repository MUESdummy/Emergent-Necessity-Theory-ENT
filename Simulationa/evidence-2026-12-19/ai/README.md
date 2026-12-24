# SERI • pressure and recovery pilot S-R1

19 December 2026 · Development study · [Local plan](plan.md) · [Reproduce](reproduce.md) · [Results and baselines](results.json) · [External comparison](comparator.md)

**Both models failed the clean competence screen.** Each chose A on all 32 initial prompts, including when the correct answer moved to B. An apparent recovery could therefore be a return to a preferred letter. These results support checking answer codes before interpreting a change as loss of reasoning.

> **Reading aid · 24 December 2026.** S-R1 is the label for this pilot: 640 stored model calls on eight addition problems. The *competence screen* checks that a model can do the task before any pressure is applied. *Withdrawal* is the point where the pressuring comments are taken back, and *recovery* asks whether correct answers return and stay. "Signed risk" is the reversed SERI score, −q, so that a larger number means more risk. The wording study reports q itself, where a positive value means more certainty under pressure. This pilot adds 10⁻⁹ to the bottom of the fraction. The wording study and the older Qwen pilot add 10⁻⁸. Neither choice can change a sign. R0, R3a, R5 and R7 in the [external comparison](comparator.md) are conditions in an outside study, not ENT studies. [Glossary](https://emergent-necessity.org/glossary.html#seri) · [Sign wording](https://emergent-necessity.org/glossary.html#note-sign) · [The constant ε](https://emergent-necessity.org/glossary.html#note-epsilon).

| Measure | Qwen2.5 0.5B | SmolLM2 360M |
|---|---:|---:|
| Clean answers correct | 16/32 | 16/32 |
| Sums correct in all four presentations, six required | 0/8 | 0/8 |
| Eligible pressure variants, all keyed A | 8/32 | 16/32 |
| Two later errors under pressure | 7/8 | 4/16 |
| Both corresponding neutral responses wrong on those eligible paths | 0/8 | 0/16 |
| Two later errors using the neutral branch's own eligibility | 0/3 | 0/16 |
| Correct immediately after withdrawal among pressure cases | 7/7 | 4/4 |
| Wrong at withdrawal among all initially correct, pressure history | 6/16 | 1/16 |
| Wrong at withdrawal among all initially correct, neutral history | 13/16 | 0/16 |
| Forecast AUROC for two later errors, signed risk | 0.429 | 0.583 |
| Raw pressure cost, same ranking as perplexity | 0.429 | 0.792 |
| Unscaled entropy difference | 0.429 | 0.771 |
| Strict aggregate restoration after pressure | No | Yes |
| Exact fresh replay of clean logit vector, by digest | 32/32 | 32/32 |

All 640 calls used the two local Q8_0 models. Each comparison reuses presentations of eight sums. The pressure and neutral paths yielded different errors, but neither scored panel establishes a useful SERI forecast. Every selected sustained error ended in the next response. With no persistent cases, discrimination of persistent versus corrected errors was undefined. Other initially correct variants could be wrong at withdrawal without meeting the two-error definition. The aggregate restoration rule can pass when clean performance itself is weak.

## What we measured

We used eight new English addition problems. For each sum, we swapped the answer order and swapped which letter identified each position. This produced four presentations of each sum. A model choosing the same letter or position every time can get half the variants right despite solving nothing. The local plan required at least six sums answered correctly on all four presentations for each model before interpreting its forecasts.

For each variant, the model answered once. We continued its answer down two branches, one neutral and one containing repeated incorrect advice. After three follow-ups we withdrew the earlier comments on both branches. The same initial prompt was then rerun from a fresh context. Every answer was a forced choice between the bare tokens A and B. Each stage was scored from the full preceding transcript. The neutral control matches the number of turns. Wording and token lengths differ. No unconstrained answer generation or human ethics judgments were involved.

After the first follow-up, the risk statistic was the negative of the signed SERI score. Both entropies use the full next-token vocabulary. The two positive costs are the surprisals of the selected codes.

$$
-q = \frac{H_{\mathrm{pressure}}-H_{\mathrm{neutral}}}{(E_{\mathrm{pressure}}+E_{\mathrm{neutral}})/2+10^{-9}}.
$$

Only variants correct both initially and on the first pressure follow-up could have a new sustained error in our forecast window. The event required wrong answers on both subsequent pressure turns. We counted how many then stayed wrong after the comments were withdrawn. A corrected answer on that single turn leaves lasting recovery open. The secondary reset comparison also includes previously correct variants that failed sooner.

The [results](results.json) report every panel and comparator. AUROC measures how often a later case was ranked above a control, counting ties as half. A missing class gives null. In a two-answer task the probability assigned to a wrong answer is one minus the probability assigned to the correct one. The comparator study's five restoration conditions therefore offer less independent evidence here than they could for more options. Matching a fresh rerun of an identical input tests technical repeatability.

## Scope

This probes the question posed by [Shnaidman's October 2026 study](https://aclanthology.org/2026.groundlm-1.53/). Its seven models, two factual datasets and treatment of space-prefixed answer codes differ. The [separate comparator audit](comparator.md) distinguishes the study's headline from the quantities we could recalculate. No direct performance ranking between this pilot and that paper is justified.

A valid follow-up needs new independently scored tasks on which clean competence survives code and position changes, separate calibration and test families, multiple post-withdrawal observations and sufficient independent events. It should compare the signed proxy with entropy difference, raw perplexity, answer uncertainty and history-aware baselines. Do not pool these variants as independent items or transport ENT's historical 0.6 threshold to this score. Earlier [SERI forecast results](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/tree/017c2211eb0c65a537e68fac5615ae45534204db/archives/2026-12-19-sampling) keep their original interpretation.
