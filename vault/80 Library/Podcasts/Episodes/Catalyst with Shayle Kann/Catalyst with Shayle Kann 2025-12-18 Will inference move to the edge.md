---
type: episode
title: Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge
show: Catalyst with Shayle Kann
date: '2025-12-18'
duration_min: 48
episode_url: https://traffic.megaphone.fm/PSMI8071520231.mp3?updated=1766013978
transcript: '[[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)]]'
guests:
- Ben Lee
pillars:
- demand-load-growth
- grid-fundamentals
tags:
- pillar/demand-load-growth
- pillar/grid-fundamentals
signal: 3
sources:
- '[[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)]]'
status: draft
generated: true
created: '2026-11-02'
updated: '2026-12-28'
---

> Penn's Ben Lee guesses that by 2035 up to 80% of [[AI Inference Workload|AI inference]] could run in local data centers below 100 MW and about 1% on devices, while training stays in giant campuses and total energy use may rise.

[[Catalyst with Shayle Kann]] · 2025-12-18 · Guests: [[Ben Lee]] (Professor of electrical engineering and computer science; visiting researcher at [[Google]], University of Pennsylvania) · [Listen](https://traffic.megaphone.fm/PSMI8071520231.mp3?updated=1766013978) · [[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)|Transcript]]

## Summary

Shayle Kann asks Ben Lee, a University of Pennsylvania engineering professor and visiting researcher at [[Google]], whether AI computing could leave the giant data centers that now drive power demand. Lee describes three places for it: hyperscale sites, [[Edge Data Center|edge data centers]] in the same city or region, and personal devices. Training will stay central, he says, because hundreds of thousands of GPUs learn from slices of the data and must keep comparing results. Inference is different. A prompt is usually handled by one GPU or perhaps eight in one machine, so he knows of little technical penalty in moving it. Low latency is the main reason to move, above all for vehicles and robots, though chatbots have taught people to wait. Kann adds a power argument: at some point many sites of about 10 MW may be easier to find than one of 1 GW, and Lee agrees. Existing edge sites would need new power delivery and cooling, because they were built for CPUs. Lee also gives the case against the shift. If training stops growing, the large sites will have spare GPUs that can serve inference, and smaller sites become hard to justify unless AI companies start to compete on speed. Devices are held back by memory, battery life and heat, so they will run much smaller models. Pressed for a guess about 2035, he applies an 80/20 rule: 80% of inference could be local, almost all of it at the edge, with about 1% on devices. Both men think this could use more energy in total, because small sites lose economies of scale. Lee closes by noting that software agents will generate most requests, and some of those are best served where the software already runs, in the largest data centers.

## Why It Matters

Load forecasts often treat AI as gigawatt campuses. If a large share of inference moved to sites of 5 to 50 MW in cities, the need would shift from bulk transmission and large plants toward distribution capacity in load centers; that last step is our reading, since Kann says only that the grid effect would be both good and bad. The 80% figure is a guess that Kann drew out while promising not to hold Lee to it, and the line at 100 MW is wide enough to count many conventional data centers as edge. Lee does research at [[Google]], and Kann invests in energy startups and invites founders in this area to contact him.

## Episode Map

- [[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)#^t000241|2:41]] **An energy question in disguise:** Kann asks how much AI computing in 2035 will be in large data centers, at the edge or on devices.
- [[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)#^t000555|5:55]] **Three places to compute:** Lee defines hyperscale, edge and device computing and explains why the cloud won.
- [[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)#^t001028|10:28]] **Why training stays central:** Training needs huge data sets and many GPUs that coordinate closely.
- [[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)#^t001358|13:58]] **How much latency matters:** Vehicles and robots need fast answers, while chatbot users have learned to wait.
- [[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)#^t001624|16:24]] **Power swings from training:** GPUs alternate between computing and communicating, and operators sometimes fill the gaps with dummy work.
- [[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)#^t002212|22:12]] **Inference can be split up:** A prompt needs only one machine, so smaller sites are technically suitable, though old ones need retrofits.
- [[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)#^t002926|29:26]] **Why it is not happening yet:** Nobody knows which applications will drive inference, and the large sites are needed for training anyway.
- [[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)#^t003400|34:00]] **Computing on the device:** Speed and privacy argue for it; memory, battery life and heat argue against it.
- [[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)#^t004031|40:31]] **A guess for 2035:** Lee applies an 80/20 rule and expects most local inference to be at the edge, not on devices.
- [[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)#^t004433|44:33]] **Energy effects and agents:** Edge computing may use more energy, and requests from software agents may favor large data centers.

## Key Claims

- Computing happens at three levels: hyperscale data centers with hundreds of thousands of machines, [[Edge Data Center|edge data centers]] in the user's city or region, and personal devices. Edge sites offer strong servers without the delay of a distant site. (Ben Lee, [[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)#^t000555|Catalyst with Shayle Kann 5:55]]; mechanism, high confidence)
  > You might want to access some compute that's a little bit closer to you, maybe in the same city, maybe the same geographic region
- Hyperscale data centers use less overhead energy than smaller ones. Lee puts [[Google]]'s [[Power Usage Effectiveness|power usage effectiveness]] near 1.1, meaning about 0.1 watt for cooling and power delivery for each watt of computing. (Ben Lee, [[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)#^t000719|Catalyst with Shayle Kann 7:19]]; number, high confidence)
  > So Google's PUE is close to 1.1
- Most [[AI Training Workload|AI training]] happens in massive data centers because it must move large data sets and coordinate many GPUs closely. Training elsewhere, for example on private data, has been mainly a research question. (Ben Lee, [[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)#^t001028|Catalyst with Shayle Kann 10:28]]; mechanism, high confidence)
  > You need lots of GPUs all closely coordinated learning the model parameters
- A study Lee did as a visiting researcher at [[Meta Platforms|Meta]] found that AI energy costs split roughly into thirds: data pre-processing, training and inference. He says the shares are changing fast. (Ben Lee, [[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)#^t001138|Catalyst with Shayle Kann 11:38]]; number, medium confidence)
  > we found that energy costs for AI were roughly broken into three categories
- Lee thinks growth in training costs is probably reaching a plateau, and that inference costs must rise a lot if the optimism about AI is to be justified, because they show adoption. (Ben Lee, [[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)#^t001138|Catalyst with Shayle Kann 11:38]]; opinion, medium confidence)
  > you're going to have to see inference costs go way up because that will be an indicator that adoption has gone up
- Users of search engines were trained to expect answers in about 100 milliseconds, which often requires computing nearby. Generative AI is teaching them to accept waits of seconds, which weakens the latency case for edge data centers. (Ben Lee, [[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)#^t001358|Catalyst with Shayle Kann 13:58]]; mechanism, high confidence)
  > we are being reconditioned to tolerate much longer delays
- Autonomous vehicles and robots will need edge computing in some cases, because safety depends on responses that are fast enough for the physical world. (Ben Lee, [[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)#^t001504|Catalyst with Shayle Kann 15:04]]; mechanism, medium confidence)
  > there will be cases where we will need those really low uh latencies and that is going to require edge computing much closer to the user
- Training makes [[Data Center|data center]] power swing because GPUs first compute on their own share of the data and then pause to exchange model weights. The computing phase and the communication phase draw different power. (Ben Lee, [[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)#^t001624|Catalyst with Shayle Kann 16:24]]; mechanism, high confidence)
  > power fluctuations we will see in data center usage when the GPUs go from this computational intensive phase
- To smooth power swings that can harm the grid and their own equipment, some training data centers at least sometimes run dummy workloads that use energy for nothing. Lee says modulating software may be easier than building batteries. (Shayle Kann, [[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)#^t001825|Catalyst with Shayle Kann 18:25]]; fact, medium confidence)
  > they create dummy workloads. So they keep the power profile basically flat but you are literally just wasting energy on absolutely nothing
- To Lee's knowledge there is little technical downside in moving inference to smaller data centers, because a prompt is probably handled by one GPU, or maybe eight, inside a single machine that already holds the model. (Ben Lee, [[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)#^t002212|Catalyst with Shayle Kann 22:12]]; mechanism, high confidence)
  > that prompt is probably handled by one GPU or maybe eight GPUs inside a single machine
- Kann argues that a 1 GW site is probably still easier to find than many sites of about 10 MW, but that this may flip because few places have a gigawatt of power available. Lee agrees that smaller capacity may eventually be easier to find. (Shayle Kann, [[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)#^t002317|Catalyst with Shayle Kann 23:17]]; opinion, medium confidence)
  > there aren't that many gigawatt sites out there from a power availability perspective
- Existing edge data centers may not be ready for AI: their power delivery and cooling were designed for CPUs with much lower power density, so adding GPUs may require a retrofit of the building. (Ben Lee, [[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)#^t002445|Catalyst with Shayle Kann 24:45]]; mechanism, high confidence)
  > it's not simply a matter of pulling out your CPUs and replacing them with GPUs
- A study of 15 Meta data centers from before generative AI found sizes of roughly 15 to 50 MW, which shows that sites of this scale were conventional until recently. (Ben Lee, [[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)#^t002546|Catalyst with Shayle Kann 25:46]]; number, medium confidence)
  > the scale of those facilities ities were somewhere between 15 to 50 megawws
- Many small data centers may not need to cluster in one region as cloud sites did, provided that work can roll over to [[Effective Spare Capacity|spare capacity]] nearby with a similar delay. (Ben Lee, [[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)#^t002810|Catalyst with Shayle Kann 28:10]]; mechanism, medium confidence)
  > it might be okay that they're not all geographically clustered
- Edge data centers for AI are not being built widely because nobody yet knows which applications will drive inference, while large sites are needed for training now and can serve today's inference too. (Shayle Kann, [[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)#^t003122|Catalyst with Shayle Kann 31:22]]; mechanism, medium confidence)
  > we don't have enough certainty yet about what the inference workloads are going to be long-term
- If returns to training larger models diminish or training data runs out, GPUs in the largest data centers may become spare and be reused for inference, which would make it hard to justify smaller sites closer to users. (Ben Lee, [[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)#^t003243|Catalyst with Shayle Kann 32:43]]; mechanism, medium confidence)
  > it'll be hard uh to make the case for building yet more data centers, smaller ones with GPUs closer to the users
- Running AI on a phone means a much smaller model, for example seven billion parameters instead of perhaps a trillion in a data center, because memory and chips on the device are limited. Such a model can do fewer tasks. (Ben Lee, [[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)#^t003533|Catalyst with Shayle Kann 35:33]]; mechanism, high confidence)
  > you might only have seven billion parameters
- Data centers care mainly about power, which sets infrastructure and cooling, while devices care about energy, which sets battery life. Regular use of a strong GPU chip in a phone would drain the battery and make it too hot. (Ben Lee, [[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)#^t003727|Catalyst with Shayle Kann 37:27]]; mechanism, high confidence)
  > we care about energy rather than power because that affects battery life
- Lee guesses that in 2035 about 80% of inference could be done outside large data centers, defined by Kann as sites of 100 MW and above, because a few popular tasks make up most use. Training is excluded and stays central. (Ben Lee, [[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)#^t004031|Catalyst with Shayle Kann 40:31]]; forecast, low confidence)
  > we could be getting 80% of our compute done locally and leaving 20% of the heavy lifting
- Total energy use for inference may be higher if it moves to the edge, because smaller data centers lose the economies of scale and close management of gigawatt sites. (Ben Lee, [[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)#^t004535|Catalyst with Shayle Kann 45:35]]; mechanism, medium confidence)
  > as you shrink the system down you will get you will lose an efficiency
- Lee expects most inference to come from software agents, because people can type only so fast. Where that software already runs in a large data center, serving the request there could avoid a communication bottleneck. (Ben Lee, [[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)#^t004535|Catalyst with Shayle Kann 45:35]]; mechanism, medium confidence)
  > increasingly most of the inference workload will come from uh other software agents

## Numbers

| Metric | Value | Unit | As of | Region | Speaker | Source |
| --- | --- | --- | --- | --- | --- | --- |
| [[Google]]'s [[Power Usage Effectiveness\|power usage effectiveness]] | close to 1.1 | ratio | 2025 |  | Ben Lee | [[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)#^t000719\|Catalyst with Shayle Kann 7:19]] |
| Response time that users expected before generative AI | about 100 | milliseconds |  |  | Ben Lee | [[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)#^t001252\|Catalyst with Shayle Kann 12:52]] |
| Share of AI energy costs for each of data pre-processing, training and inference, from a study at [[Meta Platforms\|Meta]] | about one third |  |  |  | Ben Lee | [[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)#^t001138\|Catalyst with Shayle Kann 11:38]] |
| Size of 15 Meta data centers studied before generative AI | 15 to 50 | MW |  |  | Ben Lee | [[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)#^t002546\|Catalyst with Shayle Kann 25:46]] |
| GPUs that handle one prompt | 1, or maybe 8 | GPUs | 2025 |  | Ben Lee | [[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)#^t002212\|Catalyst with Shayle Kann 22:12]] |
| Model size on a personal device, compared with perhaps a trillion parameters in a [[Data Center\|data center]] | 7 | billion parameters | 2025 |  | Ben Lee | [[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)#^t003533\|Catalyst with Shayle Kann 35:33]] |
| Guess of the share of inference done locally, at the edge or on devices | 80 | percent | 2035 | Global | Ben Lee | [[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)#^t004031\|Catalyst with Shayle Kann 40:31]] |
| Guess of the share of inference done on consumer devices | on the order of 1 | percent | 2035 | Global | Ben Lee | [[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)#^t004232\|Catalyst with Shayle Kann 42:32]] |

## Mental Models

- **The 80/20 rule of computing:** A small set of popular tasks makes up most use. Place those close to users and keep the long tail of rare or heavy tasks in the cloud, as content delivery networks already do with web pages. (Ben Lee, [[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)#^t004031|Catalyst with Shayle Kann 40:31]])
- **Ask what the machines must say to each other:** Work that needs constant coordination, such as training, must sit in one place. Work that fits in one machine, such as answering a prompt, can be placed wherever power or users are. (Ben Lee, [[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)#^t001624|Catalyst with Shayle Kann 16:24]])
- **Idle capacity competes with new design:** Even if a new layout is technically better, [[Effective Spare Capacity|spare capacity]] in existing large sites can win, unless customers start to pay for the feature that only the new layout provides. Here that feature is speed. (Ben Lee, [[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)#^t003243|Catalyst with Shayle Kann 32:43]])

## Predictions

- [ ] By 2035, about 80% of [[AI Inference Workload|AI inference]] computing could take place outside large centralized data centers (100 MW and above). Lee offers this as a guess, and it excludes training. **Deadline:** 2035. (Ben Lee, [[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)#^t004031|Catalyst with Shayle Kann 40:31]])
  > we could be getting 80% of our compute done locally and leaving 20% of the heavy lifting
- [ ] By 2035, only about 1% of AI inference computing will run on consumer electronics, by Lee's guess. **Deadline:** 2035. (Ben Lee, [[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)#^t004232|Catalyst with Shayle Kann 42:32]])
  > 1% ends up being put on your consumer electronics

## Disagreements

- **Whether latency will push [[AI Inference Workload|AI inference]] to the edge:** Chatbot users now accept waits of seconds or more, so the pull is strong only for uses such as vehicles and robots, or if AI companies begin to compete on speed. Against: The narrative Kann has heard, in which inference becomes highly latency-sensitive and moves away from large data centers (Ben Lee, [[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)#^t001358|Catalyst with Shayle Kann 13:58]])

## Concepts

- [[Data Center]]
- [[Hyperscale Data Center]]
- [[Edge Data Center]]
- [[AI Inference Workload]]
- [[AI Training Workload]]
- [[Power Usage Effectiveness]]
- [[Computational Load]]
- [[Speed to Power]]

## Entities

- University of Pennsylvania (organization)
- [[Google]] (company)
- [[Meta Platforms]] (company)
- [[Apple]] (company)
- Energy Impact Partners (company)
- Ben Lee (person)
- Shayle Kann (person)

## Referenced Sources

- Study of AI energy costs at [[Meta Platforms|Meta]], split among data pre-processing, training and inference, Ben Lee and colleagues at Meta (paper, [[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)#^t001138|Catalyst with Shayle Kann 11:38]])
- Study of 15 Meta data centers before generative AI, Ben Lee and colleagues at Meta (paper, [[Catalyst with Shayle Kann 2025-12-18 Will inference move to the edge (Transcript)#^t002546|Catalyst with Shayle Kann 25:46]])

## Open Questions

- Which AI applications will need answers fast enough to pay for computing in or near cities?
- Can city distribution grids host many AI sites of 5 to 50 MW sooner than the bulk grid can host one of 1 GW?
- At what size below about 15 MW does an [[AI Inference Workload|AI inference]] site stop making economic sense?
- How much more energy would inference use at the edge, given lower efficiency at small sites?
- If training demand levels off, how much GPU capacity in large campuses would be available for inference?
