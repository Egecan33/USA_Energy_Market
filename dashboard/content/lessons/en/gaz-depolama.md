---
id: gaz-depolama
track: gaz
title: "Storage value: intrinsic and extrinsic"
minutes: 30
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: []
source_metadata_lang: tr
sources:
  - title: "Tennessee Gas Pipeline FERC tarifesi, Rate Schedule FS (2026-04-01'den geçerli)"
    url: "https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf"
    section: "Sheet 61 (Docket RP26-589-000, düzenleme tarihi 2026-02-27); Rate Schedule FS §3.4, §4.1, §4.3, §5.1"
  - title: "EIA WNGSR geçmiş dosyası, beş yıllık istatistik ve standart hata dosyası (2026-12-23 yayını)"
    url: "https://ir.eia.gov/ngs/ngshistory.xls"
    section: "2026-10-16 ve 2026-10-23 haftaları; ngsstats.xls ve cvhistory.xls aynı klasördedir"
  - title: "EIA WNGSR metodolojisi (son güncelleme 2018-09-10)"
    url: "https://ir.eia.gov/ngs/methodology.html"
    section: "Örneklem, tahmin, beş yıllık ortalama"
  - title: "EIA WNGSR revizyon politikası (son güncelleme 2017-01-26)"
    url: "https://ir.eia.gov/ngs/revisions.html"
    section: "4 Bcf ve 10 Bcf eşikleri"
  - title: "EIA WNGSR notları"
    url: "https://ir.eia.gov/ngs/notes.html"
    section: "Implied flow ve yeniden sınıflandırma"
  - title: "EIA Short-Term Energy Outlook, Ekim 2026"
    url: "https://www.eia.gov/outlooks/steo/archives/oct26.pdf"
    section: "Natural gas prices: Nisan 2027 ve Aralık 2027 tahmini"
  - title: "EIA, The Basics of Underground Natural Gas Storage"
    url: "https://www.eia.gov/naturalgas/storage/basics/"
    section: "Depo tipleri, çevrim hızı"
  - title: "18 CFR 284.501-284.503, depolama için market-based rate"
    url: "https://www.law.cornell.edu/cfr/text/18/284.503"
    section: "Başvuru koşulu"
  - title: "EIA Today in Energy, depolama kapasitesi (2026-06-03)"
    url: "https://www.eia.gov/todayinenergy/detail.php?id=67745"
    section: "Lower 48 tasarım kapasitesi"
  - title: "EIA Today in Energy, Winter Storm Fern (2026)"
    url: "https://www.eia.gov/todayinenergy/detail.php?id=67124"
    section: "2026-01-30 ile biten haftada 360 Bcf çekiş"
  - title: "EIA Today in Energy (2026-04-28)"
    url: "https://www.eia.gov/todayinenergy/detail.php?id=67604"
    section: "Henry Hub ve bol depo stoku"
  - title: "Löhndorf ve Wozabal 2017, Gas Storage Valuation in Incomplete Markets"
    url: "https://optimization-online.org/wp-content/uploads/2017/02/5863.pdf"
    section: "Giriş ve §2.3: intrinsic, rolling intrinsic"
  - title: "Abudurexiti, He, Hu ve Sayit 2024, arXiv:2109.05431v3"
    url: "https://arxiv.org/pdf/2109.05431"
    section: "Appendix A, denklem 67-68: Kirk formülü ve Margrabe"
  - title: "Secomandi 2010, Management Science 56:449-467"
    url: "https://doi.org/10.1287/mnsc.1090.1049"
    section: "Intrinsic yöntem. Kayıt DOI ile doğrulandı, metin okunmadı"
  - title: "Lai, Margot ve Secomandi 2010, Operations Research 58:564-582"
    url: "https://doi.org/10.1287/opre.1090.0768"
    section: "Rolling intrinsic. Kayıt DOI ile doğrulandı, metin okunmadı"
  - title: "Boogert ve de Jong 2008, Journal of Derivatives 15:81-98"
    url: "https://doi.org/10.3905/jod.2008.702507"
    section: "Monte Carlo değerleme. Kayıt DOI ile doğrulandı, metin okunmadı"
  - title: "Margrabe 1978, Journal of Finance 33:177-186"
    url: "https://doi.org/10.1111/j.1540-6261.1978.tb03397.x"
    section: "Değişim opsiyonu. Kayıt DOI ile doğrulandı, metin okunmadı"
