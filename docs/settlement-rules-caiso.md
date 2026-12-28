# CAISO settlement rules

State date: 2026-12-28. Every source below was opened that day.

The rules are in `src/usgrid/rules/caiso.yaml`, the functions in
`src/usgrid/settlement_caiso.py` and the published examples in
`tests/test_usgrid_rules_caiso.py`. [settlement-rules.md](settlement-rules.md) explains how the
tables work and how to add a rule.

```python
from datetime import date
from usgrid.settlement_caiso import caiso_day_ahead_energy, caiso_generator_imbalance

day = date(2026, 12, 1)
caiso_day_ahead_energy(3, 80, on=day)     # -240, a payment
s = caiso_generator_imbalance(
    on=day, fmm_mw=402, rtd_mw=302, meter_mw=420, fmm_price=30, rtd_price=25
)
s.fmm, s.rtd, s.uninstructed              # -1005.0, 208.33, -245.83 (rounded)
```

**Sign.** CAISO prints a charge to the scheduling coordinator as a positive amount and a payment
as a negative one. The functions keep that. Supply is positive MWh and demand negative.

## What is covered

The [Business Practice Manual for Settlements and Billing](https://bpmcm.caiso.com/Pages/SnBBPMDetails.aspx?BPM=Settlements%20and%20Billing)
(version 30, 2026-06-26) has no energy formula of its own. Its configuration guides do, one per
charge code, so each rule is one charge code. Direct links to every guide are in the YAML.

| Rule id | Charge code | Guide versions and start dates | Status | Published examples reproduced |
|---|---|---|---|---|
| `caiso.energy.day-ahead` | 6011 | 5.6 from 2021-05-01, 6.0.2 from 2026-05-01 | verified | PDR examples, pp. 1-2 |
| `caiso.energy.fmm-instructed` | 6460 | 5.10 from 2021-11-01, 6.0.1 from 2026-05-01 | verified | Table 11, FMM rows |
| `caiso.energy.rtd-instructed` | 6470 | 5.13 from 2021-11-01, 6.0 from 2026-05-01 | verified | Table 11, RTD rows |
| `caiso.energy.uninstructed-generation` | 6475 | 5.7 from 2023-07-01 | verified | Table 11, meter rows |
| `caiso.energy.uninstructed-load` | 6475 | 5.7 from 2023-07-01 | verified | PDR examples, p. 1 |

The examples are old:

- **Table 11** is on PDF p. 24 of the
  [Flexible Ramping Product draft technical appendix](https://www.caiso.com/documents/drafttechnicalappendix_flexiblerampingproduct.pdf)
  of 2015-06-10. It is a proposal paper, but this table shows ordinary energy settlement.
- **The PDR examples** are a
  [CAISO spreadsheet printout](https://www.caiso.com/documents/pdr-defaultloadadjustmentshadowsettlementsexamplespreadsheet.pdf)
  for the trade date 2009-05-01.

For each one we also opened the guide version in force on the example's own date. The formula is the
same as in the versions above, and `carried_over` in the YAML gives the section and page.

### Day-ahead energy

$$
A = -\,q^{DA}\,p^{DA}
$$

$q^{DA}$ is the hourly schedule net of transmission contract rights, MWh, and $p^{DA}$ the
day-ahead LMP, \$/MWh.

### Real-time imbalance energy of a generator

Each five-minute interval settles three steps, each at the price of the market that made it:

$$
A = -\left[\,\frac{f - d}{12}\,p^{FMM} + \frac{r - f}{12}\,p^{RTD} + u\,p^{RTD}\right],
\qquad
u = \frac{m - d}{12} - \frac{f - d}{12} - \frac{r - f}{12} - g
$$

- $d$, $f$, $r$: day-ahead schedule, fifteen-minute market schedule and five-minute dispatch, MW.
- $m$: metered output, MW. $u$: uninstructed energy, MWh. $g$: regulation energy, MWh.
- $p^{FMM}$, $p^{RTD}$: LMP of the fifteen-minute and five-minute markets, \$/MWh.

With no regulation, $u = (m - r)/12$: what the meter shows beyond the dispatch.

Worked example, Table 11 at 7:00: no day-ahead schedule, 402 MW at \$30, dispatch 302 MW at \$25,
meter 420 MW. The three steps pay \$1,005.00, −\$208.33 and \$245.83, \$1,042.50 in all. The
table prints the total as \$1,043.

### Uninstructed imbalance energy of load

$$
A = p^{LAP}\,(q^{meter} - q^{DA})
$$

Both quantities are entered as positive load, MWh for the hour, and $p^{LAP}$ is the hourly
real-time price of the load aggregation point. Load above its schedule is charged.

## What is not verified

- **Other kinds of real-time energy.** The guides split instructed energy into many parts. The code
  assumes ordinary market energy: no standard ramping, residual, exceptional dispatch, manual
  dispatch or transfer energy, and no metered subsystem elections.
- **Regulation energy** is subtracted as the guide says, but Table 11 has none.
- **The transfer settlement amounts** that CC 6460 and CC 6470 gained on 2026-05-01.
- **The neutrality amount** that CC 6475 adds for load (section 3.6.11).

Two oddities in the examples:

- Table 11 prints a meter price of \$36 at 7:10, while its uninstructed energy row and its dollars
  use \$25. The tests use \$25.
- The PDR printout shows day-ahead load as −\$9,600. The guide's formula gives +\$9,600, a charge,
  because demand is a negative schedule. Only the size matches, so that row is not listed as an
  example.

The market data portal, CAISO OASIS, was not used.
