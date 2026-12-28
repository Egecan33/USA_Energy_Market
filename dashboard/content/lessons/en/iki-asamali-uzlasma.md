---
id: iki-asamali-uzlasma
track: uzlasma
title: "Two-settlement accounting for generators and load"
minutes: 25
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: [iki-uzlastirma]
source_metadata_lang: tr
sources:
  - title: "PJM Manual 28: Operating Agreement Accounting, Rev. 105"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf"
    section: "§1A.1 (beş dakikalık uzlaştırma, PDF s. 15-18), §3.4 (kayıp düzeltmesi, PDF s. 24), §3.8 (enerji, PDF s. 27-29), §5.2.6 (LOC), §5.3.2.2-5 (sapma, PDF s. 67-71), §5.3.6, §8.2.1 (tıkanıklık, PDF s. 92-95)"
    date: "2026-12-01"
  - title: "PJM Manual 29: Billing, Rev. 32"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m29.pdf"
    section: "§2.2 (fatura kalemleri)"
    date: "2025-05-21"
  - title: "PJM Manual 11: Energy & Ancillary Services Market Operations, Rev. 138"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf"
    section: "§2.1.5 (RT sapmaları LPC fiyatıyla uzlaşır, PDF s. 21)"
    date: "2026-12-01"
  - title: "Monitoring Analytics, Q2 2026 State of the Market Report for PJM, Section 4"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec4.pdf"
    section: "Table 4-6 (PDF s. 13, aylık LOC kredileri), Table 4-13 (PDF s. 16, Ocak-Haziran 2026 ortalama oranlar), Table 4-14 (PDF s. 17, kim hangi oranı öder), s. 6 (following-dispatch kuralı)"
    date: "2026 Q2"
  - title: "Monitoring Analytics, Q3 2026 State of the Market Report for PJM, Section 4"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec4.pdf"
    section: "PDF s. 18 (Ocak-Eylül 2026 oranları)"
    date: "2026 Q3"
  - title: "Monitoring Analytics, Q3 2026 State of the Market Report for PJM, Section 1"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec1.pdf"
    section: "PDF s. 27 (dispatch ve pricing LMP farkı, Ocak-Eylül 2026)"
    date: "2026 Q3"
  - title: "MISO MS-OP-029 r61, BPM-005 r29 paketi"
    url: "https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip"
    section: "B.1.4, D.1, D.25 (DA_ASSET_EN, RT_ASSET_EN, RT_ASM_NXE, RT_ASM_EXE), PDF s. 185, 190, 193, 349-354"
    date: "2026-11-11"
  - title: "MISO BPM-002 Energy and Operating Reserve Markets, r27"
    url: "https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip"
    section: "§9.1.5.1 (RT_LMP_EN, zaman ağırlıklı ortalama)"
    date: "2026-09-30"
  - title: "SPP Integrated Marketplace Settlements Calculation Guide 3.1"
    url: "https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip"
    section: "§2.7.1 (RtEnergy5minAmt, PDF s. 295), s. 292 (sayaç profili)"
    date: "2026-09-17"
  - title: "NYISO Market Services Tariff, §4.5 (yürürlük 2025-10-31)"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "§4.5.2.1.1-2 (üretici ödemesi), §4.5.3.1 (müşteri ücreti)"
    date: "2025-10-31"
  - title: "ISO-NE Market Rule 1, Section III"
    url: "https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf"
    section: "III.3.2.1, (d), (g); III.3.2.1.1 (sayaç değeri)"
    date: "2026-11-01"
  - title: "ISO-NE Internal Market Monitor, Market Primer"
    url: "https://www.iso-ne.com/static-assets/documents/100023/imm-markets-primer.pdf"
    section: "PDF s. 35-36 (100 MWh ve 125 MWh örneği)"
  - title: "FERC Order 825, 81 FR 42882"
    url: "https://www.govinfo.gov/content/pkg/FR-2016-06-30/pdf/2016-15196.pdf"
    section: "Uzlaştırma ve dispatch aralığını eşitleme kuralı"
    date: "2016-06-30"
  - title: "ERCOT Nodal Protocols, Section 4: Day-Ahead Operations"
    url: "https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx"
    section: "§4.6.2.1-2, s. 4-96 ile 4-98 (saatlik day-ahead enerji)"
    date: "2026-12-01"
  - title: "ERCOT Nodal Protocols, Section 6: Adjustment Period and Real-Time Operations"
    url: "https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx"
    section: "§6.6.3.1, bölüm s. 6-167'den başlar (üretici); §6.6.3.2, s. 6-182 (yük). Sayfalar dosyanın içindekiler listesindendir"
    date: "2026-12-01"
  - title: "BPA EIM 101 Workshop (ikincil kaynak, CAISO tarifesi değil)"
    url: "https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20180913-september-13-2018-eim-101-workshop.pdf"
    section: "PDF s. 95-96 (FMM, RTD ve uninstructed katmanları)"
    date: "2018-09-13"
  - title: "PJM Data Miner API Guide, Version 15"
    url: "https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf"
    section: "da_hrl_lmps (s. 17), prelim_or_rates (s. 39), rt_fivemin_hrl_lmps, rt_hrl_lmps (s. 41-42), row_is_current"
    date: "2026-02-10"
  - title: "gridstatus istemci kaynak kodu (SPP alan adları, ikincil kaynak)"
    url: "https://github.com/gridstatus/gridstatus"
    section: "SPP LMP sorguları"
