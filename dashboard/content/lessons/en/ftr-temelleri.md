---
id: ftr-temelleri
track: ftr
title: "FTRs: contracts on congestion price differences"
minutes: 25
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: [ftr-getirisi]
source_metadata_lang: tr
sources:
  - title: "PJM Manual 6: Financial Transmission Rights, Rev. 35"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf"
    section: "§1.1 (teslim yok), §1.2.2 (option), §6.1 (zaman blokları, kayıp), §8.3 (Target Allocation), §8.4, §8.5"
    date: "2026-09-24"
  - title: "PJM Manual 28: Operating Agreement Accounting, Rev. 105"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf"
    section: "§8.4.1 ile §8.4.6, s. 96-100 (hedef, ödeme oranı, day-ahead ve balancing ayrımı)"
    date: "2026-12-01"
  - title: "PJM Manual 11: Energy & Ancillary Services Market Operations, Rev. 138"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf"
    section: "§2 (LMP'nin üç bileşeni: System Energy Price, Congestion Price, Loss Price)"
    date: "2026-12-01"
  - title: "PJM 2026/27 Annual FTR Auction, Round 4 sonuçları"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/ftr/annual-ftr-auction/2026-2027/2026-2027-annual-auction-round-4-results.xlsx"
    section: "Annual 2026-27 Results RD 4, Obligation Nodal Prices RD 4, Option Path Prices RD 4; Round 1-3 dosyaları aynı klasörde"
    date: "2026-12-28"
  - title: "PJM Market Operations Report, komite sunumu"
    url: "https://www.pjm.com/-/media/DotCom/committees-groups/committees/mc/2026/20261028/20261028-item-05a---1-pjm-market-operations-report---presentation.pdf"
    section: "Slayt 48 (Eylül 2026 ödeme oranı)"
    date: "2026-10-28"
  - title: "Monitoring Analytics, PJM State of the Market, Q2 2026, Section 13"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf"
    section: "s. 960-961 (müzayede geliri, FTR kârı, sahiplik), s. 961 ve 1015 (hedef ve tıkanıklık ayrımı), Tablo 13-47 ve 13-48 (gelir ve fonlama), aylık müzayede ortalama fiyatı"
    date: "2026"
  - title: "Monitoring Analytics, PJM State of the Market, Q3 2026, Section 13"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec13.pdf"
    section: "Tablo 13-47 ve 13-48 (2025/26 müzayede geliri, Eylül 2026 fonlaması)"
    date: "2026"
  - title: "Monitoring Analytics, 2025 State of the Market Report for PJM, Section 13"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec13.pdf"
    section: "s. 2 (FTR'ın tasarım amacı)"
  - title: "Monitoring Analytics, 2025 State of the Market Report for PJM, Section 11"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec11.pdf"
    section: "s. 1-2 (yük ağırlıklı referans bara)"
  - title: "MISO BPM-004 FTR and ARR, r29"
    url: "https://cdn.misoenergy.org/BPM-004%20FTR%20and%20ARR49548.zip"
    section: "§4.3(e) (real-time koruması yok), §4.10.7 (fiyat), §4.10.8.1 (dönem ve tatiller)"
    date: "2026-07-31"
  - title: "MISO BPM-005 Market Settlements, MS-OP-029 r61"
    url: "https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip"
    section: "C.1, s. 140 (yalnız obligation), C.7 ve C.8, s. 168-170 (FTR_FFG, FTR_GUL)"
    date: "2026-11-11"
  - title: "ISO-NE Market Rule 1"
    url: "https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf"
    section: "III.5.2.4 ile III.5.2.6, III.7.3.4, III.7.3.12"
    date: "2026-11-01"
  - title: "ISO-NE Internal Market Monitor, 2025 Annual Markets Report"
    url: "https://www.iso-ne.com/static-assets/documents/100035/2025-annual-markets-report.pdf"
    section: "§9.2.2, s. 193-194 (FTR fonlaması)"
    date: "2026"
  - title: "NYISO OATT"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOOATT.pdf"
    section: "19.8.4, 19.8.5 (TCC süreleri, 2026-03-16), 20.2.1, 20.2.3 (Formula N-4), 20.2.4.1, 20.2.5 (2018-09-19)"
    date: "2026-03-16"
  - title: "NYISO Market Services Tariff (MST)"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "2.18 (Reference Bus: Marcy), 17.1.1 (LBMP bileşenleri ve işaret)"
    date: "2026-09-16"
  - title: "Potomac Economics, 2025 State of the Market Report for ERCOT"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf"
    section: "s. 59-60 (CRR ödemesi, obligation ve option), s. 65 (CRR süresi, NPRR 1288), s. 67-69 (fonlama)"
    date: "2026-06"
  - title: "Potomac Economics, 2025 State of the Market Report for MISO"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf"
    section: "s. 53 (FTR fonlaması)"
    date: "2026-07"
  - title: "Potomac Economics, NYISO 2025 State of the Market Report"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf"
    section: "s. 70, s. 162 (tıkanıklık geliri fazlası ve açığı)"
    date: "2026-05-19"
  - title: "SPP Market Monitoring Unit, 2025 Annual State of the Market Report"
    url: "https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf"
    section: "s. 153, s. 181-183 (TCR fonlaması)"
  - title: "SPP Integrated Marketplace Protocols, Rev. 121"
    url: "https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip"
    section: "§5, s. 257-260 (TCR tanımı, dönemler, müzayede takvimi)"
    date: "2026-11-03"
  - title: "SPP Integrated Marketplace Settlements Calculation Guide, 3.1"
    url: "https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip"
    section: "§2.6.14 ile §2.6.18, s. 155-172 (TCR ödemesi, günlük uplift, geri ödeme)"
    date: "2026-09-18"
  - title: "Hogan, Financial Transmission Right Formulations"
    url: "https://belfercenter.org/sites/default/files/pantheon_files/files/publication/Financial%20Transmission%20Right%20Forumulations.pdf"
    section: "s. 28 (hub ayrıştırması), s. 30 (piyasa dengesi biçimi)"
    date: "2002-03-31"
  - title: "MISO day-ahead ex-post LMP dosyası, 2026-10-30"
    url: "https://docs.misoenergy.org/marketreports/20261030_da_expost_lmp.csv"
    section: "INDIANA.HUB ve EAI.WSTMMP.ARR, HE 18"
    date: "2026-10-30"
  - title: "ISO-NE day-ahead LMP dosyası, 2026-10-30"
    url: "https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261030.csv"
    section: ".H.INTERNAL_HUB ve UN.ALTRESCO13.8ALTR, HE08 ile HE23"
    date: "2026-10-30"
  - title: "PJM Data Miner API Guide"
    url: "https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf"
    section: "s. 17 (congestion_price_da ve öteki LMP alanları)"
    date: "2026"
  - title: "NYISO LBMP eğitim sunumu, dosya tarihi 2026-10-06"
    url: "https://www.nyiso.com/documents/20142/3037451/3-LMBP.pdf/f7682e03-e921-eaab-09bf-690524b5ade6"
    section: "s. 8 ve 32: LBMP = Energy + Loss - Congestion. 2026-12-28'de ayrı bir oturumda okundu"
    date: "2026-10-06"
  - title: "EIA: NYISO saatlik day-ahead bölge fiyatları, 2025"
    url: "https://www.eia.gov/electricity/wholesalemarkets/csv/nyiso_lmp_da_hr_zones_2025.csv"
    section: "Congestion işaretinin sınaması, 11 bölge, 2024 dosyasıyla birlikte 2024-01-01 ile 2025-06-24 arası. Gerçek zaman: nyiso_lmp_rt_5min_zones_2025Q1 ve 2025Q2"
    date: "2025-06-24"
  - title: "ERCOT, Public API tanım dosyası (ercot/api-specs)"
    url: "https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json"
    section: "NP4-190-CD, NP4-183-CD, NP4-191-CD"
    date: "2026-12-28"
