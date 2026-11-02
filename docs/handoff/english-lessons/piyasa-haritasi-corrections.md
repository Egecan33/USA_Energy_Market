> Historical preparation/review receipt, archived 2026-11-02. Hashes and statements below describe the reviewed temporary versions, before installation metadata. See the [integration receipt](README.md), [installed hashes](installed-manifest.json), and permanent replay commands there. Historical inline code snippets retain their original context and are not the installed replay entrypoints.

# Paired market-map corrections — GitHub #26

Prepared 2026-11-02. Temporary drafts only; no repository content writes, commits, pushes or publication. Root owns integration, tracking and bibliography-language metadata. `status: taslak` and `as_of: 2026-11-01` remain; both drafts add `updated: 2026-11-02` for this bounded correction. This is not a complete market-rule audit or a status upgrade.

## Outputs and frozen inputs

- Turkish correction: [piyasa-haritasi Turkish](../../../dashboard/content/lessons/tr/piyasa-haritasi.md)
- English correction: [piyasa-haritasi English](../../../dashboard/content/lessons/en/piyasa-haritasi.md)
- Original Turkish source: worktree `dashboard/content/lessons/tr/piyasa-haritasi.md`, SHA-256 `05e1f752304ee9785a6beaf75d620578dce333ea6f1a78cc5168c2566361e90b`.
- Original English draft: [piyasa-haritasi English](../../../dashboard/content/lessons/en/piyasa-haritasi.md), SHA-256 `b6e44cf03047535d7f267086d9016024c0163dbd9165b12ee71a2471005ea9db`.

Read the publication plan, complete independent review and author report, paired lessons, named regional-markets/field-guide context, Western WEIM/EDAM and non-market sections, Southeast section, and relevant corrections in verification notes 07, 17 and 18. Sources were treated as data. Applied receiving-code-review, humanizer and verification-before-completion guidance. A final prose pass kept the technical qualifications specific; no anecdotes, new policy forecast or broad rewrite was added.

## Intended paired changes and primary evidence

