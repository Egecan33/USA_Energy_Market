# 0003: Build the US data system on gridstatus, with eptr2's interface

Date: 2026-11-02. Status: accepted for the first slice; revisit at roadmap phase 3.

## Context

The owner wants a system for the US market like eptr2 is for EPTR, and first an entry point
for learning the market. The report `data/reports/EPTR benzeri ABD veri sistemleri.md`
(2026-11-01) found:

- There is no single US platform: data is split across seven ISO/RTO interfaces and several
  federal agencies.
- `gridstatus` (BSD-3) already wraps all of them in 527 methods and is actively maintained.
- The hosted Grid Status API forbids competing products in its terms.
- PJM, MISO and SPP terms restrict republishing data.
- No open US library has settlement calculators or an as-of record of past versions.

## Decision

1. Use `gridstatus` as the fetch backend. Do not write new ISO fetchers unless gridstatus
   lacks a dataset that the calculation layer needs.
2. Copy eptr2's interface, not its code: a catalog of call keys, `call`, `list`, `search`,
   `describe`, a CLI, and later MCP tools and agent skills.
3. Put the effort where no open tool exists: the as-of ledger and dated, cited settlement
   rule tables.
4. Distribute code, never data. Users fetch with their own keys into git-ignored storage.
5. Do not depend on `gridstatusio` or the hosted Grid Status API.
6. Build it as `src/usgrid` in this repo for now, with no imports from `kb`, so it can move
   next to eptr2 later.

## Consequences

- Upstream gridstatus changes can break catalog keys. A test checks every backend method
  against the installed version, and CI runs it with the `usgrid` extra.
- gridstatus' silent defaults (`error="ignore"`, empty frames) are overridden in the client.
- Live verification needs US network access. Until then, operator facts tagged secondary
  in the report stay secondary.
- The ledger only holds history from its first run, so starting it early matters more than
  making it complete.
