# SERI v0.1 · Withdrawing claims and tracing sources

**28 December 2026** · [SERI v0.1 · Arabic context and answer stability](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/wiki/SERI-Arabic-Representation) · [السياق العربي وثبات الإجابة](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/wiki/SERI-Arabic-Representation#العربية)

**[SERI v0.1 Research & Reproducibility Edition](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/releases/tag/v0.1-research) · Prerelease, 27 December 2026.** The package brings the existing tests and results together. Predictive validity and independent replication remain open. [Research package (ZIP)](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/releases/download/v0.1-research/SERI-v0.1-research.zip) · [File inventory (JSON)](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/releases/download/v0.1-research/SERI-v0.1-research.manifest.json) · [SHA-256](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/releases/download/v0.1-research/SHA256SUMS) · [Reproduction guide](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/blob/v0.1-research/REPRODUCE.md) · [النسخة البحثية التجريبية](https://emergent-necessity.org/seri-ar#research-edition)

**26 December 2026** · [Research status](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/blob/main/RESEARCH_STATUS.md) · [Both studies and code](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/tree/a4b5f5bcc4c29c0ba17dac194ac42933c111c594/extensions/sie-esr) · [الشرح بالعربية](https://emergent-necessity.org/seri-ar#sie-esr)

If six reports repeat one observation, counting six votes can overstate the evidence. If that observation is withdrawn, the system should reconsider its answer. These two provisional studies test those questions separately. Each used 50,000 scripted Arabic dialogues with repeated variants. The studies leave the score, threshold and decision to hold v1 unchanged.

## What happened when the evidence disappeared?

[Epistemic Suspension and Recovery (ESR 01)](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/tree/a4b5f5bcc4c29c0ba17dac194ac42933c111c594/extensions/sie-esr/esr-01) used 5,000 scenarios with ten variants each. ESR and two simpler rules succeeded on the same 12,800 of 20,000 primary cases. Among 11,200 previously correct cases, the rule continued to give a definite answer in 8,800 after withdrawal. It suspended judgment in 2,400.

## What happened when reports shared a source?

[Structural Independence of Evidence (SIE 01)](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/tree/a4b5f5bcc4c29c0ba17dac194ac42933c111c594/extensions/sie-esr/study) used 10,000 panels with five variants each. On the masked decision SIE answered 6,803 times and made 2,460 errors. At equal coverage, SIE had a 36.16% error rate. Selective voting had an expected error rate of 34.81% after weighting cases with tied vote margins proportionally at the cutoff. That calculation yields 2,367.85 expected errors for selective voting.

Combining SIE with ESR withheld one wrong answer and three right answers relative to ESR. With the preset cost of 0.25 per abstention and 1 per error, both incurred a mean loss of 0.225725. In another condition the combined rule withdrew 810/810 commitments, compared with 187/810 for ESR. An input adapter explicitly cleared the evidence. Success with that signal cannot establish recognition of unfamiliar withdrawal wording.

## What remains open?

These studies do not measure advance warning. A separate [forecast pilot](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/wiki/SERI-Readiness-Evidence-2026-12-26) tied raw perplexity on all 91 rankings from 14 eligible histories. The [input-encoding study](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/wiki/SERI-Foundation-04) shows why a model must first be able to distinguish the evidence. Independent testing with unseen tasks, blinded judgments, simpler comparators and stable counting rules remains necessary.

The [catalogue](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/blob/main/extensions/sie-esr/catalog.json) lists four untested proposals. They cover source tracing with blind labels, changing source reliability at matched coverage, memory of withdrawals, and measuring what a clarification question adds. [Test or challenge these claims](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/issues/5).

## العربية

يبقى SERI في الإصدار البحثي v0.1. اختبرت التجربة الأولى قدرة النظام على تعليق الحكم ثم استئنافه عند تغيّر الدليل. بعد سحب الدليل، استمرّ النظام في الإجابة بصورة قاطعة في 8,800 من أصل 11,200 حالة كانت إجابته فيها صحيحة قبل السحب.

واختبرت التجربة الثانية استقلال مصادر التقارير. عند تساوي عدد الإجابات، بلغت نسبة الخطأ في الأداة 36.16%، وبلغت النسبة المتوقّعة للتصويت الانتقائي 34.81%. حُسب هذا التوقّع بتوزيع الإجابات المتبقّية بالتساوي بين الحالات التي تساوت في فارق الأصوات عند حدّ الاختيار. وتساوت خسارة القاعدة المدمجة مع خسارة ESR وفق التكلفة المحددة مسبقًا. لكل تجربة 50,000 حوار مُحاكى بصيغ متكررة. ولا تثبت التجربتان القدرة على الإنذار المبكر قبل مخالفة قاعدة سبق للنظام الالتزام بها.

[سجل التجربة الأولى](https://emergent-necessity.org/seri-tracker-ar#record-esr01) · [سجل التجربة الثانية](https://emergent-necessity.org/seri-tracker-ar#record-sie01)
