# Project Finance and Development in the US Energy Market

*Current as of 2026-11-01. Research limits: this session's WebSearch budget ran out after three searches, so findings come from direct fetches of primary documents, publisher listing pages and sitemaps; no search-engine, proxy or archive workaround was used. `www.sec.gov` document pages returned 403 (the `data.sec.gov` filing index worked, so I know what was filed, not what it says). Also unavailable: pv-tech.org (403), blackstone.com (403), ir.blackstone.com (429), and the Constellation, NRG, Talen and Clearway IR sites (403). Utility Dive began returning 429 late in the session, so articles known only by URL slug are listed in Gaps and not used as facts. Markers: "[sibling note]" means carried from another note in this repo with its original link, not re-read here. "[panelist]" means a practitioner's statement at a Norton Rose Fulbright (NRF) event, which is informed opinion rather than audited data. Crux, Reunion and LevelTen sell products in the markets they measure, so treat their forecasts as vendor views. "My arithmetic" and "my model" are mine, not sourced.*

## How does this actually work, step by step, including a worked numeric example where one helps?

### Takeaway
A US power project is a stack of contracts that turns a site and a queue position into a financeable cash flow. Development risk is funded by sponsors at equity-like cost, then refinanced at each de-risking step. In 2026, a clean solar deal is typically funded by tax credit monetization, debt sized to a P50 coverage ratio, and 10-20% sponsor equity. The newest structures replace energy price exposure with availability-based capacity payments backed by a hyperscaler parent. That shifts the credit question from "what will power be worth?" to "will this counterparty keep paying?"

### Cited Findings

