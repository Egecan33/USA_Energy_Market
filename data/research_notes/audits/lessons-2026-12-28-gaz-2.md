# Audit: three gas lessons checked against primary documents

Audited 2026-12-28. Lessons, English and Turkish: `tolling`, `spark-isi-orani`, `lng-netback`. The rest of the gas track is in a separate file.

## Method

Each document was opened on 2026-12-28 and read from its own text; formulas, tables and dates were compared with the section named in each row. Every worked example, table and quiz number was run again in Python. "Corrected" means that the source did not support the lesson and both languages were changed. "Could not check" means that no primary text was opened. Page numbers are PDF pages.

## Result

| Lesson | Confirmed | Corrected | Could not check | Claims | Status |
|---|---:|---:|---:|---:|---|
| `tolling` | 16 | 15 | 2 | 33 | draft to verified |
| `spark-isi-orani` | 13 | 12 | 1 | 26 | draft to verified |
| `lng-netback` | 13 | 16 | 2 | 31 | draft to verified |

## `tolling`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| Spark spread leaves out pipeline and other variable costs | [EIA, 2013-02-08][tie] | confirmed | |
| 2025 tested heat rates 7,535 and 10,975 | [EIA EPA Table 8.2][t82] | confirmed | |
| Physical toll, virtual toll, floor, revenue share | [Modo, part one][m1] (2025-09-04) | confirmed | |
| Ten ERCOT tolls, 1.6 GW, terms "largely unknown" | [Modo, part two][m2] (2025-09-05) | confirmed | |
| "Law firm panel in August 2026": tolls 15 years or longer, hyperscaler tolls common | [Battery Gold Rush][nrf] | corrected | The panel was in mid-June and was printed on 2026-08-26. One CEO said hyperscalers were "more open" to tolls, not that tolls were common |
| NRG 1.2 GW deal: 15 years, over 95% capacity payments | [Utility Dive][ud] (2026-08-06) | corrected | The deal was not final. The article does not use the phrase "capacity-backed energy services deal" |
| CAISO: contracts are 80% of battery revenue, 193 of 292 units | [Modo, CAISO][m3] | corrected | Figures hold; the article is dated 2026-09-23, not 2026-10-12 |
| ERCOT is energy-only | [Potomac ERCOT 2025][erc] pp. 120-121 | confirmed | Source added |
| Block hours; peak windows for PJM, ERCOT and MISO | [ICE PMI][pmi]; [ICE ERN][ern]; [BPM-004 r29][b4] §4.10.8.1(c), p. 146 | confirmed | |
| Holiday list; Sunday moves to Monday | [BPM-004 r29][b4]; [PJM 2026 calendar][cal] | corrected | A Saturday holiday does not move. BPM-004 lists the days without calling them NERC holidays; PJM's calendar prints NERC's list |
| RGGI factor 0.0583 short tons/MMBtu; "10 percent low" | [EIA coefficients][co2], 116.65 lb/MMBtu | corrected | 0.053 is 9 percent below 0.0583 |
| No-load cost definition | [PJM OATT][oatt], Definitions L-M-N, p. 102 (2026-06-27, ER26-2319-000) | confirmed | |
| Day-ahead operating reserve credit | [M28 Rev. 105][m28] §5.2.1, pp. 47-49 | corrected | The formula was right but left out the Day-ahead Operating Reserve Offset. Stated now |
| RSG and NCPC are the MISO and ISO-NE names | [MISO IMM 2025][mimm]; [ISO-NE AMR 2025][amr] §4.5 | confirmed | |
| Unit commitment model | Python: HiGHS, and full enumeration of one-run and two-run schedules | confirmed | 25,303 both ways |
| Kirk formula | [Abudurexiti et al.][kir] Appendix A, eq. 67-68; [Alòs and León][upf] §6.1.1 | confirmed | The first paper prints a wrong sign; the second and a numerical integral settle it |
| "No closed form because the difference of two prices is not lognormal" | [Abudurexiti et al.][kir] p. 2 | corrected | With V = 0 an exact formula exists. The obstacle is the fixed cost V |
| Kirk (1995) and Margrabe (1978) originals | none | could not check | Not public. The lesson says so |
| MISO prices of 2026-10-30, both nodes | [MISO file][mcsv] | confirmed | |
| Part A, quiz 1 | Python | confirmed | |
| Part B table, schedules, bridge, make-whole floor, quiz 2 and 3 | Python | confirmed | |
| Part B breakeven gas increase 0.047 | Python, HiGHS | corrected | 0.047 holds only against a fixed HE16-HE21 run. The schedule really changes at 0.042, because HE16 drops out |
| Part C steps, both tables, quiz 4 and 5 | Python | confirmed | |
| Monte Carlo check 6.3738 | Python | corrected | Replaced by a numerical integral, 6.3710; Kirk gives 6.3696 |
| Part A block with volatility: intrinsic 39.36 | Python | corrected | 39.35 |
| IMM net revenue, AEP and APS | [IMM Q3 2026 Section 7][q3] Table 7-6, p. 9 | corrected | Replaced the January-June figures (which were right) with January-September: 170,882 and 253,853 dollars/MW |
| Part E battery | Python | confirmed | |
| EIA ICE file fields; "no ERCOT hub" | [EIA wholesale page][ew] | corrected | EIA lists ERCOT North from 2014; the 2026 file has no rows for it |
| "Start and no-load offers are confidential" | [ISO-NE offer report][iof] header; [PJM OA][oa] Schedule 1 §1.10.8(f), p. 304 | corrected | Published with a delay and masked names |
| EIA-860 as a source of plant heat rates | [EIA-860 instructions][f860], Disclosure of Information; [EIA-923][f923] | corrected | Tested heat rates are withheld. EIA-923 gives fuel and generation |
| Forward curves and implied volatility are commercial only | [ICE Report Center][irc]; [Nodal market data][nod] | corrected | Both exchanges list end-of-day reports |
| Contents of those end-of-day reports | none | could not check | Nodal's sit behind a CAPTCHA; ICE's were not opened |
| MISO file layout | [MISO file][mcsv] | confirmed | |

