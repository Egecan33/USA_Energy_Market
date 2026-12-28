---
type: guide
title: Energy Data and Analytics Field Guide
aliases: []
pillars: [data-analytics]
tags: [pillar/data-analytics]
status: draft
created: 2026-11-01
updated: 2026-11-01
as_of: 2026-11-01
sources: []
---

## The Short Version

- US energy analytics is a reconciliation job. Market operators publish fast nodal prices, [[Energy Information Administration|EIA]] and [[Federal Energy Regulatory Commission|FERC]] publish slow data that carry ownership, fuel and cost, cleaners such as [[Public Utility Data Liberation Project|PUDL]], [[Grid Status|gridstatus]] and the paid vendors join them, and models fill in what nobody observes. No source is complete, so the working skill is knowing each dataset's boundary, lag and definition well enough to make two of them agree.
- The US has no equivalent of [[Energy Exchange Istanbul|EPİAŞ]]'s transparency platform, and that is a legal choice. [[Federal Power Act Section 220|Federal Power Act section 220]] tells FERC to rely on private price publishers "to the maximum extent possible" and excludes sales inside [[Electric Reliability Council of Texas|ERCOT]] ([16 USC 824t](https://www.law.cornell.edu/uscode/text/16/824t)). The result is seven operator portals, a federal layer and a private market that sells the joins.
- Data gains value as it slows down. Prices are public in minutes. What explains them comes later: [[Masked Offer Data|masked offers]] after 60 days to four months, contract prices about a month after quarter end, final plant data 9 to 10 months after year end. Much of the trading edge is estimating that hidden layer before release.
- Column names are the most common source of error. Across Jan. 5 to Oct. 31, 2026, [[California Independent System Operator|CAISO]]'s day-ahead forecast in [[Hourly and Daily Balancing Authority Operations Report|EIA-930]] misses the demand column by 9.13% and misses demand minus storage charging by 2.72%, so most of that "error" is a definition gap, not forecast failure **[computed]**.
- A row can balance and still be wrong. [[Tennessee Valley Authority|TVA]]'s raw demand reads 1,860,402 MW on Sept. 11, 2026, about 91 times its median, and the row closes to within 5 MW because generation carries the same error. Seven such rows in 2,952 raise TVA's four-month forecast error from 2.41% to 7.96% **[computed]**.
- The peak hour is not the tight hour. ERCOT's record hour on July 22, 2026 had batteries charging. [[Net Load|Net load]] peaked three hours later, and batteries supplied 67.5% of the ramp between the two **[computed]**.
- Government purchases reveal prices that vendors do not publish. FERC's live energy data and tool contracts annualize to about **$4.4 million**, 39% of it to [[S&P Global]]. A [[PLEXOS]] seat runs about $43,000 to $62,000 a year and a Grid Status seat about $6,200 **[computed]**.
- Respondents pay for the free data. EIA's electric surveys cost them about $23.85 million a year and the [[Electric Quarterly Report|EQR]] $30.26 million ([FR, Aug. 28, 2025](https://www.federalregister.gov/documents/2025/08/28/2025-16450/agency-information-collection-proposed-extension); [Order 917](https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm)).
- EIA is thinner and still publishing. Federal staff fell from 353 to 246 on a flat $135 million budget, and the FY2027 request moves $8.8 million from salaries to support services ([DOE FY2027](https://www.energy.gov/documents/doe-fy-2027-volume-2-eia)). Its monthly products are current as of Oct. 2026.
- FERC's [[FERC Order 917|Order 917]] is the slow change. It took effect on May 26, 2026, but the [[Extensible Business Reporting Language|XBRL-CSV]] system does not exist yet. The printed [[Frequency Regulation|regulation]] already shows new deadlines that the order says do not apply until that system is live (see State of Play).
- Vendors are consolidating from data into workflow under private equity, while free tools have caught up on ingestion. EQR is free in Parquet since Feb. 2026, and [[National Oceanic and Atmospheric Administration|NOAA]] and [[European Centre for Medium-Range Weather Forecasts|ECMWF]] both run and publish AI weather models.
- The next hard dates are Nov. 2 (Q3 EQR, by my reading), Nov. 3 ([[Rapid Refresh Forecast System|RRFS]] replaces NAM), Nov. 10 ([[Short-Term Energy Outlook|STEO]]), Nov. 24 ([[Electric Power Monthly]]), Dec. 1 ([[PJM Interconnection|PJM]] Data Miner 26.12), and Dec. 9 to 15 (PJM [[Capacity Market|capacity auction]], results Dec. 22).

## How It Actually Works

Figures tagged **[computed]** are my own arithmetic on the linked public file, run in code on 2026-11-01. **[vendor]** marks a company's claim about itself. Where a figure comes from another note in this repo, the sentence says so.

### Four layers, four clocks

US energy data has no center. Every serious question is answered by joining layers built by different bodies for different legal purposes.

| Layer | Who | Speed | Carries | Cannot tell you |
|---|---|---|---|---|
| Operators | Seven [[Independent System Operator\|ISOs]] and [[Regional Transmission Organization\|RTOs]] | Minutes for prices; 60 days to four months for offers | Nodal prices, load, fuel mix, constraints, outages | Ownership, cost, anything outside the footprint |
| Federal | [[Energy Information Administration\|EIA]], [[Federal Energy Regulatory Commission\|FERC]], [[Environmental Protection Agency\|EPA]], [[National Oceanic and Atmospheric Administration\|NOAA]] | An hour to about 18 months | Plant [[US Census Bureau\|census]], fuel burn, contracts, [[Rate Base\|rate base]], emissions, weather | Location-level price |
| Cleaners | [[Public Utility Data Liberation Project\|PUDL]], [[Grid Status\|gridstatus]], vendors | Follows the sources | Keys, time handling, archives | Anything the source did not report |
| Models | Production cost, capacity expansion, load, price and weather models | Analyst time | Counterfactuals and forward views | Truth. Output is conditional on inputs |

### Which dataset answers which question

Status is as of 2026-11-01.

| Source | Reporter | Grain | Latest status | What only it gives |
|---|---|---|---|---|
| [[Annual Electric Generator Report\|EIA-860]] | Census of units of 1 MW or more | Generator, annual | Final 2025 out Sept. 10, 2026 | Capacity, technology, boilers, cooling, planned units ([EIA-860](https://www.eia.gov/electricity/data/eia860/)) |
| [[Monthly Electric Generator Inventory\|EIA-860M]] | About 508 respondents | Generator, monthly | Out Oct. 23; next Nov. 24 | Status of units due within 12 months ([EIA-860M](https://www.eia.gov/electricity/data/eia860m/)) |
| [[Annual Electric Power Industry Report\|EIA-861]] family | About 1,735 annual, 650 monthly | Utility | Final 2025 out Oct. 7, 2026 | [[Sales to Ultimate Customers\|Retail sales]], revenue, [[Demand Response\|demand response]] ([EIA-861](https://www.eia.gov/electricity/data/eia861/)) |
| [[Power Plant Operations Report\|EIA-923]] | About 3,034 plants monthly, 9,528 annually | Plant, prime mover, fuel | August data out Oct. 23; final 2025 out Sept. 14 | Generation, fuel burn, stocks, fuel cost ([EIA-923](https://www.eia.gov/electricity/data/eia923/)) |
| [[Hourly and Daily Balancing Authority Operations Report\|EIA-930]] | Balancing authorities | BA, hourly | Same-day within 60 minutes; daily by 7:00 a.m. ET | Demand, day-ahead forecast, fuel mix, interchange ([instructions, p.1](https://www.eia.gov/survey/form/eia_930/instructions.pdf)) |
| [[FERC Form 1]] | Major utilities; municipals and federal agencies excluded | Utility, annual | Due April 18; [[Extensible Business Reporting Language\|XBRL]] from 2021 | Rate base, O&M, plant cost ([18 CFR 141.1](https://www.law.cornell.edu/cfr/text/18/141.1); [PUDL](https://catalystcoop-pudl.readthedocs.io/en/latest/data_sources/ferc1.html)) |
| [[FERC Form 714]] | BAs and planning areas | Hourly demand, annual forecast | Due June 1 | Hourly demand history, planning forecasts ([PUDL](https://catalystcoop-pudl.readthedocs.io/en/latest/data_sources/ferc714.html)) |
| [[Electric Quarterly Report\|FERC EQR]] | 3,672 filers at Q2 2025 | Contract and transaction | Quarterly | Wholesale contract terms and prices, including outside RTOs ([Order 917](https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm)) |
| ISO and RTO portals | Operators | Node, 5-minute | Minutes | [[Locational Marginal Pricing\|LMPs]], constraints, reserves, forecasts, outages |
| [[Continuous Emissions Monitoring System\|EPA CEMS]] | Emitting units | Unit, hourly | Through June 2026 in PUDL | [[Gross Load\|Gross load]] and heat input, used to infer heat rates and ramps ([PUDL](https://catalystcoop-pudl.readthedocs.io/en/latest/release_notes.html)) |
| ICE via EIA | ICE trades | Seven hubs, daily | Posted Oct. 29, data to Oct. 27 | Volume, high, low, weighted price, republished "with permission" ([EIA wholesale](https://www.eia.gov/electricity/wholesale/); [EIA What's New](https://www.eia.gov/about/new/)) |

The respondent counts come from EIA's [Aug. 2025](https://www.federalregister.gov/documents/2025/08/28/2025-16450/agency-information-collection-proposed-extension) and [Mar. 2026](https://www.federalregister.gov/documents/2026/03/23/2026-05643/agency-information-collection-extension) notices.

The mechanics a newcomer needs:

- EIA's API is free with a key, covers over 2 million series, and returns at most 5,000 rows per JSON call ([EIA API docs](https://www.eia.gov/opendata/documentation.php)).
- EIA-930 values are hourly integrated MW, stamped by [[Hour-Ending Convention|hour ending]] and reported in UTC ([instructions, p.3](https://www.eia.gov/survey/form/eia_930/instructions.pdf)). Electricity known to be used to charge storage should be left out of demand and shown as negative [[Net Generation|net generation]] ([instructions, p.5](https://www.eia.gov/survey/form/eia_930/instructions.pdf)).
- EIA publishes what BAs supply. The file carries raw, imputed and adjusted columns side by side ([PUDL EIA-930](https://catalystcoop-pudl.readthedocs.io/en/latest/data_sources/eia930.html)).
- The EQR has identity, contract and transaction tables, more than a million transactions a day and over 4 billion since 2013 ([Catalyst, Nov. 2025](https://catalyst.coop/2025/11/17/capturing-the-elusive-ferc-eqr/)). Sellers file, not buyers. Alaska, Hawaii and sales within [[Electric Reliability Council of Texas|ERCOT]] are exempt ([PUDL EQR](https://catalystcoop-pudl.readthedocs.io/en/latest/data_sources/ferceqr.html)). It is most useful in the Southeast and Intermountain West, where no RTO publishes market data ([Catalyst](https://catalyst.coop/2025/11/17/capturing-the-elusive-ferc-eqr/)).
- Day-ahead sales are reported at the day-ahead price, and real-time adjustments are reported whether positive or negative, so negative rows are normal ([Order 917, ¶97](https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm)).

### Why there is no single platform

The legal chain explains the shape of the data. [[Federal Power Act Section 205|FPA section 205]](c) requires rates to be on file, and FERC treats the EQR as how sellers meet that ([Order 917](https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm)). [[FERC Order 2001|Order 2001]] created the EQR in 2002, refused aggregation, and noted that reports "already create a lag of 30-120 days", which "reduces any potential harm to competitors" ([Order 2001](https://www.govinfo.gov/content/pkg/FR-2002-05-08/html/02-10806.htm)). [[Energy Policy Act of 2005|EPAct 2005]] added section 220, which directs FERC to facilitate price transparency, tells it to rely on private publishers first, and allows a federal system only if they fall short ([16 USC 824t](https://www.law.cornell.edu/uscode/text/16/824t)). [[FERC Order 719|Order 719]] set the offer lag, and [[FERC Order 760|Order 760]] sends RTO offers, awards and shift factors to FERC on a non-public basis ([Order 719](https://www.govinfo.gov/content/pkg/FR-2008-10-28/html/E8-25246.htm); [Order 760](https://www.govinfo.gov/content/pkg/FR-2012-05-07/html/2012-9847.htm)).

Two consequences follow. The regulator sees more than the public, so a FERC finding can rest on data you cannot get. And the law's preference for private publishers is why EIA republishes ICE hub prices only by permission, and why FERC itself buys WebICE seats (see Where the Money Is).

### Offers arrive on a schedule

The default rule is release within three months with identities masked, unless FERC approves otherwise ([18 CFR 35.28(g)(5)](https://www.law.cornell.edu/cfr/text/18/35.28)). Each market landed somewhere different.

| Market | Lag | Identity | Source |
|---|---|---|---|
| ERCOT | 60 days | Named resource | [16 TAC §25.506(c)](https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-506); [gridstatus](https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/ercot.py) |
| [[Midcontinent Independent System Operator\|MISO]] | 90 days | Randomized IDs | [Cleared offers guide](https://docs.misoenergy.org/marketreports/Day-Ahead%20Cleared%20Offers_Day-Ahead%20Cleared%20Offers%20Readers%20Guide.pdf) |
| [[Southwest Power Pool\|SPP]] | 90 days | Masked code | [SPP data guide v36](https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip) |
| [[California Independent System Operator\|CAISO]] | 90 days | Bid-level, public groups | [gridstatus constants](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso_constants.py) |
| NYISO | Three months | No names, trackable | [MST 6.3](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) |
| [[ISO New England\|ISO-NE]] | First day of the fourth month, so 93 to 123 days | No names, trackable | [Attachment D](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/attach_d/attachment_d.pdf) |
| [[PJM Interconnection\|PJM]] | Four months | Masked `unit_code` | [gridstatus pjm.py](https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/pjm.py) for inc and dec bids; this repo's PJM note for energy offers; [API guide](https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf) for the field |

ERCOT stands out. Its 60-day files show bids, status, ramps and [[State of Charge|state of charge]] by named resource ([Grid Status, Feb. 2026](https://blog.gridstatus.io/rtc-b-60-days-later-in-ercot/)). That is why so much public battery analysis is about Texas.

### One interval, several prices

One interval can carry an [[Ex-Ante Price|ex-ante price]], a preliminary [[Ex-Post Price|ex-post price]], a final price and a correction, and each operator stamps them differently.

| Operator | How versions appear |
|---|---|
| ERCOT | [[Security-Constrained Economic Dispatch\|SCED]] runs are not the settlement price. Settlement is a 15-minute point price. Corrections come as separate reports with original and corrected columns, and supplemental files can replace disclosures months later |
| MISO | Ex-ante and ex-post day-ahead prices, then preliminary and final real-time, with final "in three days following the market day" |
| PJM | Rows are versioned in place and selected with `row_is_current`. Settlements-verified prices sit in a separate feed |
| CAISO | A correction is "typically generated several days to two weeks after the trade date", and report versions are request parameters |
| ISO-NE | Preliminary and final are named in the URL or dataset |
| FERC EQR | Filings "may be revised, sometimes even years after" submission. Material refilings reach back up to 12 quarters |

Sources: [Grid Status LMP guide](https://docs.gridstatus.io/data-guides/lmp-dataset-overviews.md), [gridstatus ercot.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/ercot.py), [caiso.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso.py), [pjm.py](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/pjm.py), [PUDL EQR](https://catalystcoop-pudl.readthedocs.io/en/latest/data_sources/ferceqr.html), [Order 917](https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm).

So a [[Backtest|backtest]] must ask for each input as it stood at decision time. Formally, for operating time $t$ and cut-off $\tau$, with versions $v$ published at $p(v)$:

$$
x^{\text{as-of}}_{t}(\tau) = x_t^{(v^{*})}, \qquad v^{*} = \arg\max_{v}\,\{\,p(v) : p(v) \le \tau\,\}
$$

Grid Status exposes this as a query grammar ([Publish Time docs](https://docs.gridstatus.io/developers/concepts/publish-time.md)). For operating hour 2024-01-02 14:00 UTC, `latest_before:-1 day@10:30:00` with Central time returns the last forecast published by 10:30 Central on Jan. 1, the honest input for a day-ahead backtest. Plain `latest` returns the final revision and leaks hindsight. [[Yes Energy]] and [[Tyba]] also sell vintaged history ([DataSignals](https://www.yesenergy.com/products/datasignals); [Tyba](https://docs.tybaenergy.com/api/forecast.html)), and [[Data Vintage|revision history]] cannot be backfilled by anyone who did not collect it at the time.

### Time and identity break joins

Most production failures are boring. The 2026 gridstatus changelog is the best free record of them ([CHANGELOG](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md)).

| Trap | What happened | Rule |
|---|---|---|
| Day length | Nov. 1, 2026 has 25 hours, and PJM's hours 1 and 2 both show 1:00 a.m. local in EIA-930 **[computed]** | Key on UTC. Expect 23, 24 or 25 hours, so 276, 288 or 300 five-minute intervals |
| Fixed offsets | MISO runs on EST all year, so its label equals Central time only in summer | Read each feed's clock |
| Interval stamps | gridstatus had MISO real-time intervals and NYISO limiting constraints five minutes late; MISO labels each interval by its end | Validate stamps against a second dataset |
| Stale API results | PJM Data Miner can return a cached result set, so a pull could mix old and new after the Sept. 15, 2026 bus model update | Never trust `next` links |
| Retired nodes | gridstatus inner-merged on active PJM nodes, so retired nodes lost their history; a fix raised one hour from 11,681 to 13,018 nodes | Keep node effective dates |
| Sign flips | NYISO's raw [[Transmission Congestion\|congestion]] has the opposite sign, so hosted data flips it | Undo it before joining raw files |
| Plant IDs | 722 rows of the [[Plant Crosswalk\|EPA-EIA crosswalk]] have different IDs, such as EPA 7258 to EIA 7268 | Never assume `plant_id_epa` equals `plant_id_eia` |

FERC-714 is the worst case. PUDL calls it "plagued" by time zone and DST errors, and some respondents flip sign ([PUDL FERC-714](https://catalystcoop-pudl.readthedocs.io/en/latest/data_sources/ferc714.html)). The crosswalk figures come from this repo's federal data note, read from [PUDL's copy](https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/stable/core_epa__assn_eia_epacamd.parquet).

### Worked example 1: one hour at ERCOT's record

The identity every BA should satisfy is:

$$
D_{b,h} = NG_{b,h} - TI_{b,h}
$$

$D$ is demand, $NG$ net generation and $TI$ [[Total Interchange|total interchange]], all in MW for [[Balancing Authority|balancing authority]] $b$ and hour $h$, with exports positive. [[Net Load|Net load]], the demand left for dispatchable supply, is:

$$
NL_{b,h} = D_{b,h} - W_{b,h} - S_{b,h}
$$

$W$ and $S$ are wind and solar in MW. Both appear in the [EIA-930 balance file](https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_2026_Jul_Dec.csv). Here is row ERCO on July 22, 2026 **[computed]**.

| MW | Hour ending 6 p.m. | Hour ending 9 p.m. | Change |
|---|---:|---:|---:|
| Demand | 91,075 | 84,899 | -6,176 |
| Day-ahead forecast | 88,725 | 84,133 | |
| Net generation | 90,714 | 84,085 | -6,629 |
| Total interchange | -360 | -813 | -453 |
| Natural gas | 43,172 | 47,031 | +3,859 |
| Solar | 28,708 | 1,001 | -27,707 |
| Coal | 9,444 | 10,630 | +1,186 |
| Nuclear | 4,957 | 4,955 | -2 |
| Wind | 4,654 | 8,690 | +4,036 |
| Hydro plus other | 266 | 461 | +195 |
| Battery | -487 | 11,316 | +11,803 |
| **Net load** | **57,713** | **75,208** | **+17,495** |

Check 1, balance: 90,714 - (-360) = 91,074, within 1 MW of demand. Check 2, fuels: the rows sum to 90,714. Check 3, outside source: EIA publishes 91.1 GW ([EIA, Oct. 15, 2026](https://www.eia.gov/todayinenergy/detail.php?id=68305)), and Grid Status reports 91,308 MW and net load of 75,733 MW around 8 p.m. ([Grid Status, Aug. 3, 2026](https://blog.gridstatus.io/ercot-record-july-2026/)). I read the 233 MW gap as finer-interval data against an hourly integrated value, though the post does not state its interval.

The insight sits in the change column. Net load rose 17,495 MW in three hours. Batteries covered 67.5% of that ramp, gas 22.1%, coal 6.8%, imports 2.6% and hydro plus other 1.1% **[computed]**. Prices barely reacted: real-time tracked below day-ahead through the net load peak, and the day-ahead high was about $300/MWh under the Aug. 20, 2024 record day ([Grid Status](https://blog.gridstatus.io/ercot-record-july-2026/)). My reading is that batteries moved the tight hours later in the evening and absorbed much of them, so a load record no longer signals scarcity on its own.

### Worked example 2: what a forecast column really measures

Three measures, for $N$ hours with forecast $F$ and actual $D$ in MW:

$$
\mathrm{[[Mean Absolute Percentage Error|MAPE]]}_b = \frac{100}{N}\sum_{h}\frac{|F_{b,h}-D_{b,h}|}{D_{b,h}}, \qquad
\mathrm{Bias}_b = \frac{100}{N}\sum_{h}\frac{F_{b,h}-D_{b,h}}{D_{b,h}}, \qquad
\mathrm{Skill}_b = 1-\frac{\mathrm{MAPE}_b}{\mathrm{MAPE}_b^{\text{persist}}}
$$

Persistence uses the same hour yesterday as the forecast, so skill above zero means the forecast beats doing nothing. Published best practice is to benchmark against simple models for this reason ([Lago et al., 2021](https://doi.org/10.1016/j.apenergy.2021.116983)). For July 1 to Oct. 31, 2026, 2,952 hours **[computed]**:

| BA | MAPE, % | Bias, % | Persistence MAPE, % | Skill |
|---|---:|---:|---:|---:|
| ERCOT | 1.45 | +0.04 | 2.93 | 0.50 |
| MISO | 2.24 | +2.02 | 4.04 | 0.45 |
| NYISO | 2.53 | -1.55 | 6.75 | 0.62 |
| ISO-NE | 3.14 | -2.55 | 8.64 | 0.64 |
| PJM | 3.71 | -1.68 | 4.75 | 0.22 |
| SPP | 7.24 | +6.81 | 3.83 | **-0.89** |
| CAISO | 8.08 | -7.27 | 4.95 | **-0.63** |

Worked for ERCOT: skill is 1 - 1.45/2.93, about 0.5. SPP and CAISO lose to persistence. It is implausible that those operators forecast worse than yesterday's load, so the forecast and demand columns probably do not measure the same thing. Testing that across 16 months of files ([2025 H2](https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_2025_Jul_Dec.csv), [2026 H1](https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_2026_Jan_Jun.csv), [2026 H2](https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_2026_Jul_Dec.csv)) shows four different failures. ERCOT, NYISO, ISO-NE and Southern close the balance within rounding at the median hour.

| BA | Symptom | Test | Reading |
|---|---|---|---|
| MISO | Demand sits 1.89% under $NG - TI$, and the forecast sits 2.02% over demand | Forecast against $NG - TI$ has a bias of +0.09% and MAPE of 1.48% | The demand column is the odd one out by about 2%. A definition gap such as losses fits; I could not confirm it |
| PJM | Median gap of -2.61%, seasonal: about -3,500 MW in July to September, near zero in October | Using the sum of reported ties instead of total interchange cuts the gap to -0.78%, and it stays between -438 and -1,324 MW in all 16 months | The total interchange column drifts from PJM's own ties in summer |
| CAISO, demand | Forecast 9.13% off demand, Jan. 5 to Oct. 31, 2026 | Against demand minus storage charging the error is 2.72% | The demand column appears to include charging, which EIA's instructions say to exclude |
| CAISO, generation | Balance gap jumped from -168 MW to +8,362 MW at midday between Dec. 15 and 16, 2025 | Midday gas fell from 12,870 to 4,242 MW in one day, while demand, forecast and solar were flat | A dated break in the gas column. See below |
| SPP | Balance closes at a median of 0, yet the forecast runs 6.81% high | Bias was +4.5% to +16.1% in all 16 months, so it predates the April 2026 expansion. Changing the target does not help | Unexplained. Reported interchange also differs from ties by a mean 3,281 MW, median 140 MW, so a closed balance proves little |

CAISO's battery data is itself a trap. The [[Battery Energy Storage System|Battery Storage]] column is blank, and storage sits in Other Fuel Sources, at a median -6.7 GW at noon and +8.5 GW at 9 p.m. in April to June 2026 **[computed]**. I used the negative part of that column as the charging proxy. For Jan. 5 to Oct. 31, 2026, a regression of the balance gap on it gives a slope of 1.16, an intercept of about 1,030 MW and an $R^2$ of 0.93 **[computed]**. That fits a demand column carrying charging while net generation nets it out, so the gap is roughly the charging itself.

To size the gas break I compared the EIA-930 column with metered [EIA-923 gas](https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/stable/core_eia923__monthly_generation_fuel.parquet) at plants EIA assigns to CISO. The EIA-930 column ran 24% to 41% high from July to November 2025, and 8% to 25% low from January to June 2026 **[computed]**. EIA-923's 2026 rows cover 121 plants against 304 in final 2025 data, so the later shortfall is likely understated. My reading is that the gas column absorbed the difference before the break, which is why the balance closed, and stopped doing so on Dec. 16. Neither side of the break matches metered output. I found no EIA or CAISO notice of the change. EIA's known-issues path returned HTTP 403, so none of these readings is confirmed by the reporter.

The bad-row case makes the same point from the other side. [[Tennessee Valley Authority|TVA]]'s row for Sept. 11, hour 21 shows demand of 1,860,402 MW and net generation of 1,858,555 MW, with interchange of -1,842 MW. The identity closes to 5 MW **[computed]**, so a [[Balance Identity|balance check]] passes on garbage. Add a [[Anomalous Data Screening|range check]]. TVA has seven such rows in the window, three negative and four over 100,000 MW, and they lift its error from 2.41% to 7.96% and swing its bias from +1.24% to -4.52% **[computed]**. All seven adjusted values equal the day-ahead forecast exactly, as do 221 of 385 [[Imputed Demand|imputed demand]] rows across all BAs **[computed]**. EIA's imputation therefore appears to lean on the forecast in many cases, which would flatter accuracy tests run on the adjusted column. The academic baseline is older: Ruggles et al. found 2.2% of demand data missing and 0.5% negative or outlying as of Sept. 2019 ([Scientific Data, 2020](https://doi.org/10.1038/s41597-020-0483-x)). De Chalendar and Benson show a method that minimizes adjustments needed to satisfy energy conservation across the network ([Applied Energy, 2021](https://arxiv.org/abs/2103.05663)).

### Worked example 3: from federal forms to a spark spread

For a plant over period $T$ hours, with fuel burn $Q$ in [[Million British Thermal Units|MMBtu]], net generation $G$ in MWh, capacity $C$ in MW, fuel price $P_f$ in $/MMBtu and power price $P_e$ in $/MWh:

$$
HR = \frac{Q}{G}, \qquad CF = \frac{G}{C\,T}, \qquad SS = P_e - HR \cdot P_f, \qquad IHR = \frac{P_e}{P_f}
$$

$HR$ is [[Heat Rate|heat rate]] in MMBtu/MWh, $CF$ [[Capacity Factor|capacity factor]], $SS$ [[Spark Spread|spark spread]] in $/MWh and $IHR$ the market-[[Implied Heat Rate|implied heat rate]]. Inputs are PUDL's joined EIA-860 and EIA-923 data for 2025 ([generators file](https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/stable/out_eia__yearly_generators.parquet)). Market prices are annual averages from the [ERCOT IMM report, p.23](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf) and [PJM IMM report](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-vol1.pdf) **[computed]**.

| Step | Forney (ERCOT, plant 55480) | Hummel (PJM, plant 60368) |
|---|---:|---:|
| [[Installed Capacity Rating\|Nameplate]] / net summer MW | 1,894.2 / 1,770.0 | 1,194.4 / 1,085.7 |
| 2025 net generation, MWh | 9,979,672 | 8,228,527 |
| Fuel burn, MMBtu | 72,987,613 | 56,117,241 |
| Heat rate, MMBtu/MWh | 7.31 | 6.82 |
| Capacity factor, nameplate / net summer | 60.1% / 64.4% | 78.6% / 86.5% |
| Fuel price, $/MMBtu | 3.106 | 3.324 |
| Fuel cost, $/MWh | 22.72 | 22.67 |
| Power price, $/MWh | 36.94 systemwide | 50.70 day-ahead |
| Implied heat rate, MMBtu/MWh | 11.9 | 15.3 |
| Crude spread, $/MWh | 14.22 | 28.03 |
| Crude margin | $141.9M, about $75/kW-yr | $230.7M, about $193/kW-yr |

The two plants have nearly identical fuel cost per MWh, yet the PJM unit ran far harder. My reading is that power price explains most of that gap, but I did not check outages or basis. The spread is crude: a market average rather than a generation-weighted node price, with no variable O&M, starts, basis or capacity revenue. The fuel price is not the plant's own either. PUDL labels it "mixed" because costs at non-utility plants are protected and gaps are filled from state averages ([PUDL EIA-923](https://catalystcoop-pudl.readthedocs.io/en/latest/data_sources/eia923.html)).

The step that turns this into nodal analysis is the join. EIA-860 carries `rto_iso_lmp_node_id`, such as `frnypp_1_ccu` for Forney and `sunbury 500kv` for Hummel, but it was filled on only 17.9% of 2025 generator rows **[computed]**. The rest must be matched by name, location or a vendor's map, which is part of what vendors sell.

### Worked example 4: why constraint data is the edge

An LMP splits into energy, congestion and loss components, and congestion is the [[Shadow Price|shadow price]] of binding limits weighted by each node's [[Power Transfer Distribution Factor|distribution factor]]:

$$
LMP_n = \lambda + MCC_n + MLC_n, \qquad MCC_n = -\sum_{k} \mathrm{PTDF}_{n,k}\,\mu_k
$$

$\lambda$ is the [[System Energy Price|system energy price]], $\mathrm{PTDF}_{n,k}$ the flow on element $k$ per MW injected at node $n$ and withdrawn at the reference, and $\mu_k$ the shadow price in $/MWh of a binding limit. Sign conventions differ by operator, as the NYISO flip above shows. The [[Congestion Revenue|congestion rent]] on a line is $R_k = \mu_k f_k$, with flow $f_k$ in MW. Prices appear in every ISO's LMP feed, and shadow prices in its binding constraint feed. The full treatment is in [[Wholesale Power Market Design Field Guide]].

Take a toy system, which is illustrative and not market data. Plant A at node 1 costs $22.72/MWh, plant B at node 2 costs $40/MWh, load of 900 MW sits at node 2, and one line joins them **[computed]**.

| Line limit | A / B dispatch, MW | LMP node 1 / node 2 | $\mu$ | Rent per hour | Hourly cost |
|---:|---|---|---:|---:|---:|
| 600 MW | 600 / 300 | $22.72 / $40.00 | 17.28 | $10,368 | $25,632 |
| 700 MW | 700 / 200 | $22.72 / $40.00 | 17.28 | $12,096 | $23,904 |
| 1,000 MW | 900 / 0 | $22.72 / $22.72 | 0 | $0 | $20,448 |

With the node 1 reference, node 2's PTDF is -1, so $MCC_2 = 17.28$ and $LMP_2 = 22.72 + 17.28 = 40.00$. A 100 MW rating error leaves both prices unchanged but moves rent 16.7% and dispatch cost $1,728 an hour. Removing the constraint moves node 2 by $17.28. Errors on line ratings and outages therefore show up as sudden jumps at specific nodes instead of small smooth misses, which is why desks pay for outage and constraint data at speed.

### Worked example 5: one plant in three federal datasets

Each federal source measures something different, so agreement has to be engineered. This repo's federal data note reconciled Newark Energy Center (EIA plant 58079, PJM) for June 2026 from PUDL's [EQR](https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/ferceqr/core_ferceqr__transactions/2026q2.parquet), [CEMS](https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/stable/core_epacems__hourly_emissions.parquet) and EIA-923 files. I rechecked the ratios only.

| Source | Definition | MWh |
|---|---|---:|
| EQR | Settled day-ahead 189,502.0 plus real-time deviations 3,258.3 | 192,760.3 |
| EIA-923 | Net, reported | 191,588 |
| CEMS | Gross, from two units | 198,598 |

EQR over EIA-923 is 1.0061, and EIA-923 over CEMS is 0.9647. Value of $10,144,215 gives an average of $52.63/MWh. The usable method is to take hourly shape from CEMS and scale it to net:

$$
\hat{G}^{\text{net}}_{u,h} = \kappa_{p,m}\,G^{\text{gross}}_{u,h}, \qquad \kappa_{p,m} = \frac{G^{\text{EIA-923}}_{p,m}}{\sum_{u \in p}\sum_{h \in m} G^{\text{gross}}_{u,h}}
$$

$\kappa$ is a plant $p$, month $m$ factor. It was 0.9728 for Forney in 2025 and 0.93 for W. A. Parish, and stable within about 1.5 points by month on the plants tested. Timing matters as much as level. On ERCOT coal in July 2025, joining CEMS to EIA-930 on raw stamps gave a correlation of 0.915, and shifting CEMS one hour gave 0.986, because the two use different hour conventions. CEMS covers fuel-burning units only and arrives about two to three months after quarter end, so it behaves like a late meter read.

### Worked example 6: one quarter under Order 917

Once the new system is live, a Q1 filing runs as follows ([Order 917, ¶¶65, 88-90](https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm)).

| Date | Step |
|---|---|
| Mar. 31 | Quarter ends |
| June 30 | RTO issues its initial transaction data report |
| July 31 | Seller files |
| Sept. 30 | RTO issues its revised report |
| Oct. 31 | Any refiling is due |

Today Q1 is due April 30 ([¶58](https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm)). The first complete filing therefore moves three months later, and a near-final view arrives 214 days after quarter end **[computed]**. Sellers may file on a rolling basis inside the window, so some data can appear earlier ([¶67](https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm)), but FERC says a quarter should not be considered final until the window closes ([¶69](https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm)). Analysts gain standard RTO reporting and lose speed.

### The weather layer

Weather drives load, wind and solar forecasts, and US energy desks start from public models.

- [[Rapid Refresh Forecast System|RRFS]] is NOAA's new hourly 3 km North America model, running to 84 hours at 00, 06, 12 and 18 UTC and to 18 hours otherwise, with an ensemble (REFS) ([SCN 26-48](https://www.weather.gov/media/notification/pdf_2026/scn26-048_Updated_RRFS_and_REFS_Implementation.aaf.pdf)). It goes live on Nov. 3, 2026 at 12:00 UTC, when NAM, SREF, HREF, HiresW and NAM MOS end. The date slips to the next clear weekday if weather intervenes ([SCN 26-47](https://www.weather.gov/media/notification/pdf_2026/scn26-47_Updated_Retirement_of_NAM_SREF_HREF_HiresW_NAM_MOS_aac.pdf)). A parallel feed has run since Aug. 12, 2026.
- [[High-Resolution Rapid Refresh|HRRR]] survives, supplying two REFS members for CONUS and Alaska ([SCN 26-48, p.4](https://www.weather.gov/media/notification/pdf_2026/scn26-048_Updated_RRFS_and_REFS_Implementation.aaf.pdf)).
- NOAA made AI models operational on Dec. 17, 2025: [[Artificial Intelligence Global Forecast System|AIGFS]] and 31-member AIGEFS, both based on [[Google DeepMind]]'s GraphCast, and a 62-member hybrid [[Hybrid Global Ensemble Forecast System|HGEFS]] that adds the physics-based [[Global Forecast System|GEFS]] ([SCN 25-89](https://www.weather.gov/media/notification/pdf_2025/scn25-89_AIGFS_AIGEFS_and_HGEFS.pdf); [Lam et al., 2023](https://doi.org/10.1126/science.adi2336)).
- [[European Centre for Medium-Range Weather Forecasts|ECMWF]] publishes a subset of [[Integrated Forecasting System|IFS]] and [[Artificial Intelligence Forecasting System|AIFS]] free under CC-BY-4.0, with commercial use allowed. Since Oct. 20, 2026, IFS streams also come at 0.1° ([ECMWF](https://www.ecmwf.int/en/forecasts/datasets/open-data)).
- VCE RARE turns HRRR into hourly county-level wind and solar profiles under CC-BY-4.0 ([Catalyst, Oct. 2024](https://catalyst.coop/2024/10/22/vce-rare-pudl/)).

### The model layer

Two families answer different questions. Production cost models (PCMs) take the fleet and grid as given and simulate dispatch and prices. Capacity expansion models (CEMs) choose what to build. A [[Performance Credit Mechanism|PCM]]'s core is the problem in worked example 4 repeated for 8,760 hours with [[Security-Constrained Unit Commitment|unit commitment]]:

$$
\min_{g}\ \sum_{t}\sum_{i} c_i\,g_{i,t}
\quad \text{s.t.} \quad
\sum_i g_{i,t} = \sum_n d_{n,t}, \quad
|f_{k,t}(g,d)| \le \bar{f}_k, \quad
g_i^{\min} \le g_{i,t} \le g_i^{\max}
$$

$g$ is output in MW, $c$ marginal cost in $/MWh, $d$ load, $f$ line flow and $\bar{f}$ its limit. Each input maps to a layer above: costs to EIA-923 and Form 1, ramps and heat rates to CEMS, limits to outage and constraint data, load and renewables to weather.

| Tool | Type | Owner, license | Verified use |
|---|---|---|---|
| [[PROMOD]] | Nodal and zonal PCM | [[Hitachi Energy]], commercial | FERC and [[National Energy Technology Laboratory\|NETL]] contracts; 50+ years of ISO use [vendor] ([Hitachi](https://www.hitachienergy.com/products-and-solutions/energy-portfolio-management/market-analysis/promod)) |
| [[PLEXOS]] | Zonal and [[Nodal Model\|nodal simulation]] | [[Energy Exemplar]] ([[Blackstone]], Vista) | [[US Department of Energy\|DOE]]'s July 2025 reliability study ([DOE, p.17](https://www.energy.gov/sites/default/files/2025-07/DOE%20Final%20EO%20Report%20(FINAL%20JULY%207).pdf)) |
| AURORA | Market forecasting | Energy Exemplar | On PLEXOS Cloud since Dec. 2024 ([Energy Exemplar](https://www.energyexemplar.com/product-news/introducing-the-next-generation-of-aurora-on-plexos-cloud)) |
| [[EnCompass]], [[Enelytix]] | Planning; cloud nodal forecasts | Yes Energy | Bought Dec. 2023 and Apr. 2026 ([Yes Energy](https://www.yesenergy.com/news/yes-energy-acquires-enelytix)) |
| GenX | CEM | Open source; Princeton, MIT, NYU, Binghamton | 368 GitHub stars, Nov. 1, 2026 ([GenX](https://github.com/GenXProject/GenX.jl)) |
| [[PyPSA\|PyPSA-USA]] | CEM, PCM, power flow | Open source, MIT | Needs an EIA API key; 150 stars ([PyPSA-USA](https://github.com/PyPSA/pypsa-usa); [Tehranchi et al., 2024](https://doi.org/10.2139/ssrn.5029120)) |
| [[Regional Energy Deployment System\|ReEDS]] | CEM | [[National Laboratory of the Rockies]], open | Standard Scenarios, Cambium ([NLR](https://www.nlr.gov/analysis/reeds/)) |
| [[National Energy Modeling System\|NEMS]] | Integrated energy-economy | EIA, open source | Foundation of [[Annual Energy Outlook\|AEO2026]] ([AEO2026](https://www.eia.gov/outlooks/aeo/narrative/index.php)) |

Model output is a conditional statement. DOE's July 2025 study used a zonal, deterministic PLEXOS model of 23 subregions run over 12 weather years ([DOE, pp.17, 20](https://www.energy.gov/sites/default/files/2025-07/DOE%20Final%20EO%20Report%20(FINAL%20JULY%207).pdf)). Across 11 models of the same policy, Bistline et al. found 2030 power sector CO2 cuts from 47% to 83% below 2005 ([ERL, 2023](https://doi.org/10.1088/1748-9326/ad0d3b)). That spread is the honest size of structural uncertainty. PJM's planning manual still uses 8,760-hour [[Production Cost Model|production cost simulation]] in market-efficiency tests ([M14B](https://www.pjm.com/-/media/DotCom/documents/manuals/m14b.pdf)). I could not confirm which software each RTO runs today.

### A working sequence

1. Fix the geographic and time boundary, in UTC.
2. Pull prices and load from the operator or a vendor, and record publish times from day one.
3. Attach plants through EIA-860 node IDs, then by name and location.
4. Attach cost from EIA-923, CEMS and Form 1.
5. Attach weather as it was forecast, not as it happened.
6. Run or buy a model.
7. Backtest against ISO results and EQR prices, using as-of inputs.

For every series add four cheap tests: the balance identity, a range check, a row count per day, and one outside published number. Worked example 2 shows why the balance test alone is not enough.

### Mapping from EPTR

Turkey and the US make opposite bets. Turkey publishes less, sooner, in one place, and the US publishes more identity and price, later, in many places. The comparison below draws on this repo's EPTR baseline and federal notes, with legal sources in [RG 33168](https://www.resmigazete.gov.tr/eskiler/2026/02/20260214-5.htm) and [Decision 14968](https://www.resmigazete.gov.tr/eskiler/2026/10/20261020-12.pdf).

| Turkey | Closest US equivalent | What differs |
|---|---|---|
| EPTR, one operator, one account, a regulator-written list of 151 rows from 2027 | Seven operator portals, EIA, FERC, EPA | No common login, no list. Each form and tariff defines its own data |
| `eptr2`, 234 keys through one call | `gridstatus`, 527 per-dataset methods; hosted GridStatus.io for one-call access | This repo's aggregator note found no open US settlement calculators, CLI or open MCP server over ISO data ([gridstatus](https://github.com/gridstatus/gridstatus)) |
| PTF (`mcp`) | Day-ahead LMP | National against nodal |
| K.PTF against PTF | MISO ex-ante against ex-post day-ahead | Partial match |
| SMF (`smp`) | Real-time LMP | SMF has no location and is a stack lookup |
| GDDK | [[Price Correction\|Price correction]] ledgers | GDDK corrects settlement without rewriting the price. US prices themselves get revised, so storing one value per hour is wrong by design |
| KGÜP, EAK, D-1 by plant | None public before delivery. ERCOT's [[Construction and Operations Plan\|COP]] appears at D+60 with status and limits | This is Turkey's largest advantage |
| UEVM | CEMS (gross, late), ERCOT 60-day metered output, EQR by node | US analogues exist but arrive later or cover less |
| `rt-gen` by plant at D+1 | No public federal equivalent. Sensor networks fill this gap commercially | US analysts pay for what EPTR gives free |
| MMS outage messages | No federal feed by named plant. [[Generating Availability Data System\|GADS]] is confidential | Sensor vendors such as Yes Energy and [[Wood Mackenzie]] sell [[Proprietary Sensor Network\|real-time plant monitoring]] instead |
| Kısıt Maliyeti | Binding constraints and shadow prices | The US prices congestion in every LMP |
| Bilateral volume, no price | EQR gives seller, customer, node, volume and price | The US discloses more with a lag. Order 2001 says the lag is what limits competitive harm |
| Company-level matched volumes | EQR seller rows, published FTR positions | Turkey's 2027 list appears to drop organization-level wording |

## Who Matters

**Collectors.** [[Energy Information Administration|EIA]] runs the surveys, with 246 FTEs in FY2026 and FY2027 against 353 in FY2025 ([DOE FY2027, p.4](https://www.energy.gov/documents/doe-fy-2027-volume-2-eia)). By law its data and forecasts are independent of approval by any other federal officer ([EIA, Mar. 25, 2026](https://www.eia.gov/pressroom/releases/press585.php)). [[Federal Energy Regulatory Commission|FERC]] owns the [[Electric Quarterly Report|EQR]] and Forms 1 and 714, and in Oct. 2025 replaced its Office of Energy Policy and Innovation with an Office of Technical Reporting and Economics ([Order 916](https://www.govinfo.gov/content/pkg/FR-2026-02-02/html/2026-02033.htm)). [[Environmental Protection Agency|EPA]] runs [[Clean Air Markets Program Data|CAMPD]] and [[Emissions and Generation Resource Integrated Database|eGRID]]. [[National Oceanic and Atmospheric Administration|NOAA]] and [[European Centre for Medium-Range Weather Forecasts|ECMWF]] supply the weather. The [[National Laboratory of the Rockies]], formerly NREL, and Lawrence Berkeley publish models and the best public [[Data Center|data center]] estimates.

**Operators.** The seven [[Independent System Operator|ISOs]] and [[Regional Transmission Organization|RTOs]] publish the fastest data and set the terms. [[PJM Interconnection|PJM]] limits non-members to 6 data connections a minute, against 600 for members, and bars redistribution without at least Associate Membership ([PJM Data Miner](https://www.pjm.com/markets-and-operations/etools/data-miner-2)). [[Electric Reliability Council of Texas|ERCOT]]'s public layer is rich but sits outside FERC's transparency statute.

**Cleaners.** [[Catalyst Cooperative]], a worker cooperative, publishes [[Public Utility Data Liberation Project|PUDL]]. It reported 24,000 unique IPs on its buckets, 577 Data Viewer users and 8 TB distributed in 2025, with [[RMI]] and [[GridLab]] as sustainers ([Catalyst, Feb. 2026](https://catalyst.coop/2026/02/20/2025-pudl-annual-report/)). `gridstatus` is the maintained open multi-ISO client, BSD-3, at v0.37.0 since Oct. 23, 2026 ([PyPI](https://pypi.org/project/gridstatus/)). Its hosted sibling sells consistent schemas, archive and server-side filtering ([README](https://raw.githubusercontent.com/gridstatus/gridstatus/main/README.md)).

**Vendors.** Value sorts into five layers: sensors nobody else can see, curated vintaged history, forecasts, workflow, and reference prices.

| Company | Owner, latest confirmed | Core | Notes |
|---|---|---|---|
| [[S&P Global]] | Public company | [[S&P Global Commodity Insights\|Platts]], Market Intelligence, SNL Energy | FERC's largest energy data vendor by spend **[computed]** |
| [[Yes Energy]] | [Accel-KKR investment, Apr. 2022](https://www.yesenergy.com/news/yes-energy-announces-significant-investment-from-accel-kkr) | PowerSignals, DataSignals, Live Power sensors, [[EnCompass]], PowerCore, [[RTO Insider]] | Claims 90,000+ nodes and 175M+ rows a day [vendor] ([PowerSignals](https://www.yesenergy.com/products/power-signals); [DataSignals](https://www.yesenergy.com/products/datasignals)); offers an MCP connection ([Yes Energy AI](https://www.yesenergy.com/solutions/yes-energy-ai)) |
| [[Enverus]] | [Blackstone agreement, Aug. 6, 2025](https://www.blackstone.com/news/press/blackstone-announces-agreement-to-acquire-enverus/), terms undisclosed | Oil, gas and power data, 8,000 customers in 50 countries [vendor] | [[Genstar Capital\|Genstar]] now lists it as "Past" ([Genstar](https://www.gencap.com/portfolio/)), which implies the sale closed. Bought [Pearl Street](https://www.enverus.com/newsroom/undo-the-queue-enverus-acquires-pearl-street-technologies-to-solve-for-a-more-reliable-resilient-grid/) (Mar. 2025) and agreed to buy [SBS](https://www.enverus.com/newsroom/enverus-to-acquire-sbs-to-power-ai-driven-utility-planning-and-engineering/) (Mar. 2026) |
| [[Wood Mackenzie]] | Not checked | Lens, sensor monitoring | Federal records still show the seller as [[Genscape]], Inc., selling "Wood Mackenzie North America" ([USAspending](https://www.usaspending.gov/award/CONT_AWD_89603022P0034_8960_-NONE-_-NONE-/)) |
| [[Energy Exemplar]] | [Blackstone and Vista, May 2024](https://www.energyexemplar.com/blog/blackstone-and-vista-complete-energy-exemplar-acquisition) | [[PLEXOS]], AURORA | The two Auroras are unrelated |
| [[Hitachi Energy]] | Corporate | [[PROMOD]], [[Velocity Suite]], now also called Market Insights ([Hitachi](https://www.hitachienergy.com/products-and-solutions/energy-portfolio-management/market-intelligence-services/velocity-suite)) | Sold to FERC and [[National Energy Technology Laboratory\|NETL]] |
| [[Open Access Technology International\|OATI]] | Not checked | [[Electronic Tag\|e-Tag]] and [[Open Access Same-Time Information System\|OASIS]] systems | FERC pays it for e-Tag data, transmission service requests and [[Available Transfer Capability\|ATC]] reports |
| ICE, Argus | ICE public; Argus not checked | Traded and assessed prices | EIA and FERC both buy them |
| [[Ascend Analytics]] | Not confirmed | Price forecasts, SmartBidder | Optimizes 5.2 GW of batteries, about 4 GW in ERCOT, Sept. 2026 [vendor] ([Ascend](https://www.ascendanalytics.com/blog/ascend-analytics-surpasses-5-gw-of-battery-storage-assets-managed-with-smartbidder)) |
| [[Modo Energy]] | Not confirmed | Battery benchmarks, forecasts | [[Forward Capacity Auction\|FCA]]-authorised UK benchmark administrator ([Modo](https://modoenergy.com/product/benchmarks)); 36-month Business and Enterprise contracts ([pricing](https://modoenergy.com/pricing)) |
| [[Grid Status]] | Not confirmed | Hosted data, apps, analyst notes | Sold 10 seats to [[US Department of Energy\|DOE]]'s Office of Electricity |
| [[Aurora Energy Research]] | Not confirmed | Subscription analytics | Its Texas transmission study lists "Texans For Affordability Transmission" as client ([Aurora](https://auroraer.com/)) |
| [[Amperon]], [[Tyba]], [[LevelTen Energy\|LevelTen]], [[GridTracker]] | Not confirmed | Forecasts, storage bidding, [[Power Purchase Agreement\|PPA]] offers, queue data | Product claims in this repo's aggregator note |

### Who pays whom

| Payer | Payee | For | Size |
|---|---|---|---|
| Plants, utilities | Themselves, in labor | EIA electric surveys | $23.85M a year, 251,092 hours at $94.99 ([FR](https://www.federalregister.gov/documents/2025/08/28/2025-16450/agency-information-collection-proposed-extension)) |
| Sellers | Themselves, in labor | EQR | $30.26M a year, 293,760 hours at $103 ([Order 917](https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm)) |
| RTO members and load | RTOs | Portals and new EQR reports | Not sourced. RTO costs should end up in administrative charges, my inference |
| Taxpayers through FERC | S&P, Yes Energy, Wood Mackenzie, Hitachi, OATI, ICE | Market surveillance data | About $4.4M a year **[computed]** |
| Taxpayers through EIA funds | Enverus, Argus, Wood Mackenzie | Data the agency cannot collect itself | At least $1.25M a year **[computed]** |
| Taxpayers through [[Commodity Futures Trading Commission\|CFTC]] | S&P Platts, [[DTN]] | Commodity prices | About $289K and $280K a year **[computed]** |
| Foundations and funders | Catalyst | Open data | RMI, GridLab, Sloan, NSF POSE ([Catalyst](https://catalyst.coop/2026/02/20/2025-pudl-annual-report/)) |
| Asset owners | Optimizers and benchmarks | Dispatch, indices | Fees not public |

### Where incentives collide

Vendors sell against free data. Yes Energy writes that "raw ISO information has limits" ([Yes Energy, Apr. 2026](https://www.yesenergy.com/blog/yes-energy-data-vs.-traditional-nodal-power-market-data)). Open projects define themselves against vendors, and Catalyst says resold data is priced too high for many smaller stakeholders ([Catalyst](https://catalyst.coop/pudl/)). Neither is a neutral witness on build against buy.

Stacks are also vertically integrating. Yes Energy now spans news, data, forecasts, models and settlements, and calls itself one of the most [[Vertically Integrated Utility|vertically integrated]] platforms in power markets [vendor] ([Yes Energy, Apr. 2026](https://www.yesenergy.com/news/yes-energy-acquires-enelytix)). It says RTO Insider will keep "unbiased coverage" ([Yes Energy, Mar. 2025](https://www.yesenergy.com/news/yes-energy-acquires-rto-insider)), but readers should know who owns the outlet. If the Enverus deal closed, [[Blackstone]] funds hold stakes in both a leading simulation engine and a large data platform. I found no evidence the two are linked operationally.

Oversight depends on the overseen market's vendors. FERC's view of the market is partly a vendor product. I read that as a practical constraint, and I have no evidence of capture.

## Where the Money Is

**The pools that justify the data.** Data is bought because small informational gaps move large cash flows. US [[Transmission Congestion|congestion]] was about $17.1 billion in 2025 by [[Grid Strategies]]' scaled estimate, up from $12.3 billion in 2024 ([Grid Strategies, Sept. 2026](https://gridstrategiesllc.com/wp-content/uploads/Transmission-Congestion-for-2025-Final.pdf)). [[PJM Interconnection|PJM]] alone had $3.54 billion in the first half of 2026, up 179.9% ([PJM IMM Q2 2026](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf)), and [[Midcontinent Independent System Operator|MISO]] $2.2 billion of real-time congestion in 2025 ([MISO IMM](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf)). PJM virtual traders earned $58.1 million on [[Increment Offer|INCs]], $26.7 million on [[Decrement Bid|DECs]] and $77.2 million on [[Up-to Congestion Transaction|UTCs]] in H1 2026, before [[Uplift|uplift]] ([PJM IMM §3](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf)). Against those pools, a seven-figure data bill is small.

**The best public price list is federal procurement.** No major vendor publishes list prices on the pages this repo could read, and USAspending shows what government buyers paid. [[Federal Energy Regulatory Commission|FERC]]'s live contracts on Nov. 1, 2026 are below, annualized as obligated dollars over the period of performance **[computed]**.

| FERC contract | Obligated | Period | Per year |
|---|---:|---|---:|
| [S&P Global licenses](https://www.usaspending.gov/award/CONT_AWD_89603025P0004_8960_-NONE-_-NONE-/) | $2,313,181 | Mar. 2025 to Feb. 2027 | $1.16M |
| [Yes Energy market data](https://www.usaspending.gov/award/CONT_AWD_89603023P0018_8960_-NONE-_-NONE-/) | $2,364,147 | Jun. 2023 to Jun. 2027 | $591K |
| [Genscape, Wood Mackenzie North America](https://www.usaspending.gov/award/CONT_AWD_89603022P0034_8960_-NONE-_-NONE-/) | $2,620,621 | Oct. 2022 to Sep. 2027 | $524K |
| [S&P Capital IQ Pro and SNL Energy desktop](https://www.usaspending.gov/award/CONT_AWD_89603026C0001_8960_-NONE-_-NONE-/) | $475,410 | Apr. 2026 to Mar. 2027 | $476K |
| [Hitachi Velocity](https://www.usaspending.gov/award/CONT_AWD_89603026P0008_8960_-NONE-_-NONE-/) | $294,130 | Apr. 2026 to Mar. 2027 | $294K |
| [ICE WebICE](https://www.usaspending.gov/award/CONT_AWD_89603026P0001_8960_-NONE-_-NONE-/) | $158,427 | Dec. 2025 to Dec. 2026 | $159K |
| [OATI transmission service requests](https://www.usaspending.gov/award/CONT_AWD_89603024P0004_8960_-NONE-_-NONE-/) | $515,981 | Dec. 2023 to Dec. 2027 | $129K |
| [OATI e-Tag database](https://www.usaspending.gov/award/CONT_AWD_89603023P0009_8960_-NONE-_-NONE-/) | $330,068 | Mar. 2023 to Mar. 2027 | $83K |
| [Yes Energy Infrastructure Insights](https://www.usaspending.gov/award/CONT_AWD_89603025P0011_8960_-NONE-_-NONE-/) | $95,295 | May 2025 to May 2027 | $48K |
| 14 smaller energy data and tool contracts, including gas models and news | | | $920K |
| **23 contracts** | | | **About $4.38M** |

S&P takes 38.6% of that total across three contracts, [[Yes Energy]] 14.6% and [[Wood Mackenzie]] 12.0% **[computed]**. The tally is a floor. It covers prime awards under names I queried, and it leaves out the [[S&P Global Ratings|S&P ratings]] subscription and general IT. Awards may bundle support, and modifications change totals.

**Renewal steps are large.** These are spending steps at FERC, not clean price rises, because scope changes are invisible in the records **[computed]**.

| Product | Earlier rate | Later rate | Step |
|---|---:|---:|---:|
| [Yes Energy](https://www.usaspending.gov/award/CONT_AWD_89603018P0060_8960_-NONE-_-NONE-/) | $265K (2018-23) | $591K (2023-27) | +123% |
| S&P, consolidated | $646K, [Platts](https://www.usaspending.gov/award/CONT_AWD_89603023P0021_8960_-NONE-_-NONE-/) and [market data](https://www.usaspending.gov/award/CONT_AWD_89603023P0042_8960_-NONE-_-NONE-/) to Feb. 2025 | $1.16M from Mar. 2025 | +79% |
| S&P desktop | [$391K](https://www.usaspending.gov/award/CONT_AWD_89603021C0004_8960_-NONE-_-NONE-/) (2021-26) | $476K from Apr. 2026 | +22% |
| Hitachi Velocity | [$269K](https://www.usaspending.gov/award/CONT_AWD_89603021P0016_8960_-NONE-_-NONE-/) (2021-26) | $294K from Apr. 2026 | +9% |
| [[RTO Insider]] | [$34K](https://www.usaspending.gov/award/CONT_AWD_FERC17P0140_8960_-NONE-_-NONE-/) (2017-22) | [$142K](https://www.usaspending.gov/award/CONT_AWD_89603022P0025_8960_-NONE-_-NONE-/) (2022-25) | 4.2 times |

That the S&P contract consolidated the two earlier ones is my inference from matching end and start dates.

**Seat prices.** [[US Department of Energy|DOE]]'s three-license [[PLEXOS]] awards rose exactly 5% a year, [$154,000](https://www.usaspending.gov/award/CONT_AWD_89303020PFE000047_8900_-NONE-_-NONE-/), [$161,700](https://www.usaspending.gov/award/CONT_AWD_89303021PFE000064_8900_-NONE-_-NONE-/), [$169,785](https://www.usaspending.gov/award/CONT_AWD_89303022PFE000081_8900_-NONE-_-NONE-/), and included training and databases. A later award ran [$185,644](https://www.usaspending.gov/award/CONT_AWD_89303023PFE000105_8900_-NONE-_-NONE-/), or up to about $62,000 a seat. [[National Energy Technology Laboratory|NETL]] paid [$213,000 for five single-user licenses](https://www.usaspending.gov/award/CONT_AWD_89243320PFE000365_8900_-NONE-_-NONE-/), $42,600 each. FERC paid Hitachi $150,000 to $167,000 a year for [[PROMOD]] maintenance through [Mar. 2025](https://www.usaspending.gov/award/CONT_AWD_89603024P0013_8960_-NONE-_-NONE-/), and I found no live FERC PROMOD award on Nov. 1. DOE's Office of Electricity took [10 Grid Status licenses for $217,281 with options](https://www.usaspending.gov/award/CONT_AWD_89303026POE000009_8900_-NONE-_-NONE-/) to June 2029, about $6,200 a seat-year. A data seat and a modeling engine are different products, so the two prices are not like for like, but the award shows a low-priced entrant reaching a federal buyer.

**What a statistical agency buys.** [[Energy Information Administration|EIA]]-linked awards include [Enverus at $708,000](https://www.usaspending.gov/award/CONT_AWD_89303026PEI000119_8900_-NONE-_-NONE-/) for Dec. 2025 to Dec. 2026, whose [predecessor](https://www.usaspending.gov/award/CONT_AWD_89303022PEI000078_8900_-NONE-_-NONE-/) bought well-level oil and gas data, [Argus at about $395K a year](https://www.usaspending.gov/award/CONT_AWD_89303023PEI000102_8900_-NONE-_-NONE-/), and [Genscape at about $152K](https://www.usaspending.gov/award/CONT_AWD_89303026CEI000044_8900_-NONE-_-NONE-/). A market participant pays far less than the regulator for a narrower product: [[Western Area Power Administration|WAPA]]'s [PowerRT and PowerIQ subscription](https://www.usaspending.gov/award/CONT_AWD_89503025PWA000508_8900_-NONE-_-NONE-/) runs about $83K a year **[computed]**.

**Deals.** Prices are mostly undisclosed. [[Blackstone]] gave no terms for [[Enverus]] ([Blackstone](https://www.blackstone.com/news/press/blackstone-announces-agreement-to-acquire-enverus/)). Yes Energy made six acquisitions from Oct. 2023 to Apr. 2026: [[The C Three Group|C Three Group]], Anchor Power, [[TESLA Inc|TESLA Inc.]], [[Power Settlements]], RTO Insider and [[Enelytix]] ([Yes Energy news](https://www.yesenergy.com/news)). The buyer's risk is single-vendor dependence, and the seller's aim is to make switching costly.

**Open gaps.** Raw access is crowded at the paid end and held by one strong project at the free end. This repo's aggregator note finds the open space above the fetch layer: settlement and charge calculators, agent tooling over market data, an open as-of ledger of prices and corrections, and durable node identity. An as-of ledger needs continuous collection from day one. No market-size data supports these judgments.

## State of Play

### Federal data

| Item | Status | Source |
|---|---|---|
| [[Energy Information Administration\|EIA]] budget | $135.0M in FY2025 and FY2026; FY2027 request $135.37M | [DOE FY2027](https://www.energy.gov/documents/doe-fy-2027-volume-2-eia) |
| EIA staff | 353 FTEs in FY2025, 246 in FY2026 and FY2027, down 30.3% | Same |
| EIA cost mix | FY2027 salaries -$8.77M to $56.04M, support services +$8.77M to $68.55M, a shift to contractors | Same, pp.3-5 |
| EIA platform | FY2027 funds a full move to a new platform, which is the likeliest source of ID and file-layout changes, my reading | Same, p.2 |
| [[Annual Energy Outlook\|AEO2026]] | Published Apr. 8, 2026, 11 cases, "not a set of predictions". [[Load Growth\|Demand growth]] 0.9% to 1.6% a year to 2050; capacity up 50% to 90% | [EIA](https://www.eia.gov/pressroom/releases/press587.php) |
| [[Short-Term Energy Outlook\|STEO]] | Oct. 6; next Nov. 10 | [EIA](https://www.eia.gov/outlooks/steo/) |
| [[Electric Power Monthly]] | Oct. 23 with August data: [[Net Generation\|net generation]] +6.8% year on year, residential price +3.4%; next Nov. 24 | [EIA What's New](https://www.eia.gov/about/new/) |
| Electric Power Annual 2025 | Oct. 21: generation +2.7%, [[Sales to Ultimate Customers\|retail sales]] +2.6%, residential price +4.6%, 56,609 MW added and 5,114 MW retired in 2025 | Same |
| IEO | Page still shows IEO2023. FY2027 budget folds international analysis into other outlooks | [EIA](https://www.eia.gov/outlooks/ieo/); [DOE](https://www.energy.gov/documents/doe-fy-2027-volume-2-eia) |
| [[Data Center\|Data center]] pilots | Launched Mar. 25, 2026: 196 companies, voluntary. No results on EIA's press page through Nov. 1 | [EIA](https://www.eia.gov/pressroom/releases/press585.php); [press list](https://www.eia.gov/pressroom/releases.php) |
| [[State Level Generator Air Permit Inventory Report\|EIA-860S]] | Voluntary permit inventory, respondents raised from 56 to 150, "web-scraping first" | [FR, Jul. 21, 2026](https://www.federalregister.gov/documents/2026/07/21/2026-14660/agency-information-collection-extension) |
| [[Hourly and Daily Balancing Authority Operations Report\|EIA-930A]] | Five spinning-reserve questions added; EIA-63B dropped | [FR, Mar. 23, 2026](https://www.federalregister.gov/documents/2026/03/23/2026-05643/agency-information-collection-extension) |
| 2026 peaks | [[PJM Interconnection\|PJM]] 162.6 GW July 2, [[Electric Reliability Council of Texas\|ERCOT]] 91.1 GW July 22, [[Southwest Power Pool\|SPP]] 58.0 GW July 27, all records. [[Midcontinent Independent System Operator\|MISO]] 121.5 GW June 30, below 127.1 GW in 2011 | [EIA, Oct. 15, 2026](https://www.eia.gov/todayinenergy/detail.php?id=68305) |
| Fleet, end 2025 | Existing [[Installed Capacity Rating\|nameplate]]: gas 581 GW, coal 184, wind 160, solar 154, nuclear 104, hydro 102 **[computed]** | [PUDL](https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/stable/out_eia__yearly_generators.parquet) |

### FERC

[[FERC Order 917|Order 917]] was issued Mar. 19, 2026 and took effect May 26, 2026 ([Order 917, ¶383](https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm)). The [[Extensible Business Reporting Language|XBRL-CSV]] system does not exist yet. Data Dictionary v3.5 applies until it does ([¶118](https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm)). The compliance schedule awaits draft taxonomies, staff technical conferences and a further order ([¶36](https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm)). [[Federal Energy Regulatory Commission|FERC]]'s Aug. 14, 2026 regulatory agenda lists the docket, and no later Federal Register item on it appeared through Nov. 1 ([agenda](https://www.govinfo.gov/content/pkg/FR-2026-08-14/html/2026-16616.htm)).

**A deadline trap.** Order 917 rewrote the [[Frequency Regulation|regulation]], so [18 CFR 35.10b](https://www.law.cornell.edu/cfr/text/18/35.10b) now prints Q1 by July 31, Q2 by Oct. 31, Q3 by Jan. 31 and Q4 by April 30. But ¶64 says "we will not implement this change until the new XBRL-CSV system is operational." My reading is that the old calendar still governs, so Q3 2026 was due Oct. 31. That was a Saturday, and [18 CFR 385.2007](https://www.law.cornell.edu/cfr/text/18/385.2007) carries a weekend deadline forward, so Nov. 2 in practice. Check FERC's [Order 917 page](https://www.ferc.gov/order-917), which returned HTTP 403 here, before relying on this.

Fields already gone: since May 26, 2026, sellers no longer report transmission capacity reassignments, index price publishers or exchange and brokerage service ([FERC notice, May 8, 2026](https://www.govinfo.gov/content/pkg/FR-2026-05-08/html/2026-09191.htm)). The public view of who reports to price indices therefore ends. [[Public Utility Data Liberation Project|PUDL]]'s [[Price Index Developer|index publisher]] table already holds duplicate keys from 2023 onward ([PUDL](https://catalystcoop-pudl.readthedocs.io/en/latest/release_notes.html)).

[[Docket RM26-12|RM26-12]] would update Forms 1, 1-F, 2, 2-A, 6, 60, 3-Q and 6-Q ([FR, Jun. 24, 2026](https://www.federalregister.gov/documents/2026/06/24/2026-12712/revisions-to-financial-forms-reporting-and-filing-requirements)). A July 7 correction moved reply comments to Sept. 22, 2026 ([FR](https://www.govinfo.gov/content/pkg/FR-2026-07-07/html/2026-13726.htm)), so the comment cycle has closed.

### EPA and other federal feeds

- PUDL reported [[Environmental Protection Agency|EPA]]'s bulk [[Continuous Emissions Monitoring System|CEMS]] product "was not published as usual" in May 2026, with a belated Q1 update after that ([PUDL](https://catalystcoop-pudl.readthedocs.io/en/latest/release_notes.html)).
- The [[Greenhouse Gas Reporting Program]] proposal of Sept. 16, 2025 was not final in anything I found. The reporting year 2025 deadline has moved to Mar. 10, 2027 ([FR, Oct. 14, 2026](https://www.federalregister.gov/documents/2026/10/14/2026-20982/extending-the-reporting-deadline-under-the-greenhouse-gas-reporting-rule-for-reporting-year-2025-to)).
- [[Emissions and Generation Resource Integrated Database|eGRID]] still showed 2023 as its latest data on Sept. 21, 2026, per this repo's federal note ([EPA](https://www.epa.gov/egrid)).
- The 2025 funding lapse stopped [[Commodity Futures Trading Commission|CFTC]] [[Commitments of Traders Report|Commitments of Traders]] publication from Oct. 3, with catch-up from Nov. 19, 2025 ([CFTC](https://www.cftc.gov/MarketReports/CommitmentsofTraders/HistoricalSpecialAnnouncements/index.htm)). Weekly pipelines need to survive a multi-week gap and a burst.

### Market redesigns that broke series

| Date | Change | Effect on data |
|---|---|---|
| Dec. 5, 2025 | ERCOT [[Real-Time Co-Optimization\|RTC+B]] | Real-time load stopped including storage charging. The gap had been about 900 MW to 1 GW a day by Oct. 2025. `as_responsibility` split into `as_awards` and `as_capability` ([Grid Status](https://blog.gridstatus.io/rtc-b-60-days-later-in-ercot/)) |
| Dec. 16, 2025 | [[California Independent System Operator\|CAISO]] gas column in EIA-930 | Dated break, midday gas down 8.6 GW in a day **[computed]** |
| Apr. 1, 2026 | [[SPP Western Expansion\|SPP western expansion]] | EIA codes WACM and WAUW end Mar. 31, SWPW and BHBA start. WACM averaged 5,509 MW in Q1 against 3,045 MW for SWPW and 914 MW for BHBA from April to October, so this is not a rename **[computed]**; separate reference points by region ([Yes Energy](https://www.yesenergy.com/blog/faqs-about-early-market-impacts-of-spp-rtoe)) |
| May 1, 2026 | CAISO [[Extended Day-Ahead Market\|EDAM]] with [[PacifiCorp]] | Internal interties became transfer locations, and [[Locational Marginal Pricing\|LMP]] components changed ([Yes Energy](https://www.yesenergy.com/blog/faqs-about-early-market-impacts-of-caiso-edam-dame)) |
| Aug. 27, 2026 | ERCOT capped and uncapped prices | Columns renamed `Capped*` ([CHANGELOG](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md)) |
| Oct. 2026 | NYISO and MISO hosts | NYISO stopped updating files on mis.nyiso.com; MISO changed its API certificate chain ([CHANGELOG](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md)) |

### Open tools

- PUDL v2026.11.0 is drafted with [[Monthly Electric Generator Inventory|EIA-860M]] through September and [[Power Plant Operations Report|EIA-923]] through August. `pudl.duckdb` arrived in Sept. 2026, and SQLite is deprecated from Jan. 2027 ([PUDL](https://catalystcoop-pudl.readthedocs.io/en/latest/release_notes.html)).
- PUDL's [[Electric Quarterly Report|EQR]] covers 2013 onward as Parquet by quarter, refreshed by the 15th of Feb., May, Aug. and Nov., and old versions are overwritten ([Catalyst, Feb. 2026](https://catalyst.coop/2026/02/23/ferc-eqr-in-pudl/)).
- GitHub stars on Nov. 1, 2026: [[PyPSA]] 2,228, PUDL 612, [[Grid Status|gridstatus]] 452, GenX 368, [[Regional Energy Deployment System|ReEDS]] 176, PyPSA-USA 150 ([GitHub API](https://api.github.com/repos/gridstatus/gridstatus)).
- [[Open Energy Data Initiative|OEDI]] showed 2,883 datasets, 5 PB and 152.3 million downloads ([OEDI](https://data.openei.org/)).
- The former [[National Laboratory of the Rockies|NREL]] publishes as the National Laboratory of the Rockies at nlr.gov, and its GitHub organization is NatLabRockies ([NLR](https://www.nlr.gov/); [ReEDS](https://github.com/NatLabRockies/ReEDS-2.0)).

### What this guide could not confirm

The session's web search budget was exhausted, so checks used direct fetches and the Federal Register, USAspending, Crossref and OpenAlex services. Open items:

- Whether [[Blackstone]]'s [[Enverus]] purchase closed, or its price. [[Genstar Capital|Genstar]]'s "Past" status implies it did, but I found no closing announcement.
- The cause of any EIA-930 anomaly in worked example 2. Those are tests of my own, not statements from EIA or the BAs.
- FERC's staff guidance, the Order 917 technical conference date and FERC's Nov. and Dec. meeting dates, because ferc.gov returned 403.
- ERCOT, CAISO and NYISO operator documentation, which was unreachable, so those facts come from gridstatus code, regulations or other repo notes.
- Which production cost tool each [[Regional Transmission Organization|RTO]] runs today.
- List prices for any vendor, and commercial buyers' spending. USAspending shows government buyers only.
- Ownership of [[Ascend Analytics|Ascend]], Modo, Aurora, Grid Status and others.
- Independent verification of AI weather models for US load, wind or solar.
- A head-to-head study of [[PLEXOS]], [[PROMOD]] and open tools on one US system.

## Live Debates

### Is EIA stronger or weaker after the cuts?

**Weaker.** [[Annual Energy Outlook|AEO2025]] shrank to a short narrative, and staff losses were reported at over 100 people ([Latitude, Apr. 2025](https://www.latitudemedia.com/news/eia-long-awaited-annual-report-released-under-difficult-circumstances/)). [[US Department of Energy|DOE]]'s own table shows 353 FTEs falling to 246. The IEO has not been updated since 2023.

**Stronger.** Administrator [[Tristan Abbey]] says [[Energy Information Administration|EIA]] "is undergoing a period of decisive acceleration," and AEO2026 restored a full 11-case suite ([AEO2026](https://www.eia.gov/outlooks/aeo/narrative/index.php)). Peaks in [[Hourly and Daily Balancing Authority Operations Report|EIA-930]] reproduce EIA's published figures for [[PJM Interconnection|PJM]], [[Electric Reliability Council of Texas|ERCOT]], [[Southwest Power Pool|SPP]] and [[Midcontinent Independent System Operator|MISO]] **[computed]**.

**My read.** "Narrower but functioning." The budget explains how output recovered: the FY2027 request shifts $8.77 million to support services. The risk sits in unglamorous quality work that never shows in a release calendar. Worked example 2 suggests some of it is already undone, though those issues begin with what BAs report.

### Voluntary or mandatory data center reporting?

**Voluntary so far.** EIA's pilots are voluntary across three regions ([EIA](https://www.eia.gov/pressroom/releases/press585.php)). [[State Level Generator Air Permit Inventory Report|EIA-860S]] began as a mandatory emergency collection and moved to voluntary after feedback ([FR](https://www.govinfo.gov/content/pkg/FR-2026-07-21/html/2026-14660.htm)).

**The case for more.** EIA itself says backup generators are "inconsistently reported or omitted", leaving "significant data gaps", and cites 40 DOE [[Federal Power Act Section 202(c)|202(c)]] orders since Jan. 2025 against one in each of 2023 and 2024 ([same notice](https://www.govinfo.gov/content/pkg/FR-2026-07-21/html/2026-14660.htm)). The best public consumption estimate remains [[Lawrence Berkeley National Laboratory|LBNL]]'s 176 TWh for 2023 ([DOE](https://www.energy.gov/articles/doe-releases-new-report-evaluating-increase-electricity-demand-data-centers)).

**My read.** A design tension more than a mapped political fight. I found no primary statements from lawmakers, so treat this as incomplete.

### How much EQR detail is worth the burden?

**Filers.** EEI wanted changes to take effect no sooner than one year after the rule. ECC wanted to stop reporting five-minute [[Regional Transmission Organization|RTO]] data and negative sales. EPSA wanted zero and negative prices out. [[Bonneville Power Administration|BPA]] and IGS warned of cost and time. [[California Independent System Operator|CAISO]] said the NOPR's $25,000 five-year estimate for RTO reports was "likely off by an order of magnitude", and noted that its settlement timeline runs 24 months from a trading day ([Order 917, ¶¶29, 92, 96-97, 356](https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm)).

**[[Federal Energy Regulatory Commission|FERC]].** Aggregation "may hinder" oversight, and zero or negative prices "reflect valid market transactions". It put the added filer cost at $2.87 million a year ([Order 917](https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm)).

**Users.** Catalyst says the [[Electric Quarterly Report|EQR]] is underused because of access and quality barriers, not lack of value ([Catalyst](https://catalyst.coop/2026/02/23/ferc-eqr-in-pudl/)).

**My read.** FERC holds the better argument on granularity, since the Newark reconciliation only works because rows are settled by interval. The fight likely reopens at the technical conferences, since FERC left system design and API access to a later order.

### How much forecast load is real?

**High.** Utility forecasts compiled by [[Grid Strategies]] reached 166 GW of five-year peak growth, about 90 GW of it data centers ([Grid Strategies](https://gridstrategiesllc.com/project/load-growth-forecast/)).

**Skeptical.** The same report says analysts see not much more than 65 GW of data centers through 2030. The report is sponsored by the [[Connected Grid Initiative]], per this repo's demand note ([report](https://gridstrategiesllc.com/wp-content/uploads/Grid-Strategies-National-Load-Growth-Report-2025.pdf)).

**Federal baseline.** AEO2026 has 0.9% to 1.6% a year to 2050. [[Short-Term Energy Outlook|STEO]] implies about 2.2% in 2026 and 1.6% in 2027 **[computed]** from [Table 7a](https://www.eia.gov/outlooks/steo/tables/pdf/7atab.pdf).

**Observed.** ERCOT's peak rose 6.5% over its previous record, PJM's 1.3% and SPP's 3.5%, in the hottest summer on record nationally ([EIA](https://www.eia.gov/todayinenergy/detail.php?id=68305)). Weather and structural growth are mixed in those numbers.

**My read.** The dispute is mostly about what is counted: requests, contracted load or served energy. Peaks can only arbitrate over years. See [[Demand and Load Growth Field Guide]].

### Physics or AI weather models?

**AI.** [[National Oceanic and Atmospheric Administration|NOAA]] and [[European Centre for Medium-Range Weather Forecasts|ECMWF]] both run AI systems. Olivetti and Messori found data-driven models beat ECMWF's deterministic model on average 10 m wind and 2 m temperature and competed on extremes in most regions, with the best model varying by region, extreme and lead time ([GMD, 2024](https://doi.org/10.5194/gmd-17-7915-2024)).

**Physics.** AI forecasters "still rely on data from traditional models" ([Heatmap, Mar. 2025](https://heatmap.news/climate-tech/ai-weather-noaa-cuts)). NOAA's [[Artificial Intelligence Global Forecast System|AIGFS]] v1.1 was fine-tuned on four years of GDAS analysis ([SCN 26-68](https://www.weather.gov/media/notification/pdf_2026/scn26-68_AIGFS_v1.1.pdf)).

**Neither is clean.** AIGFS needed a fix for long-lead blurring. [[Rapid Refresh Forecast System|RRFS]] over-forecast freezing rain and under-forecast sleet, forcing a late change on Oct. 15, 2026 ([SCN 26-48](https://www.weather.gov/media/notification/pdf_2026/scn26-048_Updated_RRFS_and_REFS_Implementation.aaf.pdf)). [[Hybrid Global Ensemble Forecast System|HGEFS]] hedges with 31 members of each kind.

**My read.** Hybrid for now. The energy test is [[Hub-Height Wind Speed|hub-height wind]], ramps and cold-air events, while published skill is at 10 m. I found no independent energy-specific verification.

### Open or proprietary models in public decisions?

**Proprietary in practice.** DOE's July 2025 report used [[PLEXOS]], and FERC and DOE pay for commercial engines.

**Open is real.** EIA says [[National Energy Modeling System|NEMS]] "is open source" and fully documented, [[National Laboratory of the Rockies|NLR]] has opened [[Regional Energy Deployment System|ReEDS]], and [[PyPSA|PyPSA-USA]] and GenX are public ([AEO2026](https://www.eia.gov/outlooks/aeo/narrative/index.php)). Europe offers a hybrid sign in Open-TYNDP ([repo](https://github.com/Open-Energy-Transition/open-tyndp)).

**My read.** Licenses are the smaller issue. Input data is what a challenger cannot rebuild, and a closed input set makes an open solver hard to audit.

### Are production cost models still fit for price forecasting?

**Critics.** [[Ascend Analytics|Ascend]] says legacy models miss pricing dynamics and that decoupling weather from price "leads to inflated capture rates and asset valuations" [vendor] ([Ascend](https://www.ascendanalytics.com/blog/assessing-energy-resource-value-opportunity-cost-forecasting-framework-outperforms-traditional-cost-models)).

**Defenders.** PJM still builds market-efficiency tests on 8,760-hour simulations ([M14B](https://www.pjm.com/-/media/DotCom/documents/manuals/m14b.pdf)), and both PLEXOS and [[PROMOD]] market cloud scale.

**Test case.** On ERCOT's record day, real-time stayed below day-ahead through the [[Net Load|net load]] peak and pressure came as battery discharge fell off ([Grid Status](https://blog.gridstatus.io/ercot-record-july-2026/)). That outcome depends on battery bidding, which a cost-based stack does not capture by construction.

**My read.** PCMs remain the common language for regulators, while merchant valuation has moved to weather-synchronous and bid-behavior methods. Published comparisons are also weak: Lago et al. note that new price forecasting methods often use private data and are rarely benchmarked against simple models ([Applied Energy, 2021](https://doi.org/10.1016/j.apenergy.2021.116983)).

### Build on public data or buy?

**Buy.** [[Yes Energy]] argues do-it-yourself collection is slow and error-prone ([Yes Energy](https://www.yesenergy.com/blog/yes-energy-data-vs.-traditional-nodal-power-market-data)).

**Build.** [[Grid Status|gridstatus]] and [[Public Utility Data Liberation Project|PUDL]] now cover much of the ingestion layer free.

**Limits.** PJM bars redistribution without membership. gridstatus's 0.37.0 release alone lists fixes on ten operators or agencies ([CHANGELOG](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md)), which measures the maintenance burden. PUDL's 2026 notes fix a [[Western Area Power Administration|WAPA]] region swap in [[FERC Form 714|FERC-714]] and a bug that silently dropped generators changing status ([PUDL](https://catalystcoop-pudl.readthedocs.io/en/latest/release_notes.html)).

**My read.** Start with PUDL for plants and costs, EIA-930 for system shape and gridstatus for [[Independent System Operator|ISO]] prices. Pay only for what fails those: nodal history with vintages, constraints and outages at speed.

### Battery benchmarks: realized revenue or spreads?

**Modo.** Realized or calibrated-dispatch indices carry less [[Basis Risk|basis risk]] than spread proxies, under [[Forward Capacity Auction|FCA]] benchmark [[Frequency Regulation|regulation]] [vendor] ([Modo](https://modoenergy.com/product/index-licensing)).

**Why it matters.** ERCOT battery revenue fell from $193/kW-yr in 2023 to $28 in 2025 and $24 annualized through Aug. 16, 2026 ([Modo](https://modoenergy.com/research/en/ercot-bess-buildout-q3-2026)), so index design now affects contract settlement.

**Counterweight.** Ascend's 5.2 GW under optimization gives a rival its own realized view [vendor]. No public settlement data lets a third party audit either.

**My read.** Realized indices beat spreads for settlement, but who controls the sample matters as much as method. See [[Storage and Flexibility Field Guide]].

### Are federal data flows safe to depend on?

**Stress points.** The [[Continuous Emissions Monitoring System|CEMS]] bulk file missed in May 2026, [[Greenhouse Gas Reporting Program|GHGRP]] faces proposed cuts, the 2025 lapse stopped [[Commitments of Traders Report|COT]] reports, and Project 2025 called to "fully commercialize" NOAA forecasting ([Latitude, Feb. 2025](https://www.latitudemedia.com/news/could-trumps-attempt-to-take-down-noaa-impact-utilities/)).

**Resilience so far.** NOAA shipped RRFS, AIGFS and [[National Blend of Models|NBM]] 5.0 anyway, and ECMWF widened free access ([NCO](https://www.nco.ncep.noaa.gov/pmb/changes/)).

**My read.** Design pipelines for gaps. Survey data has held up. Unit-level and emissions feeds look more exposed, and EIA's platform migration is the next risk window.

## What Practitioners Watch

### Calendar

| Date | Event | Why it matters |
|---|---|---|
| Nov. 2, 2026 (Mon.) | Q3 [[Electric Quarterly Report\|EQR]], Oct. 31 rolled forward, my reading | Seller and contract data |
| Nov. 3, 12:00 UTC | [RRFS and REFS live, NAM family ends](https://www.weather.gov/media/notification/pdf_2026/scn26-47_Updated_Retirement_of_NAM_SREF_HREF_HiresW_NAM_MOS_aac.pdf); slips on a critical weather day | Weather pipelines break |
| Nov. 10 | [EIA STEO](https://www.eia.gov/outlooks/steo/) | Demand, gas and generation view |
| By Nov. 15 | [PUDL EQR refresh](https://catalyst.coop/2026/02/23/ferc-eqr-in-pudl/) | First free cut of newly filed data |
| November | [PUDL v2026.11.0](https://catalystcoop-pudl.readthedocs.io/en/latest/release_notes.html) | Monthly data update |
| About mid-Nov. | [[North American Electric Reliability Corporation\|NERC]] Winter Reliability Assessment, estimated; not posted on Nov. 1 per this repo's reliability note ([last year's](https://www.nerc.com/globalassets/our-work/assessments/nerc_wra_2025.pdf)) | Winter risk framing |
| Nov. 24 | [Electric Power Monthly](https://www.eia.gov/electricity/monthly/), [EIA-860M](https://www.eia.gov/electricity/data/eia860m/) | Build and retirement tracking |
| End Nov. | [EIA-923](https://www.eia.gov/electricity/data/eia923/), Sept. data | Fuel burn, stocks |
| Dec. 1 | [PJM Data Miner 26.12](https://www.pjm.com/markets-and-operations/etools/data-miner-2/data-miner-2-release-notes) | Four new feeds, five-minute [[Frequency Regulation\|regulation]] prices |
| Dec. 5 | [RTC+B anniversary](https://blog.gridstatus.io/rtc-b-60-days-later-in-ercot/) | Full-year comparisons possible |
| Dec. 9 to 15; Dec. 22 | [PJM 2029/30 auction](https://www.monitoringanalytics.com/reports/Reports/2026/IMM_Analysis_of_the_20282029_RPM_Base_Residual_Auction_Part_A_20261030.pdf) and [results](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.xlsx) | [[Long-Term Load Forecast\|Load forecast]] meets price |
| Jan. 2027 | [[Public Utility Data Liberation Project\|PUDL]] SQLite deprecation | Move to Parquet or DuckDB |
| Feb. 1, 2027 | Q4 EQR, Jan. 31 is a Sunday, my reading | Seller data |
| Mar. 10, 2027 | [GHGRP reporting year 2025](https://www.federalregister.gov/documents/2026/10/14/2026-20982/extending-the-reporting-deadline-under-the-greenhouse-gas-reporting-rule-for-reporting-year-2025-to) | Emissions data survival test |
| Apr. 19, 2027 | [[FERC Form 1\|Form 1]], Apr. 18 is a Sunday, my reading | [[Rate Base\|Rate base]] and cost |
| June 1, 2027 | [[FERC Form 714\|Form 714]] | Hourly demand and forecasts |
| June, Aug., Sept. 2027 | [[Annual Electric Generator Report\|EIA-860]] early release, [[Annual Electric Power Industry Report\|EIA-861]] early release, [[Power Plant Operations Report\|EIA-923]] final | Fleet, retail, fuel |
| Undated | [[FERC Order 917\|Order 917]] taxonomies, conference, order; [[Energy Information Administration\|EIA]] pilot results; AEO2027 | Schema rebuilds |

### Data by lag

| Lag | Data |
|---|---|
| Minutes | [[Independent System Operator\|ISO]] [[Locational Marginal Pricing\|LMPs]], load, fuel mix, constraints |
| Within an hour | [[Hourly and Daily Balancing Authority Operations Report\|EIA-930]] same-day files |
| Next morning | EIA-930 daily files by 7:00 a.m. ET |
| Two days | [[Electric Reliability Council of Texas\|ERCOT]] aggregate disclosures, about 3 to 4 a.m. Central ([gridstatus](https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/ercot_api/ercot_api.py)) |
| Days to two weeks | [[California Independent System Operator\|CAISO]] price corrections |
| Biweekly | ICE hub data through EIA |
| 60 days | ERCOT [[Security-Constrained Economic Dispatch\|SCED]] and [[Day-Ahead Market\|DAM]] disclosures |
| About two months | EIA-923 monthly, [[Electric Power Monthly]] |
| 90 days to four months | [[Masked Offer Data\|Masked offers]] outside ERCOT |
| Quarterly | EQR, [[Continuous Emissions Monitoring System\|CEMS]], EIA [[Energy Security\|energy security]] data ([EIA](https://www.eia.gov/pressroom/releases/press588.php)) |
| 9 to 10 months after year end | Final EIA-860, 923 and 861 |

### Indicators with current readings

| Indicator | Reading | Source |
|---|---|---|
| Day-ahead error baseline | ERCOT 1.45%, [[Midcontinent Independent System Operator\|MISO]] 2.24%, NYISO 2.53%, [[ISO New England\|ISO-NE]] 3.14%, [[PJM Interconnection\|PJM]] 3.71%, July to Oct. 2026 | **[computed]** |
| Forecast at peak | PJM 164,450 against 162,648 MW, 1.1% high; ERCOT 2.6% low | **[computed]** |
| ERCOT [[Net Load\|net load]] | 75,208 MW hourly, July 22 | **[computed]** |
| ERCOT battery discharge | 11,928 MW hourly, Sept. 2, [[Hour-Ending Convention\|hour ending]] 8 p.m. | **[computed]** |
| [[Net Load Ramp\|Evening ramp]] supplied by batteries | 67.5% on July 22 | **[computed]** |
| ERCOT storage fleet | 18.7 GW and 33.4 GWh at end Sept. 2026 | [Modo](https://modoenergy.com/research/en/ercot-bess-buildout-q3-2026) |
| ERCOT battery revenue | $24/kW-yr annualized through Aug. 16, 2026 | [Modo](https://modoenergy.com/research/en/ercot-bess-buildout-q3-2026) |
| CAISO demand-column gap | Midday gap about 9.2 GW, Jan. 2026 **[computed]** | EIA-930 |
| [[Power Purchase Agreement\|PPA]] offers | [[LevelTen Energy\|LevelTen]] Q3 2026 core-market P25 solar $64.23/MWh, offers and not closed deals | [LevelTen](https://www.leveltenenergy.com/post/levelten-north-american-ppa-price-index-q3-2026) |

Three more are worth building. [[Monthly Electric Generator Inventory|EIA-860M]] planned dates tend to show a project slipping before anything else public. EIA-930A spinning-reserve answers, once published, will show hours below target ([FR](https://www.federalregister.gov/documents/2026/03/23/2026-05643/agency-information-collection-extension)). CEMS-derived operating characteristics show how units ramp in practice ([PUDL](https://catalystcoop-pudl.readthedocs.io/en/latest/release_notes.html)).

In the next 30 days the highest-value check is operational: confirm no production job reads NAM, SREF or HREF, and compare [[Rapid Refresh Forecast System|RRFS]] with the old feeds. The first winter test of its ice forecasts comes right after a late post-processing change.

### Change-watch sources

- [NWS Service Change Notices](https://www.weather.gov/notification/) and the [NCEP change log](https://www.nco.ncep.noaa.gov/pmb/changes/)
- [PJM Data Miner release notes](https://www.pjm.com/markets-and-operations/etools/data-miner-2/data-miner-2-release-notes)
- [PUDL release notes](https://catalystcoop-pudl.readthedocs.io/en/latest/release_notes.html), a public early warning log for federal data problems
- [gridstatus CHANGELOG](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md), which dates every convention that broke
- [Federal Register notices for EIA](https://www.federalregister.gov/agencies/energy-information-administration), which reveal survey changes months ahead
- [[Federal Energy Regulatory Commission|FERC]]'s [Order 917 page](https://www.ferc.gov/order-917), named in the [May 8, 2026 notice](https://www.govinfo.gov/content/pkg/FR-2026-05-08/html/2026-09191.htm)

## Common Misconceptions

**Data handling**

1. **"Raw [[Hourly and Daily Balancing Authority Operations Report|EIA-930]] is usable as is."** [[Tennessee Valley Authority|TVA]]'s raw demand reads 1.86 million MW on one row. Use adjusted columns and your own range checks **[computed]**.
2. **"If the balance closes, the row is right."** TVA's bad row closes to 5 MW, and [[Southwest Power Pool|SPP]] closes at a median of zero with interchange that disagrees with its ties **[computed]**.
3. **"The forecast column shows [[Forecast Skill Score|forecast skill]]."** At SPP and [[California Independent System Operator|CAISO]] it loses to persistence, because forecast and demand are not defined alike **[computed]**.
4. **"The [[Battery Energy Storage System|Battery Storage]] column holds the batteries."** It is blank for CAISO, whose storage sits in Other Fuel Sources **[computed]**.
5. **"[[Electric Reliability Council of Texas|ERCOT]] load is one continuous series."** Real-time load included storage charging before Dec. 5, 2025 and does not after. Summing a fuel mix with negative storage also misleads ([Grid Status](https://blog.gridstatus.io/rtc-b-60-days-later-in-ercot/)).
6. **"BA codes are stable."** WACM and WAUW ended on Mar. 31, 2026, and the new codes do not simply rename them. [[Energy Information Administration|EIA]]'s notice says 63 BAs. The current file has 60, of which 7 report no demand: AVRN, DEAA, GRID, GWA, SEPA, SIKE and YAD **[computed]**.
7. **"A zero in ERCOT's 60-day AS offers means zero."** One resource and timestamp can have three rows, one for each offer bucket, and zeros act like nulls ([Grid Status](https://blog.gridstatus.io/rtc-b-60-days-later-in-ercot/)).
8. **"[[Power Plant Operations Report|EIA-923]] generator data is complete."** Generator-level generation covers about 55% of reported MWh. `generation_fuel` is complete but coarser ([PUDL](https://catalystcoop-pudl.readthedocs.io/en/latest/data_sources/eia923.html)).
9. **"A null fuel cost can be averaged."** Delivered cost at non-utility plants is protected, and a plain sum turns nulls into $0 ([PUDL](https://catalystcoop-pudl.readthedocs.io/en/latest/data_sources/eia923.html)).
10. **"Capacity means one thing."** Forney's [[Capacity Factor|capacity factor]] is 60.1% on [[Installed Capacity Rating|nameplate]] and 64.4% on net summer **[computed]**.
11. **"Cleaned data is clean."** [[Public Utility Data Liberation Project|PUDL]] flags 32 plants more than 5 km outside their reported state and 204 outside their county, not yet fixed ([PUDL](https://catalystcoop-pudl.readthedocs.io/en/latest/release_notes.html)). Pin a version.

**Coverage**

12. **"The [[Electric Quarterly Report|EQR]] is the whole market."** ERCOT, Alaska, Hawaii and small non-public sellers are out, and rows can be negative ([PUDL EQR](https://catalystcoop-pudl.readthedocs.io/en/latest/data_sources/ferceqr.html)).
13. **"[[FERC Form 1|Form 1]] covers all utilities."** Municipals and federal agencies do not file. PUDL added [[Rural Utilities Service|USDA RUS]] Forms 7 and 12 in 2026 to reach rural utilities ([PUDL](https://catalystcoop-pudl.readthedocs.io/en/latest/release_notes.html)).
14. **"[[Annual Electric Generator Report|EIA-860]] captures backup generation."** EIA says many units are inconsistently reported or omitted ([FR](https://www.govinfo.gov/content/pkg/FR-2026-07-21/html/2026-14660.htm)).
15. **"Public means redistributable."** [[PJM Interconnection|PJM]] prohibits redistribution of Data Miner data without membership ([PJM](https://www.pjm.com/markets-and-operations/etools/data-miner-2)).
16. **"A system price fits a plant."** ERCOT's West zone averaged $41.59 against $36.94 systemwide in 2025 ([ERCOT IMM, p.23](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf)).

**Interpretation**

17. **"[[Peak Demand|Peak load]] is peak stress."** ERCOT's record hour had batteries charging **[computed]**.
18. **"The [[Annual Energy Outlook|AEO]] is a forecast."** EIA calls it "not a set of predictions" and labels its base a [[Counterfactual Baseline]] ([AEO2026](https://www.eia.gov/outlooks/aeo/narrative/index.php)).
19. **"A model run is an observation."** [[US Department of Energy|DOE]]'s [[PLEXOS]] study was deterministic and zonal, so results are conditional on inputs ([DOE](https://www.energy.gov/sites/default/files/2025-07/DOE%20Final%20EO%20Report%20(FINAL%20JULY%207).pdf)).
20. **"The printed CFR tells you the EQR deadline."** [[FERC Order 917|Order 917]] says the new dates wait for the new system ([¶64](https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm)).

**Names**

21. **Two Auroras.** AURORA is [[Energy Exemplar]]'s model, and [[Aurora Energy Research]] is a separate consultancy ([Energy Exemplar](https://www.energyexemplar.com/about-us)).
22. **TESLA, Inc.,** the load forecaster [[Yes Energy]] bought, is not the carmaker ([Yes Energy](https://www.yesenergy.com/news/yes-energy-acquires-tesla-inc)).
23. **"Open Energy Data" means at least two things:** DOE's [[Open Energy Data Initiative|OEDI]] archive and Catalyst's training program ([OEDI](https://data.openei.org/); [Catalyst](https://catalyst.coop/2024/10/17/announcing-open-energy-data-for-all/)).
24. **Stale pipelines.** [[National Laboratory of the Rockies|NREL]]-era URLs fail where nlr.gov works, and NAM-based jobs end on Nov. 3, 2026.

## Go Deeper

For how each EPTR transparency dataset maps to US operator, federal and paid sources (exact, approximate or absent), see [[US Market Data Systems Field Guide]].

1. [PUDL data dictionary and release notes](https://catalystcoop-pudl.readthedocs.io/en/latest/release_notes.html). The fastest way to learn what is wrong with federal energy data.
2. [gridstatus CHANGELOG](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md). A dated catalogue of how seven markets break a client.
3. [EIA-930 instructions](https://www.eia.gov/survey/form/eia_930/instructions.pdf). Ten pages that define every column in the [[Hourly Electric Grid Monitor|Grid Monitor]].
4. [Order 917](https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm). The filers' objections explain how the [[Electric Quarterly Report|EQR]] works in practice.
5. [Grid Status LMP guide](https://docs.gridstatus.io/data-guides/lmp-dataset-overviews.md) and [Publish Time concept](https://docs.gridstatus.io/developers/concepts/publish-time.md). The clearest public description of runs and vintages.
6. [Ruggles et al., 2020](https://doi.org/10.1038/s41597-020-0483-x) and [de Chalendar and Benson, 2021](https://arxiv.org/abs/2103.05663). How to screen, impute and reconcile [[Hourly and Daily Balancing Authority Operations Report|EIA-930]].
7. [Lago et al., 2021](https://doi.org/10.1016/j.apenergy.2021.116983). What a credible price forecast [[Backtest|backtest]] requires.
8. [DOE FY2027 EIA justification](https://www.energy.gov/documents/doe-fy-2027-volume-2-eia). Seven pages on where the agency's money and staff are going.
9. [USAspending](https://www.usaspending.gov/). The only public price list for this industry.

## Sources

Page numbers are PDF page indices. Search was unavailable, so checks used direct fetches. [[Federal Energy Regulatory Commission|FERC]]'s [Order 917 page](https://www.ferc.gov/order-917) and ercot.com returned HTTP 403, and [[California Independent System Operator|CAISO]] and NYISO sites were unreachable in the underlying research. Vendor pages are treated as claims. Items cited from this repo's notes were not all re-read at source.

Statutes, rules and orders

1. [[Federal Power Act Section 220|16 USC 824t]], Federal Power Act section 220. https://www.law.cornell.edu/uscode/text/16/824t
2. [[18 CFR 35.28]]. https://www.law.cornell.edu/cfr/text/18/35.28
3. [[18 CFR 35.10b]]. https://www.law.cornell.edu/cfr/text/18/35.10b
4. 18 CFR 141.1. https://www.law.cornell.edu/cfr/text/18/141.1
5. 18 CFR 385.2007. https://www.law.cornell.edu/cfr/text/18/385.2007
6. 16 TAC §25.506. https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-506
7. [[FERC Order 2001]], 2002. https://www.govinfo.gov/content/pkg/FR-2002-05-08/html/02-10806.htm
8. [[FERC Order 719]], 2008. https://www.govinfo.gov/content/pkg/FR-2008-10-28/html/E8-25246.htm
9. [[FERC Order 760]], 2012. https://www.govinfo.gov/content/pkg/FR-2012-05-07/html/2012-9847.htm
10. [[FERC Order 916]], 2026. https://www.govinfo.gov/content/pkg/FR-2026-02-02/html/2026-02033.htm
11. [[FERC Order 917]], 194 FERC ¶ 61,195, 2026. https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm
12. FERC notice on Order 917 implementation, May 8, 2026. https://www.govinfo.gov/content/pkg/FR-2026-05-08/html/2026-09191.htm
13. FERC Order 917 web page, not readable here. https://www.ferc.gov/order-917
14. FERC regulatory agenda, Aug. 14, 2026. https://www.govinfo.gov/content/pkg/FR-2026-08-14/html/2026-16616.htm
15. [[Docket RM26-12|RM26-12]] proposed rule, June 24, 2026. https://www.federalregister.gov/documents/2026/06/24/2026-12712/revisions-to-financial-forms-reporting-and-filing-requirements
16. RM26-12 correction, July 7, 2026. https://www.govinfo.gov/content/pkg/FR-2026-07-07/html/2026-13726.htm
17. [[Environmental Protection Agency|EPA]] [[Greenhouse Gas Reporting Program|GHGRP]] deadline extension, Oct. 14, 2026. https://www.federalregister.gov/documents/2026/10/14/2026-20982/extending-the-reporting-deadline-under-the-greenhouse-gas-reporting-rule-for-reporting-year-2025-to
18. NYISO Market Services Tariff. https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf
19. [[ISO New England|ISO-NE]] Tariff Attachment D. https://www.iso-ne.com/static-assets/documents/regulatory/tariff/attach_d/attachment_d.pdf
20. Resmî Gazete 33168. https://www.resmigazete.gov.tr/eskiler/2026/02/20260214-5.htm
21. [[Energy Market Regulatory Authority of Turkey|EPDK]] Decision 14968. https://www.resmigazete.gov.tr/eskiler/2026/10/20261020-12.pdf

[[Energy Information Administration|EIA]] and [[US Department of Energy|DOE]]

22. EIA information collection notice, Aug. 28, 2025. https://www.federalregister.gov/documents/2025/08/28/2025-16450/agency-information-collection-proposed-extension
23. EIA information collection notice, Mar. 23, 2026. https://www.federalregister.gov/documents/2026/03/23/2026-05643/agency-information-collection-extension
24. [[State Level Generator Air Permit Inventory Report|EIA-860S]] notice, July 21, 2026, Federal Register page. https://www.federalregister.gov/documents/2026/07/21/2026-14660/agency-information-collection-extension
25. EIA-860S notice, govinfo text. https://www.govinfo.gov/content/pkg/FR-2026-07-21/html/2026-14660.htm
26. Federal Register, EIA documents. https://www.federalregister.gov/agencies/energy-information-administration
27. DOE, FY2027 Congressional Justification, EIA. https://www.energy.gov/documents/doe-fy-2027-volume-2-eia
28. [[Hourly and Daily Balancing Authority Operations Report|EIA-930]] instructions. https://www.eia.gov/survey/form/eia_930/instructions.pdf
29. EIA-930 balance file, July to Dec. 2026. https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_2026_Jul_Dec.csv
30. EIA-930 balance file, Jan. to June 2026. https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_2026_Jan_Jun.csv
31. EIA-930 balance file, July to Dec. 2025. https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_2025_Jul_Dec.csv
32. [[Annual Electric Generator Report|EIA-860]]. https://www.eia.gov/electricity/data/eia860/
33. [[Monthly Electric Generator Inventory|EIA-860M]]. https://www.eia.gov/electricity/data/eia860m/
34. [[Annual Electric Power Industry Report|EIA-861]]. https://www.eia.gov/electricity/data/eia861/
35. [[Power Plant Operations Report|EIA-923]]. https://www.eia.gov/electricity/data/eia923/
36. EIA wholesale data. https://www.eia.gov/electricity/wholesale/
37. EIA What's New, read Nov. 1, 2026. https://www.eia.gov/about/new/
38. EIA API documentation. https://www.eia.gov/opendata/documentation.php
39. EIA, press release list. https://www.eia.gov/pressroom/releases.php
40. EIA, [[Data Center|data center]] pilots, Mar. 25, 2026. https://www.eia.gov/pressroom/releases/press585.php
41. EIA, [[Annual Energy Outlook|AEO2026]] release, Apr. 8, 2026. https://www.eia.gov/pressroom/releases/press587.php
42. EIA, [[Energy Security|energy security]] datasets, May 2026. https://www.eia.gov/pressroom/releases/press588.php
43. EIA, AEO2026 narrative. https://www.eia.gov/outlooks/aeo/narrative/index.php
44. EIA, [[Short-Term Energy Outlook|STEO]]. https://www.eia.gov/outlooks/steo/
45. EIA, STEO Table 7a. https://www.eia.gov/outlooks/steo/tables/pdf/7atab.pdf
46. EIA, [[Electric Power Monthly]]. https://www.eia.gov/electricity/monthly/
47. EIA, International Energy Outlook. https://www.eia.gov/outlooks/ieo/
48. EIA, Today in Energy, Oct. 15, 2026. https://www.eia.gov/todayinenergy/detail.php?id=68305
49. DOE, Report on Strengthening US Grid Reliability, July 2025. https://www.energy.gov/sites/default/files/2025-07/DOE%20Final%20EO%20Report%20(FINAL%20JULY%207).pdf
50. DOE, [[Lawrence Berkeley National Laboratory|LBNL]] data center report release. https://www.energy.gov/articles/doe-releases-new-report-evaluating-increase-electricity-demand-data-centers
51. EPA [[Emissions and Generation Resource Integrated Database|eGRID]]. https://www.epa.gov/egrid
52. [[Commitments of Traders Report|CFTC COT]] special announcements. https://www.cftc.gov/MarketReports/CommitmentsofTraders/HistoricalSpecialAnnouncements/index.htm

Federal procurement records, read Nov. 1, 2026

53. Portal. https://www.usaspending.gov/
54. FERC, [[S&P Global]] licenses. https://www.usaspending.gov/award/CONT_AWD_89603025P0004_8960_-NONE-_-NONE-/
55. FERC, [[Yes Energy]], 2023-27. https://www.usaspending.gov/award/CONT_AWD_89603023P0018_8960_-NONE-_-NONE-/
56. FERC, Yes Energy, 2018-23. https://www.usaspending.gov/award/CONT_AWD_89603018P0060_8960_-NONE-_-NONE-/
57. FERC, Yes Energy Infrastructure Insights. https://www.usaspending.gov/award/CONT_AWD_89603025P0011_8960_-NONE-_-NONE-/
58. FERC, [[Genscape]]. https://www.usaspending.gov/award/CONT_AWD_89603022P0034_8960_-NONE-_-NONE-/
59. FERC, S&P Capital IQ Pro and SNL Energy. https://www.usaspending.gov/award/CONT_AWD_89603026C0001_8960_-NONE-_-NONE-/
60. FERC, S&P Market Intelligence desktop. https://www.usaspending.gov/award/CONT_AWD_89603021C0004_8960_-NONE-_-NONE-/
61. FERC, [[S&P Global Commodity Insights|S&P Platts]]. https://www.usaspending.gov/award/CONT_AWD_89603023P0021_8960_-NONE-_-NONE-/
62. FERC, S&P market data. https://www.usaspending.gov/award/CONT_AWD_89603023P0042_8960_-NONE-_-NONE-/
63. FERC, Hitachi Velocity, 2026. https://www.usaspending.gov/award/CONT_AWD_89603026P0008_8960_-NONE-_-NONE-/
64. FERC, Hitachi Velocity, 2021-26. https://www.usaspending.gov/award/CONT_AWD_89603021P0016_8960_-NONE-_-NONE-/
65. FERC, Hitachi [[PROMOD]] maintenance. https://www.usaspending.gov/award/CONT_AWD_89603024P0013_8960_-NONE-_-NONE-/
66. FERC, ICE WebICE. https://www.usaspending.gov/award/CONT_AWD_89603026P0001_8960_-NONE-_-NONE-/
67. FERC, [[Open Access Technology International|OATI]] transmission service requests. https://www.usaspending.gov/award/CONT_AWD_89603024P0004_8960_-NONE-_-NONE-/
68. FERC, OATI [[Electronic Tag|e-Tag]]. https://www.usaspending.gov/award/CONT_AWD_89603023P0009_8960_-NONE-_-NONE-/
69. FERC, [[RTO Insider]], 2017-22. https://www.usaspending.gov/award/CONT_AWD_FERC17P0140_8960_-NONE-_-NONE-/
70. FERC, RTO Insider, 2022-25. https://www.usaspending.gov/award/CONT_AWD_89603022P0025_8960_-NONE-_-NONE-/
71. DOE, [[PLEXOS]] 2020. https://www.usaspending.gov/award/CONT_AWD_89303020PFE000047_8900_-NONE-_-NONE-/
72. DOE, PLEXOS 2021. https://www.usaspending.gov/award/CONT_AWD_89303021PFE000064_8900_-NONE-_-NONE-/
73. DOE, PLEXOS 2022. https://www.usaspending.gov/award/CONT_AWD_89303022PFE000081_8900_-NONE-_-NONE-/
74. DOE, PLEXOS 2023-25. https://www.usaspending.gov/award/CONT_AWD_89303023PFE000105_8900_-NONE-_-NONE-/
75. [[National Energy Technology Laboratory|NETL]], PLEXOS. https://www.usaspending.gov/award/CONT_AWD_89243320PFE000365_8900_-NONE-_-NONE-/
76. DOE Office of Electricity, [[Grid Status]]. https://www.usaspending.gov/award/CONT_AWD_89303026POE000009_8900_-NONE-_-NONE-/
77. EIA funds, [[Enverus]], 2025-26. https://www.usaspending.gov/award/CONT_AWD_89303026PEI000119_8900_-NONE-_-NONE-/
78. EIA funds, Enverus, 2021-25. https://www.usaspending.gov/award/CONT_AWD_89303022PEI000078_8900_-NONE-_-NONE-/
79. EIA funds, Argus. https://www.usaspending.gov/award/CONT_AWD_89303023PEI000102_8900_-NONE-_-NONE-/
80. EIA funds, Genscape. https://www.usaspending.gov/award/CONT_AWD_89303026CEI000044_8900_-NONE-_-NONE-/
81. [[Western Area Power Administration|WAPA]], Genscape. https://www.usaspending.gov/award/CONT_AWD_89503025PWA000508_8900_-NONE-_-NONE-/

Weather

82. [[National Weather Service|NWS]] notices index. https://www.weather.gov/notification/
83. NWS SCN 26-47. https://www.weather.gov/media/notification/pdf_2026/scn26-47_Updated_Retirement_of_NAM_SREF_HREF_HiresW_NAM_MOS_aac.pdf
84. NWS SCN 26-48. https://www.weather.gov/media/notification/pdf_2026/scn26-048_Updated_RRFS_and_REFS_Implementation.aaf.pdf
85. NWS SCN 25-89. https://www.weather.gov/media/notification/pdf_2025/scn25-89_AIGFS_AIGEFS_and_HGEFS.pdf
86. NWS SCN 26-68. https://www.weather.gov/media/notification/pdf_2026/scn26-68_AIGFS_v1.1.pdf
87. [[National Centers for Environmental Prediction|NCEP]] change log. https://www.nco.ncep.noaa.gov/pmb/changes/
88. [[European Centre for Medium-Range Weather Forecasts|ECMWF]] open data. https://www.ecmwf.int/en/forecasts/datasets/open-data
89. [[Heatmap]], Mar. 7, 2025. https://heatmap.news/climate-tech/ai-weather-noaa-cuts
90. Latitude Media, Feb. 13, 2025. https://www.latitudemedia.com/news/could-trumps-attempt-to-take-down-noaa-impact-utilities/

Papers

91. Ruggles et al., Scientific Data, 2020. https://doi.org/10.1038/s41597-020-0483-x
92. de Chalendar and Benson, Applied Energy, 2021. https://arxiv.org/abs/2103.05663
93. Lago et al., Applied Energy, 2021. https://doi.org/10.1016/j.apenergy.2021.116983
94. Olivetti and Messori, Geoscientific Model Development, 2024. https://doi.org/10.5194/gmd-17-7915-2024
95. Lam et al., Science, 2023. https://doi.org/10.1126/science.adi2336
96. Bistline et al., Environmental Research Letters, 2023. https://doi.org/10.1088/1748-9326/ad0d3b
97. Tehranchi et al., [[PyPSA|PyPSA-USA]], 2024. https://doi.org/10.2139/ssrn.5029120

Open data and tools

98. [[Public Utility Data Liberation Project|PUDL]] release notes. https://catalystcoop-pudl.readthedocs.io/en/latest/release_notes.html
99. PUDL EIA-923 page. https://catalystcoop-pudl.readthedocs.io/en/latest/data_sources/eia923.html
100. PUDL EIA-930 page. https://catalystcoop-pudl.readthedocs.io/en/latest/data_sources/eia930.html
101. PUDL [[FERC Form 1]] page. https://catalystcoop-pudl.readthedocs.io/en/latest/data_sources/ferc1.html
102. PUDL [[FERC Form 714|FERC-714]] page. https://catalystcoop-pudl.readthedocs.io/en/latest/data_sources/ferc714.html
103. PUDL [[Electric Quarterly Report|EQR]] page. https://catalystcoop-pudl.readthedocs.io/en/latest/data_sources/ferceqr.html
104. PUDL generators file. https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/stable/out_eia__yearly_generators.parquet
105. PUDL EIA-923 monthly file. https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/stable/core_eia923__monthly_generation_fuel.parquet
106. PUDL [[Continuous Emissions Monitoring System|CEMS]] file. https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/stable/core_epacems__hourly_emissions.parquet
107. PUDL [[Plant Crosswalk|EPA-EIA crosswalk]]. https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/stable/core_epa__assn_eia_epacamd.parquet
108. PUDL EQR transactions, 2026 Q2. https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/ferceqr/core_ferceqr__transactions/2026q2.parquet
109. Catalyst, PUDL overview. https://catalyst.coop/pudl/
110. Catalyst, Capturing the elusive FERC EQR, Nov. 17, 2025. https://catalyst.coop/2025/11/17/capturing-the-elusive-ferc-eqr/
111. Catalyst, FERC EQR in PUDL, Feb. 23, 2026. https://catalyst.coop/2026/02/23/ferc-eqr-in-pudl/
112. Catalyst, 2025 PUDL annual report. https://catalyst.coop/2026/02/20/2025-pudl-annual-report/
113. Catalyst, VCE RARE in PUDL. https://catalyst.coop/2024/10/22/vce-rare-pudl/
114. Catalyst, Open Energy Data for All. https://catalyst.coop/2024/10/17/announcing-open-energy-data-for-all/
115. gridstatus on GitHub. https://github.com/gridstatus/gridstatus
116. gridstatus on PyPI. https://pypi.org/project/gridstatus/
117. gridstatus README. https://raw.githubusercontent.com/gridstatus/gridstatus/main/README.md
118. gridstatus CHANGELOG, commit e464ba1. https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md
119. gridstatus ercot.py, main. https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/ercot.py
120. gridstatus ercot.py, commit e464ba1. https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/ercot.py
121. gridstatus ercot_api.py. https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/ercot_api/ercot_api.py
122. gridstatus pjm.py, main. https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/pjm.py
123. gridstatus pjm.py, commit e464ba1. https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/pjm.py
124. gridstatus caiso.py. https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso.py
125. gridstatus caiso_constants.py. https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso_constants.py
126. GitHub API, gridstatus repository. https://api.github.com/repos/gridstatus/gridstatus
127. Grid Status, [[Locational Marginal Pricing|LMP]] dataset overviews. https://docs.gridstatus.io/data-guides/lmp-dataset-overviews.md
128. Grid Status, [[Publish Time]]. https://docs.gridstatus.io/developers/concepts/publish-time.md
129. Grid Status blog, Aug. 3, 2026. https://blog.gridstatus.io/ercot-record-july-2026/
130. Grid Status blog, Feb. 18, 2026. https://blog.gridstatus.io/rtc-b-60-days-later-in-ercot/
131. [[Open Energy Data Initiative|OEDI]]. https://data.openei.org/
132. GenX. https://github.com/GenXProject/GenX.jl
133. PyPSA-USA. https://github.com/PyPSA/pypsa-usa
134. [[Regional Energy Deployment System|ReEDS]] repository. https://github.com/NatLabRockies/ReEDS-2.0
135. [[National Laboratory of the Rockies|NLR]], ReEDS. https://www.nlr.gov/analysis/reeds/
136. NLR home. https://www.nlr.gov/
137. Open-TYNDP. https://github.com/Open-Energy-Transition/open-tyndp

Operators, monitors and market reports

138. [[PJM Interconnection|PJM]] Data Miner. https://www.pjm.com/markets-and-operations/etools/data-miner-2
139. PJM Data Miner release notes. https://www.pjm.com/markets-and-operations/etools/data-miner-2/data-miner-2-release-notes
140. PJM Data Miner API guide. https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf
141. PJM Manual 14B. https://www.pjm.com/-/media/DotCom/documents/manuals/m14b.pdf
142. PJM auction schedule. https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.xlsx
143. [[Midcontinent Independent System Operator|MISO]] cleared offers guide. https://docs.misoenergy.org/marketreports/Day-Ahead%20Cleared%20Offers_Day-Ahead%20Cleared%20Offers%20Readers%20Guide.pdf
144. [[Southwest Power Pool|SPP]] Markets Public Data Guide v36. https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip
145. [[Potomac Economics|ERCOT IMM]], 2025 State of the Market. https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf
146. MISO [[Independent Market Monitor|IMM]], 2025 State of the Market. https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf
147. [[Monitoring Analytics|PJM IMM]], 2025 State of the Market, vol. 1. https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-vol1.pdf
148. PJM IMM, Q2 2026, section 1. https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf
149. PJM IMM, Q2 2026, section 3. https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf
150. PJM IMM, [[Base Residual Auction|BRA]] analysis Part A, Oct. 30, 2026. https://www.monitoringanalytics.com/reports/Reports/2026/IMM_Analysis_of_the_20282029_RPM_Base_Residual_Auction_Part_A_20261030.pdf
151. [[North American Electric Reliability Corporation|NERC]] 2025-26 Winter Reliability Assessment. https://www.nerc.com/globalassets/our-work/assessments/nerc_wra_2025.pdf

Companies and commentary

152. [[Blackstone]], Enverus agreement, Aug. 6, 2025. https://www.blackstone.com/news/press/blackstone-announces-agreement-to-acquire-enverus/
153. [[Genstar Capital|Genstar]] portfolio. https://www.gencap.com/portfolio/
154. Yes Energy news. https://www.yesenergy.com/news
155. Yes Energy, [[Accel-KKR]] investment. https://www.yesenergy.com/news/yes-energy-announces-significant-investment-from-accel-kkr
156. Yes Energy, RTO Insider acquisition. https://www.yesenergy.com/news/yes-energy-acquires-rto-insider
157. Yes Energy, [[Enelytix]] acquisition. https://www.yesenergy.com/news/yes-energy-acquires-enelytix
158. Yes Energy, [[TESLA Inc|TESLA Inc.]] acquisition. https://www.yesenergy.com/news/yes-energy-acquires-tesla-inc
159. Yes Energy, data versus traditional nodal data. https://www.yesenergy.com/blog/yes-energy-data-vs.-traditional-nodal-power-market-data
160. Yes Energy, SPP RTOe FAQ. https://www.yesenergy.com/blog/faqs-about-early-market-impacts-of-spp-rtoe
161. Yes Energy, [[Extended Day-Ahead Market|EDAM]] FAQ. https://www.yesenergy.com/blog/faqs-about-early-market-impacts-of-caiso-edam-dame
162. Yes Energy, PowerSignals. https://www.yesenergy.com/products/power-signals
163. Yes Energy, DataSignals. https://www.yesenergy.com/products/datasignals
164. Yes Energy AI. https://www.yesenergy.com/solutions/yes-energy-ai
165. [[Tyba]], price forecast service. https://docs.tybaenergy.com/api/forecast.html
166. [[Energy Exemplar]], Blackstone and Vista. https://www.energyexemplar.com/blog/blackstone-and-vista-complete-energy-exemplar-acquisition
167. Energy Exemplar, AURORA on PLEXOS Cloud. https://www.energyexemplar.com/product-news/introducing-the-next-generation-of-aurora-on-plexos-cloud
168. Energy Exemplar, about. https://www.energyexemplar.com/about-us
169. [[Hitachi Energy]], PROMOD. https://www.hitachienergy.com/products-and-solutions/energy-portfolio-management/market-analysis/promod
170. Hitachi Energy, [[Velocity Suite]]. https://www.hitachienergy.com/products-and-solutions/energy-portfolio-management/market-intelligence-services/velocity-suite
171. [[Ascend Analytics]], 5 GW. https://www.ascendanalytics.com/blog/ascend-analytics-surpasses-5-gw-of-battery-storage-assets-managed-with-smartbidder
172. Ascend Analytics, opportunity cost framework. https://www.ascendanalytics.com/blog/assessing-energy-resource-value-opportunity-cost-forecasting-framework-outperforms-traditional-cost-models
173. [[Modo Energy]], benchmarks. https://modoenergy.com/product/benchmarks
174. Modo Energy, index licensing. https://modoenergy.com/product/index-licensing
175. Modo Energy, pricing. https://modoenergy.com/pricing
176. Modo Energy, [[Electric Reliability Council of Texas|ERCOT]] buildout Q3 2026. https://modoenergy.com/research/en/ercot-bess-buildout-q3-2026
177. [[Aurora Energy Research]]. https://auroraer.com/
178. [[LevelTen Energy|LevelTen]], Q3 2026 index. https://www.leveltenenergy.com/post/levelten-north-american-ppa-price-index-q3-2026
179. [[Grid Strategies]], [[Transmission Congestion|congestion]] 2025. https://gridstrategiesllc.com/wp-content/uploads/Transmission-Congestion-for-2025-Final.pdf
180. Grid Strategies, [[Load Growth|load growth]] project page. https://gridstrategiesllc.com/project/load-growth-forecast/
181. Grid Strategies, load growth report 2025. https://gridstrategiesllc.com/wp-content/uploads/Grid-Strategies-National-Load-Growth-Report-2025.pdf
182. Latitude Media, Apr. 18, 2025. https://www.latitudemedia.com/news/eia-long-awaited-annual-report-released-under-difficult-circumstances/
183. Enverus, [[Pearl Street Technologies|Pearl Street]] acquisition, Mar. 13, 2025. https://www.enverus.com/newsroom/undo-the-queue-enverus-acquires-pearl-street-technologies-to-solve-for-a-more-reliable-resilient-grid/
184. Enverus, SBS agreement, Mar. 4, 2026. https://www.enverus.com/newsroom/enverus-to-acquire-sbs-to-power-ai-driven-utility-planning-and-engineering/
