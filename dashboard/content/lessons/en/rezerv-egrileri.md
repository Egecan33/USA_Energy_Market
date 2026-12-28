---
id: rezerv-egrileri
track: rezerv
title: "MISO, NYISO and SPP reserve demand curves"
minutes: 25
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: []
source_metadata_lang: tr
sources:
  - title: "MISO Tariff Schedule 28, Demand Curves, 46.0.0 (yürürlük 2026-08-04)"
    url: "https://docs.misoenergy.org/miso12-legalcontent/Schedule_28_-_Demand_Curves_for_Operating_Reserve_and_Regulating_Reserve.pdf"
    section: "III ile VIII arası"
  - title: "FERC, 196 FERC ¶ 61,099, Docket ER26-2705-000 (2026-08-03)"
    url: "https://cdn.misoenergy.org/2026-08-03_196%20FERC%20%C2%B6%2061,099_Docket%20No.%20ER26-2705-000772634.pdf"
    section: "P 1"
  - title: "MISO başvurusu, Docket ER26-2705-000 (2026-06-01)"
    url: "https://cdn.misoenergy.org/2026-06-01%20Docket%20No.%20ER26-2705-000761282.pdf"
    section: "PDF s. 18, LOLP eğrisi"
  - title: "MISO BPM-002-r27: Energy and Operating Reserve Markets (yürürlük 2026-09-30)"
    url: "https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip"
    section: "4.2.4, 5.2, 5.2.1, 5.2.2, 5.2.2.1, 5.2.2.5, 5.2.3, 5.2.5.2, Attachment D 7.3.7"
  - title: "MISO BPM-005 Market Settlements, MS-OP-029-r61 (yürürlük 2026-11-11)"
    url: "https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip"
    section: "D.18 ile D.23 arası, D.34, D.35"
  - title: "Potomac Economics, 2025 State of the Market Report for MISO"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf"
    section: "s. 10, 30"
  - title: "Potomac Economics, MISO IMM Quarterly Report, Winter 2026"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/03/IMM-Quarterly-Report_Winter-2026-MSC.pdf"
    section: "s. 5"
  - title: "MISO ASM MCP dosyası, teslim 2026-10-30 (ex-post day-ahead)"
    url: "https://docs.misoenergy.org/marketreports/20261030_asm_expost_damcp.csv"
    section: "MCP Type, HE 1 ile HE 24, 2026-12-28'de okundu"
  - title: "MISO ASM MCP dosyası, teslim 2026-10-30 (real-time, final)"
    url: "https://docs.misoenergy.org/marketreports/20261030_asm_rtmcp_final.csv"
    section: "MCP Type, HE 1 ile HE 24, 2026-12-28'de okundu"
  - title: "NYISO Market Services Tariff, Rate Schedule 3 ve 4 (sayfa tarihi 2026-09-16)"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "2.21, 15.3.7, 15.4.4.3, 15.4.5.1, 15.4.6, 15.4.7, 21.4.1"
  - title: "NYISO başvuru mektubu, Uncertainty Reserves (2025-04-18)"
    url: "https://nyisoviewer.etariff.biz/viewerdoclibrary/Filing/Filing5304/Attachments/20250418_NYISOFlgLtr_UncrtntyRsrvs.pdf"
    section: "IV, s. 11"
  - title: "Potomac Economics, 2025 State of the Market Report for NYISO (2026-05)"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf"
    section: "PDF s. 21, 23, 85, 324"
  - title: "FERC, ISO-NE Capacity Performance Payment Rate kararı, Docket ER26-3047-000"
    url: "https://www.iso-ne.com/static-assets/documents/100038/er26-3047-000.pdf"
    section: "P 1, yürürlük 2026-09-01"
  - title: "SPP Integrated Marketplace Protocols, version 121 (2026-11-03)"
    url: "https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip"
    section: "4.1.5, 4.1.5.2, 4.1.5.3, 4.5.3.2, 8.2.5"
  - title: "SPP Integrated Marketplace Protocols, version 121a (2026-11-03, bekleyen metin işaretli)"
    url: "https://www.spp.org/Documents/78245/Integrated%20Marketplace%20Protocols%20121a.zip"
    section: "PDF s. 44, SCED dağıtım çözümü"
  - title: "SPP, RTO Expansion"
    url: "https://www.spp.org/western-services/rto-expansion/"
    section: "Batı genişlemesi, 2026-04-01"
  - title: "SPP Market Monitoring Unit, 2025 Annual State of the Market Report"
    url: "https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf"
    section: "PDF s. 107"
  - title: "Scott Harvey, Scarcity Pricing Background Discussion (2020-12-11)"
    url: "https://lmpmarketdesign.com/papers/ScarcityPricingBackgroundDiscussionHarvey-Presentation-Dec11_2020.pdf"
    section: "s. 4 ile 7 arası"
  - title: "SPP Markets Public Data Guide and Samples v36 (2026-09-17)"
    url: "https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip"
    section: "Portal sayfaları, FTP ağacı, SCARCITY-DEMAND örnek dosyaları (2026-01-30)"
  - title: "gridstatus istemci kodu, NYISO (ikincil kaynak)"
    url: "https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/nyiso.py"
    section: "rtasp, damasp"
  - title: "gridstatus istemci kodu, SPP (ikincil kaynak)"
    url: "https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/spp.py"
    section: "rtbm-mcp, da-mcp, operating-reserves"
  - title: "gridstatus istemci kodu, CAISO sabitleri (ikincil kaynak)"
    url: "https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/caiso/caiso_constants.py"
    section: "AS_REQ, PRC_AS, AS_RESULTS"
  - title: "18 CFR 35.28(g)(1)(iv)(A), kıtlık fiyatı tetikleyicisi"
    url: "https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-18?part=35&section=35.28"
    section: "(g)(1)(iv)(A)"
