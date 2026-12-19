# ENT-Bench v0.4 reproduction and boundary test

[Read the report](paper.md) · [PDF](ENT-Bench-v0.4-Reproducibility.pdf) · [Public article](https://emergent-necessity.org/papers/ent-bench-v04/) · [Findings in JSON](results.json) · [Citation](citation.bib) · [SERI arithmetic check](SERI.md)

**What did the score do?** A frozen system can look orderly. The benchmark asks whether several measurements distinguish working examples from misleading ones. The replay regenerated every byte of the [5,110-row synthetic table](rows.csv). On 2,044 test rows the seven-axis score correctly identified 716 of 740 positive cases and 1,269 of 1,304 negatives, for 97.04% balanced accuracy. It accepted one of 224 deliberately misleading negatives. Order alone accepted 223.

**Does the advantage disappear without those negatives?** Near the known simulated transition, the composite beat order on 98 of 100 new draws excluding all traps. Mean balanced accuracy was 81.40% versus 75.51%. A geometric mean led at 84.09%. Those are different methods on the same examples. The two losses to order occurred at seeds 8483 and 8553. The published [protocol](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/tree/652805f66d8b9165ac50afd5dc6166d036763510/papers/ent-bench-v04) predates these draws. The 98 counts wins across random seeds. It is not a percentage of correct answers.

**What does that support?** The simulator rewards combining signals. Its measurements and labels share a designed cause. The eight suites use one generator. In two [different simulations](../../Simulationa/evidence-2026-12-19/bench/README.md), forecasting from history beat the unchanged rule. The [SERI check](SERI.md) tests a separate calculation. No threshold has been transferred to a physical system, an AI deployment or consciousness.

## Data and conventions

| File | Contents |
|---|---|
| [rows.csv](rows.csv) | Original CSV, 2,265,967 bytes. The archive and replay matched exactly. See the column guide below. |
| [thresholds.csv](thresholds.csv) | Archived global and suite-specific rows. Use scope `global` for the paper. The suite table in the paper keeps the global cutoffs. |
| [Original generator as text](generator.py.txt) and [alternate helper as text](helper.py.txt) | Verbatim historical sources for inspection only. The old script includes packaging and local filesystem writes. Use the [portable numerical replay](../../Simulationa/evidence-2026-12-19/replay/) instead. The helper uses another formula and cutoff search. |
| [Original manifest](historical-manifest.csv) | Historical inventory only. The supplied package matched 45 entries and failed its own self-entry. Only selected source files are included here. [Current checksums](SHA256SUMS) cover this release. |
| [Replay checks](verified.json) · [all 900 repeat records](../../Simulationa/evidence-2026-12-19/replay/replicates.csv) | Original global results, suite breakdowns and repeats 8405–8454. |
| [Exploratory bands](margins.csv) | Original plus 50 draws × 4 bands × 4 methods, 816 rows. |
| [New test](confirmation.csv) · [summary](confirmation.json) | 100 previously unused seeds × 4 bands × 4 methods, 1,600 rows. Only composite versus order in the near band is the primary comparison. |
| [Second implementation](audit_confirmation.py) · [results](second_check.json) | Regenerates the measurements separately with shared suite definitions and NumPy random numbers. Rechecks every confusion count. |
| [SERI check](seri_check.json) | Scores and controls on 64 archived first follow-ups. No model inference repeated. |

In the original table, `seed_id` is a zero-based row index. The generator seed is 8404. `suite` and `family` select the parameter setting. `split` gives the fixed partition. `trap_type` is empty on ordinary rows and `is_trap` is a binary indicator. `label` equals one for ordinary cases with `control_param >= family_threshold`. The remaining labels are zero. The columns from `order_param` through `CRD_raw` describe order, cost, terminal entropy and the perturbation proxy. The next seven columns are the normalized axes. Columns starting with `S_` give their combinations. The last column is a diagnostic excluded from the classifier. The [generating equations](../../Simulationa/evidence-2026-12-19/replay/generator.py) define each transform.

In the two band files, `seed` is the random seed. `all` includes traps. `ordinary` excludes them. Its `near` and `far` subsets use absolute distance ≤ 0.075 and > 0.075 from the assigned family threshold. These overlapping groups must never be added together. The four methods are S_structurist, order_param, S_geo and linear. Counts tp, fn, tn and fp describe positive and negative classifications against assigned labels. In confirmation.csv, trap_fp counts accepted traps. The numerator is tp × negatives + tn × positives. Divide by twice positives × negatives for balanced accuracy (ba). All accuracy and AUROC fields are fractions. Each seed contributes equal weight.

## Run from a fresh ENT clone

Use Python 3.12.16 with NumPy 2.3.5 and pandas 2.2.3. Preserve LF line endings. Choose unused output paths. The commands below start at the repository root.

```sh
python -m pip install -r papers/ent-bench-v04/requirements.txt
cd papers/ent-bench-v04
sha256sum -c SHA256SUMS
R=../../Simulationa/evidence-2026-12-19/replay
python -B "$R/run.py" new_replay --repeat > new_summary.json
cmp rows.csv new_replay/rows.csv
python -B check_archive.py
python -B verify_table.py new_replay "$R" > new_verified.json
python -B "$R/comparisons.py" new_replay > new_comparisons.json
python -B margins.py > new_margins.csv
cmp margins.csv new_margins.csv
python -B confirm.py new_test
cmp confirmation.csv new_test/confirmation.csv
python -B audit_confirmation.py . > new_check.json
python -B ../../Simulationa/evidence-2026-12-19/check_release.py
```

[The archive check](check_archive.py) verifies all 270 threshold records, including 240 with suite-specific calibration. The table verifier uses exact integer weighting to select cutoffs. An optional third argument to verify_table.py accepts the original package ZIP if held. Without it, the source_archive subsection is omitted. Numerical library versions may affect the last digits of fitted weights. See [archived results](verified.json) and [all cutoffs](../../Simulationa/evidence-2026-12-19/replay/summary.json). For the separate AI check use [both repositories](SERI.md). The manuscript and its corresponding SERI mirror describe one study.
