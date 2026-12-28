---
id: teminat-kurallari
track: ftr
title: "Collateral and forfeiture rules"
minutes: 25
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: []
source_metadata_lang: tr
sources:
  - title: "PJM Open Access Transmission Tariff, Attachment Q"
    url: "https://www.pjm.com/pjmfiles/directory/merged-tariffs/oatt.pdf"
    section: "§VI.C (FTR credit requirement), §VI.A.2 (virtual credit exposure), damga ER27-34-000; tanımlar: FTR Historical Value, FTR Monthly Credit Requirement Contribution, Nodal Reference Price, Up-to Congestion Reference Price"
    date: "2026-03-10"
  - title: "PJM Settlement, Credit Overview and Supplement to the PJM Credit Risk Management Policy, v3.80"
    url: "https://www.pjm.com/-/media/DotCom/documents/agreements/pjm-credit-overview.pdf"
    section: "s. 22-23 (NRP, UTC referans fiyatı), s. 31-33 (FTR hesabının adımları), s. 39 (UTC örneği)"
    date: "2025-07"
  - title: "PJM Operating Agreement, Schedule 1"
    url: "https://www.pjm.com/pjmfiles/directory/merged-tariffs/oa.pdf"
    section: "§5.2.1(b), (c) (FTR forfeiture)"
    date: "2024-06-30"
  - title: "PJM Manual 06: Financial Transmission Rights, Rev. 35"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf"
    section: "§8.6 (forfeit tutarının sıfır tabanı)"
    date: "2026-09-24"
  - title: "Monitoring Analytics, Q2 2026 State of the Market Report for PJM, Section 13"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf"
    section: "s. 959 ve PDF s. 77 (temerrütler), PDF s. 78-80 ve Table 13-56 (forfeiture, kural tarihçesi)"
    date: "2026 Q2"
  - title: "Monitoring Analytics, Q3 2026 State of the Market Report for PJM, Section 13"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec13.pdf"
    section: "PDF s. 7 (dokuz aylık temerrüt sayısı, 2026/27'nin ilk dört ayında forfeiture)"
    date: "2026 Q3"
  - title: "Monitoring Analytics, 2018 State of the Market Report for PJM, Section 13"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2018/2018-som-pjm-sec13.pdf"
    section: "PDF s. 4, 40 (GreenHat temerrüdü)"
    date: "2018"
  - title: "Monitoring Analytics, 2020 State of the Market Report for PJM, Section 13"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2020/2020-som-pjm-sec13.pdf"
    section: "PDF s. 37 (GreenHat birikmiş tutarı)"
    date: "2020"
  - title: "Monitoring Analytics, Q2 2026 State of the Market Report for PJM, Section 13, kredi bölümü"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf"
    section: "PDF s. 77 (Historical Simulation IM, %99 güven düzeyi, FERC 2023-09-21)"
    date: "2026 Q2"
  - title: "FERC Order 741, Credit Reforms in Organized Wholesale Electric Markets, 75 FR 65942"
    url: "https://www.govinfo.gov/content/pkg/FR-2010-10-27/html/2010-27129.htm"
    section: "P 70 (FTR piyasalarında teminatsız kredinin kaldırılması), P 116-117 (netleştirme için dört seçenek)"
    date: "2010-10-27"
  - title: "PJM Data Miner 2 API Guide"
    url: "https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf"
    section: "nodal_refe_prices_incdec, utc_bid_screening, da_hrl_lmps, rt_hrl_lmps veri setleri ve alanları"
    date: "2026"
  - title: "NYISO Market Services Tariff, Attachment K"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "§26.4.2.4 (TCC credit), §26.4.2.6 (virtual credit); damga ER26-3586-000"
    date: "2026-10-21"
  - title: "Potomac Economics, 2025 State of the Market Report for ERCOT"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf"
    section: "PDF s. 76 (TPE, TPEA, TPES, teminat toplamı)"
    date: "2026-06"
  - title: "MISO Tariff, Attachment L, Credit Policy, 58.0.0"
    url: "https://docs.misoenergy.org/miso12-legalcontent/Attachment_L_-_Credit_Policy.pdf"
    section: "PDF s. 56-59 (Virtual MWh Limit), s. 60-61 (FTR müzayede teminatı), s. 74-75 (virtual maruziyet formülü)"
    date: "2026-05-28"
