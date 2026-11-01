# Generation Technologies and Economics in the US

*Current as of 2026-11-01. Every time-sensitive figure is dated in line. "History" subsections are context, not current status. "Constructed" examples are mine, not market data, and their arithmetic was run in a script. Page references ("p.") are PDF page indices, which can differ from printed page numbers. Capacity market design and interconnection are covered in sibling notes and appear here only as generator revenue and timing inputs.*

*Method note: the session's shared WebSearch budget ran out after one query, so these notes rest on direct fetches of primary documents (EIA tables and Today in Energy, Federal Register and govinfo texts, the Lazard LCOE+ PDF, Monitoring Analytics, LBNL, IRS notices, PJM) plus publisher feeds and articles (Utility Dive, Canary, POWER, ANS, World Nuclear News, ThinkGeoEnergy, pv magazine, Latitude). www.sec.gov returned HTTP 403, so GE Vernova's Q3 8-K figures come from a search-result extract of that filing and are corroborated by Utility Dive; Fervo's prospectus could not be read directly. Bloomberg is paywalled, so the BNEF capex figures come from the same search extract and from Canary's restatement. PJM auction figures and the PJM auction schedule were read by the sibling notes, not re-fetched in full here. SEIA returned 403 and eia.gov/outlooks/steo returned 403 (the archived October STEO PDF worked). Heatmap's feed returned 404. RTO Insider is paywalled. Brattle, RMI, RBN and Energy Institute at Haas pieces were not read for this topic. Lazard chart values come from PDF text extraction and were mapped to technologies by label order; the averages reconcile to Lazard's published averages.*

## 1. How does this actually work, step by step, including a worked numeric example?

### Takeaway
A power plant is a capital asset that earns an energy margin, a capacity payment, and sometimes a contract or tax credit, and technologies differ mainly in how much of their cost is sunk up front and how much firm value each kWh or kW earns. LCOE ranks cost at an assumed capacity factor and discount rate; whether anything gets built depends on value at the node, accreditation, time to power, and who carries the risk.

### Cited Findings

