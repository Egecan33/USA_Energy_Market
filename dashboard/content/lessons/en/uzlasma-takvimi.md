---
id: uzlasma-takvimi
track: uzlasma
title: "Settlement calendars: initial bills, corrections and resettlement"
minutes: 15
status: taslak
as_of: 2026-11-01
updated: 2026-11-04
labs: []
source_metadata_lang: tr
sources:
  - title: "PJM Manual 29: Billing"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m29.pdf"
    section: "§1.1 (haftalık ve aylık fatura), §1.2 (ödeme temerrüdü), PDF s. 7"
    date: "2026-10-27"
  - title: "PJM Manual 28: Operating Agreement Accounting, Rev. 104"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf"
    section: "§3.4, §3.9 (load reconciliation, PDF s. 24, 29), §8.3, §9.3, §12.1 (sayaç hatası)"
    date: "2026-03-01"
  - title: "PJM Manual 11, Rev. 137"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf"
    section: "§2.10, §2.11 (fiyat gözden geçirme ve yeniden hesap)"
    date: "2026-07-28"
  - title: "PJM Data Miner 2 API Guide"
    url: "https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf"
    section: "LMP sürümleri: version_nbr, row_is_current"
  - title: "MISO BPM-005 Market Settlements, r29"
    url: "https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip"
    section: "§2, §2.20.5, PDF s. 26 (S7, S14, S55, S105, süre sınırları), revizyon geçmişi"
    date: "2026-07-12"
  - title: "MISO BPM-002 Energy and Operating Reserve Markets, r26"
    url: "https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip"
    section: "§9.1 (ex-post fiyatların günlük doğrulaması)"
    date: "2025-09-30"
  - title: "MISO Market Reports"
    url: "https://www.misoenergy.org/markets-and-operations/real-time--market-data/market-reports/"
    section: "Pricing Correction paketleri"
  - title: "SPP Integrated Marketplace Protocols, v120"
    url: "https://www.spp.org/Documents/78065/Integrated%20Marketplace%20Protocols%20120.zip"
    section: "§4.5.11-12 (statement takvimi, resettlement)"
    date: "2026-10-16"
  - title: "SPP Integrated Marketplace Protocols, v119"
    url: "https://www.spp.org/Documents/77252/Integrated%20Marketplace%20Protocols%20119%20-%20Active%20Version.zip"
    section: "§7.2 (fiyat düzeltmesi)"
  - title: "NYISO Market Services Tariff"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "§7.2, §7.4.1 (fatura ve inceleme), Att. E, 20.1-20.3 (fiyat düzeltmesi)"
    date: "2026-10-29"
  - title: "ISO-NE Market Rule 1, Section III"
    url: "https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf"
    section: "III.2.9A, III.2.9B, III.3.6, III.3.7"
    date: "2026-11-01"
  - title: "ISO-NE Manual M-28, Rev. 65"
    url: "https://www.iso-ne.com/static-assets/documents/100020/m_28_revision_65_effective_02_28_25.pdf"
    section: "§6 (Data Reconciliation Process)"
    date: "2025-02-28"
  - title: "ISO-NE Billing Policy"
    url: "https://www.iso-ne.com/static-assets/documents/2017/09/sect_i_ex_id.pdf"
    section: "§2.2"
  - title: "BPA EIM 101 Workshop (ikincil kaynak, CAISO takvimi değil)"
    url: "https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20180913-september-13-2018-eim-101-workshop.pdf"
    section: "s. 76 (T+3B ile T+36M arası sürümler)"
    date: "2018-09-13"
  - title: "BPA EIM Workshop, March 2022 (ikincil kaynak)"
    url: "https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20220331-eim-workshop.pdf"
    section: "s. 26-27 (T+7B, T+70B, boş sayaç değerinin ikamesi)"
    date: "2022-03-31"
  - title: "BPA EIM Workshop, May 2022 (ikincil kaynak)"
    url: "https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20220526-eim-workshop.pdf"
    section: "s. 25 (günlük statement, haftalık fatura)"
    date: "2022-05-26"
  - title: "BPA Day-Ahead Market Final Policy (ikincil kaynak)"
    url: "https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/20250509-dam-final-policy.pdf"
    section: "s. 65 (EDAM: 24 ay, beş statement)"
    date: "2025-05-09"
  - title: "REglobal, New US Western grid: EDAM markets (basın, ikincil kaynak)"
    url: "https://reglobal.org/new-us-western-grid-edam-markets-redefining-wholesale-power-across-the-west/"
    section: "CAISO fiyat düzeltme pencereleri"
    date: "2026-08-03"
  - title: "SPP Markets+ Protocols v1.0"
    url: "https://www.spp.org/Documents/73199/MarketsPlus%20Protocols%20-%20Combined%20-%20MPEC%20Approved%20as%20of%2020250131.pdf"
    section: "S7, S53, S120, R-statement, fiyat düzeltmesi"
    date: "2025-01-31"
  - title: "SPP Markets+"
    url: "https://www.spp.org/western-services/marketsplus/"
    section: "Hedeflenen başlangıç, Ekim 2027"
  - title: "ERCOT Public API Specification"
    url: "https://github.com/ercot/api-specs/blob/main/pubapi/pubapi-apim-api.json"
    section: "NP4-196-M, NP4-197-M düzeltme ürünleri"
  - title: "gridstatus istemci kaynak kodu (ikincil kaynak)"
    url: "https://github.com/gridstatus/gridstatus"
    section: "ercot.py, pjm.py, miso.py, isone.py, caiso/caiso.py: düzeltme ve sürüm alanları"
  - title: "Grid Status LMP dataset overview (ikincil kaynak)"
    url: "https://docs.gridstatus.io/data-guides/lmp-dataset-overviews.md"
    section: "MISO kesin fiyat zamanı, ERCOT düzeltme verileri"
