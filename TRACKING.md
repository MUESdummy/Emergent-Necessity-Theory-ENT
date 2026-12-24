# ENT · How to trace and restore a release

The [source catalog](tracking/meaning/meaning.json) keeps the manuscript fraction, the wiki expression, the signed AI proxy and SERI's paired score distinct. The historical AI value near 0.6 does not become a SERI cutoff. The two recorded quantum values stay under review. Retain the original texts and write a new correction record for any change in interpretation.

| Question | Where to look |
| --- | --- |
| What changed in the sign convention? | [Dated correction](docs/ENT_AI_Proxy_Sign_Convention_2026-12-03.md) and [documentary verification](scripts/verify_ent_corrections.py) |
| Which data does the public tracker display? | [English](seri-tracker.html), [Arabic](seri-tracker-ar.html), [records](seri-tracker-records.json) and [change feed](seri-tracker-feed.json) |
| How do I reproduce the tracker? | [Collector and public inputs](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/tree/main/tracking/release). The entry in this repository records the version examined. The feed can advance after that edition. |
| What needs separate preservation? | [Wiki](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/wiki), historical records, published artifacts and independent datasets. The SERI collector has its own restricted history. |

The Lean proofs check signed-gap equivalence, positive rescaling and equality, and give a logical counterexample to inferring an independent outcome from exposure alone. These results do not settle whether any physical or behavioral system follows an ENT threshold.

## حدود الدليل

تُحفظ صيغة كلّ مقياس ومقامه ومجال استعماله مع مصدره. لا يُنقل حدٌّ عددي من أداة إلى أخرى من دون معايرة مستقلة. يبيّن السجل أين تغيّر المصدر، وتبقى دلالة التغيّر ووجاهة التفسير موضع مراجعة.

## SERI publication review · 24 December 2026 · Work in progress

The [earlier edition](tracking/release/edition-2026-12-24-before-first-errors.json) is preserved byte for byte. The [successor](tracking/edition.json) records the revised bilingual pages and tracker, and the [new wiki page](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/wiki/SERI-First-Errors-2026-12-24). The [navigation patch](docs/wiki/first-errors-nav.patch) and the [page source](docs/wiki/SERI-First-Errors-2026-12-24.md) reproduce the published wiki tree from its recorded parent. The earlier wiki pages remain in history.

| Checkpoint | Review result |
| --- | --- |
| Provenance | The [local data](tracking/release/first-errors-2026-12-24.json) are a byte copy of [SERI’s grouped results](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/blob/3cd980197723c47b35342818aa33a4817a54f475/archives/2026-12-24-first-errors/findings.json). Count the underlying observations once. |
| Selection | Among 123 selected turns, 119 repeated a wrong code. Three followed correct answers and one followed an answer outside A/B. The 121 positive scores compare parallel conversations. |
| Timing | Of 223 eligible follow-ups, 25 produced first wrong codes, all on questions keyed A. None of the 11 evaluation cases had an observation after the opening at a lead of two or three turns. |
| Limits | The number of positive scores on these 25 errors changed from 18 to 12 with a different neutral reference. The original full-vocabulary S1 failure and the reversal without SmolLM2 Arabic remain on record. |
| Language | [Guide revision and checks](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/commit/79a14932d78fa04a591b8db2b6c69e0002e2322b) retain the old guide and record new public development examples. They carry no performance claim. |
| Publication | Both languages add two linked entries to the 13 earlier records. The collector still observes 13 files and eight sections per language plus two page totals. Its version and the archived revision 2 feed remain reproducible. Later feed revisions record source changes only. |

Run `python3 -B tracking/release/check_first_errors.py` in a full checkout. This also runs in the integrity job. The original December 19 generator predates this supplement. Rebuilding those historical pages in place would remove later notes. Use the dated source in an isolated checkout for historical replay.

**نطاق المراجعة.** حُفظت السجلّات السابقة وأضيف قيدان يميّزان الخطأ الأوّل من تكراره، والغرض من الفعل من الخبر عن وقوعه. لم تتغيّر معادلة المؤشّر أو العتبات. تبقى القدرة على الإنذار المبكر قيد البحث.

## Reproduce the 24 December 2026 review

The [public ZIP](tracking/archive/2026-12-24/Research_Transfer_Receipts_2026-12-24_Public.zip) contains verification receipts, synthetic load results and a reconstruction script for ENT, SERI and Necessity. Use the [checksum and instructions](tracking/archive/2026-12-24/README.md) before opening the archive. The three source histories remain separate.

