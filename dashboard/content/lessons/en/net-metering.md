---
id: net-metering
track: tarife
title: "Net metering and net billing"
minutes: 20
status: taslak
as_of: 2026-11-01
updated: 2026-11-04
labs: []
source_metadata_lang: tr
sources:
  - title: "California Court of Appeal, First District, opinion on remand, Net Energy Metering, 2026-03-09 (CPUC Decision 22-12-056'yı anlatır; kopya davacının sitesinde)"
    url: "https://biologicaldiversity.org/programs/energy-justice/pdfs/Court-of-Appeal-Decision-on-Remand-Net-Energy-Metering.pdf"
    section: "D.22-12-056 anlatımı: ayrı hesap, değer farkı, Avoided Cost Calculator'ın yedi kalemi, glide path. Notta sayfa numarası yok"
  - title: "NRG Clean Power, NEM 3.0 is final (kurulumcu sayfası, ikincil kaynak)"
    url: "https://nrgcleanpower.com/learning-center/nem-3-0-is-final/"
    section: "2025-26 başvuruları için ortalama ihracat kredileri, dokuz yıllık kilit, bundled ortalama fiyatlar, 2026-06-10 inceleme reddi"
  - title: "LBNL ve Brattle, Retail Price Trends, 2026 Edition"
    url: "https://eta-publications.lbl.gov/sites/default/files/2026-07/retail_price_trends_2026_edition_julyupdate.pdf"
    section: "Slayt 37: maliyet kayması"
  - title: "Energy at Haas, dağıtım hatları ve yollar yazısı, 2026-09-14"
    url: "https://energyathaas.wordpress.com/2026/09/14/why-dont-we-pay-for-distribution-lines-like-roads/"
    section: "Dağıtım fiyatı ile ek kWh taşımanın maliyeti"
  - title: "PG&E, 2026 SB 695 Report, Part II Response (yalnız arama özeti okundu)"
    url: "https://webproda.cpuc.ca.gov/-/media/cpuc-website/divisions/energy-division/documents/electric-costs/sb-695-reports/pge-2026-sb-695-report-part-ii-response.pdf"
    section: "Base Services Charge, 2026-03-01"
  - title: "Utility Dive, California DER yasası SB 913, 2026-10-28"
    url: "https://www.utilitydive.com/news/california-utilities-aggregators-and-customers-to-benefit-from-new-der-law/873048/"
    section: "Mükerrer ödeme yasağı"
  - title: "Monitoring Analytics, 2026 Q2 State of the Market Report for PJM"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec6.pdf"
    section: "Section 6: net-metered kaynaklar ve toptan yan hizmetler"
  - title: "NCCETC, The 50 States of Solar, Q3 2026, 2026-10-15"
    url: "https://nccleantech.ncsu.edu/2026/10/15/the-50-states-of-solar-states-expand-distributed-generation-opportunities-by-enabling-meter-socket-adapters-and-storage-integration-in-q3-2026/"
    section: "Q3 2026 eyalet işlemleri sayımı"
  - title: "NCCETC, 50 States of Energy Affordability, Eylül 2026 işlem veri seti"
    url: "https://www.dsireinsight.com/s/50-States-of-Energy-Affordability-Sept-2026-Actions.xlsx"
    section: "Rhode Island executive order, New Hampshire S.B. 538"
  - title: "P.L. 119-21 (2025 bütçe yasası)"
    url: "https://www.govinfo.gov/content/pkg/PLAW-119publ21/pdf/PLAW-119publ21.pdf"
    section: "25D kredisinin bitişi. Kardeş not üzerinden alındı"
  - title: "Mercom, SEIA ve Wood Mackenzie Q3 2026 özeti"
    url: "https://mercomindia.com/us-solar-installations-jump-45-yoy-to-11-4-gw-in-q2-2026"
    section: "Q2 2026 konut kurulumu"
  - title: "EIA Form EIA-861, 2025 detailed data"
    url: "https://www.eia.gov/electricity/data/eia861/zip/f8612025.zip"
    section: "Net metering tabloları, 2025 sonu. Dosya ve sütun adı notta yok"
  - title: "EIA Form EIA-861, 2024 detailed data"
    url: "https://www.eia.gov/electricity/data/eia861/archive/zip/f8612024.zip"
    section: "Net metering tabloları, 2024 sonu. Dosya ve sütun adı notta yok"
  - title: "EIA, Form EIA-861 sayfası"
    url: "https://www.eia.gov/electricity/data/eia861/"
    section: "Yayın takvimi: kesin 2025 verisi 2026-10-07, sonraki erken yayın Ağustos 2027"
  - title: "POWER, Texas data center interconnection queue audit"
    url: "https://powermag.com/abbott-orders-full-audit-of-texas-data-center-interconnection-queue-threatens-to-deny-grid-access/"
    section: "PUCT §25.205, Project 58479, Mart 2026"
