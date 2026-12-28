---
id: ofo-cezalari
track: gaz
title: "OFOs, critical days and penalty allocation"
minutes: 20
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: []
source_metadata_lang: tr
sources:
  - title: "18 CFR 284.12, Standards for pipeline business operations and communications (2025 baskısı)"
    url: "https://www.govinfo.gov/content/pkg/CFR-2025-title18-vol1/pdf/CFR-2025-title18-vol1-sec284-12.pdf"
    section: "§284.12(b)(2)(iii), (iv), (v)"
  - title: "FERC Order 637, 65 FR 10156 (2000)"
    url: "https://www.govinfo.gov/link/fr/65/10156?link-type=pdf"
    section: "Dipnot 189, ceza kredisi gerekçesi"
  - title: "Tennessee Gas Pipeline FERC tarifesi (Art. X sayfaları 357, 359-361 2016-04-01'den, sayfa 358 2011-11-10'dan, Art. XXXV 2025-05-01'den, LMS-MA sayfa 253 2025-10-01'den geçerli)"
    url: "https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf"
    section: "GT&C Art. X §2 ile §5; Art. XXXV; LMS-MA §7(a), §7(g), §8; Rate Schedule FS §3.4(b)"
  - title: "Southern Natural Gas FERC tarifesi (Section 41 ve 17 sürümleri 2018-12-01'den, Section 14 2019-09-01'den geçerli)"
    url: "https://pipeline2.kindermorgan.com/Documents/PDFView.aspx?code=SNG&fname=SNG_EntireTariff.pdf"
    section: "GT&C §41.2, §41.3; §17.1; §14.2(b), (c)"
  - title: "Colorado Interstate Gas FERC tarifesi"
    url: "https://pipeline2.kindermorgan.com/Documents/PDFView.aspx?code=CIG&fname=CIG_EntireTariff.pdf"
    section: "Statement of Rates §1.1, TF-1 Daily Unauthorized Overrun Rate (2022-04-01'den geçerli); GT&C §15.1 (2026-02-25)"
  - title: "El Paso Natural Gas FERC tarifesi"
    url: "https://pipeline2.kindermorgan.com/Documents/PDFView.aspx?code=EPNG&fname=EPNG_EntireTariff.pdf"
    section: "Statement of Rates; GT&C §1.10A, §11.1 (2023-08-01'den geçerli), §14.1, §14.2 (2012-09-18)"
  - title: "FERC Order 587-AB, 91 FR 31651 (2026-05-28)"
    url: "https://www.govinfo.gov/content/pkg/FR-2026-05-28/pdf/2026-10600.pdf"
    section: "¶17, ¶22; WGQ 5.3.74"
  - title: "FERC, Combined Notice of Filings, 2026-24645 (2026-12-04)"
    url: "https://www.federalregister.gov/documents/2026/12/04/2026-24645/combined-notice-of-filings"
    section: "RP27-212-000, TGP Cashout Report 2025-2026"
  - title: "PJM Manual 11, Rev. 138 (2026-12-01'den geçerli)"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf"
    section: "§2.3.4"
  - title: "PJM IMM, Winter Storm Fern Analysis (2026-04-08)"
    url: "https://www.pjm.com/-/media/DotCom/committees-groups/committees/mic/2026/20260408/20260408-item-09---winter-storm-fern-analysis---imm.pdf"
    section: "Gaz fiyatı ve DA LMP özeti"
  - title: "EIA Henry Hub günlük spot fiyatı (2026-12-28'de okundu)"
    url: "https://www.eia.gov/dnav/ng/hist/rngwhhdD.htm"
    section: "2026-01-23 satırı"
