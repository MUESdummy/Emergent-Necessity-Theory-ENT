# Does the archived ENT neural score distinguish waking from sleep?

**19 December 2026 · Exploratory transfer to real EEG · Four participants across two datasets**

One recording showed a useful association. When we paired a wake interval with a sleep interval from that recording, the raw score ranked wake higher about 85% of the time, counting ties as half. The second recording gave about 55%. A standard measure of local signal complexity, permutation entropy, ranked wake higher more often on both nights. Repeated intervals in one person share physiology, recording conditions and time. They do not provide thousands of independent replications.

**The fixed positive threshold failed on this implementation.** None of the 5,456 blocks reached +0.5. This was predictable from the formula. The continuous ranking result and the threshold result answer different questions. We kept both and changed no definition or cutoff.

> **Reading aid · 24 December 2026.** EEG is electrical brain activity recorded from the scalp. A *block*, also called an epoch or interval, is a 30-second stretch of recording. In the sleep records technicians labelled each one as wake or as a sleep stage. The "raw score" or raw τ is the number the archived neural script computes from how strongly channels move together. By its formula it can never be above zero, which is why +0.5 is out of reach. "Ranked wake higher about 85% of the time" is an AUROC of about 0.85, where 0.5 is chance. It is not the share of blocks classified correctly. `loc` is the source data set's own event marker, the usual short form of "loss of consciousness". Neither it nor a sleep stage measures subjective experience. The 16 December [simulation review](https://emergent-necessity.org/simulations.html#neural) says "No participant result was verified" about the archived script's own run. This pilot is the later, separate application of that formula to public recordings. [Glossary](https://emergent-necessity.org/glossary.html#eeg) · [Reading note](https://emergent-necessity.org/glossary.html#note-neural-wording).

## Primary results

The table shows within-record AUROC. Higher values of each measure were assigned to wakefulness before looking at scores. A value of 0.5 means chance-level ranking. AUROC is not the percentage of epochs correctly classified by a particular threshold.

| Sleep-EDF night | Wake / sleep epochs | Raw τ | Spectral entropy | Permutation entropy | Balanced accuracy at τ ≥ 0.5 |
|---|---:|---:|---:|---:|---:|
| SC4001 | 1,997 / 653 | 0.84662 | 0.83481 | 0.98987 | 0.50 |
| SC4011 | 1,856 / 946 | 0.54577 | 0.80773 | 0.98441 | 0.50 |

We used all 5,452 recorded 30-second intervals. The rule labeled every interval as sleep. Its wake sensitivity was zero and its sleep specificity was one. The raw ranking exceeded spectral entropy by 0.01181 in the first record and fell short by 0.26196 in the second. These differences have no demonstrated population significance.

Separately, in two anesthesia recordings we compared one baseline block with one block following the event labeled `loc` per person. Raw τ ranked baseline higher in one of two comparisons. Spectral entropy did so in two of two and permutation entropy in one of two. Each pair gives only an ordering. Neither the event name nor a sleep stage establishes subjective experience. This analysis does not measure an individual’s consciousness or guide medical decisions.

| OpenNeuro record | Channels marked good | Baseline τ | Post-event τ | Fixed threshold reached |
|---|---:|---:|---:|---|
| sub-02 | 9 | −7.08010 | −4.81688 | Neither block |
| sub-03 | 23 | −38.32067 | −44.53339 | Neither block |

## What the mathematics permits

The [archived neural script](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/c80228e36d715f5a2cbf3ed9bcc8deba99a256ad/Simulationa/Neural_validation.py) computes a correlation matrix R, then sets pⱼ equal to the mean absolute entry in column j. These pⱼ need not sum to one. The unit diagonal alone guarantees pⱼ ≥ 1/d for d channels. Hence

    τ = −Σⱼ pⱼ ln(d pⱼ) ≤ 0.

No valid matrix of this kind reaches +0.5. For two channels with estimated correlation r this simplifies to

    τ = −(1 + |r|) ln(1 + |r|).

This is strictly decreasing in |r|. Every two-channel ranking is reproducible by ranking the same absolute correlations from small to large, including ties. The observed association cannot show an advantage over that simpler statistic. More channels change the range of raw τ, so we compared blocks only within each recording. The script’s random reference ratio is a different quantity. We tested the raw positive crossing attributed to this calculation in [K84 §5.1](https://doi.org/10.5281/zenodo.17517075). The EEG application is new. It does not reconstruct a historical fMRI run.

## Additional checks

* For wake versus stages 3–4, raw τ ranked at 0.92453 and 0.80080. Both entropy comparisons ranked higher in each recording.
* On each block’s first 100 samples, matching the archived window length, raw τ ranked at 0.71932 and 0.65016 for wake versus all sleep. No prefix reached +0.5. A 100-sample prefix spans different durations across acquisition rates.
* The primary comparison includes long periods of waking activity. In a separate [post hoc check](sensitivity.md), restricting wake to the sleep interval plus 30 minutes on either side gave raw AUROCs of 0.83044 and 0.57096. Spectral entropy yielded 0.69159 and 0.58327. Permutation entropy yielded 0.89345 and 0.94384. This check does not replace the full records.
* A [second implementation](verify.py) used a shared EDF reader, direct covariance shrinkage, Fourier transforms, ordinal comparisons and pairwise rank counts. It reproduced all 24 primary and secondary AUROCs, fixed-rule predictions, full-block score ranges and the four anesthesia measurements for all methods. This is a numerical check within one project.

## Design and limits

We selected two recordings per source by file order and label availability. The [local plan](design.md) was saved before score calculation after checking headers, event timings and data access. Its digest is a consistency record with no independent timestamp. The sign bound was already known. There was no training or threshold search. We used 30-second nonoverlapping blocks, the original raw formula with Nilearn's default correlation estimator, and the same data for each comparator. The script's generated-data fallback is disabled. No blocks were excluded for invalid data.

The sleep hypnograms were scored by technicians independently of ENT, drawing on the same EEG leads. The anesthesia windows use the source event markers. Signal artifacts, movement, recording time, acquisition rate, reference montage and the strict ranking direction can influence comparisons. No participant-level inference, sensitivity to future changes, or clinical validity follows. A meaningful follow-up needs a new, separately planned study across people, sites and montages, including direct comparison to absolute correlation, artifact controls, and independent behavioral or report-based endpoints. The fixed raw rule cannot be rescued by selecting different patients.

## Sources and replay

* [Sleep-EDF Database Expanded 1.0.0, PhysioNet](https://physionet.org/content/sleep-edfx/1.0.0/) and [provider hashes](https://physionet.org/files/sleep-edfx/1.0.0/SHA256SUMS.txt). Cassette records SC4001 and SC4011, Fpz-Cz and Pz-Oz at 100 Hz. All technician-scored sleep stages including REM count as sleep.
* Saini Ferrón, Vargas González and Valle Araya, [Multimodal EEG-fNIRS data from patients undergoing general anesthesia](https://doi.org/10.18112/openneuro.ds004541.v1.0.0), [pinned metadata](https://github.com/OpenNeuroDatasets/ds004541/tree/bd11676d83074ffae1e1f78c5d3ba2c3142d0f46). Session 01, 1,000 Hz. The 30-second blocks start 10 seconds after baseline and loc, rounded up to EDF record boundaries. Byte range hashes were computed locally. EDF time annotations were checked for each retrieved record.
* [Primary outputs](results.json) and [sensitivity outputs](verified.json) include channel lists where applicable, counts and full-precision results. The original data remain with their providers. Follow the source terms when accessing them.

Run from this directory in a dedicated Python 3.12 environment. The download requires about 116 MB and access to the public data hosts. Keep the input cache outside the repository. The scripts stop if the input digests differ.

```sh
python -m pip install -r requirements.txt
python get_data.py "$HOME/ent-eeg-inputs"
python pilot.py "$HOME/ent-eeg-inputs"
python verify.py "$HOME/ent-eeg-inputs"
```

Compare the printed JSON with the linked files. Last-digit variation may occur across numerical libraries.