quiz:
  - q: "In one month a home imports 800 kWh and exports 500 kWh. p = 30¢/kWh, e = 5¢/kWh, F = 10 dollars. Prices do not vary by hour. What are the net metering and net billing bills?"
    choices:
      - "Net metering 100 dollars, net billing 225 dollars"
      - "Net metering 100 dollars, net billing 100 dollars"
      - "Net metering 90 dollars, net billing 215 dollars"
      - "Net metering 100 dollars, net billing 250 dollars"
    answer: 0
    why: "Net metering nets the kWh: 300 × 0.30 + 10 = 100 dollars. Net billing prices the two flows separately: 800 × 0.30 − 500 × 0.05 + 10 = 225 dollars. The third choice forgets F. The fourth never subtracts the export credit. The 125 dollar gap is 500 × (0.30 − 0.05)."
  - q: "Two customers move to net billing at the same prices, p = 39.25¢ and e = 3.9¢. A exports 200 kWh a month, B exports 800 kWh. Both still have positive net consumption. How much does the switch add to the bill?"
    choices:
      - "The self-consumption share decides it, not the amount exported"
      - "70.70 dollars for A, 282.80 dollars for B"
      - "The same amount for both, because the prices are the same"
      - "78.50 dollars for A, 314.00 dollars for B"
    answer: 1
    why: "The difference comes from export × (p − e). p − e = 35.35¢. A: 200 × 0.3535 = 70.70 dollars. B: 800 × 0.3535 = 282.80 dollars. A self-consumed kWh has the same value under both regimes, so it drops out of the difference. The fourth choice treats the credit as zero."
  - q: "A California customer on net billing uses 1 kWh of solar output in the house at the moment it is produced. p = 39.25¢, e = 3.9¢. How much does the bill fall?"
    choices:
      - "3.9¢, because net billing pays all output at the export value"
      - "35.35¢, because the difference stays with the grid"
      - "39.25¢, because this kWh never passes through the meter and imports fall"
      - "0¢, because net billing gives no credit for self-consumption"
    answer: 2
    why: "The export price applies only to kWh that go to the grid. A self-consumed kWh cuts imports by one and earns the full retail price. That is why net billing rewards self-consumption and batteries. It also means the problem of recovering fixed costs per kWh is not fully solved."
  - q: "A battery with 95% one-way efficiency stores 1 kWh of solar that would otherwise be exported at 2¢ and uses it in an hour when the import price is 52¢. What is the net gain in ¢?"
    choices:
      - "50.00¢"
      - "47.40¢"
      - "46.93¢"
      - "44.93¢"
    answer: 3
    why: "Efficiency applies twice: on the way in and on the way out. The energy that comes out is 0.95 × 0.95 = 0.9025 kWh. The avoided import is 0.9025 × 52 = 46.93¢. The forgone export is 2¢. The net gain is 44.93¢. The third choice ignores the forgone export, and the second skips one direction of the efficiency loss."
  - q: "On the sample day the battery cannot cover the whole household shortfall, and its last kWh avoids a 34¢ import. At hour 18 import is 52¢ and export is 30¢. The battery has 3 kW of spare power. Above what export price at hour 18, in ¢, does the battery start selling to the grid?"
    choices:
      - "52¢, because that is the import price in that hour"
      - "34¢, because each kWh sold brings back a 34¢ import in another hour"
      - "2¢, because the battery is charged with 2¢ solar"
      - "47¢, because that is 52¢ after efficiency losses"
    answer: 1
    why: "The competing use is not the hour 18 load, which is already covered. Each extra kWh sold comes out of the 34¢ night load. The solver shows the same thing: at an export price of 33¢ it sells 0, and at 35¢ it sells 3 kWh, all the spare power. The decision turns on the next best use of the scarce kWh, not on the import price in that hour."