quiz:
  - q: "PJM. IM 900,000 dollars, ARR credits 100,000 dollars, MTA −200,000 dollars, portfolio 1,500,000 MWh, realized gain 0. What is the FTR credit requirement, in dollars?"
    choices:
      - "600,000 dollars"
      - "800,000 dollars"
      - "1,000,000 dollars"
      - "150,000 dollars"
    answer: 2
    why: "The inner term is 900,000 − 100,000 − (−200,000) = 1,000,000 dollars. The floor, 0.10 × 1,500,000 = 150,000 dollars, does not bind. A negative MTA means the position has lost value, and the minus sign raises the requirement. 600,000 flips the sign, 800,000 leaves out MTA, and 150,000 takes the floor that does not bind."
  - q: "PJM. IM 100,000 dollars, ARR credits 300,000 dollars, MTA 0, portfolio 1,500,000 MWh, realized gain 100,000 dollars. What is the requirement, in dollars?"
    choices:
      - "0 dollars"
      - "50,000 dollars"
      - "150,000 dollars"
      - "250,000 dollars"
    answer: 1
    why: "IM − ARR − MTA = −200,000 dollars. The 150,000 dollar floor binds. The realized gain is subtracted outside the inner max: 150,000 − 100,000 = 50,000 dollars. So the 10-cent floor is not an absolute lower bound. The absolute bound is the outer zero. 150,000 forgets the gain. 0 ignores the floor. 250,000 adds the gain instead of subtracting it."
  - q: "PJM. You offer 40 MW of INC and bid 40 MW of DEC at the same node for the same 10 hours. NRP is 25 dollars/MWh. There are no cleared trades from the previous day. What do these bids add to virtual credit exposure?"
    choices:
      - "0 dollars, because the two directions cancel"
      - "10,000 dollars"
      - "20,000 dollars"
      - "5,000 dollars"
    answer: 1
    why: "The bid term does not add the two sides; it takes the larger one: max(40, 40) × 10 × 25 = 10,000 dollars. The formula neither adds nor nets the two directions. Netting happens in the second term: if the cleared MW are equal, that term is zero. 20,000 adds the two directions. 0 confuses the bid term with the cleared term."
  - q: "PJM. A 30 MW FTR. The constraint limit is 200 MW. The holder's net virtual flow is 25 MW. The DA path spread is 15 dollars, the RT path spread 9 dollars. The shadow price is 50 dollars, the FTR's factor 0.40, and the FTR's hourly cost 12 dollars. What is the hourly forfeit, in dollars?"
    choices:
      - "0 dollars"
      - "90 dollars"
      - "450 dollars"
      - "600 dollars"
    answer: 1
    why: "The threshold is max(0.1, 20) = 20 MW, and 25 MW exceeds it. 15 > 9, so the second test passes too. The attributable value is 50 × 0.40 = 20 dollars/MWh. The profit is 15 − 12 = 3 dollars/MWh. The cap is the profit: min(20, 3) × 30 = 90 dollars. 600 forgets the profit cap. 450 does not subtract the FTR's cost. The rule takes the gain, not the premium paid for the FTR."
  - q: "PJM. A prevailing-flow FTR option for one month. Cost 15,000 dollars. Values for the last three years, most recent first: 10,000, 20,000 and 15,000 dollars. What does this month add to IM?"
    choices:
      - "1,000 dollars"
      - "1,500 dollars"
      - "2,400 dollars"
      - "−400 dollars"
    answer: 2
    why: "HV = 0.5 × 10,000 + 0.3 × 20,000 + 0.2 × 15,000 = 14,000 dollars. For prevailing flow it is reduced 10%: 12,600 dollars. The contribution is 15,000 − 12,600 = 2,400 dollars. 1,000 skips the reduction. 1,500 takes a plain average instead of the weights. −400 reverses the direction and raises the value 10%. Because the most recent year carries half the weight, a weak last year feeds straight into the requirement."
