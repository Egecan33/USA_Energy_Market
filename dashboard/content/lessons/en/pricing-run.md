---
id: pricing-run
track: fiyat
title: "Dispatch runs, pricing runs and fast-start pricing"
minutes: 30
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: [fast-start]
source_metadata_lang: tr
sources:
  - title: "PJM Manual 11: Energy & Ancillary Services Market Operations, Rev. 138, yürürlük 2026-12-01"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf"
    section: "§2.1 (iki çalıştırma, integer relaxation), §2.1.1-2.1.3 (uygunluk), §2.3.6.3 (1,000 dolar üstü tarama), §2.7, §2.7.1 (real-time composite), §2.17 (iki çalıştırmada penalty factor), §5.2.7.1-5.2.7.2 (day-ahead composite)"
  - title: "PJM Operating Agreement, Schedule 1"
    url: "https://www.pjm.com/directory/merged-tariffs/oa.pdf"
    section: "§2.2 (Integer Relaxation, yürürlük 2022-05-01), §2.2A (fast-start testi, yürürlük 2021-09-01, ER19-2722-005), §2.4(b)-(d) (composite offer, 2,000 dolar sınırı), §2.5(d) (fiyat temeli)"
  - title: "PJM Manual 28: Operating Agreement Accounting, Rev. 105, yürürlük 2026-12-01"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf"
    section: "§5.2.6.1 (LOC), §5.2.9 (Dispatch Differential LOC), §5.3.6 (DDLOC'u kim öder)"
  - title: "MISO BPM-002 Energy and Operating Reserve Markets, r27, yürürlük 2026-09-30"
    url: "https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip"
    section: "§4.3, §5, §5.1, §9.1.3, §9.1.5, Exhibit 2-1; Attachment B §7, §7.1.2, §7.1.2.1, §7.1.2.2, §7.2.1.1, §7.2.1.2, §7.2.1.4 (PDF s. 254-262); Attachment D §6.1.2 (real-time, PDF s. 167-169)"
  - title: "MISO MS-OP-029 r61, Market Settlements 5 Minute Calculation Guide, BPM-005 r29 paketi"
    url: "https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip"
    section: "Real-time düzeltmeleri Ex-Post LMP'ye bağlar"
  - title: "NYISO Market Services Tariff, yayım 2026-10-29, §17.1 yürürlük 2026-09-16"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "§2.6 (Fast-Start Resource, Fixed Block Unit), §17.1.1.2 (Adjusted Dispatch Costs), §17.1.2.1.1, §17.1.2.1.2.2 (ikinci geçiş), PDF s. 29, 569-577"
  - title: "ISO-NE Market Rule 1, yürürlük 2026-11-01"
    url: "https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf"
    section: "III.2.3 (State Estimator), III.2.4 (Rapid Response Pricing Assets), III.2.5(a), PDF s. 104-107"
  - title: "ISO-NE Tariff, Section I (tanımlar), yürürlük 2026-11-01"
    url: "https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_1/sect_i.pdf"
    section: "I.2.2, Fast Start Generator, Rapid Response Pricing Asset"
  - title: "SPP Integrated Marketplace Protocols 121, 2026-11-03, yürürlükteki metin"
    url: "https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip"
    section: "§3.1.1, PDF s. 42-45"
  - title: "SPP Market Monitoring Unit, State of the Market 2025"
    url: "https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf"
    section: "Fast start resources, PDF s. 92 (uygunluk ölçütü)"
  - title: "Monitoring Analytics, 2026 Quarterly State of the Market Report for PJM, January through September, Section 3"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec3.pdf"
    section: "PDF s. 2 (5.6 milyar dolar tahmini), s. 13-14 (Fern, sıcak günler), s. 56-59 ve Table 3-32 (PLMP, DLMP, day-ahead farkı), s. 77-78 (virtual kârları)"
  - title: "Monitoring Analytics, 2026 Quarterly State of the Market Report for PJM, January through September, Section 4"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec4.pdf"
    section: "PDF s. 1 (uplift'e bağımlılık), Table 4-1 PDF s. 8, Table 4-2 PDF s. 9 (kim öder), Table 4-15 PDF s. 18, PDF s. 23 (Table 4-25, ünite adları), PDF s. 29 (3 ve 4 Temmuz)"
  - title: "Monitoring Analytics, 2025 State of the Market Report for PJM, Section 4"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec4.pdf"
    section: "PDF s. 2 (2025 uplift kalemleri)"
  - title: "Potomac Economics, 2025 State of the Market Report for the MISO Electricity Markets"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf"
    section: "PDF s. 13 ve 64-65 (ELMP etkisi 1.58 dolar/MWh, acil durum fiyatlaması dahil)"
  - title: "Potomac Economics, 2025 NYISO State of the Market Report"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf"
    section: "PDF s. 23, 24, 87, 192 (offline fast-start tavsiyesi)"
  - title: "Potomac Economics, ISO-NE 2025 External Market Monitor Report"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf"
    section: "PDF s. 14 (fiyat mantığı), s. 18 (CAISO'da fast-start fiyatlaması yok)"
  - title: "Potomac Economics, 2025 State of the Market Report for ERCOT"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf"
    section: "PDF s. 168 (RDPA ve karşı senaryo çalıştırması)"
  - title: "BPA, Day-Ahead Market final policy, 2025-05-09"
    url: "https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/20250509-dam-final-policy.pdf"
    section: "Markets+ ile CAISO karşılaştırması, fast-start satırı"
  - title: "FERC, Fast-Start Pricing NOPR, RM17-3-000, 81 FR 96391, 2016-12-30 (2017-12-29'da geri çekildi)"
    url: "https://www.govinfo.gov/content/pkg/FR-2016-12-30/pdf/2016-30971.pdf"
    section: "s. 96393-96394 (ISO'ların yöntemleri, dipnot 49: convex hull pricing)"
  - title: "PJM Data Miner 2 API Guide"
    url: "https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf"
    section: "LMP feed ve alan adları, gen_specific_uplift_credit"
  - title: "ERCOT EWS, RT 15-Minute Price Adders"
    url: "https://developer.ercot.com/applications/ews/Market%20Information%20Messages/RT%2015-Minute%20Price%20Adders/"
    section: "RTRDPA alanı"
  - title: "gridstatus, açık kaynak istemci kodu (nyiso.py, ikincil kaynak)"
    url: "https://github.com/gridstatus/gridstatus/blob/main/gridstatus/nyiso.py"
    section: "NYISO alan adları"
  - title: "MISO Market Reports, day-ahead ex-ante ve ex-post LMP dosyaları, 2026-11-01"
    url: "https://docs.misoenergy.org/marketreports/20261101_da_expost_lmp.csv"
    section: "2,628 düğüm, 24 saat; ex-ante dosyası 20261101_da_exante_lmp.csv, 2026-12-28'de yeniden okundu"
