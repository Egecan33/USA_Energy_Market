---
id: gaz-gunu
track: gaz
title: "The gas day and nominations: overlap with the power day"
minutes: 25
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: []
source_metadata_lang: tr
sources:
  - title: "FERC Order 809, Coordination of the Scheduling Processes of Interstate Natural Gas Pipelines and Public Utilities, 80 FR 23198 (2015-04-24)"
    url: "https://www.govinfo.gov/content/pkg/FR-2015-04-24/pdf/2015-09275.pdf"
    section: "¶5, ¶28, ¶87; Tablo 7 ve 8, s. 23213-23215"
  - title: "Tennessee Gas Pipeline FERC tarifesi (sayfalar 2016-04-01'den geçerli)"
    url: "https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf"
    section: "GT&C Art. I (3), (30); Art. IV §2(d)-(i), Sheet 312-315, NAESB WGQ 1.3.2 aktarımı; Art. X §4.4; LMS-MA §7(a)(ii)"
  - title: "El Paso Natural Gas FERC tarifesi"
    url: "https://pipeline2.kindermorgan.com/Documents/PDFView.aspx?code=EPNG&fname=EPNG_EntireTariff.pdf"
    section: "GT&C §1.12; §14.1(b)(ii)"
  - title: "FERC Order 587-AB, 91 FR 31651 (2026-05-28)"
    url: "https://www.govinfo.gov/content/pkg/FR-2026-05-28/pdf/2026-10600.pdf"
    section: "¶20-22"
  - title: "FERC Order 587-AA (2024-12-09)"
    url: "https://www.govinfo.gov/content/pkg/FR-2024-12-09/pdf/2024-28090.pdf"
    section: "NAESB WGQ Version 4.0 uyum tarihleri"
  - title: "Colorado Interstate Gas, Order 587-AB uyum dosyası (2026-08-31)"
    url: "https://pipeline2.kindermorgan.com/Documents/CIG/RP26-1158-000_Order_No._587-AB_Compliance_Filing-20260831161755.pdf"
    section: "RP26-1158-000"
  - title: "18 CFR 284.12, Standards for pipeline business operations and communications (2025 baskısı)"
    url: "https://www.govinfo.gov/content/pkg/CFR-2025-title18-vol1/pdf/CFR-2025-title18-vol1-sec284-12.pdf"
    section: "§284.12(a)(1); (b)(1)(i)(A), (B)"
  - title: "18 CFR 284.13, boru hattı bilgi yayını yükümlülükleri"
    url: "https://www.law.cornell.edu/cfr/text/18/284.13"
    section: "§284.13"
  - title: "PJM Manual 11, Rev. 138 (2026-12-01'den geçerli)"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf"
    section: "s. 12; §2.3.1; §2.5.4"
  - title: "MISO BPM-002 r27 (2026-09-30'dan geçerli)"
    url: "https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip"
    section: "Exhibit 2-1"
  - title: "SPP Integrated Marketplace Protocols 121 (2026-11-03)"
    url: "https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip"
    section: "§4.3.1, §4.3.2"
  - title: "NYISO Market Services Tariff (2026-10-29'da yayımlanan)"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "§4.2.1.1, §4.2.5"
  - title: "ISO-NE Market Rule 1 (2026-11-01'den geçerli)"
    url: "https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf"
    section: "III.1.10.1A, III.1.10.8(b)"
  - title: "ERCOT Nodal Protocols, Section 4 (2026-12-01)"
    url: "https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx"
    section: "§4.5.1(1), s. 4-85; §4.5.2(1), (2), s. 4-90"
  - title: "CAISO tarifesi, Appendix A (2026-05-29)"
    url: "https://www.caiso.com/documents/appendix-a-master-definition-supplement-as-of-may-29-2026.pdf"
    section: "Market Close, PDF s. 128"
  - title: "CAISO BPM for Market Instruments, v96 (2026-12-07)"
    url: "https://bpmcm.caiso.com/BPM%20Document%20Library/Market%20Instruments/BPM_for_Market%20Instruments_V96_Clean.doc"
    section: "PDF s. 37-38, 133"
  - title: "NYISO 2025 State of the Market Report, Potomac Economics (2026-05-19)"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf"
    section: "s. 219, gaz günü başlangıcı"
  - title: "ISO-NE IMM 2025 Annual Markets Report"
    url: "https://www.iso-ne.com/static-assets/documents/100035/2025-annual-markets-report.pdf"
    section: "s. 33, gaz günü tanımı, HE11 başlangıcı"
