# Battery arbitrage back test

State date: 2026-12-28. Code: `src/usgrid/battery.py`, `src/usgrid/battery_cli.py`. Every source
below was opened that day. For analysis and education; it is not advice on any investment.

One battery buys and sells energy at one location for a year of hourly prices. It takes a
day-ahead position, then is dispatched again on real-time prices, and only the deviation from the
position settles at the real-time price. Each step is run twice: once knowing the prices in
advance, once knowing only what had been published.

## Result: ISO-NE Hub, 2025

1 MW, 4 hours, 85% round trip, one cycle per day, no variable cost, empty at the start and at
the end of every day. These five inputs are example values, not taken from a real plant.

| Case | Prices it must know in advance | Day-ahead \$ | Real-time \$ | Net \$ | \$/kW |
|---|---|---:|---:|---:|---:|
| Perfect, day-ahead only | **Perfect foresight**: the day-ahead prices of the day | 52,182 | 0 | 52,182 | 52.18 |
| Perfect, plus real time | **Perfect foresight**: those, and every real-time price of the day | 52,182 | 28,220 | 80,402 | 80.40 |
| Policy, day-ahead only | None | 37,804 | 0 | 37,804 | 37.80 |
| Policy, plus real time | None | 37,804 | 9,438 | 47,242 | 47.24 |

- With known prices only, the battery earns 72% of the best day-ahead schedule. With real time
  added it earns 59% of the perfect-foresight figure.
- About 90% of the policy's real-time gain comes from planning again once the day-ahead prices are
  out. Without seeing any real-time price it still nets \$46,344, so seeing them adds about \$900.
- The policy lost money on 46 days with the day-ahead schedule (worst day \$176) and on 41 days with
  real time (worst day \$662). The perfect cases never lose.
- Forcing the battery empty each midnight costs the perfect cases about 5%. As one problem over
  the year, the day-ahead schedule earns \$54,861.
- The second row is not a unique number. On 22 days several day-ahead schedules earn the same at the
  day-ahead prices, and the solver picks one. The pick changes nothing in the first row, but it
  moves the second between \$80,354 and \$80,524. Another solver version can land elsewhere in that
  range. The policy rows move by less than \$1.

