# Dashboard language checkpoint — 2026-11-02

This is an intermediate owner-requested backup on `feat/dashboard-languages`, based on
`1960134`. It is not a finished feature and must not be merged to main yet. The verified
Turkish dashboard remains on main. The complete implementation plan is
`docs/superpowers/plans/2026-11-02-dashboard-languages.md`.

Present changes:

- All 71 Turkish lesson files moved to `dashboard/content/lessons/tr/`; English variants
  remain absent. No translation is being counted as complete.
- Generator reads actual en/tr rows, preserves metadata and packs embedded JSON losslessly.
  Focused Python126 and codec5 tests pass; real build about5.33MiB, with all evidence retained.
- Core language runtime/projection and dynamic formatters exist. Language/text26 tests pass.
- Views have central message catalogues, content-language/fallback notices and stable lab keys.
  Four focused view tests pass. Full syntax/state review remains.
- Calculator runtime supports independent instance snapshots and chart interaction state.
  Lab catalogues and metadata are unfinished; new runtime tests currently2 pass,1 fails.

Remaining before integration:

1. Complete core router/shell/search/async boot, preserving search, focus, route and progress.
2. Complete all13 lab string catalogues and translated catalogue titles/summaries; verify
   compute values against the original default/preset/invalid-input inventory.
3. Add English track/lesson metadata preserving Turkish values; update README counter to
   count unique bilingual IDs after the directory move.
4. Fix generator Ruff findings and embed vendored inflater license in distributed HTML.
5. Complete full tests, offline browser checks, independent review, clean-environment checks,
   docs updates and main integration. Do not present this checkpoint as a tested release.

Owner usage constraint: retain at least16% of the weekly model quota. Stop autonomous work
at82% used to leave measurement headroom. Last observed account record was59% used at
2026-11-01 22:40UTC; consult the current session rate-limit record at each substantial batch.
Local ASR continues separately in the main checkout; do not interrupt it for language work.