---

Net metering (NEM) credits the kWh that rooftop solar sends to the grid at the retail rate. Net billing pays for the same kWh at a separate and much lower export value. The gap is one of the liveliest fights in US retail electricity, because the utility, the company that runs distribution and retail service, carries most of its costs as fixed costs but recovers them per kWh. Paying the retail rate for exports shifts part of those fixed costs onto other customers. The scale is large: EIA records show 5.51 million residential net-metered PV installations and 37.8 GW at the end of 2025. In California, on the reported figures, the same kWh is worth 39.25¢ under one regime and 3.9¢ under the other. This lesson builds both bills, the difference between them, the cost shift and the hourly problem of a customer with a battery, all with numbers.

## How it works

A home with rooftop solar has four flows:

- **Generation:** the kWh the panels produce.
- **Self-consumption:** kWh produced and used in the home at that moment. It never touches the grid.
- **Import:** kWh flowing from the grid into the home.
- **Export:** kWh flowing from the home to the grid.

Total consumption always equals import + generation − export. The tariff decides how each flow is priced.

**Net metering.** Each exported kWh cancels an imported kWh at the retail rate. At the end of the period only the net kWh are billed. The retail rate also contains fixed costs, so exports cancel their share of those too. The California Court of Appeal describes this as a "substantial subsidy" that shifts costs to other customers (2026-03-09).

**Net billing (NBT, Net Billing Tariff).** This is California's successor tariff, also known as NEM 3.0. The CPUC, the California Public Utilities Commission, adopted it in Decision 22-12-056. Imports and exports are calculated separately, in the court's words "no netting of consumption and production". The customer pays the difference in value, not in quantity: "the difference between the value of the power imported and exported, rather than the difference in quantity".

The export value comes from the CPUC's Avoided Cost Calculator (ACC). An avoided cost is a cost the utility does not incur thanks to a kWh. The model calculates seven components: generation capacity, energy, transmission and distribution capacity, ancillary services, Renewables Portfolio Standard, greenhouse gas emissions, and high global warming potential gases. The tariff also adds a five-year glide path, an extra payment that declines over time. It is higher for CARE (the low-income program), disadvantaged community and tribal customers.

**Why there is a fight.** On the reported figures, a PG&E export earns 3.9¢ while the average bundled rate is 39.25¢ (March 2026). Bundled means the customer buys both energy and wires service from the same utility. If 3.9¢ is right, the 35.35¢ gap is not a real saving for the system; it falls on other customers. That is an inference, not a quote from a source. The same logic applies to self-consumption, and net billing does not change it.

Both sides are on the record:

- **The shift is real but concentrated.** In the studies LBNL and Brattle compiled, the shift is below 0.5¢/kWh in about 40 states and above 2¢/kWh in California.
- **The real problem is rate design.** According to Energy at Haas, the distribution price is far above the near-zero cost of carrying one more kWh in most hours. The note's inference: if fixed costs were taken out of the per-kWh price, most of the fight would change.
- **The challenge in court.** Petitioners argued that the tariff violates the growth requirements in the statute and neglects disadvantaged communities. They lost in the 2026-03-09 decision.

**Why batteries matter.** Net billing turns the customer into someone who takes an hourly price. The price is administered, but the behavior is arbitrage: charge when exports are cheap, discharge when imports are expensive.

**Status, 2026-11-01.**

