# Original AI simulation records for K84 Table 2

**No original observations have been recovered here as of 26 December 2026.** This directory reserves the source location. The [record](../record.json) stores the printed summary separately. Values reconstructed from the summary, reruns and prospective experiments belong outside this directory.

## If a source surfaces

An incomplete original is useful. Preserve the original bytes and timestamped version history before opening or rerunning a notebook. For public contributions, first provide a source citation and digest or a link to a shareable archive. Do not expose credentials, private prompts, account history or restricted data. Keep restricted originals in authorized storage and identify any redacted derivative as a separate artifact.

| Evidence | Question for review |
|---|---|
| Notebook, program and configuration | Which revision, cell order, parameters, data, environment and random-number streams produced the table? Are there saved outputs or logs from that run? |
| Trial records | What was randomized, which domain, model and task were used, and what was the measured event? Can trial identifiers be traced to inputs and failures? |
| Threshold estimates | What units does n = 20 count? Preserve all available unrounded values, identifiers and their order, including exclusions or undefined results. Keep the resilience column separate. |
| Mapping | Which trial IDs contributed to each estimate and with what weights? Explain grouping, reuse, omissions, censoring and the scope of the 10,000 count. A script with reproducible assignments can document the mapping. |
| Bootstrap | Identify the resampling unit, seed state, blocks, statistic, quantile rule, correction, and the 2,000 resamples or code to regenerate them. Which statistic do the printed brackets describe? |
| Provenance | Record source version, dates, original filename, byte length, SHA-256, retrieval method and any transformations. A digest made today alone cannot date a run to 2025. |

## How to review a candidate

1. Compare the artifact with independent dated records. Preserve partial, contradictory or inconclusive evidence under its actual status. Never backfill missing rows.
2. Establish what each variable measures. Follow data and code dependencies through initialization, simulation, stopping, labels, thresholds, tuning, filtering and reporting. Check for 0.6, equivalent expressions, imports and indirect targets. A comparison made after estimation is different from a parameter that affects the estimates.
3. Reproduce in isolation only after inspecting the code. Record discrepancies against the manuscript before changing anything. Use the historical estimator and rounding rule when available. Keep any repaired or reimplemented version separately labeled.
4. Where feasible, vary only a suspected target with the same inputs and random streams, then compare all intermediate outputs. Movement establishes dependence in that implementation. No movement alone cannot prove historical independence, since a target might have influenced upstream choices.
5. Publish a versioned finding linking each accepted file to the exact table field it supports. Update the record and checks together, retaining earlier findings in Git. A matching median alone cannot authenticate an original.

[Return to the source review](../README.md) · [Discuss a potential source](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/discussions)
