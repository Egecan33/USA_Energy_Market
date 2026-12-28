---
type: guide
title: Generation Technologies and Economics Field Guide
aliases: []
pillars: [generation]
tags: [pillar/generation]
status: draft
created: 2026-11-01
updated: 2026-12-28
as_of: 2026-11-01
sources: []
---

## The Short Version

- A power plant is a capital asset that earns an [[Inframarginal Rent|energy margin]], a capacity payment and sometimes a contract or tax credit. Technologies differ mainly in how much cost is sunk up front and how much firm value each MW earns. [[Levelized Cost of Energy|LCOE]] ranks cost at an assumed [[Capacity Factor|capacity factor]] and discount rate. [[Lazard]] itself calls it "a cost-focused benchmarking tool, and not a planning tool or total system-cost analysis" ([Lazard v19, July 2026, p.16](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf)).
- Today's megawatts and tomorrow's headlines are different fleets. From January through August 2026 the US added 35.4 GW: 14.7 GW of solar, 10.8 GW of batteries, 7.0 GW of wind and 2.9 GW of gas ([EIA Table 6.3](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_03), my aggregation). Of 63.5 GW of gas reported for 2027 onward, 9.4 GW is under construction and 37.3 GW has not started regulatory approval ([EIA Table 6.5](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_05), my aggregation).
- Gas went from cheapest to build to scarce. Lazard's average combined-cycle LCOE rose from $78 to $90/MWh in a year ([Lazard, p.13](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf)), [[BloombergNEF|BNEF]] put 2025 capex at $2,157/kW against under $1,500 in 2023 ([Bloomberg, Apr. 23, 2026](https://www.bloomberg.com/news/articles/2026-04-23/cost-to-build-natural-gas-fired-power-plant-surges-66-bnef-says)), and [[GE Vernova]] has 122 GW under contract and is selling 2032 slots ([Utility Dive, Oct. 29, 2026](https://www.utilitydive.com/news/ge-vernova-in-9b-deal-to-buy-high-voltage-manufacturer-as-gas-turbine-orde/873223/)).
- Utilization matters more than the capex headline. In Worked example 1, falling from a 60% to a 40% capacity factor adds as much cost per MWh as about $1,220/kW of extra capex.
- Capacity factor is not capacity value. For [[PJM Interconnection|PJM]]'s 2029/30 auction nuclear counts 96%, coal 84%, a gas [[Combined-Cycle Gas Turbine|combined cycle]] 75%, a gas turbine 59% (76% with [[Dual-Fuel Capability|dual fuel]]), [[Offshore Wind Power|offshore wind]] 65%, [[Onshore Wind Power|onshore wind]] 37%, a 4-hour battery 57% and [[Single-Axis Tracking|tracking solar]] 7% ([PJM ratings](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/29-30-bra-elcc-class-ratings.pdf)).
- Whether a new merchant combined cycle clears depends on the cost basis and the zone. At PJM's $325/MW-day cap and 2025 margins it covers 94% of the monitor's levelized cost on average, 135% in [[Dominion Energy|Dominion]] and 82% in [[Commonwealth Edison|ComEd]] (Worked example 3). New gas still arrives through [[Rate Base|rate base]], long contracts or federal loans, because one auction price does not finance a 30-year plant.
- Buying beats building. Gas plants traded at an average $1,065/kW in deals announced in 2026 ([IMM Q2 2026, Table 7-20](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf)), about half of BNEF's new-build figure, for megawatts already permitted, interconnected and running.
- Existing nuclear is the strongest franchise in the stack. All 16 PJM plants analyzed cover their avoidable costs from forward energy prices alone through 2028, and with capacity revenue their combined forward surplus sums to about $7.2 billion for 2026 ([IMM Q2 2026, Tables 7-29, 7-30](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf), sum is mine, forwards at June 30, 2026). New US nuclear costs $175-255/MWh ([Lazard, p.28](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf)), which is why capital is going to uprates and restarts first.
- Wind and solar credits now run on dated gates. A project had to [[Beginning of Construction|begin construction]] by [[Wind and Solar Construction-Start Deadline|July 4]], 2026 to escape the Dec. 31, 2027 placed-in-service cutoff ([P.L. 119-21](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm)), and safe-harbored projects get four calendar years to finish ([Notice 2025-42](https://www.irs.gov/pub/irs-drop/n-25-42.pdf)). Storage, geothermal, nuclear and hydro keep full credits for starts through 2033, then step down to zero after 2035 ([26 U.S.C. 45Y(d)](https://www.law.cornell.edu/uscode/text/26/45Y)).
- Trade rules now set equipment prices. From Dec. 4, 2026 imported modules face a $0.38/W [[Minimum Import Price|minimum import price]] ([Proclamation 11052](https://www.govinfo.gov/content/pkg/FR-2026-08-11/html/2026-16400.htm)), which [[LevelTen Energy|LevelTen]] says lifts imported module prices more than 40% ([LevelTen, Oct. 20, 2026](https://www.leveltenenergy.com/post/levelten-north-american-ppa-price-index-q3-2026)). Foreign inverters and grid equipment face separate restrictions.
- Coal retirements are a policy variable and coal burn is not. Only 2.6 GW retired in 2025 ([EIA, Apr. 13, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67427)) and seven plants sat under [[US Department of Energy|DOE]] [[Stay-Open Order|stay-open orders]] on Sept. 14 ([Canary](https://www.canarymedia.com/articles/fossil-fuels/trump-coal-plant-orders-retiring-map)), yet coal generation fell 8.7% in January through August 2026 ([EIA Table 1.1](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_1_01), computed). The [[US Court of Appeals for the D.C. Circuit|D.C. Circuit]] vacated the first [[J.H. Campbell Emergency Orders|Campbell order]] on Sept. 11 ([opinion](https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159-2192454.pdf)), and the current order expires Nov. 14 ([DOE](https://www.energy.gov/articles/energy-secretary-keeps-coal-fired-generation-operational-midwest)).
- Firm clean supply is real and small. [[Fervo Energy|Fervo]]'s first 33-MW unit reached [[Commercial Operation Date|commercial operation]] around Oct. 1 ([Canary, Sept. 28, 2026](https://www.canarymedia.com/articles/geothermal/global-first-next-gen-geothermal-fervo)). [[Palisades Restart|Palisades]] still has fuel loading to finish ([WNN, Oct. 26, 2026](https://www.world-nuclear-news.org/articles/tilted-fuel-assembly-retrieved-from-palisades-plant)). Offshore wind stands at 971 MW while Interior moves to reopen issued permits ([EIA Table 6.1](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_01), [Canary, Oct. 21, 2026](https://www.canarymedia.com/articles/offshore-wind/trump-admin-another-attack-offshore-wind)).

## How It Actually Works

### What a plant sells

[[PJM Interconnection|PJM]]'s [[Independent Market Monitor|market monitor]] defines [[Generator Net Revenue|net revenue]] as total revenue from energy, capacity and ancillary [[Markets+|markets plus]] subsidies such as [[Renewable Energy Certificate|RECs]], less [[Short-Run Marginal Cost|short-run marginal cost]] ([IMM Q2 2026 §7, p.2](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf)). Written out:

$$
\mathrm{NR}_g = \sum_{t}\left(\lambda_{n,t} - c_g\right) q_{g,t} + R^{\mathrm{cap}}_g + R^{\mathrm{AS}}_g + R^{\mathrm{REC}}_g
$$

`NR` is net revenue in USD per installed MW-year. Lambda is the [[Locational Marginal Pricing|LMP]] at the unit's node in hour t and `c` the short-run marginal cost, both in USD/MWh. `q` is output in MWh per installed MW. The `R` terms are capacity, ancillary and REC revenue in USD/MW-year. An economically dispatched unit runs only in hours when lambda exceeds c, so the first term cannot go negative for it.

Two tests follow from that number, and they differ by a factor of about four. A new plant needs net revenue above its [[Levelized Total Cost|levelized total cost]], which the monitor put at $222,790/MW-year for a new [[Combined-Cycle Gas Turbine|combined cycle]] (CC) in 2025 ([IMM 2025 §7, Table 7-6](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec7.pdf)). An existing plant needs net revenue above its [[Avoidable Cost Rate|avoidable cost]], which the monitor puts at $149.32/MW-day, or $54,502/MW-year ([Table 7-38](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec7.pdf)). In 2025, 92% of PJM CCs recovered avoidable costs from energy and ancillary revenue alone, against 28% of combustion turbines (CTs) and 31% of coal units ([Table 7-41](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec7.pdf)). That gap between the two tests is why old plants can look rich while new ones struggle.

### Levelized cost and what it hides

$$
\mathrm{[[Levelized Cost of Energy|LCOE]]} = \frac{I \cdot \mathrm{[[Fixed Charge Rate|FCR]]} + F}{8.76 \cdot CF} + H \cdot p_f + V
$$

`I` is capital cost in USD/kW. `FCR` is the fixed charge rate per year, which bundles return, depreciation and tax. `F` is fixed O&M in USD/kW-year. `CF` is [[Capacity Factor|capacity factor]] as a fraction, and 8.76 is the MWh one kW produces in a year at full output. `H` is [[Heat Rate|heat rate]] in [[Million British Thermal Units|MMBtu]]/MWh, `p_f` fuel price in USD/MMBtu and `V` variable O&M in USD/MWh. The result is USD/MWh.

[[Lazard]] runs a full cash-flow model and solves for the $/MWh that gives equity a 12% levered return, with 60% debt at 8% and an implied after-tax [[Weighted Average Cost of Capital|WACC]] of 7.7% ([Lazard, pp.8, 25](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf)). PJM's monitor divides a 20-year levelized cost at a 12% IRR by expected output, then adds marginal cost, and calls the result "the standalone energy price needed for the unit type to be competitive" ([IMM 2025 §7, pp.7-8](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec7.pdf)).

| Technology | Capital $/kW | Capacity factor | Life, yrs | Build, months | LCOE $/MWh (avg) | With [[Investment Tax Credit\|ITC]] or [[Production Tax Credit\|PTC]] $/MWh |
|---|---:|---:|---:|---:|---:|---:|
| Solar PV, utility | 1,250-1,850 | 30-20% | 35 | 12-18 | 40-98 (69) | ITC 27-83; PTC 16-81 |
| Wind, onshore | 1,900-2,750 | 55-30% | 30 | 18 | 37-99 (68) | PTC 11-81 |
| Solar + 4-hour storage | PV plus $270-365/kWh | 30-20% | 35 | 12 | 61-156 (109) | ITC 43-135 |
| Wind + 4-hour storage | Wind plus $270-365/kWh | 55-30% | 30 | 18 | 49-140 (95) | ITC 35-118 |
| Geothermal | 5,135-6,635 | 90-80% | 25 | 36 | 67-111 (89) | ITC 46-95 |
| Wind, offshore | 5,600-7,100 | 55-45% | 30 | 24 | 105-167 (136) | PTC 77-150 |
| Gas combined cycle | 1,450-2,100 | 90-30% | 30 | 24 | 51-129 (90) | None |
| Gas [[Peaking Power Plant\|peaker]] | 1,100-1,650 | 15-10% | 30 | 24 | 144-276 (210) | None |
| Coal | 3,495-7,405 | 85-65% | 40 | 60-66 | 72-177 (125) | None |
| US nuclear | 12,300-17,570 | 94-89% | 80-60 | 84 | 175-255 (215) | ITC 152-231; PTC 129-228 |

Source: [Lazard v19, pp.8, 26-28](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf), unsubsidized, with gas at $3.45/MMBtu, coal at $1.47 and nuclear fuel at $0.85. Lazard's coal and geothermal rows are v14 results adjusted for inflation because few new plants exist, and nuclear rests on Vogtle ([p.7](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf)). Its CC capital range also trails the market: quotes for early-stage projects with post-2028 operation run $2,400-2,600/kW ([p.7, note 9](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf)).

Three things this table leaves out matter most. Fully depreciated plants run far cheaper than anything new: $26-36/MWh for nuclear, $32-51 for a CC, $34-69 for coal and $52-122 for a peaker ([pp.12, 29](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf)). The cost of capital reorders the ranking, since moving the WACC from 4.2% to 10.0% takes nuclear from $130 to $291/MWh, coal from $89 to $157, geothermal from $71 to $106, a CC from $74 to $105, and solar from $53 to $83 ([p.11](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf)). And Lazard's perimeter excludes off-site gas delivery, substations, extraordinary tariffs and delay costs ([p.42](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf)).

The same asset can show very different LCOEs. Utility solar is $69/MWh unsubsidized at Lazard and $61 at [[Lawrence Berkeley National Laboratory|Berkeley Lab]], which reports $41 with credits for 2025 plants ([LBNL 2026 Edition, p.4](https://emp.lbl.gov/sites/default/files/2026-10/Utility%20Scale%20Solar%202026%20Edition%20Slides.pdf)). The PJM monitor shows $124 even after a 30% ITC, because it assumes a 20-year life, a 12% IRR and a 21% capacity factor ([IMM 2025 §7, Tables 7-6, 7-7, notes 20, 22](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec7.pdf)). At a 30% capacity factor the monitor's own cost gives $88 (my arithmetic).

#### Worked example 1: combined-cycle cost per MWh

Constructed for this guide, and not market data. Heat rate 6,369 Btu/kWh and variable plus major-maintenance cost of $3.52/MWh come from [IMM Q2 2026, Table 7-3](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf), and gas at $3.45/MMBtu from [Lazard, p.28](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf). I assume a 10.5% fixed charge rate and $25/kW-year of fixed O&M. Fuel is 6.369 × $3.45 = $21.97/MWh, so the base case is (2,200 × 0.105 + 25) / (8.76 × 0.60) + 21.97 + 3.52 = $74.2/MWh.

| Capex $/kW | CF | Fixed $/MWh | All-in $/MWh | Reading |
|---:|---:|---:|---:|---|
| 1,345 | 60% | 31.6 | 57.1 | Monitor's [[Overnight Capital Cost\|overnight cost]] for 2028/29 |
| 2,157 | 60% | 47.8 | 73.3 | [[BloombergNEF\|BNEF]]'s 2025 average |
| 2,200 | 75% | 39.0 | 64.5 | High-load-factor contract |
| 2,200 | 60% | 48.7 | 74.2 | Base |
| 2,200 | 40% | 73.1 | 98.6 | Displaced by solar and batteries |
| 2,500 | 60% | 54.7 | 80.2 | Midpoint of Lazard's quoted range |

Each $100/kW adds $2.0/MWh at a 60% capacity factor, and each $1/MMBtu adds $6.37/MWh. Falling from 60% to 40% adds $24.4/MWh, the same as about $1,220/kW of capex. A 30-year plant bought for 75% duty and run at 40% is the main risk in any gas case. Results sit inside Lazard's $51-129 range, and the published comparison point is the monitor's $68/MWh at a 70% capacity factor ([IMM 2025 §7, Table 7-7](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec7.pdf)).

### Heat rates and spreads

$$
S_{n,t} = \lambda_{n,t} - H \cdot p_{n,t}
$$

`S` is the spread in USD/MWh, lambda the LMP, `H` a reference heat rate in MMBtu/MWh and `p` the delivered fuel price in USD/MMBtu at a named pipeline point or coal basin. The monitor uses 7,000 Btu/kWh for the [[Spark Spread|spark spread]] and 10,000 Btu/kWh for the [[Dark Spread|dark spread]], and it also publishes a [[Quark Spread|quark spread]] against uranium ([IMM Q2 2026 §7, pp.3-5](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf)). [[Energy Information Administration|EIA]] uses 7,000 and 10,500 ([EIA, Dec. 8, 2025](https://www.eia.gov/todayinenergy/detail.php?id=66785)), so check the convention before comparing two series.

Peak-hour spreads at [[PJM Western Hub|Western Hub]] in the first half of 2026 were $36.73 spark, $41.96 dark and $57.65 quark, up from $27.63, $26.82 and $41.42 a year earlier ([IMM Q2 2026, Table 7-1](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf)). At the same time, [[Commonwealth Edison|ComEd]]'s spark spread fell 32%. Location decides spread value, and so does the delivered gas point. [[Henry Hub]] averaged $7.72/MMBtu in January 2026 after [[Winter Storm Fern]] ([EIA STEO, Oct. 2026, p.10](https://www.eia.gov/outlooks/steo/archives/oct26.pdf)), and the Fern-week gap between [[Midcontinent Independent System Operator|MISO]]'s dark and spark spreads reached $530/MWh ([EIA, May 20, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67705)).

### Capacity factor, accreditation and capacity revenue

Capacity factor is energy delivered over the maximum possible output. Accreditation asks a different question: how much of the plant shows up in the hours of greatest reliability risk ([Lazard, p.16](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf)). The two can move in opposite directions, and PJM's ratings move every year.

$$
R^{\mathrm{cap}} = P^{\mathrm{[[Unforced Capacity|UCAP]]}} \times 365 \times \mathrm{[[Effective Load Carrying Capability|ELCC]]}
$$

`R` is capacity revenue in USD per installed MW-year. `P` is the clearing price in USD/MW-day of unforced capacity (UCAP). `ELCC` is the [[ELCC Class Rating|class rating]] as a fraction. The rating rules sit in the Reliability Assurance Agreement, Schedule 9.2 ([PJM ratings](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/29-30-bra-elcc-class-ratings.pdf)). A CC in 2028/29 earns $325.00 × 365 × 0.78 = $92,528 per MW-year. At the 2029/30 cap it earns $337.83 × 365 × 0.75 = $92,481. The cap rises 3.9% and the revenue does not move.

| Technology | EIA fleet CF 2025 | Monthly CF range, Jan-Aug 2026 | 2027/28 | 2028/29 | 2029/30 | $/MW-yr at 2029/30 cap | $/MWh at fleet CF |
|---|---:|---:|---:|---:|---:|---:|---:|
| Nuclear | 91.1% | 81.0-100.2% | 95% | 96% | 96% | 118,376 | 14.8 |
| Coal | 48.8% | 33.0-61.1% | 83% | 85% | 84% | 103,579 | 24.2 |
| Gas combined cycle | 58.7% | 46.7-74.1% | 74% | 78% | 75% | 92,481 | 18.0 |
| Gas turbine | 13.6% | 11.3-23.6% | 61% | 67% | 59% | 72,752 | 61.1 |
| Gas turbine, [[Dual-Fuel Capability\|dual fuel]] | n/a | n/a | 77% | 79% | 76% | 93,714 | n/a |
| Steam | 19.6% (gas) | 15.5-34.7% | 72% | 75% | 75% | 92,481 | 53.9 |
| Hydro, intermittent class | 34.4% | 31.2-45.7% | 39% | 35% | 34% | 41,924 | 13.9 |
| [[Onshore Wind Power\|Onshore wind]] | 33.8% (all wind) | 25.8-43.6% | 41% | 34% | 37% | 45,624 | 15.4 |
| [[Offshore Wind Power\|Offshore wind]] | n/a | n/a | 67% | 60% | 65% | 80,150 | n/a |
| [[Single-Axis Tracking\|Tracking solar]] | 24.0% (all PV) | 15.5-32.1% | 8% | 10% | 7% | 8,632 | 4.1 |
| 4-hour storage | n/a | n/a | 58% | 59% | 57% | 70,286 | n/a |
| 10-hour storage | n/a | n/a | 78% | 78% | 76% | 93,714 | n/a |

Capacity factors are from [EIA Table 6.07.A](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_07_a) and [Table 6.07.B](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_07_b), and 2026 values are preliminary. Ratings are from PJM's [2027/28](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/2027-28-bra-elcc-class-ratings.pdf), [2028/29](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/28-29-bra-elcc-class-ratings.pdf) and [2029/30](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/29-30-bra-elcc-class-ratings.pdf) tables. The cap is from [PJM's parameters](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction-report.pdf). Dollar columns are mine.

Wind's capacity revenue per MWh is close to a CC's, and solar's is less than a quarter of it. Fleet averages also understate new units. Wind built in 2024 ran 37.1% in 2025 against 34% for the older fleet ([LBNL Wind 2026 Edition, p.42](https://emp.lbl.gov/sites/default/files/2026-08/FIGURE%20FILE_Land-Based%20Wind%20Energy%20Technology%20Update_2026%20Edition.pdf)), and the monitor's model CC and CT ran 68% and 62% in the first half of 2026 ([IMM Q2 2026, Table 7-4](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf)).

#### Worked example 2: the price a plant needs

The monitor publishes the energy price each technology needs after capacity and RECs. Its Table 7-42 follows this identity, which I reconstructed and checked against every gas and coal row:

$$
\mathrm{LMP}^{*} = c + \frac{C - R^{\mathrm{cap}} - R^{\mathrm{REC}}}{8760 \cdot CF}
$$

`LMP*` is the required average price in run hours, in USD/MWh. `C` is the annual cost to recover in USD/MW-year: levelized total cost for a new unit, avoidable cost for an existing one. `c` is short-run marginal cost in USD/MWh, and `R` is as defined above. Inputs use the 2027/28 price of $333.44 and 2027/28 ratings.

| Unit | C $/MW-yr | c $/MWh | R cap $/MW-yr | CF | Computed $/MWh | Published $/MWh |
|---|---:|---:|---:|---:|---:|---:|
| New CC | 222,790 | 19.49 | 90,062 | 45% | 53.2 | 53 |
| New CC | 222,790 | 19.49 | 90,062 | 60% | 44.7 | 45 |
| New CC | 222,790 | 19.49 | 90,062 | 75% | 39.7 | 40 |
| Existing coal | 119,402 | 36.98 | 101,016 | 30% | 44.0 | 44 |
| Existing coal | 119,402 | 36.98 | 101,016 | 40% | 42.2 | 42 |
| Existing coal | 119,402 | 36.98 | 101,016 | 50% | 41.2 | 41 |

Published values are from [IMM 2025 §7, Table 7-42](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec7.pdf). Coal's $119,402 is $327.13/MW-day × 365. Forward prices at PJM nuclear nodes on June 30, 2026 ranged from $46 in ComEd to $71 at Calvert Cliffs for 2027 ([IMM Q2 2026, Table 7-28](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf)). So existing coal clears comfortably in the east and only just in Illinois. The monitor says higher energy and capacity prices cut the capacity it expects to be uneconomic, and it still counts 9,438-10,963 MW at risk of retirement by 2030, mostly coal and CTs ([IMM 2025 §7](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec7.pdf)). The $19.49 marginal cost is the monitor's input and sits well below Worked example 1's $25.49; using the higher figure adds $6/MWh to each CC row.

#### Worked example 3: does a new PJM combined cycle clear?

Revenue is energy net revenue plus capacity. For energy, 2025 is the PJM average of $117,737/MW-year ([IMM 2025 §7, Table 7-10](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec7.pdf)). For "2026E" I add the first half of 2026 at $85,824 ([IMM Q2 2026, Table 7-6](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf)) to the second half of 2025 at $69,094, which gives $154,918. That is a judgment call, and the first half includes Fern. Ancillary and reactive revenue are left out and are small. Capacity uses three prices: the $325 cap at a 78% rating ($92,528), PJM's simulated uncollared $554.72 ($157,929) ([2028/29 BRA report, Appendix](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)), and the $555 backstop maximum at a 75% rating ($151,931) ([196 FERC ¶ 61,245](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf)).

Cost needs care. The monitor's $222,790 does not sit on its $1,345/kW figure. That figure is overnight cost with no [[Interest During Construction|interest during construction]], $1.91 billion in total ([IMM Q2 2026, Table 7-18](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf)). The sensitivity table behind $222,790 uses base capital of $2.61 billion, 1.37 times larger, and each 1% of capital moves the requirement $2,002/MW-year ([IMM 2025 §7, Table 7-37](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec7.pdf)). If both tables describe the same plant, $222,790 corresponds to about $1,840/kW. The report does not reconcile them. A $2,200/kW build is then +20% if BNEF's figure is all-in, and about +60% if it compares with the overnight number. I cannot tell which from the public text, so both are shown. The +60% column extrapolates the table.

| Revenue case | $/MW-yr | Base, $222,790 | +20%, $262,836 | +60%, $342,928 |
|---|---:|---:|---:|---:|
| 2025 energy, $325 cap | 210,265 | 94% | 80% | 61% |
| 2026E energy, $325 cap | 247,446 | 111% | 94% | 72% |
| 2025 energy, uncollared $554.72 | 275,666 | 124% | 105% | 80% |
| 2026E energy, uncollared $554.72 | 312,847 | 140% | 119% | 91% |
| 2025 energy, $555 backstop | 269,668 | 121% | 103% | 79% |

Near the monitor's cost base, a merchant CC roughly breaks even at the cap once 2026 margins are in. At recent quotes it needs a price the collar forbids. At the highest reading nothing here clears. Geography moves the answer as much as the auction does, since 2025 energy net revenue ranged from $90,163 in ComEd to $208,508 in [[Dominion Energy|Dominion]]. At the cap that is 82% and 135% of the base requirement ([Table 7-10](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec7.pdf)).

Contracts change the hurdle as well as the revenue. Cutting the IRR from 12% to 8% lowers the base requirement 15.5% to $188,262 ([Table 7-35](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec7.pdf)). A 15-year backstop or a [[Rate Base|rate base]] does that work, and a one-year capacity price cannot. Physical limits also bind: the last two auctions ran about 23 months before delivery ([BRA report, p.8](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)), so a plant with no [[Slot Reservation Agreement|turbine slot]] cannot offer, whatever the price. History argues for caution too. A 2012-vintage CC earned a 14% IRR in BGE and 2% in ComEd against the 12% assumed ([IMM Q2 2026, Table 7-16](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf)).

### Firming: what a kilowatt of wind or solar owes the system

Lazard prices the capacity a resource does not provide at each grid operator's [[Net Cost of New Entry|Net CONE]] ([Lazard, p.16](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf)):

$$
\Phi = \frac{(1-\mathrm{ELCC}) \times \mathrm{NetCONE} \times 12{,}000}{CF \times 8760}
$$

Phi is the [[Levelized Firming Cost|levelized firming cost]] in USD/MWh. `NetCONE` is in USD/kW-month, and the 12,000 converts it to USD/MW-year. For PJM solar Lazard uses a 12% ELCC, $5.50/kW-month and an 18% capacity factor ([pp.18, 34](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf)): 0.88 × 5.50 × 12,000 / (0.18 × 8760) = $36.8/MWh, which matches its published $37. Across six markets the adders run from $8/MWh for MISO [[Hybrid Power Plant|wind plus storage]] to $62/MWh for [[Electric Reliability Council of Texas|ERCOT]] solar, and firmed unsubsidized costs run $92-135 for solar and $87-118 for wind, against a CC at $51-129 ([pp.17-18](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf)).

Those inputs are dated. Lazard's Net CONE values are for 2025/26 ([p.34](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf)), and $5.50/kW-month is about $181/MW-day. PJM's [[Regional Transmission Organization|RTO]] Net CONE for 2028/29 was $325.7/MW-day UCAP ([PJM parameters, Table 3](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction-report.pdf)). Re-running the formula at that value and 2028/29 ratings gives $68/MWh for solar and $30/MWh for wind, which puts firmed PJM solar near $154 and wind near $113 on Lazard's regional LCOEs. A CC at a 78% rating and 60% capacity factor would owe $5/MWh on the same logic, which Lazard does not charge. This re-run is mine and treats a UCAP value as if it fits Lazard's formula.

### Gas: how a plant gets built

The first step is a turbine position. [[GE Vernova]] sells firm orders and slot reservation agreements. In Q3 2026 it signed 11 GW (8 GW of slots and 3 GW of orders), converted 13 GW of slots to orders and shipped 5 GW ([GE Vernova 8-K, Oct. 28, 2026](https://www.sec.gov/Archives/edgar/data/0001996810/000199681026000162/gev3q2026form8-k10282026.pdf)). A slot fixes only part of the schedule. "Even a secured turbine position now fixes only one line on the schedule," POWER reports, because transformers, switchgear and breakers follow separate delivery curves and owners ask EPCs to commit scarce craft labor before designs are complete ([POWER, Aug. 3, 2026](https://www.powermag.com/is-the-power-project-crunch-upending-the-owner-epc-model/)).

Permits and state approval come next. Dominion's 3-GW Cumberland center won a county permit on Oct. 20, 2026, still needs a state air permit and State Corporation Commission approval, and targets a 2029 [[Beginning of Construction|construction start]] ([POWER, Oct. 21, 2026](https://www.powermag.com/virginia-officials-give-go-ahead-for-3-gw-dominion-energy-gas-fired-power-station/)). In the monitor's [[EMAAC Locational Deliverability Area|EMAAC]] build-up, plant-proper [[Engineering Procurement and Construction Contract|EPC]] is $1.61 billion of $1.91 billion, or 84%, with $105 million for emission credits, $40 million for electric [[Interconnection|interconnection]] and $28 million for gas interconnection ([IMM Q2 2026, Table 7-18](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf)).

### Coal: how retirement and retention work

Owners plan retirements, utilities take them through integrated resource plans and state commissions, and RTOs study them. [[Federal Power Act Section 202(c)]] is a separate [[US Department of Energy|DOE]] power to order continued operation in an emergency. The [[J.H. Campbell Emergency Orders|Campbell order]] ran an initial 90 days and was then extended repeatedly ([ArentFox Schiff, Sept. 16, 2026](https://www.afslaw.com/perspectives/energy-cleantech-counsel/dc-circuit-decision-emphasizes-limits-does-emergency-grid)). The [[US Court of Appeals for the D.C. Circuit|D.C. Circuit]] held that 202(c) "is best read to apply where the Department identifies a risk of substantial harm from inadequate electricity supply that calls for immediate action by DOE in particular, as opposed to by the states," and wrote that "DOE has no role whatsoever in the resource-adequacy planning process" ([opinion, pp.6, 19](https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159-2192454.pdf)). Petitions against the extension orders were [[Abeyance|held in abeyance]] ([p.25](https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159-2192454.pdf)). The [[Vacatur|vacated order]] had already expired, so the ruling did not stop the plant ([p.40](https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159-2192454.pdf)).

### Nuclear: four different products

Existing plants are a margin business. The [[Nuclear Energy Institute|NEI]]'s 2024 costs are $5.51 for fuel, $19.22 for operations and $7.15 for capital, or $31.88/MWh at multi-unit plants. Davis-Besse and Perry carry $41.88 ([IMM Q2 2026, Table 7-28](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf)).

$$
S = \bar{\lambda} + r + k - (c_{\mathrm{fuel}} + c_{\mathrm{op}} + c_{\mathrm{cap}})
$$

`S` is surplus in USD/MWh, lambda-bar the forward LMP at the plant, `r` reactive revenue and `k` capacity revenue per MWh. The `c` terms are the NEI costs. For Braidwood in 2026: 39.27 + 0.17 + 13.24 − 31.88 = $20.80/MWh, against a published $20.71. For Calvert Cliffs the sum is $60.66 against a published $60.55 ([Tables 7-28, 7-30](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf)). The gap of about $0.10 likely reflects the monitor's capacity-factor adjustments. Take capacity out and Braidwood still earns $7.56, which is why the monitor reports net avoidable cost of zero for every plant. With capacity revenue included, Table 7-30 sums to about $7.2 billion for 2026, $9.4 billion for 2027 and $9.6 billion for 2028 (my sum, forwards at June 30, 2026, excluding Cook). The federal nuclear credit barely matters at these prices. It is worth up to $15/MWh and vanishes once revenue exceeds $43.75/MWh ([IMM, p.24](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf)), so only Quad Cities shows any subsidy in the forward table, at $1.17/MWh.

Uprates add turbines, steam generators and digital controls to reactors already running. [[Constellation Energy|Constellation]]'s [[Google]]-backed 890 MW costs over $4.3 billion, or about $4,800/kW ([Canary, Oct. 8, 2026](https://www.canarymedia.com/articles/nuclear/constellation-google-nuclear-uprates)). At a 92% capacity factor and an 8-10% fixed charge rate that is $48-60/MWh of capital. Adding $8.9/MWh of fuel ($0.85/MMBtu × 10,450 Btu/kWh, [Lazard, p.28](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf)) gives $57-68/MWh before any incremental O&M. That figure is mine.

Restarts follow a template: an [[Nuclear Regulatory Commission|NRC]] environmental review, DOE financing and a long offtake ([POWER, Sept. 2026](https://www.powermag.com/nuclear-plant-restarts-show-what-government-can-do-with-a-clear-mandate/)). Lazard's illustrative restart costs $71/MWh, or a $39 midpoint with the PTC, and that compares with $214 and a $180 midpoint for its illustrative [[Small Modular Reactor|SMR]] ([pp.7-8](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf)).

New build runs through Parts 50 and 52, the new [[NRC Part 53|Part 53]], proposed [[NRC Part 57|Part 57]] for microreactors, or an expedited path for designs already authorized by DOE or the War Department, with review targets of about 18 months for a [[First-of-a-Kind Plant|first of a kind]] and 12 for later units ([ANS, Oct. 22, 2026](https://www.ans.org/news/2026-10-22/article-8512/nrc-finalizes-rule-on-licensing-reactors-with-prior-doe-or-dod-authorization/)).

### Solar, wind, hydro and geothermal

Solar is a capital-cost and capture-price business. Plants that came online in 2025 cost $1.69/WAC ($1.31/WDC), up 2% from 2024 and down 72% from 2010. They averaged 127 MWAC, 92% use single-axis tracking, and capacity factors run 16-33% by region ([LBNL, p.4](https://emp.lbl.gov/sites/default/files/2026-10/Utility%20Scale%20Solar%202026%20Edition%20Slides.pdf)). Market value, meaning output-weighted energy revenue plus capacity value, falls with penetration ([Hirth 2013](https://doi.org/10.1016/j.eneco.2013.02.004)), which is the reason batteries are moving onto solar sites. A hybrid costs an added $0.97/WAC-PV, about $24/MWh after credits, and idealized battery operation roughly doubles 2025 market value from $41 to $79/MWh ([LBNL, p.4](https://emp.lbl.gov/sites/default/files/2026-10/Utility%20Scale%20Solar%202026%20Edition%20Slides.pdf)).

Wind value is regional. Its 2025 wholesale market value ran from $15/MWh in [[Southwest Power Pool|SPP]] to $69/MWh in [[ISO New England|ISO-NE]] ([LBNL Wind, p.68](https://emp.lbl.gov/sites/default/files/2026-08/FIGURE%20FILE_Land-Based%20Wind%20Energy%20Technology%20Update_2026%20Edition.pdf)).

Hydro is energy-limited, and precipitation and snowpack set annual output ([EIA, Apr. 14, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67444)). [[Hydropower Relicensing|FERC relicensing]] is its main regulatory event, though DOE's market data on it is dated ([DOE](https://www.energy.gov/eere/water/hydropower-market-reports)).

[[Hydrothermal Geothermal Power|Conventional geothermal]] taps natural reservoirs near tectonic boundaries. [[Enhanced Geothermal System|Enhanced geothermal]] systems (EGS) use [[Horizontal Well|horizontal drilling]] and hydraulic stimulation to create reservoirs in hot dry rock ([EIA, Feb. 19, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67204)). Drilling cost is the main lever, and [[National Laboratory of the Rockies|NREL]]'s 2025 cost curves used [[Fervo Energy|Fervo]], Utah FORGE and Geysers results ([ThinkGeoEnergy](https://www.thinkgeoenergy.com/new-study-presents-updated-geothermal-drilling-cost-curves/)).

### Tax credits

The [[Clean Electricity Production Credit|45Y]] production credit is energy times an inflation-adjusted amount:

$$
\mathrm{PTC} = E \times A,\qquad A = \mathrm{round}(1.5 \times f,\ 0.1)\ \text{cents/kWh}
$$

`E` is kWh sold. `f` is the [[Inflation Adjustment Factor|inflation factor]], 2.0570 for 2026, and `A` is the amount with [[Prevailing Wage and Apprenticeship Requirement|prevailing wage and apprenticeship]] met. So 1.5 × 2.0570 = 3.0855, which rounds to 3.1 cents/kWh, and the base amount without those requirements is 0.6 cents ([91 FR 56942, Sept. 4, 2026](https://www.govinfo.gov/content/pkg/FR-2026-09-04/pdf/2026-18105.pdf)). The credit runs ten years from [[Placed-in-Service Date|placed in service]] ([26 U.S.C. 45Y(b)](https://www.law.cornell.edu/uscode/text/26/45Y)). A wind MW at 33.8% earns about $91,800 a year at $31/MWh, close to what a CC gets from PJM's [[Capacity Market|capacity market]] at the cap. The credit is after-tax money, so the pre-tax equivalent is higher. Sellers monetized 2026 credits at an average $0.913 per dollar for ITCs and $0.930 for PTCs in the first half ([Crux, 2026](https://www.cruxclimate.com/blog/2026-mid-year-market-intelligence-report-5-takeaways-for-clean-energy-developers)).

| Gate | Wind and solar | Storage, geothermal, nuclear, hydro |
|---|---|---|
| End of credit | Must begin construction by [[Wind and Solar Construction-Start Deadline\|July 4]], 2026, or be in service by Dec. 31, 2027 ([P.L. 119-21, §§70512-70513](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm)) | 100% for starts through 2033, 75% in 2034, 50% in 2035, zero after ([45Y(d)](https://www.law.cornell.edu/uscode/text/26/45Y), [48E(e)](https://www.law.cornell.edu/uscode/text/26/48E)) |
| Beginning of construction | [[Physical Work Test\|Physical work test]]. The [[Five Percent Safe Harbor\|5% safe harbor]] survives only for small solar. Four calendar years to finish under the [[Continuity Safe Harbor\|continuity safe harbor]] ([Notice 2025-42](https://www.irs.gov/pub/irs-drop/n-25-42.pdf)) | Earlier guidance applies |
| Foreign-entity cost test for starts after 2025 | Ratio of at least 40% for a 2026 start, rising to 60% after 2029. Geothermal, nuclear and hydro follow this schedule too | Storage: at least 55% for a 2026 start, rising to 75% after 2029 ([P.L. 119-21](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm)) |

The foreign-entity test compares manufactured product costs:

$$
\mathrm{[[Material Assistance Cost Ratio|MACR]]} = \frac{D_{\mathrm{all}} - D_{\mathrm{PFE}}}{D_{\mathrm{all}}}
$$

`D_all` is total direct cost of all manufactured products in the facility in USD, and `D_PFE` is the part made by a [[Prohibited Foreign Entity|prohibited foreign entity]]. The definition is in new Section 7701(a)(52)(D) ([P.L. 119-21](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm)). A solar project starting in 2026 with $100 million of such costs and $58 million from prohibited entities scores 42%. It passes the 40% test, would fail the 45% test for a 2027 start, and would fail outright as storage. Interim safe harbors are in [Notice 2026-15](https://www.irs.gov/pub/irs-drop/n-26-15.pdf), and final tables are due by Dec. 31, 2026.

### Trade layers on equipment

| Layer | Status | Bite |
|---|---|---|
| Metals, [[Section 232 of the Trade Expansion Act\|Section 232]] | 50% on steel, aluminum and copper products, 25% on derivatives, and a temporary 15% band that includes "fixed industrial machinery and power equipment" ([Proclamation 11032, June 1, 2026](https://www.govinfo.gov/content/pkg/FR-2026-06-04/html/2026-11314.htm)) | Reduced-rate annex runs through Dec. 31, 2027 ([Proclamation 11021](https://www.govinfo.gov/content/pkg/FR-2026-04-09/html/2026-06960.htm)) |
| Polysilicon, Section 232 | [[Minimum Import Price\|Minimum import prices]] of $21/kg polysilicon, $100/kg ingots and wafers, $0.22/W cells and $0.38/W modules, plus 15% on ingots and derivatives, from Dec. 4, 2026 ([Proclamation 11052](https://www.govinfo.gov/content/pkg/FR-2026-08-11/html/2026-16400.htm)) | Replaces the [[Section 201 Safeguard\|Section 201 safeguard]]. [[Bureau of Industry and Security\|BIS]] added anti-stockpiling measures Sept. 24 ([BIS](https://www.govinfo.gov/content/pkg/FR-2026-09-24/html/2026-19537.htm)) |
| Solar [[Antidumping and Countervailing Duty\|AD/CVD]] | Finals on Cambodia, Malaysia, Thailand and Vietnam ([Apr. 25, 2025](https://www.govinfo.gov/content/pkg/FR-2025-04-25/html/2025-07136.htm)) and India, Indonesia and Laos ([Sept. 16, 2026](https://www.govinfo.gov/content/pkg/FR-2026-09-16/html/2026-18947.htm)) | Pushes supply from one country to the next |
| Wind, Section 232 | Finds a security threat and orders negotiations, with an update in 180 days ([Proclamation 11074, Oct. 22, 2026](https://www.govinfo.gov/content/pkg/FR-2026-10-28/html/2026-22049.htm)) | No new duties yet. Metals tariffs already apply to components |
| Broad tariffs | [[International Emergency Economic Powers Act\|IEEPA]] duties ended Feb. 20, 2026 ([EO 14389](https://www.govinfo.gov/content/pkg/FR-2026-02-25/html/2026-03832.htm)). A 10% [[Section 122 Surcharge\|Section 122 surcharge]] ran from Feb. 24 ([Proclamation](https://www.govinfo.gov/content/pkg/FR-2026-02-25/html/2026-03824.htm)) to July 24 | [[Section 301 of the Trade Act\|Section 301]] tariffs of 10-12.5% on most partners replaced it ([Wipfli, Aug. 18, 2026](https://www.wipfli.com/insights/articles/tariff-update-new-section-301-tariffs-section-232-and-more)). IEEPA refunds are open to energy projects ([POWER, Apr. 2, 2026](https://www.powermag.com/energy-projects-may-qualify-for-millions-in-refunds-revisiting-project-costs-after-ieepa/)) |
| Inverters, [[Federal Communications Commission\|FCC]] | Foreign-produced inverters joined the [[Covered List\|covered list]] July 28. Models already authorized are unaffected. Wired and wireless communications both count ([Norton Rose Fulbright, Aug. 20, 2026](https://www.projectfinance.law/publications/updated-foreign-inverter-ban)) | US content above 65%, or 75% from 2029, or [[Advanced Manufacturing Production Credit\|45X]] eligibility avoids "foreign" status |
| Grid equipment, executive order | Aug. 26 order bans foreign transformers, inverters, breakers and similar equipment linked to 24 countries once DOE finds a risk ([Norton Rose Fulbright, Aug. 26, 2026](https://www.projectfinance.law/publications/trump-bans-more-power-equipment)) | DOE rules are due by Dec. 24 |

### Mapping to the Turkish market

The mapping is my own reading. PTF is one national price unless inter-zone limits force zone prices ([EPİAŞ PTF method](https://www.epias.com.tr/wp-content/uploads/2025/03/Gun-Oncesi-Elektrik-Piyasasi-PTF-Belirleme-Yontemi.pdf)), so most of Worked example 3's spread between ComEd and Dominion has no Turkish equivalent.

| Turkish term | Closest US equivalent | The difference that matters |
|---|---|---|
| Spark spread on PTF | Nodal spark spread | Same identity. The monitor runs it on four separate gas price points and zonal LMPs ([IMM Q2 2026 §7, p.5](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf)) |
| [[Turkish Capacity Mechanism Regulation\|Kapasite Mekanizması]] | [[Reliability Pricing Model\|PJM capacity market]] | [[TEİAŞ]] publishes monthly payment lists by plant outside EPTR ([TEİAŞ notice](https://www.teias.gov.tr/duyurular/kapasite-mekanizmasi-2026-yili-haziran-ayi-odeme-listesi-hakkinda)) and pays within 45 days after the billing period ([regulation](https://www.mevzuat.gov.tr/File/GeneratePdf?mevzuatNo=39153&mevzuatTur=KurumVeKurulusYonetmeligi&mevzuatTertip=5)). PJM clears a forward auction in $/MW-day on ELCC-derated capacity |
| YEKDEM | 45Y and [[Clean Electricity Investment Credit\|48E]] credits, plus state RECs | YEKDEM publishes a monthly unit cost ([EPİAŞ docs](https://seffaflik.epias.com.tr/electricity-service/technical/en/index.html)). US support runs through the tax code and REC markets, and I found no federal ledger like it |
| UEVM | [EIA-923](https://www.eia.gov/electricity/data/eia923/), [EPA CAMPD](https://campd.epa.gov/) | UEVM is settled, hourly and arrives at M+1. [[Power Plant Operations Report\|EIA-923]] is net, monthly and arrives about M+2. [[Clean Air Markets Program Data\|CAMPD]] is hourly but gross, and it covers only fuel-burning units with a lag of months |
| Lisanslı Santral Yatırımları | [EIA-860M](https://www.eia.gov/electricity/data/eia860m/) and Tables 6.5 and 6.6 | EIA carries a status code per generator, which is the single most useful field for separating a plan from a plant |
| KGÜP, EAK | No public unit-level equivalent found | Turkey shows unit plans and availability at D-1. In the US I found [[Installed Capacity Rating\|nameplate]] only, plus RTO-level outage totals |

## Who Matters

Three capital models now coexist. Regulated utilities earn a return on [[Rate Base|rate base]], independent power producers ([[Independent Power Producer|IPPs]]) buy existing plants and sell to hyperscalers, and the federal balance sheet backs gas and nuclear. Reported 2027-and-later gas splits accordingly, with 35.9 GW from electric utilities (57%) and 27.5 GW from IPPs (43%). The largest single entry is [[Fermi America]] at 11.6 GW, ahead of [[Entergy|Entergy Louisiana]] at 8.8 GW, Homer City at 4.4 GW and [[Tennessee Valley Authority|TVA]] at 3.2 GW. Texas holds 18.9 GW, or 30% of the total ([EIA Table 6.5](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_05), my aggregation, owner-reported).

| Flow | Payer to payee | Dated evidence |
|---|---|---|
| Rate base | Retail customers pay utilities a regulated return, sometimes before completion | North Carolina rejected [[Duke Energy\|Duke]]'s $584 million, 255-MW CT on Sept. 18, 2026, citing unreliable [[Computational Load\|data center load]] ([Canary](https://www.canarymedia.com/articles/fossil-fuels/regulators-reject-duke-gas-plant-north-carolina)) |
| Capacity | Load-serving entities pay cleared resources | [[PJM Interconnection\|PJM]] 2028/29: $16.4 billion at $325, 6,831 MW short ([BRA report, pp.6-7](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)). PJM cautions this is not total cost to load, since hedged load is not exposed |
| [[Renewable Energy Certificate\|RECs]] | Compliance buyers pay renewables | RECs were 69% of solar [[Generator Net Revenue\|net revenue]], 35% for [[Onshore Wind Power\|onshore wind]] and 30% for [[Offshore Wind Power\|offshore wind]] in PJM in 2025 ([IMM 2025 §7](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec7.pdf)) |
| Federal credit | Taxpayers subsidize cost of debt | [[Alliant Energy\|Alliant]]: $5.1 billion at [[US Department of the Treasury\|Treasury]] plus 37.5 basis points, closed Oct. 28, 2026 ([POWER](https://www.powermag.com/doe-closes-5-1b-loan-package-for-alliants-iowa-wisconsin-gas-power-and-battery-storage-buildout/)) |
| [[Federal Power Act Section 202(c)\|202(c)]] | Regional customers pay plant costs | [[Consumers Energy]] expects to seek $303 million for Campbell through Sept. 30, 2026 ([CMS 10-Q](https://www.sec.gov/Archives/edgar/data/811156/000081115626000032/cms-20260930.htm)) |
| Lease buyouts | [[Judgment Fund\|Treasury Judgment Fund]] pays offshore lessees | Nearly $4 billion agreed ([Canary, Sept. 18, 2026](https://www.canarymedia.com/articles/offshore-wind/revolution-installs-last-turbine-despite-trump)). States are suing ([Canary, Sept. 23, 2026](https://www.canarymedia.com/articles/offshore-wind/new-york-california-fight-trump-offshore-wind-deals)) |
| Corporate [[Power Purchase Agreement\|PPA]] | Hyperscalers pay generators | [[Constellation Energy\|Constellation]]-[[Google]], 20 years, 890 MW ([Canary](https://www.canarymedia.com/articles/nuclear/constellation-google-nuclear-uprates)). [[Fervo Energy\|Fervo]]-Google, 396 MW ([ThinkGeoEnergy](https://www.thinkgeoenergy.com/fervo-energy-signs-396-mw-geothermal-ppa-with-google-for-utah-data-center/)) |

Utilities earn on capital deployed, so they favor owned steel. Critics say [[Data Center|data center]] forecasts inflate that case, though this version of the argument comes from an [[Environmental Defense Fund]] and CURE op-ed ([Utility Dive, Oct. 30, 2026](https://www.utilitydive.com/news/utilities-want-fossil-plants-more-expensive-clean-energy-regulators/833301/)). State commissions are the check, and North Carolina's order is the clearest recent sign that they will price load risk.

Turbine makers hold the short side of the market. A consultant's estimate has [[GE Vernova]] rising from about 20 to 30 GW a year by 2030, [[Siemens Energy]] from about 16 to 23 GW, [[Mitsubishi Heavy Industries|Mitsubishi]] almost doubling, and everyone else at 5 GW or less ([Dora Partners on Latitude, Oct. 29, 2026](https://www.latitudemedia.com/news/the-new-landscape-for-gas-turbines/)). GE says its book is about 80% traditional customers and 20% data centers ([Utility Dive](https://www.utilitydive.com/news/ge-vernova-in-9b-deal-to-buy-high-voltage-manufacturer-as-gas-turbine-orde/873223/)). [[Ansaldo Energia|Ansaldo]] has returned to the US market with eight units for a Texas data center ([POWER, Sept. 1, 2026](https://www.powermag.com/ansaldo-us-gas-turbine-market-equipment-crunch/)). GE is paying $9 billion for [[Trench Group]] to bring bushings and instrument transformers in-house ([Utility Dive](https://www.utilitydive.com/news/ge-vernova-in-9b-deal-to-buy-high-voltage-manufacturer-as-gas-turbine-orde/873223/)), and Siemens Energy will rebrand as Omterra ([POWER, July 16, 2026](https://www.powermag.com/siemens-energy-will-shed-the-siemens-name-rebrand-as-omterra/)).

[[US Department of Energy|DOE]] acts through three levers. Its [[Office of Energy Dominance Financing]], formerly the Loan Programs Office, holds a $250 billion lending cap through 2028 and restructured or eliminated over $83 billion of about $104 billion inherited, cutting nearly $9.5 billion of wind and solar loans ([POWER, Sept. 2026](https://www.powermag.com/nuclear-plant-restarts-show-what-government-can-do-with-a-clear-mandate/)). Utility Dive describes combined authority above $300 billion ([Oct. 2026](https://www.utilitydive.com/news/doe-loans-constellation-alliant-nuclear-gas/873011/)), and the two figures may measure different things. Project UPRISE counts about 4.7 GW against a 5-GW goal by 2029 ([DOE, Oct. 2026](https://www.energy.gov/articles/fact-sheet-project-uprise-delivering-president-trumps-agenda-unleash-american-nuclear)). The ARDP program cost-shares about $2.2 billion for [[X-energy]] and up to $2 billion for [[TerraPower]] ([Canary, Sept. 23, 2026](https://www.canarymedia.com/articles/nuclear/federal-funding-x-energy-small-nuclear-reactor)). Coal gets about $950 million in DOE funds across 24 plants, per an Environmental Defense Fund analysis ([Canary, Oct. 28, 2026](https://www.canarymedia.com/articles/fossil-fuels/trump-pro-coal-policies-costing-us)), plus an executive order directing the War Department toward long-term coal PPAs ([Feb. 11, 2026](https://www.govinfo.gov/content/pkg/FR-2026-02-17/html/2026-03156.htm)).

## Where the Money Is

The richest position today is an existing firm plant in a tight zone. New CT energy [[Generator Net Revenue|net revenue]] in [[PJM Interconnection|PJM]] rose 108% in the first half of 2026 and new CC rose 76%, and coal rose 125% ([IMM Q2 2026 §7, p.1](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf)), helped by Fern. Capacity prices went from $28.92 in 2024/25 to $325-333 in the last two auctions ([BRA report, Table 2](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)). That is why [[Independent Power Producer|IPPs]] are buying plants instead of building them.

| Deal (announced; closed) | Price | MW | $/kW |
|---|---:|---:|---:|
| [[Constellation Energy\|Constellation]]-[[Calpine]] (1/10/2025; 1/7/2026) | $26.6B | 27,000 | 985 |
| NRG-[[LS Power]] (5/12/2025; 1/30/2026) | $12.0B | 13,000 | 923 |
| [[Talen Energy\|Talen]]-Caithness/[[BlackRock]] (7/17/2025; 11/25/2025) | $3.5B | 2,941 | 1,190 |
| Talen-[[Energy Capital Partners\|ECP]] (1/15/2026; 6/15/2026) | $3.45B | 2,600 | 1,327 |
| [[Vistra]]-Cogentrix (1/5/2026; open) | $4.0B | 5,500 | 727 |
| LS Power-Constellation divestiture (3/18/2026; open) | $5.0B | 4,400 | 1,142 |
| [[Blackstone]]-Hill Top (9/15/2025; open) | $1.0B | 620 | 1,613 |

Source: [IMM Q2 2026, Table 7-19](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf). The average gas price paid ran $554/kW in 2023, $648 in 2024, $1,138 in 2025 and $1,065 in 2026 ([Table 7-20](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf)). I expect that discount to new build to narrow as scarcity gets priced in, though the 2026 average has not risen yet.

Equipment makers hold the next layer of rent. GE's Q3 order pricing ran over 20% above Q4 2025 and full-year order pricing is on track for +50% ([Utility Dive](https://www.utilitydive.com/news/ge-vernova-in-9b-deal-to-buy-high-voltage-manufacturer-as-gas-turbine-orde/873223/)). Small turbines of 20-35 MW went from $400-500/kW to $1,900-2,500 ([Latitude](https://www.latitudemedia.com/news/the-new-landscape-for-gas-turbines/)). [[First Solar]] posted a 58% gross margin in Q3 2026 with a 44-GW backlog worth about $13.5 billion and recent US bookings near $0.36/W ([pv magazine, Oct. 30, 2026](https://pv-magazine-usa.com/2026/10/30/first-solar-posts-58-gross-margin-in-q3-trims-2026-sales-guidance-amid-post-tariff-market-shift/)).

Hyperscaler contracts are the third pool, and they are replacing long-term price signals the [[Capacity Market|capacity market]] does not give. NRG's "[[Bring Your Own New Capacity|Bring Your Own Power]]" model pairs a 1.2-GW Texas CC at $3.2 billion, about $2,670/kW, with an [[Availability Payment|availability payment]] that does not depend on how much the [[Data Center|data center]] runs, and it targets a 12-15% pretax unlevered return ([POWER](https://www.powermag.com/more-data-center-operators-commit-to-abbotts-texas-standards-as-power-companies-endorse-ercot-batch-framework/)). Speed commands a premium. Williams' 10-year onsite deal for [[Meta Platforms|Meta]] reportedly costs $140-160/MWh, and RaboResearch puts [[Behind-the-Meter Gas Generation|behind-the-meter gas]] at $100-165 against $90-95 for grid supply, with a grid connection taking four to seven years ([Energy Institute at Haas, Oct. 5, 2026](https://energyathaas.wordpress.com/2026/10/05/buying-time-burning-gas/)). Contract prices for hyperscaler nuclear and gas PPAs are mostly undisclosed.

[[Rate Base|Rate base]] and federal debt form the fourth pool. [[Alliant Energy|Alliant]]'s package covers about 1.5-1.6 GW of gas, 240 MW of upgrades and 1 GW of batteries ([POWER](https://www.powermag.com/doe-closes-5-1b-loan-package-for-alliants-iowa-wisconsin-gas-power-and-battery-storage-buildout/)), and a $26.5 billion February 2026 package funds uprates across 6 GW and license extensions at Hatch and Farley ([DOE](https://www.energy.gov/articles/fact-sheet-project-uprise-delivering-president-trumps-agenda-unleash-american-nuclear)).

Renewables and storage still make money, on thinner and more policy-dependent margins. [[LevelTen Energy|LevelTen]]'s new Core-Markets P25 offers stood at $64.23/MWh for solar and $68.27 for wind in Q3 ([LevelTen, Oct. 20, 2026](https://www.leveltenenergy.com/post/levelten-north-american-ppa-price-index-q3-2026)). These are offers, the metric is new, and it should not be spliced onto older series. [[Lazard]]'s 4-hour storage [[Levelized Cost of Storage|LCOS]] jumped to $210-292/MWh from $115-254 a year earlier ([Lazard, p.22](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf)).

The hardest places to earn are a pure merchant new CC outside the premium zones, new offshore development, and first-of-a-kind reactors without federal cost sharing. In PJM in 2025, no theoretical new wind or nuclear plant covered levelized cost in any zone analyzed ([IMM 2025 §7](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec7.pdf)).

## State of Play

All figures are dated. [[Energy Information Administration|EIA]] monthly data is for August 2026, released Oct. 23.

| Metric | Earlier | Latest | Source |
|---|---|---|---|
| [[Lazard]] CC [[Levelized Cost of Energy\|LCOE]], average | $78 (2025) | $90 (July 2026) | [Lazard, p.13](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf) |
| Lazard solar and [[Onshore Wind Power\|onshore wind]], average | $58 and $61 (2025) | $69 and $68 | [Lazard, p.13](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf) |
| New CC capex, [[BloombergNEF\|BNEF]] | Under $1,500/kW (2023) | $2,157/kW (2025) | [Bloomberg](https://www.bloomberg.com/news/articles/2026-04-23/cost-to-build-natural-gas-fired-power-plant-surges-66-bnef-says) |
| GE gas under contract | 100 GW (Q1 2026) | 122 GW (Q3 2026) | [Turbomachinery](https://www.turbomachinerymag.com/view/ge-vernova-gas-turbine-backlog-hits-116-gw-as-power-orders-more-than-double), [Utility Dive](https://www.utilitydive.com/news/ge-vernova-in-9b-deal-to-buy-high-voltage-manufacturer-as-gas-turbine-orde/873223/) |
| [[PJM Interconnection\|PJM]] capacity price, $/MW-day | $28.92 (2024/25) | $325.00 (2028/29) | [BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf) |
| Coal retired | 13.7 GW (2022) | 2.6 GW (2025) | [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67427) |
| Capacity added | 53 GW (2025) | 35.4 GW Jan-Aug; 86 GW planned for 2026 | [EIA, Feb. 20, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67205), [Table 6.3](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_03) |
| Average wholesale power | Up 11% in 2026 | $52/MWh (2026), $49 (2027) | [STEO, Oct. 2026](https://www.eia.gov/outlooks/steo/archives/oct26.pdf) |
| [[Henry Hub]] | $3.48 (2026) | $3.16 (2027 forecast) | [STEO, Oct. 2026](https://www.eia.gov/outlooks/steo/archives/oct26.pdf) |

### Fleet and output

Utility-scale capacity at the end of August 2026 was 1,318.8 GW: gas 516.6, solar 168.1, coal 167.8, wind 166.0, nuclear 98.4, batteries 54.1 and [[Pumped Storage Hydropower|pumped hydro]] 23.1, with an estimated 63.2 GW of [[Behind-the-Meter Solar|small-scale solar]] on top ([EIA Tables 6.1](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_01), [6.2.A](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_02_a)). January through August 2026 generation was 3,073 TWh, of which gas was 40.7%, nuclear 17.3%, coal 14.9%, utility solar 8.3% and hydro 5.9%. Compared with 2025, coal fell 8.7%, gas rose 2.6%, nuclear rose 1.3% and utility solar rose 20.0%, for total growth of 2.4% ([Table 1.1](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_1_01), computed). PJM wholesale prices rise 41% in 2026 while [[Mid-Columbia]] falls 23% ([STEO](https://www.eia.gov/outlooks/steo/archives/oct26.pdf)).

### What is actually being built

| GW | Added Jan-Aug 2026 | Planned Sep-Dec 2026 | 2027 | 2028 | 2029 | 2030 |
|---|---:|---:|---:|---:|---:|---:|
| Solar | 14.7 | 26.8 | 43.5 | 31.2 | 16.2 | 4.7 |
| Batteries | 10.8 | 12.1 | 25.7 | 14.8 | 9.1 | 2.2 |
| Onshore wind | 6.2 | 2.7 | 5.5 | 3.2 | 2.1 | 0.3 |
| [[Offshore Wind Power\|Offshore wind]] | 0.8 | 0.7 | 4.4 | 0 | 0 | 0 |
| Gas [[Combined-Cycle Gas Turbine\|combined cycle]] | 0.9 | 1.7 | 3.8 | 9.2 | 8.8 | 16.9 |
| Gas turbine | 1.7 | 1.0 | 6.8 | 7.2 | 5.7 | 0.4 |

Source: [EIA Tables 6.3](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_03) and [6.5](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_05), my aggregation, owner-reported and mixed in status. Form 860M tracks proposed generators due within 12 months ([FR, Aug. 28, 2025](https://www.govinfo.gov/content/pkg/FR-2025-08-28/html/2025-16450.htm)), so far-dated rows run thin and the falling solar line does not by itself predict a cliff.

The status column matters more than the totals. Of 42.4 GW of CCs reported for 2027 onward, 28.7 GW is status P (regulatory approvals not initiated) and only 5.0 GW is under construction. Of 20.6 GW of CTs, 4.3 GW is under construction. Across all gas types, 9.4 GW of 63.5 GW is being built ([Table 6.5](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_05), my aggregation). The gas boom is an order-book event so far, and 2026 is a solar and battery year. Over 16% of 2026 solar additions through September are co-located with batteries, with plans above 30% for 2027-28 ([EIA, Oct. 30, 2026](https://www.eia.gov/todayinenergy/detail.php?id=68384)).

### Gas and turbines

At Q3 2026 [[GE Vernova]] reported equipment backlog of 64 GW, up from 53, and slot reservations of 58 GW, down from 63 after 13 GW converted, for 122 GW combined. It targets at least 130 GW by year-end. Output ran at 20 GW annualized in Q3 2026 and is planned at 24 GW in 2028 ([8-K](https://www.sec.gov/Archives/edgar/data/0001996810/000199681026000162/gev3q2026form8-k10282026.pdf)). Net additions slowed to 6 GW after double-digit quarters earlier in 2026 ([Utility Dive](https://www.utilitydive.com/news/ge-vernova-in-9b-deal-to-buy-high-voltage-manufacturer-as-gas-turbine-orde/873223/)). [[Dora Partners]] expects 126-132 GW of global orders in 2026 ([Latitude](https://www.latitudemedia.com/news/the-new-landscape-for-gas-turbines/)). [[GridLab]], Energy Futures Group and [[Halcyon]] find recent CCs near $2,000/kW against $1,116-1,427/kW for plants finishing in 2026-27 ([APPA summary](https://www.publicpower.org/periodical/article/new-report-finds-rising-cost-new-gas-plants-outpacing-planning-assumptions)). A [[Peaking Power Plant|peaker]] at $584 million for 255 MW is about $2,290/kW ([Canary](https://www.canarymedia.com/articles/fossil-fuels/regulators-reject-duke-gas-plant-north-carolina)).

PJM's 2028/29 auction cleared 138,317.8 MW at the $325 cap, 6,831.3 MW short of the requirement, with 317.1 MW of new generation and 207.6 MW of uprates ([BRA report, pp.6, 10](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)). [[Federal Energy Regulatory Commission|FERC]] accepted PJM's [[Reliability Backstop Procurement]] on Sept. 29, suspended it to Feb. 28, 2027, and found the $555/MW-day levelized maximum [[Just and Reasonable Standard|just and reasonable]] ([196 FERC ¶ 61,245](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf)). An amendment announced Oct. 29 and filed Nov. 9 as ER27-454, not ruled on as of Dec. 22 ([PJM answer, pp. 1-2](https://www.pjm.com/-/media/DotCom/documents/ferc/filings/2026/20261222-er27-454-000.pdf)), sets a window of Mar. 1-28, 2027 for about 6,800 MW on terms of up to 15 years ([PJM](https://insidelines.pjm.com/pjm-files-amended-reliability-backstop-proposal/)), for new resources online by June 1, 2032 ([PJM](https://insidelines.pjm.com/ferc-accepts-pjm-reliability-backstop-proposal/)).

### Coal

As of Sept. 14, seven plants were under [[Stay-Open Order|stay-open orders]]: Campbell, [[Eddystone Emergency Orders|Eddystone]] (oil and gas), [[Schahfer Emergency Orders|Schahfer]], Culley, [[Centralia Emergency Orders|Centralia]], [[Craig 1 Emergency Orders|Craig 1]] and [[Stanton 1 Emergency Orders|Stanton 1]] ([Canary](https://www.canarymedia.com/articles/fossil-fuels/trump-coal-plant-orders-retiring-map)). [[US Department of Energy|DOE]] has kept issuing orders since the ruling ([Canary, Oct. 28, 2026](https://www.canarymedia.com/articles/fossil-fuels/trump-pro-coal-policies-costing-us)). Campbell had cost over $248 million by June, about $642,000 a day ([Earthjustice](https://earthjustice.org/press/2026/trump-administration-loses-first-court-case-challenging-doe-orders-for-coal-plants)). [[Sierra Club]] tallies about $552 million across the orders through Sept. 14, and DOE claims about $50 billion in avoided new build ([Canary](https://www.canarymedia.com/articles/fossil-fuels/trump-pro-coal-policies-costing-us)).

Net coal capacity is down 0.8 GW year to date. Owners list 3.6 GW more for 2026, then 6.2 GW in 2027, 12.1 GW in 2028, 3.3 GW in 2029 and 3.5 GW in 2030 ([EIA Tables 6.1](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_01), [6.6](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_06)). The 2026 list needs reading closely: 2.6 GW of it is [[Culley 2 Emergency Orders|Culley 2]], Craig 1, Schahfer 17-18 and Campbell 1-3, all under orders. If those orders hold, 2026 retirements top out near 1.8 GW, the 0.8 GW already gone plus Sherco 1 (680 MW) and Comanche 2 (335 MW) scheduled for December. That would be below 2025's total (my inference). The 2028 entries include Rockport 1-2 at 1,300 MW each and Cumberland 1 at 1,239 MW.

[[Environmental Protection Agency|EPA]] finalized [[Partial Repeal of the Carbon Pollution Standards|partial repeal of the Carbon Pollution Standards]] on [Sept. 17, 2026](https://www.govinfo.gov/content/pkg/FR-2026-09-17/html/2026-19071.htm). The 2024 mercury and air toxics update went in [February 2026](https://www.govinfo.gov/content/pkg/FR-2026-02-24/html/2026-03638.htm), and steam-electric effluent deadlines were [extended](https://www.govinfo.gov/content/pkg/FR-2025-12-31/html/2025-24102.htm). New coal remains a study: DOE gave $18.5 million to a 1.6-GW West Virginia FEED study that is not a committed project ([POWER, June 16, 2026](https://www.powermag.com/a-new-coal-plant-in-the-u-s-once-unthinkable-now-a-strong-maybe/)).

### Nuclear

[[Holtec International|Holtec]] began loading 204 assemblies at [[Palisades Restart|Palisades]] in late August and announced a hold on Sept. 21 after an assembly tilted. [[Nuclear Regulatory Commission|NRC]] approved a one-time license change, the assembly is now in the [[Spent Fuel Pool|spent fuel pool]], and completing fuel load, testing and inspections still lie ahead ([WNN, Oct. 26, 2026](https://www.world-nuclear-news.org/articles/tilted-fuel-assembly-retrieved-from-palisades-plant), [ANS, Oct. 16, 2026](https://www.ans.org/news/2026-10-16/article-8495/nrc-allows-alternate-approach-to-removing-tilted-fuel-assembly-at-palisades/)). I found no firm return-to-service date. Crane targets 2027, with a $1 billion [[Federal Loan Guarantee|DOE loan]] and a $1.6 billion budget ([POWER](https://www.powermag.com/nuclear-plant-restarts-show-what-government-can-do-with-a-clear-mandate/), [Canary](https://www.canarymedia.com/articles/nuclear/constellation-google-nuclear-uprates)). [[Duane Arnold Restart|Duane Arnold]] (615 MW) closed a $1.9 billion loan, has a 25-year [[Google]] [[Power Purchase Agreement|PPA]] and targets Q1 2029 ([POWER, Sept. 8, 2026](https://www.powermag.com/doe-closes-1-9-billion-loan-to-restart-duane-arnold-nuclear-plant/)).

On uprates, DOE issued conditional commitments in October of up to $5 billion for nearly 1.1 GW at [[Constellation Energy|Constellation]] and up to $4.2 billion for 433 MW at [[Vistra]] ([DOE](https://www.energy.gov/articles/fact-sheet-project-uprise-delivering-president-trumps-agenda-unleash-american-nuclear)). Constellation stresses that this is not a final decision to proceed ([Canary, Oct. 28, 2026](https://www.canarymedia.com/articles/nuclear/doe-5b-loan-constellation-energy)).

The NRC rulebook moved quickly in 2026. Final rules cover [Part 53](https://www.govinfo.gov/content/pkg/FR-2026-03-30/html/2026-06048.htm) (Mar. 30), [mandatory hearing flexibility](https://www.govinfo.gov/content/pkg/FR-2026-04-15/html/2026-07301.htm) (Apr. 15), a [new-reactor generic EIS](https://www.govinfo.gov/content/pkg/FR-2026-04-24/html/2026-08015.htm) (Apr. 24), [DOE and War Department design reviews](https://www.govinfo.gov/content/pkg/FR-2026-10-26/html/2026-21801.htm) (Oct. 26, effective Nov. 25) and [contested-hearing time limits](https://www.ans.org/news/2026-10-30/article-8546/nrc-finalizes-rule-setting-time-limits-for-contested-hearings/) (Oct. 30). Proposals cover [Part 57 microreactors](https://www.govinfo.gov/content/pkg/FR-2026-05-01/html/2026-08550.htm), [radiation protection replacing ALARA](https://www.govinfo.gov/content/pkg/FR-2026-07-15/html/2026-14208.htm), [licensing modernization](https://www.govinfo.gov/content/pkg/FR-2026-07-16/html/2026-14341.htm) and [regulatory enhancements](https://www.govinfo.gov/content/pkg/FR-2026-09-24/html/2026-19568.htm). The [[AP1000]] certification renewal, valid through 2066, is a direct final rule with comments due Nov. 13 and an effective date of Dec. 28 ([ANS, Oct. 16, 2026](https://www.ans.org/news/2026-10-16/article-8493/nrc-oks-westinghouse-ap1000-design-certification-revision-renewal/)).

Actual new projects are few. As of Sept. 23 only [[TerraPower]] and [[Kairos Power|Kairos]] held NRC construction permits. [[X-energy]] expects its permit in early 2027, Dow's investment decision comes no earlier than 2028, and its cost estimate is still the 2023 $4.75-5.75 billion ([Canary](https://www.canarymedia.com/articles/nuclear/federal-funding-x-energy-small-nuclear-reactor)). [[American Electric Power|AEP]], [[Amazon]] and X-energy plan 12 Xe-100s in Indiana, subject to a final decision ([WNN](https://www.world-nuclear-news.org/articles/aep-amazon-and-x-energy-plan-12-smr-plant)). BWRX-300 deliveries are set for Ontario in 2030 and [[Tennessee Valley Authority|TVA]] in 2032 ([Utility Dive, Oct. 30, 2026](https://www.utilitydive.com/news/hitachi-sees-rise-in-nuclear-revenue-as-smr-delivery-date-approaches/873327/)). Five DOE pilot reactors reached criticality by Aug. 5, though [[Oklo]]'s Groves is authorized for no more than 100 watts-electric ([POWER, Aug. 6, 2026](https://www.powermag.com/oklos-groves-becomes-fifth-doe-pilot-reactor-to-reach-criticality-first-on-private-land/)).

### Offshore wind

US capacity is 971 MW with 3.4 GW planned in the next 12 months ([EIA Table 6.1](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_01)). South Fork, Vineyard Wind 1 and Revolution (704 MW, $6.2 billion) are complete. Coastal Virginia (2.6 GW) has delivered power since March and finishes in 2027, as do Empire and Sunrise ([Canary, Sept. 18, 2026](https://www.canarymedia.com/articles/offshore-wind/revolution-installs-last-turbine-despite-trump)). BNEF cut its 2035 US forecast from 39 GW to 6 GW (same source). The new front is remand of issued permits. Interior moved Oct. 9 to remand Revolution's plan ([Canary, Oct. 13, 2026](https://www.canarymedia.com/articles/offshore-wind/trump-reevaluate-permit-revolution-wind-orsted)), and DOJ sought the same for New England Wind and Maryland Offshore Wind ([Canary, Oct. 21, 2026](https://www.canarymedia.com/articles/offshore-wind/trump-admin-another-attack-offshore-wind)). A bipartisan Senate permitting bill is at risk as a result ([Canary, Oct. 23, 2026](https://www.canarymedia.com/articles/politics/permitting-bill-offshore-wind)). [[ISO New England|ISO-NE]] wind output ran 68% above 2025 through nine months, on capacity up 47% to 2.5 GW ([EIA, Oct. 14, 2026](https://www.eia.gov/todayinenergy/detail.php?id=68304)).

### Onshore wind, solar, storage, geothermal and hydro

Onshore wind stands at 165.1 GW, up 6.2 GW year to date ([EIA Table 6.1](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_01)), with [[SunZia]] (3,650 MW) slated for June 2026 operation ([EIA, June 12, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67766)). Solar PPAs have typically run $25-35/MWh in [[California Independent System Operator|CAISO]] and the non-[[Independent System Operator|ISO]] West and $45-80 elsewhere since 2022, market value rose 32% to $41/MWh in 2025, and solar queues fell 19% to 772 GW ([LBNL, p.4](https://emp.lbl.gov/sites/default/files/2026-10/Utility%20Scale%20Solar%202026%20Edition%20Slides.pdf)). US-assembled modules were at a $0.30/W median on July 9 ([pv magazine](https://pv-magazine-usa.com/2026/07/10/u-s-assembled-module-prices-steady-at-0-30-w/)). [[First Solar]] cut 2026 volume guidance to 16-17 GW ([pv magazine, Oct. 30, 2026](https://pv-magazine-usa.com/2026/10/30/first-solar-posts-58-gross-margin-in-q3-trims-2026-sales-guidance-amid-post-tariff-market-shift/)). Batteries have added 10.8 GW year to date with 23.7 GW planned over the next 12 months ([Table 6.1](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_01)), and all-in hybrid battery capex rose to $413/kWh in 2025 ([LBNL, p.4](https://emp.lbl.gov/sites/default/files/2026-10/Utility%20Scale%20Solar%202026%20Edition%20Slides.pdf)).

[[Fervo Energy|Fervo]]'s [[Cape Station First Power|Cape Station]] began selling power in late September. Two more 33-MW units are due by Jan. 1, 2027, and the remaining 400 MW in 2028, at $7,000/kW for Phase 1 and $5,500/kW for Phase 2 ([Canary, Sept. 28, 2026](https://www.canarymedia.com/articles/geothermal/global-first-next-gen-geothermal-fervo)). Its May IPO raised about $1.9 billion ([ThinkGeoEnergy](https://www.thinkgeoenergy.com/rbc-sees-fervo-ipo-reshaping-geothermal-finance/)). Average federal lease bids rose from $5.57/acre in 2020 to about $112 so far in 2026 ([ThinkGeoEnergy](https://www.thinkgeoenergy.com/us-federal-geothermal-lease-bids-head-for-a-record-in-2026/)). US capacity is 2.7 GW ([Table 6.1](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_01)). Hydro generation is up 4.2% year to date against a weak 2025, and the pipeline is thin, with about 350 MW of conventional hydro planned through 2031 ([Tables 1.1](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_1_01), [6.5](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_05)). Hull Street agreed in May to buy FirstLight USA, including the 1,168-MW Northfield Mountain pumped storage plant, a sign that hydro now trades as flexibility ([POWER, May 20, 2026](https://www.powermag.com/hull-street-energy-scales-hydro-footprint-with-acquisition-of-firstlight-usa/)).

### What I could not confirm

I could not confirm whether DOE sought rehearing or certiorari in *[[Michigan v. Department of Energy|Michigan v. DOE]]*, though [[Consumers Energy]] expects an appeal and further orders ([CMS 10-Q](https://www.sec.gov/Archives/edgar/data/811156/000081115626000032/cms-20260930.htm)). Other gaps are Palisades' restart date, the [[US International Trade Commission|USITC]] final injury outcome and duty rates for India, Indonesia and Laos, whether heavy-frame turbines and large transformers fall in the 15% metals band, and whether BNEF's $2,157/kW is overnight or all-in. Q3 results for Constellation, NRG and [[Talen Energy|Talen]] were not available, and SEC, [[Bloomberg]] and ACP or [[Solar Energy Industries Association|SEIA]] Q3 data were unreachable. EIA's own hydro figures conflict: Today in Energy shows 245 BkWh for 2025 above a low 2024, while Table 1.1 shows 241.3 TWh below 242.9 TWh.

## Live Debates

### Is the turbine cycle durable or a bubble?

The durable case: 122 GW under contract, reservations to 2032, "no slot exits," and a book that is 80% traditional customers ([Utility Dive](https://www.utilitydive.com/news/ge-vernova-in-9b-deal-to-buy-high-voltage-manufacturer-as-gas-turbine-orde/873223/)). OEM expansion also looks disciplined. Brough thinks the makers are still wary of a bubble and will not overbuild ([Latitude](https://www.latitudemedia.com/news/the-new-landscape-for-gas-turbines/)). The peak case: net additions slowed to 6 GW, management guides 2027 to that slower pace, and [[Jefferies]] calls it "soft guidance" ([Utility Dive](https://www.utilitydive.com/news/ge-vernova-in-9b-deal-to-buy-high-voltage-manufacturer-as-gas-turbine-orde/873223/)). Only 9.4 GW of reported US gas after 2026 is being built, and about 59 GW is planned through 2030 against a global GE book of 122 GW. Either much of that book is non-US or US plans lag orders. My read: William Blair's "normalization, not a peak" fits Q3, and a single slot exit would change it.

### Is new gas still the cheapest firm power?

[[Lazard]] calls [[Combined-Cycle Gas Turbine|CCGT]] "the lowest-cost dispatchable power in high-demand and low-cost-gas environments," with [[Henry Hub]] near $3 ([Lazard, p.4](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf), [STEO](https://www.eia.gov/outlooks/steo/archives/oct26.pdf)). The other side notes that Lazard's own capital range trails quotes, and [[GridLab]] argues public datasets understate market cost ([APPA](https://www.publicpower.org/periodical/article/new-report-finds-rising-cost-new-gas-plants-outpacing-planning-assumptions)). My read: gas is still the cheapest firm option at scale, on a 2030s delivery date. For power before 2030 the alternatives are uprates, batteries and paying up for on-site machines.

### Do renewables still win once firmed?

Lazard finds renewables "broadly cost-competitive" with CCGT after firming ([p.4](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf)), and [[Lawrence Berkeley National Laboratory|LBNL]] finds solar's 2025 market value above the generation cost of 2024 plants ([p.4](https://emp.lbl.gov/sites/default/files/2026-10/Utility%20Scale%20Solar%202026%20Edition%20Slides.pdf)). In [[PJM Interconnection|PJM]], no theoretical new wind recovered levelized cost in 2025 in any zone analyzed, though solar did in four of five zones with [[Renewable Energy Certificate|RECs]] at 69% of [[Generator Net Revenue|net revenue]] ([IMM 2025 §7](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec7.pdf)). My read: the answer is regional and depends on the [[Net Cost of New Entry|Net CONE]] vintage. At 2028/29 Net CONE, firmed PJM solar near $154/MWh does not beat a CC, while [[California Independent System Operator|CAISO]]'s $92 with storage-based firming does.

### Is ELCC measuring reliability or picking winners?

PJM's monitor calls [[Effective Load Carrying Capability|ELCC]] a "flawed form" of accreditation, with volatile factors that undervalue gas and overvalue [[Demand Response|demand response]] and storage ([IMM Q2 2026 §7, p.2](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf)). The ratings in the table above support the volatility charge: CT moved 61%, 67%, 59% across three auctions. Defenders answer that accreditation has to reflect what shows up at risky hours, and Goggin's testimony says gas was the majority of generator outages in recent winter events ([testimony, Mar. 17, 2026](https://d1dth6e84htgma.cloudfront.net/03_17_2026_ENG_Testimony_Goggin_9c06568654.pdf)). My read: the method is sound and the instability is a real financing cost, because a lender cannot underwrite a number that moves eight points a year.

### Does a capped capacity market deliver new supply?

PJM's collar saved an estimated $13.3 billion in 2028/29 against its simulated uncapped result ([BRA report, Appendix](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)). PJM itself says a cap can reduce investment and supply, and only 524.7 MW of new and uprated generation cleared. My read: Worked example 3 shows the cap matters only in the higher-cost cases. The bigger constraints are slots, [[Interconnection|interconnection]] and the lack of a long contract, which is why the backstop's term may matter more than its price.

### Does 202(c) protect reliability or override planning?

[[US Department of Energy|DOE]] says taking reliable generation offline "compromises energy reliability" ([POWER](https://www.powermag.com/court-rules-against-trump-order-to-keep-michigan-coal-fired-plant-operating/)), and it earlier cited [[Organization of MISO States|OMS]]-[[Midcontinent Independent System Operator|MISO]] deficits of 1.4 GW in 2027 growing to 8.2 GW by 2030 ([POWER log](https://www.powermag.com/doe-has-issued-more-than-40-section-202c-emergency-orders-since-may-2025-heres-an-updated-log)). The court replied that DOE's reading "invites frequent federal interventions that are unsupported by the statute" ([opinion, p.33](https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159-2192454.pdf)). The June 2026 OMS-MISO survey now shows a turnaround from those deficits ([Utility Dive, June 4, 2026](https://www.utilitydive.com/news/oms-miso-survey-resource-outlook-generation/821973/)). [[Schahfer Emergency Orders|Schahfer]] was partly broken when ordered, and [[CenterPoint Energy|CenterPoint]] asked not to renew Culley ([Canary](https://www.canarymedia.com/articles/fossil-fuels/trump-coal-plant-orders-retiring-map)). My read: the evidentiary bar is now higher, and the next [[J.H. Campbell Emergency Orders|Campbell order]] will show whether DOE changes what it writes.

### Is coal competitive or a subsidized relic?

Coal's case: MISO's 2025 [[Dark Spread|dark spread]] of $23/MWh beat the [[Spark Spread|spark spread]] of $14 ([EIA, May 20, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67705)), and PJM's rating pays coal at 84%. The other case: PJM's new-coal [[Levelized Cost of Energy|LCOE]] is $230/MWh, generation is down 8.7% year to date, and the monitor finds new solar and wind competitive with existing coal once credits and RECs are counted ([IMM 2025 §7](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec7.pdf)). The [[Environmental Defense Fund]] counts 90 of 184 operating coal plants as receiving federal support ([Canary](https://www.canarymedia.com/articles/fossil-fuels/trump-pro-coal-policies-costing-us)). My read: existing coal is a capacity asset with a fuel-price option. Coal's 2025 rebound came with MISO gas prices up 63% and coal up 3%, so it says little about 2030.

### Are NRC reforms transformative or marginal?

Reform advocates point to [[NRC Part 53|Part 53]], hearing limits, faster design reviews and proposed flexibility to change designs during construction, which could have helped at Vogtle ([Canary, Sept. 30, 2026](https://www.canarymedia.com/articles/nuclear/wholesale-revision-us-nuclear-rules)). Skeptics note [[Nuclear Regulatory Commission|NRC]]'s own estimates: $9.53 million a year from replacing [[As Low As Reasonably Achievable|ALARA]] and $15.1-22.2 million from the latest package, against multibillion-dollar plants (same source). Overruns have long had non-regulatory roots ([Eash-Gates et al. 2020](https://doi.org/10.1016/j.joule.2020.10.001)). My read: reform shortens schedules and lowers financing risk. Lazard's sensitivity shows why that counts, since a 2.3-point lower [[Weighted Average Cost of Capital|WACC]] cuts average nuclear LCOE from $215 to $153/MWh ([p.11](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf)). Cost will depend on construction, not rules.

### Should federal credit go to assets already earning surpluses?

DOE and [[Alliant Energy|Alliant]] say lower borrowing costs flow to customers in the regulated case ([POWER](https://www.powermag.com/doe-closes-5-1b-loan-package-for-alliants-iowa-wisconsin-gas-power-and-battery-storage-buildout/)), and uprates are the fastest firm clean supply ([Canary](https://www.canarymedia.com/articles/nuclear/constellation-google-nuclear-uprates)). Against that, every PJM nuclear plant shows a 2026 forward surplus of about $21-61/MWh with no subsidy ([IMM Q2 2026, Table 7-30](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf)), and at about $4,800/kW an uprate costs more per kW than utility [[Hybrid Power Plant|solar plus storage]], a new CC, or Crane's $1.6 billion restart ([Canary](https://www.canarymedia.com/articles/nuclear/constellation-google-nuclear-uprates)). My read: the case for federal money is strongest for regulated customers and weakest for a merchant fleet that could finance uprates against a 20-year [[Google]] [[Power Purchase Agreement|PPA]].

### Do tariffs build an industry or tax deployment?

US polysilicon share fell from 50% in 2005 to under 2% in 2024, and the cell and wafer gap is the stated target ([Proclamation 11052](https://www.govinfo.gov/content/pkg/FR-2026-08-11/html/2026-16400.htm)). On the other side, a $0.38/W floor sits above the $0.30/W US-assembled median, Lazard names tariff pass-through as a driver of higher LCOE ([p.4](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf)), and small buyers paid up to $0.56/W in one distributor's Q1 data ([pv magazine, June 30, 2026](https://pv-magazine-usa.com/2026/06/30/tariff-walls-and-domestic-constraints-squeeze-u-s-solar-buyers/)). An $0.08/W move adds about $5/MWh to solar LCOE at a 10.5% charge rate and 24% [[Capacity Factor|capacity factor]] (my arithmetic), near the top of [[LevelTen Energy|LevelTen]]'s $3-7/MWh estimate. My read: it is a tax today. The biggest protected winner already has a 58% gross margin, and cell capacity is the test.

### Is offshore wind a security risk or a reliability asset?

[[Proclamation 11074]] cites radar clutter, cybersecurity and intermittency ([FR, Oct. 28, 2026](https://www.govinfo.gov/content/pkg/FR-2026-10-28/html/2026-22049.htm)). PJM rates [[Offshore Wind Power|offshore wind]] at 65% for 2029/30, above a gas CT at 59%, and Canary reports Vineyard and South Fork performed during Fern ([Canary](https://www.canarymedia.com/articles/offshore-wind/revolution-installs-last-turbine-despite-trump)). My read: permit remand matters beyond offshore wind, because the finality of a federal approval is what [[Project Finance|project finance]] lends against.

### Can enhanced geothermal reach gas parity?

Phase 2 at $5,500/kW against $7,000 for Phase 1, Lazard's $67-111 range, and the added value of flexible operation all support the case ([Canary](https://www.canarymedia.com/articles/geothermal/global-first-next-gen-geothermal-fervo), [Ricks et al. 2024](https://doi.org/10.1038/s41560-023-01437-y)). Lazard's illustrative new-build case, at $7,000/kW and $160/kW-year of O&M, costs $107/MWh, or a $78 midpoint with the [[Investment Tax Credit|ITC]] ([pp.7-8](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf)). Phase 2 is still about 2.5 times [[BloombergNEF|BNEF]]'s gas capex, and Mazama's CEO calls [[Superhot Rock Geothermal|superhot rock]] "almost essential" ([Canary](https://www.canarymedia.com/articles/geothermal/mazama-energy-raises-135m-oregon-geothermal)). My read: repeatable block delivery matters more than any one cost number, and the Jan. 1 units are the first real test.

## What Practitioners Watch

### Dated calendar

| Date | Event | Why it matters |
|---|---|---|
| Nov. 6, 2026 | [Vistra Q3 results](https://investor.vistracorp.com/news/default.aspx) | First [[Independent Power Producer\|IPP]] read on 2027 hedges and contracting. I could not confirm [[Constellation Energy\|Constellation]], NRG or [[Talen Energy\|Talen]] dates |
| Nov. 10, 2026 | [STEO](https://www.eia.gov/outlooks/steo/report/natgas.php) | Gas and power price path |
| Nov. 13, 2026 | [AP1000 comment deadline](https://www.ans.org/news/2026-10-16/article-8493/nrc-oks-westinghouse-ap1000-design-certification-revision-renewal/) | Significant adverse comment could disrupt the direct final rule |
| Nov. 14, 2026 | [Campbell order expires](https://www.energy.gov/articles/energy-secretary-keeps-coal-fired-generation-operational-midwest) | First renewal after *[[Michigan v. Department of Energy\|Michigan v. DOE]]* |
| Nov. 17, 2026 | [BLM Idaho geothermal sale](https://www.thinkgeoenergy.com/us-federal-geothermal-lease-bids-head-for-a-record-in-2026/) | Land scarcity [[Signal Energy\|signal]] |
| Nov. 24, 2026 | [Electric Power Monthly](https://www.eia.gov/electricity/monthly/) | September data and status changes |
| Nov. 25, 2026 | [NRC design review rule effective](https://www.govinfo.gov/content/pkg/FR-2026-10-26/html/2026-21801.htm) | Fast path for later units |
| Dec. 4, 2026 | [Polysilicon floors and duties](https://www.govinfo.gov/content/pkg/FR-2026-08-11/html/2026-16400.htm) | Module floor of $0.38/W |
| December 2026 | [Sherco 1, Comanche 2 retirements](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_06) | Whether [[US Department of Energy\|DOE]] reaches further |
| Dec. 9-15; results Dec. 22 | [PJM 2029/30 auction](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.xlsx) | Cap at $337.83. Watch the shortfall and new MW more than price |
| Dec. 24, 2026 | [DOE equipment rules due](https://www.projectfinance.law/publications/trump-bans-more-power-equipment) | Scope of the 24-country ban |
| Dec. 28, 2026 | [AP1000 rule effective](https://www.ans.org/news/2026-10-16/article-8493/nrc-oks-westinghouse-ap1000-design-certification-revision-renewal/) | Reference-plant standard |
| Dec. 31, 2026 | [Treasury FEOC tables due](https://www.irs.gov/pub/irs-drop/n-26-15.pdf) | Sets material assistance math |
| Jan. 1, 2027 | [Fervo's next two units](https://www.canarymedia.com/articles/geothermal/global-first-next-gen-geothermal-fervo) | [[Enhanced Geothermal System\|EGS]] repeatability |
| January 2027 | [GE Vernova Q4](https://www.utilitydive.com/news/ge-vernova-in-9b-deal-to-buy-high-voltage-manufacturer-as-gas-turbine-orde/873223/) | The 130-GW target |
| Early 2027 | [X-energy construction permit](https://www.canarymedia.com/articles/nuclear/federal-funding-x-energy-small-nuclear-reactor) | First high-temperature gas reactor power permit |
| Mar. 1-28, 2027 | [PJM backstop window](https://insidelines.pjm.com/pjm-files-amended-reliability-backstop-proposal/) | Filed Nov. 9, 2026, not ruled on as of [Dec. 22](https://www.pjm.com/-/media/DotCom/documents/ferc/filings/2026/20261222-er27-454-000.pdf). Sets new-entry price discovery |
| About Apr. 20, 2027 | [Wind Section 232 update](https://www.govinfo.gov/content/pkg/FR-2026-10-28/html/2026-22049.htm) | My arithmetic on the 180 days |
| 2027 | [Crane target](https://www.powermag.com/nuclear-plant-restarts-show-what-government-can-do-with-a-clear-mandate/) | Firm supply |
| Dec. 31, 2027 | [Wind and solar placed-in-service cutoff](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm) and end of the [metals annex](https://www.govinfo.gov/content/pkg/FR-2026-04-09/html/2026-06960.htm) | Late-stage cliff for projects that did not start in time |
| End of 2030 | [Continuity limit for 2026 starts](https://www.irs.gov/pub/irs-drop/n-25-42.pdf) | End of safe-harbored wind and solar (my reading) |

### Recurring releases

[[Energy Information Administration|EIA]]'s [Electric Power Monthly](https://www.eia.gov/electricity/monthly/) and Form 860M arrive with about a two-month lag. Watch status codes in Table 6.5 and scheduled dates in Table 6.6. Today in Energy carries the annual additions and retirements outlooks each February ([example](https://www.eia.gov/todayinenergy/detail.php?id=67205)). The [PJM IMM's quarterly Section 7](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf) has new-entrant [[Generator Net Revenue|net revenue]], nuclear margins and the transaction table, and January-September is next. [Lazard LCOE+](https://www.lazard.com/research-insights/levelized-cost-of-energyplus-lcoeplus/) is annual. [[Lawrence Berkeley National Laboratory|LBNL]]'s [solar](https://emp.lbl.gov/utility-scale-solar) and [wind](https://emp.lbl.gov/wind-technologies-market-report) reports came out in October and August this year. The [Federal Register](https://www.federalregister.gov/) catches [[Nuclear Regulatory Commission|NRC]] rules, proclamations and [[Antidumping and Countervailing Duty|AD/CVD]] actions first.

### Indicators and what would change the view

| Indicator | Latest | Bullish for build-out if | Bearish if |
|---|---|---|---|
| GE gas under contract | 122 GW (Q3 2026) | At least 130 GW at year-end | Any slot exit |
| Heavy-frame pricing | +50% order pricing, 2026 | Holds as mix normalizes | Falls like for like |
| EIA 860M gas status | 9.4 of 63.5 GW building | P and L move to U and V | Dates slip right |
| Existing gas deals | $1,065/kW (2026) | Rises toward new build | Falls on load doubts |
| [[PJM Interconnection\|PJM]] capacity | At cap, 6,831 MW short | New supply well above 525 MW | New supply stays near 0.5 GW |
| CC recovery, PJM | 80% (2025) | Above 100% for 2026 | Falls with gas or load |
| [[Henry Hub]] | $2.93 June-August; $3.16 for 2027 | Stable near $3 | Spike, at $6.37/MWh per $1 |
| Solar and storage plans | 44.6 and 23.7 GW next 12 months | Realized at 80% or more | Slip on [[Prohibited Foreign Entity\|FEOC]] or tariffs |
| State gas decisions | North Carolina denial, Sept. 18 | Approvals with load tests | More denials |
| Permit remands | Revolution pending | Courts refuse remand | Remand granted |

Latest values are from sections above. Henry Hub's June-August average is from [EIA, Sept. 25, 2026](https://www.eia.gov/todayinenergy/detail.php?id=68204). Recovery is from [IMM 2025, Table 7-11](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec7.pdf).

## Common Misconceptions

| Claim | What is true |
|---|---|
| [[Levelized Cost of Energy\|LCOE]] is a price | It is a benchmark at assumed inputs. Solar is $69 at [[Lazard]], $61 at [[Lawrence Berkeley National Laboratory\|LBNL]] and $124 at the [[PJM Interconnection\|PJM]] monitor, even with a 30% [[Investment Tax Credit\|ITC]] in the last |
| New-build cost is the right test for an existing plant | Existing plants compare marginal and [[Avoidable Cost Rate\|avoidable cost]] against price. A CC's avoidable cost is about a quarter of a new CC's levelized cost |
| $222,790 is the cost of a $1,345/kW plant | The monitor's sensitivity base is $2.61 billion of capital, against $1.91 billion overnight. Scaling one by the other overstates the gap for any new build |
| Turbine price is plant price | The "$2,500/kW" headline is for 20-35 MW units ([Latitude](https://www.latitudemedia.com/news/the-new-landscape-for-gas-turbines/)). Plant-proper [[Engineering Procurement and Construction Contract\|EPC]] is the larger number |
| GE's order price rose 50%, so plants cost 50% more | Mix drives part of it. Per-kW pricing should dip next quarter on fewer aeroderivatives and more 50-Hz units ([Utility Dive](https://www.utilitydive.com/news/ge-vernova-in-9b-deal-to-buy-high-voltage-manufacturer-as-gas-turbine-orde/873223/)) |
| Falling slots mean cancellations | GE's slots fell in Q3 because 13 GW converted to orders ([8-K](https://www.sec.gov/Archives/edgar/data/0001996810/000199681026000162/gev3q2026form8-k10282026.pdf)) |
| A slot or an [[Energy Information Administration\|EIA]] plan is a US plant | GE's book is global, and 59% of reported 2027-and-later US gas has not started regulatory approval. Table 6.5 lists Fermi's four 1,117-MW reactors at that status too |
| EIA planned retirements will happen | Table 6.6 lists Campbell for November 2026 while it is under federal order |
| [[Capacity Factor\|Capacity factor]] is capacity value | Solar runs at 24% and rates 7% in PJM. [[Offshore Wind Power\|Offshore wind]] rates above a gas CT. A CC rates 75%, not 100% |
| [[Installed Capacity Rating\|Nameplate]] equals net summer | [[Fervo Energy\|Fervo]] calls each block 33 MW, EIA lists 30 MW ([Table 6.5](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_05)) |
| Fleet capacity factor is a new unit's | PJM's model CT ran 62% in H1 2026 against a 13.6% fleet average |
| Delayed retirements mean more coal burn | Generation rose 12.7% in 2025 and fell 8.7% in 2026 year to date ([Table 1.1](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_1_01), computed) |
| "Tax credits are gone" | Safe-harbored wind and solar can run to 2030, and storage, geothermal, nuclear and hydro keep credits for starts into 2035 |
| A [[Section 232 of the Trade Expansion Act\|Section 232]] finding is a tariff | [[Proclamation 11074]] orders negotiations. Polysilicon got floors and duties. Wind has neither yet |
| A [[Conditional Commitment\|conditional commitment]] is a loan | [[Constellation Energy\|Constellation]] says no final decision has been made on any uprate. The same goes for [[US Department of Energy\|DOE]]'s $99 million geothermal list ([ThinkGeoEnergy](https://www.thinkgeoenergy.com/news-roundup-the-geothermal-projects-eligible-for-99m-funding-from-the-us-doe/)) |
| Criticality is electricity | [[Oklo]]'s Groves is authorized for at most 100 watts-electric |
| [[Henry Hub]] is a plant's fuel price | Fern showed the gap. Lazard also flags pipeline deliverability as a limit on gas capacity value ([p.4](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf)) |
| Data centers are the turbine book | About 20% of GE's, by its own count |

A habit that catches most of these: ask of any number whether it is nameplate or accredited, global or US, order or shipped, planned or under construction, conditional or closed, existing or new, and levelized at what return.

## Go Deeper

- [PJM IMM State of the Market, Section 7](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec7.pdf). The best public accounting of what each technology earns and costs, including nuclear plant by plant and retirement risk. Read the footnotes.
- [Lazard LCOE+ v19](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf). The standard cost benchmark. Pages 16-18 and 26-29 are worth more than the headline chart.
- [LBNL Utility-Scale Solar, 2026 Edition](https://emp.lbl.gov/sites/default/files/2026-10/Utility%20Scale%20Solar%202026%20Edition%20Slides.pdf) and [Land-Based Wind, 2026 Edition](https://emp.lbl.gov/sites/default/files/2026-08/FIGURE%20FILE_Land-Based%20Wind%20Energy%20Technology%20Update_2026%20Edition.pdf). Empirical cost, performance and market value, built from plant data.
- [EIA Table 6.5](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_05). The status column is the fastest antidote to pipeline headlines.
- [Joskow 2011](https://doi.org/10.1257/aer.101.3.238). Why intermittent and dispatchable plants cannot be compared on $/MWh alone.
- [Hirth 2013](https://doi.org/10.1016/j.eneco.2013.02.004). Market value falls with penetration, and the [[Value Factor|value factor]] as a measure.
- [Ueckerdt et al. 2013](https://doi.org/10.1016/j.energy.2013.10.072). [[System Levelized Cost of Energy|System LCOE]], the academic parent of firming adders.
- [Eash-Gates et al. 2020](https://doi.org/10.1016/j.joule.2020.10.001). Where US nuclear cost overruns came from.
- [*Michigan v. DOE*](https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159-2192454.pdf). The clearest account of who owns [[Resource Adequacy|resource adequacy]], and why it is not [[US Department of Energy|DOE]].

## Sources

Page numbers are PDF page indices. Worked examples and aggregations marked as mine were run in code. SEC filings returned 403 in this session: [[GE Vernova]]'s figures come from a search extract of the 8-K corroborated by Utility Dive, and the CMS figure comes from the Grid Fundamentals guide. [[Bloomberg]] is paywalled, so [[BloombergNEF|BNEF]]'s figures come from a search extract and Canary's restatement. The Utility Dive opinion piece and several trade articles were read for the research notes and not re-fetched for this guide. [[PJM Interconnection|PJM]]'s [[Net Cost of New Entry|Net CONE]] table could not be read as text here, so the $325.7/MW-day figure rests on the capacity research notes. The Goggin testimony was read for the Grid Fundamentals guide.

Statutes, orders and rules

1. [[One Big Beautiful Bill Act|Public Law 119-21]], [[Wind and Solar Construction-Start Deadline|July 4]], 2025. https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm
2. 26 U.S.C. [[Clean Electricity Production Credit|45Y]], as amended. https://www.law.cornell.edu/uscode/text/26/45Y
3. 26 U.S.C. [[Clean Electricity Investment Credit|48E]], as amended. https://www.law.cornell.edu/uscode/text/26/48E
4. [[IRS Notice 2025-42]]. https://www.irs.gov/pub/irs-drop/n-25-42.pdf
5. [[IRS Notice 2026-15]]. https://www.irs.gov/pub/irs-drop/n-26-15.pdf
6. [[Internal Revenue Service|IRS]], 2026 [[Inflation Adjustment Factor|inflation factor]] and amounts for Section 45Y, 91 FR 56942, Sept. 4, 2026. https://www.govinfo.gov/content/pkg/FR-2026-09-04/pdf/2026-18105.pdf
7. Proclamation 11021, Apr. 2026. https://www.govinfo.gov/content/pkg/FR-2026-04-09/html/2026-06960.htm
8. Proclamation 11032, June 1, 2026. https://www.govinfo.gov/content/pkg/FR-2026-06-04/html/2026-11314.htm
9. [[Proclamation 11052]], polysilicon, Aug. 2026. https://www.govinfo.gov/content/pkg/FR-2026-08-11/html/2026-16400.htm
10. [[Bureau of Industry and Security|BIS]] temporary final rule, Sept. 24, 2026. https://www.govinfo.gov/content/pkg/FR-2026-09-24/html/2026-19537.htm
11. [[Proclamation 11074]], wind, Oct. 22, 2026. https://www.govinfo.gov/content/pkg/FR-2026-10-28/html/2026-22049.htm
12. Solar [[Antidumping and Countervailing Duty|AD/CVD]] finals, Apr. 25, 2025. https://www.govinfo.gov/content/pkg/FR-2025-04-25/html/2025-07136.htm
13. Solar AD/CVD finals, Sept. 16, 2026. https://www.govinfo.gov/content/pkg/FR-2026-09-16/html/2026-18947.htm
14. Executive Order 14389, Feb. 20, 2026. https://www.govinfo.gov/content/pkg/FR-2026-02-25/html/2026-03832.htm
15. Section 122 proclamation, Feb. 2026. https://www.govinfo.gov/content/pkg/FR-2026-02-25/html/2026-03824.htm
16. Executive order on coal and the War Department, Feb. 11, 2026. https://www.govinfo.gov/content/pkg/FR-2026-02-17/html/2026-03156.htm
17. [[Environmental Protection Agency|EPA]], [[Carbon Pollution Standards]] partial repeal, Sept. 17, 2026. https://www.govinfo.gov/content/pkg/FR-2026-09-17/html/2026-19071.htm
18. EPA, mercury and air toxics rule, Feb. 24, 2026. https://www.govinfo.gov/content/pkg/FR-2026-02-24/html/2026-03638.htm
19. EPA, steam-electric effluent deadlines, Dec. 31, 2025. https://www.govinfo.gov/content/pkg/FR-2025-12-31/html/2025-24102.htm
20. [[Nuclear Regulatory Commission|NRC]], [[NRC Part 53|Part 53]], Mar. 30, 2026. https://www.govinfo.gov/content/pkg/FR-2026-03-30/html/2026-06048.htm
21. NRC, mandatory hearings, Apr. 15, 2026. https://www.govinfo.gov/content/pkg/FR-2026-04-15/html/2026-07301.htm
22. NRC, new-reactor generic [[Environmental Impact Statement|EIS]], Apr. 24, 2026. https://www.govinfo.gov/content/pkg/FR-2026-04-24/html/2026-08015.htm
23. NRC, proposed [[NRC Part 57|Part 57]], May 1, 2026. https://www.govinfo.gov/content/pkg/FR-2026-05-01/html/2026-08550.htm
24. NRC, proposed radiation protection rule, July 15, 2026. https://www.govinfo.gov/content/pkg/FR-2026-07-15/html/2026-14208.htm
25. NRC, proposed licensing modernization, July 16, 2026. https://www.govinfo.gov/content/pkg/FR-2026-07-16/html/2026-14341.htm
26. NRC, proposed regulatory enhancements, Sept. 24, 2026. https://www.govinfo.gov/content/pkg/FR-2026-09-24/html/2026-19568.htm
27. NRC, design review rule, Oct. 26, 2026. https://www.govinfo.gov/content/pkg/FR-2026-10-26/html/2026-21801.htm
28. [[Federal Energy Regulatory Commission|FERC]], [[Reliability Backstop Procurement|196 FERC ¶ 61,245]], Reliability Backstop Procurement, Sept. 29, 2026. https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf
29. *[[Michigan v. Department of Energy]]*, No. 25-1159 (D.C. Cir. Sept. 11, 2026). https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159-2192454.pdf
30. [[US Department of Energy|DOE]], [[J.H. Campbell Emergency Orders|Campbell order]] announcement, Aug. 2026. https://www.energy.gov/articles/energy-secretary-keeps-coal-fired-generation-operational-midwest

PJM and [[Independent Market Monitor|market monitor]]

31. [[Monitoring Analytics|PJM IMM]], 2025 State of the Market, Section 7. https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec7.pdf
32. PJM IMM, Q2 2026 State of the Market, Section 7. https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf
33. PJM, 2028/2029 [[Base Residual Auction]] Report, July 14, 2026. https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf
34. PJM, 2029/30 planning parameters report, 2026. https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction-report.pdf
35. PJM, [[Effective Load Carrying Capability|ELCC]] class ratings, 2027/28 auction. https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/2027-28-bra-elcc-class-ratings.pdf
36. PJM, ELCC class ratings, 2028/29 auction. https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/28-29-bra-elcc-class-ratings.pdf
37. PJM, ELCC class ratings, 2029/30 auction. https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/29-30-bra-elcc-class-ratings.pdf
38. PJM, [[Reliability Pricing Model|RPM]] auction schedule. https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.xlsx
39. PJM Inside Lines, amended backstop proposal, announced Oct. 29, 2026. https://insidelines.pjm.com/pjm-files-amended-reliability-backstop-proposal/
40. PJM Inside Lines, FERC accepts backstop, 2026. https://insidelines.pjm.com/ferc-accepts-pjm-reliability-backstop-proposal/

[[Energy Information Administration|EIA]] and DOE

41. EIA, [[Electric Power Monthly]]. https://www.eia.gov/electricity/monthly/
42. EIA, EPM Table 1.1. https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_1_01
43. EIA, EPM Table 6.1. https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_01
44. EIA, EPM Table 6.2.A. https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_02_a
45. EIA, EPM Table 6.3. https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_03
46. EIA, EPM Table 6.5. https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_05
47. EIA, EPM Table 6.6. https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_06
48. EIA, EPM Table 6.07.A. https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_07_a
49. EIA, EPM Table 6.07.B. https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_07_b
50. EIA, [[Short-Term Energy Outlook]], Oct. 2026. https://www.eia.gov/outlooks/steo/archives/oct26.pdf
51. EIA, STEO natural gas page. https://www.eia.gov/outlooks/steo/report/natgas.php
52. EIA, Today in Energy, Dec. 8, 2025. https://www.eia.gov/todayinenergy/detail.php?id=66785
53. EIA, Today in Energy, Feb. 19, 2026. https://www.eia.gov/todayinenergy/detail.php?id=67204
54. EIA, Today in Energy, Feb. 20, 2026. https://www.eia.gov/todayinenergy/detail.php?id=67205
55. EIA, Today in Energy, Apr. 13, 2026. https://www.eia.gov/todayinenergy/detail.php?id=67427
56. EIA, Today in Energy, Apr. 14, 2026. https://www.eia.gov/todayinenergy/detail.php?id=67444
57. EIA, Today in Energy, May 20, 2026. https://www.eia.gov/todayinenergy/detail.php?id=67705
58. EIA, Today in Energy, June 12, 2026. https://www.eia.gov/todayinenergy/detail.php?id=67766
59. EIA, Today in Energy, Sept. 25, 2026. https://www.eia.gov/todayinenergy/detail.php?id=68204
60. EIA, Today in Energy, Oct. 14, 2026. https://www.eia.gov/todayinenergy/detail.php?id=68304
61. EIA, Today in Energy, Oct. 30, 2026. https://www.eia.gov/todayinenergy/detail.php?id=68384
62. [[Monthly Electric Generator Inventory|EIA-860M]]. https://www.eia.gov/electricity/data/eia860m/ Scope notice: EIA, Federal Register, Aug. 28, 2025. https://www.govinfo.gov/content/pkg/FR-2025-08-28/html/2025-16450.htm
63. [[Power Plant Operations Report|EIA-923]]. https://www.eia.gov/electricity/data/eia923/
64. EPA, [[Clean Air Markets Program Data]]. https://campd.epa.gov/
65. DOE, Project UPRISE fact sheet, Oct. 2026. https://www.energy.gov/articles/fact-sheet-project-uprise-delivering-president-trumps-agenda-unleash-american-nuclear
66. DOE, [[Conventional Hydropower|Hydropower]] Market Reports. https://www.energy.gov/eere/water/hydropower-market-reports

Cost and price benchmarks

67. [[Lazard]], [[Lazard LCOE+|LCOE+]] v19, July 2026. https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf
68. Lazard, LCOE+ landing page. https://www.lazard.com/research-insights/levelized-cost-of-energyplus-lcoeplus/
69. [[Lawrence Berkeley National Laboratory|LBNL]], Utility-Scale Solar, 2026 Edition slides. https://emp.lbl.gov/sites/default/files/2026-10/Utility%20Scale%20Solar%202026%20Edition%20Slides.pdf
70. LBNL, Utility-Scale Solar page. https://emp.lbl.gov/utility-scale-solar
71. LBNL, [[Onshore Wind Power|Land-Based Wind]], 2026 Edition figures. https://emp.lbl.gov/sites/default/files/2026-08/FIGURE%20FILE_Land-Based%20Wind%20Energy%20Technology%20Update_2026%20Edition.pdf
72. LBNL, wind market report page. https://emp.lbl.gov/wind-technologies-market-report
73. [[LevelTen Energy|LevelTen]], [[Power Purchase Agreement|PPA]] Price Index Q3 2026, Oct. 20, 2026. https://www.leveltenenergy.com/post/levelten-north-american-ppa-price-index-q3-2026
74. Bloomberg on BNEF, Apr. 23, 2026. https://www.bloomberg.com/news/articles/2026-04-23/cost-to-build-natural-gas-fired-power-plant-surges-66-bnef-says
75. [[American Public Power Association|APPA]] on the [[GridLab]] report, 2026. https://www.publicpower.org/periodical/article/new-report-finds-rising-cost-new-gas-plants-outpacing-planning-assumptions
76. [[Crux]], 2026 mid-year market intelligence report. https://www.cruxclimate.com/blog/2026-mid-year-market-intelligence-report-5-takeaways-for-clean-energy-developers
77. [[Energy Institute at Haas]], "Buying time, burning gas," Oct. 5, 2026. https://energyathaas.wordpress.com/2026/10/05/buying-time-burning-gas/

Company, law firm and trade reporting

78. GE Vernova, Q3 2026 8-K, Oct. 28, 2026. https://www.sec.gov/Archives/edgar/data/0001996810/000199681026000162/gev3q2026form8-k10282026.pdf
79. [[Consumers Energy|CMS Energy]], Q3 2026 10-Q. https://www.sec.gov/Archives/edgar/data/811156/000081115626000032/cms-20260930.htm
80. [[Vistra]], investor news. https://investor.vistracorp.com/news/default.aspx
81. Utility Dive, GE Vernova and Trench, Oct. 29, 2026. https://www.utilitydive.com/news/ge-vernova-in-9b-deal-to-buy-high-voltage-manufacturer-as-gas-turbine-orde/873223/
82. Utility Dive, DOE loans, Oct. 2026. https://www.utilitydive.com/news/doe-loans-constellation-alliant-nuclear-gas/873011/
83. Utility Dive, opinion on gas plant costs, Oct. 30, 2026. https://www.utilitydive.com/news/utilities-want-fossil-plants-more-expensive-clean-energy-regulators/833301/
84. Utility Dive, Hitachi and BWRX-300, Oct. 30, 2026. https://www.utilitydive.com/news/hitachi-sees-rise-in-nuclear-revenue-as-smr-delivery-date-approaches/873327/
85. Utility Dive, [[Organization of MISO States|OMS]]-[[Midcontinent Independent System Operator|MISO]] survey, June 4, 2026. https://www.utilitydive.com/news/oms-miso-survey-resource-outlook-generation/821973/
86. Latitude Media with [[Dora Partners]], Oct. 29, 2026. https://www.latitudemedia.com/news/the-new-landscape-for-gas-turbines/
87. Turbomachinery Magazine, July 23, 2026. https://www.turbomachinerymag.com/view/ge-vernova-gas-turbine-backlog-hits-116-gw-as-power-orders-more-than-double
88. POWER, owner-[[Engineering Procurement and Construction Contract|EPC]] model, Aug. 3, 2026. https://www.powermag.com/is-the-power-project-crunch-upending-the-owner-epc-model/
89. POWER, [[Dominion Energy|Dominion]] Cumberland, Oct. 21, 2026. https://www.powermag.com/virginia-officials-give-go-ahead-for-3-gw-dominion-energy-gas-fired-power-station/
90. POWER, [[Ansaldo Energia|Ansaldo]], Sept. 1, 2026. https://www.powermag.com/ansaldo-us-gas-turbine-market-equipment-crunch/
91. POWER, [[Siemens Energy|Omterra]], July 16, 2026. https://www.powermag.com/siemens-energy-will-shed-the-siemens-name-rebrand-as-omterra/
92. POWER, [[Alliant Energy|Alliant]] loan, Oct. 2026. https://www.powermag.com/doe-closes-5-1b-loan-package-for-alliants-iowa-wisconsin-gas-power-and-battery-storage-buildout/
93. POWER, NRG and Texas [[Data Center|data center]] standards, 2026. https://www.powermag.com/more-data-center-operators-commit-to-abbotts-texas-standards-as-power-companies-endorse-ercot-batch-framework/
94. POWER, restarts, Sept. 2026. https://www.powermag.com/nuclear-plant-restarts-show-what-government-can-do-with-a-clear-mandate/
95. POWER, [[Duane Arnold Restart|Duane Arnold]] loan, Sept. 8, 2026. https://www.powermag.com/doe-closes-1-9-billion-loan-to-restart-duane-arnold-nuclear-plant/
96. POWER, [[J.H. Campbell Section 202(c) Ruling|Campbell ruling]], Sept. 2026. https://www.powermag.com/court-rules-against-trump-order-to-keep-michigan-coal-fired-plant-operating/
97. POWER, [[Federal Power Act Section 202(c)|202(c)]] log, Apr. 2026. https://www.powermag.com/doe-has-issued-more-than-40-section-202c-emergency-orders-since-may-2025-heres-an-updated-log
98. POWER, new coal, June 16, 2026. https://www.powermag.com/a-new-coal-plant-in-the-u-s-once-unthinkable-now-a-strong-maybe/
99. POWER, Groves criticality, Aug. 6, 2026. https://www.powermag.com/oklos-groves-becomes-fifth-doe-pilot-reactor-to-reach-criticality-first-on-private-land/
100. POWER, [[International Emergency Economic Powers Act|IEEPA]] refunds, Apr. 2, 2026. https://www.powermag.com/energy-projects-may-qualify-for-millions-in-refunds-revisiting-project-costs-after-ieepa/
101. POWER, FirstLight, May 20, 2026. https://www.powermag.com/hull-street-energy-scales-hydro-footprint-with-acquisition-of-firstlight-usa/
102. Canary, [[Constellation Energy|Constellation]] and [[Google]] uprates, Oct. 8, 2026. https://www.canarymedia.com/articles/nuclear/constellation-google-nuclear-uprates
103. Canary, DOE $5 billion loan, Oct. 28, 2026. https://www.canarymedia.com/articles/nuclear/doe-5b-loan-constellation-energy
104. Canary, [[X-energy]] funding, Sept. 23, 2026. https://www.canarymedia.com/articles/nuclear/federal-funding-x-energy-small-nuclear-reactor
105. Canary, NRC rule revision, Sept. 30, 2026. https://www.canarymedia.com/articles/nuclear/wholesale-revision-us-nuclear-rules
106. Canary, [[Duke Energy|Duke]] gas plant, Sept. 2026. https://www.canarymedia.com/articles/fossil-fuels/regulators-reject-duke-gas-plant-north-carolina
107. Canary, coal orders map, Sept. 14, 2026. https://www.canarymedia.com/articles/fossil-fuels/trump-coal-plant-orders-retiring-map
108. Canary, coal support analysis, Oct. 28, 2026. https://www.canarymedia.com/articles/fossil-fuels/trump-pro-coal-policies-costing-us
109. Canary, [[Revolution Wind Permit Remand|Revolution Wind]], Sept. 18, 2026. https://www.canarymedia.com/articles/offshore-wind/revolution-installs-last-turbine-despite-trump
110. Canary, New York and California suits, Sept. 23, 2026. https://www.canarymedia.com/articles/offshore-wind/new-york-california-fight-trump-offshore-wind-deals
111. Canary, Revolution permit, Oct. 13, 2026. https://www.canarymedia.com/articles/offshore-wind/trump-reevaluate-permit-revolution-wind-orsted
112. Canary, remand requests, Oct. 21, 2026. https://www.canarymedia.com/articles/offshore-wind/trump-admin-another-attack-offshore-wind
113. Canary, permitting bill, Oct. 23, 2026. https://www.canarymedia.com/articles/politics/permitting-bill-offshore-wind
114. Canary, [[Fervo Energy|Fervo]], Sept. 28, 2026. https://www.canarymedia.com/articles/geothermal/global-first-next-gen-geothermal-fervo
115. Canary, Mazama, Sept. 17, 2026. https://www.canarymedia.com/articles/geothermal/mazama-energy-raises-135m-oregon-geothermal
116. ANS, [[Palisades Restart|Palisades]], Oct. 16, 2026. https://www.ans.org/news/2026-10-16/article-8495/nrc-allows-alternate-approach-to-removing-tilted-fuel-assembly-at-palisades/
117. ANS, [[AP1000]], Oct. 16, 2026. https://www.ans.org/news/2026-10-16/article-8493/nrc-oks-westinghouse-ap1000-design-certification-revision-renewal/
118. ANS, prior authorization rule, Oct. 22, 2026. https://www.ans.org/news/2026-10-22/article-8512/nrc-finalizes-rule-on-licensing-reactors-with-prior-doe-or-dod-authorization/
119. ANS, contested hearings, Oct. 30, 2026. https://www.ans.org/news/2026-10-30/article-8546/nrc-finalizes-rule-setting-time-limits-for-contested-hearings/
120. World Nuclear News, Palisades, Oct. 26, 2026. https://www.world-nuclear-news.org/articles/tilted-fuel-assembly-retrieved-from-palisades-plant
121. World Nuclear News, [[American Electric Power|AEP]], [[Amazon]] and X-energy. https://www.world-nuclear-news.org/articles/aep-amazon-and-x-energy-plan-12-smr-plant
122. ThinkGeoEnergy, drilling cost curves. https://www.thinkgeoenergy.com/new-study-presents-updated-geothermal-drilling-cost-curves/
123. ThinkGeoEnergy, Google PPA. https://www.thinkgeoenergy.com/fervo-energy-signs-396-mw-geothermal-ppa-with-google-for-utah-data-center/
124. ThinkGeoEnergy, Fervo IPO. https://www.thinkgeoenergy.com/rbc-sees-fervo-ipo-reshaping-geothermal-finance/
125. ThinkGeoEnergy, federal lease bids. https://www.thinkgeoenergy.com/us-federal-geothermal-lease-bids-head-for-a-record-in-2026/
126. ThinkGeoEnergy, DOE $99 million list. https://www.thinkgeoenergy.com/news-roundup-the-geothermal-projects-eligible-for-99m-funding-from-the-us-doe/
127. pv magazine, June 30, 2026. https://pv-magazine-usa.com/2026/06/30/tariff-walls-and-domestic-constraints-squeeze-u-s-solar-buyers/
128. pv magazine, July 10, 2026. https://pv-magazine-usa.com/2026/07/10/u-s-assembled-module-prices-steady-at-0-30-w/
129. pv magazine, [[First Solar]], Oct. 30, 2026. https://pv-magazine-usa.com/2026/10/30/first-solar-posts-58-gross-margin-in-q3-trims-2026-sales-guidance-amid-post-tariff-market-shift/
130. [[Earthjustice]], Campbell ruling, Sept. 2026. https://earthjustice.org/press/2026/trump-administration-loses-first-court-case-challenging-doe-orders-for-coal-plants
131. ArentFox Schiff, Sept. 16, 2026. https://www.afslaw.com/perspectives/energy-cleantech-counsel/dc-circuit-decision-emphasizes-limits-does-emergency-grid
132. [[Norton Rose Fulbright]], updated inverter ban, Aug. 20, 2026. https://www.projectfinance.law/publications/updated-foreign-inverter-ban
133. Norton Rose Fulbright, power equipment order, Aug. 26, 2026. https://www.projectfinance.law/publications/trump-bans-more-power-equipment
134. Wipfli, tariff update, Aug. 18, 2026. https://www.wipfli.com/insights/articles/tariff-update-new-section-301-tariffs-section-232-and-more
135. Federal Register. https://www.federalregister.gov/
136. Goggin testimony, Mar. 17, 2026. https://d1dth6e84htgma.cloudfront.net/03_17_2026_ENG_Testimony_Goggin_9c06568654.pdf

Research

137. [[Paul Joskow|Joskow]], "Comparing the Costs of Intermittent and Dispatchable Electricity Generating Technologies," AER, 2011. https://doi.org/10.1257/aer.101.3.238
138. Hirth, "The market value of variable renewables," Energy Economics, 2013. https://doi.org/10.1016/j.eneco.2013.02.004
139. Ueckerdt et al., "[[System Levelized Cost of Energy|System LCOE]]," Energy, 2013. https://doi.org/10.1016/j.energy.2013.10.072
140. Eash-Gates et al., Joule, 2020. https://doi.org/10.1016/j.joule.2020.10.001
141. Ricks et al., Nature Energy, 2024. https://doi.org/10.1038/s41560-023-01437-y

Turkish market documents

142. [[TEİAŞ]], [[Capacity Mechanism|capacity mechanism]] payment list notice, 2026. https://www.teias.gov.tr/duyurular/kapasite-mekanizmasi-2026-yili-haziran-ayi-odeme-listesi-hakkinda
143. [[Turkish Capacity Mechanism Regulation|Kapasite Mekanizması]] Yönetmeliği. https://www.mevzuat.gov.tr/File/GeneratePdf?mevzuatNo=39153&mevzuatTur=KurumVeKurulusYonetmeligi&mevzuatTertip=5
144. [[Energy Exchange Istanbul|EPİAŞ]], Transparency Platform electricity service documentation. https://seffaflik.epias.com.tr/electricity-service/technical/en/index.html
145. EPİAŞ, Gün Öncesi Elektrik Piyasası PTF Belirleme Yöntemi, 2025. https://www.epias.com.tr/wp-content/uploads/2025/03/Gun-Oncesi-Elektrik-Piyasasi-PTF-Belirleme-Yontemi.pdf
146. PJM, answer in ER27-454, Dec. 22, 2026. https://www.pjm.com/-/media/DotCom/documents/ferc/filings/2026/20261222-er27-454-000.pdf