quiz:
  - q: "In MISO the requirement is 2,400 MW and the MSSC is 2,112 MW. Cleared reserve is 2,000 MW and LOLP is 0.02. The marginal energy offer is 60 dollars and the reserve offer 3 dollars. What is the LMP in dollars?"
    choices: ["757", "1,100", "1,157", "6,057"]
    answer: 2
    why: "35,000 × 0.02 = 700 dollars, but reserve is below the MSSC, so the floor is 1,100 dollars. The curve gives 1,100 dollars. LMP = 60 − 3 + 1,100 = 1,157. 757 forgets the floor. 1,100 is the reserve price, not the LMP."
  - q: "In NYISO the NYCA 30-minute target is 2,620 MW, $U=150$ MW and 2,000 MW clears. The 10-minute requirement is short within its $U$ band, so $SP_2=40$. What is the West 10-minute reserve price in dollars?"
    choices: ["300", "340", "665", "750"]
    answer: 1
    why: "The shortage is $d=620$ MW. The step boundaries shift by $U$: $435+U=585\\le 620<640=490+U$, so $SP_1=300$. West 10-minute is $SP_1+SP_2=340$. 665 forgets $U$ and puts 620 in the 600 to 655 step."
  - q: "In SPP, $B=50$ dollars. Reg-Up is 40 percent short, and the shortage comes from missing ramp (ramp scarcity). The marginal resource's clearing cost is 150 dollars. What price does the curve give, in dollars?"
    choices: ["100", "150", "250", "600"]
    answer: 0
    why: "Between 30 and 50 percent the factor is 2, so $2\\times 50=100$. Marginal cost comes in only under capacity scarcity. If the shortage came from missing capacity, the result would be max(150, 100) = 150. The two are not added, so 250 is wrong."
  - q: "In MISO, reserve has fallen to 400 MW and 35,000 × LOLP is about 11,493 dollars. What price does the Operating Reserve curve give?"
    choices: ["11,493", "10,000", "6,000", "35,000"]
    answer: 2
    why: "The curve is cut off at 6,000 dollars. 35,000 dollars scales the curve; it is not a price. 10,000 dollars is a separate value: Pricing VOLL, the price cap and the EEA3 administrative price."
  - q: "In MISO, $OR=100$, $RS=20$, $GOR=0$ and $GRS=15$. What is the Spinning Reserve price for a generation resource and for a demand resource, in dollars?"
    choices: ["120 and 120", "135 and 120", "135 and 135", "120 and 100"]
    answer: 1
    why: "A generation resource gets $OR+RS+GOR+GRS=135$. A demand resource gets $OR+RS=120$. The difference is the shadow price of the generation-based minimum requirement. A demand resource does not count toward that minimum, so the term is not added to its price."
---

A reserve demand curve is the value an RTO (Regional Transmission Organization, the regional grid and market operator) puts on each MW of reserve. The curve says how much the RTO is willing to pay for each MW that falls below the requirement. FERC requires this by rule: 18 CFR 35.28(g)(1)(iv)(A) says shortage pricing must be triggered in every pricing interval that shows a shortage of energy or reserves. The result passes straight into the LMP (Locational Marginal Price). In MISO, shortage intervals doubled to 70 in 2025, and two intervals hit $10,000/MWh in winter 2026. This lesson works through three different answers: MISO derives its curve from the loss of load probability, NYISO sets fixed steps by location, and SPP scales an offer-derived price with factors. CAISO's tariff could not be read, so for CAISO the lesson gives only the general rule and labels the rest as not confirmed.

## How it works

**A soft requirement.** The real-time dispatch model, SCED (Security-Constrained Economic Dispatch), solves energy and reserves together. The reserve requirement is not a hard limit. The model can go below it, but it books the curve value as a cost for every MW short. With no shortage, supply sets the reserve price. In a shortage the roles swap: the demand curve sets the price, and supply sets only how much is cleared.

