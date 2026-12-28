---
type: guide
title: Grid Fundamentals Field Guide
aliases: []
pillars: [grid-fundamentals]
tags: [pillar/grid-fundamentals]
status: solid
created: 2026-11-01
updated: 2026-12-28
as_of: 2026-11-01
sources: []
---

## The Short Version

- The Lower 48 is three synchronous machines (Eastern, Western, Texas) with limited transfers between them. Balancing authorities inside each machine keep supply equal to demand every instant. [[Energy Information Administration|EIA]]'s 2016 figures sum to 74 across North America ([EIA, 2016](https://www.eia.gov/todayinenergy/detail.php?id=27152)).
- Frequency is the balance gauge. After a large plant trips, [[Inertia|inertia]] slows the fall for a few seconds, governors and fast inverters arrest it, [[Frequency Regulation|regulation]] and reserves restore it, and automatic load shedding at 59.5 Hz (59.3 Hz in Texas) is the last step ([NREL, 2020](https://docs.nlr.gov/docs/fy20osti/73856.pdf)).
- Power follows [[Impedance|impedance]], not contracts. Flows split across every parallel path, so one binding line can push a bus's price above every offer in the system (Example 4 below). Operators hold the grid in a state where any single failure leaves the rest inside emergency ratings ([PJM Manual 03](https://www.pjm.com/-/media/DotCom/documents/manuals/m03.pdf)).
- Markets are software on top of that physics: [[Security-Constrained Unit Commitment|unit commitment]] the day before, then dispatch and prices every five minutes. A [[Locational Marginal Pricing|locational marginal price]] is a [[System Energy Price|system energy price]] plus a [[Marginal Congestion Component|congestion price]] plus a [[Marginal Loss Component|loss price]] ([PJM Manual 11](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)).
- Gas sets the power price in most hours in most regions ([EIA, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67106)). A [[Combined-Cycle Gas Turbine|combined cycle]] burns about 7.5 [[Million British Thermal Units|MMBtu]] per MWh, so each $1/MMBtu moves its fuel cost about $7.5/MWh. Against coal at $2.45/MMBtu, that unit breaks even at gas near $3.26/MMBtu, and EIA's 2027 forecast for power-sector gas is $3.34 ([EIA STEO, Oct. 6, 2026](https://www.eia.gov/outlooks/steo/archives/oct26.pdf)).
- Frequency data and market stress point in opposite directions, and both are right. [[North American Electric Reliability Corporation|NERC]] rates frequency response "Improving" in the three main interconnections and logged no [[Energy Emergency Alert|EEA 3]] [[Firm Load Shed|load shed]] in 2025 ([NERC SOR 2026 Technical Assessment](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_technical_assessment.pdf)), while [[PJM Interconnection|PJM]] ran emergency procedures on warm October days ([PJM, Oct. 15, 2026](https://insidelines.pjm.com/providing-reliable-electricity-in-a-new-reality/)). One measures seconds, the other hours and seasons. EEA 3 load shed is also a narrow test. It does not count the Nov. 13, 2025 [[November 2025 Wyoming Disturbance|Wyoming disturbance]], which cut about 250,000 customers, or the pre-contingent load shedding NERC reviewed in shoulder-season load pockets ([NERC SOR 2026 Technical Assessment, ch. 1](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_technical_assessment.pdf)).
- PJM is the 2026 stress case. It reported a preliminary record near 168,000 MW on July 2, an estimate that adds back about 6,100 MW of [[Demand Response|demand response]] ([PJM, July 10, 2026](https://insidelines.pjm.com/pjm-serves-load-through-record-breaking-july-heat/)), called demand response on nine days, and on Oct. 13-14 had more than 61,000 MW out and only 66% of its fleet available ([PJM, Oct. 15, 2026](https://insidelines.pjm.com/providing-reliable-electricity-in-a-new-reality/)). Its 2028/29 [[Capacity Market|capacity auction]] cleared at the $325/MW-day cap, 6,831 MW short of the requirement ([PJM BRA report, July 14, 2026](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)).
- [[Electric Reliability Council of Texas|ERCOT]] is the counterexample. It hit 91.1 GW on July 22 ([EIA, Oct. 15, 2026](https://www.eia.gov/todayinenergy/detail.php?id=68305)) and stayed above 90 GW on eight August days without emergency action ([CBRE, Oct. 1, 2026](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review)). EIA's 2026 forecast is $33.68/MWh at [[ERCOT North Hub|ERCOT North]] against $84.95 at [[PJM Western Hub|PJM West]] ([EIA STEO, Oct. 6, 2026](https://www.eia.gov/outlooks/steo/archives/oct26.pdf)).
- Inverter plants bring no inertia by default but respond faster than machines ([NREL, 2020](https://docs.nlr.gov/docs/fy20osti/73856.pdf)). The live US problems are [[Ride-Through|ride-through]], oscillations, voltage and model quality more than inertia itself. In 2025, 1,132 MW tripped on [[Sub-Synchronous Oscillation|sub-synchronous oscillation]] protection ([NERC SOR 2026 Overview](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf)), and the final report on Iberia's April 2025 blackout centers on voltage control and cascading disconnections ([ENTSO-E, Mar. 2026](https://www.entsoe.eu/publications/blackout/28-april-2025-iberian-blackout/)).
- Data centers are now a contingency class. About 1,500 MW dropped on July 10, 2024 ([NERC](https://www.nerc.com/globalassets/our-work/reports/event-reports/incident_review_large_load_loss.pdf)), and about 3,900 MW in PJM on July 22, 2026 ([PJM, Oct. 22, 2026](https://insidelines.pjm.com/pjm-ferc-focus-on-large-load-challenges-at-tech-conference/)). NERC's board adopted [[Computational Load|computational load standards]] on Oct. 26, 2026 ([Utility Dive](https://www.utilitydive.com/news/reliability-standards-ai-data-centers-crypto-miners-pass-final-nerc-ba/833094/)). [[Federal Energy Regulatory Commission|FERC]] has not approved them, and they set no minimum ride-through requirement ([POWER, Oct. 15, 2026](https://www.powermag.com/nerc-reliability-standards-for-data-centers-and-crypto-loads-pass-final-ballot-advance-to-board-review/)).
- Emergency authority is in court. The [[US Court of Appeals for the D.C. Circuit|D.C. Circuit]] vacated [[US Department of Energy|DOE]]'s first [[J.H. Campbell Emergency Orders|Campbell order]] on Sept. 11, 2026, writing that "DOE has no role whatsoever in the resource-adequacy planning process" ([opinion, No. 25-1159](https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159-2192454.pdf)). That order had already expired. A later order keeps Campbell running through Nov. 14, 2026 ([DOE, Aug. 14, 2026](https://www.energy.gov/articles/energy-secretary-keeps-coal-fired-generation-operational-midwest)).
- Ask four things of any grid number: which time scale, which footprint, which data series, and whether it is a real cost or a transfer. PJM's July 2 peak is 162.6 GW at [EIA](https://www.eia.gov/todayinenergy/detail.php?id=68305) and about 168,000 MW at [PJM](https://insidelines.pjm.com/providing-reliable-electricity-in-a-new-reality/). The gap is the demand response add-back: PJM's figure estimates demand absent curtailment, and its own reading of actual load that day was about 162,700 MW ([PJM, July 3, 2026](https://insidelines.pjm.com/pjm-hot-weather-operations-update-july-3/)).

## How It Actually Works

### Three machines and the balancing authorities inside them

An [[Interconnection|interconnection]] is a set of generators turning in step at one frequency. The Eastern, Western and [[Electric Reliability Council of Texas|ERCOT]] systems operate "largely independently" with limited transfers ([EIA, 2016](https://www.eia.gov/todayinenergy/detail.php?id=27152)), and seven primary DC ties form the East-West seam ([SPP market monitor, 2025 report, p. 29](https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf)). [[North American Electric Reliability Corporation|NERC]] counts Québec as a fourth interconnection for frequency purposes. Summed BA peaks used for its 2026 allocations were 606,718 MW in the East and 189,584 MW in the West, on 2024 data ([NERC allocation table, corrected Nov. 14, 2025](https://www.nerc.com/globalassets/who-we-are/standing-committees/rstc/rs/ba-fro-allocations-for-oy2026.pdf)).

A [[Balancing Authority|balancing authority]] (BA) keeps supply and demand matched in its own area. Most BAs are utilities, every [[Regional Transmission Organization|RTO]] is also a BA, and in ERCOT the BA, the interconnection and the RTO are one system ([EIA, 2016](https://www.eia.gov/todayinenergy/detail.php?id=27152)). The words are not interchangeable. The BA carries the physical duty, the RTO runs a market, and a utility can be a BA with no RTO above it. [[Energy Information Administration|EIA]]'s 2016 count was 36 BAs in the East, 37 in the West and 1 in ERCOT. That count is ten years old and has moved with consolidation, including [[Southwest Power Pool|SPP]]'s western expansion.

NERC standards turn the duty into enforceable limits. [[NERC Standard BAL-001-2|BAL-001-2]] exists "to control Interconnection frequency within defined limits," and a BA's clock-minute average [[Area Control Error|Reporting ACE]] may not exceed its limit for more than 30 consecutive clock-minutes ([BAL-001-2, R2](https://www.nerc.com/globalassets/standards/reliability-standards/bal/bal-001-2.pdf)). [[NERC Standard BAL-002-3|BAL-002-3]] requires ACE recovery within a defined period after a reportable contingency ([BAL-002-3, R1](https://www.nerc.com/globalassets/standards/reliability-standards/bal/bal-002-3.pdf)). [[PJM Interconnection|PJM]] gives that period as 15 minutes, with [[Synchronized Reserve|synchronized reserve]] restored within 90 minutes ([PJM Manual 12, Att. D](https://www.pjm.com/-/media/DotCom/documents/manuals/m12.pdf)). [[NERC Standard BAL-003-2|BAL-003-2]] requires each BA's annual [[Frequency Response Measure]] to meet its obligation ([BAL-003-2](https://www.nerc.com/globalassets/standards/reliability-standards/bal/bal-003-2.pdf)).

| Interconnection | Operating Year 2026 obligation (MW/0.1 Hz) | 2025 mean response, stabilizing period (MW/0.1 Hz) | 2025 mean response, arresting period (MW/0.1 Hz) | 2025 margin above first [[Underfrequency Load Shedding\|UFLS]] step, mean and minimum (Hz) |
|---|---:|---:|---:|---:|
| Eastern | -923 | 2,824 | 2,104 | 0.452, 0.439 |
| Western | -1,042 | 2,953 | 979 | 0.416, 0.334 |
| Texas | -459 | 1,634 | 786 | 0.608, 0.544 |
| Québec | -211 | 1,319 | 119 | 1.078, 0.649 |

Obligations are from the [NERC allocation table](https://www.nerc.com/globalassets/who-we-are/standing-committees/rstc/rs/ba-fro-allocations-for-oy2026.pdf), for December 2025 through November 2026. Performance is from the [NERC SOR 2026 Technical Assessment, ch. 4](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_technical_assessment.pdf). Compare the obligation with the stabilizing column, which is the column that carries NERC's count of events below the obligation. That count was zero everywhere in 2025. Over 2021-25 only two events fell short, both Western in 2023, and NERC discounts them because both started well above 60.00 Hz with losses under 500 MW. The arresting column and the UFLS margin describe the first seconds. NERC's nadir is the lowest frequency in the first 20 seconds, and its settled value is the average from 20 to 52 seconds after the event ([NERC FRAA 2025](https://www.nerc.com/globalassets/who-we-are/legal--regulatory/filings--orders/nerc-filings-to-ferc/2025/2025_fraa_report_clean.pdf)). The margins cover loss-of-generation M-4 events only. The Nov. 13, 2025 [[November 2025 Wyoming Disturbance|Wyoming disturbance]] dipped to 59.758 Hz, a 0.258 Hz margin that sits below the table's Western minimum, and NERC does not say why it falls outside that set ([NERC SOR 2026 Technical Assessment, ch. 1](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_technical_assessment.pdf)).

### Frequency: a ladder of time scales

When a large plant fails, energy stored in rotating machines covers the gap for a few seconds while frequency falls. [[Inertia]] slows the fall but cannot stop or reverse it ([NREL, 2020](https://docs.nlr.gov/docs/fy20osti/73856.pdf)).

| Time after the loss | What acts | What it does | Number to know |
|---|---|---|---|
| First seconds | Inertia | Slows the fall | ERCOT adjusted [[Critical Inertia\|critical inertia]] of about 110 GW-s (unverified), single secondary source ([NHA summary, July 2026](https://hydro.org/wp-content/uploads/2026/07/July-2026-Markets-Design-Committee-Meeting-Summary.pdf)) |
| About 0.5 to 3 seconds | [[Primary Frequency Response\|Primary frequency response]] from governors, plus faster inverter and [[Demand Response\|load response]] | Arrests the fall | [[National Laboratory of the Rockies\|NREL]]'s example starts just after 0.5 s and arrests at about 3 s, with a nadir just above 59.6 Hz ([NREL, 2020](https://docs.nlr.gov/docs/fy20osti/73856.pdf)) |
| Seconds to minutes | [[Frequency Regulation\|Regulation]] under [[Automatic Generation Control\|automatic generation control]] | Pulls ACE toward zero | PJM's AGC runs every two seconds ([PJM Manual 12, §2.1.1](https://www.pjm.com/-/media/DotCom/documents/manuals/m12.pdf)) |
| Up to 10 and 30 minutes | [[Contingency Reserve\|Contingency reserves]] | Replace the lost MW | PJM holds at least the [[Most Severe Single Contingency\|largest contingency]], at least 50% spinning ([PJM Manual 13, rev. 98](https://www.pjm.com/-/media/DotCom/documents/manuals/m13.pdf)) |
| If all of that fails | Underfrequency load shedding (UFLS) | Disconnects customers automatically | 59.5 Hz in most of the US, 59.3 Hz in Texas ([NREL, 2020](https://docs.nlr.gov/docs/fy20osti/73856.pdf)), 59.7 Hz in peninsular Florida ([NERC FRAA 2025](https://www.nerc.com/globalassets/who-we-are/legal--regulatory/filings--orders/nerc-filings-to-ferc/2025/2025_fraa_report_clean.pdf)) |

UFLS designs must hold frequency inside set curves for 60 seconds, or until a steady state between 59.3 and 60.7 Hz, in simulated islands with an imbalance of up to 25% ([PRC-006-5, R3](https://www.nerc.com/globalassets/standards/reliability-standards/prc/prc-006-5.pdf)).

The first number that matters is how fast frequency falls:

$$
\text{[[Rate of Change of Frequency|RoCoF]]} = \frac{df}{dt} \approx \frac{\Delta P \, f_0}{2 \, E_k}
$$

`ΔP` is the lost generation in MW, `f_0` is [[Grid Frequency|60 Hz]], and `E_k` is the kinetic energy stored in synchronized machines in MW-s (1 GW-s is 1,000 MW-s). This is the standard swing-equation approximation, treating the system as one mass and ignoring load damping ([Milano et al., 2018](https://doi.org/10.23919/PSCC.2018.8450880)). NERC reports the related event measures as M-4 and M-4.1 in its State of Reliability ([NERC M-4.1](https://nerc.com/comm/PC/Performance%20Analysis%20Subcommittee%20PAS%202013/M-4.1_Inertia_and_Rate-of-Change-of-Frequency.pdf)).

**Example 1: a 2,805 MW loss in ERCOT.** ERCOT's [[Resource Loss Protection Criteria|design contingency]] is two units at one plant, 2,805 MW ([NERC LTRA 2025](https://www.nerc.com/globalassets/our-work/assessments/nerc_ltra_2025.pdf); [NERC FRAA 2025](https://www.nerc.com/globalassets/who-we-are/legal--regulatory/filings--orders/nerc-filings-to-ferc/2025/2025_fraa_report_clean.pdf)). [[Oak Ridge National Laboratory|Oak Ridge]] and University of Tennessee work, as summarized by the [[National Hydropower Association]], puts ERCOT's adjusted critical inertia near 110 GW-s ([NHA, July 2026](https://hydro.org/wp-content/uploads/2026/07/July-2026-Markets-Design-Committee-Meeting-Summary.pdf)).

$$
\frac{2{,}805 \times 60}{2 \times 110{,}000} = 0.77 \ \text{Hz/s}
\qquad
\frac{60.0 - 59.3}{0.77} \approx 0.9 \ \text{s}
$$

At 300 GW-s, a round illustrative figure, the same loss gives 0.28 Hz/s and about 2.5 seconds. NREL's example needs about 3 seconds for primary response to arrest a decline, so near critical inertia the answer has to come from something faster than a governor. ERCOT leans on load-responsive reserves for this ([NHA, July 2026](https://hydro.org/wp-content/uploads/2026/07/July-2026-Markets-Design-Committee-Meeting-Summary.pdf)), and NERC credits 947 MW of load resources against the Texas design loss. Treat 110 GW-s with care: it is a trade association's summary of a presentation, a [2024 PUCT filing](https://interchange.puc.texas.gov/Documents/55845_46_1458008.PDF) seen only in a search snippet gives 100 GW-s (unverified), and real-time ERCOT inertia readings were not retrieved for this guide.

The second number is how far frequency settles for a given loss. `β` is frequency response in MW/0.1 Hz:

$$
\Delta f \approx 0.1 \times \frac{\Delta P}{|\beta|}
$$

NERC sizes each [[Interconnection Frequency Response Obligation]] (IFRO) so frequency is arrested above the first UFLS stage for the design loss, which is the two largest potential resource losses or the largest loss from an N-2 [[Remedial Action Scheme|remedial action scheme]] ([NERC M-4.1](https://nerc.com/comm/PC/Performance%20Analysis%20Subcommittee%20PAS%202013/M-4.1_Inertia_and_Rate-of-Change-of-Frequency.pdf); [NERC SOR 2026 Technical Assessment](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_technical_assessment.pdf)):

$$
\text{IFRO} = \frac{\text{RLPC} - \text{[[Controllable Load Resource|CLR]]}}{10 \times \text{MDF}}
$$

`RLPC` is the resource loss protection criterion in MW, `CLR` is the credit for load resources in MW, and `MDF` is the maximum delta frequency in Hz. Operating Year 2026 values are from the [NERC FRAA 2025, Tables ES.1 and 2.4](https://www.nerc.com/globalassets/who-we-are/legal--regulatory/filings--orders/nerc-filings-to-ferc/2025/2025_fraa_report_clean.pdf):

| Interconnection | RLPC (MW) | CLR (MW) | MDF (Hz) | Formula result (MW/0.1 Hz) | Published IFRO |
|---|---:|---:|---:|---:|---:|
| Eastern | 3,875 | none | 0.420 | 922.6 | -923 |
| Western | 2,918 | none | 0.280 | 1,042.1 | -1,042 |
| Texas | 2,805 | 947 | 0.405 | 458.8 | -459 |
| Québec | 2,000 | none | 0.947 | 211.2 | -211 |

Texas shows why the settling formula above cannot be used to back out an IFRO. Dividing the full 2,805 MW by 459 gives 0.61 Hz, which looks like it lands just above 59.3 Hz, but that match is a coincidence. It leaves out the 947 MW of load resources NERC credits, and it treats a settling limit as a nadir limit. The FRAA computes a base delta of 0.670 Hz for Texas, from a 59.970 Hz start to 59.3 Hz, and then applies the procedure's 0.405 Hz, which already allows for the nadir falling below the settled value. The actual sum is (2,805 - 947) ÷ (10 × 0.405) = 458.8.

BAL-003-2 then divides the interconnection's obligation among BAs:

$$
\text{FRO}_{BA} = \text{IFRO} \times \frac{(G + L)_{BA}}{(G + L)_{\text{Interconnection}}}
$$

`G + L` is annual [[Net Generation|net generation]] plus [[Net Energy for Load|net energy for load]] in MWh, from [[FERC Form 714]]. For PJM: -923 × 1,632,949,968 ÷ 6,378,794,912 = -236.3 MW/0.1 Hz, a 25.60% share. The inputs and the result are in [NERC's allocation table](https://www.nerc.com/globalassets/who-we-are/standing-committees/rstc/rs/ba-fro-allocations-for-oy2026.pdf).

Between disturbances, a BA steers on Area Control Error ([PJM Manual 12, §3.1.1, Exhibit 1](https://www.pjm.com/-/media/DotCom/documents/manuals/m12.pdf)):

$$
\text{ACE} = (NI_A - NI_S) - 10B(F_A - F_S) - I_{ME}
$$

`NI_A` and `NI_S` are actual and scheduled [[Total Interchange|net interchange]] in MW, `B` is the [[Frequency Bias|frequency bias setting]] in MW/0.1 Hz (a negative number), `F_A` and `F_S` are actual and scheduled frequency in Hz, and `I_ME` is the meter error correction in MW. Positive ACE means overgeneration and negative ACE means undergeneration. The bias term exists so that ACE does not undo governor action. Net interchange here is positive for exports, the NERC convention and the one Example 2 uses. Manual 12 says PJM's own tie-flow convention is the reverse, positive into PJM, so do not drop raw PJM tie values into this formula.

**Example 2: why the bias term is there.** PJM's manual sets its bias at no less than 1 percent of its yearly peak ([PJM Manual 12](https://www.pjm.com/-/media/DotCom/documents/manuals/m12.pdf)), so take `B` = -1,600 MW/0.1 Hz. NERC's separate Operating Year 2026 minimum for PJM is lower, at -1,242.5 MW/0.1 Hz ([NERC allocation table](https://www.nerc.com/globalassets/who-we-are/standing-committees/rstc/rs/ba-fro-allocations-for-oy2026.pdf)). Frequency sits 0.02 Hz low, which makes the bias term -320 MW, and assume PJM's governors deliver exactly 320 MW.

- A plant trips in a neighboring BA. PJM's governors export the extra 320 MW, so `NI_A - NI_S` is +320. ACE = 320 - 320 = 0, and PJM's AGC leaves the help in place.
- PJM itself loses 1,000 MW. Its governors still add 320 MW, so ties swing by -680 MW. ACE = -680 - 320 = -1,000 MW, exactly PJM's own deficit, and AGC goes after it.

The exact match depends on governors delivering the full bias term, and real response is usually smaller. At PJM's -236.3 MW/0.1 Hz obligation, a 0.02 Hz dip is about 47 MW against a 320 MW bias term, so in the first case ACE would go negative and AGC would add the rest. PJM's manual treats that as intended: the bias also "compensates for any lack of PJM governor response."

### Reserves: headroom bought ahead of time

PJM's contingency reserves "shall not be less than the largest contingency" and must be at least 50% spinning ([PJM Manual 13, rev. 98](https://www.pjm.com/-/media/DotCom/documents/manuals/m13.pdf)). The market turns that into three products cleared jointly with energy: synchronized reserve, [[Primary Reserve|primary reserve]] (synchronized plus non-synchronized, deliverable within 10 minutes) and [[Thirty-Minute Reserve|30-minute reserve]] ([PJM Manual 11, rev. 138](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)). Since Jan. 9, 2026, PJM has set the synchronized [[Reliability Requirement|reliability requirement]] at 120% of the most severe single contingency and primary at 180%, down from 130% and 195%. Its monitor objects to both levels. In H1 2026 the real-time primary requirement averaged 3,181.6 MW and the 30-minute requirement 3,378.4 MW, against 5,119.3 MW of available synchronized supply ([Monitoring Analytics Q2 2026, §10](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec10.pdf)).

Reserve quality sets a price ladder: the synchronized price is at least the non-synchronized price, which is at least the secondary price. If the engine cannot meet a requirement below its [[Transmission Constraint Penalty Factor|penalty factor]], the penalty factor enters [[Locational Marginal Pricing|LMP]] in that region ([PJM Manual 11, §2.9.1 and §4.3.3](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)). The manual's example penalty factor is $850/MWh. The maximum [[System Energy Price|energy component of LMP]] during a reserve shortage is the $2,000/MWh energy offer cap plus two first-step penalty factors, $1,700/MWh, for $3,700/MWh in all. That caps the energy component only, because full LMP adds [[Transmission Congestion|congestion]] and marginal losses on top ([PJM Manual 11, §2.9](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)). Price-sensitive demand bids carry the same $3,700/MWh ceiling.

ERCOT buys regulation up and down, responsive reserve ([[Responsive Reserve Service|RRS]]), contingency reserve ([[ERCOT Contingency Reserve Service|ECRS]]) and [[Non-Synchronized Reserve|non-spin]]. Since Dec. 5, 2025 it co-optimizes them with energy in real time, and [[Ancillary Service]] Demand Curves replaced the [[Operating Reserve Demand Curve]] ([Yes Energy, July 2026](https://www.yesenergy.com/blog/6-months-in-review-ercot-rtcb)). [[California Independent System Operator|CAISO]]'s [[Day-Ahead Market]] Enhancements added [[Imbalance Reserve|imbalance reserve]] and [[Reliability Capacity|reliability capacity]] products, up and down ([Modo Energy, Apr. 2026](https://modoenergy.com/research/caiso-spp-extended-day-ahead-market-launch-edam-western-interconnection-markets-plus)).

One naming trap. PJM's primary reserve is a 10-minute product. It is not primary frequency response, which comes from automatic governors and is not among PJM's ancillary service markets ([Monitoring Analytics Q2 2026, §10](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec10.pdf)).

### Voltage: the local problem

Frequency is one number across an interconnection. Voltage varies by location and is managed against local limits. PJM notes that high-voltage emergency limits are typically equipment related and low-voltage limits system related, and it tests post-contingency voltage, voltage drop and angular difference after simulated single contingencies. Where simulated limits point to [[Voltage Stability|voltage collapse]], policy allows a [[Firm Load Shed|Load Shed]] Directive. Voltage-drop and transfer limits carry a 15-minute correction target, and load shed for simulated violations, if needed, comes within 30 minutes ([PJM Manual 03, rev. 72](https://www.pjm.com/-/media/DotCom/documents/manuals/m03.pdf)). Reactive transfer interfaces such as AP South are their own constraint class in PJM ([PJM Manual 11](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)).

Losing load is a voltage problem too, because less power flowing through the system pushes frequency and voltage up. On July 10, 2024 a 230 kV fault sent about 1,500 MW of data centers to backup, and operators had to act to reduce voltage ([NERC incident review](https://www.nerc.com/globalassets/our-work/reports/event-reports/incident_review_large_load_loss.pdf)).

### Flow limits and N-1

The flow on a line is a weighted sum of injections across the network:

$$
F_\ell = \sum_i \text{[[Power Transfer Distribution Factor|PTDF]]}_{\ell,i} \, P_i
$$

`F_l` is the flow on line l in MW, `P_i` is the net injection at bus i in MW, and `PTDF_l,i` is the dimensionless share of a 1 MW injection at bus i, withdrawn at a [[Reference Point|reference bus]], that crosses line l. PJM's manuals call this factor Dfax.

PJM keeps lines within normal ratings, and keeps the system in a state where the remaining facilities stay within emergency ratings after any single failure. It controls that post-contingency loading before the contingency happens, using phase-angle regulators, switching, redispatch or transaction curtailment. Ratings come in four tiers: Normal, Long Term Emergency, Short Term Emergency and Load Dump, though Long Term and Short Term are equal by default unless a facility is listed with its own Short Term value ([PJM Manual 03, §2.1](https://www.pjm.com/-/media/DotCom/documents/manuals/m03.pdf)). If actual flow sits above the Short Term rating but below Load Dump, generally 115% of Short Term, dispatchers have at most 15 minutes to bring it back before ordering a load dump. Above Load Dump the limit is five minutes ([PJM Manual 12, §5.4](https://www.pjm.com/-/media/DotCom/documents/manuals/m12.pdf)). Manual 03 dropped its own 115% default in 2012, so use the facility's posted rating and not the rule of thumb.

Planning mirrors operations. Under [[NERC Standard TPL-001-5.1|TPL-001]] the single-contingency category P1 allows no non-consequential load loss, subject to the standard's exceptions ([TPL-001-5.1](https://www.nerc.com/globalassets/standards/reliability-standards/tpl/tpl-001-5.1.pdf)). NERC's board adopted TPL-001-6 on Oct. 8, 2026, and its version history still lists [[Federal Energy Regulatory Commission|FERC]] approval as pending ([TPL-001-6](https://www.nerc.com/globalassets/standards/reliability-standards/tpl/tpl-001-6.pdf)). An [[Interconnection Reliability Operating Limit]] (IROL) is a limit whose exceedance could cause instability, uncontrolled separation or cascading, and it may be exceeded for no more than 30 minutes ([NERC SOR 2026 Technical Assessment](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_technical_assessment.pdf)). Dynamic line ratings are in operational use: ERCOT and transmission providers apply ratings that account for solar irradiance and ambient temperature in Far West Texas, where two thermal cascading IROLs took effect in September 2025 ([NERC SRA 2026](https://www.nerc.com/globalassets/our-work/assessments/nerc_sra_2026.pdf)).

### From offers to prices

PJM's day-ahead offer period closes at 11:00 on the day before the operating day, and results post by 13:30. A [[Reliability Unit Commitment|Reliability Assessment and Commitment]] run follows, and PJM targets its intraday commitment runs to the three intraday [[North American Energy Standards Board|NAESB]] [[Gas Nomination|gas nomination]] deadlines. Commitment inputs include notification time, maximum run time and maximum starts per week. Both markets work in two steps, a [[Security-Constrained Economic Dispatch|security-constrained economic dispatch]] (the dispatch run) and a separate [[Pricing Run|pricing run]], and real-time prices and reserve clearing prices come every five minutes ([PJM Manual 11, §2](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)).

LMP has three parts:

$$
\text{LMP}_i = \lambda - \sum_k \text{PTDF}_{k,i} \, \mu_k + \text{Loss}_i
$$

`LMP_i` is the price at bus i in $/MWh, `λ` is the energy price at the reference bus, `μ_k` is the [[Shadow Price|shadow price]] of binding constraint k in $/MWh (zero when not binding), and `Loss_i` is the [[Marginal Loss Component|marginal loss price]]. PJM reports these as System Energy Price, [[Marginal Congestion Component|Congestion Price]] and Loss Price, and posts them with the binding constraints after the day-ahead market clears ([PJM Manual 11, §2.2 and §2.3](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)). Sign conventions differ across RTOs. This one treats a positive PTDF as an injection that loads the constraint.

A unit's cost of relieving a constraint rises as its distribution factor falls ([PJM Manual 11, §2.17](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)):

$$
\text{Effective Cost} = \left| \frac{\text{Energy Price} + \text{Loss Price} + \text{Congestion Price} - \text{Incremental Cost}}{\text{Dfax}} \right|
$$

A unit offering $30/MWh at a $50/MWh bus relieves a constraint at $80/MWh with a Dfax of 0.25, and at $400/MWh with a Dfax of 0.05.

If nothing can relieve the constraint below the penalty factor, the penalty factor sets the constraint's marginal value. The default is $30,000/MWh in the day-ahead dispatch run and $2,000/MWh in the day-ahead pricing run and in real time ([PJM Manual 11, §2.17](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)). That one parameter moves bills. The monitor assigns $9.43 of the $20.79/MWh rise in PJM's H1 2026 real-time LMP to the penalty-factor component, and puts the component's level at $14.75/MWh, or $6.0 billion of the $29.3 billion cost of real-time load ([Monitoring Analytics Q2 2026, §1](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)).

Day-ahead positions settle at day-ahead LMP, and deviations settle at real-time LMP. Units whose market revenue falls short of their offers receive [[Uplift|uplift]]. The monitor reports these as the Day Ahead Energy, Balancing Energy and Energy Uplift lines of Table 1-9 ([Monitoring Analytics Q2 2026, §1](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)).

**Example 3: two buses.** Bus A has a $25/MWh generator with 500 MW. Bus B has a $60/MWh generator and 600 MW of load. The A-to-B line carries at most 400 MW.

| Item | Result |
|---|---|
| Dispatch | A 400 MW, B 200 MW |
| Prices | $25 at A, $60 at B |
| Load pays | 600 × $60 = $36,000/h |
| Generators receive | $10,000 + $12,000 = $22,000/h |
| [[Congestion Revenue\|Congestion rent]] | $36,000 - $22,000 = $14,000/h, or $35 × 400 MW |
| Production cost | $22,000/h against $18,500/h unconstrained |

Real redispatch cost is $3,500/h, while the rent is $14,000/h. The rent funds [[Financial Transmission Right|financial transmission rights]], and it is four times the real cost of the constraint. This is why a headline rise in gross congestion overstates what the constraint cost society.

**Example 4: three buses, and a price above every offer.** Three equal-[[Impedance|impedance]] lines form a triangle. Bus 1 has a $20/MWh generator, bus 2 has a $50/MWh generator, and bus 3 has 300 MW of load. Line 1-3 is limited to 150 MW. Power from bus 1 to bus 3 splits 2/3 on the direct line and 1/3 through bus 2. Power from bus 2 puts 1/3 on line 1-3.

$$
F_{13} = \tfrac{2}{3} g_1 + \tfrac{1}{3} g_2 \le 150, \qquad g_1 + g_2 = 300
$$

Serving all load from bus 1 would put 200 MW on the line, so dispatch must be 150 MW from each generator. Serving one more MW at bus 3 with no added flow on line 1-3 needs +2 MW at bus 2 and -1 MW at bus 1, so the price at bus 3 is 2 × $50 - $20 = $80/MWh, above every offer. The $30 gap between the two offers, divided by the 1/3 gap between their distribution factors, gives a shadow price of $90/MWh, and with bus 3 as the reference the LMP formula returns $20, $50 and $80. Load pays $24,000/h, generators receive $10,500/h, and the $13,500/h difference equals $90 × 150 MW.

### Merit order and the coal-gas flip

Short-run cost sets a unit's place in the stack:

$$
C = HR \times P_f + VOM + E \times P_e
$$

`C` is cost in $/MWh, `HR` is [[Heat Rate|heat rate]] in [[Million British Thermal Units|MMBtu]]/MWh (Btu/kWh divided by 1,000), `P_f` is the fuel price in $/MMBtu, `VOM` is variable O&M in $/MWh, `E` is the emission rate and `P_e` is the allowance price. The [[Spark Spread|spark spread]] is the power price minus `HR × P_gas`. The [[Dark Spread|dark spread]] is the same calculation with coal.

Gas prices "set the marginal price of electricity during most hours in most regional markets" ([EIA, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67106)). In PJM's [[Real-Time Market|real-time market]] in H1 2026, gas was 67.3% of marginal resources, wind 17.0% and coal 9.6%, against 74.1%, 13.8% and 7.6% in H1 2025 ([Monitoring Analytics Q2 2026, §1](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)).

**Example 5: fuel cost at four gas prices, in $/MWh.** Heat rates are 2025 tested averages, reported at full load, from [EIA Table 8.2](https://www.eia.gov/electricity/annual/html/epa_08_02.html). Fuel prices are power-sector averages from the [EIA STEO, Oct. 6, 2026](https://www.eia.gov/outlooks/steo/archives/oct26.pdf), except the last column, a round stress case. Northeast gas exceeded $100/MMBtu on Jan. 27, 2026 ([PJM market monitor, Apr. 8, 2026](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mic/2026/20260408/20260408-item-09---winter-storm-fern-analysis---imm.pdf)). The table excludes VOM, emissions and start costs.

| Unit | Heat rate (Btu/kWh) | Q2 2026 gas at $2.92 | 2026 gas at $3.94 | Q1 2026 gas at $6.57 | Stress gas at $30 |
|---|---:|---:|---:|---:|---:|
| Coal steam, coal at $2.45 | 10,040 | 24.6 | 24.6 | 24.6 | 24.6 |
| Gas [[Combined-Cycle Gas Turbine\|combined cycle]] | 7,535 | 22.0 | 29.7 | 49.5 | 226 |
| Gas steam | 10,293 | 30.1 | 40.6 | 67.6 | 309 |
| Gas turbine | 10,975 | 32.0 | 43.2 | 72.1 | 329 |

Coal and combined-cycle gas tie at:

$$
P_{gas}^{*} = \frac{HR_{coal} \times P_{coal}}{HR_{CC}} = \frac{10.040 \times 2.45}{7.535} = 3.26 \ \text{\$/MMBtu}
$$

Below that, gas beats coal. In Q1 2026 coal was far cheaper, and EIA found coal's dark spread beating gas's spark spread in [[Midcontinent Independent System Operator|MISO]] by up to $530/MWh during [[Winter Storm Fern]], using heat rates of 10,579 and 8,365 Btu/kWh ([EIA, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67705)). The tie point is sensitive to that choice: on those two heat rates it falls from $3.26 to about $3.10/MMBtu. Rule of thumb: $1/MMBtu moves combined-cycle fuel cost by $7.5/MWh and gas-turbine fuel cost by $11/MWh.

### Load shape and net load

[[Net Load|Net load]] is load minus wind and solar output, the curve that dispatchable units have to serve. Electricity generally peaks twice a day, and in New York [[Behind-the-Meter Solar|small-scale solar]] cuts metered midday demand and steepens the late-afternoon rise ([EIA, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67806)). ERCOT's July 22, 2026 peak came at 6 p.m. CT, met by gas (48%) and solar (32%) ([EIA, Aug. 2026](https://www.eia.gov/todayinenergy/detail.php?id=67906)). Winter peaks typically come before sunrise and after sunset ([NERC WRA 2025-26](https://www.nerc.com/globalassets/our-work/assessments/nerc_wra_2025.pdf)). PJM's tightest hours in fall 2026 fell at the net-load peak after sunset, when solar drops faster than demand ([PJM, Oct. 12, 2026](https://insidelines.pjm.com/pjm-reviews-september-hot-weather-operations/)).

Data centers lift every hour. PJM described them to FERC as "a rising sea level" that is "every hour of the day" ([PJM, Oct. 22, 2026](https://insidelines.pjm.com/pjm-ferc-focus-on-large-load-challenges-at-tech-conference/)), and its COO said round-the-clock load brings the winter peak closer to the summer peak ([POWER, July 2026](https://www.powermag.com/pjms-2028-2029-capacity-auction-falls-short-of-reliability-standard-for-second-straight-year/)).

### What inverters change

Wind, solar and batteries provide no inertia by themselves, but inverters detect deviations and respond far faster than mechanical systems, which reduces the inertia needed ([NREL, 2020](https://docs.nlr.gov/docs/fy20osti/73856.pdf)). Where dense enough, batteries arrest frequency decline and restore frequency faster than conventional generators, though their limited energy means they are "not a complete solution for events like major winter storms" ([NERC SOR 2026 Overview](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf)).

NERC's main concern is plants that unexpectedly cut or stop output during routine disturbances, driven by [[Ride-Through|ride-through]] limits, controls, protection and poor models. Its 2025 report counted four such events above 500 MW in 2024 and 16 since 2020. In 2025 the [[Common-Mode Tripping|common-mode tripping]] did not repeat at scale, but 1,132 MW was lost to [[Sub-Synchronous Oscillation|sub-synchronous oscillation]] protection, a failure mode not seen before at that size ([NERC SOR 2026 Overview](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf)). [[NERC Standard PRC-029-1|PRC-029-1]] sets frequency and voltage ride-through requirements for [[Bulk Electric System]] inverter plants and for non-BES plants of at least 20 MVA aggregate ([PRC-029-1](https://www.nerc.com/globalassets/standards/reliability-standards/prc/prc-029-1.pdf)). NERC's board adopted [[NERC Standard PRC-029-2|PRC-029-2]] on Aug. 18, 2026, and its version history still lists FERC approval as pending ([PRC-029-2](https://www.nerc.com/globalassets/standards/reliability-standards/prc/prc-029-2.pdf)).

Most inverters follow a waveform set by the rest of the grid, while a [[Grid-Forming Inverter|grid-forming inverter]] sets its own. ERCOT's rule for new batteries asks for "advanced grid-support (grid-forming) functions" ([NERC SOR 2026 Overview](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf)). Inverter response also has a price: [[Virtual Inertia|virtual inertia]] requires doing less of something else, such as de-loading from energy markets ([NHA summary of Oak Ridge and UTK work, July 2026](https://hydro.org/wp-content/uploads/2026/07/July-2026-Markets-Design-Committee-Meeting-Summary.pdf)).

### The whole sequence

1. Years ahead: planners test [[N-1 Criterion|N-1]] and procure [[Resource Adequacy|resource adequacy]].
2. The day before: offers close, [[Security-Constrained Unit Commitment|unit commitment]] runs, and the reliability run adds units.
3. Every five minutes: security-constrained dispatch moves units and sets prices.
4. Every few seconds: regulation tracks ACE.
5. On a failure: inertia slows the fall, fast and primary response arrest it, and 10- and 30-minute reserves replace the MW.
6. If all of that fails: UFLS disconnects customers.
7. Afterward: [[Two-Settlement System|two-settlement]] accounting, uplift and FTR payouts.

### Mapping from the Turkish market

Turkey prices one national zone unless inter-zone limits bind and handles local constraints through balancing instructions, so congestion stays out of PTF. PJM prices the network directly. That is the largest structural difference behind the rows below. Turkish rules are from the [DUY consolidated text](https://www.mevzuat.gov.tr/mevzuat?MevzuatNo=12985&MevzuatTur=7&MevzuatTertip=5), read with its Oct. 19, 2026 amendments ([RG 33405](https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-2.pdf)), unless cited otherwise, and the "what differs" column is my comparison.

| Turkey | Closest US equivalent | What differs |
|---|---|---|
| PTF ([[Energy Exchange Istanbul\|EPİAŞ]]) | Day-ahead LMP | PTF is an hourly price from a surplus-maximizing mixed-integer model over hourly, block and flexible orders ([EPİAŞ method, 2025](https://www.epias.com.tr/wp-content/uploads/2025/03/Gun-Oncesi-Elektrik-Piyasasi-PTF-Belirleme-Yontemi.pdf)). PJM commits units on their physical parameters and prices every bus |
| SMF ([[TEİAŞ]], DGP) | Real-time LMP | SMF is hourly today, a merit-order lookup on net instructed volume. The 15-minute DGP period may not start before Jan. 1, 2027. SCED prices every bus every five minutes |
| DGP tag 1 instructions | Congestion Price and FTRs | A constraint order above SMF is paid its own offer, so the cost stays out of the price. In LMP the same constraint changes the local price and creates rent |
| Imbalance price (DUY Art. 110): max(V, NPTF, SMF_N) × (1 + k) short, min(NPTF, SMF_P) × (1 - l) long | Deviation × real-time LMP | SMF_N and SMF_P are the highest and lowest 15-minute SMF in the hour. k is 6% and l is 3% when the system is short, the reverse when it is long, and both are 3% when it is balanced ([Decision 14030](https://www.resmigazete.gov.tr/eskiler/2025/12/20251229-19.pdf)). V is 100 TL/MWh from the billing period after Oct. 19, 2026 ([Decision 14911](https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-9.pdf)). Art. 110 has two more branches, read by OCR from image formulas: a short position priced at AFT × 1.05 × (1 + k), where AFT is the price cap and the trigger is (unverified), and a long position that pays B × (1 + l) when min(NPTF, SMF_P) is below V. PJM's deviation price carries no such multiplier |
| KGÜP and KÜPST | Day-ahead award and dispatch instruction | KÜPST charges deviation from plan beyond a tolerance, on a method Decision 14907 reset in the Oct. 19, 2026 gazette ([RG 33405](https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-9.pdf)). No equivalent charge appears in the PJM manuals read for this guide |
| GİP | No RTO-run equivalent found | Turkey has continuous intraday trading. In PJM, position changes run through bilateral trades, virtual bids in the day-ahead market, and real-time deviations |
| EAK | Economic Maximum in the offer | Both state what a unit will make available to the dispatcher |
| UEVM | Metered MWh in settlement | Same role |
| Primer and sekonder frekans kontrolü | Primary frequency response and regulation | Turkey pays reserve capacity at the highest accepted bid ([ancillary regulation](https://www.mevzuat.gov.tr/MevzuatMetin/yonetmelik/7.5.24112.pdf)). PJM has a regulation market but no primary frequency response market, and its "primary reserve" is a 10-minute product |

## Who Matters

Reliability authority, market operation, economic [[Frequency Regulation|regulation]] and emergency power sit with different bodies. Most 2026 fights are one pair of them colliding: [[Regional Transmission Organization|RTOs]] want reliability tools, monitors want cost discipline, generators want scarcity rents, states want low bills, and [[US Department of Energy|DOE]] wants units kept online.

| Player | What it controls | What it wants | Money position |
|---|---|---|---|
| [[North American Electric Reliability Corporation\|NERC]] and six Regional Entities ([[Midwest Reliability Organization\|MRO]], [[Northeast Power Coordinating Council\|NPCC]], [[ReliabilityFirst]], [[SERC Reliability Corporation\|SERC]], [[Texas Reliability Entity\|Texas RE]], [[Western Electricity Coordinating Council\|WECC]]) | Reliability standards for a system serving nearly 400 million people ([NERC SOR 2026 Overview](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf)). Standards bind once [[Federal Energy Regulatory Commission\|FERC]] approves them ([Latitude Media](https://www.latitudemedia.com/news/nerc-sounds-the-alarm-that-data-centers-risk-overtaxing-the-grid/)). Alerts do not ([NERC alert, May 4, 2026](https://www.nerc.com/globalassets/programs/bpsa/alerts/level-3-computational-load-alert.pdf)) | No blackouts. Critics say this tilts its forecasts toward alarm ([Utility Dive](https://www.utilitydive.com/news/nerc-overstates-reliability-risks-in-long-term-assessment-grid-strategies/814292/)) | Not a market participant |
| FERC | Wholesale markets and transmission, through [[Federal Power Act]] Sections 205 and 206. Its June 2026 [[Large Load Show-Cause Orders\|show-cause orders]] reach six RTOs and [[Independent System Operator\|ISOs]], not non-RTO regions ([Foley, June 30, 2026](https://www.foley.com/insights/publications/2026/06/ferc-issues-six-tailored-show-cause-orders-to-accelerate-large-load-interconnection/)). [[Laura Swett]] chairs ([196 FERC ¶ 61,214](https://www.pjm.com/-/media/DotCom/documents/ferc/orders/2026/20260921-el26-67-001.pdf)) | Faster large-load connection and defensible rates | Decides who pays |
| DOE | [[Federal Power Act Section 202(c)]] emergency orders, 43 by Apr. 2, 2026 ([POWER log](https://www.powermag.com/doe-has-issued-more-than-40-section-202c-emergency-orders-since-may-2025-heres-an-updated-log)), with DOE's numbering at 202-26-40 by Aug. 21 ([NRDC et al. filing](https://www.energy.gov/documents/motion-intervene-and-request-rehearing-natural-resources-defense-council-citizens-5)) | Units kept online | Its orders create costs. [[Consumers Energy]] expects to seek $303 million for Campbell through Sept. 30, 2026, after $344 million of [[Midcontinent Independent System Operator\|MISO]] revenue ([CMS 10-Q](https://www.sec.gov/Archives/edgar/data/811156/000081115626000032/cms-20260930.htm)) |
| States and governors | Retail rates, siting and integrated resource plans. [[PJM Interconnection\|PJM]] says its backstop follows January 2026 principles from the governors of its 13 states and the [[National Energy Dominance Council\|White House National Energy Dominance Council]] ([PJM, Oct. 29, 2026](https://insidelines.pjm.com/pjm-files-amended-reliability-backstop-proposal/)) | Low bills | Texas's governor ordered a [[Data Center\|data center]] audit directly ([POWER, Aug. 2026](https://powermag.com/abbott-orders-full-audit-of-texas-data-center-interconnection-queue-threatens-to-deny-grid-access/)) |
| RTOs and ISOs | Markets and, as BAs, the physical system | More reliability tools | [[Central Counterparty\|Clearinghouse]]. PJM billed $59.71 billion in H1 2026, which is not the same as cost to load ([Monitoring Analytics Q2 2026, §1](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)) |
| Independent market monitors | Market power policing. For H1 2026 PJM's monitor found energy results competitive and the 2025/26, 2026/27 and 2027/28 capacity results not competitive ([Monitoring Analytics Q2 2026, §1](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)) | Cost discipline, often against their own RTO | Not a market participant |
| Generators | Offers, outages and retirement timing | Scarcity rents | Energy, ancillary and capacity revenue. In the 2028/29 auction the whole RTO failed the Three-[[Pivotal Supplier\|Pivotal Supplier Test]], so mitigation applied to all existing generation ([PJM BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)) |
| Utilities and transmission owners | Wires and the [[Capital Plan\|capital plan]] | [[Rate Base Growth\|Rate base growth]] on rising load | Investor-owned capex is projected at $238.8 billion for 2026 ([EEI](https://www.eei.org/-/media/Project/EEI/Documents/Issues-and-Policy/Finance-And-Tax/EEI-Industry-Capital-Expenditures.pdf)) |
| Data centers | Where load arrives and how it behaves on the grid | [[Speed to Power\|Speed to power]]. Some appear willing to pay twice for grid costs in exchange for faster permitting ([Latitude Media, Oct. 29, 2026](https://www.latitudemedia.com/news/are-data-centers-ready-to-pay-double-to-unclog-the-grid/)) | [[Electric Reliability Council of Texas\|ERCOT]]'s queue was 474.7 GW in June 2026, 90.2% of it data centers ([POWER, Aug. 2026](https://powermag.com/abbott-orders-full-audit-of-texas-data-center-interconnection-queue-threatens-to-deny-grid-access/)) |
| Retail customers | Votes, and little else directly | Low bills | Most pay seasonal averages and do not see daily price moves ([EIA, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67106)). US residential averages 18.21 ¢/kWh in [[Energy Information Administration\|EIA]]'s 2026 forecast against 17.30 in 2025 ([EIA STEO, Oct. 6, 2026](https://www.eia.gov/outlooks/steo/archives/oct26.pdf)) |

### Who pays whom: PJM as the worked ledger

Money flows from retail customers through load-serving entities to generators, transmission owners and rights holders. PJM is the one RTO with a full ledger in this guide's sources. The figures below are from Table 1-9 of the [monitor's Q2 2026 report, §1](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf), January through June. The last line before the total is my remainder.

| Line | 2025, $/MWh | 2026, $/MWh | 2026, $ million | Goes to |
|---|---:|---:|---:|---|
| Day-ahead energy | 49.09 | 73.65 | 29,808 | Sellers, at nodal prices |
| Balancing energy | 1.17 | 2.11 | 854 | Real-time deviations |
| ARR credits | (1.44) | (3.13) | (1,268) | Returned to load |
| [[Self-Scheduled FTR\|Self-scheduled FTR]] credits | (1.26) | (2.85) | (1,153) | Returned to load |
| [[Uplift\|Energy uplift]] | 1.44 | 2.80 | 1,133 | Units short of their offers |
| Marginal loss surplus allocation | (0.70) | (1.28) | (517) | Returned |
| Energy subtotal, with smaller lines not shown | 49.21 | 72.68 | 29,415 | |
| Capacity | 6.39 | 19.61 | 7,938 | Capacity sellers |
| Transmission | 18.82 | 19.88 | 8,048 | Transmission owners |
| Remainder | 1.74 | 2.33 | | Other charges |
| Total | 76.16 | 114.50 | | |

Total cost rose 50.3%, with energy at 63.5% of the bill, capacity 17.1% and transmission 17.4%. Energy rose $23.47/MWh and capacity $13.22/MWh, so "capacity is the bill problem" is incomplete. Note what the energy subtotal contains: it is net of ARR and FTR credits, so [[Transmission Congestion|congestion]] money is partly returned, and it includes uplift. The monitor attributes $11.11/MWh of the H1 total to [[Computational Load|data center load]] in the [[Capacity Market|capacity market]] alone, a figure that excludes any effect on energy or transmission.

[[Revenue Adequacy|FTR funding]] was 88% for September 2026 and 100% for the 2026/27 planning year to date ([PJM Members Committee, Oct. 28, 2026](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mc/2026/20261028/20261028-item-05a---1-pjm-market-operations-report---presentation.pdf)). [[Demand Response|Demand response]] is paid in advance to cut use under stress, which is why call counts matter ([PJM, Oct. 15, 2026](https://insidelines.pjm.com/providing-reliable-electricity-in-a-new-reality/)).

## Where the Money Is

| Pool | Latest size | Who collects | What moves it |
|---|---|---|---|
| [[Inframarginal Rent\|Energy margin]] | Theoretical energy [[Generator Net Revenue\|net revenue]] in [[PJM Interconnection\|PJM]] rose 108% for a new CT, 76% for a new CC, 125% for coal and 40% for nuclear in H1 2026 ([Monitoring Analytics Q2 2026, §7](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf)) | Inframarginal generators | Gas, load, outages, penalty factors |
| Capacity | $16.4 billion cleared value for 2028/29, against $29.7 billion in PJM's uncapped simulation ([PJM BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf); [POWER](https://www.powermag.com/pjms-2028-2029-capacity-auction-falls-short-of-reliability-standard-for-second-straight-year/)) | Capacity sellers | [[Long-Term Load Forecast\|Load forecast]], the [[PJM Capacity Price Collar\|price collar]], accreditation |
| Scarcity | [[PJM Western Hub\|West Hub]] real-time prices above $1,000/MWh on 32 days through late September 2026, 17 in 2025 and 6 in 2024 ([CBRE, Oct. 1, 2026](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review)) | Units running and reserves cleared in those intervals | Outages, reserve requirements, demand curves |
| [[Transmission Congestion\|Congestion]] | $3,539.7 million in PJM in H1 2026, up 179.9% ([Monitoring Analytics Q2 2026, §1](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)) | FTR and ARR holders, and through them load | Line limits, outages, penalty factors |
| [[Uplift]] | $1,133 million in PJM in H1 2026; $805 million in 10 days of Fern, 31% of it to 51 [[Commonwealth Edison\|ComEd]] units ([PJM market monitor, Apr. 8, 2026](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mic/2026/20260408/20260408-item-09---winter-storm-fern-analysis---imm.pdf)) | Units whose market revenue fell short of their offers | Out-of-market commitment, gas spikes |
| Wires | $238.8 billion of investor-owned capex projected for 2026, including $72.3 billion distribution and $44.5 billion transmission; $1.36 trillion for 2026-30 against $1.44 trillion for all of 2016-25 ([EEI](https://www.eei.org/-/media/Project/EEI/Documents/Issues-and-Policy/Finance-And-Tax/EEI-Industry-Capital-Expenditures.pdf)) | Regulated utilities | Rate cases, [[Load Growth\|load growth]] |
| Fast flexibility | [[Electric Reliability Council of Texas\|ERCOT]] batteries fell from $193/kW-year in 2023 to $24/kW-year annualized in 2026 through Aug. 16 ([Modo Energy](https://modoenergy.com/research/en/ercot-bess-buildout-q3-2026)) | Batteries | Saturation of thin markets |
| [[Speed to Power\|Speed to power]] | [[Reliability Backstop Procurement\|PJM backstop]] terms up to 15 years, MW-weighted maximum $555/MW-day ([PJM, Oct. 29, 2026](https://insidelines.pjm.com/pjm-files-amended-reliability-backstop-proposal/)) | New supply that can arrive in time | [[Federal Energy Regulatory Commission\|FERC]], turbine and queue timing |

Energy remains the largest pool, and the regional spread is enormous. At the 2026 power-sector gas price of $3.94/[[Million British Thermal Units|MMBtu]], a 7,535 [[Heat Rate|Btu/kWh]] [[Combined-Cycle Gas Turbine|combined cycle]] burns $29.7/MWh of fuel. That leaves about $55/MWh against [[Energy Information Administration|EIA]]'s PJM West forecast and about $4/MWh against [[ERCOT North Hub|ERCOT North]] ([EIA STEO, Oct. 6, 2026](https://www.eia.gov/outlooks/steo/archives/oct26.pdf); [EIA Table 8.2](https://www.eia.gov/electricity/annual/html/epa_08_02.html)). Both figures use a national gas price and all-hours averages, so read them as a contrast and not as a plant's margin.

Thin ancillary markets pay best first and saturate first. ERCOT's ancillary cost was $0.39/MWh of load in 2025, down 60% ([ERCOT monitor, 2025 report](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)), and the battery revenue line in the table is the other side of that number.

**Example 6: turning a capacity price into a bill.** The [[Reliability Requirement|reliability requirement]] is forecast peak times the [[Forecast Pool Requirement]] (FPR), the required reserve level in unforced terms ([PJM 2029/30 parameters report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction-report.pdf)). For 2028/29, 156,013 MW ÷ 165,954 MW gives an FPR of 0.9401.

$$
\text{Cost per MWh} = \frac{\text{FPR} \times P_{cap} \times 365}{8{,}760 \times LF}
$$

`P_cap` is the clearing price in $/MW-day and `LF` is the customer's [[Load Factor|load factor]] on its allocated [[Peak Load Contribution|peak load contribution]], not on its own maximum demand ([PJM Manual 18, §7.4](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf)). At $325/MW-day the cost is about $111,500 per MW of peak per year. That is $12.73/MWh at a 100% load factor and $21.22/MWh at 60%, which is why capacity prices hit peaky loads hardest. Self-supply, bilateral hedges and [[Fixed Resource Requirement|FRR]] all sit outside this arithmetic.

Keep real cost and transfer apart when reading any of these pools. Example 3 had $14,000/h of rent on $3,500/h of real cost. Who holds the FTR changes who wins, while the society-wide loss is the smaller number.

## State of Play

All figures are as of Nov. 1, 2026 unless dated otherwise.

### Demand

| Item | Figure | Date | Source |
|---|---|---|---|
| [[PJM Interconnection\|PJM]] peak | 162.6 GW ([[Hourly and Daily Balancing Authority Operations Report\|EIA-930]]); about 162,700 MW actual and 168,158 MW with [[Demand Response\|demand response]] added back (PJM, preliminary) | July 2, 2026 | [EIA](https://www.eia.gov/todayinenergy/detail.php?id=68305); [PJM, July 3](https://insidelines.pjm.com/pjm-hot-weather-operations-update-july-3/); [PJM, July 10](https://insidelines.pjm.com/pjm-serves-load-through-record-breaking-july-heat/) |
| [[Electric Reliability Council of Texas\|ERCOT]] peak | 91.1 GW, a record | July 22, 2026 | [EIA](https://www.eia.gov/todayinenergy/detail.php?id=68305) |
| [[Southwest Power Pool\|SPP]] peak | 58.0 GW, a record | July 27, 2026 | [EIA](https://www.eia.gov/todayinenergy/detail.php?id=68305) |
| [[California Independent System Operator\|CAISO]] peak | 50.0 GW; EIA-930 record 51.1 GW from Sept. 6, 2022 | Sept. 9, 2026 | [EIA](https://www.eia.gov/todayinenergy/detail.php?id=68305) |
| [[ISO New England\|ISO-NE]] peak | 25.3 GW; EIA-930 record 25.9 GW from June 24, 2025; 28,130 MW in 2006 by ISO-NE's count | July 2, 2026 | [EIA](https://www.eia.gov/todayinenergy/detail.php?id=68305); [ISO-NE](https://www.iso-ne.com/about/key-stats/) |
| NYISO peak | 31.1 GW; 34.0 GW in 2013 by NYISO's count | July 2, 2026 | [EIA](https://www.eia.gov/todayinenergy/detail.php?id=68305) |
| [[Midcontinent Independent System Operator\|MISO]] peak | 121.5 GW; 127.1 GW in 2011 by MISO's count | June 30, 2026 | [EIA](https://www.eia.gov/todayinenergy/detail.php?id=68305) |
| ERCOT weekly average load | 74.5 GW, 6% above the prior record of 70.0 GW | Week ending Aug. 22, 2026 | [EIA](https://www.eia.gov/todayinenergy/detail.php?id=68084) |
| US sales | 4,058 BkWh in 2025, forecast 4,152 in 2026 and 4,217 in 2027 | Oct. 6, 2026 | [EIA STEO](https://www.eia.gov/outlooks/steo/archives/oct26.pdf) |

The summer peaks came during the hottest summer on record nationally ([EIA, Oct. 15, 2026](https://www.eia.gov/todayinenergy/detail.php?id=68305)). [[Load Growth|Demand growth]] averaged about 1.7% a year in 2020-25 against 0.1% in 2005-19 ([EIA](https://www.eia.gov/todayinenergy/detail.php?id=67344)). PJM's earlier record was 165,563 MW on Aug. 2, 2006. Its 168,158 MW for July 2 is a preliminary estimate of demand absent curtailment, resting on about 6,113 MW of demand response ([PJM, July 10, 2026](https://insidelines.pjm.com/pjm-serves-load-through-record-breaking-july-heat/)). PJM put actual [[Peak Demand|peak load]] that day near 162,700 MW ([PJM, July 3, 2026](https://insidelines.pjm.com/pjm-hot-weather-operations-update-july-3/)), close to [[Energy Information Administration|EIA]]'s 162.6 GW, and the add-back covers the 5.6 GW gap between the two series. Load actually served therefore stayed about 2.9 GW under the 2006 figure, so the record depends on the add-back. Official numbers follow a 60-day demand response evaluation, and whether the 2006 figure is on the same basis was not established. EIA's CAISO and ISO-NE "records" are EIA-930 series records, and CAISO's own history could not be fetched. [[CBRE]] puts ERCOT's peak at 91.3 GW, so even a record has more than one value.

### Prices

| Hub ($/MWh) | 2025 | 2026 forecast | 2027 forecast |
|---|---:|---:|---:|
| [[PJM Western Hub\|PJM West]] | 60.09 | 84.95 | 79.03 |
| ISO-NE | 75.58 | 74.02 | 69.54 |
| SPP South | 37.91 | 36.16 | 34.50 |
| [[ERCOT North Hub\|ERCOT North]] | 37.33 | 33.68 | 34.58 |
| [[Mid-Columbia]] | 45.57 | 35.02 | 35.35 |
| [[Palo Verde]] | 31.43 | 26.36 | 29.76 |

Source: [EIA STEO Table 7a, Oct. 6, 2026](https://www.eia.gov/outlooks/steo/archives/oct26.pdf). EIA expects 11-hub wholesale power to average $52/MWh in 2026, up 11%, and $49/MWh in 2027. PJM is up 41%, the most of any region, and CAISO reached historic lows. [[Henry Hub]] is $3.53 for 2025, $3.48 estimated for 2026 and $3.16 forecast for 2027.

PJM's real-time load-weighted [[Locational Marginal Pricing|LMP]] was $75.03/MWh for 2026 to date. September was $82/MWh against $44 in 2025 and $32 in 2024, with 93 five-minute shortage-pricing intervals ([PJM, Oct. 28, 2026](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mc/2026/20261028/20261028-item-05a---1-pjm-market-operations-report---presentation.pdf)). The H1 figure rose $20.79 to $72.54/MWh, of which $9.43 (45.3%) was the penalty-factor component and $7.26 (34.9%) fuel ([Monitoring Analytics Q2 2026, §1](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)). [[Winter Storm Fern]], in late January 2026, took PJM's day-ahead LMP to an average of $362/MWh and real-time to $290/MWh ([PJM market monitor, Apr. 8, 2026](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mic/2026/20260408/20260408-item-09---winter-storm-fern-analysis---imm.pdf)).

Use the monitor's $3,539.7 million for PJM's H1 total [[Transmission Congestion|congestion]]. A Reuters report opened with congestion up "43% to $6 billion" ([Reuters via Kitco, Aug. 21, 2026](https://www.kitco.com/news/off-the-wire/2026-08-21/largest-us-grids-transmission-constraint-costs-surge-6-billion-2026)), but the $6 billion is the monitor's [[Transmission Constraint Penalty Factor|transmission constraint penalty factor]] contribution, not congestion ([Monitoring Analytics Q2 2026, §1](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)). The report's own comparison, $6 billion against $2.1 billion, is a 186% rise, so the 43% does not match it either.

### Operations and adequacy

- PJM, Oct. 12-14, 2026: temperatures up to 20 degrees above normal, more than 61,000 MW out (more than two-thirds planned, about 15,000 MW unplanned), and 66% of fleet capacity available even after recalling about 10,000 MW ([PJM, Oct. 15](https://insidelines.pjm.com/providing-reliable-electricity-in-a-new-reality/); [PJM, Oct. 22](https://insidelines.pjm.com/pjm-ferc-focus-on-large-load-challenges-at-tech-conference/)). PJM issued Maximum Generation and Load Management Alerts and [[Pre-Emergency Load Management Reduction|Pre-Emergency Load Management]] on Oct. 13-14 and recalled non-firm sales to neighbors ([PJM, Oct. 2026](https://insidelines.pjm.com/operations-update-extends-maximum-generation-alert-calls-on-demand-response/)).
- PJM's September 2026 events: a Sept. 1 peak of about 152,800 MW, and a Sept. 17 peak just under 127,000 MW with 37,916 MW of outages (20.7%) on Sept. 18 ([PJM, Oct. 12, 2026](https://insidelines.pjm.com/pjm-reviews-september-hot-weather-operations/)).
- PJM activated demand response on nine days in 2026, and 15 days across 2025-26 against eight days in 2015-24 ([PJM, Oct. 15, 2026](https://insidelines.pjm.com/providing-reliable-electricity-in-a-new-reality/)).
- PJM capacity prices: $28.92 (2024/25), $269.92 (2025/26), $329.17 (2026/27), $333.44 (2027/28) and $325.00/MW-day (2028/29), the third straight clear at the cap. The July 14, 2026 auction procured 149,181.6 MW including [[Fixed Resource Requirement|FRR]], 6,831.3 MW below the requirement, for a 14.7% total [[Planning Reserve Margin|reserve margin]] against a 20% target. New or uprated supply was 524.7 MW. Uncapped, PJM simulates $554.72/MW-day, and $776.69 in [[Commonwealth Edison|ComEd]] ([PJM BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)).
- The 2029/30 auction runs Dec. 9-15, 2026 under the same collar ([PJM schedule](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.pdf); [POWER](https://www.powermag.com/pjms-2028-2029-capacity-auction-falls-short-of-reliability-standard-for-second-straight-year/)). Posted parameters show a forecast peak of 171,916 MW, up 3.6%, and a [[Reliability Requirement|reliability requirement]] of 158,712 MW, up 1.7% ([PJM 2029/30 parameters report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction-report.pdf)).
- [[Reliability Backstop Procurement]]: on Sept. 29, 2026 [[Federal Energy Regulatory Commission|FERC]] accepted PJM's proposal but suspended it to Feb. 28, 2027, subject to refund, with a [[Paper Hearing|paper hearing]] and a [[Federal Power Act Section 206|Section 206]] proceeding ([196 FERC ¶ 61,245](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf)). PJM announced an amended proposal on Oct. 29 and filed it on Nov. 9 as ER27-454 ([PJM answer, p. 1](https://www.pjm.com/-/media/DotCom/documents/ferc/filings/2026/20261222-er27-454-000.pdf)), with launch Mar. 1, 2027, bids closing Mar. 28 and results May 10. Costs follow Large Load growth ([PJM, Oct. 29, 2026](https://insidelines.pjm.com/pjm-files-amended-reliability-backstop-proposal/)).
- PJM published its first accepted [[Expedited Interconnection Track]] projects on Oct. 7, 2026: two [[ENGIE]] batteries (1,660 MW) and a gas upgrade, more than 2,100 MW [[Installed Capacity Rating|nameplate]] in total, for mid-2029 ([PJM, Oct. 8, 2026](https://insidelines.pjm.com/pjm-accepts-first-expedited-interconnection-track-projects/)).

### Reliability record and rules

- 2025 had no [[Energy Emergency Alert|EEA 3]] [[Firm Load Shed|firm load shed]] across 10 EEA 3 declarations. Hours were 71 in 2021, 56.5 in 2022, 0 in 2023 and 0.4 in 2024 ([NERC SOR 2026 Technical Assessment](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_technical_assessment.pdf)).
- That metric leaves out load lost outside energy emergencies. On Nov. 13, 2025 a planned 500 kV outage, with its [[Remedial Action Scheme|remedial action scheme]] effectively disabled, collapsed voltage to about 0.30 [[Per-Unit Voltage|per unit]], tripped more than 4,800 MW in six seconds and cost just over 1,100 MW of load. About 250,000 customers across parts of Montana, South Dakota, Wyoming and Nebraska were out for up to nine hours (same source, ch. 1).
- [[North American Electric Reliability Corporation|NERC]] also reviewed four of six pre-contingent load sheds over a 13-month span in 2024-25, each of 115 to 150 MW where sized. All came in shoulder seasons with generation and transmission out and load above forecast ([NERC incident review, Mar. 4, 2026](https://www.nerc.com/globalassets/our-work/reports/event-reports/incident-review-load-pocket-shoulder-season-challenges.pdf)). A similar mix of outages and unseasonable load drove PJM's October 2026 procedures, at [[Regional Transmission Organization|RTO]] scale and without load shed.
- Frequency response and [[Inertia|inertia]] metrics are rated "Improving" for Eastern, Texas and Western. Québec's inertia metric is "Actionable" because of low hydro (same source).
- Conventional [[Forced Outage Rate|forced outage rate]] (WEFOR) rose to 9.2% in 2025 from 7.6%, against a norm rarely above 8%. Coal went from 11.2% to 14.1%, [[Combined-Cycle Gas Turbine|combined cycle]] from 4.2% to 5.7% and simple-cycle gas from 20.7% to 22.8%, while nuclear improved to 2.2% ([NERC SOR 2026 Overview, June 24, 2026](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf)).
- [[Interconnection Reliability Operating Limit|IROL]] exceedances over 10 minutes in Eastern-Québec rose to 19 in 2025 against a five-year average of 11.8. Texas and Western had none. Installed conventional capacity reported to [[Generating Availability Data System|GADS]] fell from 913,103 MW in 2021 to 876,982 MW in 2025 ([NERC SOR 2026 Technical Assessment](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_technical_assessment.pdf)).
- NERC's LTRA, published Jan. 29, 2026, projects 224 GW summer and 245 GW winter peak growth over 10 years, with 13 of 23 areas facing adequacy challenges ([NERC LTRA 2025](https://www.nerc.com/globalassets/our-work/assessments/nerc_ltra_2025.pdf)).
- Since May 15, 2026, Category 2 inverter owners and operators must register and comply with applicable standards. NERC identified 531 such facilities ([NERC SOR 2026 Overview](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf)). A third-party summary says about 800 newly registered entities, a different unit that this guide could not reconcile ([Zero Emission Grid, June 17, 2026](https://www.zeroemissiongrid.com/iso-rto/ercot-ibrwg-06-15/)).
- [[FERC Order 901]] work, per that June 2026 third-party summary: Milestone 2 is approved except [[Ride-Through|ride-through]] revisions under [[NERC Standard PRC-029-2|PRC-029-2]], which narrowly missed ballot approval and targeted an August 2026 filing. Milestone 3 was approved in February 2026 ([Zero Emission Grid](https://www.zeroemissiongrid.com/iso-rto/ercot-ibrwg-06-15/)). NERC's board has since adopted PRC-029-2, on Aug. 18, and [[NERC Standard TPL-001-5.1|TPL-001]]-6, on Oct. 8, and both version histories list FERC approval as pending ([PRC-029-2](https://www.nerc.com/globalassets/standards/reliability-standards/prc/prc-029-2.pdf); [TPL-001-6](https://www.nerc.com/globalassets/standards/reliability-standards/tpl/tpl-001-6.pdf)). Whether either has been filed at FERC is unconfirmed.
- ERCOT stakeholders approved [[NOGRR272]] and PGRR121 in November 2025, requiring new batteries with [[Interconnection|interconnection]] agreements dated on or after Apr. 1, 2026 to demonstrate [[Grid-Forming Inverter|grid-forming capability]] ([NERC SOR 2026 Overview](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf)).

### Large loads

- Load-loss events: about 1,500 MW on July 10, 2024 ([NERC](https://www.nerc.com/globalassets/our-work/reports/event-reports/incident_review_large_load_loss.pdf)); 1,800 MW in February 2025 and 1,300 MW in June 2025 ([NERC SOR 2026 Overview](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf)); about 3,900 MW in PJM on July 22, 2026, which "caused concerning voltage fluctuations" ([PJM, Oct. 22, 2026](https://insidelines.pjm.com/pjm-ferc-focus-on-large-load-challenges-at-tech-conference/)).
- NERC's [[NERC Level 3 Alert|Level 3 alert]] of May 4, 2026 set seven Essential Actions, with reporting due Aug. 3, and states it "does not create a mandatory obligation to take the Essential Actions" ([NERC alert](https://www.nerc.com/globalassets/programs/bpsa/alerts/level-3-computational-load-alert.pdf)).
- On July 16, 2026 FERC directed NERC to file [[Computational Load|computational load standards]] by Dec. 31 ([POWER](https://www.powermag.com/ferc-orders-mandatory-nerc-reliability-standards-for-data-center-and-other-computational-loads/)). NERC announced on Oct. 15 that the package had passed its final ballot ([POWER](https://www.powermag.com/nerc-reliability-standards-for-data-centers-and-crypto-loads-pass-final-ballot-advance-to-board-review/)), and its board adopted it at a special meeting on Oct. 26 ([RTO Insider, lead only](https://www.rtoinsider.com/149724-nerc-trustees-approve-large-loads-standards/); [Utility Dive](https://www.utilitydive.com/news/reliability-standards-ai-data-centers-crypto-miners-pass-final-nerc-ba/833094/)).
- The package has three new standards: [[NERC Standard CLO-001-1|CLO-001-1]] (interconnection studies, commissioning and planning data), [[NERC Standard CLO-002-1|CLO-002-1]] (operational data, communications and operating instructions) and [[NERC Standard CLO-003-1|CLO-003-1]] (protection coordination and disturbance monitoring), plus revisions FAC-001-5 and FAC-002-5. It applies to sites of at least 50 MW connected at 100 kV or above, up from an initial proposal of 20 MW and 60 kV. It sets no industry-wide minimum voltage or frequency ride-through requirement ([POWER](https://www.powermag.com/nerc-reliability-standards-for-data-centers-and-crypto-loads-pass-final-ballot-advance-to-board-review/)). NERC's Standards Committee approved a further project on Oct. 21, on ride-through and [[Real Power|active power]] recovery for computational loads ([RTO Insider, lead only](https://www.rtoinsider.com/149147-nerc-standards-committee-approves-large-load-project/)).
- Ride-through is moving faster regionally. ERCOT's [[NOGRR282]], approved by the [[Public Utility Commission of Texas|Texas PUC]] on July 9, took effect Aug. 1, 2026 ([POWER commentary](https://www.powermag.com/3-gw-off-pjm-again-what-nercs-2024-investigation-already-told-us/)), and PJM plans to file its proposal in November ([PJM](https://insidelines.pjm.com/reliability-standards-to-manage-large-load-disconnection-events-proposed-by-pjm/)).
- FERC chose six Section 206 [[Large Load Show-Cause Orders|show-cause orders]] on June 18, 2026 over a single rule, and they change no tariff yet ([Foley](https://www.foley.com/insights/publications/2026/06/ferc-issues-six-tailored-show-cause-orders-to-accelerate-large-load-interconnection/); [Orrick](https://www.orrick.com/en/Insights/2026/07/FERC-Show-Cause-Orders-Signal-Broad-Reform-to-Large-Load-Interconnection-Policies)). FERC granted PJM's [[Abeyance|abeyance]] on Aug. 14. Responses are due Nov. 16 and answers Dec. 16, and a [[Federal Power Act Section 205|Section 205]] filing by Nov. 16 suspends the duty to respond ([196 FERC ¶ 61,214](https://www.pjm.com/-/media/DotCom/documents/ferc/orders/2026/20260921-el26-67-001.pdf)).
- On Oct. 9, 2026 FERC accepted PJM's [[Large Load]] definition and registry but rejected its [[Interim Resource Adequacy Service]], finding that provisions "appear to dictate which retail customers taking retail service will be curtailed" ([197 FERC ¶ 61,019](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9207/20261009-er26-3515-000.pdf)).
- SPP has approved [[High Impact Large Load]] processes and Conditional HILL Service, a [[Non-Firm Transmission Service|non-firm service]] for up to seven years ([Foley](https://www.foley.com/insights/publications/2026/06/ferc-issues-six-tailored-show-cause-orders-to-accelerate-large-load-interconnection/)).
- Texas: [[Greg Abbott|Gov. Abbott]] ordered a full audit of the [[Interconnection Queue|interconnection queue]] on Aug. 3 ([POWER](https://powermag.com/abbott-orders-full-audit-of-texas-data-center-interconnection-queue-threatens-to-deny-grid-access/)). EIA calls it a moratorium ([EIA](https://www.eia.gov/todayinenergy/detail.php?id=68084)), and CBRE calls it a pause expiring by year-end, with 44 GW of large loads holding conditional capacity ([CBRE](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review)).
- The permitting bill [[Bipartisan American Affordability and Jobs Act|BAAJA]] became Public Law 119-155 on Dec. 3, 2026 ([National Archives](https://www.archives.gov/federal-register/laws/current.html)). By Mar. 3, 2027 FERC must revise its 1994 transmission pricing policy and propose a rule, so that [[Data Center|data center]] customers pay the embedded cost and a reasonable assessment of the incremental cost ([enrolled text, § 2107(a)(3)](https://www.govinfo.gov/content/pkg/BILLS-119hr2347enr/html/BILLS-119hr2347enr.htm)). The bill was reported at 20 MW and up in October ([Latitude Media](https://www.latitudemedia.com/news/are-data-centers-ready-to-pay-double-to-unclog-the-grid/)), but that section has no MW threshold. FERC is to define the [[Eligible Customer|eligible customer]].

### Federal emergency orders

- The [[US Court of Appeals for the D.C. Circuit|D.C. Circuit]] held that [[Federal Power Act Section 202(c)|Section 202(c)]] "is best read to apply where the Department identifies a risk of substantial harm from inadequate electricity supply that calls for immediate action by [[US Department of Energy|DOE]] in particular, as opposed to by the states." It vacated the first [[J.H. Campbell Emergency Orders|Campbell order]], noting [[Vacatur|vacatur]] "will not be disruptive because the Order under review has already expired" ([opinion, Sept. 11, 2026](https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159-2192454.pdf)). Challenges to extension orders stay in abeyance ([ArentFox Schiff](https://www.afslaw.com/perspectives/energy-cleantech-counsel/dc-circuit-decision-emphasizes-limits-does-emergency-grid)).
- The orders continue. Campbell's sixth runs Aug. 17 through Nov. 14, 2026 ([DOE](https://www.energy.gov/articles/energy-secretary-keeps-coal-fired-generation-operational-midwest)). [[Consumers Energy]] expects DOE to appeal and to issue more orders ([CMS 10-Q](https://www.sec.gov/Archives/edgar/data/811156/000081115626000032/cms-20260930.htm)). DOE renewed [[Eddystone Emergency Orders|Eddystone]] by Order 202-26-40 on Aug. 21, and public-interest groups seek rehearing using the [[J.H. Campbell Section 202(c) Ruling|Campbell ruling]] ([NRDC et al. filing](https://www.energy.gov/documents/motion-intervene-and-request-rehearing-natural-resources-defense-council-citizens-5)). Other retirement deferrals cover [[Centralia Emergency Orders|Centralia]], [[Schahfer Emergency Orders|Schahfer]], Culley and Craig ([ArentFox Schiff](https://www.afslaw.com/perspectives/energy-cleantech-counsel/dc-circuit-decision-emphasizes-limits-does-emergency-grid)).
- A new order type: for the ninth time this year as of Oct. 15, DOE let PJM direct data centers onto backup generation. PJM has not used it ([PJM, Oct. 15, 2026](https://insidelines.pjm.com/providing-reliable-electricity-in-a-new-reality/)).

### Resources and market design

- Batteries reached nearly 52 GW by mid-2026, from 43.6 GW at end-2025, with 14 GW more planned for H2 2026 ([EIA, Aug. 2026](https://www.eia.gov/todayinenergy/detail.php?id=67925)).
- Developers planned a record 86 GW of additions for 2026 (solar 43.4, batteries 24, wind 11.8, gas 6.3) after 53 GW in 2025. These are December 2025 plans, not results ([EIA](https://www.eia.gov/todayinenergy/detail.php?id=67205)).
- In CAISO, April 2026 capacity was solar 25 GW, batteries 16 GW and gas 29 GW. Gas generation fell 60% in January-May against the same period of 2024 ([EIA, June 2026](https://www.eia.gov/todayinenergy/detail.php?id=67784)).
- EIA's 2026 generation shares: gas 40%, nuclear 18%, coal 16%, wind 11%, solar 8%, hydro 6% ([EIA STEO, Oct. 6, 2026](https://www.eia.gov/outlooks/steo/archives/oct26.pdf)).
- ERCOT's [[Real-Time Co-Optimization|Real-Time Co-Optimization plus Batteries]] went live Dec. 5, 2025. [[Yes Energy]] compares December-June before and after launch and finds hub prices down ([[Security-Constrained Economic Dispatch|SCED]] $30.20 to $26.69, day-ahead $30.99 to $26.19, Fern excluded) and ancillary costs generally down except [[Non-Synchronized Reserve|non-spin]] ([Yes Energy, July 2026](https://www.yesenergy.com/blog/6-months-in-review-ercot-rtcb)). ERCOT's estimate of more than $1 billion a year in savings is a projection made before launch ([Engie, Dec. 2025](https://www.engieresources.com/?p=4413)).
- [[Extended Day-Ahead Market|EDAM]] launched May 1, 2026 with [[PacifiCorp]], a month after SPP's [[SPP RTO West|RTO West]] expansion, and [[Markets+]] is due in 2027 ([Modo Energy](https://modoenergy.com/research/caiso-spp-extended-day-ahead-market-launch-edam-western-interconnection-markets-plus)). [[Portland General Electric]] joined on Oct. 1 ([RTO Insider, lead only](https://www.rtoinsider.com/147173-pge-edam-entry-smooth-huge-opportunities/)).
- A January 2025 fire functionally destroyed the 300 MW Moss Landing battery plant, and NERC does not treat it as a significant system risk ([NERC SOR 2026 Overview](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf)). A new fire ignited there during decommissioning on Sept. 18, 2026 ([Canary Media](https://www.canarymedia.com/articles/batteries/vistra-moss-landing-on-fire-again)).

### What this guide could not confirm

- WebSearch ran out in both the research pass and the Nov. 1 audit, so late updates came from direct fetches of primary documents and, in the research pass, from other research notes in this repo. Developments only a search would surface may be missing, such as a DOE rehearing petition in the Campbell case or FERC filings for PRC-029-2 and TPL-001-6. ferc.gov and ercot.com returned 403 and caiso.com failed in the research pass, and ercot.com and caiso.com failed again in the audit, so FERC orders were read from PJM-hosted copies, and ERCOT and CAISO facts rest largely on secondary sources.
- Show-cause status for MISO, SPP, ISO-NE, NYISO and CAISO was not confirmed. Only PJM's dates come from a FERC order.
- Eastern-Western tie capacity, ERCOT [[Direct Current Tie|DC tie]] capacity, real-time ERCOT inertia and CAISO's own peak history were not retrieved.
- Single-source items: [[Oak Ridge National Laboratory|Oak Ridge]]'s inertia findings come through a trade association summary, and Ember and [[Grid Strategies]] through coverage of their reports. [[National Laboratory of the Rockies|NREL]]'s frequency discussion dates from 2020. [[Plus Power]]'s NOGRR272 comments and the 2024 PUCT filing rest on search snippets, and both returned 403 in the audit.
- The monitor's 94% figure is stated in its §3 and disputed by PJM. Its method was not rebuilt here.
- Non-RTO Southeast and West money flows, and full ledgers for RTOs other than PJM, are outside this guide.

## Live Debates

### Is the adequacy alarm overstated?

The alarm case: [[North American Electric Reliability Corporation|NERC]]'s LTRA calls the outlook "worsening," finds 13 of 23 areas challenged, and projects summer peak growth of 224 GW over 10 years, 69% above last year's 132 GW ([NERC LTRA 2025](https://www.nerc.com/globalassets/our-work/assessments/nerc_ltra_2025.pdf)). [[PJM Interconnection|PJM]]'s realized shortfalls and 2026 emergencies back it up. [[Federal Energy Regulatory Commission|FERC]] [[Laura Swett|Chairman Swett]] says "Maintaining the status quo guarantees crisis" ([Utility Dive](https://www.utilitydive.com/news/nerc-overstates-reliability-risks-in-long-term-assessment-grid-strategies/814292/)).

The skeptic case: [[Grid Strategies]], writing for environmental groups, calls the LTRA "too pessimistic" because it counts only projects with [[Interconnection|interconnection]] agreements, relies on stale utility data and ignores imports ([Utility Dive](https://www.utilitydive.com/news/nerc-overstates-reliability-risks-in-long-term-assessment-grid-strategies/814292/); [Goggin testimony, Mar. 17, 2026](https://d1dth6e84htgma.cloudfront.net/03_17_2026_ENG_Testimony_Goggin_9c06568654.pdf)). NERC's own Summer 2026 assessment says multiple areas cut forecasts for the slower pace of [[Large Load|large loads]], while 58.5 GW of new resources outpaced demand ([NERC SRA 2026](https://www.nerc.com/globalassets/our-work/assessments/nerc_sra_2026.pdf)). NERC's LTRA, which predates the critique, says it used published criteria, probabilistic studies, reserve margins and risk scenarios ([Utility Dive](https://www.utilitydive.com/news/nerc-overstates-reliability-risks-in-long-term-assessment-grid-strategies/814292/)), and its later State of Reliability notes that 2025 peaks approached or exceeded forecasts in several areas ([NERC SOR 2026 Overview](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf)).

Where the evidence points: both are partly right. The skeptics' best point is long-term forecast inflation. The alarm case's best point is operational and regional, in PJM. I give PJM's operating record more weight than any 10-year forecast, and I read the 224 GW as a scenario.

### Is falling inertia a real constraint?

The managed case: frequency metrics are "Improving" in the three main interconnections ([NERC SOR 2026 Technical Assessment](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_technical_assessment.pdf)). NERC's planning studies found zero [[Critical Inertia|critical inertia]] conditions at up to 17.9% non-synchronous penetration in the East (nadir 59.93 Hz), 42.9% in the West (59.65 Hz) and 65.7% in Texas, where the result comes from analysis of operating procedures and not a dynamic study ([NERC LTRA 2025](https://www.nerc.com/globalassets/our-work/assessments/nerc_ltra_2025.pdf)).

The risk case: NERC's summary names "lower-[[Inertia|inertia]] systems" among correlated stresses ([NERC SOR 2026 Overview](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf)). The Eastern [[Underfrequency Load Shedding|UFLS]] margin is trending down, though by only 0.003 Hz, which NERC calls de minimis. [[Midcontinent Independent System Operator|MISO]] lists fewer synchronous resources as a stability concern ([MISO, 2026](https://cdn.misoenergy.org/2026%20Reliability%20Imperative%20Report744320.pdf)). [[Oak Ridge National Laboratory|Oak Ridge]] and UTK work says [[Electric Reliability Council of Texas|ERCOT]] reached its critical threshold at 20% inverter penetration without [[Virtual Inertia|virtual inertia]], sat at 44% in 2024 and compensates with load-responsive reserves. The same work flags [[California Independent System Operator|CAISO]] as high risk, with regional [[Rate of Change of Frequency|RoCoF]] up to six times the rest of [[Western Electricity Coordinating Council|WECC]], while the East and wider West stay well within margin ([NHA summary, July 2026](https://hydro.org/wp-content/uploads/2026/07/July-2026-Markets-Design-Committee-Meeting-Summary.pdf)).

Where the evidence points: US frequency performance has improved as batteries spread, and the risk is regional and paid for through compensating services. The stronger current concerns are voltage, oscillations, [[Ride-Through|ride-through]] and model quality. Iberia, the 1,132 MW oscillation trip and the [[Data Center|data center]] voltage events all point there.

### Should grid-forming capability be mandatory?

The case for: ERCOT stakeholders judged it worth requiring of every new battery with an interconnection agreement dated on or after Apr. 1, 2026 ([NERC SOR 2026 Overview](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf)).

The case against: [[Plus Power]] asked ERCOT to limit the rule until location-specific studies are done, a filing seen only in a search snippet (unverified) ([ERCOT filing](https://www.ercot.com/files/docs/2025/09/16/272NOGRR-29-Plus-Power-Comments-091625.pdf)). Inverter support also has an opportunity cost, since virtual inertia means de-loading from energy markets ([NHA summary, July 2026](https://hydro.org/wp-content/uploads/2026/07/July-2026-Markets-Design-Committee-Meeting-Summary.pdf)).

Where the evidence points: no measured US outcome exists yet. ERCOT's rule is the natural experiment.

### Which fleet is the reliability problem?

The thermal-first case: NERC's [[Jim Robb]] says coal and gas fall from 62% of summer peak capacity to 48% by 2035, retirements cut on-site fuel, and the mix grows weather dependent ([Robb testimony, Mar. 17, 2026](https://d1dth6e84htgma.cloudfront.net/03_17_2026_ENG_Testimony_Robb_90d31af898.pdf)). Coal generation rose 31% week on week during Fern ([EIA](https://www.eia.gov/todayinenergy/detail.php?id=67084)). FERC and NERC credited recommendations from past storm reports and [[Federal Power Act Section 202(c)|202(c)]] orders for Fern's performance ([T&D World, Sept. 23, 2026](https://www.tdworld.com/reliability-and-resiliency/news/55407322/ferc-nerc-review-finds-bulk-power-system-improvements-during-winter-2026-arctic-cold-period)).

The diversity-first case: [[Michael Goggin]] of Grid Strategies says gas was the majority of generator outages in recent winter events, followed by coal, and that wind and solar supplied 20-27% in [[Southwest Power Pool|SPP]] and about 23% in MISO at Fern peaks ([Goggin testimony](https://d1dth6e84htgma.cloudfront.net/03_17_2026_ENG_Testimony_Goggin_9c06568654.pdf)). NERC's own 2025 data show coal at 14.1% [[Forced Outage Rate|WEFOR]] and simple-cycle gas at 22.8%. The [[US Court of Appeals for the D.C. Circuit|D.C. Circuit]] says long-term adequacy risk does not justify 202(c), and Campbell's costs ran at nearly twice its market revenue through Sept. 30 ([opinion](https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159-2192454.pdf); [CMS 10-Q](https://www.sec.gov/Archives/edgar/data/811156/000081115626000032/cms-20260930.htm)).

Where the evidence points: selective statistics abound. Coal's 31% rise and coal's 14.1% WEFOR are both true. One describes energy when called and the other availability over a year. Robb and Goggin are both interested parties, so check their numbers against NERC's [[Generating Availability Data System|GADS]] tables.

### Are PJM's scarcity prices a true signal?

The monitor's case: penalty factors drove 45.3% of the H1 [[Locational Marginal Pricing|LMP]] rise. PJM "has pursued a range of arbitrary mechanisms for raising prices," and [[Scarcity Pricing|shortage pricing]] is "a continued massive wealth transfer" ([Monitoring Analytics Q2 2026, §1](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)). It says penalty factors "are applied incorrectly about 94 percent of the time," and that PJM routinely sets control limits at 95 percent of actual line ratings ([Monitoring Analytics Q2 2026, §3](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf); [Reuters via Kitco, Aug. 21, 2026](https://www.kitco.com/news/off-the-wire/2026-08-21/largest-us-grids-transmission-constraint-costs-surge-6-billion-2026)).

PJM's case: "The ([[Independent Market Monitor|market monitor]]) is wrong in saying PJM reduces transmission line ratings," and PJM says it cannot replicate the cost impacts (same Reuters report). [[PJM Western Hub|PJM West]] forwards for 2028 trade above $75/MWh, up from about $55 in January ([CBRE, Oct. 1, 2026](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review)), so buyers are paying for tightness years out.

Around that fight sit market design worries. Aurora's [[Julia Hoos]] warns of an "intervention doom loop," and [[Jefferies]] expects reforms that lower capacity prices ([Utility Dive, July 15, 2026](https://www.utilitydive.com/news/pjm-capacity-auction-price-cap-reserve-shortfall/825282/)). [[Constellation Energy|Constellation]], [[Vistra]], AlphaGen and Earthrise proposed a backstop at 100% of the requirement, $420/MW-day and 15-year terms ([POWER](https://www.powermag.com/pjms-2028-2029-capacity-auction-falls-short-of-reliability-standard-for-second-straight-year/)).

Where the evidence points: this is the most investable dispute here, because nearly half of the H1 LMP rise is in play if constraint practice changes. No independent adjudication was found, and the monitor's method was not rebuilt here, so neither side's number is settled.

### Can data centers really flex?

The case for: FERC's orders cover services for flexible large loads ([Orrick](https://www.orrick.com/en/Insights/2026/07/FERC-Show-Cause-Orders-Signal-Broad-Reform-to-Large-Load-Interconnection-Policies)). SPP has a non-firm product. [[Google]] raised a 100 MW PJM [[Virtual Power Plant|virtual power plant]] plan tenfold ([Canary Media, Oct. 22, 2026](https://www.canarymedia.com/articles/virtual-power-plants/google-plans-big-virtual-power-plant-in-energy-strapped-pjm-grid)).

The case against: Ember estimates only about 3% of global data center capacity can shift load by 2030, and that US shifting cuts peak by 0.1-0.6%. [[Behind-the-Meter Generation|Onsite generation]] offers more: 2.7 GW against 0.55 GW from shifting at two Texas sites ([Latitude Media, Oct. 29, 2026](https://www.latitudemedia.com/news/report-only-3-of-data-centers-will-shift-power-demand-by-2030/)). [[US Department of Energy|DOE]]'s backup-generation authority exists, and PJM has not used it. FERC's Oct. 9 rejection of PJM's curtailment-linked service shows the legal limit on an [[Regional Transmission Organization|RTO]] deciding which retail load gets cut ([197 FERC ¶ 61,019](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9207/20261009-er26-3515-000.pdf)).

Where the evidence points: "flexible" covers three different things, namely shifting compute, running backup or onsite generation, and accepting curtailment clauses. Ember's low number applies to the first only. The pro-flexibility case lacks a strong number here, because [[Duke Energy|Duke]]'s "Rethinking [[Load Growth]]" could not be retrieved.

### Do batteries replace firm capacity?

The case for: batteries covered CAISO's early-evening peak and kept prices low ([CBRE, Oct. 1, 2026](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review)), and they smooth ramps, which reduces wear on older generators ([NERC SOR 2026 Overview](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf)).

The case against: gas sets the price once batteries run down ([CBRE](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review)), and NERC says they are no complete answer to major winter storms.

Where the evidence points: duration decides it. The record supports batteries on daily peaks and does not support them on multi-day winter events.

### Is interregional transmission a substitute for capacity?

The case for: Goggin cites 137 GW of avoided capacity need, worth more than $175 billion, from diversity in peaks and outages ([Goggin testimony](https://d1dth6e84htgma.cloudfront.net/03_17_2026_ENG_Testimony_Goggin_9c06568654.pdf)).

The case against: NERC says peak-weather conditions can limit regional energy sharing ([Robb testimony](https://d1dth6e84htgma.cloudfront.net/03_17_2026_ENG_Testimony_Robb_90d31af898.pdf)), and in fall 2026 exports to hot neighbors added to PJM's own stress ([PJM, Oct. 12, 2026](https://insidelines.pjm.com/pjm-reviews-september-hot-weather-operations/)), and on Oct. 13-14 it recalled non-firm sales to them ([PJM, Oct. 2026](https://insidelines.pjm.com/operations-update-extends-maximum-generation-alert-calls-on-demand-response/)).

Where the evidence points: the value is real when weather differs between regions and shrinks when heat or cold is shared. Goggin's figure is advocacy modeling that was not independently checked here.

## What Practitioners Watch

### Indicators, in rough order of signal value for the next 12 months

| Indicator | Latest reading | Why it matters |
|---|---|---|
| [[PJM Interconnection\|PJM]] planned plus forced outages against load in shoulder months | More than 61,000 MW out, 34% of fleet unavailable, Oct. 2026 ([PJM](https://insidelines.pjm.com/providing-reliable-electricity-in-a-new-reality/)) | Shoulder maintenance has become a reliability constraint. If outages keep getting recalled, forced outage rates could worsen, though that link is inference |
| Shortage intervals and days above $1,000/MWh | 93 intervals in September ([PJM](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mc/2026/20261028/20261028-item-05a---1-pjm-market-operations-report---presentation.pdf)); 32 days through late September ([CBRE](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review)) | Early scarcity [[Signal Energy\|signal]] |
| Size of large-load trips against design contingencies | 3,900 MW on July 22, 2026, against the East's 3,875 MW [[Resource Loss Protection Criteria\|design loss]] ([NERC FRAA 2025](https://www.nerc.com/globalassets/who-we-are/legal--regulatory/filings--orders/nerc-filings-to-ferc/2025/2025_fraa_report_clean.pdf)) | Trips have reached the size of the [[Interconnection\|interconnection]]'s design resource loss, though a load trip pushes frequency the other way and voltage was the reported issue |
| Gas against the $3.26/[[Million British Thermal Units\|MMBtu]] coal parity point | $3.94 power-sector gas for 2026, $3.34 for 2027 ([EIA STEO](https://www.eia.gov/outlooks/steo/archives/oct26.pdf)) | Drives [[Coal-Gas Switching\|coal-gas switching]] and coal stock draw. [[Coal Stockpile\|Coal stocks]] were about 100 [[Short Ton\|million short tons]] at end-September against 105 a year earlier |
| December auction outputs | 2028/29: cap, 6,831 MW short, $554.72 uncapped ([PJM](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)) | A fourth cap would be no surprise. The shortfall, new-build MW and uncapped simulation are what carry information |
| Actual against planned MW in [[Monthly Electric Generator Inventory\|EIA-860M]] | 8.3 GW of batteries added in H1, 14 GW planned for H2 ([EIA](https://www.eia.gov/todayinenergy/detail.php?id=67925)) | Plans routinely slip |
| [[Electric Reliability Council of Texas\|ERCOT]]'s post-audit queue | 474.7 GW requested ([POWER](https://powermag.com/abbott-orders-full-audit-of-texas-data-center-interconnection-queue-threatens-to-deny-grid-access/)), 44 GW holding conditional capacity ([CBRE](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review)) | The audited number matters more than the headline |
| [[Federal Energy Regulatory Commission\|FERC]] handling of the penalty-factor dispute | Open | Direct effect on PJM [[Price Formation\|price formation]] |
| [[Forced Outage Rate\|WEFOR]] | 9.2% in 2025 ([NERC](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf)) | Three months of 2025 were comparable to Uri and [[Winter Storm Elliott\|Elliott]] months |
| Forward curves | [[PJM Western Hub\|PJM West]] 2028 above $75/MWh. [[ERCOT North Hub\|ERCOT North]] summer on-peak [[Calendar Strip\|Cal-27]] and Cal-28 fell about $25/MWh in six weeks ([CBRE](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review)) | The market's view of the regional split |

### Recurring data

- [[Energy Information Administration|EIA]]: [[Short-Term Energy Outlook|STEO]] (monthly), [[Electric Power Monthly]], the EIA-860M generator inventory and the [[Hourly and Daily Balancing Authority Operations Report|EIA-930]] Hourly [[Hourly Electric Grid Monitor|Grid Monitor]] ([EIA](https://www.eia.gov/todayinenergy/detail.php?id=68305)).
- PJM Members Committee monthly deck: [[Locational Marginal Pricing|LMP]], shortage intervals, [[Uplift|uplift]], [[Revenue Adequacy|FTR funding]] and most congested facilities. Ten facilities made up 87% of September 2026 [[Transmission Congestion|congestion]] ([PJM, Oct. 28, 2026](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mc/2026/20261028/20261028-item-05a---1-pjm-market-operations-report---presentation.pdf)).
- PJM Inside Lines: alerts and weather reviews ([PJM](https://insidelines.pjm.com/pjm-reviews-september-hot-weather-operations/)).
- [[Monitoring Analytics]] quarterly reports. Q2 posted Aug. 13, 2026, so Q3 is likely around mid-November ([Monitoring Analytics](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026.shtml)).
- ERCOT's Monthly Outlook for [[Resource Adequacy]] ([NERC SRA 2026](https://www.nerc.com/globalassets/our-work/assessments/nerc_sra_2026.pdf)) and [[California Independent System Operator|CAISO]]'s Western Energy Markets Observations, first issued June 1, 2026 ([RE Global, secondary](https://reglobal.org/new-us-western-grid-edam-markets-redefining-wholesale-power-across-the-west/)).
- [[North American Electric Reliability Corporation|NERC]]: Summer Reliability Assessment in May, State of Reliability in June, Winter Reliability Assessment around November, LTRA around year-end. Release timing is inferred from prior years.

### Calendar

| Date | Event | Source |
|---|---|---|
| Nov. 9, 2026 | PJM [[Fixed Resource Requirement\|FRR]] capacity plan, DR sell offer plan and final [[Distributed Energy Resource\|DER]] plan deadlines. Senate vote on [[Bipartisan American Affordability and Jobs Act\|BAAJA]], as scheduled | [PJM schedule](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.pdf); [Latitude Media](https://www.latitudemedia.com/news/are-data-centers-ready-to-pay-double-to-unclog-the-grid/) |
| Nov. 10, 2026 | Next EIA STEO | [EIA](https://www.eia.gov/outlooks/steo/) |
| Nov. 14, 2026 | Campbell's order expires, the first renewal since its first order was vacated | [DOE](https://www.energy.gov/articles/energy-secretary-keeps-coal-fired-generation-operational-midwest) |
| Nov. 16, 2026 | PJM show-cause response, or a [[Federal Power Act Section 205\|Section 205]] filing in its place. Answers due Dec. 16 | [196 FERC ¶ 61,214](https://www.pjm.com/-/media/DotCom/documents/ferc/orders/2026/20260921-el26-67-001.pdf) |
| November 2026 | PJM's planned [[Ride-Through\|ride-through]] filing | [PJM](https://insidelines.pjm.com/reliability-standards-to-manage-large-load-disconnection-events-proposed-by-pjm/) |
| About mid-November 2026 | NERC Winter Reliability Assessment, not yet posted on Nov. 1. Last year's was dated November 2025 | [NERC WRA 2025-26](https://www.nerc.com/globalassets/our-work/assessments/nerc_wra_2025.pdf) |
| Nov. 24, 2026 | Electric Power Monthly | [EIA](https://www.eia.gov/electricity/monthly/) |
| Dec. 1, 2026 | New [[NERC Standard BAL-003-2\|BAL-003]] operating year | [NERC](https://www.nerc.com/globalassets/who-we-are/standing-committees/rstc/rs/ba-fro-allocations-for-oy2026.pdf) |
| Dec. 3, 2026 | BAAJA approved as Public Law 119-155 | [National Archives](https://www.archives.gov/federal-register/laws/current.html) |
| Dec. 5, 2026 | One year of [[Real-Time Co-Optimization\|RTC+B]] | [Yes Energy](https://www.yesenergy.com/blog/6-months-in-review-ercot-rtcb) |
| Dec. 9-15, 2026 | PJM 2029/30 auction window, results Dec. 22 | [PJM schedule](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.pdf) |
| By Dec. 31, 2026 | NERC [[Computational Load\|computational load]] filing at FERC | [POWER](https://www.powermag.com/ferc-orders-mandatory-nerc-reliability-standards-for-data-center-and-other-computational-loads/) |
| Year-end 2026 | Texas pause reportedly expires | [CBRE](https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review) |
| About Dec. 2026 to Jan. 2027 | NERC LTRA. The 2025 edition arrived Jan. 29, 2026 | [POWER](https://www.powermag.com/nerc-warns-long-term-grid-reliability-risks-mounting-from-surging-demand-lagging-resources) |
| Feb. 24 to Mar. 2, 2027 | PJM 2027/28 [[Incremental Auction\|third incremental auction]], results Mar. 9 | [PJM schedule](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.pdf) |
| Feb. 28, 2027 | Suspended backstop tariff takes effect, subject to refund | [196 FERC ¶ 61,245](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf) |
| Mar. 1 to May 10, 2027 | Backstop opens Mar. 1, bids close Mar. 28, target set Apr. 28, results May 10. All depend on FERC acting on the amended filing of Nov. 9 (ER27-454), which PJM asks for by Jan. 29, 2027 | [PJM, Oct. 29, 2026](https://insidelines.pjm.com/pjm-files-amended-reliability-backstop-proposal/); [PJM answer, pp. 1-2](https://www.pjm.com/-/media/DotCom/documents/ferc/filings/2026/20261222-er27-454-000.pdf) |
| Mar. 3, 2027 | FERC's revised transmission pricing policy and proposed rule for data centers due | [Enrolled text, § 2107(a)(3)](https://www.govinfo.gov/content/pkg/BILLS-119hr2347enr/html/BILLS-119hr2347enr.htm) |
| May 12-18, 2027 | PJM 2030/31 auction, results May 25 | [PJM schedule](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.pdf) |

The list is PJM-heavy because [[Midcontinent Independent System Operator|MISO]], [[Southwest Power Pool|SPP]], NYISO, [[ISO New England|ISO-NE]], CAISO and FERC open-meeting calendars were not retrieved. PJM's schedule is a live workbook and can move.

## Common Misconceptions

| Claim | What is true |
|---|---|
| [[Inertia]] stops frequency falling | It only slows the fall. Primary response does the arresting ([NREL, 2020](https://docs.nlr.gov/docs/fy20osti/73856.pdf)) |
| Grid-forming means inertia | Inverters have no rotating mass. A 2024 [[Public Utility Commission of Texas\|PUCT]] filing, seen only in a search snippet (unverified), says grid-forming inverters do not provide inertia but add stability ([PUCT filing](https://interchange.puc.texas.gov/Documents/55845_46_1458008.PDF)) |
| Blackout risk means low inertia | Iberia's final report centers on oscillations, voltage and reactive control gaps, and generator disconnections ([ENTSO-E, Mar. 2026](https://www.entsoe.eu/publications/blackout/28-april-2025-iberian-blackout/)) |
| Losing load is safe | Sudden load loss raises frequency and voltage ([NERC incident review](https://www.nerc.com/globalassets/our-work/reports/event-reports/incident_review_large_load_loss.pdf)) |
| Inertia and [[Planning Reserve Margin\|reserve margin]] are the same problem | They are not directly correlated. [[Computational Load\|Data center load]] drops typically push frequency up, which is easier to manage than the falls that risk load shedding ([NHA summary, July 2026](https://hydro.org/wp-content/uploads/2026/07/July-2026-Markets-Design-Committee-Meeting-Summary.pdf)) |
| Planning reserve margin and [[Operating Reserve\|operating reserves]] are the same | [[PJM Interconnection\|PJM]]'s 20% target is a years-ahead adequacy target ([PJM BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)). Operating reserves are real-time MW tied to the [[Most Severe Single Contingency\|largest contingency]] ([PJM Manual 13](https://www.pjm.com/-/media/DotCom/documents/manuals/m13.pdf)) |
| PJM's [[Primary Reserve\|primary reserve]] is [[Primary Frequency Response\|primary frequency response]] | It is a 10-minute reserve product ([Monitoring Analytics Q2 2026, §10](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec10.pdf)) |
| Electricity follows contracts | Flows split by [[Impedance\|impedance]], so a cheap generator can be limited by a line it never contracted with (Example 4) |
| A capacity shortfall means blackouts | PJM says it "does not necessarily mean" it cannot serve load, but that it would run with slimmer reserves and more risk ([PJM BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)) |
| Auction price times MW is the customer bill | PJM says the $16.4 billion "does not equate to a total cost to load," because self-supply and bilateral hedges are not exposed ([PJM BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)) |
| Cleared capacity growth means new plants | PJM's 3,733 MW increase came mainly from higher accreditation factors and less unoffered capacity, with only 524.7 MW new or uprated ([PJM BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)) |
| [[Installed Capacity Rating\|Nameplate]] shows up at peak | 30.5 GW of new solar nameplate contributed 16.4 GW at peak ([NERC SRA 2026](https://www.nerc.com/globalassets/our-work/assessments/nerc_sra_2026.pdf)) |
| High [[Locational Marginal Pricing\|LMPs]] mean expensive fuel or tight supply | A $2,000/MWh [[Transmission Constraint Penalty Factor\|penalty factor]] can set a constraint's value when dispatch cannot control it ([PJM Manual 11, §2.17](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf)) |
| A record peak is one number | PJM's July 2 peak is 162.6 GW at [[Energy Information Administration\|EIA]] and about 168,000 MW at PJM once [[Demand Response\|demand response]] is added back ([PJM, July 10, 2026](https://insidelines.pjm.com/pjm-serves-load-through-record-breaking-july-heat/)). EIA's series also misses older records such as NYISO's 34.0 GW, [[Midcontinent Independent System Operator\|MISO]]'s 127.1 GW ([EIA](https://www.eia.gov/todayinenergy/detail.php?id=68305)) and [[ISO New England\|ISO-NE]]'s 28,130 MW ([ISO-NE](https://www.iso-ne.com/about/key-stats/)) |
| [[North American Electric Reliability Corporation\|NERC]] alerts are mandatory | A [[NERC Level 3 Alert\|Level 3 alert]] requires acknowledgement and reporting but "does not create a mandatory obligation to take the Essential Actions" ([NERC alert](https://www.nerc.com/globalassets/programs/bpsa/alerts/level-3-computational-load-alert.pdf)) |
| [[Federal Energy Regulatory Commission\|FERC]] set a national large-load rule | It issued six tailored [[Large Load Show-Cause Orders\|show-cause orders]] that change no tariff yet ([Foley](https://www.foley.com/insights/publications/2026/06/ferc-issues-six-tailored-show-cause-orders-to-accelerate-large-load-interconnection/)) |
| NERC's [[Data Center\|data center]] standards solved [[Ride-Through\|ride-through]] | They require modeling data on ride-through and leave minimum performance requirements unset ([POWER](https://www.powermag.com/nerc-reliability-standards-for-data-centers-and-crypto-loads-pass-final-ballot-advance-to-board-review/)) |
| The [[US Court of Appeals for the D.C. Circuit\|D.C. Circuit]] ended the coal orders | It vacated one expired order, and later orders remain in force ([opinion](https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159-2192454.pdf); [CMS 10-Q](https://www.sec.gov/Archives/edgar/data/811156/000081115626000032/cms-20260930.htm)) |
| Spring and fall are safe | PJM ran emergency procedures in October with 61 GW out, at temperatures it called "unseasonably warm, but not extreme" ([PJM, Oct. 15, 2026](https://insidelines.pjm.com/providing-reliable-electricity-in-a-new-reality/)) |
| [[Peak Demand\|Peak load]] is the hard hour | PJM's stress concentrates at the [[Net Load\|net-load peak]] after sunset ([PJM, Oct. 12, 2026](https://insidelines.pjm.com/pjm-reviews-september-hot-weather-operations/)) |
| Peak MW equals energy use | Peak load is a snapshot of maximum load, while sales are energy over time ([EIA](https://www.eia.gov/todayinenergy/detail.php?id=67664)) |
| Wholesale price is the retail price | Retail adds transmission, distribution and capacity costs ([EIA STEO, Oct. 6, 2026](https://www.eia.gov/outlooks/steo/archives/oct26.pdf)) |
| [[Electric Reliability Council of Texas\|ERCOT]] still prices scarcity through [[Operating Reserve Demand Curve\|ORDC]] | ORDC retired Dec. 5, 2025, replaced by [[Ancillary Service]] Demand Curves ([Yes Energy](https://www.yesenergy.com/blog/6-months-in-review-ercot-rtcb)) |

## Go Deeper

- [Denholm et al., *Inertia and the Power Grid: A Guide Without the Spin* (NREL, 2020)](https://docs.nlr.gov/docs/fy20osti/73856.pdf). The clearest account of the frequency ladder. Its forward-looking statements are from 2020.
- [PJM Manual 11, rev. 138](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf), §2.2, §2.9, §2.17 and §4.3. The operating rules behind [[Locational Marginal Pricing|LMP]], [[Scarcity Pricing|shortage pricing]], penalty factors and reserves.
- [PJM Manual 12, rev. 58](https://www.pjm.com/-/media/DotCom/documents/manuals/m12.pdf) and [PJM Manual 03, rev. 72](https://www.pjm.com/-/media/DotCom/documents/manuals/m03.pdf). [[Area Control Error|ACE]], [[Frequency Regulation|regulation]], ratings and [[N-1 Criterion|N-1]] as dispatchers practice them.
- [NERC 2026 State of Reliability Technical Assessment](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_technical_assessment.pdf), ch. 4. The measured record on frequency, [[Underfrequency Load Shedding|UFLS]] margin and IROLs.
- [Monitoring Analytics, Q2 2026 State of the Market, §1](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf). The best single ledger of who paid what, written by a party in the fight.
- [ENTSO-E, final report on the Apr. 28, 2025 Iberian blackout](https://www.entsoe.eu/publications/blackout/28-april-2025-iberian-blackout/). A case study in voltage and cascading disconnection.
- [Schweppe et al., *Spot Pricing of Electricity* (1988)](https://doi.org/10.1007/978-1-4613-1683-1). The origin of nodal spot pricing.
- [Hogan, "Contract Networks for Electric Power Transmission" (1992)](https://doi.org/10.1007/BF00133621). Why [[Loop Flow|loop flow]] breaks contract paths, and how financial rights replace them.
- [Stoft, *Power System Economics* (2002)](https://doi.org/10.1109/9780470545584). The standard text on market design.
- [Milano et al., "Foundations and Challenges of Low-Inertia Systems" (2018)](https://doi.org/10.23919/PSCC.2018.8450880). The engineering survey behind the [[Inertia|inertia]] debate.

## Sources

Items marked "lead only" were read only up to a paywall. Items marked "snippet" were seen only in search-result text. [[Federal Energy Regulatory Commission|FERC]] orders are cited from copies hosted by [[PJM Interconnection|PJM]] because ferc.gov returned 403.

1. [[North American Electric Reliability Corporation|NERC]], *2026 State of Reliability: Overview*, June 24, 2026. https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf
2. NERC, *2026 State of Reliability: Technical Assessment*, 2026. https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_technical_assessment.pdf
3. NERC, *2025 Long-Term Reliability Assessment*, published Jan. 29, 2026. https://www.nerc.com/globalassets/our-work/assessments/nerc_ltra_2025.pdf
4. NERC, *2026 Summer Reliability Assessment*, May 2026. https://www.nerc.com/globalassets/our-work/assessments/nerc_sra_2026.pdf
5. NERC, *2025-26 Winter Reliability Assessment*, Nov. 2025. https://www.nerc.com/globalassets/our-work/assessments/nerc_wra_2025.pdf
6. NERC, *BA [[Interconnection Frequency Response Obligation|Frequency Response Obligation]] allocations for Operating Year 2026*, corrected Nov. 14, 2025. https://www.nerc.com/globalassets/who-we-are/standing-committees/rstc/rs/ba-fro-allocations-for-oy2026.pdf
7. NERC, [[Mandatory Reliability Standard|Reliability Standard]] [[NERC Standard BAL-001-2|BAL-001-2]]. https://www.nerc.com/globalassets/standards/reliability-standards/bal/bal-001-2.pdf
8. NERC, Reliability Standard [[NERC Standard BAL-002-3|BAL-002-3]]. https://www.nerc.com/globalassets/standards/reliability-standards/bal/bal-002-3.pdf
9. NERC, Reliability Standard [[NERC Standard BAL-003-2|BAL-003-2]]. https://www.nerc.com/globalassets/standards/reliability-standards/bal/bal-003-2.pdf
10. NERC, Reliability Standard [[NERC Standard PRC-006-5|PRC-006-5]]. https://www.nerc.com/globalassets/standards/reliability-standards/prc/prc-006-5.pdf
11. NERC, Reliability Standard [[NERC Standard PRC-029-1|PRC-029-1]]. https://www.nerc.com/globalassets/standards/reliability-standards/prc/prc-029-1.pdf
12. NERC, Reliability Standard [[NERC Standard TPL-001-5.1|TPL-001-5.1]]. https://www.nerc.com/globalassets/standards/reliability-standards/tpl/tpl-001-5.1.pdf
13. NERC, Metric M-4.1, *[[Inertia]] and [[Rate of Change of Frequency]]*. https://nerc.com/comm/PC/Performance%20Analysis%20Subcommittee%20PAS%202013/M-4.1_Inertia_and_Rate-of-Change-of-Frequency.pdf
14. NERC, incident review of the July 10, 2024 [[Large Load|large load]] loss, Jan. 8, 2025. https://www.nerc.com/globalassets/our-work/reports/event-reports/incident_review_large_load_loss.pdf
15. NERC, Level 3 Essential Actions alert on computational loads, May 4, 2026. https://www.nerc.com/globalassets/programs/bpsa/alerts/level-3-computational-load-alert.pdf
16. PJM, Manual 03, *Transmission Operations*, rev. 72. https://www.pjm.com/-/media/DotCom/documents/manuals/m03.pdf
17. PJM, Manual 11, *Energy & [[Ancillary Service|Ancillary Services]] Market Operations*, rev. 138, effective Dec. 1, 2026. https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf
18. PJM, Manual 12, *Balancing Operations*, rev. 58, effective Dec. 1, 2026. https://www.pjm.com/-/media/DotCom/documents/manuals/m12.pdf
19. PJM, Manual 13, *Emergency Operations*, rev. 98, effective June 24, 2026. https://www.pjm.com/-/media/DotCom/documents/manuals/m13.pdf
20. PJM, *2028/2029 [[Base Residual Auction]] Report*, July 14, 2026. https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf
21. PJM, *2029/2030 [[Reliability Pricing Model|RPM]] Base Residual Auction Planning Period Parameters*, 2026. https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction-report.pdf
22. PJM, RPM auction schedule, live workbook, read Nov. 1, 2026. https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.pdf
23. PJM, Market Operations Report to the Members Committee, Oct. 28, 2026. https://www.pjm.com/-/media/DotCom/committees-groups/committees/mc/2026/20261028/20261028-item-05a---1-pjm-market-operations-report---presentation.pdf
24. PJM Inside Lines, "Providing Reliable Electricity in a New Reality," Oct. 15, 2026. https://insidelines.pjm.com/providing-reliable-electricity-in-a-new-reality/
25. PJM Inside Lines, on large load challenges at the FERC technical conference, Oct. 22, 2026. https://insidelines.pjm.com/pjm-ferc-focus-on-large-load-challenges-at-tech-conference/
26. PJM Inside Lines, "PJM Files Amended Reliability Backstop Proposal," Oct. 29, 2026. https://insidelines.pjm.com/pjm-files-amended-reliability-backstop-proposal/
27. PJM Inside Lines, review of September hot weather operations, Oct. 12, 2026. https://insidelines.pjm.com/pjm-reviews-september-hot-weather-operations/
28. PJM Inside Lines, first [[Expedited Interconnection Track]] projects, Oct. 8, 2026. https://insidelines.pjm.com/pjm-accepts-first-expedited-interconnection-track-projects/
29. PJM Inside Lines, operations update on [[Maximum Generation Emergency Alert|Maximum Generation Alert]] and [[Demand Response|demand response]], Oct. 2026. https://insidelines.pjm.com/operations-update-extends-maximum-generation-alert-calls-on-demand-response/
30. PJM Inside Lines, "PJM Proposes Reliability Standards to Manage Large Load Disconnection Events," 2026. https://insidelines.pjm.com/reliability-standards-to-manage-large-load-disconnection-events-proposed-by-pjm/
31. PJM Inside Lines, "PJM Serves Load Through Record-Breaking July Heat," July 10, 2026. https://insidelines.pjm.com/pjm-serves-load-through-record-breaking-july-heat/
32. [[Monitoring Analytics]], *Q2 2026 State of the Market Report for PJM*, Section 1, Aug. 2026. https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf
33. Monitoring Analytics, *Q2 2026 State of the Market Report for PJM*, Section 7. https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec7.pdf
34. Monitoring Analytics, *Q2 2026 State of the Market Report for PJM*, Section 10. https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec10.pdf
35. Monitoring Analytics, 2026 State of the Market reports index. https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026.shtml
36. PJM market monitor, [[Winter Storm Fern]] analysis, Market Implementation Committee, Apr. 8, 2026. https://www.pjm.com/-/media/DotCom/committees-groups/committees/mic/2026/20260408/20260408-item-09---winter-storm-fern-analysis---imm.pdf
37. [[Potomac Economics]], *2025 State of the Market Report for the [[Electric Reliability Council of Texas|ERCOT]] Electricity Markets*, 2026. https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf
38. [[Southwest Power Pool|SPP]] [[Independent Market Monitor|Market Monitoring Unit]], *2025 Annual State of the Market Report*, 2026. https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf
39. FERC, 196 FERC ¶ 61,214, Docket [[Large Load Show-Cause Orders|EL26-67]]-001, Sept. 21, 2026. https://www.pjm.com/-/media/DotCom/documents/ferc/orders/2026/20260921-el26-67-001.pdf
40. FERC, [[Reliability Backstop Procurement|196 FERC ¶ 61,245]], Docket ER26-3380-000, Sept. 29, 2026. https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf
41. FERC, [[Interim Resource Adequacy Service|197 FERC ¶ 61,019]], Docket ER26-3515-000, Oct. 9, 2026. https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9207/20261009-er26-3515-000.pdf
42. [[US Court of Appeals for the D.C. Circuit]], *[[Michigan v. Department of Energy|Michigan v. DOE]]*, No. 25-1159, Sept. 11, 2026. https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159-2192454.pdf
43. [[US Department of Energy|DOE]], emergency order press release for the Midwest (Campbell), Aug. 14, 2026. https://www.energy.gov/articles/energy-secretary-keeps-coal-fired-generation-operational-midwest
44. [[Natural Resources Defense Council|NRDC]] et al., motion to intervene and request for rehearing, hosted by DOE, 2026. https://www.energy.gov/documents/motion-intervene-and-request-rehearing-natural-resources-defense-council-citizens-5
45. [[Consumers Energy|CMS Energy]], Form 10-Q for the quarter ended Sept. 30, 2026. https://www.sec.gov/Archives/edgar/data/811156/000081115626000032/cms-20260930.htm
46. [[Energy Information Administration|EIA]], *[[Short-Term Energy Outlook]]*, Oct. 6, 2026. https://www.eia.gov/outlooks/steo/archives/oct26.pdf
47. EIA, *Short-Term Energy Outlook* page. https://www.eia.gov/outlooks/steo/
48. EIA, *[[Electric Power Monthly]]*. https://www.eia.gov/electricity/monthly/
49. EIA, *Electric Power Annual*, Table 8.2, average tested heat rates. https://www.eia.gov/electricity/annual/html/epa_08_02.html
50. EIA, Today in Energy on balancing authorities, 2016. https://www.eia.gov/todayinenergy/detail.php?id=27152
51. EIA, Today in Energy on Winter Storm Fern and coal generation, 2026. https://www.eia.gov/todayinenergy/detail.php?id=67084
52. EIA, Today in Energy on gas and electricity prices, 2026. https://www.eia.gov/todayinenergy/detail.php?id=67106
53. EIA, Today in Energy on 2026 planned capacity additions, 2026. https://www.eia.gov/todayinenergy/detail.php?id=67205
54. EIA, Today in Energy on [[Load Growth|demand growth]], 2026. https://www.eia.gov/todayinenergy/detail.php?id=67344
55. EIA, Today in Energy on [[Peak Demand|peak load]] and sales, 2026. https://www.eia.gov/todayinenergy/detail.php?id=67664
56. EIA, Today in Energy on spark and [[Dark Spread|dark spreads]] in [[Midcontinent Independent System Operator|MISO]], 2026. https://www.eia.gov/todayinenergy/detail.php?id=67705
57. EIA, Today in Energy on [[California Independent System Operator|CAISO]] solar and gas, June 2026. https://www.eia.gov/todayinenergy/detail.php?id=67784
58. EIA, Today in Energy on load shape and [[Behind-the-Meter Solar|small-scale solar]], 2026. https://www.eia.gov/todayinenergy/detail.php?id=67806
59. EIA, Today in Energy on ERCOT's July 22 peak, Aug. 2026. https://www.eia.gov/todayinenergy/detail.php?id=67906
60. EIA, Today in Energy on [[Battery Energy Storage System|battery storage]] capacity, Aug. 2026. https://www.eia.gov/todayinenergy/detail.php?id=67925
61. EIA, Today in Energy on ERCOT weekly load, Sept. 2026. https://www.eia.gov/todayinenergy/detail.php?id=68084
62. EIA, Today in Energy on summer 2026 peaks, Oct. 15, 2026. https://www.eia.gov/todayinenergy/detail.php?id=68305
63. Denholm, Mai, Kenyon, Kroposki and O'Malley, *Inertia and the Power Grid: A Guide Without the Spin*, [[National Laboratory of the Rockies|NREL]], May 2020. https://docs.nlr.gov/docs/fy20osti/73856.pdf
64. [[National Hydropower Association]], Markets Design Committee meeting summary, July 2026. https://hydro.org/wp-content/uploads/2026/07/July-2026-Markets-Design-Committee-Meeting-Summary.pdf
65. [[European Network of Transmission System Operators for Electricity|ENTSO-E]], final report on the Apr. 28, 2025 [[Iberian Blackout|Iberian blackout]], Mar. 2026. https://www.entsoe.eu/publications/blackout/28-april-2025-iberian-blackout/
66. MISO, *2026 Reliability Imperative Report*. https://cdn.misoenergy.org/2026%20Reliability%20Imperative%20Report744320.pdf
67. [[Plus Power]], comments on [[NOGRR272]], ERCOT, Sept. 16, 2025 (snippet). https://www.ercot.com/files/docs/2025/09/16/272NOGRR-29-Plus-Power-Comments-091625.pdf
68. [[Public Utility Commission of Texas|PUCT]], filing in Project 55845, 2024 (snippet). https://interchange.puc.texas.gov/Documents/55845_46_1458008.PDF
69. [[Edison Electric Institute]], *Industry Capital Expenditures*, updated 2026. https://www.eei.org/-/media/Project/EEI/Documents/Issues-and-Policy/Finance-And-Tax/EEI-Industry-Capital-Expenditures.pdf
70. [[Michael Goggin]], testimony to the House Energy and Commerce Subcommittee on Energy, Mar. 17, 2026. https://d1dth6e84htgma.cloudfront.net/03_17_2026_ENG_Testimony_Goggin_9c06568654.pdf
71. James B. Robb, testimony to the House Energy and Commerce Subcommittee on Energy, Mar. 17, 2026. https://d1dth6e84htgma.cloudfront.net/03_17_2026_ENG_Testimony_Robb_90d31af898.pdf
72. Foley & Lardner, FERC show-cause orders on [[Large Load Interconnection|large-load interconnection]], June 30, 2026. https://www.foley.com/insights/publications/2026/06/ferc-issues-six-tailored-show-cause-orders-to-accelerate-large-load-interconnection/
73. Orrick, "FERC Show Cause Orders [[Signal Energy|Signal]] Broad Reform to Large Load Interconnection Policies," July 2026. https://www.orrick.com/en/Insights/2026/07/FERC-Show-Cause-Orders-Signal-Broad-Reform-to-Large-Load-Interconnection-Policies
74. ArentFox Schiff, on the D.C. Circuit decision and DOE emergency authority, Sept. 16, 2026. https://www.afslaw.com/perspectives/energy-cleantech-counsel/dc-circuit-decision-emphasizes-limits-does-emergency-grid
75. POWER, "NERC Reliability Standards for Data Centers and Crypto Loads Pass Final Ballot, Advance to Board Review," Oct. 15, 2026. https://www.powermag.com/nerc-reliability-standards-for-data-centers-and-crypto-loads-pass-final-ballot-advance-to-board-review/
76. POWER, "FERC Orders Mandatory NERC Reliability Standards for [[Data Center]] and Other Computational Loads," July 2026. https://www.powermag.com/ferc-orders-mandatory-nerc-reliability-standards-for-data-center-and-other-computational-loads/
77. POWER, commentary, "3 GW Off PJM, Again: What NERC's 2024 Investigation Already Told Us," 2026. https://www.powermag.com/3-gw-off-pjm-again-what-nercs-2024-investigation-already-told-us/
78. POWER, on the PJM 2028/2029 [[Capacity Market|capacity auction]], July 2026. https://www.powermag.com/pjms-2028-2029-capacity-auction-falls-short-of-reliability-standard-for-second-straight-year/
79. POWER, on the Texas data center queue audit, Aug. 2026. https://powermag.com/abbott-orders-full-audit-of-texas-data-center-interconnection-queue-threatens-to-deny-grid-access/
80. POWER, on NERC's long-term assessment, 2026. https://www.powermag.com/nerc-warns-long-term-grid-reliability-risks-mounting-from-surging-demand-lagging-resources
81. POWER, running log of DOE [[Federal Power Act Section 202(c)|Section 202(c)]] orders, 2026. https://www.powermag.com/doe-has-issued-more-than-40-section-202c-emergency-orders-since-may-2025-heres-an-updated-log
82. Utility Dive, "Reliability standards for AI data centers, crypto miners move closer to adoption," updated Oct. 27, 2026. https://www.utilitydive.com/news/reliability-standards-ai-data-centers-crypto-miners-pass-final-nerc-ba/833094/
83. Utility Dive, on the [[Grid Strategies]] critique of NERC's long-term assessment, 2026. https://www.utilitydive.com/news/nerc-overstates-reliability-risks-in-long-term-assessment-grid-strategies/814292/
84. Utility Dive, on the PJM capacity auction, July 15, 2026. https://www.utilitydive.com/news/pjm-capacity-auction-price-cap-reserve-shortfall/825282/
85. [[RTO Insider]], "NERC Trustees Approve Large Loads Standards in Special Meeting," Oct. 26, 2026 (lead only). https://www.rtoinsider.com/149724-nerc-trustees-approve-large-loads-standards/
86. RTO Insider, "NERC Committee Approves Next Large Loads Project," Oct. 21, 2026 (lead only). https://www.rtoinsider.com/149147-nerc-standards-committee-approves-large-load-project/
87. RTO Insider, "[[Portland General Electric|PGE]] Says [[Extended Day-Ahead Market|EDAM]] Entry Brings 'Huge Expansion' of Opportunities," Oct. 1, 2026 (lead only). https://www.rtoinsider.com/147173-pge-edam-entry-smooth-huge-opportunities/
88. Reuters via Kitco, on PJM transmission constraint costs, Aug. 21, 2026. https://www.kitco.com/news/off-the-wire/2026-08-21/largest-us-grids-transmission-constraint-costs-surge-6-billion-2026
89. [[CBRE]], *Summer 2026 US Energy Market Review*, Oct. 1, 2026. https://www.cbre.com/insights/reports/summer-2026-us-energy-market-review
90. Latitude Media, "Are data centers ready to pay double to unclog the grid?", Oct. 29, 2026. https://www.latitudemedia.com/news/are-data-centers-ready-to-pay-double-to-unclog-the-grid/
91. Latitude Media, on Ember's [[Flexible Data Center|data center flexibility]] estimate, Oct. 29, 2026. https://www.latitudemedia.com/news/report-only-3-of-data-centers-will-shift-power-demand-by-2030/
92. Latitude Media, on NERC and data centers, 2026. https://www.latitudemedia.com/news/nerc-sounds-the-alarm-that-data-centers-risk-overtaxing-the-grid/
93. Canary Media, "[[Vistra]]'s Moss Landing grid battery is on fire yet again," Sept. 18, 2026. https://www.canarymedia.com/articles/batteries/vistra-moss-landing-on-fire-again
94. Canary Media, on [[Google]]'s PJM [[Virtual Power Plant|virtual power plant]], Oct. 22, 2026. https://www.canarymedia.com/articles/virtual-power-plants/google-plans-big-virtual-power-plant-in-energy-strapped-pjm-grid
95. T&D World, on the FERC-NERC review of winter 2026, Sept. 23, 2026. https://www.tdworld.com/reliability-and-resiliency/news/55407322/ferc-nerc-review-finds-bulk-power-system-improvements-during-winter-2026-arctic-cold-period
96. [[Yes Energy]], "6 Months in Review: ERCOT [[Real-Time Co-Optimization|RTC+B]] Insights and Trends," July 2026. https://www.yesenergy.com/blog/6-months-in-review-ercot-rtcb
97. [[Modo Energy]], on the [[EDAM Launch|EDAM launch]] and [[Markets+]], Apr. 2026. https://modoenergy.com/research/caiso-spp-extended-day-ahead-market-launch-edam-western-interconnection-markets-plus
98. Modo Energy, ERCOT battery buildout, Q3 2026. https://modoenergy.com/research/en/ercot-bess-buildout-q3-2026
99. Engie Resources, on ERCOT RTC+B, Dec. 2025. https://www.engieresources.com/?p=4413
100. Zero Emission Grid, ERCOT IBRWG summary, June 17, 2026. https://www.zeroemissiongrid.com/iso-rto/ercot-ibrwg-06-15/
101. RE Global, on EDAM's early operation, secondary source, 2026. https://reglobal.org/new-us-western-grid-edam-markets-redefining-wholesale-power-across-the-west/
102. Elektrik Piyasası Dengeleme ve Uzlaştırma Yönetmeliği (DUY), consolidated text. https://www.mevzuat.gov.tr/mevzuat?MevzuatNo=12985&MevzuatTur=7&MevzuatTertip=5
103. [[Energy Exchange Istanbul|EPİAŞ]], PTF determination method, 2025. https://www.epias.com.tr/wp-content/uploads/2025/03/Gun-Oncesi-Elektrik-Piyasasi-PTF-Belirleme-Yontemi.pdf
104. Resmî Gazete, [[Energy Market Regulatory Authority of Turkey|EPDK]] Decision 14030, Dec. 29, 2025. https://www.resmigazete.gov.tr/eskiler/2025/12/20251229-19.pdf
105. Yan Hizmetler Yönetmeliği, ancillary services [[Frequency Regulation|regulation]]. https://www.mevzuat.gov.tr/MevzuatMetin/yonetmelik/7.5.24112.pdf
106. Schweppe, Caramanis, Tabors and Bohn, *Spot Pricing of Electricity*, Springer, 1988. https://doi.org/10.1007/978-1-4613-1683-1
107. Hogan, "Contract networks for electric power transmission," *Journal of Regulatory Economics* 4(3), 211-242, 1992. https://doi.org/10.1007/BF00133621
108. [[Steven Stoft|Stoft]], *Power System Economics*, Wiley-IEEE Press, 2002. https://doi.org/10.1109/9780470545584
109. Milano, Dörfler, Hug, Hill and Verbič, "Foundations and Challenges of Low-Inertia Systems," Power Systems Computation Conference, 2018. https://doi.org/10.23919/PSCC.2018.8450880
110. NERC, *2025 Frequency Response Annual Analysis*, Aug. 2025. https://www.nerc.com/globalassets/who-we-are/legal--regulatory/filings--orders/nerc-filings-to-ferc/2025/2025_fraa_report_clean.pdf
111. NERC, *Incident Review: Load-Pocket Shoulder Season Challenges*, Mar. 4, 2026. https://www.nerc.com/globalassets/our-work/reports/event-reports/incident-review-load-pocket-shoulder-season-challenges.pdf
112. NERC, Reliability Standard [[NERC Standard PRC-029-2|PRC-029-2]], adopted Aug. 18, 2026. https://www.nerc.com/globalassets/standards/reliability-standards/prc/prc-029-2.pdf
113. NERC, Reliability Standard TPL-001-6, adopted Oct. 8, 2026. https://www.nerc.com/globalassets/standards/reliability-standards/tpl/tpl-001-6.pdf
114. PJM Inside Lines, "PJM Hot Weather Operations Update: July 3," July 2026. https://insidelines.pjm.com/pjm-hot-weather-operations-update-july-3/
115. PJM, Manual 18, *PJM Capacity Market*, rev. 63, effective Sept. 24, 2026. https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf
116. Monitoring Analytics, *Q2 2026 State of the Market Report for PJM*, Section 3. https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf
117. [[ISO New England]], Key Grid and Market Stats, read Nov. 1, 2026. https://www.iso-ne.com/about/key-stats/
118. Resmî Gazete No. 33405, regulation amending the DUY, Oct. 19, 2026. https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-2.pdf
119. Resmî Gazete No. 33405, EPDK Decisions 14907-14913, Oct. 19, 2026. https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-9.pdf
120. [[Bipartisan American Affordability and Jobs Act]] of 2026, Public Law 119-155, H.R. 2347, enrolled text. https://www.govinfo.gov/content/pkg/BILLS-119hr2347enr/html/BILLS-119hr2347enr.htm
121. National Archives, Office of the Federal Register, public laws of the current session, read Dec. 28, 2026. https://www.archives.gov/federal-register/laws/current.html
122. PJM, answer in ER27-454, Dec. 22, 2026. https://www.pjm.com/-/media/DotCom/documents/ferc/filings/2026/20261222-er27-454-000.pdf
