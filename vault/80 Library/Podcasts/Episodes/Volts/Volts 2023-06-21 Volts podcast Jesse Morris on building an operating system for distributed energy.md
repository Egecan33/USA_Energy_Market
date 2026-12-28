---
type: episode
title: Volts 2023-06-21 Volts podcast Jesse Morris on building an operating system for distributed energy
show: Volts
date: '2023-06-21'
duration_min: 71
episode_url: https://www.volts.wtf/p/volts-podcast-jesse-morris-on-building
transcript: '[[Volts 2023-06-21 Volts podcast Jesse Morris on building an operating system for distributed energy (Transcript)]]'
guests:
- Jesse Morris
pillars:
- storage-flexibility
- grid-fundamentals
- data-analytics
- wholesale-design
- environmental-markets
tags:
- pillar/storage-flexibility
- pillar/grid-fundamentals
- pillar/data-analytics
- pillar/wholesale-design
- pillar/environmental-markets
signal: 3
sources:
- '[[Volts 2023-06-21 Volts podcast Jesse Morris on building an operating system for distributed energy (Transcript)]]'
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

> Energy Web's Jesse Morris argues that home batteries, EVs and solar are underused because grid operators cannot see or trust them, and that a shared open-source digital identity for each device should come before market design.

[[Volts]] · 2023-06-21 · Guests: [[Jesse Morris]] (Chief executive, Energy Web) · [Listen](https://www.volts.wtf/p/volts-podcast-jesse-morris-on-building) · [[Volts 2023-06-21 Volts podcast Jesse Morris on building an operating system for distributed energy (Transcript)|Transcript]]

## Summary

David Roberts interviews Jesse Morris, head of the nonprofit Energy Web, about a missing layer of software in the grid. Although published in June 2023, the conversation appears to date from 2022, since Morris refers to 2022 as the present. The problem is visibility. Utilities read a meter but do not know what sits behind it, so [[Behind-the-Meter Solar|rooftop solar]] looks like falling demand and demand becomes harder to predict. In parts of Australia, operators need to switch off exporting solar systems and mostly lack a tool to do it. Meanwhile the devices earn little: Morris counts at least eight programs in California with no common protocol, and says batteries bought to cut demand charges sat unused 95% of the time. Energy Web's answer is a digital identity for each device, customer and company, like a passport, with a fingerprint of that identity stored on a blockchain so that rival organizations can trust it without one central database. Morris is modest about the technology, joking that the group found 200 ways not to use it. The lead project is a data exchange in Australia with the market operator and four aggregators, meant to let devices serve both the local network and the wholesale market without being counted twice. He concedes there is no five-year record. On market design, he says the software fits either model, but he leans toward local markets run at the distribution level over direct wholesale bidding by millions of devices, without claiming to know which will win. He also wants regulators to make utilities map the devices on their networks before writing resource plans. [[Frequency Regulation|Regulation]], which he says also has to change, gets little detail, and his group sells services built on the software it promotes.

## Why It Matters

It names a practical barrier behind the slow growth of [[Virtual Power Plant|virtual power plants]] and [[FERC Order 2222|Order 2222]] participation: no shared record of which device is enrolled where. The case for visibility does not rest on the blockchain, and Morris says he does not mind whether his group or another builds the shared system. Later results from the Australian pilot would be the real test.

## Episode Map

- [[Volts 2023-06-21 Volts podcast Jesse Morris on building an operating system for distributed energy (Transcript)#^p0005|¶5]] **What counts as a [[Distributed Energy Resource|distributed resource]]:** Any device that uses, stores or makes electricity and can be flexed, mostly out of the utility's sight.
- [[Volts 2023-06-21 Volts podcast Jesse Morris on building an operating system for distributed energy (Transcript)#^p0010|¶10]] **The cost of not seeing:** Hidden devices make demand less predictable, and some operators cannot turn off surplus solar.
- [[Volts 2023-06-21 Volts podcast Jesse Morris on building an operating system for distributed energy (Transcript)#^p0021|¶21]] **Rules and technology both lag:** Morris splits the barriers in two and works on the technology one.
- [[Volts 2023-06-21 Volts podcast Jesse Morris on building an operating system for distributed energy (Transcript)#^p0035|¶35]] **Digital identities:** Each device, person and company gets a passport-like identity that others can check.
- [[Volts 2023-06-21 Volts podcast Jesse Morris on building an operating system for distributed energy (Transcript)#^p0058|¶58]] **What the blockchain is for:** It anchors identities so that many organizations can trust them without a central database.
- [[Volts 2023-06-21 Volts podcast Jesse Morris on building an operating system for distributed energy (Transcript)#^p0069|¶69]] **Australia as the test case:** A data exchange links distribution utilities, aggregators and the market operator.
- [[Volts 2023-06-21 Volts podcast Jesse Morris on building an operating system for distributed energy (Transcript)#^p0098|¶98]] **Certificates, bitcoin miners and [[Hourly Matching|hourly matching]]:** The same tracking is applied to renewable certificates and 24/7 claims.
- [[Volts 2023-06-21 Volts podcast Jesse Morris on building an operating system for distributed energy (Transcript)#^p0114|¶114]] **Wholesale bidding or local markets:** Millions of bidders may overwhelm wholesale clearing, which favors markets at the distribution level.
- [[Volts 2023-06-21 Volts podcast Jesse Morris on building an operating system for distributed energy (Transcript)#^p0129|¶129]] **Distributed or central:** Morris wants utilities to count devices first and expects the mix to vary by region.

## Key Claims

- Generation and storage behind the meter make a utility's demand harder to predict, because solar output looks like falling demand and the utility cannot see batteries or shifted consumption. (David Roberts, [[Volts 2023-06-21 Volts podcast Jesse Morris on building an operating system for distributed energy (Transcript)#^p0010|Volts ¶10]]; mechanism, high confidence)
  > suddenly demand is just becoming less predictable for the utilities
- In parts of Australia so much [[Behind-the-Meter Solar|rooftop solar]] is exported that grid operators need to [[Signal Energy|signal]] inverters to shut off, and in most cases they lack the tool to do it. (Jesse Morris, [[Volts 2023-06-21 Volts podcast Jesse Morris on building an operating system for distributed energy (Transcript)#^p0011|Volts ¶11]]; fact, medium confidence)
  > need a tool to be able to communicate directly with smart inverters and shut off those solar systems
- Utilities have little reason to welcome customer-owned solar and batteries, because they earn by building infrastructure themselves and make nothing on what customers build. (David Roberts, [[Volts 2023-06-21 Volts podcast Jesse Morris on building an operating system for distributed energy (Transcript)#^p0023|Volts ¶23]]; mechanism, high confidence)
  > To the extent customers build it, utilities don't make any money off the building of it
- California had at least eight separate programs paying distributed resources for grid services, and none shared an underlying protocol or technology, by Energy Web's count. (Jesse Morris, [[Volts 2023-06-21 Volts podcast Jesse Morris on building an operating system for distributed energy (Transcript)#^p0026|Volts ¶26]]; fact, medium confidence)
  > there are at least eight different programs for [[Distributed Energy Resource|DER]] to provide some level of service
- Energy Web gives every device, customer, aggregator and utility a digital identity, then adds facts such as who installed the device and which markets it may join, so that several operators can rely on the same record. (Jesse Morris, [[Volts 2023-06-21 Volts podcast Jesse Morris on building an operating system for distributed energy (Transcript)#^p0035|Volts ¶35]]; mechanism, high confidence)
  > basically every one of these DERs gets an identity
- In this design the blockchain holds only a digital thumbprint of each identity, not the data itself, which lets separate companies verify a device without sharing one central and hackable database. (Jesse Morris, [[Volts 2023-06-21 Volts podcast Jesse Morris on building an operating system for distributed energy (Transcript)#^p0060|Volts ¶60]]; mechanism, medium confidence)
  > a digital thumbprint of that identity sits on the blockchain
- Sending data from 100 million devices every two seconds, as [[Frequency Regulation|frequency regulation]] might need, runs into scaling limits, though Morris thinks engineers can solve that; most of Energy Web's time-sensitive applications use data shared every 5 to 15 minutes. (Jesse Morris, [[Volts 2023-06-21 Volts podcast Jesse Morris on building an operating system for distributed energy (Transcript)#^p0037|Volts ¶37]]; mechanism, medium confidence)
  > 100 million of those things need to send some data every 2 seconds to the [[California Independent System Operator|California ISO]]
- Aggregators of distributed resources differ widely in ability: some control devices through a close digital link, while others still send customers text messages. (Jesse Morris, [[Volts 2023-06-21 Volts podcast Jesse Morris on building an operating system for distributed energy (Transcript)#^p0052|Volts ¶52]]; fact, medium confidence)
  > Other aggregators are still sending text messages
- Energy Web says its device identities were already in use in California's [[Flex Alert]] voluntary [[Demand Response|demand response]] program, alongside its Australian project and an electric vehicle system in Western Europe, but it has no five-year record of them running in an enterprise environment. (Jesse Morris, [[Volts 2023-06-21 Volts podcast Jesse Morris on building an operating system for distributed energy (Transcript)#^p0091|Volts ¶91]]; fact, medium confidence)
  > we're using these identities now for the Flex Alert system
- [[RMI]] analysis that Morris worked on found that commercial batteries bought to avoid demand charges sat unused for 95% of the year, with one primary reason being that they were not allowed to earn money in other markets. (Jesse Morris, [[Volts 2023-06-21 Volts podcast Jesse Morris on building an operating system for distributed energy (Transcript)#^p0073|Volts ¶73]]; number, medium confidence)
  > state of the art batteries were sitting unused for 95% of the year
- Energy Web was building a data exchange with Australia's market operator, distribution utilities and four aggregators so that devices can sell local network services and bid into the wholesale market without the two uses conflicting. (Jesse Morris, [[Volts 2023-06-21 Volts podcast Jesse Morris on building an operating system for distributed energy (Transcript)#^p0071|Volts ¶71]]; fact, high confidence)
  > We have four aggregators on board and we're working directly with AEMO
- Batteries bidding into Australia's frequency services were so successful that the services are no longer worth much; Roberts adds that such ancillary markets are shallow. (Jesse Morris, [[Volts 2023-06-21 Volts podcast Jesse Morris on building an operating system for distributed energy (Transcript)#^p0083|Volts ¶83]]; mechanism, high confidence)
  > the value of those services in Australia are not that high
- The proceedings behind [[FERC Order 2222]] were very much legal and regulatory, with little discussion of the technology needed to make distributed resources visible and trusted, in Morris's experience of contributing to them. (Jesse Morris, [[Volts 2023-06-21 Volts podcast Jesse Morris on building an operating system for distributed energy (Transcript)#^p0081|Volts ¶81]]; opinion, medium confidence)
  > There's such little discussion of the technology, which I find really disappointing
- Some US utilities resist relying on distributed resources by arguing that they are not reliable enough to balance a grid; Energy Web's strategy is to answer with near real-time visibility and, where customers allow it, control. (Jesse Morris, [[Volts 2023-06-21 Volts podcast Jesse Morris on building an operating system for distributed energy (Transcript)#^p0021|Volts ¶21]]; fact, medium confidence)
  > a grid largely relying on DERs to help balance the grid, instead of centralized thermal plants, just isn't reliable enough
- Corporate claims of round-the-clock clean power are hard to check because the step that matches hourly load with hourly generation usually sits inside a private dashboard. (Jesse Morris, [[Volts 2023-06-21 Volts podcast Jesse Morris on building an operating system for distributed energy (Transcript)#^p0107|Volts ¶107]]; mechanism, medium confidence)
  > the big thing that is very not transparent is the matching
- A [[Data Center|data center]] or bitcoin miner in California can buy unbundled renewable certificates from another US region and claim to be 100% renewable, whatever power it actually uses. (Jesse Morris, [[Volts 2023-06-21 Volts podcast Jesse Morris on building an operating system for distributed energy (Transcript)#^p0102|Volts ¶102]]; mechanism, high confidence)
  > buy a bunch of [[Renewable Energy Certificate|RECs]] that are totally unbundled from your actual power consumption
- If hundreds of millions of devices bid directly into a wholesale market, the market clearing calculation becomes a challenge, which is one reason Morris leans toward local markets run at the distribution level. (Jesse Morris, [[Volts 2023-06-21 Volts podcast Jesse Morris on building an operating system for distributed energy (Transcript)#^p0118|Volts ¶118]]; opinion, medium confidence)
  > it feels like it is a better fit for the direction that the grid is evolving
- Regulators should require utilities to count the distributed devices on their networks, and what each can provide, before they prepare an [[Integrated Resource Plan|integrated resource plan]]. (Jesse Morris, [[Volts 2023-06-21 Volts podcast Jesse Morris on building an operating system for distributed energy (Transcript)#^p0130|Volts ¶130]]; opinion, medium confidence)
  > you need to figure out how many DERs are on your network
- Coordinated distributed resources should be able to cut 20 to 25% off [[Peak Demand|peak demand]], Morris suggests, though he says he does not have the specific numbers. (Jesse Morris, [[Volts 2023-06-21 Volts podcast Jesse Morris on building an operating system for distributed energy (Transcript)#^p0122|Volts ¶122]]; number, low confidence)
  > we should be able to shave 20% to 25% off of these peak moments
- Morris expects some of this networked use of customer devices to happen in at least some places before 2030, and he watches Australia most closely because it is close to 100% renewables on several days a year and its energy prices are rising. (Jesse Morris, [[Volts 2023-06-21 Volts podcast Jesse Morris on building an operating system for distributed energy (Transcript)#^p0126|Volts ¶126]]; forecast, low confidence)
  > we're going to see some of this happen, certainly before 2030

## Numbers

| Metric | Value | Unit | As of | Region | Speaker | Source |
| --- | --- | --- | --- | --- | --- | --- |
| California programs that pay distributed resources for grid services, with no common protocol | at least 8 | programs | 2022 | California | Jesse Morris | [[Volts 2023-06-21 Volts podcast Jesse Morris on building an operating system for distributed energy (Transcript)#^p0026\|Volts ¶26]] |
| Share of the year commercial demand-charge batteries sat unused, [[RMI]] analysis | 95 | percent |  |  | Jesse Morris | [[Volts 2023-06-21 Volts podcast Jesse Morris on building an operating system for distributed energy (Transcript)#^p0073\|Volts ¶73]] |
| Share of Australian homes with [[Behind-the-Meter Solar\|rooftop solar]], as Morris recalls | about half |  | 2022 | Australia | Jesse Morris | [[Volts 2023-06-21 Volts podcast Jesse Morris on building an operating system for distributed energy (Transcript)#^p0069\|Volts ¶69]] |
| Interval of data sharing in most of Energy Web's time-sensitive applications | 5 to 15 | minutes | 2022 |  | Jesse Morris | [[Volts 2023-06-21 Volts podcast Jesse Morris on building an operating system for distributed energy (Transcript)#^p0039\|Volts ¶39]] |
| Possible peak reduction from coordinated distributed resources, rough guess | 20 to 25 | percent |  | California | Jesse Morris | [[Volts 2023-06-21 Volts podcast Jesse Morris on building an operating system for distributed energy (Transcript)#^p0122\|Volts ¶122]] |

## Mental Models

- **Protocol before market:** Settle how devices identify themselves and exchange data before arguing over which market design is best. Roberts cites the analogy from an Energy Web paper: the reverse order is like debating Gmail against Hotmail before email has a common protocol. (David Roberts, [[Volts 2023-06-21 Volts podcast Jesse Morris on building an operating system for distributed energy (Transcript)#^p0025|Volts ¶25]])
- **One plus one equals two:** A device that serves both the local network and the wholesale market should be paid for both, but only for what it really delivers to each. A shared record is what prevents counting the same service twice. (Jesse Morris, [[Volts 2023-06-21 Volts podcast Jesse Morris on building an operating system for distributed energy (Transcript)#^p0067|Volts ¶67]])
- **Start from fact:** Before debating distributed against central power, measure what is already connected and what it can do. Models can then find the best mix, which will differ by region. (Jesse Morris, [[Volts 2023-06-21 Volts podcast Jesse Morris on building an operating system for distributed energy (Transcript)#^p0130|Volts ¶130]])

## Predictions

- [ ] Combined battery capacity in electric vehicles will eventually far exceed that of home and commercial batteries. (David Roberts, [[Volts 2023-06-21 Volts podcast Jesse Morris on building an operating system for distributed energy (Transcript)#^p0076|Volts ¶76]])
  > the batteries in EVs are, cumulatively, going to absolutely dwarf any other kind of battery

## Disagreements

- **Whether distributed resources are reliable enough:** Near real-time visibility and permitted control can prove that they are. Against: Key people at some utilities, especially in the US, who say a grid balanced largely by distributed resources is not reliable enough (Jesse Morris, [[Volts 2023-06-21 Volts podcast Jesse Morris on building an operating system for distributed energy (Transcript)#^p0021|Volts ¶21]])
- **What should come first for distributed resources:** A shared technical layer has to exist before programs and market rules can work. Against: The California and [[FERC Order 2222]] processes, which set rules first and left coordination for later (Jesse Morris, [[Volts 2023-06-21 Volts podcast Jesse Morris on building an operating system for distributed energy (Transcript)#^p0081|Volts ¶81]])

## Concepts

- [[Distributed Energy Resource]]
- [[DER Aggregation]]
- [[Virtual Power Plant]]
- [[Demand Response]]
- [[Behind-the-Meter Solar]]
- [[Behind-the-Meter Storage]]
- [[Renewable Curtailment]]
- [[Averch-Johnson Effect]]
- Device Digital Identity
- [[Frequency Regulation]]
- [[Ancillary Service Saturation]]
- [[Revenue Stacking]]
- [[Hourly Matching]]
- [[Renewable Energy Certificate]]
- [[Unbundled Renewable Energy Certificate]]
- [[Distribution System Operator]]
- [[Integrated Resource Plan]]
- [[Load Flexibility]]
- [[Flex Alert]]

## Entities

- Energy Web (organization)
- [[RMI]] (organization)
- Australian Energy Market Operator (market)
- [[California Independent System Operator]] (market)
- [[PJM Interconnection]] (market)
- [[FERC Order 2222]] (law)
- Volkswagen (company)
- Jesse Morris (person)
- David Roberts (person)
- Amory Lovins (person)

## Open Questions

- What did the cost-benefit study of the Australian data exchange find, and did it become standard practice?
- Would a shared registry without a blockchain do the same job at lower cost?
- Who should run a common device registry in the US: utilities, grid operators, states or a nonprofit?
- At how many devices does direct wholesale bidding become impractical to clear?