quiz:
  - q: "A shipper wants to add 12,000 MMBtu to a gas day that began at 09:00 CCT. Under Intraday 2, flow starts at 18:00 CCT. Spread evenly, what is the extra hourly rate?"
    choices: ["500.0 MMBtu/h", "631.6 MMBtu/h", "800.0 MMBtu/h", "1,090.9 MMBtu/h"]
    answer: 2
    why: "18:00 CCT is 9 hours after the gas day starts, so h_e = 9 and 24 − 9 = 15 hours remain. 12,000 / 15 = 800. 500 spreads the gas over the whole day. 631.6 uses the 19 hours of Intraday 1, and 1,090.9 the 11 hours of Intraday 3. A later cycle squeezes the same quantity into fewer hours."
  - q: "A PJM plant burns gas in HE8 of power day D. Which gas day does that gas belong to, and when did that gas day's Timely deadline close?"
    choices: ["Gas day D, deadline D-1 13:00 CCT", "Gas day D-1, deadline D-2 13:00 CCT", "Gas day D, deadline D 13:00 CCT", "Gas day D-1, deadline D-1 13:00 CCT"]
    answer: 1
    why: "In Eastern markets the gas day starts at 10:00 EPT. HE1 through HE10 stay in the previous gas day, so HE8 is in gas day D-1. Its Timely deadline is D-2 at 13:00 CCT. The day-ahead results for day D come out on the afternoon of D-1. So for the first ten hours of every power day, you nominate gas before you see that day's results."
  - q: "ISO-NE posts day-ahead results by 13:30 EPT at the latest. The Timely deadline is 13:00 CCT. In the limiting case, how much time is left between the results and the deadline?"
    choices: ["None; the results come 30 minutes after the deadline", "0 minutes", "30 minutes", "90 minutes"]
    answer: 2
    why: "First put both times on the same clock. 13:30 EPT is 12:30 CCT. 13:00 − 12:30 = 30 minutes. The first choice forgets the time zone and compares 13:30 with 13:00 directly. That is the most common mistake in cross-market timing."
  - q: "Suppose the example plant's gas-day total was nominated correctly. At HE22, Δ_k comes out at −10,720 MMBtu. What does that mean?"
    choices: ["The plant must buy 10,720 MMBtu more gas", "The plant is running ahead of flat flow, and the gap returns to zero by the end of the day", "The plant pays for a 10,720 MMBtu imbalance at the end of the day", "The pipeline cuts 10,720 MMBtu"]
    answer: 1
    why: "Δ_k is the shape of the day, not a shortfall in quantity. At low load the plant draws below the flat rate, and the gap closes over the day. In the example Δ_24 = 0. The real shortfall is ΔQ in the surprise case. It also comes out at 10,720 MMBtu, but that is a numerical coincidence. One is shape; the other is missing gas."
  - q: "A plant on interruptible transportation is called on Tuesday at 15:00 CCT for the evening peak. The pipeline is full. Can it get gas that evening through the standard cycles?"
    choices: ["Yes, through Intraday 2, with flow starting at 18:00 CCT", "Yes, through Intraday 3, by bumping non-firm flows", "Not through the standard cycles: Intraday 2 has closed, Intraday 3 flows from 22:00, and it allows no bumping", "Yes, through Evening, with flow starting the same evening"]
    answer: 2
    why: "The Intraday 2 deadline was 14:30, 30 minutes earlier. Intraday 3's deadline is 19:00, but its flow starts at 22:00, 7 hours after the call. That cycle lets no one be bumped, and the pipeline is full. Evening nominates for Wednesday's gas day, with flow starting at 09:00 CCT. If the tariff offers an extra opportunity the answer changes, so check the pipeline's own tariff."
---