**Why the reserve price passes into LMP.** Suppose the system is short of reserves. When load rises by 1 MW, a unit turns 1 MW of the reserve it was holding into energy. Reserve falls 1 MW further short, and the model books the curve value once more. So the marginal cost of 1 MW of energy is the energy offer, plus the curve value, minus the offer for the reserve that is no longer held.

**Cascading.** Reserves are nested by quality. Fast reserve also counts toward the slower requirements. So the price of a higher-quality product is the sum of the shadow prices of every requirement it counts toward. NYISO's tariff states this outright: higher-quality reserve substitutes for lower-quality reserve, and its price cannot fall below the lower-quality price. MISO and SPP use the same sum.

**Location.** Reserve counts only toward the requirements of the place where it sits. In NYISO, a MW in New York City counts toward the city, Southeast, East and statewide requirements. A MW in the West counts only toward the statewide requirement. So reserve in the city collects the longest sum. MISO prices by Reserve Zone, and SPP by Balancing Authority Area or Reserve Zone.

**Three families of curves, as of 2026-12-28.**

| | MISO | NYISO | SPP | CAISO |
|---|---|---|---|---|
| Shape | One $600 step, then 35,000 × LOLP with a floor and a cap | Fixed steps by location | Factor × cap, or factor × base price | Not confirmed |
| Curve input | Largest contingency and loss of load probability | Target MW and an uncertainty margin $U$ | Offer caps and the last three months of offers | Not confirmed |
| Top reserve value | $6,000 | $750, $775 for spin | $1,100 contingency, $600 Reg-Up | Not confirmed |
| Across products | Added, sum capped at Pricing VOLL | Added (cascade) | Added, "additive" | Not confirmed |
| Energy offer cap | $1,000, $2,000 if verified | $1,000, $2,000 if verified | $1,000 safety net, $2,000 if verified | Not confirmed |
| Rule source | Tariff Schedule 28, 2026-08-04 | MST pages, 2026-09-16 | Protocols v121, 2026-11-03 | Tariff could not be read |

Each of the three stands out for a different reason. MISO separates the VOLL (Value of Lost Load) that scales the curve from the VOLL that caps the price. NYISO writes an uncertainty margin, calculated to 95 percent confidence, into its curve definitions, and it has the most locations. In SPP the price is tied to a base derived from offers, so the curve moves each month with gas and start-up costs.

How high the curve goes depends on the market. NYISO's market monitor compares shortage revenue in its 2025 report: \$4,000 to \$12,000/MWh in ISO-NE and PJM in fairly small shortages, against \$750 to \$3,000/MWh in NYISO even in deep ones. The upper figures include capacity performance payments. They predate the cut of ISO-NE's performance payment rate from \$9,337 to \$3,500/MWh on 2026-09-01.

## Calculation

The identity common to all three markets is below. It is derived in the lesson Co-optimization: how reserves enter LMP.

::: formul
$$\lambda=c_i+\mu-o_i-\kappa_i$$

$$\text{in scarcity}\quad \mu=p_k$$
:::

| Term | Meaning | Unit |
|---|---|---|
| $\lambda$ | Marginal cost of one more MWh of load; the LMP when there are no losses or congestion | \$/MWh |
| $c_i$ | Energy offer of the marginal unit | \$/MWh |
| $o_i$ | Reserve offer of the same unit | \$/MW |
| $\mu$ | Marginal cost of one more MW of requirement; the reserve price | \$/MW |
| $p_k$ | Value of the partly used curve step | \$/MW |
| $\kappa_i$ | Shadow price of the unit's reserve capability limit, such as a ramp limit | \$/MW |

### MISO: ORDC

ORDC stands for Operating Reserve Demand Curve. LOLP (Loss of Load Probability) is the probability of losing load. MSSC (Most Severe Single Contingency) is the largest single failure.

::: formul
$$\mathrm{ORDC}(R)=\begin{cases}0 & R\ge Req\\ 600 & MSSC\le R<Req\\ \min\{6000,\ \max[1100,\ 35000\cdot\mathrm{LOLP}(R)]\} & R<MSSC\end{cases}$$

$$\mathrm{MCP}_{REG}=OR+RS+RR+GOR+GRS$$

$$\mathrm{MCP}_{SPIN,G}=OR+RS+GOR+GRS,\qquad \mathrm{MCP}_{SUPP,G}=OR+GOR$$

$$\mathrm{MCP}_{SPIN,D}=OR+RS,\qquad \mathrm{MCP}_{SUPP,D}=OR$$

$$\mathrm{MCP}_{URCP}=URCP,\qquad \mathrm{MCP}_{STR}=STR$$
:::

Source: Tariff Schedule 28 Section III (version 46.0.0, effective 2026-08-04) for the curve, BPM-002-r27 Section 5.2.3 for the price sums. The tariff states the curve in words; the cases form is our writing of it. LOLP does not enter above the MSSC: there the price is a flat \$600. The tariff names the LOLP curve but prints no table of it. MISO charted it in its 2026-06-01 filing: read off that chart, LOLP is about 0.6 with no reserve left, about 0.3 at 500 MW and just over 0.1 at 1,000 MW.

