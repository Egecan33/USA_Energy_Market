---
id: uzlasma-takvimi
track: uzlasma
title: "Settlement calendars: initial bills, corrections and resettlement"
minutes: 15
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: []
source_metadata_lang: tr
sources:
  - title: "PJM Manual 29: Billing, Rev. 32"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m29.pdf"
    section: "§1.1, PDF s. 7-8 (haftalık ve aylık fatura); §1.2, PDF s. 9 (ödeme temerrüdü); §1.5, PDF s. 11 (Billing Adjustment); §2.2.1, PDF s. 15 (Load Reconciliation satırı)"
    date: "2025-05-21"
  - title: "PJM Manual 28: Operating Agreement Accounting, Rev. 105"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf"
    section: "§3.4, §3.9 (load reconciliation, PDF s. 24, 29); §8.3, §9.3, PDF s. 96, 109; §12.1 (sayaç hatası), PDF s. 126; revizyonlar, PDF s. 9, 171"
    date: "2026-12-01"
  - title: "PJM Operating Agreement, Schedule 1, §3.6 Metering Reconciliation"
    url: "https://www.pjm.com/directory/merged-tariffs/oa.pdf"
    section: "§3.6.1, PDF s. 417 (ayın bütün aralıkları üzerinden ağırlıklı ortalama)"
    date: "2019-12-03"
  - title: "PJM Manual 11, Rev. 138"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf"
    section: "§2.10, §2.11, PDF s. 75-77 (fiyat gözden geçirme ve yeniden hesap)"
    date: "2026-12-01"
  - title: "PJM Data Miner 2 API Guide, Version 15, 2026-02-10"
    url: "https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf"
    section: "s. 41, 44 (version_nbr, row_is_current), s. 24-25 (hrl_load_*), s. 26-27 (load_recon_bill_deter_*)"
  - title: "MISO BPM-005 Market Settlements, r29"
    url: "https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip"
    section: "§2.1.3, PDF s. 26-27 (S7, S14, S55, S105); PDF s. 50 (veri kesimi); §2.20.5, PDF s. 125-126 (süre sınırları); revizyon geçmişi, PDF s. 3"
    date: "2026-07-12"
  - title: "MISO BPM-002 Energy and Operating Reserve Markets, r27"
    url: "https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip"
    section: "Exhibit 9-1, PDF s. 316; §9.1, PDF s. 319 (ex-post fiyatların günlük doğrulaması)"
    date: "2026-09-30"
  - title: "MISO Market Reports"
    url: "https://www.misoenergy.org/markets-and-operations/real-time--market-data/market-reports/"
    section: "Pricing Correction paketleri"
  - title: "SPP Integrated Marketplace Protocols, v121"
    url: "https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip"
    section: "§4.5.11-12, PDF s. 242-249 (statement takvimi, resettlement, fatura); §7.2, PDF s. 329-331 (fiyat düzeltmesi); revizyon geçmişi, PDF s. 527"
    date: "2026-11-03"
  - title: "SPP Markets Public Data Guide and Samples, v36"
    url: "https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip"
    section: "ESTIMATED_PRICES ve LMP örnek dosyalarının başlıkları"
    date: "2026-09-17"
  - title: "SPP Market Monitoring Unit, State of the Market, Summer 2026"
    url: "https://www.spp.org/Documents/78052/SPP%20MMU%20QSOM%20Summer%202026.pdf"
    section: "PDF s. 7 (RTO West, 2026-04-01)"
  - title: "NYISO Market Services Tariff"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "§7.2, PDF s. 364-366; §7.4.1, PDF s. 371-375 (fatura ve inceleme); Att. E, 20.1-20.3, PDF s. 632-634 (fiyat düzeltmesi, 2018-05-30)"
    date: "2024-04-16"
  - title: "ISO-NE Market Rule 1, Section III"
    url: "https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf"
    section: "III.2.9A, III.2.9B, PDF s. 117-119; III.3.6-III.3.8, PDF s. 138-142"
    date: "2026-11-01"
  - title: "ISO-NE Manual M-28, Rev. 67"
    url: "https://www.iso-ne.com/static-assets/documents/100039/manual_28_revision_rev67_effective_09012026.pdf"
    section: "PDF s. 8 (fatura, beş ay sonra); §6, PDF s. 26-33 (Data Reconciliation Process)"
    date: "2026-09-01"
  - title: "ISO-NE Billing Policy"
    url: "https://www.iso-ne.com/static-assets/documents/2017/09/sect_i_ex_id.pdf"
    section: "§1.3, §2.1, §2.2, PDF s. 3-5"
    date: "2026-10-01"
  - title: "ISO-NE saatlik gerçek zaman LMP dosyaları, prelim ve final"
    url: "https://www.iso-ne.com/static-transform/csv/histRpts/rt-lmp/lmp_rt_final_20261001.csv"
    section: "Ekim 2026'dan on gün, okundu 2026-12-28"
  - title: "ISO-NE Internal Market Monitor, 2025 Annual Markets Report"
    url: "https://www.iso-ne.com/static-assets/documents/100035/2025-annual-markets-report.pdf"
    section: "PDF s. 32 (day-ahead ancillary services, 2025-03-01)"
  - title: "CAISO Tariff, Section 11, Settlements and Billing"
    url: "https://www.caiso.com/documents/section-11-california-iso-settlements-and-billing-as-of-jul-22-2026.pdf"
    section: "11.29.7.1, PDF s. 168-170 (statement takvimi, eksik sayaç); 11.29.7.3.2, 11.29.7.4, PDF s. 171-173; 11.29.10, PDF s. 189-190 (fatura)"
    date: "2026-07-22"
  - title: "CAISO Tariff, Section 35, Market Validation and Price Correction"
    url: "https://www.caiso.com/documents/section-35-market-validation-and-price-correction-as-of-may-1-2026.pdf"
    section: "35.2, 35.3, PDF s. 2-4 (fiyat düzeltme pencereleri ve istisnaları)"
    date: "2026-05-01"
  - title: "CAISO Tariff, Section 33, Extended Day-Ahead Market"
    url: "https://www.caiso.com/documents/section-33-extended-day-ahead-market-as-of-sep-11-2026.pdf"
    section: "33.35, PDF s. 96 (yeni EDAM bölgesinde day-ahead fiyat penceresi)"
    date: "2026-09-11"
  - title: "CAISO Tariff, Section 29, Energy Imbalance Market"
    url: "https://www.caiso.com/documents/section-29-energy-imbalance-market-as-of-sep-11-2026.pdf"
    section: "29.35, PDF s. 96 (yeni EIM bölgesinde gerçek zaman fiyat penceresi)"
    date: "2026-09-11"
  - title: "FERC, order on waiver request, ER27-230"
    url: "https://www.caiso.com/documents/nov-20-2026-order-granting-waiver-request-edam-settlement-dispute-deadlines-er27-230.pdf"
    section: "Mayıs, Haziran ve Temmuz 2026 günlerinin T+70B itiraz süresi, 2026-12-24'e kadar"
    date: "2026-11-20"
  - title: "BPA Energy Imbalance Market Business Practice, Version 5 (CAISO itiraz süreleri, BPA tarafından)"
    url: "https://www.bpa.gov/-/media/Aep/transmission/business-practices/tbp/eim-bp.pdf"
    section: "H.4, PDF s. 19-20 (T+31B, T+92B, T+256B, T+468B)"
    date: "2023-05-30"
  - title: "BPA EIM Workshop, March 2022 (ikincil kaynak)"
    url: "https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20220331-eim-workshop.pdf"
    section: "s. 26-27 (T+7B sayaç gönderimi)"
    date: "2022-03-31"
  - title: "SPP Markets+ Protocols v1.0"
    url: "https://www.spp.org/Documents/73199/MarketsPlus%20Protocols%20-%20Combined%20-%20MPEC%20Approved%20as%20of%2020250131.pdf"
    section: "§4.5.13, PDF s. 504-506 (S7, S53, S120, R-statement)"
    date: "2025-01-31"
  - title: "SPP Markets+"
    url: "https://www.spp.org/western-services/marketsplus/"
    section: "Hedeflenen başlangıç, Ekim 2027; okundu 2026-12-28"
  - title: "ERCOT Nodal Protocols, Section 9, Settlement and Billing"
    url: "https://www.ercot.com/files/docs/2023/06/01/09-120126_Nodal.docx"
    section: "9.2.4, s. 9-5 (day-ahead statement); 9.5.4, 9.5.5, 9.5.8, s. 9-15 ile 9-18 (initial, final, true-up); 9.6, 9.7, s. 9-19 ve 9-20 (fatura ve ödeme)"
    date: "2026-12-01"
  - title: "ERCOT Nodal Protocols, Section 4, Day-Ahead Operations"
    url: "https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx"
    section: "4.5.2(5)-(6), s. 4-92, 4-93 (day-ahead fiyatının kesinleşmesi)"
    date: "2026-12-01"
  - title: "ERCOT Nodal Protocols, Section 6, Adjustment Period and Real-Time Operations"
    url: "https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx"
    section: "6.3(5)-(7), bölüm s. 6-3'ten (gerçek zaman fiyatının kesinleşmesi)"
    date: "2026-12-01"
  - title: "ERCOT Public API Specification"
    url: "https://github.com/ercot/api-specs/blob/main/pubapi/pubapi-apim-api.json"
    section: "NP4-196-M, NP4-197-M düzeltme ürünleri"
  - title: "gridstatus istemci kaynak kodu (ikincil kaynak)"
    url: "https://github.com/gridstatus/gridstatus"
    section: "ercot.py, miso_api.py, caiso/caiso.py: düzeltme ve sürüm alanları"
  - title: "Grid Status LMP dataset overview (ikincil kaynak)"
    url: "https://docs.gridstatus.io/data-guides/lmp-dataset-overviews.md"
    section: "ERCOT düzeltme verileri"
  - title: "Potomac Economics, 2025 State of the Market Report for ERCOT"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf"
    section: "PDF s. 30 (RTC, 2025-12-05, ORDC adder)"
  - title: "Monitoring Analytics, Q3 2026 State of the Market Report for PJM, Section 4"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec4.pdf"
    section: "PDF s. 7 (dispatch takibi kuralı, 2027'nin ilk yarısı)"
  - title: "BPA BP-26E Final Record of Decision"
    url: "https://www.bpa.gov/-/media/Aep/rates-tariff/bp-26e/bp-26e-a-01-bp-26e-rod.pdf"
    section: "§1.2.1, PDF s. 13 (EDAM, 2026-05-01)"
    date: "2026-11-10"
  - title: "RTO Insider, PGE EDAM entry (basın)"
    url: "https://www.rtoinsider.com/147173-pge-edam-entry-smooth-huge-opportunities"
    section: "2026-10-01 PGE girişi"
    date: "2026-10-01"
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
  - q: "In ERCOT, the operating day is Monday 2026-08-03. When does the real-time Initial Statement for this day come out?"
    choices: ["Wednesday 2026-08-05", "Saturday 2026-08-08", "Monday 2026-08-10"]
    answer: 2
    why: "The rule is the fifth day after the operating day, or the next business day if that day is not one. Day 5 is Saturday 08-08, so the statement comes out on Monday 08-10. 08-05 is the second business day, when the day-ahead statement comes out. 08-08 applies the five days but skips the business day rule."
  - q: "In PJM, the operating day is Thursday 2026-07-09. When does the first weekly bill for this day come out?"
    choices: ["Tuesday 2026-07-14", "Tuesday 2026-07-21", "Fifth business day, 2026-08-07"]
    answer: 1
    why: "A Tuesday bill covers days through the prior Wednesday. The 2026-07-14 bill stops at 07-08, so Thursday 07-09 is left out. The day goes on the 2026-07-21 bill, and payment is due Friday 07-24 at noon EPT. 2026-08-07 is the deadline for July's monthly bill. That bill is the final true-up of the weeklies, not the first cash."