quiz:
  - q: "A MISO generator's meter for one hour reads 200 MWh at S7 and S14, 205 MWh at S55 and 203.5 MWh at S105. RT LMP is 30 $/MWh in every version. There is no day-ahead position. What amount does the S105 statement add?"
    choices: ["-$45.00", "$105.00", "$6,105.00"]
    answer: 0
    why: "Each version recomputes the amount from scratch but shows only the difference from the previous version. The S55 amount is 205 × 30 = $6,150 and the S105 amount is 203.5 × 30 = $6,105. The difference is -$45.00. $105.00 compares S105 with S7, but the S55 difference has already been paid. $6,105.00 is the version's full amount. Billing it again would count the same money twice."
  - q: "A generator sold 300 MWh day-ahead at 45 $/MWh. RT LMP is 60 $/MWh. The meter reads 290 MWh at S7 and 294 MWh at S55. Prices did not change. What is the S55 difference?"
    choices: ["$180.00", "$240.00", "$13,140.00"]
    answer: 1
    why: "The DA line does not depend on the meter, so it is the same in both versions and cancels in the difference. What remains is (294 - 290) × 60 = $240.00. A meter correction always settles at the RT price. $180.00 puts the DA price on the difference. $13,140.00 is the full S55 amount: 300 × 45 + (294 - 300) × 60."
  - q: "In a PJM meter error correction, the tie side is +5 MWh and the generation side is -3 MWh. The monthly load-weighted RT LMP is 44.00 $/MWh, and the monthly generation-weighted RT LMP at the generator's pnode is 36.50 $/MWh. The LMP in the hour of the error was 52.00 $/MWh. What is the Meter Correction Charge?"
    choices: ["$104.00", "$110.50", "$329.50"]
    answer: 1
    why: "5 × 44.00 - 3 × 36.50 = 220.00 - 109.50 = $110.50. PJM does not use the hour's price for this correction; it uses the monthly weighted average. $104.00 multiplies the net 2 MWh by the hour's 52.00 price. $329.50 drops the sign of the generation correction."
  - q: "In a PJM load reconciliation, the difference is 5,000 kWh, the loss factor φ = 0.03 and the RT System Energy Price is 40 $/MWh. What is the energy line?"
    choices: ["$194.00", "$200.00", "$194,000.00"]
    answer: 0
    why: "5,000 / 1000 = 5 MWh, 5 × (1 - 0.03) = 4.85 MWh, 4.85 × 40 = $194.00. The φ adjustment is needed because the LMP already carries losses. $200.00 skips φ. $194,000.00 forgets to convert kWh to MWh."
  - q: "In PJM, the operating day is Thursday 2026-07-09. When does the first weekly bill for this day come out?"
    choices: ["Tuesday 2026-07-14", "Tuesday 2026-07-21", "Fifth business day, 2026-08-07"]
    answer: 1
    why: "A Tuesday bill covers days through the prior Wednesday. The 2026-07-14 bill stops at 07-08, so Thursday 07-09 is left out. The day goes on the 2026-07-21 bill, and payment is due Friday 07-24 at noon EPT. 2026-08-07 is the deadline for July's monthly bill. That bill is the final true-up of the weeklies, not the first cash."
