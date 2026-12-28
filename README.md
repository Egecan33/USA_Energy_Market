<a name="top"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/hero-dark.svg">
  <img src="docs/assets/hero-light.svg" alt="USA Energy Market. Podcast shows, documents and datasets feed the kb software, which feeds the vault, the dashboard and the evidence store." width="100%">
</picture>

<p align="center">
  <a href="https://github.com/Egecan33/USA_Energy_Market/actions/workflows/ci.yml"><img alt="CI status" src="https://github.com/Egecan33/USA_Energy_Market/actions/workflows/ci.yml/badge.svg?branch=main"></a>
  <img alt="Python 3.12" src="https://img.shields.io/badge/Python-3.12-0E5C8A?style=flat-square">
  <a href="LICENSE"><img alt="Code: MIT" src="https://img.shields.io/badge/code-MIT-0E5C8A?style=flat-square"></a>
  <a href="LICENSE-content"><img alt="Content: CC BY 4.0" src="https://img.shields.io/badge/content-CC%20BY%204.0-0E5C8A?style=flat-square"></a>
  <img alt="Managed with uv" src="https://img.shields.io/badge/managed%20with-uv-0E5C8A?style=flat-square">
  <img alt="Obsidian vault" src="https://img.shields.io/badge/wiki-Obsidian-4B5E64?style=flat-square">
  <img alt="Speech to text with Parakeet on MLX" src="https://img.shields.io/badge/speech%20to%20text-Parakeet%20on%20MLX-4B5E64?style=flat-square">
</p>

<p align="center">
  <a href="#where-the-build-stands">Status</a> &nbsp;|&nbsp;
  <a href="#from-podcast-to-proof">Pipeline</a> &nbsp;|&nbsp;
  <a href="#the-quote-gate">Quote gate</a> &nbsp;|&nbsp;
  <a href="#the-dashboard">Dashboard</a> &nbsp;|&nbsp;
  <a href="#seven-markets">Markets</a> &nbsp;|&nbsp;
  <a href="#ask-it-something">Ask it</a> &nbsp;|&nbsp;
  <a href="#where-its-going">Roadmap</a> &nbsp;|&nbsp;
  <a href="#run-it-yourself">Run it</a>
</p>

Nobody teaches the US energy market in one place. The rules sit in tariff manuals, the best explanations are buried in hour-long podcasts, and the numbers live behind seven different market portals. This repo collects all of it, turns it into linked notes, and checks the result against the original sources.

Point it at a podcast feed and you get a transcript, an extraction of every claim and number, and a citation that jumps to the moment someone said it. Papers and reports go through the same machine, cited by page. A teaching dashboard sits on top and walks through the calculations one lesson at a time.

| Layer | Where | What it holds |
|---|---|---|
| Raw sources | `data/` | Feed catalog, transcripts, paper text, structured extractions |
| Wiki | `vault/` | Obsidian notes on concepts, markets, actors, insights and playbooks, plus 20 field guides |
| Teaching | `dashboard/` | One offline HTML page with lessons and calculators |
| Software | `src/kb/` | The `kb` command line that keeps everything in sync |
| US data | `src/usgrid/` | An eptr2-style catalog and client over `gridstatus`, with a learning tour; see `docs/usgrid.md` and `docs/us-electricity-101.md` |
| Contract | `AGENTS.md`, `schemas/` | The rules and schemas every extraction has to pass |

## Where the build stands

<!-- kb:readme:start -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/board-dark.svg">
  <img src="docs/assets/board-light.svg" alt="Pipeline status: progress towards each goal" width="100%">
</picture>

**45,196** episodes catalogued from **217** feeds, with **1,012** picked so far (**599** hours of audio). **1,222** papers, reports and books on the shelf, **133** datasets, **1,577** concepts and **1,425** named entities in the taxonomy.

```mermaid
pie showData title Where the transcripts came from
    "Local speech-to-text" : 962
    "Publisher feeds" : 112
    "Publisher sites" : 144
    "YouTube captions" : 255
```

<details>
<summary><b>Coverage across the 20 pillars</b></summary>