quiz:
  - q: "The ratchet from the lesson example applies: the monthly withdrawal ceiling is 100,000 + 0.35 × the previous month-end inventory. Inventory is 600,000 Dth. What is the most you can withdraw over two months?"
    choices: ["620,000 Dth", "600,000 Dth", "511,500 Dth", "410,000 Dth"]
    answer: 2
    why: "The first month's ceiling is 100,000 + 0.35 × 600,000 = 310,000. Inventory falls to 290,000. The second month's ceiling is 100,000 + 0.35 × 290,000 = 201,500. The total is 511,500, and 88,500 Dth stays in storage. The 620,000 answer treats the ceiling as fixed. In fact the ceiling falls as you withdraw. That is why the example plan starts withdrawing early, in December."
  - q: "In the example, intrinsic value is 1.0769 dollars per Dth. 1 extra Dth of capacity in every month is worth 0.7933 dollars per Dth in total. Someone offers extra capacity with the same ratchets for 0.90 dollars per Dth. If you look only at intrinsic value, what do you do?"
    choices: ["Lease it, because 1.0769 > 0.90", "Do not lease it, because the extra Dth earns 0.7933 and loses 0.1067", "Lease it, because fixed charges sit outside the LP", "Stay indifferent, because both produce the same plan"]
    answer: 1
    why: "1.0769 is an average, and the decision turns on the marginal value. Because the ratchets bind, the extra Dth cannot be cycled as fully as the first. 0.7933 − 0.90 = −0.1067. Extrinsic value could change this decision, but it has to be computed separately first. The split by month (October and November) is not unique. Only the 0.7933 total is robust."
  - q: "The rolling intrinsic result is 1,159,038 dollars with a standard error of 8,106 dollars. Intrinsic is 1,076,868 dollars and is deterministic. Which statement about extrinsic value is correct?"
    choices: ["Extrinsic is exactly 82,169 dollars and is locked in by the hedge", "The band of about two standard errors runs from 65,958 to 98,381 dollars. Because the monthly step cannot see daily flexibility, it understates a high-cycling facility", "Extrinsic can be negative, because the band includes zero", "The standard error is doubled, because two numbers are subtracted"]
    answer: 1
    why: "Intrinsic is deterministic, so the uncertainty in the difference comes only from the Monte Carlo. The band is 82,169 ± 2 × 8,106, which with unrounded inputs is 65,958 to 98,381 dollars. An independent check with 1,500 pairs found 1,154,933, meaning 78,065 of extrinsic value, inside the band. Extrinsic value is not locked in; it is earned by trading the spreads. Because the model steps monthly, it does not measure daily flexibility, which a salt cavern can use."
  - q: "The summer leg is 3.00 and the winter leg 4.00 dollars per Dth. The injection and withdrawal charges are each 0.0087, the fuel share 0.0104, the interest rate 5% and the term 0.5 years. The Kirk result is 1.0319. What is the time value?"
    choices: ["0.0566", "0.0805", "0.1040", "0.0486"]
    answer: 2
    why: "K = 0.0087 + 0.0087 + 0.0104 × 3.00 = 0.0486. Discounted intrinsic is e^(−0.05 × 0.5) × (4.00 − 3.00 − 0.0486) = 0.9279. 1.0319 − 0.9279 = 0.1040. 0.0805 forgets to discount intrinsic. 0.0566 forgets K. 0.0486 is K itself. If you do not compare on the same basis as the option, time value comes out wrong."
  - q: "In one week, inventory rises from 3,050 Bcf to 3,100 Bcf. The same week has a 6 Bcf reportable reclassification from base gas to working gas. What shows the actual injection?"
    choices: ["Net change, 50 Bcf", "Implied flow, 44 Bcf", "Implied flow, 56 Bcf", "Net change, 44 Bcf"]
    answer: 1
    why: "Net change is the difference in inventory, 50 Bcf. Implied flow subtracts the reportable reclassification from it: 50 − 6 = 44 Bcf. Without any gas flowing, inventory appears to rise by 6 Bcf. Compare the market expectation with implied flow. EIA reports a reclassification when it is 4 Bcf or more."
---

