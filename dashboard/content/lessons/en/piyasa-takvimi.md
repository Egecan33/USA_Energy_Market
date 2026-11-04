---
id: piyasa-takvimi
track: gecis
title: "A market day: from day-ahead to five-minute dispatch"
minutes: 20
status: taslak
as_of: 2026-11-01
updated: 2026-11-04
labs: []
source_metadata_lang: tr
sources:
  - title: "PJM Manual 11: Energy & Ancillary Services Market Operations, Rev. 137, yürürlük 2026-07-28"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf"
    section: "§2.3.1 (zaman çizelgesi), §2.5.1 (ASO), §2.5.2 (IT SCED), §2.5.3.3 (target time, ATM), §2.5.3.4, §2.5.4 (intra-day RAC tablosu), §5.2.6 (RSC, SPD, SFT)"
  - title: "PJM Manual 28: Operating Agreement Accounting, Rev. 104, yürürlük 2026-03-01"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf"
    section: "§1A.1 (yükün saatlik verisi beş dakikalık aralıklara eşit yazılır)"
  - title: "MISO BPM-002 Energy and Operating Reserve Markets, r26, yürürlük 2025-09-30"
    url: "https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip"
    section: "Exhibit 2-1 (zaman çizelgesi, PDF s. 25), §9.1.5.1 (saatlik ortalama LMP)"
  - title: "MISO BPM-005 Market Settlements, MS-OP-029 r59"
    url: "https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip"
    section: "PDF s. 190, 193 (RT_ASSET_EN_HR, saatlik real-time LMP)"
  - title: "SPP Integrated Marketplace Protocols v120, 2026-10-16, yürürlükte"
    url: "https://www.spp.org/Documents/78065/Integrated%20Marketplace%20Protocols%20120.zip"
    section: "§3.1.1 (dispatch ve pricing solution), §4.3.1, §4.3.2, §4.4.1, §4.4.2"
  - title: "NYISO Market Services Tariff, yayım 2026-10-29"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "§4.2.1.1, §4.2.5, §17.1.2.1.1"
  - title: "Potomac Economics, 2025 NYISO State of the Market Report (ikincil kaynak: RTC ritmi)"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf"
    section: "RTC: 15 dakikada bir, 2.5 saatlik ufuk"
  - title: "ISO-NE Market Rule 1, yürürlük 2026-11-01"
    url: "https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf"
    section: "III.1.10.1A, III.1.10.8(b), III.1.10.9, III.2.5(b), III.3.2.1"
  - title: "FERC Order 825, 81 FR 42882, 2016-06-30"
    url: "https://www.govinfo.gov/content/pkg/FR-2016-06-30/pdf/2016-15196.pdf"
    section: "Uzlaştırma aralığının dağıtım aralığına eşitlenmesi, kıtlık fiyatı tetiği"
  - title: "Potomac Economics, 2025 State of the Market Report for ERCOT (ikincil kaynak)"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf"
    section: "PDF s. 8-9, 74 (DRUC, HRUC); s. 27 (15 dakikalık uzlaştırma); s. 160 (2025-12-05 ortak optimizasyon)"
  - title: "ERCOT public API spec"
    url: "https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json"
    section: "NP6-788-CD, NP6-905-CD alanları"
  - title: "BPA, EIM 101 Workshop, 2018-09-13 (ikincil kaynak: batı piyasası saat içi akışı)"
    url: "https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20180913-september-13-2018-eim-101-workshop.pdf"
    section: "T-75, T-55, T-40; FMM ve RTD yerleşimi, slayt grafiği"
  - title: "gridstatus, caiso.py (ikincil kaynak: CAISO koşu kodları ve alanlar)"
    url: "https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso.py"
    section: "market_run_id değerleri, INTERVALSTARTTIME_GMT"
  - title: "Monitoring Analytics, PJM Q2 2026 State of the Market, Section 1"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf"
    section: "s. 29, 38 (DLMP ve PLMP, 2026 ilk yarı)"
  - title: "FERC Order 809, 80 FR 23198, 2015-04-24"
    url: "https://www.govinfo.gov/content/pkg/FR-2015-04-24/pdf/2015-09275.pdf"
    section: "Tablo 7 ve 8 (gaz nomination döngüleri)"
  - title: "REglobal, 2026-08-03 (basın: CAISO day-ahead süreleri ve EDAM)"
    url: "https://reglobal.org/new-us-western-grid-edam-markets-redefining-wholesale-power-across-the-west/"
    section: "Mayıs 2026'da 13:00 hedefinin kaçırılması"
  - title: "Tennessee Gas Pipeline tarifesi, NAESB WGQ 1.3.2 aktarımı"
    url: "https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf"
    section: "GT&C Art. IV §2(d), sayfalar yürürlük 2016-04-01"