quiz:
  - q: "TGP has declared a Critical Day Two. The notice uses the narrowest tolerance. Scheduled is 40,000 Dth, the quantity taken is 44,000 Dth and the Regional Spot Price is 12.00 dollars/Dth. What is the penalty in dollars?"
    choices: ["32,000", "38,400", "70,400", "88,000"]
    answer: 2
    why: "The tolerance is max(0.02 × 40,000; 500) = 800 Dth. The deviation is 4,000 − 800 = 3,200 Dth. The unit penalty is 10 + 12 = 22 dollars/Dth. 3,200 × 22 = 70,400 dollars. 88,000 forgets the tolerance. 38,400 takes only the spot part, and 32,000 only the adder."
  - q: "Under an SNG Level 1 OFO, a small shipper's entitlement is 5,000 Dth/day and it takes 5,700 Dth. The point has electronic measurement. What is the penalty in dollars?"
    choices: ["1,000", "2,000", "4,500", "7,000"]
    answer: 1
    why: "The tariff requires both thresholds to be exceeded: 105% and 500 Dth/day. The thresholds are 5,250 and 5,500 Dth, and the larger one governs. The deviation is 5,700 − 5,500 = 200 Dth, and the penalty is 200 × 10 = 2,000 dollars. 4,500 uses only the 105%. 1,000 uses the 5-dollar rate for points without electronic measurement. For a small shipper the binding limit is the 500 Dth."
  - q: "On TGP, a Critical Day One penalty comes to 112,000 dollars: 8,000 Dth, spot 9.00. How much of the money goes to the Art. XXXV credit pool?"
    choices: ["All of it, 112,000 dollars", "72,000 dollars, and the rest stays with the pipeline", "40,000 dollars, and the spot part of 72,000 dollars goes to the cash-out mechanism", "None, the penalty is pipeline revenue"]
    answer: 2
    why: "The spot-linked part counts as cost recovery and is booked to the Net Cashout Balance: 8,000 × 9 = 72,000 dollars. The remaining adder goes to the credit pool: 8,000 × 5 = 40,000 dollars. The pipeline cannot keep net penalty revenue; 18 CFR 284.12(b)(2)(v) forbids it."
  - q: "Spot is 100 dollars/MMBtu. The TGP Balancing Alert penalty comes to 115 and SNG Level 3 to 225 dollars/Dth. What does this gap show?"
    choices: ["Both are the same multiple of spot", "A fixed adder shrinks relative to spot as spot rises, while a spot multiplier scales", "The TGP penalty is outside the tariff", "The SNG penalty is tied only to Henry Hub"]
    answer: 1
    why: "TGP's 15 dollars stays at 15% of spot, so the ratio is 1.15. SNG Level 3 counts spot twice, so the ratio is 2.25. At a spot of 9.00 the same ratios are 2.67 and 4.78. That is why the decision to comply can depend on which pipeline the plant sits on."
  - q: "At the end of TGP's Annual Cashout Period, the Net Cashout Balance is +3,200,000 dollars. What happens?"
    choices: ["It is refunded to Non-Offending parties", "The pipeline books it as revenue", "It carries over to the next period with interest", "It is paid back to those who paid penalties"]
    answer: 2
    why: "The refund threshold is 4 million dollars. LMS-MA §7(g)(iii)(A) distributes to Non-Offending parties only a positive balance above that. A negative balance, or a positive balance of 4 million dollars or less, carries over to the next period with interest under §7(g)(iii)(B)."
---

An operational flow order (OFO) is a binding operating order that an interstate pipeline gives its transportation customers. The standard definition says the order is issued to fix conditions that threaten system integrity or firm service. On a normal day, most tariffs let a shipper carry its imbalance to month end. On an OFO day that leeway ends: the deviation is penalized the same day, per Dth. In most tariffs the penalty is tied to the spot price, so it is at its heaviest on the most expensive day. For a gas plant, this number is part of fuel cost. This lesson calculates the penalty with the tariff formula, compares pipelines and follows the collected money back to whoever receives it.

## How it works

**The federal framework.** The FERC rule asks for three things. The pipeline takes every reasonable step to reduce the number of OFOs and the harm they do. It writes the criteria for starting and ending an OFO plainly into its tariff (18 CFR 284.12(b)(2)(iv)). And a penalty may go only as far as needed to protect reliable service: "only to the extent necessary to prevent the impairment of reliable service" (§284.12(b)(2)(v)). The same paragraph does not let the pipeline keep net penalty revenue: "Pipelines may not retain net penalty revenues, but must credit them to shippers". Order 637 gives the reason: the credit limits the incentive to use OFOs to earn revenue. The federal rule does not set the numbers or the steps. Each pipeline writes them into its own tariff.

