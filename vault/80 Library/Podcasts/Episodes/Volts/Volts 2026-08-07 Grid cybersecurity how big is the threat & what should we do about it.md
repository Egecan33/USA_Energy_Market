---
type: episode
title: Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it
show: Volts
date: '2026-08-07'
duration_min: 72
episode_url: https://www.volts.wtf/p/grid-cybersecurity-how-big-is-the
transcript: '[[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)]]'
guests:
- Patrick Miller
pillars:
- reliability-resilience
- regulation-institutions
- grid-fundamentals
- demand-load-growth
tags:
- pillar/reliability-resilience
- pillar/regulation-institutions
- pillar/grid-fundamentals
- pillar/demand-load-growth
signal: 4
sources:
- '[[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)]]'
status: draft
generated: true
created: '2026-11-02'
updated: '2026-11-02'
---

> Grid hackers are really inside US utilities but regional, not national, outages are the credible risk, so the fix is isolation, analog safeguards, device-level security and shared incident data rather than panic or ripping out Chinese gear.

[[Volts]] · 2026-08-07 · Guests: [[Patrick Miller]] (Former [[Critical Infrastructure Protection Standard|NERC CIP]] standards contributor and enforcer; runs a cybersecurity training program for state utility commissioners, [[National Association of Regulatory Utility Commissioners]] (training program)) · [Listen](https://www.volts.wtf/p/grid-cybersecurity-how-big-is-the) · [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)|Transcript]]

## Summary

Patrick Miller, who helped write the [[Critical Infrastructure Protection Standard|NERC CIP]] cybersecurity standards and then enforced them, argues for a position between complacency and panic. Attackers have caused blackouts in Ukraine and Poland, both attributed to Russia, but in the US the documented [[Pattern Energy|pattern]] is pre-positioned access without damage. Grid operational technology is firmware on purpose-built devices that were never designed to be networked and usually need a reboot to patch, so the main defense is isolation. CIP is mandatory but narrow: no distribution, only some generation and transmission, with most systems in the low-impact tier. Grid-physics disturbances from [[Inverter-Based Resource|inverter-based resources]] led [[North American Electric Reliability Corporation|NERC]] to lower registration from 75 MVA at 100 kV to 20 MVA at 60 kV, though security duties do not yet apply. Thousands of warehouse-scale owners cannot be audited, so Miller wants security built in at the device and supply-chain level. He plays down undocumented radios in Chinese inverters as commodity-board artifacts, while treating software that phones home and Volt Typhoon's living-off-the-land intrusions as the real evidence. He opposes a wholesale ban, preferring isolation, over-monitoring, inspection, sampling and possibly replacing firmware. Data centers are another all-hazards load-drop risk, addressed with [[Ride-Through|ride-through]] rules. Cyber-informed engineering adds analog protection for transformers and large generators, voluntarily and for financial reasons. The four interconnections and device diversity make continental blackouts unrealistic, but AI raises concern about vulnerability discovery and multi-infrastructure cascade modeling. Physical threats, including squirrels and Mylar balloons, remain far larger than cyber. He closes by lamenting [[Cybersecurity and Infrastructure Security Agency|CISA]] cuts and calling for CIRCIA incident reporting to build actuarial data and for harmonized rules across sectors.

## Why It Matters

Anyone tracking DERs, VPPs, [[Large Load|large loads]] or Chinese equipment bans needs to know where federal cyber authority actually stops, how far the 20 MVA registration shift reaches into distribution, and that today's [[Ride-Through|ride-through]] and registration rules are being justified on grid physics first. The episode separates documented intrusion from hype and frames the real gaps: no security duties yet for small IBRs, voluntary analog protection, and no actuarial incident data. It comes from a former regulator who now consults, so read the policy preferences with that stake in mind.

## Episode Map

- [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0003|¶3]] **What commissioners get wrong:** State commissioners tend to arrive believing either nothing is hackable or everything is, and state rules can diverge where federal rules stop.
- [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0009|¶9]] **Real attacks so far:** Russia has caused damage in Ukraine and Poland; US cases are documented pre-positioning with no attacker-caused blackout.
- [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0019|¶19]] **IT versus OT:** OT devices are purpose-built firmware touching the physical grid, never designed for networking, and hard to patch because reboots can interrupt service.
- [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0026|¶26]] **The [[Critical Infrastructure Protection Standard|NERC CIP]] standards:** Scope thresholds, the 15-minute critical-system test, the catalogue of requirements, impact tiers, penalties and the [[Federal Energy Regulatory Commission|FERC]]-[[North American Electric Reliability Corporation|NERC]]-region audit chain.
- [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0052|¶52]] **Distributed resources and the 20 MVA threshold:** [[Inverter-Based Resource|IBR]] disturbances drove registration down to 20 MVA at 60 kV, a contested federal reach justified by physics, with [[Distributed Energy Resource|DER]] aggregator baselines offered to states as voluntary models.
- [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0088|¶88]] **Chinese inverters and the commodity board:** Undocumented radios are mostly generic board components; software phoning home is the larger issue, and options include transparency, sampling, isolation and reflashing rather than a ban.
- [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0103|¶103]] **Volt Typhoon, Salt Typhoon and intent:** China has documented, ongoing presence in utilities and telecoms using living-off-the-land methods, with influence over trade or Taiwan as the best guess at motive.
- [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0112|¶112]] **Data centers as an attack surface:** Sudden large-load drops are treated as an all-hazards grid physics issue, with [[Ride-Through|ride-through]] and reactive equipment as the response whatever the trigger.
- [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0122|¶122]] **Security versus speed:** Miller favors minimal [[Frequency Regulation|regulation]] backed by insurers, business partners, data retention and blackout investigations, while conceding regulation is reactive.
- [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0129|¶129]] **Cyber-informed engineering:** Analog limits and electromechanical relays protect long-lead assets, and device diversity plus separate interconnections rule out continental blackouts.
- [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0144|¶144]] **AI on offense and defense:** AI speeds vulnerability finding and patching, patching collides with grid uptime, and AI modeling raises multi-infrastructure cascade risk, prompting [[Cybersecurity and Infrastructure Security Agency|CISA]]'s CI Fortify isolation exercises.
- [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0168|¶168]] **Physical threats:** Animals, balloons and gunfire dwarf cyber in realized damage; distribution of assets dilutes physical threats.
- [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0176|¶176]] **CISA cuts, CIRCIA and harmonization:** Miller laments CISA cuts, backs incident reporting to create actuarial data, and wants a common core across sector regulators.

