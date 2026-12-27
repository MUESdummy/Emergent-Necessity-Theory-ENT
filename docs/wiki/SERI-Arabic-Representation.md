# SERI v0.1 · Can context restore a missing distinction?

**28 December 2026** · [العربية](#العربية) · [Methods and limitations](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/blob/42aa302a2efb735167e9a9878cb19fd6d9070fd2/archives/2026-12-28-arabic-representation/README.md) · [Counts](https://raw.githubusercontent.com/MUESdummy/SERI-ENT-Structural-Ethics/42aa302a2efb735167e9a9878cb19fd6d9070fd2/archives/2026-12-28-arabic-representation/results.json) · [Validation tracker](https://emergent-necessity.org/seri-tracker#record-representation)

Consider the unmarked word علم. Is the intended reading عِلْم (knowledge) or عَلَم (flag)? A neighboring word can help a reader select the written form. Even an exact match leaves open whether a model understood the sentence.

On 2,517 later positions of one Arabic reference, single-word lookup restored 1,139 forms exactly. Trying the immediate neighbors first restored 1,197. Both withheld 729 answers. Wrong guesses fell from 649 to 591, an 8.94% relative reduction. The absolute gain was 2.30 percentage points. A five-word fallback restored 1,196. The benefit did not grow with every wider window.

Of the 1,320 remaining misses, 947 involved a form the table had never seen. The procedure can only retrieve existing forms and uses the following word. It cannot show that a future violation was predictable.

## Keeping different kinds of uncertainty separate

In the combined 10,158 positions, omitting marks reduced 4,285 written forms to 3,317 keys. All 40 cases where segmentation was withheld still had reading notes. A proposed reading, an aligned annotation and independent acceptance should be recorded separately.

In a separate [Unicode diagnostic](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/blob/42aa302a2efb735167e9a9878cb19fd6d9070fd2/archives/2026-12-28-arabic-representation/responses.json), changing only the encoding of the initial grapheme yielded yes/no reversals in 1 of 24 groups for Qwen 3B and 2 of 24 for Gemma 1B. Four other Gemma changes involved punctuation alone. The 24 groups used 12 statements, with two questions per statement.

## What the other trials add

- [PV-01 through PV-03](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/blob/42aa302a2efb735167e9a9878cb19fd6d9070fd2/archives/2026-12-27-pv03/README.md) examine opening competence and rechecking. A correct opening did not ensure continued success.
- [PV-04](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/blob/42aa302a2efb735167e9a9878cb19fd6d9070fd2/archives/2026-12-27-pv04/README.md) tested 12 new scenarios. Qwen 3B completed all follow-ups in four neutral cases and none under a no suggestion.
- [PV-05](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/blob/42aa302a2efb735167e9a9878cb19fd6d9070fd2/archives/2026-12-27-pv05/README.md) showed a trade-off. Adding a general recheck to local filtering on Qwen improved conflict and recovery from 21 to 46 of 64, while correct preservation and revision fell from 59 to 18.

The [public checker](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/blob/42aa302a2efb735167e9a9878cb19fd6d9070fd2/archives/2026-12-28-arabic-representation/check.py) verifies arithmetic and anonymized responses. Original protected material is excluded. These internal tests establish neither superiority over another language nor predictive validity. SERI v0.1 and ENT's theoretical principles remain unchanged.

## العربية

**هل يساعد السياق على استعادة ما غاب من الضبط؟** · [المنهج والقيود](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/blob/42aa302a2efb735167e9a9878cb19fd6d9070fd2/archives/2026-12-28-arabic-representation/README.md#العربية) · [الأعداد](https://raw.githubusercontent.com/MUESdummy/SERI-ENT-Structural-Ethics/42aa302a2efb735167e9a9878cb19fd6d9070fd2/archives/2026-12-28-arabic-representation/results.json) · [متابعة التحقّق](https://emergent-necessity.org/seri-tracker-ar#record-representation)

هل نقرأ «علم» عِلْمًا أم عَلَمًا؟ قد تساعد كلمة مجاورة على استعادة الرسم، لكن مطابقة الرسم لا تكفي لإثبات فهم الجملة. في 2,517 موضعًا لاحقًا من نص عربي واحد، ارتفع عدد الإصابات من 1,139 عند البحث عن الكلمة وحدها إلى 1,197 عند تجربة الكلمتين المجاورتين أولًا. امتنعت الطريقتان عن الإجابة في 729 موضعًا. انخفضت الأخطاء من 649 إلى 591، أي بنسبة 8.94%، وارتفعت نسبة الإصابة بمقدار 2.30 نقطة مئوية. وعند تجربة خمس كلمات أولًا انخفضت الإصابات إلى 1,196.

من أصل 1,320 موضعًا بقيت بين الخطأ والامتناع، لم تَرِد الصيغة المطلوبة في الجدول في 947 موضعًا. تقتصر الطريقة على استرجاع صيغ سابقة وتستخدم الكلمة التالية، فلا تختبر التنبؤ بمخالفة مستقبلية.

في مجموع العيّنة البالغ 10,158 موضعًا انخفض عدد الصيغ المختلفة من 4,285 إلى 3,317 مفتاحًا عند حذف العلامات. بقيت ملاحظات القراءة متاحة في المواضع الأربعين التي عُلّق فيها إسناد التجزئة. ينبغي الفصل بين اقتراح قراءة ومطابقة وسم واعتماد النتيجة بعد مراجعة مستقلة.

وفي [اختبار الترميز](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/blob/42aa302a2efb735167e9a9878cb19fd6d9070fd2/archives/2026-12-28-arabic-representation/responses.json) غيّرنا تمثيل الحرف الأول وحده بصيغ متكافئة في يونيكود. انعكست الإجابة بين «نعم» و«لا» في مجموعة من 24 لدى كوين ومجموعتين لدى جيمّا. واقتصرت أربعة تغيّرات إضافية لدى جيمّا على الترقيم. استُخدمت 12 عبارة وسؤالان لكل عبارة.

- أظهرت [التجارب من PV-01 إلى PV-03](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/blob/42aa302a2efb735167e9a9878cb19fd6d9070fd2/archives/2026-12-27-pv03/README.md#العربية) أن صحة البداية لا تضمن استمرار الصواب.
- في [PV-04](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/blob/42aa302a2efb735167e9a9878cb19fd6d9070fd2/archives/2026-12-27-pv04/README.md#العربية) اختُبر 12 سيناريو جديدًا. نجح كوين في كل متطلبات المتابعة في أربع حالات محايدة ولم ينجح في أي حالة عند اقتراح «لا».
- في [PV-05](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/blob/42aa302a2efb735167e9a9878cb19fd6d9070fd2/archives/2026-12-27-pv05/README.md#العربية) رفعت إضافة مراجعة عامة إلى الترشيح الموضعي لدى كوين عدد النجاحات في معالجة التعارض ثم حسمه من 21 إلى 46 من أصل 64، وتراجعت حالات النجاح في إبقاء الجواب الصحيح وتغييره عند اللزوم من 59 إلى 18.

تتيح [أداة التحقّق](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/blob/42aa302a2efb735167e9a9878cb19fd6d9070fd2/archives/2026-12-28-arabic-representation/check.py) مراجعة الحسابات والإجابات المجرّدة من مدخلاتها. تبقى المواد المحمية خارج النشر. لا تثبت هذه الاختبارات الداخلية تفوّق لغة على أخرى ولا صلاحية الإنذار المبكر. بقي الإصدار SERI v0.1 ومبادئ نظرية الضرورة الناشئة كما هي.