## `spark-isi-orani`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| Spark spread definition, 7,000 benchmark, 3,412, excluded costs | [EIA, 2013-02-08][tie] | confirmed | |
| Threshold with VOM, gas and carbon | [Potomac NYISO 2025][nys] Figure A-3, footnote 208, p. 211 | corrected | The lesson had only derived it. NYISO's monitor publishes it; example 9.8 reproduced |
| Emissions-adjusted implied heat rate; 7,800 and 6,451 | [ISO-NE AMR 2025][amr] Table 4-2, footnotes 129 and 131, pp. 104-106 | confirmed | |
| Emission factors 116.65 lb, 53.06 kg, 95.52 kg | [EIA][co2]; [EPA hub 2025][epa] | confirmed | |
| Coal factor 0.0956 in example 2 | [EPA hub 2025][epa] | corrected | Illustrative, as in the lab. EPA's 0.09552 is now shown beside it |
| One allowance is a short ton in RGGI, a metric ton in the West | [RGGI][rgg]; [CARB regulation][arb] p. 9; [Ecology][eco] | corrected | "Western programs" is now California and Washington, each with a source |
| Eleven benchmark heat rates and efficiencies | [EIA Table 8.2][t82]; [ISO-NE AMR][amr]; [Potomac NYISO][nys] p. 213; [16 TAC 25.509][tac] (b)(2) | confirmed | The Cornell text still ends at the 2023-12-20 amendment |
| PUCT's own copy of 25.509 | puc.texas.gov | could not check | 403. Cornell's copy is used and named |
| No US spark spread contract on ICE | [ICE product list][icl] | corrected | "Does not appear" is now a dated statement; UK and German contracts exist |
| ICE price of 64.89 | [EIA wholesale file][ew] | confirmed | Traded 2026-10-26, delivered 2026-10-27; dates now stated |
| Example 1, all steps | Python | confirmed | |
| Latest RGGI price 37.65 | [RGGI prices][rgp] | corrected | Auction 74 of 2026-12-02 cleared at 38.52; carbon for a 7.0 unit is 15.73 dollars/MWh |
| Example 2, flip points 3.76 and 8.19 | Python | confirmed | |
| EIA spot table | [EIA Daily Prices][edp], page dated 2026-12-23 | corrected | All ten rows read again and recomputed; within 0.03 of EIA. The 2026-11-01 table is no longer on the page |
| "Every ratio is far above a gas unit's heat rate" | Python on the new table | corrected | Not true on 2026-12-23: four hubs are between 7 and 11 and Houston loses money at 7.535 |
| "The table carries no delivery date" | [EIA Daily Prices][edp] | corrected | It is headed "for Delivery Today" and the page is dated |
| New England table, five years, derived emissions cost and heat rate | [ISO-NE AMR][amr] Table 4-2, p. 106; Python | confirmed | Largest residual 0.006 |
| RGGI 2025 average 22.38; gas still marginal in New England | [ISO-NE AMR][amr] p. 107 | confirmed | |
| Pass-through 9 to 10.6; FERP start | [ISO-NE AMR][amr] pp. 97, 106; Python | confirmed | Start month added: March 2025 |
| Reference year 2020 or 2021 | [ISO-NE AMR][amr] footnote 133, Figure 4-7, pp. 13, 107 | corrected | The published 54.68 only fits 2021 gas. Our inference, shown with the arithmetic |
| Quiz 1, 2, 4 | Python | confirmed | |
| Quiz 3: wrong ton gives "10 percent low" | Python | corrected | 9 percent |
| Quiz 5 and the hub warning | [EIA Daily Prices][edp]; Python | corrected | Rebuilt on the new prices: 23.09 against 10.43 |
| MISO friction example | [MISO file][mcsv]; Python | confirmed | Same calculation as in `tolling` |
| EIA ICE file fields and hubs | [EIA wholesale file][ew] | confirmed | ERCOT North is listed on the page but absent from the 2026 file |
| Plant heat rates and fuel costs | [EIA-860][f860] and [EIA-923][i923] instructions, Disclosure of Information | corrected | Tested heat rates and nonutility delivered fuel costs are withheld |

