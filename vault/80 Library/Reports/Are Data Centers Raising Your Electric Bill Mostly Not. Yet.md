---
type: report
title: Are Data Centers Raising Your Electric Bill Mostly Not. Yet
publisher: New Jersey State Policy Lab, Rutgers University
year: 2026
url: https://policylab.rutgers.edu/publication/are-data-centers-raising-your-electric-bill-mostly-not-yet/
importance: recent
fulltext: true
pillars:
- retail-affordability
- demand-load-growth
tags:
- pillar/retail-affordability
- pillar/demand-load-growth
signal: 3
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

New Jersey State Policy Lab, Rutgers University (2026). *Are Data Centers Raising Your Electric Bill? Mostly Not. Yet.*.

[Source](https://policylab.rutgers.edu/publication/are-data-centers-raising-your-electric-bill-mostly-not-yet/)

## Summary

The text is Kiran Garimella's preliminary draft of June 2026, "Do Data Centers Raise Residential Electricity Prices?", which underlies the policy brief named in the title. It links 2,277 operational data centers to average monthly household electricity bills in 22,834 state-ZIP units across 24 states for 2014 to 2024, without 2020.

The baseline comparison associates having a [[Data Center|data center]] with bills $2.09 a month higher, about 1.3% of the mean bill and only marginally significant (p = 0.083). Matching on earlier bills cuts this to $0.90, and controlling for household income cuts it to $1.84; neither is significant. Measured in megawatts, the sign turns negative. The author treats the utility-territory test as the primary evidence, because residential rates are set there. Across 602 territories the effect is $0.35 unweighted and −$2.00 weighted by households, both far from significant.

Some results point the other way. The ZIP-level event study shows bills about $5 higher four and five years after the first data center arrives, and the utility-level intervals are wide enough that meaningful positive effects cannot be ruled out.

The paper's explanation is institutional: rates are uniform within a utility and customer class, so any cost is diluted across the whole customer base, and data centers usually sit on separate tariffs. That is dilution, not absence of cost. Effects through regional wholesale markets cannot be fully isolated with this design.

A separate, non-causal projection has the mean bill rising 5.0% from 2024 to 2026, with no concentration near data centers. The author warns against applying the results to the 500 MW to 1 GW and larger facilities planned from 2025, and calls them absence of evidence, not evidence of absence.

## Question

Did the arrival or growth of data centers raise residential electricity bills in the host ZIP codes or utility territories of 24 US states between 2014 and 2024?

## Method

Read all 84 pages of the preliminary draft (June 2026). Panel of 22,834 state-ZIP units and 223,409 observations, 2014 to 2024 without 2020. Bills are nominal monthly household electricity spending from the American Community Survey microdata, assigned from [[US Census Bureau|Census]] areas of about 100,000 residents to ZIP codes with population weights. Data centers are operational facilities scraped from [[Interconnection]].fyi. Four ZIP-level designs: two-way fixed effects difference-in-differences, an event study (298 ZIPs treated during the panel against 22,133 never treated), matching on 2014 to 2016 bills, and dose-response within 403 ZIPs that already had data centers. The core models are repeated on 602 utility territories, followed by seven further checks. A separate projection scales 2024 bills by observed changes in utility rates.

## Findings

- The baseline ZIP-level model associates the presence of any [[Data Center|data center]] with residential bills $2.09 a month higher (standard error 1.21), about 1.3% of the $163.83 sample mean. It is significant only at the 10% level. (p. 35)
  > associates data center presence with a $2.09 per month increase in residential electricity bills. The effect is marginally significant at the 10% level (p = 0.083)
- At the utility-territory level, where residential rates are set, data center presence has no significant effect: $0.35 a month unweighted and −$2.00 weighted by households. The sample has 602 territories, of which 92 host at least one data center. The author calls these estimates the primary evidence. (p. 42)
  > The unweighted extensive margin point estimate is small and positive ($0.35, p = 0.834), while the unweighted intensive margin is slightly negative (−$0.42, p = 0.788). Household weighting does not change the conclusion: the weighted extensive margin is −$2.00 (p = 0.605)
- The ZIP-level event study is the main result against a clean null: bills are $5.57 a month higher four years after a ZIP's first data center and $5.22 higher after five years, both significant at 5%, with no significant differences before entry. The author urges caution because fewer entry cohorts identify these late years. (p. 36)
  > 4 5.57** [1.61, 9.53] Post 5 5.22** [0.61, 9.82] Post
- A delayed effect would fit the way rate cases work, since they put time between [[Load Growth|load growth]], capital spending and new residential rates. The utility-level event study does not show the matching build-up: only the entry year is significant ($3.57), and later years are positive but imprecise. (p. 37)
  > any data center impact operates through utility rate cases, which typically introduce a lag between demand growth, capital investment, and residential rate adjustment
- The utility-level event study cannot exclude a meaningful increase. Only 37 territories received their first observed data center during the panel, and the interval four years after entry runs from −$1.88 to $10.89 a month. (p. 65)
  > so we cannot rule out economically meaningful positive effects with the available sample
- Matching each newly treated ZIP to five untreated ZIPs with similar 2014 to 2016 bills cuts the estimate to $0.90 a month, which is not significant. The author reads the drop as a sign that part of the baseline reflects where data centers choose to locate. A version that also includes the number of data centers gives $7.66 for presence and −$8.50 for the log count, which the author discounts as likely collinearity. (p. 38)
  > The matched extensive-margin estimate (Column 1) is $0.90 per month, smaller than the full-sample TWFE estimate and statistically insignificant (p = 0.464)
- Controlling for household income over time lowers the baseline from $2.09 to $1.84 a month and removes its marginal significance, which suggests that income trends in data center ZIPs explain part of it. (p. 47)
  > the data-center presence coefficient falls from $2.09 to $1.84 and loses statistical significance (p = 0.122)
- Measured by installed megawatts, each additional MW is associated with a $0.011 lower monthly bill (p = 0.001). The figure rests on size bins, with 5 MW assumed for the 61% of facilities that report no capacity. The author sees mean reversion in a few ZIPs with large, long-established facilities as a likely contributor. The same reading is given to the negative dose-response result, where bills are lower in ZIPs that keep adding data centers (−$22.30 [[Per-Unit Voltage|per unit]] of the log count, page 39): not a protective effect. (p. 46)
  > each additional MW is associated with a $0.011 decrease in the monthly bill
- Splitting the ZIP sample by market structure gives no significant effect in regulated states (−$0.93), restructured states ($0.95) or Michigan's hybrid market (−$1.54). The author would expect wholesale costs to pass through more directly in restructured markets, and finds no significant effect there. (p. 47)
  > yields point estimates of −$0.93, $0.95, and −$1.54 respectively, none of which are statistically significant
- Facilities flagged as hyperscalers show no separate effect on bills in the period studied (−$1.66 a month, p = 0.54). The author calls the result preliminary because the flag may be measured with error. (p. 48)
  > the hyperscaler-presence coefficient is negative and insignificant (−$1.66, p = 0.54)
- Two further checks pull in different directions. Only 2% of 200 random treatment assignments give a coefficient as large as the actual $2.09, so chance is an unlikely explanation. But untreated ZIPs in the same utility as a newly arrived data center show lower bills (−$1.37 a month, p < 0.001), which the author says does not support a simple story of costs spread across the utility. (p. 48)
  > Only 2% of placebo draws produce a coefficient at or above the actual estimate of $2.09
- Under [[Cost-of-Service Regulation|cost-of-service regulation]], rates are uniform within a customer class across a utility's territory. If serving data centers raises a utility's costs, the increase reaches all its residential customers, not only those near the facilities. The author reads the null at territory level as costs too small to detect once spread, not as no cost. (p. 57)
  > The null territory-level finding reflects cost dilution across a large customer base, not cost elimination.
- The study tests the local claim, about living near a data center or being served by a utility that hosts one. It cannot fully isolate higher regional wholesale prices, for example in [[PJM Interconnection|PJM]] or [[Electric Reliability Council of Texas|ERCOT]], and leaves that channel open. (p. 60)
  > data center demand growth could raise electricity costs at the regional wholesale market level through channels our analysis cannot detect
- The dependent variable is the household's total bill, which is price times quantity, not the rate per kWh. The study therefore cannot rule out rate increases that households offset by using less electricity. (p. 72)
  > cannot rule out increases in underlying electricity rates that are offset by demand responses
- The author estimates that the inventory of 2,277 data centers covers roughly half or fewer of all operational US facilities, so some ZIP codes counted as untreated may host one. The paper says this biases the estimates toward zero. (p. 62)
  > our sample likely captures roughly half or fewer of all operational facilities
- Timing data are thin: 76% of facilities lack a recorded operational date. The paper falls back on approval or application dates, and places facilities with no dates in 2013, before the panel starts. It says wrong entry dates can distort both the pre-trend tests and the later effects in the event study. (p. 55)
  > 76% of facilities lack a recorded operational date
- Mean bills across the 24 states were stable at $144 to $153 a month from 2014 to 2019, then rose from $160 in 2021 to $200 in 2024 (nominal). The paper points to natural gas price spikes, post-pandemic demand recovery and the first rate cases with pandemic-era investment, and says the common [[Pattern Energy|pattern]] across states suggests national energy market forces are the main driver. (p. 28)
  > Bills then rose sharply from 2021 onward, increasing from $160 to $200 by 2024
- A projection based on utility rates reported to [[Energy Information Administration|EIA]] through March 2026 puts the population-weighted mean monthly bill in the 24 states at $207 in 2025 and $209 in 2026, up from $199 in 2024. By state, the change from 2024 to 2026 runs from +17.1% in New Jersey, linked to the 2025 [[Basic Generation Service]] auction, to −10.5% in Nevada; Virginia is at −3.0%. (p. 52)
  > rises from $199 in 2024 to $207 in 2025 and $209 in 2026, an increase of 5.0%
- Projected 2024 to 2026 increases are not larger where data centers cluster: 5.8% in ZIPs with none against 1.6% in the 67 ZIPs with six or more. The author calls this descriptive and says it partly reflects which utilities serve those ZIPs. (p. 54)
  > the mean projected increase is 5.8% in ZIPs with none and 1.6% in ZIPs with six or more
- On held-out 2024 data the projection had a mean absolute error of $16.7 a month (8.4%), slightly worse than simply carrying the 2023 bill forward ($15.6, 7.8%). The author calls the two statistically indistinguishable over one year and expects the rate term to help over longer horizons. (p. 51)
  > A persistence benchmark that simply carries the 2023 bill forward attains a near-identical $15.6 and 7.8%
- The author expects the cost of the hyperscale buildout, recovered through rate cases over 20 to 40 years, to begin showing in residential rates only in the late 2020s and 2030s, and warns against extending the pre-2025 results to it. (p. 63)
  > will likely begin appearing in residential rates only in the late 2020s and 2030s

## Mental Models

- **Match the unit of analysis to where the price is set:** Residential rates are uniform across a utility territory, so two ZIP codes in the same territory share the same rate change whether or not they host a [[Data Center|data center]]. Comparing them cannot reveal a utility-wide cost. The comparison that can is between territories, which the paper treats as primary even though it has far fewer units.
- **Dilution, not elimination:** A cost spread over a utility's whole customer base can be real in total and still too small per household to detect. A null result at this level does not show that the cost is absent.
- **Bill equals rate times quantity:** Household spending can hide a rate increase if customers use less. The same identity drives the paper's projection: new bill = last [[US Census Bureau|Census]] bill × (1 + 0.73 × percentage change in the utility's residential rate). The 0.73 is estimated from 2021 to 2024 bill and rate growth; the paper attributes a value below one to fixed charges and [[Demand Response|demand response]].