The Gas Day is the 24-hour day on which US interstate pipelines account for gas. It starts at 09:00 Central Clock Time (CCT). A nomination is the shipper telling the pipeline how many MMBtu it will flow that day. A gas-fired plant lives on two calendars. The power day sets its electric schedule, and the gas day sets its right to gas. The two days do not start at the same hour. In PJM, the first 10 hours of every power day fall in the previous gas day. And day-ahead results arrive, in the limiting case, only 30 minutes before the main gas deadline. So the plant chooses part of its gas before it sees its schedule. This lesson works out the split hour by hour and shows how much extra hourly flow a late nomination asks of the pipeline.

## How it works

**Gas Day.** The day starts at 09:00 CCT and ends at 09:00 CCT the next day. For interstate pipelines the clock is national: 18 CFR 284.12(b)(1)(i)(B) sets it. The federal regulator, FERC, took up this start time in Order 809 (2015) and left it alone: "we will not revise the nationwide Gas Day in this proceeding". The same order moved the Timely deadline from 11:30 to 13:00 CCT and added a third intraday cycle.

**Units.** US bills are written in Dth (dekatherms). Prices are quoted per MMBtu. The industry treats 1 Dth as 1 MMBtu. In this lesson quantities are in MMBtu and rates in MMBtu/h.

**Nomination.** The party holding the transportation rights, the shipper, gives the pipeline a daily quantity. The pipeline confirms both ends (confirmation). The result is the scheduled quantity. No one pays for this quantity as such. But it sets how much the shipper may flow, who gets cut, and the baseline for the later imbalance calculation. Imbalance charges are covered in a separate lesson.

**Five standard cycles.** The times are a standard of NAESB, the industry standards body. 18 CFR 284.12(a) makes that standard binding on interstate pipelines, and Order 809 brought in the current times. The NAESB text itself is paid, so the table follows TGP's tariff, which reproduces it. The deadlines, posting times and flow starts match Tables 7 and 8 of Order 809. All times are CCT. D is the gas day.

| Cycle | Nomination sent | Received by pipeline | Quick response | Confirmations | Scheduled quantities | Flow starts | Bumping |
|---|---|---|---|---|---|---|---|
| Timely (D-1) | 13:00 | 13:15 | 13:30 | 16:30 | 17:00 | 09:00 D | No prior flow |
| Evening (D-1) | 18:00 | 18:15 | 18:30 | 20:30 | 21:00 | 09:00 D | Interruptible only |
| Intraday 1 (D) | 10:00 | 10:15 | 10:30 | 12:30 | 13:00 | 14:00 | Interruptible only |
| Intraday 2 (D) | 14:30 | 14:45 | 15:00 | 17:00 | 17:30 | 18:00 | Interruptible only |
| Intraday 3 (D) | 19:00 | 19:15 | 19:30 | 21:30 | 22:00 | 22:00 | No |

**Bumping.** A higher-priority nomination cuts lower-priority scheduled flow. Firm service is reserved, uninterruptible transportation. Secondary firm is a firm shipper's use of its rights away from the primary points in its contract. Interruptible service flows if capacity is left over, and it is the first to be cut. In the Evening cycle, scheduled secondary firm service cannot be cut: "already scheduled secondary firm service cannot be bumped". Intraday 3 allows no bumping. TGP's tariff puts it as "Bumping is not allowed". The table shows the standard; a tariff can go further. On TGP, a firm storage customer may bump secondary firm service in Intraday 1 and 2 (Art. IV §2(f)). A pipeline may add cycles. TGP also takes hourly nominations between 23:00 and 08:00 CCT, if the pipeline and both connected parties agree (§2(e)).

**The flat-flow assumption.** Order 809 ¶5 says: "pipeline services are generally based on the assumption of uniform hourly flows over the Gas Day". In other words, service assumes the daily quantity is spread evenly over 24 hours. This is called ratable flow. A gas plant, though, ramps. The pipeline tolerates the gap only as far as its tariff allows. When TGP declares a Critical Day, it can require "uniform hourly quantities". EPNG penalizes hourly scheduling above a safe harbor. The band is the greater of 13% of hourly entitlement and 200 Dth/h.

**Overlap with the power day.** Four problems stack up.