Gas storage means pushing gas underground in cheap months and pulling it back out in expensive ones. In the US, Lower 48 (the contiguous states) design capacity was 4,683 Bcf in November 2025. A storage contract's value has two parts. Intrinsic value is the profit you can lock in from today's forward curve. Extrinsic value is the expected profit added by rebuilding the plan as the curve moves. This lesson turns both into numbers. For a power reader the topic matters because the gas price passes into the power price through the heat rate, and weekly inventory data reshapes the gas curve. Inventory is also the winter buffer. During Winter Storm Fern, in the week ended 2026-01-30, inventory fell a record 360 Bcf.

## How it works

**The asset.** Working gas is gas that can be withdrawn from storage. Base gas stays inside to hold pressure. On 2026-10-23 working gas was 3,724 Bcf, about 79.5% of design capacity. The usable peak in practice, the demonstrated peak, usually sits below design.

**Two kinds of storage.** Salt caverns cycle fast. Depleted reservoirs cycle slowly. EIA describes caverns as able to inject and withdraw several times a year. The data shows the same thing. In the week of 2026-10-23, South Central salt inventory rose from 251 to 274 Bcf, a 9.2% rise in one week. Nonsalt inventory rose 2.2%.

**Who earns what.** The storage owner collects a fixed rent. The party holding the capacity (the holder or lessee) earns the spread, the price difference between months. Rate Schedule FS (Firm Storage) is a pipeline's firm storage tariff, filed with FERC. On TGP (Tennessee Gas Pipeline) it has two fixed charges, two variable charges and a fuel share paid in gas.

- **Space:** a monthly charge for the space held.
- **Deliverability:** a monthly charge for the daily withdrawal right. MDWQ is the maximum daily withdrawal quantity.
- **Injection and withdrawal:** a charge for each Dth injected and withdrawn.
- **F&LR (fuel and loss retention):** the share of gas retained on injection. It is paid in gas, not cash.

**Intrinsic.** You look at today's forward curve. A linear program (LP) finds how much to inject and withdraw in each month. Then you buy the summer months and sell the winter months. If the plan is hedged, the profit is largely locked in. The structure resembles battery arbitrage: inventory is the state of charge, and $1-\phi$ is the injection efficiency. The differences are that the step is a month and the limits depend on inventory.

**Ratchets.** A ratchet makes the rate change with inventory. As storage fills, injection slows. As it empties, withdrawal slows. So the plan is not "buy at the cheapest, sell at the dearest." Ratchets are contract-specific, and the straight-line ones in this lesson are illustrative. TGP's FS tariff has its own form. Injection is capped at 1/150 of capacity a day, the same at any inventory. A shipper with Conditional Deliverability has three withdrawal levels that change in steps, at 30% and 20% of capacity.

**Extrinsic.** Tomorrow the curve moves. The gap between summer and winter widens or narrows. The holder unwinds the old hedge and moves to a new plan. The rolling intrinsic method mimics this. Each month the curve is updated, the LP is solved again for the remaining months, and only that month's decision is carried out. The old plan is still feasible on the new curve, so re-solving cannot lower the plan's value. If forwards are martingales under the pricing measure, the old plan's expected value equals intrinsic. Together these two facts give $V_{RI} \ge V_I$.

**Option check.** A single summer-winter pair is a spread option. The Margrabe and Kirk formulas price it in closed form. That is how you check the order of magnitude of the Monte Carlo result.

**Weekly data.** EIA's inventory report measures the supply-demand balance. A surprise moves the curve. When the curve moves, the LP's input changes.

**Dated status.**

| Date | Event |
|---|---|
| 2026-01-22 | EIA published its last Natural Gas Weekly Update. From 2026-01-29 it uses a WNGSR Supplement |
| Week ended 2026-01-30 | Inventory fell a record 360 Bcf |
| 2026-04-01 | The TGP FS rates in this lesson took effect (Docket RP26-589-000) |
| 2026-04-28 | EIA attributed the 9% drop in Henry Hub since February 28 to limited room for growth in LNG exports and ample storage inventory |
| 2026-10-23 | South Central salt inventory 274 Bcf, 11.6% below the five-year average |

On the data side there is one more change: EIA has not updated NYMEX futures prices since April 2024.

## Calculation

**1. Intrinsic LP.** The decision variables are monthly injection $i_t$, withdrawal $w_t$ and month-end inventory $s_t$.