## Limitations

- The text is labelled a preliminary draft. It states no affiliation or funding for the author; the link to the New Jersey State Policy Lab at Rutgers comes from the registry entry, and the shorter brief with the registry title was not part of the text read.
- ZIP-level bills are spread from [[US Census Bureau|Census]] areas of about 100,000 residents, so ZIPs in the same area have nearly the same value. The paper says this pushes ZIP-level effects toward zero.
- The effect is identified from few units: 298 of 22,834 state-ZIPs and 37 of 602 territories received their first observed [[Data Center|data center]] during the panel. Texas, Virginia and California hold over 72% of the facilities, and Connecticut has none.
- ZIP-level standard errors are clustered by ZIP although rate shocks are shared across a utility territory. The paper notes that clustering by territory could give larger standard errors.
- Standard two-way fixed effects with staggered entry can be distorted by uneven effects across cohorts. The paper's alternative estimate ($2.44 a month after entry) comes without standard errors.
- There are no controls for weather, housing stock or appliances, and no regional time effects, so regional shocks stay in the error term.
- Two passages conflict. Page 44 says the ZIP-level event study showed significant differences before entry, while pages 36, 37 and 65 say the corrected version shows none. The text on page 35 also gives a within-R² of 0.0001 where Table 3 shows 0.0006.
- The bill projection uses preliminary [[Energy Information Administration|EIA]] data for 2025 and 2026, a pass-through factor estimated on four years, and rates carried forward for the months after March 2026. It is not a causal estimate.