quiz:
  - q: "In MISO, the day-ahead gate for operating day 2026-07-15 is 10:30 EPT on the previous day. MISO keeps its day in EST all year. How many hours are there from the gate to the start of HE1?"
    choices:
      - "13.0 hours"
      - "13.5 hours"
      - "14.5 hours"
      - "15.5 hours"
    answer: 2
    why: "In summer, EPT means EDT. HE1 starts at 00:00 EST, which is 01:00 EDT. From 10:30 EDT to 01:00 EDT the next day is 14.5 hours. In November the same calculation gives 13.5 hours, because the two clocks agree. The 13.5 choice misses that the gate time and the file time are in different time zones."
  - q: "PJM posted results at 13:20. It is now 15:00 on the day before the operating day. You want to change your HE1 offer for the next day. What happens?"
    choices:
      - "You can change it, because the deadline is 22:55, 65 minutes before HE1"
      - "You cannot change it now. The rebid window closed at 14:15. It reopens at 18:30 and runs until 22:55 for HE1"
      - "You cannot change it, because offers never change after the day-ahead gate"
      - "You can change it, but only after the RAC run starts"
    answer: 1
    why: "Manual 11 §2.3.1 defines two windows. The first runs from the posting of results to 14:15. The second opens at 18:30 and closes 65 minutes before the operating hour. In the 4.25 hours between them, the RAC run works with the current offers. Reading the 65-minute rule on its own leads to the first choice."
  - q: "The plant in the example sold 100 MW day-ahead and produced 94.583 MWh. The hourly average RT LMP is $58.25. The simple calculation (94.583 − 100) × 58.25 gives −$315.52. The actual five-minute balancing amount is −$372.92. Why do they differ?"
    choices:
      - "Rounding error"
      - "The deviation was concentrated in the intervals when the price was high. The deviation's own weighted price is about $68.85"
      - "The difference comes from the $50 day-ahead price"
      - "PJM does not use weights when it converts five-minute prices to an hourly price"
    answer: 1
    why: "The balancing amount multiplies the deviation in each interval by that interval's price. The plant dropped to 85 MW in the $72 and $75 intervals. A simple average erases that coincidence. The difference is −$57.40. Load is a different case: PJM spreads load's hourly MWh evenly across the intervals, so for load the hourly average gives the right answer."
  - q: "On 2026-11-01, ISO-NE hours arrive as HE01, HE02, HE02X and HE03. Which label in the MISO file carries the same moment as ISO-NE HE02X?"
    choices:
      - "MISO HE1"
      - "MISO HE2"
      - "MISO HE3"
      - "MISO has no such hour, because the MISO day has 24 hours"
    answer: 1
    why: "HE02X starts at 01:00 EST, which is 06:00 UTC. In MISO the start is d + (h − 1) + 5 hours. For h = 2 that gives 06:00 UTC. ISO-NE HE02, by contrast, coincides with MISO HE1. If you join the labels with int(hour), every row that day shifts by one hour."
  - q: "SPP posts day-ahead results by 13:00 CPT. On the gas side, the Timely cycle closes at 13:00 CCT. In the worst case, how many minutes does the plant have left?"
    choices:
      - "0 minutes"
      - "30 minutes"
      - "60 minutes"
      - "120 minutes"
    answer: 0
    why: "CPT and CCT are the same clock: both are US Central time. The difference is zero. PJM and MISO, which post results at 13:30 EPT, leave 30 minutes, because 13:00 CCT is 14:00 EPT. The 60-minute choice comes from converting the gas time to Eastern and forgetting to convert SPP. SPP also publishes LMPs after the dispatch results."
---

A day in the US organized electricity markets does not produce a single price. Several calculations run one after another for the same hour: day-ahead clearing, extra unit commitment for reliability, dispatch and pricing every five minutes, then verification and settlement. Each step has its own deadline, its own inputs and its own price file. If you do not know this calendar, you cannot tell which run a price came from, whether an offer can still change, or how to line up two markets' files. The mistakes also turn straight into money. In this lesson's example, the hourly shortcut gets a plant's balancing settlement wrong by \$57.40.

