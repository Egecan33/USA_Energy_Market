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

- Reliability is four separate problems. Adequacy asks whether enough MW and MWh exist, and states mostly own it. Operating reliability asks whether the grid survives the next fault, and NERC and FERC own it. Resilience asks whether it survives and recovers from a correlated shock, and no single body owns it. Distribution is where customers actually lose power, and state commissions own it. Most public arguments slide between these without saying so.
- Bulk supply explains little of what customers feel. US SAIDI was 662.6 minutes in 2024 and 269.2 in 2025. Removing loss of supply leaves 646.1 and 246.8, so upstream problems were about 2.5% and 8.3% of minutes (my arithmetic on [EIA Table 11.1](https://www.eia.gov/electricity/annual/html/epa_11_01.html)). Even in Uri's year the share was about 15%.
- The failures that matter are correlated. Planning starts from independent failures, such as N-1 and random forced outages. Elliott took 90.5 GW offline, 13% of Eastern capacity ([Utility Dive, 2023-09-22](https://www.utilitydive.com/news/winter-storm-elliott-ferc-nerc-report-power-plant-outages/694451/)). One 230 kV fault dropped about 1,500 MW of data centers in 2024 ([NERC incident review](https://www.nerc.com/globalassets/our-work/reports/event-reports/incident_review_large_load_loss.pdf)).
- Cold-weather performance did improve. January 2026 outages peaked near 49,700 MW in the Eastern Interconnection against 90,500 MW in Elliott, and 19,420 MW in ERCOT against 35,300 MW in Uri, with no manual load shed and US demand peaking at 666 GW ([Utility Dive, 2026-09-11](https://www.utilitydive.com/news/unplanned-power-plant-outages-winter-weather-ferc-nerc/830141/)). NERC's CEO still called Fern a near miss ([Robb testimony, 2026-03-17](https://d1dth6e84htgma.cloudfront.net/03_17_2026_ENG_Testimony_Robb_90d31af898.pdf)).
- Forced outages rose in 2025 without a big storm. WEFOR reached 9.2% from 7.6%, which NERC measures as 68,440 GWh more lost production ([SOR Technical, Table 4.5](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_technical_assessment.pdf)). That is 7.8 GW on average across the year, and coal was 58% of it (my arithmetic).
- Risk has moved into shoulder months and the hours after sunset. On Oct. 12-14, 2026 PJM had more than 61,000 MW out and worked with 66% of its fleet, using emergency procedures in weather it called "unseasonably warm, but not extreme" ([PJM, 2026-10-15](https://insidelines.pjm.com/providing-reliable-electricity-in-a-new-reality/)).
- NERC's warnings are conditional. It says 13 of 23 areas face adequacy challenges, but a High label needs only 2.4 modeled hours a year or 20 ppm of unserved energy, on data frozen at July 2025 ([2025 LTRA, pp.5-6, 12-13](https://www.nerc.com/globalassets/our-work/assessments/nerc_ltra_2025.pdf)). The same report shows why one number misleads: WECC-Basin passes its reserve margin in 2029 and still shows 310 lost-load hours.
- Inverters and data centers fail through software. PJM lost about 3,900 MW of load to backup on July 22, 2026 ([PJM prefiled statement](https://www.pjm.com/-/media/DotCom/documents/ferc/filings/2026/20261014-ad26-8-000.pdf)). NERC's board adopted computational load standards on Oct. 26, but they set no minimum ride-through, and the revised inverter rule PRC-029-2 still awaits FERC ([POWER](https://www.powermag.com/nerc-reliability-standards-for-data-centers-and-crypto-loads-pass-final-ballot-advance-to-board-review/); [PRC-029-2](https://www.nerc.com/globalassets/standards/reliability-standards/prc/prc-029-2.pdf)).
- Voltage decides the last seconds. Iberia went from the first 355 MW trip to full AC separation in 24 seconds, and load shedding could not stop an overvoltage collapse ([ENTSO-E, 2026-03-20](https://eepublicdownloads.blob.core.windows.net/public-cdn-container/clean-documents/Publications/2025/iberian-blackout/260318_Final%20report_press%20briefing%20PPT_Final.pdf)). Wyoming's November 2025 cascade began with voltage at about 0.30 per unit ([SOR Technical, p.10](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_technical_assessment.pdf)).
- Federal emergency power met a limit and kept going. DOE used Section 202(c) for 20 events from 2000 through June 2025, then more than 40 orders and extensions from May 2025 ([POWER](https://www.powermag.com/doe-has-issued-more-than-40-section-202c-emergency-orders-since-may-2025-heres-an-updated-log)). The D.C. Circuit vacated the first Campbell order on Sept. 11, 2026 ([opinion](https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159-2192454.pdf)). DOE's later stay-open orders do not cite the ruling, and Campbell's current order ends Nov. 14.
- Wildfire turns a physical ignition into a balance sheet event. SCE has recorded $12.9 billion of wildfire losses, and Eaton alone has 38,000 plaintiffs ([Edison 10-Q, Q3 2026](https://www.sec.gov/Archives/edgar/data/827052/000082705226000073/eix-20260930.htm); [Utility Dive, 2026-10-30](https://www.utilitydive.com/news/wildfire-reform-sce-edison-international-earnings/873322/)). When California's reform failed, PG&E fell 20%, Edison fell 23%, and PG&E then cut 2027 capex by $2 billion ([Utility Dive, 2026-09-01](https://www.utilitydive.com/news/wildfire-costs-california-legislature-solar/829295/); [Utility Dive, 2026-10-23](https://www.utilitydive.com/news/pge-needs-wildfire-policy-reform-to-manage-tail-risk-ceo-says/833845/)).
- A test for any reliability claim: which layer, which horizon, whose number, and what would fail at the same time?

## How It Actually Works

The guide assumes you have the grid basics from the [[Grid Fundamentals Field Guide]] and the capacity construct from the [[Capacity Markets and Resource Adequacy Field Guide]]. I ran every calculation below in code. Page numbers are PDF page indices.

### Four problems, four owners

| Layer | Question | Horizon | Headline metric | Owner | Main tools |
|---|---|---|---|---|---|
| Adequacy | Enough MW and MWh? | Years | Reserve margin, LOLH, NEUE | States, utilities, RTOs | Capacity constructs, resource plans |
| Operating reliability | Does the grid survive the next fault? | Seconds to days | IROL exceedances, frequency response, EEA counts | NERC, FERC, Reliability Coordinators | Mandatory standards, reserves, N-1 operation |
| Resilience | Does it survive and recover from a correlated shock? | Hours to weeks | No agreed metric | Split among all of the above | Weatherization, hardening, restoration plans |
| Distribution | Did this customer stay on? | Minutes to days | SAIDI, SAIFI, CAIDI | State commissions | Vegetation work, covered conductor, undergrounding |

The D.C. Circuit drew the adequacy line sharply in September: resource adequacy is state and regional planning, FERC has "peripheral—and limited—oversight," and DOE "has no role whatsoever in the resource-adequacy planning process" ([*Michigan v. DOE*](https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159-2192454.pdf)).

### How the rules get made

Section 215 of the Federal Power Act created the Electric Reliability Organization, and NERC holds that role. It writes standards and enforces them with six Regional Entities, under FERC. The grant has a hard edge: Section 215 "does not authorize the ERO or the Commission to order the construction of additional generation or transmission capacity or to set and enforce compliance with standards for adequacy or safety of electric facilities or services" ([16 U.S.C. § 824o(i)](https://www.law.cornell.edu/uscode/text/16/824o)). NERC can warn about adequacy but cannot mandate it.

The usual cycle runs from a FERC directive to a NERC standard to FERC approval with further directives. Order 901 (2023) directed inverter standards ([FR 2023-23581](https://www.federalregister.gov/d/2023-23581)), and Order 909 (2025) approved PRC-024-4 and PRC-029-1 and sent NERC back on legacy equipment exemptions ([FR 2025-14304](https://www.federalregister.gov/d/2025-14304)). The table below comes from each standard's own change log, which is the fastest way to check status.

| Standard | What it requires | Status at 2026-11-01 |
|---|---|---|
| [EOP-011-4](https://www.nerc.com/globalassets/standards/reliability-standards/eop/eop-011-4.pdf) | Emergency operating plans and the EEA process | FERC approved 2024-02-15, RD24-1 |
| [EOP-012-2](https://www.nerc.com/globalassets/standards/reliability-standards/eop/eop-012-2.pdf) | Freeze protection to each unit's Extreme Cold Weather Temperature, with 20 mph wind, for 12 hours, or a Corrective Action Plan | Superseded by EOP-012-3, effective 2025-10-01 ([NERC WRA](https://www.nerc.com/globalassets/our-work/assessments/nerc_wra_2025.pdf)). I read -2, not -3 |
| [TPL-008-1](https://www.nerc.com/globalassets/standards/reliability-standards/tpl/tpl-008-1.pdf) | Extreme Temperature Assessment at least every five calendar years, with one heat and one cold benchmark from at least 40 years of data, and a Corrective Action Plan if benchmark cases fail P0 or P1 | NERC board 2024-12-10, FERC approved 2025-02-20 |
| [PRC-024-4](https://www.nerc.com/globalassets/standards/reliability-standards/prc/prc-024-4.pdf) | No-trip frequency and voltage settings for synchronous generators | Approved in Order 909 |
| [PRC-028-1](https://www.nerc.com/globalassets/standards/reliability-standards/prc/prc-028-1.pdf) | Disturbance monitoring at inverter plants | FERC approved 2025-02-20, RD25-2 |
| [PRC-029-1](https://www.nerc.com/globalassets/standards/reliability-standards/prc/prc-029-1.pdf) | Inverter ride-through | FERC approved 2025-07-24, RM25-3 |
| [PRC-029-2](https://www.nerc.com/globalassets/standards/reliability-standards/prc/prc-029-2.pdf) | Revision answering Order 909 | NERC board 2026-08-18. Change log shows FERC approval as "TBD" |
| [CIP-015-1](https://www.nerc.com/globalassets/standards/reliability-standards/cip/cip-015-1.pdf) | Internal network security monitoring | Order 907, effective 2025-09-02 ([FR](https://www.federalregister.gov/d/2025-12309)) |
| [CIP-003-11](https://www.nerc.com/globalassets/standards/reliability-standards/cip/cip-003-11.pdf) | Low-impact cyber assets, aimed at coordinated attacks | Order 918, effective 2026-05-26 ([FR](https://www.federalregister.gov/d/2026-05711)) |
| [CLO-001-1](https://www.nerc.com/globalassets/standards/projects/2026-02/final-ballots/project-2026-02-computational-loads-clo-001-1-final-clean.pdf), -002-1, -003-1, FAC-001-5, FAC-002-5 | Computational load sites of at least 50 MW at 100 kV or above | NERC board 2026-10-26, FERC next |

Alerts sit below standards. NERC's Level 3 alert of May 4, 2026 says it "does not create a mandatory obligation to take the Essential Actions" and carries no penalty for skipping them, though entities had to report by Aug. 3 ([NERC alert](https://www.nerc.com/globalassets/programs/bpsa/alerts/level-3-computational-load-alert.pdf)).

### Adequacy: reading NERC's numbers

NERC publishes two kinds of number, and they answer different questions. The deterministic margin compares resources with one peak hour ([2025 LTRA, p.170](https://www.nerc.com/globalassets/our-work/assessments/nerc_ltra_2025.pdf)):

$$
\text{ARM} = \frac{R_{a} - D_{n}}{D_{n}}
$$

`R_a` is anticipated resources in MW and `D_n` is net internal demand in MW. The Reference Margin Level is the target, set by each area on its own basis.

The probabilistic assessment (ProbA) simulates hours across weather and outage draws. The LTRA reports the results rather than the formula, so the notation here is mine. These are the standard definitions:

$$
\text{LOLH} = \frac{1}{N}\sum_{s=1}^{N}\sum_{t=1}^{8760}\mathbf{1}\left[L_{s,t} > C_{s,t}\right]
$$

$$
\text{EUE} = \frac{1}{N}\sum_{s=1}^{N}\sum_{t=1}^{8760}\max\left(L_{s,t} - C_{s,t},\, 0\right)
\qquad
\text{NEUE} = \frac{\text{EUE}}{E} \times 10^{6}
$$

`L` and `C` are load and available capacity in MW for scenario `s` and hour `t`. LOLH is in hours per year, EUE in MWh per year, and NEUE in parts per million of annual energy `E`.

NERC's High label fires if annual LOLH exceeds 2.4 hours, or NEUE exceeds 20 ppm (0.002%), or a regulator's or operator's target is missed. Elevated means 0.1 to 2.4 hours, or 2 to 20 ppm, or plausible scenarios that show risk ([2025 LTRA, pp.12-13](https://www.nerc.com/globalassets/our-work/assessments/nerc_ltra_2025.pdf)). The 2.4 comes from one day in ten years: 0.1 days times 24 hours. That conversion treats an event as a full day long, so it is a convention, not a physical equivalence. DOE uses the same 2.4 hours and 0.002% and calls the old 1-in-10 criterion "antiquated" because it ignores duration and magnitude ([DOE report, p.4](https://www.energy.gov/sites/default/files/2025-07/DOE%20Final%20EO%20Report%20%28FINAL%20JULY%207%29.pdf)).

**Worked example 1: one label, four different problems.** Base-case 2029 results come from [2025 LTRA, pp.14-19](https://www.nerc.com/globalassets/our-work/assessments/nerc_ltra_2025.pdf). The last two columns are my arithmetic: implied energy is EUE ÷ NEUE, and average shortfall is EUE ÷ LOLH.

| Area | ARM | Reference margin | EUE (MWh) | NEUE (ppm) | LOLH (h/yr) | Implied energy (TWh) | Average shortfall (MW) |
|---|---:|---:|---:|---:|---:|---:|---:|
| WECC-Basin | 19.7% | 12.4% | 200,892 | 2,250.70 | 310.00 | 89 | 648 |
| PJM | 18.9% | 23.9% | 67,581 | 65.50 | 9.97 | 1,032 | 6,778 |
| MISO | 8.6% | 8.5% | 31,654 | 42.39 | 6.61 | 747 | 4,789 |
| ERCOT | 30.8% | 13.8% | 17,053 | 18.84 | 3.64 | 905 | 4,685 |

All four are High, for different reasons:

- ERCOT sits below 20 ppm and is High only because 3.64 hours exceeds 2.4, even with a margin 17 points above target.
- PJM's average shortfall would be about ten times the size of Basin's, while Basin's would last about 31 times as long.
- Basin clears its reserve margin by 7.3 points and still shows 310 hours. Over 90% of that unserved energy falls between 17:00 and 22:00 from June to September, on the evening solar ramp ([2025 LTRA, p.139](https://www.nerc.com/globalassets/our-work/assessments/nerc_ltra_2025.pdf)). A peak-hour metric cannot see that.
- MISO's 2029 run assumes 14 GW of retirements that NERC itself calls uncertain ([2025 LTRA, p.15](https://www.nerc.com/globalassets/our-work/assessments/nerc_ltra_2025.pdf)).

For scale, 20 ppm of PJM's implied energy is about 20,640 MWh a year, roughly three hours at PJM's modeled average shortfall.

A smaller example of thin margins: New England's 2026 summer ARM is 14% against a 13% reference on a 25,228 MW peak. One point is about 252 MW, less than a third of the 836 MW cut in projected firm imports reported in the same paragraph (my arithmetic on [NERC 2026 SRA](https://www.nerc.com/globalassets/our-work/assessments/nerc_sra_2026.pdf)).

### Forced outages: what WEFOR measures

WEFOR is a capacity-weighted forced outage rate from NERC's GADS database, mandatory for units above 20 MW owned by registered Generator Owners ([SOR Overview](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf)).

$$
\text{WEFOR} = \frac{\sum_i \left(\text{FOH}_i + \text{EFDH}_i\right) \times \text{NMC}_i}{\sum_i H_i \times \text{NMC}_i}
$$

`FOH` is forced outage hours, `EFDH` is equivalent forced derate hours (a derate restated as full-outage hours), and `NMC` is net maximum capacity in MW. NERC prints the numerator in [SOR Technical, p.62, note 77](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_technical_assessment.pdf). `H` is the hours a unit was exposed to failure. I could not open GADS Appendix F to read the denominator, so the next statement is from background: it counts service and forced outage hours and leaves out reserve shutdown hours. NERC's own data support that reading, as the example shows.

**Worked example 2: why 9.2% does not mean 9.2% of the fleet.** These are from [SOR Technical, Table 4.5](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_technical_assessment.pdf). The last column is GWh ÷ 8,760 hours.

| Fuel | 2024 WEFOR | 2025 WEFOR | Change in lost production (GWh) | Average GW |
|---|---:|---:|---:|---:|
| Coal | 11.2% | 14.1% | +39,835 | +4.5 |
| Combined cycle | 4.2% | 5.7% | +19,154 | +2.2 |
| Gas steam | 19.2% | 22.4% | +8,772 | +1.0 |
| Simple-cycle gas | 20.7% | 22.8% | +5,938 | +0.7 |
| Nuclear | 2.7% | 2.2% | -3,862 | -0.4 |
| Hydro | 8.4% | 7.7% | -3,171 | -0.4 |
| All conventional | 7.6% | 9.2% | +68,440 | +7.8 |

The trap: 1.6 points on 876,982 MW of reported capacity looks like 14.0 GW, but NERC's measured change is 7.8 GW. The gap arises because units on reserve shutdown are not exposed in the denominator. Solving the table backward gives about 4,878 exposure hours per MW, or 56% of the year (rough, since capacity moved between years).

The 2025 rise had no storm behind it. NERC says it was spread across most months, with three months comparable to the months of Elliott and Uri ([SOR Overview](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf)). The same report warns that planning reserve margins may have to rise faster than WEFOR does.

### The operating ladder

An Energy Emergency Alert is the formal language between Reliability Coordinators. [EOP-011-4, Attachment 1](https://www.nerc.com/globalassets/standards/reliability-standards/eop/eop-011-4.pdf) defines three levels.

| Level | Title | Condition |
|---|---|---:|
| EEA 1 | All available generation resources in use | All available resources are committed to firm load, firm transactions and reserves, and the BA is concerned about sustaining Contingency Reserves |
| EEA 2 | Load management procedures in effect | The BA is energy deficient and has implemented its plans, but still holds minimum Contingency Reserves |
| EEA 3 | Firm Load interruption is imminent or in progress | The BA cannot meet minimum Contingency Reserve requirements |

Two details trip people up. The Reliability Coordinator "may declare whatever alert level is necessary, and need not proceed through the alerts sequentially." And EEA 3 covers "imminent," so an EEA 3 need not involve any load shed. Fern had two with none ([Robb testimony](https://d1dth6e84htgma.cloudfront.net/03_17_2026_ENG_Testimony_Robb_90d31af898.pdf)).

PJM's [Manual 13, Rev. 98](https://www.pjm.com/-/media/DotCom/documents/manuals/m13.pdf) is the best public example of how an operator walks down the ladder. Alerts come a day or more ahead: Hot or Cold Weather, Capacity Advisory, Maximum Generation and Load Management, Primary Reserve, Voltage Reduction. The real-time steps run as follows.

| Step | Action | What it does |
|---|---|---|
| 1 | Pre-Emergency Load Management Reduction | Dispatches demand response. Explicitly not an EEA 2 trigger |
| 2 | Emergency Load Management Reduction | Dispatches emergency demand response |
| 3 | Primary Reserve Warning | Warns that reserves are short |
| 4A | Maximum Generation Emergency Action | Runs units above economic maximum. Triggers a PAI if reserves are short |
| 4B | Emergency Voluntary Energy Only DR | Voluntary load reduction |
| 5-6 | Voltage Reduction Warning, curtail non-essential load | Prepares for voltage cuts, and members cut their own buildings |
| 7 | Deploy All Resources | Everything now, for fast events. Triggers a PAI |
| 8 | Manual Load Dump Warning | Prepares transmission owners to shed |
| 9 | Voltage Reduction Action | Lowers voltage. PJM's tests produced a 0.7% load reduction |
| 10 | Manual Load Dump Action | Rotating blackouts |

Attachment O, new in this revision, wires DOE's orders into the ladder. Before a Manual Load Dump Warning, PJM issues an Emergency Use of Back-up Generators Warning, and transmission owners then have 15 minutes to report and move large loads onto backup. A data center's diesels sit just above the last step, which fits PJM's statement that it has not used the authority.

Read October's procedures against that table. Maximum Generation Alerts and Pre-Emergency Load Management are the bottom rungs. What stood out was the calendar. "Two to three years ago, we would not have seen that," Pilong told FERC ([PJM, 2026-10-22](https://insidelines.pjm.com/pjm-ferc-focus-on-large-load-challenges-at-tech-conference/)).

### Frequency: the automatic defenses

The [[Grid Fundamentals Field Guide]] covers inertia and rate of change. For event reading, two numbers matter: how long generators must stay on, and how far frequency falls for a given loss.

[PRC-024-4](https://www.nerc.com/globalassets/standards/reliability-standards/prc/prc-024-4.pdf) sets the no-trip zone. In the Eastern Interconnection, a generator at or below 59.5 Hz must stay connected for at least

$$
t = 10^{\,1.7373 f - 100.116} \ \text{seconds}
$$

which gives about 1,201 s at 59.4 Hz, 242 s at 59.0 Hz and 33 s at 58.5 Hz (my arithmetic). ERCOT uses steps: 540 s at or below 59.4 Hz, 30 s at 58.4 Hz, 2 s at 58.0 Hz and instantaneous at 57.5 Hz. Inverters have their own table in [PRC-029-2](https://www.nerc.com/globalassets/standards/reliability-standards/prc/prc-029-2.pdf): continuous from 58.8 to 61.2 Hz and 299 s beyond that, out to 57.0 and 61.8 Hz.

**Worked example 3: Uri's margin in seconds.** ERCOT's frequency fell to 59.302 Hz at about 1:55 a.m. on Feb. 15, 2021, and stayed below 59.4 Hz for 4 minutes 23 seconds. First-stage underfrequency load shedding sits at 59.3 Hz ([UT Austin](https://energy.utexas.edu/sites/default/files/UTAustin%20%282021%29%20EventsFebruary2021TexasBlackout%2020210714.pdf)). So the system stopped 0.002 Hz above automatic shedding and used 263 of the 540 seconds before generators could legally begin to trip (49%). That is what "within minutes of a much more serious and potentially complete blackout" means in numbers.

Settling frequency for a loss `ΔP` in MW follows from frequency response `β` in MW per 0.1 Hz:

$$
\Delta f \approx 0.1 \times \frac{\Delta P}{|\beta|}
$$

NERC's Operating Year 2026 obligations are -923 (Eastern), -1,042 (Western), -459 (Texas) and -211 (Québec) MW/0.1 Hz ([NERC BAL-003-2 allocation](https://www.nerc.com/globalassets/who-we-are/standing-committees/rstc/rs/ba-fro-allocations-for-oy2026.pdf)). Those are obligations, so actual response is usually stronger.

**Worked example 4: Wyoming, November 2025.** The Western obligation implies 0.46 Hz for a 4,800 MW loss. Frequency actually fell 0.242 Hz, to 59.758 Hz, which implies about 1,983 MW/0.1 Hz, or 1,529 if you net the 1,100 MW of load lost (my arithmetic on [SOR Technical, p.10](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_technical_assessment.pdf)). Frequency was fine at interconnection scale. A quarter of a million customers lost power anyway, because the failure was local and about voltage. Underfrequency relays operated inside the collapsing region, and 1,100 MW is NERC's figure for total load lost, not the relay count.

### Cold: gas and power fail together

Cold raises heating demand for gas and electricity at once, freezes wellheads and instruments, and then the two systems attack each other. In Uri, 1,045 generating units had 4,124 outages, derates or failures to start, totaling 61,800 MW, and 57% of affected units were gas. Texas, Oklahoma and Louisiana gas output fell to about 20 Bcf/d, more than 50% below early February ([T&D World](https://www.tdworld.com/disaster-response/article/21176437/ferc-nerc-staff-review-2021-winter-freeze-recommend-standards-improvements)). The Dallas Fed traced the feedback: 38 of Texas's 176 processing plants shut, and "the bigger disruption began when power was cut to the wells, processing plants and compressor stations" ([Dallas Fed](https://www.dallasfed.org/research/economics/2021/0415)).

Scale helps here. At an assumed 7 MMBtu/MWh and 1,037 Btu per cubic foot, 10 GW of combined cycle burns about 1.6 Bcf/d, so the 20 Bcf/d or more that Uri took out equals the fuel for about 123 GW (my arithmetic). Generator outages and gas losses were one event seen from two sides.

Elliott broke two comfortable assumptions. About 10 GW of gas outages happened with *firm* supply curtailed by pipelines. And nearly 80% of freezing outages occurred above the units' documented minimum temperatures. Freezing and fuel caused 55% of outages, mechanical and electrical failures 41%, and 154 blackstart units totaling 19 GW also had outages ([Utility Dive, 2023-09-22](https://www.utilitydive.com/news/winter-storm-elliott-ferc-nerc-report-power-plant-outages/694451/)). In PJM, 47,000 MW was forced out on Dec. 24, and operators had an hour's notice or less on 92% of outages, often learning when they called a generator to start. PJM's load forecast ran about 8% low ([PJM Elliott report](https://www.pjm.com/-/media/DotCom/library/reports-notices/special-reports/2023/20230717-winter-storm-elliott-event-analysis-and-recommendation-report.pdf)).

The response has been uneven across the chain. Generators now face [EOP-012](https://www.nerc.com/globalassets/standards/reliability-standards/eop/eop-012-2.pdf): recalculate each unit's Extreme Cold Weather Temperature at least every five years, and protect critical components for 12 continuous hours at that temperature with 20 mph wind, or file a Corrective Action Plan. Texas requires seasonal declarations with a notarized attestation, and after a repeated or major failure it requires a root cause analysis by an independent engineer ([16 TAC §25.55](https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-55)). Gas production has nothing comparable. FERC commissioners asked Congress to name a gas reliability regulator after Elliott ([Utility Dive, 2023-09-22](https://www.utilitydive.com/news/winter-storm-elliott-ferc-nerc-report-power-plant-outages/694451/)), and in March 2026 Robb said new oversight mechanisms "have yet to solidify" ([Robb testimony](https://d1dth6e84htgma.cloudfront.net/03_17_2026_ENG_Testimony_Robb_90d31af898.pdf)).

Fern shows which fixes worked. PJM's event outages fell from 47,000 MW to 24,273 MW, a 13.26% rate ([PJM OC, 2026-02-05](https://www.pjm.com/-/media/DotCom/committees-groups/committees/oc/2026/20260205/20260205-item-03---cold-weather-update.pdf)). Fuel-related outages fell 83% (9,500 MW to 1,600 MW), but equipment issues fell only 36% (28,000 MW to 18,000 MW). PJM's monitor credits conservative operations for the fuel result and says about 9,000 MW still cannot start reliably between 10°F and 20°F ([PJM IMM, 2026-04-08](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mic/2026/20260408/20260408-item-09---winter-storm-fern-analysis---imm.pdf)). So commitment and gas coordination improved more than the hardware did, and a conservative commitment has a price, which appears under Where the Money Is.

### Heat, shoulder seasons and net load

Risk now follows net load, meaning load minus wind and solar. ERCOT's 2026 summer risk hour is 9 p.m. and WECC-Northwest's is about 6 p.m. in early September ([NERC 2026 SRA](https://www.nerc.com/globalassets/our-work/assessments/nerc_sra_2026.pdf)). PJM used emergency procedures in September for the hours just after sunset ([PJM, 2026-10-12](https://insidelines.pjm.com/pjm-reviews-september-hot-weather-operations/)).

Shoulder seasons have a different cause. Spring and fall are when owners take equipment out, and data centers raise the floor in every hour. "It really is like a rising sea level," PJM's Christopher Pilong told FERC. "It is every hour of the day" ([PJM, 2026-10-22](https://insidelines.pjm.com/pjm-ferc-focus-on-large-load-challenges-at-tech-conference/)). NERC now reports "several recent instances" of pre-contingent load shed risk, where real-time analysis showed cascading on the next contingency ([SOR Technical](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_technical_assessment.pdf)).

**Worked example 5: PJM, Oct. 12-14, 2026.** PJM reports more than 61,000 MW out, 66% of fleet capacity available, about 15,000 MW unplanned, and about 10,000 MW recalled ([PJM, 2026-10-15](https://insidelines.pjm.com/providing-reliable-electricity-in-a-new-reality/)). From those figures (my arithmetic):

- Fleet: 61,000 ÷ 0.34 = about 179,400 MW, leaving about 118,400 MW available.
- Planned: about 46,000 MW, or 75% of outages. PJM says "more than two-thirds."
- Unplanned: 15,000 ÷ 179,400 = 8.4% of the fleet.
- Without the recalls: 71,000 MW out, or 40% of the fleet.

PJM adds that canceling more outages would risk units not being ready for winter. That is the squeeze in one line. "We can't simply defer them indefinitely," its dispatch manager said ([PJM, 2026-10-12](https://insidelines.pjm.com/pjm-reviews-september-hot-weather-operations/)).

### Ride-through: when a small fault becomes a big one

Synchronous machines respond to faults through physics. Inverters and data center power supplies respond through settings. If thousands of devices share a setting, one fault becomes a common-mode event.

NERC counted 16 inverter events above 500 MW since 2020, four of them in 2024 ([SOR Overview](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_overview.pdf)). PRC-029 answers with a voltage table measured at the high side of the main transformer. For non-wind inverter plants, [PRC-029-2](https://www.nerc.com/globalassets/standards/reliability-standards/prc/prc-029-2.pdf) requires:

| Voltage (per unit) | Minimum ride-through |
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

Load now behaves the same way, and in 2024 the mechanism turned out to be banal. On July 10, a lightning arrester failed on a 230 kV line configured for three auto-reclose attempts at each end. That produced 6 faults in 82 seconds, each cleared in 42 to 66 ms, with voltage at 0.25 to 0.40 per unit. A common data center scheme transfers load to backup after three voltage disturbances in a minute and stays there until someone manually returns it. Each setting made sense alone. Together they dropped about 1,500 MW ([NERC incident review](https://www.nerc.com/globalassets/our-work/reports/event-reports/incident_review_large_load_loss.pdf)).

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

ENTSO-E's panel called April 28, 2025 "the most severe blackout on the European power system in over 20 years, and the first ever of its kind (overvoltage)," with no single root cause ([ENTSO-E briefing, p.6](https://eepublicdownloads.blob.core.windows.net/public-cdn-container/clean-documents/Publications/2025/iberian-blackout/260318_Final%20report_press%20briefing%20PPT_Final.pdf)).

| Time (CEST) | Event |
|---|---|
| 12:32:57 | 355 MW lost in Granada |
| 12:33:16 | 727 MW lost in Badajoz |
| 12:33:17 | 928 MW lost across five provinces |
| 12:33:19 | Frequency falls, Iberia loses synchronism with Europe |
| 12:33:21 | All AC ties to France and Morocco open |

That is 2,010 MW in 20 seconds and full separation 24 seconds after the first trip (my arithmetic). The physics formed a loop, which the panel's root cause tree sets out ([briefing, pp.12-20](https://eepublicdownloads.blob.core.windows.net/public-cdn-container/clean-documents/Publications/2025/iberian-blackout/260318_Final%20report_press%20briefing%20PPT_Final.pdf)):

1. Lightly loaded lines push voltage up, and oscillation mitigation that day had already lowered line loading.
2. Generators absorb reactive power to hold voltage down. When one trips, that absorption goes with it, and voltage jumps.
3. Higher voltage trips the next generator on overvoltage protection.
4. Lost infeed and higher load raise flows into distribution grids, cutting transmission line loading further.
5. Back to step 1.

Several ordinary settings fed the loop. Spain's upper limit of 435 kV against Portugal's 420 kV left little margin to disconnection. Renewables on fixed power factor changed reactive power with active power, not with voltage. Conventional units' reactive requirement had no dynamic specification and no economic consequence for missing it. Shunt reactors were manual, with about 58% connected at 12:32. Many protection settings diverged from requirements. System defense plans activated, but shedding load is an underfrequency tool and could not stop an overvoltage event.

The US reference point: at 1.0875 per unit, PRC-029-2 would require an inverter plant to ride through for 1,800 seconds and to keep delivering reactive power according to its controller settings. That comparison is illustrative, because Spain's rules, measurement points and fleet differ. It does show why the standards fight is about real settings.

Wyoming came from the other direction. On Nov. 13, 2025 a 500 kV outage planned for 8 a.m. slipped to noon, and wind ran more than 50% above the studied flows. The operator raised a remedial action scheme's arming setpoint, which effectively disabled it, and its contingency tool had disabled alarms and wrong reactive limits, so nothing looked wrong. Opening the line collapsed voltage to about 0.30 per unit, and more than 4,800 MW of coal, gas, solar and wind tripped within six seconds. About 250,000 customers lost power for up to nine hours, one thermal plant took more than four days to return, and one thermal unit suffered catastrophic damage ([SOR Technical, pp.10-11](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_technical_assessment.pdf)).

My read: Iberia and Wyoming teach the same lesson from opposite directions. In the last 30 seconds, voltage control and settings decide the outcome, and megawatts of capacity do not. A US debate conducted only in reserve margins misses that layer.

### Wildfire: from ignition to balance sheet

Utilities mitigate with spending and shutoffs. Public Safety Power Shutoffs de-energize lines as a last resort in extreme weather ([Edison 10-K](https://www.sec.gov/Archives/edgar/data/827052/000082705226000012/eix-20251231.htm)). PacifiCorp's list is typical: undergrounding, covered conductor, non-expulsion fuses, fast fault detection and weather stations ([BHE 10-Q, Q2 2026](https://www.sec.gov/Archives/edgar/data/1081316/000108131626000017/bhe-20260630.htm)).

Liability is the part that moves markets. California is the only state that applies inverse condemnation's strict liability to privately owned utilities ([CEA report, p.11](https://www.cawildfirefund.com/sites/wildfire/files/documents/2026/sb-254-natcatresiliencyreport4-7-26.pdf)). Elsewhere plaintiffs generally must prove negligence. Property owners in California recover whether or not the utility was negligent, and regulators decide later who absorbs the cost ([Energy Institute at Haas](https://energyathaas.wordpress.com/2026/08/24/who-should-pay-for-utility-ignited-wildfires/)).

California's answer is a waterfall: self-insurance first, then the Wildfire Fund, then CPUC prudence review, with a cap on what shareholders reimburse the fund:

$$
\text{Cap} = 0.20 \times \text{T\&D equity rate base}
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

The three recoveries sum to $1,846M, in line with the $1.8B after rounding. The fund administrator reports at least $21 billion of claims-paying capacity available for Eaton, and SCE's cap is about $4.3 billion, which implies about $21.5 billion of T&D equity rate base (my arithmetic). On an illustrative $15 billion total, customers' layer is $1.0 billion, the fund fronts about $14 billion, and shareholders' worst case absent willful disregard is $4.3 billion, or 29%.

That protection lasts only while the fund has money, which is why fund durability drives credit ratings. SCE keeps a 20-year coverage estimate. PG&E says it expects to re-evaluate that life and is accelerating amortization ([PG&E 10-Q](https://www.sec.gov/Archives/edgar/data/1004980/000100498026000055/pcg-20260930.htm)). Eaton's claims are not yet bounded: SCE says additional material losses are probable and gives no range.

### Distribution: where the minutes are

The three headline indices share one set of inputs. For interruptions `i` that each last `r_i` minutes and affect `N_i` customers, on a system of `N_T` customers:

$$
\text{SAIDI} = \frac{\sum_i r_i N_i}{N_T}
\qquad
\text{SAIFI} = \frac{\sum_i N_i}{N_T}
\qquad
\text{CAIDI} = \frac{\text{SAIDI}}{\text{SAIFI}}
$$

These are the IEEE 1366 definitions as [EIA](https://www.eia.gov/electricity/annual/html/epa_11_01.html) describes them. EIA publishes the data annually from Form EIA-861.

Storms would swamp any trend, so IEEE separates Major Event Days. A day is major if its SAIDI exceeds

$$
T_{\text{MED}} = e^{\alpha + 2.5\beta}
$$

`α` and `β` are the log-normal mean and standard deviation of the previous five years of daily SAIDI ([LBNL, Appendix A](https://eta-publications.lbl.gov/sites/default/files/lbnl-188741.pdf)). With an illustrative `α` of -1.39 (a typical day of 0.25 minutes) and `β` of 1.0, the threshold is about 3.05 minutes. If daily SAIDI were exactly log-normal, 2.5 standard deviations would flag about 2.3 days a year (my arithmetic).

**Worked example 7: reading Table 11.1.** All columns are from [EIA Table 11.1](https://www.eia.gov/electricity/annual/html/epa_11_01.html) except the last three, which are my arithmetic.

| Year | SAIDI, all events | SAIDI, no major events | SAIDI, loss of supply removed | All-in hours | Share from major events | Share from loss of supply |
|---|---:|---:|---:|---:|---:|---:|
| 2021 | 475.8 | 125.7 | 404.5 | 7.9 | 74% | 15.0% |
| 2022 | 333.0 | 131.1 | 324.7 | 5.6 | 61% | 2.5% |
| 2023 | 366.6 | 123.9 | 357.7 | 6.1 | 66% | 2.4% |
| 2024 | 662.6 | 131.6 | 646.1 | 11.0 | 80% | 2.5% |
| 2025 | 269.2 | 125.3 | 246.8 | 4.5 | 53% | 8.3% |

CAIDI checks out: 269.2 ÷ 1.34 = 200.9, against EIA's 201. The all-in series swings with hurricanes while the no-major-event series has stayed between 116 and 132 minutes since 2015. Treat the loss-of-supply shares as approximate. In 2020 the "removed" figure (460.5) exceeds the all-events figure (456.1), which cannot happen on one sample, so those columns must rest on different reporters.

The state data are more dramatic. From 2024 to 2025, all-event SAIDI fell from 3,155 to 153 minutes in South Carolina, 1,614 to 211 in Texas and 1,488 to 73 in Florida, while California rose from 285 to 358 ([EIA Table 11.2](https://www.eia.gov/electricity/annual/html/epa_11_02.html)).

### Pricing resilience

The basic test is expected annual loss against annualized cost:

$$
B = p \times L
$$

`B` is the annual benefit in $/yr that justifies spending, `p` the annual probability and `L` the loss in dollars.

**Worked example 8: what Uri's lost load cost.** Load shed lasted 70.5 hours at an average near 14,000 MW, or about 987 GWh, close to NERC's 1,015.5 GWh of EEA 3 unserved energy for 2021 ([Dallas Fed](https://www.dallasfed.org/research/economics/2021/0415); [SOR Technical, Table 1.1](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_technical_assessment.pdf)). The Fed's value of lost load is $6,733/MWh for firms and $117.60/MWh for households, for a $4.3 billion total. That implies a blend of about $4,357/MWh, or a 64% firm share (my arithmetic). At once a decade, $4.3 billion justifies up to $430 million a year. Its winterization estimates, $85-200 million a year for new wells and up to about $95 million for all 162 gas plants, sum to $180-295 million, which passes.

Here is what bothers me about that tidy answer: the same event's broad loss estimates ran $80-130 billion, 19 to 30 times the VOLL figure. The input choice decides the output, and the spread among estimates is wide even on short interruptions. LBNL's meta-study, in 2013 dollars:

| Customer class | 8-hour event | Cost per unserved kWh |
|---|---:|---:|
| Medium and large C&I | $84,083 | $12.9 |
| Small C&I | $4,690 | $267.3 |
| Residential | $17.2 | $1.4 |

LBNL's residential figure is $1,400/MWh, about 12 times the Fed's $117.60, though the dollar years and methods differ. And the study itself warns that its estimates "are not appropriate for resiliency planning," because they cover relatively short interruptions of up to 24 hours at most ([LBNL-6941E, Table ES-1 and caveats](https://eta-publications.lbl.gov/sites/default/files/lbnl-6941e.pdf)). So the US has mature metrics for an interruption and no agreed one for a multi-day regional failure. That gap is why resilience capex gets argued in rate cases rather than calculated.

TPL-008-1 is the nearest thing to a resilience planning standard. It requires a study of one extreme heat and one extreme cold event, but the corrective plan trigger applies only to benchmark cases that fail P0 or P1, and non-consequential load loss may be used as an interim solution ([TPL-008-1](https://www.nerc.com/globalassets/standards/reliability-standards/tpl/tpl-008-1.pdf)).

### Restoration

[EOP-005-3](https://www.nerc.com/globalassets/standards/reliability-standards/eop/eop-005-3.pdf) requires each Transmission Operator's restoration plan to test each Blackstart Resource at least once every three calendar years, including its ability to start when isolated. Field and generator staff get at least two hours of restoration training every two calendar years. The events above show where those plans strain. In Elliott, 154 blackstart units totaling 19 GW had outages. In Wyoming, limited Reliability Coordinator visibility, high voltages and seam coordination slowed recovery, and some equipment was energized across operator boundaries without notice. ENTSO-E lists black start capability, testing and communications among its Iberian recommendations.

### Security

Mandatory Critical Infrastructure Protection standards cover cyber and physical security, and E-ISAC shares threat information. The record so far: "No U.S. blackouts have been attributed to a cyberattack," E-ISAC's CEO told Congress in December 2025 ([Utility Dive](https://www.utilitydive.com/news/china-energy-utility-cyber-threat-typhoon/806893/)). On the physical side, NERC reports 75 transmission outages from physical causes over 2021-25, with average duration up from 80 to 92 hours, and rates the metric Stable. More than 17,000 E-ISAC incidents since 2021 were about 91% voluntarily shared, and under 3% had operational impact ([SOR Technical](https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_technical_assessment.pdf)). Rising impact comes from copper theft and vandalism rather than gunfire.

<!-- CONTINUE -->
