---
id: vadeli-urunler
track: ftr
title: "Forward products: 5x16, monthly futures and options"
minutes: 30
status: taslak
as_of: 2026-11-01
updated: 2026-11-04
labs: []
source_metadata_lang: tr
sources:
  - title: "ICE PMI, PJM Western Hub Real-Time Peak Mini Fixed Price Future (2026-11-01'de okundu)"
    url: "https://www.ice.com/products/6590369"
    section: "Contract Size, Listing Cycle, Last Trading Day, Final Settlement, Reference Price, peak saatleri; kurallar Chapter 18"
  - title: "ICE OPJ, PJM Western Hub Real-Time Off-Peak"
    url: "https://www.ice.com/products/6590424"
    section: "Off-peak saatleri ve ortalama metni, 86 aya kadar listeleme"
  - title: "ICE PJC, PJM Western Hub Day-Ahead Peak"
    url: "https://www.ice.com/products/6590366"
    section: "DA LMP endeksi, 50 aya kadar listeleme"
  - title: "ICE PDQ, Daily Look Back"
    url: "https://www.ice.com/api/productguide/spec/6590473/pdf"
    section: "Spesifikasyon PDF, 2026-11-01 tarihli, 800 MWh"
  - title: "ICE ERN, ERCOT North 345kV Real-Time Peak"
    url: "https://www.ice.com/products/6590337"
    section: "SPP endeksi, HE07-22 CPT, altıncı clearing iş günü ödeme"
  - title: "ICE ADR, AEP Dayton Day-Ahead Energy + Congestion"
    url: "https://www.ice.com/products/81935217"
    section: "Endeks tanımı, son işlem günü"
  - title: "ICE option on PMI (2026-11-01'de okundu)"
    url: "https://www.ice.com/products/6590526"
    section: "Settlement, Option Style, Last Trading Day, strike aralıkları"
  - title: "ICE PJG, PJM Western Hub Real-Time Peak Average Price Option"
    url: "https://www.ice.com/products/65898926"
    section: "Option Style European, Automatic Only, RT peak LMP ortalaması"
  - title: "ICE ürün listesi"
    url: "https://www.ice.com/api/productguide/info/codes/all/csv"
    section: "PW2, PW8, PJJ, PJW, PMJ, TB4, ERCOT ancillary futures, tarihsiz liste"
  - title: "PJM Manual 06: Financial Transmission Rights, Rev. 35 (yürürlük 2026-09-24)"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf"
    section: "§6.1, on-peak penceresi"
  - title: "MISO BPM-004: FTR and ARR"
    url: "https://cdn.misoenergy.org/BPM-004%20FTR%20and%20ARR49548.zip"
    section: "§4.10.8.1(c), NERC tatil listesi, Pazar kuralı, HE07-22 EST"
  - title: "ISO-NE Market Rule 1"
    url: "https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf"
    section: "III.7.3.4, on-peak HE08-23"
  - title: "PJM Hub Definitions"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/energy/lmp-model-info/lmp-hub-definitions.xlsx"
    section: "WESTERN HUB, 89 bus, faktör toplamı"
  - title: "PJM Data Miner 2 API Guide"
    url: "https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf"
    section: "rt_hrl_lmps, da_hrl_lmps, agg_definitions"
  - title: "gridstatus pjm.py"
    url: "https://github.com/gridstatus/gridstatus/blob/main/gridstatus/pjm.py"
    section: "total_lmp_da, system_energy_price_da, congestion_price_da, marginal_loss_price_da alan adları"
  - title: "EIA Wholesale Electricity and Natural Gas Market Data"
    url: "https://www.eia.gov/electricity/wholesale/"
    section: "ice_electric-2026.xlsx, iki haftada bir, teslimat 2026-10-28 satırı"
  - title: "CFTC Commitments of Traders, Disaggregated Futures Only"
    url: "https://publicreporting.cftc.gov/resource/72hh-3qpy.json"
    section: "Rapor tarihi 2026-10-27, open_interest_all, contract_units"
  - title: "Nodal Exchange power"
    url: "https://www.nodalexchange.com/products/power/"
    section: "Hub, zone, node; saatlik kontratlar; aylık ve takvim yılı opsiyonları"
  - title: "CME PJM Western Hub Peak Calendar-Month Real-Time LMP"
    url: "https://cmegroup.com/markets/energy/electricity/pjm-western-hub-peak-calendar-month-real-time-lmp.contractSpecs.html"
    section: "L1, yalnızca arama özetinden, sayfa 403 döndü"
  - title: "NYMEX Rulebook Chapter 1177"
    url: "https://www.cmegroup.com/rulebook/NYMEX/11/1177.pdf"
    section: "L1 opsiyonu, yalnızca arama özetinden"