## How it works

In this lesson, **D** is the operating day and **D-1** is the day before it. Hours are counted as **HE** (hour ending): HE1 runs from 00:00 to 01:00. EPT and CPT are the prevailing time in the Eastern and Central zones on that day: daylight time in summer, standard time in winter.

Five large markets share the same skeleton: PJM, MISO, SPP, NYISO and ISO-NE. Day-ahead clearing comes first. Next comes a reliability check against the operator's own load forecast. Five-minute dispatch runs last. The two core problems being solved are the same everywhere. SCUC (security-constrained unit commitment) chooses which units run; it is an integer problem. SCED (security-constrained economic dispatch) takes that choice as fixed and finds the megawatts; it is a linear program, and the prices are its dual variables. The "SCUC and SCED" lesson covers the details. Here, what matters is the order and the clock.

Take PJM as the reference. The calendar comes from Manual 11 Rev. 137 (effective 2026-07-28), and all times are EPT.

| When | Step | What happens |
|---|---|---|
| D-1, 11:00 | Day-ahead gate | Energy and reserve offers, fixed and price-sensitive demand, increment offers and decrement bids (financial virtual positions), Up-to Congestion transactions, demand response and interchange all close here |
| 11:00 to 13:30 | Clearing | RSC builds the 48-hour commitment with a mixed-integer solver. SPD takes that commitment and uses a linear program to produce MW, LMPs and reserve prices. SFT runs AC contingency analysis and feeds violations back to SPD as constraints |
| Before 13:30 | Results | Hourly schedules and LMPs are posted |
| Results to 14:15 | Rebid window | The Generation Rebidding Period. Participants change their offers for real time. A unit self-scheduled in day-ahead cannot be switched to economic status |
| 14:15 | RAC run | Reliability Assessment and Commitment. A second commitment using current offers, availability and PJM's load forecast. The objective is to minimize the startup and no-load cost of the units it adds |
| 18:30 to 65 minutes before the hour | Second offer window | Offers can change again |
| Throughout D | Intra-day RAC | Target times are 09:00, 14:15 and 18:00. All three are aligned with the NAESB gas cycles |
| Half an hour ahead | ASO | Selects regulation and inflexible reserves. It does not calculate prices |
| Continuous | IT SCED | Produces a multi-interval solution with a two-hour look-ahead. It gives commitment recommendations |
| Every five minutes | RT SCED, then LPC | SCED produces the dispatch signal. LPC (Locational Price Calculator) calculates the price shortly afterwards |
| After the day | Verification | Prices pass through unverified, verified and settlements-verified tiers |

Three points explain this sequence.

**Day-ahead is a financial position.** The cleared quantity is locked in at the day-ahead price. None of the later steps change that quantity; they only price the deviation from it. If RAC brings a unit online later, the only thing added for that unit is a real-time schedule. If market revenue does not cover the unit's as-bid cost, the unit receives a make-whole payment. In MISO, that payment shows up in the RT RSG reports.

**The reliability run answers a different question.** Day-ahead clears against the demand participants bid. RAC and its counterparts look at the operator's own load forecast. Where the two differ, they add units. The objective function is different too. RAC minimizes the startup and no-load cost of the extra units, not the cost of energy.

**In real time, dispatch and pricing are two separate calculations.** In PJM, RT SCED dispatches and LPC prices. In SPP, the "dispatch solution" and the "pricing solution" run independently: the quantities come from the first and the prices from the second. The gap is not small. PJM's market monitor reported a pricing-run LMP of \$72.54 and a dispatch LMP of \$67.22 for the first half of 2026, a difference of \$5.32/MWh. The "Dispatch run, pricing run and fast-start" lesson explains why.

FERC Order 825 (2016) requires every FERC-jurisdictional RTO and ISO to settle on the same interval it dispatches. That is why real-time settlement is five-minute. ERCOT operates in Texas under PUCT oversight and is treated as outside this rule. That reading of the rule's scope has not been checked against the rule text. ERCOT dispatches every five minutes and settles every 15 minutes.

::: dikkat
**PJM's gate is 11:00.** Older training material may show a different time. The Manual 11 revision log records a change to §2.3.1 in Rev. 131 (2024-06-27). The time may have moved then; the older revision was not opened. Use the current text.

**13:30 is not a fixed moment.** The manual says results post before 13:30 "or as soon as practicable." ISO-NE's rule likewise says no later than 13:30. On 2026-11-01, ISO-NE posting timestamps fell between 12:42 and 13:24 EST, and 14:42 was seen on 2026-09-14. Tie your automation to the file's arrival, not to a fixed time.
:::

