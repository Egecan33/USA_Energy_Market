---
id: ceza-faktorleri
track: rezerv
title: "PJM and ISO-NE: penalty factors and scarcity LMP"
minutes: 25
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: [rezerv-kitlik]
source_metadata_lang: tr
sources:
  - title: "PJM Manual 11: Energy and Ancillary Services Market Operations, Rev. 138, yürürlük 2026-12-01"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf"
    section: "2.3.3.2, 2.8, 2.9, 2.9.1, 4.3, 4.3.3, 4.4.1, 4.4.5"
  - title: "PJM Manual 28: Operating Agreement Accounting, Rev. 105, yürürlük 2026-12-01"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf"
    section: "6.2.1, 6.2.2, 6.2.3, 6.3.1, 6.3.3"
  - title: "PJM Operating Agreement, Schedule 1 (3.2.3A yürürlük 2026-12-01, ER26-3759-000)"
    url: "https://www.pjm.com/pjmfiles/directory/merged-tariffs/oa.pdf"
    section: "2.5.1(a), 3.2.3A(d), 3.2.3A.001(c), 3.2.3A.01(d)"
  - title: "PJM, Formation of Locational Marginal Pricing and its System Energy Component During Reserve Shortage Events (2023-03-07)"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/energy/real-time/reserve-shortage-pricing-paper.pdf"
    section: "s. 4-6, ceza faktörlerinin toplamı ve 3,700 dolarlık tavan"
  - title: "Monitoring Analytics, PJM State of the Market Q3 2026, Section 3"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec3.pdf"
    section: "Shortage, s. 252-256, Table 3-84, SMP tavanı"
  - title: "Monitoring Analytics, PJM State of the Market Q3 2026, Section 10"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec10.pdf"
    section: "Synchronized Reserve, gereksinim %130 ve %120"
  - title: "ISO-NE Market Rule 1, Sections 1 to 12 (sayfa tarihi 2026-11-01, ER26-105-000)"
    url: "https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf"
    section: "III.1.8.2, III.1.8.4, III.1.9.1.2, III.2.4, III.2.6.2, III.2.7A, III.3.2.1(q)"
  - title: "ISO-NE Market Rule 1, Sections 13 and 14 (sayfa tarihi 2026-10-01, ER26-3379-000)"
    url: "https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_sec_13_14.pdf"
    section: "III.13.7.2 ile III.13.7.4"
  - title: "ISO-NE Market Rule 1, Appendix A"
    url: "https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_append_a.pdf"
    section: "III.A.8.1.1, III.A.8.1.2, III.A.8.2.1"
  - title: "FERC, 196 FERC ¶ 61,172, Docket ER26-3047-000 (2026-08-31), performans oranı"
    url: "https://www.iso-ne.com/static-assets/documents/100038/er26-3047-000.pdf"
    section: "Yürürlük 2026-09-01"
  - title: "FERC, 196 FERC ¶ 61,198, Docket ER26-3176-000 (2026-09-14), DASI reformu"
    url: "https://www.iso-ne.com/static-assets/documents/100039/er26-3176-000.pdf"
    section: "Yürürlük 2026-10-22"
  - title: "ISO-NE IMM, An Overview of New England's Wholesale Electricity Markets (2025-05-23)"
    url: "https://www.iso-ne.com/static-assets/documents/100023/imm-markets-primer.pdf"
    section: "6.4.1, 6.4.2, 9, s. 54-55, 70-71"
  - title: "ISO-NE IMM, Assessment of the Day-Ahead Ancillary Services Market"
    url: "https://www.iso-ne.com/static-assets/documents/100036/imm_assessment_of_da_ancillary_services_market.pdf"
    section: "İlk yıl maliyeti ve artışın kaynakları"
  - title: "EMM Comments on DAAS Reforms (2026-08-06)"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/08/EMM-Comments-on-DAAS-Reforms_8-06-2026.pdf"
    section: "s. 1-6, DASI başlangıcı, reform başvurusu, teklif azaltımı"
  - title: "ISO-NE daasstrikeprices dosyası, teslim 2026-11-02"
    url: "https://www.iso-ne.com/transform/csv/daasstrikeprices?start=20261102&end=20261102"
    section: "Strike ve Floor kolonları, 2026-11-01'de okundu"
  - title: "ISO-NE daasreservedata dosyası, teslim 2026-11-02"
    url: "https://www.iso-ne.com/transform/csv/daasreservedata?start=20261102&end=20261102"
    section: "Takas fiyatları, atanan MW, FER Demand Quantity, 2026-11-01'de okundu"
  - title: "ISO-NE 2025 EMM Report"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf"
    section: "PDF s. 9, 12"
  - title: "18 CFR 35.28(g)(1)(iv)(A), kıtlık fiyatı tetikleyicisi"
    url: "https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-18?part=35&section=35.28"
    section: "(g)(1)(iv)(A)"
  - title: "FERC Order 831, 81 FR 87770"
    url: "https://www.govinfo.gov/content/pkg/FR-2016-12-05/pdf/2016-28320.pdf"
    section: "1,000 ve 2,000 dolarlık teklif tavanları"
  - title: "NYISO Market Services Tariff, Rate Schedule 4 (2026-09-16, ER25-2382-002)"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "15.4.7, Attachment F"
  - title: "NYISO Markets Monitor, 2025 State of the Market (2026-05)"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf"
    section: "PDF s. 23, kıtlık fiyatı karşılaştırması"
  - title: "Hogan (2013), Electricity Scarcity Pricing Through Operating Reserves"
    url: "https://doi.org/10.5547/2160-5890.2.2.4"
    section: "Özet"
  - title: "MISO BPM-002-r27, Energy and Operating Reserve Markets (yürürlük 2026-09-30)"
    url: "https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip"
    section: "5.2.1, PDF s. 208-209 (Pricing ve System VOLL); revizyon geçmişi, PDF s. 3 (r26, 2025-09-30: VOLL güncellemesi)"
  - title: "Potomac Economics, 2025 State of the Market Report for ERCOT"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf"
    section: "RTC, sanal AS, Table A3"
  - title: "SPP Integrated Marketplace Protocols, Version 121 (2026-11-03)"
    url: "https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip"
    section: "Sürüm geçmişi"
  - title: "FERC, ER26-105-000 (2025-12-15), Distributed Energy Resource Aggregation değişiklikleri"
    url: "https://www.iso-ne.com/static-assets/documents/100030/er26-105-000.pdf"
    section: "Yürürlük 2026-11-01"