quiz:
  - q: "In November 2026, peak is 60 dollars and off-peak is 40 dollars. There are 320 peak hours and 401 off-peak hours. What is the ATC price?"
    choices: ["50.000 dollars", "48.889 dollars", "48.877 dollars", "51.123 dollars"]
    answer: 2
    why: "ATC is weighted by hours: (60 × 320 + 40 × 401) / 721 = 48.877 dollars. 50 dollars is the simple average and misses the extra off-peak hours. 48.889 dollars counts the month as 720 hours and forgets the hour added when clocks fall back on November 1. 51.123 dollars swaps the two hour counts."
  - q: "You went long 5 lots of March 2027 PMI at 60.00 dollars. Final settlement came in at 57.50 dollars. What is the profit or loss?"
    choices: ["−200 dollars", "−4,400 dollars", "−4,600 dollars", "+4,600 dollars"]
    answer: 2
    why: "March 2027 has 23 peak days, so one lot is 368 MWh. 5 × 368 × (57.50 − 60.00) = −4,600 dollars. −4,400 dollars uses December's 352 hours, but the lot size changes every month. −200 dollars takes a lot to be 16 MWh."
  - q: "In December 2026, the weekday off-peak average is 50 dollars and the weekend and holiday average is 30 dollars, over 22 and 9 days, or 176 and 216 hours. A buyer hedges its off-peak load with one OPJ lot. Assume OPJ is read as an equal-day-weighted average. What is the gap?"
    choices: ["No gap, both average the same hours", "OPJ settles 5.21 dollars/MWh above the physical cost, so the lot pays 2,043.87 dollars too much", "OPJ settles 5.21 dollars/MWh below the physical cost, so the lot pays 2,043.87 dollars too little", "OPJ settles 1.56 dollars/MWh higher"]
    answer: 1
    why: "Day-weighted: (22 × 50 + 9 × 30) / 31 = 44.19 dollars. Hour-weighted: (176 × 50 + 216 × 30) / 392 = 38.98 dollars. The gap is 5.21 dollars, or 2,043.87 dollars over 392 MWh. The direction depends on which block the cheap days fall in: here the cheap weekend hours weigh more in the physical cost. That is why off-peak basis does not run in one direction only."
  - q: "You bought a PMI call with a 75 dollar strike and paid a premium of 2,056.17 dollars for one December lot. At expiry the future is at 80 dollars. You exercised, did not sell, and carried the position to month end. Final settlement is 70 dollars. The lot is 352 MWh. What is the total result?"
    choices: ["−2,056.17 dollars, because the loss is capped at the premium", "−296.17 dollars", "−3,816.17 dollars", "+1,760.00 dollars"]
    answer: 2
    why: "Exercise turns the option into a long future at 75 dollars. From then on the loss is no longer capped at the premium. 352 × (70 − 75) − 2,056.17 = −3,816.17 dollars. The premium caps the loss only if you do not exercise. −296.17 dollars is what you would have had by closing the future at 80 dollars at expiry. An average price option has no such stage, because it settles directly on the month's average."
  - q: "In the example, the APO is worth 8.92 dollars and the monthly option 5.84 dollars. Priced with the same 45% daily volatility, the APO comes to 6.04 dollars. What does this show?"
    choices: ["By its structure, the APO costs about 3 dollars more than the monthly option", "Of the 3.08 dollar gap, 2.88 dollars comes from the 60% assumption and only 0.20 dollars from structure", "Averaging raises volatility, which is why the APO is expensive", "The gap is moment-matching error"]
    answer: 1
    why: "At the same volatility, averaging lowers value: at 45%, Black-76 at the last fixing date gives 6.48 dollars and the APO 6.04 dollars. The APO is still worth a little more, because its term is 0.58 years against the monthly option's 0.50 years. The bulk of the gap comes from assuming higher volatility in the delivery month. Moment matching stays within Monte Carlo's sampling error."
