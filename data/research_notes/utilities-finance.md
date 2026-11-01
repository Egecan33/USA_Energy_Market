# Utilities Business and Finance in the US Energy Market

*Current as of 2026-11-01. "p." page references are PDF page indices, which can differ from printed page numbers. "[snippet]" marks a fact seen only in search-result text because the underlying document could not be opened. Worked examples and everything under "Inferences" are my own arithmetic or reasoning; the arithmetic was checked by script.*

*Method note: the session's WebSearch budget ran out after one query on this topic (S&P RRA), so these notes rest on direct fetches of primary documents: investor decks on company IR sites, EEI, LBNL, the California Earthquake Authority, NJ BPU, the RAP guide, statutes on LII, FRED, and XBRL frames on data.sec.gov. Utility Dive articles were found through the publisher's own monthly sitemaps, not a search engine. Several sources were blocked and not worked around: www.sec.gov/Archives (HTTP 403, so filing facts come from company-hosted PDF copies or trade press), spglobal.com (403), eia.gov annual tables and STEO (403, though EPM Table 5.6.A opened), congress.gov/CRS (403), USDA (403), wapa.gov (TLS failure), scc.virginia.gov and docs.cpuc.ca.gov (DNS failure). Filing facts reported by trade press are secondary, and the link shows which source was used.*

## 1. How does this actually work, step by step, including a worked numeric example where one helps?

### Takeaway
A regulated utility earns a regulator-set return on the capital it has invested, so profit scales with rate base and not with kWh sold. Growth therefore equals capital spending, which has to be financed with cash flow, debt and new equity while keeping FFO/debt above rating-agency thresholds and bills politically tolerable. Every item in an investor deck maps to one of those constraints.

### Cited Findings

