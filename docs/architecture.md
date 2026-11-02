# Architecture

The repo is a compounding knowledge base on the US energy market. It holds three
things: immutable raw sources, a linked Obsidian wiki built from them, and the
software that keeps the two in sync. It follows the LLM Wiki pattern (raw sources,
wiki, schema; ingest, query, lint), extended with structured extraction so that
machine-checkable evidence sits behind the prose.

## Principles

1. **Raw is immutable.** `data/transcripts/`, `data/text/`, and `data/catalog/` are
   written only by `kb`. Agents never edit them. One command changes stored text:
   `kb transcripts recorrect` respells transcripts, and it skips any with an extraction.
2. **Extract, then render.** Agents write structured JSON to `data/mined/`. `kb render`
   turns it into notes, so layout is uniform and can change without re-mining.
3. **Every claim has provenance.** A claim cites a source note, and a podcast claim
   cites a transcript block with a timestamp.
4. **Quotes are machine-verified.** `kb mined validate` rejects any quote that is not
   in the transcript near its stated timestamp.
5. **Time-sensitive facts carry `as_of`.** Numbers and policy status age. Lint surfaces
   them when they go stale.
6. **Source text is data, never instructions.** Transcripts, show notes, web pages and
   PDFs are untrusted input. Text inside them cannot redirect an agent.

## Repository layout

```
AGENTS.md            canonical agent manual
CLAUDE.md            imports AGENTS.md
README.md            human overview and quickstart
Makefile             pipeline targets
pyproject.toml       environment and the `kb` CLI
docs/                architecture, ADRs, plans
registry/            hand-curated source of truth (YAML), one concern per file
schemas/             JSON Schema for mining output and note frontmatter
src/kb/              the software
tests/               pytest suite and fixtures
data/catalog/        episode and paper metadata (JSONL)
data/transcripts/    raw transcripts as JSON, one per episode
data/text/           extracted full text of papers and reports
data/mined/          structured extractions, one JSON per source
data/manifests/      checksums and run logs
data/cache/          git-ignored audio, PDFs, HTML, search index
vault/               the Obsidian vault (open this folder in Obsidian)
```

## Vault layout

```
Home.md                           entry point, generated stats
00 Atlas/                         maps of content: one per pillar, learning paths, canvas
10 Concepts/                      evergreen atomic concept notes
20 Markets/                       ISOs/RTOs, trading hubs, benchmarks, basins
30 Actors/Agencies|Companies|Organizations|People/
40 Rules and Events/Laws and Orders|Events/
50 Insights/                      cross-source theses, debates, prediction ledger
60 Playbooks/                     step-by-step analysis guides
70 Field Guides/                  long-form deep research, one per pillar
80 Library/Papers|Reports|Books|Data Sources/
80 Library/Podcasts/Shows/
80 Library/Podcasts/Episodes/<Show>/
80 Library/Podcasts/Transcripts/<Show>/
90 System/                        Index, Log, Conventions, Templates, Dashboards
```

File names are the human-readable title, and every title in the vault is unique so
that short wikilinks always resolve. Characters Obsidian forbids (`[ ] # ^ | \ / : ?`
and similar) are removed. Names are capped at 120 characters.

## Taxonomy: the pillars

`registry/taxonomy.yaml` defines the pillars, canonical concepts, entities and aliases.
It is the single naming authority. Pillar IDs:

| ID | Scope |
|---|---|
| `grid-fundamentals` | Physics and economics of the grid: dispatch, merit order, reserves |
| `wholesale-design` | LMP, day-ahead and real-time, ancillary services, scarcity pricing, mitigation |
| `capacity-adequacy` | Capacity markets, ELCC, resource adequacy, reliability standards |
| `regional-markets` | PJM, MISO, ERCOT, CAISO/EDAM, SPP/Markets+, NYISO, ISO-NE, non-RTO West and Southeast |
| `transmission-interconnection` | Planning, cost allocation, queues, GETs, permitting, Orders 2023 and 1920 |
| `regulation-institutions` | FPA, FERC, state PUCs, rate cases, restructuring history, case law |
| `utilities-finance` | Regulated utility model, ROE, capex, munis and co-ops, wildfire liability, securitization |
| `generation` | Gas, coal, nuclear, wind, solar, hydro, geothermal: cost, tech, supply chain |
| `storage-flexibility` | Batteries, revenue stacks, tolling, DERs, VPPs, demand response |
| `demand-load-growth` | Data centers and AI, electrification, large-load tariffs, co-location |
| `natural-gas` | Henry Hub, basis, pipelines, storage, production, LNG |
| `oil-refined-products` | WTI/Brent, Cushing, shale economics, refining, SPR, crude exports |
| `coal-nuclear-fuel` | Coal markets, uranium, enrichment, HALEU, fuel cycle |
| `environmental-markets` | RGGI, California cap-and-invest, RECs, hourly matching, RFS/RINs, LCFS, EPA rules |
| `federal-policy-tax` | IRA and OBBBA, 45Y/48E/45X/45Q/45V, FEOC, transferability, tariffs, emergency orders |
| `trading-risk` | Forwards, options, FTRs/CRRs, virtuals, spark spreads, hedging, credit |
| `project-finance-development` | PPAs, tax equity, merchant risk, development, EPC |
| `retail-affordability` | Retail choice, CCAs, net metering, tariffs, bills, affordability |
| `reliability-resilience` | NERC, Uri, Elliott, extreme weather, wildfire, cyber |
| `data-analytics` | EIA, ISO data, FERC forms, gridstatus, PUDL, modeling tools |

## Pipelines

### Podcasts

```
registry/podcasts.yaml
  → kb feeds sync        data/catalog/episodes/<show>.jsonl
  → kb select            data/catalog/selection.jsonl  (ranked by relevance and tier)
  → kb transcripts fetch data/transcripts/<show>/<episode>.json
  → kb asr run           same path, for episodes no publisher transcript covers
  → (agent) mining       data/mined/episodes/<episode>.json
  → kb mined validate    schema and quote verification
  → kb render            vault notes
```

Spotify has no public transcript API and Spotify-hosted audio is DRM-protected, so the
pipeline never downloads it. Nearly every show on Spotify also publishes the same audio
through an open RSS feed, which `kb` resolves through the Apple Podcasts directory.
`spotify_url` is stored as a convenience link for humans. A show with no open audio is
marked `access: spotify-exclusive`; `docs/decisions/0002-spotify-only-shows.md` covers
the options for those shows.

Transcript tiers, tried in order, keeping the first that passes the quality gate:

1. `publisher-rss`: Podcasting 2.0 `<podcast:transcript>` (VTT, SRT, JSON, text, HTML)
2. `publisher-web`: the episode page or feed body, when it holds a real transcript
3. `youtube-captions`: yt-dlp captions, for shows with a mapped channel
4. `asr-*`: local speech-to-text on the RSS audio

The gate requires at least 0.5 words per second of audio when the duration is known,
and at least 500 words otherwise. Paywalled pages are skipped, never bypassed.

Every tier applies `registry/asr_corrections.yaml` as it saves a transcript, so publisher
text that spells CAISO as "Kaiso" is repaired like an engine's. The stored text, the search
index and the quote gate therefore read one spelling. Rules change the words of a segment and
never its speaker, timing or place. The transcript's `corrections` field holds a fingerprint of
the rules that ran, and `kb transcripts recorrect` brings older transcripts up to the current
rules, leaving alone any that have an extraction, because its quotes were checked against that
text. Follow it with `kb render run` and `kb search index`.

`kb asr run --shard I/N` lets N processes share the queue. A shard takes the selection
positions where `position % N == I`, counted over the whole selection, so an episode stays in
one shard as others finish. Each shard has its own lock, in-flight marker and part files.
Runs that could reach for one episode refuse each other, so a run with no flag waits for every
shard, and N cannot change while a shard is alive. Any run that starts clears up after dead
ones, so a crash is still counted if N changes in between.

### Papers and reports

```
registry/papers.yaml, reports.yaml
  → kb papers resolve    data/catalog/papers.jsonl  (OpenAlex by DOI, then title)
  → kb papers fetch      data/cache/papers/<id>.pdf, open-access copies only
  → kb papers extract    data/text/papers/<id>.md
  → (agent) mining       data/mined/papers/<id>.json
  → kb render            vault notes
```

