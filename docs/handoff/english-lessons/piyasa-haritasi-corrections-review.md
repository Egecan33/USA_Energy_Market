> Historical preparation/review receipt, archived 2026-11-02. Hashes and statements below describe the reviewed temporary versions, before installation metadata. See the [integration receipt](README.md), [installed hashes](installed-manifest.json), and permanent replay commands there. Historical inline code snippets retain their original context and are not the installed replay entrypoints.

# Scoped paired-correction review: piyasa-haritasi, issue #26

Verdict: all five inherited findings ADDRESSED. No new important lesson drift or content blocker found. The corrected pair is ready for root's integration/publication checks as draft content; this is not a full market-rule audit, an integration-test result or a status upgrade. Bibliography-language metadata remains with root.

Reviewed frozen outputs:

- TR: `fa42c508f4fec77a06bd7870e16c2d7e84d98c450033717f4f1ad44e3d6b67c7`
- EN: `d48e7132dea9b57763019ec3bf5d173953e2832c9166a7f3602e25896676f044`

## Findings disposition

| Original finding | Result | Reason |
|---|---|---|
| ISO-NE overview equation lacks interval duration | ADDRESSED | Both formulas append duration in hours and define it. MW × $/MWh × hours now yields dollars. Payment is explicitly preliminary and excludes monthly adjustments. |
| ISO-NE rounded intermediate cannot reproduce old-rate payment | ADDRESSED | Both examples retain the full 22,300/28,000 fraction and require rounding only at the end. Credit/charge signs are explicit. |
| PJM auction lead-time conflict | ADDRESSED | Both tables separately state approximately 18 months for 2027/28 and 23 months for 2028/29. |
| PJM requirement/bill/historical-F simplifications | ADDRESSED | R and 156,013 MW are pre-FRR regional values; EE/PRD adjustments are acknowledged. The model states scaling factor 1 and regional-price proxy. The $1.89 historical-price result is now a sensitivity with F held fixed, not a historical bill. |
| ERCOT post-RTC settlement overstatement | ADDRESSED | The categorical time-weighted-average-plus-adders description is removed. Both versions limit the generic equation and explicitly leave detailed post-RTC Load Zone treatment unverified. |

I read both complete diffs against the reviewed originals and compared every changed explanation across languages. The English preserves the Turkish scope and reads naturally. NYISO's zero-crossing definition also receives the optional explanatory copy improvement without changing mathematics.

## Scoped evidence checks

Reopened the [ISO-NE June 5, 2025 Settlements Forum](https://www.iso-ne.com/static-assets/documents/100024/2025q2-sf-presentation.pdf), including its training disclaimer, scoring context and printed slides 22–23 (PDF pages 15–16). It explicitly divides PPR by 12 for a five-minute interval and then multiplies by the MW performance score. The lesson properly avoids using its historical rate as the current rate. Reopened [Market Rule 1 III.13](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_sec_13_14.pdf): relevant pages show the 10/1/26 stamp; interval scoring, signed payments, rate history and monthly adjustments support the bounded presentation. The original rate-change-filing limitation survives.

The [2027/28 BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2027-2028/2027-2028-bra-report.pdf) and [2028/29 BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf), each printed page 5, independently confirm their different approximate lead times. The new PJM boundaries also match the already reviewed local Audit B and field-guide descriptions. My attempt to reopen Manual 18 timed out; I do not claim to have independently re-read that PDF in this pass.

My attempts to reopen ERCOT's [Market Prices page](https://www.ercot.com/mktinfo/prices/index.html) and [implementation notice](https://www.ercot.com/services/comm/mkt_notices/M-C110525-01) returned 403. The correction is accepted for removing the unsupported full-formula claim and preserving the uncertainty; this review does not independently certify a current complete ERCOT formula or all wording on those blocked pages.

## Fresh independent checks

Ran through `uv run python` in the specified worktree, using the actual dashboard parser/renderer and vendored KaTeX:

- Pair-identical 97 ordered math tokens, including token type and exact content; all render in KaTeX with errors enabled. Comparing block formulas to the originals finds exactly one changed block: the declared duration factor.
- Pair-identical 1,085 numeric-token occurrences and identical 58-source arrays and source-section bytes. Original sources are preserved except the two declared expanded section descriptions; four sources are appended.
- Complete parsed quizzes equal each language's original quiz, including every question, choice, explanation and answer. Answers remain `[2, 2, 1, 1, 2]`.
- Identity/track/minutes/labs/status/as_of match the originals; `status: taslak` remains. Both add only `updated: 2026-11-02` to those metadata fields.
- All original ordered inline code identifiers and 24 container markers survive. Both rendered versions retain 15 headings.
- All 97 original arithmetic checks pass after independently transforming every division into an explicit Fraction quotient, including integer-only divisions. All nine additional exact interval/sign identities pass.

No broad suite, browser review or repository mutation was performed. The inherited VIRTUAL_ENV warning is unchanged; uv chose this worktree's environment.

## Verification-record hygiene

The author's report calls its wrapper wholly exact rational arithmetic, but that wrapper converts only float literals. Expressions such as `12000/365` and `22300/28000` consequently remain floating point. This is a report-description issue: my independent wrapper also replaces every division with `Fraction(left)/Fraction(right)` and all 97 checks pass. The nine explicitly Fraction-based interval/sign checks pass exactly as written. Root should amend that wrapper or narrow its description before retaining the receipt as an exact-arithmetic reproduction record. It is not an outstanding lesson arithmetic blocker.

All broader access, CAISO/SPP, mixed-period/accreditation, Western participation, EQR and EIA/ICE qualifications remain untouched. No full rule-audit or verified-status claim was introduced. The supplied report and this review are supporting receipts; root still owns integrated build/check/browser evidence and issue closure.

Latest live weekly usage checked at the start of this pass: 72%, 2026-11-01 23:50:08 UTC, below the 80% guard.
