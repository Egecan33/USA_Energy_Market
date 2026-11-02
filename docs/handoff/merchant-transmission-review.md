# Merchant transmission source review — issue #29

Reviewed 2026-11-02 in `feat/merchant-transmission-mining` against the frozen extraction.

**Verdict: PASS. No reproduced blocking finding.** The extraction is suitable for integration as a structured account of this historical theoretical source. This does not verify current market rules or identify the supplied text with the final journal article.

## Inputs and scope

- Extraction: `data/mined/papers/joskow2005merchant.json`, SHA-256 `79985d06b4d001caaf5f9f58b2b6eb60f077e01ef924647e4e5d1ae43c59a3f7`.
- Source: `data/text/papers/joskow2005merchant.md`, SHA-256 `dde6a58429d6ef90281562cd306dafb13cafabf682ea7b2aafa3f0d140055524`.
- Read `docs/mining-guide.md`, the entire document schema, packet/registry identity, and all 65 extracted pages: cover, abstract, every section/box, extracted figures/captions, conclusion through page 62 and references through page 65. Nothing was skipped. Figures were inspected as extracted text, not as reconstructed plots.
- Reviewed every finding, quotation/page, mental model, limitation, implication, reference and proposed concept in the frozen JSON. No broad external source audit or comparison with the final 2005 article was performed.

The supplied source is **February 2003 NBER Working Paper 9534**, notwithstanding the registry's `joskow2005merchant` identifier, year and journal DOI. Summary, method, limitations and policy conclusion consistently disclose this distinction. The method correctly identifies analytical models/counterexamples and institutional discussion rather than an econometric estimate or contemporary project calibration.

## Finding support

The following page ranges were read in context; the quote column gives the exact extraction-marker page independently checked for each quoted passage.

| Finding | Material support checked | Quote page | Result |
|---|---|---:|---|
| 1 | Rent versus redispatch cost; conditional marginal investment benchmark and assumptions, pp.15–17 | 16 | Supported |
| 2 | Incumbent inframarginal rents and forward-right exposure, p.16 | 16 | Supported |
| 3 | Importing-monopolist strategic-substitutes condition versus exporting-area market power, pp.18–21 | 21 | Supported |
| 4 | Scarcity-price suppression versus useful market-power caps, administrative rationing and incomplete markets, pp.21–22 | 22 | Supported |
| 5 | Lumpy social benefit/private rent gap, preemption, timing and illustrative 600/300 MW, pp.23–26 | 23 | Supported |
| 6 | Deepening versus separable expansion, free-entry limits and mixed governance, pp.12–14,59 | 14 | Supported |
| 7 | Fixed-right payment shortfall sign and funding/allocation dependence, pp.10,27–29 | 10 | Supported |
| 8 | Small-increment availability/covariance comparison and diversification, pp.29–33 | 32 | Supported |
| 9 | TO/SO team incentives; conservative dispatch and excess investment signal under its particular model, pp.33–36 | 36 | Supported |
| 10 | Retained-right maintenance incentives versus sold-right liability and overshooting, pp.37–40 | 39 | Supported |
| 11 | Equal-length/resistance lossless three-node constraints and nonmonotone feasible rights, pp.40–48 | 47 | Supported |
| 12 | Normal-state harm versus contingency insurance and rights-market complexity, pp.48–51 | 50 | Supported |
| 13 | Free riding, absent participants and bypass hold-up/bargaining threshold, pp.51–55 | 54 | Supported |
| 14 | Complementary lines' bottleneck-rent game, pp.55–56 | 56 | Supported |
| 15 | Financing, hypothetical lead times, policy commitment and qualified regulatory conclusion, pp.56–62 | 61 | Supported |

All **15 quotations are literal substrings of the exact cited page**, including their line breaks. This independent check is stricter than merely finding normalized words elsewhere in the document. A finding's surrounding page range sometimes supplies more detail than its selected quote; those additional statements were read against that context.

## Fresh verification

`uv run kb mined validate joskow2005merchant` returned **checked 1, failed 0, errors 0**. The frozen hash was rechecked during independent quote validation.

Independent `Fraction` calculations checked eight mechanisms with explicitly reviewer-constructed inputs:

1. `(K-K_a) × spread` is the positive obligation-minus-revenue shortfall when allocated rights exceed actual capacity.
2. For a declining linear congestion-price curve, the integrated benefit of a lumpy expansion exceeds the terminal price times added capacity.
3. The social-minus-private availability revenue gap equals the covariance difference under the specified zero-mean shocks.
4. The source's one-third/two-thirds three-node flows conserve each nodal injection and aggregate demand.
5. The bypass bargain leaves the generator `(1-beta) I_T`, reproducing the stated investment threshold.
6. A linear-demand importing monopolist has `dq/dK = 1/2`, and its price-wedge signal exceeds marginal welfare gain by `(p_S-c_S)(1-dq/dK)`.
7. Selling rights on the incumbent's current capacity removes the local inframarginal-rent term in `eta+(K-K*) eta'`.
8. The two maintenance withdrawal conditions lie on opposite sides of the planner's eta-only signal with a positive congestion-price response to withdrawn capacity.

These checks test algebra/signs and interpretation; their chosen numbers are **not source observations or paper worked examples** and were not inserted into the extraction. The author's separate 69-expression KaTeX result was reported but was not rerun or claimed as independent evidence here. No broad application tests were needed for this source-only review.

## Limits and qualifications preserved

- The positive marginal benchmark remains conditional on competition, efficient nodal prices, free entry, no scale economies, well-defined feasible rights and forward markets. Importing-area market power and conservative operator incentives can over-incentivize; the paper does not establish universal underinvestment.
- Price times MW is a revenue/cost flow under the declared unit convention. Horizon conversion and discounting remain necessary before treating it as capital value. The static/dynamic period normalizations and distinct theta/mu meanings are explicitly disclosed.
- The malformed p.20 profit/inequality strings and p.32 Example 2 availability inconsistency are flagged. They were not silently repaired into authoritative source algebra. Legible surrounding equations and conditional conclusions remain usable.
- No numerical coordinates or welfare areas were invented from figures. The three-node inequalities are presented on the source's stylized domain, with no claim to a complete bidirectional/reactive/security model.
- The 600/300 MW comparison and ten-/three-year lead times are correctly illustrative. Historical SMD proposals, foreign examples and operating practices are not represented as current US facts.
- The source's proposed TO/SO integration is conditional on independence from generation and power marketing. The extraction does not turn it into an unconditional endorsement of generation/transmission/retail vertical integration.
- Congestion-right-financed merchant investment is identified as narrower than the taxonomy's broader merchant-project category. Open questions and proposed concepts are analytical follow-ups, not newly measured results.

## Recommended later lesson insertion

A nonredundant destination is `dashboard/content/lessons/tr/sft-muzayede.md`, immediately after the first warning under the worked example (`SFT'den geçmek ödemeyi garanti etmez`, around line 347), before the degenerate-auction warning. The existing lesson already explains model mismatch and underfunding; it does not distinguish that result from **efficient investment incentives**.

Suggested scope, supported by extraction findings 1 and 5 and source pp.16–17,23:

> **Gelir yeterliliği, yatırımın verimli olacağını göstermez.** Aynı şebeke modelinde hak ödemelerinin tıkanıklık gelirinden karşılanabilmesi, yeni bir iletim yatırımının toplumsal açıdan verimli ölçekte yapılacağını veya maliyetini geri kazanacağını kanıtlamaz. Joskow ve Tirole'nin Şubat 2003 tarihli NBER WP9534 çalışmasında, marjinal yatırımın özel getirisi ile toplumsal faydası ancak sıkı varsayımlar altında örtüşür. Büyük ve bölünemeyen bir genişlemede yatırımcının genişleme sonrası fiyat farkından kazandığı gelir, toplam tıkanıklık maliyeti tasarrufunun altında kalabilir. Bu tarihsel teorik ayrım, güncel bir PJM ödeme kuralı değildir.

Cite the actual working paper (`http://www.nber.org/papers/w9534`) or its correctly versioned source note with these extraction pages. Add source metadata and updated date when root applies the insertion; keep draft status and the existing as-of policy boundary. No new numeric example, quiz change, source re-audit or modification of the four frozen English pairs is needed for this paragraph.

No extraction/source edits, lesson changes, rendering, recorrection, mining mutation beyond the implementer's independent draft, commits, pushes or subagents were performed by this reviewer. This receipt is the reviewer's only repository write. Root and implementer received the verdict before completion. Last supplied weekly usage was 74%; no fresh quota measurement is claimed.

## Follow-up: installed SFT lesson scope warning

Reviewed 2026-11-02 against `22abe20` for `dashboard/content/lessons/tr/sft-muzayede.md`, SHA-256 `7be04c5c83f72ae23ac3f489608ef18a51f069bdb19c33e7328974bfef82562e`.

**PASS. No blocking support or preservation issue reproduced.** The actual two-paragraph warning adds the intended distinction between short-run revenue adequacy and efficient merchant investment. It is nonredundant with the preceding warning: that warning concerns mismatched auction/day-ahead network models and underfunding; the new one concerns investment scale, incentives and cost recovery even when rights are feasible on the same model.

The wording is supported by the fully read working paper: pp.16–17 supply the conditional marginal benchmark and named assumptions; p.23 compares the post-expansion rent on incremental capacity with the full congestion-cost saving. The warning correctly describes competitive nodal prices, no increasing returns and well-defined rights as examples rather than an exhaustive assumption list. It uses a conditional “can fall below,” explicitly identifies February 2003 NBER WP9534, and does not imply a new current PJM settlement rule. The appended bibliography record distinguishes the supplied working paper from the final 2005 journal article and locates the extracted pages. Its link does not claim that the NBER HTML was fetched successfully; support rests on the supplied full extracted PDF text.

Fresh independent checks established:

- Removing only the one new warning block leaves the previous lesson body byte-identical.
- All **126 actual-parser math tokens** and the **entire quiz structure/text/choices/answers** are unchanged.
- All **14 old source records** remain identical, including the original raw source-block prefix; exactly one correctly versioned source record was appended.
- Structural frontmatter, `status: taslak` and `as_of: 2026-11-01` remain unchanged; only `updated: 2026-11-02` is added outside sources.
- Actual `_read_lesson` / `_lesson_row` loading and rendering produce the warning with no warnings. There is **no English variant** of this lesson to update.

No formulas, amounts or quizzes changed, so this follow-up did not rerun the lesson's unrelated arithmetic or broad suites. The independent source/model checks above remain the basis for the added mechanism. Only this receipt section was appended; no lesson edit, commit or push. Last supplied weekly usage was 75%; no fresh usage measurement is claimed. The reviewer is standing by for the separately frozen issue #30 fix and has not begun that review during its TDD-red stage.