quiz:
  - q: "A plant sold 200 MW day-ahead at 40 $/MWh. It ran at a steady 190 MW for the whole hour, and the RT LMP was 70 $/MWh in all twelve intervals. Leaving out the deviation charge, what is its net energy revenue for the hour?"
    choices: ["$7,600", "$7,300", "$8,000", "$13,300"]
    answer: 1
    why: "The DA credit is 200 × 40 = $8,000. Balancing is (190 - 200) × 70 = -$700. Net $7,300. The plant sold 10 MWh at 40 that it never produced, and it buys them back at 70. $7,600 pays the 190 MWh at the DA price, which ignores real time. $13,300 pays the output at the RT price and forgets the DA position."
  - q: "A PJM LSE has an InSchedule load of 505 MWh and a loss factor φ = 0.01. It bought 480 MWh day-ahead at 45 $/MWh. The hour's average RT zone price is 55 $/MWh. What is its energy bill for the hour?"
    choices: ["$22,975.00", "$22,697.25", "$27,497.25"]
    answer: 1
    why: "RT load is 0.99 × 505 = 499.95 MWh. DA is 480 × 45 = $21,600. Balancing is 19.95 × 55 = $1,097.25. Total $22,697.25. $22,975.00 skips the φ de-ration. The LMP already carries a loss component, so that counts losses twice. $27,497.25 buys all the load in real time, as if there were no DA hedge."
  - q: "A non-dispatchable unit is measured against a 200 MW day-ahead schedule. Case A: it is 12 MW short for 8 intervals and on schedule for the other 4. Case B: it is 10 MW short in all 12 intervals. How many MWh enter the PJM deviation charge?"
    choices: ["A 8, B 0", "A 8, B 10", "A 0, B 10"]
    answer: 0
    why: "The 5% test runs interval by interval and the threshold itself does not count. In A, 12/200 = 6% passes, and the hourly total of 8 × 12 / 12 = 8 MWh also clears the 5 MWh gate. In B, 10/200 is exactly 5%, which fails, so every interval goes to zero. A, which was short by less in total, pays. B, which was short by more, does not. This is a cliff rule."
  - q: "A plant sold 100 MW. In the first 6 intervals it produced 100 MW and the RT LMP was 30 $/MWh. In the last 6 it produced 80 MW and the RT LMP was 90 $/MWh. What is its balancing amount in PJM?"
    choices: ["-$600", "-$900", "-$1,200"]
    answer: 1
    why: "Generators settle interval by interval: 6 × (-20) × 90 / 12 = -$900. -$600 multiplies hourly averages: (90 - 100) × 60. Because the plant fell short in the expensive intervals, the averaged calculation comes out $300 too small. The difference is the covariance of output and price. PJM load does not produce this gap, because load enters as hourly MWh spread flat across all the intervals."
  - q: "A plant sold 100 MW at 60 $/MWh, then tripped and produced nothing. The RT LMP was 200 $/MWh all hour. Excluding the deviation charge, what is its net revenue, and what are the physical and hedge parts of that amount?"
    choices: ["$0: no output means no payment", "$6,000: the DA payment is fixed", "-$14,000: physical $0, hedge -$14,000"]
    answer: 2
    why: "The DA credit is $6,000, balancing is (0 - 100) × 200 = -$20,000, net -$14,000. Split into parts, the physical piece is 0 × 200 = $0 and the hedge piece is 100 × (60 - 200) = -$14,000. A DA sale is a financial obligation that does not depend on physical output. The trip leaves an open position, and the open position closes at the RT price."
