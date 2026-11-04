---
id: lng-netback
track: gaz
title: "LNG: FOB prices and netbacks"
minutes: 20
status: taslak
as_of: 2026-11-01
updated: 2026-11-04
labs: []
source_metadata_lang: tr
sources:
  - title: "Cheniere, uzun vadeli SPA basın bülteni (Ekim 2026)"
    url: "https://lngir.cheniere.com/news-events/press-releases/detail/348/cheniere-signs-long-term-sale-and-purchase-agreements-to"
    section: "Fiyat yapısı: Henry Hub endeksi artı sabit ücret, FOB"
  - title: "DOE, Natural Gas Imports and Exports Monthly, Ağustos 2026 (22 Ekim 2026'da yayımlandı)"
    url: "https://www.energy.gov/sites/default/files/2026-10/Natural%20Gas%20Imports%20and%20Exports%20Monthly%20August%202026.pdf"
    section: "Terminal bazında FOB ihraç fiyatları ve FOB tanımı"
  - title: "EIA, Today in Energy (2026-03-03): 2025 LNG SPA'ları"
    url: "https://www.eia.gov/todayinenergy/detail.php?id=67264"
    section: "SPA yapısı: FOB payı, süre, Henry Hub endeksi; 40 mtpa = 5,2 Bcf/d"
  - title: "EIA, Today in Energy (2026-04-28): Hormuz sonrası küresel fiyatlar"
    url: "https://www.eia.gov/todayinenergy/detail.php?id=67604"
    section: "TTF, JKM ve Henry Hub, 24 Nisan 2026'da biten hafta"
  - title: "EIA, Today in Energy (2026-09-01): 2026 ilk yarısı"
    url: "https://www.eia.gov/todayinenergy/detail.php?id=68064"
    section: "1H26 TTF 14,74, JKM 15,56 USD/MMBtu; LNG ihracatı 17,4 Bcf/d"
  - title: "EIA, Henry Hub Natural Gas Spot Price, aylık seri"
    url: "https://www.eia.gov/dnav/ng/hist/rngwhhdM.htm"
    section: "Ocak-Haziran ve Ağustos 2026 aylık ortalamaları"
  - title: "NETL, Life Cycle GHG Perspective on Exporting LNG From the United States: 2019 Update"
    url: "https://www.energy.gov/sites/prod/files/2019/09/f66/2019%20NETL%20LCA-GHG%20Report.pdf"
    section: "Exhibit 5-9 ve 5-10: gemi parametreleri ve rotalar"
  - title: "ICE, Gulf Coast LNG (Platts) 1st Line Financial Future, sözleşme şartnamesi"
    url: "https://www.ice.com/api/productguide/spec/72270573/pdf"
    section: "Settlement: Platts FOB Gulf Coast Marker"
  - title: "ICE, TTF USD/MMBtu 1st Line, sözleşme şartnamesi"
    url: "https://www.ice.com/api/productguide/spec/68361290/pdf"
    section: "Settlement: günlük TTF settlement ortalaması, WM/Refinitiv kuru"
  - title: "ICE, JKM LNG, sözleşme şartnamesi"
    url: "https://www.ice.com/api/productguide/spec/6753280/pdf"
    section: "Settlement: Platts günlük değerlendirmesinin ortalaması"
  - title: "15 USC 717b, Natural Gas Act section 3"
    url: "https://www.law.cornell.edu/uscode/text/15/717b"
    section: "§717b(a) ve §717b(e)"
  - title: "DOE HGEO, doğal gaz ve LNG ihracat izni"
    url: "https://www.energy.gov/hgeo/how-obtain-authorization-import-andor-export-natural-gas-and-lng"
    section: "NGA section 3 izni"
  - title: "DOE, Rescission of Policy Statement on Export Commencement Deadlines (2025-04-02)"
    url: "https://www.federalregister.gov/documents/2025/04/02/2025-05592/rescission-of-policy-statement-on-export-commencement-deadlines-in-authorizations-to-export-natural"
    section: "2023 politikasının kaldırılması"
  - title: "FERC NOPR, RM26-2-001, Authorizations for Certain Activities at LNG Plants (2026-10-20, öneri)"
    url: "https://www.federalregister.gov/documents/2026/10/20/2026-21443/authorizations-for-certain-activities-at-liquefied-natural-gas-plants"
    section: "LNG blanket programı; görüş son tarihi 21 Aralık 2026"
  - title: "EIA, U.S. Liquefaction Capacity File, 3. çeyrek 2026 (dosya tarihi 2026-10-01)"
    url: "https://www.eia.gov/naturalgas/importsexports/liquefactioncapacity/U.S.liquefactioncapacity_2026_Q3.xlsx"
    section: "İnşa halindeki kapasite, terminal durumu"
  - title: "EIA, Natural Gas Weekly Update (son sayı 2026-01-22)"
    url: "https://www.eia.gov/naturalgas/weekly/"
    section: "Ocak 2026 feedgas boru hattı alımları; rapordan çıkış duyurusu"
  - title: "EIA, Today in Energy (2026-04-23): Golden Pass"
    url: "https://www.eia.gov/todayinenergy/detail.php?id=67564"
    section: "Nominal ve peak kapasite"
  - title: "NGI, Freeport LNG feedgas kesintisi (2026-10-27, yalnız giriş paragrafı okundu)"
    url: "https://naturalgasintel.com/news/freeport-lng-feedgas-cuts-knock-us-demand-from-recent-highs/"
    section: "Giriş paragrafı"