#### Development sequence and what each stage buys
1. **Site control.** FERC's Order 2023 pro forma requires 90% site control at the interconnection request and 100% at the facilities study and at the interconnection agreement; customers facing regulatory limits may post $10,000/MW instead (floor $500,000, ceiling $2 million) — [88 FR 61014, sibling note](https://www.govinfo.gov/content/pkg/FR-2023-09-06/html/2023-16628.htm)
2. **Queue position.** Readiness deposits step up to 5% and then 10% of assigned upgrade cost. The withdrawal penalty rises through 2x study cost, 5%, 10%, and 20% if an executed agreement terminates before operation — [88 FR 61014, sibling note](https://www.govinfo.gov/content/pkg/FR-2023-09-06/html/2023-16628.htm). Median request-to-operation was 61 months for projects built in 2025; 13% of capacity requested in 2000-2020 had reached operation by end-2025 — [LBNL Queued Up 2026, sibling note](https://eta-publications.lbl.gov/sites/default/files/2026-06/queued_up_2026_edition.pdf)
3. **Permits and community.** About 24% of US counties have adopted or are considering bans, moratoriums or zoning hurdles on utility-scale wind and solar [panelist] — [NRF, Aug. 20, 2026](https://www.projectfinance.law/publications/construction-challenges). Developers now start stakeholder mapping "the moment we first hit the ground" and run polling, paid media and union MOUs; one CEO reports hiring security to accompany developers [panelists] — [NRF, Aug. 20, 2026](https://www.projectfinance.law/publications/construction-challenges); [NRF, July 31, 2026](https://www.projectfinance.law/publications/data-center-blowback)
4. **Offtake.** Historically the PPA led. Now some sponsors deliberately sequence it later: Deriva does not sign a PPA before the EPC contract and interconnection costs are nailed down, and Apex says signing a PPA first "is not the best move" while power prices rise [panelists] — [NRF, Aug. 20, 2026](https://www.projectfinance.law/publications/construction-challenges)
5. **Procurement and construction start.** Deposits that once followed financial close now come first. rPlus says "it is all about early delivery and early spend before financial close" [panelist] — [NRF, Aug. 20, 2026](https://www.projectfinance.law/publications/construction-challenges). That spend is funded with pre-NTP (notice to proceed) loans, about $6B in H1 2026 — [Crux, Oct. 6, 2026](https://www.crux.com/blog/clean-energy-financing-in-2026)
6. **Financial close.** A loan takes a minimum of 12 weeks; some have run a year. Tax equity commits about 18 months ahead [panelists] — [NRF, June 9, 2026](https://www.projectfinance.law/publications/renewables-financing-update); [NRF, Jan. 29, 2026](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook)
7. **Construction.** A 500-MW solar project takes about 18 months, and lenders want roughly a six-month buffer before any tax deadline [panelist] — [NRF, Aug. 21, 2026](https://www.projectfinance.law/publications/a-market-in-motion)
8. **Commercial operation.** Construction debt converts or is refinanced. Tax credits vest, the credit bridge is repaid, and operating assets become recyclable capital. Selling within five years of placed-in-service can trigger ITC recapture unless handled in structure — [Crux](https://www.crux.com/blog/itc-vs-ptc)
9. **Recontracting.** A 15- to 20-year PPA on a 40-year asset leaves a merchant tail that dominates valuation: "You can put in one price curve that gives you a 10% return. Another price curve gives you a 20% return" [panelist] — [NRF, Sept. 2, 2026](https://www.projectfinance.law/publications/ma-current-market-conditions)

#### Offtake instruments
- **Physical PPA.** The buyer or its agent takes title at a delivery point. This route depends on retail choice and on the project being in the same wholesale market as the load — [LevelTen, 2019](https://www.leveltenenergy.com/post/physical-power-purchase-agreement-or-virtual-ppa)
- **Virtual PPA (VPPA, financial PPA, contract for differences).** The generator sells at spot and exchanges floating revenue for a fixed payment, settled usually monthly. The project pays the buyer if market revenue exceeds strike times quantity, and the buyer pays the project if it falls short. Often the only commodity that changes hands is the REC — [NRF, 2017](https://www.projectfinance.law/publications/2017/october/financing-projects-with-virtual-ppas); [LevelTen, 2019](https://www.leveltenenergy.com/post/physical-power-purchase-agreement-or-virtual-ppa)
- **Bank or fixed-shape hedge.** Financial buyers buy fixed hourly blocks, not as-generated output, so a wind or solar project can be short in exactly the hours prices spike. A 2019 NRF example: 50 MWh sold at $20 and bought at the then-$9,000 cap costs $449,000 in one hour. A "balance of hedge" insurance product transfers that weather-price covariance — [NRF, 2019](https://www.projectfinance.law/publications/2019/june/covariance-risk-what-it-is-and-how-to-manage-it)
- **Energy storage toll.** The buyer pays a fixed capacity fee and controls dispatch. Tolling agreements usually run 15 years or more [panelist], and a hyperscaler toll became more common only in the six months before June 2026 — [NRF, Aug. 26, 2026](https://www.projectfinance.law/publications/battery-gold-rush)
- **Capacity-backed energy services deal.** The pattern for data centers. NRG's 1.2-GW Texas combined cycle has a minimum 15-year term, a parent guarantee and more than 95% of cash flow from capacity payments: "we're paid for the megawatts we build and make available, not for how much the data center runs" — [Utility Dive, Aug. 6, 2026](https://www.utilitydive.com/news/nrg-nears-12-gw-hyperscaler-deal-amid-texas-data-center-pause/827212/). Hyperscaler physical contracts differ sharply from VPPAs; Lotus's first gas contract took 15 months, the first six spent on physical architecture, against a demanded 99.9% availability guarantee [panelist] — [NRF, Sept. 2, 2026](https://www.projectfinance.law/publications/ma-current-market-conditions)
- **Hub versus node.** Banks charge more for projects with electricity basis risk — [NRF, Jan. 29, 2026](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook). Siting beside new load is reducing basis risk for some new plants [panelist] — [NRF, Sept. 2, 2026](https://www.projectfinance.law/publications/ma-current-market-conditions)

#### LevelTen's index: what it measures
- It reports prices developers **offered** on its marketplace, not signed prices — [LevelTen Q3 2026](https://www.leveltenenergy.com/post/levelten-north-american-ppa-price-index-q3-2026). It covers six US ISOs and one Canadian ISO — [Utility Dive, Feb. 25, 2026](https://www.utilitydive.com/news/renewable-ppa-prices-up-9-in-2025-set-to-continue-ascent-with-energy-dema/812990/)
- Q3 2026 introduced a new Core-Markets P25 metric, so the dollar level is a series break. Do not splice it onto older dollar figures. The free posts do not define P25; I read it as the 25th percentile of offers — [LevelTen Q3 2026](https://www.leveltenenergy.com/post/levelten-north-american-ppa-price-index-q3-2026)
- Its metric that matters to buyers is Projected Settlement Value. In Q4 2025, markets with many negative-PSV offers were "reaching the limits of buyers' downside tolerance" — [LevelTen Q4 2025](https://www.leveltenenergy.com/post/levelten-q4-2025-north-american-ppa-price-index-solar-prices-rise-while-wind-experiences-a-slight-decline)

#### Tax credit monetization
- Tax credits account for 30% to 70% of the cost of US renewable projects. There are at least five routes: partnership flips, hybrids where the partnership sells credits, preferred equity partnerships with cash investors where the partnership sells all credits, straight sales, and sale-leasebacks — [NRF, Jan. 29, 2026](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook)
- Tax equity was historically about 35% (±5) of the stack on ITC deals and 65% (±10) on PTC deals. JPMorgan now puts ITC deals at about 45%, because bonuses lift credits to 40-50%; PTC share is falling toward that level as capex rises. Nearly 80% of projects it evaluates choose the ITC — [NRF, Jan. 29, 2026](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook)
- **Hybrid mechanics differ on who holds price risk.** US Bank buys through the partnership and says "there is no liquidity or price risk to the sponsor." JPMorgan says it depends on the model chosen. Investors in preferred equity typically leave the sponsor to find the buyer [panelists] — [NRF, June 9, 2026](https://www.projectfinance.law/publications/renewables-financing-update)
- **Step-up.** Selling a project into a partnership at fair market value raises ITC basis. JPMorgan called the choice between preferred equity and tax equity "an arbitrage play on step ups." US Bank applies more scrutiny to "stacked" step-ups — [NRF, June 9, 2026](https://www.projectfinance.law/publications/renewables-financing-update)
- **Bridge loans.** Covered: 98% of the contracted price at about SOFR+150 bp. Uncovered: 75% of proceeds assuming 90 cents, or about 67.5% of face, at about SOFR+225 bp (some lenders use 70%) — [NRF, Jan. 29, 2026](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook). MUFG and Rabobank said in June they had not moved the 90-cent assumption — [NRF, June 9, 2026](https://www.projectfinance.law/publications/renewables-financing-update)
- **Who can buy.** OBBBA left credit sales in place, except to buyers the FEOC rules bar from claiming them — [NRF, July 7, 2025](https://www.projectfinance.law/publications/effects-of-one-big-beautiful-bill-on-projects)
- **Risk transfer.** Buyers are insured; sellers usually buy the policy. 60-70% of ITC deals carried insurance in H1 2025. Recapture has occurred in about 0.5% of deals — [Crux, Nov. 2025](https://www.crux.com/blog/tax-credit-insurance-coverage-cost-and-how-to-procure). PTCs carry no recapture risk — [same](https://www.crux.com/blog/tax-credit-insurance-coverage-cost-and-how-to-procure)
- **Accounting.** PAM accounting requires cash distributions under 10% of the present value of credits, tax benefits and cash, and bars the investor from significant influence. NRF's panel called it net positive for developers — [NRF, Jan. 29, 2026](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook)

#### Debt terms (January 2026; lenders said in June nothing had moved)
| Item | Term | Source |
|---|---|---|
| Construction plus bridge advance | Up to 90%; some lenders to 95% | [NRF, Jan. 2026](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook) |
| Construction spread, clean deal | 150 bp (125-137.5 bp for the best sponsors) | [NRF, Jan. 2026](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook) |
| Term loan spread | 162.5-187.5 bp; +25 bp at 10-20% merchant; +25 bp more at 30-40% | [NRF, Jan. 2026](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook) |
| DSCR, contracted | Solar P50 1.25-1.30x; wind P50 1.35-1.40x; storage 1.15-1.20x | [NRF, Jan. 2026](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook) |
| P90 test | Full repayment via 100% cash sweep while contracted | [NRF, Jan. 2026](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook) |
| DSCR, merchant cash flow | Solar 1.75x; wind 1.80x; storage 2.0x | [NRF, Jan. 2026](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook) |
| Merchant cap | 25-30% (Apollo's Apterra); "definitely not going over 40%" (MUFG) | [NRF, Jan. 2026](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook) |
| Data center DSCR | 1.15x project; down to 1.05x on contracted hyperscaler portfolios | [NRF, Jan. 2026](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook) |
| Pre-NTP, holdco DSCR-sized | SOFR+350-450 bp | [NRF, Jan. 2026](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook) |
| Pre-NTP, borrowing base | SOFR+450-600 bp; 50-60% of development value, 75-80% of operating | [NRF, Jan. 2026](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook) |
| Pre-NTP, early stage | SOFR+600-800 bp; rare now | [NRF, Jan. 2026](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook) |
| Sponsor equity | 10-20% for utility solar, C&I, residential, storage; 20-30% for RNG, manufacturing, minerals, geothermal | [Crux, Oct. 2026](https://www.crux.com/blog/clean-energy-financing-in-2026) |
| Crux survey DSCR range | 1.20x (contracted, established) to 2.00x (merchant, newer tech) | [Crux, Oct. 2026](https://www.crux.com/blog/clean-energy-financing-in-2026) |

"Spreads have not moved" and "DSCRs have also not moved" as of June — [NRF, June 9, 2026](https://www.projectfinance.law/publications/renewables-financing-update)

#### Merchant, hybrid and storage revenue
- Apollo's Ralph Cho called merchant battery financing in ERCOT "essentially on life support" and doubted the market would accept significant merchant renewable financing anywhere; MUFG agreed that banks "have been burned" [panelists] — [NRF, Jan. 29, 2026](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook)
- Storage owners report moving from arbitrage to long-term contracts. Key Capture: "If storage continues to try to go after arbitrage, we will kill ourselves" [panelists] — [NRF, Aug. 26, 2026](https://www.projectfinance.law/publications/battery-gold-rush). Merchant ERCOT storage earned about $24/kW-yr annualized in 2026, down from $193 in 2023 — [storage-flexibility, sibling note](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)
- Lazard models solar-plus-storage at $61-$156/MWh, and standalone four-hour storage at $210-$292/MWh unsubsidized with $270-$365/kWh capital cost; it uses 20% debt and 80% equity for storage against 60/40 for generation — [Lazard, July 2026](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf)
- BNEF tracked 5.8 GW of co-located and hybrid corporate deals in 2025 and expects those structures to become standard — [Utility Dive, Feb. 19, 2026](https://www.utilitydive.com/news/corporate-clean-energy-procurement-ppa-meta-amazon-google/812591/)

#### EPC and procurement
- EPC margins do not fund much risk: "I can take risks and give you a nice fat price for it or you can take that risk and keep the upside." Contractors sell utilization, so a multi-project pipeline gets better pricing than a single job. Signal scores opportunities on 15 criteria and will not bid a blind low-bid process [panelist] — [NRF, Aug. 20, 2026](https://www.projectfinance.law/publications/construction-challenges)
- Bargaining power has flipped: "We now have to pitch our projects to contractors" (Scout). Data centers poach craft labor at two to three times EPC pay rates [panelists] — [NRF, Aug. 20, 2026](https://www.projectfinance.law/publications/construction-challenges)
- A common split: rPlus procures modules, transformers and batteries itself and lets the EPC do the rest. Its 400-MW Green River solar-plus-storage project cost over $1B. No one in the conference audience could claim a project without change orders [panelists] — [NRF, Aug. 20, 2026](https://www.projectfinance.law/publications/construction-challenges)
- Tariff risk ends up nowhere comfortable. Lenders "will not take tariff risk"; sponsors negotiate splits with suppliers and EPCs, and lenders look to contingency. Rabobank absorbs a 1-2% capex effect in contingency, and above that looks to sponsor support, letters of credit or contingent equity [panelists] — [NRF, June 9, 2026](https://www.projectfinance.law/publications/renewables-financing-update); [NRF, Aug. 21, 2026](https://www.projectfinance.law/publications/a-market-in-motion)
- For gas, EPC is about 84% of the PJM monitor's combined-cycle cost, and the "$2,500/kW" headline refers to 20-35 MW units, not heavy-frame plants — [generation, sibling note](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf)

#### Data center financing
- Loans are mini-perms: construction plus three or four years, refinanced into ABS, CMBS or private placements. No tax equity. It sits between project finance and commercial real estate. Hyperscaler leases paid about 100-150 bp above their corporate bonds as of 2025 [panelists] — [NRF, June 11, 2025](https://www.projectfinance.law/publications/data-center-financing-structures)
- A typical project costs at least $20M/MW [panelist] — [NRF, Sept. 2, 2026](https://www.projectfinance.law/publications/ma-current-market-conditions). For behind-the-meter supply, Cho treats the risk as equal to hyperscaler rent if there is a full passthrough — [NRF, Jan. 29, 2026](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook)

### Inferences

#### Worked example A: one VPPA month (illustrative; only the strike is sourced)
100-MW-class solar with 20,000 MWh in the month. Strike $64.23/MWh (LevelTen's Q3 Core-Markets P25 used as a placeholder). Hub-settled, generation-weighted hub price $42; project's node price $36.
- Buyer pays project: ($64.23 − $42) × 20,000 = $444,600
- Project's market revenue: $36 × 20,000 = $720,000
- Project's total: $1,164,600, or **$58.23/MWh**. The $6 gap is basis, and it stays with the project in a hub-settled deal.
- In a negative-price hour with the hub at −$10, the buyer pays $74.23/MWh on that volume unless the contract has a floor.
- LBNL put 2025 solar market value at $41/MWh [sibling note](https://emp.lbl.gov/sites/default/files/2026-10/Utility%20Scale%20Solar%202026%20Edition%20Slides.pdf). A $64 strike against that is an expected out-of-pocket cost of roughly $23/MWh at today's capture prices. The buyer is paying for RECs and a long-dated hedge against rising prices, not buying a bargain.

#### Worked example B: capital stack and the value of the credit (my model; illustrative, pre-tax, ignores interest during construction, fees, reserves, and depreciation)
Inputs from sources: 200 MW; $1,550/kW and $17.25/kW-yr O&M (midpoints of [Lazard](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf) ranges); 25% capacity factor (midpoint); 35-year life ([Lazard](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf)); 1.30x DSCR ([NRF](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook)); $0.913 ITC price ([Crux](https://www.crux.com/blog/2026-mid-year-market-intelligence-report-5-takeaways-for-clean-energy-developers)); 11.5% equity return, the midpoint of the panel's 11-12% levered after-tax range ([NRF](https://www.projectfinance.law/publications/ma-current-market-conditions)). My assumptions: 95% of cost is eligible basis; 20-year flat PPA; 18-year debt at 6.45% (see Q3 inference for how I derived it); $45/MWh merchant tail.

| | 40% ITC | 30% ITC | No credit |
|---|---|---|---|
| PPA needed for 11.5% | **$51.1/MWh** | $57.2/MWh | **$75.6/MWh** |
| Uplift to no-credit | +48% | +32% | n/a |

40% ITC stack on $310M: credit sale $107.6M (35%), debt $152.4M (49%), sponsor equity $50.1M (16%). Sponsor equity lands inside Crux's 10-20% range, a useful sanity check. Without a credit: debt $238.9M, equity $71.1M.

| Sensitivity on the 40% ITC case | PPA change |
|---|---|
| Debt rate +100 bp (debt capacity −7%) | +$2.6/MWh |
| Capex +10% | +$4.6/MWh |
| Credit sold at $0.89 instead of $0.913 | +$0.6/MWh |
| Equity return 7.5% rather than 11.5% (the panel's contracted figure) | −$7.5/MWh |
| Merchant tail $25 rather than $45 | +$1.6/MWh |
| Merchant tail $90 rather than $45 | −$3.6/MWh |

Three readings:
- The credit is worth about $18-$25/MWh here. That is larger than a full point of interest and larger than a 10% capex shock combined.
- My model gives a level below LevelTen's $64 offers. That is expected: Lazard says its figures do not fully capture ongoing tariff effects or network upgrades, my model omits financing costs, and P25 is an ask rather than a signed price.
- The uplift lines up with independent estimates (see Q4, debate 1): Camelot's about +50%, Cypress Creek's +42-50%, Rabobank's +30-50%.

Bridge sizing in the same case: ITC face $117.8M. Uncovered bridge about $79.5M at SOFR+225 (about 6.2% at SOFR 3.94%). Covered about $105.4M at SOFR+150 (about 5.4%). A signed buyer therefore frees about $26M of equity-like funding during construction and cuts its cost by 75 bp.

Step-up in the same case: an illustrative 15% appraisal uplift adds about $16M of credit sale proceeds, which shows why basis is litigated and why [Alta Wind](https://www.projectfinance.law/publications/tax-basis-issues-alta-wind-round-three) matters even if outcomes stayed mostly unchanged.

#### Worked example C: ITC or PTC (my arithmetic)
Lazard's $3/MWh PTC adder against a 10-point ITC adder implies a base near $30/MWh ([Lazard](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf)). Sold at $0.930 and discounted at 7.7% for 10 years on the same project, with a bonus on both sides, the PTC beats the 40% ITC ($107.6M) only above about a 29% capacity factor. That helps explain JPMorgan's roughly 80% ITC share: high capex and modest capacity factors favor the ITC.

#### Worked example D: what a hyperscaler pays for firm new gas (my arithmetic)
NRG: $3.2B for 1.2 GW (about $2,670/kW) — [Utility Dive](https://www.utilitydive.com/news/nrg-nears-12-gw-hyperscaler-deal-amid-texas-data-center-pause/827212/); 12-15% pretax unlevered IRR target — [POWER, sibling note](https://www.powermag.com/more-data-center-operators-commit-to-abbotts-texas-standards-as-power-companies-endorse-ercot-batch-framework/). A level payment recovering the investment at 12% over 15 years is about $470M a year: $392/kW-yr, or about $1,070/MW-day. Allowing 30% residual value lowers it only to about $1,010/MW-day. PJM's capped price for 2028/29 yields about $92.5/kW-yr for a gas CC — [capacity-adequacy, sibling note](https://www.monitoringanalytics.com/reports/Reports/2026/IMM_Analysis_of_the_20282029_RPM_Base_Residual_Auction_Part_A_20261030.pdf). The two are not like for like: ERCOT has no capacity market, NRG's project has its own energy arrangements, and energy margins and term differ. The direction is still informative: new-build gas requires a contract several times the capped PJM capacity revenue unless energy margins are large. Hyperscalers are the buyers able to pay that.

#### Worked example E: discount rate sensitivity (my arithmetic on Lazard's table)
Moving after-tax WACC from 4.2% to 10.0% lifts average LCOE by 57% for solar ($53 to $83), 53% for onshore wind, 42% for gas CC ($74 to $105) and 124% for nuclear ($130 to $291) — [Lazard p.11](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf). Per WACC point, that is about $5/MWh for solar, wind and gas CC, and about $28/MWh for nuclear. Nuclear is therefore mainly a cost-of-capital problem, which is why government loans matter so much for it.

### Gaps
- Actual VPPA terms (settlement point mix, floors, curtailment, buyer credit support) are private. LevelTen's full index, storage toll prices and hybrid data are subscriber-only.
- Revenue puts and proxy revenue swaps were not refreshed; NRF's articles on them predate 2020 and were not read.
- I found no current public $/kW benchmarks for development-stage or ready-to-build asset sales.
- VPPA derivative accounting (ASC 815) and any FASB changes were not researched.
- Typical EPC liquidated damages, wrap terms and contingency percentages were not found in a citable source.
- The 2026 PTC rate was not confirmed; about $30/MWh is my inference from Lazard's adder.

## Who are the players, what are their incentives, and who pays whom?

### Takeaway
The market has split in two. Scale players (hyperscalers, mega-funds, investment-grade IPPs, the largest banks) transact with each other in sizes smaller developers cannot reach. Everyone else fights for tax equity tickets, EPC attention and lender mandates. Private capital is moving from "renewables platforms" toward contracted storage, gas for data centers, and take-privates of hybrid utility-IPPs, while its own exit problem grows.

### Cited Findings

#### Who pays whom
| Payer | Payee | For | Size or term | Source |
|---|---|---|---|---|
| Corporate tax buyers | Project owners | Credits at $0.913 (ITC), $0.930 (PTC) | Transfer market tracking $47.5-49.0B in 2026 | [Crux](https://www.crux.com/blog/tax-credit-investors-need-to-know-in-h2-2026) |
| Tax equity, preferred equity | Partnerships | Credits, cash, step-up | Projected $46.3B in 2026; pref $7.4B | [Crux](https://www.crux.com/blog/2026-mid-year-market-intelligence-report-5-takeaways-for-clean-energy-developers) |
| Hyperscalers | IPPs | Capacity, energy | NRG: 15-year minimum, parent guaranteed | [Utility Dive](https://www.utilitydive.com/news/nrg-nears-12-gw-hyperscaler-deal-amid-texas-data-center-pause/827212/) |
| Hyperscalers | Nuclear owners | 20-year output | Vistra-Amazon 1.2 GW from 2027; Vistra-Meta 2.1 GW plus uprates; Constellation-Meta Clinton | [Utility Dive](https://www.utilitydive.com/news/vistra-texas-data-center-pause-comanche-amazon-earnings/827434/); [Utility Dive](https://www.utilitydive.com/news/meta-nuclear-deal-oklo-vistra-terrapower-ai-data-centers/809215/) |
| Utilities or load | Storage owners | Tolls | Usually 15+ years | [NRF](https://www.projectfinance.law/publications/battery-gold-rush) |
| Corporates | Wind and solar projects | VPPA settlement, RECs | LevelTen offers $64.23 (solar), $68.27 (wind) | [LevelTen](https://www.leveltenenergy.com/post/levelten-north-american-ppa-price-index-q3-2026) |
| DOE | Nuclear sponsors | Loans and commitments | $5B Constellation and $4.2B Vistra (both conditional); up to $1.9B Duane Arnold (closed); $17.5B AP1000 long-lead (committed) | [generation, sibling note](https://www.powermag.com/doe-offers-constellation-up-to-5b-loan-for-1-1-gw-of-nuclear-uprates-at-eight-plants/); [NextEra](https://www.investor.nexteraenergy.com/~/media/Files/N/NEE-IR/reports-and-fillings/quarterly-earnings/2026/Q3%202026/2026-1021%20NEEQ32026News%20Release%20vFinal.pdf); [Brookfield](https://bep.brookfield.com/sites/brookfield-bep-v2/files/Brookfield-BEP-IR-V2/2026/Q2/q2-2026-press-release-7-30-26.pdf) |
| Sponsors | Banks, private credit | Spread plus fees | 2025 N. American project finance about $260B | [NRF](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook) |
| Sellers | Insurers | Tax credit cover | 60-70% of ITC deals in H1 2025; a growing share pricing at 5%+ | [Crux](https://www.crux.com/blog/tax-credit-insurance-coverage-cost-and-how-to-procure); [Crux](https://www.crux.com/blog/2026-mid-year-market-intelligence-report-5-takeaways-for-clean-energy-developers) |

#### Developers and IPPs
- **NextEra Energy Resources (as of Oct. 21, 2026).** Backlog about 36.7 GW after adding 3.7 GW in Q3, of which 2.4 GW was storage, and about 15 GW in 12 months. It has a 20-year PPA for about 1 GW of Point Beach, subject to Wisconsin approval, and a pipeline of 30 potential large-load hubs. Interest rate hedging exceeds $48B at about 4% average and about nine years' tenor, which it says lets it "lock in project economics at PPA execution and avoid window risk" — [NextEra Q3 release](https://www.investor.nexteraenergy.com/~/media/Files/N/NEE-IR/reports-and-fillings/quarterly-earnings/2026/Q3%202026/2026-1021%20NEEQ32026News%20Release%20vFinal.pdf); [Q3 script](https://www.investor.nexteraenergy.com/~/media/Files/N/NEE-IR/reports-and-fillings/quarterly-earnings/2026/Q3%202026/Q3%202026%20Earnings%20Script_VF.pdf)
- **Vistra.** 44 GW of capacity; Q2 adjusted EBITDA $1.767B, helped by hedges. Amazon's 1.2-GW Comanche Peak PPA starts in 2027. Management supports Abbott's pause and wants queues culled — [Utility Dive, Aug. 10, 2026](https://www.utilitydive.com/news/vistra-texas-data-center-pause-comanche-amazon-earnings/827434/)
- **NRG.** Bought 13 GW from LS Power in January; Virginia's RGGI return cost about $70M, "not included in our underwriting" — [Utility Dive, Aug. 6, 2026](https://www.utilitydive.com/news/nrg-nears-12-gw-hyperscaler-deal-amid-texas-data-center-pause/827212/)
- **Gas asset prices (per PJM's monitor; deal dates are announced then closed).** Constellation-Calpine $26.6B, 27 GW, $985/kW, closed Jan. 7, 2026; NRG-LS Power $923/kW; Talen-Caithness $1,190/kW; Talen-ECP $1,327/kW, closed June 15, 2026; Vistra-Cogentrix $727/kW; LS Power-Constellation divestiture $1,142/kW; Blackstone-Hill Top $1,613/kW — [generation, sibling note](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf). A new build at about $2,670/kW is more than twice most of these

#### Brookfield (latest published: Q2 2026; Q3 is not out)
- BAM: over $1T of assets, record $77B Q2 fundraising, $163B in 12 months, fee-bearing capital $672B, and a first close in its AI infrastructure strategy that brings commitments to $5B — [BAM Q2, 2026](https://bam.brookfield.com/press-releases/brookfield-asset-management-announces-record-second-quarter-results)
- Brookfield Renewable: 12-month FFO $1.444B; PPAs for about 2,600 MW in Q2; about 3,100 MW delivered in H1, targeting about 10,000 MW a year by 2027; about $12B of financings in the quarter; and programmatic asset recycling, including about 2,100 MW sold to its Northview Energy platform — [BEP Q2, 2026](https://bep.brookfield.com/sites/brookfield-bep-v2/files/Brookfield-BEP-IR-V2/2026/Q2/q2-2026-press-release-7-30-26.pdf)
- **Aypa (announced July 22, 2026).** Brookfield agreed to buy North America's largest standalone battery platform from Blackstone Energy Transition Partners for about $7B enterprise value and $3B equity value. About 6.5 GW is operating, under construction or contracted; there is a pipeline above 20 GW; the operating and construction book is 95% contracted, with 17 years of average remaining life — [Brookfield](https://bep.brookfield.com/press-releases/bep/brookfield-acquire-aypa-power-leading-north-american-battery-storage-platform). Brookfield Renewable's own share is about $420M — [BEP Q2](https://bep.brookfield.com/sites/brookfield-bep-v2/files/Brookfield-BEP-IR-V2/2026/Q2/q2-2026-press-release-7-30-26.pdf)
- Westinghouse: DOE committed $17.5B of loan facilities for long-lead equipment for up to 10 AP1000s — [BEP Q2](https://bep.brookfield.com/sites/brookfield-bep-v2/files/Brookfield-BEP-IR-V2/2026/Q2/q2-2026-press-release-7-30-26.pdf)

#### Blackstone (blackstone.com unreadable; sources are counterparties and press)
- **TXNM take-private.** Announced May 19, 2025 and still pending at last check. On July 2, 2026 New Mexico's PRC declared a $400M stock sale to a Blackstone affiliate "void and of no effect" for lacking prior approval. TXNM repaid it with a 30-month Wells Fargo term loan, canceled about 8M shares, and said credit metrics could fall 80-100 bp. The state DOJ wants PNM ready to book a regulatory liability so customers do not bear the cost — [Utility Dive, Sept. 14, 2026](https://www.utilitydive.com/news/blackstone-txnm-deal-faces-fresh-questions-from-new-mexico-doj/830292/). Enterprise value was about $11.5B — [regulation-institutions, sibling note](https://en.wikipedia.org/wiki/TXNM_Energy)
- **Invitium (51% PPL, 49% Blackstone, implied).** Pennsylvania sites for up to 14 GW, reservations for more than 5 GW of combined-cycle turbines, about 5 GW accepted in PJM's queue, up to $15B through 2032, meaningful earnings not before about 2031 — [Utility Dive, Aug. 10, 2026](https://www.utilitydive.com/news/ppl-blackstone-joint-venture-secures-5-gw-of-gas-turbines-for-data-centers/827408/)
- Hill Top: $1.0B for 620 MW, pending at the monitor's cut-off — [generation, sibling note](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf). A panelist said Blackstone took public a yieldco housing data centers [panelist] — [NRF, Sept. 2, 2026](https://www.projectfinance.law/publications/ma-current-market-conditions)

#### KKR, BlackRock/GIP and peers
- KKR lists $119B of infrastructure assets — [KKR](https://www.kkr.com/). Its October 2026 credit letter says AI infrastructure capex through 2030 is about $7.6-8T; public IG markets could provide about $1.7T of further hyperscaler capacity; AI-linked debt is about $600B, or 6.3% of US IG; and the question is whether capital is "in the right form" — [KKR, Oct. 2026](https://www.kkr.com/insights/in-brief-let-there-be-compute)
- **NVIDIA MOUs (Aug. 10, 2026).** With Apollo, BlackRock, Blackstone, Brookfield, Goldman Sachs and KKR, to mobilize over $500B of third-party capital for compute financing platforms. These are memorandums of understanding, and they finance chips rather than power — [Brookfield-hosted release](https://bam.brookfield.com/press-releases/nvidia-partners-apollo-blackrock-blackstone-brookfield-goldman-sachs-and-kkr)
- **AES take-private.** GIP (BlackRock) and EQT Infrastructure VI, with CalPERS and QIA, at $15.00 a share in cash; about $10.7B equity and $33.4B enterprise value. Stockholders approved on June 26, 2026, and close is expected in late 2026 or early 2027, subject to regulators — [AES](https://www.aes.com/newsroom/aes-stockholders-approve-acquisition-global-infrastructure-partners-and-eqt-led-consortium). AES also markets "powered land solutions" — [AES](https://www.aes.com/investors)
- Google paid $4.75B for Intersect Power in late December 2025 — [NRF, Jan. 2026](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook). EnCap prefers powered-land developers to data centers. Lotus keeps to the power side to avoid digital overbuild risk and has signed a multi-billion-dollar gas contract with a hyperscaler [panelists] — [NRF, Sept. 2, 2026](https://www.projectfinance.law/publications/ma-current-market-conditions)
- Infrastructure funds grew from about $5B to $1.8T of assets over the past few decades. Now "we are not seeing any exits," and extensions, secondaries and continuation vehicles are the response. IRR-driven buyers have replaced book-earnings and cash-yield buyers who used to pay outlier bids [panelists] — [NRF, Sept. 2, 2026](https://www.projectfinance.law/publications/ma-current-market-conditions)

#### Lenders and tax capital
- More than 100 active infrastructure lenders; lenders are "short paper" even at record volume [panelist] — [NRF, Jan. 29, 2026](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook)
- Size gates: JPMorgan's minimum tax equity ticket is $200-300M; Rabobank finds a final hold below $75M hard to justify. Median construction debt rose 18% to $426M — [NRF, June 9, 2026](https://www.projectfinance.law/publications/renewables-financing-update); [Crux, Oct. 2026](https://www.crux.com/blog/clean-energy-financing-in-2026). Rabobank's Hutton calls this "a flight to bigger investors and scale rather than a flight to quality" — [NRF, June 9, 2026](https://www.projectfinance.law/publications/renewables-financing-update)
- Banks run sector buckets, and some are near data center limits. The practical squeeze so far is people: desks choose the deals that pay most for their time [panelists] — [NRF, June 9, 2026](https://www.projectfinance.law/publications/renewables-financing-update)
- Private credit moved fast: almost all of Crux's 2025 debt transactions reaching term sheet were with non-bank lenders — [Crux, Jan. 30, 2026](https://www.crux.com/blog/navigating-debt-capital-markets-in-2026-a-roundtable-with-cruxs-lending-experts)
- Tax buyers: financials and energy lead; buyers reported effective tax rates about three points below comparable non-buyers in 2025, roughly $11-12M a year on a $100M federal tax bill — [Crux](https://www.cruxclimate.com/blog/cruxs-2025-market-intelligence-report-what-tax-credit-buyers-need-to-know). Yearly corporate liability across the buyer universe is about $280B, with absorption near $45-60B — [Crux, Aug. 2026](https://www.crux.com/blog/tax-credit-investors-need-to-know-in-h2-2026)

#### Incentives worth keeping in mind
- Hyperscalers run a "no-regrets" approach; one developer says some will pay almost 30% more than utilities' industrial customers can afford [panelist] — [NRF, July 31, 2026](https://www.projectfinance.law/publications/data-center-blowback)
- "They are putting 10 times the capital inside those data center shells that we are putting into the power outside" [panelist] — [NRF, July 31, 2026](https://www.projectfinance.law/publications/data-center-blowback)
- Regulators fear stranded 30- to 60-year assets for single-site loads; the CPUC's Interim Rule 30 lets large loads prepay PG&E with no guarantee of refund [panelist] — [NRF, July 31, 2026](https://www.projectfinance.law/publications/data-center-blowback)

### Inferences
- Blackstone selling Aypa to Brookfield shows the exit problem resolving among peers: a contracted platform clears, at $7B enterprise value, because it behaves like infrastructure. Uncontracted development value clears slowly or not at all.
- Reported headlines overstate economic exposure. Aypa is $7B enterprise, $3B equity, $420M to the listed vehicle. AES is $33.4B enterprise, $10.7B equity.
- NextEra's $48B hedge book at about 4% is a moat. A smaller developer pricing a PPA in 2026 carries the rate risk between signing and close; NextEra largely does not. With long yields up sharply, that widens the gap.
- Private capital buying regulated utilities runs into state regulators who treat holding-company leverage as a ratepayer issue. The TXNM order shows that a structuring step at the fund level can be undone by a state commission.
- Hyperscalers buying developers (Google-Intersect) and hiring power staff may compress third-party developer margins over time, though Cumberland welcomed having counterparties "who understand electricity."

### Gaps
- Blackstone's and KKR's own Q3 2026 disclosures were unreachable. KKR's reported $50B partnership with ECP, its AEP transmission stake, and Brookfield's frameworks with Microsoft and Google could not be read this session (Utility Dive 429; slugs seen only), so no terms are stated here.
- Talen-Amazon (Susquehanna) and Microsoft-Crane contract terms were not read. Crane's restart budget ($1.6B) and $1B DOE loan are in [generation, sibling note](https://www.canarymedia.com/articles/nuclear/constellation-google-nuclear-uprates).
- ALLETE (CPP and GIP) and the terms of its Minnesota approval were not read.
- Whether the Hill Top and Cogentrix deals have closed is unconfirmed; Vistra filed material-agreement 8-Ks on Sept. 24 and Oct. 5, 2026, but I could not read them.
- The Blackstone data center "yieldco" rests on one panelist's remark; details are unconfirmed.
- The AES enterprise value here ($33.4B, company release) differs from the sibling note's $33.7B (Wikipedia citing FT). Use the company figure.

## What changed between 2024 and November 2026? Report the latest figures, rulings, auction results, prices and policy status with exact dates.

### Takeaway
Four shifts define the period. Wind and solar credits got an end date, and developers responded by safe-harboring 170+ GW. Long-term interest rates rose instead of falling, with the Fed hiking in September 2026 against January's consensus for cuts. Data centers changed the marginal buyer from a corporate seeking RECs to a hyperscaler seeking capacity. Trade policy became a recurring capex shock, with a 15% tariff plus minimum import prices due Dec. 4, 2026. Lenders have kept spreads flat throughout, so the repricing has come through equity returns, PPA prices and diligence.

### Cited Findings

#### Current status (as of Nov. 1, 2026)

**Rates**
| Date | SOFR | 3-mo | 2-yr | 10-yr | 20-yr | 30-yr |
|---|---|---|---|---|---|---|
| July 31, 2024 | n/a | 5.41 | 4.29 | 4.09 | 4.44 | 4.35 |
| Sept. 30, 2025 | n/a | 4.02 | 3.60 | 4.16 | 4.71 | 4.73 |
| Jan. 30, 2026 | n/a | 3.67 | 3.52 | 4.26 | 4.82 | 4.87 |
| June 30, 2026 | 3.63 (June 2) | 3.87 | 4.14 | 4.44 | 4.93 | 4.91 |
| Oct. 1, 2026 | n/a | 4.17 | 4.78 | 5.24 | 5.64 | 5.61 |
| **Oct. 30, 2026** | **3.94 (Oct. 29)** | 4.16 | 4.56 | **4.94** | **5.34** | 5.31 |

Treasury par yields, percent — [Treasury, Oct. 2026](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value_month=202610) and the same page for 2024-2026 months. SOFR — [NY Fed](https://markets.newyorkfed.org/api/rates/secured/sofr/last/3.json); June figure per [NRF](https://www.projectfinance.law/publications/renewables-financing-update).
- The Fed **raised** 25 bp on Sept. 17, 2026 to 3.75-4.00% — [Federal Reserve](https://www.federalreserve.gov/monetarypolicy/openmarket.htm). It held on Oct. 28 by 10-2, with Cook and Hammack preferring another hike: "Inflation remains elevated" — [FOMC statement](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261028a.htm)
- January's consensus was the opposite: rates would fall after a new chair took office in May, and the 20-year swap would settle at 4% — [NRF, Jan. 29, 2026](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook). US Bank's Keller said in October that keeping capex balanced is "a little more challenging with rates going higher as quickly as they have" — [Utility Dive, Oct. 5, 2026](https://www.utilitydive.com/news/rising-interest-rates-utility-financing-us-bank/832131/)
- The Iran war raised day-to-day rate volatility, and more developers use deal-contingent hedges and swaptions — [NRF, June 9, 2026](https://www.projectfinance.law/publications/renewables-financing-update)

**PPA prices (LevelTen, offers)**
| Quarter | Solar change | Wind change | Note |
|---|---|---|---|
| Q4 2025 | +3.2% | −1% | +9% for the year on both, about |
| Q1 2026 | +4.6% | about +8% | Solar +13% y/y; wind about +24% y/y |
| Q2 2026 | −4.8% | +5.5% | First solar fall in two years; −1.8% excluding CAISO; wind +17.5% y/y |
| Q3 2026 | +4.9% | −0.1% | Solar +6% y/y, +12.7% since Q3 2024; wind +13.8% y/y, +27.5% |

Sources — [Q4](https://www.leveltenenergy.com/post/levelten-q4-2025-north-american-ppa-price-index-solar-prices-rise-while-wind-experiences-a-slight-decline), [Q1](https://www.leveltenenergy.com/post/levelten-north-american-ppa-price-index-q1-2026), [Q2](https://www.leveltenenergy.com/post/levelten-north-american-ppa-price-index-q2-2026), [Q3](https://www.leveltenenergy.com/post/levelten-north-american-ppa-price-index-q3-2026), [Utility Dive, Oct. 21, 2026](https://www.utilitydive.com/news/tariffs-solar-wind-ppa-prices-levelten/833598/)
- **Latest (Oct. 20, 2026):** Core-Markets P25 solar $64.23/MWh, wind $68.27/MWh. The Section 232 tariffs were Q3's main driver; imported module prices are pushed up more than 40% — [LevelTen Q3](https://www.leveltenenergy.com/post/levelten-north-american-ppa-price-index-q3-2026). LevelTen's Sarah Wolf says the tariffs could add $3-$7/MWh and more than half of solar modules have repriced — [Utility Dive](https://www.utilitydive.com/news/tariffs-solar-wind-ppa-prices-levelten/833598/)
- Utility Dive describes $64.23 as the average after a 4.9% rise. LevelTen's text ties the 4.9% to the Continental Index and calls $64.23 a new metric — [LevelTen Q3](https://www.leveltenenergy.com/post/levelten-north-american-ppa-price-index-q3-2026). Follow LevelTen.
- LBNL: PPAs have typically run $25-35/MWh in CAISO and the non-ISO West and $45-80 elsewhere since 2022 — [generation, sibling note](https://emp.lbl.gov/sites/default/files/2026-10/Utility%20Scale%20Solar%202026%20Edition%20Slides.pdf)
- Early no-credit data: some developers show +40-50%; ERCOT data suggests +120%, or +$66.21/MWh — [LevelTen, June 19, 2026](https://www.leveltenenergy.com/post/beyond-the-cliff-preparing-your-ppa-strategy-before-the-tax-credit-window-closes)

**Corporate demand**
- US corporate clean deals hit a record 29.5 GW in 2025 (BNEF), with unique buyers down 51% to 33. Meta, Amazon, Google and Microsoft were 49% of activity (the article does not make clear whether that share is US or global); Meta and Amazon took 20.4 GW including 4.7 GW of nuclear — [Utility Dive, Feb. 19, 2026](https://www.utilitydive.com/news/corporate-clean-energy-procurement-ppa-meta-amazon-google/812591/). CEBA's count is 27.3 GW, with unique buyers down 40%, and more than 13 GW so far in 2026 by late spring — [LevelTen, May 27, 2026](https://www.leveltenenergy.com/post/five-takeaways-from-ceba-summit-2026); [LevelTen, June 19, 2026](https://www.leveltenenergy.com/post/beyond-the-cliff-preparing-your-ppa-strategy-before-the-tax-credit-window-closes)

**Tax credit market (Crux, H1 2026; dataset $85B)**
- Q2 2026 was the largest quarter on record at $14.9B. Full-year transfers track $47.5-49.0B (+13-18%), and total monetization approaches $70B (+11% from $63B) — [Crux, Aug. 21, 2026](https://www.crux.com/blog/tax-credit-investors-need-to-know-in-h2-2026)
- 2026 average prices: $0.913 ITC, $0.930 PTC, against typical ranges of $0.920-0.925 and $0.940-0.950 — [Crux, Aug. 20, 2026](https://www.crux.com/blog/2026-mid-year-market-intelligence-report-5-takeaways-for-clean-energy-developers). Crux says the Q2 fall reflects a broader mix of smaller, lower-quality deals rather than weak demand — [Crux, July 28, 2026](https://www.crux.com/blog/market-update-what-happened-in-the-2q2026-tax-credit-market)
- PFE exposure is now the top pricing driver: premiums of $0.015 for non-PFE ITCs and $0.020 for PTCs. About $4B, or about 20% of the market, closed with PFE exposure in H1, with at least 25% expected in H2. Investment-grade premium compressed from $0.030 to about $0.015 — [Crux, Aug. 18, 2026](https://www.crux.com/blog/takeaways-from-clean-energy-finance-h12026); [Crux, Aug. 20, 2026](https://www.crux.com/blog/2026-mid-year-market-intelligence-report-5-takeaways-for-clean-energy-developers)
- Terms moved to buyers: no-fault indemnities in 94% of deals; change-in-law clauses in 55%, up from 12% in H1 2024; among capped deals, 71% cap above 100% of price — [Crux, Aug. 21, 2026](https://www.crux.com/blog/tax-credit-investors-need-to-know-in-h2-2026)
- Mix: solar 30% (from 35%), wind 7.5% (from 23%), solar-plus-storage 12% (from 5%), standalone storage 7% (from 5%), §45Z $1.7B in H1 against $1.1B in all of 2025 — [same](https://www.crux.com/blog/tax-credit-investors-need-to-know-in-h2-2026)
- Tech-neutral appetite: 27% of investors actively consider §45Y/§48E projects, up from 10% in 2025; about 70% remain selective — [Crux, Sept. 3, 2026](https://www.crux.com/blog/feoc-pfe-state-of-play-2q-2026). Fewer than 24% of lenders would bridge §45X credits, and under 15% §45Z — [Crux, July 28, 2026](https://www.crux.com/blog/market-update-what-happened-in-the-2q2026-tax-credit-market)

**Debt**
- 2025 North American project finance about $260B across about 500 deals, up 41% by dollars (Refinitiv, via Apollo's Cho); global above $500B — [NRF, Jan. 29, 2026](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook)
- Clean energy greenfield debt: $59B in H1 2026, +12% on H2 2025; construction about $41B, bridge about $12B (fastest growing), pre-NTP about $6B; full year pacing to $143B, +19% — [Crux, Oct. 6, 2026](https://www.crux.com/blog/clean-energy-financing-in-2026). Power was 82% of construction lending, with solar and storage 69% of that — [same](https://www.crux.com/blog/clean-energy-financing-in-2026)
- Clean energy capex: $74B in H1, pacing to $180B against a record $155B in 2025 — [Crux, Aug. 20, 2026](https://www.crux.com/blog/2026-mid-year-market-intelligence-report-5-takeaways-for-clean-energy-developers)

**Returns and valuation**
- New-build solar about 11-12% levered after-tax; largely contracted assets about 7-8% — Nomura's Kumar [panelist], [NRF, Sept. 2, 2026](https://www.projectfinance.law/publications/ma-current-market-conditions). "Five years ago, developers were chasing single-digit returns" (Cypress Creek) [panelist] — [NRF, Aug. 21, 2026](https://www.projectfinance.law/publications/a-market-in-motion)
- Lazard v19 (July 13, 2026): unsubsidized utility solar $40-98, onshore wind $37-99, gas CC $51-129, gas peaker $144-276, nuclear $175-255; 60% debt at 8%, 40% equity at 12%, 7.7% WACC — [Lazard](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf). Lazard says the 2026 new-build gas LCOE is a 15-year high — [Utility Dive, July 2026](https://www.utilitydive.com/news/renewables-remain-cheapest-lcoe-rising-lazard/825443/)
- Capacity once contracted at $5-$7/kW-month (the transcript prints "KWh month") has "tripled or quadrupled in most markets," and renewable prices have doubled since 2020 [panelist] — [NRF, July 31, 2026](https://www.projectfinance.law/publications/data-center-blowback)
- As of mid-June, IPP shares were near 52-week lows; Vistra was cited at $140-$150 against about $220 [panelist] — [NRF, Sept. 2, 2026](https://www.projectfinance.law/publications/ma-current-market-conditions)

**Policy status**
- **Wind and solar:** must have begun construction by July 4, 2026 or be in service by Dec. 31, 2027; safe-harbored projects must generally be in service by end-2030 — [LevelTen, June 19, 2026](https://www.leveltenenergy.com/post/beyond-the-cliff-preparing-your-ppa-strategy-before-the-tax-credit-window-closes). Crux estimates over 170 GW safe-harbored; panelists heard 100-250 GW — [Crux, Aug. 20, 2026](https://www.crux.com/blog/2026-mid-year-market-intelligence-report-5-takeaways-for-clean-energy-developers); [NRF, Aug. 21, 2026](https://www.projectfinance.law/publications/a-market-in-motion)
- **Storage and other technologies:** storage, geothermal, biomass, hydro and similar have until end-2033 to start at the full rate, with phase-down for 2034-35 starts — [NRF, July 7, 2025](https://www.projectfinance.law/publications/effects-of-one-big-beautiful-bill-on-projects)
- **Construction-start test:** the D.C. district court vacated Notice 2025-42 on June 6, 2026 (*Oregon Environmental Council v. IRS*, Judge Kollar-Kotelly), restoring the 5% safe harbor. The court found inadequate reasoning, unjustified technology discrimination, and failure to consider alternatives and reliance — [Crux, June 7, 2026](https://www.crux.com/blog/rapid-response-implications-of-beginning-of-construction-ruling-for-wind-and-large-scale-solar); [Utility Dive, June 9, 2026](https://www.utilitydive.com/news/judge-restores-5-safe-harbor-rule-for-wind-and-solar/822313/). NRF expected an appeal and said the ruling mainly gives a fallback when defending physical work on audit — [NRF, June 7, 2026](https://www.projectfinance.law/publications/us-court-rejects-treasury-tightening-of-construction-start-rules). Foley called relying on it inadvisable — [Utility Dive](https://www.utilitydive.com/news/judge-restores-5-safe-harbor-rule-for-wind-and-solar/822313/)
- **FEOC/PFE:** in force since Jan. 1, 2026, for tech-neutral credits. Three tests: ownership, effective control, material assistance — [Crux, Sept. 3, 2026](https://www.crux.com/blog/feoc-pfe-state-of-play-2q-2026). Notice 2026-15 (Feb. 12, 2026) covers only material assistance. Proposed regulations are not expected until year-end at the earliest, and insurers generally do not cover the risk — [Reunion, June 10, 2026](https://www.reunioninfra.com/insights/q2-2026-webinar-policy-and-clean-energy-landscape). The ratio starts at 40% for power and 55% for storage for 2026 starts, rising to 60% and 75% after 2029. Tests include 25% single-owner, 40% aggregate and 15% debt thresholds. The IRS has six rather than three years to challenge material assistance calculations — [NRF, July 8, 2025](https://www.projectfinance.law/publications/working-through-the-feoc-maze)
- **Basis:** *Alta Wind I Owner Lessor C v. United States*, decided Wednesday before NRF's July 10, 2026 note, after 13 years. The court preferred replacement cost, allowed 15-20% developer profit on these facts, and accepted turn-key value, and NRF expects limited practical effect — [NRF, July 10, 2026](https://www.projectfinance.law/publications/tax-basis-issues-alta-wind-round-three). Crux dates the ruling to June — [Crux](https://www.crux.com/blog/tax-credit-investors-need-to-know-in-h2-2026). I follow NRF, which covered it in detail.
- **Solar trade:** the Aug. 6, 2026 proclamation set minimum import prices and a 15% tariff, effective Dec. 4 — [NRF, Aug. 6, 2026](https://www.projectfinance.law/publications/polysilicon-tariffs). Commerce moved on Sept. 22 to head off import surges — [NRF, Sept. 23, 2026](https://www.projectfinance.law/publications/solar-stockpiling). rPlus says modules would cost 8 cents a watt absent tariffs, against 30 cents paid [panelist] — [NRF, Aug. 20, 2026](https://www.projectfinance.law/publications/construction-challenges)
- **Equipment ban:** the Aug. 26, 2026 emergency order covers foreign-produced grid equipment tied to 24 countries. It applies to transactions initiated after that date, once DOE finds a risk; rules are due within 120 days, by Dec. 24. DOE can require isolation or removal of installed equipment — [NRF, Aug. 26, 2026](https://www.projectfinance.law/publications/trump-bans-more-power-equipment). NRF tags the order EO 14420, while the storage-flexibility sibling note cites EO 14421 at 91 FR 55995, so confirm the number before quoting it. The FCC separately barred some foreign inverters on July 28 and updated that on Aug. 20 — [NRF, Aug. 20, 2026](https://www.projectfinance.law/publications/updated-foreign-inverter-ban)
- **Wind permitting:** LevelTen says the FAA and DoD remain unwilling to issue no-hazard determinations and mitigation agreements, so buyers are looking at operating wind — [LevelTen Q3](https://www.leveltenenergy.com/post/levelten-north-american-ppa-price-index-q3-2026). Pattern says some determinations still arrive; Scout says 2,500 MW is on hold; the industry has sued [panelists] — [NRF, Aug. 21, 2026](https://www.projectfinance.law/publications/a-market-in-motion); [NRF, Aug. 20, 2026](https://www.projectfinance.law/publications/construction-challenges)
- **Scope 2:** SBTi V2.0 was finalized in June 2026 without an hourly mandate but requires deliverability regions. Long-term contracts signed before Feb. 1, 2027 keep legacy treatment. It takes full effect Feb. 1, 2028. Companies over 10 GWh must report hourly use from 2030 — [LevelTen, Sept. 29, 2026](https://www.leveltenenergy.com/post/sbtis-scope-2-clock-runs-out-february-2027). GHG Protocol revisions remain pending — [LevelTen Q3](https://www.leveltenenergy.com/post/levelten-north-american-ppa-price-index-q3-2026)

**Deals pending**
- NextEra-Dominion: shareholders approved; regulatory approvals pending — [NextEra Q3 release](https://www.investor.nexteraenergy.com/~/media/Files/N/NEE-IR/reports-and-fillings/quarterly-earnings/2026/Q3%202026/2026-1021%20NEEQ32026News%20Release%20vFinal.pdf)
- AES-GIP/EQT: approved by holders; close late 2026 or early 2027 — [AES](https://www.aes.com/newsroom/aes-stockholders-approve-acquisition-global-infrastructure-partners-and-eqt-led-consortium)
- TXNM-Blackstone: pending as of Sept. 14, 2026 — [Utility Dive](https://www.utilitydive.com/news/blackstone-txnm-deal-faces-fresh-questions-from-new-mexico-doj/830292/)
- Brookfield-Aypa: agreed July 22, 2026 — [Brookfield](https://bep.brookfield.com/press-releases/bep/brookfield-acquire-aypa-power-leading-north-american-battery-storage-platform)
- NRG hyperscaler deal: "aligned on principal commercial terms," not final at Aug. 4 — [Utility Dive](https://www.utilitydive.com/news/nrg-nears-12-gw-hyperscaler-deal-amid-texas-data-center-pause/827212/)

#### History (2024 to mid-2026)
- **Apr. 25, 2024:** final tax credit sale regulations, largely as proposed — [NRF](https://www.projectfinance.law/publications/final-tax-credit-sale-guidance)
- **2024:** transfers about $32B, per Crux's series. Crux calls $32B to $42B a 48% increase, but that arithmetic gives about +31%, so one of the three figures is on a different basis — [Crux](https://www.cruxclimate.com/blog/cruxs-2025-market-intelligence-report-what-tax-credit-buyers-need-to-know). Developers already reported delaying PPAs and posting millions of dollars in security, and main transformers ordered 18-24 months ahead — [NRF, Feb. 2024](https://www.projectfinance.law/publications/current-market-conditions)
- **July 4, 2025:** OBBBA signed — [NRF](https://www.projectfinance.law/publications/effects-of-one-big-beautiful-bill-on-projects). It cut corporate tax liabilities an estimated 20-30%, so buyers paused; investment-grade ITCs fell from $0.940 to $0.931 and PTCs from $0.950 to $0.940 between H1 and H2 2025 — [Crux](https://www.cruxclimate.com/blog/cruxs-2025-market-intelligence-report-what-tax-credit-buyers-need-to-know)
- **Aug. 15, 2025:** Notice 2025-42 removed the 5% test for wind and solar over 1.5 MW — [NRF](https://www.projectfinance.law/publications/new-construction-start-rules-for-wind-and-solar)
- **2025 full year:** transfers $42B; total monetization $63B — [Crux](https://www.crux.com/blog/tax-credit-investors-need-to-know-in-h2-2026). JPMorgan counted $35B in solar, wind and storage and $10-15B elsewhere, for $45-50B, about +10%; by capacity 7 GW of wind and 63 GW of solar and storage — [NRF, Jan. 29, 2026](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook). Data center financing was about $30B in 2024 and expected to double in 2025 — [NRF, June 2025](https://www.projectfinance.law/publications/data-center-financing-structures)
- **Jan. 7, 2026:** Constellation closed Calpine; **Jan. 30:** NRG closed LS Power — [generation, sibling note](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf)
- **Feb. 20, 2026:** the Supreme Court struck IEEPA tariffs; refunds had reached $20.6B of about $166B by May 22. **May 7:** a lower court struck the 10% tariffs, which stayed in force during appeal. India and Indonesia panel duties reached as high as 234%, retroactive to Nov. 28, 2025 — [NRF, June 9, 2026](https://www.projectfinance.law/publications/renewables-financing-update)
- **PJM capacity (latest):** 2028/29 cleared at the $325/MW-day cap and short of target by 6,831 MW — [capacity-adequacy, sibling note](https://www.monitoringanalytics.com/reports/Reports/2026/IMM_Analysis_of_the_20282029_RPM_Base_Residual_Auction_Part_A_20261030.pdf). On Oct. 9, 2026, FERC rejected PJM's interim large-load service and bring-your-own-capacity rules — [Utility Dive, sibling note](https://www.utilitydive.com/news/ferc-pjm-large-load-interconnection-iras-byonc/832716/)

### Inferences
- **Implied term rate (my derivation).** Waters put the 20-year swap at 4.10% at year-end and 4.25% in mid-January, when 20-year Treasuries were around 4.8%, so swaps ran about 55-70 bp under Treasuries. At 5.34% on Oct. 30, that implies a swap near 4.65-4.80%, and with a 162.5-187.5 bp spread, an all-in term rate of about 6.3-6.7%. I used 6.45%. No observed October swap rate is available here, so treat this as an estimate.
- The largest forecast miss in the sector this year was on rates. The market planned for a lower long end, and the 20-year Treasury instead rose about 50 bp from end-January, peaking about 80 bp higher on Oct. 1. In example B, 100 bp is about $2.6/MWh on solar, comparable to a tariff shock.
- Spreads staying flat through tariffs, FEOC and data center crowding suggests banks are rationing by quantity, staff time and sponsor quality rather than by price. Watch hold sizes and diligence, not spreads.
- Safe-harbored supply is a depleting inventory. As it runs down, offers should split into credit-eligible and no-credit price tiers, with the premium visible in 2027 signings, consistent with Smith's timeline.
- The buyer base has concentrated, so the corporate PPA "record" and the index softness in Q2 are compatible. A few large buyers set volume, while marginal C&I buyers set the price of the remaining offers.

### Gaps
- Whether Treasury appealed the June 6 ruling, reissued a notice, or changed continuity rules after vacatur is unconfirmed. Continuity terms in the vacated notice may need re-reading.
- Whether the IRS issued PFE ownership or effective-control proposals after late September is unconfirmed; I found none.
- A search summary gave a $61.40/MWh Q2 2026 market average. I could not confirm that figure in LevelTen's own post, and it is not comparable with the new Core-Markets metric.
- No Q3 2026 results were available for Brookfield, BAM, Vistra, Constellation, NRG or Talen. TXNM's Oct. 30 10-Q and AES's Oct. 19 and Oct. 28 8-Ks exist but could not be read, so the current status of both deals could be later than stated.
- Crux's report states hybrids at $28.8B as both an H1 figure ("dominated deal volume at $28.8 billion in H1 2026") and a 2026 estimate. The second reading fits $46.3B better. Treat it as a full-year estimate until confirmed.
- ACP and SEIA Q3 2026 market data were not obtained.

## What are the live disagreements, and what is the strongest evidence on each side?

### Takeaway
The deepest disputes are about what happens when the subsidy and the AI capex assumption each meet reality. Most other disputes (FEOC, gas versus storage, hourly matching) turn on who is left holding residual risk once contracts end or rules firm up.

### Cited Findings

#### 1. How far must PPA prices rise without tax credits?
- **Substantially:** Rabobank research says 30-50% or more. Camelot has a 200-MW solar case moving from $40-45 to the mid-to-high $60s, about +50%. Cypress Creek has $60 in MISO going to $85-90. LevelTen's early ERCOT data suggests +120% — [NRF, Aug. 21, 2026](https://www.projectfinance.law/publications/a-market-in-motion); [Utility Dive, July 2, 2026](https://www.utilitydive.com/news/rising-ppa-prices-anticipated-as-clean-energy-tax-credits-phase-out/824386/); [LevelTen](https://www.leveltenenergy.com/post/beyond-the-cliff-preparing-your-ppa-strategy-before-the-tax-credit-window-closes)
- **Less than that:** Pattern's Armistead says "not that much," arguing that removing tax structuring lowers costs and that WACC is "overstated by more than 150 basis points." He says prices are already high enough, and that interconnection and grid upgrades are the real cost — [NRF, Aug. 21, 2026](https://www.projectfinance.law/publications/a-market-in-motion)

#### 2. Is the credit phase-down good for the industry?
- **Yes:** all five CEOs and bankers on one panel agreed it would force discipline. Armistead: "I can't put enough exclamation points on agree" — [NRF, Aug. 21, 2026](https://www.projectfinance.law/publications/a-market-in-motion)
- **Caution:** Smith sees an affordability case for credits, and Flanagan warns that capex inflation may reset power above $100/MWh, which ratepayers have not absorbed — [NRF, Aug. 21, 2026](https://www.projectfinance.law/publications/a-market-in-motion). Crux frames it as a shift "from the taxpayer to the ratepayer" — [Utility Dive, July 2, 2026](https://www.utilitydive.com/news/rising-ppa-prices-anticipated-as-clean-energy-tax-credits-phase-out/824386/)

#### 3. Is AI load real enough to underwrite?
- **For:** hyperscalers have announced $750B of 2026 capex per one panelist, and Amazon's own figure is about $220B — [NRF, Sept. 2, 2026](https://www.projectfinance.law/publications/ma-current-market-conditions); [demand-load-growth, sibling note](https://www.sec.gov/Archives/edgar/data/1018724/000101872426000038/amzn-20260930xex991.htm). Only six hands went up when a conference was asked whether data center growth would slow — [NRF, July 31, 2026](https://www.projectfinance.law/publications/data-center-blowback)
- **Against:** nearly 40% of data center projects this year are expected to be canceled or delayed [panelist, unattributed statistic]; cancellations are bigger per unit — [NRF, July 31, 2026](https://www.projectfinance.law/publications/data-center-blowback). KKR warns that capital "in the right form" is a live constraint and that AI-linked debt is already 6.3% of US IG — [KKR, Oct. 2026](https://www.kkr.com/insights/in-brief-let-there-be-compute). CoreWeave-tenant paper sold at SOFR+325-425; Oracle-linked loans went from about SOFR+250 toward +350 with some hung underwritings; the first $38B Oracle-linked loan was hard to place — [NRF, Jan. 2026](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook); [NRF, June 2026](https://www.projectfinance.law/publications/renewables-financing-update). Saxena says who ends up owning these assets long term is unknown — [NRF, Sept. 2, 2026](https://www.projectfinance.law/publications/ma-current-market-conditions)

#### 4. Why are IPP valuations weak when demand is booming?
- **Old metal versus new metal:** new assets do not face the same policy risk as existing ones, per Saxena — [NRF, Sept. 2, 2026](https://www.projectfinance.law/publications/ma-current-market-conditions)
- **Policy on existing plants:** PJM's cap, FERC and state action limit scarcity upside. Jefferies read FERC's Oct. 9 rejection as positive for IPPs because it may mean higher capacity prices for longer — [Utility Dive, sibling note](https://www.utilitydive.com/news/ferc-pjm-large-load-interconnection-iras-byonc/832716/)
- **Soft near-term power:** Vistra said soft 2026 wholesale prices were no surprise, with load connecting in 2027-28 — [Utility Dive, Aug. 10, 2026](https://www.utilitydive.com/news/vistra-texas-data-center-pause-comanche-amazon-earnings/827434/)

#### 5. Can behind-the-meter gas be financed?
- **Yes:** MUFG says almost all its US power MDs have closed a gas deal, often on reciprocating engines or fuel cells, and Apterra treats a full passthrough as rent-equivalent risk. Some 40% of data center projects have behind-the-meter power plans [panelist statistic] — [NRF, June 9, 2026](https://www.projectfinance.law/publications/renewables-financing-update); [NRF, Jan. 2026](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook); [NRF, July 31, 2026](https://www.projectfinance.law/publications/data-center-blowback)
- **Not so fast:** Lotus: "We are talking numbers that a standalone power plant simply cannot provide," referring to 99.9% availability, and "real questions about the viability" — [NRF, Sept. 2, 2026](https://www.projectfinance.law/publications/ma-current-market-conditions). Fluence's CEO says hyperscalers choosing gas for capacity "are not yet well educated about storage" — [NRF, Aug. 26, 2026](https://www.projectfinance.law/publications/battery-gold-rush). Cracked turbines and diesel episodes are reported — [demand-load-growth, sibling note](https://www.latitudemedia.com/news/cracks-ai-race-for-onsite-gas-power/)

#### 6. Are short hyperscaler contracts bankable?
- **No, per sponsors:** "I don't think five years is financeable." GridStor sees the largest hyperscalers as knowing what is financeable — [NRF, Aug. 26, 2026](https://www.projectfinance.law/publications/battery-gold-rush)
- **Maybe, with backing:** Goshe finds a hyperscaler stands behind term sheets for long enough "to get your capital returned." A $100M LC was agreed readily. NRF's moderator worries that collateral covers only one or two years of revenue — [NRF, Aug. 26, 2026](https://www.projectfinance.law/publications/battery-gold-rush)

#### 7. Is merchant financeable at all?
- **Largely no:** see Cho and Waters above — [NRF, Jan. 2026](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook)
- **Equity is taking it anyway:** Kumar says data centers have made the market "long power," helping merchant markets. Bank-financed contracted solar with a $30 PPA and a $90 forecast tail is also merchant risk in another form, per Saxena — [NRF, Sept. 2, 2026](https://www.projectfinance.law/publications/ma-current-market-conditions)

#### 8. FEOC: navigable or a trap?
- **Navigable:** "uncertain but navigable" (Linea). About $4B of exposed deals closed in H1, and an NRF audience poll put FEOC below interconnection, permitting and labor as a concern — [NRF, Aug. 21, 2026](https://www.projectfinance.law/publications/a-market-in-motion); [Crux](https://www.crux.com/blog/feoc-pfe-state-of-play-2q-2026); [NRF, July 31, 2026](https://www.projectfinance.law/publications/data-center-blowback)
- **Trap:** Spearmint says of cell makers, "Each said it is FEOC compliant, but none of them is" (up to 90% of minerals from China) — [NRF, Aug. 26, 2026](https://www.projectfinance.law/publications/battery-gold-rush). JPMorgan will not represent FEOC status for lack of guidance. Rabobank notes open questions on a cooperative's depositors. Armistead's biggest fear is US banks being treated as prohibited entities — [NRF, June 9, 2026](https://www.projectfinance.law/publications/renewables-financing-update); [NRF, Aug. 21, 2026](https://www.projectfinance.law/publications/a-market-in-motion)

#### 9. Who should bear transfer price and basis risk?
- Peeples says tax equity certainty is worth it; Crux says preferred equity is a competitive source for §48E because investors with less ownership are less PFE-exposed — [NRF, June 2026](https://www.projectfinance.law/publications/renewables-financing-update); [Crux, Aug. 18, 2026](https://www.crux.com/blog/takeaways-from-clean-energy-finance-h12026)
- *Alta Wind* left open whether a tax-credit premium is an intangible. The court accepted the circularity argument for cash payments but suggested tax benefits differ — [NRF, July 10, 2026](https://www.projectfinance.law/publications/tax-basis-issues-alta-wind-round-three)

#### 10. Sign the PPA now or later?
- **Later:** Apex's Young: "Signing a PPA first today is not the best move" — [NRF, Aug. 20, 2026](https://www.projectfinance.law/publications/construction-challenges)
- **Now:** LevelTen says buyers should move and "PPAs are often a prerequisite for project financing." Note that LevelTen sells this transaction — [LevelTen Q3](https://www.leveltenenergy.com/post/levelten-north-american-ppa-price-index-q3-2026)

#### 11. Hourly matching
- **For:** CATF's Ricks says annual matching lets claims "outrun" physical reality — [Utility Dive op-ed, Apr. 6, 2026](https://www.utilitydive.com/news/greenhouse-gas-protocol-changes-accounting-methodology/814023/)
- **Against:** hourly matching drew heavy pushback during the Q4 2025 consultation, and SBTi left it out while still narrowing deliverability — [LevelTen, Sept. 29, 2026](https://www.leveltenenergy.com/post/sbtis-scope-2-clock-runs-out-february-2027). BNEF says the proposal is already pushing hybrids — [Utility Dive](https://www.utilitydive.com/news/corporate-clean-energy-procurement-ppa-meta-amazon-google/812591/)

#### 12. Will tariff-driven manufacturing last?
- Every panelist asked said no: "We are seeing a transient build-out" (Flanagan) — [NRF, Aug. 21, 2026](https://www.projectfinance.law/publications/a-market-in-motion)
- Fluence is building a US supply chain "down to the mining of minerals" and takes the other side of GridStor's bet on cell catch-up — [NRF, Aug. 26, 2026](https://www.projectfinance.law/publications/battery-gold-rush)

### Inferences
- My example B gives +48% from a 40% ITC and +32% from a 30% ITC, which sits inside the sourced range. Part of the disagreement above may simply be which credit is assumed. LevelTen's +120% ERCOT data point is likely an outlier from a thin sample, since a credit worth about $20-25/MWh cannot by itself explain +$66/MWh. It may reflect scarcity or risk pricing.
- Debates 3, 5 and 6 are one debate. If AI demand holds, weak contract terms do not matter. If it does not, what matters is who holds term, collateral and residual value, and the sponsors with hyperscaler parents' guarantees are far better protected than speculative powered-land sellers.
- On merchant risk, the two sides may both be right: banks are refusing explicit merchant, while long-dated equity is taking it implicitly through tails that forecasters have raised.
- The FEOC poll result is partly an artifact of timing. Most financings still use legacy credits, so FEOC's real test comes when those run out, and PFE-exposed share should be read as it rises through 25%.

### Gaps
- I found no independent evidence quantifying data center cancellations; the 40% figures are panel statistics of unknown origin.
- Haas, Brattle and RMI views on financing specifically were not found. A keyword filter of their recent feed titles returned nothing on this topic, and I did not read further.
- No transacted no-credit PPA dataset exists publicly yet.
- GHG Protocol timing for a final standard was not confirmed.

## What do newcomers commonly get wrong?

### Takeaway
Most errors come from treating a headline number as the economic number: an ask as a price, an LCOE as a value, an enterprise value as a check size, a Fed move as a project rate, or an announced deal as a closed one.

### Cited Findings
- **"LevelTen is the PPA price."** It reports offers, not signings, and its dollar series changed in Q3 2026 — [LevelTen Q3](https://www.leveltenenergy.com/post/levelten-north-american-ppa-price-index-q3-2026)
- **"A VPPA hedges my power bill."** It settles against a market index, often on a notional quantity, and is structured around floating revenue; it does not deliver power — [NRF, 2017](https://www.projectfinance.law/publications/2017/october/financing-projects-with-virtual-ppas). Hyperscalers now distinguish it from physical supply: "a virtual power purchase agreement on which a data center will not really rely" — [NRF, Sept. 2, 2026](https://www.projectfinance.law/publications/ma-current-market-conditions)
- **"Fixed-volume hedges remove risk."** They can leave a project short at the worst hour — [NRF, 2019](https://www.projectfinance.law/publications/2019/june/covariance-risk-what-it-is-and-how-to-manage-it)
- **"The Fed cut, so project debt got cheaper."** Three 2025 cuts totaling 75 bp left the 20-year swap at 4.10%: "reductions in the federal funds rate are not translating into similar reductions in long-term borrowing rates" — [NRF, Jan. 29, 2026](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook)
- **"Tax credits are gone."** Safe-harbored wind and solar run to 2030, and storage, geothermal and hydro start deadlines run to end-2033 — [NRF, July 2025](https://www.projectfinance.law/publications/effects-of-one-big-beautiful-bill-on-projects)
- **"July 4, 2026 was the end date."** It was a construction-start date; projects missing it still qualify if in service by end-2027 — [LevelTen](https://www.leveltenenergy.com/post/beyond-the-cliff-preparing-your-ppa-strategy-before-the-tax-credit-window-closes). A "bulge" of those projects will need heavier completion diligence — [NRF, Aug. 21, 2026](https://www.projectfinance.law/publications/a-market-in-motion)
- **"The 5% safe harbor is back, so use it."** Foley advised against relying on it, and most developers used physical work anyway because it is cheaper — [Utility Dive](https://www.utilitydive.com/news/judge-restores-5-safe-harbor-rule-for-wind-and-solar/822313/); [NRF](https://www.projectfinance.law/publications/us-court-rejects-treasury-tightening-of-construction-start-rules)
- **"FEOC" and "PFE" are not quite the same thing,** and legacy credits are outside them: projects under construction by end-2024 are exempt — [Crux](https://www.crux.com/blog/feoc-pfe-state-of-play-2q-2026); [NRF, June 2026](https://www.projectfinance.law/publications/renewables-financing-update)
- **"Factory work on anything starts construction."** The transformer must be custom, project-specific and under a binding contract; NRF's "you can feel it when the work is not enough" is about all the guidance on offer, and US Bank and JPMorgan say they set no minimum dollar amount — [NRF, Jan. 2026](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook); [NRF, June 2026](https://www.projectfinance.law/publications/renewables-financing-update)
- **"Tax equity is dead."** Transfers grew, but hybrids dominate tax equity; traditional non-transfer deals were as much as 30% of the market in 2024 and less in 2025 — [NRF, Jan. 2026](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook)
- **"Tax credit prices are falling, so demand is weak."** Crux attributes much of 2026's decline to a wider mix of credits and PFE exposure — [Crux, July 28, 2026](https://www.crux.com/blog/market-update-what-happened-in-the-2q2026-tax-credit-market)
- **"Discount rate equals cost of debt."** Panelists quote levered after-tax equity returns of 7-8% to 11-12%, while Lazard's reference WACC is 7.7%; these are different quantities — [NRF, Sept. 2, 2026](https://www.projectfinance.law/publications/ma-current-market-conditions); [Lazard](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf)
- **"LCOE decides what gets built."** Lazard's LCOE excludes tariffs, interconnection, integration and curtailment, and says it is not a forecasting tool. Firming is separate, and it warns its figures are a snapshot — [Lazard, p.6](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf)
- **"Data center next door equals a deal."** One banker gets daily calls with "We have a brilliant idea. Have you heard of data centers?" Land speculators and real estate people misread power, and a neighbor's unions and rats can spill over [panelists] — [NRF, Sept. 2, 2026](https://www.projectfinance.law/publications/ma-current-market-conditions); [NRF, Aug. 20, 2026](https://www.projectfinance.law/publications/construction-challenges)
- **"Sign a PPA with a data center, then sell the plant."** "It is not just a power purchase agreement. It is an energy services agreement," requiring power electronics capability — [NRF, Sept. 2, 2026](https://www.projectfinance.law/publications/ma-current-market-conditions)
- **"Hyperscalers want every project."** They face "lots of fake projects" with small teams; the best sponsors stick to the top of the credit stack, and data center developers building on speculation face most cancellations [panelists] — [NRF, July 31, 2026](https://www.projectfinance.law/publications/data-center-blowback); [NRF, Aug. 26, 2026](https://www.projectfinance.law/publications/battery-gold-rush)
- **"A pipeline is an asset."** "Bragawatts" have given way to carrying-cost discipline; mid- and early-stage assets trade slowly, and many distributed generation platforms are stranded [panelists] — [NRF, Aug. 20, 2026](https://www.projectfinance.law/publications/construction-challenges); [NRF, Sept. 2, 2026](https://www.projectfinance.law/publications/ma-current-market-conditions). A four-person shop with 15 projects is a way "to lose a banker in 10 minutes" [panelist] — [NRF, June 2026](https://www.projectfinance.law/publications/renewables-financing-update)
- **"Queued is nearly built."** Only 26% of active capacity had a draft or executed agreement at end-2025, and 19% of 2000-2020 projects reached operation — [LBNL, sibling note](https://eta-publications.lbl.gov/sites/default/files/2026-06/queued_up_2026_edition.pdf)
- **"Turbine price is plant price."** See the EPC share above — [generation, sibling note](https://www.latitudemedia.com/news/the-new-landscape-for-gas-turbines/)
- **"A deal announced is a deal done."** NRG's terms are not final, the AES close awaits regulators, and a state voided part of the TXNM structure — [Utility Dive](https://www.utilitydive.com/news/nrg-nears-12-gw-hyperscaler-deal-amid-texas-data-center-pause/827212/); [AES](https://www.aes.com/newsroom/aes-stockholders-approve-acquisition-global-infrastructure-partners-and-eqt-led-consortium); [Utility Dive](https://www.utilitydive.com/news/blackstone-txnm-deal-faces-fresh-questions-from-new-mexico-doj/830292/)
- **"The NVIDIA $500B is power money."** It is MOU-stage compute financing for chips and AI factories — [Brookfield-hosted release](https://bam.brookfield.com/press-releases/nvidia-partners-apollo-blackrock-blackstone-brookfield-goldman-sachs-and-kkr)
- **"Nuclear deals mean new nuclear soon."** Most signed value is existing reactors, uprates and restarts. A JPMorgan banker expects SMRs no earlier than the mid-2030s — [NRF, June 2026](https://www.projectfinance.law/publications/renewables-financing-update). Meta's first Natrium units come no earlier than 2032 — [Utility Dive, Jan. 9, 2026](https://www.utilitydive.com/news/meta-nuclear-deal-oklo-vistra-terrapower-ai-data-centers/809215/)
- **"Lazard's capital structure is the market's."** Lazard's storage case assumes 80% equity for comparability, while Crux reports sponsor equity of 10-20% for battery storage. Reference assumptions are not financing terms — [Lazard](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf); [Crux, Oct. 2026](https://www.crux.com/blog/clean-energy-financing-in-2026)
- **"Tariff exposure can be passed to the EPC."** Suppliers, developers and offtakers are each reluctant, and many suppliers lack the balance sheet. Cypress says the risk gets put "in your returns" and capital cost forecasts — [NRF, June 2026](https://www.projectfinance.law/publications/renewables-financing-update); [NRF, Aug. 2026](https://www.projectfinance.law/publications/a-market-in-motion)

### Inferences
- A good discipline for any headline: ask "offered or signed, gross or net, enterprise or equity, levered or unlevered, before or after credits, announced or closed?" Most errors on this list fail one of those six tests.
- For a newcomer, sequence matters more than any single number. The same project can be worth very different amounts depending on whether its queue costs, EPC, credit eligibility and offtake were locked in the right order.
- The most dangerous current mistake is assuming a hyperscaler's name removes risk. The real questions are term, collateral and parent guarantee.

### Gaps
- These errors come largely from one conference series and the author's reading; no systematic study of newcomer mistakes exists.
- No loss data on tax credit transfers beyond Crux's recapture statistic was found.

## Which leading indicators, data releases and calendar events do practitioners track?

### Takeaway
Track four clocks together: the long end of the rate curve, the credit runway to end-2030, tariff and FEOC rule dates, and the AI capex and credit cycle. The next 90 days are crowded: Treasury's possible PFE proposals, Dec. 4 tariffs, a PJM auction, Dec. 24 DOE rules, and year-end tax-credit closings.

### Cited Findings

#### Dated calendar
| Date | Event | Why it matters | Source |
|---|---|---|---|
| Nov. 4, 2026 | Brookfield Renewable Q3 | PPAs, recycling, Aypa | [BEP](https://bep.brookfield.com/press-releases/bep/brookfield-renewable-host-third-quarter-2026-results-conference-call) |
| Nov. 6, 2026 | BAM Q3 | Fundraising, AI strategy | [BAM](https://bam.brookfield.com/press-releases/brookfield-asset-management-host-third-quarter-2026-results-conference-call) |
| Nov. 2026 | Midterm elections and PJM large load adjustment | Politics of data centers and affordability | [NRF](https://www.projectfinance.law/publications/data-center-blowback); [PJM, sibling note](https://insidelines.pjm.com/pjm-kicks-off-annual-process-of-vetting-large-load-requests/) |
| Dec. 4, 2026 | Polysilicon minimum import prices and 15% tariff | $3-$7/MWh on solar PPAs per LevelTen | [NRF](https://www.projectfinance.law/publications/solar-stockpiling); [Utility Dive](https://www.utilitydive.com/news/tariffs-solar-wind-ppa-prices-levelten/833598/) |
| Dec. 8-9, 2026 | FOMC meeting | Two members dissented for a hike in October | [Federal Reserve](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm) |
| Dec. 15 and 22, 2026 | PJM auction closes; results | Capacity price for 2029/30, cap in force | [capacity-adequacy, sibling note](https://insidelines.pjm.com/ferc-approves-capacity-auction-price-collar-to-next-two-capacity-auctions/) |
| Dec. 2026 | ERCOT audit target | Texas data center pause | [RTO Insider, sibling note](https://www.rtoinsider.com/140296-batch-zero-timing-endangered-by-abbotts-call-for-audit/) |
| Dec. 24, 2026 | DOE rules on foreign grid equipment | Scope, white list, rip-and-replace risk | [NRF](https://www.projectfinance.law/publications/trump-bans-more-power-equipment) |
| "Year-end at the earliest" | PFE proposed regulations | Credit discounts, insurance availability | [Reunion](https://www.reunioninfra.com/insights/q2-2026-webinar-policy-and-clean-energy-landscape) |
| Late 2026 or early 2027 | AES close | Take-private precedent | [AES](https://www.aes.com/newsroom/aes-stockholders-approve-acquisition-global-infrastructure-partners-and-eqt-led-consortium) |
| Jan. 2027 | LevelTen Q4 index (recent releases Jan. 27, Apr. 14, July 21, Oct. 20) | First read after Dec. 4 | [LevelTen](https://www.leveltenenergy.com/post/levelten-north-american-ppa-price-index-q3-2026) |
| Jan. 2027 | NRF cost of capital panel (2026's was published Jan. 29) | Spreads, DSCRs, advance rates | [NRF](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook) |
| Jan. 26-27, 2027 | First 2027 FOMC meeting | Rate path | [Federal Reserve](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm) |
| Feb. 1, 2027 | SBTi legacy procurement cutoff | Corporate PPA rush or lull | [LevelTen](https://www.leveltenenergy.com/post/sbtis-scope-2-clock-runs-out-february-2027) |
| Mar.-May 2027 | PJM backstop window; results May 10; 2030/31 auction opens May 12 with no approved collar | First uncollared price signal | [capacity-adequacy, sibling note](https://insidelines.pjm.com/ferc-approves-capacity-auction-price-collar-to-next-two-capacity-auctions/) |
| Dec. 31, 2027 | Placed-in-service limit for non-safe-harbored wind and solar | "Bulge" completion risk | [LevelTen](https://www.leveltenenergy.com/post/beyond-the-cliff-preparing-your-ppa-strategy-before-the-tax-credit-window-closes) |
| Feb. 1, 2028 | SBTi V2.0 fully in effect | Deliverability | [LevelTen](https://www.leveltenenergy.com/post/sbtis-scope-2-clock-runs-out-february-2027) |
| Dec. 31, 2030 | Final placed-in-service limit | Transition year per Flanagan | [NRF](https://www.projectfinance.law/publications/a-market-in-motion) |

#### Recurring data
- **Rates:** daily Treasury curve; SOFR; FOMC statements — [Treasury](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value_month=202610); [NY Fed](https://markets.newyorkfed.org/api/rates/secured/sofr/last/3.json). Lenders price term debt off the 20-year swap, not fed funds — [NRF](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook)
- **Tax credits:** Crux quarterly updates, its annual and mid-year reports; Reunion's Market Monitor, with more than 350 verified transfers above $30B — [Crux](https://www.crux.com/reports/2026-mid-year-market-intelligence-report); [Reunion](https://www.reunioninfra.com/resources/reunion-market-monitor)
- **Prices:** LevelTen quarterly, plus its storage reports covering 67 offers across 56 projects in Q4 2025 — [LevelTen](https://www.leveltenenergy.com/post/q4-2025-north-american-storage-pricing-report)
- **Corporate demand:** BNEF's annual count in February; CEBA's deal tracker — [Utility Dive](https://www.utilitydive.com/news/corporate-clean-energy-procurement-ppa-meta-amazon-google/812591/); [LevelTen](https://www.leveltenenergy.com/post/five-takeaways-from-ceba-summit-2026)
- **Costs:** Lazard LCOE+ (19th edition, July 13, 2026) — [Lazard](https://lazard.com/news-announcements/lazard-releases-2026-levelized-cost-of-energyplus-report-pr/)
- **Build and queue:** EIA-860M and Electric Power Monthly; LBNL's Queued Up (June) and Utility-Scale Solar (October) — [EIA, sibling note](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_01); [LBNL, sibling note](https://eta-publications.lbl.gov/sites/default/files/2026-06/queued_up_2026_edition.pdf). EIA expected 86 GW for 2026, with 93% solar, wind and storage [as quoted] — [NRF](https://www.projectfinance.law/publications/a-market-in-motion). Crux expects over 110 GW in 2027, tapering to 98 GW in 2030 — [Crux](https://www.crux.com/blog/2026-mid-year-market-intelligence-report-5-takeaways-for-clean-energy-developers)
- **Supply chain:** GE Vernova's firm backlog plus slots, 122 GW at Q3 against a 130 GW year-end target, and First Solar's bookings — [generation, sibling note](https://www.sec.gov/Archives/edgar/data/0001996810/000199681026000162/gev3q2026form8-k10282026.pdf)
- **AI credit:** hyperscaler capex, Oracle and CoreWeave spreads, ABS capacity and bank buckets — [NRF](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook); [KKR](https://www.kkr.com/insights/in-brief-let-there-be-compute)
- **Company tells:** NextEra backlog additions and hedge book; Brookfield PPA megawatts and recycling proceeds; utility contracted-to-pipeline ratios — [NextEra](https://www.investor.nexteraenergy.com/~/media/Files/N/NEE-IR/reports-and-fillings/quarterly-earnings/2026/Q3%202026/Q3%202026%20Earnings%20Script_VF.pdf); [Brookfield](https://bep.brookfield.com/sites/brookfield-bep-v2/files/Brookfield-BEP-IR-V2/2026/Q2/q2-2026-press-release-7-30-26.pdf); [demand-load-growth, sibling note](https://www.sec.gov/Archives/edgar/data/1109357/000110935726000092/exc-20261030ex992.htm)
- **Practitioner read-throughs:** NRF's Project Finance NewsWire and its January and June conference panels; Infocast events — [NRF](https://www.projectfinance.law/publications/)

### Inferences
Thresholds I would watch (my judgment):
- **20-year Treasury above 5.5% or below 5.0%.** Each 100 bp moves solar PPAs about $2.6/MWh in example B, and it is a bigger factor for capital-heavy nuclear.
- **ITC average under $0.90.** That is where the uncovered bridge assumption of 90 cents starts to bind.
- **PFE-exposed share above 25%, and non-PFE premium above $0.02.** Treasury guidance or a shrinking legacy pool would show up here first.
- **Non-credit quotes in LevelTen commentary.** The first routine no-credit offers mark the start of repricing, likely in 2027.
- **First post-Dec. 4 index print.** Whether the $3-$7/MWh shows up in full tells you who absorbs tariffs.
- **First signed BYOP and Invitium deals.** Term, parent guarantee and capacity share set the template. A sub-15-year term would be a warning.
- **Any lender publicly moving spreads or DSCRs.** Nothing moved in the first half despite everything, so a change would be real information.
- **Hung AI paper or bucket limits reaching power.** That is the channel through which an AI credit event would reach power project finance.

### Gaps
- Exact earnings dates for Vistra, Constellation, NRG and Talen were not confirmed, and none had reported Q3 at the time of the filing check.
- The date of Treasury's next statement on PFE guidance is unknown; "year-end" rests on a June webinar and Crux's "later this year."
- NM PRC's decision date on TXNM-Blackstone and approval calendars for NextEra-Dominion were not found.
- RBN, Heatmap and Latitude content on this topic was not reviewed in depth because of the session's search limit.
