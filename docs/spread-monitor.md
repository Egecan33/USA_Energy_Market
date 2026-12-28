# Day-ahead to real-time spread monitor

State date: 2026-12-28. Every source and file below was opened that day.

`usgrid.spreads` answers one question: at a hub or node, how far did real-time prices sit from
day-ahead prices, and which hours are missing from the answer? It describes past prices. It is
not a forecast and not advice.

```bash
usgrid spreads markets                       # files, clock and averaging rule per market
usgrid spreads run isone --first 2026-11-01 --last 2026-11-30
usgrid spreads run miso --first 2026-11-01 --last 2026-11-30 --location INDIANA.HUB --by month-hour
```

`--last` is included. `--location` takes the operator's own spelling, hub or node, and repeats;
without it the market's hubs are used. `--out` writes every hour, missing ones included. The exit
code is 1 when a day's file could not be read.

```python
from datetime import date
from usgrid import spreads

report = spreads.monitor("isone", first=date(2026, 11, 1), last=date(2026, 11, 30))
spreads.distribution(report.table, ["month", "hour_ending"])
spreads.gaps(report.table)
```

`spread_table` takes any two tables with gridstatus columns, so prices from another market or
your own files work too.

## Sign

$$
s_h = p^{RT}_h - p^{DA}_h
$$

Both prices are LMPs in \$/MWh for hour $h$ at one location. Day ahead at \$40 and real time at \$55
give +15. Above zero, real time was higher. Some reports use the opposite sign, so check before
comparing. A tie does not count as real time above day ahead, and ties are printed.

## Real time to the hour

Day-ahead prices are hourly and real-time prices are five-minute, so the real-time side has to be
averaged first.

| Market | Who averages | Rule | When five-minute prices are missing |
|---|---|---|---|
| MISO | MISO, in its final hourly file | Time-weighted average, [BPM-002 r27][bpm2] section 9.1.5.1, PDF p. 321 | The gap is split between the intervals on either side, within the hour. MISO replaces an hour with no interval at all (section 9.1.4, PDF pp. 320-321) |
| ISO-NE | ISO-NE, in its final hourly file | Five-minute prices "integrated" over the hour, [Market Rule 1][mr1] III.2.5(b), PDF p. 107 | ISO-NE computes final prices from the best data available, III.2.9A(a), PDF pp. 117-118 |
| SPP | `to_hourly`, the plain mean of twelve | Our choice. We found no rule for an hourly real-time price in [Protocols 121][spp] | SPP fills prices itself after an outage: the last good run for up to twelve intervals, day-ahead prices beyond that, section 7.1.2, PDF p. 328 |

BPM-002 r27 took effect on 2026-09-30, the Market Rule 1 pages on 2026-11-01, and Protocols 121 is
dated 2026-11-03. The BPM-002 page numbers are those of the redline PDF, because the r27 package has
no clean copy of the main text: the clean one inside it is r26, with the same wording on pp. 306-307.

The closest SPP text is on the page before the outage rule (section 7.1.1, PDF p. 327). When the
day-ahead market fails, a hub's hourly congestion component is "the average of the Dispatch Interval
MCCs", while a resource gets an output-weighted one. That supports a plain mean at a hub. It is a
rule for one component in one situation, not for the hourly price, and not for a resource node.

`to_hourly` gives an hour no price unless all its intervals are there. An average of eleven prices
looks like any other number, so the hour becomes a gap instead. `split_missing=True` applies MISO's
rule, and those hours are used but still listed. The four worked examples in BPM-002 are in the
tests: with 12:25 missing, 12:20 and 12:30 count for 7.5 minutes each.

Two SPP traps follow from the same section. Equal prices on both sides can be a filled outage, not
a market result. And if the day-ahead market fails to solve, SPP sets its LMPs to zero (section
7.1.1, PDF p. 327).

**Start or end of the interval.** MISO's weekly five-minute file (`<date>_5MIN_LMP.zip`) stamps the
end of each interval. gridstatus 0.37 calls that column `Interval Start`, which moves one price in
twelve to the wrong hour. Use `stamp="end"` for that file. ISO-NE's five-minute files stamp the start.

## Lining up the hours

`market_hours` lists each hour of the operating days on the market's clock, and both prices are
joined to that list by the instant the hour starts, in UTC.

| | Spring change, 2026-03-08 | Autumn change, 2026-11-01 |
|---|---|---|
| ISO-NE, SPP | 23 hours, no hour ending 3 | 25 hours, hour ending 2 twice |
| MISO | 24 hours | 24 hours |

- ISO-NE labels the repeated hour `02X`, and the monitor prints it the same way. The label decides
  which hour a row is, even when the other one is missing. The 23 and 25 labels were seen in the
  day-ahead and final real-time files of both days.
- The repeated hour counts under hour ending 2 in the hourly statistics, so November shows 31 there.
- MISO's files say "All Hours-Ending are Eastern Standard Time (EST)". In summer its hour ending 12
  is hour ending 13 on the Eastern clock. Do not compare hours across markets by their number.

## Statistics

For the whole period, by month, by hour ending, or by both: hours used, hours missing, mean,
median, the 5th, 25th, 75th and 95th percentiles (linear interpolation), and the share of used
hours with real time above day ahead. A group with no prices keeps its row and shows dashes.

### Confidence interval

The mean and the share carry a 95% percentile bootstrap interval that redraws whole operating days.
Hours of one day share the weather, the outages and one day-ahead schedule, so 720 hours are far
fewer than 720 separate observations. For each draw,

$$
\bar s^{*} = \frac{\sum_d k_d S_d}{\sum_d k_d n_d}
$$

