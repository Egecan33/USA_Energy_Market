# English lesson batch: fresh-environment verification

Verified 2026-11-02 UTC. **PASS for the frozen candidate below.** This is local verification;
remote CI and publication are separate steps. No source, content or test fixes were made by this
verification task. All commands ran in the disposable clone; main and its live ASR were untouched.

## Candidate and isolation

- Base HEAD: `91c9b81bd9e674ac79ac8ca5bd7c960b339d7d0b`.
- Clone: `/private/var/folders/qv/512m6v5s1dq3mzkd2tg7gmr80000gn/T/usa-english-clean-jsx_ztky/repo`; created with `git clone --no-hardlinks` from the feature worktree.
- Dependencies: fresh `.venv`, CPython 3.12.11, `uv sync --locked --python 3.12`, exit 0.
  `VIRTUAL_ENV` was removed from command environments; dedicated initially empty
  `UV_CACHE_DIR=/private/var/folders/qv/512m6v5s1dq3mzkd2tg7gmr80000gn/T/usa-english-clean-jsx_ztky/uv-cache`. Node v22.22.3; uv 0.7.2.
- Snapshot taken once after the content worker confirmed final receipt readiness. Applied the
  tracked binary diff and copied relevant untracked English lessons, browser tests and docs,
  including `docs/handoff/asr-continuation-review.md`. No functional edits followed the snapshot.
- Binary diff SHA-256: `7c2bb9ba80b17a494e085af5d8ea95df87c8759cb78e120cbb90c8412c53c2cc`.
- Complete tracked-plus-copied candidate: 8,951 files. Before and after
  SHA-256 manifests are identical: `e3cf8a8588d4921b19affdb54e4ea3efa3d6fe3b7540aee4416f459a057e52db`.
- The final comparison found zero candidate changes during checks and zero changes to existing
  source-worktree files since snapshot. Later tracking/status documentation and this receipt
  are outside this frozen verification snapshot; functional changes require fresh validation.
- Installed lesson manifest SHA-256:
  `ae47392bf0b7d48322c43825d6586837afa20eff769daf13ff71146ab51fb0ca`.

## Commands and actual results

| Command | Exit | Result |
|---|---:|---|
| `uv sync --locked --python 3.12` | 0 | Fresh environment; 52 packages installed |
| `uv run ruff check .` | 0 | All checks passed |
| `uv run pytest` | 0 | 3,674 passed in 108.72 s |
| `node --test dashboard/tests/*.test.mjs` | 0 | 575 passed; 0 failed/skipped/cancelled |
| `uv run kb mined validate --all` | 0 | 121 checked; 0 failed; 0 errors |
| `uv run kb lint run` | 0 | 6,918 notes; 0 errors; 2,887 warnings |
| `uv run kb dashboard build` | 0 | Actual full dashboard built |
| `uv run python docs/handoff/english-lessons/check_installed.py` | 0 | All 8 installed hashes match; paired source records/formulas/quiz structure pass; 680 KaTeX expressions pass |
| `uv run --no-project --python 3.12 --with playwright==1.64.1 python dashboard/tests/browser-english-lessons.py` | 0 | Actual installed Chrome: 3 tests passed in 26.169 s |
| Decoded embedded-HTML contract assertions | 0 | 71 lesson IDs, 4 EN / 71 TR, all 6,524 evidence records, draft status and source/answer parity |
| Final whole-candidate SHA-256 comparison | 0 | All 8,951 candidate files unchanged |

The Node command expanded the glob to the actual test-file list before invocation. The exact
argument list is retained in its result JSON. Vault warnings remain synthesis work; a successful
lint exit does not claim they were resolved.

Actual Chrome ran offline against the clone's freshly built file: 48 width/theme/language/lesson
combinations at 360, 768 and 1440 px; no horizontal overflow, KaTeX errors or page exceptions;
Turkish bibliography annotations with correctly localized headings; all four first-quiz answers
survive EN/TR switches and reload; an untranslated lesson visibly retains Turkish fallback.

## Actual built artifact

- HTML: 5,798,305 bytes, below the 16,000,000-byte cap.
- HTML SHA-256: `63254638b6dddbd2c10977f1af759caffde5d07d9b3dfbd9aaddab59167153b6`.
- 71 lesson IDs; 4 English variants and 71 Turkish variants.
- Evidence: 3,564 claims + 2,455 numbers + 505 predictions = 6,524 records. `shown` equals
  `totals` for each kind; no evidence was capped.
- Four installed English IDs: `kurumlar`, `piyasa-haritasi`, `para-akisi`, `nodal-tek-fiyat`.
  All paired variants retain `taslak`, identical source arrays and answer indices, with
  `source_metadata_lang: tr`.

## Raw receipts and probe corrections

Logs and per-command exit/timestamp JSON files are retained under:

`/private/var/folders/qv/512m6v5s1dq3mzkd2tg7gmr80000gn/T/usa-english-clean-jsx_ztky/logs`

The binary patch, before/after candidate manifests, build-contract JSON, version records and
snapshot details are there too; aggregate suite results are in `/private/var/folders/qv/512m6v5s1dq3mzkd2tg7gmr80000gn/T/usa-english-clean-jsx_ztky/check-results.json`.
Two initial ad-hoc inspection helpers exited 1: a log-summary helper assumed every metadata file
had an `exit_code`, and an artifact probe assumed unpacked lesson JSON. Their records are
`status-probe-result.json` and `contract-initial-probe-result.json`. The helpers were corrected to
select named check results and decode the documented deflate-base64 transport. Neither was a
product failure; the corrected artifact contract and all requested product checks exited 0.

## Release documentation after the frozen checks

The lead compared the released worktree against the full frozen manifest. The only changed
existing files are AGENTS.md, docs/github-tracking.md and the English publication plan: status
updates recording these results. The archived money-flow correction receipt also normalizes
whitespace-only diff-context lines for storage; no lesson or formula changes. The final scoped
review and this clean-environment receipt
are added documentation. Production code, lesson content and test bytes match the checked
candidate; no functional delta requires another broad gate run.
