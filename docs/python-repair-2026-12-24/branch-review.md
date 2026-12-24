# ENT Python coverage and branch review · 24 December 2026

All four local environments ran the same 74 offline tests. The [first repair](README.md) left four steps skipped across two jobs. The [GitHub run](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/actions/runs/51609665561) reported success because those steps were conditional. All required source files were already on main.

[Branch heads, test identities and checksums](branch-review.json) · [Workflow](../../.github/workflows/python-package.yml) · [Hosted results by commit](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/actions/workflows/python-package.yml)

## Checkpoint reviews

1. **Inspect the GitHub jobs.** At [db39f8a](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/commit/db39f8a401c3a34c571a93a3334fc161cb44729a), the [3.9](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/actions/runs/51609665561/job/159518531367) and [3.10](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/actions/runs/51609665561/job/159518531560) jobs each ran 26 package tests. Both omitted scientific dependency installation and unrestricted test discovery. The workflow selected only 3.11 and 3.12 for these steps.
2. **Trace the files.** Of ten side branches, seven were ancestors of main. These included the [package integration](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/pull/15). Two others matched the complete Git trees in [#13](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/pull/13) and [#14](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/pull/14). The remaining [July 2025 website setup](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/commit/92f14b69379916d7e732f299aa2883de6850ddf1) changed eight site and deployment files. It contained no missing Python work. Preserve those branches and the earlier failed runs. The scientific requirements file belongs in its [dated directory](../../Simulationa/evidence-2026-12-19/neuro/requirements.txt).
3. **Reproduce the uncovered failures.** Running the 40 original tracking tests separately gave 20 failures on 3.9 and 11 on 3.10. Both lack `hashlib.file_digest`. Python 3.9 also lacks `zip(strict=True)`. The archived NumPy, SciPy and scikit-learn releases require Python 3.11 or later. Keep the original pins on 3.11 and 3.12. Use [compatibility versions](../../.github/legacy-science.txt) only for the older interpreters and constructed fixtures.
4. **Check byte preservation.** The two standalone readers now stream SHA-256 in 256 KiB blocks. Both revisions agreed with one-shot hashing at seven byte lengths, including empty input and block boundaries. Added tests cover a multi-block Git bundle and six ledger input lengths.
5. **Check row equality.** The ordered SQLite comparison uses a distinct marker for an exhausted iterator. Either side having extra rows fails. With the ordered row sources supplied directly, both implementations agreed with sequence equality on all 14,641 pairs of sequences of length zero through four over three typed values. A database test also adds a trailing row with a null field to each side in turn.
6. **Replay the load test.** Run the original and revised checkers against their respective pinned test runners. The only change in the runner is the reviewed checker digest. Each run accepted a one-million-row synthetic backup, rejected removal of an Arabic diacritic, rejected a one-step binary64 change and accepted full restoration. An altered checker failed the digest check.
7. **Compare test identities.** Each environment retained the 71 original tests and added the same three regressions. The package subset is included in the full count. The workflow now rejects empty reports and explicit test skips. Both negative controls failed as required. The separate comparison of test identities guards this review against omissions that the skip count alone would miss.
8. **Recheck the research record.** The original simulation report was byte-identical. All 43 source hashes, 10 simulation groups, 16 documentary checks, 4,225 proxy cases, the December 19 evidence checks and the tracking checks including Lean 4.12.0 passed. Equations, thresholds, datasets and historical outcomes remain unchanged.

## Local results

| Python | NumPy | SciPy | scikit-learn | Package subset | All tests | Skipped |
| --- | --- | --- | --- | ---: | ---: | ---: |
| 3.9.25 | 2.0.2 | 1.13.1 | 1.6.1 | 26 | 74 | 0 |
| 3.10.22 | 2.2.6 | 1.15.3 | 1.7.2 | 26 | 74 | 0 |
| 3.11.18 | 2.3.5 | 1.17.0 | 1.8.0 | 26 | 74 | 0 |
| 3.12.16 | 2.3.5 | 1.17.0 | 1.8.0 | 26 | 74 | 0 |

## Reproduce the comparison

Use a fresh Linux environment outside the checkout for each Python version. Run from the repository root. For the parent test inventory, repeat on Python 3.12 at db39f8a in a separate checkout. Compare the printed hash with the inventory in the JSON record.

```sh
set -eu
python -m pip install --only-binary=:all: -r .github/python-checks.txt
case "$(python -c 'import sys; print("%d.%d" % sys.version_info[:2])')" in
  3.9|3.10) req=.github/legacy-science.txt ;;
  3.11|3.12) req=Simulationa/evidence-2026-12-19/neuro/requirements.txt ;;
  *) exit 2 ;;
esac
python -m pip install --only-binary=:all: -r "$req"
python -m pip check
python -m flake8 . --count --select=E9,F63,F7,F82 --show-source --statistics
python -m pytest -q tests
report=$(mktemp)
python -m pytest -q --junitxml="$report"
python - "$report" <<'PY'
import hashlib, sys
from xml.etree import ElementTree as ET
cases = ET.parse(sys.argv[1]).findall('.//testcase')
ids = {t.get('classname') + '::' + t.get('name') for t in cases}
if not cases or len(ids) != len(cases) or any(t.find('skipped') is not None for t in cases):
    raise SystemExit('Review missing, repeated or skipped tests')
print(len(ids), hashlib.sha256(('\n'.join(sorted(ids)) + '\n').encode()).hexdigest())
PY
```

The [load test](../../tracking/sqlstate/SQLITE.md) uses Python 3.12 and synthetic data. Use the matching checker and runner from each commit. Keep the documented research environments for data collection and historical replay. This review covers offline software. No hardware, new empirical observations, cloud operations or live database tests were involved. The quantum integrity pause continues.

## خلاصة المراجعة

شملت المراجعة الفروع الأحد عشر. كانت ملفات بايثون المطلوبة موجودة في الفرع الرئيسي. أدّت شروط تشغيل الاختبارات إلى تجاوز خطوتين في كلٍّ من الإصدارين 3.9 و3.10. بعد إصلاح مشكلات التوافق، اجتازت الإصدارات الأربعة الاختبارات المحلية نفسها، وعددها 74، من دون تخطّي أيّ اختبار. بقيت إصدارات الحزم المحدّدة لإعادة التجارب المؤرشفة على حالها، ولم تتغيّر المعادلات أو العتبات أو النتائج السابقة.
