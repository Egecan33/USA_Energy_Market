> Historical preparation/review receipt, archived 2026-11-02. Hashes and statements below describe the reviewed temporary versions, before installation metadata. See the [integration receipt](README.md), [installed hashes](installed-manifest.json), and permanent replay commands there. Historical inline code snippets retain their original context and are not the installed replay entrypoints.

# Scoped independent review: money-flow paired corrections (#25)

Reviewed 2026-11-02 against the eight findings in [para-akisi-review.md](para-akisi-review.md). Read the repair receipt and complete paired diffs, comparing changed text with both originals and relevant local research. No lesson/repository edits, broad suite, commits, pushes or subagents. This report is the only file written.

**Verdict: PASS for integration as a paired draft lesson. All eight findings are ADDRESSED. No new Important drift found.** Root still owns integration, bibliography-language metadata and integration checks. This does not upgrade `status: taslak` or certify unrelated historical/current claims.

## Finding-by-finding disposition

| # | Disposition | Evidence in the corrected pair |
|---|---|---|
| 1. Wrong final PJM surplus recipient | **ADDRESSED** | Both market-table rows distinguish FTR deficiencies, ARR deficiencies and the final surplus to ARR holders with net positive ARR targets. Available funds are not represented as a guarantee of full payment. |
| 2. FTR formula scope | **ADDRESSED** | Both formula introductions specify DA prices, nonnegative rent, one FTR per positive-target participant, no JOA adjustment, no negative net targets and initial hourly allocation. Positive targets are explicitly participant-net. Quiz 5 carries the same assumptions; its explanation removes the unsupported causal conclusion and warns that later allocations can change payment. |
| 3. Other identity/model scope | **ADDRESSED** | Both versions identify a lossless one-hour DA model, label the make-whole expression simplified, identify omitted actual BOR components and set other adjustments to zero. Example 1 repeats its model scope. Example 2 treats commitment and LMP as supplied inputs, identifies one-hour 20 MWh production, and states why the commitment/price cannot be independently reconstructed. |
| 4. Retail-expression LMP units | **ADDRESSED** | Both term tables now define local LMP in $/kWh and explicitly divide $/MWh values by 1,000. |
| 5. Quiz 5 precision | **ADDRESSED** | Both explanations mark 0.8571 approximate and calculate the correct 6,428.57 using the unrounded fraction. Choice order and answer remain unchanged. |
| 6. Missing warning FPR | **ADDRESSED** | Both warnings now state 2028/29 FPR 0.9401 and scaling factor 1 alongside the unchanged 12.73/21.22 results. |
| 7. Household geography and rounding | **ADDRESSED** | Both introductions explicitly disclose the Pennsylvania/AEP mixture and deny applicability as an actual household compliance charge. Both specify full-precision calculations and ties-to-even display rounding, explaining why exact 4.725 displays as 4.72. |
| 8. One-cent fixed subtotal difference | **ADDRESSED** | Both versions explain that totals use unrounded amounts and displayed lines differ by one cent when added. The checked subtotal and net ledger are unchanged. |

The additional Turkish Example 5 qualification now matches the English distinction between a tariff-based calculation and a downloaded customer statement. This corrects the inherited presentation without changing inputs or claiming an observation.

## Narrow primary-source check

Independently opened [official PJM Manual 28, Revision 104, effective March 1, 2026](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf) on 2026-11-02. Read §8.4.1–4 (printed pp.92–95) and the §5.2.1 operating-segment/BOR discussion (printed pp.47–48). The current text supports the corrected recipient sequence, participant-level netting, negative-target handling and qualified initial allocation. Its BOR discussion supports the added list of omitted adjustments. This was a check of the repaired statements only, not a primary audit of the whole lesson.

## Fresh focused verification

Ran independent checks with `PYTHONDONTWRITEBYTECODE=1 uv run --no-sync python -` in the source worktree. **32 scoped checks passed**:

- Stable core metadata; updated 2026-11-02; draft/as-of unchanged.
- 36 paired raw source records identical; only existing M28 section locator expanded, with its title/URL retained.
- All 18 display formulas unchanged. All original parser math tokens retained in order; one local LMP token added. Corrected pair has 99 identical tokens: 81 inline, 18 display.
- Every quiz's choices and answer unchanged; questions/explanations 1–4 untouched.
- Exact-ratio quiz credit, pool conservation and negative-target counterexample; load-factor amounts with FPR; /1,000 unit conversion; half-even tie; unrounded versus displayed fixed subtotal.

The worker's 204+204+34 result is documented in its receipt; this scoped review did not rerun or claim that larger replay. No broad re-audit was needed because numerical/formula changes are confined to the documented clarifications and all existing display formulas remain identical.

Reviewed corrected file hashes:

- TR: `69bbc703deddaa56a27f169148eb6a8122cee9d386ca34289d27879bae9da2c6`
- EN: `ef43c7b42998cc03e9d6679d1625b5d06e4ff8b7bdaeb1fcf4e511eeef3f0188`

No unresolved item from the original eight remains. The explicit historical dates, interested-party/monitor attributions, API/source-access limits, geography gaps and draft status remain appropriate. Root's planned bibliography-language metadata is outside this repair review.

Live weekly usage checked at entry: **72%**, record 2026-11-01T23:50:08.411Z, below the 80% worker stop threshold.