quiz:
  - q: "A fast-start unit offers $40/MWh, with an EcoMax of 60 MW, no-load cost of $600/h, start-up cost of $1,800 and a minimum run time of 30 minutes. What is its real-time composite offer?"
    choices: ["PJM 80, SPP 80", "PJM 110, SPP 110", "PJM 110, SPP 120", "PJM 50, SPP 50"]
    answer: 2
    why: "Under both rules the start-up term is 1,800 / (60 × 0.5) = 60. PJM divides no-load by EcoMax alone: 600 / 60 = 10, for a total of 110. SPP divides no-load by EcoMax × run time: 600 / 30 = 20, for a total of 120. The 80 answer spreads start-up over a full hour, which forgets the minimum run time. The 50 answer drops start-up entirely. That value is right once the minimum run time is over."
  - q: "Load is 150 MW for one hour. A is online at $25, 0-120 MW. F is fast-start at $45, EcoMin 40, EcoMax 80, no-load 240, start-up 800, minimum run time 1 hour. Dispatch is A 110 and F 40 MW. At the pricing-run price, what is total uplift in dollars?"
    choices: ["520", "850", "1,840", "330"]
    answer: 1
    why: "The composite is 45 + 800/80 + 240/80 = $58. In the pricing run A goes to 120 MW and F's last 30 MW set the price at 58. F's cost is 800 + 240 + 40 × 45 = 2,840 and its revenue is 40 × 58 = 2,320, so make-whole is 520. At $58, A wants 120 MW but produces 110: (120 - 110) × (58 - 25) = 330. The total is 850. 1,840 is the uplift at the $25 dispatch price. Answering 520 or 330 alone leaves out one of the two credits."
  - q: "The price rose to the composite offer, which equals F's average cost at EcoMax. Why does F still receive make-whole?"
    choices: ["F runs at EcoMin, and its average cost at that output is above the composite", "Because the pricing run sends F a 20 MW start instruction", "Because the composite covers start-up only"]
    answer: 0
    why: "The composite, $65, is F's average cost at 100 MW. The physical F produces 50 MW, and its average cost there is 4,000 / 50 = $80. The gap is 15 × 50 = $750. The 20 MW in the pricing run is a price calculation; no instruction goes to anyone. The composite also includes no-load."
  - q: "In this lesson, moving from the $30 dispatch price to the $65 pricing price lowers uplift by $700 and raises the load's energy bill by $7,700. Where does the net $7,000 go?"
    choices: ["To F, to cover its start-up cost", "To A, as $5,950 of energy revenue and $1,050 of LOC", "To the ISO, as congestion rent", "Nowhere, because production cost went up"]
    answer: 1
    why: "F ends at zero profit in both cases. Production cost does not change; it stays at $9,100 because the dispatch is the same. The increase is A's margin: 170 × 35 = 5,950 of energy, plus 1,050 of DDLOC. A single-bus example has no rent. Lower uplift does not mean the load pays less in total."
  - q: "In MISO's day-ahead market a buyer bought 100 MWh at INDIANA.HUB for HE18. That hour the ex-ante LMP was $68.27 and the ex-post LMP $68.36 (2026-11-01). What is the energy charge in dollars?"
    choices: ["6,827, because ex-ante is the binding price", "6,836, because MISO settles on ex-post", "6,827 plus a separate $9 uplift charge"]
    answer: 1
    why: "BPM-002 §4.3 settles day-ahead cleared demand at the Ex Post LMP. Ex-ante is not a draft of ex-post. They come from two separate optimizations, and in normal operation the ex-ante price is never the settlement price. The $9 difference is not a separate charge; it is built into the price."
