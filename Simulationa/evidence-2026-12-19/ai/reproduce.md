# Recount or rerun S-R1

The [local plan](plan.md), weights metadata and acquisition script were hashed before acquisition. [Local hashes](lock.sha256) check file identity. They provide no independent timestamp. The frozen plan contains an extra /v1 in the comparator DOI. The [ACL citation](https://aclanthology.org/2026.groundlm-1.53/) gives 10.18653/2026.groundlm-1.53. No intervention or measurement depends on that citation typo. The analysis program was written after acquisition started. This is development research.

From this directory, run `python verify.py` or `python recount.py` with Python 3.11 or newer. These commands work offline and require only the standard library. See [source comparison](comparator.md) for the separate external audit.

The recorded measurements comprise full-vocabulary entropy in nats, full-vocabulary cost of the selected bare letter, probability of A conditional on A/B, the chosen letter, input length and raw logit vector digest for each call. Full logits are not included. The input histories can be recreated from the printed code, sum index, position, code assignment and previous choices. The inference routine also calculates entropy a second way and aborts on a discrepancy above 1e-11 nats. An offline recount cannot reauthenticate model execution or logits.

For new measurements use Linux x86-64, Python 3.12, NumPy 2.3.5 and llama-cpp-python 0.3.38, CPU only. [Weight identifiers, revisions, filenames, SHA-256](weights.json) are in order Qwen2.5-0.5B-Instruct and SmolLM2-360M-Instruct. Place the two Q8_0 GGUF files in one directory and supply its path as MODEL_DIR below. NEW_DIR must not already contain either output file. Model weights have their own terms. Different builds or hardware can change results.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=4
python collect.py 0 MODEL_DIR NEW_DIR
python collect.py 1 MODEL_DIR NEW_DIR
python recount.py NEW_DIR
```

Compare each model with [results.json](results.json), including clean replay agreement, failed competence screens and undefined metrics. No post hoc changes to the rule or to selected items are part of this pilot.
