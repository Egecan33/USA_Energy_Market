# MISO settlement rules

State date: 2026-12-28. Every source below was opened that day. Page numbers are PDF pages.

Seven MISO rules are in `src/usgrid/rules/miso.yaml`: two-settlement energy for virtuals, load and
generators, the day-ahead and real-time revenue sufficiency guarantee (RSG) payments, and two steps
that feed them. The functions are in `src/usgrid/settlement_miso.py` and the published examples in
`tests/test_usgrid_rules_miso.py`. [settlement-rules.md](settlement-rules.md) explains the table
itself and how to add a rule.

**MISO publishes no worked settlement for a physical load or generator, and none for an RSG payment,
in any document we opened.** Those four rules are `unverified`: the tests check that the code follows
MISO's text, not that MISO gets the same number.

```python
from datetime import date
from usgrid.settlement_miso import miso_generator_energy, miso_virtual_energy

day = date(2026, 12, 1)
supply = miso_virtual_energy(-90, 10, 11, on=day)
supply.day_ahead, supply.real_time, supply.total             # -900, 990, 90: a $90 charge

unit = miso_generator_energy(100, 30, [80] * 12, [50] * 12, on=day)
unit.day_ahead, unit.real_time                               # -3000.0, 1000.0
```

**Signs are MISO's own.** A positive amount is a charge and a negative one a credit
([BPM-005 r29](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip), p. 62). The
`pjm_*` functions do the opposite for a generator. RSG payments are returned as positive dollars paid
to the owner.

## What is covered

| Rule id | Periods | Status | Published examples reproduced |
|---|---|---|---|
| `miso.energy.virtual-two-settlement` | 2022-06-06, 2024-06-03 | verified | [BPM-002 r27](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip), Exhibits 4-44 and 4-46, pp. 191, 193 |
| `miso.energy.load-two-settlement` | 2022-06-06, 2024-06-03, 2025-07-19 | unverified | None |
| `miso.energy.generator-two-settlement` | 2018-07-01, 2024-06-03 | unverified | None |
| `miso.uplift.day-ahead-rsg-make-whole` | 2021-12-07 | unverified | None |
| `miso.uplift.real-time-rsg-make-whole` | 2021-12-07 | unverified | None |
| `miso.uplift.rsg-start-up-state` | 2025-01-10 | verified | MS-OP-031 r51, p. 51, five cases |
| `miso.uplift.block-curve-cost` | 2025-01-10 | verified | MS-OP-031 r51, pp. 75-79, five cases |

Each period starts on the date shown and runs to the day before the next. The 2022-06-06 and
2025-01-10 dates are not rule changes: they mark the oldest text we opened
(`from_basis: earliest-source`), and earlier days are refused.

### Where MISO keeps the formulas

BPM-005 describes the process and sends the reader to two attachments in the same zip:

- **MS-OP-029**, the Market Settlements 5 Minute Calculation Guide (r61, 2026-11-11), one section per
  charge type.
- **MS-OP-031**, the Post Operating Processor 5 Minute Calculation Guide (r51, 2026-12-01), the
  five-minute volumes and the offer costs that MS-OP-029 takes as inputs.

