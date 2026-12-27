# usgrid: an eptr2-style system for US power market data

Status: design and first slice, 2026-11-02. Branch `fixer/festive-johnson-nfcbwf`.
Research basis: `data/reports/EPTR benzeri ABD veri sistemleri.md` (state date 2026-11-01).
Decision record: `docs/decisions/0003-us-data-system.md`.

## Start here

usgrid has two jobs. The first, for now, is to be the entry point for learning the US market
through its data. The second, later, is to grow into the US counterpart of eptr2. Both use one
catalog, so nothing written for learning is thrown away.

```bash
uv sync --extra usgrid    # gridstatus, pandas, pyarrow
uv run usgrid tour        # the nine-step learning path
uv run usgrid tour 2      # one step: what to read, what to run, what to look for
```

Read `docs/us-electricity-101.md` first if the market itself is new. Each step of the tour
pairs one idea with one dataset, a dashboard lesson and the eptr2 concept it replaces:

| Step | Idea | Dataset | Lesson |
|---:|---|---|---|
| 1 | Who runs what | `usgrid list` | `piyasa-haritasi`, `veri-haritasi` |
| 2 | One price, three parts | `isone-da-lmp` | `lmp-bilesenleri`, `lmp-dogrulama` |
| 3 | Two settlements | `isone-da-lmp`, `isone-rt-lmp-hourly` | `iki-asamali-uzlasma` |
| 4 | Time and versions | `miso-rt-lmp-hourly-prelim`, `-final` | `surum-saat-tuzaklari` |
| 5 | Congestion and FTRs | `miso-constraints-da` | `ftr-temelleri` |
| 6 | Reserves and scarcity | `ercot-as-prices` | `ortak-optimizasyon`, `ercot-kitlik` |
| 7 | Capacity | `nyiso-capacity-prices`, `usgrid capacity` | `rpm-muzayede` |
| 8 | The federal layer | `eia-930-grid-monitor` | `federal-veri` |
| 9 | Fuel sets the margin | `eia-henry-hub` | `henry-hub`, `spark-isi-orani` |

The steps start with ISO-NE and MISO because they were the two nodal price sources that
worked from Turkey in the report's tests. ERCOT, CAISO and NYISO failed from Turkey, and
the PJM API needs a key (`PJM_API_KEY`) that, per the owner on 2026-11-02, PJM does not issue to non-members. EIA needs `EIA_API_KEY`. Put keys in `.env`,
which is git-ignored, and export them before calling.

Everyday commands:

```bash
uv run usgrid list --operator miso          # what exists
uv run usgrid search "day-ahead lmp"         # find by words
uv run usgrid search --eptr2 smp             # US datasets that play the role of SMF
uv run usgrid describe miso-da-lmp           # feed, timing, access, lessons, pitfalls
uv run usgrid call isone-da-lmp --date 2026-10-01 --check --out da.parquet
uv run usgrid call miso-rt-lmp-hourly-prelim --date yesterday --ledger
uv run usgrid settle --q-da 100 --p-da 50 --q-rt 125 --p-rt 48
uv run usgrid capacity --price 325 --fpr 0.9401 --load-factor 0.6
```

From Python:

```python
from usgrid import USGrid, catalog
catalog.by_eptr2("mcp")                       # the PTF role in each ISO
df = USGrid().call("isone-da-lmp", "2026-10-01")
```

## Why the design looks like this

The report's findings set the shape. Four of them matter most.

1. **No US EPTR exists.** The data sits in four layers: seven ISO/RTO portals, federal
   agencies, open code and paid vendors. Each operator uses a different interface: REST
   with a key (PJM), files and JSON (MISO), a catalog and API (ERCOT), an FTP tree (SPP),
   one ZIP endpoint (CAISO), file paths (NYISO) and session-cookie CSV (ISO-NE).
2. **The fetch layer already exists.** `gridstatus` (BSD-3, v0.37.0) wraps all seven
   ISOs plus EIA in 527 `get_*` methods and is patched quickly; it fixed the 2026-11-01 ERCOT
   daylight-saving bug the same day. Writing another multi-ISO fetcher is the weakest
   option.
3. **The calculation layer is open ground.** eptr2 ships 54 cost functions on dated rule
   tables. No open US library has settlement calculators; the ones found are commercial
   (PowerCore, SettleCore).
4. **Vintages cannot be backfilled.** MISO deletes preliminary prices when finals appear,
   forecasts are overwritten, and corrections replace values. An as-of record has to start
   on the first day.

Licensing sets one more constraint. PJM forbids non-members from republishing data, MISO
and SPP forbid redistribution or commercial use without permission, and the hosted Grid
Status API forbids competing products. The safe structure is the one eptr2 already uses:
distribute code, and let each user fetch with their own key into their own storage.

## Architecture

