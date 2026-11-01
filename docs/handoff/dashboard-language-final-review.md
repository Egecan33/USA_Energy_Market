# Final language fix re-review — 2026-11-02

**Spec verdict: PASS for all four original findings. Quality verdict: APPROVED with one Minor test-synchronization finding below. Merge readiness: production fixes are ready, subject to the lead's separate final clean-environment checks.** No new Important fix-only breakage was reproduced. Stabilize the browser assertion before treating this test as a reliable release gate.

Scope: `final-fix-only.patch` SHA-256 `13fc5111fe5fae2dc9e0e0936b7f214b18fbfe0978cb6b0b23b8e608be3861d2`, final-fix report, exact before/after snapshots/manifests, and the original four findings. All six working files match the after manifest. Read the entire fix patch and its tests. No implementation edits, commits, pushes or delegation; this review document is the only artifact written.

| Original finding | Verdict | Independent evidence |
|---|---|---|
| #20: embedded calculators inherit fallback source language | **ADDRESSED** | Actual Turkish fallback lesson at `#ders-lmp-bilesenleri` retains `article.lang=tr` while the calculator has `lang=en`. Dedicated browser cases also pass source/UI language reversal and missing-lab presentation. Success, unavailable and mount-error branches explicitly declare UI language. |
| #21: multi-chart SVG/summary focus disappears on switching | **ADDRESSED** | Stable keys combine lab instance, chart index and control kind. Actual browser cases preserve the second SVG/summary through both language directions; SVG cursor/readout and continued arrow-key operation pass. Independent instrumentation confirms resize redraw restores the same semantic summary synchronously. One flaky test assertion is detailed below. |
| #22: invalid drafts display prior results and hide reset | **ADDRESSED** | Blank drafts immediately hide output and show a bilingual recovery message; actual visible reset clicks work before/after remount. A separate two-invalid-field check confirms correcting one field keeps results hidden until the other is valid. Accepted compute values, computation functions, defaults and presets remain unchanged. |
| #23: dashboard map disclosures reset | **ADDRESSED** | Actual mobile browser checks preserve the expanded third track and list disclosure through repeated switches, keep progress and active observer/listener counts stable, and remove stale expansion IDs when tracks disappear. Cleanup is idempotent and stores only IDs/booleans. |

## Minor — the browser focus assertion can compare a detached old node

**Location:** `dashboard/tests/browser-language-integration.py:75`, called after responsive resize at `:150`.

The first independent run of the nine-case integration suite finished **8 passed / 1 failed**, exit 1. The failure was `test_second_chart_table_summary_preserves_focus_and_disclosure`, at its final resize focus assertion. A subsequent run of that single case passed.

A four-run bounded instrumented reproduction identified the race. In one run, `locator.evaluate(element => element === document.activeElement)` received the old summary after it had been replaced by a ResizeObserver redraw:

```text
resolved element: SUMMARY, isConnected=false
actual active element: SUMMARY
active data-focus-key: lab:page:iki-uzlastirma:chart:1:table
expected data-focus-key: lab:page:iki-uzlastirma:chart:1:table
immediate old-element equality: false
fresh locator after redraw: focused=true
```

All four runs retained the correct semantic summary after redraw. The chart draw trace records the correct SUMMARY focus before and immediately after replacement; no body/heading focus leak was reproduced. This differs from the original production defect, where focus actually moved to `H1`.

**Recommendation:** use Playwright's retrying `expect(locator).to_be_focused()` assertion, or query the current control and compare it to `document.activeElement` in one fresh page evaluation (with an appropriate wait for resize completion). Do not mask the issue by merely adding a fixed sleep. Apply the same assertion helper consistently to avoid stale-node races after remounts.

## Verification and fix quality

Fresh independent commands/checks:

- SHA-256 of exact patch: matches the supplied value. All six current source/test file hashes match the after snapshot.
- `uv run --no-project --with playwright==1.64.1 python dashboard/tests/browser-language-integration.py`: **8/9 passed**, one assertion race reproduced and diagnosed above; no page errors.
- Same command restricted to `LanguageIntegration.test_second_chart_table_summary_preserves_focus_and_disclosure`: **1/1 passed**, exit 0.
- Independent offline Chrome snippet: two blank fields → switch → correct only one → results remain hidden; correct second → results return; blank again → switch → actual visible reset click restores defaults. Passed, with no page errors.
- Independent populated fallback lesson check: article remains Turkish, embedded calculator explicitly English. Passed.
- Four bounded instrumented summary-focus/resize runs: correct semantic SUMMARY remains focused after each redraw; one stale resolved node demonstrates the test race.
- Generated HTML measured **5,713,806 bytes**, below the 16,000,000-byte cap.

The fix stays within the four owned production files and two test files. The chart change reuses the existing route-aware focus resolver; it does not weaken ambiguity handling or navigation invalidation. Draft handling is confined to presentation and invokes compute only when drafts are valid. Map snapshots retain no DOM or callbacks. No source lesson, formula, compute function, enum, input range, default, preset or router implementation changed in this batch.

The worker's 571 Node results and six prior focus cases were read as supporting evidence, not rerun broadly here. The prepared clean CPython 3.12 repository run remains the lead's separate check. This review neither validates contemporary market facts nor claims English lesson prose translations.

Latest live weekly quota inspected: **66%** at `2026-11-01T23:14:23.670Z`, below the 80% guard.
