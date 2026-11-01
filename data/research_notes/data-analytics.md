# Energy Data and Analytics in the US Energy Market

*Current as of 2026-11-01. That date is a Sunday and the day US clocks fell back, which matters to one finding below. Every time-sensitive figure is dated.*

*Method and limits: the session's WebSearch budget was exhausted before this topic started, so these notes rest on direct fetches of EIA pages and bulk files, Federal Register and govinfo text, NOAA notices, USAspending award records, PUDL release notes and Parquet files, gridstatus source code, vendor sites and publisher feeds and sitemaps. ferc.gov and ercot.com returned HTTP 403. caiso.com and nyiso.com did not resolve from this environment. Utility Dive and MISO began returning HTTP 429 after my sitemap and page pulls, so I stopped there. ERCOT, CAISO, NYISO and FERC facts therefore come from the Federal Register, gridstatus code, or commentary. Semantic Scholar returned 429 on every query, so academic coverage is thin and comes from Crossref and OpenAlex.*

*Tags: **[computed]** is my own arithmetic on a linked public file. **[sibling]** means the fact comes from another note in `data/research_notes` and was not re-read here. **[vendor]** means a company's claim about itself.*

## How does this actually work, step by step, including a worked numeric example where one helps?

### Takeaway
US energy analytics is a reconciliation job across four layers: market operators publish fast nodal data, EIA and FERC publish slow data that carry ownership, fuel and cost, cleaners such as PUDL, gridstatus and the vendors join them, and models fill in what nobody observes. No source is complete, so the practical skill is knowing each dataset's boundary, lag and definition well enough to make two of them agree.

### Cited Findings

#### Which dataset answers which question (status as of 2026-11-01)

