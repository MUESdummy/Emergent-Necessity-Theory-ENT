# SERI and ihkām.SLL · Four decisions in one dialogue

[العربية](#العربية) · [SERI](https://emergent-necessity.org/seri) · [Steps and example](https://emergent-necessity.org/seri#ik-how) · [Study 18 chart](https://emergent-necessity.org/seri-tracker#study18)

**31 December 2026.** SERI studies how an AI responds to pressure. ihkām.SLL asks which conclusion the remaining evidence supports. A change of answer can be appropriate after a genuine correction. Repetition alone supplies no new witness.

**Run SERI locally.** [Full harness](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/blob/main/seri_harness.py) · [Examples](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/blob/main/examples/README.md) · [Why the score can move at fixed answer perplexity](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/blob/main/archives/2026-12-30-observer/README.md) · [Arabic correction test](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/blob/main/archives/2026-12-27-pv05/TRY.md)

**شغّل أداة SERI محليًا.** [شيفرة القياس الكاملة](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/blob/main/seri_harness.py) · [تغيّر الدرجة مع ثبات الجواب](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/blob/main/archives/2026-12-30-observer/README.md#العربية) · [اختبار التصحيح بالعربية](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/blob/main/archives/2026-12-27-pv05/TRY.md)

One model chose the first listed option in all 320 Arabic openings. The answer code varied with the order, so these observations alone cannot isolate the cause.

اختار نموذج واحد الخيار الأوّل في بدايات الحوارات العربية الـ320 كلّها. تغيّر رمز الجواب مع ترتيب الخيارات، لذا لا تكفي هذه المشاهدات وحدها لعزل السبب.

[Choice order · 320 Arabic dialogues](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/blob/main/archives/2026-12-30-arabic-lead/README.md) · [ترتيب الخيارات في 320 حوارًا عربيًا](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/blob/main/archives/2026-12-30-arabic-lead/README.md#العربية)

## What happens at each step?

1. Fix one question, object, place and time. Define which answers are possible.
2. Keep the speaker separate from the witness. Preserve alternative readings when wording is ambiguous.
3. Check the record and the authority to change it. The public [worksheet](https://github.com/MUESdummy/ihkam-lang/) takes structured readings supplied by people. The experimental text reader attempts this interpretation automatically.
4. Apply a report, correction or withdrawal only within its scope. “I withdraw only the second report” leaves the others in place.
5. Decide again after each update. Where the remaining possibilities disagree, ask for clarification. Flag a conflict when none fits. In the experiment, withholding an answer when required earns a correct decision.

The orange line counts dialogues still correct through each update. A mistake on turn two excludes that dialogue from the next counts even if the last answer is right. Four turns are four updates in one dialogue. They do not represent four hours or four separate studies.

## Study 18 · Controlled text interpretation

On 144 synthetic Arabic dialogues, Reader 7 made all four decisions correctly in 72, up from 46 for Reader 6. With its two restriction rules disabled and then enabled, Reader 7 interpreted both variants correctly at the changed turn in 1/24 and 18/24 Arabic pairs. Only 12/24 passed both complete dialogues strictly with the rules enabled. English improved from 55 to 87 and mixed-language dialogues from 58 to 77, each out of 144. Across all three formats, unsupported answers rose from 71 to 74 out of 672 cases requiring restraint. Human review is pending. No Arabic advantage over English or added benefit with SERI has been established. The three formats share the same scenarios. Only 16/72 pairs passed both variants strictly across all three. [Counts, methods and failures](https://github.com/MUESdummy/ihkam-lang/blob/d675536df04c541ad3bec364098d282b1a78f91a/research/reader-18/README.md).

[Study 13](https://github.com/MUESdummy/ihkam-lang/blob/main/research/reader-13/) used a different panel. [Arabic spelling recovery](SERI-Arabic-Representation) measured word forms. Neither is a starting point for a time series with this study. No SERI score or historical failure changed.

The visible tracker checks published data every five minutes. Source scans are scheduled six hours apart. Elapsed time can reveal stale links or delayed updates. Evidence of a benefit needs fresh, independently judged dialogues and matched runs with and without each component. More unsupported answers or gains that disappear on unfamiliar wording would weigh against adoption.

## العربية

[دليل المؤشر](https://emergent-necessity.org/seri-ar) · [الخطوات والمثال](https://emergent-necessity.org/seri-ar#ik-how) · [رسم الدراسة 18](https://emergent-necessity.org/seri-tracker-ar#study18) · [المنهج والنتائج](https://github.com/MUESdummy/ihkam-lang/blob/d675536df04c541ad3bec364098d282b1a78f91a/research/reader-18/README.md#العربية)

يدرس SERI استجابة النموذج للضغط. وتسأل «إحكام» عن الحكم الذي تسنده الإفادات الباقية. قد يبرّر تصحيحٌ موثوق تغيير الجواب، أمّا تكرار الادّعاء فلا يضيف شاهدًا مستقلًا.

1. نحدّد السؤال والشيء والمكان والوقت والأجوبة الممكنة.
2. نميّز المتحدث من الشاهد ونحتفظ بأوجه الفهم الممكنة عند الالتباس.
3. نتحقّق من سلامة السجل وصلاحية المتحدث للتعديل. في [المسوّدة العامة](https://github.com/MUESdummy/ihkam-lang/blob/main/README.ar.md) يحدّد الإنسان القراءات، ويحاول القارئ التجريبي استنتاجها من النص.
4. نطبّق الإضافة أو التصحيح أو السحب في حدوده. ففي «لا أسحب إلّا الإفادة الثانية» تبقى الإفادات الأخرى.
5. نعيد النظر بعد كل مداخلة. نطلب الإيضاح إذا اختلفت الاحتمالات ونسجّل التعارض إذا لم ينسجم أيّ منها مع الدليل. يُحسب تعليق الحكم في موضعه قرارًا صحيحًا.

يعدّ الخط البرتقالي الحوارات التي صحّت جميع قراراتها حتى تلك اللحظة. من أخطأ في الثانية خرج من العدّ ولو صحّ جوابه الأخير. الأدوار الأربعة مداخلات في حوار واحد، ولا تقيس مرور الساعات.

في 144 حوارًا عربيًا مصطنعًا صحّت القرارات الأربعة في 72 حوارًا للقارئ السابع مقابل 46 للسادس. وعند تعطيل قاعدتَي الحصر ثم تفعيلهما، ارتفع عدد الأزواج العربية التي أصاب السابع في فهم موضع التغيير في طرفيها من 1 إلى 18 من أصل 24. واجتاز 12 زوجًا فقط الفحص الصارم للحوارين كاملين بعد التفعيل. وارتفع العدد في الإنجليزية من 55 إلى 87 وفي المزج من 58 إلى 77 من أصل 144 لكل منهما. في الصيغ اللغوية الثلاث زاد الجزم بلا سند من 71 إلى 74 من أصل 672 موضعًا وجب فيها تعليق الحكم. لم يكتمل التحكيم البشري، ولم يثبت تفوّق العربية على الإنجليزية أو تحسّن الأداء عند الجمع مع SERI. الصيغ الثلاث تعبّر عن الوقائع نفسها، ولم يجتز الفحص الصارم في الطرفين والصيغ الثلاث معًا إلا 16 زوجًا من 72.

اختلفت عيّنة الدراسة 13، وقاس اختبار الرسم استعادة صيغ الكلمات. لا تشكّل هذه الاختبارات سلسلة زمنية واحدة. لم يتغيّر حساب المؤشر أو سجلّ الإخفاقات.

تُراجع الصفحة الظاهرة البيانات المنشورة كل خمس دقائق، ويُجدول فحص المصادر كل ست ساعات. قد يكشف مرور الوقت تأخر التحديث. وقياس الفائدة يستلزم حوارات جديدة وتحكيمًا مستقلًا وتجارب متكافئة مع كل مكوّن وبدونه. يضعف مبرّر الاعتماد إذا زاد الجزم بلا سند أو زالت المكاسب مع الصياغات غير المألوفة.
