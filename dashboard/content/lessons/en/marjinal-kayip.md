---
id: marjinal-kayip
track: fiyat
title: "Marginal losses and the loss component"
minutes: 20
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: []
source_metadata_lang: tr
sources:
  - title: "MISO BPM-002 Energy and Operating Reserve Markets, r27, yürürlük 2026-09-30"
    url: "https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip"
    section: "§5.1.1 denklem 5-1 ile 5-9, §5.1.1.1 denklem 5-5 ve 5-6, §5.1.1.2, PDF s. 198-202"
  - title: "NYISO Market Services Tariff, yayım 2026-10-29"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "§2.18 (Reference Bus), §17.1.1 (yürürlük 2026-09-16), §17.2.1.2 (yürürlük 2024-04-16)"
  - title: "NYISO OATT, yayım 2026-10-29"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOOATT.pdf"
    section: "§16.2.1.2 (Residual Loss Payment)"
  - title: "SPP Integrated Marketplace Protocols 121, 2026-11-03"
    url: "https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip"
    section: "§4.5.3.1, §4.5.3.1.1"
  - title: "SPP Integrated Marketplace Settlements Calculation Guide 3.1, 2026-09-17"
    url: "https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip"
    section: "§2.7.20, PDF s. 524-526"
  - title: "PJM Manual 28 Rev. 105, yürürlük 2026-12-01"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf"
    section: "§9.4, PDF s. 110"
  - title: "PJM Manual 29 Rev. 32, yürürlük 2025-05-21"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m29.pdf"
    section: "Transmission Losses fatura kalemleri"
  - title: "PJM Manual 11 Rev. 138, yürürlük 2026-12-01"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf"
    section: "§2.5.3.5 (Loss Penalty Factors), §2.7"
  - title: "PJM Operating Agreement, Schedule 1"
    url: "https://www.pjm.com/directory/merged-tariffs/oa.pdf"
    section: "§2.5(c) (Loss Price tanımı), §5.2.1(c) (yük ağırlıklı referans), §5.5 (kayıp bedellerinin dağıtımı)"
  - title: "Monitoring Analytics, 2025 State of the Market Report for PJM, Section 11"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec11.pdf"
    section: "PDF s. 1-2 (yük ağırlıklı referans), PDF s. 42-43, Tablo 11-44 (kayıp fazlası)"
  - title: "Monitoring Analytics, Technical Reference for PJM Markets, 2011-03-10"
    url: "https://www.monitoringanalytics.com/reports/Technical_References/docs/2010-som-pjm-technical-reference.pdf"
    section: "Denklem 0-1, 0-4, 0-5, 0-9, 0-10, 0-11; PDF s. 22-26"
  - title: "PJM Manual 06 Rev. 35, yürürlük 2026-09-24"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf"
    section: "§6.1 (FTR kayba karşı korumaz), PDF s. 45"
  - title: "MISO MS-OP-029 Market Settlements 5 Minute Calculation Guide, r61, yürürlük 2026-11-11"
    url: "https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip"
    section: "D.2, PDF s. 194-202 (RT_LOSS_DIST); D.13, PDF s. 261-262"
  - title: "ISO-NE Market Rule 1, yürürlük 2026-11-01"
    url: "https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf"
    section: "III.2.5(a), III.3.2.1(j)-(m), III.5.2.4"
  - title: "ISO-NE Tariff, Section I (tanımlar), yürürlük 2026-11-01"
    url: "https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_1/sect_i.pdf"
    section: "I.2.2, Energy Component ve Loss Component"
  - title: "ERCOT public API spec"
    url: "https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json"
    section: "LMPs by Resource Nodes alanları"
  - title: "BPA EIM 101 Workshop, 2018-09-13"
    url: "https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20180913-september-13-2018-eim-101-workshop.pdf"
    section: "s. 77 (ikincil kaynak, CAISO kuralı değil)"
  - title: "PJM Data Miner 2 API Guide"
    url: "https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf"
    section: "marginal_loss_price_da, marginal_loss_price_rt"
  - title: "NYISO LBMP eğitim sunumu, dosya tarihi 2026-10-06"
    url: "https://www.nyiso.com/documents/20142/3037451/3-LMBP.pdf/f7682e03-e921-eaab-09bf-690524b5ade6"
    section: "s. 8 ve 32: LBMP = Energy + Loss - Congestion. 2026-12-28'de ayrı bir oturumda okundu"
  - title: "EIA: NYISO saatlik day-ahead bölge fiyatları, 2025"
    url: "https://www.eia.gov/electricity/wholesalemarkets/csv/nyiso_lmp_da_hr_zones_2025.csv"
    section: "Congestion işaretinin sınaması, 11 bölge, 2024 dosyasıyla birlikte 2024-01-01 ile 2025-06-24 arası. Gerçek zaman: nyiso_lmp_rt_5min_zones_2025Q1 ve 2025Q2"
  - title: "gridstatus, nyiso.py (alan adları için ikincil kaynak)"
    url: "https://github.com/gridstatus/gridstatus/blob/main/gridstatus/nyiso.py"
    section: "NYISO sütun adları"
  - title: "gridstatus, caiso.py (alan adları için ikincil kaynak)"
    url: "https://github.com/gridstatus/gridstatus/blob/main/gridstatus/caiso/caiso.py"
    section: "CAISO sütun adları"
  - title: "SPP Markets Public Data Guide and Samples v36"
    url: "https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip"
    section: "DA-LMP-SL ve DA-LMP-B örnek dosyaları, MLC sütunu"
  - title: "MISO day-ahead ex-post LMP dosyası, 2026-11-01"
    url: "https://docs.misoenergy.org/marketreports/20261101_da_expost_lmp.csv"
    section: "HE1, INDIANA.HUB, ILLINOIS.HUB, MINN.HUB, ARKANSAS.HUB"
  - title: "ISO-NE day-ahead LMP dosyası, 2026-10-30"
    url: "https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261030.csv"
    section: "HE18, .H.INTERNAL_HUB, UN.ALTRESCO13.8ALTR"
quiz:
  - q: "A line has a loss coefficient r = 5e-5 1/MW and carries 600 MW. What are the average and marginal loss rates?"
    choices:
      - "Average 3%, marginal 3%"
      - "Average 3%, marginal 6%"
      - "Average 6%, marginal 3%"
      - "Average 1.5%, marginal 3%"
    answer: 1
    why: "Losses are L = r f² = 18 MW, so the average rate is L / f = 3%. The marginal loss is the derivative: dL/df = 2 r f = 6%. Because the relationship is quadratic, the marginal rate on a single line is always twice the average."
  - q: "In one MISO hour the MEC is $40.00/MWh and a node's MLSF is +0.03. No constraint binds. What are the node's MLC and LMP?"
    choices:
      - "MLC +1.20, LMP 41.20"
      - "MLC -1.20, LMP 38.80"
      - "MLC 0, LMP 40.00, because losses do not enter the price"
      - "MLC +0.03, LMP 40.03"
    answer: 1
    why: "MLC = -MLSF × MEC = -1.20. A positive MLSF means an injection at this node increases system losses. Less of each MW produced here gets delivered, so the price is lower. Dropping the minus sign is the most common mistake."
  - q: "A load buys at the hub price and consumes at its own node. In the same hour, the two locations' day-ahead components are: equal energy, congestion 0.01 and 0.01, losses 0.37 and -1.53. How much does a hub-to-node FTR pay for that hour?"
    choices:
      - "$1.90/MWh, because the basis is -1.90"
      - "0, because the congestion difference is zero and an FTR does not include losses"
      - "$0.95/MWh, because an FTR covers half the basis"
    answer: 1
    why: "The basis is -$1.90/MWh, and all of it comes from losses. An FTR pays only the difference in the congestion component. PJM M06 §6.1 says so explicitly. This row is from ISO-NE data for 2026-10-30 HE18."
  - q: "One line, flow in one direction, no binding constraint. The price at the load bus is $30/MWh and actual losses are 10 MW. If every MW is settled at its own LMP, how many dollars are left over at the ISO?"
    choices:
      - "0, because the market balances"
      - "$300"
      - "$600"
      - "$150"
    answer: 1
    why: "Surplus = λ L = 30 × 10 = $300. The $600 figure is the loss line when the load bus is the reference, that is, 2 λ L. The energy line is then -$300, because generators inject 10 MW more than load withdraws and are paid λ for that extra. The two lines sum to $300."
  - q: "An analyst compares the MLC of a MISO hub (+1.51) with the loss column of a NYISO zone (+1.51) and concludes that the cost of losses is the same in both places. What is wrong?"
    choices:
      - "Nothing; both are in $/MWh"
      - "The MLC is measured against a reference. MISO uses a distributed load reference and NYISO uses the fixed Marcy bus. Loss values from different ISOs cannot be compared"
      - "NYISO publishes its loss column with the opposite sign, so one of them should be negated"
    answer: 1
    why: "The level of the MLC depends on the reference. When the reference changes, every node shifts by the same amount and the LMP does not change. The difference between two nodes in the same ISO and the same interval is what carries meaning. The third choice confuses losses with congestion: the column NYISO publishes with the opposite sign is congestion, not losses."
---

When electricity moves over the grid, part of it turns into heat in the lines, and that loss grows with the square of the flow. So the next megawatt injected at a bus changes losses by more than the average loss rate. PJM, MISO, SPP, NYISO and ISO-NE put this effect into the price. The marginal loss component (MLC) of the LMP (locational marginal price) shows, in \$/MWh, how much one MW at that bus changes system losses. This has two consequences for money. First, prices at two nodes separate even with no congestion at all, and an FTR (financial transmission right) does not cover that spread. In MISO's 2026-11-01 HE1 day-ahead hour, \$3.34 of the \$13.76 spread between `INDIANA.HUB` and `MINN.HUB` came from losses. Second, marginal pricing collects roughly twice the actual cost of losses. The ISO does not keep the leftover money; it returns it under its rules.

## How it works

**Losses are quadratic.** On a single line, losses are $L=rf^2$, where $r$ is the line's loss coefficient and $f$ is the flow. The average loss rate is $L/f=rf$ and the marginal rate is $dL/df=2rf$. Double the flow and losses quadruple. At every flow the marginal rate is twice the average. The table below was computed for $r=5\times10^{-5}$ 1/MW.

| Flow, MW | Losses, MW | Average | Marginal |
|---:|---:|---:|---:|
| 200 | 2 | 1% | 2% |
| 400 | 8 | 2% | 4% |
| 800 | 32 | 4% | 8% |

**The value of a MW depends on where it is.** One more MW produced in an area with surplus generation adds flow on lines that are already loaded. Losses rise, and only part of that MW reaches the reference. A MW produced in a load area reduces flow and lowers losses. The price reflects this. It falls at a node where an injection increases losses and rises at a node where an injection reduces them.

**The effect is measured against a reference.** "One more MW" is incomplete, because that MW has to be withdrawn somewhere. That place is the reference. NYISO uses a fixed bus (Marcy 345 kV). MISO, SPP and PJM use a reference distributed across load. If the reference changes, every node's MLC shifts by the same amount. The LMP and the spread between two nodes do not change.

**Loss pricing leaves money over.** Every MW is priced at the marginal rate, while actual losses occur at the average rate. Because the marginal rate is twice the average, the excess load pays is about twice the actual cost of losses. Generators receive one times that cost, as the extra MW they inject. One times the cost is left over. NYISO's tariff calls this "residual loss payments" outright.

**Losses enter the model.** A loss term is added to the energy balance. PJM Manual 11 (Rev. 138, 2026-12-01) lists "Loss Penalty Factors" as inputs to real-time SCED (security-constrained economic dispatch). Losses depend on dispatch, and dispatch depends on losses through the flows, so the problem is nonlinear. This lesson's example linearizes losses around the last solution and re-solves until the dispatch stops changing.

## Calculation

### The loss term in the LMP

Add losses to the energy balance. Then raise the load at each bus by one MW and take the derivative of total cost. The steps are the same as in the congestion lesson.

::: formul
$$\sum_i g_i-\sum_i d_i-L(g-d)=0\qquad(\lambda)$$

$$LMP_i=\lambda\Big(1-\frac{\partial L}{\partial P_i}\Big)-\sum_k S_{i,k}\,\mu_k=\lambda\,DF_i-\sum_k S_{i,k}\,\mu_k$$

$$LF_i=\frac{\partial L}{\partial P_i},\qquad DF_i=1-LF_i$$

$$L=\sum_k r_k f_k^2,\qquad f_k=\sum_i S_{i,k}P_i,\qquad LF_i=\sum_k 2\,r_k f_k S_{i,k}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $g_i$, $d_i$ | Generation and load at bus $i$ | MW | Derivation |
| $P_i$ | Net injection, $g_i-d_i$ | MW | NYISO MST §17.1.1 |
| $L$ | Total system losses | MW | NYISO MST §17.1.1, MISO BPM-002 §5.1.1.1 |
| $\lambda$ | Energy price at the reference | \$/MWh | $\lambda_R$ in NYISO, $MEC_r$ in MISO, $MEC_b$ in SPP |
| $LF_i$ | Marginal loss factor. Change in losses per MW injected at $i$ and withdrawn at the reference | Dimensionless | $MLSF_i$ in MISO |
| $DF_i$ | Delivery factor. Share of a MW injected at $i$ that reaches the reference | Dimensionless | NYISO MST §17.1.1 |
| $r_k$ | Loss coefficient of line $k$ | MW/MW², i.e. 1/MW | Quadratic loss model, a lesson assumption |
| $f_k$ | Flow on line $k$ | MW | Derivation |
| $S_{i,k}$ | Shift factor. Share of a MW injected at $i$ that flows on line $k$ | Dimensionless | MISO: "The industry convention is to ignore the effect of losses in the determination of Sensik", BPM-002 §5.1.1.2 |
| $\mu_k$ | Shadow price of constraint $k$ | \$/MWh | The congestion term, covered in a separate lesson |

### How each market writes it

::: formul
$$\text{MISO:}\quad MLC_i=-MLSF_i\times MEC_r,\qquad MLSF_i=\frac{\partial\,\text{Loss}}{\partial P_i}$$

$$\text{SPP:}\quad MLC_i=-MLSF_i\times MEC_b$$

$$\text{NYISO:}\quad \gamma_{Li}=(DF_i-1)\,\lambda_R,\qquad DF_i=1-\frac{\partial L}{\partial P_i}$$

$$\text{PJM:}\quad Pf_i=\frac{1}{1-\partial P_{loss}/\partial P_i},\qquad \lambda=\frac{dC_i}{dP_i}\times Pf_i$$
:::

MISO, SPP and NYISO say the same thing: the energy price times minus the loss sensitivity. PJM's manuals name "Loss Penalty Factors" and give no equation. The one above is from PJM's market monitor (Technical Reference, 2011). It scales a marginal unit's offer $dC_i/dP_i$ up to the reference by the penalty factor $Pf_i$. Rearranged, with no congestion, it gives $LMP_i=\lambda(1-\partial P_{loss}/\partial P_i)$, the same form. The markets differ in the reference. In MISO the reference price is a demand-weighted average: $MEC_r=\sum_i Demand_i\,LMP_i/\sum_i Demand_i$ (equation 5-9).

| ISO | Loss field | Reference | Evidence |
|---|---|---|---|
| MISO | MLC, equations 5-5 and 5-6 | "fixed market Load distributed Reference Bus". Day-ahead weights are fixed demand bids; real-time weights are the short-term forecast | BPM-002 r27 (effective 2026-09-30) §5.1.1 |
| SPP | MLC, with MEC by Balancing Authority area | "the applicable network Distributed Load Bus" | Protocols 121 (2026-11-03) §4.5.3.1, §4.5.3.1.1 |
| NYISO | $\gamma_{Li}$ | Fixed bus, NYPA Marcy 345 kV | MST (published 2026-10-29) §2.18, §17.1.1 |
| PJM | Loss Price | Load-weighted reference, not a fixed location. M11 and the Operating Agreement describe the loss price in words; the penalty factor equation is the market monitor's | OA Sch. 1 §2.5(c), §5.2.1(c); M11 Rev. 138 §2.5.3.5; Monitoring Analytics Technical Reference, eq. 0-9 and 0-10; 2025 SOM Sec. 11 |
| ISO-NE | Marginal Loss Component | A single Energy Component, identical across 1,207 locations in the live file. The tariff measures losses against "the reference point" and does not say where it is | Section I, I.2.2; MR1 III.2.5(a); live file |
| CAISO | MCL | The rule could not be read. The column name comes from a secondary source | gridstatus `caiso.py` |
| ERCOT | No loss field in the published LMP report | The rule could not be read; it was not confirmed that losses stay out of the price | ERCOT API spec |

### Over-collection

Quadratic losses come with two identities. The injections sum to the losses: $\sum_i P_i=L$. And for a quadratic function, $\sum_i LF_iP_i=2L$. Substitute both into the surplus formula.

::: formul
$$\text{Surplus}=\sum_i LMP_i(d_i-g_i)=-\lambda\sum_i DF_iP_i=-\lambda L+2\lambda L=\lambda L$$

$$\text{Two buses:}\quad \lambda_A=\lambda_B(1-2rf),\qquad \text{Surplus}=rf^2\lambda_B$$
:::

| Term | Meaning | Unit |
|---|---|---|
| $\text{Surplus}$ | Collected from load minus paid to generators | \$ (per hour) |
| $2\lambda L$ | Loss line, at a fixed reference | \$ |
| $-\lambda L$ | Energy line. Generation exceeds load by the amount of losses | \$ |
| $\lambda_A$, $\lambda_B$ | LMP at the generator bus and the load bus | \$/MWh |

This result holds for quadratic losses with no binding constraint. If a constraint binds, the congestion rent $\sum_k\mu_kF_k$ is added to the surplus. Example B shows this with numbers.

### Returning the surplus

::: formul
$$\text{PJM:}\quad Credit_{p,h}=TotalLossCharges_h\times\frac{Load_{p,h}+Exports_{p,h}}{TotalLoad_h+Exports_h}$$

$$\text{MISO:}\quad \text{RT\_LOSS\_DIST\_HR}=\sum_{\text{assets}}\text{MISO\_LOSS\_SURPLUS}\times\text{LP\_FCT}\times\text{LP\_LRS\_FCT}$$

$$\text{MISO\_LOSS\_SURPLUS}=(\text{RT\_OCL}+\text{MISO\_GFAOB\_LS\_RBT}+\text{MISO\_GFACO\_LS\_RBT})\times(-1)$$

$$\text{LP\_FCT}=\frac{\text{LP\_LOSS\_MLC}}{\text{MISO\_LOSS\_MLC}},\qquad \text{LP\_LRS\_FCT}=\frac{\text{WDR\_MTR}}{\text{LP\_WDR\_MTR}}$$

$$\text{LP\_LOSS\_MLC}=\min\Big(\sum_{LP}\text{MLC\_ASSET}+\text{IMPORT\_LOSS\_FCT},\ 0\Big)$$

$$\text{MLC\_ASSET}=(\text{SCLD\_GEN}-\text{WDR\_MTR})\times\text{RT\_LMP\_LS}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $Load_{p,h}$ | The participant's real-time load, de-rated for transmission losses | MWh | M28 §9.4 |
| $TotalLossCharges_h$ | Day-ahead and balancing loss charges, plus the spot market value of losses and an inadvertent interchange adjustment | \$ | M28 §9.4 |
| $Exports_{p,h}$ | Real-time exports that pay for transmission service. Non-firm exports count at the ratio of the non-firm to the firm rate | MWh | M28 §9.4 |
| `RT_OCL` | Real-time over-collected losses | \$ | MS-OP-029 D.2 |
| `MISO_GFAOB_LS_RBT`, `MISO_GFACO_LS_RBT` | Loss rebates already paid on grandfathered agreements: day-ahead Option B schedules, and carved-out transactions in both markets | \$ | MS-OP-029 D.2 |
| `LP_FCT` | The pool's share, weighted by its estimated marginal loss cost | Dimensionless | MS-OP-029 D.2 |
| `LP_LRS_FCT` | The asset's load ratio within the pool | Dimensionless | MS-OP-029 D.2 |
| `WDR_MTR` | Asset withdrawal meter | MWh | MS-OP-029 D.2 |
| `RT_LMP_LS` | Loss component of the real-time LMP | \$/MWh | MS-OP-029 D.2 |

The `min(..., 0)` does this: a pool that paid no net loss component gets zero and receives no share of the surplus. MISO's text says that if no pool is allocated a share, the amount is uplifted to Asset Owners.

| ISO | Who receives it | Source |
|---|---|---|
| PJM | A single pool: real-time load plus exports that pay for transmission | M28 §9.4, Rev. 105 |
| MISO | Loss pools first, then load ratio within each pool | MS-OP-029 r61, D.2 |
| SPP | Settlement Area loss pools, plus a Balancing Authority pool for Hubs and External Interfaces. Shares follow "net RTBM Energy withdrawal" | Settlements Guide 3.1 §2.7.20 |
| NYISO | "Residual loss payments", calculated hourly and credited against the Residual Adjustment in Rate Schedule 1 of the OATT | OATT §16.2.1.2, MST §17.2.1.2 |
| ISO-NE | Marginal Loss Revenue Load Obligation. Participants may elect bilateral transactions into it. Loss Revenue is the sum of the Energy and Loss Charge/Credits | MR1 III.3.2.1(j)-(m) |
| CAISO | Only a 2018 BPA presentation: "marginal losses offset" is an EIM uplift item. No formula | BPA p. 77, secondary |
| ERCOT | Not confirmed | The rule could not be read |

::: dikkat
**The loss line is not the surplus.** At a fixed reference, the loss line is $2\lambda L$ and the energy line is $-\lambda L$. The surplus is their sum. With a distributed reference the lines shift, but the total stays the same. In Example A the lines are \$181.64 and -\$90.74, which sum to \$90.90. ISO-NE's text defines Loss Revenue as the sum of the energy and loss lines, which fits this logic. PJM does the same: M28 §9.4 adds the spot market value of losses, which is negative, to the loss charges before it allocates the total. The market monitor's 2025 figures show it: loss costs of \$1,503.3 million, system energy costs of -\$937.2 million and about -\$1.0 million of other adjustments leave a surplus of \$565.2 million (Table 11-44).
:::

## Example

::: ornek
**What kind of numbers these are.** A, B and C are illustrative, with constructed inputs. The prices in D are real, read again from public files on 2026-12-28. All calculations were run in Python.

**A. Three buses, no congestion (illustrative).** A triangle network with equal reactances. Each line has $r=5\times10^{-5}$ 1/MW. Generator A is at bus 1, \$20, 500 MW. Generator B is at bus 2, \$40, 300 MW. Load is 100 MW at bus 2 and 300 MW at bus 3. The reference is bus 3.

| Line | $S_{1,k}$ | $S_{2,k}$ |
|---|---:|---:|
| 1-2 | 1/3 | -1/3 |
| 1-3 | 2/3 | 1/3 |
| 2-3 | 1/3 | 2/3 |

1. Dispatch. A is cheap and has enough capacity to cover all the load plus losses. The solution is $g_A=404.4375$ MW, $g_B=0$.
2. Net injections: $P=(404.4375,\ -100,\ -300)$. They sum to 4.4375 MW, which equals the losses.
3. Flows: $f_{12}=168.1458$, $f_{13}=236.2917$, $f_{23}=68.1458$ MW.
4. Losses: 1.4137 + 2.7917 + 0.2322 MW, for a total of **4.4375 MW** (the total is taken from unrounded values).
5. $LF_1=0.005605+0.015753+0.002272=0.02363$. $LF_2=-0.005605+0.007876+0.004543=0.00681$. $LF_3=0$.
6. $DF=(0.97637,\ 0.99319,\ 1)$.
7. A is marginal: $\lambda\times0.97637=20$, so $\lambda=$ **\$20.484**. PJM's form gives the same number: $Pf_1=1/0.97637=1.0242$ and $20\times1.0242=20.484$.
8. LMPs: bus 1 **\$20.00**, bus 2 **\$20.3444**, bus 3 **\$20.484**. There is no congestion at all, yet the three prices differ.
9. Check against the exact solution, without linearization: the derivative with respect to load is 20.484 at bus 3 and 20.3444 at bus 2. Raising load by a full 1 MW increases cost by \$20.4847 and \$20.3451. The difference comes from the quadratic term.
10. Quadratic identity: $\sum LF_iP_i=8.8751$ and $2L=8.8751$.

The same prices under two references:

| Bus | LMP | MLC, fixed bus 3 | MLC, distributed across load | $MLSF$, distributed |
|---|---:|---:|---:|---:|
| 1 | 20.0000 | -0.4840 | -0.4491 | 0.02196 |
| 2 | 20.3444 | -0.1396 | -0.1047 | 0.00512 |
| 3 | 20.4840 | 0.0000 | +0.0349 | -0.00171 |
| Energy | | 20.4840 | 20.4491 | |

11. The distributed reference weights are 0.25 at bus 2 and 0.75 at bus 3, giving $MEC=$ \$20.4491. MISO's equation holds: $-0.02196\times20.4491=-0.4491$.
12. Every MLC shifted by +0.0349. The spread between bus 3 and bus 1 is \$0.484 in both columns.
13. Money. Load pays \$8,179.65 and A receives \$8,088.75. The surplus is **\$90.90**, the same as $\lambda L=20.484\times4.4375$.
14. Where the factor of two comes from. On a lossless network, load would pay 400 × \$20 = \$8,000. The difference is \$179.65. The actual fuel cost of the losses is 4.4375 × \$20 = \$88.75. The ratio is 2.02.
15. The lines. With the distributed reference, energy is -\$90.74 and losses +\$181.64. With bus 3 as the reference, energy is -\$90.90 and losses +\$181.80. Both total \$90.90.

**B. Same network, line 1-3 limited to 200 MW (illustrative).** The same loop solves it.

1. Dispatch $g_A=296.999$, $g_B=106.002$ MW. Flows 96.999, 200.000, 103.001 MW. Losses 3.0009 MW.
2. $\lambda=$ \$60.036, $\mu=$ \$58.253. LMPs \$20.00, \$40.00, \$60.036.

| Bus | $\lambda DF_i$ | Congestion | LMP |
|---|---:|---:|---:|
| 1 | 58.8353 | -38.8353 | 20.0000 |
| 2 | 59.4177 | -19.4177 | 40.0000 |
| 3 | 60.0360 | 0.0000 | 60.0360 |

3. Total surplus is \$11,830.76. Of that, \$180.16 is $\lambda L$ and \$11,650.59 is $\mu F=58.253\times200$. The code shows this split.
4. Losses fell from 4.44 MW to 3.00 MW, but $\lambda L$ rose from \$90.90 to \$180.16. The reason is that $\lambda$ nearly tripled. The loss component carries both the physics and the energy price.

**C. Two buses and the rebate (illustrative).** $G_A$ costs $20a+0.01a^2$ and $G_B$ costs $30b+0.01b^2$. Load is 1,000 MW at bus B. Losses are $5\times10^{-5}a^2$.

1. Solution: $a=698.43$, $b=325.96$ MW. Losses 24.39 MW.
2. Average loss 3.4921%, marginal 6.9843%.
3. $LMP_B=$ \$36.5192. $LMP_A=$ \$33.9686, which also equals $36.5192\times(1-0.069843)$.
4. Load pays \$36,519.21 and generators receive \$35,628.50. The surplus is **\$890.71**, which also equals $24.39\times36.5192$.
5. With B as the reference, the loss line is \$1,781.42 and the energy line -\$890.71.
6. PJM form, at a rate of \$0.8907/MWh. Load plus exports are 1,000 MWh.

| Recipient | MWh | Rebate, \$ |
|---|---:|---:|
| LSE1 | 600 | 534.43 |
| LSE2 | 300 | 267.21 |
| Export | 100 | 89.07 |

7. MISO form. Take pool shares of 0.75 and 0.25 (an input). Pool 1 has a at 300 MWh and b at 200 MWh; pool 2 has c at 400 MWh.

| Asset | Pool | `LP_LRS_FCT` | Rebate, \$ | \$/MWh |
|---|---|---:|---:|---:|
| a | 1 | 0.6 | 400.82 | 1.3361 |
| b | 1 | 0.4 | 267.21 | 1.3361 |
| c | 2 | 1.0 | 222.68 | 0.5567 |

The total is again \$890.71. The same surplus comes out as a single rate in PJM's form and varies by pool in MISO's.

**D. Real rows.** MISO day-ahead ex-post, 2026-11-01 HE1. The file has no MEC row; it is found as LMP - MCC - MLC. The result is 27.18 at 2,628 nodes. The last column backs out the implied MLSF.

| Hub | LMP | MCC | MLC | MEC | Implied MLSF |
|---|---:|---:|---:|---:|---:|
| INDIANA.HUB | 33.41 | 4.72 | 1.51 | 27.18 | -0.05556 |
| ILLINOIS.HUB | 28.77 | 1.70 | -0.11 | 27.18 | 0.00405 |
| MINN.HUB | 19.65 | -5.70 | -1.83 | 27.18 | 0.06733 |
| ARKANSAS.HUB | 14.85 | -11.53 | -0.80 | 27.18 | 0.02943 |

1. One MW injected at `INDIANA.HUB` lowers losses, relative to the reference, by 0.056 MW. At `MINN.HUB` it raises them by 0.067 MW.
2. Indiana minus Minnesota: \$13.76 = \$10.42 congestion + \$3.34 losses. Losses are 24.3 percent of the spread.
3. Indiana minus Arkansas: \$18.56 = \$16.25 congestion + \$2.31 losses.

ISO-NE day-ahead, 2026-10-30 HE18:

| Location | LMP | Energy | Congestion | Loss |
|---|---:|---:|---:|---:|
| `.H.INTERNAL_HUB` | 40.35 | 39.97 | 0.01 | 0.37 |
| `UN.ALTRESCO13.8ALTR` | 38.45 | 39.97 | 0.01 | -1.53 |

4. Basis \$38.45 - \$40.35 = **-\$1.90**. The congestion difference is 0.00 and the loss difference -1.90. The FTR pays zero.
5. On the same day, the on-peak (HE08 through HE23) average loss difference was -\$1.028 and the congestion difference 0.000.
:::

::: dikkat
**"I hedged it with an FTR" is true only for congestion.** PJM M06 §6.1: "FTRs do not hedge the FTR owner against payment for losses". ISO-NE's rights also leave losses out. In a hub-to-node basis, the loss difference stays an open position. In the ISO-NE hour above, it is the entire basis.
:::

::: dikkat
**The sign of the MLC does not mean "load pays".** A positive MLC means an injection of one MW at that node lowers losses. A generator at the node gains from a positive MLC and load pays it. A negative MLC works the other way. The sign also depends on the reference: in Example A, bus 3 is 0 under the fixed reference and +0.0349 under the distributed one.
:::

::: dikkat
**Comparing MLCs across ISOs.** NYISO measures against Marcy; MISO and SPP measure against distributed load. The only clean comparison is the spread between two nodes in the same ISO and the same interval. NYISO's published congestion column has the opposite sign: its LBMP training deck writes LBMP = Energy + Loss - Congestion (pp. 8, 32). EIA's copy of the zone prices confirms it. Day-ahead, congestion differed between zones by at least 5 cents in 9,312 hours from January 2024 to June 2025, and in all of them only the reversed sign gave every zone the same energy price. The same holds in 37,327 five-minute real-time intervals of 2025. The loss column is not reversed: in the same files the zones agree only when losses are added as printed.
:::

## Where to find it in the data

::: veri
| System | Report | Loss field | Check |
|---|---|---|---|
| ISO-NE | `WW_DALMP_ISO_YYYYMMDD.csv`, `lmp_rt_final_YYYYMMDD.csv`, `lmp_5min_YYYYMMDD_HH-HH.csv` | `Marginal Loss Component`. `Loss` in the prelim file | Read live |
| MISO | `YYYYMMDD_da_expost_lmp.csv`, `YYYYMMDD_da_exante_lmp.csv`, `..._rt_lmp_final.csv` | Row `Node, Type, Value`, `Value = MLC`, columns `HE 1` through `HE 24` | Read live |
| PJM | Data Miner 2 `da_hrl_lmps`, `rt_hrl_lmps`, `rt_fivemin_hrl_lmps` | `marginal_loss_price_da`, `marginal_loss_price_rt` | Requires a key; not called. Field name from PJM's API guide |
| SPP | `DA-LMP-SL-*.csv`, `RTBM-LMP-SL-*.csv`, `RTBM-LMP-B-*` for buses | `MLC` | Published sample file read |
| NYISO | `damlbmp`, `realtime` CSV | `Marginal Cost Losses ($/MWHr)` | Not opened. Field name from a secondary source |
| CAISO | OASIS `PRC_LMP`, `PRC_INTVL_LMP` | `LMP_TYPE = MCL` | Not opened. Field name from a secondary source |
| ERCOT | `NP6-788-CD`, `NP6-787-CD` | No loss field: `SCEDTimestamp`, `settlementPoint`, `LMP` | API spec read |

**Rebate line items.** On the PJM bill: "Transmission Losses (Day-ahead)", "Transmission Losses (Balancing)" and "Transmission Losses credits" (Manual 29, Rev. 32). In MISO: `RT_LOSS_DIST`, with determinant `LP_FCT`. These items are participant settlement data. For PJM, the market monitor publishes annual totals (2025 SOM, Table 11-44).

**Implied MLSF.** In any file where the energy price is available, back it out with $MLSF_i=-MLC_i/MEC$. In MISO, derive the MEC first. If you find more than one MEC in an hour, the join is wrong; the 2026-11-01 HE1 file has a single value.
:::