---

In the US, an RTO (regional transmission organization, which runs the grid and the market) nets what a participant owes against what it is owed. If a position holder fails, the loss spreads to the other members. So the RTO asks for collateral or credit up front for every FTR (financial transmission right, a right that pays the day-ahead congestion difference between two points) and every virtual (a financial bid or offer made without a physical asset). FERC Order 741 (effective 2010-11-26) eliminated unsecured credit in FTR markets. It also told each RTO to protect its netting against a bankruptcy challenge, with four options: become the central counterparty, take a security interest, propose an equivalent, or set credit on gross obligations. Collateral is not a cost, but carrying it is, and it sets how large a position can be. This lesson works through PJM's two collateral formulas and a third rule. That rule is FTR forfeiture: if a participant's own virtuals inflate the value of its own FTR, PJM takes that gain back. GreenHat shows why this matters. The firm defaulted on 2018-06-21 on a \$1.2 million invoice and \$2.8 million of collateral calls. Its FTR position ran through May 2021. The accrued default total reached \$179.3 million by the end of 2020, and the loss was spread across members. The episode led to new FTR credit rules.

## How it works

The three rules apply at three different times and take three different forms. Most confusion comes from treating them as one thing.

| Rule | When it applies | Form | Consequence |
|---|---|---|---|
| FTR credit requirement | For as long as the position is held | Posted collateral, \$ | Default if collateral falls short |
| Virtual credit exposure | Before the market runs | Screen against the credit limit, \$ | Bid rejected if credit falls short |
| FTR forfeiture | In settlement, hour by hour | Reduction in FTR credit, \$ | The money does not go to the participant |

**The FTR credit requirement** combines three things. The first is a risk model: a loss tail estimated from historical data. The second is mark-to-auction: if the position has lost value at the latest auction prices, collateral goes up. The third is offsets: ARR (auction revenue right, a right to a share of auction revenue) credits held and gains not yet paid out reduce the collateral. Underneath it all sits a floor of 10 cents per megawatt-hour.

**Virtual credit exposure** works off a tail price. For each node PJM keeps the 97th percentile of the size of the historical DA minus RT difference. The MWh you bid are multiplied by that figure and weighed against your credit limit. It is a limit, not a charge. Nothing is paid. If your credit falls short, your bid is rejected.

**Forfeiture** is a mechanical test. If a participant's virtuals put significant flow on a binding constraint in the direction that raises the value of its FTR, and the FTR's path settled wider day-ahead than in real time, the gain from that constraint is taken away. The aim is to keep FTR value inflated by your own virtuals out of your pocket.

## Calculation

### 1. FTR credit requirement

::: formul
$$CR^{FTR}=\max\left\{\max\left(IM-ARR-MTA,\ 0.10\times MWh\right)-RG,\ 0\right\}$$

$$IM=IM^{\text{Obl}}+IM^{\text{Opt}},\qquad IM^{\text{Opt}}=\sum\left(\text{cost}-HV\right)$$

$$HV=(0.5\,V_1+0.3\,V_2+0.2\,V_3)\times(1\pm0.10)$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $CR^{FTR}$ | Collateral to post with the RTO | \$ | OATT Att. Q §VI.C |
| $IM$ | Initial margin | \$ | §VI.C |
| $IM^{\text{Obl}}$ | 99% historical simulation VaR for obligations. A straight sum for long-term positions. For balance-of-planning-period positions, a 20% straight sum plus an 80% weighted root sum of squares | \$ | §VI.C |
| $IM^{\text{Opt}}$ | For options, cost minus historical value. Summed over the options in a month; months that come out negative are dropped | \$ | §VI.C, Credit Overview p. 32 |
| $ARR$ | Prorated ARR credits held | \$ | §VI.C |
| $MTA$ | Mark-to-auction: the sum of (latest cleared price − original price) × quantity over the remaining months | \$ | §VI.C |
| $MWh$ | Portfolio volume, net of cleared sells. Sell offers that have not cleared are not counted | MWh | §VI.C |
| $0.10$ | Floor rate, 10 cents | \$/MWh | §VI.C |
| $RG$ | Realized gains or losses not yet paid out | \$ | §VI.C |
| $HV$ | FTR Historical Value. Raised 10% for counterflow, lowered 10% for prevailing flow | \$ | OATT definitions |
| $V_1,V_2,V_3$ | The path's value in each of the last three years, most recent first | \$ | OATT definitions |