quiz:
  - q: "The destination price is 10.00 dollars per MMBtu, regas 0.40, yield 0.96 and freight 0.50 dollars per loaded MMBtu. What is the netback?"
    choices: ["9.100", "8.716", "8.736", "9.216"]
    answer: 1
    why: "The order matters: subtract regas first, then apply yield, and subtract freight last and in full. (10.00 − 0.40) × 0.96 − 0.50 = 8.716. 9.100 skips yield. 9.216 skips freight. 8.736 also multiplies freight by yield, but freight was computed on loaded energy and is paid in full because the ship is chartered."
  - q: "Henry Hub is 3.00, α is 1.15 and β is 2.50 dollars per MMBtu. β is paid even if the cargo is cancelled. The cargo's netback is 5.00. What does the buyer do?"
    choices: ["Cancels, because the total cost of 5.95 is above the netback", "Lifts, because 5.00 > 3.45", "Is indifferent, because it loses money either way", "Cancels, because 5.00 < 2.50 + 3.00"]
    answer: 1
    why: "β is paid either way, so it does not enter the decision. The comparison is between N and αHH: 5.00 > 1.15 × 3.00 = 3.45. Lifting gives 5.00 − 3.45 − 2.50 = −0.95. Cancelling gives −2.50. Even a loss-making cargo gets lifted, because lifting recovers part of the fee already paid. 5.95 is the threshold for the long-term contract to pay off, not for the cargo decision."
  - q: "In the example, the ship's charter rises from 60,000 to 90,000 dollars per day. All other inputs stay the same. How do the Rotterdam and Shanghai netbacks rank?"
    choices: ["Asia stays ahead by 0.043, because the charter hits both routes equally", "Asia pulls ahead by 0.120, because its price is higher", "The two routes tie", "Europe pulls ahead by 0.120, because the long route pays the charter for more days"]
    answer: 3
    why: "Charter is paid per day. The Rotterdam round trip takes 24.05 days and the Shanghai one 45.36. Freight becomes 0.552 and 1.296. The netbacks come out at 13.281 and 13.161, a gap of 0.120 in Europe's favor. High ship rates push cargoes toward the short route. Asia's 0.043 edge was already very thin."
  - q: "In August 2026, DOE's average FOB price was 7.63 and Henry Hub was 2.78. With α = 1.15, the implied β is 4.433. What do you conclude?"
    choices: ["The typical liquefaction fee is 4.43 dollars per MMBtu", "Terminals raised their fees in August", "The average may include spot-priced sales and commissioning cargoes, so this number is not a pure contract fee", "DOE's price includes shipping"]
    answer: 2
    why: "The average mixes contract and market sales. In the same month Calcasieu Pass showed 4.84 and Plaquemines 10.64. EIA still lists Plaquemines as Commissioning. DOE does not explain the gap, so this is an inference, not proof. DOE's price is FOB, so it excludes shipping. And α = 1.15 is an assumption."
  - q: "After Hormuz closed in 2026, TTF and JKM rose while Henry Hub fell 9%. How does the netback explain this?"
    choices: ["Terminals were already running full, so a higher netback could not create extra feedgas demand", "US LNG exports were halted", "A high netback lowers Henry Hub by formula", "FERC limited export authorizations"]
    answer: 0
    why: "Whatever the margin, a netback cannot pull more gas than terminal capacity allows. With a margin around 9 dollars per MMBtu, terminals were already full. The extra margin stayed with the cargo owner and did not reach Henry Hub as demand. EIA gives limited room to raise exports and ample storage and supply as the reasons. This holds in the short run. As new capacity arrives, the link can change."
