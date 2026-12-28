# Settlement rule tables

State date: 2026-12-28. Every source below was opened that day.

`usgrid.rules` answers one question: which settlement formula and parameters applied on an
operating day? The tables are YAML, one file per market, in `src/usgrid/rules/`. The functions
in `src/usgrid/settlement.py` read them. Each test in `tests/test_usgrid_rules.py` names the
document and page it reproduces.

```python
from datetime import date
from usgrid.rules import rule
from usgrid.settlement import pjm_two_settlement

rule("pjm.energy.two-settlement", on=date(2018, 3, 31)).params   # {'intervals_per_hour': 1}
rule("pjm.energy.two-settlement", on=date(2018, 4, 1)).params    # {'intervals_per_hour': 12}
rule("pjm.energy.two-settlement", on=date(1999, 1, 1))           # raises NoRuleInForce

hour = pjm_two_settlement(300, 40, [325] * 12, [50] * 12, on=date(2018, 12, 20))
hour.day_ahead, hour.balancing                                   # 12000, 1250.0
```

`on` is the market's operating day. A datetime is refused, because turning one into a day needs
a time zone.

## What is covered

This page covers PJM, all from
[Manual 28](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf) and its earlier revisions.
Other markets have their own pages: [ERCOT](settlement-rules-ercot.md),
[NYISO](settlement-rules-nyiso.md) and [CAISO](settlement-rules-caiso.md).

| Rule id | Periods | Status | Published examples reproduced |
|---|---|---|---|
| `pjm.energy.two-settlement` | 2000-06-01, 2018-04-01 | verified | [PJM Market Monitor 2006](https://www.monitoringanalytics.com/reports/Presentations/2006/20060613-bowring-presentation.pdf), [PJM 2018](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mrc/20181220/20181220-item-07a-pjm-reserve-market-proposal.ashx) |
| `pjm.uplift.balancing-operating-reserve-credit` | 2015-07-22, 2018-04-01, 2022-10-01, 2026-12-01 | verified, energy terms only | [PJM 2015](https://www.pjm.com/-/media/DotCom/committees-groups/task-forces/gofstf/20150722/20150722-item-03-operating-reserves-education-presentation.ashx), [PJM 2022](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mic/2022/20220413/item-11a---operating-reserve-make-whole-credits-education.ashx), [PJM 2023](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mic/2023/20231016-special/item-04---balancing-operating-reserve-eligibility-education.pdf) |
| `pjm.uplift.day-ahead-operating-reserve-credit` | 2015-07-22, 2021-09-01 | unverified | None with a positive credit |

Each period starts on the date shown and runs to the day before the next. The 2015-07-22 dates
are not rule changes: they mark the oldest text we opened (`from_basis: earliest-source`), and
earlier days are refused.

### Two-settlement energy

$$
S = q^{DA} p^{DA} + \sum_{i=1}^{n} \frac{(q^{RT}_i - q^{DA})\, p^{RT}_i}{n}
$$

- $q^{DA}$: day-ahead cleared energy for the hour, MWh, spread evenly over its intervals.
- $q^{RT}_i$: real-time MW in interval $i$. $p^{DA}$, $p^{RT}_i$: LMP at the location, \$/MWh.
- $n$: settlement intervals per hour, 1 through 2018-03-31 and 12 from 2018-04-01.

Positive $S$ is paid to an injection and paid by a withdrawal. A cleared INC is an injection and
a cleared DEC a withdrawal, both with zero real-time MW. PJM's own charge is withdrawals minus
injections (section 3.8).

### Balancing operating reserve credit

$$
\text{credit} = \max(0,\ \text{cost} - \text{value})
$$

This is worked out once per operating segment. Cost is start-up, no-load and energy offer. Value
is day-ahead revenue, balancing revenue, any day-ahead operating reserve credit, and reserve and
reactive revenue. The table holds the full formula for each period. Two details move the result:

- **Output above what PJM wanted.** Past 110% of the desired MW, only the desired MW count as
  cost, while all actual MW still count as revenue.
- **Output below the schedule.** Revenue is counted as if the unit had made the part of its
  day-ahead schedule that PJM still wanted, unless PJM directed the reduction.

## Break dates

| Date | Market | Change | In the tables? |
|---|---|---|---|
| 2026-12-01 | PJM | Regulation splits into RegUp and RegDn, and flexible-resource lost opportunity cost changes ([Manual 28 Rev 105](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf), PDF p. 9) | Yes, as a new version of the balancing credit. Its eligibility text changed; its formula did not. Two-settlement energy is unaffected |
| 2025-12-05 | ERCOT | RTC+B in production ([ERCOT API release notes](https://developer.ercot.com/applications/pubapi/relnotes/)) | Yes. The [ERCOT rules](settlement-rules-ercot.md) start on this day and refuse earlier ones |
| 2025-12-12 | MISO | Real-time feeds in JSON only ([MISO](https://www.misoenergy.org/markets-and-operations/rtdataapis/)) | No. It changes a data format, not a settlement rule |
| 2026-05-01 | CAISO | New versions of the energy charge code guides ([CC 6011, 6460, 6470](settlement-rules-caiso.md)) | Yes, as new versions. The energy formulas did not change |
| 2026-04-01 | SPP | RTO expansion into the West ([SPP](https://www.spp.org/western-services/weis/)) | No SPP rule is encoded yet. The page confirms the date, not the `SWPW` code |

## What is not verified

- **Prices that move inside the hour.** PJM's 2018 example settles a whole hour for simplicity.
  The five-minute sum follows Manual 28, but no published example with uneven intervals was found.
- **Start-up, no-load, reserve, neutrality offset and reactive terms** in the balancing credit.
  They are zero in every published example. Tests check them against the manual's wording only.
- **The balancing credit from 2026-12-01.** It is checked with the 2023 example. The formula in
  Revision 105 is unchanged, but no newer example was found.
- **The day-ahead operating reserve credit.** Published examples only show \$0.

Not covered at all: who is eligible, how PJM sets the desired MW, the emergency-day exclusion for
offers at or above \$1,000/MWh, lost opportunity cost credits, how uplift is charged back to
deviations or load, and congestion and loss charges as separate lines.

## Adding a rule

1. Open the tariff or manual section. Note its revision, PDF pages, URL and today's date. Do not
   write a rule or a date from memory or from a search summary.
2. Add an entry to `src/usgrid/rules/<market>.yaml`; the comment at the top of `pjm.yaml` explains
   each field. A new market also goes in `MARKETS` in `src/usgrid/rules/__init__.py`.
3. Give each period its own version. When a rule changes, close the old version with
   `effective_to` and start the next one the following day. The loader rejects gaps and overlaps.
4. Look for an example the operator published. Reproduce it in a test whose docstring names the
   document, date and page, and list it under `examples`. An example dated outside the version's
   period needs `carried_over`, the reason it still applies.
5. If there is none, set `status: unverified` and say why in `status_note`.

A good next rule is PJM's scaling of telemetry to an hourly meter reading, which produces the
five-minute MW. Manual 28 section 1A.1 has the formula, and Table 1 of PJM's
[ER17-775 filing](https://www.pjm.com/pjmfiles/directory/etariff/FercDockets/2071/20170111-er17-775-000.pdf)
(PDF p. 13) works a full hour.

The YAML files ship inside the package the same way as `catalog.yaml`: the wheel includes
everything under `src/usgrid`.