---

In the organized US electricity markets, every hour is priced twice. The day-ahead market (DA) locks in an hourly position a day early. The real-time market (RT) settles only the quantity that departs from that position. This arrangement is called two-settlement. PJM, MISO, SPP, NYISO and ISO-NE all use the same two lines: DA quantity times DA price, plus actual minus DA quantity times RT price. Both prices are LMPs (locational marginal prices, the marginal price at a bus). There is no separate imbalance price. A plant that sells 100 MW and produces 94.6 MWh is paid the DA price on 100 MWh and buys back the missing 5.4 MWh at the RT price. A generator's revenue, an LSE's bill (a load-serving entity, the supplier that delivers energy to end customers) and the result of a hedge are all built on this calculation. This lesson works it through twelve five-minute intervals, adds PJM's deviation charge, and shows where the ISOs (independent system operators, which run the grid and the market) differ.

## How it works

**The day-ahead position is a financial commitment.** Participants submit offers and bids, the ISO clears the market, and each hour gets a quantity and an LMP. Money flows on that quantity. A DA sale stands even if the plant does not run the next day.

**Real time prices only the difference.** The ISO-NE internal market monitor gives a short example. A buyer that clears 100 MWh at \$50 pays \$5,000. If it then takes 125 MWh, it pays for the extra 25 MWh at \$48, or \$1,200. The total is \$6,200. The first 100 MWh stay at \$50 whatever the RT price turns out to be.

**RT is a second market, not a separate balancing step.** The deviation settles at the price the ISO applies to everyone in that interval. Short and long positions see the same price, so a deviation can make money or lose it depending on its direction.

**The calculation is an identity that splits in two.** Add the two lines together and what remains is the RT value of the MWh actually produced, plus the DA position times the gap between the DA and RT prices. The first part is what the unit really earned. The second part is a pure financial hedge. A virtual trader with no physical asset carries only the second part.

**"Deviation" means two different things.** In the balancing line, the deviation is the gap between actual output and the DA position, and every ISO has it. In the uplift line, deviation is a different measure. PJM covers the losses of units it commits through make-whole payments. These payments are part of uplift and go by the name Balancing Operating Reserve (BOR). PJM collects part of this money from participants who deviate. For a generator, the measure is how far a unit that is not following dispatch strays from its reference MW. There is no separate penalty line; the deviating MWh enter the allocation of this pool.

**Hourly and five-minute quantities meet.** DA is hourly. FERC Order 825 (2016) required the ISOs under FERC jurisdiction to settle RT energy on the same interval they dispatch it. PJM wrote this rule into Manual 28 with Revisions 78 and 79, both effective 2018-04-01. That is why PJM spreads the DA quantity flat across the twelve intervals of the hour. A generator settles each interval at that interval's price. PJM load enters as an hourly MWh value, spread evenly across every interval, so in the end load pays the simple average price of the hour.

**Losses come out before load is priced.** The LMP has a loss component. Multiplying loss-inclusive load by that price would count losses twice. So PJM de-rates the InSchedule value (the load responsibility system) by a loss factor and settles on the de-rated MWh. Manual 28 §3.4 gives the reason in plain terms.

**The bill does not end here.** FTR credits (a financial transmission right, a financial claim written on a congestion spread) and loss credits come off the LSE's bill, and uplift is added. Those calculations are in the lessons "Where the surplus goes: congestion, losses and neutrality" and "Why uplift exists: make-whole and PJM operating reserves".

## Calculation

::: formul
$$\text{Net}_{g,h}=q^{DA}_{g,h}\,\lambda^{DA}_{g,h}+\sum_{i=1}^{12}\bigl(q^{RT}_{g,i}-q^{DA}_{g,h}\bigr)\,\lambda^{RT}_{g,i}\,\frac{1}{12}$$

$$\lambda=\pi^{E}+\pi^{C}+\pi^{L}$$

$$\text{Cost}_{L,h}=D^{DA}_{h}\,\lambda^{DA}_{z,h}+\sum_{i=1}^{12}\bigl(D^{RT}_{h}-D^{DA}_{h}\bigr)\,\lambda^{RT}_{z,i}\,\frac{1}{12},\qquad D^{RT}_{h}=(1-\phi_{EDC,h})\,Q^{InSchedule}_{h}$$

