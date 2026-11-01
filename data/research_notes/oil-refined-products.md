# Oil and Refined Products in the US Energy Market

*Current as of 2026-11-01. Latest hard data used: EIA weekly data for the week ending Oct 23 (released Oct 28), EIA spot prices through Oct 27, Baker Hughes rigs for Oct 30, AAA pump prices for Nov 1.*

*Research limits, read first. WebSearch was unavailable for this entire task because the session's budget was already spent, so no open-web discovery search was run. Everything here came from direct fetches of primary pages and from publishers' own RSS or tag feeds (EIA, IEA, DOE, Dallas Fed, EPA, AAA, Federal Register/govinfo, EDGAR's submissions API, Oil & Gas Journal, OilPrice, gCaptain, RBN, Energy at Haas). opec.org, ferc.gov, bakerhughes.com, dhs.gov, maritime.dot.gov, cbp.gov, cmegroup.com and sec.gov document archives refused direct fetches. Late in the session eia.gov also began returning 403, so a few series could not be pulled. Anything published in this period that did not surface in those pages or feeds may be missing.*

*Markers. "[feed summary only]" means the claim was read in an RSS summary, not the full article. "Computed" means arithmetic done here on the cited inputs. OGJ reports of company results stand in for the filings themselves, which could not be opened.*

## How does this actually work, step by step, including a worked numeric example where one helps?

### Takeaway
The US oil system is a chain of spreads. Shale wells lose about 40% of output in a year and must be replaced, pipelines move barrels to Cushing and the Gulf, benchmarks tie those barrels to world prices, refiners earn the crack spread, and regional logistics decide who pays the last dollar. In late October 2026 that chain is in a wartime regime: Dated Brent about $123/b, WTI about $103/b, NY Harbor diesel $5.16/gal, and a 3-2-1 crack of about $45/b against WTI. The scarce link is refining and product logistics, not US crude.

### Cited Findings

#### Upstream: the shale treadmill
- Horizontal wells decline faster than vertical wells, so new wells must constantly offset losses. L48 crude averaged 11.0 million b/d in December 2023; those same wells were down to 6.7 million b/d by December 2024, a 4.3 million b/d loss offset by more than 15,000 new wells — [EIA, Nov 5 2025](https://www.eia.gov/todayinenergy/detail.php?id=66564)
- In 2025, L48 excluding the Gulf made 11.3 million b/d (83% of US output): 2.9 million b/d from wells new that year and 8.3 million b/d from older wells. Monthly rigs fell 5% and wells drilled fell 1%, yet output still rose slightly — [EIA, Mar 31 2026](https://www.eia.gov/todayinenergy/detail.php?id=67404)
- Permian completions have held near 6,000 a year since 2022 while average lateral length rose 77%, from 6,149 ft in 2015 to 10,867 ft in 2025. Super-laterals over 15,000 ft were 15% of 2025 completions. Hydrocarbon output rose from 2.9 to 11.2 million boe/d over 2015-2025 — [EIA, Aug 19 2026](https://www.eia.gov/todayinenergy/detail.php?id=67984)
- Simultaneous completions at one location rose from 1.5 wells in December 2014 to more than 3.0 in June 2024, which speeds production and cuts cost per well — [EIA, May 7 2025](https://www.eia.gov/todayinenergy/detail.php?id=65224)
- Ten Permian counties produced 93% of US oil growth over 2020-2024. Lea and Eddy in New Mexico alone were 52% — [EIA, Sep 2 2025](https://www.eia.gov/todayinenergy/detail.php?id=66025)
- The Permian gets gassier as pressure falls: gas-oil ratio averaged nearly 4,200 cf/b in 2025, up 16% from 2021. Gas output rose 60% over 2021-2025 against 39% for crude — [EIA, Jun 18 2026](https://www.eia.gov/todayinenergy/detail.php?id=67785)
- Kimmeridge reports cumulative oil reserve replacement since 2019 of about 95%, against 126% for gas, and declining oil recovery per foot — [OGJ on Kimmeridge, "Shale's Golden Years, Part II," Sept 2026](https://www.ogj.com/general-interest/economics-markets/news/55408195/kimmeridge-us-shale-oil-reserve-replacement-weakens-as-gas-remains-abundant)
- Dallas Fed Q1 2026 breakevens: $66/b on average to profitably drill a new well ($62-$70 by region), $67 in the Permian, $59 for large firms, $68 for small firms. Covering operating costs on existing wells takes $43/b on average ($32 large, $46 small) — [Dallas Fed Energy Survey Q1 2026](https://www.dallasfed.org/research/surveys/des/2026/2601)
- EIA reports the same March survey as $69/b for the Midland Basin and $63/b for the Delaware Basin — [EIA, Sep 10 2026](https://www.eia.gov/todayinenergy/detail.php?id=68125)

#### Benchmarks and differentials
- EIA's WTI spot series is priced FOB Cushing, Oklahoma — [EIA WTI spot series](https://www.eia.gov/dnav/pet/hist/RWTCD.htm)
- Brent assessments are a basket of North Sea grades (Brent, Forties, Oseberg, Ekofisk, Troll). Because those grades are declining, assessors added WTI priced at Midland in 2023, and Dated can reflect a WTI cargo delivered CIF Rotterdam — [EIA, Apr 24 2026](https://www.eia.gov/todayinenergy/detail.php?id=67544)
- Dated Brent is near-immediate physical cargo. ICE Brent front-month is later delivery: trading stops on the last business day of the second month before the delivery month. Normally the gap is narrow; in early April 2026 Dated traded more than $25/b over futures — [EIA, Apr 24 2026](https://www.eia.gov/todayinenergy/detail.php?id=67544)
- Brent-WTI widens when the shock is seaborne. In March 2026 it went from about $4/b to a $25/b peak on Mar 31, because Brent carried the higher shipping costs and lost flows while US stocks and SPR plans capped WTI — [EIA, Apr 7 2026](https://www.eia.gov/todayinenergy/detail.php?id=67424)
- Crude quality is priced through API gravity and sulfur. EIA treats 22-38 degrees API as medium and 0.5% sulfur or more as sour. Refineries are built for preferred slates — [EIA, Apr 6 2026](https://www.eia.gov/todayinenergy/detail.php?id=67407)
- The US both exports and imports crude: 4.0 million b/d out and 6.2 million b/d in during 2025. Exports meet global demand for light, low-sulfur grades, while Gulf and West Coast refiners import to meet specific slate needs — [EIA exports, Mar 10 2026](https://www.eia.gov/todayinenergy/detail.php?id=67324); [EIA imports, Apr 6 2026](https://www.eia.gov/todayinenergy/detail.php?id=67407)
- Crude exports grew 85-fold from 2011 to 2025, helped by the 2015 removal of export restrictions and the inclusion of WTI in Dated Brent, which made Europe the top destination from 2023 — [EIA, Mar 10 2026](https://www.eia.gov/todayinenergy/detail.php?id=67324)

#### Refining
- Capacity comes in two measures. Calendar-day capacity allows for maintenance and is the headline measure. Stream-day capacity is the no-downtime maximum, typically about 6% higher — [EIA, Jun 29 2026](https://www.eia.gov/todayinenergy/detail.php?id=67807)
- A crack spread is wholesale product price minus crude price per gallon. It is a proxy for refinery margin, not profit — [EIA, Sep 4 2026](https://www.eia.gov/todayinenergy/detail.php?id=68104)
- A standard 3-2-1 crack values two barrels of gasoline and one of diesel against three of crude. Refiners do not capture all of it: Valero's West Coast realized margin has tracked about 60% of a California 3-2-1 since 2019, and a product-slate argument suggests 70-80%. West Coast cash operating cost is about $8/b, almost twice Valero's Gulf Coast figure — [Energy at Haas, Oct 26 2026](https://energyathaas.wordpress.com/2026/10/26/big-oils-billion-dollar-california-oopsie/)
- Yields flex with margins. In 2Q26, US jet output ran 24% above the five-year average, distillate 5% above and gasoline only 1% above — [EIA, Jul 15 2026](https://www.eia.gov/todayinenergy/detail.php?id=67865)
- Season matters. Since 1991 utilization has averaged 92% in May-September and 88% otherwise. Summer gasoline runs normally build distillate stocks for winter; in 2026 exports prevented that — [EIA, Oct 22 2026](https://www.eia.gov/todayinenergy/detail.php?id=68344)
- Under the RFS, refiners and importers blend biofuels or buy RINs. Biodiesel generates 1.5 RINs per gallon, renewable diesel 1.6-1.7, and ethanol 1.0 — [EIA, Jun 10 2026](https://www.eia.gov/todayinenergy/detail.php?id=67765)

#### Regional logistics
- The East Coast consumes more distillate than it refines. It relies on Gulf Coast supply, mostly via Colonial Pipeline plus waterborne cargoes, and on imports: 124,000 b/d in 2025, about 10% of consumption and about 15% in December-February, mostly from Canada to the Northeast — [EIA STEO, Oct 6 2026](https://www.eia.gov/outlooks/steo/pdf/steo_full.pdf)
- The West Coast is close to an island. Little pipeline capacity links Gulf Coast hubs to it, so capacity losses there matter more than elsewhere — [EIA, Jun 29 2026](https://www.eia.gov/todayinenergy/detail.php?id=67807)
- PADD 5 took 47% of US crude imports from the Middle East Gulf in 2025, because it has little local output and limited pipeline access to Canada — [EIA, Apr 6 2026](https://www.eia.gov/todayinenergy/detail.php?id=67407)
- The Jones Act requires cargo between US ports to move on ships built in the US, owned by US companies and crewed by Americans — [Reuters via gCaptain, Aug 10 2026](https://gcaptain.com/white-house-extends-jones-act-waiver-in-longest-suspension-in-laws-history/)

#### Retail
- Retail price equals crude plus refining margin plus distribution, retail margin and taxes. EIA notes that lower cracks do not pass through immediately, and that retail and distribution margins were squeezed in 2026 by surging wholesale prices and should recover above the five-year average in 2027 — [EIA STEO, Oct 6 2026](https://www.eia.gov/outlooks/steo/pdf/steo_full.pdf)

#### Government buffers
- The SPR has authorized capacity of 714 million barrels at four Gulf Coast sites. The 2026 release is an exchange: the volume plus additional barrels must be returned — [EIA, Apr 30 2026](https://www.eia.gov/todayinenergy/detail.php?id=67625)
- EPA can waive fuel rules for at most 20 days at a time under the Clean Air Act, and renews them serially — [EPA fuel waivers](https://www.epa.gov/enforcement/fuel-waivers)

#### Pipeline tariffs
- Interstate oil pipelines may raise rates up to an index ceiling instead of filing a cost-of-service case, under Order No. 561, which implements EPAct 1992. FERC resets the index every five years with the Kahn method: per-barrel-mile cost changes from Form 6, trimmed to the middle 80%, compared with PPI-FG — [FERC, Order Establishing Index Level, FR Apr 28 2026](https://www.govinfo.gov/content/pkg/FR-2026-04-28/pdf/2026-08264.pdf)

#### Worked examples (Computed, from cited inputs)

**A. Crack spread, week ending Oct 23 2026.** NYH conventional gasoline $2.962/gal, NYH ULSD $5.162/gal, WTI Cushing $109.72/b — [EIA WPSR highlights tables](https://www.eia.gov/petroleum/supply/weekly/pdf/highlights.pdf). Dated Brent $128.30/b — [EIA Brent spot](https://www.eia.gov/dnav/pet/hist/RBRTED.htm).
- Product value per barrel: gasoline $124.40, ULSD $216.80. The 3-2-1 basket is (2 × 124.40 + 216.80) / 3 = $155.20.
- Against WTI: 3-2-1 = $45.48/b, gasoline crack $14.68, ULSD crack $107.08.
- Against Dated Brent: 3-2-1 = $26.90/b, gasoline crack -$3.90, ULSD crack $88.50.
- A year earlier (Oct 24 2025: WTI $62.27, gasoline $1.925, ULSD $2.447): 3-2-1 about $25.89, gasoline crack $18.58, ULSD crack $40.50.
- The lesson: late-October 2026 is a diesel story. The ULSD crack is 2.6 times a year ago, while the conventional gasoline crack against WTI is lower. The choice of crude marker moves the 3-2-1 by $18.58/b, which is the whole WTI-Dated gap that week.

**B. Crack to company margin.** Valero's Q3 2026 refining operating income was $8.8 billion on about 3 million b/d — [OGJ, Oct 2026](https://www.ogj.com/refining-processing/news/55413762/valero-wraps-st-charles-fcc-project-reports-record-earnings).
- 3.0 million b/d × 92 days = 276 million barrels, so $8.8B / 276M = about $32/b of operating income.
- Haas's West Coast rule of thumb, a 60-75% capture of a $45 crack less $4-8/b cash cost, gives roughly $19-30/b. The Oct 23 crack is one date, not the Q3 average, so this is only an order-of-magnitude check.

**C. A gallon of diesel, late October 2026,** using [EIA's decomposition method](https://www.eia.gov/todayinenergy/detail.php?id=68164): retail $6.352 on Oct 26 — [EIA GDFU](https://www.eia.gov/petroleum/gasdiesel/); NYH ULSD $5.162; Dated Brent $128.30/b = $3.055/gal.
- Crude $3.055 (48%), refining margin $2.107 (33%), distribution, retail and tax $1.190 (19%).
- Inputs are from dates three days apart and retail lags spot, so treat these as approximate.

**D. The treadmill.** 4.3 million b/d of annual L48 decline over 15,000+ new wells is about 287 b/d per well (a December 2024 rate, not initial production) needed just to stay flat.

**E. SPR exchange economics.** DOE expects more than 216 million barrels back for 172 million released — [DOE, Oct 29 2026](https://www.energy.gov/hgeo/opr/articles/energy-department-awards-contracts-strategic-petroleum-reserve-part-president).
- That is a 1.256 repayment ratio, so a borrower breaks even if the repayment-date price is 79.6% of the price at delivery.
- With [STEO's WTI path](https://www.eia.gov/outlooks/steo/pdf/steo_full.pdf) of $97.00 in 4Q26, $90.90 in 1Q27, $83.00 in 2Q27, $76.03 in 3Q27 and $69.94 in 4Q27: repaying in 1Q27 costs 1.256 × 90.90 = $114 against $97 received, a loss. Repaying in 3Q27 costs $95.5, a small gain. Repaying in 4Q27 costs $87.8, a clear gain.
- So exchanges are a bet on backwardation, and the repayment window is everything. STEO models SPR refills of 0.56 million b/d only in 3Q27 and 4Q27, while DOE says returns begin "early next year."
- The specific contracts' premiums vary and were not all seen, so this is illustrative.

**F. Breakeven against the curve.** Permian breakeven $67/b. Spot WTI $103 gives $36/b headroom. STEO's 2027 average of $79.74 gives $12.74/b. STEO's 4Q27 of $69.94 gives $2.94/b. One survey respondent writes that firms "must look at the steep backwardation and budget off of a $65 per barrel or $70 per barrel price" — [Dallas Fed Q3 2026 comments](https://www.dallasfed.org/research/surveys/des/2026/2603).

**G. Freight and the arbitrage.** A USGC-to-China VLCC cost more than $80 million in early October, double September and five times a year ago — [RBN, Oct 21 2026, feed summary only](https://rbnenergy.com/rss.xml). On a roughly 2-million-barrel cargo (assumed size) that is about $40/b, twice the $19.73/b WTI-Dated gap on Oct 27 ($103.37 against $123.10).

**H. Pipeline index.** PPI-FG rose from 257.7 to 262.8, or 1.979%. Less 0.55% gives a multiplier of 1.014290 for July 1 2026 to June 30 2027 — [FERC notice, FR May 19 2026](https://www.govinfo.gov/content/pkg/FR-2026-05-19/pdf/2026-09998.pdf). A $2.00/b ceiling rises to about $2.029/b.

### Inferences
- Example G suggests much US crude is priced by how far it can reach, not by a world price. That fits IEA's line that "discounted feedstocks propelled US margins to new highs" while record freight crushed margins elsewhere.
- Example E implies exchange take-up should rise with backwardation and fall with flat curves. That is consistent with June's near-failure (see the third question), when prompt prices were falling.
- Because Dated now includes delivered WTI Midland, freight and Permian logistics feed directly into the benchmark that the rest of the world prices off. This is an inference from EIA's description, not a statement EIA makes.

### Gaps
- No dated WTI Midland-to-Cushing differential could be confirmed. Argus and Platts are paywalled, CME was blocked, RBN article pages were blocked, and sec.gov filings that report realized differentials could not be opened. OilPrice's table lists "WTI Midland" as a heading but returned no usable quote.
- Standard contract facts not re-verified in this pass: NYMEX WTI physical delivery at Cushing, WTI Midland futures specifications, and Cushing's working storage capacity and commonly quoted operating floor.
- D&C cost per well and hedged shares of 2027 output for named operators were not retrieved.

## Who are the players, what are their incentives, and who pays whom?

### Takeaway
Crude producers supply the barrel, but in the third quarter of 2026 refiners took the largest part of the windfall, as Exxon's and Valero's results show. Large E&Ps are paying shareholders first and growing second. Midstream earns contracted fees under an index that FERC just cut. Consumers fund the system through crack spreads rather than crude alone. Washington is now an active market participant through SPR exchanges, Jones Act waivers, EPA fuel waivers and diplomacy.

### Cited Findings

#### Producers
- Public companies were 2% of about 12,000 US producers in 2025 but made 68% of L48 oil and gas output. Stripper operators dominate the count: 64% of operators have 10 or fewer wells — [EIA, Sep 22 2026](https://www.eia.gov/todayinenergy/detail.php?id=68184)
- Among large E&Ps, 50% of executives expect extra cash flow to go to shareholders and 21% to capex. Small firms chose capex (31%) and debt reduction (23%) — [Dallas Fed Q3 2026](https://www.dallasfed.org/research/surveys/des/2026/2603)
- Producers feel cut out of the upside. One executive: "refiners are reaping the majority of those benefits" — [Dallas Fed Q3 2026 special comments](https://www.dallasfed.org/research/surveys/des/2026/2603)
- ConocoPhillips chairman Ryan Lance said on Oct 5 that he sees a midcycle WTI of $65-70/b and a floor rising toward $70 — [OGJ](https://www.ogj.com/general-interest/economics-markets/news/55409593/conocophillips-chairman-sees-oil-price-floor-rising-towards-70-bbl)
- Small independents report that "credit for investment capital is tight" — [Dallas Fed Q3 2026 comments](https://www.dallasfed.org/research/surveys/des/2026/2603)

#### Service companies
- Services are not sharing the boom. Outlook index 4.6 against 50.0 for E&Ps; operating margin index fell from 52.2 to 37.2; input cost index 60.4 — [Dallas Fed Q3 2026](https://www.dallasfed.org/research/surveys/des/2026/2603)
- One services firm: 75% of EBITDA goes to equipment upgrades that let customers "drill less wells... We are working our way out of a job" — [Dallas Fed Q3 2026 comments](https://www.dallasfed.org/research/surveys/des/2026/2603)

#### Midstream
- Business model example: Energy Transfer's $2.625 billion Vaquero deal ($1.95 billion cash plus about 33.3 million units) buys long-term fee-based contracts with an average 10 years remaining and 100,000 dedicated acres — [OGJ, Oct 2026](https://www.ogj.com/general-interest/companies/news/55409838/energy-transfer-expands-delaware-basin-footprint-with-2625-billion-deal)
- Shippers and pipelines fight over the index. FERC declined shipper proposals such as CAPP's geometric mean for the middle 80%, adopted the Liquid Energy Pipeline Association's ROE data adjustment, and landed at PPI-FG-0.55% — [FERC order, FR Apr 28 2026](https://www.govinfo.gov/content/pkg/FR-2026-04-28/pdf/2026-08264.pdf)
- FERC withdrew its proposed policy on affiliate committed service on oil pipelines (PL23-1) — [FR Feb 24 2026](https://www.federalregister.gov/documents/2026/02/24/2026-03660/oil-pipeline-affiliate-committed-service)

#### Refiners
- The three largest US refiners by capacity are Marathon, Valero and ExxonMobil, followed by Phillips 66 and Chevron, which passed PBF. Motiva Port Arthur is the largest site at 656,000 b/cd; Marathon's Galveston Bay is largest by stream day at 678,000 b/sd. The US has 130 operable refineries — [EIA, Jun 29 2026](https://www.eia.gov/todayinenergy/detail.php?id=67807)
- Valero Q3 2026: net income $6.8 billion against $1.1 billion a year earlier; refining operating income $8.8 billion against $1.6 billion; 3 million b/d throughput; 2026 capex about $1.7 billion — [OGJ](https://www.ogj.com/refining-processing/news/55413762/valero-wraps-st-charles-fcc-project-reports-record-earnings)
- ExxonMobil Q3 2026: earnings $15.4 billion, double a year earlier. Adjusted Energy Products $9.1 billion against $4.1 billion in Q2; Upstream $7.3 billion against $9.2 billion. 100% crude-unit utilization on the Gulf Coast. FCF $19.1 billion; $9.4 billion distributed — [OGJ](https://www.ogj.com/general-interest/companies/news/55415606/exxonmobil-third-quarter-profit-doubles-as-refining-margins-surge)
- Chevron Q3 net was $9.9 billion. OilPrice says Exxon earned more from downstream than upstream for the first time in six years — [OilPrice, Oct 30 2026](https://oilprice.com/Energy/Oil-Prices/Oil-Traders-Brace-for-a-Wild-Week-as-Brent-Approaches-120.html)
- Valero's West Coast realized margin was about $30/b in Q2 and $39/b in Q3 — [Energy at Haas](https://energyathaas.wordpress.com/2026/10/26/big-oils-billion-dollar-california-oopsie/)
- Morningstar DBRS calls this a strong but "likely temporary" cash tailwind and flags that use of cash will determine any credit benefit — [OGJ on DBRS](https://www.ogj.com/general-interest/economics-markets/news/55408732/morningstar-dbrs-global-diesel-squeeze-boosts-us-refiners)

#### Consumers and who pays
- Brown University's tracker puts extra US consumer fuel cost since the war began above $130 billion ($73 billion gasoline, $60 billion diesel) as of Oct 12, more than $1,000 per household. It implies gasoline $1.37/gal and diesel $2.60/gal above counterfactual, against about $0.75/gal from crude alone — [Energy at Haas, Oct 12 2026](https://energyathaas.wordpress.com/2026/10/12/pain-at-the-pump-130-billion-and-counting/)
- About 3% of households, mostly in the Northeast, heat with oil. They face prices up more than 30% from last winter and spending up 21% — [EIA STEO, Oct 6 2026](https://www.eia.gov/outlooks/steo/)
- The CPI released Oct 14 showed gasoline up 34.2% and fuel oil up 74.2% year on year, overall CPI 3.7% — [OilPrice, Oct 30 2026](https://oilprice.com/Energy/Gas-Prices/Gasoline-Up-34-and-Heating-Oil-Up-74-as-Voters-Head-to-the-Midterms.html)

#### Government as market actor
- DOE lends SPR barrels and takes premium barrels back, with awards for more than 40 million barrels on Oct 29 completing 172 million — [DOE](https://www.energy.gov/hgeo/opr/articles/energy-department-awards-contracts-strategic-petroleum-reserve-part-president)
- The White House, through DHS and MARAD, runs Jones Act waivers under Section 501 of the Merchant Marine Act — [gCaptain, Jul 14 2026](https://gcaptain.com/refiners-not-consumers-are-biggest-winners-from-jones-act-waiver-osg-ceo-says/)
- EPA runs serial fuel waivers — [EPA](https://www.epa.gov/enforcement/fuel-waivers)
- Interior sells leases: BBG1 $300 million (Dec 2025), BBG2 $47 million (March 2026), BBG3 $82.7 million (Aug 12 2026) — [OGJ](https://www.ogj.com/general-interest/government/news/55397731/us-gulf-lease-sale-generates-827-million-76-higher-than-march-sale)

#### Foreign actors
- OPEC+ is the Declaration of Cooperation formed in 2016. It made about 46% of global crude in 2025, or about 42% without the UAE. Saudi Arabia is the most influential member, with 11.6 million b/d of EIA-estimated effective capacity in 2025 — [EIA, Jun 23 2026](https://www.eia.gov/todayinenergy/detail.php?id=67804)
- Aramco unexpectedly cut November Arab Light to Asia by $3/b to a $5/b discount to Oman/Dubai, its widest since June 2020, apparently to offset record freight — [OGJ, Oct 2026](https://www.ogj.com/general-interest/economics-markets/news/55409593/conocophillips-chairman-sees-oil-price-floor-rising-towards-70-bbl)
- China acts as swing buyer. It imported a record 11.6 million b/d in 2025, building stocks when prices were low, then just 8.1 million b/d in 2Q26, softening the shock — [EIA, Jul 31 2026](https://www.eia.gov/todayinenergy/detail.php?id=67905)
- Canada is the largest crude supplier. Imports hit a record 4.3 million b/d in July 2024 after Trans Mountain tripled its 300,000 b/d capacity in May 2024 — [EIA, Oct 30 2024](https://www.eia.gov/todayinenergy/detail.php?id=63564)

### Inferences
- The money chain in plain terms: consumer pays retailer, retailer pays rack, refiner pays the crude seller at a marker plus differential, producer pays royalty and gathering, shipper pays the tariff or a contracted fee. In 2026 the refiner's share of that chain has grown most, as Example C shows.
- Exxon's mix (downstream above upstream in a $100 oil quarter) means the integrated majors are partly hedged against the politics of high pump prices, while pure-play E&Ps are not.
- The tension between E&P price optimism (outlook 50.0) and services pessimism (4.6) suggests efficiency, not more activity, is taking the benefit.

### Gaps
- Phillips 66, PBF, HF Sinclair and other Q3 results could not be read. EDGAR shows the filings exist, but sec.gov document archives returned 403. Marathon Petroleum and MPLX had not filed Q3 10-Qs as of Oct 29 per [EDGAR's submissions data for MPC](https://data.sec.gov/submissions/CIK0001510295.json).
- Trading-house positions, hedge books, royalty shares and retail chain margins were not retrieved.
- Federal and state tax per gallon was not confirmed in this pass.

## What changed between 2024 and November 2026? Report the latest figures, rulings, auction results, prices and policy status with exact dates.

### Takeaway
A glut became the largest supply disruption in history. In February 2026 EIA forecast 2026 Brent at $58/b; in October it forecast $96/b. The war with Iran began Feb 28, and the Strait of Hormuz effectively closed. As of late October, US output is at a weekly record of 14.0 million b/d, the SPR is at 283 million barrels (lowest since 1982), distillate stocks are 10% below normal, refinery capacity is 4% below 2019, and Valero has agreed to restart a closed Houston refinery. OPEC+ quotas barely bind, and the outcome of its Nov 1 meeting was unknown at the time of writing.

### Cited Findings

#### Current status: prices
- Daily spot Oct 19-27: WTI $110.01, $107.89, $103.95, $104.27, $109.72, $105.25, $103.37 — [EIA WTI](https://www.eia.gov/dnav/pet/hist/RWTCD.htm)
- Daily spot Oct 19-27: Dated Brent $118.82, $115.22, $117.37, $125.39, $128.30, $128.12, $123.10 — [EIA Brent](https://www.eia.gov/dnav/pet/hist/RBRTED.htm)
- Futures, week ending Oct 30: WTI range $99.45-$104.99, Brent $114.90-$118.00, spread $13.00. WTI is up $11.50 since Oct 1 — [OGJ, Oct 30 2026](https://www.ogj.com/general-interest/economics-markets/article/55415795/oil-moves-higher-just-before-midterms)
- Spot Brent reached $135.51 on Oct 2, the highest print in the Sep-Oct window captured here — [EIA Brent](https://www.eia.gov/dnav/pet/hist/RBRTED.htm). IEA records a North Sea Dated high of $144/b earlier in the crisis — [IEA OMR May 2026](https://www.iea.org/reports/oil-market-report-may-2026)
- NYH spot on Oct 23: conventional gasoline $2.962/gal, heating oil $4.912, ULSD $5.162, Mont Belvieu propane $1.125 — [EIA WPSR tables](https://www.eia.gov/petroleum/supply/weekly/pdf/highlights.pdf)
- Retail on Oct 26: regular $4.269, diesel $6.352; San Francisco regular $5.856, Seattle $5.424 — [EIA GDFU](https://www.eia.gov/petroleum/gasdiesel/)
- Retail on Nov 1: AAA regular $4.1732 (year ago $3.0380), diesel $6.3039 (year ago $3.6862). AAA record diesel is $6.5276 on Sep 22 2026; record regular is $5.0165 on Jun 14 2022 — [AAA](https://gasprices.aaa.com/)
- Delayed physical grades (OilPrice table read Nov 1, indicative only): WCS $89.65, Louisiana Light $109.35, ANS West Coast $129.7, Eagle Ford $98.48 — [OilPrice](https://oilprice.com/oil-price-charts/)
- Biofuel credits on Jun 4: D4 RIN $2.41, D6 RIN $2.37, both near 2021 records — [EIA, Jun 10 2026](https://www.eia.gov/todayinenergy/detail.php?id=67765)

#### Current status: US balance, week ending Oct 23
- Crude production 13.992 million b/d, up 723,000 b/d on the week and 348,000 b/d on the year; four-week average 13.730 million b/d — [EIA WPSR Table 1](https://ir.eia.gov/wpsr/table1.csv)
- RBN calls that an all-time weekly high — [RBN, Oct 28 2026, feed summary only](https://rbnenergy.com/rss.xml). The previous weeks were 13.979, 13.679 and 13.269 million b/d — [EIA weekly supply](https://www.eia.gov/dnav/pet/pet_sum_sndw_dcus_nus_w.htm)
- Crude imports 6.374 million b/d; crude exports 4.854 million b/d (four-week 4.408); product exports 7.674 million b/d (four-week 7.632); net petroleum exports 4.839 million b/d — [EIA WPSR Table 1](https://ir.eia.gov/wpsr/table1.csv)
- Refinery crude inputs 16.526 million b/d, utilization 92.8%, operable capacity 18.044 million b/d; distillate output 5.161 million b/d, jet 1.820 million b/d — [EIA weekly supply](https://www.eia.gov/dnav/pet/pet_sum_sndw_dcus_nus_w.htm)
- Stocks: commercial crude 410.6 million barrels (4% below five-year), gasoline 209.2 (2% below), distillate 102.8 (10% below), jet 42.2, SPR 282.6. Total including SPR 1,495.1 against 1,677.8 a year ago — [EIA WPSR Table 1](https://ir.eia.gov/wpsr/table1.csv); [OGJ](https://www.ogj.com/general-interest/economics-markets/news/55415055/eia-us-crude-oil-inventories-down-19-million-bbl)
- Cushing 26.97 million barrels on Oct 23, up from a 2026 low in the captured data of 18.6 million on Jul 24 and from 31.5 million on Apr 3 — [EIA Cushing stocks](https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?n=PET&s=W_EPC0_SAX_YCUOK_MBBL&f=W)
- East Coast distillate stocks were 32% below the five-year average in September. EIA expects them 20-30% below through winter, with a 2027 low of 22.6 million barrels in April — [EIA STEO](https://www.eia.gov/outlooks/steo/pdf/steo_full.pdf)

#### Current status: upstream
- Oct 30 Baker Hughes: US 603 rigs (+57 y/y), oil 462 (+48), gas 130 (+5), miscellaneous 11; Permian 272 (+21), Eagle Ford 50 (+7); Texas 275, New Mexico 99; land 588, offshore 14 — [OGJ](https://www.ogj.com/drilling-production/news/55415736/canada-rig-count-increases-us-count-holds); [OilPrice](https://oilprice.com/Energy/Energy-General/US-Oil-Gas-Drillers-Still-on-Hold.html)
- The total was unchanged for a third week, and has been above 600 for four weeks — [RBN, feed summary only](https://rbnenergy.com/rss.xml)
- Frac spread count 194 for the week ending Oct 23, down 5 on the week and up 16 on the year — [Primary Vision via OilPrice](https://oilprice.com/Energy/Energy-General/US-Oil-Gas-Drillers-Still-on-Hold.html)
- Dallas Fed Q3 (Sep 16-24, 125 firms): business activity 38.8 (from 46.1), oil production 20.7, E&P capex 35.3, F&D cost 41.5, LOE 43.9. WTI expected at $88 at year-end 2026 ($70-$126), $79 in two years, $82 in five — [Dallas Fed](https://www.dallasfed.org/research/surveys/des/2026/2603)
- Year-end 2026 WTI expectation moved from $74 in Q1 to $80.55 in Q2 to $88.38 in Q3 — [Dallas Fed Q3](https://www.dallasfed.org/research/surveys/des/2026/2603); [Q1](https://www.dallasfed.org/research/surveys/des/2026/2601)

#### Current status: EIA and IEA outlooks
- STEO (Oct 6, inputs through Oct 1), WTI by quarter: 4Q26 $97.00, 1Q27 $90.90, 2Q27 $83.00, 3Q27 $76.03, 4Q27 $69.94. Annual $65.40 in 2025, $88.21 in 2026, $79.74 in 2027 — [EIA STEO Table 2](https://www.eia.gov/outlooks/steo/pdf/steo_full.pdf)
- STEO, Brent: 4Q26 $104.69, 1Q27 $94.90, 2Q27 $87.00, 3Q27 $80.03, 4Q27 $73.94. Annual $69.04, $96.32, $83.74 — [EIA STEO Table 2](https://www.eia.gov/outlooks/steo/pdf/steo_full.pdf)
- STEO, US crude: 13.7 million b/d in 2025, 13.9 in 2026, 14.3 in 2027. Permian 6.58, 6.81, 7.14; federal Gulf 1.94, 2.03, 1.90; Bakken 1.23, 1.20, 1.19; Eagle Ford 1.15, 1.11, 1.21 — [EIA STEO Table 4a](https://www.eia.gov/outlooks/steo/pdf/steo_full.pdf)
- STEO, retail: diesel $5.19/gal in 2026 and $4.49 in 2027; gasoline $3.91 and $3.56 — [EIA STEO](https://www.eia.gov/outlooks/steo/)
- STEO shut-ins in the Middle East: peak 10.9 million b/d in May, 5.8 in August, 4.8 in September, forecast 4.5 for 4Q26 and 2.7 for 1Q27. Most production returns by end-2Q27 — [EIA STEO](https://www.eia.gov/outlooks/steo/pdf/steo_full.pdf)
- IEA October OMR: 2026 demand down 2.6 million b/d to 102.4; supply down 5.8 to 100.7; 2027 supply up 7.7 and demand up about 2. Global observed stocks 509 million barrels below end-February, with on-land stocks at their lowest since at least 2016 — [IEA OMR October 2026](https://www.iea.org/reports/oil-market-report-october-2026)
- IEA, September flows: Gulf crude exports 13.9 million b/d (over 75% of pre-war), Hormuz flows 10.9 million b/d, bypass exports 5.6 million b/d. Middle East product exports 1.9 million b/d against 4.7 pre-war; LPG 670,000 b/d against 1.5 million — [IEA OMR October 2026](https://www.iea.org/reports/oil-market-report-october-2026)
- Diesel exceeded $200/b at its September high, and benchmarks remain nearly double crude. Global diesel exports in September were 700,000 b/d lower year on year — [IEA OMR October 2026](https://www.iea.org/reports/oil-market-report-october-2026)

#### Current status: refining margins
- Utilization averaged more than 95% in May-September 2026, the highest since 1998, though total output was only the highest since 2019 because capacity is 4% lower — [EIA, Oct 22 2026](https://www.eia.gov/todayinenergy/detail.php?id=68344)
- 3Q26: gasoline crack more than double a year ago; distillate and jet almost triple — [EIA, Oct 5 2026](https://www.eia.gov/todayinenergy/detail.php?id=68245)
- Since May, the NYH gasoline crack has averaged about $1/gal above 2025. Since March, the NYH distillate crack has averaged 74 cents/gal over gasoline — [EIA, Sep 4 2026](https://www.eia.gov/todayinenergy/detail.php?id=68104)
- PADD 3 utilization exceeded 98% in September; PADDs 2 and 4 are at or near capacity on discounted Canadian crude — [OGJ on DBRS](https://www.ogj.com/general-interest/economics-markets/news/55408732/morningstar-dbrs-global-diesel-squeeze-boosts-us-refiners)
- Computed from STEO Table 2 wholesale prices, the diesel crack against Brent is $28.40/b in 2025, $63.70 in 2026, $72.97 in 4Q26 and $46.46 in 2027. The gasoline crack is $21.26, $36.40 and $25.46 for the three years — [EIA STEO Table 2](https://www.eia.gov/outlooks/steo/pdf/steo_full.pdf)

#### Current status: SPR and emergency stocks
- SPR stood at 282.6 million barrels on Oct 23, against 409.1 a year earlier — [EIA WPSR Table 1](https://ir.eia.gov/wpsr/table1.csv). OGJ calls that the lowest since 1982 — [OGJ, Oct 30](https://www.ogj.com/general-interest/economics-markets/article/55415795/oil-moves-higher-just-before-midterms)
- On Oct 29 DOE awarded more than 40 million barrels from Big Hill and Bryan Mound, completing the 172 million barrel release. It says more than 216 million barrels return beginning early next year, including 44 million premium barrels worth more than $4 billion — [DOE](https://www.energy.gov/hgeo/opr/articles/energy-department-awards-contracts-strategic-petroleum-reserve-part-president)
- If all 40 million is drawn, physical stocks fall to about 244 million barrels (from 283.8), below the 252 million barrel threshold that applies to certain limited drawdowns. That threshold does not apply to exchanges — [OGJ, Sep 2026](https://www.ogj.com/general-interest/government/news/55408696/us-seeks-to-release-another-40-million-bbl-from-spr-despite-low-inventory-levels)
- Deliveries are scheduled for November and December. Five earlier solicitations awarded more than 133 million barrels. The premium is 25% — [OGJ](https://www.ogj.com/general-interest/government/news/55408696/us-seeks-to-release-another-40-million-bbl-from-spr-despite-low-inventory-levels)
- June's 40 million barrel offer drew one company for about 500,000 barrels, on concerns over repayment premiums and crude quality requirements — [OGJ](https://www.ogj.com/general-interest/government/news/55408696/us-seeks-to-release-another-40-million-bbl-from-spr-despite-low-inventory-levels)
- GAO said in May that, as of last December with stocks above 410 million barrels, the SPR could withdraw at only 61% of design rate and fill at 56%, with more than a quarter of inventory unavailable because of construction and cavern outages — [OGJ on GAO](https://www.ogj.com/general-interest/government/news/55408696/us-seeks-to-release-another-40-million-bbl-from-spr-despite-low-inventory-levels)
- IEA: about 325 million of the 400 million barrels pledged on Mar 11 had been released by Oct 2 — [IEA](https://www.iea.org/news/executive-director-participates-in-g7-leaders-meeting-on-energy-security-and-markets). EU governments are to release 42 million more barrels over three months, half of it diesel — [OilPrice, Oct 30](https://oilprice.com/Energy/Oil-Prices/Oil-Traders-Brace-for-a-Wild-Week-as-Brent-Approaches-120.html)
- DOE is offering 315,000 barrels of diesel, one-third of its Northeast reserve — [OilPrice, Oct 23](https://oilprice.com/Energy/Energy-General/120-Oil-Is-Almost-Here-and-Trump-Has-Few-Good-Options.html)

#### Current status: Jones Act
- Trump announced a 60-day waiver in March. DHS issued it on Mar 17 — [EIA, Mar 26 2026](https://www.eia.gov/todayinenergy/detail.php?id=67386); [gCaptain caption](https://gcaptain.com/jones-act-waiver-faces-new-scrutiny-over-foreign-crews-taxes/)
- On Aug 10 it was extended 90 days from Aug 17, the longest suspension in the law's history. Blanket relief was replaced with case-by-case voyage review, including checks on US vessel availability — [Reuters via gCaptain](https://gcaptain.com/white-house-extends-jones-act-waiver-in-longest-suspension-in-laws-history/); [gCaptain](https://gcaptain.com/jones-act-waiver-extension-deepens-divide-over-u-s-maritime-policy/)
- Computed, 90 days from Aug 17 runs to about Nov 14-15. No further extension was found.

#### Current status: EPA waivers (through Nov 13)
- Texas diesel waiver issued Oct 5 and renewed Oct 20 through Nov 13, lifting TxLED and related diesel requirements. Arctic diesel waiver renewed serially since July, current window Oct 25-Nov 13. Boutique-fuel waiver for wintertime gasoline, renewed Oct 20. Summer waivers allowed a single national gasoline pool with 9-15% ethanol at a common RVP — [EPA fuel waivers](https://www.epa.gov/enforcement/fuel-waivers)

#### Current status: OPEC+
- IEA September table: Saudi Arabia 8.30 million b/d against a 10.48 implied target; Iraq 4.10 against 4.43; Kuwait 1.49 against 2.68; Russia 8.43 against 9.95; Kazakhstan 1.86 against 1.63. Total OPEC+ 34.80 million b/d. Effective spare capacity is shown at only 0.27 million b/d — [IEA OMR October 2026](https://www.iea.org/reports/oil-market-report-october-2026)
- Saudi output jumped from 5.97 to 8.30 million b/d in September — [IEA OMR October 2026](https://www.iea.org/reports/oil-market-report-october-2026). EIA's shut-in table implies about 8.8 (10.5 less 1.7) — [EIA STEO](https://www.eia.gov/outlooks/steo/pdf/steo_full.pdf)
- OPEC+ ministers said on Oct 12 in Riyadh that shipping and insurance costs exceed 33% of commodity value. OGJ notes the statement, as reported, did not explain how that was calculated — [OGJ](https://www.ogj.com/general-interest/economics-markets/news/55411460/opec-warns-soaring-shipping-insurance-costs-impede-oil-flows)
- OPEC+ was due to meet virtually on Sunday Nov 1, with members expected to hold output — [OGJ, Oct 30](https://www.ogj.com/general-interest/economics-markets/article/55415795/oil-moves-higher-just-before-midterms)

#### Current status: midstream and FERC
- Final order: PPI-FG-0.55% for five years from July 1 2026, Docket RM26-6-000, 195 FERC ¶ 61,062, issued Apr 24 and effective Jun 29. The 2020 review set PPI-FG+0.78% for the prior period. A January 2022 rehearing order was later vacated in LEPA v. FERC, 109 F.4th 543 (D.C. Cir. 2024) — [FERC order](https://www.govinfo.gov/content/pkg/FR-2026-04-28/pdf/2026-08264.pdf)
- Chairman Swett and Commissioners Rosner and See concurred; Commissioner Chang dissented — [FERC order](https://www.govinfo.gov/content/pkg/FR-2026-04-28/pdf/2026-08264.pdf)
- Eight liquids projects finished between January 2025 and June 2026, mostly NGL: Bahia (600,000 b/d), Coastal Bend, Hiland Express, BANGL, the SFPP East Line, Santa Ynez, Seahawk and Seminole Red. Fourteen more are announced, including Bridger, Flanagan South, Enbridge Mainline Optimization and Western Gateway — [EIA, Aug 26 2026](https://www.eia.gov/todayinenergy/detail.php?id=68024)
- Sable's Santa Ynez system restarted under a March Defense Production Act order. A federal judge ruled on Aug 19 that it can continue under federal oversight — [OGJ](https://www.ogj.com/general-interest/government/news/55400035/federal-judge-allows-sable-offshore-to-continue-california-pipeline-operations)

#### Current status: renewable fuels
- EPA's 2026-27 RFS rule was announced Mar 27, published Apr 1 and effective Jun 15. It sets higher volumes, removes eRINs and cuts the 2025 cellulosic volume from 1.38 to 1.21 billion RINs — [EPA rule, FR Apr 1 2026](https://www.federalregister.gov/documents/2026/04/01/2026-06275/renewable-fuel-standard-rfs-program-standards-for-2026-and-2027-partial-waiver-of-2025-cellulosic); [EIA, Jun 10 2026](https://www.eia.gov/todayinenergy/detail.php?id=67765)
- EPA extended the 2025 compliance reporting deadline on Sep 4 — [FR Sep 4 2026](https://www.federalregister.gov/documents/2026/09/04/2026-18132/renewable-fuel-standard-rfs-program-extension-of-2025-compliance-reporting-deadline)

#### 2026 shock timeline
- Feb 11: EIA forecasts Brent at $58/b in 2026 and $53/b in 2027 on persistent stock builds — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67164)
- Feb 28: US and Israel launch strikes on Iran — [IEA OMR March 2026](https://www.iea.org/reports/oil-market-report-march-2026). Hormuz flows drop from about 20 million b/d to a trickle — [IEA OMR March 2026](https://www.iea.org/reports/oil-market-report-march-2026)
- Mar 11: IEA 400 million barrel collective action — [IEA](https://www.iea.org/news/executive-director-participates-in-g7-leaders-meeting-on-energy-security-and-markets)
- Mar 12: Brent passes $100/b; it ends Q1 at $118, the largest quarterly rise on an inflation-adjusted basis in data back to 1988 — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67424)
- April: US petroleum exports hit a record 13.6 million b/d, with crude 5.6, propane over 2.0 and distillate 1.6 — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67825)
- Apr 28: UAE announces it is leaving OPEC, effective May 1 — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67804)
- Apr 29: 2Q Brent futures high of $118 — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67865)
- May: global supply trough of 94.5 million b/d, 13.6 million below pre-conflict — [IEA OMR June 2026](https://www.iea.org/reports/oil-market-report-june-2026)
- Jun 17: US-Iran MOU; Brent falls to $72 by Jun 26 — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67865)
- Jul 7: strikes resume; Brent passes $100 on Jul 23 — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=68245)
- Sep 11: bombing of the Saudi East-West Pipeline — [IEA OMR October 2026](https://www.iea.org/reports/oil-market-report-october-2026). The line had been carrying more than 5 million b/d to Yanbu, and Brent spot reached $131/b on Sep 15 — [EIA STEO](https://www.eia.gov/outlooks/steo/pdf/steo_full.pdf)
- Sep 22: partial East-West restart; AAA diesel record the same day — [EIA STEO](https://www.eia.gov/outlooks/steo/pdf/steo_full.pdf); [AAA](https://gasprices.aaa.com/)
- Sep 29: 40 million barrel SPR exchange offered, with Energy Secretary Wright criticizing European members for releasing only a fraction of pledges — [OGJ](https://www.ogj.com/general-interest/government/news/55408696/us-seeks-to-release-another-40-million-bbl-from-spr-despite-low-inventory-levels)
- Oct 2: G7 leaders' call on diesel, with the IEA tasked to develop options — [IEA](https://www.iea.org/news/executive-director-participates-in-g7-leaders-meeting-on-energy-security-and-markets)
- Oct 8: Hurricane Isaias shut-ins in the Gulf and renewed vessel attacks lift oil 5% — [OGJ](https://www.ogj.com/general-interest/economics-markets/news/55410621/oil-jumps-5-as-hormuz-tanker-attacks-escalate-us-gulf-hurricane-shuts-in-production). Trump posts that the US will not attack Iran before the midterms — [OilPrice, Zerohedge reprint](https://oilprice.com/Energy/Oil-Prices/Oil-Prices-Plunge-as-Trump-Rules-Out-Iran-Strikes-Before-Midterms.html)
- Oct 8: Crescent agrees to buy Devon's Eagle Ford assets for about $4.2 billion — [OGJ](https://www.ogj.com/general-interest/companies/news/55410522/crescent-energy-to-acquire-eagle-ford-assets-from-devon-for-42-billion)
- Oct 23: first Russian diesel cargo under a Trump-Moscow deal reported en route from Primorsk to New York, delivery expected Nov 7 — [OilPrice](https://oilprice.com/Energy/Energy-General/120-Oil-Is-Almost-Here-and-Trump-Has-Few-Good-Options.html)
- Oct 30: Valero agrees to pay $320.5 million for the shut LyondellBasell Houston refinery and plans to restart 165,000 b/d of light-sweet processing by year-end 2027. The deal includes 700 acres, 13.5 million barrels of storage, docks and rail. Closing is expected by year-end — [OGJ](https://www.ogj.com/general-interest/companies/news/55415528/valero-to-acquire-former-lyondellbasell-houston-oil-refinery-restart-165000-b-d-by-end-2027)
- Oct 30: OGJ reports expectations of re-escalation after the Nov 3 midterms and estimates Hormuz flows at about 49% of pre-war, or 8.5 million b/d — [OGJ](https://www.ogj.com/general-interest/economics-markets/article/55415795/oil-moves-higher-just-before-midterms)

#### History: 2024 to February 2026
- Brent fell from $81 in 2024 to $69 in 2025, the lowest since 2020. WTI fell from $77 to $65 — [EIA STEO](https://www.eia.gov/outlooks/steo/); [EIA, Jan 5 2026](https://www.eia.gov/todayinenergy/detail.php?id=66944); [EIA, Jul 9 2026](https://www.eia.gov/todayinenergy/detail.php?id=67844)
- 2H25 implied stock builds exceeded 2.5 million b/d, the largest since 2000 outside 2020, as OPEC+ raised targets — [EIA, Jan 5 2026](https://www.eia.gov/todayinenergy/detail.php?id=66944)
- OPEC+ reconfirmed in early 2026 that it would hold quotas through March — [IEA OMR February 2026](https://www.iea.org/reports/oil-market-report-february-2026)
- US crude output hit a record 13.6 million b/d in 2025 (later restated near 13.7), with the Permian 48% of the total at 6.6 million b/d — [EIA, Mar 31 2026](https://www.eia.gov/todayinenergy/detail.php?id=67404)
- Crude exports fell 3% to 4.0 million b/d in 2025, the first annual decline since 2021, with more barrels going to SPR fill and refiners — [EIA, Mar 10 2026](https://www.eia.gov/todayinenergy/detail.php?id=67324)
- L48 monthly rigs fell from 750 in December 2022 to 517 in October 2025, while production stayed at records — [EIA, Nov 17 2025](https://www.eia.gov/todayinenergy/detail.php?id=66645)

#### History: refinery closures
- Phillips 66 Rodeo ended petroleum refining in early 2024; Marathon Martinez closed in 2020 — [EIA, Jul 9 2025](https://www.eia.gov/todayinenergy/detail.php?id=65704)
- LyondellBasell Houston (263,776 b/cd) closed in March 2025; Phillips 66 Los Angeles (138,700 b/cd) in October 2025. Together that is about 400,000 b/d. Valero Benicia (145,000 b/d) was removed from monthly capacity estimates in March 2026 — [EIA, Jun 29 2026](https://www.eia.gov/todayinenergy/detail.php?id=67807)
- US capacity was 18.2 million b/cd on Jan 1 2026, down more than 250,000 b/cd in a year, with 130 operable refineries — [EIA, Jun 29 2026](https://www.eia.gov/todayinenergy/detail.php?id=67807)
- Phillips 66 Los Angeles and Valero Benicia together were about 17-18% of California capacity — [EIA, Jul 9 2025](https://www.eia.gov/todayinenergy/detail.php?id=65704); [Haas](https://energyathaas.wordpress.com/2026/10/26/big-oils-billion-dollar-california-oopsie/)

#### History: consolidation
- Filing dates in EDGAR mark the end of independent reporting: Pioneer filed Form 15 on May 13 2024 — [EDGAR](https://data.sec.gov/submissions/CIK0001038357.json); Marathon Oil on Dec 2 2024, after NYSE delisting on Nov 22 — [EDGAR](https://data.sec.gov/submissions/CIK0000101778.json); Hess on Jul 28 2025, after delisting on Jul 18 — [EDGAR](https://data.sec.gov/submissions/CIK0000004447.json); Civitas on Feb 10 2026 — [EDGAR](https://data.sec.gov/submissions/CIK0001509589.json); Coterra on May 19 2026 — [EDGAR](https://data.sec.gov/submissions/CIK0000858470.json)
- ConocoPhillips confirms completing the Marathon Oil acquisition — [ConocoPhillips](https://www.conocophillips.com/news-media/story/conocophillips-completes-acquisition-of-marathon-oil-corporation/). Devon describes "combining with Coterra" as a 2026 step — [OGJ](https://www.ogj.com/general-interest/companies/news/55410522/crescent-energy-to-acquire-eagle-ford-assets-from-devon-for-42-billion)
- Latest round: Crescent is buying from Devon 90,000 net acres, about 68,000 boe/d, and more than 600 net locations, with $140 million in targeted annual synergies. Devon is using proceeds for buybacks and debt, and refocusing on the Permian — [OGJ](https://www.ogj.com/general-interest/companies/news/55410522/crescent-energy-to-acquire-eagle-ford-assets-from-devon-for-42-billion)

#### History: federal policy
- EPA rescinded the GHG Endangerment Finding and vehicle GHG standards in a rule published Feb 18 2026 — [Federal Register](https://www.federalregister.gov/documents/2026/02/18/2026-03157/rescission-of-the-greenhouse-gas-endangerment-finding-and-motor-vehicle-greenhouse-gas-emission)
- BLM issued NPR-A categorical exclusions on Oct 8, and Interior outlined further offshore and onshore sales — [OGJ](https://www.ogj.com/general-interest/government/news/55411670/interior-streamlines-arctic-nepa-reviews-outlines-upcoming-offshore-and-onshore-lease-sales)
- The US temporarily waived sanctions on Russian oil on water during the crisis — [IEA OMR May 2026](https://www.iea.org/reports/oil-market-report-may-2026)

### Inferences
- The forecast swing from $58 to $96 for 2026 is itself the lesson: a pre-war oversupply consensus sits under today's prices, and it is why 2027 forecasts fall so quickly. EIA's 4Q27 Brent of $74 is above its pre-war $53, so even the "normalized" path embeds a much higher price.
- OPEC+ quota math has been irrelevant since March: the shortfalls in the IEA table are physical, not policy. The effective spare capacity figure is small because stranded Gulf barrels are not deliverable, which is the core risk: spare capacity sits behind the chokepoint.
- The week-over-week production swing (13.269 to 13.992 million b/d) looks like hurricane recovery in the federal Gulf after Isaias. That timing is inferred; EIA did not say so in what was read.
- Valero's purchase price works out to about $1,942 per daily barrel of restart capacity (Computed, acquisition only; restart capex was not seen). That is cheap relative to any new build and shows how the market now values existing brownfield refining.
- Physical SPR could be near 240-245 million barrels by year-end if all awards are lifted.

### Gaps
- Outcome of the Nov 1 OPEC+ meeting is not known. opec.org was blocked, and the 2025 schedule of quota increases could not be confirmed in OPEC's own documents.
- The latest monthly export data after April was not captured because EIA started returning 403. The April crude record of 5.6 million b/d may have been surpassed.
- The 2026 peak in WTI spot was not computed. EIA's daily WTI table shows $85.23 on Sep 25 between $95.88 and $99.37, which may be a data anomaly.
- Sources disagree on Hormuz flows: IEA 10.9 million b/d in September; OGJ 8.5 million b/d (49%) around Oct 30, implying a 17.3 million b/d pre-war base against IEA's about 20; and an FT figure via OGJ of near 90% in late September, then about 4 million b/d on Oct 6. These reflect different definitions and days.
- EIA dates the closure variously as Feb 28 and Mar 2 across its articles.
- LyondellBasell capacity is 263,776 b/cd per EIA and 268,000 b/d per OGJ.
- Deal values for Exxon-Pioneer, Chevron-Hess, ConocoPhillips-Marathon, Diamondback-Endeavor, SM-Civitas and Devon-Coterra were not confirmed. EDGAR confirms only reporting end-dates. Civitas's acquirer was not confirmed from a read source.
- Statutory basis for the BBG sales, the status of California's margin cap and SB X1-2 implementation, and any deepwater crude export port licensing status were not confirmed.
- The RFS final volume table could not be extracted, so 2026-27 volumes are not reported here.
- Mars printed at $148.60 in OilPrice's table, which looks out of line with every other marker and was excluded.

## What are the live disagreements, and what is the strongest evidence on each side?

### Takeaway
The biggest fights are about scarcity and who bears it. Should the US keep exporting diesel at $6 retail? Has the SPR been drawn too far? Does the Jones Act waiver help consumers or refiners? Will shale respond to $100 oil? Is the 2027 outlook a glut or a higher floor? On most of these the evidence points to a refining and logistics bottleneck that US crude growth alone cannot fix.

### Cited Findings

#### 1. Diesel export limits
- Case for: Politico reported on Sep 23 that the administration was considering limits on diesel exports — [OGJ on DBRS](https://www.ogj.com/general-interest/economics-markets/news/55408732/morningstar-dbrs-global-diesel-squeeze-boosts-us-refiners). US net distillate exports ran 1.61 million b/d in 3Q26 — [EIA STEO Table 4a](https://www.eia.gov/outlooks/steo/pdf/steo_full.pdf). PADD 1 distillate stocks are 32% below normal — [EIA STEO](https://www.eia.gov/outlooks/steo/pdf/steo_full.pdf)
- Case against: DBRS says limits could first lift inventories and cut prices, but would hurt Gulf refinery economics because surplus diesel cannot easily reach other US markets. Refiners could then cut runs, which would tighten gasoline and jet and widen Brent-WTI — [OGJ on DBRS](https://www.ogj.com/general-interest/economics-markets/news/55408732/morningstar-dbrs-global-diesel-squeeze-boosts-us-refiners)

#### 2. Is the SPR drawn too far?
- Concerned: stocks are at their lowest since 1982, and GAO reports degraded drawdown capability at much higher inventory levels — [OGJ](https://www.ogj.com/general-interest/government/news/55408696/us-seeks-to-release-another-40-million-bbl-from-spr-despite-low-inventory-levels)
- Executives are split on the true floor: 31% say 100-150 million barrels, 21% say 50-100 million, and 19% say 250-300 million — [Dallas Fed Q3 2026](https://www.dallasfed.org/research/surveys/des/2026/2603). One respondent models 90% recovery in phase 2 and 3 caverns and 50% in phase 1 — [Dallas Fed Q3 2026 special comments](https://www.dallasfed.org/research/surveys/des/2026/2603)
- Defended: DOE says exchanges return 216 million barrels for 172 million at no taxpayer cost — [DOE](https://www.energy.gov/hgeo/opr/articles/energy-department-awards-contracts-strategic-petroleum-reserve-part-president). IEA says the collective action played "a significant role in plugging the supply gap" — [IEA](https://www.iea.org/news/executive-director-participates-in-g7-leaders-meeting-on-energy-security-and-markets)

#### 3. Jones Act waiver
- For: the White House says data show "a significant increase in domestic deliveries" of gasoline, diesel and jet — [Reuters via gCaptain](https://gcaptain.com/white-house-extends-jones-act-waiver-in-longest-suspension-in-laws-history/). EIA says waiver shipments have partly offset lower imports — [EIA, Sep 4 2026](https://www.eia.gov/todayinenergy/detail.php?id=68104)
- Against: OSG's CEO says refiners and distributors won while consumers saw little — [gCaptain](https://gcaptain.com/refiners-not-consumers-are-biggest-winners-from-jones-act-waiver-osg-ceo-says/). House Republican leaders urged expiry — [gCaptain headline, Jul 1](https://gcaptain.com/tag/jones-act/feed/)
- Oversight: a Bloomberg Government investigation found at least a dozen foreign vessels moving more than $40 million in product outside MARAD's public records, and gCaptain found 14 further unreported voyages. Rep. Carbajal wrote to DHS on Oct 16 — [gCaptain](https://gcaptain.com/jones-act-waiver-faces-new-scrutiny-over-foreign-crews-taxes/)

#### 4. Will shale respond?
- Yes: rigs are up 57 year on year — [OGJ](https://www.ogj.com/drilling-production/news/55415736/canada-rig-count-increases-us-count-holds). STEO has 14.3 million b/d in 2027 — [EIA STEO](https://www.eia.gov/outlooks/steo/). Lance says US output could top 14-14.5 million b/d if prices hold — [OGJ](https://www.ogj.com/general-interest/economics-markets/news/55409593/conocophillips-chairman-sees-oil-price-floor-rising-towards-70-bbl)
- Muted: large E&Ps favor distributions over capex. Costs and delivery times are rising, with supplier delivery index 36.2. One executive says companies must budget on $65-70 oil, and one service firm reports "little to no growth in demand" with "bottlenecks in bringing new wells online" — [Dallas Fed Q3 2026](https://www.dallasfed.org/research/surveys/des/2026/2603)
- EIA has the Permian up just 3% in 2026 despite WTI at $84 through August — [EIA, Sep 10 2026](https://www.eia.gov/todayinenergy/detail.php?id=68125). Inventory quality is questioned by Kimmeridge — [OGJ](https://www.ogj.com/general-interest/economics-markets/news/55408195/kimmeridge-us-shale-oil-reserve-replacement-weakens-as-gas-remains-abundant)

#### 5. 2027: glut or higher floor?
- Glut: IEA has supply up 7.7 million b/d in 2027 against demand up 2, and sees an "eventual surplus" — [IEA OMR October 2026](https://www.iea.org/reports/oil-market-report-october-2026). EIA has Brent at $74 by 4Q27 — [EIA STEO](https://www.eia.gov/outlooks/steo/pdf/steo_full.pdf)
- Higher floor: Lance sees a $70 floor — [OGJ](https://www.ogj.com/general-interest/economics-markets/news/55409593/conocophillips-chairman-sees-oil-price-floor-rising-towards-70-bbl). Executives expect $79 in two years and $82 in five. 28% expect Gulf exports normal by 2Q27, but 21% say 2028 or later — [Dallas Fed Q3 2026](https://www.dallasfed.org/research/surveys/des/2026/2603)
- Stock rebuilding is a counterweight: global stocks are 509 million barrels below pre-war, on-land stocks are at their lowest since at least 2016, and Aramco's CEO calls buffers "scarily thin" — [IEA](https://www.iea.org/reports/oil-market-report-october-2026); [OGJ](https://www.ogj.com/general-interest/economics-markets/news/55409593/conocophillips-chairman-sees-oil-price-floor-rising-towards-70-bbl)

#### 6. How long does the diesel squeeze last?
- Short: Secretary Wright said on Oct 18 that gasoline and diesel had "peaked" — [OilPrice, Zerohedge reprint of ABC comments](https://oilprice.com/Energy/Gas-Prices/Wright-Says-Gas-Prices-Peaked-As-Brent-Holds-Above-108.html). EIA sees retail diesel near $4.50 in 2027 — [EIA STEO](https://www.eia.gov/outlooks/steo/)
- Long: IEA sees constrained middle distillates "well into 2027" — [IEA OMR October 2026](https://www.iea.org/reports/oil-market-report-october-2026). 48% of executives expect the diesel spread to take more than four quarters to normalize — [Dallas Fed Q3 2026](https://www.dallasfed.org/research/surveys/des/2026/2603). EIA's weekly diesel price rose from $6.179 to $6.352 between Oct 12 and Oct 26 — [EIA GDFU](https://www.eia.gov/petroleum/gasdiesel/)
- Russia's diesel loss is structural in this debate: more than 780,000 b/d exported in 2025, just under 10% of global exports, with restrictions extended into October — [OGJ on DBRS](https://www.ogj.com/general-interest/economics-markets/news/55408732/morningstar-dbrs-global-diesel-squeeze-boosts-us-refiners). Initial Russian shipments under the Trump deal cover less than a tenth of daily US diesel use — [OilPrice, Oct 27](https://oilprice.com/Energy/Crude-Oil/The-Diesel-Crisis-Is-Here-To-Stay.html)

#### 7. Refinery closures: policy failure or bad business?
- Policy: California's SB X1-2 and ABX2-1 may have been "the last straw," and Valero's CEO called the state's regulation the most stringent in North America — [Haas](https://energyathaas.wordpress.com/2026/10/26/big-oils-billion-dollar-california-oopsie/)
- Economics: Valero's West Coast segment lost money in about 30% of quarters since 2004. Phillips 66's West Coast cumulative adjusted pre-tax result was -$1.1 billion over 2012-2025. The best fifth of quarters produced over 40% of margin — [Haas](https://energyathaas.wordpress.com/2026/10/26/big-oils-billion-dollar-california-oopsie/)
- Counterfactual: the two California plants would have earned $1.6-2.2 billion above operating costs by September 2026, about half of it in Q3, yet the LA-to-Gulf gasoline premium rose only about 4 cents after closure — [Haas](https://energyathaas.wordpress.com/2026/10/26/big-oils-billion-dollar-california-oopsie/)
- Politico reports the administration is seeking investors to restart idled plants, including in California, and Trump blames blue-state closures for high prices — [Haas, citing Politico](https://energyathaas.wordpress.com/2026/10/26/big-oils-billion-dollar-california-oopsie/)

#### 8. How much pain is the war's?
- The Brown tracker attributes all change since Feb 28 to the war, using the Feb 28 price adjusted for season as the counterfactual. Haas notes that this gets weaker over time given Ukrainian refinery strikes and the UAE's exit, which push in opposite directions — [Haas, Oct 12 2026](https://energyathaas.wordpress.com/2026/10/12/pain-at-the-pump-130-billion-and-counting/)
- One Dallas Fed respondent locates the problem downstream: "Refinery capacity is the choke point now for consumer fuel needs" — [Dallas Fed Q3 2026 comments](https://www.dallasfed.org/research/surveys/des/2026/2603)

#### 9. Oil pipeline index
- FERC majority: PPI-FG-0.55% using the middle 80% of cost changes, with LEPA's proposed adjustment for the change in oil pipeline ROE. It declined to use the 2019 cost data that 61 pipelines resubmitted in 2025. A concurring statement says revenues may rise at most about 4% a year, based largely on recent inflation — [FERC order](https://www.govinfo.gov/content/pkg/FR-2026-04-28/pdf/2026-08264.pdf)
- Dissent (Chang): argues the middle 50% set better fits the index's purpose and opposes the ROE adjustment, which it says creates a "stitching problem" with the 2019 data used in the 2020 review — [FERC order](https://www.govinfo.gov/content/pkg/FR-2026-04-28/pdf/2026-08264.pdf)

### Inferences
- Export limits look like a transfer from refiners and foreign buyers to domestic users, with a real risk of lower runs. That matters because refinery runs, not crude, are the constraint. The DBRS point that surplus diesel cannot easily reach other regions is the strongest argument against, and it interacts with the Jones Act: curbing exports without moving Gulf barrels to the Northeast would strand supply.
- The Jones Act waiver debate is really about incidence. In a market short of product, a logistics saving may lift netbacks to refiners more than it cuts retail prices, which is the OSG argument. No independent price-effect estimate was found for either side.
- The SPR debate has shifted from "how much oil" to "how much is deliverable." GAO's 61% figure predates a 30% fall in stocks.
- On shale, the likely answer is a modest and lagged response: STEO's 13.9 to 14.3 million b/d is about 3% growth in 2027 despite $100 spot oil today. Newell and Prest and similar work (see Gaps) would help frame this.
- Valero's Houston deal is a market vote for the "structural tightness" side, though it comes during a peak-margin moment, and Haas's data shows such moments are rare.

### Gaps
- Status of diesel export limits as of Nov 1: no formal action was found, but White House and Commerce sites were not checked.
- The GAO report itself was not read; only OGJ's summary was.
- No rigorous pass-through estimate for the 2026 waiver was found.
- Literature leads with metadata confirmed via Crossref, findings not re-read here: [Kilian 2009, AER](https://doi.org/10.1257/aer.99.3.1053) on separating supply and demand shocks; [Kellogg 2014, AER](https://doi.org/10.1257/aer.104.6.1698) on uncertainty and Texas drilling; [Newell and Prest 2019, Energy Journal](https://doi.org/10.5547/01956574.40.3.rnew) on the shale price response; [Borenstein and Kellogg 2014, Energy Journal](https://doi.org/10.5547/01956574.35.1.2) on who gained from discounted Midwest crude; [Borenstein, Cameron and Gilbert 1997, QJE](https://doi.org/10.1162/003355397555118) on asymmetric gasoline pass-through; [Anderson, Kellogg and Salant, "Hotelling Under Pressure"](https://doi.org/10.2139/ssrn.2537827); [Agerton and Upton, on crude differentials](https://doi.org/10.2139/ssrn.2942989). All seven predate this crisis.

## What do newcomers commonly get wrong?

### Takeaway
Most errors come from treating one number as the whole system: the rig count as supply, front-month Brent as the physical price, crude as the driver of pump prices, the SPR's headline stock as deliverable oil, or OPEC quotas as output.

### Cited Findings
- **"The US has plenty of oil, so why is the pump price high?"** One E&P executive voices exactly this — [Dallas Fed Q3 2026 comments](https://www.dallasfed.org/research/surveys/des/2026/2603). But the US is at once a 14 million b/d producer, a 6.4 million b/d crude importer, and a 4.8 million b/d net petroleum exporter — [EIA WPSR Table 1](https://ir.eia.gov/wpsr/table1.csv). Open export markets link US prices to scarce world product.
- **"Rig counts tell you supply."** EIA says the link has weakened: rigs fell from 750 to 517 while output hit records — [EIA, Nov 17 2025](https://www.eia.gov/todayinenergy/detail.php?id=66645). In 2025 rigs fell 5% and wells 1%, yet output rose — [EIA, Mar 31 2026](https://www.eia.gov/todayinenergy/detail.php?id=67404)
- **"Brent means one price."** In April, Dated was more than $25/b over futures. On Oct 27, Dated was $123.10 while futures that week ranged $114.90-$118.00 — [EIA, Apr 24 2026](https://www.eia.gov/todayinenergy/detail.php?id=67544); [EIA Brent](https://www.eia.gov/dnav/pet/hist/RBRTED.htm); [OGJ](https://www.ogj.com/general-interest/economics-markets/article/55415795/oil-moves-higher-just-before-midterms)
- **"Brent is North Sea oil."** WTI priced at Midland has been in the assessment since 2023 — [EIA, Apr 24 2026](https://www.eia.gov/todayinenergy/detail.php?id=67544)
- **"Pump prices follow crude."** At Oct 12, gasoline was up $1.37 and diesel $2.60 from counterfactual, against about $0.75 per gallon of crude — [Haas](https://energyathaas.wordpress.com/2026/10/12/pain-at-the-pump-130-billion-and-counting/)
- **"The crack spread is refinery profit."** Refiners keep roughly 60-75% of it before operating cost, and returns come in bursts. A California refinery typically clears $5-6/b above operating cost — [Haas](https://energyathaas.wordpress.com/2026/10/26/big-oils-billion-dollar-california-oopsie/)
- **"The crack spread is one number."** On Oct 23 the 3-2-1 was $45.48 against WTI and $26.90 against Dated (Computed, Example A). EIA's cited series use NYH prices against Dated Brent — [EIA, Oct 5 2026](https://www.eia.gov/todayinenergy/detail.php?id=68245)
- **"Refinery utilization of 93% means slack."** Utilization is relative to shrinking capacity. Output in 2026 is only the highest since 2019 despite utilization the highest since 1998 — [EIA, Oct 22 2026](https://www.eia.gov/todayinenergy/detail.php?id=68344)
- **"A breakeven is a single number."** $43/b keeps existing wells running, $66/b justifies new ones, and large firms sit $9 below small firms on new wells — [Dallas Fed Q1 2026](https://www.dallasfed.org/research/surveys/des/2026/2601)
- **"Spot price drives drilling."** One executive says companies budget at $65-70 because of backwardation, even with spot WTI near $100 — [Dallas Fed Q3 2026](https://www.dallasfed.org/research/surveys/des/2026/2603)
- **"SPR releases are sales, and the stock is all usable."** The 2026 release is an exchange — [EIA, Apr 30 2026](https://www.eia.gov/todayinenergy/detail.php?id=67625). More than a quarter of inventory was unavailable at last December's level — [OGJ on GAO](https://www.ogj.com/general-interest/government/news/55408696/us-seeks-to-release-another-40-million-bbl-from-spr-despite-low-inventory-levels)
- **"Offering is the same as releasing."** June's 40 million barrel offer moved about 0.5 million — [OGJ](https://www.ogj.com/general-interest/government/news/55408696/us-seeks-to-release-another-40-million-bbl-from-spr-despite-low-inventory-levels)
- **"OPEC+ quotas equal output."** Saudi Arabia produced 8.30 million b/d against a 10.48 target in September — [IEA OMR October 2026](https://www.iea.org/reports/oil-market-report-october-2026)
- **"California price spikes come from closures."** The LA-Gulf premium rose only about 4 cents, because California already priced at import cost. The 2026 spike is global, and the Gulf Coast crack rose almost as much — [Haas](https://energyathaas.wordpress.com/2026/10/26/big-oils-billion-dollar-california-oopsie/)
- **"Weekly production is a measured number."** It jumped 723,000 b/d in one week in October — [EIA WPSR Table 1](https://ir.eia.gov/wpsr/table1.csv). Table 1 also carries a crude adjustment line (+189,000 b/d) to balance the data — [EIA WPSR Table 1](https://ir.eia.gov/wpsr/table1.csv)
- **"An EIA figure is final."** EIA articles through July put 2025 output at 13.6 million b/d; the current STEO says 13.7 — [EIA, Jul 9 2026](https://www.eia.gov/todayinenergy/detail.php?id=67844); [EIA STEO](https://www.eia.gov/outlooks/steo/). Always date EIA figures.
- **"High prices automatically mean EV adoption."** Haas's review finds short-term spikes are unlikely to drive widespread electrification on their own — [Haas, Sep 21 2026](https://energyathaas.wordpress.com/2026/09/21/fuel-price-spikes-and-the-clean-transportation-revolution/)

### Inferences
- A useful habit is to ask of any price: where, when, what quality, and against which marker. Most headline confusion in 2026 comes from skipping those four questions.
- Treat EIA annual claims as vintage-dated. Its Mar 31 2026 article pairs $61 and $62 Permian breakevens "in 2025" with a $77 average, which is the 2024 WTI price, and the Dallas Fed reports Permian at $65 in the prior year's survey. That points to a lag in survey labeling.

### Gaps
- Fiscal and tax misconceptions (state gasoline tax incidence, 45Z, federal tax holidays) were not researched in this pass.
- The share of US refining geared to heavy sour crude was not retrieved, so the export-and-import point rests on qualitative EIA language.

## Which leading indicators, data releases and calendar events do practitioners track?

### Takeaway
Right now the highest-signal watchlist is physical: Hormuz transits, tanker rates, the Dated-to-futures gap, ULSD cracks, PADD 1 distillate, Cushing, and SPR draws. For the next two weeks the dates that matter are Nov 1 (OPEC+), Nov 3 (midterms), Nov 4 and 10 (WPSR, STEO), and Nov 13-15 (EPA waiver and Jones Act expiries).

### Cited Findings

#### Near-term calendar
- Nov 1: OPEC+ virtual meeting — [OGJ](https://www.ogj.com/general-interest/economics-markets/article/55415795/oil-moves-higher-just-before-midterms)
- Nov 3: US midterms; next EIA Gasoline and Diesel Fuel Update — [OGJ](https://www.ogj.com/general-interest/economics-markets/article/55415795/oil-moves-higher-just-before-midterms); [EIA GDFU](https://www.eia.gov/petroleum/gasdiesel/)
- Nov 4: next WPSR — [EIA Cushing page](https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?n=PET&s=W_EPC0_SAX_YCUOK_MBBL&f=W)
- Nov 7: first Russian diesel cargo due in New York — [OilPrice](https://oilprice.com/Energy/Energy-General/120-Oil-Is-Almost-Here-and-Trump-Has-Few-Good-Options.html)
- Nov 10: next STEO — [EIA STEO](https://www.eia.gov/outlooks/steo/)
- Nov 13: EPA Texas diesel and Arctic diesel waivers end unless renewed — [EPA](https://www.epa.gov/enforcement/fuel-waivers)
- About Nov 14-15 (Computed): Jones Act waiver term ends unless renewed — [gCaptain](https://gcaptain.com/jones-act-waiver-extension-deepens-divide-over-u-s-maritime-policy/)
- November-December: 40 million barrel SPR deliveries — [OGJ](https://www.ogj.com/general-interest/government/news/55408696/us-seeks-to-release-another-40-million-bbl-from-spr-despite-low-inventory-levels)
- Through November: Atlantic hurricane season — [EIA, Sep 10 2026](https://www.eia.gov/todayinenergy/detail.php?id=68125)
- Dec 16: next Dallas Fed Energy Survey — [Dallas Fed](https://www.dallasfed.org/research/surveys/des/2026/2603)
- December: possible Fed rate increase signaled by three officials, relevant to macro demand and the dollar — [OGJ](https://www.ogj.com/general-interest/economics-markets/article/55415795/oil-moves-higher-just-before-midterms)
- By year-end: Valero-LyondellBasell closing — [OGJ](https://www.ogj.com/general-interest/companies/news/55415528/valero-to-acquire-former-lyondellbasell-houston-oil-refinery-restart-165000-b-d-by-end-2027)
- Early 2027: DOE says SPR returns begin — [DOE](https://www.energy.gov/hgeo/opr/articles/energy-department-awards-contracts-strategic-petroleum-reserve-part-president). ADNOC's second 1.5 million b/d Fujairah pipeline is due — [OilPrice](https://oilprice.com/Energy/Oil-Prices/Oil-Traders-Brace-for-a-Wild-Week-as-Brent-Approaches-120.html)
- April 2027: EIA's projected low in East Coast distillate stocks, 22.6 million barrels — [EIA STEO](https://www.eia.gov/outlooks/steo/pdf/steo_full.pdf)

#### Recurring data
- EIA WPSR, weekly: stocks, runs, exports, SPR, Cushing — [EIA](https://www.eia.gov/petroleum/supply/weekly/)
- EIA Gasoline and Diesel Fuel Update, weekly — [EIA](https://www.eia.gov/petroleum/gasdiesel/)
- AAA daily retail averages, also the input to the Brown tracker — [AAA](https://gasprices.aaa.com/); [Haas](https://energyathaas.wordpress.com/2026/10/12/pain-at-the-pump-130-billion-and-counting/)
- Baker Hughes rig count, released Fridays — [OGJ](https://www.ogj.com/drilling-production/news/55415736/canada-rig-count-increases-us-count-holds)
- Primary Vision Frac Spread Count, weekly — [OilPrice](https://oilprice.com/Energy/Energy-General/US-Oil-Gas-Drillers-Still-on-Hold.html)
- EIA STEO, monthly, plus quarterly Today in Energy price reviews — [EIA STEO](https://www.eia.gov/outlooks/steo/); [EIA, Oct 5 2026](https://www.eia.gov/todayinenergy/detail.php?id=68245)
- IEA Oil Market Report, monthly, the best open source for the OPEC+ compliance table — [IEA](https://www.iea.org/reports/oil-market-report-october-2026)
- Dallas Fed Energy Survey, quarterly. Breakeven questions appear in the first-quarter survey — [Dallas Fed Q1 2026](https://www.dallasfed.org/research/surveys/des/2026/2601)
- EIA Refinery Capacity Report, annual, data as of Jan 1, published in June — [EIA, Jun 29 2026](https://www.eia.gov/todayinenergy/detail.php?id=67807)
- EIA Liquids Pipeline Projects Database, annual, more than 280 projects — [EIA, Aug 26 2026](https://www.eia.gov/todayinenergy/detail.php?id=68024)
- FERC annual index multiplier, in May, for July 1 — [FERC notice](https://www.govinfo.gov/content/pkg/FR-2026-05-19/pdf/2026-09998.pdf)
- CFTC Commitments of Traders for positioning — [CFTC](https://www.cftc.gov/MarketReports/CommitmentsofTraders/index.htm). OilPrice describes "extremely bullish CTA positioning" on Oct 30 — [OilPrice](https://oilprice.com/Energy/Oil-Prices/Oil-Traders-Brace-for-a-Wild-Week-as-Brent-Approaches-120.html)
- OGJ's weekly statistics pages post crack spreads and refining margins from Baker & O'Brien, Muse Stancil and Pace, though the data sit in downloads — [OGJ refining feed](https://www.ogj.com/__rss/website-scheduled-content.xml?input=%7B%22sectionAlias%22%3A%22refining-processing%22%7D)

#### Leading indicators and what they signal
- **Hormuz transits and ship-to-ship volumes:** the driver of shut-ins. EIA and IEA cite Vortexa ship tracking — [EIA STEO](https://www.eia.gov/outlooks/steo/pdf/steo_full.pdf); [IEA OMR October 2026](https://www.iea.org/reports/oil-market-report-october-2026)
- **East-West Pipeline and Fujairah bypass:** bypass exports were 5.6 million b/d in September. The UAE's 1.8 million b/d ADCOP is to double by 2027 — [IEA](https://www.iea.org/reports/oil-market-report-october-2026); [EIA, Jun 23 2026](https://www.eia.gov/todayinenergy/detail.php?id=67804)
- **Attack patterns:** Houthi claims on Saudi refineries and Aramco's Dhahran evacuation show product supply at risk — [OilPrice, Oct 23](https://oilprice.com/Energy/Energy-General/120-Oil-Is-Almost-Here-and-Trump-Has-Few-Good-Options.html); [OGJ](https://www.ogj.com/general-interest/economics-markets/article/55415795/oil-moves-higher-just-before-midterms)
- **Dated-to-frontline gap and backwardation:** EIA reads it as a measure of extreme short-term tightness — [EIA, Apr 24 2026](https://www.eia.gov/todayinenergy/detail.php?id=67544)
- **Tanker rates:** record in September, and more than $80 million for a USGC-China VLCC in early October — [EIA STEO](https://www.eia.gov/outlooks/steo/pdf/steo_full.pdf); [RBN, feed summary only](https://rbnenergy.com/rss.xml)
- **Brent-WTI:** DBRS expects it to widen if US runs fall and freight stays high — [OGJ on DBRS](https://www.ogj.com/general-interest/economics-markets/news/55408732/morningstar-dbrs-global-diesel-squeeze-boosts-us-refiners)
- **Cushing:** 18.6 million barrels on Jul 24, 27.0 on Oct 23 — [EIA Cushing stocks](https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?n=PET&s=W_EPC0_SAX_YCUOK_MBBL&f=W)
- **Distillate stocks, national and PADD 1:** DBRS cites EIA expecting US stocks to fall below 100 million barrels — [OGJ on DBRS](https://www.ogj.com/general-interest/economics-markets/news/55408732/morningstar-dbrs-global-diesel-squeeze-boosts-us-refiners); national stocks were 102.8 million on Oct 23 — [EIA WPSR Table 1](https://ir.eia.gov/wpsr/table1.csv)
- **Deferred maintenance:** refiners outside the war zones have put off turnarounds to run for diesel, which is a risk of unplanned outages — [OilPrice, Oct 27](https://oilprice.com/Energy/Crude-Oil/The-Diesel-Crisis-Is-Here-To-Stay.html)
- **Russian refinery strikes and export bans** — [IEA G7 note](https://www.iea.org/news/executive-director-participates-in-g7-leaders-meeting-on-energy-security-and-markets); [OGJ, Oct 30](https://www.ogj.com/general-interest/economics-markets/article/55415795/oil-moves-higher-just-before-midterms)
- **China's imports and any fuel export curbs:** China returned some demand in 3Q26, and that reduced the cushion — [EIA, Oct 5 2026](https://www.eia.gov/todayinenergy/detail.php?id=68245)
- **Aramco's official selling prices:** the November cut signaled freight stress, not a weak market — [OGJ](https://www.ogj.com/general-interest/economics-markets/news/55409593/conocophillips-chairman-sees-oil-price-floor-rising-towards-70-bbl)
- **WCS and heavy differentials:** RBN says Canadian heavy missed the mid-October rally — [RBN, Oct 27, feed summary only](https://rbnenergy.com/rss.xml)
- **RIN prices:** a direct cost line for obligated refiners and a signal for blending economics — [EIA, Jun 10 2026](https://www.eia.gov/todayinenergy/detail.php?id=67765)
- **Permian gas constraints:** one survey comment says gas pipelines will decide when negative index prices end, which drags on drilling returns — [Dallas Fed Q1 2026 comments](https://www.dallasfed.org/research/surveys/des/2026/2601)
- **Rig and frac trends after the midterms:** watch oil rigs against the 462 level and frac spreads against 194 — [OilPrice](https://oilprice.com/Energy/Energy-General/US-Oil-Gas-Drillers-Still-on-Hold.html)
- **E&P capital allocation in Q3 calls and 2027 budgets:** Chevron could raise exploration capital by more than $500 million in 2027 — [OGJ](https://www.ogj.com/general-interest/companies/news/55415712/chevron-preps-for-big-2027-exploration-capex-ramp)

### Inferences
- The next hard test of the whole system is the first cold snap with PADD 1 stocks 20-30% below normal, deferred maintenance, and SPR crude no help on distillate. Northeast heating demand is the clear tail risk through April.
- Reports of a post-election resumption of US action on Iran are the largest single near-term price driver. Prices may already embed part of that, given the rally into Oct 30, so a non-event could produce a sharp fall. This reads market commentary, not a confirmed plan.
- Expiry dates clustered in mid-November (EPA, Jones Act) fall right after the election, so renewals will be an early signal of post-election fuel policy.

### Gaps
- OPEC Monthly Oil Market Report dates, the next IEA OMR date, CME contract expiry dates and CFTC schedule details were not confirmed.
- Baker Hughes data came through OGJ, OilPrice and RBN because the primary site refused the fetch.
- On the fetch date, the narrative page of EIA's highlights PDF still showed the week ending Sep 11, while its tables and the Table 1 CSV showed Oct 23. This note uses the tables and CSV, and OGJ's Oct 28 recap matches them.
- Weekly SPR delivery pace after the Oct 29 awards is not yet visible in the data.