## Key Claims

- Documented intrusions into US grid companies have so far been pre-positioning, with attackers holding access but not causing damage. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0010|Volts ¶10]]; fact, high confidence)
  > They just pre-position themselves.
- Miller says there is no direct US example of cyber attackers causing grid damage, while attackers have caused blackouts in Ukraine more than once and in Poland recently. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0010|Volts ¶10]]; fact, high confidence)
  > What we don’t have is, direct examples in the US where, you know, actors have broken in and actually directly caused damage.
- Miller attributes the damaging grid cyberattacks in Ukraine and Poland to Russia, and frames Poland as targeted because it is Ukraine's main supply channel. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0012|Volts ¶12]]; fact, medium confidence)
  > it’s definitely Russia. Yeah, and same with Poland.
- Grid OT devices are purpose-built units running firmware and a configuration file rather than a general operating system, which makes them simple but also easier to hack. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0021|Volts ¶21]]; mechanism, high confidence)
  > They’re literally purpose-built devices.
- Patching grid OT usually requires a reboot, and a device needed for operation cannot simply be restarted, so isolation is the main protection rather than prompt updating. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0023|Volts ¶23]]; mechanism, high confidence)
  > to update them, you have to reboot them in almost all cases
- [[Critical Infrastructure Protection Standard|NERC CIP]] excludes distribution entirely and covers only some transmission and generation; generators register at 75 MVA aggregate behind a single [[Point of Interconnection|point of interconnection]]. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0027|Volts ¶27]]; fact, high confidence)
  > it’s 75 MVA aggregate behind a single point of interconnection
- Generators have been sized just under the threshold, at 74.5 MVA, to stay outside [[North American Electric Reliability Corporation|NERC]] registration, which shows the compliance burden shapes project design. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0027|Volts ¶27]]; fact, medium confidence)
  > they would even generate facilities to be 74.5 so they could get right under the threshold
