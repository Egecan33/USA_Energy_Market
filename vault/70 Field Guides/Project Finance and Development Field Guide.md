---
type: guide
title: Project Finance and Development Field Guide
aliases: []
pillars: [project-finance-development]
tags: [pillar/project-finance-development]
status: draft
created: 2026-11-01
updated: 2026-12-28
as_of: 2026-11-01
sources: []
---

## The Short Version

- A US power project is a stack of contracts that turns a site and a queue position into a financeable cash flow. Sponsors pay for the early risk at equity-like cost, then refinance each time a risk falls away. The process is slow and failure-prone: the median plant built in 2025 took 61 months from [[Interconnection|interconnection]] request to operation, and 13% of the capacity requested in 2000-2020 had reached operation by end-2025 ([LBNL, June 2026](https://eta-publications.lbl.gov/sites/default/files/2026-06/queued_up_2026_edition.pdf)).
- Debt follows cash flow. Cost only decides how much equity fills the gap. Lenders divide contracted cash flow by a [[Debt Service Coverage Ratio|coverage ratio]]: 1.25-1.30x for solar at [[P50 Output|P50]], 1.35-1.40x for wind, 1.15-1.20x for storage, and 1.75x or more on merchant cash flow ([NRF, Jan. 29, 2026](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook)). Those figures are nine months old. Lenders said in June that nothing had moved ([NRF, June 9, 2026](https://www.projectfinance.law/publications/renewables-financing-update)), and I found no public update since.
- A clean 200-MW solar deal in my model needs a **$51/MWh** [[Power Purchase Agreement|PPA]] and funds itself 35% from a tax credit sale, 49% from debt and 16% from [[Sponsor Equity|sponsor equity]]. Remove the 40% credit and the PPA rises to **$76**, or +48%. Practitioners' own estimates run from +30% to +50% and beyond ([NRF, Aug. 21, 2026](https://www.projectfinance.law/publications/a-market-in-motion)).
- Tax credits trade like a commodity. Transfers are tracking $47.5-49.0B for 2026 and total monetization is approaching $70B. Average prices are **$0.913 for [[Investment Tax Credit|ITCs]] and $0.930 for [[Production Tax Credit|PTCs]]**, below their usual ranges, and exposure to the foreign-entity rules is now the largest pricing factor ([Crux, Aug. 21, 2026](https://www.crux.com/blog/tax-credit-investors-need-to-know-in-h2-2026); [Crux, Aug. 20, 2026](https://www.crux.com/blog/2026-mid-year-market-intelligence-report-5-takeaways-for-clean-energy-developers)).
- The wind and solar clock has split in two. The [[Wind and Solar Construction-Start Deadline|July 4]], 2026 construction-start date has passed, [[Crux]] estimates more than 170 GW was safe-harbored, and those projects generally have until end-2030. Later starts must be in service by end-2027. Storage, geothermal and hydro keep the full rate for starts through 2033 ([Crux](https://www.crux.com/blog/2026-mid-year-market-intelligence-report-5-takeaways-for-clean-energy-developers); [LevelTen, June 19, 2026](https://www.leveltenenergy.com/post/beyond-the-cliff-preparing-your-ppa-strategy-before-the-tax-credit-window-closes); [NRF, July 7, 2025](https://www.projectfinance.law/publications/effects-of-one-big-beautiful-bill-on-projects)).
- Long rates price this debt. The [[20-Year US Treasury Yield|20-year Treasury]] closed at **5.34%** on Oct. 30, against 4.82% on Jan. 30, and [[Federal Reserve|the Fed]] raised rates in September when January's consensus expected cuts ([Treasury](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value_month=202610); [Federal Reserve](https://www.federalreserve.gov/monetarypolicy/openmarket.htm); [NRF](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook)). I estimate all-in [[Term Loan|term debt]] at 6.3-6.7%. Each 100 bp adds about $2.6/MWh to the PPA above.
- The marginal buyer changed. Four hyperscalers made 49% of 2025 activity in [[BloombergNEF|BNEF]]'s corporate count while unique buyers fell 51% to 33 ([Utility Dive, Feb. 19, 2026](https://www.utilitydive.com/news/corporate-clean-energy-procurement-ppa-meta-amazon-google/812591/)). New contracts pay for capacity. NRG's pending 1.2-GW Texas deal draws more than 95% of cash flow from capacity payments, with a 15-year minimum term and a [[Parent Guarantee|parent guarantee]] ([Utility Dive, Aug. 6, 2026](https://www.utilitydive.com/news/nrg-nears-12-gw-hyperscaler-deal-amid-texas-data-center-pause/827212/)). The credit question moves from "what will power be worth?" to "will this counterparty keep paying?"
- Merchant risk has left the bank market. [[Apollo Global Management|Apollo]]'s lending arm calls merchant [[Electric Reliability Council of Texas|ERCOT]] battery financing "essentially on life support", and lenders cap [[Merchant Storage|merchant exposure]] somewhere between 25% and 40% ([NRF](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook)). ERCOT's battery benchmark fell from $193/kW-yr in 2023 to about $24 annualized ([Modo, Oct. 19, 2026](https://modoenergy.com/research/en/ercot-bess-buildout-q3-2026)). Contracted storage clears at size: on July 22 Brookfield agreed to buy [[Aypa Power|Aypa]], 95% contracted, at about $7B of [[Enterprise Value|enterprise value]] ([Brookfield](https://bep.brookfield.com/press-releases/bep/brookfield-acquire-aypa-power-leading-north-american-battery-storage-platform)).
- Capital is plentiful and concentrated. North American [[Project Finance|project finance]] reached about $260B in 2025, and clean greenfield debt is pacing to $143B in 2026 ([NRF](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook); [Crux, Oct. 6, 2026](https://www.crux.com/blog/clean-energy-financing-in-2026)). Yet the median [[Construction Loan|construction loan]] rose 18% to $426M, and [[Rabobank]] calls the trend "a flight to bigger investors and scale rather than a flight to quality" ([NRF](https://www.projectfinance.law/publications/renewables-financing-update)).
- Private capital is buying utilities and [[Independent Power Producer|IPPs]] while struggling to sell what it already owns. [[AES Corporation|AES]], at $33.4B of enterprise value, is approved by holders and awaits regulators. [[TXNM Energy|TXNM]] pushed its outside date to May 2027 after New Mexico voided a $400M share sale to [[Blackstone]]. A panelist in June summed up the exit market: "we are not seeing any exits" ([AES](https://www.aes.com/newsroom/aes-stockholders-approve-acquisition-global-infrastructure-partners-and-eqt-led-consortium); [Albuquerque Journal, July 17, 2026](https://www.abqjournal.com/business/txnm-blackstone-extend-115-billion-sale-deadline-after-regulatory-setback/3084994); [NRF, Sept. 2, 2026](https://www.projectfinance.law/publications/ma-current-market-conditions)).
- The next 60 days are crowded: tariffs and [[Minimum Import Price|minimum import prices]] on solar inputs on Dec. 4, [[PJM Interconnection|PJM]] auction results on Dec. 22, [[US Department of Energy|DOE]] rules on foreign grid equipment by Dec. 24, and [[US Department of the Treasury|Treasury]]'s foreign-entity safe-harbor tables by Dec. 31 ([NRF](https://www.projectfinance.law/publications/solar-stockpiling); [PJM](https://insidelines.pjm.com/ferc-approves-capacity-auction-price-collar-to-next-two-capacity-auctions/); [NRF](https://www.projectfinance.law/publications/trump-bans-more-power-equipment); [P.L. 119-21](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm)).
- Before you trust a headline, ask six questions: offered or signed, gross or net, enterprise or equity, levered or unlevered, before or after credits, announced or closed? Most errors in this field fail one of them.

## How It Actually Works

[[Project Finance|Project finance]] puts one asset in a special-purpose company and lends against that company's contracts, with little or no recourse to the sponsor. Steffen's study of German plants in 2010-2015 found the form matters far more for renewables than for fossil plants, and traced that to the "debt overhang" of non-utility sponsors ([Steffen 2018](https://doi.org/10.1016/j.eneco.2017.11.006)). The US version adds a second market on top, because much of the value arrives as a tax credit the owner usually cannot use itself.

Worked numbers below are my arithmetic, run in code on the cited inputs, and they are illustrative. Statements marked [panelist] come from practitioners at [[Norton Rose Fulbright]] (NRF) events: informed opinion, with no audit behind it. This guide stays on financing. The credit rules themselves are in the [[Federal Policy and Tax Credits Field Guide]], and queue mechanics are in the [[Transmission and Interconnection Field Guide]].

### What each stage buys

| Stage | What it buys | Money and timing | What goes wrong |
|---|---|---|---|
| 1. [[Site Control\|Site control]] | The right to file. [[Federal Energy Regulatory Commission\|FERC]]'s pro forma asks for 90% site control at the request and 100% at the [[Interconnection Facilities Study\|facilities study]] and the agreement. A customer facing regulatory limits may post $10,000/MW instead, floor $500,000, ceiling $2M ([88 FR 61014](https://www.govinfo.gov/content/pkg/FR-2023-09-06/html/2023-16628.htm)) | Developer equity | About 24% of counties have adopted or are considering bans, moratoriums or zoning hurdles on utility-scale wind and solar [panelist] ([NRF, Aug. 20, 2026](https://www.projectfinance.law/publications/construction-challenges)) |
| 2. Queue position | A study slot, then a known upgrade cost. Deposits step up to 5% and then 10% of assigned upgrade cost. Withdrawal penalties rise through 2x study cost, 5%, 10%, and 20% if an executed agreement ends before operation ([88 FR 61014](https://www.govinfo.gov/content/pkg/FR-2023-09-06/html/2023-16628.htm)) | Developer equity, then pre-[[Notice to Proceed\|NTP]] (notice to proceed) loans | Only 26% of active capacity had a draft or executed agreement at end-2025 ([LBNL](https://eta-publications.lbl.gov/sites/default/files/2026-06/queued_up_2026_edition.pdf)) |
| 3. Permits and community | Consent. Developers now start stakeholder mapping "the moment we first hit the ground" and run polling, paid media and union agreements [panelists] ([NRF](https://www.projectfinance.law/publications/construction-challenges); [NRF, July 31, 2026](https://www.projectfinance.law/publications/data-center-blowback)) | Developer equity | Wind faces [[Federal Aviation Administration\|FAA]] and DoD no-hazard delays. Scout has 2,500 MW on hold [panelist] ([NRF](https://www.projectfinance.law/publications/construction-challenges)) |
| 4. Offtake | A revenue line a lender can size. The [[Power Purchase Agreement\|PPA]] used to lead. [[Deriva Energy\|Deriva]] will not sign before [[Engineering Procurement and Construction Contract\|EPC]] and [[Interconnection\|interconnection]] costs are nailed down, and Apex says "Signing a PPA first today is not the best move" [panelists] ([NRF](https://www.projectfinance.law/publications/construction-challenges)) | Legal cost plus posted security | Sign too early and rising costs eat the margin. Sign too late and lenders have nothing to size on |
| 5. Procurement and start | Equipment slots and credit eligibility. [[rPlus Energies\|rPlus]]: "it is all about early delivery and early spend before [[Financial Close\|financial close]]" [panelist] ([NRF](https://www.projectfinance.law/publications/construction-challenges)) | Pre-NTP loans, about $6B in H1 2026 ([Crux](https://www.crux.com/blog/clean-energy-financing-in-2026)) | Tariffs, foreign-entity sourcing, deposits lost on a project that never closes |
| 6. Financial close | Committed [[Construction Loan\|construction debt]], a bridge, and a credit buyer or [[Tax Equity\|tax equity]] | A loan takes at least 12 weeks and some have run a year. Tax equity commits about 18 months ahead [panelists] ([NRF](https://www.projectfinance.law/publications/renewables-financing-update); [NRF](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook)) | Diligence slips past a tax or equipment date |
| 7. Construction | A working asset. A 500-MW solar project takes about 18 months, and lenders want roughly six months of buffer before any tax deadline [panelist] ([NRF](https://www.projectfinance.law/publications/a-market-in-motion)) | Construction plus bridge up to 90% of cost, some lenders 95% ([NRF](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook)) | Change orders. Nobody in one conference audience could claim a project without them [panelists] ([NRF](https://www.projectfinance.law/publications/construction-challenges)) |
| 8. Operation | Construction debt converts or refinances, the bridge is repaid, the credit starts to vest, and the asset becomes recyclable capital | [[Term Loan\|Term loan]], credit proceeds | An early sale can trigger [[Investment Credit Recapture\|ITC recapture]] unless the structure handles it ([Crux](https://www.crux.com/blog/itc-vs-ptc)) |
| 9. [[Recontracting]] | Value after the PPA. A 15- to 20-year PPA on a 40-year asset leaves a long tail | Equity | "You can put in one price curve that gives you a 10% return. Another price curve gives you a 20% return" [panelist] ([NRF](https://www.projectfinance.law/publications/ma-current-market-conditions)) |

The order of these steps has become a negotiating variable. In a rising market, a sponsor that signs its PPA before it knows its EPC price has sold the upside and kept the cost risk. That is why offtake has drifted later and deposits have moved ahead of financial close.

### What each layer of capital costs

| Layer | Price | All-in at [[Secured Overnight Financing Rate\|SOFR]] 3.94% | Sized on |
|---|---|---:|---|
| Early-stage pre-NTP, rare now | SOFR+600-800 bp | 9.9-11.9% | A view of pipeline value |
| Borrowing-base pre-NTP | SOFR+450-600 bp | 8.4-9.9% | 50-60% of development value, 75-80% of operating value |
| Holdco pre-NTP | SOFR+350-450 bp | 7.4-8.4% | [[Debt Service Coverage Ratio\|DSCR]] on operating and construction cash flows |
| Construction | SOFR+150 bp, best sponsors 125-137.5 | about 5.4% | Up to 90% of cost, combined with the bridge |
| Covered credit bridge | SOFR+150 bp | about 5.4% | 98% of the contracted price |
| Uncovered credit bridge | SOFR+225 bp | about 6.2% | 75% of proceeds at an assumed 90 cents, so about 67.5% of face |
| Term loan | Swap+162.5-187.5 bp. +25 bp at 10-20% merchant, +25 bp more at 30-40% | 6.3-6.7%, my estimate | DSCR |
| [[Sponsor Equity\|Sponsor equity]] | 11-12% levered after tax on new-build solar, 7-8% on largely contracted assets [panelist] | n/a | Whatever is left |

Debt terms are from January ([NRF](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook)). In June, [[Rabobank]]'s [[Greg Hutton]] said spreads had not risen and "The debt service coverage ratios have also not moved", while [[MUFG]]'s [[Beth Waters]] "found nothing has really changed in the last six months" ([NRF](https://www.projectfinance.law/publications/renewables-financing-update)). That is the latest public lender read I have. Equity returns are from [[Nomura]]'s [[Komu Kumar]] ([NRF](https://www.projectfinance.law/publications/ma-current-market-conditions)). SOFR is the Oct. 29 print ([NY Fed](https://markets.newyorkfed.org/api/rates/secured/sofr/last/3.json)). Sponsor equity runs 10-20% for utility solar, C&I, residential and storage, and 20-30% for RNG, manufacturing, minerals and geothermal ([Crux](https://www.crux.com/blog/clean-energy-financing-in-2026)).

### Debt sizing, line by line

$$
\mathrm{[[Cash Flow Available for Debt Service|CFADS]]}_t = R_t - O_t - \Delta\mathrm{Res}_t,\qquad
\mathrm{DS}_t = \frac{\mathrm{CFADS}_t}{\mathrm{DSCR}},\qquad
D_0 = \sum_{t=1}^{N}\frac{\mathrm{DS}_t}{(1+r)^t}
$$

`CFADS` is cash flow available for debt service, `R` revenue, `O` operating cost and `ΔRes` the change in reserves, all in USD per year. `DS` is debt service, `DSCR` the lender's coverage ratio, `r` the all-in annual term rate, `N` the amortization period in years and `D0` the debt at term conversion. Output is sized at [[P50 Output|P50]] (the level with a 50% chance of being exceeded) and tested at [[P90 Output|P90]]. Letting debt service follow CFADS period by period is called sculpting. When CFADS is flat, the sum becomes an annuity:

$$
D_0 = \frac{\mathrm{CFADS}}{\mathrm{DSCR}}\times\frac{1-(1+r)^{-N}}{r}
$$

Take 200 MW at a 25% [[Capacity Factor|capacity factor]], or 438,000 MWh a year. At a $51.07 PPA, revenue is $22.37M. Less $3.45M of O&M, CFADS is $18.92M. At 1.30x, debt service is $14.55M. At 6.45% over 18 years the annuity factor is 10.47, so debt is **$152.4M**. Capital cost appears nowhere in that calculation.

Two further tests sit around the DSCR. MUFG says wind and solar "must also demonstrate full repayment of the loan via 100% cash sweeps under the P90 output case while the project or portfolio is still contracted" ([NRF](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook)). With P90 at 92% of P50, my assumption, CFADS falls to $17.13M, scheduled coverage to 1.18x, and a full sweep clears the loan in year 14. The P50 DSCR is the binding test on this deal.

The second is the merchant test: 1.75x on P50 merchant cash flow for solar, 1.80x for wind and 2.0x for storage. Treating the ratios as additive, which is my formulation, gives:

$$
\mathrm{DS} = \frac{\mathrm{CFADS}^{\mathrm{contracted}}}{1.30} + \frac{\mathrm{CFADS}^{\mathrm{merchant}}}{1.75}
$$

| Merchant share of cash flow | Spread step | Debt capacity | Change |
|---:|---:|---:|---:|
| 0% | none | $152.4M | n/a |
| 10% | +25 bp | $145.8M | −4.3% |
| 20% | +25 bp | $141.9M | −6.9% |
| 30% | +50 bp | $135.6M | −11.0% |
| 40% | +50 bp | $131.8M | −13.5% |

The arithmetic looks mild, and appetite is the tighter limit. [[Apollo Global Management|Apollo]]'s [[Ralph Cho]] says [[Merchant Storage|merchant exposure]] tops out at 25-30% and that past that level "the entire financing becomes difficult", and Waters is "definitely not going over 40% merchant" ([NRF](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook)). Lenders ration this risk by refusing it, and the price barely moves.

No public tape of loan terms exists. NRF's January panel and its June follow-up are the main public read. [[Crux]]'s Q2 2026 survey of 50 lenders found DSCRs from 1.20x to 2.00x, and quotes on one project more than 100 bp apart depending on how contracted it was ([Crux](https://www.crux.com/blog/clean-energy-financing-in-2026)).

### Where the term rate comes from

MUFG says the [[Interest Rate Swap|20-year swap]] "is what is used for project finance" ([NRF](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook)). It put that swap at 4.10% at year-end and 4.25% in mid-January, when the [[20-Year US Treasury Yield|20-year Treasury]] was near 4.8%, so swaps ran about 55-70 bp below Treasuries. Applying that gap to 5.34% on Oct. 30 implies a swap near 4.65-4.80%. Adding 162.5-187.5 bp gives 6.3-6.7%, and I use 6.45%. This is my derivation. I have no observed October swap rate, so treat the level as an estimate.

### A 200-MW solar deal, start to finish

The method is the one [[Lazard]] uses: solve for the flat $/MWh that gives a levered [[Levered Internal Rate of Return|equity IRR]] equal to the target ([Lazard, p.25](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf)).

| Input | Value | Basis |
|---|---:|---|
| Capital cost | $1,550/kW, $310M | Midpoint of $1,250-1,850 ([Lazard, p.26](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf)) |
| Fixed O&M | $17.25/kW-yr | Midpoint of $8.25-26.25 ([Lazard](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf)) |
| Capacity factor | 25% | Midpoint of 20-30% ([Lazard](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf)) |
| Life | 35 years | [Lazard](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf) |
| Credit | 40% [[Investment Tax Credit\|ITC]] on 95% of cost, sold at $0.913 | [Crux](https://www.crux.com/blog/2026-mid-year-market-intelligence-report-5-takeaways-for-clean-energy-developers). The 95% is my assumption |
| Debt | 18 years at 6.45%, 1.30x | [NRF](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook), rate as derived above |
| Equity target | 11.5% | Midpoint of 11-12% ([NRF](https://www.projectfinance.law/publications/ma-current-market-conditions)) |
| Offtake | 20-year flat PPA, then $45/MWh | My assumption |

The base run is pre-tax and leaves out [[Interest During Construction|interest during construction]], fees and reserves.

| | 40% ITC | 30% ITC | No credit |
|---|---:|---:|---:|
| PPA for 11.5% | **$51.07** | $57.20 | **$75.58** |
| No-credit [[Uplift\|uplift]] | +48% | +32% | n/a |
| Credit sale | $107.6M | $80.7M | none |
| Term debt | $152.4M | $174.0M | $238.9M |
| Sponsor equity | $50.1M | $55.3M | $71.1M |

On the 40% case, the $310M stack is 35% credit sale, 49% debt and 16% equity. The equity share lands inside Crux's 10-20% range, a useful check. So does the arithmetic against Lazard: a plain annuity with the same inputs at its 7.7% [[Weighted Average Cost of Capital|WACC]] gives $66.8/MWh, against its $69 unsubsidized average.

| Change to the 40% ITC case | PPA moves by |
|---|---:|
| Equity target 7.5% instead of 11.5% | −$7.49 |
| Capacity factor 22% | +$7.45 |
| Capacity factor 28% | −$5.85 |
| Capex +10% | +$4.61 |
| [[Merchant Tail\|Merchant tail]] $90 instead of $45 | −$3.56 |
| Debt rate +100 bp (debt capacity −7%) | +$2.57 |
| Merchant tail $25 instead of $45 | +$1.58 |
| O&M +10% | +$0.85 |
| DSCR 1.40x instead of 1.30x | +$0.72 |
| Credit sold at $0.89 instead of $0.913 | +$0.62 |

Three readings follow. The credit is worth $18-25/MWh here, more than a rate shock and a capex shock combined. Coverage terms move the price far less than the equity hurdle does: ten points of DSCR is $0.72, while four points of equity return is $7.49. And the level sits below [[LevelTen Energy|LevelTen]]'s $64 asks, as it should: Lazard says its figures leave out ongoing tariff effects and network upgrades ([Lazard, p.6](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf)), this run omits financing costs, and an index of offers is not a price paid. [[Lawrence Berkeley National Laboratory|LBNL]]'s PPA range since 2022 is $45-80/MWh outside the West and $25-35 in [[California Independent System Operator|CAISO]] and the non-[[Independent System Operator|ISO]] West ([LBNL, Oct. 2026](https://emp.lbl.gov/sites/default/files/2026-10/Utility%20Scale%20Solar%202026%20Edition%20Slides.pdf)).

### What the tax position is worth

The 11.5% target is an after-tax number, so the pre-tax run needs a check. I reran the model at a 21% federal rate with no state tax. Depreciable basis is total cost less half the credit, interest is deductible, and sale proceeds are excluded from income.

| Same project | 40% ITC | 30% ITC | No credit |
|---|---:|---:|---:|
| Pre-tax base run | $51.07 | $57.20 | $75.58 |
| After tax, no [[Tax Capacity\|tax capacity]]: losses carried forward, [[Modified Accelerated Cost Recovery System\|5-year MACRS]] | $52.08 | $58.37 | $77.28 |
| After tax, owner uses losses at once, 5-year MACRS | $46.58 | $52.80 | $71.47 |
| After tax, owner uses losses at once, 100% expensing | $44.58 | $50.68 | $69.00 |

The pre-tax run turns out to be a fair proxy for a sponsor with no tax appetite. An owner with real tax capacity needs **$5.5-7.5/MWh** less, about what a 10-point ITC adder is worth ($6.13). This is why hybrids survive alongside plain transfers. A [[Internal Revenue Code Section 6418|Section 6418]] sale monetizes the credit and leaves the depreciation with the seller. The no-credit uplift stays near the same level across these rows, at +48% to +55%.

Two statutory points sit behind that table. Carried-forward losses can offset only 80% of later taxable income ([26 USC 172](https://www.law.cornell.edu/uscode/text/26/172)). And "[[One Big Beautiful Bill Act|OBBBA]] ended five-year MACRS" overstates the change. Section 70509 struck one older subclause, for construction beginning after 2024, while the Code still lists [[Clean Electricity Production Credit|45Y]] facilities, [[Clean Electricity Investment Credit|48E]] property and storage as 5-year property in a separate clause ([P.L. 119-21](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm); [26 USC 168(e)(3)(B)(viii)](https://www.law.cornell.edu/uscode/text/26/168)). [[Bonus Depreciation|Full expensing]] is permanent for property acquired after Jan. 19, 2025 ([§70301](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm)). That is my reading of the statute, shared by the [[Federal Policy and Tax Credits Field Guide]], and it is not tax advice.

### Credit arithmetic

$$
C^{\mathrm{ITC}} = B\,(\rho_0 + \rho_{\mathrm{ec}} + \rho_{\mathrm{dc}}),\qquad
C^{\mathrm{[[Production Tax Credit|PTC]]}}_t = a_t\,(1 + b_{\mathrm{ec}} + b_{\mathrm{dc}})\,G_t
$$

`B` is [[Qualified Investment|eligible basis]] in USD. `ρ0` is 30% with wage and apprenticeship compliance, and each of `ρec` ([[Energy Community Bonus|energy community]]) and `ρdc` ([[Domestic Content Bonus|domestic content]]) adds 10 points. `a` is the PTC rate in USD/MWh, each `b` adds 10%, and `G` is generation in MWh over ten years. For 2026, `a` is 1.5¢ × 128.986 / 62.707 = 3.0855¢, published as **3.1¢/kWh**, or 0.6¢ without wage compliance ([91 FR 56942](https://public-inspection.federalregister.gov/2026-18105.pdf)). So $31/MWh, or $34.10 with one bonus. Lazard's $3/MWh adder is consistent with that ([Lazard, p.8](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf)). On the 200-MW project, $310M × 95% × 40% is $117.8M of ITC, and $117.8M × 0.913 is $107.6M of cash.

Credits account for 30-70% of the cost of US renewable projects ([NRF](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook)). Because a bridge is repaid from credit proceeds, tax risk sits inside the debt case, and that is where lenders have tightened: through diligence and covenants rather than spreads.

### Selling a credit

Section 6418 lets an owner sell a credit to an unrelated buyer. The price must be paid in cash, it is not income to the seller, and it is not deductible for the buyer. A buyer cannot resell. If the credit proves too large, the buyer owes the excess plus 20%, unless it shows reasonable cause ([26 USC 6418](https://www.law.cornell.edu/uscode/text/26/6418)). OBBBA kept the market open except for sales to buyers the foreign-entity rules bar ([NRF](https://www.projectfinance.law/publications/effects-of-one-big-beautiful-bill-on-projects)). Buyers keep 8.7 cents on each dollar of ITC at today's average, a gross gain of 9.5% on cash paid.

ITC recapture runs at 100%, 80%, 60%, 40% and 20% for dispositions in years one through five ([26 USC 50(a)(1)(B)](https://www.law.cornell.edu/uscode/text/26/50)). OBBBA also adds a [[Foreign Entity Payment Recapture|10-year recapture]] window tied to payments to prohibited foreign entities, starting in 2028 for calendar-year taxpayers ([Crux](https://www.crux.com/blog/what-is-recapture-risk-in-tax-credit-transactions)). Recapture has hit about 0.5% of deals, PTCs carry no recapture, and 60-70% of ITC deals carried insurance in H1 2025, usually bought by the seller ([Crux, Nov. 2025](https://www.crux.com/blog/tax-credit-insurance-coverage-cost-and-how-to-procure)).

| Route | What happens | Price risk on a later credit sale | Who uses depreciation |
|---|---|---|---|
| Straight sale | Owner sells credits to a corporate buyer | Sponsor, until signed | Owner, if it has appetite |
| [[Partnership Flip\|Partnership flip]] | Investor takes most credits and losses, then flips down | Investor | Mostly investor |
| Hybrid | Tax equity joins and the partnership sells 90-99% of credits | "no liquidity or price risk to the sponsor" at [[U.S. Bank\|US Bank]]. [[JPMorgan Chase\|JPMorgan]] says it depends on the model | Mostly investor |
| [[Preferred Equity\|Preferred equity]] | Cash investor, and the partnership sells all credits | Usually sponsor, who must find the buyer | Usually sponsor |
| [[Sale-Leaseback\|Sale-leaseback]] | Lessor owns the asset and claims the tax benefits | Lessor | Lessor |

NRF counts these five routes, and the last column is my reading ([NRF](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook); [NRF](https://www.projectfinance.law/publications/renewables-financing-update)). Tax equity was historically about 35% of the stack on ITC deals and 65% on PTC deals. JPMorgan now puts ITC deals near 45%, because bonuses lift credits to 40-50%, and says PTC share is falling toward that level as capex rises ([NRF](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook)).

The flip's legal template is [[Revenue Procedure 2007-65|Rev. Proc. 2007-65]], written for wind PTC deals. The developer must hold at least 1% of each material item. Each investor must keep at least 5% of its peak share, which is 4.95% after a 99% peak. At least 20% of the investor's capital must be unconditional, and at least 75% must be fixed and determinable. The developer's purchase right cannot be below fair market value or come earlier than five years after service ([Rev. Proc. 2007-65 §4](https://www.irs.gov/pub/irs-drop/rp-07-65.pdf)).

### ITC or PTC

The choice is a break-even on capacity factor. Per kW of capacity:

$$
\mathrm{CF}^{*} = \frac{B\,\rho\,(\pi_I - \tfrac{1}{2}\tau)}{8.76\;a\,(1+b)\,\pi_P\;A(d,10)},\qquad
A(d,10) = \frac{1-(1+d)^{-10}}{d}
$$

`B` is eligible basis in USD/kW, `ρ` the ITC rate, `πI` and `πP` the sale prices per dollar of credit, `τ` the tax rate, `a` the PTC in USD/MWh and `b` its adder. The half-tau term is the depreciation lost because an ITC cuts basis by half the credit ([26 USC 50(c)](https://www.law.cornell.edu/uscode/text/26/50)). At $1,472.50/kW of basis, prices of $0.913 and $0.930, 21% tax and a 7.7% discount rate:

| Adders on each side | ITC | PTC | Break-even, ignoring depreciation | With the basis haircut |
|---:|---:|---:|---:|---:|
| None | 30% | $31.00 | 23.5% | 20.8% |
| One | 40% | $34.10 | 28.5% | 25.2% |
| Two | 50% | $37.20 | 32.6% | 28.9% |

The adders are lopsided. Ten points on an ITC raises it by a third. Ten percent on a PTC raises it by a tenth. So each bonus lifts the break-even by about four points and pulls capital-heavy projects toward the ITC, which helps explain why roughly 80% of projects JPMorgan evaluates choose it ([NRF](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook)). At Lazard's 25% midpoint, a project with no adder takes the PTC, one with two adders takes the ITC, and one with a single adder is a coin toss. If the PTC rises 2% a year, each break-even falls about two points. The no-adder result agrees with the 21.7% in the [[Federal Policy and Tax Credits Field Guide]], which uses slightly different inputs.

### Bridge loans

$$
L^{\mathrm{uncovered}} = 0.75 \times 0.90 \times C,\qquad L^{\mathrm{covered}} = 0.98 \times \pi \times C
$$

`C` is credit face value in USD and `π` the contracted price. The advance rates are from NRF, and some lenders use 70% on uncovered loans ([NRF](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook)). On $117.8M of ITC, the uncovered loan is $79.5M at about 6.19% and the covered loan $105.4M at about 5.44%. Signing a buyer frees $25.9M. If that money would otherwise be 11.5% equity, the annual funding cost falls from about $7.9M to about $5.7M. This is why an uncovered bridge usually converts: the advance rises to 98% once a buyer signs and the spread drops to 150 bp.

Bridges typically run 12 to 24 months, and [[Tax Credit Bridge Loan|bridge lending]] was the fastest-growing debt category in H1 2026 at about $12B ([Crux](https://www.crux.com/blog/tax-equity-bridge-loan-guide); [Crux](https://www.crux.com/blog/clean-energy-financing-in-2026)). Lenders' 90-cent assumption has held: MUFG and Rabobank said in June they had not moved it ([NRF](https://www.projectfinance.law/publications/renewables-financing-update)). An ITC average under $0.90 is the point where that assumption would start to bind.

### Step-ups and *Alta Wind*

Selling a project into a partnership at fair market value raises ITC basis. An uplift of `u` adds cash of:

$$
\Delta\mathrm{Cash} = \rho \times \pi \times u \times B
$$

At 40%, $0.913, 15% and $294.5M, that is **$16.1M**, or about a third of the sponsor's equity cheque. Hence the litigation. On July 8, 2026, the [[US Court of Federal Claims|Court of Federal Claims]] ruled in *[[Alta Wind I Owner Lessor C v. United States|Alta Wind]]*, 13 years into the case, that basis is measured by what the assets cost to build plus a return for the developer. It set [[Developer Fee|developer profit]] at 15% for one facility and 20% for the other five, against the government's proposed 9%. It rejected a discounted cash flow model that counted the anticipated grant as a cash flow, calling the logic circular ([Crux](https://www.crux.com/blog/what-does-the-alta-wind-decision-mean-for-clean-energy-developers-and-investors)). NRF expects limited practical effect ([NRF, July 10, 2026](https://www.projectfinance.law/publications/tax-basis-issues-alta-wind-round-three)). JPMorgan calls the choice between preferred equity and tax equity "an arbitrage play on step ups", and US Bank applies "a lot more scrutiny" to stacked step-ups ([NRF](https://www.projectfinance.law/publications/renewables-financing-update)).

### Foreign-entity rules

$$
\mathrm{[[Material Assistance Cost Ratio|MACR]]} = \frac{C_{\mathrm{total}} - C_{\mathrm{PFE}}}{C_{\mathrm{total}}}
$$

`MACR` is the material assistance cost ratio, `C-total` the direct cost of manufactured products in USD and `C-PFE` the part from prohibited foreign entities. A project must clear 40% for power and 55% for storage on 2026 starts, rising to 60% and 75% after 2029. There are also ownership tests at 25% single-owner and 40% aggregate, a 15% debt test, and six years rather than three for the [[Internal Revenue Service|IRS]] to challenge material assistance ([NRF, July 8, 2025](https://www.projectfinance.law/publications/working-through-the-feoc-maze)). Projects under construction by end-2024 are outside the rules altogether ([Crux](https://www.crux.com/blog/feoc-pfe-state-of-play-2q-2026)).

The market has priced this: legacy credits fetch $0.015 more on ITCs and $0.020 more on PTCs ([Crux](https://www.crux.com/blog/2026-mid-year-market-intelligence-report-5-takeaways-for-clean-energy-developers)). On $117.8M of credit that is $1.8M, or about $0.40/MWh on the PPA. The financial cost looks small because the real exposure is binary. If a project fails the test, it loses the whole credit, and [[Tax Credit Insurance|tax credit insurance]] does not cover most of that risk.

### Offtake: who holds which risk

| Instrument | Payment | Risk left with the project | Note |
|---|---|---|---|
| Physical PPA | Fixed price, title passes at a delivery point | Delivery and curtailment terms | Needs [[Retail Choice\|retail choice]] and the same wholesale market as the load ([LevelTen](https://www.leveltenenergy.com/post/physical-power-purchase-agreement-or-virtual-ppa)) |
| [[Virtual Power Purchase Agreement\|Virtual PPA]] | Fixed-for-floating settlement, usually monthly | Basis, unless node-settled | Often only the [[Renewable Energy Certificate\|REC]] changes hands ([NRF, 2017](https://www.projectfinance.law/publications/2017/october/financing-projects-with-virtual-ppas)) |
| Bank or [[Fixed-Shape Hedge\|fixed-shape hedge]] | Fixed hourly blocks | Volume and shape | Can leave a project short in the hours prices spike ([NRF, 2019](https://www.projectfinance.law/publications/2019/june/covariance-risk-what-it-is-and-how-to-manage-it)) |
| [[Battery Toll\|Storage toll]] | Fixed capacity fee, and the buyer controls dispatch | Availability and degradation | Usually 15 years or more [panelist]. Hyperscaler tolls became common only in the six months before June 2026 ([NRF, Aug. 26, 2026](https://www.projectfinance.law/publications/battery-gold-rush)) |
| Capacity-backed energy services | Mostly fixed capacity payments | Availability, then parent credit | NRG: "we're paid for the megawatts we build and make available, not for how much the [[Data Center\|data center]] runs" ([Utility Dive](https://www.utilitydive.com/news/nrg-nears-12-gw-hyperscaler-deal-amid-texas-data-center-pause/827212/)) |

Banks charge more for [[Basis Risk|basis risk]] ([NRF](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook)). Siting beside new load is reducing basis for some new plants [panelist] ([NRF](https://www.projectfinance.law/publications/ma-current-market-conditions)). [[BloombergNEF|BNEF]] tracked 5.8 GW of co-located and hybrid corporate deals in 2025 ([Utility Dive](https://www.utilitydive.com/news/corporate-clean-energy-procurement-ppa-meta-amazon-google/812591/)).

### One VPPA month

$$
S_t = (K - P^{\mathrm{hub}}_t)\,Q_t,\qquad
\Pi_t = P^{\mathrm{node}}_t Q_t + S_t = K Q_t + (P^{\mathrm{node}}_t - P^{\mathrm{hub}}_t)\,Q_t
$$

`S` is the settlement paid to the project in USD (negative when the project pays), `K` the strike in USD/MWh, `P` market prices at the hub and the project's node, `Q` metered MWh and `Π` project revenue. The second form shows the point: a hub-settled deal fixes everything except basis. Strike, hub and node below are illustrative, with LevelTen's Q3 Core-Markets P25 used as a placeholder strike.

| Line | Calculation | Result |
|---|---|---:|
| Buyer pays project | ($64.23 − $42) × 20,000 MWh | $444,600 |
| Market revenue at the node | $36 × 20,000 MWh | $720,000 |
| Project total | | $1,164,600, or $58.23/MWh |
| Basis kept by the project | $36 − $42 | −$6/MWh |
| Negative-price hour with the hub at −$10 | $64.23 + $10 | Buyer pays $74.23/MWh unless the contract has a floor |

LBNL put 2025 [[Market Value of Renewable Generation|solar market value]] at $41/MWh ([LBNL](https://emp.lbl.gov/sites/default/files/2026-10/Utility%20Scale%20Solar%202026%20Edition%20Slides.pdf)). A $64 strike against that costs the buyer about $23/MWh at today's capture prices. What it gets is RECs and a long-dated hedge against rising prices. Actual settlement terms, floors and curtailment clauses are private.

### Fixed-shape hedges and the worst hour

$$
\Pi_t = P^{\mathrm{node}}_t G_t + (K - P^{\mathrm{hub}}_t)\,Q^{\mathrm{fix}}_t
$$

`G` is actual output and `Q-fix` the hedged block, both in MWh. When output falls short of the block during a spike, the project buys the gap at the spike price. NRF's 2019 example: 50 MWh sold at $20 and bought at the then-$9,000 cap costs $449,000 in one hour ([NRF, 2019](https://www.projectfinance.law/publications/2019/june/covariance-risk-what-it-is-and-how-to-manage-it)). A "[[Balance-of-Hedge Insurance|balance of hedge]]" insurance product moved that [[Covariance Risk|weather-price covariance]] to a third party. I did not refresh that product's current terms.

### What a battery toll has to pay

Take 100 MW and 400 MWh at Lazard's $270-365/kWh midpoint, or $1,270/kW and $127M, with $23/kW-yr of O&M ([Lazard, p.38](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf)). Assume a 30% ITC on 95% of cost sold at $0.913, a 15-year toll, 14-year debt at 6.45% and 1.20x, an 11.5% equity target and a $24/kW-yr tail. Solving gives a toll of **$10.74/kW-month**, funded by a $33.0M credit sale (26%), $79.8M of debt (63%) and $14.1M of equity (11%). At the $925/kW used in the [[Storage and Flexibility Field Guide]], the toll is $8.34.

[[Electric Reliability Council of Texas|ERCOT]]'s merchant benchmark pays about $2/kW-month. A contracted battery therefore needs four to five times what the spot market now offers, which is why owners have moved to contracts. Key Capture's CEO: "If storage continues to try to go after arbitrage, we will kill ourselves" [panelist] ([NRF](https://www.projectfinance.law/publications/battery-gold-rush)). Lazard's own storage case assumes 20% debt and 80% equity. That is a reference setting for comparability and nothing like the 63% leverage a toll supports.

### What a hyperscaler pays for firm new gas

$$
A = I\,\frac{r}{1-(1+r)^{-n}}
$$

`A` is the level annual payment in USD, `I` the investment, `r` the target return and `n` the term in years. NRG's project is $3.2B for 1.2 GW, or about $2,670/kW ([Utility Dive](https://www.utilitydive.com/news/nrg-nears-12-gw-hyperscaler-deal-amid-texas-data-center-pause/827212/)), and it targets a 12-15% pretax [[Unlevered Internal Rate of Return|unlevered IRR]] ([POWER](https://www.powermag.com/more-data-center-operators-commit-to-abbotts-texas-standards-as-power-companies-endorse-ercot-batch-framework/)). At 12% over 15 years:

| Measure | Value |
|---|---:|
| Annual payment | $470M |
| Per kW-year | $392 |
| Per kW-month | $32.6 |
| Per MW-day | $1,073 |
| Per MW-day with a 30% residual value | $1,014 |
| Per MW-day at a 15% return | $1,249 |

[[PJM Interconnection|PJM]]'s capped price for 2028/29 pays a gas [[Combined-Cycle Gas Turbine|combined cycle]] about $92.5/kW-yr: $325/MW-day × 365 × 78% accreditation ([IMM, Oct. 30, 2026](https://www.monitoringanalytics.com/reports/Reports/2026/IMM_Analysis_of_the_20282029_RPM_Base_Residual_Auction_Part_A_20261030.pdf)). The required payment is more than four times that. The two are not like for like, because ERCOT has no [[Capacity Market|capacity market]] and [[Inframarginal Rent|energy margin]] and term both differ. The direction still holds: new-build gas needs a contract several times capped PJM capacity revenue unless energy margins are large, and hyperscalers are the buyers able to pay it. Details of NRG's contract are not public, so this is what such a contract must roughly deliver, and not what it says.

### What LevelTen's index measures

LevelTen reports prices developers offered on its marketplace. Those are asks, and signings do not appear in it ([LevelTen Q3 2026](https://www.leveltenenergy.com/post/levelten-north-american-ppa-price-index-q3-2026)). Q3 2026 introduced a Core-Markets P25 metric, so the dollar level is a [[Series Break|series break]]. The free post does not define P25, and I read it as the 25th percentile of offers. Utility Dive calls $64.23 the average after a 4.9% rise, but LevelTen ties the 4.9% to its Continental Index and calls $64.23 a new metric, so follow LevelTen. The figure buyers care about is [[Projected Settlement Value]], and in Q4 2025 markets with many negative-PSV offers were "reaching the limits of buyers' downside tolerance" ([LevelTen Q4 2025](https://www.leveltenenergy.com/post/levelten-q4-2025-north-american-ppa-price-index-solar-prices-rise-while-wind-experiences-a-slight-decline)).

### Cost of capital and capital-heavy plants

$$
\mathrm{WACC} = g\,k_d\,(1-\tau) + (1-g)\,k_e,\qquad
\mathrm{[[Levelized Cost of Energy|LCOE]]} = \frac{\mathrm{[[Capital Recovery Factor|CRF]]}(w,n)\,K + F}{8.76\,\mathrm{CF}} + V
$$

`g` is the [[Regulatory Capital Structure|debt share]], `kd` and `ke` the costs of debt and equity, `τ` the tax rate, `K` capital cost in USD/kW, `F` fixed cost in USD/kW-yr, `V` variable cost in USD/MWh and `CF` the capacity factor. Lazard's reference case is 60% × 8% × (1 − 40%) + 40% × 12% = 7.68%, shown as 7.7% ([Lazard, p.11](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf)).

| Average LCOE, $/MWh | 4.2% WACC | 10.0% WACC | Change | Per WACC point |
|---|---:|---:|---:|---:|
| Utility solar | 53 | 83 | +57% | $5.2 |
| [[Onshore Wind Power\|Onshore wind]] | 53 | 81 | +53% | $4.8 |
| Gas combined cycle | 74 | 105 | +42% | $5.3 |
| US nuclear | 130 | 291 | +124% | $27.8 |

Nuclear is mainly a cost-of-capital problem, which is why federal loans matter so much for it. The academic record agrees on the direction: a study of 46 countries for 2009-2017 found a consistent rank order, with cost of capital rising from solar PV to onshore wind to [[Offshore Wind Power|offshore wind]] ([Steffen 2020](https://doi.org/10.1016/j.eneco.2020.104783)), and high capital costs push power systems toward fossil generation ([Hirth and Steckel 2016](https://doi.org/10.1088/1748-9326/11/11/114010)).

### Construction risk has nowhere comfortable to go

EPC margins do not fund much risk. [[Signal Energy|Signal]]'s CEO: "I can take risks and give you a nice fat price for it or you can take that risk and keep the upside." Contractors sell utilization, so a multi-[[Development Pipeline|project pipeline]] gets better pricing than a single job, and Signal scores opportunities on 15 criteria and will not bid a blind low-bid process [panelist]. Bargaining power has flipped. Scout says "We now have to pitch our projects to contractors", and data centers poach craft labor at two to three times EPC pay rates [panelists] ([NRF](https://www.projectfinance.law/publications/construction-challenges)).

A common split is for the sponsor to buy modules, transformers and batteries and leave the rest to the EPC, as rPlus does. Its 400-MW Green River solar-plus-storage project cost over $1B [panelist]. Tariff risk is the orphan. Lenders will not take it, suppliers often lack the balance sheet, and Rabobank absorbs a 1-2% capex effect in contingency before asking for sponsor support, [[Letter of Credit|letters of credit]] or contingent equity ([NRF](https://www.projectfinance.law/publications/renewables-financing-update); [NRF](https://www.projectfinance.law/publications/a-market-in-motion)). [[Cypress Creek Renewables|Cypress Creek]] says the risk ends up "in your returns" [panelist]. On gas, EPC is about 84% of the PJM monitor's combined-cycle cost ([IMM Q2 2026 §7](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf)), and the "$2,500/kW" headline refers to 20-35 MW units rather than heavy-frame plants ([Latitude](https://www.latitudemedia.com/news/the-new-landscape-for-gas-turbines/)).

### Data centers are a different credit

Data center loans are mini-perms: construction plus three or four years, then a refinancing into ABS, CMBS or private placements, with no tax equity. The product sits between project finance and commercial real estate. Hyperscaler leases paid about 100-150 bp above their corporate bonds as of 2025 ([NRF, June 11, 2025](https://www.projectfinance.law/publications/data-center-financing-structures)). Project-level DSCRs are 1.15x, and [[Apterra Infrastructure Capital|Apterra]] has gone to 1.05x on portfolios with contracted hyperscaler revenue ([NRF](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook)). A project costs at least $20M/MW [panelist], more than seven times NRG's $2.67M/MW for generation. For behind-the-meter supply, Cho treats the risk as equal to hyperscaler rent if there is a full passthrough ([NRF](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook)).

### Mapping from the Turkish market

The comparison is mine. Turkish rules come from this repo's calculation notes and were not re-read.

| Turkey | Closest US equivalent | What differs |
|---|---|---|
| PTF, one national price unless inter-zone limits bind ([EPİAŞ](https://www.epias.com.tr/wp-content/uploads/2025/03/Gun-Oncesi-Elektrik-Piyasasi-PTF-Belirleme-Yontemi.pdf)) | Hub and node [[Locational Marginal Pricing\|LMP]] | The $6/MWh basis line in the VPPA example has almost no Turkish equivalent. That line is a large part of why US lenders ask where a project settles |
| YEKDEM: YEKBED = Σ UEVM × y × [YEKF − (PTF × j)] ([Art. 18(1)](https://www.mevzuat.gov.tr/MevzuatMetin/yonetmelik/7.5.18907.pdf)) | VPPA settlement, S = (K − P) × Q | The same two-way shape, and a plant pays back when PTF × j exceeds YEKF. But the counterparty is a national scheme, the cost spreads over suppliers, and a US lender must underwrite one corporate buyer instead |
| YEKDEM support | 45Y PTC | 45Y is a one-way adder on top of the market price, funded through tax. A 45Y plant keeps the upside |
| YEKDEM entitlement | Section 6418 credit sale | A YEKDEM entitlement is not sold as an instrument, and nothing like the $47.5-49.0B US [[Transferable Tax Credit Market\|transfer market]] exists |
| Local content additions ([Art. 18(3), (4)](https://www.mevzuat.gov.tr/MevzuatMetin/yonetmelik/7.5.18907.pdf)) | Domestic content bonus | Turkey pays per kWh. The US bonus changes the credit rate, so ITC and PTC projects gain by very different amounts |
| [[Renewable Energy Resource Guarantee Certificate\|YEK-G]] | Renewable Energy Certificate | About 2.5-2.77 TL, or $0.05, on 2026-10-21, and voluntary. Pennsylvania's [[Renewable Portfolio Standard Tier\|Tier I REC]] was $29.29 |
| [[Turkish Capacity Mechanism Regulation\|Kapasite mekanizması]] ([regulation](https://www.mevzuat.gov.tr/MevzuatMetin/yonetmelik/7.5.39153.pdf)) | Hyperscaler [[Bilateral Capacity Contract\|capacity contract]] | A fixed TL budget paid by plant against a 15-year bilateral payment backed by a [[Parent Guarantee\|parent guarantee]] |

## Who Matters

| Group | Wants | Where it stands |
|---|---|---|
| Hyperscalers: [[Amazon]], [[Meta Platforms\|Meta]], [[Google]], [[Microsoft]] | Firm power on time | Run a "no-regrets" approach. One developer says some will pay almost 30% more than utilities' industrial customers can afford [panelist] ([NRF](https://www.projectfinance.law/publications/data-center-blowback)). Google paid $4.75B for [[Intersect Power]] in late December 2025 ([NRF](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook)) |
| [[NextEra Energy]] Resources | Scale, rate certainty | About 36.7 GW of backlog at Oct. 21 after 3.7 GW added in Q3, 2.4 GW of it storage. Rate hedges exceed $48B at about 4%, which it says lets it "lock in project economics at [[Power Purchase Agreement\|PPA]] execution and avoid window risk" ([Q3 release](https://www.investor.nexteraenergy.com/~/media/Files/N/NEE-IR/reports-and-fillings/quarterly-earnings/2026/Q3%202026/2026-1021%20NEEQ32026News%20Release%20vFinal.pdf); [Q3 script](https://www.investor.nexteraenergy.com/~/media/Files/N/NEE-IR/reports-and-fillings/quarterly-earnings/2026/Q3%202026/Q3%202026%20Earnings%20Script_VF.pdf)) |
| [[Vistra]], NRG, [[Constellation Energy\|Constellation]], [[Talen Energy\|Talen]] | Long contracts on existing and new metal | Vistra has 44 GW and a 1.2-GW Amazon PPA at Comanche Peak from 2027 ([Utility Dive, Aug. 10, 2026](https://www.utilitydive.com/news/vistra-texas-data-center-pause-comanche-amazon-earnings/827434/)). Constellation closed [[Calpine]] Jan. 7, and NRG bought 13 GW from [[LS Power]] ([IMM §7](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf)) |
| Brookfield | Contracted scale, then recycling | Over $1T of assets and $672B of fee-bearing capital at Q2 ([BAM](https://bam.brookfield.com/press-releases/brookfield-asset-management-announces-record-second-quarter-results)). About $12B of financings in the quarter, and about 2,100 MW sold to its [[Northview Energy\|Northview]] platform ([BEP](https://bep.brookfield.com/sites/brookfield-bep-v2/files/Brookfield-BEP-IR-V2/2026/Q2/q2-2026-press-release-7-30-26.pdf)) |
| [[Blackstone]] | Utility and [[Data Center\|data center]] exposure | [[TXNM Energy\|TXNM]] ($11.5B), [[Invitium]] with [[PPL Corporation\|PPL]] (sites for up to 14 GW and reservations for more than 5 GW of turbines) ([Utility Dive, Aug. 10, 2026](https://www.utilitydive.com/news/ppl-blackstone-joint-venture-secures-5-gw-of-gas-turbines-for-data-centers/827408/)), and the seller in [[Aypa Power\|Aypa]] |
| [[KKR]], [[Global Infrastructure Partners\|GIP]] ([[BlackRock]]), [[EQT Corporation\|EQT]], [[Apollo Global Management\|Apollo]] | Long-duration assets, [[Private Credit\|private credit]] | GIP and EQT lead the [[AES Corporation\|AES]] deal. KKR's October letter sizes AI infrastructure capex at about $7.6-8T through 2030 and asks whether capital is "in the right form" ([KKR](https://www.kkr.com/insights/in-brief-let-there-be-compute)) |
| Banks | Fee flow, repeat sponsors | More than 100 active infrastructure lenders, and they are "short paper" at record volume [panelist]. [[JPMorgan Chase\|JPMorgan]]'s minimum [[Tax Equity\|tax equity]] ticket is $200-300M, and [[Rabobank]] finds a [[Final Hold\|final hold]] under $75M hard to justify ([NRF](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook); [NRF](https://www.projectfinance.law/publications/renewables-financing-update)). Banks run sector buckets, and desks choose the deals that pay most for their time |
| Private credit | Spread, speed | Almost all of [[Crux]]'s 2025 debt transactions reaching term sheet were with non-bank lenders ([Crux, Jan. 30, 2026](https://www.crux.com/blog/navigating-debt-capital-markets-in-2026-a-roundtable-with-cruxs-lending-experts)). Pricier than banks, faster to close |
| Tax credit buyers | Lower cash tax at low risk | Financials and energy lead. Yearly liability across the buyer universe is about $280B, absorption about $45-60B ([Crux](https://www.crux.com/blog/tax-credit-investors-need-to-know-in-h2-2026)) |
| Platforms and data vendors: Crux, Reunion, [[LevelTen Energy\|LevelTen]] | Transaction flow | They sell products in the markets they measure, so read their forecasts as vendor views |
| EPCs and contractors | Utilization, low risk | Choosing among clients. See the construction section above |
| [[US Department of Energy\|DOE]] [[Office of Energy Dominance Financing]] | Nuclear and grid | $5B to Constellation and $4.2B to Vistra (both conditional), up to $1.9B for [[Duane Arnold Restart\|Duane Arnold]] (closed), and $17.5B for [[AP1000]] long-lead items (committed) ([POWER](https://www.powermag.com/doe-offers-constellation-up-to-5b-loan-for-1-1-gw-of-nuclear-uprates-at-eight-plants/); [NextEra](https://www.investor.nexteraenergy.com/~/media/Files/N/NEE-IR/reports-and-fillings/quarterly-earnings/2026/Q3%202026/2026-1021%20NEEQ32026News%20Release%20vFinal.pdf); [BEP](https://bep.brookfield.com/sites/brookfield-bep-v2/files/Brookfield-BEP-IR-V2/2026/Q2/q2-2026-press-release-7-30-26.pdf)) |
| State regulators | Ratepayer protection | Treat holding-company leverage as a ratepayer issue. New Mexico undid a fund-level step. California's [[CPUC Interim Rule 30\|Interim Rule 30]] lets [[Large Load\|large loads]] prepay [[Pacific Gas and Electric\|PG&E]] with no guarantee of refund [panelist] ([NRF](https://www.projectfinance.law/publications/data-center-blowback)) |

### Who pays whom

| Payer | Payee | For | Size or term |
|---|---|---|---|
| Corporate tax buyers | Project owners | Credits at $0.913 and $0.930 | $47.5-49.0B tracked for 2026 |
| Tax equity and [[Preferred Equity\|preferred equity]] | Partnerships | Credits, cash, [[Basis Step-Up\|step-up]] | $46.3B projected, including $7.4B preferred and $28.8B hybrid. This overlaps with transfers because hybrids sell credits |
| Hyperscalers | [[Independent Power Producer\|IPPs]] | Capacity and energy | NRG: 15-year minimum, parent guaranteed |
| Hyperscalers | Nuclear owners | 20-year output | Vistra-Amazon 1.2 GW from 2027, Vistra-Meta 2.1 GW plus uprates, Constellation-Meta Clinton ([Utility Dive](https://www.utilitydive.com/news/meta-nuclear-deal-oklo-vistra-terrapower-ai-data-centers/809215/)) |
| Utilities or load | Storage owners | Tolls | Usually 15+ years |
| Corporates | Wind and solar projects | VPPA settlement and [[Renewable Energy Certificate\|RECs]] | Offers at $64.23 solar, $68.27 wind |
| Sponsors | Banks, private credit | Spread plus fees | About $260B of North American [[Project Finance\|project finance]] in 2025 |
| Sellers | Insurers | Tax credit cover | A growing share of policies price at 5%+ ([Crux](https://www.crux.com/blog/2026-mid-year-market-intelligence-report-5-takeaways-for-clean-energy-developers)) |

Headlines overstate exposure. Aypa is $7B of [[Enterprise Value|enterprise value]], $3B of equity and about $420M to [[Brookfield Renewable]] itself ([BEP](https://bep.brookfield.com/sites/brookfield-bep-v2/files/Brookfield-BEP-IR-V2/2026/Q2/q2-2026-press-release-7-30-26.pdf)). AES is $33.4B of enterprise value and $10.7B of equity.

### Where incentives collide

Hyperscalers set a price others cannot match, because the power is a small part of their investment: "They are putting 10 times the capital inside those data center shells that we are putting into the power outside" [panelist] ([NRF](https://www.projectfinance.law/publications/data-center-blowback)). Regulators fear stranded 30- to 60-year assets built for a single site. Lenders see size and repeat business as protection, and Rabobank's Hutton concedes that this leaves good small developers struggling. Vendors want volume, so LevelTen's advice that buyers should move now comes from a firm that sells the transaction.

## Where the Money Is

| Pool | Scale | Who keeps it |
|---|---|---|
| The credit discount | About $4B a year: $47.5-49.0B at about 8.7 cents, if those are face values (my arithmetic) | Buyers, less insurance and platform fees |
| Build at 11-12%, sell at 7-8% | $35.4M or $177/kW on my 200-MW deal, valuing equity flows at 7.5%. At 9% it is $93/kW | Developers who reach operation with clean contracts |
| Firm capacity for data centers | $3.2B at a 12-15% pretax unlevered target for NRG. Lotus has signed a multi-billion-dollar gas contract [panelist] | [[Independent Power Producer\|IPPs]] with sites, turbines and credit |
| Existing gas | Bought at $727-1,613/kW against about $2,670/kW to build new | Owners of metal bought before the repricing |
| Contracted storage | [[Aypa Power\|Aypa]] at about $1,080/kW across 6.5 GW operating, building or contracted (my arithmetic, and not all of it is built) | Platforms with long tolls |
| [[Powered Land\|Powered land]] | [[Google]] paid $4.75B for [[Intersect Power\|Intersect]]. [[EnCap Energy Transition\|EnCap]] prefers powered-land developers to data centers, and [[AES Corporation\|AES]] now markets "powered land solutions" ([NRF](https://www.projectfinance.law/publications/ma-current-market-conditions); [AES](https://www.aes.com/investors)) | Sponsors who control a site, a queue position and a credible power plan |
| Asset management | Infrastructure funds grew from about $5B to $1.8T of assets over the past few decades [panelist]. [[Brookfield Asset Management\|BAM]] raised $163B in 12 months | Managers, through fees |
| Rate hedges | [[NextEra Energy\|NextEra]]'s $48B at about 4% against my 4.65-4.80% swap estimate is about $310-380M a year if fully used | Scale players |
| Federal loans | About $28/MWh per [[Weighted Average Cost of Capital\|WACC]] point on nuclear in [[Lazard]]'s table | Sponsors who win a loan |

The figure I find most striking is the gap between the second row and the market's behavior. My model says a clean operating asset is worth about 1.7 times its equity cost at a 7.5% yield, which should make recycling easy. Yet [[Blackstone]] sold Aypa to a peer, Brookfield sells assets to its own [[Northview Energy|Northview]] platform, and M&A panelists say IRR-driven buyers have replaced those who once paid outlier bids. A contracted platform clears because it behaves like infrastructure. I found no public benchmark for [[Ready-to-Build Project|ready-to-build]] or operating-asset prices in $/kW, so this row is modeled, not observed.

| Deal | $/kW | Status |
|---|---:|---|
| [[Vistra]]-Cogentrix | 727 | Open at the monitor's cut-off |
| NRG-[[LS Power]] | 923 | Closed Jan. 30, 2026 |
| [[Constellation Energy\|Constellation]]-[[Calpine]] ($26.6B, 27 GW) | 985 | Closed Jan. 7, 2026 |
| LS Power, Constellation divestiture | 1,142 | Per the monitor |
| [[Talen Energy\|Talen]]-Caithness | 1,190 | Per the monitor |
| Talen-[[Energy Capital Partners\|ECP]] | 1,327 | Closed June 15, 2026 |
| Blackstone-Hill Top ($1.0B, 620 MW) | 1,613 | Open at the monitor's cut-off |
| New build: NRG 1.2 GW, Texas | about 2,670 | Terms not final at Aug. 4 |

Source: [IMM Q2 2026 §7](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf). A new build costs more than twice most of these.

The money is thin in merchant [[Electric Reliability Council of Texas|ERCOT]] storage, in distributed generation platforms, many of them stranded, and in pipelines. "Bragawatts" have given way to carrying-cost discipline, and mid- and early-stage assets trade slowly [panelists] ([NRF](https://www.projectfinance.law/publications/construction-challenges); [NRF](https://www.projectfinance.law/publications/ma-current-market-conditions)). A sound project can also fall below a lender's mandate purely on size, which is why developers are pooling projects into holdco structures ([Crux](https://www.crux.com/blog/clean-energy-financing-in-2026)).

## State of Play

Four shifts define the period since 2024. Wind and solar credits got an end date. Long rates rose while the market expected them to fall. Data centers replaced the corporate [[Renewable Energy Certificate|REC]] buyer at the margin. Trade policy became a recurring capex shock. Lenders held spreads flat through all of it, so the repricing has come through equity returns, [[Power Purchase Agreement|PPA]] prices and diligence.

### Rates

| Date | [[Secured Overnight Financing Rate\|SOFR]] | 3-mo | 2-yr | 10-yr | 20-yr | 30-yr |
|---|---:|---:|---:|---:|---:|---:|
| July 31, 2024 | n/a | 5.41 | 4.29 | 4.09 | 4.44 | 4.35 |
| Sept. 30, 2025 | n/a | 4.02 | 3.60 | 4.16 | 4.71 | 4.73 |
| Jan. 30, 2026 | n/a | 3.67 | 3.52 | 4.26 | 4.82 | 4.87 |
| June 30, 2026 | 3.63 (early June) | 3.87 | 4.14 | 4.44 | 4.93 | 4.91 |
| Oct. 1, 2026 | n/a | 4.17 | 4.78 | 5.24 | 5.64 | 5.61 |
| **Oct. 30, 2026** | **3.94 (Oct. 29)** | 4.16 | 4.56 | **4.94** | **5.34** | 5.31 |

[[US Department of the Treasury|Treasury]] par yields in percent ([Treasury](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value_month=202610)). [[Federal Reserve|The Fed]]'s 25 bp increase to 3.75-4.00% took effect Sept. 17, and it held on Oct. 28 by 10-2, with Cook and Hammack preferring another hike ([Federal Reserve](https://www.federalreserve.gov/monetarypolicy/openmarket.htm); [FOMC](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261028a.htm)). In January the consensus was that rates would fall once a new chair took office in May ([NRF](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook)). The 20-year has instead risen 52 bp since Jan. 30, after a peak 82 bp higher on Oct. 1. That is the largest forecast miss I can find in the sector this year. [[U.S. Bank|US Bank]]'s Keller said in October that keeping capex balanced is "a little more challenging with rates going higher as quickly as they have" ([Utility Dive, Oct. 5, 2026](https://www.utilitydive.com/news/rising-interest-rates-utility-financing-us-bank/832131/)). Developers use more deal-contingent hedges and swaptions ([NRF](https://www.projectfinance.law/publications/renewables-financing-update)).

### PPA prices (LevelTen offers)

| Quarter | Solar change | Wind change | Note |
|---|---:|---:|---|
| Q4 2025 | +3.2% | −1% | About +9% for the year on both |
| Q1 2026 | +4.6% | about +8% | Solar +13% y/y, wind about +24% y/y |
| Q2 2026 | −4.8% | +5.5% | [[First Solar\|First solar]] fall in two years, −1.8% excluding [[California Independent System Operator\|CAISO]] |
| Q3 2026 | +4.9% | −0.1% | Solar +6% y/y, wind +13.8% y/y |

Sources: [Q4](https://www.leveltenenergy.com/post/levelten-q4-2025-north-american-ppa-price-index-solar-prices-rise-while-wind-experiences-a-slight-decline), [Q1](https://www.leveltenenergy.com/post/levelten-north-american-ppa-price-index-q1-2026), [Q2](https://www.leveltenenergy.com/post/levelten-north-american-ppa-price-index-q2-2026), [Q3](https://www.leveltenenergy.com/post/levelten-north-american-ppa-price-index-q3-2026), [Utility Dive, Oct. 21, 2026](https://www.utilitydive.com/news/tariffs-solar-wind-ppa-prices-levelten/833598/).

The latest print, on Oct. 20, is Core-Markets P25 solar at **$64.23/MWh** and wind at **$68.27/MWh**. The [[Section 232 of the Trade Expansion Act|Section 232]] tariffs drove Q3, and analysis cited by [[LevelTen Energy|LevelTen]] shows imported module prices up more than 40%. LevelTen's [[Sarah Wolf]] says the tariffs could add $3-7/MWh and more than half of solar modules have repriced. Early no-credit data shows some developers at +40-50%, and [[Electric Reliability Council of Texas|ERCOT]] at +120%, or +$66.21/MWh ([LevelTen](https://www.leveltenenergy.com/post/beyond-the-cliff-preparing-your-ppa-strategy-before-the-tax-credit-window-closes)).

Corporate demand was a record 29.5 GW in 2025 on [[BloombergNEF|BNEF]]'s count, with unique buyers down 51% to 33. [[Meta Platforms|Meta]] and [[Amazon]] took 20.4 GW, including 4.7 GW of nuclear ([Utility Dive](https://www.utilitydive.com/news/corporate-clean-energy-procurement-ppa-meta-amazon-google/812591/)). [[Corporate Energy Buyers Association|CEBA]] counts 27.3 GW, and more than 13 GW so far in 2026 by late spring ([LevelTen, May 27, 2026](https://www.leveltenenergy.com/post/five-takeaways-from-ceba-summit-2026)).

### Tax credit market

| Measure | Reading |
|---|---|
| Transfers, 2026 tracking | $47.5-49.0B, +13-18% on $42.0B |
| Largest quarter on record | $14.9B, Q2 2026 |
| Total monetization | Approaching $70B, +11% on $63B |
| [[Tax Equity\|Tax equity]] and [[Preferred Equity\|preferred equity]] | $46.3B, +17%. Preferred $7.4B from $3.0B, hybrids $28.8B |
| Average prices, 2026 | $0.913 [[Investment Tax Credit\|ITC]], $0.930 [[Production Tax Credit\|PTC]], against usual $0.920-0.925 and $0.940-0.950 |
| Legacy (non-PFE) premium | $0.015 ITC, $0.020 PTC |
| [[Investment Grade\|Investment-grade]] seller premium | About $0.015, from $0.030 in 2025 |
| PFE-exposed share | About $4B, about 20% of H1 |
| Deal terms | [[No-Fault Indemnity\|No-fault indemnity]] in 94% of deals. Change-in-law in 55%, from 12% in H1 2024. 71% of capped deals cap above 100% of price |
| Mix, H1 2026 | Solar 30% (from 35%), wind 7.5% (from 23%), solar-plus-storage 12% (from 5%), storage 7% (from 5%), §[[Clean Fuel Production Credit\|45Z]] $1.7B |
| Supply outlook | Above $75B a year through 2030, [[Crux]] forecast |

Sources: [Crux, Aug. 21](https://www.crux.com/blog/tax-credit-investors-need-to-know-in-h2-2026), [Crux, Aug. 20](https://www.crux.com/blog/2026-mid-year-market-intelligence-report-5-takeaways-for-clean-energy-developers). Data runs through H1. Crux says the Q2 fall in price reflects a broader mix of smaller, lower-quality deals rather than weak demand ([Crux, July 28](https://www.crux.com/blog/market-update-what-happened-in-the-2q2026-tax-credit-market)). Investors actively considering [[Clean Electricity Production Credit|45Y]] and [[Clean Electricity Investment Credit|48E]] projects rose to 27% from 10% in 2025, though about 70% remain selective ([Crux, Sept. 3](https://www.crux.com/blog/feoc-pfe-state-of-play-2q-2026)). Fewer than 24% of lenders would bridge §[[Advanced Manufacturing Production Credit|45X]] credits and under 15% §45Z ([Crux, July 28](https://www.crux.com/blog/market-update-what-happened-in-the-2q2026-tax-credit-market)). In 2024 and 2025, transfers ran about $32B and $42B in Crux's series, about +31% by my arithmetic. Crux has also called that +48%, so one figure is on a different basis ([Crux](https://www.cruxclimate.com/blog/cruxs-2025-market-intelligence-report-what-tax-credit-buyers-need-to-know)).

### Debt and returns

| Measure | Reading | Date |
|---|---|---|
| North American [[Project Finance\|project finance]] | About $260B across about 500 deals, +41% by dollars | 2025, Refinitiv via [[Apollo Global Management\|Apollo]]'s Cho |
| Clean greenfield debt | $59B, +12% on H2 2025. Construction about $41B, bridge about $12B, pre-[[Notice to Proceed\|NTP]] about $6B. Pacing to $143B, +19% | H1 2026 |
| Clean capex | $74B, pacing to $180B against a record $155B | H1 2026 |
| Median [[Construction Loan\|construction debt]] | $426M, up from $360M | H1 2026 |
| Lender appetite for new structures | 67% would price uncommitted transfer bridges, 79% preferred bridges with a sub-IG investor | Q2 2026 |
| Spreads and DSCRs | Unchanged | January to June 2026 |
| Unsubsidized [[Levelized Cost of Energy\|LCOE]] | Solar $40-98, wind $37-99, gas CC $51-129, [[Peaking Power Plant\|peaker]] $144-276, nuclear $175-255 | July 13, 2026 |
| [[Contract Demand\|Contracted capacity]] | Once $5-7/kW-month, now "tripled or quadrupled in most markets" [panelist] | June conference |
| [[Independent Power Producer\|IPP]] shares | Near 52-week lows; [[Vistra]] cited at $140-150 against about $220 [panelist] | Mid-June |

Sources: [NRF](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook), [Crux](https://www.crux.com/blog/clean-energy-financing-in-2026), [Crux](https://www.crux.com/blog/2026-mid-year-market-intelligence-report-5-takeaways-for-clean-energy-developers), [Lazard](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf), [NRF](https://www.projectfinance.law/publications/data-center-blowback), [NRF](https://www.projectfinance.law/publications/ma-current-market-conditions). [[Lazard]] says the 2026 new-build gas LCOE is a 15-year high ([Utility Dive](https://www.utilitydive.com/news/renewables-remain-cheapest-lcoe-rising-lazard/825443/)). "Five years ago, developers were chasing single-digit returns" says [[Cypress Creek Renewables|Cypress Creek]]'s [[Kevin Smith]] [panelist] ([NRF](https://www.projectfinance.law/publications/a-market-in-motion)). [[Energy Information Administration|EIA]]'s plan data showed 86 GW of additions for 2026, and Crux expects more than 110 GW in 2027, tapering to 98 GW in 2030 ([EIA](https://www.eia.gov/todayinenergy/detail.php?id=67205); [Crux](https://www.crux.com/blog/2026-mid-year-market-intelligence-report-5-takeaways-for-clean-energy-developers)).

### Policy and legal status

| Item | Status at Nov. 1, 2026 | Source |
|---|---|---|
| Wind and solar credits | Starts by [[Wind and Solar Construction-Start Deadline\|July 4]], 2026 generally have until end-2030. Later starts must be in service by Dec. 31, 2027 | [LevelTen](https://www.leveltenenergy.com/post/beyond-the-cliff-preparing-your-ppa-strategy-before-the-tax-credit-window-closes) |
| Storage, geothermal, hydro and others | Full rate for starts through 2033, phase-down for 2034-35 | [NRF](https://www.projectfinance.law/publications/effects-of-one-big-beautiful-bill-on-projects) |
| Construction-start test | *[[Oregon Environmental Council v. IRS]]* vacated [[IRS Notice 2025-42\|Notice 2025-42]] in full on June 6, restoring the [[Five Percent Safe Harbor\|5% safe harbor]]. The government's 60-day appeal window ended Aug. 5. As of Sept. 4, the last day for an extension motion, no notice of appeal had been filed. I found nothing later. New guidance remains possible but would have to answer the court's reasoning | [Clifford Chance, Sept. 4](https://www.cliffordchance.com/content/dam/cliffordchance/briefings/2026/09/IRS%20Notice%202025-42%20Appeal%20Deadline%20Nears.pdf); [Crux](https://www.crux.com/blog/rapid-response-implications-of-beginning-of-construction-ruling-for-wind-and-large-scale-solar) |
| 45Y rate | 3.1¢/kWh for 2026, 0.6¢ without wage compliance | [91 FR 56942](https://public-inspection.federalregister.gov/2026-18105.pdf) |
| Foreign-entity rules | In force from Jan. 1, 2026. [[IRS Notice 2026-15\|Notice 2026-15]] (Feb. 12) covers only material assistance. Safe-harbor tables are due by Dec. 31, 2026. Proposed regulations were not expected until year-end at the earliest | [P.L. 119-21](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm); [Notice 2026-15](https://www.irs.gov/pub/irs-drop/n-26-15.pdf); [Reunion, June 10](https://www.reunioninfra.com/insights/q2-2026-webinar-policy-and-clean-energy-landscape) |
| Basis | *[[Alta Wind I Owner Lessor C v. United States\|Alta Wind]]* decided July 8. Open on whether a tax-credit premium is an intangible | [Crux](https://www.crux.com/blog/what-does-the-alta-wind-decision-mean-for-clean-energy-developers-and-investors); [NRF](https://www.projectfinance.law/publications/tax-basis-issues-alta-wind-round-three) |
| Solar trade | Aug. 6 proclamation sets [[Minimum Import Price\|minimum import prices]] and a 15% tariff from Dec. 4. Commerce moved on Sept. 22 to head off import surges | [NRF](https://www.projectfinance.law/publications/polysilicon-tariffs); [NRF](https://www.projectfinance.law/publications/solar-stockpiling) |
| Grid equipment | [[Executive Order 14421\|EO 14421]] (Aug. 26, 91 FR 55995) covers foreign equipment tied to 24 countries once [[US Department of Energy\|DOE]] finds a risk, can reach installed equipment, and requires rules within 120 days. [[Norton Rose Fulbright\|NRF]]'s page tags the order differently, and the Federal Register number is 14421 | [EO 14421](https://www.govinfo.gov/content/pkg/FR-2026-08-31/pdf/2026-17843.pdf); [NRF](https://www.projectfinance.law/publications/trump-bans-more-power-equipment) |
| Inverters | [[Federal Communications Commission\|FCC]] barred some foreign inverters on July 28, updated Aug. 20 | [NRF](https://www.projectfinance.law/publications/updated-foreign-inverter-ban) |
| Wind permitting | LevelTen says [[Federal Aviation Administration\|FAA]] and DoD remain unwilling to issue determinations, and [[Pattern Energy\|Pattern]] says some still arrive. The industry has sued | [LevelTen](https://www.leveltenenergy.com/post/levelten-north-american-ppa-price-index-q3-2026); [NRF](https://www.projectfinance.law/publications/a-market-in-motion) |
| Permitting law | The [[Bipartisan American Affordability and Jobs Act]], released by Senate negotiators on Sept. 30, became Public Law 119-155 on Dec. 3, 2026. For projects that hold all their federal permits, it limits when agencies may revoke or alter a permit in effect on or after Nov. 6, 2026 (§ 1401). It also gives agencies one year for permit decisions that need no environmental review document (§ 1403(b)), and sets 30-day steps for renewable energy [[Right-of-Way\|right-of-way]] applications on federal land (§ 2213). Whether wind and solar permitting returns to regular order in practice is unresolved | [National Archives](https://www.archives.gov/federal-register/laws/current.html); [enrolled text](https://www.govinfo.gov/content/pkg/BILLS-119hr2347enr/html/BILLS-119hr2347enr.htm); [Crux](https://www.crux.com/blog/bipartisan-american-affordability-and-jobs-act-what-the-bill-would-change-for-clean-energy-permitting), on the bill |
| Foreign land reporting | [[US Department of Agriculture\|USDA]] proposed on June 25 to bring land under solar, wind and pipelines into [[Agricultural Foreign Investment Disclosure Act\|AFIDA]], cut the lease exemption from 10 years to one, and raise penalties. Comments closed Aug. 10 | [NRF, Sept. 3](https://www.projectfinance.law/publications/foreign-investors-in-some-us-projects-face-sweeping-new-disclosure-rules) |
| [[Scope 2 Emissions\|Scope 2]] | [[Science Based Targets initiative\|SBTi]] V2.0, finalized in June, has no hourly mandate but requires deliverability regions. Contracts signed before Feb. 1, 2027 keep [[Legacy Clause\|legacy treatment]]. [[Greenhouse Gas Protocol\|GHG Protocol]] revisions remain pending | [LevelTen, Sept. 29](https://www.leveltenenergy.com/post/sbtis-scope-2-clock-runs-out-february-2027); [LevelTen](https://www.leveltenenergy.com/post/levelten-north-american-ppa-price-index-q3-2026) |
| [[PJM Interconnection\|PJM]] | 2028/29 cleared at the $325/MW-day cap, 6,831 MW short. On Oct. 9 [[Federal Energy Regulatory Commission\|FERC]] rejected PJM's interim large-load and bring-your-own-capacity rules | [IMM](https://www.monitoringanalytics.com/reports/Reports/2026/IMM_Analysis_of_the_20282029_RPM_Base_Residual_Auction_Part_A_20261030.pdf); [Utility Dive](https://www.utilitydive.com/news/ferc-pjm-large-load-interconnection-iras-byonc/832716/) |

### Deals pending

| Deal | Size | Latest status |
|---|---|---|
| [[AES Take-Private\|AES take-private]], [[Global Infrastructure Partners\|GIP]] and [[EQT Corporation\|EQT]] with [[California Public Employees' Retirement System\|CalPERS]] and [[Qatar Investment Authority\|QIA]] | $15.00 a share, $10.7B equity, $33.4B [[Enterprise Value\|enterprise value]] | Holders approved June 26. Close expected late 2026 or early 2027, subject to regulators ([AES](https://www.aes.com/newsroom/aes-stockholders-approve-acquisition-global-infrastructure-partners-and-eqt-led-consortium)) |
| [[TXNM Energy\|TXNM]]-[[Blackstone]] | $11.5B | New Mexico's PRC voided a $400M stock sale on July 2 by a 2-1 vote. On July 17 the parties extended to May 2027 and estimated a first-half 2027 close. On Oct. 16, examiners declined to probe a separate [[Zimmer Partners\|Zimmer]] sale and let the companies refile ([Albuquerque Journal](https://www.abqjournal.com/business/prc-examiners-wont-probe-sale-of-txnm-stock-to-zimmer/3144251); [Albuquerque Journal](https://www.abqjournal.com/business/txnm-blackstone-extend-115-billion-sale-deadline-after-regulatory-setback/3084994)). TXNM said credit metrics could fall 80-100 bp ([Utility Dive, Sept. 14](https://www.utilitydive.com/news/blackstone-txnm-deal-faces-fresh-questions-from-new-mexico-doj/830292/)) |
| [[NextEra Energy\|NextEra]]-[[Dominion Energy\|Dominion]] | See the [[Regulation and Institutions Field Guide]] | Shareholders approved. Regulatory approvals pending at Oct. 21 ([NextEra](https://www.investor.nexteraenergy.com/~/media/Files/N/NEE-IR/reports-and-fillings/quarterly-earnings/2026/Q3%202026/2026-1021%20NEEQ32026News%20Release%20vFinal.pdf)) |
| Brookfield-[[Aypa Power\|Aypa]] | About $7B enterprise, $3B equity | Agreed July 22. About 6.5 GW operating, building or contracted, plus a pipeline above 20 GW ([Brookfield](https://bep.brookfield.com/press-releases/bep/brookfield-acquire-aypa-power-leading-north-american-battery-storage-platform)) |
| NRG hyperscaler contract | 1.2 GW, $3.2B | At Q2 results the parties were "aligned on principal commercial terms", subject to final documentation and approvals ([NRG Q2](https://www.sec.gov/Archives/edgar/data/0001013871/000101387126000018/nrgq22026ex991.htm)) |

### Dated history

- Apr. 25, 2024: final tax credit sale regulations ([NRF](https://www.projectfinance.law/publications/final-tax-credit-sale-guidance)).
- July 4, 2025: [[One Big Beautiful Bill Act|OBBBA]] signed. It cut corporate tax liabilities an estimated 20-30%, buyers paused, and investment-grade ITCs fell from $0.940 to $0.931 between H1 and H2 2025 ([Crux](https://www.cruxclimate.com/blog/cruxs-2025-market-intelligence-report-what-tax-credit-buyers-need-to-know)).
- Aug. 15, 2025: Notice 2025-42 removed the 5% test for wind and solar over 1.5 MW ([NRF](https://www.projectfinance.law/publications/new-construction-start-rules-for-wind-and-solar)).
- Jan. 7 and 30, 2026: [[Constellation Energy|Constellation]]-[[Calpine]] and NRG-[[LS Power]] closed.
- Feb. 20, 2026: the [[US Supreme Court|Supreme Court]] struck the [[International Emergency Economic Powers Act|IEEPA]] tariffs. Refunds had reached $20.6B of about $166B by May 22 ([NRF](https://www.projectfinance.law/publications/renewables-financing-update)).
- June 6, 2026: Notice 2025-42 vacated.
- July 4, 2026: wind and solar construction-start date passed.
- July 8, 2026: *Alta Wind*.
- Aug. 6 and 26, 2026: [[Proclamation 11052|polysilicon proclamation]], then EO 14421.
- Sept. 17, 2026: the Fed's rate increase took effect.
- Oct. 9, 2026: FERC rejected PJM's interim large-load rules.

### What this guide could not confirm

- Whether anything was filed in *Oregon Environmental Council* after Sept. 4, or whether Treasury has issued replacement guidance.
- Whether Treasury issued PFE ownership or effective-control proposals after late September. I found none, and my search was limited.
- Q3 results for Vistra, Constellation, NRG, [[Talen Energy|Talen]] and Brookfield. None had reported at the last filing check.
- Whether NRG's contract has been signed, and the current status of the [[AES Corporation|AES]] regulatory approvals. AES filed 8-Ks on Oct. 19 and 28 that I could not read.
- Whether Hill Top and Cogentrix have closed.
- Terms of [[KKR]]'s reported partnership with [[Energy Capital Partners|ECP]] and of Brookfield's frameworks with [[Microsoft]] and [[Google]], so none are stated here.
- An observed October [[Interest Rate Swap|20-year swap]] rate, ACP and [[Solar Energy Industries Association|SEIA]] Q3 2026 data, and any transacted no-credit PPA dataset.
- Actual VPPA terms, typical [[Engineering Procurement and Construction Contract|EPC]] [[Liquidated Damages|liquidated damages]] and contingency percentages, and [[Ready-to-Build Project|ready-to-build]] asset prices. I found no citable public source for any of them.
- VPPA derivative accounting under ASC 815, revenue puts and [[Proxy Revenue Swap|proxy revenue]] swaps, which were not researched.

## Live Debates

### How far must PPA prices rise without credits?

The case for a large rise: [[Rabobank]] research says 30-50% or more. Camelot has a 200-MW solar case moving from $40-45 to the mid-to-high $60s. [[Cypress Creek Renewables|Cypress Creek]] has $60 in [[Midcontinent Independent System Operator|MISO]] going to $85-90 ([NRF](https://www.projectfinance.law/publications/a-market-in-motion); [Utility Dive, July 2, 2026](https://www.utilitydive.com/news/rising-ppa-prices-anticipated-as-clean-energy-tax-credits-phase-out/824386/)). The case for less: [[Pattern Energy|Pattern]]'s [[Hunter Armistead]] says "not that much", because removing tax structuring lowers costs and [[Weighted Average Cost of Capital|WACC]] is "overstated by more than 150 basis points". He sees [[Interconnection|interconnection]] and grid upgrades as the real cost ([NRF](https://www.projectfinance.law/publications/a-market-in-motion)).

My read: my model gives +48% from a 40% [[Investment Tax Credit|ITC]] and +32% from a 30% ITC, so part of this argument is about which credit is being removed. [[LevelTen Energy|LevelTen]]'s +$66.21 in [[Electric Reliability Council of Texas|ERCOT]] exceeds what any credit is worth here, about $18-25/MWh, so it probably reflects scarcity or risk pricing in a thin sample. Armistead's WACC point can be tested: 150 bp at about $5 per point is about $7.5/MWh, which is real but does not close a $25 gap.

### Is the phase-down good for the industry?

All five CEOs and bankers on one panel agreed it would force discipline. Armistead: "I can't put enough exclamation points on agree" ([NRF](https://www.projectfinance.law/publications/a-market-in-motion)). The caution comes from the same panel. Cypress Creek's Smith sees an affordability case for credits, and [[Bluestar Energy Capital|Bluestar]]'s [[Declan Flanagan]] warns that capex inflation may reset power above $100/MWh, a level ratepayers have not absorbed. [[Crux]] frames the change as a shift "from the taxpayer to the ratepayer" ([Utility Dive](https://www.utilitydive.com/news/rising-ppa-prices-anticipated-as-clean-energy-tax-credits-phase-out/824386/)).

My read: sponsors holding 170 GW of [[Safe-Harbored Pipeline|safe-harbored capacity]] can afford to welcome scarcity. Their agreement is real and it is also self-interested.

### Is AI load real enough to underwrite?

For: hyperscalers have announced $750B of 2026 capex per one panelist, and only six hands went up when a conference was asked whether [[Data Center|data center]] growth would slow ([NRF](https://www.projectfinance.law/publications/ma-current-market-conditions); [NRF](https://www.projectfinance.law/publications/data-center-blowback)). Against: a panelist cited, without attribution, a statistic that nearly 40% of data center projects this year would be canceled or delayed. [[KKR]] notes AI-linked debt is already about 6.3% of US [[Investment Grade|investment grade]]. [[CoreWeave]]-tenant paper sold at [[Secured Overnight Financing Rate|SOFR]]+325-425 bp, [[Oracle]]-linked loans moved from about SOFR+250 toward +350, and the first $38B Oracle-linked loan was hard to place ([NRF](https://www.projectfinance.law/publications/data-center-blowback); [KKR](https://www.kkr.com/insights/in-brief-let-there-be-compute); [NRF](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook); [NRF](https://www.projectfinance.law/publications/renewables-financing-update)).

My read: this debate, the behind-the-meter debate and the short-contract debate below are one debate. If demand holds, weak terms do not matter. If it does not, what matters is who holds term, collateral and residual value, and a sponsor with a [[Parent Guarantee|parent guarantee]] is far better placed than a speculative powered-land seller.

### Why are IPP valuations weak when demand is booming?

Three explanations compete. New assets do not face the same policy risk as existing ones, per Lotus's [[Himanshu Saxena]] ([NRF](https://www.projectfinance.law/publications/ma-current-market-conditions)). Policy limits scarcity upside on existing plants, through [[PJM Interconnection|PJM]]'s cap, [[Federal Energy Regulatory Commission|FERC]] and state action, though [[Jefferies]] read FERC's Oct. 9 rejection as positive for [[Independent Power Producer|IPPs]] ([Utility Dive](https://www.utilitydive.com/news/ferc-pjm-large-load-interconnection-iras-byonc/832716/)). And near-term power is soft: [[Vistra]] said soft 2026 wholesale prices were no surprise, with load connecting in 2027-28 ([Utility Dive](https://www.utilitydive.com/news/vistra-texas-data-center-pause-comanche-amazon-earnings/827434/)). The share price evidence here dates from mid-June, so check it against the Q3 prints.

### Can behind-the-meter gas be financed?

Yes: [[MUFG]] says almost all its US power MDs have closed a gas deal, often on reciprocating engines or fuel cells. [[Apterra Infrastructure Capital|Apterra]] treats a full passthrough as rent-equivalent risk ([NRF](https://www.projectfinance.law/publications/renewables-financing-update); [NRF](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook)). Not so fast: Lotus says of a 99.9% availability demand, "We are talking numbers that a standalone power plant simply cannot provide" ([NRF](https://www.projectfinance.law/publications/ma-current-market-conditions)). [[Fluence Energy|Fluence]]'s CEO says hyperscalers choosing gas for capacity "are not yet well educated about storage", though he sells storage ([NRF](https://www.projectfinance.law/publications/battery-gold-rush)). Cracked turbines and diesel episodes are reported ([Latitude](https://www.latitudemedia.com/news/cracks-ai-race-for-onsite-gas-power/)). Lotus's first gas contract took 15 months, the first six spent on physical architecture.

### Are short hyperscaler contracts bankable?

No, say sponsors: "I don't think five years is financeable." Maybe, with backing: [[Goshe Energy Storage|Goshe]]'s CEO finds a hyperscaler stands behind term sheets for long enough "to get your capital returned", and a $100M [[Letter of Credit|letter of credit]] was agreed readily. [[Norton Rose Fulbright|NRF]]'s moderator worries that collateral covers only one or two years of revenue ([NRF](https://www.projectfinance.law/publications/battery-gold-rush)).

### Is merchant financeable at all?

Banks say largely no. Equity is taking it anyway. [[Nomura]]'s Kumar says data centers have made the market "long power", and Saxena points out that a contracted solar deal with a $30 [[Power Purchase Agreement|PPA]] and a $90 forecast tail is also merchant risk in another form ([NRF](https://www.projectfinance.law/publications/ma-current-market-conditions)).

My read: both sides are right. Banks refuse explicit [[Merchant Storage|merchant exposure]] while long-dated equity takes it implicitly through tails that forecasters have raised. In my model, moving the tail from $45 to $90 lowers the PPA by only $3.56, so a developer bidding on a rich tail gains less than it thinks and carries the whole risk.

### FEOC: navigable or a trap?

Navigable: [[Linea Energy|Linea]]'s CEO calls it "uncertain but navigable", about $4B of exposed credits closed in H1, and an NRF audience poll put [[Prohibited Foreign Entity|FEOC]] below interconnection, permitting and labor as a concern ([NRF](https://www.projectfinance.law/publications/a-market-in-motion); [Crux](https://www.crux.com/blog/tax-credit-investors-need-to-know-in-h2-2026); [NRF](https://www.projectfinance.law/publications/data-center-blowback)). A trap: [[Spearmint Energy|Spearmint]] says of cell makers, "Each said it is FEOC compliant, but none of them is" ([NRF](https://www.projectfinance.law/publications/battery-gold-rush)). [[JPMorgan Chase|JPMorgan]] will not represent FEOC status for lack of guidance, Rabobank has open questions about a cooperative's depositors, and Armistead's biggest fear is US banks being treated as prohibited entities ([NRF](https://www.projectfinance.law/publications/renewables-financing-update); [NRF](https://www.projectfinance.law/publications/a-market-in-motion)).

My read: the poll is partly an artifact of timing. Most financings still use legacy credits, so the real test arrives when those run out. Read the PFE-exposed share as it rises through 25%, and read it against [[US Department of the Treasury|Treasury]]'s Dec. 31 deadline.

### Who should bear transfer price and basis risk?

[[U.S. Bank|US Bank]]'s [[Jon Peeples]] argues that [[Tax Equity|tax equity]] certainty is worth paying for. Crux counters that [[Preferred Equity|preferred equity]] is a competitive source for §[[Clean Electricity Investment Credit|48E]], because investors with less ownership are less PFE-exposed ([NRF](https://www.projectfinance.law/publications/renewables-financing-update); [Crux, Aug. 18](https://www.crux.com/blog/takeaways-from-clean-energy-finance-h12026)). *[[Alta Wind I Owner Lessor C v. United States|Alta Wind]]* left open whether a tax-credit premium is an intangible ([NRF](https://www.projectfinance.law/publications/tax-basis-issues-alta-wind-round-three)). Crux's reading is that the durable lesson is evidentiary: a [[Basis Step-Up|step-up]] backed by facility-specific comparables holds up ([Crux](https://www.crux.com/blog/what-does-the-alta-wind-decision-mean-for-clean-energy-developers-and-investors)).

### Sign the PPA now or later?

Later: Apex's Ken Young, as quoted above, while costs are still moving ([NRF](https://www.projectfinance.law/publications/construction-challenges)). Now: LevelTen says buyers should move and that "PPAs are often a prerequisite for project financing", but LevelTen sells this transaction ([LevelTen](https://www.leveltenenergy.com/post/levelten-north-american-ppa-price-index-q3-2026)). Both can hold. Sponsors want price flexibility, buyers want contracts signed before the Feb. 1, 2027 [[Science Based Targets initiative|SBTi]] date, and whoever holds the scarcer asset will set the timing.

### Hourly matching

For: [[Clean Air Task Force|CATF]]'s Wilson Ricks says corporate claims under today's rules "consistently outrun the more modest reality" ([Utility Dive, Apr. 6, 2026](https://www.utilitydive.com/news/greenhouse-gas-protocol-changes-accounting-methodology/814023/)). Against: [[Hourly Matching|hourly matching]] drew heavy pushback in the Q4 2025 consultation, and SBTi left it out while still narrowing deliverability ([LevelTen](https://www.leveltenenergy.com/post/sbtis-scope-2-clock-runs-out-february-2027)). For finance, the question is whether hybrids and storage earn a premium. [[BloombergNEF|BNEF]] says the proposal is already pushing hybrids ([Utility Dive](https://www.utilitydive.com/news/corporate-clean-energy-procurement-ppa-meta-amazon-google/812591/)).

### Will tariff-driven manufacturing last?

Every panelist asked said no: "We are seeing a transient build-out" (Flanagan) ([NRF](https://www.projectfinance.law/publications/a-market-in-motion)). Fluence is building a US supply chain "down to the mining of minerals" and takes the other side of [[GridStor]]'s bet on cell catch-up ([NRF](https://www.projectfinance.law/publications/battery-gold-rush)). Lender appetite favors the skeptics so far: fewer than 24% would bridge §[[Advanced Manufacturing Production Credit|45X]] credits.

## What Practitioners Watch

Four clocks run together: the long end of the rate curve, the credit runway to end-2030, tariff and foreign-entity rule dates, and the AI capex and credit cycle.

### Indicators with current readings

The thresholds are my judgment.

| Indicator | Latest | Worth noticing at | Why |
|---|---|---|---|
| [[20-Year US Treasury Yield\|20-year Treasury]] | 5.34%, Oct. 30 | Above 5.5% or below 5.0% | About $2.6/MWh per 100 bp on solar, more on capital-heavy nuclear |
| [[Investment Tax Credit\|ITC]] average price | $0.913, H1 2026 | Under $0.90 | The uncovered bridge assumption starts to bind |
| PFE-exposed share and premium | About 20%, $0.015 | Above 25% and $0.02 | [[US Department of the Treasury\|Treasury]] guidance or a shrinking legacy pool shows up here first |
| No-credit offers | Early data only | Routine quotes in [[LevelTen Energy\|LevelTen]] commentary | Start of repricing, likely 2027 |
| Post-Dec. 4 index print | Not yet | Jan. 2027 | Shows who absorbs the tariffs, against LevelTen's $3-7/MWh |
| First signed capacity contracts | NRG not final at Aug. 4 | Term under 15 years | Term, [[Parent Guarantee\|parent guarantee]] and capacity share set the template |
| Lender terms | Flat, January to June | Any public move | Nothing moved through tariffs and [[Prohibited Foreign Entity\|FEOC]], so a change would be real information |
| Hung AI paper, bank buckets | Some near limits | Limits reaching power | The channel from an AI credit event into power [[Project Finance\|project finance]] |

### Recurring data

| Item | Release | Source |
|---|---|---|
| Treasury curve, [[Secured Overnight Financing Rate\|SOFR]], [[Federal Reserve\|FOMC]] statements | Daily, daily, eight a year | [Treasury](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value_month=202610); [NY Fed](https://markets.newyorkfed.org/api/rates/secured/sofr/last/3.json) |
| Tax credit market | [[Crux]] quarterly updates, annual and mid-year reports. Reunion's [[Independent Market Monitor\|Market Monitor]], with more than 350 verified transfers above $30B | [Crux](https://www.crux.com/reports/2026-mid-year-market-intelligence-report); [Reunion](https://www.reunioninfra.com/resources/reunion-market-monitor) |
| [[Power Purchase Agreement\|PPA]] and storage offers | LevelTen quarterly. Recent releases Jan. 27, Apr. 14, July 21 and Oct. 20 | [LevelTen](https://www.leveltenenergy.com/post/levelten-north-american-ppa-price-index-q3-2026); [storage](https://www.leveltenenergy.com/post/q4-2025-north-america-storage-pricing-report) |
| Corporate demand | [[BloombergNEF\|BNEF]] in February, [[Corporate Energy Buyers Association\|CEBA]]'s tracker | [Utility Dive](https://www.utilitydive.com/news/corporate-clean-energy-procurement-ppa-meta-amazon-google/812591/); [LevelTen](https://www.leveltenenergy.com/post/five-takeaways-from-ceba-summit-2026) |
| Cost benchmarks | [[Lazard LCOE+]], annual (19th edition, July 13, 2026) | [Lazard](https://lazard.com/news-announcements/lazard-releases-2026-levelized-cost-of-energyplus-report-pr/) |
| Build and queue | [[Monthly Electric Generator Inventory\|EIA-860M]] and [[Electric Power Monthly]]. [[Lawrence Berkeley National Laboratory\|LBNL]] Queued Up (June) and Utility-Scale Solar (October) | [EIA](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_01); [LBNL](https://eta-publications.lbl.gov/sites/default/files/2026-06/queued_up_2026_edition.pdf) |
| Supply chain | [[GE Vernova]] backlog plus slots, 122 GW at Q3 against a 130 GW year-end target. [[First Solar]] bookings | [GE Vernova](https://www.sec.gov/Archives/edgar/data/0001996810/000199681026000162/gev3q2026form8-k10282026.pdf) |
| Lender and sponsor read-throughs | [[Norton Rose Fulbright\|NRF]]'s January and June panels, Project Finance NewsWire | [NRF](https://www.projectfinance.law/publications/) |
| Company tells | [[NextEra Energy\|NextEra]] backlog and hedge book, Brookfield PPA megawatts and recycling proceeds | [NextEra](https://www.investor.nexteraenergy.com/~/media/Files/N/NEE-IR/reports-and-fillings/quarterly-earnings/2026/Q3%202026/Q3%202026%20Earnings%20Script_VF.pdf); [BEP](https://bep.brookfield.com/sites/brookfield-bep-v2/files/Brookfield-BEP-IR-V2/2026/Q2/q2-2026-press-release-7-30-26.pdf) |

### Calendar

| Date | Event | Why it matters | Source |
|---|---|---|---|
| Nov. 2026 | Midterm elections, [[PJM Interconnection\|PJM]] [[Load Adjustment\|large load adjustment]] | Politics of data centers and affordability | [NRF](https://www.projectfinance.law/publications/data-center-blowback); [PJM](https://insidelines.pjm.com/pjm-kicks-off-annual-process-of-vetting-large-load-requests/) |
| Nov. 4, 2026 | [[Brookfield Renewable]] Q3 | PPAs, recycling, [[Aypa Power\|Aypa]] | [BEP](https://bep.brookfield.com/press-releases/bep/brookfield-renewable-host-third-quarter-2026-results-conference-call) |
| Nov. 6, 2026 | [[Brookfield Asset Management\|BAM]] Q3 | Fundraising, AI strategy | [BAM](https://bam.brookfield.com/press-releases/brookfield-asset-management-host-third-quarter-2026-results-conference-call) |
| Dec. 3, 2026 | Permitting bill approved as Public Law 119-155 | Schedule and revocation risk (§§ 1401 to 1403) | [National Archives](https://www.archives.gov/federal-register/laws/current.html); [enrolled text](https://www.govinfo.gov/content/pkg/BILLS-119hr2347enr/html/BILLS-119hr2347enr.htm) |
| Dec. 4, 2026 | Polysilicon [[Minimum Import Price\|minimum import prices]] and 15% tariff | $3-7/MWh on solar PPAs per LevelTen | [NRF](https://www.projectfinance.law/publications/solar-stockpiling); [Utility Dive](https://www.utilitydive.com/news/tariffs-solar-wind-ppa-prices-levelten/833598/) |
| Dec. 8-9, 2026 | FOMC | Two members preferred a hike in October | [Federal Reserve](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm) |
| Dec. 15 and 22, 2026 | PJM auction closes, results | 2029/30 capacity price, cap in force | [PJM](https://insidelines.pjm.com/ferc-approves-capacity-auction-price-collar-to-next-two-capacity-auctions/) |
| Dec. 2026 | [[Electric Reliability Council of Texas\|ERCOT]] audit target | Texas [[Data Center\|data center]] pause | [RTO Insider](https://www.rtoinsider.com/140296-batch-zero-timing-endangered-by-abbotts-call-for-audit/) |
| Dec. 24, 2026 | [[US Department of Energy\|DOE]] rules on foreign grid equipment | Scope, white list, rip-and-replace risk | [NRF](https://www.projectfinance.law/publications/trump-bans-more-power-equipment) |
| Dec. 31, 2026 | Treasury safe-harbor tables, and PFE proposals "year-end at the earliest" | Credit discounts, insurance availability | [P.L. 119-21](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm); [Reunion](https://www.reunioninfra.com/insights/q2-2026-webinar-policy-and-clean-energy-landscape) |
| Late 2026 or early 2027 | [[AES Corporation\|AES]] close | [[Take-Private\|Take-private]] precedent | [AES](https://www.aes.com/newsroom/aes-stockholders-approve-acquisition-global-infrastructure-partners-and-eqt-led-consortium) |
| Jan. 2027 | LevelTen Q4 index, NRF cost-of-capital panel | First read after Dec. 4, and the lender terms this guide relies on | [LevelTen](https://www.leveltenenergy.com/post/levelten-north-american-ppa-price-index-q3-2026); [NRF](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook) |
| Jan. 26-27, 2027 | First 2027 FOMC | Rate path | [Federal Reserve](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm) |
| Feb. 1, 2027 | [[Science Based Targets initiative\|SBTi]] legacy procurement cutoff | Corporate PPA rush or lull | [LevelTen](https://www.leveltenenergy.com/post/sbtis-scope-2-clock-runs-out-february-2027) |
| Mar.-May 2027 | [[Reliability Backstop Procurement\|PJM backstop]] window, results May 10, 2030/31 auction opens May 12 with no approved collar | First uncollared price [[Signal Energy\|signal]] | [PJM](https://insidelines.pjm.com/ferc-approves-capacity-auction-price-collar-to-next-two-capacity-auctions/) |
| May 2027 | [[TXNM Energy\|TXNM]]-[[Blackstone]] extended deadline | State review of fund ownership | [Albuquerque Journal](https://www.abqjournal.com/business/txnm-blackstone-extend-115-billion-sale-deadline-after-regulatory-setback/3084994) |
| Dec. 31, 2027 | Placed-in-service limit for later wind and solar starts | A "bulge" of completion risk | [LevelTen](https://www.leveltenenergy.com/post/beyond-the-cliff-preparing-your-ppa-strategy-before-the-tax-credit-window-closes); [NRF](https://www.projectfinance.law/publications/a-market-in-motion) |
| Feb. 1, 2028 | SBTi V2.0 fully in effect | Deliverability | [LevelTen](https://www.leveltenenergy.com/post/sbtis-scope-2-clock-runs-out-february-2027) |
| Dec. 31, 2030 | Practical end of the safe-harbor window | Flanagan calls it the transition year | [NRF](https://www.projectfinance.law/publications/a-market-in-motion) |

## Common Misconceptions

Most errors here treat a headline number as the economic number. The six questions in the Short Version catch nearly all of them.

1. "[[LevelTen Energy|LevelTen]] is the [[Power Purchase Agreement|PPA]] price." It reports offers, and its dollar series changed in Q3 2026 ([LevelTen](https://www.leveltenenergy.com/post/levelten-north-american-ppa-price-index-q3-2026)).
2. "A VPPA hedges my power bill." It settles against a market index, often on a notional quantity, and delivers no power ([NRF, 2017](https://www.projectfinance.law/publications/2017/october/financing-projects-with-virtual-ppas)). A [[Data Center|data center]] "will not really rely" on one [panelist] ([NRF](https://www.projectfinance.law/publications/ma-current-market-conditions)).
3. "Fixed-volume hedges remove risk." They can leave a project short at the worst hour ([NRF, 2019](https://www.projectfinance.law/publications/2019/june/covariance-risk-what-it-is-and-how-to-manage-it)).
4. "[[Federal Reserve|The Fed]] cut, so project debt got cheaper." Three 2025 cuts totaling 75 bp left the [[Interest Rate Swap|20-year swap]] unchanged ([NRF](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook)). In 2026 the Fed raised and the long end rose much further.
5. "Tax credits are gone." Safe-harbored wind and solar run to 2030, and storage, geothermal and hydro starts run to end-2033 ([NRF](https://www.projectfinance.law/publications/effects-of-one-big-beautiful-bill-on-projects)).
6. "[[Wind and Solar Construction-Start Deadline|July 4]], 2026 was the end date." It was a construction-start date. Projects missing it still qualify if in service by end-2027 ([LevelTen](https://www.leveltenenergy.com/post/beyond-the-cliff-preparing-your-ppa-strategy-before-the-tax-credit-window-closes)).
7. "The [[Five Percent Safe Harbor|5% safe harbor]] is back, so use it." Foley called relying on it inadvisable when the ruling came, and most developers used [[Physical Work Test|physical work]] anyway because it is cheaper ([Utility Dive](https://www.utilitydive.com/news/judge-restores-5-safe-harbor-rule-for-wind-and-solar/822313/); [NRF](https://www.projectfinance.law/publications/us-court-rejects-treasury-tightening-of-construction-start-rules)). The ordinary appeal window has since lapsed, and Clifford Chance says that if the extension period closed without a filing, developers should revisit strategies for projects that began construction on or after Sept. 2, 2025 ([Clifford Chance](https://www.cliffordchance.com/content/dam/cliffordchance/briefings/2026/09/IRS%20Notice%202025-42%20Appeal%20Deadline%20Nears.pdf)).
8. "[[One Big Beautiful Bill Act|OBBBA]] ended five-year depreciation for solar." Section 70509 struck one subclause. Clause (viii) of [[Internal Revenue Code Section 168|Section 168]](e)(3)(B) still lists [[Clean Electricity Production Credit|45Y]] and [[Clean Electricity Investment Credit|48E]] property, on my reading ([26 USC 168](https://www.law.cornell.edu/uscode/text/26/168)).
9. "Selling the credit monetizes the tax benefits." It monetizes the credit. Depreciation stays behind, and it is worth $5.5-7.5/MWh in my model.
10. "[[Prohibited Foreign Entity|FEOC]] and PFE are the same thing, and they apply to everything." The two terms are not quite identical, and legacy credits from projects under construction by end-2024 are outside them ([Crux](https://www.crux.com/blog/feoc-pfe-state-of-play-2q-2026)).
11. "Factory work on anything starts construction." The transformer must be custom, project-specific and under a [[Binding Written Contract|binding contract]]. [[U.S. Bank|US Bank]] and [[JPMorgan Chase|JPMorgan]] say they set no minimum dollar amount ([NRF](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook); [NRF](https://www.projectfinance.law/publications/renewables-financing-update)).
12. "[[Tax Equity|Tax equity]] is dead." Transfers grew, but hybrids dominate tax equity, and that segment is heading to an estimated $28.8B in 2026. Traditional non-transfer deals are the shrinking part ([NRF](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook); [Crux](https://www.crux.com/blog/2026-mid-year-market-intelligence-report-5-takeaways-for-clean-energy-developers)).
13. "Tax credit prices are falling, so demand is weak." [[Crux]] attributes much of the decline to mix and PFE exposure ([Crux](https://www.crux.com/blog/market-update-what-happened-in-the-2q2026-tax-credit-market)). Note that Crux sells into this market.
14. "Discount rate equals cost of debt." Panelists quote levered after-tax equity returns of 7-8% to 11-12%. [[Lazard]]'s 7.7% is a [[Weighted Average Cost of Capital|WACC]]. These are different quantities ([NRF](https://www.projectfinance.law/publications/ma-current-market-conditions); [Lazard](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf)).
15. "[[Levelized Cost of Energy|LCOE]] decides what gets built." Lazard's LCOE leaves out tariffs, [[Interconnection|interconnection]], integration and curtailment, and says it "is not a forecasting tool" ([Lazard, p.6](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf)).
16. "Lazard's [[Regulatory Capital Structure|capital structure]] is the market's." Its storage case assumes 80% equity for comparability, while Crux reports [[Sponsor Equity|sponsor equity]] of 10-20% for batteries.
17. "A PPA with a data center, then sell the plant." "It is not just a power purchase agreement. It is an [[Energy Services Agreement|energy services agreement]]," requiring power electronics capability [panelist] ([NRF](https://www.projectfinance.law/publications/ma-current-market-conditions)).
18. "A hyperscaler's name removes the risk." The questions are term, collateral and [[Parent Guarantee|parent guarantee]]. Hyperscalers themselves face "lots of fake projects" [panelist] ([NRF](https://www.projectfinance.law/publications/data-center-blowback)).
19. "A pipeline is an asset." A four-person shop with 15 projects is a way "to lose a banker in 10 minutes" [panelist] ([NRF](https://www.projectfinance.law/publications/renewables-financing-update)).
20. "Queued is nearly built." Only 26% of active capacity had a draft or executed agreement at end-2025, and 19% of 2000-2020 projects reached operation ([LBNL](https://eta-publications.lbl.gov/sites/default/files/2026-06/queued_up_2026_edition.pdf)).
21. "Turbine price is plant price." [[Engineering Procurement and Construction Contract|EPC]] is about 84% of the [[PJM Interconnection|PJM]] monitor's combined-cycle cost ([IMM §7](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf)).
22. "A deal announced is a deal done." NRG's terms were not final at last report, [[AES Corporation|AES]] awaits regulators, and a state voided part of the [[TXNM Energy|TXNM]] structure.
23. "The [[NVIDIA]] $500B is power money." The Aug. 10 announcement is memorandum-stage compute financing for chips ([Brookfield-hosted release](https://bam.brookfield.com/press-releases/nvidia-partners-apollo-blackrock-blackstone-brookfield-goldman-sachs-and-kkr)).
24. "Nuclear deals mean new nuclear soon." Most signed value is existing reactors, uprates and restarts. JPMorgan's banker expects SMRs no earlier than the mid-2030s ([NRF](https://www.projectfinance.law/publications/renewables-financing-update)), and [[Meta Platforms|Meta]]'s first Natrium units come no earlier than 2032 ([Utility Dive](https://www.utilitydive.com/news/meta-nuclear-deal-oklo-vistra-terrapower-ai-data-centers/809215/)).

## Go Deeper

- [NRF, Cost of Capital: 2026 Outlook](https://www.projectfinance.law/publications/cost-of-capital-2026-outlook). The annual transcript where lenders state advance rates, spreads and DSCRs on the record. Nothing else public comes close. Expect a new one in January.
- [NRF, Renewables Financing Update](https://www.projectfinance.law/publications/renewables-financing-update). The June follow-up, with [[Tax Equity|tax equity]] and bank views side by side on hybrids, step-ups and [[Prohibited Foreign Entity|FEOC]].
- [Crux, 2026 Mid-Year Market Intelligence Report](https://www.crux.com/reports/2026-mid-year-market-intelligence-report). The best public dataset on credit prices and deal terms. [[Crux]] is a market participant, so check its framing.
- [Lazard LCOE+ v19](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf). Read page 25 for the method and page 11 for the [[Weighted Average Cost of Capital|WACC]] table before quoting any [[Levelized Cost of Energy|LCOE]].
- [LBNL, Queued Up 2026](https://eta-publications.lbl.gov/sites/default/files/2026-06/queued_up_2026_edition.pdf). The reference data on what happens to a queue position.
- [26 USC 6418](https://www.law.cornell.edu/uscode/text/26/6418) and [Rev. Proc. 2007-65](https://www.irs.gov/pub/irs-drop/rp-07-65.pdf). Short primary texts that settle many arguments about what a transfer or a flip can do.
- [NRF, M&A: Current Market Conditions](https://www.projectfinance.law/publications/ma-current-market-conditions). The clearest account of who is buying, what discount rates they use and why exits are stuck.
- [PJM IMM Q2 2026, Section 7](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf). Asset sale prices and new-entry economics from an independent monitor.
- [Steffen 2018](https://doi.org/10.1016/j.eneco.2017.11.006). Why [[Project Finance|project finance]] exists for renewables at all, at abstract level for this guide.

## Sources

Reliance and age. Most deal-term evidence rests on [[Norton Rose Fulbright|NRF]] conference transcripts, in which practitioners speak for themselves. The January panel is nine months old and the June panel is about five. [[Crux]], Reunion and [[LevelTen Energy|LevelTen]] sell products in the markets they measure. [[Blackstone]]'s position comes from counterparties and press, because its own sites were unreadable. All worked examples are my arithmetic, run in code on the cited inputs, and none is market data.

Read limits, as of 2026-11-01. The research notes were built with a small search allowance, and this session's WebSearch budget ran out after six queries, so later checks used direct fetches of primary documents and publisher pages. I re-read these this session: the Clifford Chance briefing, [[Lazard]], the [[US Department of the Treasury|Treasury]] and NY Fed series, 91 FR 56942, [[Executive Order 14421|EO 14421]], [[One Big Beautiful Bill Act|P.L. 119-21]] §§70301 and 70509, [[Internal Revenue Code Section 50|26 USC 50]], 168, 172 and 6418, [[Revenue Procedure 2007-65|Rev. Proc. 2007-65]], NRF's cost-of-capital, June, M&A and [[Agricultural Foreign Investment Disclosure Act|AFIDA]] pages, Crux's financing, mid-year, H2, [[Alta Wind I Owner Lessor C v. United States|Alta Wind]], bridge, recapture and permitting pages, LevelTen Q3, and both Albuquerque Journal articles. Other items rest on the project's research notes and were not re-read. sec.gov filings were read from search summaries at most, and the [[Solar Energy Industries Association|SEIA]] Q3 page returned 403. Papers were read at abstract level. Turkish rules come from this repo's calculation notes. The notes' "Spreads have not moved" is corrected here to Hutton's actual wording, their [[Production Tax Credit|PTC]] inference of about $30/MWh is replaced by the published 3.1¢, their open EO number is resolved to 14421, their June date for *Alta Wind* is corrected to July 8, and a dead LevelTen storage link is repaired. Every quotation in this guide was machine-checked against the source page it cites, except for pages a host refused, which were checked through an indexed copy or carried from the notes.

Statutes, rules and rates

1. Public Law 119-21 (OBBBA), [[Wind and Solar Construction-Start Deadline|July 4]], 2025. https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm
2. [[Internal Revenue Code Section 6418|26 USC 6418]], transfer of certain credits. https://www.law.cornell.edu/uscode/text/26/6418
3. 26 USC 50, recapture. https://www.law.cornell.edu/uscode/text/26/50
4. [[Internal Revenue Code Section 168|26 USC 168]], accelerated cost recovery. https://www.law.cornell.edu/uscode/text/26/168
5. 26 USC 172, net operating loss deduction. https://www.law.cornell.edu/uscode/text/26/172
6. [[Internal Revenue Service|IRS]] Rev. Proc. 2007-65, wind [[Partnership Flip|partnership flip]] safe harbor. https://www.irs.gov/pub/irs-drop/rp-07-65.pdf
7. [[IRS Notice 2026-15]], material assistance, Feb. 12, 2026. https://www.irs.gov/pub/irs-drop/n-26-15.pdf
8. IRS, [[Clean Electricity Production Credit|45Y]] [[Inflation Adjustment Factor|inflation factor]] and amounts for 2026, 91 FR 56942, Sept. 4, 2026. https://public-inspection.federalregister.gov/2026-18105.pdf
9. Executive Order 14421, 91 FR 55995, Aug. 31, 2026. https://www.govinfo.gov/content/pkg/FR-2026-08-31/pdf/2026-17843.pdf
10. [[FERC Order 2023]], 88 FR 61014, Sept. 6, 2023. https://www.govinfo.gov/content/pkg/FR-2023-09-06/html/2023-16628.htm
11. Treasury daily par yield curve, Oct. 2026. https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve&field_tdr_date_value_month=202610
12. New York Fed, [[Secured Overnight Financing Rate|SOFR]]. https://markets.newyorkfed.org/api/rates/secured/sofr/last/3.json
13. [[Federal Reserve]], open market operations. https://www.federalreserve.gov/monetarypolicy/openmarket.htm
14. FOMC statement, Oct. 28, 2026. https://www.federalreserve.gov/newsevents/pressreleases/monetary20261028a.htm
15. FOMC calendar. https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm
16. Clifford Chance, The [[Vacatur|vacatur]] of [[IRS Notice 2025-42|Notice 2025-42]], Sept. 4, 2026. https://www.cliffordchance.com/content/dam/cliffordchance/briefings/2026/09/IRS%20Notice%202025-42%20Appeal%20Deadline%20Nears.pdf

Reports and data

17. Lazard, [[Lazard LCOE+|LCOE+]] version 19, July 2026. https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf
18. Lazard, release on the 2026 LCOE+. https://lazard.com/news-announcements/lazard-releases-2026-levelized-cost-of-energyplus-report-pr/
19. [[Lawrence Berkeley National Laboratory|LBNL]], Queued Up 2026 Edition, June 2026. https://eta-publications.lbl.gov/sites/default/files/2026-06/queued_up_2026_edition.pdf
20. LBNL, Utility-Scale Solar 2026 Edition slides, Oct. 2026. https://emp.lbl.gov/sites/default/files/2026-10/Utility%20Scale%20Solar%202026%20Edition%20Slides.pdf
21. [[Monitoring Analytics|PJM Independent Market Monitor]], Q2 2026 State of the Market, Section 7. https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf
22. PJM IMM, Analysis of the 2028/2029 [[Reliability Pricing Model|RPM]] [[Base Residual Auction]], Part A, Oct. 30, 2026. https://www.monitoringanalytics.com/reports/Reports/2026/IMM_Analysis_of_the_20282029_RPM_Base_Residual_Auction_Part_A_20261030.pdf
23. [[Energy Information Administration|EIA]], Today in Energy, Feb. 20, 2026. https://www.eia.gov/todayinenergy/detail.php?id=67205
24. EIA, [[Electric Power Monthly]] Table 6.1. https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_01
25. [[Modo Energy]], [[Electric Reliability Council of Texas|ERCOT]] [[Battery Energy Storage System|BESS]] buildout Q3 2026, Oct. 19, 2026. https://modoenergy.com/research/en/ercot-bess-buildout-q3-2026
26. [[PJM Interconnection|PJM]] Inside Lines, [[Federal Energy Regulatory Commission|FERC]] approves [[Capacity Market|capacity auction]] [[PJM Capacity Price Collar|price collar]]. https://insidelines.pjm.com/ferc-approves-capacity-auction-price-collar-to-next-two-capacity-auctions/
27. PJM Inside Lines, annual vetting of [[Large Load|large load]] requests. https://insidelines.pjm.com/pjm-kicks-off-annual-process-of-vetting-large-load-requests/
28. Reunion, Q2 2026 webinar on policy, June 10, 2026. https://www.reunioninfra.com/insights/q2-2026-webinar-policy-and-clean-energy-landscape
29. Reunion [[Independent Market Monitor|Market Monitor]]. https://www.reunioninfra.com/resources/reunion-market-monitor

Norton Rose Fulbright (projectfinance.law)

30. Publications index. https://www.projectfinance.law/publications/
31. Cost of Capital: 2026 Outlook, Jan. 29, 2026. https://www.projectfinance.law/publications/cost-of-capital-2026-outlook
32. Renewables Financing Update, June 9, 2026. https://www.projectfinance.law/publications/renewables-financing-update
33. Construction Challenges, Aug. 20, 2026. https://www.projectfinance.law/publications/construction-challenges
34. A Market in Motion, Aug. 21, 2026. https://www.projectfinance.law/publications/a-market-in-motion
35. M&A: Current Market Conditions, Sept. 2, 2026. https://www.projectfinance.law/publications/ma-current-market-conditions
36. Battery Gold Rush, Aug. 26, 2026. https://www.projectfinance.law/publications/battery-gold-rush
37. [[Data Center]] Blowback, July 31, 2026. https://www.projectfinance.law/publications/data-center-blowback
38. Data Center Financing Structures, June 11, 2025. https://www.projectfinance.law/publications/data-center-financing-structures
39. Effects of One Big Beautiful Bill on Projects, July 7, 2025. https://www.projectfinance.law/publications/effects-of-one-big-beautiful-bill-on-projects
40. Working Through the [[Prohibited Foreign Entity|FEOC]] Maze, July 8, 2025. https://www.projectfinance.law/publications/working-through-the-feoc-maze
41. Tax Basis Issues: Alta Wind Round Three, July 10, 2026. https://www.projectfinance.law/publications/tax-basis-issues-alta-wind-round-three
42. US Court Rejects Treasury Tightening of Construction-Start Rules, June 7, 2026. https://www.projectfinance.law/publications/us-court-rejects-treasury-tightening-of-construction-start-rules
43. New Construction-Start Rules for Wind and Solar, Aug. 2025. https://www.projectfinance.law/publications/new-construction-start-rules-for-wind-and-solar
44. Final Tax Credit Sale Guidance, Apr. 2024. https://www.projectfinance.law/publications/final-tax-credit-sale-guidance
45. Polysilicon Tariffs, Aug. 6, 2026. https://www.projectfinance.law/publications/polysilicon-tariffs
46. Solar Stockpiling, Sept. 23, 2026. https://www.projectfinance.law/publications/solar-stockpiling
47. Trump Bans More Power Equipment, Aug. 26, 2026. https://www.projectfinance.law/publications/trump-bans-more-power-equipment
48. Updated Foreign Inverter Ban, Aug. 20, 2026. https://www.projectfinance.law/publications/updated-foreign-inverter-ban
49. Foreign Investors in Some US Projects Face Sweeping New Disclosure Rules, Sept. 3, 2026. https://www.projectfinance.law/publications/foreign-investors-in-some-us-projects-face-sweeping-new-disclosure-rules
50. Financing Projects With Virtual PPAs, Oct. 2017. https://www.projectfinance.law/publications/2017/october/financing-projects-with-virtual-ppas
51. [[Covariance Risk]]: What It Is and How to Manage It, June 2019. https://www.projectfinance.law/publications/2019/june/covariance-risk-what-it-is-and-how-to-manage-it

Crux

52. What does it take to get clean energy financing in 2026?, Oct. 6, 2026. https://www.crux.com/blog/clean-energy-financing-in-2026
53. 2026 Mid-Year Market Intelligence Report: 5 takeaways for developers, Aug. 20, 2026. https://www.crux.com/blog/2026-mid-year-market-intelligence-report-5-takeaways-for-clean-energy-developers
54. 2026 Mid-Year Market Intelligence Report. https://www.crux.com/reports/2026-mid-year-market-intelligence-report
55. What tax credit investors need to know in H2 2026, Aug. 21, 2026. https://www.crux.com/blog/tax-credit-investors-need-to-know-in-h2-2026
56. Takeaways from clean energy finance H1 2026, Aug. 18, 2026. https://www.crux.com/blog/takeaways-from-clean-energy-finance-h12026
57. What happened in the Q2 2026 tax credit market, July 28, 2026. https://www.crux.com/blog/market-update-what-happened-in-the-2q2026-tax-credit-market
58. FEOC and PFE state of play Q2 2026, Sept. 3, 2026. https://www.crux.com/blog/feoc-pfe-state-of-play-2q-2026
59. [[Tax Credit Insurance|Tax credit insurance]]: coverage, cost and how to procure, Nov. 2025. https://www.crux.com/blog/tax-credit-insurance-coverage-cost-and-how-to-procure
60. [[Investment Tax Credit|ITC]] vs PTC explained. https://www.crux.com/blog/itc-vs-ptc
61. What is recapture risk in tax credit transactions. https://www.crux.com/blog/what-is-recapture-risk-in-tax-credit-transactions
62. What the Alta Wind decision means. https://www.crux.com/blog/what-does-the-alta-wind-decision-mean-for-clean-energy-developers-and-investors
63. [[Tax Equity|Tax equity]] bridge loans guide. https://www.crux.com/blog/tax-equity-bridge-loan-guide
64. Rapid response on the [[Beginning of Construction|beginning of construction]] ruling, June 7, 2026. https://www.crux.com/blog/rapid-response-implications-of-beginning-of-construction-ruling-for-wind-and-large-scale-solar
65. Navigating debt capital markets in 2026, Jan. 30, 2026. https://www.crux.com/blog/navigating-debt-capital-markets-in-2026-a-roundtable-with-cruxs-lending-experts
66. Crux's 2025 Market Intelligence Report. https://www.cruxclimate.com/blog/cruxs-2025-market-intelligence-report-what-tax-credit-buyers-need-to-know
67. [[Bipartisan American Affordability and Jobs Act]], Sept. 30, 2026. https://www.crux.com/blog/bipartisan-american-affordability-and-jobs-act-what-the-bill-would-change-for-clean-energy-permitting

LevelTen

68. North American [[Power Purchase Agreement|PPA]] Price Index Q3 2026, Oct. 20, 2026. https://www.leveltenenergy.com/post/levelten-north-american-ppa-price-index-q3-2026
69. Index Q2 2026. https://www.leveltenenergy.com/post/levelten-north-american-ppa-price-index-q2-2026
70. Index Q1 2026. https://www.leveltenenergy.com/post/levelten-north-american-ppa-price-index-q1-2026
71. Index Q4 2025. https://www.leveltenenergy.com/post/levelten-q4-2025-north-american-ppa-price-index-solar-prices-rise-while-wind-experiences-a-slight-decline
72. Beyond the Cliff, June 19, 2026. https://www.leveltenenergy.com/post/beyond-the-cliff-preparing-your-ppa-strategy-before-the-tax-credit-window-closes
73. [[Science Based Targets initiative|SBTi]]'s [[Scope 2 Emissions|Scope 2]] clock runs out February 2027, Sept. 29, 2026. https://www.leveltenenergy.com/post/sbtis-scope-2-clock-runs-out-february-2027
74. Five takeaways from [[Corporate Energy Buyers Association|CEBA]] Summit 2026, May 27, 2026. https://www.leveltenenergy.com/post/five-takeaways-from-ceba-summit-2026
75. Physical PPA or [[Virtual Power Purchase Agreement|virtual PPA]], 2019. https://www.leveltenenergy.com/post/physical-power-purchase-agreement-or-virtual-ppa
76. Q4 2025 North America storage pricing report. https://www.leveltenenergy.com/post/q4-2025-north-america-storage-pricing-report

Trade press and legal news

77. Utility Dive, NRG nears 1.2-GW hyperscaler deal, Aug. 6, 2026. https://www.utilitydive.com/news/nrg-nears-12-gw-hyperscaler-deal-amid-texas-data-center-pause/827212/
78. Utility Dive, [[Vistra]] and the Texas data center pause, Aug. 10, 2026. https://www.utilitydive.com/news/vistra-texas-data-center-pause-comanche-amazon-earnings/827434/
79. Utility Dive, [[Meta Platforms|Meta]] nuclear deals, Jan. 9, 2026. https://www.utilitydive.com/news/meta-nuclear-deal-oklo-vistra-terrapower-ai-data-centers/809215/
80. Utility Dive, Blackstone-[[TXNM Energy|TXNM]] and the New Mexico DOJ, Sept. 14, 2026. https://www.utilitydive.com/news/blackstone-txnm-deal-faces-fresh-questions-from-new-mexico-doj/830292/
81. Utility Dive, [[PPL Corporation|PPL]]-Blackstone joint venture, Aug. 10, 2026. https://www.utilitydive.com/news/ppl-blackstone-joint-venture-secures-5-gw-of-gas-turbines-for-data-centers/827408/
82. Utility Dive, corporate clean energy procurement, Feb. 19, 2026. https://www.utilitydive.com/news/corporate-clean-energy-procurement-ppa-meta-amazon-google/812591/
83. Utility Dive, LevelTen Q3 and tariffs, Oct. 21, 2026. https://www.utilitydive.com/news/tariffs-solar-wind-ppa-prices-levelten/833598/
84. Utility Dive, rising rates and utility financing, Oct. 5, 2026. https://www.utilitydive.com/news/rising-interest-rates-utility-financing-us-bank/832131/
85. Utility Dive, judge restores [[Five Percent Safe Harbor|5% safe harbor]], June 9, 2026. https://www.utilitydive.com/news/judge-restores-5-safe-harbor-rule-for-wind-and-solar/822313/
86. Utility Dive, rising PPA prices as credits phase out, July 2, 2026. https://www.utilitydive.com/news/rising-ppa-prices-anticipated-as-clean-energy-tax-credits-phase-out/824386/
87. Utility Dive, Lazard [[Levelized Cost of Energy|LCOE]], July 2026. https://www.utilitydive.com/news/renewables-remain-cheapest-lcoe-rising-lazard/825443/
88. Utility Dive, FERC rejects PJM large-load rules, Oct. 2026. https://www.utilitydive.com/news/ferc-pjm-large-load-interconnection-iras-byonc/832716/
89. Utility Dive, [[Greenhouse Gas Protocol]] op-ed, Apr. 6, 2026. https://www.utilitydive.com/news/greenhouse-gas-protocol-changes-accounting-methodology/814023/
90. Albuquerque Journal, TXNM and Blackstone extend deadline, July 17, 2026. https://www.abqjournal.com/business/txnm-blackstone-extend-115-billion-sale-deadline-after-regulatory-setback/3084994
91. Albuquerque Journal, PRC examiners won't probe [[Zimmer Partners|Zimmer]] sale, Oct. 17, 2026. https://www.abqjournal.com/business/prc-examiners-wont-probe-sale-of-txnm-stock-to-zimmer/3144251
92. POWER, Abbott standards and the ERCOT batch framework. https://www.powermag.com/more-data-center-operators-commit-to-abbotts-texas-standards-as-power-companies-endorse-ercot-batch-framework/
93. POWER, [[US Department of Energy|DOE]] offers [[Constellation Energy|Constellation]] up to $5B. https://www.powermag.com/doe-offers-constellation-up-to-5b-loan-for-1-1-gw-of-nuclear-uprates-at-eight-plants/
94. [[RTO Insider]], [[Batch Zero]] timing and Abbott's audit. https://www.rtoinsider.com/140296-batch-zero-timing-endangered-by-abbotts-call-for-audit/
95. Latitude Media, cracks in the race for [[Behind-the-Meter Gas Generation|onsite gas]]. https://www.latitudemedia.com/news/cracks-ai-race-for-onsite-gas-power/

Companies

96. [[NextEra Energy]], Q3 2026 news release, Oct. 21, 2026. https://www.investor.nexteraenergy.com/~/media/Files/N/NEE-IR/reports-and-fillings/quarterly-earnings/2026/Q3%202026/2026-1021%20NEEQ32026News%20Release%20vFinal.pdf
97. NextEra Energy, Q3 2026 earnings script. https://www.investor.nexteraenergy.com/~/media/Files/N/NEE-IR/reports-and-fillings/quarterly-earnings/2026/Q3%202026/Q3%202026%20Earnings%20Script_VF.pdf
98. [[Brookfield Renewable]], Q2 2026 release, July 30, 2026. https://bep.brookfield.com/sites/brookfield-bep-v2/files/Brookfield-BEP-IR-V2/2026/Q2/q2-2026-press-release-7-30-26.pdf
99. Brookfield, acquisition of [[Aypa Power]], July 22, 2026. https://bep.brookfield.com/press-releases/bep/brookfield-acquire-aypa-power-leading-north-american-battery-storage-platform
100. [[Brookfield Asset Management]], Q2 2026 results. https://bam.brookfield.com/press-releases/brookfield-asset-management-announces-record-second-quarter-results
101. [[NVIDIA]] partners release, Aug. 10, 2026. https://bam.brookfield.com/press-releases/nvidia-partners-apollo-blackrock-blackstone-brookfield-goldman-sachs-and-kkr
102. Brookfield Renewable, Q3 call notice. https://bep.brookfield.com/press-releases/bep/brookfield-renewable-host-third-quarter-2026-results-conference-call
103. Brookfield Asset Management, Q3 call notice. https://bam.brookfield.com/press-releases/brookfield-asset-management-host-third-quarter-2026-results-conference-call
104. [[AES Corporation|AES]], stockholders approve acquisition, June 2026. https://www.aes.com/newsroom/aes-stockholders-approve-acquisition-global-infrastructure-partners-and-eqt-led-consortium
105. AES investors page. https://www.aes.com/investors
106. [[KKR]], Let There Be Compute, Oct. 2026. https://www.kkr.com/insights/in-brief-let-there-be-compute
107. [[NRG Energy]], Q2 2026 results exhibit. https://www.sec.gov/Archives/edgar/data/0001013871/000101387126000018/nrgq22026ex991.htm
108. [[GE Vernova]], Q3 2026 Form 8-K. https://www.sec.gov/Archives/edgar/data/0001996810/000199681026000162/gev3q2026form8-k10282026.pdf

Turkish rules and papers

109. YEKDEM [[Frequency Regulation|regulation]]. https://www.mevzuat.gov.tr/MevzuatMetin/yonetmelik/7.5.18907.pdf
110. [[Capacity Mechanism|Capacity mechanism]] regulation. https://www.mevzuat.gov.tr/MevzuatMetin/yonetmelik/7.5.39153.pdf
111. [[Energy Exchange Istanbul|EPİAŞ]], PTF determination method. https://www.epias.com.tr/wp-content/uploads/2025/03/Gun-Oncesi-Elektrik-Piyasasi-PTF-Belirleme-Yontemi.pdf
112. Steffen, The importance of [[Project Finance|project finance]] for renewable energy projects, Energy Economics, 2018. https://doi.org/10.1016/j.eneco.2017.11.006
113. Steffen, Estimating the cost of capital for renewable energy projects, Energy Economics, 2020. https://doi.org/10.1016/j.eneco.2020.104783
114. Hirth and Steckel, The role of capital costs in decarbonizing the electricity sector, Environmental Research Letters, 2016. https://doi.org/10.1088/1748-9326/11/11/114010

Added in review

115. Latitude Media, the new landscape for gas turbines. https://www.latitudemedia.com/news/the-new-landscape-for-gas-turbines/
116. Bipartisan American Affordability and Jobs Act of 2026, Public Law 119-155, H.R. 2347, enrolled text. https://www.govinfo.gov/content/pkg/BILLS-119hr2347enr/html/BILLS-119hr2347enr.htm
117. National Archives, Office of the Federal Register, public laws of the current session, read Dec. 28, 2026. https://www.archives.gov/federal-register/laws/current.html