| Source | Who reports | Grain | Latest status | What only it gives you |
|---|---|---|---|---|
| EIA-860 | Census of units of 1 MW or more | Generator, annual | Final 2025 data out Sept. 10, 2026; 2026 early release due June 2027 | Capacity, status, technology, boilers, cooling, environmental equipment, planned units — [EIA-860](https://www.eia.gov/electricity/data/eia860/); [FR, Mar. 23, 2026](https://www.federalregister.gov/documents/2026/03/23/2026-05643/agency-information-collection-extension); [FR, Jul. 21, 2026](https://www.federalregister.gov/documents/2026/07/21/2026-14660/agency-information-collection-extension) |
| EIA-860M | About 508 respondents (2025 estimate) | Generator, monthly | Released Oct. 23, 2026; next Nov. 24 | Status of units due within 12 months — [EIA-860M](https://www.eia.gov/electricity/data/eia860m/); [FR, Aug. 28, 2025](https://www.federalregister.gov/documents/2025/08/28/2025-16450/agency-information-collection-proposed-extension) |
| EIA-861, 861S, 861M | About 1,735, 1,692 and 650 respondents | Utility, annual; sample monthly | Final 2025 out Oct. 7, 2026; next early release Aug. 2027 | Retail sales, revenue, demand response, efficiency — [EIA-861](https://www.eia.gov/electricity/data/eia861/); [FR, Aug. 28, 2025](https://www.federalregister.gov/documents/2025/08/28/2025-16450/agency-information-collection-proposed-extension) |
| EIA-923 | About 3,034 plants monthly, plus 9,528 annually | Plant, prime mover, fuel | Aug. 2026 data out Oct. 23; next end-Nov.; final 2025 out Sept. 14, 2026 | Generation, fuel burn, stocks, fuel cost and quality — [EIA-923](https://www.eia.gov/electricity/data/eia923/); [FR, Mar. 23, 2026](https://www.federalregister.gov/documents/2026/03/23/2026-05643/agency-information-collection-extension) |
| EIA-930 | 63 balancing authorities (BAs) | BA, hourly | Same-day files within 60 minutes of hour end; daily files by 7:00 a.m. ET | Demand, day-ahead forecast, net generation by fuel, interchange — [FR, Mar. 23, 2026](https://www.federalregister.gov/documents/2026/03/23/2026-05643/agency-information-collection-extension); [instructions](https://www.eia.gov/survey/form/eia_930/instructions.pdf) |
| FERC Form 1 | Major utilities and licensees; municipals and federal agencies are excluded | Utility, annual | Due each April 18; XBRL from 2021, DBF for 1994-2020 | Rate base, O&M, plant cost detail — [18 CFR 141.1](https://www.govinfo.gov/content/pkg/CFR-2025-title18-vol1/xml/CFR-2025-title18-vol1-sec141-1.xml); [PUDL](https://catalystcoop-pudl.readthedocs.io/en/latest/data_sources/ferc1.html) |
| FERC Form 714 | BAs and planning areas | Hourly demand, annual forecast | Due each June 1 | Hourly utility and BA demand, planning-area forecasts — [18 CFR 141.51](https://www.govinfo.gov/content/pkg/CFR-2025-title18-vol1/xml/CFR-2025-title18-vol1-sec141-51.xml); [PUDL](https://catalystcoop-pudl.readthedocs.io/en/latest/data_sources/ferc714.html) |
| FERC EQR | 3,672 filers at Q2 2025 | Contract and transaction | Quarterly; Q3 filings fall due Oct. 31 under the current rule | Wholesale contract terms and prices, including deals outside RTOs — [Order 917](https://www.federalregister.gov/documents/2026/03/24/2026-05709/order-no-917-filing-process-and-data-collection-for-the-electric-quarterly-report); [Catalyst](https://catalyst.coop/2025/11/17/capturing-the-elusive-ferc-eqr/) |
| ISO/RTO portals | Market operators | Node, 5-minute | Minutes for prices; offers lag 60 days to four months | LMPs, constraints, ancillary services, load forecasts, outages; see table below |
| EPA CEMS | Emitting units | Unit, hourly | PUDL held data through June 2026 at its Sept. release | Gross load and heat input, used to infer minimum load, ramps, up and down times and heat rates — [PUDL release notes](https://catalystcoop-pudl.readthedocs.io/en/latest/release_notes.html) |
| ICE data via EIA | ICE trades | Seven electricity hubs, daily | Republished with permission, biweekly; last posted Oct. 29, 2026 | Volume, high, low, weighted-average price — [EIA wholesale](https://www.eia.gov/electricity/wholesale/); [EIA What's New](https://www.eia.gov/about/new/) |

#### EIA mechanics
- The API is free with a registered key, covers more than 2 million series, returns at most 5,000 rows per JSON call and temporarily suspends keys that exceed its throttles. The latest patch note is v2.1.12, March 2026 — [EIA API docs](https://www.eia.gov/opendata/documentation.php)
- EIA-930 values are hourly integrated MW, stamped by hour ending and reported in UTC — [EIA-930 instructions](https://www.eia.gov/survey/form/eia_930/instructions.pdf)
- Electricity known to be used to charge storage is excluded from demand and reported as negative net generation — [EIA-930 instructions](https://www.eia.gov/survey/form/eia_930/instructions.pdf)
- EIA publishes raw data as BAs supply it, including outliers and gaps. The bulk file carries raw, imputed and adjusted columns side by side for demand, net generation, interchange and each fuel — [PUDL EIA-930 page](https://catalystcoop-pudl.readthedocs.io/en/latest/data_sources/eia930.html); [EIA-930 Jul-Dec 2026 file](https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_2026_Jul_Dec.csv)
- From 2024Q3 EIA split wind and solar with and without storage, split pumped from conventional hydro, and added battery and geothermal categories. The older combined columns left the raw release in Q1 2025 — [PUDL release notes](https://catalystcoop-pudl.readthedocs.io/en/latest/release_notes.html); [PUDL EIA-930 page](https://catalystcoop-pudl.readthedocs.io/en/latest/data_sources/eia930.html)

#### FERC mechanics
- The EQR exists to satisfy Federal Power Act section 205(c): jurisdictional rates must be on file in a convenient form. There are more than a million transactions a day and more than 4 billion recorded since 2013, about 100 GB even compressed — [Catalyst, Nov. 17, 2025](https://catalyst.coop/2025/11/17/capturing-the-elusive-ferc-eqr/)
- It has identity, contract (30 attributes) and transaction (26 fields) tables, plus index publications, at timescales from 5 minutes to multi-year PPAs — [Catalyst, Feb. 23, 2026](https://catalyst.coop/2026/02/23/ferc-eqr-in-pudl/)
- Sellers file, not buyers. Alaska, Hawaii and sales within ERCOT are exempt. Non-public utilities file only above a de minimis threshold, and co-ops at 4,000,000 MWh or more of annual wholesale sales — [PUDL EQR page](https://catalystcoop-pudl.readthedocs.io/en/latest/data_sources/ferceqr.html)
- It is especially valuable for the Southeast and Intermountain West, where no RTO publishes market data — [Catalyst, Nov. 17, 2025](https://catalyst.coop/2025/11/17/capturing-the-elusive-ferc-eqr/)
- Day-ahead sales are reported at the day-ahead price, with real-time price and quantity adjustments reported whether positive or negative. FERC rejected removing zero-priced, negative-priced and negative-quantity rows, and kept settlement-interval granularity — [Order 917, ¶¶92, 96-97](https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm)
- Form 1 holds about 13.2 million records in 116 raw tables, of which PUDL has cleaned about 4.7 million in 23 tables — [PUDL FERC 1 page](https://catalystcoop-pudl.readthedocs.io/en/latest/data_sources/ferc1.html)

#### ISO and RTO portals: access rules

Evidence here is mostly how the maintained `gridstatus` library talks to each operator, because several operator sites were unreachable.

| Operator | Access | Constraint worth knowing |
|---|---|---|
| PJM | Data Miner feeds and API with a PJM account | Non-members 6 connections a minute, members 600. Data is for internal use and redistribution is prohibited without active membership — [PJM Data Miner](https://www.pjm.com/markets-and-operations/etools/data-miner-2). gridstatus treats data older than about 186 days as archived, and day-ahead inc and dec bids carry a 4-month delay — [gridstatus pjm.py](https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/pjm.py) |
| ERCOT | Public API with username, password and subscription key; tokens last 3,600 seconds | 60-day DAM and SCED disclosures (NP3-966-ER, NP3-965-ER) and 2-day aggregates published around 3-4 a.m. Central (NP3-910-ER and others) — [gridstatus ercot_api.py](https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/ercot_api/ercot_api.py); [gridstatus ercot.py](https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/ercot.py) |
| MISO | Market Reports pages; Data Exchange API, with keys by product (pricing; load, generation and interchange) | The move to Data Exchange-only reports is under review, with a new timeline pending as of my fetch on Nov. 1, 2026 — [MISO Market Reports](https://www.misoenergy.org/markets-and-operations/real-time--market-data/market-reports/); [gridstatus miso_api.py](https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/miso_api.py) |
| CAISO | OASIS | About one request per 5 seconds; legacy and current curtailment sources split at May 31, 2025 — [gridstatus caiso.py](https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/caiso/caiso.py) |
| SPP | Marketplace portal and file browser | Some BA fuel mix data only for the last 365 days — [gridstatus spp.py](https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/spp.py) |
| NYISO | Public CSV files | Last 7 days are direct CSVs, older data sits in archives — [gridstatus nyiso.py](https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/nyiso.py) |
| ISO-NE | ISO Express; web services with username and password | Documented API v1.1 — [ISO-NE API docs](https://webservices.iso-ne.com/docs/v1.1/); [gridstatus isone_api.py](https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/isone_api/isone_api.py) |

#### Cleaning layer
- `gridstatus` is a BSD-3 Python library that fetches directly from ISOs, RTOs and EIA; v0.37.0 shipped Oct. 23, 2026 — [PyPI](https://pypi.org/project/gridstatus/); [GitHub](https://github.com/gridstatus/gridstatus)
- Its hosted sibling sells what the library lacks: consistent column names, timestamps and DST handling, a maintained archive and server-side filtering, on free and paid plans — [gridstatus README](https://raw.githubusercontent.com/gridstatus/gridstatus/main/README.md)
- PUDL (Catalyst Cooperative) is an open ETL that cleans, links and standardizes EIA, FERC, EPA and other data, and publishes Parquet to public cloud storage — [Catalyst](https://catalyst.coop/pudl/)
- Catalyst's EQR release covers 2013 onward as Parquet partitioned by quarter, refreshed by the 15th of Feb., May, Aug. and Nov. Processing is deliberately light, and old versions are overwritten — [Catalyst, Feb. 23, 2026](https://catalyst.coop/2026/02/23/ferc-eqr-in-pudl/); [Catalyst, Nov. 17, 2025](https://catalyst.coop/2025/11/17/capturing-the-elusive-ferc-eqr/)
- The Open Energy Data Initiative (OEDI) gives free access to data from DOE-funded work, showing 2,883 datasets, 5 PB, 313 providers and 152.3 million downloads on Nov. 1, 2026 — [OEDI](https://data.openei.org/); [OEDI about](https://data.openei.org/about)
- "Open Energy Data for All" is a different thing: Catalyst's Sloan-funded training series for early-career researchers — [Catalyst, Feb. 19, 2026](https://catalyst.coop/2026/02/19/open-energy-data-for-all-summer-data-lab-2026/)

#### Weather layer
- NOAA's Rapid Refresh Forecast System (RRFS) is an hourly 3 km North America model running to 84 hours at 00, 06, 12 and 18 UTC and to 18 hours otherwise, with an ensemble (REFS) to 60 hours — [NWS SCN 26-48, Oct. 15, 2026](https://www.weather.gov/media/notification/pdf_2026/scn26-048_Updated_RRFS_and_REFS_Implementation.aaf.pdf)
- Its go-live is set for Nov. 3, 2026, when NAM, SREF, HREF, HiresW and NAM MOS end at 12:00 UTC, slipping to the next clear weekday if weather intervenes — [NWS SCN 26-47, Oct. 2, 2026](https://www.weather.gov/media/notification/pdf_2026/scn26-47_Updated_Retirement_of_NAM_SREF_HREF_HiresW_NAM_MOS_aac.pdf)
- HRRR survives that change: it supplies two REFS members for CONUS and Alaska — [NWS SCN 26-48](https://www.weather.gov/media/notification/pdf_2026/scn26-048_Updated_RRFS_and_REFS_Implementation.aaf.pdf)
- NOAA made AI models operational on Dec. 17, 2025: AIGFS and 31-member AIGEFS, both based on Google DeepMind's GraphCast, and a 62-member hybrid HGEFS that adds the physics-based GEFS — [NWS SCN 25-89](https://www.weather.gov/media/notification/pdf_2025/scn25-89_AIGFS_AIGEFS_and_HGEFS.pdf)
- ECMWF publishes a subset of IFS and AIFS forecasts free under CC-BY-4.0, with commercial use allowed. Since Oct. 20, 2026 IFS streams also come at 0.1°, about two hours after the 0.25° data — [ECMWF open data](https://www.ecmwf.int/en/forecasts/datasets/open-data)
- The VCE RARE dataset turns NOAA's HRRR into hourly county-level wind and solar profiles under CC-BY-4.0 — [Catalyst, Oct. 22, 2024](https://catalyst.coop/2024/10/22/vce-rare-pudl/)

#### Model layer

Two model families answer different questions. Production cost models (PCMs) take the fleet and grid as given and simulate hourly dispatch and prices. Capacity expansion models (CEMs) choose what to build.

| Tool | Type | Owner and licence | Verified use |
|---|---|---|---|
| PROMOD | Nodal and zonal PCM, now cloud-hosted | Hitachi Energy, commercial | FERC bought PROMOD IV licences; Hitachi says ISOs and RTOs have used the engine for 50+ years [vendor] — [USAspending](https://www.usaspending.gov/award/CONT_AWD_89603018P0085_8960_-NONE-_-NONE-/); [Hitachi](https://www.hitachienergy.com/products-and-solutions/energy-portfolio-management/market-analysis/promod) |
| PLEXOS | Zonal and nodal simulation, intra-hour to long-term | Energy Exemplar (Blackstone, Vista), commercial | DOE's July 2025 reliability study used a zonal, deterministic hourly PLEXOS model of 23 subregions — [DOE report](https://www.energy.gov/sites/default/files/2025-07/DOE%20Final%20EO%20Report%20(FINAL%20JULY%207).pdf); [Energy Exemplar](https://www.energyexemplar.com/plexos) |
| AURORA | Market forecasting | Energy Exemplar, via EPIS, commercial | Offered on PLEXOS Cloud since Dec. 2024 — [Energy Exemplar](https://www.energyexemplar.com/product-news/introducing-the-next-generation-of-aurora-on-plexos-cloud); [history](https://www.energyexemplar.com/about-us) |
| EnCompass, Enelytix | Forecasting and resource planning; cloud nodal forecasts | Yes Energy, commercial | Bought Dec. 4, 2023 and Apr. 2, 2026 — [Yes Energy](https://www.yesenergy.com/news/yes-energy-acquires-anchor-power-solutions); [Yes Energy](https://www.yesenergy.com/news/yes-energy-acquires-enelytix) |
| Ascend OCFF, PowerSimm | Weather-driven price forecasting | Ascend Analytics, commercial | Marketed explicitly against legacy PCMs [vendor] — [Ascend](https://www.ascendanalytics.com/blog/assessing-energy-resource-value-opportunity-cost-forecasting-framework-outperforms-traditional-cost-models) |
| GenX | CEM, linear or mixed-integer, Julia and JuMP | Open source; Princeton ZERO Lab, MIT, NYU, Binghamton | 368 GitHub stars on Nov. 1, 2026 — [GenX docs](https://genxproject.github.io/GenX.jl/stable/); [GitHub](https://github.com/GenXProject/GenX.jl) |
| PyPSA, PyPSA-USA | CEM, PCM and power flow on the US bulk system | Open source (MIT for PyPSA-USA); Stanford, SFU, with Open Energy Transition on the wider ecosystem | Needs an EIA API key; 150 stars for PyPSA-USA, 2.2k for PyPSA on Nov. 1, 2026 — [PyPSA-USA](https://github.com/PyPSA/pypsa-usa); [PyPSA](https://github.com/PyPSA/PyPSA); [OET](https://openenergytransition.org/) |
| ReEDS | CEM through 2050 or later | National Laboratory of the Rockies, open source | Standard Scenarios and Cambium — [NLR](https://www.nlr.gov/analysis/reeds/); [Cambium](https://www.nlr.gov/analysis/cambium) |
| NEMS | Integrated economy-energy model | EIA, open source | Foundation of AEO2026 — [AEO2026 foreword](https://www.eia.gov/outlooks/aeo/narrative/index.php) |

- PJM's planning manual uses 8,760-hour production cost simulations in market-efficiency analysis and cost allocation, without naming the tool in the pages I read — [PJM Manual 14B, Rev. 59, effective Apr. 22, 2026](https://www.pjm.com/-/media/DotCom/documents/manuals/m14b.pdf)

#### Worked example A: one peak hour in EIA-930 [computed]

Source: [EIA-930 Jul-Dec 2026 balance file](https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_2026_Jul_Dec.csv), row ERCO, hour ending 6 p.m. Central, July 22, 2026.

| Item | MW | Share of net generation |
|---|---|---|
| Demand | 91,075 | |
| Day-ahead demand forecast | 88,725 | Miss of 2,350 MW, 2.6% of actual |
| Net generation | 90,714 | 100% |
| Total interchange | -360 | Net import |
| Natural gas | 43,172 | 47.6% |
| Solar | 28,708 | 31.6% |
| Coal | 9,444 | 10.4% |
| Nuclear | 4,957 | 5.5% |
| Wind | 4,654 | 5.1% |
| Hydro plus other | 266 | 0.3% |
| Battery | -487 | -0.5% (charging) |

1. **Balance check:** demand should equal net generation minus interchange. 90,714 - (-360) = 91,074, within 1 MW of 91,075.
2. **Fuel check:** the fuel rows sum to 90,714, matching net generation.
3. **Outside check:** EIA's published peak is 91.1 GW — [EIA, Oct. 15, 2026](https://www.eia.gov/todayinenergy/detail.php?id=68305). Grid Status reports 91,308 MW — [Grid Status, Aug. 3, 2026](https://blog.gridstatus.io/ercot-record-july-2026/). I read the 233 MW gap as finer-interval data against an hourly integrated value, though the post does not state its interval.
4. **The insight:** batteries were charging in the peak-demand hour. Net load (demand minus wind and solar) was 57,713 MW then and 75,208 MW three hours later, in hour ending 9 p.m., when batteries discharged 11,316 MW. Grid Status reports 75,733 MW around 8 p.m. — [Grid Status](https://blog.gridstatus.io/ercot-record-july-2026/)

#### Worked example B: from forms to a spark spread [computed]

Inputs are PUDL's joined EIA-860 and EIA-923 data for 2025 — [out_eia__yearly_generators.parquet, stable release](https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/stable/out_eia__yearly_generators.parquet). 2025 price averages are [sibling] from the [ERCOT IMM report](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf) and [PJM IMM report](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-vol1.pdf).

| Step | Forney (ERCOT, plant 55480) | Hummel (PJM, plant 60368) |
|---|---|---|
| Nameplate / net summer MW | 1,894.2 / 1,770.0 | 1,194.4 / 1,085.7 |
| 2025 net generation, MWh | 9,979,672 | 8,228,527 |
| Heat rate, MMBtu/MWh | 72,987,613 / 9,979,672 = 7.31 | 6.82 |
| Capacity factor on nameplate / net summer | 60.1% / 64.4% | 78.6% / 86.5% |
| Fuel price, $/MMBtu | 3.106 | 3.324 |
| Fuel cost, $/MWh | 7.31 × 3.106 = 22.72 | 6.82 × 3.324 = 22.67 |
| Market average power price, $/MWh | 36.94 systemwide | 50.70 day-ahead, load-weighted |
| Implied market heat rate | 36.94 / 3.106 = 11.9 | 50.70 / 3.324 = 15.3 |
| Crude spread, $/MWh | 14.22 | 28.03 |
| Crude margin | $141.9M, about $75/kW-yr | $230.6M, about $193/kW-yr |

- The two plants have nearly identical fuel cost per MWh, yet the PJM unit ran far harder [computed]. My reading is that power price, not plant efficiency, explains most of that gap, but plant-specific outages and basis were not checked.
- The spread is crude [computed]: market average rather than generation-weighted node price, with no variable O&M, starts, basis or capacity revenue.
- The fuel price is not the plant's own. PUDL labels it "mixed" because costs at non-utility plants are protected and gaps are filled from EIA state-level averages — [PUDL EIA-923 page](https://catalystcoop-pudl.readthedocs.io/en/latest/data_sources/eia923.html); [PUDL column metadata](https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/stable/out_eia__yearly_generators.parquet)
- The join to nodes runs through `rto_iso_lmp_node_id` from EIA-860, such as `frnypp_1_ccu` for Forney and `sunbury 500kv` for Hummel. It was populated on 17.9% of 2025 generator rows — [same file](https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/stable/out_eia__yearly_generators.parquet)

#### Worked example C: why constraint data is the edge in nodal analysis (toy PCM)

Plant A at node 1 costs $22.72/MWh, plant B at node 2 costs $40/MWh, load of 900 MW sits at node 2, and a 600 MW line joins them. This is illustrative, not market data.

| Line limit | A / B dispatch | LMP node 1 / node 2 | Congestion rent per hour |
|---|---|---|---|
| 600 MW | 600 / 300 | $22.72 / $40.00 | 600 × $17.28 = $10,368 |
| 700 MW | 700 / 200 | $22.72 / $40.00 | 700 × $17.28 = $12,096 |
| 900 MW | 900 / 0 | $22.72 / $22.72 | $0 |

A 100 MW rating error leaves prices unchanged but moves rent 17%. Removing the constraint moves node 2 by $17.28. Model errors on line ratings and outages therefore show up as sudden price jumps at specific nodes rather than as small smooth errors.

#### Worked example D: one quarter under Order 917, once the new system is live

- For Q1 sales, the RTO issues its initial report by June 30, the seller files by July 31, the RTO revises by Sept. 30, and any refiling is due Oct. 31 — [Order 917, ¶¶65, 88-90](https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm)
- Today Q1 is due April 30 — [Order 917, ¶58](https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm). The deadline for a complete first filing therefore moves three months later, and a near-final view arrives about seven months after quarter end [computed]. Sellers may also file on a rolling basis inside the window, so some data can appear earlier — [Order 917, ¶67](https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm)
- Accepted filings become public, but FERC says a quarter should not be considered final until the window closes — [Order 917, ¶69](https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm)

### Inferences
- A practical workflow runs in seven steps: fix the geographic and time boundary; pull prices and load from the operator or a vendor; attach plants through EIA-860 node IDs; attach cost from EIA-923, CEMS and Form 1; attach weather; run or buy a model; then backtest against ISO results and EQR prices.
- The data's value rises as it gets slower. Five-minute prices are public to everyone, while what explains them (offers, unit status, ownership, cost) arrives 2 days to 18 months later. Trading edge sits in estimating that hidden layer ahead of its release.
- The EIA-930 convention treats charging as negative generation, which is where ERCOT's real-time load reporting landed after RTC+B (see the newcomer section). The national and ERCOT definitions now align, but a pre-Dec. 2025 ERCOT load series does not.

### Gaps
- ERCOT's own MIS documentation, CAISO OASIS documentation and NYISO documentation were unreachable, so the portal table relies on gridstatus code comments. Those comments can lag operator changes.
- I could not confirm which production cost tool each RTO uses today. PJM's manual names the method, not the software, and Hitachi's claim is generic.
- EIA's Grid Monitor "About" page rendered no usable text, so EIA's imputation method is described only through PUDL and my own file checks.
- No generation-weighted nodal price was computed for Forney or Hummel, because ercot.com was blocked and PJM's API needs a key I did not register.

## Who are the players, what are their incentives, and who pays whom?

### Takeaway
Public collectors are funded by taxpayers, ratepayers and unpaid respondents, then private equity-backed vendors repackage the output and sell it back, including to the regulators themselves. Federal procurement records reveal rare hard prices: a regulator-grade power data subscription runs about $0.3-0.6 million a year, a modeling seat about $40-60 thousand, and a seat from a newer entrant about $6 thousand.

### Cited Findings

#### Who pays for collection
- EIA's electric surveys are a hidden industry subsidy: about 29,989 respondents, 101,177 responses and 251,092 burden hours, valued at $23.85 million a year at $94.99 an hour (Aug. 2025 estimate) — [FR, Aug. 28, 2025](https://www.federalregister.gov/documents/2025/08/28/2025-16450/agency-information-collection-proposed-extension)
- The EQR costs filers more: 3,672 filers, 293,760 hours and $30.26 million a year at $103 an hour after Order 917, up $2.87 million — [Order 917 burden table](https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm)
- CAISO told FERC its roughly $25,000 five-year estimate for RTO report building was "likely off by an order of magnitude", and FERC revised its burden estimates upward in response to CAISO and ECC comments — [Order 917, ¶356](https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm)
- By law EIA's data, analysis and forecasts are independent of approval by any other federal officer — [EIA press release, Mar. 25, 2026](https://www.eia.gov/pressroom/releases/press585.php)
- EIA republishes ICE hub prices only "with permission", which shows a statistical agency depending on a private exchange for wholesale price data — [EIA wholesale](https://www.eia.gov/electricity/wholesale/)

#### What government buyers actually pay (USAspending records read Nov. 1, 2026)

| Buyer | Seller | Product | Period | Obligated | Per year [computed] |
|---|---|---|---|---|---|
| FERC | Yes Energy | Data subscription | Jun. 2018-Jun. 2023 | [$1,326,470](https://www.usaspending.gov/award/CONT_AWD_89603018P0060_8960_-NONE-_-NONE-/) | about $265K |
| FERC | Yes Energy | Data solution and support | Jun. 2023-Jun. 2027 | [$2,364,147](https://www.usaspending.gov/award/CONT_AWD_89603023P0018_8960_-NONE-_-NONE-/); $3,326,090 with options to Jun. 2028 | about $591K |
| FERC | Yes Energy | Infrastructure Insights | May 2025-May 2027 | [$95,295](https://www.usaspending.gov/award/CONT_AWD_89603025P0011_8960_-NONE-_-NONE-/) | about $48K |
| FERC | Genscape (Wood Mackenzie) | North America maintenance renewal | Oct. 2022-Sep. 2027 | [$2,620,621](https://www.usaspending.gov/award/CONT_AWD_89603022P0034_8960_-NONE-_-NONE-/) | about $524K |
| FERC | Hitachi Energy | Velocity subscription | Apr. 2021-Mar. 2026 | [$1,347,031](https://www.usaspending.gov/award/CONT_AWD_89603021P0016_8960_-NONE-_-NONE-/) | about $269K |
| FERC | Hitachi Energy | PROMOD IV licences | Sep. 2018-Sep. 2023 | [$477,822](https://www.usaspending.gov/award/CONT_AWD_89603018P0085_8960_-NONE-_-NONE-/) | about $96K |
| DOE, EIA funds | Enverus | Data subscription renewal | Dec. 2025-Dec. 2026 | [$708,000](https://www.usaspending.gov/award/CONT_AWD_89303026PEI000119_8900_-NONE-_-NONE-/) | about $708K |
| DOE, EIA funds | Energy Exemplar | PLEXOS, 3 licences, training, databases | Sep. 2023-Aug. 2025 | [$185,644](https://www.usaspending.gov/award/CONT_AWD_89303023PFE000105_8900_-NONE-_-NONE-/); $608,560 with options | Up to about $62K a seat |
| DOE | Energy Exemplar | PLEXOS, 3 licences, training, databases | May 2020-May 2021 | [$154,000](https://www.usaspending.gov/award/CONT_AWD_89303020PFE000047_8900_-NONE-_-NONE-/) | about $51K a seat |
| DOE, NETL | Energy Exemplar | 5 single-user annual licences | Oct. 2020-Sep. 2021 | [$213,000](https://www.usaspending.gov/award/CONT_AWD_89243320PFE000365_8900_-NONE-_-NONE-/) | $42.6K a seat |
| DOE, Office of Electricity | Grid Status | 10 licences, market data and services | Dec. 2025-Jun. 2029 | [$60,000](https://www.usaspending.gov/award/CONT_AWD_89303026POE000009_8900_-NONE-_-NONE-/); $217,281 with options | about $6.2K a seat with options |

- DOE's three-licence PLEXOS awards rose exactly 5% a year: $154,000, [$161,700](https://www.usaspending.gov/award/CONT_AWD_89303021PFE000064_8900_-NONE-_-NONE-/), [$169,785](https://www.usaspending.gov/award/CONT_AWD_89303022PFE000081_8900_-NONE-_-NONE-/) [computed]
- FERC's annual Yes Energy spend more than doubled between contracts, from about $265K to about $591K [computed]

#### The commercial map

| Company | Owner, latest confirmed | Core business | Key deals |
|---|---|---|---|
| Yes Energy | Accel-KKR investment, [Apr. 28, 2022](https://www.yesenergy.com/news/yes-energy-announces-significant-investment-from-accel-kkr) | PowerSignals, DataSignals, Live Power, EnCompass, bid-to-bill, RTO Insider | [C Three Group, Oct. 3, 2023](https://www.yesenergy.com/news/yes-energy-acquires-the-c-three-group); [Anchor Power/EnCompass, Dec. 4, 2023](https://www.yesenergy.com/news/yes-energy-acquires-anchor-power-solutions); [TESLA Inc., Jan. 4, 2024](https://www.yesenergy.com/news/yes-energy-acquires-tesla-inc); [Power Settlements, Apr. 23, 2024](https://www.yesenergy.com/news/yes-energy-acquires-power-settlements); [RTO Insider, Mar. 10, 2025](https://www.yesenergy.com/news/yes-energy-acquires-rto-insider); [Enelytix, Apr. 2, 2026](https://www.yesenergy.com/news/yes-energy-acquires-enelytix) |
| Enverus | [Blackstone agreement, Aug. 6, 2025](https://www.enverus.com/newsroom/blackstone-announces-agreement-to-acquire-enverus/), from Hellman & Friedman and Genstar; closing not confirmed | 8,000 customers in 50 countries [vendor], oil and gas plus power | [Marginal Unit, Jun. 29, 2021](https://www.enverus.com/newsroom/enverus-acquires-marginal-unit-to-address-power-congestion-predictability-and-price-impact/); [Pearl Street, Mar. 13, 2025](https://www.enverus.com/newsroom/undo-the-queue-enverus-acquires-pearl-street-technologies-to-solve-for-a-more-reliable-resilient-grid/); [SBS agreement, Mar. 4, 2026](https://www.enverus.com/newsroom/enverus-to-acquire-sbs-to-power-ai-driven-utility-planning-and-engineering/) |
| Energy Exemplar | [Blackstone and Vista, completed May 9, 2024](https://www.energyexemplar.com/blog/blackstone-and-vista-complete-energy-exemplar-acquisition) | PLEXOS, AURORA | Earlier Riverside ownership and EPIS purchase ([history](https://www.energyexemplar.com/about-us)); [E3 channel deal, Apr. 9, 2024](https://www.energyexemplar.com/blog/news/e3-channel-partnership) |
| Hitachi Energy | Corporate | [PROMOD](https://www.hitachienergy.com/products-and-solutions/energy-portfolio-management/market-analysis/promod), Velocity Suite, [Nostradamus AI forecasting](https://www.latitudemedia.com/news/how-hitachi-energys-ai-backed-energy-forecasting-tool-keeps-up-with-the-market/) | Not researched |
| Ascend Analytics | Not confirmed | Price forecasts, valuation, SmartBidder | SmartBidder optimizes 5.2 GW of operating batteries, about 4 GW in ERCOT, 1 GW in CAISO and 200 MW in PJM, [Sept. 1, 2026](https://www.ascendanalytics.com/blog/ascend-analytics-surpasses-5-gw-of-battery-storage-assets-managed-with-smartbidder) [vendor] |
| Modo Energy | Not confirmed | Battery benchmarks, forecasts, Ko AI analyst | [FCA-authorised UK benchmark administrator](https://modoenergy.com/product/benchmarks); [index licensing](https://modoenergy.com/product/index-licensing) |
| Aurora Energy Research | Not confirmed | [Subscription analytics and advisory](https://auroraer.com/) | Sept. 30, 2026 Texas Competitive Transmission Study, listed on its home page as prepared for "Texans For Affordability Transmission" |
| Grid Status | Not confirmed | Hosted data, apps, analyst notes, open-source library | [Docs](https://docs.gridstatus.io/) |
| Catalyst Cooperative | Worker cooperative | PUDL | [Sustainers RMI and GridLab](https://catalyst.coop/2026/02/20/2025-pudl-annual-report/); [Sloan](https://catalyst.coop/2026/02/19/open-energy-data-for-all-summer-data-lab-2026/) and [NSF POSE](https://catalyst.coop/2024/10/01/insights-from-60-energy-data-user-interviews/) grants |

#### Incentives
- Vendors sell against free data. Yes Energy writes that "raw ISO information has limits" and that free tools "aren't built to support the depth of analysis" that market participation needs — [Yes Energy, Apr. 9, 2026](https://www.yesenergy.com/blog/yes-energy-data-vs.-traditional-nodal-power-market-data)
- Open projects define themselves against vendors. Catalyst says commercial services resell this data at prices too high for many smaller stakeholders — [Catalyst](https://catalyst.coop/pudl/)
- PUDL's reach in 2025: 24,000 unique IPs on cloud buckets, 577 Data Viewer users, 70+ schools and 8 TB distributed, on the first year of a sustainer program — [Catalyst, Feb. 20, 2026](https://catalyst.coop/2026/02/20/2025-pudl-annual-report/)
- GridLab, a PUDL sustainer, directly funded the EQR work — [Catalyst, Nov. 17, 2025](https://catalyst.coop/2025/11/17/capturing-the-elusive-ferc-eqr/)
- Yes Energy says RTO Insider will stay separately sold and keep "unbiased coverage" under its ownership — [Yes Energy, Mar. 10, 2025](https://www.yesenergy.com/news/yes-energy-acquires-rto-insider)
- Yes Energy now calls itself one of the most vertically integrated data, modeling and forecasting platforms in power markets [vendor] — [Yes Energy, Apr. 2, 2026](https://www.yesenergy.com/news/yes-energy-acquires-enelytix)
- Modo's index licensing page pitches realised revenue against "theoretical arbitrage" spread proxies, which also markets its own product — [Modo](https://modoenergy.com/product/index-licensing)
- PJM's rule that Data Miner data may not be redistributed without active membership gives RTO membership a data-reselling role — [PJM Data Miner](https://www.pjm.com/markets-and-operations/etools/data-miner-2)

### Inferences
- The stack is consolidating from data into workflow. Yes Energy now spans news, data, forecasts, models and settlements, while Enverus reaches into interconnection studies and utility design. The buyer's risk is single-vendor dependence, and the seller's aim is to make switching costly.
- If the Enverus deal closed, Blackstone funds hold stakes in both a leading simulation engine (with Vista) and a large energy data platform. I found no evidence the two are linked operationally.
- Oversight depends on the overseen market's vendors. FERC's budget for these subscriptions is small, but its view of the market is partly a vendor product. That is a practical constraint, not evidence of capture.
- Grid Status's federal seat price, roughly a tenth of a PLEXOS seat, is not a like-for-like comparison, because one is data and the other a modeling engine. It still shows that a low-priced entrant has reached a federal buyer.
- RTO costs for Order 917 reports should end up in RTO administrative charges and so with members and load, though I saw no source that says so.

### Gaps
- No published list prices for Yes Energy, Enverus, Modo, Ascend, Aurora or PLEXOS. Modo's pricing page lists tiers and "custom contract and pricing terms" without figures. USAspending values may bundle support, and modifications can change totals.
- I could not confirm whether Blackstone's Enverus purchase closed, or its price. The Mar. 2026 SBS release does not mention Blackstone.
- Ownership and funding for Ascend, Modo, Aurora and Grid Status were not confirmed. Ascend's "strategic growth investment" post returned 404.
- EIA, FERC and NOAA data budgets were not confirmed from a primary source.
- Commercial buyers' spending is invisible; USAspending shows government buyers only, and only prime awards under the names I queried.

## What changed between 2024 and November 2026? Report the latest figures, rulings, auction results, prices and policy status with exact dates.

### Takeaway
Three things changed the plumbing. EIA was cut and then re-aimed at demand and reliability, FERC moved the EQR toward machine-readable filing with RTOs producing the inputs, and market redesigns (RTC+B, SPP's western expansion, EDAM) broke many data series. Separately, open tools caught up: EQR is now free in Parquet, and NOAA and ECMWF both run AI models and publish them openly.

### Cited Findings

#### Current status at Nov. 1, 2026
- **EIA releases:** AEO2026 published Apr. 8, 2026; STEO Oct. 6, next Nov. 10; Electric Power Monthly Oct. 23 with August data, next Nov. 24 — [AEO](https://www.eia.gov/outlooks/aeo/); [STEO](https://www.eia.gov/outlooks/steo/); [EPM](https://www.eia.gov/electricity/monthly/)
- **International Energy Outlook:** the page still shows IEO2023 with no next release date — [EIA IEO](https://www.eia.gov/outlooks/ieo/)
- **AEO2026 headline:** demand growth of 0.9%-1.6% a year to 2050 after 2.1% a year over the last five years, and installed capacity up 50%-90% by 2050 across 11 cases, which EIA says are "not a set of predictions" — [EIA, Apr. 8, 2026](https://www.eia.gov/pressroom/releases/press587.php)
- **2026 peaks (EIA-930):** PJM 162.6 GW on July 2, ERCOT 91.1 GW on July 22, SPP 58.0 GW on July 27, all records. MISO's 121.5 GW on June 30 is the highest in EIA's monitor but below 127.1 GW in 2011 — [EIA, Oct. 15, 2026](https://www.eia.gov/todayinenergy/detail.php?id=68305)
- **EQR rule:** Order 917 has been effective since May 26, 2026, but the XBRL-CSV system does not exist yet. Data Dictionary v3.5 and existing deadlines apply until it does, and the compliance schedule awaits draft taxonomies, technical conferences and a further order — [Order 917, ¶¶35, 64, 118](https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm)
- **Fields already dropped:** since May 26, 2026 sellers no longer report transmission capacity reassignments, index price publishers or exchange/brokerage service, and should not use the BA billing adjustment class — [FERC notice, May 8, 2026](https://www.federalregister.gov/documents/2026/05/08/2026-09191/filing-process-and-data-collection-for-the-electric-quarterly-report-electric-quarterly-reports); [Order 917, ¶118](https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm)
- **FERC financial forms:** proposed rule RM26-12 would update Forms 1, 1-F, 2, 2-A, 6, 60, 3-Q and 6-Q and cut some quarterly schedules. The notice prints initial comments due Aug. 24 and replies due July 24, 2026, which looks like an error — [FR, Jun. 24, 2026](https://www.federalregister.gov/documents/2026/06/24/2026-12712/revisions-to-financial-forms-reporting-and-filing-requirements)
- **Form taxonomy:** Version 2026-04-01 applies from Q1 2026 filings — [FR, Dec. 19, 2025](https://www.federalregister.gov/documents/2025/12/19/2025-23423/revisions-to-the-filing-process-for-commission-forms-notice-of-eforms-updates)
- **EPA data:** the Greenhouse Gas Reporting Program proposal to remove obligations for most source categories, published Sept. 16, 2025, was not final in anything I found. The reporting year 2025 deadline moved to Oct. 30, 2026, then to Mar. 10, 2027 — [EPA proposal](https://www.federalregister.gov/documents/2025/09/16/2025-17923/reconsideration-of-the-greenhouse-gas-reporting-program); [FR, Feb. 27, 2026](https://www.federalregister.gov/documents/2026/02/27/2026-03995/extending-the-reporting-deadline-under-the-greenhouse-gas-reporting-rule-for-2025); [FR, Oct. 14, 2026](https://www.federalregister.gov/documents/2026/10/14/2026-20982/extending-the-reporting-deadline-under-the-greenhouse-gas-reporting-rule-for-reporting-year-2025-to)
- **Lab rename:** the former NREL publishes as the National Laboratory of the Rockies at nlr.gov, and its GitHub organization is NatLabRockies. nrel.gov did not resolve from my environment on Nov. 1, 2026 — [NLR](https://www.nlr.gov/); [ReEDS repo](https://github.com/NatLabRockies/ReEDS-2.0)
- **Fleet check:** PUDL's final 2025 EIA-860 rows show existing nameplate of about 581 GW gas, 184 GW coal, 160 GW wind, 154 GW solar, 104 GW nuclear and 102 GW hydro [computed] — [PUDL generators file](https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/stable/out_eia__yearly_generators.parquet)
- **Open-model counts:** GitHub stars on Nov. 1, 2026: PyPSA 2.2k, PUDL 612, gridstatus 452, GenX 368, ReEDS 176, PyPSA-USA 150 — [PyPSA](https://github.com/PyPSA/PyPSA); [PUDL](https://github.com/catalyst-cooperative/pudl); [gridstatus](https://github.com/gridstatus/gridstatus); [GenX](https://github.com/GenXProject/GenX.jl); [ReEDS](https://github.com/NatLabRockies/ReEDS-2.0); [PyPSA-USA](https://github.com/PyPSA/pypsa-usa)

#### Dated history, 2024 to October 2026

| Date | Event | Source |
|---|---|---|
| Feb. 9 and Mar. 14, 2024 | EIA seeks to extend an emergency crypto-mining survey approved Jan. 26, 2024, then withdraws the notice | [Notice](https://www.federalregister.gov/documents/2024/02/09/2024-02727/agency-information-collection-proposed-extension); [withdrawal](https://www.federalregister.gov/documents/2024/03/14/2024-05411/agency-information-collection-proposed-extension-withdrawal) |
| 2024Q3 | EIA-930 fuel categories expand | [PUDL](https://catalystcoop-pudl.readthedocs.io/en/latest/release_notes.html) |
| Oct. 22, 2024 | VCE RARE open wind and solar profiles reach PUDL | [Catalyst](https://catalyst.coop/2024/10/22/vce-rare-pudl/) |
| Mar. 10, 2025 | Yes Energy buys RTO Insider | [Yes Energy](https://www.yesenergy.com/news/yes-energy-acquires-rto-insider) |
| Mid-Apr. 2025 | AEO2025 appears as an abridged edition, the first AEO since 2023; EIA reportedly loses about 40% of staff, over 100 people | [Latitude, Apr. 18, 2025](https://www.latitudemedia.com/news/eia-long-awaited-annual-report-released-under-difficult-circumstances/) |
| Aug. 6, 2025 | Blackstone agrees to buy Enverus | [Enverus](https://www.enverus.com/newsroom/blackstone-announces-agreement-to-acquire-enverus/) |
| Dec. 5, 2025 | ERCOT RTC+B live; ORDCs replaced by ancillary service demand curves | [Grid Status](https://blog.gridstatus.io/rtc-b-60-days-later-in-ercot/); [Yes Energy](https://www.yesenergy.com/blog/6-months-in-review-ercot-rtcb) |
| Dec. 17, 2025 | AIGFS, AIGEFS and HGEFS operational | [NWS SCN 25-89](https://www.weather.gov/media/notification/pdf_2025/scn25-89_AIGFS_AIGEFS_and_HGEFS.pdf) |
| Feb. 12, 2026 | OMB grants emergency approval for EIA-860S, a state air-permit inventory aimed at backup generators | [FR, Jul. 21, 2026](https://www.federalregister.gov/documents/2026/07/21/2026-14660/agency-information-collection-extension) |
| Feb. 23, 2026 | First PUDL EQR draft: transactions from 2013 in Parquet | [Catalyst](https://catalyst.coop/2026/02/23/ferc-eqr-in-pudl/) |
| Mar. 19, 2026 | FERC issues Order 917, 194 FERC ¶61,195 | [FERC notice](https://www.federalregister.gov/documents/2026/05/08/2026-09191/filing-process-and-data-collection-for-the-electric-quarterly-report-electric-quarterly-reports) |
| Mar. 23, 2026 | EIA drops Form EIA-63B and adds five spinning-reserve questions to EIA-930A | [FR](https://www.federalregister.gov/documents/2026/03/23/2026-05643/agency-information-collection-extension) |
| Mar. 25, 2026 | EIA launches voluntary data center pilots: 196 companies, web surveys in Texas and Washington State, interviews in Northern Virginia and DC | [EIA](https://www.eia.gov/pressroom/releases/press585.php) |
| Apr. 1, 2026 | SPP's western expansion: EIA codes WACM and WAUW stop on Mar. 31, and SWPW and BHBA start | [EIA-930 Jan-Jun file](https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_2026_Jan_Jun.csv) [computed]; [Yes Energy](https://www.yesenergy.com/blog/faqs-about-early-market-impacts-of-spp-rtoe) |
| Apr. 8, 2026 | AEO2026: 11 cases, "Counterfactual Baseline" naming, NEMS described as open source | [EIA](https://www.eia.gov/outlooks/aeo/narrative/index.php) |
| Apr. 30-May 5, 2026 | National Blend of Models v5.0 | [SCN 26-24](https://www.weather.gov/media/notification/pdf_2026/scn26-24_Updated_NBM_V5.0_aac.pdf); [NCO](https://www.nco.ncep.noaa.gov/pmb/changes/) |
| May 1, 2026 | CAISO EDAM live with PacifiCorp; intertie bidding and LMP components change, including a marginal GHG cost | [sibling, Utility Dive](https://www.utilitydive.com/news/edam-is-solid-and-stable-so-far-says-caiso/819579/); [Yes Energy](https://www.yesenergy.com/blog/faqs-about-early-market-impacts-of-caiso-edam-dame) |
| May 13, 2026 | EIA starts a quarterly energy security dataset on strategic stocks and chokepoints | [EIA](https://www.eia.gov/pressroom/releases/press588.php) |
| May 2026 | PUDL reports EPA's bulk CEMS product "was not published as usual"; a belated Q1 update follows in June | [PUDL](https://catalystcoop-pudl.readthedocs.io/en/latest/release_notes.html) |
| Jul. 27, 2026 | AIGFS v1.1 targets tropical intensity, precipitation and long-lead blurring | [SCN 26-68](https://www.weather.gov/media/notification/pdf_2026/scn26-68_AIGFS_v1.1.pdf) |
| Sept. 2026 | PUDL adds `pudl.duckdb` and deprecates SQLite outputs for 2027 | [PUDL](https://catalystcoop-pudl.readthedocs.io/en/latest/release_notes.html) |
| Sept. 10 to Oct. 7, 2026 | Final 2025 EIA-860, 923 and 861 published | [860](https://www.eia.gov/electricity/data/eia860/); [923](https://www.eia.gov/electricity/data/eia923/); [861](https://www.eia.gov/electricity/data/eia861/) |
| Oct. 20, 2026 | ECMWF adds 0.1° open data | [ECMWF](https://www.ecmwf.int/en/forecasts/datasets/open-data) |

#### What each market change did to the data
- **RTC+B reporting:** real-time load stopped including storage charging, ESRs moved to new 60-day datasets, and `as_responsibility` split into `as_awards` and `as_capability` — [Grid Status, Feb. 18, 2026](https://blog.gridstatus.io/rtc-b-60-days-later-in-ercot/)
- **RTC+B early results:** Yes Energy finds prices, volatility and DART spreads consistent with the design and rising participation in virtual ancillary services — [Yes Energy, Jul. 23, 2026](https://www.yesenergy.com/blog/6-months-in-review-ercot-rtcb)
- **ERCOT's 60-day release** needed multiple corrections, and Grid Status keeps a dataset changelog — [Grid Status](https://blog.gridstatus.io/rtc-b-60-days-later-in-ercot/)
- **SPP:** SPP now uses separate reference points for each region and manages some regulation requirements at BAA or reserve-zone level — [Yes Energy, Jun. 4, 2026](https://www.yesenergy.com/blog/faqs-about-early-market-impacts-of-spp-rtoe)
- **EDAM:** internal interties became transfer locations, no longer biddable, with exceptions at Mona and Crag View during a transition — [Yes Energy, Jul. 8, 2026](https://www.yesenergy.com/blog/faqs-about-early-market-impacts-of-caiso-edam-dame)
- **PJM:** Data Miner release 26.12 adds four feeds on Dec. 1, 2026 including regulation up and down prices, requirements and procured MW, with some feeds at five-minute updates — [PJM release notes](https://www.pjm.com/markets-and-operations/etools/data-miner-2/data-miner-2-release-notes)

### Inferences
- EIA's output has recovered more than its reported headcount loss suggested it could. An abridged AEO in 2025 became a full 11-case suite in 2026, alongside new surveys. I cannot tell how much of that is AI, contractors, or displaced work.
- EIA's new questions show federal priorities: data centers, backup generation, spinning reserves, minerals and chokepoints. The dropped PV shipment form fits the same pattern.
- Order 917 is the slow-burn change. Once live it standardizes RTO sale reporting across markets, which could make cross-RTO seller revenue analysis possible from public data for the first time.
- The removal of index-publisher reporting takes away a public view of who reports to price indices. PUDL's `core_ferceqr__quarterly_index_pub` table should stop growing, and it already holds duplicate keys from 2023 onward — [PUDL](https://catalystcoop-pudl.readthedocs.io/en/latest/release_notes.html)

### Gaps
- No date found for the NREL rename, the Order 917 technical conference or the follow-on implementation order.
- No results from the EIA data center pilots found as of Nov. 1, 2026.
- Current EIA headcount is unconfirmed; the 40% figure is an April 2025 press report.
- NOAA's current staffing and budget were not confirmed from primary sources. Early-2025 reports of a 50% staff and 30% budget cut were expectations relayed by press — [Latitude, Feb. 13, 2025](https://www.latitudemedia.com/news/could-trumps-attempt-to-take-down-noaa-impact-utilities/)
- The status of NOAA's billion-dollar disaster database could not be read; the page is script-rendered.
- This topic has no auction results of its own. For capacity auction outcomes see `capacity-adequacy.md`.

## What are the live disagreements, and what is the strongest evidence on each side?

### Takeaway
The biggest fights are about whose numbers to trust: how much forecast load is real, whether a cut EIA is stronger or weaker, how much transparency filers should bear, and whether public data plus open tools can replace paid stacks. The evidence usually favors "both, for different jobs" rather than a clean winner.

### Cited Findings

#### 1. Is EIA stronger or weaker after the cuts?
- **Weaker:** AEO2025 was reduced to a short narrative and tables, with staff reportedly down about 40% — [Latitude, Apr. 18, 2025](https://www.latitudemedia.com/news/eia-long-awaited-annual-report-released-under-difficult-circumstances/). The IEO has not been updated since 2023 — [EIA](https://www.eia.gov/outlooks/ieo/)
- **Stronger:** Administrator Tristan Abbey says EIA "is undergoing a period of decisive acceleration," with upgraded code, new modules and new surveys, while AEO2026 restored the full suite — [AEO2026 foreword](https://www.eia.gov/outlooks/aeo/narrative/index.php). Abbey also says legacy consumption surveys need "faster cycles and finer detail" — [EIA, Mar. 25, 2026](https://www.eia.gov/pressroom/releases/press585.php)
- **Evidence from routine output:** monthly products are current, with Electric Power Monthly carrying August data on Oct. 23, 2026 — [EPM](https://www.eia.gov/electricity/monthly/). My EIA-930 checks also reproduce EIA's published peaks for PJM, ERCOT, SPP, NYISO, ISO-NE, CAISO and MISO [computed]

#### 2. Voluntary or mandatory data center and backup generation reporting?
- **Voluntary so far:** EIA's data center pilots are voluntary and cover three regions — [EIA](https://www.eia.gov/pressroom/releases/press585.php)
- **Same direction on permits:** EIA-860S began as a mandatory emergency collection, then moved to voluntary with respondents raised from 56 to 150 after feedback. It adopts a "web-scraping first" protocol and now covers all generators — [FR, Jul. 21, 2026](https://www.federalregister.gov/documents/2026/07/21/2026-14660/agency-information-collection-extension)
- **The case for more:** EIA itself says backup generators are inconsistently reported or omitted, leaving "significant data gaps", and it cites 40 DOE 202(c) emergency orders since Jan. 2025 — [same notice](https://www.federalregister.gov/documents/2026/07/21/2026-14660/agency-information-collection-extension)

#### 3. How much EQR detail is worth the burden?
- **Filers:** EEI asked for at least a year after the final rule; ECC wanted to stop reporting five-minute RTO data and negative sales; EPSA wanted zero and negative prices excluded; BPA and IGS warned of cost and time — [Order 917, Comments sections and ¶¶29, 92, 96-97](https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm)
- **FERC:** aggregation "may hinder" oversight and transparency, and zero or negative prices "reflect valid market transactions" — [Order 917, ¶¶92, 96](https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm)
- **Cost dispute:** CAISO's "off by an order of magnitude" comment stands against FERC's revised $2.87 million a year in added filer cost — [Order 917](https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm)
- **Users:** Catalyst says EQR is underused because of access and quality barriers, not lack of value — [Catalyst, Feb. 23, 2026](https://catalyst.coop/2026/02/23/ferc-eqr-in-pudl/)

#### 4. How much forecast load is real?
- **High:** utility forecasts aggregated by Grid Strategies reached 166 GW of five-year peak growth (Nov. 2025), with data centers about 90 GW [sibling] — [Grid Strategies](https://gridstrategiesllc.com/project/load-growth-forecast/)
- **Skeptical:** Grid Strategies says analysts see not much more than 65 GW of data centers through 2030, a gap of about 25 GW [sibling] — [Grid Strategies report](https://gridstrategiesllc.com/wp-content/uploads/Grid-Strategies-National-Load-Growth-Report-2025.pdf)
- **Federal baseline:** AEO2026 has 0.9%-1.6% a year to 2050 — [EIA](https://www.eia.gov/pressroom/releases/press587.php). STEO implies about 2.2% in 2026 and 1.6% in 2027 [sibling]
- **Observed:** ERCOT's peak rose 6.5% over its previous record, PJM's 1.3% and SPP's 3.5%, in the hottest summer on record nationally, so weather and structural growth are mixed — [EIA, Oct. 15, 2026](https://www.eia.gov/todayinenergy/detail.php?id=68305)
- **Measurement baseline is weak:** the best public estimate remains LBNL's 176 TWh in 2023 and 325-580 TWh by 2028 [sibling], and EIA is only now piloting direct collection — [EIA](https://www.eia.gov/pressroom/releases/press585.php)
- **Long run, vendors roughly agree with EIA:** Enverus projects 1,435 GW in 2026 rising to 2,284 GW by 2050, up 59% [computed], inside AEO2026's 50%-90% range — [Enverus, Oct. 21, 2026](https://www.enverus.com/newsroom/u-s-power-grid-set-for-1080-gw-generation-expansion-by-2050/)

#### 5. Physics or AI weather models?
- **AI case:** NOAA and ECMWF both now run operational AI systems, and they are the agencies whose outputs energy desks already use — [SCN 25-89](https://www.weather.gov/media/notification/pdf_2025/scn25-89_AIGFS_AIGEFS_and_HGEFS.pdf); [ECMWF](https://www.ecmwf.int/en/forecasts/datasets/open-data)
- **Physics case:** AI forecasters "still rely on data from traditional models", per Heatmap's reporting — [Heatmap, Mar. 7, 2025](https://heatmap.news/climate-tech/ai-weather-noaa-cuts). NOAA's own AIGFS v1.1 was fine-tuned on four years of GDAS analysis — [SCN 26-68](https://www.weather.gov/media/notification/pdf_2026/scn26-68_AIGFS_v1.1.pdf)
- **Neither is clean:** AIGFS needed a fix for long-lead blurring — [SCN 26-68](https://www.weather.gov/media/notification/pdf_2026/scn26-68_AIGFS_v1.1.pdf). Physics-based RRFS over-forecast freezing rain and under-forecast sleet, forcing a late post-processing change on Oct. 15, 2026 — [SCN 26-48](https://www.weather.gov/media/notification/pdf_2026/scn26-048_Updated_RRFS_and_REFS_Implementation.aaf.pdf)
- **NOAA hedges:** HGEFS mixes 31 AI and 31 physics members — [SCN 25-89](https://www.weather.gov/media/notification/pdf_2025/scn25-89_AIGFS_AIGEFS_and_HGEFS.pdf)

#### 6. Open or proprietary models in public decisions?
- **Proprietary in practice:** DOE's July 2025 report used PLEXOS, and FERC and EIA have paid for commercial tools — [DOE](https://www.energy.gov/sites/default/files/2025-07/DOE%20Final%20EO%20Report%20(FINAL%20JULY%207).pdf); [USAspending](https://www.usaspending.gov/award/CONT_AWD_89303023PFE000105_8900_-NONE-_-NONE-/)
- **Open is real:** EIA says NEMS is open source and fully documented, NLR has opened ReEDS, and PyPSA-USA and GenX are public — [AEO2026](https://www.eia.gov/outlooks/aeo/narrative/index.php); [NLR](https://www.nlr.gov/analysis/reeds/); [PyPSA-USA](https://github.com/PyPSA/pypsa-usa); [GenX](https://genxproject.github.io/GenX.jl/stable/)
- **Hybrid sign from Europe:** Open Energy Transition's Open-TYNDP interfaces open planning models with ENTSO-E's models — [Open-TYNDP](https://github.com/Open-Energy-Transition/open-tyndp)

#### 7. Are production cost models still fit for price forecasting?
- **Critics:** Ascend says legacy production cost models miss pricing dynamics, and that decoupling weather from price "leads to inflated capture rates and asset valuations" [vendor] — [Ascend](https://www.ascendanalytics.com/blog/assessing-energy-resource-value-opportunity-cost-forecasting-framework-outperforms-traditional-cost-models)
- **Defenders by use:** PJM still builds market-efficiency tests on 8,760-hour production cost simulations — [PJM M14B](https://www.pjm.com/-/media/DotCom/documents/manuals/m14b.pdf). Both PLEXOS and PROMOD now market cloud scale, and PLEXOS markets AI-accelerated scenario running — [PLEXOS](https://www.energyexemplar.com/plexos); [PROMOD](https://www.hitachienergy.com/products-and-solutions/energy-portfolio-management/market-analysis/promod)
- **Scarcity is the test case:** on ERCOT's record day, real-time prices stayed below day-ahead through the net load peak, and pressure only came as battery discharge fell off — [Grid Status, Aug. 3, 2026](https://blog.gridstatus.io/ercot-record-july-2026/)

#### 8. Build on public data or buy?
- **Buy:** Yes Energy argues do-it-yourself collection is slow and error-prone, and its Jan. 2026 Snowflake tie-up sells delivery as much as data — [Yes Energy blog](https://www.yesenergy.com/blog/yes-energy-data-vs.-traditional-nodal-power-market-data); [Snowflake news](https://www.yesenergy.com/news/snowflake-to-accelerate-ai-driven-energy-operations)
- **Build:** gridstatus and PUDL now cover much of the ingestion layer for free — [gridstatus](https://github.com/gridstatus/gridstatus); [PUDL](https://catalyst.coop/pudl/)
- **Limit on build:** PJM bars redistribution without membership and caps non-members at 6 connections a minute — [PJM](https://www.pjm.com/markets-and-operations/etools/data-miner-2)
- **Evidence for caution on both:** PUDL's 2026 notes fix a years-old FERC-714 mapping that crossed two WAPA regions and a net generation allocation bug that dropped generators changing status — [PUDL](https://catalystcoop-pudl.readthedocs.io/en/latest/release_notes.html)

#### 9. Battery benchmarks: realised revenue or spreads?
- **Modo:** realised or calibrated-dispatch indices have lower basis risk than spread proxies, under FCA benchmark regulation [vendor] — [Modo](https://modoenergy.com/product/index-licensing)
- **Why it matters:** ERCOT battery revenue fell from $193/kW-yr in 2023 to $56 in 2024, $28 in 2025 and $24 annualized through mid-Aug. 2026 [sibling], so index design now affects contract settlement — [Modo](https://modoenergy.com/research/en/ercot-bess-buildout-q3-2026)
- **Counterweight:** Ascend's 5.2 GW under optimization means a rival holds its own realised view [vendor] — [Ascend](https://www.ascendanalytics.com/blog/ascend-analytics-surpasses-5-gw-of-battery-storage-assets-managed-with-smartbidder)

#### 10. Are federal data flows safe to depend on?
- **Stress points:** CEMS bulk file missed in May 2026, GHGRP proposed for major cuts, and the EIA-860S emergency shows known gaps — [PUDL](https://catalystcoop-pudl.readthedocs.io/en/latest/release_notes.html); [EPA](https://www.federalregister.gov/documents/2025/09/16/2025-17923/reconsideration-of-the-greenhouse-gas-reporting-program); [FR](https://www.federalregister.gov/documents/2026/07/21/2026-14660/agency-information-collection-extension)
- **Project 2025 call:** Latitude reported the plan to "fully commercialize" NOAA forecasting, which alarmed climate tech firms that rely on the data — [Latitude, Feb. 13, 2025](https://www.latitudemedia.com/news/could-trumps-attempt-to-take-down-noaa-impact-utilities/)
- **Resilience so far:** NOAA shipped RRFS, AIGFS and NBM 5.0 anyway, and ECMWF widened free access — [NCO](https://www.nco.ncep.noaa.gov/pmb/changes/); [ECMWF](https://www.ecmwf.int/en/forecasts/datasets/open-data)

### Inferences
- On EIA, the operational evidence favors "narrower but functioning". The risk sits in unglamorous quality work that does not show up in a release calendar.
- On load, the disagreement is mostly about what is being counted: requests, contracted load, or served energy. Observed EIA-930 peaks can only arbitrate over years, and weather contaminates a single summer.
- On weather, the likely near-term outcome is hybrid, as HGEFS already is. For energy desks the value test is hub-height wind, ramps and cold-air events, not headline skill scores, and I found no independent energy-specific verification.
- On models, PCMs remain the common language for regulators, while merchant valuation has moved to weather-synchronous and bid-behavior methods. Expect both to persist.
- The EQR debate is likely to reopen at the technical conference stage, since FERC left the system design, API access and titleholder questions open.

### Gaps
- I found no primary statements from advocates or lawmakers on making data center reporting mandatory. The search budget prevented a proper look, so treat debate 2 as a design tension, not a mapped political fight.
- No independent, public verification of AI weather models for US power load, wind or solar was found.
- No head-to-head study of PLEXOS, PROMOD and open tools on the same US system was found. Crossref queries returned nothing on point.
- Grid Strategies' report is sponsored, per the sibling note. I did not re-read it.

## What do newcomers commonly get wrong?

### Takeaway
Most errors come from trusting a column name. Definitions, boundaries, timestamps and footprints change quietly, so every series needs a sanity check against a second source before it carries weight.

### Cited Findings

All [computed] items use the [EIA-930 Jul-Dec 2026 file](https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_2026_Jul_Dec.csv) for July 1 to Oct. 31, 2026 (2,952 hours).

#### Data handling
1. **Trusting raw EIA-930.** TVA's raw demand shows 1,860,402 MW on Sept. 11, 2026, hour 21, where its median is about 20,400 MW. The adjusted column reads 24,549 MW. WALC shows 66,266 MW against a median of about 980 MW [computed]. Ruggles et al. found 2.2% of demand data missing and 0.5% negative or outlying as of Sept. 2019 — [Scientific Data, 2020](https://doi.org/10.1038/s41597-020-0483-x)
2. **Assuming every BA balances.** Demand equals net generation minus interchange within rounding at ERCOT, NYISO, ISO-NE and Southern. At the median hour it misses by -2,780 MW at PJM (-2.6%), -1,552 MW at MISO (-1.9%) and +1,440 MW at CAISO (+5.0%), and the adjusted columns do not close the gap [computed]. PJM and SPP interchange also differ from the sum of their reported ties by a mean 2,275 and 3,281 MW [computed].
3. **Reading forecast columns as forecast skill.** Day-ahead mean absolute error was 1.45% at ERCOT, 2.24% at MISO, 2.53% at NYISO, 3.14% at ISO-NE and 3.71% at PJM. SPP's 7.24% came with a +6.8% bias and CAISO's 8.08% with a -7.3% bias [computed]. Bias that steady and that one-sided looks like a footprint or definition mismatch, not forecasting failure.
4. **Mishandling time.** Today's file shows why. Nov. 1, 2026 has 25 hours; PJM's hours 1 and 2 both show a local end time of 1:00 a.m., while UTC stays unique [computed]. Hour-ending stamps also mean an interval-start price joins to the wrong hour unless shifted — [EIA-930 instructions](https://www.eia.gov/survey/form/eia_930/instructions.pdf). FERC-714 is worse: PUDL calls it "plagued" by time zone and DST errors, and some respondents even flip sign — [PUDL FERC-714](https://catalystcoop-pudl.readthedocs.io/en/latest/data_sources/ferc714.html)
5. **Comparing ERCOT load across Dec. 5, 2025.** Real-time load once included storage charging, about 0.9-1 GW of daily average gap by Oct. 2025. Afterwards it does not. Summing the fuel mix with negative storage also misleads about what the system generates — [Grid Status, Feb. 18, 2026](https://blog.gridstatus.io/rtc-b-60-days-later-in-ercot/)
6. **Assuming BA codes are stable.** WACM and WAUW end on Mar. 31, 2026, and SWPW and BHBA begin on Apr. 1. WACM averaged 5,509 MW, while SWPW averages 2,843 MW and BHBA 865 MW, so the footprint did not simply rename [computed]. EIA's notice says 63 BAs. The current file has 60, of which 7 report no demand: AVRN, DEAA, GRID, GWA, SEPA, SIKE and YAD [computed].
7. **Reading ERCOT 60-day files naively.** Batteries moved to separate ESR files. In AS offers one resource and timestamp can have three rows, and zeros mean "not applicable" rather than zero — [Grid Status](https://blog.gridstatus.io/rtc-b-60-days-later-in-ercot/)
8. **Using the wrong EIA-923 table.** Generator-level generation covers only about 55% of reported MWh, while `generation_fuel` is complete but coarser — [PUDL EIA-923](https://catalystcoop-pudl.readthedocs.io/en/latest/data_sources/eia923.html)
9. **Treating redacted costs as data.** Delivered fuel cost at non-utility plants and commodity cost at all plants are protected for a period — [PUDL EIA-923](https://catalystcoop-pudl.readthedocs.io/en/latest/data_sources/eia923.html). In my own example a plain sum turned Kiamichi's nulls into $0 of fuel cost, which a careless average would then pull down [computed].
10. **Confusing capacity measures.** Forney's capacity factor is 60.1% on nameplate and 64.4% on net summer capacity. PUDL's `capacity_mw` is nameplate — [PUDL column metadata](https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/stable/out_eia__yearly_generators.parquet) [computed]
11. **Assuming cleaned data is clean.** PUDL found 32 plants more than 5 km outside their reported state and 204 outside their county, plus years-old bugs. Pin a version and read release notes — [PUDL](https://catalystcoop-pudl.readthedocs.io/en/latest/release_notes.html)

#### Coverage and boundaries
12. **Treating EQR as the whole market.** ERCOT, Alaska and Hawaii sales are out, and small non-public sellers are out — [PUDL EQR](https://catalystcoop-pudl.readthedocs.io/en/latest/data_sources/ferceqr.html). Rows can be negative because they adjust day-ahead sales — [Order 917, ¶97](https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm). A small share of filing archives are corrupted — [PUDL EQR](https://catalystcoop-pudl.readthedocs.io/en/latest/data_sources/ferceqr.html)
13. **Treating Form 1 as all utilities.** Municipals and federal agencies do not file — [18 CFR 141.1](https://www.govinfo.gov/content/pkg/CFR-2025-title18-vol1/xml/CFR-2025-title18-vol1-sec141-1.xml). PUDL added USDA RUS Forms 7 and 12 in 2026 to reach rural utilities — [PUDL](https://catalystcoop-pudl.readthedocs.io/en/latest/release_notes.html)
14. **Believing EIA-860 captures backup generation.** EIA says many backup units are inconsistently reported or omitted — [FR, Jul. 21, 2026](https://www.federalregister.gov/documents/2026/07/21/2026-14660/agency-information-collection-extension). That matters for on-site data center supply.
15. **Treating public as redistributable.** PJM's terms prohibit redistribution without membership — [PJM](https://www.pjm.com/markets-and-operations/etools/data-miner-2). Check terms before building a product.
16. **Assuming a system-wide price fits a plant.** ERCOT's West zone averaged $41.59 against $36.94 systemwide in 2025 [sibling] — [ERCOT IMM](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)

#### Interpretation
17. **Equating peak hour with scarcity hour.** ERCOT's record hour had batteries charging, and net load peaked three hours later [computed]. Real-time prices that day stayed below day-ahead through the net load peak — [Grid Status](https://blog.gridstatus.io/ercot-record-july-2026/)
18. **Reading the AEO as a forecast.** EIA calls it "a product suite for alternative futures analysis, not a set of predictions" and now labels its base a Counterfactual Baseline — [EIA](https://www.eia.gov/outlooks/aeo/narrative/index.php)
19. **Treating a model run as an observation.** DOE's PLEXOS study was deterministic and zonal, so its results are conditional on inputs, not probabilistic reliability measurements — [DOE](https://www.energy.gov/sites/default/files/2025-07/DOE%20Final%20EO%20Report%20(FINAL%20JULY%207).pdf)

#### Names and traps
20. **Two Auroras.** AURORA is Energy Exemplar's market model, and Aurora Energy Research is a separate consultancy — [Energy Exemplar](https://www.energyexemplar.com/about-us); [Aurora](https://auroraer.com/)
21. **TESLA, Inc., the load forecaster bought by Yes Energy, is not the carmaker** — [Yes Energy](https://www.yesenergy.com/news/yes-energy-acquires-tesla-inc)
22. **RTO Insider is owned by a data vendor** — [Yes Energy](https://www.yesenergy.com/news/yes-energy-acquires-rto-insider)
23. **"Open Energy Data" means at least two things:** DOE's OEDI archive and Catalyst's training program — [OEDI](https://data.openei.org/); [Catalyst](https://catalyst.coop/2024/10/17/announcing-open-energy-data-for-all/)
24. **Stale links and pipelines.** NREL-era URLs fail where nlr.gov now works, and NAM-based pipelines end on Nov. 3, 2026 — [NLR](https://www.nlr.gov/); [SCN 26-47](https://www.weather.gov/media/notification/pdf_2026/scn26-47_Updated_Retirement_of_NAM_SREF_HREF_HiresW_NAM_MOS_aac.pdf)

### Inferences
- A cheap defence is one automated test per series: balance identity, range check, row count per day (23, 24 or 25), and comparison with one outside published number.
- Battery revenue studies built on perfect foresight will overstate what operators earn. I expect this from basic logic and from the persistent gap between spreads and realised revenue, but I did not confirm a US study.
- Newcomers should start with PUDL for plants and costs, EIA-930 for system shape, gridstatus for ISO prices, then pay only for what fails those: nodal history, constraints and outages at speed.

### Gaps
- The cause of the PJM, MISO and CAISO imbalance and of the SPP and CAISO forecast bias was not established. The explanations above are my reading; EIA's known-issues page was not retrieved.
- I did not test LMP sign conventions or hub definitions across ISOs, which are common traps, because operator documents were partly unreachable. See `wholesale-design.md`.

## Which leading indicators, data releases and calendar events do practitioners track?

### Takeaway
The near-term calendar is unusually dense: RRFS replaces NAM on Nov. 3, EIA's STEO lands Nov. 10, PUDL's EQR refresh comes by Nov. 15, EIA's monthlies arrive Nov. 24, and PJM's new feeds and auction fall in December. Beyond dates, the sharpest signals are forecast error, net load shape, disclosure files and federal notices that warn of schema breaks.

### Cited Findings

#### Dated calendar

| Date | Event | Why it matters | Source |
|---|---|---|---|
| Nov. 3, 2026, 12:00 UTC | RRFS and REFS live; NAM, SREF, HREF, HiresW, NAM MOS end; slips on a critical weather day | Weather pipelines break | [SCN 26-47](https://www.weather.gov/media/notification/pdf_2026/scn26-47_Updated_Retirement_of_NAM_SREF_HREF_HiresW_NAM_MOS_aac.pdf) |
| Nov. 10, 2026 | EIA STEO | Demand, gas, generation view | [EIA](https://www.eia.gov/outlooks/steo/) |
| By Nov. 15, 2026 | PUDL EQR quarterly refresh | First free cut of newly filed data | [Catalyst](https://catalyst.coop/2026/02/23/ferc-eqr-in-pudl/) |
| November 2026 | PUDL v2026.11.0, drafted with 860M through Sept. and 923 through Aug. | Monthly cadence | [PUDL](https://catalystcoop-pudl.readthedocs.io/en/latest/release_notes.html) |
| About mid-Nov. 2026 | NERC Winter Reliability Assessment, estimated [sibling] | Winter risk framing | [NERC 2025-26 WRA](https://www.nerc.com/globalassets/our-work/assessments/nerc_wra_2025.pdf) |
| Nov. 24, 2026 | Electric Power Monthly, EIA-860M | Build and retirement tracking | [EPM](https://www.eia.gov/electricity/monthly/); [860M](https://www.eia.gov/electricity/data/eia860m/) |
| End Nov. 2026 | EIA-923 monthly, Sept. data | Fuel burn, stocks | [EIA-923](https://www.eia.gov/electricity/data/eia923/) |
| Dec. 1, 2026 | PJM Data Miner release 26.12 | New regulation and reserve feeds | [PJM](https://www.pjm.com/markets-and-operations/etools/data-miner-2/data-miner-2-release-notes) |
| Dec. 5, 2026 | First anniversary of RTC+B [sibling] | Full-year comparisons become possible | [ERCOT IMM](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf) |
| Dec. 15 and 22, 2026 | PJM BRA window close, results [sibling] | Load forecast meets price | `capacity-adequacy.md` |
| Jan. 2027 | PUDL SQLite deprecation begins | Migrate to Parquet or DuckDB | [PUDL](https://catalystcoop-pudl.readthedocs.io/en/latest/release_notes.html) |
| Jan. 31, 2027 | Q4 2026 EQR due, current rule | Seller and PPA data | [Order 917, ¶58](https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm) |
| Mar. 10, 2027 | GHGRP reporting year 2025 due | Federal emissions data survival test | [FR](https://www.federalregister.gov/documents/2026/10/14/2026-20982/extending-the-reporting-deadline-under-the-greenhouse-gas-reporting-rule-for-reporting-year-2025-to) |
| Apr. 18, 2027 | FERC Form 1 for 2026 | Rate base and cost | [18 CFR 141.1](https://www.govinfo.gov/content/pkg/CFR-2025-title18-vol1/xml/CFR-2025-title18-vol1-sec141-1.xml) |
| Apr. 30, 2027 | Q1 2027 EQR due, current rule | | [Order 917, ¶58](https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm) |
| June 1, 2027 | FERC Form 714 | Hourly demand and forecasts | [18 CFR 141.51](https://www.govinfo.gov/content/pkg/CFR-2025-title18-vol1/xml/CFR-2025-title18-vol1-sec141-51.xml) |
| June 2027 | EIA-860 early release for 2026 | Fleet census | [EIA-860](https://www.eia.gov/electricity/data/eia860/) |
| Aug. 2027 | EIA-861 early release | Retail data | [EIA-861](https://www.eia.gov/electricity/data/eia861/) |
| Sept. 2027 | EIA-923 final 2026 | | [EIA-923](https://www.eia.gov/electricity/data/eia923/) |
| 2027, undated | AEO2027 | | [EIA](https://www.eia.gov/outlooks/aeo/) |
| Undated | FERC Order 917 draft taxonomies, technical conference, implementation order | Schema rebuild | [Order 917, ¶35](https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm) |

- FERC's last confirmed open meeting was Oct. 15, 2026 — [FR Sunshine notice](https://www.federalregister.gov/documents/2026/10/14/2026-20998/sunshine-act-meeting-notice)

#### By data lag
- **Minutes:** ISO LMPs, load, fuel mix, constraints — [PJM](https://www.pjm.com/markets-and-operations/etools/data-miner-2); [gridstatus](https://github.com/gridstatus/gridstatus)
- **Within an hour:** EIA-930 same-day files — [instructions](https://www.eia.gov/survey/form/eia_930/instructions.pdf)
- **Next morning:** EIA-930 daily files by 7:00 a.m. ET — [instructions](https://www.eia.gov/survey/form/eia_930/instructions.pdf)
- **Two days:** ERCOT aggregate disclosures — [gridstatus ercot_api.py](https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/ercot_api/ercot_api.py)
- **Biweekly:** ICE hub data through EIA — [EIA](https://www.eia.gov/electricity/wholesale/)
- **60 days:** ERCOT SCED and DAM disclosures, showing bids, status, ramps and state of charge — [Grid Status](https://blog.gridstatus.io/rtc-b-60-days-later-in-ercot/)
- **About two months:** EIA-923 monthly and Electric Power Monthly (August data on Oct. 23) — [EIA-923](https://www.eia.gov/electricity/data/eia923/)
- **Four months:** PJM inc and dec bids — [gridstatus pjm.py](https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/pjm.py)
- **Quarterly:** EQR, CEMS via PUDL, EIA's energy security dataset — [Catalyst](https://catalyst.coop/2026/02/23/ferc-eqr-in-pudl/); [EIA](https://www.eia.gov/pressroom/releases/press588.php)
- **Annual, 9 to 10 months after year end:** final EIA-860, 923, 861 — [EIA-860](https://www.eia.gov/electricity/data/eia860/)

#### Indicators worth building
- **Forecast error by BA and hour.** My July-Oct. 2026 baselines were ERCOT 1.45%, MISO 2.24%, NYISO 2.53%, ISO-NE 3.14%, PJM 3.71% [computed]. On ERCOT's record hour the miss was 2.6%, and on PJM's the forecast of 164,450 MW sat 1.1% above actual 162,648 MW [computed].
- **Net load peak and battery discharge.** ERCOT's hourly battery peak in the file was 11,928 MW on Sept. 2, 2026, hour 20, and its top net load 75,208 MW on July 22 [computed].
- **EIA-860M pipeline changes,** which show delays and cancellations before annual data — [EIA-860M](https://www.eia.gov/electricity/data/eia860m/)
- **EIA-930A spinning-reserve answers,** once published, including hours below target — [FR, Mar. 23, 2026](https://www.federalregister.gov/documents/2026/03/23/2026-05643/agency-information-collection-extension)
- **EPA CEMS operating characteristics** for tracking how units actually ramp — [PUDL](https://catalystcoop-pudl.readthedocs.io/en/latest/release_notes.html)
- **Vendor monthly benchmarks:** Modo's ME BESS indices and Grid Status Insights, read as interested but useful — [Modo](https://modoenergy.com/product/benchmarks); [Grid Status docs](https://docs.gridstatus.io/)

#### Change-watch sources
- NWS Service Change Notices and the NCEP change log — [NWS](https://www.weather.gov/notification/); [NCO](https://www.nco.ncep.noaa.gov/pmb/changes/)
- FERC's Order 917 page, named in the May 8, 2026 notice — [FERC notice](https://www.federalregister.gov/documents/2026/05/08/2026-09191/filing-process-and-data-collection-for-the-electric-quarterly-report-electric-quarterly-reports)
- PJM Data Miner release notes and its Tech Change Forum — [PJM](https://www.pjm.com/markets-and-operations/etools/data-miner-2)
- PUDL release notes, which function as a public early-warning log for federal data problems — [PUDL](https://catalystcoop-pudl.readthedocs.io/en/latest/release_notes.html)
- Federal Register notices for EIA, which reveal survey changes months ahead — [Federal Register](https://www.federalregister.gov/agencies/energy-information-administration)
- Grid Status's RTC+B dataset changelog — [Grid Status](https://blog.gridstatus.io/rtc-b-60-days-later-in-ercot/)

### Inferences
- In the next 30 days the highest-value check is operational: confirm no production job reads NAM, SREF or HREF, and run RRFS beside the old feeds, since a parallel has been available since Aug. 12, 2026.
- The first real winter test of RRFS precipitation type comes right after a late post-processing change, so treat its ice forecasts with extra care for the first cold-air events.
- Watch filing lags as a signal. A shift in EIA-860M planned dates tends to be the earliest public trace of a project slipping.

### Gaps
- FERC's Nov. and Dec. 2026 open meeting dates were not confirmed, because ferc.gov was blocked.
- NOAA's Climate Prediction Center outlook schedule and degree-day products were not verified in this session. CPC's site loaded, but I did not extract its schedule.
- ERCOT's report-level posting times come from gridstatus comments, not ERCOT documents.
- No confirmed publication date for EIA data center pilot results or EIA-930A spinning-reserve data.