## Implications

- Quote the result with its scope: local effects on household bills through 2024, not the effect of [[Data Center|data center]] demand on [[PJM Interconnection|PJM]] or [[Electric Reliability Council of Texas|ERCOT]] prices.
- Quote the utility-territory estimates next to the $2.09 figure, since the author considers them the primary evidence, and mention the positive ZIP-level effects four and five years after entry.
- The author sees [[Cost-of-Service Regulation|cost-of-service regulation]] and separate tariff classes as appearing to shield residential customers from direct costs through 2024, while noting an ongoing debate on whether cost allocation captures all system costs.
- The author ranks individual household billing data as the most useful next step, and also proposes a review of rate cases to see how much proposed investment is attributed to [[Computational Load|data center load]].

## Concepts

- [[Data Center]]
- [[Large Load Rate Impact]]
- [[Residential Electric Bill]]
- [[Average Retail Price]]
- [[Energy Affordability]]
- [[Cost-of-Service Regulation]]
- [[General Rate Case]]
- [[Regulatory Lag]]
- [[Revenue Requirement]]
- [[Rate Base]]
- [[Cost Shifting]]
- [[Large Load Tariff]]
- [[Hyperscale Data Center]]
- [[Electricity Restructuring]]
- [[Load Growth]]
- [[Basic Generation Service]]
- [[Backtest]]
- Difference-in-Differences
