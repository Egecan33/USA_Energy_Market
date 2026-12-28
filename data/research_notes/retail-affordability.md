# Retail Markets and Affordability in the US Energy Market

*Current as of 2026-11-01. EIA monthly values for 2026 are preliminary. Time-sensitive figures carry their own dates. PJM auction mechanics are covered only as far as they reach the bill; see capacity-adequacy.md for the market itself.*

*Method note: WebSearch hit the session's shared budget repeatedly and worked only in short bursts, so these notes rest mostly on direct fetches of primary documents (EIA tables and microdata, the LBNL/Brattle 2026 deck, the Massachusetts AG report, NJ BPU, PowerLines, NEADA, NCCETC's action dataset, a California appellate opinion) plus publisher feeds and URLs found by sibling notes. Several sites could not be read: cpuc.ca.gov and publicadvocates.cpuc.ca.gov did not resolve; puc.texas.gov, powertochoose.org, seia.org, emp.lbl.gov, esig.energy and pge.com returned 403. Items tagged [search summary only] come from a search-result summary, not a page I opened. Items tagged [my calculation] are mine, from the linked primary data. Items tagged [via sibling note] were read by another researcher today, not by me.*

## 1. How does this actually work, step by step, including a worked numeric example?

### Takeaway
A US household bill is a regulated wires charge plus a supply charge. How the supply charge is set depends on the state: a rate case in vertically integrated states, a laddered default-service auction or a competitive supplier in restructured states, a Retail Electric Provider contract in ERCOT, a community buyer in CCA territory. Most costs are fixed and are recovered through per-kWh rates. That one fact drives almost every retail fight: net metering, fixed charges, time-of-use, data center cost shifts and the gap between "rate" and "bill."

### Cited Findings

