---
type: paper
title: Estimated hourly electricity demand profiles for each county in the contiguous United States
authors:
- Kodi Obika
- Wesley Cole
- Marie Rivers
year: 2026
venue: Scientific Data
doi: 10.1038/s41597-026-07693-3
url: https://doi.org/10.1038/s41597-026-07693-3
importance: recent
fulltext: true
pillars:
- data-analytics
- demand-load-growth
tags:
- pillar/data-analytics
- pillar/demand-load-growth
signal: 3
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

Kodi Obika, Wesley Cole, Marie Rivers (2026). *Estimated hourly electricity demand profiles for each county in the contiguous United States*. Scientific Data.

[doi:10.1038/s41597-026-07693-3](https://doi.org/10.1038/s41597-026-07693-3)

## Summary

Three authors at the [[National Laboratory of the Rockies]] describe an open dataset of hourly electricity demand for each county in the contiguous United States from 2016 to 2023, built mainly for grid planning models that need demand matched in time to wind and solar data.

Each county profile is the sum of two parts. The first covers [[Sales to Ultimate Customers|retail sales]] and on-site use of self-generated power. Annual state retail sales are split among counties by population, and plant-level [[Direct Use of Electricity|direct use]] is added by location. The hourly shape comes from the balancing authorities and subregions that serve the county, taken from [[Energy Information Administration|EIA]]'s hourly grid data and weighted by the estimated share of county load each one serves. The second part is on-site consumption of [[Behind-the-Meter Solar|distributed solar]], shaped by modeled solar output.

Before scaling, the authors replace anomalous hourly values with a published imputation method, which changed 1.5 percent of raw values. They also add back load lost in major disturbances, such as [[Winter Storm Uri]], using day-ahead forecasts where available.

The annual estimates were checked against reported 2023 county data in two states. Median absolute errors were 18.4 percent in California and 13.2 percent in New Jersey, with maximums of 63.3 and 34.4 percent. Four alternative allocation methods did not clearly beat population. For hourly shape there is no actual county data to test against, so the authors compare only a California total with EIA's state-level load. The match is almost exact without solar, which the method makes likely by construction, and moderate once solar consumption is included.

## Question

How can public data be combined to estimate hourly electricity demand for every county in the contiguous United States from 2016 to 2023, and how accurate are the results?

## Method

All 34 pages of the unedited article-in-press version were read. This is a data descriptor, not a causal study. It combines [[Annual Electric Power Industry Report|EIA-861]] state sales, [[US Census Bureau|Census]] populations, [[Power Plant Operations Report|EIA-923]] and [[Annual Electric Generator Report|EIA-860]] plant data, [[Hourly and Daily Balancing Authority Operations Report|EIA-930]] and grid operator hourly load for balancing authorities and subregions, [[Energy Information Administration|EIA]] disturbance reports, modeled [[Behind-the-Meter Solar|distributed solar]] capacity factors (reV) and county solar capacity (dGen). Annual totals are allocated to counties and used to scale hourly profiles. Validation compares 2023 annual estimates with reported county data for California and New Jersey, tests four other allocation methods, and correlates an aggregated California hourly profile with EIA state load.

## Findings

- The dataset gives hourly load in megawatts for each county in the contiguous United States from 2016 to 2023. It is published in UTC with the [[Hour-Ending Convention|hour-ending convention]], one column per county keyed by its FIPS code, on the [[Open Energy Data Initiative]], and the code is on GitHub (p.25, 32). The years were chosen because they match the [[Energy Information Administration|EIA]] hourly grid data available when the work was done. Price information is not included. (p. 2)
  > In this data descriptor, we present hourly electricity demand estimates for each county in the contiguous United States from 2016 to 2023.
- County [[Sales to Ultimate Customers|retail sales]] are state retail sales (total sales minus sales by third-party owners of net-metered resources) multiplied by the county's share of state population in that year: r_ct = r_st × p_ct / p_st. The authors call this error-prone, because commercial and industrial activity, [[Electrification|electrification]] and building stock are not well represented by population. (p. 5)
  > sales based solely on share of population is error-prone, as will be shown in the “Technical Validation” section below, and represents a limitation of this dataset.
- Retail sales make up about 95 percent of nationwide electricity consumption, so the authors name their population-based allocation as the largest source of uncertainty in the annual county estimates. The remainder is [[Direct Use of Electricity|direct use]] of self-generated power, taken for plants above 1 MW as the smaller of [[Gross Load|gross generation]] and on-site consumption (p.5), and on-site consumption of [[Behind-the-Meter Solar|distributed solar]]. (p. 27)
  > constitute the vast majority (95%) of nationwide electricity consumption and allocating them based on population is the largest source of uncertainty in the annual county-level consumption estimates.
- Against reported 2023 county data, the absolute relative error had a median of 18.4 percent, a mean of 21.7 percent and a maximum of 63.3 percent in California (total consumption), and 13.2, 14.2 and 34.4 percent in New Jersey (retail sales only). State totals were close: 275.1 TWh against the [[California Energy Commission]]'s 276.7 TWh, and 70.2 TWh against 68.4 TWh in New Jersey, where some utilities did not report or withheld data. The authors say the county errors are most likely due to the population split, and that some differences in California also stem from the raw EIA and CEC data. (p. 27)
  > For California, the median, mean, and maximum absolute relative error respectively are 18.4%, 21.7%, and 63.3%.
- Four other ways to split state sales did not clearly win. In California, population had the lowest median, mean and maximum error; allocation by GDP alone had a median of 41.0 percent and a maximum of 246.5 percent. In New Jersey, allocation by estimated supply-derived load had a lower median (7.9 percent) and mean (13.9 percent), and population plus sector GDP a lower median (10.0 percent), but population kept the lowest maximum error (Table 3, p.29-30). The authors chose population for simplicity and say more sophisticated methods could do better. (p. 28)
  > For California, allocating retail sales by population produces the lowest median, mean, and maximum absolute relative error.
- Each county borrows its hourly shape from the balancing authorities and subregions that overlap its [[US Census Bureau|census]] tracts. Each one's annual load is spread over the tracts by population, which gives its share of the county's load; its profile is scaled to that share and the scaled profiles are added. In Lancaster County, Nebraska, Lincoln Electric System gets 4,525 GWh and Nebraska [[Public Power Utility|Public Power]] District 1,034 GWh of 5,559 GWh in 2023, although the latter covers most of the land area. (p. 20)
  > estimated proportions of Lancaster County’s 2023 supply-derived load served by [[Urenco|LES]] and NPPD, respectively, are 0.814 and 0.186.
- The hourly check for California is weak evidence about county shapes. The summed retail and direct-use profile correlates at 0.997 with EIA's state load for 2023, but the authors expected a near-identical result because the method itself assumes both share the same hourly [[Pattern Energy|pattern]]. They state that no actual county-level profiles exist to test against. (p. 30)
  > Since our methods assume retail sales, direct use, and supply-derived load have the same hourly load patterns, we expect the hourly patterns of the retail sales and direct use profile and the supply-derived load profile for California to be nearly identical.
- Adding on-site consumption of distributed solar changes the shape strongly in California: the correlation between the full county-based profile and EIA's 2023 state load falls to 0.565, because solar consumption sits in daytime hours and moves a larger share of daily load earlier in the day. These profiles therefore include demand that the EIA grid load series does not show. (p. 31)
  > The Pearson correlation coefficient between the hourly values of the profiles is 0.565, indicating a moderate positive linear correlation
- The profiles mix two definitions. Annual totals match electricity consumption, meaning power delivered to customers. Hourly shapes are adjusted toward demand, by adding estimated lost load before scaling, so that the annual totals are not overstated. The only distributed generation counted is solar, because the authors know of no consumption data for other distributed resources (p.3). (p. 4)
  > In the end, the county-level hourly load profiles reflect consumption in their annual magnitudes and reflect demand in their hourly patterns.
- [[Hourly and Daily Balancing Authority Operations Report|EIA-930]] load is metered [[Net Generation|net generation]] minus [[Total Interchange|net interchange]], so it equals retail sales plus direct use, transmission and distribution losses and unaccounted-for electricity. The authors call it supply-derived load, use it for hourly shape and for county service shares, and do not use it for county annual totals. (p. 6)
  > Supply-derived load is consistently larger than retail sales because it represents retail sales plus direct use, electricity losses during transmission and distribution, and unaccounted-for electricity.
- Missing or anomalous hourly values were replaced with multiple imputation by chained equations, a regression method from Ruggles et al. that uses neighboring hours, typical load for the same season and hour, and other areas' load. It changed 1.5 percent of raw values. Ohio Valley Electric Corporation and Seminole [[Electric Cooperative]] had too many anomalies and were left out of later steps. (p. 10)
  > profiles of all other BA/sub-BAs, resulting in the adjustment of 1.5% of raw values overall.
- Load lost in major events from EIA's disturbance table is added back. Where day-ahead forecasts exist, actual load outside outage hours is regressed on the forecast, the fit predicts load for the affected periods, and the higher of actual and predicted values is kept; otherwise imputation is used. The step can fail: it gave [[Midcontinent Independent System Operator|MISO]]'s Zones 8 to 10 a 36 GW peak on February 16, 2021, above MISO's own 31 GW estimate, and the authors replaced that day with the average of the days before and after (p.14). (p. 13)
  > but we acknowledge that the predicted load profile still represents a modeled approximation of actual load.
- Subregional hourly load is uneven across years. EIA-930 covers most subregions only from 2019, so 2016 to 2018 profiles come from grid operators' own sites, and no outside data was found for the subregions of [[Public Service Company of New Mexico]]. Some EIA series were unusable: the 2020 profile for [[PJM Interconnection|PJM]]'s [[Rockland Electric]] zone contains a single load value, so PJM's data replaced it (p.10). (p. 7)
  > The first year in which EIA-930 provides comprehensive load data for most sub-BAs is 2019, so we collect hourly pre-2019 load profiles
- Distributed solar consumption is state solar generation minus energy sold back to the grid, by sector, split among counties by modeled output. County solar capacity is not available by sector, so every county in a state is assumed to have the same sector mix, and industrial systems use commercial output profiles. All systems are modeled as south-facing with a 16-degree tilt. (p. 21)
  > we assume every county of a given state has the same proportions of residential, commercial, and industrial DPV capacity.
- Service area boundaries are another error source. The authors corrected EIA shapefiles for four balancing authorities, including redrawing [[Southwest Power Pool|SPP]] and PJM subregions against published zone maps and drawing some by hand. A wrong boundary can attach the wrong hourly shape to a county or tie an outage to the wrong area. (p. 16)
  > our modifications ultimately represent a best guess based on inference and publicly available online information.

## Mental Models

- **Split level from shape:** Estimate how much energy a place uses in a year from one source and when it uses it from another, then scale the shape to the level. The two parts have separate errors and need separate tests: here population drives the level error, and the choice of serving area drives the shape error.
- **A check that shares the method's assumption proves little:** The 0.997 California correlation compares profiles built from [[Balancing Authority|balancing authority]] load with a state series built from the same balancing authority data. The authors say they expected it. Independent evidence comes only from the annual comparison with reported county data in two states.
- **Grid load is not customer demand:** Load seen by the grid includes losses and leaves out [[Behind-the-Meter Solar|rooftop solar]] used on site. Taking out losses changes the level; adding solar consumption changes the shape, with more load in daytime hours. A user must decide which of the two a model needs (p.6, 31).

## Limitations

- The text is an unedited early version of an accepted manuscript; the publisher warns that errors may be present (p.1).
- Annual accuracy was tested in two states and one year (2023), so the error elsewhere, including counties with large industrial or [[Computational Load|data center load]], is unknown. The paper does not discuss data centers.
- No actual county-level hourly profiles were available, so hourly accuracy at county level is untested.
- Counties served by the same single subregion get the same non-solar hourly shape by construction. This follows from the method; the paper does not state it in these words.
- The New Jersey comparison covers [[Sales to Ultimate Customers|retail sales]] only, and the reported data there is incomplete.
- Unexpected peaks were found by visual inspection, and the authors say similar but less obvious problems could remain (p.14).
- Consumption of power from distributed resources other than solar is excluded.
- The county error charts and maps carry no readable values in the text, so individual county errors are not reported here.
- The work was funded by the [[US Department of Energy]], and the dataset was created mainly with grid planning models in mind, which the laboratory itself runs.

## Implications

- The profiles suit planning models that need load, wind and solar from the same 2016 to 2023 hours; the authors designed them for that use and expect others, such as weather correlation studies.
- Anyone siting a project or sizing a single county's load should check the annual total against utility or state data first, since errors above 30 percent occurred in both test states.
- Users who need load as the grid sees it should note that on-site solar consumption is already added in; the published files contain only the sum, according to the data description.
- The code is public, so a user with better county sales data can replace the population allocation and keep the hourly method.

## Concepts

- County-Level Load Allocation
- Supply-Derived Load
- Balancing Authority Subregion
- [[Balancing Authority]]
- [[Hourly and Daily Balancing Authority Operations Report]]
- [[Hourly Electric Grid Monitor]]
- [[Annual Electric Power Industry Report]]
- [[Power Plant Operations Report]]
- [[Annual Electric Generator Report]]
- [[Sales to Ultimate Customers]]
- [[Direct Use of Electricity]]
- [[Behind-the-Meter Solar]]
- [[Imputed Demand]]
- [[Anomalous Data Screening]]
- [[Short-Term Load Forecast]]
- [[Hour-Ending Convention]]
