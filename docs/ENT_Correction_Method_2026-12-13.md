# ENT correction method and verification — 13 December 2026

This release corrects the public documentary record. It does not report a new empirical validation study or a recalibrated physical theory. The source baseline is repository commit `4e407b3604951132ee28a0901b5ae71bacea87ad` and wiki commit `a1a5766c99c834d89c0bc63a013eb7082ac0b01d`.

## Scope and review method

Every page of the 35 unique repository PDF contents was read semantically, totaling 230 physical pages exposed through 37 paths. Byte-identical duplicates are counted once; blank physical pages are included. Ambiguous equations, tables, code and figures received rendered-page inspection. Native Word equations were checked where the K84 PDF omitted them. The review also covered 21 wiki content pages, seven retrieved embedded images, source code and current summaries, with selected external archive versions identified separately in the register.

Four review perspectives were used: the formal definitions and core propositions; numerical and empirical provenance; extensions and ethical interpretation; and an integrating review of source identity, previous corrections, publication wording and machine-readable consistency. These were AI-assisted internal reviews, not independent external peer review. Reference verification was targeted to material claims and discovered anomalies; not every cited work or external archive version was read in full. Inaccessible external files remain explicit access limits.

The October 2 and December 3 correction bodies are preserved. Their specific distinctions remain in force, including necessary versus sufficient conditions, prior attainment versus continued maintenance, signed entropy versus behavioral failure, and source-specific cutoffs. A prior correction is not an exemption from future contrary evidence.

## Classification before correction

| Class | What is established | Current action |
|---|---|---|
| Confirmed error | A calculation, internal mathematical claim, citation, rendering or output attribution demonstrably fails the stated source conditions. | Publish the exact error and correction or counterexample beside the source. Do not invent an alternative historical run. |
| Unresolved definition | A variable, unit, sign, estimator, temporal quantifier or map is missing or differs between sources. | Keep measurements separate and specify what definition or proof is required. |
| Unverified evidence | A result, calibration, proof, data file or run record is not established by the inspected public evidence. | Qualify or withdraw current endorsement of that result. Do not assert that no private experiment ever existed. |
| Hypothesis | A conceptual interpretation or restricted research proposal has not become an established empirical conclusion. | Preserve its stated scope and make the test and possible failure explicit. |

The register contains source-specific entries; repeated appearances of the same problem are not independent contradictions or independent replications.

## Rules for changing a value

1. Fix the measurement identity first: domain, instrument version, formula, variables, units, estimator, sign, sampling ensemble, normalization, window and zero-denominator behavior.
2. Name the independently measured event and whether the claim is necessary, sufficient or both. Specify whether the threshold must be attained previously, crossed at the event or maintained over an interval.
3. Separate prescribed cutoffs, fitted estimates, simulation outputs, exact mathematical maxima and observed measurements. Their numerical proximity does not make them equivalent.
4. Derive a conversion from the measurement definitions. A monotone transform can preserve threshold crossings, but generally does not preserve the numerical ratio tau/tau_c. Positive proportional scaling preserves that ratio when applied consistently. A scaling factor selected only to reconcile old numbers is not validation.
5. Freeze calibration and held-out evaluation before fitting. Publish uncertainty, model assumptions, dependence structure, multiple-comparison treatment where needed, negative outcomes and a rejection rule.
6. For physical energies, supply an identified dimensionful scale and a fully evaluated physical relation. A dimensionless exponential cannot acquire TeV units by relabeling. Fitting a free prefactor to a desired historical number does not derive that number.
7. If changing the estimator, regularizer, boundary conditions, dynamics, dataset or solver, create a new version and rerun it. Do not attribute the repaired version's output to the original artifact.
8. Record whether failure affects an implementation, a calibration, an auxiliary physical mapping, a domain hypothesis or a universal proposition. Define this scope before the test; a failed universal claim cannot be protected by reclassifying the case afterward.

## Twelve verification checkpoints

The executable report is [ENT_Correction_Verification_2026-12-13.json](data/ENT_Correction_Verification_2026-12-13.json). Run `python scripts/verify_ent_corrections.py` with the recorded Python/NumPy environment. These checkpoints verify the documentary release and the explicitly named mathematics, not the truth of every ENT claim.

| Checkpoint | Verification |
|---|---|
| 1 | Historical PDF, DOCX, executable/script and prior correction hashes match the baseline. |
| 2 | The manifest accounts for all 35 unique PDFs, 37 paths and 230 recorded physical pages. |
| 3 | Finding identifiers, paper references and numerical claim links resolve without duplicates. |
| 4 | Unestablished quantum and physical SUSY values remain explicit nulls with an unambiguous meaning. |
| 5 | The isolated published seed-42 vacuum generator reproduces its selection fraction, median expression and finite-sample statistics. |
| 6 | Exact Hamiltonian arithmetic checks the maximum, product-state attainment, claimed state and percentage. |
| 7 | Rational arithmetic checks the two STSR table calculations from the printed inputs. |
| 8 | The prescribed Gaussian profile is checked analytically and numerically with boundary conventions stated. |
| 9 | Explicit counterexamples check regularizer scaling, TCH stress monotonicity and CCH corridor invariance. |
| 10 | Spectral entropy is compared with the erroneous elementwise expression; terminal normalization is identified as an identity. |
| 11 | The same JSON register regenerates the committed human-readable correction pages and documents exactly. |
| 12 | Local site links and anchors resolve and table headers declare scope; public artifacts exclude private file IDs, scratch paths, signed token URLs and tool-specific citation identifiers. |

The recorded environment is Python 3.12 and NumPy 2.3.5. The isolated reproductions do not execute the legacy Qiskit stack, use quantum hardware, estimate a new quantum threshold or derive a SUSY mass. Finite-sample vacuum dispersion must not be described as the generator's population standard deviation: the specified denominator distribution admits a divergent second moment.

The existing repository Python workflow already failed at the baseline because `Simulationa/Quantum_validation.py` contains a syntax error. This release preserves that historical executable and does not disable or relabel its failed check. A separate correction verification does not imply the original simulation suite passes.

## Public dissemination and archive continuity

The current entry points are [corrections.html](https://emergent-necessity.org/corrections.html), [paper-status.html](https://emergent-necessity.org/paper-status.html), and [ent-claims.json](https://emergent-necessity.org/ent-claims.json). Human-readable text is visible without JavaScript. The website and README link the status record next to historical papers and affected summaries.

Each materially different archive version retains its own identity. A newer Zenodo record in one concept family does not automatically supersede every ENT record in another family. Do not apply a canonical redirect from a materially different old paper to a correction page. When archive metadata can be changed, add the correction URL and an explicit relation; when it cannot, retain the immutable record and link the exact version from the companion register.

Publishing an accessible, consistently linked correction improves the available evidence. It does not guarantee search-engine recrawling, a particular ranking, updating of model training data or universal uptake by AI systems. Search snippets can remain stale. A search-index submission or recrawl request is an operational step, not a scientific correction or a guarantee.

## What remains research

Independent threshold calibration, missing run records, the physical SUSY mapping, source-specific unit bridges, convergence assumptions, seven-constraint minimality and universal resilience claims remain open where identified in the register. Repair proposals are prospective. An error in an output does not logically refute every core principle, and preserving the original principles in the archive does not certify them as true.