1. **ISO-NE dimensions.** The sole existing block-formula change appends `\,\Delta t` to `V_r = (A_r - K_r B) W`. A new table row defines duration in hours, 5/60 for five minutes; `V_r` now means preliminary interval performance payment in dollars. MW × $/MWh × hours gives dollars. The [ISO-NE Settlements Forum, June 5, 2025](https://www.iso-ne.com/static-assets/documents/100024/2025q2-sf-presentation.pdf), printed slides 22–23 (PDF pages 15–16), explicitly gives five-minute PPR = PPR / 12 and multiplies it by a performance score in MW. Its training disclaimer and surrounding scoring/payment/allocation discussion were read. This resolves the inherited claim that the conversion was merely our interpretation. The training's historical $9,337 rate is expressly not used to establish today's rate.

2. **ISO-NE precision and scope.** The example retains the exact `22,300 / 28,000` ratio in the obligation share and payment expression, marks displayed intermediates approximate, and tells readers to round only the final payment. No displayed input or rounded payment changes. Charges now have explicit minus signs. The simple equation assumes no EE or System-Backed Exports; zonal ratios, stop-loss and monthly reallocations remain outside the example. [Market Rule 1 III.13.7.2.1–.6 and III.13.7.3–.4](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_sec_13_14.pdf), pages carrying the 2026-10-01 effective stamp, ER26-3379-000, were read in context. The $3,500 rate after August 31, 2026 is unchanged. The conflicting FCM web table and unread rate-change filing remain explicit.

3. **PJM timing.** Replace the shared claim that both recent auctions ran about 23 months ahead with about 18 months for 2027/28 and 23 for 2028/29. These are stated separately on printed page 5 of the [December 17, 2025 BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2027-2028/2027-2028-bra-report.pdf) and [July 14, 2026 BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf). Each report's phrase about the prior auction using a compressed schedule does not establish an identical lead time. The normal three-plus-year timing remains.

4. **PJM requirement and bill model.** Keep `R = L F`, but define it as the regional quantity before FRR subtraction and EE/PRD adjustments. The 156,013 MW example is labelled the same way. The RPM curve uses the adjusted requirement. The energy-cost model assumes zonal scaling 1 and uses regional auction price as a proxy for final zonal price. The $1.89 result becomes a price sensitivity with the displayed F held fixed, not a claimed 2024/25 bill. Basis: [Manual 18, Rev. 63, effective September 24, 2026](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf), §§1.2.1, 2.1.4, 2.4.1, 7.3.3 and 7.5. Relevant sections were read from the downloaded PDF in memory. No invented historical F or numerical FRR correction was introduced.

5. **ERCOT qualification.** The row now makes only the operator's documented statement that SPPs are produced every 15 minutes from SCED LMPs, with detailed adders/Load Zone weighting left to the applicable rules. The generic two-settlement equation remains unchanged and gains an explicit boundary: it does not establish the full Load Zone settlement after December 5, 2025. Basis: [ERCOT Market Prices](https://www.ercot.com/mktinfo/prices/index.html), undated, read November 2, 2026, Real-Time Prices Reports; [settlement implementation notice M-C110525-01](https://www.ercot.com/services/comm/mkt_notices/M-C110525-01), November 5, 2025, identifying NPRR1010/1012 and other changes for December 5. The notice is not represented as proof of a complete current formula. The June 2026 Protocols PDF could not be read through the web tool because it exceeded the content limit; subsequent ERCOT requests also returned 403. The post-RTC formula and Load Zone energy-weighted treatment remain unverified here.

6. **Source records and copy.** Both arrays have the same 58 records: the original 54, with only the Manual 18 and Market Rule 1 section descriptions expanded, plus the four sources above (ISO-NE training, PJM 2027/28 report, ERCOT prices, ERCOT notice). New source descriptions are identical in both languages. English's optional NYISO “Zero crossing” copy point becomes “Supply ratio at which the curve reaches zero,” matching the existing Turkish explanation without changing mathematics. Root can add `source_metadata_lang: tr` afterward.

All remaining rule/access limits survive, including CAISO/SPP qualifications, dated Western participant lists, mixed capacity years/accreditation bases, actual versus illustrative inputs, EIA/ICE inferences and EQR limitations. The source's dated November 1 data-access statement remains historical; reading public documents on November 2 does not re-test live data rows.

## Verification evidence

Commands ran through `uv run python` in `/Users/egecanaktan/.codex/worktrees/4fde/USA_Energy_Market`, with the actual dashboard Markdown parser, lesson reader, lesson-row constructor and vendored KaTeX.

- TR/EN have identical 97 ordered math tokens, including block/inline types and content; all KaTeX expressions render with errors enabled. The original 87-token sequence survives after the one declared block replacement; 10 inline occurrences were added by the explanations and duration row.
- Identical 1,085 numeric-token occurrences and ISO-date multisets; identical source arrays and 24 container markers. Existing ordered inline code identifiers remain unchanged.
- Identity, track, minutes, labs and draft status match. `as_of` remains November 1; `updated` is November 2.
- Each language's full five-question quiz is byte-semantically unchanged after YAML loading: question/choice/explanation strings and answer indices all equal its baseline. Answer sequence remains `[2, 2, 1, 1, 2]`, four choices each.
- Actual `_read_lesson` / `_lesson_row` load and render without warnings. Both versions have 15 headings. TR HTML is 41,664 bytes; EN HTML 41,927 bytes.
- All **97 original arithmetic checks pass with exact rational arithmetic**, converting every Python floating literal to `Fraction` before execution. This spans every conversion-table cell, MISO season and annual weights, PJM normalization, five reliability examples, all-in, SEEM, hub ratios and quiz arithmetic. Nine extra interval/sign identities pass.
- Full-precision ISO-NE share is `3345/14 MW`. At $3,500: preliminary credit `176875/6` = $29,479.166666… and outage charge `-139375/2` = -$69,687.50. At $9,337: `13211855/168` = $78,641.994047… and `-10410755/56` = -$185,906.339285…. Rounded whole-dollar figures remain $29,479, $69,688, $78,642 and $185,906. The exact old-rate credit independently equals `1415*9337/(14*12)`.

An initial extra harness assertion used a wrongly transcribed expected rational number; it failed after all 97 checks had passed. The expected identity was corrected and the entire exact replay rerun successfully. No lesson value changed in response. `uv`'s inherited VIRTUAL_ENV mismatch warning was benign; it selected the worktree environment. No broad suite or browser matrix was run; integration checks remain with root.

## Reproduce the exact arithmetic replay — integration correction

The original wrapper converted float literals but left integer-only divisions as floating point.
That receipt-description defect was identified in the [scoped review](piyasa-haritasi-corrections-review.md).
The [permanent replacement](replay_market_map.py) converts every division to an explicit Fraction
quotient and executes the [same 97 original assertions](replay_market_map_arithmetic.py), followed
by all nine exact interval/sign identities. It passed against the installed batch on 2026-11-02.
No lesson number changed. Historical reviewed hashes below remain distinct from the
[installed metadata-adjusted hashes](installed-manifest.json).

From the repository root:

```bash
uv run python docs/handoff/english-lessons/replay_market_map.py
```

## Remaining scope and handoff

Independent scoped review is still needed before integration. In particular, this does not establish a complete ERCOT post-RTC settlement formula, a historical 2024/25 PJM F, final ISO-NE monthly invoices, the rate filing's acceptance details or the correctness of every inherited policy statement. Keep the draft status and source limits. Root owns metadata integration, full project checks, browser review, GitHub updates and publishing.

Output SHA-256:

- `piyasa-haritasi.corrected.tr.md`: `fa42c508f4fec77a06bd7870e16c2d7e84d98c450033717f4f1ad44e3d6b67c7`
- `piyasa-haritasi.corrected.en.md`: `d48e7132dea9b57763019ec3bf5d173953e2832c9166a7f3602e25896676f044`

Latest live rate-limit observation before handoff: **72% weekly usage**, `2026-11-01T23:46:38.310Z`, below the worker stop threshold of 80%.