The confidence level has a history. PJM proposed 97%, the IMM wanted 99% or higher, and FERC directed 99% on 2023-09-21. $IM^{\text{Obl}}$ is not worked into numbers here. Attachment Q does not print the VaR model's scenario length or its root-sum weights, so the example takes this term as a given input.

ARR credits are applied month by month, and a month cannot go below zero. Credits left over can offset only a negative MTA (Credit Overview, pp. 32-33). The formula above is the tariff's total; the examples use totals too.

This is the text of Attachment Q stamped 2026-03-10 (ER27-34-000). The filing behind that stamp was not read.

### 2. Virtual credit exposure

::: formul
$$VCE=\sum_{n,h}\max(MWh^{bid}_{n,h},MWh^{off}_{n,h})\,NRP_n+\sum_{n,h}\left\lvert MWh^{bid,clr}_{n,h}-MWh^{off,clr}_{n,h}\right\rvert NRP_n+E^{UTC}$$

$$E^{UTC}=\sum_{u,h}\max\left(0,\ MWh^{bid}_{u,h}\,(b_{u,h}-RP_u)\right)+\sum_{u,h}\max\left(0,\ MWh^{clr}_{u,h}\,(c_{u,h}-RP_u)\right)$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $VCE$ | Virtual credit exposure | \$ | OATT Att. Q §VI.A.2 |
| $MWh^{bid}$, $MWh^{off}$ | DECs bid (decrement bids, virtual purchases) and INCs offered (increment offers, virtual sales) | MWh | §VI.A.2 |
| $MWh^{bid,clr}$, $MWh^{off,clr}$ | Cleared DECs and INCs | MWh | §VI.A.2 |
| $NRP_n$ | Nodal Reference Price: the 97th percentile of the absolute hourly DA minus RT difference at the node, in the same two-month window of the prior year | \$/MWh | Definition N, Credit Overview p. 22 |
| $E^{UTC}$ | Up-to Congestion exposure (a UTC is a virtual trade on the spread between a source and a sink) | \$ | §VI.A.2 |
| $b_{u,h}$ | UTC bid, the highest spread | \$/MWh | §VI.A.2 |
| $c_{u,h}$ | Cleared DA spread | \$/MWh | §VI.A.2 |
| $RP_u$ | Up-to Congestion Reference Price: a percentile of the RT sink minus source spread, averaged over the prior two historical months. The 30th percentile for prevailing flow, the 20th for counterflow when bid, the 5th for counterflow when cleared | \$/MWh | Definition U |

The first sum is for the next market day, still uncleared. The second is for the day that cleared last. In the tariff, the rule that a negative hour counts as zero sits after the cleared term. PJM's own worked example (Credit Overview, p. 39) drops negative bid rows as well, so the formula puts the floor on both terms. The tariff says "difference" for cleared INC and DEC; the absolute value is our reading.

A UTC is counterflow when bid if the lower of two values is negative: the bid price and the path's average value in the prior month. The tariff says that average is real-time; PJM's overview and its data feed use day-ahead. Once cleared, only the cleared day-ahead price decides.

A sense of the tail logic behind NRP: the July-August window has 62 days and 1,488 hourly values. The 97th percentile is roughly the 44th highest of them (Credit Overview, p. 22).

### 3. FTR forfeiture

The trigger is that two tests hold together, for each binding constraint $l$ and each hour. The virtuals must also have raised the FTR's value, not lowered it:

::: formul
$$\left\lvert\sum_{v}q_v\,D_{l,v}\right\rvert>\max(0.1,\ 0.10\,F_l),\qquad S^{DA}_{k,h}>S^{RT}_{k,h}$$