- The rules vary by state. The notes read only California at the calculation level.
- The Court of Appeal upheld the Net Billing Tariff again on 2026-03-09.
- That the state Supreme Court denied review on 2026-06-10 comes from an installer's account; the filing itself was not seen.
- California's SB 913, signed in 2026, bans double payment when NEM and net billing customers join wholesale DER aggregations. DER stands for distributed energy resource. PJM's market monitor also wants net-metered resources that are paid at retail barred from wholesale ancillary services.
- In Q3 2026, 221 distributed solar actions were counted in 42 states and Puerto Rico; 47 concerned net metering and 45 concerned residential fixed charges or minimum bills. In Rhode Island an executive order calls for a review of net metering. New Hampshire's S.B. 538 (July 2026) sets up long-term eligibility for some net metering customers.
- The federal 25D homeowner credit ended for expenditures after 2025-12-31. Residential installations fell to 995 MW in Q2 2026, the lowest in five years and 12% lower year on year. That figure does not change the bill calculation; it changes the payback.

## Calculation

The bill formulas:

::: formul
$$Bill_{NEM} = p \times \max\left(\sum_t (imp_t - exp_t),\ 0\right) + F$$

$$Bill_{NBT} = \sum_t p_t\, imp_t - \sum_t e_t\, exp_t + F$$
:::

The battery owner's problem is an hourly linear program. $F$ is fixed, so it does not enter the objective:

::: formul
$$\min_{imp,\,exp,\,ch,\,dis,\,soc} \ \sum_t \left(p_t\, imp_t - e_t\, exp_t\right)$$

$$imp_t - exp_t - ch_t + dis_t = L_t - PV_t$$

$$soc_t = soc_{t-1} + \eta\, ch_t - \frac{dis_t}{\eta}$$

$$0 \le soc_t \le Cap, \qquad 0 \le ch_t,\ dis_t \le Pow$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $imp_t$ | Energy drawn from the grid in hour $t$ | kWh | D.22-12-056, separate-calculation rule |
| $exp_t$ | Energy sent to the grid in hour $t$ | kWh | D.22-12-056, separate-calculation rule |
| $p$, $p_t$ | Retail import price, flat or hourly | \$/kWh | Utility tariff book |
| $e_t$ | Hourly export value | \$/kWh | CPUC ACC and glide path |
| $F$ | Fixed charges. Not netted | \$/month | Utility tariff book |
| $L_t$ | Household load | kWh | Customer input |
| $PV_t$ | Solar output | kWh | Customer input |
| $ch_t$, $dis_t$ | Battery charge and discharge | kWh | Model |
| $soc_t$ | Energy in the battery (state of charge) | kWh | Model |
| $\eta$ | One-way efficiency. Round-trip efficiency is $\eta^2$ | ratio | Model |
| $Cap$ | Battery energy limit | kWh | Model |
| $Pow$ | Battery power limit. Applied as kWh per hour at an hourly step | kW | Model |

**Source.** The rule is CPUC Decision 22-12-056. The notes could not open the decision or Schedule NBT. They took the rule from the description in the Court of Appeal's 2026-03-09 opinion. The equations above are the note's own mathematical rendering of that rule, not text quoted from the tariff.

**What follows from these formulas.** With flat prices and positive net consumption, the difference between the regimes depends only on exports, while self-consumption still earns the full retail value:

::: formul
$$Bill_{NBT} - Bill_{NEM} = \sum_t exp_t \times (p - e)$$

$$\text{Solar value}_{NBT} = p \times \text{self-consumption} + e \times \sum_t exp_t$$
:::

The cost shift is written under the same assumptions. $a$ is the cost the utility actually avoids thanks to one kWh (\$/kWh). Whatever the customer receives above $a$ is a cost left to someone else. In the equations, $Kayma$ is the cost shift:

::: formul
$$Kayma_{NEM} = (p - a) \sum_t PV_t$$

$$Kayma_{NBT} = (p - a) \times \text{self-consumption} + (e - a) \sum_t exp_t$$
:::

