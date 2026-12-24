# ENT wiki navigation review · 24 December 2026

[Reviewed edits](navigation.json) · [Offline replay](replay.py) · [Publication workflow](../../../.github/workflows/wiki-navigation-20261224.yml) · [Hosted run history](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/actions/workflows/wiki-navigation-20261224.yml)

This record follows the [first-error wiki edition](../SERI-First-Errors-2026-12-24.md). The earlier edition remains a dated reference. The navigation revision preserves its first-error page byte for byte. The ENT repository and wiki have separate Git histories.

| Checkpoint | Finding and review |
| --- | --- |
| 1. Source | The parent wiki commit was `c09af60f649f20764e9a5e08e978cb752e127cff`. Its tree `d842038a3d6020c558bd5a9c50b20d7ed03d405d` contained 22 pages plus a sidebar and footer. The Home text said 21. Both Home links now use the live page index without a fixed count. |
| 2. Navigation | Quick Overview and Roadmap had no dedicated pages. Their links now lead to the guide and the dated review of the archived roadmap, with Arabic destinations alongside them. The Arabic footer points to the Arabic simulation results. |
| 3. Targets | Two guide links and one threshold-page link named missing sections. The Arabic synthesis path encoded two hyphens twice. Core Metrics pointed to Formal Axioms. Check the target heading and page name even when the server returns HTTP 200. |
| 4. Sources | The SERI guide link now opens the repository without its obsolete fragment. The Green and White paper links use verified Git objects. The Yellow Paper filename remains visible with an availability note. No substitute paper or proof was inferred. |
| 5. Interpretation | A dated English and Arabic note separates the preserved script from the repaired implementation. Offline tests establish software behavior only. The original simulation statement, equations, thresholds, results and integrity pause remain intact. |
| 6. Scope | The 15 exact replacements affect ten Markdown files. A source scan checked 74 distinct absolute wiki and ENT site path and fragment combinations against captured GitHub headings and the ENT checkout. The first pass mistakenly treated a directory URL as a missing file. Resolving its index page left no unmatched targets in that set. |
| 7. Replay | Python 3.9 through 3.12 independently reproduced the complete target tree. The staging command rejected the wrong parent, an uncommitted file and an altered substitution in disposable copies. The workflow passed actionlint. A local bare remote accepted the expected successor and a repeat created no additional commit. |
| 8. Publication | The workflow requires the original parent and the exact new tree, pushes without force and compares the remote commit ID. Check the hosted run and live pages separately. This source replay cannot certify the rendered website or any later revision. |

## Reproduce without publishing

Run the following from a local ENT repository checkout. Supply a full local clone of the ENT wiki containing the reviewed parent. The default command makes a temporary copy. The workflow alone uses the staging option on a disposable checkout.

```sh
python3 -B docs/wiki/navigation-2026-12-24/replay.py /path/to/ENT.wiki
```

Expected tree `672054f8c1a56b55f1069579511df98a599c656f`. After publication, compare the deployed tree and its parent with the reviewed values. Open the [guide](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/wiki/A-Guide-to-ENT-%28Emergent-Necessity-Theory%29#what-is-ent), [Core Metrics](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/wiki/ENT-Core-Metrics#ent-core-metrics--structural-coherence-%CF%84t-and-recursion-thresholds) and [Arabic synthesis](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/wiki/ENT%E2%80%90Arabic%E2%80%90Synthesis---نظرية-الضرورة-الناشئة#-جوهر-النظرية). Confirm that each page displays its named section and that the [English](https://emergent-necessity.org/paper-status#P-328ae9f7ad) and [Arabic](https://emergent-necessity.org/paper-status-ar#P-328ae9f7ad) roadmap links open the same review record.

## خلاصة المراجعة

صُحّحت روابط الفهرس والأقسام والتوليف العربي، وأُحيل القارئ إلى مراجعة خارطة الطريق بلغته. تبيّن الملاحظة المؤرّخة الفرق بين الشيفرة الأصلية والنسخة المصحّحة. بقيت المعادلات والعتبات والنتائج كما هي، وما زال التحقّق التجريبي باستخدام العتاد الكمومي معلّقًا.