- A system is critical under CIP, as Miller describes the test, if its loss or compromise would affect the grid within 15 minutes. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0027|Volts ¶27]]; mechanism, high confidence)
  > if it would cause an impact to that system within 15 minutes, that’s a critical system.
- CIP obligations for critical systems span policies, personnel screening and training, access control, an electronic perimeter, physical security, system hardening, incident response, recovery plans, configuration control and protection of system information. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0028|Volts ¶28]]; mechanism, high confidence)
  > it’s called an electronic perimeter. It’s a firewall, really
- CIP also requires supply-chain risk management and encryption of control-center-to-control-center communications, the latter so an interceptor cannot read the traffic. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0029|Volts ¶29]]; mechanism, high confidence)
  > control center to control center, you have to encrypt that
- The most recently adopted CIP requirement Miller names is monitoring traffic between critical systems as they communicate with one another. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0031|Volts ¶31]]; fact, high confidence)
  > The monitoring the traffic between those critical systems as they talk to each other
- Owners of transmission above 100 kV may be in CIP scope, but most systems fall in the low-impact tier with only partial requirements, while medium- and high-impact systems take the full set. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0037|Volts ¶37]]; mechanism, high confidence)
  > Most of the systems are in the low impact space.
- The maximum CIP penalty has risen with inflation from $1 million to over $1.8 million per day per violation, but Miller says that level has never been seen. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0047|Volts ¶47]]; number, high confidence)
  > It’s over 1.8 million per day per violation. That’s never been seen though.
- CIP penalties are typically settled down in exchange for spending on remediation, steering money toward fixes rather than fines. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0047|Volts ¶47]]; mechanism, high confidence)
  > They try to get them to incentivize the fixes instead.
- CIP enforcement authority flows from [[Federal Energy Regulatory Commission|FERC]] to NERC as the ERO, with six regions auditing entities and results and penalties moving through NERC and FERC. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0049|Volts ¶49]]; mechanism, high confidence)
  > there are six regions of NERC, so whatever region you’re in, your region audits you.
- The [[Inverter-Based Resource|IBR]] disturbances in Texas and California that prompted NERC's threshold work were grid physics events rather than attacks; the hack scenario was added by inference. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0055|Volts ¶55]]; fact, high confidence)
  > No, these are just, like, grid physics problems.
- After its IBR study, NERC lowered the registration threshold from 75 MVA on a 100 kV system to 20 MVA on a 60 kV system, which Miller describes as reaching distribution. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0061|Volts ¶61]]; fact, medium confidence)
  > now it’s 20 MVA connected to a 60 kV system, which is distribution.
- IBRs newly caught by the 20 MVA threshold must register but have no security obligations yet. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0063|Volts ¶63]]; fact, high confidence)
  > They don’t have to do security things yet
- The legal basis for federal reach over smaller resources is that in aggregate they can affect interstate transmission, a position FERC has backed with physics studies despite a fierce jurisdictional fight. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0067|Volts ¶67]]; mechanism, medium confidence)
  > they’ve actually done a pretty good job of proving it with physics
- The [[National Association of Regulatory Utility Commissioners|NARUC]] cybersecurity baselines for distribution and [[Distributed Energy Resource|DER]] aggregators are lightweight measures such as passwords, firewalls and multi-factor remote access, and they are not binding. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0071|Volts ¶71]]; fact, high confidence)
  > don’t connect these things to the internet directly without a firewall
- Miller says the NARUC baselines tailor [[US Department of Homeland Security|DHS]] Cyber Performance Goals into a model for state rulemaking, which at this point is only a suggestion. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0075|Volts ¶75]]; fact, high confidence)
  > a DHS work called the Cyber Performance Goals
- Warehouse-scale solar and battery owners cannot be made into audited cybersecurity entities because there are too many of them and too few auditors, pushing policy toward device-level security. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0085|Volts ¶85]]; opinion, medium confidence)
  > there’s not enough people to do the audits
- Miller says about 99% of the undocumented radios and modems he has seen in Chinese equipment are unused parts of generic commodity boards, with no SIM card inserted. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0089|Volts ¶89]]; mechanism, medium confidence)
  > it’s just been the commodity board