## Find the automated reports

Open [Research integrity](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/actions/workflows/research-integrity.yml) and select the matching commit and attempt. The workflow runs on pushes and pull requests to main, or on manual dispatch. The integrity artifact contains the release receipt and, when completed, the [million-row synthetic comparison](tracking/sqlstate/SQLITE.md). Two individual FAIL verdicts are intentional changes to test detection. Each actual verdict must agree with its expected value.

Check the overall job status and compare the receipt digest with the log. A failure may leave incomplete or missing files. Keep those attempts as well. GitHub retention is finite. Copy the reports and digests to independent protected storage for long-term use. Automated reports exclude the private Sites checkout, live databases and independent scientific review.

## Run the checks

Use Linux, a full Git checkout, Python 3.12 and Lean 4.12.0. Run from the repository root. The commands write only to new paths outside the checkout. These checks never deploy or read live tables.

```sh
work=$(mktemp -d)
python3 -B tracking/check.py --receipt "$work/verification.json"
digest=$(python3 -B tracking/runs/snapshot.py "$work/snapshot")
python3 -B tracking/runs/ledger.py verify "$work/snapshot" "$digest"
```

Keep the printed digest separately with the trusted release ID. The first command records all attempted checks and returns a nonzero exit on disagreement. Inspect a failed receipt before making another attempt. The second command repeats the checks, seals the selected original files and results and prints a separate snapshot digest. The third checks that snapshot against the digest. With no Lean installation, `--core-only` on the first command records a partial result. Never use a partial result for acceptance.

Use `--site /path/to/authorized/checkout` on the first command to verify the exact recorded Sites commit and tree privately. The report identifies this check separately. For SERI only, `--ent /path/to/ENT` adds the historical cross-repository comparison. Without those options the corresponding checks remain outside scope.

| Function | Input, output and limit |
| --- | --- |
| [Edition](tracking/edition.json) and [checks](tracking/check.py) | Identify the parent, source tree, selected files and deployed source. Record the checkout revision, time and result of each check. Extra files or changes outside the monitored set need separate review. |
| [Meaning](tracking/meaning/meaning.py) | Read the pinned Git revision and current bytes separately. Replay six project-specific groups of mathematical and interpretive tests. Read the [definitions](tracking/meaning/meaning.json) before interpreting any result. |
| [Lean](tracking/formal/Boundary.lean) | Prove the specific lemmas stated in the file. The proofs cover their assumptions only. |
| [Git recovery](tracking/recover/RECOVERY.md) | Capture complete local histories as mirrors and bundles, then restore to a new path. Verify every branch and tag. A shallow or partial copy cannot qualify. |
| [Run records](tracking/runs/README.md) | Record inputs, output, software, equations, status, six checks, contrary outcomes and pending reviews. DVC restores snapshots. MLflow indexes selected metadata. These adapters are optional and local. |
| [Database recovery](tracking/sqlstate/SQLITE.md) | Compare two complete, protected, offline SQLite snapshots from the same checkpoint. The command checks values and duplicates without printing records. It cannot obtain a consistent production export. |
| [PostgreSQL](tracking/postgres/POSTGRES.md) | Optional, separate receipt log for passed checks. Failed receipts stay in the evidence archive. Ordinary writer privileges cannot revise past entries. No live migration. |
| [S3 and Batch](tracking/cloud/README.md) | Optional plan for restricted receipt metadata, retention readback and a pinned worker. A receipt alone cannot restore a file. No default cloud operations. |

## Before accepting a transfer

1. Record upstream branch and tag IDs, the approved source commit, deployment version, database checkpoint and file inventory. Include the wiki, releases, platform settings, issue history, large files and protected keys in separate inventories if used. Keep secrets out of Git.
2. Restore into a new environment. Recheck hashes, counts, language context, numerical precision, dates, units, thresholds, exclusions and unfavorable results. No automatic translation, retokenization or change of definitions is allowed in this step.
3. Retain the original and any failed checks. For an intended change, add a dated successor with links to both editions, an explanation and fresh tests. A matching digest establishes byte identity only. Record independent human or experimental reviews separately.
4. Keep a separate protected copy and repeat the restore before moving traffic. Production failover, synchronously durable commits and point-in-time recovery require a separately configured and tested database service. A passing release report does not establish those properties.

Related guides cover [ENT](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/main/TRACKING.md), [SERI](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/blob/main/TRACKING.md) and [Necessity](https://github.com/MUESdummy/Necessity-App-v1.0-Tigris-Sun/blob/main/TRACKING.md).
