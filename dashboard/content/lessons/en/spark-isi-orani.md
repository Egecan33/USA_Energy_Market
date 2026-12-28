---
id: spark-isi-orani
track: gaz
title: "Spark spreads and heat rates"
minutes: 25
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: [spark-spread]
source_metadata_lang: tr
sources:
  - title: "EIA, Today in Energy, 2013-02-08"
    url: "https://www.eia.gov/todayinenergy/detail.php?id=9911"
    section: "Spark spread tanımı, 7,000 Btu/kWh kıyas değeri, 3,412 Btu/kWh, dışarıda kalan maliyetler"
  - title: "EIA, Today in Energy Daily Prices, not 2013-02-04"
    url: "https://www.eia.gov/todayinenergy/prices.php"
    section: "Select Spot Prices for Delivery Today, sayfa tarihi 2026-12-23, 2026-12-28'de okundu"
  - title: "EIA Electric Power Annual"
    url: "https://www.eia.gov/electricity/annual/html/epa_08_02.html"
    section: "Table 8.2, 2025 test edilmiş heat rate değerleri"
  - title: "EIA Wholesale Electricity and Natural Gas Market Data"
    url: "https://www.eia.gov/electricity/wholesale/"
    section: "ICE dosyası ice_electric-2026.xlsx, sütun adları ve hub listesi, 2026-12-28'de okundu"
  - title: "ICE product list"
    url: "https://www.ice.com/api/productguide/info/codes/all/csv"
    section: "Elektrik grubu: UK Spark Spread, German Spark Spread, ERCOT Panhandle Heat Rate, 2026-12-28'de okundu"
  - title: "ISO-NE IMM, 2025 Annual Markets Report"
    url: "https://www.iso-ne.com/static-assets/documents/100035/2025-annual-markets-report.pdf"
    section: "Table 4-2, dipnot 131-133, s. 106; Figure 4-7 ve RGGI ortalamaları, s. 107; FERP, s. 97"
  - title: "Potomac Economics, 2025 State of the Market Report for the NYISO, 2026-05-19"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf"
    section: "Figure A-3 ve dipnot 208, PDF s. 211; Figure A-5, 8 ve 11 MMBtu/MWh eşikleri, PDF s. 213-214"
  - title: "16 Texas Administrative Code §25.509"
    url: "https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-509"
    section: "Peaking Operating Cost, Cornell kopyası, son listelenen değişiklik 2023-12-20"
  - title: "RGGI, Elements"
    url: "https://www.rggi.org/program-overview-and-design/elements"
    section: "Bir allowance bir short ton"
  - title: "RGGI, Allowance Prices and Volumes"
    url: "https://www.rggi.org/auctions/auction-results/prices-volumes"
    section: "Auction 74, 2026-12-02, clearing price"
  - title: "California Air Resources Board, Cap-and-Invest Regulation (resmî olmayan metin, 2026-09-01)"
    url: "https://ww2.arb.ca.gov/sites/default/files/cap-and-trade/regulation/Cap-and-Invest%20Regulation%20Unofficial%20Sept%201%202026.pdf"
    section: "Allowance tanımı: bir metrik ton CO2e, PDF s. 9"
  - title: "Washington Ecology, Auctions and trading"
    url: "https://ecology.wa.gov/air-climate/climate-commitment-act/auctions-and-trading"
    section: "Bir allowance bir metrik ton"
  - title: "EIA, Carbon dioxide emissions coefficients"
    url: "https://www.eia.gov/environment/emissions/co2_vol_mass.php"
    section: "Doğal gaz 116.65 lb CO2/MMBtu"
  - title: "EPA, GHG Emission Factors Hub 2025"
    url: "https://www.epa.gov/system/files/documents/2025-01/ghg-emission-factors-hub-2025.pdf"
    section: "Gaz 53.06 kg CO2/MMBtu, elektrik sektörü kömürü 95.52 kg CO2/MMBtu"
  - title: "MISO day-ahead ex-post LMP dosyası, 2026-10-30"
    url: "https://docs.misoenergy.org/marketreports/20261030_da_expost_lmp.csv"
    section: "INDIANA.HUB saatlik LMP, 2026-12-28'de okundu"
  - title: "EIA Form EIA-923 Instructions"
    url: "https://www.eia.gov/survey/form/eia_923/instructions.pdf"
    section: "Disclosure of Information, s. 40: nonutility santrallerin teslim yakıt maliyeti gizlidir"
  - title: "EIA Form EIA-860 Instructions"
    url: "https://www.eia.gov/survey/form/eia_860/instructions.pdf"
    section: "Disclosure of Information: Tested Heat Rate gizlidir"