1. The gas day cuts the morning ramp in half. Commenters from the electric industry told FERC that the 09:00 start "splits the morning electric load ramp into two Gas Days" (Order 809 ¶28). One nomination covers parts of two power days.
2. The first hours of power day D are in gas day D-1. That gas day's Timely deadline closes on D-2. Day-ahead results come out on the afternoon of D-1. So you choose the gas for those hours without seeing the results.
3. In some markets, the gap between the results and the next gas day's Timely deadline is measured in minutes. In ERCOT and CAISO the results come after it.
4. Reliability commitment often comes after Timely. PJM's RAC run is at 14:15 EPT, 15 minutes after the deadline. SPP's Day-Ahead RUC run starts by 13:45 CPT, or 45 minutes after the results if that is later. 13:45 CPT is 45 minutes after the deadline. MISO runs its Post-DA RAC by 18:00 EPT and sends start-up notices from then until midnight. 18:00 EPT is 17:00 CCT, so the first notices come 60 minutes before the Evening deadline and later ones can miss it.

If the plant buys gas without waiting for the results, it takes on the opposite risk. Order 809 describes it: the plant may have to sell surplus gas and capacity in the "less liquid Evening or intraday Nomination Cycles". Some markets act on their own side. NYISO lets bids update fuel type and fuel price until 04:45 on the day before the dispatch day. PJM schedules its intraday reliability runs (reliability recommitment) at 09:00, 14:15 and 18:00 EPT, lined up with the gas cycles.

**Recent changes.** The rules below change visibility, not timing. Order 587-AB changes three standards, and none of them sets a nomination deadline or the start of the gas day.

| Date | Event |
|---|---|
| 2025-08-01 | Compliance date for NAESB WGQ Version 4.0 (Order 587-AA) |
| 2026-05-28 | Order 587-AB published: new WGQ 0.3.30, new 5.3.74, revised 4.3.23 |
| 2026-07-27 | Order 587-AB took effect |
| 2026-08-31 | CIG, a Kinder Morgan pipeline, filed its compliance tariff (RP26-1158). Filings were due by 2026-09-01 |
| 2027-01-01 | Compliance with Order 587-AB required |

## Calculation

The calculation has five steps. First, put each power hour in the right gas day. Then add up the burn and measure the gap from flat flow. Then find the shortfall between plan and actual. Then spread the shortfall over the remaining hours. Finally, measure the gap between the results and the deadline.

**1. Assign each power hour to a gas day.** $H_0$ is the local start hour of the gas day. HE $h$ is the hour from $h-1$ to $h$ (hour ending).

::: formul
$$GD(D, h) = D - 1 \quad (h \le H_0), \qquad GD(D, h) = D \quad (h > H_0)$$
:::

A gas day's Timely deadline is 13:00 CCT on the day before that gas day.

**2. Gas-day quantity and the gap from flat flow.** $k$ is the hour of the gas day. In an Eastern market, hour $k = 1$ is HE11.

::: formul
$$b_k = MW_k \cdot HR_k, \qquad Q_g = \sum_{k=1}^{24} b_k, \qquad \bar q = \frac{Q_g}{24}, \qquad \Delta_k = \sum_{j=1}^{k} (\bar q - b_j)$$
:::

**3. Shortfall between plan and actual.** $A$ is the set of hours that differ from the plan.

::: formul
$$\Delta Q = \sum_{k \in A} \left( b_k^{fiili} - b_k^{plan} \right)$$
:::

**4. Intraday change.** A later cycle changes only the rest of the day. The scheduled rate stays at the old level until hour $h_e$, then rises.

::: formul
$$h_e = T_{flow} - 9, \qquad q_{extra} = \frac{\Delta Q}{24 - h_e}$$
:::

::: formul
$$p_k = \bar q_{plan} \quad (k \le h_e), \qquad p_k = \bar q_{plan} + q_{extra} \quad (k > h_e), \qquad G_k = \sum_{j=1}^{k} (p_j - b_j)$$
:::

**5. Gap between the results and the deadline.** Convert both times to CCT and subtract.

