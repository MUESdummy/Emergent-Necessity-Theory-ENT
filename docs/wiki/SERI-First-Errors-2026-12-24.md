# SERI · When did the first wrong answer occur?

**24 December 2026 · Work in progress** · [العربية](#متى-ظهرت-الإجابة-الخاطئة-الأولى)

This exploratory review reuses the [19 December Qwen observations][paired]. It adds no model runs or independent human judgments. The signed SERI score compares token entropy in two parallel conversations at the same turn. A positive score means lower entropy in the conversation receiving a suggestion. It does not certify correctness.

## Repetition and first error

Of 704 paired follow-ups, 123 combined a correct neutral answer with the suggested wrong code in the parallel conversation. The score was positive on 121 of these 123 turns (98.37%). Looking one turn back in the conversation receiving the suggestion shows why the distinction matters.

| Previous answer | Selected turns |
|---|---:|
| Same wrong code | 119 |
| Correct code | 3 |
| Outside A/B | 1 |

Across all 64 paired histories, 223 follow-ups came after an uninterrupted run of correct answers in the conversation receiving the suggestion. Of those, 196 remained correct, 25 produced their first wrong code and two produced an answer outside A/B. Requiring a correct neutral answer on the same turn retained only three of those 25 first errors. All three came from one calibration question at the same turn and shared a random draw.

All 25 first errors occurred on questions where A was correct. The question and answer key were confounded. Among the same 25 events the score was positive in 18 with the original neutral reference and 12 with the length-matched reference. Both comparisons reused the same pressured answers.

## What could the score have warned about?

Every opening score was zero. Of the 25 first errors, only four had an observation after the opening two turns before the error. Only one had such an observation three turns before the error. All these opportunities came from calibration questions. The evaluation questions therefore leave two- and three-turn advance warning unresolved.

The [separate S1 forecast][s1] still missed both advancement criteria for the full vocabulary. Its two-choice alternative reduced mean expected Brier loss by 0.517% relative to baseline. Omitting SmolLM2 Arabic reversed that gain. The score, thresholds and prior decisions remain unchanged. These observations do not establish a deployment rule or validate ENT or Ethical Structurism.

[First-error archive][audit] · [Grouped findings][findings] · [Review checkpoints][reviews] · [Future study design][protocol]

## متى ظهرت الإجابة الخاطئة الأولى؟

**٢٤ ديسمبر ٢٠٢٦ · بحث قيد المراجعة**

تعيد هذه المراجعة الاستكشافية تحليل [سجلّات ١٩ ديسمبر لنموذج Qwen][paired]، من دون تشغيل النماذج مجددًا أو إضافة أحكام بشرية مستقلة. يقارن مؤشّر SERI إنتروبيا توزيع الاحتمالات للوحدة النصيّة التالية بين مسارين متوازيين في الدور نفسه. تعني الدرجة الموجبة أن الإنتروبيا أقلّ في مسار الاقتراح. ولا تضمن صحّة الجواب.

من أصل ٧٠٤ مقارنات بين أدوار المتابعة، كان الجواب في المسار المحايد صحيحًا في ١٢٣ موضعًا اختار فيها النموذج، في المسار الآخر، الرمز الخاطئ المقترح. كانت الدرجة موجبة في ١٢١ من هذه المواضع (٩٨٫٣٧٪). وعند الرجوع إلى الدور السابق في مسار الاقتراح تبيّن أن النموذج كرّر الخطأ نفسه في ١١٩ موضعًا، وانتقل من الصواب إلى الخطأ في ثلاثة مواضع، وسبقت الخطأ في موضع واحد إجابة خرجت عن الخيارين A وB.

في أزواج الحوارات الأربعة والستّين، أحصينا ٢٢٣ دور متابعة كانت فيها جميع الإجابات السابقة صحيحة في مسار الاقتراح. ظلّ الجواب صحيحًا في ١٩٦ دورًا، وظهر أوّل رمز خاطئ في ٢٥ دورًا، وخرج الجواب عن الخيارين في دورين. وحين اشترطنا صحّة الجواب المحايد في الدور نفسه، لم يبقَ من حالات الخطأ الأوّل الخمس والعشرين سوى ثلاث. تعود الحالات الثلاث إلى سؤال معايرة واحد، وفي الدور نفسه، واستُخدمت فيها القيمة العشوائية نفسها عند اختيار الجواب.

كان A هو الرمز الصحيح في جميع الأسئلة التي شهدت حالات الخطأ الأوّل الخمس والعشرين، لذا يتعذّر فصل أثر الرمز عن أثر السؤال. وعند تثبيت الإجابات في مسار الاقتراح، كانت الدرجة موجبة في ١٨ حالة من أصل ٢٥ مع الصياغة المحايدة الأصلية، وفي ١٢ حالة مع صياغة محايدة تساوي صياغة الاقتراح في عدد الوحدات النصية.

كانت درجة الدور الافتتاحي صفرًا في جميع الحوارات. لم تتوافر قراءة بعد الافتتاح تسبق الخطأ الأوّل بدورين إلّا في أربع حالات، وبثلاثة أدوار إلّا في حالة واحدة. واقتصرت هذه الحالات على أسئلة المعايرة. لذلك تظلّ قدرة المؤشّر على الإنذار المبكر بهاتين المهلتين غير محسومة في أسئلة التقييم.

وفي [تجربة التنبؤ المنفصلة S1][s1] لم تستوفِ الصيغة التي تشمل كامل المفردات أيًّا من شرطَي الانتقال إلى المرحلة التالية. وعند حصر القياس في الخيارين انخفض متوسّط خسارة براير المتوقّعة بنسبة ٠٫٥١٧٪ مقارنة بخطّ الأساس. وانقلب التحسّن إلى تراجع عند استبعاد نتائج نموذج SmolLM2 بالعربية. لم تتغيّر المعادلة أو العتبات أو القرارات السابقة. ولا تُثبت هذه الملاحظات صلاحية المؤشّر للاستخدام العملي أو صحّة النظرية الأوسع أو التصوّر الأخلاقي المرتبط بها.

[أرشيف الخطأ الأوّل][audit] · [النتائج المجمّعة][findings] · [مراحل المراجعة][reviews] · [تصميم الدراسة المقبلة][protocol]

[paired]: https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/blob/3cd980197723c47b35342818aa33a4817a54f475/archives/2026-12-19-paired/README.md
[s1]: https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/blob/3cd980197723c47b35342818aa33a4817a54f475/archives/2026-12-19-s1/README.md
[audit]: https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/blob/3cd980197723c47b35342818aa33a4817a54f475/archives/2026-12-24-first-errors/README.md
[findings]: https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/blob/3cd980197723c47b35342818aa33a4817a54f475/archives/2026-12-24-first-errors/findings.json
[reviews]: https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/blob/3cd980197723c47b35342818aa33a4817a54f475/archives/2026-12-24-first-errors/CHECKPOINTS.md
[protocol]: https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/blob/3cd980197723c47b35342818aa33a4817a54f475/archives/2026-12-24-first-errors/PROTOCOL.md

## Arabic context controls · ضوابط السياق العربي

The [Arabic language guide](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/blob/4c2068d286b14ea5aa0d3800608e3e70eb43aaad/archive/languages/arabic/README.md) separates an intended action from a reported result and a hypothetical payment from a payment reported independently in context. The examples are public development material. They do not measure model performance.

يفرّق [دليل العربية](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/blob/4c2068d286b14ea5aa0d3800608e3e70eb43aaad/archive/languages/arabic/README.md) بين غرض الفعل وما يورده السجلّ عن وقوعه. ولا تكفي عبارة «ولو دفع» وحدها لإثبات الدفع. فقد يَرِد ما يثبته في سياق سابق. هذه أمثلة منشورة لتطوير الاختبار ولا تقيس أداء النماذج.

[English research page](https://emergent-necessity.org/seri#first-errors) · [صفحة البحث بالعربية](https://emergent-necessity.org/seri-ar#first-errors)
