# ISO-NE settlement rules

State date: 2026-12-28. Every source below was opened that day.

These are the ISO-NE entries of the rule tables described in
[settlement-rules.md](settlement-rules.md). The table is `src/usgrid/rules/isone.yaml`, the
functions are in `src/usgrid/settlement_isone.py`, and each test in
`tests/test_usgrid_rules_isone.py` names the document and page it reproduces.

```python
from datetime import date
from usgrid.rules import rule
from usgrid.settlement_isone import isone_two_settlement

rule("isone.energy.two-settlement", on=date(2017, 2, 28)).params   # {'intervals_per_hour': 1}
rule("isone.energy.two-settlement", on=date(2017, 3, 1)).params    # {'intervals_per_hour': 12}

mw = [0] * 6 + [100] * 6                                    # off for 30 minutes, then 100 MW
lmp = [25, 27, 29, 31, 33, 35, 37, 39, 41, 43, 45, 47]      # average $36
hour = isone_two_settlement(100, 40, mw, lmp, on=date(2017, 3, 1))
hour.day_ahead, round(hour.balancing)                       # 4000, -1500; by the hour, -1800
```

## What is covered

| Rule id | Periods | Status | Published examples reproduced |
|---|---|---|---|
| `isone.energy.two-settlement` | 2003-03-01, 2017-03-01 | verified | [Settlements forum 2016][sif], [market monitor primer 2025][primer] |
| `isone.energy.metered-quantity` | 2017-03-01, 2017-08-01 | verified, except the switch to a flat profile | [Settlements forum 2016][sif] |
| `isone.ncpc.day-ahead-credit` | 2014-12-03, 2025-03-01 | verified, except the FER price | [NCPC redesign 2014][deck], [ancillary services filing 2024][dasi] |
| `isone.ncpc.real-time-commitment-credit` | 2014-12-03, 2016-02-01, 2017-03-01 | verified, except hours with a day-ahead commitment and opportunity cost credits | [NCPC redesign 2014][deck] |
| `isone.ncpc.real-time-dispatch-credit` | 2014-12-03, 2017-03-01 | verified for output at the dispatch point | [NCPC redesign 2014][deck] |
| `isone.ncpc.dispatch-lost-opportunity-cost-credit` | 2017-03-01 | verified, except reserve revenue | [Markets Committee 2016][dloc] |

Each period starts on the date shown and runs to the day before the next. All of these dates are
rule changes. Days before the first period are refused.

Most of the formulas are not in a manual. [Manual M-28 Revision 67][m28], in force since
2026-09-01, says what quantities are settled and points to [Market Rule 1][mr1] for energy and to
its [Appendix F][appf] for NCPC. Tariff sheets have no revision number, so the table's `revision`
field holds their date, for example 20261101.

ISO-NE's signs differ from PJM's file: supply is positive MW and load is negative MW. A positive
result is a credit to the participant, a negative one a charge.

### Two-settlement energy

$$
S = q^{DA} p^{DA} + \sum_{i=1}^{n} \frac{(q^{RT}_i - q^{DA})\, p^{RT}_i}{n}
$$

- $q^{DA}$: day-ahead cleared energy for the hour, MWh, the same MW in every interval.
- $q^{RT}_i$: real-time MW in interval $i$. $p^{DA}$, $p^{RT}_i$: LMP at the location, \$/MWh.
- $n$: settlement intervals per hour, 1 through 2017-02-28 and 12 from 2017-03-01.

An hourly MWh times the hourly average price is no longer the settlement. In ISO-NE's own example
([PDF p. 16][sif]) a unit makes 50 MWh in the second, dearer half of an hour that averages
\$36/MWh. By the hour that is \$1,800, by interval \$2,100.

The function refuses an hour with a missing interval. ISO-NE's preliminary real-time files can lack
whole hours (`data/research_notes/audits/lessons-2026-12-28-veriye-dokunma-2.md`), and how to fill
a gap is a choice the caller should make.

### The five-minute MW

Many meters are read by the hour, so ISO-NE shapes the reading with telemetry
([Market Rule 1][mr1], section III.3.2.1.1, PDF pp. 131-132):