**Who gets the order.** The TGP tariff issues OFOs to shippers, their agents, point operators and holders of balancing agreements. The order must be as local as possible. It goes first to those causing the problem and those shipping in the problem area, then to those in the area who can help fix it (Art. X §2.2).

**TGP's steps.** The tariff orders the steps from mild to severe.

| Step | When | Notice | What it can require | Cost of not complying |
|---|---|---:|---|---:|
| Action Alert | Weather event, known outage, continuing problem | At least 27 hours | Raise or cut receipts, withdraw from storage, bring nominations within tolerance | 0.2198 dollars/Dth |
| Critical Day One | Failure to follow allocations, operational storage below 10% or above 90%, loss of line pack (gas stored in the line) | By 22:00 CCT, effective 09:00 CCT on the next gas day | Come within tolerance, flow at a uniform hourly rate | 5 dollars + S |
| Critical Day Two | Two or more of these conditions, or Critical Day One not being enough | Same | Same | 10 dollars + S |
| Balancing Alert | Earlier steps were not enough, or system integrity is under a more serious threat | At least 8 hours | Flow equal to scheduled, point restrictions, uniform hourly flow | 15 dollars + S |

On a Critical Day the last moment for notice is 22:00 CCT, and the order takes effect at 09:00 CCT. That is 11 hours.

**SNG's steps.** By 13:00 CCT each gas day, SNG posts its status: Normal, Level 1, Level 2 or Level 3. It also posts a four-day outlook. Level 1 signals a threat, Level 2 an imminent threat and Level 3 an event that has happened. Notice comes at least 24, 20 and 4 hours before the start of the gas day. The order lasts until it is lifted (§41.2).

**Compliance is mandatory, with exceptions.** On TGP a shipper is exempt if it shows that compliance was outside its physical control, or that a third-party system, a contract with someone else or force majeure prevented it (Art. X §3.3, §4.5, §5.3). No penalty arises in three cases: if the penalty arose only because the shipper followed the order, if its non-compliance helped the system, or if the volume was netted against an offsetting imbalance and that was shown to help the system (Art. X §4.6). The netting rule is not in the Balancing Alert paragraph. That paragraph has its own relief: at a point without electronic flow monitoring, the 15 dollars is not charged on the first day (§5.4).

**Paying the penalty is not permission.** SNG says so plainly: payment "shall not, under any circumstances, be considered as giving SHIPPER the right to take Unauthorized Overrun Gas" (§41.2(d)). TGP can also act unilaterally if an order is not followed, including curtailing firm service (Art. X §3.6, §5.6).

**The power side.** In the electricity market an OFO is not a price; it is a physical constraint. PJM Manual 11 §2.3.4 lets a seller reflect physical limits such as "operational flow orders" through an exception request. PJM and the IMM review it, and PJM grants approval.

**Timeline.**

| Date | Event |
|---|---|
| 2016-04-01 | Current penalty pages of TGP Art. X take effect (§3.4, §4.6, §5.4) |
| 2025-05-01 | Current version of the TGP Art. XXXV page takes effect |
| 2025-08-01 | NAESB WGQ 4.0 compliance (Order 587-AA) |
| 2026-01-20 to 01-30 | Winter Storm Fern. Henry Hub spot at 30.72 on 2026-01-23. Northeast hubs above 100 dollars/MMBtu on 01-27 |
| 2026-05-28 | Order 587-AB published. The new WGQ 5.3.74 adds geographic information to critical notices |
| 2027-01-01 | Order 587-AB compliance becomes mandatory. Not yet in force |

## Calculation

The calculation answers three questions: how many Dth is the deviation, how many dollars per Dth, and where does the money go.

**1. The deviation.** The penalty applies not to the whole difference but only to the part outside the tolerance. For a TGP Critical Day the band is:

::: formul
$$Tol_{TGP} \ge \max(0.02 \cdot Sch,\ 500), \qquad Dev_{TGP} = \max\big(\lvert Q - Sch \rvert - Tol_{TGP},\ 0\big)$$
:::