quiz:
  - q: "In PJM you buy a 30 MW on-peak obligation for December 2026. The price is 3.00 dollars/MWh, the realized average congestion spread is 5.00 dollars/MWh, and the payout ratio is 1. What is the profit?"
    choices:
      - "21,120 dollars"
      - "22,080 dollars"
      - "44,640 dollars"
      - "52,800 dollars"
    answer: 0
    why: "December has 23 weekdays, but Christmas falls on a Friday and is a NERC holiday. That leaves 22 × 16 = 352 on-peak hours. Profit is 30 × 352 × (5 − 3) = 21,120 dollars. 22,080 forgets the holiday and counts 368 hours. 44,640 uses all 744 hours of the month. 52,800 is the target allocation itself, before the 31,680 dollar purchase cost is subtracted."
  - q: "In one day-ahead hour, the source has LMP 50, MCC 3 and MLC 1. The sink has MCC 20 and MLC -1, with the same energy component. What does a 1 MW MISO FTR pay for this hour?"
    choices:
      - "15 dollars, the LMP difference"
      - "17 dollars, the MCC difference"
      - "20 dollars, the sink's MCC"
      - "-2 dollars, the MLC difference"
    answer: 1
    why: "Energy is 50 − 3 − 1 = 46, so the sink LMP is 46 + 20 − 1 = 65. The LMP difference is 15, made up of 17 of congestion and -2 of losses. The FTR pays only the congestion difference: 17 dollars. A buyer consuming at the sink pays 15 dollars more, but the FTR pays 17, so the hedge overshoots by 2 dollars. The loss difference stays outside the FTR."
  - q: "A 10 MW path is open for 100 hours. The spread is +10 dollars/MWh in 60 hours and -5 in 40 hours, an average of +4. How much target allocation does an option on the same path produce?"
    choices:
      - "4,000 dollars, because the average is positive"
      - "6,000 dollars, because negative hours are skipped"
      - "2,000 dollars, because negative hours are subtracted twice"
    answer: 1
    why: "An option takes max(spread, 0) hour by hour: 10 × 60 × 10 = 6,000 dollars. An obligation pays the negative hours: 6,000 − 10 × 40 × 5 = 4,000 dollars. If you work from the average, the two come out the same. The option's value is exactly the 2,000 dollars that averaging wipes out, which is why an option is not priced from a single average spread."
  - q: "A PJM holder owns a single FTR. Its positive hours produce +10,000 dollars of target allocation in total, and its negative hours -2,000 dollars. In every positive hour ρ = 0.90. What is the total hourly credit, in dollars, before any month-end or year-end top-up?"
    choices:
      - "7,200 dollars"
      - "7,000 dollars"
      - "8,000 dollars"
      - "9,000 dollars"
    answer: 1
    why: "ρ applies to the positive target: 0.90 × 10,000 = 9,000. A negative target is always paid in full: -2,000. The total is 7,000 dollars. 7,200 applies ρ to the net 8,000 dollars, which assumes the negative hours get the discount too. Underfunding does not treat positive and negative hours symmetrically."
  - q: "You buy an A→B obligation: 10 MW, 100 hours, auction price -2.00 dollars/MWh. The realized spread is -3.00 dollars/MWh. What is the result?"
    choices:
      - "+1,000 dollars, because the price was negative"
      - "-1,000 dollars"
      - "-3,000 dollars"
      - "0 dollars, because the loss is capped at the auction price"
    answer: 1
    why: "A negative price means the RTO pays you in the auction: you receive 10 × 100 × 2 = 2,000 dollars. With a spread of -3, the target allocation is -3,000 dollars, and it is paid in full. Net -1,000 dollars. -3,000 forgets the amount you received. An obligation does not stop at zero, so the loss is not capped at the auction price."
