# Dashboard language verification — 2026-11-02

The interface defaults to English and has a persistent Turkish option. All 13 calculators,
track/catalogue metadata and interface messages are bilingual. The 71 existing Turkish lesson
files moved to `dashboard/content/lessons/tr/` without byte changes; zero English prose
translations are being claimed. English mode shows available Turkish text with a visible notice.
All lessons retain their draft status. This software check does not replace primary-source audits.

## Behavior and integrity

- Language selection, HTML language, dynamic route titles and locale formatting switch in place.
- Canonical data is projected into disposable view records. Selected lessons retain their own
  sources, status, dates and actual content language; missing/empty translations stay absent.
- Quiz pairing rejects type/validity and per-position normalization mismatches. A malformed
  optional translation header is warned about and the usable language remains available.
- Progress IDs/question indices and calculator machine values stay stable. Separate standalone/
  embedded instances retain their inputs, invalid drafts, chart cursor and disclosure state.
- Language changes preserve search/filter state and semantic keyboard focus. Search Escape
  resolves its originating control after remounts; normal navigation still focuses its heading.
- Source-language metadata survives serialization, including mixed English/Turkish atlas names.
  All 87 crosswalk names were checked through the actual YAML→loader→view path in both modes.
- The pre-localization fixture replays 1,761 complete compute outputs/errors unchanged. There are
  223 unchanged controls, 70 unchanged preset objects and 166 bilingual real-runtime renders;
  emitted formulas also pass bundled KaTeX parsing. No enum/result translation is used as input.

## Offline transport

The embedded transport is deterministic zlib/base64 JSON. The decoded data contract is documented
in `docs/dashboard.md`. Native decompression has a pinned, licensed offline fflate fallback; both
paths parse data rather than execute source strings. The candidate HTML is 5,713,806 bytes,
below 16,000,000, retaining all 6,524 evidence items. A doubled-language transport fixture also
fits; it is a test fixture, not a saved English lesson translation. Mandatory lessons/guides
are never silently removed; any eventual evidence cap retains total/displayed counts.

The source-move checksum record is `docs/handoff/dashboard-lesson-move-checksums.json`.
It includes all 71 lessons and the moved fixture, compared with baseline 1960134.

## Observed checks

- Python suite:3,667 passed before the final JavaScript focus/copy fixes.
- Dashboard Node suite after those fixes:571 passed, zero failed.
- All 121 mined extractions validate. Vault lint: zero errors, 2,887 synthesis warnings.
- Real `file://`, isolated offline headless Chrome:58 routes at 360/768/1440px, light/dark,
  English/Turkish =696 route combinations; all 71 lessons in both modes =142 lesson opens.
  No page overflow, render fallback, KaTeX errors or page errors were found.
- Focus regressions:6 cases passed, including both fallback directions, quiz/completion controls,
  open modal Escape to glossary filter with text selection, calculator field/value, persistent
  selectors and ordinary result navigation. Independent scoped re-review approved the fixes.
- State checks passed for answered quizzes, completion, scroll, theme, open search/query,
  filters, calculator input/table, reload persistence, blocked storage and absent native decoder.
- Search no-match regression failed before the stale active-descendant fix and passed afterwards.
- Visually inspected mobile/desktop English screenshots; existing control-room layout is retained.

The whole-branch review's four integration findings are addressed and independently approved.
The remaining browser assertion race was corrected with a retrying locator assertion; all nine
integration cases and four repeated summary/resize cases passed. The amended candidate passed
all required checks in a fresh CPython 3.12.11 clone (3,667 Python tests, 571 Node tests, 121 mined
gates, lint 0 errors/2,887 warnings), and its nine actual Chrome integration cases passed there.
The clone's built HTML matches SHA256
`83b298430e99dd5dcb2049b3112d35368fb8b6d902083aa0b05c5856e66eebe1`.
Receipts: `dashboard-language-clean-environment.md` and `dashboard-language-final-review.md`.
Remote CI/main integration is recorded in AGENTS.md after publication.

The already-pushed 21a0047 checkpoint is intermediate work, not the final release.

## Replaying browser checks

Build from the repository root, then run the isolated Chrome scripts:

```sh
uv run kb dashboard build
uv run --no-project --with playwright==1.64.1 python dashboard/tests/browser-language.py
uv run --no-project --with playwright==1.64.1 python dashboard/tests/browser-language-state.py
uv run --no-project --with playwright==1.64.1 python dashboard/tests/browser-language-focus.py
uv run --no-project --with playwright==1.64.1 python dashboard/tests/browser-language-integration.py
```

These require an installed Chrome channel and do not touch the user's browser profile. The
matrix script saves temporary screenshots under `/private/tmp/`. They are functional/browser
checks, not a complete screen-reader or WCAG conformance audit.

Tracked work: GitHub #1 and review defects #13–#23; English lesson translations remain #2.