$$\text{Net}_{g,h}=\underbrace{\sum_{i=1}^{12}q^{RT}_{g,i}\,\lambda^{RT}_{g,i}\,\frac{1}{12}}_{\text{physical}}+\underbrace{q^{DA}_{g,h}\bigl(\lambda^{DA}_{g,h}-\bar\lambda^{RT}_{g,h}\bigr)}_{\text{hedge}},\qquad \bar\lambda^{RT}_{g,h}=\frac{1}{12}\sum_{i=1}^{12}\lambda^{RT}_{g,i}$$

$$\text{Balancing Spot Market Energy Charge}_i=\frac{(W^{RT}_i-W^{DA}_i)\,\pi^{E,RT}_i}{12}-\frac{(I^{RT}_i-I^{DA}_i)\,\pi^{E,RT}_i}{12}$$

$$\text{Dev}_i=\begin{cases}\lvert MW^{RT}_i-MW^{ref}_i\rvert&\text{off-dispatch and }\dfrac{\lvert MW^{RT}_i-MW^{ref}_i\rvert}{MW^{ref}_i}>5\%\\[4pt]0&\text{otherwise}\end{cases}$$

$$\text{Dev}_h=\frac{1}{12}\sum_{i=1}^{12}\text{Dev}_i,\qquad \text{Charge}_h=\begin{cases}\text{Dev}_h\,\rho&\text{Dev}_h\ge 5\text{ MWh}\\[4pt]0&\text{otherwise}\end{cases}$$

$$\rho=r^{RTO}_{dev}+r^{reg}_{dev}+r_{LOC}$$
:::

The first two lines give the generator and the third gives load. The fourth splits the same generator calculation into two parts. The fifth is PJM's official form: it writes the amount as a charge, subtracts injections from withdrawals, and repeats the same line for congestion and losses. The last three lines apply only to PJM, and they belong to uplift, not to the balancing calculation.

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $q^{DA}_{g,h}$ | Quantity the generator cleared day-ahead in hour $h$, spread flat across the twelve intervals | MWh, read as MW within an interval | PJM M28 §1A.1 |
| $q^{RT}_{g,i}$ | Average MW in interval $i$ (Revenue Data for Settlements) | MW | PJM M28 §1A.1 |
| $\lambda^{DA}_{g,h}$ | Hourly DA LMP at the generator's bus | \$/MWh | PJM M28 §3.8 |
| $\lambda^{RT}_{g,i}$ | Five-minute RT LMP at the generator's bus | \$/MWh | PJM M28 §3.8, §8.2.1 |
| $\frac{1}{12}$ | Hours per interval. Turns MW × \$/MWh into dollars | hours | PJM M28 §3.8 |
| $\pi^{E},\pi^{C},\pi^{L}$ | System energy, congestion and loss components | \$/MWh | PJM M28 §3.8, §8.2.1 |
| $D^{DA}_{h}$ | Cleared demand and decrement bids | MWh | PJM M28 §3.8 |
| $D^{RT}_{h}$ | RT load de-rated for losses | MWh | PJM M28 §3.4 |
| $\phi_{EDC,h}$ | Hourly loss factor of the electric distribution company: total transmission losses divided by total load including losses | dimensionless | PJM M28 §3.4 |
| $Q^{InSchedule}_{h}$ | Load responsibility from the InSchedule system, including losses | MWh | PJM M28 §3.4 |
| $\lambda_{z}$ | Load aggregate or zone LMP | \$/MWh | PJM M28 §3.8 |
| $W, I$ | Withdrawals and injections | MW | PJM M28 §3.8 |
| $MW^{ref}_i$ | Reference. Ramp-limited desired MW if the unit strays from dispatch by more than 10%, dispatch LMP desired MW if it strays by more than 20%. The DA schedule if the unit tripped, did not run or could not be dispatched in either market. Dispatch LMP desired MW if it was dispatchable day-ahead but Fixed Gen in real time | MW | PJM M28 §5.3.2.3 |
| $\text{Dev}_h$ | Assessed deviation for the hour | MWh | PJM M28 §5.3.2.3 |
| $r^{RTO}_{dev}, r^{reg}_{dev}$ | RTO and regional (East or West) deviation rates. Rate = the day's credits / the day's total deviations | \$/MWh | PJM M28 §5.3.2.2, Table 4-13 |
| $r_{LOC}$ | Lost opportunity cost rate | \$/MWh | Table 4-13, Table 4-14 |

