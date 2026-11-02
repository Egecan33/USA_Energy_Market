# First four English lessons: focused integrated review

**READY TO INTEGRATE from this review's scope. No new important or blocking bug reproduced.** Reviewed 2026-11-02 against HEAD `91c9b81` and the working-tree English batch. Root was notified before this receipt concluded. Full fresh-clone gates, actual browser execution and publication remain with root.

Scope: publication plan, production changes in dashboard.py/32-ders.js/01-view-copy.js/31-pano.js, installed manifest and checker, eight installed lesson variants, relevant archived approvals, focused Python/Node regressions and the new browser test. No broad source/legal audit or whole arithmetic replay was repeated.

## Production findings

- `_lesson_row` forwards only a string `en` or `tr` as optional `source_metadata_lang`. Invalid values are omitted; source-record arrays are unchanged. The view applies the declared metadata language to bibliography records, keeps headings in UI language, and independently localizes explicit source dates. Missing/invalid metadata falls back to actual prose language.
- Installed TR/EN pairs all explicitly declare Turkish bibliography annotations. This resolves the earlier English-prose/Turkish-source-label language issue without rewriting preserved citation records.
- The new transcript caption matches the actual counter: dashboard stats count all stored transcript JSON files, while selected episode totals are separate. Both English and Turkish captions correctly describe library-wide storage.
- No new shared-state, quiz-index or fallback mutation was introduced by these production changes.

## Fresh verification performed

- `uv run pytest tests/test_dashboard.py -q -k bibliography`: **7 passed**.
- `node --test dashboard/tests/views-language.test.mjs`: **21 passed**, including metadata language, invalid-language fallback, bilingual citation/UI separation and mismatched selection/library transcript counts.
- `uv run python docs/handoff/english-lessons/check_installed.py`: **all eight variants pass** loader/render/manifest/source/quiz contracts; **680 KaTeX expressions pass**, with only the declared exact human-label normalization.
- Independent approved-input comparison: institutions, market-map and money-flow installed pairs differ from their approved corrected temporary files only by `source_metadata_lang: tr`. Nodal EN differs from its approved localized input only by updated/metadata fields. Nodal TR's reviewed-input hash matches the `91c9b81` original, and its installation changes only those metadata fields.
- Independent actual `_lessons` → actual JavaScript `KB.projectData` execution: **71 Turkish variants, four English variants; English projection has four native lessons and 67 explicit fallbacks; Turkish projection has 71 native lessons**. Bibliography metadata survives projection on all four translated pairs.
- All 67 untranslated Turkish files remain byte-identical to `91c9b81`. All 71 Turkish quiz question counts, per-question choice counts and answer indices match that baseline. Installed paired quizzes/sources satisfy the manifest check and existing scoped approvals.

The four installed pairs retain `status: taslak`, `as_of: 2026-11-01` and `updated: 2026-11-02`. The manifest fixes the reviewed installation bytes, so their previously reviewed evidence and source-access qualifications have not drifted during installation. No verified-status claim is added.

## Browser coverage and limits

Inspected `browser-english-lessons.py`: 48 lesson/width/theme/language combinations check actual prose language, absence of fallback notices for translated lessons, citation language, safe source URLs, rendered math, quiz count and horizontal overflow. Separate cases cover saved answers/explanations across language changes and reload, plus an untranslated lesson's visible Turkish fallback and exactly four English variants. The lead owns execution of this browser suite; this review does not claim its result or the full clean-environment gates.

Archived receipts now distinguish historical reviewed hashes from installed hashes and provide permanent replay entrypoints. Existing bounded content-audit limits remain appropriate; integration does not recertify every tariff/legal/current statement. Optional earlier copy preferences are nonblocking.

No production/content/repository edits, commits, pushes, process changes or subagents. This receipt is the only file written by the reviewer. Last supplied weekly usage was 73%; no new usage measurement is claimed.