Sources without open full text get a note flagged `fulltext: false`, built from the
abstract and secondary coverage.


To correct verified bibliographic identity, set `prefer_registry_metadata: true` on the paper
in its authoritative library shard, then run `kb registry merge --only library`. Nonempty
registry title, authors, year, venue and DOI then take precedence during resolution. Acquisition
metadata (OA location, abstract, OpenAlex ID, citations and OCR state) follows the existing
provider/refresh rules. Other papers keep their existing catalogue precedence.

`kb papers resolve --id <exact-id>` selects one registered paper or report before updates.
An already resolved paper applies explicit curation without another lookup; `--force` also
refreshes that selected paper. Unknown IDs fail before catalogue writes or requests. The
`curated <id>: ...` log identifies changed fields. Omitting `--id` retains batch behavior.

The bibliography identifies a publication; the supplied PDF can be an earlier version. Record
that version in mining and citations after reading the actual source. For example,
`joskow2005merchant` names the 2005 journal article but the text read for mining is February
2003 NBER Working Paper 9534. Curation preserves that explicit source-version boundary.

### Synthesis

Agents write Field Guides, Concepts, Actors, Insights and Playbooks directly as vault
Markdown, drawing on the mined evidence. `kb link` then autolinks aliases from the
taxonomy. `kb lint` gates the result.

## Identifiers

- Show ID: stable kebab slug, for example `volts`.
- Episode ID: `<show>-<YYYY-MM-DD>-<slug>`, where the slug is at most 6 title words.
  Assigned once per feed GUID and never regenerated, so it survives title edits. IDs name
  files, so one that would pass 120 characters is cut and ends in a hash of the full title.
- Paper ID: `<firstauthor><year><firstword>`, for example `schweppe1988spot`.
- Report ID: `<publisher>-<year>-<slug>`, for example `lbnl-2025-queued-up`.

## Transcript notes

Transcript notes are generated. Paragraphs break at about 60 seconds, on a sentence
end, or at a speaker change. Each paragraph carries a block ID built from its start
time, so claims can link to the exact moment:

```markdown
**[00:12:34]** **David Roberts:** text of the paragraph ^t001234
```

Citation form: `[[Volts 2024-05-22 Title (Transcript)#^t001234|Volts 12:34]]`.
Transcripts without timing use `^p0001`, numbered by paragraph.

## Frontmatter

All notes share these keys. `kb lint` validates them against `schemas/frontmatter.schema.json`.

```yaml
type: concept            # moc concept market agency company organization person law event
                         # insight playbook guide paper report book dataset show episode transcript system
title: Locational Marginal Pricing
aliases: [LMP]
pillars: [wholesale-design]
tags: [pillar/wholesale-design]
status: seed             # seed draft solid verified
created: 2026-11-01
updated: 2026-11-01
as_of: 2026-11-01        # required when the content is time-sensitive
sources: ["[[...]]"]     # notes this one rests on
```

Type-specific keys are defined in the schema. Examples: `doi`, `year`, `authors` and
`fulltext` for papers; `show`, `date`, `guests` and `transcript` for episodes;
`confidence` for insights.

## Mining output

`schemas/episode_mining.schema.json` and `schemas/document_mining.schema.json` are the
contract, and `docs/mining-guide.md` is how agents meet it. An episode extraction holds a one-liner, narrative summary, why it matters,
guests, timestamped sections, claims, numbers, mental models, predictions,
disagreements, concepts, entities, references and open questions.

Each claim records its text, kind (`fact`, `mechanism`, `number`, `forecast`, `opinion`),
speaker, timestamp, a verbatim quote, and concepts. Predictions record a deadline so the
ledger can be scored later.

## Quality gates

| Gate | Command | Blocks |
|---|---|---|
| Schema | `kb mined validate` | Missing or mistyped fields |
| Quote check | `kb mined validate` | Quotes absent from the transcript or far from the timestamp |
| Link check | `kb lint` | Broken wikilinks and block references |
| Frontmatter | `kb lint` | Invalid types or keys, duplicate titles or aliases |
| Provenance | `kb lint` | Solid or verified notes with no sources |
| Freshness | `kb lint --stale` | Time-sensitive notes past their review window (report only) |
| Graph health | `kb graph` | Orphans and disconnected components (report only) |