quiz:
  - q: "Power is 50 dollars/MWh. Hub gas is 4.00 dollars/MMBtu, and basis plus transport is 0.50 dollars/MMBtu. The heat rate is 7.8 MMBtu/MWh and VOM is 2 dollars/MWh. There is no carbon program. What is the plant's spark spread in dollars/MWh?"
    choices: ["18.80", "14.90", "12.90", "13.00"]
    answer: 2
    why: "Use the delivered fuel price: 7.8 × (4.00 + 0.50) = 35.10. Then 50 - 35.10 - 2 = 12.90. 18.80 is the EIA-style gross spark, with no basis and no VOM. 14.90 leaves out only the VOM. The gross number is a market observation, not the plant's margin."
  - q: "At the same prices (power 50, hub gas 4.00, delivered gas 4.50, VOM 2), does a 10,975 Btu/kWh gas turbine make money in that hour?"
    choices: ["Yes, because 50 / 4.00 = 12.5 and 10.975 is below that", "No, because the right threshold is (50 - 2) / 4.50 = 10.67 and the spark is -1.39 dollars/MWh", "Yes, because a gas turbine starts fast and the EIA benchmark is 7.0"]
    answer: 1
    why: "The gross ratio of 12.5 leaves out the costs the plant actually faces. The net implied heat rate is 10.67. A unit below that threshold makes money, and a unit above it loses. Check: 50 - 10.975 × 4.50 - 2 = -1.39. At the same prices a 7.8 CC earns 12.90."
  - q: "A 7.5 MMBtu/MWh gas unit sits in a RGGI state. The allowance price is 37.65 dollars per short ton. What is the carbon cost in dollars/MWh?"
    choices: ["14.97", "16.46", "13.59"]
    answer: 1
    why: "RGGI prices in short tons, so the factor has to be 116.65 / 2,000 = 0.0583 short tons/MMBtu: 7.5 × 0.0583 × 37.65 = 16.46. 14.97 multiplies the metric 0.053 factor by a short ton price and comes out about 9 percent low."
  - q: "An annual report shows an on-peak spread of 28 dollars/MWh at a 7.0 heat rate and 10 dollars/MWh at a 10.0 heat rate. Gas is 4.50 dollars/MMBtu. The spread is a linear function of the heat rate. What are the emissions-adjusted implied heat rate and the emissions component?"
    choices: ["15.56 MMBtu/MWh, emissions 0", "11.67 MMBtu/MWh, emissions 1.50 dollars/MMBtu", "11.67 MMBtu/MWh, emissions 6.00 dollars/MMBtu"]
    answer: 1
    why: "The slope is (28 - 10) / 3 = 6.00, which is the effective fuel cost: gas plus emissions. Emissions are 6.00 - 4.50 = 1.50. The intercept is 28 + 7 × 6 = 70, which is the power price. The ratio is 70 / 6 = 11.67. 15.56 divides 70 by gas alone and leaves out carbon. The same method gives 10,645 Btu/kWh for 2025 in ISO-NE Table 4-2."
  - q: "In the EIA table, PJM Western Hub is 28.17 dollars/MWh and TETCO M3 gas is 1.22 dollars/MMBtu. The ratio comes out at 23.09. With Henry Hub at 2.70, the same ratio is 10.43. Which reading is most accurate?"
    choices: ["A plant with a 23 MMBtu/MWh heat rate is setting the price in the region", "The Henry Hub ratio is correct, because 10.43 looks like a real gas unit", "This number is a ratio, not a plant. The choice of hub changes the result, and a ratio this high suggests gas at that hub price was not marginal that day"]
    answer: 2
    why: "Average tested heat rates for gas units run from 7.5 to 11. 23 is not a physical unit. The ratio is one price divided by another, and it more than halves when you pick the other gas point. The Henry Hub ratio looks like a real unit only because the gas point is the wrong one. This table cannot separate basis, scarcity and other fuels from one another."