---

In the US, the money for an operating day is not settled in one pass. The ISO first calculates it from estimates and preliminary meter reads, moves the cash within weeks, then corrects it for months. For a generator, "what did I earn in July?" has no single answer. The answer depends on which statement version you look at. That makes the calendar more than an accounting detail. It sets cash flow and collateral risk, and it decides what a data pipeline has to keep.

## How it works

**There are three families.** MISO, SPP and ERCOT use a fixed calendar counted from the operating day: S7, S14, S55 and S105 in MISO; S7, S53 and S120 in SPP; days 5, 55 and 180 in ERCOT's real-time market. The number after the S is how many days after the operating day the statement comes. ERCOT's day-ahead market has one statement, on the second business day. PJM, NYISO and ISO-NE close with weekly and monthly bills, followed by load reconciliation (truing up load to meters), meter correction, or a review window of two to five months. CAISO is the third family. It counts business days, from T+9B to T+24M. The month labels are only names: T+11M is 234 business days.

**Each version recomputes; only the difference is billed.** Every version recalculates the charge types with the new data. In MISO each statement is a full recalculation that shows up as an increment. In SPP, S53 and S120 "reflect the net changes" on the previous statement. ERCOT's Final and True-Up statements also show only the difference. So at S55 the whole amount is not paid again, only the difference.