## `lng-netback`: draft to verified

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| Price = index times Henry Hub plus a fixed fee | [Cheniere Partners 10-K 2025][cqp] PDF pp. 45, 77 | confirmed | The company's own copy; sec.gov answers 403 |
| "115% is not verified, from memory" | [10-K][cqp] pp. 45, 77; [EIA 67224][e672] | corrected | Now sourced: generally 115%. The lesson says other contracts can differ |
| The fee is paid on cancellation, "from a secondary source" | [10-K][cqp] pp. 45, 77 | corrected | Now sourced |
| Henry Hub leg | [10-K][cqp] p. 3 | corrected | Contracts use the NYMEX final settlement; the example uses EIA's spot average, and now says so |
| Fixed fee of 2.50 | | could not check | Illustrative and labelled. No contract was opened |
| Netback formula | [DOE handbook 2017][dhb] PDF p. 131; [OIES NG 195][oies] PDF p. 48 | confirmed | DOE says there is no single formula, so the lesson calls this our version |
| All freight counts in the lifting decision | [OIES NG 195][oies] PDF p. 46 | corrected | Long-term charter and fixed regas can be sunk too; the lower threshold is added |
| Ship speeds, boil-off, heel, usable volume, distances | [NETL 2019][netl] Exhibits 5-9 and 5-10, PDF pp. 25-26 | confirmed | |
| Charter, canal, port time, regas, energy density | | could not check | Illustrative and labelled |
| Steps 1 to 8: voyage, yield, freight, netback, margin, indifference price | Python | confirmed | |
| Asia is only just ahead of Europe | [EIA Supplement][sup]; Python | corrected | True on first-half averages. At mid-December prices Asia leads by 1.432; added |
| Step 9, cancellation threshold | [EIA Henry Hub][hhm]; Python | corrected | Moved from August (2.78, 4.096) to October (2.99, 4.346) |
| Step 10, DOE prices by terminal | [DOE monthly, October 2026][doem] Tables 2a and 13a, PDF pp. 7, 32 | corrected | Average 9.30, was 7.63 for August. Weighted average rebuilt: 9.30, and 7.39 without Plaquemines |
| "DOE does not say why prices differ" | [DOE monthly][doem] Table 2a | corrected | DOE prints a spot share: 64% at Plaquemines, 14% overall |
| Plaquemines is commissioning | [Venture Global Q3][vgq]; [EIA capacity file][cap] | corrected | Phase 1 has been commercial since 2026-10-31; EIA's file predates that |
| The terminal's fee never moves with the netback | [Venture Global Q3][vgq] | corrected | True for contracted volume only |
| First-half TTF 14.74, JKM 15.56, exports 17.4 Bcf/d, up 23% | [EIA 68064][e680] | confirmed | |
| Hormuz: 10 Bcf/d, 20%, Henry Hub down 9%, 14.80 and 16.02 | [EIA 67604][e676] | confirmed | The 9% now carries its end date. Long quotation replaced by our words |
| Terminals were full | [EIA 67604][e676] | corrected | 94% of DOE-approved levels in March, so "almost full" |
| Contract shares for 2025; 40 mtpa = 5.2 Bcf/d | [EIA 67264][e672b] | confirmed | |
| Cheniere October 2026 contract | [Cheniere, 2026-10-22][chn] | confirmed | Quotation replaced by our words |
| About 15 Bcf/d under construction; Golden Pass 2.0 and 2.4 | [EIA capacity file][cap]; [EIA 67564][e675] | confirmed | Rows add to 14.96. The fourth-quarter file is not posted |
| DOE and FERC roles | [15 USC 717b][b717], [717a][a717]; [DOE][hgeo] | corrected | FERC's role is limited to terminals onshore or in state waters |
| Share going to non-FTA countries | [DOE monthly][doem] PDF p. 3 | corrected | 88% in October, was 86% for August |
| DOE's 2025 rescission; FERC proposal RM26-2-001 | [90 FR, 2025-04-02][fr25]; [91 FR, 2026-10-20][fr26] | confirmed | No final rule found; comments closed 2026-12-21 |
| Freeport cut and Henry Hub at 2.52 | [NGI, 2026-10-27][ngi]; [EIA daily series][hhd] | confirmed | |
| ICE contracts for TTF, JKM and Gulf Coast LNG | ICE specifications [TFU][tfu], [TTF][ttf], [JKM][jkm], [GPF][gpf] | confirmed | Source for EUR/MWh added |
| The new EIA supplement was not read | [EIA Supplement][sup], 2026-12-17 | corrected | Read: weekly TTF and JKM, ship departures; its text gives feedgas as a change only |
| "There is no public netback series" | | corrected | Now says we found no free US series. The Australian regulator's page answers 403 and is not cited |
| Quiz 1, 2, 3 | Python | confirmed | |
| Quiz 4 and 5 | [DOE monthly][doem]; [EIA 67604][e676] | corrected | Quiz 4 rebuilt on October; quiz 5 now says "almost full" |