---

Most US ISOs solve two optimizations for the same interval. The **dispatch run** tells units what to do. The **pricing run** sets the price the market settles at. The split exists because of quick units that cost money to start when they are off and cannot go below a certain output once they are on. These are **fast-start** units. In the dispatch run they cannot set the price; in the pricing run they can. The effect is not small. PJM's market monitor (the IMM, Independent Market Monitor) measured a real-time pricing-run average of \$74.98/MWh and a dispatch average of \$66.07/MWh for January to September 2026. The gap is \$8.90, or 13.5%. Multiplied by real-time load, the IMM puts it at \$5.6 billion. That is one source's estimate, and the IMM is a critic of the rule. Either way, you cannot read a price without knowing which run an LMP came from.

## How it works

### The problem: a block-loaded unit cannot be marginal

LMP (locational marginal price) is the cost of the next MWh taken at a bus. That definition works in a continuous optimization. A gas turbine is not continuous, for two reasons.

- **EcoMin.** Once on, the unit cannot go below a certain output (economic minimum). Those MW enter the system as a block.
- **Commitment cost.** Start-up and no-load costs are not per MWh. They are paid because the unit is on.

The result: the turbine has to come on, it sits at EcoMin, and it does not move the system. A cheaper unit covers the next MWh, so the price stays with that cheaper unit. The turbine cannot recover its costs from the price, and the shortfall becomes uplift. Uplift is money paid outside the market price.

### Two runs

PJM's rule says it plainly. The day-ahead and real-time markets first run a dispatch run, then a separate pricing run. Both consider the same transmission constraints and reserve requirements (M11 §2.1). In real time, the LPC (Locational Pricing Calculator) performs the pricing run every 5 minutes (M11 §2.7). Same constraints does not mean same penalty price. In the day-ahead market a violated transmission constraint is priced at \$30,000/MWh by default in the dispatch run and at \$2,000/MWh in the pricing run. In real time both runs use the same value, \$2,000/MWh by default (M11 §2.17).

| | Dispatch run | Pricing run |
|---|---|---|
| Unit limits | Between EcoMin and EcoMax | 0 to EcoMax for fast-start units |
| Commitment variable | 0 or 1, fixed | Continuous between 0 and 1 |
| Fast-start offer | Energy offer | Composite offer |
| Output | MW set points | LMP |
| Used in settlement | MW | Price |

The last row is the heart of it. SPP puts it in one sentence: the MW in settlement come from the dispatch solution, and the price comes from the pricing solution (Protocols 121 §3.1.1).

### Integer relaxation and the composite offer

**Integer relaxation** lets the commitment variable take any value between 0 and 1. PJM's text defines it this way: the commitment state of an online Eligible Fast-Start Resource can be lowered to any value between 0 and 1 (OA Sch. 1 §2.2). The model can then use a slice of the unit below its EcoMin, and that slice sets the price.

That alone is not enough, because the energy offer still leaves out start-up and no-load. The **composite offer** spreads those two costs over each MWh and adds them to the energy offer. Together, the two steps make the unit look flexible and carry its real cost into the price.

Three rules shape this in PJM:

- The pricing run cannot start new units. A unit that is off in the dispatch run is off there too (M11 §2.1).
- The start-up term applies only during the minimum run time, rounded up to the nearest 1/12 hour. Once that time has passed, the term drops out. The no-load term stays as long as the unit is pool-scheduled, that is, as long as PJM schedules it (M11 §2.7.1).
- To set the price this way, a generating unit must be committed on an offer with notification plus start-up time of 1 hour or less and a minimum run time of 1 hour or less. Load response uses minimum down time instead (OA Sch. 1 §2.2A(d)). CTs, diesels, hydro, batteries, solar and wind are treated as capable of this by default. A unit its owner puts on its own schedule (self-scheduled) is excluded, and so are dynamically scheduled units (M11 §2.1.1, §2.1.3).

### The cost: price comes apart from dispatch

The MW in the pricing run are not physical. The model runs the cheap unit to full output, while in reality that unit stays lower. So at the new price the cheap unit wants to produce more, but dispatch holds it back. It needs a credit to follow the instruction. PJM calls this the **Dispatch Differential Lost Opportunity Cost** (DDLOC) and explains it by the inflexibility of fast-start units (M28 §5.2.9).

The pricing run therefore splits uplift into two items. The fast-start unit's make-whole falls. The cheap unit's DDLOC appears.

### Ex-ante and ex-post

MISO applies the same idea under the name ELMP (Extended LMP) and publishes both prices. The **ex-ante LMP** comes from SCED (security-constrained economic dispatch) and respects physical limits. The **ex-post LMP** comes from SCED-Pricing and does not have to respect fast-start limits (BPM-002 §5.1). Settlement uses ex-post (BPM-002 §4.3). PJM and NYISO compute the price looking forward (M11 §2.7, MST §17.1.2.1.1); ISO-NE computes it from the State Estimator solution for the pricing interval (MR1 III.2.3). So the words ex-ante and ex-post do not mean the same thing in every ISO.

::: dikkat
**Ex-ante is not a draft and ex-post is not the final price.** They are two different optimizations, and they diverge in normal operation too. Reading ex-post as a corrected ex-ante is a mistake. The opposite mistake exists as well: MISO's real-time ex-post price is preliminary at first and goes to settlement after verification (BPM-002 §9.1.3).
:::