quiz:
  - q: "In PJM all three requirements are short on the first step: $\\pi_{SR}=\\pi_{PR}=\\pi_{30}=850$. The marginal energy offer is 60 dollars. What is the energy LMP in dollars once the caps apply? There is no congestion and no loss."
    choices: ["910", "1,760", "2,610", "3,700"]
    answer: 2
    why: "LMP carries the full sum of the penalty factors: 60 + 850 + 850 + 850 = 2,610. The $1,700 cap applies to the reserve price paid (SRMCP), not to LMP, so 1,760 is wrong. The energy component has its own ceiling of $3,700, and 2,610 is below it. 910 counts only one of the three requirements."
  - q: "In PJM the LSC is 1,500 MW and the multiplier is 1.20. The largest gas contingency is below 3,000 MW. What is the 30-minute reliability requirement in MW?"
    choices: ["1,800", "2,700", "3,000", "3,190"]
    answer: 2
    why: "SR = 1.2 × 1,500 = 1,800. PR = 1.5 × 1,800 = 2,700. M30 = max(2,700, 3,000) = 3,000. The floor binds. 3,190 is where the second step ends, not the requirement. With a 1.30 multiplier PR would be 2,925, and M30 would still be 3,000."
  - q: "In ISO-NE, which of these starts a Capacity Scarcity Condition on its own?"
    choices: ["A $50 RCPF on Ten-Minute Spinning", "A $250 RCPF on Total Reserve, including Replacement", "A $250 RCPF on Zonal Reserve", "A Ten-Minute RCPF that comes only from a ramp limit that does not bind the energy dispatch"]
    answer: 2
    why: "Three requirements trigger it: Minimum Total, Ten-Minute and Zonal. There are two separate $250 factors, and only the zonal one triggers. A ramp limit that does not bind the energy dispatch is excluded under III.13.7.2.1."
  - q: "ISO-NE, a five-minute scarcity interval in 2026-10. BR is 0.80. A resource has a CSO of 100 MW, and its output and reserves are both 0. What is its Capacity Performance Payment in dollars?"
    choices: ["−29,166.67", "−23,333.33", "−62,246.67", "−280,000.00"]
    answer: 1
    why: "The score is (0 − 0.80 × 100) × 5/60 = −6.667 MWh. The rate has been $3,500 since 2026-09-01, so the result is −23,333.33. −62,246.67 uses the old $9,337 rate. −280,000 counts the interval as a full hour. −29,166.67 forgets BR."
  - q: "ISO-NE DASI, delivery 2026-11-02: the strike is $272.93 and the GMM strike without the floor is $76.06. A unit sold a 100 MWh TMSR obligation at $10.09 and did not run. The hourly RT Hub price came in at $120. What is the net amount in dollars?"
    choices: ["+1,009", "−3,385", "−11,698", "0"]
    answer: 0
    why: "The close-out is max(120 − 272.93, 0) = 0, so only the credit is left: 100 × 10.09 = 1,009. −3,385 is the calculation without the floor: 1,009 − 100 × (120 − 76.06). In this range the floor turned the product from a near-the-money option into a tail option. −11,698 is the result if the Hub had been $400."
---

A penalty factor is the price the dispatch model puts on 1 MW of reserve it cannot find. In PJM and ISO-NE the reserve requirement is not a hard limit. The model may fall below it, but it books this cost for every missing MW. The cost reaches LMP (the nodal price) through the shadow price. That is why, when the system gets tight, LMP can reach \$2,585 while the marginal unit offers \$35. Scarcity pricing drives the revenue of fast units, and load pays the same price through the energy price. This lesson works PJM's two-step curve and ISO-NE's fixed RCPF values through to the numbers. It then calculates the two money flows ISO-NE ties to those prices: the Capacity Performance Payment and DASI.

## How it works

**A soft constraint.** The dispatch model, SCED (Security-Constrained Economic Dispatch), solves energy and reserves together. Missing reserve is a free variable in the model, and it carries a cost per MW. That cost is the **penalty factor**. The name misleads: nobody is fined. PJM Manual 11 Section 4.3.3 gives it two jobs. When there is not enough reserve, reserve is valued at this price. The same value is also the cap above which reserves are not bought through clearing.