**A statement is not an invoice.** A statement is the accounting for one operating day. An invoice is the money owed. SPP settles daily and invoices weekly, on Thursdays. MISO has invoiced on S7 since 2011-10-01. CAISO invoices every Wednesday. ERCOT invoices on the same business day as its statements, and one invoice covers both day-ahead and real-time.

**Meter data usually triggers the recalculation.** In MISO, S55 and S105 mainly take in new meter data. S105 is the last normal version. SPP wants meter data by noon on day 4 for S7, by day 48 for S53 and by day 110 for S120. ERCOT holds the True-Up until enough interval meter data has arrived, but not past day 365.

**Price is a separate layer.** While a statement corrects meter data, the price can change too. ISOs post a preliminary price, verify it and correct it if needed. Windows for correcting a bad price are short and strict. Once the window has passed, in SPP, NYISO and ISO-NE the correction goes to FERC. In ERCOT it goes to the ERCOT Board.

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
| $\bar{\lambda}^{\text{load-weighted}}$ | Monthly load-weighted RT LMP, RTO-wide | \$/MWh | PJM M28 §12.1; OA Schedule 1 §3.6.1 |
| $\bar{\lambda}^{\text{gen-weighted}}$ | Monthly generation-weighted RT LMP, specific to the pnode | \$/MWh | PJM M28 §12.1; OA Schedule 1 §3.6.1 |
| $\Delta kWh_h$ | Difference between InSchedule (the load-responsibility system) and the meter | kWh | PJM M28 §3.9 |
| $\phi_h$ | EDC (electric distribution company) loss de-ration factor: total transmission losses divided by total load including losses | dimensionless | PJM M28 §3.4 |
| $\pi^{E,RT}_h$ | Hourly RT System Energy Price | \$/MWh | PJM M28 §3.9 |
| $\pi^{C,RT}_h,\pi^{L,RT}_h$ | RT congestion and loss prices at the contract's aggregate sink bus. A residual metered load aggregate also carries an adjusted distribution rate, left out here | \$/MWh | PJM M28 §8.3, §9.3 |
| $\text{Due}_{s}$, $\text{Paid}_{s}$ | Amount due to and amount paid to net seller $s$ | \$ | PJM M29 §1.2 |
| $\text{Recovered}$, $\text{Due}_{\text{total}}$ | Total collected and total owed | \$ | PJM M29 §1.2 |