---

An FTR (financial transmission right) is a financial contract written on the day-ahead congestion difference between two points. The holder picks a point where the path starts (the source) and a point where it ends (the sink), and buys the right for a set number of MW and hours in an auction. If the sink's congestion component comes out higher than the source's, the RTO pays the holder the difference. No electricity is delivered: under PJM Manual 6 §1.1 the holder "is not required to deliver energy". The product exists because of nodal pricing. When every bus has its own price, anyone who generates at one bus and sells at another carries locational risk. PJM built FTRs into its design to offset the congestion that load pays. Today the market is far bigger than that purpose: PJM's 2026/27 annual auction booked \$3,755.8 million of net revenue, about twice the \$1,895.3 million of the year before. FTR profits in 2025/26 were \$2.2 billion, the highest since at least 2010/11, and accounts that the market monitor classifies as financial held 89.2% of FTRs. The same product goes by different names: TCC in NYISO, CRR in ERCOT and CAISO, TCR in SPP. This lesson teaches how the payment is calculated. Which rights can be sold is covered in the lesson "Simultaneous feasibility, FTR auctions and revenue adequacy", and who bears a shortfall in "ARRs and underfunding: who bears the shortfall?".

## How it works

**Where the money comes from.** Load pays at the expensive bus, and generators are paid at the cheap bus. The difference left with the RTO is congestion revenue. FTR payments are funded from this day-ahead revenue. An FTR does not create new money. It hands back money the RTO is already holding.

**What the contract defines.** Four things: the path (source and sink), the size (MW), the term (month, season or year) and the time block (on-peak, for example). The ends of a path can be buses, hubs or load zones.

**Obligation and option.** An obligation cuts both ways. If the spread is positive you receive it, and if it is negative you pay it. An option pays only in positive hours and is zero in negative ones. In PJM an option never clears below the obligation price for the same path. PJM sells options only on some paths, and not at all in long-term auctions. MISO and SPP offer only obligations.

**What it is written on.** Not the LMP difference, but the difference in the congestion component. That has three consequences. The energy component drops out, because it is the same at every bus. The loss difference stays outside: Manual 6 §6.1 says "FTRs do not hedge the FTR owner against payment for losses". The real-time difference stays outside too, because the right settles only on the day-ahead price.

**The reference does not matter.** The congestion component of a single bus depends on the reference. The difference between two buses does not. That is why writing the FTR on the difference makes it robust. NYISO uses a fixed reference (the Marcy 345 kV substation) and PJM a load-weighted one, and neither choice changes what the contract pays.