**Why the price passes into LMP.** Suppose the system is short of reserve. When load rises by 1 MW, the unit that produces that MW converts capacity it was holding as reserve into energy. Reserve falls 1 MW further short, and the model books the penalty once more. So the marginal cost of 1 MW of energy is the marginal unit's offer plus the penalty on the reserve lost. LMP jumps even when a cheap unit is marginal.

**Stacking.** Reserves are nested. One MW of synchronized (spinning) reserve also counts toward the longer-duration requirements. When that MW disappears, all three requirements fall short at once and the penalties add up. That is why a small shortage is expensive.

**PJM.** There are three requirements: synchronized, primary (10-minute) and 30-minute. Each has a two-step ORDC (Operating Reserve Demand Curve). An ORDC is a curve that raises the value of reserve as reserve gets scarcer. Hogan's 2013 paper argues for building that value from first principles. PJM's steps, by contrast, do not change with system risk. The independent market monitor (IMM) calls these values "administrative" and opposes raising them. PJM proposes higher ORDC prices in the Reserve Certainty Senior Task Force (IMM Q3 2026, Section 3). That is not yet a rule: the tariff text in force since 2026-12-01 still has 850 and 300.

**ISO-NE.** Instead of a curve, ISO-NE uses constants: the RCPF (Reserve Constraint Penalty Factor). The products are TMSR (10-minute spinning), TMNSR (10-minute non-spinning) and TMOR (30-minute operating reserve). Without scarcity, the reserve price is zero or the highest opportunity cost among the re-dispatched resources (LMP minus offer). Capability cascades down and price cascades up: from TMOR to TMNSR, and from there to TMSR. Day-ahead RCPF values are the same as the real-time ones (III.2.6.2(c)).

ISO-NE adds two more pieces. When the reserve price is set by certain RCPFs, a **Capacity Scarcity Condition** begins and **Capacity Performance Payments** flow between capacity resources. The payment can be negative: resources that perform well receive, and those that do not, pay. On the day-ahead side there is **DASI** (Day-Ahead Ancillary Services). Launched on 2025-03-01, it is a call option sold on the RT Hub price.

**Who pays.** Load pays the scarcity price through the energy price. Generators and reserve providers receive it. In PJM the total of synchronized reserve credits, by RTO zone or sub-zone, is billed to LSEs (load-serving entities) by load ratio share. In ISO-NE the DASI credit is billed to load by Real-Time Load Obligation share, and close-out amounts flow back to load the same way.

**The trigger is pricing, not dispatch.** The FERC rule, 18 CFR 35.28(g)(1)(iv)(A), requires shortage pricing in any interval where a shortage is "indicated during the pricing of resources for that interval". In PJM a shortage counts only inside the pricing run (LPC, Locational Pricing Calculator). From January through September 2026, at least one RT SCED solution was short in 3,342 five-minute intervals. Shortage pricing occurred in only 345 of them, on 36 days, or 10.3%. Of those, 40 were in cold weather, including Winter Storm Fern, and 153 in the heat of June 29 to July 15.

## Calculation

### PJM: requirements, curve and prices

::: formul
$$\mathrm{SR}^{rel}=k_t\cdot LSC,\qquad \mathrm{PR}^{rel}=1.5\cdot \mathrm{SR}^{rel},\qquad \mathrm{M30}^{rel}=\max(\mathrm{PR}^{rel},\ 3000,\ \text{largest gas contingency})$$

$$D_s(q)=\begin{cases}850 & q\le s^{rel}\\ 300 & s^{rel}<q\le s^{rel}+190+a\\ 0 & \text{otherwise}\end{cases}\qquad s\in\{\mathrm{SR},\mathrm{PR},\mathrm{M30}\}$$

$$\mathrm{SecRMCP}=\pi_{30},\quad \mathrm{NSRMCP}=\min(\pi_{30}+\pi_{PR},\ 1275),\quad \mathrm{SRMCP}=\min(\pi_{30}+\pi_{PR}+\pi_{SR},\ 1700)$$

$$\mathrm{LMP}^{energy}=\min(c+\pi_{30}+\pi_{PR}+\pi_{SR},\ 3700),\qquad 3700=2000+2\times 850,\ \text{excluding congestion and losses}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $LSC$ | Largest Single Contingency. Dynamic in real time. The IMM calls the same thing MSSC | MW | M11 §4.3 |
| $k_t$ | LSC multiplier. 1.30 from 2023-05-19 to 2026-01-08, 1.20 from 2026-01-09. Only the IMM states it. M11 says only that PJM may schedule additional reserves on a temporary basis | none | IMM Q3 2026, Sec. 10 |
| $\mathrm{SR}^{rel}$ | Synchronized Reserve reliability requirement | MW | M11 §4.3 |
| $\mathrm{PR}^{rel}$ | Primary Reserve reliability requirement. With $k=1.2$ it is 180% of LSC | MW | M11 §4.3 |
| $\mathrm{M30}^{rel}$ | 30-minute requirement, with a 3,000 MW floor | MW | M11 §4.3 |
| $q$ | Reserve quantity supplied on the curve | MW | M11 §4.3.3 |
| $a$ | Additional reserves for heavy load | MW | M11 §4.3.3 |
| 190 | Length of the second step | MW | M11 §4.3.3 |
| $\pi_{SR},\pi_{PR},\pi_{30}$ | Shadow price of each requirement in the pricing run (the value of relaxing the constraint by 1 MW) | \$/MWh | M11 §4.4.1 |
| $c$ | Offer of the marginal unit, when that unit gives up reserve to produce the next MW | \$/MWh | PJM paper, p. 4-6 |
| SRMCP, NSRMCP, SecRMCP | Synchronized, non-synchronized and secondary (30-minute) reserve clearing prices, every five minutes | \$/MWh | M11 §4.4.5 |
| 1700, 1275 | Sync cap ($2\times 850$) and non-sync cap ($1.5\times 850$). The secondary cap is 850 | \$/MWh | M11 §4.4.5, OA Sch. 1 §3.2.3A(d), .001(c), .01(d) |
| 2000 | Energy offer cap, reached with verified cost | \$/MWh | M11 §2.9 |
| 3700 | Ceiling on the energy component of LMP. Congestion and losses come on top | \$/MWh | M11 §2.9, §2.9.1 |