---

In the US, the money for an operating day is not settled in one pass. The ISO first calculates it from estimates and preliminary meter reads, moves the cash within weeks, then corrects it for months. For a generator, "what did I earn in July?" has no single answer. The answer depends on which statement version you look at. That makes the calendar more than an accounting detail. It sets cash flow and collateral risk, and it decides what a data pipeline has to keep.

## How it works

**There are three families.** MISO and SPP use a fixed calendar counted from the operating day: S7, S14, S55 and S105 in MISO; S7, S53 and S120 in SPP. The number after the S is how many days after the operating day the statement comes. PJM, NYISO and ISO-NE close with weekly and monthly bills, followed by load reconciliation (truing up load to meters), meter correction, or a review window of two to five months. CAISO is the third family: its calendar counts business days and months, and it is reported to be the longest. CAISO's current calendar, however, could not be read from a primary source for this lesson.

**Each version recomputes; only the difference is billed.** Every version recalculates the charge types with the new data. In MISO each statement is a full recalculation that shows up as an increment. In SPP, S53 and S120 "reflect the net changes" on the previous statement. So at S55 the whole amount is not paid again, only the difference.

**A statement is not an invoice.** A statement is the accounting for one operating day. An invoice is the money owed. SPP settles daily and invoices weekly. MISO has invoiced on S7 since 2011-10-01. According to BPA's 2022 description, CAISO issues statements daily and invoices weekly.

**Meter data usually triggers the recalculation.** In MISO, S55 and S105 mainly take in new meter data. S105 is the last normal version. SPP wants meter data by noon on day 4 for S7, by day 48 for S53 and by day 110 for S120.

**Price is a separate layer.** While a statement corrects meter data, the price can change too. ISOs post a preliminary price, verify it and correct it if needed. Windows for correcting a bad price are short and strict. Once the window has passed, in SPP, NYISO and ISO-NE the correction goes to FERC.

**Resettlement has narrow doors.** In SPP, resettlement (settling again after the calendar has run out) opens only for a software or data error, a granted dispute, or a court or FERC order. These statements are named by day: R200 comes 200 days after the operating day. In ISO-NE, software and operator decisions that affect schedules or dispatch are "not subject to retroactive correction and resettlement".

**Fast cash needs collateral.** The US model pays early and corrects later. This is an inference: because the amount can change until S105 or S120, collateral carries that risk. In PJM, if a participant defaults, net sellers can be short-paid ratably. The calendar is therefore also a calendar of credit risk.

## Calculation

::: formul
$$\text{Incremental}_{v}=\text{Amount}_{v}-\text{Amount}_{v-1},\qquad\text{Amount}_{v}=f(\text{meter data}_{v},\ \text{prices},\ \text{bids})$$

$$\sum_{k=1}^{v}\text{Incremental}_{k}=\text{Amount}_{v},\qquad\text{Amount}_{0}=0$$

$$\text{Amount}_{v}=q^{DA}\lambda^{DA}+\bigl(q^{RT}_{v}-q^{DA}\bigr)\lambda^{RT}_{v}$$

$$\text{Meter Correction Charge}=\text{Tie Correction MWh}\times\bar{\lambda}^{\text{load-weighted}}+\text{Gen Correction MWh}\times\bar{\lambda}^{\text{gen-weighted}}$$

$$R^{E}_{h}=\frac{\Delta kWh_h}{1000}(1-\phi_h)\,\pi^{E,RT}_h,\quad R^{C}_{h}=\frac{\Delta kWh_h}{1000}(1-\phi_h)\,\pi^{C,RT}_h,\quad R^{L}_{h}=\frac{\Delta kWh_h}{1000}(1-\phi_h)\,\pi^{L,RT}_h$$

