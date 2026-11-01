---
type: paper
title: Reliability and competitive electricity markets
authors:
- Paul L. Joskow
- Jean Tirole Z
year: 2004
venue: The RAND Journal of Economics
doi: 10.1111/j.1756-2171.2007.tb00044.x
url: https://doi.org/10.1111/j.1756-2171.2007.tb00044.x
importance: seminal
fulltext: true
pillars:
- wholesale-design
- capacity-adequacy
- reliability-resilience
- retail-affordability
- regulation-institutions
tags:
- pillar/wholesale-design
- pillar/capacity-adequacy
- pillar/reliability-resilience
- pillar/retail-affordability
- pillar/regulation-institutions
signal: 5
status: draft
generated: true
created: '2026-11-02'
updated: '2026-11-02'
---

[[Paul Joskow|Paul L. Joskow]], Jean Tirole Z (2004). *Reliability and Competitive Electricity Markets*. The RAND Journal of Economics.

[doi:10.1111/j.1756-2171.2007.tb00044.x](https://doi.org/10.1111/j.1756-2171.2007.tb00044.x)

## Summary

[[Paul Joskow|Joskow]] and Tirole derive a benchmark for electricity reliability under competition, then examine why non-market rules can change its outcome. The supplied full text is the May 2004 NBER working paper, not a verified copy of the final 2007 journal article. Their benchmark contains both real-time-price-responsive consumers and customers on fixed marginal retail prices. Competing retailers and generators can implement the second-best allocation only if prices equal social opportunity costs, available generation remains usable during rationing, retailers face actual real-time consumption costs, interruption choices are sufficiently flexible, and consumer load profiles share a common shape.

The two-state model explains how scarcity rents recover [[Peaking Power Plant|peaker]] investment and why some rationing of fixed-price customers can be optimal. Binding price caps can remove these rents. Capacity obligations can compensate, but only with suitable generator eligibility, coverage of all demand and capacity-[[Asymmetric Price Pass-Through|price pass-through]]. With many distorted state prices, a cap and one capacity payment generally cannot reproduce the optimum. Capacity-only contracts may relocate market power into the forward market; contracts fixing energy prices change withholding incentives. Unexpected caps after investment also create regulatory hold-up.

The authors next separate inefficient dispatch of [[Independent System Operator|ISO]]-procured units from [[Uplift|uplift]] cost recovery. Either can change long-run investment, and charging procurement costs across all hours versus only peak hours changes which capacity is crowded out. Finally, a cascading collapse destroys the usefulness of otherwise available generation and makes reserves a public good. Their uncertain-availability model calls for full service with ample reserves, then reserve reduction, then controlled load shedding. Mandatory reserve purchases address free riding, but small reserve-rule errors can create large price swings. This theoretical implementation problem remains unresolved; the paper supplies neither a calibrated modern reserve curve nor evidence that a current regional market satisfies its assumptions.

## Question

When can competitive generation and retail supply deliver efficient reliability, and how do price caps, capacity obligations, [[Independent System Operator|ISO]] procurement, [[Uplift|uplift]] and network-collapse risk alter that allocation?

## Method

Read all 52 extracted pages, including references. Analytical welfare optimization and competitive-equilibrium decentralization; two- and three-state examples and comparative statics; a Cournot peaking-sector model; and an uncertain-availability collapse model. No econometric identification or calibrated simulation. The text is NBER Working Paper 10472, May 2004, while the registry uses the final-publication year 2007; all quotes/pages here refer to the supplied working-paper version.

## Findings

- Proposition 1 (pp.15–16) is a conditional second-best benchmark. Competitive generators and [[Load-Serving Entity|LSEs]] offering two-part tariffs implement the planner's allocation despite price-insensitive consumers only if wholesale real-time prices equal social opportunity costs; rationing uses available generation; LSEs settle their actual aggregate real-time consumption; responsive customers are never rationed while other customers' LSEs may choose arbitrary state-contingent interruption; and load profiles are identical up to scale. Dispatch is $u_i(c)=1$ for $c<p_i$ and zero for $c>p_i$. Free entry requires $I(c)=E[\max(p_i-c,0)]$ for positively installed technologies (eqs.1,4; pp.13–14). Here $p_i,c$ are currency per electricity unit, $u_i$ a dimensionless utilization fraction, $I(c)$ investment cost per one-unit-output plant, and $E$ the state-frequency average. Output and the horizon are normalized; this is not directly a dollar-per-MW-year tariff. (p. 15)
  > The following proposition shows that, despite rationing and price-insensitive consumptions, [[Retail Choice|retail competition]] is consistent with Ramsey optimality provided that ﬁve assumptions are satisﬁed:
- The paper defines $\mathrm{[[Value of Lost Load|VOLL]]}_i=(\partial S_i/\partial\alpha_i)/(\partial D_i/\partial\alpha_i)$ (p.11): additional gross surplus per additional electricity unit delivered when the served fraction $\alpha_i$ rises. $S_i$ is money-valued gross surplus, $D_i$ consumption and $\alpha_i\in[0,1]$ dimensionless. If $D_i(p,\alpha_i)=\alpha_i D_i(p)$, the denominator is unrationed demand. With fully anticipated rolling outages, $S_i(p,\alpha_i)=\alpha_i S_i(D_i(p))$ and VOLL is average gross surplus [[Per-Unit Voltage|per unit]] consumed. Unexpected interruptions can cost more because consumers lose opportunities to change activities in advance (pp.10–12). The planner's interior rationing condition is $p_i=\mathrm{VOLL}_i$ (pp.14–15). VOLL here is not one universal constant independent of anticipation or outage circumstances. (p. 11)
  > The value of lost load (VOLL) is equal to the marginal surplus associated with a unit increase in supply to these consumers,
- In section 2.4 (pp.17–18), $f_1+f_2=1$ are off-peak/peak frequencies, $I_1,I_2$ investment costs per unit of baseload/[[Peaking Power Plant|peaker]] capacity and $c_1,c_2$ operating costs per electricity unit. Free entry requires $f_1(p_1-c_1)+f_2(p_2-c_1)=I_1$ and $f_2(p_2-c_2)=I_2$, hence $p_2=c_2+I_2/f_2$: scarcity rents recover investment. Proposition 2 shows that the second-best optimum can ration fixed-price customers. With anticipated outages, rationing is desirable if $S_2(D_2(p))<p_2D_2(p)$. As peaks become very infrequent, the wholesale peak price can become arbitrarily high while the fixed retail price remains bounded. Rationing partly recreates the response prevented by the tariff/meter. This is a symbolic limiting example, not a numerical reliability target or a recommendation to ration responsive demand. (p. 18)
  > Proposition 2 Rationing (α2 < 1) of price-insensitive consumers may be optimal.
- With competitive baseload but an n-firm Cournot peaking sector, firms first choose available capacity, then supply energy (pp.20–21). More firms, more elastic responsive demand or conversion of fixed-price customers to responsiveness reduces markups. A cap $p^{max}=p_2^*=c_2+I_2/f_2$ restores the two-state benchmark; a lower cap creates a shortage of peakers absent compensation. The required capacity payment satisfies $I_2-p_K=f_2(p^{max}-c_2)$, equivalently $p_K=f_2(p_2^*-p^{max})$. $p_K$ is currency per capacity unit over the normalized horizon. Capacity costs must also enter customer incentives: charging responsive users only capped energy prices causes excess peak consumption (p.22). The result assumes contracted generators must supply when called, excluding ex-post withholding. The horizon is below three years; $I_2$ can represent maintaining existing peakers rather than building new ones. (p. 21)
  > A price cap pmax = p∗2 = c2 +(I2 /f2 ) restores the Ramsey optimum.
- Proposition 3 (pp.24–26) limits what one price cap and one capacity payment can accomplish. With competitive baseload, at most three aggregate states and hence at most two market-power states, the Ramsey allocation is attainable if off-peak plants also receive capacity payments, all customer demand including responsive demand counts toward obligations, and capacity prices reach all customers. In the three-state case, set the cap at the competitive price in the lower-demand market-power state and use $p_K=f_3(p_3^*-p^{max})$ for the remaining shortfall (p.25). With more than two distinct distorted state prices, two instruments generally cannot correct entry, dispatch and consumption in every state. This instruments-versus-targets result does not establish the efficiency of a particular modern auction. (p. 26)
  > Proposition 3 Capacity obligations have the potential to restore investment incentives by compensating generators ex ante for the shortfall in earnings that they will incur due to the price cap. Suppose that baseload generation is competitive:
- Capacity-only contracts can move market power into the [[Forward Capacity Market|forward capacity market]] instead of eliminating it (pp.22–24). With all consumers responsive and the same n firms in capacity and spot markets, $p_K/f_2+p^{max}=p_2^C$, the uncapped Cournot price: the [[Reservation Charge|capacity charge]] replaces the suppressed energy markup. $p_K/f_2$ converts the normalized capacity payment into its peak-output equivalent. Contracts fixing both capacity and energy prices change spot withholding incentives: a fully contracted seller gains nothing from higher spot prices and must replace withheld supply at those prices. The authors distinguish this incentive effect from whether voluntary forward prices themselves are competitive; they do not assume all capacity contracts automatically mitigate market power. (p. 23)
  > If the contract establishes an [[Ex-Ante Price|ex ante price]] for the right to call on a speciﬁed quantity of generating capacity in the future but the price for the energy to be supplied ex post is not speciﬁed in the [[Forward Contract|forward contract]], then, as shown above, the contracts supporting the capacity obligation are unlikely to be eﬀective in mitigating market power unless the market for such contracts is more competitive than the spot market.
- An unannounced cap after peaking investment is sunk can appropriate scarcity rents even with competitive generators (pp.26–27). A cap at the highest peaker's operating cost covers production costs while preventing investment-cost recovery; in the two-state model the compensating payment is $p_K=f_2(p_2^*-p^{max})$. This is regulatory hold-up. When short-run supply and demand are both vertical, an administered VOLL price can provide the investment [[Signal Energy|signal]], but commitment is difficult and VOLL is hard to measure. A much lower cap recreates [[Missing Money|missing money]] (pp.27–28). Individual LSEs cannot be assumed to fund the entire shortfall voluntarily when other users share the reliability benefit. (p. 27)
  > The imposition of a price cap in this case is of course a hold-up on peak-load investments (peakers).
- The paper reproduces a 2004 New England market-monitor illustration: marginal resources offer $60/MWh and $65/MWh, clearing initially at $65/MWh. A $100/MWh unit dispatched out of merit is entered as a zero offer; if it displaces all energy from the $65 unit, clearing falls to $60/MWh. The [[Independent System Operator|ISO]] separately compensates the out-of-merit unit. The model extension assumes externally financed procurement $K_2^0\le K_2^*$ and inefficient off-peak dispatch. Proposition 4 predicts lower off-peak prices and greater off-peak output with capacity fixed; after entry adjusts, prices return to benchmark levels but peakers replace baseload one for one, $K_1^*-K_1^{LT}=K_2^0$, until baseload reaches zero (pp.30–33). The illustration supplies no MW quantities or [[Uplift|uplift]] totals and is not a statement of current settlement rules. (p. 29)
  > When a $100 per MWh resource is dispatched out-of-merit, it will be treated by the [dispatch] software as a resource with a $0 [per MWh] oﬀer. Assuming the energy produced by the $100 resource displaces all of the energy produced by the $65 resource, the [locational marginal] price will decrease to $60 per MWh.”
- For in-merit procurement financed by a uniform energy uplift $t$, the budget is $t[f_1D_1(p_1+t)+f_2D_2(p_2+t)]=K_2^0I_2$ (pp.34–35). $t,p_i$ are currency per electricity unit, $D_i$ the state output, $f_i$ dimensionless frequencies and $K_2^0I_2$ procured peaking investment cost in the normalized horizon. Producer prices $p_i$ differ from consumer prices $p_i+t$. With small purchases and continuing private peaker entry, producer prices remain at free-entry levels while baseload investment falls. Total peaker capacity is unchanged for equal-slope linear demands, a result explicitly described as not robust. Under Proposition 5's maintained demand conditions, larger purchases eventually remove private peaker entry, raise off-peak producer prices, lower peak producer prices and replace baseload with ISO-procured peakers (pp.35–38). (p. 35)
  > For small purchases K20 , production prices (p1 , p2 ) don’t move with the size of procurement. This is because the private sector still oﬀers peaking capacity beyond K20 and so peak and oﬀ-peak prices must remain consistent with the free-entry conditions.
- With procurement costs recovered only on peak energy, $f_2tD_2(p_2+t)=K_2^0I_2$ and $D_2(p_2+t)=K_1+K_2$ (pp.36–37). Assuming the resulting equation in total capacity has a unique solution decreasing in procurement, small purchases leave both producer prices and baseload capacity unchanged but reduce total peaker capacity: private peakers are crowded out by more than the public addition. Footnote 27 offers [[Peak Demand|peak demand]] elasticity at most one as a sufficient condition for the required local response. For larger purchases, Proposition 5 states that private peaker entry disappears and the characterization becomes the socialized-uplift case (p.38). The proof's last sentence says the peak price increases, conflicting with its contradiction argument and the proposition; that wording is flagged rather than treated as a separate established result. (p. 37)
  > K2 decreases as K20 increases : There is more than full crowding out of private investment in peakers by ISO purchases.
- Controlled rolling blackouts preserve the value of available generation: shedding load lets remaining resources serve high-value demand. A cascading collapse instead trips both generation and load, making otherwise available plants nearly valueless during the collapse (pp.38–39). A plant or transmission failure can impose an externality on other plants that subsequently trip. This difference supplies the model's public-good rationale for network support, distinct from mere scarcity of installed MW. Accounts of the August 2003 Eastern U.S.–Canada and September 2003 Italian blackouts illustrate the distinction historically; they do not estimate contemporary outage probabilities or validate today's reserve margins. (p. 39)
  > Under a [[Firm Load Shed|rolling blackout]], available generation is extremely valuable (actually, its value is VOLL). By contrast, available plants are almost valueless when the system collapses.
- The collapse model (pp.40–42) has nominal capacity $K$, investment cost $IK$, zero normalized production cost, inelastic requested load $D_i$, dispatched load $d_i\le D_i$, reserve ratio $r_i\ge0$, and readiness cost $s$ per unit scheduled capacity. Availability $\lambda\in[0,1]$ has CDF $H_i$ and density $h_i$. The operator chooses $(d_i,r_i)$ with $(1+r_i)d_i\le K$ before availability is revealed; if $\lambda(1+r_i)<1$, the entire modeled network collapses. With $v$ gross value per kWh served, the planner maximizes $E[\{[1-H_i(1/(1+r_i))]v-s(1+r_i)\}d_i]-IK$. Writing $\nu_i$ for capacity's shadow value and evaluating $h_i$ at $1/(1+r_i)$, interior positive-reserve conditions include $h_iv/(1+r_i)^2-s=\nu_i$ and $E[\nu_i]=I$ (eqs.11,13). Capacity, dispatch and scheduling share normalized single-period output units; the source provides no MW-year calibration. (p. 42)
  > For conciseness, we analyze only the case where it is optimal to accumulate reserves in each state.
- With state-independent availability and increasing $\lambda h(\lambda)/(1-H(\lambda))$, optimal dispatch has three regimes (pp.41–46). Off peak, serve all load at a fixed high ratio $r_H$ satisfying $h(1/(1+r_H))v/(1+r_H)^2=s$. At load $K/(1+r_H)$ capacity binds; load still fully dispatches while reserves decline as $r_i=K/D_i-1$. At $K/(1+r_L)$ the ratio reaches $r_L<r_H$, defined by $h(1/(1+r_L))/\{[1-H(1/(1+r_L))](1+r_L)\}=1$. Further requested load is curtailed with $d_i=K/(1+r_L)$ and the reserve ratio fixed. Reserve ratios, availability and probabilities are dimensionless; $K,D_i,d_i$ share output units. The source derives these thresholds symbolically without calibrating either ratio. (p. 46)
  > The socially optimal policy involves, as the forecasted demand grows, three regimes:
- In the collapse model, each user takes system reliability as exogenous and will not voluntarily pay for enough reserves; market reliability alone is limited to the probability atom at full availability $\lambda=1$ (p.44). Decentralization therefore requires consumers or LSEs to purchase reserves in proportion to load. The required investment quasi-rents are zero off peak, $h_iv/(1+r_i)^2-s$ during reserve reduction, and $[1-H_i]v/(1+r_L)-s$ during load shedding, averaging to $I$ (pp.44–46). In load-shedding states, consumers pay $v/(1+r_L)$ conditional on being served; its expectation includes survival probability $1-H_i$. This model-specific accounting is not a claim that current energy shortage prices must equal VOLL divided by a modern reserve requirement. (p. 44)
  > the possibility of system collapses make [[Operating Reserve|operating reserves]] a public good.
- A reserve ratio mandate does not by itself stabilize scarcity prices in the intermediate reserve-shedding regime. With inelastic load, total energy-plus-reserve demand and available supply are vertical and coincide; tiny errors or discretionary ratio changes can swing price between scheduling cost and the load-shedding-region value (pp.45–47). The operator can suppress scarcity rents with almost no change in reliability, weakening investment incentives. An alternative is an administered reserve price that yields the marginal social quasi-rent $h_iv/(1+r_i)^2-s$, evaluated at the collapse threshold. Estimating it still requires substantial discretion. The paper leaves this 'knife edge' pricing and operator-incentive problem open; it supplies no tested numerical reserve-demand curve. (p. 45)
  > Hence a small mistake in the choice of reserve ratio creates wild swings in the market price (from (1 + ri ) s to v/ (1 + ri ) conditionally on being served).

## Mental Models

- **The benchmark is an assumption audit:** Proposition 1 (pp.15–16) asks whether prices reflect opportunity cost, rationing keeps generation useful, [[Load-Serving Entity|LSEs]] settle time-specific actual consumption, responsive users can avoid administrative interruption, and interruption contracts match preferences. Failure of a particular assumption suggests a particular intervention; observing rationing alone does not establish a need for capacity payments.
- **Fixed retail tariffs hide state-specific opportunity cost:** For unrationed fixed-price customers, eq.5 (p.14) gives $E[(p^*-p_i)D_i'(p^*)]=0$, hence $p^*=E[p_i(-D_i')]/E[-D_i']$ if the denominator is positive. It is a demand-slope-weighted price, not generally load-weighted average wholesale cost. With anticipated rationing, eq.6 is $E[(p-p_i)\alpha_iD_i'(p)]=0$. Here $p,p_i$ are currency per electricity unit, $D_i'$ demand's price derivative, $\alpha_i$ the served fraction and $E$ the frequency average. Unexpected interruption costs alter this condition.
- **Cournot peakers price operating and capacity costs:** Equation 9 (p.20) is $[p_2-(c_2+I_2/f_2)]/p_2=[\widetilde D_2(p_2)-\widetilde D_1(p_1)+D_2(p)-D_1(p)]/[n\widetilde\eta_2\widetilde D_2(p_2)]$. $\widetilde D_i$ is responsive demand, $D_i$ fixed-price demand, $p$ fixed retail marginal price, $p_1,p_2$ wholesale prices, $n$ symmetric [[Peaking Power Plant|peaker]] firms and $\widetilde\eta_2=-\widetilde D'_2(p_2)p_2/\widetilde D_2(p_2)$ [[Peak Demand|peak demand]] elasticity. Both sides are dimensionless. $I_2/f_2$ converts normalized investment cost into a peak-output charge. Responsiveness reduces residual peak demand under oligopolistic control.
- **Two instruments cannot correct many distorted state prices:** A cap and capacity payment can repair a limited number of distorted margins (Proposition 3, pp.24–26). A payment replacing one technology’s expected missing revenue can overcompensate a higher-cost technology with a different operating [[Pattern Energy|pattern]] and still leave consumption incentives wrong. [[Revenue Adequacy|Revenue adequacy]], efficient dispatch and state-specific customer incentives are distinct tests.
- **Public procurement changes what the private sector builds:** The long-run comparison is public purchases plus the private capacity remaining after entry adjusts. Externally funded out-of-merit procurement can replace baseload with peakers; peak-only [[Uplift|uplift]] can crowd out more private peakers than the public addition. These are conditional equilibrium responses, not arithmetic identities about every [[Reliability Backstop Procurement|backstop procurement]] (pp.30–38).
- **[[Planning Reserve Margin|Reserve margin]] is not survival probability:** In section 4 (pp.40–46), $K$ is [[Installed Capacity Rating|installed capacity]], $(1+r_i)d_i$ ready capacity, $r_id_i$ reserves, and $1-H_i(1/(1+r_i))$ the probability of avoiding collapse. A larger ratio lowers the availability threshold needed for survival; it does not make MW certain to be available. Expected gross surplus is $[1-H_i]vd_i$, readiness cost is $s(1+r_i)d_i$, and a probability atom at $\lambda=1$ represents full availability. The all-or-nothing collapse deliberately abstracts from detailed transmission contingencies.
- **The source illustration has a quantitative boundary:** The p.29 illustration has $60/MWh and $65/MWh marginal offers and a $100/MWh out-of-merit unit treated as a zero offer. Under full displacement of the $65 unit, the price-setting offer becomes $60/MWh. No MW blocks, load level or duration are supplied, so total uplift, consumer savings and partial-displacement outcomes cannot be computed from it. No invented MW quantity or numerical reserve calibration is attributed to this source.