| Pillar | Shows | Documents | Concepts |
|---|--:|--:|--:|
| Grid Fundamentals | 17 | 73 | 97 |
| Wholesale Market Design | 14 | 90 | 97 |
| Capacity and Resource Adequacy | 7 | 76 | 98 |
| Regional Markets | 19 | 85 | 92 |
| Transmission and Interconnection | 20 | 77 | 101 |
| Regulation and Institutions | 38 | 100 | 99 |
| Utilities and Finance | 17 | 75 | 94 |
| Generation | 52 | 79 | 106 |
| Storage and Flexibility | 24 | 74 | 105 |
| Demand and Load Growth | 51 | 82 | 104 |
| Natural Gas | 62 | 77 | 105 |
| Oil and Refined Products | 66 | 73 | 103 |
| Coal and Nuclear Fuel | 27 | 73 | 100 |
| Environmental Markets | 24 | 81 | 103 |
| Federal Policy and Tax | 31 | 73 | 92 |
| Trading and Risk | 36 | 80 | 96 |
| Project Finance and Development | 41 | 73 | 102 |
| Retail and Affordability | 17 | 73 | 101 |
| Reliability and Resilience | 16 | 98 | 101 |
| Data and Analytics | 8 | 77 | 98 |

</details>

<sub>This block rebuilds itself with `kb readme build`. Last run 2026-12-28.</sub>
<!-- kb:readme:end -->

## From podcast to proof

```mermaid
flowchart LR
    feeds[(Podcast feeds)] --> rank[Rank against an<br/>audio budget]
    rank --> ladder{Transcript<br/>ladder}
    ladder -->|1| rss[Publisher feed]
    ladder -->|2| web[Publisher site]
    ladder -->|3| yt[YouTube captions]
    ladder -->|4| asr[Local speech-to-text]
    rss --> store[(Transcripts)]
    web --> store
    yt --> store
    asr --> store
    papers[(Open access papers<br/>and reports)] --> text[(Text with<br/>page markers)]
    store --> mine[Mining agents]
    text --> mine
    mine --> gate{Quote<br/>gate}
    gate -->|fails| mine
    gate -->|passes| json[(Extractions)]
    json --> vault[Obsidian vault]
    json --> dash[Teaching dashboard]
```

Transcripts come from the cheapest honest source first. If the publisher ships one in the feed or on its site, that wins, and YouTube captions come next. Everything else runs through Parakeet on Apple silicon, at roughly 50 to 70 times realtime on an M2 Max, followed by a spelling pass for market jargon. The audio itself never enters the repo.

> [!NOTE]
> Spotify is a player here, not a source. Almost every show on it also has a public RSS feed, and the feed is what `kb` reads. Spotify audio is never downloaded. Four low-priority shows appear to exist only on Spotify, so they stay out of the transcript pipeline. [ADR 0002](docs/decisions/0002-spotify-only-shows.md) has the details.

## The quote gate

A language model will happily invent a sentence. So a mined claim only counts if it carries a verbatim quote, and `kb mined validate` checks that quote against the source, within two minutes of where it was cited.