---

A spark spread is the money a gas plant keeps when it sells one MWh of electricity and buys the gas it needs to make that MWh. The heat rate is the fuel burned to produce one MWh. The implied heat rate turns the question around: at these power and gas prices, how efficient does a plant have to be to break even? In the US these numbers are the standard translation between gas and power. Plant owners read their margins with them, traders quote with them, and market monitors read the price regime with them. In New England gas is still the marginal fuel that sets the price (ISO-NE IMM, 2025 report). There in 2025 the on-peak price was 80.69 dollars/MWh and the effective fuel cost was 7.58 dollars/MMBtu. Dividing one by the other gives 10,645 Btu/kWh. None of these is a settlement price, and nobody pays a spark spread bill. This lesson works through the formulas, the units and the published tables step by step.

## How it works

**Heat rate.** A plant burns MMBtu and produces MWh. The heat rate is the ratio of that conversion. It is written two ways: 7,000 Btu/kWh and 7.0 MMBtu/MWh are the same number. A lower heat rate means a more efficient plant. One kWh is equal to 3,412 Btu of heat, so a 7.0 unit runs at about 48.7 percent efficiency.

**Spark spread.** You subtract the fuel cost from the power price. EIA's definition is the simplest form and uses only two prices. EIA also states its own limits: pipeline costs, fuel financing and other variable costs are left out. For the plant's real margin, three things are added: the cost of getting gas to the plant (basis, the difference between the hub and the delivery point), VOM (variable O&M, the variable operating and maintenance cost) and carbon where it applies.

**Dark spread.** The same structure for a coal plant. Coal is sold by the ton, while the plant burns MMBtu, so you first divide the price by the heat content. The versions with carbon are known in the market as the clean spark and the clean dark.

**Implied heat rate.** You set the spark spread to zero and solve for the heat rate. The result is a threshold. A unit with a heat rate below it makes money, and a unit above it loses. The number is not a plant but a ratio of two prices. It still helps read the regime. Between 7 and 11 suggests gas may be marginal. Far above that points to scarcity, another fuel or the wrong hub pair. Far below suggests renewables are on the margin or that gas has become more expensive than the market can pay. This range is our reading, not a tariff rule.

**Two legs.** ICE's product list has spark spread contracts for the UK and Germany, but none for the US (read 2026-12-28). On ICE, a US spark spread is built from two legs: a power position and a gas position. The closest US product on the list is the "ERCOT Panhandle Heat Rate" contracts on NGX. The gas leg has to match the plant's delivery point. A PJM Western Hub spark is built with a regional gas index, not with Henry Hub.

**Pass-through to price.** When a gas unit is marginal, the LMP is roughly the heat rate times delivered gas, plus adders. That is why a 1 dollar rise in gas raises power by about the marginal unit's heat rate. The mechanics of that link are the subject of the next lesson.

## Calculation

::: formul
$$SS = P - HR\,(G + B_g) - V - HR\,e_g\,A$$

$$DS = P - HR_c\,\frac{p_c}{h_c} - V_c - HR_c\,e_c\,A$$

$$IHR = \frac{P}{G}, \qquad IHR^{net} = \frac{P - V}{G + B_g}, \qquad IHR^{tam} = \frac{P - V}{G + B_g + e_g A}$$

$$\eta = \frac{3{,}412}{HR \times 1000} = \frac{3.412}{HR}$$

$$E = e_g A, \qquad IHR^{e} = \frac{P}{G + E}, \qquad SS(HR) = P - HR\,(G + E)$$

$$LMP^{adj} = LMP \times \frac{G_{ref}}{G}$$
:::

