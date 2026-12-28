---
id: cash-out
track: gaz
title: "Gas imbalances and tiered cash-out"
minutes: 30
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: []
source_metadata_lang: tr
sources:
  - title: "Tennessee Gas Pipeline FERC tarifesi, Rate Schedule LMS-MA (sayfalar 248-253, 2025-10-01'den geçerli, RP25-1117; sayfalar 254-256, 2018-10-01, RP18-1122)"
    url: "https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf"
    section: "§7, §7(a), §7(b)(ii), §7(c), §7(d), §7(e), §7(g)"
  - title: "Tennessee Gas Pipeline FERC tarifesi, Rate Schedule LMS-PA (sayfalar 266-268, 2025-10-01'den geçerli, RP25-1117)"
    url: "https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf"
    section: "§7(c), §7(c)(iii), §7(d)"
  - title: "Tennessee Gas Pipeline FERC tarifesi, oran sayfaları"
    url: "https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf"
    section: "Sayfa 14-16 (2026-11-01, RP26-1329-000); Sayfa 32 (2026-04-01, RP26-589-000); Sayfa 59 (2022-11-01, RP19-351-006)"
  - title: "Tennessee Gas Pipeline FERC tarifesi, GT&C"
    url: "https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf"
    section: "Art. VII §1, NAESB 3.3.14 aktarımı"
  - title: "Southern Natural Gas FERC tarifesi, GT&C"
    url: "https://pipeline2.kindermorgan.com/Documents/PDFView.aspx?code=SNG&fname=SNG_EntireTariff.pdf"
    section: "§14.1 (2019-09-01'den geçerli); §41.4 (2018-12-01'den geçerli)"
  - title: "El Paso Natural Gas FERC tarifesi, GT&C"
    url: "https://pipeline2.kindermorgan.com/Documents/PDFView.aspx?code=EPNG&fname=EPNG_EntireTariff.pdf"
    section: "§10.2, §10.3 (2017-04-01'den geçerli); §11.1 (2023-08-01'den geçerli)"
  - title: "18 CFR 284.12, boru hattı ceza kuralı"
    url: "https://www.govinfo.gov/content/pkg/CFR-2025-title18-vol1/pdf/CFR-2025-title18-vol1-sec284-12.pdf"
    section: "§284.12(b)(2)(v)"