::: formul
$$V_I = \max_{i,w,s} \sum_{t=1}^{12} DF_t\Big[(F_t - c_w)\,w_t - (F_t + c_i)\,i_t\Big]$$
:::

The constraints are inventory balance, capacity and the ratchets.

::: formul
$$s_t = s_{t-1} + (1-\phi)\,i_t - w_t, \qquad 0 \le s_t \le S^{max}, \qquad s_0 = s_{12} = 0$$
:::

::: formul
$$i_t \le I_0 - \alpha\, s_{t-1}, \qquad w_t \le W_0 + \beta\, s_{t-1}, \qquad DF_t = e^{-rt/12}$$
:::

**2. Fixed charges.** They stay out of the LP because they change no decision. They are subtracted after the value.

::: formul
$$C_{fix} = 12\,\big(r_s\, S^{max} + r_d\, MDWQ\big)$$
:::

**3. Rolling intrinsic and extrinsic.** $(i_t, w_t)$ is the first-month decision of the LP solved on the curve at time $t$. $F_t^{(t)}$ is month $t$'s price at that time.

::: formul
$$V_{RI} = E\Big[\sum_{t=1}^{12} DF_t \big((F_t^{(t)} - c_w)\, w_t - (F_t^{(t)} + c_i)\, i_t\big)\Big], \qquad V_{ext} = V_{RI} - V_I$$
:::

Forwards move under a two-factor model. The short-term factor strengthens as delivery approaches. The long-term factor shifts the whole curve together. The last term is the correction that keeps the mean fixed.

::: formul
$$F_T^{(t+\Delta)} = F_T^{(t)} \exp\Big(\sigma_s e^{-\kappa\tau}\sqrt{\Delta}\, Z_1 + \sigma_l \sqrt{\Delta}\, Z_2 - \tfrac12 \big(\sigma_s^2 e^{-2\kappa\tau} + \sigma_l^2\big)\Delta\Big)$$
:::

**4. Spread option.** With $K = 0$ this formula is Margrabe. With $K > 0$ it is the Kirk approximation.

::: formul
$$K = c_i + c_w + \phi F_1, \qquad w = \frac{F_1}{F_1 + K}, \qquad \sigma_k = \sqrt{\sigma_2^2 - 2\rho\sigma_1\sigma_2 w + \sigma_1^2 w^2}$$
:::

::: formul
$$d_1 = \frac{\ln\big(F_2/(F_1+K)\big) + \tfrac12\sigma_k^2 T}{\sigma_k\sqrt{T}}, \qquad d_2 = d_1 - \sigma_k\sqrt{T}$$
:::

::: formul
$$C = e^{-rT}\big[F_2 N(d_1) - (F_1 + K) N(d_2)\big], \qquad TV = C - e^{-rT}\max(F_2 - F_1 - K,\ 0)$$
:::

**5. Reading the weekly inventory.** $RC_t$ is the reportable reclassification.

