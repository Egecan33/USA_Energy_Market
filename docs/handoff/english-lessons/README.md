# First four English lessons: integration receipt

Installed 2026-11-02 in the language worktree: four English lessons and the approved paired Turkish corrections. All eight variants retain `status: taslak` and `as_of: 2026-11-01`; `updated: 2026-11-02` records the bounded edit. `source_metadata_lang: tr` explicitly labels the preserved Turkish bibliography annotations in both languages. Neither metadata field is inside the source array.

The catalogue has 71 Turkish lessons and now four English prose variants; **67 English lessons remain**. This receipt covers content installation and focused validation. The lead session owns the integrated build, browser cases, full required checks, clean environment, CI, tracking and publication. No commit or push was performed by this integration task.

## Installed content and review trail

| Lesson | Installed pair | Math tokens per language | Sources per language | Receipts |
|---|---|---:|---:|---|
| Institutions | [TR](../../../dashboard/content/lessons/tr/kurumlar.md), [EN](../../../dashboard/content/lessons/en/kurumlar.md) | 52 | 33 | [Preparation](kurumlar-report.md), [translation review](kurumlar-review.md), [paired correction](kurumlar-corrections.md), [scoped review](kurumlar-corrections-review.md) |
| Market map | [TR](../../../dashboard/content/lessons/tr/piyasa-haritasi.md), [EN](../../../dashboard/content/lessons/en/piyasa-haritasi.md) | 97 | 58 | [Preparation](piyasa-haritasi-report.md), [translation review](piyasa-haritasi-review.md), [paired correction](piyasa-haritasi-corrections.md), [scoped review](piyasa-haritasi-corrections-review.md) |
| Money flow | [TR](../../../dashboard/content/lessons/tr/para-akisi.md), [EN](../../../dashboard/content/lessons/en/para-akisi.md) | 99 | 36 | [Preparation](para-akisi-report.md), [translation review](para-akisi-review.md), [paired correction](para-akisi-corrections.md), [scoped review](para-akisi-corrections-review.md) |
| Two-bus pricing | [TR](../../../dashboard/content/lessons/tr/nodal-tek-fiyat.md), [EN](../../../dashboard/content/lessons/en/nodal-tek-fiyat.md) | 92 | 18 | [Preparation and label decision](nodal-tek-fiyat-report.md), [translation/label review](nodal-tek-fiyat-review.md) |

The 14 archived receipts describe their historical reviewed versions and checks, including limitations and formerly unresolved findings. Their original draft hashes are **not installed-file hashes**. The [installed manifest](installed-manifest.json) separately records each approved input hash and the installed hash after metadata insertion. The nodal Turkish input was the repository original; its body remains unchanged. English changes only the approved human TeX label `\text{Redispatch maliyeti}` to `\text{Redispatch cost}` relative to its reviewed translation. The comparator normalizes this one exact label, with no broader formula relaxation.

The first three pairs contain independently approved shared corrections: institutions' decimal-rate/time notation; market-map interval, precision, timing and model-boundary fixes; and money-flow payment recipient, allocation scope, unit and rounding fixes. The source arrays remain byte-identical within each installed pair. Each language has 20 questions across the four lessons; choice/answer ordering remains stable. Money-flow quiz 5 retains its approved paired clarification; original translation-only receipts predate that correction.

## Focused validation and permanent replay

Run from the repository root; the scripts resolve installed files relative to their own locations and do not depend on temporary drafts:

```bash
uv run python docs/handoff/english-lessons/check_installed.py
uv run python docs/handoff/english-lessons/replay_institutions.py
uv run python docs/handoff/english-lessons/replay_market_map.py
uv run python docs/handoff/english-lessons/replay_money_flow.py
uv run python docs/handoff/english-lessons/replay_money_flow_corrections.py
uv run --with scipy python docs/handoff/english-lessons/replay_nodal.py
```

Fresh focused results on the installed files:

- Actual `_read_lesson` and `_lesson_row` loading/rendering: all eight variants pass with no loader/quiz warnings. Shared metadata, stable IDs, source-array bytes, container/code/lab identifiers and expected quiz answers pass.
- All 340 math tokens per language agree, with only the exact nodal human-label exception. Vendored KaTeX renders **680 expressions** with errors enabled.
- Institutions: 52-token/33-source parity and Decimal interest/rate/quarter-end replay pass.
- Market map: **97 rational arithmetic assertions plus nine exact interval/sign identities** pass. [The permanent wrapper](replay_market_map.py) transforms float literals AND every division into explicit Fraction quotients, including integer-only divisions; [the preserved 97 assertions](replay_market_map_arithmetic.py) are its input.
- Money flow: **204 installed arithmetic/fidelity checks plus 13 focused correction assertions** pass. This count differs from the historical worker's original+corrected+34 comparison because this permanent replay checks installed content, without temporary baseline files.
- Two-bus pricing: **159 parity, structure, solver and arithmetic checks** pass with SciPy 1.18.1/HiGHS and the exact human-label normalization. SciPy is a replay-only `uv --with` environment, not a project dependency.
- Focused Ruff check of these seven permanent Python scripts passes. No full repository suite or browser matrix was run by this task.

The inherited VIRTUAL_ENV points at another project; uv ignored it and selected this worktree's environment. Historical receipt snippets retain earlier draft context; use the permanent commands above for reproduction after installation.

## Market-map verification erratum resolved

The original correction receipt's wrapper converted float literals only, so integer-only divisions could still produce floats. The scoped review identified that report-description problem. The installed permanent wrapper also transforms every division and has now successfully rerun all 97 checks plus the nine interval/sign identities. This resolves the receipt hygiene finding without changing lesson values. The archived correction receipt now links to this replacement rather than presenting the incomplete wrapper as the exact replay.

## Limits retained and next work

These lessons remain drafts. The bounded primary-source checks in the correction receipts do not certify all legal, tariff or historical claims. Institutions retains primary-source/legal coverage and actual-refund-model limitations. Market map retains CAISO/SPP access/RA limits, mixed delivery years/accreditation bases, current ERCOT Load Zone formula uncertainty, dated Western participation and EIA/ICE inference limits. Money flow retains the teaching-model allocation boundaries, mixed household geography, attribution and source-access qualifications. Two-bus pricing retains its illustrative lossless topology, one-interval cash-flow convention, degeneracy/penalty-model limits and the source's monitor/secondary-data qualifications.

Future work: translate the remaining 67 lessons with the same source/formula/quiz safeguards; refresh both languages together where a scoped evidence correction is justified. Preserve `as_of` and draft status unless the promised broader primary checks actually occur. See [dashboard language requirements](../../dashboard.md) and the lead's [publication plan](../../superpowers/plans/2026-11-02-english-lessons.md).

Latest live weekly usage observed during this integration: 73%, 2026-11-02 00:00:56 UTC, below the delegated 80% guard.
