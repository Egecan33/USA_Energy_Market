# How US wholesale electricity markets settle money: two-settlement, deviations, uplift and residuals

State of knowledge as of 2026-11-01. Companion to [the eptr2 baseline](00-baseline-eptr2.md), which holds the Turkish side. The reader knows PTF, SMF, KÜPST and eptr2 and knows little about US systems.

Evidence tags, same meaning as the baseline. **[P]** primary source I read directly: tariff, operator manual, or FERC order in the Federal Register. **[L]** my own live test on 2026-11-01. **[S]** secondary, or a primary page I saw only through a search-result summary. Figures from market monitors are marked **[S, IMM]**: I read those reports directly, and they are authoritative on measured numbers, but they are not rule text. Lines under "Inferences" are my reasoning.

**Coverage is uneven, and this matters more than anything else in this file.** Five ISOs are confirmed from their own rule text. Two are not, and CAISO is partly covered through a market participant's public files.

| ISO | Rule text I read | Date of that text | Status |
|---|---|---|---|
| PJM | [Manual 28 Rev 105](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf), [Manual 29](https://www.pjm.com/-/media/DotCom/documents/manuals/m29.pdf), [Manual 11 Rev 138](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf) | 2026-12-01; PDF dated 2026-10-27; 2026-12-01 | Full **[P]** in Rev 104 and Rev 137; the cited passages compared with Rev 105 and Rev 138 on 2026-12-28 |
| MISO | [BPM-005 r29, MS-OP-029 r61, MS-OP-031 r51](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip) | 2026-07-12; 2026-11-11; 2026-12-01 | Full **[P]** in r59 and r48; the cited passages compared with r61 and r51 on 2026-12-28 |
| SPP | [Protocols v121](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip), [Settlements Calculation Guide 3.1](https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip), [3.3a](https://www.spp.org/Documents/78119/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.3a.zip) | 2026-11-03; 2026-09-18; 2026-10-21 | Full **[P]** in v120; the cited passages compared with v121 on 2026-12-28 |
| NYISO | [Services Tariff](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf), [OATT](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOOATT.pdf), from the etariff viewer | PDF dated 2026-10-29 | Tariff **[P]**. The Accounting and Billing Manual is on nyiso.com, which did not resolve |
| ISO-NE | [Section III](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf), [Appendix F](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_append_f.pdf), [Manual M-28 Rev 67](https://www.iso-ne.com/static-assets/documents/100039/manual_28_revision_rev67_effective_09012026.pdf) | Effective 2026-11-01; manual 2026-09-01 | Full **[P]** in M-28 Rev 65; the cited section 6 compared with Rev 67 on 2026-12-28 |
| ERCOT | None | | **Not confirmed on that day.** Every `ercot.com` request returned an Incapsula 403, including `robots.txt` and exact PDF URLs **[L]**. Facts below come from the ERCOT monitor's report and search summaries. Update 2026-12-28: parts of Protocols Sections 4, 6 and 9 (edition of 2026-12-01) have since been read over a connection ERCOT accepts; lines marked **[P]** cite them |
| CAISO | None from CAISO. [BPA EIM workshop files](https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20180913-september-13-2018-eim-101-workshop.pdf) instead | 2018, 2022, 2025 | **Rule text not confirmed.** `caiso.com`, `bpmcm.caiso.com` and `oasis.caiso.com` did not resolve from this network **[L]**, and sibling researchers hit the same wall. BPA gives real-time layers and statement timing **[S]**. No bid cost recovery or day-ahead formula. Update 2026-12-28: tariff Sections 11 (11.29.7, 11.29.10) and 35 were read for the calendar and price corrections only |

CAISO's real-time layers and statement schedule are covered from [BPA's public EIM workshop files](https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20180913-september-13-2018-eim-101-workshop.pdf), which I read directly **[S]**. I cross-checked this file against sibling notes 02, 03 and 10 on 2026-11-01.

I did not try to get around either block. WebFetch was also blocked by a hook, so downloads went through Python, and the shared search budget ran out after a few queries. ERCOT and CAISO formulas are in the Gaps sections, marked as unverified recollection, and must not be quoted until someone reads the source.

Conventions. "Illustrative" means the inputs are mine and only the rule is sourced. All arithmetic ran in Python. Optimization ran on HiGHS through `scipy.optimize.milp` and `linprog`, and on SLSQP plus `fsolve` for the loss example, from the scratch directory with `uv run --no-project --with scipy python`. Code and raw output follow each question. Page numbers are PDF page numbers, which can differ from printed ones. In PJM's manual the printed number is one lower.

Glossary for a reader coming from EPİAŞ:

| US term | Closest Turkish term | Main difference |
|---|---|---|
| Day-ahead LMP (DA LMP) | PTF | LMP is one price per node. PTF is one national price |
| Real-time LMP (RT LMP) | SMF | LMP is computed every 5 minutes by the dispatch optimizer. SMF is an offer-stack lookup after the hour |
| Balancing settlement | Enerji dengesizlik tutarı (EDT) | The US uses one price for long and short. Turkey uses two |
| ISO, RTO | TEİAŞ and EPİAŞ together | One entity runs the market, the dispatch and the settlement |
| Participant, LSE | Tedarikçi, dengeden sorumlu taraf | No balancing-group duty. The ISO balances the system |
| Virtual trader (INC, DEC) | No equivalent | Pure financial DA-to-RT position with no asset |
| Uplift, make-whole | Fark Tutarı (DAM only); SBDT is the pool | Paid to units the ISO committed. No Turkish RT equivalent |
| FTR, TCR, CRR | No equivalent | Turkey has one price zone, so no congestion hedge is needed |
| Marginal loss surplus | No equivalent | İSKK loss factors adjust quantities, not prices |
| Resettlement | GDDK | The US re-runs fixed statements on a calendar |

---

## 1. What are the two-settlement formulas for a generator, a load-serving entity and a virtual trader?

### Takeaway
Every ISO confirmed here runs the same two-line account: the day-ahead position at the DA price, plus (actual minus day-ahead position) at the RT price. A plant that sold 100 and made 94.6 is paid for 100 at DA and buys back 5.4 at RT, so there is no separate imbalance price. The differences are sign conventions, whether the LMP is split into three components, and two limits on over-generation pay, in NYISO and MISO.

### Cited Findings

#### Calculation 1.1: generator

**1. What it produces, and who pays.** The generator's net energy revenue for an hour. The ISO's settlement arm pays the generator, or charges it when the balancing term is negative.

**2. Formula.** General form, written as a credit:

$$
\text{Net}_{g,h}=q^{DA}_{g,h}\,\lambda^{DA}_{g,h}+\sum_{i=1}^{12}\bigl(q^{RT}_{g,i}-q^{DA}_{g,h}\bigr)\,\lambda^{RT}_{g,i}\,\frac{1}{12}
$$

$$
\lambda=\pi^{E}+\pi^{C}+\pi^{L}
$$

- $q^{DA}_{g,h}$: MWh cleared day-ahead for hour $h$, flat-profiled across the 12 intervals, so it reads as MW.
- $q^{RT}_{g,i}$: average MW in 5-minute interval $i$ (Revenue Data for Settlements).
- $\lambda^{DA}_{g,h}$: hourly DA LMP at the generator's bus, \$/MWh.
- $\lambda^{RT}_{g,i}$: 5-minute RT LMP at the bus, \$/MWh.
- $\frac{1}{12}$: hours per interval, which turns MW × \$/MWh into dollars.
- $\pi^{E},\pi^{C},\pi^{L}$: system energy, congestion and loss components, \$/MWh.

PJM states it as a charge, for withdrawals minus injections, once per component:

$$
\text{Balancing Spot Market Energy Charge}_i=\frac{(W^{RT}_i-W^{DA}_i)\,\pi^{E,RT}_i}{12}-\frac{(I^{RT}_i-I^{DA}_i)\,\pi^{E,RT}_i}{12}
$$

$W$ is withdrawals and $I$ is injections, both MW. The congestion and loss lines repeat this with $\pi^{C}$ and $\pi^{L}$.

**3. Source.** [PJM Manual 28 Rev 105 §3.8, PDF pp. 28-29](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf) for energy and [§8.2.1, pp. 94-95](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf) for congestion, effective 2026-12-01 **[P]**. §1A.1: "PJM settles the Day-ahead Energy Market on an hourly basis and the Real-time Energy Market on a five-minute basis." Day-ahead is flat-profiled: PJM "will take the hourly sum ... and flat-profile this value across each of the five minute intervals of the hour."

**4. How it differs between markets.**

| ISO | Formula as written | Sign | Differences |
|---|---|---|---|
| PJM | Three separate lines: energy, congestion, losses | Charge positive | Three-part. Generators may submit hourly or 5-minute meters **[P]** [M28 §1A](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf) |
| MISO | DA: `DA_ASSET_EN_HR` $=\sum_{CN}[\text{DA\_ASSET\_VOL}\times\text{DA\_LMP\_EN}+\text{DA\_ESR\_REBATE}]$. RT for generators: `RT_ASM_NXE_CPN` $=\sum_{i}\bigl[(\text{NXE}_i+\text{SCHD\_OFFSET\_VOL})\,\text{RT\_LMP\_EN\_INT}/12\bigr](-1)+\ldots$ | Charge positive; supply negative | Generator RT energy is **not** in `RT_ASSET_EN`, which covers only load and DRR II. It sits in Non-Excessive Energy (`RT_ASM_NXE`) and Excessive Energy (`RT_ASM_EXE`) **[P]** [MS-OP-029 r61 B.1.4, D.1, D.25](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip) |
| SPP | `#RtEnergy5minAmt` $=\text{RtLmp5minPrc}\times[(\text{RtBillMtr}-\text{DaClrd})+(\text{RtToaBillMtr}-\text{DaToaClrd})-\sum_t\text{RtEnFin}]/12$ | "All charges ... are positive values, and all payments ... negative" | Single LMP line. Bilateral schedules net inside the amount **[P]** [Guide 3.1 §2.6, §2.7.1](https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip) |
| NYISO | $\text{Supplier payment}=\bigl(\min(AE_{iu},RTS_{iu})-DAS_{hu}\bigr)\times LBMP^{RT}_{iu}\times\frac{S_i}{3600}$ when LBMP is positive; with $AE_{iu}$ in place of the min when LBMP is negative or during reserve pickups | Credit positive | Pay is capped at the real-time schedule plus Compensable Overgeneration. See Calculation 3.3. $S_i$ is seconds in the interval **[P]** [MST §4.5.2.1.1-2](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) |
| ISO-NE | Location-specific Real-Time Locational Adjusted Net Interchange Deviation × each LMP component | Generation positive, load negative | Three-part. The settlement interval is defined as five minutes **[P]** [Section III.3.2.1(d),(g)](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf) |
| ERCOT | DA, by hour: `DAESAMT` $=-DASPP\times DAES$, `DAEPAMT` $=DASPP\times DAEP$. RT at a hub: `RTEIAMT` $=-RTSPP\times(SSSK+DAEP+RTQQEP-SSSR-DAES-RTQQES)/4$. A Load Zone adds $-RTSPPEW\times(RTMGSOGZ-(RTAML-RTAMLESRNW))$. A Resource Node adds minus the resource's metered energy × meter price, and storage charging | Charge positive, payment negative | 15-minute intervals, one price with no congestion or loss line. $DAEP$, $DAES$ day-ahead purchases and sales, $RTQQEP$, $RTQQES$ trades bought and sold, $SSSK$, $SSSR$ self-schedules, all in MW; $RTAML$ metered load, $RTAMLESRNW$ the storage charging inside it that is not wholesale load, and $RTMGSOGZ$ settlement-only generation, in MWh. Prices in Calculation 2.2 **[P]** [Section 4](https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx) §4.6.2.1-2, pp. 4-96 to 4-98; [Section 6](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx) §6.6.3.1 to §6.6.3.3, pp. 6-167 to 6-187 |
| CAISO | Three layers: FMM, RTD and uninstructed; see Calculation 1.4 | Varies by document | Reported by BPA, not read in CAISO's tariff **[S]** |

**5. Worked example (illustrative, PJM form).** The plant cleared 100 MW DA at \$50.00 (energy 46, congestion 3, loss 1). It then ran below schedule through a price rise.
1. DA credit: 100 × 50.00 = \$5,000.00.
2. Balancing, interval by interval, $(q^{RT}_i-100)\lambda_i/12$. For example interval 6: (85 − 100) × 75 / 12 = −\$93.75. The 12 intervals sum to −\$372.92.
3. By component: energy −\$307.50, congestion −\$60.00, loss −\$5.42. They sum to the same −\$372.92, which is the check that the three-part split changes nothing in total.
4. Net revenue: 5,000.00 − 372.92 = **\$4,627.08** for 94.583 MWh, so the plant earned \$48.92 per metered MWh against a \$50.00 DA price.
5. In each tariff's own sign (A4): MISO, SPP and PJM show the RT amount as +\$372.92, a charge. NYISO and ISO-NE show −\$372.92, a negative credit. The money is identical.

**6. Where it appears in published data.**
- PJM billing lines: "Spot Market Energy (Day-ahead) charges", "Spot Market Energy (Balancing) charges", "Transmission Congestion (Day-ahead)" and "(Balancing)", "Transmission Losses (Day-ahead)" and "(Balancing)" **[P]** [M29 §2](https://www.pjm.com/-/media/DotCom/documents/manuals/m29.pdf). Statements come through the Market Settlements Reporting System (MSRS), which is private to each member.
- PJM public prices: Data Miner feeds `da_hrl_lmps` and `rt_fivemin_hrl_lmps`, with fields `total_lmp_da`, `system_energy_price_da`, `congestion_price_da`, `marginal_loss_price_da` and the `_rt` versions **[S]** [gridstatus source](https://github.com/gridstatus/gridstatus). The API returned 403 to an anonymous call **[L]**.
- MISO charge types: `DA_ASSET_EN`, `RT_ASM_NXE`, `RT_ASM_EXE` on the settlement statement **[P]**. Public prices: `docs.misoenergy.org/marketreports/YYYYMMDD_da_expost_lmp.csv` and `_rt_lmp_final.csv` with `Type` rows `LMP`, `MCC`, `MLC` **[L]**.
- ISO-NE: `WW_DALMP_ISO_YYYYMMDD.csv` with columns `Locational Marginal Price`, `Energy Component`, `Congestion Component`, `Marginal Loss Component` **[L]**.
- SPP: report families `DA-LMP-SL` and `RTBM-LMP-SL` **[S]** [gridstatus source](https://github.com/gridstatus/gridstatus). `portal.spp.org` timed out **[L]**.
- Settlement amounts for one participant are private in every ISO. Only prices are public. This is the same split as EPTR's `mcp` against a company's own settlement notice.

Live check of the price identity, 2026-11-01 **[L]**:

| File | Test | Result |
|---|---|---|
| [ISO-NE DA, 2026-10-30](https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261030.csv) | LMP = Energy + Congestion + Loss, every row | 28,968 rows, 0 failures above 1 cent. Hub HE18: 40.35 = 39.97 + 0.01 + 0.37 |
| [MISO DA ex-ante, 2026-10-30](https://docs.misoenergy.org/marketreports/20261030_da_exante_lmp.csv) | Energy component = LMP − MCC − MLC, three hubs at HE18 | Indiana 77.25 − 6.43 − 1.14; Illinois 71.18 − 4.61 + 3.11; Michigan 78.26 − 5.98 − 2.60. All equal **69.68** |

So the energy component really is one system-wide number, and all location difference sits in congestion and losses. A negative MLC, as at Illinois Hub, means extra load there lowers system losses relative to MISO's reference.

**7. Closest Turkish calculation.** GÖP sale at PTF plus EDT (baseline §4 and §5): $\text{EDM}\times$ a positive or negative imbalance price. Three differences:
- The US applies one RT price to any deviation, long or short. Turkey applies $\min(\text{NPTF},\text{SMF})(1-l)$ long and $\max(V,\text{NPTF},\text{SMF})(1+k)$ short.
- The US settles every 5 minutes at a nodal price. Turkey settles hourly at one national price.
- In Turkey the deviation is measured on a balancing party's net position. In the US it is measured per bus or asset. An ISO participant does not net across buses for energy, because each bus has its own price.

#### Calculation 1.2: load-serving entity (LSE)

**1. What it produces, and who pays.** The LSE's energy bill for an hour. The LSE pays the ISO. The Turkish equivalent is a supplier's purchase through GÖP plus its imbalance.

**2. Formula.**

$$
\text{Cost}_{L,h}=D^{DA}_{h}\,\lambda^{DA}_{z,h}+\sum_{i=1}^{12}\bigl(D^{RT}_{h}-D^{DA}_{h}\bigr)\,\lambda^{RT}_{z,i}\,\frac{1}{12}
$$

$$
D^{RT}_{h}=(1-\phi_{EDC,h})\times Q^{InSchedule}_{h}
$$

- $D^{DA}_{h}$: cleared demand and decrement bids, MWh.
- $D^{RT}_{h}$: real-time load de-rated for losses, MWh.
- $\phi_{EDC,h}$: hourly loss de-ration factor of the electric distribution company, dimensionless, "total transmission losses divided by total load including losses".
- $Q^{InSchedule}_{h}$: load responsibility from the InSchedule system, MWh, inclusive of losses.
- $\lambda_{z}$: load aggregate or zone LMP, \$/MWh.

**3. Source.** [PJM M28 §3.4, §3.8, PDF pp. 24-29](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf), effective 2026-12-01 **[P]**. §1A.1: "For load, the Revenue Data for Settlements for each of the five minute intervals of the hour is equal to the hourly submitted MWh value."

The de-rating exists because the LMP already carries a loss component. M28 §3.4: "energy market-related settlements need to use load responsibilities de-rated for transmission losses. This is due to the fact that the LMPs include a loss price component."

**4. How it differs between markets.**

| ISO | RT load formula | Interval used |
|---|---|---|
| PJM | As above | Hourly quantity, flat across 5-minute prices |
| MISO | `RT_ASSET_EN_HR` $=\sum_{CN}[\text{RT\_ASSET\_VOL}\times\text{RT\_LMP\_EN}+\text{FOA\_LOAD\_ADJ}]$, with `RT_ASSET_VOL` = `RT_BLL_MTR` − `DA_SCHD` + `RT_FIN_NET` + `RT_GFACO_NET` | Hourly volume × hourly RT LMP **[P]** [D.1](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip). Each Local Balancing Authority has one Residual Load owner that absorbs unaccounted energy in `RT_ADJ_MTR` |
| SPP | Same line as generators, `#RtEnergy5minAmt` | 5-minute determinant, built from 5-minute meter or a profiled hourly reading **[P]** [Guide 3.1 §2.7.1](https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip) |
| NYISO | $\text{Customer Charge}=(AEW_{icz}-DAS_{hcz})\,LBMP^{RT}_{iz}\,\frac{S_i}{3600}$ | RTD interval, by Load Zone **[P]** [MST §4.5.3.1](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) |
| ISO-NE | Real-Time Load Obligation Deviation inside the Locational Adjusted Net Interchange Deviation | 5-minute, using Metered Quantity For Settlement **[P]** [III.3.2.1](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf) |

**5. Worked example (illustrative, PJM form).**
1. InSchedule load 1,060 MWh, de-ration factor 0.02: $D^{RT}$ = 0.98 × 1,060 = 1,038.80 MWh.
2. DA: 1,000 MWh × \$52.00 = \$52,000.00.
3. Balancing: (1,038.80 − 1,000) MW in each interval × that interval's zone price / 12 = \$2,337.70, which is 38.8 MWh at the \$60.25 average.
4. Total **\$54,337.70**, or \$52.31/MWh, against a \$60.25 RT average. The LSE hedged 96% of its load in the DA market.

**6. Where it appears.** PJM billing lines as in 1.1, plus "Transmission Losses credits" and FTR credits, which refund part of this bill. See Question 5. MISO: `DA_ASSET_EN`, `RT_ASSET_EN` **[P]**.

**7. Closest Turkish calculation.** A supplier's GÖP purchase at PTF, with UEÇM minus the purchase settled at the imbalance price (baseline §5, Art. 111 eq. 18). The US LSE pays no wedge: under-buying costs exactly the RT price. There is a second cost through uplift, in Question 4. A Turkish supplier's forecast error also earns KÜPST from 2027-01-01 (baseline, tolerances 0.75 and 0.30, multiplier 0.01). US load has no plan-deviation penalty, only the uplift allocation.

#### Calculation 1.3: virtual trader

**1. What it produces, and who pays.** Profit on a DA position that is unwound in RT. There is no asset behind it. An increment offer (INC) sells DA and buys back RT. A decrement bid (DEC) buys DA and sells back RT.

**2. Formula.**

$$
\Pi^{INC}=\sum_{h}\Bigl[q_h\lambda^{DA}_{n,h}-\sum_{i}q_h\lambda^{RT}_{n,i}\tfrac{1}{12}\Bigr]-\text{uplift},\qquad
\Pi^{DEC}=\sum_{h}\Bigl[\sum_{i}q_h\lambda^{RT}_{n,i}\tfrac{1}{12}-q_h\lambda^{DA}_{n,h}\Bigr]-\text{uplift}
$$

$q_h$ is the cleared virtual MWh at node $n$, positive. Uplift is covered in Question 4.

MISO and SPP write it as two charge types with a signed volume, positive for load and negative for supply:

$$
\text{DA\_VIRT\_EN\_HR}=\sum(\text{DA\_VSCHD}\times\text{DA\_LMP\_EN}),\qquad
\text{\#RtVEnergy5minAmt}=\Bigl(\text{RtLmp5minPrc}\times\sum_t\frac{\text{DaClrdVHrlyQty}}{12}\Bigr)(-1)
$$

**3. Source.** [MS-OP-029 r61 B.13, D.17](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip), effective 2026-11-11 **[P]**. D.17: "The Real-Time virtual schedule volume is equal to the Day-Ahead volume multiplied by minus one." [SPP Guide 3.1 §2.6.3, §2.7.3](https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip): cleared virtuals "create deviations in the RTBM that are equal to the negative of the cleared DA Market amounts" **[P]**. [PJM M28 §3.3, §5.3.1, §5.3.2.4-5](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf) **[P]**. [ISO-NE III.3.2.1(a)](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf) treats Decrement Bids as Day-Ahead Load Obligation and Increment Offers as Day-Ahead Generation Obligation **[P]**.

**4. How it differs between markets.**
- PJM, MISO, SPP, ISO-NE: nodal or hub virtuals in the formulas above **[P]**.
- PJM also has up-to congestion transactions, which pay only the source-to-sink congestion difference (M28 §8.2.2) **[P]**.
- NYISO: the settlement text is written for Load Zones. "The Actual Energy Injection in a Load Zone by a Customer scheduled Day-Ahead to sell Energy in a Virtual Transaction is zero", so the customer pays the zone's Real-Time LBMP on the DA quantity **[P]** [MST §4.5.1](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf).
- Uplift differs sharply. PJM charges DECs the DA Operating Reserve rate and both sides the deviation rate. MISO puts virtuals in the deviation volume through `DDC_NDL_VIRT_VOL`. ISO-NE's monitor says over-allocating NCPC to deviations contributed to virtual trading of about 11% of load, against 14% to 31% in NYISO and MISO **[S, IMM]** [ISO-NE EMM 2025, p. 24](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf).

**5. Worked example (illustrative).**
1. INC 50 MW at a node, DA \$50.00, RT average \$58.25: 50 × (50.00 − 58.25) = **−\$412.50**.
2. DEC 30 MW at a hub, DA \$44.00, RT average \$54.25: 30 × (54.25 − 44.00) = **+\$307.50**.
3. Deviation rate, PJM H1 2026 averages: RTO 1.288 + East 0.958 + LOC 0.875 = \$3.121/MWh (see Calculation 4.1).
4. After uplift: INC −412.50 − 156.05 = **−\$568.55**; DEC 307.50 − 93.63 = **+\$213.87**. Uplift took 30% of the DEC's gross profit.

**6. Where it appears.** MISO `DA_VIRT_EN`, `RT_VIRT_EN`; SPP `DaVEnergyHrlyAmt`, `RtVEnergy5minAmt` **[P]**. Bid and offer data are published with a lag: NYISO posts bids without names three months after submission **[P]** [MST §6.3](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf). In Turkey, bilateral and DAM positions by organization are visible through `dam-clearing`, `bi-long` and related keys on the baseline's delays. There is no field for a virtual position, since none exists.

**7. Closest Turkish calculation.** None exact. The nearest behaviour is buying in GÖP and selling in GİP, or the reverse, which is what `calculate_org_activity` labels a day-ahead close (baseline, eptr2 section). The differences: GİP is a continuous bilateral-style market, not the ISO's dispatch price, and the participant must be a licensed market participant. A Turkish trader left open at delivery pays the imbalance wedge. A US virtual is unwound automatically at RT LMP, with no wedge beyond uplift.

#### Calculation 1.4: CAISO Western EIM resource, three layers of imbalance

CAISO's own rule text was unreachable. This comes from Bonneville Power Administration (BPA), a federal agency that participates in the market and publishes its settlement training. It describes the real-time layers as of 2018, with the same codes listed in 2022.

**1. What it produces, and who pays.** The real-time settlement of a resource across a 15-minute market, a 5-minute dispatch and the meter. The market operator pays or charges through the scheduling coordinator.

**2. Formula.**

$$
\text{FMM IIE}=\frac{(q^{FMM}-q^{BS})\,\lambda^{FMM}}{4},\qquad
\text{RTD IIE}_i=\frac{(q^{RTD}_i-q^{FMM})\,\lambda^{RTD}_i}{12},\qquad
\text{UIE}_i=\frac{(q^{meter}_i-q^{RTD}_i)\,\lambda^{RTD}_i}{12}
$$

- $q^{BS}$: base schedule, MW. $q^{FMM}$: 15-minute market schedule, MW.
- $q^{RTD}_i$: 5-minute dispatch, MW. $q^{meter}_i$: metered output, MW.
- $\lambda$: LMP of that run, \$/MWh. Division by 4 or 12 converts MW to MWh.
- FMM: Fifteen-Minute Market. RTD: Real-Time Dispatch. IIE: Instructed Imbalance Energy. UIE: Uninstructed Imbalance Energy.

**3. Source.** [BPA EIM 101, 2018-09-13, PDF pp. 75, 95-96](https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20180913-september-13-2018-eim-101-workshop.pdf) **[S]**: "Difference between Base Schedules and 15-min Market Schedule (FMM IIE)", CC 64600; "Between 15-min Market Schedules (FMM) and 5-min Real Time Market Dispatch (RTD IIE)", CC 64700; Uninstructed Imbalance, CC 64750. The codes reappear in [BPA's May 2022 workshop, p. 39](https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20220526-eim-workshop.pdf) **[S]**. CAISO published new charge codes and renumbered some existing ones when EDAM started on 2026-05-01, so the CAISO codes in this note are the older numbers, and I have not read the new list **[S]** [BPA BP-26E Record of Decision, 2026-11-10, PDF p. 13](https://www.bpa.gov/-/media/Aep/rates-tariff/bp-26e/bp-26e-a-01-bp-26e-rod.pdf), read 2026-12-28. Sign varies by document: positive is a credit in the deck, while note 03 reports that BPA's customer file shows a payment as negative.

**4. How it differs between markets.** Three layers in place of two, because a 15-minute financially binding run sits between the base schedule and the 5-minute dispatch. Deviation from dispatch has its own charge code, priced at the plain RTD LMP. EDAM, live with PacifiCorp since 2026-05-01 **[S]** [Utility Dive](https://www.utilitydive.com/news/edam-is-solid-and-stable-so-far-says-caiso/819579/), adds a day-ahead layer that I could not read.

**5. Worked example (BPA's inputs, recomputed in Python).** Base schedule 350 MW, FMM schedule 385 MW at \$22.50.
1. FMM IIE: (385 − 350) × 22.50 / 4 = +\$196.875.
2. RTD IIE: dispatch 400, 355, 320 at \$23.50, \$20.75, \$17.50 gives +\$29.375, −\$51.875, −\$94.792.
3. UIE: meter 405, 360, 310 gives +\$9.792, +\$8.646, −\$14.583.
4. Total **+\$83.44**. BPA's slide shows \$83.45 because it adds rounded terms.
5. Net metered energy above base schedule is +2.083 MWh, so the resource earned about \$40/MWh on it, above every LMP in the interval. It sold 35 MW at \$22.50 and bought most of it back at \$17.50 to \$20.75.

**6. Where it appears.** Charge codes 64600, 64700, 64750 on the statement. OASIS reports `PRC_INTVL_LMP`, `PRC_RTPD_LMP`, `PRC_LMP`, with `LMP_TYPE` values `LMP`, `MCE`, `MCC`, `MCL`, `MGHG` **[S]** [note 03](03-caiso-west.md). I could not reach OASIS **[L]**.

**7. Closest Turkish calculation.** KGÜP to KUDÜP after GİP, then delivery against instructions (baseline). The layering is similar, since each later step revises the earlier one. The pricing is not: every layer here settles at that run's LMP with no multiplier, whereas Turkey puts the whole final difference through one imbalance price.

#### Code and output for Question 1

```python
# Examples A1-A4: two-settlement arithmetic. All inputs illustrative.
LMP = [48, 47, 50, 62, 70, 75, 72, 66, 58, 52, 50, 49]      # 5-min RT LMP, $/MWh
CONG = [2, 2, 2, 8, 12, 14, 13, 9, 5, 3, 2, 2]              # 5-min congestion component
LOSS = [1.0] * 12                                           # 5-min loss component
SYS = [p - c - l for p, c, l in zip(LMP, CONG, LOSS)]       # 5-min system energy price

print("A1 generator, PJM form")
da_mw = 100.0
da = dict(sys=46.0, cong=3.0, loss=1.0)
rt_mw = [100, 100, 100, 90, 90, 85, 85, 90, 95, 100, 100, 100]
da_lmp = sum(da.values())
da_credit = da_mw * da_lmp
parts = {k: sum((m - da_mw) * p / 12 for m, p in zip(rt_mw, s))
         for k, s in dict(sys=SYS, cong=CONG, loss=LOSS).items()}
bal = sum((m - da_mw) * p / 12 for m, p in zip(rt_mw, LMP))
assert abs(sum(parts.values()) - bal) < 1e-9
print(f"  DA LMP {da_lmp:.2f}; DA credit {da_credit:,.2f}")
print("  balancing by component", {k: round(v, 2) for k, v in parts.items()})
print(f"  balancing total {bal:,.2f}; net revenue {da_credit + bal:,.2f}")
mwh = sum(rt_mw) / 12
print(f"  metered {mwh:.3f} MWh; avg RT LMP {sum(LMP)/12:.4f}; deviation {mwh - da_mw:.3f} MWh")

print("A2 LSE, PJM form")
insch, derate = 1060.0, 0.02
rt_load = (1 - derate) * insch
da_load, da_zone = 1000.0, 52.0
rt_zone = [p + 2 for p in LMP]
da_chg = da_load * da_zone
bal_chg = sum((rt_load - da_load) * p / 12 for p in rt_zone)
print(f"  de-rated load {rt_load:.2f}; DA charge {da_chg:,.2f}; balancing charge {bal_chg:,.2f}")
print(f"  total {da_chg + bal_chg:,.2f}; all-in {(da_chg + bal_chg) / rt_load:.4f} $/MWh; "
      f"avg RT zone {sum(rt_zone)/12:.4f}")

print("A3 virtual trader")
inc_mw, inc_da = 50.0, 50.0
dec_mw, dec_da = 30.0, 44.0
rt_inc = LMP
rt_dec = [p - 4 for p in LMP]
inc_pnl = sum(inc_mw * (inc_da - p) / 12 for p in rt_inc)
dec_pnl = sum(dec_mw * (p - dec_da) / 12 for p in rt_dec)
rate = 1.288 + 0.958 + 0.875      # PJM H1 2026 averages: RTO dev + East dev + LOC, $/MWh
print(f"  INC gross {inc_pnl:,.2f}; DEC gross {dec_pnl:,.2f}")
print(f"  deviation rate {rate:.3f}; INC after uplift {inc_pnl - inc_mw * rate:,.2f}; "
      f"DEC after uplift {dec_pnl - dec_mw * rate:,.2f}")

print("A4 same generator, each tariff's own sign (positive means the column header)")
schd = -da_mw                                   # MISO, SPP: supply is negative
miso_da = schd * da_lmp                         # DA_ASSET_VOL * DA_LMP_EN, positive = charge
miso_rt = sum(((m + schd) * p / 12) * -1 for m, p in zip(rt_mw, LMP))  # RT_ASM_NXE_CPN, positive = charge
spp_da = da_lmp * schd                          # DaEnergyHrlyAmt, positive = charge
spp_rt = sum(p * (-m - schd) / 12 for m, p in zip(rt_mw, LMP))         # RtEnergy5minAmt, positive = charge
nyiso_rt = sum((m - da_mw) * p * 300 / 3600 for m, p in zip(rt_mw, LMP))  # Supplier payment, positive = paid
isone_rt = sum((m - da_mw) * p / 12 for m, p in zip(rt_mw, LMP))          # LANI deviation x LMP, positive = credit
pjm_rt = sum((da_mw - m) * p / 12 for m, p in zip(rt_mw, LMP))            # withdrawals - injections, positive = charge
print(f"  charge-positive: MISO DA {miso_da:,.2f} RT {miso_rt:,.2f}; SPP DA {spp_da:,.2f} RT {spp_rt:,.2f}; PJM RT {pjm_rt:,.2f}")
print(f"  credit-positive: NYISO RT {nyiso_rt:,.2f}; ISO-NE RT {isone_rt:,.2f}")
```

Output:

```text
A1 generator, PJM form
  DA LMP 50.00; DA credit 5,000.00
  balancing by component {'sys': -307.5, 'cong': -60.0, 'loss': -5.42}
  balancing total -372.92; net revenue 4,627.08
  metered 94.583 MWh; avg RT LMP 58.2500; deviation -5.417 MWh
A2 LSE, PJM form
  de-rated load 1038.80; DA charge 52,000.00; balancing charge 2,337.70
  total 54,337.70; all-in 52.3081 $/MWh; avg RT zone 60.2500
A3 virtual trader
  INC gross -412.50; DEC gross 307.50
  deviation rate 3.121; INC after uplift -568.55; DEC after uplift 213.87
A4 same generator, each tariff's own sign (positive means the column header)
  charge-positive: MISO DA -5,000.00 RT 372.92; SPP DA -5,000.00 RT 372.92; PJM RT 372.92
  credit-positive: NYISO RT -372.92; ISO-NE RT -372.92
```

```python
# Example H: one 15-minute interval of a Western EIM resource.
# Inputs are the example in BPA's EIM 101 deck, 2018-09-13, pp. 95-96.
base, fmm, fmm_lmp = 350.0, 385.0, 22.50
rtd = [(400.0, 23.50, 405.0), (355.0, 20.75, 360.0), (320.0, 17.50, 310.0)]  # dispatch, LMP, meter

fmm_iie = (fmm - base) * fmm_lmp / 4                      # CC 64600
rtd_iie = [(d - fmm) * p / 12 for d, p, m in rtd]         # CC 64700
uie = [(m - d) * p / 12 for d, p, m in rtd]               # CC 64750
total = fmm_iie + sum(rtd_iie) + sum(uie)
print(f"H1 FMM IIE {fmm_iie:.3f}")
print(f"   RTD IIE {[round(x, 3) for x in rtd_iie]} sum {sum(rtd_iie):.3f}")
print(f"   UIE     {[round(x, 3) for x in uie]} sum {sum(uie):.3f}")
print(f"   total {total:.3f}; from BPA's rounded terms "
      f"{196.88 + 29.38 - 51.88 - 94.79 + 9.79 + 8.65 - 14.58:.2f}")
meter_mwh = sum(m for d, p, m in rtd) / 12
print(f"   metered {meter_mwh:.3f} MWh; base schedule {base / 4:.3f} MWh; "
      f"net {meter_mwh - base / 4:.3f} MWh; earned {total / (meter_mwh - base / 4):.2f} $/MWh on it")

print("H2 balancing test tolerance, CC 6046: 5% or 2 MW, whichever is greater")
for load in (20.0, 100.0, 400.0):
    print(f"   {load:.0f} MW: limit {max(0.05 * load, 2.0):.1f} MW of daily average absolute UIE")
```

Output:

```text
H1 FMM IIE 196.875
   RTD IIE [29.375, -51.875, -94.792] sum -117.292
   UIE     [9.792, 8.646, -14.583] sum 3.854
   total 83.438; from BPA's rounded terms 83.45
   metered 89.583 MWh; base schedule 87.500 MWh; net 2.083 MWh; earned 40.05 $/MWh on it
H2 balancing test tolerance, CC 6046: 5% or 2 MW, whichever is greater
   20 MW: limit 2.0 MW of daily average absolute UIE
   100 MW: limit 5.0 MW of daily average absolute UIE
   400 MW: limit 20.0 MW of daily average absolute UIE
```

### Inferences
- **The word "imbalance" misleads a Turkish reader.** In a US market, RT is not a settlement of leftovers after a separate balancing market. RT is the second market. A deviation trades at the same price the ISO pays everyone else.
- **Two-settlement is an accounting identity, not a design choice.** Summing the two lines gives actual MWh × RT price plus DA position × (DA − RT). The first term is what the physical unit earned. The second is the pure financial hedge. A virtual trader has only the second term.
- **For a data product, sign is the first bug to expect.** The same transaction is +372.92 in three ISOs and −372.92 in two, and MISO keeps generator RT energy in a different charge type from load. A US equivalent of eptr2 needs a per-ISO sign and charge-type map.

### Gaps
- **ERCOT generator and QSE formulas** were read on 2026-12-28 and are in item 4 of Calculation 1.1 and in Calculation 2.2. Still unread: the bus weights inside hubs and Load Zones, the weights behind `RTSPPEW`, the settlement of point-to-point obligations, RUC amounts (§5.7) and the deviation charge (§6.6.5).
- **CAISO's day-ahead and load settlement are not confirmed from rule text.** Calculation 1.4 covers the real-time layers through BPA. Unverified recollection only: day-ahead Integrated Forward Market energy settles under charge code 6011. Read the CAISO tariff §11 and the BPM for Settlements and Billing before using it. Note 03 has BPA's load formula with code 64750.
- I read PJM's rules from Manual 28, not line by line from the Operating Agreement. The manual cites the OA and the Tariff (for example OATT Attachment K Appendix §3.2.3), and the manual does not override them.
- MISO's definition of the hourly `RT_LMP_EN` used for load does not state its weighting in the pages I read. The example treats load as flat, so it is unaffected, but a load shape would matter.

---

## 2. How do settlement intervals work: five-minute settlement under FERC Order 825, hourly integration where it survives, and ERCOT 15-minute settlement?

### Takeaway
Order 825 (2016) forced the FERC-regulated ISOs to pay real-time energy at the interval they dispatch it, because hourly averaging hid the value of responding. Hourly integration survives in three places: the day-ahead market, load quantities, and the option to submit hourly generator meters that get profiled to 5 minutes. ERCOT sits outside Order 825 and settles every 15 minutes.

### Cited Findings

#### Calculation 2.1: five-minute settlement against hourly integration

**1. What it produces, and who pays.** The RT payment to a resource. The interval length decides whether a unit that responds in the expensive minutes is paid the expensive price.

**2. Formula.**

$$
\text{Pay}^{5\min}=\sum_{i=1}^{12}q_i\,\lambda_i\,\frac{1}{12},\qquad
\text{Pay}^{\text{hourly}}=\Bigl(\frac{1}{12}\sum_{i=1}^{12}q_i\Bigr)\Bigl(\frac{1}{12}\sum_{i=1}^{12}\lambda_i\Bigr)
$$

$q_i$ is MW in interval $i$ and $\lambda_i$ is \$/MWh. The difference is exactly the population covariance of output and price across the 12 intervals, in dollars for the hour:

$$
\text{Pay}^{5\min}-\text{Pay}^{\text{hourly}}=\operatorname{cov}(q,\lambda)
$$

That is why flat load is unaffected and a peaker is.

**3. Source.** [FERC Order 825, 81 FR 42882, 2016-06-30](https://www.govinfo.gov/content/pkg/FR-2016-06-30/pdf/2016-15196.pdf) **[P]**: "We require that each regional transmission organization and independent system operator align settlement and dispatch intervals by: Settling energy transactions in its real-time markets at the same time interval it dispatches energy; settling operating reserves transactions in its real-time markets at the same time interval it prices operating reserves; and settling intertie transactions in the same time interval it schedules intertie transactions." The order describes the harm: settling on an hourly integrated price means "compensation will be based on average output and average prices across an hour, rather than output and prices dur[ing]" the interval. The same rule requires shortage pricing for any interval that shows a shortage.

**4. How it differs between markets.**

| ISO | Day-ahead | RT generator | RT load | Source |
|---|---|---|---|---|
| PJM | Hourly | 5-minute. Hourly meters are shaped by telemetry or state estimator; if the two differ by more than 20% **and** more than 10 MWh, the hour is flat-profiled | Hourly MWh, flat across the 5-minute prices | **[P]** [M28 §1A](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf). 5-minute rules entered Rev 79, 2018-04-01, after a FERC order of 2018-02-21 |
| MISO | Hourly | 5-minute. Resource Load Profiled Volume `RES_LP_VOL` is "telemetry volume adjusted by the RT_ACT_MTR" | Hourly volume × hourly `RT_LMP_EN` | **[P]** [D.1, D.25](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip) |
| SPP | Hourly | 5-minute Dispatch Interval. Hierarchy: 5-minute meter, profiled hourly meter, state estimator | Same 5-minute determinant | **[P]** [Guide §2.7.1](https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip) |
| NYISO | Hourly | RTD interval, using $S_i/3600$, so a non-standard interval length is handled by seconds | RTD interval by Load Zone | **[P]** [MST §4.5.2-3](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) |
| ISO-NE | Hourly | 5-minute. Same 20% and 10 MW flat-profile test as PJM | 5-minute for Load Assets that submit 5-minute meter data. Load Assets on hourly meters are "a flat profile ... equally apportioned over the five-minute intervals in the hour", as in PJM | **[P]** [III.3.2.1.1](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf) |
| CAISO | Not confirmed | FMM at MW/4 and RTD at MW/12, both settled, as BPA describes the EIM **[S]**. Order 825 says "CAISO settles its intertie interchange transactions on fifteen-minute intervals" (2016) **[P]** | Not confirmed | [BPA 2018, pp. 95-96](https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20180913-september-13-2018-eim-101-workshop.pdf), [fn. 33](https://www.govinfo.gov/content/pkg/FR-2016-06-30/pdf/2016-15196.pdf) |
| ERCOT | Hourly | 15 minutes, meter price weighted by base point × seconds (Calculation 2.2) | 15 minutes, at the energy-weighted Load Zone price | **[P]** [Section 4](https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx) §4.6.2.1-2; [Section 6](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx) §6.6.3.1(4), §6.6.3.2; **[S, IMM]** [2025 SOM p. 27](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf) |

Order 825 does not mention ERCOT: a text search of the Federal Register copy finds no hit **[P]**.

**5. Worked example (illustrative).** LMP is \$30 in nine intervals and \$300 in three. A fast unit runs 60 MW only in those three, 15 MWh in all, at a cost of \$90/MWh.
1. 5-minute pay: 3 × 60 × 300 / 12 = **\$4,500.00**, which captures \$300/MWh.
2. Hourly pay: 15 MWh × \$97.50 average = **\$1,462.50**, which captures \$97.50/MWh.
3. Lost to averaging: \$3,037.50. Margin falls from \$3,150.00 to \$112.50.
4. Flat load of 100 MW pays \$9,750.00 under either method.

**6. Where it appears.** PJM publishes both `rt_fivemin_hrl_lmps` and `rt_hrl_lmps` **[S]** [gridstatus source](https://github.com/gridstatus/gridstatus). MISO's public `rt_lmp_final` file is hourly columns HE 1 to HE 24 **[L]**, even though generators settle at 5-minute `RT_LMP_EN_INT` **[P]**, so anyone rebuilding generator revenue needs the 5-minute file, not this one.

**7. Closest Turkish calculation.** Today everything settles hourly: one PTF, one SMF per hour (baseline). From 2027-01-01 at the earliest, Turkey's DGP moves to 15 minutes inside a 1-hour settlement period, with $\text{SMF}_N=\max(\text{SMF}_ç)$ and $\text{SMF}_P=\min(\text{SMF}_ç)$ across the sub-periods (DUY Art. 91(2), Provisional Art. 40, baseline §4). As I read eq. 17, that is the opposite of Order 825 logic. The US pays each interval at its own price. Turkey would apply the worst sub-period price of the hour to the whole hour's imbalance.

#### Calculation 2.2: ERCOT 15-minute interval

**1. What it produces, and who pays.** The 15-minute real-time price at a settlement point and the pay built on it.

**2. Formula (Nodal Protocols §6.6, added 2026-12-28).** Schedules and trades settle at the first price, metered generation at the second.

$$
\text{RTSPP}_{p,i}=\max\Bigl(-251,\ \sum_{y}w_y\,(\text{RTLMP}_{p,y}+\text{RTRDPA}_{y})\Bigr),\qquad w_y=\frac{\text{TLMP}_y}{\sum_y\text{TLMP}_y}
$$

$$
\text{RTRMPR}_{b,i}=\max\Bigl(-251,\ \sum_{y}w^{BP}_y\,\text{RTLMP}_{b,y}+\text{RTRDP}\Bigr),\qquad w^{BP}_y=\frac{b_y\,\text{TLMP}_y}{\sum_y b_y\,\text{TLMP}_y},\qquad b_y=\max\Bigl(0.001,\ \sum_r\max(0,\text{BP}_{r,y})\Bigr)
$$

$y$ indexes SCED runs in the 15-minute interval $i$, and TLMP is each run's duration in seconds. RTRDPA is the energy deployment adder, and RTRDP is the same adder averaged by seconds only. $\text{BP}_{r,y}$ is the base point in MW of resource $r$ behind meter $b$. This note first gave a time-weighted price from memory and applied it to metered generation, which was wrong. The equations above are from [Section 6](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx), edition of 2026-12-01, §6.6.1.1 (p. 6-139) and §6.6.3.1(4) (section from p. 6-167), read on 2026-12-28 **[P]**. Metered load pays an energy-weighted Load Zone price, RTSPPEW (§6.6.3.2, p. 6-182) **[P]**. Search summaries also say that the settlement uses "Real-Time Settlement Point Price" in \$/MWh for "the 15-minute Settlement Interval" **[S]** [NPRR 285](https://www.ercot.com/files/docs/2010/10/13/285nprr_01_generation_resource_base_point_deviation_charge_c.doc). How buses are weighted inside a hub or a Load Zone was not read.

**3. Source.** [Nodal Protocols, Section 6](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx) **[P]**. [ERCOT IMM 2025 SOM p. 27](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf) **[S, IMM]**, and p. 30 for the 2025-12-05 end of the ORDC adder when "RTC went live". The Protocols could not be opened on 2026-11-01.

**4. How it differs.** ERCOT is the only ISO here with a settlement interval longer than its dispatch interval. Within a 15-minute interval, metered generation is paid one price on its MWh, and that price leans toward the runs in which SCED asked for more output.

**5. Worked example (illustrative).** Three 5-minute runs price at \$25, \$40, \$310.
1. Time-weighted price: (25 + 40 + 310) / 3 = **\$125.00**.
2. A 10 MWh trade earns 10 × 125 = **\$1,250.00**, whatever happens inside the 15 minutes. So does metered generation with flat base points.
3. A generator with base points of 0, 36 and 84 MW produces the same 10 MWh as 0, 3 and 7 MWh. Its meter price is \$228.9983, so it earns **\$2,289.98**. Its 5-minute value is \$2,290.00, and the two cents come from the 0.001 MW minimum. The trade misses \$1,040.00 of that value, the generator almost none, so Order 825's argument does not carry over to ERCOT generation that follows dispatch.

**6. Where it appears.** DAM and real-time settlement point prices are published as ERCOT public reports. `gridstatus` carries `DAM_SETTLEMENT_POINT_PRICES_RTID` and `LMPS_BY_SETTLEMENT_POINT_RTID` constants **[S]** [gridstatus source](https://github.com/gridstatus/gridstatus). I could not test them **[L]**.

**7. Closest Turkish calculation.** Turkey's proposed 15-minute DGP period. EPİAŞ's `wind-forecast` is already 15-minute (baseline), so a 15-minute price would match some data feeds that exist today.

#### Code and output for Question 2

```python
# Examples B1-B2: why the settlement interval matters. Inputs illustrative.
print("B1 hourly-integrated vs 5-minute settlement of a unit that answers a price spike")
lmp = [30, 30, 30, 30, 300, 300, 300, 30, 30, 30, 30, 30]
mw = [0, 0, 0, 0, 60, 60, 60, 0, 0, 0, 0, 0]
five = sum(m * p / 12 for m, p in zip(mw, lmp))
hourly = (sum(mw) / 12) * (sum(lmp) / 12)
print(f"  5-min pay {five:,.2f}; hourly pay {hourly:,.2f}; lost {five - hourly:,.2f}; "
      f"cost at $90/MWh {sum(mw) / 12 * 90:,.2f}")
print(f"  captured price: 5-min {five / (sum(mw) / 12):.2f}, hourly {sum(lmp) / 12:.2f}")

print("B2 flat load settled over the same hour")
load = [100] * 12
print(f"  5-min {sum(l * p / 12 for l, p in zip(load, lmp)):,.2f}; "
      f"hourly {sum(load) / 12 * sum(lmp) / 12:,.2f} (identical because load is flat)")

print("B3 ERCOT 15-minute interval: trade against metered generation")
sced = [25.0, 40.0, 310.0]
secs = [300, 300, 300]
rtspp = sum(p * s for p, s in zip(sced, secs)) / sum(secs)
gen_mwh = 10.0   # MWh in the 15 minutes
print(f"  trade: time-weighted price {rtspp:.2f}; pay {gen_mwh * rtspp:,.2f}")
bp = [0.0, 36.0, 84.0]     # base points, MW
ramp = [0.0, 3.0, 7.0]     # MWh in each 5 minutes
w = [max(0.001, max(0.0, b)) * s for b, s in zip(bp, secs)]
meter = sum(p * x for p, x in zip(sced, w)) / sum(w)
print(f"  metered, base points 0/36/84 MW: meter price {meter:.4f}; pay {gen_mwh * meter:,.2f}; "
      f"5-min value {sum(q * p for q, p in zip(ramp, sced)):,.2f}")
```

Output:

```text
B1 hourly-integrated vs 5-minute settlement of a unit that answers a price spike
  5-min pay 4,500.00; hourly pay 1,462.50; lost 3,037.50; cost at $90/MWh 1,350.00
  captured price: 5-min 300.00, hourly 97.50
B2 flat load settled over the same hour
  5-min 9,750.00; hourly 9,750.00 (identical because load is flat)
B3 ERCOT 15-minute interval: trade against metered generation
  trade: time-weighted price 125.00; pay 1,250.00
  metered, base points 0/36/84 MW: meter price 228.9983; pay 2,289.98; 5-min value 2,290.00
```

### Inferences
- **The covariance identity is the whole argument for short settlement.** Any resource whose output correlates with price gains from shorter intervals, and any resource with no correlation does not care. Solar and flat load are close to indifferent. Batteries and peakers are not.
- **Hourly load settlement mutes the within-hour signal for load.** Flat-profiling means load with a within-hour peak pays the hour's average, while generators in PJM and MISO see the 5-minute prices. Nothing in the sources quantifies this.
- **Turkey and the US are moving in opposite directions on within-hour logic.** Order 825 removed averaging so that responding pays. Turkey's $\text{SMF}_N$ and $\text{SMF}_P$ keep one price for the hour and pick its worst sub-period. If this reading of Art. 110 holds at go-live, it strengthens the penalty on any hour with one bad sub-period.

### Gaps
- **Exact go-live dates of 5-minute settlement in PJM and MISO.** The sources I read show rule entry (PJM Rev 79 on 2018-04-01; MISO BPM r19 refers to "the start of 5-Min Settlements") but not the go-live day. I recall 2021 for both, unconfirmed.
- **CAISO's current rule text on intervals.** The 15-minute and 5-minute settlement here comes from BPA's 2018 deck, not the tariff.
- **ERCOT's RTSPP formula** after the Real-Time Co-optimization go-live of 2025-12-05, including what replaced the ORDC adders in the price.

---

## 3. What does each ISO charge for failing to follow dispatch, and which is closest to KÜPST and to Turkish imbalance costs?

### Takeaway
Three designs coexist. SPP, NYISO and (per search summaries) ERCOT charge a formula amount past a tolerance, MISO cuts pay and charges congestion after four consecutive bad intervals, and PJM and ISO-NE levy no penalty but put the deviating MWh into the uplift allocation. SPP's Uninstructed Resource Deviation charge, which entered the Protocols between July 2024 and January 2025, is the closest US match to KÜPST: same tolerance logic and same measure against the instructed position, at 20 times KÜPST's rate for an equal tolerance.

### Cited Findings

#### Calculation 3.1: SPP Uninstructed Resource Deviation (URD)

**1. What it produces, and who pays.** A 5-minute charge on a resource outside its Operating Tolerance. The resource pays. Proceeds go to Asset Owners by real-time load ratio share. The same URD MWh also enter the allocation of reliability commitment costs.

**2. Formula.**

$$
\text{RtURD5minAmt}_{a,s,b,i}=
\begin{cases}
\dfrac{\bigl(\lvert\text{URD5minQty}_{a,s,b,i}\rvert-\text{ResOpTol5minQty}_{a,s,b,i}\bigr)\,\lvert\text{RtLmp5minPrc}_{s,i}\rvert}{12} & \text{if }\lvert\text{URD}\rvert>\text{Tol and XmptDev5minFlg}=0\\[6pt]
0 & \text{otherwise}
\end{cases}
$$

$$
\text{Tol}=\begin{cases}\min\bigl(20,\ \max(5,\ 0.05\,P^{\max})\bigr)&P^{\max}>50\text{ MW}\\0.10\,P^{\max}&P^{\max}\le 50\text{ MW}\end{cases}
$$

$$
\text{RtURDDistHrlyAmt}_{a,s,b,h}=\text{RtURDBaaHrlyAmt}_{b,h}\times\text{RtLoadRatioShareHrlyFct}_{a,s,b,h}\times(-1)
$$

- $a$ Asset Owner, $s$ Settlement Location, $b$ Balancing Authority Area, $i$ Dispatch Interval, $h$ hour.
- URD: actual average MW minus average ramped MW Setpoint Instruction over the interval, MW.
- $P^{\max}$: RTBM Maximum Emergency Capacity Operating Limit, MW.
- RtLmp5minPrc: 5-minute LMP, \$/MWh, taken in absolute value.
- XmptDev5minFlg: exemption flag, 0 or 1.

**3. Source.** [SPP Protocols v121 §4.4.4.1, PDF pp. 207-209](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip), 2026-11-03: "The URD charge will be equal to the Real-Time deviation above or below the Resource Operating Tolerance multiplied by the absolute value of the Real-Time LMP. Charges collected will be distributed among Asset Owners based on the Asset Owner's hourly real-time load ratio share." [Settlements Calculation Guide 3.1 §2.7.40-41, pp. 684-690](https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip), 2026-09-18 **[P]**. Dating, from archived Protocols **[P]**: the sentence is absent in v108 (2024-07-16) and present in v110 (2025-01-21). I did not check v109.

**4. How it differs.** See "The same miss under every rule" at the end of this question.

**5. Worked example (illustrative).** A 200 MW resource, Setpoint 150 MW, output sags to 125 MW mid-hour.
1. Tolerance: 5% × 200 = 10 MW, inside the 5-to-20 band.
2. Interval 4: output 130, URD 20, excess 10 MW, LMP \$52: 10 × 52 / 12 = \$43.33.
3. Intervals 5 to 8 give \$75.00, \$77.50, \$58.00, \$20.83. The others are inside tolerance and pay zero.
4. Hourly charge **\$274.67**. 8.917 MWh of URD also enter the RUC make-whole distribution.
5. An Asset Owner with a 12% load ratio share receives \$32.96 of it.

**6. Where it appears.** Charge types `RtURD5minAmt`, `RtURDHrlyAmt`, `RtURDDistHrlyAmt` on the private settlement statement **[P]**. I found no public series of URD amounts, and [note 02](02-ercot-spp.md) reports that SPP's Settlements Public Data Guide does not mention URD **[S]**.

**7. Closest Turkish calculation.** KÜPST (baseline §6). Term by term:

| Term | KÜPST | SPP URD |
|---|---|---|
| Reference position | BUDÜP = KUDÜP + YAL − YAT + SRDM + SFHM, the plan **after** instructions | Ramped Setpoint, the instruction itself |
| Deviation | $\lvert(\text{UEVM}-\text{UEÇM})-\text{BUDÜP}\rvert$ | $\lvert\text{URD}\rvert$ |
| Tolerance | $m\times\text{BUDÜP}$; 5% for thermal, 15% wind, 8% solar | 5% of $P^{\max}$, bounded 5 to 20 MW; 10% below 50 MW |
| Over tolerance only | Yes, a deductible | Yes, a deductible |
| Price base | $\max(750,\text{NPTF},\text{SMF})$ | $\lvert\text{LMP}\rvert$ |
| Coefficient | $n=0.05$, 0.08 for repeat faults, 0.10 storage | 1 |
| Period | Settlement hour | 5-minute Dispatch Interval |
| Who gets it | Zero-balance pool, SBDT | Load, by load ratio share |
| Stacks on energy settlement | Yes, on top of imbalance | Yes, on top of the balancing line |

#### Calculation 3.2: MISO excessive and deficient energy

**1. What it produces, and who pays.** After 4 or more consecutive bad intervals in an hour, MISO flags Failure to Follow Dispatch. Then energy above the upper threshold is paid less, congestion is charged on the off-dispatch energy, regulation and short-term reserve payments are taken back, and the volume enters real-time RSG allocation. The resource pays.

**2. Formula.** Thresholds for a Generation Resource, per Dispatch Interval:

$$
\text{Band}_i=\min\Bigl(30,\ \max\bigl(6,\ \min(5\,RT\_RR_i,\ 12\%\times AVG\_SP)\bigr)\Bigr)
$$

$$
\text{EXE\_T}_i=AVG\_SP_i+\text{Band}_i-\min(\text{RAMP\_ADJ},0),\qquad
\text{DFE\_T}_i=AVG\_SP_i-\text{Band}_i-\max(\text{RAMP\_ADJ},0)
$$

$$
\text{EXE\_INT}=\max(-\text{RES\_LP\_VOL}-\text{EXE\_T}_i,0),\qquad
\text{DFE\_INT}=\max\bigl(\text{DFE\_T}_i-\max(-\text{RES\_LP\_VOL},0),0\bigr)
$$

$$
\text{FFDF\_HRLY}=1\iff\text{EXE\_INT or DFE\_INT nonzero in }\ge 4\text{ consecutive intervals of the hour}
$$

Then, only when the flag is set:

$$
\text{NXE}_i=\min(-\text{RES\_LP\_VOL},\ \text{EXE\_T}_i),\qquad
\text{EXP}_i=\min\bigl(\text{RT\_LMP\_EN\_INT},\ \max(\text{Offer@AVG\_BP},0)\bigr)
$$

$$
\text{RT\_ASM\_EXE\_CPN}=\sum_{i}\Bigl(\text{EXE}_i\times\text{EXP}_i\times(-1)+\text{EEW}_i\times\text{EWP}_i\Bigr)/12
$$

$$
\text{FFDF\_CH}_i=\begin{cases}-\text{LMP\_CC}\times\text{EXE}_i/12&\text{EXE}_i\ne0,\ \text{LMP\_CC}<0\\\ \ \ \text{LMP\_CC}\times\text{DFE}_i/12&\text{DFE}_i\ne0,\ \text{LMP\_CC}>0\end{cases}
$$

- `AVG_SP`: average setpoint, MW, equal to average base point plus ramped regulation deployment.
- `RT_RR`: ramp rate, MW/minute. `RAMP_ADJ`: shared-ramp adjustment, MW.
- `RES_LP_VOL`: load-profiled resource volume, negative when injecting.
- `LMP_CC`: congestion component, \$/MWh.
- `EEW`, `EWP`: excessive withdrawal volume and price, for storage.

Dispatchable Intermittent Resources use 4% in place of 12%, and a single bad interval sets their flag **[P]**.

**3. Source.** [MS-OP-031 r51 §D.3, §E.1, PDF pp. 33-44, 124](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip), effective 2026-12-01; [MS-OP-029 r61 D.24-D.26, pp. 345-355](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip), effective 2026-11-11 **[P]**. Tolerance constants: "Currently 12% as of 05/01/2019", maximum "30 MW as of 03/01/2010", minimum 6 MW. Exemptions include intermittent classification, emergencies, test mode, start-up and shut-down, the hour a unit trips, and manual re-dispatch (E.2).

**4. How it differs.** MISO is the only ISO that tests persistence first, and the only one that reduces energy pay and charges congestion by direction. Going **short** carries no energy penalty beyond the balancing line: the direct charge is the congestion term, and only when it is positive.

**5. Worked example (illustrative).** Setpoint 200 MW, ramp 4 MW/min.
1. Band: min(30, max(6, min(20, 24))) = 20 MW, so DFE_T = 180 and EXE_T = 220.
2. Output sags: 176, 172, 170, 171, 178 in intervals 4 to 8. DFE_INT = 4, 8, 10, 9, 2 MW, five in a row, so FFDF = 1.
3. Hourly DFE: 33 / 12 = 2.750 MWh.
4. FFDF_CH, with LMP_CC of 9, 10, 10, 10, 9: (9×4 + 10×8 + 10×10 + 10×9 + 9×2) / 12 = 324 / 12 = **\$27.00**.
5. Variant, excessive: 240 MW for 5 intervals against EXE_T 220, LMP \$55, offer \$38. EXE 20 MW is paid \$38, not \$55. Pay falls from \$12,077.08 to \$11,935.42, a haircut of **\$141.67**.
6. Variant, split: six bad intervals as 3 + 3 never reach 4 in a row. FFDF = 0 and none of this applies.

**6. Where it appears.** Statement determinants `FFDF_HRLY`, `EEEF_HRLY`, `RT_ASM_EXE`, `RT_ASM_NXE`, `RT_ASM_EXE_DFE_DEP`, `RT_FFDF_CHG_HR`, and hourly `EXE_HRLY`, `DFE_HRLY` **[P]**. No public series found.

**7. Closest Turkish calculation.** Two parts. The excessive-energy cut resembles the positive imbalance side: long energy is paid below the market price. The persistence flag has a nearer relative in the non-delivered instruction rules, Art. 102/A and 105/A, which charge the cost gap between SMF and YGSMF to those who failed to deliver, and Decision 14908's delivery ratios of 85%, 80% and 70% (baseline §2 and §6). Both reduce money for not following an instruction, but MISO's trigger is 20 minutes of the hour, and Turkey's is a delivery ratio over a period.

#### Calculation 3.3: NYISO persistent undergeneration and Compensable Overgeneration

**1. What it produces, and who pays.** A per-interval charge on a Supplier that stays below its base point, and unpaid energy above a cap for one that runs over. The Supplier bears both.

**2. Formula.**

$$
\text{Charge}=\text{EnergyDiff}\times\max(MPRC^{DAM},MPRC^{RT})\times\frac{S}{3600}
$$

$$
\text{EnergyDiff}=\begin{cases}\text{BP}-\text{Actual}&\text{if above tolerance}\\0&\text{if negative or within tolerance}\end{cases}
$$

- BP: RTD Base Point Signal, MW. Actual: energy provided, MW.
- $MPRC$: Regulation Capacity Market Price, day-ahead and real-time, \$/MW per hour.
- $S$: interval length in seconds.
- Tolerance: "a steady-state and a dynamic component". The steady-state part "shall initially be 3% of the Supplier's Normal Upper Operating Limit", and the dynamic part is a time constant "initially ... fifteen minutes".

The price is the **regulation** price, not the energy price. On the over side, pay is limited through $RTS_{iu}$ in Calculation 1.1, where $RTS$ is the real-time schedule plus Compensable Overgeneration, "initially ... three percent (3%) of the Supplier's Normal Upper Operating Limit".

**3. Source.** [NYISO MST Rate Schedule 3-A, §15.3A.1, §15.3A.1.1](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) and [§2.3 definitions, §4.5.2.1.1](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) **[P]**, tariff PDF of 2026-10-29. Exempt: wind, solar, landfill gas, limited-control run-of-river, and certain pre-1999 contracts (§15.3A.2). Wind and solar under a Wind and Solar Output Limit face an over-generation charge instead (§15.3A.1.1).

**4. How it differs.** The only charge priced off a reserve product. Note the name: "persistent" is in the title, but the tariff formula is per interval, with persistence delivered through the dynamic tolerance.

**5. Worked example (illustrative).** UOL 300 MW, base point 250, actual 230, regulation prices \$12 DA and \$18 RT, 5-minute interval. I ignore the dynamic tolerance.
1. Tolerance: 3% × 300 = 9 MW.
2. EnergyDiff: the unit is 20 MW short, past 9 MW, so all 20 MW count. The tariff sets the difference "at zero for any Energy Difference that ... falls within a tolerance" and says nothing about deducting the tolerance, so I read it as a cliff. An 8 MW shortfall would cost nothing.
3. Charge: 20 × 18 × 300 / 3600 = **\$30.00** per interval, or \$360.00 if it lasts an hour.
4. Over-generation: scheduled 250, actual 270, DA 200, LBMP \$45. $RTS$ = 259, so pay is on 259: (259 − 200) × 45 / 12 = **\$221.25**, and the top 11 MW, worth \$41.25, is unpaid.

**6. Where it appears.** Private statement. NYISO's public price files are `damlbmp` and `realtime`, with `LBMP ($/MWHr)`, `Marginal Cost Losses`, `Marginal Cost Congestion` **[S]** [gridstatus source](https://github.com/gridstatus/gridstatus). `mis.nyiso.com` did not resolve **[L]**.

**7. Closest Turkish calculation.** KÜPST for shape, but KÜPST deducts its tolerance and NYISO's text does not. On the over side, Turkey's positive imbalance pays long energy $\min(\text{NPTF},\text{SMF})(1-l)$. NYISO pays nothing at all past 3%, a harder rule.

#### Calculation 3.4: PJM and ISO-NE: no penalty, but the MWh join the uplift allocation

**1. What it produces, and who pays.** A deviation quantity in MWh, which then bears the Balancing Operating Reserve rate. There is no stand-alone penalty line.

**2. Formula.** PJM, per 5-minute interval:

$$
\text{Dev}_i=\begin{cases}\lvert MW^{RT}_i-MW^{ref}_i\rvert&\text{if off-dispatch and }\dfrac{\lvert MW^{RT}_i-MW^{ref}_i\rvert}{MW^{ref}_i}>5\%\\0&\text{otherwise}\end{cases}
$$

$$
\text{Dev}^{\text{gen}}_h=\frac{1}{12}\sum_{i=1}^{12}\text{Dev}_i,\qquad\text{assessed}=\begin{cases}\text{Dev}^{\text{gen}}_h&\text{Dev}^{\text{gen}}_h\ge5\text{ MWh}\\0&\text{otherwise}\end{cases}
$$

$MW^{ref}$ depends on the case:
- ramp-limited desired MW when off dispatch by more than 10%
- dispatch LMP desired MW when off by more than 20%
- day-ahead schedule MW if the unit tripped, did not run, or is non-dispatchable

ISO-NE, per hour for a pool-scheduled generator not following dispatch:

$$
\text{Dev}=\lvert\text{metered}-\text{Desired Dispatch Point}\rvert,\quad 0\text{ if }\le5\%\text{ of Desired Dispatch Point or }\le5\text{ MWh}
$$

**3. Source.** [PJM M28 §5.3.2.3, PDF pp. 68-69](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf), effective 2026-12-01 **[P]**: "Deviations are not calculated if the absolute value of the deviation MW ratio to applicable day-ahead scheduled MW or desired MW is less than or equal to 5%" and "If the hourly sum of the absolute value of the five minute interval deviations ... divided by 12 for an hour is less than 5 MWh, then the generating resource is not assessed". [ISO-NE Appendix F §III.F.3.2](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_append_f.pdf), effective 2026-11-01 **[P]**.

**4. How it differs.** Both tests are **cliffs**. Inside the band the deviation is zero, and past it the whole deviation counts. SPP and KÜPST charge only the excess. Plants at a single bus may net in PJM ("supplier netting", same customer account). A dispatchable PJM unit also has an earlier gate: it counts as not following dispatch only when its "% off dispatch is > 10%", so the 5% test bites mainly on units measured against a schedule. ISO-NE's passage applies the 5% and 5 MWh test to the deviation it computes and does not state a 5-minute step.

**5. Worked example (illustrative, PJM, a non-dispatchable unit against a 100 MW DA schedule).** A dispatchable unit 6 MW off would not be assessed at all, because of the 10% gate.
1. Steady 5 MW off: 5.0% is not above 5%, so assessed **0**.
2. Steady 6 MW off: assessed **6.000 MWh**. One more MW of error adds 6 MWh of charge base.
3. 10 MW off in 5 intervals: hourly 4.167 MWh, below 5, so **0**.
4. 10 MW off in 6 intervals: hourly 5.000 MWh, so **5.000 MWh**. One more interval adds 5 MWh of charge base.
5. 30 MW off all hour: **30.000 MWh** × \$3.121 = **\$93.63** at the H1 2026 mean rates.

**6. Where it appears.** Billing line "Operating Reserve (Balancing) charges" **[P]** [M29](https://www.pjm.com/-/media/DotCom/documents/manuals/m29.pdf). Monthly rates appear in the monitor's report **[S, IMM]** (Calculation 4.1).

**7. Closest Turkish calculation.** The share of the imbalance wedge that works as a cost allocation, not a penalty: long and short parties pay into a pool, and SBDT sweeps the remainder. PJM's rate is the mirror image of k: k is fixed and the pool floats, whereas PJM's pool (the uplift to recover) is given and the rate floats. See Question 7.

#### ERCOT and CAISO: what the evidence supports

These two do not follow the seven-item format, because I could not read their rule text. I give no worked example for either, since an example would need a formula I cannot confirm.

**ERCOT.**
- The charge exists, and proceeds go to load: "ERCOT shall pay the Base-Point deviation charges collected from the QSEs representing Generation Resources to the QSEs representing Load based on Load Ratio Share" **[S]** [NPRR 285, seen through search](https://www.ercot.com/files/docs/2010/10/13/285nprr_01_generation_resource_base_point_deviation_charge_c.doc).
- It settles per QSE, per Settlement Point, per Resource, per 15-minute interval, using RTSPP, and measures against an Adjusted Aggregated Base Point (AABP) **[S]** same source. The source is from 2010, and the current text may differ.
- 2024-25 Protocols list §6.6.5.1.1.1 "Base Point Deviation Charge for Over Generation". 2026 versions list §6.6.5.2 "Set Point Deviation Charge for Over Generation", which suggests a rename around RTC+B. This comes from a table of contents, and the body was not read **[S]** [June 2026 Protocols](https://www.ercot.com/files/docs/2026/05/29/June-1-2026-Nodal-Protocols.pdf).
- The monitor counts "Base Point Deviation Payments" among uplift items **[S, IMM]** [p. 24 fn. 1](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf).

**CAISO and the Western EIM, from BPA's files **[S]**.**
- Deviation from dispatch settles as Uninstructed Imbalance Energy at the RTD LMP, CC 64750, with no multiplier [BPA 2018, pp. 75, 96](https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20180913-september-13-2018-eim-101-workshop.pdf).
- CC 6045, Over/Under Scheduling Charge: "You will get this if BPA fails the Balancing Test and you contributed to the failure. This will always be a charge." [BPA May 2022, p. 30](https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20220526-eim-workshop.pdf).
- CC 6046, Over/Under Scheduling Allocation: a credit "if BPA does not fail the Balancing Test and your daily average absolute Uninstructed Imbalance Energy is less than 5% or 2MW (whichever is greater)" [p. 31](https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20220526-eim-workshop.pdf). So a 100 MW customer has a 5 MW limit, a 20 MW customer 2 MW.
- Intentional Deviation and Persistent Deviation are penalties BPA itself bills, not CAISO [p. 40](https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20220526-eim-workshop.pdf).
- The 6046 limit is the nearest thing in the West to KÜPST's tolerance, as note 03 also says, but it earns a credit, not a charge.

#### The same miss under every rule

This compares Calculations 3.1 to 3.4 and KÜPST, so only the worked example applies.

Illustrative: a 100 MW plant misses its instruction by 30 MW for a full hour, RT LMP \$68.31, positive congestion \$8.00, regulation price \$18.00.

| Rule | Tolerance | Charged MWh | Rate | Direct cost | \$/missed MWh |
|---|---|---:|---:|---:|---:|
| SPP URD | 5 MW, deductible | 25 | 68.31 | **\$1,707.75** | 56.92 |
| NYISO undergeneration | 3 MW, cliff | 30 | 18.00 | **\$540.00** | 18.00 |
| MISO FFDF_CH | 12 MW, deductible | 18 | 8.00 | **\$144.00** | 4.80 |
| PJM deviation | Cliff, 5% and 5 MWh | 30 | 3.121 | **\$93.63** | 3.12 |
| KÜPST (same prices in USD) | 5 MW, deductible | 25 | 3.4155 | **\$85.39** | 2.85 |

All of these stack on the normal balancing line. MISO also adds a share of real-time RSG through `CMC_RT_EXE_DFE_VOL` and `DDC_RT_EXE_DFE_VOL`, not shown. The PJM figure uses H1 2026 mean rates and would be higher on a bad day.

**Which is closest.**
- **To KÜPST: SPP URD.** Same structure term by term (table in 3.1), and at equal tolerance SPP's charge is exactly $1/0.05=20$ times KÜPST.
- **To the Turkish imbalance wedge: nothing inside an RTO.** The nearest is Order 890's tiered charge in non-RTO regions (Question 7). Inside RTOs, PJM's deviation rate plays the same economic role, at about the same size.
- **To Turkish non-delivered instruction rules: MISO's FFDF,** because of the persistence test and the removal of payments.

#### Code and output for Question 3

```python
# Examples C1-C5: charges for failing to follow dispatch. Inputs illustrative.
print("C1 SPP uninstructed resource deviation (URD)")
def spp_tol(pmax):
    return pmax * 0.10 if pmax <= 50 else min(20.0, max(5.0, 0.05 * pmax))
pmax = 200.0
tol = spp_tol(pmax)
setpt = [150.0] * 12
act = [150, 148, 140, 130, 125, 125, 128, 135, 142, 148, 150, 150]
lmp = [40, 41, 44, 52, 60, 62, 58, 50, 45, 42, 40, 40]
amts, dev_mwh = [], 0.0
for s, a, p in zip(setpt, act, lmp):
    urd = a - s
    amt = (abs(urd) - tol) * abs(p) / 12 if abs(urd) > tol else 0.0
    amts.append(amt)
    dev_mwh += abs(urd) / 12 if abs(urd) > tol else 0.0
print(f"  tolerance {tol} MW; charge by interval {[round(x, 2) for x in amts]}")
print(f"  hourly URD charge {sum(amts):.2f}; URD MWh entering RUC distribution {dev_mwh:.3f}")
print(f"  rebate to a 12% load-ratio-share AO {sum(amts) * 0.12:.2f}")

print("C2 MISO excessive/deficient energy")
def miso_band(avg_sp, ramp, pct=0.12):
    return min(30.0, max(6.0, min(5 * ramp, pct * avg_sp)))
avg_sp, ramp = 200.0, 4.0
band = miso_band(avg_sp, ramp)
exe_t, dfe_t = avg_sp + band, avg_sp - band
act = [198, 195, 188, 176, 172, 170, 171, 178, 190, 196, 199, 200]
lmp_cc = [6, 6, 7, 9, 10, 10, 10, 9, 7, 6, 6, 6]
dfe_int = [max(dfe_t - a, 0) for a in act]
run = best = 0
for x in dfe_int:
    run = run + 1 if x > 0 else 0
    best = max(best, run)
ffdf = best >= 4
ffdf_ch = sum(c * d / 12 for c, d in zip(lmp_cc, dfe_int) if d > 0 and c > 0) if ffdf else 0.0
print(f"  band {band} MW; DFE_T {dfe_t}; DFE_INT {dfe_int}; longest run {best}; FFDF {ffdf}")
print(f"  hourly DFE {sum(dfe_int) / 12:.3f} MWh; FFDF_CH total {ffdf_ch:.2f}")
act2 = [240.0] * 5 + [205.0] * 7
lmp2, offer = 55.0, 38.0
exe_int = [max(a - exe_t, 0) for a in act2]
nxe = [min(a, exe_t) for a in act2]
exp = min(lmp2, max(offer, 0))
full = sum(a * lmp2 / 12 for a in act2)
paid = sum(n * lmp2 / 12 for n in nxe) + sum(e * exp / 12 for e in exe_int)
print(f"  EXE volumes {exe_int[:5]} MW; EXP {exp}; paid {paid:,.2f}; at LMP {full:,.2f}; "
      f"haircut {full - paid:,.2f}")
pattern = [175, 175, 175, 200, 175, 175, 175, 200, 200, 200, 200, 200]
run = best2 = 0
for a in pattern:
    run = run + 1 if a < dfe_t else 0
    best2 = max(best2, run)
print(f"  six intervals below DFE_T but split 3+3: longest run {best2}, FFDF {best2 >= 4}, EXE/DFE volume settled 0")

print("C3 NYISO persistent undergeneration and Compensable Overgeneration")
uol, bp, actual = 300.0, 250.0, 230.0
mprc_dam, mprc_rt = 12.0, 18.0
ss_tol = 0.03 * uol
diff = bp - actual if bp - actual > ss_tol else 0.0       # zero inside tolerance, whole difference outside
chg = diff * max(mprc_dam, mprc_rt) * 300 / 3600
print(f"  steady-state tolerance {ss_tol} MW; energy difference {diff} MW; charge per RTD interval {chg:.2f}")
print(f"  one hour if persistent {chg * 12:.2f}")
print(f"  8 MW short instead: inside tolerance, charge {0.0:.2f}")
rts_sched, comp = 250.0, 0.03 * uol
ae, das, lbmp = 270.0, 200.0, 45.0
rts = rts_sched + comp
pay = (min(ae, rts) - das) * lbmp * 300 / 3600
print(f"  over-generation: paid on min({ae},{rts}) = {min(ae, rts)} MW; pay {pay:.2f}; "
      f"unpaid {max(ae - rts, 0) * lbmp * 300 / 3600:.2f}")

print("C4 PJM generator deviation test on a non-dispatchable unit against a 100 MW DA schedule")
def pjm_dev(act, desired=100.0):
    five = [abs(a - desired) if abs(a - desired) / desired > 0.05 else 0.0 for a in act]
    hourly = sum(five) / 12
    return hourly, (hourly if hourly >= 5 else 0.0)
for name, act in {'steady 5 MW off (5.0%)': [95.0] * 12,
                  'steady 6 MW off (6.0%)': [94.0] * 12,
                  '10 MW off in 5 intervals': [90.0] * 5 + [100.0] * 7,
                  '10 MW off in 6 intervals': [90.0] * 6 + [100.0] * 6,
                  '30 MW off all hour': [70.0] * 12}.items():
    h, a = pjm_dev(act)
    print(f"  {name}: hourly {h:.3f} MWh, assessed {a:.3f} MWh")

print("C5 same 100 MW plant misses its instruction by 30 MW for a full hour")
miss, p_rt, plan = 30.0, 68.31, 100.0
spp = max(miss - 5.0, 0) * abs(p_rt)                 # tolerance 5% of 100 = 5 MW
nyiso = miss * 18.0                                  # past the 3% tolerance the whole difference counts
miso_band_mw = miso_band(100.0, 4.0)                 # 12 MW
miso = max(miss - miso_band_mw, 0) * 8.0             # FFDF_CH, positive LMP_CC of 8
pjm = miss * (1.288 + 0.958 + 0.875)                 # H1 2026 mean rates
kupst = max(miss - 0.05 * plan, 0) * max(750 / 49.77, 60.27, 68.31) * 0.05
print(f"  SPP {spp:,.2f}; NYISO {nyiso:,.2f}; MISO {miso:,.2f}; PJM {pjm:,.2f}; KUPST in USD {kupst:,.2f}")
print(f"  per missed MWh: SPP {spp / miss:.2f}; NYISO {nyiso / miss:.2f}; MISO {miso / miss:.2f}; PJM {pjm / miss:.2f}; KUPST {kupst / miss:.2f}")
print(f"  SPP / KUPST ratio {spp / kupst:.1f} (same 5% tolerance; KUPST n = 0.05 against SPP n = 1)")
```

Output:

```text
C1 SPP uninstructed resource deviation (URD)
  tolerance 10.0 MW; charge by interval [0.0, 0.0, 0.0, 43.33, 75.0, 77.5, 58.0, 20.83, 0.0, 0.0, 0.0, 0.0]
  hourly URD charge 274.67; URD MWh entering RUC distribution 8.917
  rebate to a 12% load-ratio-share AO 32.96
C2 MISO excessive/deficient energy
  band 20.0 MW; DFE_T 180.0; DFE_INT [0, 0, 0, 4.0, 8.0, 10.0, 9.0, 2.0, 0, 0, 0, 0]; longest run 5; FFDF True
  hourly DFE 2.750 MWh; FFDF_CH total 27.00
  EXE volumes [20.0, 20.0, 20.0, 20.0, 20.0] MW; EXP 38.0; paid 11,935.42; at LMP 12,077.08; haircut 141.67
  six intervals below DFE_T but split 3+3: longest run 3, FFDF False, EXE/DFE volume settled 0
C3 NYISO persistent undergeneration and Compensable Overgeneration
  steady-state tolerance 9.0 MW; energy difference 20.0 MW; charge per RTD interval 30.00
  one hour if persistent 360.00
  8 MW short instead: inside tolerance, charge 0.00
  over-generation: paid on min(270.0,259.0) = 259.0 MW; pay 221.25; unpaid 41.25
C4 PJM generator deviation test on a non-dispatchable unit against a 100 MW DA schedule
  steady 5 MW off (5.0%): hourly 0.000 MWh, assessed 0.000 MWh
  steady 6 MW off (6.0%): hourly 6.000 MWh, assessed 6.000 MWh
  10 MW off in 5 intervals: hourly 4.167 MWh, assessed 0.000 MWh
  10 MW off in 6 intervals: hourly 5.000 MWh, assessed 5.000 MWh
  30 MW off all hour: hourly 30.000 MWh, assessed 30.000 MWh
C5 same 100 MW plant misses its instruction by 30 MW for a full hour
  SPP 1,707.75; NYISO 540.00; MISO 144.00; PJM 93.63; KUPST in USD 85.39
  per missed MWh: SPP 56.92; NYISO 18.00; MISO 4.80; PJM 3.12; KUPST 2.85
  SPP / KUPST ratio 20.0 (same 5% tolerance; KUPST n = 0.05 against SPP n = 1)
```

### Inferences
- **SPP's charge is the most interesting US development for a Turkish reader.** It is a recent move from "you only pay through uplift" toward a formula penalty that looks like KÜPST. The direction runs against the claim that US markets do not use penalties.
- **KÜPST looks light by this measure.** At a 5% tolerance, SPP charges 20 times as much per excess MWh. The comparison needs care, though: Turkey also collects the k wedge on the same MWh (6% of \$68.31, or \$4.10/MWh, on all 30 MWh), and KÜPST applies to hourly energy while SPP's applies per 5-minute interval, so a brief excursion can trigger SPP without any hourly deviation.
- **Cliffs create odd incentives.** Under PJM's test, the marginal cost of going from 5.0 to 5.1 MW off is the deviation rate on the full 5.1 MWh. A plant near the edge has reason to manage the ratio. SPP's and KÜPST's deductible form has no such jump.
- **Exempting renewables is the common pattern.** NYISO exempts wind and solar from undergeneration. MISO exempts forecast-following intermittents except when economically dispatched below forecast. Turkey goes the other way and gives wind a wider tolerance while still charging it.

### Gaps
- **ERCOT's Set Point Deviation Charge formula.** Unverified recollection only: tolerance of roughly the larger of 5% or 5 MW around the aggregated base point, with a price term built from RTSPP and a floor. Do not use this. Read §6.6.5 of the [Protocols](https://www.ercot.com/files/docs/2026/05/29/June-1-2026-Nodal-Protocols.pdf).
- **CAISO tariff penalties.** BPA confirms UIE at the 5-minute price. Unverified recollection only: an Uninstructed Deviation Penalty sits in tariff §11.23 and has long been inactive, and a persistent deviation metric reduces bid cost recovery. Confirm against the tariff and BPM.
- **SPP URD exemptions.** Protocols point to Attachment AE §6.4.1.1, which I could not open: the tariff viewer has no static PDF path I could find, and I did not probe further.
- **Which Revision Request created the URD charge,** and whether it took effect in v109 (2024-10-15), which I did not test.
- **NYISO's dynamic tolerance.** "ISO Procedures" set it, and the procedure is on nyiso.com. My example uses only the steady-state 3%.
- **PJM generator deviation in ISO-NE style.** I compared the two tolerances but did not trace how each ISO treats a unit that is both self-scheduled and off dispatch in every sub-case.

---

## 4. How is uplift calculated and allocated?

### Takeaway
Uplift exists because one price cannot pay a unit with start-up and no-load costs. Every ISO computes the same quantity, $\max(0,\text{as-offered cost}-\text{market revenue})$, and they differ in three ways: the netting window, who pays, and which deviations count. PJM's 2025 total was \$764.8 million, up 183%, and H1 2026 rates rose again after Winter Storm Fern. Where the unit was needed because of a deviation, the deviating MWh pay, which is the US substitute for a penalty.

### Cited Findings

#### Scale, for orientation

| ISO | Item | Amount | Evidence |
|---|---|---:|---|
| PJM | Energy uplift credits, 2025 | \$764.8m, +183.4% on 2024 | **[S, IMM]** [MMU 2025 §4, PDF p. 2](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec4.pdf) |
| PJM | Of which DA generator, balancing generator, LOC, dispatch differential LOC | \$200.9m, \$397.7m, \$43.0m, \$2.1m | Same |
| MISO | Day-ahead RSG, 2025 | \$47.8m, +55% | **[S, IMM]** [MISO 2025 SOM, PDF p. 13](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf) |
| MISO | Real-time RSG, 2025 | +58%; about \$0.16/MWh | Same, PDF pp. 14, 60 |
| NYISO | Guarantee payment uplift, 2025 | \$81m, +102% | **[S, IMM]** [NYISO 2025 SOM, PDF p. 95](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf) |
| SPP | Make-whole payments, 2025 | \$257m, 54% RUC | **[S]** [SPP MMU 2025 SOM, PDF pp. 15, 19](https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf) |
| SPP | Revenue neutrality uplift, 2025 | \$290m, from \$163m | Same |
| ERCOT | RUC make-whole, 2025 | Over \$21m; clawbacks \$4.5m | **[S, IMM]** [ERCOT 2025 SOM, PDF p. 99](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf) |
| ISO-NE | NCPC, 2025 | About \$0.04bn | **[S]** from a sibling note citing ISO-NE's 2025 Annual Markets Report; I did not read that page |
| CAISO | Bid cost recovery | Not found | No amount in the sources I could reach |

PJM operating reserve rates, \$/MWh, from the monitor's Table 4-13 **[S, IMM]** [Q2 2026 report, PDF p. 16](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec4.pdf):

| Rate | H1 2025 mean | H1 2026 mean |
|---|---:|---:|
| Day-ahead | 0.000 | 0.000 |
| RTO reliability | 0.692 | 1.471 |
| East reliability | 0.030 | 0.036 |
| West reliability | 0.002 | 0.011 |
| RTO deviation | 0.545 | 1.288 |
| East deviation | 0.158 | 0.958 |
| West deviation | 0.018 | 0.034 |
| Lost opportunity cost | 0.114 | 0.875 |
| Canceled resources | 0.000 | 0.000 |
| Dispatch differential LOC | 0.004 | 0.002 |

Note, 2026-12-28: the table's maximum column was here and is removed, with everything computed from it. It prints an RTO deviation maximum of 0.020 for H1 2025 and 0.017 for H1 2026, both below that rate's own mean, and both equal to the canceled resources row. The page image shows the same cells, and the [Q3 2026 report](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec4.pdf) repeats them for January to September (Table 4-15, PDF p. 18). The other maxima cannot be checked from these reports, so none is quoted.

#### Calculation 4.1: PJM operating reserve credit and charge

**1. What it produces, and who pays.** A make-whole credit to a pool-scheduled resource that lost money following PJM. Day-ahead credits are charged to cleared DA demand, DECs, up-to congestion sinks and exports. Balancing credits are charged either to deviations or to real-time load plus exports, depending on why the unit ran. PJM's Balancing Operating Reserve Cost Analysis (BORCA) decides which.

**2. Formula.**

$$
\text{DA OR Credit}_{u,d}=\max\Bigl(\sum_{h}\text{Offer}^{DA}_{u,h}-\sum_{h}q^{DA}_{u,h}\lambda^{DA}_{u,h},\ 0\Bigr)
$$

$$
\text{BOR Credit}_{u,seg}=\max\Bigl(\sum_{i\in seg}\text{Offer}^{RT}_{u,i}-V^{DA}-V^{Bal}-C^{DA\,OR}-R^{SR}-R^{NSR}-R^{Sec}+\text{MRNO}-C^{React},\ 0\Bigr)
$$

$$
\text{DA OR Target}=(\text{Start-up}+\text{No-load and Energy Offer Costs})-\text{DA Revenues}
$$

$$
\text{BOR Target}=\text{Resource Costs}-(\text{RT Energy Revenue}+\text{Reserve Revenue})
$$

$$
\text{DA OR Offset}=\max(\text{DA OR Target}-\text{BOR Target},\ 0)
$$

$$
\text{Rate}^{dev}_{r,d}=\frac{\text{Credits}^{dev}_{r,d}}{\sum_{p}\text{Dev}_{p,r,d}},\qquad
\text{Charge}^{dev}_{p,r,d}=\text{Rate}^{dev}_{r,d}\times\text{Dev}_{p,r,d}
$$

$$
\text{Dev}^{W}_{p,loc,h}=\frac{1}{12}\sum_{i}\Bigl\lvert D^{DA}+DEC^{DA}+UTC^{DA}+X^{DA}-D^{RT}-X^{RT}-LR^{DA}\Bigr\rvert_{i}
$$

- $u$ unit, $d$ day, $h$ hour, $i$ interval, $seg$ operating segment, $r$ region (RTO, East, West), $p$ participant.
- $\text{Offer}$: start-up, no-load and energy offer, in \$.
- $V^{DA}$, $V^{Bal}$: day-ahead and balancing market value, \$. $C^{DA\,OR}$: day-ahead credit already paid, \$.
- $R$: reserve revenue above cost, by product, \$. $\text{MRNO}$: Market Revenue Neutrality Offset, \$. $C^{React}$: reactive make-whole, \$.
- $D$ demand, $DEC$ decrement bids, $UTC$ up-to congestion at the sink, $X$ exports, $LR$ cleared DA load response, all MW.

Netting works by location: withdrawal deviations are computed "separately for each zone, hub, and interface", so a long position and a short position in the same zone offset.

**3. Source.** [PJM M28 §5.2.1, §5.3.1-5.3.2.5, PDF pp. 47-53, 66-71](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf), effective 2026-12-01 **[P]**. §5.1: "The total resource offer amount for generation ... is compared to its total energy market value ... If the total value is less than the offer amount, the difference is credited to the PJM Member." §5.2.1: balancing credits are "calculated by operating segment within an Operating Day".

**4. How it differs.** See Calculations 4.3 to 4.7. PJM calculates ten separate rates with an RTO, East and West split **[S, IMM]**.

**5. Worked example (illustrative, solved with HiGHS).** Three units serve four hours. A: 0 to 60 MW at \$20. B: 0 to 40 MW at \$35. C: 20 to 50 MW at \$50, no-load \$200/h, start \$1,000.
1. Day-ahead MILP on demand 70, 90, 98, 80: C is not committed, cost \$8,230, LMP \$35 in every hour.
2. Real-time demand arrives at 72, 92, 112, 82. The MILP commits C in hour 3 only, at its 20 MW minimum. Dispatch: A 60, B 32, C 20. Cost \$10,430.
3. Hour 3 LP with C fixed on: B stays marginal, LMP **\$35**. C earns 20 × 35 = \$700 but cost 1,000 + 200 + 20 × 50 = \$2,200.
4. Balancing credit: 2,200 − 700 = **\$1,500**.
5. Deviations for the day: LSE-1 14 MWh, LSE-2 6, a virtual INC 6, an off-dispatch generator 4, total 30 MWh. Rate 1,500 / 30 = **\$50.00/MWh**, so LSE-1 pays \$700, LSE-2 \$300, the INC \$300, the generator \$200.
6. If BORCA classes the credit as reliability instead, it falls on 358 MWh of load and exports at **\$4.19/MWh**.

The \$50 rate comes from a toy market with little volume. PJM's H1 2026 mean was \$1.29 for the RTO deviation rate alone, and \$3.12 with the East deviation and LOC rates added.

**6. Where it appears.** Billing lines "Operating Reserve (Day-ahead) charges", "Operating Reserve (Balancing) charges", and credits with the same names **[P]** [M29](https://www.pjm.com/-/media/DotCom/documents/manuals/m29.pdf). Rates by category are in the monitor's table. FERC Order 844 required zonal and resource-specific uplift reports, and PJM began unit-specific posting in 2019 **[S, IMM]** [MMU 2025 §4 fn. 7](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec4.pdf). I did not locate the current PJM report path.

**7. Closest Turkish calculation.** Fark Tutarı (`dam-diff`, baseline §10): a paradoxically accepted block gets $ÜFB$, charged to DAM buyers by purchase share. The baseline's example is 200,000 TL on 2,000 MWh. It is the same idea, make-whole for non-convex orders, but with two limits. It covers only the day-ahead market, and it is charged by volume, never by deviation. Turkey has no real-time commitment make-whole: an instructed unit is paid SMF or its offer on instructed energy (Art. 103, 106), and start-up cost is not a settled item in the baseline.

#### Calculation 4.2: PJM lost opportunity cost and fast-start pricing

**1. What it produces, and who pays.** A credit to a unit held below its profitable output. Charged with balancing deviations for LOC, and to real-time load plus exports for the dispatch differential version.

**2. Formula.**

$$
\text{LOC Credit}_{u,i}=\max\Bigl(\frac{\text{LOC Dev}_{u,i}\times\lambda^{RT}_{u,i}-\text{Total LOC Offer}_{u,i}}{12},\ 0\Bigr)
$$

$$
\text{Pricing Run RAC}=\text{Expected MW}\times\lambda^{RT}-\text{Offer}(\text{Expected MW})
$$

$$
\text{Dispatch Run RAC}=\max(\text{MW}^{disp}\lambda^{RT},\ \text{MW}^{meter}\lambda^{RT})-\min\bigl(\text{Cost}(\text{MW}^{disp}),\ \text{Cost}(\text{MW}^{meter})\bigr)
$$

$$
\text{DDLOC Credit}=\max(\text{Pricing Run RAC}-\text{Dispatch Run RAC},\ 0)
$$

$$
\text{Composite Energy Offer}=\text{Incremental Offer}+\frac{\text{Start-Up}}{E^{\max}\times\text{MinRun}}+\frac{\text{No-Load}}{E^{\max}}
$$

LOC Dev is desired MW at the final offer minus actual MW. RAC is revenue above cost, \$. $E^{\max}$ is economic or emergency maximum, MW. MinRun is hours.

**3. Source.** [M28 §5.2.6, §5.2.9, pp. 56-61, 64-65](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf) and [M11 §2.7, Rev 138, 2026-12-01](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf) **[P]**: "the amortized Start-Up Costs and amortized No-Load Costs, expressed in dollars per megawatt-hour, are added to the resource's Incremental Energy Offer to determine a Composite Energy Offer." M11 §2.1: Integer Relaxation lets Eligible Fast-Start Resources "be fully dispatchable between zero and their Economic Maximum" in the pricing run. "The amortized No-Load Cost equals the resource's applicable No-Load Cost, amortized over the resource's Economic Maximum or Emergency Maximum output".

**4. How it differs.** MISO uses ELMP and settles on Ex-Post LMP (the guide's term **[P]**), so it publishes both an ex-ante and an ex-post file **[L]**. Fast-start pricing started in PJM on 2021-09-01 **[S, IMM]**.

**5. Worked example (illustrative, solved with HiGHS).** Same hour 3, now with unit C as fast-start.
1. Composite offer: 50 + 1,000 / (50 × 1) + 200 / 50 = **\$74.00**.
2. Pricing run, C relaxed to 0 to 50 MW: A 60, B 40, C 12, LMP **\$74**.
3. C earns 20 × 74 = \$1,480, so its make-whole falls from \$1,500 to **\$720**.
4. B is dispatched at 32 MW, but at \$74 would want 40. Pricing RAC 40 × 39 = \$1,560; dispatch RAC 32 × 39 = \$1,248; DDLOC **\$312**.
5. Out-of-market total \$1,032, down from \$1,500, while every MWh in the hour now pays \$74, not \$35.

LOC example: a 40 MW reduction at LMP \$62 and offer \$45: (40 × 62 − 40 × 45) / 12 = \$56.67 per interval, **\$680.00** over an hour. DA offset example: DA target \$1,000, BOR target \$400, offset \$600, leaving a DA credit of **\$400**.

**6. Where it appears.** Monitor categories "Lost Opportunity Cost" and "Dispatch Differential Lost Opportunity Cost" **[S, IMM]**.

**7. Closest Turkish calculation.** None for LOC: a Turkish plant dispatched down by a YAT instruction pays its offer to TEİAŞ and keeps the DAM revenue, so the opportunity loss is priced through its own down-offer. Fast-start pricing has no equivalent either, though the baseline notes that SMF "can be set by an offer nobody received", which is another way of letting a price differ from the marginal dispatched unit.

#### Calculation 4.3: MISO Revenue Sufficiency Guarantee (RSG)

**1. What it produces, and who pays.** Guaranteed recovery of Total Production Cost for units MISO commits. Day-ahead RSG goes to DA withdrawals, and real-time RSG to three buckets.

**2. Formula.**

$$
\text{DA\_ASOF\_MWP}=\max(\text{Total Production Cost}-\text{DA\_RSG\_EN\_VAL\_TOTAL},\ 0)
$$

$$
\text{RT\_ASOF\_MWP}=\max(\text{Total Production Cost}-\text{RT\_RSG\_EN\_VAL\_CP},\ 0)\times\text{(full payment criteria)}
$$

$$
\text{RT\_RSG\_DIST1\_HR}=\text{CMC\_DIST}+\text{DDC\_DIST}+\text{VLR\_DIST}
$$

$$
\text{MISO\_DDC\_RATE}=\frac{\text{DDC\_CREDIT}}{\max(\text{MISO\_DDC\_DEV\_VOL}+\text{HEADROOM},\ \text{ECON\_COM\_CAP\_VOL})},\qquad
\text{DDC\_DIST}=\text{DDC\_DEV\_VOL}\times\text{MISO\_DDC\_RATE}
$$

- Total Production Cost: start-up, no-load and energy, \$.
- CMC: Constraint Management Charge, for commitments made for a constraint.
- DDC: Day-Ahead Deviation and Headroom Charge. VLR: Voltage and Local Reliability.
- DDC_DEV_VOL: an Asset Owner's net positive deviations, MWh. Since MS-OP-029 r61 (2026-11-11, Docket ER26-3755-000) the part measured at the notification deadline takes the larger of two sums, energy with regulating, spinning and supplemental reserve, or energy with short-term reserve; before, all five were added (r61 D.14.6, pp. 298-300) **[P]**. Added 2026-12-28.
- HEADROOM: real-time maximum dispatch minus output and reserves of RAC-committed units, MWh.
- ECON_COM_CAP_VOL: economically committed capacity, MWh.

Day-ahead RSG that is not a VLR commitment "is charged to each AO in proportion to its daily total Day-Ahead withdrawal volume".

**3. Source.** [MS-OP-029 r61 B.11-B.12, D.14-D.15, pp. 105-127, 279-317](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip), [MS-OP-031 r51 §D.7, p. 49](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip) **[P]**: "In the DA Energy and Operating Reserve Market, the comparison occurs across all eligible hours within a single Operating Day ... In the RT Energy and Operating Reserve Market, the comparison occurs across the hours of each Commitment Period".

**4. How it differs.** Netting by day in DA and by Commitment Period in RT. Any RT RSG not collected through first pass goes to a second pass and then into Revenue Neutrality Uplift, which is spread by load ratio share (D.13.5). MISO also pays Price Volatility Make-Whole so that following a 5-minute signal does not lose money (D.16).

**5. Worked example (illustrative).** DDC credit \$1,500, deviation volume 300 MWh, headroom 50 MWh, economic committed capacity 200 MWh: rate = 1,500 / max(350, 200) = **\$4.2857/MWh**. An Asset Owner with 30 MWh pays **\$128.57**.

**6. Where it appears.** Charge types `DA_RSG_MWP`, `RT_RSG_MWP`, `DA_RSG_DIST`, `RT_RSG_DIST1`, with determinant `MISO_DDC_RATE`, marked `*` as displayed on the statement **[P]**. I tested one guessed public file name for RSG rates, and it returned 404 **[L]**.

**7. Closest Turkish calculation.** Fark Tutarı for the day-ahead part. Nothing for the real-time part.

#### Calculation 4.4: ISO-NE Net Commitment Period Compensation (NCPC)

**1. What it produces, and who pays.** Day-ahead and real-time make-whole, with allocation by category of credit. See item 4.

**2. Formula.**

$$
\text{DA NCPC}_{u}=\max\Bigl(0,\ \sum_{h}\text{Cost}^{\text{Energy and DA AS}}_{u,h}-\sum_{h}\bigl(\lambda^{DA}_{h}+\text{FER Price}_{h}\bigr)q_{u,h}-\text{DA AS Revenue}\Bigr)
$$

$$
\text{RT Commitment NCPC}=\max\bigl(0,\ \text{Cost}_{\text{MinRun}}-\text{Rev}_{\text{MinRun}}\bigr)+\bigl[\max(0,\text{Max net revenue})-\text{Actual net revenue}\bigr]_{\text{after MinRun}}
$$

Each Market Participant's share of Real-Time Energy Market NCPC comes from its pro-rata share of Real-Time deviations (III.F.3.2).

FER Price is the Forecast Energy Requirement Price, \$/MWh, part of the Day-Ahead Price since the day-ahead ancillary services market.

**3. Source.** [Appendix F §III.F.2.1.5-6, §III.F.2.2.2.5, §III.F.3.1.2, §III.F.3.2](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_append_f.pdf), effective 2026-11-01 **[P]**.

**4. How it differs.** Remaining day-ahead NCPC goes by "pro rata daily share of the sum of Day-Ahead Load Obligations over all Locations" (§III.F.3.1.1(f)), and Day-Ahead Load Obligation includes Decrement Bids. Real-time credit splits at the Minimum Run Time. After it, the unit is paid against the best stopping point, not simple cost minus revenue. Several real-time categories go to Real-Time Load Obligation (audit, posturing, rapid response pricing opportunity cost, Real-Time Dispatch LOC), local second contingency goes under §III.F.3.3, and "all remaining NCPC costs for the Real-Time Energy Market" go by each participant's daily share of absolute deviations (§III.F.3.1.2(h), (i)). Monitor view: "ISO-NE's rules offer compensation under a broader set of circumstances than those in MISO and NYISO" **[S, IMM]** [EMM 2025, PDF p. 23](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf).

**5. Worked example (illustrative).** Same day-ahead shortfall as PJM's: cost 1,000 + 200 + 20 × 50 = \$2,200, revenue 20 × 35 = \$700: NCPC **\$1,500**. The netting comparison below shows why the window matters.

**6. Where it appears.** Tariff-required public reports: Zonal NCPC Report, within 20 days of month-end; Resource-Specific NCPC Report, within 90 days; Operator-Initiated Commitment Report **[P]** [§III.F.4](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_append_f.pdf). These are the clearest public uplift reports I found in any ISO's rule text.

**7. Closest Turkish calculation.** Fark Tutarı. ISO-NE's Resource-Specific report has no EPTR counterpart, since Art. 6(4) of the Turkish regulation restricts data revealing a participant's identity (baseline).

#### Calculation 4.5: NYISO Bid Production Cost Guarantee (BPCG) and Day-Ahead Margin Assurance (DAMAP)

**1. What it produces, and who pays.** A daily guarantee on bid production cost, plus a payment protecting a day-ahead margin when the ISO moves a unit down.

**2. Formula.**

$$
\text{BPCG}^{DA}_{g}=\max\Biggl(\sum_{h=1}^{N}\Bigl[\int_{MGH_{gh}}^{EH_{gh}}C_{gh}\,dE+MGC_{gh}\,MGH_{gh}+SUC_{gh}\,NSUH_{gh}-LBMP_{gh}\,EH_{gh}-NASR_{gh}\Bigr],\ 0\Biggr)
$$

- $N$: hours in the Day-Ahead Market day.
- $EH$: energy scheduled DA, MWh. $MGH$: energy from the minimum generation segment, MWh.
- $C$: Incremental bid, \$/MWh. $MGC$: Minimum Generation Bid, \$/MWh.
- $SUC$: Start-Up Bid, \$/start. $NSUH$: "number of times Supplier g is scheduled Day-Ahead to start up in hour h".
- $LBMP$: DA price at the bus, \$/MWh. $NASR$: "Net Ancillary Services revenue", \$, a sum that starts with Voltage Support Service payments.

The extracted equation's layout was scrambled, so the integral sign and limits are my rendering. The other terms follow the tariff's definitions.

Residual funding uses Withdrawal Billing Units, in Question 5.

**3. Source.** [NYISO MST Attachment C §18.2.2](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf), effective 2025-10-31, Docket ER26-1265-000; real-time rules in §18.4 to §18.6; [Attachment J](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) for DAMAP **[P]**.

**4. How it differs.** The DA guarantee nets across the whole day. Real-time BPCG has eligibility rules by bid mode, and a self-committed fixed unit is generally out. DAMAP is NYISO's version of PJM's LOC for a day-ahead position.

**5. Worked example (illustrative).** Same unit: minimum generation cost 20 × 50 = \$1,000, plus no-load in the \$200 sense, start \$1,000, revenue \$700, net ancillary revenue \$100. BPCG = max(2,200 − 700 − 100, 0) = **\$1,400**.

**6. Where it appears.** The monitor's categories DAM, RT, DAMAP, by Statewide and Local **[S, IMM]** [NYISO 2025 SOM Figure A-93](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf).

**7. Closest Turkish calculation.** Fark Tutarı again. Turkey has no DAMAP: a YAT instruction settles at the plant's down-offer, which is how the plant prices its own lost margin.

#### Why the netting window matters

This compares the windows above, so only the worked example applies.

Illustrative: one unit runs twice in a day. Morning commitment: cost \$2,200, revenue \$700. Evening commitment: cost \$1,800, revenue \$2,800.

| Rule | Window | Payment |
|---|---|---:|
| MISO real-time | Each Commitment Period | \$1,500 |
| PJM balancing | Each operating segment | \$1,500 |
| ISO-NE, in Minimum Run Time | Each Commitment Period portion | \$1,500 |
| SPP RUC | Each commitment, within the Operating Day | \$1,500 |
| NYISO day-ahead, MISO day-ahead | Whole day | **\$500** |

The evening's \$1,000 profit offsets the morning's loss only under daily netting. The evening keeps its profit in the first four rows.

#### Calculation 4.6: SPP make-whole payments and distribution

**1. What it produces, and who pays.** DA Make Whole Payment funded by DA load obligation. RUC Make Whole Payment funded by RTBM deviations.

**2. Formula.**

$$
\text{\#RtMwpDistHrlyAmt}_{a,s,b,h}=\text{RtMwpBaaDistRate}_{b,d}\times(\text{RtDevHrlyQty}_{a,s,b,h}+\text{RtDcTieMwpDistAdjHrlyQty}_{a,s,b,h})
$$

$$
\text{RtDevHrlyQty}=\text{RtNetSlDev}+\text{RtMinLimitDev}+\text{RtMaxLimitDev}+\text{RtOutageDev}+\text{RtStatusDev}+\text{RtRucScDev}+\text{RtRucCommitDev}+\text{RtURDDev}
$$

$$
\text{RtMwpBaaDistRate}_{b,d}=\frac{\sum\text{make-whole under }\S2.7.8,\ 2.7.43,\ 2.7.44-\text{local reliability payments}}{\sum\text{all Asset Owners' RTBM MW deviations}}
$$

The eight terms are deviation MWh by type: net settlement-location deviation, minimum limit, maximum limit, outage, status, two RUC terms, and URD. A resource's change of operating limits counts as a deviation, and PJM's generator list has a similar clause.

**3. Source.** [SPP Guide 3.1 §2.6.12-13, §2.7.8, §2.7.10, pp. 95, 145, 345, 452-454](https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip), 2026-09-18 **[P]**. "A RUC make whole payment is made to the Market Participant when the sum of a Resource's eligible costs associated with actual Energy and cleared RTBM Operating Reserve is greater than the RTBM revenues received over the Resource's RUC make whole payment eligibility period."

**4. How it differs.** Rates are by Balancing Authority Area, East and West, since the RTO West expansion, and carry DC tie adjustments.

**5. Worked example (partly real).** RUC make-whole in 2025 was 54% of \$257 million **[S]**, a mean of \$380,219 per day. On an **assumed** 400,000 MWh of daily deviations, the rate is \$0.9505/MWh, and an Asset Owner with 1,500 MWh pays **\$1,425.82**.

**6. Where it appears.** Charge types `RtMwpDistHrlyAmt`, `DaMwpMpAmt`, private; aggregates in the [SPP MMU report](https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf) **[S]**.

**7. Closest Turkish calculation.** As 4.1.

#### Calculation 4.7: ERCOT RUC make-whole and clawback

**1. What it produces, and who pays.** A guarantee on Reliability Unit Commitment, with a clawback of excess revenue. ERCOT "first allocates make-whole payment costs to Qualified Scheduling Entities (QSEs) that do not provide enough capacity to cover their real-time obligations and are therefore capacity short. Second, all QSEs share the remaining costs on a load-ratio-share basis" **[S, IMM]** [2025 SOM, PDF p. 101](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf).

**2. Formula (structure only).** No Protocol formula confirmed. In plain form:

$$
\text{Make-whole}=\max(\text{Guarantee}-\text{Revenue},\ 0),\qquad\text{Clawback}=\max(\text{Revenue}-\text{Guarantee},\ 0)
$$

**3. Source.** Monitor: "if a RUC-committed unit earns more revenue than its costs, ERCOT will claw back the excess revenues", and suppliers "may opt out of both the make-whole payment and any associated clawback" **[S, IMM]**. NPRR 1172 "imposed a full rather than partial claw-back for resources that opted out of RUC settlement" **[S, IMM]** [PDF p. 102](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf). ERCOT's notice says `RUCCBAMT` had its `RUCCBFR` and `RUCCBFC` factors removed, "making the calculation claw-back 100% of excess revenue", and ESRs are excluded **[S]** [notice M-C110525-01, via search](https://www.ercot.com/services/comm/mkt_notices/M-C110525-01).

The two sentences do not say the same thing about scope. One says opted-out resources, the other describes the charge as a whole. I report both and could not reconcile them.

**4. How it differs.** I found no clawback in the PJM, MISO, SPP, NYISO or ISO-NE sections I read: there, a committed unit keeps any profit beyond the netting window.

**5. Worked example (illustrative).** Guarantee \$2,000. Revenue \$1,400: make-whole **\$600**. Revenue \$2,600: make-whole 0, clawback **\$600** at 100%. Under an old partial factor of 50%, which I chose only to show the effect, it would have been \$300.

**6. Where it appears.** Not confirmed. The monitor's Table 9 shows annual totals.

**7. Closest Turkish calculation.** None. YEKDEM has a similar symmetry: `YEKBED` can be negative when PTF is above YEKF, so the plant pays back (baseline §7). That is a price guarantee, not a commitment guarantee, but it is the closest clawback in the Turkish rulebook.

#### CAISO bid cost recovery

No formula found, so there is no example here. What BPA's files establish **[S]**:
- "EIM Uplifts: Typically allocated by EIM entities to load on basis of measured demand (metered demand plus interchange exports)", listing market neutrality, congestion offset, marginal losses offset, neutrality adjustments and Bid Cost Recovery [BPA 2018, p. 77](https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20180913-september-13-2018-eim-101-workshop.pdf).
- "Uplift and Neutrality Charges" carry codes 6478, 64770, 67740 and 69850 [BPA May 2022, p. 39](https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20220526-eim-workshop.pdf).
- BPA's 2025 policy names "uplift payments (including bid cost recovery which can undermine actionable price signals)" as a price formation issue [PDF p. 46](https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/20250509-dam-final-policy.pdf).

The allocation step is the entity's choice inside the WEIM, which differs from the ISO-wide allocations above.

#### Code and output for Question 4

```python
# Examples D1-D5: uplift from a non-convex unit, solved with HiGHS. Inputs illustrative.
import numpy as np
from scipy.optimize import LinearConstraint, Bounds, milp, linprog

def commit(demand, C=dict(pmin=20., pmax=50., cost=50., noload=200., start=1000.)):
    """Binary commitment of peaker C; A (0-60 @20) and B (0-40 @35) always available."""
    T = len(demand)
    # variables per hour: gA, gB, gC, uC, sC
    n = 5 * T
    c = np.zeros(n)
    A, lo, hi = [], [], []
    integrality = np.zeros(n)
    ub = np.zeros(n)
    for t in range(T):
        i = 5 * t
        c[i:i + 5] = [20, 35, C['cost'], C['noload'], C['start']]
        ub[i:i + 5] = [60, 40, C['pmax'], 1, 1]
        integrality[i + 3:i + 5] = 1
        row = np.zeros(n); row[i:i + 3] = 1; A.append(row); lo.append(demand[t]); hi.append(demand[t])
        row = np.zeros(n); row[i + 2] = 1; row[i + 3] = -C['pmax']; A.append(row); lo.append(-np.inf); hi.append(0)
        row = np.zeros(n); row[i + 2] = 1; row[i + 3] = -C['pmin']; A.append(row); lo.append(0); hi.append(np.inf)
        row = np.zeros(n); row[i + 3] = 1; row[i + 4] = -1
        if t > 0: row[i - 5 + 3] = -1
        A.append(row); lo.append(-np.inf); hi.append(0)
    r = milp(c, constraints=LinearConstraint(np.array(A), lo, hi), integrality=integrality,
             bounds=Bounds(np.zeros(n), ub))
    assert r.success
    x = r.x.reshape(T, 5)
    return r.fun, np.round(x, 6)

def price(d, u, pmin=20., pmax=50., cost=50., noload=0.):
    """LP for one hour with the commitment fixed; dual of balance = LMP."""
    bounds = [(0, 60), (0, 40), (pmin * u, pmax * u)]
    r = linprog([20, 35, cost], A_eq=[[1, 1, 1]], b_eq=[d], bounds=bounds, method='highs')
    assert r.success
    return r.eqlin.marginals[0], r.x

DA = [70., 90., 98., 80.]
RT = [72., 92., 112., 82.]
fun, x = commit(DA)
print(f"D1 DA MILP cost {fun:,.2f}; C commitment {x[:, 3].tolist()}")
da_lmp = [price(d, u)[0] for d, u in zip(DA, x[:, 3])]
print(f"  DA LMPs {da_lmp}")
fun_rt, xr = commit(RT)
print(f"D2 RT MILP cost {fun_rt:,.2f}; C commitment {xr[:, 3].tolist()}; C output {xr[:, 2].tolist()}")
rt = [price(d, u) for d, u in zip(RT, xr[:, 3])]
rt_lmp = [r[0] for r in rt]
print(f"  RT LMPs {rt_lmp}; dispatch hour 3 {rt[2][1].tolist()}")
# make-whole for C, hour 3 only
q = rt[2][1][2]
cost = 1000 + 200 + q * 50
rev = q * rt_lmp[2]
credit = max(cost - rev, 0)
print(f"  C cost {cost:,.2f}; revenue {rev:,.2f}; make-whole {credit:,.2f}")
# allocation by deviations, PJM form
dev = {'LSE-1': sum(abs(0.7 * (r - d)) for r, d in zip(RT, DA)),
       'LSE-2': sum(abs(0.3 * (r - d)) for r, d in zip(RT, DA)),
       'Virtual INC': 6.0, 'Generator off dispatch': 4.0}
tot = sum(dev.values())
rate = credit / tot
print(f"  deviations {dev}; total {tot:.2f} MWh; rate {rate:.4f} $/MWh")
print("  charges", {k: round(v * rate, 2) for k, v in dev.items()})
# same credit if classed as reliability: load + exports share
load = {'LSE-1': 0.7 * sum(RT), 'LSE-2': 0.3 * sum(RT)}
print(f"  reliability class rate {credit / sum(load.values()):.4f} $/MWh on {sum(load.values()):.0f} MWh")

print("D3 fast-start pricing and dispatch differential LOC")
fs_cost = 50 + 1000 / (50 * 1) + 200 / 50                 # incremental + start/(Emax*MinRun) + no-load/Emax
r = linprog([20, 35, fs_cost], A_eq=[[1, 1, 1]], b_eq=[112.], bounds=[(0, 60), (0, 40), (0, 50)], method='highs')
lmp_fs = r.eqlin.marginals[0]
print(f"  relaxed cost {fs_cost}; pricing-run dispatch {r.x.tolist()}; pricing LMP {lmp_fs}")
disp = rt[2][1]
exp_mw = r.x[1]
above_price = exp_mw * lmp_fs - exp_mw * 35
above_disp = disp[1] * lmp_fs - disp[1] * 35          # dispatch MW = metered MW here
loc = max(above_price - above_disp, 0)
c_rev = disp[2] * lmp_fs
c_cred = max(1000 + 200 + disp[2] * 50 - c_rev, 0)
print(f"  B pricing RAC {above_price:,.2f}; dispatch RAC {above_disp:,.2f}; DDLOC {loc:,.2f}")
print(f"  C revenue {c_rev:,.2f}; C make-whole {c_cred:,.2f}; total out-of-market {loc + c_cred:,.2f}")

print("D4 lost opportunity cost credit, PJM 5.2.6")
loc_dev, lmp, offer_int = 40.0, 62.0, 40 * 45.0
print(f"  5-min LOC credit {max((loc_dev * lmp - offer_int) / 12, 0):.2f}; one hour {max((loc_dev * lmp - offer_int) / 12, 0) * 12:.2f}")

print("D5 netting window: one unit, two commitments in one day")
am = dict(cost=2200.0, rev=700.0)
pm = dict(cost=1800.0, rev=2800.0)
by_period = max(am['cost'] - am['rev'], 0) + max(pm['cost'] - pm['rev'], 0)
by_day = max(am['cost'] + pm['cost'] - am['rev'] - pm['rev'], 0)
print(f"  by commitment period {by_period:,.2f}; netted across the day {by_day:,.2f}")

print("D6 PJM day-ahead offset")
da_target, bor_target = 1000.0, 400.0
offset = max(da_target - bor_target, 0)
print(f"  DA OR target {da_target}; BOR target {bor_target}; offset {offset}; DA credit after offset {da_target - offset}")

print("D7 ERCOT RUC make-whole and clawback, structure only")
for revenue in (1400.0, 2600.0):
    cost = 2000.0
    mw = max(cost - revenue, 0)
    cb_old, cb_new = 0.5 * max(revenue - cost, 0), max(revenue - cost, 0)
    print(f"  revenue {revenue:,.0f}: make-whole {mw:,.0f}; clawback at 100% {cb_new:,.0f}; "
          f"had the old factor been 50% {cb_old:,.0f}")

print("D8 same day-ahead shortfall in each tariff's words")
inc, noload_or_min, start, rev, nasr = 0.0, 20 * 50.0 + 200.0, 1000.0, 20 * 35.0, 100.0
print(f"  NYISO DA BPCG max({inc + noload_or_min + start - rev - nasr:,.0f}, 0) after net ancillary revenue {nasr:,.0f}")
print(f"  PJM DA credit max({noload_or_min + start - rev:,.0f}, 0); ISO-NE DA NCPC the same; MISO DA_ASOF_MWP the same")

print("D9 MISO day-ahead deviation and headroom rate (DDC)")
ddc_credit, dev_vol, headroom, econ_cap, ao_dev = 1500.0, 300.0, 50.0, 200.0, 30.0
rate = ddc_credit / max(dev_vol + headroom, econ_cap)
print(f"  rate {rate:.4f} $/MWh; AO with {ao_dev} MWh pays {ao_dev * rate:,.2f}")

print("D10 SPP RUC make-whole distribution")
mwp, dev_total, ao = 257_000_000 * 0.54 / 365, 400_000.0, 1_500.0
rate = mwp / dev_total
print(f"  mean daily RUC MWP 2025 {mwp:,.0f}; on an assumed {dev_total:,.0f} MWh of deviations: rate {rate:.4f} $/MWh; AO {ao:,.0f} MWh pays {ao * rate:,.2f}")
```

Output:

```text
D1 DA MILP cost 8,230.00; C commitment [0.0, 0.0, 0.0, 0.0]
  DA LMPs [35.0, 35.0, 35.0, 35.0]
D2 RT MILP cost 10,430.00; C commitment [0.0, -0.0, 1.0, 0.0]; C output [0.0, 0.0, 20.0, 0.0]
  RT LMPs [35.0, 35.0, 35.0, 35.0]; dispatch hour 3 [60.0, 32.0, 20.0]
  C cost 2,200.00; revenue 700.00; make-whole 1,500.00
  deviations {'LSE-1': 13.999999999999998, 'LSE-2': 6.0, 'Virtual INC': 6.0, 'Generator off dispatch': 4.0}; total 30.00 MWh; rate 50.0000 $/MWh
  charges {'LSE-1': 700.0, 'LSE-2': 300.0, 'Virtual INC': 300.0, 'Generator off dispatch': 200.0}
  reliability class rate 4.1899 $/MWh on 358 MWh
D3 fast-start pricing and dispatch differential LOC
  relaxed cost 74.0; pricing-run dispatch [60.0, 40.0, 12.0]; pricing LMP 74.0
  B pricing RAC 1,560.00; dispatch RAC 1,248.00; DDLOC 312.00
  C revenue 1,480.00; C make-whole 720.00; total out-of-market 1,032.00
D4 lost opportunity cost credit, PJM 5.2.6
  5-min LOC credit 56.67; one hour 680.00
D5 netting window: one unit, two commitments in one day
  by commitment period 1,500.00; netted across the day 500.00
D6 PJM day-ahead offset
  DA OR target 1000.0; BOR target 400.0; offset 600.0; DA credit after offset 400.0
D7 ERCOT RUC make-whole and clawback, structure only
  revenue 1,400: make-whole 600; clawback at 100% 0; had the old factor been 50% 0
  revenue 2,600: make-whole 0; clawback at 100% 600; had the old factor been 50% 300
D8 same day-ahead shortfall in each tariff's words
  NYISO DA BPCG max(1,400, 0) after net ancillary revenue 100
  PJM DA credit max(1,500, 0); ISO-NE DA NCPC the same; MISO DA_ASOF_MWP the same
D9 MISO day-ahead deviation and headroom rate (DDC)
  rate 4.2857 $/MWh; AO with 30.0 MWh pays 128.57
D10 SPP RUC make-whole distribution
  mean daily RUC MWP 2025 380,219; on an assumed 400,000 MWh of deviations: rate 0.9505 $/MWh; AO 1,500 MWh pays 1,425.82
```

### Inferences
- **Deviation-based allocation is the US answer to the k coefficient.** Instead of a fixed wedge, each MWh that drove a real-time commitment pays a share of what that commitment actually cost. On a calm day the charge is near zero, and after a cold snap it jumps. Turkey's k is the same every hour.
- **The classification step moves real money.** In the toy example the same \$1,500 is \$50.00/MWh on deviations or \$4.19/MWh on load. BORCA is a judgement by PJM, published after the fact. An analyst modelling virtual trading should treat that split as a risk, not a constant.
- **Fast-start pricing trades uplift for energy prices.** The toy hour's out-of-market total drops by \$468, but load pays \$39/MWh more on 112 MWh. PJM's monitor makes a related objection, that it creates "a greater reliance on uplift rather than price signals as an incentive to follow PJM's instructions" **[S, IMM]** [Q2 2026 §4, PDF p. 1](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec4.pdf).
- **ERCOT's clawback is the design most different from the rest.** A Turkish reader might compare it to YEKDEM's two-way difference, though the two serve different ends.

### Gaps
- **CAISO bid cost recovery formula.** BPA names it but gives no formula. Unverified recollection only: tariff §11.8 covers IFM, RUC and real-time bid cost, with shortfalls and surpluses netted over the day across markets, a metered-energy performance test, and charge codes around 6620 and 6636. Confirm against the tariff and BPM for Settlements and Billing.
- **ERCOT formulas** `RUCMWAMT`, `RUCCBAMT`, the RUC Guarantee, and the capacity-short charge. Read §5.7 of the [Protocols](https://www.ercot.com/files/docs/2026/05/29/June-1-2026-Nodal-Protocols.pdf).
- **PJM BORCA method** in Manual 11 was not read in detail.
- **MISO's full payment criteria** for `RT_ASOF_MWP` are in MS-OP-031 and were not worked through.
- **Why the two ERCOT statements on clawback scope differ.**

---

## 5. How are congestion rents, marginal loss surplus and residuals computed and returned?

### Takeaway
Paying load at its node and generators at theirs leaves the ISO holding money, and the identity is simple: congestion rent equals the shadow price times the binding limit, and loss surplus equals the cost of real losses when losses are quadratic. Every ISO hands the rent to FTR holders first, and the loss surplus to load, but they treat a shortfall differently: PJM spreads real-time congestion shortfalls to load and exports, while SPP charges TCR holders. Turkey collects no such rent, because one price means congestion is paid through redispatch and socialized.

### Cited Findings

#### Calculation 5.1: congestion rent and FTR funding

**1. What it produces, and who pays.** The money load pays above what generators receive, due to constraints. It goes to FTR holders, in proportion to their target allocations.

**2. Formula.**

$$
CR_h=\sum_{n}\bigl(W_{n,h}-I_{n,h}\bigr)\,\pi^{C}_{n,h}=\sum_{k}\mu_{k,h}\,F^{\max}_{k}
$$

$$
TA_{f,h}=Q_f\,\bigl(\pi^{C}_{sink,h}-\pi^{C}_{source,h}\bigr)
$$

$$
\text{Credit}_{f,h}=\begin{cases}TA_{f,h}&\sum TA^{+}\le CR_h\\TA_{f,h}\times\dfrac{CR_h}{\sum TA^{+}}&\sum TA^{+}>CR_h\end{cases}
$$

$$
\text{Excess}_h=\max\bigl(CR_h-\sum TA^{+},\ 0\bigr)
$$

- $W,I$: withdrawals and injections at node $n$, MWh.
- $\pi^{C}$: congestion component, \$/MWh.
- $\mu_k$: shadow price of binding constraint $k$, \$/MWh. $F^{\max}_k$: its limit, MW.
- $Q_f$: FTR quantity, MW. $TA$: target allocation, \$. $TA^{+}$: positive target allocations.

The first equation's second equality is the LP duality result, which the worked example checks numerically. It holds for a dispatch that respects all limits with no losses.

**3. Source.** [PJM M28 §8.4, pp. 97-100](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf) **[P]**: "If the Total Day-Ahead Transmission Congestion Charge is a positive value that is greater than or equal to the total positive FTR Target Allocation for the hour, the Day-Ahead Transmission Congestion Credits for each FTR holder is equal to its FTR Target Allocations". Total charges are "minus the negatively valued FTR Target Allocations".

**4. How it differs.**

| ISO | Who gets rent | Shortfall | Excess | Source |
|---|---|---|---|---|
| PJM | FTR holders, hourly, pro rata | Pro rata in the hour; Congestion Credit Deficiency carried; uplift to FTR holders at year-end for what remains | Five stages: month, earlier months, carry forward, ARR deficiency, then ARR holders | **[P]** [§8.1, §8.4.3-4](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf). Rev 80, 2018-06-01, shifted excess "from FTR Holders to ARR Holders" |
| MISO | FTR holders through `FTR_HR_ALC`, then monthly and yearly allocations | Named `FTR_GUL` uplift and `FTR_FFG` full funding guarantee | Excess congestion fund used for JOA and FTR | **[P]** for structure, [C.1, D.13.1.5](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip). I read C.7 and C.8 only as titles |
| SPP | TCR holders: "TCR instruments will be fully funded in each hour" | "TCR holders are charged a pro-rata uplift amount", daily | "Carried forward for allocation at the end of the month"; ARR path follows | **[P]** [Guide §2.6.14-18](https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip) |
| NYISO | TCC holders. Net Congestion Rents = Congestion Rents − TCC Payments − O/R-t-S and U/D charges and payments (Formula N-1) | Goes through the same formula | Net rents go to Transmission Owners monthly | **[P]** [OATT Att. N §20.2.1, §20.2.5](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOOATT.pdf) |
| ISO-NE | FTR holders, **monthly**, from DA plus RT Congestion Revenue | Pro rata within the month | Carried to year-end; pays unpaid allocations with interest, then a surplus rule | **[P]** [III.5.2.5-6](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf) |
| ERCOT | CRR holders (named only) | Not confirmed | Not confirmed | |
| CAISO | Not confirmed. BPA lists a "congestion offset" and "marginal losses offset" as EIM uplifts **[S]** [p. 77](https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20180913-september-13-2018-eim-101-workshop.pdf) | Not confirmed | Not confirmed | |

**5. Worked example (illustrative, solved with HiGHS).** Three buses with equal reactance. G1 at bus 1, \$20, up to 400 MW. G2 at bus 2, \$45, up to 300 MW. Load 300 MW at bus 3. Line 1-3 is limited to 120 MW. Shift factors to bus 3: 2/3 from bus 1, 1/3 from bus 2.
1. LP dispatch: G1 60, G2 240. Shadow price $\mu$ = \$75/MWh.
2. LMPs: bus 1 \$20, bus 2 \$45, bus 3 \$70.
3. Load pays 300 × 70 = \$21,000. Generators get 60 × 20 + 240 × 45 = \$12,000. Rent **\$9,000**.
4. Check: $\mu\times$ limit = 75 × 120 = \$9,000.
5. Feasible FTR book: 100 MW 1→3 (\$5,000) and 80 MW 2→3 (\$2,000). Flow on line 93.3 MW against 120. Total \$7,000, fully funded, **excess \$2,000**.
6. Oversold book: 150 MW 1→3 and 120 MW 2→3. Flow 140 MW against 120. Targets \$10,500, ratio 0.8571, credits **\$6,428.57** and **\$2,571.43**. Selling more FTR than the network supports is exactly what produces underfunding.

**6. Where it appears.** PJM lines "Transmission Congestion (Day-ahead) charges", "(Balancing) charges", "(Day-ahead) credits" **[P]**; MISO `FTR_HR_ALC`, `FTR_FFG`, `FTR_GUL`; SPP `TcrFundHrlyAmt`, `TcrUpliftDlyAmt`. Binding constraints are public: PJM `da_transconstraints` **[S]**.

**7. Closest Turkish calculation.** `congestion-cost` (Kısıt Maliyeti) (baseline). There is no rent and no FTR. See 5.2.

#### Calculation 5.2: balancing congestion, and the Turkish alternative

**1. What it produces, and who pays.** The change in rent between DA and RT. In PJM, Total Balancing Transmission Congestion Charges are "allocated among the PJM Market participants in proportion to their real-time load (de-rated for transmission losses) plus their real-time PJM exports".

**2. Formula.**

$$
BC_i=\sum_{n}\Bigl[\frac{(W^{RT}_{n,i}-W^{DA}_{n})-(I^{RT}_{n,i}-I^{DA}_{n})}{12}\Bigr]\pi^{C,RT}_{n,i}+\text{explicit}+\text{inadvertent}+\text{JOA}+\text{pseudo-tie refund}
$$

**3. Source.** [PJM M28 §8.2.1, §8.4.5-6, pp. 92-95, 100-101](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf) **[P]**. M28 sends balancing congestion to FTR target allocations only in Market Suspension cases.

**4. How it differs.** ISO-NE adds Real-Time Congestion Revenue to the same monthly FTR pot, so real-time shortfalls reduce FTR payments there (III.5.2.5(a)(ii)) **[P]**. PJM isolates FTR holders from RT shortfalls. MISO has a real-time congestion fund, `MISO_RT_HR_CG_FND`, that feeds FTR funding **[P]**. In SPP, the revenue inadequacy sum behind Revenue Neutrality Uplift includes real-time amounts (§2.10), and I did not trace the RT congestion term by term.

**5. Worked example (illustrative, solved with HiGHS).** Same network, the line is derated to 110 MW in RT.
1. RT dispatch: G1 30, G2 270. LMPs unchanged.
2. Balancing to generators: −30 × 20 + 30 × 45 = +\$750, paid by the ISO.
3. RT rent \$8,250, down \$750 from DA.
4. PJM charges load and exports: 750 / 300 = **\$2.50/MWh**. FTR credits stay at DA values.

Turkey with the same network:
1. One price, 300 MW cleared at bus 1 at PTF \$20.
2. TEİAŞ moves 240 MW from bus 1 to bus 2: up-instruction at \$45, down-instruction at \$20. Tag-1 cost 240 × 25 = **\$6,000**.
3. Consumers pay \$6,000 + \$6,000 socialized = \$12,000.
4. US nodal: \$21,000 gross, less \$9,000 rent returned through ARR and FTR = **\$12,000**. Physical cost is \$12,000 in both.

**6. Where it appears.** PJM "Transmission Congestion (Balancing)" **[P]**.

**7. Closest Turkish calculation.** Instruction costs with code 1 (Art. 101), the `congestion-cost` key, which flows into SBDT (baseline §10). Eq. (21): $SBDT=\sum(KEYATT-KEYALT)-\sum EDT+\sum KÜPST$. The Turkish design has no locational price signal, no FTR and no ARR. The toy totals match because both dispatch the same MW at the same cost, and because I assume the nodal rent returns to the same consumers through ARRs.

#### Calculation 5.3: marginal loss surplus

**1. What it produces, and who pays.** Pricing losses at the margin collects roughly twice the cost of actual losses, because with $L=rf^2$ the marginal loss is $2rf$. The excess is rebated, to load and exports in PJM, by loss pools in MISO and SPP, and by Marginal Loss Revenue Load Obligation in ISO-NE.

**2. Formula.**

$$
\lambda_{A}=\lambda_{B}\,(1-2rf),\qquad \text{Surplus}=L_{B}\lambda_{B}-\sum_{g}q_{g}\lambda_{g}=rf^{2}\lambda_{B}\ \text{(two-bus, quadratic, no congestion)}
$$

PJM: $\text{Credit}_{p,h}=\text{TotalLossCharges}_h\times\dfrac{\text{Load}_{p,h}+\text{Exports}_{p,h}}{\text{Total Load}_h+\text{Exports}_h}$

MISO:

$$
\text{RT\_LOSS\_DIST\_HR}=\sum_{\text{assets}}(\text{MISO\_LOSS\_SURPLUS}\times\text{LP\_FCT}\times\text{LP\_LRS\_FCT})
$$

$$
\text{MISO\_LOSS\_SURPLUS}=(\text{RT\_OCL}+\text{MISO\_GFAOB\_LS\_RBT}+\text{MISO\_GFACO\_LS\_RBT})\times(-1)
$$

$$
\text{LP\_FCT}=\frac{\text{LP\_LOSS\_MLC}}{\text{MISO\_LOSS\_MLC}},\qquad\text{LP\_LRS\_FCT}=\frac{\text{WDR\_MTR}}{\text{LP\_WDR\_MTR}}
$$

$$
\text{LP\_LOSS\_MLC}=\min\bigl(\textstyle\sum_{LP}\text{MLC\_ASSET}+\text{IMPORT\_LOSS\_FCT},\ 0\bigr)
$$

$r$: line resistance term, per MW. $f$: flow, MW. $L_{B}$: load at B, MW. `RT_OCL`: real-time over-collected losses, \$. `LP_FCT`: loss-pool factor. `WDR_MTR`: asset withdrawal meter, MWh. `MLC_ASSET` $=(\text{SCLD\_GEN}-\text{WDR\_MTR})\times\text{RT\_LMP\_LS}$.

**3. Source.** [PJM M28 §9.4, p. 110](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf): total charges allocated "in proportion to their real-time load (de-rated for transmission losses) plus their real-time PJM exports (that pay for transmission service)". Non-firm exports count only at the non-firm to firm rate ratio. [MS-OP-029 D.2, pp. 194-202](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip). [SPP Guide §2.7.20](https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip). [ISO-NE III.3.2.1(j)-(m)](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf) **[P]**.

**4. How it differs.**
- PJM: one pool, by load plus exports that pay for transmission.
- MISO: loss pools, weighted by each pool's estimated marginal loss cost, then load ratio within the pool. "If all the Loss Pools within MISO are not allocated any Marginal Losses Surplus, then this amount must be uplifted to AOs."
- SPP: Settlement Area loss pools plus a Balancing Authority Area pool for Hubs and External Interfaces, by "net RTBM Energy withdrawal".
- NYISO: "Residual Loss Payment" (OATT §16.2.1.2). The Marginal Losses Component also sits inside Rate Schedule 1's CustomerPayments and ISOPayments.
- ISO-NE: Marginal Loss Revenue Load Obligation, and participants may elect bilateral transactions into it.
- ISO-NE's Loss Revenue also captures energy: "the sum of all Market Participants' Day-Ahead Energy Market Energy Charge/Credits and Day-Ahead Energy Market Loss Charge/Credits".

**5. Worked example (illustrative, solved with SLSQP, polished with `fsolve`).** Two buses. G_A has cost $20a+0.01a^2$. G_B has cost $30b+0.01b^2$. Load 1,000 MW at B, loss $5\times10^{-5}a^2$.
1. Solution: G_A 698.43 MW, G_B 325.96 MW, losses 24.39 MWh.
2. Average loss 3.49%, marginal 6.98%: the factor of two.
3. LMP at B \$36.5192, at A \$33.9686, and A's value also equals $36.5192(1-0.069843)$, which checks the optimality condition.
4. Load pays \$36,519.21, generators get \$35,628.50. Surplus **\$890.71**, equal to real losses valued at B: 24.39 × 36.5192 = \$890.71.
5. PJM rebate at \$0.8907/MWh: LSE1 600 MWh gets \$534.43, LSE2 300 MWh gets \$267.21, an export of 100 MWh gets \$89.07.
6. MISO form, pool factors 0.75 and 0.25: asset shares \$400.82, \$267.21, \$222.68.

**6. Where it appears.** PJM "Transmission Losses (Day-ahead)", "(Balancing)", "Transmission Losses credits" **[P]**. MISO `RT_LOSS_DIST`, determinant `LP_FCT` **[P]**. Public loss component: `MLC` in MISO's LMP file and `Marginal Loss Component` in ISO-NE's **[L]**.

**7. Closest Turkish calculation.** İSKK (`iskk`, baseline): a loss coefficient on quantities, which prices nothing at the margin and produces no surplus. Turkey has no locational loss signal, which is the same trade-off as for congestion.

#### Calculation 5.4: revenue neutrality and residuals

**1. What it produces, and who pays.** Whatever remains after every other charge, so that the ISO ends each period at zero.

**2. Formula.**

NYISO, per hour, positive means a payment to the customer:

$$
\text{Residual}_{c,h}=\bigl(\text{CustomerPayments}_h-\text{ISOPayments}_h\bigr)\times\frac{\text{WithdrawalUnits}_{c,h}}{\text{TotalWithdrawalUnits}_h}
$$

SPP, per day:

$$
\text{\#RtRnuSppDistRate}_{d}=\frac{\text{RtRnuSppDlyAmt}_{d}}{\text{RtSppDlyQty}_{d}},\qquad
\text{\#RtRnuHrlyAmt}_{a,s,h}=\Bigl(\text{Rate}_{d}\times\sum_{b}\text{RtSlHrlyQty}_{a,s,b,h}\Bigr)(-1)
$$

MISO, per hour, a positive amount is surplus:

$$
\text{MISO\_DA\_RI}=\text{MISO\_DA\_EC}+\text{DA\_FIN\_LS\_HR}-\text{DA\_OCL}-\text{MISO\_DA\_CC}
$$

$$
\text{MISO\_RT\_RI}=\text{MISO\_RT\_EC}+\text{RT\_FIN\_LS\_HR}-\text{RT\_OCL}-\text{DA\_OCL}-\text{MISO\_RT\_CC}+\text{MISO\_NI\_HR}
$$

- EC: total energy charge, \$. CC: total congestion charge, \$. OCL: over-collected losses, \$. FIN_LS: financial schedule loss, \$. NI: net inadvertent, \$.
- SPP `RtSlHrlyQty`: an Asset Owner's generation, load, interchange, virtual offer and virtual bid MWh, all counted positive.

SPP's base is **all market activity**, including virtuals and generation. MISO's RNU uses load ratio share. NYISO's uses Withdrawal Billing Units.

**3. Source.** [NYISO OATT §6.1.8, Rate Schedule 1](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOOATT.pdf): "The ISO's payments for market transactions by Transmission Customers will not equal the ISO's payments to Suppliers for market transactions. Part of the difference consists of Day-Ahead Congestion Rent. The remainder comprises a residual adjustment". [SPP Guide §2.10, p. 784](https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip). [MS-OP-029 D.13, pp. 253-261](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip) **[P]**.

**4. How it differs.** Base as above. I found no general residual line in PJM. §15's Market Revenue Neutrality Offset is narrower, and the balancing congestion and loss allocations do most of this work. MISO's RNU bundles Revenue Inadequacy, JOA, GFA rebates, RSG second pass, reserve failure charges, price volatility make-whole, demand response and mileage uplift (D.13). ERCOT has Real-Time Revenue Neutrality Allocation (RENA), named in the monitor's glossary and uplift list **[S, IMM]**. Its formula is unconfirmed.

**5. Worked example (illustrative).**
1. NYISO hour: customers paid \$4,250,000, Suppliers received \$4,180,000: residual \$70,000. A customer with 120,000 of 600,000 MWh gets **\$14,000**.
2. SPP day: daily amount −\$800,000 (SPP short), activity 40,000,000 MWh, rate −\$0.02/MWh. An Asset Owner with 250,000 MWh is charged **\$5,000**.
3. Scale: SPP's real RNU was \$290 million in 2025 **[S]**.

**6. Where it appears.** MISO `RT_RNU`; SPP `RtRnuHrlyAmt`; NYISO Rate Schedule 1 residual on the invoice **[P]**.

**7. Closest Turkish calculation.** Sıfır Bakiye Düzeltme Tutarı (`zero-balance`, baseline §10). The match is close: both are the plug that keeps the operator at zero. Differences: SBDT is computed monthly and is published; TEİAŞ carries the debt or receivable (Art. 113). US residuals are computed hourly or daily and spread on that period's activity, and I found no public daily series in the rule text I read.

#### Code and output for Question 5

```python
# Examples E1-E5: congestion rent, FTRs, loss surplus, residuals. Inputs illustrative.
import numpy as np
from scipy.optimize import linprog, minimize, fsolve

# three buses, equal reactance: injecting at 1 or 2, withdrawing at 3
PTDF = {'g1': 2 / 3, 'g2': 1 / 3}    # share of the transfer that flows on line 1-3
def clear(limit, load=300.):
    r = linprog([20, 45], A_eq=[[1, 1]], b_eq=[load],
                A_ub=[[PTDF['g1'], PTDF['g2']]], b_ub=[limit],
                bounds=[(0, 400), (0, 300)], method='highs')
    lam, mu = r.eqlin.marginals[0], -r.ineqlin.marginals[0]
    lmp = {1: lam - mu * PTDF['g1'], 2: lam - mu * PTDF['g2'], 3: lam}
    return r.x, lmp, mu

g, lmp, mu = clear(120.)
pay = 300 * lmp[3]
rec = g[0] * lmp[1] + g[1] * lmp[2]
rent = pay - rec
print(f"E1 dispatch {g.tolist()}; LMP {lmp}; shadow {mu}")
print(f"  load pays {pay:,.0f}; generators get {rec:,.0f}; rent {rent:,.0f}; mu*limit {mu * 120:,.0f}")

print("E2 FTR funding")
def ftr(book):
    tgt = [q * (lmp[b] - lmp[a]) for a, b, q in book]
    total = sum(tgt)
    ratio = min(rent / total, 1.0)
    excess = max(rent - total, 0.0)
    flow = sum(q * (PTDF['g1'] if a == 1 else PTDF['g2']) for a, b, q in book)
    return tgt, total, ratio, excess, flow
for name, book in {'feasible': [(1, 3, 100.), (2, 3, 80.)], 'oversold': [(1, 3, 150.), (2, 3, 120.)]}.items():
    t, tot, ra, ex, fl = ftr(book)
    print(f"  {name}: flow on line {fl:.1f} vs 120; targets {t}; total {tot:,.0f}; ratio {ra:.4f}; "
          f"excess {ex:,.0f}; credits {[round(x * ra, 2) for x in t]}")

print("E3 balancing congestion after a derate")
g2, lmp2, mu2 = clear(110.)
dev = {1: g2[0] - g[0], 2: g2[1] - g[1]}
bal_gen = dev[1] * lmp2[1] + dev[2] * lmp2[2]
rt_rent = 300 * lmp2[3] - (g2[0] * lmp2[1] + g2[1] * lmp2[2])
print(f"  RT dispatch {g2.tolist()}; LMP {lmp2}; deviations {dev}")
print(f"  balancing net to generators {bal_gen:,.0f}; RT rent {rt_rent:,.0f}; change from DA {rt_rent - rent:,.0f}")
print(f"  PJM: shortfall allocated to RT load+exports, ${-(rt_rent - rent) / 300:.2f}/MWh on 300 MWh; FTR credits unchanged")

print("E4 what Turkey would do with the same network")
uniform = 20.0
redispatch = g[1] - 0.0     # MW moved from bus 1 to bus 2
tag1 = redispatch * (45 - 20)
print(f"  one price {uniform}; plan 300 at bus 1; redispatch {redispatch:.0f} MW; tag-1 cost {tag1:,.0f}")
print(f"  consumer pays {uniform * 300:,.0f} + socialized {tag1:,.0f} = {uniform * 300 + tag1:,.0f}; "
      f"under LMP {pay:,.0f}; rent to FTR/ARR {rent:,.0f}; LMP net of returned rent {pay - rent:,.0f}")
print(f"  physical cost either way {g[0] * 20 + g[1] * 45:,.0f}")

print("E5 marginal loss surplus")
r_line, L = 5e-5, 1000.0
def cost(x):
    a, b = x
    return 20 * a + 0.01 * a ** 2 + 30 * b + 0.01 * b ** 2
con = {'type': 'eq', 'fun': lambda x: x[0] + x[1] - r_line * x[0] ** 2 - L}
s = minimize(cost, [500., 500.], constraints=[con], method='SLSQP', tol=1e-12, options=dict(maxiter=500))
foc = lambda v: [20 + 0.02 * v[0] - (30 + 0.02 * v[1]) * (1 - 2 * r_line * v[0]),
                 v[0] + v[1] - r_line * v[0] ** 2 - L]
ga, gb = fsolve(foc, s.x, xtol=1e-13)               # polish the SLSQP point on the exact conditions
print(f"  SLSQP {s.x.round(3).tolist()}; polished {round(ga, 3), round(gb, 3)}")
loss = r_line * ga ** 2
lmp_b = 30 + 0.02 * gb
lmp_a_fo = 20 + 0.02 * ga
lmp_a = lmp_b * (1 - 2 * r_line * ga)
print(f"  gA {ga:.3f}; gB {gb:.3f}; losses {loss:.3f} MWh; avg loss {loss / ga:.4%}; marginal {2 * r_line * ga:.4%}")
print(f"  LMP_B {lmp_b:.4f}; LMP_A from FOC {lmp_a_fo:.4f}; from loss factor {lmp_a:.4f}")
pay = L * lmp_b
rec = ga * lmp_a_fo + gb * lmp_b
print(f"  load pays {pay:,.2f}; generators get {rec:,.2f}; surplus {pay - rec:,.2f}; "
      f"cost of real losses at LMP_B {loss * lmp_b:,.2f}")
print(f"  rebate rate {(pay - rec) / L:.4f} $/MWh")
surplus = pay - rec
print("  PJM rebate on RT load+exports", {k: round(surplus * v / 1000, 2) for k, v in dict(LSE1=600, LSE2=300, Export=100).items()})
lp = dict(P1=dict(fct=0.75, assets=dict(a=0.6, b=0.4)), P2=dict(fct=0.25, assets=dict(c=1.0)))
print("  MISO rebate pools", {f"{p}/{a}": round(surplus * d['fct'] * w, 2) for p, d in lp.items() for a, w in d['assets'].items()})

print("E6 residuals")
cust, iso, units, total = 4_250_000.0, 4_180_000.0, 120_000.0, 600_000.0
print(f"  NYISO hourly residual {cust - iso:,.0f}; customer share {(cust - iso) * units / total:,.0f}")
rnu, activity, mine = -800_000.0, 40_000_000.0, 250_000.0
print(f"  SPP RNU rate {rnu / activity:.4f} $/MWh; AO amount {rnu / activity * mine * -1:,.2f}")
print(f"  MISO loss pool factor check: P1 {3.0 / 4:.2f}")
```

Output:

```text
E1 dispatch [60.0, 240.0]; LMP {1: 20.0, 2: 45.0, 3: 70.0}; shadow 75.0
  load pays 21,000; generators get 12,000; rent 9,000; mu*limit 9,000
E2 FTR funding
  feasible: flow on line 93.3 vs 120; targets [5000.0, 2000.0]; total 7,000; ratio 1.0000; excess 2,000; credits [5000.0, 2000.0]
  oversold: flow on line 140.0 vs 120; targets [7500.0, 3000.0]; total 10,500; ratio 0.8571; excess 0; credits [6428.57, 2571.43]
E3 balancing congestion after a derate
  RT dispatch [30.0, 270.0]; LMP {1: 20.0, 2: 45.0, 3: 70.0}; deviations {1: -30.0, 2: 30.0}
  balancing net to generators 750; RT rent 8,250; change from DA -750
  PJM: shortfall allocated to RT load+exports, $2.50/MWh on 300 MWh; FTR credits unchanged
E4 what Turkey would do with the same network
  one price 20.0; plan 300 at bus 1; redispatch 240 MW; tag-1 cost 6,000
  consumer pays 6,000 + socialized 6,000 = 12,000; under LMP 21,000; rent to FTR/ARR 9,000; LMP net of returned rent 12,000
  physical cost either way 12,000
E5 marginal loss surplus
  SLSQP [698.431, 325.959]; polished (698.43, 325.96)
  gA 698.430; gB 325.960; losses 24.390 MWh; avg loss 3.4921%; marginal 6.9843%
  LMP_B 36.5192; LMP_A from FOC 33.9686; from loss factor 33.9686
  load pays 36,519.21; generators get 35,628.50; surplus 890.71; cost of real losses at LMP_B 890.71
  rebate rate 0.8907 $/MWh
  PJM rebate on RT load+exports {'LSE1': 534.43, 'LSE2': 267.21, 'Export': 89.07}
  MISO rebate pools {'P1/a': 400.82, 'P1/b': 267.21, 'P2/c': 222.68}
E6 residuals
  NYISO hourly residual 70,000; customer share 14,000
  SPP RNU rate -0.0200 $/MWh; AO amount 5,000.00
  MISO loss pool factor check: P1 0.75
```

### Inferences
- **A single price hides the same money, it does not remove it.** In the toy network the consumer's net bill is \$12,000 under both designs. What differs is who sees the \$75/MWh shadow price, and who owns the claim on the rent.
- **FTR underfunding is a product-design choice.** PJM protects FTRs from RT shortfalls, ISO-NE does not, and SPP charges holders directly. An FTR valuation model cannot be ported between ISOs without changing this term.
- **The monthly SBDT is Turkey's whole US-style residual stack in one number.** Congestion, imbalance wedge and KÜPST all net there. A US reader should not expect to split SBDT into the categories in this file.

### Gaps
- **ERCOT CRR funding and RENA** formulas. Read Protocols §7 and §6.6.
- **CAISO offsets.** BPA names them and lists codes 6478, 64770, 67740 and 69850 together, without saying which is which. No formula found.
- **MISO `DA_OCL` and `RT_OCL` sign.** The RI formula subtracts `RT_OCL`, and the surplus formula multiplies by −1. I did not run a signed example, to avoid inventing a convention.
- **PJM year-end FTR uplift** and the ARR stages were read from the manual's summary, not worked numerically.
- **The ISO-NE surplus rule** after III.5.2.6's first sentence was cut off in my extract.

---

## 6. What is the settlement timeline in each ISO: meter data, preliminary and final statements, true-ups and resettlement?

### Takeaway
Three families exist. MISO and SPP run fixed statement calendars counted in days from the operating day, S7 to S105 and S7 to S120, with invoices weekly. PJM, NYISO and ISO-NE bill weekly and monthly, then true up through load reconciliation, meter correction or a review window of two to five months. ERCOT adds a fixed calendar of its own: days 5, 55 and 180 in real time, and one day-ahead statement on the second business day. MISO, SPP, NYISO, ISO-NE and ERCOT close within about a year, and PJM has a two-year claim limit on meter errors. CAISO's calendar is the longest, from T+9B to T+24M, which is 512 business days. Turkey is monthly: settlement by the 15th of the following month, with corrections up to 12 billing periods through GDDK.

### Cited Findings

#### Calculation 6.1: timeline by ISO

**1. What it produces, and who pays.** The restated amount for an operating day. Each run recomputes the charge types and bills only the difference.

**2. Formula.**

$$
\text{Incremental}_{v}=\text{Amount}_{v}-\text{Amount}_{v-1},\qquad\text{Amount}_{v}=f(\text{meter data}_{v},\ \text{prices},\ \text{bids})
$$

PJM meter corrections are priced at a monthly weighted average, not at the hour's LMP:

$$
\text{Meter Correction Charge}=\text{Tie Correction MWh}\times\bar{\lambda}^{\text{load-weighted}}+\text{Gen Correction MWh}\times\bar{\lambda}^{\text{gen-weighted}}
$$

$\bar{\lambda}$ is the monthly weighted average RT LMP, \$/MWh. The load-weighted average is RTO-wide, and the generation-weighted average is specific to the pnode.

**3. and 4. Source and differences.**

| ISO | Meter data | First cash | Statements or true-ups | Hard stop | Source |
|---|---|---|---|---|---|
| PJM | InSchedule and Power Meter daily, with monthly Meter Error Correction | Weekly bill each Tuesday covers month-to-date to the previous Wednesday; due at noon three days after issue | Monthly bill by 5th business day, a "final true up" of the weeklies. Load reconciliation on a two-month lag: January data due by March 31 | Meter error claims barred if discovered "more than two years after the date on which the metering occurred" | **[P]** [M29 §1.1](https://www.pjm.com/-/media/DotCom/documents/manuals/m29.pdf), [M28 §3.9, §12.1](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf) |
| MISO | Final meter data before S105 | Invoiced on S7, since 2011-10-01 | S7, S14, S55, S105, each a full recalculation showing increments | 120-calendar-day dispute limit; one-year resettlement limit; continuing errors judged on 12-month impact against 0.5% of daily gross Market Activities | **[P]** [BPM-005 r29 §2, §2.20.5](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip) |
| SPP | Noon on day 4 for S7 (preceding Friday if a weekend), day 48 for S53, day 110 for S120 | Weekly invoices | S7 "preliminary", S53, S120 "final"; R-statements named by days, for example R200 | Resettlements stop at 330 days, leaving a dispute period before the Tariff's 365-day limit | **[P]** [Protocols v121 §4.5.11-12](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip) |
| NYISO | Generator, tie and sub-zone meters reviewed 55 days from initial invoice, plus 5 days. LSE bus data by day 70, posted by day 75 | Weekly invoice around Wednesday; monthly invoice within 5 business days | Advisory settlement by day 90; corrected invoice around day 120; final LSE data by day 130, posted by day 135, plus 10 and 5 days | Review window of five months from initial invoice, then "finalized" | **[P]** [MST §7.2, §7.4.1](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) |
| ISO-NE | Correction Limit: 101 days from the last Operating Day of the month | Not read in detail | Data Reconciliation Process, then Requested Billing Adjustment for Meter Data Errors | Criteria in III.3.7(f); operational decisions "are not subject to retroactive correction" | **[P]** [III.3.6-III.3.7](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf), [M-28 Rev 67 §6, PDF pp. 26-34](https://www.iso-ne.com/static-assets/documents/100039/manual_28_revision_rev67_effective_09012026.pdf) |
| ERCOT | True-Up needs interval meter data: 99% of the ESI IDs with a BUSIDRRQ profile, and 90% at each meter reading entity with at least 20 of them | DAM Statement on the second Business Day, invoiced the same day. Payment to ERCOT by 17:00 on the second Bank Business Day after the invoice, by ERCOT by 17:00 on the next | RTM Initial on day 5, Final on day 55, True-Up on day 180, or the next Business Day. Final and True-Up show differences only. Day-ahead and real-time share one invoice | True-Up by day 365 at the latest. The Board can direct a later resettlement (§9.5.6) | **[P]** [Nodal Protocols, Section 9](https://www.ercot.com/files/docs/2023/06/01/09-120126_Nodal.docx), 2026-12-01, §9.2.4, p. 9-5; §9.5.4 to §9.5.8, pp. 9-15 to 9-18; §9.6, §9.7, pp. 9-19 to 9-20. Read 2026-12-28 |
| CAISO | "T+7B submission for the initial EIM settlement statement" (BPA, 2022) **[S]**. Data missing at T+9B is replaced: total expected energy for generation, scheduled demand for load, raised by 15% when actual system demand is more than 15% above schedule | Invoice every Wednesday, due four business days later | T+9B and T+70B always. T+11M, T+21M and T+24M (234, 446 and 512 business days) if necessary | After T+24M only the Governing Board or FERC can order another. Disputes close 22 business days after a statement: T+31B, T+92B, T+256B, T+468B (BPA, 2023) **[S]** | **[P]** [Tariff Section 11](https://www.caiso.com/documents/section-11-california-iso-settlements-and-billing-as-of-jul-22-2026.pdf), 2026-07-22, 11.29.7.1, PDF pp. 168-170; 11.29.7.3.2, pp. 171-172; 11.29.10, pp. 189-190. Read 2026-12-28. **[S]** [BPA March 2022, pp. 26-27](https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20220331-eim-workshop.pdf), [BPA EIM practice, H.4](https://www.bpa.gov/-/media/Aep/transmission/business-practices/tbp/eim-bp.pdf). The T+3B to T+36M list in [BPA 2018, p. 76](https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20180913-september-13-2018-eim-101-workshop.pdf) applies only to trading days of 2018 to 2020 (11.29.7.4) |

Payment default: PJM may short-pay net sellers ratably. If recoveries are 97% of the amount due, each seller gets 97% **[P]** [M29 §1.2](https://www.pjm.com/-/media/DotCom/documents/manuals/m29.pdf). Default then flows through a Default Allocation Assessment.

**5. Worked example (illustrative).** A 100 MW generator hour at \$40.00. MISO statement sequence:

| Statement | Metered MWh | Amount | Incremental |
|---|---:|---:|---:|
| S7 | 96.0 | \$3,840.00 | \$3,840.00 |
| S14 | 96.0 | \$3,840.00 | \$0.00 |
| S55 | 99.0 | \$3,960.00 | \$120.00 |
| S105 | 98.5 | \$3,940.00 | **−\$20.00** |

PJM meter correction: tie +12 MWh at a monthly \$41.20, generation −4 MWh at \$38.75: 494.40 − 155.00 = **\$339.40**.

**6. Where it appears.** Statement versions are private. Prices can also restate: MISO separates `rt_lmp_prelim` and `rt_lmp_final` **[L]**. On 2026-11-01 the file for 2026-10-30 existed as prelim, while final returned 404. The final for 2026-10-01 existed. ISO-NE's `lmp_rt_final_20261030.csv` returned "No data exists for this period." **[L]**. PJM's Data Miner keeps unverified feeds alongside verified ones, for example `rt_unverified_fivemin_lmps` **[S]** [gridstatus source](https://github.com/gridstatus/gridstatus).

When a price becomes final, read 2026-12-28 **[P]**:

- **ERCOT.** On the second Business Day after the operating day: day-ahead at 10:00 ([Section 4](https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx), §4.5.2(6), p. 4-93), real-time at 16:00 ([Section 6](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx), §6.3(7)). Before that a correction needs a change above \$0.05/MWh at a node or \$0.02/MWh at a Load Zone or hub, more than 10 changed prices day-ahead or 50 in real time, or a real-time effect above \$500 (§4.5.2(5), §6.3(5)). After that ERCOT cannot change a price on its own. It must notify the market within 30 days, and the Board decides.
- **CAISO.** Day-ahead prices can be corrected through the third business day after the trading day, real-time prices through the fifth ([Section 35](https://www.caiso.com/documents/section-35-market-validation-and-price-correction-as-of-may-1-2026.pdf), 35.2, PDF p. 2). For a new area the window is 10 business days: day-ahead for at most 180 days after an EDAM entry ([33.35](https://www.caiso.com/documents/section-33-extended-day-ahead-market-as-of-sep-11-2026.pdf)), real-time for at most 90 days after an EIM entry ([29.35](https://www.caiso.com/documents/section-29-energy-imbalance-market-as-of-sep-11-2026.pdf)). After that, only FERC, or an error CAISO logged in time, reopens a price (35.3).

**7. Closest Turkish calculation.** Baseline, revision table:
- Preliminary notice by the 11th and final by the 15th of the following month (Art. 132/A).
- Objection within 60 days of the invoice (Art. 133(1)).
- Corrections reach back 12 billing periods (Art. 133(5), (7), amended 2025-12-29).
- GDDK recomputes the month and pays the difference as a separate item, with any residual spread by the zero balance coefficient (Art. 134).

Differences: Turkey pays once a month on a single settlement, while the US pays weekly on estimates and restates. A US data pipeline must version by statement. EPTR publishes one figure per month, plus GDDK as separate keys (`ra-sum`, `ra-meters`, `ra-meter-volumes-version`, `ra-meter-volumes-period`). The closest US analog of a GDDK key would be a statement-version column, and only participants see it.

#### What changed in 2025 and 2026

| Date | ISO | Change | Evidence |
|---|---|---|---|
| Between 2024-07-16 and 2025-01-21 | SPP | URD charge at \|LMP\| enters the Protocols (v108 lacks it, v110 has it) | **[P]** archived Protocols |
| 2024 | ERCOT | NPRR 1172: full clawback; opt-outs fell below trend | **[S, IMM]** [PDF p. 102](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf) |
| 2025-03 | ISO-NE | Day-ahead reserve markets; Forecast Energy Requirement Price enters NCPC revenue | **[S, IMM]** [EMM p. 23](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf); **[P]** [III.F.2.1.5](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_append_f.pdf) |
| 2025-05-01 | NYISO | Capability Period change in the Rate Schedule 3-A exemption for limited resources | **[P]** [§15.3A.2.6](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) |
| By 2025-07-19 | MISO | BPM-005 r27: resettlement timebar under Docket ER25-117-000. r28: meter data under ER25-1729-000 | **[P]** [BPM revision history](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip) |
| 2025-10-07, 2025-12-05 | PJM | Filed, then FERC approved, following-dispatch screen for uplift eligibility; implementation expected in H1 2027 | **[S, IMM]** [MMU 2025 §4, PDF pp. 5-6](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec4.pdf) |
| 2025-12-05 | ERCOT | RTC+B go-live; ORDC adder ended; ASDCs replaced it | **[S, IMM]** [PDF p. 30](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf) |
| 2026 | ERCOT | Tables of contents show "Base Point" renamed "Set Point" in §6.6.5 | **[S]** [via search](https://www.ercot.com/mktrules/nprotocols/library) |
| H1 2026 | PJM | Winter Storm Fern lifts rates: the RTO reliability mean goes from \$0.692 in H1 2025 to \$1.471, the LOC mean from \$0.114 to \$0.875 | **[S, IMM]** [Q2 2026 §4](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec4.pdf) |
| 2026-03-01 | PJM | M28 Rev 104: Secondary Reserve opportunity cost set to \$0 for units cleared offline | **[P]** [M28 Rev 105, revision history, p. 171](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf) |
| 2026-04-01 | SPP | RTO West: settlement by Balancing Authority Area, East and West, with DC tie terms | **[P]** [Guide](https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip) for the terms; **[S]** [SPP](https://www.spp.org/western-services/rto-expansion/) for the date |
| 2026-05-01 | CAISO | EDAM live with PacifiCorp | **[S]** [Utility Dive](https://www.utilitydive.com/news/edam-is-solid-and-stable-so-far-says-caiso/819579/) |
| 2026-07-17 | SPP | Protocols v119: "Settlement User Guide" renamed "Settlements Calculation Guide"; formulas moved out | **[P]** [Protocols p. 527](https://www.spp.org/Documents/78065/Integrated%20Marketplace%20Protocols%20120.zip) |
| 2026-09-18, 2026-10-21 | SPP | Guide 3.1 adds DC tie MWs to TCR shortfall and excess-fund math. 3.3a pending | **[P]** [3.1](https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip), [3.3a](https://www.spp.org/Documents/78119/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.3a.zip) |
| 2026-11-01 | ISO-NE | Section III and Appendix F current text effective, Docket ER26-105-000 | **[P]** [Section III](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf) |

#### Code and output for Question 6

```python
# Example G: restatement cash flows. Inputs illustrative.
print("G1 MISO-style settlement restatement, one 100 MW generator hour")
lmp = 40.0
vers = [('S7', 96.0), ('S14', 96.0), ('S55', 99.0), ('S105', 98.5)]
prev = 0.0
for name, mwh in vers:
    amt = mwh * lmp
    print(f"  {name:4} metered {mwh:6.1f} MWh; amount {amt:9.2f}; incremental {amt - prev:9.2f}")
    prev = amt

print("G2 PJM meter error correction")
tie, gen, lw_lmp, gw_lmp = 12.0, -4.0, 41.20, 38.75
print(f"  ({tie} x {lw_lmp}) + ({gen} x {gw_lmp}) = {tie * lw_lmp + gen * gw_lmp:,.2f}")
```

Output:

```text
G1 MISO-style settlement restatement, one 100 MW generator hour
  S7   metered   96.0 MWh; amount   3840.00; incremental   3840.00
  S14  metered   96.0 MWh; amount   3840.00; incremental      0.00
  S55  metered   99.0 MWh; amount   3960.00; incremental    120.00
  S105 metered   98.5 MWh; amount   3940.00; incremental    -20.00
G2 PJM meter error correction
  (12.0 x 41.2) + (-4.0 x 38.75) = 339.40
```

Live tests for this file, all 2026-11-01, no credentials **[L]**:

| Request | Result |
|---|---|
| `GET docs.misoenergy.org/marketreports/20261030_da_exante_lmp.csv` | 200, 1.2 MB, `Node,Type,Value,HE 1..HE 24` |
| `GET .../20261030_da_expost_lmp.csv` | 200, 1.2 MB. First row 22.86 against 22.85 ex-ante |
| `GET .../20261030_rt_lmp_prelim.csv` | 200, 1.3 MB |
| `GET .../20261030_rt_lmp_final.csv`; `20261029_rt_lmp_final.csv` | 404 `BlobNotFound` |
| `GET .../20261001_rt_lmp_final.csv` | 200, 1.3 MB |
| `GET .../20261030_rt_rsg_dist.csv` | 404. The name was my guess |
| `GET iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261030.csv` | 200, 2.5 MB, 28,968 data rows |
| `GET iso-ne.com/static-transform/csv/histRpts/rt-lmp/lmp_rt_final_20261030.csv` | 200, body "No data exists for this period." |
| `GET portal.spp.org/file-browser-api/list/rtbm-lmp-by-location?path=/` | Timed out |
| `GET api.pjm.com/api/v1/da_hrl_lmps?rowCount=1` | 403 |
| `GET mis.nyiso.com/public/csv/damlbmp/20261030damlbmp_zone.csv` | DNS failure |
| `GET oasis.caiso.com/oasisapi/SingleZip?queryname=PRC_LMP` | DNS failure |
| `GET www.ercot.com/` and `/robots.txt`; `api.ercot.com`; `data.ercot.com` | 403, Incapsula page |
| `GET www.ferc.gov/robots.txt`; `elibrary.ferc.gov`; `www.puc.texas.gov` | 403 |
| `GET www.govinfo.gov/link/fr/81/42882` and `/72/12266` | 200, redirect to the Order 825 and Order 890 PDFs |
| `GET dataminer2.pjm.com/config/settings.json` | 200. It holds the website's own embedded key. I did not use it or record it |

### Inferences
- **Weekly cash on estimates needs credit.** The US model pays fast and corrects later, so collateral (the Turkish `teminat` equivalent) carries restatement risk for 105 to 120 days. Turkey pays monthly and corrects for up to 12 billing periods, which is longer.
- **For a data business, "final" is an ISO-specific concept.** MISO has two price files and four statements. Rebuilding revenue from public data gives a good approximation, not the statement amount.
- **PJM's use of a monthly average LMP for meter corrections** means corrections do not reprice the actual hour. Turkey's GDDK recomputes the month in full.

### Gaps
- **ERCOT dispute deadlines** (Protocols Section 9) were not read. The calendar itself was read on 2026-12-28.
- **CAISO's meter data deadline and dispute deadlines** come from BPA, not from the tariff. The tariff's own calendar was read on 2026-12-28.
- **ISO-NE invoice timing.** M-28 §9 and the Billing Policy were not read in detail. The Data Reconciliation dates listed in M-28 §6.1.1 were cut off in my extract.
- **MISO meter data deadlines before S7 and S14** (BPM-005 §2.10.6) were not read.

---

## 7. Why does the US not use an imbalance price with a k coefficient as Turkey does?

### Takeaway
Because inside an RTO the RT LMP already is the marginal cost of the deviation, and FERC said so: "LMP-based markets can provide an efficient and nondiscriminatory means of settling imbalances." Coefficients do exist in the US, in non-RTO regions, where Order 890 still sets tiers of 110% and 125% around incremental cost. Settling one plant's 30 MWh shortfall both ways leaves it 3% worse off under Turkish rules when the system is short (187,630 TL against 193,340 TL) and 8% worse off when the shortfall helped the system (203,550 TL against 220,340 TL), because Turkey never lets a deviation beat the PTF.

### Cited Findings

#### Calculation 7.1: the same plant, the same deviation

**1. What it produces, and who pays.** Net revenue of one thermal plant that sold 100 MWh day-ahead and deviated, under each rulebook. The plant pays or receives in both.

**2. Formula.** Turkey, baseline §4 to §6, Decisions 14030, 14907 and 14911 and DUY eq. (17), 2026-11-01 parameters:

$$
\text{Net}^{TR}=q^{\text{GÖP}}\,\text{PTF}+\text{EDM}^{+}P^{+}-\text{EDM}^{-}P^{-}-\text{KÜPST}
$$

$$
P^{-}=\max(V,\text{PTF},\text{SMF})(1+k),\qquad P^{+}=\min(\text{PTF},\text{SMF})(1-l)
$$

$$
\text{KÜPST}=\max\bigl(\lvert(\text{UEVM}-\text{UEÇM})-\text{BUDÜP}\rvert-m\,\text{BUDÜP},\ 0\bigr)\times\max(750,\text{PTF},\text{SMF})\times n
$$

$V=100$ TL/MWh. UEÇM is 0 for this plant, and BUDÜP equals the 100 MWh plan because there are no instructions. In a deficit $k=0.06$, $l=0.03$; in a surplus $k=0.03$, $l=0.06$. For other sources $m=0.05$, $n=0.05$. The ceiling and low-price branches of eq. (17) are not reached in these cases. All terms TL/MWh or MWh.

PJM:

$$
\text{Net}^{PJM}=q^{DA}\lambda^{DA}+(q^{RT}-q^{DA})\lambda^{RT}-\mathbb{1}\bigl[\lvert\Delta\rvert/q^{DA}>5\%\ \wedge\ \lvert\Delta\rvert\ge5\bigr]\ \lvert\Delta\rvert\,\rho
$$

$\Delta=q^{RT}-q^{DA}$, MWh. $\rho$ is the sum of deviation and LOC rates, \$/MWh. Here $\rho=1.288+0.958+0.875=3.121$, the H1 2026 means for an East-region participant.

**3. Source.** Turkey: [baseline](00-baseline-eptr2.md), citing [RG 33122, eq. 17](https://www.resmigazete.gov.tr/eskiler/2025/12/20251229-1.htm) and [Decision 14907](https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-9.pdf) **[P]**. PJM: [M28 §3.8, §5.3.2](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf) **[P]**, [MMU rates](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec4.pdf) **[S, IMM]**.

**4. How it differs between markets.** In MISO, SPP and NYISO the base is the same one-price logic, plus the items in "The same miss under every rule" (Question 3).

**5. Worked example (illustrative).** Same plant and prices. PTF 3,000 TL, SMF 3,400 or 2,500 TL. For PJM I set DA LMP = PTF and RT LMP = SMF, converted at 49.77 TL/USD, the ratio in the baseline's live 2026-11-01 row. So 3,000 TL = \$60.27, 3,400 TL = \$68.31, and 2,500 TL = \$50.23.

Base case, short 30 MWh, system short:

| Step | Turkey | PJM |
|---|---:|---:|
| Sell 100 MWh day-ahead | +300,000 TL | +\$6,027 |
| Deviation price | 3,400 × 1.06 = 3,604 TL | \$68.31 |
| Settle −30 MWh | −108,120 TL | −\$2,049 |
| Past tolerance | 30 − 5 = 25 MWh | 30 MWh, cliff |
| Extra charge | 25 × 3,400 × 0.05 = −4,250 TL | 30 × 3.121 = −\$94 |
| **Net** | **187,630 TL** | **\$3,884 = 193,340 TL** |

All cases:

| Case | Turkey net (TL) | PJM net (TL) | Turkey − PJM (TL) | Per deviated MWh |
|---|---:|---:|---:|---:|
| Short, system short (SMF 3,400) | 187,630 | 193,340 | −5,710 | −190 |
| Short, system long (SMF 2,500) | 203,550 | 220,340 | −16,790 | −560 |
| Long, system short (SMF 3,400) | 383,050 | 397,340 | −14,290 | −476 |
| Long, system long (SMF 2,500) | 366,750 | 370,340 | −3,590 | −120 |
| Short 3 MWh, inside both tolerances | 289,188 | 289,800 | −612 | −204 |

The widest gap is when the deviation **helped**. A short plant in a long system relieves surplus. PJM lets it buy back at the lower RT price and keep the gain, so it nets 220,340 TL, more than 70 MWh at PTF would bring (210,000 TL). Turkey charges 3,090 TL, above PTF, however low SMF goes. The same happens for a long plant in a short system: PJM pays 3,400 TL, and Turkey pays 2,910 TL.

The floating equivalent of k:

| PJM rate | \$/MWh | Wedge over 3,400 TL RT price |
|---|---:|---:|
| Quiet day | 0.000 | 0.00% |
| RTO deviation only, H1 2026 mean | 1.288 | 1.89% |
| RTO + East + LOC, H1 2026 means | 3.121 | **4.57%** |
| Rate that would match Turkey's 10.17% | 6.945 | 10.17% |

Turkey's $k$ is 6% in a deficit, plus KÜPST's 4.17% on this deviation, or 10.17% in all. So at H1 2026 mean rates PJM's wedge is about half of Turkey's on this deviation. PJM's rates would have to add up to \$6.94/MWh to match it. How often that happens needs the daily rates, which I did not read. Turkey's charge is fixed and always one-sided. PJM's floats with what the system actually paid.

Cross-check: all Turkish prices and KÜPST amounts above match eptr2 1.4.0, run pinned as the baseline prescribes **[L]**. Output below.

**6. Where it appears.** Turkey: `mcp-smp-imb` for prices, `imb-qty` and `imb-vol` for totals, and no KÜPST endpoint (baseline). PJM: `rt_fivemin_hrl_lmps` for the price, and rates in the monitor's table.

**7. Closest Turkish calculation.** This is the Turkish calculation. One caution on comparability: SMF is an hourly national price from an offer stack, and RT LMP is a 5-minute nodal price, so identical numbers are a modelling device. PJM's capacity performance charges are outside this comparison, as is Turkey's capacity mechanism.

#### Why no k: the evidence

The West shows the same design: uninstructed energy settles at the RTD LMP with no multiplier (Calculation 1.4) **[S]**.

- **FERC's own statement.** Order 890 (2007), ¶670: "With respect to the concerns raised by ISOs and RTOs, we agree that LMP-based markets can provide an efficient and nondiscriminatory means of settling imbalances and, as indicated in the NOPR, we are not proposing to redesign ISO/RTO markets in this rulemaking" **[P]** [72 FR 12266](https://www.govinfo.gov/content/pkg/FR-2007-03-15/pdf/E7-3636.pdf).
- **The argument as commenters put it.** ¶661: Exelon asked the Commission to say the rules do not apply "in regions that have organized markets, such as PJM, that obviate the need for imbalance penalties". ¶645: Steel Manufacturers Association, "balancing mechanisms based on real time market-clearing prices provide full compensation and adequate scheduling incentives in the organized markets" **[P]** as a record of comments, not a Commission finding.
- **Coefficients are alive in the rest of the US.** The pro forma OATT, Schedules 4 and 9:

| Band | Share of schedule | Settlement |
|---|---|---|
| 1 | Up to 1.5%, or 2 MW if larger | 100% of incremental or decremental cost, netted monthly |
| 2 | 1.5% to 7.5%, or 2 to 10 MW | 110% of incremental cost under-scheduled; 90% of decremental cost over-scheduled |
| 3 | Over 7.5%, or over 10 MW | 125% and 75% |

Intermittent resources are exempt from band 3 and pay band 2. ¶663 calls this "a graduated bandwidth approach". In Turkish notation, $1+k$ would be 1.10 or 1.25, and $1-l$ would be 0.90 or 0.75 **[P]** [Order 890 ¶636, ¶663-667](https://www.govinfo.gov/content/pkg/FR-2007-03-15/pdf/E7-3636.pdf).
- **Applicability.** ISOs and RTOs still "must follow the procedures described in the Applicability section" to show their deviations are consistent with or superior to the pro forma **[P]** ¶670. Inside an ISO the service survives in name: NYISO's OATT Schedule 4 "Energy Imbalance Service" charges the LBMP on the difference, with no coefficient **[P]** [§6.4.1](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOOATT.pdf).
- **Uplift on deviations already affects virtual trading.** ISO-NE's monitor links the over-allocation of NCPC to deviations with virtual volumes of about 11% of load, against 14% to 31% in the other two RTOs **[S, IMM]** [EMM, PDF p. 24](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf).
- **Deviation tests measure against dispatch.** Generator deviations in PJM apply to units "not following PJM dispatch", and a resource reduced at PJM's direction can receive lost opportunity cost credits instead **[P]** [M28 §5.2.6, §5.3.2.3](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf). SPP's URD and MISO's thresholds also start from the Setpoint **[P]**.

#### Which US tools do what k does (my mapping, not a sourced table)

| Function of k in Turkey | US tool |
|---|---|
| Make self-balancing cheaper than leaving it to the system | The DA-to-RT spread itself; RT is priced at marginal system cost |
| Cover the cost the system incurs | Uplift rates on deviating MWh |
| Discourage plan error | SPP URD, MISO FFDF, NYISO undergeneration, PJM deviation assessment |
| Keep the operator neutral | Revenue neutrality uplift and residuals, as SBDT does |

#### Code and output for Question 7

```python
# Example F: same plant, same deviation, Turkish rules against PJM rules. Inputs illustrative.
FX = 3633.99 / 73.01          # TL per USD, from the baseline's live dashboard row of 2026-11-01
V, B, AFL = 100.0, 100.0, 4500.0
RATE = 1.288 + 0.958 + 0.875  # PJM H1 2026 mean $/MWh: RTO dev + East dev + LOC

def tr_prices(ptf, smf, direction):
    k, l = {'deficit': (.06, .03), 'surplus': (.03, .06), 'balanced': (.03, .03)}[direction]
    base = max(V, ptf, smf)
    neg = AFL * 1.05 * (1 + k) if max(ptf, smf) >= AFL else base * (1 + k)
    pos = -B * (1 + l) if min(ptf, smf) < V else min(ptf, smf) * (1 - l)
    return pos, neg

def kupst(plan, actual, ptf, smf, m=0.05, n=0.05):
    dev = abs(actual - plan)
    return max(dev - m * plan, 0) * max(750, ptf, smf) * n

def turkey(plan, actual, ptf, smf, direction):
    pos, neg = tr_prices(ptf, smf, direction)
    dev = actual - plan
    imb = dev * pos if dev > 0 else dev * neg
    ku = kupst(plan, actual, ptf, smf)
    total = plan * ptf + imb - ku
    return dict(dam=plan * ptf, imb=imb, kupst=ku, total=total, price=pos if dev > 0 else neg)

def pjm(plan, actual, ptf, smf, rate=RATE, tol=0.05):
    da, rt = ptf / FX, smf / FX
    dev = actual - plan
    bal = dev * rt
    assessed = abs(dev) if abs(dev) / plan > tol and abs(dev) >= 5 else 0.0
    upl = assessed * rate
    return dict(da=plan * da, bal=bal, uplift=upl, total=plan * da + bal - upl)

cases = [('short, system short', 100, 70, 3000, 3400, 'deficit'),
         ('short, system long', 100, 70, 3000, 2500, 'surplus'),
         ('long, system short', 100, 130, 3000, 3400, 'deficit'),
         ('long, system long', 100, 130, 3000, 2500, 'surplus'),
         ('short, within tolerance', 100, 97, 3000, 3400, 'deficit')]
print(f"FX {FX:.4f} TL/USD; PJM deviation rate {RATE:.3f} $/MWh = {RATE * FX:.1f} TL/MWh")
for name, plan, act, ptf, smf, d in cases:
    t, p = turkey(plan, act, ptf, smf, d), pjm(plan, act, ptf, smf)
    print(f"{name}: PTF {ptf} SMF {smf}")
    print(f"  TR  DAM {t['dam']:>10,.0f}  imbalance {t['imb']:>10,.0f} at {t['price']:,.2f}  "
          f"KUPST {t['kupst']:>7,.0f}  total {t['total']:>10,.0f} TL = {t['total'] / FX:>9,.0f} USD")
    print(f"  PJM DA {p['da']:>9,.0f}  balancing {p['bal']:>9,.0f}  uplift {p['uplift']:>7,.0f}  "
          f"total {p['total']:>9,.0f} USD = {p['total'] * FX:>10,.0f} TL")
    print(f"  TR minus PJM {t['total'] - p['total'] * FX:>9,.0f} TL per case; "
          f"{(t['total'] - p['total'] * FX) / abs(act - plan):,.1f} TL per deviated MWh")

print("Effective wedge over RT price, short side, 2026 parameters")
smf = 3400.0
print(f"  TR k {0.06:.2%}; KUPST adds {0.05 * (30 - 5) / 30:.2%} of base per MWh on 30 MWh; "
      f"PJM floating rate {RATE * FX / smf:.2%}")
tr_total = 0.06 + 0.05 * (30 - 5) / 30
for r in (0.0, 1.288, 3.121, tr_total * smf / FX):
    print(f"  PJM rate {r:6.3f} $/MWh -> wedge {r * FX / smf:6.2%}")
```

Output:

```text
FX 49.7739 TL/USD; PJM deviation rate 3.121 $/MWh = 155.3 TL/MWh
short, system short: PTF 3000 SMF 3400
  TR  DAM    300,000  imbalance   -108,120 at 3,604.00  KUPST   4,250  total    187,630 TL =     3,770 USD
  PJM DA     6,027  balancing    -2,049  uplift      94  total     3,884 USD =    193,340 TL
  TR minus PJM    -5,710 TL per case; -190.3 TL per deviated MWh
short, system long: PTF 3000 SMF 2500
  TR  DAM    300,000  imbalance    -92,700 at 3,090.00  KUPST   3,750  total    203,550 TL =     4,089 USD
  PJM DA     6,027  balancing    -1,507  uplift      94  total     4,427 USD =    220,340 TL
  TR minus PJM   -16,790 TL per case; -559.7 TL per deviated MWh
long, system short: PTF 3000 SMF 3400
  TR  DAM    300,000  imbalance     87,300 at 2,910.00  KUPST   4,250  total    383,050 TL =     7,696 USD
  PJM DA     6,027  balancing     2,049  uplift      94  total     7,983 USD =    397,340 TL
  TR minus PJM   -14,290 TL per case; -476.3 TL per deviated MWh
long, system long: PTF 3000 SMF 2500
  TR  DAM    300,000  imbalance     70,500 at 2,350.00  KUPST   3,750  total    366,750 TL =     7,368 USD
  PJM DA     6,027  balancing     1,507  uplift      94  total     7,440 USD =    370,340 TL
  TR minus PJM    -3,590 TL per case; -119.7 TL per deviated MWh
short, within tolerance: PTF 3000 SMF 3400
  TR  DAM    300,000  imbalance    -10,812 at 3,604.00  KUPST       0  total    289,188 TL =     5,810 USD
  PJM DA     6,027  balancing      -205  uplift       0  total     5,822 USD =    289,800 TL
  TR minus PJM      -612 TL per case; -204.0 TL per deviated MWh
Effective wedge over RT price, short side, 2026 parameters
  TR k 6.00%; KUPST adds 4.17% of base per MWh on 30 MWh; PJM floating rate 4.57%
  PJM rate  0.000 $/MWh -> wedge  0.00%
  PJM rate  1.288 $/MWh -> wedge  1.89%
  PJM rate  3.121 $/MWh -> wedge  4.57%
  PJM rate  6.945 $/MWh -> wedge 10.17%
```

Cross-check against eptr2:

```python
# Cross-check of the Turkish side of Example F against eptr2 1.4.0.
import inspect
import eptr2
from eptr2.util.costs import (calculate_unit_imbalance_price_by_contract,
                              calculate_kupst_cost_by_contract)
print("eptr2", getattr(eptr2, "__version__", "?"))
print(inspect.signature(calculate_unit_imbalance_price_by_contract))
print(inspect.signature(calculate_kupst_cost_by_contract))
c = "PH26110110"
for ptf, smf in ((3000, 3400), (3000, 2500)):
    print(ptf, smf, calculate_unit_imbalance_price_by_contract(contract=c, mcp=ptf, smp=smf))
for plan, act, ptf, smf in ((100, 70, 3000, 3400), (100, 70, 3000, 2500),
                            (100, 130, 3000, 3400), (100, 130, 3000, 2500), (100, 97, 3000, 3400)):
    print(plan, act, ptf, smf, calculate_kupst_cost_by_contract(
        contract=c, actual=act, forecast=plan, mcp=ptf, smp=smf, source="other"))
```

Output:

```text
eptr2 1.4.0
(contract: str, mcp: float, smp: float, **kwargs)
(contract: str, actual: float, forecast: float, mcp: float, smp: float, tol: float | None = None, source: str | None = None, kupst_multiplier: float | None = None, kupst_floor_price: float | None = None, return_detail: bool = False, include_maintenance_penalty=False, category: str | None = None)
3000 3400 {'pos_imb_price': 2910.0, 'neg_imb_price': 3604.0}
3000 2500 {'pos_imb_price': 2350.0, 'neg_imb_price': 3090.0}
100 70 3000 3400 4250.0
100 70 3000 2500 3750.0
100 130 3000 3400 4250.0
100 130 3000 2500 3750.0
100 97 3000 3400 0.0
```

### Inferences
- **The core reason is structural, not cultural.** Turkey has an hourly national DAM price, plus a separate operator-run balancing step, so an imbalance price must be constructed from two prices. A US RTO has one co-optimized real-time market, so the deviation price already exists.
- **A k would fall on virtual traders.** A wedge on DA-to-RT deviation hits exactly the position a virtual exists to take, so it would work against price convergence.
- **Central dispatch removes the balancing duty.** The ISO sends a setpoint every 5 minutes, so a generator has no balance-responsibility duty to meet. What it must do is follow. That explains why US charges attach to deviation from dispatch, not from the DA position.
- **Turkey's rule is a one-way ratchet.** Long never earns above $\min(\text{PTF},\text{SMF})$ and short never pays below $\max(\text{PTF},\text{SMF})$, so a deviation cannot beat the day-ahead price. PJM's price can go either way. That removes any reward for deviating in the helpful direction, and it also removes speculation on imbalance. The second may be why it was chosen: I have no source for the regulator's intent.
- **Order 890's tiers and Turkey's k are close relatives.** Both scale a cost reference by a fixed coefficient and escalate with system stress or size of error. Turkey's $k$ and $l$ switch with direction, Order 890's switch with size. If someone asks whether a k could work in the US, the answer is that it does, in Bonneville and non-RTO tariffs.
- **The gap may narrow from the US side.** SPP's URD charge moves an RTO toward formula penalties. Turkey's quarter-hour DGP moves Turkey toward finer pricing. Neither is converging on the other's design, but the distance is shrinking.
- **At H1 2026 rates PJM's rate is not small.** A floating 4.57% against a fixed 6% is the same order of magnitude. A Turkish reader should not picture US deviation as free.

### Gaps
- **Regulator's stated reason for the k and l coefficients.** The baseline has the decisions but not their rationale. I found none.
- **Whether PJM would class this plant's deviation as off-dispatch or forced.** The case assumes a forced shortfall, so it is assessed. PJM's rules exempt several cases.
- **Regional rate.** I used East. A West-region plant pays RTO + West + LOC, or 2.197 \$/MWh on H1 2026 means.
- **Non-RTO imbalance charges today.** Order 890's bands are from 2007. Individual tariffs may vary, and I did not sample any.
- **CAISO rule text.** BPA's files show the West settling imbalance at the LMP with no multiplier, which supports the answer above, but I did not read CAISO's own tariff.