::: formul
$$NC_t = S_t - S_{t-1}, \qquad IF_t = NC_t - RC_t, \qquad D^{5y}_t = S_t - \bar S^{5y}_t$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $F_t$ | Forward price for month $t$ | USD/Dth | Forward curve (paid), illustrative here |
| $c_i$, $c_w$ | Injection and withdrawal charge | USD/Dth | TGP Sheet 61 |
| $\phi$ | Share retained on injection (F&LR) | ratio | TGP Sheet 61 |
| $i_t$, $w_t$ | Monthly injection and withdrawal | Dth/month | Decision variable |
| $s_t$ | Month-end inventory | Dth | Decision variable |
| $S^{max}$ | Capacity | Dth | Contract |
| $I_0$, $\alpha$ | Injection ceiling at empty and its slope | Dth/month, 1/month | Contract, illustrative here |
| $W_0$, $\beta$ | Withdrawal ceiling at empty and its slope | Dth/month, 1/month | Contract, illustrative here |
| $DF_t$ | Discount factor, to month end | ratio | Definition |
| $r$ | Continuously compounded interest rate | 1/year | Assumption |
| $V_I$ | Intrinsic value | USD | Löhndorf and Wozabal 2017 |
| $r_s$ | Space charge | USD/Dth/month | TGP Sheet 61 |
| $r_d$ | Deliverability charge | USD/Dth MDWQ/month | TGP Sheet 61 |
| $MDWQ$ | Maximum daily withdrawal quantity | Dth/day | Contract |
| $C_{fix}$ | Annual fixed charge | USD | Definition |
| $V_{RI}$, $V_{ext}$ | Rolling value and extrinsic | USD | Löhndorf and Wozabal 2017 |
| $\sigma_s$, $\kappa$ | Short-term volatility and decay rate | 1/√year, 1/year | Model parameter |
| $\sigma_l$ | Long-term volatility | 1/√year | Model parameter |
| $\tau$, $\Delta$ | Time to delivery and step | year | $\tau = T - t$, $\Delta = 1/12$ |
| $Z_1$, $Z_2$ | Independent standard normal shocks | none | Model assumption |
| $F_1$, $F_2$ | Near and far leg price | USD/Dth | Forward curve |
| $K$ | Variable cost between the legs | USD/Dth | Definition |
| $\sigma_1$, $\sigma_2$, $\rho$ | Leg volatilities and correlation | 1/√year, none | Model parameter |
| $T$ | Option expiry | year | Definition |
| $N(\cdot)$ | Standard normal distribution function | none | Definition |
| $C$, $TV$ | Option value and time value | USD/Dth | arXiv:2109.05431, eq. 68 |
| $S_t$ | Weekly working gas inventory | Bcf | EIA WNGSR |
| $NC_t$ | Net change, the difference in inventory | Bcf | EIA WNGSR |
| $RC_t$ | Reportable reclassification between base and working gas | Bcf | EIA WNGSR notes |
| $IF_t$ | Implied flow, the estimate of actual flow | Bcf | EIA WNGSR notes |
| $\bar S^{5y}_t$ | Average for the same calendar day over the previous five years | Bcf | EIA methodology |
| $D^{5y}_t$ | Difference from the five-year average | Bcf | Definition |

The five-year average is not an average of raw report values. EIA first interpolates linearly to daily values between report days. Then it averages the same calendar day across the previous five years. The year-ago value is interpolated too, so it may not match that year's published figure.

**TGP FS rates (effective 2026-04-01).** On the same pipeline, the two areas have separate rates.

| Item | Unit | Market Area | Production Area |
|---|---|---:|---:|
| Deliverability | USD/Dth MDWQ/month | 1.1643 | 1.5848 |
| Space | USD/Dth/month | 0.0159 | 0.0161 |
| Injection | USD/Dth | 0.0087 | 0.0073 |
| Withdrawal | USD/Dth | 0.0087 | 0.0073 |
| F&LR | % | 1.04 | 1.04 |

The fixed charges apply to the contract MDWQ and capacity, used or not. The electric power charge (EPCR) is zero on both.

**How markets differ.**

| Dimension | Difference |
|---|---|
| Price structure | TGP uses a cost-based filed tariff. A storage operator that shows FERC it lacks market power may charge market-based rates (18 CFR 284.503) |
| Storage type | Salt cycles fast, so there are more chances to re-plan and the extrinsic share is normally higher. Depleted reservoirs cycle slowly |
| Region | EIA publishes five regions. It splits South Central into salt and nonsalt |
| Ratchets | Separate in every contract. In this lesson's example they take 318,228 USD of the value |
| Decision step | A finer step, higher volatility and higher deliverability enlarge the extrinsic share |

Spread option logic also fits hub-to-hub transport. Then $F_1$ and $F_2$ are the prices at two locations and $K$ is the variable transport cost.

::: dikkat
**Spread times capacity is not value.** 4.20 − 2.60 = 1.60 USD/Dth, 48.6% above the 1.0769 solved in the example.

**Average and marginal are not the same.** For a capacity decision, look at the value of the extra Dth. In the example that is 0.7933.

**Bcf is volume, Dth is energy.** EIA reports inventory; the tariff bills in Dth. At about 1.04 MMBtu/Mcf, 1 Bcf is about 1.04 million Dth, taking 1 Dth = 1 MMBtu. The example's 1,000,000 Dth is about 0.96 Bcf.

**Unhedged intrinsic is not locked in.** The plan turns into profit only if the forwards are traded. Otherwise you carry curve risk.

**Kirk's single $T$ is a simplification.** The formula settles both legs at once. In reality you inject in July before you see January. So the Kirk result is a check, not a storage value. This lesson does not measure the effect of that gap.
:::

