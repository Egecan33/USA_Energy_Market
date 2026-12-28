---
id: ercot-kitlik
track: rezerv
title: "ERCOT: from ORDC to ASDC"
minutes: 30
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: []
source_metadata_lang: tr
sources:
  - title: "ERCOT staff ve W. Hogan, Back Cast of Interim Solution B to Improve Real-Time Scarcity Pricing (2013-03-21)"
    url: "https://lmpmarketdesign.com/papers/Back_Cast_of_Interim_Solution_B_Improve_Real_Time_Scarcity_Pricing_Whitepaper.pdf"
    section: "s. 8, 9, 17, Tablo 11, ek s. 27, denklem (8). Son protokol değil, geriye dönük çalışma"
  - title: "W. Hogan ve S. Pope, Priorities for the Evolution of an Energy-Only Electricity Market Design in ERCOT (2017-05-09)"
    url: "https://lmpmarketdesign.com/papers/Hogan_Pope_ERCOT_050917.pdf"
    section: "s. 15, X 2,000 MW ve VOLL 9,000 dolar (2017 itibarıyla)"
  - title: "Potomac Economics, 2025 State of the Market Report for the ERCOT Electricity Markets (2026-06)"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf"
    section: "s. xi, 7-8, 12, 13, 20, 23, 25, 43, 49, 119, 125, 127, 129, 134, A-4, A-6 ile A-10 (PDF s. 160-168), Tablo A1 ile A3"
  - title: "Potomac Economics, 2021 State of the Market Report for the ERCOT Electricity Markets (2022-05)"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2022/05/2021-State-of-the-Market-Report.pdf"
    section: "PDF s. 53-54, 123-124: ORDC değişiklikleri, 0.25 sigma kaydırmalar, X 3,000 MW"
  - title: "Potomac Economics, 2023 State of the Market Report for the ERCOT Electricity Markets (2024-05)"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2024/05/2023-State-of-the-Market-Report_Final.pdf"
    section: "PDF s. 50-51, 116: tek birleşik eğri, X 3,000 MW, VOLL 5,000 dolar, 10 ve 20 dolarlık taban"
  - title: "Potomac Economics, FY2025-2026 Q4 IMM Quarterly Report (2026-11)"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/11/IMM_Quarterly_Report_FY2025-2026Q4.pdf"
    section: "s. 4, açık adder artık üretilmiyor"
  - title: "16 Texas Administrative Code §25.509, LII kopyası (son değişiklik 2023-12-20)"
    url: "https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-509"
    section: "HCAP, LCAP ve Peaker Net Margin"
  - title: "ERCOT Current Day Reports şeması"
    url: "https://raw.githubusercontent.com/ercot/api-specs/main/cdr/Current_Day_Reports.xsd"
    section: "SystemLambda, RTORPA, RTOFFPA, RTOLCAP, RTOFFCAP, RTORDPA"
  - title: "ERCOT EWS mesajı: RT 15-Minute Price Adders"
    url: "https://developer.ercot.com/applications/ews/Market%20Information%20Messages/RT%2015-Minute%20Price%20Adders/"
    section: "RTRDPA, RTRDPRU, RTRDPRD, RTRDPRRS, RTRDPECRS, RTRDPNS"
  - title: "ERCOT EWS mesajı: RT SCED Price Adders"
    url: "https://developer.ercot.com/applications/ews/Market%20Information%20Messages/RT%20SCED%20Price%20Adders/"
    section: "SCED aralığı başına adder alanları"
  - title: "ERCOT Public API sürüm notları"
    url: "https://developer.ercot.com/applications/pubapi/relnotes/"
    section: "2025-R11 (2025-12-05), RTC+B canlıya geçişi, yeni raporlar ve kimlikleri"
  - title: "ERCOT Public API şartnamesi"
    url: "https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json"
    section: "NP4-188-CD, NP4-212-CD, NP6-322, 323, 324, 331, 332, 788 ve 905-CD yolları"
  - title: "gridstatus istemci kodu, ercot.py"
    url: "https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/ercot.py"
    section: "Rapor tipleri 24889, 24891, 24898, 26382-26384"
  - title: "ERCOT Nodal Protocols, Section 4 (2026-12-01)"
    url: "https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx"
    section: "4.4.11 tablosu, (1)(a)(i) ve (2), s. 4-76 ile 4-78; 4.4.11.1(3), s. 4-79; 4.4.12(4), (6), (7), (9), s. 4-80 ile 4-84"
  - title: "ERCOT Nodal Protocols, Section 6 (2026-12-01)"
    url: "https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx"
    section: "6.5.7.3(14)(d); 6.5.7.3.1(2)(o) ve (p), bölüm s. 6-78 itibarıyla; 6.6.1.1, s. 6-139; 6.6.1.6(1), s. 6-151; 6.7.1, s. 6-317; 6.7.2.2 ile 6.7.2.8, s. 6-323 ile 6-342; 6.7.3, s. 6-343"
  - title: "ERCOT Nodal Protocols, Section 2 (2026-12-01)"
    url: "https://www.ercot.com/files/docs/2024/06/28/02-120126_Nodal.docx"
    section: "s. 2-65, kutulu metin: Non-Spin için iki saat, henüz yürürlükte değil"
  - title: "ERCOT, AORDC regresyon parametreleri (2025-09-22)"
    url: "https://www.ercot.com/files/docs/2025/09/22/Aggregate-Operating-Reserve-Demand-Curve-AORDC-Regression-Fit-Parameters-for-RTC-B-Go-Live.xlsx"
    section: "B3:B5 ve E3:E5 hücreleri, VOLL 5,000 ve 2,000 dolar için ortalama ve standart sapma"
  - title: "ERCOT, ASDC üretme ve görselleştirme aracı (2025-10-08)"
    url: "https://www.ercot.com/files/docs/2025/10/08/Ancillary-Service-Demand-Curve-ASDC-Generator-and-Visualization-Tool.xlsm"
    section: "Ürün başına eğri, 9,453 MW plan örneği"
  - title: "ERCOT, 2026 Biennial Report on ORDC and ASDC (2026-11-04)"
    url: "https://www.ercot.com/files/docs/2026/11/11/ERCOT-2026-Biennial-Report-on-ORDC-and-ASDC-2026.11.04-.pdf"
    section: "PDF s. 11, 13 (not 8), 54, 55"
  - title: "ERCOT, ORDC metodolojisi (2024-10-01)"
    url: "https://www.ercot.com/files/docs/2022/05/26/Methodology%20for%20Implementing%20ORDC%20to%20Calculate%20Real-Time%20Reserve%20Price%20Adder.zip"
    section: "§4.1 ve §4.2, X ve VOLL"
  - title: "ERCOT, NPRR1269 PUCT Report (2025-05-15)"
    url: "https://www.ercot.com/files/docs/2025/05/19/1269NPRR-18-PUCT-Report-051525.docx"
    section: "ASDC tabanı, MW başına saatte 15 dolar"
  - title: "ERCOT, NPRR1309 PUCT Report (2026-07-09)"
    url: "https://www.ercot.com/files/docs/2026/07/11/1309NPRR-35-PUCT-Report-070926.docx"
    section: "DRRS, Non-Spin için iki saat, 20 ile 30 aylık uygulama projesi"
  - title: "ERCOT, NPRR1290 durum sayfası"
    url: "https://www.ercot.com/mktrules/issues/NPRR1290"
    section: "Phase 2 yürürlük tarihi 2026-08-28"
  - title: "ERCOT, NPRR1323 durum sayfası"
    url: "https://www.ercot.com/mktrules/issues/NPRR1323"
    section: "Yürürlük tarihi 2026-08-28"
  - title: "ERCOT ürün sayfası, NP6-323-CD"
    url: "https://www.ercot.com/mp/data-products/data-product-details?id=NP6-323-CD"
    section: "Rapor tipi 13221"
  - title: "ERCOT ürün sayfası, NP4-212-CD"
    url: "https://www.ercot.com/mp/data-products/data-product-details?id=NP4-212-CD"
    section: "Rapor tipi 24893"
  - title: "ERCOT ürün sayfası, NP4-412-CD"
    url: "https://www.ercot.com/mp/data-products/data-product-details?id=NP4-412-CD"
    section: "Rapor tipi 24885, Emergency Pricing Program saatleri"
  - title: "Energy Capital Podcast, The New Rules Behind ERCOT Prices with Andrew Reimers (2026-02-18)"
    url: "https://www.texasenergyandpower.com/p/the-secret-rules-behind-ercot-prices"
    section: "20:36, 40:38, 41:32, 43:25. Monitörün ERCOT müdür yardımcısı konuşuyor; ERCOT'un görüşü bölümde yok"
quiz:
  - q: "An SCED interval under the ORDC. VOLL is 5,000 dollars, $\\lambda$ is 100 dollars, $\\pi_S=0.20$ and $\\pi_{NS}=0.10$. What is the energy price in dollars per MWh?"
    choices: ["590", "835", "1,570", "5,000"]
    answer: 1
    why: "v = 4,900. $P_{NS}$ = 4,900 × 0.5 × 0.10 = 245. $P_S$ = 4,900 × 0.5 × 0.20 + 245 = 735. The price is 100 + 735 = 835. The 590 answer forgets the $P_{NS}$ term, yet online reserve is valuable in the second half-hour too. The 1,570 answer drops the 0.5 factor."
  - q: "Under the ORDC, $\\lambda$ is 300 dollars. Both $R_S$ and $R_{SNS}$ are below X. VOLL is 5,000 dollars. What is the energy price in dollars?"
    choices: ["4,700", "5,000", "5,300", "9,700"]
    answer: 1
    why: "Both probabilities equal 1, so $P_S=v=4{,}700$. The price is 300 + 4,700 = 5,000. That is why v is VOLL minus $\\lambda$: the total price stops at VOLL. The 5,300 answer makes the mistake of treating the adder itself as VOLL."
  - q: "An interval after RTC. The marginal unit offers energy at 60 dollars and reserve at 5 dollars. It produces both products away from its limits. The partly filled step of the ASDC is 1,000 dollars. What is the LMP in dollars?"
    choices: ["1,000", "1,055", "1,060", "1,065"]
    answer: 1
    why: "$\\lambda=c_i+\\mathrm{MCPC}-o_i$ = 60 + 1,000 − 5 = 1,055. When load rises by 1 MW, the unit shifts 1 MW into energy (+60), avoids its reserve offer (−5), and the reserve shortfall grows by 1 MW (+1,000). No separate scarcity adder goes on top, because the value is already inside the LMP."
  - q: "A virtual ancillary service seller sold 100 MW of NSRS in the DAM at 3.94 dollars. It held no reserve in real time, and the MCPC came out at 1.10 dollars. What is the net amount for the hour in dollars?"
    choices: ["+110", "+284", "+394", "+504"]
    answer: 1
    why: "Net = 100 × 3.94 + (0 − 100) × 1.10 = 394 − 110 = 284. The day-ahead award is a financial position. With no resource behind it, ERCOT charges it back in full, a quarter hour at a time: ¼ × 100 × 1.10 = 27.50 dollars, four times. The +394 answer forgets the buyback. The same position takes a heavy loss when the real-time MCPC is 1,000 dollars."
  - q: "In a calm hour, NSRS awards come out 1,400 MW above the AS Plan. Which reading is most accurate?"
    choices: ["The system is tightening and the operator wants extra reserve", "The AORDC runs past the AS Plan and its remaining steps go to the NSRS curve; this is a modeling result", "Virtual offers have raised the NSRS requirement", "The Reg-Up curve has shifted onto NSRS"]
    answer: 1
    why: "The AORDC does not stop at the plan. With a VOLL of 5,000 dollars it runs to 10,702 MW, and every step above the plan goes to the NSRS curve at a low price: about 3 dollars just above a plan of 8,600 MW, one cent at the end. SCED buys those MW when they cost less than that to hold. The monitor measured nearly 1,400 MW above plan on average from 2025-12-05 through February 2026. Treating this volume as a sign of tightness is a mistake."
---

ERCOT operates the Texas system and has no capacity market. The signal that covers fixed costs is the energy and reserve price itself. In the words of the Independent Market Monitor (IMM), shortage revenue in this design is "the primary mechanism that drives revenue and signals investment decisions". So how the price rises as reserves fall is not just an operating detail in ERCOT; it is the formula behind investment decisions. ERCOT produced this price with the ORDC adder from 2014 to 2025-12-05, and has used ASDC curves since then. This lesson teaches both calculations, the settlement, and the mistake people make when they join the old series to the new one.

## How it works

**The shared idea.** As reserves thin, the probability of load shed rises. The value of one MW of reserve is the expected load-shed loss that MW prevents: the probability times VOLL (value of lost load).

**The old design: the ORDC adder (retired).** ORDC is the Operating Reserve Demand Curve. When SCED (Security-Constrained Economic Dispatch, the real-time dispatch model) solved for energy, ancillary service (AS) quantities were fixed. After dispatch was done, ERCOT looked at the remaining reserves and computed two prices: the online reserve adder $P_S$ and the offline reserve adder $P_{NS}$. $P_S$ was added to the energy price. Because the value was computed outside dispatch, it could not change dispatch.

The hour is split into two half-hours. In the first half-hour only online reserves can respond. In the second, offline units can respond too. So online reserves earn both terms, and offline reserves earn only the second.