| Term | Meaning | Unit |
|---|---|---|
| $R$ | Cleared reserve | MW |
| $Req$ | Market-wide Operating Reserve requirement | MW |
| $\mathrm{LOLP}(R)$ | Loss of load probability at reserve level $R$ | Unitless |
| $MSSC$ | Reserve needed to cover the largest single failure. Below this level the LOLP part applies | MW |
| 600 | Step above the MSSC: $500 Tier I emergency offer floor + $100 contingency reserve offer cap | \$/MW |
| 1,100 | Floor below the MSSC: $1,000 Tier II emergency offer floor + $100 | \$/MW |
| 35,000 | System VOLL. Scales the curve; comes from a composite value of \$36,888 | \$/MWh |
| 6,000 | ORDC cap | \$/MW |
| $OR$ | Shadow price of the market-wide Operating Reserve balance | \$/MW |
| $RS$ | Shadow price of the Regulating + Spinning requirement | \$/MW |
| $RR$ | Shadow price of Regulating Reserve | \$/MW |
| $GOR,\ GRS$ | Shadow prices of the generation-based minimums | \$/MW |
| $URCP,\ STR$ | Shadow prices of Up Ramp Capability and Short-Term Reserve | \$/MW |
| G, D | Generation resource, demand resource | |

MISO's other curves, Schedule 28 Sections IV to VIII. Every price is zero once the requirement is met.

| Curve | Price | Note |
|---|---|---|
| Regulating Reserve | max($100, monthly peaker price) | Peaker price = average spot gas price × annual proxy heat rate, posted 7 days before the month |
| Regulating + Spinning | $98 | One step for any shortage since 2026-08-04. Before that, $65 applied to the first 10% |
| Up Ramp Capability | $5 to $96 | Since 2026-08-04, the higher of Pricing VOLL × LOLP and $98 × the probability of missing the Regulating + Spinning requirement |
| Down Ramp Capability | $0 | Product switched off |
| Short-Term Reserve | $500 below 2,500 MW cleared, $478 to 2,600, $434 to 2,800, $394 to 2,900, $393 to 3,000, $100 from 3,000 MW up to the requirement | Six steps |

FERC accepted the two changes of 2026-08-04 in 196 FERC ¶ 61,099 (Docket ER26-2705-000). MISO asked for them because ramp and reserve shortages had grown with wind and solar output.

**Pricing VOLL.** The default is $10,000/MWh. It works as the price cap and as the EEA3 (Energy Emergency Alert 3, the load-shedding stage) administrative price. Two circuit breakers lower it. It drops to $5,000 after four hours of EEA3 load shedding, or if the shortage is still going at the day-ahead close. It drops to $2,000 at the next close.

**Payment.** Amounts are paid to the Asset Owner, and costs are spread through the Cost Distribution charge types (MS-OP-029-r61). Ex post prices are computed with ELMP (Extended LMP). ELMP lets fast-start units, and their start-up and no-load costs, set the price.

::: dikkat
BPM-002-r27 (effective 2026-09-30) disagrees with the tariff in three places; the tariff governs. It still prints the old \$65 step for Regulating + Spinning and the old Up Ramp price. Attachment D Section 7.3.7 still gives VOLL as \$3,500. Section 5.2.2.1 gives the Tier II floor as \$1,100 in one sentence, while Section 5.2 and Schedule 28 give \$1,000. The \$1,100 floor of the curve comes from adding \$100 to it.
:::

### NYISO: steps and cascade

Source: MST Rate Schedule 4, Sections 15.4.4.3, 15.4.5.1, 15.4.7, on pages effective 2026-09-16. NYISO calls its LMP the LBMP (Location-Based Marginal Price).

::: formul
$$P^{West}_{30}=SP_1,\quad P^{West}_{10}=SP_1+SP_2,\quad P^{West}_{Spin}=SP_1+SP_2+SP_3$$

$$P^{East}_{Spin}=SP_1+\dots+SP_6,\qquad P^{SENY}_{Spin}=SP_1+\dots+SP_9$$

$$P^{NYC}_{Spin}=SP_1+\dots+SP_{12},\qquad P^{LI}_{Spin}=\sum_{i=1}^{9}SP_i+SP_{13}+SP_{14}+SP_{15}$$

$$d=T-q$$
:::

| Term | Meaning | Unit |
|---|---|---|
| $SP_i$ | Shadow price of reserve requirement $i$. In the example, $SP_1$ is NYCA 30-minute, $SP_2$ NYCA 10-minute, $SP_3$ NYCA spin and $SP_4$ East 30-minute | \$/MW |
| $P^{loc}_{prod}$ | Price by location and product. Locations are West, East, SENY (Southeast New York), NYC and LI (Long Island). Products are Spin, 10 and 30 | \$/MW |
| $T$ | Target level | MW |
| $q$ | Cleared reserve | MW |
| $U$ | Uncertainty Reserve Requirement | MW |
| $d$ | Shortage | MW |