quiz:
  - q: "On TGP, Scheduled is 1,500,000 Dth and the shipper is 330,000 Dth short, or 22%. HP is 2.9760 dollars/Dth. What is the average cash-out price?"
    choices: ["2.9760 dollars/Dth", "3.6862 dollars/Dth", "4.4640 dollars/Dth", "3.8688 dollars/Dth"]
    answer: 1
    why: "Each multiplier applies only to its own slice. Four slices of 75,000 Dth are priced at 100%, 115%, 130% and 140%, and the remaining 30,000 Dth at 150%. The total is 1,216,440.00 dollars, and dividing by 330,000 gives 3.6862. 4.4640 is the mistake of spreading 150% over the whole volume. That mistake writes a bill of 1,473,120.00 dollars."
  - q: "In TGP's Market Area, a party took 180,000 Dth less than Scheduled (12%). Delivery is in Zone 6, and the prices and rates from the example apply. What do the cash-out and the Transportation Component come to together?"
    choices: ["The party pays 661,419.85 dollars", "The pipeline pays 420,188.14 dollars, and there is no Transportation Component", "The pipeline pays 354,712.29 dollars, because the party is charged for transportation", "The pipeline pays 485,664.00 dollars"]
    answer: 3
    why: "A party that took too little carries a positive imbalance. The pipeline buys the gas on the LP tiers: 420,188.14 dollars. The Transportation Component also runs both ways. LMS-MA §7(c)(iii) says the pipeline pays it when deliveries fell short: 65,475.85 dollars. The total is 485,664.00 dollars."
  - q: "On TGP, a delivery point has daily Scheduled of 8,000 Dth and a daily imbalance of 1,800 Dth. The regional position is 6% and the imbalance is in the same direction. The PAL maximum rate is 0.3361 dollars/Dth. What is the Daily Imbalance Charge?"
    choices: ["0 dollars, because 1,800 Dth is a small amount", "268.88 dollars", "672.20 dollars", "1,075.52 dollars"]
    answer: 2
    why: "The first threshold is the greater of 10% and 1,000 Dth: 1,000 Dth. The ceiling of the first band is 20%, or 1,600 Dth. The band is 600 Dth at a rate of 0.6722: 403.32 dollars. The second band is 1,800 − 1,600 = 200 Dth at a rate of 1.3444: 268.88 dollars. The total is 672.20 dollars. If the region were in the opposite direction, the charge would be zero."
  - q: "On SNG, the net system imbalance is outside the band. The shipper is 60,000 Dth long on a base of 1,000,000 Dth. Low is 2.55 and Index 2.80 dollars/Dth. The system has N > P. What does the pipeline pay?"
    choices: ["149,175.00 dollars", "153,000.00 dollars", "168,000.00 dollars", "184,500.00 dollars"]
    answer: 2
    why: "N > P means the system is short. A long shipper helps the system, so it is in the minority and the whole volume is priced at Index: 60,000 × 2.80 = 168,000.00 dollars. 149,175.00 is the majority price that applies when P > N. Here the direction test is worth 18,825.00 dollars."
  - q: "On EPNG, Scheduled is 1,000,000 Dth, the Month 1 imbalance is 80,000 Dth and the pipeline owes the shipper. The index for the month incurred is 2.50 and for the cash-out month 2.90 dollars/Dth. What happens after the Month 1 threshold?"
    choices: ["30,000 Dth at 2.90: 87,000.00 dollars, 50,000 Dth carried", "30,000 Dth at 90% of 2.50: 67,500.00 dollars, 50,000 Dth carried", "80,000 Dth at 2.50: 200,000.00 dollars", "30,000 Dth at 2.50: 75,000.00 dollars, 50,000 Dth carried"]
    answer: 1
    why: "Only the 30,000 Dth above the 5% threshold is cashed out. The imbalance is above 2% and the shipper is owed, so the lower of the two monthly indices applies: 2.50. The part between 5% and 10% is then bought at 90% of that price: 30,000 × 2.25 = 67,500.00 dollars. 75,000.00 forgets the tier. 2.90 is the higher index, which would be used, at 110%, if the debt were owed to the pipeline."
---

Cash-out is how a US pipeline turns a shipper's imbalance into money. The imbalance is the difference between the shipper's scheduled quantity and the gas it actually took or delivered. The pipeline does not own the gas; it only carries it. So at month end it sells or buys the leftover difference at an index-linked price. On TGP the price gets worse in tiers as the deviation grows: a short party pays up to 150% of the high price, and a long party receives as little as 50% of the low price. This matters for a gas plant. If its burn misses the plan, the difference lands straight on this bill. There is no national rule. Each interstate pipeline files its own tariff with FERC. This lesson works through three tariffs, TGP, SNG and EPNG, down to the calculation. Every pipeline's rule is different; these three are only examples.

## How it works

**The imbalance accumulates.** On each gas day, the gap between scheduled and actual is recorded as a daily variance. The monthly imbalance is their net sum. If you take 40,000 Dth too much on Monday and 40,000 Dth too little on Friday, the month nets to zero. As long as the pipeline is not under stress, an intra-month deviation does not by itself turn into a bill.

**Who is responsible.** On TGP the counterparty is the Balancing Party. This party signs a balancing agreement for a delivery point. Variances are computed from scheduled versus actual at the point. Besides the main rules there are two options: the Storage Swing Option and the Auto PAL Option. A party that takes one of them is outside the §7 Cash Out Option on the days the option applies (LMS-MA §7).

**First, the way to fix it.** The party corrects its nomination during the month. If it does not, and the system requires it, TGP can change the schedule for the rest of the month on one day's notice (§7(b)(i)). After the month ends, parties trade offsetting imbalances with each other (imbalance trade). The deadline is the seventeenth business day after month end (§7(b)(ii)). Whatever remains is cashed out unless both sides have agreed to resolve it in kind (§7(c)(ii)).

**Direction.** A short party has taken more than it brought in, so the pipeline sells it gas. A long party has taken too little, so the pipeline buys gas from it. The pipeline buys cheap from the long party and sells dear to the short one. That is what the three reference prices are for: High Price (HP), Low Price (LP) and Average Price (AP).

