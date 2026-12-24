# Netlify build plugin review · 24 December 2026

**Failure.** The production site was live even though the [first](https://api.netlify.com/api/v1/deploys/6b2d39de341bf2fffbc97897/plugin_runs) and [second](https://api.netlify.com/api/v1/deploys/6b2d3b41d33683438c02fff2/plugin_runs) plugin reports each recorded one failure among seven entries. The 21YunBox 1.0.7 uploader ran after publication and reported a missing integration credential. The six other entries succeeded. Those results cover the build hooks only.

**Decision.** The [publisher](https://www.npmjs.com/package/%4021yunbox/netlify-plugin-21yunbox-deploy-to-china-cdn) retired the uploader. Its last release, 1.1.1, displays a retirement notice and has no upload feature. The [development dependency](../../package.json) and [lock](../../package-lock.json) select that exact release while the old dashboard entry exists. This change leaves China delivery inactive. No credential, replacement provider, external account or new data destination was added.

**Local checks.** Both published tarballs matched their registry SHA-512 values. The 1.1.1 entry point imports no dependencies and defines only a notice handler. An isolated install with lifecycle scripts disabled matched the inspected code and showed the retirement notice with no credentials. File-based version selection is provisional until a hosted plugin report confirms the exact version. Keep the prior failure visible.

**Follow-up.** After publication, wait for all plugin runs. Check the package name, version and result as well as the deploy state. The dashboard owner can [disable](https://docs.netlify.com/extend/install-and-use/build-plugins/) the retired build plugin in the project's developer settings. Remove the local pin only after confirming that the UI entry is gone and a later deployment no longer invokes it. No China service can be inferred from a successful notice.

**حدود النتيجة.** أوقف الناشر إضافة الرفع القديمة. تعرض النسخة الأخيرة إشعارًا فقط ولا تنقل الملفات إلى الصين. يبقى التحقق من نشر الموقع مستقلًا عن نتيجة كل إضافة.

## Hosted review

The [successor](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/commit/82c5dfc36b1475640317e4bb4d142c4843fce635) reached production at 15:37:41 UTC. The first observation showed a ready deployment with plugin state `none`. A later read returned `success`. The [individual reports](https://api.netlify.com/api/v1/deploys/6b2d3c1dd2e8fdf011e4628b/plugin_runs) confirmed the same seven package names as before. All seven completed successfully, including the 1.1.1 retirement notice. The [three-deploy comparison](netlify-checks.json) preserves both earlier failures. The email, database and other build hooks do not attest to live message delivery or a database recovery test.

The [read-only check](../../scripts/check_netlify_publication.py) matches the domain, branch, production commit and deployment, then checks each package, its status and deployment association. It reads the production ID again afterwards. It accepts the retirement notice or a future removal of that entry. Unexpected inventory, the former uploader and incomplete results require review. It accepted two test inventories and rejected 12 constructed failures. The [workflow](../../.github/workflows/netlify-publication.yml) retries while deployment completes. A newer push supersedes the previous check. The public APIs may become unavailable. A failed observation needs review before attributing a cause.

```sh
python3 -B scripts/check_netlify_publication.py
python3 -B scripts/check_netlify_publication.py "$(git rev-parse HEAD)" --wait 300
```