**How the price forms.** The RTO sells the rights in an auction. Each bus gets an auction price, and a path's price is sink minus source. In PJM's 2026/27 Round 4 file, all 134,067 obligation rows satisfy this identity to the cent. The price of A→B is the negative of the price of B→A, so a price can be negative. Whoever buys a negatively priced path holds a counterflow position: the RTO pays them in the auction, and they then pay the RTO for as long as the spread stays negative. Auction revenue goes to ARR (auction revenue right) holders.

**The hedge.** Picture a buyer whose generator is at A and whose load is at C. The buyer pays the C price, and the generator is paid the A price. The congestion between them sits with the buyer. If the buyer holds an A→C FTR, it gets that amount back from the FTR whatever the spread turns out to be. It has turned its risk into the auction price. Financial entities buy the same product not to hedge but to earn the gap between the auction price and the realized spread.

**Target and actual payment are separate.** The amount an FTR calculates is called its target allocation. If the network the auction assumed turns out stronger than the day-ahead network, positive targets may not be paid in full. The share that is paid is the payout ratio. PJM closed 2025/26 at 100%, but the September 2026 monthly ratio was 88%. When you work out the profit for a term, you account for this ratio.

## Calculation

::: formul
$$LMP_n=\lambda+C_n+L_n,\qquad C_n=-\sum_{l}\mu_l\,H_{l,n}$$

$$LMP_d-LMP_r=(C_d-C_r)+(L_d-L_r),\qquad C_d-C_r=\sum_{l}\mu_l\,(H_{l,r}-H_{l,d})$$

$$TA_h=q\,(C^{DA}_{d,h}-C^{DA}_{r,h})\quad\text{(obligation)},\qquad TA_h=q\,\max(C^{DA}_{d,h}-C^{DA}_{r,h},\,0)\quad\text{(option)}$$

$$\text{Credit}_h=\begin{cases}\rho_h\,TA_h & TA_h>0\\ TA_h & TA_h\le 0\end{cases},\qquad \Pi=\sum_{h\in T}\text{Credit}_h-q\,P,\qquad p=\frac{P}{H}$$

$$A_h=CR^{DA}_h+JOA^{DA}_h-\sum_{k:\,TA_{k,h}<0}TA_{k,h},\qquad \rho_h=\min\left(1,\ \frac{\max(A_h,0)}{\sum_{k:\,TA_{k,h}>0}TA_{k,h}}\right)$$

$$TA_h=q\sum_i s_i\,(C^{DA}_{i,h}-C^{DA}_{r,h})\quad\text{(aggregate sink)}$$
:::

The first line is the lossless DC form of LMP. The second takes the difference: $\lambda$ drops out and the loss difference remains. The equality on the right substitutes the definition of $C_n$. The path's loading on line $l$ is $H_{l,r}-H_{l,d}$, so the congestion difference is the sum of "the path's share of the line times the line's shadow price". If no line binds, the difference is zero. The third line is the contract. The fourth turns the target into money. The fifth is PJM's hourly payout ratio. Targets build up hour by hour, while the auction cost $q\,P$ is a single number for the whole term.

$\rho_h$ applies only to positive targets. Under M28 §8.4.3 a net negative target is always paid in full, so the shortcut $\sum\rho_h TA_h$ gives the wrong answer whenever there are negative hours.

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $LMP_n$ | Price at bus $n$ | \$/MWh | PJM M11 |
| $\lambda$ | Energy component, the same at every bus | \$/MWh | PJM M11, System Energy Price |
| $C_n$ | Congestion component. Congestion Price in PJM, congestion component (MCC) in MISO and ISO-NE | \$/MWh | PJM M11; MS-OP-029 |
| $L_n$ | Marginal loss component | \$/MWh | PJM M11 |
| $\mu_l$ | Shadow price of line $l$, $\mu_l\ge 0$. The hourly cost effect of relaxing the limit by 1 MW | \$/MWh | Hogan 2002 p. 30; the DC reduction is this lesson's |
| $H_{l,n}$ | PTDF (power transfer distribution factor): flow on line $l$ from 1 MW injected at $n$ and withdrawn at the reference | MW/MW | Same |
| $d$, $r$ | Sink (delivery in PJM) and source (receipt in PJM) | | M06 §8.3 |
| $TA_h$ | Target allocation for hour $h$. Positive means the holder receives, negative means it pays | \$ | M06 §8.3: "Target Allocation = FTR*(DALMPDelivery − DALMPReceipt)" |
| $q$ | FTR size | MW | M06 §8.3 |
| $C^{DA}_{d,h}$, $C^{DA}_{r,h}$ | Day-ahead congestion price. The DALMP term in M06 is not the full LMP; it means "The Day-ahead Congestion LMP" | \$/MWh | M06 §8.3 |
| $T$, $H$ | The set of hours in the term and their number | hours | M06 §6.1 |
| $P$ | Auction price of the path, for the term | \$/MW | M06 §6; BPM-004 §4.10.7 |
| $p$ | The same price per MWh | \$/MWh | Definition |
| $\rho_h$ | Payout ratio, 1 when fully funded | dimensionless | M28 §8.4.3 |
| $\Pi$ | Profit for the term | \$ | Definition |
| $CR^{DA}_h$ | Day-ahead implicit and explicit congestion charges | \$ | M28 §8.4.2 |
| $JOA^{DA}_h$ | Only the day-ahead part of the market-to-market value with MISO and NYISO under the joint operating agreements. The real-time part goes to balancing congestion | \$ | M28 §8.4.2, §8.4.5 |
| $TA_{k,h}$ | Holder $k$'s net hourly target | \$ | M28 §8.4.1 |
| $s_i$ | Bus $i$'s share of load at annual peak within the aggregate sink, summing to 1 | dimensionless | M06 §8.3 |

