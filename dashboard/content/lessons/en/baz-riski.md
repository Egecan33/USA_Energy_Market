---
id: baz-riski
track: ftr
title: "Hub-to-node basis risk"
minutes: 15
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: []
source_metadata_lang: tr
sources:
  - title: "PJM Manual 6: Financial Transmission Rights, Rev. 35, yürürlük 2026-09-24"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf"
    section: "§1.1, §1.2.2, §6.1 (FTR kayba karşı korumaz), §8.3 (Target Allocation)"
  - title: "Hogan, Financial Transmission Right Formulations, 2002-03-31"
    url: "https://belfercenter.org/sites/default/files/pantheon_files/files/publication/Financial%20Transmission%20Right%20Forumulations.pdf"
    section: "s. 28 (hub üzerinden ayrıştırma)"
  - title: "MISO BPM-004 FTR and ARR, r29, yürürlük 2026-07-31"
    url: "https://cdn.misoenergy.org/BPM-004%20FTR%20and%20ARR49548.zip"
    section: "§4.3(e) (gerçek zaman tıkanıklığına karşı koruma yok)"
  - title: "MISO MS-OP-029 Market Settlements, r61, yürürlük 2026-11-11"
    url: "https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip"
    section: "C.1, s. 140 (yalnız obligation FTR)"
  - title: "MISO BPM-002 Energy and Operating Reserve Markets, r27, yürürlük 2026-09-30"
    url: "https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip"
    section: "§5.1.2 denklem 5-12, s. 203 (hub ağırlığı), s. 40 (ARR zone'u olan Hub CPNode)"
  - title: "ISO-NE Market Rule 1, yürürlük 2026-11-01"
    url: "https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf"
    section: "III.2.8 (hub, aritmetik ortalama), III.5.2.4 (FTR hedefi), III.7.3.4 (on-peak saatleri)"
  - title: "NYISO OATT, Attachment N"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOOATT.pdf"
    section: "20.2.3, Formula N-4 (TCC ödemesi)"
  - title: "NYISO Market Services Tariff, damga 2026-09-16"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "§17.1.1, §17.1.5 (11 zone, yük ağırlıklı ortalama), tanımlar (Trading Hub), §4.5.5"
  - title: "Potomac Economics, 2025 State of the Market Report for ERCOT"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf"
    section: "s. 59-60 (CRR obligation ve option, day-ahead fiyat farkı)"
  - title: "SPP Integrated Marketplace Protocols 121, 2026-11-03"
    url: "https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip"
    section: "4.5.3.1 (BAA başına MEC), 4.5.4.1 (hub ağırlığı önceden belirli ve sabit)"
  - title: "SPP Integrated Marketplace Settlements Calculation Guide 3.1, 2026-09-18"
    url: "https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip"
    section: "§2.6.14 (TCR, day-ahead MCC farkı)"
  - title: "SPP Markets Public Data Guide and Samples v36, 2026-09-17"
    url: "https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip"
    section: "DA-LMP-SL-202601300100.csv (BAA başına MEC)"
  - title: "PJM LMP Hub Definitions, güncelleme 2026-12-16"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/energy/lmp-model-info/lmp-hub-definitions.xlsx"
    section: "12 hub, sabit bara faktörleri"
  - title: "PJM 2026/27 yıllık FTR müzayedesi, Round 4 sonuçları"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/ftr/annual-ftr-auction/2026-2027/2026-2027-annual-auction-round-4-results.xlsx"
    section: "Obligation Nodal Prices RD 4, 24H ve On Peak"
  - title: "ISO-NE day-ahead LMP dosyası, 2026-10-30"
    url: "https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261030.csv"
    section: "HE18, .H.INTERNAL_HUB, UN.ALTRESCO13.8ALTR"
  - title: "MISO day-ahead ex-post LMP dosyası, 2026-10-30"
    url: "https://docs.misoenergy.org/marketreports/20261030_da_expost_lmp.csv"
    section: "HE18, INDIANA.HUB, EAI.WSTMMP.ARR"
  - title: "ICE ürün listesi"
    url: "https://www.ice.com/api/productguide/info/codes/all/csv"
    section: "Elektrik grubu, 2026-12-28'de okundu"
  - title: "ICE AEP Dayton DA Energy + Congestion (ADR)"
    url: "https://www.ice.com/products/81935217"
    section: "Ürün tanımı ve Reference Price A, 2026-12-28'de okundu"
  - title: "EIA Wholesale Electricity and Natural Gas Market Data"
    url: "https://www.eia.gov/electricity/wholesale/"
    section: "ICE elektrik dosyası, Mid C ve Palo Verde"
  - title: "Nodal Exchange power sayfası"
    url: "https://www.nodalexchange.com/products/power/"
    section: "Hub, zone ve düğüm kontratları; LMP, Energy + Congestion ya da Energy uzlaşması"
  - title: "Norton Rose Fulbright, Corporate VPPAs: Risks and Sensitivities, 2020-06"
    url: "https://www.projectfinance.law/publications/2020/june/corporate-vppas-risks-and-sensitivities"
    section: "Hub ve düğüm fiyatı, Ağustos 2019 ERCOT örneği, ikincil kaynak"
  - title: "Bartlett, RFF WP 19-06"
    url: "https://www.rff.org/documents/2008/WP_19-06_Bartlett.pdf"
    section: "PDF s. 11-13 (bank hedge)"
  - title: "PJM Data Miner 2 API Guide"
    url: "https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf"
    section: "da_hrl_lmps alanları"
  - title: "ERCOT api-specs, pubapi-apim-api.json"
    url: "https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json"
    section: "NP4-190-CD (DAM Settlement Point Prices)"
  - title: "gridstatus istemci kodu"
    url: "https://github.com/gridstatus/gridstatus/blob/main/gridstatus/nyiso.py"
    section: "NYISO dosya adları, ikincil kaynak"
  - title: "NYISO LBMP eğitim sunumu, dosya tarihi 2026-10-06"
    url: "https://www.nyiso.com/documents/20142/3037451/3-LMBP.pdf/f7682e03-e921-eaab-09bf-690524b5ade6"
    section: "s. 8 ve 32: LBMP = Energy + Loss - Congestion. 2026-12-28'de ayrı bir oturumda okundu"
  - title: "EIA: NYISO saatlik day-ahead bölge fiyatları, 2025"
    url: "https://www.eia.gov/electricity/wholesalemarkets/csv/nyiso_lmp_da_hr_zones_2025.csv"
    section: "Congestion işaretinin sınaması, 11 bölge, 2024 dosyasıyla birlikte 2024-01-01 ile 2025-06-24 arası. Gerçek zaman: nyiso_lmp_rt_5min_zones_2025Q1 ve 2025Q2"