#### Bill anatomy (2025 data unless noted)
- The average US residential customer in 2025 used 874 kWh a month at 17.23¢/kWh, for a bill of $150.68 (144.8 million customers) — [EIA-861 2025, Average_Bill file](https://www.eia.gov/electricity/data/eia861/zip/f8612025.zip)
- EIA's AEO2026 splits the 2025 all-sector average price into generation 7.58¢, transmission 1.89¢ and distribution 4.05¢, or about 56%, 14% and 30% [shares are my calculation] — [AEO2026 Table 8](https://www.eia.gov/outlooks/aeo/excel/aeotab8.xlsx)
- Households carry more of the wires cost than the all-sector split implies: distribution averages about 35% of a customer's electric bill, by Haas's Severin Borenstein's reckoning — [Energy at Haas, Sept. 14, 2026](https://energyathaas.wordpress.com/2026/09/14/why-dont-we-pay-for-distribution-lines-like-roads/)
- Most retail customers pay prices based on seasonal average cost and do not see daily wholesale moves. Gas sets the marginal price in most hours in most regions — [EIA Today in Energy](https://www.eia.gov/todayinenergy/detail.php?id=67106)
- Revenue is mostly fixed-cost recovery billed by the kWh. Distribution is a natural monopoly whose costs barely change with usage, and tree trimming, undergrounding and fire-safety shutoff technology behave the same way — [Energy at Haas, Oct. 19, 2026](https://energyathaas.wordpress.com/2026/10/19/when-monopoly-comes-naturally/)

#### Regulated path: the rate case
1. The utility files for a revenue increase with the state commission. Rate cases historically came every two to five years, but frequency has climbed since 2021 — [PowerLines Q2 2026](https://powerlines.org/wp-content/uploads/2026/07/PowerLines_UBAR-Q2-2026.pdf)
2. Intervenors join. FirstEnergy Ohio's current case has 22 entities seeking formal party status — [Canary Media, Oct. 27, 2026](https://www.canarymedia.com/articles/energy-equity/price-hikesfirstenergy-ohio-rate-case)
3. The commission grants a share. PUCs approved on average 64% of the dollar value requested over five years and 66% in 2025, against 52% in the previous two decades — [LBNL/Brattle 2026, slide 62](https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf). PowerLines' figure is 58% for 2023-2024, and just two of 83 requests in 2025 were rejected outright, with nearly half still pending at the start of 2026 — [PowerLines Q2 2026](https://powerlines.org/wp-content/uploads/2026/07/PowerLines_UBAR-Q2-2026.pdf)
4. Riders sit outside the base case. Fuel, storm and tracker charges can rise while the base rate holds, which is what an Indiana farmer told the IURC he was seeing on his bill — [PowerLines Q3 2026](https://powerlines.org/wp-content/uploads/2026/10/PowerLines_UBAR-Q3-2026.pdf). S&P's rate-request data generally exclude fuel clauses, storm recovery and limited-term riders — [LBNL/Brattle 2026, slide 61](https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf)
5. Fuel passes through at cost, with no utility profit or loss, in the words of PowerLines' Charles Hua — [Canary Media, Oct. 5, 2026](https://www.canarymedia.com/articles/affordability/why-energy-bills-are-going-up)
6. Regulators can smooth cost by securitizing it. Virginia's SCC approved securitizing about $922 million of Dominion's under-recovered fuel, which replaces a $21.79 monthly bill increase with $7.97 for the fuel factor plus $2.26 for the securitization over seven years, at the price of added interest — [Utility Dive, Oct. 7, 2026](https://www.utilitydive.com/news/virginia-regulators-approve-dominions-fuel-cost-recovery-securitization/832387/)

#### Restructured path: default service
- New Jersey is the cleanest case. The BPU runs two descending clock auctions in February, for large customers (CIEP) and for residential and small commercial customers (RSCP). In 2026 they ran Feb. 6-10 and covered about 7,600 MW — [NJ BPU, Feb. 12, 2026](https://nj.gov/bpu/newsroom/2026/approved/20260212.html)
- The RSCP auction buys one-third of residential load for three years, so the supply price is a rolling blend of three vintages and takes three years to fully absorb a wholesale shift. New rates start June 1 — [NJ BPU, Feb. 12, 2026](https://nj.gov/bpu/newsroom/2026/approved/20260212.html)
- The BPU only certifies that results are consistent with market conditions and does not influence pricing — [NJ BPU, Feb. 12, 2026](https://nj.gov/bpu/newsroom/2026/approved/20260212.html)
- Utilities in wholesale regions cannot always own generation, so capacity arrives as a market cost. States with vertically integrated utilities are shielded to some extent because they can self-supply — [LBNL/Brattle 2026, slides 24 and 54](https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf)
- Ohio statute now requires the standard service offer through a market rate offer, having removed the electric security plan option — [NCCETC action dataset, Sept. 2026](https://www.dsireinsight.com/s/50-States-of-Energy-Affordability-Sept-2026-Actions.xlsx)

#### Competitive suppliers: who actually shops
EIA-861 records residential customers on energy-only supply, meaning a non-utility supplier sells the power while the utility delivers it. Opt-out municipal aggregation counts here too, so the figures overstate individual shopping.

| State | Energy-only share 2024 | 2025 | 2025 residential customers (M) | Note |
|---|---|---|---|---|
| MA | 55.9% | 61.5% | 1.80 | Includes municipal aggregation |
| OH | 58.0% | 58.0% | 2.99 | Includes governmental aggregation |
| NH | 34.6% | 40.4% | 0.27 | 0.17M labelled CCA |
| CA | n/c | 40.2% | 5.78 | 5.53M CCA |
| RI | n/c | 25.7% | 0.12 | |
| PA | 23.2% | 22.3% | 1.24 | |
| IL | 25.0% | 22.3% | 1.21 | |
| CT | 19.7% | 15.9% | 0.25 | |
| NY | 8.7% | 7.2% | 0.54 | |
| NJ | 5.4% | 5.9% | 0.22 | |
| MD | 11.8% | 4.7% | 0.12 | Drop is large; verify before use |

— [my calculation from EIA-861 2025](https://www.eia.gov/electricity/data/eia861/zip/f8612025.zip) and [EIA-861 2024](https://www.eia.gov/electricity/data/eia861/archive/zip/f8612024.zip). n/c means not computed.

- National totals for 2025: 14.64M residential customers on energy-only supply out of 144.8M (8.23M marketers, 5.70M CCAs, 0.72M EIA state adjustments), plus 7.05M Texas REP customers that EIA reports as bundled. That is 21.7M, or 15% of US households [my calculation] — [EIA-861 2025](https://www.eia.gov/electricity/data/eia861/zip/f8612025.zip)
- The label "energy-only" hides aggregation: EIA tags only California and New Hampshire load as Community Choice Aggregator, so Massachusetts, Ohio and Illinois municipal aggregation sits under "Retail Power Marketer" [my reading of the file] — [EIA-861 2025](https://www.eia.gov/electricity/data/eia861/zip/f8612025.zip)

#### ERCOT: the REP model
- About 7.05M Texas residential customers (55%) buy from REPs. The rest buy from co-ops (2.54M), municipal utilities (1.89M) and non-ERCOT investor-owned utilities (1.17M) [my calculation] — [EIA-861 2025](https://www.eia.gov/electricity/data/eia861/zip/f8612025.zip)
- REPs bill an all-in price, which is why EIA records them as bundled. The poles-and-wires company (TDU) charges a regulated delivery fee that the REP passes through. As of the page's Sept. 1, 2026 update: Oncor $4.06/month plus 6.8673¢/kWh; CenterPoint $4.90 plus 6.5333¢; AEP Central $3.24 plus 5.6898¢; AEP North $3.24 plus 5.5751¢; TNMP $7.56 plus 7.7710¢. The broker estimates TDU charges at about 40% of the bill — [ElectricityPlans (broker)](https://www.electricityplans.com/texas/tdu-delivery-charges/)
- Largest REPs by 2025 residential customers: Reliant 1.55M (21.9% of REP customers), TXU 1.44M (20.4%), Just Energy 0.44M, US Retailers 0.42M, Ambit 0.36M, Gexa 0.31M, Green Mountain 0.27M, Direct Energy 0.26M [my calculation] — [EIA-861 2025](https://www.eia.gov/electricity/data/eia861/zip/f8612025.zip)
- Average 2025 residential revenue: REPs 17.27¢/kWh, co-ops 13.12¢, municipals 12.63¢, IOUs outside ERCOT's competitive area 13.70¢. The state average was 15.40¢ [my calculation] — [EIA-861 2025](https://www.eia.gov/electricity/data/eia861/zip/f8612025.zip)
- Using Texas household data, Hortaçsu, Madanizadeh and Puller find inertia from search frictions and inattention plus a brand advantage for the incumbent, with households rarely searching — [AEJ: Economic Policy 2017](https://doi.org/10.1257/pol.20150235)

#### Community choice aggregation
- A CCA pools a community's load to buy power while the incumbent utility keeps delivering it and maintaining the grid — [CalCCA](https://cal-cca.org/cca-impact/)
- 2025 CCA scale: California 5.53M residential customers, 26.0 TWh, 14.49¢/kWh; New Hampshire 0.17M, 1.14 TWh, 10.56¢ [my calculation]. The price is generation only — [EIA-861 2025](https://www.eia.gov/electricity/data/eia861/zip/f8612025.zip)
- California CCAs have contracted more than 21,000 MW of new clean capacity, more than 9,700 MW of it operating, committing over $48.4 billion — [CalCCA](https://cal-cca.org/cca-impact/)
- The Power Charge Indifference Adjustment is the exit fee. Departing customers pay it so that legacy utility contracts are not left on bundled customers — [mGrid](https://mgrid.org/?p=9291)
- Maine's L.D. 2112 (2026) lets municipalities form CCAs by Jan. 1, 2027, and the Maine PUC opened an inquiry on July 30, 2026 — [NCCETC action dataset](https://www.dsireinsight.com/s/50-States-of-Energy-Affordability-Sept-2026-Actions.xlsx)

#### Net metering and net billing
- Classic NEM credits exports at the full retail rate, fixed costs included. A California appellate court describes that as a "substantial subsidy" that shifted costs to non-NEM customers — [Cal. Ct. App., Mar. 9, 2026](https://biologicaldiversity.org/programs/energy-justice/pdfs/Court-of-Appeal-Decision-on-Remand-Net-Energy-Metering.pdf)
- California's successor tariff (the Net Billing Tariff, or NEM 3.0, D.22-12-056) pays exports at Avoided Cost Calculator values, with a five-year "glide path" adder that steps down, larger for CARE, disadvantaged-community and tribal customers — [Cal. Ct. App., Mar. 9, 2026](https://biologicaldiversity.org/programs/energy-justice/pdfs/Court-of-Appeal-Decision-on-Remand-Net-Energy-Metering.pdf)
- Installer-reported average export credits for 2025-2026 applicants: PG&E 3.9¢, SCE 4.6¢, SDG&E 3.7¢/kWh, locked for nine years, against bundled average rates of 39.25¢ (PG&E, March 2026) and 35.3¢ (SCE, January 2026). Secondary source; I could not read the CPUC's own figures — [NRG Clean Power](https://nrgcleanpower.com/learning-center/nem-3-0-is-final/)
- California law signed in 2026 (SB 913) bars duplicate compensation when NEM or net billing customers join wholesale DER aggregations — [Utility Dive, Oct. 28, 2026](https://www.utilitydive.com/news/california-utilities-aggregators-and-customers-to-benefit-from-new-der-law/873048/)

#### Time-of-use and fixed charges
- At the end of 2025, 129.8M of 149.2M residential meters (87.0%) were AMI, up from 83.8% in 2024. Lowest shares among states with over 200,000 residential meters: MA, NH and CT at 22%, NE 33%, NM 37%, RI and WY 40% [my calculation] — [EIA-861 2025](https://www.eia.gov/electricity/data/eia861/zip/f8612025.zip)
- 18.4M residential customers (12.7%) were enrolled in some dynamic pricing program in 2025, up from 15.8M. By state: CA 7.00M, MI 1.77M, MD 1.71M, MO 1.57M, CO 1.52M, AZ 1.21M, OK 0.63M, IL 0.55M, TX 0.34M [my calculation]. The count mixes TOU with critical-peak and rebate programs — [EIA-861 2025](https://www.eia.gov/electricity/data/eia861/zip/f8612025.zip)
- In a large randomized trial, defaulting customers into time-varying pricing raised participation dramatically compared with opt-in — [Fowlie et al., Review of Economic Studies 2021](https://doi.org/10.1093/restud/rdab018)
- Borenstein's argument against pure TOU as the fix: even charging time-varying marginal cost will not raise enough money because of economies of scale. His illustration is a 40¢ price against a 12¢ social marginal cost — [Energy at Haas, Oct. 19, 2026](https://energyathaas.wordpress.com/2026/10/19/when-monopoly-comes-naturally/)
- California's income-graduated fixed charge: PG&E's Base Services Charge began March 1, 2026, at $24.15/month for most customers, $12.08 for FERA and deed-restricted housing, and about $6 for CARE, paired with lower per-kWh prices [search summary only, citing the utility's SB 695 filing and press] — [PG&E SB 695 response](https://webproda.cpuc.ca.gov/-/media/cpuc-website/divisions/energy-division/documents/electric-costs/sb-695-reports/pge-2026-sb-695-report-part-ii-response.pdf)
- Massachusetts is the only state requiring major utilities to offer a seasonal heat pump rate. National Grid and Unitil cut theirs again effective Nov. 1, 2026 — [Canary Media](https://www.canarymedia.com/articles/heat-pumps/massachusetts-increase-winter-heat-pump-rates)

#### Arrears to disconnection
- The sequence EIA measures is final notice, disconnection, reconnection. For 2024: 94.9M electric final notices, 13.4M electric disconnections and 11.4M reconnections, across 143.0M residential customers. An individual account can appear more than once — [EIA-112 report, Apr. 14, 2026](https://www.eia.gov/analysis/requests/residential/utility/)
- That is 9.4 disconnections per 100 customers, and 85% of disconnections are followed by a reconnection in aggregate [my calculation] — [EIA-112](https://www.eia.gov/analysis/requests/residential/utility/)
- Protection is seasonal and uneven. 19 states and DC have some summer shutoff protection, usually triggered by temperature thresholds or declared emergencies. 31 states have none — [NEADA, June 2026](https://neada.org/wp-content/uploads/2026/06/NEADA-CEPC-Summer-Cooling-Update.pdf)

#### Worked examples

**A. National bill.** 874 kWh × 17.23¢ = $150.60, matching EIA's $150.68 [my calculation]. Applying AEO's all-sector shares as a rough guide gives about $84 generation, $21 transmission and $45 distribution; households actually carry more distribution, per the Haas figure above.

**B. PJM capacity to one household (illustrative).** A customer with an assumed 2.5 kW peak load contribution, multiplied by the 0.9401 forecast pool requirement for 2028/29 and the $325.00/MW-day clearing price, owes 0.00235 MW × $325 × 365 = $279 a year, or $23/month, or about 2.7¢/kWh at 874 kWh a month. The same formula at the 2024/25 price of $28.92 gives about $2/month, and at PJM's no-collar simulation of $554.72 gives about $40/month. The 2.5 kW is my assumption, not a sourced figure; the prices and FPR are [via sibling note](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf). As a system-wide cross-check, capacity lifted average PJM wholesale cost by 0.9¢/kWh in 2025 and is expected to add 0.6¢ in 2026 — [LBNL/Brattle 2026, slide 24](https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf)

**C. ERCOT, 1,000 kWh in Oncor territory.** TDU: $4.06 + 1,000 × 6.8673¢ = $72.73. At the 2025 REP average of 17.27¢ the bill is $172.70, leaving about $100 (10¢/kWh) for energy, ancillaries, REP margin and taxes, with TDU at 42% [my calculation mixing Sept. 2026 TDU rates with 2025 REP revenue; indicative only]. Oncor's $1.2B request filed in April 2026 would land in that regulated block — [PowerLines Q2 2026](https://powerlines.org/wp-content/uploads/2026/07/PowerLines_UBAR-Q2-2026.pdf)

**D. California rooftop solar under net billing (illustrative).** Using the PG&E figures above, a self-consumed kWh avoids up to about 39¢ and an exported kWh earns about 3.9¢, a ratio of 10 to 1. A system that self-consumes 30% and exports 70% averages 0.3 × 39.25 + 0.7 × 3.9 = 14.5¢/kWh. A battery that flips this to 70/30 averages 28.6¢. The shares are my assumptions, and the avoided rate is overstated since the fixed charge lowered the volumetric price [my calculation].

**E. New Jersey default service, 650 kWh, new rates from June 1, 2026, before credits.** ACE $201.54 to $201.76 (+0.11%); JCP&L $135.24 to $137.47 (+1.6%); PSE&G $183.46 to $180.23 (-1.8%); RECO $170.10 to $168.93 (-0.7%) — [NJ BPU, Feb. 12, 2026](https://nj.gov/bpu/newsroom/2026/approved/20260212.html). The ladder explains why a year with flat results follows a year of shock: the prior auction's price rises were 33% to 36% for BGS-RSCP customers and 63% to 88% for BGS-CIEP customers — [NJ Rate Counsel comments, docket ER25040190, 2025-09-05, p. 5](https://nj.gov/rpa/docs/ER25040190_BGS%202026_Rate_Counsel_Initial%20Comments.pdf), read again 2026-12-28. Those are auction prices, not bills: average residential bills rose 17.23% to 20.20% — same comments, p. 6, and [NJ BPU, Feb. 12, 2025](https://nj.gov/bpu/newsroom/2025/approved/20250212.html)

### Inferences
- Rate design and affordability are the same argument. Because distribution is paid for "nearly entirely through usage charges" ([Energy at Haas](https://energyathaas.wordpress.com/2026/09/14/why-dont-we-pay-for-distribution-lines-like-roads/)), anything that changes kWh sales (solar, efficiency, data centers) moves costs between customers.
- Laddering is a shock absorber with a lag. Capacity and energy shocks hit default service over three years in New Jersey, so a flat auction does not mean the pressure has passed.
- The clean categories blur in the data. "Shopping" in Ohio and Massachusetts is largely aggregation, and Texas REP customers look "bundled" in EIA. Any cross-state table of retail choice needs to state how it treats those two cases.

### Gaps
- Actual Texas plan prices: powertochoose.org and puc.texas.gov returned 403, so I have no 2026 average offer price. The PUCT Scope of Competition report could not be read.
- The EFL rule details and bill-credit plan mechanics in Texas are not sourced this session.
- Primary CPUC documents on the Avoided Cost Calculator, PCIA and the fixed charge could not be reached; cpuc.ca.gov did not resolve.
- A clean national list of retail-choice states with dates was not obtained. EIA's restructuring page was not read. EIA-861 shows meaningful residential energy-only supply in CA, OH, MA, PA, IL, NY, NH, CT, NJ, RI, MD, ME, DC and DE, and Texas via REPs.

## 2. Who are the players, what are their incentives, and who pays whom?

### Takeaway
Wires utilities earn on capital, so they prefer rate base and spend the most political energy on what gets into it. Merchant generators earn on tight markets. Retail suppliers earn on the gap between what customers pay and what they would pay on default, which is largest for inattentive and low-income customers. Regulators are appointed or elected in a way that now makes bills a career issue. Households have almost no agency, and four in five say so.

### Cited Findings

| Flow | Who pays | Who receives | Size and date | Source |
|---|---|---|---|---|
| Delivery | All customers | Wires utility and investors | Rate base $1.25T in 2024, from $1.11T in 2019 (real 2025$) | [LBNL/Brattle, slide 45](https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf) |
| Capacity | PJM load | Capacity sellers | $16.4B for 2028/29; $63.6B over four auctions | [Utility Dive, July 20, 2026](https://www.utilitydive.com/news/pjm-data-centers-capacity-auction-imm-bowring/825626/) |
| Wholesale total | PJM load | Generators, TOs | $67B in 2025, up 54%; energy 60%, transmission 22%, capacity 16% | [Utility Dive, Mar. 13, 2026](https://www.utilitydive.com/news/pjm-capacity-energy-market-reliability-monitoring-analytics/814647/) |
| Default supply | NJ non-shopping customers | Auction winners, including Constellation, NextEra Energy Marketing and Shell Energy | About 7,600 MW, Feb. 2026 | [NJ BPU](https://nj.gov/bpu/newsroom/2026/approved/20260212.html) |
| Supplier premium | MA individual shoppers | Competitive suppliers | $87.4M net, July 2024-June 2025 | [MA AG, 2026](https://www.mass.gov/competitive-electric-supply) |
| Low-income cross-subsidy | All MA ratepayers | Suppliers, via bill assistance | $9.6M of a $23.6M low-income excess | [MA AG, 2026](https://www.mass.gov/doc/2026-competitive-supply-report/download) |
| Exit fee | CCA customers | IOU legacy contract recovery | Forecast +350-455% for 2026 [secondary; verify] | [mGrid](https://mgrid.org/?p=9291) |
| Federal bill aid | Taxpayers | State LIHEAP programs, then utilities | $4.1B current funding | [NEADA, June 2026](https://neada.org/wp-content/uploads/2026/06/NEADA-CEPC-Summer-Cooling-Update.pdf) |
| State bill credits | Varies | NJ residential customers | Residential Universal Bill Credits, due by July 1, 2026 | [NJ BPU](https://nj.gov/bpu/newsroom/2026/approved/20260212.html) |
| Wildfire backstop | CA ratepayers and shareholders | Fire claimants | $21B fund, at risk of depletion | [Energy at Haas, Aug. 24, 2026](https://energyathaas.wordpress.com/2026/08/24/who-should-pay-for-utility-ignited-wildfires/) |
| Merger credits | Dominion/NextEra (proposed) | Customers in VA, NC, SC | Nearly $2.25B | [NCCETC dataset](https://www.dsireinsight.com/s/50-States-of-Energy-Affordability-Sept-2026-Actions.xlsx) |

#### Incentives by player
- **IOUs.** Investor-owned utilities plan at least $1.4 trillion of capex through 2030 — [PowerLines Q3 2026](https://powerlines.org/wp-content/uploads/2026/10/PowerLines_UBAR-Q3-2026.pdf). Rate-base growth raises prices via depreciation, interest and earnings. The national interest and earnings effect was about 0.3¢/kWh over 2019-2025, larger in California (about 1.1¢), the Southeast (about 0.8¢) and New York (about 0.6¢) — [LBNL/Brattle, slide 45](https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf)
- **Authorized returns.** The H1 2026 general-case median authorized ROE is 9.75% [snippet, via sibling note] — [S&P RRA](https://www.spglobal.com/market-intelligence/en/news-insights/research/2026/09/average-gas-roe-edges-down-as-electric-holds-firm-in-h1-2026). California and the Southeast recently authorized higher ROEs than New England and New York — [LBNL/Brattle, slide 64](https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf)
- **Sell-side view of utilities.** TD Cowen in August 2026: "Growth remains intact, but affordability is emerging as key constraint," with growth judged by how utilities allocate costs and protect existing customers — [Utility Dive, Aug. 17, 2026](https://www.utilitydive.com/news/2026-q2-roundup-utilities-emphasize-project-execution-ratepayer-protec/827997/)
- **Merchant generators and regulated utilities are now rivals on this issue.** A pro-utility op-ed says deregulated regions have performed worse on affordability and that independent producers profit from shortages, and calls for letting regulated utilities build generation in PJM — [Guy Caruso, Utility Dive](https://www.utilitydive.com/news/jigar-shah-electricity-bills-utility-profit-caruso/833188/)
- **Retail suppliers.** In Massachusetts, low-income customers are more likely to sign up, are charged higher rates, and lose more on average. Suppliers more than 90% above basic service account for only 4.71% of losses, while those 10-30% above account for 51.45%, so the AG argues that removing "bad actors" would not fix it — [MA AG 2026 update](https://www.mass.gov/doc/2026-competitive-supply-report/download)
- **CCAs.** Their pitch is local control and reinvestment rather than shareholder returns — [CalCCA](https://cal-cca.org/cca-impact/). Their exposure is the PCIA, which they are challenging: CalCCA petitioned the Third District Court of Appeal, calling the change a retroactive rate increase for more than 15 million customers [search summary only] — [Rancho Cordova Independent, Dec. 29, 2025](https://www.ranchocordovaindependent.com/2025/12/29/558810/calcca-challenges-cpuc-decision-raising-energy-bills)
- **Rooftop solar.** Sunrun, the largest third-party owner, reported significant declines in subscriber and capacity additions in Q2 2026 and is moving toward monetizing its fleet through distributed power plant programs — [Utility Dive, Aug. 10, 2026](https://www.utilitydive.com/news/sunrun-rooftop-solar-battery-earnings/827458/)
- **Data centers.** Google, Meta, Microsoft and others pledged at the White House on March 4, 2026 to protect consumers from price hikes. PJM's market monitor says the pledge cannot be met in PJM under current rules without a separate auction — [Utility Dive, July 20, 2026](https://www.utilitydive.com/news/pjm-data-centers-capacity-auction-imm-bowring/825626/)
- **Regulators and governors.** Governors appoint PUC members in 36 states, voters elect them in 10, and legislatures appoint them in two — [PowerLines Q3 2026](https://powerlines.org/wp-content/uploads/2026/10/PowerLines_UBAR-Q3-2026.pdf). Voters in nine states pick utility regulators in November 2026 — [Canary Media, Oct. 13, 2026](https://www.canarymedia.com/articles/politics/solar-industry-spends-to-flip-control-of-georgia-utility-commission)
- **Consumer groups and payers.** Four in five say they feel powerless over how much they are charged, and nearly two in three think costs will rise regardless of what elected officials do — [PowerLines Q3 2026](https://powerlines.org/wp-content/uploads/2026/10/PowerLines_UBAR-Q3-2026.pdf)
- **Interest groups in politics.** A SEIA-tied super PAC is spending $250,000 for two Democratic Georgia PSC candidates — [Canary Media, Oct. 13, 2026](https://www.canarymedia.com/articles/politics/solar-industry-spends-to-flip-control-of-georgia-utility-commission)

### Inferences
- Each player's preferred villain matches its balance sheet. Utilities blame merchant generators and PJM, merchant generators and consumer groups point at capex and ROE, solar blames fixed charges, data center developers point at their own fixed-cost contribution. Evidence should be weighed with that in mind.
- The Massachusetts finding that suppliers recovered $9.6M from all ratepayers is a new line of attack: it moves the retail supplier debate from buyer beware to a cost shift onto non-participants.
- Texas's two largest REP brands, Reliant and TXU, hold 42% of REP residential customers, consistent with the incumbent brand advantage in Hortaçsu et al.

### Gaps
- Parent-company mapping (from memory, not confirmed here): Reliant, Direct Energy and Green Mountain to NRG; TXU, Ambit and Dynegy Energy Services to Vistra; Gexa and NextEra Energy Services to NextEra; Champion to Calpine and then Constellation.
- Retail segment margins for NRG and Vistra were not gathered; Q3 2026 results were not read.
- No reliable figure was found for national retail supplier gross margin per MWh.
- Who funds New Jersey's Residential Universal Bill Credits in 2026 is described only as "the same or similar sources" as an Aug. 2025 order.

## 3. What changed between 2024 and November 2026?

### Takeaway
**Status on Nov. 1, 2026:** residential price was 18.16¢/kWh in August 2026, up 3.4% year on year, after a 2016-to-date high of 18.86¢ in April. EIA forecasts +5.3% for 2026 and +2.6% for 2027. Electricity CPI is +4.4% against +3.7% for all items in September, so the gap with inflation has narrowed, in my reading because the Iran-war energy shock lifted general inflation. PowerLines counts $23.1B of 2026 rate requests through Q3. Affordability is the organizing issue of the midterms two days from now, with rate freezes, ROE formulas and data center conditions all in play.

### Cited Findings

#### Current status: prices and bills
- US residential price by month, 2026: Jan 17.45, Feb 17.65, Mar 18.60, Apr 18.86, May 18.44, Jun 18.35, Jul 18.31, Aug 18.16¢/kWh (August 2025: 17.57¢). Year to date 18.19¢ against 17.03¢. Rolling 12 months 18.04¢ against 16.94¢ — [EIA EPM Table 5.3, released Oct. 23, 2026](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_3)
- Year-on-year growth slowed: January +9.6%, April +9.7%, June +5.2%, August +3.4% [my calculation] — [EIA EPM Table 5.3](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_3)
- April's 18.86¢ is the highest month in that table, which starts in 2016 — [EIA EPM Table 5.3](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_3)
- Annual history: 2019 13.01¢; 2020 13.15¢; 2021 13.66¢; 2022 15.04¢; 2023 16.00¢; 2024 16.48¢; 2025 17.23¢ — [EIA EPM Table 5.3](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_3). Annual forecast: 2026 +5.3%, 2027 +2.6% — [EIA STEO, Oct. 2026](https://www.eia.gov/outlooks/steo/archives/oct26.pdf). STEO levels are 17.30 / 18.21 / 18.68¢ [via sibling note]; its 2025 figure differs slightly from EPM's 17.23¢
- CPI, September 2026: electricity +4.4% year on year, all items +3.7%. Since September 2024: +9.7% against +6.9%. Since September 2020: +41.9% against +29.5% [my calculation] — [BLS series CUUR0000SEHF01](https://api.bls.gov/publicAPI/v1/timeseries/data/CUUR0000SEHF01) and [CUUR0000SA0](https://api.bls.gov/publicAPI/v1/timeseries/data/CUUR0000SA0)
- Average monthly residential bill: $142.26 in 2024 (863 kWh, 16.48¢), $150.68 in 2025 (874 kWh, 17.23¢), up 5.9% — [EIA Table 5A, 2024](https://www.eia.gov/electricity/sales_revenue_price/pdf/table_5A.pdf); [EIA-861 2025](https://www.eia.gov/electricity/data/eia861/zip/f8612025.zip)
- State bills 2024 to 2025: NJ $128.13 to $150.59 (+17.5%); VA $148.77 to $163.05 (+9.6%); TX $163.72 to $170.95; CT $199.66 to $206.46; CA $160.86 to $154.73 (-3.8%) [percentages my calculation] — [EIA Table 5A, 2024](https://www.eia.gov/electricity/sales_revenue_price/pdf/table_5A.pdf); [EIA-861 2025](https://www.eia.gov/electricity/data/eia861/zip/f8612025.zip)
- Highest 2025 bills: HI $208, CT $206, MD $184, AL $184, MA $181, TX $171, FL $168. Lowest: NM $95, UT $99, CO $103, ID $110 — [EIA-861 2025](https://www.eia.gov/electricity/data/eia861/zip/f8612025.zip)

| State | Aug 2026 ¢/kWh | Aug 2025 | Change | Likely driver (mine unless cited) |
|---|---|---|---|---|
| HI | 47.18 | 38.53 | +22.4% | Oil-fired power and the Iran war ([Canary](https://www.canarymedia.com/articles/affordability/why-energy-bills-are-going-up)) |
| ME | 32.11 | 28.14 | +14.1% | Not verified |
| NH | 27.64 | 24.44 | +13.1% | Not verified |
| DC | 25.98 | 23.18 | +12.1% | PJM |
| VA | 17.64 | 15.85 | +11.3% | Fuel factor, PJM, load growth |
| DE | 18.70 | 16.85 | +11.0% | PJM |
| MI | 22.99 | 20.73 | +10.9% | Rate cases |
| OH | 19.38 | 17.55 | +10.4% | PJM |
| PA | 21.77 | 19.93 | +9.2% | PJM |
| MD | 21.40 | 19.89 | +7.6% | PJM |
| NY | 28.65 | 26.64 | +7.5% | Not verified |
| IL | 19.32 | 18.03 | +7.2% | PJM/MISO |
| TX | 15.91 | 15.40 | +3.3% | |
| NJ | 24.61 | 24.70 | -0.4% | Possibly bill credits; not verified |
| MA | 30.48 | 30.55 | -0.2% | |
| FL | 14.99 | 15.33 | -2.2% | Not verified |
| CA | 29.75 | 30.92 | -3.8% | Not verified; EIA price is revenue per kWh, so a fixed charge alone would not lower it |
| CT | 24.51 | 30.17 | -18.8% | Not verified; preliminary data |
| US | 18.16 | 17.57 | +3.4% | |

— [EIA EPM Table 5.6.A, released Oct. 23, 2026](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_6_a); changes are my calculation.

- EIA regional residential forecast, ¢/kWh for 2025 / 2026 / 2027: New England 28.91 / 29.06 / 29.95; Middle Atlantic 22.70 / 24.90 / 25.56; East North Central 17.70 / 19.27 / 19.98; South Atlantic 15.31 / 16.17 / 16.54; West South Central 14.65 / 15.27 / 15.63; Pacific 24.74 / 25.57 / 26.13 — [EIA STEO, Oct. 2026, Table 7c](https://www.eia.gov/outlooks/steo/archives/oct26.pdf)
- Wholesale: 11-hub average $52/MWh in 2026, up 11%, and $49 in 2027. PJM is up 41% in 2026, the largest rise. EIA attributes much of the year's spike to Winter Storm Fern and July heat, and expects PJM to fall 7% in 2027 — [EIA STEO, Oct. 2026](https://www.eia.gov/outlooks/steo/archives/oct26.pdf)
- Henry Hub: $3.53/MMBtu in 2025, $3.48 in 2026 forecast, $3.16 in 2027 forecast — [EIA STEO, Oct. 2026](https://www.eia.gov/outlooks/steo/archives/oct26.pdf); [EIA press release, Oct. 6, 2026](https://www.eia.gov/pressroom/releases/press593.php)
- Demand: 3Q26 consumption rose 4% year on year, residential 6% and commercial 5%, on heat — [EIA STEO, Oct. 2026](https://www.eia.gov/outlooks/steo/archives/oct26.pdf). Commercial use is expected to pass residential for the first time on record in 2027 — [Utility Dive, May 15, 2026](https://www.utilitydive.com/news/data-centers-electricity-residential-rates-eia/820342/)

#### Current status: rate requests
- PowerLines: $4.5B in Q3 2026, the highest third quarter on record and more than double Q3 2025; $23.1B year to date across electric and gas; South $9B year to date — [PowerLines Q3 2026](https://powerlines.org/wp-content/uploads/2026/10/PowerLines_UBAR-Q3-2026.pdf); [Utility Dive, Oct. 9, 2026](https://www.utilitydive.com/news/q3-electric-gas-rate-requests-powerlines-analysis/832609/)
- Q2 2026 set a Q2 record at $9.2B against $7.3B in Q2 2025. 2025 totalled $31B against $15B in 2024 — [Stateline, July 14, 2026, search summary](https://stateline.org/2026/07/14/relief-from-energy-bills-unlikely-as-utilities-request-billions-in-rate-hikes/); [PowerLines Q2 2026](https://powerlines.org/wp-content/uploads/2026/07/PowerLines_UBAR-Q2-2026.pdf)
- Largest 2026 filings: Oncor $1.2B (April); Dominion $1.5B across three requests, of which $1.1B is under-recovered fuel; DTE and Consumers about $0.5B each; Duke Carolinas and Progress over $0.8B for fuel, on top of a contested $1.7B base case; Eversource Connecticut $0.5B — [PowerLines Q2 2026](https://powerlines.org/wp-content/uploads/2026/07/PowerLines_UBAR-Q2-2026.pdf)
- Q3's largest: JCP&L $700M, about $170 a year per customer, not reaching bills until 2028 if approved; Dominion $500M for distribution, about $3.46 a month — [PowerLines Q3 2026](https://powerlines.org/wp-content/uploads/2026/10/PowerLines_UBAR-Q3-2026.pdf)
- FirstEnergy Ohio seeks about $5/month a year for three years from July 2027, about $15/month by mid-2029. Generation is excluded because Ohio supply is competitive — [Canary Media, Oct. 27, 2026](https://www.canarymedia.com/articles/energy-equity/price-hikesfirstenergy-ohio-rate-case)
- LBNL/Brattle, using S&P data on a narrower base: IOU requests of $18B in 2025 exceeded any point since the mid-1980s — [LBNL/Brattle, slide 61](https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf)
- NEADA: more than 275 utilities have raised, won or proposed increases since 2025, adding more than $101B through 2028 — [NEADA, Sept. 2026](https://neada.org/wp-content/uploads/2026/09/Press-Release-Winter-2026-27-Heating-Costs.pdf)

#### Current status: hardship
- First federal census of shutoffs, covering 2024: 13.4M residential electric disconnections, 1.7M gas. October was highest at 1.5M and July lowest at 967,012 (EIA's text says "967,012 thousand," an evident typo). Response rate 93.5% for electricity by customers — [EIA-112, Apr. 14, 2026](https://www.eia.gov/analysis/requests/residential/utility/)

| State | 2024 electric disconnections | Per 100 residential customers |
|---|---|---|
| OK | 572,480 | 30.4 |
| TX | 3,028,150 | 23.6 |
| FL | 2,177,336 | 20.6 |
| AL | 454,814 | 19.0 |
| LA | 397,599 | 18.6 |
| TN | 557,648 | 17.6 |
| MS | 216,446 | 16.0 |
| VA | 461,586 | 12.7 |
| OH | 333,649 | 6.4 |
| PA | 258,470 | 4.7 |
| IL | 191,537 | 3.6 |
| NJ | 128,828 | 3.5 |
| CA | 473,543 | 3.4 |
| NY | 173,612 | 2.4 |
| MA | 50,115 | 1.9 |

— [my calculation from EIA-112 state totals](https://www.eia.gov/analysis/requests/residential/utility/xls/112%20electric%20utility%20level%20data%202024.xlsx), national sum 13,447,912.

- By utility, 2024, per 100 customers: PSO 58.3 (290,739), Memphis 47.9 (182,151), CenterPoint 38.3 (954,139), Oncor 35.7 (1,241,425), OG&E 23.5, FPL 23.2 (1,229,818), Tampa Electric 22.3. At the low end: Con Edison 0.41, Central Hudson 0.27, LADWP 0.07 [my calculation] — [EIA-112 microdata](https://www.eia.gov/analysis/requests/residential/utility/xls/112%20electric%20utility%20level%20data%202024.xlsx)
- Debt: one in six households is behind. NEADA's total varies by document: "above $25 billion" in July 2026, "approximately $25 billion by the end of 2026" in June, "approaching $23 billion" in September — [June release](https://neada.org/wp-content/uploads/2026/06/NEADA-Summer-Cooling-Press-Release.pdf); [July letter](https://neada.org/wp-content/uploads/2026/07/LIHEAP-Letter-Appropriations-Leadership.pdf); [Sept. report](https://neada.org/wp-content/uploads/2026/09/winterheatingreport.pdf)
- Household energy arrearages rose about 31% from December 2023 to June 2025, per NEADA — [Utility Dive, Jan. 30, 2026](https://www.utilitydive.com/news/customers-should-not-expect-electric-bill-relief-in-2026-the-cake-is-bake/810450/)
- Summer 2026: average electric spending projected at $792, up 10.5% from $717, and about 40% above 2020 in nominal terms but only about 7% in real terms — [NEADA, June 2026](https://neada.org/wp-content/uploads/2026/06/NEADA-CEPC-Summer-Cooling-Update.pdf)
- Winter 2026-27: average heating $1,030, up $82 (8.7%). Electric heat +9.0%, gas +5.8%, heating oil +31.3%, propane +8.7% — [NEADA, Sept. 14, 2026](https://neada.org/wp-content/uploads/2026/09/winterheatingreport.pdf)
- Burden measures: electric bills were 1.8% of pre-tax income and 2.4% of spending in 2025, near all-time lows but up since 2023 — [LBNL/Brattle, slide 9](https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf). Burden is 9.86% of income for the lowest-income families against 2.35% for all — [NEADA, June 2026](https://neada.org/wp-content/uploads/2026/06/NEADA-CEPC-Summer-Cooling-Update.pdf). 13% to 21% of households are energy burdened, depending on metric — [Utility Dive, July 7, 2026](https://www.utilitydive.com/news/states-taking-action-energy-affordability-issue-deepens-report/824580/)
- From 2019 to 2025 electricity burden worsened in 27 states and DC and improved in 23 — [LBNL/Brattle, slide 15](https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf)
- LIHEAP: current funding is about $4.1B. NEADA asks for $7B in FY2027 and a $3B anomaly in the continuing resolution. The administration's FY2027 budget proposed eliminating the program — [NEADA, June](https://neada.org/wp-content/uploads/2026/06/NEADA-CEPC-Summer-Cooling-Update.pdf); [NEADA, Aug. 28](https://neada.org/wp-content/uploads/2026/08/Iran-War-Family-Energy-Prices-Press-Release-Aug-28-2026.pdf)

#### Current status: retail choice, CCAs
- Massachusetts AG, March 2026: $87.4M net losses in July 2024-June 2025 and $738.7M over ten years, with losses in nine of ten — [Mass.gov](https://www.mass.gov/competitive-electric-supply). The prior report showed $73.7M for July 2023-June 2024 [search summary only] — [Boston Globe, Jan. 28, 2025](https://www.bostonglobe.com/2025/01/28/science/ag-report-higher-electricity-rates-again)
- Massachusetts bills: H. 5175 passed the House in February 2026 and S. 3166 passed the Senate in early July and went to conference. The bill would let municipalities vote to ban suppliers from signing or renewing residential contracts, mandate discount rates, and extend hardship shutoff protection to heat waves (85°F for three days, May 15-Sept. 15). I could not confirm its status as of Nov. 1 — [NCCETC dataset](https://www.dsireinsight.com/s/50-States-of-Energy-Affordability-Sept-2026-Actions.xlsx)
- Energy-only residential customers fell from 14.79M in 2024 to 14.64M in 2025. Marketers fell from 9.07M to 8.23M, CCAs rose from 5.48M to 5.70M, Texas REPs rose from 6.96M to 7.05M [my calculation; EIA state adjustments blur the marketer drop] — [EIA-861 2024](https://www.eia.gov/electricity/data/eia861/archive/zip/f8612024.zip); [EIA-861 2025](https://www.eia.gov/electricity/data/eia861/zip/f8612025.zip)
- California PCIA: 2026 forecasts implied a 350-455% rise for PG&E and SCE territories, per one secondary source with inconsistent wording on whether the CPUC had approved them — [mGrid](https://mgrid.org/?p=9291). PG&E says rates for most residential CCA and DA customers rose but remain similar to earlier in the decade [search summary only] — [PG&E](https://www.pge.com/en/newsroom/currents/energy-savings/california-s-progress-in-clean-energy-benefits-all-customers.html). Orange County Power Authority held 2026 generation rates; Redwood Coast's board minutes cite a 6% generation increase from September 2026 [search summary only] — [OCPA](https://www.ocpower.org/newsroom/orange-county-power-authority-maintains-rates-for-2026/); [RCEA minutes](https://redwoodenergy.org/wp-content/uploads/sites/850/2026/09/260723-Board-Mtg-Minutes.pdf)
- New data center conditions now touch retail structure. A California 2026 bill directs each CCA and electric service provider to adopt a data center generation tariff before Jan. 1, 2028. Ohio large-load tariffs require data centers to buy from a competitive supplier rather than standard service — [NCCETC dataset](https://www.dsireinsight.com/s/50-States-of-Energy-Affordability-Sept-2026-Actions.xlsx)

#### Current status: net metering, solar, rate design
- California: the First District upheld the Net Billing Tariff again on Mar. 9, 2026, in a published opinion holding that nothing in section 2827.1 requires continued growth "at the same pace" — [Cal. Ct. App.](https://biologicaldiversity.org/programs/energy-justice/pdfs/Court-of-Appeal-Decision-on-Remand-Net-Energy-Metering.pdf). The state Supreme Court declined review on June 10, 2026, per an installer citing pv magazine; I did not see the docket — [NRG Clean Power](https://nrgcleanpower.com/learning-center/nem-3-0-is-final/)
- Residential net metered PV in EIA data: 5.08M installations and 34.2 GW at end-2024, 5.51M and 37.8 GW at end-2025. California rose from 2.09M to 2.24M, Arizona from 317,033 to 333,870, Texas from 133,501 to 138,081 [my calculation] — [EIA-861 2024](https://www.eia.gov/electricity/data/eia861/archive/zip/f8612024.zip); [EIA-861 2025](https://www.eia.gov/electricity/data/eia861/zip/f8612025.zip)
- The federal 25D homeowner credit ended for spending after Dec. 31, 2025 [via sibling note] — [P.L. 119-21](https://www.govinfo.gov/content/pkg/PLAW-119publ21/pdf/PLAW-119publ21.pdf). Residential installs were 995 MW in Q2 2026, down 12% year on year and 10% on the quarter, the lowest in five years. Wood Mackenzie forecasts -23% for 2026 with a return to growth in 2027 — [Mercom on SEIA/WoodMac Q3 2026](https://mercomindia.com/us-solar-installations-jump-45-yoy-to-11-4-gw-in-q2-2026). BNEF projects 4.1 GW for 2026, down 15% [search summary only] — [Bloomberg Law](https://news.bloomberglaw.com/states-of-play/us-residential-solar-industry-faces-slump-in-2026-bnef-says)
- Q3 2026 state actions: 221 distributed solar actions in 42 states and Puerto Rico, including 47 on net metering and 45 on residential fixed charges or minimum bills. Most active: IL, NJ, MD, CA, MA — [NCCETC, Oct. 15, 2026](https://nccleantech.ncsu.edu/2026/10/15/the-50-states-of-solar-states-expand-distributed-generation-opportunities-by-enabling-meter-socket-adapters-and-storage-integration-in-q3-2026/)
- Plug-in solar: nine states enacted laws in 2026, up from Utah alone in 2025 — [Canary Media, Oct. 5, 2026](https://www.canarymedia.com/articles/affordability/why-energy-bills-are-going-up). A federal bill was introduced in October — [Canary Media feed, Oct. 21, 2026](https://www.canarymedia.com/articles/balcony-solar/balcony-solar-bill-introduced-in-congress-for-the-first-time)
- Rhode Island: an executive order directs a review of net metering to control ratepayer costs. New Hampshire's S.B. 538 (July 2026) sets long-term eligibility for some net metering customers — [NCCETC dataset](https://www.dsireinsight.com/s/50-States-of-Energy-Affordability-Sept-2026-Actions.xlsx)
- Nevada approved performance-based Grid Services riders on Aug. 11, 2026 — [Utility Dive, Aug. 26, 2026](https://www.utilitydive.com/news/nevada-misses-an-opportunity-in-performance-based-der-tariffs-advocate/828836/)

#### Current status: data centers and cost allocation
- PJM capacity: $28.92 (2024/25), $269.92 (2025/26), $329.17 (2026/27), $333.44 (2027/28), $325.00 (2028/29), with charges of $2.2B, $14.7B, $16.1B, $16.4B, $16.4B [via sibling note] — [BRA Report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)
- The monitor attributes $6.3B of the 2028/29 auction (38%) and $29.4B of the last four (46% of $63.6B) to data centers — [Utility Dive, July 20, 2026](https://www.utilitydive.com/news/pjm-data-centers-capacity-auction-imm-bowring/825626/)
- Large-load tariffs: Halcyon had logged 264 filings by Aug. 17, 2026 — [Utility Dive, Sept. 8, 2026](https://www.utilitydive.com/news/large-load-tariffs-lbnl-brattle/829796/). Large-load cost shift prevention is the single largest sub-topic in NCCETC's September data, at 83 entries of 276 rows — [NCCETC dataset, my count](https://www.dsireinsight.com/s/50-States-of-Energy-Affordability-Sept-2026-Actions.xlsx)
- Georgia Power raised its commitment from $8.50 to at least $15 a month in residential savings for 2029-2031, on an Aug. 26, 2026 filing — [NCCETC dataset](https://www.dsireinsight.com/s/50-States-of-Energy-Affordability-Sept-2026-Actions.xlsx)
- California signed seven data center bills on Sept. 21, 2026, requiring facilities to "pay their fair share of grid update costs" — [Utility Dive, Sept. 22, 2026](https://www.utilitydive.com/news/california-tightens-oversight-of-data-center-energy-use-grid-costs/831037/)

#### Current status: politics
- **New Jersey.** Gov. Sherrill's first-day Executive Order 1 (Jan. 20, 2026) declared a state of emergency on utility costs, ordered credits to offset the June supply increase, told the BPU to consider pausing rate proceedings, and ordered a study of less capex-dependent utility revenue — [NJ BPU](https://nj.gov/bpu/newsroom/2026/approved/20260212.html); [Utility Dive, Jan. 21, 2026](https://www.utilitydive.com/news/new-jersey-gov-sherrill-orders-electric-bill-credits-development-of-vpp-p/810085/)
- **Virginia.** Dominion and NextEra petitioned the SCC on July 15, 2026 for a $67B merger. On Oct. 19, Gov. Spanberger proposed conditions: a six-year freeze on base residential rates, $29 a month in credits for four years, and raising the debt share from 48% to 60% — [Utility Dive, Oct. 20, 2026](https://www.utilitydive.com/news/virginia-governor-seeks-6-year-rate-freeze-if-dominion-nextera-merger-is-ap/833478/)
- **Pennsylvania.** In April 2026 Gov. Shapiro told utilities to justify ROE through a competitive process or accept no more than the 10-year Treasury plus the Fed's five-year median equity risk premium — [Economic Liberties, Apr. 30, 2026](https://www.economicliberties.us/press-release/economic-liberties-applauds-gov-shapiros-call-to-rein-in-excessive-utility-profits/). H.B. 2224 passed the House in June, and H.B. 1667 as amended in conference in July sets a default ROE of the 10-year Treasury plus 2%, reset annually, with a true-up to the effective date — [NCCETC dataset](https://www.dsireinsight.com/s/50-States-of-Energy-Affordability-Sept-2026-Actions.xlsx). NCCETC says legislators "passed" it; I could not confirm enactment — [NCCETC, Sept. 30, 2026](https://nccleantech.ncsu.edu/2026/09/30/50-states-of-energy-affordability-report-finds-state-policymakers-establishing-cost-and-efficiency-metrics-in-push-for-affordability/)
- **Delaware.** Gov. Meyer on June 16, 2026 called for a reset of Delmarva's profit model and a review to freeze rates — [NCCETC dataset](https://www.dsireinsight.com/s/50-States-of-Energy-Affordability-Sept-2026-Actions.xlsx)
- **Indiana.** The IURC set 16 action items, including ROE and tracker investigations. I&M asked for a rate reduction for non-data-center customers in 2027 — [NCCETC dataset](https://www.dsireinsight.com/s/50-States-of-Energy-Affordability-Sept-2026-Actions.xlsx); [NCCETC, Sept. 30](https://nccleantech.ncsu.edu/2026/09/30/50-states-of-energy-affordability-report-finds-state-policymakers-establishing-cost-and-efficiency-metrics-in-push-for-affordability/)
- **Michigan.** At Gov. Whitmer's request the MPSC in July proposed multi-year rate plans with performance-based ratemaking — [Utility Dive, Sept. 24, 2026](https://www.utilitydive.com/news/affordability-concerns-drive-momentum-for-performance-based-ratemaking/831120/)
- **Massachusetts.** Gov. Healey's October 2026 order declared an energy emergency over oil prices, funded home energy aid from alternative compliance payments, and cut Alternative Portfolio Standard ratepayer costs by 50% — [Utility Dive, Oct. 8, 2026](https://www.utilitydive.com/news/massachusetts-clean-energy-funds-winter-heating-oil/832521/)
- **California.** SB 905 and SB 913 are now law; SB 905 covers grid utilization reporting and, per NCCETC's description of the bill as passed, a CPUC proceeding on performance metrics starting by Jan. 1, 2028 and consideration of a reduced ROE on some costs — [Utility Dive, Oct. 28, 2026](https://www.utilitydive.com/news/california-utilities-aggregators-and-customers-to-benefit-from-new-der-law/873048/); [NCCETC dataset](https://www.dsireinsight.com/s/50-States-of-Energy-Affordability-Sept-2026-Actions.xlsx). The wildfire liability bill died on Sept. 2, and PG&E and Edison stock fell 20% and 23% — [Utility Dive, Sept. 1, 2026](https://www.utilitydive.com/news/wildfire-costs-california-legislature-solar/829295/). Gubernatorial candidate Xavier Becerra proposes a rate freeze and two free midday hours — [Utility Dive op-ed, Oct. 13, 2026](https://www.utilitydive.com/news/solving-californias-energy-affordability-crisis-can-help-the-whole-nation/832815/)
- **Georgia.** Democrats won two of five PSC seats in 2025. In December 2025 the commission approved about 10 GW of gas and batteries, estimated at about $20 a month for households. On Nov. 3, 2026, Peter Hubbard (D) must run again and Shelia Edwards (D) seeks an open seat, after Republican Tricia Pridemore resigned Sept. 4 and began lobbying for DC Blox — [Canary Media, Oct. 13, 2026](https://www.canarymedia.com/articles/politics/solar-industry-spends-to-flip-control-of-georgia-utility-commission)
- **Texas and New York.** Abbott's June 10 directive said interconnections must "result in reduced residential electrical bills" [via sibling note] — [Abbott letter](https://gov.texas.gov/uploads/files/press/Thomas_Gleeson_Pablo_Vegas_Data_Centers_Directive_Letter_to_PUC_ERCOT_FINAL.pdf). New York's July 14 order imposed a data center permitting moratorium — [NCCETC dataset](https://www.dsireinsight.com/s/50-States-of-Energy-Affordability-Sept-2026-Actions.xlsx)
- **Federal.** The Ratepayer Protection Pledge (March 4, 2026) has large loads "build, bring, or buy" generation, with 282 utilities, cooperatives and developers and 23 governors joined as of July [via sibling note] — [196 FERC ¶ 61,245](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf). DOE urged PJM on Oct. 7 to prevent cost shifts from large loads, apparently its first such position filing at FERC in at least five years — [Utility Dive, Oct. 8, 2026](https://www.utilitydive.com/news/doe-pjm-ferc-ratepayer-protection-large-load-data-center/832479/)
- **Volume of state action.** 362 actions in 46 states, DC and Puerto Rico in the first report (June 2026), and 334 more in 42 states, DC and Puerto Rico since June — [Utility Dive, July 7](https://www.utilitydive.com/news/states-taking-action-energy-affordability-issue-deepens-report/824580/); [NCCETC, Sept. 30](https://nccleantech.ncsu.edu/2026/09/30/50-states-of-energy-affordability-report-finds-state-policymakers-establishing-cost-and-efficiency-metrics-in-push-for-affordability/)

#### History: how we got here (2024 to mid-2026)
- **July 30, 2024:** PJM 2025/26 auction clears $269.92, up from $28.92 [via sibling note] — [PJM](https://insidelines.pjm.com/pjm-capacity-auction-procures-sufficient-resources-to-meet-rto-reliability-requirement/)
- **Jan. 7, 2025:** the Eaton Fire ignites; 19 dead, about 9,500 structures destroyed; UCLA estimates $76-131B in losses across the LA fires — [Energy at Haas, Aug. 24, 2026](https://energyathaas.wordpress.com/2026/08/24/who-should-pay-for-utility-ignited-wildfires/)
- **Feb. 2025:** PJM's price collar adopted, with a $325 cap and $175 floor for two auctions, after state pressure — [NJ BPU](https://nj.gov/bpu/newsroom/2026/approved/20260212.html)
- **2025:** New Jersey bills spike by as much as 20% — [Utility Dive, Jan. 21, 2026](https://www.utilitydive.com/news/new-jersey-gov-sherrill-orders-electric-bill-credits-development-of-vpp-p/810085/)
- **July 2025:** One Big Beautiful Bill Act ends residential and other clean energy credits — [Canary Media](https://www.canarymedia.com/articles/utilities/energy-affordability-power-bills-2025)
- **Aug. 7, 2025:** California Supreme Court sends the NEM case back, faulting the lower court's deferential review [search summary only] — [pv magazine usa](https://pv-magazine-usa.com/2025/08/07/california-supreme-court-orders-solar-net-metering-policy-to-be-rereviewed-by-appeals-court)
- **Nov. 2025:** Democrats win governorships in Virginia and New Jersey and two Georgia PSC seats on affordability — [Canary Media](https://www.canarymedia.com/articles/utilities/energy-affordability-power-bills-2025)
- **Jan. 23-Feb. 2, 2026:** Winter Storm Fern lifts fuel costs, feeding later fuel-clause filings in Virginia and North Carolina — [Utility Dive, Oct. 7, 2026](https://www.utilitydive.com/news/virginia-regulators-approve-dominions-fuel-cost-recovery-securitization/832387/); [PowerLines Q2 2026](https://powerlines.org/wp-content/uploads/2026/07/PowerLines_UBAR-Q2-2026.pdf)
- **Feb. 12, 2026:** NJ BGS results roughly flat, helped by the collar — [NJ BPU](https://nj.gov/bpu/newsroom/2026/approved/20260212.html)
- **2026:** war with Iran disrupts Hormuz; oil up about 60% on the year by October, gasoline near $4.36 and diesel a record $6.53 in late September — [Canary Media, Oct. 5, 2026](https://www.canarymedia.com/articles/affordability/why-energy-bills-are-going-up)
- **Apr. 14, 2026:** EIA publishes the first disconnection census — [EIA-112](https://www.eia.gov/analysis/requests/residential/utility/)

#### What drove 2024-2025 prices
- All-sector prices rose 5.3% nominal and 2.6% real in 2025. Over 2019-2025 they rose 29% nominal and 3% real, and they remain 6% below 2010 in real terms — [LBNL/Brattle, slide 6](https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf)
- Residential rose 33% from 2019 to 2025 against 26% commercial and 27% industrial — [LBNL/Brattle, slide 7](https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf)
- 29 states saw real declines over 2019-2025, but 43 states and DC saw real increases in 2024-2025 — [LBNL/Brattle, slide 12](https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf)
- Primary year-on-year drivers: fuel and wholesale supply, distribution, new generation, transmission, storm recovery, capacity — [LBNL/Brattle, slide 21](https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf)
- Fuel: gas delivered to generators rose 36% from the 2024 low. Wholesale rose 2.9¢/kWh in ISO-NE, 2.7¢ in NYISO, 1.6¢ in PJM and 1.3¢ in MISO — [LBNL/Brattle, slide 23](https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf)
- PJM retail increases in 2025: DC 3.1¢/kWh, NJ 2.0¢, MD 1.5¢, IL 1.2¢, PA 1.2¢, IN 0.9¢, OH 0.8¢. Separate from capacity's 0.9¢, wholesale energy added 1.7¢ — [LBNL/Brattle, slide 24](https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf)
- Distribution: real IOU spending grew about 5% a year over 2019-2025, and distribution raised prices in 22 states in 2025. Examples: Florida's 0.9-3.2¢ storm surcharges, Central Maine Power's 2.5¢, NYSEG's 0.9¢ — [LBNL/Brattle, slides 26 and 31](https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf)
- Wildfire adds more than 4¢/kWh in California and is growing in the West; storms add more than 1¢ in some East and Gulf states — [LBNL/Brattle, slide 36](https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf)
- Transmission rose most in ISO-NE, 0.8¢/kWh real over 2019-2025, then NYISO 0.6¢, CAISO and PJM 0.4¢ — [LBNL/Brattle, slide 32](https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf)
- Policy: RPS compliance averages about 0.2¢/kWh and about 1¢ in several Mid-Atlantic and New England states. Market-based wind and solar show no obvious link to higher prices — [LBNL/Brattle, slides 37 and 39](https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf)
- Forward pressure: IOU generation capex rose 22% real in 2025. Expected gas plant cost through 2030 is about 65-90% above recent builds in real terms. Solar and wind PPA prices are up 60% and 100% real since 2020 — [LBNL/Brattle, slides 25 and 65](https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf)
- Interest rates are rising again, and US Bank expects utilities to lean more on convertible debt if rates stay higher for longer — [Utility Dive, Oct. 5, 2026](https://www.utilitydive.com/news/rising-interest-rates-utility-financing-us-bank/832131/)

### Inferences
- The April 2026 price peak and the later slowdown look like a fuel-rider and weather event sitting on a structural uptrend. Winter Storm Fern and spring fuel recovery lifted early-year prices, while the August reading was flattered by a high base (2025 rose sharply from May to September). I could not decompose this directly.
- CPI optics are changing. Electricity's lead over inflation was the core political talking point in 2025. At +4.4% against +3.7%, that line weakens, while the absolute bill keeps rising and the heating-oil and gasoline shock makes "energy costs" a broader issue.
- 2026 may not be a record year for requests. [Latitude Media](https://www.latitudemedia.com/news/why-are-electricity-prices-going-up/) reported $29B in H1 2025 and PowerLines' total for 2025 was $31B, against $23.1B through Q3 2026. Canary's "potentially beat 2025" looks unlikely unless Q4 is unusually large, even though individual quarters set records.
- The PJM states are the epicenter of this phase. STEO has the Middle Atlantic up 9.7% and East North Central up 8.9% in 2026, against 0.5% to 5.6% in the other seven divisions [my calculation from Table 7c].
- High disconnection states are mostly Southern, with high summer usage, weak seasonal protections and low-income shares. Remote disconnect through smart meters and prepaid plans may also matter in Texas and Oklahoma, but I found no source testing this.

### Gaps
- I could not explain Connecticut's -18.8% or New Hampshire's and Maine's double-digit rises. Monthly state data are preliminary and bill-cycle effects can be large.
- NJ's Residential Universal Bill Credit amount and whether it explains the -0.4% was not confirmed.
- Massachusetts conference outcome, Pennsylvania H.B. 1667 enactment, and whether Spanberger's conditions have an SCC decision date were not confirmed.
- Final 2026 PCIA values by utility were not confirmed from CPUC documents. The 350-455% range rests on one secondary site.
- EIA-112 covers only 2024. No 2025 survey result or trend is yet published that I could find.
- LIHEAP FY2027 continuing resolution status was not confirmed.
- Status of the June 10 California Supreme Court denial rests on an installer page and aggregators.

## 4. What are the live disagreements, and what is the strongest evidence on each side?

### Takeaway
The most important debate is whether load growth lowers or raises bills. The historical answer is that it lowered prices, while the forward answer in constrained regions is that it raises them, and both are supported. The second is whether utility capex and ROE or wholesale market design is the bigger controllable cost. The third, whether residential retail competition serves customers at all, is the most one-sided on the evidence I could read, though that evidence leans heavily on Massachusetts.

### Cited Findings

#### Are data centers raising household bills?
- **Lowered prices historically.** From 2019 to 2025, states with the highest load growth generally saw real prices fall, with over 1¢/kWh reduction in the highest-growth states in all-sector averages. States with contracting load often saw increases. Significant data center and crypto growth does not appear to alter this — [LBNL/Brattle, slides 51-52](https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf)
- **Residential link is weaker.** The relationship with residential prices "is not as clear," partly because C&I growth does not shift costs under typical allocation — [LBNL/Brattle, slide 52](https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf)
- **Raises prices when constrained.** PJM is LBNL's own counterexample: accelerated load growth plus supply and delivery constraints produced significant increases — [LBNL/Brattle, slide 54](https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf). The PJM monitor assigns $29.4B of four auctions to data centers and says ratepayers also pay higher energy and transmission costs — [Utility Dive, July 20, 2026](https://www.utilitydive.com/news/pjm-data-centers-capacity-auction-imm-bowring/825626/)
- **Conditional modeling.** Brattle and ESIG modeled a 500 MW, 15-year load in four settings. With spare capacity in a Southeast utility, existing customers' rates fell about 6% on average. If the load arrives late, uses less or leaves, customers bear costs. An 80% minimum billing demand cut the adverse-case impact by 52%. Regional markets spread costs broadly and expose customers to load growth elsewhere — [Brattle, Oct. 26, 2026](https://www.brattle.com/insights-events/publications/new-brattle-report-for-esig-quantifies-how-large-loads-affect-electricity-rates/)
- **Utility claims of benefit.** Georgia Power commits to at least $15 a month from 2029; DTE estimates 8% lower residential costs; AEP claims up to $21B of fixed-cost offsets. LBNL warns "positive outcomes are not assured" — [LBNL/Brattle, slide 58](https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf); [AEP Q3 release via sibling note](https://www.sec.gov/Archives/edgar/data/4904/000000490426000069/a3q20268kpressreleaseex991.htm)
- **Regional market structure problem.** State large-load tariffs cannot contain a PJM capacity price effect because capacity is cleared regionally. Brattle says effective protection may need regional coordination — [Brattle, Oct. 26, 2026](https://www.brattle.com/insights-events/publications/new-brattle-report-for-esig-quantifies-how-large-loads-affect-electricity-rates/)
- **Public view.** Heatmap's May 2026 poll of 4,118 voters found data center support collapsed and blame roughly doubled across parties, and notes prices rose before the AI build-out. Wording changes results hugely: other polls range from 15% to 69% blaming data centers [search summary only] — [Heatmap](https://heatmap.news/energy/data-centers-electricity-prices-blame). 48% believe a temporary ban would lower prices [search summary only] — [Third Way](https://www.thirdway.org/memo/do-americans-believe-banning-data-centers-will-lower-electricity-prices.pdf)

#### Utility profits and capex against everything else
- **Against utilities.** Shapiro's letter says 13 Pennsylvania utilities sought $975M after earning a combined $1.4B in 2024 — [Economic Liberties, Apr. 30, 2026](https://www.economicliberties.us/press-release/economic-liberties-applauds-gov-shapiros-call-to-rein-in-excessive-utility-profits/). Dunkle Werner and Jarvis find returns above capital-cost benchmarks, with excess costs of about $7B a year [via sibling note] — [J. Public Economics 2026](https://doi.org/10.1016/j.jpubeco.2026.105654). Authorized ROEs have trended slightly upward recently — [LBNL/Brattle, slide 64](https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf)
- **Shah's framing.** Jigar Shah argues that the planning model rewards building infrastructure for a handful of congested hours — [Utility Dive, Feb. 26, 2026](https://www.utilitydive.com/news/governors-are-promising-lower-power-prices-Jigar-Shah-Arnab-Pal/813128/)
- **For utilities.** Guy Caruso says requested and authorized ROEs have trended down over two decades, returns require regulator approval, and the greater failing lies in restructured markets — [Utility Dive](https://www.utilitydive.com/news/jigar-shah-electricity-bills-utility-profit-caruso/833188/). Former Colorado chair Ray Gifford: "I don't see hidden costs that can be suddenly squeezed out of the system" — [Utility Dive, Jan. 30, 2026](https://www.utilitydive.com/news/customers-should-not-expect-electric-bill-relief-in-2026-the-cake-is-bake/810450/)
- **Scale check.** EEI companies report that 61% of distribution and 47% of transmission investment comes from replacement or hardening — [LBNL/Brattle, slide 34](https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf). LBNL's national interest and earnings effect is only about 0.3¢/kWh of the 2019-2025 move — [LBNL/Brattle, slide 45](https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf)
- **Reform direction.** States are converging on ROE reviews, affordability metrics and grid utilization metrics. NCCETC's Nick Montoni: "more and more policymakers are concerned about utility business practices" — [NCCETC, Sept. 30, 2026](https://nccleantech.ncsu.edu/2026/09/30/50-states-of-energy-affordability-report-finds-state-policymakers-establishing-cost-and-efficiency-metrics-in-push-for-affordability/). Veterans warn that performance-based ratemaking depends entirely on being "well-designed" — [Utility Dive, Sept. 24, 2026](https://www.utilitydive.com/news/affordability-concerns-drive-momentum-for-performance-based-ratemaking/831120/)

#### Does residential retail competition help?
- **No, in Massachusetts.** Net losses in nine of ten years, $738.7M in total — [Mass.gov](https://www.mass.gov/competitive-electric-supply). Low-income customers fare worse and all ratepayers now share part of the cost — [MA AG 2026 update](https://www.mass.gov/doc/2026-competitive-supply-report/download)
- **Mechanism.** Inattention and incumbent brand advantage — [Hortaçsu et al. 2017](https://doi.org/10.1257/pol.20150235)
- **Industry response.** Critics say the AG leaves out product benefits such as rebates for EV charging [search summary only] — [WBUR, Apr. 2024](https://www.wbur.org/news/2024/04/03/competitive-electricity-suppliers-massachusetts-cost)
- **EIA-861 cross-check, sign only.** Comparing energy-only revenue per kWh against each IOU's bundled price minus its delivery price gives positive 2025 gaps in PA (+2.6¢), IL (+2.1¢), NY (+4.3¢), NJ (+1.3¢), CT (+0.7¢), MD (+0.8¢), RI (+1.2¢), and about zero in OH (-0.1¢), where aggregation is large. This overstates premiums: the method gives $711M for Massachusetts against the AG's $87.4M, and that figure includes aggregation. Use for direction at most [my calculation] — [EIA-861 2025](https://www.eia.gov/electricity/data/eia861/zip/f8612025.zip)
- **Aggregation is the exception.** The AG's reform effort explicitly leaves municipal aggregation and C&I markets alone — [Mass.gov](https://www.mass.gov/competitive-electric-supply)

#### Restructured versus vertically integrated
- **Restructuring worse.** Caruso says deregulated regions have performed worse on affordability, citing Charles River work that recent increases concentrate in California, the Northeast and parts of the Mid-Atlantic — [Utility Dive](https://www.utilitydive.com/news/jigar-shah-electricity-bills-utility-profit-caruso/833188/)
- **Hedge argument.** Vertically integrated states were shielded to some extent from capacity spikes because utilities self-supply — [LBNL/Brattle, slide 54](https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf)
- **Counter-evidence.** LBNL notes capacity's contribution did not greatly exceed earlier years and is comparable to other ISOs' past experience — [LBNL/Brattle, slide 24](https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf). Vertically integrated Georgia ratepayers face 10 GW of new build at about $20 a month, and Southeast utilities have the second-highest financing-cost effect, about 0.8¢/kWh — [Canary Media](https://www.canarymedia.com/articles/politics/solar-industry-spends-to-flip-control-of-georgia-utility-commission); [LBNL/Brattle, slide 45](https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf)
- **State action.** Atlantic City Electric petitioned on July 24, 2026 to develop up to 500 MW of company-owned batteries in New Jersey, arguing the BPU has authority under affordability powers — [NCCETC dataset](https://www.dsireinsight.com/s/50-States-of-Energy-Affordability-Sept-2026-Actions.xlsx)

#### Net metering cost shift
- **Real but concentrated.** Studies suggest under 0.5¢/kWh in about 40 states and over 2¢/kWh in California — [LBNL/Brattle, slide 37](https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf). California's court accepted the cost shift premise — [Cal. Ct. App.](https://biologicaldiversity.org/programs/energy-justice/pdfs/Court-of-Appeal-Decision-on-Remand-Net-Energy-Metering.pdf)
- **Against the framing.** Petitioners argued the tariff violated statutory growth requirements and neglected disadvantaged communities, and they lost on remand. The state Supreme Court's 2025 intervention concerned how much deference courts owe the CPUC, an issue petitioners had not raised below, not the merits — [Cal. Ct. App.](https://biologicaldiversity.org/programs/energy-justice/pdfs/Court-of-Appeal-Decision-on-Remand-Net-Energy-Metering.pdf)
- **Underlying pricing point.** Distribution is priced well above the near-zero cost of moving an extra kWh at most hours — [Energy at Haas, Sept. 14, 2026](https://energyathaas.wordpress.com/2026/09/14/why-dont-we-pay-for-distribution-lines-like-roads/)

#### Fixed charges and who pays for the grid
- **Economists.** Price at social marginal cost and recover fixed costs elsewhere. Borenstein's analogy is roads, largely paid for by taxes rather than usage fees — [Energy at Haas, Sept. 14, 2026](https://energyathaas.wordpress.com/2026/09/14/why-dont-we-pay-for-distribution-lines-like-roads/)
- **Practice.** 45 state actions on fixed charges or minimum bills in Q3 2026 alone — [NCCETC, Oct. 15, 2026](https://nccleantech.ncsu.edu/2026/10/15/the-50-states-of-solar-states-expand-distributed-generation-opportunities-by-enabling-meter-socket-adapters-and-storage-integration-in-q3-2026/)
- **Efficiency programs as targets.** Surcharges for efficiency have become political targets, including in Democratic states — [Canary Media, Oct. 5, 2026](https://www.canarymedia.com/articles/affordability/why-energy-bills-are-going-up). Massachusetts debates the same question in Mass Save eligibility — [Canary Media, Oct. 22, 2026](https://www.canarymedia.com/articles/energy-efficiency/massachusetts-weatherize-lower-income-homes)

#### Is this a crisis or a nominal illusion?
- **Modest in aggregate.** Real prices in 2025 were 3% above 2019 and 6% below 2010. The bill's rise equals 2.5% of the rise in household spending since 2019 ($480 of $19,100) — [LBNL/Brattle, slides 6 and 10](https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf)
- **Severe at the bottom.** 13.4M disconnections in a year. Among the lowest income quintile, $310 of an $8,000 expenditure increase is electricity — [EIA-112](https://www.eia.gov/analysis/requests/residential/utility/); [LBNL/Brattle, slide 10](https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf). Middle-income families are now feeling it because prices have outpaced wages, RMI's Joe Daniel says — [Utility Dive, Jan. 30, 2026](https://www.utilitydive.com/news/customers-should-not-expect-electric-bill-relief-in-2026-the-cake-is-bake/810450/)
- **Salience.** LBNL notes customers may focus on nominal rises rather than inflation-adjusted ones — [LBNL/Brattle, slide 13](https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf). Hua: "you don't really know how much you're paying for the product as you're using it" — [Latitude Media](https://www.latitudemedia.com/news/why-are-electricity-prices-going-up/)

#### Freezes and credits against real cost cutting
- **For.** Sherrill said her orders "will deliver relief to consumers and stop rate hikes" — [Utility Dive, Jan. 21, 2026](https://www.utilitydive.com/news/new-jersey-gov-sherrill-orders-electric-bill-credits-development-of-vpp-p/810085/)
- **Against.** GridLab and Energy Innovation authors say a freeze and free midday power "won't ultimately solve the underlying problems" — [Utility Dive op-ed, Oct. 13, 2026](https://www.utilitydive.com/news/solving-californias-energy-affordability-crisis-can-help-the-whole-nation/832815/). Securitization lowers today's bill and adds interest — [Utility Dive, Oct. 7, 2026](https://www.utilitydive.com/news/virginia-regulators-approve-dominions-fuel-cost-recovery-securitization/832387/)
- **Demand-side alternative.** Brattle says residential VPPs reaching a 4% peak reduction nationwide would more than triple capability from 10 to 35 GW and cut household bill increases by more than half over five years — [Utility Dive, Oct. 14, 2026](https://www.utilitydive.com/news/scaling-vpps-could-cut-electric-bill-increases-by-half-brattle/832956/)

#### Federal policy blame
- **Trump raises costs.** Tax credit repeal, tariffs on copper, steel and batteries, and emergency orders keeping seven coal plants open, the first of which a court recently ruled illegal — [Canary Media, Oct. 5, 2026](https://www.canarymedia.com/articles/affordability/why-energy-bills-are-going-up). Energy Innovation estimated $170 a year more per household by 2035 — [Canary Media](https://www.canarymedia.com/articles/utilities/energy-affordability-power-bills-2025)
- **Structural causes predate him.** The same reporting grants the problem began before Trump took office, and PowerLines' Hua says so directly — [Canary Media, Oct. 5, 2026](https://www.canarymedia.com/articles/affordability/why-energy-bills-are-going-up)

#### Who pays for wildfire?
- **Limit utility liability.** Haas's analysis argues strict inverse condemnation makes the allocation inefficient and that the debate is not zero sum — [Energy at Haas, Aug. 24, 2026](https://energyathaas.wordpress.com/2026/08/24/who-should-pay-for-utility-ignited-wildfires/)
- **"You break it, you fix it."** Survivors and legislators rejected Newsom's proposal in August 2026 — [Utility Dive, Sept. 1, 2026](https://www.utilitydive.com/news/wildfire-costs-california-legislature-solar/829295/)

### Inferences
- The data center debate resolves into a two-part test: is there spare capacity, and does the tariff's minimum take cover the incremental cost? PJM fails the first test for now, and regional clearing limits what a state tariff can do. Vertically integrated Southeast utilities have more tools but carry the stranded-asset risk.
- The ROE fight is more about level of return on a much bigger base than about history. If Pennsylvania's Treasury-plus-2% formula took effect at, say, a 4.5% Treasury yield (my assumption), it would imply 6.5% against a 9.75% national median, which is why I expect litigation and auction opt-outs.
- For residential retail competition, the evidence burden has shifted to its defenders. The politically sustainable forms now are opt-out municipal aggregation and CCAs, not door-to-door or teaser-rate individual contracts. Falling marketer counts and rising aggregation in EIA data are consistent with this, subject to the data caveats above.
- The "crisis or illusion" dispute is partly about averages. Both sides are right about different distributions.
- Net metering is a symptom of the pricing problem as much as a cause. High volumetric distribution charges are what make self-generation pay at the retail rate, so moving fixed costs off the kWh would change much of that fight.

### Gaps
- Could not read Brattle/ESIG's full report (403); the summary lacks PJM, MISO and ERCOT results.
- No independent audit of utility claims about residential savings from large loads was found.
- I found no rigorous US-wide estimate of residential prices in retail choice versus default service for 2024-2026. Byrne, Martin and Nah's retail electricity field experiment was not confirmed (the DOI I tried was wrong).
- Illinois, New York, Ohio and Pennsylvania state-level supplier premium reports were not read; ICC and PA PUC sites did not connect.
- Whether disconnections fall when protections are added was not tested. NEADA argues that more than a million shutoffs in most summer months shows weak protection, but state-level causal evidence was not found.

## 5. What do newcomers commonly get wrong?

### Takeaway
The commonest errors are treating rates as bills, shutoff events as households, nominal as real, national as local, and any single cause as the cause.

### Cited Findings
- **"California has the highest bills."** California pays nearly the highest rates, 31.35¢ in 2025, but used 494 kWh for a $154.73 bill, close to the US average of $150.68. Alabama pays 16.09¢ and $184.31 on 1,145 kWh — [EIA-861 2025](https://www.eia.gov/electricity/data/eia861/zip/f8612025.zip). LBNL: "California not an outlier on bills" — [LBNL/Brattle, slide 14](https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf). Note these exclude gas and heating oil
- **"A lower rate means a lower bill."** California's fixed charge lowers per-kWh prices without changing utility revenue, and a given bill may or may not fall [search summary only] — [Barchart/PG&E](https://www.barchart.com/story/news/515529/pge-lowers-electric-prices-in-march-fifth-electric-rate-drop-since-early-2024)
- **"EIA's price is the tariff rate."** EIA's average price is revenue divided by kWh, so fixed charges sit inside it and it differs from the marginal rate on a customer's tariff. It moves with bill timing and sales volume as well as with rates [my reading of the tables] — [EIA EPM Table 5.3](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_3)
- **"13 million households were cut off."** NEADA's letter says households, but EIA counts disconnection events, and an account can recur — [NEADA letter](https://neada.org/wp-content/uploads/2026/07/LIHEAP-Letter-Appropriations-Leadership.pdf); [EIA-112](https://www.eia.gov/analysis/requests/residential/utility/)
- **"Shutoffs were about 3.5 million a year."** That was NEADA's estimate for 2024 before EIA's data. The census found 13.4M events — [Utility Dive, Jan. 30, 2026](https://www.utilitydive.com/news/customers-should-not-expect-electric-bill-relief-in-2026-the-cake-is-bake/810450/); [EIA-112](https://www.eia.gov/analysis/requests/residential/utility/)
- **"Shutoffs peak in the heat."** Electric disconnections were lowest in July and highest in October in 2024 — [EIA-112](https://www.eia.gov/analysis/requests/residential/utility/)
- **"Electricity outran inflation everywhere."** 29 states saw real price declines over 2019-2025 — [LBNL/Brattle, slide 12](https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf)
- **"Bills rose 40%."** NEADA's own summer series shows about 40% nominal but only about 7% real since 2020 — [NEADA, June 2026](https://neada.org/wp-content/uploads/2026/06/NEADA-CEPC-Summer-Cooling-Update.pdf)
- **"Data centers caused it."** Prices were rising before the AI build-out, and historical growth correlates with lower prices — [Heatmap, search summary only](https://heatmap.news/energy/data-centers-electricity-prices-blame); [LBNL/Brattle, slide 51](https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf)
- **"Data centers are innocent."** PJM's capacity effect is real, and the monitor attributes 46% of four auctions to them — [Utility Dive, July 20, 2026](https://www.utilitydive.com/news/pjm-data-centers-capacity-auction-imm-bowring/825626/)
- **"Renewables raised prices."** Market-based wind and solar show no obvious correlation with price increases. Binding RPS and net metering do in some states — [LBNL/Brattle, slides 37-39](https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf)
- **"Wholesale price falls mean bills fall."** Wholesale is one component, and residential prices also carry T&D upgrades and capacity — [EIA STEO, Oct. 2026](https://www.eia.gov/outlooks/steo/archives/oct26.pdf). EIA has wholesale prices falling in 2027 while residential prices keep rising
- **"A flat BGS auction means pressure is over."** One year's auction covers only a third of load — [NJ BPU, Feb. 12, 2026](https://nj.gov/bpu/newsroom/2026/approved/20260212.html)
- **"The rate request is the bill."** Regulators approve 58-66% on recent evidence, and PowerLines covers gas as well as electric — [LBNL/Brattle, slide 62](https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf); [PowerLines Q2 2026](https://powerlines.org/wp-content/uploads/2026/07/PowerLines_UBAR-Q2-2026.pdf)
- **Comparing PowerLines with S&P.** PowerLines' $31B for 2025 and S&P's $18B are not the same measure — [Stateline, search summary](https://stateline.org/2026/07/14/relief-from-energy-bills-unlikely-as-utilities-request-billions-in-rate-hikes/); [LBNL/Brattle, slide 61](https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf)
- **"Customer" counts.** PowerLines lists Oncor at 13,000,000 customers while EIA-112 shows about 3.48M residential accounts. CalCCA's "more than 15 million customers" sits against 5.53M California CCA residential accounts in EIA. The larger numbers look like people served rather than accounts [my reading] — [PowerLines Q2 2026](https://powerlines.org/wp-content/uploads/2026/07/PowerLines_UBAR-Q2-2026.pdf); [EIA-112 microdata](https://www.eia.gov/analysis/requests/residential/utility/xls/112%20electric%20utility%20level%20data%202024.xlsx)
- **"Deregulated means market-priced for households."** Most retail customers pay seasonal averages, and even Texas REP customers pay a regulated TDU charge — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67106); [ElectricityPlans](https://www.electricityplans.com/texas/tdu-delivery-charges/)
- **"Bad actors are the supplier problem."** In Massachusetts, 51.45% of losses come from suppliers 10-30% above basic service and 4.71% from those above 90% — [MA AG 2026 update](https://www.mass.gov/doc/2026-competitive-supply-report/download)
- **"Regulators can just say no."** Few requests are rejected outright. A Michigan nonprofit worker who attended the MPSC's August workshop says that without outside evidence the agency is limited by what the utility provides — [PowerLines Q3 2026](https://powerlines.org/wp-content/uploads/2026/10/PowerLines_UBAR-Q3-2026.pdf)
- **Misreading EIA categories.** Texas REPs appear as bundled, and the EIA-861 "dynamic pricing" number mixes program types. PG&E's reported count jumped from 0.17M to 0.66M in a year, which looks like reporting change rather than behavior [my reading] — [EIA-861 2025](https://www.eia.gov/electricity/data/eia861/zip/f8612025.zip)
- **Confusing price and share of wallet.** Electricity bills are 1.8% of average pre-tax income but 9.86% for the lowest-income families on NEADA's energy measure — [LBNL/Brattle, slide 9](https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf); [NEADA, June 2026](https://neada.org/wp-content/uploads/2026/06/NEADA-CEPC-Summer-Cooling-Update.pdf)

### Inferences
- A veteran asks four things of any bill claim: rate or bill, nominal or real, which state and supply regime, and is it a base rate, rider or supply change?
- An oil price shock mostly reaches electricity bills in Hawaii and Alaskan villages, and reaches other households through heating oil and gasoline. On the mainland, gas matters far more — [EIA](https://www.eia.gov/energyexplained/electricity/prices-and-factors-affecting-prices.php).

### Gaps
- No systematic error catalogue exists; this list is my own synthesis from the data.
- The Alabama and California comparison ignores gas and oil heating bills. A total household energy comparison by state was not assembled.

## 6. Which leading indicators, data releases and calendar events do practitioners track?

### Takeaway
Through mid-2027 the calendar turns on the midterms and Georgia on Nov. 3, PJM's auction on Dec. 22, February default-service auctions, the backstop window in March, and the June 1 rate reset. For monthly tracking, the essential series are EIA 861M, CPI electricity, STEO, PowerLines, NEADA and rider filings.

### Cited Findings

#### Data releases

| Indicator | What it shows | Cadence, latest | Source |
|---|---|---|---|
| EIA EPM Table 5.3 and 5.6.A | Price by sector and state | Monthly. Aug. data released Oct. 23; next Nov. 24, 2026 | [EIA](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_3) |
| EIA STEO Table 7c | Regional price forecast | Monthly. Oct. 6 latest | [EIA](https://www.eia.gov/outlooks/steo/archives/oct26.pdf) |
| BLS CPI electricity | Bills against inflation | Monthly. Sept. latest | [BLS](https://api.bls.gov/publicAPI/v1/timeseries/data/CUUR0000SEHF01) |
| EIA-861 annual | Bills, shoppers, NEM, TOU, AMI | Annual. 2025 final published | [EIA](https://www.eia.gov/electricity/data/eia861/) |
| EIA-112 | Notices, shutoffs, reconnections | First edition Apr. 14, 2026 (2024 data) | [EIA](https://www.eia.gov/analysis/requests/residential/utility/) |
| LBNL/Brattle price trends | Driver attribution | Annual, with updates. July 2026 | [LBNL](https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf) |
| PowerLines Utility Bills Are Rising | Rate requests | Quarterly. Q3 published Oct. 2026 | [PowerLines](https://powerlines.org/wp-content/uploads/2026/10/PowerLines_UBAR-Q3-2026.pdf) |
| S&P RRA | ROE, rate case outcomes | Periodic. H1 2026 median 9.75% [snippet] | [S&P](https://www.spglobal.com/market-intelligence/en/news-insights/research/2026/09/average-gas-roe-edges-down-as-electric-holds-firm-in-h1-2026) |
| NCCETC 50 States reports | Policy action counts and detail | Quarterly. Affordability Sept. 30; Solar Oct. 15 | [NCCETC](https://nccleantech.ncsu.edu/feed/) |
| NEADA | Arrears, seasonal bills | Seasonal. Sept. 14 winter outlook | [NEADA](https://neada.org/feed/) |
| Halcyon tracker | Large-load tariffs | Rolling. 264 filings at Aug. 17 | [Utility Dive](https://www.utilitydive.com/news/large-load-tariffs-lbnl-brattle/829796/) |
| PJM monitor reports | Wholesale cost, capacity attribution | Quarterly | [Monitoring Analytics via Utility Dive](https://www.utilitydive.com/news/pjm-capacity-energy-market-reliability-monitoring-analytics/814647/) |
| Massachusetts AG report | Supplier premium | Roughly annual; March 2026 | [Mass.gov](https://www.mass.gov/competitive-electric-supply) |
| SEIA/WoodMac | Residential solar | Quarterly. Q3 2026 report covers Q2 | [Mercom](https://mercomindia.com/us-solar-installations-jump-45-yoy-to-11-4-gw-in-q2-2026) |
| Henry Hub | Fuel input | Daily. STEO $3.48 for 2026 | [EIA](https://www.eia.gov/outlooks/steo/archives/oct26.pdf) |

#### Dated calendar

| Date | Event | Why it matters | Source |
|---|---|---|---|
| Nov. 1, 2026 | National Grid and Unitil lower heat pump rates | First state-mandated seasonal rate test | [Canary](https://www.canarymedia.com/articles/heat-pumps/massachusetts-increase-winter-heat-pump-rates) |
| Nov. 3, 2026 | Midterms; nine states pick regulators; Georgia PSC could flip | Direct test of affordability politics | [Canary](https://www.canarymedia.com/articles/politics/solar-industry-spends-to-flip-control-of-georgia-utility-commission) |
| Nov. 24, 2026 | EIA EPM with September data | Shows whether the slowdown continued | [EIA](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_3) |
| Dec. 15-22, 2026 | PJM 2029/30 BRA close and results; cap $337.83 | Next capacity bill signal [via sibling note] | [PJM parameters](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction-report.pdf); [PJM schedule](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.xlsx) |
| Jan. 1, 2027 | Maine municipal CCA enablement date; PG&E 2027 rates in A.25-05-009 [search summary only] | New CCA state; PCIA reset | [NCCETC](https://www.dsireinsight.com/s/50-States-of-Energy-Affordability-Sept-2026-Actions.xlsx) |
| Feb. 2027 (expected) | NJ BGS auction, by pattern (Feb. 6-10 in 2026) | First read on post-2028 capacity | [NJ BPU](https://nj.gov/bpu/newsroom/2026/approved/20260212.html) |
| Mar. 1-28, 2027 | PJM backstop window; results May 10; FERC yet to rule | Long-dated cost allocation to data centers [via sibling note] | [PJM](https://insidelines.pjm.com/pjm-files-amended-reliability-backstop-proposal/) |
| June 1, 2027 | New PJM delivery year; NJ BGS rates reset | Standard reset date | [NJ BPU](https://nj.gov/bpu/newsroom/2026/approved/20260212.html) |
| July 2027 | FirstEnergy Ohio proposed first step | Ohio distribution rates | [Canary](https://www.canarymedia.com/articles/energy-equity/price-hikesfirstenergy-ohio-rate-case) |
| Jan. 1, 2028 | California dates, as NCCETC describes the bills: CCA data center tariffs; CPUC performance metrics proceeding opens | Cost allocation design | [NCCETC](https://www.dsireinsight.com/s/50-States-of-Energy-Affordability-Sept-2026-Actions.xlsx) |
| 2028 | JCP&L's request would reach bills if approved | NJ pause test | [PowerLines Q3](https://powerlines.org/wp-content/uploads/2026/10/PowerLines_UBAR-Q3-2026.pdf) |
| 2029-2031 | Georgia Power's $15/month commitment period | Tests the load-growth benefit claim | [NCCETC](https://www.dsireinsight.com/s/50-States-of-Energy-Affordability-Sept-2026-Actions.xlsx) |
| Open | Virginia SCC on Dominion-NextEra; MA conference report; PA H.B. 1667; FY2027 LIHEAP | Dates not confirmed | [Utility Dive](https://www.utilitydive.com/news/virginia-governor-seeks-6-year-rate-freeze-if-dominion-nextera-merger-is-ap/833478/) |

#### What the pros watch
- **Approval share and speed.** LBNL's series of 64-66% against a 52% history, and regional shifts, especially New England and the Southeast — [LBNL/Brattle, slides 62-63](https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf)
- **Under-recovered fuel balances.** Dominion's $1.1B and Duke's $0.8B show how winter storms arrive on bills months later — [PowerLines Q2 2026](https://powerlines.org/wp-content/uploads/2026/07/PowerLines_UBAR-Q2-2026.pdf)
- **Capacity cost per kWh at the state level.** Regional averages hide hedges and self-supply — [LBNL/Brattle, slide 44](https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf)
- **Minimum take and exit terms in large-load tariffs.** The median minimum billing demand is 80% and term 12 years since 2025 [via sibling note] — [LBNL/Brattle tariff brief](https://eta-publications.lbl.gov/sites/default/files/2026-08/rate_designs_large_loads_2026.08.10.pdf)
- **Whether governors' ROE language spreads.** Pennsylvania, Delaware, New Jersey, Indiana and California are all active. Nine ROE-rate and five ROE-rule entries appear in NCCETC's September data [my count] — [NCCETC dataset](https://www.dsireinsight.com/s/50-States-of-Energy-Affordability-Sept-2026-Actions.xlsx)
- **Bill-assistance activity.** 38 bill assistance, 19 low-income discount, 13 payment plan, 12 arrearage management and 12 disconnection policy entries [my count] — [NCCETC dataset](https://www.dsireinsight.com/s/50-States-of-Energy-Affordability-Sept-2026-Actions.xlsx)
- **Interest rates.** Rising rates feed directly into the next rate case — [Utility Dive, Oct. 5, 2026](https://www.utilitydive.com/news/rising-interest-rates-utility-financing-us-bank/832131/)
- **Utility equity reactions.** A 20-23% one-day fall in PG&E and Edison shows how wildfire liability transmits to cost of capital — [Utility Dive, Sept. 1, 2026](https://www.utilitydive.com/news/wildfire-costs-california-legislature-solar/829295/)
- **Winter weather.** NEADA's 8.7% assumes a warmer El Niño winter, so a cold one means upside to bills and arrears — [NEADA, Sept. 14, 2026](https://neada.org/wp-content/uploads/2026/09/winterheatingreport.pdf)

### Inferences
- If Georgia's PSC flips on Nov. 3, expect Southeast load-growth planning to tighten and other elected commissions to attract outside money. SEIA's small spend shows how cheap these races are relative to their stakes.
- The first real test of the "load growth benefits households" claim comes in 2029-2031 in Georgia, not in 2026.
- A December PJM result at the $337.83 cap would be expected, so the informative signal is the size of any shortfall rather than the price.
- A second EIA-112 release would be the most valuable new dataset in this space, because it would show the first trend.

### Gaps
- BLS release dates could not be read (bls.gov returned 403). The next STEO date was not captured.
- Pennsylvania December price-to-compare changes, Massachusetts basic service dates, Connecticut standard offer dates, Maryland SOS and Ohio SSO auction results were not confirmed; state sites were blocked or unavailable. These are standard practitioner reference points that a reader should add.
- MISO, NYISO and ISO-NE retail pass-through detail is thin here; see regional-markets.md.