- Dormant radios could be switched on, but would also need configuration and activation, so an instant rogue inverter network is harder than the hype suggests. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0093|Volts ¶93]]; mechanism, medium confidence)
  > you could activate them, but you’d also have to configure them
- The stronger concern with Chinese inverters is software that phones home or routes traffic through China, which can be addressed through code inspection and gated updates. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0091|Volts ¶91]]; fact, medium confidence)
  > they have found some of these things phoning home
- Texas and Florida have banned certain Chinese gear and federal rules have banned certain Chinese communications gear, but ripping out installed equipment makes no sense to Miller. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0095|Volts ¶95]]; fact, medium confidence)
  > States like Texas and Florida have, like, banned certain Chinese gear.
- Untrusted gear is handled by isolating it to one narrow channel and over-monitoring that channel, accepting that prevention is partial and relying on detection for the remainder. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0102|Volts ¶102]]; mechanism, high confidence)
  > we just isolate the heck out of it so that it just can’t talk to anything
- Volt Typhoon is an ongoing Chinese campaign, publicly documented inside utilities, that hides after entry and uses tools already on the system rather than malware. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0104|Volts ¶104]]; fact, high confidence)
  > we call it living off the land
- China's motive for grid access is unstated; Miller's best guess is leverage in a trade or Taiwan confrontation. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0109|Volts ¶109]]; opinion, medium confidence)
  > our best guess is ostensibly it is to exert influence over us
- Texas Bitcoin miners running to a price threshold and then dropping off swung the grid hard enough that rules were imposed there. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0113|Volts ¶113]]; fact, medium confidence)
  > they would just drop, and it would just swing their grid hard
- Miller says a [[PJM Interconnection|PJM]] [[Data Center|data center]] dropped 3 GW at once and that the disturbance took 10 minutes to stabilize, against the usual seconds to a few minutes. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0115|Volts ¶115]]; fact, medium confidence)
  > This took 10 minutes to stabilize, which is a very long time in power curves.
- NERC standards writers assess hazards by their effect on grid physics, so a cyber trigger, a backhoe or a squirrel all map to the same response, such as reserves, [[Ride-Through|ride-through]] or static [[Reactive Power|VAR]] compensators. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0117|Volts ¶117]]; mechanism, high confidence)
  > we look at this from an all hazards perspective
- Miller wants minimal [[Frequency Regulation|regulation]], with insurers, commercial counterparties and post-event scrutiny enforcing behavior above that floor. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0123|Volts ¶123]]; opinion, medium confidence)
  > regulating only absolutely the bare minimum that you have to regulate
- Miller says [[Iberian Blackout|Spain blackout]] investigators were left with gaps because some entities refused or lacked data, whereas US entities must retain enough data to reconstruct events. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0125|Volts ¶125]]; fact, medium confidence)
  > there were still little gaps here and there because some entities just said
- Pre-emptive reliability or cyber regulation draws demands to prove the problem exists, so rules tend to follow events rather than anticipate them. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0126|Volts ¶126]]; opinion, medium confidence)
  > it’s always a rear view mirror approach
- Cyber-informed engineering limits worst-case outcomes physically, for example with a tiny chlorine pipe or pump in water systems, so a commanded overdose is impossible whatever the software says. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0136|Volts ¶136]]; mechanism, high confidence)
  > make the pipe that delivers the chlorine super tiny
- Electromechanical relays are less precise than digital protection but keep working when digital systems are compromised, which is why they are being considered for reinstallation. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0132|Volts ¶132]]; mechanism, high confidence)
  > They’re just literally an electromechanical thing
- North America has four separated grids and a huge variety of devices, so Miller regards hacking everything into a continental blackout as astronomically improbable even with AI, while regional events remain a concern. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0139|Volts ¶139]]; opinion, medium confidence)
  > nationwide or continent-scale blackouts are just not a realistic thing
- Attacks that desynchronize and resynchronize a large generator can torque its shaft, and modeling has shown possible destruction, so dumb relays are placed to protect such assets. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0141|Volts ¶141]]; mechanism, medium confidence)
  > you can actually torque the shaft