MISO and SPP also true up load inside the same statement: S55, S105 or S120 reruns the whole calculation. PJM uses a separate billing line. That line prices the meter difference at the hour's RT prices. The same two-month lag covers the lines shared by load ratio, such as operating reserve and regulation. A PJM meter error, by contrast, never goes back to that hour's LMP at all; it uses a monthly average. The formula above covers tie lines and generators. Dynamic schedules and pseudo-tie exports use other average prices (M28 §12.1).

The calendars differ by ISO as follows. The table shows the state as of 2026-12-28.

| ISO | Meter data | First cash | Later versions | Hard stop |
|---|---|---|---|---|
| PJM | InSchedule and Power Meter daily. Meter error corrections due by the last business day of the following month | Weekly bill every Tuesday, covering month-to-date through the prior Wednesday. Due at noon EPT three days later | Monthly bill by the fifth business day, a "final true up" of the weeklies. Load reconciliation on a two-month lag: January data due by March 31 | A meter error is not accepted if discovered "more than two years" after the metering. Billing adjustments run two years from the first invoice |
| MISO | Each run takes data received by noon EST the day before. Final meter data before S105 | Invoiced on S7 since 2011-10-01 | S7, S14, S55, S105, each a full recalculation | 120-calendar-day dispute limit, one-year resettlement limit. For continuing errors, the 12-month impact is measured against 0.5% of daily gross market activity |
| SPP | Noon on day 4 for S7 (the preceding Friday if that falls on a weekend), day 48 for S53, day 110 for S120 | Weekly invoice, Thursday by 08:00 CPT. Payment to SPP by 17:00 CPT the next Wednesday; SPP pays out on the second Friday | S7 "preliminary", S53, S120 "final". Then R-statements. A statement posts at the end of its day or on the next business day | Resettlements stop at day 330, leaving a dispute period before the Tariff's 365-day limit |
| NYISO | Generator, tie and sub-zone meters reviewed for 55 days from the initial invoice, plus 5 days. LSE (load-serving entity) bus data by day 70, posted on day 75 | Weekly invoice around Wednesday, monthly invoice within 5 business days | Advisory settlement by day 90, corrected invoice around day 120. Final LSE data by day 130, posted on day 135, plus 10 and 5 days | Five-month review from the initial invoice, then "finalized". A challenged invoice closes later: up to two months of evaluation, six in extraordinary cases, then a Close-Out Settlement |
| ISO-NE | Correction Limit: 101 days from the last operating day of the month. Corrected meter data reruns energy, NCPC, regulation, reserve, ARR and FCM settlement | Hourly charges twice a week (Monday and Wednesday), non-hourly charges monthly | Data Reconciliation Process, billed five months after the operating month. Then Requested Billing Adjustment. Resettlements appear in the monthly statement issued on the first Monday after the 9th | After the Correction Limit, a meter error is reopened only if it was reported in time and left unresolved, or is at least 1,000 MWh per asset in a month (III.3.7(f)) |
| ERCOT | The True-Up needs interval meter data for 99% of the ESI IDs (metering points) with a BUSIDRRQ profile, and for 90% at each meter reading entity with at least 20 of them | Day-ahead statement and its invoice on the second business day. Payment to ERCOT by 17:00 on the second bank business day after the invoice; ERCOT pays out by 17:00 on the next one | Real-time: Initial on day 5, Final on day 55, True-Up on day 180. If that is not a business day, the next one | If meter data is late the True-Up waits, until day 365 at the latest. Dispute deadlines were not read |
| CAISO | Submission by T+7B (BPA, 2022). What is missing at T+9B is filled in: expected energy for generation, scheduled demand for load | Initial statement at T+9B. Invoice every Wednesday, due four business days later | T+70B always. T+11M, T+21M and T+24M (234, 446 and 512 business days) if necessary | After T+24M only the Governing Board or FERC can order another statement. Disputes close at T+31B, T+92B, T+256B and T+468B, by statement (BPA, 2023) |