## Example

::: ornek
**This is an example.** The forward curve, ratchets, interest rate and volatilities are illustrative. The curve is not a market curve. The April and December points come from EIA's October 2026 forecast (2.60 and 3.90); the rest is illustrative. A forecast is not a forward either. The tariff rates are real: TGP FS Market Area. The inventory data in the last step is real. All numbers were run in Python (`scipy.optimize.linprog`, HiGHS).

**Step 1, inputs.** The period runs from April 2027 to March 2028. $S^{max}$ = 1,000,000 Dth, $I_0$ = 250,000, $\alpha$ = 0.125, $W_0$ = 100,000, $\beta$ = 0.35, $c_i = c_w$ = 0.0087, $\phi$ = 0.0104, $r$ = 5%.

**Step 2, trace the first two months by hand.** In April inventory is zero, so the ceiling is 250,000 − 0.125 × 0 = 250,000. The plan injects 250,000 Dth. 250,000 × (1 − 0.0104) = 247,400 Dth goes into storage. 2,600 Dth goes as fuel. Cash is −(2.60 + 0.0087) × 250,000 = −652,175 USD. Its present value is −652,175 × 0.99584 = −649,463 USD. The May ceiling becomes 250,000 − 0.125 × 247,400 = 219,075.

**Step 3, the LP's plan.** The last column says what limits that month.

| Month | $F_t$ | $DF_t$ | $i_t$ | $w_t$ | $s_t$ | PV cash (USD) | Binding limit |
|---|---:|---:|---:|---:|---:|---:|---|
| Apr | 2.60 | 0.99584 | 250,000 | 0 | 247,400 | −649,463 | Injection ceiling |
| May | 2.62 | 0.99170 | 219,075 | 0 | 464,197 | −571,103 | Injection ceiling |
| Jun | 2.75 | 0.98758 | 191,975 | 0 | 654,175 | −523,024 | Injection ceiling |
| Jul | 2.90 | 0.98347 | 168,228 | 0 | 820,654 | −481,237 | Injection ceiling |
| Aug | 2.92 | 0.97938 | 38,586 | 0 | 858,838 | −110,676 | None, ceiling 147,418 |
| Sep | 2.90 | 0.97531 | 142,645 | 0 | 1,000,000 | −404,668 | Ceiling and $S^{max}$ |
| Oct | 2.95 | 0.97125 | 0 | 0 | 1,000,000 | 0 | $S^{max}$ |
| Nov | 3.30 | 0.96722 | 0 | 0 | 1,000,000 | 0 | $S^{max}$ |
| Dec | 3.90 | 0.96319 | 0 | 450,000 | 550,000 | 1,686,635 | Withdrawal ceiling |
| Jan | 4.20 | 0.95919 | 0 | 292,500 | 257,500 | 1,175,923 | Withdrawal ceiling |
| Feb | 4.05 | 0.95520 | 0 | 190,125 | 67,375 | 733,931 | Withdrawal ceiling |
| Mar | 3.45 | 0.95123 | 0 | 67,375 | 0 | 220,550 | Storage empties, ceiling 123,581 |

**Step 4, the total.** The PV of purchases is 2,740,171 USD and the PV of sales 3,817,039 USD. The difference is **1,076,868 USD**, or **1.0769 USD/Dth**. This value was confirmed with an independent LP. The plan injects 1,010,509 Dth and withdraws 1,000,000 Dth. 10,509 Dth goes as fuel. Undiscounted cash is 1,202,347 USD.

**Step 5, why the plan looks counterintuitive.** August injects little because September is cheaper. The PV of injecting is 2.8683 USD/Dth in August and 2.8369 in September. September's ceiling is 250,000 − 0.125 × 858,838 = 142,645, which fills storage exactly. August only covers the remaining room. January is the dearest month, but withdrawal starts in December. With inventory at 1,000,000 the ceiling is 450,000. As inventory falls, so does the ceiling: 292,500, then 190,125. Emptying storage before spring requires starting early.