```
            usgrid CLI  /  Python API  /  (later) MCP server and agent skills
                                   |
   catalog.yaml  ── one key per dataset: backend, timing, access, eptr2 role, lessons, pitfalls
                                   |
   client.USGrid.call(key, date, end, **params)
        |  error="raise" on ranges, empty frame = error, credential check
        v
   gridstatus (fetch, maintained upstream)      EIA via gridstatus      (later) PUDL Parquet
        |
        v
   ledger ── data/cache/usgrid/<key>/<fetched_at>.parquet + manifest.jsonl  (as-of queries)
        |
        v
   checks ── LMP identity, interval counts on DST days, duplicate revisions
   settlement ── pure formulas tied to dataset keys; later the dated rule tables
```

### Libraries and what each one is for

| Library | Role in usgrid | Why |
|---|---|---|
| `gridstatus` 0.37 | Fetch backend for all ISOs and EIA | BSD, broadest coverage, maintained; no storage layer, by design |
| `eptr2` 1.4 | Design reference, not a dependency | The interface to copy: `call(key)`, `list`/`search`/`describe`, CLI, MCP, skills, cost functions on dated rules |
| `gridstatusio` 0.16 | Not used | Hosted API terms forbid a competing product and treat data as trade secret; fine for private analysis only |
| PUDL | Planned backend for federal filings | EIA-860/923, EPA CEMS, FERC 714 and EQR as Parquet on anonymous S3; MIT code, CC-BY-4.0 data |
| `pandas`, `pyarrow` | Frames and ledger files | Parquet keeps types and is what PUDL uses |

### Catalog

`src/usgrid/catalog.yaml` is the US analogue of eptr2's path map: 48 keys across the seven
ISOs and EIA, named `<operator>-<dataset>`. Each entry records:

- backend: gridstatus class and method
- source feed name at the operator, e.g. PJM `da_hrl_lmps` or ERCOT `NP6-905-CD`
- resolution and publication timing
- access: `open`, `key`, `session` or `us-only`
- required environment variables
- the closest eptr2 key (`mcp`, `smp`, `rt-gen` and so on)
- lessons to read
- the pitfalls the report found

The eptr2 field is a role match, not a claim that the calculation is the same: for example,
an imbalance price (`mcp-smp-imb`) has no US counterpart at all.

A test checks every backend method against the installed gridstatus, so a rename upstream
fails CI instead of failing a user.

### Client

`USGrid.call` reads the method signature at run time, so a key works whether gridstatus
takes `date`, `date` and `end`, or nothing (a current snapshot). It adds three rules on top
of gridstatus:

- Ranges pass `error="raise"`. gridstatus' default `error="ignore"` drops failed days from a
  range silently.
- An empty frame raises `EmptyResult`. CAISO OASIS and the ERCOT API can return HTTP 200
  without rows, and rate limiting can look the same as "not yet published".
- Missing credentials raise before any request, naming the variable.

### Ledger

Every fetch can be stored with its fetch time, request parameters, row count, file hash
and library versions. `Ledger.as_of(key, at, **params)` returns the latest copy fetched at
or before `at`. Fetch time shows the data existed by then; it is not the publication time.
Where the source carries its own publish-time column (forecasts, ERCOT corrections), that
column is the authority. The ledger lives in `data/cache/usgrid/`, which is git-ignored,
because the data cannot be republished.

`usgrid snapshot run` stores a dated vintage of each dataset that loses earlier versions, and
`usgrid snapshot compare` pairs MISO's preliminary prices with the final ones.
[docs/usgrid-snapshots.md](usgrid-snapshots.md) has the plan, the keys and the scheduling
commands. Turning the daily schedule on is the owner's decision.

### Checks

Small invariants that teach how a file is built and catch broken fetches:

- `lmp_components`: LMP = energy + congestion + loss (+ GHG in CAISO). It held exactly
  on 28,968 ISO-NE rows on 2026-10-01. ERCOT publishes no components, so the check is skipped.
- `interval_counts`: rows per location per local market day against the clock. A fall-back
  day has 300 five-minute intervals; MISO keeps EST and always has 24 hours.
- `duplicates`: two revisions concatenated on the natural key.

### Calculation layer

`src/usgrid/settlement.py` starts with formulas from the field guides, each checked
against its worked example:

- two-settlement cash
- nodal price from shadow prices
- congestion rent and FTR payout
- hub average
- the PJM UCAP restatement, VRR curve maximum and reliability requirement
- capacity cost per MWh

They take plain numbers so they do not depend on any fetch path.

The full layer is the US version of eptr2's `costs.py`: a dated, cited rule table per
operator, with periods that switch on tariff dates the same way eptr2 switches
`pre_2026`, `26_01` and `26_02`. `usgrid.rules` holds the first ones, for PJM: two-settlement
energy and the balancing operating reserve credit (energy terms) reproduce published PJM
examples, and the day-ahead credit is marked unverified.
[docs/settlement-rules.md](settlement-rules.md) says what is covered. Known break dates:

| Date | Operator | Change |
|---|---|---|
| 2025-12-05 | ERCOT | RTC+B: co-optimized reserves, ORDC ended, storage as one ESR |
| 2025-12-12 | MISO | Data broker feeds JSON only |
| 2026-04-01 | SPP | Second balancing area `SWPW`; BAA joins every key |
| 2026-12-01 | PJM | RegUp/RegDn split, Data Miner 26.12 feeds |
| 2027-01-28 | ERCOT | NPRR1188 `EnergyBidCurve` |
| 2027-10-01 | Markets+ | Wave 1 go-live, separate portal |