MISO, SPP, NYISO, ISO-NE and ERCOT close within about a year. PJM's limits run for two years, and CAISO can recalculate up to T+24M. T+nB means n business days after the operating day. CAISO counts every day it is open, which includes some federal holidays. Its older calendar, T+3B to T+36M, applies only to trading days from 2018 to 2020. In ERCOT a day is a calendar day unless the rule says business day.

Price correction rules are separate.

| ISO | Preliminary to final | Correction gate |
|---|---|---|
| PJM | Five-minute LMPs and ancillary service prices (MCPs) are reviewed before settlement (M11 §2.10-2.11) | Data input, program and logging errors. If a constraint log is entered with a delay of under four LPC (Locational Pricing Calculator) intervals, no recalculation; four or more, recalculation |
| MISO | Interval ex-post prices are preliminary until daily verification is complete (BPM-002 §9.1). Final hourly prices are due by 17:00, five business days after the operating day | Corrections after final come out as named packs on Market Reports, for example "July 15 2026 Pricing Correction" |
| SPP | SPP flags the errors that may need a correction; the public price files carry no version field | Only for a software or data error with "significant" impact. If notice comes later than 17:00 five business days after the operating day, SPP requests FERC approval. A DA correction keeps the original commitment |
| NYISO | A price is treated as correct unless it is reserved | For RT, notice by 17:00 on the calendar day after the operating day; for DA, before the operating day starts. Correction within 2 business days for DA and 4 for RT. After that, only FERC or a court |
| ISO-NE | RT prices post as provisional. Finalization "shall not exceed five business days" (III.2.9A) | If the limit is exceeded, an emergency FERC filing. DA results are final when published unless notice goes up before 00:01 on the operating day. Corrected results within 3 business days, or the original results stand (III.2.9B) |
| ERCOT | Prices are final on the second business day after the operating day: day-ahead at 10:00, real-time at 16:00 (4.5.2(6), 6.3(7)) | Before that, a correction needs a change of more than \$0.05/MWh at a node or \$0.02/MWh at a load zone or hub, more than 10 changed prices day-ahead or 50 in real time, or in real time an effect of more than \$500. After that, ERCOT cannot change a price on its own. It must notify the market within 30 days of the operating day, and the ERCOT Board decides. Corrections come as separate reports, NP4-196-M (DAM) and NP4-197-M (RTM) |
| CAISO | Day-ahead prices can be corrected until the end of the third business day after the trading day, real-time prices until the end of the fifth (Section 35.2). For a new area the window is 10 business days: day-ahead for at most 180 days after an EDAM entry, real-time for at most 90 days after an EIM entry | After that, only if FERC directs it, or if CAISO logged a processing or publication error inside the window. The limit is then 20 business days, or 30 when an EDAM or EIM area was separated from the market (35.3) |