---

The FOB (free on board) price is what an LNG buyer pays when the cargo is loaded onto the ship at a US terminal. LNG is liquefied natural gas. The netback is what the same cargo would be worth back at the loading port if it were sold in a destination market. Both are quoted in USD/MMBtu. The gap between them tells you where a flexible cargo will go and whether it gets lifted at all. This matters for the power market too. US LNG exports averaged 17.4 Bcf/d in the first half of 2026, up 23% (EIA, 2026-09-01). That gas is demand drawn from inside the US. Henry Hub, in turn, is the main reference for a gas plant's fuel cost. The netback is the tool for seeing whether global prices reach that reference.

## How it works

**The chain.** The terminal takes gas from a pipeline, liquefies it and loads it onto a ship. The ship sails to the destination market, and part of the cargo boils off on the way. At the destination the cargo is unloaded and turned back into gas (regasification, or regas). Then the empty ship sails back.

**The contract.** This trade rests on the SPA (sale and purchase agreement, a long-term sales contract). The SPA sets the volume, the term, the price and the liquefaction fee. It is also a condition for the project's final investment decision (FID). According to EIA, more than 90% of the volumes signed in 2025 were FOB, and about 95% had 20-year terms. 56% of the volume was confirmed as Henry Hub indexed, against 67% in 2024 (EIA, 2026-03-03). A recent example appears in Cheniere's October 2026 release: "A purchase price indexed to the Henry Hub price plus a fixed fee".

**Who earns what.** Under FOB, the ship and freight are the buyer's cost. The terminal developer earns a fixed liquefaction fee. Henry Hub risk passes to the buyer through the formula. The gap between the destination price and the FOB cost also stays with the buyer. So when the netback rises, the terminal's fee does not change.

**What the netback asks.** The question is this: if I take this cargo to Rotterdam or to Shanghai, what do I have left at the loading port after regas, losses and freight? The route with the highest netback wins. At a very low destination price a second question comes up: is the cargo worth lifting at all?

**The lifting decision.** In the usual structure the fixed fee is paid even if the cargo is cancelled. The notes rest on a secondary source for this; it was not read from a contract text. Under this structure the fixed fee is a sunk cost and does not enter the cargo decision. The decision compares only the netback with the variable cost tied to Henry Hub.

**Why it does not show up in Henry Hub.** The Strait of Hormuz closed on 2026-02-28. That affected more than 10 Bcf/d of LNG, about 20% of global LNG. TTF, the European reference, and JKM, the Asian reference, rose. Henry Hub fell 9%. EIA gives the reason: "due to limited opportunities for increasing LNG exports in the near term and ample domestic seasonal natural gas storage and supply". The mechanism is simple. If terminals are full, a higher netback cannot pull in more feedgas (the gas entering the terminal). The extra value stays with the cargo owner. This holds in the short run. About 15 Bcf/d of nominal capacity is under construction (EIA Liquefaction File, 2026-10-01). How much LNG raises Henry Hub in the long run is an open debate, and the notes do not settle it.

**Two federal gates.** DOE authorizes gas exports (Natural Gas Act section 3). FERC decides on the siting and construction of the terminal (15 USC 717b(e)). About 86% of August 2026 LNG went to countries without a free trade agreement (FTA). So the authorization that matters commercially is the non-FTA one.

**Recent changes.**

| Date | Event | Status |
|---|---|---|
| 2025-04-02 | DOE rescinded its 2023 policy on export commencement deadlines and now reviews extensions case by case | In effect |
| 2026-02-28 | The Strait of Hormuz closed | EIA, 2026-04-28 |
| Week ending 2026-04-24 | TTF 14.80, JKM 16.02 USD/MMBtu | EIA, 2026-04-28 |
| First half of 2026 | LNG exports averaged 17.4 Bcf/d, up 23% | EIA, 2026-09-01 |
| 2026-10-20 | FERC proposed a blanket program for LNG facilities (RM26-2-001). Comments due by December 21 | Proposal, not in effect |
| 2026-10-26 and 27 | Freeport feedgas nearly stopped, then stayed sharply curtailed. Henry Hub spot printed 2.52 on October 26 | NGI lead and EIA; cause and effect not proven in the notes |