## Calculation

The calculation in this lesson is about time, not price: how many hours before an hour a decision locks, which moment a price describes, and over which interval a balancing amount is calculated. Seven small formulas cover it.

**1. Gate lead time.** Subtract the day-ahead gate from the start of the operating hour. Convert both times to UTC first.

::: formul
$$L_{m,h}=t^{UTC}_{m}(D,1)+(h-1)\ \text{hours}-t^{UTC}_{m}(\text{gate})$$
:::

| Term | Meaning | Unit |
|---|---|---|
| $L_{m,h}$ | In market $m$, time from the gate to the start of hour $h$ | hours |
| $t^{UTC}_{m}(D,1)$ | Start of HE1 on day $D$, by the market's own definition of the day | instant |
| $h$ | Hour ending, 1 to 24 in a 24-hour day | integer |
| $t^{UTC}_{m}(\text{gate})$ | The closing moment on D-1 | instant |

This is where the markets diverge:

| Market | Gate | Results | Reliability step | Real time | Rule |
|---|---|---|---|---|---|
| PJM | 11:00 EPT | Before 13:30 | Rebid until 14:15, then RAC | ASO every half hour; IT SCED, RT SCED and LPC every five minutes | M11 §2.3.1, §2.5 |
| MISO | 10:30 EPT | 13:30 ex-ante, ex-post by 16:30 | Re-offers from 13:30 to 14:30, Post-DA RAC by 18:00, Intraday RAC after 20:00 | Offers close 30 minutes before the hour. UDS every five minutes, setpoints about every four seconds | BPM-002 Exhibit 2-1 |
| SPP | 09:30 CPT | Dispatch at 13:00 CPT, LMPs and MCPs after | Day-Ahead RUC starts at 13:45 CPT or 45 minutes after results, whichever is later. Intra-Day RUC at least every four hours, until 15 minutes before real time | RTBM every five minutes | Protocols v120 §4.3.1, §4.3.2, §4.4.1 |
| NYISO | 05:00 EPT, fuel price updates 04:45 | 11:00 EPT | RTC every 15 minutes, 2.5-hour horizon (secondary source) | RTD every five minutes, five time points, only the first binding | MST §4.2.1.1, §4.2.5, §17.1.2.1.1 |
| ISO-NE | 10:30 EPT | No later than 13:30 EPT | Re-Offer Period, then reserve adequacy runs. Times not traced | Five-minute Unit Dispatch System | MR1 III.1.10.1A, III.1.10.8(b), III.1.10.9, III.2.5 |
| ERCOT | Not verified. From memory only: 10:00 CPT | Not verified. From memory only: 13:30 CPT | DRUC and HRUC exist (secondary source). Times not verified; the Protocols returned 403 from this network | SCED every five minutes, settlement every 15 minutes | IMM report, PDF pp. 8-9, 27, 74 |
| CAISO | Not read | About 13:00 PT (secondary source) | A RUC run exists | HASP, 15-minute FMM, five-minute RTD. Run codes from a secondary source | gridstatus; tariff not read |

The only source for CAISO's within-hour layout is a 2018 BPA slide. Because it was read off a chart, treat it as a guide: base schedules at T-75, T-55 and T-40 (T is the top of the hour), FMM at T-37.5 and T-22.5, RTD ramp points at T-7.5 and T-2.5. There is also a new rule. According to search summaries, EDAM (Extended Day-Ahead Market) started on 2026-05-01 with PacifiCorp, and PGE joined on 2026-10-01. The press reported that results missed the 13:00 target on several days in May 2026. Check these times against CAISO's own text.

**2. Last moment to change an offer.**

::: formul
$$t^{\text{last}}_{h}=t^{\text{start}}_{h}-\Delta_m$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $t^{\text{last}}_{h}$ | Last offer change for hour $h$ | instant | |
| $t^{\text{start}}_{h}$ | Start of hour $h$ | instant | |
| $\Delta_{PJM}$ | PJM closing margin, 65 | minutes | M11 §2.3.1 |
| $\Delta_{MISO}$ | MISO closing margin, 30 | minutes | BPM-002 Exhibit 2-1 |

The formula holds only while the window is open. In PJM, the window is closed between 14:15 and 18:30 on D-1.