PacifiCorp's 180 days ended by 2026-10-28. PGE joined EDAM on 2026-10-01, so the longer day-ahead window can last until 2027-03-30. The tariff does not say whether it covers every day-ahead price or only those of the new area.

In ISO-NE's hourly RT files, we compared ten days in October 2026, every third day from the 1st to the 28th. No price changed from preliminary to final, at the Hub or at any other location. All ten final files were generated on the next business day. The preliminary file for October 1 lacked the first hour; the final file had it. This is a short sample, not a rule.

Recent changes to the calendars and to the charges they calculate:

| Date | ISO | Change | Status |
|---|---|---|---|
| 2024-12-16 and 2025-07-19 | MISO | BPM-005 r27: resettlement timebar under ER25-117-000. r28: meter data under ER25-1729-000 | In effect |
| 2025-03 | ISO-NE | Day-ahead reserve markets, a new term in NCPC revenue | In effect |
| 2025-12-05 | ERCOT | RTC+B went live, the ORDC adder ended | In effect |
| 2026-03-01 | PJM | M28 Rev. 104: Secondary Reserve opportunity cost of \$0 for units cleared offline | In effect |
| 2026-04-01 | SPP | RTO West: separate East and West Balancing Authority Areas in prices and uplift | New |
| 2026-05-01 | CAISO | EDAM started with PacifiCorp; PGE joined on 2026-10-01 | New |
| 2026-07-17 | SPP | Protocols v119: the document that holds the formulas is now called the Settlements Calculation Guide | New |
| 2026-11-01 | ISO-NE | Current Section III text in effect, ER26-105-000 | New |
| 2026-12-01 | PJM | M28 Rev. 105: separate regulation up and regulation down credits, ER24-1772 | New |
| 2026-12-24 | CAISO | Last day to dispute the T+70B statements of May, June and July 2026. FERC waived the usual 22 business days (ER26-3104, ER27-230) | Ended |
| First half of 2027, expected | PJM | Following-dispatch screen for uplift, approved by FERC on 2025-12-05 | Approved, not yet implemented |
| 2027-10, target | Markets+ | S7, S53, S120, R-statements up to day 330 | Not yet operating |

