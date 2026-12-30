# SERI source synchronization · مزامنة مصادر المؤشر

[English tracker](https://emergent-necessity.org/seri-tracker#changes) · [السجل العربي](https://emergent-necessity.org/seri-tracker-ar#changes) · [Change feed](../../seri-tracker-feed.json) · [Source index](../../seri-tracker-sources.json) · [Reviewed records](../../seri-tracker-records.json)

## How to read the times and links

The existing scheduled collector checks at 00:30, 06:30, 12:30 and 18:30 in Riyadh. Jobs can start late. The countdown is calculated on the device. The feed time is the last observed change to a monitored source. A successful check with identical inputs leaves that time and the revision unchanged. Check the run log separately to confirm execution.

The two tracker pages use the same feed. An open page checks for a published update every five minutes while visible and when it becomes visible again. Refresh reads the website. A new reviewed register or chart dataset reloads an open tracker on the next successful check. A failed or mixed response retains the last display with a warning.

The 31 fingerprints represent 13 [specified research files](../../seri-tracker-records.json), eight sections of each SERI guide and one combined digest per guide. Their links lead to file histories or to sections of the guide. The wider index detects additions, edits and removals using Git object IDs for selected files and directories. Its links lead to pinned documents or directories, with removals linked to the last recorded copy. It keeps up to 60 recent path changes. Older snapshots remain in Git. Changes confined to this index can appear without a numbered feed revision.

The index covers the public SERI status documents, study index, dated study directories, language materials, extensions, paper and release folders, test code, schemas and selected ENT pages and SERI wiki mirrors. The exact selection is in [the builder](sync_tracker.py). A directory ID changes even if only a nested file changes. Coverage is limited to the named repositories' main branches and selected paths. External release assets, unmerged work, protected material and edits reverted between checks are outside this comparison. The paired charts use the study version named in the register. New source changes do not replace historical observations. Conclusions and additions to the reviewed register require a separate evidence review.

The [public ihkām.SLL draft](https://github.com/MUESdummy/ihkam-lang) has a separate source pin. Its first snapshot records a baseline without assigning publication dates to existing documents. Later comparisons cover the English and Arabic introductions, citation and discovery files, checksums, specification, examples, schema, visual identity, reference materials, review folder, metadata and publication checks. Only approved Git object IDs enter the index. One edit can change both a file and a parent directory. These entries describe source changes and give no additional evidence for a SERI score or linguistic claim. If a required draft source disappears, the check stops for review.

## قراءة السجل

تبدأ مواعيد الفحص في الرياض عند 00:30 و06:30 و12:30 و18:30. قد يتأخر التنفيذ. يعرض العدّ التنازلي الموعد التالي. ويشير وقت التغيير إلى آخر اختلاف مرصود في المصادر المتابَعة. إذا نجح الفحص ولم يظهر اختلاف، يبقى رقم المراجعة ووقتها كما هما. يمكن التحقق من التنفيذ في سجلّ التشغيل.

تقرأ الصفحتان البيانات المنشورة نفسها. تتحقق الصفحة الظاهرة من التحديث كل خمس دقائق وعند العودة إليها. عند تعذّر التحديث أو اختلاف الإصدارات يظهر تنبيه. يتابع السجل 13 ملفًا وثمانية أقسام في كل لغة وبصمة إجمالية لكل صفحة. ويتابع الفهرس الأوسع ملفات ومجلدات إضافية تشمل الدراسات المؤرخة وأدوات الاختبار والوثائق. تفتح الروابط النسخة المرصودة، أو آخر نسخة مسجّلة عند الحذف. قد يتغيّر الفهرس من دون تغيّر رقم مراجعة البصمات. لا يشمل الفحص المواد المحمية أو الفروع الأخرى أو التعديلات التي تراجع عنها أصحابها بين فحصين.

تبقى بيانات الرسم البياني مرتبطة بنسخة الدراسة المحدّدة. ظهور تعديل في المصدر لا يكفي لإثبات نتيجة علمية. يظلّ إدراج النتائج في السجل البحثي خاضعًا لمراجعة الأدلة.

يسجّل الفهرس نسخة مستقلة من [مسوّدة إحكام العامة](https://github.com/MUESdummy/ihkam-lang). يشكّل الرصد الأول خط أساس من دون افتراض تاريخ نشر الوثائق الموجودة. تشمل المقارنات اللاحقة التعريفين العربي والإنجليزي وملفات الاستشهاد والفهرسة وبصمات التحقّق والمواصفة والأمثلة والمخطط والهوية البصرية والمراجع ومجلّد المراجعة والبيانات الوصفية وفحوص النشر. يقتصر الرصد على معرّفات Git للمسارات المحدّدة. قد يغيّر تعديل واحد معرّف الملف ومعرّف المجلّد الذي يحتويه. لا تضيف هذه التغييرات دليلاً على درجة للمؤشر أو على صحّة ادّعاء لغوي. يتوقف الفحص للمراجعة إذا غاب مصدر إلزامي من المسوّدة.

## Reproduce or diagnose

Run the following from this repository with Python 3.11 or newer and curl. The commands only read public data. The first checks the published snapshot and the second exercises offline controls.

```sh
python3 -IB tracking/release/sync_tracker.py
python3 -IB tracking/release/test_sync_tracker.py
```

The public verifier expects the latest deployment to match GitHub. A pending change, a stale deployment, a denied source read or a moving branch causes a failed check. The script has no GitHub write access. Only the linked task can initiate scheduled collection. Publication requires independent agreement on the public report, a matching base revision and a second read of all three branch heads. The only automatic publication paths are the two public JSON files for changes and sources, and the corresponding digests and revision in [tracking metadata](../edition.json). The reviewed register, historical source files and model settings are outside the writer.

If direct GitHub reads fail, use the GitHub connector to confirm that all three repositories are public and obtain fresh, complete trees for the pinned main commits. In a local folder, map the following keys to commit IDs in `pins.json`. Each tree file maps eligible paths to `type`, `mode` and `sha` at that commit.

| Key | Public repository | Tree file | Required file contents |
| --- | --- | --- | --- |
| `s` | `MUESdummy/SERI-ENT-Structural-Ethics` | `s.json` | The 13 files in `WATCH` under `s/` |
| `e` | `MUESdummy/Emergent-Necessity-Theory-ENT` | `e.json` | The public inputs listed in `run` and tracking metadata under `e/` |
| `i` | `MUESdummy/ihkam-lang` | `i.json` | None. Supply only the selected file and directory IDs. |

Supply the folder with `--cache` and recheck all three heads independently. This option still checks the live website. Never place credentials, restricted records or private logs in that folder or in this repository.

## إعادة الفحص

يفحص الأمر الأول أعلاه توافق الموقع المنشور مع المستودعات الثلاثة، ويشغّل الثاني اختبارات محلية. عند تعذّر القراءة المباشرة من GitHub، تحقّق أولاً من أنّ المستودعات الثلاثة عامة. استخدم الجدول لإعداد مجلّد محلي للخيار `--cache`. يتطلب فحص مسوّدة إحكام معرّفات الملفات والمجلّدات المحدّدة فقط. يبقى فحص الموقع المباشر إلزاميًا. أعد التحقّق من أحدث نسخة من الفرع الرئيسي في كل مستودع قبل النشر. لا تحفظ بيانات الدخول أو السجلات الخاصة في هذا المجلّد أو في المستودع. تقتصر التحديثات الآلية على ملفّي التغييرات والمصادر ورقم المراجعة والبصمتين في بيانات التتبّع.

## Reader 13 · تجربة القارئ الثالث

The [English](../../seri-tracker.html#ihkam-reader) and [Arabic](../../seri-tracker-ar.html#ihkam-reader) panels use a separate [dated aggregate](../../seri-reader-13.json). The index now follows the public research directory and its Reader 13 subtree. Initial inclusion records coverage only. Later edits prompt a review. Keep the reviewed snapshot and its failures intact. A new score needs a dated, comparable experiment with the same outcome, inputs, controls and independently checked labels. Separate retrospective reruns and leave unavailable comparisons blank. The six-hour scan cannot add performance observations.

تستخدم اللوحتان ملفًّا مستقلًّا للمجاميع المؤرّخة. يتابع الفهرس مجلّد الأبحاث العام ومجلّد تجربة القارئ الثالث. يثبت الإدراج الأول نطاق الرصد فقط، وتستدعي التغييرات اللاحقة مراجعة الدليل. تبقى النتائج الأصلية وإخفاقاتها محفوظة. تتطلّب إضافة نقطة جديدة تجربة مؤرّخة قابلة للمقارنة، تتّفق فيها معايير النتيجة والمدخلات وأدوات المقارنة، وتخضع الأحكام لمراجعة مستقلة. تُفصل الإعادات بأثر رجعي وتُترك المقارنات الغائبة بلا تقدير. لا يضيف الفحص الدوري نقاط أداء.

## Public comparison · المقارنة العامة

With the optional GitHub check selected, a visible tab reads the public main tree listings of SERI, ENT and ihkām.SLL at most once per five minutes under normal use. It compares the objects in the current website index and reports incomplete reads and differing IDs. A changed revision can include unrelated material. A match concerns the listed objects only. No test runs or automatic score changes follow. Three GitHub requests per interval use the browser’s unauthenticated quota, which may be shared across tabs and networks. The standard six-hour collector is unchanged.

عند اختيار الفحص يظهر تطابق المعرّفات المتابَعة أو اختلافها أو تعذّر القراءة. يقرأ المتصفّح قوائم ملفات الفروع الرئيسية العامة الثلاثة كل خمس دقائق تقريبًا ما دامت الصفحة ظاهرة. قد يخصّ تغيّر الإصدار ملفات خارج نطاق الفهرس. تستهلك الطلبات الثلاثة جزءًا من الحصّة المشتركة للاتصال بلا تسجيل دخول. لا تتغيّر الدرجات ولا مواعيد الجمع كل ست ساعات.

## Study 18 · الدراسة 18

The public index also watches both homepages, the Study 18 public directory and local counts, the chart stylesheet, the automatic refresh script and the opt-in verifier. That verifier checks the Study 18 count file across all three public repositories. Only a reviewed publication changes the chart. A browser refresh cannot collect new trials. Study 13 and Study 18 use different panels.

يتابع الفهرس صفحتَي البداية ومجلّد الدراسة 18 العام وملفّ الأعداد وتنسيق الرسم وبرنامجَي التحديث والتحقّق. يقارن الفحص الاختياري ملفّ الأعداد في المستودعات العامة الثلاثة. يتغيّر الرسم عند نشر مراجعة جديدة، ولا ينشئ تحديث الصفحة تجارب جديدة. تختلف عيّنتا الدراستين 13 و18.