SNG measures only overtakes. The quantity must exceed both thresholds, so the threshold is the larger one:

::: formul
$$Dev_{SNG} = \max\Big(Q - \max\big(m \cdot E,\ E + b\big),\ 0\Big), \qquad (m, b) = \begin{cases}(1.05,\ 500) & \text{Level 1} \\ (1.02,\ 200) & \text{Level 2, 3}\end{cases}$$
:::

**2. The penalty.**

::: formul
$$C_{TGP} = Dev \cdot (a + S), \qquad a = 5,\ 10,\ 15 \text{ USD/Dth}$$

$$C_{SNG} = Dev \cdot \begin{cases} 10 & \text{Level 1} \\ 15 + S & \text{Level 2} \\ 25 + 2S & \text{Level 3} \end{cases}$$
:::

An Action Alert has no spot term: $C = Dev \cdot 0.2198$.

**3. Splitting the money.** On TGP the penalty has two parts. The spot part counts as cost recovery and is booked to the cash-out mechanism. The adder goes to the credit pool.

::: formul
$$C_{TGP} = \underbrace{Dev \cdot a}_{\text{credit pool}} + \underbrace{Dev \cdot S}_{\text{cash-out mechanism}}$$

$$Credit_i = Pool \cdot \frac{\sum_m v_{i,m}(1 - x_{i,m})}{\sum_j \sum_m v_{j,m}(1 - x_{j,m})}$$

$$NCB = \sum_{n=1}^{6} Item_n$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $Sch$ | Scheduled quantity | Dth/day | TGP Art. X §4.4 |
| $Q$ | Actual receipt or delivery | Dth/day | TGP Art. X §4.4 |
| $Tol$ | Tolerance in the notice. The greater of 2% or 500 Dth is a floor; it can be wider | Dth/day | TGP Art. X §4.4 |
| $Dev$ | Deviation outside the tolerance, the penalty base | Dth | TGP Art. X §4.6 |
| $a$ | Fixed adder: Critical Day One 5, Two 10, Balancing Alert 15 | dollars/Dth | TGP Art. X §4.6, §5.4 |
| $S$ | On TGP, the Regional Daily Spot Price: the highest spot published in NGI for that day and region. On SNG, the Highest Regional Daily Price: the highest of three NGI points | dollars/Dth | TGP Art. X §4.6; SNG §41.2(d) |
| $E$ | Daily Entitlement, or the quantity allocated to the point | Dth/day | SNG §41.2(d) |
| $m$, $b$ | Percentage and quantity thresholds | ratio, Dth/day | SNG §41.2(d) |
| $Pool$ | Annual penalty revenue from Art. X and the other tariff provisions Art. XXXV lists, minus the spot part and costs, plus interest | dollars | TGP Art. XXXV |
| $v_{i,m}$ | Party $i$'s scheduled volume in month $m$ | Dth | TGP Art. XXXV |
| $x_{i,m}$ | 1 if $i$ was penalized that month, 0 if not | 0 or 1 | TGP Art. XXXV |
| $Item_n$ | The six items of the Net Cashout Balance | dollars | TGP LMS-MA §7(g)(i) |

**The Net Cashout Balance items.** The period runs from September 1 to August 31. Item 1 is net cash-out activity, which includes revenue from the penalty tiers and daily imbalance charges. Item 2 is operational purchases and sales. Item 3 is interruptible storage revenue. Item 4 is third-party storage cost, capped at 1 million dollars. Item 5 is the prior year's balance. Item 6 is a year-end true-up entry. Art. XXXV books the spot part of the penalty to the §7(g)(i) account but does not say which item it enters. If the positive balance is above 4 million dollars, it is refunded with interest to Non-Offending parties in proportion to their commodity volumes. A negative balance, or a positive balance of 4 million dollars or less, carries to the next year (§7(g)(iii)). A Non-Offending party is one whose imbalance in a month of the period stayed within 0% to 5% or 1,000 Dth.

**How the pipelines differ.**