The markets write similar contracts, but they differ in what the payment is based on and in the products they offer.

| Market | Name | Pays on | Forms | Source |
|---|---|---|---|---|
| PJM | FTR | Day-ahead congestion price difference | Obligation and option. Options on some paths only, none in long-term auctions | M06 §1.2.2, §6.1, §8.3 |
| MISO | FTR | Day-ahead MCC difference | "Only obligation type FTRs are currently available" | MS-OP-029 C.1 |
| ISO-NE | FTR | Day-ahead Congestion Component difference | Options depend in the rule text on "When the ISO has the necessary software and hardware" | MR1 III.5.2.4, III.7.3.12 |
| NYISO | TCC | $(CCPOW-CCPOI)\times TCCMW$, Formula N-4. POW is the point of withdrawal, POI the point of injection | Obligation: the ISO "shall charge or pay" | OATT 20.2.3 |
| ERCOT | CRR | The day-ahead price difference between sink and source, as the market monitor describes it | Obligation and option | Potomac ERCOT 2025 pp. 59-60. Protocols §7 did not open |
| SPP | TCR | Day-ahead MCC difference | Obligation. Only the DC part of a path over a West DC Tie is an option | Protocols §5; Settlements Guide §2.6.14 |
| CAISO | CRR | Not read; the tariff site did not open | Not read | None |

The term and the shortfall rule also differ. The details of the shortfall are in the lesson "ARRs and underfunding: who bears the shortfall?".

| Market | Term and block | Who bears the shortfall | Latest result |
|---|---|---|---|
| PJM | On-peak HE08-HE23 weekdays, Weekend on-peak the same hours on weekends and holidays, Daily off-peak HE24-HE07 every day, 24-hour. The old off-peak product, per M06 §6.1, "will expire by June 2026" | FTR holders, pro rata. Whatever is left at year end becomes uplift | 2025/26 100%, September 2026 88% |
| MISO | Peak HE07-HE22 EST, no daylight saving. Four seasons in the annual auction | FTR holders, in proportion to their term targets | 2025 fully funded |
| ISO-NE | On-peak HE08-HE23 weekdays, holidays excluded. Off-peak is the rest | FTR holders, pro rata. Real-time revenue also enters the pool, and unpaid amounts wait until year end with interest | 2025 fully funded, \$8 million surplus |
| NYISO | Six months and one year in every Centralized TCC Auction, up to five years at the ISO's discretion. One or more months in the monthly Reconfiguration Auctions. On-peak, when sold separately, is 7 a.m. to 11 p.m. Monday to Friday | Rights holders are paid in full; transmission owners bear the shortfall | 2025: \$31 million net surplus to transmission owners (\$62 million surplus, \$31 million shortfall) |
| ERCOT | Each CRR is valid for one month. Long-term auctions up to 36 months out. NPRR 1288 (November 2025) ended multi-month block purchases | First CRRs that sink at generator points on the affected facility, then positive CRRs. The fund is capped at \$10 million | 2025: about \$293 million surplus, last short payment November 2020. Funding about 99% after derations |
| SPP | On-peak and off-peak. Monthly for June to September, then fall, winter and spring in the annual auction; July to May in the monthly auctions | TCR holders, daily, in proportion to the absolute value of their hourly TCR amounts. Monthly and then annual excess pays them back | 2025: TCR funding 85%, target 90-100%, shortfall \$358 million |

::: dikkat
**NYISO's sign.** The tariff adds the congestion component to the price like every other ISO (MST §17.1.1), so Formula N-4 is the usual sink minus source. The published price files are a different matter. They carry the opposite sign: NYISO's LBMP training deck writes LBMP = Energy + Loss - Congestion (pp. 8, 32). EIA's copy of the day-ahead zone prices, the ones a TCC settles on, confirms it. Congestion differed between zones by at least 5 cents in 9,312 hours from January 2024 to June 2025, and in all of them only the reversed sign gave every zone the same energy price. Example: if the posted sink is -10 and the source -2, the raw difference is -8 and the economic difference is +8. In a new file, confirm the sign against the LBMP column first.
:::