These two equations are the algebra of the note's inference, not a tariff or CPUC formula. If $e = a$, the second term goes to zero and the shift stays in self-consumption.

The profitability test for a battery follows from the same logic. Storing 1 kWh in an hour priced at $e_s$ adds value in an hour priced at $p_d$ only if:

::: formul
$$\eta^2\, p_d > e_s$$
:::

The program has two internal properties:

- **No import and export in the same hour.** Raising both by 1 kWh raises the cost by $p_t - e_t$. So no binary variable is needed. This holds only while $e_t < p_t$. In an hour with $e_t > p_t$ the model makes unlimited money by importing and exporting at once, and there is no solution.
- **No charging and discharging in the same hour.** Doing both cycles energy at an $\eta^2$ loss.

**How the regimes differ:**

| Topic | Net metering | Net billing, California |
|---|---|---|
| Netting | kWh | Value. kWh are not netted |
| Value of excess energy | Retail rate | ACC-based schedule and glide path |
| Price source | Tariff | Administered, locked for years |
| Who carries the difference | Other customers | Other customers, less |
| Value of self-consumption | Retail rate | Retail rate |

The notes did not read other states' rules at the calculation level. For states such as Texas and Arizona, EIA gives installation counts but not tariff formulas. So the lesson writes no tariff formula for any other state.

**Values reported in California.** These are figures passed on by an installer; the CPUC's own figures were not read. Average export credit for 2025-26 applicants, locked for nine years:

| Utility | Average $e$, ¢/kWh | Average bundled rate, ¢/kWh |
|---|---:|---:|
| PG&E | 3.9 | 39.25 (March 2026) |
| SCE | 4.6 | 35.3 (January 2026) |
| SDG&E | 3.7 | Not in the notes |

## Example

::: ornek
**One month, illustrative.** Prices are close to the reported PG&E level; the monthly data are assumed. Prices are flat, not hourly. $F = 0$.

Generation 1,000 kWh, import 700 kWh, export 550 kWh. $p$ = 39.25¢, $e$ = 3.9¢.

**1. kWh balance.** Self-consumption is 1,000 − 550 = 450 kWh, or 45% of generation. Total consumption is 700 + 450 = 1,150 kWh. Net consumption is 700 − 550 = 150 kWh.

**2. Three bills.**

| Regime | Calculation | Bill |
|---|---|---:|
| No solar | 1,150 × 0.3925 | $451.38 |
| Net metering | 150 × 0.3925 | $58.88 |
| Net billing | 700 × 0.3925 − 550 × 0.039 | $253.30 |

The two lines of the net billing bill: imports 274.75, export credit 21.45.

**3. The difference.** Unrounded, 253.300 − 58.875 = 194.425. The formula gives the same: 550 × (0.3925 − 0.039) = 194.425.

**4. What the solar is worth.** Under net metering the saving is 392.50, or 39.25¢ per kWh produced. Under net billing the saving is 198.075, or 19.81¢. The pieces: 450 × 0.3925 = 176.625 from self-consumption, 550 × 0.039 = 21.45 from exports.

**5. Raise the self-consumption share.** With the same generation and consumption, if the share rises from 45% to 70%, imports become 450 kWh and exports 300 kWh. The net billing bill is 164.93 dollars, and the average value is 28.645¢/kWh. At a 30% share the average would be 14.5¢. A battery makes this shift possible. Battery losses are not counted in this line.

**6. Cost shift.** Assuming $a = e$ = 3.9¢ and ignoring the glide path:

| Regime | Calculation | This month, $ |
|---|---|---:|
| Net metering | 1,000 × 0.3535 | 353.500 |
| Net billing | 450 × 0.3535 | 159.075 |
| Reduction | 550 × 0.3535 | 194.425 |

The reduction equals the bill difference in step 3. Net billing does not end the shift: at 45% self-consumption, 159.075 remains. This is one customer's month. The system-wide effect in ¢/kWh does not follow from it.

