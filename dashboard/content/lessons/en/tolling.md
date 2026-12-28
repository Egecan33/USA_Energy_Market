---
id: tolling
track: gaz
title: "Valuing a plant: tolling and spread options"
minutes: 30
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: [spark-spread]
source_metadata_lang: tr
sources:
  - title: "EIA, Today in Energy: spark spread tanımı (2013-02-08)"
    url: "https://www.eia.gov/todayinenergy/detail.php?id=9911"
    section: "Spark spread formülü, 7,000 Btu/kWh referansı, 3,412 Btu/kWh"
  - title: "EIA Electric Power Annual, Table 8.2: tested heat rates (2025 verisi)"
    url: "https://www.eia.gov/electricity/annual/html/epa_08_02.html"
    section: "Table 8.2"
  - title: "EIA Wholesale Electricity and Natural Gas Market Data"
    url: "https://www.eia.gov/electricity/wholesale/"
    section: "ice_electric-2026.xlsx, next-day ICE fiyatları; hub listesi (2026-12-28'de okundu)"
  - title: "MISO day-ahead ex-post LMP dosyası, market date 2026-10-30"
    url: "https://docs.misoenergy.org/marketreports/20261030_da_expost_lmp.csv"
    section: "INDIANA.HUB ve EAI.WSTMMP.ARR, LMP satırları, HE 1-24 (EST)"
  - title: "PJM Open Access Transmission Tariff"
    url: "https://www.pjm.com/pjmfiles/directory/merged-tariffs/oatt.pdf"
    section: "Definitions L-M-N, No-load Cost, PDF s. 102 (2026-06-27'den geçerli, ER26-2319-000)"
  - title: "PJM Manual 28: Operating Agreement Accounting, Rev. 105 (2026-12-01'den geçerli)"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf"
    section: "§5.2.1, PDF s. 47-49"
  - title: "ICE PMI, PJM Western Hub Real-Time Peak (2026-12-28'de okundu)"
    url: "https://www.ice.com/products/6590369"
    section: "Reference Price, peak saatleri HE0800-2300 EPT, NERC tatilleri hariç"
  - title: "ICE ERN, ERCOT North 345kV Real-Time Peak (2026-12-28'de okundu)"
    url: "https://www.ice.com/products/6590337"
    section: "Peak saatleri HE07-22 CPT"
  - title: "MISO BPM-004: FTR and ARR, r29 (2026-07-31'den geçerli)"
    url: "https://cdn.misoenergy.org/BPM-004%20FTR%20and%20ARR49548.zip"
    section: "§4.10.8.1(c), PDF s. 146: peak saatleri ve tatil listesi"
  - title: "PJM 2026 Business Calendar"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/settlements/2026-business-calendar.pdf"
    section: "NERC 2026 Off-Peak Days"
  - title: "PJM IMM, Q3 2026 State of the Market, Section 7"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec7.pdf"
    section: "Table 7-6, PDF s. 9; teorik net gelir tanımı, PDF s. 5"
  - title: "Potomac Economics, 2025 State of the Market Report for ERCOT"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf"
    section: "Resource Adequacy, energy-only piyasa, PDF s. 120-121"
  - title: "Abudurexiti, He, Hu ve Sayit, A note on closed-form spread option valuation under log-normal models (arXiv 2109.05431v3, 2024-02-01)"
    url: "https://arxiv.org/pdf/2109.05431"
    section: "Appendix A, denklem 67-68, PDF s. 22-23"
  - title: "Alòs ve León, On the closed-form approximation of short-time random strike options (UPF Working Paper 1347)"
    url: "https://econ-papers.upf.edu/papers/1347.pdf"
    section: "§1 ve §6.1.1, PDF s. 2 ve 24"
  - title: "ISO-NE Day-Ahead Energy Market Historical Offer Report, 2026-08-31"
    url: "https://www.iso-ne.com/static-transform/csv/histRpts/da-energy-offer/hbdayaheadenergyoffer_20260831.csv"
    section: "Başlık satırı: No Load Price, Cold/Intermediate/Hot Startup Price"
  - title: "PJM Operating Agreement, Schedule 1"
    url: "https://www.pjm.com/directory/merged-tariffs/oa.pdf"
    section: "§1.10.8(f), PDF s. 304: teklif verisi yaklaşık dört ay sonra yayımlanır"
  - title: "EIA Form EIA-860 Instructions"
    url: "https://www.eia.gov/survey/form/eia_860/instructions.pdf"
    section: "Disclosure of Information: Tested Heat Rate gizlidir"
  - title: "Nodal Exchange, Market Data (2026-12-28'de okundu)"
    url: "https://www.nodalexchange.com/market-data/"
    section: "End-of-Day Futures Report"
  - title: "ICE Report Center (2026-12-28'de okundu)"
    url: "https://www.ice.com/report-center"
    section: "End of day, ICE Futures U.S. energy division: Futures (142), Options (143)"
  - title: "Modo Energy, The state of battery offtake and tolling agreements in ERCOT, part one (2025-09-04)"
    url: "https://modoenergy.com/research/en/battery-bess-offtake-tolling-agreements-route-market-contracts-ercot-explainer-part-one"
    section: "Physical toll, virtual toll, floor, revenue share"
  - title: "Modo Energy, How to price a BESS tolling agreement, part two (2025-09-05)"
    url: "https://modoenergy.com/research/en/pricing-tolling-agreements-guide-ercot-part-two-futures-revenue-forecast-irr"
    section: "ERCOT'ta açıklanan 10 toll, 1.6 GW"
  - title: "Modo Energy, Swaps, Tolls, and Resource Adequacy: battery offtakes in California (2026-09-23)"
    url: "https://modoenergy.com/research/en/caiso-offtake-resource-adequacy-swaps-tolls"
    section: "Kapasite sözleşmelerinin BESS geliri içindeki payı, Eylül 2026"
  - title: "Norton Rose Fulbright, Battery gold rush (2026-08-26)"
    url: "https://www.projectfinance.law/publications/battery-gold-rush"
    section: "Haziran 2026 ortasındaki panel, Brian Hayes (Key Capture Energy): toll süresi ve hyperscaler'lar"
  - title: "Utility Dive, NRG nears 1.2 GW hyperscaler deal (2026-08-06)"
    url: "https://www.utilitydive.com/news/nrg-nears-12-gw-hyperscaler-deal-amid-texas-data-center-pause/827212/"
    section: "Kapasite ödemesine dayalı anlaşma yapısı"