## Example

::: ornek
**Part 1, from network to FTR. Illustrative numbers.** A triangle of three lines with equal reactance. Load of 900 MW at C. G1 at A offers \$20/MWh and G2 at B offers \$40/MWh, each 1,000 MW. The A→C limit is 500 MW.

**Step 1, PTDFs.** Reference at C.

| Line | 1 MW at A | 1 MW at B | C |
|---|---:|---:|---:|
| A→B | 0.3333 | -0.3333 | 0 |
| A→C | 0.6667 | 0.3333 | 0 |
| B→C | 0.3333 | 0.6667 | 0 |

**Step 2, dispatch and prices.** Without the limit, G1 supplies 900 MW and A→C carries 600 MW, over the limit. With the limit binding, $g_1=600$ and $g_2=300$. Flows are 100, 500 and 400 MW. The solver gives $\lambda=60$ and $\mu_{AC}=60$. LMPs are A 20, B 40, C 60.

**Step 3, congestion components.** $C_n=-\mu H_{AC,n}$:

$$C_A=-60\times0.6667=-40,\qquad C_B=-60\times0.3333=-20,\qquad C_C=0$$

**Step 4, the difference two ways.** The A→C difference is $0-(-40)=40$. By the network formula, $\mu\,(H_{AC,A}-H_{AC,C})=60\times0.6667=40$. The B→C difference, the same way, is 20. There are no losses, so the LMP differences are also 40 and 20.

**Step 5, FTR payment.** For one hour:

| Path | MW | Spread, \$/MWh | Target, \$ |
|---|---:|---:|---:|
| A→C | 600 | 40 | 24,000 |
| B→C | 300 | 20 | 6,000 |
| Total | | | 30,000 |

**Step 6, does the money balance?** Load pays $900\times60=$ \$54,000. Generators receive $600\times20+300\times40=$ \$24,000. Congestion revenue is **\$30,000**, which is $\mu F=60\times500$. The targets add up to the same number. This set of rights loads the line exactly to its limit: $600\times0.6667+300\times0.3333=500$ MW. That is why the two are equal; the test itself is in the lesson "Simultaneous feasibility, FTR auctions and revenue adequacy".

**Step 7, the hedge.** The buyer at C has contracted with G1 for 600 MW. It pays $600\times60=$ \$36,000 in the market, the FTR returns \$24,000, and the net is \$12,000. That is \$20 per MWh, the A price. The buyer is out of its locational risk. In exchange it paid the auction price.

**Step 8, change the reference.** LMPs stay the same, the components shift, and the difference does not move.

| Reference | Energy | $C_A$ | $C_B$ | $C_C$ | $C_C-C_A$ |
|---|---:|---:|---:|---:|---:|
| C | 60 | -40 | -20 | 0 | 40 |
| A | 20 | 0 | 20 | 40 | 40 |
| A and B, half each | 30 | -10 | 10 | 30 | 40 |

**Part 2, losses stay outside. Real prices.** MISO day-ahead, 2026-10-30, HE18:

| Point | LMP | MEC (calculated) | MCC | MLC |
|---|---:|---:|---:|---:|
| `INDIANA.HUB` | 77.34 | 69.73 | 6.47 | 1.14 |
| `EAI.WSTMMP.ARR` | 109.48 | 69.73 | 42.40 | -2.65 |
| Difference | 32.14 | 0 | 35.93 | -3.79 |

A 10 MW FTR from the hub to this point would have paid \$359.30 for that hour. A buyer consuming 10 MW at the point pays \$321.40 more than at the hub. The FTR overpays by \$37.90, because the loss difference of -3.79 runs the other way. A load buying at the hub at an illustrative \$60 pays \$92.14 unhedged, and \$56.21 with the FTR before its auction cost.

**Part 3, one month. Illustrative numbers.** PJM, a 50 MW on-peak obligation, source X, sink Y, December 2026. The price per MWh is \$4.20. The realized average congestion spread is \$6.35. For a sense of real scale: PJM's monthly auctions averaged \$0.44/MWh in 2025/26, so this example assumes a strong path.

1. Hours. December 2026 has 23 weekdays, and Christmas is on a Friday. $22\times16=352$ on-peak hours. The rest of the month is 144 hours of weekend on-peak and 248 hours of daily off-peak, 744 in total.
2. Auction price for the term: $352\times4.20=$ \$1,478.40/MW.
3. Cost: $50\times352\times4.20=$ \$73,920.
4. Target: $50\times352\times6.35=$ \$111,760.
5. Profit at full funding: $111{,}760-73{,}920=$ **\$37,840**.
6. If every hour is positive and ρ is 95%: $50\times352\times(6.35\times0.95-4.20)=$ **\$32,252**. The break-even spread is $4.20/0.95=$ \$4.42.
7. The reverse case: if the spread averages -\$1.00, the target is -\$17,600 and profit is $50\times352\times(-1.00-4.20)=$ **-\$91,520**. The loss exceeds the auction price, because an obligation does not stop at zero.