## Calculation

There is no tariff here. The price is written in a private contract. The formulas below combine the public structure with ship parameters.

**1. FOB price.** The price paid to the terminal is the index leg plus the fixed fee.

::: formul
$$P_{FOB} = \alpha \cdot HH + \beta$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $P_{FOB}$ | Free-on-board price | USD/MMBtu | DOE definition: "free on board (FOB) and include all costs of the LNG up to the point of export, including commodity costs and liquefaction fees" |
| $HH$ | Henry Hub reference | USD/MMBtu | Cheniere release; monthly series from EIA |
| $\alpha$ | Index coefficient | ratio | Contract-specific. The value 1.15 is not verified; see below |
| $\beta$ | Fixed fee | USD/MMBtu | Contract-specific. In the usual structure it is paid even on cancellation; not read from a contract text |

**2. Netback.** First compute the voyage, then the energy left, then the freight.

::: formul
$$d_L = \frac{km}{v_L \cdot 44{,}448}, \qquad d_B = \frac{km}{v_B \cdot 44{,}448}, \qquad T_{RT} = d_L + d_B + d_{port}$$

$$y = 1 - b\,d_L - h, \qquad f = \frac{Ch \cdot T_{RT} + C}{V_L}, \qquad V_L = Cap \cdot a \cdot e$$

$$N = (P_{DES} - g)\,y - f$$
:::

| Term | Meaning | Unit | Source or value |
|---|---|---|---|
| $P_{DES}$ | Destination price | USD/MMBtu | TTF, JKM; EIA |
| $g$ | Regas cost | USD/MMBtu | Illustrative 0.40 |
| $y$ | Yield, the share of loaded energy that is delivered | ratio | From the formula |
| $b$ | Boil-off, the daily evaporation loss | 1/day | NETL 2019: 0.001 |
| $h$ | Heel, the share left on board at unloading | ratio | NETL 2019: 0.025 |
| $km$ | One-way distance | km | NETL 2019: New Orleans-Rotterdam 8,990; Shanghai via Panama 18,544 |
| $v_L$, $v_B$ | Laden (full) and ballast (empty) speed | knot | NETL 2019: 19.5 and 20.9 |
| $44{,}448$ | km per day per knot, that is 1.852 × 24 | km/day | Unit conversion |
| $d_L$, $d_B$ | Laden and ballast sailing time | days | From the formula |
| $d_{port}$ | Total time in port | days | Illustrative 4 |
| $T_{RT}$ | Round-trip time | days | From the formula |
| $Ch$ | Charter, the ship hire rate | USD/day | Illustrative 60,000 |
| $C$ | Canal transit cost | USD | Illustrative 1,000,000 (Panama only) |
| $V_L$ | Loaded energy | MMBtu | From the formula |
| $Cap$ | Ship capacity | m³ | NETL range 150,000-180,000; illustrative 174,000 |
| $a$ | Usable volume | ratio | NETL 2019: 0.98 |
| $e$ | Energy density | MMBtu/m³ | Illustrative 23.0 |
| $f$ | Freight per loaded MMBtu | USD/MMBtu | From the formula |
| $N$ | FOB-equivalent netback | USD/MMBtu | From the formula |

Regas is paid on delivered energy, so it is multiplied by yield. Freight is fixed per ship. This formula has no separate fuel item, port fees or insurance. Adding them lowers the netback.

**3. Lift test and breakeven.** If β is sunk, the cargo is lifted when the condition on the left holds. The expression on the right solves the same condition for the destination price.

::: formul
$$N > \alpha \cdot HH \qquad\qquad P^{*}_{DES} = \frac{\alpha \cdot HH + f}{y} + g$$
:::

$P^{*}_{DES}$ is the lowest destination price at which lifting the cargo makes sense. The margin can be read two ways. For the cargo decision use $N - \alpha HH$; for the contract as a whole use $N - \alpha HH - \beta$.

**4. Indifference between two routes.** If route A's netback is $N_A$, the price market B has to reach is:

::: formul
$$P^{*}_{B} = \frac{N_A + f_B}{y_B} + g$$
:::

**How markets differ.**

| Topic | Difference | Source |
|---|---|---|
| Terminal | The August 2026 average FOB ranged from 4.84 to 10.64 USD/MMBtu | DOE |
| Route | A longer route loses more cargo: yield is 0.9646 to Rotterdam and 0.9536 to Shanghai | Calculation |
| TTF | A virtual point, traded in EUR/MWh. The USD/MMBtu 1st-line contract converts the average of daily settlements at the WM/Refinitiv rate | ICE |
| JKM | A Platts daily assessment; final settlement takes the average | ICE |
| US Gulf FOB | The ICE contract settles on "the Platts FOB Gulf Coast Marker (GCM)" | ICE |

To convert TTF, the units work like this: $P_{USD/MMBtu} = P_{EUR/MWh} \cdot k / 3{,}41214$. Here $k$ is the USD/EUR exchange rate and 3.41214 is MMBtu per MWh.

::: dikkat
**115% is not a verified number.** The value α = 1.15 in the notes is from memory. SEC filings and CME could not be accessed, and the Cheniere release does not state the coefficient. The β = 2.50 in the example is also an assumption. Do not use either one as a real contract value.
:::

## Example

::: ornek
**This is an example.** The prices are real: first-half 2026 TTF 14.74 and JKM 15.56 (EIA, 2026-09-01), and Henry Hub 3.87, the mean of the January-June 2026 monthly averages (EIA). Ship speed, boil-off, heel and distances come from NETL 2019. Charter, regas, canal cost, ship size, energy density and port time are illustrative. α = 1.15 and β = 2.50 are assumptions. The numbers were run in Python.

**Step 1, loaded energy.** $V_L$ = 174,000 × 0.98 × 23.0 = 3,921,960 MMBtu.

**Step 2, lifting cost.** $\alpha HH$ = 1.15 × 3.87 = 4.4505 USD/MMBtu.

**Step 3, the voyage.**

| | Rotterdam | Shanghai (Panama) |
|---|---:|---:|
| One-way distance, km | 8,990 | 18,544 |
| $d_L$, days | 10.37 | 21.40 |
| $d_B$, days | 9.68 | 19.96 |
| $T_{RT}$, days | 24.05 | 45.36 |

**Step 4, yield.** Rotterdam: $y$ = 1 − 0.001 × 10.37 − 0.025 = 0.9646. Shanghai: 1 − 0.001 × 21.40 − 0.025 = 0.9536. On the Rotterdam route 40,680 MMBtu boils off and 98,049 MMBtu stays on board as heel. Delivered energy is 3,783,231 MMBtu. On the Shanghai route boil-off is 83,911 MMBtu and delivery is 3,740,000 MMBtu.

**Step 5, freight.** Rotterdam: 60,000 × 24.0497 = 1,442,982 USD, so 1,442,982 / 3,921,960 = 0.368 USD/MMBtu. Shanghai: 60,000 × 45.3573 + 1,000,000 = 3,721,435 USD, so 0.949 USD/MMBtu. Of that total, 0.255 is the canal.

**Step 6, netback.**

| | Rotterdam | Shanghai (Panama) |
|---|---:|---:|
| Destination price | TTF 14.74 | JKM 15.56 |
| $P_{DES} - g$ | 14.34 | 15.16 |
| $(P_{DES} - g)\,y$ | 13.833 | 14.457 |
| $f$ | 0.368 | 0.949 |
| **$N$** | **13.465** | **13.508** |
| Value of yield loss | 0.507 | 0.703 |

To Rotterdam, the yield loss is larger than freight. To Shanghai, the long trip and the canal put freight ahead. Yield loss scales with price. With TTF at 5.00 it would fall to 0.163 on the Rotterdam route, while freight would stay the same.

**Step 7, margin.** Rotterdam: 13.465 − 4.4505 = 9.014 USD/MMBtu. Per cargo that is 9.014 × 3,921,960 = 35.35 million USD. Shanghai: 9.057 USD/MMBtu, or 35.52 million USD per cargo. After subtracting β = 2.50, the margins are 6.514 and 6.557.

