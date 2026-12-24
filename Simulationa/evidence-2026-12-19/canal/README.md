# Panama Canal bookings and weekly passage forecasts

**Retrospective field evidence · reanalysis of 12 December 2026 study · 19 December 2026**

A schedule published in advance helped predict weekly canal traffic in one historical period. Using the ratio of upcoming to recent booking slots reduced average absolute error by **5.46%** across 117 target weeks and **26.85%** across the 21 with complete schedules. These relative reductions use unrounded errors against the four-week mean. The schedule changed 19 forecasts, improving 12 and worsening seven. The 96 uncovered dates and two unchanged ratios produced ties.

> **Reading aid · 24 December 2026.** *Booking slots* are the ship passages the Canal Authority offers per day, announced in advance. A *target week* is a week whose traffic is being forecast. The 21 *covered weeks* are those with a complete published schedule behind them. *Mean absolute error* is the average size of the miss, in ship passages. Each forecast also gives a range. *Coverage* is how often the real figure fell inside it, and the *interval score* rewards narrow ranges and penalizes misses, so lower is better. *Retrospective* means calculated on existing records after the outcomes were known. [Glossary](https://emergent-necessity.org/glossary.html#canal).

| Forecast | Mean absolute error in passages, 117 weeks | Error, 21 covered weeks | Interval score, 112 weeks | Nominal 80% coverage |
|---|---:|---:|---:|---:|
| 13-week mean | 13.22 | 17.84 | 66.58 | 77.68% |
| Four-week mean | 11.81 | 13.38 | 56.15 | 81.25% |
| Four-week mean scaled by slots | 11.17 | 9.79 | 54.62 | 81.25% |
| ENT-inspired persistence and magnitude rule | 11.22 | 10.06 | 54.03 | 82.14% |

The ordinary slots adjustment gave the lowest point error. The ENT-inspired rule required at least four days of change in the same direction and a shift larger than recent typical variation. It improved the interval score by **1.06%** relative to the ordinary adjustment, with one additional interval covering the outcome. Lower interval scores reward narrower ranges with fewer or smaller misses. With no traffic lag, the simpler adjustment led on interval score too, 53.72 versus 55.07. The comparison depends on the data clock.

## Additional checks after seeing the data

- **Concentration.** The weeks ending 9 and 23 June 2024 supplied 61.27% of the net absolute-error reduction for slots. Removing those two targets from scoring left **2.20%** lower error over 115 weeks and **12.79%** lower error over 19 covered weeks. This was the smallest improvement among all 6,786 pairs of omissions overall and all 210 covered pairs. Traffic observations still entered subsequent estimates. The overlapping deletions measure sensitivity, with no extra independent observations.
- **Direction.** Where the upcoming daily slot average exceeded the prior 28-day average, error fell from 13.17 to 7.32 across 15 targets. Where it fell, error rose from 11.38 to 14.45 across four. The small second group warrants separate prospective testing before assuming symmetrical effects.
- **Competing explanations.** Among trailing means from one through 13 weeks, six weeks gave the best overall error at 11.62, still above 11.17. Applying Panama's schedule to Suez, the Cape or Malacca increased errors in all three comparisons. A local operating schedule is useful information in its own right. This study cannot attribute the gain to a universal ENT equation.

## Reproduction and limits

[Study design](https://github.com/MUESdummy/Necessity-App-v1.0-Tigris-Sun/blob/033c8392b8645d905f16db2f713d57119c6483c1/examples/research/constraints-2026-12-12/design.md) · [Dated forecasts](https://github.com/MUESdummy/Necessity-App-v1.0-Tigris-Sun/blob/033c8392b8645d905f16db2f713d57119c6483c1/examples/research/constraints-2026-12-12/results.json) · [PortWatch snapshot](https://github.com/MUESdummy/Necessity-App-v1.0-Tigris-Sun/blob/033c8392b8645d905f16db2f713d57119c6483c1/lib/server/shipping-publication.json) · [14 advisories and links](https://github.com/MUESdummy/Necessity-App-v1.0-Tigris-Sun/blob/033c8392b8645d905f16db2f713d57119c6483c1/examples/research/constraints-2026-12-12/notices.json) · [March effective dates](https://pancanal.com/en/panama-canal-announces-increase-in-daily-slots-at-panamax-locks/) · [April notice covering the June increase](https://pancanal.com/wp-content/uploads/2024/01/ADV12-2024-Increase-in-the-Number-of-Booking-Slots-and-Increase-in-the-Maximum-allowable-draft.28.pdf)

The Authority's dated advisories support the schedule inputs, including the June change to 32 available slots per day. Offered slots differ from realized passages. The PortWatch archive captured on 27 November 2026 may reflect later revisions. The 21 covered targets are all in 2024, with overlapping history and common shocks. We cannot infer statistical independence, a causal mechanism or prospective reliability. A new test should record notices and traffic on first receipt, retain both directions, compare against direct slot scaling and recent means, and score point and interval losses separately on another operating episode. A claim of added value for the persistence rule requires better performance than direct slot scaling on the stated endpoint.

Run `python panama.py PATH_TO_NECESSITY_CHECKOUT` with Python 3.10+ on the [pinned repository](https://github.com/MUESdummy/Necessity-App-v1.0-Tigris-Sun/tree/033c8392b8645d905f16db2f713d57119c6483c1). [The code](panama.py) checks three source hashes and reconstructs the dated estimates and summary metrics from public inputs without importing project code. Compare with [the output](panama.json). Both the project replay and this separate implementation use the same traffic and schedule records.
