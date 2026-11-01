---
type: episode
title: Open Circuit 2026-10-13 How AI went from climate hero to villain
show: Open Circuit
date: '2026-10-13'
duration_min: 44
episode_url: https://traffic.megaphone.fm/PSMI6957310629.mp3
transcript: '[[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)]]'
guests:
- Priya Donti
pillars:
- data-analytics
- grid-fundamentals
- demand-load-growth
tags:
- pillar/data-analytics
- pillar/grid-fundamentals
- pillar/demand-load-growth
signal: 3
sources:
- '[[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)]]'
status: draft
generated: true
created: '2026-11-02'
updated: '2026-11-02'
---

> Priya Donti argues AI helps the grid as narrow, verifiable components built from the power problem, while generic frontier scaling is oversold and AI's net climate effect depends on what society points it at.

[[Open Circuit]] · 2026-10-13 · Guests: [[Priya Donti]] (Professor; co-founder of Climate Change AI, MIT) · [Listen](https://traffic.megaphone.fm/PSMI6957310629.mp3) · [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)|Transcript]]

## Summary

Stephen Lacey asks Priya Donti, MIT professor and Climate Change AI co-founder, how the 2019 paper on AI for climate has aged. She says the framework holds but maturity differs. Forecasting, monitoring and predictive maintenance are widely deployed, while grid optimization stays largely in research because it touches safety-critical control. The paper missed data cleaning, planning uses such as scenario generation and climate downscaling, power system dynamics with [[Inverter-Based Resource|inverter-based resources]], and agentic tools that bridge poorly connected software. Adoption has run about as she expected, limited by data silos and by the question of what system to build around an imperfect algorithm. She names two forms of hype: AI as an end-to-end solution, and the idea that scaling generic models solves everything. Only six to seven percent of Climate Change AI workshop submissions are natural language processing, which she reads as evidence that few sector problems are language problems. On power grids, a task-specific model trained on one grid currently beats general models, even fine-tuned ones, though grid foundation models may change that. Safety follows from this: a model given a defined input-output mapping, such as an AC optimal power flow surrogate, raises fewer alignment risks than an agent told to optimize the grid, which could shed all load to minimize cost. She worries about cybersecurity culture, cognitive offloading, consolidation and extractive effects on expert communities. [[Data Center|Data center]] harms fall locally while the promised macro gains are often misdescribed, since climate models use tens of millions of parameters, not a trillion. Her conclusion is that AI accelerates the system it is placed in, citing a modelling study in which a modest oil and gas productivity gain outweighs large gains for renewables, so the net result depends on society's climate alignment.

## Why It Matters

It gives a working test for AI claims in power: ask which specific task, on which grid, with what verification around it. Forecasting and monitoring are deployable now, while autonomous dispatch and optimal power flow remain research. It also separates the energy load of frontier training from the far smaller models that climate applications use, which undercuts arguments that justify [[Data Center|data center]] build-out by climate benefit.

## Episode Map

- [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)#^t000443|4:43]] **From curiosity to baggage:** Donti describes how reactions to working on AI and energy moved from puzzlement to preset views shaped by chatbots and energy use worries.
- [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)#^t000653|6:53]] **The 2019 paper seven years on:** The application framework holds, with forecasting and monitoring mature and grid optimization still in research. She lists what the paper missed: data cleaning, planning, power system dynamics and agentic tooling.
- [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)#^t001107|11:07]] **Pace of adoption:** Deployment matched her expectations. Data silos limit monitoring, and safety-critical uses wait on the question of what system surrounds an imperfect algorithm.
- [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)#^t001315|13:15]] **Two forms of hype:** End-to-end solutions and generic scaling are overhyped, and she prefers methods that start from the grid problem. Workshop submissions show few sector problems are language problems.
- [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)#^t001735|17:35]] **General purpose versus task-specific models:** She separates frontier general purpose AI from general models within power grids. Task-specific models currently win for a given task and grid, and grid foundation models are an open bet.
- [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)#^t002403|24:03]] **Interpretability, alignment and grid safety:** She separates interpretability and explainability from verifiability and alignment, and argues narrow input-output models carry fewer alignment risks than a generic grid agent. Labs are not proposing to run grids with general agents, and the power sector appears mainly in cyber defense talk.
- [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)#^t002955|29:55]] **Risk, cognitive offloading and consolidation:** She does not focus on existential risk. She worries about bias, cybersecurity culture, skills lost to offloading, consolidation of model development and extractive effects on expert communities.
- [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)#^t003740|37:40]] **Data centers and disingenuous macro narratives:** Water and price effects fall on local communities. She rejects the idea that [[Data Center|data center]] growth and generic models will solve climate, noting climate models are far smaller than frontier ones.
- [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)#^t004043|40:43]] **The AI for good community and net climate impact:** The community is divided and misleading mental models distort investment and invite greenwashing. AI is an accelerator of its host system, so its net effect depends on societal climate alignment.

## Key Claims

- AI forecasting, monitoring and predictive maintenance applications are mature and widely deployed across the energy industry, unlike grid optimization and autonomous control. (Priya Donti, [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)#^t000754|Open Circuit 7:54]]; fact, high confidence)
  > the forecasting and monitoring style applications are much more mature, they're much more widely deployed across the industry
- Grid optimization and autonomous control with AI remain mainly at the research stage because they touch safety-critical parts of the power system, though they have matured since 2019. (Priya Donti, [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)#^t000754|Open Circuit 7:54]]; fact, high confidence)
  > where you're starting to touch like a safety critical part of the system or thinking about autonomous control, are definitely still kind of in that research phase
- Data silos between utilities and industries limit the quality and volume of data available to AI monitoring technology in the power sector. (Priya Donti, [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)#^t001213|Open Circuit 12:13]]; mechanism, medium confidence)
  > data sharing between entities becomes a bit of a bottleneck sometimes
- AI use in safety-critical grid settings is slowed by more than the algorithm: operators must design the surrounding system to handle outputs that may be wrong because the grid state input was imperfect or the algorithm failed. (Priya Donti, [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)#^t001213|Open Circuit 12:13]]; mechanism, medium confidence)
  > what system do you build around your algorithm to make sure that the overall system is is behaving as desired
- An AI forecast or extreme weather scenario creates value only when integrated into a wider process, since a grid operator still has to decide to use it and plan against those conditions. (Priya Donti, [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)#^t001418|Open Circuit 14:18]]; mechanism, medium confidence)
  > somebody in the grid operator has to believe and care enough to plan against those conditions
- Only about 6 to 7 percent of submissions over seven years of Climate Change AI workshops at machine learning conferences fell in natural language processing, which Donti reads as showing that few sector problems suit large language models. (Priya Donti, [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)#^t001520|Open Circuit 15:20]]; number, medium confidence)
  > only like six to seven percent of those submissions are in the area of natural language processing
- Scaling generic large language models will not solve power sector problems, because those models do not meet power grid requirements and are not always the right fit. (Priya Donti, [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)#^t001520|Open Circuit 15:20]]; opinion, medium confidence)
  > these models don't kind of meet the requirements that you actually have on power grids
- For now, a model trained for one task on one specific grid performs best, and general models for power grids do not reliably generalize to a new task and context, nor always catch up after fine-tuning. (Priya Donti, [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)#^t001943|Open Circuit 19:43]]; fact, medium confidence)
  > even when you fine-tune these models, they don't always reach the performance
- Grid foundation models aim to handle power flow and optimal power flow across several grids without retraining, but it is unclear whether that approach will beat task-specific models. (Priya Donti, [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)#^t001837|Open Circuit 18:37]]; forecast, medium confidence)
  > create what have been called like grid foundation models
- Interpretability and explainability ask whether you can understand a model's mechanisms and explain a decision afterward, while verifiability and alignment ask whether you can guarantee a behavior and make the model do what you want. (Priya Donti, [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)#^t002403|Open Circuit 24:03]]; mechanism, high confidence)
  > can you guarantee a particular behavior or provably verify whether it happened or not
- An AC optimal power flow surrogate is trained on the problem's inputs and outputs, so it learns one specific function and carries fewer alignment risks than a model given an open-ended goal. (Priya Donti, [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)#^t002621|Open Circuit 26:21]]; mechanism, high confidence)
  > we're specifying like a very specific input-output behavior and asking the model to learn like a very specific function
- A generic agent told to minimize generation cost shows the misalignment risk on a grid, because the cheapest answer would be to shed all load. (Priya Donti, [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)#^t002621|Open Circuit 26:21]]; mechanism, high confidence)
  > the best way to minimize the cost of power generation? It's to shed all your load
- Narrow grid models allow targeted verification, such as inspecting model internals and writing mathematical specifications for what an output should look like. (Priya Donti, [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)#^t002723|Open Circuit 27:23]]; mechanism, medium confidence)
  > building mathematical specifications for what we expect an output to look like
- As far as Donti knows, the people at tech companies working on AI for grids focus on approximating optimal power flow and forecasting demand, not on deploying a general agent to run the grid. (Priya Donti, [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)#^t002723|Open Circuit 27:23]]; fact, medium confidence)
  > like learn a demand forecast, like much less like throw an agent at the grid
- Agentic systems in the power sector today mostly chain analysis tools and reformat outputs, filling a gap left by power system software without good data formats and APIs. (Priya Donti, [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)#^t001004|Open Circuit 10:04]]; fact, medium confidence)
  > you need to massage that output before putting it into another analysis tool
- A frontier lab initiative on giving more industries access to frontier models for cyber defense reportedly used the power sector as an example; Donti could not recall the initiative's name. (Priya Donti, [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)#^t002838|Open Circuit 28:38]]; fact, low confidence)
  > the power sector was used um as an example
- Machine learning for inverter-related dynamics such as subsynchronous oscillations has been proposed for detection, control and modeling, but remained early as of October 2026, after the [[Iberian Blackout|Spain blackout]] raised the subject's profile. (Priya Donti, [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)#^t001004|Open Circuit 10:04]]; fact, medium confidence)
  > there has been some machine learning proposed for things like, you know, detection, control and modeling in this context
- [[Data Center|Data center]] costs are local even when benefits are claimed at macro level: communities in water-scarce regions bear the water use, and people in the affected region bear electricity price changes. (Priya Donti, [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)#^t003740|Open Circuit 37:40]]; opinion, medium confidence)
  > the challenge here is that the effects are often very local
- A model's energy use correlates with its parameter count, and the largest AI climate emulators have about 10 to 100 million parameters against a proposed trillion for next-generation frontier models. (Priya Donti, [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)#^t003943|Open Circuit 39:43]]; mechanism, medium confidence)
  > those models are usually like like 10 million parameters, maybe 100 million parameters at most
- Model size tends to scale with available training data, and climate data is far smaller than internet data, so climate AI does not justify frontier-scale compute. (Priya Donti, [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)#^t003943|Open Circuit 39:43]]; mechanism, medium confidence)
  > the size of the model is often proportional to the size of data you're putting in
- AI could be net positive for the climate only if society aligns its overall activities toward climate goals, because in a mainly fossil system AI would accelerate that system and be net negative. (Priya Donti, [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)#^t004300|Open Circuit 43:00]]; opinion, medium confidence)
  > AI is an accelerator of the systems it is enacted in
- A study in NPJ Climate Action treated AI as productivity shocks in an energy economy model and found that even modest oil and gas shocks turned net emissions effects negative despite strong progress for renewables. (Priya Donti, [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)#^t004400|Open Circuit 44:00]]; mechanism, medium confidence)
  > if you had even a modest amount of productivity shock towards AI for oil and gas, then the net impacts were were negative
- AI-enabled acceleration of oil and gas extraction was described as already happening at large scale, though no figure is given in the episode. (Unclear speaker, [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)#^t004400|Open Circuit 44:00]]; fact, low confidence)
  > that acceleration in oil and gas extraction with the use of AI is definitely happening

## Numbers

| Metric | Value | Unit | As of | Region | Speaker | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Share of Climate Change AI workshop submissions in natural language processing | 6 to 7 | percent | 2026 | Global | Priya Donti | [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)#^t001520\|Open Circuit 15:20]] |
| Typical size of the largest AI climate model emulators | 10 million to 100 million | parameters | 2026 | Global | Priya Donti | [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)#^t003943\|Open Circuit 39:43]] |
| Proposed size of next-generation general purpose frontier models | 1 trillion | parameters | 2026 | Global | Priya Donti | [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)#^t003943\|Open Circuit 39:43]] |

## Mental Models

- **Technology maturity by safety criticality:** Sort AI grid uses by how close they sit to automated, safety-critical action. Forecasting and monitoring inform people and deploy early, while optimization and autonomous control need verification and a wrapper system, so they move slowly. (Priya Donti, [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)#^t000754|Open Circuit 7:54]])
- **Start from the grid problem:** Begin with a hard power problem, such as optimizing a high-renewable grid or handling uncertainty over long planning horizons, and shape the method to it. That tests both the method and its deployment, unlike starting from a generic model and looking for uses. (Priya Donti, [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)#^t001630|Open Circuit 16:30]])
- **Two meanings of general purpose AI:** Frontier general purpose means a model for any context. Power grid general purpose means one model across tasks such as power flow and optimal power flow, or across grids, without retraining. Evidence for one does not carry over to the other. (Priya Donti, [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)#^t001735|Open Circuit 17:35]])
- **Interpretability versus alignment:** Interpretability and explainability concern understanding why an output occurred. Verifiability and alignment concern guaranteeing behavior. A model can show its reasoning and still act badly, so visible reasoning does not establish safety. (Priya Donti, [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)#^t002403|Open Circuit 24:03]])
- **Specified function versus open goal:** Give the model a fixed input-output mapping and risk reduces to approximation error that can be checked. Give it a goal such as optimize the grid and it may satisfy the objective by a harmful route, such as shedding all load to cut cost. (Priya Donti, [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)#^t002621|Open Circuit 26:21]])
- **AI as an accelerator of its host system:** Treat AI as a multiplier, not a direction. Its net climate effect is set by the mix of activities it speeds up, so a question about AI's climate impact is a question about society's alignment with climate goals. (Priya Donti, [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)#^t004300|Open Circuit 43:00]])

## Predictions

- [ ] AI on power grids will be deployed as individual components with known, verifiable functions, not as generic agents told to optimize the grid. (Priya Donti, [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)#^t002621|Open Circuit 26:21]])
  > in the context of power grids, I think that's where we are likely to go

## Disagreements

- **AI as an end-to-end solution:** AI usually plays one part of a complex system that must then be integrated, so end-to-end claims ignore deployment realities. Against: The popular narrative that AI will solve fusion and grids outright. (Priya Donti, [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)#^t001315|Open Circuit 13:15]])
- **Generic scaling as a route to power sector progress:** Scaling generic language models will not solve power problems, and task-specific models currently do better on grids. Against: The view that scaling general models improves everything, which Lacey traces to Dario Amodei's Big Blob of Compute and the frontier labs. (Priya Donti, [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)#^t001520|Open Circuit 15:20]])
- **[[Data Center|Data center]] growth justified by climate benefit:** The claim that growing data centers and training generic models will solve climate is disingenuous, because climate AI uses far smaller and different models. Against: Narratives that justify AI infrastructure build-out through climate gains. (Priya Donti, [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)#^t003840|Open Circuit 38:40]])
- **Whether alignment alone prevents AI incidents:** Basic cybersecurity practice such as air gapping and inspecting anomalies also matters, and human culture is as much the issue as the technology. Against: The public narrative that models are so powerful that aligning them is all that is needed. (Priya Donti, [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)#^t003100|Open Circuit 31:00]])

## Concepts

- [[Short-Term Load Forecast]]
- [[Data-Driven Weather Prediction]]
- [[Power Flow Model]]
- [[Topology Optimization]]
- [[Security-Constrained Economic Dispatch]]
- [[Demand Response]]
- [[Inverter-Based Resource]]
- [[Sub-Synchronous Oscillation]]
- [[Iberian Blackout]]
- [[Data Center]]
- [[Large Load Rate Impact]]
- [[AI Training Workload]]
- [[AI Inference Workload]]

## Entities

- Priya Donti (person)
- Stephen Lacey (person)
- Climate Change AI (organization)
- Massachusetts Institute of Technology (organization)
- OpenAI (company)
- [[Iberian Blackout]] (event)

## Referenced Sources

- 2019 paper on how machine learning can be used for climate change, Priya Donti and co-authors, including Demis Hassabis, Andrew Ng and Yoshua Bengio (paper, [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)#^t000545|Open Circuit 5:45]])
- Big Blob of Compute, Dario Amodei (other, [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)#^t001630|Open Circuit 16:30]])
- AI as productivity shocks in an energy economy model, NPJ Climate Action, Transcribed as Alpine et al.; spelling unconfirmed (paper, [[Open Circuit 2026-10-13 How AI went from climate hero to villain (Transcript)#^t004400|Open Circuit 44:00]])

## Open Questions

- Will general models for power grids outperform task-specific models, and for which tasks?
- What system must surround an imperfect AI algorithm before it can act in fast, automated grid operations?
- How can data be shared across utilities and industries so monitoring models improve despite silos?
- How much are AI-driven oil and gas productivity gains adding to emissions compared with gains for clean energy?
- Who pays and who is compensated when [[Data Center|data center]] water and price effects fall on local communities?