The tariff wins where it differs (MS-OP-029, p. 393). We read the matching sections of
[Module C](https://docs.misoenergy.org/miso12-legalcontent/Module_C_-_Energy_and_Operating_Reserve_Markets.pdf):
39.3.1, 39.3.2B, 40.2.18A, 40.2.19, 40.3.3.1 and 40.3.3.3, and
[Schedule 54](https://docs.misoenergy.org/miso12-legalcontent/Schedule_54_-_Forced-Off_Asset_Event_Settlement_Adjustments.pdf)
for forced-off assets. They state the same rules.

### Asset energy

Load, for one hour (charge types `DA_ASSET_EN` and `RT_ASSET_EN`):

$$
A^{DA} = (q^{DA} + f^{DA})\, p^{DA}, \qquad
A^{RT} = (q^{RT} - q^{DA} + f^{RT})\, p^{RT}
$$

A generator, for one hour (`DA_ASSET_EN` and `RT_ASM_NXE`):

$$
A^{DA} = -(g^{DA} - f^{DA})\, p^{DA}, \qquad
A^{RT} = -\sum_{i=1}^{12} \frac{(g^{RT}_i - g^{DA} - f^{RT})\, p^{RT}_i}{12}
$$

- $A$: amount in \$, positive for a charge.
- $q^{DA}$, $q^{RT}$: load scheduled day-ahead and metered in the hour, MWh.
- $g^{DA}$: generation scheduled day-ahead for the hour, MWh, held flat as MW.
- $g^{RT}_i$: Non-Excessive Energy in five-minute interval $i$, MW. Output above MISO's Excessive
  Energy Threshold settles in another charge type.
- $f^{DA}$, $f^{RT}$: MWh sold less bought at the node through financial schedules and carved-out
  grandfathered agreements.
- $p^{DA}$, $p^{RT}$: hourly LMP, \$/MWh. $p^{RT}_i$: five-minute real-time LMP, \$/MWh.

Sources: MS-OP-029 r61, sections B.1 (pp. 46-48), D.1 (pp. 190-193) and D.25 (pp. 349-353).

**Load settles on one hourly real-time price, generators on twelve.** MISO differs here from PJM and
SPP, which settle load by five-minute interval too. A virtual settles like load, with a real-time
volume of zero (sections B.13 and D.17).

**Forced-off assets.** When MISO declares a forced-off asset event after extreme weather or similar
damage, the volume the outage took away settles at the day-ahead price instead. Load that MISO itself
ordered off keeps the real-time price. A unit qualifies with zero output in at least six intervals of
the hour (tariff Schedule 54, section B.1, p. 2; MS-OP-029 r61, p. 350). Set `forced_off=True` to
apply it.

### RSG make-whole payments

$$
\text{payment} = \max(0,\ \text{cost} - \text{value})
$$

Cost is start-up, no-load, the energy offer and the operating reserve offer. Value is energy, reserve
and ramp revenue at the unit's node. What differs is the window:

| | Day-ahead (`DA_RSG_MWP`) | Real-time (`RT_RSG_MWP`) |
|---|---|---|
| Window | All eligible hours of the operating day together | Each commitment period by itself, within the operating day |
| Effect | Profit in one hour reduces the payment for the rest of the day | Profit in one period does not reduce the payment for another |
| Volume | Hourly day-ahead schedule | Five-minute Non-Excessive Energy, prorated for committed minutes, without deployed spinning reserve |
| Offer | Lower of two days' offers in hours still held by the prior day's minimum run time | Minimum of the hourly costs on the As-Committed and As-Dispatched Offers |
| Source | MS-OP-029 r61 section B.12, pp. 113-121 | MS-OP-029 r61 section D.15, pp. 308-317; MS-OP-031 r51, pp. 55-64 |

Must-run hours are not eligible in either market. In real time, hours inside a day-ahead commitment
are not eligible either (MS-OP-031 r51, p. 61).

**Start-up state.** The start-up offer is cold if the unit was off for at least its hot-to-cold time
plus its cold start-up time. Otherwise it is intermediate on the same test with the intermediate
times, and otherwise hot (MS-OP-031 r51, pp. 50-51).

**Block curves.** Virtual and price-sensitive demand get an hourly make-whole test. The cost of a
cleared offer, or the willingness to pay of a cleared bid, is the sum of its blocks up to the cleared
volume (MS-OP-031 r51, pp. 73-79).

## Break dates

| Date | Change | Source |
|---|---|---|
| 2018-07-01 | Five-minute settlement | MS-OP-029 r34, in r61 p. 396; MS-OP-031 r28, in r51 p. 166 |
| 2021-12-07 | Short-Term Reserve revenue enters both RSG payments | MS-OP-029 r41, in r61 p. 395 |
| 2024-06-03 | Forced-off asset settlement | MS-OP-029 r51, in r61 p. 394; tariff section 40.2.18A and Schedule 54 |
| 2025-07-19 | Demand response term leaves the load volume | MS-OP-029 r54, docket ER25-1729-000, in r61 p. 394; [r53 redline](https://cdn.misoenergy.org/20250728%20SUG%20Item%2005%20Draft%20BPM-005%20Market%20Settlements%205%20Minute%20Calculation%20Guide%20(MSC-2024-6)_redlines705644.pdf), p. 195 |

These changes are stated by MISO but not encoded, because they fall outside the formulas here:

- 2018-12-01: enhanced make-whole payments (MS-OP-029 r61, p. 396). Text from before 2021-12-07 was not
  opened.
- 2023-04-01: how amounts mitigated by the market monitor are found (MS-OP-029 r48, p. 394).
- 2026-01-30: a unit committed by the forward reliability commitment and cancelled before the
  day-ahead market closes recovers its full start-up cost (MS-OP-031 r47, ER26-510; tariff section
  40.2.19).

## What is not verified

- **Load and generator energy.** BPM-002's two exhibits use the same arithmetic, but for virtuals.
- **Both RSG payments.** Besides BPM-005, its attachments and BPM-002, we looked in MISO's decks of
  [2024-05-23](https://cdn.misoenergy.org/20240523%20MSC%20Item%2010c%20Adoption%20of%20Multiday%20Gas%20Purchase%20Requirement%20or%20Unit%20Committment%20Process%20During%20Extreme%20Cold%20(MSC-2024-3)632934.pdf),
  [2024-07-09](https://cdn.misoenergy.org/20240709%20MSC%20Item%2001c%20Action%20Item_MWP%20from%200523%20MSC638027.pdf),
  [2024-12-05](https://cdn.misoenergy.org/MSC%20MD%20FRAC%20Commitments%20and%20Prorated%20Start-Up%20Costs%20(MSC-2024-3)%20Response%20(20241010)665648.pdf),
  [2025-02-20](https://cdn.misoenergy.org/20250220%20MSC%20Item%2007%20Adoption%20of%20Multiday%20Gas%20Purchase%20Requirement%20or%20Unit%20Commitment%20Process%20During%20Extreme%20Cold%20(MSC-2024-3)679643.pdf)
  and [2025-11-17](https://cdn.misoenergy.org/20251117%20SUG%20Item%2004%20Adoption%20of%20Multiday%20Gas%20Purchase%20Requirement%20or%20Unit%20Commitment%20Process%20During%20Extreme%20Cold%20%20(MSC-2024-3)727790.pdf).
  None works a payment in dollars.
- **No-load cost in real time.** MISO says it is prorated within the commitment period but prints no
  formula (MS-OP-031 r51, pp. 59 and 64). The code prorates it by committed minutes.
- **The forced-off adjustment.** No example. The guide counts the six intervals at zero within one
  hour (p. 350). Tariff Schedule 54 asks for "at least six (6) Dispatch Intervals" and names no hour
  (p. 2). The code counts within the hour.
- **The cheaper offer in real time.** The guide takes the minimum of the hourly costs on two offers
  "for each CP" (MS-OP-031 r51, p. 63). It does not say whether the choice is made each hour or once
  per commitment period. The two readings can give different payments. The offer is an input.
- **Virtuals from 2022-06-06 to 2024-06-02.** Checked with the 2026 exhibits, because the formulas in
  r46 and r61 are the same. No BPM-002 edition from that period was opened.
- **Generators from 2018-07-01 to 2022-06-05.** The start date is MISO's. The formula is from r46
  (2022-06-06), whose revision history names no change to that section in between.
- **Rounding.** MISO rounds hourly amounts to the cent and carries the rounding error of an RSG
  payment forward. The functions do not round.

Two misprints in MISO's examples do not change a result. Exhibit 4-46 prints "$10 MW" for 10 MW, and
the last block-curve example ends with "45 MW" where its lines use 35 MW.

Not covered at all: eligibility, the reduced real-time payment for a unit that fails the full payment
criteria, market monitor mitigation, cancelled starts, the make-whole payments for must-run units and
interchange schedules, the Day-Ahead Margin Assurance Payment, Excessive Energy, electric storage,
demand response resources, the scaling of telemetry to the meter, and the charges that fund RSG.