**Step 6, from 1.60 to 1.0769.** The simple spread is 4.20 − 2.60 = 1.60. Add fuel, variable charges and discounting, and remove the ratchets. The LP then injects everything in April, withdraws in January and gives 1,395,096 USD (1.3951). The ratchets take 318,228 USD of that. What remains is 1.0769. The 1.60 figure overstates this result by 48.6%. The plan's average buy-sell spread is 3.9860 − 2.7373 = 1.2487 USD/Dth, not 1.60.

**Step 7, fixed charges.** Space is 0.0159 × 1,000,000 × 12 = 190,800 USD. MDWQ is taken as 450,000 / 30 = 15,000 Dth/day. Deliverability is 1.1643 × 15,000 × 12 = 209,574 USD. The total is 400,374 USD, or 0.4004 USD/Dth. Net intrinsic is **676,494 USD**.

**Step 8, the value of extra capacity.** Opening 1 Dth more space in every month raises the LP value by 0.7933 USD/Dth. A finite difference with a ±1,000 Dth step gave the same result in both directions. This figure is below the 1.0769 average because the ratchets bind. The dual by month is not unique: October [0.2795, 0.3309], November [0.4624, 0.5128]. For comparison, the space charge is 0.0159 × 12 = 0.1908 USD/Dth a year.

**Step 9, a single rolling step.** The April decision has been carried out. Inventory is 247,400 Dth. Model parameters are $\sigma_s$ = 0.90, $\kappa$ = 1.5, $\sigma_l$ = 0.20, $\Delta$ = 1/12. Now pick a shock: $Z_1$ = +1, $Z_2$ = 0. This is a single path chosen for the example.

- May contract, $\tau$ = 1/12: $\sigma_s e^{-\kappa\tau}$ = 0.7942. The shock term is 0.7942 × 0.2887 = 0.2293. The correction is 0.0280. The exponent is 0.2013 and the multiplier 1.223. The new price is 2.62 × 1.223 = 3.2043.
- January contract, $\tau$ = 9/12: $\sigma_s e^{-\kappa\tau}$ = 0.2922. The multiplier is 1.0823. The new price is 4.20 × 1.0823 = 4.5458.

The near month rose more, so the summer-winter spread narrowed. The old plan is worth 1,013,629 USD on the new curve. The re-solved plan is worth 1,036,696 USD, or 23,067 USD more. The plan cuts July injection from 168,228 to 0, because July is now 3.406. October is 3.305 and injects 142,645 Dth. August and September also rise: 44,032 and 162,781.

For the opposite shock, $Z_1$ = −1, the old plan is worth 1,134,789 USD and the new plan 1,138,138 USD. The gain is 3,349 USD. This time the spread widened. The plan cuts December withdrawal from 450,000 to 245,335. Because inventory stays high, the later ceilings also rise. January becomes 364,133, February 236,686 and March 153,846. The old plan was feasible in both directions. Re-solving added value in both directions.

**Step 10, Monte Carlo.** Seed 20261101, 3,000 antithetic pairs, one LP at every step.

| Result | USD | USD/Dth |
|---|---:|---:|
| $V_I$ | 1,076,868 | 1.0769 |
| $V_{RI}$ (standard error 8,106) | 1,159,038 | 1.1590 |
| $V_{ext}$ | 82,169 | 0.0822 |
| Rolling value after fixed charges | 758,664 | 0.7587 |

Extrinsic is 7.1% of the rolling value. The two-standard-error band runs from 65,958 to 98,381 USD. An independent check with 1,500 pairs and a different seed found 1,154,933 USD (standard error 11,345), meaning 78,065 USD of extrinsic value. A third run with 800 pairs gave 1,168,250 USD (standard error 16,726). The results agree. The steps are monthly, so there is no daily flexibility. Treat this as an underestimate for a high-cycling facility.

**Step 11, spread option check.** Buy July 2027, sell January 2028, valued on 2027-04-01. $F_1$ = 2.90, $F_2$ = 4.20, $\sigma_1$ = 0.45, $\sigma_2$ = 0.60, $\rho$ = 0.70, $T$ = 0.75, $r$ = 5%.

- $K$ = 0.0087 + 0.0087 + 0.0104 × 2.90 = 0.0476.
- $w$ = 2.90 / 2.9476 = 0.9839. $\sigma_k$ = 0.4291.
- $d_1$ = 1.1387, $d_2$ = 0.7671. $N(d_1)$ = 0.8726, $N(d_2)$ = 0.7785.
- Discount $e^{-rT}$ = 0.9632.
- Kirk $C$ = **1.3198 USD/Dth**. Margrabe, with $K = 0$, gives 1.3561 ($\sigma$ = 0.4295).
- Discounted intrinsic is 0.9632 × (4.20 − 2.90 − 0.0476) = 1.2063. Time value is **0.1134 USD/Dth**.