**Part 4, same average, two contracts. Illustrative numbers.** In 280 of the 352 hours the spread is +\$8.60, and in 72 it is -\$2.40. The average is still \$6.35. The option price of \$4.90 is this lesson's assumption.

| Item, \$ | Obligation | Option |
|---|---:|---:|
| Positive-hour target, $50\times280\times8.60$ | 120,400 | 120,400 |
| Negative-hour target, $50\times72\times(-2.40)$ | -8,640 | 0 |
| Total target | 111,760 | 120,400 |
| Cost | 73,920 | 86,240 |
| Profit, ρ = 1 | **37,840** | **34,160** |
| Credit, ρ = 0.95 | 105,740 | 114,380 |
| Profit, ρ = 0.95 | **31,820** | **28,140** |

The option protected \$8,640 of value, but it cost \$12,320 more. Here the spread never went deeply negative, so the obligation stayed ahead. If the negative hours get deeper, the order flips. The table also shows where the shortcut in step 6 of Part 3 breaks down: applying 95% to the average would give 32,252. The right answer is 31,820. The \$432 gap comes from negative hours getting no discount: $0.05\times8{,}640$.

**Part 5, the payout ratio. Illustrative numbers, PJM's rule.** One hour. Day-ahead congestion charges are \$24,000, JOA 0. Net targets: P +24,000, Q +10,000, R -4,000.

1. $A=24{,}000-(-4{,}000)=$ \$28,000. A negative target adds money to the pool.
2. Positive targets total \$34,000, so $\rho=28{,}000/34{,}000=0.8235$.
3. Credits: P \$19,764.71, Q \$8,235.29, R -\$4,000. Net outflow is \$24,000, equal to revenue.
4. Shortfall: P \$4,235.29, Q \$1,764.71, \$6,000 in total. This shortfall moves on to the month-end and year-end stages.

The calculation runs on the holder's net hourly target. A holder with +1,000 and -400 in the same hour receives \$494.12 on the net +600, not the \$423.53 you get by working leg by leg.

**Part 6, aggregate sink. Illustrative numbers.** A 20 MW FTR whose sink is a zone of two buses. Load shares are 0.6 and 0.4, congestion components 12 and 5, source 2. The spread is $0.6\times(12-2)+0.4\times(5-2)=7.20$ \$/MWh, a target of \$144 per hour.

**Part 7, a real auction price.** PJM 2026/27 Annual Auction, Western Hub → DOM. The year runs from June 1, 2026 to May 31, 2027 and has 8,760 hours: 4,096 on-peak, 1,744 weekend on-peak and 2,920 daily off-peak.

| Round | Western Hub | DOM | 24H path price, \$/MW-year |
|---:|---:|---:|---:|
| 1 | 112,731.45 | 213,854.85 | 101,123.40 |
| 2 | 113,569.00 | 215,185.00 | 101,616.00 |
| 3 | 117,717.35 | 216,500.34 | 98,782.99 |
| 4 | 119,447.12 | 221,222.89 | 101,775.77 |

In Round 4 the 24H path comes to $101{,}775.77/8{,}760=$ \$11.62/MWh. The on-peak path is \$63,753.42/MW-year, or $63{,}753.42/4{,}096=$ \$15.56/MWh. The remaining \$38,022.35 falls on the other 4,664 hours: \$8.15/MWh. Buying 100 MW on-peak costs \$6,375,342. For that position to break even at full funding, the year's average on-peak spread has to be \$15.56. The year ends in May 2027, so there is no realized spread yet.
:::

Python and the `ftr-getirisi` lab's own calculation produced the same numbers for Parts 3, 4 and 5. Hour counts were generated separately from the calendar.

::: dikkat
**An FTR does not pay the LMP difference.** It pays the congestion difference. ISO-NE day-ahead, 2026-10-30, HE18: `.H.INTERNAL_HUB` 40.35, `UN.ALTRESCO13.8ALTR` 38.45. The whole -\$1.90 difference is losses, the congestion difference is 0.00, and the FTR pays nothing. Over that day's on-peak hours the congestion difference averages 0.000 and the loss difference -1.028. In ERCOT the market monitor describes the payment as the day-ahead price difference itself, so no separate loss residual is left.

**It does not hedge real time.** MISO BPM-004 §4.3(e): "FTRs will not protect Market Participants from congestion charges related to Hourly Real-Time Ex Post LMPs". A party that buys all its load in real time is exposed to the gap between the day-ahead spread and the real-time spread. In PJM, balancing congestion does not enter the FTR pool. Under M28 §8.4.6 it is charged to real-time load and exports. The one exception is a day-ahead market suspension: targets are then computed on real-time congestion prices, and balancing congestion pays them first.