$$
q_i = t_i \frac{M}{T}
$$

- $q_i$: Metered Quantity For Settlement in interval $i$, MW.
- $t_i$, $T$: five-minute telemetry and its average over the hour, MW.
- $M$: revenue quality meter reading for the hour, MWh.

If $T$ misses $M$ by more than 20% of $M$ and by more than 10 MW, the hour is flat at $M$. Load
with an hourly meter and units without telemetry are always flat. Since 2017-08-01 a participant
can send five-minute meter data, which settles as it is.

### Day-ahead NCPC credit

NCPC, Net Commitment Period Compensation, is ISO-NE's uplift. For one run of contiguous cleared
hours $H$:

$$
\text{credit} = \max\left(0,\ \sum_{h \in H} (c_h - r_h)\right)
$$

- $c_h$: offer cost of the cleared energy, a share of the start-up fee and the no-load fee, \$. From
  2025-03-01 also the offer cost of day-ahead ancillary services.
- $r_h$: cleared MWh times the day-ahead LMP, \$. From 2025-03-01 the price includes the Forecast
  Energy Requirement (FER) price, and day-ahead ancillary services revenue is added.

A fast start unit that is still below its daily limit on starts is settled hour by hour:
$\sum_h \max(0, c_h - r_h)$.

### Real-time commitment credit

This credit has two parts. With $m_i$ the revenue minus the cost of interval $i$, \$:

$$
\text{credit} = \sum_{k} \max\left(0,\ -\sum_{i \in R_k} m_i\right)
+ \max\left(0,\ \max_{j} \sum_{i \le j} m_i\right) - \sum_{i} m_i
$$

- $R_k$: the intervals of commitment period $k$ inside the minimum run time.
- The second part runs over all later intervals. It keeps the unit at the best running total it
  reached, as if it had shut down at that point.

Cost counts the lesser of metered output and the Economic Dispatch Point (EDP), the output the
unit's own offer supports at the price. If the unit changed its offer after it was committed, the
committed offer sets the cost up to the Economic Minimum Limit and the later one the cost above it
([Appendix F][appf], section III.F.1(a), PDF p. 5). Pass that combined cost as `offer`.

Three things change with the date:

- **Through 2016-01-31** a unit with a day-ahead commitment could collect both credits for the same
  commitment ([2015 market report][amr], PDF p. 22).
- **From 2016-02-01** those hours have no start-up, no-load or minimum-output cost in real time,
  unless the unit is a fast start unit.
- **From 2017-03-01** the interval is five minutes, fast start units leave their hour-by-hour
  credit, and opportunity cost credits count as revenue.

### Real-time dispatch credit

If ISO-NE dispatches a unit above its EDP, it covers the loss on those MW, interval by interval:

$$
\text{credit}_i = \frac{1}{n} \max\left(0,\ C(q^{*}_i) - C(e_i) - p_i (q_i - e_i)\right),
\qquad q^{*}_i = \min(q_i, d_i)
$$

- $C(q)$: energy offer cost at output $q$, \$/h. $p_i$: real-time LMP, \$/MWh.
- $q_i$, $e_i$, $d_i$: metered output, EDP and Desired Dispatch Point (DDP), MW.
- Below a price of zero, $q^{*}_i$ replaces $q_i$ in the revenue term.

### Dispatch lost opportunity cost credit

This one, new on 2017-03-01, pays a unit held below its EDP. With $\pi(q) = p\,q - C(q)$ in \$/h:

$$
\text{credit} = \max\left(0,\ \frac{\pi(e) + \rho_e - \max(\pi(q), \pi(d)) - \rho}{12} - O\right)
$$

- $\rho_e$: reserve revenue the unit would have had at its EDP, \$/h. $\rho$: reserve revenue it
  was paid, \$/h.
- $O$: Rapid Response Pricing Opportunity Cost credit for the same interval, \$.

## Break dates