The formulas themselves are already researched in `data/research_notes/EPTR benzeri ABD veri
sistemleri/10-` through `16-calc-*.md`, with corrections in `07-`, `17-` and `18-verification`.
The 13 dashboard calculators in `dashboard/labs/` carry tested values that a Python port
must reproduce.

## Live test, 2026-11-02

The first live run went through usgrid from this session's cloud container, after the owner
opened its network. Each key was fetched once with `--check`; fetched data stayed in local
scratch storage. PJM's API answered 401 (needs `PJM_API_KEY`) and EIA's API 403 (needs
`EIA_API_KEY`), so neither was tested.

| Key | Date | Rows | Locations | Checks |
|---|---|---:|---:|---|
| `isone-da-lmp` | 2026-11-01 | 30,175 | 1,207 | All pass; 25 hours on the fall-back day |
| `isone-rt-lmp-5min` | 2026-10-15 | 347,616 | 1,207 | All pass; hub HE18 mean $86.1692 = published $86.17 |
| `isone-rt-lmp-hourly` | 2026-10-15 | 27,761 | 1,207 | **Interval check fails**: hour ending 14 missing everywhere |
| `miso-da-lmp` | 2026-11-01 | 63,072 | 2,628 | All pass; 24 hours (EST all year) |
| `miso-rt-lmp-hourly-final` | 2026-10-28 | — | — | 404: final not yet published; latest final was 2026-10-27 |
| `caiso-da-lmp` | 2026-11-01 | 241,400 | 9,656 | All pass, including the GHG component |
| `nyiso-da-lbmp` | 2026-11-01 | 19,150 | 766 | All pass; served from `oasis-postings.prod.nysdi.com` |
| `spp-da-lmp` | 2026-11-01 | 40,500 | 1,620 | All pass |
| `ercot-spp` (DAM) | 2026-11-01 | 28,250 | 1,130 | No components published; duplicates and intervals pass |

The ISO-NE failure is real and sits at the source. Fetched through gridstatus' own request
function, `lmp_rt_prelim_20261015.csv` holds 23 hour-ending labels (14 absent) and
`lmp_rt_final_20261015.csv` holds all 24. gridstatus 0.37 reads the preliminary file for
every date, so its hourly real-time series can silently miss hours. The catalog entry now
says so; the 5-minute key reads final files.

### PJM without a key

PJM's API keys are not available to non-members (owner, 2026-11-02), so the `pjm-*` keys
cannot run for Tideseed today. gridstatus' `pjm.py` also embeds a key for PJM's own web
viewer; it must not be used. Two keyless routes cover most learning needs:

- **EIA-930 via PUDL** (CC-BY-4.0, nightly on anonymous S3): PJM hourly demand, day-ahead
  forecast, interchange and generation by fuel. Read 2026-11-02; data ran to 2026-09-05.
- **FERC EQR via PUDL**: sellers' filed transactions. In 2026 Q2 (151,747,687 rows), 40.4M are
  5-minute energy sales to PJM at 1,381 delivery points. At the 1,269 points named as buses
  (a kV level in the name), every one of 817,612 node-intervals with two or more sellers
  agreed to within $0.01, so bus lines are usable as PJM real-time 5-minute LMPs as settled.
  Zones, hubs and retail aggregates agree only 33.8% of the time (median spread $0.14) and
  should not be read as LMPs. Coverage is only the buses where some filer sold, and the data
  arrive about a quarter late. Streaming the PJM rows took 57 seconds; aggregate them in
  DuckDB, since pandas ran out of memory at 15 GB on 40M rows.

PJM's public pages (RPM auction reports, planning parameters, Monitoring Analytics reports)
answered without a key.

## Roadmap

| Phase | Deliverable | Done when |
|---|---|---|
| 0 (this slice) | Catalog, client, ledger, checks, settlement seed, CLI, tour | Tests pass offline; catalog verified against gridstatus 0.37 |
| 1 | First live day from a US network: one call per ISO, results recorded in the report | Each ISO's access row moves from secondary to live-tested |
| 2 | Daily snapshot job for vintage-losing datasets | A week of MISO prelim/final pairs in the ledger |
| 3 | Dated rule tables: PJM and MISO two-settlement, uplift, FTR funding | Each rule cites a tariff section and reproduces a published example |
| 4 | PUDL backend for EIA-860/923, CEMS, FERC 714 and EQR | Newark Energy Center reconciliation from the report reproduces |
| 5 | MCP server and agent skills, mirroring eptr2's | An agent can list, describe, call and settle through MCP |

## Open questions

- Should a US runner be used for live tests and snapshots? The report leaves this to the
  owner, after reading each operator's terms.
- Should usgrid stay in this repo or move next to eptr2 when it outgrows learning use? The
  package has no imports from `kb`, so it can move without changes.
- Which settlement rules come first? PJM has the deepest documentation; ERCOT is the most
  different from the rest.
