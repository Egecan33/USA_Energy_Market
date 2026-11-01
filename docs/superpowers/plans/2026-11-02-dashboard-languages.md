# Dashboard languages implementation plan

> **For agentic workers:** Use superpowers:subagent-driven-development or superpowers:executing-plans task by task. The owner authorized continuous execution; proceed without another plan-approval checkpoint. Only the lead commits and pushes. Steps use checkbox syntax.

**Goal:** English UI by default, a persistent Turkish option, real bilingual lesson variants and localized calculators, preserving routes, reader progress and current inputs.

**Architecture:** Retain one canonical embedded data object, project it into the existing view shape for the active language, and refresh the current view without restarting boot. Central UI messages are merged into one runtime table; calculators own separate en/tr catalogues. Store actual lesson variants only, with visible fallback for untranslated content. Encode the JSON transport with deterministic deflate/base64 and a vendored decoder so a complete second lesson language can fit the existing size budget without deleting lessons or guides.

**Tech Stack:** Python/uv, vanilla classic JavaScript, existing vendored KaTeX/fonts, Node tests, offline browser checks. No framework or runtime CDN.

**Spec:** `docs/dashboard.md`, Languages, Data Contract and Quality Bar; AGENTS.md Add the language switch and Translate a lesson.

## Global constraints

- Default language en; storage key `kb-lang` guarded by try/catch; only en/tr accepted. HTML lang follows selection.
- Routes and `kb-progress-v1` lesson IDs/question indices remain stable. Switching language does not reset a calculator or theme.
- Existing Turkish lessons move to `lessons/tr/`; English belongs in `lessons/en/`. Actual missing variants remain absent.
- UI copy comes from one en/tr message table; views contain keys rather than frozen translated strings. Labs register their own `strings`.
- Guides, library and evidence retain their source English. Existing untranslated market/atlas editorial content is explicitly marked Turkish rather than presented as translated English.
- Formula operators/constants, compute functions, ranges, defaults, preset values and machine enum values do not change. English/tr lesson sources and quiz answer indices must agree when both exist.
- One offline HTML file, no network, <=16,000,000 bytes. Keep evidence totals/shown explicit; never silently drop lessons or guides.
- Source text remains untrusted. Decode JSON as data, render strings as text, restrict external links to http/https.
- `docs/dashboard.md`'s old English-translation non-goal is superseded by its explicit later Languages requirements. Record the transport extension there; decoded data still follows the documented section contract.

## Review focus

1. Missing/invalid/blocked language storage must boot English and still switch successfully.
2. Missing, unreadable or empty lesson translation must show available content with an accurate content-language notice; two absent versions stay planned.
3. Switching while a quiz is answered, search open, filters applied or calculator input changed must preserve data and avoid duplicate listeners.
4. Translation must not change control enums or mutate computed result objects; conditional errors and formula text need localization too.
5. Full bilingual content must fit through lossless transport, including when DecompressionStream is unavailable; corrupted data and mandatory content exceeding the cap must fail clearly.

## Shared interfaces and ownership

- `KB.language`: en/tr. `KB.addMessages({en, tr})` merges a central table. `KB.t(key, params={})` returns plain interpolated text, with named `{name}` placeholders.
- `KB.setLanguage(next)` validates/persists, projects data, emits `language`, refreshes shell and current route while preserving scroll/focus. Boot runs once.
- `KB.decodeData(value): Promise<object>` accepts a legacy plain object or `{encoding:'deflate-base64',data:string}`. Codec is independent of localization.
- `KB.rawData` holds canonical decoded data. `KB.projectData(raw, language)` returns normalized selected-language data; selected lessons carry `contentLanguage` and `isFallback`.
- Embedded `lessons[id]` has `id` and actual `en`/`tr` rows (null when absent). Rows carry the existing full lesson fields, including their own status/as_of/sources. No duplicate top-level HTML.
- `KB.refreshView({reason:'language', focus:false})` preserves route/scroll and avoids navigation-only route events. `KB.search.invalidate({keepQuery:true})` invalidates localized documents.
- `KB.mountLab(host,id,{title,instanceKey})` preserves values per instance. Stable keys: `page:<id>` and `lesson:<lessonId>:<id>:<occurrence>`. `api.t(key,params)` reads the lab catalogue; presentation translation never changes compute inputs/results.
- Core/root owns `01-language.js`, `01-text.js`, `02-data.js`, `03-store.js`, `04-router.js`, `10-shell.js`, `41-search.js`, `90-boot.js`, shell CSS, `tracks.yaml`, language/text tests and integration docs.
- Data worker owns `src/kb/dashboard.py`, `tests/test_dashboard.py`, `01-codec.js`, codec tests/vendor, fixture lesson paths and moving the 71 lesson files. No other app files.
- View worker owns `05-ui.js`, `08-prose.js`, `09-terms.js`, all `30-*` to `40-*` view JS, and new `01-view-copy.js` central message entries. No core files or calculator runtime.
- Lab worker owns `06-chart.js`, `07-lab.js`, all lab JS, `labs.yaml`, lab tests and new `01-zlab-copy.js` shared calculator UI messages. No core/view files.

### Task 1: Bilingual source loading and lossless embedded transport

Files: data-worker ownership above; update Languages/Data Contract transport documentation by coordination with root.