$$\text{Paid}_{s}=\text{Due}_{s}\times\frac{\text{Recovered}}{\text{Due}_{\text{total}}}$$
:::

The first line is the rule of the whole calendar. The second follows from it: the differences add up to the amount of the latest version. The third is two-settlement in its simplest form, written for one hour and one price. If the price did not change, $\text{Incremental}_{v}=(q^{RT}_{v}-q^{RT}_{v-1})\lambda^{RT}$, because the DA line cancels. The fourth line is PJM's meter error correction. The fifth is PJM's load reconciliation. The sixth is PJM's ratable payment to net sellers in a default.

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $v$ | Version: S7, S14, S55, S105 and so on | ordinal | MISO BPM-005 §2 |
| $\text{Amount}_{v}$ | The amount calculated for the operating day in version $v$ | \$ | MISO BPM-005 §2 |
| $\text{Incremental}_{v}$ | The difference that version adds | \$ | MISO BPM-005 §2 |
| $q^{DA}$ | Quantity cleared day-ahead | MWh | PJM M28 §3.8 |
| $q^{RT}_{v}$ | RT metered quantity used in version $v$ | MWh | MISO BPM-005 §2 |
| $\lambda^{DA},\lambda^{RT}_{v}$ | DA LMP, and the RT LMP in effect in version $v$ | \$/MWh | PJM M28 §3.8 |
| Tie Correction MWh | Correction of a tie-line meter error | MWh | PJM M28 §12.1 |
| Gen Correction MWh | Correction of a generation meter error | MWh | PJM M28 §12.1 |
| $\bar{\lambda}^{\text{load-weighted}}$ | Monthly load-weighted RT LMP, RTO-wide | \$/MWh | PJM M28 §12.1 |
| $\bar{\lambda}^{\text{gen-weighted}}$ | Monthly generation-weighted RT LMP, specific to the pnode | \$/MWh | PJM M28 §12.1 |
| $\Delta kWh_h$ | Difference between InSchedule (the load-responsibility system) and the meter | kWh | PJM M28 §3.9 |
| $\phi_h$ | EDC (electric distribution company) loss de-ration factor: total transmission losses divided by total load including losses | dimensionless | PJM M28 §3.4 |
| $\pi^{E,RT}_h$ | Hourly RT System Energy Price | \$/MWh | PJM M28 §3.9 |
| $\pi^{C,RT}_h,\pi^{L,RT}_h$ | RT congestion and loss prices. §8.3 and §9.3 set the same lag, but the price terms are inferred from the §3.9 pattern | \$/MWh | PJM M28 §8.3, §9.3 |
| $\text{Due}_{s}$, $\text{Paid}_{s}$ | Amount due to and amount paid to net seller $s$ | \$ | PJM M29 §1.2 |
| $\text{Recovered}$, $\text{Due}_{\text{total}}$ | Total collected and total owed | \$ | PJM M29 §1.2 |

MISO and SPP also true up load inside the same statement: S55, S105 or S120 reruns the whole calculation. PJM uses a separate billing line. That line prices the meter difference at the RT price, so no nodal view of the hour is needed. A PJM meter error, by contrast, never goes back to that hour's LMP at all; it uses a monthly average.

The calendars differ by ISO as follows. The table shows the state as of 2026-11-01.