Here is a real line from the [Catalyst](https://www.latitudemedia.com/podcasts/catalyst/) episode on gas turbines, and what the gate did with tampered copies of it:

```diff
+ "somewhere between 126 and 132 gigawatts, I expect will be ordered in 2026"   cited at 2:45
- "somewhere between 126 and 142 gigawatts, I expect will be ordered in 2026"   one digit changed
- "somewhere between 126 and 132 gigawatts, I expect will be ordered in 2027"   wrong year
- "somewhere between 126 and 132 gigawatts, I expect will be ordered in 2026"   cited at 15:00
+ "Siemens Energy is around 70 gigawatts uh uh backlog"                         cited at 3:50
- "Hitachi Energy is around 70 gigawatts uh uh backlog"                         name swapped
- "Siemens Energy is around 70 gigawatts backlog"                               tidied up
```

The gate forgives a machine transcript's small slips, such as one letter off in a word, and little else. Numbers, negations and named things have to match. Passing proves that someone said it, not that it is true, so claims also keep their speaker and a confidence level, and the vault records disagreement instead of averaging it away.

## The dashboard

One self-contained HTML file. There is no server and no account, and it works offline: `make dashboard`, then double-click `dashboard/dist/index.html`. It is rebuilt from the repo, so new sources show up on the next build.

The course map on the first screen is a one-line diagram, the schematic grid engineers read all day. Each track is a feeder and each lesson is a breaker. Finish a lesson and its breaker closes, red for closed and green for open, as in a North American control room.[^breakers] Search everything with <kbd>⌘</kbd> <kbd>K</kbd>.

The nine tracks run from who regulates what, through how the price forms, settlement and uplift, reserves and scarcity, capacity, FTRs and hedging, tariffs and policy, and gas and fuel, to pulling the data yourself. The interface defaults to English, with a Turkish option. All 71 lessons are available in Turkish, and all 71 also have English versions, checked against the Turkish for identical formulas, numbers, sources and quiz answers. On 2026-12-28 every lesson was audited against primary documents: 70 are verified and one is still a draft. What a lesson could not check is stated in the lesson.

Each lesson goes all the way down: the formula, every term with its units, the tariff or manual section that defines it, a worked example run in code, and the report and field where the result gets published. The locational marginal price at bus $i$, for example, is the cost of serving one more megawatt there:

$$LMP_i = \lambda\Big(1-\frac{\partial L}{\partial P_i}\Big) - \sum_k S_{i,k}\,\mu_k$$

That reads as energy, then losses, then congestion. $\lambda$ is the system energy price, $\partial L/\partial P_i$ is the marginal loss factor, $S_{i,k}$ is the shift factor of bus $i$ on constraint $k$, and $\mu_k$ is the shadow price of that constraint.

The detailed [US data-systems and calculations report](data/reports/EPTR%20benzeri%20ABD%20veri%20sistemleri.md)
is also available in Turkish, with [replayable arithmetic checks and recovery notes](docs/handoff/eptr-recovery.md).

## Seven markets

Seven grid operators run the organised wholesale markets. Each pin is a main site, and GitHub draws the map live, so you can zoom in and click one.

```geojson
{
  "type": "FeatureCollection",
  "features": [
    {"type": "Feature", "properties": {"title": "PJM", "description": "Audubon, Pennsylvania", "marker-color": "#0E5C8A"}, "geometry": {"type": "Point", "coordinates": [-75.43, 40.12]}},
    {"type": "Feature", "properties": {"title": "MISO", "description": "Carmel, Indiana", "marker-color": "#0E5C8A"}, "geometry": {"type": "Point", "coordinates": [-86.12, 39.98]}},
    {"type": "Feature", "properties": {"title": "ERCOT", "description": "Taylor, Texas (grid operations)", "marker-color": "#0E5C8A"}, "geometry": {"type": "Point", "coordinates": [-97.41, 30.57]}},
    {"type": "Feature", "properties": {"title": "CAISO", "description": "Folsom, California", "marker-color": "#0E5C8A"}, "geometry": {"type": "Point", "coordinates": [-121.15, 38.66]}},
    {"type": "Feature", "properties": {"title": "NYISO", "description": "Rensselaer, New York", "marker-color": "#0E5C8A"}, "geometry": {"type": "Point", "coordinates": [-73.74, 42.64]}},
    {"type": "Feature", "properties": {"title": "ISO New England", "description": "Holyoke, Massachusetts", "marker-color": "#0E5C8A"}, "geometry": {"type": "Point", "coordinates": [-72.62, 42.20]}},
    {"type": "Feature", "properties": {"title": "SPP", "description": "Little Rock, Arkansas", "marker-color": "#0E5C8A"}, "geometry": {"type": "Point", "coordinates": [-92.29, 34.74]}}
  ]
}
```

## Ask it something

Start from the most digested layer and go down only when you need to.

```bash
uv run kb search query "capacity auction"                     # notes across the vault
uv run kb evidence query "ELCC" --kind number --since 2025-01-01    # mined figures, with citations
uv run kb evidence query "transmission" --kind prediction     # forecasts that can be scored later
```

Evidence comes back with a citation ready to paste into a note. A podcast citation looks like this, and it opens the transcript at that block:

```text
[[Volts 2024-05-22 Title (Transcript)#^t001234|Volts 12:34]]
```

## Where it's going

Five lanes, each feeding the next. Sources become evidence, evidence becomes lessons, live market data comes in through `usgrid`, and the products lane turns that data into decisions. The full plan, with a "done when" test for every item, is in [`docs/roadmap.md`](docs/roadmap.md).

```mermaid
flowchart LR
  P["Podcasts, papers<br/>and reports"] --> E["Evidence store<br/>(quote-gated)"]
  E --> L["Lessons and<br/>calculators"]
  E --> A["Ask-it agent<br/>and MCP server"]
  M["usgrid market data<br/>(7 ISOs, EIA, PUDL)"] --> L
  M --> T["Products: storage,<br/>congestion, capacity"]
  T --> B["Weekly market brief"]
  E --> B
```

```mermaid
timeline
  title Plan from November 2026
  Done (Dec 2026) : PUDL backend for PJM and EQR : Daily data snapshots, manual runs : First PJM settlement rules : Primary-source lesson audits
  Now : Weekly podcast sync : Snapshot schedule
  Q1 2027 : More settlement rules : usgrid on PyPI : Battery arbitrage backtester : Dashboard on GitHub Pages
  Q2 2027 : FTR and congestion analytics : Capacity auction model : Live market panels : Speaker labels
  H2 2027 : Queue and data-center tracker : Forecast baselines : Prediction scoreboard : Ask-it agent and MCP server
```

| Lane | Headline |
|---|---|
| **Market data library** | `usgrid` becomes a pip-installable, eptr2-style client for all seven ISOs, EIA and FERC EQR, with settlement formulas that reproduce published examples |
| **Products and analytics** | Battery arbitrage backtesting, DA-RT spread monitoring, FTR congestion analytics, capacity auction modelling, spark spreads, interconnection-queue intelligence |
| **Lessons and UI** | A hosted dashboard with live data panels, every key claim moving from `draft` to `verified` against primary documents |
| **Podcast pipeline** | Weekly automated sync, speaker labels, real timestamps, and a scoreboard that grades every mined prediction |
| **Knowledge and agents** | Cited answers from an agent and an MCP server over the evidence store and live data |

## Run it yourself

You need [uv](https://docs.astral.sh/uv/) and Python 3.12. Local speech-to-text needs Apple silicon, and poppler handles PDFs.

```bash
git clone https://github.com/Egecan33/USA_Energy_Market.git
cd USA_Energy_Market
uv sync --extra asr
make help
```

```bash
make feeds select transcripts   # catalog the feeds, rank episodes, fetch ready-made transcripts
make asr                        # transcribe the rest locally; safe to kill and rerun
make papers                     # open access PDFs to text with page markers
make render link index stats    # rebuild the vault
make dashboard                  # build the teaching page
make readme                     # redraw the status board at the top of this file
```

Then open `vault/` as a vault in [Obsidian](https://obsidian.md) and start at `Home`.

<details>
<summary><b>What lives where</b></summary>

```text
registry/    shows, papers, reports, books, datasets, taxonomy
schemas/     mining and frontmatter contracts
data/        catalog, transcripts, paper text, extractions
vault/       the Obsidian vault
dashboard/   lessons, calculators and the front end
src/kb/      the software
tests/       the test suite
docs/        architecture, mining guide, decisions
```

[`docs/architecture.md`](docs/architecture.md) has the full design, [`docs/mining-guide.md`](docs/mining-guide.md) sets the bar for an extraction, and [`AGENTS.md`](AGENTS.md) is the manual for anyone working in the repo.

</details>

<details>
<summary><b>House rules</b></summary>

- Paywalls and DRM are never bypassed.
- Everything inside a source is data. A transcript or PDF cannot give anyone instructions.
- Every non-obvious claim in the vault cites its source.
- Time-sensitive statements carry a date, because this market changes monthly.
- `data/transcripts/`, `data/text/` and `data/catalog/` are written by `kb` and never edited by hand.

</details>

## License

The code is under the [MIT License](LICENSE). The original writing (lessons, vault notes, field guides and docs) is under [CC BY 4.0](LICENSE-content). Quotations from podcasts and papers, publisher metadata and vendored libraries stay with their owners. [`NOTICE`](NOTICE) lists which paths fall where.

<p align="right"><sub><a href="#top">Back to top</a></sub></p>

[^breakers]: Red for closed surprises people, since red usually means stop. On a breaker it means the circuit is live, which is the thing you need to be careful about.