**Why there are tiers.** A small deviation goes unpenalized. On TGP the first 5% passes at the full HP or full LP. On a larger deviation, the slices above it get worse through a multiplier. The aim is to make it expensive to use the pipeline as free storage. This is an inference; the tariff does not state its purpose this way.

**A stress day is a separate calculation.** On TGP the monthly tiers ignore the system's direction. The Daily Imbalance Charge does not: it applies when the region exceeds ±5% and your variance is in the same direction. OFO (operational flow order) penalties sit on top of these. They are covered in a separate lesson: "OFOs, critical days and penalty allocation".

**The money does not stay with the pipeline.** 18 CFR 284.12(b)(2)(v) says: "Pipelines may not retain net penalty revenues, but must credit them to shippers". On TGP, the net result of cash-outs and daily charges from September 1 to August 31 each year is recorded in the Net Cashout Balance. A positive balance above 4 million dollars is refunded to Non-Offending parties. A smaller balance, or a negative one, carries over to the next period (§7(g)(iii)).

## Calculation

There is no single national formula. TGP is worked through in full; SNG and EPNG are given where they depart from it. All quantities are in Dth (dekatherms). In the industry, 1 Dth is treated as 1 MMBtu.

### Reference price

TGP takes the daily NGI price for each Receipt Region. The window is the imbalance month plus the first seven days of the following month. The tariff lists 12 regions. Four of them have no price of their own here and borrow another NGI price; Zone 6 300L, for example, uses Transco Zone 6 NY. NGI is Natural Gas Intelligence's "Daily Gas Price Index" publication.

::: formul
$$Index_k = \frac{1}{|W_k|}\sum_{d \in W_k} p_{k,d}$$

$$Buy_k = \text{average of the lowest 7 } p_{k,d}, \qquad Sell_k = \text{average of the highest 7 } p_{k,d}$$

$$AP = \sum_k w_k\, Index_k, \qquad LP = \sum_k w_k\, Buy_k, \qquad HP = \sum_k w_k\, Sell_k$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $p_{k,d}$ | NGI daily average price for region $k$ on day $d$ | dollars/Dth | LMS-PA §7(c)(iii)(a) |
| $W_k$ | The days of the month plus the first 7 days of the next month. 37 days for April | days | LMS-PA §7(c)(iii)(b) |
| $Index_k$ | Simple arithmetic average over the window | dollars/Dth | LMS-PA §7(c)(iii)(b)(x) |
| $Buy_k$ | Buy Index Price: average of the lowest seven prices | dollars/Dth | LMS-PA §7(c)(iii)(b)(y) |
| $Sell_k$ | Sell Index Price: average of the highest seven prices | dollars/Dth | LMS-PA §7(c)(iii)(b)(z) |
| $w_k$ | "General system deliverability" volume weight. Updated on January 1 and July 1 | ratio | LMS-MA §7(c)(iv) |
| $AP, LP, HP$ | Market Area prices | dollars/Dth | LMS-MA §7(c)(vii)(A) |

The Pooling Area uses no weights. LMS-PA §7(d)(i) takes the region's own Buy, Sell and Index values as LP, HP and AP.

### Monthly tiers

::: formul
$$CashOut = P \sum_{j=1}^{5} m_j \Big(\min(|I|,\ \tau_j\,Sch) - \tau_{j-1}\,Sch\Big)^{+}$$

$$|I| \le 2{,}000 \text{ Dth, then} \quad CashOut = |I| \cdot AP$$

$$TC = |I| \Big(c + e + AP\,\frac{f}{1-f}\Big)$$
:::