#### Legal foundation (settled law, history)
- Bluefield (1923): a utility may earn a return "equal to that generally being made at the same time and in the same general part of the country on investments in other business undertakings which are attended by corresponding, risks and uncertainties," but it "has no constitutional right to profits such as are realized or anticipated in highly profitable enterprises or speculative ventures" — [Bluefield, 262 U.S. 679](https://www.law.cornell.edu/supremecourt/text/262/679)
- Hope (1944): "the return to the equity owner should be commensurate with returns on investments in other enterprises having corresponding risks" and "sufficient to assure confidence in the financial integrity of the enterprise, so as to maintain its credit and to attract capital" — [Hope, 320 U.S. 591](https://www.law.cornell.edu/supremecourt/text/320/591)
- Federal Power Act section 205 requires FERC-jurisdictional transmission and wholesale rates to be "just and reasonable" — [16 U.S.C. 824d](https://www.law.cornell.edu/uscode/text/16/824d)
- FPA section 203 bars a public utility from selling, merging or acquiring jurisdictional facilities above $10 million without a FERC order — [16 U.S.C. 824b](https://www.law.cornell.edu/uscode/text/16/824b)
- FPA section 219, added in 2005, directed FERC to create incentive-based rate treatments for transmission — [16 U.S.C. 824s](https://www.law.cornell.edu/uscode/text/16/824s)
- Holding companies and their associates must give FERC the books and records relevant to costs incurred by an associated public utility — [42 U.S.C. 16452](https://www.law.cornell.edu/uscode/text/42/16452)
- State public utility commissions determine rates for regulated utilities, while most publicly owned utilities are not regulated by state commissions — [RAP Guide, p.210](https://www.raponline.org/wp-content/uploads/2023/09/rap-lazar-electricity-regulation-US-june-2016.pdf)

#### The revenue requirement machine
- Rate base is plant in service at original cost, less accumulated depreciation, plus working capital allowances, less accumulated deferred taxes, plus or minus other commission-approved adjustments — [RAP Guide, p.68](https://www.raponline.org/wp-content/uploads/2023/09/rap-lazar-electricity-regulation-US-june-2016.pdf)
- An investment generally enters rate base only if it is "both used and useful in providing service and prudently incurred" — [RAP Guide, p.68](https://www.raponline.org/wp-content/uploads/2023/09/rap-lazar-electricity-regulation-US-june-2016.pdf)
- Rate cases use a test year, either a recent actual year or a future estimated year, so that costs and revenues are compared on one annual basis — [RAP Guide, p.66](https://www.raponline.org/wp-content/uploads/2023/09/rap-lazar-electricity-regulation-US-june-2016.pdf)
- During construction, the normal method is to accrue an "allowance for funds used during construction" (AFUDC), which is added to rate base at in-service. Some regulators instead allow construction work in progress (CWIP) in rate base, which earns a current return — [RAP Guide, p.76](https://www.raponline.org/wp-content/uploads/2023/09/rap-lazar-electricity-regulation-US-june-2016.pdf)
- Regulatory lag is the gap between a cost change and the commission recognizing it in rates. Fuel adjustment clauses and "trackers" exist to close that gap between rate cases — [RAP Guide, pp.104, 119](https://www.raponline.org/wp-content/uploads/2023/09/rap-lazar-electricity-regulation-US-june-2016.pdf)
- Rate base growth raises prices "via depreciation and through debt interest payments & shareholder earnings" — [LBNL/Brattle 2026 update, p.46](https://emp.lbl.gov/sites/default/files/2026-07/Retail%20Price%20Trends_2026%20edition_JulyUpdate.pdf)
- Because equity costs more than debt, both the authorized ROE and the equity ratio feed the WACC embedded in rates, and cutting either is "one of the most direct ways to reduce the financing component of distribution rates" — [NJ BPU Phase 1 report, p.49](https://www.nj.gov/bpu/pdf/reports/EO26040117-%20EO%201%20Elec%20Utility%20Bus%20Model-%20Final%20Phase%201%20Report%20%287.15.26%29.pdf)

#### What rate cases look like in practice (current, dated)
- AEP's live cases show the usual pattern of asking high and settling lower. PSO asked 10.5% and settled 9.375% with a net increase of $149M against $181M sought. SWEPCO Texas asked 10.75% and settled 9.53%, $47.5M against $84M. APCo Virginia asked 10.5% and settled 9.8%. I&M Indiana asks 10.1% with a forward 2027 test year and a net $59M decrease that uses deferred regulatory liabilities — [AEP Q3 2026 deck, p.28, 2026-10-28](https://docs.aep.com/docs/newsroom/resources/earnings/2026-10/3Q26EarningsReleasePresentation.pdf)
- Long-run electric rate-review data, annual simple averages of quarterly values computed from the workbook — [EEI Rate Review, as of 2025-09-30](https://www.eei.org/-/media/Project/EEI/Documents/Issues-and-Policy/Finance-And-Tax/Quarterly-Financial-Updates/2025_Q3_Rate_Review_XLSX.xlsx):

| Year | Reviews filed | Awarded ROE | Requested ROE | Ask minus award | Regulatory lag (months) |
|---|---|---|---|---|---|
| 2010 | 61 | 10.36 | 11.16 | 0.80 | 10.4 |
| 2015 | 56 | 9.79 | 10.30 | 0.50 | 9.0 |
| 2019 | 76 | 9.64 | 10.18 | 0.53 | 7.9 |
| 2021 | 83 | 9.40 | 9.85 | 0.46 | 8.4 |
| 2022 | 89 | 9.46 | 10.05 | 0.59 | 8.0 |
| 2023 | 81 | 9.58 | 10.17 | 0.58 | 8.5 |
| 2024 | 82 | 9.73 | 10.39 | 0.66 | 8.7 |
| 2025 (Q1-Q3) | 53 | 9.64 | 10.51 | 0.87 | 9.5 |

#### Worked example A: from $1,000M of rate base to a bill (constructed for these notes; not market data)
Assumptions: 50/50 capital structure, 9.8% ROE, 5.5% cost of debt, 24% composite tax rate, 40-year life, and O&M plus property tax at 1.5% of rate base. After-tax WACC is 7.65% and pre-tax WACC is 9.20%.

| Component | Calculation | $M per year |
|---|---|---|
| Return on equity (net income) | 1,000 × 50% × 9.8% | 49.0 |
| Interest | 1,000 × 50% × 5.5% | 27.5 |
| Income tax gross-up | 49.0 / (1 - 0.24) - 49.0 | 15.5 |
| Depreciation | 1,000 / 40 | 25.0 |
| O&M and property tax | 1,000 × 1.5% | 15.0 |
| **Revenue requirement** | | **132.0** |

- That is 13.2% of rate base per year in year one. Spread over 30 TWh of sales it is 0.44 cents/kWh. It falls as depreciation shrinks the balance, which is why old rate base is cheap and new rate base is expensive.
- A 1-point ROE cut removes $5.0M of net income and $6.6M of revenue requirement, or 5.0% of it.
- Moving from 50/50 to 40/60 at the same ROE and debt cost removes $7.4M.
- The Virginia governor's expert proposed moving Dominion from 48% to 60% debt — [Utility Dive, 2026-10-20](https://www.utilitydive.com/news/virginia-governor-seeks-6-year-rate-freeze-if-dominion-nextera-merger-is-ap/833478/). With this example's inputs that shift is worth about $8.9M per $1,000M of rate base, before any offset from higher debt costs or weaker ratings.

#### Worked example B: why regulatory lag costs ROE (constructed; not market data)
Using example A's inputs on a $10,000M rate base with $800M of additions placed in service evenly through a year and none in rates. Average unrecovered rate base is $400M, half financed with new equity. Uncollected interest, depreciation and O&M total $27.0M pre-tax, cutting net income from $490.0M to $469.5M, while average equity rises from $5,000M to $5,200M. Earned ROE is 9.03% against 9.80% authorized, a 77 bp drag from one year of 8% growth. That is the arithmetic behind the industry's push for riders, formula rates and forward test years.

#### Worked example C: securitizing $1,000M versus rate-basing it (constructed; not market data)
- Rate base route: 20-year straight-line recovery at the 9.20% pre-tax WACC costs $142.0M in year one and $1,965.7M in total. PV at 5% is $1,316M.
- Securitization route: 20-year level debt service at 5.0% costs $80.2M per year and $1,604.9M in total. PV at 5% is $1,000M. Issuance costs are excluded.
- Customers save $361M nominal (18.4%), and the utility gives up $49.0M of first-year net income on the equity it would otherwise have earned on.

#### Worked example D: AEP's real plan, reconciled (figures from AEP; arithmetic mine)
- Sources and uses tie out: cash from operations $54.9B + net debt $44.4B + equity-type items $13.9B = $113.2B, which equals capex $100.4B + dividends $12.8B — [AEP deck, p.19](https://docs.aep.com/docs/newsroom/resources/earnings/2026-10/3Q26EarningsReleasePresentation.pdf)
- The equity-type line has five parts: $4.7B settlement of prior forwards, $3.0B previous ATM, $2.7B incremental ATM, $2.5B incremental marketed equity and $1.0B DRIP. Footnote 2 warns that "net debt capital raised" "could include equity-like instruments" — [AEP deck, p.19](https://docs.aep.com/docs/newsroom/resources/earnings/2026-10/3Q26EarningsReleasePresentation.pdf)
- Rate base goes from $87B (2026E) to $162B (2031E), which my arithmetic puts at 13.2% a year, against "9%-11%" annual operating EPS growth and "10%+" CAGR from the 2026 original guidance midpoint — [AEP deck, pp.14-15](https://docs.aep.com/docs/newsroom/resources/earnings/2026-10/3Q26EarningsReleasePresentation.pdf)
- S&P-basis FFO/debt is $7,525M / $51,258M = 14.68%. Moody's Credit Committee basis is $7,475M / $50,670M = 14.75%. Both reconciliations remove 50% of junior subordinated debentures ($2,375M) and all securitization bonds ($2,287M) from debt — [AEP deck, pp.32-33](https://docs.aep.com/docs/newsroom/resources/earnings/2026-10/3Q26EarningsReleasePresentation.pdf)

#### Holding companies: where capital and earnings actually sit
- Many IOUs are holding companies with multiple subsidiaries — [RAP Guide, p.27](https://www.raponline.org/wp-content/uploads/2023/09/rap-lazar-electricity-regulation-US-june-2016.pdf)
- AEP's YTD 2026 operating EPS by segment: vertically integrated utilities $2.74, wires utilities $1.40, Transmission Holdco $1.20, Generation & Marketing $0.52, Corporate & Other -$0.62, total $5.24 — [AEP deck, p.13](https://docs.aep.com/docs/newsroom/resources/earnings/2026-10/3Q26EarningsReleasePresentation.pdf)
- Parent-level debt is outside rate base but inside the credit picture. TXNM disclosed that additional holding-company debt could cut key credit measures by about 80 bp on Moody's method and 100 bp on S&P's. The company later said it had issued equity and repaid the term loan — [Utility Dive, 2026-09-14](https://www.utilitydive.com/news/blackstone-txnm-deal-faces-fresh-questions-from-new-mexico-doj/830292/)

#### How equity actually gets raised
- ATM programs, often structured as forwards. Xcel has entered multiple forward sale agreements under its ATM programs — [Xcel Q3 2026 10-Q, pp.11-12](https://d18rn0p25nwr6d.cloudfront.net/CIK-0000072903/f6cdf703-d706-47e4-9e56-ee32273aeabd.pdf)
- As of 2026-09-30, Xcel had 79.4 million shares unsettled on forwards and collared forwards with minimum expected proceeds of $5.8B. This locks in price now and delivers shares and cash later — [Xcel Q3 2026 10-Q, p.39](https://d18rn0p25nwr6d.cloudfront.net/CIK-0000072903/f6cdf703-d706-47e4-9e56-ee32273aeabd.pdf)
- Hybrids. Xcel Energy Inc. issued $800M of 5.75% fixed-to-fixed reset junior subordinated notes due 2056 in the first nine months of 2026 — [Xcel Q3 2026 10-Q, p.11](https://d18rn0p25nwr6d.cloudfront.net/CIK-0000072903/f6cdf703-d706-47e4-9e56-ee32273aeabd.pdf)
- Minority stake sales. AEP agreed to sell KKR and PSP 19.9% of its Ohio and Indiana-Michigan transmission companies for $2.82B, which AEP said was equivalent to issuing stock at about $170 when shares traded near $92 (history, January 2025) — [Utility Dive, 2025-01-10](https://www.utilitydive.com/news/aep-transmission-kkr-psp-investments-ohio-michigan/737005/)
- Mandatory convertible preferred. PG&E's 2026 share-count range depends on whether mandatory convertible preferred shares have converted, under a prospectus supplement filed 2024-12-03 — [PG&E Q3 2026 deck, p.19](https://s21.q4cdn.com/673114418/files/content_files/Q3_26-Earnings-Presentation.pdf)
- Refusing to issue. PG&E's stated principles include "avoid equity dilution at low stock price" — [PG&E Q3 2026 deck, p.10](https://s21.q4cdn.com/673114418/files/content_files/Q3_26-Earnings-Presentation.pdf)

#### Credit ratings: the binding constraint
- AEP's dashboard: S&P BBB/Stable, Moody's Baa2/Stable, Fitch BBB/Stable. FFO/debt is 14.7% (S&P) and 14.8% (Moody's), and Fitch FFO leverage is 5.1x. Targets are 14%-15% and 5.0x-5.5x. Downgrade thresholds are 13% sustained and 5.8x sustained. Liquidity is $7.4B net — [AEP deck, p.31](https://docs.aep.com/docs/newsroom/resources/earnings/2026-10/3Q26EarningsReleasePresentation.pdf)
- Agency views differ. AEP's Moody's FFO/debt is 14.8% on the "Credit Committee view" and 14.3% on the "External view," with the gap attributed to securitization — [AEP deck, p.31](https://docs.aep.com/docs/newsroom/resources/earnings/2026-10/3Q26EarningsReleasePresentation.pdf)
- A single multistate parent can sit in different notches by agency: FirstEnergy is S&P BBB+ (upgraded 2025-12-23) and Moody's Baa3 with positive outlook (2026-03-30) — [FirstEnergy Q3 2026 deck, p.18](https://s27.q4cdn.com/655807321/files/content_files/3Q26-FE-Strategic-and-Financial-Highlights.pdf)

#### Securitization mechanics as evidenced this session
- It spreads a cost over years, lowering the immediate bill impact, but advocates note it costs more in total than paying now as interest accumulates — [Utility Dive, 2026-10-07](https://www.utilitydive.com/news/virginia-regulators-approve-dominions-fuel-cost-recovery-securitization/832387/)
- Rating-agency treatment as AEP calculates it: S&P-basis and Moody's Credit Committee-basis debt exclude securitization bonds — [AEP deck, pp.32-33](https://docs.aep.com/docs/newsroom/resources/earnings/2026-10/3Q26EarningsReleasePresentation.pdf)
- California's SB 254 bars large electrical corporations from putting their share of the first $6 billion of fire-risk mitigation capex approved on or after 2026-01-01 in equity rate base — [SB 254 text](https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202520260SB254)
- SB 254 also allows an early securitization option for 2025 fires — [PG&E deck, pp.25-26](https://s21.q4cdn.com/673114418/files/content_files/Q3_26-Earnings-Presentation.pdf)

#### Wildfire liability mechanics (California, the extreme case)
- California is the only state that applies inverse condemnation's strict liability to privately owned utilities — [CEA SB 254 report, p.11, 2026-04-07](https://www.cawildfirefund.com/sites/wildfire/files/documents/2026/sb-254-natcatresiliencyreport4-7-26.pdf)
- Elsewhere, plaintiffs generally must prove negligence. In California property owners recover whether or not the utility was negligent, and who then absorbs the cost is decided separately by regulators — [Energy Institute at Haas, 2026-08-24](https://energyathaas.wordpress.com/2026/08/24/who-should-pay-for-utility-ignited-wildfires/)
- The claims waterfall: customer-funded self-insurance covers the first $1B; the Wildfire Fund then pays eligible claims; the CPUC reviews prudence within 12 months plus a possible 6-month extension after substantially all claims are paid — [PG&E deck, p.27](https://s21.q4cdn.com/673114418/files/content_files/Q3_26-Earnings-Presentation.pdf)
- If costs are allowed, the fund is not reimbursed. If disallowed, reimbursement is capped at 20% of T&D equity rate base at ignition — [PG&E deck, pp.26-27](https://s21.q4cdn.com/673114418/files/content_files/Q3_26-Earnings-Presentation.pdf)
- Two conditions matter. AB 1054 deems utility conduct reasonable unless a party creates serious doubt about it, and the cap does not apply if the utility acted with conscious or willful disregard of the rights and safety of others — [PG&E deck, p.17](https://s21.q4cdn.com/673114418/files/content_files/Q3_26-Earnings-Presentation.pdf)
- A 20% T&D rate base cap is roughly $4 billion for SCE — [CEA report, p.95](https://www.cawildfirefund.com/sites/wildfire/files/documents/2026/sb-254-natcatresiliencyreport4-7-26.pdf)
- Funding: AB 1054 raised about $21B, split between utility contributions and a customer charge of about $900M a year for 2019-2035. SB 254's Continuation Account adds about $18B through utility funding for 2029-2045 and the same customer charge for 2036-2045, about $3 a month on a PG&E bill — [PG&E deck, p.24](https://s21.q4cdn.com/673114418/files/content_files/Q3_26-Earnings-Presentation.pdf)
- The Continuation Account covers IOU-linked fires ignited on or after 2025-09-19 — [CEA report, p.18](https://www.cawildfirefund.com/sites/wildfire/files/documents/2026/sb-254-natcatresiliencyreport4-7-26.pdf)

#### How to read a utility investor deck: a working checklist, using AEP's Q3 2026 deck
- **Capex headline.** Check the window. AEP's "$100B" is 2027-2031, compared with a prior 2026-2030 plan, so part of the $22B "increase" is simply rolling a year forward — [AEP deck, pp.5, 19](https://docs.aep.com/docs/newsroom/resources/earnings/2026-10/3Q26EarningsReleasePresentation.pdf)
- **Mix.** Transmission 37%, generation 36%, distribution 22%, corporate and other 5% — [AEP deck, p.16](https://docs.aep.com/docs/newsroom/resources/earnings/2026-10/3Q26EarningsReleasePresentation.pdf)
- **Recovery.** About 90% of utility capital comes through reduced-lag mechanisms: 81% formula rates, riders and trackers, 7% forward test year, 12% historic test period (I mapped the two small slices from the chart's layout and legend order). Slide 26 lists the mechanisms by state — [AEP deck, pp.16, 26](https://docs.aep.com/docs/newsroom/resources/earnings/2026-10/3Q26EarningsReleasePresentation.pdf)
- **Rate base CAGR against EPS CAGR.** Note the base year. AEP's CAGR uses the original 2026 guidance midpoint — [AEP deck, p.14](https://docs.aep.com/docs/newsroom/resources/earnings/2026-10/3Q26EarningsReleasePresentation.pdf)
- **Earned against authorized.** AEP's regulated ROE was 9.5% for the twelve months to 2026-09-30, against a blended authorized 9.7%, up from 8.8% in 2023, with 9.5% forecast for 2030 onward — [AEP deck, p.29](https://docs.aep.com/docs/newsroom/resources/earnings/2026-10/3Q26EarningsReleasePresentation.pdf)
- **Equity share of new capital.** AEP says 24% of the incremental $22B is equity — [AEP deck, p.19](https://docs.aep.com/docs/newsroom/resources/earnings/2026-10/3Q26EarningsReleasePresentation.pdf)
- **Load claims.** Separate signed from unsigned. AEP's 84 GW "contracted" includes LOAs, and 35 GW is signed ESAs — [AEP deck, pp.18, 27](https://docs.aep.com/docs/newsroom/resources/earnings/2026-10/3Q26EarningsReleasePresentation.pdf)
- **Non-GAAP bridge.** YTD reported GAAP EPS was $5.10 against operating EPS of $5.24 — [AEP deck, p.36](https://docs.aep.com/docs/newsroom/resources/earnings/2026-10/3Q26EarningsReleasePresentation.pdf)
- **Affordability claims.** AEP's "up to $21B" of fixed-cost offsets is a projection for residential customers of the vertically integrated utilities over the life of signed ESAs, not a rate cut — [AEP deck, p.5](https://docs.aep.com/docs/newsroom/resources/earnings/2026-10/3Q26EarningsReleasePresentation.pdf)
- **Footnotes.** AEP's rating metrics are "as calculated by AEP and may not include all adjustments that could be made by the rating agencies" — [AEP deck, p.31](https://docs.aep.com/docs/newsroom/resources/earnings/2026-10/3Q26EarningsReleasePresentation.pdf)

### Inferences
- Rate base growth overstates EPS growth by roughly 3 points at AEP. The gap reflects share dilution, parent interest and lag. Any plan with rate base CAGR close to EPS CAGR deserves scrutiny of its funding assumptions.
- AEP sits about 170 bp above its 13% threshold. On its own S&P figures that is roughly $6.6B of additional debt or about $860M less FFO before the threshold is hit, which is modest against a $58B external funding need. This is why adverse rate orders matter more than their EPS effect suggests.
- Lag tools have changed the risk profile: with roughly 90% of capital under reduced-lag recovery, the main risk migrates from timing to outright political disallowance or rate freezes.
- The ask-minus-award gap widened from about 0.5 to about 0.9 points by 2025. Utilities raised asks as Treasuries rose while commissions moved little.
- Example C's trade suggests why utilities would prefer rate base for routine assets and accept securitization for costs a commission might otherwise disallow or defer.

### Gaps
- I could not open a primary description of securitization's standard structure. From background knowledge, not confirmed this session: a bankruptcy-remote special-purpose issuer, a financing order, an irrevocable nonbypassable customer charge and a true-up mechanism. The second attempt to re-read SB 254's financing sections returned 403, so the bill's mechanics beyond the $6B equity exclusion rest on PG&E's summary.
- FERC's ROE methodology orders themselves were not opened (ferc.gov is unavailable from this environment), so the DCF/CAPM/risk-premium model details are not covered here.
- Tax normalization, deferred tax treatment and tax-credit transferability in rate cases were not researched.

## 2. Who are the players, what are their incentives, and who pays whom?

### Takeaway
IOUs serve about two-thirds of customers and are the only segment that must pay equity investors, which makes them the center of the capital supercycle and the political fight. Public power and co-ops finance at cost with no ROE, federal PMAs and TVA sit outside the state-regulated model, and insurers, infrastructure funds, hyperscalers and governors have all become direct players in utility finance.

### Cited Findings

#### Ownership segments (dated)
- Share of utilities, customers and generation: public power 59%, 15%, 9%; co-ops 26%, 13%, 4%; IOUs 5%, 66%, 34%. Totals exclude federal agencies, marketers, CCAs, behind-the-meter and non-utility generators. APPA does not date the table on the page — [APPA Stats and Facts](https://www.publicpower.org/public-power/stats-and-facts)
- IOUs represent about 70% of national electricity sales — [Utility Dive, 2026-07-27, citing LBNL](https://www.utilitydive.com/news/utility-profits-in-the-crosshairs-amid-affordability-concerns/825610/)
- EEI member companies serve nearly 250 million Americans, and the 37 EEI Index companies had market capitalization above $1.1 trillion on 2025-12-31 — [EEI 2025 Financial Review summary](https://www.eei.org/-/media/Project/EEI/Documents/Issues-and-Policy/Finance-And-Tax/Financial_Review/FinancialReview_2025_ExecutiveSummary.pdf)
- IOU aggregate rate base rose from $1.11 trillion in 2019 to $1.25 trillion in 2024 in real 2025 dollars, based on FERC Form 1 — [LBNL/Brattle, p.46](https://emp.lbl.gov/sites/default/files/2026-07/Retail%20Price%20Trends_2026%20edition_JulyUpdate.pdf)

#### Public power
- Public power utilities serve about 2,000 towns and cities and employ more than 100,000 workers. APPA reports a 2024 average residential rate of 14 cents/kWh and says customers pay 14% less on simulated bills. This is the trade association's own framing — [APPA Stats and Facts](https://www.publicpower.org/public-power/stats-and-facts)
- Public power districts generally have dedicated boards elected by voters, a different accountability channel from a state rate case — [RAP Guide, p.44](https://www.raponline.org/wp-content/uploads/2023/09/rap-lazar-electricity-regulation-US-june-2016.pdf)
- LBNL attributes only a minority of the growing IOU-versus-public price gap to IOU capex financing. Other factors it lists are wildfire and storm exposure, POU access to low-cost debt and federal hydro, taxes, state policies aimed at IOUs, and service-territory differences — [LBNL/Brattle, p.46](https://emp.lbl.gov/sites/default/files/2026-07/Retail%20Price%20Trends_2026%20edition_JulyUpdate.pdf)

#### Cooperatives
- 830 distribution co-ops and 60 generation and transmission co-ops serve 42 million people and return more than $1.3B a year to members. NRECA says they serve 92% of persistent-poverty counties — [NRECA, 2026-09-09](https://www.electric.coop/electric-cooperative-fact-sheet)
- Survey data from 48 G&Ts project $88B of capex over ten years, more than double the forecast three years ago, with about 60% in the next five years and about 90% in power plants and transmission — [NRECA, 2026-09-09](https://www.electric.coop/electric-cooperative-fact-sheet)
- USDA's $9.7B New ERA program selected 16 co-ops for $7.3B, leveraging about $29B of spending, with grants up to 25% of project cost (history; current status unconfirmed) — [Utility Dive, September 2024](https://www.utilitydive.com/news/dairyland-cooperative-utilities-usda-new-era-clean-energy/726160/)
- USDA recently announced an Affordable Rural Cooperative program of $175M in loans and grants, per a consultant's op-ed — [Utility Dive, 2026-10-27](https://www.utilitydive.com/news/for-electric-cooperatives-winning-federal-state-funding-depends-on-4-cs/833299/)

#### Federal power: PMAs and TVA
- BPA is self-financing and does not depend on annual appropriations, with operations funded by revenues from power and transmission customers — [BPA Finance](https://www.bpa.gov/about/finance)
- BPA markets wholesale power from 31 federal hydro projects, one nonfederal nuclear plant and several small plants, runs about 15,000 miles of high-voltage lines, and provides about one-third of the power generated in the Northwest — [BPA Finance](https://www.bpa.gov/about/finance)
- SEPA markets power from federal reservoir projects at the lowest possible cost to consumers, owns no transmission and contracts with neighboring utilities to deliver — [SEPA](https://www.energy.gov/sepa/southeastern-power-administration)
- SWPA provides hydropower and transmission from Army Corps projects, whose releases can be set for non-power purposes — [SWPA](https://www.energy.gov/swpa/southwestern-power-administration)
- TVA may have no more than $30 billion of bonds outstanding at one time — [16 U.S.C. 831n-4](https://www.law.cornell.edu/uscode/text/16/831n-4)
- TVA Bonds outstanding were $21.2B at 2026-06-30, which leaves $8.8B of headroom by my subtraction, and it notes financing options outside the cap such as lease financings and energy prepayments — [TVA 10-Q for 2026-06-30, p.55](https://d18rn0p25nwr6d.cloudfront.net/CIK-0001376986/81ff73a3-2df8-47fe-a5db-977396022076.pdf)
- TVA's board quorum is five members. It regained a quorum in January 2026 and has six members, and TVA warns that without one the board may lack authority to change direction or start new programs — [TVA 10-Q, pp.60, 63](https://d18rn0p25nwr6d.cloudfront.net/CIK-0001376986/81ff73a3-2df8-47fe-a5db-977396022076.pdf)

#### Incentives by player
- **IOU management and shareholders:** earnings grow with rate base, so capex is the growth engine. NJ BPU cites evidence that higher ROE can further incentivize capital spending — [NJ BPU report, p.50](https://www.nj.gov/bpu/pdf/reports/EO26040117-%20EO%201%20Elec%20Utility%20Bus%20Model-%20Final%20Phase%201%20Report%20%287.15.26%29.pdf)
- PG&E reports capex divided by O&M of 0.9 to 1.1 for 2024-2026F, against a 2025 peer average of 2.2 and a top decile of 2.8, and lists the ratio under "Affordability Enablers." Its cost strategy includes "identifying additional opportunities to convert expenses to capital expenditures" — [PG&E deck, pp.13-14, 18-19](https://s21.q4cdn.com/673114418/files/content_files/Q3_26-Earnings-Presentation.pdf)
- **Governors and elected regulators:** Indiana's governor removed a commissioner from the IURC after expressing displeasure over rate hikes — [Utility Dive, 2026-08-06](https://www.utilitydive.com/news/duke-energy-to-issue-10b-in-equity-to-capture-once-in-a-generation-gro/827039/)
- **Rating agencies:** Fitch says rising bills may make timely recovery harder — [Utility Dive, 2026-06-15](https://www.utilitydive.com/news/utility-sector-outlook-deteriorates-affordability-rates-fitch/822888/)
- **Infrastructure funds and private equity:** "long-duration yield oriented assets" attract infrastructure capital, per PwC — [Utility Dive, 2025-12-23](https://www.utilitydive.com/news/energy-industry-utility-ipp-mergers-pwc/808228/)
- **Large-load customers:** they pay directly for dedicated assets on negotiated terms. SoftBank and affiliates will pay for AEP's Piketon transmission project including an 11.35% base ROE that can move to 11.99% or 10.71% with cost and schedule — [Utility Dive, 2026-10-29](https://www.utilitydive.com/news/aep-transmission-data-center-earnings/873189/)
- **Insurers:** they paid $22.4B to LA fire survivors by 2025-12-31 and hold subrogation claims against utilities — [CEA report, p.16](https://www.cawildfirefund.com/sites/wildfire/files/documents/2026/sb-254-natcatresiliencyreport4-7-26.pdf)
- SB 254 gave utilities a right of first refusal over sales of insurers' subrogation rights — [PG&E deck, p.25](https://s21.q4cdn.com/673114418/files/content_files/Q3_26-Earnings-Presentation.pdf)

#### Who pays whom: following the money
- Investors received a record $35.9B of dividends in 2025, up 6.2% — [EEI 2025 Financial Review summary](https://www.eei.org/-/media/Project/EEI/Documents/Issues-and-Policy/Finance-And-Tax/Financial_Review/FinancialReview_2025_ExecutiveSummary.pdf)
- 35 of the 37 companies raised or reinstated their dividend in 2025 — [EEI Q4 2025 Dividends](https://www.eei.org/-/media/Project/EEI/Documents/Issues-and-Policy/Finance-And-Tax/Quarterly-Financial-Updates/2025_Q4_Dividends_Summary.pdf)
- Nationally, interest plus shareholder earnings added about 0.3 cents/kWh to prices from 2019 to 2025 in real terms, with larger effects in California (about 1.1 cents), the Southeast (about 0.8 cents) and New York (about 0.6 cents) — [LBNL/Brattle, p.46](https://emp.lbl.gov/sites/default/files/2026-07/Retail%20Price%20Trends_2026%20edition_JulyUpdate.pdf)
- Distribution averages about 35% of a customer's bill, recovered almost entirely through per-kWh charges — [Energy Institute at Haas, 2026-09-14](https://energyathaas.wordpress.com/2026/09/14/why-dont-we-pay-for-distribution-lines-like-roads/)
- Transmission is about 15% of a typical Connecticut residential bill, per a complaint at FERC — [Utility Dive, 2026-06-12](https://www.utilitydive.com/news/connecticut-ferc-eversource-avangrid-rto-adder-complaint/822770/)
- Wildfire-related costs are nearly 30% of PG&E's revenue requirement, and about $40B of wildfire spending has entered the rate base of the three large California utilities since 2019, per a CPUC commissioner — [Utility Dive, 2025-12-19](https://www.utilitydive.com/news/california-public-utilities-commission-return-equity-wildfires/808346/)
- Residential bills rose about $480 a year from 2019 to 2025, or 2.5% of the rise in household spending — [LBNL/Brattle, p.11](https://emp.lbl.gov/sites/default/files/2026-07/Retail%20Price%20Trends_2026%20edition_JulyUpdate.pdf)
- Data center transmission: FirstEnergy estimates about $250M of upgrades per GW — [Utility Dive, 2026-10-29](https://www.utilitydive.com/news/firstenergy-data-center-pipeline-maidsville/873149/)
- Exelon said about 4 GW of signed transmission security agreements carry $1B of posted collateral — [Utility Dive, 2026-07-31](https://www.utilitydive.com/news/exelon-data-center-load-new-jersey-battery-earnings/826686/)
- Entergy's Meta deal: $15B of capital, with the company saying Meta's tariff and contributions cover the facilities' cost — [Utility Dive, 2026-04-30](https://www.utilitydive.com/news/new-generation-adds-12b-entergy-capital-plan/818790/)

### Inferences
- Publicly owned utilities avoid ROE and income tax, but LBNL's work implies the IOU premium is not mainly a profit story. Municipalization campaigns that promise large savings need to show where those savings come from.
- Negotiated returns such as SoftBank's 11.35% will be cited by both sides: utilities as proof of market-clearing returns, advocates as proof that captive customers underwrite the cheaper regulated ROE. They reflect single-customer risk, so they are not a clean benchmark.
- The insurance industry is now a creditor-like stakeholder in California utility finance, which makes subrogation the swing issue in any liability deal.

### Gaps
- EIA ownership tables (Electric Power Annual 2.1-2.4, 8.x) returned 403, so customer, revenue and expense splits by ownership rest on APPA's undated table and LBNL.
- I found no primary data this session on municipal bond issuance volumes, debt-service coverage, or typical public power rating criteria, and none on CFC, CoBank or RUS loan volumes for co-ops.
- WAPA and CRS were unreachable, so PMA financing details, Treasury borrowing authority and the state of proposals to change PMAs are not covered. BPA's borrowing authority figure was not confirmed.
- From background knowledge, not confirmed this session: TVA's board sets its own rates without state PUC review. The 10-Q passages I opened describe a "ratemaking framework" but do not state the rule.
- New ERA's status after 2025 policy changes is unconfirmed; the USDA page returned 403.

## 3. What changed between 2024 and November 2026? Latest figures, rulings, auction results, prices and policy status with exact dates

### Takeaway
Three things changed together. Capex ramped from $178B in 2024 to a projected $239B in 2026, and plans are still being raised. Affordability became an electoral issue that produced ROE cuts, rate freezes and merger conditions. Long rates rose to about 5%, pulling the sector behind the market in 2026. California is the sharpest stress case, because no liability reform passed in 2026 and both major IOUs are on the edge of their ratings.

### Cited Findings

#### Current status: prices and rates (dated)
- US residential price was 18.16 cents/kWh in August 2026 against 17.57 a year earlier (+3.4%). Commercial was 14.47 against 13.87 (+4.3%), industrial 9.64 against 8.98 (+7.3%), and all sectors 14.87 against 14.15 (+5.1%) — [EIA EPM Table 5.6.A, released 2026-10-23](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_5_06_a)
- State extremes in August 2026: Hawaii 47.18 cents against 38.53; Virginia 17.64 against 15.85 (+11.3%); Maryland 21.40 against 19.89 (+7.6%); Connecticut 24.51 against 30.17 (-18.8%) — [EIA EPM Table 5.6.A](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_5_06_a)
- CPI electricity rose 4.4% year over year in September 2026, against 3.7% for all items (my calculation from index levels) — [FRED CUSR0000SEHF01](https://fred.stlouisfed.org/series/CUSR0000SEHF01); [FRED CPIAUCSL](https://fred.stlouisfed.org/series/CPIAUCSL)
- EIA's October outlook projects a 2026 average residential price of 18.2 cents/kWh, up from 16.5 in 2024, as quoted in an op-ed — [Utility Dive, 2026-10-27](https://www.utilitydive.com/news/for-electric-cooperatives-winning-federal-state-funding-depends-on-4-cs/833299/)
- The 10-year Treasury was 4.98% on 2026-10-29. The 2026 range was 3.97% (2026-02-27) to 5.31% (2026-10-05), and the October average through the 29th was 5.14% — [FRED DGS10](https://fred.stlouisfed.org/series/DGS10)
- Moody's seasoned Baa yield averaged 6.47% in September 2026 against 5.74% in October 2025. The fed funds rate averaged 3.75% in September 2026 against 5.33% in January 2024 — [FRED BAA](https://fred.stlouisfed.org/series/BAA); [FRED FEDFUNDS](https://fred.stlouisfed.org/series/FEDFUNDS)

#### Current status: ROE
- S&P RRA: average authorized electric ROE was 9.84% in H1 2026, equal to full-year 2025. Excluding limited-issue riders it was 9.79% against 9.77%. The trailing 12-month average to 2026-06-30 was 9.82%. H1 2025 was 9.68% and full-year 2024 was 9.74% [snippet] — [S&P Global, 2026-09-03](https://www.spglobal.com/market-intelligence/en/news-insights/research/2026/09/average-gas-roe-edges-down-as-electric-holds-firm-in-h1-2026)
- LBNL confirms the slight upward trend as interest rates rose, with California and the Southeast above other regions and New England and New York below — [LBNL/Brattle, p.65](https://emp.lbl.gov/sites/default/files/2026-07/Retail%20Price%20Trends_2026%20edition_JulyUpdate.pdf)
- California, December 2025 decision: ROEs cut 0.30 points to PG&E 9.98%, SCE 10.03%, SDG&E 9.93%, SoCalGas 9.78% — [Utility Dive, 2025-12-19](https://www.utilitydive.com/news/california-public-utilities-commission-return-equity-wildfires/808346/)
- Indiana: the IURC's July 2026 affordability report said multi-year plans may justify lower ROEs and urged required RTO membership, which would end the 0.5-point adder. Analysts say the IURC recently called 9.1%-9.9% a "reasonable range." I&M has a 9.85% authorized ROE and earned 12.6% over the 12 months to 2026-03-31 — [Utility Dive, 2026-07-16](https://www.utilitydive.com/news/indiana-urc-affordability-utility-roe-tracker/825409/)
- New England transmission: FERC on 2026-03-18 cut base ROE to 9.57% from 10.57% after 15 years of litigation, with a 12.09% total cap including incentives — [Utility Dive, 2026-03-20](https://www.utilitydive.com/news/ferc-rwe-pjm-interconnection-iso-ne-roe-eversource/815296/)
- Refunds total about $1.5B: Eversource about $880M, Avangrid about $203M, and National Grid about $260M per Jefferies. Rates fall about $140M a year per the Maine Public Advocate — [Utility Dive, 2026-04-07](https://www.utilitydive.com/news/eversource-avangrid-ferc-roe-refund-iso-ne/816797/)
- Refunds are due by 2027-05-20. New England owners filed on 2026-04-30 for 11.39% effective June 30 using FERC's method on current data, and are also appealing — [Utility Dive, 2026-05-01](https://www.utilitydive.com/news/new-england-transmission-ferc-eversource-roe/819055/)
- Eversource took a $62M Q2 2026 charge for the pending refund — [Utility Dive, 2026-08-04](https://www.utilitydive.com/news/eversource-energy-earnings-transmission-roe-offshore-wind/826928/)
- MISO transmission: the D.C. Circuit in June 2026 upheld FERC's October 2024 order setting a 9.98% base ROE (from 10.02%) and its refund periods — [Utility Dive, 2026-06-11](https://www.utilitydive.com/news/dc-appeals-court-ferc-roe-refund-miso-transmission/822605/); [opinion](https://media.cadc.uscourts.gov/opinions/docs/2026/06/25-1045-2176977.pdf)
- RTO adder: the Sixth Circuit in January 2025 told FERC to strip the 0.5-point adder from Duke and FirstEnergy's Ohio utilities — [Utility Dive, 2025-01-21](https://www.utilitydive.com/news/appeals-court-ferc-roe-transmission-adder-aep-duke-firstenergy/737791/)
- Regulators from about 35 states urged FERC to limit the adder in June 2025 — [Utility Dive, 2025-06-30](https://www.utilitydive.com/news/state-utility-oms-opsi-nescoe-spp-ferc-roe-transmission-incentive/751933/)
- Connecticut filed a complaint against Eversource and Avangrid's adder in June 2026 — [Utility Dive, 2026-06-12](https://www.utilitydive.com/news/connecticut-ferc-eversource-avangrid-rto-adder-complaint/822770/)

#### Current status: capex
EEI industry series, updated March 2026, with 2026P functional split as of September 2026 — [EEI Industry Capital Expenditures](https://www.eei.org/-/media/Project/EEI/Documents/Issues-and-Policy/Finance-And-Tax/EEI-Industry-Capital-Expenditures.pdf):

| Year | 2021 | 2022 | 2023 | 2024 | 2025 | 2026P | 2027P | 2028P | 2029P | 2030P |
|---|---|---|---|---|---|---|---|---|---|---|
| $B | 134.1 | 147.7 | 171.9 | 178.2 | 204.1 | 238.8 | 262.1 | 275.7 | 287.8 | 296.3 |

- 2026P split: generation $80.4B (34%), distribution $72.3B (30%), transmission $44.5B (19%), gas-related $28.6B (12%), other $13.0B (5%). 2025P was $63.2B, $66.0B, $37.6B, $28.5B and $12.6B — [EEI, p.3](https://www.eei.org/-/media/Project/EEI/Documents/Issues-and-Policy/Finance-And-Tax/EEI-Industry-Capital-Expenditures.pdf)
- EEI's total is $1.36 trillion for 2026-2030 against $1.44 trillion for all of 2016-2025 — [EEI, p.1](https://www.eei.org/-/media/Project/EEI/Documents/Issues-and-Policy/Finance-And-Tax/EEI-Industry-Capital-Expenditures.pdf)
- Fitch expects annual sector capex to rise at a low- to mid-teens rate from 2026 to 2030, faster than EEI's implied 7.7% CAGR from 2025 to 2030 — [Utility Dive, 2026-06-15](https://www.utilitydive.com/news/utility-sector-outlook-deteriorates-affordability-rates-fitch/822888/)
- PowerLines' review of 51 IOU earnings calls counts at least $1.4T through 2030, more than 21% above the $1.1T outlined a year earlier — [PowerLines, 2026-04-14](https://powerlines.org/utilities-are-planning-to-spend-1-4-trillion-on-capital-expenditures-through-2030-as-utility-bills-rise-study-finds/)
- By region, PowerLines shows the South at $572B, Midwest $272B, West $225B and Northeast $195B. Regional totals overlap — [Utility Dive, 2026-04-15](https://www.utilitydive.com/news/utility-investment-plans-jump-21-further-threatening-affordability-power/817524/)

Largest disclosed plans, latest found:

| Company | Plan | Window | As of | Funding and notes | Source |
|---|---|---|---|---|---|
| AEP | $100B | 2027-31 | 2026-10-28 | $13.9B equity-type; rate base $87B to $162B | [AEP deck](https://docs.aep.com/docs/newsroom/resources/earnings/2026-10/3Q26EarningsReleasePresentation.pdf) |
| Duke | $103B | Five-year | 2026-02 | $10B common equity 2027-30; $600M ATM priced | [UD Feb](https://www.utilitydive.com/news/103-billion-duke-claims-largest-spending-plan-of-any-regulated-us-utility/812047/), [UD Aug](https://www.utilitydive.com/news/duke-energy-to-issue-10b-in-equity-to-capture-once-in-a-generation-gro/827039/) |
| Southern | $81B | Through 2030 | 2026-08-04 | $68B regulated electric; 17 GW contracted large load | [UD](https://www.utilitydive.com/news/southern-co-contracted-large-load-data-centers/826919/) |
| Xcel | $70B | Five-year | 2026-10-29 | $26B debt, $8B equity (about 40% contracted); up $10B from $60B | [UD](https://www.utilitydive.com/news/xcel-energy-renewables-wind-earnings/873273/) |
| CenterPoint | $70.7B | Through 2035 | 2026-10-27 | $51.5B electric; $10B+ upside | [UD](https://www.utilitydive.com/news/centerpoint-expands-10-year-capital-plan-4b/872850/) |
| Entergy | $57B | 2026-29 | 2026-04-29 | $27B generation; Meta deal | [UD](https://www.utilitydive.com/news/new-generation-adds-12b-entergy-capital-plan/818790/) |
| Exelon | $41.3B | Window not confirmed | 2026-02 | $12-17B transmission upside over 10 years | [UD](https://www.utilitydive.com/news/exelon-transmission-data-center-capex-earnings/812200/) |
| SCE | $38-41B | 2026-30 | 2026-10-29 | No new equity expected before 2030 | [UD Oct](https://www.utilitydive.com/news/wildfire-reform-sce-edison-international-earnings/873322/), [UD Jul](https://www.utilitydive.com/news/california-utilities-credit-downgrades-wildfire-liability-edison/826678/) |
| FirstEnergy | $36B | 2026-30 | 2026-10-27 | Up to $2B equity-like; rate base CAGR 10.4%; roll-forward February 2027 | [FE deck p.11](https://s27.q4cdn.com/655807321/files/content_files/3Q26-FE-Strategic-and-Financial-Highlights.pdf) |
| DTE Electric | $30B | 2026-30 | 2026-02 | Up 25% | [UD](https://www.utilitydive.com/news/dte-to-propose-474m-electric-rate-hike-followed-by-2-year-freeze/818403/) |
| Eversource | $26.5B | Current plan | 2026-08 | Excludes $2.2B Maine line and $1B AMI | [UD](https://www.utilitydive.com/news/eversource-energy-earnings-transmission-roe-offshore-wind/826928/) |
| PG&E | $12.4B / $11.4B | 2026 / 2027 only | 2026-10-22 | 2028-30 guidance withdrawn pending strategic review | [PG&E deck p.9](https://s21.q4cdn.com/673114418/files/content_files/Q3_26-Earnings-Presentation.pdf) |

- Capex as reported in FY2025 XBRL (tags vary by filer, so this is not a complete sector total): Duke $14.0B, Southern $12.7B, PG&E $11.8B, Exelon $8.5B, Entergy $7.7B, Edison $6.5B — [SEC frames, CY2025](https://data.sec.gov/api/xbrl/frames/us-gaap/PaymentsToAcquirePropertyPlantAndEquipment/USD/CY2025.json)
- Filers using a different tag: Xcel $10.9B, Sempra $10.6B, FirstEnergy $4.7B — [SEC frames, CY2025](https://data.sec.gov/api/xbrl/frames/us-gaap/PaymentsToAcquireProductiveAssets/USD/CY2025.json)

#### Current status: equity issuance
- Cash proceeds tagged as common stock issuance for the large utilities filing that tag rose to $13.8B in 2025 from $8.3B in 2024. Leaders in 2025: Xcel $3.35B, NextEra $2.04B, Southern $1.62B, Dominion $1.49B, Entergy $1.14B. Tag coverage is uneven, and this excludes hybrids and asset sales — [SEC frames CY2025](https://data.sec.gov/api/xbrl/frames/us-gaap/ProceedsFromIssuanceOfCommonStock/USD/CY2025.json); [CY2024](https://data.sec.gov/api/xbrl/frames/us-gaap/ProceedsFromIssuanceOfCommonStock/USD/CY2024.json)
- Duke's $10B of common equity for 2027-2030 is about 10% of its $103B plan — [Utility Dive, 2026-08-06](https://www.utilitydive.com/news/duke-energy-to-issue-10b-in-equity-to-capture-once-in-a-generation-gro/827039/)
- Xcel issued 10.5 million shares for $819M in Q3 2026 and entered forwards for 62.1 million shares in the first nine months — [Xcel 10-Q, p.39](https://d18rn0p25nwr6d.cloudfront.net/CIK-0000072903/f6cdf703-d706-47e4-9e56-ee32273aeabd.pdf)
- AEP executed about $1B of ATM issuance YTD 2026 — [AEP deck, p.19](https://docs.aep.com/docs/newsroom/resources/earnings/2026-10/3Q26EarningsReleasePresentation.pdf)

#### Current status: credit
- Year-end 2025 baseline: average parent rating BBB+ for the 12th year; 26 upgrades against 10 downgrades across parents and subsidiaries; 36 total actions, the second-slowest year since 2000; negative outlooks or watches 4.8% of parents against 16.0% a year earlier — [EEI Q4 2025 Credit Ratings](https://www.eei.org/-/media/Project/EEI/Documents/Issues-and-Policy/Finance-And-Tax/Quarterly-Financial-Updates/2025_Q4_Credit_Ratings_Summary.pdf)
- 2026 turn: on 2026-06-12 Fitch moved its North American utilities and power outlook from neutral to deteriorating, saying resistance to rate increases is materializing "faster and more broadly" than expected, with 36 gubernatorial elections in November 2026 — [Utility Dive, 2026-06-15](https://www.utilitydive.com/news/utility-sector-outlook-deteriorates-affordability-rates-fitch/822888/)
- Fitch revised PG&E Corp. and the utility to negative outlook from stable on 2026-09-16 while holding BBB- — [Utility Dive, 2026-10-23](https://www.utilitydive.com/news/pge-needs-wildfire-policy-reform-to-manage-tail-risk-ceo-says/833845/)
- SCE is BBB- at S&P, one notch above non-investment grade — [Utility Dive, 2026-07-31](https://www.utilitydive.com/news/california-utilities-credit-downgrades-wildfire-liability-edison/826678/)
- Moving the other way, S&P upgraded FirstEnergy to BBB+ on 2025-12-23 and Moody's moved it to positive on 2026-03-30 — [FE deck, p.18](https://s27.q4cdn.com/655807321/files/content_files/3Q26-FE-Strategic-and-Financial-Highlights.pdf)
- S&P upgraded Exelon to A- on 2025-02-07 — [EEI Q4 2025 Credit Ratings, p.3](https://www.eei.org/-/media/Project/EEI/Documents/Issues-and-Policy/Finance-And-Tax/Quarterly-Financial-Updates/2025_Q4_Credit_Ratings_Summary.pdf)

#### Current status: California wildfire crisis
- SB 254 was signed 2025-09-19, creating the $18B Continuation Account and cutting PG&E's share to 47.85% from 64.20% — [PG&E deck, p.25](https://s21.q4cdn.com/673114418/files/content_files/Q3_26-Earnings-Presentation.pdf)
- The Earthquake Authority's report of 2026-04-07 set out three pathways. Options include a constitutional amendment eliminating inverse condemnation for utility-caused wildfires, modifying damages, and a state backstop above a 1-in-10-year loss level of about $4B — [CEA report, pp.8-9, 77, 97](https://www.cawildfirefund.com/sites/wildfire/files/documents/2026/sb-254-natcatresiliencyreport4-7-26.pdf)
- Governor Newsom's proposal to amend SB 492 and shift liability away from utilities failed. PG&E fell 20% and Edison 23% on 2026-08-31, and a 2026-09-01 special session ended with no vote — [Utility Dive, 2026-09-01, updated 09-02](https://www.utilitydive.com/news/wildfire-costs-california-legislature-solar/829295/)
- PG&E launched a strategic review on 2026-09-02 and cut 2027 capex from $13.4B to $11.4B. CEO Poppe says sub-investment-grade debt issued since 2017 will cost customers an extra $4B of interest — [Utility Dive, 2026-10-23](https://www.utilitydive.com/news/pge-needs-wildfire-policy-reform-to-manage-tail-risk-ceo-says/833845/)
- PG&E has floated a gas business separation, with the review to finish by next summer — [T&D World, 2026-10-27](https://www.tdworld.com/utility-business/news/55414573/pges-poppe-floats-gas-business-spin-scenario)
- SCE as of Q3 2026: about 2,000 suits and 38,000 plaintiffs from the Eaton Fire; $1.8B of settlement losses recorded at 2026-09-30 against recoveries of $917M from self-insurance, $859M from the Wildfire Fund and $70M through FERC rates. Edison estimates elevated spreads could cost customers $300M over the life of 2027 bond issues — [Utility Dive, 2026-10-30](https://www.utilitydive.com/news/wildfire-reform-sce-edison-international-earnings/873322/)
- SCE says the fund could provide up to $21B for Eaton and that any excess would be securitized. The first jury trial is set for January 2027 — [Utility Dive, 2026-07-31](https://www.utilitydive.com/news/california-utilities-credit-downgrades-wildfire-liability-edison/826678/)
- Eaton's scale: 19 deaths, nearly 9,500 structures, and UCLA estimates of $76-$131B in LA-fire losses with insured losses up to $45B — [Energy Institute at Haas, 2026-08-24](https://energyathaas.wordpress.com/2026/08/24/who-should-pay-for-utility-ignited-wildfires/)

#### Current status: wildfire liability elsewhere
- Xcel settled Marshall Fire claims for $640M, a little over half insured, with no customer funds — [Utility Dive, 2025-10-06](https://www.utilitydive.com/news/shareholder-earnings-shouldnt-be-default-source-for-wildfire-costs-brattl/801979/)
- Xcel's Smokehouse Creek: 358 claims settled for $410M, 141 plaintiffs unresolved, Texas AG litigation into 2027, $525M annual insurance that could be exceeded — [Utility Dive, 2026-10-30](https://www.utilitydive.com/news/xcel-energy-renewables-wind-earnings/873273/); [Xcel 10-Q, p.22](https://d18rn0p25nwr6d.cloudfront.net/CIK-0000072903/f6cdf703-d706-47e4-9e56-ee32273aeabd.pdf)
- PacifiCorp faced about $54B of outstanding wildfire complaints at August 2025, excluding multipliers and punitive damages, and asked FERC to put $1.7B of wildfire costs in transmission rates — [Utility Dive, 2025-08-25](https://www.utilitydive.com/news/pacificorp-ferc-bpa-wildfire-liability-transmission-rates/758475/)
- Hawaiian Electric agreed in August 2024 to pay $1.99B within a pending global Maui settlement of about $4B (history; later status not confirmed) — [Utility Dive, 2024-08-05](https://www.utilitydive.com/news/hei-hawaiian-electric-maui-wildfire-settlement/723286/)
- Charles River Associates counted 99 S&P utility downgrades since 2020 as wildfire risk spread beyond California (history, October 2024) — [Utility Dive, 2024-10-23](https://www.utilitydive.com/news/nearly-100-utilities-credit-ratings-downgraded-since-2020-wildfires/730657/)

#### Current status: M&A
- Deloitte counts a record $205B across 92 power and utility deals in H1 2026, more than triple about $68B in H1 2025. The largest were NextEra-Dominion at $66.8B ($124B enterprise value) and AES's take-private by a GIP-led group at $48B ($10.7B equity value) — [T&D World, 2026-09-17](https://www.tdworld.com/utility-business/news/55406049/report-power-and-utility-ma-deal-activity-surges-to-205b-in-h1-2026)
- NextEra-Dominion terms, announced May 2026: all stock at 0.8138 NextEra shares per Dominion share; 74.5/25.5 ownership; almost $250B market cap; approvals needed from FERC, NRC, Virginia SCC, North Carolina and South Carolina regulators — [Utility Dive, 2026-05-18](https://www.utilitydive.com/news/nextera-dominion-merger-would-create-worlds-largest-regulated-electric-ut/820457/)
- NextEra now expects to close in the second half of 2027 — [NextEra Q3 2026 slides, p.12](https://www.investor.nexteraenergy.com/~/media/Files/N/NEE-IR/reports-and-fillings/quarterly-earnings/2026/Q3%202026/Q3%202026%20Earnings%20Slides_vF.pdf)
- Virginia status: the companies raised their offer on 2026-09-14 to $10 a month for four years plus $100M more in EnergyShare, a headcount pledge and a $100M workforce fund — [T&D World, 2026-09-14](https://www.tdworld.com/utility-business/news/55404904/nextera-energy-and-dominion-energy-announce-expanded-virginia-benefits-package)
- Governor Spanberger on 2026-10-19 called for a six-year base-rate freeze and $29 a month for four years, and her witness proposed 60% debt. SCC staff and the attorney general oppose the deal unless their terms are met — [Utility Dive, 2026-10-20](https://www.utilitydive.com/news/virginia-governor-seeks-6-year-rate-freeze-if-dominion-nextera-merger-is-ap/833478/)
- The attorney general argued the September filing should restart the 180-day clock from September 14 rather than July 15, and Lt. Gov. Hashmi opposes the deal — [Utility Dive, 2026-10-07](https://www.utilitydive.com/news/virginia-lt-gov-announces-opposition-to-dominion-nextera-merger/832369/)
- Blackstone-TXNM: announced 2025-05-19, outside date extended to 2027-05-31, New Mexico DOJ questioning financing. The PRC approved the $1.25B New Mexico Gas sale to Bernhard Capital on 2026-07-30 — [Utility Dive, 2026-09-14](https://www.utilitydive.com/news/blackstone-txnm-deal-faces-fresh-questions-from-new-mexico-doj/830292/)
- Allete: Minnesota approved the $6.2B sale to CPP and GIP in October 2025 with conditions, including a one-year base-rate freeze, ROE reduced to 9.65% from 9.78%, and a 9.78% cap through 2030 — [Utility Dive, 2025-10-06](https://www.utilitydive.com/news/minnesota-puc-allete-private-equity-blackrock-gip/802006/)
- 2025 background: PwC counted about $142B of energy M&A from November 2024 to November 2025, against $28B a year earlier, including Constellation-Calpine at $29B and NRG-LS Power assets at $12.5B — [Utility Dive, 2025-12-23](https://www.utilitydive.com/news/energy-industry-utility-ipp-mergers-pwc/808228/)
- Black Hills and NorthWestern agreed to merge in August 2025 with a late-2026 target — [Utility Dive, 2025-08-21](https://www.utilitydive.com/news/black-hills-northwestern-agree-to-merge-with-eye-on-serving-data-centers/758238/)
- Portfolio pruning: Xcel is selling Michigan assets for about $150M — [Utility Dive, 2026-10-30](https://www.utilitydive.com/news/xcel-energy-renewables-wind-earnings/873273/)
- CMS plans to sell renewable assets for about $500M net — [Utility Dive, 2026-08 Q2 roundup](https://www.utilitydive.com/news/2026-q2-roundup-utilities-emphasize-project-execution-ratepayer-protec/827997/)
- CenterPoint will consider divesting more gas units — [T&D World, 2026-10-29](https://www.tdworld.com/utility-business/news/55415475/houston-boom-leads-centerpoint-to-grow-capex-plan-again)

#### Current status: rate requests and politics
- PowerLines: gas and electric utilities requested $18.6B in H1 2026, including $9.2B in Q2 — [PowerLines, 2026-07-14](https://powerlines.org/utilities-request-18-6-billion-in-rate-increases-in-first-half-of-2026/); [Utility Dive, 2026-07-14](https://www.utilitydive.com/news/utility-rate-hike-proposals-affordability-powerlines/825167/)
- PowerLines counted $31B in 2025 against $15B in 2024 — [Utility Dive, 2026-04-15](https://www.utilitydive.com/news/utility-investment-plans-jump-21-further-threatening-affordability-power/817524/)
- LBNL, on a narrower S&P sample of IOU requests: $18B in 2025, the highest since the mid-1980s. PUCs approved 64% of dollars over five years, 66% in 2025, and 52% over the prior two decades — [LBNL/Brattle, pp.62-63](https://emp.lbl.gov/sites/default/files/2026-07/Retail%20Price%20Trends_2026%20edition_JulyUpdate.pdf)
- PECO withdrew a combined $510M request on 2026-04-16 about two weeks after filing, and Exelon kept its earnings guidance — [Utility Dive, 2026-04-17](https://www.utilitydive.com/news/peco-rate-hike-affordability-pennsylvania-puc-exelon/817760/)
- DTE paired a $474M request with a proposed two-year freeze, and Xcel filed a Minnesota rate stability plan on 2026-10-09 to freeze rates in 2027 and 2028 — [Utility Dive, 2026-04-24](https://www.utilitydive.com/news/dte-to-propose-474m-electric-rate-hike-followed-by-2-year-freeze/818403/); [Utility Dive, 2026-10-30](https://www.utilitydive.com/news/xcel-energy-renewables-wind-earnings/873273/)
- New Jersey: Governor Sherrill's first executive order drove residential bill credits and a BPU utility business model review, whose Phase 1 report landed on 2026-07-15 — [Utility Dive, 2026-01-21](https://www.utilitydive.com/news/new-jersey-gov-sherrill-orders-electric-bill-credits-development-of-vpp-p/810085/); [NJ BPU report](https://www.nj.gov/bpu/pdf/reports/EO26040117-%20EO%201%20Elec%20Utility%20Bus%20Model-%20Final%20Phase%201%20Report%20%287.15.26%29.pdf)
- Michigan: PSC Chair Dan Scripps, in a letter to the governor, backs multi-year plans, PBR and SB 768, which would extend the minimum gap between rate cases from one year to three. The bill remains in committee — [Utility Dive, 2026-09-24](https://www.utilitydive.com/news/affordability-concerns-drive-momentum-for-performance-based-ratemaking/831120/)
- Federal: the House passed a bill in September 2026 limiting data center cost shifts, and only 13 states lack any utility tariff setting requirements for data centers — [Utility Dive, 2026-09-17](https://www.utilitydive.com/news/house-passes-ratepayer-protection-bill-data-centers/830658/)
- Large-load tariffs: across 55 tariffs studied, average minimum contract terms rose from five years before 2025 to 12 years after — [Utility Dive, 2026-09-08](https://www.utilitydive.com/news/large-load-tariffs-lbnl-brattle/829796/)
- PJM's latest capacity auction cleared at the cap for the third straight time and missed the reliability target by 6.8 GW, per Utility Dive's Exelon report — [Utility Dive, 2026-07-31](https://www.utilitydive.com/news/exelon-data-center-load-new-jersey-battery-earnings/826686/)

#### Current status: securitization, TVA, equities
- Virginia regulators in early October 2026 approved Dominion's fuel recovery with a further securitization after Winter Storm Fern, on top of about $1B approved in 2023. A witness objected to "pancaking" one securitization on another — [Utility Dive, 2026-10-07](https://www.utilitydive.com/news/virginia-regulators-approve-dominions-fuel-cost-recovery-securitization/832387/)
- TVA: net income $965M for the nine months to 2026-06-30 against $745M, revenue about $10B, data center sales the main driver — [Utility Dive, 2026-08-06](https://www.utilitydive.com/news/data-center-tva-income-earnings-cumberland/827282/)
- TVA capex was $3.0B against $3.7B over those nine months, and Mike Skaggs is interim CEO — [TVA 10-Q, pp.46, 60](https://d18rn0p25nwr6d.cloudfront.net/CIK-0001376986/81ff73a3-2df8-47fe-a5db-977396022076.pdf)
- The Trump-remade TVA board voted in February 2026 to keep coal units open, and TVA's 2026 IRP considers 7 GW to 26 GW of gas — [Utility Dive, 2026-02-12](https://www.utilitydive.com/news/tva-board-remade-by-trump-votes-to-keep-coal-plants-open/812073/); [Utility Dive, 2026-06-23](https://www.utilitydive.com/news/tva-proposes-7-to-26-gw-natural-gas-2026-irp/823520/)
- Sector returns from dividend-adjusted monthly closes (my calculation): XLU +23.3% in 2024, +16.0% in 2025, +3.9% YTD through October 2026. SPY +24.9%, +17.7%, +11.7% — [Yahoo Finance XLU](https://query1.finance.yahoo.com/v8/finance/chart/XLU?range=3y&interval=1mo); [Yahoo Finance SPY](https://query1.finance.yahoo.com/v8/finance/chart/SPY?range=3y&interval=1mo)
- Single names over the same periods: PG&E +12.3%, -19.7%, -17.2%; Edison +15.2%, -20.4%, +3.5%; Dominion +20.4%, +14.0%, +17.2% — [Yahoo Finance PCG](https://query1.finance.yahoo.com/v8/finance/chart/PCG?range=3y&interval=1mo); [EIX](https://query1.finance.yahoo.com/v8/finance/chart/EIX?range=3y&interval=1mo); [D](https://query1.finance.yahoo.com/v8/finance/chart/D?range=3y&interval=1mo)
- EEI Index total return was 19.1% in 2024 and 11.7% in 2025, against 25.0% and 17.9% for the S&P 500. EEI's Financial Review summary states 11.6% for 2025, a small internal discrepancy — [EEI Q4 2025 Stock Performance](https://www.eei.org/-/media/Project/EEI/Documents/Issues-and-Policy/Finance-And-Tax/Quarterly-Financial-Updates/2025_Q4_Stock_Performance_Summary.pdf); [EEI Financial Review](https://www.eei.org/-/media/Project/EEI/Documents/Issues-and-Policy/Finance-And-Tax/Financial_Review/FinancialReview_2025_ExecutiveSummary.pdf)

#### History within the window (superseded baselines)
- In February 2024, EEI projected $166.9B for 2024 and $168.2B for 2025 (as cited in May 2024). Actuals were $178.2B and $204.1B — [Utility Dive, 2024-05-17](https://www.utilitydive.com/news/electric-utility-credit-metrics-capex-morningstar-eei/716425/); [EEI capex](https://www.eei.org/-/media/Project/EEI/Documents/Issues-and-Policy/Finance-And-Tax/EEI-Industry-Capital-Expenditures.pdf)
- AEP's five-year plan was $54B in January 2025, then $78B, then $100B. Utility Dive's "up 30%" is 28% by arithmetic, and the comparison spans different windows — [Utility Dive, 2025-01-10](https://www.utilitydive.com/news/aep-transmission-kkr-psp-investments-ohio-michigan/737005/); [Utility Dive, 2026-10-29](https://www.utilitydive.com/news/aep-transmission-data-center-earnings/873189/)
- Xcel's prior plan was $60B, which Utility Dive's archive dates to October 2025 — [Utility Dive, 2026-10-30](https://www.utilitydive.com/news/xcel-energy-renewables-wind-earnings/873273/)
- Morningstar's measured cash-flow-to-debt for rated utilities fell to 14.6% in 2023 from 16.6% in 2019 — [Utility Dive, 2024-05-17](https://www.utilitydive.com/news/electric-utility-credit-metrics-capex-morningstar-eei/716425/)
- Avangrid terminated its PNM acquisition in January 2024 (headline and archive date only; article not opened) — [Utility Dive, January 2024](https://www.utilitydive.com/news/avangrid-terminates-pnm-acquisition/703399/)

### Inferences
- EEI's $1.36T is best read as a floor. It dates from March 2026, and AEP, Entergy, Xcel, CenterPoint and Duke have all raised plans since or around then.
- The ROE and the risk-free rate have decoupled. Awarded ROE rose about 0.4 points from 2021 to H1 2026 (9.40% on EEI's series, 9.84% on S&P's), while the 10-year went from a 1.45% average in 2021 to about 5% in October 2026. The award-minus-Treasury spread fell from about 8.0 points in 2021 to about 5.5 in H1 2026 and about 4.7 on October yields. Regulators are holding ROE flat into a higher-rate world because of bills.
- EEI's year-end 2025 data probably marks the high point for sector credit. PG&E, the Fitch outlook change, Eaton and rate freezes all came after it.
- Dominion traded at $66.62 at the end of October against an implied $68.12 on the 0.8138 ratio and NextEra's $83.71. That 2.3% gross spread, ignoring dividends, suggests investors expect approval, possibly with costly conditions.
- California's stock reaction shows wildfire reform is priced as a binary policy event, with reactions of 20%+ in a day for regulated utilities.

### Gaps
- S&P RRA's H1 2026 article could not be opened, so its figures are [snippet] only. The Consumers ALJ and DTE staff ROE items surfaced only as headlines.
- EDGAR showed no Q3 2026 Item 2.02 8-K for Duke, Southern, Entergy, Sempra, PPL, DTE, Ameren, Eversource, Evergy, PSEG or Con Edison as of this pull, so their latest figures here are Q2 or earlier. Dominion and Exelon filed on 2026-10-30, and WEC, CMS and NiSource filed on 2026-10-27 to 10-29, but I could not open those filings and did not locate their decks, so their Q3 numbers are not reviewed here.
- No 2026 EEI credit or rate-review update was available. Moody's and S&P 2026 sector outlook text was not obtained.
- FERC's response to New England's 11.39% filing is unknown. Eversource's Q2 report still called the matter a major debate.
- I found no outcome for the Virginia AG's motion to restart the clock, and no primary view of the SCC staff or AG testimony (host unreachable).
- Hawaiian Electric's settlement status and PacifiCorp's 2026 wildfire totals are not current here, because BHE and HEI filings could not be opened.
- The closing status of Black Hills-NorthWestern, Allete, AES and TXNM should be rechecked.
- I found no reliable source this session for the dollar size of Dominion's 2026 fuel securitization.

## 4. What are the live disagreements, and what is the strongest evidence on each side?

### Takeaway
The core fight is over who bears the cost of a capital cycle that is real but unevenly justified. ROE levels, wildfire liability and large-load cost allocation are the three disputes with the most money attached, and in each one the strongest evidence cuts both ways depending on the region and the time window.

### Cited Findings

#### 1. Are allowed returns too high?
- **Yes:** the American Economic Liberties Project's paper "Rate of Return Equals Cost of Capital" (January 2025) argues regulators award returns "far above what is necessary to attract financing," costing "tens of billions" a year, with the stock market capitalizing about $1 trillion of excess. This is an advocacy source — [AEL, 2025-01-17](https://www.economicliberties.us/press-release/new-economic-liberties-paper-exposes-how-investor-owned-utilities-exploit-rate-of-return-policies-to-overcharge-americans/)
- **Yes:** analysts say Indiana's regulator recently called 9.1%-9.9% reasonable, while Citizens Action Coalition's Kerwin Olson calls earned ROEs there "unjustly high and disproportionate to the risk that investors face." I&M earned 12.6% on 9.85% authorized — [Utility Dive, 2026-07-16](https://www.utilitydive.com/news/indiana-urc-affordability-utility-roe-tracker/825409/)
- **Yes:** FPL's retail regulatory ROE was 11.8% in Q3 2026, up from 11.7%, among the highest figures found here — [NextEra Q3 2026 slides, p.14](https://www.investor.nexteraenergy.com/~/media/Files/N/NEE-IR/reports-and-fillings/quarterly-earnings/2026/Q3%202026/Q3%202026%20Earnings%20Slides_vF.pdf)
- **Yes:** low ROEs have not necessarily broken credit. Connecticut's PURA set an effective 8.63% for United Illuminating in 2023 and the utility stayed investment grade, although agencies called the change a departure from precedent — [NJ BPU report, p.52](https://www.nj.gov/bpu/pdf/reports/EO26040117-%20EO%201%20Elec%20Utility%20Bus%20Model-%20Final%20Phase%201%20Report%20%287.15.26%29.pdf)
- **Yes (politics):** 85% of Pew respondents in March 2026 saw utilities "wanting to make more money" as a reason for higher prices — [Utility Dive, 2026-07-27](https://www.utilitydive.com/news/utility-profits-in-the-crosshairs-amid-affordability-concerns/825610/)
- **Reform options being tested:** a default ROE formula tied to Treasuries, excluding models that recycle prior awards, and competitive equity auctions, which NJ BPU says no state has implemented though Pennsylvania is exploring them — [NJ BPU report, pp.51-52](https://www.nj.gov/bpu/pdf/reports/EO26040117-%20EO%201%20Elec%20Utility%20Bus%20Model-%20Final%20Phase%201%20Report%20%287.15.26%29.pdf)
- **No:** awarded ROE fell from 10.36% in 2010 to 9.64% in Q1-Q3 2025, and the ask-award gap has widened — [EEI Rate Review](https://www.eei.org/-/media/Project/EEI/Documents/Issues-and-Policy/Finance-And-Tax/Quarterly-Financial-Updates/2025_Q3_Rate_Review_XLSX.xlsx)
- **No:** Morningstar said authorized ROEs lagged rates and inflation, and that a low ROE relative to true capital cost directly impacts credit metrics (May 2024) — [Utility Dive, 2024-05-17](https://www.utilitydive.com/news/electric-utility-credit-metrics-capex-morningstar-eei/716425/)
- **No:** the national financing effect is about 0.3 cents/kWh over 2019-2025 — [LBNL/Brattle, p.46](https://emp.lbl.gov/sites/default/files/2026-07/Retail%20Price%20Trends_2026%20edition_JulyUpdate.pdf)
- **No:** industry voices say ROE is the price of equity and that cuts risk the low-cost access the model provides. Both pieces are op-eds — [Aaronson, Utility Dive, 2026-07-22](https://www.utilitydive.com/news/utility-model-grid-investment-affordability-roe/825672/); [Caruso, Utility Dive, 2026-10-22](https://www.utilitydive.com/news/jigar-shah-electricity-bills-utility-profit-caruso/833188/)
- **Model sensitivity:** New England owners applied FERC's own method to current data and got 11.39% against the 9.57% derived from October 2012-March 2013 data — [Utility Dive, 2026-05-01](https://www.utilitydive.com/news/new-england-transmission-ferc-eversource-roe/819055/)

#### 2. Does data center load lower or raise bills?
- **Lowers:** states with the highest load growth generally saw real all-sector prices decline from 2019 to 2025, by over 1 cent/kWh on an earlier statistical analysis, with data center presence not changing the conclusion — [LBNL/Brattle, p.52](https://emp.lbl.gov/sites/default/files/2026-07/Retail%20Price%20Trends_2026%20edition_JulyUpdate.pdf)
- **Lowers:** AEP projects up to $21B of fixed-cost offsets for residential customers from signed ESAs — [AEP deck, p.5](https://docs.aep.com/docs/newsroom/resources/earnings/2026-10/3Q26EarningsReleasePresentation.pdf)
- **Raises:** PJM's capacity market raised average wholesale prices 0.9 cents/kWh from 2024 to 2025 with another 0.6 cents expected, and LBNL's case study links load growth under constraints to significant increases — [LBNL/Brattle, pp.45, 55](https://emp.lbl.gov/sites/default/files/2026-07/Retail%20Price%20Trends_2026%20edition_JulyUpdate.pdf)
- **Raises:** LBNL warns that new gas plant costs through 2030 are about 65%-90% above recent builds in real terms, and that the household benefit from load growth is less clear than the commercial one — [LBNL/Brattle, pp.53, 66](https://emp.lbl.gov/sites/default/files/2026-07/Retail%20Price%20Trends_2026%20edition_JulyUpdate.pdf)
- **Timing:** Fitch says the benefits are "likely to emerge only over time and may not fully offset near-term bill pressure" — [Utility Dive, 2026-06-15](https://www.utilitydive.com/news/utility-sector-outlook-deteriorates-affordability-rates-fitch/822888/)
- **Regional attribution:** a CRA study argues California's increases come from wildfire and rooftop solar cost shifts, not data centers, and identifies data centers as a cause only in the Mid-Atlantic. This is an op-ed summary — [Utility Dive, 2026-03-26](https://www.utilitydive.com/news/rate-increases-attributed-to-regional-factors-not-just-data-centers/813377/)

#### 3. Who pays for catastrophic wildfire?
- **Socialize or cap:** CEA calls for a durable way for utilities "to avoid bankruptcy if possible" — [Utility Dive, 2026-05-01](https://www.utilitydive.com/news/eix-california-utilities-credit-rating-wildfire-earnings/819026/)
- **Socialize or cap:** one option in the CEA report caps overall utility outlays at 20% of T&D rate base — [CEA report, p.95](https://www.cawildfirefund.com/sites/wildfire/files/documents/2026/sb-254-natcatresiliencyreport4-7-26.pdf)
- **Socialize or cap:** Haas pushes back on making utilities "own the whole fire," says the consequences are more complicated than they appear, and notes the original logic of inverse condemnation was to spread losses, not to hold utilities accountable — [Energy Institute at Haas, 2026-08-24](https://energyathaas.wordpress.com/2026/08/24/who-should-pay-for-utility-ignited-wildfires/)
- **Socialize or cap:** Fitch cited the lack of "meaningful progress" toward socializing liabilities in its negative PG&E outlook — [Utility Dive, 2026-10-23](https://www.utilitydive.com/news/pge-needs-wildfire-policy-reform-to-manage-tail-risk-ceo-says/833845/)
- **Hold them liable:** survivors argue "You break it, you fix it" — [Energy Institute at Haas, 2026-08-24](https://energyathaas.wordpress.com/2026/08/24/who-should-pay-for-utility-ignited-wildfires/)
- **Hold them liable:** the Legislature declined to shift liability, and SB 492 as written preserved survivor, local government and insurer claims with no cap on damages — [Utility Dive, 2026-09-01](https://www.utilitydive.com/news/wildfire-costs-california-legislature-solar/829295/)
- **Size test:** Eaton and Palisades insurance claims of $20.4B by October 2025 already exceeded SB 254's $18B add. Utility Dive's Brattle report quotes Dressel calling recent fires "a different order of magnitude" and warning that "the utilities are tapped out, and we have a rate crisis" — [Utility Dive, 2025-10-06](https://www.utilitydive.com/news/shareholder-earnings-shouldnt-be-default-source-for-wildfire-costs-brattl/801979/)
- **Cost of delay:** Poppe's $4B and Moss's $300M are company-stated estimates of the customer cost of weak credit — [Utility Dive, 2026-10-23](https://www.utilitydive.com/news/pge-needs-wildfire-policy-reform-to-manage-tail-risk-ceo-says/833845/); [Utility Dive, 2026-10-30](https://www.utilitydive.com/news/wildfire-reform-sce-edison-international-earnings/873322/)

#### 4. Does the NextEra-Dominion merger help customers?
- **For:** the companies claim more efficient building and financing, and about 11% regulatory capital employed growth with an 80%+ regulated mix — [NextEra slides, p.10](https://www.investor.nexteraenergy.com/~/media/Files/N/NEE-IR/reports-and-fillings/quarterly-earnings/2026/Q3%202026/Q3%202026%20Earnings%20Slides_vF.pdf); [Utility Dive, 2026-05-18](https://www.utilitydive.com/news/nextera-dominion-merger-would-create-worlds-largest-regulated-electric-ut/820457/)
- **For:** they cite FPL's record, with typical residential bills 37% below the national average, company-reported — [T&D World, 2026-09-14](https://www.tdworld.com/utility-business/news/55404904/nextera-energy-and-dominion-energy-announce-expanded-virginia-benefits-package)
- **Against:** the governor, attorney general and SCC staff all want materially more, and the governor's witness says the SCC should reject the deal absent added commitments — [Utility Dive, 2026-10-20](https://www.utilitydive.com/news/virginia-governor-seeks-6-year-rate-freeze-if-dominion-nextera-merger-is-ap/833478/)
- **Against:** governance concerns include NextEra's $150M settlement over alleged political interference in Florida and a contested FPL memo the hearing examiner ordered released — [Utility Dive, 2026-10-12](https://www.utilitydive.com/news/local-hearing-dominion-nextera-merger-rates-data-centers/832739/)

#### 5. CWIP and pre-funding
- **Critics:** Georgia's Vogtle went from $14B to about $37B, and critics argue CWIP let Georgia Power earn over 10% on the growing sum with customers as de facto lenders. A report urged reining in CWIP — [Utility Dive, 2025-12-05](https://www.utilitydive.com/news/cwip-construction-work-progress-ratepayers-supercycle/807132/)
- **Utilities:** CWIP and pre-approval riders are presented as de-risking tools. AEP lists concurrent rider and CWIP recovery among its positives — [AEP deck, p.26](https://docs.aep.com/docs/newsroom/resources/earnings/2026-10/3Q26EarningsReleasePresentation.pdf)

#### 6. Performance-based regulation against cost of service
- **For PBR:** Michigan PSC Chair Dan Scripps says a "well-designed" multi-year plan and PBR could "deliver meaningful affordability improvements." Interest in PBR has surged as electricity prices outpace inflation — [Utility Dive, 2026-09-24](https://www.utilitydive.com/news/affordability-concerns-drive-momentum-for-performance-based-ratemaking/831120/)
- **Risk trade-off:** Indiana's regulator says multi-year plans cut utility risk and so may justify a lower ROE — [Utility Dive, 2026-07-16](https://www.utilitydive.com/news/indiana-urc-affordability-utility-roe-tracker/825409/)
- **Against:** Consumers Energy says SB 768 presents a "risk to customer affordability and reliability" — [Utility Dive, 2026-09-24](https://www.utilitydive.com/news/affordability-concerns-drive-momentum-for-performance-based-ratemaking/831120/)

#### 7. FERC transmission incentives
- **Cut them:** regulators from about 35 states urged FERC to sharply limit the RTO adder. FERC proposed a three-year limit in 2021 and, per the report, the chairman appeared unable to win a majority for tighter incentives as of June 2025 — [Utility Dive, 2025-06-30](https://www.utilitydive.com/news/state-utility-oms-opsi-nescoe-spp-ferc-roe-transmission-incentive/751933/)
- **Cut them:** Maryland law requires RTO membership, which removes eligibility for the adder — [Utility Dive, 2026-07-27](https://www.utilitydive.com/news/utility-profits-in-the-crosshairs-amid-affordability-concerns/825610/)
- **Stakes:** PSEG put removal at about $40M a year and AEP at $35-$50M pretax — [Utility Dive, 2025-06-30](https://www.utilitydive.com/news/state-utility-oms-opsi-nescoe-spp-ferc-roe-transmission-incentive/751933/)
- **Stakes:** a 0.1-point ROE change is worth about $7M after tax a year to Eversource — [Utility Dive, 2026-05-01](https://www.utilitydive.com/news/new-england-transmission-ferc-eversource-roe/819055/)

#### 8. Public ownership against private capital
- **Public:** New Mexico groups are petitioning for public investment in TXNM. Ann Arbor votes on Proposal E, a municipal utility, on 2026-11-03 — [Utility Dive, 2026-09-14](https://www.utilitydive.com/news/blackstone-txnm-deal-faces-fresh-questions-from-new-mexico-doj/830292/); [Latitude Media, 2026-10-30](https://www.latitudemedia.com/news/the-most-pivotal-midterm-races-for-energy/)
- **Private:** a Brattle study commissioned by Tucson Electric Power estimated a takeover at about $4B, adding $162 a year to the average residential bill and rising to $900, or $5.8B over 20 years. A city-backed study assumed about $1.4B and savings of $20 to $90 a month. Public power proponents reject TEP's accounting — [Utility Dive, 2026-03-02](https://www.utilitydive.com/news/public-takeover-of-tucson-electric-power-would-cost-4b-brattle-finds/813467/)

#### 9. Is there an affordability crisis at all?
- **Crisis view:** nominal residential prices rose 33% from 2019 to 2025 — [LBNL/Brattle, p.8](https://emp.lbl.gov/sites/default/files/2026-07/Retail%20Price%20Trends_2026%20edition_JulyUpdate.pdf)
- **Crisis view:** one-third of households earning under $50,000 pay at least 5% of income for electricity, and bills have risen as a share of income since 2023 — [Utility Dive, 2026-07-16](https://www.utilitydive.com/news/retail-electric-rate-increases-outpace-inflation-with-prices-set-to-rise-hi/825391/)
- **Nuanced view:** the average bill is 1.8% of pre-tax income, near all-time lows. Real all-sector prices in 2025 were 3% above 2019 and 6% below 2010 — [LBNL/Brattle, pp.7, 10](https://emp.lbl.gov/sites/default/files/2026-07/Retail%20Price%20Trends_2026%20edition_JulyUpdate.pdf)

#### 10. How should the wires be paid for?
- Haas notes roads are funded largely by taxes unrelated to usage, while distribution is paid nearly entirely through usage charges, an approach it says undermines safety and decarbonization — [Energy Institute at Haas, 2026-09-14](https://energyathaas.wordpress.com/2026/09/14/why-dont-we-pay-for-distribution-lines-like-roads/)

### Inferences
- On ROE, both sides can be right. Spreads have compressed by historical standards, yet earned returns at some jurisdictions are well above what regulators now call reasonable. The honest test is earned ROE against market cost of equity in each jurisdiction, not average authorized ROE.
- The likely political outcome is a set of indirect ROE reductions, such as lower equity ratios, freezes, adder removal and merger conditions, because they are easier to defend legally than a headline ROE cut under Hope and Bluefield.
- The wildfire question reduces to whether the marginal dollar should come from customers, taxpayers, insurers, survivors or shareholders. Delay is itself an allocation, since credit spreads pass to customers while uninsured losses stay with survivors.

### Gaps
- I could not open Karl Dunkle Werner and Stephen Jarvis's Haas working paper on rate-of-return regulation (WP329 returned an empty file), which would be the leading academic test of excess returns. Its findings are not represented here.
- The AEL paper's method was seen only through its press summary, and the rebuttal report from the Alliance for Innovation and Infrastructure was seen only through an op-ed.
- Independent estimates of market cost of equity for utilities in 2026 were not found. No source this session computed earned-minus-authorized ROE across the whole sector.
- None of the sources opened tests whether authorized returns exceed the market cost of equity, so the 0.3 cents/kWh figure measures financing's price effect, not whether returns are excessive.
- Dressel's current affiliation was not confirmed. Utility Dive's piece carries Brattle in its headline, and a 2024 Utility Dive piece links him to Charles River Associates' downgrade tally.

## 5. What do newcomers commonly get wrong?

### Takeaway
Most newcomer errors come from treating headline numbers as settled facts: an authorized ROE as earnings, a capital plan as approved spending, a "contracted" GW as load, a request as a rate increase, or a national average as a local reality.

### Cited Findings
1. **Authorized ROE is not earned ROE.** AEP earned 9.5% against 9.7% authorized at the consolidated level — [AEP deck, p.29](https://docs.aep.com/docs/newsroom/resources/earnings/2026-10/3Q26EarningsReleasePresentation.pdf). Its Indiana utility earned 12.6% on 9.85% — [Utility Dive, 2026-07-16](https://www.utilitydive.com/news/indiana-urc-affordability-utility-roe-tracker/825409/). FirstEnergy's consolidated 9.5% sits beside allowed returns ranging from 9.5% to 11.7% by jurisdiction — [FE deck, p.17](https://s27.q4cdn.com/655807321/files/content_files/3Q26-FE-Strategic-and-Financial-Highlights.pdf)
2. **ROE is not a profit margin.** Trade coverage sometimes calls the authorized ROE a "utility profit margin" averaging 9.7% — [Utility Dive, 2026-07-27](https://www.utilitydive.com/news/utility-profits-in-the-crosshairs-amid-affordability-concerns/825610/). It is a return on the equity-financed part of rate base, as example A shows: $49M on $500M of equity inside a $132M revenue requirement.
3. **Rate base CAGR is not EPS CAGR.** AEP shows 13%+ against 9%-11% — [AEP deck, pp.14-15](https://docs.aep.com/docs/newsroom/resources/earnings/2026-10/3Q26EarningsReleasePresentation.pdf)
4. **A capex plan is not approved spending.** PG&E withdrew 2028-2030 guidance, and its slide shows the share of rate base "already authorized" falling from 94% in 2026F and 87% in 2027F to 84%, 79% and 74% for 2028F-2030F — [PG&E deck, p.9](https://s21.q4cdn.com/673114418/files/content_files/Q3_26-Earnings-Presentation.pdf). PECO's withdrawal touches 22% of Exelon's rate base — [Utility Dive, 2026-04-17](https://www.utilitydive.com/news/peco-rate-hike-affordability-pennsylvania-puc-exelon/817760/)
5. **Plan-over-plan increases mix windows.** AEP's "up 30%" compares 2027-31 to 2026-30 and is 28% arithmetically — [Utility Dive, 2026-10-29](https://www.utilitydive.com/news/aep-transmission-data-center-earnings/873189/); [AEP deck, p.19](https://docs.aep.com/docs/newsroom/resources/earnings/2026-10/3Q26EarningsReleasePresentation.pdf)
6. **A request is not an increase, and trackers are not comparable.** LBNL's $18B is IOU major cases with fuel and many riders excluded, and PowerLines' $31B is gas plus electric. Approval rates are 64% and 58% on different samples and years — [LBNL/Brattle, pp.62-63](https://emp.lbl.gov/sites/default/files/2026-07/Retail%20Price%20Trends_2026%20edition_JulyUpdate.pdf); [Utility Dive, 2026-07-14](https://www.utilitydive.com/news/utility-rate-hike-proposals-affordability-powerlines/825167/)
7. **Rates move without rate cases.** Fuel clauses and riders carry much of the change. S&P rate-case data generally exclude fuel adjustments, storm recovery and limited-term riders — [LBNL/Brattle, p.62](https://emp.lbl.gov/sites/default/files/2026-07/Retail%20Price%20Trends_2026%20edition_JulyUpdate.pdf). A witness's analysis put Dominion's typical residential fuel charge at $43.59, up from $20.45 in the 2021 fuel year — [Utility Dive, 2026-10-07](https://www.utilitydive.com/news/virginia-regulators-approve-dominions-fuel-cost-recovery-securitization/832387/)
8. **"Contracted load" is a soft term.** Exelon's high-probability load fell to 11 GW from 18 GW, and its pipeline to 25 GW from 43 GW, in months — [Utility Dive, 2026-07-31](https://www.utilitydive.com/news/exelon-data-center-load-new-jersey-battery-earnings/826686/). FirstEnergy says a 1-GW campus may start with a 100-MW building — [Utility Dive, 2026-10-29](https://www.utilitydive.com/news/firstenergy-data-center-pipeline-maidsville/873149/). Duke separates 7.8 GW signed from 15.4 GW expected by H1 2027 — [Utility Dive, 2026-08-06](https://www.utilitydive.com/news/duke-energy-to-issue-10b-in-equity-to-capture-once-in-a-generation-gro/827039/). AEP's 84 GW contains 35 GW of signed ESAs — [AEP deck, pp.18, 27](https://docs.aep.com/docs/newsroom/resources/earnings/2026-10/3Q26EarningsReleasePresentation.pdf)
9. **Ratings depend on the entity, instrument and agency.** PG&E's deck shows Ba2/BB for 2025, which its endnote defines as Corporation secured debt — [PG&E deck, pp.13, 18](https://s21.q4cdn.com/673114418/files/content_files/Q3_26-Earnings-Presentation.pdf). Utility Dive reports Fitch at BBB- for both parent and utility — [Utility Dive, 2026-10-23](https://www.utilitydive.com/news/pge-needs-wildfire-policy-reform-to-manage-tail-risk-ceo-says/833845/). I could not reconcile those two from the sources opened. EEI's sector "BBB+" is an unweighted S&P parent average — [EEI Q4 2025 Credit Ratings, p.3](https://www.eei.org/-/media/Project/EEI/Documents/Issues-and-Policy/Finance-And-Tax/Quarterly-Financial-Updates/2025_Q4_Credit_Ratings_Summary.pdf)
10. **The BBB+ average hides a tail.** At year-end 2025, 7% of parents were below BBB- and another 5% sat at BBB- — [EEI Q4 2025 Credit Ratings, p.1](https://www.eei.org/-/media/Project/EEI/Documents/Issues-and-Policy/Finance-And-Tax/Quarterly-Financial-Updates/2025_Q4_Credit_Ratings_Summary.pdf)
11. **Securitization is both cheaper and more expensive, depending on the counterfactual.** It costs more than paying immediately, as advocates say — [Utility Dive, 2026-10-07](https://www.utilitydive.com/news/virginia-regulators-approve-dominions-fuel-cost-recovery-securitization/832387/). Against a rate-base return it costs less, as example C shows. Treatment also differs by rating agency view — [AEP deck, p.31](https://docs.aep.com/docs/newsroom/resources/earnings/2026-10/3Q26EarningsReleasePresentation.pdf)
12. **California's wildfire rules are not the national rules.** Strict liability under inverse condemnation is unique to California — [CEA report, p.11](https://www.cawildfirefund.com/sites/wildfire/files/documents/2026/sb-254-natcatresiliencyreport4-7-26.pdf). Outside California, courts have tended to put losses on shareholders, per the reporting on Brattle's analysis — [Utility Dive, 2025-10-06](https://www.utilitydive.com/news/shareholder-earnings-shouldnt-be-default-source-for-wildfire-costs-brattl/801979/)
13. **Monthly price comparisons mislead.** The same national residential series printed 18.8 cents in April (+7.3% YoY), 18.34 in June (+4.98%) and 18.16 in August (+3.4%), so a single month's growth says little — [Utility Dive, 2026-07-14](https://www.utilitydive.com/news/utility-rate-hike-proposals-affordability-powerlines/825167/); [Utility Dive, 2026-09-24](https://www.utilitydive.com/news/affordability-concerns-drive-momentum-for-performance-based-ratemaking/831120/); [EIA EPM](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_5_06_a)
14. **State numbers swing for non-structural reasons.** Connecticut's -18.8% and Hawaii's +22.5% in August 2026 are large single-month moves — [EIA EPM](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_5_06_a). LBNL warns year-over-year drivers vary with state ratemaking idiosyncrasies — [LBNL/Brattle, p.22](https://emp.lbl.gov/sites/default/files/2026-07/Retail%20Price%20Trends_2026%20edition_JulyUpdate.pdf)
15. **The IOU-public price gap is not just profit.** LBNL finds financing explains a minority of it — [LBNL/Brattle, p.46](https://emp.lbl.gov/sites/default/files/2026-07/Retail%20Price%20Trends_2026%20edition_JulyUpdate.pdf)
16. **Federal power is not a federal budget line.** BPA runs on customer revenues — [BPA Finance](https://www.bpa.gov/about/finance). TVA's constraint is a statutory bond cap — [TVA 10-Q, p.55](https://d18rn0p25nwr6d.cloudfront.net/CIK-0001376986/81ff73a3-2df8-47fe-a5db-977396022076.pdf)
17. **Equity value and enterprise value differ wildly here.** AES's "$48B" deal has $10.7B of equity value — [T&D World, 2026-09-17](https://www.tdworld.com/utility-business/news/55406049/report-power-and-utility-ma-deal-activity-surges-to-205b-in-h1-2026)
18. **Utility stocks are rate-sensitive first.** EEI described the index in Q4 2025 as "trading tightly with the 10-year Treasury yield" — [EEI Q4 2025 Stock Performance](https://www.eei.org/-/media/Project/EEI/Documents/Issues-and-Policy/Finance-And-Tax/Quarterly-Financial-Updates/2025_Q4_Stock_Performance_Summary.pdf)
19. **Not all large rate base growth is rate-case-visible.** Transmission flows through FERC formula rates rather than state cases — [AEP deck, p.26](https://docs.aep.com/docs/newsroom/resources/earnings/2026-10/3Q26EarningsReleasePresentation.pdf). AEP expects transmission to be more than half of 2027 operating earnings, counting Transmission Holdco plus transmission inside its operating companies — [AEP deck, p.8](https://docs.aep.com/docs/newsroom/resources/earnings/2026-10/3Q26EarningsReleasePresentation.pdf)
20. **Load growth is not automatically bad for bills.** LBNL's state data run the opposite way over 2019-2025 — [LBNL/Brattle, p.52](https://emp.lbl.gov/sites/default/files/2026-07/Retail%20Price%20Trends_2026%20edition_JulyUpdate.pdf)

### Inferences
- A useful habit is to translate each deck claim into a question for one of four gatekeepers: the commission (is it recoverable?), the rating agency (is it financeable?), the customer (is it affordable?) and the counterparty (is it real?).
- A ten-minute deck read should start at the appendix, because the rating reconciliations, earned ROE chart and rate case table contain the information the front pages summarize favorably.

### Gaps
- No systematic data set of newcomer errors exists; this list is my synthesis of cases where headline and detail diverged in the sources above.
- I could not confirm why Connecticut's August 2026 price fell sharply. Public benefits or supply-rate resets are possible but unverified.

## 6. Which leading indicators, data releases and calendar events do practitioners track?

### Takeaway
Practitioners watch four dials: the 10-year Treasury and Baa spreads for cost of capital, FFO/debt cushions for financing room, rate-case outcomes and earned ROE for regulatory quality, and bills plus elections for political tolerance. The next 90 days are unusually dense, with elections, the California deadline, the Dominion hearing and the first Eaton trial.

### Cited Findings

#### Cost of capital
- 10-year Treasury and Baa yields daily and monthly, and the Baa-Treasury spread — [FRED DGS10](https://fred.stlouisfed.org/series/DGS10); [FRED BAA](https://fred.stlouisfed.org/series/BAA)
- Issuer-specific spreads. Edison quantifies its own at $300M of lifetime cost on 2027 issuance — [Utility Dive, 2026-10-30](https://www.utilitydive.com/news/wildfire-reform-sce-edison-international-earnings/873322/)
- Coupon on recent hybrids as a live market price for sub-debt, such as Xcel's 5.75% — [Xcel 10-Q, p.11](https://d18rn0p25nwr6d.cloudfront.net/CIK-0000072903/f6cdf703-d706-47e4-9e56-ee32273aeabd.pdf)
- FirstEnergy disclosed a 4.7% average rate on its 2026 subsidiary debt plan — [FE deck, p.9](https://s27.q4cdn.com/655807321/files/content_files/3Q26-FE-Strategic-and-Financial-Highlights.pdf)

#### Regulatory quality
- S&P RRA's semiannual ROE review, published 2026-09-03 for H1 [snippet] — [S&P Global](https://www.spglobal.com/market-intelligence/en/news-insights/research/2026/09/average-gas-roe-edges-down-as-electric-holds-firm-in-h1-2026)
- EEI quarterly financial updates on rate reviews, credit, dividends and stock performance, plus the annual Financial Review — [EEI Finance and Tax](https://www.eei.org/en/issues-and-policy/finance-and-tax)
- Earned ROE tables and rate-case grids in each quarter's deck — [AEP deck, pp.28-29](https://docs.aep.com/docs/newsroom/resources/earnings/2026-10/3Q26EarningsReleasePresentation.pdf); [FE deck, pp.16-17](https://s27.q4cdn.com/655807321/files/content_files/3Q26-FE-Strategic-and-Financial-Highlights.pdf)
- Approval percentages and ask-award gaps — [LBNL/Brattle, pp.62-64](https://emp.lbl.gov/sites/default/files/2026-07/Retail%20Price%20Trends_2026%20edition_JulyUpdate.pdf); [EEI Rate Review](https://www.eei.org/-/media/Project/EEI/Documents/Issues-and-Policy/Finance-And-Tax/Quarterly-Financial-Updates/2025_Q3_Rate_Review_XLSX.xlsx)
- FERC ROE dockets, notably New England's 11.39% filing, adder complaints and appellate review — [Utility Dive, 2026-05-01](https://www.utilitydive.com/news/new-england-transmission-ferc-eversource-roe/819055/)

#### Prices and affordability
- EIA Electric Power Monthly. The latest is data for August 2026, and the next release is 2026-11-24 — [EIA EPM](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_5_06_a)
- BLS CPI electricity index — [FRED CUSR0000SEHF01](https://fred.stlouisfed.org/series/CUSR0000SEHF01)
- PowerLines quarterly request tracker — [PowerLines, 2026-07-14](https://powerlines.org/utilities-request-18-6-billion-in-rate-increases-in-first-half-of-2026/)
- LBNL/Brattle retail trends, with a July 2026 update of the April edition — [LBNL/Brattle](https://emp.lbl.gov/sites/default/files/2026-07/Retail%20Price%20Trends_2026%20edition_JulyUpdate.pdf)

#### Financing room
- FFO/debt against stated thresholds, liquidity, and equity already forward-sold — [AEP deck, p.31](https://docs.aep.com/docs/newsroom/resources/earnings/2026-10/3Q26EarningsReleasePresentation.pdf); [Xcel 10-Q, p.39](https://d18rn0p25nwr6d.cloudfront.net/CIK-0000072903/f6cdf703-d706-47e4-9e56-ee32273aeabd.pdf)
- Rating actions, especially at the investment-grade boundary. SCE and PG&E are the names to watch — [Utility Dive, 2026-07-31](https://www.utilitydive.com/news/california-utilities-credit-downgrades-wildfire-liability-edison/826678/); [Utility Dive, 2026-10-23](https://www.utilitydive.com/news/pge-needs-wildfire-policy-reform-to-manage-tail-risk-ceo-says/833845/)

#### Demand and supply-chain signals
- Signed ESAs, collateral and take-or-pay terms rather than pipeline GW — [AEP deck, p.18](https://docs.aep.com/docs/newsroom/resources/earnings/2026-10/3Q26EarningsReleasePresentation.pdf); [Utility Dive, 2026-07-31](https://www.utilitydive.com/news/exelon-data-center-load-new-jersey-battery-earnings/826686/)
- Weather-normalized sales. AEP's Ohio Power was +15.4% and AEP Texas +10.5% YTD 2026 — [AEP deck, p.40](https://docs.aep.com/docs/newsroom/resources/earnings/2026-10/3Q26EarningsReleasePresentation.pdf)
- Gas turbine lead times. GE Vernova's backlog reached 116 GW, with 2031 slots being reserved — [Utility Dive Q2 roundup, citing 2026-07-23](https://www.utilitydive.com/news/2026-q2-roundup-utilities-emphasize-project-execution-ratepayer-protec/827997/)
- Large-load tariff terms such as minimum duration, exit fees and demand minimums — [Utility Dive, 2026-09-08](https://www.utilitydive.com/news/large-load-tariffs-lbnl-brattle/829796/)

#### Calendar (dated, as of 2026-11-01)
- **2026-11-03: elections.** Georgia's PSC could flip to Democratic control for the first time in three decades. Michigan Proposal 2 would bar regulated utilities from donating to state politicians, and Ann Arbor votes on Proposal E — [Latitude Media, 2026-10-30](https://www.latitudemedia.com/news/the-most-pivotal-midterm-races-for-energy/). 36 states hold gubernatorial elections — [Utility Dive, 2026-06-15](https://www.utilitydive.com/news/utility-sector-outlook-deteriorates-affordability-rates-fitch/822888/)
- **Early November: remaining Q3 reports.** Duke, Southern, Entergy, Sempra, DTE and others had no Q3 earnings 8-K on EDGAR at this pull — [EDGAR submissions API, Duke example](https://data.sec.gov/submissions/CIK0001326160.json)
- **2026-11-05, 11-09, 11-10: Virginia SCC telephonic public hearings, then 2026-11-17 evidentiary hearing.** A decision is due in January 2027 on the current 180-day clock — [Utility Dive, 2026-10-12](https://www.utilitydive.com/news/local-hearing-dominion-nextera-merger-rates-data-centers/832739/)
- **2026-11-15: California constitutional deadline** to send a bill to the governor, per Edison's Pizarro. A new governor and Legislature follow in 2027 — [Utility Dive, 2026-10-30](https://www.utilitydive.com/news/wildfire-reform-sce-edison-international-earnings/873322/)
- **2026-11-24: next EIA Electric Power Monthly** — [EIA EPM](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_5_06_a)
- **Q4 2026:** West Virginia order on FirstEnergy's Maidsville plant, and New Mexico rate case decision for Xcel by year end — [FE deck, p.4](https://s27.q4cdn.com/655807321/files/content_files/3Q26-FE-Strategic-and-Financial-Highlights.pdf); [Utility Dive, 2026-10-30](https://www.utilitydive.com/news/xcel-energy-renewables-wind-earnings/873273/)
- **January 2027:** first Eaton Fire jury trial — [Utility Dive, 2026-07-31](https://www.utilitydive.com/news/california-utilities-credit-downgrades-wildfire-liability-edison/826678/)
- **Q1 2027:** APCo Virginia order — [AEP deck, p.28](https://docs.aep.com/docs/newsroom/resources/earnings/2026-10/3Q26EarningsReleasePresentation.pdf)
- **February 2027:** FirstEnergy plan roll-forward — [FE deck, p.11](https://s27.q4cdn.com/655807321/files/content_files/3Q26-FE-Strategic-and-Financial-Highlights.pdf)
- **Late February 2027:** DTE rate decision expected — [Utility Dive, 2026-04-24](https://www.utilitydive.com/news/dte-to-propose-474m-electric-rate-hike-followed-by-2-year-freeze/818403/)
- **2027-05-20:** New England ROE refund deadline — [Utility Dive, 2026-05-01](https://www.utilitydive.com/news/new-england-transmission-ferc-eversource-roe/819055/)
- **2027-05-31:** Blackstone-TXNM outside date — [Utility Dive, 2026-09-14](https://www.utilitydive.com/news/blackstone-txnm-deal-faces-fresh-questions-from-new-mexico-doj/830292/)
- **June 2027:** I&M Indiana order expected — [AEP deck, p.28](https://docs.aep.com/docs/newsroom/resources/earnings/2026-10/3Q26EarningsReleasePresentation.pdf)
- **Summer 2027:** PG&E strategic review target — [T&D World, 2026-10-27](https://www.tdworld.com/utility-business/news/55414573/pges-poppe-floats-gas-business-spin-scenario)
- **H2 2027:** NextEra-Dominion expected close — [NextEra slides, p.12](https://www.investor.nexteraenergy.com/~/media/Files/N/NEE-IR/reports-and-fillings/quarterly-earnings/2026/Q3%202026/Q3%202026%20Earnings%20Slides_vF.pdf)

### Inferences
- The most informative single event near term is the combination of California's November 15 deadline and the first rating action that follows it. A downgrade of SCE at S&P would cross into non-investment grade, which would test the "up to $21B" Wildfire Fund narrative against financing reality.
- Georgia's PSC result is a sector-wide signal because the Southeast has been the highest-ROE, highest-capex growth region. A flip would raise perceived regulatory risk beyond Georgia.
- The Virginia SCC's treatment of the capital structure proposal matters more than the bill credit. Credits are one-time costs, while a lower equity ratio would be a durable earnings reduction and a template for other states.
- The Dominion-NextEra spread, computed daily, is a cheap public read on merger-approval odds.

### Gaps
- EEI Financial Conference and NARUC annual meeting dates could not be extracted from Utility Dive's conference list. FERC open meeting dates were not obtained because ferc.gov is unavailable.
- I did not find confirmed Q3 earnings dates for the companies yet to report.
- PJM's next capacity auction date and any FERC large-load rule timing belong to other research topics and were not checked here.
- Georgia PSC seat-by-seat details and polling were not obtained; only the control framing from Latitude Media and a Bloomberg headline listed by Utility Dive were seen.