| Date | Change | Source |
|---|---|---|
| 2003-03-01 | Manual M-28 takes effect | [M-28 Rev 67][m28], PDF p. 41 |
| 2014-12-03 | NCPC redesign with energy market offer flexibility | [Closed projects list][closed], PDF p. 10 |
| 2016-02-01 | No second NCPC credit for a day-ahead commitment, ER16-250 | [Closed projects list][closed], PDF p. 9; [2015 market report][amr], PDF p. 22 |
| 2017-03-01 | Five-minute real-time settlement, ER16-1838, and the dispatch lost opportunity cost credit, ER17-680 | [Closed projects list][closed], PDF p. 8; [filing][shs], PDF p. 2 |
| 2017-08-01 | Five-minute revenue meter data accepted, ER17-1706 | [Closed projects list][closed], PDF p. 8 |
| 2025-03-01 | Day-ahead ancillary services enter day-ahead NCPC | [Project page][dasipage]; [filing][dasi], PDF pp. 1-2 |

The closed projects list calls its dates "estimated earliest effective" dates. Where a second
source is named, it agrees. For day-ahead ancillary services the list has 2025-02-28, the tariff
date; the first operating day was 2025-03-01.

## What is not verified

- **The switch to a flat profile.** Both published hours pass the telemetry test.
- **NCPC inside the hour.** The 2014 examples are hourly. For days from 2017-03-01 the tests hold
  each hour flat over twelve intervals, which checks the formula but not uneven prices.
- **Hours with a day-ahead commitment** in the real-time commitment credit. No published example
  has one.
- **The FER price** in the day-ahead credit, and **reserve revenue** and **Rapid Response Pricing**
  in the opportunity cost credit. They are absent from every published example.
- **Output above the DDP, and negative prices**, in the dispatch credit.

Tests check these parts against the tariff's wording with our own numbers.

One published number is not used. The primer prints \$3,375 for an import of 100 MWh at \$45, which
is \$4,500, and its day-ahead total carries the error ([PDF p. 35][primer]).

Three changes have no break date, because no document we opened gives a firm one or the function
does not work them out:

- the limit on daily starts for the hour-by-hour day-ahead credit, absent in the 2015 sheets and
  present in December 2016;
- the end of regulation opportunity cost as dispatch credit revenue, after December 2016;
- the lower cost MW while a slow offered ramp rate holds the EDP up, listed for 2017-12-01
  (ER17-2569).

Not covered at all:

- who is eligible, and how ISO-NE sets the EDP and DDP;
- start-up fee cuts for late starts and trips, and revenue while ramping up;
- demand response, storage load, external transactions and virtual trades at external nodes;
- posturing, cancelled starts and the other special-case credits in section III.F.2.3;
- who pays for NCPC (section III.F.3), and congestion and loss charges as separate lines;
- the 15-minute settlement of one external interface before 2017-03-01;
- credits and close-out charges for day-ahead ancillary services, and the FER credit itself.

[sif]: https://www.iso-ne.com/static-assets/documents/2016/12/2016q4_sif_presentation.pdf
[primer]: https://www.iso-ne.com/static-assets/documents/100023/imm-markets-primer.pdf
[deck]: https://www.iso-ne.com/static-assets/documents/stlmnts/qrtly_stlmnts_mtrls/ncpc_redesign_pmts.pdf
[dasi]: https://www.iso-ne.com/static-assets/documents/100014/dasi_conforming_changes.pdf
[dasipage]: https://www.iso-ne.com/participate/support/participant-readiness-outlook/day-ahead-ancillary-services-initiative
[dloc]: https://www.iso-ne.com/static-assets/documents/2016/09/a4_presentation_ncpc_modifications_subhourly_settlement.pptx
[m28]: https://www.iso-ne.com/static-assets/documents/100039/manual_28_revision_rev67_effective_09012026.pdf
[mr1]: https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf
[appf]: https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_append_f.pdf
[closed]: https://www.iso-ne.com/static-assets/documents/100006/closed_market_design_projects.pdf
[amr]: https://www.iso-ne.com/static-assets/documents/2016/05/2015_imm_amr_final_5_25_2016.pdf
[shs]: https://www.iso-ne.com/static-assets/documents/2016/06/er16-1838-000.pdf
