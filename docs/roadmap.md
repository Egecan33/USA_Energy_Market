# Roadmap

Written 2026-11-10. This is a plan, not a record: nothing below is built unless the
[status board](../README.md#where-the-build-stands) or `AGENTS.md` says so. Each item names how it will be
checked, because the project's rule holds here too: a result counts once it reproduces a published
number or passes a test.

Five lanes feed each other. Sources become evidence, evidence becomes lessons, `usgrid` brings live
market data, and the tools in the products lane turn that data into decisions people would pay for.

| Lane | Goal | Built on |
|---|---|---|
| 1. Market data library | `usgrid` becomes a pip-installable, eptr2-style client for every US market | `src/usgrid/`, `gridstatus`, PUDL |
| 2. Products and analytics | Tools that find value: storage arbitrage, congestion, capacity, spreads | Lane 1 plus the calculators |
| 3. Lessons and UI | A hosted, live dashboard whose key claims are checked against primary documents | `dashboard/`, field guides |
| 4. Podcast and document pipeline | Fresh sources every week, scored predictions | `src/kb/`, ASR, mining gate |
| 5. Knowledge and agents | Ask the knowledge base a question and get a cited answer | Evidence store, search index |

## Now: November to December 2026

| Lane | Item | Done when |
|---|---|---|
| 1 | PUDL backend for EIA-930 and FERC EQR, so PJM data comes without a member key (done 2026-12-28) | PJM hourly load and EQR prices load and match a published day |
| 1 | EIA API key wiring and a daily snapshot of datasets that lose old versions (built 2026-12-28; the schedule is not switched on) | A snapshot ledger under `data/cache/usgrid/` with dated vintages |
| 3 | Primary-source audits of the lessons (#3): 70 of 71 verified on 2026-12-28; `muzayedesiz-yeterlilik` waits for a CPUC document | Lessons move from `draft` to `verified` one by one |
| 4 | Mine the 283 documents left in `kb mined todo` (all 1,455 selected episodes done 2026-12-28), each batch with a second reading | `kb mined validate --all` passes |
| 4 | Weekly feed sync and ASR as a scheduled job | New episodes reach the vault without a manual run |

## Q1 2027: settlement and the first products

| Lane | Item | Done when |
|---|---|---|
| 1 | Settlement rule tables in `src/usgrid/rules/`: PJM energy and uplift, MISO, SPP and ISO-NE energy and make-whole, and ERCOT, NYISO and CAISO energy rules are in for all seven markets (2026-12-28); lost opportunity cost, and make-whole in NYISO, CAISO and ERCOT real time, are next | Each rule reproduces a published PJM example as a test |
| 1 | Publish `usgrid` to PyPI with docs and the learning tour | `pip install usgrid` runs `usgrid tour` |
| 2 | Battery arbitrage backtester: day-ahead and real-time energy plus ancillary services, by node (energy done 2026-12-28; ancillary services are open) | A dispatch optimizer replays a historical year and matches a hand-checked day |
| 2 | Day-ahead to real-time spread monitor across ISOs | Spread distributions by node and hour, refreshed daily |
| 3 | Host the dashboard on GitHub Pages | A public URL serves the English lessons and calculators |

## Q2 2027: congestion, capacity and live data

| Lane | Item | Done when |
|---|---|---|
| 2 | FTR/CRR congestion analytics: auction prices against realized congestion, by path | Reproduces published PJM FTR auction results row by row |
| 2 | Capacity auction model from the VRR curves already in the calculators | Re-derives a cleared PJM BRA price from published parameters |
| 2 | Spark spread and heat-rate call valuation for gas plants and tolls | Matches the worked example in the spark-spread lesson |
| 3 | Live panels in lessons fed by `usgrid` (today's LMPs, reserve prices, gas basis) | Each panel shows its source and as-of time |
| 4 | Speaker labels in machine transcripts and real timing for the 27 Columbia placeholders | Citations open at the right second; mined `at` values migrated |

## Second half of 2027: intelligence and reach

| Lane | Item | Done when |
|---|---|---|
| 2 | Interconnection queue and large-load tracker (data centers, ERCOT large loads) | Queue snapshots over time with withdrawal rates by technology |
| 2 | Price and load forecasting baselines per ISO, scored in public | Forecast error reported against a naive baseline |
| 2 | Weekly market brief generated from new evidence and live data | Every number in a brief links to a source or a dataset |
| 4 | Prediction scoreboard: forecasts mined from podcasts, scored when the date arrives | Each prediction has an outcome, a source and a score |
| 5 | A question-answering agent and an MCP server over evidence, search and `usgrid` | Answers cite transcript blocks, paper pages or datasets |
| 5 | A contradiction tracker that puts sources that disagree side by side | Concept notes list the open disputes with dates |

## Ground rules that do not change

- Paywalls and DRM are never bypassed. Fetched market data is used, not republished.
- The public copy never carries third-party transcripts or full paper text (`scripts/publish-public.sh`).
- Products are analytics and education. Nothing here is investment advice, and every model states
  its assumptions and the period it was tested on.