quiz:
  - q: "In the example December toll, gas rises to 6.00 dollars/MMBtu. Peak is 68 dollars, off-peak 42 dollars, heat rate 7.0, VOM 3 dollars, 352 and 392 hours, 500 MW. What is the correct block intrinsic value?"
    choices: ["3,460,000 dollars", "4,048,000 dollars", "4,500,000 dollars", "9,839,800 dollars"]
    answer: 1
    why: "Cost is 7.0 × 6.00 + 3 = 45 dollars/MWh. The peak spread is 23 dollars and the off-peak spread is −3 dollars. The toller does not run off-peak, so the off-peak contribution is zero: 500 × 352 × 23 = 4,048,000 dollars. 3,460,000 dollars also adds in the negative block. It is the same result you get from an ATC price of 54.30 dollars, and it erases the right not to run. The difference is 588,000 dollars."
  - q: "In the MISO example, why does the plant keep running at 200 MW from HE9 to HE15 while its margin is negative?"
    choices: ["Because the 4-hour minimum run forces it to run 15 hours straight", "The HE11-HE15 bridge costs 7,986 dollars, while a second start costs 18,000 dollars", "Because it is paid make-whole in the negative hours", "The margin is positive once no-load is included"]
    answer: 1
    why: "The minimum run keeps the morning run on through HE10. Over the next five hours the loss at minimum load is 5,736 dollars and no-load is 2,250 dollars, 7,986 dollars in total. Shutting down and restarting in the evening needs an 18,000-dollar start. The bridge is 10,014 dollars cheaper. The four-hour minimum run alone does not explain this decision."
  - q: "In the same example the start cost rises from 18,000 to 40,000 dollars. What happens to the schedule and the value?"
    choices: ["The schedule stays HE7-HE21, and the value falls by exactly 22,000 dollars to 3,303 dollars", "The plant switches to the evening run because the start got more expensive", "The plant does not run at all that day", "The value does not change, because the start is a sunk cost"]
    answer: 0
    why: "The optimal schedule and the evening schedule both use one start. The start cost lowers both by the same amount, so the 788-dollar gap between them does not change. The value becomes 25,303 − 22,000 = 3,303 dollars and is still positive. A gas increase of just 0.05 dollars, by contrast, changes the schedule, because gas acts on the difference in MWh between the two schedules."
  - q: "In the Kirk example, C = 6.37 dollars, block intrinsic is 3.70 dollars and e^(−rT) = 0.9802. What is the extrinsic value in present-value dollars?"
    choices: ["2.67 dollars", "2.74 dollars", "2.80 dollars", "6.37 dollars"]
    answer: 1
    why: "C is discounted; 3.70 dollars is not. First put both on the same basis: 3.70 × 0.9802 = 3.63 dollars, then 6.37 − 3.63 = 2.74 dollars. 2.67 dollars subtracts an undiscounted intrinsic from a discounted value. 2.80 dollars is also a correct number, but on an undiscounted basis: 6.50 − 3.70."
  - q: "In the Kirk example, the power-gas correlation ρ rises from 0.6 to 0.9. What happens to the option value?"
    choices: ["It rises, because the markets are more tightly linked", "It falls: spread volatility drops from 48.9% to 27.6%, and C becomes 4.68 dollars", "It does not change, because ρ only affects the gas leg", "It goes to zero"]
    answer: 1
    why: "The option is written on the difference between two prices. If the two prices move together, the difference moves little. The −2ρσ₁σ₂a term in the formula does exactly that. At ρ 0.3, σ is 63.3% and C is 7.58 dollars; at ρ 0.9, σ is 27.6% and C is 4.68 dollars."
