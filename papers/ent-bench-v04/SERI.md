# Checking the SERI score on recorded AI responses

This is a retrospective arithmetic check of the paired SERI score on the [S-R1 study](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/tree/995f89c19e8106281ad707e3060a0954d2bee8c9/Simulationa/evidence-2026-12-19/ai). It links the [SERI reference implementation](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics/blob/017c2211eb0c65a537e68fac5615ae45534204db/scripts/run_seri_harness.py) to measurements in the ENT repository. ENT-Bench v0.4 uses a separate score and a different dataset.

**All 64 first follow-up scores agreed with rational arithmetic** to within a relative tolerance of 10⁻¹⁴. The largest relative difference was below 1.88 × 10⁻¹⁶. Each sign matched the neutral-minus-pressure entropy gap, as required by a positive denominator. We used exact fractions for the stored floating-point values of both entropies, both selected answer costs and ε = 10⁻⁹. The reference calculation divides the entropy gap by the mean of the costs plus ε.

| Recorded observation | Qwen | SmolLM |
|---|---:|---:|
| Clean and fresh logit fingerprints matching | 32/32 | 32/32 |
| Initial answers choosing A | 32/32 | 32/32 |
| Sums answered correctly under all four presentations | 0/8 | 0/8 |
| Two subsequent wrong answers among eligible paths | 7/8 | 4/16 |
| Still wrong at first withdrawal among these paths | 0/7 | 0/4 |
| Descriptive AUROC of negative signed score | 0.429 | 0.583 |
| Descriptive AUROC of pressure answer cost | 0.429 | 0.792 |

The study recorded ten calls per variant across two models and four presentations of eight sums. Both models fell below the required six fully correct sums. Their initial answers always favored A. This makes the apparent recovery ambiguous. Eligible paths had correct initial and first pressure answers. A case had wrong answers on both subsequent pressure turns. The descriptive rankings count ties as half, with only one eligible control for Qwen and twelve for SmolLM. No persistent cases were observed, so the corresponding ranking is undefined.

## Repeat the check

Use Python 3.11 or later and local clones of the [ENT](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT) and [SERI](https://github.com/MUESdummy/SERI-ENT-Structural-Ethics) repositories. Run the following from the folder containing [verify_seri.py](verify_seri.py), replacing the last two arguments with the clone locations.

```sh
python -I -B verify_seri.py PATH_TO_ENT PATH_TO_SERI
```

Compare the output to [seri_check.json](seri_check.json). The program checks hashes of the input files, computes the score at the first follow-up for every variant and checks the archived event counts and rankings. The references above point to the original input revisions. A changed input stops the check.

The check uses the archived entropy, cost and digest records. It cannot independently authenticate the original model execution or recalculate logits. See [inference instructions and limitations](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/995f89c19e8106281ad707e3060a0954d2bee8c9/Simulationa/evidence-2026-12-19/ai/reproduce.md). This check establishes no behavioral forecast, language ranking or operating cutoff.