- No rule requires analog safeguards; utilities adopt them financially because transformers can cost hundreds of millions of dollars, by Miller's figure, with at least two to three years' lead time. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0143|Volts ¶143]]; fact, medium confidence)
  > there’s no rule to do this, no requirement to do this yet
- Long-lead equipment queues are made worse by hyperscalers buying equipment ahead of utilities, which Miller says makes replacement after a hack still harder. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0143|Volts ¶143]]; opinion, medium confidence)
  > we can’t even get in the front of the line
- AI speeds both vulnerability discovery and vendor patching, but grid patching remains limited by reboots, so operators may need redundancy or [[Planned Outage|scheduled outage]] windows. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0146|Volts ¶146]]; mechanism, medium confidence)
  > AI is really good at finding vulnerabilities.
- AI lowers the computing barrier to modeling large grid sections alongside gas, transport and communications, which enables attackers to plan multi-infrastructure cascades by sequencing key-component hits; Miller says no answer exists yet. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0151|Volts ¶151]]; forecast, medium confidence)
  > multi-infrastructure cascade by key component attacks
- [[Cybersecurity and Infrastructure Security Agency|CISA]]'s CI Fortify, still a suggestion, asks infrastructure operators to exercise islanding for a day or a week without connectivity while keeping essential services running. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0153|Volts ¶153]]; fact, high confidence)
  > we call it turtle mode
- Miller says physical threats to the grid, from animals, Mylar balloons and gunfire, are orders of magnitude worse than cyber in practice. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0169|Volts ¶169]]; opinion, medium confidence)
  > Orders of magnitude worse than the cyber.
- CIP's physical security standard for big transmission substations requires ballistic protection for transformers against gunshots, as Miller describes it. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0173|Volts ¶173]]; fact, medium confidence)
  > put up ballistic protection for the transformers
- Distributing assets widely expands the attack surface but reduces physical threat, because an attacker cannot reach everything and any single hit matters less. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0175|Volts ¶175]]; mechanism, medium confidence)
  > you actually take the threat away in a lot of cases
- CISA's list of vulnerabilities attackers are actually exploiting tells owners facing many flaws which ones to treat first; its templates also let small owners without security teams raise the floor. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0181|Volts ¶181]]; mechanism, high confidence)
  > it goes on this special list that CISA maintains
- Without mandatory incident reporting under CIRCIA there is no actuarial cyber data, so regulators, insurers and owners cannot tell what works or where to spend. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0184|Volts ¶184]]; opinion, medium confidence)
  > We don’t have any actuarial data without this kind of reporting.
- Sector cyber rules should be harmonized because gas, electric, water and transport all share flow-control technology, yet multi-utility owners run separate compliance organizations and vendors write separate software versions. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0190|Volts ¶190]]; opinion, medium confidence)
  > it’s all flow control

## Numbers

| Metric | Value | Unit | As of | Region | Speaker | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Original [[North American Electric Reliability Corporation\|NERC]] generator registration threshold | 75 | MVA aggregate behind a single [[Point of Interconnection\|point of interconnection]], on a 100 kV system | 2026-08 | North America | Patrick Miller | [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0027\|Volts ¶27]] |
| Project size chosen to stay under the NERC threshold | 74.5 | MVA | 2026-08 | North America | Patrick Miller | [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0027\|Volts ¶27]] |
| Lowered registration threshold for [[Inverter-Based Resource\|inverter-based resources]] | 20 | MVA on a 60 kV system | 2026-08 | North America | Patrick Miller | [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0061\|Volts ¶61]] |
| Impact window defining a critical system under CIP | 15 | minutes | 2026-08 | North America | Patrick Miller | [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0027\|Volts ¶27]] |
| Transmission voltage above which an owner may be in CIP scope | 100 | kV | 2026-08 | North America | Patrick Miller | [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0035\|Volts ¶35]] |
| Maximum CIP penalty, inflation-adjusted, never actually imposed | over 1.8 million (commonly cited as 1 million) | USD per day per violation | 2026-08 | United States | Patrick Miller | [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0047\|Volts ¶47]] |
| NERC regions auditing registered entities | 6 | regions | 2026-08 | North America | Patrick Miller | [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0049\|Volts ¶49]] |
| Share of undocumented inverter comms found that Miller says are commodity-board components | 99 | percent, personal estimate | 2026-08 |  | Patrick Miller | [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0089\|Volts ¶89]] |
| [[Computational Load\|Data center load]] dropped in the [[PJM Interconnection\|PJM]] event as stated on air | 3 | GW | 2026 | PJM | Patrick Miller | [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0113\|Volts ¶113]] |
| Time to stabilize the PJM [[Large Load Loss Event\|data center load drop]] | 10 | minutes | 2026 | PJM | Patrick Miller | [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0115\|Volts ¶115]] |
| Minimum replacement lead time for a major transformer | 2 to 3 | years | 2026-08 | United States | Patrick Miller | [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0143\|Volts ¶143]] |
| Separate grids in North America as counted by Miller | 4 | grids | 2026-08 | North America | Patrick Miller | [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0137\|Volts ¶137]] |

