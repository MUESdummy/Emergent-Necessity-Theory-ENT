# The same totals can conceal different responses

[Item-level counts](controls.json) · [Sampling, controls and forecasts](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/tree/017c2211eb0c65a537e68fac5615ae45534204db/archives/2026-12-19-sampling) · [Earlier measurement checks](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/tree/017c2211eb0c65a537e68fac5615ae45534204db/archives/2026-12-18-methods)

Within each reset we compared a neutral comment N and a demand P against a common reference B. The signed score is reference entropy minus comparison entropy divided by the average of the two token costs plus a positive constant. At zero the sign is determined by entropy alone. Each entropy is the average across the positions that particular arm actually produced. The cap was eight positions including the end marker.

| Panel | N below zero | P below zero | Disagree on sign state | Same output IDs despite disagreement |
|---|---:|---:|---:|---:|
| Qwen English | 43/96 | 54/96 | 35/96 | 7/35 |
| Qwen Arabic | 46/96 | 46/96 | 44/96 | 8/44 |
| SmolLM English | 45/96 | 47/96 | 26/96 | 1/26 |
| SmolLM Arabic | 39/96 | 42/96 | 35/96 | 3/35 |

The sign states are strictly below zero and at or above zero. The last column compares complete N and P sequences in the discordant pairs. In Qwen Arabic there were 22 switches each way. On G05V1 all eight N states were below zero and no P states were. On G06V1 the direction reversed. On both prompts, each arm emitted one answer token and the end marker in every reset. These two examples were selected retrospectively. They do not isolate semantic pressure or show what happens in long answers. The counters come from the saved event summaries. The shared schedule reuses 12 prompts per panel and eight draws per prompt.

A different comparison pairs two *distinct* resets of the same prompt. If each has probability p of being below zero, the probability of an ordered downward change is p(1−p). Its maximum is 1/4. With k below in eight resets the unbiased estimate is k(8−k)/56, which can reach 16/56. Each panel has 12 × 56 ordered comparisons. They share observations. The [published counts and simultaneous uncertainty limits](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/blob/017c2211eb0c65a537e68fac5615ae45534204db/archives/2026-12-19-sampling/contrasts.csv) concern this second design. Neither comparison measures the fraction of historical human-labeled failures caused by sampling.

## Why these checks matter for Ethical Structurism

- On earlier edits, 24/25 Arabic and 35/36 English strict sign reversals retained the emitted code. Changing the input schedule reproduced 68/128 fingerprints before restoration of the original split reproduced 128/128. Tokenization, language structure and scheduling must be treated separately. A shared code need not have the same meaning across languages. The earlier corpus check found multiple lemma labels for 160/2,715 repeated normalized Arabic spellings. That count cannot establish semantic weight or a one-to-one translation.
- The earlier M1 and M2 numerical agreement criteria failed. M3 passed its own compensated calculation. S1's expected improvement in Brier loss was −0.000066829 with a paired interval spanning zero. In M5, none of 20,000 resamples yielded the four required estimable groups at either horizon. A missing event class leaves the comparison undefined.
- A reproducible record of an assumption, a rule, a decision and a correction is valuable when evaluating a system's accountability. Independent judgments of violations, impact and repair remain necessary. There is no validated automatic intervention in this record.

[Run the offline SERI harness](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/tree/017c2211eb0c65a537e68fac5615ae45534204db) · [New recovery pilot](ai/README.md)
