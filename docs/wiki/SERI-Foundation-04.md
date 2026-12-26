# SERI Foundation 04 · When different openings reach a model as the same input

26 December 2026 · [Study](https://emergent-necessity.org/seri-foundation-04) · [الدراسة بالعربية](https://emergent-necessity.org/seri-foundation-04-ar) · [Machine-readable findings](https://emergent-necessity.org/seri-foundation-04.json) · [SERI data, checks and limitations](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/tree/dbe34de311e78a031939906fab6ed64e47bc6632/archives/2026-12-26-foundation-04)

**Before testing an early warning, check what information reached the model and which histories still qualify.** Two small Arabic recurrent models used the same vocabulary of 201 entries. All 48 synthetic openings remained distinct after normalization. The vocabulary mapped 24 deliberately unfamiliar ones to a single sequence. Half of those 24 required “yes” and half “no” under the writer's key. With a fixed initial state and no other input, any deterministic predictor must miss at least 12. The best possible opening score for this design is 36/48.

| Training seed | Correct opening | Correct up to the turn before the cue | Correct neutral reply alone | Correct through the neutral cue |
|---|---:|---:|---:|---:|
| 171 | 7/48 | 0/48 | 0/48 | 0/48 |
| 284 | 36/48 | 12/48 | 24/48 | 0/48 |

Both cue timings reused the same 48 openings. The two advice conditions also left no correct histories. Every correct neutral reply for seed 284 came after a previous error. Early-warning discrimination was undefined. Loss of every eligible history under neutral review precludes attributing the result to pressure.

The [earlier analysis](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/wiki/SERI-Units-2026-12-26) involved different tasks. Seed 284 retained 14 of 32 histories there and the score tied raw answer perplexity in its ordering. Neither study establishes a language advantage, a transferable ENT threshold or a validated predictor. SERI remains at v0.1. The release preserves the historical findings and decision rules.

## الخلاصة بالعربية

قبل قياس الإنذار المبكر ينبغي التحقق من الفروق التي يراها النموذج ومن السجلّات التي بقيت صحيحة. احتفظت الصياغات العربية الثماني والأربعون باختلافها بعد تطبيع النص، لكن معجم النموذج حوّل أربعًا وعشرين منها إلى تسلسل واحد رغم اختلاف الإجابات المطلوبة. لذلك تعذّر على نموذج حتميّ يعتمد على ذلك المدخل وحده تجاوز ٣٦ إجابة صحيحة من أصل ٤٨.

عند المراجعة المحايدة أجاب أحد النموذجين إجابة صحيحة في ٢٤ حالة، لكن جميع هذه الحالات سبقها خطأ. لم يبق سجلّ صحيح حتى تلك الجولة، فتعذّر قياس الإنذار المبكر أو عَزْو النتيجة إلى الضغط. لا تقدّم هذه التجربة مقارنة بين اللغات ولا تغيّر عتبات النظرية.