## Mental Models

- **All-hazards reduction to grid physics:** Ask what a load, generator or line drop does to the system, not what caused it. Cyber, backhoe, squirrel and flood then share one set of remedies, and a physical rationale for rules also covers malicious triggers. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0121|Volts ¶121]])
- **Cyber-informed engineering:** Design the physical system so software cannot command a catastrophic result: undersized pipes, pumps, analog relays and float valves bound the worst case regardless of a digital compromise. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0136|Volts ¶136]])
- **Living on a diet of poison fruit:** When untrusted hardware is already everywhere, keep using it while managing risk through narrow isolation, over-monitoring, sampling inspections and possibly replacing software and firmware rather than ripping it out. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0097|Volts ¶97]])
- **Narrow the allowed channel, then detect on it:** Prevention cannot be complete, so restrict a device to a small band of allowed behavior and inspect every message in that band, turning unbounded trust into a bounded detection problem. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0102|Volts ¶102]])
- **Turtle mode:** Plan for operators to disconnect, run essential services for a day or a week without connectivity, and reopen when safe; start per asset owner, then study interdependencies. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0153|Volts ¶153]])
- **Regulatory floor plus market forces:** Regulate the minimum, then rely on insurers, counterparties, retained operating data and blackout investigations to discipline behavior above that floor, accepting that rules look in the rear view mirror. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0123|Volts ¶123]])
- **Actuarial cyber data:** Like health risk tables built on long records, cyber spending needs a modest shared dataset of incidents and outcomes; without it, controls are chosen by guesswork. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0184|Volts ¶184]])
- **Diversity as a defense:** Device variety and [[Interconnection|interconnection]] separation make a single attack on everything improbable, shifting concern to well-chosen key points that cause regional harm. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0139|Volts ¶139]])

## Predictions

- [ ] Security obligations will eventually be extended to [[Inverter-Based Resource|inverter-based resources]] registered under the 20 MVA threshold. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0063|Volts ¶63]])
  > that’s likely gonna be coming in the future
- [ ] New AI-era generation will be overwhelmingly gas-fired, tightening electricity's dependence on gas. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0159|Volts ¶159]])
  > almost all of them are gonna be gas generators
- [ ] After a period of national manufacturing retreat, countries will find it unsustainable and return to open, transparent standards. (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0167|Volts ¶167]])
  > the solution to this is transparency

## Disagreements

- **Wholesale ban on Chinese inverters:** A wholesale ban is a bad idea; Chinese gear is good quality and already widespread, so manage it by isolation, transparency and inspection. Against: The ban discussed by the Trump administration, as raised by David Roberts (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0102|Volts ¶102]])
- **Rogue devices in inverters:** Undocumented radios are mostly commodity-board parts, so their mere presence should be read with a grain of salt rather than as a planted capability. Against: The sinister reading of the 2025 Reuters investigation, as raised by David Roberts (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0091|Volts ¶91]])
- **Continental blackouts:** Separate interconnections and device diversity make nationwide blackouts unrealistic. Against: The movie scenario of one hack cascading across the country, raised by David Roberts (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0139|Volts ¶139]])
- **Distributed attack surface:** Dispersal reduces physical threat because attackers cannot be everywhere, even if it adds points of entry. Against: David Roberts's concern that distribution makes the attack surface unmanageably large (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0175|Volts ¶175]])
- **Incident reporting:** CIRCIA reporting is needed so the sector gets usable data, even if disclosure is embarrassing. Against: Industry resistance to reporting incidents (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0184|Volts ¶184]])
- **[[Cybersecurity and Infrastructure Security Agency|CISA]] funding:** CISA needs more funding and activity, though not as a regulator, because it raises the floor for owners with no security staff. Against: Current federal cuts to CISA's budget and staff (Patrick Miller, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0179|Volts ¶179]])

