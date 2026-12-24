# Record and replay the evidence for one run

Use this offline, opt-in recorder for ENT, SERI or Necessity. Python 3.11+ and the standard library suffice. It does not instrument the live applications. A new snapshot records the evidence available at one point in time. Preserve earlier snapshots when corrections arrive.

## What goes where

| Location | Meaning |
| --- | --- |
| `run.json` | Project, run identifier, UTC creation time, source commit, protocol, model, tokenizer, software, seed, evidence type, labeling, languages, equation, sign, units, threshold, precision and claims. The original JSON bytes survive. |
| `inputs/` | Frozen raw observations and source references. Include a protocol, environment lock and the original text alongside any derived views. |
| `outputs/` | Results, failures and exclusions. Keep precise numerical values as text with units. Include the full comparison with controls. |
| `checks/` | Per-check evidence. Each claim identifies the method, reviewer, status and relative file path. |
| `SNAPSHOT/payload/` | Copy of every supplied file, including the specification. |
| `SNAPSHOT/receipt.json` | Per-file byte counts and SHA-256 fingerprints, project and recorded review status. Keep its SHA-256 independently. |

For ENT name the exact axiom or hypothesis and the equation version. Keep formal, empirical and synthetic runs separate. For SERI keep aligned original English and Arabic, protected labels, model and tokenizer versions and split assignments. Preserve diacritics and one-to-many alignments. For Necessity include the forecast freeze, source times, forecast window, cutoff and same-horizon baseline. Never copy confidential accounts, contact information, deployment secrets, restricted study data or private keys into a shared repository. Use a separate approved store for sensitive evidence.

## Try the isolated fixture

Run these commands from this directory in a Git checkout. Change `SERI` to `ENT` or `Necessity` to test the same transport. The fixture uses a toy strict inequality at equality and preserves an unfavorable outcome. It establishes no project threshold or research finding.

```sh
python3 -B -m unittest discover -s . -p 'test_ledger.py'
work=$(mktemp -d)
python3 -B synthetic.py SERI "$(git rev-parse HEAD)" "$work/source"
digest=$(python3 -B ledger.py seal "$work/source" "$work/archive")
printf '%s\n' "$digest"
python3 -B ledger.py verify "$work/archive" "$digest"
```

For real runs use `synthetic.py` as the field example, replacing the entire fixture with the actual data. Work from a stable, trusted folder with only these four entries. Avoid symlinks, hidden files, duplicate keys and concurrent writes. The command requires at least one input file and one output file. It copies and rechecks the supplied files, so allow space for a second copy. A missing or changed file after sealing stops verification. Empty folders and filesystem metadata are outside the comparison.

- `seal` requires a new destination and prints a digest. Put that digest in an independently protected audit record. Never accept a digest supplied alongside a suspect copy without authenticating it.
- `verify` requires that retained digest. Exit status zero means the supplied files and receipt agree. Inspect the separate review state and outcomes before using any finding.
- `six_checks_recorded` requires at least six passing checks per claim with distinct method names and distinct nonempty evidence files. `review_required` preserves incomplete, failed or pending reviews and errors. Claims may be favorable, unfavorable, inconclusive or errors. Six methods from a single script cannot establish independent review. The recorder cannot verify that an author supplied every input, the correct commit, or a true mathematical statement.
- If an operation fails, keep the partial directory for diagnosis and retry into a new path. New paths prevent accidental overwrites. Administrators can still change local files. Retain independent protected copies and test their restoration.

## Optional integrations

Use isolated, reviewed environments for the following commands. Keep outbound networking disabled. Neither optional adapter is required for the core check. The default unit tests use mocks. For a local integration test, use a fresh Linux x86-64 Python 3.12.16 environment with the versions in `optional-requirements.txt` and `dvc` on its PATH. Run `python3 -B check_adapters.py` from this directory. It exercises each project with synthetic evidence, compares restored files and independently verifies the MLflow SQLite database, tags, project and unfavorable outcome. It uses temporary folders. The pinned versions exclude the optional Docker runtime.

```sh
python3 -B ledger.py dvc "$work/archive" "$digest" "$work/dvc"
python3 -B ledger.py mlflow "$work/archive" "$digest" "$work/mlflow"
sh batch.sh "$PINNED_PYTHON_IMAGE" "$work/archive" "$digest"
```

- The [DVC](https://doc.dvc.org/command-reference/add) adapter creates a new Git-independent local cache, adds the snapshot, restores from the cache and verifies its receipt. Retain both `data.dvc` and the data. No remote is configured. Budget temporary room for up to three additional copies.
- The [MLflow](https://mlflow.org/docs/latest/api_reference/python_api/mlflow.client.html) adapter writes a new SQLite index at `runs.sqlite` for one snapshot. It reads back the selected tags and exact result strings. The index omits raw evidence. A completed indexing job conveys no scientific approval.
- The batch wrapper runs one verification in an existing, trusted [Docker](https://docs.docker.com/reference/cli/docker/container/run/) image containing Python 3.11+ identified by its SHA-256 digest. Only the verifier and snapshot are mounted read-only. The job has no network, one CPU and a 512 MiB memory limit. For multiple jobs queue one command per snapshot and retain each exit code and JSON output. No cloud account, service, persistent schedule or paid job is created.

## Record an actual release check

From the repository root run `python3 -B tracking/runs/snapshot.py /new/external/directory`. This runs the mandatory local suite before sealing a **reproduction** record of the selected public files and checks. It does not run a new study or connect to live services. The favorable outcome refers only to software verification. Original adverse research results remain in the preserved inputs. All checks have an automated reviewer. Independent scientific review must be documented separately. Optional private Site and cross-repository receipts remain separate.