quiz:
  - q: "Example. A generator has sold at the hub at a fixed 50 dollars/MWh. In a day-ahead hour, the node LMP is 44.00, with congestion -1.50 and losses -0.40. The hub LMP is 47.00, with congestion 0.50 and losses 0.60. The generator holds a node-to-hub FTR equal to its output. Ignore the FTR's cost. What is its revenue per MWh, in dollars?"
    choices: ["47.00", "49.00", "50.00"]
    answer: 1
    why: "Basis is 44 - 47 = -3.00, so unhedged revenue is 47.00. The FTR pays the congestion difference between hub and node: 0.50 - (-1.50) = 2.00. The total is 49.00. Check: F + (loss difference) = 50 + (-0.40 - 0.60) = 49.00. The FTR closes the congestion, and the 1.00 dollar loss difference stays open."
  - q: "Example. A load consumes at its node in real time, and its hub forward also settles in real time. F = 60. The FTR paid the day-ahead congestion difference of 35.93. In real time the congestion difference is 50.00 and the loss difference -4.00. Ignore the FTR's cost. What is the cost per MWh, in dollars?"
    choices: ["56.21", "70.07", "106.00"]
    answer: 1
    why: "Real-time basis is 50 - 4 = 46.00. The cost is 60 + 46 - 35.93 = 70.07. The FTR pays the day-ahead difference, not the real-time one. What stays open is 50 - 35.93 = 14.07 of congestion and -4.00 of losses. 56.21 is right only under day-ahead settlement. 106.00 forgets the FTR's payment."
  - q: "In PJM's 2026/27 Round 4 auction, the 24-hour obligation nodal prices per MW-year were 119,447.12 dollars at WESTERN HUB and 221,222.89 dollars at DOM. What does a WESTERN HUB to DOM FTR cost per MWh (P/T), in dollars?"
    choices: ["11.62", "24.85", "25.25"]
    answer: 0
    why: "A path price is sink minus source: 221,222.89 - 119,447.12 = 101,775.77 dollars per MW-year. A 24-hour product spreads over 8,760 hours: 11.62. 24.85 divides the 24-hour price by the on-peak hours (4,096). 25.25 forgets to subtract the source."
  - q: "An analyst assumes that an ERCOT CRR, like a PJM FTR, pays only the congestion difference. What do the sources support?"
    choices: ["Correct, in every ISO the right pays only the congestion component", "Wrong. An ERCOT CRR pays the day-ahead price difference between sink and source, the whole difference", "Wrong. In ERCOT a CRR pays only the loss difference"]
    answer: 1
    why: "PJM, MISO, ISO-NE, NYISO and SPP pay the congestion component difference. ERCOT's market monitor describes a CRR as the day-ahead price difference between sink and source, so no separate loss term is left open."
  - q: "A price file publishes congestion with the opposite sign, so LMP = energy + losses - published congestion. The column shows -9.00 at the node and -2.00 at the zone. What is the congestion part of node-minus-zone basis, in dollars?"
    choices: ["-7.00", "+7.00", "-11.00"]
    answer: 1
    why: "In such a column negative congestion raises the price. The part is -(-9.00 - (-2.00)) = +7.00. Code that simply subtracts the columns gets the sign backwards. NYISO's posted files work this way. In any new file, compute energy at two locations in the same interval: only the right sign gives the same value at both."
