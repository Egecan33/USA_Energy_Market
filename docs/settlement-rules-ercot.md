# ERCOT settlement rules

State date: 2026-12-28. Every source below was opened that day.

The rules are in `src/usgrid/rules/ercot.yaml`, the functions in
`src/usgrid/settlement_ercot.py` and the published examples in
`tests/test_usgrid_rules_ercot.py`. [settlement-rules.md](settlement-rules.md) explains how the
tables work and how to add a rule.

```python
from datetime import date
from usgrid.settlement_ercot import ErcotPosition, ercot_day_ahead_energy, ercot_real_time_hub

day = date(2026, 11, 17)
ercot_day_ahead_energy(35, on=day, purchase_mw=75)               # 2625.0, a charge
hub = ErcotPosition(day_ahead_purchase=128, day_ahead_sale=80)   # MW for the hour
ercot_real_time_hub(41, hub, on=day)                             # -492.0, a payment
```

**Sign.** ERCOT prints a charge to the QSE as a positive amount and a payment as a negative one.
The functions keep that. `pjm_two_settlement` does the opposite.

## What is covered

The rules come from the ERCOT Nodal Protocols of December 1, 2026:
[Section 4](https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx) and
[Section 6](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx). The examples come
from two ERCOT training decks:
[day-ahead](https://www.ercot.com/files/docs/2024/05/14/2026_11-Day-Ahead-Market-Energy-Settlement.pdf)
and [real-time](https://www.ercot.com/files/docs/2026/11/17/2026_11-Real-Time-Market-Energy-Settlement.pdf).

| Rule id | Protocol section | Status | Published examples reproduced |
|---|---|---|---|
| `ercot.energy.day-ahead` | 4.6.2.1, 4.6.2.2 | verified | Day-ahead deck, PDF pp. 13, 15, 18, 20 |
| `ercot.energy.real-time-hub` | 6.6.3.3 | verified | Real-time deck, PDF pp. 29, 31 |
| `ercot.energy.real-time-load-zone` | 6.6.3.2 | verified | Real-time deck, PDF pp. 33, 35 |
| `ercot.energy.real-time-resource-node` | 6.6.3.1 | verified | Real-time deck, PDF pp. 43-44, 48 |
| `ercot.uplift.day-ahead-make-whole-payment` | 4.6.2.3, 4.6.2.3.1 | verified | Day-ahead deck, PDF pp. 35-37, 40 |

Every rule starts on 2025-12-05, the day RTC+B went live, and earlier days are refused. That is
not the day the rules began. It is the date of the oldest protocol files we opened, from the
[January 1, 2026 protocols zip](https://www.ercot.com/files/docs/2025/12/22/January-1-2026-Nodal-Protocols.zip).
The formulas used here read the same in both editions.

### Day-ahead energy

$$
A^{DA} = p^{DA}\,(q^{buy} - q^{sell})
$$

- $p^{DA}$: day-ahead settlement point price (`DASPP`), \$/MWh.
- $q^{buy}$, $q^{sell}$: cleared purchases and sales (`DAEP`, `DAES`), MW for the hour.

ERCOT publishes the two parts apart, as `DAEPAMT` and `DAESAMT`.

### Real-time energy imbalance

Real-time energy settles every 15 minutes on what is left after day-ahead positions and trades.
Those are hourly MW, so each interval takes a quarter of them:

$$
Q = \tfrac14\,(\text{SSSK} + \text{DAEP} + \text{RTQQEP} - \text{SSSR} - \text{DAES} - \text{RTQQES})
$$

`SSSK` and `SSSR` are self-schedules by sink and source, and `RTQQEP` and `RTQQES` are energy
trades bought and sold. $Q$ is in MWh. The amount depends on the kind of settlement point:

$$
\begin{aligned}
\text{hub:} \quad & A = -\,p\,Q \\
\text{load zone:} \quad & A = -\left[\,p\,Q + p^{EW}\,(G - (L - C))\,\right] \\
\text{resource node:} \quad & A = -\left[\,R + W + N + p\,Q\,\right]
\end{aligned}
$$

- $p$: real-time settlement point price (`RTSPP`), \$/MWh. $p^{EW}$: its energy-weighted
  version (`RTSPPEW`), which applies to metered energy only.
- $L$: adjusted metered load (`RTAML`), MWh. $C$: the storage charging inside it that is not
  wholesale storage load (`RTAMLESRNW`). $G$: settlement-only generation (`RTMGSOGZ`).
- $R$: the QSE's share of metered resource value (`RESREV`), \$. $W$, $N$: wholesale and other
  storage charging (`WSLAMTTOT`, `ESRNWSLAMTTOT`), \$, negative at a positive price.

Worked example, real-time deck PDF p. 33: a QSE bought 120 MW day-ahead and 200 MW in trades, and
its load used 100 MWh in the interval. At \$90 and \$91,
$A = -[90 \times 80 + 91 \times (-100)] = 1{,}900$ dollars, a charge.

### Day-ahead make-whole payment

$$
A_h = -\max(0,\ K - R^{E} - R^{AS})\,\frac{q_h}{\sum_h q_h},
\qquad
K = \min(S, \bar S) + \sum_h \left[\min(m_h, \bar m_h)\,l_h + c_h\,(q_h - l_h)\right]
$$

- $K$: guaranteed amount (`DAMGCOST`), \$. $R^{E}$, $R^{AS}$: day-ahead energy and ancillary
  service revenue over the commitment, \$.
- $S$, $\bar S$: start-up offer and cap, \$. $m_h$, $\bar m_h$: minimum-energy offer and cap,
  \$/MWh.
- $q_h$: award (`DAESR`), MW. $l_h$: low sustained limit, MW. $c_h$: average incremental energy
  cost, already capped, \$/MWh.

## What is not verified

- **Self-schedules, settlement-only generation and non-wholesale storage charging.** They are in
  the protocol formulas, but the slides leave them out. Tests check their sign against the
  protocol wording only.
- **How prices are built.** The settlement point price and the resource meter price are inputs.
- **Combined cycle trains and aggregate generation resources** have their own make-whole formulas,
  which are not encoded. Neither is eligibility.
- **Grey-boxed text.** NPRR995, NPRR1188, NPRR1309 and NPRR1336 are printed in the protocols but
  wait for a system release. When one goes live, close the version and add a new one.

One misprint to know about: PDF p. 36 of the day-ahead deck shows a make-whole payment as \$300,
while the formula on the same slide gives −\$300. The code follows the formula.

The same decks work examples for the make-whole charge (day-ahead, PDF pp. 43 and 45),
point-to-point obligations (day-ahead, pp. 25 and 27; real-time, pp. 58-59 and 61), DC tie
schedules (real-time, pp. 53 and 55) and revenue neutrality (real-time, pp. 64 and 66). They are
the easiest next rules to add.