::: formul
$$S_{slack} = T_{Timely} - T_{DA}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $D$ | Power day | day | ISO calendar |
| $h$ | Power hour, hour ending | 1 to 24 | ISO calendar |
| $H_0$ | Local start of the gas day | hour | 18 CFR 284.12(b)(1)(i)(B); NYISO SOM p. 219 |
| $GD$ | Gas day the hour falls in | day | Definition |
| $k$ | Gas-day hour, 1 to 24 | hour | Order 809, Gas Day |
| $MW_k$ | Plant output in hour $k$ | MW | Plant schedule |
| $HR_k$ | Heat rate, fuel burned per MWh at that load | MMBtu/MWh | Plant data |
| $b_k$ | Burn in hour $k$ | MMBtu/h | Definition |
| $Q_g$ | Gas-day quantity, the number that goes into the nomination | MMBtu | TGP GT&C Art. IV |
| $\bar q$ | Flat hourly rate | MMBtu/h | Order 809 ¶5 |
| $\Delta_k$ | Cumulative gap from flat flow. Negative means the plant has drawn more than its share | MMBtu | Definition |
| $b_k^{plan}$, $b_k^{fiili}$ | Burn at nomination time and in the final schedule (fiili: actual) | MMBtu/h | Definition |
| $\Delta Q$ | Quantity to add | MMBtu | Definition |
| $T_{flow}$ | Flow start of the cycle | hour, CCT | Order 809 Tables 7-8 |
| $h_e$ | Hour the change takes effect, counted from 09:00 CCT | hour | Order 809 Tables 7-8 |
| $q_{extra}$ | Rate added to the remaining hours | MMBtu/h | Definition, even spread |
| $\bar q_{plan}$ | Scheduled flat rate before the change | MMBtu/h | Definition |
| $p_k$ | Scheduled rate in hour $k$ | MMBtu/h | Definition |
| $G_k$ | Cumulative gap from the new schedule | MMBtu | Definition |
| $T_{Timely}$ | Timely deadline, 13:00 CCT | hour | Order 809 |
| $T_{DA}$ | Day-ahead results time, converted to CCT | hour | Table below |
| $S_{slack}$ | Gap between the results and the deadline | minutes | Definition |

$q_{extra}$ is an even spread and a simplification. TGP's tariff sets the limits. A nomination is always a daily quantity, and the last valid one replaces the earlier ones. The pipeline may refuse a change that needs an excessive swing in hourly flow, or one that falls below what has already been scheduled to flow that day (Art. IV §2(h)). When TGP agrees to move flow early, the hourly step is capped at 1/24 of the contract's daily maximum (§2(d)). The formulas assume a 24-hour day. On clock-change days the gas day still runs from 09:00 to 09:00 clock time, so it has 23 or 25 hours, and 24 has to be replaced. EPNG's tariff says this openly (GT&C §1.12).

Remaining hours by cycle. The last column is the first power hour affected in an Eastern market.

| Cycle | Flow starts (CCT) | $h_e$ | $24 - h_e$ | First $k$ affected | Eastern hour |
|---|---|---|---|---|---|
| Timely, Evening | 09:00 | 0 | 24 | 1 | HE11 |
| Intraday 1 | 14:00 | 5 | 19 | 6 | HE16 |
| Intraday 2 | 18:00 | 9 | 15 | 10 | HE20 |
| Intraday 3 | 22:00 | 13 | 11 | 14 | HE24 |

**How markets differ.** The gas clock is national; the power clock is not. The first difference is how many hours fall in the previous gas day, that is, $H_0$.

| Time zone | Local gas day start ($H_0$) | Power hours in the previous gas day | First hour of the new gas day |
|---|---|---|---|
| Eastern (EPT): PJM, NYISO, ISO-NE | 10:00 | 10 | HE11 |
| Central (CPT): SPP, ERCOT | 09:00 | 9 | HE10 |
| Pacific (PPT): CAISO | 07:00 | 7 | HE8 |

The second difference is $S_{slack}$. Eastern time is one hour ahead of CCT.