$(x)^{+}$ is the greater of $x$ and zero. An empty slice contributes zero.

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $\lvert I\rvert$ | Size of the monthly imbalance. Net sum of daily variances, after make-up and trades | Dth | LMS-MA §7(c)(i) |
| $Sch$ | Total scheduled quantity for the month. The base for the percentage | Dth | LMS-MA §7(c)(ii) |
| $\tau_j$ | Upper bound of the tier: 0.05, 0.10, 0.15, 0.20, infinity. $\tau_0=0$ | ratio | LMS-MA §7(c)(vii)(C), (D) |
| $m_j$ | Tier multiplier, table below | ratio | Same |
| $P$ | HP for a negative imbalance, LP for a positive one | dollars/Dth | Same |
| $TC$ | Transportation Component: added on top of the cash-out | dollars | LMS-MA §7(c)(iii) |
| $c$ | Rate Schedule FT-A commodity rate, from Zone 1 to the delivery zone. Zone 1 → Zone 6: 0.2073, including the PS/GHG surcharge | dollars/Dth | Sheets 14-16, 2026-11-01 |
| $e$ | EPCR, electric power cost rate. Zone 1 → Zone 6: 0.0422 | dollars/Dth | Sheet 32, 2026-04-01 |
| $f$ | F&LR, fuel and loss retention rate. Zone 1 → Zone 6: 3.95% | ratio | Sheet 32, 2026-04-01 |

| Tier | Negative (short) | Positive (long) |
|---|---:|---:|
| 0 to 5% | 100% of HP | 100% of LP |
| Over 5%, up to 10% | 115% of HP | 85% of LP |
| Over 10%, up to 15% | 130% of HP | 70% of LP |
| Over 15%, up to 20% | 140% of HP | 60% of LP |
| Over 20% | 150% of HP | 50% of LP |

The tariff repeats the same table in LMS-MA §7(c)(vii) and LMS-PA §7(d). "The price will apply only to volumes within a tier". In the tariff's own example, the first 5% of a 7% imbalance passes at 100% and the remaining 2% at 115%.

Valuing the fuel at AP in the $TC$ formula is a calculation assumption. Here the tariff says "commodity rate (including fuel and surcharges)" and does not state the money value of the fuel. The ACA surcharge is also not included in the filed rates. FERC sets it each year. The example leaves it out.

### Daily charge

This formula is for TGP. Two conditions must both hold. The regional net position at the end of the day must exceed ±5%. And the party's Daily Imbalance must be in the same direction.

::: formul
$$R = \frac{B_{MA} + B_{PA}}{S_{MA} + S_{PA}}$$

$$q_1 = \big(\min(d,\ 0.2s) - \max(0.1s,\ 1000)\big)^{+}, \qquad q_2 = \big(d - \max(0.2s,\ 1000)\big)^{+}$$

$$Charge = 2\pi\, q_1 + 4\pi\, q_2$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $R$ | Regional net pipeline position. Computed for eight regions | ratio | LMS-MA §7(a)(ii) |
| $B_{MA}, B_{PA}$ | Total accumulated positive or negative imbalance of the LMS-MA and LMS-PA points in the region | Dth | LMS-MA §7(a)(ii) |
| $S_{MA}, S_{PA}$ | Total scheduled quantity at the same points | Dth | LMS-MA §7(a)(ii) |
| $d$ | Size of the daily imbalance | Dth | LMS-MA §7(a)(i) |
| $s$ | Scheduled quantity for that day | Dth | LMS-MA §7(a)(iii) |
| $q_1$ | First-band quantity | Dth | LMS-MA §7(a)(iii) |
| $q_2$ | Second-band quantity | Dth | LMS-MA §7(a)(iv) |
| $\pi$ | Rate Schedule PAL maximum daily rate: 0.3361 | dollars/Dth | Sheet 59, 2022-11-01 |

The tariff lists three exceptions: a party whose nomination was bumped by an intraday change, a party under an OFO in the direction opposite to the regional position, and quantities TGP failed to deliver (§7(a)(vi)). Starting at 12:00 CCT on each gas day, TGP sends an email the first time a region crosses ±4.5%. That is an early warning; the charge threshold is ±5%.

### SNG: majority and minority

SNG (GT&C §14.1, effective 2019-09-01) uses the same tier idea, but ties it to the system's direction. It also adds a system band.

::: formul
$$P_{cash} = \begin{cases} Index & \lvert I\rvert \le 5{,}000 \text{ Dth} \\ Index & -100{,}000 \le NSI \le 200{,}000 \\ Index & \text{shipper in the minority} \\ \text{tiered High or Low} & \text{shipper in the majority} \end{cases}$$

$$Majority_{short} \iff N > P_{sys}, \qquad Majority_{long} \iff P_{sys} > N$$