$$\text{Forfeit}_{k,h}=\max\left(0,\ \min\left(\sum_{l\in\text{trig}}\left\lvert\mu_l\,D_{l,k}\right\rvert,\ \ \frac{TA_{k,h}}{q_k}-\frac{P_k}{H_k}\right)\right)\times q_k$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $q_v$ | The holder's cleared virtuals, net portfolio | MW | OA Sch. 1 §5.2.1(c) |
| $D_{l,v}$ | The virtual's distribution factor on the constraint, relative to the DA load-weighted reference bus | dimensionless | §5.2.1(c) |
| $F_l$ | Physical limit of the constraint | MW | §5.2.1(c) |
| $S^{DA}_{k,h}$, $S^{RT}_{k,h}$ | DA and RT spread on the FTR path | \$/MWh | §5.2.1, reading |
| $\mu_l$ | DA shadow price of the constraint | \$/MWh | §5.2.1(b) |
| $D_{l,k}$ | The FTR's factor on the constraint (dfax) | dimensionless | §5.2.1(b) |
| $TA_{k,h}$ | The FTR's hourly target allocation | \$ | §5.2.1(b) |
| $q_k$ | FTR size | MW | §5.2.1(b) |
| $P_k$ | Price paid for the FTR | \$/MW | §5.2.1(b) |
| $H_k$ | Number of hours in the FTR period | hours | §5.2.1(b) |

The tariff does not print a formula; it writes sentences. The form above is a reading of OA §5.2.1(b), (c) and Manual 06 §8.6. The rule that the forfeit is never less than \$0 is in M06 §8.6. Taken literally, the tariff asks for a flow above the limit by "the greater of 0.1 MW or ten percent"; the monitor applies it as a flow above 10% of the line's limit, and the formula follows the monitor.

The rule has changed over time:

| Date | Event |
|---|---|
| 2017-01-19 | FERC upheld the rule (158 FERC ¶ 61,038) |
| 2021-05-20 | FERC struck the \$0.01 test (175 FERC ¶ 61,137) |
| 2021-05-21 to 2022-02-01 | No rule in effect |
| 2022-02-01 | The constraint-based version took effect (178 FERC ¶ 61,079) |
| 2023-01-24 | The D.C. Circuit affirmed FERC in XO Energy v. FERC (No. 22-1096) |

### How the markets differ

| Market | FTR or CRR collateral | Virtual collateral | Forfeiture |
|---|---|---|---|
| PJM | Attachment Q §VI.C, the formula above | §VI.A.2, NRP and UTC reference prices | OA Sch. 1 §5.2.1 |
| NYISO | Term-based formulas for TCCs, Att. K §26.4.2.4 | By group, $VLCR$ and $VSCR$, §26.4.2.6 | None found in a text search of the two tariffs |
| MISO | Security in place 5 business days before the bid window, Att. L | Daily Virtual MWh Limit × MPD × 2 days, plus unpaid virtual charges, Att. L | No automatic rule found in the texts read |
| ERCOT | Positional CRR risk through TPES | Within the TPE measures | None found in the monitor's report. The protocols were not read |
| CAISO | Not verified | Not verified | Not verified |

MISO's MPD is the gap between day-ahead and real-time prices at the 50th percentile over the last 12 months, with a minimum of \$12/MWh. So MISO charges for the limit you ask for, not for the bids you send.

NYISO's formula:

::: formul
$$VLCR=\sum VLG_{MWh}\times VLG_{CS},\qquad VSCR=\sum VSG_{MWh}\times VSG_{CS}$$
:::

| Term | Meaning | Unit |
|---|---|---|
| $VLG_{MWh}$, $VSG_{MWh}$ | Volume in the virtual load group and the virtual supply group | MWh |
| $VLG_{CS}$ | Load group credit support: the 97th percentile of the DA minus RT difference | \$/MWh |
| $VSG_{CS}$ | Supply group credit support: the 98th percentile of the same difference | \$/MWh |

The percentiles are weighted 1/3 on the last year and 2/3 on the last five years. There are 33 supply groups and 28 load groups, by season, day type and time of day. So NYISO uses groups rather than nodes and blends several years of data, while PJM looks at the same two-month window of the prior year.