$IHR^{tam}$, the full threshold, comes from setting $SS = 0$ in the first equation and solving for $HR$. The NYISO monitor publishes this form, without basis, as the implied marginal heat rate. Its example is $(40 - 3) / (3 + 13 \times 0.06) = 9.8$. EIA's formula is the first equation with $B_g = V = A = 0$ and $HR = 7.0$. The fifth line is the ISO-NE monitor's emissions-adjusted form. It has no VOM and no basis. $SS(HR)$ is a straight line in the heat rate: its intercept is $P$ and its slope is $-(G + E)$. This line is what lets us recover the hidden inputs from a published table.

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $SS$ | Spark spread | dollars/MWh | EIA, 2013-02-08. The basis, VOM and carbon terms extend the same structure |
| $DS$ | Dark spread | dollars/MWh | The same structure, for coal. Not an EIA definition |
| $P$ | Power price, hub or zone | dollars/MWh | ICE or ISO price |
| $HR$ | Heat rate of the gas unit | MMBtu/MWh | EIA Table 8.2, benchmark values below |
| $G$ | Gas hub price | dollars/MMBtu | Regional spot index |
| $B_g$ | Gas basis plus transport | dollars/MMBtu | Plant-specific |
| $V$, $V_c$ | VOM | dollars/MWh | Plant-specific |
| $e_g$, $e_c$ | Emission factor | t CO2/MMBtu | EIA 116.65 lb/MMBtu; EPA 53.06 and 95.52 kg/MMBtu |
| $A$ | Allowance price | dollars/t | RGGI short ton, western programs metric ton |
| $p_c$ | Coal price | dollars/short ton | Coal-specific, illustrative in the example |
| $h_c$ | Heat content of the coal | MMBtu/short ton | Coal-specific |
| $HR_c$ | Heat rate of the coal unit | MMBtu/MWh | EIA Table 8.2 |
| $IHR$ | Gross implied heat rate | MMBtu/MWh | From EIA's two prices |
| $IHR^{net}$ | Threshold including VOM and delivered gas | MMBtu/MWh | From the $SS$ equation, without carbon |
| $IHR^{tam}$ | Threshold including VOM, delivered gas and carbon | MMBtu/MWh | NYISO monitor, Figure A-3, footnote 208, without basis |
| $IHR^{e}$ | Emissions-adjusted implied heat rate | MMBtu/MWh | ISO-NE AMR, footnotes 131, 132 |
| $\eta$ | Efficiency, gross | ratio | 3,412 Btu/kWh, EIA |
| $E$ | Carbon cost per MMBtu | dollars/MMBtu | ISO-NE AMR Table 4-2 |
| $LMP^{adj}$ | LMP adjusted for the gas price | dollars/MWh | ISO-NE AMR, footnote 133 |
| $G_{ref}$ | Gas price in the reference year | dollars/MMBtu | ISO-NE AMR, footnote 133 |

**Unit rule.** $e_g$ and $A$ must use the same ton. For gas the short ton factor is 116.65 / 2,000 = 0.058325. The metric factor from EPA is 0.05306. The gap between them is about 10 percent. In RGGI one allowance is one short ton. California and Washington use metric tons.

**Benchmark heat rates depend on the publisher.**

| Publisher | Value, Btu/kWh | What for | Efficiency |
|---|---:|---|---:|
| EIA benchmark | 7,000 | "Fairly new and efficient" combined cycle | 48.7% |
| ISO-NE IMM | 6,451 | New entrant unit | 52.9% |
| ISO-NE IMM | 7,800 | Typical gas unit | 43.7% |
| EIA Table 8.2, 2025 | 7,535 | Combined cycle, tested | 45.3% |
| EIA Table 8.2, 2025 | 10,293 | Gas steam | 33.1% |
| EIA Table 8.2, 2025 | 10,975 | Gas turbine | 31.1% |
| EIA Table 8.2, 2025 | 13,145 | Petroleum gas turbine | 26.0% |
| EIA Table 8.2, 2025 | 10,319 | Petroleum steam | 33.1% |
| EIA Table 8.2, 2025 | 10,040 | Coal steam | 34.0% |
| NYISO monitor | 8,000 and 11,000 | Thresholds for counting hours | |
| Texas, 16 TAC §25.509 | 10,000 | Peaking Operating Cost = 10 × gas index | 34.1% |

**Where markets differ.** As the table shows, the reference heat rate depends on the publisher. In Texas the number 10 is a rule, not an estimate. The Cornell copy of the rule runs to the 2023-12-20 amendment, and the text may lag the market design. Carbon enters only where there is a program, such as the RGGI states, California and Washington. Outside a program, $A = 0$. The gas leg varies by region, and so does the power hub.

## Example