**Don't forget the holiday.** If you count all 23 weekdays of December 2026 and use 368 hours, you overstate the cost by \$3,360. Christmas is a NERC holiday and falls on a Friday. MISO's block is HE07-HE22 EST, which is not the same hours as PJM's.

**An average spread does not price an option.** An option takes $\max(\cdot,0)$ hour by hour. Averaging wipes out the hours the option skips. Work from a single average and the option's value disappears.

**Direction is part of the contract.** The target is sink minus source. Write the direction backwards and payer and payee swap places. A negative auction price does not mean you made money; it shows the direction of a counterflow premium.

**The target is neither profit nor congestion.** Profit is what remains after the payout ratio and the auction price are taken out. The target is also not the same thing as the congestion load pays. PJM's market monitor says so plainly: "Target allocations are not congestion" (IMM Q2 2026 §13).
:::

## Lab

Start with "Base example", then switch to the "Same average, 72 negative hours" preset. With the average spread fixed at 6.35, watch option and obligation profit move apart, and see that at ρ = 0.95 obligation profit is 31,820 dollars, not 32,252.

{{lab:ftr-getirisi}}

## Where to find it in the data

::: veri
The calculation has three inputs: the auction price, the day-ahead congestion component and the payout ratio. Each sits in a different place.

| System | Report or feed | Field |
|---|---|---|
| PJM, auction | `2026-2027-annual-auction-round-4-results.xlsx`, sheet `Annual 2026-27 Results RD 4` | `FTRID`, `Class Type`, `Period Type`, `Participant`, `Source Node`, `Source PNODEID`, `Sink Node`, `Sink PNODEID`, `Trade Type`, `Hedge Type`, `Cleared MW`, `Obligation MCP`, `Option MCP` |
| PJM, auction | Sheets `Obligation Nodal Prices RD 4`, `Option Path Prices RD 4` | `Node`, `PNODEID`, `Period Type`, `LMP`; 24H, On Peak, Wknd On Peak, Daily Off Peak |
| PJM, spread | Data Miner 2 `da_hrl_lmps` (API key required) | `congestion_price_da` |
| PJM, funding | IMM Q2 and Q3 2026 §13, Tables 13-47, 13-48; PJM Market Operations Report | Target, revenue, payout ratio |
| MISO, spread | `YYYYMMDD_da_expost_lmp.csv`; binding constraints `YYYYMMDD_da_bc.xls` | `Node`, `Type`, `Value`, `HE 1` to `HE 24`. The numbers on rows where `Value` is `MCC` |
| MISO, settlement | MS-OP-029 charge types | `FTR_HR_ALC`, `FTR_MN_ALC`, `FTR_YR_ALC`, `FTR_TXN`, `FTR_FFG`, `FTR_GUL` |
| ISO-NE, spread | `WW_DALMP_ISO_YYYYMMDD.csv` | `Congestion Component` |
| ISO-NE, auction and revenue | `/isoexpress/web/reports/auctions/-/tree/auction-results-ftr`, `/isoexpress/web/reports/billing/-/tree/cong-rev-summary` | Auction results and congestion revenue summary |
| NYISO, spread | LBMP files | `Marginal Cost Congestion ($/MWHr)`, opposite sign (NYISO deck, pp. 8, 32) |
| ERCOT | NP4-190-CD (DAM Settlement Point Prices), NP4-183-CD (DAM LMP), NP4-191-CD (DAM Shadow Prices) | Day-ahead price by point, shadow price by constraint |

When reading the PJM file: the `Participant` column is public, with short names, so you can see who holds positions on which path. Run three checks. The sink nodal price minus the source nodal price should equal `Obligation MCP`: all 134,067 rows do. `Option MCP` should never fall below `Obligation MCP`: none of the 5,296 rows does. The 24H nodal price should equal the sum of the three blocks: it does, within one cent, at 15,538 nodes. The sum of Cleared MW × MCP, buys minus sells, over the four rounds is \$3,755.8 million, the same as the monitor's figure.

Monthly funding figures: in PJM the original payout ratio was 73.2% in March 2025 and 86.2% in March 2026. In January 2026, the month of Winter Storm Fern, revenue was \$1,359.7 million against a target of \$996.0 million. The September 2026 ratio was 88%, and the 2026/27 period shows 100% (+\$279.1 million) so far. The period is still open, so this last figure can change.

Access log, 2026-12-28, tried without an account: the PJM Round files, MISO `da_expost` and `da_bc`, and ISO-NE `WW_DALMP` files opened. `dataminer2.pjm.com/list` returned an app shell with no data, and `api.pjm.com` returned 403. The ERCOT, NYISO and CAISO sites did not open. NYISO's tariff viewer did, so the NYISO rules come from the tariff. The ERCOT rules come from its market monitor, and CAISO's were not read.
:::