| ISO | Meter data | First cash | Later versions | Hard stop |
|---|---|---|---|---|
| PJM | InSchedule and Power Meter daily. Meter error corrections due by the last business day of the following month | Weekly bill every Tuesday, covering month-to-date through the prior Wednesday. Due at noon EPT three days later | Monthly bill by the fifth business day, a "final true up" of the weeklies. Load reconciliation on a two-month lag: January data due by March 31 | A meter error is not accepted if discovered "more than two years" after the metering. Billing adjustments run two years from the first invoice |
| MISO | Final meter data before S105 | Invoiced on S7 since 2011-10-01 | S7, S14, S55, S105, each a full recalculation | 120-calendar-day dispute limit, one-year resettlement limit. For continuing errors, the 12-month impact is measured against 0.5% of daily gross market activity |
| SPP | Noon on day 4 for S7 (the preceding Friday if that falls on a weekend), day 48 for S53, day 110 for S120 | Weekly invoice, posted by 08:00 CPT | S7 "preliminary", S53, S120 "final". Then R-statements. A statement posts at the end of its day or on the next business day | Resettlements stop at day 330, leaving a dispute period before the Tariff's 365-day limit |
| NYISO | Generator, tie and sub-zone meters reviewed for 55 days from the initial invoice, plus 5 days. LSE (load-serving entity) bus data by day 70, posted on day 75 | Weekly invoice around Wednesday, monthly invoice within 5 business days | Advisory settlement by day 90, corrected invoice around day 120. Final LSE data by day 130, posted on day 135, plus 10 and 5 days | Five-month review from the initial invoice, then "finalized" |
| ISO-NE | Correction Limit: 101 days from the last operating day of the month. Corrected meter data reruns energy, NCPC, regulation, reserve, ARR and FCM settlement | Hourly charges twice a week, non-hourly charges monthly | Data Reconciliation Process, then Requested Billing Adjustment. Resettlements appear in the monthly statement issued on the first Monday after the 9th | III.3.7(f) criteria |
| ERCOT | Not verified | Not verified | Not verified | Not verified |
| CAISO (via BPA, secondary) | T+7B for the initial statement (2022) | Statements daily, invoices weekly (2022) | 2018: "at least 3, and up to 7, versions", T+3B, T+12B, T+55B, T+9M, T+18M, T+33M, T+36M. 2022: first recalculation at T+70B | The 2018 calendar runs to 36 months. EDAM: "24-months with five settlement statements" (2025) |

The five ISOs whose rule text was read close within about a year. The exception is PJM's two-year limits. T+nB means n business days after the operating day. T+nM counts months. The BPA sources span seven years and do not fully agree: the first recalculation is T+55B in one and T+70B in another. The ERCOT row is blank on purpose. Its calendar is in Protocols §9.5, which could not be read for this lesson.

Price correction rules are separate.

| ISO | Preliminary to final | Correction gate |
|---|---|---|
| PJM | Five-minute LMPs and ancillary service prices (MCPs) are reviewed before settlement (M11 §2.10-2.11) | Data input, program and logging errors. If a constraint log is entered with a delay of under four LPC (Locational Pricing Calculator) intervals, no recalculation; four or more, recalculation |
| MISO | Interval ex-post prices are preliminary until daily verification is complete (BPM-002 §9.1) | Corrections after final come out as named packs on Market Reports, for example "July 15 2026 Pricing Correction" |
| SPP | Corrected prices "are flagged by SPP"; no version field was found in the files | Only for a software or data error with "significant" impact. If notice comes later than 17:00 five business days after the operating day, SPP requests FERC approval. A DA correction keeps the original commitment |
| NYISO | A price is treated as correct unless it is reserved | For RT, notice by 17:00 on the calendar day after the operating day; for DA, before the operating day starts. Correction within 2 business days for DA and 4 for RT. After that, only FERC or a court |
| ISO-NE | RT prices post as provisional. Finalization "shall not exceed five business days" (III.2.9A) | If the limit is exceeded, an emergency FERC filing. DA results are final when published unless notice goes up before 00:01 on the operating day. Correction within 3 business days (III.2.9B) |
| ERCOT | Does not overwrite; publishes a separate correction report | NP4-196-M (DAM), NP4-197-M (RTM). Timing rule not read |
| CAISO (press, secondary) | Normal window is 3 business days for DAM and 5 for RTM | Widened to 10 business days for 180 days to stabilize EDAM. The start date of the extension was not verified |

In ISO-NE's hourly RT files, across ten sample days in October 2026, the Hub price never changed from preliminary to final. The final file arrived on the next business day on nine of the ten days. On only one day did two location-hour rows change, by at most \$0.11. This is a short sample, not a rule.

Recent changes to the calendars and to the charges they calculate:

| Date | ISO | Change | Status |
|---|---|---|---|
| Between 2024-12-16 and 2025-07-19 | MISO | BPM-005 r27: resettlement timebar under ER25-117-000. r28: meter data under ER25-1729-000 | In effect |
| 2025-03 | ISO-NE | Day-ahead reserve markets, a new term in NCPC revenue | In effect |
| 2025-12-05 | ERCOT | RTC+B went live, the ORDC adder ended | In effect |
| 2026-03-01 | PJM | M28 Rev. 104: Secondary Reserve opportunity cost of \$0 for units cleared offline | In effect |
| 2026-04-01 | SPP | RTO West: settlement by East and West Balancing Authority Area | New |
| 2026-05-01 | CAISO | EDAM started with PacifiCorp; PGE joined on 2026-10-01 | New |
| 2026-07-17 | SPP | Protocols v119: formulas moved to the Settlements Calculation Guide | New |
| 2026-11-01 | ISO-NE | Current Section III text in effect, ER26-105-000 | New |
| First half of 2027, expected | PJM | Following-dispatch screen for uplift, approved by FERC on 2025-12-05 | Approved, not yet implemented |
| 2027-10, target | Markets+ | S7, S53, S120, R-statements up to day 330 | Not yet operating |

::: dikkat
"Final" does not have one meaning. MISO has two price files and four statements. `rt_lmp_final` is the final price and S105 is the final money calculation; they are different things. On top of that, when a Pricing Correction pack comes out later and holds the right values, the daily `rt_lmp_final` file may stay as first posted. Whether the old file is overwritten could not be confirmed. Revenue rebuilt from public data is therefore a good approximation, not the statement amount.
:::

::: dikkat
The deviation on the first statement may not be a real deviation. According to BPA's 2022 description, if meter data has not arrived by T+7B, CAISO substitutes Total Expected Energy for the null values. The initial statement therefore shows little or no uninstructed imbalance. The real difference arrives at T+70B. This is a secondary source; the rule text was not read.
:::

## Example

::: ornek
**Illustrative example.** The amounts are not from a real statement. The dates apply the rules to Wednesday 2026-07-08 as the operating day. For simplicity, the example uses one hour and one price for the whole hour. The arithmetic was run in Python.

**1. MISO versions, no day-ahead position.** One hour of a 100 MW generator, RT LMP \$40.00.

| Statement | Metered MWh | Amount | Incremental |
|---|---:|---:|---:|
| S7 | 96.0 | \$3,840.00 | \$3,840.00 |
| S14 | 96.0 | \$3,840.00 | \$0.00 |
| S55 | 99.0 | \$3,960.00 | \$120.00 |
| S105 | 98.5 | \$3,940.00 | **-\$20.00** |

The increments add up to \$3,940.00, the S105 amount. The generator receives \$120.00 at S55 and gives back \$20.00 at S105.

**2. The same hour, with 100 MWh sold day-ahead at \$38.00.** The DA line stays at \$3,800.00 in every version.

| Statement | Metered MWh | DA | Balancing | Amount | Incremental |
|---|---:|---:|---:|---:|---:|
| S7 | 96.0 | \$3,800.00 | -\$160.00 | \$3,640.00 | \$3,640.00 |
| S14 | 96.0 | \$3,800.00 | -\$160.00 | \$3,640.00 | \$0.00 |
| S55 | 99.0 | \$3,800.00 | -\$40.00 | \$3,760.00 | \$120.00 |
| S105 | 98.5 | \$3,800.00 | -\$60.00 | \$3,740.00 | -\$20.00 |

The amounts changed; the increments after S14 did not. The total is \$3,740.00. A meter correction settles at the RT price.

**3. If the price is corrected too.** Suppose that at S55, as the meter reads 99.0 MWh, the RT LMP is corrected to \$41.00. The amount is 3,800.00 + (99 - 100) × 41.00 = \$3,759.00. The increment is \$119.00: +\$120.00 from the meter and -\$1.00 from the price. Because the generator is 1 MWh short, the higher price costs it a little.

**4. The calendar for operating day 2026-07-08.**

| ISO | Event | Date |
|---|---|---|
| PJM | Weekly bill, through the prior Wednesday | Tuesday 2026-07-14 |
| PJM | Payment | Friday 2026-07-17, noon EPT |
| PJM | Deadline for July's monthly bill | Friday 2026-08-07 |
| PJM | Deadline for July meter error corrections | Monday 2026-08-31 |
| PJM | Deadline for July load reconciliation data | Wednesday 2026-09-30 |
| MISO | S7, S14, S55, S105 | 07-15, 07-22, 09-01, 10-21 |
| SPP | S7 meter data: day 4 is a Sunday, so noon on the preceding Friday | Friday 2026-07-10 |
| SPP | S7 | Wednesday 2026-07-15 |
| SPP | S53 meter data, day 48 | Tuesday 2026-08-25 |
| SPP | S53: day 53 is a Sunday, so the next business day | Monday 2026-08-31 |
| SPP | S120 meter data, day 110 | Monday 2026-10-26 |
| SPP | S120 | Thursday 2026-11-05 |
| SPP | Last resettlement, day 330 | Thursday 2027-06-03 |
| SPP | Tariff limit, day 365 | Thursday 2027-07-08 |
| ISO-NE | Correction Limit for July: 07-31 plus 101 days | Monday 2026-11-09 |