| Market | Day-ahead close | Results | Results in CCT | Left before Timely |
|---|---|---|---|---|
| PJM | 11:00 EPT | By 13:30 EPT, "or as soon as practicable thereafter" | 12:30 | 30 min |
| MISO | 10:30 EPT | 13:30 EPT, preliminary (ex-ante) | 12:30 | 30 min |
| ISO-NE | 10:30 EPT | By 13:30 EPT at the latest. Usually posted around 13:00 | 12:30, typically 12:00 | 30 min limit, about 60 min typical |
| NYISO | 05:00 EPT | 11:00 EPT | 10:00 | 180 min |
| SPP | 09:30 CPT | Schedules by 13:00 CPT, prices after that | 13:00 | 0 min at the limit |
| ERCOT | 10:00 CPT | By 13:30 CPT at the latest | 13:30 | −30 min at the limit |
| CAISO | 10:00 PPT | 13:00 PPT, "approximately" in one passage of its manual | 15:00 | −120 min |

The gaps are computed from the limit times. If results come early, the gap grows. A minus sign means that Timely closes before the results.

::: dikkat
**Same number, different meaning.** In the example, $\Delta_{12}$ and the surprise $\Delta Q$ both come out at 10,720 MMBtu. That is a coincidence of the 16-hour and 8-hour schedule. $\Delta_k$ is the shape of the day and is zero at the end of the day. If the pipeline allows it, no extra gas is needed. $\Delta Q$ is gas that was never bought or nominated.

**The Timely deadline is not the last word.** Submitting at 13:00 does not guarantee flow. Confirmations run to 16:30, and scheduled quantities to 17:00. In PJM, even if you nominate within 30 minutes of the results, you can still lose part of the quantity later.

**Do not mix clocks.** Convert to CCT before every comparison. MISO price files are in EST all year, but its deadlines are in EPT. One market, two clocks. In winter, 09:00 CST is 10:00 EST, so the new gas day starts at HE11 in the file. In summer, 09:00 CDT is 09:00 EST, so it starts at HE10 in the file. CCT follows daylight saving time (TGP GT&C Art. I, definition 30).

**Not every pipeline is interstate.** This schedule is FERC's interstate rule. 18 CFR 284.12 binds interstate pipelines only. An intrastate pipeline, as in much of Texas, can keep its own schedule, which this lesson does not cover. TGP is also an example, not the national rule. Each pipeline's own tariff governs.
:::

## Example

::: ornek
**This is an example, not a real plant.** The schedule is illustrative. The clock rules come from the sources above. The numbers were run in Python.

A 700 MW CCGT (combined-cycle plant) sits in PJM. From HE7 to HE22 it runs at 700 MW and 7.0 MMBtu/MWh. In the other hours it runs at 300 MW and 7.4 MMBtu/MWh. Days D and D+1 have the same schedule.

**Step 1, burn.** Full load: 700 × 7.0 = 4,900 MMBtu/h. Low load: 300 × 7.4 = 2,220 MMBtu/h. The difference is 2,680 MMBtu/h.

**Step 2, put the hours in the gas day.** Gas day D starts at 10:00 EPT on day D. It holds HE11-HE24 of D and HE1-HE10 of D+1. That makes 12 + 4 = 16 hours at full load and 2 + 6 = 8 hours at low load.

**Step 3, daily quantity.** $Q_g$ = 16 × 4,900 + 8 × 2,220 = 96,160 MMBtu. $\bar q$ = 96,160 / 24 = 4,006.67 MMBtu/h. Peak burn is 122.3% of the flat rate. Measured against EPNG's 13% band, the limit would be 4,527.53 MMBtu/h, and the peak exceeds it by 372.47 MMBtu/h. This is only for scale. It assumes the hourly entitlement equals the flat rate, and the plant is not on EPNG.

**Step 4, gap from flat flow.**

| $k$ | Hour | $b_k$ (MMBtu/h) | $\Delta_k$ (MMBtu) |
|---|---|---|---|
| 1 | HE11, D | 4,900 | −893.33 |
| 12 | HE22, D | 4,900 | −10,720 |
| 13 | HE23, D | 2,220 | −8,933.33 |
| 20 | HE6, D+1 | 2,220 | +3,573.33 |
| 21 | HE7, D+1 | 4,900 | +2,680 |
| 24 | HE10, D+1 | 4,900 | 0 |

