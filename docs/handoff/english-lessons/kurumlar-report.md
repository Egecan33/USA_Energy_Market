> Historical preparation/review receipt, archived 2026-11-02. Hashes and statements below describe the reviewed temporary versions, before installation metadata. See the [integration receipt](README.md), [installed hashes](installed-manifest.json), and permanent replay commands there. Historical inline code snippets retain their original context and are not the installed replay entrypoints.

# kurumlar English draft review

Prepared 2026-11-02 for GitHub issue #2. Temporary draft only; integration remains with the lead session after the language foundation is unfrozen.

- Draft: [kurumlar English](../../../dashboard/content/lessons/en/kurumlar.md)
- Source: `/Users/egecanaktan/.codex/worktrees/4fde/USA_Energy_Market/dashboard/content/lessons/tr/kurumlar.md`
- Source SHA-256: `67d5cc28a0bb3acb27b54be5270fe056645e041afec191e5e3af48c60bdbaf47`
- Draft SHA-256: `aad37712b3d5e068fc7b793e6016bb67c444cfe956b14ccb5e733d8c9005180f`
- Proposed title matches the existing English catalogue title: `Who does what: FERC, NERC, RTOs and states`.
- No repository/worktree content was written; no commit, push, publication, issue mutation or agent spawning occurred. The root session owns Progress, Task Prompts, issue updates and integration checks.

## Scope and source reading

Read AGENTS.md, docs/dashboard.md Languages, Lesson Shape and Lesson files, the complete Turkish lesson, its tracks.yaml entry, and the full humanizer skill. Read these named research sections in full:

- `regulation-institutions.md`: The jurisdictional map (current law); How a federal rate moves: Sections 205 and 206; Reliability: NERC and Section 215.
- `regional-markets.md`: Who sets the rules.
- `wholesale-design.md`: Independent market monitors.
- `EPTR benzeri ABD veri sistemleri/02-ercot-spp.md`: ERCOT sits largely outside FERC: what does that mean for its data rules?, including its gaps.

Also read the relevant dated FERC membership, agency independence, DOE emergency order, large-load, reliability-standard and misconception sections of regulation-institutions.md; the 07-verification.md correction on the 2025-05-28 amendment to §25.506; and 18-verification-calc-b.md C14/G5 on FERC interest. Searched 17-verification-calc-a.md for relevant institutional/interest corrections; its ERCOT gaps concern settlement and do not change this lesson's institutional examples.

No fresh primary-source audit or new legal/current assertion was performed. This is a translation checked against the supplied lesson and research. Its dated claims remain anchored to `as_of: 2026-11-01`; `status: taslak`, id, track, minutes and labs remain unchanged.

## Preservation checks

Fresh programmatic checks run with `uv run python` in the source worktree passed:

- All nonpresentation frontmatter fields match.
- All 33 source records match exactly, and the entire source block is byte-identical, including URLs, titles, section descriptions, dates and caveats. Consequently some source titles/section descriptions remain Turkish; this follows the instruction to preserve source records.
- All 10 display-math expressions and 39 inline-math expressions match exactly. A second comparison using the actual `kb.dashboard._parser()` independently matched all 49 math tokens in order.
- All 555 numeric tokens in the full document match as a multiset after normalizing the English ordinal `29th` to `29`. No value was added, removed or changed.
- All 26 full dates in the body match after converting Turkish and English month names to canonical year-month-day tuples. Quiz dates match independently. ISO dates remain verbatim.
- Five quizzes remain in the same order, with four choices each and answer indices `[1, 0, 2, 2, 1]`. Numeric contents of each individual quiz match.
- Container sequence is unchanged (`formul`, `ornek`, `veri`, `dikkat`). English Markdown renders successfully with the current parser.

One initial validation attempt used a nonexistent helper name `_markdown` and stopped before executing its checks. The command was corrected to `_parser` and rerun successfully; no application defect was involved.

## Arithmetic replay

Used Python dates with month-end clipping and Decimal arithmetic. Results match the supplied lesson:

- 2026-07-31 + 60 days = 2026-09-29; + 5 calendar months = 2027-02-28.
- Quiz: 2026-11-02 + 60 days = 2027-01-01; + 5 calendar months = 2027-06-01.
- Earliest RED 2026-11-02 + 15 months = 2028-02-02. Latest RED 2027-04-02 + 15 months = 2028-07-02.
- Refund rows, millions of dollars, ordered as total / recovered s=0 / lost s=0 / recovered s=5 / lost s=5: T12 `(120,120,0,70,50)`; T18 `(180,150,30,130,50)`; T20 `(200,150,50,150,50)`; T24 `(240,150,90,150,90)`. Decision dates also match.
- 0.0675 / 4 = 0.016875. Quarterly balances in millions: `33.728, 33.169, 32.618, 32.077, 31.545`; their unrounded sum rounds to `163.136`, with `13.136` interest. Displayed rounded rows alone sum to 163.137; this is ordinary independent rounding, not a changed value.
- Hughes transfers: `(120−50) × 500 × 365 = 12,775,000`; `(150−120) × 500 × 365 = 5,475,000` repayment. Effective revenues remain 120 at P=50,120,150; flat subsidies produce 70 and 170.
- Penalty ceiling: `1,584,648 × 3 × 10 = 47,539,440`.
- Quiz refund: `8 × min(15,20) = 120`, against total 160 and unrecoverable 40.

The annual-transfer arithmetic implies 365 days, as in the original numbers; this assumption was used for replay without adding it to the prose.

## Deliberate formatting differences

Only numeric-language presentation changes were made:

- Turkish written month dates become English month-day-year dates, including dates in quiz choices. Values are identical; ISO dates stay unchanged.
- `29. gün` becomes `29th day`. The numeric-token checker accounts for the English ordinal suffix.
- Turkish `%0.01` becomes English `0.01%`; `%/yıl` becomes `%/year`.
- `yüzde 30` and `yüzde 75` become `30 percent` and `75 percent`.
- `milyon` becomes `million`; `ay`, `gün`, `yıl` and unit denominators become `month`, `day`, `year`. Existing M suffixes, dollar separators, decimal points, signs and formulas are unchanged.
- Spelled Turkish counts become equivalent spelled English counts, including six operators, two-thirds, ten states, five commissioners, five-year terms, three-per-party/quorum, five quarters, quarter eight and three violations. No count was converted into a different value.

## Unresolved source limits and paired-review items

These remain explicit in the draft and do not receive a status upgrade:

- Several statutory descriptions were taken from research notes rather than reread as primary documents. Source records preserve that disclosure.
- FERC's own site and eLibrary returned 403 during preparation of the source lesson. The English closing note explicitly attributes this access history to the source lesson; it does not claim a new fetch occurred. Orders were read through PJM copies and secondary coverage.
- ERCOT's exclusion from FERC rate jurisdiction rests on a law-firm note and RFF explainer; the primary FERC text was unavailable. Transmission ownership in the ERCOT column remains unexamined.
- The exact effective date PJM requested for its backstop was absent from the sources. The matching suspension date remains a calculation, not a claimed reading from the order. The amendment's undecided status remains dated 2026-11-01.
- Q4 2026 interest is computed from prime-rate data, not taken from FERC's published rate page. The example still holds the rate constant, batches collections at quarter-end, and expressly disclaims a full actual refund calculation. Post-2025 penalty inflation adjustments remain unchecked.
- The removal implications of Slaughter remain attributed to Vinson & Elkins. The draft preserves the distinction between the FTC holding, the unchanged FERC statute and absence of a reported FERC removal as of the source date.
- The board-adopted computational-load standards remain pending FERC approval, distinct from the Level 3 alert.
- The original source list does not contain separate RFF/Bracewell records even though the body names that evidentiary basis; NERC October adoption and some governance claims similarly rely on the named research notes. I did not add source records during translation. A later paired source review can decide whether to expand both language versions.
- The interest notation defines r_q in percent/year but uses r in the compounding expression without a separate decimal-rate definition. The worked calculation unambiguously uses 0.0675. I preserved the formula and existing definitions; clarify both languages together if desired.
- The source's simplified §824p siting description, statutory timing summaries and dated institutional claims were preserved, not newly verified. Translation alone provides no basis to broaden or correct their legal scope.

No arithmetic discrepancy requiring a correction was reproduced. Full repository checks and browser/build verification remain for root integration; only a temporary draft was authorized here.

## Plain-prose review

Final humanizer pass removed tutorial announcements, promotional phrasing and unnecessary rhetorical contrasts. Technical terms remain consistent: tariff, clearing the auction, refund effective date, filing rights, resource adequacy, market monitor, disgorgement and paper hearing. The lesson retains its reference structure. It adds no personal voice, anecdotes, opinions or fresh provenance claims.

Latest observed weekly usage before this report: 66% at 2026-11-01 23:09 UTC. The stop threshold for this delegated work is 80%, leaving the owner's reserve intact.

Post-review mechanical wording edit: “named outage reporting” becomes “resource-specific outage reporting”, as recommended by the independent review. The optional pluralization was not applied. No numbers, formulas, source fields or quiz answers changed.