**7. Adding a fixed charge.** PG&E's Base Services Charge, which started on 2026-03-01, is reported as 24.15 dollars a month for most customers. That figure comes only from a search summary. I take $F$ = 24.15 and lower $p$ to 37.15¢ so that the no-solar bill stays the same. That reduction is my assumption, not the actual tariff.

| Regime | $F$ = 0, $p$ = 39.25¢ | $F$ = 24.15, $p$ = 37.15¢ |
|---|---:|---:|
| No solar | 451.375 | 451.375 |
| Net metering | 58.875 | 79.875 |
| Net billing | 253.300 | 262.750 |
| Difference between regimes | 194.425 | 182.875 |
| Net metering shift | 353.500 | 332.500 |
| Net billing shift | 159.075 | 149.625 |

The fixed charge works in two ways. $F$ is not netted, and because $p$ falls, exports and self-consumption are worth less too. The shift under both regimes shrinks by the same proportion.
:::

::: ornek
**A sunny day, illustrative.** All inputs are representative. Load 21.0 kWh, PV 28.4 kWh. Battery 13.5 kWh and 5 kW, 95% one-way efficiency, state of charge back to its starting level at the end of the day. Import 34¢, 52¢ in hours 16 to 20. Export from 2¢ to 30¢, highest at hour 18. Battery cost not included. The program was solved with `scipy.optimize.linprog` using the HiGHS solver.

| Case | Day bill | Import, kWh | Export, kWh |
|---|---:|---:|---:|
| No solar | $8.69 | 21.0 | 0 |
| Solar, no battery | $5.40 | 13.5 | 20.9 |
| Solar and optimal battery | $0.03 | 0.7 | 6.7 |
| For comparison: net metering at hourly $p_t$ | −1.22 dollars | n/a | n/a |

The last row is one day's value, computed as $\sum_t p_t (L_t - PV_t)$. No billing-period floor is applied.

**The no-battery row.** Imports 13.5 kWh, costing 5.886. Exports 20.9 kWh, credited 0.482, an average of 2.31¢. Bill 5.404.

**The battery result can be worked out by hand:**

1. In the hours when load exceeds output, the total shortfall is 13.5 kWh. Of that, 7.2 kWh falls in the expensive hours 16 to 20. In the hours when output exceeds load, the total surplus is 20.9 kWh. That the shortfall equals the battery capacity is a coincidence.
2. The battery fills completely. To hold 13.5 kWh, it takes in 13.5 / 0.95 = 14.211 kWh of solar.
3. It delivers 13.5 × 0.95 = 12.825 kWh.
4. The rest of the shortfall is imported: 13.5 − 12.825 = 0.675 kWh, in hours 6 and 7, at 34¢. Cost 0.2295.
5. The rest of the surplus is exported: 20.9 − 14.211 = 6.689 kWh. Charging takes the cheapest 2¢ hours, and exports remain in the 2¢, 3¢ and 5¢ hours. Credit 0.1978, an average of 2.96¢.
6. The bill is 0.2295 − 0.1978 = 0.0317, or $0.03.

**The gain test.** $\eta^2 = 0.9025$. Storing 1 kWh instead of exporting it at 2¢ creates 0.9025 × 52 = 46.93¢ of value in a 52¢ hour. Net gain 44.93¢.

**Why the battery does not sell at hour 18.** Export is 30¢ in that hour. The 2.0 kWh load at hour 18 is already served from the battery, and 3 kW of the 5 kW is spare. The decision is about that spare power. Every kWh sold comes out of the 34¢ night load, and that load goes back to imports. So the threshold is 34¢, not 52¢. In the solver I changed only the hour 18 export price:

| Hour 18 export | Hour 18 sales, kWh | Day bill | Import, kWh |
|---:|---:|---:|---:|
| 30¢ | 0.000 | $0.0317 | 0.675 |
| 33¢ | 0.000 | $0.0317 | 0.675 |
| 35¢ | 3.000 | $0.0017 | 3.675 |
| 40¢ | 3.000 | −$0.1483 | 3.675 |
| 51¢ | 3.000 | −$0.4783 | 3.675 |
| 60¢, above the import price | No solution | Unbounded | Unbounded |

