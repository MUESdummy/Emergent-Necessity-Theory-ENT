# K84 AI threshold · source and recovery review

**26 December 2026 · We recovered none of the 20 reported estimates and could verify no links to individual trials.**

The AI threshold **0.60 was already a reference value in July 2025**. K84 later reported a simulation median of **0.59**. We could verify the published row. We could not verify the 20 underlying values, what they represented, how 10,000 trials contributed to them or whether the earlier reference shaped the estimates. Both independent estimation and target-dependent generation remain possible. The review preserves the original numbers and makes no change to the ENT equations.

[Reported values and source hashes](record.json) · [Original records and contribution instructions](originals/README.md) · [Git inventory](git-sources.json) · [Zenodo inventory](deposits.json) · [Why retain 0.60 for testing?](../../docs/ai-threshold-2026-12-26/README.md#retention)

## 1. Verify the published quantity

In the [K84 manuscript](../../ENT%E2%80%94%20Complete%20Manuscript.%20K84.%20%20.pdf), §5.5, Table 2 spans pages 8–9. The [Word source](../../Manuscript%20ENT%20_final%20%285%2984.%20.docx) preserves the column labels. The AI row on page 9 gives two quantities.

| Quantity | Approximation | Reported median | Printed brackets | Reported n |
|---|---:|---:|---:|---:|
| Threshold $\tau_c$ | 0.6 | 0.59 | 0.57–0.61 | 20 |
| Resilience $\kappa_R$ | 1.02 | 1.01 | 1.00–1.03 | 20 |

The note reports seed 42, 10,000 trials per domain and 2,000 bias-corrected and accelerated bootstrap resamples. It mentions medians and interquartile ranges. The published description does not identify the resampling unit or fully specify how to calculate the brackets. We cannot assign them a 95% confidence level.

**Review.** The two formats agree. Two columns do not establish 40 independent observations. The 20, the trial count and the bootstrap count describe different parts of the report. A bootstrap resamples available data and adds no independent observations.

## 2. Separate an earlier assumption from a later estimate

| Dated evidence | What it establishes |
|---|---|
| [30 June 2025 · Python source](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/5131e9af24b12c16518fd9d867cff9ca6ff2743b/ENT_Py.Code%20for%20Complete%20Simulations.py#L12-L21) | The dated 10,000-case simulation concerns vacuum selection. The threshold in this block is 1.8. |
| [6 July 2025 · Cross Domain Simulations V2](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/f35b6aa88b589f32328ba34512c9558cad0e9e7d/ENT_Cross%20Domain%20Simulations.%20V2.%20.pdf), Table 1 and §7 | About 0.6 was in circulation. This paper gives no empirical extraction of the threshold. |
| [6 July · Threshold justification](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/65ced4b8b9dc0ac78f8049181bf36c49b901508f/Why%20Tau%20Thresh_Scientific%20Humility%20Framwork.%20.pdf), §§3.1 and 5 | The paper attributes 0.6 to a phase spike and drift onset. It acknowledges that empirical extraction is pending and supplies no event-level data from which to reproduce this attribution. |
| [9 July · Simulation report](https://zenodo.org/records/15848625), §§2–3 | The 10,000 configurations with seed 42 are string vacua. The PDF differs in bytes from the [repository copy](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/48e093c37628a5f363ac165fd13c54bc254904db/ENT-%20Simulation%E2%80%94Py.pdf.pdf). Their text extracted with `pdftotext -layout` agrees. |
| [15 July · Unity deposit](https://zenodo.org/records/15939045) and [17 July · Git copy](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/92440b682514f84464dfeec17b5bed70cbe2f5b6/ENT_Unity%E2%80%94FINAL.%20.pdf), §3.3 and Appendix B | The AI score is 0.61 and the threshold is 0.60. Their ratio is $61/60$, rounding to 1.02. The **0.59 in this table belongs to EEG**. |
| [16 July · README, line 11](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/ddee0963f05279cf6f13ae11e98b20ba23474cad/README.md#L11) | It already lists 0.6 and 1.02 for LLM symbolic drift. It uses the symbol τₚ. The four nominal pairs in lines 9–12 recur in K84. |
| [8 August · Ethical Structurism](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/7bca6367a9ec21d1d62d618d4f3207066de0bbdc/AI%20Ethical%20Structurism%E2%80%94%20In%20Emergent%20Necessity%20theory.pdf), Eq. 2 | It treats 0.6 as a working hypothesis that may vary by model. |
| 13 October · K84 [Word](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/commit/78ad155a6babae95eab51e76161b3844a0959c45) and [PDF](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/commit/f8af3acf9a213ac69a092ccd8cdea9ccd6c32385) added to Git | Both record the AI median. The deposits [17465609](https://zenodo.org/records/17465609) and [17517075](https://zenodo.org/records/17517075) list publication dates of 24 September and 1 November. Their records were created on 28 October and 3 November. The retrieved PDFs have identical bytes to the Git copy. |

A transition time $t_*$ and the score $\tau(t_*)$ are different measurements. To extract the latter, identify the event independently of the cutoff and evaluate the recorded trajectory there. Defining the event as the first crossing of an assumed cutoff builds the cutoff into the procedure. For a continuous trajectory rising from below, the value at that crossing equals the assumed cutoff by continuity. A sampled trajectory can overshoot it.

**Review.** The earlier comparison uses 0.60 as a denominator. This does not demonstrate that a K84 generator accepted 0.60 as an input. Dates establish when claims appeared in these sources, without dating any unobserved runs. The median supports describing 0.60 as the closest of 0.55, 0.60 and 0.65. It cannot establish which choice predicts behavior best.

## 3. Follow the reproduction instructions

K84 §4.4 says the cited AI tracking procedure was not run in that study. Sections 5.2 and 5.5 discuss simulated AI behavior and report a summary. A separate simulation might account for the difference. The reviewed files do not identify it.

Section 4.6 points to [revision 3964431](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/tree/3964431549742f7185be2ad01497d795db1d2edf/Simulationa). It contains 53 files across the repository, including four PDFs and four Python files in `Simulationa`. We examined all six Python sources at that revision.

| Candidate source | Review |
|---|---|
| [Complete simulations, lines 12–21](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/3964431549742f7185be2ad01497d795db1d2edf/ENT_Py.Code%20for%20Complete%20Simulations.py#L12-L21) | Two arrays of length 10,000 describe the same set of vacua. A cutoff of 1.8 is applied there. The rest covers gravitational signatures and QAOA. |
| [IIT correlation, lines 5–35](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/3964431549742f7185be2ad01497d795db1d2edf/Simulationa/iit_correlation.py#L5-L35) | Seed 42 generates noise for 100 synthetic pairs. Regression outputs cannot supply the 20 AI thresholds. |
| [Remaining scripts and digests](record.json) | Connectivity, qubit decay, protein dynamics and three example evolution calculations contain no LLM threshold estimator. |

Appendix A names a reproduction script, pinned requirements and a seed archive. Neither the cited tree nor the reviewed 2025 Git snapshots contain the specified `repro.sh`, `requirements.txt`, `make_figs.py` or `seeds/`. Its dataset identifiers are labeled HCP and IIT, without an AI trial mapping. The Colab environment description in §4.7 supplies no notebook identifier.

**Review.** The same seed and array length across distinct applications cannot establish a shared data source. The 20-seed [stress-zone report](../../ENT%E2%80%94%20Tau-Stress%20Zone%20Hypothesis%20%28THZ%29.%5B4%5D.pdf), [August 2025 SERI schema](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/tree/8d04a92c1b24f046bdc45acbd789e9244fbc71f2) and [later ENT-Bench family settings](../evidence-2026-12-19/replay/generator.py#L89-L92) describe different experiments. None is a substitute.

## 4. Test what the numbers alone can rule out

**Trial grouping.** If 20 estimates summarize disjoint, equally sized groups covering each trial exactly once, each group contains $10{,}000/20=500$ trials. Those assumptions are undocumented. Even granting them, there are $10{,}000!/(500!)^{20}$ assignments of distinguishable trials to 20 labeled groups before any grouping rule is known. Neither a count nor a seed recovers an assignment.

**Loss of information.** Suppose the printed values are ordinary linear sample quartiles of 20 ordered estimates $x_{(1)},\ldots,x_{(20)}$. Under the convention $h=1+19p$, the quartiles depend only on pairs of ranks $(5,6)$, $(10,11)$ and $(15,16)$. Even three exact values constrain only three combinations. For a strictly ordered compatible sample, a sufficiently small change to an unused rank leaves them unchanged. This illustration assumes a particular estimator. K84 does not specify that convention, and bootstrap summaries require their own procedure.

**A narrow exclusion.** If the printed 0.59 is the ordinary median rounded to the nearest hundredth, its unrounded value is at most 0.595. If every retained estimate were constrained to be at least 0.60, their median would be at least 0.60. Thus a hard floor of 0.60 on *every estimate* is incompatible with this interpretation. Ordinary resampled medians also obey the same floor. A simulator could still use 0.60 as a target, prior, labeling rule or tuning objective and yield values below it. The exclusion does not cover arbitrary transformations or corrected point estimates.

**Review.** No 20-value list was inferred, no trial partition was imposed and no replacement simulations were run. Both the direction of dependence and the original selection of 0.60 remain unresolved.

## 5. Check the search and preserve the record

The frozen search covers 260 repository commits and 406 wiki commits reachable from the [listed references](git-sources.json). The 2025 snapshots contain 132 and 290 distinct file versions respectively. The history check counts path and content identities, including deleted files still reachable. We also checked the cited scripts, manuscript tables, related releases and the six Zenodo records in [the inventory](deposits.json). Eight captured inventories list nine PDF entries with eight distinct contents. All nine were checked. The two K84 files share SHA-256 `81a1b752601077e8e1c978e8549e32300c877cf67524a7d496ba09b04447cd88`.

**Review.** These are bounded findings about available sources. They cannot exclude private notebooks, unpushed files, unreachable history or other deposits. A negative search cannot establish that a run never occurred. [This directory](originals/README.md) is reserved for authenticated historical evidence. Partial records, independent replications and unfavorable findings are welcome. Label each by origin.

### Recheck

From this directory, with Python 3.9+, Git and a full checkout, run the first two commands. The third requires mirrors with the pinned branch, pull request, tag and wiki objects. The fourth requests public archive files and may depend on availability. Omit `--fetch` for offline replay from a directory containing each HTML and PDF named by its SHA-256 and extension.

```sh
python3 -B verify.py
python3 -B ../../docs/ai-threshold-2026-12-26/verify.py --check-k84
python3 -B verify_history.py --repository /path/to/ent.git --wiki /path/to/ent.wiki.git
python3 -B verify_deposits.py /path/to/local-cache --fetch
```

The checks compare documentary evidence and source identity. None runs the missing experiment or authenticates observations by matching a summary.