::: ornek
**Example 1: PJM Western Hub, real power, illustrative gas.** Power is the 64.89 dollar weighted average in ICE's next-day PJM WH Real Time Peak product (traded 2026-10-26, delivered 2026-10-27). Gas is 3.10 dollars, basis 0.45 dollars, the heat rate 7.0, VOM 3 dollars, and carbon is illustrative at an $e_g$ of 0.053 t/MMBtu and 22 dollars per metric ton.

1. EIA-style gross: $64.89 - 7 \times 3.10 = 64.89 - 21.70 = 43.19$ dollars/MWh.
2. Delivered gas: $64.89 - 7 \times 3.55 = 64.89 - 24.85 = 40.04$ dollars/MWh.
3. After VOM: $40.04 - 3 = 37.04$ dollars/MWh.
4. Emissions: $7 \times 0.053 = 0.371$ t/MWh. Cost $0.371 \times 22 = 8.16$ dollars/MWh. Clean spark **28.88 dollars/MWh**.
5. Gross implied heat rate: $64.89 / 3.10 = 20.93$ MMBtu/MWh.
6. Net threshold: $(64.89 - 3) / 3.55 = 17.43$ MMBtu/MWh.
7. Threshold with carbon: $61.89 / (3.55 + 0.053 \times 22) = 13.12$ MMBtu/MWh. Check: at this heat rate the clean spark comes out at 0.00.
8. Efficiency: $3{,}412 / 7{,}000 = 48.7\%$.

If the same 22 dollars were a RGGI short ton price, the factor would be 0.058325. The cost would be 8.98 and the clean spark 28.06 dollars/MWh. The difference is 0.82 dollars/MWh.

With a real price: the RGGI 2026-12-02 auction cleared at 38.52 dollars per short ton. That is about 42.46 dollars per metric ton. For a 7.0 unit, carbon is $7 \times 0.058325 \times 38.52 = 15.73$ dollars/MWh.
:::

