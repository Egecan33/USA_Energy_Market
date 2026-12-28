---
type: episode
title: Catalyst with Shayle Kann 2024-06-13 Under the hood of data center power demand
show: Catalyst with Shayle Kann
date: '2024-06-13'
duration_min: 43
episode_url: https://traffic.megaphone.fm/PSMI9293198780.mp3?updated=1718287360
transcript: '[[Catalyst with Shayle Kann 2024-06-13 Under the hood of data center power demand (Transcript)]]'
guests:
- Brian Janous
pillars:
- demand-load-growth
- storage-flexibility
- transmission-interconnection
- utilities-finance
tags:
- pillar/demand-load-growth
- pillar/storage-flexibility
- pillar/transmission-interconnection
- pillar/utilities-finance
signal: 4
sources:
- '[[Catalyst with Shayle Kann 2024-06-13 Under the hood of data center power demand (Transcript)]]'
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

> Former [[Microsoft Energy|Microsoft energy]] chief Brian Janous says [[Data Center|data center]] demand is real even after removing zombie requests, and that data centers can connect sooner by using on-site assets to stay off the [[Peak Demand|system peak]].

[[Catalyst with Shayle Kann]] · 2024-06-13 · Guests: [[Brian Janous]] (Co-founder; former vice president of energy at [[Microsoft]], Cloverleaf Infrastructure) · [Listen](https://traffic.megaphone.fm/PSMI9293198780.mp3?updated=1718287360) · [[Catalyst with Shayle Kann 2024-06-13 Under the hood of data center power demand (Transcript)|Transcript]]

## Summary

Shayle Kann talks with Brian Janous, who ran energy at [[Microsoft]] for almost 12 years and co-founded Cloverleaf Infrastructure, which develops sites for large power users. Janous describes how the question changed after 2022. A cloud region used to need a few hundred megawatts, while [[AI Training Workload|AI training]] must sit on one campus or close together, so companies began looking for single points on the grid that could supply a gigawatt. That led them to [[American Electric Power|AEP]] and its 765-kilovolt lines. He says AEP's queue of 80 to 90 GW is far above real demand, but that the real part almost certainly exceeds 10 GW, which is still huge. The binding problem is peak: 10 GW of [[Firm Load Adjustment|firm load]] needs at least 10 GW of new peak capacity plus reserves. Janous doubts that training will be widely curtailed, because expensive servers need high utilization, though avoiding a few peak hours a year may be possible. He rejects going off-grid this decade, since that mostly means moving from the power grid to the gas grid. He prefers two other routes. Data centers already own generators and batteries that could serve the grid, as in Dublin, where new data centers must be dispatchable to get a connection. Utilities can also get more from existing lines, which goes against their habit of growing [[Rate Base|rate base]] but helps them win customers. On climate, he says the hyperscalers' targets are probably not achievable on the timelines they set and that clean power now ranks behind getting power at all. More efficient chips will not help, he argues, because companies will use the savings to build more powerful models at the same site.

## Why It Matters

It frames [[Large Load|large load]] connection as a peak problem that can be negotiated, with Dublin as a working case of dispatchability in return for a connection. The recording is from June 2024, so its queue and forecast figures are a dated snapshot. Janous now develops sites for large loads and talks with utilities about these solutions, which gives him an interest in the view that flexibility and better use of existing lines are the answer. Janous also mentions that a portfolio company of Kann's firm, Energy Impact Partners, works on the behind-the-meter approach he recommends.

## Episode Map

- [[Catalyst with Shayle Kann 2024-06-13 Under the hood of data center power demand (Transcript)#^t000509|5:09]] **Inside [[Microsoft]] as AI arrived:** Janous recalls how questions about [[Data Center|data center]] size changed in 2022 and power became the main worry.
- [[Catalyst with Shayle Kann 2024-06-13 Under the hood of data center power demand (Transcript)#^t000832|8:32]] **From cloud regions to gigawatt campuses:** Training models need low latency inside one site, which forces very [[Large Load|large loads]] onto single grid points.
- [[Catalyst with Shayle Kann 2024-06-13 Under the hood of data center power demand (Transcript)#^t001144|11:44]] **Zombie requests and [[American Electric Power|AEP]]:** Queues overstate demand, but the real part is still very large and concentrated along AEP's 765-kilovolt lines.
- [[Catalyst with Shayle Kann 2024-06-13 Under the hood of data center power demand (Transcript)#^t001701|17:01]] **Why data centers need such high availability:** Cloud applications sit in a physical region; diesel backup standards date from smaller sites.
- [[Catalyst with Shayle Kann 2024-06-13 Under the hood of data center power demand (Transcript)#^t002118|21:18]] **Can [[AI Training Workload|AI training]] be curtailed:** Training is a [[Batch Study|batch process]], but the cost of servers pushes operators toward constant use.
- [[Catalyst with Shayle Kann 2024-06-13 Under the hood of data center power demand (Transcript)#^t002642|26:42]] **Three options for getting power sooner:** Janous dismisses going off-grid and favors on-site assets that serve the grid and better use of the utility system.
- [[Catalyst with Shayle Kann 2024-06-13 Under the hood of data center power demand (Transcript)#^t003303|33:03]] **Utility incentives:** Spending less runs against [[Rate Base Growth|rate base growth]], but faster connection helps a utility win large customers.
- [[Catalyst with Shayle Kann 2024-06-13 Under the hood of data center power demand (Transcript)#^t003534|35:34]] **Climate targets against speed:** Targets set before AI and queue delays are probably out of reach on time, and power now comes before clean power.
- [[Catalyst with Shayle Kann 2024-06-13 Under the hood of data center power demand (Transcript)#^t004052|40:52]] **Why efficiency will not reduce demand:** A better chip means a more powerful data center at the same site, not a smaller one.

## Key Claims

- [[American Electric Power|AEP]]'s reported 80 to 90 GW of [[Large Load|large load]] requests in 2024 was far above real demand because many were zombie requests, but Janous judged the real demand to be almost certainly above 10 GW. (Brian Janous, [[Catalyst with Shayle Kann 2024-06-13 Under the hood of data center power demand (Transcript)#^t001350|Catalyst with Shayle Kann 13:50]]; opinion, medium confidence)
  > there is still an extraordinarily large amount of demand inside of that system, and it is in excess of 10 gigawatts almost certainly
- The forecast of [[Data Center|data center]] demand in AEP's territory for 2030 rose from about 4 GW in January 2024 to nearly 15 GW by May 2024. (Brian Janous, [[Catalyst with Shayle Kann 2024-06-13 Under the hood of data center power demand (Transcript)#^t001453|Catalyst with Shayle Kann 14:53]]; number, high confidence)
  > [[PJM Interconnection|PJM]] had roughly four gigawatts of anticipated data center demand for AEP by 2030. And by May, AEP revised that up to closer to 15
- Hyperscalers clustered along AEP's 765-kilovolt lines because it was the place in the US that could most easily supply a gigawatt to a single site; other developers followed and swelled the queue. (Brian Janous, [[Catalyst with Shayle Kann 2024-06-13 Under the hood of data center power demand (Transcript)#^t001350|Catalyst with Shayle Kann 13:50]]; mechanism, high confidence)
  > everyone sort of went to the one place in the country that could most easily support that. And that of course is AEP
- [[AI Training Workload|AI training]] pushed demand toward gigawatt-scale single sites because a training model needs very low latency and has to run in one building, one campus or sites very close together. (Brian Janous, [[Catalyst with Shayle Kann 2024-06-13 Under the hood of data center power demand (Transcript)#^t001038|Catalyst with Shayle Kann 10:38]]; mechanism, medium confidence)
  > you can't have a training model that exists across multiple regions because there's a very low latency requirement for that model
- [[Microsoft]] moved to a power-first approach to choosing data center sites about two years before generative AI took off, because yearly additions had grown from tens or hundreds of megawatts toward gigawatts. (Brian Janous, [[Catalyst with Shayle Kann 2024-06-13 Under the hood of data center power demand (Transcript)#^t000610|Catalyst with Shayle Kann 6:10]]; fact, high confidence)
  > we had really shifted our strategy towards a power, sort of power first approach to how we thought about siding
- The standard of 48 hours of diesel backup at data centers is partly a relic of small sites on distribution lines; most large data centers now connect at very high voltage, where supply is more reliable, so there is probably some room to flex. (Brian Janous, [[Catalyst with Shayle Kann 2024-06-13 Under the hood of data center power demand (Transcript)#^t001803|Catalyst with Shayle Kann 18:03]]; mechanism, medium confidence)
  > that backup is probably a bit of a relic because when we first started building these data centers 15 years ago, most of them were relatively small
- AI training is a [[Batch Study|batch process]] that could in theory pause, but servers cost so much that operators want very high utilization, so training may avoid a few peak hours a year and will not follow wind or solar output. (Brian Janous, [[Catalyst with Shayle Kann 2024-06-13 Under the hood of data center power demand (Transcript)#^t002221|Catalyst with Shayle Kann 22:21]]; mechanism, medium confidence)
  > they're not curtailable loads in the sense of you're gonna follow the sun with a training model
- [[AI Inference Workload|AI inference]] needs high availability much like search or other cloud services, because users expect an immediate answer, so it offers less flexibility than training. (Brian Janous, [[Catalyst with Shayle Kann 2024-06-13 Under the hood of data center power demand (Transcript)#^t002221|Catalyst with Shayle Kann 22:21]]; mechanism, high confidence)
  > those applications are still going to require a very high availability, similar to what what you would expect in normal cloud applications
- The utility's problem with new data centers is [[Peak Demand|system peak]]: connecting 10 GW of firm around-the-clock load raises system peak by 10 GW and requires that much new peak capacity plus a [[Planning Reserve Margin|reserve margin]]. (Brian Janous, [[Catalyst with Shayle Kann 2024-06-13 Under the hood of data center power demand (Transcript)#^t002539|Catalyst with Shayle Kann 25:39]]; mechanism, high confidence)
  > it needs 10 gigawatts of new peak capacity to support their because they just increased their system peak by 10 gigawatts
- Taking a large data center off-grid this decade is not a real solution: it usually means a gas plant, which swaps the power grid for a gas grid with its own constraints and questions about firm supply. (Brian Janous, [[Catalyst with Shayle Kann 2024-06-13 Under the hood of data center power demand (Transcript)#^t002743|Catalyst with Shayle Kann 27:43]]; opinion, medium confidence)
  > I'm gonna go from connecting to the power grid to connecting to the gas grid, which in and of itself also has constraints on it
- Data centers are already [[Microgrid|microgrids]] with generators and battery backup, but as of 2024 using those assets to serve the grid had been done without becoming normal practice. (Brian Janous, [[Catalyst with Shayle Kann 2024-06-13 Under the hood of data center power demand (Transcript)#^t002946|Catalyst with Shayle Kann 29:46]]; fact, high confidence)
  > it hasn't become normalized that data center behind the meter assets really become grid assets
- Dublin's grid operator was moving toward a [[Data Center Moratorium|data center moratorium]], and industry persuaded it to require dispatchability in exchange for a connection, so new data centers there install gas generators behind the meter to stay off the peak. (Brian Janous, [[Catalyst with Shayle Kann 2024-06-13 Under the hood of data center power demand (Transcript)#^t003049|Catalyst with Shayle Kann 30:49]]; fact, high confidence)
  > require data centers to be dispatchable in exchange for a grid connection
- Utilities have been motivated to spend as much as possible on infrastructure to grow [[Rate Base|rate base]], so low-cost upgrades to existing lines go against habit. The incentive to accept them is winning large customers faster than other utilities. (Brian Janous, [[Catalyst with Shayle Kann 2024-06-13 Under the hood of data center power demand (Transcript)#^t003303|Catalyst with Shayle Kann 33:03]]; mechanism, medium confidence)
  > utilities have been motivated to spend as much money as possible on infrastructure because they want to put that in a rate base and make money at it
- Not every utility has a tariff for dispatchable load, so attracting multi-gigawatt customers requires regulatory innovation in service levels and in how the utility recovers its costs. (Brian Janous, [[Catalyst with Shayle Kann 2024-06-13 Under the hood of data center power demand (Transcript)#^t003408|Catalyst with Shayle Kann 34:08]]; opinion, medium confidence)
  > not every utility has a dispatchable tariff, right
- Reducing data centers' contribution to peak demand is probably the best way to avoid more fossil fuel plants, since utilities were revising resource plans to add or extend them in order to meet peak. (Brian Janous, [[Catalyst with Shayle Kann 2024-06-13 Under the hood of data center power demand (Transcript)#^t003845|Catalyst with Shayle Kann 38:45]]; opinion, medium confidence)
  > if there are a way to reduce that contribution to peak demand, that's probably the best way to avoid further additions
- Hyperscalers' order of priorities changed: a few years before 2024, zero-carbon energy from the first day was becoming non-negotiable; now they need power first and a line of sight to clean supply later. Janous had left Microsoft and calls this his perception. (Brian Janous, [[Catalyst with Shayle Kann 2024-06-13 Under the hood of data center power demand (Transcript)#^t004052|Catalyst with Shayle Kann 40:52]]; opinion, medium confidence)
  > we need power now and we need a path to get lots of it
- More efficient chips will not cut data center power demand: a company that finds a 3 GW site would use a chip twice as efficient to build a data center twice as powerful, not a 1.5 GW one. (Brian Janous, [[Catalyst with Shayle Kann 2024-06-13 Under the hood of data center power demand (Transcript)#^t004154|Catalyst with Shayle Kann 41:54]]; opinion, medium confidence)
  > They're gonna build a three gigawatt data center that is twice as powerful as the one they thought they were gonna build

## Numbers

| Metric | Value | Unit | As of | Region | Speaker | Source |
| --- | --- | --- | --- | --- | --- | --- |
| [[Large Load\|Large load]] requests in [[American Electric Power\|AEP]]'s queue, as cited in the conversation | 80 to 90 | GW | 2024 | AEP territory | Brian Janous | [[Catalyst with Shayle Kann 2024-06-13 Under the hood of data center power demand (Transcript)#^t001246\|Catalyst with Shayle Kann 12:46]] |
| AEP [[Data Center\|data center]] demand expected by 2030, January 2024 forecast | about 4 | GW | 2024-01 | AEP territory, [[PJM Interconnection\|PJM]] | Brian Janous | [[Catalyst with Shayle Kann 2024-06-13 Under the hood of data center power demand (Transcript)#^t001453\|Catalyst with Shayle Kann 14:53]] |
| AEP data center demand expected by 2030, May 2024 revision | closer to 15 | GW | 2024-05 | AEP territory, PJM | Brian Janous | [[Catalyst with Shayle Kann 2024-06-13 Under the hood of data center power demand (Transcript)#^t001453\|Catalyst with Shayle Kann 14:53]] |
| Total US [[Computational Load\|data center load]], approximate and possibly a year or two old | about 20 | GW | 2023 | United States | Shayle Kann | [[Catalyst with Shayle Kann 2024-06-13 Under the hood of data center power demand (Transcript)#^t001554\|Catalyst with Shayle Kann 15:54]] |
| Size of a big cloud region at the end of the 2010s | a few hundred | MW | 2019 | Global | Brian Janous | [[Catalyst with Shayle Kann 2024-06-13 Under the hood of data center power demand (Transcript)#^t000832\|Catalyst with Shayle Kann 8:32]] |
| Diesel backup standard at early data centers | 48 | hours |  |  | Brian Janous | [[Catalyst with Shayle Kann 2024-06-13 Under the hood of data center power demand (Transcript)#^t001912\|Catalyst with Shayle Kann 19:12]] |
| Data center share of Ireland's electricity | almost 20 | percent | 2024 | Ireland | Brian Janous | [[Catalyst with Shayle Kann 2024-06-13 Under the hood of data center power demand (Transcript)#^t003049\|Catalyst with Shayle Kann 30:49]] |
| Increase in [[Microsoft]]'s emissions since its climate commitment | 30 | percent | 2024 | Global | Shayle Kann | [[Catalyst with Shayle Kann 2024-06-13 Under the hood of data center power demand (Transcript)#^t003534\|Catalyst with Shayle Kann 35:34]] |

## Mental Models

- **Queue, haircut, still huge:** Discount a [[Load Interconnection Queue|load queue]] heavily for speculative requests, then compare what remains with the system it must connect to. [[American Electric Power|AEP]]'s likely 10 GW was about one eighth of its queue and still about half of all US [[Computational Load|data center load]] at the time. (Shayle Kann, [[Catalyst with Shayle Kann 2024-06-13 Under the hood of data center power demand (Transcript)#^t001453|Catalyst with Shayle Kann 14:53]])
- **High capital cost means high utilization:** Any asset with a very high upfront cost, such as a nuclear plant, an electrolyzer or a GPU cluster, will be run as much as possible. Expect flexibility from it only in a few hours, or when the alternative is years of waiting. (Brian Janous, [[Catalyst with Shayle Kann 2024-06-13 Under the hood of data center power demand (Transcript)#^t002435|Catalyst with Shayle Kann 24:35]])
- **A [[Data Center|data center]] is a power plant with servers attached:** Look at a data center as generation and storage that happen to sit beside computers. The question then becomes what those assets could do for the grid in the hours when it is short. (Brian Janous, [[Catalyst with Shayle Kann 2024-06-13 Under the hood of data center power demand (Transcript)#^t002846|Catalyst with Shayle Kann 28:46]])

## Predictions

- [ ] [[American Electric Power|AEP]] will not connect 90 GW of requested [[Large Load|large load]] within ten years of June 2024. **Deadline:** 2034. (Brian Janous, [[Catalyst with Shayle Kann 2024-06-13 Under the hood of data center power demand (Transcript)#^t001246|Catalyst with Shayle Kann 12:46]])
  > There's no reason to believe that AEP is gonna connect 90 gigawatts in the next 10 years
- [ ] The major tech companies will probably miss the climate targets they set for around 2030. **Deadline:** 2030. (Brian Janous, [[Catalyst with Shayle Kann 2024-06-13 Under the hood of data center power demand (Transcript)#^t003744|Catalyst with Shayle Kann 37:44]])
  > those targets are probably not achievable in the time horizons that they had all set

## Disagreements

- **Whether chip efficiency will erase [[Data Center|data center]] [[Load Growth|demand growth]]:** Efficiency gains go into more computing at the same site, so they will not reduce power demand in this case. Against: Skeptics, described by Kann, who say efficiency will erase most of the growth (Brian Janous, [[Catalyst with Shayle Kann 2024-06-13 Under the hood of data center power demand (Transcript)#^t004154|Catalyst with Shayle Kann 41:54]])
- **Whether [[AI Training Workload|AI training]] is a highly curtailable load:** The idea is somewhat overblown, because the cost of servers rules out running only when wind or solar is available. Against: The common argument that training models, like crypto mining, can be switched off at will (Brian Janous, [[Catalyst with Shayle Kann 2024-06-13 Under the hood of data center power demand (Transcript)#^t002221|Catalyst with Shayle Kann 22:21]])
- **Whether data centers should go off-grid:** There is no true off-grid option at 500 MW to 1 GW this decade; gas still depends on a grid, and nuclear will not arrive within two to four years. Against: The frequent suggestion that data centers should simply make their own power (Brian Janous, [[Catalyst with Shayle Kann 2024-06-13 Under the hood of data center power demand (Transcript)#^t002743|Catalyst with Shayle Kann 27:43]])

## Concepts

- [[Data Center]]
- [[Hyperscale Data Center]]
- [[AI Training Workload]]
- [[AI Inference Workload]]
- [[Load Interconnection Queue]]
- [[Speculative Load]]
- [[765-Kilovolt Transmission]]
- [[Peak Demand]]
- [[Planning Reserve Margin]]
- [[Flexible Data Center]]
- [[Behind-the-Meter Storage]]
- [[Behind-the-Meter Gas Generation]]
- [[Off-Grid Data Center]]
- [[Data Center Moratorium]]
- [[Large Load Tariff]]
- [[Grid-Enhancing Technology]]
- [[Averch-Johnson Effect]]
- [[Speed to Power]]
- [[Long-Term Load Forecast]]

## Entities

- [[Microsoft]] (company)
- Cloverleaf Infrastructure (company)
- [[American Electric Power]] (company)
- [[PJM Interconnection]] (market)
- Brian Janous (person)
- Shayle Kann (person)
- [[NVIDIA]] (company)
- [[Meta Platforms]] (company)

## Referenced Sources

- [[Powering Intelligence Analyzing Artificial Intelligence and Data Center Energy Consumption|Powering Intelligence: Analyzing Artificial Intelligence and Data Center Energy Consumption]], [[Electric Power Research Institute]] (report, [[Catalyst with Shayle Kann 2024-06-13 Under the hood of data center power demand (Transcript)#^t000204|Catalyst with Shayle Kann 2:04]])

## Open Questions

- How many hours a year would operators of training clusters accept shutting down in return for a connection years earlier?
- Could a US utility copy Dublin's rule of dispatchability in exchange for a connection?
- What return would make a utility prefer squeezing more from existing lines over building a new plant?
- How much of the diesel backup at data centers connected at high voltage is still needed?
- If zero-carbon supply comes later than the load, who tracks whether it arrives?