A Monte Carlo with 2,000,000 draws gave 1.3188 (standard error 0.0011). Kirk's result is within one standard error of it. The formula matches the published form (arXiv:2109.05431, equation 68), with the two legs named the other way round.

0.1134 sits slightly above the rolling extrinsic of 0.0822. That is what you would expect. A single pair has no volume limit and no ratchet.

**Step 12, real inventory data.** This step is real: EIA, released 2026-10-29, week ended 2026-10-23, Bcf.

| Region | 10-23 | 10-16 | Net change | Implied flow | Year ago | Five-year |
|---|---:|---:|---:|---:|---:|---:|
| East | 913 | 900 | 13 | 13 | 911 | 892 |
| Midwest | 1,088 | 1,065 | 23 | 23 | 1,081 | 1,068 |
| Mountain | 258 | 257 | 1 | 1 | 285 | 248 |
| Pacific | 297 | 297 | 0 | 0 | 315 | 281 |
| South Central | 1,168 | 1,125 | 43 | 43 | 1,278 | 1,196 |
| Salt | 274 | 251 | 23 | 23 | 334 | 310 |
| Nonsalt | 894 | 875 | 19 | 19 | 945 | 886 |
| Total | 3,724 | 3,644 | 80 | 80 | 3,871 | 3,686 |

- $NC_t$ = 3,724 − 3,644 = +80 Bcf. Implied flow is also 80, so there is no reportable reclassification.
- Against a year ago, 3,724 − 3,871 = −147 Bcf, or −3.8%.
- Against the five-year average, $D^{5y}_t$ = 3,724 − 3,686 = +38 Bcf, or +1.0%.
- Salt is −11.6% against the five-year average and −18.0% against a year ago. Nonsalt is +0.9%. South Central as a whole is −2.3%.
- Salt 23 + nonsalt 19 = 42, but South Central shows 43. EIA rounds each figure independently.

Nationally there is a surplus, and in fast-cycling storage a deficit. The total does not show this.
:::

## Where to find it in the data

::: veri
**Inventory.** EIA Weekly Natural Gas Storage Report (WNGSR). It comes out Thursday at 10:30 ET, with holiday exceptions. Inventory is the value at 09:00 CST on the previous Friday, so the data is published six days later. A sample of about 80-85 operators is drawn through Form EIA-912. The standard error of the total weekly change was 1.1 Bcf for 2026-10-23.

**Files.** [Report](https://ir.eia.gov/ngs/ngs.html), [JSON](https://ir.eia.gov/ngs/wngsr.json), [CSV](https://ir.eia.gov/ngs/wngsr.csv), [history](https://ir.eia.gov/ngs/ngshistory.xls), [five-year statistics](https://ir.eia.gov/ngs/ngsstats.xls), [standard errors](https://ir.eia.gov/ngs/cvhistory.xls). The table columns are region, this week, last week, net change, implied flow, year ago and five-year average. Use the JSON. Series IDs look like `png.nw2_epg0_swo_r48_bcf.w`. Each series has `revision_flag_*` and `reclassification_flag_*` fields. The CSV comes with a BOM, CRLF, quoted thousands separators and empty columns. Do not store the signed `/secure/` URL; fetch again from the fixed `/ngs/` address.

**Revisions.** EIA publishes a revision when the corrections that operators report add up to 4 Bcf or more, in a region or in the Lower 48. At 10 Bcf or more it makes an unscheduled release: notice 13:00-13:10 ET, release 14:00 ET. A reclassification, whatever its size, waits for the regular report. The monthly source is EIA-191 and arrives with a 60-day lag.

**Rates.** TGP tariff, Sheet 61. Each pipeline publishes its own tariff.

**Forward curve and options.** On CME and ICE, and paid. In EIA's futures table, contracts 1-4 stop in 2024. That is why the curve in this example is illustrative.

**Intrinsic and extrinsic.** No system publishes them. You compute them yourself. The market hints are monthly and seasonal spreads and storage lease offers.
:::