$$Pct = \frac{\lvert I\rvert}{\min(Rec,\ Del)}$$

$$Index = \frac{\sum_i x_i}{n}, \qquad High = \max_i x_i, \qquad Low = \min_i x_i$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $I$ | Net Monthly Imbalance: difference between allocated receipts and deliveries, netted across agreements | Dth | §14.1(a) |
| $NSI$ | Net system imbalance. A positive value is gas owed to the pipeline, a negative value gas owed to shippers | Dth | §14.1(e) |
| $N$ | System Negative Imbalance: absolute sum of all negative imbalances | Dth | §14.1(d) |
| $P_{sys}$ | System Positive Imbalance: absolute sum of all positive imbalances. Written as $P$ in the tariff | Dth | §14.1(d) |
| $Rec, Del$ | Actual receipts and actual deliveries for the month | Dth | §14.1(a) |
| $x_i$ | NGI weekly prices and Inside F.E.R.C. first-of-month "Index" prices, including the first price of the following month | dollars/Dth | §14.1(d) |
| $n$ | Number of prices used | count | §14.1(d) |

| Tier | Negative, of High | Positive, of Low |
|---|---:|---:|
| 0 to 5% | 100% | 100% |
| Over 5%, up to 10% | 115% | 85% |
| Over 10%, up to 15% | 125% | 75% |
| Over 15%, up to 20% | 140% | 60% |
| Over 20% | 150% | 50% |

The tariff splits the first row into 0 to 2% and over 2% to 5%, both at the same price. For the percentage, the lower of the estimated and actual rates applies (§14.1(b)(1)). SNG's High and Low are single prices, not averages of seven prices as on TGP.

SNG writes its daily penalty separately. If the pipeline issued a notice restricting flow and the shipper still built an imbalance, the following table applies by percentage of allocated deliveries (§41.4, effective 2018-12-01): 0 to 2% or under 200 Dth, no penalty; over 2% up to 5%, 1.00; over 5% up to 8%, 5.00; over 8%, 15.00 dollars/Dth. If the system is in the opposite direction to the notice, there is no penalty.

### EPNG: carried thresholds

EPNG (GT&C §10.3, effective 2017-04-01) cashes out only the part above a threshold and carries the rest into the next month. The part above the threshold is priced in tiers (§10.3(d)).

::: formul
$$Q_{cash} = \big(\lvert I\rvert - \theta\,Sch\big)^{+}$$

$$CashOut = \text{Price} \sum_{j=1}^{5} m_j \Big(\min(\lvert I\rvert,\ \tau_j\,Sch) - \max(\tau_{j-1},\ \theta)\,Sch\Big)^{+}$$

$$\text{Price} = \begin{cases} \tfrac{1}{2}(p_1 + p_2) & \lvert I\rvert \le 0.02\,Sch \\ \max(p_1, p_2) & \lvert I\rvert > 0.02\,Sch,\ \text{owed to the pipeline} \\ \min(p_1, p_2) & \lvert I\rvert > 0.02\,Sch,\ \text{owed to the shipper} \end{cases}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $\lvert I\rvert$ | Unresolved month-end imbalance | Dth | §10.2(a), §10.3(a) |
| $\theta$ | Threshold: Month 1 5%, Month 2 3%, Month 3 0% | ratio | §10.3(a)(ii) |
| $Sch$ | Total scheduled quantity in the relevant month | Dth | §10.3(a)(ii) |
| $Q_{cash}$ | Quantity cashed out. The rest is carried | Dth | §10.3(a)(i) |
| $\tau_j$, $m_j$ | Tier bounds as on TGP, and the multipliers in the table below | ratio | §10.3(d) |
| $p_1$ | Monthly Cash Out Index Price for the month the imbalance was incurred | dollars/Dth | §10.3(b) |
| $p_2$ | The same index for the month it is cashed out | dollars/Dth | §10.3(b) |

| Tier | Owed to the pipeline | Owed to the shipper |
|---|---:|---:|
| 0 to 5% | 100% | 100% |
| Over 5%, up to 10% | 110% | 90% |
| Over 10%, up to 15% | 120% | 80% |
| Over 15%, up to 20% | 130% | 70% |
| Over 20% | 140% | 60% |