The rules come from the text of PJM Manual 28 Rev. 105 (effective 2026-12-01). FERC approved PJM's following-dispatch screen for uplift eligibility on 2025-12-05. Implementation is expected in the first half of 2027, so the uplift rules in this section may change.

A note on the rates. The January-June 2026 averages were 1.288 for RTO deviation, 0.958 for East deviation, 0.034 for West deviation and 0.875 \$/MWh for LOC. The canceled resources rate stayed at 0.000. That makes $\rho=$ 3.121 in the East and 2.197 \$/MWh in the West. The same East basket was 0.817 \$/MWh in the first half of 2025, so it became 3.8 times as large. Over January-September 2026 the same three averages were 1.290, 0.971 and 0.831, or 3.092 in the East. These figures are averages of daily rates. January 2026 alone holds \$91.0 million of the \$144.5 million in first-half LOC credits (Table 4-6), so an ordinary day is most likely below the average. The rate is known only after the day is over, so a plant cannot know the charge in advance. One warning about the source: the monitor's table prints a daily maximum of 0.017 for the RTO deviation rate, below its own average. The figure equals the canceled resources maximum, so it looks like a copying error in that column; this lesson uses only the averages.

The markets write the same money on different lines and with different signs:

| ISO | Generator RT line | Sign of the generator line | Load RT line | Differences |
|---|---|---|---|---|
| PJM | Three separate lines for energy, congestion and losses | Charge positive | Hourly MWh, flat across five-minute prices | A generator may submit hourly or five-minute meter data. Hourly meters are shaped by telemetry; if the two values differ by more than 20% and more than 10 MWh, the hour is flat-profiled. ISO-NE has the same test |
| MISO | `RT_ASM_NXE` and `RT_ASM_EXE`, so not inside `RT_ASSET_EN` | Charge positive, supply negative | `RT_ASSET_EN_HR`: hourly volume × hourly RT LMP | `RT_LMP_EN` is the time-weighted average of the ex-post five-minute LMPs. In each Local Balancing Authority, one Residual Load owner absorbs unaccounted energy. Overgeneration goes to the Excessive Energy line |
| SPP | `#RtEnergy5minAmt` $=$ `RtLmp5minPrc` $\times[(\text{RtBillMtr}-\text{DaClrd})+(\text{RtToaBillMtr}-\text{DaToaClrd})-\sum_t\text{RtEnFin}]/12$ | Charge positive, payment negative | The same line, with a five-minute or profiled meter | A single LMP line. Bilateral schedules net inside the amount |
| NYISO | $\bigl(\min(AE_{iu},RTS_{iu})-DAS_{hu}\bigr)\times LBMP^{RT}_{iu}\times S_i/3600$ | Credit positive | A customer charge: $(AEW_{icz}-DAS_{hcz})\,LBMP^{RT}_{iz}\,S_i/3600$, RTD interval, by zone | At positive prices, payment is capped at the RT schedule plus Compensable Overgeneration. If the price is negative, or during a large event reserve pickup or a maximum generation pickup, $AE_{iu}$ is used. $S_i$ is the interval length in seconds, 300 for five minutes |
| ISO-NE | Location-specific Real-Time Locational Adjusted Net Interchange Deviation × each LMP component | Generation positive, load negative | Real-Time Load Obligation Deviation on the same line | The settlement interval is defined as five minutes. Energy, congestion and losses are three separate charges |
| ERCOT | `RTEIAMT` $=-[E\,\lambda^{meter}+RTSPP\,Q]$ | Charge positive, payment negative | `RTEIAMT` $=-[RTSPP\,Q-RTSPPEW\,L]$ | The day-ahead line is hourly, the interval is 15 minutes. $Q$ is purchases minus sales, day-ahead and trades, in MW divided by 4. $E$ and $L$ are metered generation and load in MWh. The meter price $\lambda^{meter}$ weights each SCED interval's LMP by $\max(0.001,\ \sum\max(0,BP))\times s$, base point in MW times seconds, so metered generation is not paid at `RTSPP`. Self-schedules, settlement-only generation and storage charging are left out. Worked in "Five minutes, fifteen minutes and WEIM settlement layers" |
| CAISO | Not covered here | | | The tariff could not be opened. The FMM, RTD and uninstructed layers of the Western EIM, as BPA documents show them, are in "Five minutes, fifteen minutes and WEIM settlement layers" |

