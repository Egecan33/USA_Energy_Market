---
id: ercot-kitlik
track: rezerv
title: "ERCOT: from ORDC to ASDC"
minutes: 30
status: taslak
as_of: 2026-11-01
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
  - title: "Potomac Economics, FY2025-26 Q3 IMM Quarterly Market Report (2026-07)"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/07/FY2025-26-Q3-IMM_Quarterly_Market_Report.pdf"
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
    section: "2025-R11, RTC+B canlıya geçişi ve yeni raporlar"
  - title: "ERCOT Public API şartnamesi"
    url: "https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json"
    section: "NP4-188-CD, NP6-322-CD, NP6-788-CD, NP6-905-CD yolları. RTC+B'nin gerisinde"
  - title: "gridstatus istemci kodu, ercot.py"
    url: "https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/ercot.py"
    section: "Rapor tipleri 13221, 24889, 24891, 24893, 24898, 26382-26384"
  - title: "gridstatus CHANGELOG"
    url: "https://github.com/gridstatus/gridstatus/blob/main/CHANGELOG.md"
    section: "2026-08-27, NPRR1290 ve NPRR1323 ile capped ve uncapped fiyatlar"
  - title: "Energy Capital Podcast, The New Rules Behind ERCOT Prices with Andrew Reimers (2026-02-18)"
    url: "https://www.texasenergyandpower.com/p/the-secret-rules-behind-ercot-prices"
    section: "20:36, 40:38, 41:32, 43:25. Monitörün ERCOT müdür yardımcısı konuşuyor; ERCOT'un görüşü bölümde yok"
  - title: "Energy Choice Matters, PUCT'nin NPRR 1309 kararı (2026-07-09)"
    url: "https://www.energychoicematters.com/stories/20260709c.html"
    section: "NPRR 1309 (DRRS) onayı. Basın haberi, karar metni okunmadı"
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
    why: "Net = 100 × 3.94 + (0 − 100) × 1.10 = 394 − 110 = 284. The day-ahead award is a financial position, and it is bought back at the real-time price. The +394 answer forgets the buyback. The same position takes a heavy loss when the real-time MCPC is 1,000 dollars."
  - q: "In a calm hour, NSRS awards come out 1,400 MW above the AS Plan. Which reading is most accurate?"
    choices: ["The system is tightening and the operator wants extra reserve", "Because the AORDC is 10,000 MW long, the gap is assigned to the NSRS curve; this is a modeling result", "Virtual offers have raised the NSRS requirement", "The Reg-Up curve has shifted onto NSRS"]
    answer: 1
    why: "The four up-reserve curves must sum to the fixed AORDC. When the plan is below 10,000 MW, the extra volume goes onto the NSRS curve. The monitor measured about 1,400 MW on average from 2025-12-05 through February 2026. Treating this volume as a sign of tightness is a mistake."
---

ERCOT operates the Texas system and has no capacity market. The signal that covers fixed costs is the energy and reserve price itself. In the words of the Independent Market Monitor (IMM), shortage revenue in this design is "the primary mechanism that drives revenue and signals investment decisions". So how the price rises as reserves fall is not just an operating detail in ERCOT; it is the formula behind investment decisions. ERCOT produced this price with the ORDC adder from 2014 to 2025-12-05, and has used ASDC curves since then. This lesson teaches both calculations, the settlement, and the mistake people make when they join the old series to the new one.

## How it works

**The shared idea.** As reserves thin, the probability of load shed rises. The value of one MW of reserve is the expected load-shed loss that MW prevents: the probability times VOLL (value of lost load).

**The old design: the ORDC adder (retired).** ORDC is the Operating Reserve Demand Curve. When SCED (Security-Constrained Economic Dispatch, the real-time dispatch model) solved for energy, ancillary service (AS) quantities were fixed. After dispatch was done, ERCOT looked at the remaining reserves and computed two prices: the online reserve adder $P_S$ and the offline reserve adder $P_{NS}$. $P_S$ was added to the energy price. Because the value was computed outside dispatch, it could not change dispatch.

The hour is split into two half-hours. In the first half-hour only online reserves can respond. In the second, offline units can respond too. So online reserves earn both terms, and offline reserves earn only the second.