M11 §4.4.1 gives the additive form. §2.8 repeats it for voltage reduction events: the sync price is the sum of the three penalty factors, capped at 2 × the penalty factor. The lesson covers the RTO zone only. The Mid-Atlantic Dominion subzone has its own requirements, and its shadow prices add to these.

::: dikkat
The reserve caps do not cap LMP. They limit what reserve is paid. The energy component of LMP takes the full sum of the shadow prices, and only its own \$3,700 ceiling stops it. PJM's 2023 paper shows it with numbers: five penalty factor terms add up to \$2,600 in the energy component, above the \$1,700 reserve cap, and the result is cut only at \$3,700. The IMM notes that this ceiling is applied to the result of the pricing run, outside the optimization (Q3 2026, Section 3): 18 five-minute intervals were cut by it from January through September 2026.
:::

### PJM: paying for sync reserve

An assigned resource is paid the clearing price where it sits. Settlement has two legs: hourly day-ahead and five-minute balancing.

::: formul
$$C^{DA}_h=Q^{DA}\,\mathrm{SRMCP}^{DA},\qquad C^{Bal}_i=\frac{(Q^{cap}_i-Q^{DA})\,\mathrm{SRMCP}^{RT}_i}{12}$$

$$Q^{cap}_i=\min\Big(Q^{RT}_i,\ \max\big(\min(EcoMax,\ SRMax)-MW^{RT}_i,\ 0\big)\Big)\quad\text{if no event}$$

$$\text{Charge}_{p,h}=\Big(\sum C^{DA}+\sum C^{Bal}-\text{Shortfall}\Big)\times\frac{LRS_p\,Q^{tot}-Q^{buy}_p+Q^{sell}_p}{Q^{tot}}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $Q^{DA},Q^{RT}$ | Day-ahead and real-time assigned reserve | MW | M28 §6.2.1, §6.2.2 |
| $Q^{cap}$ | Assignment limited by headroom. A unit is not paid for reserve it has no room to hold | MW | M28 §6.2.2 |
| $EcoMax,\ SRMax$ | Economic maximum and synchronized reserve maximum | MW | M28 §6.2.2 |
| $MW^{RT}$ | The unit's real-time output | MW | M28 §6.2.2 |
| 12 | Number of five-minute intervals in an hour | none | M28 §6.2.2 |
| $LRS_p$ | The participant's load ratio share | ratio | M28 §6.3.1 |
| $Q^{tot}$ | Total real-time assigned. Day-ahead if that is zero | MW | M28 §6.3.1 |
| $Q^{buy},Q^{sell}$ | The participant's bilateral purchases and sales | MW | M28 §6.3.1 |
| Shortfall | Charge on a resource that delivered less than its assignment in a synchronized reserve event: RT SRMCP times the MW short, applied to every interval it was assigned that day | \$ | M28 §6.2.2 |

The lost opportunity cost credit (M28 §6.2.3) and the Retroactive Penalty Charge (§6.3.3) are not covered here.

### ISO-NE: RCPFs and price stacking

| Requirement | RCPF, \$/MWh |
|---|---:|
| Ten-Minute Reserve (TMSR + TMNSR, system) | 1,500 |
| Minimum Total Reserve (TMSR + TMNSR + TMOR, excluding Replacement) | 1,000 |
| Zonal Reserve | 250 |
| Total Reserve (including Replacement) | 250 |
| Ten-Minute Spinning (TMSR) | 50 |

::: formul
$$P_{TMOR}=\pi_{MinTot},\qquad P_{TMNSR}=\pi_{10}+P_{TMOR},\qquad P_{TMSR}=\pi_{Spin}+P_{TMNSR}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $\pi_{MinTot},\pi_{10},\pi_{Spin}$ | Shadow price of the Minimum Total, Ten-Minute and Spinning requirements. Equal to the RCPF when the constraint is short | \$/MWh | III.2.7A(c) |
| $P_{TMOR},P_{TMNSR},P_{TMSR}$ | Real-time reserve clearing prices of the products, by zone, integrated hourly | \$/MWh | III.2.7A |

Source: Market Rule 1 III.2.7A, pages dated 2026-11-01. Without scarcity, the price is the highest unit-specific Real-Time Reserve Opportunity Cost: the RT LMP at the Location minus the offer price associated with the re-dispatch (III.2.7A(b)). Minimum Total and Total are alternatives, not additive: the internal monitor's market overview (2025-05-23, Section 6.4) puts the highest system reserve price at \$2,550. A ramp-limited shortage that does not bind the dispatch sets a reserve price but does not feed LMP. That a zonal shortage adds another \$250 on top follows from the cascading rule, but no source states the \$2,800 total, so treat it as our reading.