## Example

::: ornek
The numbers are illustrative, not market data. Only $\rho$ is a real average (PJM, January-June 2026, East). All the arithmetic was run in Python. The table shows revenue; fuel cost is not included.

**Step 1, DA credit.** The plant sold 100 MW day-ahead at \$50.00. The price breaks down into energy 46, congestion 3 and losses 1. The credit is $100\times50=$ \$5,000.00.

**Step 2, twelve intervals.** The plant drops below its schedule while the price rises. The amount in each row is $(q^{RT}_i-100)\times\lambda_i/12$.

| Interval | $q^{RT}$, MW | Deviation, MW | Energy | Congestion | Losses | RT LMP | Amount, \$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 100 | 0 | 45 | 2 | 1 | 48 | 0.00 |
| 2 | 100 | 0 | 44 | 2 | 1 | 47 | 0.00 |
| 3 | 100 | 0 | 47 | 2 | 1 | 50 | 0.00 |
| 4 | 90 | -10 | 53 | 8 | 1 | 62 | -51.67 |
| 5 | 90 | -10 | 57 | 12 | 1 | 70 | -58.33 |
| 6 | 85 | -15 | 60 | 14 | 1 | 75 | -93.75 |
| 7 | 85 | -15 | 58 | 13 | 1 | 72 | -90.00 |
| 8 | 90 | -10 | 56 | 9 | 1 | 66 | -55.00 |
| 9 | 95 | -5 | 52 | 5 | 1 | 58 | -24.17 |
| 10 | 100 | 0 | 48 | 3 | 1 | 52 | 0.00 |
| 11 | 100 | 0 | 47 | 2 | 1 | 50 | 0.00 |
| 12 | 100 | 0 | 46 | 2 | 1 | 49 | 0.00 |
| **Average or total** | **94.583** | **-5.417** | | | | **58.25** | **-372.92** |

**Step 3, three components.** Apply the same formula to each component separately. Energy -\$307.50, congestion -\$60.00, losses -\$5.42. The total is again -\$372.92. Writing it in three parts does not change the total.

**Step 4, net.** $5{,}000.00-372.92=$ **\$4,627.08**. The plant earned \$48.92 per metered MWh on 94.583 MWh. The DA price was \$50.00.

**Step 5, check with the identity.** The physical part is $\sum q^{RT}_i\lambda_i/12=$ \$5,452.08, which is \$57.64 per MWh. The hedge part is $100\times(50-58.25)=$ -\$825.00. Total \$4,627.08, the same number. Physically the plant had a good hour, but the DA position it sold below the RT price cost it \$825.

**Step 6, each tariff's own sign.** The same money appears with two different signs:

| ISO | RT amount | How to read it |
|---|---:|---|
| MISO, SPP, PJM | +372.92 | Charge positive, the plant pays |
| NYISO, ISO-NE | -372.92 | Credit positive, a negative credit is a charge to the plant |

In MISO and SPP the DA amount also shows as -5,000.00, because supply is negative and a negative charge means a payment.

**Step 7, the LSE.** InSchedule load is 1,060 MWh, $\phi=0.02$.

1. RT load: $0.98\times1{,}060=$ 1,038.80 MWh. The de-ration removed 21.20 MWh.
2. DA: 1,000 MWh at a zone price of \$52.00, for \$52,000.00.
3. Balancing: the zone RT price is \$2 above the RT LMP above in every interval, an average of \$60.25. Because $(1{,}038.80-1{,}000)$ MW is constant, the total is $38.80\times60.25=$ \$2,337.70.
4. Total **\$54,337.70**, or \$52.31 per MWh. The RT average was \$60.25. 96.26% of the load was hedged day-ahead.
5. Check: buying all the load in real time would have cost \$62,587.70. The hedge gain is $1{,}000\times(60.25-52)=$ \$8,250.00. The result is again \$54,337.70.

Skipping the loss de-ration would have made balancing \$3,615.00, or \$1,277.30 too much.

**Step 8, generator and load in the same hour.** The generator's bus clears DA at 40 and the load's bus at 60. The generator sold 100 MW. The load bought 300 MW. Within the hour the two buses price separately: the generator's bus averages \$49.17 and the load's bus \$74.00. The generator's output drops from 100 MW to as low as 90 MW, and the load's meter averages 308.667 MW.