---

Basis is the difference between the price at a node and the price at a hub. A hub is a weighted average of selected nodes. In the US, forward contracts are mostly written at a hub, but a generator is paid at its own node and a load pays at its own node. Whoever fixes a price at the hub hands off outright price risk and takes on basis risk in its place. In real hours the gap can be small or large. In ISO-NE, at HE18 on 2026-10-30 (HE means hour ending), one node's difference was -\$1.90/MWh. In MISO, on the same day and the same hour label, one location's difference was +\$32.14/MWh. The extreme case is harsher: in August 2019 ERCOT's North hub spiked to \$9,000/MWh while node prices were only \$1,000 (secondary source, Norton Rose). This lesson splits basis into two parts and works out, to the dollar, which part an FTR closes.

## How it works

### Where the difference comes from

An LMP (locational marginal price) has three parts: energy, congestion and marginal losses. Within one network the energy part is the same at every node, so it drops out when you subtract the hub from the node. Two things remain: how differently the network's constraints affect the two points, and how differently losses affect them. That is all basis is.

Because a hub is an average, it smooths constraints out. A single node carries the full effect of a constraint. Even a node inside a hub has basis, because the hub is the average of the group, not that node.

### Three layers of the hedge

Three positions sit on top of each other.

1. **The physical position.** A load pays its node's LMP, and a generator is paid its node's LMP.
2. **The hub forward.** It settles against the hub price at a fixed price $F$. It closes outright price risk, but not basis.
3. **The FTR (financial transmission right).** A financial right that pays, per MW, the day-ahead congestion difference from one point to another. No energy has to be delivered. Bought between the hub and the node, it closes the congestion part of basis.

PJM's rule is plain: an FTR does not hedge its owner "against payment for losses" (M06 §6.1). In a position with an FTR, the loss difference stays open. MISO sets a separate limit: an FTR does not protect against congestion charges tied to hourly real-time prices (BPM-004 §4.3(e)). The FTR pays the day-ahead difference. Any quantity that settles in real time is outside this protection.

### Why the hub works

FTRs can be split through a hub. Hogan writes it as $(p_2-p_{HUB})+(p_{HUB}-p_1)=(p_2-p_1)$, and says this supports trading at market hubs. A node-to-hub right plus a hub-to-another-node right pays the same money as a direct node-to-node right. That is why not everyone has to trade at a single node. Liquidity gathers at the hub, and the remaining distance to the node is closed with a separate right.

### Harder for a generator

The bank hedge is a common wind structure in ERCOT. The project is paid at its node, settles the swap at the hub, and owes a fixed hourly volume whether or not it generates (Bartlett, RFF WP 19-06). An FTR is not a full answer here. The FTR's MW are fixed, output varies, and losses stay open as well. Shape and volume are worked out in the lesson "PPAs and virtual PPAs: basis, shape and volume".

### What the forward market offers

On 2026-12-28, ICE's electricity group had futures by hub and by zone, but no product with "Basis" in its name. There is still a separate location product: ICE ADR, AEP Dayton DA Energy + Congestion. It adds Western Hub's day-ahead energy to AEP Dayton's day-ahead congestion, so it contains no losses. ICE listed 12 contracts of this type. Nodal Exchange says it lists "commercially significant hubs, zones, and nodes", and that contracts can settle on the full LMP, on energy plus congestion, or on energy alone. A contract on the full LMP at the node also covers losses. The individual contract specifications were not read.

## Calculation

::: formul
Basis for node $n$ and hub $H$ in hour $h$:

$$B_{n,h}=LMP_{n,h}-LMP_{H,h}=\left(C_{n,h}-C_{H,h}\right)+\left(L_{n,h}-L_{H,h}\right)$$

A hub is a weighted average of nodes:

$$LMP_{H,h}=\sum_{i\in H}w_i\,LMP_{i,h},\qquad \sum_{i}w_i=1$$

Cost per MWh for a load that consumes at the node, buys from the hub at price $F$ and holds a hub-to-node FTR for its full quantity:

$$\text{Cost}_h=F+B_{n,h}-\left(C^{DA}_{n,h}-C^{DA}_{H,h}\right)+\frac{P}{T}=F+\left(L^{DA}_{n,h}-L^{DA}_{H,h}\right)+\frac{P}{T}$$

Revenue per MWh for a generator that produces at the node, sells at the hub at price $F$ and holds a node-to-hub FTR is the mirror image of the same algebra:

$$\text{Revenue}_h=F+B_{n,h}+\left(C^{DA}_{H,h}-C^{DA}_{n,h}\right)-\frac{P}{T}=F+\left(L^{DA}_{n,h}-L^{DA}_{H,h}\right)-\frac{P}{T}$$

If the FTR quantity differs from the load, or the right is underfunded, the hourly dollar amount is:

$$\text{Amount}_h=Q\,(F+B_{n,h})-\rho_h\,q\left(C^{DA}_{n,h}-C^{DA}_{H,h}\right)+q\,\frac{P}{T}$$

If the load and the forward settle in real time, the FTR still pays the day-ahead difference:

$$\text{Cost}_h=F+\left(L^{RT}_{n,h}-L^{RT}_{H,h}\right)+\Bigl[\left(C^{RT}_{n,h}-C^{RT}_{H,h}\right)-\left(C^{DA}_{n,h}-C^{DA}_{H,h}\right)\Bigr]+\frac{P}{T}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $B_{n,h}$ | Node minus hub difference, the basis | \$/MWh | Definition |
| $LMP_{n,h}$, $LMP_{H,h}$ | Node and hub price | \$/MWh | MISO BPM-002 r27 §5.1.2, equation 5-12 |
| $C$ | Congestion component. MCC in MISO | \$/MWh | M06 §8.3 |
| $L$ | Marginal loss component. MLC in MISO | \$/MWh | M06 §6.1: the FTR does not cover it |
| $w_i$ | The node's weight in the hub | Dimensionless | BPM-002 §5.1.2 |
| $F$ | Price fixed at the hub | \$/MWh | Contract |
| $P$ | FTR auction price | \$/MW, for the term | M06 §8.3 |
| $T$ | Number of hours in the product | Hours | Product definition |
| $P/T$ | The FTR's cost per MWh | \$/MWh | Derived |
| $Q$ | Load at the node | MW, MWh for one hour | Position |
| $q$ | FTR quantity | MW | M06 §8.3 |
| $\rho_h$ | Payout ratio. 1 when fully funded | Dimensionless | The funding rule differs by market |
| $DA$, $RT$ | Day-ahead and real-time settlement | Label | Two-settlement system |

The load equation assumes the load settles day-ahead at both the hub and the node. The generator, $\text{Amount}_h$ and RT lines are derived from the same definitions; no tariff writes them in this form.

The markets define the right differently (as of 2026-12-28):

| Market | Right | Pays | Losses | Source |
|---|---|---|---|---|
| PJM | FTR, obligation and option | DA congestion difference | Open | M06 §6.1, §8.3 |
| MISO | FTR, obligation only | DA MCC difference | Not in the payment formula | MS-OP-029 r61 C.1 |
| ISO-NE | FTR | DA Congestion Component difference | Open | MR1 III.5.2.4 |
| NYISO | TCC | $(CCPOW-CCPOI)\times TCCMW$ | The formula has only a congestion term | OATT 20.2.3, Formula N-4 |
| ERCOT | CRR | DA price difference, sink minus source, as the market monitor describes it | No separate loss term is left open | Potomac ERCOT 2025, pp. 59-60. The Protocols did not open |
| SPP | TCR | DA MCC difference | Not in the payment formula | Settlements Guide 3.1 §2.6.14 |
| CAISO | CRR | Not verified: caiso.com refused this network | Not verified | None |

The hub side differs too:

| Market | Hub weights | What it means for basis |
|---|---|---|
| MISO | Pre-determined and fixed for most hubs | Difference against a fixed basket |
| ISO-NE | Arithmetic average of the hub's nodes | Difference against a simple average |
| PJM | Fixed bus factors. 12 hubs in the 2026-12-16 file, 25 buses at `AEP GEN HUB` | Track the definitions file by version |
| NYISO | A "Trading Hub" is a virtual location inside a load zone and is priced at that zone's LBMP. There are 11 zones; a zone price is a load-weighted average | The difference is built against a zone |
| SPP | Fixed in advance. MEC is separate for each BAA (balancing authority area) | The energy term does not cancel between two BAAs |
| ERCOT | Trading hubs exist; weights not verified | Use only the published prices |
| CAISO | Not verified | Check whether the file carries a fourth, greenhouse gas component before you subtract |

In SPP's 2026-01-30 day-ahead sample file, the first hour's MEC was 26.93 in the `SPP` BAA (East) and 23.45 in the `SWPW` BAA (West). At hour ending 08:00 it was 201.86 against 18.61. So the statement "energy cancels" holds in SPP only within one BAA.

Bilateral hubs are a separate matter. Mid C and Palo Verde appear in the ICE data that EIA republishes as volumes and prices, with no LMP split. Basis there is outside this lesson.

::: dikkat
**"I have an FTR" does not mean "my basis is closed".** An FTR pays only the congestion part. In the ISO-NE example, basis is -\$1.90 while the FTR pays 0. The loss difference needs a separate view.

**An obligation cuts both ways.** If the difference is negative, the FTR holder pays. The sign in the formula carries this. But $\rho_h$ applies only to a positive target: PJM always collects a negative target in full (M28 §8.4). With $\rho_h<1$ the formula would also shrink a negative difference, so use $\rho_h=1$ in those hours. Don't calculate only the positive payoff.

**Hour labels.** MISO files are in EST all year. ISO-NE uses local Eastern time. On 2026-10-30, HE18 in the two files is not the same hour. Basis is computed within one file, so this causes no problem there. It does when you compare the two ISOs hour by hour.
:::

## Example

::: ornek
**What kind of numbers.** The prices in B and C are real, and so are the auction prices in E; all were read again on 2026-12-28. A is illustrative. $F$, $P/T$, the MW quantities and the real-time differences are illustrative too. The calculations were run in Python.

**A. Inside the hub (illustrative).** A two-node hub with weights 0.6 and 0.4. Energy is \$35.00.

| Location | Energy | Congestion | Losses | LMP |
|---|---:|---:|---:|---:|
| Node 1 (0.6) | 35.00 | 3.00 | 0.50 | 38.50 |
| Node 2 (0.4) | 35.00 | -2.00 | -0.50 | 32.50 |
| Hub | 35.00 | 1.00 | 0.10 | 36.10 |
| Node $n$ | 35.00 | 7.00 | -1.00 | 41.00 |

1. Hub LMP: 0.6 × 38.50 + 0.4 × 32.50 = 36.10. The components pass through with the same weights: 0.6 × 3.00 + 0.4 × (-2.00) = 1.00 and 0.6 × 0.50 + 0.4 × (-0.50) = 0.10.
2. Basis: 41.00 - 36.10 = **+\$4.90**.
3. Breakdown: congestion 7.00 - 1.00 = +6.00, losses -1.00 - 0.10 = -1.10. Total +4.90. Energy difference 0.

**B. ISO-NE, a real hour, day-ahead, 2026-10-30 HE18.**

| Location | LMP | Energy | Congestion | Losses |
|---|---:|---:|---:|---:|
| `.H.INTERNAL_HUB` | 40.35 | 39.97 | 0.01 | 0.37 |
| `UN.ALTRESCO13.8ALTR` | 38.45 | 39.97 | 0.01 | -1.53 |

1. Check: 39.97 + 0.01 + 0.37 = 40.35 and 39.97 + 0.01 - 1.53 = 38.45. In all 28,968 rows of the file, the components sum to the LMP.
2. Basis: 38.45 - 40.35 = **-\$1.90**.
3. Breakdown: energy 0.00, congestion 0.00, losses -1.53 - 0.37 = -1.90.
4. A generator producing 100 MW at the node that has fixed \$42.00 at the hub (F and MW illustrative): per MWh, 38.45 + 42.00 - 40.35 = \$40.10. That equals $F+B$. It receives \$4,010.00 for the hour, where the fixed price would have been worth \$4,200.00. The difference is -\$190.00.
5. A node-to-hub FTR pays 0 in that hour. The whole difference is losses, and the hedge does nothing.
6. That day's on-peak average (HE08-HE23, 16 hours): hub \$38.13, node \$37.10. Average congestion difference 0.000, average loss difference -1.0281. For the same 100 MW over 16 hours: 100 × 16 × (-1.028125) = **-\$1,645.00**.

**C. MISO, a real hour, day-ahead, 2026-10-30 HE18.**

| Location | LMP | MCC | MLC | MEC (LMP - MCC - MLC) |
|---|---:|---:|---:|---:|
| `INDIANA.HUB` | 77.34 | 6.47 | 1.14 | 69.73 |
| `EAI.WSTMMP.ARR` | 109.48 | 42.40 | -2.65 | 69.73 |

1. MEC is 69.73 on both rows. Energy cancels. The file types `EAI.WSTMMP.ARR` as a hub too: it is an aggregate used for ARRs, not a single generator node. The arithmetic is the same for any two rows.
2. Basis: 109.48 - 77.34 = **+\$32.14**.
3. Breakdown: congestion 42.40 - 6.47 = +35.93, losses -2.65 - 1.14 = -3.79. Total +32.14.
4. A 100 MW load at that location buys from the hub at \$60.00 (F and MW illustrative). Unhedged cost is 60.00 + 32.14 = **\$92.14**, or \$9,214.00 for the hour.
5. A 100 MW hub-to-node FTR pays 35.93, or \$3,593.00 for the hour. Net before the FTR's cost is **\$56.21**, \$5,621.00 for the hour. Check: F plus the loss difference, 60.00 - 3.79 = 56.21.
6. The hedge overshoots, because the loss difference is negative. In this hour that works in the load's favor. Had the loss difference been positive, the load would have paid that amount.
7. Let $P/T$ = \$4.20/MWh (illustrative). Net cost is **\$60.41**, \$6,041.00 for the hour, including \$420.00 of FTR cost.

**D. Too few rights, underfunding, real time (continuing C, illustrative).**

| Case | FTR revenue | FTR cost | Total | Per MWh |
|---|---:|---:|---:|---:|
| $Q=100$, $q=60$, $\rho=1$ | \$2,155.80 | \$252.00 | \$7,310.20 | \$73.10 |
| $Q=100$, $q=100$, $\rho=0.95$ | \$3,413.35 | \$420.00 | \$6,220.65 | \$62.21 |

1. In this hour a quantity shortfall cost far more than underfunding. With 40 MW left open, the cost per MWh rose from \$60.41 to \$73.10. Underfunding of 5% raised it to \$62.21.
2. Had the same spread been reversed, at -35.93, a 100 MW obligation would have paid \$3,593.00 for the hour.
3. Let the load settle in real time, with a real-time congestion difference of 50.00 and a loss difference of -4.00. Basis is +46.00. Cost is 60.00 + 46.00 - 35.93 + 4.20 = **\$74.27**.
4. Check: 60.00 - 4.00 + (50.00 - 35.93) + 4.20 = 74.27. Open congestion is \$14.07.

**E. $P/T$ from a real number (PJM 2026/27, Round 4).** Nodal prices, \$/MW-year, 24 hours: `WESTERN HUB` 119,447.12, `DOM` 221,222.89.

1. Path price is sink minus source: 221,222.89 - 119,447.12 = \$101,775.77/MW-year.
2. Divided over 8,760 hours, that is **\$11.62/MWh**. The on-peak-only product is 63,753.42 \$/MW-year, which over 4,096 hours is **\$15.56/MWh**.
3. This number is what the market charges for a year of congestion difference on that path. That price is the cost of the hedge, and it adds to the forward price.
:::

## Where to find it in the data

::: veri
No field is published as basis. You pull two rows for the same hour and subtract.

| System | Report | Field |
|---|---|---|
| ISO-NE | `WW_DALMP_ISO_YYYYMMDD.csv`, the `.H.INTERNAL_HUB` row and the node row | `Locational Marginal Price`, `Energy Component`, `Congestion Component`, `Marginal Loss Component` |
| MISO | `YYYYMMDD_da_expost_lmp.csv`, the hub's row and the node row | `Node`, `Type`, `Value` (`LMP`, `MCC`, `MLC`), `HE 1` - `HE 24`. MEC is not a row |
| PJM | Data Miner 2 `da_hrl_lmps`, by `pnode_id` | `congestion_price_da`, `marginal_loss_price_da`, `total_lmp_da` |
| SPP | `DA-LMP-SL-YYYYMMDDHHMM.csv` | `BAA`, `Settlement Location`, `LMP`, `MLC`, `MCC`, `MEC` |
| PJM FTR | `2026-2027-annual-auction-round-4-results.xlsx`, sheet `Obligation Nodal Prices RD 4` | `Node`, `PNODEID`, `Period Type`, 24H, On Peak, Wknd On Peak, Daily Off Peak |
| NYISO | `damlbmp`, `realtime` | `LBMP ($/MWHr)`, `Marginal Cost Losses ($/MWHr)`, `Marginal Cost Congestion ($/MWHr)` |
| ERCOT | NP4-190-CD, DAM Settlement Point Prices | One price per settlement point, no component split |
| Forward | ICE product list, EIA's ICE file, Nodal Exchange | Hub and zone names |

**Access, 2026-12-28.** The ISO-NE, MISO and PJM auction files and SPP's sample files opened. PJM's `api.pjm.com` returned 403; its field names come from PJM's API guide. The ERCOT report number comes from ERCOT's api-specs file. NYISO's site did not open, so its file and column names come from the gridstatus code (secondary source).
:::

::: dikkat
**Check NYISO's sign.** The tariff adds congestion to the price like every other ISO (MST §17.1.1). The posted files carry the opposite sign: NYISO's LBMP training deck writes LBMP = Energy + Loss - Congestion (pp. 8, 32). EIA's copy of the zone prices confirms it. Day-ahead, congestion differed between zones by at least 5 cents in 9,312 hours from January 2024 to June 2025, and in all of them only the minus sign gave every zone the same energy price. The same holds in 37,327 five-minute real-time intervals of 2025. So flip the congestion difference. In a new file, compute energy for two locations in the same interval first; the right sign gives the same value at both.

**Don't decide from one hour.** B and C are two hours, not statistics. To see how basis is distributed, you need the hourly series for your own node.
:::