In ERCOT, collateral is sized on Total Potential Exposure (TPE). TPEA is tied to wholesale price variation and TPES to CRR positional risk. Collateral held totaled \$6.86 billion in 2025. According to the monitor, TPES was clearly the larger part of TPE over the last two years.

::: dikkat
**The sign of MTA.** It enters the formula with a minus. If the position has lost value, MTA is negative and collateral goes up. A move of the same \$150,000 size swings the requirement by \$300,000 depending on its direction.

**The 10-cent floor is not absolute.** $RG$ is subtracted outside the inner max. Enough realized gains can take the requirement to zero.

**The smaller direction adds no exposure.** The bid term takes the larger of INC and DEC. At the same node, raising the smaller side leaves the bid term unchanged unless it overtakes the larger one.

**The forfeit cap is profit, not FTR revenue.** The rule protects the premium you paid for the FTR. A trigger does not wipe out the whole target allocation.

**Forfeiture looks at net virtual flow.** What counts is the holder's net portfolio, not any single virtual.

**Exposure is not a loss forecast.** Uplift and administrative fees are not part of this calculation. What a virtual actually costs is a separate subject.
:::

## Example

::: ornek
**1. FTR credit requirement. Illustrative inputs, PJM Attachment Q rule.** Obligation IM \$1,200,000. Option IM \$100,000. ARR credits \$200,000. MTA −\$150,000. Volume 2,000,000 MWh. Realized gain \$50,000.

1. $IM=1{,}200{,}000+100{,}000=$ \$1,300,000.
2. Inner term: $1{,}300{,}000-200{,}000-(-150{,}000)=$ \$1,250,000.
3. Floor: $0.10\times2{,}000{,}000=$ \$200,000. It does not bind.
4. Requirement: $1{,}250{,}000-50{,}000=$ **\$1,200,000**.

If MTA were +\$150,000, the inner term would be \$950,000 and the requirement **\$900,000**. The difference is \$300,000.

**When the floor binds.** IM \$300,000, ARR \$400,000, MTA +\$50,000. The inner term is −\$150,000, so the \$200,000 floor takes over. With a \$50,000 gain the requirement is **\$150,000**. With a \$250,000 gain the outer zero would bind and the requirement would be **\$0**.

**Carrying cost.** At an illustrative 5% annual opportunity cost, \$1,200,000 costs \$60,000 a year. Spread over 2,000,000 MWh, that is \$0.03/MWh.
:::

::: ornek
**2. Option IM, one month. Illustrative.** A prevailing-flow option. Cost \$20,000. Values, most recent first: \$18,000, \$22,000, \$26,000.

1. Weighted value: $0.5(18{,}000)+0.3(22{,}000)+0.2(26{,}000)=$ \$20,800.
2. Prevailing-flow reduction: $20{,}800\times0.90=$ \$18,720.
3. Contribution: $20{,}000-18{,}720=$ **\$1,280**.

Without the reduction the term would be −\$800. So the 10% adjustment flips the sign of the contribution. A negative term counts as zero until the FTR clears. After clearing it can offset other options in the same month (OATT definition of the monthly contribution).
:::

::: ornek
**3. Virtual credit exposure. Illustrative.** PJM, one node, 24 hours. A 50 MW INC offer and a 30 MW DEC bid. The same amounts cleared the previous day. NRP \$38. UTC 100 MW, bid \$20, cleared spread \$13.50. The path averaged below zero last month, so the bid is counterflow and its reference price (20th percentile) is −\$3. It cleared at a positive price, so the cleared trade is prevailing flow and its reference price (30th percentile) is +\$1.50.

1. INC and DEC, bid: $\max(50,30)\times24\times38=$ \$45,600.
2. INC and DEC, previous day cleared: $\lvert30-50\rvert\times24\times38=$ \$18,240.
3. UTC bid: $100\times24\times(20-(-3))=$ \$55,200.
4. UTC cleared: $100\times24\times(13.50-1.50)=$ \$28,800.
5. Total exposure: **\$147,840**.

