> Historical preparation/review receipt, archived 2026-11-02. Hashes and statements below describe the reviewed temporary versions, before installation metadata. See the [integration receipt](README.md), [installed hashes](installed-manifest.json), and permanent replay commands there. Historical inline code snippets retain their original context and are not the installed replay entrypoints.

# Independent review: kurumlar English draft

Reviewed 2026-11-02 for issue #2. Read-only review of lesson and repository; this report is the only file written by the reviewer.

## Verdict

**Fidelity: PASS. Writing: PASS with two optional copy edits.** No blocking translation defect reproduced. This verdict covers faithful, natural technical English against the supplied Turkish lesson and named research notes. It is not a new primary-source, legal or current-status audit, and does not justify a status upgrade.

Reviewed draft SHA-256: `38a8e1f8f4a512cae1849575ffcdde9162a1fe5927138d8814f28ef1be4cf111`.

Confirmed Turkish original SHA-256: `67d5cc28a0bb3acb27b54be5270fe056645e041afec191e5e3af48c60bdbaf47`.

## Independent evidence

Read the complete paired lesson, including all quizzes, formulas, example rows and evidence qualifications. Read the tracks.yaml note list and the relevant English research sections: regulation-institutions.md jurisdiction, Sections 205/206, Section 215, dated commission membership, agency independence, DOE orders, large-load proceedings, computational-load standards and misconceptions; regional-markets.md “Who sets the rules”; wholesale-design.md “Independent market monitors”; and 02-ercot-spp.md's ERCOT jurisdiction/data-rules section and gaps. Read 07-verification.md item 26 and 18-verification-calc-b.md C14/G5. The targeted search of 17-verification-calc-a.md found no matching institutional/interest correction.

Fresh `uv run python` checks independently established:

- 33 source records and their entire frontmatter source block are byte-identical.
- All nonpresentation frontmatter fields match; `status: taslak` and `as_of: 2026-11-01` remain unchanged.
- All 49 math tokens match in type, content and order using the actual dashboard Markdown parser.
- Numeric values match within each of all 437 corresponding lines after written dates are normalized and `29th` is normalized to `29`. Only three lines reorder numbers within their sentence: quiz 3 puts “Section 205” before its date; the service-area sentence puts “200 million” before “30 states”; and the penalty definition puts its amount before “January 2025.” Each is faithful English word order, with no changed value or association.
- Five quizzes retain their question order, four-choice order and answer indices `[1, 0, 2, 2, 1]`. Semantic reading confirms that the correct and distractor meanings remain in the same slots.
- Custom-container sequence is unchanged.
- Independently replayed the 60-day/five-month dates, earliest/latest RED endpoints, four refund-table rows, five quarterly interest balances and their unrounded total, 500 MW annual transfers and penalty product. All match. The interest rows round individually to a displayed sum of 163.137 while the unrounded sum rounds to 163.136; this inherited rounding effect is not a translation error.

The first numeric comparison required identical token order within each line and reported the three harmless sentence-order differences above. The rerun checked values per corresponding line and passed. This is stronger locality checking than a whole-document number multiset alone.

Semantic checks found no changed actor, filing right, payment direction, burden of proof, time origin, rate unit or caveat. In particular: suspension starts from the effective date; RED differs for complaints versus FERC initiation; show-cause is not final tariff action; NERC alerts remain distinct from adopted standards awaiting FERC approval; ERCOT's rate-jurisdiction exception remains distinct from its NERC relationship; the Hughes transfer retains the clearing condition and repayment; and the Slaughter discussion preserves secondary attribution and the absence of a direct FERC holding.

## Optional copy edits

1. Draft line 248: “added named outage reporting” is understandable but sounds translated. “added resource-specific outage reporting” is clearer technical English and follows verification item 26. This does not require adding a new factual claim or changing the source block.
2. Draft line 218: “The Revenue requirement lesson” is a readable short reference, but the English catalogue calls it “Revenue requirements: from rate base to the price per kWh.” At minimum, use the plural “Revenue requirements” for consistency.

The prose otherwise reads naturally. It avoids inflated claims, tutorial announcements and fabricated personal voice. The retained dates and evidence limits are necessary provenance, not filler to remove during a humanizer pass.

## Inherited follow-up items, separate from translation

- Source titles/sections intentionally retain Turkish text. The current source renderer directly displays `source.title` and `source.section` (`dashboard/app/32-ders.js:121-122`), so an English lesson will have some Turkish bibliography labels. This follows source-record preservation and needs a deliberate integration/product decision rather than silently altering records in this draft.
- The jurisdiction table's §824p siting condition, merger threshold/timing shorthand, broad opening statements about state regulation, and the Section 205 timing summary are inherited simplifications. They deserve a paired primary-source review before verification status; this review has not determined new legal corrections.
- The body names an RFF explainer/law-firm basis for ERCOT exclusion without separate matching bibliography records. Some governance and October NERC-adoption claims likewise depend on the research notes. Expand provenance in both languages together if required.
- The interest formula introduces `r` without separately defining its decimal-rate conversion from `r_q` in percent/year. The worked example uses 0.0675 correctly. Clarify the notation in both languages together, preserving formula parity until authorized.
- The annual transfers use an implicit 365-day year. The arithmetic matches; stating that assumption would improve both originals together.
- The source lesson could not read FERC's interest page or all statutory/order materials directly; ERCOT's exclusion has a secondary-source limit, the PJM requested effective date is absent, interest assumptions are deliberately simplified, and post-2025 penalty inflation is unchecked. The translation preserves those limits.

No draft/source/repository edit, commit, push, broad application test or new web/legal audit was performed. Integration/build/browser checks remain with the lead session. Last quota value supplied to this reviewer was 66%; no fresh usage measurement is claimed here.