::: dikkat
"Final" does not have one meaning. MISO has two price files and four statements. `rt_lmp_final` is the final price and S105 is the final money calculation; they are different things. On top of that, when a Pricing Correction pack comes out later and holds the right values, the daily `rt_lmp_final` file may stay as first posted. Whether the old file is overwritten could not be confirmed. Revenue rebuilt from public data is therefore a good approximation, not the statement amount.
:::

::: dikkat
The deviation on the first statement may not be a real deviation. If meter data is missing at T+9B, CAISO uses total expected energy for generation (tariff 11.29.7.1.1). For load it uses scheduled demand, raised by 15% when actual system demand is more than 15% above schedule. The initial statement can therefore show little or no uninstructed imbalance. The real difference arrives at T+70B.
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
| ERCOT | Day-ahead statement and invoice, second business day. Both prices become final that day | Friday 2026-07-10 |
| ERCOT | Real-time Initial, day 5 | Monday 2026-07-13 |
| ERCOT | Payment of the day-ahead invoice to ERCOT, then by ERCOT | Tuesday 2026-07-14, Wednesday 2026-07-15 |
| ERCOT | Real-time Final, day 55 | Tuesday 2026-09-01 |
| ERCOT | Real-time True-Up, day 180 | Monday 2027-01-04 |
| ERCOT | Latest True-Up if meter data is late, day 365 | Thursday 2027-07-08 |
| CAISO | Initial statement, T+9B | Tuesday 2026-07-21 |
| CAISO | T+70B, depending on which federal holidays CAISO works | 2026-10-14 to 2026-10-16 |

The same day reaches a bill in two days in ERCOT's day-ahead market and in six days in PJM, and reaches S7 in seven days in MISO. The last normal MISO version, though, comes 105 days later.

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
**The money side is private.** Statement versions are visible only to the participant. An SPP statement carries its type (S7, S53, S120, `R<ddd>`), its version and a unique ID. On a PJM bill, Load Reconciliation is a separate line, and a Billing Adjustment is marked "A" in the "ADJ" column and netted against the original amount. Two public traces come close. PJM posts load reconciliation rates by zone in `load_recon_bill_deter_daily` and `load_recon_bill_deter_hrly`. For ERCOT, gridstatus has a `get_hourly_load_post_settlements` call.

**The price side is public.**

| System | Product | Field |
|---|---|---|
| PJM Data Miner 2 | `rt_fivemin_hrl_lmps`, `rt_unverified_fivemin_lmps` | `version_nbr`, `row_is_current`. The unverified feed has neither |
| PJM Data Miner 2 | `hrl_load_prelim`, `hrl_load_estimated`, `hrl_load_metered` | `is_verified`, only in `hrl_load_metered` |
| MISO | `{date}_rt_lmp_prelim.csv`, `{date}_rt_lmp_final.csv` | Status in the file name. `preliminaryFinal` on the keyed API |
| MISO | Market Reports | Pricing Correction packs |
| ISO-NE | `lmp_rt_prelim_YYYYMMDD.csv`, `lmp_rt_final_YYYYMMDD.csv` | Status in the file name |
| ERCOT | NP4-196-M, NP4-197-M | `SPPOriginal`, `SPPCorrected`, `PriceCorrectionTime`. The LMP variant has `LMPOriginal`, `LMPCorrected` |
| CAISO OASIS | `PRC_CORR_GRP` | `TRADE_DATE`, `CORRECTION_METHOD`, `CORRECTION_REASON`, `REPORT_GENERATED` |
| SPP | `ESTIMATED_PRICES_YYYYMM.csv` | Intervals with estimated prices, by BAA. No version field in the sample files of the v36 data guide |

A live test on 2026-12-28: MISO had the prelim file for 2026-12-26, the final file returned 404, and the final for 2026-12-22 existed. ISO-NE's `lmp_rt_final_20261226.csv` read "No data exists for this period." A data pipeline should treat this as a page not yet published, not as an error.

Rule of thumb: keep `version_nbr` for PJM and the file's `Last-Modified` value for MISO, and in ERCOT lay the correction report over the original series. SPP has no version field, so re-fetch recent days and compare checksums.
:::