Generation received the adder as a higher energy price. Reserves that were not deployed received it through the AS imbalance settlement. A QSE (Qualified Scheduling Entity, the party that transacts with ERCOT) that was long on reserves was paid the adder, and one that was short was charged it.

ECRS showed in summer 2023 how costly a fixed reserve could be. The product held thousands of MW outside dispatch, so SCED saw scarcity while capacity sat in reserve ([Energy Capital Podcast, 2026-02-18, 20:36](https://www.texasenergyandpower.com/p/the-secret-rules-behind-ercot-prices)). The monitor adds that operators often released ECRS only after scarcity pricing had begun. It estimates the excess cost at about \$12 billion in 2023, \$720 million in 2024 and \$90 million in 2025 ([2025 report, PDF p. 156](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf#page=156)).

**The new design: RTC+B and ASDCs.** RTC+B, Real-Time Co-optimization plus Batteries, went live on 2025-12-05. SCED now solves energy and reserves in the same problem, and battery state of charge enters the model too. The ORDC gave way to an ASDC (Ancillary Service Demand Curve) for each product. The curve sets the penalty price for a shortage of that product. In the monitor's words, "the real-time market can go short on AS in favor of energy when system conditions are tight". The optimization decides whether to hold 1 MW as energy or as reserve using the same price list. Shortage value enters the LMP natively, and no separate adder comes out.

There are four up-reserve products: Reg-Up (regulation up), RRS (Responsive Reserve Service), ECRS (ERCOT Contingency Reserve Service) and NSRS (Non-Spinning Reserve Service). Three rules tie the curves together:

1. **The sum rule.** By Commission policy, the four curves must add up to a fixed AORDC (Aggregate ORDC). The AORDC is a fixed curve built from the ORDC's pricing outcomes before RTC, and it is defined out to 10,000 MW.
2. **The residual volume.** When the AS Plan for the four products totals less than 10,000 MW, the gap is assigned to the NSRS curve. That makes NSRS the residual item.
3. **The floor.** NPRR 1269 set a \$15/MWh floor price for AS shortages, in both the day-ahead and real-time markets.

**Settlement.** Day-ahead AS awards are now financial positions: they "function as financial positions, like energy awards". The difference from real time closes out at the real-time price. Virtual AS offers have been part of the DAM (Day-Ahead Market) since 2025-12-06.

**The RDPA remains.** The Reliability Deployment Price Adder corrects for out-of-market operator actions that would suppress the price. RUC (Reliability Unit Commitment) is one example. This adder did not end with RTC; it is now produced separately for energy and for each AS product. The market runs twice: once with actual conditions, and once as if no reliability actions had been taken. The AS RDPA is the MCPC difference between these two runs. MCPC is the Market Clearing Price for Capacity.

### Status and debate (2026-11-01)

| Date | Event | Status |
|---|---|---|
| 2014 | ORDC adder starts | Historical |
| 2025 | ORDC active 57 hours, under \$0.02/MWh added to the annual average | Last full year |
| 2025-12-05 | RTC+B live, ORDC ends, ASDCs begin | In effect |
| 2025-12-06 | Virtual AS in the DAM | In effect |
| 2026-01-21 to 27 | Winter Storm Fern, 45% of NSRS shortage volume | Measurement |
| 2026 | "ASDC Review", first priority on ERCOT's 2026 list of RTC issues | Open, outcome not in the notes |
| 2026-07-09 | PUCT approves [NPRR 1309](https://www.energychoicematters.com/stories/20260709c.html), which creates DRRS (Dispatchable Reliability Reserve Service) | Approved, not yet implemented |
| 2026-08-27 | Uncapped prices published alongside capped prices under NPRR1290 and NPRR1323 | New |

The monitor's criticism is clear. The VOLL behind the ASDCs is far below the value implied by the 1-in-10 reliability standard. The monitor says deep shortages stay at \$5,000 and recommends \$35,000 to \$40,000 for the shallow segments. It finds it "virtually impossible" for curves tied to the AORDC to produce substantial shortage revenue. This is a recommendation, not a rule. The same report calls low net revenue years normal and says they do not threaten resource adequacy. ERCOT's own defense was not in the documents read.

The first measurements, 2025-12-05 through February 2026, from the monitor's Tables A1 to A3:

| Product | Duration rule for storage | Avg day-ahead | Avg real-time | Shortage hours | Avg MW short | Avg MCPC in shortage |
|---|---|---:|---:|---:|---:|---:|
| Reg-Up | 30 min | 3.57 | 1.20 | none | none | none |
| Reg-Down | not listed | 1.79 | 1.13 | none | none | none |
| RRS | 30 min | 3.30 | 0.41 | 1.6 | 35.2 | 131.6 |
| ECRS | 1 hour | 3.67 | 0.71 | 4.0 | 214.6 | 78.0 |
| NSRS | 4 hours | 3.94 | 1.10 | 25.9 | 702.2 | 22.5 |
| Energy | 5 min | 50.21 | 37.03 | | | |

Prices are in \$/MW-hour, energy in \$/MWh. The monitor reports that RUC commitments fell 80% from a year earlier and that more than 10% of total AS awards can shift between resources within a single SCED interval. Its overall verdict: the system is working largely as expected without major dysfunction, but there are problems with ASDC formulation and duration constraints, most of all for NSRS. These data cover only three months. The notes have no equivalent table for later months.

**What the four-hour rule does to a battery.** A battery can sell only as much reserve as it can sustain for the product's required duration: $r_{\max}=\min(P,\ E/H)$. Here $P$ is power in MW, $E$ is stored energy in MWh and $H$ is the duration rule in hours. Andrew Reimers, who works on ERCOT at the monitor, uses a 100 MW, 100 MWh battery. It can sell 100 MW of energy for an hour, or $100/4=25$ MW of NSRS. For that hour, NSRS has to pay more than $100/25=4$ times the energy price before the battery prefers it. So the battery sells energy, and it is empty if the shortage lasts ([Energy Capital Podcast, 2026-02-18, 43:25](https://www.texasenergyandpower.com/p/the-secret-rules-behind-ercot-prices)). The monitor's report makes the same argument and recommends a one-hour rule ([PDF p. 149](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf#page=149)).

Three limits on that reading:

- The factor of four compares a single hour. A battery whose NSRS award is not deployed still holds its charge and can sell again in the next hour. This is our note, not the monitor's.
- The monitor reports that NSRS cleared on average four times higher than ECRS and eight times higher than RRS, in line with the duration rules ([PDF p. 167](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf#page=167)). Dividing the averages in the table above gives only 1.5 and 2.7. An average of ratios is not a ratio of averages, so do not mix the two.
- ERCOT keeps the four-hour rule for now. The version of NPRR 1309 that ERCOT's Technical Advisory Committee approved cuts it to two hours once DRRS starts ([PDF p. 65](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf#page=65)). At two hours the same battery could sell 50 MW and the factor falls to two. The PUCT approved NPRR 1309 on 2026-07-09, but the order was not read, so the two-hour term and the start date are unconfirmed.

The monitor's broader fix is a multi-interval real-time market, which looks at least thirty minutes ahead and can hold charge for a more valuable interval ([PDF p. 151](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf#page=151)). It is a recommendation. Reimers says it would take a very long time to pass ERCOT's stakeholder process.

## Calculation

::: dikkat
**Evidence limit.** The ERCOT Nodal Protocols, the ORDC methodology document and the NPRR texts could not be reached when the notes were written (HTTP 403). The ORDC formula comes from a 2013 paper by ERCOT staff. That paper is a back-cast, not the final protocol. The ASDC form is the standard form derived from the monitor's description, not ERCOT's own notation. The numeric AORDC and ASDC values were not read. Where a protocol section cannot be shown, the table says so.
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
| $\mu,\sigma$ | Mean and standard deviation of the hourly reserve error: hour-ahead forecast reserves minus reserves available in the hour. 4 seasons × 6 four-hour blocks, 24 pairs | MW | Same, p. 17, Table 11 |
| $\Phi$ | Standard normal cumulative distribution | none | Same |
| $\lambda$ | Marginal cost of energy, the SCED system lambda | \$/MWh | Same |
| VOLL | Value of lost load. Set equal to the system-wide offer cap in the study | \$/MWh | Same |
| $v$ | Net value of load curtailment | \$/MWh | Same, p. 8 |
| $\delta$ | The share of the hour in which online reserves stand alone | h | Same, appendix p. 27, eq. (8) |
| $P_S,P_{NS}$ | Online and offline reserve adders | \$/MWh | Same |
| $R^{RT}-R^{\text{obl.}}$ | The QSE's real-time reserves minus its obligation. Paid when long, charged when short | MW | Same, p. 9. The formula's form is the notes' reading |
| $\Delta t$ | Settlement interval, 0.25 for 15 minutes | h | The example's reading |

Why is $\lambda$ subtracted from VOLL? In the paper's words, so that the final cost of energy does not go above the cap. When both reserves are below $X$, $P_S=v$ and $\lambda+P_S=\mathrm{VOLL}$.

| Parameter | Value | Date | Evidence |
|---|---|---|---|
| $X$, in the back-cast | 1,375 and 1,750 MW | 2013 | 2013 paper |
| $X$, as implemented | 2,000 MW | As of 2017 | Hogan and Pope, secondary |
| VOLL | \$9,000/MWh | As of 2017 | Hogan and Pope, secondary |
| HCAP, the high offer cap | \$5,000/MWh and \$5,000/MW-hour | Current rule text | 16 TAC §25.509 |
| LCAP, the low offer cap | \$2,000/MWh | For the rest of the year once Peaker Net Margin passes three times CONE | 16 TAC §25.509 |
| $\mu,\sigma$, summer, hours 15 to 18 | −270.54 and 1,284.96 MW | 2013 study | Table 11 |

The Peaker Net Margin calculation is in the lesson "Adequacy without auctions: ERCOT, California and SPP". The LII copy of §25.509 still refers to the ORDC, while the monitor writes that the curve is gone. The rule text may lag the design.

### 2. ASDCs and co-optimization (since 2025-12-05)

::: formul
$$\min\ \sum_i c_i g_i+\sum_{i,p} o_{ip} r_{ip}-\sum_p\int_0^{Q_p} D_p(q)\,dq$$

$$\text{subject to:}\quad \sum_i g_i=L\ [\lambda],\qquad \sum_i r_{ip}=Q_p\ [\mathrm{MCPC}_p],\qquad g_i+\sum_p r_{ip}\le \bar P_i$$

$$\lambda=c_i+\mathrm{MCPC}_p-o_{ip}\qquad\text{(a unit off its limits that produces both products)}$$

$$\sum_{p\in\{\text{Reg-Up, RRS, ECRS, NSRS}\}} D_p(\cdot)=\mathrm{AORDC}(\cdot)$$

$$\text{NSRS excess}=\max\Big(10{,}000-\sum_p \text{AS Plan}_p,\ 0\Big)$$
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
| AORDC | Aggregate ORDC, a fixed curve out to 10,000 MW | \$/MW-hour, MW | Monitor, p. A-7 |
| AS Plan | ERCOT's reserve plan by product | MW | Monitor, p. A-7 |
| 15 | The curve's floor price, NPRR 1269 | \$/MWh | Monitor, p. 49 |

The monitor says "aggregate". The exact aggregation rule and the numeric curve were not read. NPRR 1268 also defines ASDCs; its text was not read. The derivation of the identity is in the lesson "Co-optimization: how reserves enter LMP".

### 3. Settlement after RTC, and the RDPA

::: formul
$$\text{Net}=Q^{DA}\cdot\mathrm{MCPC}^{DA}+(Q^{RT}-Q^{DA})\cdot\mathrm{MCPC}^{RT}$$

$$\mathrm{RDPA}^{AS}_p=\mathrm{MCPC}^{\text{no actions}}_p-\mathrm{MCPC}^{\text{actual}}_p$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $Q^{DA}$ | Day-ahead AS award, a financial position | MW | Monitor, p. A-4 |
| $Q^{RT}$ | Real-time AS award | MW | Reading |
| $\mathrm{MCPC}^{DA},\mathrm{MCPC}^{RT}$ | Day-ahead and real-time clearing prices | \$/MW-hour | Monitor, Table A2 |
| $\mathrm{MCPC}^{\text{no actions}}$ | The counterfactual run, as if no reliability actions had been taken | \$/MW-hour | Monitor, p. A-10 |

Both formulas are the notes' reading. For the RDPA the monitor says only "the difference"; the sign is an interpretation. The official charge formulas for real-time AS settlement are in Protocols §6.7.5 and §6.7.6, which were not read. The design principle is imbalance by product, in 15-minute intervals. The energy RDPA formula, the 15-minute RTSPP (Real-Time Settlement Point Price) equation, and who bears which AS cost were not read either, so they are not given here.

### 4. From shortage revenue to the investment signal

::: formul
$$H=\frac{\mathrm{CONE}\times 1{,}000}{P^{\text{cap}}-c}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $H$ | The number of hours at the cap that alone cover fixed cost | hours/year | The notes' calculation |
| CONE | Cost of New Entry. Planning value \$140/kW-year (July 2024). The earlier value was 105. A Brattle review could bring it above 200 | \$/kW-year | Monitor, 2025 report |
| $P^{\text{cap}}$ | The price cap, here HCAP | \$/MWh | 16 TAC §25.509 |
| $c$ | The plant's marginal cost | \$/MWh | Illustrative |

### How the markets differ

| Market | Shortage pricing form (2026-11-01) | Reserves inside the optimization? |
|---|---|---|
| ERCOT, before 2025-12-05 | LOLP times (VOLL − $\lambda$), outside dispatch | No |
| ERCOT, today | A sloped ASDC per product, summing to the AORDC | Yes |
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
**Inputs.** 2013 parameters, summer, hours 15 to 18: $\mu=-270.54$, $\sigma=1{,}284.96$. VOLL \$5,000, $X$ 2,000 MW, $\lambda$ \$60, $R_S$ 4,000 MW, $R_{SNS}$ 4,800 MW. This mix does not represent a real day: the 2013 $\mu,\sigma$, the 2017 $X$ and today's HCAP may never have applied together.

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
- **The last row is a sensitivity.** A 1,000 MW rise in $X$ multiplies the adder by 8.94 at the same reserves. Whether $X$ changed in later years could not be confirmed.

With VOLL at \$9,000, the second row gives $v=8{,}940$, $P_S=79.61$ and an energy price of \$139.61. The adder is proportional to $v$.
:::

### Example 2: the same system, from adder to co-optimization

::: ornek
**Inputs.** Energy blocks: A 50,000 MW at \$25. B 8,000 MW at \$60. C 1,500 MW at \$300. D 500 MW at \$1,000. Total 60,000 MW. Reserve offers are zero. There is a single aggregate reserve product.

The aggregate curve is **made up**. Only the \$15 floor and the 10,000 MW length come from the monitor:

| Cumulative reserves, MW | 0-1,000 | 1,000-2,000 | 2,000-3,000 | 3,000-4,000 | 4,000-5,000 | 5,000-6,000 | 6,000-10,000 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Price, \$/MW-hour | 5,000 | 3,000 | 1,000 | 300 | 100 | 40 | 15 |

**HiGHS solution.** We also checked the LMP in each row by finite difference: raise load by 1 MW, solve again and take the change in the objective. The two values matched in all six rows.

| Load | Energy dispatch | Spare capacity | Cleared reserves | MCPC | LMP | LMP − MCPC |
|---:|---|---:|---:|---:|---:|---:|
| 48,000 | A 48,000 | 12,000 | 10,000 | 0 | 25 | 25 |
| 53,800 | A 50,000, B 3,800 | 6,200 | 6,200 | 15 | 75 | 60 |
| 55,500 | A 50,000, B 5,500 | 4,500 | 4,500 | 100 | 160 | 60 |
| 57,500 | A 50,000, B 7,500 | 2,500 | 2,500 | 1,000 | 1,060 | 60 |
| 58,500 | A 50,000, B 8,000, C 500 | 1,500 | 1,500 | 3,000 | 3,300 | 300 |
| 59,400 | A 50,000, B 8,000, C 1,400 | 600 | 600 | 5,000 | 5,300 | 300 |

**The 57,500 MW row, step by step.**

1. Spare capacity: $60{,}000-57{,}500=2{,}500$ MW.
2. 2,500 MW falls on the third step of the curve, so $\mathrm{MCPC}=1{,}000$.
3. Let load rise by 1 MW. B produces 1 MW more, and cost rises by \$60.
4. Reserves fall by 1 MW, and \$1,000 of value is lost.
5. $\lambda=60+1{,}000-0=$ **\$1,060**. Solver 1,060.00, finite difference 1,060.00.

**Same load, old design.** At 53,800 MW of load, assume 6,000 MW of AS is fixed on block B. Dispatch uses the remaining 2,000 MW of B, then climbs the stack.

| Design | Energy dispatch | Hourly energy cost | $\lambda$ | Adder | Energy price |
|---|---|---:|---:|---:|---:|
| Before RTC | A 50,000, B 2,000, C 1,500, D 300 | 2,120,000 | 1,000 | 0.50 | 1,000.50 |
| After RTC | A 50,000, B 3,800 | 1,478,000 | 60 | none | 75 |

The difference is **\$642,000** an hour. The adder in the first row comes from Example 1's formula, assuming all 6,200 MW are online and $\lambda=1{,}000$. The row is deliberately extreme, because all the AS was placed on the cheap block. This is the monitor's point: the old constraint "often resulted in significantly more expensive energy dispatch solutions".

**Watch the last row.** The LMP is \$5,300, above \$5,000. That is a product of the made-up curve and the simple model. The notes did not settle how the cap binds when a \$5,000 ASDC point is added to an energy offer. It is not a claim about real prices.

**Residual volume.** Let the AS Plan total 8,600 MW. Because the curve is 10,000 MW long, $10{,}000-8{,}600=$ **1,400 MW** is assigned to the NSRS curve. The plan figure is illustrative. It was chosen so the result matches the average excess of about 1,400 MW the monitor measured.
:::

### Example 3: Reg-Up settlement

::: ornek
**Inputs.** Real average prices, 2025-12-05 through February 2026: Reg-Up $\mathrm{MCPC}^{DA}=3.57$, $\mathrm{MCPC}^{RT}=1.20$. Illustrative MW: 50 MW day-ahead, 40 MW real-time.

1. Day-ahead credit: $50\times 3.57=178.50$ dollars.
2. Real-time close-out: $(40-50)\times 1.20=-12.00$ dollars. In 15-minute intervals, this is $-3.00$ dollars posted four times.
3. Net for the hour: **\$166.50**.

**A virtual seller.** With $Q^{RT}=0$, the amount is $50\times(3.57-1.20)=$ **\$118.50**. If the real-time MCPC is \$1,000 for the same position, the result is $178.50-50{,}000=$ **−\$49,821.50**. The average spread is the reward for that tail risk.

| Product | Day-ahead | Real-time | Spread |
|---|---:|---:|---:|
| Reg-Up | 3.57 | 1.20 | 2.37 |
| Reg-Down | 1.79 | 1.13 | 0.66 |
| RRS | 3.30 | 0.41 | 2.89 |
| ECRS | 3.67 | 0.71 | 2.96 |
| NSRS | 3.94 | 1.10 | 2.84 |

The spread column is our own calculation, from the averages.

**AS RDPA, illustrative.** The NSRS MCPC is \$12 in the actual run and \$40 in the counterfactual: $40-12=$ **\$28/MW-hour**. The sign is the notes' reading.
:::

### Example 4: how many shortage hours are needed

::: ornek
**Inputs.** An illustrative CT (combustion turbine) with a marginal cost of \$40/MWh. The cap is \$5,000.

1. CONE \$140/kW-year: $H=140{,}000/4{,}960=$ **28.2 hours**.
2. CONE \$200/kW-year: $H=200{,}000/4{,}960=$ **40.3 hours**.

**Compare with reality.** A CT's net revenue in 2025 was \$52.59/kW-year, 38% of \$140. In 2025 the ORDC adder added under \$0.02/MWh to the annual average. Turned into an upper bound for 1 MW producing in every hour of the year, that is $0.02\times 8{,}760=175.2$ dollars/MW-year, or \$0.18/kW-year. The same year, the RDPA was \$0.41/MWh and AS cost was \$0.39/MWh of load.

These figures do not describe an average year. Most of 2025 came before RTC, and the ORDC's contribution was at its lowest since 2014. What they do show is this: the signal is concentrated in a small number of hours, and if those hours do not come, fixed cost is not covered.
:::

## Where to find it in the data

::: veri
| Result | System | Report | Fields |
|---|---|---|---|
| Old ORDC adders (through 2025-12-04) | ERCOT MIS, CDR | Report type 13221, "Real-Time ORDC and Reliability Deployment Price Adders and Reserves by SCED Interval". API ID NP6-323-CD | `SystemLambda`, `RTORPA`, `RTOFFPA`, `RTOLCAP`, `RTOFFCAP`, `RTORDPA` |
| Current SCED adders | ERCOT EWS, API | Same ID, new name "Real-Time Price Adders by SCED Interval", message RT SCED Price Adders | `SystemLambda`, `RTRDPA` variants, `RTRRUC`, `RTDLL` and others. Field meanings are not defined on the page |
| 15-minute RDPA | ERCOT EWS | `RT15MinPriceAdders` | `RTRDPA` (energy), `RTRDPRU`, `RTRDPRD`, `RTRDPRRS`, `RTRDPECRS`, `RTRDPNS` |
| ASDC curves | ERCOT MIS, API | Report type 24893, "DAM and SCED Ancillary Service Demand Curves". NP4-212-CD in the API list | `ASType`, `DemandCurvePoint`, `Quantity`, `Price`, `RepeatedHourFlag` |
| RUC AS curves | ERCOT MIS | Report types 26382, 26383, 26384, hourly, daily and weekly | Same layout |
| Real-time MCPC | ERCOT MIS | 24891 by SCED interval, 24898 15-minute, 24889 RTD indicative | Price by product |
| Day-ahead MCPC | ERCOT API | NP4-188-CD, `/np4-188-cd/dam_clear_price_for_cap` | Filters `ancillaryType`, `MCPCFrom`, `MCPCTo` |
| LMP, every SCED | ERCOT API | NP6-788-CD, `/np6-788-cd/lmp_node_zone_hub` | `SCEDTimestamp`, `settlementPoint`, `LMP` |
| 15-minute SPP | ERCOT API | NP6-905-CD, `/np6-905-cd/spp_node_zone_hub` | `deliveryInterval`, `settlementPoint`, `settlementPointPrice` |
| System lambda | ERCOT API | NP6-322-CD, `/np6-322-cd/sced_system_lambda` | `systemLambda` |
| Offer caps | ERCOT API | NP4-791-CD, Day-Ahead and Real-Time System Wide-Offer Caps | |
| Shortage hours and MW | Potomac Economics | Annual State of the Market, Tables A1 to A3 | Table columns |

The report type numbers come from gridstatus client code, not from ERCOT documentation. The published API spec has no ASDC path, so the spec lags RTC+B. The ERCOT API returned 403 in testing, and the files themselves were not opened. Confirm that the field names reflect 2026 production. Price corrections are in the `rtm_price_corrections_mcpc_spp` and `rtm_price_corrections_mcpc_sced` files under NP4-197-M.
:::

::: dikkat
**Add a regime flag.** In any backtest that crosses 2025-12-05, the `RTORPA` series has no continuation. The monitor's sentence: "With implementation of RTC, there is no longer an explicit shortage price adder calculated or produced by the market software". Report type 13221 carries two different column layouts under the same number. Add a computed ORDC adder to the new LMP and you count scarcity twice. Drop every adder and you miss the RDPA.

**\$15 does not mean tightness.** In a calm hour AS can clear at \$15 and lift the LMP above the marginal offer. That is the 53,800 MW row in Example 2. NSRS awards coming out above plan are not a sign of tightness either; they follow from the AORDC's 10,000 MW length. How often this binds in practice has not been measured.

**Units.** Documents often write the reserve price in \$/MWh. It means per MW per hour. For a 15-minute interval, multiply by 0.25.

**Capped and uncapped.** Since 2026-08-27, uncapped prices have been published as well. According to a secondary source, the two series diverge only above VOLL. Fix which one you use.

**Table error.** The monitor's Table A2 misprints the start of the period as "December 5, 2026". It should be 2025.
:::
