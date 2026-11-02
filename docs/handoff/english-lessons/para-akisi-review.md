> Historical preparation/review receipt, archived 2026-11-02. Hashes and statements below describe the reviewed temporary versions, before installation metadata. See the [integration receipt](README.md), [installed hashes](installed-manifest.json), and permanent replay commands there. Historical inline code snippets retain their original context and are not the installed replay entrypoints.

# Independent review: para-akisi English draft

Reviewed 2026-11-02. Read-only review of [para-akisi English](../../../dashboard/content/lessons/en/para-akisi.md) against the complete Turkish lesson in `/Users/egecanaktan/.codex/worktrees/4fde/USA_Energy_Market`, the author's report, all six research sections named in tracks.yaml, and relevant local verification material. No lesson edits, repository edits, commits, pushes, primary-source recertification or broad suite. This report is the only artifact written.

## Two verdicts

1. **Translation fidelity and English writing: PASS.** No translation-introduced payment reversal, changed arithmetic input, lost qualification or answer-key defect found. The English is readable and uses standard US terms. It preserves draft status, the 2026-11-01 as-of date, interested-party attribution, dated observations, illustrative assumptions, and the explicit access/coverage/verification limits. Example 5's tariff-based wording appropriately avoids presenting calculated charges as a downloaded customer bill.
2. **Publication readiness of the shared lesson: HOLD for paired clarifications/corrections.** Several inherited teaching shortcuts remain; one assigns money to the wrong class of rights holder relative to the local research. Correct these in Turkish and English together before presenting the lesson as ready for publication. This verdict is about shared content, not a failed translation.

## Findings requiring paired attention

### 1. High: final PJM surplus recipient is misstated

EN line 324 and the same TR row say year-end surplus goes to FTR holders. The underlying research, `14-calc-ftr-virtuals-hedging.md` lines 367-375, distinguishes filling FTR deficiencies from the final disposition: after earlier stages and ARR deficiencies, remaining surplus goes to **ARR holders with net positive targets**. Its market comparison also names ARR holders. `18-verification-calc-b.md` lines 44-49 confirms the five-stage waterfall against M28 §8.4.2-4. This is an inherited who-receives error. Pair-correct the row and preserve the stage distinction. I did not reopen the manuals and do not claim a new primary audit.

### 2. Medium: the FTR formula is presented as a general PJM credit rule without its simplifying assumptions

EN lines 233-237 apply an unqualified congestion-rent ratio to every target. The local note14 lines 359-365 instead adds JOA amounts and charges on negative net targets to the pool; negative targets are charged in full, while positive participant-net targets are prorated. The lesson's expression would also prorate a negative target under shortage. For a concrete counterexample, CR=9,000, positive target=10,500, negative target=-1,500, JOA=0: note14's available pool is 10,500 and the positive target is fully paid, whereas the lesson's equation cuts it. Its symbols also do not specify DA congestion, unlike note14.

Pair-add an explicit positive-target, no-JOA, no-negative-target, initial-hourly-allocation scope, or replace the teaching expression with the sourced rule after paired review. Monthly/yearly true-ups matter: an hourly allocation is not a final lifetime payout. Quiz 5 is valid under the simplified assumptions, but those assumptions need to accompany it. Its statement that selling too many rights creates the shortfall also should not imply that this is the only cause; wholesale-design's constructed derate example demonstrates a different funding-gap mechanism.

### 3. Medium: other accounting identities need their model scope stated

The congestion dual equality at line 233 assumes the lossless dispatch-at-limits setting confirmed in verification17, and the MW × $/MWh expressions implicitly cover one hour. The make-whole expression at line 241 is a teaching offer-minus-energy-revenue identity, while verification17's confirmed PJM BOR target includes DA value, balancing value, earlier credits, reserve revenue, MRNO and reactive adjustments. The lesson currently cites the manual without saying it is simplifying those terms. Pair-add the lossless/one-hour and simplified-revenue assumptions. Example 2 independently verifies the stated unit-C cost and allocation, but the supplied data cannot independently prove four-hour commitment or that B sets LMP: other offers/load trajectories are absent.

### 4. Medium: supply formula omits LMP's local unit definition

At EN line 293, monthly E is kWh and A/S are $/kWh. Thus LMP in this expression must first be expressed in $/kWh. Its term table does not define LMP, although the earlier lesson uses $/MWh throughout. Note15 Calculation 9 explicitly defines this local LMP as $/kWh. Pair-restore that unit definition or state the /1,000 conversion. Otherwise a reader substituting the lesson's $45/MWh example directly gets a thousandfold energy-price error. This is inherited notation ambiguity; the worked household arithmetic itself uses the correct 0.874 MWh conversion.