### ISO-NE: Capacity Performance Payment

::: formul
$$BR_t=\min\left(1,\ \frac{Load_t+ReserveReq_t}{\sum CSO}\right)$$

$$Score_{r,t}=\left(ACP_{r,t}-BR_t\cdot\max(CSO_r,0)\right)\cdot\frac{5}{60},\qquad Pay_{r,t}=Score_{r,t}\cdot Rate$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $BR_t$ | Capacity Balancing Ratio, which cannot exceed 1.0. It has variants for zonal conditions | none | III.13.7.2.3 |
| $Load_t$ | Not system load. The sum of Actual Capacity Provided, excluding reserve designations, minus net System-Backed Exports (since 2026-10-01) | MW | III.13.7.2.3 |
| $ReserveReq_t$ | Reserve requirement, which depends on the requirement violated | MW | III.13.7.2.3 |
| $CSO_r$ | Capacity Supply Obligation | MW | III.13.7.2 |
| $ACP_{r,t}$ | Actual Capacity Provided: output plus Reserve Quantity for Settlement, never below zero | MW | III.13.7.2 |
| $5/60$ | A five-minute interval in hours. The rule does not print it. This reading is used because the rate is in \$/MWh | hours | reading of III.13.7.2 |
| $Rate$ | Capacity Performance Payment Rate | \$/MWh | III.13.7.2.5 |

| Period | Rate, \$/MWh |
|---|---:|
| 2018-06-01 to 2021-05-31 | 2,000 |
| 2021-06-01 to 2024-05-31 | 3,500 |
| 2024-06-01 to 2025-05-31 | 5,455 |
| 2025-06-01 to 2026-08-31 | 9,337 |
| From 2026-09-01 | **3,500** |

**When it starts (III.13.7.2.1).** When the reserve price is set by the RCPF of one of these requirements: Minimum Total, Ten-Minute, Zonal. The \$50 Spinning value and the \$250 Total value do not start it. The \$250 Zonal value does. If the RCPF arises only from a ramp limit that does not bind the energy dispatch, there is no condition. If a zone has two conditions, the higher ratio applies.

The monthly limit, the stop-loss and how under- and over-performance are shared are in the lesson "Scarcity performance: PAI and Pay-for-Performance".

::: dikkat
Watch for stale figures. On 2026-11-01, ISO-NE's FCM parameters page still showed 9,337 for 2026-27, and the 2025 EMM report cites the same rate. The rate in force is \$3,500: FERC accepted the cut on 2026-08-31 (196 FERC ¶ 61,172, ER26-3047-000), effective 2026-09-01, and III.13.7.2.5 carries it. Any model built on \$9,337 is overstated by a factor of 2.67.
:::

### ISO-NE: DASI

::: formul
$$K_h=\max\Big(\max(\hat P^{hub}_h+10,\ 0),\ F_d\Big)$$

$$\text{Credit}=Q\cdot P^{DA},\qquad \text{Close-out}=Q\cdot\max(P^{hub,RT}_h-K_h,\ 0)$$

$$FER=\text{load forecast}-\max(\text{RT wind and solar forecast}-\text{wind and solar expected to clear DA},\ 0)$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $K_h$ | Strike price | \$/MWh | III.1.8.2 |
| $\hat P^{hub}_h$ | The ISO's forecast of the hourly RT Hub price. A Gaussian Mixture Model (GMM) runs at 05:30 and 10:30 | \$/MWh | III.1.8.2, EMM |
| $F_d$ | Daily floor: the marginal cost of an efficient, distillate-fired combustion turbine, including emissions | \$/MWh | III.1.8.2 |
| $Q$ | TMSR, TMNSR, TMOR or EIR (Energy Imbalance Reserve) obligation | MWh | III.3.2.1(q) |
| $P^{DA}$ | The product's day-ahead clearing price. EIR earns the FER price | \$/MWh | III.3.2.1(q) |
| $P^{hub,RT}_h$ | Hourly RT Hub price | \$/MWh | III.3.2.1(q) |
| $FER$ | Forecast Energy Requirement | MW | III.1.8.4 |

For offer mitigation, the conduct threshold has the form $\max(2\times\text{expected close-out},\ 2)+1.5\times\text{avoidable input cost}$, in \$/MWh (Appendix A, III.A.8.1.1). The impact threshold has a \$3 floor since 2026-10-22 (III.A.8.1.2).

The cost debate: ISO-NE's internal monitor estimated first-year DA ancillary services at \$974 million, 9% more than under the old market. About 75% of the increase came from underlying conditions and 25% from participation and offers. The external monitor (EMM) says the consumer impact is overstated, because this revenue is netted from net CONE and lowers capacity prices. The external monitor also supports the reform.

::: dikkat
The floor has applied since 2026-10-22. FERC accepted it on 2026-09-14 (196 FERC ¶ 61,198, ER26-3176-000), together with the current FER definition and the \$3 impact floor. In the strike file the floor column first appears for delivery on 2026-10-22, at zero, and first binds on 2026-10-23. Strikes before and after that date are not comparable. The 2026-11-01 date on the rule pages belongs to a later filing on distributed energy resource aggregations (ER26-105-000).
:::