**Step 8, where the Asian premium went.** JKM is 0.82 above TTF. The extra yield loss is 0.196 and the extra freight 0.581. That leaves 0.82 − 0.196 − 0.581 = 0.043. The cargo is close to indifferent. The indifference price is $P^{*}_{B}$ = (13.465 + 0.949) / 0.9536 + 0.40 = 15.515. So JKM has to beat TTF by 0.775. At a charter of 90,000 USD/day, Rotterdam comes to 13.281 and Shanghai to 13.161, and the ranking flips. Each 10,000 USD/day is worth 0.061 USD/MMBtu to Rotterdam and 0.116 to Shanghai.

**Step 9, the cancellation threshold.** At the August 2026 Henry Hub of 2.78, $\alpha HH$ = 3.197. On the Rotterdam route $P^{*}_{DES}$ = (3.197 + 0.368) / 0.9646 + 0.40 = 4.096 USD/MMBtu. With Henry Hub at 3.87 the threshold is 5.395. Now take a hypothetical cargo: TTF 3.50 and Henry Hub 2.78. The netback is (3.50 − 0.40) × 0.9646 − 0.368 = 2.622. Lifting gives 2.622 − 3.197 − 2.50 = −3.075. Cancelling gives −2.50. Cancelling is better by 0.575. If you also want to cover β, the threshold is 6.687, but the cargo decision does not look at that threshold.

**Step 10, unpacking the DOE price.** In August 2026 the actual average FOB was 7.63 and Henry Hub 2.78. With $\alpha$ = 1.15, the implied $\beta$ = 7.63 − 3.197 = 4.433. With $\alpha$ = 1.00 it is 4.85. The hypothetical 1.15 × 2.78 + 2.50 gives 5.70. The table below goes terminal by terminal. The FOB column is real; the last column rests on the α = 1.15 assumption.

| Terminal | FOB, USD/MMBtu | Implied β |
|---|---:|---:|
| Plaquemines | 10.64 | 7.443 |
| Corpus Christi | 8.05 | 4.853 |
| Cameron | 7.70 | 4.503 |
| Cove Point | 6.87 | 3.673 |
| Freeport | 6.50 | 3.303 |
| Sabine Pass | 6.44 | 3.243 |
| Elba | 6.35 | 3.153 |
| Golden Pass | 5.30 | 2.103 |
| Calcasieu Pass | 4.84 | 1.643 |

These gaps are not contract fees. The average also includes spot-priced sales and commissioning cargoes. EIA lists Plaquemines as Commissioning. DOE does not say why the prices differ, so this explanation is an inference.
:::

::: dikkat
**Keep the sunk fee out of the decision.** You cannot compare a 5.70 FOB cost with a 5.00 netback and conclude that the cargo gets cancelled. β is paid either way. The threshold is $\alpha HH$.

**A netback is not a Henry Hub forecast.** A margin of 9 dollars per MMBtu does not pull Henry Hub up. While capacity is full, that margin is the cargo owner's profit.

**The averages do not describe one moment.** The prices in the example are six-month averages. They are not the margin of any single cargo; they show the direction.
:::

## Where to find it in the data

::: veri
**DOE, Natural Gas Imports and Exports Monthly.** Gives FOB export prices by terminal and destination countries. August 2026 data came out on October 22: an average of 7.63 USD/MMBtu and exports of 514.6 Bcf, or 16.6 Bcf/d.

**EIA, Henry Hub Natural Gas Spot Price (`RNGWHHD`).** Monthly and daily series for $HH$.

**EIA, Today in Energy.** Weekly front-month values for TTF and JKM appear in its articles.

**EIA, Natural Gas Weekly Update (discontinued).** The last issue is January 22, 2026. It used pipeline receipts for mid-January feedgas: 16.3 Bcf/d. Since January 29 the Weekly Storage Report Supplement has replaced it. The notes did not read the new supplement, so whether it carries a feedgas field is unknown.

**EIA, U.S. Liquefaction Capacity File.** Published quarterly. Terminal status and nominal and peak capacity are here. EIA's rule: 40 mtpa = 5.2 Bcf/d, so 1 mtpa is about 0.13 Bcf/d. Nominal and peak differ: Golden Pass is 2.0 nominal and 2.4 peak.

**ICE and Platts.** The JKM, TTF and Gulf Coast Marker contracts are on ICE. The assessments are paid.

**The netback itself.** There is no public series. It is usually the analyst's own calculation, as in this lesson. The published exception is the marker Platts assesses.
:::
