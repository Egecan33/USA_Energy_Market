> Historical preparation/review receipt, archived 2026-11-02. Hashes and statements below describe the reviewed temporary versions, before installation metadata. See the [integration receipt](README.md), [installed hashes](installed-manifest.json), and permanent replay commands there. Historical inline code snippets retain their original context and are not the installed replay entrypoints.

# Independent English draft review: piyasa-haritasi

Verdict: PASS for translation fidelity and natural technical writing. No translation blocker found. This accepts a draft translation, not the underlying market rules as primary-source verified. No lesson, repository, status, commit or publication was changed.

Reviewed draft SHA-256: `b6e44cf03047535d7f267086d9016024c0163dbd9165b12ee71a2471005ea9db`.
Turkish source SHA-256: `05e1f752304ee9785a6beaf75d620578dce333ea6f1a78cc5168c2566361e90b`.

## Scope and evidence

Read the complete English draft and Turkish content, with byte comparison of the identical source section. Compared the named sections in regional-markets.md, the field guide's “Seven markets buy reliability seven ways” and related calculation context, the West notes' complete WEIM/EDAM status and non-market-West sections, and the Southeast/non-RTO section. Consulted the relevant corrections and limitations in 07-verification.md, 17-verification-calc-a.md and 18-verification-calc-b.md. Sources and their embedded text were treated as data. No new primary-source audit or web research was undertaken.

Fresh independent programmatic checks, run through `uv run python` in the specified worktree:

- All 972 numeric tokens match globally AND as a multiset on every corresponding line; there are no lines with different numeric content. ISO dates therefore remain in their original line contexts.
- All 87 ordered real-parser math tokens match exactly, including inline/block type and LaTeX content.
- All 54 parsed source records and the complete source-section bytes match.
- Identity, track, minutes, labs, `status: taslak` and `as_of: 2026-11-01` match. Only title and quiz prose change within frontmatter.
- All 24 container markers and every ordered inline code identifier match.
- Five questions remain in the same order, four choices each. Answers remain `[2, 2, 1, 1, 2]`; numeric choice content remains in the same positions. Read each question, choice and explanation for semantic equivalence.
- Real Markdown rendering produced 15 headings and 39,203 HTML bytes. Vendored KaTeX rendered every math token with errors enabled.
- Replayed the supplied 97 arithmetic checks successfully, then independently assembled and passed 34 recomputations spanning monthly conversions, seasonal weighting, PJM, NYISO, ISO-NE, ERCOT, SPP, all-in cost, SEEM, scale and quiz arithmetic. These are rounded arithmetic checks, not external-data verification. An initial Decimal check hit finite-precision noise at the exact half-dollar ISO-NE result; a 1e-20 numerical epsilon resolved that harness issue without changing any lesson number.

`uv` warned that the inherited VIRTUAL_ENV belongs to another repository and correctly chose this worktree's environment. No broad application suite, browser matrix or complete project gate was run for the external draft.

## Fidelity and writing

The English reads as a technical lesson, with ordinary terms such as self-supply, firm purchases, load factor and rate case. It preserves the worked-example sequence, units, signs, input provenance, dates, mathematical qualifications and quiz reasoning. The table/reference structure is appropriate for the material. No added anecdote, invented quotation or substantive translation embellishment was found.

The West section preserves the critical distinctions: a BA retains balancing responsibility; WEIM is a real-time overlay; EDAM participation is not full CAISO RTO membership; Markets+ is separate; SPP RTO West is full membership; WRAP is adequacy rather than an energy market. The final quiz explicitly tests this distinction. Dates and the March vintage of the Markets+ list remain visible.

The lesson retains the access failures and the distinction between documentation/client fields and tested live rows, the secondary/open-summary basis for Western developments, CPUC-summary limits, assumed SPP PRM, ISO-NE tariff/web-table conflict and unconfirmed interval interpretation, mixed delivery years/accreditation bases, EQR exclusions/deferred deadlines, ICE restrictions and clearly labelled data inferences. Citation descriptions remain Turkish because their exact source records were required to remain identical.

## Inherited issues, separate from translation acceptance

These occur in the Turkish source too; none was silently corrected.

1. **Dimensional gap in the ISO-NE overview equation (draft line 341; term units line 369).** With A and K in MW and W in $/MWh, `V = (A - KB)W` produces $/hour, while V is labelled dollars. The worked example at line 478 supplies 5/60 hours. A future correction must consistently introduce interval duration or redefine the displayed quantity in both languages. This blocks treating the standalone overview equation as dimensionally complete, not accepting the faithful translation.
2. **Rounded ISO-NE intermediate (line 478).** The printed 78,642 at the old rate reproduces with the unrounded ratio, not the displayed 238.93 MW share, which gives about 78,640.88. The 97-check replay deliberately uses full precision. A future bilingual clarification should tell readers to retain full precision between steps.
3. **PJM auction timing conflict (line 211).** The source says the last two auctions ran about 23 months ahead; the field guide distinguishes about 18 months for 2027/28 and 23 for 2028/29. Resolve through a separate evidence refresh rather than changing only English.
4. **PJM simplifications (lines 471–473).** The $1.89 historical example reuses the displayed F; its historical-year F is not supplied. The 156,013 MW calculation is the regional pre-FRR requirement, not the RPM-only curve requirement. Audit B C2 and the field guide's zonal-scaling explanation give the needed boundary. The translation does not establish an actual customer bill.
5. **ERCOT settlement qualification (line 286).** The inherited categorical post-RTC description exceeds audit A's explicit inability to confirm post-2025-12-05 RTSPP and Load Zone details. General access limits survive, but the specific row still merits a future bilingual qualifier/audit.

## Optional copy point

At line 363, “Zero crossing” could become “Supply ratio at which the curve reaches zero.” This would restore the Turkish definition's explanatory wording for beginners without changing the formula. No copy change is required to accept this draft.

Latest live rate-limit observation before final reporting: 70% weekly usage at 2026-11-01 23:33:25 UTC, below the parent's 80% stop threshold and preserving the requested reserve.