**3. Real-time target time and achievable MW.** RT SCED dispatches for a moment ahead, not for now. Manual 11 §2.5.3.3 defines the target as 8 to 10 minutes after the run time, rounded up to the next five-minute boundary. The Achievable Target MW is found in the first five-minute interval; in the second, the unit ramps from that point.

::: formul
$$T=5\left\lceil\frac{t_{\text{run}}+\delta}{5}\right\rceil,\qquad \delta\in[8,10]$$

$$ATM=\min\big(\max(D_{\text{prev}},\ SE-RR^{dn}\times 5),\ SE+RR^{up}\times 5\big)$$
:::

| Term | Meaning | Unit |
|---|---|---|
| $T$ | Target time | minutes |
| $t_{\text{run}}$ | Time the program runs | minutes |
| $\delta$ | Look-ahead lead | minutes |
| $ATM$ | Where the unit will be at the end of the first five minutes | MW |
| $D_{\text{prev}}$ | Last approved SCED dispatch signal | MW |
| $SE$ | State estimator output, the unit's current position | MW |
| $RR^{up}, RR^{dn}$ | Current up and down ramp rates | MW/minute |

The round-up formula is my own notation; the rule text is in words. At a run time whose minute is not a multiple of five, 8 and 10 can land in different intervals. The ATM formula comes straight from the manual.

The form differs in the other markets. In NYISO, each RTD solves five time points spread over 50 to 60 minutes. In MISO, UDS runs between RT-10 and RT-5 and produces the ex-ante LMP. The Ex-Post Calculator then runs SCED-Pricing.

**4. From interval to hour.** 1 MW over a five-minute interval is 1/12 MWh. The hourly price is the time-weighted average of the interval prices.

::: formul
$$E_y=\frac{q_y\,\tau_y}{60},\qquad LMP^{RT}_{hour}=\frac{\sum_y \tau_y\,LMP_y}{\sum_y \tau_y}$$
:::

| Term | Meaning | Unit |
|---|---|---|
| $y$ | Interval within the hour | |
| $\tau_y$ | Interval length | minutes |
| $q_y$ | Average power in the interval | MW |
| $E_y$ | Energy in the interval | MWh |
| $LMP_y$ | Interval price | \$/MWh |

The source is MISO BPM-002 §9.1.5.1: each interval gets a five-minute weight, and a missing interval's weight passes to the last successful interval or to the next successful dispatch interval. ISO-NE III.2.5(b) likewise treats the hourly price as the integral of the five-minute prices. With 12 clean intervals, this formula is a simple average.

**5. Two-settlement accounting.** This is where the calendar's money comes together. For one hour ending, the generator's account is:

::: formul
$$\text{Net}_{g,h}=q^{DA}_{g,h}\,\lambda^{DA}_{g,h}+\sum_{i=1}^{12}\big(q^{RT}_{g,i}-q^{DA}_{g,h}\big)\,\lambda^{RT}_{g,i}\,\frac{1}{12}$$
:::

| Term | Meaning | Unit |
|---|---|---|
| $q^{DA}_{g,h}$ | Quantity cleared day-ahead, constant through the hour | MW |
| $\lambda^{DA}_{g,h}$ | Day-ahead LMP | \$/MWh |
| $q^{RT}_{g,i}$ | Measured average power in interval $i$ | MW |
| $\lambda^{RT}_{g,i}$ | Real-time LMP in interval $i$ | \$/MWh |

The framework is shared, and there is no separate imbalance price. The differences are:

| Market | Difference |
|---|---|
| PJM | A generator can submit hourly or five-minute meter data; the balancing amount is calculated on the five-minute interval (M11 §2, M28 §1A). Load's hourly MWh is spread evenly across the intervals (M28 §1A.1). Three components appear separately: energy, congestion, losses |
| MISO | Load settles at the hourly real-time LMP (`RT_ASSET_EN_HR`, MS-OP-029 r59) |
| SPP, ISO-NE | The settlement interval is five minutes. ISO-NE writes the formula with the opposite sign; the money is the same |
| ERCOT | 15-minute Settlement Point Price. The formula text could not be read from this network |

**6. Hour index.** In MISO files, hours are EST all year, while gate times are EPT. So in MISO the UTC start of an hour follows the same formula every day:

::: formul
$$t^{UTC}_{start}=d+(h-1)\ \text{hours}+5\ \text{hours},\qquad I_d=\frac{60}{\tau}\,N_d$$
:::

