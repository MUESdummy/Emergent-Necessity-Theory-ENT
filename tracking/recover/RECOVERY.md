# Rehearse a Git recovery

Run this procedure separately for ENT, SERI, Necessity and each independent Site source repository. Use Python 3.11 or later and current Git on Linux. The tool runs locally. It never pushes, deploys or writes to your live database.

## What to keep

A successful capture produces three items in a new private directory.

| Item | Contents |
| --- | --- |
| `mirror.git/` | Bare copy for direct examination, with the remote removed to avoid accidental pushes |
| `full.bundle` | Portable Git history reachable from recorded references |
| `manifest.json` | Branches, tags, notes and other visible references, their exact object IDs, symbolic targets, HEAD and SHA-256 digest of the bundle |

Store the bundle and manifest in independent protected storage. Keep the **printed manifest digest** separately in a trusted audit record with the repository identity, UTC time and edition. Someone able to change both the archive and its trusted digest could substitute different data. Never commit backup directories or secrets.

## Capture and restore

Start in the directory containing the scripts. Use a trusted, quiescent, full local mirror for maximum coverage. A normal checkout may lack server branches and notes. Compare the local inventory to the expected server references first. The script cannot discover data never fetched. Budget space for three copies plus temporary Git files.

```sh
python3 -B test_recover.py
python3 -B recover.py capture /path/to/source.git /backups/new-edition
```

Capture checks source integrity, compares all recorded references against the mirror, inspects historical objects for Git links and LFS pointers, verifies the bundle and rehearses recovery into an empty directory. It checks references again before completing. Preserve the source if any check fails. Failed operations may leave partial output. Use a fresh path for each attempt. Only trust a zero exit with a recorded digest.

For a second recovery, replace the digest variable with the trusted value saved independently.

```sh
python3 -B recover.py restore /backups/new-edition /trial/restored.git "$MANIFEST_SHA256"
git clone --no-local /trial/restored.git /trial/work
```

Restore verifies both digests, reconstructs a bare repository, compares the recorded references and runs Git's full strict integrity check. Use the trial checkout to run project tests and replay the research edition. Compare reference results, exact raw text and language annotations, equations, thresholds and data totals before considering any change to production.

## Limits

- Capture refuses detected dirty, ignored or untracked files, hidden index flags, stashes, active operations, detached HEAD, linked worktrees, shallow and partial clones, alternates, Git links and standard LFS pointers. Preserve work separately. Never delete files to pass a check. LFS payloads and submodule repositories need independent recovery.
- Coverage ends at reachable Git objects. Reflogs, unreachable commits, local configuration, hooks, GitHub settings, issues, reviews, release attachments and external datasets need separate handling. A GitHub wiki is a separate repository.
- Save live databases, object stores, provider configuration and protected secrets independently. Reconcile them at a common checkpoint. Passing this procedure verifies the recorded Git history only. It makes no claim about empirical validity, exact deployment equivalence or lossless live transaction recovery.
