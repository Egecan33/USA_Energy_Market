---
type: episode
title: Volts 2021-11-24 The long-term promise of 24 7 carbon-free electricity
show: Volts
date: '2021-11-24'
duration_min: 18
episode_url: https://www.volts.wtf/p/the-long-term-promise-of-247-carbon
transcript: '[[Volts 2021-11-24 The long-term promise of 24 7 carbon-free electricity (Transcript)]]'
status: seed
generated: true
created: '2026-11-02'
updated: '2026-11-02'
---

[[Volts]] · 2021-11-24 · [Listen](https://www.volts.wtf/p/the-long-term-promise-of-247-carbon) · [[Volts 2021-11-24 The long-term promise of 24 7 carbon-free electricity (Transcript)|Transcript]]

Over the course of the last few days … [checks calendar] … er, month, I’ve been digging into the new trend in voluntary climate action: procuring 24/7 carbon-free electricity (CFE), matching consumption with production every hour of every day.

In my first post, I introduced the idea and explained what motivates it and what it entails. In my second, I puzzled through the biggest controversy around it, which is about whether it’s the right goal at all — whether companies and cities ought instead to focus solely on reducing emissions (with no regard to who produced them, or where).

This post will make a great deal more sense to you if you’ve read those.

Today, in the final post in this series (promise), we’re going to look at some new modeling of 24/7 procurement from Princeton’s [[Princeton ZERO Lab|ZERO Lab]] and see if it can shed some light on the trade-offs among different procurement strategies. Then we’ll wrap up with some provisional conclusions.

The model

ZERO Lab models three scenarios for voluntary corporate clean-energy procurement, with 10 percent participation from the commercial and industrial (C&I) sector: no procurement (as a baseline), procuring for 100 percent annual match on a volumetric basis, and procuring for 24/7 match.

Each scenario is run in two separate markets, California and the [[PJM Interconnection]] (an electricity [[Balancing Authority|balancing area]] that covers 13 Northeastern states and DC). Modeling in two markets helps tease out how 24/7 could unfold differently depending on how clean a grid is to begin with — high penetration of variable renewables in California vs. a relatively dirty grid in the Northeast.

The model is premised on the idea that participating C&I customers aggregate their demand and pool their purchasing power, effectively acting as a miniature balancing authority. This may or may not be how things play out in the real world. Customers could act on their own, disaggregated and uncoordinated. The lab’s going to model that kind of scenario soon.

Note: The lab did not model a procurement strategy optimized to reduce maximum carbon emissions. (Jesse Jenkins, who leads the lab, refuses to use the word “emissionality.” He insists on “carbon-optimized procurement.” Don’t worry, he’ll crack like the rest of us.) Modeling carbon-optimized procurement would have been a lot of extra work and the funder of the research, [[Google]], did not ask or pay them to do it, so if you’re a wealthy corporate or philanthropy out there reading this, pay the lab to model it!

Let’s look at a few of the findings.

24/7 procurement reduces the [[Carbon Intensity|carbon intensity]] of a company’s energy portfolio

As companies push their CFE scores higher — meaning, as they match more and more of their hourly consumption with hourly production of CFE — they reduce the carbon intensity of their portfolio. At a certain level of CFE, they reduce it beyond what they would accomplish with 100 percent annual matching.

Take California. It already has a fairly clean grid — every company starts with a minimum CFE score of 64 percent, just by being located there. If a company procures the cheapest clean energy to match 100 percent of its annual consumption, its CFE score gets to 75 percent. There are still 25 percent of hours in which it is drawing on at least some fossil energy.

As a company’s CFE scores rise beyond 75 percent, the emissions rate of its portfolio falls further, steadily to zero at a CFE score of 100 percent.

(Another note here: “Current technologies” means wind, solar, batteries, and, at least in California, [[Hydrothermal Geothermal Power|conventional geothermal]]. “Advanced technologies, no combustion” includes advanced geothermal and nuclear, along with [[Long-Duration Energy Storage|long-duration energy storage]]. “Advanced technologies, full portfolio” includes all of the above, plus natural gas with [[Carbon Capture and Storage|carbon capture]] and sequestration [CCS] and combustion turbines running on zero-carbon hydrogen fuels. The reason the green bar never fully reaches a zero emissions rate is that there are residual emissions associated with natural gas and CCS.)

PJM is a different story. It’s pretty dirty — participants there start with a baseline CFE score of just 22 percent. So a simple strategy of 100 percent annual matching results in a huge drop in emissions rate, though it only gets participants to a CFE score of 62 percent. Once again, as participants raise their CFE scores beyond that, the emission rate declines to zero.

However, 24/7 procurement does not just reduce participants’ own emissions rates.

24/7 procurement drives more system-level carbon reductions

In California, if 10 percent of the C&I sector participates, 24/7 procurement would reduce more system-level (as opposed to participant-level) emissions than a 100 percent annual matching strategy, starting at a collective CFE score of 88 percent.

There are two explanations for this. The first is a volume effect — participants doing 24/7 matching simply have to buy more CFE, and with more CFE, more fossil generation is displaced. The second is a timing effect — participants doing 24/7 matching procure resources that better match demand patterns, thus displacing more fossil generation.

Here’s PJM:

PJM starts out with much less solar and wind. That means that, while the volume effect does advantage 24/7 once CFE scores reach 90 percent, the timing effect isn’t very pronounced (the [[Marginal Unit|marginal generator]] is basically always fossil), and the net difference doesn’t amount to much.

So 24/7 procurement reduces more system-level emissions than 100 percent annual matching, but only at relatively high CFE scores and not by a huge amount.

24/7 procurement comes at a relatively steep cost premium

There’s no two ways about it: 24/7 procurement costs more. And the costs rise as CFE scores get closer to 100 percent, especially if only current technologies are available.

Here’s California.

Note that covering that last 10 percent, getting from 90 to 100 percent CFE, sees costs rapidly escalate, especially for the last 2 percent.

If only commercially available technologies are put to use, [[Hourly Matching|24/7 CFE]] is 64 percent more expensive than 100 percent annual matching. If a full portfolio of technologies is available, it’s only 39 percent more expensive.

The current technology costs are easy to explain: it’s extremely expensive to cover the last 10 percent of consumption with only wind, solar, batteries, and conventional geothermal. But why is the green line so much lower than the blue line?

The difference between blue and green comes down to which clean-firm sources are available. The “no combustion” set — long-duration energy storage, advanced geothermal, and advanced nuclear — has high fixed costs (labor and construction) and low variable costs (operation and maintenance).

But the “full portfolio” set includes combustion-based sources like natural gas with CCS and turbines running hydrogen fuels, which have lower fixed costs but higher variable costs, and that turns out to be much cheaper when the sources are run at low utilization rates, as these will be.

In PJM, the cost differential is even greater:

With only currently available technologies — which, remember, do not include geothermal in PJM — the cost of 24/7 procurement is 139 percent higher than the cost of 100 percent annual matching. Yikes.

But with the full portfolio, 24/7 is only 54 percent more expensive. In PJM, “procuring clean firm generation or long duration energy storage technologies can significantly lower marginal abatement costs, particularly at higher CFE scores.” It really helps, on a dirty grid, to have some clean-firm sources that cover the last few percent.

OK, let’s pause here and assess what we’ve learned. We know that 24/7 procurement can reduce and eventually zero out the carbon intensity of a participant’s own portfolio, though of course, from a climate perspective, that’s basical…

This is a public episode. If you'd like to discuss this with other subscribers or get access to bonus episodes, visit www.volts.wtf/subscribe