### How the markets differ

| 2026-12-28 | PJM | ISO-NE | NYISO |
|---|---|---|---|
| Shape | 2 steps per service | 5 fixed RCPFs | Steps by location |
| Top value for a single requirement | \$850 | \$1,500 (ten-minute) | \$750 and \$775 (spin) |
| Highest reserve price | Sync cap \$1,700 | TMSR stack \$2,550, \$2,800 with zonal (reading) | Cascaded. Details in the lesson "MISO, NYISO and SPP reserve demand curves" |
| Value placed on spinning reserve | \$850 | \$50 | \$775 |
| Energy offer cap | \$1,000, \$2,000 if verified | \$1,000, \$2,000 if verified | \$1,000, \$2,000 if verified |

Our own conclusion: the difference lies less in the curve's shape than in the level at which you stop buying reserve. At \$50, ISO-NE tolerates a spinning shortfall cheaply. At \$775, NYISO does not. That gap moves a fast unit's revenue more than the curve's shape does.

The offer cap comes from FERC Order 831: the higher of \$1,000 and verified cost. Verified cost is capped at \$2,000 when calculating prices.

### What changed in 2025 and 2026

| Date | Market | Change |
|---|---|---|
| 2025-03-01 | ISO-NE | DASI launched |
| 2025-06-01 | ISO-NE | Performance rate became \$9,337 |
| 2025-09-30 | MISO | BPM-002-r26: Pricing VOLL \$10,000, System VOLL \$35,000, new ORDC |
| 2025-10-01 | PJM | Regulation Phase 1: single signal, half-hourly clearing, M11 Rev. 136 |
| 2025-12-05 | ERCOT | RTC+B went live, ORDC adder ended |
| 2025-12-06 | ERCOT | Virtual ancillary service offers in the DAM |
| 2026-01-09 | PJM | Sync requirement cut from 130% to 120% of MSSC |
| 2026-01-21 to 27 | ERCOT | Winter Storm Fern, about 45% of the NSRS shortage volume of December 2025 to February 2026 |
| 2026-07-28 | PJM | M11 Rev. 137 |
| 2026-09-01 | ISO-NE | Performance rate back to \$3,500, ER26-3047-000 |
| 2026-09-16 | NYISO | Rate Schedule 3 and 4 pages carry this date, ER25-2382-002 |
| 2026-10-16 | SPP | Protocols version 120 |
| 2026-10-22 | ISO-NE | DASI reform in force: strike floor, new FER definition, ER26-3176-000. The floor first bound for delivery on 2026-10-23, at \$270.17 |
| 2026-11-01 | ISO-NE | Market Rule 1 pages carry this date: distributed energy resource aggregations, ER26-105-000 |
| 2026-11-03 | SPP | Protocols version 121 (RR772): how cleared reserves count against a storage resource's state of charge limits |
| 2026-12-01 | PJM | Regulation Phase 2 in effect: separate RegUp and RegDn products (M11 Rev. 138) |

## Example

The PJM and ISO-NE performance examples are **illustrative**, not market data. Only the 1,210 MW LSC is M11's example. In the DASI example the strike, floor, clearing price and designated MW are real; the RT Hub is illustrative. The linear programs were solved with HiGHS, and the LMPs were checked by finite difference.

### PJM: scarcity LMP as load rises

::: ornek
**Inputs.** LSC 1,210 MW, $k=1.2$. Requirements: SR 1,452, PR 2,178, M30 3,000 MW. With the second step, 1,642, 2,368 and 3,190 MW.

Online units: U1, 40,000 MW, offer \$35, up to 1,000 MW of sync. U2, 2,000 MW, offer \$60, up to 800 MW of sync. Offline: 800 MW non-sync and 1,000 MW secondary, offered at zero.

| Load | Sync | PR total | 30-min total | $\pi_{SR}$ | $\pi_{PR}$ | $\pi_{30}$ | Raw SRMCP | SRMCP | NSRMCP | SecRMCP | LMP |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 40,000 | 1,642 | 2,442 | 3,442 | 25 | 0 | 0 | 25 | 25 | 0 | 0 | 60 |
| 40,500 | 1,500 | 2,300 | 3,300 | 300 | 300 | 0 | 600 | 600 | 300 | 0 | 635 |
| 40,750 | 1,250 | 2,050 | 3,050 | 850 | 850 | 300 | 2,000 | 1,700 | 1,150 | 300 | **2,035** |
| 41,100 | 900 | 1,700 | 2,700 | 850 | 850 | 850 | 2,550 | 1,700 | 1,275 | 850 | **2,585** |

**Row 1.** No scarcity. With 1,642 MW of sync the curve is fully met. The \$25 is the cost of U1 giving up its energy margin: 60 − 35. The marginal unit is U2.

**Row 2.** SR is 1,500 MW, above the reliability level and on the second step. The same holds for PR at 2,300 MW. The 30-minute requirement is met at 3,300 MW. The marginal unit is U1: $35 + 300 + 300 = 635$.

**Row 3, step by step.**