**Battery size.** Same day, same 5 kW:

| Capacity, kWh | Day bill | Daily saving | Import, kWh | Export, kWh |
|---:|---:|---:|---:|---:|
| 5 | $3.04 | $2.36 | 8.750 | 15.637 |
| 10 | $1.09 | $4.32 | 4.000 | 10.374 |
| 13.5 | $0.03 | $5.37 | 0.675 | 6.689 |
| 20 | −$1.49 | $6.89 | 0 | 5.362 |
| 27 | −$1.49 | $6.89 | 0 | 5.362 |

At 13.5 kWh, an extra 1 kWh of capacity earns 30.19¢ a day: 0.95 × 34 − 2 / 0.95. At 20 kWh the midday exports end, all surplus goes into the battery, and the battery sells at hours 18 and 19. Beyond that, extra capacity is useless, because there is no solar left to fill it.

**Comparing values, for 13.5 kWh:**

| Item | $ |
|---|---:|
| Value of the solar under net billing, 8.688 − 5.404 | 3.284 |
| Value of the solar under hourly net metering, 8.688 + 1.220 | 9.908 |
| Value net billing takes away | 6.624 |
| What the battery wins back, 5.404 − 0.032 | 5.372 |
| Share won back, percent | 81.1 |

The solver cycles 12.8 kWh through the battery and saves $5.37 that day. This is one sunny day. Do not scale it up to a year.
:::

::: dikkat
**Common mistakes:**

- **"Under net billing, solar is worth 3.9¢" is wrong.** Exports earn 3.9¢. A self-consumed kWh still earns the full retail price. In the example the average value is 19.81¢.
- **The average bundled rate is not the avoided price.** 39.25¢ is an average. Because a fixed charge lowers the per-kWh price, the real value of self-consumption sits below it. The right number is the hourly per-kWh price in the tariff.
- **$e_t$ is not today's wholesale price.** The schedule is locked for years, so today's LMP does not change the customer's credit. LMP is the nodal wholesale price. This lesson does not establish a numerical relationship between $e_t$ and LMP.
- **"Net metering" has other meanings too.** In Texas, PUCT §25.205 (March 2026, Project 58479), part of the SB 6 large-load rules, concerns netting large loads against co-located generation, not rooftop solar. In wholesale settlement and interchange data, "net metered" means the net flow read from a meter.
- **What happens to excess credit.** The $\max$ in the formula shows the floor for each billing period. How credit rolls over to the next month or is paid out in cash was not read in the notes. Read that rule in the tariff itself before using one.

**Limits of this lesson.** California's actual hourly export rates, the current ACC vintage and the glide path amounts were not read, because the CPUC and PG&E sites could not be reached. The monthly example is representative. The hourly curve from 2¢ to 30¢ is not a real tariff. The numbers show the method; they do not give a tariff.
:::

## Where to find it in the data

::: veri
| Result | System | Report or file | Field |
|---|---|---|---|
| $p_t$, $F$ | Utility tariff book | Tariff book of a utility such as PG&E, Schedule NBT. Could not be opened | Not in the notes |
| $e_t$ | CPUC | Avoided Cost Calculator. Could not be opened | Seven avoided cost components |
| Solar customer count and MW | EIA | EIA-861 annual file, net metering tables | Installations and capacity by utility. Column names not in the notes |
| State rule changes | NCCETC | The 50 States of Solar, quarterly | State and action type |

**EIA-861.** Final 2025 data came out on 2026-10-07. The next early release is August 2027. The data are annual and contain no hourly imports or exports.

| Residential net-metered PV | End of 2024 | End of 2025 |
|---|---:|---:|
| US, installations | 5.08 million | 5.51 million |
| US, capacity | 34.2 GW | 37.8 GW |
| California, installations | 2.09 million | 2.24 million |
| Arizona, installations | 317,033 | 333,870 |
| Texas, installations | 133,501 | 138,081 |
:::