### The debate

As of 2026 the rule is contested, and the monitors do not agree. The views below come from each monitor's 2025 or 2026 reports.

- **PJM IMM (against).** Fast-start pricing detaches price from dispatch and increases reliance on uplift instead of the price signal. The monitor names two causes for the wide gap of 2026: fuel in fast-start CT no-load offers during Winter Storm Fern (January), and hot days in July and September, when the pricing run showed constraint violations and reserve shortages that the dispatch run did not have. In July the real-time gap was \$29.21/MWh, or 40.1%. In PJM the rule took effect on 2021-09-01 (Docket ER19-2722-005).
- **MISO IMM (for).** ELMP plays a "key role" in efficient price formation. Its 2025 effect on real-time prices was \$1.58/MWh, emergency pricing included. The same report also acknowledges that prices can be overstated during large deployments of LMRs (Load Modifying Resources, which MISO calls on in emergencies).
- **NYISO MMU (partly).** It says NYISO was the first market to adopt the rule and that the rule is essential. Still, it wants offline fast-start pricing removed, because units receive schedules they cannot follow. The monitor calculates that the fix would have raised the average LBMP (NYISO's name for LMP) on Long Island by up to \$3.7/MWh in 2025.
- **ISO-NE EMM (partly).** It says the logic tends to overstate reserve and energy prices under certain conditions, because the pricing model leaves out unscheduled capacity below EcoMin. It recommends a fix, not removal.

The rule also moves money for virtual bids (financial bids made without a physical asset). According to the PJM IMM, from 2021-09-01 through 2026-09-30 it moved cumulative profits by -\$586.8 million for INCs (virtual supply), +\$742.9 million for DECs (virtual demand) and +\$21.5 million for UTCs (up-to-congestion). The reason the monitor gives is that the rule raises real-time prices more than day-ahead prices. A DEC buys day-ahead and sells in real time, so it gains; an INC does the reverse.

## Calculation

### Dispatch run and pricing run

::: formul
Dispatch run, with commitment $u_g\in\{0,1\}$ fixed:

$$\min_{p}\ \sum_g c_g\,p_g\quad\text{s.t.}\quad\sum_g p_g=D\ \ (\lambda),\qquad u_g P^{\min}_g\le p_g\le u_g P^{\max}_g$$

Pricing run, where fast-start unit $F$ has a continuous $u_F$ and a composite offer:

$$\min_{p}\ \sum_{g\ne F} c_g\,p_g+c^{comp}_F\,p_F\quad\text{s.t.}\quad\sum_g p_g=D\ \ (\lambda),\qquad 0\le p_F\le u^{disp}_F P^{\max}_F$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $p_g$ | The unit's MW | MW | A set point in the dispatch run; only a calculated value in the pricing run |
| $c_g$ | Energy offer | \$/MWh | M11 §2.7.1 |
| $D$ | Load, here on a single bus | MW | In practice the same balance and transmission constraints, M11 §2.1 |
| $\lambda$ | Shadow price of the balance constraint; on a single bus, the LMP | \$/MWh | The pricing-run value settles |
| $P^{\min}_g$, $P^{\max}_g$ | EcoMin, EcoMax | MW | M11 §2.1 |
| $u^{disp}_F$ | Commitment in the dispatch run | 0 or 1 | In PJM, if it is 0 it stays 0 in the pricing run, M11 §2.1 |

The real problem also carries reserves, losses and transmission constraints. This is a simplified single-bus form.

### Composite offer

::: formul
$$c^{comp}_{g,s}=c_{g,s}+\frac{SU_g}{P^{\max}_g\times MRT_g}+\frac{NL_g}{P^{\max}_g}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $c^{comp}_{g,s}$ | Composite offer on offer segment $s$ | \$/MWh | M11 §2.7.1, §5.2.7.2 |
| $c_{g,s}$ | Incremental Energy Offer | \$/MWh | Same |
| $SU_g$ | Start-Up Cost | \$ | Applies only during the minimum run time |
| $NL_g$ | No-Load Cost | \$/h | Applies as long as the unit runs |
| $P^{\max}_g$ | EcoMax. Emergency Max if PJM declares an emergency | MW | M11 §2.7.1 |
| $MRT_g$ | Minimum Run Time | h | In PJM real time, a time shorter than 5 minutes counts as 5 minutes. Day-ahead uses 1 hour, M11 §5.2.7.2 |

This formula is not universal. How no-load is spread, how run time is rounded and what cap applies differ by market.

| ISO | Eligibility | Cost treatment | Run time and cap | Offline units in pricing | Source |
|---|---|---|---|---|---|
| PJM | Notification + start-up 1 hour or less, minimum run time 1 hour or less (load response: minimum down time) | The formula above. Day-ahead and real-time | Composites above \$1,000 are screened. Above \$2,000, amortized start-up and then no-load can be capped | No | M11 §2.1, §2.3.6.3, §2.7.1, §5.2.7.2 |
| MISO | Starts and delivers energy within 10 minutes, minimum run 1 hour or less, not fuel limited | $On\times(SU/N+NL)$ in the objective function, day-ahead and real-time | $SU/N$ only in the $N$ hours after commitment; in real time $N$ is rounded up to 5 minutes. A verified offer can set the price up to \$2,000/MWh | Yes, under conditions | BPM-002 §4.3, Att. B §7, §7.1.2, Att. D §6.1.2 |
| NYISO | Responds within 30 minutes, minimum run 1 hour or less, flexible offer | Adjusted Dispatch Costs: the minimum average offer cost. The offer curve above it. Day-ahead and real-time | Flat up to the cost-minimizing output. Start-up counts in the start hour day-ahead and in about the first 15 minutes in real time | Yes; 10-minute Fixed Block Units are treated as flexible in the second pass | MST §2.6, §17.1.1.2, §17.1.2.1.2.2 |
| ISO-NE | Rapid Response Pricing Asset (for a generator: notification + start-up 30 minutes or less, minimum run and down time 1 hour or less), committed by the ISO, dispatchable, not self-scheduled | $c+SU/(P^{\max}MRT)+NL/P^{\max}$, real-time only | Run-time floor of 15 minutes, result at most \$2,000/MWh | The text speaks only of committed units | MR1 III.2.4, Section I.2.2 |
| SPP | FSR (Fast-Start Resource): at minimum output within 10 minutes of notice, minimum run 1 hour or less; committed by SPP, not self-committed | $c+SU/(P^{\max}MRT)+NL/(P^{\max}MRT)$, day-ahead and RTBM (the real-time market) | Run time rounded up to the interval; 1 hour in day-ahead. The energy offer cap applies to the composite | The text speaks only of committed units | Protocols 121 §3.1.1; SPP MMU 2025 |
| CAISO | No fast-start pricing as of 2026-06. Markets+ includes it | | | | Potomac ISO-NE EMM 2025 and BPA 2025, two secondary sources |
| ERCOT | Not taught here: the ERCOT protocols do not open from this network. The closest structure we could read about is the RDPA (reliability deployment price adder), which comes from a second, counterfactual run | | | | Potomac ERCOT 2025, secondary |

In MISO, an offline fast-start unit enters pricing if either condition holds: SCED cannot meet the energy or reserve requirement, or a constraint that MISO monitors is violated and the unit's shift factor is at least 6% in absolute value (Att. B §7.1.2). In real time the commitment cost of such a unit is spread over the shorter of its minimum run time and 1/3 hour (Att. D §6.1.2.2).

### The ELMP form

MISO does not write a composite. It puts the commitment variable straight into the objective function. The hourly day-ahead form is below; in real time the cost terms are also divided by 12, because the interval is 5 minutes (Att. D §6.1.2.1).

::: formul
$$\min\ \sum_r\sum_s c_{r,s}\,p_{r,s}+\sum_{r\in FSR}On_r\Big(\frac{SU_r}{N_r}+NL_r\Big)+\dots$$

$$0\le On_r\le 1,\qquad On_r\,Min_r\le p_r\le On_r\,Max_r$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $On_r$ | Continuous commitment share | Between 0 and 1 | BPM-002 Att. B §7.2.1.1 |
| $N_r$ | Minimum run time. Day-ahead, an offline unit's time is rounded up to the hour; in real time it is rounded up to 5 minutes | h | Att. B §7.1.2.1, §7.1.2.2, Att. D §6.1.2 |
| $Min_r$, $Max_r$ | Unit limits, scaled by $On_r$ | MW | Att. B §7.2.1.2, §7.2.1.4 |

With a flat offer, one MW costs $c+(SU/N+NL)/Max$. With $N=1$ this is identical to PJM's composite.

### Convex hull price and the duality gap

There is a theoretical benchmark for this kind of price, the **convex hull price**. FERC's 2016 proposal, which it later withdrew, mentions it as a mathematical technique that lets start-up and no-load costs affect prices (81 FR 96394). The price maximizes the Lagrangian function built from the units' actual, non-convex cost structure.

::: formul
$$L(\lambda)=\lambda D+\sum_g\min_{(u,p)\in X_g}\big[C_g(u,p)-\lambda p\big],\qquad \lambda^{CH}=\arg\max_\lambda L(\lambda)$$

$$\text{Uplift}(\lambda)=\sum_g\big[\pi^{*}_g(\lambda)-\pi_g(\lambda)\big]=C^{*}-L(\lambda)$$
:::

| Term | Meaning | Unit |
|---|---|---|
| $X_g$ | The unit's actual feasible set: off, or between EcoMin and EcoMax | |
| $C_g$ | Cost including start-up, no-load and energy | \$ |
| $C^{*}$ | Optimal cost of the true commitment problem | \$ |
| $\pi^{*}_g(\lambda)$ | The unit's best profit at price $\lambda$ | \$ |
| $\pi_g(\lambda)$ | Its actual profit at the dispatched MW | \$ |
| $C^{*}-L(\lambda^{CH})$ | Duality gap | \$ |

The second line shows why this matters. If load pays $\lambda D$ and that money goes to generators, the total "lost profit" the price leaves behind is exactly $C^{*}-L(\lambda)$. The hull price is the price that makes this gap smallest. Uplift does not reach zero, because the real system is not convex. The identity is an algebraic result and was checked in code for the example. It has not been tested on real ISO data.

In one period with flat offers, letting $On$ vary between 0 and 1 is the same as replacing the unit's feasible set with its convex hull. The relaxed price and the hull price then coincide, as in parts A to C below. Real rules relax only fast-start units and spread start-up over hours, so they need not coincide there. This paragraph is this lesson's derivation, not a tariff rule.

### Uplift items

::: formul
Make-whole, simplified for a single window:

$$MW_F=\max\big(SU+NL\,h+c_F\,p_F\,h-LMP\,p_F\,h,\ 0\big)$$

PJM Dispatch Differential LOC, per 5-minute interval:

$$RAC^{price}=Q^{exp}\times LMP-\text{Offer}(Q^{exp})$$

$$RAC^{disp}=\max(Q^{disp}LMP,\ Q^{meter}LMP)-\min\big(\text{Cost}(Q^{disp}),\ \text{Cost}(Q^{meter})\big)$$

$$DDLOC=\max(RAC^{price}-RAC^{disp},\ 0)$$

PJM general LOC, pool-scheduled unit, per 5-minute interval:

$$LOC=\max\Big(\frac{LOC\ Dev\times LMP-\text{Total LOC Offer}}{12},\ 0\Big)$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $h$ | Window length | h | Actual netting varies by ISO |
| $Q^{exp}$ | Desired MW at the LMP under the Final Offer, limited by the stability limit | MW | M28 §5.2.9 |
| $Q^{disp}$ | SCED set point | MW | Same |
| $Q^{meter}$ | 5-minute revenue data MW | MW | Same |
| $\text{Offer}(Q)$, $\text{Cost}(Q)$ | Integral up to $Q$ under the Final Offer | \$ | Same |
| $RAC$ | Revenue above cost | \$ | Same |
| $LOC\ Dev$ | Desired MW minus actual output | MW | M28 §5.2.6.1 |
| Total LOC Offer | Integral over LOC Dev of the higher of the Committed Offer and the Final Offer | \$/h, divided by 12 | Same |

DDLOC is calculated only in the balancing market. Only a pool-scheduled or dispatchable self-scheduled unit dispatched for energy alone receives it. A unit dispatched for regulation or ancillary services, or manually directed for transmission, cannot (M28 §5.2.9). It is charged RTO-wide in proportion to real-time load plus exports, excluding losses and Direct Charging Energy (M28 §5.3.6). General LOC is charged to deviations, virtual bids included (IMM 2026 Q3 Section 4, Table 4-2).

::: dikkat
**LOC and DDLOC are two separate items.** LOC is paid when PJM reduces a unit for transmission or reliability. DDLOC is paid when a unit is held back only because the pricing run and the dispatch run diverge. In 2025, PJM's LOC was \$43.0 million and its DDLOC \$2.1 million. In January to September 2026 they were \$208.9 million and \$6.9 million. Do not add the two together and attribute the sum to fast-start pricing.
:::

## Example

::: ornek
**What kind of numbers these are.** Parts A, B, C, D, E and F are illustrative, not market data. The figures in part G are real and dated. The calculations were run in Python, and the LPs were solved with HiGHS.

**A. One hour, two units (illustrative).** Load is 220 MW. A is online at \$30, 0-200 MW. F is fast-start at \$50, EcoMin 50 MW, EcoMax 100 MW, no-load \$500/h, start-up \$1,000, MRT 1 hour.

1. **Commitment.** A alone delivers 200 MW, which is not enough for 220 MW. F comes on. F cannot go below 50 MW, so A drops to 170 MW.
2. **Cost.** A 5,100, F energy 2,500, no-load 500, start-up 1,000. Total $C^{*}$ = **\$9,100**. F's share is \$4,000, an average of \$80/MWh at 50 MW.
3. **Dispatch run.** F is fixed at EcoMin. The only unit that can move is A. **LMP \$30**.
4. **Composite.** The start-up term is 1,000 / (100 × 1) = 10. The no-load term is 500 / 100 = 5. Total 50 + 10 + 5 = **\$65**. This is F's average cost at 100 MW.
5. **Pricing run.** F is flexible over 0-100 MW at an offer of \$65. A rises to 200 MW and F supplies the last 20 MW. **LMP \$65**. Physical dispatch stays at A 170, F 50.
6. **Make-whole at \$65.** F's revenue is 50 × 65 = 3,250 against a cost of 4,000. Make-whole is **\$750**.
7. **DDLOC at \$65.** At \$65, A wants 200 MW and produces 170 MW. $RAC^{price}$ = 200 × 65 - 200 × 30 = 7,000. $RAC^{disp}$ = 170 × 65 - 170 × 30 = 5,950. The difference is **\$1,050** as an hourly equivalent, \$87.50 per 5-minute interval.

| Price | Load pays | A energy revenue | F energy revenue | Make-whole | DDLOC | Total uplift | Load + uplift |
|---|---:|---:|---:|---:|---:|---:|---:|
| \$30, dispatch | 6,600 | 5,100 | 1,500 | 2,500 | 0 | **2,500** | 9,100 |
| \$65, pricing | 14,300 | 11,050 | 3,250 | 750 | 1,050 | **1,800** | 16,100 |
| Difference | +7,700 | +5,950 | +1,750 | -1,750 | +1,050 | **-700** | +7,000 |

Uplift falls by \$700. The load's energy bill rises by \$7,700. The net \$7,000 is A's margin: 5,950 of energy and 1,050 of DDLOC. F ends at zero profit in both rows. Production cost stays at \$9,100, because the dispatch does not change.

**B. The same hour, MISO form (illustrative).** The variables are $p_A$, $p_F$, $On$. The objective is 30 $p_A$ + 50 $p_F$ + 1,500 $On$. The constraints are 50 $On$ ≤ $p_F$ ≤ 100 $On$.

1. For 20 MW, $On$ can be anywhere from 0.2 to 0.4. The cheapest is 0.2.
2. One MW from F costs 50 + 1,500 / 100 = \$65.
3. The LP gives $p_A$ = 200, $p_F$ = 20, $On$ = 0.2, a price of **\$65** and an objective of 7,300.

**C. Hull price and uplift (illustrative).** The dual $L(\lambda)$ was scanned without an LP, on a 1-cent grid over 0-120. The peak is at \$65, with a value of **\$7,300**. The gap is 9,100 - 7,300 = **\$1,800**.

| $\lambda$ | $L(\lambda)$ | $C^{*}-L$ | A's lost profit | F's lost profit |
|---:|---:|---:|---:|---:|
| 30 | 6,600 | 2,500 | 0 | 2,500 |
| 40 | 6,800 | 2,300 | 300 | 2,000 |
| 50 | 7,000 | 2,100 | 600 | 1,500 |
| 60 | 7,200 | 1,900 | 900 | 1,000 |
| **65** | **7,300** | **1,800** | **1,050** | **750** |
| 70 | 6,900 | 2,200 | 1,200 | 1,000 |
| 80 | 6,100 | 3,000 | 1,500 | 1,500 |

In every row the two right-hand columns add up to $C^{*}-L$. Up to \$65, F's column is its make-whole. Above \$65, F's column also includes the profit F forgoes, because F now wants 100 MW. The slope of $L$ is +20 MW below \$65 and -80 MW above it. These are load minus relaxed supply: 220 - 200 and 220 - 300. The hull price is where that difference changes sign.

**D. The next hour, and other loads (illustrative).**

1. Let load stay at 220 MW in the second hour. The MRT has passed, so the start-up term drops out. The composite is 50 + 5 = **\$55**. Load pays \$12,100. Make-whole is 3,000 - 2,750 = \$250, DDLOC is (55 - 30) × 30 = \$750, and uplift is **\$1,000**.
2. Let load be 270 MW. F is freed from EcoMin: A 200, F 70. The dispatch LMP is **\$50** and the pricing LMP **\$65**. Make-whole falls from \$1,500 to \$450. A is already at full output, so DDLOC is zero. The gap is \$450, again equal to uplift.
3. Let load be 190 MW. A alone is enough. F does not come on (\$5,700 against \$8,200), the pricing run cannot use it, and the LMP stays at \$30.

**E. Three units, a tight hour (illustrative).** Load is 112 MW. A at \$20, 0-60 MW. B at \$35, 0-40 MW. C is fast-start at \$50, EcoMin 20, EcoMax 50, no-load \$200, start-up \$1,000, MRT 1 hour.

1. Dispatch: A 60, B 32, C 20. LMP **\$35**. C's cost is 2,200 and its revenue 700, so make-whole is \$1,500.
2. Composite 50 + 1,000 / 50 + 200 / 50 = **\$74**.
3. Pricing: A 60, B 40, C 12. LMP **\$74**.
4. C's revenue is 20 × 74 = 1,480, and make-whole is **\$720**.
5. At \$74, B wants 40 MW and produces 32 MW. $RAC^{price}$ = 40 × 39 = 1,560, $RAC^{disp}$ = 32 × 39 = 1,248. DDLOC is **\$312**.
6. Total uplift is 1,032, a drop of \$468. Gap check: 4,520 - 3,488 = 1,032.
7. For 112 MW, load pays \$8,288 instead of \$3,920, \$4,368 more.

**F. General LOC (illustrative).** PJM reduces a unit by 40 MW for transmission. The LMP is \$62 and the offer \$45. Per interval, (40 × 62 - 40 × 45) / 12 = **\$56.67**. Over an hour, **\$680.00**.

**The same unit under different rules (illustrative).** F from part A, with a flat \$50 offer.

| Minimum run time | PJM real-time, ISO-NE | SPP | PJM day-ahead |
|---:|---:|---:|---:|
| 1 hour | \$65 | \$65 | \$65 |
| 0.5 hour | \$75 | \$80 | \$65 |
| 0.25 hour | \$95 | \$110 | \$65 |

In ISO-NE a 6-minute MRT is also raised to 15 minutes, so the result is again \$95. SPP's own example shows the difference too: offer \$15, start-up \$100, no-load \$50, EcoMax 10 MW, MRT 26 minutes. Day-ahead \$30, RTBM \$45. The PJM form would give the same unit \$40 in real time. This is not a typo; the SPP rule divides no-load by run time as well, on purpose.

NYISO looks at the curve. Take the start hour in the day-ahead market, and say F offers its first 80 MW at \$50 and its last 20 MW at \$58. The minimum average cost is **\$66.60** at 100 MW and \$68.75 at 80 MW. The curve becomes a flat \$66.60. The PJM form gives the same segments \$65 and \$73.

**G. Real numbers.**

1. PJM real time, January to September 2026, load-weighted: PLMP (pricing-run LMP) \$74.98, DLMP (dispatch LMP) \$66.07. The gap is **\$8.90** in the monitor's own rounding. Day-ahead the sign flips: PLMP \$72.73, DLMP \$74.39, a gap of **-\$1.66**. That is not fast-start at work. It is the penalty factor, \$30,000 in the dispatch run against \$2,000 in the pricing run. In the hour from 7:00 on 2026-01-27 the day-ahead dispatch price was \$5,060 above the pricing price.
2. MISO day-ahead, 2026-11-01: 2,628 nodes × 24 hours = 63,072 node-hours. Ex-ante and ex-post differ by at least half a cent in 39,963 rows (63.4%). The average difference is \$0.071 across those rows and \$0.045 across all rows. The largest difference is \$2.53, `CLEC.HOLCRKSOL` HE16. `INDIANA.HUB` HE18: ex-ante \$68.27, ex-post \$68.36, a difference of \$0.09. This is a single mild day. Do not generalize the narrow gap to tight days.
3. PJM uplift, 2025: \$764.8 million in total, of which \$2.1 million was DDLOC, or 0.27%. January to September 2026: \$1,405.8 million and \$6.9 million, or 0.49%, and \$5.1 million of that DDLOC came from two days, July 3 and 4. The DDLOC rate averaged \$0.010/MWh in those nine months, with a daily maximum of \$0.851/MWh. In the toy example DDLOC is 58.3% of uplift. That share does not represent reality. It shows the mechanism, not the scale.
:::

::: dikkat
**"Fast-start pricing lowers uplift" is an incomplete sentence.** In the example uplift falls by \$700 while the load's bill rises by \$7,700. In PJM, for January to September 2026, DDLOC was \$6.9 million and the monitor's estimate of the price effect is \$5.6 billion. The main item is the price. This is also where the MISO IMM's defense rests: price formation becomes more efficient. This lesson does not settle that debate.

**F does not produce 20 MW just because the price points to 20 MW.** The MW in the pricing run go to no one as an instruction. The MW in settlement come from dispatch. That is why F's make-whole does not fall to zero: the composite is the average cost at EcoMax, and F runs at EcoMin.
:::

## Lab

Set load to 190, 220 and 270 MW, then use the ISO-NE and SPP presets ("ISO-NE, 15 minutes" and "SPP, half an hour") to see how a short minimum run time changes the composite and the uplift.

{{lab:fast-start}}

## Where to find it in the data

::: veri
| System | Dispatch-side price | Settled price | Fields |
|---|---|---|---|
| MISO day-ahead | `YYYYMMDD_da_exante_lmp.csv` | `YYYYMMDD_da_expost_lmp.csv`, between 13:30 and 16:30 EPT | Rows `Node`, `Value` = `LMP`, `MCC`, `MLC`, columns `HE 1` - `HE 24`, hours always in EST |
| MISO real-time | `YYYYMMDD_5min_exante_lmp.xlsx`, API `GetExAnteLmp` | API `GetRealTimeFiveMinExPost`, `YYYYMMDD_rt_lmp_prelim.csv`, `YYYYMMDD_rt_lmp_final.csv` | The hourly value is the time-weighted average of the 5-minute ex-post prices |
| MISO live summary | `GetLmpConsolidatedTable` block `DayAheadExAnteLMP` | Same API, `DayAheadExPostLMP` | 316 nodes on 2026-12-28 |
| PJM | The Data Miner 2 API guide lists no DLMP feed. Monthly averages are in the IMM 2026 Q3 report, Section 3, Table 3-32 | Data Miner 2 `da_hrl_lmps`, `rt_unverified_fivemin_lmps`, `rt_fivemin_hrl_lmps`, `rt_hrl_lmps` | `total_lmp_da` and its real-time counterpart |
| SPP | DLMP is defined in the protocols; no published file was found | `DA-LMP-SL`, `RTBM-LMP-SL` | `LMP`, `MEC`, `MCC`, `MLC` |
| NYISO | Not found | `damlbmp`, `realtime` | `LBMP ($/MWHr)` |
| ISO-NE | Not found | `lmp_5min_YYYYMMDD_HH-HH.csv`, `lmp_rt_final_YYYYMMDD.csv` | `LMP` |
| ERCOT | Not covered in this lesson | `NP6-788-CD`, EWS `RT15MinPriceAdders` | `RTRDPA` is the counterfactual adder |
| PJM uplift | | IMM 2026 Q3 Section 4, Table 4-15 | `Lost opportunity cost` and `Dispatch differential LOC` rates, \$/MWh |

The published LMP is the settled price, that is, the pricing-run value. In the feeds checked for this lesson, only MISO publishes both prices side by side. Uplift by unit is not secret in PJM: Data Miner 2 has a `gen_specific_uplift_credit` feed (generator, zone, credit category, amount), and the monitor names the ten units that received the most DDLOC (Table 4-25). PJM's field names come from its Data Miner 2 API guide and ERCOT's from its developer pages. NYISO's come from the code of the `gridstatus` client, a secondary source. No live row from these three was opened. The MISO files were read again on 2026-12-28.
:::