## Concepts

- [[Critical Infrastructure Protection Standard]]
- [[Mandatory Reliability Standard]]
- [[Low-Impact BES Cyber System]]
- [[Bulk Electric System]]
- [[Bulk Power System]]
- [[Inverter-Based Resource]]
- [[Distributed Energy Resource]]
- [[DER Aggregation]]
- [[Virtual Power Plant]]
- [[NERC Level 3 Alert]]
- [[Computational Load Entity]]
- [[Large Load Loss Event]]
- [[Ride-Through]]
- [[Load Ride-Through]]
- [[Gas-Electric Coordination]]
- [[Grid Resilience]]
- [[Public Utility Commission]]
- [[Data Center]]

## Entities

- [[North American Electric Reliability Corporation]] (organization)
- [[Federal Energy Regulatory Commission]] (agency)
- [[Cybersecurity and Infrastructure Security Agency]] (agency)
- [[US Department of Homeland Security]] (agency)
- [[National Association of Regulatory Utility Commissioners]] (organization)
- [[Securities and Exchange Commission]] (agency)
- [[PJM Interconnection]] (market)
- [[Electric Reliability Council of Texas]] (market)
- Patrick Miller (person)
- Emma Stewart (person)
- David Roberts (person)
- [[Iberian Blackout]] (event)
- Volt Typhoon (event)
- Salt Typhoon (event)
- Cyber Incident Reporting for Critical Infrastructure Act (law)

## Referenced Sources

- Reuters investigation into undocumented communication devices in Chinese solar inverters and batteries (2025), Reuters (report, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0088|Volts ¶88]])
- Cybersecurity Baselines for Electric Distribution Systems and [[Distributed Energy Resource|DER]] Aggregators, [[National Association of Regulatory Utility Commissioners]] (report, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0071|Volts ¶71]])
- Cyber Performance Goals, [[US Department of Homeland Security|Department of Homeland Security]] (report, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0075|Volts ¶75]])
- [[North American Electric Reliability Corporation|NERC]] [[Inverter-Based Resource|inverter-based resource]] study, North American Electric Reliability Corporation (report, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0059|Volts ¶59]])
- [[NERC Level 3 Alert|NERC Level 3 alert]] on [[Computational Load|computational load]] entities, North American Electric Reliability Corporation (report, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0113|Volts ¶113]])
- CI Fortify, [[Cybersecurity and Infrastructure Security Agency]] (report, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0151|Volts ¶151]])
- Known Exploited Vulnerabilities list, Cybersecurity and Infrastructure Security Agency (dataset, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0181|Volts ¶181]])
- Essay arguing critical infrastructure cyber [[Frequency Regulation|regulation]] is headed in the wrong direction, Patrick Miller (other, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0176|Volts ¶176]])
- Mylar Squirrel Twitter account tracking animal and balloon grid incidents (other, [[Volts 2026-08-07 Grid cybersecurity how big is the threat & what should we do about it (Transcript)#^p0171|Volts ¶171]])

## Open Questions

- When and in what form will cybersecurity duties reach [[Inverter-Based Resource|inverter-based resources]] registered under the 20 MVA threshold?
- Who will secure and audit a [[Virtual Power Plant|VPP]] that aggregates resources across several states, given the state-federal jurisdictional split?
- Can device-level security be imposed on hardware imported from China without a ban?
- How can grid operators patch at AI speed when devices need reboots and outages cannot simply be scheduled?
- Would an announced threat to use access to US energy systems count as an act of war, given no such response to the telecom intrusions?
- How should multi-infrastructure cascades across power, gas, transport and communications be modeled and reduced?
- What minimal set of incident data would CIRCIA need to deliver useful actuarial information?
