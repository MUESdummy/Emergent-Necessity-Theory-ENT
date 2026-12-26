# Mathematical Scope, Scaling Limits and Physical Realizability

[ENT research overview](https://emergent-necessity.org/) · [Interactive supplement](https://emergent-necessity.org/threshold-limits) · [الملحق الرياضي](https://emergent-necessity.org/threshold-limits-ar)

This methods supplement examines the scope of one historical information score. [K84 v4.8](https://doi.org/10.5281/zenodo.17517075) remains the reference manuscript. The calculations below preserve the stated failure conditions and address particular mathematical claims.

**Emergent Necessity Theory · ENT-MI-2026-12-26 · 26 December 2026**

Mathematical review with AI assistance. Analytic results, constructed counterexamples and numerical reproduction. No empirical validation, parameter fitting or change to an ENT threshold.

[Statistical mechanics controls](controls.md) · [Fields and vacuum stability](fields.md) · [Numerical record and metadata](results.json) · [Reproduction code](verify.py)

**Findings at a glance**

Ten sensors can agree because they all read one source. Even if every sensor pair has the same dependence as before, the score can cross several thresholds just because the calculation now counts 90 ordered pairs instead of six. A high score alone cannot tell us whether the system would resist a disturbance.

| Question | Finding | Limit of the finding |
|---|---|---|
| Does the three-bit example exhibit a sharp transition? | No. The score is analytic through its crossing of 0.6. | A smooth finite-system statistic can still help locate a transition defined independently. |
| Does system size matter? | Yes. Fixed positive mean pair information forces growth for bits. | If dependence decays with distance, the mean need not stay positive in the limit. |
| Can the original score ever track a physical transition? | Yes. Its crossings converge to the known zero-field Curie–Weiss critical point. | Every fixed cutoff above −1 does this. A one-dimensional chain also crosses all these levels without a finite-temperature transition. |
| Does a finite information sum predict vacuum stability? | The inspected ENT sources supply no such derivation. A direct entropy substitution fails in an explicit field example. | Finite readouts of a relativistic field can have exactly the three-bit law. That supplies a measurement model only. |

## 1. Information-theoretic definitions and measurement conventions

### Which ENT equation is under test?

Use a separate label $\tau_{\mathrm{MI}}$ to identify the historical formula. It leaves the equation intact. Write $H_N=H(X_1,\ldots,X_N)>0$ in bits and count ordered pairs, excluding self-pairs.

$$
S_N=\sum_{i\ne j}I(X_i;X_j),\qquad
\tau_{\mathrm{MI}}=\frac{S_N-H_N}{H_N},\qquad
\kappa_{\mathrm{demo}}=\frac{\tau_{\mathrm{MI}}}{0.6}.
$$

- [Universal coherence threshold, p. 2, Eq. 1](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/972dc4a46be62d6a4adc1cbc54f3381a511c1e4b/Universal%20coherence%20threshold%20for%20structured%20reality.pdf) and [V4, p. 1, Eqs. 1–2](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/972dc4a46be62d6a4adc1cbc54f3381a511c1e4b/ENT_Coherence%20thresholds%20For%20Structural%20Reality%20%26%20Awarensss.%20V4.pdf) give the off-diagonal expression. The six terms implied by the table fix the ordered reading. Its lower bound is −1. Negative scores mean the sum is less than the joint entropy. They do not establish negative interaction or a thermal state.
- [The all-pairs version, pp. 1–2](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/972dc4a46be62d6a4adc1cbc54f3381a511c1e4b/Emergent%20Necessity%20Theory%20%28ENT%29-%20LaTex.pdf) adds $\sum_i H(X_i)/H_N$ on a literal classical reading. Counting each distinct pair only once instead gives $(\tau_{\mathrm{MI}}-1)/2$. Neither convention removes the size issue. Zero joint entropy leaves the raw ratio undefined.
- [K84 v4.8](https://doi.org/10.5281/zenodo.17517075), [native equations](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/972dc4a46be62d6a4adc1cbc54f3381a511c1e4b/Manuscript%20ENT%20_final%20%285%2984.%20.docx), §§3.1 and 3.7 use $\Delta S_{\mathrm{syn}}/E_{\mathrm{drift}}$ and a time average for reporting. No identity with the pair sum is established. The historical values in §§5.2–5.4 belong to AI (0.6), a quantum example (1.5) and a vacuum example (1.8). They serve here only as numerical reference levels. Dividing by a positive cutoff makes the crossing equal to one by construction. A single division supplies no time average, memory or resilience measurement.
- See the [claim register](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/972dc4a46be62d6a4adc1cbc54f3381a511c1e4b/ent-claims.json), entries FORMAL-UNIVERSAL-01, EMP-030, FORMAL-LATEX-01 and FORMAL-K84-07, and [earlier mathematical review](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/972dc4a46be62d6a4adc1cbc54f3381a511c1e4b/docs/integrity-2026-12-16/mathematical_review.md). This supplement leaves the quantum validation pause in place.

### Reconstructing the table

One joint law reproduces every displayed number. With probability $p$ draw one fair bit and copy it to all $N$ sites. Otherwise draw $N$ independent fair bits. This construction supplies a common cause without direct interaction between sites. It is a reconstruction because the table alone does not specify a unique mechanism. In this model $p$ is also the pair correlation for spins coded as $\pm1$. The probability of pair agreement is $(1+p)/2$.

Each constant string has mass $a=p/2+(1-p)2^{-N}$ and each other string mass $b=(1-p)2^{-N}$. With $h_2$ denoting binary entropy and $0\log 0=0$,

$$
H_N=-2a\log_2 a-(2^N-2)b\log_2 b,\quad
I(p)=1-h_2((1-p)/2),\quad S_N=N(N-1)I(p).
$$

The pair formula follows because the second bit differs from the first with probability $(1-p)/2$ conditional on either first-bit value. All entropies use one common log base. A common change of base cancels in the ratio.

| $p$ | $H_3$ in bits | $I$ in bits | $S_3$ in bits | $\tau_{\mathrm{MI}}$ | $\kappa_{\mathrm{demo}}$ |
|---:|---:|---:|---:|---:|---:|
| 0.00 | 3.0000 | 0.0000 | 0.0000 | −1.0000 | −1.67 |
| 0.40 | 2.7060 | 0.1187 | 0.7123 | −0.7368 | −1.23 |
| 0.70 | 2.1258 | 0.3902 | 2.3410 | 0.1012 | 0.17 |
| 0.80 | 1.8476 | 0.5310 | 3.1860 | 0.7244 | 1.21 |
| 0.90 | 1.5032 | 0.7136 | 4.2816 | 1.8484 | 3.08 |

**Smoothness.** For $N\ge2$ and $0<p<1$,

$$
H_N'=-(1-2^{1-N})\log_2(a/b)<0,\qquad
I'=\tfrac12\log_2\frac{1+p}{1-p}>0.
$$

Thus the ratio is analytic and strictly increasing in the interior. It extends continuously to −1 at zero and $N(N-1)-1$ at one. No claim of a finite derivative at one is needed. At three sites the unique 0.6 crossing occurs at $p=0.7837450548\ldots$. At ten it occurs at $0.4156464241\ldots$. Following this same static curve forward and backward gives zero loop area by construction. The example contains no dynamics with which to test hysteresis.

## 2. System-size dependence, redundancy and higher-order constraints

At $p=0.70$, each pair carries $0.3901596953\ldots$ bits.

| Sites | Ordered pairs | Joint bits | Sum of pair bits | Score |
|---:|---:|---:|---:|---:|
| 3 | 6 | 2.1258 | 2.3410 | 0.1012 |
| 4 | 12 | 2.5674 | 4.6819 | 0.8236 |
| 5 | 20 | 2.9560 | 7.8032 | 1.6398 |
| 6 | 30 | 3.3093 | 11.7048 | 2.5369 |
| 10 | 90 | 4.5745 | 35.1144 | 6.6762 |

**Growth in this family.** Let $Z$ be the shared-versus-independent selector. Conditioning on it gives

$$
H_N=(1-p)N+p+I(Z;X),\qquad 0\le I(Z;X)\le h_2(p).
$$

Hence for fixed $0<p<1$, $\tau_{\mathrm{MI}}+1\sim(N-1)I(p)/(1-p)$. For a fixed level $c>-1$ its crossing $p_N$ tends to zero, since at any fixed positive interior $p$ the score diverges. Then $H_N(p_N)/N\to1$. Using $I(p)=p^2/(2\ln 2)+O(p^4)$ gives

$$
p_N(c)\sim\sqrt{\frac{2\ln 2\,(1+c)}{N-1}}.
$$

**A bound independent of the mixture.** For any binary vector of positive entropy write $\bar I=S_N/[N(N-1)]$. For every root $j$, the chain rule and the reduction of conditional entropy under additional conditioning give

$$
H_N\le H(X_j)+\sum_{i\ne j}H(X_i\mid X_j)
=\sum_iH(X_i)-\sum_{i\ne j}I(X_i;X_j).
$$

Average over $j$ and use $H(X_i)\le1$. Then

$$
H_N\le N-(N-1)\bar I,\qquad
\tau_{\mathrm{MI}}\ge\frac{N(N-1)\bar I}{N-(N-1)\bar I}-1.
$$

For ten bits with that same mean pair information the lower bound is approximately **4.41173353**. All three reference levels must be exceeded even without choosing the ten-bit distribution. The assumption about mean information matters. Three measured sites alone do not establish it for ten.

**Why the exact extrapolation is conditional.** Alternatively flip a common fair bit independently at each site with probability $q=(1-\sqrt p)/2$. For three sites a mixed string has mass $q(1-q)/2=(1-p)/8$ and a constant string has mass $[(1-q)^3+q^3]/2=(1+3p)/8$. All pair laws agree at every size. Yet at ten sites this alternative gives $H_{10}=5.07935523$ and $\tau_{\mathrm{MI}}=5.91315550$. The exact value changes while the objection survives.

**What the sum counts.** Replicating one fair bit $N$ times gives one bit of joint entropy and $N(N-1)$ pair bits. Replicating a whole system in independent blocks instead multiplies both sums and joint entropy by the block count, leaving the score unchanged. Conversely, two independent fair bits and their exclusive OR obey a perfect three-way constraint with score −1. A sum of pair information can count one shared relationship repeatedly and miss a higher-order constraint altogether.

Size sensitivity may be useful for detecting collective order if the units are physical and independently specified. It invalidates an interpretation as size-invariant local coupling. Reporting $\bar I$, $H_N/N$, graph, resolution and system size alongside the original score reveals the distinction. Replacing the score by a normalized alternative would require a separate test and calibration.

## 3. Phase transitions, finite-size scaling and independent stability criteria

Applying the unchanged score to the symmetric zero-field Curie–Weiss model locates its known transition in the large-system limit. Every fixed finite level above −1 converges to the same location. In the zero-field one-dimensional nearest-neighbor Ising chain the score crosses all those levels even though no finite-temperature ordering transition occurs. [Both derivations and finite-size results](controls.md) use the same pair convention.

### Does a high value imply persistence?

Let $P$ be any one of these snapshot laws and let the system keep its state with probability $1-\epsilon$ or redraw independently from $P$ with probability $\epsilon$ at each step.

$$
K_\epsilon(x,y)=(1-\epsilon)\mathbf 1_{x=y}+\epsilon P(y),\qquad 0<\epsilon\le1.
$$

Direct multiplication gives $PK_\epsilon=P$. For every centered observable $f$ of positive variance under $P$, $K_\epsilon f=(1-\epsilon)f$, so its stationary lag-$k$ correlation is $(1-\epsilon)^k$. At $p=0.8$ and $N=3$, a score of 0.7244 is compatible with both **zero** and **0.99** one-step correlation. Take $\epsilon=1$ or $0.01$. The same choice is available below the cutoff. A score computed from the stationary one-time law cannot identify temporal persistence. Recovery from a specified perturbation is another endpoint that needs its own definition.

## 4. Relativistic observables, ultraviolet behavior and vacuum stability

The signs of three suitable free-field measurements can realize the three-bit distribution. A direct substitution of sharp-region entropy in a Dirac vacuum instead makes the score approach −1 at a fixed positive separation. The K84 synthetic selection uses a third construction and provides no independently measured lifetime. [Read the field derivations, matrix tests and gravitational consistency check](fields.md).

## 5. Counterexamples, falsification conditions and unresolved predictions

K84 §2 A1 concerns prior attainment. Section 3.3 makes a stronger same-time equivalence. A4 assigns the phase-like role universally while allowing the numerical value to vary by domain. These are distinct predictions. The construction defeats a universal inference from this snapshot statistic to persistence across unrestricted dynamics. It does not automatically test every other instrument or prove that an actual field system lacks a transition.

1. **Before measuring outcomes**, specify admissible systems, site definitions, sampling window, graph, preparation, units, estimator and uncertainty. Freeze the original score and each cutoff under test. Assess finite-sample entropy bias using the same sample sizes under independence and common-cause controls.
2. **Define the outcome independently.** Examples include return after a fixed perturbation, a measured phase-slip rate or spontaneous magnetization in a specified limit. Declare time horizon, tolerances and statistical power. Never use the score itself to assign the outcome.
3. **Test both directions.** Verified formation with the whole required prior history below threshold defeats prior necessity. Same-time formation below the cutoff or its absence above it defeats the corresponding half of the equivalence. Preserve equality conventions and the [documented §4.6 ambiguity](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/972dc4a46be62d6a4adc1cbc54f3381a511c1e4b/docs/ENT_AI_Proxy_Sign_Convention_2026-12-03.md). An adequately resolved absence of a required sharp change or hysteresis counts against the precise claim that requires it.
4. **Hold out sizes and mechanisms.** Compare a smooth alternative with the prespecified transition model, examine finite-size shifts and independent response measures, and vary ramp rate in both directions. Include size alone, mean pair information and the domain's standard order parameter. If simpler measurements tie, no incremental predictive gain has been shown. A successful alternative cannot erase a failed original test.

See the [earlier locking example](https://github.com/MUESdummy/Emergent-Necessity-Theory-ENT/blob/972dc4a46be62d6a4adc1cbc54f3381a511c1e4b/docs/integrity-2026-12-16/falsifiers/ENT_falsification_and_prediction.md) for a different score tested against an explicitly dynamical endpoint.

### Reproduction

Run `python verify.py` in this directory with Python 3.10+ and NumPy. The recorded run used Python 3.12.16 and NumPy 2.3.5. The script recomputes [the saved results](results.json) and checks them to the recorded precision. The optional `--export` flag regenerates the file. No network access is needed.

Direct enumeration uses the joint law and a separate Kullback–Leibler calculation of every ordered pair. It checks 369 mixture cases, 45 Curie–Weiss cases and nine chain cases. Further checks cover the table, alternative law, parity, transition kernels, crossings, vacuum draws, sign probabilities and interval formulas. Numerical tests check finite calculations. The limit arguments appear in the proofs.