- $k_d$: how often day $d$ was drawn. The $k_d$ add up to the number of days.
- $S_d$: sum of the day's spreads, \$/MWh. For the share, the count of hours above zero.
- $n_d$: the day's used hours. A day with gaps counts with the hours it has.

The default is 2,000 draws with seed 0, so a run can be repeated exactly. What the interval does
not cover:

- **Several days that move together.** Days are treated as independent. When one day's mean spread
  has correlation $r$ with the next day's, the error of the mean is about
  $\sqrt{(1 + r) / (1 - r)}$ times what the interval says: 1.2 at $r = 0.2$ and 1.5 at $r = 0.4$.
  In a simulated month at $r = 0.4$, the 95% interval held the true mean about 77% of the time, not
  95%. November 2026 was near that level at six of MISO's eight hubs.
  `day_correlation` measures it, and `run` prints a line when the factor reaches 1.1. With 30 days
  the measured value is itself uncertain by about 0.2.
- **Few days.** Under 10 days no interval is printed. The limit is our choice.
- **Many intervals at once.** With 24 hourly rows at 95%, about one is expected to miss its true
  value by chance alone.
- **Other periods.** One month says nothing about another season.

## Gaps

No hour is dropped. Each one stays in the table with a status, and `gaps` lists every run:

| Status | Meaning |
|---|---|
| `no day-ahead price`, `no real-time price`, `no price on either side` | Not in the file, blank, or the file could not be read |
| `real-time hour incomplete` | Some five-minute prices are there, not all |
| `used, with missing real-time intervals split between neighbors` | Only with `split_missing=True` |

A day whose file fails is reported with its error, and its hours are gaps. Fetches that would
otherwise go wrong quietly are errors:

- A location that is in no file, with similar names suggested.
- Two different prices for one interval, or times without a time zone.
- An ISO-NE file whose closing line count does not match its rows, or that holds another day.
- An ISO-NE day that is not out. The site answers 200 with the sentence "No data exists for this
  period."
- A stored copy that no longer matches its hash. It is fetched again.

ISO-NE's real-time prices come from the final file. gridstatus 0.37 reads the preliminary one,
which can miss hours ([usgrid.md](usgrid.md), live test).

Files are kept in the ledger, in `data/cache/usgrid/`, and a stored day is not downloaded again.
The operators can still correct prices after a copy was taken: ISO-NE posts final real-time prices
within five business days (III.2.9A(a)) and corrects day-ahead results within three (III.2.9B(b)).
Run recent days again with `--refresh`. The report prints when its files were read.

## Live test, 2026-12-28

| Market | Operating days | Locations | Hours expected | With a spread | Missing |
|---|---|---|---:|---:|---:|
| ISO-NE | 2026-11-01 to 2026-11-30 | `.H.INTERNAL_HUB` | 721 | 721 | 0 |
| MISO | 2026-11-01 to 2026-11-30 | the eight hubs | 5,760 | 5,760 | 0 |
| ISO-NE | 2026-03-07 to 2026-03-08 | `.H.INTERNAL_HUB` | 47 | 47 | 0 |
| MISO | 2026-12-18 to 2026-12-23 | `MINN.HUB`, `AECI` | 288 | 240 | 48 |
| SPP | not run | | | | |

November holds the autumn change, so ISO-NE has 721 hours and MISO 720 per hub. The 48 missing
hours are real: MISO's final file for 2026-12-23 was not out and answered 404. SPP's host,
`portal.spp.org`, timed out on every try from this network, so the SPP path is covered by tests
with invented prices only.

Sources, one file per operating day:

- ISO-NE: `https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_<date>.csv` and
  `.../rt-lmp/lmp_rt_final_<date>.csv`
- MISO: `https://docs.misoenergy.org/marketreports/<date>_da_expost_lmp.csv` and
  `<date>_rt_lmp_final.csv`

The prices stay in `data/cache/` because the operators restrict republishing.

Checks on the live data:

- **ISO-NE average.** The final five-minute file for 2026-11-01, 00:00 to 04:00, holds five hours.
  The mean of twelve prices is within \$0.01 of the published hour at all 1,207 locations, the
  repeated hour included (6,035 hours). A second file, 2026-10-29 from 16:00 to 20:00, agrees within
  \$0.0125 (4,828 hours).
- **MISO average.** For 2026-11-02 to 2026-11-08 at the eight hubs, `to_hourly` with `stamp="end"`
  matches the published hour within \$0.005 in all 1,336 hours that have twelve prices. With
  `stamp="start"`, 1,333 of 1,344 disagree. No interval was missing that week, so MISO's splitting
  rule is checked against its published examples only. The file for 2026-12-14 to 2026-12-20 gives
  the same answer on the two days compared, 12-15 and 12-20.
- **Alignment.** On both change days, spreads at three ISO-NE and two MISO locations equal those
  worked out from the raw files with a separate reader.
- **Interval.** A plain loop that redraws days gives interval widths within about 3% of the module's.

## Adding a market

Add a `Market` to `MARKETS` in `src/usgrid/spreads.py`. Its clock must be in
`usgrid.checks.MARKET_TZ`. Find out from the operator's own text who averages the hour and how, and
whether a stamp is the start or the end of the interval. Then test it as above, against an hour the
operator published.

PJM, ERCOT, CAISO and NYISO are not included. PJM's price feeds need an API key, and the hosts of
the other three refuse this network. The keyless PJM prices in [usgrid.md](usgrid.md) could go into
`spread_table` once their `Price` column is renamed to `LMP`; that was not tried, and they are
medians of filed sales, not PJM's own prices.

[bpm2]: https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip
[mr1]: https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf
[spp]: https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip
