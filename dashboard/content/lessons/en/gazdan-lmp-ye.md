---
id: gazdan-lmp-ye
track: gaz
title: "How gas prices flow through to LMP"
minutes: 25
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: []
source_metadata_lang: tr
sources:
  - title: "PJM Manual 15: Cost Development Guidelines, Rev. 50"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m15.pdf"
    section: "§1.7.4, §2.1, §2.2, §2.2.3, §2.2.4, §2.3.2, §2.9, Attachment B.2"
    date: "2026-12-01"
  - title: "PJM Operating Agreement, Schedule 1"
    url: "https://www.pjm.com/directory/merged-tariffs/oa.pdf"
    section: "§6.4.1 (three pivotal supplier), §6.4.2(a)(ii) (maliyet artı yüzde 10 tavanı)"
    date: "2026-05-26"
  - title: "PJM Manual 11: Energy & Ancillary Services Market Operations, Rev. 138"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf"
    section: "§2.3.6.2 (1,000 üstü teklif doğrulaması), §2.7.4 (LMP için 2,000 USD/MWh sınırı)"
    date: "2026-12-01"
  - title: "FERC Order 831, Offer Caps in Markets Operated by RTOs and ISOs, 81 FR 87770"
    url: "https://www.govinfo.gov/content/pkg/FR-2016-12-05/pdf/2016-28320.pdf"
    section: "18 CFR 35.28(g)(9): 1,000 ve 2,000 USD/MWh kuralı"
    date: "2016-12-05"
  - title: "PJM IMM, Winter Storm Fern analizi, MIC sunumu"
    url: "https://www.pjm.com/-/media/DotCom/committees-groups/committees/mic/2026/20260408/20260408-item-09---winter-storm-fern-analysis---imm.pdf"
    section: "Olay özeti: LMP, gaz ve petrol fiyatı, uplift"
    date: "2026-04-08"
  - title: "ISO-NE IMM, 2025 Annual Markets Report"
    url: "https://www.iso-ne.com/static-assets/documents/100035/2025-annual-markets-report.pdf"
    section: "Tablo 4-2, dipnot 131 ve 132, s. 106-107"
  - title: "EIA, Today in Energy günlük fiyatlar"
    url: "https://www.eia.gov/todayinenergy/prices.php"
    section: "Spot tablo, spark spread notu; 2026-11-01'de okundu, 2026-10-30 teslimi. Sayfa arşiv tutmaz"
    date: "2026-11-01"
  - title: "EIA, Electric Power Annual, Tablo 8.2"
    url: "https://www.eia.gov/electricity/annual/html/epa_08_02.html"
    section: "2025 test edilmiş ısı oranları"
  - title: "EIA, Henry Hub günlük spot fiyat serisi"
    url: "https://www.eia.gov/dnav/ng/hist/rngwhhdD.htm"
    section: "2026-01-27 ve 2026-10-29"
    date: "2026-12-23"
  - title: "EIA, New York Harbor No. 2 Heating Oil günlük spot fiyat serisi"
    url: "https://www.eia.gov/dnav/pet/hist/EER_EPD2F_PF4_Y35NY_DPGD.htm"
    section: "2026-01-27 ve 2026-10-29"
    date: "2026-12-23"
  - title: "EIA, Carbon Dioxide Emissions Coefficients"
    url: "https://www.eia.gov/environment/emissions/co2_vol_mass.php"
    section: "Heating oil ve natural gas satırları"
  - title: "EIA, ICE toptan elektrik fiyat dosyası, 2026"
    url: "https://www.eia.gov/electricity/wholesale/xls/ice_electric-2026.xlsx"
    section: "PJM Western Hub RT peak, teslim 2026-01-27"
    date: "2026-11-01"
  - title: "EIA, Today in Energy, New England kış karması"
    url: "https://www.eia.gov/todayinenergy/detail.php?id=67104"
    section: "2026 Ocak 24-26 petrol payı"
  - title: "MISO BPM-002 Energy and Operating Reserve Markets, r27"
    url: "https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip"
    section: "Attachment B §4.1 (amaç fonksiyonu); ana metin §4.5 (teklif aralığı), s. 187 (soft ve hard cap)"
    date: "2026-09-30"
  - title: "MISO BPM-009 Market Monitoring and Mitigation, r25"
    url: "https://cdn.misoenergy.org/BPM-009%20Market%20Monitoring%20and%20Mitigation49600.zip"
    section: "§6.9.1, Reference Levels"
    date: "2026-07-09"
  - title: "NYISO Market Services Tariff, yayım 2026-10-29"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "§4.2.1.1 (04:45 yakıt güncellemesi), §21.4.1, §23.3.1.4.6 (yakıt maliyeti)"
    date: "2026-10-29"
  - title: "SPP Integrated Marketplace Protocols 121"
    url: "https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip"
    section: "§3.1.1, §8.2.2.3, §8.2.2.10, §8.2.5"
    date: "2026-11-03"
  - title: "ISO-NE Market Rule 1"
    url: "https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf"
    section: "III.1.9.1.1, III.1.9.1.2"
    date: "2026-11-01"
  - title: "ISO-NE Market Rule 1, Appendix A"
    url: "https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_append_a.pdf"
    section: "III.A.3.4 (yakıt fiyatı), III.A.7.5.1 (maliyet formülü)"
    date: "2026-10-22"
  - title: "ERCOT Nodal Protocols, Section 4"
    url: "https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx"
    section: "§4.4.9.4.1(1), s. 4-50 ile 4-53 (mitigated offer cap); §4.4.11, §4.4.11.1, s. 4-78, 4-79 (teklif tavanları, peaker net margin)"
    date: "2026-12-01"
  - title: "ERCOT Nodal Protocols, Section 2"
    url: "https://www.ercot.com/files/docs/2024/06/28/02-120126_Nodal.docx"
    section: "s. 2-38, Fuel Index Price (FIP)"
    date: "2026-12-01"
  - title: "ERCOT Verifiable Cost Manual"
    url: "https://www.ercot.com/files/docs/2026/11/18/ERCOT-Verifiable-Cost-Manual-120126.docx"
    section: "§3.4(1), s. 26 (yakıt eki)"
    date: "2026-12-01"
  - title: "ERCOT NPRR1172 durum sayfası"
    url: "https://www.ercot.com/mktrules/issues/NPRR1172"
    section: "Çarpanların kaldırılması, 2024-03-01'den geçerli"
  - title: "CAISO tarifesi, Section 39"
    url: "https://www.caiso.com/documents/section-39-market-power-mitigation-procedures-as-of-may-1-2026.pdf"
    section: "§39.7.1.1.1.3, PDF s. 11-13 (gaz endeksi)"
    date: "2026-05-01"
  - title: "CAISO tarifesi, Appendix A"
    url: "https://www.caiso.com/documents/appendix-a-master-definition-supplement-as-of-may-29-2026.pdf"
    section: "Soft Energy Bid Cap, PDF s. 206; Hard Energy Bid Cap, PDF s. 102"
    date: "2026-05-29"
  - title: "16 TAC §25.509"
    url: "https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-509"
    section: "Peaking Operating Cost, 10 × gaz endeksi"
  - title: "Monitoring Analytics, PJM marjinal yakıt verisi"
    url: "https://www.monitoringanalytics.com/data/marginal_fuel.shtml"
    section: "Aylık dosyaların tanımı"
  - title: "PJM Data Directory"
    url: "https://www.pjm.com/markets-and-operations/data-dictionary"
    section: "Marjinal yakıt payları, feed tanımları"
  - title: "MISO Market Reports"
    url: "https://www.misoenergy.org/markets-and-operations/real-time--market-data/market-reports/"
    section: "_rt_mf.xlsx"
  - title: "Potomac Economics, 2025 NYISO State of the Market Report"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf"
    section: "Şekil A-3, A-5"
    date: "2026-05-19"
  - title: "gridstatus, açık kaynak istemci kodu (pjm.py, ikincil kaynak)"
    url: "https://github.com/gridstatus/gridstatus/blob/main/gridstatus/pjm.py"
    section: "PJM alan adları"
quiz:
  - q: "The PJM unit in the lesson has an incremental heat rate of 6.70 and a performance factor of 1.02. Delivered gas rises by 1 USD/MMBtu. How many USD/MWh does the cost-based offer rise, without the 10 percent adder?"
    choices: ["6.70", "6.834", "7.00", "7.517"]
    answer: 1
    why: "The offer's slope against gas is the incremental heat rate times the performance factor: 6.70 × 1.02 = 6.834. Fixed adders do not enter the slope. 7.00 is the full-load average heat rate. It is not used in the offer because it also contains no-load fuel. 7.517 is the slope including the 10 percent adder, and the question left the adder out."
  - q: "In the lesson's stack, load is 15,000 MW, LMP is 185.68 USD/MWh and gas is 6.27 USD/MMBtu. An oil steam unit is marginal. If gas goes to 7.27, what is the LMP?"
    choices: ["215.29, because the LMP/gas ratio is 29.61", "195.97, because the heat rate is 10.293", "185.68, so it does not change"]
    answer: 2
    why: "The price-setting unit burns oil, so its cost does not change when gas moves. At the same load, the code gives a difference of 0 for gas + 1. 29.61 is not a heat rate, just the quotient of two prices. Do not use that ratio as a sensitivity."
  - q: "On a binding line, a gas unit is marginal on each side. Both have a heat rate of 7.0 and the same fixed adder. West gas is 2.00 and East gas is 5.00 USD/MMBtu. What is the LMP difference in USD/MWh?"
    choices: ["3.00", "21.00", "37.00", "Cannot be said without the shadow price"]
    answer: 1
    why: "Each bus's LMP is the cost of its own marginal unit, so once the adders cancel the difference is HR × basis: 7.0 × (5.00 - 2.00) = 21.00. The shadow price is an output here, not an input. 37 is the East price with A = 2, not the difference. The gas basis does not pass through as 3 dollars per MMBtu. It is multiplied by the heat rate and passes through as 21 dollars per MWh."
  - q: "Heating oil is 3.50 USD/gallon with a heat content of 0.13735 MMBtu/gallon. The oil steam heat rate is 10.319 and the gas unit's is 7.0. Ignore other costs. Above what gas price does the oil unit drop below gas?"
    choices: ["25.48 USD/MMBtu, the oil price itself", "37.56 USD/MMBtu", "17.29 USD/MMBtu"]
    answer: 1
    why: "Oil is 3.50 / 0.13735 = 25.48 USD/MMBtu. The switch price is (10.319 / 7.0) × 25.48 = 37.56. Because the gas unit is more efficient, it stays cheaper for a while even after gas passes oil per MMBtu. Between 25.48 and 37.56, gas costs more than oil, but its megawatt-hour is cheaper. 17.29 comes from setting the ratio up upside down."
  - q: "Same PJM unit, delivered gas at 300 USD/MMBtu. Its verified incremental cost is 2,052.70 USD/MWh. What happens?"
    choices: ["The 10 percent adder is 100 USD/MWh, so the price comes out at 2,152.70", "The adder is 0, the unit runs in merit order, and its offer is capped at 2,000 in the LMP calculation", "The unit is taken out of dispatch because its offer exceeded 2,000"]
    answer: 1
    why: "M15 §2.9: an incremental offer above 2,000 USD/MWh gets a 10 percent adder of zero. M11 §2.7.4: these units are dispatched in merit order, but capped at 2,000 in the LMP calculation. The 52.70 USD/MWh gap does not enter the price and is paid through make-whole as uplift. For 100 MW over one hour that is 5,270 dollars."
---

Gas prices enter LMP through one door: the marginal unit's offer. When a gas unit is marginal, the energy price is its heat rate (the fuel burned to make 1 MWh) times the gas price delivered to the plant, plus adders. New England's independent market monitor (IMM) calls gas the region's price-setting fuel in its 2025 report. With EIA's 2025 heat rates, 1 USD/MMBtu of gas means roughly 7.5 USD/MWh of fuel cost for a combined cycle (CC, a plant with gas and steam turbines) and roughly 11 USD/MWh for a gas turbine (a simple-cycle unit). But the link does not hold every hour. If the marginal unit is not burning gas, gas moves and the price does not. In Winter Storm Fern in January 2026, gas got so expensive that oil units dropped below gas in the stack. This lesson builds the chain with numbers, from the gas index to the offer, from the offer to the dual price, and from there to the difference between two buses. Then it shows where the chain breaks.

## How it works

**The hub price is not the plant's price.** Henry Hub is the national reference. A regional price is Henry Hub plus basis (basis is the price difference between two gas points). A plant buys at the index on its own pipeline, and delivery costs come on top. PJM calls this the "delivered fossil fuel cost" and leaves the calculation method to the seller's Fuel Cost Policy.

**Fuel becomes USD/MWh through the heat rate.** A gas price per MMBtu is not an offer by itself. You also need how much extra fuel burns for 1 extra MWh. That number is the incremental heat rate. It is not the average heat rate, which is total fuel divided by total MW. The average includes no-load fuel, the fixed fuel burned just to keep the unit running. The incremental rate does not.

**An offer has two faces.** The seller writes the market-based offer freely. The cost-based offer is built under the Manual 15 rules. In PJM, the three pivotal supplier test asks whether suppliers on a constraint are jointly indispensable. If the test fails, the unit committed for that constraint runs on whichever of its two offers costs the system less, so a market-based offer above cost no longer sets the price. This is called mitigation. This is the formal path by which the gas index enters the offer. The seller must file a Fuel Cost Policy. If the index is not liquid enough, the policy has to spell out an alternative, such as documented purchase quotes.

**The offer reaches the price through the dual.** The ISO meets load in merit order, from cheapest to most expensive. The dual value of the energy balance constraint is the price: the cost of adding 1 more MW of load. That number is set by the unit running at part load. If a gas unit lower in the stack raises its offer by 1 dollar, the price does not move. That unit only loses margin.

**The slope is the marginal heat rate.** When the marginal unit burns gas, a 1 dollar move in gas moves LMP by that unit's heat rate. As load rises and the marginal unit changes, the slope jumps. The same gas move is worth 7.8 USD/MWh at low load and 11 USD/MWh at high load.

**Basis passes between buses.** When different gas is burned on the two sides of a binding line, the two LMPs separate. The difference is the heat rate times the gas basis. That is how the geography of gas becomes the geography of power.

**The chain breaks in three places.** First, the marginal unit does not burn gas. Second, scarcity pricing kicks in. Third, gas gets so expensive that oil units move below gas in the stack. Fern is a real case of the third. According to the PJM IMM, gas prices were above oil for most of the event, and on January 27 they topped 100 USD/MMBtu at northeastern hubs.

## Calculation

::: formul
$$P_f = P_{HH} + B + T$$

$$IHR_{inc,i}=\frac{H_i-H_{i-1}}{M_i-M_{i-1}}$$

$$Offer_i = IHR_{inc,i}\cdot PF\cdot(P_f+E) + A_m + A_o + A_{opp}$$

$$Adder=\begin{cases}\min(0.10\,Offer,\ 100,\ 2000-Offer) & Offer<2000\\ 0 & Offer\ge 2000\end{cases}$$

$$c^{LMP}=\min\big(c,\ \max(1000,\ \min(\hat c,\ 2000))\big)$$

$$\min_{p}\sum_i c_i p_i\quad\text{s.t.}\quad\sum_i p_i=L\ \ (\lambda),\qquad 0\le p_i\le\bar p_i,\qquad c_i=HR_i(P_g+E)+A$$

$$HR_m=\frac{\lambda-A}{P_g+E},\qquad \frac{\partial\lambda}{\partial P_g}=\begin{cases}HR_m & \text{gas marginal}\\ 0 & \text{gas not marginal}\end{cases}$$

$$LMP_E-LMP_W=HR\,(P_{g,E}-P_{g,W})\quad\text{(line binding, same HR and A on both sides)}$$

$$P_g^{*}=\frac{HR_{oil}}{HR_{gas}}\,P_{oil},\qquad P_{oil}=\frac{P_{gal}}{0.13735}$$
:::

The $P_g^{*}$ formula ignores variable adders and carbon. If the two units have the same $A$, it cancels anyway.

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $P_{HH}$ | Henry Hub spot price | USD/MMBtu | EIA series |
| $B$ | Basis: regional index minus Henry Hub | USD/MMBtu | EIA spot table |
| $T$ | Delivery cost from hub to plant | USD/MMBtu | Seller's Fuel Cost Policy, M15 §2.2 |
| $P_f$ | Delivered fuel cost | USD/MMBtu | M15 §2.2 |
| $E$ | Emissions cost: allowance price times emission rate | USD/MMBtu | M15 §2.2.5, ISO-NE AMR p. 107 |
| $H_i$ | Heat input at the end of the block | MMBtu/h | M15 §2.1, §2.3.2 |
| $M_i$ | Output at the end of the block | MW | M15 §2.3.2 |
| $IHR_{inc,i}$ | The block's incremental heat rate | MMBtu/MWh | M15 §2.3.2 |
| $PF$ | Performance factor: actual fuel divided by theoretical fuel | dimensionless | M15 §2.1 |
| $A_m$, $A_o$ | Maintenance and operating adders | USD/MWh | M15 §2.6, §2.6.8 |
| $A_{opp}$ | Opportunity cost adder | USD/MWh | M15 §12 |
| $Offer_i$ | The block's cost-based incremental offer | USD/MWh | M15 §2.3.2 |
| $Adder$ | 10 percent adder | USD/MWh | M15 §2.9, OA Sch. 1 §6.4.2(a)(ii) |
| $c$, $\hat c$ | Submitted offer, verified cost. Without a verified cost the cap is 1,000 | USD/MWh | FERC Order 831 |
| $c^{LMP}$ | The offer used in the price calculation | USD/MWh | Order 831, M11 §2.7.4 |
| $L$, $p_i$, $\bar p_i$ | Load, dispatch, capacity | MW | Model |
| $\lambda$ | Dual of the energy balance, the price | USD/MWh | Standard economic dispatch, MISO BPM-002 Att. B §4.1 |
| $HR_i$, $HR_m$ | Heat rate of the unit and of the marginal unit | MMBtu/MWh | EIA Table 8.2 |
| $A$ | Non-fuel variable cost | USD/MWh | Model |
| $P_{gal}$ | Oil price | USD/gallon | EIA daily prices |
| $P_g^{*}$ | Gas price at which oil drops below gas | USD/MMBtu | Derivation |

Two PJM texts write the same idea differently. The §2.3.2 formula does not show $PF$, but §1.7.4 says the heat rate is "adjusted by the performance factor". The Attachment B.2 example takes the form $(2aMW+b)\times PF\times(TFRC+VOM)$ and puts VOM inside the parentheses in USD/MMBtu. The form above keeps the adders outside the parentheses in USD/MWh. Either works, as long as they are counted only once.

The 0.13735 MMBtu/gallon figure comes from EIA's CO₂ coefficients for heating oil: 22.45 / 163.45.

The 10 percent rule, in the form above, is in Rev. 50 (effective 2026-12-01) and in the 2026-05-26 text of the Operating Agreement. The Order 831 rule dates from 2016. Units above 2,000 are dispatched in merit order but capped at 2,000 in the LMP calculation (M11 §2.7.4). The gap is closed with a make-whole payment, so it becomes uplift (uplift is a side payment for cost that the market price does not cover).

Markets differ in how they tie the offer to gas.

| Market | How gas enters the offer | Offer and price cap | Date |
|---|---|---|---|
| PJM | Cost-based offer, Fuel Cost Policy. A seller that elects Intraday Offers verifies once a day | 1,000, or 2,000 USD/MWh if verified | M15 Rev. 50, 2026-12-01 |
| MISO | Reference Levels, "five methods" (BPM-009 §6.9.1). The IMM adjusts them for spot fuel prices | 1,000 soft, 2,000 hard. Offers are accepted up to 9,999.99, and the IMM verifies them for price setting | BPM-002 r27, 2026-09-30 |
| NYISO | Reference level. Fuel price updates in the offer until 04:45 on D-1 (§4.2.1.1) | 1,000, or 2,000 if verified | MST, 2026-10-29 |
| SPP | Mitigated Energy Offer Curves (§8.2.2.3, §8.2.2.10) | Safety-net 1,000, 2,000 for LMP | Protocols 121, 2026-11-03 |
| ISO-NE | Reference Level: incremental heat rate × fuel cost + emissions + variable cost + opportunity cost (III.A.7.5.1). A seller can submit its own fuel price (III.A.3.4) | 1,000, or 2,000 if verified (III.1.9.1.2) | Market Rule 1, 2026-11-01 |
| ERCOT | Mitigated offer cap = max[GIHR × max(FIP, WAFP), IHR × FPRC + OM] (§4.4.9.4.1). FIP, the fuel index price, is the daily midpoint or average gas price for the Katy area. WAFP is the unit's own weighted average fuel price; it counts only above FIP + 1 USD/MMBtu + the fuel adder. GIHR, the generic heat rate, is 10.5 for units in operation by 2004-01-01 and 14.5 for the rest. IHR is the unit's own verified incremental heat rate, FPRC its fuel price weighted by fuel mix (with a fuel adder, 0.50 USD/MMBtu by default), and OM its approved variable O&M above the low sustained limit, including an emissions cost adjustment. The cap has had no multipliers since 2024-03-01 (NPRR1172). Peaking Operating Cost = 10 × FIP (§4.4.11.1, 16 TAC §25.509) | Offers: 5,000 day-ahead, 2,000 real-time. The day-ahead cap falls to 2,000 after the peaker net margin threshold (§4.4.11) | Protocols, 2026-12-01 |
| CAISO | Default energy bids, its cost-based reference, use a gas index (§39.7.1.1.1.3). Day-ahead: ICE volume-weighted average for next-day gas, reported 08:00-09:00 PPT one day before the trading day. Real-time: at least one of NGI, SNL Energy/BTU or Platts Gas Daily, updated 19:00-22:00 PPT. `PRC_FUEL` publishes the gas price by fuel region | 1,000 soft, 2,000 hard. Bids above 1,000 need cost verification | Section 39, 2026-05-01 |

::: dikkat
**The Manual 15 text has a double-counting trap.** §2.2.3 puts the maintenance and operating adders into the definition of Total Fuel Related Cost. §2.3.2 writes the same adders again at the end. If you combine the two texts literally, the example unit's offer comes out at 30.793 USD/MWh instead of 13.708, and USD/MWh gets added to USD/MMBtu along the way. Count the adders once. §2.2.4 of the same manual says so in words: incremental heat times performance factor times fuel cost, plus maintenance and operating cost.

§2.2 also says how offers move intraday. A seller that opted in to Intraday Offers checks its cost once a day. If the cost rose, it may raise the offer. If the cost fell, it must lower it.
:::

## Example

::: ornek
**Example. The unit stacks and unit parameters are representative.** Real inputs: Tetco M3 1.34, Henry Hub 2.68 and PJM Western Hub 46.99 from the EIA spot table (read 2026-11-01, traded on 2026-10-29), the ISO-NE 2025 average gas price of 6.27, and EIA's 2025 heat rates. Every number was run in code.

**Step 1, delivered fuel.** Basis: $B=1.34-2.68=-1.34$ USD/MMBtu. Delivery cost is a representative 0.30.

$$P_f=2.68-1.34+0.30=1.64\ \text{USD/MMBtu}$$

**Step 2, incremental heat rate.** A 700 MW combined cycle unit burns 2,220 MMBtu/h at 300 MW and 4,900 MMBtu/h at 700 MW.

$$IHR_{inc}=\frac{4900-2220}{700-300}=\frac{2680}{400}=6.70\ \text{MMBtu/MWh}$$

The average rate is 7.40 at 300 MW and 7.00 at 700 MW. The incremental rate is lower than both, because no-load fuel is left out.

**Step 3, the offer.** $PF=1.02$, $A_m=2.00$, $A_o=0.50$, $E=0$, $A_{opp}=0$.

$$Offer=6.70\times1.02\times1.64+2.00+0.50=11.208+2.50=13.708\ \text{USD/MWh}$$

Using the 7.00 average rate would give 14.21, or 0.50 USD/MWh too much.

**Step 4, the 10 percent adder.** $\min(1.371,\ 100,\ 1986.3)=1.371$. The cap is **15.079 USD/MWh**.

**Step 5, does this offer set the price?** No. With Western Hub at 46.99, the unit earns 33.28 USD/MWh above its offer without the 10 percent adder, before start costs. This unit runs low in the stack. If gas rises 1 dollar its offer rises 6.834, but the price does not move because of it.

**Step 6, the stack that sets the price.** Now a separate stack. Gas is 6.27 and $E=1.31$, so fuel plus carbon is 7.58 USD/MMBtu. $E$ was derived from the spread columns of ISO-NE Table 4-2. Check: the 2025 RGGI (the CO₂ allowance market of the northeastern states) average of 22.38 USD/short ton times EIA's 116.65 lb/MMBtu coefficient, divided by 2,000, is 1.305. $A=2$. Oil steam fuel is a representative 16 plus a 1.80 USD/MMBtu adder.

| Unit | MW | Heat rate | Cost USD/MWh | Cumulative MW |
|---|---:|---:|---:|---:|
| Nuclear | 3,300 | | 8.00 | 3,300 |
| Hydro and imports | 2,500 | | 25.00 | 5,800 |
| New CC | 2,000 | 6.451 | 50.90 | 7,800 |
| Average CC | 5,000 | 7.800 | 61.12 | 12,800 |
| Gas steam | 1,000 | 10.293 | 80.02 | 13,800 |
| Gas turbine | 1,000 | 10.975 | 85.19 | 14,800 |
| Oil steam | 1,500 | 10.319 | 185.68 | 16,300 |

For the average CC: $7.8\times7.58+2=61.12$. We solved the LP with HiGHS and read the dual of the balance. The last two columns test the definition: we recomputed total cost with load + 1 MW and with gas + 1 USD.

| Load MW | Marginal unit | $\lambda$ | $\lambda/P_g$ | $(\lambda-A)/(P_g+E)$ | Cost change with load + 1 MW | Change in $\lambda$ with gas + 1 |
|---:|---|---:|---:|---:|---:|---:|
| 7,000 | New CC | 50.90 | 8.12 | 6.451 | 50.90 | 6.451 |
| 10,000 | Average CC | 61.12 | 9.75 | 7.800 | 61.12 | 7.800 |
| 12,500 | Average CC | 61.12 | 9.75 | 7.800 | 61.12 | 7.800 |
| 13,300 | Gas steam | 80.02 | 12.76 | 10.293 | 80.02 | 10.293 |
| 14,500 | Gas turbine | 85.19 | 13.59 | 10.975 | 85.19 | 10.975 |
| 15,000 | Oil steam | 185.68 | 29.61 | 24.232 | 185.68 | 0.000 |
| 15,800 | Oil steam | 185.68 | 29.61 | 24.232 | 185.68 | 0.000 |

Three things stand out. First, the dual really is the cost of the next megawatt. Total cost at 13,300 MW is 536,327.63 USD/h, and 1 MW later it is exactly 80.02 higher. Second, $\lambda/P_g$ is always higher than the true heat rate, because the numerator carries carbon and $A$. When the 7.8 unit is marginal, the ratio is 9.75. Third, when oil is marginal the ratio climbs to 29.61, but the sensitivity to gas is zero.

**Step 7, a check against real data.** In New England from 2024 to 2025, the on-peak price rose 34.07 USD/MWh and gas rose 3.21 USD/MMBtu. The ratio is 10.61. The 2025 price includes FERP (Forecast Energy Requirement Price) and the 2024 price does not. Without FERP the increase is 29.05 and the ratio 9.05. The right range is roughly 9 to 10.6. That range sits inside the 6.451 to 10.975 slopes of the gas units in the table. It is a difference over a single year, so read it as an estimate.

**Step 8, basis passes to the bus.** Two buses, a 500 MW line. Gas is 1.34 in the West and 6.27 in the East. Each side has 3,000 MW of load and 4,000 MW of capacity, with $HR=7.0$ and $A=2$.

$$c_W=7.0\times1.34+2=11.38,\qquad c_E=7.0\times6.27+2=45.89$$

Solution: West 3,500 MW, East 2,500 MW, and the line is full at 500 MW. The LMPs are **11.38** and **45.89**. The difference is 34.51 USD/MWh, the same as $7.0\times(6.27-1.34)$. Load pays 171,810 USD and generators receive 154,555 USD. The remaining 17,255 USD equals the congestion revenue: $34.51\times500$. The ratios come out at 8.49 and 7.32. Neither is 7.0, because LMP also contains $A$, and $A$ weighs more when gas is cheap.

**Step 9, oil moves below gas.** The oil price is real: NY Harbor heating oil was 2.221 USD/gallon on 2026-01-27 (EIA). It stands in for what the plant pays. Delivery is left out, and many oil steam units burn residual oil instead.

$$P_{oil}=\frac{2.221}{0.13735}=16.17\ \text{USD/MMBtu}$$

$$P_g^{*}=\frac{10.319}{7.0}\times16.17=23.84\quad(\text{oil steam}),\qquad P_g^{*}=\frac{13.145}{7.0}\times16.17=30.36\quad(\text{oil CT})$$

Gas at the northeastern hubs passed 100 that day, far above both.

At gas of 100 the stack flips. In this scenario $E=0$ and $A=2$.

| Unit | MW | Cost USD/MWh |
|---|---:|---:|
| Nuclear | 3,300 | 8.00 |
| Hydro and imports | 2,500 | 25.00 |
| Oil steam | 1,500 | 168.86 |
| Oil CT (combustion turbine) | 800 | 214.55 |
| New CC | 2,000 | 647.10 |
| Average CC | 5,000 | 782.00 |
| Gas steam | 1,000 | 1,031.30 |

| Load MW | Marginal unit | $\lambda$ | $\lambda/P_g$ | Change in $\lambda$ with gas + 1 |
|---:|---|---:|---:|---:|
| 7,000 | Oil steam | 168.86 | 1.69 | 0.000 |
| 8,000 | Oil CT | 214.55 | 2.15 | 0.000 |
| 9,000 | New CC | 647.10 | 6.47 | 6.451 |
| 12,000 | Average CC | 782.00 | 7.82 | 7.800 |

At 8,000 MW the ratio is 2.15. No gas unit can run at that efficiency. This number is not a heat rate. It is a sign that the marginal fuel has changed.

**Step 10, the PJM offer on the same gas day.** The unit from Step 3 offers 685.90 USD/MWh at delivered gas of 100, or 754.49 with the 10 percent adder. The offer reaches 1,000 at 145.96 USD/MMBtu and 2,000 at 292.29. Crossing the first cap requires a verified cost. Past the second, the adder is zero and the offer used in the price calculation stops at 2,000.

