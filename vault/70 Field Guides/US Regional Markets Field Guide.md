---
type: guide
title: US Regional Markets Field Guide
aliases: []
pillars: [regional-markets]
tags: [pillar/regional-markets]
status: solid
created: 2026-11-01
updated: 2026-12-28
as_of: 2026-11-01
sources: []
---

## The Short Version

- Seven [[Organized Wholesale Market|organized markets]] ([[PJM Interconnection|PJM]], [[Midcontinent Independent System Operator|MISO]], [[Electric Reliability Council of Texas|ERCOT]], [[California Independent System Operator|CAISO]], [[Southwest Power Pool|SPP]], NYISO and [[ISO New England|ISO-NE]]) price energy at each location's marginal value, and those prices are meant to steer both dispatch and long-run investment ([MISO IMM 2025](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)). The Southeast has no central market, and the rest of the West is still picking one.
- What separates the markets is how they pay for reliability. PJM, MISO, NYISO and ISO-NE run capacity auctions, ERCOT pays through energy and ancillary prices, California uses bilateral contracts under state rules, and the Southeast plans through regulated utilities. So [[Computational Load|data center load]] shows up as a capacity price crisis in PJM, a queue fight in Texas and a [[General Rate Case|rate case]] in the Carolinas.
- PJM's capacity price rose from $28.92/MW-day for 2024/25 to the $325.00 cap for 2028/29. The July 2026 auction finished 6,831 MW short of the [[Reliability Requirement|reliability requirement]], with a 14.7% [[Planning Reserve Margin|reserve margin]] against a 20% target ([PJM BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)).
- The cap is holding the price down. PJM's simulation without the collar clears $554.72 across the [[Regional Transmission Organization|RTO]] and $776.69 in [[Commonwealth Edison|ComEd]], which would lift the auction's value from $16.4 billion to $29.7 billion ([PJM BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)).
- $325/MW-day works out to about $21/MWh for a customer with a 60% [[Load Factor|load factor]]. PJM's monitor measured capacity at $19.61/MWh across all load in H1 2026 ([Monitoring Analytics Q2 2026](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)).
- PJM's next auction window is Dec. 9 to 15, with results on Dec. 22 ([PJM auction schedule](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.xlsx)). All of the 5,962 MW rise in the forecast peak is load adjustments ([2029/30 workbook](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction.xlsx); [2028/29 workbook](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-planning-period-parameters-for-base-residual-auction.xlsx)), and PJM's CEO says it would take "substantial load reduction" to clear below the cap ([Mills letter, Sept. 1, 2026](https://www.pjm.com/-/media/DotCom/about-pjm/who-we-are/public-disclosures/2026/20260901-pjm-president-ceo-response-to-md-office-of-peoples-counsel-letter-regarding-base-residual-auction-2029-2030.pdf)).
- Who pays for new supply is unresolved. [[Federal Energy Regulatory Commission|FERC]] accepted PJM's 15-year backstop on Sept. 29 but suspended it to Feb. 28, 2027 ([196 FERC ¶ 61,245](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf)), rejected the curtail-first plan on Oct. 9 ([197 FERC ¶ 61,019](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9207/20261009-er26-3515-000.pdf)), and PJM announced an amended version on Oct. 29 for a March 2027 window ([PJM](https://insidelines.pjm.com/pjm-files-amended-reliability-backstop-proposal/)), which it filed on Nov. 9 as ER27-454 ([PJM answer, p. 1](https://www.pjm.com/-/media/DotCom/documents/ferc/filings/2026/20261222-er27-454-000.pdf)).
- ERCOT has no [[Capacity Market|capacity market]], and scarcity now pays little: its [[Operating Reserve|operating reserve]] adder raised prices by about $0.02/MWh in 2025 ([ERCOT IMM 2025](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). Its [[Load Interconnection Queue|large load queue]] had reached about 474 GW by late July ([POWER](https://powermag.com/abbott-orders-full-audit-of-texas-data-center-interconnection-queue-threatens-to-deny-grid-access/)), the governor's Aug. 3 audit demand froze it ([Utility Dive](https://www.utilitydive.com/news/texas-hits-pause-data-center-interconnections/827046/)), and by Sept. 14 only 66.4 GW was eligible for [[Batch Zero]] ([RTO Insider summary](https://www.rtoinsider.com/143214-ercot-completes-batch-zero-condition-classification/)).
- MISO is the counterexample so far. Its annual average capacity price fell to about $126/MW-day for 2026-27 as supply rose, though its monitor says over-accredited solar explains part of the drop ([MISO IMM 2025](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)).
- The West is splitting between two day-ahead markets. [[Extended Day-Ahead Market|EDAM]] went live May 1, 2026 with [[PacifiCorp]] ([Utility Dive](https://www.utilitydive.com/news/edam-is-solid-and-stable-so-far-says-caiso/819579/)), [[Portland General Electric|PGE]] joined Oct. 1 ([PGE release](https://finviz.com/news/397927/pge-launches-day-ahead-energy-market-operations-unlocking-new-savings-for-customers)), and [[Markets+]] targets October 2027 ([SPP](https://www.spp.org/western-services/marketsplus/)). [[Bonneville Power Administration|BPA]]'s draft decision is the swing event. BPA had planned it for early December and now says early in the new year ([BPA, read Dec. 28, 2026](https://www.bpa.gov/learn-and-participate/projects/day-ahead-market)).
- Federal power is being tested in two directions. FERC told six RTOs to justify their [[Large Load|large load]] rules, with proposals due in November ([Utility Dive](https://www.utilitydive.com/news/ferc-duke-energy-large-load-tariff-nitsa/832847/)) and PJM's case in [[Abeyance|abeyance]] through Nov. 16 ([PJM legal report](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mc/2026/20261028/20261028-item-05c---pjm-regulatory-report.pdf)), while the [[US Court of Appeals for the D.C. Circuit|D.C. Circuit]] on Sept. 11 vacated [[US Department of Energy|DOE]]'s first emergency order for the Campbell coal plant ([*Michigan v. DOE*](https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159.pdf)).
- Four questions fix most misread headlines: what unit, what period, what accreditation basis, and who is actually exposed.

## How It Actually Works

### Every organized market runs a version of the same two-settlement model

[[PJM Interconnection|PJM]] shows the sequence. Day-ahead bids and offers close at 11:00 the day before delivery, results post around 13:30, and real-time dispatch then runs every five minutes, with a separate [[Pricing Run|pricing run]] setting the price ([PJM Manual 11](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)). The other [[Regional Transmission Organization|RTOs]] differ in timing and keep the logic, with two variations. [[California Independent System Operator|CAISO]] clears a fifteen-minute market between the day-ahead and five-minute runs ([Order 825](https://www.govinfo.gov/content/pkg/FR-2016-06-30/html/2016-15196.htm)). [[Electric Reliability Council of Texas|ERCOT]]'s day-ahead positions are strictly financial, and its real-time energy settles on 15-minute intervals ([ERCOT IMM 2025](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). In PJM's case settlement has two legs:

$$
S = q_{1}\,p_{1} + \left(q_{2} - q_{1}\right) p_{2}
$$

S is cash in dollars, q₁ and p₁ are the day-ahead cleared MWh and $/MWh, and q₂ and p₂ are the metered MWh and real-time $/MWh. A load that clears 100 MWh at $50 and consumes 125 MWh with real time at $48 pays $5,000 plus $1,200. Only the deviation sees the real-time price.

The price at a node has three parts: energy, [[Transmission Congestion|congestion]] and losses ([ISO-NE IMM primer](https://www.iso-ne.com/static-assets/documents/100023/imm-markets-primer.pdf)).

$$
p_{n} = \lambda - \sum_{k} \phi_{n,k}\,\mu_{k} + \ell_{n}
$$

pₙ is the price at node n in $/MWh, λ is the energy price at the [[Reference Point|reference bus]], φ is the MW of flow on constraint k per MW injected at n and withdrawn at the reference bus, μ is that constraint's [[Shadow Price|shadow price]] in $/MWh (zero unless it binds), and ℓ is the marginal loss term. The congestion sum is the dual-variable form from the contract network literature ([Hogan 1992](https://doi.org/10.1007/bf00133621)). PJM publishes all three components by [[Pricing Node|pricing node]] in its Data Miner 2 feeds ([PJM Data Miner 2](https://dataminer2.pjm.com/list)).

Worked example, with illustrative numbers. Two nodes share a 1,000 MW line. Node A has generation at $30/MWh. Node B holds 1,400 MW of load and local generation at $80/MWh. The line binds, so A sends 1,000 MW and B's plant runs 400 MW. With B as the reference bus, λ is $80, φ is 1 at A and 0 at B, and μ is $50, so A prices at $30 and B at $80.

| Party | MW | Price | Hourly cash |
|---|---:|---:|---:|
| Load at B | 1,400 | $80 | pays $112,000 |
| Generator at A | 1,000 | $30 | receives $30,000 |
| Generator at B | 400 | $80 | receives $32,000 |
| [[Congestion Revenue\|Congestion rent]] | 1,000 | $50 spread | $50,000 left over |

That $50,000 is the congestion rent, and the right to it belongs to holders of [[Financial Transmission Right|financial transmission rights]], called congestion revenue rights in ERCOT ([ERCOT IMM 2025](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). A 1,000 MW right from A to B pays MW times the sink-minus-source congestion spread, or $50,000. If load holds it, its net cost is $62,000, exactly the production cost.

Real prices decompose the same way, and they show that administrative parameters can move a price as much as fuel. PJM's real-time load-weighted [[Locational Marginal Pricing|LMP]] rose $20.79/MWh, or 40.2%, from $51.75 in H1 2025 to $72.54 in H1 2026. Transmission constraint penalty factors accounted for $9.43, fuel and consumables $7.26, market power $1.82 and emissions $1.06, and the monitor says most of the [[Transmission Constraint Penalty Factor|penalty factor]] cost fell during [[Winter Storm Fern]] ([Monitoring Analytics Q2 2026](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)). A penalty factor is the most the engine will spend to hold a constraint: PJM's default is $30,000/MWh in the day-ahead dispatch run, and $2,000/MWh in the day-ahead pricing run and in real time. During a reserve shortage the [[System Energy Price|energy component]] can reach $3,700/MWh, the $2,000 offer cap plus $1,700 of reserve penalties ([PJM Manual 11](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)).

The standard yardstick across markets is the [[All-In Price|all-in price]]: load-weighted real-time energy plus capacity, [[Ancillary Service|ancillary services]] and [[Uplift|uplift]] per MWh, excluding transmission and distribution ([ISO-NE EMM 2025](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf)). In 2025 it averaged about $53/MWh in [[Midcontinent Independent System Operator|MISO]], up 67% ([MISO IMM 2025](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)), and about $38/MWh in ERCOT, up 13.8% ([ERCOT IMM 2025](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). PJM's monitor reports a different number, total wholesale cost, which includes transmission: $114.50/MWh in H1 2026 ([Monitoring Analytics Q2 2026](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)). The two should not be compared directly.

### Capacity turns a reliability standard into a MW target and a price

PJM's [[Reliability Pricing Model]] is the reference design. Planners find the reserve level that meets a [[Loss of Load Expectation|one-day-in-ten-years]] loss of load standard, restate it in accredited capacity, and draw a demand curve around it ([PJM parameters report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction-report.pdf)).

$$
R = L\,F, \qquad F = \left(1 + m\right) a
$$

R is the [[Reliability Requirement|reliability requirement]] in MW [[Unforced Capacity|UCAP]], L the forecast peak in MW, F the [[Forecast Pool Requirement]] in UCAP per peak MW, m the [[Planning Reserve Margin|Installed Reserve Margin]] as a fraction, and a the [[Pool-Wide Accredited UCAP Factor|pool-wide accredited UCAP factor]] ([Manual 18 §2.1.4](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf)). The two most recent parameter sets, in PJM's own numbers ([2028/29 workbook](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-planning-period-parameters-for-base-residual-auction.xlsx); [2029/30 workbook](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction.xlsx)):

| Parameter | 2028/29 | 2029/30 | Change |
|---|---:|---:|---:|
| Forecast peak, MW | 165,953.5 | 171,915.5 | +5,962 |
| [[Load Adjustment]] adder inside that peak, MW | 16,252 | 22,300 | +6,048 |
| Peak without the adder, MW | 149,701.5 | 149,615.5 | -86 |
| Installed Reserve Margin | 20.0% | 20.4% | +0.4 pt |
| Pool-wide accredited UCAP factor | 0.7834 | 0.7668 | -0.0166 |
| Forecast Pool Requirement | 0.9401 | 0.9232 | -0.0169 |
| Reliability requirement, MW UCAP | 156,013 | 158,712 | +2,699 |
| [[Installed Capacity Rating\|Installed capacity]] equivalent, MW | 199,144 | 206,986 | +7,842 |
| [[Reference Resource\|Reference resource]] accredited factor | 0.79 | 0.76 | -0.03 |
| Price cap, $/MW-day UCAP | 325.00 | 337.83 | +12.83 |
| Price floor, $/MW-day UCAP | 175.00 | 181.91 | +6.91 |
| [[Cost of New Entry\|Gross CONE]], $/MW-day UCAP | 776.14 | 840.34 | +64.20 |
| Energy and ancillary offset, $/MW-day UCAP | 450.45 | 495.89 | +45.44 |
| [[Net Cost of New Entry\|Net CONE]], $/MW-day UCAP | 325.69 | 344.46 | +18.77 |
| Normal curve maximum, $/MW-day UCAP (our arithmetic) | 554.72 | 594.48 | +39.76 |

Five things in that table are easy to miss. First, UCAP is a moving ruler. The requirement rose 1.7% in UCAP, but the installed capacity it implies rose 3.9%, because accreditation fell. Second, **the forecast growth is entirely load adjustments**, which PJM's workbook defines by zone under [Manual 19](https://www.pjm.com/-/media/DotCom/documents/manuals/m19.pdf) Attachment B. Without them the peak forecast fell 86 MW.

Third, the December cap is a restatement and not a raise. The collar is fixed in installed terms at $256.75/MW-day, and the UCAP price divides that by the reference resource's accredited factor.

$$
p_{u} = \frac{p_{i}}{r}
$$

So 256.75 / 0.79 = $325.00 and 256.75 / 0.76 = $337.83. PJM attributes the change to the reference resource factor moving from 79% to 76% ([PJM parameters report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction-report.pdf)).

Fourth, the uncapped result is the top of the normal demand curve. The tariff maximum is the greater of two values ([PJM parameters report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction-report.pdf)):

$$
\bar{p} = \max\left(1.15\,G - 0.75\,E,\ 0.2\,G\right)
$$

G is Gross CONE and E is the energy and ancillary offset, both in $/MW-day UCAP. For 2028/29 that is 1.15 × 776.14 - 0.75 × 450.45 = $554.72, the exact RTO price in PJM's no-collar simulation ([PJM BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)). That is also where the backstop's $555 limit comes from: PJM told [[Federal Energy Regulatory Commission|FERC]] the auction would have cleared at that level but for the lower temporary cap ([196 FERC ¶ 61,245](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf)).

Fifth, the cap now sits below administrative Net CONE: $337.83 against $344.46 for 2029/30, after a near tie of $325.00 and $325.69 for 2028/29.

The bill follows from the obligation. Each [[Load-Serving Entity|LSE]] pays a [[Locational Reliability Charge]] ([Manual 18 §1.2.1](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf)), with its daily obligation set in [§7.5](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf):

$$
C = q\,s\,F\,Z, \qquad c = \frac{365\,Z\,F}{8760\,h}
$$

C is the daily charge in dollars, q the LSE's [[Peak Load Contribution|Obligation Peak Load]] in MW, s the [[Zonal RPM Scaling Factor|final zonal scaling factor]], F the Forecast Pool Requirement, Z the [[Final Zonal Capacity Price]] in $/MW-day, c the implied cost in $/MWh, and h the customer's [[Load Factor|load factor]]. The second form assumes q times s equals one peak MW.

Worked example. At $325.00 and F of 0.9401, one peak MW costs 325 × 365 × 0.9401 = $111,519 a year. At a 60% load factor that is 5,256 MWh, or $21.22/MWh. At 90% it is 7,884 MWh, or $14.15/MWh. At the 2024/25 price of $28.92 the same 60% customer paid about $1.89/MWh. The December cap barely changes this: 337.83 × 365 × 0.9232 = $113,838, or $21.66/MWh, 2.1% higher. The reality check is the monitor's $19.61/MWh for H1 2026, a period straddling delivery years priced at $269.92 and $329.17 ([Monitoring Analytics Q2 2026](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)). Flat load pays less per MWh for the same peak-based obligation, one reason allocation is so contested.

Three rules shape the clearing. A [[Locational Deliverability Area]] is modeled with its own demand curve when its import capability ([[Capacity Emergency Transfer Limit|CETL]]) is below 1.15 times its import need ([[Capacity Emergency Transfer Objective|CETO]]) ([Manual 18 §2.3.2](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf)). It separates from the RTO price when that import limit binds in clearing, which does not require CETL to fall below CETO. Sellers face mitigation: the whole RTO failed the [[Three Pivotal Supplier Test|three-pivotal-supplier test]] for 2028/29, so existing generation offered at the lesser of its offer cap or submitted offer. And load can opt out through the [[Fixed Resource Requirement]], which committed 10,863.8 MW for 2028/29 ([PJM BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)).

### Seven markets buy reliability seven ways

| Market | Construct | Latest price | ≈ $/MW-day | ≈ $/kW-yr |
|---|---|---|---:|---:|
| PJM | Forward auction, normally 3+ years out; about 18 months for 2027/28, 23 for 2028/29 and 30 for 2029/30 | $325.00/MW-day UCAP, 2028/29 ([PJM](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)) | 325 | 119 |
| MISO | Prompt seasonal auction; bilateral or self-supply allowed | $116.06 to $126.19 day-weighted, 2026-27 ([Enel](https://www.enelnorthamerica.com/insights/blogs/miso-2026-2027-capacity-auction-results)) | 116 to 126 | 42 to 46 |
| NYISO, New York City | Monthly spot with demand curves | $132/kW-yr, 2025/26 ([NYISO MMU 2025](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf)) | 362 | 132 |
| NYISO, other regions | Same | $51/kW-yr, 2025/26 ([NYISO MMU 2025](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf)) | 140 | 51 |
| [[ISO New England\|ISO-NE]] | Last forward auction held February 2024; prompt from June 1, 2028, with the seasonal design still to be filed | $3.58/kW-month, 2027/28 ([ISO-NE EMM 2025](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf)) | 118 | 43 |
| ERCOT | No capacity product; energy and ancillary prices | Gas turbine [[Generator Net Revenue\|net revenue]] $59 to $177/kW-yr, 2025 ([ERCOT IMM 2025](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)) | n/a | 59 to 177 |
| CAISO | Bilateral contracts under local regulators | No public clearing price | n/a | n/a |
| [[Southwest Power Pool\|SPP]] | Load must carry enough generation; no auction | No public clearing price | n/a | n/a |

The conversion is $1/kW-month ≈ $32.88/MW-day. Accreditation bases differ across markets and years, so this table compares orders of magnitude and not like-for-like reliability value.

MISO's headline hides a seasonal shape. The auction clears four products, and the annual figure is a day-weighted average.

$$
\bar{Z} = \frac{\sum_{s} d_{s} Z_{s}}{\sum_{s} d_{s}}
$$

Zₛ is the seasonal price in $/MW-day and dₛ the days in that season. For Zones 1 to 7 in 2026-27: (424.30 × 92 + 33.92 × 91 + 35.97 × 90 + 7.61 × 92) / 365 = $126.19 ([Enel](https://www.enelnorthamerica.com/insights/blogs/miso-2026-2027-capacity-auction-results)). Summer carries 84.7% of the year's dollars, so the $424.30 headline is a three-month number. A downward-sloping demand curve replaced the vertical one in the 2025-26 auction, and marginal [[Direct Loss of Load Accreditation|Direct Loss of Load accreditation]] arrives in 2028 ([MISO IMM 2025](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)).

ISO-NE puts its strongest incentive in the performance rule, under which resources pay each other during a scarcity condition ([Market Rule 1 §III.13.7.2](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_sec_13_14.pdf)).

$$
B = \min\left(1,\ \frac{D + U}{\sum_{r} K_{r}}\right), \qquad V_{r} = \left(A_{r} - K_{r} B\right) W
$$

B is the [[Balancing Ratio|Capacity Balancing Ratio]], D load and U the reserve requirement in MW, K a resource's [[Capacity Supply Obligation]] in MW, A its actual capacity provided, V its payment in dollars and W the payment rate in $/MWh. **W fell to $3,500/MWh on Sept. 1, 2026**, after $9,337/MWh from June 2025 through Aug. 31, 2026 ([Market Rule 1 §III.13.7.2.5](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_sec_13_14.pdf)). The external monitor's description of New England as the most aggressive [[Scarcity Pricing|shortage pricing]] in the country was written under the higher rate ([ISO-NE EMM 2025](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf)).

Worked example, with illustrative inputs. Load is 20,000 MW, reserves 2,300 MW and total obligations 28,000 MW, so B is 0.7964. A unit with a 300 MW obligation that delivers 340 MW for one five-minute interval earns (340 - 238.9) × 5/60 × $3,500 = $29,479. The same unit forced out pays $69,688. At the old rate those figures were $78,642 and $185,906. The 5/60 conversion is our reading, since the rule states none.

ERCOT has a different [[Signal Energy|signal]]. Its monitor calls shortage pricing "the primary mechanism that drives revenue and signals investment decisions" ([ERCOT IMM 2025](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). [[Real-Time Co-Optimization|Real-time co-optimization]] went live on Dec. 5, 2025, retiring the [[Operating Reserve Demand Curve|operating reserve demand curve]] adder in favor of Ancillary Service Demand Curves. The [[System-Wide Offer Cap|offer cap]] is $5,000/MWh for day-ahead offers and $2,000 for real-time offers ([Nodal Protocols §4.4.11, p. 4-78](https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx)). The day-ahead cap and [[Value of Lost Load|VOLL]], which limits prices, both fall to $2,000 for the rest of a year if [[Peaker Net Margin|peaker net margin]] passes three times the legacy $105/kW-yr CONE, or $315/kW-yr. Peaker net margin reached almost $79/kW in 2025, a quarter of that trigger, while the [[Public Utility Commission of Texas|PUCT]]'s current CONE is $140/kW-yr. A gas turbine's net revenue ran from about $59/kW-yr in Houston to $177/kW-yr in West Texas ([ERCOT IMM 2025](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)), so location now does much of the work scarcity used to do.

The rest of the map is lighter. California's [[Resource Adequacy|resource adequacy]] is bilateral: LSEs contract for forecast peak plus a planning reserve margin set by local regulators such as the [[California Public Utilities Commission|CPUC]], and CAISO is not primarily responsible for it ([Analysis Group, Oct. 29, 2025](https://www.pjm.com/-/media/DotCom/committees-groups/task-forces/sacmstf/2025/20251029/20251029-item-02---analysis-group-education-on-caiso-resource-adequacy-construct---presentation.pdf)). [[Extended Day-Ahead Market|EDAM]] and [[Markets+]] are day-ahead overlays, and neither is a [[Capacity Market|capacity market]]. SPP's Western footprint has no resource adequacy requirement in effect until June 1, 2027 ([Utility Dive, Sept. 28, 2026](https://www.utilitydive.com/news/spp-resource-adequacy-western-balancing-area-baa-ferc/831482/)). [[Southeast Energy Exchange Market|SEEM]] is a platform for 15-minute bilateral trades of 4 MW or more over unreserved transmission, launched in November 2022, with a third-party administrator and auditor and no central dispatch ([SEEM](https://southeastenergymarket.com/); [SEEM FAQ](https://southeastenergymarket.com/faq/)).

### The backstop is a contract for differences with a pay-as-bid front end

PJM's [[Reliability Backstop Procurement]] is a one-time purchase of new capacity. RBP resources must never have cleared an RPM auction and must have an expected in-service date by June 1, 2032. Terms run up to 15 years, starting no earlier than 2028/29 and ending no later than 2042/43. Selection is pay-as-bid, with the levelized MW-weighted average of accepted offers limited to $555/MW-day ([196 FERC ¶ 61,245](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf)). The target is a formula, and 6,831 MW is only its first output. PJM's Oct. 22 draft recomputes it ([PJM presentation](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mc/2026/20261022-special/item-01---1-tariff-section-92b-stakeholder-consultation-of-upcoming-205-filing-on-reliability-backstop-procurement---presentation.pdf)), and executed bilateral contracts reduce it ([PJM](https://insidelines.pjm.com/pjm-files-amended-reliability-backstop-proposal/)):

$$
T = L^{*} F^{*} - O - \sum_{i} I_{i}\, a_{i}^{*} - Y
$$

T is the target in MW UCAP, L\* and F\* the latest 2028/29 forecast peak and pool requirement, O the FRR commitment in MW UCAP, Iᵢ the installed MW each resource cleared in the 2028/29 auction, aᵢ\* its latest accreditation factor, and Y qualifying bilateral MW. PJM's slide does not show O. We add it because the published shortfall reconciles only with FRR removed: 156,013 - 10,864 - 138,318 = 6,831, and the [2028/29 workbook](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-planning-period-parameters-for-base-residual-auction.xlsx) lists 145,149 MW as the requirement adjusted for FRR.

RBP resources must offer into RPM at $0 as price-takers, and load pays the difference between the contract and the capacity price ([196 FERC ¶ 61,245](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf)):

$$
N_{y} = 365\,M \left(b - Z_{y}\right)
$$

Nᵧ is the net annual charge in dollars, M the committed MW UCAP, b the accepted offer in $/MW-day and Zᵧ that year's capacity clearing price.

Worked example, assuming the full 6,831 MW at the $555 limit. Gross notional is 6,831 × 555 × 365 = $1.38 billion a year, or $20.8 billion over 15 years. If the base auction clears at $325, load pays $230/MW-day net, about $573 million a year. At the $175 floor it pays $380/MW-day, about $947 million. PJM's original $1.5 million per MW credit rate was described as about 50% of notional, which checks: 555 × 365 × 15 = $3.04 million. [[Northern Virginia Electric Cooperative|NOVEC]] and [[Constellation Energy|Constellation]] objected that the rate treats the gross price as the exposure when load owes only the difference ([196 FERC ¶ 61,245](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf)). The Oct. 29 refiling proposes a lower uniform credit rate ([PJM](https://insidelines.pjm.com/pjm-files-amended-reliability-backstop-proposal/)).

Do not confuse this with the [[Reliability Backstop Auction]] already in PJM's tariff. That older provision, [[PJM Tariff Attachment DD|Attachment DD]] section 16, requires an auction after three consecutive base auctions clear more than one percentage point below the IRM, and PJM counts two so far ([PJM BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)). It has never been used, it requires a filing at FERC before an auction can run, and FERC preliminarily found it may be [[Just and Reasonable Standard|unjust and unreasonable]], opening Docket EL26-108 ([196 FERC ¶ 61,245](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf)).

### Mapping for a PTF and SMF reader

An RTO is roughly [[TEİAŞ]] and [[Energy Exchange Istanbul|EPİAŞ]] in one company. The closest equivalents to the terms in [eptr2](https://github.com/Tideseed/eptr2):

| Turkish term | Closest US item | What differs |
|---|---|---|
| PTF | Day-ahead LMP | PTF is one national price unless zone limits bind ([EPİAŞ method](https://www.epias.com.tr/wp-content/uploads/2025/03/Gun-Oncesi-Elektrik-Piyasasi-PTF-Belirleme-Yontemi.pdf)); the US has thousands of nodes, so a [[Trading Hub\|trading hub]] is the nearer comparison |
| SMF | Real-time LMP | SMF comes from the balancing stack; LMP comes from a five-minute optimization with network limits and reserves |
| GİP | No close twin | CAISO's 15-minute market is nearest in role, but it is centrally cleared; elsewhere virtual bids do the positioning work |
| DGP, YAL and YAT | Real-time dispatch | The US has no separate instruction market: the dispatch run is the [[Real-Time Market\|balancing market]] |
| KGÜP | Day-ahead cleared schedule | A financially binding position; real-time dispatch instructions replace any separate plan |
| EAK | Offered availability | US units state limits in real-time offers, and capacity obligations test them |
| UEVM | Settlement meter data | Same role |
| Imbalance price | Real-time LMP on the deviation | No k or l wedge; see below |
| [[Turkish Capacity Mechanism Regulation\|Kapasite Mekanizması]] | Capacity auction | Turkey uses an administered budget and formula that excludes wind, solar and hydro ([regulation](https://www.mevzuat.gov.tr/MevzuatMetin/yonetmelik/7.5.39153.pdf)); US auctions clear a demand curve with accredited resources |
| Reserve capacity auctions | [[Co-Optimization\|Co-optimized]] reserves | US reserve prices flow into LMP; Turkish ones never enter PTF or SMF |

The cleanest contrast is imbalance. Turkey charges a wedge, and [[Two-Settlement System|two-settlement]] does not ([RG 31027](https://www.resmigazete.gov.tr/eskiler/2020/02/20200202-1.htm); [Decision 14030](https://www.resmigazete.gov.tr/eskiler/2025/12/20251229-19.pdf)):

$$
p^{-} = \max\left(\pi, \sigma\right)\left(1 + k\right), \qquad p^{+} = \min\left(\pi, \sigma\right)\left(1 - l\right)
$$

π is PTF and σ is SMF in TL/MWh, with k and l of 0.06 and 0.03 in a deficit hour for 2026. With PTF at 3,000 and SMF at 3,500, a short party pays 3,710 TL/MWh and a long party receives 2,910 TL/MWh. Under two-settlement both sides of the same deviation would see one price, 3,500 in this example, so the US penalty for a bad position is mostly the price itself. The closer match to KÜPST is a separate charge such as SPP's Uninstructed Resource [[Uplift Deviation Rate|Deviation charge]], which bills the MW beyond an operating tolerance at the absolute real-time LMP ([SPP Settlements Calculation Guide §2.7.40](https://www.spp.org/Documents/78119/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.3a.zip)).

## Who Matters

### Load pays, and the fight is over how to divide the bill

The money flows the same way everywhere. Retail customers fund [[Load-Serving Entity|LSEs]], LSEs pay the [[Regional Transmission Organization|RTO]] for energy, capacity, [[Uplift|uplift]] and transmission, and the RTO pays generators, transmission owners and holders of [[Transmission Congestion|congestion]] rights. [[PJM Interconnection|PJM]]'s total wholesale cost was $67 billion in 2025, up 54% from $43.5 billion, with energy 60%, transmission 22% and capacity about 16%, up from 6.5% in 2024 ([Utility Dive, Mar. 13, 2026](https://www.utilitydive.com/news/pjm-capacity-energy-market-reliability-monitoring-analytics/814647/)). In H1 2026 the per-MWh figures were energy $72.68, transmission $19.88 and capacity $19.61 within the $114.50 total. The monitor attributes $11.11/MWh to [[Computational Load|data center load]] in the [[Capacity Market|capacity market]] alone ([Monitoring Analytics Q2 2026](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)), which is 57% of that capacity line. In New York, wholesale supply costs passed to residential customers rose 1.4 cents to 10.2 cents per kWh in 2025, within an average residential rate of 26.4 cents ([NYISO MMU 2025](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf)).

| Player | Wants | Leverage and 2026 evidence |
|---|---|---|
| RTOs and their boards | Reliability and institutional survival | PJM's Board filed its backstop despite 30% stakeholder support, against 75% for a [[Data Center Coalition]] and Electric Distributor plan ([196 FERC ¶ 61,245](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf)) |
| [[Federal Energy Regulatory Commission\|FERC]] | [[Just and Reasonable Standard\|Just and reasonable]] rates inside its jurisdiction | [[Laura Swett\|Chairman Swett]], [[David Rosner\|Rosner]], See, Chang and [[David LaCerte\|LaCerte]]; [[Electric Reliability Council of Texas\|ERCOT]] sits outside the June [[Large Load Show-Cause Orders\|show-cause orders]] ([Utility Dive](https://www.utilitydive.com/news/ferc-doe-data-center-interconnection/823360/)) |
| [[US Department of Energy\|DOE]] and the White House | Speed and visible ratepayer protection | Emergency orders; the "build, bring, or buy" pledge with 282 signatories and 23 governors ([196 FERC ¶ 61,245](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf)); a rare Oct. 7 statement of position at FERC ([Utility Dive](https://www.utilitydive.com/news/doe-pjm-ferc-ratepayer-protection-large-load-data-center/832479/)) |
| Governors and state regulators | Lower bills and a formal role | All 13 PJM governors signed the January 2026 [[Statement of Principles Regarding PJM\|Statement of Principles]] ([196 FERC ¶ 61,245](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf)); Abbott halted [[Batch Zero]] by letter ([Utility Dive](https://www.utilitydive.com/news/texas-hits-pause-data-center-interconnections/827046/)) |
| Market monitors | Competitive outcomes | PJM's monitor wants data centers out of the base auction and served by bilateral contracts or their own supply ([Monitoring Analytics Q2 2026](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)) |
| Independent power producers | Higher prices for longer | [[Jefferies]] called FERC's [[Interim Resource Adequacy Service\|IRAS]] rejection positive for them ([Utility Dive](https://www.utilitydive.com/news/ferc-pjm-large-load-interconnection-iras-byonc/832716/)); EPSA cites "tens of gigawatts" of projects held back by permitting ([Utility Dive](https://www.utilitydive.com/news/pjm-capacity-auction-price-cap-reserve-shortfall/825282/)) |
| Utilities | [[Rate Base\|Rate base]], including generation | EEI says "the status quo benefits generation owners" ([Utility Dive](https://www.utilitydive.com/news/pjm-capacity-auction-price-cap-reserve-shortfall/825282/)); [[American Electric Power\|AEP]] reports 84 GW of contracted load through 2031, up from 69 GW a quarter earlier ([Utility Dive](https://www.utilitydive.com/news/aep-transmission-data-center-earnings/873189/)); [[NextEra Energy\|NextEra]] and [[Dominion Energy\|Dominion]] announced an all-stock merger on May 18 ([Utility Dive](https://www.utilitydive.com/news/nextera-dominion-merger-would-create-worlds-largest-regulated-electric-ut/820457/)) |
| Data centers | [[Speed to Power\|Speed to power]] | PJM's survey drew 47 [[Large Load\|large load]] projects averaging 850 MW against 397 supply projects totaling about 136 GW ([196 FERC ¶ 61,245](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf)); about 2 GW runs off-grid and 90 GW is planned behind the meter ([Energy Institute at Haas](https://energyathaas.wordpress.com/2026/10/05/buying-time-burning-gas/)) |
| Transmission owners | [[Authorized Return on Equity\|Return on equity]] and an exit option | Swett says some PJM owners are "openly discussing leaving the RTO altogether" ([Utility Dive](https://www.utilitydive.com/news/ferc-pjm-governance-reforms-data-centers-capacity-market/826140/)) |
| [[Bonneville Power Administration\|BPA]] | Liquidity and governance it can live with | Supplies about a third of Northwest power from 22.5 GW of federal hydro, with about 15,000 circuit miles ([Utility Dive](https://www.utilitydive.com/news/bpa-bonneville-markets-plus-caiso-edam-kavulla/829789/)) |

### Who sets the rules differs by region

| Region | Rule path | What to know |
|---|---|---|
| PJM | Member votes, Board, FERC | Two-thirds [[Sector-Weighted Voting\|sector-weighted vote]]; states hold no [[Section 205 Filing Right\|filing rights]] ([Utility Dive](https://www.utilitydive.com/news/ferc-pjm-governance-reforms-data-centers-capacity-market/826140/)) |
| [[Midcontinent Independent System Operator\|MISO]] | Stakeholders with the [[Organization of MISO States]], FERC | LSEs can self-supply, so state regulators and resource plans carry much of the weight ([Utility Dive](https://www.utilitydive.com/news/oms-miso-survey-resource-outlook-generation/821973/)) |
| ERCOT | Legislature, [[Public Utility Commission of Texas\|PUCT]], governor | Outside FERC; [[Texas Senate Bill 6\|SB 6]] legislated a [[Large Load Demand Management Service]] directly ([ERCOT IMM 2025](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)) |
| [[California Independent System Operator\|CAISO]] and the West | CAISO Board and WEM Governing Body today, [[Regional Organization for Western Energy\|ROWE]] later | ROWE incorporated in January 2026 and is expected to take over by about 2028 ([Utility Dive](https://www.utilitydive.com/news/western-energy-market-electricity-rowe-caiso-california/811589/)) |
| [[Southwest Power Pool\|SPP]] | Members, state commissions, FERC | A not-for-profit RTO with a five-stage entry process; [[Markets+]] has separate interim governance ([SPP](https://www.spp.org/western-services/rto-expansion/)) |
| NYISO | State law, [[Public Utility Commission\|PSC]], FERC | The state's 2040 zero-emission mandate drives supply, and NYISO's role in [[Large Load Interconnection\|large load interconnection]] is "largely informational" ([NYISO MMU 2025](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf)) |
| [[ISO New England\|ISO-NE]] | [[New England Power Pool\|NEPOOL]] vote, then FERC | [[Independent System Operator\|ISO]] proposals go to stakeholder votes before filing ([ISO-NE](https://www.iso-ne.com/committees/key-projects/capacity-auction-reforms-key-project)) |
| Southeast | Each utility and state commission, FERC for transmission | [[Duke Energy Carolinas]] filed its own [[Large Load Tariff\|large load tariff]], and the June orders do not reach it ([Utility Dive](https://www.utilitydive.com/news/ferc-duke-energy-large-load-tariff-nitsa/832847/)) |

Governance power tracks who bears the political cost of the bill. PJM's governors, Texas's governor and DOE all intervened directly in 2026, so independent market rules now hold only as far as elected officials tolerate the outcome.

## Where the Money Is

| Pool | Latest figure | Who collects |
|---|---|---|
| [[PJM Interconnection\|PJM]] capacity | $16.4 billion cleared value for 2028/29, same as 2027/28 ([PJM BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)) | Existing generators, [[Demand Response\|demand response]], few new entrants |
| PJM all billings | $59.71 billion in H1 2026, up 66.4% ([Monitoring Analytics Q2 2026](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)) | All sellers |
| PJM [[Transmission Congestion\|congestion]] | $3.54 billion in H1 2026, up 179.9% ([Monitoring Analytics Q2 2026](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)) | FTR and ARR holders |
| PJM [[Uplift\|uplift]] | $1.13 billion of credits in H1 2026, up 99% ([Monitoring Analytics Q2 2026](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)) | Units dispatched out of merit |
| [[Midcontinent Independent System Operator\|MISO]] congestion | $2.2 billion real-time in 2025, up about 23% ([MISO IMM 2025](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)) | FTR holders |
| [[Electric Reliability Council of Texas\|ERCOT]] location spread | $177/kW-yr West against $59/kW-yr Houston for a gas turbine in 2025 ([ERCOT IMM 2025](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)) | West Texas generation and storage |
| New York City capacity | $132/kW-yr for 2025/26 ([NYISO MMU 2025](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf)) | Downstate generators |
| [[Reliability Backstop Procurement\|PJM backstop]] | Up to about $1.38 billion a year gross at the limit (our arithmetic above) | New supply on 15-year terms |
| Transmission plans | MISO MTEP 26 $14.74 billion ([RTO Insider summary](https://www.rtoinsider.com/147660-large-load-related-projects-force-behind-15b-mtep-26/)); [[Southwest Power Pool\|SPP]] 2026 plan $23.7 billion ([RTO Insider summary](https://www.rtoinsider.com/148559-spp-stakeholders-approve-23b-itp-2026/)) | Transmission owners |

Existing generators hold the best position in PJM. The floor protects them if [[Computational Load|data center load]] fails to appear, and a shortfall holds them at the cap if it does. PJM values the collar at $13.3 billion for 2028/29 alone, which is what those sellers gave up and what load kept ([PJM BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)). Each failed reform extends that position, which helps explain why so many parties distrust a stakeholder process in which generators hold sector votes.

New entrants have the opposite problem. Only 524.7 MW of new generation and uprates cleared for 2028/29 ([PJM BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)), and Aurora says new generation needs "significantly more" than $325 ([Utility Dive](https://www.utilitydive.com/news/pjm-capacity-auction-price-cap-reserve-shortfall/825282/)). The money for them is in contract length, which is why the backstop and bilateral matching matter more than one more auction at the cap. PJM's [[Expedited Interconnection Track]] has accepted three projects totaling more than 2,100 MW [[Installed Capacity Rating|nameplate]], two of them batteries, due in mid-2029 ([PJM](https://insidelines.pjm.com/pjm-accepts-first-expedited-interconnection-track-projects/)).

Wires are the quieter winner: transmission spending does not depend on whether a [[Capacity Market|capacity auction]] clears. New York's spending alone is largely responsible for a $6/MWh rise in average transmission charges since 2021, while the external monitor reports rates elsewhere remain well below New England's ([ISO-NE EMM 2025](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf)).

In ERCOT, storage is the changing line. Installed batteries passed 17,000 MW and 31,500 MWh at the end of 2025, up almost 80%, and they earned more from arbitrage and less from [[Ancillary Service|ancillary services]], while summer price spikes came 40% less often ([ERCOT IMM 2025](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). Each new battery competes away part of the scarcity rent that justified the last one.

In the West the sums are still small. [[Extended Day-Ahead Market|EDAM]]'s first two months produced $11.38 million of gross benefits across the market ([Utility Dive](https://www.utilitydive.com/news/caiso-load-balancing-edam-cpuc-staff-powerex/828142/)), and [[Portland General Electric|PGE]] projects about $14 million a year for its customers once the market is fully built out ([PGE release](https://finviz.com/news/397927/pge-launches-day-ahead-energy-market-operations-unlocking-new-savings-for-customers)).

## State of Play

Figures are dated in the text. This guide was checked on Nov. 1, 2026. The web search budget ran out early, so late-October items come from direct reads of primary documents and first-party pages, and recent items a search would have found may be missing. [[RTO Insider]] items are paywalled, so only their public summaries were used, and they are labelled. The sites ferc.gov, ercot.com and puc.texas.gov refused requests, and nyiso.com and caiso.com did not resolve, so those institutions are covered through orders hosted elsewhere, market monitors and trade press.

### PJM is capped, short and out of sequence

| [[Delivery Year\|Delivery year]] | Clearing price, $/MW-day [[Unforced Capacity\|UCAP]] | Cleared value | Shortfall to requirement |
|---|---:|---:|---:|
| 2024/25 | 28.92 | $2.2 billion | n/a |
| 2025/26 | 269.92 | $14.7 billion | not significant, per [[Federal Energy Regulatory Commission\|FERC]] |
| 2026/27 | 329.17 at cap | $16.1 billion | 208.7 MW |
| 2027/28 | 333.44 at cap | $16.4 billion | 6,516.6 MW |
| 2028/29 | 325.00 at cap | $16.4 billion | 6,831.3 MW |
| 2029/30 | cap 337.83, floor 181.91 | results Dec. 22 | to be seen |

Sources: [PJM BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf); [Monitoring Analytics Q2 2026](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf); [PJM parameters report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction-report.pdf); [196 FERC ¶ 61,245](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf).

The July 14 auction cleared 138,317.8 MW in [[Reliability Pricing Model|RPM]] plus 10,863.8 MW through [[Fixed Resource Requirement|FRR]], for 149,181.6 MW against 156,013 MW. No [[Locational Deliverability Area|LDA]] separated, because the whole [[Regional Transmission Organization|RTO]] was short. [[PJM Interconnection|PJM]]'s simulated no-collar prices have climbed from $388.57 to $529.80 to $554.72 over three auctions ([PJM BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)). FERC extended the collar on April 28, 2026 through 2029/30 ([PJM](https://insidelines.pjm.com/ferc-approves-capacity-auction-price-collar-to-next-two-capacity-auctions/)).

The regulatory sequence since then:

- Sept. 29: FERC accepted the backstop, suspended it to Feb. 28, 2027 subject to refund, and set paper hearings on cost allocation, transmission owner exit rules and [[Load-Serving Entity|LSE]] collateral ([196 FERC ¶ 61,245](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf)). [[Laura Swett|Swett]] said the late filing left no time "to rehabilitate the mess we received" ([Utility Dive](https://www.utilitydive.com/news/pjm-delays-backstop-procurement-ferc-data-center/831751/)), and [[David LaCerte|LaCerte]] called it a "half-baked cake."
- Oct. 9: FERC accepted the [[Large Load]] definition and Registry, effective Oct. 12, and rejected the rest: the [[Interim Resource Adequacy Service]], [[Bring Your Own New Capacity]] rules, the new-capacity designation, and the exclusion of new large loads from the demand curve from 2029/30. It found aspects "appear to present an impermissible intrusion on retail rate [[Frequency Regulation|regulation]]" ([197 FERC ¶ 61,019](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9207/20261009-er26-3515-000.pdf)).
- Oct. 29: PJM announced an amended proposal, and filed it on Nov. 9 as ER27-454 ([PJM answer, p. 1](https://www.pjm.com/-/media/DotCom/documents/ferc/filings/2026/20261222-er27-454-000.pdf)). FERC had tied holding the briefing in [[Abeyance|abeyance]] to a new filing within 30 days of Sept. 29 ([196 FERC ¶ 61,245](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf)), so the filing came after that window. Bids run March 1 to 28, 2027, the final target comes April 28 and results post May 10. Cost allocation now rests on [[Firm Load Adjustment|firm large load]] growth from the actual summer 2026 peak to the 2028/29 forecast, assigned by zone. The municipal and cooperative opt-out is gone, and exiting LSEs stay liable ([PJM](https://insidelines.pjm.com/pjm-files-amended-reliability-backstop-proposal/)).

The sequence has reversed. The original plan had backstop results before the 2029/30 auction ([Utility Dive](https://www.utilitydive.com/news/pjm-delays-backstop-procurement-ferc-data-center/831751/)). Now December's auction cannot see backstop supply, and backstop results land two days before the 2030/31 window opens on May 12, 2027 ([PJM auction schedule](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.xlsx)).

December's demand curve is also now less adjustable than PJM planned. PJM's August parameters said revised curves would be posted 30 days before the auction if FERC approved ER26-3515 ([PJM parameters report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction-report.pdf)). FERC rejected that element. Maryland's [[Consumer Advocate|consumer advocate]] had asked PJM to keep the parameters open to adjustment, calling the forecast possibly "materially inaccurate and overstated" and citing [[Exelon]]'s cut in "high probability" projects from 18 GW to 11 GW ([Maryland OPC letter](https://www.pjm.com/-/media/DotCom/about-pjm/who-we-are/public-disclosures/2026/20260828-md-office-of-peoples-counsel-letter-re-base-residual-auction-for-20292030.pdf)). PJM declined to make further forecast adjustments, saying the collar means a change would not affect bills ([Mills letter](https://www.pjm.com/-/media/DotCom/about-pjm/who-we-are/public-disclosures/2026/20260901-pjm-president-ceo-response-to-md-office-of-peoples-counsel-letter-regarding-base-residual-auction-2029-2030.pdf)). The workbook was last revised on Oct. 26 for final FRR obligations and for Virginia rejoining [[Regional Greenhouse Gas Initiative|RGGI]], which changed the DOM values ([2029/30 workbook](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction.xlsx)).

Our base case for December is **a third shortfall at the cap, and a larger one**. Take the fleet offered for 2028/29, 139,594.6 MW in RPM plus 10,863.8 MW of FRR, and re-rate it from the 0.7834 pool factor to 0.7668. It falls to about 147,270 MW UCAP, **roughly 11,400 MW short** of 158,712 MW before any new entry, retirements or changes in unoffered capacity. This is first-order arithmetic: class ratings move unevenly, so the true figure will differ. It does show why PJM expects the cap to bind. A third miss would meet the old tariff trigger as written, with the caveats in the backstop section above.

Operating stress has spread beyond peak season. [[US Department of Energy|DOE]] let PJM direct large loads onto backup generation on May 18, with more than 40 GW on [[Planned Outage|planned outage]] ([Utility Dive](https://www.utilitydive.com/news/pjm-doe-emergency-order-curtail-data-centers/820571/)), and the same authority recurred Sept. 2 to 8 ([PJM](https://insidelines.pjm.com/pjm-reviews-september-hot-weather-operations/)). On Oct. 13 and 14 PJM issued Maximum Generation Alerts and called [[Pre-Emergency Load Management Reduction|Pre-Emergency Load Management]] ([PJM](https://insidelines.pjm.com/operations-update-extends-maximum-generation-alert-calls-on-demand-response/)). PJM's [[Christopher Pilong|Chris Pilong]] told FERC: "It really is like a rising sea level. It is every hour of the day" ([PJM](https://insidelines.pjm.com/pjm-ferc-focus-on-large-load-challenges-at-tech-conference/)). A [[Pennsylvania Public Utility Commission|Pennsylvania PUC]] study puts 2030 [[Loss of Load Expectation|loss of load expectation]] at 0.59 in the reference case against the 0.1 criterion ([Utility Dive](https://www.utilitydive.com/news/pjms-reliability-could-start-failing-by-2030-if-data-center-growth-continu/830405/)).

On governance, FERC opened a dispute resolution process on Aug. 10. PJM's Aug. 21 filing offered wider PJM [[Section 205 Filing Right|filing rights]], advisory rather than binding stakeholder votes, nine-year Board terms, conditional [[Federal Power Act Section 205|Section 205]] access for the [[Organization of PJM States]], and state representatives on the Nominating Committee, with mediation from Sept. 1 ([PJM](https://insidelines.pjm.com/pjm-proposes-governance-reforms/)). Regulators were still pressing for a bigger state role in late October ([RTO Insider summary](https://www.rtoinsider.com/150129-regulators-amplify-call-greater-state-involvement-pjm-policy/)). We found no FERC order resolving it.

### MISO has more supply and lower prices, with an accreditation asterisk

Results released April 28, 2026 put 2026-27 summer at $424.30 in the North and Central zones, $412.10 in Louisiana and Texas, and $384.10 in Arkansas and Mississippi. Annual averages fell to between $116 and $126/MW-day from $212 to $217, with offered [[Net Summer Capacity|summer capacity]] up 3.4% to 141 GW and 5.6 GW of new accredited capacity ([Utility Dive](https://www.utilitydive.com/news/miso-capacity-auction-nerc/818797/)). The June [[Organization of MISO States|OMS]]-[[Midcontinent Independent System Operator|MISO]] survey projects 15 GW a year of accredited summer additions over five years, including 4 GW a year through [[Expedited Resource Addition Study|ERAS]], against [[Load Growth|load growth]] of 5.1% a year ([Utility Dive](https://www.utilitydive.com/news/oms-miso-survey-resource-outlook-generation/821973/)).

The monitor says clearing prices were "inefficiently low" because existing solar is accredited near 70% on 2 pm to 5 pm output while risk has moved to the evening. Accrediting on evening hours would have raised prices by roughly 50%. It also criticized the August 2025 resettlement of the prior auction as "harmful to the integrity of the competitive markets" ([MISO IMM 2025](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)). MISO asked FERC on Oct. 2 to approve a 120-day [[Large Load Addition Resource Study]] for loads above 200 MW paired with same-zone generation, with a decision requested by Dec. 2 ([Utility Dive](https://www.utilitydive.com/news/miso-large-load-generation-study-lars-ferc/832114/)). FERC called a separate zero-injection plan incomplete ([RTO Insider summary, Oct. 13](https://www.rtoinsider.com/147967-ferc-miso-zero-inject-gen-plan-large-loads-incomplete/)). MISO and [[Southwest Power Pool|SPP]] finished another two-year study with no interregional project ([RTO Insider summary, Oct. 29](https://www.rtoinsider.com/150040-miso-spp-fail-again-find-interregional-projects/)).

### ERCOT has a frozen queue and a new price formation regime

[[Peak Demand|Peak load]] reached 91,247 MW in July 2026 by the monitor's count ([ERCOT IMM July report](https://www.potomaceconomics.com/wp-content/uploads/2026/08/2026-07_Nodal_Monthly_Report.pdf)), and [[Energy Information Administration|EIA]]'s series shows 91.1 GW on July 22 ([EIA](https://www.eia.gov/todayinenergy/detail.php?id=68305)). In 2025 solar reached 13.9% of generation, out-of-market [[Reliability Unit Commitment]] rose 176% to 5,129 resource-hours with about 77% for [[Transmission Congestion|congestion]], and the monitor said [[Electric Reliability Council of Texas|ERCOT]]'s ancillary procurement runs more than double a reasonable standard ([ERCOT IMM 2025](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)).

The large load story moved fast:

| Date, 2026 | Event | GW |
|---|---|---:|
| June 18 | [[Public Utility Commission of Texas\|PUCT]] approves [[Batch Zero]] for loads of 75 MW or more ([Utility Dive](https://www.utilitydive.com/news/texas-facing-438-gw-queue-approves-initial-large-load-interconnection-pro/823367/)) | 438 tracked |
| Aug. 3 | Abbott calls for an audit of the queue; ERCOT delays Batch Zero ([Utility Dive](https://www.utilitydive.com/news/texas-hits-pause-data-center-interconnections/827046/)) | about 474 |
| Sept. 14 | ERCOT classifies 362 requests, with 204 projects eligible as base load ([RTO Insider summary](https://www.rtoinsider.com/143214-ercot-completes-batch-zero-condition-classification/)) | 191.8, of which 66.4 |
| Sept. 18 | PUCT adopts standards, dropping a $50,000/MW fee for a flat $100,000 study fee ([Utility Dive](https://www.utilitydive.com/news/texas-puc-adopts-data-center-interconnection-rules/830899/)) | n/a |
| Sept. 23 | Abbott tightens what RTO Insider calls a de facto moratorium ([RTO Insider summary](https://www.rtoinsider.com/146155-abbott-puts-halt-more-approvals-large-loads/)) | n/a |
| Dec. 10 | ERCOT's target to finish audits ([Utility Dive](https://www.utilitydive.com/news/ercot-texas-puc-data-center-audit/828472/)) | pending |

### The West has two day-ahead markets and one swing buyer

[[Extended Day-Ahead Market|EDAM]]'s roster is [[PacifiCorp]] since May 1 and [[Portland General Electric|PGE]] since Oct. 1, with [[Los Angeles Department of Water and Power|LADWP]], [[Balancing Authority of Northern California|BANC]], [[Turlock Irrigation District]] and PNM due in 2027, [[Idaho Power]] leaning in, and [[NV Energy]] in fall 2028 ([Utility Dive](https://www.utilitydive.com/news/nevada-puc-nv-energy-caiso-edam-day-ahead-market/816690/)). PacifiCorp says it is working, with many kinks resolved ([RTO Insider summary, Oct. 22](https://www.rtoinsider.com/148953-edam-market-is-working-pacificorp-pge/)). May day-ahead prices averaged $8.62/MWh in PacifiCorp East, negative in 17% of hours, against $18.97 in PacifiCorp West ([Utility Dive op-ed](https://www.utilitydive.com/news/caiso-edam-day-ahead-pacificorp-analysis/823240/)). EIA says [[California Independent System Operator|CAISO]] prices hit historic lows in 2026 and forecasts a 19% rise to $30/MWh in 2027 ([EIA STEO, Oct. 6](https://www.eia.gov/outlooks/steo/report/elec_coal_renew.php)). [[Regional Organization for Western Energy|ROWE]] has a seated board and chair and is moving on a CEO ([RTO Insider summary, Oct. 23](https://www.rtoinsider.com/149235-rowe-elects-board-chair-moves-very-rapidly/)).

[[Markets+]] is in Phase Two with an October 2027 go-live; funders listed as of Oct. 27, 2025 are [[Arizona Public Service|APS]], [[Bonneville Power Administration|BPA]], Chelan PUD, Grant PUD, [[Powerex]], [[Puget Sound Energy]], [[Salt River Project|SRP]], Tacoma Power, [[Tri-State Generation and Transmission Association|Tri-State]], Tucson Electric and [[Xcel Energy|Xcel]]'s PSCo ([SPP](https://www.spp.org/western-services/marketsplus/)). BPA chose Markets+ in 2025, but Administrator [[Travis Kavulla]] wrote on Sept. 3 that he was reviewing the choice ([Utility Dive](https://www.utilitydive.com/news/bpa-bonneville-markets-plus-caiso-edam-kavulla/829789/)). A draft is due in early December and a final record of decision in February 2027 ([RTO Insider summary, Oct. 30](https://www.rtoinsider.com/150279-bpa-to-issue-draft-day-ahead-market-decision-in-early-december/)). On Nov. 1 RTO Insider reported Kavulla saying BPA is not as long on capacity as many expect ([RTO Insider summary](https://www.rtoinsider.com/150303-bpa-reveals-ra-position-not-as-long-as-might-assume/)).

### SPP is the first RTO across two interconnections, with teething problems

On April 1, 2026 SPP extended its service territory into the [[Western Interconnection]], adding load and resources in seven states ([SPP](https://www.spp.org/western-services/rto-expansion/)). It is the wind-heavy market: 2025 energy was 36.7% wind, more than four times wind's 8.4% share of accredited capacity ([SPP Fast Facts](https://www.spp.org/about-us/fast-facts/)). It peaked at 58.0 GW on July 27, 2026 ([EIA](https://www.eia.gov/todayinenergy/detail.php?id=68305)).

The West [[Balancing Authority|balancing area]] had three energy emergency alerts between April and August. Of 9.2 GW [[Installed Capacity Rating|nameplate]], 4.7 GW was made available against about 6.5 GW expected, and SPP's Sept. 4 stop-gap penalty proposal drew opposition from its own [[Independent Market Monitor|market monitor]], [[Western Area Power Administration|WAPA]], Basin and [[Guzman Energy|Guzman]] ([Utility Dive](https://www.utilitydive.com/news/spp-resource-adequacy-western-balancing-area-baa-ferc/831482/)). An Oct. 28 monitoring report concluded the problems extend beyond a capacity shortage ([RTO Insider summary](https://www.rtoinsider.com/150020-report-examines-spp-energy-alerts-in-western-baa/)). FERC approved SPP's non-firm [[Conditional High Impact Large Load Service|CHILLS]] service for large loads on June 5 ([Utility Dive](https://www.utilitydive.com/news/ferc-spp-chills-large-load-transmission-service/822211/)).

### NYISO faces policy retirements, a slow clean build and a warning

Prices in 2025 ran from $54.40/MWh in the West Zone to $81 on Long Island, up 66 to 79%. RGGI allowances averaged nearly $23/ton, more than $10/MWh for a typical [[Combined-Cycle Gas Turbine|combined cycle]]. State policy has retired 3.7 GW of conventional generation, 1.2 GW more filed notices but was retained for reliability, and more than 12 GW of large load sat in the queue in March 2026 against about 500 MW energized in a decade ([NYISO MMU 2025](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf)). The draft 2026 Reliability Needs Assessment says "immediate action" is needed ([RTO Insider summary, Oct. 5](https://www.rtoinsider.com/147318-nyiso-aging-generation-no-longer-a-future-concern/)), and the monitor says its assumptions are increasingly conservative ([RTO Insider summary, Oct. 18](https://www.rtoinsider.com/148689-nyiso-monitor-spar-over-rna-assumptions-final-draft-advances/)). Champlain Hudson began [[Commercial Operation Date|commercial operation]] in 2026 but had not yet shown full capability ([RTO Insider summary, Aug. 12](https://www.rtoinsider.com/138548-nyiso-chpe-yet-to-demonstrate-full-capability/)).

### ISO-NE is moving from forward to prompt

FERC accepted the first capacity reform, [[ISO-NE Capacity Auction Reforms|CAR-PD]], on March 30, 2026 in ER26-925. The second, CAR-SA, covers seasonal design and accreditation and is expected at FERC in Q4 2026 ([ISO-NE](https://www.iso-ne.com/committees/key-projects/capacity-auction-reforms-key-project)). [[ISO New England|ISO-NE]] extended its proposed transition from two years to three in late October, ahead of November votes ([RTO Insider summary, Oct. 29](https://www.rtoinsider.com/150033-iso-ne-updates-car-sa-proposal/)). The [[Prompt Capacity Auction|prompt auction]] would buy capacity about a month ahead and be open only to existing resources ([Utility Dive, Jan. 5](https://www.utilitydive.com/news/iso-ne-proposes-capacity-market-overhaul-with-shift-to-prompt-auction/808712/)).

Real-time prices averaged $39.43/MWh in September 2026, up 16.3%, with gas at $1.75/[[Million British Thermal Units|MMBtu]] ([ISO Newswire](https://isonewswire.com/2026/10/30/monthly-wholesale-electricity-prices-and-demand-in-new-england-september-2026/)). Regional wind capacity rose 47% in 2026 to 2.5 GW ([EIA](https://www.eia.gov/todayinenergy/detail.php?id=68304)). ISO-NE cut its non-performance factor from 115% to 110%, lowering reserve requirements ([RTO Insider summary, Oct. 20](https://www.rtoinsider.com/149076-iso-ne-further-reduction-non-performance-factor/)).

### The Southeast has little market news and plenty of planning news

[[Southeast Energy Exchange Market|SEEM]]'s site describes about 23 entities in parts of 12 states with more than 180,000 MW of summer capacity, on an undated page with a 2022 footer ([SEEM](https://southeastenergymarket.com/)). FERC accepted a settlement on Jan. 5, 2026 under which SEEM posts average hourly price data ([SEEM newsroom](https://southeastenergymarket.com/news/)). The news is at utility level. FERC approved [[Duke Energy Carolinas]]' measures for loads of 100 MW or more on Oct. 9 by a 4-1 vote, with Chang dissenting ([Utility Dive](https://www.utilitydive.com/news/ferc-duke-energy-large-load-tariff-nitsa/832847/)). [[Duke Energy|Duke]] is now preparing a South Carolina tariff in a reversal ([RTO Insider summary, Oct. 29](https://www.rtoinsider.com/150058-in-reversal-duke-energy-seek-large-load-tariff-south-carolina/)).

### The federal layer has orders, courts and a permitting bill

FERC issued [[Large Load Show-Cause Orders|show-cause orders]] to CAISO, ISO-NE, MISO, NYISO, PJM and SPP on June 18, covering study processes, cost shifts, [[Load Flexibility|flexible load]] service and [[Co-Location|co-located generation]] ([Utility Dive](https://www.utilitydive.com/news/ferc-doe-data-center-interconnection/823360/)). SPP says it is 90% compliant ([RTO Insider summary, Oct. 25](https://www.rtoinsider.com/149647-spp-confident-compliance-with-ferc-show-cause/)). [[North American Electric Reliability Corporation|NERC]]'s board sent five [[Computational Load|computational load standards]] to FERC ([RTO Insider summary, Oct. 26](https://www.rtoinsider.com/149724-nerc-trustees-approve-large-loads-standards/)).

The [[US Court of Appeals for the D.C. Circuit|D.C. Circuit]]'s Sept. 11 ruling found no "emergency" within [[Federal Power Act Section 202(c)|Section 202(c)]] for the first [[J.H. Campbell Emergency Orders|Campbell order]]. [[Consumers Energy]] reports a net cost of $259 million through June 30 after $239 million of MISO revenues ([Utility Dive](https://www.utilitydive.com/news/appeals-court-vacates-doe-emergency-order-michigan-power-plant/830189/)). The ruling reached only the order of May 23, 2025, and DOE's sixth order runs to Nov. 14, 2026 ([Michigan AG](https://www.michigan.gov/ag/news/press-releases/2026/09/11/federal-appeals-court-vacates-first-doe-order-forcing-operation-of-jh-campbell-coal-plant)). FERC has twice rejected [[TransAlta]]'s bids to recover [[Centralia Emergency Orders|Centralia]] costs ([Utility Dive](https://www.utilitydive.com/news/ferc-transalta-202c-cost-recovery-centralia/832001/); [RTO Insider summary](https://www.rtoinsider.com/149074-ferc-rejects-centralia-cost-recovery-but-holds-door-open/)).

EIA expects wholesale power to average $52/MWh across 11 hubs in 2026, up 11%, then $49 in 2027, with PJM up 41% and [[Mid-Columbia]] down 23% ([EIA STEO, Oct. 6](https://www.eia.gov/outlooks/steo/report/elec_coal_renew.php)). National generation queues held more than 2,060 GW at end-2025, down 10%, with gas up 86% to 253 GW ([LBNL](https://emp.lbl.gov/queues)). The [[Bipartisan American Affordability and Jobs Act|BAAJA]] permitting bill became Public Law 119-155 on Dec. 3, 2026 ([National Archives](https://www.archives.gov/federal-register/laws/current.html)). FERC must issue a rule by June 1, 2027 that requires regional and joint [[Interregional Transmission Planning|interregional planning]], with costs going to customers that benefit ([enrolled text, § 2103](https://www.govinfo.gov/content/pkg/BILLS-119hr2347enr/html/BILLS-119hr2347enr.htm)).

### What we could not confirm, and where sources disagree

We could not confirm: whether FERC has acted on [[RTO Governance|PJM governance]]; whether DOE sought rehearing or [[US Supreme Court|Supreme Court]] review of the [[J.H. Campbell Section 202(c) Ruling|Campbell ruling]]; FERC's requested action date on the amended backstop; the exact show-cause response date beyond Utility Dive's "next month" (the June orders allowed 60 days or an extension of up to 90 days added to the first 45, and some regions may differ); 2027-28 MISO auction dates; NERC's assessment dates; FERC's late-2026 meeting dates; SEEM volumes since 2022; and summer 2026 New York City capacity prices. California's statutory basis for Pathways was not verified, so it is left out here. No 2025-26 energy mix in citable form was found for CAISO or MISO.

Where sources disagree, we use the primary table. The 2027/28 shortfall is 6,623 MW in FERC's order and 6,516 MW in PJM's later report and the monitor ([196 FERC ¶ 61,245](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf); [PJM BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)). PJM's report gives 2027/28 cleared capacity as both 134,478.1 MW and 134,584.6 MW. The 2029/30 parameters report gives the forecast rise as both 5,963 MW and 5,693 MW, and the workbook supports 5,962 MW. ISO-NE's 2025 peak is 26.6 GW in the external monitor's report and 25.9 GW in [[Hourly and Daily Balancing Authority Operations Report|EIA-930]]. PJM's 2029/30 FRR-adjusted rows do not reconcile with its Oct. 26 FRR note, so we quote the unadjusted requirement.

## Live Debates

### Who pays for new supply for data centers?

The case for [[Direct Assignment of Costs|direct assignment]] is that the shortfall has a clear cause. [[Federal Energy Regulatory Commission|FERC]]'s See wrote that existing customers "should not be left paying costs attributable to new demand" ([196 FERC ¶ 61,245](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf)). [[PJM Interconnection|PJM]]'s monitor says the shortfall is "entirely comprised of forecast [[Computational Load|data center load]]" and the backstop "should be solely for data center load" ([Monitoring Analytics Q2 2026](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)). [[US Department of Energy|DOE]] filed a rare statement of position at FERC on Oct. 7 urging PJM to fix cost allocation ([Utility Dive](https://www.utilitydive.com/news/doe-pjm-ferc-ratepayer-protection-large-load-data-center/832479/)).

The case for a voluntary route is that buyers should choose what they buy, and the [[Data Center Coalition]]'s subscription model won 75% sector-weighted support. The Board rejected it because voluntary subscription would not assure enough capacity ([196 FERC ¶ 61,245](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf)). FERC then set a limit from the other side, finding that [[Interim Resource Adequacy Service|IRAS]] appeared to intrude on retail rate [[Frequency Regulation|regulation]], which leaves the question of who gets curtailed to the states. [[David Rosner|Rosner]] warned in his concurrence of a [[Capacity Market|capacity market]] "signaling that PJM has more than enough capacity while the region sheds thousands of megawatts of demand" ([197 FERC ¶ 61,019](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9207/20261009-er26-3515-000.pdf)).

Our read: direct assignment has won as a principle. The open fight is measurement, meaning which load counts as new, and enforcement, meaning which state tariff makes a curtailment real. State [[Large Load|large load]] tariffs are the next front.

### Fix or replace the PJM capacity market?

Against the status quo, PJM itself describes a "[[Credibility Trap|credibility trap]]": the high prices needed for investment trigger the intervention that undercuts it ([Utility Dive](https://www.utilitydive.com/news/pjm-capacity-market-reform/819547/)). CEO [[David Mills]] said "The current situation is not tenable," and Aurora's [[Julia Hoos]] warns of an "intervention doom loop" ([Utility Dive](https://www.utilitydive.com/news/pjm-capacity-auction-price-cap-reserve-shortfall/825282/)). PJM's own report says a cap below the demand curve "can reduce the amount of investment" ([PJM BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)).

For the cap, the monitor argues the prior results were not competitive and that the collar's maximum "is more consistent with a competitive outcome," blaming "unsubstantiated data center load forecasts." It values the collar at about $26.4 billion ([Monitoring Analytics Q2 2026](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)). PJM's May white paper set out three paths: stabilize with long-term commitments, ration reliability, or shift value toward energy and ancillary markets ([Utility Dive](https://www.utilitydive.com/news/pjm-capacity-market-reform/819547/)). [[Jefferies]] expects a move toward a continuing-operating-cost model with materially lower prices ([Utility Dive](https://www.utilitydive.com/news/pjm-capacity-auction-price-cap-reserve-shortfall/825282/)). Atlantic Council authors favor long-term PPAs over re-regulation ([Utility Dive op-ed](https://www.utilitydive.com/news/capacity-market-crisis-design-problem-verdict-competition-pjm/833303/)). [[Laura Swett|Swett]] has called PJM "too big to function," while Chang says, "I am not thinking about it breaking up" ([Utility Dive](https://www.utilitydive.com/news/ferc-commissioner-chang-is-not-thinking-about-breaking-up-pjm/820807/)).

Our read: both sides are right about different numbers. The collar is a classic missing-money trade: it takes $13.3 billion off the 2028/29 auction by PJM's count, before hedges, while the cap sits below [[Net Cost of New Entry|Net CONE]]. One-year prices at any level are a weak way to finance a 2032 plant, so the durable answer looks more like long-[[Uranium Contracting Cycle|term contracting]] than a better one-year curve.

### Are the load forecasts real?

Skeptics have the attrition data. PJM cut its summer 2027 and 2028 forecasts by 4,000 MW and 4,400 MW in January ([196 FERC ¶ 61,245](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf)). Its monitor calls forecast accuracy "highly questionable," and H1 2026 average hourly load plus exports rose only 1.7% ([Monitoring Analytics Q2 2026](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)). [[Electric Reliability Council of Texas|ERCOT]]'s 474 GW became 191.8 GW classified and 66.4 GW eligible. For 2030, Texas utilities reported 208 GW, ERCOT's adjusted figure is 138 GW, and [[Ascend Analytics|Ascend]] estimates 120 GW on a 55.4% [[Project Realization|success rate]] ([Utility Dive](https://www.utilitydive.com/news/supply-constraints-will-limit-ercot-peak-demand-growth-report/827677/)).

Believers point to contracts and measured effects. [[American Electric Power|AEP]] reports 84 GW of contracted load through 2031 ([Utility Dive](https://www.utilitydive.com/news/aep-transmission-data-center-earnings/873189/)) and [[FirstEnergy]] a 26 GW [[Data Center|data center]] pipeline ([Utility Dive](https://www.utilitydive.com/news/firstenergy-data-center-pipeline-maidsville/873149/)). PJM estimates large loads could grow 70 GW by 2038 ([Utility Dive](https://www.utilitydive.com/news/pjm-board-backstop-capacity-auction-data-center-curtailment/826347/)). ERCOT's average demand rose 6.1% in 2025 ([ERCOT IMM 2025](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). A [[Federal Reserve Bank of Dallas|Dallas Fed]] working paper estimates data centers raised wholesale prices 6.9% nationally by 2025 and 15.0% in northern Virginia ([Dallas Fed](https://www.dallasfed.org/research/papers/2026/wp2606)).

Our read: the evidence favors each side at a different horizon. Near-term PJM growth is modest, while contracted load and capacity charges are already real. Forecast risk sits with whoever must pay before load arrives, and for 2029/30 that risk is concentrated in a 22,300 MW adder.

### How far does federal emergency power reach?

DOE argues the plants are needed for medium- and long-term supply risk, and a spokesperson says the orders "prevented blackouts and likely saved hundreds of lives" during [[Winter Storm Fern]], when coal output in affected regions rose 25% at peak ([Utility Dive](https://www.utilitydive.com/news/appeals-court-vacates-doe-emergency-order-michigan-power-plant/830189/)). [[Midcontinent Independent System Operator|MISO]]'s monitor records that 1.6 GW of coal stayed online because of the orders, without judging whether that was needed ([MISO IMM 2025](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)).

The [[US Court of Appeals for the D.C. Circuit|D.C. Circuit]] said DOE's reading "invites frequent federal interventions" and that planning belongs to the states ([Utility Dive](https://www.utilitydive.com/news/appeals-court-vacates-doe-emergency-order-michigan-power-plant/830189/)). Five plants under orders generated 1.5 million MWh in Q1 2026, down 65% on the year ([Utility Dive](https://www.utilitydive.com/news/doe-202c-power-plants-centralia-campbell-schahfer/822062/)), and MISO's Advisory Committee shows few supporters ([RTO Insider summary, Oct. 25](https://www.rtoinsider.com/149296-miso-members-denounce-doe-emergency-coal-orders/)).

Our read: the reasoning should reach other retirement-delay orders. It should not reach short weather orders such as those PJM requested, which are a different kind of action. Nov. 14 shows whether DOE reissues anyway.

### EDAM or Markets+?

The [[Extended Day-Ahead Market|EDAM]] case is scale and momentum: [[PacifiCorp]] and [[Portland General Electric|PGE]] are live, and [[Los Angeles Department of Water and Power|LADWP]], [[Balancing Authority of Northern California|BANC]], PNM and [[NV Energy]] are committed. The [[Markets+]] case is independence and a design built outside California: [[Southwest Power Pool|SPP]] argues [[Bonneville Power Administration|BPA]] should stay the course ([RTO Insider summary, Oct. 15](https://www.rtoinsider.com/148398-markets-is-proven-path-for-west-bpa-spp-contends/)), and an opinion piece says four of five inaugural [[Regional Organization for Western Energy|ROWE]] nominees have California or [[California Independent System Operator|CAISO]] ties ([RTO Insider opinion, Oct. 30](https://www.rtoinsider.com/150027-edam-skepticism-is-not-a-scare-its-a-record/)). California's own critics are unhappy too: the Six Cities cite "negligible benefits" in the first two months, and [[California Public Utilities Commission|CPUC]] staff question load adjustments of 592.5 MW on June 11 and 3,590 MW on Aug. 4 ([Utility Dive](https://www.utilitydive.com/news/caiso-load-balancing-edam-cpuc-staff-powerex/828142/)). Aurora finds better seams practice could save up to $840 million a year in one scenario ([RTO Insider summary, Oct. 9](https://www.rtoinsider.com/147728-new-aurora-report-analyzes-western-seams-impacts/)).

Kavulla's stated test is durable market rules, depth and liquidity, and seam effects ([Utility Dive](https://www.utilitydive.com/news/bpa-bonneville-markets-plus-caiso-edam-kavulla/829789/)). Our read: BPA's choice decides liquidity for both markets, so its draft carries more information than a year of monthly EDAM price data.

### Does ERCOT's energy-only design still work?

The monitor says yes for now: low [[Generator Net Revenue|net revenue]] years "occur often and are not a threat to [[Resource Adequacy|resource adequacy]]," solar and storage have raised the average [[Operating Reserve|operating reserve]] margin by about 1,945 MW a year since 2022, and ERCOT could take more than 3 GW of new load without shortages exceeding the 2016 to 2022 average ([ERCOT IMM 2025](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)). Ascend counters that the design no longer gives enough revenue certainty to finance dispatchable generation ([Utility Dive](https://www.utilitydive.com/news/supply-constraints-will-limit-ercot-peak-demand-growth-report/827677/)).

Our read: the design has delivered solar and storage at scale, and it remains untested against tens of gigawatts of new [[Firm Load Adjustment|firm load]]. Only 280 MW of the 14.8 GW added in 2025 was gas turbines ([ERCOT IMM 2025](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)).

### Are low capacity prices real, and are planners too conservative?

In MISO the monitor says accrediting solar on evening hours would raise prices roughly 50%, which puts today's price about a third below that level, and it wants the change before MISO's 2028 shift to [[Marginal Capacity Accreditation|marginal accreditation]] ([MISO IMM 2025](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)). In New York, the [[Independent System Operator|ISO]] says action is needed now while its monitor calls the assessment's assumptions increasingly conservative ([RTO Insider summary, Oct. 18](https://www.rtoinsider.com/148689-nyiso-monitor-spar-over-rna-assumptions-final-draft-advances/)). Our read: accreditation is now the most consequential administrative number in capacity markets, as the PJM table above shows.

### Do regulated regions build better?

[[David LaCerte|LaCerte]] praised the Southeast for enabling buildout and criticized politics-driven decisions in New England and Texas ([RTO Insider summary, Oct. 27](https://www.rtoinsider.com/149708-lacerte-lauds-southeast-decries-politics-energy-decisions/)). MISO's self-supply route supports that view, since the [[Organization of MISO States|OMS]] survey projects a surplus despite fast [[Load Growth|load growth]]. Atlantic Council authors reply that [[Vertically Integrated Utility|vertical integration]] has its own poor incentives ([Utility Dive op-ed](https://www.utilitydive.com/news/capacity-market-crisis-design-problem-verdict-competition-pjm/833303/)). The best causal work so far looks at operating costs and not at 2026 build rates ([Cicala 2022](https://doi.org/10.1257/aer.20172034)). We found no recent independent comparison of bills or build rates, so this debate rests mainly on opinion.

## What Practitioners Watch

### The next nine months are unusually dense

| Date | Event | Why it matters | Source |
|---|---|---|---|
| November 2026 | [[Regional Transmission Organization\|RTO]] responses to [[Federal Energy Regulatory Commission\|FERC]]'s [[Large Load\|large load]] orders | Sets each region's [[Cost Shifting\|cost shift]] rules | [Utility Dive](https://www.utilitydive.com/news/ferc-duke-energy-large-load-tariff-nitsa/832847/) |
| November 2026 | [[ISO New England\|ISO-NE]] [[ISO-NE Capacity Auction Reforms\|CAR-SA]] votes, filing expected Q4 | Seasonal design and accreditation | [RTO Insider summary](https://www.rtoinsider.com/147722-iso-ne-car-stakeholder-proposals-nov-votes/) |
| Nov. 9 | [[PJM Interconnection\|PJM]] [[Fixed Resource Requirement\|FRR]] plans and [[Demand Response\|demand response]] plans due | Last supply inputs before the auction | [PJM schedule](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.xlsx) |
| Nov. 10 | [[Energy Information Administration\|EIA]] [[Short-Term Energy Outlook]] | Regional wholesale price forecast | [EIA](https://www.eia.gov/outlooks/steo/report/elec_coal_renew.php) |
| Nov. 13 | [[Paper Hearing\|Paper hearing]] briefs, unless FERC holds them in [[Abeyance\|abeyance]] | Tests the refiling route | [196 FERC ¶ 61,245](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf) |
| Nov. 14 | [[US Department of Energy\|DOE]]'s sixth [[J.H. Campbell Emergency Orders\|Campbell order]] expires | First reissue since the ruling | [Michigan AG](https://www.michigan.gov/ag/news/press-releases/2026/09/11/federal-appeals-court-vacates-first-doe-order-forcing-operation-of-jh-campbell-coal-plant) |
| Nov. 24 | EIA Electricity Monthly Update | Monthly generation and prices | [EIA](https://www.eia.gov/electricity/monthly/update/) |
| Dec. 2 | [[Midcontinent Independent System Operator\|MISO]]'s requested FERC date on its large load study | First fast path in MISO | [Utility Dive](https://www.utilitydive.com/news/miso-large-load-generation-study-lars-ferc/832114/) |
| Early 2027, first planned for early December | [[Bonneville Power Administration\|BPA]] draft day-ahead decision | Sets Western liquidity | [BPA, read Dec. 28, 2026](https://www.bpa.gov/learn-and-participate/projects/day-ahead-market); [Nov. 19 workshop, p. 19](https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/2026/11192026-day-ahead-markets-workshop-bpa-presentation.pdf) |
| Dec. 9 to 15 | PJM 2029/30 auction window | Third shortfall test | [PJM schedule](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.xlsx) |
| Dec. 10 | [[Electric Reliability Council of Texas\|ERCOT]] audit target | Precondition for [[Batch Zero]] | [Utility Dive](https://www.utilitydive.com/news/ercot-texas-puc-data-center-audit/828472/) |
| Dec. 22 | PJM 2029/30 results | The year's biggest print | [PJM schedule](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.xlsx) |
| February 2027, as planned on Nov. 19 | BPA final record of decision. The draft has slipped since, and BPA's page gives no date for the final | Binding choice | [Nov. 19 workshop, p. 19](https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/2026/11192026-day-ahead-markets-workshop-bpa-presentation.pdf); [BPA](https://www.bpa.gov/learn-and-participate/projects/day-ahead-market) |
| Feb. 24 to Mar. 2, 2027 | PJM 2027/28 [[Incremental Auction\|Third Incremental Auction]], results Mar. 9 | First market read on the near-term shortfall | [PJM schedule](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.xlsx) |
| Feb. 28, 2027 | Suspended backstop tariff takes effect | Depends on FERC's action on the refiling | [196 FERC ¶ 61,245](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf) |
| Mar. 1 to 28, 2027 | Proposed backstop bid window | First 15-year offers | [PJM](https://insidelines.pjm.com/pjm-files-amended-reliability-backstop-proposal/) |
| Late April 2027 | MISO auction results, by past [[Pattern Energy\|pattern]] | Date not confirmed | [Utility Dive](https://www.utilitydive.com/news/miso-capacity-auction-nerc/818797/) |
| May 10, 2027 | Proposed backstop results | Sets the first long-term price | [PJM](https://insidelines.pjm.com/pjm-files-amended-reliability-backstop-proposal/) |
| May 12 to 18, 2027 | PJM 2030/31 auction window, results May 25 | First auction that can see backstop supply | [PJM schedule](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.xlsx) |
| June 1, 2027 | [[SPP RTO West\|SPP West]] [[Resource Adequacy\|resource adequacy requirement]] | Ends the gap in the West | [Utility Dive](https://www.utilitydive.com/news/spp-resource-adequacy-western-balancing-area-baa-ferc/831482/) |
| October 2027 | [[Markets+]] go-live | Second Western market | [SPP](https://www.spp.org/western-services/marketsplus/) |
| June 1, 2028 | ISO-NE prompt seasonal commitment period | End of forward capacity in New England | [ISO-NE](https://www.iso-ne.com/committees/key-projects/capacity-auction-reforms-key-project) |

The auction dates assume PJM's posted schedule holds. The workbook's fourth sheet shows a slightly different May 2027 date for 2030/31 on a "proposed schedule," so recheck that one.

### Leading indicators and what they signal

| Indicator | Reading now | [[Signal Energy\|Signal]] |
|---|---|---|
| PJM cleared new generation | 524.7 MW for 2028/29, against 774 MW before ([Utility Dive](https://www.utilitydive.com/news/pjm-capacity-auction-price-cap-reserve-shortfall/825282/)) | Supply response to a capped price |
| PJM no-collar simulation | $388.57, $529.80, $554.72 ([PJM](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)) | Gap between administered and market-implied value |
| [[Load Adjustment]] adder | 22,300 MW for 2029/30 ([workbook](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction.xlsx)) | How much of the target rests on vetted large load |
| [[Capacity Emergency Transfer Limit\|CETL]]/[[Capacity Emergency Transfer Objective\|CETO]] in PJM | Below 1 in DOM and COMED ([PJM](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction-report.pdf)) | Where price separation appears once the cap stops masking it |
| Bilateral matching in PJM | Six to nine months from July 2026 ([FERC](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf)) | Each executed contract cuts the backstop target |
| Shoulder-season alerts | Max Gen alerts on Oct. 13 and 14 ([PJM](https://insidelines.pjm.com/operations-update-extends-maximum-generation-alert-calls-on-demand-response/)) | Tightness outside peak season |
| [[ERCOT West Load Zone\|ERCOT West]] spreads and [[Reliability Unit Commitment\|RUC]] hours | 5,129 resource-hours in 2025 ([ERCOT IMM](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)) | [[Transmission Congestion\|Congestion]] as the investment signal |
| Queue attrition | 474 to 191.8 to 66.4 GW | A discount factor for every region's forecast |
| MISO solar accreditation | Near 70% ([MISO IMM](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)) | A switch could move prices about 50% |
| [[PacifiCorp]] East and West spread | $8.62 against $18.97 in May ([Utility Dive op-ed](https://www.utilitydive.com/news/caiso-edam-day-ahead-pacificorp-analysis/823240/)) | Early read on [[Extended Day-Ahead Market\|EDAM]] transfer limits |
| [[Henry Hub]] | $2.93/[[Million British Thermal Units\|MMBtu]] for June to August 2026, 6% below 2025 ([EIA](https://www.eia.gov/todayinenergy/detail.php?id=68204)) | Gas remains the swing cost |
| Local opposition | At least 500 local governments with [[Data Center\|data center]] limits ([RTO Insider summary](https://www.rtoinsider.com/147861-editors-note-volatility-describes-market-reforms/)) | A real cap on queue conversion |

### Recurring reports

PJM: the monitor's quarterly and annual State of the Market reports, the [[Long-Term Load Forecast|load forecast]] each January, and large load vetting from September ([Monitoring Analytics](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026.shtml); [PJM](https://insidelines.pjm.com/pjm-kicks-off-annual-process-of-vetting-large-load-requests/)). ERCOT: monthly monitor reports to the [[Public Utility Commission of Texas|PUCT]] ([Potomac](https://www.potomaceconomics.com/markets-monitored/ercot/)). MISO: the [[Organization of MISO States|OMS]]-MISO survey in June and auction results in April ([Potomac](https://www.potomaceconomics.com/markets-monitored/miso/)). NYISO and ISO-NE: monitor quarterlies ([Potomac NYISO](https://www.potomaceconomics.com/markets-monitored/new-york-iso/); [Potomac ISO-NE](https://www.potomaceconomics.com/markets-monitored/iso-new-england/)) and [[Independent System Operator|ISO]] Newswire's monthly updates. Nationally, [[Hourly and Daily Balancing Authority Operations Report|EIA-930]] gives hourly load, with EIA's warning that the data are "as-is" and may differ from what balancing authorities publish ([EIA](https://www.eia.gov/todayinenergy/detail.php?id=68305)).

## Common Misconceptions

"The auction cost $16.4 billion, so bills rise by $16.4 billion." [[PJM Interconnection|PJM]] says that value "does not equate to a total cost to load," because hedged load is not exposed to the clearing price ([PJM BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)).

"A capacity shortfall means blackouts." PJM says it "does not necessarily mean" it cannot serve load, only slimmer reserves and more risk ([PJM BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)).

"$337.83 is a higher cap than $325." In installed terms both are $256.75. The [[Unforced Capacity|UCAP]] number rose because the [[Reference Resource|reference resource]]'s factor fell ([PJM parameters report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction-report.pdf)).

"The requirement only rose 1.7%." In installed terms it rose 3.9%. Compare requirements across years in [[Installed Capacity Rating|ICAP]], or include the accreditation change.

"[[Planning Reserve Margin|Reserve margin]] is one number." The same report gives 14.4% for [[Reliability Pricing Model|RPM]] alone and 14.7% with [[Fixed Resource Requirement|FRR]], both against a 20% target ([PJM BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)).

"[[Midcontinent Independent System Operator|MISO]] cleared at $424.30." That is summer only. The day-weighted annual figure is $126.19, and spring cleared at $7.61 ([Enel](https://www.enelnorthamerica.com/insights/blogs/miso-2026-2027-capacity-auction-results)).

"Nobody separated, so the grid is unconstrained." All regions cleared at the cap because the [[Regional Transmission Organization|RTO]] as a whole was short. The simulation without the collar shows [[Commonwealth Edison|ComEd]] separating at $776.69 ([PJM BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)).

"$555/MW-day is the backstop price." It is a limit on the MW-weighted average of accepted offers, offers are pay-as-bid, and load nets capacity revenue against it ([196 FERC ¶ 61,245](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf)).

"Peak records are records." [[Energy Information Administration|EIA]]'s 162.6 GW PJM record is for its own hourly series, and PJM's all-time mark is 165,563 MW from 2006 ([EIA](https://www.eia.gov/todayinenergy/detail.php?id=68305); [Utility Dive](https://www.utilitydive.com/news/heat-wave-tests-power-grid-pjm-anticipates-new-record/824329/)). EIA's own note puts MISO's 121.5 GW below 127.1 GW in 2011.

"Queue size is demand." [[Electric Reliability Council of Texas|ERCOT]]'s 474 GW is more than five times its record peak, and only 66.4 GW was eligible for the first batch ([RTO Insider summary](https://www.rtoinsider.com/143214-ercot-completes-batch-zero-condition-classification/)).

"Every RTO has a [[Load Interconnection Queue|load queue]]." PJM has none, and it relies on [[Load-Serving Entity|LSE]] load adjustments ([PJM](https://insidelines.pjm.com/pjm-kicks-off-annual-process-of-vetting-large-load-requests/)).

"ERCOT lives on scarcity spikes." The reserve adder added $0.02/MWh in 2025, the lowest since 2014, and that adder no longer exists ([ERCOT IMM 2025](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)).

"New England pays $9,337/MWh in a shortage." That rate ended Aug. 31, 2026, and it is $3,500/MWh now ([Market Rule 1](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_sec_13_14.pdf)).

"Fuel drove PJM's price rise." The largest component of the H1 2026 increase was transmission constraint penalty factors, at 45.3% ([Monitoring Analytics Q2 2026](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)).

"Risk is at midday in the summer." New England's peak hour moved to [[Hour-Ending Convention|hour ending]] 19 in 2025 ([ISO-NE EMM 2025](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf)), and PJM used emergency procedures in May, September and October 2026 ([PJM](https://insidelines.pjm.com/pjm-ferc-focus-on-large-load-challenges-at-tech-conference/)).

"[[Extended Day-Ahead Market|EDAM]] and [[Southeast Energy Exchange Market|SEEM]] are RTOs." EDAM is a [[Day-Ahead Market|day-ahead market]] under [[California Independent System Operator|CAISO]] governance, and SEEM is sub-hourly bilateral matching with no central dispatch ([SEEM](https://southeastenergymarket.com/)). [[Southwest Power Pool|SPP]]'s two Western products also differ: RTO expansion is full membership, [[Markets+]] is a market bundle, and [[Tri-State Generation and Transmission Association|Tri-State]] is in both ([SPP](https://www.spp.org/western-services/rto-expansion/); [SPP](https://www.spp.org/western-services/marketsplus/)).

"Joining a market means capacity adequacy." [[SPP RTO West|SPP West]] had 9.2 GW of nameplate and 4.7 GW available ([Utility Dive](https://www.utilitydive.com/news/spp-resource-adequacy-western-balancing-area-baa-ferc/831482/)).

"[[Federal Energy Regulatory Commission|FERC]] governs all of this." ERCOT was outside the June orders, and retail curtailment belongs to states ([197 FERC ¶ 61,019](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9207/20261009-er26-3515-000.pdf)).

"A plant kept open by order runs." Five such plants' output fell 65% in Q1 2026 ([Utility Dive](https://www.utilitydive.com/news/doe-202c-power-plants-centralia-campbell-schahfer/822062/)).

## Go Deeper

- [PJM 2028/2029 BRA Report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf): the primary auction record, with the no-collar simulation in the appendix.
- [PJM Manual 18, Rev. 63](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf): every capacity formula here, in §1.2.1, §2.1.4, §3.3 and §7.5.
- [Monitoring Analytics Q2 2026, Section 1](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf): the best single view of [[PJM Interconnection|PJM]]'s money, from a monitor with a strong point of view.
- [196 FERC ¶ 61,245](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf) and [197 FERC ¶ 61,019](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9207/20261009-er26-3515-000.pdf): read together, they map what [[Federal Energy Regulatory Commission|FERC]] will and will not do about [[Large Load|large loads]].
- [ERCOT IMM 2025](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf): the clearest account of an [[Energy-Only Market|energy-only market]] after [[Real-Time Co-Optimization|real-time co-optimization]].
- [MISO IMM 2025](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf): the accreditation argument, with numbers.
- [ISO-NE Market Rule 1, Section III.13](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_sec_13_14.pdf): the primary text for performance payments. Check the tariff, since monitor reports lag it.
- [Hogan 1992](https://doi.org/10.1007/bf00133621): the contract network model behind [[Locational Marginal Pricing|LMP]] and [[Financial Transmission Right|FTRs]].
- [Spees et al. 2013](https://doi.org/10.5547/2160-5890.2.2.1): the standard introduction to why US capacity markets exist.
- [Cicala 2022](https://doi.org/10.1257/aer.20172034): the sharpest evidence on [[Regional Transmission Organization|RTO]] against non-RTO operation.

## Sources

1. [PJM, 2028/2029 Base Residual Auction Report, July 14, 2026](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)
2. [PJM, 2029/2030 RPM BRA Planning Period Parameters Report, 2026](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction-report.pdf)
3. [PJM, 2029/2030 planning parameters workbook, rev. Oct. 26, 2026](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction.xlsx)
4. [PJM, 2028/2029 planning parameters workbook, 2026](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-planning-period-parameters-for-base-residual-auction.xlsx)
5. [PJM, RPM Auction Schedule workbook](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.xlsx)
6. [PJM Manual 18, Rev. 63, Sept. 24, 2026](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf)
7. [PJM Manual 11, Rev. 138, December 1, 2026](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)
8. [PJM Manual 19](https://www.pjm.com/-/media/DotCom/documents/manuals/m19.pdf)
9. [FERC, 196 FERC ¶ 61,245, Sept. 29, 2026, ER26-3380 and EL26-108](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf)
10. [FERC, 197 FERC ¶ 61,019, Oct. 9, 2026, ER26-3515](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9207/20261009-er26-3515-000.pdf)
11. [PJM Inside Lines, PJM Files Amended Reliability Backstop Proposal, Oct. 29, 2026](https://insidelines.pjm.com/pjm-files-amended-reliability-backstop-proposal/)
12. [PJM, Special Members Committee presentation on the Section 205 filing, Oct. 22, 2026](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mc/2026/20261022-special/item-01---1-tariff-section-92b-stakeholder-consultation-of-upcoming-205-filing-on-reliability-backstop-procurement---presentation.pdf)
13. [David Mills to Maryland People's Counsel, Sept. 1, 2026](https://www.pjm.com/-/media/DotCom/about-pjm/who-we-are/public-disclosures/2026/20260901-pjm-president-ceo-response-to-md-office-of-peoples-counsel-letter-regarding-base-residual-auction-2029-2030.pdf)
14. [Maryland Office of People's Counsel to PJM, Aug. 28, 2026](https://www.pjm.com/-/media/DotCom/about-pjm/who-we-are/public-disclosures/2026/20260828-md-office-of-peoples-counsel-letter-re-base-residual-auction-for-20292030.pdf)
15. [PJM Inside Lines, PJM Outlines Governance Reforms, 2026](https://insidelines.pjm.com/pjm-proposes-governance-reforms/)
16. [PJM Inside Lines, FERC Approves Capacity Auction Price Collar, Apr. 30, 2026](https://insidelines.pjm.com/ferc-approves-capacity-auction-price-collar-to-next-two-capacity-auctions/)
17. [PJM Inside Lines, First Expedited Interconnection Track Projects, 2026](https://insidelines.pjm.com/pjm-accepts-first-expedited-interconnection-track-projects/)
18. [PJM Inside Lines, Annual Vetting of Large Load Requests, 2026](https://insidelines.pjm.com/pjm-kicks-off-annual-process-of-vetting-large-load-requests/)
19. [PJM Inside Lines, September Hot Weather Operations, 2026](https://insidelines.pjm.com/pjm-reviews-september-hot-weather-operations/)
20. [PJM Inside Lines, Maximum Generation Alert Operations Update, October 2026](https://insidelines.pjm.com/operations-update-extends-maximum-generation-alert-calls-on-demand-response/)
21. [PJM Inside Lines, FERC Tech Conference on Large Loads, October 2026](https://insidelines.pjm.com/pjm-ferc-focus-on-large-load-challenges-at-tech-conference/)
22. [PJM Data Miner 2](https://dataminer2.pjm.com/list)
23. [Monitoring Analytics, Q2 2026 State of the Market Report for PJM, Section 1](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)
24. [Monitoring Analytics, PJM State of the Market reports, 2026](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026.shtml)
25. [Potomac Economics, 2025 State of the Market Report for ERCOT, June 2026](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)
26. [Potomac Economics, ERCOT monthly report, July 2026](https://www.potomaceconomics.com/wp-content/uploads/2026/08/2026-07_Nodal_Monthly_Report.pdf)
27. [Potomac Economics, 2025 State of the Market Report for MISO, July 2026](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)
28. [Potomac Economics, 2025 State of the Market Report for NYISO, May 2026](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf)
29. [Potomac Economics, 2025 ISO-NE External Market Monitor Report, June 2026](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf)
30. [Potomac Economics, ERCOT reports page](https://www.potomaceconomics.com/markets-monitored/ercot/)
31. [Potomac Economics, MISO reports page](https://www.potomaceconomics.com/markets-monitored/miso/)
32. [Potomac Economics, NYISO reports page](https://www.potomaceconomics.com/markets-monitored/new-york-iso/)
33. [Potomac Economics, ISO-NE reports page](https://www.potomaceconomics.com/markets-monitored/iso-new-england/)
34. [ISO-NE, Market Rule 1, Section III.13](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_sec_13_14.pdf)
35. [ISO-NE, Capacity Auction Reforms key project](https://www.iso-ne.com/committees/key-projects/capacity-auction-reforms-key-project)
36. [ISO-NE Internal Market Monitor, An Overview of New England's Wholesale Electricity Markets](https://www.iso-ne.com/static-assets/documents/100023/imm-markets-primer.pdf)
37. [ISO Newswire, Monthly Wholesale Electricity Prices and Demand, September 2026, Oct. 30, 2026](https://isonewswire.com/2026/10/30/monthly-wholesale-electricity-prices-and-demand-in-new-england-september-2026/)
38. [EIA, PJM, ERCOT, and SWPP all set peak load records this summer, Oct. 2026](https://www.eia.gov/todayinenergy/detail.php?id=68305)
39. [EIA, Monthly wind generation in ISO-NE, Oct. 14, 2026](https://www.eia.gov/todayinenergy/detail.php?id=68304)
40. [EIA, Henry Hub prices this summer, Sept. 2026](https://www.eia.gov/todayinenergy/detail.php?id=68204)
41. [EIA, Short-Term Energy Outlook, Electricity, Oct. 6, 2026](https://www.eia.gov/outlooks/steo/report/elec_coal_renew.php)
42. [EIA, Electricity Monthly Update](https://www.eia.gov/electricity/monthly/update/)
43. [LBNL, Queued Up](https://emp.lbl.gov/queues)
44. [SPP, Fast Facts](https://www.spp.org/about-us/fast-facts/)
45. [SPP, RTO Expansion](https://www.spp.org/western-services/rto-expansion/)
46. [SPP, Markets+](https://www.spp.org/western-services/marketsplus/)
47. [Southeast Energy Exchange Market, home page](https://southeastenergymarket.com/)
48. [Southeast Energy Exchange Market, FAQ](https://southeastenergymarket.com/faq/)
49. [Southeast Energy Exchange Market, newsroom](https://southeastenergymarket.com/news/)
50. [Analysis Group, Education on California Slice of Day, Oct. 29, 2025](https://www.pjm.com/-/media/DotCom/committees-groups/task-forces/sacmstf/2025/20251029/20251029-item-02---analysis-group-education-on-caiso-resource-adequacy-construct---presentation.pdf)
51. [Enel North America, MISO 2026/2027 capacity auction results](https://www.enelnorthamerica.com/insights/blogs/miso-2026-2027-capacity-auction-results)
52. [Portland General Electric release via Newsfile, Oct. 1, 2026](https://finviz.com/news/397927/pge-launches-day-ahead-energy-market-operations-unlocking-new-savings-for-customers)
53. [Michigan Attorney General, press release, Sept. 11, 2026](https://www.michigan.gov/ag/news/press-releases/2026/09/11/federal-appeals-court-vacates-first-doe-order-forcing-operation-of-jh-campbell-coal-plant)
54. [Energy Institute at Haas, Buying Time, Burning Gas, Oct. 5, 2026](https://energyathaas.wordpress.com/2026/10/05/buying-time-burning-gas/)
55. [Kay, Reaser and Taylor, Processing Power, Federal Reserve Bank of Dallas Working Paper 2606, 2026](https://www.dallasfed.org/research/papers/2026/wp2606)
56. [Hogan, Contract networks for electric power transmission, Journal of Regulatory Economics, 1992](https://doi.org/10.1007/bf00133621)
57. [Spees et al., Capacity Markets: Lessons Learned from the First Decade, 2013](https://doi.org/10.5547/2160-5890.2.2.1)
58. [Cicala, Imperfect Markets versus Imperfect Regulation in US Electricity Generation, American Economic Review, 2022](https://doi.org/10.1257/aer.20172034)
59. [Tideseed, eptr2](https://github.com/Tideseed/eptr2)
60. [EPİAŞ, Day-Ahead Market PTF determination method, 2025](https://www.epias.com.tr/wp-content/uploads/2025/03/Gun-Oncesi-Elektrik-Piyasasi-PTF-Belirleme-Yontemi.pdf)
61. [Türkiye Capacity Mechanism Regulation](https://www.mevzuat.gov.tr/MevzuatMetin/yonetmelik/7.5.39153.pdf)
62. [Resmî Gazete 31027, imbalance price formula, Feb. 2, 2020](https://www.resmigazete.gov.tr/eskiler/2020/02/20200202-1.htm)
63. [EPDK Decision 14030, Dec. 29, 2025](https://www.resmigazete.gov.tr/eskiler/2025/12/20251229-19.pdf)
64. [Utility Dive, PJM capacity auction price cap and reserve shortfall, July 15, 2026](https://www.utilitydive.com/news/pjm-capacity-auction-price-cap-reserve-shortfall/825282/)
65. [Utility Dive, PJM capacity and energy costs, Mar. 13, 2026](https://www.utilitydive.com/news/pjm-capacity-energy-market-reliability-monitoring-analytics/814647/)
66. [Utility Dive, FERC and PJM governance reforms, July 24, 2026](https://www.utilitydive.com/news/ferc-pjm-governance-reforms-data-centers-capacity-market/826140/)
67. [Utility Dive, PJM capacity market reform, May 7, 2026](https://www.utilitydive.com/news/pjm-capacity-market-reform/819547/)
68. [Utility Dive, PJM delays backstop procurement, Sept. 30, 2026](https://www.utilitydive.com/news/pjm-delays-backstop-procurement-ferc-data-center/831751/)
69. [Utility Dive, FERC on PJM IRAS and BYONC, Oct. 12, 2026](https://www.utilitydive.com/news/ferc-pjm-large-load-interconnection-iras-byonc/832716/)
70. [Utility Dive, PJM Board backstop decision, July 28, 2026](https://www.utilitydive.com/news/pjm-board-backstop-capacity-auction-data-center-curtailment/826347/)
71. [Utility Dive, DOE statement at FERC on PJM, Oct. 8, 2026](https://www.utilitydive.com/news/doe-pjm-ferc-ratepayer-protection-large-load-data-center/832479/)
72. [Utility Dive, DOE emergency order on PJM data centers, May 19, 2026](https://www.utilitydive.com/news/pjm-doe-emergency-order-curtail-data-centers/820571/)
73. [Utility Dive, heat wave tests PJM, July 2026](https://www.utilitydive.com/news/heat-wave-tests-power-grid-pjm-anticipates-new-record/824329/)
74. [Utility Dive, Pennsylvania study on PJM reliability, Sept. 15, 2026](https://www.utilitydive.com/news/pjms-reliability-could-start-failing-by-2030-if-data-center-growth-continu/830405/)
75. [Utility Dive, Chang on PJM, May 21, 2026](https://www.utilitydive.com/news/ferc-commissioner-chang-is-not-thinking-about-breaking-up-pjm/820807/)
76. [Utility Dive, AEP earnings, Oct. 29, 2026](https://www.utilitydive.com/news/aep-transmission-data-center-earnings/873189/)
77. [Utility Dive, FirstEnergy pipeline, Oct. 29, 2026](https://www.utilitydive.com/news/firstenergy-data-center-pipeline-maidsville/873149/)
78. [Utility Dive, NextEra and Dominion merger, May 18, 2026](https://www.utilitydive.com/news/nextera-dominion-merger-would-create-worlds-largest-regulated-electric-ut/820457/)
79. [Utility Dive op-ed, capacity market crisis, Oct. 21, 2026](https://www.utilitydive.com/news/capacity-market-crisis-design-problem-verdict-competition-pjm/833303/)
80. [Utility Dive, MISO capacity auction, Apr. 29, 2026](https://www.utilitydive.com/news/miso-capacity-auction-nerc/818797/)
81. [Utility Dive, OMS-MISO survey, June 4, 2026](https://www.utilitydive.com/news/oms-miso-survey-resource-outlook-generation/821973/)
82. [Utility Dive, MISO large load study, Oct. 5, 2026](https://www.utilitydive.com/news/miso-large-load-generation-study-lars-ferc/832114/)
83. [Utility Dive, Texas 438 GW queue, June 22, 2026](https://www.utilitydive.com/news/texas-facing-438-gw-queue-approves-initial-large-load-interconnection-pro/823367/)
84. [Utility Dive, Texas pauses data center interconnections, Aug. 5, 2026](https://www.utilitydive.com/news/texas-hits-pause-data-center-interconnections/827046/)
85. [Utility Dive, ERCOT audit, Aug. 21, 2026](https://www.utilitydive.com/news/ercot-texas-puc-data-center-audit/828472/)
86. [Utility Dive, Texas PUC interconnection rules, Sept. 21, 2026](https://www.utilitydive.com/news/texas-puc-adopts-data-center-interconnection-rules/830899/)
87. [Utility Dive, ERCOT peak demand report, Aug. 12, 2026](https://www.utilitydive.com/news/supply-constraints-will-limit-ercot-peak-demand-growth-report/827677/)
88. [Utility Dive, FERC show-cause orders, June 22, 2026](https://www.utilitydive.com/news/ferc-doe-data-center-interconnection/823360/)
89. [Utility Dive, Duke large load tariff, Oct. 13, 2026](https://www.utilitydive.com/news/ferc-duke-energy-large-load-tariff-nitsa/832847/)
90. [Utility Dive, appeals court vacates DOE order, Sept. 11, 2026](https://www.utilitydive.com/news/appeals-court-vacates-doe-emergency-order-michigan-power-plant/830189/)
91. [Utility Dive, DOE 202(c) plants output, June 2026](https://www.utilitydive.com/news/doe-202c-power-plants-centralia-campbell-schahfer/822062/)
92. [Utility Dive, TransAlta Centralia cost recovery, Oct. 2026](https://www.utilitydive.com/news/ferc-transalta-202c-cost-recovery-centralia/832001/)
93. [Utility Dive, EDAM early operations, May 7, 2026](https://www.utilitydive.com/news/edam-is-solid-and-stable-so-far-says-caiso/819579/)
94. [Utility Dive, CAISO load adjustments and EDAM, Aug. 18, 2026](https://www.utilitydive.com/news/caiso-load-balancing-edam-cpuc-staff-powerex/828142/)
95. [Utility Dive, NV Energy and EDAM, Apr. 6, 2026](https://www.utilitydive.com/news/nevada-puc-nv-energy-caiso-edam-day-ahead-market/816690/)
96. [Utility Dive op-ed, EDAM and PacifiCorp prices, June 25, 2026](https://www.utilitydive.com/news/caiso-edam-day-ahead-pacificorp-analysis/823240/)
97. [Utility Dive, ROWE, Feb. 6, 2026](https://www.utilitydive.com/news/western-energy-market-electricity-rowe-caiso-california/811589/)
98. [Utility Dive, BPA and Kavulla, Sept. 8, 2026](https://www.utilitydive.com/news/bpa-bonneville-markets-plus-caiso-edam-kavulla/829789/)
99. [Utility Dive, SPP West resource adequacy, Sept. 28, 2026](https://www.utilitydive.com/news/spp-resource-adequacy-western-balancing-area-baa-ferc/831482/)
100. [Utility Dive, FERC on SPP CHILLS, June 8, 2026](https://www.utilitydive.com/news/ferc-spp-chills-large-load-transmission-service/822211/)
101. [Utility Dive, ISO-NE prompt auction, Jan. 5, 2026](https://www.utilitydive.com/news/iso-ne-proposes-capacity-market-overhaul-with-shift-to-prompt-auction/808712/)
102. [Utility Dive, BAAJA permitting bill, Oct. 29, 2026](https://www.utilitydive.com/news/baaja-permitting-reform-interregional-transmission-harder/873041/)
103. [RTO Insider summary, ERCOT Batch Zero classification, Sept. 14, 2026](https://www.rtoinsider.com/143214-ercot-completes-batch-zero-condition-classification/)
104. [RTO Insider summary, Abbott tightens pause, Sept. 23, 2026](https://www.rtoinsider.com/146155-abbott-puts-halt-more-approvals-large-loads/)
105. [RTO Insider summary, BPA draft decision, Oct. 30, 2026](https://www.rtoinsider.com/150279-bpa-to-issue-draft-day-ahead-market-decision-in-early-december/)
106. [RTO Insider summary, BPA resource adequacy position, Nov. 1, 2026](https://www.rtoinsider.com/150303-bpa-reveals-ra-position-not-as-long-as-might-assume/)
107. [RTO Insider summary, EDAM working, Oct. 22, 2026](https://www.rtoinsider.com/148953-edam-market-is-working-pacificorp-pge/)
108. [RTO Insider summary, ROWE board chair, Oct. 23, 2026](https://www.rtoinsider.com/149235-rowe-elects-board-chair-moves-very-rapidly/)
109. [RTO Insider summary, MTEP 26, Oct. 14, 2026](https://www.rtoinsider.com/147660-large-load-related-projects-force-behind-15b-mtep-26/)
110. [RTO Insider summary, SPP 2026 transmission plan, Oct. 19, 2026](https://www.rtoinsider.com/148559-spp-stakeholders-approve-23b-itp-2026/)
111. [RTO Insider summary, FERC on MISO zero-injection plan, Oct. 13, 2026](https://www.rtoinsider.com/147967-ferc-miso-zero-inject-gen-plan-large-loads-incomplete/)
112. [RTO Insider summary, MISO and SPP interregional study, Oct. 29, 2026](https://www.rtoinsider.com/150040-miso-spp-fail-again-find-interregional-projects/)
113. [RTO Insider summary, MISO members on DOE orders, Oct. 25, 2026](https://www.rtoinsider.com/149296-miso-members-denounce-doe-emergency-coal-orders/)
114. [RTO Insider summary, SPP market monitor on West alerts, Oct. 28, 2026](https://www.rtoinsider.com/150020-report-examines-spp-energy-alerts-in-western-baa/)
115. [RTO Insider summary, SPP show-cause compliance, Oct. 25, 2026](https://www.rtoinsider.com/149647-spp-confident-compliance-with-ferc-show-cause/)
116. [RTO Insider summary, NYISO aging generation, Oct. 5, 2026](https://www.rtoinsider.com/147318-nyiso-aging-generation-no-longer-a-future-concern/)
117. [RTO Insider summary, NYISO and monitor on RNA, Oct. 18, 2026](https://www.rtoinsider.com/148689-nyiso-monitor-spar-over-rna-assumptions-final-draft-advances/)
118. [RTO Insider summary, Champlain Hudson, Aug. 12, 2026](https://www.rtoinsider.com/138548-nyiso-chpe-yet-to-demonstrate-full-capability/)
119. [RTO Insider summary, ISO-NE CAR-SA update, Oct. 29, 2026](https://www.rtoinsider.com/150033-iso-ne-updates-car-sa-proposal/)
120. [RTO Insider summary, ISO-NE November votes, Oct. 8, 2026](https://www.rtoinsider.com/147722-iso-ne-car-stakeholder-proposals-nov-votes/)
121. [RTO Insider summary, ISO-NE non-performance factor, Oct. 20, 2026](https://www.rtoinsider.com/149076-iso-ne-further-reduction-non-performance-factor/)
122. [RTO Insider summary, Duke South Carolina tariff, Oct. 29, 2026](https://www.rtoinsider.com/150058-in-reversal-duke-energy-seek-large-load-tariff-south-carolina/)
123. [RTO Insider summary, NERC large load standards, Oct. 26, 2026](https://www.rtoinsider.com/149724-nerc-trustees-approve-large-loads-standards/)
124. [RTO Insider summary, FERC on Centralia, Oct. 20, 2026](https://www.rtoinsider.com/149074-ferc-rejects-centralia-cost-recovery-but-holds-door-open/)
125. [RTO Insider summary, state role in PJM, Oct. 2026](https://www.rtoinsider.com/150129-regulators-amplify-call-greater-state-involvement-pjm-policy/)
126. [RTO Insider summary, Markets+ white paper, Oct. 15, 2026](https://www.rtoinsider.com/148398-markets-is-proven-path-for-west-bpa-spp-contends/)
127. [RTO Insider opinion, EDAM skepticism, Oct. 30, 2026](https://www.rtoinsider.com/150027-edam-skepticism-is-not-a-scare-its-a-record/)
128. [RTO Insider summary, Aurora Western seams report, Oct. 9, 2026](https://www.rtoinsider.com/147728-new-aurora-report-analyzes-western-seams-impacts/)
129. [RTO Insider summary, LaCerte on the Southeast, Oct. 27, 2026](https://www.rtoinsider.com/149708-lacerte-lauds-southeast-decries-politics-energy-decisions/)
130. [RTO Insider, Editor's Note, Oct. 18, 2026](https://www.rtoinsider.com/147861-editors-note-volatility-describes-market-reforms/)
131. [SPP, Integrated Marketplace Settlements Calculation Guide 3.3a](https://www.spp.org/Documents/78119/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.3a.zip)
