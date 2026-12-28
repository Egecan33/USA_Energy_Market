---
type: paper
title: Spatio-temporal load shifting for truly clean computing
authors:
- Iegor Riepin
- Tom P Brown
- Ví­ctor M. Zavala
year: 2024
venue: Advances in Applied Energy
doi: 10.1016/j.adapen.2024.100202
url: https://doi.org/10.1016/j.adapen.2024.100202
importance: recent
fulltext: true
pillars:
- demand-load-growth
- environmental-markets
- storage-flexibility
tags:
- pillar/demand-load-growth
- pillar/environmental-markets
- pillar/storage-flexibility
signal: 3
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

Iegor Riepin, Tom P Brown, Ví­ctor M. Zavala (2024). *Spatio-temporal load shifting for truly clean computing*. Advances in Applied Energy.

[doi:10.1016/j.adapen.2024.100202](https://doi.org/10.1016/j.adapen.2024.100202)

## Summary

The authors ask which signals a company should follow when it shifts computing load while aiming for [[Hourly Matching|24/7 carbon-free energy]] (CFE), meaning every hour of use is met by clean supply. Earlier work on moving load followed grid signals such as average emissions or local prices. The authors argue that these have little value at a 100 percent target, because the company then relies on its own contracted wind, solar and batteries and not on the grid.

They add a fleet of 100 MW data centers to [[PyPSA]]-Eur, a cost-minimizing model of the European power system with 37 zones and 8,760 hours, set to the year 2025. The share of [[Load Flexibility|flexible load]] is varied from 0 to 40 percent. Load can move between sites or within the same day.

Three case studies isolate three signals: differences in the average quality of wind and solar between sites, the low correlation of wind output over distances above 300 to 400 km, and the lag in solar peaks between east and west. Which one matters most depends on location and season.

Across all 56 combinations of three sites out of eight countries, the cost of matching falls on average by 1.29 plus or minus 0.07 euros/MWh for each extra percentage point of flexible load. The first 10 percent can help more than the next 10. The authors warn that these are insights from a model and not projections: the true flexibility of data centers is not known with certainty, and the cost of making load flexible is left out.

## Question

When a company wants every hour of its [[Data Center|data center]] electricity use matched with carbon-free supply, which signals should guide shifting load across time and place, and how much does that flexibility lower the cost?

## Method

Linear optimization in [[PyPSA]] and Linopy that minimizes system cost, choosing investment and dispatch for the [[Data Center|data center]] company and the rest of the European power system together. 37 zones, 8,760 hourly steps, year 2025, weather year 2013, existing assets included. Each data center has a flat 100 MW load. Hourly load may deviate from the requested load by a share f of 0 to 40 percent; time shifts must balance within each day; shifts between sites face no grid limit. The matching score is fixed at 100 percent, with new [[Onshore Wind Power|onshore wind]], utility solar and batteries in the local bidding zone. Three case studies isolate the signals, then 56 site combinations are run and a linear trend is fitted. Results are simulated, not observed. The text read is the arXiv version of March 26, 2024 (17 pages, all read); the registry lists the 2025 journal version.

## Findings

- Across 56 combinations of three [[Data Center|data center]] sites in eight European countries, the modeled cost of 24/7 carbon-free matching falls on average by 1.29 euros/MWh, plus or minus 0.07, for each additional percentage point of [[Load Flexibility|flexible load]]. The tested range is 0 to 40 percent. The authors read this as the marginal value of load flexibility. (p. 1)
  > the costs of [[Hourly Matching|24/7 CFE]] are reduced by 1.29±0.07 e/MWh for every additional percentage of flexible load.
- Without flexible load, the modeled cost of 24/7 matching ranges from about 160 euros/MWh for sites in Denmark, Greece and Portugal to 240 euros/MWh for Germany, Ireland and Latvia. The authors explain the gap by the quality of local wind and solar resources. (p. 12)
  > ing lie in a broad range from 240 e/MWh to ca. 160 e/MWh
- For a German data center with partner sites in Denmark and Portugal, the modeled matching cost is 215 euros/MWh with no flexible load, 195 with 10 percent and 137 with 40 percent. Savings are largest where hourly matching is most expensive. (p. 7)
  > 195 e/MWh when there is 10% flexible loads, and reduced up to 137 e/MWh when there is 40% of flexible
- Matching a flat load every hour with wind, solar and batteries takes a portfolio far larger than the load. For 100 MW of inflexible load, the model procures about 900 MW of combined wind and solar in Denmark and about 1,300 MW in Germany or Portugal, plus batteries. Flexible load reduces both generation and battery needs. (p. 7)
  > lar PV generators of approx. 900 MW in Denmark and
- At a 100 percent hourly target, grid signals such as average [[Carbon Intensity|carbon intensity]] or local electricity prices no longer play a significant role in deciding when and where to shift load. The company depends on its own carbon-free portfolio, because grid power in most regions and at most times is not strictly zero carbon and so cannot count toward the target. (p. 3)
  > or locational electricity prices no longer play a
- [[Signal Energy|Signal]] one is resource quality. When sites differ in average wind and solar capacity factors, load moves on daily and seasonal patterns toward the better resource. In the model, a Danish site with poor sun sends load away from mid-spring to mid-autumn, a Portuguese site receives it in that period, and wind-related shifts work about the other way round. (p. 7)
  > a region with poor solar resources—tends to shift loads
- Signal two is weather diversity. The correlation of hourly [[Onshore Wind Power|onshore wind]] output drops sharply over 300 to 400 km, so sites with similar average wind can still cover for each other. Beyond about 400 km the correlation is already low and more distance adds no significant saving, apart from a slight gain above 1,000 km at high flexibility, due to the solar time lag (page 8). (p. 10)
  > As a result of different weather conditions, wind feed-in has a noticeable correlation falloff over distances of 300-400 km.
- For two data centers about 380 km apart with similar wind and solar conditions, the model shows energy cost 9.5 percent lower with 10 percent flexible load and 26.5 percent lower with 40 percent flexible load, compared with inflexible load. (p. 14)
  > of 10% flexible loads yields a 9.5% reduction in energy
- Signal three is the solar time lag. Solar output stays highly correlated over long distances, unlike wind, but Greece and Portugal are about 2,700 km apart and their solar peaks differ by several hours. In the model both receive load from a Danish site between mid-spring and mid-autumn, in a daily [[Pattern Energy|pattern]] set by this lag, and tend to send load to Denmark in winter (page 10). With these two partners, the Danish site's cost falls from 174 to 157 euros/MWh at 10 percent flexibility and to 106 at 40 percent (page 10). (p. 11)
  > The two locations are approx. 2700 km apart, which results in a noticeable lag in solar generation peaks due to Earth’s rotation.
- In the case with sites in Denmark, Germany and Portugal, shifting in time moves load from night to daytime, when solar output is plentiful. The model requires each site's computing use to balance within the day, which limits how far this flexibility can help over longer periods. (p. 8)
  > show that the load is consistently shifted to the daytime
- The value of flexibility diminishes as more is added: the first 10 percent of flexible load can cut cost more than the next 10 percent. The average slope of 1.29 euros/MWh therefore understates the first steps and overstates the last ones (the second sentence is this reader's inference). (p. 12)
  > i.e., the first 10% of flexible loads can reduce costs more
- The matching rule counts hourly clean generation, plus net storage dispatch, plus grid imports weighted by the grid's hourly carbon-free share, minus excess output, against total load. Excess clean output does not count. Contracted generators must be additional and sit in the local bidding zone. In this study excess power also cannot be sold, only stored, matched by shifting load, or curtailed. (p. 4)
  > Excess electricity is not counted toward the CFE score and thus subtracted from the left-hand side
- Shifts between sites are modeled as virtual links that face no transmission limit. The only thing that holds them back is computing capacity: hourly load can rise or fall by at most the flexible share f of the requested load. (p. 6)
  > only source of [[Transmission Congestion|congestion]] for the virtual links is computing capacity constraints
- The authors do not include the cost or technical potential of making workloads flexible. They say the actual flexibility of data centers is not known with certainty and can vary significantly among facilities, and that the results are model-derived insights rather than quantitative projections. (p. 13)
  > seen with caution, i.e., as model-derived insights rather

## Mental Models

- **Three signals for a fleet on its own clean supply:** Once a fleet no longer leans on the grid, load should follow its own resources: go to the site with the better average wind or sun, use sites far enough apart that their wind does not move together, and follow the sun from east to west. Location and time of year decide which of the three leads.
- **Flexibility replaces overbuild:** Wind and solar cannot be dispatched and battery energy is relatively expensive, so matching a flat load in every hour takes a portfolio many times the load. Moving load toward hours and sites with plenty of output lets the buyer procure fewer turbines, panels and batteries. Much of the saving is capacity that is not bought.
- **A benefit to set against the cost of flexibility:** The model gives the benefit side only. A company can compare its own cost of making one more percentage point of load movable, in spare servers, delays or data transfer, with this figure. The comparison and the cost items are this reader's suggestion; the paper leaves flexibility costs out and calls for work on them.

## Limitations

- All results are simulated for Europe with 2025 cost assumptions in 2020 euros and one weather year, 2013. They are not measured savings and the paper has no US case.
- Costs and technical limits of flexible computing are not modeled, among them ramping, reliability and performance limits, which the authors name as further work.
- The demand profile is known in advance and the optimization covers the full year, so the savings assume a level of foresight that an operator would not have (the second part is this reader's inference).
- The clean portfolio is limited to [[Onshore Wind Power|onshore wind]], utility solar and batteries. [[Long-Duration Energy Storage|Long-duration storage]] and other clean firm sources are left out, and excess power cannot be sold, which affects both the cost level and the value of flexibility.
- Only a 100 percent hourly target is tested. The argument that grid signals lose value rests on that target.
- Assumptions for the main technologies are inputs, for example 612 euros/kW for solar, 1,077 euros/kW for onshore wind and 187 euros/kWh for [[Battery Energy Storage System|battery storage]] (page 17).
- In section 3.2 the text points to panels of Figure 3 where Figure 4 seems meant, and two panel titles in Figure 5 say wind while the data are solar. Values readable only from the charts were left out.

## Implications

- A buyer with an [[Hourly Matching|hourly matching]] goal should plan power contracts and load shifting together, because [[Load Flexibility|flexible load]] changes how much wind, solar and storage is needed.
- Sites 300 to 400 km apart already capture most of the benefit from wind diversity in this model; more distance pays only slightly, through the solar lag.
- Do not carry the 1.29 euros/MWh figure to US sites or to annual matching without a new model run (inference from the scope of the study).
- The authors suggest that companies looking to eliminate their carbon footprint consider these three factors when choosing locations for new data centers.

## Concepts

- [[Hourly Matching]]
- [[Load Flexibility]]
- [[Spatial Flexibility]]
- [[Temporal Flexibility]]
- [[Flexible Data Center]]
- [[Data Center]]
- [[Hyperscale Data Center]]
- [[Power Purchase Agreement]]
- [[Additionality]]
- [[Carbon Intensity]]
- [[Locational Marginal Pricing]]
- [[Capacity Factor]]
- [[Levelized Cost of Energy]]
- [[Battery Energy Storage System]]
- [[Renewable Curtailment]]
- [[Long-Duration Energy Storage]]