| Term | Meaning | Unit |
|---|---|---|
| $d$ | Date, as 00:00 UTC | instant |
| $h$ | Hour ending | integer |
| $N_d$ | Hours in the day. 24 on a normal day, 23 on the spring change, 25 on the fall change | hours |
| $\tau$ | Interval length | minutes |
| $I_d$ | Intervals in the day | count |

This formula does not work in markets that use local labels. How the day changes over depends on the market:

| Market | Fall change | Key |
|---|---|---|
| ISO-NE | 25 hours, `02X` label | Local label with the DST fold (live test) |
| MISO | 24 hours, EST all year | Fixed offset (live test) |
| PJM | `datetime_beginning_utc` | UTC (client code) |
| SPP | `GMTInterval`, `d` suffix in the file name | UTC (guide and client code) |
| NYISO | `Time Zone` column | Column (client code) |
| ERCOT | `DSTFlag`, `RepeatedHourFlag` | Flag (API definition) |
| CAISO | `INTERVALSTARTTIME_GMT` | UTC (client code) |

**7. Margin to the gas deadline.** Gas nomination times are national; electricity times are not. The Timely cycle closes at 13:00 CCT (CCT is Central time). Once results arrive, the plant's remaining time is:

::: formul
$$S_m=t^{UTC}_{Timely}-t^{UTC}_{m,\text{res}}$$
:::

| Term | Meaning | Unit |
|---|---|---|
| $S_m$ | Margin from results to the gas deadline. Negative means results arrive after the deadline | minutes |
| $t^{UTC}_{Timely}$ | Timely nomination deadline, 13:00 CCT | instant |
| $t^{UTC}_{m,\text{res}}$ | The market's latest results time | instant |

The cycle times come from FERC Order 809 and NAESB WGQ 1.3.2. The gas side is covered in the "Gas day" lesson. Here, all that matters is how the two clocks overlap.

## Example

::: ornek
**This is an example.** The plant, balancing amounts and offer figures are made up. The operating day is Wednesday, 2026-11-04. Prices marked "actual" are published data. All numbers were calculated in code.

**Step 1. Gate lead time.** D = 2026-11-04, standard time. Each market on its own day:

| Market | Gate (EST) | Results (EST) | Clearing window | $L_{m,1}$ | $L_{m,24}$ |
|---|---|---|---:|---:|---:|
| PJM | 11:00 | 13:30 | 150 min | 13.0 hours | 36.0 hours |
| MISO | 10:30 | 13:30 | 180 min | 13.5 hours | 36.5 hours |
| SPP | 10:30 | 14:00 | 210 min | 14.5 hours | 37.5 hours |
| NYISO | 05:00 | 11:00 | 360 min | 19.0 hours | 42.0 hours |
| ISO-NE | 10:30 | 13:30 | 180 min | 13.5 hours | 36.5 hours |

SPP is converted to Eastern time here: 09:30 CPT is 10:30 EST. SPP's lead time is counted to its own midnight.

MISO changes in summer. For D = 2026-07-15, the gate is 10:30 EDT, while HE1 starts at 00:00 EST, or 01:00 EDT. $L_{m,1}$ becomes 14.5 hours. The same market looks one hour further ahead than in winter.

**Step 2. Offer windows, PJM.** If results arrive at 13:30, the rebid window runs 45 minutes, to 14:15. The window is then closed for 4.25 hours. After 18:30, the deadline moves hour by hour:

| Hour | Start | Last change |
|---|---|---|
| HE1 | 11-04 00:00 | 11-03 22:55 |
| HE8 | 11-04 07:00 | 11-04 05:55 |
| HE19 | 11-04 18:00 | 11-04 16:55 |

**Step 3. Target time and ATM.** If RT SCED runs at 14:00, both $\delta=8$ and $\delta=10$ give 14:10. A 14:05 run gives 14:15. For a 14:01 run, $\delta=8$ gives 14:10 and $\delta=10$ gives 14:15.

A unit is currently at $SE=100$ MW, its previous signal was 120 MW, and it ramps 3 MW/minute in both directions. The achievable band is 85 to 115 MW. Because the previous signal sits above the band:

$$ATM=\min(\max(120,\ 85),\ 115)=115\ \text{MW}$$

By the target time the unit can reach at most 130 MW. Had the previous signal been 105 MW, it would have fallen inside the band and ATM would be 105 MW.

