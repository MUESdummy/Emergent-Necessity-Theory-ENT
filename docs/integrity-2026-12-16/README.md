# ENT scientific integrity · What the original hypotheses put at risk

**16 December 2026 · Public decision record · AI-assisted technical review**

Earlier reading · ~~[Unity v3](https://zenodo.org/records/15939045)~~ · ~~[Unity v4](https://zenodo.org/records/16409084)~~  
**[Current ENT manuscript · K84 v4.8 on Zenodo](https://doi.org/10.5281/zenodo.17517075)** · 1 November 2025

[Checked simulation results](https://emergent-necessity.org/simulations.html) · [PhilArchive and Zenodo guide](https://emergent-necessity.org/archive-guide.html) · [Numerical checks and source hashes](https://emergent-necessity.org/Simulationa/results.json)

These are separate Zenodo records. The project directs readers to K84 with its [dated corrections](https://emergent-necessity.org/corrections.html). The [prior register](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/499fb9ca4dc4a6ab699ea36a23d05e51ec12fead/ent-claims.json) and source papers remain available.

**Decision.** The quantum integrity pause is active. Historical quantum results are ineligible as empirical support for phase transitions, hardware validation, predictive skill and any cross-domain conclusion relying on that evidence. Mathematical checks, negative results and new tests remain in scope. No replacement cutoff has been adopted. Review proceeds claim by claim, with no automatic expiry.

**Mathematical review · 16 December 2026.** K84 Figure 4(c) and its caption disagree on the gravitational coupling. The cited neural implementation cannot produce the reported positive raw crossing. The [eight checks and corrections](mathematical_review.md) preserve the original equations, thresholds and test criteria.

**Reading notes · 24 December 2026.** This record predates the studies of 19 December 2026, which have their own [evidence register](https://emergent-necessity.org/Simulationa/evidence-2026-12-19/evidence.json) and [plain-language review](https://emergent-necessity.org/evidence.html). The [glossary](https://emergent-necessity.org/glossary.html) explains τ, κR, anchor, the quantum integrity pause and the finding labels (EMP-, EXT-, FORMAL-, WEB-). This update has 16 checkpoints. The correction method of 13 December lists 12. [Which count belongs to which review](https://emergent-necessity.org/glossary.html#note-check-counts) · [The two registers](https://emergent-necessity.org/glossary.html#note-registers).

## 1. What stays fixed?

K84 §2 presents a structural, testable framework. Its four hypotheses can guide the design of prospective forecasts. The original equations, cutoff values, scope and consequences of failed tests remain in the record. Changes to an instrument or a decision rule require a new study identifier. A numerical error remains an error even if the general idea later works.

The [axiom comparison](axioms.md) describes the role, test rationale and failure conditions for K84 A1–A4. The wiki uses three numbered axioms with different meanings. A prior prerequisite, a simultaneous equivalence, a condition for maintenance and a forecast of a future transition make different predictions. K84 §4.6 repeats the same inequality for opposing outcomes. That unresolved wording cannot certify a pass. The [normalization proof](axiom_tests.md) identifies when a change of scale preserves an instantaneous gate, an averaged decision or the full ratio.

A failed proxy can disqualify its own evidence. A confirmed violation of a required universal property defeats that universal assertion. Apply the explicit failure consequences of the source, including those that concern the entire model. Separately testable propositions can be evaluated on their merits. Recasting a failed assertion as a definition would prevent the promised test.

[15 cases and original source locations](falsifiers/ENT_falsification_and_prediction.md) · [Machine-readable cases](falsifiers/falsifier_matrix.json)

## 2. Why pause the quantum evidence?

The 0.2 proposal and assigned 1.5 cutoff appear on the same page of Unity. A change of publication date cannot reconcile them. The specified three-qubit objective has maximum 2. A state supported on 011 and 110 gives zero for that operator, inconsistent with 1.982 for the same state and measurement. The original run has not been recovered.

An ideal two-layer circuit passes smoothly through 1.5. Complete dephasing preserves the entire objective curve but destroys its off-diagonal coherence. At the same crossing the targeted coherence contrast is 49/64 in the ideal family and zero after dephasing. This exact control rules out unrestricted identification of that coherence from the score alone. Under independently justified positive parity the score does bound fidelity. Preserve both results.

For a new test use fresh replicas to measure later phase-sensitive contrast after a fixed intervention. Compare the 1.5 step with smooth and device-based alternatives, include dephased controls, and require public data, uncertainty and independent replication. A positive forecast would not alone establish physical criticality. Test the separate 0.2 claim on its original instrument if recoverable.

[Quantum derivations and reopening criteria](quantum/quantum_review.md) · [Source hashes](quantum/quantum_sources.json) · [Executable checks](quantum/quantum_check.py) · [Results](quantum/quantum_results.json)

## 3. What can be recovered?

Stage-1 has six tables without observed result rows in the inspected version. The underlying cohort sizes do not identify the analyzed participants. The DKT specification and STSR table lack a recovered, claim-linked run package. The STSR printed inputs yield 0.008 and 13.5 for the two disputed rows. This corrects arithmetic only. The public search cannot establish that private records never existed. A reconstruction must carry its own date and identity.

No new SUSY energy is endorsed. The reproduced expression gives 1.7198325285 without units. The two historical physical numbers, 2.18 and 1.46 TeV, remain unsupported as established predictions. Preserve the calibration requirements for neural, AI and cosmological claims independently.

[Evidence recovery and proposed tests](recover/ENT_Run_Recovery_2026-12-16.md) · [Repositories, cohorts and sources](recover/ENT_Run_Recovery_2026-12-16.json)

## 4. What can be tested independently now?

In a new diagnostic, two oscillator systems have the same candidate scalar score 2. One locks and the other slips. Among 992 nonboundary design points, 12 errors are unavoidable for any deterministic decision using only that score. The best increasing cutoff makes 80 errors. A one-sided sufficient condition survives for this specific score. Retaining detuning recovers the known mechanistic boundary. These are exact or simulated properties of this candidate and give no estimate of predictive performance on real equipment.

The next proposed study forecasts a first phase slip on held-out devices from information available before the event. A blinded measurement defines the outcome. Compare mechanics, raw components, a smooth model, a fixed threshold and its persistence rule. Set a useful gain before testing. For each required comparator, subtract the candidate's held-out Brier loss from its loss, with devices or independent batches as the statistical units. For the claim of a gain strictly greater than the target, a simultaneous lower bound above the target supports the test, an upper bound at or below the target defeats it, and overlap leaves it open. Report every regime and repeat independently. Transfer and universality require additional tests.

[Protocol and proof](falsifiers/ENT_falsification_and_prediction.md) · [Code](falsifiers/oscillator_check.py) · [All cases](falsifiers/results/oscillator_cases.csv) · [Summary](falsifiers/results/oscillator_result.json)

## Reproduce the calculations

Run from the repository root with Python 3.12, NumPy 2.3.5 and SciPy 1.17.0. Choose a fresh output directory for the oscillator run. Compare numerical quantities with the archived results allowing for floating-point variation across platforms.

    python scripts/verify_ent_corrections.py
    python docs/integrity-2026-12-16/quantum/quantum_check.py > quantum-rerun.json
    python docs/integrity-2026-12-16/falsifiers/oscillator_check.py oscillator-rerun

The [current register](../../ent-claims.json) records the pause, historical quantities, 35 unique PDFs, 145 findings (143 earlier entries and two K84 additions), 24 numerical entries and the source-specific axiom comparison. The [verification report](../data/ENT_Correction_Verification_2026-12-16.json) documents mechanical checks. This update builds on the earlier inventory with a targeted follow-up. It adds no new empirical observations, external peer review or guarantee of completeness for third-party archives.