NYCA (New York Control Area) 30-minute curve:

| Shortage $d$ | Price, \$/MW |
|---|---:|
| $d\le 0$ | 0 |
| $0<d<U$ | 20 |
| $U\le d<200+U$ | 40 |
| $200+U\le d<325+U$ | 100 |
| $325+U\le d<380+U$ | 175 |
| $380+U\le d<435+U$ | 225 |
| $435+U\le d<490+U$ | 300 |
| $490+U\le d<545+U$ | 375 |
| $545+U\le d<600+U$ | 500 |
| $600+U\le d<655+U$ | 625 |
| $d\ge 655+U$ | 750 |

Other curves. Each price applies up to the target.

| Requirement | Below target minus $U$ | Within $U$ of the target |
|---|---:|---:|
| Total Spinning | $775, single step | None |
| East Spinning, SENY Spinning | $40 | None |
| NYC Spinning, Long Island Spinning | $25 | None |
| Total 10-minute | $750 | $40 |
| East 10-minute | $775 | $40 |
| SENY 10-minute | $40 | None |
| NYC 10-minute, Long Island 10-minute | $25 | $20 |
| East 30-minute | $40 | $20 |
| SENY 30-minute | $500 below the extra SENY target band, $40 within the band | $20 |
| NYC 30-minute, Long Island 30-minute | $25 | $20 |

Regulation curve, Section 15.3.7, shortage $d$ against the hourly target: \$25 ($0<d<25$), \$525 ($25\le d<80$), \$775 ($d\ge 80$).

**Uncertainty margin.** The tariff requires the $U$ requirements to be calculated so that there is "a 95 percent probability" of covering the net effect of forecast uncertainty. The rule applies to the day-ahead 30-minute requirement and the real-time 10- and 30-minute requirements. NYISO filed the rule on 2025-04-18 and left the start date open until its software was ready. The tariff definition of these requirements carries the effective date 2026-09-16.

