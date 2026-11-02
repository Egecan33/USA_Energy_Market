# Merchant transmission paper mining receipt

Prepared 2026-11-02 for issue #29 on `feat/merchant-transmission-mining`. The extraction is [joskow2005merchant.json](../../data/mined/papers/joskow2005merchant.json). The lead owns review disposition, pipeline integration, synthesis, full required checks, README/issue updates and publication. This task changed only the extraction and this receipt; no commits or pushes.

## Version and complete coverage

The packet reports registry ID `joskow2005merchant`, title Merchant Transmission Investment, authors Paul Joskow and Jean Tirole, registry year 2005 and 65 extracted pages. The supplied full text is explicitly **February 2003 NBER Working Paper 9534**, rather than the final 2005 article. That distinction is in the summary, method, limitations and interpretation; no final-version comparison or current-rule inference is claimed.

Read `docs/mining-guide.md`, the complete document schema and canonical taxonomy matches. Read the whole source before writing any extraction, in six contiguous ranges:

| Extraction-marker pages | Coverage |
|---|---|
| 1–12 | Cover, working-paper identity, abstract, introduction, institutional/rights background and start of investment classification |
| 13–24 | Deepening/expansion, conditional merchant benchmark, locational market power, scarcity/caps and lumpy expansion |
| 25–34 | Timing/preemption, stochastic rights, covariance/insurance and ownership/operator incentive setup |
| 35–44 | Operator optimization, maintenance contracts, contingent rights and three-node feasibility constraints |
| 45–54 | Changes to feasible sets, outage insurance, coordination, bargaining and hold-up |
| 55–65 | Complementary-link game, financing/lead times, regulatory commitment, full conclusion and references |

Page 62's brief conclusion continuation was read. The final page, 65, contains references 22–33 and was read through the final Wu et al. entry. No pages were skipped. Figure/caption material was read as extracted; no unavailable numerical coordinates were reconstructed.

Frozen source SHA-256: `dde6a58429d6ef90281562cd306dafb13cafabf682ea7b2aafa3f0d140055524`.

## Extraction content and limits

The frozen draft contains 15 findings, nine mental models, a 254-word summary, 14 canonical concepts, three proposed durable concepts, eight entities, ten references and six open questions. Proposed concepts are Network Deepening Investment, State-Contingent Transmission Right and Moral Hazard in Teams; no taxonomy file was modified.

Coverage includes rent versus congestion cost; the conditional marginal benchmark; incumbent retained/forward rights; importing versus exporting market power; scarcity-price suppression; lumpiness and preemption; integrated deepening; stochastic funding/rights; covariance-based insurance; conservative dispatch and team incentives; maintenance liability overshooting; loop-flow feasibility and rights reallocation; contingent outage value; bargaining/hold-up; complementary bottleneck gaming; and long-term financing/regulatory commitment.

Formulas retain source symbols and explicitly define model quantities/units. MW multiplied by currency/MWh is a money/hour flow, requiring matched duration and discounting before becoming an investment value. Static-period normalization is disclosed. Section-specific reuse of theta and mu is disambiguated. No author illustration is labelled observed project data and no invented worked figures were added.

Limitations explicitly preserve malformed/inconsistent extracted p.20 and p.32 algebra rather than silently repairing it, historical SMD/policy observations, lossless/stylized network assumptions, uncalibrated units and the distinct conditions behind each incentive distortion. The p.61 integrated TO/SO suggestion is expressly conditional on independence from generation/power marketing. The policy conclusion is attributed to the authors' historical theoretical analysis, not represented as empirical proof that regulation always outperforms merchant investment.

## Focused checks and review handoff

Fresh checks passed:

```bash
uv run kb mined packet joskow2005merchant
uv run kb mined validate joskow2005merchant
```

The final validation reports `checked 1, failed 0, errors 0`. Independently checked all 15 quotes as exact substrings of their own extracted pages and all 14 concepts against canonical taxonomy names. The actual dashboard parser extracted 69 formulas from finding/model prose; vendored KaTeX rendered all 69 with `throwOnError: true`. The schema/quote gate checks the extraction contract; it does not establish external factual truth or contemporary tariff validity.

Frozen extraction SHA-256 handed to the independent reviewer: `79985d06b4d001caaf5f9f58b2b6eb60f077e01ef924647e4e5d1ae43c59a3f7`.

Independent review was requested after freezing. No render/stubs/link/search/stats pipeline, lesson changes, recorrect, source text/catalog/transcript edits or broad repository checks were performed by this task. The source is over two decades old; its dated institutional discussion cannot establish current policy status. Use its mechanisms only with explicit model assumptions and fresh evidence when refreshing lessons.

Latest live weekly usage observed while finishing this receipt: 75% at 2026-11-02 00:11:45 UTC, below the delegated 80% guard and preserving the owner's reserve.
