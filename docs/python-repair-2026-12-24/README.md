# ENT Python package repair · 24 December 2026

[Failed workflow](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/actions/runs/51606443525) · [Recorded checks](review.json) · [Tests](../../tests/test_quantum_repair.py) · [Current workflow](../../.github/workflows/python-package.yml)

> **Follow-up on 24 December.** This page records the first repair at [db39f8a](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/tree/db39f8a401c3a34c571a93a3334fc161cb44729a). The [branch and coverage review](branch-review.md) documents the four skipped steps in that run and the updated commands for all four Python versions.

The [original program](Quantum_validation.py.txt) fails to parse at line 58. The [working revision](../../Simulationa/Quantum_validation.py) distinguishes an observation at time zero from a window with no qualifying sample. It also formats a returned scalar directly. These repairs concern software behavior. The [quantum integrity pause](../integrity-2026-12-16/quantum/quantum_review.md) remains in force. No provider, hardware, empirical trace or calibration was used.

## Checkpoint reviews

| Checkpoint | Evidence and decision |
| --- | --- |
| 1. Reproduce the failure | The [parent revision](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/tree/b54c232f342cd2091221e52fc56b9f0a8de7111f) failed Python 3.9 setup on Ubuntu 26.04. Python 3.10 and 3.11 reached Flake8 and stopped at E999. The 54 existing tests passed locally on Python 3.12 despite the parse failure. Keep the fatal lint check and add direct regression tests. |
| 2. Preserve the source | The [initial Git version](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/b3a9c4e3eed0d3e97ec464999ca5281df3395eb6/Simulationa/Quantum_validation.py), both cited historical revisions and the parent all contain the same 2,508 bytes. Store that exact blob as text, including its original whitespace. Leave the three historical ledgers and the old failed run intact. |
| 3. Test the smallest change | Adding the missing parenthesis alone made the file parse but failed the original hash check. An all-false Boolean mask still produced index zero, and indexing the scalar time raised an error. Reject this intermediate version. |
| 4. Separate provenance from execution | The [source reader](../../Simulationa/quantum_history.py) verifies the working revision and the archived original independently. The historical verifiers use the original bytes for the original path. The archived parse failure at line 58 is still required. All other source lookups are unchanged. |
| 5. Check the mathematics | The body from the provider call through scoring, plotting and the first two returned fields remains byte-identical. The original gradient expression remains intact. The exact integer comparison below agreed at every positive count. Preserve the zero-count exception and the strict inequality. |
| 6. Challenge event reporting | Tests cover the immediately adjacent floating-point values around 1.15, equality, a first or last hit, repeated hits and no hit. The helper rejects missing, malformed, nonfinite, masked, complex and unordered inputs. A missing observation cannot establish a no-hit result. |
| 7. Challenge both verifiers | In disposable copies, each verifier rejected an alteration from 1.15 to 1.16 in either version. Tests also reject deletion of either file. A separate malformed Python file triggered E999. No lint exclusion or suppression was added. |
| 8. Compare the release | All four local environments passed fatal repository-wide lint and the package suite. The two research environments also passed unrestricted discovery. The 16 documentary checks passed. All 43 source hashes and 10 simulation check groups reproduced. The simulation report was byte-identical to the parent. The earlier evidence checks, 4,225 proxy cases and tracking checks including Lean 4.12.0 passed. |

## Meaning of the reported time

For positive counts the original program uses probability `p₁ = m / shots` and `κ_R = −ln(p₁) / ln(2)`. The strict condition is `κ_R > 1.15`. At 1,024 shots and positive integer count `m`, the equivalent integer comparison is

```text
2^23 × m^20 < 1024^20
```

The passing counts are 1 through 461. At 512 counts the score equals 1. At zero counts the archived code explicitly assigns zero. That exceptional branch is preserved and can distort low-count behavior. No smoothing, replacement estimator, new physical cutoff or conversion to the historical 0.2 and 1.5 proposals was introduced.

`critical_time` is the first qualifying sampled time in nanoseconds, including 0.0 if the first sample qualifies. It is `None` when no sample qualifies. `observed_window_ns` gives the first and last sampled times. The observation says nothing about an unobserved crossing between samples or after the window. The population score alone cannot establish coherence or awareness.

The tests replace provider, circuit execution and plotting interfaces with local stand-ins. They exercise the program's own calculation on constructed counts, with an independent finite-difference comparison. The example retains the historical backend name, credential placeholder and simulation procedure. Optional imports occur only when calling the external demonstration. Provider availability and operation of that demonstration remain unverified.

## Reproduce the first repair at db39f8a

Use a clean environment outside the checkout. The commands below run from the repository root in a full Git clone. Python 3.9 and 3.10 cover the package and offline regressions. The tracking tools require Python 3.11 or later. Python 3.11 and 3.12 include the archived scientific dependencies for full test discovery. Ubuntu 24.04 has builds for all four interpreter lines in the [Actions interpreter manifest](https://github.com/actions/python-versions/blob/main/versions-manifest.json). The workflow pins the test tools and direct numerical requirements. Transitive dependency builds can vary.

```sh
python -m pip install --only-binary=:all: -r .github/python-checks.txt
python -m flake8 . --count --select=E9,F63,F7,F82 --show-source --statistics
python -m pytest -q tests
```

On Python 3.11 and 3.12 also run the full suite.

```sh
python -m pip install --only-binary=:all: -r Simulationa/evidence-2026-12-19/neuro/requirements.txt
python -m pip check
python -m pytest -q
```

For the historical review, use Python 3.12 and NumPy 2.3.5. The tracking command also requires Lean 4.12.0.

```sh
git show b54c232f342cd2091221e52fc56b9f0a8de7111f:Simulationa/Quantum_validation.py | cmp - docs/python-repair-2026-12-24/Quantum_validation.py.txt
python -B Simulationa/check_results.py
python -B scripts/verify_ent_corrections.py
python -B scripts/verify_ent_proxy_audit.py
python -B Simulationa/evidence-2026-12-19/check_release.py
python -B tracking/check.py
```

The [workflow history](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/actions/workflows/python-package.yml) records hosted outcomes separately. Compare the run for the commit being inspected. The local review records software compatibility and preservation only.

## خلاصة المراجعة

حُفظ الملفّ الأصلي كما كان، بما فيه الخطأ النحوي في السطر 58. في النسخة المصحّحة، تُعاد قيمة الزمن صفرًا إذا تجاوزت القراءة الأولى الحدّ، وتُعاد القيمة `None` إذا لم تتجاوزه أيّ قراءة خلال فترة الرصد. بقي شرط التجاوز الصارم عند 1.15 كما هو، ولم تتغيّر معادلة المؤشّر أو معالجة العدّ الصفري. أُجريت اختبارات البرمجيات على مدخلات مصطنعة. لم تُجرَ تجربة عتادية، وما زال الاستناد إلى النتائج الكمّية القديمة بوصفها دليلًا تجريبيًا معلّقًا.