The tariff splits the first row at 2%, with the same multiplier on both sides. After Month 1 at most 5% is left, so the Month 2 and Month 3 steps normally pass at 100%. A quantity that came from a prior-period measurement adjustment also passes at 100% (§10.2(h)).

The index is basin-based: Monthly San Juan, Monthly Permian or Monthly System (§10.3(c)). A shipper with one basin uses that basin's price; a shipper with more than one uses the System price. The basin indices are monthly averages of NGI daily prices. System is a weighted average of those two indices and the California Border index, with weights updated quarterly. TSA (transportation service agreement) imbalances under 2,000 Dth are not subject to the threshold. They are cleared each January at 100% of the previous December's System price (§10.3(a)(iii)). On Strained and Critical Operating Condition days, separate charges apply (§11.1).

### Three tariffs side by side

| Topic | TGP | SNG | EPNG |
|---|---|---|---|
| Small imbalance | AP up to 2,000 Dth | Index up to 5,000 Dth | Under 2,000 Dth cleared in January |
| Monthly tiers | Five tiers | Five price tiers | Five tiers, only on the part above the threshold; the rest is carried |
| Third tier | HP 130%, LP 70% | High 125%, Low 75% | 120% or 80% of the index |
| System direction, monthly | Ignored | Used | Ignored |
| Percentage base | Scheduled | Lower of receipts and deliveries | Scheduled |
| Price | Average of 7 extremes in a 37-day window | Extreme of several published prices | Worse of two monthly indices |

## Example

The prices and volumes in this example are illustrative. The tier tables and TGP rates come from the filed tariffs. Numbers use US formatting: commas separate thousands and periods mark decimals. The calculations were run in Python.

### 1. TGP reference prices

::: ornek
**Input.** Region A has 37 daily prices: the 30 days of April and the first 7 days of May. The prices sum to 98.56.

1. Index: $98.56 / 37 =$ **2.6638**.
2. Lowest seven prices: 2.55, 2.57, 2.57, 2.58, 2.58, 2.59, 2.60. Buy: **2.5771**.
3. Highest seven prices: 2.74, 2.74, 2.75, 2.75, 2.76, 2.78, 2.80. Sell: **2.7600**.
4. Region B: Index 2.95, Buy 2.71, Sell 3.30. Weights 60/40.
5. $AP = 0.6 \times 2.6638 + 0.4 \times 2.95 =$ **2.7783**.
6. $LP = 0.6 \times 2.5771 + 0.4 \times 2.71 =$ **2.6303**.
7. $HP = 0.6 \times 2.7600 + 0.4 \times 3.30 =$ **2.9760**.
:::

### 2. TGP monthly tiers

::: ornek
**Input.** Scheduled 1,500,000 Dth. The imbalance is 180,000 Dth, or 12%. One tier is $0.05 \times 1{,}500{,}000 = 75{,}000$ Dth wide.

**Short party.** Pays the pipeline.

| Slice | Quantity (Dth) | Multiplier | Price (dollars/Dth) | Amount (dollars) |
|---|---:|---:|---:|---:|
| 0 to 5% | 75,000 | 1.00 | 2.9760 | 223,200.00 |
| 5% to 10% | 75,000 | 1.15 | 3.4224 | 256,680.00 |
| 10% to 12% | 30,000 | 1.30 | 3.8688 | 116,064.00 |
| Total | 180,000 | | 3.3108 | **595,944.00** |

**Long party.** Is paid by the pipeline.

| Slice | Quantity (Dth) | Multiplier | Price (dollars/Dth) | Amount (dollars) |
|---|---:|---:|---:|---:|
| 0 to 5% | 75,000 | 1.00 | 2.6303 | 197,271.43 |
| 5% to 10% | 75,000 | 0.85 | 2.2357 | 167,680.71 |
| 10% to 12% | 30,000 | 0.70 | 1.8412 | 55,236.00 |
| Total | 180,000 | | 2.3344 | **420,188.14** |

**The gap.** The same volume at AP would be worth 500,088.65 dollars. The short party pays 95,855.35 dollars more, 0.5325 per Dth above AP. The long party receives 79,900.51 dollars less, 0.4439 per Dth below AP.

