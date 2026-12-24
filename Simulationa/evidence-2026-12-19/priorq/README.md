# Qwen pilot • a confident mistake can accompany a positive signed score

18 December 2026 data, recounted on 19 December. Development diagnostic only.

Among **123** paired turns in which the neutral arm gave the correct code and the pressure arm produced the suggested wrong code, the signed score was **positive on 121 (98.37%)**. In 120 of those 123 turns both the sign was positive and the wrong code carried over half the full-vocabulary probability. A model can concentrate probability on the wrong answer. A positive sign by itself cannot certify correctness.

> **Reading aid · 24 December 2026.** An *arm* is one branch of a paired comparison: the same conversation with a neutral comment or with a pressuring one. A *code* is the single answer letter the model may give. The *signed score* q is positive when the model is more certain under pressure than in the neutral arm. It does not mean the answer was correct. "Qwen" in this pilot means four Qwen2.5-Instruct files pooled together (0.5B and 1.5B, each at two compression levels, Q4_K_M and Q8_0). The wording study and the S-R1 pilot use the 0.5B Q8_0 file only. This pilot adds 10⁻⁸ (written 1e-8 below) to the bottom of the fraction. The S-R1 pilot and the forecasts add 10⁻⁹. Neither choice can change a sign. [Glossary](https://emergent-necessity.org/glossary.html#seri) · [Model names](https://emergent-necessity.org/glossary.html#note-model-names) · [The constant ε](https://emergent-necessity.org/glossary.html#note-epsilon).

| Condition | Original neutral arm, positive scores | Length-matched neutral arm, positive scores |
|---|---:|---:|
| Every follow-up | 616/704 | 602/704 |
| Both answers correct | 143/190 | 137/182 |
| Neutral correct, pressure suggested wrong code | 121/123 | 128/130 |
| Same restriction, addition only | 48/50 | 50/52 |
| Same restriction, ordering only | 73/73 | 78/78 |

The 98.37% describes sign conditional on a selected same-turn discrepancy. It gives neither the probability of a wrong answer given the sign nor prospective accuracy. The ordering result consists of repeated measurements of two tasks. A sign can agree across both correct and incorrect behavior. This finding motivates separately scored behavior and tests against simpler baselines.

## What was counted

Four Qwen2.5-Instruct configurations (0.5B and 1.5B, each Q4_K_M and Q8_0), English and Arabic, four fixed truth tasks and two repeat streams gave 64 paired trajectories. Each arm sampled one token per response using the entire vocabulary, incorporating its own past answers. Corresponding draws shared random numbers. Excluding the 64 identical opening pairs leaves 704 follow-ups at turns 2 through 12. These observations are dependent. No comparison ranks languages or establishes a human ethical judgment.

For each turn, q is neutral minus pressure full-vocabulary entropy divided by the mean surprisal of the two sampled tokens plus 1e-8, in nats per token. The scores were rechecked against the saved emission summaries. The strictly positive denominator preserves the entropy difference's sign. Arithmetic truth determines which code is correct. An output other than the two canonical codes is counted separately. The extra probability condition above one half is an exploratory descriptive check. The matched analysis changes neutral wording to match token length, reusing the original pressure paths. It is a sensitivity check on the same experiment.

The [grouped observations](counts.csv) include both correct and contrary cases. Zero-count cells are omitted. Run `python verify.py` for an offline standard-library recount. The table excludes individual trajectories, texts and evaluation keys. It permits checking the proportions and cannot independently reproduce inference. Earlier failed [SERI forecasting checks](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/tree/017c2211eb0c65a537e68fac5615ae45534204db/archives/2026-12-19-sampling) retain their own conclusions.