---

In the US, a forward power product is a cash-settled contract on the average of a hub's published hourly LMPs over a set block of hours. Nobody delivers electricity. A "1 MW" contract is 1 MW times that month's block hours, so it is a different number of MWh every month. The hub, day-ahead or real-time, the block and the term define a contract. Retailers, generators and traders hedge price risk with these contracts, and the forward curve comes out of their trades. One number shows the scale of liquidity: in CFTC data for 2026-10-27, PJM Western Hub RT Peak Mini appears as the largest electricity market, with open interest of 402,808 contracts. So the first job is to count hours correctly. The hour count is the only thing that turns a price into dollars.

## How it works

Four choices define a contract.

| Choice | Example | What it sets |
|---|---|---|
| Hub | PJM Western Hub, ERCOT North 345kV | Which published price is averaged |
| Index | RT (real-time) or DA (day-ahead) LMP | Which settlement price it is tied to |
| Block | 5x16, 2x16, 7x8, 7x24 | Which hours count |
| Term | Month, day, year | Which dates count |

A **hub** is a basket of buses weighted by fixed factors. PJM Western Hub has 89 buses. The calculation is in the lesson [Hub, zonal and hourly prices](#ders-hub-bolge-fiyati).

**Block** names give the days and the hours per day. HE (hour ending) is the moment the hour ends: HE08 is the hour from 07:00 to 08:00.

| Block | Hours (PJM) | Also called |
|---|---|---|
| 5x16 | Monday to Friday HE08-HE23, excluding NERC holidays | On-peak, peak |
| 2x16 | Weekends and NERC holidays HE08-HE23 | Weekend on-peak |
| 7x8 | Every day HE01-HE07 and HE24 | Daily off-peak |
| Off-peak | 2x16 plus 7x8 | Used by ICE OPJ |
| 7x24 | All hours | ATC, around the clock |

There are six **NERC holidays**: New Year's, Memorial Day, Fourth of July, Labor Day, Thanksgiving and Christmas. A holiday that falls on a Sunday moves to Monday. Clock changes always fall on a Sunday, so they never change a peak hour. The added or lost hour goes to the off-peak block.

The block follows the hub's local clock. The same word "peak" means different hours in different places.

| Hub or product | Peak window | Source |
|---|---|---|
| PJM Western Hub, ICE | HE08-HE23 EPT | ICE PMI |
| PJM FTR on-peak | Same window | PJM M06 §6.1 |
| ERCOT North 345kV, ICE | HE07-HE22 CPT, on the SPP (settlement point price) | ICE ERN |
| MISO FTR peak | HE07-HE22 EST, no daylight saving | MISO BPM-004 |
| ISO-NE FTR on-peak | HE08-HE23 | MR1 III.7.3.4 |

Settlement runs in three steps.

1. **Trade.** You go long or short at a price, say \$66.25. No money changes hands.
2. **Daily margin.** The clearing house marks the future to the new price every day. If the price rises, the long gains and the short pays. This is called variation margin.
3. **Final settlement.** The last trading day of ICE PMI is the last business day of the delivery month, because the index builds up over the month. The final price is the average of the month's hourly RT peak LMPs. Payment is two clearing business days after the last trading day. These dates come from ICE's page as read on 2026-11-01.

The product family is broad. The main differences are the index and the lot size.

| Contract | Index | Size | Note |
|---|---|---|---|
| ICE PMI, PJM WH RT Peak | RT LMP | 1 MW × peak hours | Listed up to 110 months |
| ICE PJC, PJM WH DA Peak | DA LMP | 1 MW × peak hours | Listed up to 50 months |
| ICE OPJ, PJM WH RT Off-Peak | RT LMP, averaged by day first | 1 MW × off-peak hours | Listed up to 86 months |
| ICE PMJ | RT LMP | 50 MW | Large lot |
| ICE PDQ, Daily Look Back | Peak hours of one day | 800 MWh | 50 MW × 16 hours |
| ICE ERN, ERCOT North RT Peak | SPP | 1 MW × peak hours | Paid on the sixth clearing business day |
| ICE ADR, AEP Dayton Energy + Congestion | Western Hub DA energy + AEP Dayton DA congestion | 1 MW | Last trade before the contract period starts. 12 similar contracts listed |
| CME L1, PJM WH Peak Calendar-Month | RT LMP | 5 MW = 80 MWh per peak day | Clears in multiples of peak days. Source is a search summary only |
| Nodal Exchange | Hub, zone, node | Specifications not read | Monthly, daily, hourly. Hourly contracts at 7 locations across PJM and ERCOT hubs |

ICE also lists finer shapes: 2x16 (PW2), 7x8 (PW8), 7x HE1000-1700 (PJJ) and 7x HE1800-2200 (PJW) at Western Hub, and TB4 and hour-window products at ERCOT Houston. HE1000-1700 lines up with solar hours, and HE1800-2200 with the evening ramp. The ICE list also carries ERCOT ancillary futures, such as `ERCOT Contingency Reserve Service Future`. The list has no dates, so we cannot tell when these products were added. They are listed as of 2026-11-01.

Energy + Congestion contracts such as ADR are the listed cousins of an FTR. Long ADR and short a Western Hub DA future isolates the congestion difference with no auction and no funding risk. What remains beside it is Western Hub's loss component and any energy difference. This pairing is an interpretation and has not been priced. For the FTR side, see the lesson [FTRs: contracts on congestion price differences](#ders-ftr-temelleri).

Options are written on three different risks. The names are similar, the payoffs are not.

| Type | Underlying | Style and expiry | What it sees |
|---|---|---|---|
| Monthly option (ICE, on PMI) | The same month's future | American. Two business days before the first day of the delivery month, 14:30 EPT | Only the forward price before delivery |
| Average price option, APO (ICE PJG) | The month's average RT peak LMP | European, automatic | The realized price in the delivery month |
| Daily, daily look-back, weekly | A day or a week | On ICE's list | Contract terms not read |

Exercising a monthly option brings no cash. It hands you a future at the strike, and that future's price risk stays with you until month end. ICE lists at least ten strikes in 1 dollar steps, and user-defined strikes in 0.05 dollar steps. On the CME side, the L1 option (Chapter 1177) turns into one future per peak day, and APOs are in Chapter 1392. Both facts come from a search summary; the CME pages did not open. Nodal Exchange lists monthly options at eight locations and calendar-year options at PJM Western Hub, AEP-Dayton and NYISO West.

## Calculation

### Hour counts and block prices

No tariff defines these hours as a "payment". The hour count is the multiplier that turns a price into dollars.

::: formul
$$H^{on}_m=16\times N^{wd}_m,\qquad H^{tot}_m=24\times D_m+\Delta^{DST}_m,\qquad H^{off}_m=H^{tot}_m-H^{on}_m$$

$$F^{ATC}_m=\frac{F^{on}_m\,H^{on}_m+F^{off}_m\,H^{off}_m}{H^{tot}_m}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $H^{on}_m$ | Peak hours in month $m$ | hours | ICE PMI, MISO BPM-004 §4.10.8.1(c) |
| $H^{off}_m$ | Off-peak hours | hours | ICE OPJ |
| $H^{tot}_m$ | Total hours in the month | hours | Calendar |
| $N^{wd}_m$ | Weekdays that are not NERC holidays | days | ICE PMI |
| $D_m$ | Calendar days | days | Calendar |
| $\Delta^{DST}_m$ | +1 in the fall-back month, −1 in the spring-forward month, 0 otherwise | hours | Calendar |
| $F^{on}_m$, $F^{off}_m$ | Block forward price | \$/MWh | Market |
| $F^{ATC}_m$ | Around-the-clock price | \$/MWh | Derived |

ATC is an average, but weighted by hours. It is not a simple average.

### Final settlement and profit

::: formul
$$FSP^{on}_m=\frac{1}{N^{wd}_m}\sum_{d}\frac{1}{16}\sum_{h=8}^{23}LMP_{d,h}$$

$$FSP^{off}_m=\frac{1}{D_m}\sum_{d}\frac{1}{n_d}\sum_{h\in\text{off}(d)}LMP_{d,h}$$

$$\Pi=L\times c\times H^{b}_m\times\left(FSP_m-F_0\right)$$

$$VM_t=L\times c\times H^{b}_m\times\left(F_t-F_{t-1}\right),\qquad \sum_{t}VM_t=\Pi$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $FSP_m$ | Final settlement price | \$/MWh | ICE PMI, "Average of Reference Price A Prices" |
| $LMP_{d,h}$ | Hub LMP on day $d$, hour $h$ | \$/MWh | PJM, ICE Reference Price |
| $n_d$ | Off-peak hours in the day: 8 on a weekday, 24 on a weekend or holiday | hours | ICE OPJ, our reading |
| $\Pi$ | Total profit or loss. This sign for a long, the opposite for a short | \$ | Derived |
| $L$ | Number of lots | lots | Trade |
| $c$ | Contract size, 1 on ICE PMI, 50 on PMJ | MW | ICE PMI, product list |
| $H^{b}_m$ | Block hours | hours | Formula above |
| $F_0$ | Trade price | \$/MWh | Trade |
| $F_t$ | Settlement price on day $t$. On the last day it is the $FSP$ | \$/MWh | ICE |
| $VM_t$ | Daily variation margin | \$ | Clearing |

For peak, the two-level average equals a single hourly average, because every day has 16 hours. For off-peak it does not, because a day has 8 or 24 hours. The $VM$ sum equals $\Pi$, because the daily prices in between cancel out.

CME's design differs. On L1 the lot is 5 MW, or 80 MWh per peak day. The number of lots for a month is a multiple of peak days, and before delivery the position converts into daily futures. On ERCOT ERN the hour window is HE07-HE22, so the formula's sum runs from $h=7$ to 22, and the price is the SPP.

The index of an Energy + Congestion contract is not a hub LMP:

::: formul
$$Index^{ADR}_{h}=E^{DA}_{\text{Western Hub},h}+C^{DA}_{\text{AEP Dayton},h}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $E^{DA}$ | Energy component of the DA LMP | \$/MWh | ICE ADR |
| $C^{DA}$ | Congestion component of the DA LMP | \$/MWh | ICE ADR |

This index has no loss component.

### Monthly option: Black-76

::: formul
$$c=e^{-rT}\left[F\,N(d_1)-K\,N(d_2)\right],\qquad p=c-e^{-rT}(F-K)$$

$$d_1=\frac{\ln(F/K)+\tfrac12\sigma^2T}{\sigma\sqrt T},\qquad d_2=d_1-\sigma\sqrt T$$

$$\text{Premium}=L\times \text{MW}_{\text{contract}}\times H^{b}_m\times c\quad(\$)$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $c$, $p$ | Call and put value | \$/MWh | Black-76 |
| $F$ | Underlying future price | \$/MWh | Market |
| $K$ | Strike | \$/MWh | ICE option PMI |
| $T$ | Time left to option expiry | years | ICE option PMI, Last Trading Day |
| $\sigma$ | The option's implied volatility | annual, fraction | Market |
| $r$ | Discount rate | annual, fraction | Market |
| $N(\cdot)$ | Standard normal cumulative distribution | number | Mathematics |

Black-76 is a pricing model, not a tariff rule. ICE's option is American, while the formula is European. The Example section measures the difference. We did not open and read the formula from a source. The results were checked with independent code and a binomial tree.

### Average price option: moment matching

The payoff depends on an average, and an average of lognormal variables is not lognormal. So there is no closed-form formula. The practical route is to match the first two moments of the average and give Black-76 a single volatility. This is a Turnbull-Wakeman-style approach. Here $F$ is held flat through the month.

::: formul
$$\text{Payoff}=\max\left(\frac1n\sum_{i=1}^{n}S_{t_i}-K,\ 0\right)$$

$$E[A^2]=\frac{F^2}{n^2}\sum_{i=1}^{n}\sum_{j=1}^{n}e^{\sigma_d^2\min(t_i,t_j)},\qquad \sigma_A^2=\frac{1}{t_n}\ln\frac{E[A^2]}{F^2}$$

$$APO=e^{-rt_n}\left[F\,N(d_1)-K\,N(d_2)\right],\quad d_1=\frac{\ln(F/K)+\tfrac12\sigma_A^2t_n}{\sigma_A\sqrt{t_n}},\quad d_2=d_1-\sigma_A\sqrt{t_n}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $n$ | Pricing days in the month | days | ICE PJG |
| $t_i$ | Time to the $i$-th daily fixing, $t_n$ the last | years | ICE PJG |
| $S_{t_i}$ | Block price on day $i$ | \$/MWh | ICE PJG |
| $A$ | Average of these prices | \$/MWh | ICE PJG |
| $\sigma_d$ | Annual volatility of the daily price | fraction | Input |
| $\sigma_A$ | Matched volatility of the average | fraction | Calculated |

::: dikkat
A lot is not the same size every month. In 2027 a PMI lot ranges from 320 MWh to 368 MWh, a swing of 15%. Hedge in MWh, not in lots, and recompute the lot count month by month.

The hedge's index has to match your physical position. If you hedge a load that pays in RT with a DA contract, the DA-RT spread stays open. [Virtual bids](#ders-sanal-islemler) trade that spread. A hub contract also does not fully cover load at a node; see the lesson [Hub-to-node basis risk](#ders-baz-riski).

The off-peak average may not be weighted by hours. Our reading of the OPJ text is equal weight per day, while a physical off-peak position is weighted by hours. We have not seen a worked example from ICE, so this reading is an inference. Test it against actual ICE settlements before you rely on it.
:::

## Example

::: ornek
All prices are illustrative. Hour counts were computed from the calendar. The numbers were produced in Python.

**A. Hours.** December 2026 has 23 weekdays. Christmas falls on a Friday, so $N^{wd}=22$. $H^{on}=22\times16=352$, $H^{tot}=31\times24=744$, $H^{off}=744-352=392$.

| Month | Peak days | Other days | Peak hours | Off-peak hours | Total |
|---|---:|---:|---:|---:|---:|
| November 2026 | 20 | 10 | 320 | 401 | 721 |
| December 2026 | 22 | 9 | 352 | 392 | 744 |
| January 2027 | 20 | 11 | 320 | 424 | 744 |
| March 2027 | 23 | 8 | 368 | 375 | 743 |
| July 2027 | 21 | 10 | 336 | 408 | 744 |

In November, Thanksgiving takes away one day, and falling back on Sunday, November 1 adds one hour to off-peak. In March 2027, clocks spring forward on Sunday, March 14, which takes one hour from off-peak. In July 2027, July 4 is a Sunday, so the holiday moves to Monday, July 5.

The 2026/27 planning year: 256 days × 16 = 4,096 hours of 5x16, 109 days × 16 = 1,744 hours of 2x16, 365 × 8 = 2,920 hours of 7x8. Total 8,760.

**B. ATC.** Peak \$68, off-peak \$42.

$$F^{ATC}=\frac{68\times352+42\times392}{744}=\frac{23{,}936+16{,}464}{744}=\frac{40{,}400}{744}=54.30$$

The result is **\$54.30/MWh**. A simple average would be \$55.00, or \$0.70 too high. Off-peak has more hours.

**C. Lot.** One lot of December PMI is $1\times352=352$ MWh. At \$68 it is worth \$23,936. At the same price, a November 2026 lot is worth \$21,760 and a March 2027 lot \$25,024.

Covering 50 MW of December peak takes 17,600 MWh. That is 50 PMI lots, 1 PMJ lot, or $17{,}600/80=220$ CME-style peak-day lots.

**D. Profit and daily margin.** Long 10 lots of December PMI at \$66.25. Volume is $10\times1\times352=3{,}520$ MWh. Final settlement is \$71.40.

$$\Pi=3{,}520\times(71.40-66.25)=18{,}128$$

Profit is **\$18,128**. The money does not arrive in one payment. Here is a shortened four-day illustrative path:

| End of day | $F_t$ | $F_t-F_{t-1}$ | $VM_t$ |
|---|---:|---:|---:|
| 1 | 67.10 | +0.85 | +\$2,992 |
| 2 | 65.80 | −1.30 | −\$4,576 |
| 3 | 69.00 | +3.20 | +\$11,264 |
| 4, final | 71.40 | +2.40 | +\$8,448 |
| Total | | +5.15 | +\$18,128 |

On day 2 you pay \$4,576. Even when the hedge ends in profit, it needs cash along the way.

**E. Locking in the price.** The same 10 lots hedge a 3,520 MWh load. The load is flat and basis is assumed to be zero.

| Final settlement | Spot cost | Hedge result | Net cost | \$/MWh |
|---|---:|---:|---:|---:|
| \$71.40 | \$251,328 | +\$18,128 | \$233,200 | 66.25 |
| \$58.00 | \$204,160 | −\$29,040 | \$233,200 | 66.25 |

Whatever the price does, the cost stays at \$66.25.

**F. The off-peak average.** Weekday off-peak averages \$30 over 22 days. Weekends and holidays average \$36 over 9 days.

- Equal day weights: $(22\times30+9\times36)/31=984/31=31.74$
- Hour-weighted: $(176\times30+216\times36)/392=13{,}056/392=33.31$

The gap is \$1.56/MWh, or **\$613.16** on one 392 MWh lot. If our reading is right, this is the OPJ hedge's own basis.

**G. Energy + Congestion.** In one hour the DA energy component is \$40.00, AEP Dayton congestion \$3.20 and its losses −\$0.90. The energy component is taken as equal at the two points. The AEP Dayton LMP is \$42.30, and the contract index is \$43.20. The \$0.90 difference is outside the hedge.

**H. Black-76, monthly call.** $F=68$, $K=75$, $\sigma=0.45$, $T=0.5$, $r=0.04$.

1. $\ln(68/75)=-0.09798$
2. $\tfrac12\sigma^2T=0.050625$ and $\sigma\sqrt T=0.31820$
3. $d_1=(-0.09798+0.050625)/0.31820=-0.1488$
4. $d_2=-0.1488-0.3182=-0.4670$
5. $N(d_1)=0.44085$, $N(d_2)=0.32024$
6. $68\times0.44085=29.978$, $75\times0.32024=24.018$, difference $5.959$
7. $e^{-rT}=0.98020$, so $c=0.98020\times5.959=5.84$

The call is **\$5.84/MWh**, or **\$2,056.17** on one December lot. Put-call parity gives the put at \$12.70/MWh. The put formula applied directly gives the same result.

The breakeven future price at expiry is $75+5.84=80.84$. If the future is at \$80, exercise brings in $5\times352$, or \$1,760, which leaves −\$296.17 after the premium. If you exercise and keep the future, the loss is no longer capped at the premium.

How much is early exercise worth? A 2,000-step binomial tree gives \$5.859 for the American call, \$0.017 (0.30%) above the European value. For the put the gap is \$0.060. With these inputs, Black-76 is a good first number.

**I. APO.** Same $F$ and $K$, $n=22$, $\sigma_d=0.60$. Fixings are evenly spaced from $t_1=0.5000$ years to $t_{22}=0.5822$ years.

1. $E[A^2]=5{,}589.70$, so $E[A^2]/F^2=1.20885$
2. $\sigma_A^2=\ln(1.20885)/0.5822=0.18967/0.5822$, so $\sigma_A=0.5708$
3. $\sigma_A\sqrt{t_n}=0.4355$, $d_1=-0.0072$, $d_2=-0.4427$
4. $N(d_1)=0.49712$, $N(d_2)=0.32898$, $e^{-rt_n}=0.97698$
5. $APO=0.97698\times(68\times0.49712-75\times0.32898)=8.92$

The value is **\$8.92/MWh**, or \$3,139.95 on one lot. Monte Carlo agrees: \$8.85 with 200,000 paths, and \$8.965 (standard error \$0.046) in an independent run. Both are within sampling error of \$8.92.

**J. Where does the gap come from?** The APO is \$8.92 and the monthly option \$5.84, a gap of \$3.08. But the two numbers use different volatilities.

| Value | \$/MWh |
|---|---:|
| Monthly option, 45%, $T=0.5$ | 5.84 |
| Same volatility, $T=0.5822$, no averaging | 6.48 |
| APO, $\sigma_d$ 45% | 6.04 |
| APO, $\sigma_d$ 60% | 8.92 |

Structure accounts for only \$0.20 of the gap: the longer term adds \$0.64 and averaging takes away \$0.44. The remaining \$2.88 comes from the 60% assumption. The APO is expensive because it carries the price swings of the delivery month. The monthly option expires before delivery and never sees them. Here 60% is an assumption, not a measured number.
:::

For a sense of real scale, look at EIA's ICE file. PJM WH Real Time Peak, delivery 2026-10-28: high \$65.00, low \$63.00, weighted average \$63.91, 37,600 MWh, 46 trades, 21 counterparties. 37,600 MWh equals 47 blocks of 800 MWh.

## Where to find it in the data

::: veri
| What | System | Report or feed | Field |
|---|---|---|---|
| Contract terms | ICE | Product page, for example PMI 6590369 | Contract Size, Last Trading Day, Final Settlement, Reference Price |
| Screen name | ICE | `Peak Futures (1 MW)` | `PJM WH RT` |
| FSP inputs, hourly | PJM Data Miner 2 | `rt_hrl_lmps`, `da_hrl_lmps`, Western Hub pnode | `total_lmp_da` and its RT counterpart; `system_energy_price_da`, `congestion_price_da`, `marginal_loss_price_da` |
| Hub definition | PJM | Hub Definitions, `agg_definitions` | `bus_pnode_factor` |
| Daily bilateral trades | EIA | `ice_electric-2026.xlsx`, every two weeks | `Price hub`, `Wtd avg price $/MWh`, `Daily volume MWh`, `Number of trades`, `Number of counterparties` |
| Open interest | CFTC | `72hh-3qpy`, Tuesday data, Friday release | `market_and_exchange_names`, `open_interest_all`, `contract_units` |
| Settlement curve, implied volatility | ICE, Nodal Exchange | Commercial data | No free route found |

In the EIA file a row is not always a single delivery day, and ERCOT North has no rows even though the page lists it. The CME pages returned 403 when the notes were written.

Check the units in the CFTC rows. In the 2026-10-27 report, ICE's PJM Western Hub DA Peak and RT Off rows say "Contracts of about 352 MWh" in the `contract_units` field, while Nodal's PJM rows say "Megawatt Hours". So do not add or compare 402,808 (ICE RT Peak Mini) and 260,099 (Nodal DAP) directly.
:::
