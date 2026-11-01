# Coal and Nuclear Fuel in the US Energy Market

*Current as of 2026-11-01. "[search summary only]" marks a claim seen in a web-search result summary and not read at the source. Research limits: the session's shared WebSearch budget was exhausted for most of this run, so the notes rest mainly on direct reads of primary documents (EIA, DOE, Federal Register, the D.C. Circuit opinion, SEC filings) and only a handful of searches. Sprott, NRC, Urenco, Utility Dive, RBN and LBNL refused automated fetches; no proxy or archive was used to get around that. Details are under Gaps in each section.*

## How does this actually work, step by step, including a worked numeric example where one helps?

### Takeaway
Coal is a bulk heat commodity: what matters is delivered $/MMBtu times a heat rate against the power price, and transport can cost more than the coal. Nuclear fuel is not one commodity but four separately bought services (uranium, conversion, enrichment, fabrication), and at today's indicators fuel costs about $11/MWh, with enrichment at 37% of that, up from roughly $4.60/MWh in 2021.

### Cited Findings

#### Coal: basins, grades and how a ton reaches a boiler
- US output in 2025 was 528.4 million short tons (MMst): Western 285.8, Appalachia 160.0, Interior 82.7 — [EIA STEO Oct 2026, Table 6](https://www.eia.gov/outlooks/steo/archives/oct26.pdf)
- Wyoming alone mined 43.7 MMst in Q2 2026, West Virginia 22.0, Pennsylvania 11.0, Illinois 8.5, North Dakota 6.2, Kentucky 5.9, Montana 5.4, Indiana 4.8, Alabama 4.6 — [EIA Quarterly Coal Report, Table 2](https://www.eia.gov/coal/production/quarterly/pdf/qcr.pdf)
- EIA's benchmark grades show why tons are not comparable: Central Appalachia 12,500 Btu/lb, Northern Appalachia 13,000, Illinois Basin 11,800 (5.0 SO2), Powder River Basin 8,800 (0.8 SO2) — [EIA Coal Markets](https://www.eia.gov/coal/markets/)
- 2024 average sales prices (final data): subbituminous $18.06/st, bituminous $86.72/st, thermal $37.85/st, metallurgical $180.02/st — [EIA Annual Coal Report](https://www.eia.gov/coal/annual/)
- Average cost to move coal to the power sector was $17.55/ton in 2024 (2023: $18.77 nominal). Rail from the PRB to Kentucky was $17.09 in 2024 — [EIA, Mar 16 2026](https://www.eia.gov/todayinenergy/detail.php?id=67346)
- Spot coal needs "often about one month" of delivery lead time, which is why coal prices stayed essentially flat during Winter Storm Fern while gas went from $25/MWh on Jan 20 to $549/MWh by Jan 27 — [EIA, May 20 2026](https://www.eia.gov/todayinenergy/detail.php?id=67705)
- Stocks follow a seasonal pattern: they build in fall and spring and are drawn in peak seasons. Power-sector stocks were an estimated 100 MMst at end-September 2026 versus 105 MMst a year earlier — [EIA STEO Oct 2026](https://www.eia.gov/outlooks/steo/archives/oct26.pdf)

#### Coal exports: the second market
- Over 2021–2025, 62% of exports left through Norfolk and Baltimore, about 25% through Mobile and New Orleans, about 8% through the West Coast (mainly Seattle to Canada). Census data miss some western volume. A single terminal, Lambert Point in Norfolk, handled about 58% of metallurgical exports — [EIA, Apr 1 2026](https://www.eia.gov/todayinenergy/detail.php?id=67405)
- Q2 2026 destinations (MMst): India 7.36, Netherlands 2.75, South Korea 2.12, Brazil 2.03, Japan 1.78, Morocco 1.50, Turkey 1.26, Egypt 0.96, Germany 0.76, Ukraine 0.50, China 0.16; total 26.85 — [EIA QCR, Table 7](https://www.eia.gov/coal/production/quarterly/pdf/qcr.pdf)
- Met pricing is split by mechanism. Alpha's Q3 2026 realizations were $136.17/t domestic, $150.46/t Australian-indexed export, $107.03/t other export — [Alpha, Oct 23 2026](https://www.sec.gov/Archives/edgar/data/1704715/000170471526000038/a102326preliminarypressrel.htm)
- Producers do not earn the headline index. Warrior realized about 66% of Platts PLV in Q2 2026 versus 80% a year earlier; Peabody guided Q3 seaborne met to 70–75% of the premium hard coking coal index — [Warrior, Aug 5 2026](https://www.sec.gov/Archives/edgar/data/1691303/000119312526335017/hcc-ex99_1.htm); [Peabody, Jul 29 2026](https://www.sec.gov/Archives/edgar/data/1064728/000106472826000038/btu8k20260729ex991.htm)

#### Worked example 1: is a coal unit in the money?
- Inputs: EIA's dark spread heat rate of 10,579 Btu/kWh and spark spread heat rate of 8,365 Btu/kWh — [EIA, May 20 2026](https://www.eia.gov/todayinenergy/detail.php?id=67705); cost of coal to utilities of $2.45/MMBtu forecast for 2026 — [EIA STEO Oct 2026](https://www.eia.gov/outlooks/steo/archives/oct26.pdf)
- Fuel cost: 10.579 MMBtu/MWh × $2.45 = **$25.9/MWh**. A gas unit at 8,365 Btu/kWh matches that at 25.9 ÷ 8.365 = **$3.10/MMBtu** delivered gas, which is the rough coal-to-gas switch point on these assumptions (my arithmetic; ignores variable O&M and any emissions cost)
- PRB stack: 8,800 Btu/lb = 17.6 MMBtu/ton, so 10.579 ÷ 17.6 = 0.60 tons/MWh. Mine price $14.28/ton (Core, Q2 2026) plus $17.55/ton average transport (EIA 2024, an all-coal average, not PRB-specific) = $31.83/ton = $1.81/MMBtu = **$19.1/MWh**. Transport is 55% of delivered cost in this example — [Core Q2 2026](https://www.sec.gov/Archives/edgar/data/1710366/000171036626000053/cnrq22026er-exhibit991.htm); [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67346)
- Observed result: in MISO the dark spread rose from $11/MWh in 2024 to $23/MWh in 2025 while the spark spread went from $12 to $14/MWh; the gap reached $530/MWh during Fern — [EIA, May 20 2026](https://www.eia.gov/todayinenergy/detail.php?id=67705)

#### How a federal stay-open order works
1. **Retirement plan.** State regulators and the RTO approve closure. For Campbell, the Michigan PSC and MISO approved a replacement plan — [D.C. Circuit, No. 25-1159](https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159.pdf)
2. **Order.** DOE invokes Federal Power Act 202(c). Orders that may conflict with environmental law expire within 90 days but can be renewed — [Jones Day, Jun 22 2026](https://www.jonesday.com/en/insights/2026/06/doe-orders-on-availability-of-coalfired-power-plants-challenged-in-court)
3. **Dispatch.** The order names the RTO and owner and directs economic dispatch; the plant sells into the market as usual — [DOE Order 202-26-22](https://www.energy.gov/node/4858530)
4. **Cost recovery.** The owner nets market revenue against compliance cost and seeks the difference at FERC. FERC in August 2025 ordered a MISO tariff mechanism allocating costs across MISO North and Central; it rejected MISO's compliance filing in March 2026, and an April 2026 refiling was still pending at Sept 30, 2026 — [CMS 10-Q, Oct 27 2026](https://www.sec.gov/Archives/edgar/data/811156/000081115626000032/cms-20260930.htm)
5. **Challenge.** Rehearing requests at DOE are deemed denied by operation of law, then parties petition the D.C. Circuit — [CMS 10-Q](https://www.sec.gov/Archives/edgar/data/811156/000081115626000032/cms-20260930.htm); [DOE notice, Order 202-25-3A](https://www.energy.gov/sites/default/files/2025-07/Notice%20of%20Denial%20of%20Rehearing%20by%20Operation%20of%20Law%20and%20Providing%20for%20Further%20Consideration%20-%20Order%20No.%20202-25-3A.pdf) [search summary only]

#### Worked example 2: what Campbell costs
- Through Sept 30, 2026 Consumers expects to seek $303 million from FERC after applying $344 million of MISO revenue — [CMS 10-Q](https://www.sec.gov/Archives/edgar/data/811156/000081115626000032/cms-20260930.htm)
- Gross cost of compliance is therefore about $647 million. MISO revenue covered 53% of it. Over the 495 days from May 23, 2025 to Sept 30, 2026, the net figure is about $18.6 million a month, or about $431/MW-day on DOE's 1,420 MW (my arithmetic). For scale, PJM's capped capacity price for 2028/29 is $325/MW-day — [PJM 2028/29 BRA Report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf) (figure taken from the sibling capacity note, not re-read here)

#### Nuclear fuel: the chain, step by step
1. **Mining and milling** produce U3O8 ("yellowcake"). Over 55% of world output is in situ leaching. Kazakhstan was 39% of 2024 world mine supply, Canada 24%, Namibia 12% — [WNA, Oct 23 2026](https://world-nuclear.org/information-library/nuclear-fuel-cycle/mining-of-uranium/world-uranium-mining-production)
2. **Conversion** turns U3O8 into UF6 because enrichment needs a gas at low temperature. 2024 world licensed capacity was 62,000 tU and output 56,259 tU; five suppliers: Cameco, CNNC, ConverDyn, Orano, Rosatom — [WNA, Oct 23 2026](https://world-nuclear.org/information-library/nuclear-fuel-cycle/conversion-enrichment-and-fabrication/conversion-and-deconversion)
3. **Enrichment** raises U-235 from about 0.7%. The 2025 world capacity was about 68.1 million SWU/yr: Rosatom 29.1, Urenco 17.3, CNNC 13.8, Orano 7.5 — [WNA, Oct 27 2026](https://world-nuclear.org/information-library/nuclear-fuel-cycle/conversion-enrichment-and-fabrication/uranium-enrichment)
4. **Deconversion and fabrication** turn enriched UF6 into pellets, rods and assemblies. For HALEU, DOE has contracts with six firms for deconversion, with up to $800 million available — [DOE](https://www.energy.gov/ne/haleu-deconversion-services)
5. **Irradiation, then storage.** About 95,000 tonnes of used fuel sit in the US, 43% in pools and 56% in dry casks, almost all at current or former plant sites — [WNA, Oct 28 2026](https://world-nuclear.org/information-library/country-profiles/countries-t-z/usa-nuclear-fuel-cycle)

#### How utilities buy it
- "Uranium does not trade on an open market like other commodities"; prices are month-end averages of UxC and TradeTech assessments — [Cameco](https://www.cameco.com/invest/markets/uranium-price)
- Spot means delivery within a year. Long-term means deliveries starting more than two years out, priced either base-escalated or market-related, often with floors and ceilings — [Cameco Q3 2026 MD&A](https://www.sec.gov/Archives/edgar/data/1009001/000119312526439858/d106072dex992.htm)
- In 2025, US owner/operators bought 46.9 Mlb U3O8e at $58.46/lb: 13% spot at $76.01, 87% long-term at $55.91 — [EIA UMAR, re-released Aug 13 2026](https://www.eia.gov/uranium/marketing/)
- They delivered 32 Mlb of natural feed to enrichers (37% to US suppliers, 63% foreign) and bought 13 million SWU at an average $108.70, up 11% — [EIA UMAR](https://www.eia.gov/uranium/marketing/)
- Enrichment contracts can be for enriched uranium product or for SWU alone — [POWER, 2010](https://www.powermag.com/uranium-enrichment-boom-or-bust/). Centrus's TENEX contract is the SWU form: Centrus buys the SWU contained in LEU and delivers natural UF6 for the uranium component — [Centrus 10-Q, Aug 6 2026](https://www.sec.gov/Archives/edgar/data/1065059/000162828026053863/leu-20260630.htm)

#### The SWU math
- SWU = W·V(xw) + P·V(xp) − F·V(xf), with V(x) = (1−2x)·ln((1−x)/x) — [EIA UMAR footnote](https://www.eia.gov/uranium/marketing/)
- One kg at 5% needs 7.9 SWU and 10.4 kg of natural feed at 0.25% tails, or 8.9 SWU and 9.4 kg at 0.20% tails. A typical 1,000 MWe reactor needs about 140,000 SWU a year — [WNA](https://world-nuclear.org/information-library/nuclear-fuel-cycle/conversion-enrichment-and-fabrication/uranium-enrichment)
- Results from that formula at 0.25% tails and 0.711% feed (my calculation; the 5% case reproduces WNA):

| Product | Feed (kgU per kg) | SWU per kg |
|---|---|---|
| 4.95% LEU | 10.2 | 7.8 |
| 8% LEU+ | 16.8 | 14.4 |
| 10% LEU+ | 21.2 | 18.9 |
| 19.75% HALEU | 42.3 | 41.0 |

#### Worked example 3: re-pricing a kg of reactor fuel
- WNA's template is 8.9 kg U3O8, 7.5 kgU of conversion, 7.3 SWU and $300 fabrication per kg, yielding 360,000 kWh per kg at 45,000 MWd/t. At September 2021 prices that came to $1,663/kg, or 0.46¢/kWh — [WNA Economics](https://world-nuclear.org/information-library/economic-aspects/economics-of-nuclear-power)
- Same quantities at latest indicators: U3O8 $89.63/lb and conversion $62.00/kgU at Sept 30, 2026 — [Cameco MD&A](https://www.sec.gov/Archives/edgar/data/1009001/000119312526439858/d106072dex992.htm); SWU $200 at June 30, 2026 — [Centrus 424B5, Sept 2026](https://www.sec.gov/Archives/edgar/data/1065059/000110465926106829/tm2625019d3_424b5.htm). Fabrication held at the stale 2021 $300 (my calculation):

| Case | Uranium | Conversion | SWU | Fab | $/kg | $/MWh |
|---|---|---|---|---|---|---|
| Sept 2021 (WNA) | $842 | $120 | $401 | $300 | $1,663 | 4.6 |
| Spot, late 2026 | $1,759 | $465 | $1,460 | $300 | $3,984 | 11.1 |
| Term U and conversion, SWU $200 | $1,893 | $405 | $1,460 | $300 | $4,058 | 11.3 |
| US 2025 average paid (conversion at 2026 spot) | $1,147 | $465 | $794 | $300 | $2,706 | 7.5 |

- Sensitivities (my calculation): +$10/lb uranium adds $0.55/MWh; +$50/SWU adds $1.01/MWh
- Tails choice is a price trade-off. At $295/kgU delivered feed (spot U3O8 plus conversion), cost-minimizing tails for 4.95% product are about 0.13% with SWU at $108.70 and about 0.19% with SWU at $200 (my calculation). Dearer SWU pushes enrichers toward overfeeding, which raises uranium demand. "There is always a trade-off between the cost of enrichment SWU and the cost of uranium" — [WNA](https://world-nuclear.org/information-library/nuclear-fuel-cycle/conversion-enrichment-and-fabrication/uranium-enrichment)
- Sanity check against the fleet: 140,000 SWU per GWe implies about 18 t of enriched product, 183 tU of feed, about 0.48 Mlb U3O8 per GWe-year (my calculation). WNA's 13 million SWU/yr for the US fleet implies about 44 Mlb/yr, which sits between EIA's 40.9 Mlb loaded in 2025 and 48.1 Mlb in 2024 — [WNA](https://world-nuclear.org/information-library/country-profiles/countries-t-z/usa-nuclear-fuel-cycle); [EIA UMAR](https://www.eia.gov/uranium/marketing/)

#### Spent fuel: the legal machinery
- The Nuclear Waste Policy Act had DOE contract to begin removing used fuel by 1998, paid for by a Nuclear Waste Fund built from a per-kWh fee. The 1987 amendment designated Yucca Mountain as sole initial repository for 70,000 tonnes — [WNA](https://world-nuclear.org/information-library/country-profiles/countries-t-z/usa-nuclear-fuel-cycle)
- DOE missed the date, so utilities sued and won damages. Those are paid from the taxpayer-funded Judgment Fund, not the Nuclear Waste Fund: $12.2 billion paid through Sept 30, 2025, with a further $38.6–44.3 billion of estimated liability — [WNA citing DOE](https://world-nuclear.org/information-library/country-profiles/countries-t-z/usa-nuclear-fuel-cycle)

### Inferences
- Transport share explains regional coal economics better than mine price does. A PRB mine sells heat at about $0.81/MMBtu at the gate, yet the delivered price depends on the railroad, which is why captive rail matters.
- Fuel cost at the margin is small relative to power prices, so utilities are price-insensitive and supply-sensitive. Even a doubling of the uranium price adds only about $5/MWh on my numbers. That helps explain why procurement fear, not price, drove the 2022–2025 SWU run-up.
- A 12 t/yr HALEU plant needs about 0.49 million SWU/yr at 41 SWU/kg, under 4% of the fleet's 13 million SWU. "HALEU capacity" and "replacing Russian LEU" are different scales of problem.

### Gaps
- A published current fabrication price. The $300/kg is WNA's 2021 figure, so the table understates fabrication.
- The conversion rate actually paid by US utilities; EIA publishes uranium and SWU averages but I found no conversion equivalent.

## Who are the players, what are their incentives, and who pays whom?

### Takeaway
In coal, federal policy now sits between plant owners and their regulators: DOE orders the plant to stay, FERC decides who pays, and regional load pays unless a court stops it. In nuclear fuel, utilities pay four separate suppliers, Russia still supplies a quarter of US SWU, and DOE has become anchor funder and customer for every new US enricher.

### Cited Findings

#### Coal producers (latest reported, Oct 2026 where available)
- **Alliance (Illinois Basin, Appalachia):** Q3 2026 Illinois Basin $51.16/ton at $31.77 expense; Appalachia $62.35/ton (down 25.1% y/y) at $46.25; 31.7 million tons committed and priced for 2027 — [ARLP, Oct 26 2026](https://www.sec.gov/Archives/edgar/data/1086600/000110465926118616/arlp-ex99d1.htm)
- **Alpha (met):** preliminary Q3 2026 net loss $9.3 million, adjusted EBITDA $29.4 million, realization $121.09/t against cost of $106.93/t, 3.9 Mt sold; definitive results due Nov 6, 2026 — [Alpha, Oct 23 2026](https://www.sec.gov/Archives/edgar/data/1704715/000170471526000038/a102326preliminarypressrel.htm)
- **Peabody (PRB, Australia, met):** Q2 2026 net loss $90.6 million. PRB sold 16.4 Mt at $13.63/ton revenue and $14.06 cost, a negative margin. Centurion longwall still ramping, targeted at 2.0–2.5 Mt annual sales — [Peabody, Jul 29 2026](https://www.sec.gov/Archives/edgar/data/1064728/000106472826000038/btu8k20260729ex991.htm)
- **Core Natural Resources (CONSOL + Arch, January 2025 merger):** Q2 2026 net income $126.5 million, adjusted EBITDA $323.6 million. PRB 10.2 Mt at $14.28 revenue against $14.85 cash cost. Owns positions in two East Coast export terminals — [Core, Aug 6 2026](https://www.sec.gov/Archives/edgar/data/1710366/000171036626000053/cnrq22026er-exhibit991.htm)
- **Warrior (Alabama met):** record 3.7 Mst in Q2 2026 with Blue Creek ramping; $137.82/st against $92.53/st cash cost; 2026 guidance raised to 13.0–14.0 Mst — [Warrior, Aug 5 2026](https://www.sec.gov/Archives/edgar/data/1691303/000119312526335017/hcc-ex99_1.htm)
- Industry size in 2024: 524 mines, 44,060 employees, 832.8 MMst of productive capacity — [EIA ACR](https://www.eia.gov/coal/annual/)

#### Who pays for stay-open orders
- **Campbell (Consumers, MISO):** $303 million net sought through Sept 30, 2026; $42 million filed for the May 2025 order and $97 million for the August and November 2025 orders; allocated across MISO North and Central once FERC acts — [CMS 10-Q](https://www.sec.gov/Archives/edgar/data/811156/000081115626000032/cms-20260930.htm)
- **Schahfer (NIPSCO, MISO):** $141.4 million deferred at Sept 30, 2026 with $33.5 million of offsetting liabilities for MISO revenue. Filed $38.0 million for Q1 and $62.6 million for Q2. Invoicing to designated market participants starts only after FERC approves the tariff mechanism, subject to refund — [NiSource 10-Q, Oct 28 2026](https://www.sec.gov/Archives/edgar/data/1111711/000111171126000100/nix-20260930.htm)
- NIPSCO filings estimated repair and operation could exceed $1 billion through 2027, per Canary; the plant went offline for repairs in February 2026 and was not expected back until fall 2026 — [Canary, Sept 14 2026](https://www.canarymedia.com/articles/fossil-fuels/trump-coal-plant-orders-retiring-map)
- **Culley 2 (CenterPoint, MISO):** FERC directed a tariff amendment on March 19, 2026 for recovery across MISO North and Central; a separate cost filing is still to come; a state filing (IURC Cause 46350) preserves a fallback — [CenterPoint 10-Q, Oct 27 2026](https://www.sec.gov/Archives/edgar/data/1130310/000113031026000048/cnp-20260930.htm)
- **Centralia (TransAlta):** seeking tens of millions in reimbursement although the plant has sat idle since the order, per Canary. Washington enacted a law imposing costs on TransAlta if it runs — [Canary](https://www.canarymedia.com/articles/fossil-fuels/trump-coal-plant-orders-retiring-map)
- **Craig 1 (Tri-State and co-owners):** two co-op owners petitioned DOE in February 2026 to reconsider. Some estimates put a year of running at up to $150 million — [Canary](https://www.canarymedia.com/articles/fossil-fuels/trump-coal-plant-orders-retiring-map)
- **Stanton 1 (Orlando Utilities):** EDF estimates an average $21/month bill impact if costs fall solely on OUC customers — [Canary](https://www.canarymedia.com/articles/fossil-fuels/trump-coal-plant-orders-retiring-map)
- Aggregate estimates differ: the Sierra Club tally was about $552 million as of Sept 14, 2026; EDF puts the six coal plants at up to $593 million through June 2026 plus up to $860 million in health damages — [Canary, Sept 14](https://www.canarymedia.com/articles/fossil-fuels/trump-coal-plant-orders-retiring-map); [Canary, Oct 28](https://www.canarymedia.com/articles/fossil-fuels/trump-pro-coal-policies-costing-us)

#### Federal money and rules favoring coal
- EDF counts 90 of 184 operating coal plants as "propped up": 70 with Clean Air Act exemptions, 24 slated for $950 million in DOE funds ($525 million from September 2025, $425 million from June 2026) — [Canary, Oct 28 2026](https://www.canarymedia.com/articles/fossil-fuels/trump-pro-coal-policies-costing-us)
- Federal royalty on coal leases cut from 12.5% to not more than 7% through Sept 30, 2034 — [P.L. 119-21 §50202](https://www.govinfo.gov/content/pkg/PLAW-119publ21/pdf/PLAW-119publ21.pdf); [BLM rule, effective Sept 30 2025](https://www.federalregister.gov/documents/2025/08/01/2025-14623/revision-to-regulations-regarding-coal-management-provisions-and-limitations-fees-rentals-and)
- Section 45X now gives metallurgical coal a 2.5% credit, ending for coal produced after Dec 31, 2029 — [P.L. 119-21](https://www.govinfo.gov/content/pkg/PLAW-119publ21/pdf/PLAW-119publ21.pdf)
- EO 14386 directs the Secretary of War, with Energy, to seek long-term PPAs with coal plants for installations — [EO 14386, Feb 17 2026](https://www.federalregister.gov/documents/2026/02/17/2026-03156/strengthening-united-states-national-defense-with-americas-beautiful-clean-coal-power-generation)

#### Uranium suppliers
- World 2024 production by company: Kazatomprom 12,463 tU (21%), Cameco 10,193 (17%), Orano 6,815 (11%), Uranium One 5,829 (10%), CGN 5,761 (10%), Navoi 4,000 — [WNA](https://world-nuclear.org/information-library/nuclear-fuel-cycle/mining-of-uranium/world-uranium-mining-production)
- Cameco: 2026 share of production guided to 19.5–20.5 Mlb, deliveries 29.5–30.5 Mlb; contracted average above 28 Mlb/yr for five years, lower in 2029–2030. It says it will not advance production "simply in response to headlines" — [Cameco, Oct 30 2026](https://www.cameco.com/media/news/cameco-reports-2026-third-quarter-results)
- Cameco's 2026 Q3 purchases were at an average US$60.15/lb, below spot — [Cameco, Oct 30 2026](https://www.cameco.com/media/news/cameco-reports-2026-third-quarter-results)
- US producers in Q2 2026: six facilities (Ross, Lost Creek, Smith Ranch-Highland, Willow Creek in Wyoming; Alta Mesa in Texas; White Mesa in Utah) made 1,087,504 lb — [EIA DUPR Quarterly, Aug 28 2026](https://www.eia.gov/uranium/production/quarterly/)
- Energy Fuels' Pinyon Plain mill run yielded about 2.3 Mlb at about $23/lb recovered — [Energy Fuels 10-Q, Aug 5 2026](https://www.sec.gov/Archives/edgar/data/1385849/000138584926000029/efr-20260630.htm)
- UEC produced 211,942 lb at Christensen Ranch in fiscal 2026 (year to July 31), started Burke Hollow in April 2026, and stays "100% unhedged"; it is also pursuing a US refining and conversion unit — [UEC 10-K, Sept 29 2026](https://www.sec.gov/Archives/edgar/data/1334933/000143774926031414/uec20260731_10k.htm)
- Ur-Energy sold 215,000 lb at $66.85/lb in Q2 2026, showing the contract lag — [Ur-Energy 10-Q, Aug 10 2026](https://www.sec.gov/Archives/edgar/data/1375205/000110465926093458/urg-20260630x10q.htm)

#### Financial holders
- Sprott Physical Uranium Trust held 81,447,348 lb at June 30, 2026 (74,789,404 lb at Dec 31, 2025) and traded at an average 2.7% discount to NAV in the period versus about 8.0% a year earlier — [SPUT Q2 2026 report](https://sprott.com/media/kmvk2q4g/sput-q2-2026.pdf) [search summary only]
- Sprott Inc. reports the trust's AUM at $7,044 million at June 30, 2026, with $703 million of net inflows in H1 and a 0.31% fee rate — [Sprott Q2 2026 MD&A](https://www.sec.gov/Archives/edgar/data/1512920/000162828026052907/sprott2026q2-mdaandfinanci.htm)
- Yellow Cake holds 24.37 Mlb and has a framework with Kazatomprom to buy at market through Dec 31, 2027 — [Yellow Cake](https://www.yellowcakeplc.com/)
- Yellow Cake's own framing: the spot market is driven largely by traders and investment vehicles, with limited utility and producer participation; utilities cover about 80–85% of needs through long-term contracts — [Yellow Cake insights](https://www.yellowcakeplc.com/insights/)

#### Conversion
- ConverDyn, 50% owned and consolidated by Solstice, sells conversion from Metropolis, Illinois, the only US plant; General Atomics' affiliate is the partner and is owed $73 million of accrued standby costs (June 30, 2026) — [Solstice 10-Q, Jul 30 2026](https://www.sec.gov/Archives/edgar/data/2064953/000206495326000087/sols-20260630.htm); [WNA](https://world-nuclear.org/information-library/nuclear-fuel-cycle/conversion-enrichment-and-fabrication/conversion-and-deconversion)
- Solstice's nuclear sales were $125 million in Q2 2026 versus $98 million a year earlier — [Solstice 10-Q](https://www.sec.gov/Archives/edgar/data/2064953/000206495326000087/sols-20260630.htm). Solstice agreed on July 6, 2026 to a merger with Element Solutions — [Solstice 8-K](https://www.sec.gov/Archives/edgar/data/2064953/000121390026075618/ea0297143-8k425_solstice.htm)
- Cameco's fuel services output is guided at 13–14 million kgU across UF6, UO2 and heavy water fuel — [Cameco](https://www.cameco.com/media/news/cameco-reports-2026-third-quarter-results)

#### Enrichment
- **Urenco USA (Eunice, NM):** the only operating US commercial enricher at 4.3 million SWU/yr, about a third of US demand; a 0.7 million SWU addition reached its sixth of eight cascades in October 2026, due complete in 2027; a further 2.1 million SWU announced June 2026, construction from 2029, 2032–2036 schedule. NRC authorized up to 10% in September 2025 and it made 8.5% material in December 2025 — [WNA fuel cycle](https://world-nuclear.org/information-library/country-profiles/countries-t-z/usa-nuclear-fuel-cycle); [WNA enrichment](https://world-nuclear.org/information-library/nuclear-fuel-cycle/conversion-enrichment-and-fabrication/uranium-enrichment)
- **Centrus:** a trader today, a producer only at small scale. Over half of LEU it expects to deliver through 2027 comes from TENEX. Backlog is $3.7 billion, of which about $3.0 billion is contingent and $2.4 billion of that under definitive agreements — [Centrus 10-Q](https://www.sec.gov/Archives/edgar/data/1065059/000162828026053863/leu-20260630.htm)
- Centrus H1 2026 revenue was $252.8 million; cash $1,868.5 million at June 30, 2026 — [Centrus 10-Q](https://www.sec.gov/Archives/edgar/data/1065059/000162828026053863/leu-20260630.htm)
- Centrus build money: $900 million DOE task order (contract signed July 1, 2026) with options up to $170 million; EPC with Fluor (February 2026); Geiger Brothers contract capped at $900 million — [Centrus 10-Q](https://www.sec.gov/Archives/edgar/data/1065059/000162828026053863/leu-20260630.htm)
- Further Centrus money: $500 million offering priced at $199.64 on Sept 9, 2026, with four warrant series, each with an aggregate exercise price of about $500 million, at strikes from $226.86 to $362.98 — [Centrus](https://www.sec.gov/Archives/edgar/data/1065059/000110465926107103/tm2625019d5_ex99-2.htm); $116 million acquisition of supplier Westerman on Oct 16, 2026 — [Centrus 8-K](https://www.sec.gov/Archives/edgar/data/1065059/000162828026066212/ex991_101926westermanpr.htm)
- **Orano (Project Ike, Oak Ridge):** up to 7.4 million SWU/yr, $5 billion, $900 million DOE award for LEU, NRC accepted the application for an accelerated 12-month review in May 2026; proposed construction start September 2027, operation January 2032, ramp to 2039 — [WNA fuel cycle](https://world-nuclear.org/information-library/country-profiles/countries-t-z/usa-nuclear-fuel-cycle)
- **General Matter (Paducah):** $900 million DOE HALEU award; filed its first NRC license application (announced Sept 28, 2026, 1,000+ pages); leases 100 acres with access to 7,600 cylinders of tails; capacity unspecified — [General Matter](https://www.generalmatter.com/news/submitted-our-first-nrc-license); [WNA](https://world-nuclear.org/information-library/country-profiles/countries-t-z/usa-nuclear-fuel-cycle)
- **Global Laser Enrichment (Paducah):** NRC issued the Final EIS in October 2026; final safety evaluation expected by year-end and license in early 2027; TRL-6 reached, TRL-7 is next; Cameco has exclusive offtake and an investment stake; targets 2030 subject to FID — [WNN, Oct 26 2026](https://www.world-nuclear-news.org/articles/regulatory-milestone-for-us-laser-enrichment-plant); [Cameco MD&A](https://www.sec.gov/Archives/edgar/data/1009001/000119312526439858/d106072dex992.htm)

#### Fabrication and HALEU buyers
- Westinghouse announced on Oct 21, 2026 a $1 billion LEU+ plant at Columbia, SC, targeting 2030. The existing plant cannot make LEU+ — [WNN](https://www.world-nuclear-news.org/articles/westinghouse-invests-usd1-billion-in-us-leu-fuel-plant). GNF-A Wilmington is licensed to 8% and Framatome Richland below 10% — [WNA](https://world-nuclear.org/information-library/nuclear-fuel-cycle/conversion-enrichment-and-fabrication/uranium-enrichment)
- DOE conditional HALEU allocations: Round 1 (Apr 9, 2025) TRISO-X, Kairos, Radiant, Westinghouse, TerraPower; Round 2 (Aug 26, 2025) Antares, Standard Nuclear, ACU/Natura; Round 3 (Jul 23, 2026) NASA, Radiant — [DOE](https://www.energy.gov/ne/us-department-energy-haleu-allocation-process)
- Private HALEU offtake for Centrus: Oklo letter of intent (June 2026) for deliveries from 2029; X-energy (August 2026); Radiant (Sept 8–9, 2026); Antares (Sept 17, 2026). Radiant and Antares include prepayments — [WNA](https://world-nuclear.org/information-library/country-profiles/countries-t-z/usa-nuclear-fuel-cycle); [Centrus-Radiant](https://www.sec.gov/Archives/edgar/data/1065059/000162828026061036/ex991-centrusandradianta.htm); [Centrus-Antares](https://www.sec.gov/Archives/edgar/data/1065059/000162828026062535/ex991_centrusandantaress.htm)

#### Demand-side government money
- DOE's UPRISE program counts about 4.7 GW of the 5 GW uprate goal by 2029, with conditional loans of up to $5 billion for Constellation and up to $4.2 billion for Vistra in October 2026, plus restarts at Palisades, Crane and Duane Arnold — [DOE, Oct 27 2026](https://www.energy.gov/articles/fact-sheet-project-uprise-delivering-president-trumps-agenda-unleash-american-nuclear)

### Inferences
- Coal owners are not the villains or the beneficiaries they appear to be. CMS, NiSource and CenterPoint all act as compliant conduits seeking cost recovery, and CenterPoint asked DOE not to renew. The commercial winner is whoever sells coal to a plant that would otherwise have closed, while the losers are regional load outside the host state.
- Allocation across MISO North and Central means Illinois and Minnesota customers help pay for a Michigan plant, which explains why those states' attorneys general joined Michigan.
- US uranium miners are rate-takers with long lead times. Output of about 4 Mlb/yr at the H1 2026 pace is still under 10% of US purchases, so "domestic supply" is presently more of a policy goal than a market factor.
- DOE's three $900 million awards split the market: it paid for two HALEU entrants and one LEU entrant. Urenco, the only US LEU producer, got none of the three, although its Louisiana Energy Services unit is on the HALEU vendor list and remains eligible for future task orders.
- Centrus's economics rest on three separate bets: Russian SWU through 2027, a DOE-funded HALEU build, and customers' contingent LEU and HALEU commitments. The June 2026 contract change below removes DOE as paying customer for the existing cascade.

### Gaps
- Direct Urenco and NRC documents, which blocked automated fetches. Urenco facts come via WNA.
- TransAlta's and Tri-State's actual cost figures. TransAlta's Q3 report had not appeared in the 6-Ks checked; Tri-State's Q3 filing was not checked.
- Cost-allocation status for Eddystone beyond Canary's note of a Kentucky utility and AG challenge. Eddystone is oil and gas, so it sits outside this note.
- The current ownership split of GLE and Cameco's exact stake.

## What changed between 2024 and November 2026? Report the latest figures, rulings, auction results, prices and policy status with exact dates.

### Takeaway
Coal got a policy rescue and a short demand bump: 2025 burn rose and retirements fell to the lowest since 2010, then a federal court on Sept 11, 2026 held the first stay-open order unlawful, while DOE kept renewing the rest. Uranium and enrichment repriced upward (term $96.50/lb, SWU $200), Congress banned Russian LEU with waivers to 2028, and DOE committed $2.7 billion to new enrichment, though new US plants beyond Urenco's add-on still sit around 2029–2032, and DOE stopped paying for HALEU production at the existing Piketon cascade in mid-2026.

### Cited Findings

#### Current status: coal (latest available)

| Metric | 2024 | 2025 | 2026 forecast | 2027 forecast |
|---|---|---|---|---|
| Production (MMst) | 513 | 528.4 | 521.4 | 513.9 |
| Total consumption (MMst) | 411 | 452.4 | 423.6 | 405.1 |
| Power-sector burn (MMst) | n/a | 417.0 | 390.8 | 372.1 |
| Exports (MMst) | 108 | 92.6 | 102.4 | 102.8 |
| Coal generation (bn kWh) | n/a | 732.7 | 691.1 | 665.7 |
| Share of generation | n/a | 17% | 16% | 15% |
| Coal capacity, year-end (GW) | n/a | 167.2 | 161.8 | 154.1 |
| Cost to utilities ($/MMBtu) | n/a | 2.42 | 2.45 | 2.46 |

Sources: [EIA STEO Oct 6 2026, Tables 6, 7a, 7d, 7e](https://www.eia.gov/outlooks/steo/archives/oct26.pdf); [STEO summary](https://www.eia.gov/outlooks/steo/report/elec_coal_renew.php); 2024 exports from [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67405). EIA's Census-based 2025 export figure is 93 MMst.

- H1 2026 production was 257.2 MMst against 260.5 in H1 2025; H1 consumption 193.8 MMst against 217.2 — [EIA QCR, Oct 1 2026](https://www.eia.gov/coal/production/quarterly/pdf/qcr.pdf)
- Q2 2026: exports 26.8 MMst at $110.68/st, up 13.3% q/q; steam 13.0, met 13.9; stocks 145.5 MMst, of which power sector 118.3 — [EIA QCR](https://www.eia.gov/coal/production/quarterly/)
- Q3 2026 was hot: coal generation estimated at 212.8 bn kWh against 207.1 in Q3 2025, after Q1 and Q2 fell to 171.4 and 140.2 from 193.5 and 157.7 — [STEO Table 7d](https://www.eia.gov/outlooks/steo/archives/oct26.pdf)
- By STEO region, coal generation 2025→2027: Mid-Atlantic 166.6→191.6, Midwest 200.8→163.8, Northwest 70.3→45.9, Texas 62.2→53.1, Southeast 106.8→98.5 — [STEO Table 7d](https://www.eia.gov/outlooks/steo/archives/oct26.pdf)
- Miner productivity is forecast to fall from 6.27 to 5.76 tons/hour in 2026 — [STEO Table 6](https://www.eia.gov/outlooks/steo/archives/oct26.pdf)

#### Current status: stay-open orders in force (as of Nov 1, 2026)

| Plant | Owner / RTO | Size per source | Latest order | In effect through |
|---|---|---|---|---|
| J.H. Campbell 1–3, MI | Consumers / MISO | 1,420 MW (DOE) | Aug 14, 2026 (No. 202-26-39, sixth) | **Nov 14, 2026** |
| Stanton 1, FL | Orlando Utilities | not stated | Sept 1, 2026 | **Nov 30, 2026** |
| Centralia 2, WA | TransAlta | 670 MW (EIA) | Sept 11, 2026 | **Dec 11, 2026** |
| Schahfer 17–18, IN | NIPSCO / MISO | 722 MW (EIA) | Sept 19, 2026 | **Dec 18, 2026** |
| Culley 2, IN | CenterPoint / MISO | 90 MW (EIA) | Sept 19, 2026 | **Dec 18, 2026** |
| Craig 1, CO | Tri-State / SPP and co-owners | 427 MW (EIA) | Sept 25, 2026 | **Dec 25, 2026** |

Sources: [DOE Campbell](https://www.energy.gov/articles/energy-secretary-keeps-coal-fired-generation-operational-midwest); [DOE Stanton](https://www.energy.gov/articles/energy-secretary-saves-coal-fired-generation-going-offline-florida); [DOE Centralia](https://www.energy.gov/articles/energy-secretary-keeps-northwest-coal-generating-plant-online); [DOE Indiana](https://www.energy.gov/articles/trump-administration-moves-keep-indiana-coal-plants-operating-support-grid-reliability); [NiSource 10-Q](https://www.sec.gov/Archives/edgar/data/1111711/000111171126000100/nix-20260930.htm); [CenterPoint 10-Q](https://www.sec.gov/Archives/edgar/data/1130310/000113031026000048/cnp-20260930.htm); [DOE Craig](https://www.energy.gov/articles/trump-administration-mitigates-blackout-risks-keeping-colorado-coal-plant-online); sizes from [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67427); order number from [DOE document index](https://www.energy.gov/documents/202-26-39-motion-intervene-and-petition-rehearing-states-minnesota-and-illinois) [search summary only]

- Canary counts seven fossil plants under orders (the six above plus oil-and-gas Eddystone in Pennsylvania) as of Sept 14, 2026, and more than 20 coal units due to close before the end of the term, the next in December at Comanche (Colorado) and Sherburne County (Minnesota) — [Canary](https://www.canarymedia.com/articles/fossil-fuels/trump-coal-plant-orders-retiring-map)
- A running log counted more than 40 202(c) orders since May 2025; many are short weather orders rather than stay-open orders — [Utility Dive log via Pulse](https://www.pulse.bot/climatetech/news/doe-has-issued-more-than-40-section-202c-emergency-orders-since-may-2025-heres-an-updated-log-5564d97c-fe4c-4c16-94a5-53cbe66200dc) [search summary only]. Separate mid-Atlantic and Carolinas orders continued through Oct 12, 2026 — [DOE CESER news](https://www.energy.gov/ceser/listings/ceser-news)

#### The ruling
- *Michigan v. DOE*, No. 25-1159 (D.C. Cir. Sept 11, 2026), Judges Srinivasan, Pillard and Wilkins, opinion by Pillard: 202(c) "is best read to apply where the Department identifies a risk of substantial harm from inadequate electricity supply that calls for immediate action by DOE in particular, as opposed to by the states." The court granted the petitions and vacated the order — [Opinion](https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159.pdf)
- The court rejected DOE's long-term rationale: "Long-term resource adequacy risks generally do not necessitate immediate action by DOE," and "The federal government generally lacks statutory authority to address long-term reliability risks" — [Opinion](https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159.pdf)
- It relied on structure: 202(a) voluntary coordination, 202(b) FERC action at state or utility request, 202(c) last resort; and it noted NERC's own assessment listed MISO mitigation measures — [Opinion](https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159.pdf)
- Remedy: vacatur, because the defect could not be fixed on remand and "the Order under review has already expired." Other challenges were not reached — [Opinion](https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159.pdf)
- Scope: the ruling addressed the original May 2025 order and did not invalidate later 90-day orders; Consumers expects DOE to appeal and says DOE "will likely issue more orders" — [CMS 10-Q, Oct 27 2026](https://www.sec.gov/Archives/edgar/data/811156/000081115626000032/cms-20260930.htm)
- Holding pattern: the Culley and Schahfer appeals were put in abeyance on June 29, 2026 pending Michigan, and the appeal of FERC's March 19 order was also held on Sept 1, 2026 — [CenterPoint 10-Q](https://www.sec.gov/Archives/edgar/data/1130310/000113031026000048/cnp-20260930.htm)
- DOE's response so far is conduct: it issued the Centralia order the same day as the ruling, then Indiana on Sept 19 and Craig on Sept 25, with press releases that do not mention the court. All repeat that "more than 17 gigawatts" were saved — [DOE Centralia](https://www.energy.gov/articles/energy-secretary-keeps-northwest-coal-generating-plant-online); [DOE Craig](https://www.energy.gov/articles/trump-administration-mitigates-blackout-risks-keeping-colorado-coal-plant-online)

#### Current status: federal coal leasing and "auction" results
- Spring Creek, Montana: NTEC was sole bidder at $186,481.59 for about 167 million tons, roughly a tenth of a cent per ton; Interior rejected it in October 2025 as not meeting the Mineral Leasing Act — [Deseret, Oct 15 2025](https://www.deseret.com/business/2025/10/15/blm-rejects-montana-coal-lease-bid/); [E&E News](https://www.eenews.net/articles/blm-rejects-only-bid-in-montana-coal-lease-sale-postpones-wyoming-auction/) [search summary only]
- West Antelope III, Wyoming (440 million tons): postponed. A Utah sale on Manti-La Sal drew one bid, also rejected. That made three failed western sales in October 2025 — [Daily Montanan](https://dailymontanan.com/2025/10/15/market-for-new-coal-leases-at-odds-with-federal-platform/); [Argus](https://www.argusmedia.com/es/news-and-insights/latest-market-news/2740710-us-postpones-wyoming-prb-coal-lease-sale) [search summary only]
- The Federal Register listing shows no new western coal lease sale notice from BLM after the 2025 notices, through Oct 2026. The only 2026 lease-by-application item found was a March 11, 2026 Ramaco hearing notice for West Virginia — [BLM notice](https://www.federalregister.gov/documents/2026/03/11/2026-04731/public-hearing-and-request-for-comment-on-the-maximum-economic-recovery-fair-market-value-and-review)

#### Current status: environmental rules
- MATS: EPA repealed the 2024 amendments (tighter filterable PM for existing coal units, compliance demonstration, lignite mercury limit); effective Apr 27, 2026 — [Federal Register, Feb 24 2026](https://www.federalregister.gov/documents/2026/02/24/2026-03638/national-emission-standards-for-hazardous-air-pollutants-coal--and-oil-fired-electric-utility-steam)
- Carbon: "Partial Repeal" removes the guidelines for existing steam units and the CCS-based standards for coal large modifications and new baseload turbines; effective Nov 16, 2026. A concurrent supplemental proposal seeks to rescind all GHG requirements for fossil units — [Federal Register, Sept 17 2026](https://www.federalregister.gov/documents/2026/09/17/2026-19071/partial-repeal-of-the-carbon-pollution-standards-for-fossil-fuel-fired-electric-generating-units)
- Endangerment finding rescinded for vehicles, published Feb 18, 2026 — [Federal Register](https://www.federalregister.gov/documents/2026/02/18/2026-03157/rescission-of-the-greenhouse-gas-endangerment-finding-and-motor-vehicle-greenhouse-gas-emission)

#### Current status: uranium and fuel prices

| Indicator | Sep 30 2025 | Dec 31 2025 | Jun 30 2026 | Sep 30 2026 |
|---|---|---|---|---|
| Spot U3O8 (US$/lb) | 82.63 | 81.55 | 85.00 | **89.63** |
| Long-term U3O8 (US$/lb) | 83.00 | 86.50 | 95.50 | **96.50** |
| Conversion spot, N. America (US$/kgU) | 63.50 | 61.50 | 64.50 | **62.00** |
| Conversion long-term, N. America (US$/kgU) | 52.25 | 53.63 | 55.50 | **54.00** |
| SWU spot (US$/SWU) | 220 | 200 | **200** | not found |

Sources: [Cameco Q3 2026 MD&A](https://www.sec.gov/Archives/edgar/data/1009001/000119312526439858/d106072dex992.htm); SWU from [Centrus 424B5, Sept 2026](https://www.sec.gov/Archives/edgar/data/1065059/000110465926106829/tm2625019d3_424b5.htm) and [Centrus 10-K](https://www.sec.gov/Archives/edgar/data/1065059/000162828026007117/leu-20251231.htm)

- Latest spot quotes: UxC $89.85/lb at Oct 26 and TradeTech $92.50/lb at Oct 28, 2026 — [Yellow Cake](https://www.yellowcakeplc.com/)
- History in this window, month-end spot: $100.25 (Jan 2024), $72.63 (Dec 2024), low of $64.23 (Mar 2025), $94.28 (Jan 2026), $84.18 (May 2026). Term went from $72.00 (Jan 2024) to $96.50 (Sept 2026) with no monthly decline in 2026 — [Cameco price table](https://www.cameco.com/invest/markets/uranium-price)
- One secondary source says spot crossed $100 intra-month in late January 2026; I could not confirm this from a primary source — [eco3min](https://eco3min.fr/en/uranium-fuel-cycle-explained-spot-term-pricing/)
- SWU history: $163 (Apr 2009), $34 (Aug 2018), $195 (Dec 2024), $220 (Sept 30, 2025), $200 (Dec 2025 and June 2026) — [Centrus 424B5](https://www.sec.gov/Archives/edgar/data/1065059/000110465926106829/tm2625019d3_424b5.htm)
- Market activity: UxC-reported spot volume about 9 Mlb in Q3 2026 versus 15 Mlb in Q3 2025; long-term volume about 42 Mlb through Sept 30, 2026 versus about 45 Mlb a year earlier — [Cameco MD&A](https://www.sec.gov/Archives/edgar/data/1009001/000119312526439858/d106072dex992.htm)
- H1 2026 spot purchases were 30.1 Mlb versus 25.4 Mlb in H1 2025; lower SPUT activity weighed on prices from May — [Kazatomprom 2Q26](https://www.kazatomprom.kz/en/media/view/operatsionnie_rezultati_deyatelnosti_ao_nak_kazatomprom_za_2i_kvartal_2026_goda)

#### Current status: US uranium and fuel data (EIA)
- 2025 US output 2.1 Mlb, more than triple 2024 and the most since 2017 — [EIA, Aug 28 2026](https://www.eia.gov/todayinenergy/detail.php?id=68044). Q1 2026 was 1,039,075 lb and Q2 1,087,504 lb, so H1 2026 (2.13 Mlb) already topped all of 2025 — [EIA DUPR Quarterly](https://www.eia.gov/uranium/production/quarterly/)
- Listed US production capacity is 27.575 Mlb/yr; operating ISR plants 13.3 Mlb/yr at end-2025; employment 711 person-years, the most since 2014 — [DUPR Quarterly](https://www.eia.gov/uranium/production/quarterly/); [DUPR Annual, Jun 23 2026](https://www.eia.gov/uranium/production/annual/)
- 2025 delivered origin: Canada 32%, Kazakhstan 28%, Australia 15%, Uzbekistan 7%, US 7%, Namibia 4% — [EIA UMAR](https://www.eia.gov/uranium/marketing/)
- 2025 SWU origin: US 23%, Russia 26%, France 18%, UK 14%, Netherlands 8% — [EIA UMAR](https://www.eia.gov/uranium/marketing/)
- End-2025 commercial inventories 170 Mlb, up 9% (owner/operators 118 Mlb, suppliers 51 Mlb, up 27%) — [EIA UMAR](https://www.eia.gov/uranium/marketing/)
- Contract cover at end-2025: maximum 174 Mlb under contract for 2026–2035 and 186 Mlb unfilled, for 360 Mlb of maximum requirements — [EIA UMAR](https://www.eia.gov/uranium/marketing/)
- US plants' new 2025 contracts: 22, covering 4 Mlb of 2025 deliveries, at $70.46/lb — [EIA UMAR](https://www.eia.gov/uranium/marketing/)

#### Current status: Russian uranium
- Prohibiting Russian Uranium Imports Act (P.L. 118-62, May 13, 2024): bars unirradiated LEU produced in Russia or by a Russian entity, plus swaps designed to circumvent, from 90 days after enactment; the Centrus filing dates that as Aug 11, 2024. It terminates Dec 31, 2040 — [Statute](https://www.congress.gov/118/plaws/publ62/PLAW-118publ62.htm); [Centrus 10-Q](https://www.sec.gov/Archives/edgar/data/1065059/000162828026053863/leu-20260630.htm)
- Waivers: DOE, consulting State and Commerce, may waive if no alternative viable source exists for a reactor or US nuclear company, or in the national interest. Caps: 476,536 kg (2024), 470,376 (2025), 464,183 (2026), 459,083 (2027). All waivers end by Jan 1, 2028 — [Statute](https://www.congress.gov/118/plaws/publ62/PLAW-118publ62.htm)
- Exempt: imports by or under contract to DOE for national security or nonproliferation, and non-uranium isotopes — [Statute](https://www.congress.gov/118/plaws/publ62/PLAW-118publ62.htm)
- Russian side: Decree 1544 (Nov 14, 2024) rescinded TENEX's general license to export LEU to the US, and Decree 1516 (Oct 2, 2025) extended that through Dec 31, 2027. Each shipment now needs a specific license; "except for isolated delays" these have been granted — [Centrus 10-Q](https://www.sec.gov/Archives/edgar/data/1065059/000162828026053863/leu-20260630.htm)
- Centrus status at Aug 6, 2026: it holds waivers for deliveries already committed to US customers for 2024–2027 and foreign customers for re-export; a third application, filed Dec 11, 2024, for 2026–2027 future sales is still pending, and "it is uncertain" if it will be granted — [Centrus 10-Q](https://www.sec.gov/Archives/edgar/data/1065059/000162828026053863/leu-20260630.htm)
- The TENEX contract runs through 2028 — [Centrus 10-Q](https://www.sec.gov/Archives/edgar/data/1065059/000162828026053863/leu-20260630.htm)
- Under the separate Russian Suspension Agreement, quotas peaked in 2023 at about 24% of forecast US enrichment demand and fall to about 15% by 2028 — [Centrus 10-K](https://www.sec.gov/Archives/edgar/data/1065059/000162828026007117/leu-20251231.htm)
- Section 232: Proclamation 11001 addressed imports of processed critical minerals that threaten to impair national security (uranium is named as an energy-sector input) but chose negotiation rather than tariffs, told negotiators to consider price floors, and required an update within 180 days — [Proclamation 11001, Jan 20 2026](https://www.federalregister.gov/documents/2026/01/20/2026-01045/adjusting-imports-of-processed-critical-minerals-and-their-derivative-products-into-the-united). The Federal Register proclamation list through Nov 2, 2026 shows no later critical-minerals action

#### Current status: enrichment and HALEU
- Jan 5, 2026: DOE awarded $2.7 billion over ten years with a milestone structure: American Centrifuge Operating $900 million (HALEU), General Matter $900 million (HALEU), Orano Federal Services $900 million (LEU), plus $28 million to GLE — [DOE](https://www.energy.gov/articles/us-department-energy-awards-27-billion-restore-american-uranium-enrichment)
- Centrus finished its required HALEU production in mid-June 2026, cumulative output above 1,900 kg, with first new cascades targeted for 2029 at an initial 12 t/yr — [WNA](https://world-nuclear.org/information-library/country-profiles/countries-t-z/usa-nuclear-fuel-cycle)
- **The only US HALEU cascade stopped producing under its DOE contract.** A June 30, 2026 amendment extended the HALEU Operation Contract to Sept 30, 2026 with three months of cascade maintenance and storage, "with no HALEU production," for a fixed $15.0 million. DOE "does not currently intend to exercise further options," and the proposed FY2027 budget does not fund the cascade. Centrus is negotiating to run it privately, with no assurance of agreement — [Centrus 10-Q](https://www.sec.gov/Archives/edgar/data/1065059/000162828026053863/leu-20260630.htm)
- Oct 29, 2026: Centrus shipped its first new centrifuge from Oak Ridge to Piketon and says its supply chain is complete, both ahead of its year-end target — [Centrus](https://www.sec.gov/Archives/edgar/data/1065059/000162828026068047/ex991_firstcentrifuge.htm)
- Conversion supply: Orano said Malvési disruptions cut 2026 UF6 output to about 9 million kgU against a target of at least 13 million — [Cameco MD&A](https://www.sec.gov/Archives/edgar/data/1009001/000119312526439858/d106072dex992.htm)
- Supply events noted in Q3: TQZ sulphuric acid plant slipped to Q3 2027–Q1 2028; Russia restricted acid exports through 2026; Niger gave the former SOMAÏR permit to state-owned Tsumco in August; Deep Yellow deferred Tumas FID; Peninsula withdrew 2026 Lance guidance — [Cameco MD&A](https://www.sec.gov/Archives/edgar/data/1009001/000119312526439858/d106072dex992.htm); [Kazatomprom 1H26](https://www.kazatomprom.kz/en/media/view/Kazatomprom%20announces%201H2026%20Financial%20Results%20)
- Kazatomprom says the TQZ delay will be factored into 2027 production guidance — [Kazatomprom 1H26](https://www.kazatomprom.kz/en/media/view/Kazatomprom%20announces%201H2026%20Financial%20Results%20)

#### Current status: spent fuel and recycling
- Nuclear Lifecycle Innovation Campuses: DOE RFI Jan 28, 2026; 28 applications from 26 states; MOUs with Utah, Tennessee, Oklahoma, Louisiana and Idaho (July 2026), West Virginia (September 2026). Campuses would co-locate fuel fabrication, enrichment, reprocessing and waste disposition — [DOE program page](https://www.energy.gov/ne/nuclear-lifecycle-innovation-campuses); [DOE, Jul 28 2026](https://www.energy.gov/articles/nuclear-lifecycle-innovation-campuses-contenders-announced)
- DOE's own pages conflict on the release date: the program page says July 24, the article is dated July 28
- *NRC v. Texas* (June 18, 2025): the Supreme Court reversed the Fifth Circuit because Texas and Fasken were not parties to the licensing proceeding. It did not decide whether NRC may license away-from-reactor storage — [Opinion](https://www.law.cornell.edu/supremecourt/text/23-1300); [WNA](https://world-nuclear.org/information-library/country-profiles/countries-t-z/usa-nuclear-fuel-cycle)
- Holtec's New Mexico project received an NRC license in May 2023, was blocked by state law, and was dropped in October 2025 citing an untenable path forward — [WNA](https://world-nuclear.org/information-library/country-profiles/countries-t-z/usa-nuclear-fuel-cycle)
- DOE offered 20 tons of surplus plutonium in October 2025; in May 2026 it entered advanced talks with Exodys, SHINE, Standard Nuclear, Flibe, and Oklo with newcleo. Oklo plans an Oak Ridge recycling and fuel plant and is in NRC pre-application — [WNA](https://world-nuclear.org/information-library/country-profiles/countries-t-z/usa-nuclear-fuel-cycle)
- EO 14302 (May 2025) ordered a national policy report on spent fuel within 240 days, covering reprocessing and moving fuel to government-owned, privately operated facilities — [EO 14302](https://www.federalregister.gov/documents/2025/05/29/2025-09801/reinvigorating-the-nuclear-industrial-base)
- DOE's most recent federal interim storage milestone I found is CD-0 (mission need), May 15, 2024 — [DOE](https://www.energy.gov/ne/articles/department-energy-moves-forward-consolidated-interim-storage-facility-project-spent)

#### History: how coal got here (2024–2025)
- 2024 output fell 11.3% to 512.5 MMst; mines fell from 560 to 524 — [EIA ACR](https://www.eia.gov/coal/annual/)
- Exports fell 16 MMst in 2025 to 93 MMst. China dropped 92% after tariffs of 15% (February) and 34% (April) — [EIA, Apr 1 2026](https://www.eia.gov/todayinenergy/detail.php?id=67405)
- 2025 coal generation rose 13% and power-sector burn 12% — [EIA, Apr 1 2026](https://www.eia.gov/todayinenergy/detail.php?id=67405). MISO gas prices rose 63% and coal 3% — [EIA, May 20 2026](https://www.eia.gov/todayinenergy/detail.php?id=67705)
- Only 2.6 GW retired in 2025, the least since 2010, against 8.5 GW planned: 4.8 GW delayed, 1.1 GW cancelled. Plans for 2026 were 6.4 GW at that time, almost 4% of the fleet — [EIA, Apr 13 2026](https://www.eia.gov/todayinenergy/detail.php?id=67427)
- TVA reversed course: 2023–2024 decisions would have retired Cumberland and Kingston by 2026–2028, but February 2026 supplemental EIS preferred continued operation; depreciation falls about $99 million per quarter as a result — [TVA 10-Q, Aug 4 2026](https://www.sec.gov/Archives/edgar/data/1376986/000137698626000036/tve-20260630.htm)
- Policy chain: EO 14156 energy emergency, EO 14261 coal, EO 14262 grid (April 2025) — [EO 14156](https://www.federalregister.gov/documents/2025/01/29/2025-02003/declaring-a-national-energy-emergency); [EO 14261](https://www.federalregister.gov/documents/2025/04/14/2025-06380/reinvigorating-americas-beautiful-clean-coal-industry-and-amending-executive-order-14241); [EO 14262](https://www.federalregister.gov/documents/2025/04/14/2025-06381/strengthening-the-reliability-and-security-of-the-united-states-electric-grid)
- Presidential regulatory relief proclamations began in April 2025 (Proclamation 10914) and continued in July (10956) — [Proc. 10914](https://www.federalregister.gov/documents/2025/04/21/2025-06936/regulatory-relief-for-certain-stationary-sources-to-promote-american-energy); [Proc. 10956](https://www.federalregister.gov/documents/2025/07/23/2025-13883/regulatory-relief-for-certain-stationary-sources-to-further-promote-american-energy)

### Inferences
- The 2025 coal bump looks weather-and-gas-driven rather than structural. Burn fell 6.3% in EIA's 2026 forecast and a further 4.8% in 2027 even with retirements deferred, and exports are doing more of the work (up about 10.6% in 2026).
- The 2026 waiver cap of 464,183 kg is about 3.1–3.6 million SWU at 4.4–4.95% assays (my calculation), which is close to Russia's 26% of 13 million SWU (about 3.4 million). US purchases of Russian-origin SWU appear to be near the legal ceiling, so the Jan 1, 2028 cliff is a real volume, not a technicality. The two figures measure different things (import cap versus purchases by origin), so this is an approximation.
- DOE is funding a future HALEU plant while declining to pay for today's output, so there is a gap of up to about three years before new cascades unless Centrus reaches a commercial deal.
- DOE issuing Centralia on the ruling day suggests it reads the decision narrowly (expired order, specific facts) and will force petitioners to litigate order by order. The Nov 14 Campbell renewal is the first clean test, since that plant's own first order is now vacated.
- Lease results suggest cheap federal coal is not the binding constraint. Lower royalties do not create demand when the buyer faces a shrinking fleet.

### Gaps
- **Whether DOE sought rehearing or en banc review.** CMS on Oct 27 still spoke of expecting an appeal. If FRAP 40's 45-day federal-party window applies, the deadline was about Oct 26, 2026 and the certiorari period would run to about Dec 10, 2026. Both are my reading and unconfirmed. I could not read the docket.
- October 2026 month-end uranium prices. Cameco's table stops at September.
- SWU spot after June 30, 2026, and a primary UxC or TradeTech source for any SWU figure. All SWU numbers come via Centrus's filings. Note that the $220 and $200 data points imply a decline in Q4 2025 that I could not independently verify.
- Q3 2026 results for Peabody, Core, Warrior and Centrus were not on EDGAR when checked. Alpha's definitive numbers arrive Nov 6.
- Kazatomprom's 3Q26 trading update and 2027 guidance were not found.
- EIA's weekly coal spot table renders by script and returned no numbers. No primary PRB, CAPP, Newcastle, API2 or PLV price series is in these notes.
- Whether the Section 232 180-day update occurred. It would not necessarily appear in the Federal Register.
- Whether the January 2026 proclamation's scope includes enriched uranium specifically, as opposed to naming uranium generally.
- Whether DOE granted any 2026 waiver after Aug 6, 2026, and what waivers other importers hold. A DOE waiver in July 2024 covered 2024–2025 committed deliveries with 2026–2027 deferred — [S&P Global](https://www.spglobal.com/energy/en/news-research/latest-news/electric-power/071924-doe-allows-nuclear-company-centrus-to-import-russian-uranium-in-2024-25) [search summary only]
- Whether the EO 14302 spent-fuel report was delivered or published.
- What happened to the Piketon cascade after Sept 30, 2026. Centrus's Q3 filing was not available, and I found no notice of a commercial operating agreement with DOE.
- STEO quirk: Table 6 shows Q1 2026 regional output identical to Q1 2025 (39.7/22.9/69.7, total 132.3), while the QCR gives 39.2/22.1/70.5 (total 131.9). The STEO 2026 annual total of 521.4 may be off by a few tenths. The QCR page also carries a hidden note that Q1 production data were unavailable at publication, which may be stale.

## What are the live disagreements, and what is the strongest evidence on each side?

### Takeaway
The biggest live fights are whether DOE can keep using 202(c) after a court said no, whether the orders buy reliability or just bill customers, whether uranium's term-price rise reflects a real deficit, and whether the US enrichment pipeline is a needed rebuild or a coming glut. The evidence is strongest against the coal orders on law and strongest for tightness in fuel on contract prices.

### Cited Findings

#### 1. Does 202(c) reach retirements?
- **DOE:** the statute "broadly defines what constitutes an emergency," with broad discretion; petitioners' limits are "nonexistent limitations" (March 2026 brief) — [Jones Day](https://www.jonesday.com/en/insights/2026/06/doe-orders-on-availability-of-coalfired-power-plants-challenged-in-court). DOE also argues NERC's 2025 LTRA puts MISO at high risk over five years — [DOE, Aug 14 2026](https://www.energy.gov/articles/energy-secretary-keeps-coal-fired-generation-operational-midwest)
- **Court:** the five-year rationale "falls even farther outside the meaning of 'emergency.'" DOE's reading "would empower it to pick its preferred power sources in Michigan—or, presumably, any other state" — [Opinion](https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159.pdf)
- **Commentary:** the court treated 202(c) as an emergency backstop and applied the post-*Loper Bright* rule that courts decide scope of authority independently — [ArentFox Schiff, Sept 16 2026](https://www.afslaw.com/perspectives/energy-cleantech-counsel/dc-circuit-decision-emphasizes-limits-does-emergency-grid)
- **Still open:** DOE has continued issuing orders and the subsequent orders stand until challenged — [CMS 10-Q](https://www.sec.gov/Archives/edgar/data/811156/000081115626000032/cms-20260930.htm)

#### 2. Do the orders buy reliability at a fair price?
- **For:** Campbell ran above 650 MW every day during Fern (Jan 21–Feb 1, 2026), and DOE credits coal as "the MVP" and says hundreds of lives were likely saved — [DOE, Feb 17 2026](https://www.energy.gov/articles/energy-secretary-prevents-closure-coal-plant-provided-essential-power-during-winter-storm)
- **For:** coal generation rose 31% week on week in Fern and reached 21% of Lower 48 generation — [EIA, Jan 28 2026](https://www.eia.gov/todayinenergy/detail.php?id=67084). DOE says support avoids about $50 billion of new build — [Canary](https://www.canarymedia.com/articles/fossil-fuels/trump-pro-coal-policies-costing-us)
- **Against:** Schahfer was offline for repairs from February, Centralia has sat idle, Craig needed a valve repair, and CenterPoint asked not to have Culley renewed, calling it unreliable and unnecessary — [Canary](https://www.canarymedia.com/articles/fossil-fuels/trump-coal-plant-orders-retiring-map)
- **Against:** petitioners cite grid-operator data showing adequate capacity through at least May 2027 — [Jones Day](https://www.jonesday.com/en/insights/2026/06/doe-orders-on-availability-of-coalfired-power-plants-challenged-in-court). The court found MISO and NERC had mitigation tools short of a federal order — [Opinion](https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159.pdf)
- **Against:** costs exceed market revenue by nearly a factor of two at Campbell (gross $647 million vs. $344 million revenue) — [CMS 10-Q](https://www.sec.gov/Archives/edgar/data/811156/000081115626000032/cms-20260930.htm)

#### 3. Coal revival or managed decline?
- **Revival:** Core cites fleet capacity factors under 50%, leaving room to run harder, plus AI load and federal support — [Core, Aug 6 2026](https://www.sec.gov/Archives/edgar/data/1710366/000171036626000053/cnrq22026er-exhibit991.htm). Alliance sees customers' burn rising with data centers, with 31.7 million tons priced for 2027 — [ARLP](https://www.sec.gov/Archives/edgar/data/1086600/000110465926118616/arlp-ex99d1.htm)
- **Revival:** dark spreads have outrun spark spreads in MISO since late 2024 — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67705). TVA is keeping units it planned to retire — [TVA 10-Q](https://www.sec.gov/Archives/edgar/data/1376986/000137698626000036/tve-20260630.htm)
- **Decline:** EIA has coal generation falling to 665.7 bn kWh by 2027 and capacity to 154.1 GW, with share at 15% — [STEO](https://www.eia.gov/outlooks/steo/archives/oct26.pdf). Monthly outlooks kept being cut in 2026 — [Argus, July 2026](https://www.argusmedia.com/en/news-and-insights/latest-market-news/2810979-eia-further-lowers-us-coal-power-2-year-outlook)
- **Decline:** both big PRB producers reported Q2 2026 costs above revenue per ton — [Peabody](https://www.sec.gov/Archives/edgar/data/1064728/000106472826000038/btu8k20260729ex991.htm); [Core](https://www.sec.gov/Archives/edgar/data/1710366/000171036626000053/cnrq22026er-exhibit991.htm). Core itself cited moderate weather, low gas prices and "inflated customer stockpiles"

#### 4. Met coal: cyclical trough or structural discount?
- Core says US East Coast assessments lag Australian indices by a "historically wide margin" after two years of falling global hot metal output and expects convergence — [Core](https://www.sec.gov/Archives/edgar/data/1710366/000171036626000053/cnrq22026er-exhibit991.htm)
- Alpha's Q3 margin was about $14/t and it lost money; Warrior's 66% PLV realization reflects "persistently low second tier price relativities" — [Alpha](https://www.sec.gov/Archives/edgar/data/1704715/000170471526000038/a102326preliminarypressrel.htm); [Warrior](https://www.sec.gov/Archives/edgar/data/1691303/000119312526335017/hcc-ex99_1.htm)

#### 5. Is uranium really short?
- **Tight:** term price up $13.50 over 12 months to $96.50, near its highest since 2011 in constant dollars; utility RFPs now returning — [Cameco MD&A](https://www.sec.gov/Archives/edgar/data/1009001/000119312526439858/d106072dex992.htm). A run of project slippage in 2026 supports the deficit case — same source
- **Tight:** requirements rise from about 68,920 tU in 2025 to over 150,000 tU in 2040 in WNA's reference case — [WNA](https://world-nuclear.org/information-library/nuclear-fuel-cycle/uranium-resources/uranium-markets)
- **Loose near term:** spot volumes fell to about 9 Mlb in Q3; US inventories rose 9%; US reactor loadings fell 15% in 2025; US purchases fell 16% — [Cameco MD&A](https://www.sec.gov/Archives/edgar/data/1009001/000119312526439858/d106072dex992.htm); [EIA UMAR](https://www.eia.gov/uranium/marketing/)
- **Loose near term:** the Red Book showed identified resources up 2.1%, though it warned adequate prices and contracting are required — [Cameco MD&A](https://www.sec.gov/Archives/edgar/data/1009001/000119312526439858/d106072dex992.htm)
- **Fundamental or flows?** SPUT's activity visibly moves spot: Kazatomprom attributes the May–June flattening to lower SPUT activity — [Kazatomprom 2Q26](https://www.kazatomprom.kz/en/media/view/operatsionnie_rezultati_deyatelnosti_ao_nak_kazatomprom_za_2i_kvartal_2026_goda). Two vehicles hold about 106 Mlb (SPUT plus Yellow Cake), about 2.3 times US 2025 purchases (my calculation)

#### 6. Enrichment: bottleneck or glut in waiting?
- **Bottleneck:** Russia is 43% of world capacity and non-Russian supply falls short of non-Russian demand; spot SWU sits near a record — [Centrus 10-K](https://www.sec.gov/Archives/edgar/data/1065059/000162828026007117/leu-20251231.htm). Conversion and enrichment additions can take five years or more — [Yellow Cake insights](https://www.yellowcakeplc.com/insights/)
- **Glut risk:** WNA says global capacity should still exceed demand into the early 2030s, though the market has segmented since 2022 — [WNA](https://world-nuclear.org/information-library/nuclear-fuel-cycle/conversion-enrichment-and-fabrication/uranium-enrichment). US proposals add up to about 21.7 million SWU/yr (0.7 + 2.1 + 5.5 + 6 + 7.4) before General Matter and Centrus, against 13 million SWU of fleet need (my sum, from [WNA's table](https://world-nuclear.org/information-library/country-profiles/countries-t-z/usa-nuclear-fuel-cycle))
- **Caveats on that sum:** GLE's plant re-enriches tails to natural-grade uranium, so its output competes with mined uranium rather than LEU — [WNN](https://www.world-nuclear-news.org/articles/regulatory-milestone-for-us-laser-enrichment-plant). Orano ramps to 2039 and LIS Technologies is early-stage — [WNA](https://world-nuclear.org/information-library/country-profiles/countries-t-z/usa-nuclear-fuel-cycle)
- **Russian persistence:** UxC's Q3 2026 outlook essay is titled "No Half-Life in Sight: Russia's Everlasting SWU" — [UxC](https://www.uxc.com/) (title only; report is paywalled)

#### 7. Will the January 2028 Russian cliff hold?
- **Yes:** the statute is explicit, and Russia's own decree runs to Dec 31, 2027 — [Statute](https://www.congress.gov/118/plaws/publ62/PLAW-118publ62.htm); [Centrus 10-Q](https://www.sec.gov/Archives/edgar/data/1065059/000162828026053863/leu-20260630.htm)
- **Pressure the other way:** Centrus says other sources "are not sufficient to replace the TENEX supply" and warns of material harm absent further waivers — [Centrus 10-Q](https://www.sec.gov/Archives/edgar/data/1065059/000162828026053863/leu-20260630.htm). Near-term US additions are only 0.7 million SWU by 2027 — [WNA](https://world-nuclear.org/information-library/country-profiles/countries-t-z/usa-nuclear-fuel-cycle)
- **Relief valve:** Orano's Tricastin extension adds 2.5 million SWU from 2028 to 2030 — [WNA](https://world-nuclear.org/information-library/nuclear-fuel-cycle/conversion-enrichment-and-fabrication/uranium-enrichment)

#### 8. Is HALEU demand real?
- **Yes:** Centrus: "demand for HALEU is real and it is accelerating," with binding orders and prepayments — [Centrus-Antares](https://www.sec.gov/Archives/edgar/data/1065059/000162828026062535/ex991_centrusandantaress.htm)
- **Unproven:** the same company's 10-Q says there are "no guarantees about whether or when government or commercial demand for HALEU will materialize," and DOE itself declined to keep buying output from the cascade after mid-2026 — [Centrus 10-Q](https://www.sec.gov/Archives/edgar/data/1065059/000162828026053863/leu-20260630.htm). DOE still calls commercial supply unavailable, and its allocations are conditional — [DOE](https://www.energy.gov/ne/haleu-availability-program)

#### 9. Spent fuel: recycle, store or bury?
- **Recycling push:** EO 14302 and the campuses put reprocessing beside enrichment and fabrication; 26 states applied — [DOE](https://www.energy.gov/articles/nuclear-lifecycle-innovation-campuses-contenders-announced)
- **Limits:** "US success has been patchy" and policy shifts undid past efforts; Yucca was designated by statute in 1987 and then defunded in 2009; no private interim site has gone ahead, and New Mexico's state law blocked Holtec's licensed project — [WNA](https://world-nuclear.org/information-library/country-profiles/countries-t-z/usa-nuclear-fuel-cycle)

### Inferences
- On 202(c), the law now favors challengers but the practical outcome depends on timing. Each order expires before courts can reach it, so unless a court stays or enjoins renewals, DOE can keep plants open for the rest of the term. Cost recovery at FERC is where the ruling could bite first, because vacatur raises the question of whether costs under an unlawful order can be billed.
- The reliability case is real for a unit that actually runs in a cold snap and weak for broken units. The orders are not differentiated by unit condition.
- The uranium debate is really about timing. Term prices are forward-looking and rising; spot is an inventory-financing market. Both can be right until utilities' uncovered requirements (186 Mlb unfilled for the US alone) force buying.
- The "glut" and "bottleneck" views can both be true by region and date: tight for Western LEU to about 2030, potentially long in the 2030s if all projects proceed, which few will.

### Gaps
- Independent modeling of Campbell's marginal reliability value. I found company and advocacy numbers but no ISO or NERC study of the specific plants. Grid Strategies, Brattle and LBNL work was not retrieved.
- Any FERC ruling on whether costs under the vacated order remain recoverable.
- A primary Energy Institute at Haas, Heatmap, Latitude or RBN analysis. Listing pages showed nothing on point, or the sites were blocked or paywalled.
- WNA's own numbers conflict on Metropolis: its table shows 7,000 tU licensed capacity and its text says a license for up to 15,000 tU, producing at 50–70% of capacity.

## What do newcomers commonly get wrong?

### Takeaway
Most errors come from treating these as simple commodities with one price, or from reading a headline ("banned," "vacated," "saved") as a final state. In practice the ban has waivers, the ruling reached one expired order, and the prices utilities pay trail the quoted ones by years.

### Cited Findings
- **"The court ended the coal orders."** It vacated only the first, already expired, Campbell order. Later orders remain in force — [CMS 10-Q](https://www.sec.gov/Archives/edgar/data/811156/000081115626000032/cms-20260930.htm); [Opinion](https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159.pdf)
- **"Campbell cost $303 million."** That is net of $344 million of market revenue. Gross is about $647 million, and it runs only through Sept 30, 2026 — [CMS 10-Q](https://www.sec.gov/Archives/edgar/data/811156/000081115626000032/cms-20260930.htm)
- **"All 202(c) orders are the same."** Historically the power addressed short-term crises like war and extreme weather, and DOE still issues such weather orders alongside the 90-day stay-open orders. Order counts mix the two — [Opinion](https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159.pdf); [DOE CESER](https://www.energy.gov/ceser/listings/ceser-news)
- **"DOE's 17 GW saved equals 17 GW of orders."** Orders cover far less: EIA lists about 3.2 GW in 2025 (1,331 + 670 + 722 + 90 + 427 MW). The rest reflects owners' own decisions — [DOE](https://www.energy.gov/articles/energy-secretary-keeps-northwest-coal-generating-plant-online); [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67427)
- **"Coal is back."** 2025 generation rose 13%, but EIA has it down 5.7% in 2026 — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67405); [STEO](https://www.eia.gov/outlooks/steo/archives/oct26.pdf)
- **"Coal production tracks US coal burn."** Exports are about 20% of 2026 forecast output, and met coal is priced off steel and Australian indices, not US power — [STEO](https://www.eia.gov/outlooks/steo/archives/oct26.pdf)
- **"Tons are tons."** PRB coal at $14/ton and Appalachian coal at $62/ton are not comparable without Btu and freight — [EIA](https://www.eia.gov/coal/markets/); [ARLP](https://www.sec.gov/Archives/edgar/data/1086600/000110465926118616/arlp-ex99d1.htm)
- **"Cheap federal leases will revive mining."** The 2025 sales drew sole bids or failed — [Daily Montanan](https://dailymontanan.com/2025/10/15/market-for-new-coal-leases-at-odds-with-federal-platform/) [search summary only]
- **"Plant size is a single number."** Campbell is 1,420 MW (DOE), 1,331 MW (EIA), 1,407 MW nameplate (CMS), 1,560 MW (ArentFox) — [DOE](https://www.energy.gov/articles/energy-secretary-keeps-coal-fired-generation-operational-midwest); [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67427); [CMS](https://www.sec.gov/Archives/edgar/data/811156/000081115626000032/cms-20260930.htm); [ArentFox](https://www.afslaw.com/perspectives/energy-cleantech-counsel/dc-circuit-decision-emphasizes-limits-does-emergency-grid)
- **"The spot price is the uranium price."** Only 13% of 2025 US deliveries were spot. Utilities paid $58.46/lb on average while spot traded far higher. Kazatomprom realized $67.88/lb in H1 2026 with spot at about $86 — [EIA UMAR](https://www.eia.gov/uranium/marketing/); [Kazatomprom 1H26](https://www.kazatomprom.kz/en/media/view/Kazatomprom%20announces%201H2026%20Financial%20Results%20)
- **"Uranium is on an exchange."** It is priced by assessors from private deals — [Cameco](https://www.cameco.com/invest/markets/uranium-price)
- **"Russian uranium is banned."** The Act covers LEU, allows capped waivers to Jan 1, 2028, and Russia still supplied 26% of 2025 US SWU — [Statute](https://www.congress.gov/118/plaws/publ62/PLAW-118publ62.htm); [EIA UMAR](https://www.eia.gov/uranium/marketing/)
- **"The US imports its uranium from Russia."** By origin, the top sources were Canada, Kazakhstan and Australia; the Russian exposure is enrichment — [EIA UMAR](https://www.eia.gov/uranium/marketing/)
- **"The US already makes HALEU at scale."** Centrus's total is about 1.9 t cumulative, its DOE contract moved to maintenance with no production from July 2026, and DOE says HALEU "is not currently available from domestic suppliers" — [WNA](https://world-nuclear.org/information-library/country-profiles/countries-t-z/usa-nuclear-fuel-cycle); [Centrus 10-Q](https://www.sec.gov/Archives/edgar/data/1065059/000162828026053863/leu-20260630.htm); [DOE](https://www.energy.gov/ne/haleu-availability-program)
- **"Centrus is the American enricher."** Today's only US commercial LEU plant is Urenco's, whose parent is jointly owned from Germany, the Netherlands and the UK. Centrus mostly resells purchased SWU, with TENEX over half of near-term supply — [WNA](https://world-nuclear.org/information-library/country-profiles/countries-t-z/usa-nuclear-fuel-cycle); [Centrus 10-Q](https://www.sec.gov/Archives/edgar/data/1065059/000162828026053863/leu-20260630.htm)
- **"Centrus's $3.7 billion backlog is firm."** About $3.0 billion is contingent, tied mainly to building capacity — [Centrus 10-Q](https://www.sec.gov/Archives/edgar/data/1065059/000162828026053863/leu-20260630.htm)
- **"A DOE award funds a plant."** $900 million is one piece of a multibillion build and is paid against milestones. Orano's project alone is $5 billion — [DOE](https://www.energy.gov/articles/us-department-energy-awards-27-billion-restore-american-uranium-enrichment); [WNA](https://world-nuclear.org/information-library/country-profiles/countries-t-z/usa-nuclear-fuel-cycle)
- **"SWU is a physical quantity."** It is a measure of effort and depends on tails. The same kg of 5% LEU can take 7.9 or 8.9 SWU — [WNA](https://world-nuclear.org/information-library/nuclear-fuel-cycle/conversion-enrichment-and-fabrication/uranium-enrichment)
- **"The world is short of enrichment."** WNA says global capacity exceeds demand into the early 2030s and that the market has segmented since 2022 as Western buyers left Russia. The shortage is in supply Western utilities are willing and allowed to buy — [WNA](https://world-nuclear.org/information-library/nuclear-fuel-cycle/conversion-enrichment-and-fabrication/uranium-enrichment)
- **"The Nuclear Waste Fund pays the utilities' damages."** Those come from the Judgment Fund — [WNA](https://world-nuclear.org/information-library/country-profiles/countries-t-z/usa-nuclear-fuel-cycle)
- **"The Supreme Court approved private interim storage."** It ruled on party status and left NRC's authority undecided — [Opinion](https://www.law.cornell.edu/supremecourt/text/23-1300)
- **"Lifecycle campus MOUs mean sites are chosen."** DOE describes the states as potential hosts "continuing to explore" — [DOE](https://www.energy.gov/ne/nuclear-lifecycle-innovation-campuses)

### Inferences
- A useful habit for both sectors: for any number, ask gross or net, spot or delivered, order or plant, and which date. Most public disputes here disappear or sharpen once those four are pinned down.
- "Domestic" needs defining. US-sited (Urenco USA), US-owned (Centrus, General Matter) and US-origin uranium are three different tests, and policy language blurs them. General Matter itself markets its plant as "America's first U.S.-owned commercial enrichment facility."

### Gaps
- No survey or practitioner source lists common errors. This section is my synthesis from the primary record.

## Which leading indicators, data releases and calendar events do practitioners track?

### Takeaway
The near-term calendar is dense: five stay-open orders expire between Nov 14 and Dec 25, 2026, and the Campbell renewal is the first test after the ruling. For fuel, watch month-end uranium, term price and SWU, Kazatomprom's 2027 guidance, the Russian waiver file, and NRC decisions on GLE and Orano.

### Cited Findings

#### Calendar (dates as published)
- **Nov 6, 2026:** Alpha definitive Q3 results and 2027 outlook — [Alpha](https://www.sec.gov/Archives/edgar/data/1704715/000170471526000038/a102326preliminarypressrel.htm)
- **Nov 14, 2026:** Campbell order expires; first renewal decision after the ruling — [CMS 10-Q](https://www.sec.gov/Archives/edgar/data/811156/000081115626000032/cms-20260930.htm)
- **Nov 16, 2026:** Partial Repeal of Carbon Pollution Standards takes effect — [Federal Register](https://www.federalregister.gov/documents/2026/09/17/2026-19071/partial-repeal-of-the-carbon-pollution-standards-for-fossil-fuel-fired-electric-generating-units)
- **November 2026:** EIA Annual Coal Report and DUPR Q3 due — [EIA ACR](https://www.eia.gov/coal/annual/); [DUPR](https://www.eia.gov/uranium/production/quarterly/)
- **Nov 30, 2026:** Stanton 1 order expires — [DOE](https://www.energy.gov/articles/energy-secretary-saves-coal-fired-generation-going-offline-florida)
- **Dec 11, 2026:** Centralia order expires — [DOE](https://www.energy.gov/articles/energy-secretary-keeps-northwest-coal-generating-plant-online)
- **Dec 18, 2026:** Schahfer and Culley orders expire — [NiSource](https://www.sec.gov/Archives/edgar/data/1111711/000111171126000100/nix-20260930.htm)
- **Dec 25, 2026:** Craig 1 order expires — [DOE](https://www.energy.gov/articles/trump-administration-mitigates-blackout-risks-keeping-colorado-coal-plant-online)
- **December 2026:** scheduled retirements at Comanche and Sherburne County, the next likely targets — [Canary](https://www.canarymedia.com/articles/fossil-fuels/trump-coal-plant-orders-retiring-map)
- **By year-end 2026:** GLE final safety evaluation; several utility RFP responses due — [WNN](https://www.world-nuclear-news.org/articles/regulatory-milestone-for-us-laser-enrichment-plant); [Cameco MD&A](https://www.sec.gov/Archives/edgar/data/1009001/000119312526439858/d106072dex992.htm)
- **Early 2027:** GLE license expected — [WNN](https://www.world-nuclear-news.org/articles/regulatory-milestone-for-us-laser-enrichment-plant)
- **About May 2027:** end of the 12-month NRC review of Orano's Project Ike, if on schedule (my date, from a May 2026 acceptance) — [WNA](https://world-nuclear.org/information-library/country-profiles/countries-t-z/usa-nuclear-fuel-cycle)
- **July 2027:** next EIA UMAR; May 2027: next DUPR Annual — [EIA UMAR](https://www.eia.gov/uranium/marketing/); [DUPR Annual](https://www.eia.gov/uranium/production/annual/)
- **Q3 2027–Q1 2028:** TQZ acid plant commissioning — [Kazatomprom](https://www.kazatomprom.kz/en/media/view/Kazatomprom%20announces%201H2026%20Financial%20Results%20)
- **Dec 31, 2027 / Jan 1, 2028:** Russian decree period, Yellow Cake–Kazatomprom framework and all US waivers end — [Centrus 10-Q](https://www.sec.gov/Archives/edgar/data/1065059/000162828026053863/leu-20260630.htm); [Yellow Cake](https://www.yellowcakeplc.com/); [Statute](https://www.congress.gov/118/plaws/publ62/PLAW-118publ62.htm)
- **2029:** first new Centrus cascades; **2030:** Westinghouse LEU+ plant and GLE targets; **Dec 31, 2029:** met coal 45X ends; **Sept 30, 2034:** 7% royalty cap ends — [WNA](https://world-nuclear.org/information-library/country-profiles/countries-t-z/usa-nuclear-fuel-cycle); [WNN](https://www.world-nuclear-news.org/articles/westinghouse-invests-usd1-billion-in-us-leu-fuel-plant); [P.L. 119-21](https://www.govinfo.gov/content/pkg/PLAW-119publ21/pdf/PLAW-119publ21.pdf)

#### Recurring data
- **EIA STEO** (monthly): the coal table for production, burn, exports and stocks; Table 7e for capacity. Latest released Oct 6, 2026 — [EIA](https://www.eia.gov/outlooks/steo/report/elec_coal_renew.php)
- **EIA Quarterly Coal Report:** exports by destination and customs district, prices, stocks. Latest Oct 1, 2026; next release listed as TBD — [EIA](https://www.eia.gov/coal/production/quarterly/)
- **EIA Coal Markets** weekly: S&P-sourced spot prices for CAPP, NAPP, Illinois Basin and PRB. EIA dropped Uinta after the vendor stopped the series in April 2024 — [EIA](https://www.eia.gov/coal/markets/)
- **EIA-860M** (Preliminary Monthly Electric Generator Inventory): the planned retirement list, the source for which units are next — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67427)
- **EIA-923:** coal receipts and transport costs — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67346)
- **Dark and spark spreads** by region, and days of burn from power-sector stocks (EIA's end-September 100 MMst estimate) — [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67705); [STEO](https://www.eia.gov/outlooks/steo/archives/oct26.pdf)
- **DOE CESER news page:** orders appear here first; each order page lists rehearing filings — [DOE](https://www.energy.gov/ceser/listings/ceser-news)
- **Utility 10-Qs:** the best public cost data. CMS (Campbell), NiSource (Schahfer), CenterPoint (Culley) — [CMS](https://www.sec.gov/Archives/edgar/data/811156/000081115626000032/cms-20260930.htm); [NiSource](https://www.sec.gov/Archives/edgar/data/1111711/000111171126000100/nix-20260930.htm); [CenterPoint](https://www.sec.gov/Archives/edgar/data/1130310/000113031026000048/cnp-20260930.htm)
- **FERC:** approval of MISO's revised compliance filing for Schedule 55 unlocks Schedule 56 and billing — [NiSource](https://www.sec.gov/Archives/edgar/data/1111711/000111171126000100/nix-20260930.htm)
- **Producer commitments:** priced tons for next year (Alliance 31.7 million for 2027) and PLV realization percentages — [ARLP](https://www.sec.gov/Archives/edgar/data/1086600/000110465926118616/arlp-ex99d1.htm); [Warrior](https://www.sec.gov/Archives/edgar/data/1691303/000119312526335017/hcc-ex99_1.htm)
- **Uranium:** Cameco's month-end table of spot and long-term averages; UxC and TradeTech weeklies (paid) — [Cameco](https://www.cameco.com/invest/markets/uranium-price)
- **Term volumes:** UxC-reported totals, 42 Mlb through Sept 30, 2026, via Cameco each quarter. Practitioners watch these against annual reactor requirements of about 68,920 tU, or roughly 179 Mlb (my conversion) — [Cameco MD&A](https://www.sec.gov/Archives/edgar/data/1009001/000119312526439858/d106072dex992.htm); [WNA](https://world-nuclear.org/information-library/nuclear-fuel-cycle/uranium-resources/uranium-markets)
- **SPUT discount to NAV and at-the-market activity:** the average discount narrowed to about 2.7% in H1 2026 — [SPUT Q2](https://sprott.com/media/kmvk2q4g/sput-q2-2026.pdf) [search summary only]; Sprott Inc. reports H1 ATM activity predominantly in the uranium trust — [Sprott Q2 MD&A](https://www.sec.gov/Archives/edgar/data/1512920/000162828026052907/sprott2026q2-mdaandfinanci.htm)
- **Kazatomprom:** quarterly trading updates, realized price, sulphuric acid status, 2027 guidance — [Kazatomprom](https://www.kazatomprom.kz/en/investors/novosti)
- **EIA UMAR** (annual): contract cover (174 Mlb) and unfilled requirements (186 Mlb), origin shares of uranium and SWU — [EIA](https://www.eia.gov/uranium/marketing/)
- **Red Book and WNA Fuel Report:** the 2026 Red Book came out in September; the WNA Nuclear Fuel Report tables cited here are the 2025 edition — [Cameco MD&A](https://www.sec.gov/Archives/edgar/data/1009001/000119312526439858/d106072dex992.htm); [WNA](https://world-nuclear.org/information-library/nuclear-fuel-cycle/conversion-enrichment-and-fabrication/uranium-enrichment)
- **Centrus 10-Qs:** waiver language, TENEX license language and backlog are the closest public read on Russian flows, and the next filing should show whether the Piketon cascade has a commercial operating deal after the Sept 30, 2026 contract end — [Centrus 10-Q](https://www.sec.gov/Archives/edgar/data/1065059/000162828026053863/leu-20260630.htm)
- **Federal Register:** coal lease sale notices and proclamations — [Example](https://www.federalregister.gov/documents/2025/09/10/2025-17362/notice-of-federal-competitive-coal-lease-sale-little-eccles-tract-utah-coal-lease-application)

### Inferences
- Five orders in about six weeks makes the Campbell decision a signal. If DOE renews on similar language, the next watch item is whether a court stays a renewal, not whether DOE retreats.
- The clearest leading signal for 2028 fuel tightness is the gap between Urenco and Centrus disclosures and waiver news. A waiver grant or denial for 2026–2027 would show DOE's stance months before prices do.
- For coal, watch gas more than policy in any given quarter. On EIA's heat rates, gas near $3/MMBtu is the switch zone, and Core named low gas as a headwind in Q2.
- Rising "unfilled" US requirements alongside falling loadings is cycle timing, so compare multi-year totals rather than single-year purchases.
- A trust trading at a discount to NAV generally cannot issue units accretively, so a narrow discount is a rough signal that SPUT can return as a spot buyer. This mechanism is my understanding of how such trusts work; it is not stated in the documents I read.

### Gaps
- Exact dates for STEO, Peabody, Core, Warrior, Centrus and Kazatomprom's next releases were not published on pages I could read.
- WNA Symposium and other industry conference dates for 2027 were not checked.
- Whether DOE publishes waiver decisions at all. I found no public waiver register, and the statute requires notice to Congress, not public posting.
- No direct access to the UxC, TradeTech, Argus or S&P paid price series that practitioners actually use.