## Limitations

- Version mismatch: the registry identifies a 2007 paper, but the supplied full text is NBER Working Paper 10472, May 2004 (pp.1–2). No comparison with the final journal article was performed; page-specific findings belong to this version.
- Historical theory is not current institutional evidence. Early-2000s descriptions of price caps, [[Installed Capacity Rating|ICAP]] eligibility, reserve response times, ancillary-service percentages and pending U.S. reliability legislation do not establish 2026 rules.
- The baseline assumes ordered states, no intertemporal demand substitution, constant returns and homogeneous load profiles up to scale. It also assumes gross surplus is concave in the served fraction and that losing an opportunity to consume does not increase consumer net surplus. General heterogeneity and metering/rationing constraints are assigned to the companion retail-competition paper (pp.8–16).
- Capacity results rely on competitive baseload and restricted market-power states. The Cournot model uses a short horizon and enforceable capacity delivery, excluding ex-post withholding and rationing; it is not a model of every modern auction or accreditation method (pp.20–26).
- Procurement effects depend on financing, dispatch, demand slopes, entry and procurement size. Small-purchase [[Peaking Power Plant|peaker]] invariance with socialized [[Uplift|uplift]] relies on equal-slope linear demand; peak-only uplift assumes a well-behaved unique capacity solution (pp.30–38).
- The p.38 proof ends with the words “Hence p2 increases.” Its contradiction argument and Proposition 5 instead characterize a falling peak price for large purchases. The extraction follows the explicit proposition and retains this internal wording conflict.
- The reserve model has inelastic demand, one technology, zero normalized production cost and an all-or-nothing collapse. Three regimes specialize to state-independent availability and an interior positive-reserve optimum under an increasing scaled-hazard condition; actual discrete contingencies and topology are not modeled (pp.40–46).
- Extracted equations have layout/glyph artifacts. Formulas above transcribe the numbered equations and surrounding prose. The paper supplies no calibrated reserve distribution or numeric reserve thresholds; none were invented.
- The p.29 price illustration comes from a cited 2004 market-monitor review, not a new estimate by these authors. Full displacement is essential; no MW/duration or total-uplift inputs are given.
- All 52 supplied pages were read. This extraction does not establish a current price cap, present regional settlement rule, calibrated reserve-demand curve or empirical effect size.