::: ornek
**Example 2: dark spread and the gas-coal order, illustrative inputs.** The same power price of 64.89 dollars. Coal at 52 dollars per short ton, 22 MMBtu/short ton, a heat rate of 10.5, VOM 4.50 dollars, $e_c$ of 0.0956 t/MMBtu (EPA's factor is 0.09552), and carbon at 22 dollars per metric ton.

1. Fuel: $52 / 22 = 2.364$ dollars/MMBtu.
2. Dark spread: $64.89 - 10.5 \times 2.364 - 4.50 = 64.89 - 24.82 - 4.50 = 35.57$ dollars/MWh.
3. Emissions: $10.5 \times 0.0956 = 1.0038$ t/MWh. Cost $22.08$ dollars/MWh. Clean dark **13.49 dollars/MWh**.

Without carbon, gas gives 37.04 and coal 35.57. Gas is already ahead, by 1.47. A 22 dollar carbon price widens the gap to 15.39, because coal emits about 2.7 times as much CO2 per MWh as gas.

When does the order flip? Without carbon the two spreads are equal at a delivered gas price of 3.76 dollars. Set gas at 4.50 dollars. The spark drops to 30.39, and coal moves ahead at 35.57. The carbon price that equalizes them:

$$A^{*} = \frac{35.57 - 30.39}{1.0038 - 0.371} = 8.19 \text{ \$/t}$$

At this price both are 27.35 dollars/MWh. At 22 dollars the order turns back in favor of gas: 22.23 against 13.49.
:::

::: ornek
**Example 3: the EIA spot table, real data.** Read on 2026-12-28. The page is dated 2026-12-23 and heads the table "for Delivery Today". The Spark 7.0 column is our calculation, and the EIA column is the published value. The last two columns are the fuel cost and margin at the 2025 average CC heat rate of 7.535. All are gross.

| Gas / power point | Gas | Power | Spark 7.0 | EIA | IHR | Fuel 7.535 | Margin |
|---|---:|---:|---:|---:|---:|---:|---:|
| Algonquin / Mass Hub | 1.40 | 32.18 | 22.38 | 22.38 | 22.99 | 10.55 | 21.63 |
| Transco Z6 NY / Zone J | 1.19 | 34.38 | 26.05 | 26.03 | 28.89 | 8.97 | 25.41 |
| TETCO M3 / PJM Western Hub | 1.22 | 28.17 | 19.63 | 19.63 | 23.09 | 9.19 | 18.98 |
| Chicago / Illinois Hub | 2.03 | 21.31 | 7.10 | 7.11 | 10.50 | 15.30 | 6.01 |
| Henry Hub / Entergy | 2.70 | 23.50 | 4.60 | 4.59 | 8.70 | 20.34 | 3.16 |
| Ship Channel / Houston Zone | 2.01 | 14.50 | 0.43 | 0.40 | 7.21 | 15.15 | −0.65 |
| San Juan / Palo Verde | 2.24 | 23.00 | 7.32 | 7.30 | 10.27 | 16.88 | 6.12 |
| SoCal Border / SP15 | 2.95 | 33.75 | 13.10 | 13.13 | 11.44 | 22.23 | 11.52 |
| PG&E Citygate / NP15 | 3.54 | 51.00 | 26.22 | 26.25 | 14.41 | 26.67 | 24.33 |
| Sumas / Mid-Columbia | 2.65 | 42.00 | 23.45 | 23.45 | 15.85 | 19.97 | 22.03 |

First row: $7 \times 1.40 = 9.80$, $32.18 - 9.80 = 22.38$, $32.18 / 1.40 = 22.99$. Our calculation matches EIA within 0.03 dollars on all ten rows. That gap is consistent with rounded inputs.

The median IHR is 12.92, and the range runs from 7.21 to 28.89. Four rows (Houston, Louisiana, Palo Verde and Illinois) fall between 7 and 11, where a gas unit burning that hub's gas could be setting the price. In Houston the ratio of 7.21 is below 7.535. EIA's spark spread is still positive at 0.40, but an average CC loses 0.65 dollars/MWh even before VOM. The three Northeast rows are all near or above 23, and no gas unit has such a heat rate. Read literally, gas at those hub prices was not setting the power price. Likely reasons are plants on other pipelines, scarcity or other fuels. This data cannot tell them apart.
:::

::: ornek
**Example 4: New England 2021-2025, real data.** ISO-NE IMM Table 4-2 publishes spreads from the day-ahead on-peak LMP and the annual gas price at six heat rates: 6.451, 7.0, 7.8, 8.0, 9.0, 10.0. It does not print the emissions cost. We recover it from the spread line.

For 2025, two points are enough: 27.63 at 7.0 and 4.89 at 10.0.

1. Slope: $(27.63 - 4.89) / 3 = 7.58$ dollars/MMBtu. This is the effective fuel cost.
2. Intercept: $27.63 + 7 \times 7.58 = 80.69$ dollars/MWh. This is the power price.
3. Emissions: $7.58 - 6.27 = 1.31$ dollars/MMBtu.
4. Emissions check: the RGGI 2025 average was 22.38 dollars per short ton. $22.38 \times 116.65 / 2{,}000 = 1.305$ dollars/MMBtu. That is within 0.005 dollars of the derived 1.310.
5. $IHR^{e}$: $80.69 / 7.58 = 10.645$ MMBtu/MWh, or 10,645 Btu/kWh, an efficiency of 32%. The published value is the same.
6. Check at 7,800: $80.69 - 7.8 \times 7.58 = 21.57$ dollars/MWh. The published value is the same. At this heat rate carbon comes to $7.8 \times 1.31 = 10.22$ dollars/MWh.

Five years, with a linear fit to six points (largest residual 0.006):

| Year | Gas | Intercept | Slope | Derived $E$ | Derived $IHR^{e}$ | Published | Gross $P/G$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 2021 | 4.62 | 51.77 | 5.185 | 0.565 | 9,985 | 9,985 | 11.21 |
| 2022 | 9.28 | 92.17 | 10.074 | 0.794 | 9,150 | 9,150 | 9.93 |
| 2023 | 3.04 | 41.02 | 3.830 | 0.790 | 10,711 | 10,710 | 13.49 |
| 2024 | 3.06 | 46.62 | 4.286 | 1.226 | 10,878 | 10,878 | 15.24 |
| 2025 | 6.27 | 80.69 | 7.580 | 1.310 | 10,645 | 10,645 | 12.87 |

In 2025 the gross ratio is 12.87 and the emissions-adjusted ratio is 10.645. Carbon pulls the true threshold down by about 2,200 Btu/kWh.

**Pass-through rate.** From 2024 to 2025 gas rose by 3.21 and the on-peak price rose by 34.07. That is 10.61 dollars/MWh per dollar. But the 2025 price includes FERP (Forecast Energy Requirement Price, the component that entered the price with the day-ahead ancillary services market in March 2025), and the 2024 price does not. Without FERP the 2025 price is 75.67. The increase becomes 29.05 and the rate 9.05. The honest range is 9 to 10.6, and it rests on a single year-to-year change.

**LMP adjusted for the gas price.** To separate out the effect of gas, the monitor multiplies the LMP by the ratio of reference-year gas to current gas. With annual averages and a 2021 reference, roughly: $80.69 \times 4.62 / 6.27 = 59.46$ dollars/MWh. This only illustrates the method. The monitor uses load-weighted prices and publishes 54.68 dollars/MWh for the 2025 day-ahead market. Its footnote gives the reference year as 2020, while Figure 4-7 says 2021. The number fits 2021: $54.68 \times 6.27 / 4.62 = 74.21$ dollars, close to the load-weighted day-ahead price of 78.44 once FERP (3.95 on average) is taken out.
:::

::: dikkat
**An implied heat rate is not a plant.** The same PJM Western Hub price gives 23.09 with TETCO M3 and 10.43 with Henry Hub at 2.70. Both are arithmetically correct. The hub pair determines the result as much as the price does. When you quote the ratio, name both points.
:::

::: dikkat
**The gross ratio overstates the true heat rate even when gas is marginal.** VOM and carbon are inside the price, but the gross ratio strips out neither. In New England in 2025 the carbon adjustment alone brings 12.87 down to 10.645.
:::

::: dikkat
**A spark spread is not the value of a plant.** Even when the spread is positive in some hours, the plant pays start and no-load costs and must respect its minimum run time. On MISO INDIANA.HUB day-ahead prices for 2026-10-30, an illustrative 500 MW unit (gas at 5.10 dollars, marginal cost 38.70 dollars) sees 59,105 dollars without frictions. With an 18,000 dollar start, 450 dollars/hour no-load and a 4-hour minimum run, the value falls to 25,303 dollars. Frictions take 57 percent. The share is specific to these inputs; the direction is general.
:::

## Lab

Hold gas at 3.10 dollars, raise basis to 1.40 dollars so delivered gas is 4.50 dollars, and move carbon between 0 and 22 dollars to find the point where the spark and the dark trade places.

{{lab:spark-spread}}

## Where you see it in the data

::: veri
**EIA Daily Prices.** The [spot table](https://www.eia.gov/todayinenergy/prices.php) gives gas prices, power prices and the spark spread at 7,000 Btu/kWh for ten regions. The calculation is ready-made here. The table is for delivery on the day it is posted, so note the date at the top of the page.

**EIA, ICE power file.** `ice_electric-2026.xlsx`, from the [wholesale page](https://www.eia.gov/electricity/wholesale/). Fields: `Price hub`, `Trade date`, `Delivery start date`, `Delivery end date`, `High price $/MWh`, `Low price $/MWh`, `Wtd avg price $/MWh`, `Change`, `Daily volume MWh`, `Number of trades`, `Number of counterparties`. Hubs: Indiana Hub RT Peak, Mid C Peak, NP15 EZ Gen DA LMP Peak, Nepool MH DA LMP Peak, PJM WH Real Time Peak, Palo Verde Peak, SP15 EZ Gen DA LMP Peak. EIA's page also lists ERCOT North, but the 2026 file has no rows for it.

**ISO-NE IMM Annual Markets Report.** Table 4-2: on-peak LMP, gas, implied heat rate and spreads at six heat rates for each year. The 2025 row uses the day-ahead on-peak LMP including FERP.

**NYISO State of the Market, Appendix.** Figure A-3 gives the monthly implied marginal heat rate by zone, after VOM and RGGI cost. Figure A-5 tracks the hours above the 8 and 11 MMBtu/MWh thresholds.

**Heat rate.** EIA Electric Power Annual Table 8.2 gives fleet averages. By plant, EIA-923 gives fuel burned and generation, so you can compute an operating heat rate. EIA withholds the tested heat rates reported on Form EIA-860.

**Not published.** EIA withholds the delivered fuel cost of nonutility plants (Form EIA-923). Tolling agreement terms are rarely public.
:::