#### The core identities
- LCOE is levelized total cost plus short-run marginal cost in $/MWh at a stated capacity factor, "the standalone energy price needed for the unit type to be competitive"; capacity, ancillary and subsidy revenue reduce the LCOE needed from the energy market — [PJM IMM 2025 SOM Sec. 7](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec7.pdf).
- Lazard states its LCOE "is a cost-focused benchmarking tool, and not a planning tool or total system-cost analysis" — [Lazard LCOE+ v19, July 2026, p.16](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf).
- The academic statement of the problem is [Joskow (2011), AER P&P](https://doi.org/10.1257/aer.101.3.238): intermittent and dispatchable units cannot be compared on $/MWh alone because output differs in hourly value. [Hirth (2013), Energy Economics](https://doi.org/10.1016/j.eneco.2013.02.004) shows market value of variable renewables falls with penetration. Citations confirmed via Crossref; the arguments are summarized from prior knowledge and were not re-read this session.
- Spark spread is power price minus gas fuel cost; dark spread is the coal equivalent. EIA's convention uses 7,000 Btu/kWh for gas and 10,500 Btu/kWh for coal — [EIA, Dec. 8, 2025](https://www.eia.gov/todayinenergy/detail.php?id=66785). PJM's market monitor uses a 6,369 Btu/kWh new-entrant CC and a 9,241 Btu/kWh CT — [IMM Q2 2026, Table 7-3](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf).

#### Cost stack by technology (Lazard v19, July 2026; unsubsidized; 60% debt at 8%, 40% equity at 12%, 7.7% after-tax WACC; gas $3.45/MMBtu, nuclear fuel $0.85, coal $1.47)

| Technology | LCOE $/MWh | Avg | With credit (chart labels) | Capital $/kW | CF assumed | Existing marginal cost $/MWh |
|---|---|---|---|---|---|---|
| Solar PV, utility | 40–98 | 69 | ITC 27–83; PTC 16–81 | see LBNL below | not extracted | near zero |
| Wind, onshore | 37–99 | 68 | PTC 11–81 | $1,900 low case | 55% low case | near zero |
| Solar + storage | 61–156 | 108.5 (midpoint) | ITC 43–135 | not extracted | not extracted | n/a |
| Wind + storage | 49–140 | 94.5 (midpoint) | ITC 35–118 | not extracted | not extracted | n/a |
| Geothermal | 67–111 | 89 | ITC 46–95 | not extracted | not extracted | not shown |
| Wind, offshore | 105–167 | 136 | PTC 77–150 | not extracted | not extracted | near zero |
| Gas combined cycle | 51–129 | 90 | none | 1,450–2,100 | 90%–30% | 32–51 (avg 42) |
| Gas peaking | 144–276 | 210 | none | 1,100–1,650 | 15%–10% | 52–122 (avg 87) |
| Coal | 72–177 | 125 | none | 3,495–7,405 | 85%–65% | 34–69 (avg 51) |
| US nuclear | 175–255 | 215 | ITC 152–231; PTC 129–228 | 12,300–17,570 | 94%–89% | 26–36 (avg 31) |

- Source for the table — [Lazard v19, pp.6–8, 24, 27–28](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf). Solar and wind marginal costs are treated as near zero in wholesale markets; fixed O&M adds $3–15/MWh and $5–15/MWh of LCOE respectively — [Lazard p.11](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf).
- Discount rate sensitivity (average LCOE at 4.2% vs 10.0% WACC): nuclear $130 to $291, coal $89 to $157, geothermal $71 to $106, gas CC $74 to $105, onshore wind $53 to $81, solar $53 to $83 — [Lazard p.10](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf).
- Lazard warns that its CCGT capital costs "have not yet reached the levels of recently observed quotes, suggesting higher-cost projects may still be in the planning and development phases" — [Lazard p.3](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf).
- Different LCOE studies give very different numbers for the same asset. PJM's monitor uses a 20-year life and 12% IRR with no tax credit: 2025 LCOE of $68 CC, $75 CT, $230 coal, $238 nuclear, $215 onshore wind (at an 18% capacity factor), $274 offshore wind, and $124 solar at 21% capacity factor, falling to $88 at 30% — [IMM 2025, Table 7-7](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec7.pdf). Berkeley Lab's empirical solar LCOE for 2025 plants is $61/MWh without credits and $41 with — [LBNL Utility-Scale Solar 2026 Edition](https://emp.lbl.gov/sites/default/files/2026-10/Utility%20Scale%20Solar%202026%20Edition%20Slides.pdf).

#### Capacity factor versus accreditation

| Technology | EIA fleet CF 2025 (2024) | 2026 monthly range, Jan–Aug | PJM 2027/28 ELCC class rating |
|---|---|---|---|
| Nuclear | 91.1% (90.8%) | 81.0% Apr to 100.2% Jan | 95% |
| Coal | 48.8% (42.6%) | 33.0% Apr to 61.1% Jul | 83% |
| Gas combined cycle | 58.7% (60.5%) | 46.7% Apr to 74.1% Aug | 74% |
| Gas combustion turbine | 13.6% (13.9%) | 11.3% Mar to 23.6% Jul | 61%; dual fuel 77% |
| Gas steam | 19.6% (19.9%) | 15.5% Mar to 34.7% Aug | "Steam" 72% |
| Geothermal | 65.9% (64.6%) | 64.0% May to 73.4% Jan | no class shown |
| Conventional hydro | 34.4% (34.6%) | 31.2% Aug to 45.7% Jan | Hydro Intermittent 39% |
| Wind | 33.8% (34.3%) | 25.8% Jul to 43.6% Mar | onshore 41%; offshore 67% |
| Solar PV | 24.0% (23.2%) | 15.5% Jan to 32.1% Jul | tracking 8%; fixed 7% |
| 4-hour storage | n/a | n/a | 58% (10-hour 78%) |

- Sources — [EIA EPM Table 6.07.A](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_07_a), [Table 6.07.B](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_07_b), [PJM ELCC class ratings](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/2027-28-bra-elcc-class-ratings.pdf). 2026 values are preliminary, and the fleet-average CC and CT figures include old units.
- New units beat fleet averages. Wind built in 2024 ran 37.1% in calendar 2025 against 34% for the 1998–2024 fleet — [LBNL Land-Based Wind 2026 Edition](https://emp.lbl.gov/sites/default/files/2026-08/FIGURE%20FILE_Land-Based%20Wind%20Energy%20Technology%20Update_2026%20Edition.pdf). The PJM monitor's economically dispatched new CC ran 67–68% and new CT 56–62% in H1 2025 and H1 2026, far above the EIA fleet CT figure — [IMM Q2 2026, Table 7-4](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf).

#### Gas: step-by-step build path
1. Secure equipment. GE Vernova sells firm orders and slot reservation agreements (SRAs); the company is now taking reservations for 2032 delivery — [Utility Dive, Oct. 29, 2026](https://www.utilitydive.com/news/ge-vernova-in-9b-deal-to-buy-high-voltage-manufacturer-as-gas-turbine-orde/873223/).
2. Convert slots to orders. In Q3 2026 GE signed 11 GW (8 GW SRAs, 3 GW orders), converted 13 GW of SRAs to orders, and shipped 5 GW — [GE Vernova 3Q26 8-K](https://www.sec.gov/Archives/edgar/data/0001996810/000199681026000162/gev3q2026form8-k10282026.pdf).
3. Lock the rest of the plant. "Even a secured turbine position now fixes only one line on the schedule"; transformers, switchgear and breakers follow separate and sometimes longer delivery curves, and owners ask EPCs to commit scarce craft labor before designs are complete — [POWER, Aug. 3, 2026](https://www.powermag.com/is-the-power-project-crunch-upending-the-owner-epc-model/).
4. Permit and approve. Dominion's 3-GW Cumberland Energy Center (two 2-on-1 CCs) won a county permit Oct. 20, 2026, still needs a state air permit and State Corporation Commission approval, and targets a 2029 construction start — [POWER, Oct. 21, 2026](https://www.powermag.com/virginia-officials-give-go-ahead-for-3-gw-dominion-energy-gas-fired-power-station/).
5. Cost structure. The monitor's EMAAC build-up (2028 dollars, for 2028/29) puts CC overnight cost at $1.91 billion, or $1,345/kW, of which plant-proper EPC is $1.61 billion, emission credits $105 million, electric interconnect $40 million and gas interconnect $28 million. The CT is $549 million, or $1,253/kW — [IMM Q2 2026, Table 7-18](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf).

#### Coal: how retirement and retention work
- Owners plan retirements, utilities take them through IRPs and state commissions, and RTOs study them. FPA Section 202(c) is a separate DOE power to order continued operation in an emergency; the Campbell order ran for an initial 90 days and was then extended repeatedly — [ArentFox Schiff on Michigan v. DOE, Sept. 16, 2026](https://www.afslaw.com/perspectives/energy-cleantech-counsel/dc-circuit-decision-emphasizes-limits-does-emergency-grid).
- At the 2027/28 PJM capacity price and 83% ELCC, a coal unit collects about $101,000/MW-year; the monitor says existing coal then needs a $41–44/MWh LMP to cover short-run costs and avoidable costs at 30–50% capacity factor — [IMM 2025, Table 7-42](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec7.pdf).

#### Nuclear: four distinct products
- **Existing fleet.** NEI 2024 cost data: $31.88/MWh for most multi-unit plants, $41.88 at single-unit Davis-Besse. All 16 PJM plants analyzed are expected to cover avoidable costs in 2026–2028 from energy forwards alone, with no capacity revenue or subsidy needed — [IMM Q2 2026, Tables 7-24, 7-29, 7-30](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf).
- **Uprates.** New turbines, steam generators and digital controls on existing reactors. Constellation's Google-backed 890 MW costs over $4.3 billion, or just over $4,800/kW — [Canary, Oct. 8, 2026](https://www.canarymedia.com/articles/nuclear/constellation-google-nuclear-uprates).
- **Restarts.** A shared template: PNNL-supported NRC environmental review, plus EDF (formerly LPO) financing, plus a long-term offtake. Duane Arnold (615 MW) has a $1.9 billion loan and a 25-year Google PPA, targeting Q1 2029 — [POWER, Sept. 2026](https://www.powermag.com/nuclear-plant-restarts-show-what-government-can-do-with-a-clear-mandate/), [POWER, Sept. 8, 2026](https://www.powermag.com/doe-closes-1-9-billion-loan-to-restart-duane-arnold-nuclear-plant/).
- **New build.** Paths are Part 50/52, the new Part 53, proposed Part 57 for microreactors, and a new expedited NRC path for designs already authorized by DOE or the War Department. Review targets on that path are about 18 months for first-of-a-kind and 12 for nth-of-a-kind — [ANS, Oct. 22, 2026](https://www.ans.org/news/2026-10-22/article-8512/nrc-finalizes-rule-on-licensing-reactors-with-prior-doe-or-dod-authorization/).

#### Solar, wind, hydro, geothermal: what drives each
- **Solar.** 2025 plants cost $1.69/WAC ($1.31/WDC), up 2% from 2024 and down 72% from 2010; average size 127 MWAC; capacity factors range 16–33% by region; 92% of new projects use single-axis tracking — [LBNL 2026 Edition](https://emp.lbl.gov/sites/default/files/2026-10/Utility%20Scale%20Solar%202026%20Edition%20Slides.pdf).
- **Solar + battery.** Hybrid adder of $0.97/WAC-PV, equal to $24/MWh after tax credits; idealized battery operation roughly doubles solar's market value from $41 to $79/MWh in 2025 — [LBNL 2026 Edition](https://emp.lbl.gov/sites/default/files/2026-10/Utility%20Scale%20Solar%202026%20Edition%20Slides.pdf). Over 16% of 2026 solar additions through September are co-located with batteries, with plans rising above 30% for 2027–28 — [EIA, Oct. 30, 2026](https://www.eia.gov/todayinenergy/detail.php?id=68384).
- **Wind.** Value is regional: 2025 wholesale market value ranged from $15/MWh in SPP to $69/MWh in ISO-NE, and LCOE for 2024–25 plants was lowest in ERCOT and highest in PJM — [LBNL Wind 2026 Edition, pp.63, 68](https://emp.lbl.gov/sites/default/files/2026-08/FIGURE%20FILE_Land-Based%20Wind%20Energy%20Technology%20Update_2026%20Edition.pdf).
- **Hydro.** Energy-limited and driven by precipitation and snowpack, which set annual output — [EIA, Apr. 14, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67444). FERC relicensing is the main regulatory event; of 167 projects due to start relicensing in 2018–2022, 155 had initiated it, and 670 MW across 129 projects had licenses but had not moved to construction — [DOE Hydropower Market Reports](https://www.energy.gov/eere/water/hydropower-market-reports). That DOE data is dated.
- **Geothermal.** Conventional plants tap natural reservoirs near tectonic boundaries; enhanced geothermal systems (EGS) use horizontal drilling and hydraulic stimulation to create reservoirs in hot dry rock — [EIA, Feb. 19, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67204). Superhot rock promises fewer wells per MW but is largely unproven — [Canary, Sept. 17, 2026](https://www.canarymedia.com/articles/geothermal/mazama-energy-raises-135m-oregon-geothermal). Drilling cost is the main lever; NREL updated its cost curves in 2025 using Fervo, Utah FORGE and Geysers results — [ThinkGeoEnergy](https://www.thinkgeoenergy.com/new-study-presents-updated-geothermal-drilling-cost-curves/).

#### Tax credit mechanics (current law)
- Wind and solar: Sections 45Y and 48E terminate for facilities placed in service after Dec. 31, 2027, but that limit applies only to facilities beginning construction after 12 months from enactment, which is July 4, 2026 — [P.L. 119-21, Secs. 70512–70513](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm).
- Beginning of construction now requires the physical work test; the 5% safe harbor is gone except as provided in Section 6 of the notice for small solar. The Continuity Safe Harbor allows four calendar years after the year construction began — [IRS Notice 2025-42](https://www.irs.gov/pub/irs-drop/n-25-42.pdf).
- For other zero-emission technologies, OBBBA set the 45Y "applicable year" at 2032 — [P.L. 119-21, Sec. 70512](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm). Lazard treats nuclear as credit-eligible if it begins construction in the window, and notes hydropower is also eligible — [Lazard p.7](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf).
- FEOC rules: a facility starting construction in 2026 needs a material assistance cost ratio of at least 40%, rising to 45% (2027), 50% (2028), 55% (2029), 60% after; storage starts at 55% in 2026 — [P.L. 119-21](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm). Foreign-control tests include a 25% single-owner stake, 40% aggregate ownership, and 15% of debt. Interim safe harbors are in [IRS Notice 2026-15](https://www.irs.gov/pub/irs-drop/n-26-15.pdf), and Treasury must issue safe harbor tables by Dec. 31, 2026 — [IRS Notice 2026-15](https://www.irs.gov/pub/irs-drop/n-26-15.pdf).

#### Tariff mechanics (current law, stacked layers)
- **Metals (Section 232).** 50% on steel, aluminum and copper products; 25% on derivatives; a temporary 15% band on a subset including "fixed industrial machinery and power equipment" — [Proclamation 11032, June 1, 2026](https://www.govinfo.gov/content/pkg/FR-2026-06-04/html/2026-11314.htm). The April overhaul followed a recommendation to apply duties to full customs value, effective Apr. 6, 2026, and sets a reduced-rate annex through Dec. 31, 2027 — [Proclamation 11021](https://www.govinfo.gov/content/pkg/FR-2026-04-09/html/2026-06960.htm).
- **Polysilicon (Section 232).** Minimum import prices of $21/kg polysilicon, $100/kg ingots and wafers, $0.22/W cells, $0.38/W modules; plus a 15% ad valorem duty on ingots and derivatives; both effective Dec. 4, 2026. Importers document at entry either that the first US arm's-length sale will be at or above the MIP, or that it falls under fixed terms in a contract signed before Aug. 6, 2026. Undocumented entries pay a specific tariff equal to the full MIP; documented entries with an entered value below the MIP pay the difference, and the text read does not exempt pre-existing contracts from that difference. Materially inaccurate documentation can bring a permanent import ban. For the 15% duty, Japan, Korea, Taiwan, Switzerland, Liechtenstein and EU goods are capped at 15% including the Column 1 rate, and UK goods pay 10%. The proclamation says it replaces the Section 201 safeguard that expired in February 2026 — [Proclamation 11052](https://www.govinfo.gov/content/pkg/FR-2026-08-11/html/2026-16400.htm). BIS added anti-stockpiling measures Sept. 24, 2026 — [BIS temporary final rule](https://www.govinfo.gov/content/pkg/FR-2026-09-24/html/2026-19537.htm).
- **Wind (Section 232).** Proclamation 11074, signed Oct. 22, 2026, finds a security threat but orders negotiations, not new duties, with an update within 180 days and alternative remedies possible. Components with significant steel, aluminum or copper already pay metals tariffs — [Proclamation 11074](https://www.govinfo.gov/content/pkg/FR-2026-10-28/html/2026-22049.htm).
- **Solar AD/CVD.** Final determinations on Cambodia, Malaysia, Thailand and Vietnam were published [Apr. 25, 2025](https://www.govinfo.gov/content/pkg/FR-2025-04-25/html/2025-07136.htm); final determinations on India, Indonesia and Laos on [Sept. 16, 2026](https://www.govinfo.gov/content/pkg/FR-2026-09-16/html/2026-18947.htm).
- **Broad tariffs.** IEEPA duties ended by [EO 14389, Feb. 20, 2026](https://www.govinfo.gov/content/pkg/FR-2026-02-25/html/2026-03832.htm), after a Supreme Court ruling that opened refund claims for energy projects — [POWER, Apr. 2, 2026](https://www.powermag.com/energy-projects-may-qualify-for-millions-in-refunds-revisiting-project-costs-after-ieepa/). A Section 122 surcharge of 10% for 150 days took effect Feb. 24, 2026 — [Proclamation](https://www.govinfo.gov/content/pkg/FR-2026-02-25/html/2026-03824.htm).

#### Worked example 1: CCGT cost per MWh (constructed for these notes; not market data; arithmetic checked by script)
Inputs from sources: heat rate 6,369 Btu/kWh and variable plus major-maintenance cost $3.52/MWh — [IMM Q2 2026, Table 7-3](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf); gas $3.45/MMBtu — [Lazard](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf). My assumptions: 10.5% fixed charge rate and $25/kW-year fixed O&M. Fuel is 6.369 × $3.45 = $21.97/MWh.

| Capex $/kW | CF | Fixed $/MWh | All-in $/MWh | Reading |
|---|---|---|---|---|
| 1,345 | 60% | 31.6 | 57.1 | Administrative CONE-style cost |
| 2,157 | 60% | 47.8 | 73.3 | BNEF 2025 average capex |
| 2,200 | 75% | 39.0 | 64.5 | High-load-factor contract |
| 2,200 | 60% | 48.7 | 74.2 | Base |
| 2,200 | 40% | 73.1 | 98.6 | Displaced by solar and batteries |
| 2,800 | 60% | 60.7 | 86.2 | Quote-level risk case |

Rules of thumb from this table: each $100/kW adds $2.0/MWh at 60% CF, and each $1/MMBtu adds $6.37/MWh. Moving from 60% to 40% CF costs more ($24/MWh) than moving capex from $2,200 to $2,800/kW ($12/MWh).

#### Worked example 2: does a new PJM CC clear on merchant revenue? (constructed; arithmetic checked by script)
- Monitor's levelized cost for a new CC: $222,790/MW-year at 12% IRR — [IMM 2025, Table 7-7](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec7.pdf). PJM-wide 2025 recovery was 80% — [Table 7-11](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec7.pdf). Capacity was 33% of CC net revenue — [IMM 2025 overview](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec7.pdf).
- That implies about $178,200/MW-year total: $58,800 capacity and $119,400 energy and ancillaries — computed from the [IMM 2025](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec7.pdf) figures above.
- Swap in the 2027/28 price: $333.44 × 365 × 74% = $90,100/MW-year, matching the monitor's $90,062 — [IMM 2025, Table 7-42](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec7.pdf). Total $209,500, or 94% of cost at the monitor's [$1,345/kW](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf).
- Rescale cost in proportion to a $2,200/kW build, which is crude because fixed O&M does not scale: $364,400/MW-year. Coverage falls to 57%. The $2,200/kW input rounds [BNEF's $2,157/kW](https://www.bloomberg.com/news/articles/2026-04-23/cost-to-build-natural-gas-fired-power-plant-surges-66-bnef-says); the scaling is my assumption.
- Even PJM's simulated uncollared 2028/29 price of [$554.72/MW-day](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf) gives $149,800 of capacity, $269,200 total, and 74% coverage.
- If energy margins held the H1 2026 gain of [76%](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf) for a full year, energy would be $210,200 and total $300,300, or 82% coverage. The 2026 scenario is illustrative because one half-year does not make an annual run rate.

#### Worked example 3: the same capacity price is worth very different amounts per MWh (constructed; arithmetic checked by script)
At $333.44/MW-day: CC at 74% ELCC earns $90,062/MW-year, or $17.1/MWh at 60% CF. Nuclear at 95% earns $115,620, or $14.4/MWh at 92% CF. Onshore wind at 41% earns $49,899, or $16.8/MWh at 34% CF. Tracking solar at 8% earns $9,736, or $4.6/MWh at 24% CF. A 4-hour battery at 58% earns $70,589/MW-year. ELCC inputs from [PJM](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/2027-28-bra-elcc-class-ratings.pdf).

#### Worked example 4: uprate cost (constructed; arithmetic checked by script)
$4,800/kW ([Canary](https://www.canarymedia.com/articles/nuclear/constellation-google-nuclear-uprates)) at 92% CF and an 8–10% fixed charge rate gives $48–60/MWh of capital cost. Adding fuel at about $8.9/MWh ($0.85/MMBtu × 10,450 Btu/kWh, both [Lazard p.27](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf)) gives about $57–69/MWh before any incremental O&M. That compares with a $175–255/MWh Lazard range for new nuclear.

### Inferences
- Utilization, not capex, is the most underrated gas variable. The capex headlines matter less than whether a 30-year CC keeps running at 60% once solar and storage arrive.
- At today's installed costs a pure merchant CC does not clear on PJM revenue even at uncollared prices, which fits the observed pattern: new gas goes to rate base or under long contracts, and merchant capital buys existing plants.
- Accreditation moves value between technologies as much as cost does. A 41% wind ELCC and an 8% solar ELCC are why wind's capacity revenue per MWh nearly matches a CC's while solar's is about a quarter of it.
- Nuclear's discount-rate sensitivity is why DOE lending at Treasury-plus spreads and hyperscaler PPAs matter more for reactors than regulatory reform.

### Gaps
- Lazard's capital costs for solar, offshore wind and geothermal, and the full bonus-adder treatment, were not extracted; subsidized ranges come from chart labels.
- I could not determine whether heavy-frame gas turbines, HRSGs or large transformers fall in the 15% "power equipment" band; annex product lists were not read.
- The percentage schedule in Section 45Y(d)(2) was not re-read. My understanding from prior knowledge is 100% for starts through 2033, then 80% and 40%, then zero.
- Actual BESS, EPC labor and pipeline lateral cost benchmarks by region were not found.

## 2. Who are the players, what are their incentives, and who pays whom?

### Takeaway
Three capital models now coexist: regulated utilities earning a return on rate base, independent power producers buying existing plants and selling to hyperscalers, and federal balance-sheet support for gas and nuclear. Consumers pay through rates and capacity charges, but hyperscalers increasingly underwrite specific assets, and states pay for clean attributes through RECs.

### Cited Findings

#### Scale of the fleet (EIA, end of August 2026, utility-scale net summer)
- 1,318.8 GW total: fossil 713.8 GW (gas 516.6, coal 167.8), renewables 427.9 (solar 168.1, wind 166.0), storage 77.2 (batteries 54.1, pumped hydro 23.1), nuclear 98.4 — [EIA Table 6.1](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_01), [Table 6.2.A](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_02_a). Small-scale solar adds an estimated 63.2 GW.
- Generation, Jan.–Aug. 2026, all sectors: 3,073 TWh. Gas 40.7%, nuclear 17.3%, coal 14.9%, utility solar 8.3%, hydro 5.9%; other renewables, mostly wind, 12.2% — [EIA Table 1.1](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_1_01) (shares computed).

#### Who pays whom

| Flow | Payer to payee | Dated evidence |
|---|---|---|
| Rate base | Retail customers pay utilities a regulated return, sometimes before completion | State commissions decide; North Carolina rejected Duke's $584M, 255-MW CT on Sept. 18, 2026 citing unreliable data center load — [Canary](https://www.canarymedia.com/articles/fossil-fuels/regulators-reject-duke-gas-plant-north-carolina) |
| Capacity | Load-serving entities pay cleared resources | PJM 2028/29: $16.4B at the $325/MW-day cap, about 6.8 GW short — [POWER](https://www.powermag.com/pjms-2028-2029-capacity-auction-falls-short-of-reliability-standard-for-second-straight-year/) |
| RECs | Compliance buyers pay renewables | RECs were 69% of solar total net revenue, 35% of onshore wind, 30% of offshore wind in PJM in 2025 — [IMM 2025](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec7.pdf) |
| Federal credit | Taxpayers subsidize cost of debt | Alliant: $5.1B at Treasury plus 37.5 bp; utility may draw up to 80% of incurred costs; up to $1.2B customer savings claimed over 30 years — [POWER](https://www.powermag.com/doe-closes-5-1b-loan-package-for-alliants-iowa-wisconsin-gas-power-and-battery-storage-buildout/) |
| 202(c) | Regional customers pay plant costs | Sierra Club tally about $552M as of Sept. 14, 2026; a Kentucky utility and the state AG are challenging cost allocation for Eddystone — [Canary](https://www.canarymedia.com/articles/fossil-fuels/trump-coal-plant-orders-retiring-map) |
| Lease buyouts | Treasury Judgment Fund pays offshore lessees | Nearly $4B agreed — [Canary, Sept. 18, 2026](https://www.canarymedia.com/articles/offshore-wind/revolution-installs-last-turbine-despite-trump); states claim misuse — [Canary, Sept. 23, 2026](https://www.canarymedia.com/articles/offshore-wind/new-york-california-fight-trump-offshore-wind-deals) |
| Corporate PPA | Hyperscalers pay generators | Constellation-Google 20-year deal for 890 MW; Fervo-Google 396 MW — [Canary](https://www.canarymedia.com/articles/nuclear/constellation-google-nuclear-uprates), [ThinkGeoEnergy](https://www.thinkgeoenergy.com/fervo-energy-signs-396-mw-geothermal-ppa-with-google-for-utah-data-center/) |

#### OEMs and suppliers
- The big three each project 23–30 GW/year by 2030: GE Vernova from about 20 to 30 GW; Siemens Energy from about 16 to 23; Mitsubishi almost doubling. Everyone else is 5 GW or less — [Dora Partners on Latitude, Oct. 29, 2026](https://www.latitudemedia.com/news/the-new-landscape-for-gas-turbines/). This is a consultant's estimate.
- Backlog estimates from the same source: GE Vernova about 53 GW firm plus 63 GW slots, Siemens Energy about 70 GW, Mitsubishi about 35 GW — [Latitude](https://www.latitudemedia.com/news/the-new-landscape-for-gas-turbines/). GE's firm figure was its Q2 number; see Q3 for the update.
- New entrants: Ansaldo returned to the US with eight AE64.3A units for a Texas data center project, first deliveries 2027, and said the 60-Hz market exceeded 61 GW in 2025 — [POWER, Sept. 1, 2026](https://www.powermag.com/ansaldo-us-gas-turbine-market-equipment-crunch/). FTAI, ProEnergy and Nova Power repurpose jet engines — [Latitude](https://www.latitudemedia.com/news/the-new-landscape-for-gas-turbines/).
- GE Vernova is buying Trench Group for $9B to bring bushings and instrument transformers in-house, citing lead times — [Utility Dive](https://www.utilitydive.com/news/ge-vernova-in-9b-deal-to-buy-high-voltage-manufacturer-as-gas-turbine-orde/873223/). Siemens Energy will rebrand as Omterra in stages; its Siemens brand license cost roughly €300M in the latest year and runs to 2030 — [POWER, July 16, 2026](https://www.powermag.com/siemens-energy-will-shed-the-siemens-name-rebrand-as-omterra/).
- First Solar is the domestic-content incumbent: Q3 2026 sales $1.23B, 58% gross margin, 44 GW backlog worth about $13.5B, recent US bookings at about $0.36/W — [pv magazine, Oct. 30, 2026](https://pv-magazine-usa.com/2026/10/30/first-solar-posts-58-gross-margin-in-q3-trims-2026-sales-guidance-amid-post-tariff-market-shift/).

#### IPPs and capital: buying beats building

| Deal (announced; closed) | Price | MW | $/kW |
|---|---|---|---|
| Constellation-Calpine (1/10/2025; 1/7/2026) | $26.6B | 27,000 | 985 |
| NRG-LS Power (5/12/2025; 1/30/2026) | $12.0B | 13,000 | 923 |
| Talen-Caithness/BlackRock (7/17/2025; 11/25/2025) | $3.5B | 2,941 | 1,190 |
| Talen-ECP (1/15/2026; 6/15/2026) | $3.45B | 2,600 | 1,327 |
| Vistra-Cogentrix (1/5/2026; open) | $4.0B | 5,500 | 727 |
| LS Power-Constellation divestiture (3/18/2026; open) | $5.0B | 4,400 | 1,142 |
| Blackstone-Hill Top (9/15/2025; open) | $1.0B | 620 | 1,613 |

- Source — [IMM Q2 2026, Table 7-19](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf). Average gas price paid: $554/kW (2023), $648 (2024), $1,138 (2025), $1,065 (2026) — [Table 7-20](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf). The monitor says recent deals for new CCs sit close to or above its project cost estimate — [IMM Q2 2026](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf).
- Hydro trades as flexibility: Hull Street Energy agreed to buy FirstLight USA, about 1,400 MW including the 1,168-MW Northfield Mountain pumped storage plant — [POWER, May 20, 2026](https://www.powermag.com/hull-street-energy-scales-hydro-footprint-with-acquisition-of-firstlight-usa/).

#### Federal actors
- DOE's Office of Energy Dominance Financing (EDF), formerly LPO, was given a $250B lending cap through 2028 and restructured or eliminated over $83B of about $104B inherited, cutting nearly $9.5B of wind and solar loans — [POWER, Sept. 2026](https://www.powermag.com/nuclear-plant-restarts-show-what-government-can-do-with-a-clear-mandate/). Utility Dive describes combined authority above $300B — [Utility Dive, Oct. 2026](https://www.utilitydive.com/news/doe-loans-constellation-alliant-nuclear-gas/873011/). The figures may measure different things.
- DOE's ARDP cost-shares demonstrations: X-energy about $2.2B total, TerraPower up to $2B — [Canary, Sept. 23, 2026](https://www.canarymedia.com/articles/nuclear/federal-funding-x-energy-small-nuclear-reactor). The Army's Janus program is $2.2B for over 20 commercial microreactors — [POWER, Aug. 26, 2026](https://www.powermag.com/u-s-army-mobilizes-2-2b-janus-program-to-deploy-more-than-20-commercial-microreactors/).
- Coal support: about $950M in DOE funds to 24 plants ($525M in September 2025, $425M in June 2026), per an EDF advocacy analysis — [Canary, Oct. 28, 2026](https://www.canarymedia.com/articles/fossil-fuels/trump-pro-coal-policies-costing-us). A February 2026 EO directs the War Department to seek long-term PPAs with coal plants — [EO of Feb. 11, 2026](https://www.govinfo.gov/content/pkg/FR-2026-02-17/html/2026-03156.htm).

#### Incentives worth naming
- Utilities earn on capital deployed, so they favor owned steel; critics say data center projections inflate the case, though that view comes from an EDF and CURE op-ed — [Utility Dive, Oct. 30, 2026](https://www.utilitydive.com/news/utilities-want-fossil-plants-more-expensive-clean-energy-regulators/833301/).
- GE Vernova says its turbine book is about 80% "traditional customers" and 20% data centers — [Utility Dive](https://www.utilitydive.com/news/ge-vernova-in-9b-deal-to-buy-high-voltage-manufacturer-as-gas-turbine-orde/873223/).
- PJM welcomes uprates at a premium price because "we need all the megawatts" — [Canary](https://www.canarymedia.com/articles/nuclear/constellation-google-nuclear-uprates).
- Offshore developers take buyouts to redeploy into faster assets such as gas and geothermal — [Canary, Sept. 23, 2026](https://www.canarymedia.com/articles/offshore-wind/new-york-california-fight-trump-offshore-wind-deals).

### Inferences
- At about $1,000–1,300/kW, existing gas is priced near half of a new CC's about $2,200/kW, so acquirers are buying already-permitted, already-interconnected megawatts. That arbitrage should narrow as scarcity gets priced in, though the 2026 average has not risen yet.
- Federal lending is shifting risk from equity to taxpayers in the same technologies, gas and nuclear, where IMM data show existing assets earning surpluses.
- Hyperscaler offtake works as a substitute for missing long-term price signals. A 20-year PPA does what a capped capacity market does not.

### Gaps
- Contract prices for hyperscaler nuclear and gas PPAs are undisclosed; I found no reliable $/MWh figures. Fervo also declines to disclose PPA terms — [Canary](https://www.canarymedia.com/articles/geothermal/global-first-next-gen-geothermal-fervo).
- I did not obtain FERC's cost-allocation orders for 202(c); ferc.gov was not reachable per sibling notes.
- US-only share of OEM backlog was not disclosed in the sources read.

## 3. What changed between 2024 and November 2026? Latest figures, rulings, auction results, prices and policy status

### Takeaway
Between 2024 and now, gas moved from cheapest-to-build to supply-constrained and expensive, coal retirements stalled by federal order until a court ruled the first order unlawful, wind and solar lost their long-run credits but kept a safe-harbor runway to about 2030, and nuclear moved from closures to restarts, uprates and a rewritten NRC rulebook. Actual 2026 additions are still overwhelmingly solar, storage and wind; the gas boom is in order books, and the nuclear boom in plans.

### Cited Findings

#### Scoreboard

| Metric | Earlier | Latest | Source |
|---|---|---|---|
| Lazard CC LCOE average | $78 (2025) | $90 (July 2026) | [Lazard p.12](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf) |
| Lazard solar / onshore wind average | up 18% / 11% YoY | $69 / $68 | [Lazard p.12](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf) |
| New CC capex (BNEF) | under $1,500/kW (2023) | $2,157/kW (2025) | [Bloomberg, Apr. 23, 2026](https://www.bloomberg.com/news/articles/2026-04-23/cost-to-build-natural-gas-fired-power-plant-surges-66-bnef-says) |
| GE gas under contract | 100 GW (Q1 2026) | 122 GW (Q3 2026) | [Turbomachinery](https://www.turbomachinerymag.com/view/ge-vernova-gas-turbine-backlog-hits-116-gw-as-power-orders-more-than-double), [Utility Dive](https://www.utilitydive.com/news/ge-vernova-in-9b-deal-to-buy-high-voltage-manufacturer-as-gas-turbine-orde/873223/) |
| PJM capacity price | $28.92 (2024/25) | $325 cap (2028/29) | [PJM BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf) |
| Coal retired | 13.7 GW (2022) | 2.6 GW (2025) | [EIA, Apr. 13, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67427) |
| Capacity added | 53 GW (2025) | 86 GW planned for 2026 | [EIA, Feb. 20, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67205) |

#### Current status: what is actually being built (EIA, data through August 2026)
- Additions Jan.–Aug. 2026: solar PV 14.7 GW, batteries 10.8, onshore wind 6.2, offshore wind 0.8, gas 2.9 (CT 1.7, CC 0.9, engines 0.3), about 35.4 GW total. Gas is about 8% — [EIA Table 6.3](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_03) (aggregated).
- Past 12 months net change: solar +27.1 GW, batteries +17.6, wind +10.0, gas +5.3, coal −2.7. Planned next 12 months: solar 44.6, batteries 23.7, wind 8.3, gas 7.2 additions, against 9.3 GW of reductions (gas steam 5.3, coal 3.6) — [EIA Table 6.1](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_01).
- Planned gas by year (owner-reported, mixed status): CC 3.8 GW (2027), 9.2 (2028), 8.8 (2029), 16.9 (2030); CT 6.8, 7.2, 5.7, 0.4 — [EIA Table 6.5](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_05) (aggregated).
- Generation Jan.–Aug. 2026 vs 2025: coal −8.7%, gas +2.6%, nuclear +1.3%, hydro +4.2%, utility solar +20.0%, other renewables +6.8%, total +2.4% — [EIA Table 1.1](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_1_01) (computed).
- Full-year 2025: total 4,425 TWh (+2.7%), coal 735 TWh (+12.7%), gas 1,811 TWh (−3.1%), utility solar 300 TWh (+36.6%) — [EIA Table 1.1](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_1_01) (computed).
- EIA forecasts Henry Hub at $3.16/MMBtu in 2027, down 9% from 2026, and wholesale power averaging $52/MWh in 2026 (+11%) then $49 in 2027. PJM rises 41% and Mid-Columbia falls 23% in 2026 — [STEO, Oct. 2026](https://www.eia.gov/outlooks/steo/archives/oct26.pdf). Henry Hub averaged $2.93 in June–August 2026, 6% below last summer, despite the hottest July on record — [EIA, Sept. 25, 2026](https://www.eia.gov/todayinenergy/detail.php?id=68204).

#### Current status: gas and turbines
- GE Vernova at Q3 2026 (reported Oct. 28): equipment backlog 64 GW, up from 53; slot reservations 58 GW, down from 63 after 13 GW converted; 122 GW combined; targets at least 130 GW by year-end; output 20 GW annualized in Q3 2026, 24 GW in 2028 — [GE Vernova 8-K](https://www.sec.gov/Archives/edgar/data/0001996810/000199681026000162/gev3q2026form8-k10282026.pdf). The 30-GW target for 2030 was stated in July — [Turbomachinery, July 23, 2026](https://www.turbomachinerymag.com/view/ge-vernova-gas-turbine-backlog-hits-116-gw-as-power-orders-more-than-double).
- Momentum slowed: +6 GW in Q3 after double-digit quarters. Strazik expects 2027 quarters to "feel like 3Q and 4Q" of 2026, and William Blair reports "no slot exits" and calls it "normalization, not a peak" — [Utility Dive](https://www.utilitydive.com/news/ge-vernova-in-9b-deal-to-buy-high-voltage-manufacturer-as-gas-turbine-orde/873223/).
- Pricing: Q3 order pricing was over 20% above Q4 2025, full-year 2026 order pricing is on track for +50%, but per-kW pricing should dip next quarter on fewer aeroderivatives and more 50-Hz units — [Utility Dive](https://www.utilitydive.com/news/ge-vernova-in-9b-deal-to-buy-high-voltage-manufacturer-as-gas-turbine-orde/873223/).
- Market estimate: about 126–132 GW of global orders in 2026, deliveries sold out to 2030–2032, and 20–35 MW units at $1,900–2,500/kW against $400–500 not long ago — [Dora Partners on Latitude](https://www.latitudemedia.com/news/the-new-landscape-for-gas-turbines/). GridLab, Energy Futures Group and Halcyon find recent CCs at about $2,000/kW against $1,116–1,427/kW for plants finishing in 2026–27 — [APPA summary](https://www.publicpower.org/periodical/article/new-report-finds-rising-cost-new-gas-plants-outpacing-planning-assumptions).
- Build time is also worsening: BNEF-derived figures cite +66% cost and +23% time between 2023 and 2025, and 24 GW of utility gas plans in 2025, though this comes through an advocacy op-ed — [Utility Dive, Oct. 30, 2026](https://www.utilitydive.com/news/utilities-want-fossil-plants-more-expensive-clean-energy-regulators/833301/).
- Regulated approvals are mixed. Alliant closed $5.1B on Oct. 28 for about 1.5–1.6 GW of gas, 240 MW of upgrades and 1 GW of batteries — [POWER](https://www.powermag.com/doe-closes-5-1b-loan-package-for-alliants-iowa-wisconsin-gas-power-and-battery-storage-buildout/). North Carolina rejected Duke's CT on Sept. 18 — [Canary](https://www.canarymedia.com/articles/fossil-fuels/regulators-reject-duke-gas-plant-north-carolina).
- PJM generator economics surged. H1 2026 energy net revenue rose 108% for a new CT, 76% CC, 125% coal, 40% nuclear, 25% onshore wind, 40% offshore wind, 13% solar — [IMM Q2 2026](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf).

#### Current status: coal
- Seven plants are under stay-open orders as of Sept. 14, 2026: Campbell (MI), Eddystone (PA, oil/gas), Schahfer and Culley (IN), Centralia (WA), Craig 1 (CO), Stanton 1 (FL, June 2026) — [Canary](https://www.canarymedia.com/articles/fossil-fuels/trump-coal-plant-orders-retiring-map). POWER counted 43 total 202(c) orders by Apr. 2, 2026, including weather events — [POWER log](https://www.powermag.com/doe-has-issued-more-than-40-section-202c-emergency-orders-since-may-2025-heres-an-updated-log).
- **Sept. 11, 2026:** the D.C. Circuit in *Michigan v. DOE* vacated the May 2025 Campbell order, reading 202(c) as a last-resort backstop rather than a parallel planning process, and required DOE to define the emergency's severity, timing and location — [ArentFox Schiff](https://www.afslaw.com/perspectives/energy-cleantech-counsel/dc-circuit-decision-emphasizes-limits-does-emergency-grid), [POWER](https://www.powermag.com/court-rules-against-trump-order-to-keep-michigan-coal-fired-plant-operating/). The decision reaches only the first order, the plant keeps running — [Canary](https://www.canarymedia.com/articles/fossil-fuels/trump-coal-plant-orders-retiring-map), and DOE has continued issuing orders — [Canary, Oct. 28, 2026](https://www.canarymedia.com/articles/fossil-fuels/trump-pro-coal-policies-costing-us).
- Costs: Campbell exceeded $248M by June 2026, about $642,000/day — [Earthjustice](https://earthjustice.org/press/2026/trump-administration-loses-first-court-case-challenging-doe-orders-for-coal-plants). EDF estimates up to $593M across six coal plants through June, and Sierra Club about $552M through Sept. 14 — [Canary](https://www.canarymedia.com/articles/fossil-fuels/trump-pro-coal-policies-costing-us). DOE says the program saves about $50B in avoided new build — [Canary](https://www.canarymedia.com/articles/fossil-fuels/trump-pro-coal-policies-costing-us).
- EIA's 2026 retirements: net coal capacity is down 0.8 GW year to date. Filed plans show 3.6 GW more in 2026, then 6.2 GW (2027), 12.1 GW (2028), 3.3 GW (2029), 3.5 GW (2030) — [EIA Table 6.1](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_01), [Table 6.6](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_06) (aggregated). The next scheduled are Sherco 1 and Comanche 2 in December 2026 — [Canary](https://www.canarymedia.com/articles/fossil-fuels/trump-coal-plant-orders-retiring-map). Large 2028 entries include Rockport 1–2 (1,300 MW each) and Cumberland 1 (1,239 MW) — [EIA Table 6.6](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_06).
- Rules: EPA finalized partial repeal of the Carbon Pollution Standards on [Sept. 17, 2026](https://www.govinfo.gov/content/pkg/FR-2026-09-17/html/2026-19071.htm); the 2024 mercury and toxics update was rescinded in [February 2026](https://www.govinfo.gov/content/pkg/FR-2026-02-24/html/2026-03638.htm) (title confirmed; rescission as described by [Canary](https://www.canarymedia.com/articles/fossil-fuels/trump-pro-coal-policies-costing-us)). Steam-electric effluent deadlines were extended — [FR, Dec. 31, 2025](https://www.govinfo.gov/content/pkg/FR-2025-12-31/html/2025-24102.htm). EDF counts 90 of 184 operating coal plants as receiving some federal support, including 70 Clean Air Act exemptions — [Canary](https://www.canarymedia.com/articles/fossil-fuels/trump-pro-coal-policies-costing-us).
- New coal: DOE gave $18.5M to the 1.6-GW TerraSpark FEED study in West Virginia, a 2030 target from a $350M program, and it is not a committed project — [POWER, June 16, 2026](https://www.powermag.com/a-new-coal-plant-in-the-u-s-once-unthinkable-now-a-strong-maybe/).

#### Current status: nuclear
- **Palisades:** fuel loading of 204 assemblies began Aug. 30, 2026, the first such reload after decommissioning status — [POWER](https://www.powermag.com/nuclear-plant-restarts-show-what-government-can-do-with-a-clear-mandate/). It stopped Sept. 21 when an assembly tilted — [WNN, Oct. 26, 2026](https://www.world-nuclear-news.org/articles/tilted-fuel-assembly-retrieved-from-palisades-plant). NRC approved a one-time exigent amendment, and the assembly is now in the spent fuel pool; fuel loading, testing and inspections remain — [ANS, Oct. 16, 2026](https://www.ans.org/news/2026-10-16/article-8495/nrc-allows-alternate-approach-to-removing-tilted-fuel-assembly-at-palisades/), [WNN](https://www.world-nuclear-news.org/articles/tilted-fuel-assembly-retrieved-from-palisades-plant). No return-to-service date was found.
- **Crane:** 2027 target per Constellation's August 2026 call; NRC approved the fuel license amendment; draft EA issued June 9, 2026 with no significant impact; $1B DOE loan — [POWER](https://www.powermag.com/nuclear-plant-restarts-show-what-government-can-do-with-a-clear-mandate/). Budget $1.6B — [Canary](https://www.canarymedia.com/articles/nuclear/constellation-google-nuclear-uprates).
- **Duane Arnold:** draft EA Aug. 3, 2026; $1.9B loan closed Sept. 2026; Q1 2029 — [POWER](https://www.powermag.com/doe-closes-1-9-billion-loan-to-restart-duane-arnold-nuclear-plant/).
- **Uprates:** Constellation-Amazon 190 MW at Calvert Cliffs (Sept. 30); Constellation-Google 890 MW (Oct. 6); DOE conditional $5B for 1.1 GW at 15 reactors at eight plants (Oct. 27) — [Canary, Oct. 28, 2026](https://www.canarymedia.com/articles/nuclear/doe-5b-loan-constellation-energy). Vistra conditional $4.2B, 433 MW plus life extension at Beaver Valley, Davis-Besse and Perry — [POWER, Oct. 5, 2026](https://www.powermag.com/vistra-in-line-for-doe-loan-package-to-uprate-nuclear-plants-in-ohio-and-pennsylvania/). Georgia Power-Google 96 MW — [Canary](https://www.canarymedia.com/articles/nuclear/constellation-google-nuclear-uprates). DOE's goal is 5 GW of uprates and restarts by 2029, and Secretary Wright says 95% is identified — [Utility Dive](https://www.utilitydive.com/news/doe-loans-constellation-alliant-nuclear-gas/873011/), [Canary](https://www.canarymedia.com/articles/nuclear/constellation-google-nuclear-uprates). Constellation says the commitment is not a final decision to proceed — [Canary](https://www.canarymedia.com/articles/nuclear/doe-5b-loan-constellation-energy).
- **NRC rulebook (final):** Part 53, published [Mar. 30, 2026](https://www.govinfo.gov/content/pkg/FR-2026-03-30/html/2026-06048.htm), effective Apr. 29; mandatory hearing flexibility [Apr. 15](https://www.govinfo.gov/content/pkg/FR-2026-04-15/html/2026-07301.htm); new-reactor generic EIS [Apr. 24](https://www.govinfo.gov/content/pkg/FR-2026-04-24/html/2026-08015.htm); DOE/War Department design reviews [Oct. 26](https://www.govinfo.gov/content/pkg/FR-2026-10-26/html/2026-21801.htm), effective Nov. 25; contested hearings in 18, 12 or 6 months, finalized Oct. 30 — [ANS](https://www.ans.org/news/2026-10-30/article-8546/nrc-finalizes-rule-setting-time-limits-for-contested-hearings/).
- **NRC rulebook (proposed):** Part 57 microreactors [May 1](https://www.govinfo.gov/content/pkg/FR-2026-05-01/html/2026-08550.htm); radiation protection replacing ALARA [July 15](https://www.govinfo.gov/content/pkg/FR-2026-07-15/html/2026-14208.htm); reactor licensing modernization [July 16](https://www.govinfo.gov/content/pkg/FR-2026-07-16/html/2026-14341.htm); regulatory enhancements [Sept. 24](https://www.govinfo.gov/content/pkg/FR-2026-09-24/html/2026-19568.htm). EO 14300 gave NRC 18 months from May 23, 2025 and set 18-month new-reactor and 12-month continued-operation deadlines — [POWER](https://www.powermag.com/how-trumps-eo-14300-is-reshaping-nrc-nuclear-licensing-and-regulation/).
- **AP1000:** NRC approved renewal and update of the design certification, valid through 2066, with Vogtle-4 as the reference plant. It is a direct final rule effective Dec. 28 absent significant adverse comment, with comments due Nov. 13 — [ANS, Oct. 16, 2026](https://www.ans.org/news/2026-10-16/article-8493/nrc-oks-westinghouse-ap1000-design-certification-revision-renewal/).
- **Test reactors:** five DOE pilot reactors reached criticality by Aug. 5, 2026 (Antares June 4, Valar June 18, Deployable June 30, Oklo Groves Aug. 5 among them). Groves is authorized up to 100 watts-electric — [POWER, Aug. 6, 2026](https://www.powermag.com/oklos-groves-becomes-fifth-doe-pilot-reactor-to-reach-criticality-first-on-private-land/).
- **New projects:** only TerraPower and Kairos held NRC construction permits as of Sept. 23, 2026, per Canary; X-energy expects its permit in early 2027, Dow FID no earlier than 2028, and its cost estimate is still the 2023 $4.75–5.75B — [Canary](https://www.canarymedia.com/articles/nuclear/federal-funding-x-energy-small-nuclear-reactor). AEP, Amazon and X-energy plan 12 Xe-100s at a former Indiana coal site, subject to FID — [WNN](https://www.world-nuclear-news.org/articles/aep-amazon-and-x-energy-plan-12-smr-plant). The Nuclear Company proposes six AP1000s in Kentucky and is project manager for finishing V.C. Summer via a Brookfield venture — [WNN](https://www.world-nuclear-news.org/articles/nuclear-company-proposes-66-gw-kentucky-project). BWRX-300 deliveries: Ontario 2030, TVA 2032 — [Utility Dive, Oct. 30, 2026](https://www.utilitydive.com/news/hitachi-sees-rise-in-nuclear-revenue-as-smr-delivery-date-approaches/873327/).

#### Current status: offshore wind
- US offshore capacity is 971 MW at end of August, +800 MW year to date, with 3.4 GW planned in the next 12 months — [EIA Table 6.1](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_01).
- Completed: South Fork, Vineyard Wind 1, and Revolution Wind (65th turbine in September, 704 MW, $6.2B). CVOW (2.6 GW) delivering since March and finishing 2027; Empire and Sunrise fully operational in 2027 — [Canary, Sept. 18, 2026](https://www.canarymedia.com/articles/offshore-wind/revolution-installs-last-turbine-despite-trump).
- New front: remand of existing permits. Interior moved Oct. 9 to remand Revolution's COP before Judge Lamberth — [Canary, Oct. 13, 2026](https://www.canarymedia.com/articles/offshore-wind/trump-reevaluate-permit-revolution-wind-orsted). DOJ sought the same for New England Wind (2 GW) on Oct. 20, and for Maryland Offshore Wind (1.7 GW) — [Canary, Oct. 21, 2026](https://www.canarymedia.com/articles/offshore-wind/trump-admin-another-attack-offshore-wind).
- Lease buyouts total nearly $4B. New York and seven states, and separately California, sued in September over deals including Bluepoint ($765M lease) — [Canary, Sept. 23, 2026](https://www.canarymedia.com/articles/offshore-wind/new-york-california-fight-trump-offshore-wind-deals).
- A bipartisan Senate permitting bill (Lee, Capito, Whitehouse, Heinrich) is at risk over these actions — [Canary, Oct. 23, 2026](https://www.canarymedia.com/articles/politics/permitting-bill-offshore-wind).
- ISO-NE wind output in the first nine months of 2026 ran 68% above 2025, on capacity up 47% to 2.5 GW — [EIA, Oct. 14, 2026](https://www.eia.gov/todayinenergy/detail.php?id=68304).

#### Current status: onshore wind, solar, storage, geothermal, hydro
- **Onshore wind:** 165.1 GW, +6.2 GW year to date — [EIA Table 6.1](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_01). SunZia (3,650 MW net summer, 916 turbines, New Mexico) was slated for commercial operation in June 2026, more than three times the next-largest US wind farm — [EIA, June 12, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67766). Wind onshore orders rose in North America and GE's wind segment turned a Q3 profit — [Utility Dive](https://www.utilitydive.com/news/ge-vernova-in-9b-deal-to-buy-high-voltage-manufacturer-as-gas-turbine-orde/873223/). Reports say federal agencies have blocked about 165 wind projects, with the Pentagon a bottleneck — [POWER, June 2, 2026](https://www.powermag.com/contrasting-trumps-campaign-against-wind-energy-with-promotion-of-oil-and-gas-lng-and-nuclear/); that source is an opinion-style secondary summary.
- **Solar:** utility capacity 168.1 GW, plus 14.7 GW year to date — [EIA Table 6.1](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_01). PPAs have typically run $25–35/MWh in CAISO and the non-ISO West and $45–80 elsewhere since 2022; market value rose 32% to $41/MWh in 2025; solar queues fell 19% to 772 GW at end-2025 — [LBNL 2026 Edition](https://emp.lbl.gov/sites/default/files/2026-10/Utility%20Scale%20Solar%202026%20Edition%20Slides.pdf).
- **Solar equipment:** US-assembled modules at a $0.30/W median on July 9, 2026, with prices shaped by FEOC enforcement and a new tariff petition targeting South Korean manufacturing — [pv magazine/Anza](https://pv-magazine-usa.com/2026/07/10/u-s-assembled-module-prices-steady-at-0-30-w/). First Solar cut 2026 volume guidance to 16–17 GW and faces a "binary decision" on its 1.8-GW Malaysia factory — [pv magazine, Oct. 30, 2026](https://pv-magazine-usa.com/2026/10/30/first-solar-posts-58-gross-margin-in-q3-trims-2026-sales-guidance-amid-post-tariff-market-shift/).
- **Storage:** 54.1 GW at end of August, +10.8 GW year to date, 23.7 GW planned next 12 months — [EIA Table 6.1](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_01). Lazard's 4-hour LCOS rose sharply, reversing 2025 declines — [Lazard p.21](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf). LBNL's all-in hybrid battery capex rose to $413/kWh in 2025 — [LBNL](https://emp.lbl.gov/sites/default/files/2026-10/Utility%20Scale%20Solar%202026%20Edition%20Slides.pdf).
- **Geothermal:** Fervo's Cape Station began selling power in late September, and commercial operation of the first 33-MW unit, to Shell Energy, began around Oct. 1. Two more 33-MW units are due by Jan. 1, 2027, and the remaining 400 MW in 2028. Phase 1 is $7,000/kW and Phase 2 $5,500/kW — [Canary, Sept. 28, 2026](https://www.canarymedia.com/articles/geothermal/global-first-next-gen-geothermal-fervo). Fervo's May IPO raised about $1.9B, about $2.2B with the over-allotment — [ThinkGeoEnergy](https://www.thinkgeoenergy.com/rbc-sees-fervo-ipo-reshaping-geothermal-finance/). Google signed 396 MW for a potential Utah data center by June 2030, with an option for about 600 MW more — [ThinkGeoEnergy](https://www.thinkgeoenergy.com/fervo-energy-signs-396-mw-geothermal-ppa-with-google-for-utah-data-center/).
- **Geothermal land and policy:** average BLM bids rose from $5.57/acre (2020) to $50.74 (2025) and about $112 so far in 2026; the Oct. 20 Nevada sale raised $4.83M — [ThinkGeoEnergy](https://www.thinkgeoenergy.com/us-federal-geothermal-lease-bids-head-for-a-record-in-2026/). DOE selected 21 projects worth $99M for negotiation, not yet awards — [ThinkGeoEnergy](https://www.thinkgeoenergy.com/news-roundup-the-geothermal-projects-eligible-for-99m-funding-from-the-us-doe/). Total US capacity is 2.7 GW — [EIA Table 6.1](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_01).
- **Hydro:** generation is +4.2% year to date against a weak 2025; EIA expected 259 BkWh in 2026 as of April — [EIA, Apr. 14, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67444), [Table 1.1](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_1_01). Pipeline is thin: about 350 MW of conventional hydro planned through 2031, and 2.6 GW of pumped storage from one developer at "planned" status — [EIA Table 6.5](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_05).

#### History within the window (superseded baselines, context only)
- 2025 retirements: 12.3 GW planned, 4.6 GW actual, the least since 2008; coal 2.6 GW of an anticipated 8.0–8.5 GW, with 4.8 GW delayed and 1.1 GW cancelled — [EIA, Feb. 23, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67206), [EIA, Apr. 13, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67427).
- Offshore stop-work: Revolution in August 2025, vacated a month later; five projects on Dec. 22, 2025 (90 days), enjoined from January 2026 onward, including CVOW on Jan. 16 — [Canary](https://www.canarymedia.com/articles/offshore-wind/revolution-installs-last-turbine-despite-trump), [POWER, July 1, 2026](https://www.powermag.com/against-the-wind-inside-the-completion-of-americas-largest-offshore-wind-plant/). BNEF cut its 2035 US offshore forecast from 39 GW to 6 GW — [Canary](https://www.canarymedia.com/articles/offshore-wind/revolution-installs-last-turbine-despite-trump).
- Judge Saris vacated the Jan. 20, 2025 wind memorandum on Dec. 8, 2025 — [POWER](https://www.powermag.com/federal-court-strikes-down-trumps-wind-energy-moratorium/).
- July 4, 2025: OBBBA enacted — [P.L. 119-21](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm). July 4, 2026: wind and solar construction-start deadline passed. EO 14300 signed May 23, 2025 — [POWER](https://www.powermag.com/how-trumps-eo-14300-is-reshaping-nrc-nuclear-licensing-and-regulation/).
- Palisades loan guarantee of up to $1.52B closed September 2024 — [POWER](https://www.powermag.com/nuclear-plant-restarts-show-what-government-can-do-with-a-clear-mandate/).

### Inferences
- The 2026 story has two time scales. Today's megawatts are solar, batteries and wind, because they were safe-harbored and have short build cycles. The 2028–2031 pipeline is where gas appears.
- About 59 GW of planned US gas for 2027–2030 in EIA data is small against GE's 122 GW global book alone, so either much of the OEM book is non-US, or US plans lag orders, or both.
- The Sept. 11 ruling did not stop the orders but raised the evidentiary bar, so the next test is a court ruling on renewals built on the same facts.
- Coal's 2025 rebound was gas-price and demand-driven and has partly reversed in 2026, so retirement delays keep capacity on the system without implying energy growth.

### Gaps
- Whether DOE sought rehearing or certiorari in *Michigan v. DOE*, and the latest renewal dates, could not be confirmed.
- Palisades' restart date is not public in the sources read.
- I could not confirm the Supreme Court case name or date from primary text, or what followed the Section 122 surcharge after about July 23–24, 2026 (150 days, my arithmetic).
- The USITC final injury outcome for India, Indonesia and Laos was not confirmed, nor were final duty rates extracted.
- Fervo's IPO date, price and ticker were not confirmed from a primary filing.
- Canary's "$2 billion project" description of Cape Station does not reconcile with $7,000/kW for Phase 1 and $5,500/kW for 400 MW of Phase 2, which alone is $2.2B.
- CVOW's current all-in cost was not obtained; POWER gave only the $8B preliminary 2019 estimate in what I read.
- SEIA, ACP and LevelTen Q3 2026 figures were unavailable.

## 4. What are the live disagreements, and what is the strongest evidence on each side?

### Takeaway
Most disputes come down to two questions: how durable is load growth, and what counts as cost. The strongest evidence usually favors incumbents on near-term firmness and favors renewables and storage on near-term cost and speed, while the courts and state regulators are becoming the real arbiters.

### Cited Findings

#### 1. Is the gas turbine cycle a durable supercycle or a bubble?
- Durable: slot book at 122 GW, reservations out to 2032, "no slot exits," about 80% traditional customers rather than data centers — [Utility Dive](https://www.utilitydive.com/news/ge-vernova-in-9b-deal-to-buy-high-voltage-manufacturer-as-gas-turbine-orde/873223/). OEM expansion looks disciplined rather than speculative: about 45–100% by 2030, mostly inside existing footprints in GE's case — [Latitude](https://www.latitudemedia.com/news/the-new-landscape-for-gas-turbines/), [Turbomachinery](https://www.turbomachinerymag.com/view/ge-vernova-gas-turbine-backlog-hits-116-gw-as-power-orders-more-than-double).
- Peak: net additions slowed to 6 GW; management guides 2027 to the slower pace; Jefferies calls it "soft guidance" — [Utility Dive](https://www.utilitydive.com/news/ge-vernova-in-9b-deal-to-buy-high-voltage-manufacturer-as-gas-turbine-orde/873223/). Dora's Brough says small-recip orders are the first to go if "the bubble pops," and expects today's pricing to come down over time — [Latitude](https://www.latitudemedia.com/news/the-new-landscape-for-gas-turbines/).

#### 2. Is new gas still the cheapest firm power?
- Yes: Lazard calls CCGT "the lowest-cost dispatchable power in high-demand and low-cost-gas environments," and Henry Hub stays near $3 — [Lazard p.3](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf), [STEO](https://www.eia.gov/outlooks/steo/archives/oct26.pdf).
- No: Lazard's own capital range trails quotes; a 255-MW peaker at $584M is about $2,290/kW — [Canary](https://www.canarymedia.com/articles/fossil-fuels/regulators-reject-duke-gas-plant-north-carolina). GridLab argues public datasets understate market cost — [APPA](https://www.publicpower.org/periodical/article/new-report-finds-rising-cost-new-gas-plants-outpacing-planning-assumptions).

#### 3. Do renewables still win once firmed?
- Yes: Lazard adds each grid operator's own ELCC and Net CONE and finds renewables "broadly cost-competitive" with CCGT; chart labels show firming adders of about $8–33/MWh in its MISO, CAISO and SPP pages — [Lazard pp.3, 16–17](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf). LBNL finds solar's 2025 market value exceeded generation cost of 2024 plants — [LBNL](https://emp.lbl.gov/sites/default/files/2026-10/Utility%20Scale%20Solar%202026%20Edition%20Slides.pdf).
- Not clearly: in PJM, no theoretical new wind recovered levelized cost in 2025 in any zone, and solar's recovery depended on RECs at 69% of net revenue — [IMM 2025](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec7.pdf). Lazard's firming method prices capacity at administrative Net CONE, which understates firming cost if real new-entry cost is higher. That last point is my reading.

#### 4. Does 202(c) protect reliability or override planning?
- DOE: taking reliable generation offline "compromises energy reliability"; it projects $50B in avoided costs — [POWER](https://www.powermag.com/court-rules-against-trump-order-to-keep-michigan-coal-fired-plant-operating/), [Canary](https://www.canarymedia.com/articles/fossil-fuels/trump-pro-coal-policies-costing-us). DOE earlier cited OMS-MISO deficits of 1.4 GW in 2027, growing to 8.2 GW by 2030 — [POWER log](https://www.powermag.com/doe-has-issued-more-than-40-section-202c-emergency-orders-since-may-2025-heres-an-updated-log).
- Opponents: the D.C. Circuit held DOE's reading "invites frequent federal interventions" — [Earthjustice quoting the order](https://earthjustice.org/press/2026/trump-administration-loses-first-court-case-challenging-doe-orders-for-coal-plants). Schahfer's plant was partly broken when ordered, and CenterPoint asked not to renew Culley — [Canary](https://www.canarymedia.com/articles/fossil-fuels/trump-coal-plant-orders-retiring-map).

#### 5. Is coal competitive or a subsidized relic?
- Competitive: MISO's 2025 dark spread of $23/MWh beat the spark spread of $14, and the gap reached $530/MWh during Winter Storm Fern — [EIA, May 20, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67705). PJM's capacity price pays coal an 83% ELCC — [PJM](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/2027-28-bra-elcc-class-ratings.pdf).
- Relic: PJM's new coal LCOE is $230/MWh — [IMM 2025](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec7.pdf). Generation is down 8.7% year to date — [EIA Table 1.1](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_1_01). Coal's 2025 win in MISO was partly a gas-price effect, with gas prices there up 63% from 2024 to 2025 while coal rose 3% — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67705).

#### 6. Are NRC reforms transformative or marginal?
- Transformative: Part 53, hearing limits, faster design reviews. A proposed change gives developers more flexibility to alter designs during construction, which could avoid delays like those at Vogtle — [Canary, Sept. 30, 2026](https://www.canarymedia.com/articles/nuclear/wholesale-revision-us-nuclear-rules). AP1000 renewal took about six months — [ANS](https://www.ans.org/news/2026-10-16/article-8493/nrc-oks-westinghouse-ap1000-design-certification-revision-renewal/).
- Marginal: NRC estimates replacing ALARA saves $9.53M/year and the latest package $15.1–22.2M/year, "peanuts" next to multibillion-dollar plants, and Wood Mackenzie's Kleiman says neither is a game changer — [Canary](https://www.canarymedia.com/articles/nuclear/wholesale-revision-us-nuclear-rules). There are also independence concerns about relying on DOE and DoW authorizations, which Chairman Nieh addressed publicly — [ANS](https://www.ans.org/news/2026-10-22/article-8512/nrc-finalizes-rule-on-licensing-reactors-with-prior-doe-or-dod-authorization/). Cost overruns have longstanding non-regulatory roots, per [Eash-Gates et al. (2020), Joule](https://doi.org/10.1016/j.joule.2020.10.001) (citation confirmed; content not re-read).

#### 7. Are uprates cheap?
- Yes: fastest way to add firm clean power, and PJM wants it — [Canary](https://www.canarymedia.com/articles/nuclear/constellation-google-nuclear-uprates). My estimate is $57–69/MWh, a fraction of Lazard's new-nuclear range (Q1).
- No: at $4,800/kW the cost exceeds utility solar plus storage, a new CC, or Crane's $1.6B restart — [Canary](https://www.canarymedia.com/articles/nuclear/constellation-google-nuclear-uprates).

#### 8. Should federal credit go to assets already earning surpluses?
- For: EDF says lower borrowing costs flow to customers in the regulated Alliant case — [POWER](https://www.powermag.com/doe-closes-5-1b-loan-package-for-alliants-iowa-wisconsin-gas-power-and-battery-storage-buildout/).
- Against, by inference: the PJM nuclear plants I read in the monitor's table (the table was only partly read) show 2026 forward surpluses of about $21–61/MWh with no subsidy, and every plant analyzed shows a surplus — [IMM Q2 2026, Table 7-30](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf).

#### 9. Do tariffs build an industry or tax deployment?
- Build: US polysilicon share fell from 50% (2005) to under 2% (2024) — [Proclamation 11052](https://www.govinfo.gov/content/pkg/FR-2026-08-11/html/2026-16400.htm). The cell and wafer gap is the stated target.
- Tax: US-made modules are in short supply and small buyers paid premiums, reaching $0.56/W in one distributor's Q1 data, while a $0.38/W floor now applies above Anza's $0.30/W median — [pv magazine, June 30, 2026](https://pv-magazine-usa.com/2026/06/30/tariff-walls-and-domestic-constraints-squeeze-u-s-solar-buyers/), [pv magazine, July 10, 2026](https://pv-magazine-usa.com/2026/07/10/u-s-assembled-module-prices-steady-at-0-30-w/). Lazard names tariff pass-through as a driver of higher renewable LCOE — [Lazard p.3](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf). The biggest protected winner has a 58% gross margin — [pv magazine](https://pv-magazine-usa.com/2026/10/30/first-solar-posts-58-gross-margin-in-q3-trims-2026-sales-guidance-amid-post-tariff-market-shift/).

#### 10. Is offshore wind a security risk or a reliability asset?
- Risk: Proclamation 11074 cites radar clutter, cybersecurity and intermittency, and Interior cited national security for the December 2025 pause — [Proclamation 11074](https://www.govinfo.gov/content/pkg/FR-2026-10-28/html/2026-22049.htm), [POWER](https://www.powermag.com/contrasting-trumps-campaign-against-wind-energy-with-promotion-of-oil-and-gas-lng-and-nuclear/).
- Asset: PJM rates offshore wind at a 67% ELCC, above gas CTs — [PJM](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/2027-28-bra-elcc-class-ratings.pdf). Vineyard and South Fork performed during Winter Storm Fern, by Canary's account — [Canary](https://www.canarymedia.com/articles/offshore-wind/revolution-installs-last-turbine-despite-trump). Experts quoted by Canary warn that permit remands create uncertainty for all infrastructure, including operating projects — [Canary](https://www.canarymedia.com/articles/offshore-wind/trump-admin-another-attack-offshore-wind).

#### 11. Can enhanced geothermal reach gas parity?
- Yes: Phase 2 at $5,500/kW against $7,000/kW for Phase 1, record drilling, and Lazard's $67–111/MWh range. Flexible operation could add value — [Canary](https://www.canarymedia.com/articles/geothermal/global-first-next-gen-geothermal-fervo), [Ricks et al. (2024), Nature Energy](https://doi.org/10.1038/s41560-023-01437-y).
- Not yet: still about 2.5 times average gas capex at the Phase 2 number, and Mazama's CEO says superhot rock is "almost essential" for cost competitiveness — [Canary](https://www.canarymedia.com/articles/geothermal/global-first-next-gen-geothermal-fervo), [Canary](https://www.canarymedia.com/articles/geothermal/mazama-energy-raises-135m-oregon-geothermal).

#### 12. Does a capped capacity market deliver new supply?
- The cap protects consumers: PJM's collar avoided an estimated $13.3B in 2028/29 — [PJM BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf).
- It suppresses entry: only 524.7 MW of new or uprated supply cleared while the auction fell 6.8 GW short — [PJM BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf). The historical record also shows merchant CCs under-earned in many zones: 2012-vintage CCs earned a 14% IRR in BGE, 2% in ComEd, against 12% in CONE — [IMM Q2 2026, Table 7-16](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf).

### Inferences
- The gas debate and the renewables debate are the same debate about load certainty. If load shows up, firm capacity is underpriced; if not, 30-year assets strand on ratepayers. North Carolina's Duke order is the first clear signal that state commissions will price that risk.
- Permit remand is more consequential than any single offshore project, because it weakens the finality of a federal approval, which is what project finance lends against.

### Gaps
- No primary transcript of the D.C. Circuit opinion was read; quotes come via counsel and litigant summaries.
- Independent empirical evidence on the reliability contribution of 202(c) units in summer 2026 was not found.
- Energy Institute at Haas, RMI and Brattle positions on these questions were not read.

## 5. What do newcomers commonly get wrong?

### Takeaway
Most errors come from treating a planning number as a physical fact: an LCOE as a price, a slot as a plant, a plan as a project, a capacity factor as a capacity value, or a federal announcement as money spent.

### Cited Findings
- **LCOE is not a price or a value.** Solar's LCOE is $69 in Lazard, $61 in LBNL, and $124 in the PJM monitor's calculation, because capacity factor, life and return differ — [Lazard](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf), [LBNL](https://emp.lbl.gov/sites/default/files/2026-10/Utility%20Scale%20Solar%202026%20Edition%20Slides.pdf), [IMM 2025](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec7.pdf).
- **New-build cost is not the relevant comparison for an existing plant.** Existing gas CC runs at $32–51/MWh, nuclear $26–36, against new-build LCOEs several times higher — [Lazard p.11, p.28](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf).
- **Turbine price is not plant price.** The "$2,500/kW" headline refers to 20–35 MW units, not heavy-frame equipment or all-in plants — [Latitude](https://www.latitudemedia.com/news/the-new-landscape-for-gas-turbines/). EPC is about 84% of the monitor's CC cost, of which the turbine is only one part — [IMM Q2 2026, Table 7-18](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf).
- **Order price changes can be mix changes.** GE's +50% is affected by aeroderivatives; per-kW pricing will dip on 50-Hz mix — [Utility Dive](https://www.utilitydive.com/news/ge-vernova-in-9b-deal-to-buy-high-voltage-manufacturer-as-gas-turbine-orde/873223/).
- **A slot is not an order, and neither is a US plant.** GE's slots fell in Q3 because they converted, not because they cancelled, and the book is global — [GE Vernova 8-K](https://www.sec.gov/Archives/edgar/data/0001996810/000199681026000162/gev3q2026form8-k10282026.pdf), [Latitude](https://www.latitudemedia.com/news/the-new-landscape-for-gas-turbines/).
- **EIA "planned" is owner-reported.** Table 6.5 lists Fermi's four 1,117-MW units for 2031–32 and all of the 2.6 GW pumped storage at "planned" status with regulatory approvals not yet started. It also lists Campbell for November 2026 retirement while under federal order — [EIA Table 6.5](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_05), [Table 6.6](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_06).
- **Capacity factor is not capacity value.** Solar runs at 24% and gets an 8% PJM rating; offshore wind beats a gas CT — [EIA](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_07_b), [PJM](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/2027-28-bra-elcc-class-ratings.pdf). Gas is not 100% firm: PJM rates CCs 74%.
- **Nameplate is not net summer.** Fervo calls each Cape Station block 33 MW; EIA's Table 6.5 lists the units at 30 MW net summer. EIA's fleet tables use net summer capacity, while its battery articles often quote nameplate — [Canary](https://www.canarymedia.com/articles/geothermal/global-first-next-gen-geothermal-fervo), [EIA Table 6.5](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_05), [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67925).
- **Delayed retirement does not mean rising coal burn.** 2025 up 12.7%, 2026 year to date down 8.7% — [EIA Table 1.1](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_1_01).
- **"Tax credits are gone" is too blunt.** Construction started by July 4, 2026 can keep credits with four-year continuity, implying placed-in-service dates through 2030, and storage, geothermal, nuclear and hydro are not in the wind and solar termination — [Notice 2025-42](https://www.irs.gov/pub/irs-drop/n-25-42.pdf), [P.L. 119-21](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm).
- **A Section 232 finding is not automatically a tariff.** Proclamation 11074 orders negotiations; polysilicon got MIPs and duties, wind got neither yet — [Proclamation 11074](https://www.govinfo.gov/content/pkg/FR-2026-10-28/html/2026-22049.htm), [Proclamation 11052](https://www.govinfo.gov/content/pkg/FR-2026-08-11/html/2026-16400.htm).
- **A conditional commitment is not a loan.** Constellation stresses no final decision on any uprate; Alliant's loans are executed, but each advance has conditions — [Canary](https://www.canarymedia.com/articles/nuclear/doe-5b-loan-constellation-energy), [POWER](https://www.powermag.com/doe-closes-5-1b-loan-package-for-alliants-iowa-wisconsin-gas-power-and-battery-storage-buildout/). The same applies to DOE's $99M geothermal list — [ThinkGeoEnergy](https://www.thinkgeoenergy.com/news-roundup-the-geothermal-projects-eligible-for-99m-funding-from-the-us-doe/).
- **Criticality is not electricity.** Oklo's Groves is authorized to at most 100 We and is not planned to run at that level — [POWER](https://www.powermag.com/oklos-groves-becomes-fifth-doe-pilot-reactor-to-reach-criticality-first-on-private-land/).
- **A license action is not a restart.** Fuel reload at Palisades has already hit a stop — [WNN](https://www.world-nuclear-news.org/articles/tilted-fuel-assembly-retrieved-from-palisades-plant).
- **Fleet CF is not new-unit CF.** PJM's model CT runs near 60% in H1, against a 13.6% fleet average — [IMM Q2 2026](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf), [EIA](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_07_a).
- **Henry Hub is not a plant's fuel price.** EIA shows Fern-driven spikes that moved MISO power above $260/MWh for days, and Lazard flags pipeline deliverability as a limit on gas capacity value — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67705), [Lazard p.3](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf).
- **Offshore wind is not dead, and not healthy.** Three projects are complete and three more are building, yet new development has stopped — [Canary](https://www.canarymedia.com/articles/offshore-wind/revolution-installs-last-turbine-despite-trump).
- **The data center share of turbines is smaller than the narrative.** About 20% in GE's own book — [Utility Dive](https://www.utilitydive.com/news/ge-vernova-in-9b-deal-to-buy-high-voltage-manufacturer-as-gas-turbine-orde/873223/).

### Inferences
- A useful habit is to ask of any number: is it nameplate or accredited, global or US, order or shipped, planned or under construction, conditional or closed, levelized at what return, and existing or new?

### Gaps
- Electrek reported EIA saying renewables go from 37.7% to 40.4% of capacity over a year — [Electrek, Oct. 27, 2026](https://electrek.co/2026/10/27/renewables-to-reach-40-of-total-generating-capacity-beat-gas-within-a-year-eia/). EIA's Table 6.2.A gives 32.4% for utility-scale at end of August (computed), and I could not reconcile the two.
- EIA's hydro figures conflict: a Today in Energy item has 245 BkWh for 2025 above a 2024 record low, while EPM Table 1.1 shows 241.3 TWh in 2025 below 242.9 TWh in 2024. This likely reflects revisions and all-sector vs electric-power scope, but I could not confirm that.

## 6. Which leading indicators, data releases and calendar events do practitioners track?

### Takeaway
The best near-term signals are slot conversions and pricing at OEM earnings, EIA-860M status changes, forward spark spreads, 202(c) renewals, and FEOC and tariff implementation dates. The dated catalysts cluster in the next eight weeks, including Dec. 4 polysilicon duties, Dec. 22 PJM results, and the Dec. 31 FEOC tables.

### Cited Findings

#### Dated calendar

| Date | Event | Why it matters | Source |
|---|---|---|---|
| Nov. 13, 2026 | AP1000 design certification comment deadline | Significant adverse comment could disrupt the direct final rule | [ANS](https://www.ans.org/news/2026-10-16/article-8493/nrc-oks-westinghouse-ap1000-design-certification-revision-renewal/) |
| Nov. 17, 2026 | BLM Idaho geothermal lease sale | Land scarcity signal | [ThinkGeoEnergy](https://www.thinkgeoenergy.com/us-federal-geothermal-lease-bids-head-for-a-record-in-2026/) |
| About Nov. 23, 2026 | 18 months from EO 14300 (my arithmetic) | NRC final rule pace | [POWER](https://www.powermag.com/how-trumps-eo-14300-is-reshaping-nrc-nuclear-licensing-and-regulation/) |
| Nov. 25, 2026 | NRC DOE/DoW design review rule effective | Nth-of-a-kind path | [FR](https://www.govinfo.gov/content/pkg/FR-2026-10-26/html/2026-21801.htm) |
| Nov.–Dec. 2026 | Campbell order cycle; Sherco 1 and Comanche 2 planned retirements | First orders after the D.C. Circuit ruling | [Canary](https://www.canarymedia.com/articles/fossil-fuels/trump-coal-plant-orders-retiring-map), [EIA Table 6.6](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_06) |
| Dec. 4, 2026 | Polysilicon MIP and 15% duties take effect | Module floor at $0.38/W | [Proclamation 11052](https://www.govinfo.gov/content/pkg/FR-2026-08-11/html/2026-16400.htm) |
| Dec. 9–15; results Dec. 22, 2026 | PJM 2029/30 BRA | Does the cap bind again? Last collared auction | [PJM schedule](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.pdf) |
| Dec. 28, 2026 | AP1000 rule effective | Reference-plant standard | [ANS](https://www.ans.org/news/2026-10-16/article-8493/nrc-oks-westinghouse-ap1000-design-certification-revision-renewal/) |
| Dec. 31, 2026 | Treasury FEOC safe harbor tables due | Sets MACR calculations | [Notice 2026-15](https://www.irs.gov/pub/irs-drop/n-26-15.pdf) |
| Jan. 1, 2027 | Fervo target for two more 33-MW blocks | EGS repeatability | [Canary](https://www.canarymedia.com/articles/geothermal/global-first-next-gen-geothermal-fervo) |
| Early 2027 | X-energy Seadrift construction permit expected | First HTGR power reactor permit | [Canary](https://www.canarymedia.com/articles/nuclear/federal-funding-x-energy-small-nuclear-reactor) |
| Jan. 2027 (expected) | GE Vernova Q4 | 130 GW target and backlog above $200B | [Utility Dive](https://www.utilitydive.com/news/ge-vernova-in-9b-deal-to-buy-high-voltage-manufacturer-as-gas-turbine-orde/873223/) |
| About Apr. 20, 2027 | 180-day wind Section 232 update (my arithmetic) | Whether tariffs follow | [Proclamation 11074](https://www.govinfo.gov/content/pkg/FR-2026-10-28/html/2026-22049.htm) |
| 2027 | Crane restart target; Empire, Sunrise and CVOW completion | Firmness of 2027 supply | [POWER](https://www.powermag.com/nuclear-plant-restarts-show-what-government-can-do-with-a-clear-mandate/), [Canary](https://www.canarymedia.com/articles/offshore-wind/revolution-installs-last-turbine-despite-trump) |
| Dec. 31, 2027 | Placed-in-service cutoff for wind and solar without a pre-July 5, 2026 start; 15% metals annex ends | Cliff in late-stage development | [P.L. 119-21](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm), [Proclamation 11021](https://www.govinfo.gov/content/pkg/FR-2026-04-09/html/2026-06960.htm) |
| Q1 2029 | Duane Arnold target | Restart template | [POWER](https://www.powermag.com/doe-closes-1-9-billion-loan-to-restart-duane-arnold-nuclear-plant/) |
| End of 2030 (my reading) | Four-year continuity limit for 2026 construction starts | End of safe-harbored wind and solar | [Notice 2025-42](https://www.irs.gov/pub/irs-drop/n-25-42.pdf) |

#### Recurring releases
- **EIA Electric Power Monthly and Form 860M:** monthly, with a roughly two-month lag (August data is current now). Watch Tables 6.1, 6.3, 6.5 status codes and 6.6 — [EPM](https://www.eia.gov/electricity/monthly/).
- **EIA STEO:** monthly; the October inputs were finalized Oct. 1 — [STEO](https://www.eia.gov/outlooks/steo/archives/oct26.pdf). The November release date could not be confirmed.
- **EIA Today in Energy:** usually carries the annual additions and retirements outlooks in February and the battery and solar pieces midyear — [Feb. 20, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67205), [Aug. 7, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67925).
- **PJM IMM quarterly:** Section 7 has new-entrant net revenue, nuclear margins and the transaction table. Q2 published; January–September is the next — [IMM](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf).
- **Lazard LCOE+:** annual, July 2026 for v19 — [Lazard](https://www.lazard.com/research-insights/levelized-cost-of-energyplus-lcoeplus/).
- **LBNL:** Land-Based Wind (August 2026 files) and Utility-Scale Solar (October 2026 files) — [LBNL solar](https://emp.lbl.gov/utility-scale-solar), [LBNL wind](https://emp.lbl.gov/wind-technologies-market-report).
- **Federal Register:** agency-filtered lists catch NRC rules, proclamations, and AD/CVD actions quickly — [Federal Register](https://www.federalregister.gov/).
- **ThinkGeoEnergy and BLM:** lease-sale results — [ThinkGeoEnergy](https://www.thinkgeoenergy.com/us-federal-geothermal-lease-bids-head-for-a-record-in-2026/).

#### Indicators and what would change the view

| Indicator | Latest | Bullish for build-out if | Bearish if |
|---|---|---|---|
| GE gas GW under contract | 122 GW (Q3 2026) | at least 130 GW at year-end | Slot exits appear |
| Heavy-frame pricing, $/kW | +50% order pricing 2026 | Holds as mix normalizes | Falls on like-for-like basis |
| Existing gas deals, $/kW | $1,065 avg (2026) | Rises toward new-build | Falls with load doubts |
| PJM capacity | $325 at cap, 6.8 GW short | Cap binds and new supply rises | New supply stays near 0.5 GW |
| PJM CC net revenue coverage | 80% (2025) | Rises above 100% | Falls with gas or load |
| Henry Hub | $2.93 Jun–Aug; $3.16 2027 forecast | Stable near $3 | Spikes hit gas LCOE at $6.37/MWh per $1 |
| EIA 860M gas under construction | Mixed, with many "L" and "P" entries | Moves to U and V status | Slips right |
| Coal retirements vs plan | 2.6 GW (2025); 0.8 GW net YTD | n/a (policy-driven) | n/a |
| Solar/storage planned next 12 months | 44.6 / 23.7 GW | Realized at 80%+ | Slips on FEOC or tariffs |
| State commission gas decisions | NC denial Sept. 18 | Approvals with load tests | More denials |
| Remand rulings | Lamberth pending | Courts refuse remand | Remand granted |

Sources for the table's values appear in Q1 and Q3 above.

### Inferences
- The first real test of post-*Michigan v. DOE* 202(c) practice is what DOE writes in the next Campbell order and whether it adds evidence of specific emergency.
- If the Q4 GE print shows 130 GW with stable pricing, "normalization" holds. A miss with any slot exit would be the first hard evidence of a cycle top.
- The Dec. 22 PJM result is less informative on price, which is capped, than on the shortfall and new-entry volume.

### Gaps
- Exact Q3 earnings dates for Constellation, Vistra, Talen, NRG, Siemens Energy and Mitsubishi Heavy were not gathered, and those reports were not read.
- The exact next Campbell renewal date and whether DOE filed for rehearing could not be confirmed. A roughly 90-day cycle from August suggests mid-November, but that is my estimate.
- FERC's monthly Energy Infrastructure Update, NERC's next LTRA date, and NRC's rulemaking schedule were not retrieved.