[tie]: https://www.eia.gov/todayinenergy/detail.php?id=9911
[t82]: https://www.eia.gov/electricity/annual/html/epa_08_02.html
[m1]: https://modoenergy.com/research/en/battery-bess-offtake-tolling-agreements-route-market-contracts-ercot-explainer-part-one
[m2]: https://modoenergy.com/research/en/pricing-tolling-agreements-guide-ercot-part-two-futures-revenue-forecast-irr
[m3]: https://modoenergy.com/research/en/caiso-offtake-resource-adequacy-swaps-tolls
[nrf]: https://www.projectfinance.law/publications/battery-gold-rush
[ud]: https://www.utilitydive.com/news/nrg-nears-12-gw-hyperscaler-deal-amid-texas-data-center-pause/827212/
[erc]: https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf
[pmi]: https://www.ice.com/products/6590369
[ern]: https://www.ice.com/products/6590337
[b4]: https://cdn.misoenergy.org/BPM-004%20FTR%20and%20ARR49548.zip
[cal]: https://www.pjm.com/-/media/DotCom/markets-ops/settlements/2026-business-calendar.pdf
[co2]: https://www.eia.gov/environment/emissions/co2_vol_mass.php
[oatt]: https://www.pjm.com/pjmfiles/directory/merged-tariffs/oatt.pdf
[m28]: https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf
[mimm]: https://cdn.misoenergy.org/20260701%20Markets%20Committee%20of%20the%20BOD%20Item%2004%20State%20of%20the%20Market%20Report765607.pdf
[amr]: https://www.iso-ne.com/static-assets/documents/100035/2025-annual-markets-report.pdf
[kir]: https://arxiv.org/pdf/2109.05431
[upf]: https://econ-papers.upf.edu/papers/1347.pdf
[mcsv]: https://docs.misoenergy.org/marketreports/20261030_da_expost_lmp.csv
[q3]: https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec7.pdf
[ew]: https://www.eia.gov/electricity/wholesale/
[iof]: https://www.iso-ne.com/static-transform/csv/histRpts/da-energy-offer/hbdayaheadenergyoffer_20260831.csv
[oa]: https://www.pjm.com/directory/merged-tariffs/oa.pdf
[f860]: https://www.eia.gov/survey/form/eia_860/instructions.pdf
[f923]: https://www.eia.gov/electricity/data/eia923/
[irc]: https://www.ice.com/report-center
[nod]: https://www.nodalexchange.com/market-data/
[nys]: https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf
[epa]: https://www.epa.gov/system/files/documents/2025-01/ghg-emission-factors-hub-2025.pdf
[rgg]: https://www.rggi.org/program-overview-and-design/elements
[rgp]: https://www.rggi.org/auctions/auction-results/prices-volumes
[arb]: https://ww2.arb.ca.gov/sites/default/files/cap-and-trade/regulation/Cap-and-Invest%20Regulation%20Unofficial%20Sept%201%202026.pdf
[eco]: https://ecology.wa.gov/air-climate/climate-commitment-act/auctions-and-trading
[tac]: https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-509
[icl]: https://www.ice.com/api/productguide/info/codes/all/csv
[edp]: https://www.eia.gov/todayinenergy/prices.php
[i923]: https://www.eia.gov/survey/form/eia_923/instructions.pdf
[cqp]: https://cqpir.cheniere.com/_assets/_3ad5ef491dbe28b1be7de1623f6db899/chenierepartners/db/899/7870/annual_report/CQP+2025+Form+10K+%28AR+-+no+hyperlinks%29.pdf
[e672]: https://www.eia.gov/todayinenergy/detail.php?id=67224
[e672b]: https://www.eia.gov/todayinenergy/detail.php?id=67264
[e676]: https://www.eia.gov/todayinenergy/detail.php?id=67604
[e675]: https://www.eia.gov/todayinenergy/detail.php?id=67564
[e680]: https://www.eia.gov/todayinenergy/detail.php?id=68064
[dhb]: https://www.energy.gov/sites/prod/files/2017/09/f36/Understanding%20Natural%20Gas%20and%20Lng%20Options_general%20no%20appendix.pdf
[oies]: https://www.oxfordenergy.org/wpcms/wp-content/uploads/2024/10/NG-195-What-Drives-International-Gas-Prices-in-Competitive-Markets.pdf
[netl]: https://www.energy.gov/sites/prod/files/2019/09/f66/2019%20NETL%20LCA-GHG%20Report.pdf
[sup]: https://www.eia.gov/naturalgas/weekly/supplement/
[hhm]: https://www.eia.gov/dnav/ng/hist/rngwhhdM.htm
[hhd]: https://www.eia.gov/dnav/ng/hist/rngwhhdD.htm
[doem]: https://www.energy.gov/sites/default/files/2026-12/Natural%20Gas%20Imports%20and%20Exports%20Monthly%20October%202026.pdf
[vgq]: https://ventureglobal.com/2026/11/10/venture-global-reports-third-quarter-2026-results/
[cap]: https://www.eia.gov/naturalgas/importsexports/liquefactioncapacity/U.S.liquefactioncapacity_2026_Q3.xlsx
[chn]: https://lngir.cheniere.com/news-events/press-releases/detail/348/cheniere-signs-long-term-sale-and-purchase-agreements-to
[b717]: https://www.law.cornell.edu/uscode/text/15/717b
[a717]: https://www.law.cornell.edu/uscode/text/15/717a
[hgeo]: https://www.energy.gov/hgeo/how-obtain-authorization-import-andor-export-natural-gas-and-lng
[fr25]: https://www.federalregister.gov/documents/2025/04/02/2025-05592/rescission-of-policy-statement-on-export-commencement-deadlines-in-authorizations-to-export-natural
[fr26]: https://www.federalregister.gov/documents/2026/10/20/2026-21443/authorizations-for-certain-activities-at-liquefied-natural-gas-plants
[ngi]: https://naturalgasintel.com/news/freeport-lng-feedgas-cuts-knock-us-demand-from-recent-highs/
[tfu]: https://www.ice.com/api/productguide/spec/68361290/pdf
[ttf]: https://www.ice.com/api/productguide/spec/27996665/pdf
[jkm]: https://www.ice.com/api/productguide/spec/6753280/pdf
[gpf]: https://www.ice.com/api/productguide/spec/72270573/pdf