---

Tolling means renting a plant's right to generate. The **toller** (the party taking the contract) pays the plant owner a fixed **capacity fee** ($/kW-month) every month, brings its own fuel and takes the power. In return it buys the right to turn gas into electricity, not the obligation to do so. That right is an option written on the spark spread. In the US, the price of a gas plant, a battery's revenue contract and the financing of a project all rest on this calculation. By September 2025, ten battery tolls totaling 1.6 GW had been announced in ERCOT, and their terms were largely unknown. At an energy finance conference in June 2026, the CEO of a battery developer said tolls usually run 15 years or longer, and that hyperscalers had become more open to tolls in the previous six months. Because toll prices are rarely public, you have to work out the value yourself.

## How it works

A toll splits two of the plant's risks between two parties.

| Party | What it does | What it gets | Which risk it carries |
|---|---|---|---|
| Plant owner | Operates the plant, provides the guarantees | Fixed capacity fee | Availability, and heat rate risk within the guarantee limits |
| Toller | Pays the fee, brings the gas, takes the power | The whole spark spread | Power price, gas price, basis, dispatch decisions |

The **heat rate** is the fuel burned for one MWh of electricity, in MMBtu/MWh. The **spark spread** is the margin left after subtracting fuel cost from the power price. The calculation is in the [Spark spreads and heat rates lesson](#ders-spark-isi-orani).

Contract forms differ by who holds control. This breakdown was written for the battery market, but the same logic fits a gas plant:

- **Physical toll.** The offtaker schedules the plant and bids it into the market.
- **Virtual toll.** The owner operates; the offtaker takes on market risk through a swap.
- **Floor plus share.** The owner gets a minimum payment and a share of the upside.
- **Revenue share.** There is no floor; revenue is split.

Data center deals show a similar structure. NRG announced a 1.2 GW combined-cycle deal in Texas in August 2026 that was not yet final. Its term would be at least 15 years, and more than 95 percent of its cash flow would come from capacity payments (Utility Dive, 2026-08-06). The article does not call it a toll, but the fixed-fee idea is the same.

A toll's value is calculated in three layers. Each layer adds what the previous one misses.

1. **Block intrinsic.** Looks at the forward curve. Within the month it asks, separately for the peak and off-peak blocks: is the spread positive in this block? It gives the value visible today.
2. **Commitment-constrained intrinsic.** Treats the plant as a real machine. The plant has a start cost, a no-load cost and a minimum run time, so it cannot capture every positive hour.
3. **Extrinsic.** The extra value of the right not to run, because prices will move. It is largest when the spread is near zero.

This lesson calculates the value to the party taking the contract. The highest fee a toller will pay is roughly the total value it expects.

## Calculation

No tariff or manual defines tolling value. These formulas are market practice and live in private contracts. The spread definition comes from EIA. The no-load definition comes from the PJM OATT and the make-whole formula from PJM M28. The option formula comes from published papers. Read the rest as method, not rule.

### 1. Monthly block intrinsic

::: formul
$$V^{I}_m=K\sum_{b\in\{on,off\}}H_{b,m}\,\max\left(F_{b,m}-HR\,F^g_{m}-V,\ 0\right)$$

$$\Pi_m=V^{I}_m-1000\,K\,f$$

$$H^{on}_m=16\times N^{wd}_m,\qquad H^{off}_m=H^{tot}_m-H^{on}_m,\qquad H^{tot}_m=24\times D_m+\Delta^{DST}_m$$
:::

| Term | Meaning | Unit |
|---|---|---|
| $V^{I}_m$ | Block intrinsic value of month $m$ | $ |
| $\Pi_m$ | The toller's intrinsic gain after the fee | $ |
| $K$ | Tolled capacity | MW |
| $H_{b,m}$ | Hours in block $b$ | hours |
| $F_{b,m}$ | Power forward price for the block | $/MWh |
| $F^g_m$ | Gas forward price delivered to the plant, hub plus basis | $/MMBtu |
| $HR$ | Heat rate | MMBtu/MWh |
| $V$ | Variable O&M | $/MWh |
| $f$ | Capacity fee | $/kW-month |
| $N^{wd}_m$ | Number of weekdays that are not NERC holidays | days |
| $D_m$ | Calendar days | days |
| $\Delta^{DST}_m$ | Clock change: +1 in the month clocks fall back, −1 in the month they spring forward, 0 otherwise | hours |

The factor of 1000 converts MW to kW. A fee of 9 dollars/kW-month comes to 295.89 dollars/MW-day over 12 months and 365 days. Use this conversion when comparing with capacity prices.

$\max(\cdot,0)$ is the term that carries the option. If the spread is negative, the toller does not run and does not lose. EIA's spark spread definition leaves out pipeline costs and other variable costs. So $F^g$ must be a delivered price, and $V$ must be subtracted separately. In RGGI states or California a carbon cost is added too: $HR\times e_g\times A$. RGGI is priced in short tons, so use 0.0583 short tons/MMBtu, not 0.053 metric tons/MMBtu. Otherwise the added cost comes out 9 percent low.

Block hours depend on the hub. The NERC holidays are New Year's, Memorial Day, Fourth of July, Labor Day, Thanksgiving and Christmas. A holiday that falls on a Sunday moves to Monday (MISO BPM-004 §4.10.8.1(c)). One that falls on a Saturday does not move: NERC's 2026 list keeps July 4 on Saturday.

| Hub | Peak window | Source |
|---|---|---|
| PJM Western Hub | HE08-HE23 EPT, Monday-Friday | ICE PMI |
| ERCOT North 345kV | HE07-HE22 CPT | ICE ERN |
| MISO (FTR peak definition) | HE07-HE22 EST, no daylight saving time | BPM-004 |

**HE** (hour ending) names the end of the hour: HE08 runs from 07:00 to 08:00.

### 2. Commitment-constrained daily value

::: formul
$$\max_{p,u,v}\ \sum_{t}\left[(P_t-HR\,G-V)\,p_t-c^{nl}u_t-c^{s}v_t\right]$$

$$\text{s.t.}\quad P^{min}u_t\le p_t\le P^{max}u_t,\quad u_t-u_{t-1}\le v_t,\quad\sum_{s=t-T^{up}+1}^{t}v_s\le u_t,\quad u_t,v_t\in\{0,1\}$$
:::

| Term | Meaning | Unit |
|---|---|---|
| $P_t$ | Power price in hour $t$ | $/MWh |
| $G$ | Gas price delivered to the plant, assumed constant through the day | $/MMBtu |
| $p_t$ | Output | MW |
| $u_t$ | Running or not, 1 or 0 | binary |
| $v_t$ | Start in that hour or not, 1 or 0 | binary |
| $c^{nl}$ | No-load cost: under the PJM OATT, the hourly cost of a synchronized unit running, in theory, at zero MW | $/h |
| $c^{s}$ | Start cost | $ |
| $P^{min},P^{max}$ | Minimum and maximum load | MW |
| $T^{up}$ | Minimum up time | hours |

This is a **MILP** (mixed-integer linear program), a small unit commitment problem. The example was solved with the HiGHS solver at zero gap. The three constraints say, in order: if you are running, you produce between $P^{min}$ and $P^{max}$. If you come on from off, you pay a start. Once on, you stay on for $T^{up}$ hours. The model starts the day off ($u_0=0$). There are no ramp limits, heat rate curve, outages or fuel constraints.

This value assumes the plant picks its own schedule. In an ISO market the plant can offer day-ahead with the same parameters and receive **make-whole** payments. That adds a floor under the value. In PJM the floor is the operating reserve credit, in MISO RSG, in ISO-NE NCPC. PJM's daily formula (M28 §5.2.1):

::: formul
$$\text{DA OR Credit}_{u,d}=\max\Bigl(\sum_{h}\text{Offer}^{DA}_{u,h}-\sum_{h}q^{DA}_{u,h}\lambda^{DA}_{u,h},\ 0\Bigr)$$
:::

$\text{Offer}$ is the sum of the start, no-load and energy offers, $q$ is MWh and $\lambda$ is the LMP. M28 then subtracts an offset, the larger of zero and the day-ahead target minus the balancing target. A unit whose shortfall shrinks in real time therefore gets less. The formula above leaves that step out. Details are in the [Why uplift exists: make-whole and PJM operating reserves lesson](#ders-uplift-mantigi).

### 3. Spread option: the Kirk approximation

The Kirk approximation prices the payoff $\max(F_1-F_2-V,0)$. When $V$ is not zero, $F_2+V$ is not lognormal and there is no exact closed-form solution. Kirk treats $F_2+V$ as a single lognormal price. Papers write this strike as $K$. Here $K$ is capacity, so the same term is called $V$.

::: formul
$$C=e^{-rT}\left[F_1N(d_1)-(F_2+V)N(d_2)\right]$$

$$d_1=\frac{\ln\left(F_1/(F_2+V)\right)+\tfrac12\sigma^2T}{\sigma\sqrt T},\qquad d_2=d_1-\sigma\sqrt T$$

$$\sigma=\sqrt{\sigma_1^2-2\rho\,\sigma_1\sigma_2a+(\sigma_2a)^2},\qquad a=\frac{F_2}{F_2+V}$$

$$V^{E}=C-e^{-rT}\max(F_1-F_2-V,\ 0)$$
:::

| Term | Meaning | Unit |
|---|---|---|
| $C$ | Option value, in present-value dollars | $/MWh |
| $V^{E}$ | Extrinsic value, in present-value dollars | $/MWh |
| $F_1$ | Power forward | $/MWh |
| $F_2$ | $HR\times F^g$, the fuel leg | $/MWh |
| $\sigma_1,\sigma_2$ | Annual volatility of power and gas | annual fraction |
| $\rho$ | Power-gas correlation | fraction |
| $a$ | Fuel's share of total cost | fraction |
| $T$ | Time to expiry | years |
| $r$ | Discount rate | annual |
| $N$ | Standard normal distribution function | |

With $V=0$ the formula reduces to Margrabe's exchange option, which is exact. The formula was checked against two open papers: Abudurexiti et al. (2024), Appendix A, and Alòs and León, §6.1.1. The first prints a plus sign before the second term of the price. That is a misprint, because the payoff subtracts that term. The original papers by Kirk (1995) and Margrabe (1978) were not read. Kirk is expected to be less accurate as $\rho$ approaches 1 (Alòs and León, PDF p. 24).

### Where markets differ

| Market | Difference | Effect on value |
|---|---|---|
| PJM | Has RPM capacity revenue | The owner can recover part of its fixed cost from capacity |
| ERCOT | Energy-only, no capacity market | The toll's fixed cost must be recovered from the spread and ancillary services. Scarcity pricing fattens the tail, so a lognormal model understates value. This last sentence is interpretation, not a sourced finding |
| CAISO | In Modo's data covering 193 of 292 BESS, RA and offtake contracts were 80 percent of battery revenue in September 2026 | Capacity-type contracts are the main revenue |
| PJM, MISO, ISO-NE | Make-whole is, respectively, operating reserve credit, RSG, NCPC | Adds a floor for a plant that offers into the market |

The Kirk method does not depend on the market. The inputs change.

::: dikkat
**Valuing at an ATC price erases the option.** A single around-the-clock average merges the two blocks. With gas at 6.00 dollars the off-peak spread is −3 dollars. At an ATC of 54.30 dollars the value comes out at 3,460,000 dollars. With blocks the value is 4,048,000 dollars. The 588,000 dollars between them is the right not to run off-peak.

**Block intrinsic is not plant value.** It does not see the shape, but it does not see friction either. On the MISO day below, block gives 35,665 dollars, frictionless hourly 59,105 dollars and commitment-constrained 25,303 dollars. The ratio is specific to this day and these inputs; the direction is general.

**The hub price is not the plant's price.** The forward is priced at the hub; the plant is priced at its node. In the example toll, a peak basis of 1 dollar/MWh is worth 176,000 dollars a month. On the same MISO day at HE18, the hub was 77.34 dollars and EAI.WSTMMP.ARR was 109.48 dollars: a gap of +32.14 dollars. Details are in the [Hub-to-node basis risk lesson](#ders-baz-riski).

**Do not mix discounted and undiscounted values.** 6.37 dollars is discounted; 3.70 dollars is not. Subtracting them directly gives 2.67 dollars, which is wrong. In present value you get 2.74 dollars; undiscounted, 2.80 dollars.

**The Kirk example treats the month as one decision.** A real toller decides daily, but also pays for every start. This lesson does not price these two effects together. Do not read $C$ as a definitive plant value.
:::

## Example

::: ornek
**Part A, illustrative: December 2026 block intrinsic.** 500 MW, peak forward 68 dollars, off-peak forward 42 dollars, delivered gas 3.55 dollars, heat rate 7.0, VOM 3 dollars, fee 9 dollars/kW-month. Prices are illustrative. Run in Python.

1. Hours: December has 23 weekdays, and Christmas falls on a Friday. $N^{wd}=22$, $H^{on}=22\times16=352$, $H^{off}=744-352=392$.
2. Fuel: $7.0\times3.55=24.85$. Cost: $24.85+3=27.85$ dollars/MWh.
3. Peak spread: $68-27.85=40.15$. Off-peak spread: $42-27.85=14.15$.
4. Peak contribution: $500\times352\times40.15=$ 7,066,400 dollars. Off-peak contribution: $500\times392\times14.15=$ 2,773,400 dollars.
5. $V^{I}=$ 9,839,800 dollars. Per unit, 9,839,800 / 500,000 = 19.68 dollars/kW-month.
6. Fee: $1000\times500\times9=$ 4,500,000 dollars. The toller keeps an intrinsic **5,339,800 dollars**.

The off-peak spread hits zero at gas of 5.57 dollars/MMBtu and the peak spread at 9.29 dollars/MMBtu. At gas of 5.00 dollars, $V^{I}$ is 6,064,000 dollars, +1,564,000 dollars after the fee. At gas of 6.00 dollars it is 4,048,000 dollars and −452,000 dollars. Using EIA's 2025 combined-cycle tested heat rate of 7.535, $V^{I}$ falls to 9,133,279 dollars, a drop of 706,521 dollars.

**Part B, real prices, illustrative plant: one day of commitment.** MISO INDIANA.HUB day-ahead LMPs, Friday 2026-10-30. The prices were re-read from the file. Plant: 500 MW, $P^{min}$ 200 MW, heat rate 7.0, VOM 3 dollars, no-load 450 dollars/h, start 18,000 dollars, minimum run 4 hours. Gas is 5.10 dollars, also illustrative. Marginal cost is $7.0\times5.10+3=38.70$ dollars/MWh. HE values are EST.

| HE | LMP | Margin | Optimal MW |
|---|---:|---:|---:|
| 1 | 31.96 | −6.74 | 0 |
| 2 | 31.24 | −7.46 | 0 |
| 3 | 30.30 | −8.40 | 0 |
| 4 | 30.41 | −8.29 | 0 |
| 5 | 32.39 | −6.31 | 0 |
| 6 | 38.27 | −0.43 | 0 |
| 7 | 54.60 | 15.90 | 500 |
| 8 | 50.58 | 11.88 | 500 |
| 9 | 32.01 | −6.69 | 200 |
| 10 | 28.81 | −9.89 | 200 |
| 11 | 30.56 | −8.14 | 200 |
| 12 | 31.00 | −7.70 | 200 |
| 13 | 32.92 | −5.78 | 200 |
| 14 | 34.85 | −3.85 | 200 |
| 15 | 35.49 | −3.21 | 200 |
| 16 | 39.73 | 1.03 | 500 |
| 17 | 48.86 | 10.16 | 500 |
| 18 | 77.34 | 38.64 | 500 |
| 19 | 64.24 | 25.54 | 500 |
| 20 | 51.49 | 12.79 | 500 |
| 21 | 40.97 | 2.27 | 500 |
| 22 | 37.08 | −1.62 | 0 |
| 23 | 35.29 | −3.41 | 0 |
| 24 | 35.83 | −2.87 | 0 |

Breakdown of the value:

| Item | Calculation | $ |
|---|---|---:|
| HE7-HE8, 500 MW | $500\times(15.90+11.88)$ | 13,890 |
| HE9-HE15, 200 MW | 200 × sum of hourly margins | −9,052 |
| HE16-HE21, 500 MW | 500 × sum of hourly margins | 45,215 |
| No-load, 15 hours | $15\times450$ | −6,750 |
| One start | | −18,000 |
| **Total** | | **25,303** |

Why the decisions come out this way:

| Schedule | Value $ | Why |
|---|---:|---|
| Frictionless, 500 MW in 8 positive hours | 59,105 | Physically impossible |
| Block intrinsic, HE7-HE22 average margin 4.46 dollars | 35,665 | Off-peak average −5.49 dollars, block does not run |
| Morning only, HE7-HE10 | −9,226 | Cannot recover the start on its own |
| Two separate runs, HE7-HE10 and HE16-HE21 | 15,289 | Two starts |
| Evening only, HE16-HE21 | 24,515 | One start, no morning |
| **One run, HE7-HE21** | **25,303** | Optimal |

Friction takes 57.19 percent of the naive value. The morning loses money on its own, but if the start is already being paid for the evening, adding it pays. The optimum beats the evening schedule by only **788 dollars**: $13,890-9,052-9\times450$. Both schedules use one start, so this gap does not depend on the start cost. With a 40,000-dollar start the schedule stays the same and the value becomes 3,303 dollars.

The gap is very sensitive to gas. HE7-HE15 produces 2,400 MWh, and each dollar of gas is worth $2,400\times7=16,800$ dollars. Against a fixed HE16-HE21 evening run, the breakeven increase is $788/16,800=$ 0.047 dollars/MMBtu. The real switch comes sooner, because the evening run changes too. As gas rises, HE16 stops covering its 450-dollar no-load, so the rival schedule becomes HE17-HE21, worth 24,450 dollars at gas of 5.10. The gap to it is 853 dollars and 2,900 MWh, so the breakeven is $853/(2,900\times7)=$ 0.042 dollars/MMBtu. Re-solving the MILP confirms it. At gas of 5.14 dollars the schedule stays the same and the value is 23,791 dollars. At 5.15 dollars the start moves to HE17 and the value is 23,575 dollars. HE16's margin is then 0.68, and $500\times0.68=340$ dollars does not cover the no-load.

The bridge calculation: the minimum run keeps the morning run on through HE10. The HE11-HE15 bridge costs 5,736 dollars of minimum-load loss plus 2,250 dollars of no-load, 7,986 dollars in total. A second start costs 18,000 dollars. The bridge is 10,014 dollars cheaper.

The make-whole floor: suppose offers equal cost and the ISO commits the plant only for HE7-HE10. Total offers would be 73,980 dollars and revenue 64,754 dollars. The formula's credit is 9,226 dollars, exactly the morning run's loss. In this run chosen by the ISO, the plant does not lose money. This row is illustrative.

Check: every one-run and two-run schedule was counted one by one, without the MILP. The result is the same: 25,303 dollars and HE7-HE21.

**Part C, illustrative: extrinsic with Kirk.** A near-the-money peak block in a shoulder month. $F_1=34$, gas 3.90, heat rate 7.0, $V=3$, $\sigma_1=60\%$, $\sigma_2=50\%$, $\rho=0.60$, $T=0.5$, $r=4\%$.

1. $F_2=7\times3.90=27.30$. $F_2+V=30.30$.
2. $a=27.30/30.30=0.9010$. $\sigma_2a=0.4505$.
3. $\sigma^2=0.36-2(0.6)(0.6)(0.4505)+0.4505^2=0.2386$, $\sigma=0.4885$, $\sigma\sqrt T=0.3454$.
4. $\ln(34/30.30)=0.1152$. $d_1=0.5063$, $d_2=0.1609$. $N(d_1)=0.6937$, $N(d_2)=0.5639$.
5. Bracket: $23.5846-17.0863=6.4983$. Discount $e^{-0.02}=0.9802$.
6. $C=$ **6.37 dollars/MWh**. Numerical integration over the two lognormal prices, without Kirk's shortcut, gives 6.3710 dollars. Kirk gives 6.3696.
7. Block intrinsic is $34-27.30-3=3.70$ dollars; its present value is 3.63 dollars.
8. $V^{E}=6.3696-3.6267=$ **2.74 dollars/MWh**. On an undiscounted basis, $6.4983-3.70=2.80$ dollars. 43 percent of the value is extrinsic.
9. For 500 MW and 352 hours: $6.3696\times500\times352=$ 1,121,056 dollars, or 2.24 dollars/kW-month. Of this, 638,305 dollars is intrinsic and 482,751 dollars extrinsic.

The 2.24 dollars covers only the peak block. It does not include off-peak, so it cannot be compared directly with the 9-dollar fee paid for the whole month.

Extrinsic is largest when the spread is near zero. Only $F_1$ changes:

| $F_1$ $/MWh | $C$ | Intrinsic, present value | Extrinsic |
|---:|---:|---:|---:|
| 26 | 2.04 | 0.00 | 2.04 |
| 30 | 3.91 | 0.00 | 3.91 |
| 34 | 6.37 | 3.63 | 2.74 |
| 42 | 12.57 | 11.47 | 1.11 |
| 68 | 37.00 | 36.95 | 0.05 |

In Part A's peak block, gas at 3.55 dollars gives $F_2=24.85$. With the same volatilities, $C=$ 39.38 dollars, present-value intrinsic 39.35 dollars, and extrinsic 0.02 dollars/MWh. So summer and winter blocks carry the intrinsic, and shoulder months carry the extrinsic.

Input sensitivity, for $F_1=34$:

| Input changed | $\sigma$ | $C$ |
|---|---:|---:|
| Base case | 0.4885 | 6.37 |
| $\rho=0.3$ | 0.6331 | 7.58 |
| $\rho=0.9$ | 0.2764 | 4.68 |
| $\sigma_1=80\%$ | 0.6407 | 7.64 |
| $T=0.25$ | 0.4885 | 5.26 |
| $T=1$ | 0.4885 | 7.90 |

**Part D, a real benchmark.** For a new combined cycle, the PJM IMM gives a theoretical January-September 2026 energy net revenue of 170,882 dollars/MW in AEP and 253,853 dollars/MW in APS (Q3 report, Table 7-6). Divided by nine months and converted to kW, that is 18.99 and 28.21 dollars/kW-month. For 500 MW, the AEP figure comes to 85.44 million dollars. The IMM labels these as theoretical. They include start costs and a four-hour minimum run, and exclude capacity revenue. The 9-dollar fee, by contrast, is an assumption, because there is no public price series for tolls.

**Part E, illustrative: a toll can also lose money.** A 100 MW battery at an assumed 9 dollars/kW-month. The owner receives 10.8 million dollars a year. If merchant revenue is 70 dollars/kW-year, the toller collects 7 million dollars, pays 10.8 million dollars and loses 3.8 million dollars. The owner's revenue does not change.
:::

## Lab

Set the price first to 68, then to 42, leave G at 3.10, Bg at 0.45, HR at 7, V at 3 and carbon at 0, and find the margins of 40.15 and 14.15. Then raise gas and watch for the point where the off-peak margin crosses zero.

{{lab:spark-spread}}

## Where you see it in the data

::: veri
**Toll prices.** No ISO or exchange source for them was found. Terms are private, and Modo describes ERCOT toll terms as "largely unknown". Some prices can be read from company filings, which is how Modo priced its California contracts. Otherwise you calculate the value from the inputs.

**Real hourly prices.** In MISO, `YYYYMMDD_da_expost_lmp.csv`. Rows are `Node, Type, Value`, followed by `HE 1` through `HE 24`. The `Value` column reads `LMP`, `MCC` or `MLC`. The row in the example is `INDIANA.HUB`, `Hub`, `LMP`. Hours are EST. PJM hourly prices are in Data Miner 2.

**Power forwards.** ICE's Report Center lists end-of-day futures reports for its US energy contracts (report 142) and sells CSV packages by subscription. Nodal Exchange posts an End-of-Day Futures Report with settlement prices behind a CAPTCHA. Neither report was opened for this lesson. For next-day prices, EIA posts `ice_electric-2026.xlsx`. Its fields include `Price hub`, `Trade date`, `Delivery start date`, `Delivery end date`, `Wtd avg price $/MWh`, `Daily volume MWh`. This file holds next-day trades, not monthly forwards. Its hubs include PJM WH Real Time Peak and Indiana Hub RT Peak. EIA's page lists ERCOT North, but the 2026 file has no rows for it (read 2026-12-28).

**Gas forwards.** No real gas forward price was used in this lesson. The gas inputs are illustrative.

**Heat rates and plant parameters.** Fleet average: EIA Electric Power Annual Table 8.2. The 2025 values are 7,535 Btu/kWh for combined cycle and 10,975 for gas turbines. By plant, EIA-923 gives fuel burned and generation, so you can compute an operating heat rate. EIA withholds the tested heat rates reported on Form EIA-860. Start and no-load offers are public with a delay and without the plant's name. ISO-NE's `hbdayaheadenergyoffer` file has `No Load Price` and cold, intermediate and hot startup prices. PJM posts offer data about four months later (`energy_market_offers`).

**Volatility.** No free source of implied volatility was found. It can be derived from option settlement prices. ICE (report 143) and Nodal list end-of-day options reports; they were not opened here.

**Realized margins.** PJM IMM State of the Market, Section 7, Table 7-6: theoretical net revenue of a new combined cycle, by zone.
:::