| Pipeline | Stress step | Charge | Tolerance | Credit |
|---|---|---|---|---|
| TGP | Action Alert; Critical Day 1, 2; Balancing Alert | 0.2198; 5 + S; 10 + S; 15 + S | Critical Day: floor of 2% or 500 Dth. Balancing Alert: can be zero | Adder to the pool, spot to cash-out |
| SNG | OFO Level 1, 2, 3 (§41.2) | 10; 15 + S; 25 + 2S. 5 without electronic measurement | 105% and 500 Dth; 102% and 200 Dth | Net of costs to the Storage Cost Reconciliation account (§14.2(b)) |
| SNG | Scheduling penalty (§41.3) | 15 dollars/Dth if the point is also restricted | 4%, in the noticed direction | Same account |
| CIG | Critical Condition, daily unauthorized overrun | 5 times the monthly Spot Index Price | The greater of 2,500 Dth or 5% of MDQ (maximum daily quantity, the daily contract maximum) | Firm overrun revenue above costs to all firm shippers, by reservation revenue (§15.1) |
| EPNG | SOC and COC Daily Imbalance Charge | 1.5, 2 or 2.5 times the Critical Condition Rate | SOC threshold 4% to 10% or 2,000 Dth. Non-Emergency COC: the whole imbalance | To non-offending shippers, pro rata. In some cases an amount stays with the pipeline first |

SNG's account also collects the gains and losses on its storage gas. If the balance is above 500,000 dollars at the end of October, SNG turns it into a lower or higher rate per Dth for the next calendar year (§14.2(c)). So on SNG the credit reaches every transportation customer through the rate, including those who paid a penalty. SNG also charges only the largest of its §41.2, §41.3 and §41.4 totals for a month (§17.1). CIG pays its credit by the January statement after its September year end.

On EPNG the Critical Condition Rate is the higher of the Daily Mid-Point Spot Price and the Monthly System Cash Out Index Price (§1.10A). The multiple is chosen by the lower of the quantity tier and the percentage tier (Statement of Rates). A shipper pays one penalty, the highest (§14.1). Amounts under 200 dollars are not billed. In an Emergency COC, only the part above the greater of 3% or 2,000 Dth is charged on the first day; on later days the whole imbalance is charged (§11.1(b)(viii)). EPNG distributes the credit by reservation and usage revenue, and a shipper penalized in a month gets no credit for that month (§14.2(a)). The credit for a calendar year arrives on the March invoice at the latest.

**Penalty per Dth, by spot price.** Calculated. The 30.72 row is Henry Hub's value for 2026-01-23. The 100 row is the level the PJM IMM gives for northeast hubs. The real $S$ comes from the pipeline's own NGI point, so these rows only give scale.

| Spot, dollars/MMBtu | TGP CD1 | TGP CD2 | TGP Balancing Alert | SNG L1 | SNG L2 | SNG L3 | CIG 5 times |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 9.00 | 14.00 | 19.00 | 24.00 | 10.00 | 24.00 | 43.00 | 45.00 |
| 30.72 | 35.72 | 40.72 | 45.72 | 10.00 | 45.72 | 86.44 | 153.60 |
| 100.00 | 105.00 | 110.00 | 115.00 | 10.00 | 115.00 | 225.00 | 500.00 |

The CIG column assumes the monthly index equals this spot. In fact CIG uses a monthly index, while TGP and SNG use a daily price.

::: dikkat
**A fixed adder shrinks.** At a spot of 9.00, the TGP Balancing Alert is 2.67 times spot; at a spot of 100 it is 1.15 times. SNG Level 3 is 4.78 and 2.25 times spot at the same two points. Level 1's 10 dollars is a tenth of spot at 100. So in a shortage the penalty behaves not like an imbalance price but like a wall whose height depends on the pipeline. This is an inference; the tariff does not say it.

**$S$ is not Henry Hub.** On TGP it is the highest NGI spot for that day and region; on SNG it is the highest of three points. Calculate with a hub average and you will understate the penalty.

