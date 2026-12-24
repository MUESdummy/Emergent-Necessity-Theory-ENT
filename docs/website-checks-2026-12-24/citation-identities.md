# Citation identity review · 24 December 2026

The [earlier network check](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/f2ad9a32491c09539bbba8de2f58c9feed353b85/docs/website-checks-2026-12-24/github-retry.json) returned 403 or 503 for 36 addresses. This review checked identifiers and indexed headings separately. The [ledger](citation-identities.json) retains every original address. It leaves the HTTP results intact.

| Evidence | Addresses | Limit |
| --- | ---: | --- |
| Crossref | 12 | Three DOIs, five registered publisher URLs and three Elsevier article identifiers matched. For the [octopus paper](https://api.crossref.org/works/10.1242/jeb.244234), volume 225, issue 19 and article jeb244234 agree. The PDF route differs from Crossref’s deposit and the exact file remains unverified. |
| Indexed PhilArchive or PhilPapers paths | 20 | Fourteen PDF heading matches and six record listings at the cited paths. Search indexing can lag changes. |
| Related archive paths only | 4 | For the ALSENT-6 PDF and the ALSENT, ENTASA and PROSVS record links, the index returned a companion path with the same key. Each exact destination remains unconfirmed. |

**Version review.** The [TCCPUY record](https://philarchive.org/rec/TCCPUY) and [indexed PDF](https://philarchive.org/archive/TCCPUY#page=1) use different headings. The [ALSENT-4 record](https://philpapers.org/rec/ALSENT-4) and [PDF](https://philarchive.org/archive/ALSENT-4#page=1) also differ, as the project guide already notes. Retain the record and document titles separately. A shared key cannot establish file equivalence or supply an independent replication.

**Interpretation.** The [Entropy article](https://api.crossref.org/works/10.3390/e21040381) concerns cardiac autonomic modulation. Its presence supports the existing bibliographic correction in EMP-020. It provides no evidence of EEG calibration. None of the 36 checks establishes full-text accessibility or validates a scientific claim.

## Reproduction

1. Verify the baseline JSON against the SHA-256 in the ledger. Select only its 403 and 503 entries. Require 36 distinct addresses and an exact set match to the two lists in the ledger.
2. For each journal article, request `https://api.crossref.org/works/{doi}`. Compare the returned DOI, title and publication year. Match the original address against the DOI, `resource.primary.URL`, `alternative-id` or volume, issue and article number, as recorded.
3. Search each archive key with the host and title. Compare the exact host and path before the page fragment. Use page one for document headings and the catalog listing for record titles. The ledger normalizes spacing and typography and records the principal heading. Compare the version suffix separately. Save later access results as a new observation.