**A negative hour.** If the cleared spread were \$1.00, the fourth term would come out at $100\times24\times(1.00-1.50)=$ −\$1,200. The rule pulls it up to zero, and the total becomes **\$119,040**.

**The credit limit.** With an illustrative credit of \$150,000, there is \$2,160 of headroom. Another 5 MW of INC raises the max to 55 and adds $5\times24\times38=$ \$4,560, for a total of \$152,400, over the limit. Another 5 MW of DEC leaves the max at 50 and adds \$0 to the bid term.

**The NYISO equivalent, illustrative.** 200 MW for 16 hours in one virtual load group. The one-year 97th percentile is \$36, the five-year one \$45. Credit support is $\tfrac13(36)+\tfrac23(45)=$ \$42, so $VLCR=200\times16\times42=$ **\$134,400**.
:::

::: ornek
**4. FTR forfeiture. Illustrative.** A 50 MW FTR. The period is 720 hours and the price paid is \$3,600/MW, so $3{,}600/720=$ \$5/MWh. The constraint limit is 100 MW. The holder has two virtuals. We count an INC as an injection (plus) and a DEC as a withdrawal (minus); the tariff prints no sign rule. They are 40 MW with factor 0.50 and −30 MW with factor 0.20. The net flow is taken to raise the FTR's value.

1. Net flow: $40(0.50)+(-30)(0.20)=$ 14 MW.
2. Threshold: $\max(0.1,\ 10)=$ 10 MW. 14 > 10, so the first test passes.
3. Path spread: DA \$22, RT \$6. 22 > 6, so the second test passes.
4. Attributable value: shadow price \$80, FTR factor 0.25, $80\times0.25=$ \$20/MWh.
5. Profit: $22-5=$ \$17/MWh.
6. Forfeit: $\min(20,17)\times50=$ **\$850** for that hour.

The hour's accounting: target \$1,100, forfeit \$850, remaining credit \$250. That is exactly the FTR's hourly cost of \$250. So when the profit cap binds, the FTR books zero profit for that hour.

| Change | Result | Forfeit |
|---|---|---:|
| Shadow price \$40 | Attributable \$10, the cap does not bind | \$500 |
| Hourly cost \$25 | Profit −\$3, zero floor | \$0 |
| Net flow 9 MW | The first test fails | \$0 |
| Net flow exactly 10 MW | The threshold is not exceeded | \$0 |
| RT path spread \$25 | The second test fails | \$0 |

The monitor's own example: \$5.00 paid, congestion of \$7.00, forfeiture of \$2.00.
:::

## Where to find it in the data

::: veri
**Participant collateral.** Not published. Neither the FTR credit requirement nor virtual exposure is public by participant. The aggregate figures that are public:

| System | Report | Field |
|---|---|---|
| PJM IMM | Q2 2026 State of the Market §13, p. 959 | Two collateral defaults and four payment defaults in the first six months of 2026. The Q3 report gives the same counts for nine months |
| PJM IMM | Same report, Table 13-56 | 2025/26 forfeitures totaled \$6,687,074, up 67.2%, with financial participants at 86.4% |
| PJM IMM | Q3 2026 State of the Market §13, PDF p. 7 | Forfeitures in the first four months of 2026/27: \$2,548,468, up 94.2% |
| ERCOT IMM | 2025 State of the Market, PDF p. 76 | Collateral held: \$6.86 billion |

**Inputs.** The cleared prices for MTA are in the `2026-2027-annual-auction-round-{1..4}-results.xlsx` files on PJM's FTR page. The sheets are results, binding constraints, obligation nodal prices and option path prices. The results sheet carries a `Participant` column, so you can see who holds which path, but not its collateral.

**Reference prices are published.** NRP is in the Data Miner 2 feed `nodal_refe_prices_incdec` (`pnode_name`, `pnode_price`, effective dates). UTC reference prices are in `utc_bid_screening` (`percentile_30th_rt_path_value`, `percentile_20th_rt_path_value`, `percentile_5th_rt_path_value`, `avg_da_path_value`). To rebuild them yourself, start from `da_hrl_lmps` and `rt_hrl_lmps`.
:::