### 5. Medium: Quiz 5's printed equality uses inconsistent precision

EN line 137 and TR: 7,500 × 0.8571 is **6,428.25**, not 6,428.57. The answer 6,428.57 correctly uses the unrounded fraction 9,000/10,500. Pair-write the calculation using the exact fraction, mark the decimal as approximate, and say that calculation retains full precision. Keep the correct answer and order. This is inherited, not a translation defect.

### 6. Medium: load-factor warning silently requires FPR

The fourth trap near line 476 gives 325/MW-day → 12.73/MWh at LF=1 and 21.22/MWh at LF=.6. These reproduce only with FPR=.9401 and scaling factor=1, matching Quiz 2. Without FPR they are 13.54 and 22.57. Pair-state the assumed 2028/29 FPR and factor locally. The formula and quiz already supply the required factor; the warning sentence is incomplete rather than the stated answers being incorrect.

### 7. Medium: household stack mixes geography and rounding conventions

EN lines 453-464 retain the inherited AEP-zone stack with Pennsylvania RPS. Note15 line 578 explicitly discloses this geographic mixture. The lesson calls it illustrative and names Pennsylvania, but should pair-add that it deliberately combines jurisdictions rather than describing an AEP-zone household's applicable compliance charge.

The energy rate is exactly **4.725 cents/kWh**. Half-even gives 4.72, while half-up gives 4.73; note15 prints 4.73. Pair-specify a rounding convention or display more precision, rather than changing only English. The monthly dollar amounts, supply 70.97, total 80.98 and capacity share 28.9% reproduce using full precision. This is an inherited reporting ambiguity, not different translated arithmetic.

### 8. Low: displayed charges do not sum to the stated fixed subtotal by one cent

Example 3 prints capacity 33,867.45 and NITS 18,920.17, whose displayed sum is 52,787.62. The unrounded sum rounds to the inherited 52,787.61. Pair-note that subtotals use unrounded amounts, or choose a consistent display policy. The full net ledger's 172,125.12 reconciles; no material accounting error found.

## Independent verification evidence

Ran a fresh focused Python replay through `PYTHONDONTWRITEBYTECODE=1 uv run --no-sync python -` in the source workspace. **86 checks passed**. The first attempt requested SciPy, which is absent from that workspace environment; it stopped before verification. No dependencies were installed. The successful replay solved the two-variable LP independently by exact rational feasible-vertex calculation and checked bus marginal prices and the limit shadow price by perturbation.

- 98 actual parser math tokens identical; all 36 raw source records byte-identical; matching metadata and body numeric token multiset; stable quiz choice-number positions and answers [1,3,1,2,0].
- Example 1: dispatch 60/240 MW, marginal prices 20/45/70, shadow price 75, congestion rent 9,000 and FTR targets 7,000.
- Example 2: credit 1,500, deviation rate 50/MWh, LSE-1 payment 700, alternative reliability rate 4.19/MWh, conditional on the supplied narrative.
- Example 3: all dollar lines, unit costs and shares, net 172,125.12, 79.26/MWh, full-precision fixed subtotal 52,787.61, annual saving 112,378.34.
- Example 4: both energy subtotals, total 114.50, derived 404.8 TWh, 46.35 billion cost, 1.288 billing ratio, 13.36 billion gap and credits 7.26/MWh.
- Example 5: ISO-NE sum 14.94 billion; AEP 60.14/58.34/155.14, FPL 133.50 from the locally documented base charge and six rates.
- Example 6: each dollar line and cents line, supply/transmission totals and capacity share. Explicit Decimal comparison reproduced the half-even/half-up tie.
- Quizzes/warning: correct answer amounts reproduced at full precision; inherited multiplier and FPR omissions reproduced separately as above.

TR SHA256: `924b209a6607acd11a23abaedb9194ab63b885abc7c32fb10c16a15d0c684661`.
EN SHA256: `3b92c37c5428d1be95d827179bf232d1c6c32b7ad334f365419f46c1458ee0a6`.

Sources remain inherited, dated evidence: local notes and verification records, not a fresh verification of tariff status, future reforms or monitor findings. Mon Power's allegation, the monitor's data-center attribution, RTO-incentive inference, anonymous API 403, unread CAISO/RENA details, private MSRS statements, missing residual breakdown and regional coverage gaps remain visible. Do not upgrade `status: taslak` based on this translation review.

Latest live rate-limit record checked before report: **70% weekly**, timestamp 2026-11-01T23:33:39.993Z; below the 80% stop threshold and preserving the owner's reserve.