**Step 4. Hourly price, actual data.** ISO-NE Internal Hub, HE18, 2026-10-15. Twelve published five-minute LMPs (\$/MWh): 74.84, 64.17, 62.56, 64.44, 90.14, 96.24, 96.24, 95.40, 101.92, 104.73, 99.57, 83.78.

The total is 1,034.03. Divided by twelve, that gives **\$86.1692**; the published final hourly price is \$86.17. Within the hour, the price ranged from \$62.56 to \$104.73.

Apply the MISO rule to the same series as a synthetic case: interval 9 goes missing and its weight passes to interval 8, so $\tau_8=10$ and $\tau_9=0$. The result is \$85.6258, \$0.5433 lower.

**Step 5. Two-settlement calculation, hypothetical plant.** The plant sold 100 MW day-ahead for this hour at \$50.00. As the real-time price rose, the plant fell short.

Day-ahead credit: 100 × 50.00 = **\$5,000.00**

| $i$ | $q^{RT}_i$ (MW) | $\lambda^{RT}_i$ (\$/MWh) | $(q^{RT}_i-100)\lambda^{RT}_i/12$ (\$) |
|---:|---:|---:|---:|
| 1 | 100 | 48 | 0.000 |
| 2 | 100 | 47 | 0.000 |
| 3 | 100 | 50 | 0.000 |
| 4 | 90 | 62 | −51.667 |
| 5 | 90 | 70 | −58.333 |
| 6 | 85 | 75 | −93.750 |
| 7 | 85 | 72 | −90.000 |
| 8 | 90 | 66 | −55.000 |
| 9 | 95 | 58 | −24.167 |
| 10 | 100 | 52 | 0.000 |
| 11 | 100 | 50 | 0.000 |
| 12 | 100 | 49 | 0.000 |

The balancing total is **−\$372.92**. Net revenue is 5,000.00 − 372.92 = **\$4,627.08**. The plant produced 94.583 MWh, so it earned \$48.92 per MWh. That is below the day-ahead price, because the plant was short in the most expensive intervals.

**Step 6. Why the hourly shortcut is wrong.** The average RT LMP is \$58.25. The shortcut: (94.583 − 100) × 58.25 = −\$315.52. The error is **\$57.40**. The deviation's actual weighted price is \$68.85.

For load, the shortcut is right. Suppose a load consumes 108 MWh in the hour against a 100 MW day-ahead position. PJM spreads hourly data evenly across the intervals, so each interval carries 8/12 MWh of deviation. The five-minute total is \$466.00, and (108 − 100) × 58.25 is also \$466.00.

**Step 7. Hour index, a real day.** 2026-07-15 MISO HE18: 22:00 to 23:00 UTC, which is 18:00 to 19:00 EDT. In PJM and ISO-NE this hour is **HE19**.

2026-11-01 is the fall change. The day has 25 hours, 300 five-minute intervals and 100 fifteen-minute intervals. The spring change on 2027-03-14 gives 23 hours and 276 intervals. ISO-NE published actual hub prices for four labels that day:

| ISO-NE label | Price (\$/MWh, actual) | Start (UTC) | Local time | Same moment, MISO |
|---|---:|---|---|---|
| HE01 | 40.33 | 04:00 | 00:00 EDT | HE24 of the previous day |
| HE02 | 37.10 | 05:00 | 01:00 EDT | HE1 |
| HE02X | 39.49 | 06:00 | 01:00 EST | HE2 |
| HE03 | 39.33 | 07:00 | 02:00 EST | HE3 |

ISO-NE's 30,175-row file for that day is correct, not a duplicate: 1,207 nodes × 25 hours = 30,175.

**Step 8. Gas margin.** 13:00 CCT is 14:00 EST.

| Market | Latest results | $S_m$ |
|---|---|---:|
| NYISO | 11:00 EST | +180 min |
| PJM | 13:30 EST | +30 min |
| MISO | 13:30 EST | +30 min |
| ISO-NE | 13:30 EST | +30 min |
| SPP | 13:00 CST | 0 min |
| CAISO, secondary source | About 13:00 PST | −120 min |

ISO-NE's 2026-11-01 timestamps (12:42 to 13:24 EST) actually stretch the margin to 36 to 78 minutes.

Then there is the start of the power day. The gas day starts at 09:00 CCT, which is 10:00 EST. So in the East, the **ten hours from HE1 to HE10** of D (41.7% of the 24 hours) belong to the D-1 gas day. In a Central-time market that share is nine hours. That gas day's Timely deadline is 2026-11-02 14:00 EST, **23.5 hours** before PJM's results for D.