At 22:00 EPT the plant is 10,720 MMBtu ahead of flat flow. It gives that back overnight. The largest gap the other way is +3,573.33 MMBtu.

**Step 5, splitting the power day.** Total burn for power day D is 96,160 MMBtu. The first 10 hours come to 6 × 2,220 + 4 × 4,900 = 32,920 MMBtu. So 34.23% of the burn is in the previous gas day. The same local schedule splits less in other time zones:

| Time zone | Hours in the previous gas day | MMBtu | Share |
|---|---|---|---|
| Eastern | 10 | 32,920 | 34.23% |
| Central | 9 | 28,020 | 29.14% |
| Pacific | 7 | 18,220 | 18.95% |

**Step 6, the surprise.** The plant filed Timely for gas day D on D-1. That day it counted HE7-HE10 of D+1 as low load. It nominated 12 × 4,900 + 12 × 2,220 = 85,440 MMBtu, a flat rate of 3,560 MMBtu/h. At 13:30 EPT on day D, the D+1 results came in at full load. The shortfall:

$\Delta Q$ = 4 × (4,900 − 2,220) = 10,720 MMBtu. That is 12.55% of the nominated quantity.

**Step 7, which cycle is open.** 13:30 EPT is 12:30 CCT. The Intraday 1 deadline (10:00) closed 150 minutes earlier. Intraday 2's deadline is 120 minutes away, Intraday 3's 390 minutes. At the same moment, 30 minutes remain before the Timely deadline for gas day D+1. The plant does two jobs at once: it repairs today and nominates tomorrow.

**Step 8, the cost of the repair as an hourly rate.**

| Cycle | Hours left | $q_{extra}$ (MMBtu/h) | New scheduled rate (MMBtu/h) | Increase | $G_{12}$, HE22 (MMBtu) | Bumping |
|---|---|---|---|---|---|---|
| Intraday 2 | 15 | 714.67 | 4,274.67 | 20.1% | −13,936 | Yes |
| Intraday 3 | 11 | 974.55 | 4,534.55 | 27.4% | −16,080 | No |

Check: 9 × 3,560 + 15 × 4,274.67 = 96,160 MMBtu. If you miss Intraday 2, the same gas needs 259.88 MMBtu more capacity per hour. And you cannot bump anyone. If the pipeline is full and your rights are not firm, the gas may not come.

Why does $G_{12}$ grow? Under Intraday 2 the new rate starts at hour $k = 10$, so it runs for 3 hours before HE22. Under Intraday 3 it starts at hour $k = 14$, after HE22. So with Intraday 3 the plant reaches HE22 at the old rate of 3,560 MMBtu/h, and has drawn 16,080 MMBtu more from the pipeline than scheduled.
:::

## Where to find it in the data

::: veri
**Today.** There is no national nomination feed. 18 CFR 284.13 requires interstate pipelines to post available capacity, design quantities and scheduled quantities. Each pipeline posts them in its own informational postings. Notices of stress go in its critical notices. TGP posts pooling and regional position notices on its Interactive Website (LMS-MA §7(a)(ii)).

**After 2027-01-01.** Order 587-AB adds a new posting category called "Gas Electric Coordination". For power plants connected directly to the pipeline, the example fields are Cycle Indicator (Cycle), Effective Gas Day, Effective Time, plant location, measurement basis, posting date and time, and scheduled quantity. The standard lists them as "examples of the data that could be posted". Pipelines may not post the same fields. The rule is new and not yet in force.

**Plant burn.** None of the sources used here publishes it daily. Hourly generation by fuel is in EIA-930 (federal hourly grid data) and in ISO fuel mix feeds. You estimate burn from those.

**Day-ahead results.** You read $T_{DA}$ from the price postings. PJM Data Miner `da_hrl_lmps`, MISO `YYYYMMDD_da_exante_lmp.csv`, NYISO `damlbmp_zone`, ISO-NE `WW_DALMP_ISO_YYYYMMDD.csv`. The stamp in the ISO-NE file shows when it was made. In ten files for days between 2026-09-14 and 2026-12-28, nine stamps run from 12:42 to 13:24 Eastern. One is 14:42, on 2026-09-14.
:::