The same day reaches a bill in six days in PJM and reaches S7 in seven days in MISO. The last normal MISO version, though, comes 105 days later.

**5. PJM meter correction.** Tie side +12 MWh, monthly load-weighted price \$41.20. Generation side -4 MWh, monthly generation-weighted price \$38.75.

$$12\times 41.20+(-4)\times 38.75=494.40-155.00=339.40$$

The result is \$339.40. Had the generation correction been priced at the hour's LMP of \$72.00, it would have been -\$288.00. The rule gives -\$155.00. The \$133.00 gap comes from using the monthly average.

**6. PJM load reconciliation.** Difference 2,000 kWh, $\phi=0.02$, energy \$48.00, congestion \$6.00, loss \$1.50. The adjusted quantity is 2,000 / 1000 × 0.98 = 1.96 MWh.

| Line | Calculation | Amount |
|---|---|---:|
| Energy | 1.96 × 48.00 | \$94.08 |
| Congestion | 1.96 × 6.00 | \$11.76 |
| Loss | 1.96 × 1.50 | \$2.94 |
| Total | | \$108.78 |

**7. Ratable payment in a PJM default.** Say recoveries are 97% of the amount due: \$9,700,000 against \$10,000,000 owed. A net seller owed \$250,000 is paid 250,000 × 0.97 = \$242,500 and is short \$7,500. The remaining default is spread through the Default Allocation Assessment.
:::

## Where to find it in the data

::: veri
**The money side is private.** Statement versions are visible only to the participant. An SPP statement carries its type (S7, S53, S120, `R<ddd>`), its version and a unique ID. On a PJM bill, Load Reconciliation is a separate line, and a Billing Adjustment is marked "A" in the "ADJ" column and netted against the original amount. None of this is in the public aggregators. None of the 40 paths in the gridstatus hosted API covers settlement charges. The nearest trace is ERCOT's `get_hourly_load_post_settlements` call.

**The price side is public.**

| System | Product | Field |
|---|---|---|
| PJM Data Miner 2 | `rt_fivemin_hrl_lmps`, `rt_unverified_fivemin_lmps` | `version_nbr`, `row_is_current`. The unverified feed does not support `row_is_current` |
| PJM Data Miner 2 | `hrl_load_prelim`, `hrl_load_estimated`, `hrl_load_metered` | `is_verified` |
| MISO | `{date}_rt_lmp_prelim.csv`, `{date}_rt_lmp_final.csv` | Status in the file name. `prelim_or_final` on the keyed API |
| MISO | Market Reports | Pricing Correction packs |
| ISO-NE | `lmp_rt_prelim_YYYYMMDD.csv`, `lmp_rt_final_YYYYMMDD.csv` | Status in the file name |
| ERCOT | NP4-196-M, NP4-197-M | `SPPOriginal`, `SPPCorrected`, `PriceCorrectionTime`. The LMP variant adds `SCED Timestamp`, `LMP Original`, `LMP Corrected` |
| CAISO OASIS | `PRC_CORR_GRP` | `TRADE_DATE`, `CORRECTION_METHOD`, `CORRECTION_REASON`, `REPORT_GENERATED` |
| SPP | `ESTIMATED_PRICES_YYYYMM.csv` | Intervals with estimated prices, by BAA. No version field was found in the files |

A live test on 2026-11-01: MISO had the prelim file for 2026-10-30, the final file returned 404, and the final for 2026-10-01 existed. ISO-NE's `lmp_rt_final_20261030.csv` read "No data exists for this period." A data pipeline should treat this as a page not yet published, not as an error.

Rule of thumb: keep `version_nbr` for PJM and the file's `Last-Modified` value for MISO, and in ERCOT lay the correction report over the original series. SPP has no version field, so re-fetch recent days and compare checksums.
:::