| Party | DA, \$ | Balancing, \$ | Net, \$ |
|---|---:|---:|---:|
| Generator, credit | 4,000.00 | -306.42 | 3,693.58 |
| Load, charge | 18,000.00 | 641.33 | 18,641.33 |

The load's balancing is $(308.6667-300)\times74=$ \$641.33. The warning below explains why this is the right number.

**Step 9, a full deviation calculation (PJM).** A separate example. The plant cannot be dispatched, so its reference is the DA schedule. It sold 100 MW at \$60.27, a DA credit of \$6,027.00. The RT LMP is the same all hour. $\rho=1.288+0.958+0.875=$ 3.121 \$/MWh.

Base case: it produced 70 MW and the RT LMP was \$68.31. The deviation is -30 MWh. $30/100=30\%$ and 30 MWh, so both tests are passed. Balancing is $-30\times68.31=$ -\$2,049.30. The deviation charge is $30\times3.121=$ -\$93.63. Net **\$3,884.07**.

| Case | RT LMP | Balancing, \$ | Assessed MWh | Deviation charge, \$ | Net, \$ | Had it sold actual output DA, \$ | Difference, \$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| 70 MW, RT high | 68.31 | -2,049.30 | 30 | -93.63 | 3,884.07 | 4,218.90 | -334.83 |
| 70 MW, RT low | 50.23 | -1,506.90 | 30 | -93.63 | 4,426.47 | 4,218.90 | +207.57 |
| 130 MW, RT high | 68.31 | +2,049.30 | 30 | -93.63 | 7,982.67 | 7,835.10 | +147.57 |
| 130 MW, RT low | 50.23 | +1,506.90 | 30 | -93.63 | 7,440.27 | 7,835.10 | -394.83 |
| 97 MW, RT high | 68.31 | -204.93 | 0 | 0.00 | 5,822.07 | 5,846.19 | -24.12 |

The last column matters. When the price moved against the direction of the deviation, the plant beat the DA price even after paying the deviation charge. The short plant sold at \$60.27 and bought back at \$50.23. The RT price carries no penalty margin. The only extra cost of deviating is $\rho$, which here is 4.57% of the RT price. On a quiet day it can be zero. In the West the same 30 MWh would pay \$65.91, and at the first-half 2025 East average, \$24.51.

**Step 10, the thresholds are cliffs.** A non-dispatchable unit with a 100 MW DA schedule.

| Shape of the hour | Hourly deviation, MWh | Assessed, MWh | Charge, \$ |
|---|---:|---:|---:|
| Steady 5 MW short | 0.000 (does not exceed 5%) | 0.000 | 0.00 |
| Steady 6 MW short | 6.000 | 6.000 | 18.73 |
| 10 MW short for 5 intervals | 4.167 | 0.000 | 0.00 |
| 10 MW short for 6 intervals | 5.000 | 5.000 | 15.61 |
| 30 MW short all hour | 30.000 | 30.000 | 93.63 |

One more MW of error opens a charge base of six MWh. One more interval of error opens a base of five MWh. Once the test is passed, the whole deviation counts, not just the part above the threshold.

Go back to the plant in Step 2 and assume it cannot be dispatched either. The 5 MW in the ninth interval does not exceed 5%, so it goes to zero. The remaining 60 MW in total makes 5.000 MWh for the hour, which just clears the gate. The charge is \$15.61. Using the hourly average deviation of 5.417 MWh would have given \$16.91.
:::

::: dikkat
**Do not settle a generator on hourly averages.** In Step 2, average deviation times average price gives $-5.417\times58.25=$ -\$315.52. The correct amount is -\$372.92. The -\$57.40 gap is the covariance of output and price. Because the plant fell short in the expensive intervals, the five-minute calculation takes more.

**Do not settle PJM load on five-minute MW.** In Step 8, multiplying twelve different load values by twelve prices gives \$697.92, which is \$56.58 too much. The PJM rule is explicit: load's value in each interval equals the hourly MWh value. The load-weighted price of 74.18 is arithmetically correct, but it is not what PJM load pays; that price is the simple average, 74.00. MISO load also settles on the hourly price. SPP and NYISO load settle by interval. In ISO-NE, a Load Asset with five-minute meters settles on its five-minute values. In PJM and MISO the hourly RT price is a reference for generators but the price load actually pays.

