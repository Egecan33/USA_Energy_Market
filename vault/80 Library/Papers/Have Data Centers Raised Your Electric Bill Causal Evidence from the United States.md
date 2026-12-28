---
type: paper
title: Have Data Centers Raised Your Electric Bill Causal Evidence from the United States
authors:
- Asa Watten
- John E T Bistline
- Geoffrey J. Blanford
year: 2026
venue: arXiv (Cornell University)
doi: 10.48550/arxiv.2606.19777
url: https://arxiv.org/abs/2606.19777
importance: recent
fulltext: true
pillars:
- retail-affordability
- demand-load-growth
- utilities-finance
tags:
- pillar/retail-affordability
- pillar/demand-load-growth
- pillar/utilities-finance
signal: 4
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

Asa Watten, John E T Bistline, Geoffrey J. Blanford (2026). *Have Data Centers Raised Your Electric Bill? Causal Evidence from the United States*. arXiv (Cornell University).

[doi:10.48550/arxiv.2606.19777](https://doi.org/10.48550/arxiv.2606.19777)

## Summary

The paper asks whether data centers have caused higher electricity bills. The authors start from cost structure. Retail rates recover average costs, and much of the power system is fixed cost. New lasting demand therefore lowers average prices if serving it costs less than the current average rate and new capacity can be built.

State correlations cannot settle the question, because developers choose where to build and may prefer places with cheap or quick power. The authors therefore use an instrument: the length of the 1947 interstate highway plan in each state. Highways guided fiber routes, and fiber attracts data centers. They argue the plan affects power prices only through population, economic activity and fiber, and they control for the first two.

Their preferred estimate is that doubling [[Data Center|data center]] capacity lowers average residential prices by 3.5%, with a wide interval of 1.4% to 12.1%. For 2019 to 2024 alone the effect is about half as large. Effects on commercial and industrial prices are substantially smaller.

Supporting evidence shows utility costs rising less than demand, and higher business demand going with lower residential prices. The authors note that the cost [[Pattern Energy|pattern]] also fits reverse causality.

The result has limits the authors state. Simple regressions give effects close to zero, year-to-year changes show no effect, the instrument is weak by a common rule of thumb in the main specification, and national effects such as gas prices are excluded. They warn that turbine and transformer shortages, tariffs, stalled permits or overbuilding for demand that never arrives could turn the effect around.

## Question

Did the growth of data centers cause average retail electricity prices in US states to rise or fall between 2015 and 2024?

## Method

Panel of contiguous US states for 2015 to 2024 (480 state-years), using [[Energy Information Administration|EIA]] Form 861 revenue and sales for bundled providers and [[S&P Global]] data on [[Data Center|data center]] capacity, without cryptocurrency sites. The outcome is log residential revenue with residential sales held fixed, which equals a change in average price. Data center capacity is instrumented with the length of the 1947 interstate highway plan, with controls for population and GDP and with year and region fixed effects. State fixed effects cannot be used with this instrument because it does not change over time. Separate descriptive regressions use [[FERC Form 1]] costs of 366 large investor-owned utilities. An appendix gives a cost model. All 45 pages were read; the appendix figures with commercial and industrial estimates did not extract.

## Findings

- In the preferred specification, a doubling of [[Data Center|data center]] capacity in a state lowers average residential retail prices by 3.5% for a given level of residential demand. The weak-instrument robust 95% interval runs from -12.1% to -1.4%. (p. 21)
  > a doubling of data center capacity causes residential retail prices to fall by 3.5% for a fixed level of residential demand
- Restricted to 2019 to 2024, the estimated effect is about half as large: a coefficient of -0.017 against -0.035 for the full sample, with a robust interval of -0.034 to -0.006. (p. 21)
  > the estimated effect is half as much as for the full sample
- The authors translate the main estimate this way: from 2019 to 2024 the average residential customer lived in a state where data center capacity grew 160%, which lowered their rates by 6%. This is an estimate of the effect of data centers alone, not an observed fall in bills. (p. 3)
  > which caused their rates to fall by 6%
- The size of the result depends on the instrument. Ordinary regressions give negative but small effects (-0.003 within states, -0.001 within regions), and the preferred instrumental variable estimate is about ten times larger. (p. 21)
  > is an order of magnitude larger than OLS and significant at the 0.1% level
- Estimates based on year-to-year changes show no effect at all, with narrow confidence intervals. The authors read this as a sign that the price-lowering effect takes time. (p. 21)
  > This suggests that the price decreasing effect of data centers takes time
- The identification rests on the 1947 interstate highway plan. Fiber lines usually follow interstate corridors and data centers follow fiber, so planned highway length predicts data center capacity. The authors argue that, with population and GDP controlled, the plan has no other route to today's electricity prices. (p. 16)
  > terrestrial fiber-optic infrastructure is typically located along interstate highway corridors
- The theory gives a test. With no limits on building new capacity, lasting new demand lowers average prices if the marginal variable cost of power plus the net cost of the capacity needed for adequacy is below the present average price. The authors expect this has held nearly everywhere. (p. 5)
  > is smaller than present average costs
- Worked example from the appendix, using 2014 to 2016 prices: Northeast wholesale power cost about 4 cents/kWh, against a retail average above 10 cents there and 12 cents nationally. With marginal cost at about half of average cost, 10% more demand should lower average prices by 5% when there is [[Effective Spare Capacity|spare capacity]]. (p. 36)
  > a 10% increase in demand should cause average prices to fall by 5% when there is excess capacity
- When new capacity is needed, the authors estimate the added cost at less than $0.04/kWh. They assume a combined-cycle gas plant with a fixed cost of about $0.02/kWh, a capital cost increase of about 60% from the recent supply shortage and a 15% [[Planning Reserve Margin|reserve margin]]. They call this comparable to recent highs in the [[Reliability Pricing Model|PJM capacity market]], and still well below average retail rates once energy cost is added. (p. 37)
  > the second term is less than $0.04 per kWh
- Across large investor-owned utilities, all four cost groups (operating and capital cost of generation and of networks) rise less than in proportion to demand. The authors say this fits economies of scale but also reverse causality, so it is supporting evidence and not proof. (p. 10)
  > a [[Pattern Energy|pattern]] consistent with economies of scale and also reverse-causality
- Within states, higher commercial and industrial demand goes with lower residential revenue for the same residential sales (coefficient -0.101). The authors see no sign of systematic [[Cost Shifting|cost shifting]] between customer classes. This is a correlation for all business demand, not only data centers. (p. 12)
  > a lack of systematic cost shifting between customer classes
- Estimated effects on commercial and industrial prices are substantially smaller than on residential prices. The authors take this to mean that the efficiency gains went mainly to residential customers. (p. 22)
  > the efficiency gains of the power system have mainly accrued to residential customers
- Adding controls for new wind, solar, gas and storage capacity leaves the estimate similar. The authors infer that the effect works partly outside the generation mix, most plausibly through better use of transmission and distribution capital. (p. 22)
  > most plausibly, economies of scale from improved T&D capital utilization
- The authors warn that the effect could reverse. Gas turbine backlogs, transformer shortages, solar tariffs and stalled federal approvals raise the cost of new supply, in some cases possibly above that of existing supply. If these limits are temporary, they say price increases can be avoided by delaying [[Interconnection|interconnection]] or charging the inflated added cost to data centers. (p. 1)
  > We caution that future supply constraints could reverse the effect
- The result depends on demand that lasts. If [[Computational Load|data center load]] falls well short of forecasts, utilities would have overbuilt and would spread fixed costs over fewer kWh, which reverses the mechanism. Even if the load does arrive, capacity built ahead of it could raise average costs for a time. The paper cites Kansas, Michigan and Delaware as states seeking minimum bills or long-term contracts from new [[Large Load|large loads]]. (p. 23)
  > utilities risk overbuilding capacity whose fixed costs would be spread across fewer kWhs
- The study excludes effects that reach all states at once, such as higher natural gas prices. The authors expect these were small, since data centers indirectly used about 2% of US gas in 2024 by their rough calculation. (p. 23)
  > our results exclude national-level effects of data center electricity demand such as natural gas price effects
- Citing [[Electric Power Research Institute|EPRI]], the paper puts data centers at about 4.5% of US electricity use in 2024, more than double their consumption five years earlier, and at a projected 9% to 17% by 2030. (p. 1)
  > to account for 9-17% by 2030
- US average electricity rates grew 5.2% a year from 2021 to 2024 while core consumer prices grew 5.8% and demand 1.5%, so real rates were flat on average. Increases were concentrated in the Northeast and on the West Coast. Virginia, where data centers use over 20% of electricity, saw increases similar to the average. (p. 2)
  > electricity rates grew at 5.2%, in line with the average annual increase in core consumer prices of 5.8%

## Mental Models

- **Compare added cost with the average rate:** New lasting load lowers average rates when the full added cost of serving it (energy plus any new capacity) is below today's average rate, and raises them when it is above. The question for any project is therefore which side of the average its added cost falls on, not whether wholesale prices rise.
- **Operating margin and build margin:** A hot afternoon moves the system up its existing supply curve and raises prices. A lasting load shift makes the system invest, which moves the curve outward. Studies based on short-run swings in demand see only the first effect and can mislead about long-lived loads.
- **Siting is a choice, so correlation misleads:** Developers may pick states where power will stay cheap, which makes data centers look harmless, or states where power is quick but costly, which makes them look harmful. The bias can run either way, so a comparison of states with and without data centers does not show cause.

## Limitations

- This is an arXiv preprint dated June 18, 2026. Two of the three authors work at [[Electric Power Research Institute|EPRI]] and one at Watershed. The paper cites an EPRI report that makes a version of the same argument.
- The instrument is weak by the usual rule of thumb in the preferred specification (first-stage F of 7.9 against a threshold of 10). The authors rely on tests that are robust to this, and the interval is wide.
- The instrument does not vary over time, so state fixed effects are dropped and results lean on region effects, population and GDP. If highway plans affect power prices by another route, such as industrial structure, the estimate would be biased (inference).
- Specifications disagree: close to zero in ordinary regressions, zero in year-to-year changes, and -1.7% to -3.5% per doubling in the instrumented versions.
- The outcome is a state average price for residential customers of bundled providers. The paper observes neither individual bills nor rate structures, so it cannot show effects near a specific cluster of data centers or in one utility's territory.
- National effects are excluded, and spillovers to neighboring states could not be measured reliably (first-stage F of 0.6).
- The 160% and 6% illustration for 2019 to 2024 matches the full-sample coefficient. With the paper's own 2019 to 2024 coefficient of -0.017 the same arithmetic would give roughly 3% (inference).
- The start year of the [[Data Center|data center]] measure is given as 2018 in the text on page 14 and as 2015 in the note to Table 2. The utility cost regressions use 414 to 440 observations although the text describes 366 utilities over ten years; the paper says only that the count depends on missing data.
- Within single utilities the cost estimates are imprecise; for generation capital cost the 95% interval for residential demand runs from -0.79 to 1.95.

## Implications

- Cite this as evidence on average residential rates through 2024. It does not test the effect of the multi-gigawatt requests now in utility forecasts.
- To judge a [[Large Load|new large load]], compare the added cost of energy, capacity and network with the utility's current average rate, and check whether new capacity can be built at a normal price.
- The benefit depends on load that arrives and stays, which supports the case for minimum bills and long-term commitments that some states are pursuing.
- The authors suggest the finding is encouraging for [[Heat Pump|heat pumps]] and electric vehicles as well, but they did not study load shape, which differs from that of data centers.

## Concepts

- [[Data Center]]
- [[Large Load Rate Impact]]
- [[Fixed Cost Offset]]
- Average Cost Dilution Test
- Power System Economies of Scale
- Highway Plan Instrument
- [[Cost Shifting]]
- [[Cost Causation]]
- [[Stranded Cost]]
- [[Speculative Load]]
- [[Minimum Bill]]
- [[Large Load Tariff]]
- [[Large Load Interconnection]]
- [[Short-Run Marginal Cost]]
- [[Average Retail Price]]
- [[Real Electricity Price]]
- [[Long-Term Load Forecast]]
- [[Capacity Market]]
- [[Combined-Cycle Gas Turbine]]
- [[Speed to Power]]
- [[Electrification]]