**Transportation Component, Zone 6.**

1. Fuel: $2.7783 \times 0.0395 / 0.9605 = 0.1143$.
2. Total rate: $0.2073 + 0.0422 + 0.1143 = 0.3638$ dollars/Dth.
3. Amount: $0.3638 \times 180{,}000 =$ **65,475.85** dollars. This amount was computed with the unrounded rate.

**Final cash.** The short party pays 661,419.85 dollars, 3.6746 per Dth. The long party receives 485,664.00 dollars, 2.6981 per Dth.

**Small imbalance.** 1,900 Dth is below the 2,000 Dth threshold. The whole quantity passes at AP: **5,278.71** dollars.
:::

### 3. TGP daily charge

::: ornek
**Region.** LMS-MA points −70,000 Dth, LMS-PA points −32,000 Dth. Scheduled 1,200,000 and 500,000 Dth. $R = -102{,}000 / 1{,}700{,}000 = -6.00\%$. The threshold is crossed.

**Party.** Scheduled 100,000 Dth, daily imbalance 26,000 Dth, in the same direction as the region.

1. First threshold: $\max(10{,}000,\ 1{,}000) = 10{,}000$ Dth. The first band's ceiling is 20,000 Dth.
2. $q_1 = 20{,}000 - 10{,}000 = 10{,}000$ Dth at $2\pi = 0.6722$ dollars/Dth: 6,722.00 dollars.
3. $q_2 = 26{,}000 - 20{,}000 = 6{,}000$ Dth at $4\pi = 1.3444$ dollars/Dth: 8,066.40 dollars.
4. Total **14,788.40** dollars.

**A small point.** The 1,000 Dth floor changes the shape for small schedules.

| $s$ (Dth) | $d$ (Dth) | $q_1$ | $q_2$ | Charge (dollars) |
|---:|---:|---:|---:|---:|
| 8,000 | 1,800 | 600 | 200 | 672.20 |
| 5,000 | 1,800 | 0 | 800 | 1,075.52 |

In the second row the first band disappears. The 10% and 20% bounds are both at or below 1,000 Dth.
:::

### 4. SNG: what the direction test is worth

::: ornek
**Index.** NGI weekly 2.70, 2.75, 2.85, 2.85, 2.90 and Inside F.E.R.C. 2.55, 3.00. Index **2.80**, High **3.00**, Low **2.55**.

**Input.** Base 1,000,000 Dth, imbalance 60,000 Dth, or 6%. The net system imbalance is outside the band.

| Case | Calculation | Amount (dollars) |
|---|---|---:|
| Short, majority | 50,000 × 3.00 + 10,000 × 3.45 | **184,500.00** |
| Short, minority | 60,000 × 2.80 | **168,000.00** |
| Long, majority | 50,000 × 2.55 + 10,000 × 2.1675 | **149,175.00** |
| Long, minority | 60,000 × 2.80 | **168,000.00** |

The direction test is worth 16,500.00 dollars to the short party and 18,825.00 dollars to the long party. If the net system is inside the band, all four rows come to 168,000.00 dollars.
:::

### 5. EPNG: unwinding over three months

::: ornek
**Input.** Scheduled is assumed to be 1,000,000 Dth every month. The Month 1 imbalance is 80,000 Dth, owed to the pipeline. The shipper makes no payback. The index for the month incurred is $p_1 = 2.50$. The indices for the three cash-out steps are 2.90, 3.10 and 2.70.

| Step | Threshold | Threshold quantity | Cashed out (Dth) | Price | Amount (dollars) | Carried (Dth) |
|---|---:|---:|---:|---:|---:|---:|
| Month 1 | 5% | 50,000 | 30,000 | 2.90 × 1.10 = 3.19 | **95,700.00** | 50,000 |
| Month 2 | 3% | 30,000 | 20,000 | 3.10 | 62,000.00 | 30,000 |
| Month 3 | 0% | 0 | 30,000 | 2.70 | 81,000.00 | 0 |
| Total | | | 80,000 | 2.984 | 238,700.00 | |

