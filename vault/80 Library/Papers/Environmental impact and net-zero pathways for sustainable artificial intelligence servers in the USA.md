---
type: paper
title: Environmental impact and net-zero pathways for sustainable artificial intelligence servers in the USA
authors:
- Tianqi Xiao
- Francesco Fuso Nerini
- H. Damon Matthews
- Massimo Tavoni
- Fengqi You
year: 2025
venue: Nature Sustainability
doi: 10.1038/s41893-025-01681-y
url: https://doi.org/10.1038/s41893-025-01681-y
importance: recent
fulltext: true
pillars:
- demand-load-growth
- environmental-markets
- data-analytics
tags:
- pillar/demand-load-growth
- pillar/environmental-markets
- pillar/data-analytics
signal: 4
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

Tianqi Xiao, Francesco Fuso Nerini, H. Damon Matthews, Massimo Tavoni, Fengqi You (2025). *Environmental impact and net-zero pathways for sustainable artificial intelligence servers in the USA*. Nature Sustainability.

[doi:10.1038/s41893-025-01681-y](https://doi.org/10.1038/s41893-025-01681-y)

## Summary

Xiao and co-authors project the energy, water and carbon footprint of operating AI servers in the United States from 2024 to 2030. They build server numbers from a supply bottleneck, the advanced chip-packaging capacity (CoWoS) controlled almost entirely by TSMC, and run five scenarios. Annual figures range from 147 to 245 TWh, 731 to 1,125 million m3 of water and 24 to 44 Mt CO2-equivalent, with a mid-case of 174 TWh, 860 million m3 and 26.8 Mt. Water used in generating the electricity makes up 71% of the water footprint.

The paper then tests three levers between best and worst cases. Facility efficiency matters most for on-site water. A cleaner or dirtier grid moves carbon by about -15% to +20% and water by only about 2% either way. Location has the widest range: concentrating servers in the best quarter of locations halves both footprints, while the worst quarter nearly doubles carbon and raises water by 354%. Low-carbon [[Conventional Hydropower|hydropower]] regions can carry high water footprints, so carbon-only siting can raise water use. The authors favor Texas, Montana, Nebraska and South Dakota.

Combined best practice cuts mid-case carbon by 73% and water by 86%, leaving about 11 Mt in 2030, which would need 28 GW of wind or 43 GW of solar to offset. The authors call this case extremely challenging, because of siting constraints and because industry efficiency is near its physical limits. They conclude that the sector is unlikely to meet its 2030 net-zero aims without heavy use of uncertain offsets and water restoration. Sensitivity tests move energy use by up to about 40%, with the US share of world servers the largest single driver.

## Question

How large will the energy, water and carbon footprint of US AI servers be from 2024 to 2030, how does it vary by place and scenario, and can efficiency, siting and grid decarbonization bring it to net zero by 2030?

## Method

Bottom-up scenario model, not an empirical estimate. Server shipments = CoWoS wafer capacity x share going to top-tier AI servers x sum over chip types of adoption share and units per wafer, divided by 8 GPUs per server. Server power = (maximum - idle) x utilization + idle. State-level [[Power Usage Effectiveness|PUE]] and WUE come from a hybrid thermodynamic and statistical model; grid carbon and water factors come from [[National Laboratory of the Rockies|NREL]]'s [[Regional Energy Deployment System|ReEDS]] model. Servers are allocated to states by building area of large data centers of [[Google]], [[Meta Platforms|Meta]], [[Microsoft]], [[Amazon|AWS]], [[xAI]] and [[Tesla]], held constant through 2030. Best and worst cases cover industry efficiency, siting (top and bottom 25% of locations) and grid mix (low and high renewable cost). Read in full: all 13 pages with text; supplementary information was not available.

## Findings

- Across five scenarios, US AI servers could have an annual water footprint of 731 to 1,125 million m3 and additional annual emissions of 24 to 44 Mt CO2-equivalent between 2024 and 2030, depending on how fast servers are deployed. Operations only; manufacturing emissions are excluded. (p. 1)
  > annual water footprint ranging from 731 to 1,125 million m3
- Mid-case annual figures for US AI servers are 174.1 TWh, 860.1 million m3 of water and 26.8 Mt CO2-equivalent; energy ranges from 147.3 to 244.9 TWh. These look like 2024 to 2030 averages, not 2030 levels: seven times 26.8 Mt is close to the seven-year total of 187.5 Mt shown in Fig. 5 (miner's check, not stated in the text). The authors say the highest scenario exceeds earlier forecasts for the whole US [[Data Center|data center]] market. (p. 3)
  > Mid-case: 174.1 Mid-case: 860.1 Mid-case: 26.8
- In the model, 71% of the AI server water footprint is indirect, from generating the electricity, and 29% is direct on-site use. (p. 2)
  > indirect water footprint contributes 71% of total, with [[Direct Use of Electricity|direct use]] at 29%
- Server supply is modelled from a manufacturing bottleneck: CoWoS chip packaging, a process controlled almost entirely by TSMC. Its capacity, the share going to top-tier AI servers (40% in 2022, 54.3% in 2025 and held there), chips per wafer and rated power per chip set the installed AI server capacity. (p. 10)
  > AI servers by examining a critical manufacturing bottleneck: the CoWoS
- Server electricity use follows a linear rule: power = (maximum - idle) x utilization + idle. Processor utilization is the utilization of active GPUs times the share of GPUs active: 50% x 50% = 25% for inference and 80% x 90% = 72% for training. The base case gives 30% of computing capacity to training and 70% to inference. Idle and maximum power are 23% and 88% of rated power, as labelled in Fig. 6. (p. 10)
  > set as 25% and 72%, respectively
- Best industry practice across facility and server measures cuts mid-case energy by about 12%, water by 32% and carbon by 11%. Better water efficiency (WUE) alone gives over 29% less total water; better power efficiency ([[Power Usage Effectiveness|PUE]]) alone gives over 7% less energy and carbon. (p. 5)
  > carbon drawn from the existing potential are about 12%, 32% and 11%
- Two technologies have small effects by 2030. Full adoption of server utilization optimization cuts all footprints by 5.5%, while frozen adoption adds 7.3%. The best advanced liquid cooling case saves about 1.7% of energy, 2.4% of water and 1.6% of carbon. (p. 2)
  > representing total adoption by 2030, results in a 5.5% reduction in all
- Siting has the widest modelled range. Placing servers in the best 25% of locations cuts carbon by 49% and water by 52%; placing them in the worst 25% raises carbon by 90% and water by 354%. (p. 7)
  > a 52% reduction and a 354% increase in water footprints, respectively
- Low-carbon and low-water siting can conflict. West Coast and New England locations suit carbon reduction but raise the water footprint, mainly because [[Conventional Hydropower|hydropower]] loses large volumes of water through evaporation, which counts as indirect water use of the servers. (p. 5)
  > driver behind is the adoption of hydropower, which consumes large
- Taken alone, the high renewable cost grid scenario raises AI server carbon by 20% and water by 2.0%, while the low renewable cost scenario cuts carbon by over 15% and water by 2.5%. The grid mix is a carbon lever far more than a water lever here. (p. 5)
  > indicates a 20% increase in carbon emissions alongside a 2.0%
- Combined best practice cuts carbon by up to 73% and water by up to 86% in the mid-case. In Fig. 5 the 2024 to 2030 carbon total of 187.5 Mt falls by 91.7 Mt from location, 24.8 Mt from the grid and 21.2 Mt from industry efficiency, leaving 49.9 Mt. The body text lists the grid and location amounts in the opposite order, so the figure is used here. (p. 8)
  > Location: –91.7 Residual: –49.9
- Even with best practice, about 11 Mt of carbon would remain in 2030, needing 28 GW of wind or 43 GW of solar to offset fully. The authors note that AI companies already claim over 13 GW of renewables, so the residual could stay manageable with further expansion, but they say reaching this best case could be extremely challenging. (p. 7)
  > emissions by 2030, requiring 28 GW of wind or 43 GW of solar to fully
- Under worst practice, even the low-demand scenario leaves 71 Mt of carbon and over 5,224 million m3 of water a year by 2030, which the authors consider nearly impossible to compensate fully in a short period. (p. 7)
  > 71 Mt annual residual carbon emissions and over 5,224 million m3
- The authors judge the US AI server industry unlikely to meet its net-zero aims by 2030 without substantial reliance on highly uncertain [[Carbon Credit|carbon offset]] and water restoration mechanisms. (p. 1)
  > unlikely to meet its net-zero aspirations by 2030 without substantial reliance on highly uncertain carbon
- The authors rate Texas, Montana, Nebraska and South Dakota as optimal for AI servers because of abundant renewables, low water scarcity and favorable projected intensities. (p. 8)
  > states—Texas, Montana, Nebraska and South Dakota—is optimal, given
- The siting plan meets grid limits. Texas may have to serve an additional 74 to 178 TWh of AI demand, possibly more than its current renewable generation of 139 TWh, which would need new renewables and transmission already constrained by [[Transmission Congestion|congestion]]. Montana, Nebraska and South Dakota host minimal data center capacity and would need broadband and security upgrades, which add emissions and capital costs. (p. 8)
  > strategy, may need to support an additional 74–178 TWh of AI server
- The largest single sensitivity in Fig. 6 is the share of world AI servers installed in the United States. The base is 53%; moving it to 30% or 70% changes energy, water and carbon by -43.4% or +32.1%. Server lifetime, packaging share, idle and maximum power, and training share move results less. (p. 9)
  > US allocation ratio (%): 30, 53, 70
- The authors' policy proposals are public-private partnerships with local governments, tax exemptions for related facilities, third-party verification of offsets, real-time monitoring by government and industry, and AI-specific benchmarks for energy, water and carbon. They add that co-locating load with generation should not crowd out renewable investment. (p. 9)
  > suggest the data-centre industry establish AI-specific benchmarks for

## Mental Models

- **Forecast load from the supply bottleneck:** Instead of extrapolating demand for AI, count how many servers the tightest manufacturing step can produce, multiply by power per server and utilization, then allocate to places. The result depends on that step staying the bottleneck, which the authors list as an uncertainty.
- **Three levers, two footprints:** Split a [[Data Center|data center]] footprint into facility efficiency, location and grid mix, and test each against carbon and water separately. In this model efficiency acts mainly on on-site water, grid mix mainly on carbon, and location on both, sometimes in opposite directions.
- **Efficiency can rebound:** Lower computing cost per task can raise the number of tasks. The high-application scenario pairs lower server power with higher chip output to represent this, so better hardware does not guarantee a smaller footprint.

## Limitations

- Every headline figure is a scenario output. The authors say official supply-chain reports on AI server units remain largely opaque and that they relied on public industry reports, not commercial data.
- Scope 3 (manufacturing and embodied water and carbon) is excluded, and on-site carbon is treated as typically negligible.
- The AI [[Data Center|data center]] location mix is held constant from 2024 to 2030, based on building area of a few large operators. The best and worst siting cases therefore move servers in the model without modelling power availability, land, latency or grid connection time.
- Cooling specifications of AI data centers are unknown, so base [[Power Usage Effectiveness|PUE]] and WUE are averages of modelled best and worst cases, not measurements.
- The linear link between GPU utilization and server power is assumed from a limited number of case studies; the authors say systematic GPU-specific validation is still limited.
- Inconsistencies in the text: page 7 lists the spatial and grid reductions as 25 and 92 Mt, while Fig. 5 shows location 91.7 and grid 24.8; the same page gives a 186 Mt base where the figure shows 187.5; page 10 pairs maximum and idle power with 23% and 88%, while Fig. 6 shows 23% idle and 88% maximum.
- The text says sensitivities reach up to 40%, while Fig. 6 shows -43.4% for the US allocation ratio.
- The caption of Fig. 1a says accumulative capacity but the panel is labelled annual shipment capacity, so its GW values are not used here.
- Model innovation, new bottlenecks beyond CoWoS, market forces and geopolitics are named as unmodelled uncertainties. Supplementary information, which holds much of the input detail, was not read.

## Implications

- Siting comparisons for data centers should report water and carbon side by side, because [[Conventional Hydropower|hydropower]]-heavy regions can score well on one and badly on the other.
- On-site cooling water covers less than a third of the modelled water footprint, so facility water reports alone understate it.
- Net-zero claims for 2030 in this sector rest on offsets, power purchase agreements and water restoration in the authors' reading, so the quality of those instruments matters.
- When citing the headline ranges, say that they are annual scenario values for 2024 to 2030 for operating AI servers only, not for all data centers.

## Concepts

- [[Data Center]]
- [[Computational Load]]
- Water Usage Effectiveness
- Water Footprint of Electricity Use
- [[Power Usage Effectiveness]]
- [[Carbon Intensity]]
- [[Scope 2 Emissions]]
- [[Carbon Credit]]
- Chip-Supply [[Long-Term Load Forecast|Load Forecast]]
- [[Capacity Expansion Model]]
- [[Conventional Hydropower]]
- [[AI Training Workload]]
- [[AI Inference Workload]]