**Cheap alert, expensive storage.** An Action Alert looks like 0.2198 dollars/Dth. But under the same alert, an FS storage customer pays 25 dollars/Dth for an unauthorized withdrawal below the minimum balance (Rate Schedule FS §3.4(b)).

**The penalty may not clear the imbalance.** SNG writes the penalty as "in addition to the charges applicable under the respective rate schedules". TGP says that a balancing party on the Storage Swing Option is not exempt from a Critical Day notice or its penalty either (LMS-MA §8). The provisions read do not clearly settle whether the same Dth also goes through the monthly cash-out. Check the pipeline's invoice rather than guessing.
:::

## Example

::: ornek
This is an example. Volumes, spot prices, credit and balance figures are illustrative. The tariff rates are real. The calculations were run in code.

**Situation.** A plant on TGP scheduled 100,000 Dth and took 110,000 Dth. Spot is 9.00 dollars/Dth. The difference is 10,000 Dth.

**Step 1: tolerance.** The Critical Day One notice uses the narrowest tolerance.

$$Tol = \max(0.02 \times 100{,}000,\ 500) = 2{,}000$$

The band runs from 98,000 to 102,000 Dth. The deviation is $10{,}000 - 2{,}000 = 8{,}000$ Dth.

**Step 2: penalty.**

$$C = 8{,}000 \times (5 + 9) = 112{,}000$$

The penalty is 112,000 dollars.

**Step 3: the same day, TGP's other steps.** The Action Alert is assumed to use the same band. Under a Balancing Alert the tolerance is set by the notice, so two cases are shown.

| Step | Deviation, Dth | Unit, dollars/Dth | Penalty, dollars |
|---|---:|---:|---:|
| Action Alert | 8,000 | 0.2198 | 1,758.40 |
| Critical Day One | 8,000 | 14.00 | 112,000 |
| Critical Day Two | 8,000 | 19.00 | 152,000 |
| Balancing Alert, same band | 8,000 | 24.00 | 192,000 |
| Balancing Alert, zero tolerance | 10,000 | 24.00 | 240,000 |

**Step 4: the same quantity on SNG.** $E = 100{,}000$ Dth.

| Level | Threshold, Dth | Deviation, Dth | Unit, dollars/Dth | Penalty, dollars |
|---|---:|---:|---:|---:|
| 1 | max(105,000; 100,500) = 105,000 | 5,000 | 10.00 | 50,000 |
| 2 | max(102,000; 100,200) = 102,000 | 8,000 | 24.00 | 192,000 |
| 3 | 102,000 | 8,000 | 43.00 | 344,000 |

At a point without electronic measurement, the Level 1 amount is 5,000 × 5 = 25,000 dollars. For a small shipper, the 500 Dth threshold binds rather than the percentage: with a 5,000 Dth entitlement, the Level 1 threshold is 5,500 Dth, not 5,250.

**Step 5: splitting the Critical Day One penalty.** The adder is 8,000 × 5 = 40,000 dollars. The spot part is 8,000 × 9 = 72,000 dollars. The total is 112,000 dollars. The 72,000 dollars go to the cash-out mechanism. The 40,000 dollars enter the credit pool.

**Step 6: credit.** Over the year the pool holds only these 40,000 dollars, with no interest and no costs. Party A was penalized in January. The text excludes the penalized party's volume only for that month.

| Party | Annual volume, Dth | Excluded, Dth | Counted, Dth | Share | Credit, dollars |
|---|---:|---:|---:|---:|---:|
| A | 12,000,000 | 1,500,000 | 10,500,000 | 46.67% | 18,666.67 |
| B | 8,000,000 | 0 | 8,000,000 | 35.56% | 14,222.22 |
| C | 4,000,000 | 0 | 4,000,000 | 17.78% | 7,111.11 |
| Total | 24,000,000 | 1,500,000 | 22,500,000 | 100% | 40,000.00 |

A's net cost comes to 112,000 − 18,666.67 = 93,333.33 dollars. In reality the pool collects everyone's penalties. The example shows the mechanism with a single penalty.

**Step 7: year-end balance.** Figures are in dollars.

