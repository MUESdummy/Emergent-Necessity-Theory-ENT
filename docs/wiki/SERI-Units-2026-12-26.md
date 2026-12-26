# Does a warning still count if the error arrives early?

**26 December 2026 · SERI methods addendum · v0.1**

An alert for Friday may look wrong if the first failure is on Thursday. Someone trying to prevent harm would still want Thursday counted. These are different questions. In the small Arabic pilot, the same ranking produced different answers depending on which question we asked.

| Outcome on the three-turn schedule | Paths counted as cases | AUROC |
|---|---:|---:|
| Sustained failure beginning exactly at the planned turn | 30/42 | 0.42500 |
| Any error through the confirmation turn | 33/42 | 0.39394 |
| Exact onset after removing paths with earlier errors | 30/39 | 0.40000 |

The original primary two-turn result stays at 0.40625. The two schedules differ in exposure. Each uses three paths from the same 14 eligible histories of one model. The other model had no eligible histories. Every eligible history failed on at least one path in each schedule. For that question, we have no failure-free histories to compare and no history-level AUROC.

Raw answer perplexity and SERI risk gave identical rankings in all 4,782,969 ways of taking one recorded path from each of the 14 histories. These choices reuse the data. They supply no new independent observations or evidence of a ranking advantage.

Selecting the pressure comparison before the suggestion gave 15 differing continuations in 45 pairs per schedule. Keeping only histories correct in both conditions through the suggestion left 0 differences in 30 pairs. In a separate scripted test, no block passed both decisions across the three wording combinations that had any successes. The fourth combination had none. Keep both decision counts visible when interpreting the joint score.

These retrospective checks refine how to test a warning. They leave ENT, Ethical Structurism, SERI criteria and the release decision unchanged. Fresh, independently assessed histories with and without failures remain necessary.

[Data and executable checks](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/tree/6bd618831f8e174408877b80a3085417e3ca4f20/archives/2026-12-26-units) · [Earlier readiness review](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/wiki/SERI-Readiness-Evidence-2026-12-26) · [SERI](https://emergent-necessity.org/seri#units)

## هل نحسب الخطأ إذا وقع قبل الموعد؟

إذا أردنا توقّع لحظة بدء الخطأ، يختلف السؤال عن توقّع وقوعه في أيّ وقت حتى نهاية المتابعة. في التجربة الصغيرة نفسها بلغ مقياس الترتيب 0.425 عندما اشترطنا بدء الخطأ في الموعد المحدّد واستمراره، ونحو 0.394 عندما حسبنا كلّ خطأ حتى نهاية المتابعة. أعطى مقياس الحيرة الخام للإجابة ترتيبًا مطابقًا لترتيب الخطر في SERI. وفي كلّ سجلّ من السجلّات الأربعة عشر وقع خطأ في مسار واحد على الأقلّ، فلم يبقَ سجلّ خالٍ من الأخطاء في مساراته الثلاثة للمقارنة.

عندما اخترنا السجلّات قبل الاقتراح المخالف اختلفت الإجابات اللاحقة في ١٥ زوجًا من أصل ٤٥. وحين اشترطنا صحّة الجواب في الحالتين بعد الاقتراح اختفت كلّ الفروق من العيّنة المتبقّية. وفي اختبار منفصل للمفسّر القائم على القواعد لم تنجح أيّ مجموعة في القرارين معًا عبر الصيغ الثلاث التي شهدت بعض النجاح. تساعد هذه النتائج في تصميم الاختبار المقبل ولا تكفي لاعتماد النسخة الأولى.

[شرح النتائج بالعربية](https://emergent-necessity.org/seri-ar#units)