- [ ] Add failing Python tests for both variants, missing/invalid one with usable alternative, planned lessons, unique counts, translated YAML fields, mismatched quiz answer/choice counts, deterministic output, and preservation of per-variant verification metadata.
- [ ] Add failing codec tests for raw and packed objects, unsupported native decompression, corruption, and malicious source strings remaining data.
- [ ] Run focused tests and record expected failures before implementation.
- [ ] Move current lessons to tr/; preserve every file's bytes. Load en/tr without duplicating fallback content. Explicit legacy flat input support may remain lower priority for fixtures; it must not override tr/.
- [ ] Preserve title_tr/summary_tr and language-specific planned lesson labels. Generate `<html lang="en">` and an English initial title.
- [ ] Implement deterministic zlib/base64 packing and an offline decoder, using a pinned, licensed vendored inflater if needed. Budget the actual assembled bytes; trim only low-ranked evidence if still oversized and retain totals/shown. Reject oversized mandatory content.
- [ ] Update tests to decode the transport rather than rely on source JSON layout. Preserve sanitization, deterministic builds and cap tests. Run full pytest when complete.

### Task 2: Language runtime, projection and persistent shell

Files: root/core ownership above.

- [ ] Write failing Node tests for default/persisted/invalid/blocked language state, safe named interpolation, variant selection/fallback, locale-aware number/date formatting, and unchanged canonical data/IDs.
- [ ] Run the tests to verify the missing runtime/projection fails.
- [ ] Implement core message registration and language selection, then async data decode in boot. Build fresh projected indexes without mutating canonical records.
- [ ] Translate core navigation, theme, router errors, search controls and accessibility labels. Store keys at module scope; use dynamic formatter/collator functions.
- [ ] Add an accessible top-bar selector and corresponding desktop control. Refresh existing shell nodes rather than remounting listeners. Keep search query, route, theme, scroll and reader state through switches.
- [ ] Supply English title/summary fields in tracks.yaml, retaining Turkish counterparts. Lesson prose remains in its actual source language until translated.
- [ ] Run language/text tests and full dashboard Node tests. Integrate with Tasks 1/3/4 and verify all Review Focus cases in a real offline browser.

### Task 3: Localized views and explicit source-language fallback

Files: view-worker ownership above.

- [ ] Add message-catalogue tests for matching en/tr keys and named placeholders; exercise view labels dynamically rather than asserting literal source lines.
- [ ] Move all hardcoded UI copy to `01-view-copy.js` via `KB.addMessages`. Use `KB.t` at render time, including route titles, dynamic counts, filters, chart/accessibility labels and empty states.
- [ ] Lesson view uses projected contentLanguage/isFallback, an accurate translated fallback notice, and the article lang attribute. Preserve question/choice order, progress and embedded-lab instance keys.
- [ ] Reset glossary/term-link caches on language changes; retain module-level filter values and current pagination where still valid.
- [ ] Mark Turkish market/atlas editorial bodies and facts explicitly in English mode. Library/evidence/guide content stays unchanged.
- [ ] Run syntax/catalogue tests and relevant existing tests; root performs shared-browser integration checks.

### Task 4: Calculator catalogues and interaction-state preservation

Files: lab-worker ownership above.

- [ ] Preserve a baseline inventory of compute results for all defaults, 70 presets and invalid cases; retain original machine values including var/yok.
- [ ] Add failing tests for lab-scoped translations, English errors/conditional outputs, preserved inputs across remounts, independent standalone/embedded instances, and chart table/cursor state where supported.
- [ ] Register en/tr strings in each lab and route all presentation strings through `api.t` or a well-defined presentation adapter. Do not translate computed objects before numeric callbacks or alter compute semantics.
- [ ] Localize shared runtime errors/buttons/formula/table/chart text and number formatting through stable locale-aware functions. Preserve instance-specific values on cleanup/remount.
- [ ] Update labs.yaml English title/summary and retain title_tr/summary_tr. Adapt test stubs to select language explicitly; keep numeric expectations unchanged.
- [ ] Run all calculator tests and the complete bilingual inventory; root checks live switching and browser widths/themes.

### Task 5: Integrate, review, publish and continue translations

- [ ] Root checks all source files/metadata are owned and integrated, no hardcoded UI copy remains, and no Turkish lesson was lost or edited by the move.
- [ ] Run `uv run ruff check .`, `uv run pytest`, `node --test dashboard/tests/*.test.mjs`, `uv run kb mined validate --all`, `uv run kb lint run` and the real dashboard build.
- [ ] Browser: file:// offline, 360/768/1440 light/dark, en/tr, fallback lessons, direct routes, blocked storage, repeated switching, answered quizzes, filters/search, modified calculators, safe citations and 16MB cap.
- [ ] Fresh independent review of the integrated feature; reproduce and fix material findings, then validate in a clean environment.
- [ ] Root commits finished tasks and integrates with main while retaining live ASR outputs and owner edits. Refresh README/AGENTS, push and verify Actions.
- [ ] Continue the separately tracked Translate a lesson task. A missing language must remain visibly a fallback, never be labelled a completed translation. Verify paired formulas/numbers/sources/quiz answers before adding each English lesson.

## Execution ledger

- 2026-11-02: Current baseline is owner commit1960134; live ASR continues in the original checkout. Read-only exploration found that fully duplicated lesson HTML would exceed the cap even after removing evidence, so lossless transport is included rather than reducing content scope.
