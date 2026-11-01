---
type: system
title: Conventions
aliases: []
status: solid
created: 2026-11-01
updated: 2026-11-01
sources: []
---

How this vault is organized. The full specification is `docs/architecture.md`.

## Where Things Live

| Folder | Holds | Written by |
|---|---|---|
| `00 Atlas` | Maps of content and learning paths | Agents and people |
| `10 Concepts` | One idea per note | Agents and people |
| `20 Markets` | ISOs, RTOs, hubs, benchmarks, basins | Agents and people |
| `30 Actors` | Agencies, companies, organizations, people | Agents and people |
| `40 Rules and Events` | Laws, orders, court cases, dated incidents | Agents and people |
| `50 Insights` | Cross-source theses and debates | Agents and people |
| `60 Playbooks` | Step-by-step analysis guides | Agents and people |
| `70 Field Guides` | Long-form deep research by pillar | Agents and people |
| `80 Library` | One note per source, plus transcripts | `kb render` |
| `90 System` | Index, log, templates, dashboards | `kb` and people |

Notes marked `generated: true` are owned by `kb render`. Hand edits to them are overwritten.
Change the source data or the renderer instead.

## Status

- `seed`: a placeholder holding a definition at most
- `draft`: written, not yet checked
- `solid`: checked against its sources
- `verified`: key claims checked against primary sources

## Citations

Every non-obvious claim links to its source.

- Podcast claims link to a transcript block, for example
  `[[Volts 2024-05-22 Title (Transcript)#^t001234|Volts 12:34]]`.
- Paper claims link to the source note and give the page.
- External facts use a Markdown link to the primary document.

Time-sensitive notes carry `as_of`. Treat anything older than six months as possibly stale.

## Reading the Evidence

Podcast quotes are verbatim and machine-checked against the transcript. Speakers still make
mistakes, promote their own interests, and go out of date. A quote proves that someone
said it, not that it is true. Each show note records the show's perspective.
