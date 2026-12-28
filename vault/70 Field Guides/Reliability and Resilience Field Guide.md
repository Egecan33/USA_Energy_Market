---
type: guide
title: Reliability and Resilience Field Guide
aliases: []
pillars: [reliability-resilience]
tags: [pillar/reliability-resilience]
status: draft
created: 2026-11-01
updated: 2026-11-01
as_of: 2026-11-01
sources: []
---

## The Short Version

- Reliability is four separate problems. Adequacy asks whether enough MW and MWh exist, and states mostly own it. [[Operating Reliability|Operating reliability]] asks whether the grid survives the next fault, and [[North American Electric Reliability Corporation|NERC]] and [[Federal Energy Regulatory Commission|FERC]] own it. Resilience asks whether it survives and recovers from a correlated shock, and no single body owns it. Distribution is where customers actually lose power, and state commissions own it. Most public arguments slide between these without saying so.
- Bulk supply explains little of what customers feel. US [[System Average Interruption Duration Index|SAIDI]] was 662.6 minutes in 2024 and 269.2 in 2025. Removing [[Loss of Supply|loss of supply]] leaves 646.1 and 246.8, so upstream problems were about 2.5% and 8.3% of minutes (my arithmetic on [EIA Table 11.1](https://www.eia.gov/electricity/annual/html/epa_11_01.html)). Even in Uri's year the share was about 15%.
- The failures that matter are correlated. Planning starts from independent failures, such as [[N-1 Criterion|N-1]] and random forced outages. [[Winter Storm Elliott|Elliott]] took 90.5 GW offline, 13% of Eastern capacity ([Utility Dive, 2023-09-22](https://www.utilitydive.com/news/winter-storm-elliott-ferc-nerc-report-power-plant-outages/694451/)). One 230 kV fault dropped about 1,500 MW of data centers in 2024 ([NERC incident review](https://www.nerc.com/globalassets/our-work/reports/event-reports/incident_review_large_load_loss.pdf)).
- Cold-weather performance did improve. January 2026 outages peaked near 49,700 MW in the [[Eastern Interconnection]] against 90,500 MW in Elliott, and 19,420 MW in [[Electric Reliability Council of Texas|ERCOT]] against 35,300 MW in Uri, with no manual [[Firm Load Shed|load shed]] and US demand peaking at 666 GW ([Utility Dive, 2026-09-11](https://www.utilitydive.com/news/unplanned-power-plant-outages-winter-weather-ferc-nerc/830141/)). NERC's CEO still called Fern a near miss, because the storm was not as cold as forecast and closures cut demand ([Robb testimony, 2026-03-17](https://d1dth6e84htgma.cloudfront.net/03_17_2026_ENG_Testimony_Robb_90d31af898.pdf)).
- Forced outages rose in 2025 without a big storm. [[Forced Outage Rate|WEFOR]] reached 9.2% from 7.6%, which NERC measures as 68,440 GWh more lost production ([SOR Technical, Table 4.5](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_technical_assessment.pdf)). That is 7.8 GW on average across the year, and coal was 58% of it (my arithmetic).
- Risk has moved into shoulder months and the hours after sunset. On Oct. 12-14, 2026 [[PJM Interconnection|PJM]] had more than 61,000 MW out and worked with 66% of its fleet, using emergency procedures in weather it called "unseasonably warm, but not extreme" ([PJM, 2026-10-15](https://insidelines.pjm.com/providing-reliable-electricity-in-a-new-reality/)).
- NERC's warnings are conditional. It says 13 of 23 areas face adequacy challenges, but a High label needs only 2.4 modeled hours a year or 20 ppm of unserved energy, on data frozen at July 2025 ([2025 LTRA, pp.5-6, 12-13](https://www.nerc.com/globalassets/our-work/assessments/nerc_ltra_2025.pdf)). The same report shows why one number misleads: [[Western Electricity Coordinating Council|WECC]]-Basin passes its [[Planning Reserve Margin|reserve margin]] in 2029 and still shows 310 lost-load hours.
- Inverters and data centers fail through software. PJM lost about 3,900 MW of load to backup on July 22, 2026 ([PJM prefiled statement](https://www.pjm.com/-/media/DotCom/documents/ferc/filings/2026/20261014-ad26-8-000.pdf)). NERC's board adopted [[Computational Load|computational load standards]] on Oct. 26, but they set no minimum [[Ride-Through|ride-through]], and the revised inverter rule [[NERC Standard PRC-029-2|PRC-029-2]] still awaits FERC ([POWER](https://www.powermag.com/nerc-reliability-standards-for-data-centers-and-crypto-loads-pass-final-ballot-advance-to-board-review/); [PRC-029-2](https://www.nerc.com/globalassets/standards/reliability-standards/prc/prc-029-2.pdf)).
- Voltage decides the last seconds. Iberia went from the first 355 MW trip to full AC separation in 24 seconds, and load shedding could not stop an [[Overvoltage Collapse|overvoltage collapse]] ([ENTSO-E, 2026-03-20](https://eepublicdownloads.blob.core.windows.net/public-cdn-container/clean-documents/Publications/2025/iberian-blackout/260318_Final%20report_press%20briefing%20PPT_Final.pdf)). Wyoming's November 2025 cascade began with voltage at about 0.30 [[Per-Unit Voltage|per unit]] ([SOR Technical, p.10](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_technical_assessment.pdf)).
- Federal emergency power met a limit and kept going. [[US Department of Energy|DOE]] used [[Federal Power Act Section 202(c)|Section 202(c)]] for 20 events from 2000 through June 2025, then more than 40 orders and extensions from May 2025 ([POWER](https://www.powermag.com/doe-has-issued-more-than-40-section-202c-emergency-orders-since-may-2025-heres-an-updated-log)). The [[US Court of Appeals for the D.C. Circuit|D.C. Circuit]] vacated the first [[J.H. Campbell Emergency Orders|Campbell order]] on Sept. 11, 2026 ([opinion](https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159-2192454.pdf)). DOE's later [[Stay-Open Order|stay-open orders]] do not cite the ruling, and Campbell's current order ends Nov. 14.
- Wildfire turns a physical ignition into a balance sheet event. [[Southern California Edison|SCE]] has recorded $12.9 billion of wildfire losses, and Eaton alone has 38,000 plaintiffs ([Edison 10-Q, Q3 2026](https://www.sec.gov/Archives/edgar/data/827052/000082705226000073/eix-20260930.htm); [Utility Dive, 2026-10-30](https://www.utilitydive.com/news/wildfire-reform-sce-edison-international-earnings/873322/)). When California's reform failed, [[Pacific Gas and Electric|PG&E]] fell 20%, Edison fell 23%, and PG&E then cut 2027 capex by $2 billion ([Utility Dive, 2026-09-01](https://www.utilitydive.com/news/wildfire-costs-california-legislature-solar/829295/); [Utility Dive, 2026-10-23](https://www.utilitydive.com/news/pge-needs-wildfire-policy-reform-to-manage-tail-risk-ceo-says/833845/)).
- A test for any reliability claim: which layer, which horizon, whose number, and what would fail at the same time?

## How It Actually Works

The guide assumes you have the grid basics from the [[Grid Fundamentals Field Guide]] and the [[Capacity Market|capacity construct]] from the [[Capacity Markets and Resource Adequacy Field Guide]]. I ran every calculation below in code. Page numbers are PDF page indices.

### Four problems, four owners

| Layer | Question | Horizon | Headline metric | Owner | Main tools |
|---|---|---|---|---|---|
| Adequacy | Enough MW and MWh? | Years | [[Planning Reserve Margin\|Reserve margin]], [[Loss of Load Hours\|LOLH]], [[Normalized Expected Unserved Energy\|NEUE]] | States, utilities, [[Regional Transmission Organization\|RTOs]] | Capacity constructs, resource plans |
| [[Operating Reliability\|Operating reliability]] | Does the grid survive the next fault? | Seconds to days | [[Interconnection Reliability Operating Limit\|IROL]] exceedances, frequency response, [[Energy Emergency Alert\|EEA]] counts | [[North American Electric Reliability Corporation\|NERC]], [[Federal Energy Regulatory Commission\|FERC]], Reliability Coordinators | Mandatory standards, reserves, [[N-1 Criterion\|N-1]] operation |
| Resilience | Does it survive and recover from a correlated shock? | Hours to weeks | No agreed metric | Split among all of the above | Weatherization, hardening, restoration plans |
| Distribution | Did this customer stay on? | Minutes to days | [[System Average Interruption Duration Index\|SAIDI]], [[System Average Interruption Frequency Index\|SAIFI]], [[Customer Average Interruption Duration Index\|CAIDI]] | State commissions | Vegetation work, [[Covered Conductor\|covered conductor]], [[Undergrounding\|undergrounding]] |

The [[US Court of Appeals for the D.C. Circuit|D.C. Circuit]] drew the adequacy line sharply in September: [[Resource Adequacy|resource adequacy]] is state and regional planning, FERC has "peripheral—and limited—oversight," and [[US Department of Energy|DOE]] "has no role whatsoever in the resource-adequacy planning process" ([*Michigan v. DOE*](https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159-2192454.pdf)).

### How the rules get made

[[Federal Power Act Section 215|Section 215]] of the [[Federal Power Act]] created the Electric Reliability Organization, and NERC holds that role. It writes standards and enforces them with six Regional Entities, under FERC. The grant has a hard edge: Section 215 "does not authorize the ERO or the Commission to order the construction of additional generation or transmission capacity or to set and enforce compliance with standards for adequacy or safety of electric facilities or services" ([16 U.S.C. § 824o(i)](https://www.law.cornell.edu/uscode/text/16/824o)). NERC can warn about adequacy but cannot mandate it.

The usual cycle runs from a FERC directive to a [[Mandatory Reliability Standard|NERC standard]] to FERC approval with further directives. [[FERC Order 901|Order 901]] (2023) directed inverter standards ([FR 2023-23581](https://www.federalregister.gov/d/2023-23581)), and [[FERC Order 909|Order 909]] (2025) approved [[NERC Standard PRC-024-4|PRC-024-4]] and [[NERC Standard PRC-029-1|PRC-029-1]] and sent NERC back on legacy equipment exemptions ([FR 2025-14304](https://www.federalregister.gov/d/2025-14304)). The table below comes from each standard's own change log, which is the fastest way to check status.

| Standard | What it requires | Status at 2026-11-01 |
|---|---|---|
| [EOP-011-4](https://www.nerc.com/globalassets/standards/reliability-standards/eop/eop-011-4.pdf) | Emergency operating plans and the EEA process | FERC approved 2024-02-15, RD24-1 |
| [EOP-012-2](https://www.nerc.com/globalassets/standards/reliability-standards/eop/eop-012-2.pdf) | Freeze protection to each unit's [[Extreme Cold Weather Temperature]], with 20 mph wind, for 12 hours, or a Corrective Action Plan | Superseded by [[NERC Standard EOP-012-3\|EOP-012-3]], effective 2025-10-01 ([NERC WRA](https://www.nerc.com/globalassets/our-work/assessments/nerc_wra_2025.pdf)). I read -2, not -3 |
| [TPL-008-1](https://www.nerc.com/globalassets/standards/reliability-standards/tpl/tpl-008-1.pdf) | [[Extreme Temperature Assessment]] at least every five calendar years, with one heat and one cold benchmark from at least 40 years of data, and a Corrective Action Plan if benchmark cases fail P0 or P1 | NERC board 2024-12-10, FERC approved 2025-02-20 |
| [PRC-024-4](https://www.nerc.com/globalassets/standards/reliability-standards/prc/prc-024-4.pdf) | No-trip frequency and voltage settings for synchronous generators | Approved in Order 909 |
| [PRC-028-1](https://www.nerc.com/globalassets/standards/reliability-standards/prc/prc-028-1.pdf) | Disturbance monitoring at inverter plants | FERC approved 2025-02-20, RD25-2 |
| [PRC-029-1](https://www.nerc.com/globalassets/standards/reliability-standards/prc/prc-029-1.pdf) | Inverter [[Ride-Through\|ride-through]] | FERC approved 2025-07-24, RM25-3 |
| [PRC-029-2](https://www.nerc.com/globalassets/standards/reliability-standards/prc/prc-029-2.pdf) | Revision answering Order 909 | NERC board 2026-08-18. Change log shows FERC approval as "TBD" |
| [CIP-015-1](https://www.nerc.com/globalassets/standards/reliability-standards/cip/cip-015-1.pdf) | [[Internal Network Security Monitoring\|Internal network security monitoring]] | [[FERC Order 907\|Order 907]], effective 2025-09-02 ([FR](https://www.federalregister.gov/d/2025-12309)) |
| [CIP-003-11](https://www.nerc.com/globalassets/standards/reliability-standards/cip/cip-003-11.pdf) | Low-impact cyber assets, aimed at coordinated attacks | [[FERC Order 918\|Order 918]], effective 2026-05-26 ([FR](https://www.federalregister.gov/d/2026-05711)) |
| [CLO-001-1](https://www.nerc.com/globalassets/standards/projects/2026-02/final-ballots/project-2026-02-computational-loads-clo-001-1-final-clean.pdf), -002-1, -003-1, FAC-001-5, FAC-002-5 | [[Computational Load\|Computational load]] sites of at least 50 MW at 100 kV or above | NERC board 2026-10-26, FERC next |

Alerts sit below standards. NERC's [[NERC Level 3 Alert|Level 3 alert]] of May 4, 2026 says it "does not create a mandatory obligation to take the Essential Actions" and carries no penalty for skipping them, though entities had to report by Aug. 3 ([NERC alert](https://www.nerc.com/globalassets/programs/bpsa/alerts/level-3-computational-load-alert.pdf)).

### Adequacy: reading NERC's numbers

NERC publishes two kinds of number, and they answer different questions. The deterministic margin compares resources with one peak hour ([2025 LTRA, p.170](https://www.nerc.com/globalassets/our-work/assessments/nerc_ltra_2025.pdf)):

$$
\text{[[Anticipated Reserve Margin|ARM]]} = \frac{R_{a} - D_{n}}{D_{n}}
$$

`R_a` is anticipated resources in MW and `D_n` is [[Net Internal Demand|net internal demand]] in MW. The [[Reference Margin Level]] is the target, set by each area on its own basis.

The [[Probabilistic Assessment|probabilistic assessment]] (ProbA) simulates hours across weather and outage draws. The LTRA reports the results rather than the formula, so the notation here is mine. These are the standard definitions:

$$
\text{LOLH} = \frac{1}{N}\sum_{s=1}^{N}\sum_{t=1}^{8760}\mathbf{1}\left[L_{s,t} > C_{s,t}\right]
$$

$$
\text{[[Expected Unserved Energy|EUE]]} = \frac{1}{N}\sum_{s=1}^{N}\sum_{t=1}^{8760}\max\left(L_{s,t} - C_{s,t},\, 0\right)
\qquad
\text{NEUE} = \frac{\text{EUE}}{E} \times 10^{6}
$$

`L` and `C` are load and available capacity in MW for scenario `s` and hour `t`. LOLH is in hours per year, EUE in MWh per year, and NEUE in parts per million of annual energy `E`.

NERC's High label fires if annual LOLH exceeds 2.4 hours, or NEUE exceeds 20 ppm (0.002%), or a regulator's or operator's target is missed. Elevated means 0.1 to 2.4 hours, or 2 to 20 ppm, or plausible scenarios that show risk ([2025 LTRA, pp.12-13](https://www.nerc.com/globalassets/our-work/assessments/nerc_ltra_2025.pdf)). The 2.4 comes from one day in ten years: 0.1 days times 24 hours. That conversion treats an event as a full day long, so it is a convention, not a physical equivalence. DOE uses the same 2.4 hours and 0.002% and calls the old [[One-Day-in-Ten-Years Criterion|1-in-10]] criterion "antiquated" because it ignores duration and magnitude ([DOE report, p.4](https://www.energy.gov/sites/default/files/2025-07/DOE%20Final%20EO%20Report%20%28FINAL%20JULY%207%29.pdf)).

**Worked example 1: one label, four different problems.** Base-case 2029 results come from [2025 LTRA, pp.14-19](https://www.nerc.com/globalassets/our-work/assessments/nerc_ltra_2025.pdf). The last two columns are my arithmetic: implied energy is EUE ÷ NEUE, and average shortfall is EUE ÷ LOLH.

| Area | ARM | Reference margin | EUE (MWh) | NEUE (ppm) | LOLH (h/yr) | Implied energy (TWh) | Average shortfall (MW) |
|---|---:|---:|---:|---:|---:|---:|---:|
| [[Western Electricity Coordinating Council\|WECC]]-Basin | 19.7% | 12.4% | 200,892 | 2,250.70 | 310.00 | 89 | 648 |
| [[PJM Interconnection\|PJM]] | 18.9% | 23.9% | 67,581 | 65.50 | 9.97 | 1,032 | 6,778 |
| [[Midcontinent Independent System Operator\|MISO]] | 8.6% | 8.5% | 31,654 | 42.39 | 6.61 | 747 | 4,789 |
| [[Electric Reliability Council of Texas\|ERCOT]] | 30.8% | 13.8% | 17,053 | 18.84 | 3.64 | 905 | 4,685 |

All four are High, for different reasons:

- ERCOT sits below 20 ppm and is High only because 3.64 hours exceeds 2.4, even with a margin 17 points above target.
- PJM's average shortfall would be about ten times the size of Basin's, while Basin's would last about 31 times as long.
- Basin clears its reserve margin by 7.3 points and still shows 310 hours. Over 90% of that unserved energy falls between 17:00 and 22:00 from June to September, on the evening solar ramp ([2025 LTRA, p.139](https://www.nerc.com/globalassets/our-work/assessments/nerc_ltra_2025.pdf)). A peak-hour metric cannot see that.
- MISO's 2029 run assumes 14 GW of retirements that NERC itself calls uncertain ([2025 LTRA, p.15](https://www.nerc.com/globalassets/our-work/assessments/nerc_ltra_2025.pdf)).

For scale, 20 ppm of PJM's implied energy is about 20,640 MWh a year, roughly three hours at PJM's modeled average shortfall.

A smaller example of thin margins: New England's 2026 summer ARM is 14% against a 13% reference on a 25,228 MW peak. One point is about 252 MW, less than a third of the 836 MW cut in projected firm imports reported in the same paragraph (my arithmetic on [NERC 2026 SRA](https://www.nerc.com/globalassets/our-work/assessments/nerc_sra_2026.pdf)).

### Forced outages: what WEFOR measures

[[Forced Outage Rate|WEFOR]] is a capacity-weighted forced outage rate from NERC's [[Generating Availability Data System|GADS]] database, mandatory for units above 20 MW owned by registered Generator Owners ([SOR Overview](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf)).

$$
\text{WEFOR} = \frac{\sum_i \left(\text{FOH}_i + \text{EFDH}_i\right) \times \text{NMC}_i}{\sum_i H_i \times \text{NMC}_i}
$$

`FOH` is forced outage hours, `EFDH` is equivalent forced derate hours (a derate restated as full-outage hours), and `NMC` is net maximum capacity in MW. NERC prints the numerator in [SOR Technical, p.62, note 77](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_technical_assessment.pdf). `H` is the hours a unit was exposed to failure. I could not open GADS Appendix F to read the denominator, so the next statement is from background: it counts service and forced outage hours and leaves out [[Reserve Shutdown Hours|reserve shutdown hours]]. NERC's own data support that reading, as the example shows.

**Worked example 2: why 9.2% does not mean 9.2% of the fleet.** These are from [SOR Technical, Table 4.5](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_technical_assessment.pdf). The last column is GWh ÷ 8,760 hours.

| Fuel | 2024 WEFOR | 2025 WEFOR | Change in lost production (GWh) | Average GW |
|---|---:|---:|---:|---:|
| Coal | 11.2% | 14.1% | +39,835 | +4.5 |
| [[Combined-Cycle Gas Turbine\|Combined cycle]] | 4.2% | 5.7% | +19,154 | +2.2 |
| Gas steam | 19.2% | 22.4% | +8,772 | +1.0 |
| Simple-cycle gas | 20.7% | 22.8% | +5,938 | +0.7 |
| Nuclear | 2.7% | 2.2% | -3,862 | -0.4 |
| Hydro | 8.4% | 7.7% | -3,171 | -0.4 |
| All conventional | 7.6% | 9.2% | +68,440 | +7.8 |

The trap: 1.6 points on 876,982 MW of reported capacity looks like 14.0 GW, but NERC's measured change is 7.8 GW. The gap arises because units on reserve shutdown are not exposed in the denominator. Solving the table backward gives about 4,878 exposure hours per MW, or 56% of the year (rough, since capacity moved between years).

The 2025 rise had no storm behind it. NERC says it was spread across most months, with three months comparable to the months of [[Winter Storm Elliott|Elliott]] and Uri ([SOR Overview](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf)). The same report warns that planning reserve margins may have to rise faster than WEFOR does.

### The operating ladder

An Energy Emergency Alert is the formal language between Reliability Coordinators. [EOP-011-4, Attachment 1](https://www.nerc.com/globalassets/standards/reliability-standards/eop/eop-011-4.pdf) defines three levels.

| Level | Title | Condition |
|---|---|---|
| EEA 1 | All available generation resources in use | All available resources are committed to [[Firm Load Adjustment\|firm load]], firm transactions and reserves, and the BA is concerned about sustaining [[Contingency Reserve\|Contingency Reserves]] |
| EEA 2 | [[Demand Response\|Load management]] procedures in effect | The BA is energy deficient and has implemented its plans, but still holds minimum Contingency Reserves |
| EEA 3 | Firm Load interruption is imminent or in progress | The BA cannot meet minimum Contingency Reserve requirements |

Two details trip people up. The [[Reliability Coordinator]] "may declare whatever alert level is necessary, and need not proceed through the alerts sequentially." And EEA 3 covers "imminent," so an EEA 3 need not involve any [[Firm Load Shed|load shed]]. Fern had two with none ([Robb testimony](https://d1dth6e84htgma.cloudfront.net/03_17_2026_ENG_Testimony_Robb_90d31af898.pdf)).

PJM's [Manual 13, Rev. 98](https://www.pjm.com/-/media/DotCom/documents/manuals/m13.pdf) is the best public example of how an operator walks down the ladder. Alerts come a day or more ahead: Hot or Cold Weather, Capacity Advisory, Maximum Generation and Load Management, [[Primary Reserve]], [[Voltage Reduction Action|Voltage Reduction]]. The real-time steps run as follows.

| Step | Action | What it does |
|---|---|---|
| 1 | [[Pre-Emergency Load Management Reduction]] | Dispatches demand response. Explicitly not an EEA 2 trigger |
| 2 | Emergency Load Management Reduction | Dispatches [[Emergency Demand Response\|emergency demand response]] |
| 3 | Primary Reserve Warning | Warns that reserves are short |
| 4A | [[Maximum Generation Emergency Action]] | Runs units above economic maximum. Triggers a [[Performance Assessment Interval\|PAI]] if reserves are short |
| 4B | Emergency Voluntary Energy Only DR | Voluntary load reduction |
| 5-6 | Voltage Reduction Warning, curtail non-essential load | Prepares for voltage cuts, and members cut their own buildings |
| 7 | Deploy All Resources | Everything now, for fast events. Triggers a PAI |
| 8 | [[Manual Load Dump Action\|Manual Load Dump]] Warning | Prepares transmission owners to shed |
| 9 | Voltage Reduction Action | Lowers voltage. PJM's tests produced a 0.7% load reduction |
| 10 | Manual Load Dump Action | Rotating blackouts |

Attachment O, new in this revision, wires DOE's orders into the ladder. Before a Manual Load Dump Warning, PJM issues an [[Emergency Use of Back-up Generators]] Warning, and transmission owners then have 15 minutes to report and move [[Large Load|large loads]] onto backup. A [[Data Center|data center]]'s diesels sit just above the last step, which fits PJM's statement that it has not used the authority.

Read October's procedures against that table. Maximum Generation Alerts and Pre-Emergency Load Management are the bottom rungs. What stood out was the calendar. "Two to three years ago, we would not have seen that," Pilong told FERC ([PJM, 2026-10-22](https://insidelines.pjm.com/pjm-ferc-focus-on-large-load-challenges-at-tech-conference/)).

### Frequency: the automatic defenses

The [[Grid Fundamentals Field Guide]] covers [[Inertia|inertia]] and rate of change. For event reading, two numbers matter: how long generators must stay on, and how far frequency falls for a given loss.

[PRC-024-4](https://www.nerc.com/globalassets/standards/reliability-standards/prc/prc-024-4.pdf) sets the [[No-Trip Zone|no-trip zone]]. In the [[Eastern Interconnection]], a generator at or below 59.5 Hz must stay connected for at least

$$
t = 10^{\,1.7373 f - 100.116} \ \text{seconds}
$$

which gives about 1,201 s at 59.4 Hz, 242 s at 59.0 Hz and 33 s at 58.5 Hz (my arithmetic). ERCOT uses steps: 540 s at or below 59.4 Hz, 30 s at 58.4 Hz, 2 s at 58.0 Hz and instantaneous at 57.5 Hz. Inverters have their own table in [PRC-029-2](https://www.nerc.com/globalassets/standards/reliability-standards/prc/prc-029-2.pdf): continuous from 58.8 to 61.2 Hz and 299 s beyond that, out to 57.0 and 61.8 Hz.

**Worked example 3: Uri's margin in seconds.** ERCOT's frequency fell to 59.302 Hz at about 1:55 a.m. on Feb. 15, 2021, and stayed below 59.4 Hz for 4 minutes 23 seconds. First-stage [[Underfrequency Load Shedding|underfrequency load shedding]] sits at 59.3 Hz ([UT Austin](https://energy.utexas.edu/sites/default/files/UTAustin%20%282021%29%20EventsFebruary2021TexasBlackout%2020210714.pdf)). So the system stopped 0.002 Hz above automatic shedding and used 263 of the 540 seconds before generators could legally begin to trip (49%). That is what "within minutes of a much more serious and potentially complete blackout" means in numbers.

Settling frequency for a loss `ΔP` in MW follows from frequency response `β` in MW per 0.1 Hz:

$$
\Delta f \approx 0.1 \times \frac{\Delta P}{|\beta|}
$$

NERC's Operating Year 2026 obligations are -923 (Eastern), -1,042 (Western), -459 (Texas) and -211 (Québec) MW/0.1 Hz ([NERC BAL-003-2 allocation](https://www.nerc.com/globalassets/who-we-are/standing-committees/rstc/rs/ba-fro-allocations-for-oy2026.pdf)). Those are obligations, so actual response is usually stronger.

**Worked example 4: Wyoming, November 2025.** The Western obligation implies 0.46 Hz for a 4,800 MW loss. Frequency actually fell 0.242 Hz, to 59.758 Hz, which implies about 1,983 MW/0.1 Hz, or 1,529 if you net the 1,100 MW of load lost (my arithmetic on [SOR Technical, p.10](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_technical_assessment.pdf)). Frequency was fine at [[Interconnection|interconnection]] scale. A quarter of a million customers lost power anyway, because the failure was local and about voltage. Underfrequency relays operated inside the collapsing region, and 1,100 MW is NERC's figure for total load lost, not the relay count.

### Cold: gas and power fail together

Cold raises heating demand for gas and electricity at once, freezes wellheads and instruments, and then the two systems attack each other. In Uri, 1,045 generating units had 4,124 outages, derates or failures to start, totaling 61,800 MW, and 57% of affected units were gas. Texas, Oklahoma and Louisiana gas output fell to about 20 [[Billion Cubic Feet per Day|Bcf/d]], more than 50% below early February ([T&D World](https://www.tdworld.com/disaster-response/article/21176437/ferc-nerc-staff-review-2021-winter-freeze-recommend-standards-improvements)). The [[Federal Reserve Bank of Dallas|Dallas Fed]] traced the feedback: 38 of Texas's 176 processing plants shut, and "the bigger disruption began when power was cut to the wells, processing plants and compressor stations" ([Dallas Fed](https://www.dallasfed.org/research/economics/2021/0415)).

Scale helps here. At an assumed 7 [[Million British Thermal Units|MMBtu]]/MWh and 1,037 Btu per cubic foot, 10 GW of combined cycle burns about 1.6 Bcf/d, so the 20 Bcf/d or more that Uri took out equals the fuel for about 123 GW (my arithmetic). Generator outages and gas losses were one event seen from two sides.

Elliott broke two comfortable assumptions. About 10 GW of gas outages happened with *firm* supply curtailed by pipelines. And nearly 80% of freezing outages occurred above the units' documented minimum temperatures. Freezing and fuel caused 55% of outages, mechanical and electrical failures 41%, and 154 [[Black Start Service|blackstart]] units totaling 19 GW also had outages ([Utility Dive, 2023-09-22](https://www.utilitydive.com/news/winter-storm-elliott-ferc-nerc-report-power-plant-outages/694451/)). In PJM, 47,000 MW was forced out on Dec. 24, and operators had an hour's notice or less on 92% of outages, often learning when they called a generator to start. PJM's [[Long-Term Load Forecast|load forecast]] ran about 8% low ([PJM Elliott report](https://www.pjm.com/-/media/DotCom/library/reports-notices/special-reports/2023/20230717-winter-storm-elliott-event-analysis-and-recommendation-report.pdf)).

The response has been uneven across the chain. Generators now face [EOP-012](https://www.nerc.com/globalassets/standards/reliability-standards/eop/eop-012-2.pdf): recalculate each unit's Extreme Cold Weather Temperature at least every five years, and protect critical components for 12 continuous hours at that temperature with 20 mph wind, or file a Corrective Action Plan. Texas requires seasonal declarations with a notarized attestation, and after a repeated or major failure it requires a root cause analysis by an independent engineer ([16 TAC §25.55](https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-55)). Gas production has nothing comparable. FERC commissioners asked Congress to name a gas reliability regulator after Elliott ([Utility Dive, 2023-09-22](https://www.utilitydive.com/news/winter-storm-elliott-ferc-nerc-report-power-plant-outages/694451/)), and in March 2026 Robb said new oversight mechanisms "have yet to solidify" ([Robb testimony](https://d1dth6e84htgma.cloudfront.net/03_17_2026_ENG_Testimony_Robb_90d31af898.pdf)).

Fern shows which fixes worked. PJM's event outages fell from 47,000 MW to 24,273 MW, a 13.26% rate ([PJM OC, 2026-02-05](https://www.pjm.com/-/media/DotCom/committees-groups/committees/oc/2026/20260205/20260205-item-03---cold-weather-update.pdf)). Fuel-related outages fell 83% (9,500 MW to 1,600 MW), but equipment issues fell only 36% (28,000 MW to 18,000 MW). PJM's monitor credits [[Conservative Operations|conservative operations]] for the fuel result and says about 9,000 MW still cannot start reliably between 10°F and 20°F ([PJM IMM, 2026-04-08](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mic/2026/20260408/20260408-item-09---winter-storm-fern-analysis---imm.pdf)). So commitment and gas coordination improved more than the hardware did, and a conservative commitment has a price, which appears under Where the Money Is.

### Heat, shoulder seasons and net load

Risk now follows [[Net Load|net load]], meaning load minus wind and solar. ERCOT's 2026 summer risk hour is 9 p.m. and WECC-Northwest's is about 6 p.m. in early September ([NERC 2026 SRA](https://www.nerc.com/globalassets/our-work/assessments/nerc_sra_2026.pdf)). PJM used emergency procedures in September for the hours just after sunset ([PJM, 2026-10-12](https://insidelines.pjm.com/pjm-reviews-september-hot-weather-operations/)). Heat alone is still survivable: operators declared twenty EEAs during June and July 2025 without shedding load ([SOR Technical](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_technical_assessment.pdf)).

Shoulder seasons have a different cause. Spring and fall are when owners take equipment out, and data centers raise the floor in every hour. "It really is like a rising sea level," PJM's [[Christopher Pilong]] told FERC. "It is every hour of the day" ([PJM, 2026-10-22](https://insidelines.pjm.com/pjm-ferc-focus-on-large-load-challenges-at-tech-conference/)). NERC now reports "several recent instances" of [[Pre-Contingent Load Shed|pre-contingent load shed]] risk, where real-time analysis showed cascading on the next contingency ([SOR Technical](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_technical_assessment.pdf)).

**Worked example 5: PJM, Oct. 12-14, 2026.** PJM reports more than 61,000 MW out, 66% of fleet capacity available, about 15,000 MW unplanned, and about 10,000 MW recalled ([PJM, 2026-10-15](https://insidelines.pjm.com/providing-reliable-electricity-in-a-new-reality/)). From those figures (my arithmetic):

- Fleet: 61,000 ÷ 0.34 = about 179,400 MW, leaving about 118,400 MW available.
- Planned: about 46,000 MW, or 75% of outages. PJM says "more than two-thirds."
- Unplanned: 15,000 ÷ 179,400 = 8.4% of the fleet.
- Without the recalls: 71,000 MW out, or 40% of the fleet.

PJM adds that canceling more outages would risk units not being ready for winter. That is the squeeze in one line. "We can't simply defer them indefinitely," its dispatch manager said ([PJM, 2026-10-12](https://insidelines.pjm.com/pjm-reviews-september-hot-weather-operations/)).

### Ride-through: when a small fault becomes a big one

Synchronous machines respond to faults through physics. Inverters and data center power supplies respond through settings. If thousands of devices share a setting, one fault becomes a common-mode event.

NERC counted 16 inverter events above 500 MW since 2020, four of them in 2024 ([SOR Overview](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf)). PRC-029 answers with a voltage table measured at the high side of the main transformer. For non-wind inverter plants, [PRC-029-2](https://www.nerc.com/globalassets/standards/reliability-standards/prc/prc-029-2.pdf) requires:

| Voltage ([[Per-Unit Voltage\|per unit]]) | Minimum ride-through |
|---|---:|
| Above 1.20 | Not required |
| Above 1.10 | 1.0 s |
| Above 1.05 | 1,800 s |
| 0.90 to 1.05 | Continuous |
| Below 0.90 | 6.0 s |
| Below 0.70 | 3.0 s |
| Below 0.50 | 1.2 s |
| Below 0.25 | 0.32 s |

Wind has a shorter table (3.0 s below 0.90, 0.16 s below 0.25). A plant also has to keep exchanging current for voltage support while inside the mandatory region.

Load now behaves the same way, and in 2024 the mechanism turned out to be banal. On July 10, a lightning arrester failed on a 230 kV line configured for three [[Automatic Reclosing|auto-reclose]] attempts at each end. That produced 6 faults in 82 seconds, each cleared in 42 to 66 ms, with voltage at 0.25 to 0.40 per unit. A common data center scheme transfers load to backup after three voltage disturbances in a minute and stays there until someone manually returns it. Each setting made sense alone. Together they dropped about 1,500 MW ([NERC incident review](https://www.nerc.com/globalassets/our-work/reports/event-reports/incident_review_large_load_loss.pdf)).

| Date | Area | Load lost (MW) | Note |
|---|---|---:|---|
| 2024-07-10 | PJM, Northern Virginia | about 1,500 | 230 kV fault |
| 2025-02 | Eastern | 1,800 | Transmission fault |
| 2025-02 | Eastern | 428 | |
| 2025-03 | Eastern | 227 | |
| 2025-05 | Eastern | 540 | |
| 2025-06 | Eastern | 1,300 | |
| 2025 | ERCOT | at least 100, nine times | Crypto and other computational load |
| 2026-07-22 | PJM | about 3,900 | "Concerning voltage fluctuations" |

Sources: [SOR Overview](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf); [PJM prefiled statement](https://www.pjm.com/-/media/DotCom/documents/ferc/filings/2026/20261014-ad26-8-000.pdf); [PJM, 2026-10-22](https://insidelines.pjm.com/pjm-ferc-focus-on-large-load-challenges-at-tech-conference/).

Losing load inverts the classic contingency. Frequency and voltage both rise ([NERC incident review](https://www.nerc.com/globalassets/our-work/reports/event-reports/incident_review_large_load_loss.pdf)). Even at the bare Eastern obligation of 923 MW/0.1 Hz, 3,900 MW moves frequency up only about 0.42 Hz, so frequency is rarely the issue. Local voltage is, and high voltage is the direction Iberia failed in.

### Voltage: Iberia and Wyoming

Voltage is reported per unit: actual voltage divided by nominal. On a 400 kV base, 435 kV is 1.0875 and 420 kV is 1.05.

[[European Network of Transmission System Operators for Electricity|ENTSO-E]]'s panel called April 28, 2025 "the most severe blackout on the European power system in over 20 years, and the first ever of its kind (overvoltage)," with no single root cause ([ENTSO-E briefing, p.6](https://eepublicdownloads.blob.core.windows.net/public-cdn-container/clean-documents/Publications/2025/iberian-blackout/260318_Final%20report_press%20briefing%20PPT_Final.pdf)).

| Time (CEST) | Event |
|---|---|
| 12:32:57 | 355 MW lost in Granada |
| 12:33:16 | 727 MW lost in Badajoz |
| 12:33:17 | 928 MW lost across five provinces |
| 12:33:19 | Frequency falls, Iberia loses synchronism with Europe |
| 12:33:21 | All AC ties to France and Morocco open |

That is 2,010 MW in 20 seconds and full separation 24 seconds after the first trip (my arithmetic). The physics formed a loop, which the panel's root cause tree sets out ([briefing, pp.12-20](https://eepublicdownloads.blob.core.windows.net/public-cdn-container/clean-documents/Publications/2025/iberian-blackout/260318_Final%20report_press%20briefing%20PPT_Final.pdf)):

1. Lightly loaded lines push voltage up, and oscillation mitigation that day had already lowered line loading.
2. Generators absorb [[Reactive Power|reactive power]] to hold voltage down. When one trips, that absorption goes with it, and voltage jumps.
3. Higher voltage trips the next generator on overvoltage protection.
4. Lost infeed and higher load raise flows into distribution grids, cutting transmission line loading further.
5. Back to step 1.

Several ordinary settings fed the loop. Spain's upper limit of 435 kV against Portugal's 420 kV left little margin to disconnection. Renewables on [[Fixed Power Factor Control|fixed power factor]] changed reactive power with [[Real Power|active power]], not with voltage. Conventional units' reactive requirement had no dynamic specification and no economic consequence for missing it. Shunt reactors were manual, with about 58% connected at 12:32. Many protection settings diverged from requirements. System defense plans activated, but shedding load is an underfrequency tool and could not stop an overvoltage event.

The US [[Reference Point|reference point]]: at 1.0875 per unit, [[NERC Standard PRC-029-2|PRC-029-2]] would require an inverter plant to ride through for 1,800 seconds and to keep delivering reactive power according to its controller settings. That comparison is illustrative, because Spain's rules, measurement points and fleet differ. It does show why the standards fight is about real settings.

Wyoming came from the other direction. On Nov. 13, 2025 a 500 kV outage planned for 8 a.m. slipped to noon, and wind ran more than 50% above the studied flows. The operator raised a [[Remedial Action Scheme|remedial action scheme]]'s arming setpoint, which effectively disabled it, and its contingency tool had disabled alarms and wrong reactive limits, so nothing looked wrong. Opening the line collapsed voltage to about 0.30 per unit, and more than 4,800 MW of coal, gas, solar and wind tripped within six seconds. About 250,000 customers lost power for up to nine hours, one thermal plant took more than four days to return, and one thermal unit suffered catastrophic damage ([SOR Technical, pp.10-11](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_technical_assessment.pdf)).

My read: Iberia and Wyoming teach the same lesson from opposite directions. In the last 30 seconds, voltage control and settings decide the outcome, and megawatts of capacity do not. A US debate conducted only in reserve margins misses that layer.

### Wildfire: from ignition to balance sheet

Utilities mitigate with spending and shutoffs. Public Safety Power Shutoffs de-energize lines as a last resort in extreme weather ([Edison 10-K](https://www.sec.gov/Archives/edgar/data/827052/000082705226000012/eix-20251231.htm)). [[PacifiCorp]]'s list is typical: undergrounding, covered conductor, non-expulsion fuses, fast fault detection and weather stations ([BHE 10-Q, Q2 2026](https://www.sec.gov/Archives/edgar/data/1081316/000108131626000017/bhe-20260630.htm)).

Liability is the part that moves markets. California is the only state that applies [[Inverse Condemnation|inverse condemnation]]'s strict liability to privately owned utilities ([CEA report, p.11](https://www.cawildfirefund.com/sites/wildfire/files/documents/2026/sb-254-natcatresiliencyreport4-7-26.pdf)). Elsewhere plaintiffs generally must prove negligence. Property owners in California recover whether or not the utility was negligent, and regulators decide later who absorbs the cost ([Energy Institute at Haas](https://energyathaas.wordpress.com/2026/08/24/who-should-pay-for-utility-ignited-wildfires/)).

California's answer is a waterfall: self-insurance first, then the [[Wildfire Fund]], then [[California Public Utilities Commission|CPUC]] [[Prudence Review|prudence review]], with a cap on what shareholders reimburse the fund:

$$
\text{Cap} = 0.20 \times \text{T\&D equity [[Rate Base|rate base]]}
$$

The cap does not apply if the utility acted with conscious or willful disregard ([PG&E Q3 deck, pp.17, 26-27](https://s21.q4cdn.com/673114418/files/content_files/Q3_26-Earnings-Presentation.pdf); [Edison 10-Q](https://www.sec.gov/Archives/edgar/data/827052/000082705226000073/eix-20260930.htm)).

**Worked example 6: the Eaton waterfall at Sept. 30, 2026.** All figures are from the [Edison 10-Q](https://www.sec.gov/Archives/edgar/data/827052/000082705226000073/eix-20260930.htm), and [Utility Dive](https://www.utilitydive.com/news/wildfire-reform-sce-edison-international-earnings/873322/) confirms the main lines.

| Layer | Amount | Payer |
|---|---:|---|
| Settlement losses recorded | $1.8B | |
| Self-insurance, of an exhausted $1.0B | $917M | Customers, with shareholders capped at $12.5M |
| Wildfire Fund | $859M | Fund |
| FERC rates | $70M | Transmission customers |
| Net after-tax earnings hit | $9M | Shareholders |

The three recoveries sum to $1,846M, in line with the $1.8B after rounding. The fund administrator reports at least $21 billion of [[Claims-Paying Capacity|claims-paying capacity]] available for Eaton, and [[Southern California Edison|SCE]]'s cap is about $4.3 billion, which implies about $21.5 billion of T&D equity rate base (my arithmetic). On an illustrative $15 billion total, customers' layer is $1.0 billion, the fund fronts about $14 billion, and shareholders' worst case absent willful disregard is $4.3 billion, or 29%.

That protection lasts only while the fund has money, which is why fund durability drives credit ratings. SCE keeps a 20-year coverage estimate. [[Pacific Gas and Electric|PG&E]] says it expects to re-evaluate that life and is accelerating amortization ([PG&E 10-Q](https://www.sec.gov/Archives/edgar/data/1004980/000100498026000055/pcg-20260930.htm)). Eaton's claims are not yet bounded: SCE says additional material losses are probable and gives no range.

### Distribution: where the minutes are

The three headline indices share one set of inputs. For interruptions `i` that each last `r_i` minutes and affect `N_i` customers, on a system of `N_T` customers:

$$
\text{SAIDI} = \frac{\sum_i r_i N_i}{N_T}
\qquad
\text{SAIFI} = \frac{\sum_i N_i}{N_T}
\qquad
\text{CAIDI} = \frac{\text{SAIDI}}{\text{SAIFI}}
$$

These are the IEEE 1366 definitions as [EIA](https://www.eia.gov/electricity/annual/html/epa_11_01.html) describes them. [[Energy Information Administration|EIA]] publishes the data annually from [[Annual Electric Power Industry Report|Form EIA-861]].

Storms would swamp any trend, so IEEE separates Major Event Days. A day is major if its SAIDI exceeds

$$
T_{\text{[[Major Event Day|MED]]}} = e^{\alpha + 2.5\beta}
$$

`α` and `β` are the log-normal mean and standard deviation of the previous five years of daily SAIDI ([LBNL, Appendix A](https://eta-publications.lbl.gov/sites/default/files/lbnl-188741.pdf)). With an illustrative `α` of -1.39 (a typical day of 0.25 minutes) and `β` of 1.0, the threshold is about 3.05 minutes. If daily SAIDI were exactly log-normal, 2.5 standard deviations would flag about 2.3 days a year (my arithmetic).

**Worked example 7: reading Table 11.1.** All columns are from [EIA Table 11.1](https://www.eia.gov/electricity/annual/html/epa_11_01.html) except the last three, which are my arithmetic.

| Year | SAIDI, all events | SAIDI, no major events | SAIDI, [[Loss of Supply\|loss of supply]] removed | All-in hours | Share from major events | Share from loss of supply |
|---|---:|---:|---:|---:|---:|---:|
| 2021 | 475.8 | 125.7 | 404.5 | 7.9 | 74% | 15.0% |
| 2022 | 333.0 | 131.1 | 324.7 | 5.6 | 61% | 2.5% |
| 2023 | 366.6 | 123.9 | 357.7 | 6.1 | 66% | 2.4% |
| 2024 | 662.6 | 131.6 | 646.1 | 11.0 | 80% | 2.5% |
| 2025 | 269.2 | 125.3 | 246.8 | 4.5 | 53% | 8.3% |

CAIDI checks out: 269.2 ÷ 1.34 = 200.9, against EIA's 201. The all-in series swings with hurricanes while the no-major-event series has stayed between 116 and 132 minutes since 2015. Treat the loss-of-supply shares as approximate. In 2020 the "removed" figure (460.5) exceeds the all-events figure (456.1), which cannot happen on one sample, so those columns must rest on different reporters.

The state data are more dramatic. From 2024 to 2025, all-event SAIDI fell from 3,155 to 153 minutes in South Carolina, 1,614 to 211 in Texas and 1,488 to 73 in Florida, while California rose from 285 to 358 ([EIA Table 11.2](https://www.eia.gov/electricity/annual/html/epa_11_02.html)).

### Pricing resilience

The basic test is [[Expected Annual Loss|expected annual loss]] against annualized cost:

$$
B = p \times L
$$

`B` is the annual benefit in $/yr that justifies spending, `p` the annual probability and `L` the loss in dollars.

**Worked example 8: what Uri's lost load cost.** Load shed lasted 70.5 hours at an average near 14,000 MW, or about 987 GWh, close to NERC's 1,015.5 GWh of EEA 3 unserved energy for 2021 ([Dallas Fed](https://www.dallasfed.org/research/economics/2021/0415); [SOR Technical, Table 1.1](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_technical_assessment.pdf)). [[Federal Reserve|The Fed]]'s [[Value of Lost Load|value of lost load]] is $6,733/MWh for firms and $117.60/MWh for households, for a $4.3 billion total. That implies a blend of about $4,357/MWh, or a 64% firm share (my arithmetic). At once a decade, $4.3 billion justifies up to $430 million a year. Its winterization estimates, $85-200 million a year for new wells and up to about $95 million for all 162 gas plants, sum to $180-295 million, which passes.

Here is what bothers me about that tidy answer: the same event's broad loss estimates ran $80-130 billion, 19 to 30 times the VOLL figure. The input choice decides the output, and the spread among estimates is wide even on short interruptions. [[Lawrence Berkeley National Laboratory|LBNL]]'s meta-study, in 2013 dollars:

| Customer class | 8-hour event | Cost per unserved kWh |
|---|---:|---:|
| Medium and large C&I | $84,083 | $12.9 |
| Small C&I | $4,690 | $267.3 |
| Residential | $17.2 | $1.4 |

LBNL's residential figure is $1,400/MWh, about 12 times the Fed's $117.60, though the dollar years and methods differ. And the study itself warns that its estimates "are not appropriate for resiliency planning," because they cover relatively short interruptions of up to 24 hours at most ([LBNL-6941E, Table ES-1 and caveats](https://eta-publications.lbl.gov/sites/default/files/lbnl-6941e.pdf)). So the US has mature metrics for an interruption and no agreed one for a multi-day regional failure. That gap is why resilience capex gets argued in rate cases rather than calculated.

[[NERC Standard TPL-008-1|TPL-008-1]] is the nearest thing to a resilience planning standard. It requires a study of one extreme heat and one extreme cold event, but the corrective plan trigger applies only to benchmark cases that fail P0 or P1, and non-consequential load loss may be used as an interim solution ([TPL-008-1](https://www.nerc.com/globalassets/standards/reliability-standards/tpl/tpl-008-1.pdf)).

### Restoration

[EOP-005-3](https://www.nerc.com/globalassets/standards/reliability-standards/eop/eop-005-3.pdf) requires each Transmission Operator's restoration plan to test each [[Blackstart Resource]] at least once every three calendar years, including its ability to start when isolated. Field and generator staff get at least two hours of restoration training every two calendar years. The events above show where those plans strain. In Elliott, 154 blackstart units totaling 19 GW had outages. In Wyoming, limited Reliability Coordinator visibility, high voltages and seam coordination slowed recovery, and some equipment was energized across operator boundaries without notice. ENTSO-E lists black start capability, testing and communications among its Iberian recommendations.

### Security

Mandatory Critical Infrastructure Protection standards cover cyber and physical security, and [[Electricity Information Sharing and Analysis Center|E-ISAC]] shares threat information. The record so far: "No U.S. blackouts have been attributed to a cyberattack," E-ISAC's CEO told Congress in December 2025 ([Utility Dive](https://www.utilitydive.com/news/china-energy-utility-cyber-threat-typhoon/806893/)). On the physical side, NERC reports 75 transmission outages from physical causes over 2021-25, with average duration up from 80 to 92 hours, and rates the metric Stable. More than 17,000 E-ISAC incidents since 2021 were about 91% voluntarily shared, and under 3% had operational impact ([SOR Technical](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_technical_assessment.pdf)). Rising impact comes from copper theft and vandalism rather than gunfire.

### Mapping to the Turkish system

Turkey compresses most of this stack into one company. [[TEİAŞ]] owns transmission and dispatches the system ([Law 6446, Art. 8](https://www.mevzuat.gov.tr/MevzuatMetin/1.5.6446.pdf)), so one set of control rooms plays the US roles of [[Balancing Authority]], Reliability Coordinator and Transmission Operator. Wyoming's failure at a seam between two Reliability Coordinators has no direct Turkish analog. The Turkish column rests on the [Yan Hizmetler Yönetmeliği](https://www.mevzuat.gov.tr/MevzuatMetin/yonetmelik/7.5.24112.pdf) and [ENTSO-E's blackout report](https://eepublicdownloads.blob.core.windows.net/public-cdn-container/clean-documents/SOC%20documents/Regional_Groups_Continental_Europe/20150921_Black_Out_Report_v10_w.pdf), and the comparisons are mine. I did not source [[Energy Market Regulatory Authority of Turkey|EPDK]]'s distribution continuity indices, so SAIDI has no row here.

| Turkey | Closest US equivalent | What differs |
|---|---|---|
| TEİAŞ national and nine regional control centers | Balancing Authority, Reliability Coordinator, Transmission Operator | One operator, so no seam between Reliability Coordinators |
| Şebeke Yönetmeliği generator limits | PRC-024-4 | Turkey requires 1 hour at 48.5-49 Hz, 20 minutes at 48-48.5 Hz and 10 minutes at 47.5-48 Hz ([ENTSO-E, p.23](https://eepublicdownloads.blob.core.windows.net/public-cdn-container/clean-documents/SOC%20documents/Regional_Groups_Continental_Europe/20150921_Black_Out_Report_v10_w.pdf)). ERCOT asks for 540 s at 59.4 Hz and 30 s at 58.4 Hz |
| Anlık talep kontrol yedeği | Underfrequency load shedding under [PRC-006-5](https://www.nerc.com/globalassets/standards/reliability-standards/prc/prc-006-5.pdf) | Turkish consumers offer it voluntarily through a tender, and relays cut them automatically. US UFLS is a mandatory protection program |
| Oturan sistemin toparlanması | Black start under [[NERC Standard EOP-005-3\|EOP-005-3]] | Plants in TEİAŞ's restoration plan must sign an [[Ancillary Service\|ancillary service]] agreement (Art. 47). The US standard fixes a test cadence of three calendar years |
| Bölgesel kapasite kiralama | [[Reliability Must-Run\|Reliability must-run]] contracts and PJM's backstop | TEİAŞ leases capacity by tender for regional shortfalls. A DOE [[Federal Power Act Section 202(c)\|202(c) order]] is a command, and FERC allocates its cost afterward |
| Talep Tarafı Katılımı | PJM emergency load management | Pricing detail is in the [[Storage and Flexibility Field Guide]] |

The closest Turkish case is the blackout of March 31, 2015. Spring hydro was running hard in the east, and four 400 kV lines plus all 16 series capacitor banks on the East-West corridor were out, three of the lines for construction. About 4,700 MW was moving over that weakened path. The system "was not compliant with the (N-1) dynamic security criterion." The Osmanca-Kurşunlu line, carrying 1,127 MW, tripped on overload, East and West lost synchronism, and the parallel lines opened within 1.9 seconds. The West faced a 21% deficit and the East a 42% surplus. Underfrequency relays shed about 4,800 MW between 49 and 48.4 Hz, but large thermal units tripped above the 47.5 Hz the grid code requires, and both islands collapsed. TEİAŞ restored from nine islands, took power from Bulgaria 18 minutes after the blackout, and resynchronized at Kayseri about 6.5 hours later with 80% of the grid energized ([ENTSO-E, pp.7-9](https://eepublicdownloads.blob.core.windows.net/public-cdn-container/clean-documents/SOC%20documents/Regional_Groups_Continental_Europe/20150921_Black_Out_Report_v10_w.pdf)).

Read that next to this guide and three US stories appear. Shoulder-season outages weakened a critical path, which is PJM's problem today. The control center lacked online contingency analysis, which echoes Wyoming's blind tools. And generators left earlier than the rules allow, as in Iberia and Elliott.

## Who Matters

| Actor | Role | Incentive and pressure |
|---|---|---|
| [[North American Electric Reliability Corporation\|NERC]] and six Regional Entities | Write and enforce standards, assess risk, run [[Electricity Information Sharing and Analysis Center\|E-ISAC]], for a system serving nearly 400 million people ([SOR Overview](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf)) | Warns on adequacy without power to fix it. Robb frames the core issue as supply and demand and warns of "national consequence events" |
| [[Federal Energy Regulatory Commission\|FERC]], chaired by [[Laura Swett]] | Approves and directs standards, co-leads event reviews. Maximum penalty was $1,584,648 per violation per day as of January 2025 ([Order 906](https://www.federalregister.gov/d/2025-00516)) | Holds bulk-system authority but only "peripheral" reach over adequacy |
| States | In the court's words, "bear the responsibility to plan for and avert reliability risks on an ongoing basis" ([Utility Dive](https://www.utilitydive.com/news/appeals-court-vacates-doe-emergency-order-michigan-power-plant/830189/)) | Own adequacy and distribution, and answer for bills |
| [[US Department of Energy\|DOE]] | [[Federal Power Act Section 202(c)\|202(c)]] orders, its 2025 adequacy report, rules under [[Executive Order 14421\|EO 14421]] | Wants plants kept open, and now faces a narrowed statute |
| [[Regional Transmission Organization\|RTOs]] and operators | Call procedures and manage outages | Judged on blackouts, not [[Uplift\|uplift]], so they lean toward over-commitment |
| Generators | Sell capacity and energy, and face performance charges | [[Winter Storm Elliott\|Elliott]] penalties were cut by about a third in settlement |
| Gas producers and pipelines | Supply the fuel for the largest generation source | No reliability regulator, and little exposure to an electric shortfall |
| Inverter plant owners | 531 Category 2 facilities identified for registration by May 15, 2026 ([SOR Overview](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf)) | New compliance cost, and [[Ride-Through\|ride-through]] retrofits |
| Data centers | The new regulated class, at 50 MW and 100 kV in NERC's standards | Protect their equipment first, and resist retail-level rules |
| Wires utilities | [[Distribution Reliability\|Distribution reliability]] and wildfire risk | Earn on capex, and carry tail liability |
| Rating agencies and insurers | [[Fitch Ratings\|Fitch]] moved [[Pacific Gas and Electric\|PG&E]] to negative outlook at BBB- on Sept. 16, and [[Southern California Edison\|SCE]] is BBB- at S&P with "nowhere to go in [[Investment Grade\|investment grade]]" ([Utility Dive](https://www.utilitydive.com/news/pge-needs-wildfire-policy-reform-to-manage-tail-risk-ceo-says/833845/); [Utility Dive](https://www.utilitydive.com/news/california-utilities-credit-downgrades-wildfire-liability-edison/826678/)). Insurers had paid $22.4 billion to LA fire survivors by the end of 2025 and hold [[Subrogation\|subrogation]] claims ([CEA report, p.16](https://www.cawildfirefund.com/sites/wildfire/files/documents/2026/sb-254-natcatresiliencyreport4-7-26.pdf)) | De facto reliability actors, since their reactions set the cost of grid capital |
| [[Electricity Subsector Coordinating Council\|ESCC]] and E-ISAC | Sector-government coordination and threat sharing. Fern was the first time the ESCC convened ahead of a winter storm ([Robb testimony](https://d1dth6e84htgma.cloudfront.net/03_17_2026_ENG_Testimony_Robb_90d31af898.pdf)) | Rely on voluntary sharing |
| Advocates and analysts | [[Grid Strategies]], Niskanen and [[Sierra Club]] on one side, DOE and much of the coal sector on the other | Read all of them with their sponsors in mind |

### Who pays whom

Each seam has a misaligned incentive.

- Gas to power: a gas producer bears little of an electric shortfall's cost, and contracts survive the crisis. A Texas court ordered [[CPS Energy]] in July 2026 to pay [[Energy Transfer]] more than $263 million for Uri gas, plus $119 million of interest and $9.3 million of fees, about $391 million in all ([Utility Dive](https://www.utilitydive.com/news/cps-energy-pay-around-400m-winter-storm-uri-gas/824589/)).
- Generator to generator: [[PJM Interconnection|PJM]]'s Non-Performance Charges go to resources that beat expectations, so the penalty is a transfer inside the [[Merit Order|supply stack]], not a refund to load.
- Operator to load: [[Conservative Operations|conservative commitment]] shows up as uplift, while the reliability benefit is spread and invisible. PJM's monitor says the Fern results "vindicated PJM's strategy" ([IMM Q2 2026 §4, p.2](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec4.pdf)), and [[Mon Power]]'s $145 million complaint is the view from the other side.
- DOE to everyone: a 202(c) order creates a cost with no market [[Signal Energy|signal]] behind it, and FERC allocates it afterward.
- Wildfire: customers fund the first layer and much of the fund, shareholders carry the capped risk, and when the cap looks weak, credit spreads pass the cost back to customers.

## Where the Money Is

| Flow | Amount | Payer and recipient | Date |
|---|---:|---|---|
| [[PJM Interconnection\|PJM]] Non-Performance Charges, [[Winter Storm Elliott\|Elliott]] | $1.80B, proposed settlement $1.2B | Under-performers to over-performers | Dec. 2022, settlement 2023 |
| PJM [[Uplift\|uplift]], Fern | $805M | Market participants to committed units | Jan. 24-Feb. 2, 2026 |
| [[Mon Power]] complaint, Fern | $145M claimed | Asks to recoup from PJM's market | Filed Oct. 6, 2026 |
| Campbell net cost | $303M after $344M of [[Midcontinent Independent System Operator\|MISO]] revenue | Recovery pending at [[Federal Energy Regulatory Commission\|FERC]] | Through Sept. 30, 2026 |
| [[Centralia Emergency Orders\|Centralia]] recovery plan | $19.9M plus $23M of repairs | Rejected as too broad | Oct. 2026 |
| Uri gas judgment | About $391M | [[CPS Energy]] to [[Energy Transfer]] | July 2026 |
| [[Southern California Edison\|SCE]] wildfire losses | $12.9B gross | Insurance, rates, fund, shareholders | Through Sept. 30, 2026 |
| Texas resiliency plans | $2.7B [[CenterPoint Energy\|CenterPoint]], $3B [[Oncor Electric Delivery\|Oncor]], $137M [[Entergy]] | Customers to utilities' [[Rate Base\|rate base]] | Approved by Aug. 2025 |
| [[Pacific Gas and Electric\|PG&E]] [[Undergrounding\|undergrounding]] plan | $16.6B | Customers, if approved | Oct. 2026 |

### Performance penalties

PJM's [[Capacity Performance]] rule is the sharpest reliability money in the US. For each five-minute [[Performance Assessment Interval]] (PAI):

$$
\text{Expected}_{i,t} = \text{[[Unforced Capacity|UCAP]]}_i \times \text{BR}_t
\qquad
\text{Charge}_{i,t} = \left(\text{Expected}_{i,t} - \text{Actual}_{i,t}\right) \times \text{Rate}
$$

$$
\text{Rate} = \frac{\text{[[Net Cost of New Entry|Net CONE]]} \times D}{30 \times 12}
$$

`UCAP` is the committed capacity in MW. `BR` is the [[Balancing Ratio|balancing ratio]]: actual generation and storage output, plus net imports and demand [[Bonus Performance Credit|bonus performance]], divided by all committed generation UCAP. `Net CONE` is in $/MW-day of [[Installed Capacity Rating|installed capacity]], `D` is days in the [[Delivery Year|delivery year]], 30 is the hours of full non-performance that forfeit a year of Net CONE, and 12 is intervals per hour. Rate comes out in $/MW per interval ([Manual 18 §8.4A, §9.1.10](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf); [Elliott report, pp.107, 116-117](https://www.pjm.com/-/media/DotCom/library/reports-notices/special-reports/2023/20230717-winter-storm-elliott-event-analysis-and-recommendation-report.pdf)).

A PAI needs one of two things. Either a [[Primary Reserve]] shortage plus a [[Maximum Generation Emergency Action|Maximum Generation Action]], [[Manual Load Dump Action|Manual Load Dump]] Warning or voltage warning, or a [[Deploy All Resources Action]], [[Voltage Reduction Action]], Manual Load Dump Action or [[Firm Load Shed|Load Shed]] Directive for the whole zone. Exempt MW cover approved outages and units PJM did not schedule.

**Worked example 9: Elliott's settlement.** PJM counted 277 five-minute intervals, or 23.1 hours (66 on Dec. 23, 211 on Dec. 24). The [[Regional Transmission Organization|RTO]] rate was $250.69, which implies Net CONE of about $247.26/MW-day and about $3,008 per MWh of shortfall. Average balancing ratios were 85.48% and 81.04%.

A 1,000 MW UCAP commitment producing nothing throughout owed:

$$
(66 \times 854.8 + 211 \times 810.4) \times \$250.69 = \$57.0 \text{ million}
$$

The stop-loss then was 1.5 × Net CONE × days × UCAP, or about $135.4 million here, so that unit used 42% of its annual limit in one weekend. PJM reports that no Capacity Performance resource needed the stop-loss, even counting a June 2022 event earlier in the same delivery year.

The fleet total was $1,799,604,549 across roughly 750 resources. That is 45% of the $3.97 billion paid in [[Reliability Pricing Model|RPM]] auction credits, and 83% of the $2.17 billion those under-performers had received. In the hour beginning 06:00 on Dec. 24, the final shortfall averaged 35,907 MW and charges averaged $7.73 million per interval, which is $215/MW-interval. That sits at the bottom of PJM's range of [[Locational Deliverability Area|LDA]] rates ($215.22 to $258.34), so I treat this tie as approximate. A settlement among PJM and 80 parties trimmed charges 31.7% to $1.2 billion and resolved 15 complaints ([Utility Dive, 2023-10-02](https://www.utilitydive.com/news/pjm-calpine-talen-winter-storm-elliott-penalties-settlement-agreement-ferc/695296/)).

Two rules have changed since. The rate now uses RTO Net CONE, $260.87/MW-interval for 2028/29, and the stop-loss is 1.5 times the [[Base Residual Auction|BRA]] clearing price rather than Net CONE ([Manual 18, pp.183, 205](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf); [[Capacity Markets and Resource Adequacy Field Guide]]).

### Uplift

Fern's uplift was $805 million over 10 days: $580.8 million balancing (72%), $123.4 million day-ahead (15%) and the rest [[Lost Opportunity Cost|lost opportunity cost]]. Fifty-one [[Commonwealth Edison|ComEd]] units totaling 6,568 MW ICAP took $247 million, 31% of the total, and ten other units took $272 million ([PJM IMM](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mic/2026/20260408/20260408-item-09---winter-storm-fern-analysis---imm.pdf)). The ComEd figure works out to about $3,761/MW-day over the event, or 11 times PJM's $329.17/MW-day capacity price for 2026/27 (my arithmetic, and the bases differ: ICAP against UCAP) ([PJM BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)). The event also ran $362/MWh average day-ahead [[Locational Marginal Pricing|LMP]], with northeast gas hubs above $100/[[Million British Thermal Units|MMBtu]] on Jan. 27.

That is the bill for [[Conservative Operations|conservative commitment]]. Mon Power says PJM's advance gas [[Security-Constrained Unit Commitment|unit commitment]] cost it $145 million and may have broken PJM's rules. PJM calls this "a fishing expedition without substance" and blames downed lines on Mon Power's own system, and independent generators want FERC to reject retroactive resettlement ([Utility Dive, 2026-10-27](https://www.utilitydive.com/news/pjm-ferc-mon-power-winter-storm-fern-complaint/872855/)).

### Scarcity and securitization

[[Electric Reliability Council of Texas|ERCOT]]'s price sat at $9,000/MWh by [[Public Utility Commission of Texas|PUCT]] order during Uri ([UT Austin](https://energy.utexas.edu/sites/default/files/UTAustin%20%282021%29%20EventsFebruary2021TexasBlackout%2020210714.pdf)). That is about twice the blended [[Value of Lost Load|VOLL]] above, on my arithmetic. Holding it nearly two days past need was alleged to create $16 billion of charges, and the legislature allowed about $5 billion of bonds, though those two figures rest on [Wikipedia](https://en.wikipedia.org/wiki/2021_Texas_power_crisis). Securitization remains the standard way to spread a shock: Virginia regulators approved another [[Dominion Energy|Dominion]] fuel securitization after Fern ([Utility Dive, 2026-10-07](https://www.utilitydive.com/news/virginia-regulators-approve-dominions-fuel-cost-recovery-securitization/832387/)).

### Emergency orders

Campbell is the best ledger. Net cost was $259 million through June 30 and $303 million through Sept. 30, after $344 million of MISO revenue ([Utility Dive, Sept. 2026](https://www.utilitydive.com/news/appeals-court-vacates-doe-emergency-order-michigan-power-plant/830189/); [Utility Dive, Oct. 2026](https://www.utilitydive.com/news/cms-energy-ceo-predicts-data-center-progress-after-midterms/873057/)). At 1,420 MW over 495 days that is about $431/MW-day, above PJM's capped capacity price (my arithmetic). CMS plans to ask FERC for all of it, and requests for the first three order periods are pending. [[Sierra Club]] put the first 13 orders at $235 million in March and about $583 million by early October, an advocate's running estimate ([Utility Dive, March](https://www.utilitydive.com/news/doe-202c-cost-235m-coal-sierra-club/815045/); [Utility Dive, October](https://www.utilitydive.com/news/ferc-transalta-202c-cost-recovery-centralia/832001/)).

FERC's approach so far is to allow recovery and police geography. It rejected [[TransAlta]]'s plan for Centralia because it reached [[California Independent System Operator|CAISO]] and [[Southwest Power Pool|SPP]], said costs belong to load-serving entities in the Northwest assessment area, and rejected the argument that a unit which has not run cannot recover. Centralia produced nothing this year through July.

### Wildfire

The figures below are at each filing's date.

| Company | Exposure | Who has paid |
|---|---|---|
| SCE | $12.9B cumulative losses through Sept. 30, 2026 | Insurance $2.8B, rates $3.6B, self-insurance and the fund $0.9B each, earnings $3.4B after tax ([Edison 10-Q](https://www.sec.gov/Archives/edgar/data/827052/000082705226000073/eix-20260930.htm)) |
| PG&E | Seeking $1.59B plus $314M for Kincade and Dixie after drawing about $674M from the fund | A Sept. 18, 2026 proposed decision would allow about $1.8B of $2.3B of mitigation costs and disallow about $477M ([PG&E 10-Q](https://www.sec.gov/Archives/edgar/data/1004980/000100498026000055/pcg-20260930.htm)) |
| [[PacifiCorp]] | $2,853M estimated losses, $2,281M paid, through June 30, 2026 | Selling Washington operations for $1.9B, citing liquidity and credit ([BHE 10-Q](https://www.sec.gov/Archives/edgar/data/1081316/000108131626000017/bhe-20260630.htm); [Utility Dive](https://www.utilitydive.com/news/pge-portland-general-pacificorp-washington-utility/812422/)) |
| [[Hawaiian Electric Industries\|Hawaiian Electric]] | $1.99B of a $4.04B Maui settlement | Four $479M installments, the first paid Apr. 10, 2026 ([HEI 10-Q](https://www.sec.gov/Archives/edgar/data/354707/000035470726000054/he-20260630.htm)) |
| [[Xcel Energy\|Xcel]] | $410M of Smokehouse Creek settlements, Texas AG suing. [[Marshall Fire]] $640M | Marshall: insurance over half, none from customers ([Xcel 10-Q](https://www.sec.gov/Archives/edgar/data/72903/000007290326000181/xel-20260930.htm); [Utility Dive](https://www.utilitydive.com/news/shareholder-earnings-shouldnt-be-default-source-for-wildfire-costs-brattl/801979/)) |

The SCE line needs care. The first four sources sum to $8.2 billion, leaving $4.7 billion, which matches $3.4 billion after tax at about 28%. So shareholders carried about 36% pre-tax. The $3.4 billion against the gross $12.9 billion gives a lower 26%, but it mixes bases. Customers feel it elsewhere too: the [[California Public Utilities Commission|CPUC]] raised SCE's 2026 self-insurance [[Revenue Requirement|revenue requirement]] from $274 million to $650 million, $5.2 billion of securitized bonds sit on bills, and [[California Senate Bill 254|SB 254]] excludes $2.9 billion of mitigation capex from equity rate base after $1.6 billion under [[California Assembly Bill 1054|AB 1054]].

### Resilience capex and the cost of capital

Texas's resiliency plans show how a commission prices this. CenterPoint asked for $5.75 billion, settled at $3.2 billion and got about $2.7 billion, 47% of the ask ([Utility Dive](https://www.utilitydive.com/news/texas-regulators-trim-approve-27b-centerpoint-system-resiliency-plan/758476/)). SCE plans $38-41 billion of capex for 2026-30 ([Utility Dive](https://www.utilitydive.com/news/wildfire-reform-sce-edison-international-earnings/873322/)). A CPUC commissioner put wildfire spending entering the three large California utilities' rate base since 2019 at about $40 billion ([Utility Dive](https://www.utilitydive.com/news/california-public-utilities-commission-return-equity-wildfires/808346/)).

Credit is a real customer cost. [[Patti Poppe|Poppe]] says PG&E's sub-[[Investment Grade|investment-grade]] debt since 2017 will cost customers an incremental $4 billion in interest, and Edison's CFO says elevated spreads could add $300 million over the life of SCE's 2027 bonds. Liability policy can also cut reliability spending directly: PG&E reduced planned 2027 capex 15% during a load-growth cycle.

## State of Play

Three shifts define 2024 to November 2026. Cold-weather performance measurably improved. Risk spread to all hours and shoulder months as load outran supply. And federal power expanded, then met a court. All figures are dated, and the final subsection lists what I could not confirm.

### NERC's outlook

- The 2025 LTRA, dated January 2026, finds 13 of 23 assessment areas facing adequacy challenges and calls the outlook "worsening" ([2025 LTRA, p.6](https://www.nerc.com/globalassets/our-work/assessments/nerc_ltra_2025.pdf)).
- High risk: [[Midcontinent Independent System Operator|MISO]] from 2028, [[PJM Interconnection|PJM]], [[Electric Reliability Council of Texas|ERCOT]] and [[Western Electricity Coordinating Council|WECC]]-Basin from 2029, and WECC-Northwest in the 2029 [[Probabilistic Assessment|ProbA]] year. Elevated: [[Southwest Power Pool|SPP]], Maritimes and New York from 2026, [[SERC Reliability Corporation|SERC]]-East from 2027, New England, Manitoba and Québec from 2029, and SaskPower in 2026-27.
- Ten-year summer peak growth is 224 GW, 69% above last year's 132 GW, and winter growth is 245 GW. Retirements total over 105 GW, about 10 GW less than a year earlier. Fossil capacity fell 21 GW in a year while on-peak battery, wind and solar rose 23 GW. Of nearly 900 transmission projects, at least 390 are delayed, and only 4% are interregional ties.
- The 2026 Summer Assessment found all areas adequate at normal peak. Elevated risk sits in New England, SaskPower and WECC-Northwest, plus Far West Texas. ERCOT is otherwise normal after a 12% rise in anticipated resources and a 4.5% cut in [[Net Load|net demand]]. The system added slightly more than 58 GW year on year, and some load forecasts came down for slow large-load completions ([NERC 2026 SRA](https://www.nerc.com/globalassets/our-work/assessments/nerc_sra_2026.pdf)).
- The 2026-27 Winter Assessment was not posted on Nov. 1, and the expected URL returned 404. Last year's came out Nov. 18 and showed [[Peak Demand|peak demand]] up 20 GW (2.5%) against 9.4 GW of added resources ([NERC 2025-26 WRA](https://www.nerc.com/globalassets/our-work/assessments/nerc_wra_2025.pdf)).

### System record

[[North American Electric Reliability Corporation|NERC]]'s five-year table has one headline: 2025 had no operator-initiated [[Firm Load Shed|load shed]] ([SOR Technical, Table 1.1](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_technical_assessment.pdf)). Its summary is that the system is reliable but "the margin for error continues to decrease while dependence on operational mitigations increases" ([SOR Overview, June 24, 2026](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf)).

| Year | [[Energy Emergency Alert\|EEA 3]] unserved energy (GWh) | Load-shed hours | Reported conventional capacity (MW) |
|---|---:|---:|---:|
| 2021 | 1,015.5 | 71 | 913,103 |
| 2022 | 96.2 | 56.5 | 926,302 |
| 2023 | 0 | 0 | 902,018 |
| 2024 | 0.1 | 0.4 | 896,430 |
| 2025 | 0 | 0 | 876,982 |

| Event | Peak generator outages | Firm load shed | Marker |
|---|---:|---|---|
| Uri, Feb. 2021, ERCOT | 35,300 MW | 20,000 MW ordered | 246 deaths per Texas DSHS |
| [[Winter Storm Elliott\|Elliott]], Dec. 2022, Eastern | 90,500 MW | Not confirmed in MW | 13% of Eastern capacity |
| Fern and Gianna, Jan. 2026, Eastern | 49,700 MW | None | 26 EEAs, two EEA 3 |
| Fern and Gianna, Jan. 2026, ERCOT | 19,420 MW | None | 45% below Uri (my arithmetic) |

Sources: [Utility Dive, 2026-09-11](https://www.utilitydive.com/news/unplanned-power-plant-outages-winter-weather-ferc-nerc/830141/); [UT Austin](https://energy.utexas.edu/sites/default/files/UTAustin%20%282021%29%20EventsFebruary2021TexasBlackout%2020210714.pdf); [Robb testimony](https://d1dth6e84htgma.cloudfront.net/03_17_2026_ENG_Testimony_Robb_90d31af898.pdf).

### Operations in 2026

- Fern: the [[Federal Energy Regulatory Commission|FERC]]-NERC report of Sept. 10 says the bulk system performed well and credits prior recommendations and [[Federal Power Act Section 202(c)|202(c)]] orders. It names further gas buildout, [[Gas-Electric Coordination|gas-electric coordination]] and load forecasting as next steps ([T&D World](https://www.tdworld.com/reliability-and-resiliency/news/55407322/ferc-nerc-review-finds-bulk-power-system-improvements-during-winter-2026-arctic-cold-period)). MISO imported up to 9 GW, and Florida flowed in both directions ([Utility Dive, 2026-09-11](https://www.utilitydive.com/news/unplanned-power-plant-outages-winter-weather-ferc-nerc/830141/)).
- Fern's fuel story: [[Henry Hub]] near $8.15 on Jan. 22, a record 360 Bcf storage draw in the week ended Jan. 30, coal at 21% of generation, and petroleum leading New England's mix at almost 8.0 GW ([EIA](https://www.eia.gov/todayinenergy/detail.php?id=67046); [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67124); [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67084); [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67104)).
- Summer: [[Energy Information Administration|EIA]]'s hourly data show records in PJM (162.6 GW, July 2), ERCOT (91.1 GW, July 22) and SWPP (58.0 GW, July 27), in what it calls the hottest summer on record nationally ([EIA](https://www.eia.gov/todayinenergy/detail.php?id=68305)). ERCOT's peak came at 6 p.m. with gas at 48% and solar at 32% ([EIA](https://www.eia.gov/todayinenergy/detail.php?id=67906)).
- PJM's year: Hot Weather Alert in April, recalled equipment in May, about 3,900 MW of load off the grid in July, two bouts of heat in September, and emergency procedures in October. PJM activated [[Demand Response|demand response]] on nine days in 2026, and on 15 days across 2025-26 against eight in 2015-24 ([PJM, 2026-10-15](https://insidelines.pjm.com/providing-reliable-electricity-in-a-new-reality/)).
- May 19: [[US Department of Energy|DOE]] let PJM curtail data centers with backup generation as a last resort, with more than 40 GW expected on [[Planned Outage|planned outage]] ([Utility Dive](https://www.utilitydive.com/news/pjm-doe-emergency-order-curtail-data-centers/820571/)). PJM has not used that authority. The October version, Order 202-26-50, ran Oct. 13-16 ([DOE](https://www.energy.gov/documents/doe-order-no-202-26-50)).
- California: six [[Restricted Maintenance Operations]] notices and no Flex Alerts as of Oct. 9, with demand near 46,000 MW on Oct. 5. Shutoffs reached a 35,000-customer area for [[San Diego Gas & Electric|SDG&E]], and [[Pacific Gas and Electric|PG&E]] targeted up to 12,200 customers across 17 counties ([Utility Dive, 2026-10-13](https://www.utilitydive.com/news/california-iso-planned-shutoffs-heat-wave-wind/832865/)).

### Section 202(c)

*[[Michigan v. Department of Energy|Michigan v. DOE]]* (D.C. Cir. No. 25-1159, argued May 15, decided Sept. 11, 2026) holds that Section 202(c) "is best read to apply where the Department identifies a risk of substantial harm from inadequate electricity supply that calls for immediate action by DOE in particular, as opposed to by the states." DOE's long-term adequacy rationale "falls even farther outside the meaning of 'emergency.'" The court vacated only the first [[J.H. Campbell Emergency Orders|Campbell order]], noting [[Vacatur|vacatur]] "will not be disruptive because the Order under review has already expired" ([opinion](https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159-2192454.pdf)). Challenges to extension orders are in [[Abeyance|abeyance]] ([ArentFox Schiff](https://www.afslaw.com/perspectives/energy-cleantech-counsel/dc-circuit-decision-emphasizes-limits-does-emergency-grid)).

The [[Stay-Open Order|stay-open orders]] continue. I read these end dates in each order.

| Plant | Order | Runs through |
|---|---|---|
| J.H. Campbell | [202-26-39](https://www.energy.gov/documents/doe-order-no-202-26-39) | Nov. 14, 2026 |
| [[Eddystone Emergency Orders\|Eddystone]] 3 and 4 | [202-26-40](https://www.energy.gov/documents/doe-order-no-202-26-40) | Nov. 20 |
| Stanton | [202-26-42](https://www.energy.gov/documents/doe-order-no-202-26-42) | Nov. 30 |
| [[Centralia Emergency Orders\|Centralia]] | [202-26-44](https://www.energy.gov/documents/doe-order-no-202-26-44) | Dec. 11 |
| [[Schahfer Emergency Orders\|Schahfer]] | [202-26-46](https://www.energy.gov/documents/doe-order-no-202-26-46) | Dec. 18 |
| [[Culley 2 Emergency Orders\|F.B. Culley]] | [202-26-47](https://www.energy.gov/documents/doe-order-no-202-26-47) | Dec. 18 |
| [[Craig 1 Emergency Orders\|Craig 1]] | [202-26-49](https://www.energy.gov/documents/doe-order-no-202-26-49) | Dec. 25 |

A text search of orders 202-26-44 through -50 finds no mention of the case name, the docket number or "[[US Court of Appeals for the D.C. Circuit|D.C. Circuit]]." The Campbell renewal is widely treated as the first test, but those orders are already a partial answer. My read is that DOE is treating the ruling as narrow and will make challengers litigate plant by plant. See the [[Regulation and Institutions Field Guide]] for the legal detail, including the [[US Court of Appeals for the Ninth Circuit|Ninth Circuit]] Centralia case. DOE issued twenty 202(c) orders during Fern, 15 of them first-ever backup generation authorities at [[Large Load|large loads]], and none of those was used ([Robb testimony](https://d1dth6e84htgma.cloudfront.net/03_17_2026_ENG_Testimony_Robb_90d31af898.pdf); [Utility Dive](https://www.utilitydive.com/news/unplanned-power-plant-outages-winter-weather-ferc-nerc/830141/)).

Plants under orders have also run less. Five of them generated 1.5 million MWh in Q1 2026, down 65% from 4.3 million a year earlier, and two produced nothing in the quarter ([Utility Dive, June 2026](https://www.utilitydive.com/news/doe-202c-power-plants-centralia-campbell-schahfer/822062/)).

### Large loads and inverters

- FERC ordered NERC on July 16 (RD26-7) to file [[Computational Load|computational load standards]] by Dec. 31, with a work plan for later phases due in March 2027 ([POWER](https://www.powermag.com/ferc-orders-mandatory-nerc-reliability-standards-for-data-center-and-other-computational-loads/); [NERC LLAP Q3](https://www.nerc.com/globalassets/initiatives/large-loads-action-plan/llap-quarterly-update-q3-2026.pdf)).
- NERC raised its thresholds from 20 MW and 60 kV to 50 MW and 100 kV. The package passed final ballot in October, and the board adopted it Oct. 26, weeks ahead of the planned December date ([Utility Dive, updated Oct. 27](https://www.utilitydive.com/news/reliability-standards-ai-data-centers-crypto-miners-pass-final-nerc-ba/833094/)).
- Nothing binds yet. [[NERC Standard CLO-001-1|CLO-001-1]] takes effect the first day of the first calendar quarter after approval, with first requirements six months later and a nine-month phase-in, and [[NERC Standard CLO-002-1|CLO-002-1]] phases in over 12 months ([CLO-001 plan](https://www.nerc.com/globalassets/standards/projects/2026-02/final-ballots/project-2026-02-computational-loads-clo-001-1-implementation-plan-final-clean.pdf); [CLO-002 plan](https://www.nerc.com/globalassets/standards/projects/2026-02/final-ballots/project-2026-02-computational-loads-clo-002-1-implementation-plan-final-clean.pdf)).
- The package requires modeling data on [[Ride-Through|ride-through]] but sets no industry-wide minimum ([POWER](https://www.powermag.com/nerc-reliability-standards-for-data-centers-and-crypto-loads-pass-final-ballot-advance-to-board-review/)). A separate project was approved Oct. 21 ([RTO Insider](https://www.rtoinsider.com/149147-nerc-standards-committee-approves-large-load-project/), lead only).
- Texas moved first. The [[Public Utility Commission|PUC]] approved [[NOGRR282]] on July 9, effective Aug. 1. A load that fails a qualifying event goes "on the clock": root cause in 90 days, plan in 90 more, implementation in 180. ERCOT can order a load disconnected for imminent risk ([Utility Dive](https://www.utilitydive.com/news/texas-puc-approves-ride-through-rules-data-centers/825051/); [POWER](https://www.powermag.com/3-gw-off-pjm-again-what-nercs-2024-investigation-already-told-us/)).
- PJM introduced ride-through standards for new and existing large loads on Sept. 8 and plans to file proposed solutions in November ([PJM](https://insidelines.pjm.com/reliability-standards-to-manage-large-load-disconnection-events-proposed-by-pjm/)).
- Inverters: 2025 had no widespread [[Common-Mode Tripping|common-mode tripping]], but 1,132 MW went off on [[Sub-Synchronous Oscillation|sub-synchronous oscillation]] protection, a failure not previously seen at that size. ERCOT requires new batteries with [[Interconnection|interconnection]] agreements dated on or after Apr. 1, 2026 to show [[Grid-Forming Inverter|grid-forming capability]] ([SOR Overview](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf)).

### Security

- [[Executive Order 14421|EO 14421]], published Aug. 31, 2026, declares a national emergency over the [[Bulk Power System|bulk power system]] ([Federal Register](https://www.federalregister.gov/d/2026-17843)). It prepares to block some foreign-made transformers, batteries, inverters and software and gives DOE 120 days for rules, about Dec. 24 counted from the Aug. 26 signing ([Utility Dive](https://www.utilitydive.com/news/trump-declares-emergency-moves-to-block-some-foreign-made-equipment-from-g/828959/)).
- The Fifth Circuit upheld Texas's [[Texas Lone Star Infrastructure Protection Act|Lone Star Infrastructure Protection Act]] against a Chinese-linked developer in October ([Utility Dive](https://www.utilitydive.com/news/chinese-linked-solar-developer-loses-appeal-to-connect-to-texas-grid/873178/)).
- After the US and Israel went to war with Iran on Feb. 28, a [[Cybersecurity and Infrastructure Security Agency|CISA]], NSA and DOE advisory said Iranian-affiliated actors disrupted US programmable logic controllers, without naming sectors ([Utility Dive, Apr. 8](https://www.utilitydive.com/news/nerc-cisa-iran-war-cyber-hacking/816914/)).
- [[GridEx VIII]] flagged drones: utilities can engage them only "after they are safely on the ground" ([Utility Dive, Mar. 5](https://www.utilitydive.com/news/utilities-power-grid-drone-attacks-nerc-iran/813873/)).
- Distribution transformer backlogs ran a year or more, about twice the historical norm, in April ([Utility Dive](https://www.utilitydive.com/news/what-does-trumps-wartime-powers-flex-mean-for-the-transformer-shortage/818159/)).

### Wildfire

- California's session closed with no change to the liability framework. [[Gavin Newsom|Newsom]]'s bid to amend [[California Senate Bill 492|SB 492]] failed, and a Sept. 1 special session held no vote. [[Robert Rivas|Speaker Rivas]] said the proposal "does not yet deliver the relief, accountability or meaningful reform" ([Utility Dive](https://www.utilitydive.com/news/wildfire-costs-california-legislature-solar/829295/)).
- Edison's CEO still speaks of getting a bill to the governor by a "constitutional deadline of November 15," and says the effort continues in 2027 if not ([Utility Dive, 2026-10-30](https://www.utilitydive.com/news/wildfire-reform-sce-edison-international-earnings/873322/)).
- PG&E announced a strategic review on Sept. 2, cut 2027 capex from $13.4 billion to $11.4 billion and withdrew its 2028-2030 forecast ([PG&E 10-Q](https://www.sec.gov/Archives/edgar/data/1004980/000100498026000055/pcg-20260930.htm)).
- Eaton killed 19 people and destroyed nearly 9,500 structures ([Energy Institute at Haas](https://energyathaas.wordpress.com/2026/08/24/who-should-pay-for-utility-ignited-wildfires/)). About 2,000 lawsuits are pending, and bellwethers are set for January, May and September 2027, with [[Southern California Edison|SCE]] moving to shift January to June ([Edison 10-Q](https://www.sec.gov/Archives/edgar/data/827052/000082705226000073/eix-20260930.htm)).
- The Earthquake Authority's Apr. 7 report laid out options that include a constitutional amendment ending [[Inverse Condemnation|inverse condemnation]] for utility-caused fires, damage limits and a state backstop ([CEA report, pp.8-9](https://www.cawildfirefund.com/sites/wildfire/files/documents/2026/sb-254-natcatresiliencyreport4-7-26.pdf)).
- Oregon's Court of Appeals reversed the *James* Phase I liability verdict against [[PacifiCorp]] on Apr. 8, and plaintiffs have appealed ([BHE 10-Q](https://www.sec.gov/Archives/edgar/data/1081316/000108131626000017/bhe-20260630.htm)).

### What I could not confirm

WebSearch ran out during this pass, and ferc.gov and sec.gov refused automated access. So the 10-Q figures rest on the research pass that read them at the source, and I cross-checked the Eaton lines against Utility Dive. FERC-NERC findings come through trade press.

- FERC-NERC final reports on Uri, Elliott and Fern were not read. A figure of 3,000-plus generators and nearly 17,000 outage events appeared only in a search snippet, so I left it out.
- Firm load shed by [[Tennessee Valley Authority|TVA]] and [[Duke Energy|Duke]] in Elliott is unconfirmed in MW. So is FERC's approval of the $1.2 billion Elliott settlement.
- PJM's July 2 peak conflicts: EIA shows 162.6 GW, PJM reports a preliminary "approximately 168,000 MW," and PJM's 2006 record is 165,563 MW ([Utility Dive](https://www.utilitydive.com/news/heat-wave-tests-power-grid-pjm-anticipates-new-record/824329/)). PJM's monitor uses 158,005 MW excluding exports. The metering bases likely differ, and I could not resolve it. EIA also dates ERCOT's prior 85.5 GW record to both Aug. 10, 2023 and Aug. 20, 2024.
- Whether anyone sought rehearing or en banc review in *Michigan v. DOE* is unconfirmed. I found no report of a petition, and the 45-day window ran to about Oct. 26 absent an extension.
- I read [[NERC Standard EOP-012-3|EOP-012]]-2, not -3, and could not open [[Generating Availability Data System|GADS]] Appendix F. [[Forced Outage Rate|WEFOR]]'s denominator is therefore from background, supported by the arithmetic above.
- [[NERC Standard PRC-030-1|PRC-030-1]]'s FERC status is not shown in the text I read.
- NERC's 2026 budget and assessment formula, FERC's 2026 penalty maximum, and whether the Cybersecurity Information Sharing Act was renewed after it lapsed in October 2025 are all unconfirmed.
- [[Pedro Pizarro|Pizarro]]'s Nov. 15 deadline rests on his remark, and PG&E's filing says the session has ended.
- FERC's November and December open meeting dates, and the trigger conditions for [[California Senate Bill 254|SB 254]]'s Continuation Account, were not found.
- Perspectives from Haas, [[Lawrence Berkeley National Laboratory|LBNL]] and [[RMI]] on these debates are thinner here than they should be. This is a primary-document and trade-press guide, and no scholarly search was run.

## Live Debates

### 1. Are NERC's warnings overstated?

The case for yes. [[Grid Strategies]], writing for [[Earthjustice]], [[Natural Resources Defense Council|NRDC]], [[Sierra Club]] and [[Environmental Defense Fund|EDF]], calls the LTRA "too pessimistic" because it counts only high-certainty generation, assumes low transfers and takes high demand ([Utility Dive, 2026-03-10](https://www.utilitydive.com/news/nerc-overstates-reliability-risks-in-long-term-assessment-grid-strategies/814292/)). For seven years, it says, [[North American Electric Reliability Corporation|NERC]]'s future "certain" capacity has fallen in projection while later assessments show increases. Adding queue resources lifts [[Midcontinent Independent System Operator|MISO]] from just under 130 GW to over 152 GW for summer 2026 ([Grid Strategies, 2026-07-01](https://gridstrategiesllc.com/wp-content/uploads/NERC-2026-SRA-Review_260701.pdf)). NERC itself reclassified MISO in June 2025 after a "data mismatch" ([Utility Dive](https://www.utilitydive.com/news/nerc-reclassifies-miso-reliability-risk-data-error/751015/)).

The case for no. NERC says it applied published criteria, and observed data point its way: [[Forced Outage Rate|WEFOR]] at 9.2%, conventional capacity down 36 GW since 2021, and two [[Energy Emergency Alert|EEA]] 3s in Fern.

NERC's own text concedes part of the argument, noting that slower large-load projects "can shrink the energy shortfalls." My read: treat the LTRA as a useful no-further-action case rather than a forecast. Grid Strategies is right that "certain" capacity understates additions. NERC is right that [[Installed Capacity Rating|nameplate]] additions do not supply the same services. Realized WEFOR and EEA counts settle more than either headline does.

### 2. Is DOE's adequacy report credible?

[[US Department of Energy|DOE]] projects [[Loss of Load Hours|LOLH]] rising from 8.1 hours to 817.7 by 2030 with closures, and 269.9 with none. It says 104 GW retires and 209 GW arrives, only 22 GW of it firm, and every region except [[ISO New England|ISO-NE]] and NYISO fails ([DOE, pp.1-7](https://www.energy.gov/sites/default/files/2025-07/DOE%20Final%20EO%20Report%20%28FINAL%20JULY%207%29.pdf)).

Critics say it likely exaggerates ([Utility Dive, 2025-07-08](https://www.utilitydive.com/news/load-growth-plant-retirements-blackouts-doe/752408/)). The structural points are in DOE's own text. It counted only Tier 1 additions, chose a [[Deterministic Simulation|deterministic approach]] "for transparency," and said it "could benefit greatly from the in-depth engineering assessments" done regionally. A scale check: DOE's [[PJM Interconnection|PJM]] closure case is 430 LOLH in 2030 and NERC's probabilistic PJM result is 9.97 in 2029. They differ in year, load and method, so this is not like for like, but a 43-fold spread shows how assumption-driven the headline is. I did not read a strong independent technical critique, which is a gap in this guide.

### 3. Is 202(c) a reliability tool or a subsidy?

The case for a tool. NERC's Moura called the orders "a blunt instrument used as a last resort" that "certainly helped," though "some are helpful, some maybe not" ([Utility Dive, 2026-02-20](https://www.utilitydive.com/news/doe-emergency-power-plant-orders-grid-reliability-nerc-ferc/812660/)). [[Federal Energy Regulatory Commission|FERC]] and NERC credited them in Fern, and Robb says PJM and other operators reported material contributions. DOE says Campbell ran above 650 MW daily during the storm ([DOE](https://www.energy.gov/articles/energy-secretary-prevents-closure-coal-plant-provided-essential-power-during-winter-storm)).

The case for a subsidy. The court said DOE's reading "invites frequent federal interventions that are unsupported by the statute and threaten the stability of the energy market," and that "the federal government generally lacks statutory authority to address long-term reliability risks." Niskanen and Grid Strategies say ordered coal units "provided minimal support" ([Niskanen, 2026-03-25](https://www.niskanencenter.org/wp-content/uploads/2026/03/Niskanen-Grid-Strategies-Fern-Report.pdf)). Output fell 65% at five plants, and [[Centralia Emergency Orders|Centralia]] ran zero through July.

The distinction that matters is between orders during an event, such as Fern dispatch, and multi-year retirement deferrals. The ruling's logic targets the second. My read: the law is close to settled for planning-horizon deferrals and open for genuine event dispatch, and I expect DOE to rewrite its findings to look immediate rather than stop.

### 4. What did Fern prove about resource types?

Thermal: gas, coal and nuclear supplied most generation, and coal reached 21%. NERC adds that batteries are "not a complete solution for events like major winter storms" ([SOR Overview](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf)).

Diversity: across [[Southwest Power Pool|SPP]], MISO and PJM, gas ran 51,986 MW below accredited capacity (69% of expected), coal 6,939 MW below (92%), and wind 18,117 MW above (202%) ([Niskanen](https://www.niskanencenter.org/wp-content/uploads/2026/03/Niskanen-Grid-Strategies-Fern-Report.pdf)). That is an advocacy paper, and the same table shows PJM wind at 45% and MISO solar at 44% of expected. Its PJM basis also mixes [[Energy Information Administration|EIA]] and accreditation data.

Interregional: MISO's 9 GW of imports argue for transfers, yet FERC's February report to Congress declined to recommend a transfer capability requirement (as reported by Niskanen).

My read: Fern proves less than any camp claims. Every resource class disappointed somewhere, and one storm that came in warmer than forecast is weak evidence about the system's limit. The useful number is the gas gap against accreditation, which dwarfs any [[Planning Reserve Margin|reserve margin]] dispute if it holds up.

### 5. Gas and electric: steel, rules, data or accreditation?

- Steel: FERC and NERC list further gas buildout as an opportunity.
- Data: NYU, WSU and Penn State researchers argue "more steel" is not the first answer, because modelers lack the data to know ([Utility Dive op-ed, 2026-03-30](https://www.utilitydive.com/news/better-data-pipelines-gas-electric-coordination/812084/)).
- Market timing: PJM names "gas/electric market misalignment resulting in [[Advance Commitment|advance commitment]] prior to the day ahead" as a Fern challenge ([PJM OC](https://www.pjm.com/-/media/DotCom/committees-groups/committees/oc/2026/20260205/20260205-item-03---cold-weather-update.pdf)).
- Accreditation: PJM's monitor says a [[Capacity Performance|Capacity Performance resource]] today can have only [[Interruptible Transportation|interruptible gas]], or 24 hours of fuel, or a 96-hour minimum run time. It wants units able to start within parameters or online during alerts ([PJM IMM](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mic/2026/20260408/20260408-item-09---winter-storm-fern-analysis---imm.pdf)). It also calls [[Performance Assessment Interval|PAI]] incentives "ineffective, inefficient, risky, and disruptive" ([IMM Q2 2026 §4](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec4.pdf)).

My read: the monitor credits [[Conservative Operations|conservative operations]] for Fern's 83% fall in PJM fuel outages, so operations and coordination moved first. Its product-definition point looks the most actionable, because it sits inside a tariff FERC can change. Hardware comes next, and that is where 18,000 MW of equipment outages say the work remains.

### 6. Who pays for wildfire?

Utilities and investors want a durable liquidity source and a "true shareholder liability cap ... not connected to the [[Wildfire Fund]]" ([Utility Dive](https://www.utilitydive.com/news/wildfire-reform-sce-edison-international-earnings/873322/)). [[The Brattle Group|Brattle]] argues that defaulting to shareholders assumes unlimited mitigation leeway, when regulators limit budgets and risk cannot be eliminated ([Utility Dive, 2025-10-06](https://www.utilitydive.com/news/shareholder-earnings-shouldnt-be-default-source-for-wildfire-costs-brattl/801979/)).

Survivors, insurers and localities defend [[California Senate Bill 492|SB 492]] as written, which preserves claims and caps no damages ([Utility Dive](https://www.utilitydive.com/news/wildfire-costs-california-legislature-solar/829295/)). An analyst warned "utilities are tapped out," yet customers' capacity is also waning. Eaton and [[Palisades Restart|Palisades]] insurance claims of $20.4 billion exceed the $18 billion fund addition ([Utility Dive, 2025-10-06](https://www.utilitydive.com/news/shareholder-earnings-shouldnt-be-default-source-for-wildfire-costs-brattl/801979/)).

My read: this is the most consequential debate in the near term. Without reform, costs arrive through credit spreads, which customers pay anyway, so "no action" is not free for ratepayers. [[Pacific Gas and Electric|PG&E]]'s $2 billion capex cut shows the same pressure reaching grid investment.

### 7. Can operators regulate data centers?

Yes: PJM wants enforceable [[Ride-Through|ride-through]] for new and existing [[Large Load|large loads]], and the [[Public Utility Commission of Texas|Texas PUC]] says excursion risks grow with each new load.

No, or not this way: the [[Data Center Coalition]] says the [[Public Utility Commission|PUC]] lacks authority over retail customers, "a category of entity that the Legislature deliberately excluded from [[Electric Reliability Council of Texas|ERCOT]]'s authority." [[Texas Industrial Energy Consumers]] makes similar arguments ([Utility Dive](https://www.utilitydive.com/news/texas-puc-approves-ride-through-rules-data-centers/825051/)). FERC hit the same wall on Oct. 9 when it rejected PJM's interim curtailment service because provisions "appear to dictate which retail customers taking retail service will be curtailed" ([197 FERC ¶ 61,019](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9207/20261009-er26-3515-000.pdf)).

My read: the engineering case is settled, and the fight is over who can bind a retail customer. NERC's route through registration may be the cleanest, which makes the 50 MW and 100 kV thresholds worth watching.

### 8. How broad should security rules be?

After Moore County, where a substation attack cut power to about 45,000 customers, FERC told NERC to review [[NERC Standard CIP-014-3|CIP-014]] ([Utility Dive, 2022-12-16](https://www.utilitydive.com/news/substation-attacks-ferc-nerc-physical-security-grid-duke-pge/638948/)). NERC found no evidence that expanding applicability would identify more critical substations ([Utility Dive, 2023-04-17](https://www.utilitydive.com/news/nerc-physical-security-rules-critical-substations-duke-puget-sound-energy-attacks/647779/)).

On cyber, [[FERC Order 918|Order 918]] rests on the aggregate risk of coordinated attacks on low-impact sites. A Black & Veatch practitioner notes that "low impact" is "a reliability term, not a security risk rating" ([Utility Dive op-ed](https://www.utilitydive.com/news/when-low-impact-doesnt-mean-low-risk-cyber-nerc/819730/)).

On equipment, the White House cites "undue risk of sabotage," manufacturers want clarity on software origin, and China holds 80% or more of production of some equipment ([Utility Dive](https://www.utilitydive.com/news/trump-declares-emergency-moves-to-block-some-foreign-made-equipment-from-g/828959/)). Banning equipment during a [[Transformer Lead Time|transformer shortage]] trades one reliability risk for another, and I found no published estimate of that trade-off.

## What Practitioners Watch

If I could track only five things: [[PJM Interconnection|PJM]] outages against load in shoulder weeks, conventional [[Forced Outage Rate|WEFOR]], [[Computational Load|data center load]]-loss events, the wording of the Campbell renewal, and California utility ratings and spreads. Winter 2026-27's most informative test would be a cold spell during high outage levels, with [[Uplift|uplift]] watched alongside the reliability result.

### Calendar

| Date | Event | Why it matters |
|---|---|---|
| November 2026 | [[North American Electric Reliability Corporation\|NERC]] 2026-27 Winter Assessment, expected | Last year's came Nov. 18 |
| November 2026 | PJM's large-[[Load Ride-Through\|load ride-through]] filing, planned | First [[Regional Transmission Organization\|RTO]]-wide test of binding existing loads |
| Nov. 14 | [[J.H. Campbell Emergency Orders\|Campbell order]] ends | First Campbell renewal decision since the ruling |
| Nov. 15 | [[Pedro Pizarro\|Pizarro]]'s cited California deadline | Last chance for 2026 reform, if the date binds |
| Nov. 16 | PJM, NYISO and [[ISO New England\|ISO-NE]] show-cause responses due | [[Large Load Interconnection\|Large-load interconnection]] and [[Ride-Through\|ride-through]] ([196 FERC ¶ 61,214](https://www.pjm.com/-/media/DotCom/documents/ferc/orders/2026/20260921-el26-67-001.pdf)) |
| Nov. 20, Nov. 30 | [[Eddystone Emergency Orders\|Eddystone]] and Stanton orders end | |
| Dec. 9-15 | PJM 2029/30 [[Capacity Market\|capacity auction]] | Reserve shortfall measure, results Dec. 22 ([PJM schedule](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.pdf)) |
| Dec. 11, 18, 25 | [[Centralia Emergency Orders\|Centralia]], [[Schahfer Emergency Orders\|Schahfer]], Culley and Craig orders end | |
| About Dec. 24 | [[US Department of Energy\|DOE]] rules under [[Executive Order 14421\|EO 14421]] | My count, 120 days from signing |
| Dec. 31 | NERC's filing deadline on computational loads | Could file early |
| Dec. 2026 to Jan. 2027 | NERC 2026 LTRA, expected | Past editions came in those months |
| Jan., May, Sept. 2027 | Eaton bellwether trials | [[Southern California Edison\|SCE]] has moved to shift January to June |
| Mar. 1, 2027 | [[Reliability Backstop Procurement\|PJM backstop]] window opens, as proposed | Amended filing, not yet approved ([PJM](https://insidelines.pjm.com/pjm-files-amended-reliability-backstop-proposal/)) |
| March 2027 | NERC work plan on later computational load phases | Likely route to ride-through |
| About Nov. 2027 | GridEx IX, by my count | Biennial exercise |
| By Dec. 31, 2028 | [[Wildfire Fund]] administrator's determination under [[California Senate Bill 254\|SB 254]] | Fund capacity ([Edison 10-K](https://www.sec.gov/Archives/edgar/data/827052/000082705226000012/eix-20251231.htm)) |

Pending with no date found: [[Federal Energy Regulatory Commission|FERC]] action on the computational load standards and [[NERC Standard PRC-029-2|PRC-029-2]], the [[Mon Power]] complaint, and the *James* appeal.

### Recurring data

| Release | Usual timing | What to pull |
|---|---|---|
| [NERC Summer Assessment](https://www.nerc.com/globalassets/our-work/assessments/nerc_sra_2026.pdf) | May | Elevated areas, [[Anticipated Reserve Margin\|ARM]] against [[Reference Margin Level\|reference margin]], MW added |
| [NERC State of Reliability](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf) | June | WEFOR by fuel, [[Energy Emergency Alert\|EEA 3]] table, load-loss events |
| [NERC Winter Assessment](https://www.nerc.com/globalassets/our-work/assessments/nerc_wra_2025.pdf) | November | Demand against resource growth, gas risks |
| [NERC LTRA](https://www.nerc.com/globalassets/our-work/assessments/nerc_ltra_2025.pdf) | December or January | Risk table, [[Probabilistic Assessment\|ProbA]] tables, Tier 1 and 2 changes |
| [EIA Tables 11.1 and 11.2](https://www.eia.gov/electricity/annual/html/epa_11_01.html) | Annual | [[System Average Interruption Duration Index\|SAIDI]] with and without major events, by state |
| [EIA Hourly Grid Monitor recaps](https://www.eia.gov/todayinenergy/detail.php?id=68305) | Real time and seasonal | Peaks by RTO |
| FERC reliability conference ([AD26-8 notice](https://www.govinfo.gov/content/pkg/FR-2026-10-20/html/2026-21435.htm)) | Oct. 21 in 2026 | Prefiled statements |
| Utility 10-Qs | Quarterly | Wildfire loss tables, fund receivables |

### Leading signals

- Operator ladders. PJM's escalation from Hot or Cold Weather Alert through Capacity Advisory, [[Maintenance Outage Recall]] and [[Maximum Generation Emergency Alert|Maximum Generation Alert]] to [[Pre-Emergency Load Management Reduction|Pre-Emergency Load Management]] is the clearest public gauge ([PJM](https://insidelines.pjm.com/operations-update-extends-maximum-generation-alert-calls-on-demand-response/)). Note the month as well as the step. [[California Independent System Operator|CAISO]]'s Grid Emergencies History Report logs [[Restricted Maintenance Operations]], Flex Alerts and EEAs ([Utility Dive](https://www.utilitydive.com/news/california-iso-planned-shutoffs-heat-wave-wind/832865/)).
- Outage rate against load. PJM's event rates were 10.06% in the first January cold wave and 13.26% in the second ([PJM OC](https://www.pjm.com/-/media/DotCom/committees-groups/committees/oc/2026/20260205/20260205-item-03---cold-weather-update.pdf)).
- [[Long-Term Load Forecast|Load forecast]] error. PJM ran about 8% under on [[Winter Storm Elliott|Elliott]] and over-forecast Fern. FERC and NERC both list better forecasting as a recommendation.
- Gas. [[Energy Information Administration|EIA]] weekly storage, [[Henry Hub]], and basis at Northeast and Midwest delivered points. New England also watches stored fuel.
- Hydro. Washington's snow water equivalent was 52% of normal on Apr. 1, 2026 ([NERC 2026 SRA](https://www.nerc.com/globalassets/our-work/assessments/nerc_sra_2026.pdf)).
- [[Federal Power Act Section 202(c)|202(c)]]. DOE's findings language at each renewal, and any stay request. POWER keeps a running [log](https://www.powermag.com/doe-has-issued-more-than-40-section-202c-emergency-orders-since-may-2025-heres-an-updated-log).
- [[Large Load|Large loads]]. Count events above 1,000 MW. NERC must also give FERC aggregated Level 3 responses under Rule 810.
- Wildfire finance. Rating actions, spreads, fund receivable growth and [[Utility Disconnection|shutoff]] customer counts.
- Supply chain. Distribution transformer lead times and the EO 14421 rules.

## Common Misconceptions

- **"Blackouts come from too few power plants."** Upstream supply was about 2.5% of 2024 outage minutes and 8.3% of 2025's. Fern's roughly one million affected people were on distribution.
- **"Outage hours are trending worse every year."** 2024's 11 hours was a hurricane spike. [[System Average Interruption Duration Index|SAIDI]] without major events has stayed at 116-132 minutes since 2015, and 2025 fell to 4.5 hours all-in.
- **"High Risk means blackouts are expected."** It means a modeled metric crossed a threshold in a base case. [[Laura Swett|Swett]]'s gloss: "not a forecast of failure but a call to action."
- **"A healthy [[Planning Reserve Margin|reserve margin]] means low risk."** [[Western Electricity Coordinating Council|WECC]]-Basin clears its margin by 7.3 points in 2029 and still shows 310 lost-load hours.
- **"[[Forced Outage Rate|WEFOR]] of 9.2% means 9.2% of the fleet is out."** The denominator is exposure hours. The year-over-year rise was 7.8 GW on average, not the 14 GW a simple product suggests.
- **"An [[Energy Emergency Alert|EEA 3]] means load was shed."** It covers "imminent." Fern had two with no [[Firm Load Shed|load shed]].
- **"Alerts climb one level at a time."** The [[Reliability Coordinator]] "need not proceed through the alerts sequentially."
- **"[[PJM Interconnection|PJM]]'s [[Pre-Emergency Load Management Reduction|Pre-Emergency Load Management]] is an EEA 2."** Manual 13 says it is not a trigger.
- **"No load shed means success."** Robb called Fern a "classic near-miss" where the system "ran very close to the edge" ([Utility Dive, 2026-03-20](https://www.utilitydive.com/news/januarys-winter-storm-fern-was-classic-near-miss-for-us-grid-says-nerc/815291/)).
- **"[[Firm Fuel|Firm gas]] means firm."** About 10 GW of [[Winter Storm Elliott|Elliott]]'s gas outages came with firm supply curtailed.
- **"Winterized means rated."** Nearly 80% of Elliott's freezing outages occurred above units' documented minimums.
- **"Summer is the risk season."** PJM needed emergency tools in April, May, September and mid-October 2026. [[Electric Reliability Council of Texas|ERCOT]]'s modeled risk is mostly winter.
- **"The peak hour is the risk hour."** Risk now sits after sunset.
- **"Iberia proves renewables cause blackouts."** The panel found multiple interacting factors, including ineffective conventional voltage support, and says solutions are "already technically feasible."
- **"Iberia proves renewables are fine."** The panel still names the lack of dynamic reactive response from [[Fixed Power Factor Control|fixed power factor]] plants as a factor.
- **"Load shedding will catch it."** Defense plans shed load in Iberia and could not stop an [[Overvoltage Collapse|overvoltage collapse]].
- **"Data centers are steady, so they are easy."** Steady is the shoulder-season problem, and they can also vanish in milliseconds.
- **"[[US Department of Energy|DOE]]'s orders put [[Data Center|data center]] diesels to work."** None was used in the 2026 winter storms, and PJM has not used its authority.
- **"The [[Computational Load|computational load standards]] are in force."** They still need [[Federal Energy Regulatory Commission|FERC]] approval, phase in over 6 to 12 months, and contain no [[Ride-Through|ride-through]] minimum.
- **"A [[NERC Level 3 Alert|Level 3 alert]] is a rule."** It "does not create a mandatory obligation."
- **"Physical attacks mean gunfire."** The rising impact tactic is copper theft and vandalism.
- **"Cyberattacks have caused US blackouts."** None has been attributed.
- **"Wildfire is a California problem."** [[PacifiCorp]], [[Hawaiian Electric Industries|Hawaiian Electric]] and [[Xcel Energy|Xcel]] all carry material losses.
- **"The [[Wildfire Fund]] means utilities are safe."** It depends on remaining capacity and [[Prudence Review|prudence review]], and investors treated the failed reform as a 20-23% equity event.

## Go Deeper

- [NERC 2026 State of Reliability Technical Assessment](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_technical_assessment.pdf). The best single annual record of what actually happened.
- [NERC 2025 LTRA](https://www.nerc.com/globalassets/our-work/assessments/nerc_ltra_2025.pdf). Read the area tables, not the map.
- [PJM Elliott report](https://www.pjm.com/-/media/DotCom/library/reports-notices/special-reports/2023/20230717-winter-storm-elliott-event-analysis-and-recommendation-report.pdf). The clearest public account of a cold event, with penalties in full.
- [PJM IMM Fern analysis](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mic/2026/20260408/20260408-item-09---winter-storm-fern-analysis---imm.pdf). What improved, what it cost, and what a capacity resource is allowed to be.
- [PJM Manual 13](https://www.pjm.com/-/media/DotCom/documents/manuals/m13.pdf). The emergency ladder as operators use it.
- [*Michigan v. DOE*](https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159-2192454.pdf). Forty readable pages on who owns adequacy.
- [ENTSO-E Iberian final report](https://eepublicdownloads.blob.core.windows.net/public-cdn-container/clean-documents/Publications/2025/iberian-blackout/Final%20Report%20on%20the%20Grid%20Incident%20in%20Spain%20and%20Portugal%20on%2028%20April%202025.pdf). The modern reference on [[Voltage Stability|voltage collapse]] in the upward direction.
- [ENTSO-E report on the Turkish blackout](https://eepublicdownloads.blob.core.windows.net/public-cdn-container/clean-documents/SOC%20documents/Regional_Groups_Continental_Europe/20150921_Black_Out_Report_v10_w.pdf). The home-market case, and it reads like a preview of US shoulder-season risk.
- [NERC incident review on large load loss](https://www.nerc.com/globalassets/our-work/reports/event-reports/incident_review_large_load_loss.pdf). A short read that explains the [[Data Center|data center]] problem, including the three-strike scheme.
- [CEA SB 254 report](https://www.cawildfirefund.com/sites/wildfire/files/documents/2026/sb-254-natcatresiliencyreport4-7-26.pdf). The options California has actually been handed on wildfire liability.

## Sources

Page numbers are PDF page indices. sec.gov refused automated access when I rechecked it, so every 10-Q and 10-K below was read at the source by the research pass behind this guide and not reread by me. [[RTO Insider]] items are lead only because the articles are paywalled. Wikipedia appears once and is marked in the text. ferc.gov blocked access, so [[Federal Energy Regulatory Commission|FERC]] orders are read from [[PJM Interconnection|PJM]]-hosted copies, the Federal Register or trade press.

[[North American Electric Reliability Corporation|NERC]] standards, alerts and assessments

1. NERC, 2025 Long-Term Reliability Assessment, January 2026. https://www.nerc.com/globalassets/our-work/assessments/nerc_ltra_2025.pdf
2. NERC, 2026 Summer Reliability Assessment. https://www.nerc.com/globalassets/our-work/assessments/nerc_sra_2026.pdf
3. NERC, 2025-26 Winter Reliability Assessment, November 2025. https://www.nerc.com/globalassets/our-work/assessments/nerc_wra_2025.pdf
4. NERC, 2026 State of Reliability Overview, 2026-06-24. https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf
5. NERC, 2026 State of Reliability Technical Assessment. https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_technical_assessment.pdf
6. NERC, [[NERC Level 3 Alert|Level 3 Alert]] on computational loads, 2026-05-04. https://www.nerc.com/globalassets/programs/bpsa/alerts/level-3-computational-load-alert.pdf
7. NERC, Incident Review, Considering Simultaneous Voltage-Sensitive Load Reductions. https://www.nerc.com/globalassets/our-work/reports/event-reports/incident_review_large_load_loss.pdf
8. NERC, [[NERC Standard BAL-003-2|BAL-003-2]] [[Interconnection Frequency Response Obligation|Frequency Response Obligation]] Allocation for Operating Year 2026, corrected 2025-11-14. https://www.nerc.com/globalassets/who-we-are/standing-committees/rstc/rs/ba-fro-allocations-for-oy2026.pdf
9. NERC, [[Large Load|Large Loads]] Action Plan Q3 2026 Update. https://www.nerc.com/globalassets/initiatives/large-loads-action-plan/llap-quarterly-update-q3-2026.pdf
10. NERC, [[NERC Standard EOP-011-4|EOP-011-4]], Emergency Operations. https://www.nerc.com/globalassets/standards/reliability-standards/eop/eop-011-4.pdf
11. NERC, [[NERC Standard EOP-012-3|EOP-012]]-2, Extreme Cold Weather Preparedness and Operations. https://www.nerc.com/globalassets/standards/reliability-standards/eop/eop-012-2.pdf
12. NERC, [[NERC Standard EOP-005-3|EOP-005-3]], [[Black Start Service|System Restoration]] from Blackstart Resources. https://www.nerc.com/globalassets/standards/reliability-standards/eop/eop-005-3.pdf
13. NERC, [[NERC Standard TPL-008-1|TPL-008-1]], Extreme Temperature Events. https://www.nerc.com/globalassets/standards/reliability-standards/tpl/tpl-008-1.pdf
14. NERC, [[NERC Standard PRC-006-5|PRC-006-5]], [[Underfrequency Load Shedding]]. https://www.nerc.com/globalassets/standards/reliability-standards/prc/prc-006-5.pdf
15. NERC, [[NERC Standard PRC-024-4|PRC-024-4]], Frequency and Voltage Protection Settings. https://www.nerc.com/globalassets/standards/reliability-standards/prc/prc-024-4.pdf
16. NERC, [[NERC Standard PRC-028-1|PRC-028-1]], Disturbance Monitoring for [[Inverter-Based Resource|Inverter-Based Resources]]. https://www.nerc.com/globalassets/standards/reliability-standards/prc/prc-028-1.pdf
17. NERC, [[NERC Standard PRC-029-1|PRC-029-1]], [[Ride-Through|Ride-through]] Requirements for Inverter-Based Resources. https://www.nerc.com/globalassets/standards/reliability-standards/prc/prc-029-1.pdf
18. NERC, [[NERC Standard PRC-029-2|PRC-029-2]], Ride-through Requirements for Inverter-Based Resources. https://www.nerc.com/globalassets/standards/reliability-standards/prc/prc-029-2.pdf
19. NERC, [[NERC Standard CIP-003-11|CIP-003-11]]. https://www.nerc.com/globalassets/standards/reliability-standards/cip/cip-003-11.pdf
20. NERC, [[NERC Standard CIP-015-1|CIP-015-1]]. https://www.nerc.com/globalassets/standards/reliability-standards/cip/cip-015-1.pdf
21. NERC, [[NERC Standard CLO-001-1|CLO-001-1]], final ballot text, October 2026. https://www.nerc.com/globalassets/standards/projects/2026-02/final-ballots/project-2026-02-computational-loads-clo-001-1-final-clean.pdf
22. NERC, CLO-001-1 Implementation Plan. https://www.nerc.com/globalassets/standards/projects/2026-02/final-ballots/project-2026-02-computational-loads-clo-001-1-implementation-plan-final-clean.pdf
23. NERC, [[NERC Standard CLO-002-1|CLO-002-1]] Implementation Plan. https://www.nerc.com/globalassets/standards/projects/2026-02/final-ballots/project-2026-02-computational-loads-clo-002-1-implementation-plan-final-clean.pdf
24. J. Robb, testimony to the House Energy and Commerce Subcommittee on Energy, 2026-03-17. https://d1dth6e84htgma.cloudfront.net/03_17_2026_ENG_Testimony_Robb_90d31af898.pdf

Law, orders and courts

25. 16 U.S.C. § 824o, [[Federal Power Act Section 215]]. https://www.law.cornell.edu/uscode/text/16/824o
26. *[[Michigan v. Department of Energy]]*, No. 25-1159 (D.C. Cir. 2026-09-11). https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159-2192454.pdf
27. FERC, [[FERC Order 901|Order 901]], FR 2023-23581. https://www.federalregister.gov/d/2023-23581
28. FERC, [[FERC Order 906|Order 906]], FR 2025-00516. https://www.federalregister.gov/d/2025-00516
29. FERC, [[FERC Order 907|Order 907]], FR 2025-12309. https://www.federalregister.gov/d/2025-12309
30. FERC, [[FERC Order 909|Order 909]], FR 2025-14304. https://www.federalregister.gov/d/2025-14304
31. FERC, [[FERC Order 918|Order 918]], FR 2026-05711. https://www.federalregister.gov/d/2026-05711
32. FERC, 196 FERC ¶ 61,214, order in [[Large Load Show-Cause Orders|EL26-67]], 2026-09-21. https://www.pjm.com/-/media/DotCom/documents/ferc/orders/2026/20260921-el26-67-001.pdf
33. FERC, [[Interim Resource Adequacy Service|197 FERC ¶ 61,019]], order in ER26-3515, 2026-10-09. https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9207/20261009-er26-3515-000.pdf
34. FERC, Reliability Technical Conference notice, AD26-8, FR 2026-10-20. https://www.govinfo.gov/content/pkg/FR-2026-10-20/html/2026-21435.htm
35. [[Executive Order 14421]], FR 2026-17843. https://www.federalregister.gov/d/2026-17843
36. 16 Tex. Admin. Code § 25.55, Weather Emergency Preparedness. https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-55

[[US Department of Energy|DOE]]

37. DOE, Report on Evaluating US Grid Reliability and Security, July 2025. https://www.energy.gov/sites/default/files/2025-07/DOE%20Final%20EO%20Report%20%28FINAL%20JULY%207%29.pdf
38. DOE, Order 202-26-39, Campbell. https://www.energy.gov/documents/doe-order-no-202-26-39
39. DOE, Order 202-26-40, [[Eddystone Emergency Orders|Eddystone]]. https://www.energy.gov/documents/doe-order-no-202-26-40
40. DOE, Order 202-26-42, Stanton. https://www.energy.gov/documents/doe-order-no-202-26-42
41. DOE, Order 202-26-44, [[Centralia Emergency Orders|Centralia]]. https://www.energy.gov/documents/doe-order-no-202-26-44
42. DOE, Order 202-26-46, [[Schahfer Emergency Orders|Schahfer]]. https://www.energy.gov/documents/doe-order-no-202-26-46
43. DOE, Order 202-26-47, Culley. https://www.energy.gov/documents/doe-order-no-202-26-47
44. DOE, Order 202-26-49, Craig. https://www.energy.gov/documents/doe-order-no-202-26-49
45. DOE, Order 202-26-50, PJM backup generation, effective 2026-10-13 to 10-16. https://www.energy.gov/documents/doe-order-no-202-26-50
46. DOE, statement on Campbell during [[Winter Storm Fern]]. https://www.energy.gov/articles/energy-secretary-prevents-closure-coal-plant-provided-essential-power-during-winter-storm

PJM and its monitor

47. PJM, Manual 13: Emergency Operations, Rev. 98, effective 2026-06-24. https://www.pjm.com/-/media/DotCom/documents/manuals/m13.pdf
48. PJM, Manual 18: [[Reliability Pricing Model|PJM Capacity Market]], Rev. 63, effective 2026-09-24. https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf
49. PJM, [[Winter Storm Elliott]] Event Analysis and Recommendation Report, 2023-07-17. https://www.pjm.com/-/media/DotCom/library/reports-notices/special-reports/2023/20230717-winter-storm-elliott-event-analysis-and-recommendation-report.pdf
50. PJM, Cold Weather Update to the Operating Committee, 2026-02-05. https://www.pjm.com/-/media/DotCom/committees-groups/committees/oc/2026/20260205/20260205-item-03---cold-weather-update.pdf
51. [[Monitoring Analytics]], Winter Storm Fern analysis, 2026-04-08. https://www.pjm.com/-/media/DotCom/committees-groups/committees/mic/2026/20260408/20260408-item-09---winter-storm-fern-analysis---imm.pdf
52. Monitoring Analytics, Q2 2026 State of the Market, Section 4. https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec4.pdf
53. PJM, prefiled statement in AD26-8, 2026-10-14. https://www.pjm.com/-/media/DotCom/documents/ferc/filings/2026/20261014-ad26-8-000.pdf
54. PJM, [[2028-2029 Base Residual Auction|2028/2029 BRA]] Report, 2026-07-14. https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf
55. PJM, RPM auction schedule. https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.pdf
56. PJM Inside Lines, Providing Reliable Electricity in a New Reality, 2026-10-15. https://insidelines.pjm.com/providing-reliable-electricity-in-a-new-reality/
57. PJM Inside Lines, PJM, FERC Focus on Large Load Challenges at Tech Conference, 2026-10-22. https://insidelines.pjm.com/pjm-ferc-focus-on-large-load-challenges-at-tech-conference/
58. PJM Inside Lines, PJM Reviews September Hot Weather Operations, 2026-10-12. https://insidelines.pjm.com/pjm-reviews-september-hot-weather-operations/
59. PJM Inside Lines, operations update on the [[Maximum Generation Emergency Alert|Maximum Generation Alert]], October 2026. https://insidelines.pjm.com/operations-update-extends-maximum-generation-alert-calls-on-demand-response/
60. PJM Inside Lines, Reliability Standards to Manage Large Load Disconnection Events, September 2026. https://insidelines.pjm.com/reliability-standards-to-manage-large-load-disconnection-events-proposed-by-pjm/
61. PJM Inside Lines, PJM Files Amended Reliability Backstop Proposal, 2026-10-29. https://insidelines.pjm.com/pjm-files-amended-reliability-backstop-proposal/

Europe and Turkey

62. [[European Network of Transmission System Operators for Electricity|ENTSO-E]] Expert Panel, final report media briefing, 2026-03-20. https://eepublicdownloads.blob.core.windows.net/public-cdn-container/clean-documents/Publications/2025/iberian-blackout/260318_Final%20report_press%20briefing%20PPT_Final.pdf
63. ENTSO-E Expert Panel, Final Report on the Grid Incident in Spain and Portugal on 28 April 2025. https://eepublicdownloads.blob.core.windows.net/public-cdn-container/clean-documents/Publications/2025/iberian-blackout/Final%20Report%20on%20the%20Grid%20Incident%20in%20Spain%20and%20Portugal%20on%2028%20April%202025.pdf
64. ENTSO-E Project Group Turkey, Report on Blackout in Turkey on 31st March 2015, 2015-09-21. https://eepublicdownloads.blob.core.windows.net/public-cdn-container/clean-documents/SOC%20documents/Regional_Groups_Continental_Europe/20150921_Black_Out_Report_v10_w.pdf
65. Elektrik Piyasası Yan Hizmetler Yönetmeliği, consolidated text. https://www.mevzuat.gov.tr/MevzuatMetin/yonetmelik/7.5.24112.pdf
66. [[Turkish Electricity Market Law 6446|Law 6446]], Elektrik Piyasası Kanunu. https://www.mevzuat.gov.tr/MevzuatMetin/1.5.6446.pdf

[[Energy Information Administration|EIA]] and research

67. EIA, Electric Power Annual Table 11.1. https://www.eia.gov/electricity/annual/html/epa_11_01.html
68. EIA, Electric Power Annual Table 11.2. https://www.eia.gov/electricity/annual/html/epa_11_02.html
69. EIA, Today in Energy 67046, [[Henry Hub]] in January 2026. https://www.eia.gov/todayinenergy/detail.php?id=67046
70. EIA, Today in Energy 67084, coal in the January storm. https://www.eia.gov/todayinenergy/detail.php?id=67084
71. EIA, Today in Energy 67104, New England's generation mix. https://www.eia.gov/todayinenergy/detail.php?id=67104
72. EIA, Today in Energy 67124, record storage withdrawal. https://www.eia.gov/todayinenergy/detail.php?id=67124
73. EIA, Today in Energy 67906, [[July 2026 ERCOT Record Peak|ERCOT record peak]]. https://www.eia.gov/todayinenergy/detail.php?id=67906
74. EIA, Today in Energy 68305, PJM, [[Electric Reliability Council of Texas|ERCOT]] and [[Southwest Power Pool|SWPP]] records. https://www.eia.gov/todayinenergy/detail.php?id=68305
75. Golding, Kumar and Mertens, Cost of Texas' 2021 deep freeze justifies weatherization, [[Federal Reserve Bank of Dallas|Dallas Fed]], 2021-04-15. https://www.dallasfed.org/research/economics/2021/0415
76. University of Texas at Austin, The Timeline and Events of the February 2021 Texas Electric Grid Blackouts, 2021-07. https://energy.utexas.edu/sites/default/files/UTAustin%20%282021%29%20EventsFebruary2021TexasBlackout%2020210714.pdf
77. [[Lawrence Berkeley National Laboratory|LBNL]], Assessing Changes in the Reliability of the US Electric Power System, LBNL-188741. https://eta-publications.lbl.gov/sites/default/files/lbnl-188741.pdf
78. LBNL, Updated [[Value of Service Reliability]] Estimates, LBNL-6941E. https://eta-publications.lbl.gov/sites/default/files/lbnl-6941e.pdf
79. [[Energy Institute at Haas]], Who Should Pay for Utility-Ignited Wildfires?, 2026-08-24. https://energyathaas.wordpress.com/2026/08/24/who-should-pay-for-utility-ignited-wildfires/
80. [[California Earthquake Authority]], [[California Senate Bill 254|SB 254]] report, 2026-04-07. https://www.cawildfirefund.com/sites/wildfire/files/documents/2026/sb-254-natcatresiliencyreport4-7-26.pdf
81. [[Grid Strategies]], Review of NERC's 2026 [[Slot Reservation Agreement|SRA]], 2026-07-01. https://gridstrategiesllc.com/wp-content/uploads/NERC-2026-SRA-Review_260701.pdf
82. [[Niskanen Center]] and Grid Strategies, Winter Storm Fern report, 2026-03-25. https://www.niskanencenter.org/wp-content/uploads/2026/03/Niskanen-Grid-Strategies-Fern-Report.pdf

Company filings

83. [[Edison International]], 10-K for 2025. https://www.sec.gov/Archives/edgar/data/827052/000082705226000012/eix-20251231.htm
84. Edison International, 10-Q for Q3 2026. https://www.sec.gov/Archives/edgar/data/827052/000082705226000073/eix-20260930.htm
85. [[Pacific Gas and Electric|PG&E]], 10-Q for Q3 2026. https://www.sec.gov/Archives/edgar/data/1004980/000100498026000055/pcg-20260930.htm
86. PG&E, Q3 2026 earnings presentation. https://s21.q4cdn.com/673114418/files/content_files/Q3_26-Earnings-Presentation.pdf
87. [[Berkshire Hathaway Energy]], 10-Q for Q2 2026. https://www.sec.gov/Archives/edgar/data/1081316/000108131626000017/bhe-20260630.htm
88. [[Hawaiian Electric Industries|Hawaiian Electric]], 10-Q for Q2 2026. https://www.sec.gov/Archives/edgar/data/354707/000035470726000054/he-20260630.htm
89. [[Xcel Energy]], 10-Q for Q3 2026. https://www.sec.gov/Archives/edgar/data/72903/000007290326000181/xel-20260930.htm

Trade press and secondary

90. POWER, DOE [[Federal Power Act Section 202(c)|202(c)]] orders log. https://www.powermag.com/doe-has-issued-more-than-40-section-202c-emergency-orders-since-may-2025-heres-an-updated-log
91. POWER, FERC Orders Mandatory NERC Reliability Standards for [[Data Center]] and Other Computational Loads, July 2026. https://www.powermag.com/ferc-orders-mandatory-nerc-reliability-standards-for-data-center-and-other-computational-loads/
92. POWER, NERC Reliability Standards for Data Centers and Crypto Loads Pass Final Ballot, October 2026. https://www.powermag.com/nerc-reliability-standards-for-data-centers-and-crypto-loads-pass-final-ballot-advance-to-board-review/
93. POWER, 3 GW Off PJM, Again, August 2026. https://www.powermag.com/3-gw-off-pjm-again-what-nercs-2024-investigation-already-told-us/
94. T&D World, FERC, NERC Staff Review 2021 Winter Freeze. https://www.tdworld.com/disaster-response/article/21176437/ferc-nerc-staff-review-2021-winter-freeze-recommend-standards-improvements
95. T&D World, FERC-NERC review of the 2026 Arctic cold period, 2026-09-23. https://www.tdworld.com/reliability-and-resiliency/news/55407322/ferc-nerc-review-finds-bulk-power-system-improvements-during-winter-2026-arctic-cold-period
96. ArentFox Schiff, DC Circuit Decision Emphasizes Limits on DOE's Emergency Grid Authority. https://www.afslaw.com/perspectives/energy-cleantech-counsel/dc-circuit-decision-emphasizes-limits-does-emergency-grid
97. RTO Insider, NERC Standards Committee approves large load project, lead only. https://www.rtoinsider.com/149147-nerc-standards-committee-approves-large-load-project/
98. Wikipedia, 2021 Texas power crisis. https://en.wikipedia.org/wiki/2021_Texas_power_crisis
99. Utility Dive, Winter Storm Elliott FERC-NERC report, 2023-09-22. https://www.utilitydive.com/news/winter-storm-elliott-ferc-nerc-report-power-plant-outages/694451/
100. Utility Dive, PJM Elliott penalties settlement, 2023-10-02. https://www.utilitydive.com/news/pjm-calpine-talen-winter-storm-elliott-penalties-settlement-agreement-ferc/695296/
101. Utility Dive, substation attacks and FERC's directive, 2022-12-16. https://www.utilitydive.com/news/substation-attacks-ferc-nerc-physical-security-grid-duke-pge/638948/
102. Utility Dive, NERC on physical security rules, 2023-04-17. https://www.utilitydive.com/news/nerc-physical-security-rules-critical-substations-duke-puget-sound-energy-attacks/647779/
103. Utility Dive, NERC reclassifies [[Midcontinent Independent System Operator|MISO]], 2025-06-18. https://www.utilitydive.com/news/nerc-reclassifies-miso-reliability-risk-data-error/751015/
104. Utility Dive, DOE report on [[Load Growth|load growth]] and retirements, 2025-07-08. https://www.utilitydive.com/news/load-growth-plant-retirements-blackouts-doe/752408/
105. Utility Dive, Texas regulators approve [[CenterPoint Energy|CenterPoint]]'s resiliency plan, 2025-08-25. https://www.utilitydive.com/news/texas-regulators-trim-approve-27b-centerpoint-system-resiliency-plan/758476/
106. Utility Dive, Shareholder earnings shouldn't be default source for wildfire costs, 2025-10-06. https://www.utilitydive.com/news/shareholder-earnings-shouldnt-be-default-source-for-wildfire-costs-brattl/801979/
107. Utility Dive, China and utility cyber threats, 2025-12-03. https://www.utilitydive.com/news/china-energy-utility-cyber-threat-typhoon/806893/
108. Utility Dive, California [[Authorized Return on Equity|ROE]] decision, 2025-12-19. https://www.utilitydive.com/news/california-public-utilities-commission-return-equity-wildfires/808346/
109. Utility Dive, [[Portland General Electric|Portland General]] and [[PacifiCorp]]'s Washington utility, 2026-02-18. https://www.utilitydive.com/news/pge-portland-general-pacificorp-washington-utility/812422/
110. Utility Dive, NERC and FERC on DOE's emergency orders, 2026-02-20. https://www.utilitydive.com/news/doe-emergency-power-plant-orders-grid-reliability-nerc-ferc/812660/
111. Utility Dive, drones, Iran and the grid, 2026-03-05. https://www.utilitydive.com/news/utilities-power-grid-drone-attacks-nerc-iran/813873/
112. Utility Dive, NERC overstates reliability risks, 2026-03-10. https://www.utilitydive.com/news/nerc-overstates-reliability-risks-in-long-term-assessment-grid-strategies/814292/
113. Utility Dive, [[Sierra Club]] on 202(c) costs, 2026-03-18. https://www.utilitydive.com/news/doe-202c-cost-235m-coal-sierra-club/815045/
114. Utility Dive, Fern a classic near-miss, 2026-03-20. https://www.utilitydive.com/news/januarys-winter-storm-fern-was-classic-near-miss-for-us-grid-says-nerc/815291/
115. Utility Dive op-ed, data and [[Gas-Electric Coordination|gas-electric coordination]], 2026-03-30. https://www.utilitydive.com/news/better-data-pipelines-gas-electric-coordination/812084/
116. Utility Dive, NERC, [[Cybersecurity and Infrastructure Security Agency|CISA]] and Iranian actors, 2026-04-08. https://www.utilitydive.com/news/nerc-cisa-iran-war-cyber-hacking/816914/
117. Utility Dive, [[Defense Production Act]] and transformers, 2026-04-22. https://www.utilitydive.com/news/what-does-trumps-wartime-powers-flex-mean-for-the-transformer-shortage/818159/
118. Utility Dive op-ed, low impact and risk, 2026-05-14. https://www.utilitydive.com/news/when-low-impact-doesnt-mean-low-risk-cyber-nerc/819730/
119. Utility Dive, PJM's DOE order to curtail data centers, May 2026. https://www.utilitydive.com/news/pjm-doe-emergency-order-curtail-data-centers/820571/
120. Utility Dive, output at plants under 202(c), June 2026. https://www.utilitydive.com/news/doe-202c-power-plants-centralia-campbell-schahfer/822062/
121. Utility Dive, PJM anticipates a new record, 2026-07-02. https://www.utilitydive.com/news/heat-wave-tests-power-grid-pjm-anticipates-new-record/824329/
122. Utility Dive, [[CPS Energy]] to pay for Uri gas, 2026-07-07. https://www.utilitydive.com/news/cps-energy-pay-around-400m-winter-storm-uri-gas/824589/
123. Utility Dive, [[Public Utility Commission of Texas|Texas PUC]] approves ride-through rules, 2026-07-13. https://www.utilitydive.com/news/texas-puc-approves-ride-through-rules-data-centers/825051/
124. Utility Dive, California utility credit downgrades, 2026-07-31. https://www.utilitydive.com/news/california-utilities-credit-downgrades-wildfire-liability-edison/826678/
125. Utility Dive, Trump declares emergency on foreign-made equipment, 2026-08-27. https://www.utilitydive.com/news/trump-declares-emergency-moves-to-block-some-foreign-made-equipment-from-g/828959/
126. Utility Dive, Wildfire costs loom over California session, 2026-09-01. https://www.utilitydive.com/news/wildfire-costs-california-legislature-solar/829295/
127. Utility Dive, Unplanned power plant outages fell sharply, 2026-09-11. https://www.utilitydive.com/news/unplanned-power-plant-outages-winter-weather-ferc-nerc/830141/
128. Utility Dive, Appeals court vacates DOE order, 2026-09-11. https://www.utilitydive.com/news/appeals-court-vacates-doe-emergency-order-michigan-power-plant/830189/
129. Utility Dive, FERC rejects [[TransAlta]] plan, October 2026. https://www.utilitydive.com/news/ferc-transalta-202c-cost-recovery-centralia/832001/
130. Utility Dive, Virginia approves [[Dominion Energy|Dominion]] fuel securitization, 2026-10-07. https://www.utilitydive.com/news/virginia-regulators-approve-dominions-fuel-cost-recovery-securitization/832387/
131. Utility Dive, [[California Independent System Operator|California ISO]], shutoffs and heat, 2026-10-13. https://www.utilitydive.com/news/california-iso-planned-shutoffs-heat-wave-wind/832865/
132. Utility Dive, PG&E needs wildfire policy reform, 2026-10-23. https://www.utilitydive.com/news/pge-needs-wildfire-policy-reform-to-manage-tail-risk-ceo-says/833845/
133. Utility Dive, Reliability standards for AI data centers, updated 2026-10-27. https://www.utilitydive.com/news/reliability-standards-ai-data-centers-crypto-miners-pass-final-nerc-ba/833094/
134. Utility Dive, PJM urges FERC to dismiss [[Mon Power]], 2026-10-27. https://www.utilitydive.com/news/pjm-ferc-mon-power-winter-storm-fern-complaint/872855/
135. Utility Dive, [[Consumers Energy|CMS Energy]] CEO on data centers and Campbell, October 2026. https://www.utilitydive.com/news/cms-energy-ceo-predicts-data-center-progress-after-midterms/873057/
136. Utility Dive, Chinese-linked developer loses appeal, 2026-10-29. https://www.utilitydive.com/news/chinese-linked-solar-developer-loses-appeal-to-connect-to-texas-grid/873178/
137. Utility Dive, Lack of wildfire reform, 2026-10-30. https://www.utilitydive.com/news/wildfire-reform-sce-edison-international-earnings/873322/