**Step 11, Fern's real numbers.** The PJM RTO day-ahead LMP averaged 362 USD/MWh and real-time 290. Uplift reached 805 million USD over ten days. On ICE, PJM Western Hub real-time peak for delivery on 2026-01-27 traded at 1,014.40 USD/MWh. That is not an LMP but the price of a product traded on ICE. The gas point for Western Hub at that hour is not known. If we assume gas was above 100, as the IMM reports for the northeastern hubs, the ratio is below $1014.40/100=10.14$. That is an ordinary number for a gas unit. Under that assumption, the market paid very expensive gas times a normal heat rate. Henry Hub was 17.19 the same day. If you build the ratio with Henry Hub, you get 59.01, a number that describes no plant. The spread between the northeastern hub and Henry Hub that day was at least 82.81 USD/MMBtu.
:::

In these numbers the chain stays visible all the way through, but in reality oil is not unlimited. According to the PJM IMM, the operator managed oil and dual-fuel units "to conserve oil for the forecasted peaks". According to EIA, oil was the largest source in New England from around midday on January 24 until early on January 26. A unit with limited inventory does not run in every hour the formula says it should. A model with fixed heat rates cannot capture these days. The model has to be able to switch the marginal fuel and account for the inventory limit.

::: dikkat
**$LMP/P_g$ is not a heat rate.** It is just the quotient of two prices. In EIA's table read on 2026-11-01, Western Hub at 46.99 gives a ratio of 35.07 against Tetco M3 at 1.34 and 17.53 against Henry Hub at 2.68. The choice of hub changes the result by a factor of two. If the ratio is between 7 and 11, gas may be marginal. If it is far above, think scarcity, another fuel or the wrong hub pairing. If it is far below, renewable output or another fuel that moved below gas may be setting the price.

**Gas passing oil does not mean oil is cheap.** With gas at 20 USD/MMBtu and oil at 16.17, gas is more expensive per MMBtu. But the 7.0 gas unit carries 140.00 USD/MWh of fuel cost and the 10.319 oil unit 166.86. The comparison is made per MWh. In this example the switch is not at 16.17 but at 23.84.

**The switch price is not a single number.** With oil at 16.17 USD/MMBtu, the oil steam unit switches at 16.21 against the 10.293 gas steam unit and at 25.87 against the 6.451 new CC. Say which pair you chose.

**The switch price moves with oil.** On 2026-10-29 the same heating oil cost 4.657 USD/gallon, or 33.91 USD/MMBtu. The oil steam switch price against the 7.0 unit was then 49.99, about twice the January figure.
:::

## Where you see it in the data

::: veri
The stack and offers are not public in real time. Price, gas and marginal fuel are combined from separate places.

| System | Report or feed | Field |
|---|---|---|
| PJM Data Miner 2 | `da_hrl_lmps`, `rt_hrl_lmps`, `rt_fivemin_hrl_lmps` | `total_lmp_da`, `system_energy_price_da`, `congestion_price_da`, `marginal_loss_price_da`, `_rt` for real-time |
| PJM Data Miner 2 | `energy_market_offers` | Offers are published masked, four months later |
| Monitoring Analytics (PJM IMM) | `data/marginal_fuel.shtml` | Hourly marginal fuel share, from five-minute counts |
| MISO Market Reports | `_rt_mf.xlsx`, Real-Time Fuel on the Margin | Marginal fuel |
| SPP portal | `FUEL-ON-MARGIN`; masked offers at D+90: `DA-ENERGY-OFFERS`, `RTBM-ENERGY-OFFERS` | Daily file |
| ISO-NE | `/transform/csv/genfuelmix` | `Marginal Flag`; AMR Table 4-2 for an annual check |
| NYISO | IMM SOM report, Figures A-3 and A-5 | Hours above 8 and 11 MMBtu/MWh |
| CAISO OASIS | `PRC_FUEL`, `fuel_region_id=ALL` | Gas price by fuel region |
| EIA daily prices | Spot table | Gas, power, spark spread at 7,000 Btu/kWh (power price minus fuel cost) |
| EIA Henry Hub | `rngwhhdD` | Daily spot, USD/MMBtu |
| EIA ICE file | `ice_electric-2026.xlsx` | `Price hub`, `Trade date`, `Delivery start date`, `Delivery end date`, `Wtd avg price` |

Fuel Cost Policy documents and cost-based offers are not published. Daily gas prices by hub sit in paid feeds. During Fern, the PJM IMM gave them as charts, not tables.

The PJM field names come from the code of the `gridstatus` client. PJM rows are versioned, so if you do not use `row_is_current=true` you will double count. The SPP and ISO-NE file names were last checked on 2026-11-01.

A practical reading: take the LMP for the bus you care about, match it to the index on the same pipeline, compute $(LMP-A)/(P_g+E)$ and compare it with the marginal fuel file. If the file says gas and the ratio is between 7 and 11, the chain is working that hour. If the file does not say gas, do not read the ratio as a heat rate.
:::