From 2019 the six time-of-day blocks were dropped and each season had one distribution ([ERCOT 2026 biennial report](https://www.ercot.com/files/docs/2026/11/11/ERCOT-2026-Biennial-Report-on-ORDC-and-ASDC-2026.11.04-.pdf), PDF p. 55). The monitor calls the result a single blended curve.

Generation received the adder as a higher energy price. Reserves that were not deployed received it through the AS imbalance settlement. A QSE (Qualified Scheduling Entity, the party that transacts with ERCOT) that was long on reserves was paid the adder, and one that was short was charged it.

ECRS showed in summer 2023 how costly a fixed reserve could be. The product held thousands of MW outside dispatch, so SCED saw scarcity while capacity sat in reserve ([Energy Capital Podcast, 2026-02-18, 20:36](https://www.texasenergyandpower.com/p/the-secret-rules-behind-ercot-prices)). The monitor adds that operators often released ECRS only after scarcity pricing had begun. It estimates the excess cost at about \$12 billion in 2023, \$720 million in 2024 and \$90 million in 2025 ([2025 report, PDF p. 156](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf#page=156)).

**The new design: RTC+B and ASDCs.** RTC+B, Real-Time Co-optimization plus Batteries, went live on 2025-12-05. SCED now solves energy and reserves in the same problem, and battery state of charge enters the model too. The ORDC gave way to an ASDC (Ancillary Service Demand Curve) for each product. The curve sets the penalty price for a shortage of that product. In the monitor's words, "the real-time market can go short on AS in favor of energy when system conditions are tight". The optimization decides whether to hold 1 MW as energy or as reserve using the same price list. Shortage value enters the LMP natively, and no separate adder comes out.

There are four up-reserve products: Reg-Up (regulation up), RRS (Responsive Reserve Service), ECRS (ERCOT Contingency Reserve Service) and NSRS (Non-Spinning Reserve Service). Four rules shape their curves:

1. **The sum rule.** By Commission policy, the four curves together reproduce a fixed AORDC (Aggregate ORDC), fitted to the ORDC's outcomes from June 2014 to August 2025. The rule holds only above the minimum contingency level of 3,000 MW. Inside the first 3,000 MW the product curves start at or above VOLL ([Nodal Protocols](https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx), 4.4.12(4) and (7), pp. 4-80 to 4-82).
2. **The remainder.** Every AORDC step left after the AS Plan for the four products goes to the NSRS curve, until the price falls to \$0.01. With a VOLL of \$5,000 the last step is at 10,702 MW. The remainder pays little, and the floor does not apply to it. In [ERCOT's own tool](https://www.ercot.com/files/docs/2025/10/08/Ancillary-Service-Demand-Curve-ASDC-Generator-and-Visualization-Tool.xlsm) a plan of 9,453 MW leaves 1,250 MW, priced from about \$0.37 down to \$0.01.
3. **The floor.** NPRR 1269 set a floor of \$15 per MW per hour for every ASDC, in both the day-ahead and real-time markets. It covers only the part of the curve that serves the AS Plan (4.4.12(9), p. 4-84). Reg-Up and RRS already stop at \$250 and \$100, so the floor matters for ECRS and NSRS.
4. **The cap.** System Lambda and the reserve prices are capped at the VOLL in force ([Nodal Protocols](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx), 6.5.7.3(14)(d)). A bus LMP above VOLL becomes the greater of VOLL and the LMP minus (System Lambda − VOLL). So only congestion can leave a bus above VOLL.

**The VOLL behind the curves can fall.** Two rules cut it from \$5,000 to \$2,000. The Emergency Pricing Program acts when real-time System Lambda plus the energy deployment adder has been at or above \$5,000 for 12 hours in total within a rolling 24 hours. The cut starts in the next operating hour ERCOT can manage. It ends 24 hours after the change or 24 hours after ERCOT leaves EEA (Energy Emergency Alert), whichever is later (4.4.11(1)(a)(i), pp. 4-76 to 4-77). The second rule is the Peaker Net Margin threshold: the low cap applies from the second day after the crossing to the end of the year (4.4.11.1(3), p. 4-79).

**Settlement.** Day-ahead AS awards are now financial positions: they "function as financial positions, like energy awards". The difference from real time closes out at the real-time price, product by product, every 15 minutes. Load carries the balance by its share of system load. Virtual AS offers have been part of the DAM (Day-Ahead Market) since 2025-12-06.

**The RDPA remains.** The Reliability Deployment Price Adder corrects for out-of-market operator actions that would suppress the price. RUC (Reliability Unit Commitment) is one example. This adder did not end with RTC; it is now produced separately for energy and for each AS product. The market runs twice: once with actual conditions, and once as if no reliability actions had been taken. The AS RDPA is the MCPC difference between these two runs, counted when it is positive. MCPC is the Market Clearing Price for Capacity. During firm load shed under EEA Level 3 the adder is instead VOLL minus the SCED price ([Nodal Protocols](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx), 6.5.7.3.1(2)(o) and (p)).

### Status and debate (2026-12-28)

| Date | Event | Status |
|---|---|---|
| 2014 | ORDC adder starts | Historical |
| 2019-03-01, 2020-03-01 | The LOLP curve shifts by 0.25 standard deviations, twice. From 2019 one distribution per season | Historical |
| 2022-01-01 | $X$ raised to 3,000 MW, VOLL and the high offer cap cut from \$9,000 to \$5,000 | In force until 2025-12-04 |
| 2023-11 | Adder floors: \$10 with online reserves of 6,500 to 7,000 MW, \$20 below 6,500 MW | In force until 2025-12-04 |
| 2025 | ORDC active 57 hours, \$0.02/MWh added to the annual average | Last full year |
| 2025-12-05 | RTC+B live, ORDC ends, ASDCs and the current Emergency Pricing Program begin | In effect |
| 2025-12-06 | Virtual AS in the DAM | In effect |
| 2026-01-21 to 27 | Winter Storm Fern, about 45% of the NSRS shortage volume of December 2025 to February 2026 | Measurement |
| 2026-07-09 | PUCT approves [NPRR 1309](https://www.ercot.com/files/docs/2026/07/11/1309NPRR-35-PUCT-Report-070926.docx), which creates DRRS (Dispatchable Reliability Reserve Service) | Approved, applies "upon system implementation" |
| 2026-08-20 | PUCT decides that the ASDCs need not stay tied to the AORDC ([2026 biennial report](https://www.ercot.com/files/docs/2026/11/11/ERCOT-2026-Biennial-Report-on-ORDC-and-ASDC-2026.11.04-.pdf), PDF p. 11). ERCOT expects to propose changes in 2027 | Decided, curves unchanged so far |
| 2026-08-28 | Uncapped prices published alongside capped prices under [NPRR1290](https://www.ercot.com/mktrules/issues/NPRR1290) Phase 2 and [NPRR1323](https://www.ercot.com/mktrules/issues/NPRR1323) | In effect |

The monitor's criticism is clear. The VOLL behind the ASDCs is far below the value implied by the 1-in-10 reliability standard. The monitor says deep shortages stay at \$5,000 and recommends \$35,000 to \$40,000 for the shallow segments. It finds it "virtually impossible" for curves tied to the AORDC to produce substantial shortage revenue. This is a recommendation, not a rule. The same report calls low net revenue years normal and says they do not threaten resource adequacy. ERCOT's answer to the monitor is not covered here.

The first measurements, 2025-12-05 through February 2026, from the monitor's Tables A1 to A3:

| Product | Duration rule for storage | Avg day-ahead | Avg real-time | Shortage hours | Avg MW short | Avg MCPC in shortage |
|---|---|---:|---:|---:|---:|---:|
| Reg-Up | 30 min | 3.57 | 1.20 | none | none | none |
| Reg-Down | not listed | 1.79 | 1.13 | none | none | none |
| RRS | 30 min | 3.30 | 0.41 | 1.6 | 35.2 | 131.6 |
| ECRS | 1 hour | 3.67 | 0.71 | 4.0 | 214.6 | 78.0 |
| NSRS | 4 hours | 3.94 | 1.10 | 25.9 | 702.2 | 22.5 |
| Energy | 5 min | 50.21 | 37.03 | | | |

Prices are in \$/MW-hour, energy in \$/MWh. The monitor reports that RUC commitments fell 80% from a year earlier and that more than 10% of total AS awards can shift between resources within a single SCED interval. Its overall verdict: the system is working largely as expected without major dysfunction, but there are problems with ASDC formulation and duration constraints, most of all for NSRS. These data cover only three months. The monitor's later quarterly and monthly reports, through November 2026, chart AS prices but give no shortage table.

**What the four-hour rule does to a battery.** A battery can sell only as much reserve as it can sustain for the product's required duration: $r_{\max}=\min(P,\ E/H)$. Here $P$ is power in MW, $E$ is stored energy in MWh and $H$ is the duration rule in hours. Andrew Reimers, who works on ERCOT at the monitor, uses a 100 MW, 100 MWh battery. It can sell 100 MW of energy for an hour, or $100/4=25$ MW of NSRS. For that hour, NSRS has to pay more than $100/25=4$ times the energy price before the battery prefers it. So the battery sells energy, and it is empty if the shortage lasts ([Energy Capital Podcast, 2026-02-18, 43:25](https://www.texasenergyandpower.com/p/the-secret-rules-behind-ercot-prices)). The monitor's report makes the same argument and recommends a one-hour rule ([PDF p. 149](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf#page=149)).

Three limits on that reading:

- The factor of four compares a single hour. A battery whose NSRS award is not deployed still holds its charge and can sell again in the next hour. This is our note, not the monitor's.
- The monitor reports that NSRS cleared on average four times higher than ECRS and eight times higher than RRS, in line with the duration rules ([PDF p. 167](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf#page=167)). Dividing the averages in the table above gives only 1.5 and 2.7. An average of ratios is not a ratio of averages, so do not mix the two.
- ERCOT keeps the four-hour rule for now. NPRR 1309 cuts it to two hours ([Nodal Protocols](https://www.ercot.com/files/docs/2024/06/28/02-120126_Nodal.docx), p. 2-65, boxed text). No start date is set: the change applies "upon system implementation", and the PUCT report describes a project of 20 to 30 months. At two hours the same battery could sell 50 MW and the factor falls to two.

The monitor's broader fix is a multi-interval real-time market, which looks at least thirty minutes ahead and can hold charge for a more valuable interval ([PDF p. 151](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf#page=151)). It is a recommendation. Reimers says it would take a very long time to pass ERCOT's stakeholder process.

## Calculation

::: dikkat
**Evidence (2026-12-28).** ERCOT's own texts were read on this date: Nodal Protocols Sections 2, 4 and 6 (1 December 2026), the AORDC parameter file (2025-09-22), the ASDC tool (2025-10-08) and the 2026 biennial report (2026-11-04). The curve, the cap, the floor and the settlement formulas below come from them. The ORDC adder formula comes from a 2013 paper by ERCOT staff, a back-cast and not the final protocol; the biennial report confirms its first half-hour terms $\mu'$ and $\sigma'$ (PDF p. 54). ERCOT plots the last seasonal $\mu$ and $\sigma$ (PDF p. 55, Figure 32) but prints no numbers, so none are given here. The optimization in part 2 is the standard form, not ERCOT's own notation.
:::

### 1. The ORDC adder (2014 to 2025-12-05, retired)

::: formul
$$\pi(R)=\begin{cases}\mathrm{LOLP}(R-X), & R-X\ge 0\\ 1, & R-X<0\end{cases}$$

$$\mathrm{LOLP}_{NS}(y)=1-\Phi\!\left(\frac{y-\mu}{\sigma}\right),\qquad \mathrm{LOLP}_{S}(y)=1-\Phi\!\left(\frac{y-\mu'}{\sigma'}\right)$$

$$\mu'=\delta\mu=0.5\,\mu,\qquad \sigma'=\frac{\delta}{\sqrt{\delta^{2}+(1-\delta)^{2}}}\,\sigma=0.707\,\sigma,\qquad \delta=0.5\ \text{h}$$

$$v=\mathrm{VOLL}-\lambda$$

$$P_{NS}=v\,(1-0.5)\,\pi_{NS}(R_{SNS}),\qquad P_{S}=v\cdot 0.5\cdot\pi_{S}(R_{S})+P_{NS}$$

$$\text{Energy price}=\lambda+P_S,\qquad \text{AS imbalance}=(R^{RT}-R^{\text{obl.}})\cdot P\cdot\Delta t$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $R_S$ | Online reserves: the unloaded capacity of units in SCED up to their HSL (High Sustained Limit), plus Load Resources providing RRS | MW | 2013 paper, p. 8 |
| $R_{SNS}$ | $R_S$ plus offline units providing Non-Spin or able to start cold within 30 minutes | MW | Same |
| $X$ | Minimum contingency level. Below it, LOLP is set to 1 | MW | Same |
| $\mu,\sigma$ | Mean and standard deviation of the hourly reserve error: hour-ahead forecast reserves minus reserves available in the hour. 4 seasons × 6 four-hour blocks, 24 pairs in the study, one distribution per season from 2019 | MW | Same, p. 17, Table 11 |
| $\Phi$ | Standard normal cumulative distribution | none | Same |
| $\lambda$ | Marginal cost of energy, the SCED system lambda | \$/MWh | Same |
| VOLL | Value of lost load. Set equal to the system-wide offer cap in the study | \$/MWh | Same |
| $v$ | Net value of load curtailment | \$/MWh | Same, p. 8 |
| $\delta$ | The share of the hour in which online reserves stand alone | h | Same, appendix p. 27, eq. (8) |
| $P_S,P_{NS}$ | Online and offline reserve adders | \$/MWh | Same |
| $R^{RT}-R^{\text{obl.}}$ | The QSE's real-time reserves minus its obligation. Paid when long, charged when short | MW | Same, p. 9. The formula's form is our reading |
| $\Delta t$ | Settlement interval, 0.25 for 15 minutes | h | The example's reading |

Why is $\lambda$ subtracted from VOLL? In the paper's words, so that the final cost of energy does not go above the cap. When both reserves are below $X$, $P_S=v$ and $\lambda+P_S=\mathrm{VOLL}$.

| Parameter | Value | Date | Evidence |
|---|---|---|---|
| $X$, in the back-cast | 1,375 and 1,750 MW | 2013 | 2013 paper |
| $X$ | 2,000 MW | As of 2017 | Hogan and Pope, 2017 |
| $X$ | 3,000 MW | 2022-01-01 to 2025-12-04 | ERCOT methodology §4.1; monitor, 2021 and 2023 reports |
| VOLL | \$9,000/MWh | From the start to 2021-12-31 | Monitor, 2021 report |
| VOLL | \$5,000/MWh | 2022-01-01 to 2025-12-04 | ERCOT methodology §4.2; monitor, 2021 and 2023 reports |
| LOLP shift | 0.25 $\sigma$, then another 0.25 $\sigma$ | 2019-03-01 and 2020-03-01 | 2026 biennial report, PDF p. 54; monitor, 2021 report |
| HCAP, the high offer cap | \$5,000/MWh and \$5,000/MW-hour for day-ahead offers | 2026-12-01 text | Nodal Protocols 4.4.11(2), p. 4-78; 16 TAC §25.509 |
| Cap on real-time offers | \$2,000/MWh | 2026-12-01 text | Nodal Protocols 4.4.11(2), p. 4-78 |
| LCAP, the low offer cap | \$2,000/MWh | From the second day after Peaker Net Margin passes three times CONE to year-end. The CONE used here is still \$105/kW-year, so the threshold is \$315 | Nodal Protocols 4.4.11.1(3), p. 4-79; monitor, 2025 report, p. 103 |
| $\mu,\sigma$, summer, hours 15 to 18 | −270.54 and 1,284.96 MW | 2013 study | Table 11 |

The Peaker Net Margin calculation is in the lesson "Adequacy without auctions: ERCOT, California and SPP". The LII copy of §25.509 still refers to the ORDC, while the monitor writes that the curve is gone. The rule text may lag the design.

### 2. ASDCs and co-optimization (since 2025-12-05)

::: formul
$$\min\ \sum_i c_i g_i+\sum_{i,p} o_{ip} r_{ip}-\sum_p\int_0^{Q_p} D_p(q)\,dq$$

$$\text{subject to:}\quad \sum_i g_i=L\ [\lambda],\qquad \sum_i r_{ip}=Q_p\ [\mathrm{MCPC}_p],\qquad g_i+\sum_p r_{ip}\le \bar P_i$$

$$\lambda=c_i+\mathrm{MCPC}_p-o_{ip}\qquad\text{(a unit off its limits that produces both products)}$$

$$\mathrm{AORDC}(R)=\begin{cases}\mathrm{VOLL}, & R<3{,}000\\ \left[1-\Phi\!\left(\dfrac{R-3{,}000-\mu^*}{\sigma^*}\right)\right]\mathrm{VOLL}, & R\ge 3{,}000\end{cases}$$

$$\sum_{p\in\{\text{Reg-Up, RRS, ECRS, NSRS}\}} q_p(\pi)=\mathrm{AORDC}^{-1}(\pi)\qquad\text{for } R\ge 3{,}000\text{, before the floor}$$

$$\text{NSRS remainder}=\max\Big(R_{0.01}-\sum_p \text{AS Plan}_p,\ 0\Big)$$

$$\lambda^{\text{capped}}=\min(\lambda,\mathrm{VOLL}),\qquad \mathrm{LMP}_b^{\text{capped}}=\max\big(\mathrm{VOLL},\ \mathrm{LMP}_b-(\lambda-\mathrm{VOLL})\big)\ \text{ if }\mathrm{LMP}_b>\mathrm{VOLL}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $c_i,o_{ip}$ | The unit's energy offer and its reserve offer for product $p$ | \$/MWh, \$/MW-hour | Standard form |
| $g_i,r_{ip}$ | Energy and reserve awards | MW | Standard form |
| $L$ | Load | MW | Standard form |
| $\bar P_i$ | Unit capacity | MW | Standard form |
| $D_p(q)$ | The ASDC for product $p$: the value of reserves at $q$ MW | \$/MW-hour | Monitor, p. 125 |
| $Q_p$ | Cleared reserves | MW | Standard form |
| $\lambda$ | Shadow price of the load constraint, the LMP on a single bus | \$/MWh | Standard form |
| $\mathrm{MCPC}_p$ | Shadow price of the reserve constraint | \$/MW-hour | Monitor, p. A-6 |
| AORDC | Aggregate ORDC, a fixed curve in total up-reserve $R$ | \$/MW-hour, MW | Nodal Protocols 4.4.12(6), pp. 4-80 to 4-81 |
| $\mu^*,\sigma^*$ | ERCOT's fitted parameters: 675 and 1,524 at a VOLL of \$5,000; 532 and 1,634 at \$2,000 | MW | [AORDC file](https://www.ercot.com/files/docs/2025/09/22/Aggregate-Operating-Reserve-Demand-Curve-AORDC-Regression-Fit-Parameters-for-RTC-B-Go-Live.xlsx), cells B3:B5 and E3:E5 |
| $q_p(\pi)$ | MW of product $p$'s curve priced at $\pi$ or higher. The notation is ours | MW | Nodal Protocols 4.4.12(4), (7) |
| $R_{0.01}$ | Last MW priced at \$0.01 or more: 10,702 at a VOLL of \$5,000, 10,749 at \$2,000 | MW | Recomputed from the formula |
| $\mathrm{LMP}_b$ | LMP at bus $b$ | \$/MWh | Nodal Protocols 6.5.7.3(14)(d) |
| AS Plan | ERCOT's reserve plan by product | MW | Monitor, p. A-7 |
| 15 | Floor price of the part of each curve that serves the AS Plan | \$/MW-hour | Nodal Protocols 4.4.12(9), p. 4-84 |

**The curve in numbers.** We recomputed each value from the formula. Prices are in \$/MW-hour, reserves in MW:

| VOLL | 3,000 | 4,000 | 5,000 | 6,000 | 7,000 | 8,000 | 9,000 | 10,000 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| \$5,000 | 3,355.43 | 2,077.82 | 961.54 | 317.78 | 72.82 | 11.35 | 1.19 | 0.08 |
| \$2,000 | 1,255.26 | 774.56 | 368.97 | 130.94 | 33.80 | 6.25 | 0.82 | 0.08 |

The price jumps at 3,000 MW: just below it the value is the full VOLL. The monitor describes the AORDC as defined to 10,000 MW. In the protocol 10,000 MW does not end the curve; it is a filter on the historical intervals used for the fit.

**How the curve is split** at a VOLL of \$5,000 (4.4.12(7)(a), p. 4-82):

| Product | Highest price, \$/MW-hour | Share of the plan inside the first 3,000 MW |
|---|---:|---|
| Reg-Up | 9,052 | 90% |
| RRS | 7,051 | up to 90% |
| ECRS | 5,050 | up to 30%, at least 40 MW |
| NSRS | 5,000 | at least 10 MW |

These highest prices are above VOLL for three products, but the clearing prices are capped at VOLL. Reg-Down is outside the AORDC, and its curve is flat at VOLL. The derivation of the price identity is in the lesson "Co-optimization: how reserves enter LMP".

### 3. Settlement after RTC, and the RDPA

::: formul
$$\mathrm{RTRUIMBAMT}_q=-\Big[\sum_r\Big(\mathrm{RTRUREV}_{q,r}-\tfrac14\,\mathrm{PCRUR}_{r,q}\,P\Big)-\tfrac14\,\mathrm{DASARUQ}_q\,P+\tfrac14\,(\mathrm{RUTP}_q-\mathrm{RUTS}_q)\,P\Big]$$

$$\mathrm{RTRUREV}_{q,r}=\tfrac14\,\mathrm{RTRUAWD}_{q,r}\,\mathrm{RTMCPCRUR}_{q,r},\qquad P=\sum_y \mathrm{RNWF}_y\,(\mathrm{RTMCPCRUS}_y+\mathrm{RTRDPARUS}_y)$$

$$\mathrm{RTRUOAMT}_q=\tfrac14\,\mathrm{DARUOAWD}_q\,P,\qquad \mathrm{RTRUTOAMT}_q=\tfrac14\,\mathrm{RTRUTO}_q\,P$$

$$\mathrm{LARTRUAMT}_q=-\mathrm{LRS}_q\sum_k\big(\mathrm{RTRUIMBAMT}_k+\mathrm{RTRUOAMT}_k+\mathrm{RTRUTOAMT}_k\big)$$

$$\mathrm{RDPA}=\max\big(\mathrm{Price}^{\text{pricing run}}-\mathrm{Price}^{\text{dispatch}},\ 0\big)$$

$$\mathrm{RTSPP}=\max\Big(-251,\ \sum_y \mathrm{RNWF}_y\,(\mathrm{RTLMP}_y+\mathrm{RTRDPA}_y)\Big)$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| RTRUIMBAMT | Real-time Reg-Up imbalance amount of QSE $q$. Positive is a charge to the QSE | \$ per 15 minutes | 6.7.2.2, p. 6-323 |
| $P$ | RTMCPCRU, the 15-minute Reg-Up price | \$/MW-hour | 6.6.1.6(1), p. 6-151 |
| RTMCPCRUS, RTRDPARUS | MCPC and deployment adder of SCED interval $y$ | \$/MW-hour | 6.7.2.2 |
| RNWF | The interval's share of the 15 minutes, by seconds | none | 6.7.2.2 |
| RTRUAWD | Time-weighted real-time award of resource $r$ | MW | 6.7.2.2 |
| RTMCPCRUR | The same price, weighted by award × seconds for resource $r$ | \$/MW-hour | 6.7.2.2 |
| PCRUR | Day-ahead award of resource $r$ | MW | 6.7.2.2 |
| DASARUQ | Self-arranged quantity | MW | 6.7.2.2 |
| RUTP, RUTS | Reg-Up trades bought and sold | MW | 6.7.2.2 |
| DARUOAWD | Day-ahead award with no resource behind it, a virtual sale | MW | 6.7.2.2 |
| RTRUTO | Trade overage | MW | 6.7.2.2 |
| LARTRUAMT, LRS | Amount charged to load, and the QSE's load ratio share | \$, none | 6.7.3, p. 6-343 |
| RTLMP, RTRDPA | LMP and energy deployment adder of the interval | \$/MWh | 6.6.1.1, p. 6-139 |

Sections are from [Nodal Protocols Section 6](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx), text of 2026-12-01. Reg-Down (6.7.2.3), RRS (6.7.2.4), Non-Spin (6.7.2.5) and ECRS (6.7.2.6) have the same form with their own prices. The ¼ turns an hourly price into a 15-minute amount.

For a plain resource award, with no self-arranged quantity and no trades, the first formula reduces to one line: the QSE receives $\tfrac14\,(Q^{RT}-Q^{DA})\,P$, or pays it when the real-time award is smaller. The day-ahead leg, award times day-ahead MCPC, is paid separately. For that leg we rely on the monitor (p. A-4 and Table A2), not on the protocol section that pays it.

**Who pays.** Section 6.7.1 (p. 6-317) shares out the day-ahead AS cost again, using each QSE's real-time hourly load ratio share. The net of the real-time amounts goes to load by the same share, one line per product (6.7.3). Sections 6.7.2.7 and 6.7.2.8 (pp. 6-339 to 6-342) add a payment for derated AS capability, also charged to load.

The protocols call the RDPA a "positive difference"; writing it with max is our notation. RTSPP is the Real-Time Settlement Point Price, and its floor is −\$251/MWh.

### 4. From shortage revenue to the investment signal

::: formul
$$H=\frac{\mathrm{CONE}\times 1{,}000}{P^{\text{cap}}-c}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $H$ | The number of hours at the cap that alone cover fixed cost | hours/year | Our calculation |
| CONE | Cost of New Entry. Planning value \$140/kW-year (July 2024). The older 105 still sets the Peaker Net Margin threshold. ERCOT's 2026 review could bring it above 200 | \$/kW-year | Monitor, 2025 report |
| $P^{\text{cap}}$ | The price cap: the VOLL that limits System Lambda, \$5,000 | \$/MWh | Nodal Protocols 6.5.7.3(14)(d) |
| $c$ | The plant's marginal cost | \$/MWh | Illustrative |

### How the markets differ

| Market | Shortage pricing form (2026-12-28) | Reserves inside the optimization? |
|---|---|---|
| ERCOT, before 2025-12-05 | LOLP times (VOLL − $\lambda$), outside dispatch | No |
| ERCOT, today | A sloped ASDC per product, together equal to the AORDC above 3,000 MW | Yes |
| PJM | Two steps per service | Yes |
| MISO | One sloped curve on total reserves, LOLP scaled by a System VOLL of \$35,000 | Yes |
| NYISO | Steps | Yes |
| ISO-NE | Fixed RCPF values | Yes |
| SPP | Scarcity factor | Yes |

ERCOT is the only market that uses a separate sloped curve for each product and sums them to a target shape. The details are in the lessons "PJM and ISO-NE: penalty factors and scarcity LMP" and "MISO, NYISO and SPP reserve demand curves". One more difference: in PJM the capacity market carries the fixed-cost signal; in ERCOT the shortage price carries it.

## Example

All examples are **illustrative** and were run in code (scipy, with HiGHS for the linear program). The prices in Example 3 are real; the MW values are illustrative.

### Example 1: the ORDC adder

::: ornek
**Inputs.** 2013 parameters, summer, hours 15 to 18: $\mu=-270.54$, $\sigma=1{,}284.96$. VOLL \$5,000, $X$ 2,000 MW, $\lambda$ \$60, $R_S$ 4,000 MW, $R_{SNS}$ 4,800 MW. This mix does not represent a real day: $X$ of 2,000 MW went with a VOLL of \$9,000 until 2021, and the \$5,000 VOLL went with 3,000 MW. The last row of the table uses that later pair. The $\sigma$ shifts and the adder floors are left out.

1. $v=5{,}000-60=4{,}940$.
2. Offline side: $y=4{,}800-2{,}000=2{,}800$, $z=(2{,}800+270.54)/1{,}284.96=2.3896$, $\pi_{NS}=0.00843$.
3. Online side: $\mu'=-135.27$, $\sigma'=908.47$, $y=2{,}000$, $z=(2{,}000+135.27)/908.47=2.3504$, $\pi_S=0.00938$.
4. $P_{NS}=4{,}940\times 0.5\times 0.00843=$ **\$20.83/MWh**.
5. $P_S=23.16+20.83=$ **\$43.99/MWh**.
6. Energy price: $60+43.99=$ **\$103.99/MWh**.
7. Settlement: a QSE long 20 MW of online reserve for 15 minutes receives $20\times 43.99\times 0.25=$ **\$219.95**. Had the same MW been offline only, it would have received **\$104.15**.

**As reserves fall.**

| $R_S$ | $R_{SNS}$ | $X$ | $\pi_S$ | $\pi_{NS}$ | $P_{NS}$ | $P_S$ | Energy price |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 6,000 | 6,800 | 2,000 | 0.00000 | 0.00004 | 0.10 | 0.10 | 60.10 |
| 4,000 | 4,800 | 2,000 | 0.00938 | 0.00843 | 20.83 | 43.99 | 103.99 |
| 2,800 | 3,300 | 2,000 | 0.15162 | 0.11081 | 273.69 | 648.20 | 708.20 |
| 1,900 | 2,600 | 2,000 | 1.00000 | 0.24905 | 615.15 | 3,085.15 | 3,145.15 |
| 1,500 | 1,800 | 2,000 | 1.00000 | 1.00000 | 2,470.00 | 4,940.00 | 5,000.00 |
| 4,000 | 4,800 | 3,000 | 0.10571 | 0.05355 | 132.27 | 393.38 | 453.38 |

**Three things to read.**

- **There is a jump at $X$.** At $y=0$, LOLP is not 1: $\pi_{NS}=0.41662$ and $\pi_S=0.44082$. With both reserves at 2,000 MW, $P_S=2{,}117.87$. At 1,999 MW, $P_S=4{,}940$.
- **The fifth row shows the cap.** Both reserves are below $X$, and the price is exactly \$5,000.
- **The last row shows the 2022 change.** Raising $X$ from 2,000 to 3,000 MW multiplies the adder by 8.94 at the same reserves and the same VOLL. The monitor estimates that the 2022 changes raised shortage revenue by \$1.7 billion that year.

With VOLL at \$9,000, the second row gives $v=8{,}940$, $P_S=79.61$ and an energy price of \$139.61. The adder is proportional to $v$.
:::

### Example 2: the same system, from adder to co-optimization

::: ornek
**Inputs.** Energy blocks: A 50,000 MW at \$25. B 8,000 MW at \$60. C 1,500 MW at \$300. D 500 MW at \$1,000. Total 60,000 MW. Reserve offers are zero. There is a single aggregate reserve product.

The curve is ERCOT's AORDC at a VOLL of \$5,000, in 1 MW steps, with an illustrative AS Plan of 8,600 MW. Inside the plan the \$15 floor applies. That matters from 7,863 to 8,600 MW, where the formula gives less than \$15. Above the plan the curve runs on without the floor to 10,702 MW. Treating the four products as one is our simplification.

**HiGHS solution.** The LMP is the finite difference: raise load by 1 MW, solve again and take the change in the objective. In all seven rows it equals the marginal offer plus the curve value at the cleared quantity. The last column applies ERCOT's cap.

| Load | Energy dispatch | Spare capacity | Cleared reserves | MCPC | LMP before the cap | System Lambda after the cap |
|---:|---|---:|---:|---:|---:|---:|
| 48,000 | A 48,000 | 12,000 | 10,702 | 0 | 25 | 25 |
| 50,500 | A 50,000, B 500 | 9,500 | 9,500 | 0.33 | 60.33 | 60.33 |
| 51,800 | A 50,000, B 1,800 | 8,200 | 8,200 | 15 | 75 | 75 |
| 53,800 | A 50,000, B 3,800 | 6,200 | 6,200 | 243.89 | 303.89 | 303.89 |
| 55,500 | A 50,000, B 5,500 | 4,500 | 4,500 | 1,470.69 | 1,530.69 | 1,530.69 |
| 57,500 | A 50,000, B 7,500 | 2,500 | 2,500 | 5,000 | 5,060 | 5,000 |
| 59,400 | A 50,000, B 8,000, C 1,400 | 600 | 600 | 5,000 | 5,300 | 5,000 |

**The 55,500 MW row, step by step.**

1. Spare capacity: $60{,}000-55{,}500=4{,}500$ MW.
2. On the curve: $z=(4{,}500-3{,}000-675)/1{,}524=0.5413$, $1-\Phi(z)=0.29414$, so $\mathrm{MCPC}=0.29414\times 5{,}000=1{,}470.69$.
3. Let load rise by 1 MW. B produces 1 MW more, and cost rises by \$60.
4. Reserves fall by 1 MW, and \$1,470.69 of value is lost.
5. $\lambda=60+1{,}470.69-0=$ **\$1,530.69**. The finite difference gives the same.

**Same load, old design.** At 53,800 MW of load, assume 6,000 MW of AS is fixed on block B. Dispatch uses the remaining 2,000 MW of B, then climbs the stack.

| Design | Energy dispatch | Hourly energy cost | Marginal offer | Reserve value added | Energy price |
|---|---|---:|---:|---:|---:|
| Before RTC | A 50,000, B 2,000, C 1,500, D 300 | 2,120,000 | 1,000 | 0.50 | 1,000.50 |
| After RTC | A 50,000, B 3,800 | 1,478,000 | 60 | 243.89 | 303.89 |

The dispatch cost differs by **\$642,000** an hour. The adder in the first row comes from Example 1's formula with the 2013 parameters and $X=2{,}000$, assuming all 6,200 MW are online and $\lambda=1{,}000$. The second row uses the AORDC, which starts at 3,000 MW. So compare the dispatch cost, not the two reserve values. The row is deliberately extreme, because all the AS was placed on the cheap block. This is the monitor's point: the old constraint "often resulted in significantly more expensive energy dispatch solutions".

**Watch the last two rows.** The model gives \$5,060 and \$5,300, but ERCOT caps System Lambda at the VOLL, so the price is \$5,000. Congestion can still leave one bus higher. If $\lambda$ is 5,300 and a bus LMP is 5,450 before the cap, that bus is priced at $\max(5{,}000,\ 5{,}450-300)=$ **\$5,150**.

**The same system at a VOLL of \$2,000.** If the Emergency Pricing Program or the low cap is in force, the 53,800 MW row uses the lower curve: $\mathrm{MCPC}=102.51$ and the LMP is **\$162.51** instead of \$303.89.

**The NSRS remainder.** With a plan of 8,600 MW, $10{,}702-8{,}600=$ **2,102 MW** of the curve goes to NSRS, priced from \$3.07 down to \$0.01. That is demand, not an award: a MW is awarded only if it costs less to hold than the curve pays. The monitor measured nearly 1,400 MW of awards above the plan on average.
:::

### Example 3: Reg-Up settlement

::: ornek
**Inputs.** Real average prices, 2025-12-05 through February 2026: Reg-Up $\mathrm{MCPC}^{DA}=3.57$, $\mathrm{MCPC}^{RT}=1.20$. Illustrative MW: 50 MW day-ahead, 40 MW real-time.

1. Day-ahead credit: $50\times 3.57=178.50$ dollars.
2. Real-time imbalance, per 15 minutes: $\mathrm{RTRUREV}=\tfrac14\times 40\times 1.20=12.00$ and $\tfrac14\times 50\times 1.20=15.00$, so $\mathrm{RTRUIMBAMT}=-(12.00-15.00)=+3.00$. Positive means the QSE pays \$3.00. Over four intervals it pays \$12.00.
3. Net for the hour: $178.50-12.00=$ **\$166.50**.

**A virtual seller.** With no resource behind the 50 MW, the whole award is charged back: $\mathrm{RTRUOAMT}=\tfrac14\times 50\times 1.20=15.00$ per interval, \$60.00 for the hour. The net is $178.50-60.00=$ **\$118.50**. If the real-time MCPC is \$1,000 for the same position, the result is $178.50-50{,}000=$ **−\$49,821.50**. The average spread is the reward for that tail risk.

**Load's side.** Suppose these two QSEs are the only ones with an amount in the interval: $3.00+15.00=18.00$. A QSE serving 10% of load gets $-0.10\times 18.00=-1.80$, a credit of **\$1.80**.

| Product | Day-ahead | Real-time | Spread |
|---|---:|---:|---:|
| Reg-Up | 3.57 | 1.20 | 2.37 |
| Reg-Down | 1.79 | 1.13 | 0.66 |
| RRS | 3.30 | 0.41 | 2.89 |
| ECRS | 3.67 | 0.71 | 2.96 |
| NSRS | 3.94 | 1.10 | 2.84 |

The spread column is our own calculation, from the averages.

**RDPA and the 15-minute price, illustrative.** The NSRS MCPC is \$12 in the dispatch run and \$40 in the pricing run: $40-12=$ **\$28/MW-hour**. For energy, take three SCED intervals of equal length with LMPs of 40, 60 and 200 and an RTRDPA of 0, 0 and 10. Then $\mathrm{RTSPP}=(40+60+210)/3=$ **\$103.33/MWh**.
:::

### Example 4: how many shortage hours are needed

::: ornek
**Inputs.** An illustrative CT (combustion turbine) with a marginal cost of \$40/MWh. The cap is \$5,000.

1. CONE \$140/kW-year: $H=140{,}000/4{,}960=$ **28.2 hours**.
2. CONE \$200/kW-year: $H=200{,}000/4{,}960=$ **40.3 hours**.

**Compare with reality.** A CT's net revenue in 2025 was \$52.59/kW-year, 38% of \$140. In 2025 the ORDC adder added \$0.02/MWh to the annual average. For 1 MW producing in every hour of the year, that is $0.02\times 8{,}760=175.2$ dollars/MW-year, or \$0.18/kW-year. The same year, the RDPA was \$0.41/MWh and AS cost was \$0.39/MWh of load.

These figures do not describe an average year. Most of 2025 came before RTC, and the ORDC's contribution was at its lowest since 2014. What they do show is this: the signal is concentrated in a small number of hours, and if those hours do not come, fixed cost is not covered.
:::

## Where to find it in the data

::: veri
| Result | System | Report | Fields |
|---|---|---|---|
| Old ORDC adders (through 2025-12-04) | ERCOT MIS, CDR | Report type 13221, "Real-Time ORDC and Reliability Deployment Price Adders and Reserves by SCED Interval". API ID NP6-323-CD | `SystemLambda`, `RTORPA`, `RTOFFPA`, `RTOLCAP`, `RTOFFCAP`, `RTORDPA` |
| Current SCED adders | ERCOT EWS, API | Same ID, new name "Real-Time Price Adders by SCED Interval", message RT SCED Price Adders | `SystemLambda`, `RTRDPA` variants, `RTRRUC`, `RTDLL` and others. The page shows the fields only in an XML example. Nodal Protocols 6.7.2.2 to 6.7.2.6 define the reserve price and adder terms |
| 15-minute RDPA | ERCOT EWS, API | `RT15MinPriceAdders`, NP6-324-CD | `RTRDPA` (energy), `RTRDPRU`, `RTRDPRD`, `RTRDPRRS`, `RTRDPECRS`, `RTRDPNS` |
| ASDC curves | ERCOT MIS, API | Report type 24893, "DAM and SCED Ancillary Service Demand Curves". NP4-212-CD, `/np4-212-cd/dam_sced_as_demand_curves` | `ASType`, `DemandCurvePoint`, `Quantity`, `Price`, `RepeatedHourFlag` |
| RUC AS curves | ERCOT MIS | Report types 26382, 26383, 26384, hourly, daily and weekly | Same layout |
| Real-time MCPC | ERCOT API, MIS | NP6-332-CD by SCED interval (report type 24891), NP6-331-CD 15-minute (24898), NP6-329-CD RTD indicative (24889) | Price by product |
| Day-ahead MCPC | ERCOT API | NP4-188-CD, `/np4-188-cd/dam_clear_price_for_cap` | Filters `ancillaryType`, `MCPCFrom`, `MCPCTo` |
| LMP, every SCED | ERCOT API | NP6-788-CD, `/np6-788-cd/lmp_node_zone_hub` | `SCEDTimestamp`, `settlementPoint`, `LMP` |
| 15-minute SPP | ERCOT API | NP6-905-CD, `/np6-905-cd/spp_node_zone_hub` | `deliveryInterval`, `settlementPoint`, `settlementPointPrice` |
| System lambda | ERCOT API | NP6-322-CD, `/np6-322-cd/sced_system_lambda` | `systemLambda` |
| Offer caps | ERCOT API | NP4-791-CD, Day-Ahead and Real-Time System Wide-Offer Caps | |
| Hours toward the Emergency Pricing Program | ERCOT API, MIS | NP4-412-CD (report type 24885) | Cumulative hours |
| Shortage hours and MW | Potomac Economics | Annual State of the Market, Tables A1 to A3 | Table columns |

ERCOT's product pages give report types 13221, 24893 and 24885. The other type numbers come from gridstatus client code. The product IDs come from ERCOT's own release notes and API specification. The API needs a key, and the files themselves were not opened. This is where the numeric ASDC points are published. Confirm that the field names reflect 2026 production. Price corrections are in the `rtm_price_corrections_mcpc_spp` and `rtm_price_corrections_mcpc_sced` files under NP4-197-M.
:::

::: dikkat
**Add a regime flag.** In any back test that crosses 2025-12-05, the `RTORPA` series has no continuation. The monitor's sentence: "With implementation of RTC, there is no longer an explicit shortage price adder calculated or produced by the market software". Report type 13221 carries two different column layouts under the same number. Add a computed ORDC adder to the new LMP and you count scarcity twice. Drop every adder and you miss the RDPA.

**\$15 does not mean tightness.** Reserves can clear at the \$15 floor when the system holds a little less than the AS Plan, and that lifts the LMP above the marginal offer. That is the 51,800 MW row in Example 2. NSRS awards coming out above plan are not a sign of tightness either; they follow from the AORDC running past the plan. How often this binds in practice has not been measured.

**Units.** Documents often write the reserve price in \$/MWh. It means per MW per hour. For a 15-minute interval, multiply by 0.25.

**Capped and uncapped.** Since 2026-08-28 uncapped prices have been published as well (NPRR1290 Phase 2, NPRR1323). The cap acts only above VOLL, so the two series differ only there. Fix which one you use.

**Table error.** The monitor's Table A2 misprints the start of the period as "December 5, 2026". It should be 2025.
:::