**Extra requirements.** When EDRP and SCR (NYISO's emergency demand response programs) are activated, Scarcity Reserve Requirements are added and separate curves apply (15.4.6.1.1, 15.4.6.2).

**Levels.** The base requirements are 1,310 MW for 10-minute and 2,620 MW for 30-minute reserves (monitor, 2025). The monitor recommends raising the curves. It reports that Dynamic Reserves is aiming for 2028.

**Payment.** Suppliers are paid on their day-ahead schedule. The difference from the real-time schedule settles at the real-time reserve price (15.4.6.3).

::: dikkat
The curve's boundaries shift by $U$. The 200, 325 and 380 in the table are not fixed MW. With $U=150$, the \$175 step runs from 475 to 530 MW. The 10-minute requirement also has a hard threshold: once the shortage passes $U$, the price jumps from \$40 to \$750.
:::

### SPP: factors and base price

Source: Integrated Marketplace Protocols v121 (2026-11-03), Sections 4.1.5, 4.1.5.2, 4.1.5.3, 8.2.5. The curves apply to Contingency Reserve, Regulation-Up, Regulation-Down, Ramp Capability Up and Down, and Uncertainty Reserve, in the DA Market and the RTBM (Real-Time Balancing Market).

::: formul
$$P^{CR}=F^{CR}\times(\text{Safety-Net Energy Offer Cap}+\text{CR Offer Cap})=F^{CR}\times(1000+100)$$

$$P^{RegUp}=\min\big(600,\ \max[MC\cdot I_{cap},\ F^{Reg}\cdot B]\big)$$

$$B=\text{average}\ \frac{SU+MRT\,(NL+E_{min})}{P_{min}}$$

$$MCP_{RegUp}=SP_{RegUp}+SP_{RegUp+Spin}+SP_{OR}$$

$$MCP_{Spin}=SP_{RegUp+Spin}+SP_{OR},\qquad MCP_{Supp}=SP_{OR}$$
:::

The cascade formula comes from Section 4.5.3.2 of the same version. Each $SP$ is the sum of the BAA and zonal shadow prices. The Ramp Up, Ramp Down and Uncertainty prices are each the shadow price of their own constraint. Reg-Down is outside the cascade.

| Term | Meaning | Unit |
|---|---|---|
| $F^{CR}$ | Contingency Reserve factor, table below | Unitless |
| $F^{Reg}$ | Regulation factor, table below | Unitless |
| $B$ | Regulation Base Demand Price. One per Balancing Authority Area, monthly, from the last three months of offers by units with a cold start of 10 minutes or less | \$/MW |
| $MC$ | Clearing cost of the marginal resource | \$/MW |
| $I_{cap}$ | 1 if the shortage comes from missing capacity, 0 if it comes from ramp | Unitless |
| $SU$ | Cold start cost | \$ |
| $MRT$ | Minimum run time | h |
| $NL,\ E_{min}$ | Average no-load cost; average cost of energy at minimum | \$/h |
| $P_{min}$ | Minimum output | MW |
| BAACRM | Balancing Authority Area Contingency Reserve Methodology | MW |

| Shortage | Factor |
|---|---:|
| Contingency Reserve, up to half the Reserve Sharing Group requirement above BAACRM | 0.25 |
| From half to all of it | 0.5 |
| Above all of it | 1 |
| Regulation, up to 30% of the requirement | 1 |
| 30% to 50% | 2 |
| 50% to 70% | 3 |
| 70% to 80% | 4 |
| 80% to 90% | 5 |
| Above 90% | Maximum, $600 |

**Ramp Capability.** The maximum scarcity price is the average, over units with a cold start of 10 minutes or less and a minimum run time of 60 minutes or less, of this sum: cold start, plus minimum run time times no-load, plus energy at minimum, all divided by maximum capacity. The levels are 1/6, 1/3, 1/2, 2/3, 5/6 and 1 times the maximum at shortages of up to 5%, 10%, 15%, 25%, 40% and above, rounded to the nearest dollar. The minimum is $10 upward and $0 downward.

**Uncertainty Reserve.** 0.05, 0.35, 0.55, 0.70 and 0.95 times $B$ at shortages of up to 5%, 10%, 15%, 20% and above, rounded to the nearest dollar. The minimum is $10.

**Caps (8.2.5).** Energy safety net $1,000, virtual offers $2,000, regulation $500, contingency $100, uncertainty $1,000. The energy floor is −$500. The $1,100 top = 1,000 + 100, and the $600 top = 500 + 100. A verified energy offer above $2,000 is capped at $2,000 in market clearing, and the resource may qualify for make-whole. The wording "not capped for dispatch" is only pending text in v121a and is not in force.

**Type of shortage.** Regulation scarcity is split by cause. Ramp scarcity uses the factor alone. Capacity scarcity takes the higher of the factor price and the marginal cost.

**Two areas.** SPP expanded into the Western Interconnection on 2026-04-01 and has had two Balancing Authority Areas since then: SPP (East) and SWPW (West). BAA and zonal curves are added together. The Protocols say "twelve Demand Curves" and list six. We read that as six curves in each of two areas.

The Protocols' own example shows the cascade (4.1.5(2)(a)): a 50 MW shortage of Supplemental Reserve sets the Supplemental price to \$1,100/MW, and the same \$1,100 shows up in Spinning, Regulation-Up and the energy LMP.

**How often.** In 2025 the real-time market averaged 63 short intervals a month for Regulation-Up, at an average scarcity price of \$282/MW, and 9 a month for Contingency Reserve, at \$546/MW (SPP Market Monitoring Unit). Day-ahead had none for either.

### CAISO: what could be confirmed

The tariff, the operating manual and OASIS did not open from our network on 2026-12-28. All we have is the general rule. The source is a 2020-12-11 presentation by Scott Harvey, then a member of CAISO's Market Surveillance Committee, so it is six years old.

::: formul
$$P=c_m+\text{penalty}$$
:::

| Term | Meaning | Unit |
|---|---|---|
| $P$ | Energy price when reserves are short | \$/MWh |
| $c_m$ | Lowest-cost energy offer | \$/MWh |
| penalty | Reserve penalty price | \$/MW |

Harvey makes two points. First, CAISO uses a higher penalty price in the scheduling pass than in the pricing pass. Second, real-time dispatch protects reserves with arbitrarily large penalties, so a power balance violation occurs before reserves go short. As of 2020, that was the reverse of the order described above for MISO, NYISO and SPP. Not verified: CAISO's current penalty values and the status of imbalance reserves and the EDAM (Extended Day-Ahead Market) changes.

## Example

### MISO: a published scarcity example

::: ornek
**Source.** MISO's own example, BPM-002-r27 Section 5.2.5.2. The numbers are made up, but they are published. We solved the same LP with HiGHS, and every published number matched.

**Inputs.** Load 1,475 MW. Scarcity value $1,100.

| Unit | Capacity | Energy | Regulation | Spin | Supplemental |
|---|---:|---:|---:|---:|---:|
| G1 | 800 MW | $20 | $4 | $3 | $3 |
| G2 | 800 MW | $25 | $10 | $9 | No offer |

The requirements are nested: regulation 50 MW, regulation + spin 100 MW, total 150 MW.

**Step 1, the shortage.** Capacity is 1,600 MW and load 1,475 MW, leaving 125 MW. The requirement is 150 MW. The shortage is 25 MW.

**Step 2, the solution.** G1 provides 675 MW of energy, 50 MW of regulation, 50 MW of spin and 25 MW of supplemental, 800 MW in total. G2 produces 800 MW of energy.

**Step 3, shadow prices.** $OR=1{,}100$, $RS=0$, $RR=1$.

**Step 4, reserve prices.** Regulation $1,100+0+1=$ **\$1,101**. Spin and supplemental **\$1,100**.

**Step 5, LMP.** The marginal MW comes from G1's \$3 supplemental reserve: $20+1{,}100-3=$ **\$1,117**.

**Check.** We raised load by 1 MW and solved the LP again. The objective rose from 61,425.00 by exactly 1,117.00.
:::

### MISO: the shape of the curve

::: ornek
**Illustrative.** Requirement 2,400 MW. The MSSC is 88 percent of it, 2,112 MW, the ratio BPM-002 uses in its own picture of the curve (Exhibit 5-2). The LOLP is made up: the tail of a normal distribution with mean 0 and $\sigma=900$ MW, which has roughly the shape of MISO's chart. In the LMP column the energy offer is \$60 and the reserve offer \$3.

| $R$, MW | LOLP | 35,000 × LOLP | ORDC, \$/MW | Sets the price | LMP, \$/MWh |
|---:|---:|---:|---:|---|---:|
| 2,300 | 0.0053 | 186 | 600 | \$600 step | 657 |
| 2,112 | 0.0095 | 331 | 600 | \$600 step, last MW | 657 |
| 2,000 | 0.0131 | 460 | 1,100 | Floor | 1,157 |
| 1,500 | 0.0478 | 1,673 | 1,673 | LOLP | 1,730 |
| 1,100 | 0.1108 | 3,878 | 3,878 | LOLP | 3,935 |
| 700 | 0.2184 | 7,642 | 6,000 | Cap | 6,057 |
| 400 | 0.3284 | 11,493 | 6,000 | Cap | 6,057 |

**Crossovers.** The price jumps from \$600 to \$1,100 as soon as reserve falls below the MSSC. The \$1,100 floor holds down to $R=1{,}674.2$ MW, where 35,000 × LOLP reaches \$1,100 at an LOLP of 0.0314. From there LOLP sets the price. It reaches the \$6,000 cap at $R=853.7$ MW, where LOLP is 0.1714.

**Cascade.** In the $R=1{,}500$ row, let $OR=1{,}673$. Take $RS=98$ and $RR=100$ for illustration. Regulation is **\$1,871**, spin **\$1,771** and supplemental **\$1,673**.
:::

### NYISO: steps and cascade

::: ornek
**Illustrative.** Only the two targets are real: 2,620 MW and 1,310 MW. The other inputs are made up.

**Step 1, 30-minute.** $T=2{,}620$, $U=150$, 2,100 cleared. Shortage $d=520$. Step $325+U=475\le 520<530=380+U$, so $SP_1=175$.

**Step 2, 10-minute.** Target 1,310, $U_{10}=100$, 1,250 cleared. Shortage $d=60<100$, so $SP_2=40$.

**Step 3, the rest.** Spin is met, $SP_3=0$. East 30-minute is within $U$, $SP_4=20$. $SP_5=SP_6=0$.

**Step 4, prices.**

| Location and product | Sum | \$/MW |
|---|---|---:|
| West 30 | $SP_1$ | 175 |
| West 10 | $SP_1+SP_2$ | 215 |
| West Spin | $SP_1+SP_2+SP_3$ | 215 |
| East 30 | $SP_1+SP_4$ | 195 |
| East Spin | $SP_1+\dots+SP_6$ | 235 |

**Step 5, LBMP.** A \$70 marginal energy bid from a western spinner with a zero availability bid: $70+215=$ **\$285/MWh**.

**Regulation.** 50 MW short, in the $25\le d<80$ step: **\$525/MW**.

**The threshold effect.** Had 1,190 MW of 10-minute reserve cleared, $d=120\ge 100$. Then $SP_2=750$, West 10 is **\$925** and the LBMP **\$995**. Another 60 MW of shortage raises the price by \$710.

**An upper-bound idea.** With $SP_1=750$, $SP_2=750$ and $SP_3=775$, West Spin would be \$2,275. That is a sum derived from the tariff, not an observed price. We found no cap on this sum in Rate Schedule 4. The monitor reports \$750 to \$3,000 in deep shortages.
:::

### SPP: factors

::: ornek
**Illustrative.** Requirement above BAACRM 900 MW, $B=64$ dollars.

**Contingency Reserve.** The top is $1{,}000+100=1{,}100$ dollars.

| Shortage, MW | Factor | Price, \$/MW |
|---:|---:|---:|
| 300 | 0.25 | 275 |
| 600 | 0.5 | 550 |
| 1,000 | 1 | 1,100 |

**Reg-Up.**

| Shortage | Factor | Price, \$/MW |
|---:|---:|---:|
| 20% | 1 | 64 |
| 40% | 2 | 128 |
| 60% | 3 | 192 |
| 75% | 4 | 256 |
| 85% | 5 | 320 |
| 95% | Maximum | 600 |

Under capacity scarcity, with a 40% shortage and $MC=200$, the price is max(200, 128) = \$200.

**Ramp.** One unit: cold start \$9,000, $MRT=1$ h, no-load \$800/h, energy at minimum \$2,000/h, maximum capacity 100 MW: $(9{,}000+1\times 800+2{,}000)/100=118$ dollars. Levels, to the nearest dollar: \$20, \$39, \$59, \$79, \$98, \$118.

**Uncertainty.** Multiples of $B$, to the nearest dollar: \$3, \$22, \$35, \$45, \$61. The first is raised to the \$10 minimum.

**Cascade.** Say CR is 300 MW short and Reg-Up 40% short: $SP_{OR}=275$, $SP_{RegUp}=128$, $SP_{RegUp+Spin}=0$. Reg-Up is **\$403**, Spin **\$275** and Supplemental **\$275**. With a \$40 energy offer and a \$5 reserve offer, the LMP is $40+275-5=$ **\$310**.
:::

### CAISO: the general rule

::: ornek
Harvey's own numbers, not CAISO values. A 10-minute reserve penalty of \$500 and a lowest-cost energy offer of \$125: $125+500=$ **\$625**.
:::

## Where to find it in the data

::: veri
**MISO.** ASM MCP files under Market Reports. No login needed.

- `YYYYMMDD_asm_exante_damcp.csv`, `_asm_expost_damcp.csv`, `_asm_rtmcp_prelim.csv`, `_asm_rtmcp_final.csv`
- Columns: node or zone, `MCP Type`, `HE 1` to `HE 24`, in EST.
- `MCP Type`: `GENREGMCP`, `DEMREGMCP`, `GENSPINMCP`, `DEMSPINMCP`, `GENSUPPMCP`, `DEMSUPPMCP`, `SERREGMCP`, plus `REGMILEAGEMCP` in real time.
- Ramp and STR prices are not in these two files.
- The real-time file appears first as `prelim`. Once `final` is posted, the `prelim` address returns 404. Both say "Not settlement quality data".

Operating day 2026-10-30, MISO-wide, actual values (\$/MW):

| Type | Day-ahead avg, min, max | Real-time final avg, min, max |
|---|---:|---:|
| `GENREGMCP` | 20.08, 17.16, 28.03 | 17.07, 12.57, 24.86 |
| `GENSPINMCP` | 2.82, 0.50, 7.00 | 1.16, 0.18, 3.85 |
| `GENSUPPMCP` | 0.26, 0.18, 1.35 | 0.16, 0.15, 0.17 |
| `REGMILEAGEMCP` | Not in file | 1.00, 0.66, 1.65 |

On this day the spin price is in single digits. That tells you how far away the \$600 step is.

**NYISO.** MIS files `damasp` and `rtasp`; the gridstatus client calls them `DAM_ASP` and `RT_ASP`. These names come from a secondary source, and the column names were not verified.

**SPP.** Marketplace Portal folders `rtbm-mcp`, `da-mcp` and `operating-reserves`. The curves sit in the FTP tree under `Markets/Scarcity_Demand_Curve/`. Prices are by Reserve Zone. SPP's sample file confirms the formula: with a 343 MW Reg-Up requirement, the breakpoints are at 102.9, 171.5, 240.1, 274.4 and 308.7 MW, and the prices are \$174, \$348, \$522, \$600 and \$600. That fits $B=174$ and the \$600 cap. On the contingency side, the SPP area shows \$275, \$550 and \$1,100 at 101, 201 and 1,555 MW. The western area has its own base price of \$196, and its uncertainty prices of \$10, \$69, \$108, \$137 and \$186 match the five factors. The samples are dated 2026-01-30, two months before the western area went live, so read them as format, not as market history.

**CAISO.** OASIS queries `PRC_AS`, `AS_REQ` and `AS_RESULTS`. These too come from a secondary source.

**Access log, 2026-12-28.** These results were read from a single machine outside the US. A reader in the US may get different results.

| Request | Result |
|---|---|
| MISO `20261030_asm_expost_damcp.csv` | 200, 698,196 bytes, real prices |
| MISO `20261030_asm_rtmcp_prelim.csv` | 404, replaced by the final file |
| MISO `20261030_asm_rtmcp_final.csv` | 200, 817,594 bytes, real prices |
| MISO `20261226_asm_rtmcp_prelim.csv` | 200, 820,243 bytes, real prices |
| MISO Data Broker `getexantelmp` | 200, `{"error": "no data"}` and a pointer to the new API page |
| SPP `portal.spp.org`, NYISO `mis.nyiso.com`, CAISO `oasis.caiso.com` | No connection |
:::

::: dikkat
A reserve price is \$/MW per hour, though US documents often write it as \$/MWh. Even so, the full curve value is not added to the LMP. The marginal unit's reserve offer is subtracted: $\lambda=c+\mu-o$. That is why MISO's \$1,117 is 20 + 1,100 − 3, not 20 + 1,100.
:::
