# SPP settlement rules

State date: 2026-12-28. Every source below was opened that day. Page numbers are PDF pages.

Five SPP rules are in `src/usgrid/rules/spp.yaml`: day-ahead and real-time asset energy, the
hourly meter profile that feeds real-time energy, and the two make whole payments. The functions
are in `src/usgrid/settlement_spp.py` and the published examples in
`tests/test_usgrid_rules_spp.py`. [settlement-rules.md](settlement-rules.md) explains the table
itself and how to add a rule.

```python
from datetime import date
from usgrid.settlement_spp import spp_day_ahead_asset_energy, spp_real_time_asset_energy

day = date(2026, 12, 1)
spp_day_ahead_asset_energy(50, 90, on=day)          # 4500, a load pays
spp_day_ahead_asset_energy(25, -500, on=day)        # -12500, a Resource is paid
spp_real_time_asset_energy(55, 350, 335, on=day)    # 68.75, one five-minute interval
```

**Signs are SPP's own.** A positive amount is a charge and a negative one a payment. Load is
positive, Resource output negative ([Calculation Guide 3.1](https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip),
section 2.1, pp. 11-12). The `pjm_*` functions do the opposite. The make whole functions refuse
positive output.

## What is covered

| Rule id | Periods | Status | Published examples reproduced |
|---|---|---|---|
| `spp.energy.day-ahead-asset` | 2014-03-01, 2026-04-01 | verified | [Protocols 11.1](https://www.spp.org/documents/17960/integrated%20marketplace%20protocols%2011%201.pdf), Appendix F, pp. 612-614 |
| `spp.energy.real-time-asset` | 2014-03-01, 2026-04-01 | verified | Protocols 11.1, Appendix F, pp. 617, 620-621 |
| `spp.energy.hourly-meter-profile` | 2014-03-01, 2026-04-01 | verified | Calculation Guide 3.1, Exhibit 2-3, p. 293; [Protocols 116](https://www.spp.org/Documents/75791/Integrated%20Marketplace%20Protocols%20116.zip), Exhibit 4-23, p. 507 |
| `spp.uplift.day-ahead-make-whole` | 2026-01-23, 2026-04-01 | verified, core terms only | Protocols 11.1, Appendix F, pp. 660-662; [Protocols 23](https://www.spp.org/documents/23693/integrated%20marketplace%20protocols%2023.pdf), pp. 271-272 |
| `spp.uplift.ruc-make-whole` | 2026-01-23, 2026-04-01 | verified, core terms only | Protocols 11.1, Appendix F, pp. 663-664, 666-667, 670-673; Protocols 23, p. 386 |

Each period starts on the date shown and runs to the day before the next. 2026-01-23 is not a rule
change. It is the date of the oldest make whole text compared line by line with today's
(`from_basis: earliest-source`), and earlier days are refused.

### Where SPP keeps the formulas

The current [Protocols, edition 121](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip)
(2026-11-03), hold no settlement formulas. They moved to the Settlements Calculation Guide with the
RTO expansion. The last edition of the Protocols that has them is 116 (2026-01-23). The Guide
details the charge types of tariff Attachment AE, sections 8.5 to 8.12, and says it is for
information only (p. 10). The tariff itself was not opened for this page.

### Asset energy

$$
A^{DA} = p^{DA} \Big(q^{DA} - \sum_t b^{DA}_t\Big), \qquad
A^{RT}_i = \frac{p^{RT}_i \Big(q^{RT}_i - q^{DA} - \sum_t b^{RT}_t\Big)}{12}
$$

- $q^{DA}$: cleared MWh for the hour. $q^{RT}_i$: billable meter in five-minute interval $i$, MW.
- $b_t$: Bilateral Settlement Schedules for Energy, positive for the buyer, negative for the seller.
- $p^{DA}$, $p^{RT}_i$: LMP at the Settlement Location, \$/MWh.

SPP settles each interval by itself, so an hourly average gives the wrong amount whenever price and
deviation move together. One of the tests shows it: \$720 by interval, \$420 by hourly average.

### Hourly meter profile

A participant that submits one reading $M$ per hour still settles in five-minute intervals. SPP
keeps the shape of its State Estimator values $e_i$ and spreads the gap by their absolute size:

$$
m_i = e_i + \Big(M - \frac{\sum_j e_j}{12}\Big) \frac{|e_i|}{\sum_j |e_j|} \cdot 12
$$

If every $e_i$ is zero, each interval takes one twelfth of the gap.

### Make whole payments

$$
A = -\max\Big(0,\ C + \sum_k (\text{cost}_k + \text{revenue}_k)\Big)
$$

The sum runs over the eligible hours (day-ahead) or five-minute intervals (RUC) of one eligibility
period. Revenue is negative. $C$ is the commitment cost: start-up and transition, less what the
Resource would have spent on its own commitment.

- **A period never crosses midnight.** A commitment that does has one period per Operating Day, and
  profit in one does not offset a loss in the other. SPP runs on Central Prevailing Time (Protocols
  121, p. 52), so the functions refuse more than 23 hours on the spring clock change, 25 on the
  autumn one and 24 on any other day.
- **Start-up is split over the minimum run time.** Day-ahead rounds it up to an hour, RUC down to
  an interval, and both stop at 24 hours. What does not fit goes to the adjacent period that
  follows (Guide, pp. 99-100 and 349-350).
- **RUC counts only what is above the day-ahead position**, in cost and in revenue.
- **RUC subtracts disallowed cost** for uninstructed deviation, Manual control mode or a raised
  minimum limit. The function takes the amount as an input.

## Break dates

| Date | Change | Source |
|---|---|---|
| 2014-03-01 | Integrated Marketplace opens | Protocols 23, revision history, p. 4 |
| 2026-04-01 | RTO expansion: every charge is worked out per SPP Balancing Authority Area, and the formulas move to the Guide | Guide 3.1, revision history, p. 816; Protocols 121, p. 527 |

On 2026-04-01 only the area index was added to these five rules. The arithmetic at one location is
the same on both sides, and a test checks that the parameters are too.

## What is not verified

- **The worked settlements are from 2012.** Appendix F was written before the market opened. In
  February 2014 SPP said its staff would revise the examples to match revised calculations
  (Protocols 23, p. 3). In edition 121 the appendix is still reserved for future use. The examples
  are used here only for terms that read the same today.
- **Make whole terms without an example:** regulation mileage, ramp capability, uncertainty reserve,
  product substitution, combined cycle buy-back and avoided self-commitment cost. They are dollar
  inputs, not formulas.
- **How disallowed cost is worked out.** It is a dollar input too. Appendix F, scenario 6
  (pp. 672-673), checks only that it is subtracted: the desired quantities behind its amounts come
  from a random function in SPP's spreadsheet.
- **Start-up rounding.** The published splits use whole hours. Rounding and the 24-hour cap are
  tested on the Guide's wording with our own numbers.
- **When the day-ahead rounding changed.** Edition 23 (2014) rounds the minimum run time down,
  editions 100 (2023) and 116 round it up. The date was not found, one reason the make whole rules
  do not reach further back.
- **Statement rounding.** SPP rounds each calculated determinant (Guide, Exhibit 2-1, p. 12). The
  functions do not round, so totals can differ by a few cents.
- **RR717.** Listed in the Guide's revision history in 2026; its content was not found. The core
  make whole formulas in Guide 3.1 match Protocols 116, so it did not change them.

Not covered at all: who is eligible, a cancelled start, the revenue rule for a commitment extended
only to honor its minimum run time, storage charging, offer curve integration, meter calibration,
non-asset and virtual energy, out-of-merit energy, and the charges that recover make whole payments
from load and deviations.
