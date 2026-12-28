# NYISO settlement rules

State date: 2026-12-28. Every source below was opened that day.

The rules are in `src/usgrid/rules/nyiso.yaml`, the functions in
`src/usgrid/settlement_nyiso.py` and the published examples in
`tests/test_usgrid_rules_nyiso.py`. [settlement-rules.md](settlement-rules.md) explains how the
tables work and how to add a rule.

```python
from datetime import date
from usgrid.settlement_nyiso import nyiso_two_settlement

hour = nyiso_two_settlement(75, 10, [85] * 12, [20] * 12, on=date(2026, 10, 20))
hour.day_ahead, hour.balancing, hour.total    # 750, 200.0, 950.0
```

**Sign.** Positive dollars are paid to the customer. Generation is positive MW and load is
negative MW, as on NYISO's course slides.

## What is covered

Both rules come from Manual 14, the
[Accounting and Billing Manual](https://www.nyiso.com/documents/20142/2923231/acctbillmnl.pdf),
version 8.0, effective 2026-07-01. Page numbers are PDF pages.

| Rule id | Manual section | Status | Published examples reproduced |
|---|---|---|---|
| `nyiso.energy.two-settlement` | 4.1.3, 6.1.1, 6.1.2, Appendices B.1, B.2, B.9, J.1, J.5 | verified | [Energy Marketplace](https://www.nyiso.com/documents/20142/3037451/2-Energy-Marketplace.pdf/5f7d9870-a07f-bb21-19b1-ffb34ded64c7), October 2026 course, pp. 7-14 |
| `nyiso.energy.generator-settlement-basis` | 4.1.3.3, Appendix B.2 | unverified | None found |

Both start on 2026-07-01, the effective date of the manual version we read, and earlier days are
refused. The rules themselves are older.

### Two-settlement energy

$$
S = q^{DA} p^{DA} + \sum_i (q^{RT}_i - q^{DA})\, p^{RT}_i\, \frac{s_i}{3600}
$$

- $q^{DA}$: day-ahead schedule, MW. $q^{RT}_i$: real-time MW in dispatch interval $i$.
- $p^{DA}$, $p^{RT}_i$: LBMP, \$/MWh.
- $s_i$: length of the interval in seconds. Intervals are nominally five minutes, not always.

NYISO writes the price as energy plus losses **minus** congestion, because its congestion
component has the opposite sign to PJM's. The function takes the full LBMP.

Worked example, slides 7 to 10: a supplier sold 75 MWh day-ahead at \$10 and produced 85 MWh at a
real-time price of \$20. It gets $75 \times 10 + 10 \times 20 = 950$ dollars.

### The MW a generator is settled on

Generators are not always paid for what the meter shows. In an ordinary interval:

$$
q^{RT} = \min(\text{actual},\ \text{ramped base point} + 0.03 \times \text{upper operating limit})
$$

Output beyond that is not paid. If the base point is zero, so is the limit. Appendix B.2 lists the
exceptions, and the function covers none of them: pick-up intervals and the three after them, most
out-of-merit types, wind and solar without an output limit, and units on regulation.

Interval output comes from six-second telemetry, scaled so that the hour matches the revenue
meter (section 4.1.3.2, PDF p. 55). That scaling is not encoded either.

## What is not verified

- **The 3% allowance.** The formula is read from the manual. No worked example was found.
- **Prices that move inside the hour.** The slides settle a whole hour at one price. The weighting
  by interval length follows Appendix B.
- **Bilateral transactions.** They have their own terms in Appendices B and J, which the function
  does not take.
- **Bid production cost guarantee and day-ahead margin assurance.** Appendices E and H hold the
  formulas. No published worked example was found in the two manuals or in the NYISO course decks
  we opened, so neither is encoded.

The [Transmission and Dispatch Operations Manual](https://www.nyiso.com/documents/20142/2923301/trans_disp.pdf)
(Manual 12, version 11.0, effective 2026-07-31) was searched by keyword for settlement examples
too, and none turned up.

One slip in the manual: Appendix J.5 gives the interval length in hours and then divides it by
3,600 seconds. Appendix B says seconds.