## Implications

- Use these results as conditional theoretical mechanisms with working-paper page citations. Establish contemporary regional rules and figures from their dated tariffs/manuals.
- Separate capacity compensation for capped scarcity rents from [[Operating Reserve|operating reserves]] protecting against network collapse; they address different failures in this model.
- A capacity-mechanism explanation should cover resource eligibility, load obligations, customer [[Asymmetric Price Pass-Through|price pass-through]] and whether market power shifts to forward contracting.
- For public reliability procurement, trace dispatch treatment, market revenue, [[Uplift|uplift]] allocation and private-entry response before adding purchased MW to a long-run adequacy estimate.
- A scarcity-pricing lesson can explain why administrative reserve rules can move prices sharply with little reliability change; the paper does not provide a modern calibrated curve.
- The source dispatch illustration supports a bounded marginal-price example. Dollar uplift totals, MW quantities and current regional comparisons require separate evidence.

## Concepts

- [[Load-Serving Entity]]
- [[Retail Choice]]
- [[Dynamic Pricing]]
- [[Price Responsive Demand]]
- [[Resource Adequacy]]
- [[Capacity Mechanism]]
- [[Capacity Market]]
- [[Bilateral Capacity Contract]]
- [[Forward Contract]]
- [[Market Power Mitigation]]
- [[Missing Money]]
- [[Scarcity Pricing]]
- [[Uplift]]
- [[Price Formation]]
- [[Value of Lost Load]]
- [[Value of Service Reliability]]
- [[Operating Reserve]]
- [[Operating Reliability]]
- [[Cascading Outage]]
- State-Contingent Rationing
- Reserve Shedding
- Regulatory Hold-Up