1. U2 produces at most 1,200 MW of energy, because it holds 800 MW of sync. U1 produces 39,550 MW, leaving 450 MW of sync. Total sync is 1,250 MW.
2. SR: 1,250 < 1,452, first step, $\pi_{SR}=850$.
3. PR: 2,050 < 2,178, first step, $\pi_{PR}=850$.
4. M30: 3,050, above the 3,000 reliability level and below 3,190, second step, $\pi_{30}=300$.
5. Raw SRMCP: $850 + 850 + 300 = 2{,}000$. The cap brings it down to 1,700.
6. LMP: $35 + 2{,}000 = 2{,}035$. The check: when load rises 1 MW, U1 produces 1 MW more, sync falls 1 MW, and all three requirements fall 1 MW further short. The model's cost rises by \$2,035. The finite difference also gives 2,035.00.
7. The energy ceiling: 2,035 is below 3,700, so nothing is cut. The 300 above the sync cap stays in LMP, even though the reserve itself is paid only 1,700.

Once sync is at its cap, LMP keeps rising. In row 4 all three requirements are on the first step: SRMCP is still 1,700, while LMP reaches 2,585. NSRMCP is also cut from 1,700 to 1,275. In this RTO-only case the reserve part of LMP can reach at most 2,550.

**Revenue.** A resource assigned 100 MW of sync earns $100 \times 1{,}700 / 12 =$ **\$14,166.67** at the cap in one five-minute interval.

**What a requirement change does.** At the same 40,500 MW load, with 1,500 MW of sync:

| $k$ | SR reliability | $\pi_{SR}$ | $\pi_{PR}$ | SRMCP | LMP |
|---:|---:|---:|---:|---:|---:|
| 1.20 (since 2026-01-09) | 1,452 | 300 | 300 | 600 | 635 |
| 1.30 (previous) | 1,573 | 850 | 850 | 1,700 | 1,735 |

In this example a 10-point administrative change in the requirement moves LMP by \$1,100. Nothing changed in generation.
:::

### PJM: reserve payment and the charge to load

::: ornek
**Inputs.** Day-ahead 40 MW at \$6. RT assignment 50 MW, output 255 MW, EcoMax 300 MW. SRMCP is \$8 for the whole hour.

1. Headroom: $300 - 255 = 45$ MW. $Q^{cap}=\min(50,\ 45)=45$ MW.
2. Day-ahead: $40 \times 6 =$ **\$240**.
3. Balancing: $(45-40)\times 8/12$ in each of 12 intervals, **\$40** in total.
4. Hourly total: **\$280**. The unit was assigned 50 MW but paid for 45 MW.

**The load side.** The LSE's share is 10%, total assignment is 1,000 MW, its bilateral purchase is 20 MW, and total credits are \$10,000. Share: $(0.10\times 1000-20)/1000=0.08$. Amount: **\$800**.
:::

### ISO-NE: the cascade

::: ornek
**Inputs.** Unit A, 20,000 MW, offer \$30, up to 600 MW of TMSR. Offline B with 500 MW of TMNSR and C with 400 MW of TMOR. Requirements: Spinning 700, Ten-Minute 1,400, Minimum Total 2,000 MW. Load is 19,800 MW.

**Solution.** A has 200 MW of headroom left, so TMSR is 200 MW.

| Requirement | Supplied | Short | RCPF |
|---|---:|---:|---:|
| Spinning | 200 | 500 | 50 |
| Ten-Minute | 700 | 700 | 1,500 |
| Minimum Total | 1,100 | 900 | 1,000 |

1. TMOR: \$1,000.
2. TMNSR: $1{,}500 + 1{,}000 = 2{,}500$ dollars.
3. TMSR: $50 + 2{,}500 = 2{,}550$ dollars.
4. LMP: $30 + 2{,}550 =$ **\$2,580**.

The price was set by the Minimum Total and Ten-Minute RCPFs. A Capacity Scarcity Condition begins.

**Adding a zone.** Put all the units under a 2,500 MW zonal requirement. 1,100 MW is supplied and 1,400 MW is short, $\pi_{Zone}=250$. TMOR 1,250, TMNSR 2,750, TMSR **2,800**, LMP **\$2,830**.

**Only Spinning short.** Give B 1,500 MW of capability. Ten-Minute is met at 1,700 MW and Minimum Total at 2,100 MW. Only Spinning is short, by 500 MW. TMSR is \$50, TMNSR and TMOR are 0, and LMP is **\$80**. No Capacity Scarcity Condition begins. The spin shortfall is the same 500 MW, but LMP is \$2,500 lower than in the cascade example.

**No scarcity.** Let LMP be \$45 and the re-dispatched unit's offer \$30. The reserve price is the opportunity cost: **\$15**.
:::

### ISO-NE: the performance payment

::: ornek
**Inputs.** $Load+ReserveReq = 20{,}000 + 2{,}300$ MW, $\sum CSO = 28{,}000$ MW. One five-minute scarcity interval. Units A and B each have a CSO of 300 MW. A delivers 340 MW; B is on forced outage.

1. $BR = 22{,}300 / 28{,}000 = 0.7964$.
2. Break-even: $0.7964 \times 300 = 238.93$ MW. Above this level a resource earns; below it, it pays.
3. A: $(340 - 238.93) \times 5/60 = 8.423$ MWh.
4. B: $(0 - 238.93) \times 5/60 = -19.911$ MWh.

| | Score, MWh | At \$3,500 (current) | At \$9,337 (old) |
|---|---:|---:|---:|
| A | 8.423 | **+29,479.17** | +78,641.99 |
| B | −19.911 | **−69,687.50** | −185,906.34 |