That is why PJM places its intra-day RAC targets ahead of the gas cycles. From the table in Manual 11 §2.5.4:

| RAC target (Eastern) | Gas cycle | Gas deadline (Eastern) | Margin | Period targeted |
|---|---|---|---:|---|
| 09:00 | Intraday 1 | 11:00 | 120 min | Same-day evening peak |
| 14:15 | Intraday 2 | 15:30 | 75 min | Same-day evening peak |
| 18:00 | Intraday 3 | 20:00 | 120 min | Next-day morning peak |
:::

::: dikkat
**The hourly real-time price is not just a "reference."** Some texts describe it that way. In MISO, load settles at exactly this price. In PJM, flat load ends up paying the same number. The generator's balancing amount, however, is five-minute. Say first whose account you are calculating.

**A price can have two moments.** MISO publishes both ex-ante and ex-post day-ahead files. In real time, PJM offers unverified, verified and settlements-verified tiers. In MISO, the preliminary file is removed once the final arrives. If you build an analysis on two different tiers, the gap between them can mislead you like a market signal.

**Do not join labels with `int(hour)`.** On 2026-07-15, MISO HE18 and PJM HE18 are different hours. On the fall change, ISO-NE's `02X` row cannot be converted to an integer. Convert to UTC first, then join.
:::

## Where to find it in the data

::: veri
| System | Day-ahead | Real-time | Corrections and time field |
|---|---|---|---|
| PJM Data Miner | `da_hrl_lmps`, `da_marginal_value`, `da_transconstraints` | `five_min_itsced_lmps` (look-ahead), `rt_unverified_fivemin_lmps`, `rt_unverified_hrl_lmps`, then `rt_fivemin_hrl_lmps`, `rt_hrl_lmps` | `version_nbr` rows, `datetime_beginning_utc`. Monthly `rt_fivemin_mnt_lmps` |
| MISO market reports | `YYYYMMDD_da_exante_lmp.csv`, `_da_expost_lmp.csv` | `_5min_exante_lmp.xlsx`, `GetRealTimeFiveMinExPost`, `_rt_lmp_prelim.csv`, `_rt_lmp_final.csv` | File hours are EST. Preliminary by D+1 12:00 EST. Final by 17:00 EST on the 5th business day |
| SPP Marketplace | `DA-LMP-SL`, `DA-LMP-B`, `DA-MCP`, `DA-BC` | `RTBM-LMP-SL`, `RTBM-LMP-B`, `RTBM-MCP`, `RTBM-BC` | `GMTInterval`. `d` suffix on fall-change files |
| NYISO | `damlbmp_zone`, `damlbmp_gen` | `realtime_zone`, `realtime_gen`, `rtlbmp` | `Time Zone` column. The daily real-time file carries 15-minute RTC rows after the RTD rows |
| ISO-NE | `WW_DALMP_ISO_YYYYMMDD.csv` | `lmp_5min_YYYYMMDD_HH-HH.csv`, `lmp_rt_prelim_...`, `lmp_rt_final_YYYYMMDD.csv` | `Hour Ending`, `02X`. `Local Time` |
| ERCOT | `NP4-190-CD` | `NP6-788-CD` (`SCEDTimestamp`), `NP6-905-CD` (`deliveryDate`, `deliveryHour`, `deliveryInterval`, `settlementPointPrice`) | `DSTFlag` |
| CAISO OASIS | `PRC_LMP`, `market_run_id=DAM` | `PRC_HASP_LMP`, `PRC_RTPD_LMP` (FMM), `PRC_INTVL_LMP` (RTD) | `INTERVALSTARTTIME_GMT`, `PRC_CORR_GRP` |

Commitment run results are generally not public. In PJM, RAC and intra-day RAC output goes to participants and does not appear as a price file in Data Miner. In SPP, `Headroom-Floorroom` and `OPERATOR_INITATED_COMMITMENTS` (spelled as in the source) leave a trace. In MISO, look for the trace in the later RT RSG reports.

Live access was tested on 2026-11-01. MISO's public files and ISO-NE's CSVs worked. On 2026-10-31, MISO's day-ahead files carried a 14:04 EDT timestamp. The preliminary file arrived at D+1 11:19 UTC, and the final arrived twice on D+4. The PJM API and ERCOT returned 403, CAISO and NYISO failed at DNS, and `portal.spp.org` timed out. Field names for these systems come from documentation or client code and were not tested by pulling from this network.
:::