**Source.** ISO-NE's public
[2025 SMD Hourly workbook](https://www.iso-ne.com/static-assets/documents/100020/2025_smd_hourly.xlsx),
sheet `ISO NE CA`, columns `DA_LMP` and `RT_LMP`: 8,760 hours for the Hub. Its notes say that the
real-time value is the hourly average of the five-minute prices, and that values can still be
resettled. SHA-256 of the file used starts `d9c8d510f4a7`. The run took 12 seconds.

**Why a workbook and not a `usgrid` key.** The year is one 8 MB file. Through the catalog it would
be 730 daily files of every location. The prices were compared with the catalog instead:
`isone-da-lmp` and `isone-rt-lmp-hourly` at `.H.INTERNAL_HUB` match all 97 hours of 23 to 25 June
and 2 November 2025. For 9 March the catalog's preliminary real-time file lacks an hour, and
`fetch` refuses the day. The 23 hours of that day match ISO-NE's own day-ahead and final real-time
files instead. The yearly averages are \$67.86 day-ahead and \$65.88 real-time; the
market monitor's
[2025 report](https://www.iso-ne.com/static-assets/documents/100035/2025-annual-markets-report.pdf)
(p. 97) has \$67.86 and \$65.87.

### How the result moves

Same prices, one input changed at a time. Net \$ per year for the 1 MW battery:

| Change | Perfect, day-ahead | Perfect, plus real time | Policy, day-ahead | Policy, plus real time |
|---|---:|---:|---:|---:|
| Base case | 52,182 | 80,402 | 37,804 | 47,242 |
| Variable cost \$10/MWh | 38,363 | 66,120 | 23,243 | 33,576 |
| Variable cost \$25/MWh | 23,226 | 48,035 | 9,663 | 20,239 |
| 2 hours instead of 4 | 31,286 | 51,177 | 23,426 | 27,718 |
| Two cycles per day | 57,978 | 89,521 | 41,146 | 52,050 |

The policy's own settings were fixed before the first run and not tuned afterwards. Other values
give these ranges in the base case:

| Setting | Default | Tried | Policy, day-ahead | Policy, plus real time |
|---|---:|---|---:|---:|
| Days averaged for the forecast | 7 | 1, 3, 14, 28 | 32,013 to 38,657 | 48,523 to 49,458 |
| Age of the newest real-time price, hours | 2 | 3, 6 | 37,804 | 45,564 to 46,305 |
| Days used to measure how long gaps last | 30 | 7, 90 | 37,804 | 47,043 to 47,350 |

With a price only one hour old the last column reads \$50,765. That is not a result the policy could
have had in ISO-NE: the price is not complete when offer changes are due. `--lag 1` prints a note.

## Run it

```bash
uv run usgrid battery isone-year --year 2025 --out data/cache/battery/hub-2025.parquet
uv run usgrid battery run data/cache/battery/hub-2025.parquet \
  --power 1 --duration 4 --efficiency 0.85 --cycles 1 --cost 0
```

`--start-charge` and `--end-charge` are shares of capacity, 0 by default. `--out hours.csv` writes
every hour: position, charge, discharge, stored energy and margin of each case.

Any other location goes through the catalog, one download per key and day. A stopped run continues
where it was. Two MISO days took 11 seconds here, so allow about half an hour for a year:

```bash
uv run usgrid battery fetch --da-key miso-da-lmp --rt-key miso-rt-lmp-hourly-final \
  --location MINN.HUB --start 2025-01-01 --end 2025-02-01 --out data/cache/battery/minn.parquet
```

`fetch` stops at the first day that is not whole and does not keep it, so a later run asks for it
again. ISO-NE's two real-time keys read preliminary files in gridstatus 0.37, which can lack hours.

`run` also reads your own table with `Interval Start` (with a UTC offset), `DA` and `RT`. A CSV, or a
table with times in UTC, needs `--tz`. A missing hour, a repeated hour or a part of a day is refused.
Fetched prices stay in `data/cache/`, which git ignores.

## How it works

### The dispatch

$$
\max \sum_t p_t (d_t - c_t) - k\,d_t
\quad\text{with}\quad e_t = e_{t-1} + \eta\, c_t - d_t
$$

$$
0 \le c_t \le P,\quad 0 \le d_t \le P,\quad 0 \le e_t \le P h,\quad
\sum_{t \in \text{day}} d_t \le N P h
$$

- $p_t$: price, \$/MWh. $c_t$, $d_t$: MWh bought and delivered in hour $t$.
- $P$: power, MW. $h$: duration, hours. $N$: cycles per day. $k$: variable cost, \$ per MWh delivered.
- $\eta$: round-trip efficiency. $e_t$: stored energy, counted in MWh it can still deliver. The
  whole loss therefore sits on charging, and a 4-hour battery delivers for 4 full hours.

The battery cannot buy and deliver in the same hour. Without that rule, a model earns money at
negative prices by burning energy. Those hours get a yes/no variable, which makes the problem a
mixed-integer program. HiGHS, through `scipy.optimize.milp`, solves it with a gap of zero. The value
is then the best one; several schedules can share it.

### The money

$$
\text{net} = \sum_t q^{DA}_t p^{DA}_t + (q^{RT}_t - q^{DA}_t)\, p^{RT}_t - k\, d_t
$$

$q = d - c$ is the injection, negative while charging. This is `settlement.two_settlement`. In
ISO-NE the rule is [Market Rule 1](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf)
III.3.2.1(d), (f) and (g), PDF pp. 124 to 126. Real time settles every five minutes (p. 120). For a
battery that holds its MW for the hour, the hourly average price gives the same money.

Since $q^{DA}$ is already fixed, the best real-time dispatch does not depend on it.

### The policy: what is known when

| Decision | Made | Knows | Rule in ISO-NE |
|---|---|---|---|
| Day-ahead position for day D | D-1, before 10:30 | Day-ahead prices up to D-1 | Offers close at 10:30 (III.1.10.1A, PDF p. 74); prices are posted by 13:30 (III.1.10.8(b), p. 93) |
| Real-time dispatch for hour t | 30 minutes before t | Day-ahead prices of day D; real-time prices up to hour t-2 | Offer changes are due 30 minutes before the hour (III.1.10.9(c), pp. 94 to 95), when hour t-1 is not over |

1. **Forecast.** Each hour's day-ahead price is guessed as its average over the last seven days.
   The best schedule for that guess becomes the position. It is a fixed quantity and settles at the
   actual price.
2. **Real time.** Each hour's real-time price is expected at its day-ahead price plus what is left
   of the last known gap. How fast a gap fades is measured on the 30 days before. The battery
   solves the rest of the day, does the first hour, and starts again.

On the first day there is no history, so there is no day-ahead position.

### What the perfect cases mean

- **Day-ahead only** is a true ceiling: no schedule that is empty at midnight earns more at those
  prices. A self-scheduled battery would need the prices up to three hours before they exist. A market
  that clears the battery against its own charge limits narrows this gap. Market Rule 1 now says
  the day-ahead clearing respects a storage facility's initial, minimum and maximum charge and its
  efficiency (III.1.10.6(d), PDF p. 84). How close that comes to the ceiling was not tested.
- **Plus real time** is the best re-dispatch for that position. It is not a ceiling on every
  position: one chosen with both price sets in view could earn more, but that gain would be a bet
  on the gap between the two markets, not storage.

## What was checked

| Check | Where | Result |
|---|---|---|
| A day worked by hand: \$74 day-ahead, \$244 with real time | Tests | Reproduced, hour by hour |
| Exhaustive search over every path, 12 random price sets | Tests | Same optimum |
| Energy balance, round-trip efficiency, power, capacity, daily cycles, end charge, never both ways at once | Tests, 4 batteries on 2 price sets | Hold in all four cases |
| The same limits on every hour of the 2025 run | Once, outside the tests | Hold |
| 2025 solved again with another formulation: loss split over both directions, a yes/no in every hour | Once, outside the tests | Same value on all 365 days, day-ahead and real-time |
| Later prices changed, earlier policy decisions compared | Tests | No decision moves before the price could be known |
| 2025 run repeated in a review with separate code for prices, dispatch and policy | Once, outside the tests | Same net, days with a loss and worst day. The second row came out at \$80,477, inside the range above |

The checks outside the tests ran on 2026-12-28. The suite does not repeat them, because fetched
prices stay out of it. The tests use invented prices.

## What is not covered

- **Ancillary services.** The result is energy only, and for a battery that is a large omission.
  - ISO-NE regulation: the same workbook has hourly service and capacity prices. The rule that
    turns them into a payment (III.14) was not in the Market Rule 1 files opened here.
  - ISO-NE day-ahead reserves: the rule was read (III.3.2.1(q), PDF p. 128). Each MWh sold also
    carries a close-out charge when the real-time Hub price passes a strike price. The workbook has
    neither those prices nor the strike.
  - MISO: its daily reserve price files answer from here. The rules a battery must meet to sell
    reserves were not worked through, so nothing is claimed.
- **Forecast Energy Requirement price.** Since 1 March 2025 ISO-NE pays it on top of the LMP to
  generators with day-ahead energy (III.3.2.1(q)(4)(i), PDF p. 129). It averaged \$3.95/MWh over 2025,
  counting January and February as zero (2025 report, p. 97). It is not in the workbook, so
  day-ahead sales here are understated.
- **Capacity payments, clean peak certificates, network charges, fees, taxes, degradation** beyond
  the variable cost, outages and the time a battery needs to change direction.
- **A real site.** The Hub is an average over many nodes. Charging energy is billed at the battery's
  own nodal price (III.1.10.6(f)(ii), PDF p. 85).
- **Its own effect on prices.** The battery is a price taker, which fails for large ones.
- **Moves inside the hour.** Five-minute spikes are averaged away.
- **Preliminary prices.** The policy sees the settled real-time price, two hours late. An operator
  would have seen the preliminary one.
- **The rule text of 2025.** Timing rules were read in the text in force today (footer: effective
  2026-11-01, Docket ER26-105-000), not in the version of each 2025 day.
- **Other markets.** Timing defaults follow ISO-NE. Check `--lag` before using another one.