**1 MWh from the resource's side.** If LMP is \$2,580, as in the cascade example, an extra 1 MWh of energy produced during scarcity earns the energy price and the performance rate together: $2{,}580 + 3{,}500 = 6{,}080$ dollars. At the old rate it was \$11,917. Before the rate cut, NYISO's monitor reported \$4,000 to \$12,000 for ISO-NE and PJM "during relatively small shortages" (2025 report, PDF p. 23). The sum is our own calculation.
:::

### ISO-NE: the DASI option

::: ornek
**Real inputs, delivery 2026-11-02, HE19, read from ISO Express on 2026-11-01.** Strike 272.93, GMM strike 76.06, TMSR price 10.09, designated 343.2 MW. The floor binds: $\max(76.06,\ 272.93)=272.93$.

Total hourly credit: $343.2 \times 10.09 =$ \$3,462.89.

FER: load forecast 14,360 MW, FER 13,591.2 MW. The wind and solar term is $14{,}360 - 13{,}591.2 = 768.8$ MW.

**Illustrative outcome: 100 MWh of TMSR, RT Hub \$400, unit cost \$100, location price equal to the Hub.**

1. Credit: $100 \times 10.09 = 1{,}009$ dollars.
2. Close-out rate: $400 - 272.93 = 127.07$ dollars.
3. Close-out: $100 \times 127.07 = 12{,}707$ dollars.
4. If the unit did not run: $1{,}009 - 12{,}707 =$ **−\$11,698**.
5. If the unit ran, its energy margin is $100 \times (400 - 100) = 30{,}000$ dollars, for a net of **+\$18,302**.

The close-out is a net cost for a unit that does not run. For a unit that runs, energy revenue covers it.

**What the floor does.** If the RT Hub is \$120, the close-out is 0. Without the floor the rate would be $120 - 76.06 = 43.94$ dollars, or \$15,080.21 on 343.2 MW.

In the HE18 rows read on 2026-11-01, the expected Hub stayed between \$49 and \$73, while the post-floor strike rose to between \$266 and \$281. The expected close-out was \$5.30 on 2026-10-20 and fell to between \$0.00 and \$0.06 after the floor. What is sold went from a near-the-money option to a tail option. The conduct threshold changes too. Assuming zero input cost, it falls from $\max(2\times 5.30,\ 2)=10.60$ dollars to $\max(2\times 0.06,\ 2)=2$ dollars.
:::

## Lab

Raise load from 150 to 178 MW and watch LMP jump despite the cheap unit as the \$300 and \$850 steps of the reserve curve are crossed. Keep in mind that the lab has no PJM sync cap.

{{lab:rezerv-kitlik}}

## Where to find it in the data

::: veri
| Result | System | Report or feed | Field |
|---|---|---|---|
| PJM RT reserve price | Data Miner 2 | `reserve_market_results`, `ancillary_services_fivemin_hrl` | `service`, `mcp`, `mcp_capped`, `as_req_mw`, `total_mw`, `as_mw` |
| PJM DA reserve price | Data Miner 2 | `da_reserve_market_results` | Same fields |
| PJM count of scarcity intervals | IMM | Quarterly State of the Market, Section 3 | Text and tables |
| ISO-NE RT reserve price | ISO Express | `/transform/csv/finalhourlyreserveprice?start=&end=`, next business day | Price by zone and product |
| ISO-NE scarcity intervals | ISO Express | `/transform/csv/cscr?start=`, a few days later | Capacity scarcity records |
| ISO-NE performance score | ISO Express | `/transform/csv/performancescore?type=final&month=`, monthly | Monthly score |
| ISO-NE DA reserves | ISO Express | `/transform/csv/daasreservedata?start=&end=`, D-1 | Requirements, Forecasted MW Requirement, FER Demand Quantity, four clearing prices, four designated MW |
| ISO-NE strike | ISO Express | `/transform/csv/daasstrikeprices?start=&end=`, D-1, calculated at 10:30 | GMM Calculated Strike Price, Floor, Strike Price, Expected RT Hub LMP, Expected Closeout |

ISO Express paths sit under `www.iso-ne.com`. No user account is needed, but they require a cookie taken from a public page. A request without the cookie returns 403. The PJM field names come from the gridstatus client code, not from a PJM document. The PJM API returned 403 without a key. M11 names the `ancillary_services_fivemin_hrl` feed. The name `fiveminreserveprice` appears for the five-minute ISO-NE reserve price, but it was not tested here.

Live test, 2026-11-01: `cscr` returned no events for 2026-10-29. `performancescore` returned no rows for 2026-09. So an empty result need not be an error; it may be a period with no scarcity.

In the file, the gap between Expected RT Hub LMP and the GMM strike is not exactly 10. On the five days read where the GMM column is filled, it stays between 9.85 and 10.17. We found no published reason.

PJM added four feeds on 2026-12-01 (Data Miner release 26.12). One of them, Real-Time Ancillary Service Market Results, carries requirements, procured MW and clearing prices for reserves and for RegUp and RegDn.
:::

::: dikkat
In ISO-NE, `fiveminrcp` is not a reserve price. RCP there means Regulation Clearing Price. For the reserve price use `finalhourlyreserveprice`. In PJM, likewise, "3,342 intervals with a short solution" and "345 scarcity intervals" are not the same thing. The pricing run, not the metered state, decides scarcity pricing.
:::
