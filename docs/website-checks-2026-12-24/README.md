# Bilingual public reference review · 24 December 2026

This review starts from [a26b26e](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/commit/a26b26ed41619ae184454f7fdb4daccd043944c9). It covers the paper register, simulation pages and numerical corrections. [External retry results](external-retries.json) record the access limitations. GitHub Actions records hosted results separately.

## Checkpoint reviews

1. **Source identity.** The Cambridge address in WEB-012 returned HTTP 404 twice. The university's [article](https://www.cam.ac.uk/research/news/the-human-brain-is-on-the-edge-of-chaos) returned HTTP 200 and identified its own canonical address. Its title and date, 23 March 2009, agree with the assessment. The date and claim stay as recorded.
2. **Correct the destination.** Both [English](../../paper-status.html#WEB-012) and [Arabic](../../paper-status-ar.html#WEB-012) now link to the article. The English renderer applies the same correction to the generated Markdown. The old address stays in the [frozen finding](../../ent-claims.json). The source register and the report from 16 December remain byte-identical to the parent.
3. **Distinguish the software versions.** The original line 58 error still appears in the [English](../../simulations.html#quantum) and [Arabic](../../simulations-ar.html#quantum) historical accounts. Each page and both views of [ENT-Q-005](../../corrections.html#ENT-Q-005) now identify the repaired code and the [offline checks](../python-repair-2026-12-24/branch-review.md). No threshold, measured value, historical verdict or evidence eligibility changed. The quantum integrity pause continues.
4. **Regenerate and challenge.** All 16 documentary checks passed twice. Both language versions retained all previous section IDs, discovery metadata and linked data. Across six disposable page copies the new check rejected both restored broken links, four invalid software links and four omissions of the integrity pause. The workflow syntax and repository-wide fatal Python lint checks passed.
5. **Review access failures.** On the first pass, 41 other destinations returned HTTP 403 and three returned HTTP 503. A second HTTPS request to each gave 36 responses of 403, three of 503 and five timeouts. These 44 destinations remain unverified from the review environment. Retain their identifiers until the corresponding publication and version can be independently matched. No alternate text was substituted for inaccessible research.

## Reproduction

From a clean checkout with Python 3.12 and NumPy 2.3.5, run the following commands. The documentary check regenerates the English pages and Markdown. The second check reads both languages offline.

```sh
python -B scripts/verify_ent_corrections.py
python -B scripts/check_public_views.py
git diff --exit-code
```

To repeat the external review, use GET requests with certificate verification enabled, follow up to five HTTPS redirects and record the final status. The retry used a six-second connection timeout and 18-second overall limit. A successful connection alone does not establish a scientific conclusion.

## خلاصة المراجعة

صُحّح رابط مقال جامعة كامبريدج في [السجلّ العربي](../../paper-status-ar.html#WEB-012) والإنجليزي، وبقي العنوان السابق محفوظًا في السجلّ التاريخي. تميّز [صفحة المحاكاة](../../simulations-ar.html#quantum) و[صفحة التصحيحات](../../corrections-ar.html#ENT-Q-005) بين الخطأ في النسخة المؤرشفة والإصلاح البرمجي اللاحق. لم تتغيّر العتبات، ولم يُجرَ اختبار على جهاز كمّي. وتعذّر التحقّق من 44 وجهة خارجية أخرى في بيئة المراجعة.

## Follow-up transport review

The [GitHub runner](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/actions/runs/51614294809) checked the same 44 addresses from a second network. Eight Zenodo destinations, including the current manuscript DOI, returned 200. Another 33 returned 403 and three returned 503. The [per-address results](github-retry.json) record transport only. Keep the source identifiers and the first two observations. A blocked request cannot determine whether the underlying text supports a claim.

The [Pages inspection](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/actions/runs/51613816839) returned no GitHub certificate for the custom domain and reported HTTPS enforcement off. All 20 tested legacy GitHub aliases sent an HTTP location on the first redirect. The project uses the direct [HTTPS site](https://emergent-necessity.org/) for readers. No DNS, certificate, custom domain or audience change was made. The hosting administrator must resolve the legacy routing separately. Verify the Location header of each alias before declaring closure. A successful deployment does not verify HTTPS enforcement.

In [run 51614294787](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/actions/runs/51614294787) the deployment step saw zero matching uploads on the first attempt and two on retry. The [revised workflow](../../.github/workflows/pages.yml) assigns each attempt its own artifact name and waits for the exact upload ID. Eight local cases exercised immediate and delayed visibility, absence, wrong ID, expiry, zero bytes, duplicate names and the wrong attempt. Only the first two were accepted. No deployment or previous artifact was deleted.