| Item | Amount |
|---|---:|
| Item 1, net cash-out activity | 3,250,000 |
| Item 2, operational transactions | −420,000 |
| Item 3, interruptible storage revenue | 180,000 |
| Item 4, third-party storage | −600,000 |
| Item 5, prior-year balance | 1,900,000 |
| Item 6, year-end true-up entry | −110,000 |
| Net Cashout Balance | 4,200,000 |

The balance exceeded 4 million dollars, so 4,200,000 dollars, before interest, is refunded. If the Non-Offending parties have 9 and 27 million Dth, they receive 1,050,000 and 3,150,000 dollars, or 0.1167 dollars per Dth. Had Item 1 been one million dollars lower, the balance would have been 3,200,000 dollars, nobody would get a refund, and it would carry to the next year.

**Step 8: the same imbalance on three kinds of day.** In a 1,500,000 Dth month, a shipper overtook by 36,305 Dth on one day. That is 2.42% of the month, but 72.6% of the 50,000 Dth daily schedule. AP and HP are TGP's monthly average and high cash-out prices (LMS-MA §7(c)). The values are illustrative: AP 2.7783 and HP 2.9760 dollars/Dth. The lesson "Gas imbalances and tiered cash-out" derives them.

| Day | Rule | Calculation | Charge, dollars |
|---|---|---|---:|
| Normal | Monthly 100% tier, difference above AP | 36,305 × (2.9760 − 2.7783) | 7,177.50 |
| Region outside ±5%, same direction | LMS-MA §7(a) daily charge | 5,000 × 0.6722 + 26,305 × 1.3444 | 38,725.44 |
| Critical Day One, spot 9.00 | Art. X §4.6 | 35,305 × 14.00 | 494,270.00 |
| Critical Day One, spot 30.72 | Art. X §4.6 | 35,305 × 35.72 | 1,261,094.60 |
| Critical Day One, spot 100.00 | Art. X §4.6 | 35,305 × 105.00 | 3,707,025.00 |

The difference in the first row can also be traded, within 17 business days after month end. On Critical Day One the tolerance is 1,000 Dth. At a spot of 9.00 the charge is 68.9 times the normal day; at a spot of 100 it is 516.5 times. The rows were not added together, because the overlap between penalty and cash-out remains open.

**Step 9: the plant's view.** Take a heat rate of 7.0 MMBtu/MWh. The penalty alone comes to 98 dollars/MWh for a TGP Critical Day One at a spot of 9.00, 805 dollars/MWh for a Balancing Alert at a spot of 100, and 1,575 dollars/MWh for SNG Level 3 at a spot of 100. For scale: according to the PJM IMM, Fern's 10-day RTO DA LMP average was 362 dollars/MWh. That is an average over the period, not a single day.
:::

## Where you see it in data

::: veri
**The order.** The critical notices section of each pipeline's website. TGP posts OFOs on its Interactive Website. A Critical Day notice carries these fields: posting date and time, effective date and time, Critical Day One or Two, the affected area, the action required and the expected duration (Art. X §4.3). SNG posts its status column by 13:00 CCT each gas day (§41.2(b)). No national OFO feed was found. If you need an OFO count, you have to scan each pipeline's notice archive.

**After 2027-01-01.** WGQ 5.3.74 adds geographic information to critical notices. The rule is new and not yet in force.

**System position.** Under LMS-MA §7(a), TGP continuously shows the net position of its eight regions on its website.

**Spot.** $S$ comes from NGI's Daily Gas Price Index, which is paid. For a free comparison there is EIA's daily Henry Hub series, but it is not the same price. The real penalty needs NGI's regional row.

**Reports.** TGP gives a quarterly OFO report to the affected party and to FERC (Art. X §2.1, §4.3). The Cashout Report is filed with FERC by the end of November each year (LMS-MA §7(g)(iv)). The report for 2025-09-01 to 2026-08-31, which includes Fern, was filed on 2026-11-30 (RP27-212-000). Its figures were not read here. This report shows the period balance, not individual shipper penalties. No public feed was found for a single shipper's penalty amount.

**Not covered.** California's utility OFO rules (SoCalGas and PG&E) are not in this lesson.
:::
