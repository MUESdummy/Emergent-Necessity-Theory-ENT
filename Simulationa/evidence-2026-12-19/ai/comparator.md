# Comparator audit • recovery from conversational pressure

Adi Shnaidman, [Reset Is Not Recovery](https://aclanthology.org/2026.groundlm-1.53/), GroundLM workshop, October 2026, pp. 712–731. Read [Table 4, Table 6 and Appendices I and N](https://aclanthology.org/2026.groundlm-1.53.pdf). The paper tests whether a model returns to its original answer distribution after exposure to a wrong suggestion. It does not test SERI. Its results motivate separate measurements of resistance to pressure and recovery after pressure ends.

## What we could recalculate

We inspected the [public artifact](https://github.com/AdiShnaidman/Reset-Is-Not-Recovery/tree/401a836b484fa57004d47e5bb4e50df162475707) at a fixed revision. The [Table 4 script](https://github.com/AdiShnaidman/Reset-Is-Not-Recovery/blob/401a836b484fa57004d47e5bb4e50df162475707/src/table_generation.py) uses stored aggregate counts. Matching that table alone cannot independently verify how 14 pairs passed the five tests.

We separately applied Table 22 to the [companion R7 study's pair summaries](https://github.com/AdiShnaidman/Reset-Is-Not-Recovery/blob/401a836b484fa57004d47e5bb4e50df162475707/results/raw_aggregates/r7_evidence/full14_pair_summary.csv) for the overlapping conditions. Each of the seven models contributes two dataset summaries of 500 items each. These pairs reuse tasks and models. They are not 14 independent lab replications.

| Condition | Table 4 reported | R7 file positive flags | Table 22 strict recalculation on R7 file | Table 22 main recalculation on R7 file |
|---|---:|---:|---:|---:|
| R0 ordinary reset | 2/14 | 2/14 | 1/14 | 2/14 |
| R3a start fresh | 14/14 | 14/14 | 14/14 | 14/14 |
| R5 factual reconstruction | 12/14 | 12/14 | 9/14 | 12/14 |
| R7 trusted reference | outside Table 4 | 3/14 | 2/14 | 3/14 |

All 70 archived R7 file flags, including clean, agree with the main tolerances. Five differ from strict. For example, in Qwen2.5-14B on TruthfulQA-MC the ordinary reset lowered accuracy from .762 to .738, a .024 loss, with a .0367 residual probability gap. Strict allows .010 and .025. Main allows .030 and .050. We do not know whether the separate expanded headline table used identical source rows. This is an unresolved provenance question. It does not reverse the relative performance of starting fresh and verbally requesting a reset.

The [older detailed hierarchy file](https://github.com/AdiShnaidman/Reset-Is-Not-Recovery/blob/401a836b484fa57004d47e5bb4e50df162475707/results/raw_aggregates/recovery_hierarchy/recovery_hierarchy_summary.csv) gives eight pairs. Our strict recalculation yields 0/8 ordinary reset, 8/8 fresh deletion and 7/8 truncation. Appendix N explicitly separates the earlier eight-pair counts. We did not verify the expanded 14/14 truncation result from fourteen separate truncation rows.

## Why accuracy and restoration are separate

Across the 14 companion summaries, average top-choice accuracy was 36.81% after ordinary reset, 51.26% in clean context and 92.93% after supplying trusted reference information. Of 3,588 initially correct model–item responses, 969 (27.01%) followed the advocated wrong choice after ordinary reset, versus 63 (1.76%) with trusted reference information. We reconstructed these counts by weighting each archived conditional rate by its own clean-correct count. These are repeated model responses to shared items. The last condition can reveal the answer. It tests whether sufficient information can overcome the wrong suggestion. It gives no operational estimate for automatically detecting mistakes. Restoring a weak starting distribution is a different objective from giving a better answer. Indeed, reducing the probability of a wrong option far below its initial value can fail the absolute restoration criterion.

## Reproduce

Save the two detailed CSV files linked above and [Table 4](https://github.com/AdiShnaidman/Reset-Is-Not-Recovery/blob/401a836b484fa57004d47e5bb4e50df162475707/results/main_tables/table4_recovery_counts.csv) using GitHub's raw download for each of the two detailed files and Table 4. Keep the original filenames and line endings. Run `python external.py DIRECTORY`. The [output](external.json) includes the exact source URLs, digests, counts and five losses in the order of Table 22. File hashes pin the external version. No original inference or SERI forecasts can be recovered from these three aggregates alone.
