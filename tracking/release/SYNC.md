# SERI source synchronization · مزامنة مصادر المؤشر

[English tracker](https://emergent-necessity.org/seri-tracker#changes) · [السجل العربي](https://emergent-necessity.org/seri-tracker-ar#changes) · [Change feed](../../seri-tracker-feed.json) · [Source index](../../seri-tracker-sources.json) · [Reviewed records](../../seri-tracker-records.json)

## How to read the times and links

The existing scheduled collector checks at 00:30, 06:30, 12:30 and 18:30 in Riyadh. Jobs can start late. The countdown is calculated on the device. The feed time is the last observed change to a monitored source. A successful check with identical inputs leaves that time and the revision unchanged. Check the run log separately to confirm execution.

The two tracker pages use the same feed. An open page checks for a published update every 15 minutes while visible and when it becomes visible again. Refresh reads the website. A new reviewed register or chart dataset reloads an open tracker on the next successful check. A failed or mixed response retains the last display with a warning.

The 31 fingerprints represent 13 [specified research files](../../seri-tracker-records.json), eight sections of each SERI guide and one combined digest per guide. Their links lead to file histories or to sections of the guide. The wider index detects additions, edits and removals using Git object IDs for selected files and directories. Its links lead to pinned documents or directories, with removals linked to the last recorded copy. It keeps up to 60 recent path changes. Older snapshots remain in Git. Changes confined to this index can appear without a numbered feed revision.

The index covers the public SERI status documents, study index, dated study directories, language materials, extensions, paper and release folders, test code, schemas and selected ENT pages and SERI wiki mirrors. The exact selection is in [the builder](sync_tracker.py). A directory ID changes even if only a nested file changes. Coverage is limited to the named repositories' main branches and selected paths. External release assets, unmerged work, protected material and edits reverted between checks are outside this comparison. The paired charts use the study version named in the register. New source changes do not replace historical observations. Conclusions and additions to the reviewed register require a separate evidence review.

## قراءة السجل

تبدأ مواعيد الفحص في الرياض عند 00:30 و06:30 و12:30 و18:30. قد يتأخر التنفيذ. يعرض العدّ التنازلي الموعد التالي. ويشير وقت التغيير إلى آخر اختلاف مرصود في المصادر المتابَعة. إذا نجح الفحص ولم يظهر اختلاف، يبقى رقم المراجعة ووقتها كما هما. يمكن التحقق من التنفيذ في سجلّ التشغيل.

تقرأ الصفحتان البيانات المنشورة نفسها. تتحقق الصفحة الظاهرة من التحديث كل 15 دقيقة وعند العودة إليها. عند تعذّر التحديث أو اختلاف الإصدارات يظهر تنبيه. يتابع السجل 13 ملفًا وثمانية أقسام في كل لغة وبصمة إجمالية لكل صفحة. ويتابع الفهرس الأوسع ملفات ومجلدات إضافية تشمل الدراسات المؤرخة وأدوات الاختبار والوثائق. تفتح الروابط النسخة المرصودة، أو آخر نسخة مسجّلة عند الحذف. قد يتغيّر الفهرس من دون تغيّر رقم مراجعة البصمات. لا يشمل الفحص المواد المحمية أو الفروع الأخرى أو التعديلات التي تراجع عنها أصحابها بين فحصين.

تبقى بيانات الرسم البياني مرتبطة بنسخة الدراسة المحدّدة. ظهور تعديل في المصدر لا يكفي لإثبات نتيجة علمية. يظلّ إدراج النتائج في السجل البحثي خاضعًا لمراجعة الأدلة.

## Reproduce or diagnose

Run the following from this repository with Python 3.11 or newer and curl. The commands only read public data. The first checks the published snapshot and the second exercises offline controls.

```sh
python3 -IB tracking/release/sync_tracker.py
python3 -IB tracking/release/test_sync_tracker.py
```

The public verifier expects the latest deployment to match GitHub. A pending change, a stale deployment, a denied source read or a moving branch causes a failed check. The script has no GitHub write access. Only the linked task can initiate scheduled collection. Publication requires independent agreement on the public report, a matching base revision and a second read of both branch heads. The only automatic publication paths are the two public JSON files for changes and sources, and the corresponding digests in [tracking metadata](../edition.json). The reviewed register, historical source files and model settings are outside the writer.

If direct GitHub reads fail, the builder accepts a local folder with pins.json mapping s and e to SERI and ENT commit IDs, s.json and e.json mapping the allowed Git paths to type, mode and sha at those commits, and the corresponding input blobs under s/ and e/. Use the GitHub connector for fresh objects at the pinned revisions. Supply the folder with --cache and recheck both heads independently. Never place credentials, restricted records or private logs in that folder or in this repository.