**Deviating from DA is not deviating from dispatch.** If PJM dispatches a plant 30 MW down, the plant still pays balancing, because it moved away from its DA position. But it followed instructions, so no deviation charge arises. A resource that PJM backs down for a transmission constraint or another reliability reason can also receive a lost opportunity cost credit (M28 §5.2.6). A dispatchable unit faces an extra gate first: it counts as not following dispatch only if it strays by more than 10%. Such a unit missing 6 MW on a 100 MW schedule is not assessed at all. The 5% test above mostly hits units measured against their schedule.

**Load deviations cost money too.** The 38.80 MWh in Step 7 enters the same pool as a withdrawal deviation. This calculation runs separately for each zone, hub and interface, and long and short positions in the same zone net out. The formula has none of the generator's 5% and 5 MWh thresholds. Table 4-14 applies the same rates to load and generation: RTO deviation, regional deviation, LOC and canceled resources. At the East average the charge is \$121.09. The Dispatch Differential LOC rate (average 0.002 \$/MWh) is outside the basket, because PJM allocates it to real-time load plus exports, not to deviations (M28 §5.3.6).

**Which run sets the RT LMP?** In PJM, RT SCED (five-minute dispatch) sets the output targets and LPC (Locational Price Calculator) calculates the price. Deviations settle at the LPC price. The PJM monitor's load-weighted averages for January to September 2026 are \$74.98 for the pricing LMP and \$66.07 for the dispatch LMP, a gap of \$8.90 in the monitor's own rounding. In MISO, settlement uses the Real-Time Ex-Post LMP; the ex-ante file is a different number.
:::

## Lab

Compare the "Underproduction, expensive RT" and "Underproduction, cheap RT" presets, use "Small deviation, within the band" to see the deviation charge go to zero, then follow Step 2's -372.92 interval by interval in the "12 intervals, price spike" preset.

{{lab:iki-uzlastirma}}

## Where to find it in the data

::: veri
Prices are public in every ISO. A participant's settlement amounts are private. To do the calculation above from outside, take the price from the public data and put in the quantity from your own position.

| System | Report or feed | Fields |
|---|---|---|
| PJM Data Miner 2 (API key required) | `da_hrl_lmps`, `rt_fivemin_hrl_lmps`, `rt_hrl_lmps` | `total_lmp_da`, `system_energy_price_da`, `congestion_price_da`, `marginal_loss_price_da`, and `_rt` for RT |
| PJM Market Settlements Reporting System (MSRS, private to each participant) | Billing line items (M29 §2) | "Spot Market Energy (Day-ahead) charges", "Spot Market Energy (Balancing) charges", "Transmission Congestion (Day-ahead)" and "(Balancing)", "Transmission Losses (Day-ahead)" and "(Balancing)", "Operating Reserve (Balancing) charges" |
| PJM market monitor | State of the Market, Table 4-13 and 4-14 | Average of the daily rates, \$/MWh |
| PJM Data Miner 2 | `prelim_or_rates` | Preliminary daily rates: `rto_bal_op_res_dev_rate`, `east_bal_op_res_dev_rate`, `west_bal_op_res_dev_rate`. The feed has no LOC rate |
| MISO Market Reports | `YYYYMMDD_da_expost_lmp.csv`, `YYYYMMDD_rt_lmp_final.csv` (some days later: on 2026-12-28 the newest was 2026-12-22), weekly `YYYYMMDD_5MIN_LMP.zip` for five-minute ex-post | `Node`, `Type`, `Value`, `HE 1` through `HE 24`. `Value` is one of `LMP`, `MCC`, `MLC` |
| MISO settlement statement (private to each participant) | Charge type | `DA_ASSET_EN`, `RT_ASSET_EN`, `RT_ASM_NXE`, `RT_ASM_EXE` |
| SPP portal | `DA-LMP-SL`, `RTBM-LMP-SL` | `LMP`, `MLC`, `MCC`, `MEC`. Names from client code; the portal did not answer |
| ISO-NE | `WW_DALMP_ISO_YYYYMMDD.csv`, `lmp_rt_final_YYYYMMDD.csv`, `lmp_5min_YYYYMMDD_00-04.csv` | `Locational Marginal Price`, `Energy Component`, `Congestion Component`, `Marginal Loss Component` |

The PJM field names come from PJM's API Guide, the SPP names from the `gridstatus` client. The PJM API returns 403 to a call without a key, so no live rows were opened. PJM LMP rows are versioned; if you do not filter on `row_is_current=true`, you will double count. ERCOT and CAISO price fields are in the lesson "The three components of LMP". CAISO's settlement lines are not covered here.
:::