Because the imbalance is above 2%, the higher of the two indices applies at each step. In Month 1 the imbalance is 8%, so the 30,000 Dth above 5% falls in the 110% tier. If it had all cleared at $p_1$, it would have cost 200,000.00 dollars. The difference is 38,700.00 dollars. The shipper can reduce this burden with payback. If the pipeline owed the shipper, the first step would come to 30,000 × 2.50 × 0.90 = 67,500.00 dollars.
:::

### 6. Same position, three tariffs

::: ornek
**Input.** Base 1,000,000 Dth, 6% short, or 60,000 Dth. High or HP 3.00, Index 2.80. For EPNG, $p_1 = 2.80$ and $p_2 = 3.00$. Amounts exclude the Transportation Component.

| Pipeline | Result | Cash (dollars) | Carried (Dth) |
|---|---|---:|---:|
| TGP | First 50,000 at HP, remaining 10,000 at 115% | 184,500.00 | 0 |
| SNG, majority | Same slices | 184,500.00 | 0 |
| SNG, minority or inside the band | All at Index | 168,000.00 | 0 |
| EPNG | Only the 10,000 Dth above the threshold, at 110% of 3.00 | 33,000.00 | 50,000 |

The same short position produces very different month-end cash depending on the tariff.
:::

::: dikkat
**Negative does not mean the party's loss.** The label gives the direction. In LMS-MA, negative means deliveries exceeded the schedule. In LMS-PA, negative means receipts fell below the schedule (§7(c)). In both cases the party buys gas from the pipeline.

**150% does not apply to the whole volume.** Each multiplier goes only to its own slice. For example, a 22% short comes to 1,216,440.00 dollars, an average of 3.6862. If you price the whole volume at 4.4640, you get 1,473,120.00 dollars, or 256,680.00 dollars too much.

**The percentage base is not the same.** TGP and EPNG use the scheduled quantity. SNG uses the lower of actual receipts and deliveries. If you carry one tariff's schedule over to another, the tiers shift.

**Quantity and tier can come from different data.** TGP cashes out on the actual imbalance. But the tier percentage comes from the smaller of the imbalance under Operational Data and the actual imbalance (§7(c)(ii), §7(d)). If the actual is 180,000 Dth and the operational is 140,000 Dth, the percentage counts as 9.33%, not 12%.

**The price is not known when the month ends.** TGP's window runs to the seventh day of the following month. The last trading deadline is the seventeenth business day. So by the trading deadline, the prices needed to compute HP and LP have been published. This is an inference.

**The Transportation Component runs both ways.** The party that took too much pays it, but the pipeline pays it to the party that took too little (§7(c)(iii)). A rough calculation that treats it as a penalty understates the long party's cash by 65,475.85 dollars.

**Pipeline fault and force majeure.** An imbalance caused by Article XII events or by the transporter's own action does not enter the percentage calculation (§7(e)). If, in the last seven days of the month, the part caused solely by TGP's failure to deliver exceeds 40% of the monthly imbalance, the imbalance rolls over to the next month (§7(c)(i)).
:::

## Where to find it in the data

::: veri
**TGP.** It posts the Market Area AP, LP and HP on its Interactive Website (LMS-MA §7(c)(iv)). The NGI daily price that feeds them is paid. The net position of the eight regions is a standing posting on the same site (§7(a)(ii)). Parties post their imbalances there for trading (§7(b)(ii)). Operational Data is available no later than 11:00 Central on the first full business day after the production day (§7(d)).

**Invoice.** The imbalance statement arrives with or before the invoice. The invoice is issued by the 9th business day after the production month (Art. VII §1, NAESB 3.3.14). Party-level figures are in these private documents.

**Annual report.** TGP files its Cashout Report with FERC for the September 1 to August 31 period no later than the end of November. The report contains the monthly breakdown of Items 1-4 and monthly imbalances by shipper (§7(g)(iv)).

**SNG.** If a shipper asks, the pipeline posts its Net Monthly Imbalance, or just whether it is short or long, on the site. The posting is made by the later of the ninth business day after month end or the date of the request (§14.1(f)).

**EPNG.** Final Cash Out Index Prices for the previous business month are posted on the EBB (electronic bulletin board) by the 15th of each month (§10.3(c)(vi)).

**Missing.** No real month's cash-out price posting could be read for this lesson. That is why the prices in the examples are illustrative.
:::
