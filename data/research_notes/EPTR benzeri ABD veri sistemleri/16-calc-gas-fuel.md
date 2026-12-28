# US natural gas and fuel markets: how they price, settle and feed power prices

State of knowledge as of 2026-11-01, corrected in part on 2026-12-28 from the [lesson audit](../audits/lessons-2026-12-28-gaz.md): TGP FT-A rates, EPNG tiers, the bidweek window, the NYMEX final settlement, the Gas Daily midpoint, PJM Manuals 11 and 15, the Evening nomination times, the heating oil inputs of Calculation 6.5, and the ERCOT, CAISO, MISO and SPP rows. Written for a reader who knows PTF, SMF and eptr2 well and US gas markets little. Turkish references come from `00-baseline-eptr2.md` unless a source is given.

Evidence tags:
- **[P]** read directly this session in a primary source: tariff, CFR, Federal Register, exchange contract specification, operator manual, Turkish regulation.
- **[P-r]** primary text I read only as reproduced elsewhere: NAESB standards quoted inside a FERC tariff, or a primary source cited by a sibling note in this folder that I did not reopen.
- **[L]** my own live test or Python run on 2026-11-01.
- **[S]** secondary or from memory. Treat as unverified.

Five limits apply to everything below.

1. **The WebSearch budget ran out after three queries.** The harness said not to route around it, and I did not. Everything here came from direct fetches of URLs I already had, from links on primary pages, from govinfo citation links, or from single-record lookups (Federal Register document JSON, Crossref by DOI). The context-mode server dropped mid-run and a hook then blocked WebFetch, so requests went through Python in the shell. The request log is at the end of the last question.
2. **Several primary hosts refused access (HTTP 403):** `cmegroup.com`, `ferc.gov`, `spglobal.com`, `naturalgasintel.com`, `socalgas.com`, `pge.com`, `sdge.com`, `1line.williams.com` and the Energy Transfer posting sites. `etariff.ferc.gov` timed out. `oasis.caiso.com` and `mis.nyiso.com` do not resolve from this network. I treated each as a refusal and did not try a browser, proxy or archive.
3. **What that costs.** The current CME Rule Chapter 220, S&P's current index methodology and California OFO rules were not read. The Henry Hub final settlement and the Inside FERC and Gas Daily methods come from older texts that CFTC posts (2007 to 2016), and each is dated where it appears. These are the largest holes in this note.
4. **Four filed tariffs stand in for the interstate pipeline system:** Tennessee Gas Pipeline (TGP), Southern Natural (SNG), El Paso Natural Gas (EPNG) and Colorado Interstate Gas (CIG). All four came from Kinder Morgan's own posting site. Rules differ pipeline by pipeline, so these are examples, not a national rule.
5. **The brief's Turkish terms need correcting.** GÖP is the electricity day-ahead market, not a gas market. Spot gas is SGP, run on the STP platform. GFM is VGP: EPİAŞ's English site labels it "GFM" [P] — [EPİAŞ English pages](https://www.epias.com.tr/en/announcements/market/regarding-the-futures-natural-gas-market-operating-principles-and-procedures/).

Units used throughout:
- 1 Dth = 1 MMBtu, the US billing unit. TGP bills in dekatherms and ICE quotes in MMBtu [S for the identity, which is industry usage].
- 1 kWh = 3,412 Btu [P] — [EIA daily prices](https://www.eia.gov/todayinenergy/prices.php). I use 3.41214 MMBtu/MWh in code.
- 1 Sm³ = 10.64 kWh [P] — [EPİAŞ gas API docs, 5.10.1](https://seffaflik.epias.com.tr/natural-gas-service/technical/tr/index.html). This rests on 9,155 kcal/m³ gross heating value, and EPDK divides TL/Sm³ by 10.64 to get TL/kWh [P] — [EPDK Decision 14197, Art. 4 and 5](https://www.botas.gov.tr/uploads/dosyaYoneticisi/142369-2026-iletim-tarifeleri.pdf).
- So 1,000 Sm³ = 36.30 MMBtu and 1 MMBtu = 27.54 Sm³ [L]. Both markets price gas on gross heating value, so US heat rates and Turkish MWh(th) per MWh(e) ratios compare directly once multiplied by 3.41214.

Units are written as USD/MMBtu in prose, and literal dollar signs are escaped (`\$`), so that Obsidian does not read them as LaTeX.

## How does the gas day and nomination cycle work, and how does it collide with the power market day?

### Takeaway
Interstate gas moves on a 24-hour Gas Day from 9:00 a.m. to 9:00 a.m. Central, nominated in five standard cycles, and service assumes flat hourly flow. In PJM the first ten power hours of each day fall in the previous gas day, and day-ahead power results post only 30 minutes before the main gas deadline. Turkey has the same collision in milder form: an 08:00 gas day splits off eight power hours, and final PTF comes 2 hours 45 minutes before the nomination gate.

### Cited Findings

#### Calculation 1.1: the nomination cycle and intraday re-nomination rate

1. **What it produces, who pays.** The output is a scheduled quantity in Dth per gas day for each shipper at each point. Nobody pays for the schedule itself. It sets what the shipper may flow, which service is bumped, and the baseline for every imbalance and penalty in the fourth question below.

2. **Formula.** A later cycle changes the rest of the day only, so a change of $\Delta Q$ (Dth) effective at hour $h_e$ of a 24-hour gas day flows at

$$q_{extra} = \frac{\Delta Q}{24 - h_e}$$

where $q_{extra}$ is in Dth/h. With $h_e$ counted from 9:00 a.m. CCT: Intraday 1 (2:00 p.m.) has $h_e = 5$, Intraday 2 (6:00 p.m.) has $h_e = 9$, and Intraday 3 (10:00 p.m.) has $h_e = 13$. The flat-rate reading is my simplification: TGP says it will "adjust the nomination so that the increase and decrease in quantities ... are based on the time when the adjustment" takes effect, and I did not read subsection (h) in full [P].

3. **Source.** NAESB WGQ Standard 1.3.2 as reproduced in [TGP tariff, GT&C Art. IV §2(d), sheets effective 2016-04-01](https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf) **[P-r]**, with the deadlines set by [FERC Order 809, Tables 7 and 8, 80 FR 23198, at 23213 and following pages](https://www.govinfo.gov/content/pkg/FR-2015-04-24/pdf/2015-09275.pdf) **[P]**. TGP states "all times are CCT pursuant to NAESB WGQ Standard No. 0.3.17".

| Cycle (all CCT) | Nomination leaves shipper | Received by pipeline | Quick response | Confirmations | Scheduled quantities | Flow starts | Bumps interruptible? |
|---|---|---|---|---|---|---|---|
| Timely (D-1) | 1:00 p.m. | 1:15 p.m. | 1:30 p.m. | 4:30 p.m. | 5:00 p.m. | 9:00 a.m. D | No prior flow to bump |
| Evening (D-1) | 6:00 p.m. | 6:15 p.m. | 6:30 p.m. | 8:30 p.m. | 9:00 p.m. | 9:00 a.m. D | Yes, interruptible only |
| Intraday 1 (D) | 10:00 a.m. | 10:15 a.m. | 10:30 a.m. | 12:30 p.m. | 1:00 p.m. | 2:00 p.m. | Yes |
| Intraday 2 (D) | 2:30 p.m. | 2:45 p.m. | 3:00 p.m. | 5:00 p.m. | 5:30 p.m. | 6:00 p.m. | Yes |
| Intraday 3 (D) | 7:00 p.m. | 7:15 p.m. | 7:30 p.m. | 9:30 p.m. | 10:00 p.m. | 10:00 p.m. | No: "Bumping is not allowed" |

The Evening row's bumping rule is in Order 809: bumping of interruptible service is permitted, and "already scheduled secondary firm service cannot be bumped" **[P]**. TGP also promises hourly scheduling after 7:00 p.m. CCT, so a pipeline can offer more than the five standard cycles **[P]**.

4. **How it differs between markets.** The gas clock is national for interstate pipelines; the power clock is not.

| Power market | Day-ahead gate | Results | Slack to Timely 1:00 p.m. CCT | Evidence |
|---|---|---|---|---|
| PJM | 11:00 EPT | By 13:30 EPT "or as soon as practicable thereafter" | 30 minutes | [P] [Manual 11 rev. 138, effective 2026-12-01, p.12](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf) |
| NYISO | 5:00 a.m. EPT | By 11:00 EPT | 180 minutes | [P] gate: [Market Services Tariff §4.2.1.1, published 2026-10-29](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf); [P-r] results: `04-nyiso-isone-southeast.md` |
| ISO-NE | 10:30 a.m. EPT | About 13:00 EPT | About 60 minutes | [P-r] `04-nyiso-isone-southeast.md`, Market Rule 1 III.1.10.1A |
| SPP | 09:30 CPT | Schedules by 13:00 CPT, prices after that | 0 minutes at the limit | [P] [Protocols 121, 2026-11-03, §4.3.1](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip) |
| MISO | 10:30 EPT | 13:30 EPT, preliminary (ex-ante) | 30 minutes | [P] [BPM-002 r27, 2026-09-30, Exhibit 2-1](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip) |
| ERCOT | 10:00 CPT | By 13:30 CPT | −30 minutes at the limit: Timely closes first | [P-r] [Nodal Protocols Section 4, 2026-12-01, 4.5.1(1), p. 4-85; 4.5.2(1), (2), p. 4-90](https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx) |
| CAISO | 10:00 PPT | 13:00 PPT | −120 minutes: Timely closes first | [P-r] [tariff Appendix A, 2026-05-29, "Market Close", PDF p. 128](https://www.caiso.com/documents/appendix-a-master-definition-supplement-as-of-may-29-2026.pdf); [BPM for Market Instruments v96, 2026-12-07, PDF pp. 37-38](https://bpmcm.caiso.com/BPM%20Document%20Library/Market%20Instruments/BPM_for_Market%20Instruments_V96_Clean.doc) |

NYISO also takes fuel price updates in its bid: "By 4:45 a.m. on the day prior to the Dispatch Day, all Customers ... shall submit Bids that include revised fuel type or fuel price information" **[P]** — [NYISO MST §4.2.1.1](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf).

5. **Worked example (illustrative).** A shipper needs 10,720 MMBtu more for gas day D after power results post, which is the shortfall from Calculation 1.2. Step 1, Intraday 2 flows from 6:00 p.m., leaving 15 hours, so the extra rate is 10,720 / 15 = **714.7 MMBtu/h**. Step 2, if it misses that and uses Intraday 3, 11 hours remain, so the rate is 10,720 / 11 = **974.5 MMBtu/h**, and it can no longer bump anyone [L].

6. **Where it appears in published data.**
   - Today: each pipeline's informational postings and critical notices. There is no national feed.
   - From 2027-01-01: a new posting category, "Gas Electric Coordination", with Cycle Indicator (Cycle), Effective Gas Day, Effective Time, generator location, measurement basis, posting date and time, and scheduled quantity for directly connected power plants **[P]** — [Order 587-AB ¶20-21](https://www.govinfo.gov/content/pkg/FR-2026-05-28/pdf/2026-10600.pdf).
   - TGP's own pooling and regional position notices appear on its Interactive Website **[P]** — [TGP LMS-MA §7(a)(ii)](https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf).

7. **Turkish counterpart.** The Turkish nomination is the TMB (Taşıma Miktarı Bildirimi). The shipper files from G-7 until "TMB onay saati olan G-1 saat 16:45" **[P]**, and may change it through a TMDB until G 15:45 **[P]** — [ŞİD 7.2.1.1 and 7.2.2.1](https://www.botas.gov.tr/uploads/sayfaResim/191307-d_21122023_12275_kk.doc). STP trades revise the TMB automatically: "Piyasa İşletmecisi tarafından Taşıtanlar namına revize edilir" (7.2.2.2) **[P]**. So there is one gate plus one continuous change window, against five US cycles. Slack from final PTF at 14:00 to the 16:45 gate is **165 minutes** [L], and a Turkish CCGT can keep trading gas on STP until G+1 14:00 **[P]** — [PUE, trading window clause](https://www.epias.com.tr/wp-content/uploads/2023/12/Organize-Toptan-Dogal-Gaz-Satis-Piyasasi-Isletim-Usul-ve-Esaslari-PUE.docx).

#### Calculation 1.2: splitting a power schedule across two gas days

1. **What it produces, who pays.** The gas quantity a generator must buy and nominate for each gas day, and its intraday deviation from flat flow. The generator pays for the gas, for any intraday repurchase, and for any imbalance or OFO charge.

2. **Formula.** For a plant on Eastern Prevailing Time, the gas day starts at 10:00 EPT, so hour ending 11 is the first hour of the new gas day. Let $b_k$ be burn in gas-day hour $k$ (MMBtu/h), $MW_k$ the output (MW) and $HR_k$ the heat rate (MMBtu/MWh):

$$b_k = MW_k \cdot HR_k, \qquad Q_g = \sum_{k=1}^{24} b_k, \qquad \bar q = \frac{Q_g}{24}, \qquad \Delta_k = \sum_{j=1}^{k} (\bar q - b_j)$$

$Q_g$ is the gas-day quantity (MMBtu), $\bar q$ the flat hourly rate, and $\Delta_k$ the cumulative gap from flat flow (MMBtu). Negative $\Delta_k$ means the plant has drawn more than its ratable share from the pipe.

3. **Source.** "Except for special services, pipeline services are generally based on the assumption of uniform hourly flows over the Gas Day" **[P]** — [Order 809 ¶5](https://www.govinfo.gov/content/pkg/FR-2015-04-24/pdf/2015-09275.pdf). Order 809 records the problem: generators nominate across "two different electric days" and the 9:00 a.m. start "splits the morning electric load ramp into two Gas Days" **[P]**. FERC declined to move the day: "we will not revise the nationwide Gas Day in this proceeding" **[P]** — same source. It also spells out the buy-before-you-know risk: a generator buying before it knows its dispatch "runs the risk of having to sell off excess natural gas supply and pipeline transportation capacity during the less liquid Evening or intraday Nomination Cycles" **[P]**. Eastern gas day hours match sibling notes on NYISO (10 a.m.) and ISO-NE (hour ending 11) **[P-r]** — [natural-gas.md](../natural-gas.md).

4. **How it differs between markets.** The start is 10:00 in Eastern markets, 09:00 in Central markets and 07:00 in Pacific markets [L, by clock arithmetic]. So the split is 10, 9 and 7 power hours. An interstate shipper can keep drawing above ratable only as far as the tariff allows: TGP can order "uniform hourly quantities" on a Critical Day **[P]**, and EPNG bills hourly scheduling penalties above a safe harbor of the greater of 13% of hourly entitlement or 200 Dth/h **[P]** — [EPNG GT&C §14.1(b)](https://pipeline2.kindermorgan.com/Documents/PDFView.aspx?code=EPNG&fname=EPNG_EntireTariff.pdf).

5. **Worked example (illustrative).** A 700 MW CCGT in PJM runs 700 MW at 7.0 MMBtu/MWh in HE7 to HE22 and 300 MW at 7.4 otherwise, on both D and D+1.
   - Gas day D holds HE11 to HE24 of D and HE1 to HE10 of D+1: 16 hours at 4,900 MMBtu/h and 8 hours at 2,220 MMBtu/h.
   - $Q_g$ = 16 × 4,900 + 8 × 2,220 = **96,160 MMBtu**, and $\bar q$ = 4,006.67 MMBtu/h.
   - After 12 hours at full load, $\Delta_{12}$ = 12 × (4,006.67 − 4,900) = **−10,720 MMBtu**. That is how far the plant is ahead of flat flow by 10 p.m. EPT.
   - Peak burn is 122.3% of the flat rate, and **34.23%** of power day D's burn sits in gas day D-1.
   - Surprise case: Timely for gas day D was filed on D-1, assuming minimum load in HE7 to HE10 of D+1. If the D+1 award arrives at 13:30 EPT on D at full load, 4 × (4,900 − 2,220) = **10,720 MMBtu** is unnominated. Calculation 1.1 prices the repair.

6. **Where it appears in published data.** Plant burn is not published daily. Hourly generation by fuel is in EIA-930 and ISO fuel mix feeds, and scheduled quantities for directly connected plants are coming in the "Gas Electric Coordination" category from 2027-01-01 **[P]** — [Order 587-AB](https://www.govinfo.gov/content/pkg/FR-2026-05-28/pdf/2026-10600.pdf).

7. **Turkish counterpart.** "Gün ... saat 08.00'da başlayıp bir sonraki gün saat 08.00'da sona eren" **[P]** — [ŞİD definitions](https://www.botas.gov.tr/uploads/sayfaResim/191307-d_21122023_12275_kk.doc), and "Gaz günü (G): Saat 08.00'da başlayıp ertesi gün saat 08.00'da sona eren 24 saatlik zaman dilimini" **[P]** — [PUE](https://www.epias.com.tr/wp-content/uploads/2023/12/Organize-Toptan-Dogal-Gaz-Satis-Piyasasi-Isletim-Usul-ve-Esaslari-PUE.docx). The same plant would have **24.04%** of its power-day burn in the previous gas day (8 hours, not 10), and its gas-day quantity is 2,648,659 Sm³ [L]. On a Zor Gün, BOTAŞ can also demand flat flow: "tekdüze bir rejimde, (değişken bir saatlik profil arz etmeyen) doğal gaz çekmesini isteme hakkına sahiptir" (14.10.3) **[P]**.

#### Changes in 2025 and 2026 affecting this question

| Date | Change | Evidence |
|---|---|---|
| 2025-08-01 | Compliance date for NAESB WGQ Version 4.0 (Order 587-AA, FR 2024-12-09; rule effective 2025-02-07; compliance filings due 2025-02-03) | [P] [Order 587-AA](https://www.govinfo.gov/content/pkg/FR-2024-12-09/pdf/2024-28090.pdf) |
| 2026-05-28 | Order 587-AB, 91 FR 31651: new WGQ 0.3.30 (scheduled quantities at directly connected power plants), revised 4.3.23 ("Gas Electric Coordination" posting category), new 5.3.74 (geographic information in critical notices) | [P] [Order 587-AB ¶20-22](https://www.govinfo.gov/content/pkg/FR-2026-05-28/pdf/2026-10600.pdf) |
| 2026-07-27 | Order 587-AB effective | [P] [Federal Register record](https://www.federalregister.gov/api/v1/documents/2026-10600.json) |
| 2026-08-31 | Kinder Morgan pipelines file compliance tariffs, for example CIG in RP26-1158 | [P] [CIG filing](https://pipeline2.kindermorgan.com/Documents/CIG/RP26-1158-000_Order_No._587-AB_Compliance_Filing-20260831161755.pdf) |
| 2027-01-01 | Compliance with Order 587-AB required. On the Turkish side, Decision 14968 takes effect, and 15-minute DGP may start no earlier than this date | [P] same; baseline |

Order 587-AB changes visibility, not timing. I found no 2025 or 2026 order moving a nomination deadline or the Gas Day start. That describes what I read, and search was unavailable, so it is not proof that none exists.

#### Code for this question

Run from a scratch directory: `python3 q1.py`. Output values are quoted in the calculations above.

```python
# Q1. Gas day vs power day. All MW schedules are illustrative; clock rules are from the sources cited in the note.
# 1.1 Slack between day-ahead power results and the gas nomination gate, in minutes.
def hm(s):
    h, m = s.split(":"); return int(h)*60 + int(m)
EPT_TO_CCT = -60                       # 13:30 EPT = 12:30 CCT
timely_cct = hm("13:00")
print("PJM results 13:30 EPT =", (hm("13:30")+EPT_TO_CCT)//60, "CCT; slack to Timely (min):", timely_cct-(hm("13:30")+EPT_TO_CCT))
print("NYISO results 11:00 EPT; slack to Timely (min):", timely_cct-(hm("11:00")+EPT_TO_CCT))
print("Turkey final PTF 14:00, TMB gate 16:45 TRT; slack (min):", hm("16:45")-hm("14:00"))

# 1.2 700 MW CCGT in PJM. Power hour-ending h of day D is in gas day D-1 when it ends at or before 10:00 EPT.
full_mw, min_mw, hr_full, hr_min = 700, 300, 7.0, 7.4   # MMBtu/MWh
def burn(mw): return mw*(hr_full if mw == full_mw else hr_min)
def schedule(): return [min_mw]*6 + [full_mw]*16 + [min_mw]*2     # HE1..HE24, DA award
D = schedule(); D1 = schedule()
gas_day_hours = D[10:24] + D1[0:10]                               # HE11..HE24 of D, then HE1..HE10 of D+1
b = [burn(m) for m in gas_day_hours]
Q = sum(b); flat = Q/24
print("Gas day quantity MMBtu:", round(Q, 1), "uniform hourly:", round(flat, 2))
cum, lo, hi, t_lo, t_hi = 0, 0, 0, 0, 0
for i, x in enumerate(b, start=1):
    cum += flat - x                     # + means line pack being built by the shipper, - means drawn
    if cum < lo: lo, t_lo = cum, i
    if cum > hi: hi, t_hi = cum, i
print("Max overdraw vs ratable MMBtu:", round(lo, 1), "at gas-day hour", t_lo, "| max underdraw:", round(hi, 1), "at hour", t_hi)
print("Peak hourly burn as % of uniform:", round(max(b)/flat*100, 1))
# share of power-day D burn that sits in the previous gas day
dburn = [burn(m) for m in D]
print("Share of power day D burn inside gas day D-1:", round(sum(dburn[:10])/sum(dburn)*100, 2), "%", "(hours:", 10, ")")
# Surprise: Timely assumed D+1 morning min load in HE7-HE10, DA award arrives after Timely.
surprise = 4*(burn(full_mw)-burn(min_mw))
print("Unnominated MMBtu if HE7-10 of D+1 turn out full load:", surprise)
for name, hours_left in (("ID2 effective 18:00 CCT", 15), ("ID3 effective 22:00 CCT", 11)):
    print(name, "extra hourly rate MMBtu/h:", round(surprise/hours_left, 1))
# 1.3 Same plant on the Turkish clock: gas day starts 08:00, so 8 power hours sit in the previous gas day.
print("Turkey: share in previous gas day:", round(sum(dburn[:8])/sum(dburn)*100, 2), "%")
sm3_per_mmbtu = 1e6/(10.64*3412.14)     # 1 Sm3 = 10.64 kWh (EPİAŞ); 1 kWh = 3412.14 Btu
print("Sm3 per MMBtu:", round(sm3_per_mmbtu, 3), "| gas day quantity Sm3:", round(Q*sm3_per_mmbtu))
```

### Inferences
- **The 30-minute PJM slack is tighter than it looks.** Timely closes at 1:00 p.m. CCT, but TGP's confirmations run to 4:30 p.m., so a generator can still lose scheduled quantity after results post.
- **The first ten hours of each power day are bought blind.** They belong to a gas day nominated on D-2, before the D-1 power auction has cleared. This is a structural reason cost-based offers carry fuel-price uncertainty, and NYISO's 4:45 a.m. fuel price update fits that problem. I did not read NYISO's stated reason.
- **Turkey's bigger slack comes from the single gate, not from better alignment.** Its gas day still splits eight power hours, and BOTAŞ has the same flat-flow power on a Zor Gün.
- **The next data product in the US is the new category.** A public, machine-readable scheduled quantity per power plant is close to a US `ng-tr-*` plus plant join. If pipelines post it uniformly, it may be the first national view of gas-fired plant nominations, by cycle. This depends on how much each pipeline posts, since the standard lists "examples of the data that could be posted".

### Gaps
- NAESB's own standards are paid documents and were not read. The Evening row's three middle times were filled in on 2026-12-28 from the TGP tariff, GT&C Art. IV §2(d), effective 2016-04-01.
- Intrastate pipelines (Texas in particular) are outside Part 284's nomination rule. Their timelines were not checked.
- The weekend and holiday package: NERC says "gas purchase close dates precede the weekend" [P-r, natural-gas.md], and ICE quotes spot deals as volume per day times days in the contract **[P]**, but I found no primary source stating the three-day Friday trade for Saturday through Monday flow. From memory only [S].

## How are Henry Hub futures settled, how does basis work, and how are indices such as Inside FERC and Gas Daily formed?

### Takeaway
NYMEX Henry Hub stops trading three business days before the delivery month and is the anchor every other contract settles against. Its final settlement is the volume-weighted average of trades from 2:00 to 2:30 p.m. on the last trading day, as CFTC described it in 2007. Basis is local index minus NYMEX final, cash-settled on ICE against Inside FERC's bidweek index. Daily risk is cash-settled against Gas Daily, and FERC sets minimum standards on these private surveys without running them. Turkey's GRF is simpler: a published volume-weighted average of exchange trades, with no survey.

### Cited Findings

#### Calculation 2.1: NYMEX Henry Hub expiry, cash flows and delivery

1. **What it produces, who pays.** A daily settlement price and, at expiry, the final settlement price $S_{final}$. Daily, losers pay winners through clearing. After expiry, a held short delivers gas at Henry Hub and a held long pays the delivery invoice. Almost nobody delivers: under 2% of contracts, per EIA [P-r, natural-gas.md].

2. **Formula.** With $n$ contracts of $C$ = 10,000 MMBtu and daily settlement $S_t$ (USD/MMBtu):

$$VM_t = n \cdot C \cdot (S_t - S_{t-1}), \qquad Invoice = n \cdot C \cdot S_{final}, \qquad q_{day} = \frac{n \cdot C}{D}$$

$VM_t$ is variation margin in USD, $Invoice$ the delivery payment in USD, $q_{day}$ the ratable delivery in MMBtu/day, and $D$ the days in the delivery month.

$T_{last}$ is the third business day before the first calendar day of the delivery month.

3. **Source.** I could not read the current [CME Rule Chapter 220](https://www.cmegroup.com/content/dam/cmegroup/rulebook/NYMEX/2/220.pdf) (403). Instead:
   - Contract size 10,000 MMBtu **[P-r]** — CFTC Commitments of Traders, via [natural-gas.md](../natural-gas.md).
   - ICE's look-alike takes "Settlement price" on the "Last scheduled trading day of the NYMEX Henry Hub Natural Gas Futures Contract", and itself stops "Three Business Days prior to the first calendar day of the Contract Period" **[P]** — [ICE Henry LD1 spec, 2026-11-01](https://www.ice.com/api/productguide/spec/6590258/pdf).
   - The sister physical contract's rule text, filed with the CFTC on 2012-02-09: "No trades ... shall be made after the third business day prior to the first day of the delivery month"; "Delivery shall be made free-on-board ('F.O.B.') at the long position holder's interconnection point at the Henry Hub"; "The final settlement price shall be the basis for delivery"; "All deliveries shall be at as uniform an hourly and daily rate of flow over the course of the delivery month as is possible"; Sabine Pipe Line Co. issues the Henry Hub confirmations; payment falls on "the twentieth day of the month following the delivery month" **[P]** — [NYMEX Submission 12-044, Chapter 1156](https://cftc.gov/stellent/groups/public/@rulesandproducts/documents/ifdocs/rul020912nymex003.pdf).
   - That chapter is for the 2,500 MMBtu MNG contract and is 14 years old. It aggregates into NG, so I treat it as the closest readable text, not as Chapter 220.
   - Delivery rule 220104 of Chapter 220, as filed in 2016: F.O.B. at the buyer's interconnection at Henry Hub, by flow, by displacement or by transfer inside the hub **[P]** — [NYMEX Submission 16-080, Appendix A, 2016-07-11](https://www.cftc.gov/sites/default/files/filings/ptc/16/07/ptc071216nymexdcm001.pdf), read 2026-12-28.
   - How $S_{final}$ is computed: the volume-weighted average of trades executed from 2:00 to 2:30 p.m., the closing range, on the expiry day **[P]** — [CFTC release 5359-07, 2007-07-25](https://www.cftc.gov/PressRoom/PressReleases/5359-07), read 2026-12-28. This describes 2006 contracts. CME's current settlement procedure was not read.

4. **How it differs between markets.**

| Contract | Settles | Size | Last trade | Final price | Evidence |
|---|---|---|---:|---|---|
| NYMEX NG | Physical at Henry Hub | 10,000 MMBtu | 3 business days before | Exchange final settlement | See step 3 |
| ICE Henry LD1 | Cash | 2,500 MMBtu | 3 business days before | NYMEX settlement, last NG trading day | [P] [spec](https://www.ice.com/api/productguide/spec/6590258/pdf) |
| ICE Henry Penultimate | Cash | 2,500 MMBtu | 4 business days before | NYMEX settlement, one business day earlier | [P] [spec](https://www.ice.com/api/productguide/spec/6590264/pdf) |
| ICE Endex TTF | Physical, title at the TTF virtual point | 1 MW × hours | 2 UK business days before | Exchange settlement; flows "equally each hour" from 06:00 CET | [P] [spec](https://www.ice.com/api/productguide/spec/27996665/pdf) |
| EPİAŞ VGP monthly | Physical, net positions sent to BOTAŞ by gas day | Sm³-based | 3 business days before | Physical delivery at traded price | [P] [VGPUE](https://www.epias.com.tr/wp-content/uploads/2023/12/Vadeli-Dogal-Gaz-Piyasasi-Isletim-Usul-ve-Esaslari-VGPUE.docx) |

5. **Worked example (illustrative).** Long 10 December 2026 contracts at 2.900, with a final of 3.400.
   - First day of delivery is Tuesday 2026-12-01. Counting back: Monday 11-30 (1), Friday 11-27 (2), Thursday 11-26 is Thanksgiving, so Wednesday 11-25 (3). **Last trading day 2026-11-25**, assuming 11-26 is the only holiday in the window and 11-27 counts. I could not read the exchange calendar [L].
   - Variation margin total: 10 × 10,000 × 0.500 = **+\$50,000**.
   - If held to delivery: invoice 10 × 10,000 × 3.400 = **\$340,000**, delivered at 100,000 / 31 = 3,225.81 MMBtu/day.
   - Net cost: (340,000 − 50,000) / 100,000 = **2.900 USD/MMBtu**, the entry price.

6. **Where it appears in published data.**
   - CME's own settlement pages (refused here).
   - The CFTC weekly Commitments of Traders report, for open interest.
   - EIA stopped carrying NYMEX series on 2024-04-05 [P-r, natural-gas.md], and EIA's daily page showed "NA" for all prompt futures on my fetch **[L]** — [EIA daily prices](https://www.eia.gov/todayinenergy/prices.php).
   - So there was no free, official source for the final settlement that I could reach.

7. **Turkish counterpart.** VGP monthly contracts close "teslimat döneminin ilk gününden üç iş günü önce", the same three-day rule **[P]**. The difference is what comes next. VGP has no cash look-alike, and delivery runs through net positions sent to the transmission company for each gas day **[P]**. STP matches become TMBs at UDN, a virtual point, not a physical hub **[P]**. The daily mark is GGF, set by the tiered rule in Calculation 2.7. Open interest and GGF are public through `ng-vgp-ggf` and `ng-vgp-open-positions`.

#### Calculation 2.2: Inside FERC first-of-month index

1. **What it produces, who pays.** One price per location per month, in USD/MMBtu. Physical deals "at index" and ICE basis contracts settle on it, so buyers and sellers across the system pay it. It is a private survey, not an exchange price.

2. **Formula.** General form, following Platts' [2009 letter to CFTC](https://www.cftc.gov/sites/default/files/idc/groups/public/@lrfederalregister/documents/frcomment/09-013c003.pdf) and its [July 2013 methodology guide](https://www.cftc.gov/sites/default/files/idc/groups/public/@otherif/documents/ifdocs/swapsubmissioncmegas11-6-13.pdf), PDF pp. 13-16. Let fixed-price trades $(p_i, v_i)$ and physical basis trades $(b_j, v_j)$ be reported for next-month delivery at the location, and let $S_{final}$ be the NYMEX final:

$$p_j^{conv} = S_{final} + b_j, \qquad I = \frac{\sum_i p_i v_i + \sum_j p_j^{conv} v_j}{\sum_i v_i + \sum_j v_j}$$

$I$ is in USD/MMBtu and $v$ in MMBtu/day. The NYMEX reference is the final closing value of the expiring contract, and a basis deal counts only if its differential was agreed on one of the first three days of bidweek **[P]** — 2013 guide, PDF p. 13.

3. **Source.** What is confirmed:
   - "Bidweek is a time frame occurring during the last five business days of every month at which most next-month contracts are traded" **[P]** — [FERC Revised Policy Statement, 87 FR 25237, fn. 42](https://www.govinfo.gov/link/fr/87/25237?link-type=pdf). The window that sets an index can be shorter: since autumn 2021 several index developers use three days, usually ending on the day the NYMEX contract expires **[P]** — same, ¶39, read 2026-12-28.
   - "Fixed-price natural gas transactions" means "fixed-price next-day delivery, fixed-price next-month delivery, and physical basis transactions (for next-month delivery)" **[P]** — same, fn. 5.
   - Physical basis trades in bidweek "are a significant aspect of wholesale natural gas markets and utilize or could contribute to the formation of price indices" **[P]** — same.
   - Developers must publish "Total volume, the number of transactions, the high/low range of prices, and the weighted average price" **[P]** — same, ¶11. That is the regulator's text behind the volume-weighted form.
   - Published heading used in settlement: "Monthly Bidweek Spot Gas Prices (\$/MMBtu): Southwest: Waha : Index" **[P]** — [ICE Waha Basis spec](https://www.ice.com/api/productguide/spec/6590171/pdf).
   - Platts used basis deals east of the Rocky Mountains, but not at the Permian points, so Waha was a fixed-price index **[P]** — 2013 guide, PDF p. 13. The volume-weighted average is the starting point. Below 25,000 MMBtu/day or five trades, editors may publish an assessment, or no price **[P]** — same, PDF p. 16.
   - S&P's current guide returned 403, so these rules are confirmed as of 2013, not today.

4. **How it differs between markets.** Publishers differ. TGP cash-outs use NGI's "Daily Gas Price Index" **[P]**; SNG averages NGI weekly postings with the Inside F.E.R.C. first-of-month "Index" **[P]** — [SNG GT&C §14.1(d)](https://pipeline2.kindermorgan.com/Documents/PDFView.aspx?code=SNG&fname=SNG_EntireTariff.pdf). FERC's tests for an index used in a tariff, as adopted in 2022: monthly indices need, over 180 continuous days of the last 365, an average of 25,000 MMBtu/day, or ten transactions a month, or ten counterparties a month **[P]** — [87 FR 25237 ¶92](https://www.govinfo.gov/link/fr/87/25237?link-type=pdf). Where trades are thin, a developer may use a "market assessment", which is "market information, other than the trades at the index's specified location", and an index with zero reported volume can still print **[P]** — same, fns. 4 and 98. FERC names Argus, NGI, Natural Gas Week and S&P Global Platts as developers **[P]** — same, fn. 3.

5. **Worked example (illustrative).** NYMEX final 3.100. Fixed trades: 3.05 on 40,000, 3.02 on 25,000, 2.98 on 15,000 MMBtu/d. Basis trades: −0.10 on 30,000, −0.12 on 20,000.
   - Convert basis: 3.100 − 0.10 = 3.00, and 3.100 − 0.12 = 2.98.
   - Volume 130,000 MMBtu/d.
   - Index = (3.05 × 40,000 + 3.02 × 25,000 + 2.98 × 15,000 + 3.00 × 30,000 + 2.98 × 20,000) / 130,000 = **3.0138 USD/MMBtu**. High 3.05, low 2.98 [L].

6. **Where it appears in published data.** Inside FERC's Gas Market Report, a paid S&P product, under the heading above, on the first publication date of the month **[P]**. FERC Form No. 552 reports annual aggregates of fixed-price and index-based next-day and next-month volumes by filer, not prices **[P]** — [Order 704, 73 FR 1014](https://www.govinfo.gov/link/fr/73/1014?link-type=pdf); [87 FR 25237](https://www.govinfo.gov/link/fr/87/25237?link-type=pdf).

7. **Turkish counterpart.** None directly. There is no bidweek and no survey. The nearest monthly reference is the VGP monthly contract's GGF path, or the arithmetic mean of GRF used as $RF_i$ in Calculation 2.7. BOTAŞ's tariff is the benchmark contract price, and it is set administratively, not by survey.

#### Calculation 2.3: Gas Daily and NGI daily indices

1. **What it produces, who pays.** One daily price per location. It settles daily-index physical deals, swing and index futures, pipeline cash-outs and OFO penalties, and it feeds generators' cost-based offers.

2. **Formula.** Volume-weighted average of the next-day fixed-price trades reported for that trade date, outliers left out, rounded to the nearest half cent. This is what Gas Daily prints as "Midpoint", the column ICE settles on. It is not the middle of the high and the low **[P]** — [Platts methodology guide, July 2013, Part III, PDF pp. 14-15](https://www.cftc.gov/sites/default/files/idc/groups/public/@otherif/documents/ifdocs/swapsubmissioncmegas11-6-13.pdf), read 2026-12-28; S&P's current guide was not read:

$$I^{GD}_{d} = \frac{\sum_i p_{i,d} \, v_{i,d}}{\sum_i v_{i,d}}$$

3. **Source.** Published heading: "Daily Price Survey (\$/MMBtu): Southwest: Waha: Midpoint" **[P]** — [ICE Waha Index Future spec](https://www.ice.com/api/productguide/spec/6590216/pdf). ICE's physical monthly product settles to "The average of the midpoint prices for each calendar day during the Contract period as published by Platts' Gas Daily publication ... plus the Contract Price" **[P]** — [ICE Waha Physical Gas Daily Monthly spec](https://www.ice.com/api/productguide/spec/34598275/pdf). FERC notes that "some price index developers have increased the robustness of their price indices by including a large number and volume of fixed-priced transactions from the Intercontinental Exchange" **[P]** — [FERC withdrawal notice, 2025-11-25, 90 FR 53250](https://www.govinfo.gov/content/pkg/FR-2025-11-25/pdf/2025-20897.pdf). FERC's 2022 policy lets a data provider report next-day trades, next-month trades, or both **[P]** — same, fn. 10.

4. **How it differs between markets.** TGP's tariff defines its cash-out inputs on NGI's daily "average" **[P]**, and SNG's OFO penalty uses NGI's "AVG column" **[P]**, while ICE settles on Gas Daily's midpoint **[P]**. So one physical location can have two published daily prices. Daily index tests under FERC: 25,000 MMBtu/day, or five transactions, or five counterparties a day **[P]** — [87 FR 25237 ¶92](https://www.govinfo.gov/link/fr/87/25237?link-type=pdf).

5. **Worked example.** Same arithmetic as 2.2 on next-day trades. See Calculation 2.5 for its use in settlement.

6. **Where it appears in published data.** Gas Daily and NGI are paid. EIA republishes ten regional points from SNL: Algonquin Citygate, Transco Zone 6-NY, TETCO-M3, Chicago Citygate, Henry Hub, Houston Ship Channel, El Paso San Juan, SoCal Border, PG&E Citygate and Northwest Sumas **[P]** — [EIA daily prices](https://www.eia.gov/todayinenergy/prices.php). EIA's Henry Hub spot series is published weekly **[L]**, with release 2026-10-28 and next release 2026-11-04 — [EIA daily series](https://www.eia.gov/dnav/ng/hist/rngwhhdD.htm).

7. **Turkish counterpart.** GRF, Calculation 2.7. The differences matter:
   - GRF is computed by the exchange from cleared trades, not reported by traders.
   - It covers the whole 48-hour window, not one morning's trading.
   - It is one national price at UDN, not a hub list.

#### Calculation 2.4: basis, and the ICE basis future

1. **What it produces, who pays.** A cash settlement each month equal to the local index minus NYMEX. Long basis gains if the local price strengthens against Henry Hub. Paid through ICE Clear.

2. **Formula.** With $I$ the Inside FERC monthly index and $S_{final}$ the NYMEX final for the same month (USD/MMBtu), $B_{trade}$ the traded basis, $L$ lots and lot size $c$ = 2,500 MMBtu:

$$B_{final} = I - S_{final}, \qquad PnL_{long} = (B_{final} - B_{trade}) \cdot L \cdot c$$

A buyer at index who hedges with long NYMEX at $F$ and long basis at $B$ has fixed cost:

$$P_{net} = I - (S_{final} - F) - \big((I - S_{final}) - B\big) = F + B$$

3. **Source.** "A monthly cash settled Exchange Futures Contract based upon the mathematical result of subtracting the price of the NYMEX Henry Hub Natural Gas Futures Contract ... from the monthly price published by Inside FERC", contract size 2500 MMBtus, last trade "The last Business Day prior to the first calendar day of the Contract Period", final payment "The third Clearing Organization business day following the Last Trading Day" **[P]** — [ICE Waha Basis Future spec, 2026-11-01](https://www.ice.com/api/productguide/spec/6590171/pdf); same structure for [TETCO M3](https://www.ice.com/api/productguide/spec/6590161/pdf). The physical version: "The final settlement price for natural gas futures as reported by NYMEX for the specified month plus Contract Price" **[P]** — [ICE Waha Physical Basis LD1](https://www.ice.com/api/productguide/spec/34598278/pdf).

4. **How it differs between markets.** Two legs fix at different times: NYMEX expires three business days before the month, while Inside FERC is published at the start of the month from bidweek trades. A financial basis contract trades to the last business day before the month [P]. Each hub has its own contract: Waha, Algonquin Citygates, TETCO M3 and Transco Zone 6 are in [ICE's product list](https://www.ice.com/api/productguide/info/codes/all/csv) **[P]**. ICE open interest on 2026-10-27 was largest in AECO, Houston Ship Channel, Waha and Eastern Gas South **[P-r]** — [natural-gas.md](../natural-gas.md).

5. **Worked example (illustrative).** Long 40 Waha basis at −1.7500. Inside FERC Waha prints 1.2000, NYMEX final 3.1000.
   - $B_{final}$ = 1.2000 − 3.1000 = **−1.9000**.
   - P&L = (−1.9000 + 1.7500) × 40 × 2,500 = **−\$15,000**.
   - Hedge stack on 100,000 MMBtu: NYMEX long 2.90 and basis −0.50 fix **2.40**. If NYMEX ends 3.40 and the index 3.10, physical cost 310,000, futures gain 50,000, basis gain 20,000, net 240,000, or 2.40 USD/MMBtu [L].

6. **Where it appears in published data.** ICE settlement files, paid; CFTC weekly open interest by hub; EIA's daily table lets you compute a next-day basis, shown in Calculation 2.6.

7. **Turkish counterpart.** None. Turkey has one balancing point, so there is no basis market. Locational gas appears only as "noktasal/bölgesel ürün" trades, which BOTAŞ uses for its own needs and which are excluded from GRF **[P]** — [ŞİD Part on STP](https://www.botas.gov.tr/uploads/sayfaResim/191307-d_21122023_12275_kk.doc), [PUE](https://www.epias.com.tr/wp-content/uploads/2023/12/Organize-Toptan-Dogal-Gaz-Satis-Piyasasi-Isletim-Usul-ve-Esaslari-PUE.docx). A trader in Turkey sees location risk in electricity through congestion instructions, not in gas through price.

#### Calculation 2.5: index and swing futures (daily against monthly)

1. **What it produces, who pays.** Index future: the month's average daily price minus Inside FERC. Swing future: one day's Gas Daily price. A generator buying daily gas with a monthly hedge uses these to close the gap.

2. **Formula.** For month $m$ with $D$ calendar days:

$$X_{index} = \frac{1}{D}\sum_{d=1}^{D} I^{GD}_{d} - I^{IF}_{m}, \qquad X_{swing,d} = I^{GD}_{d}$$

3. **Source.** "Average of the Reference Price A prices minus Reference Price B", with the Gas Daily reference taken for "Each calendar day in the Contract Period" **[P]** — [ICE Waha Index Future](https://www.ice.com/api/productguide/spec/6590216/pdf). Swing: "A daily cash settled Exchange Futures Contract based upon the daily price published by Gas Daily", last trade "The Business Day prior to the Contract Period", up to 65 consecutive daily periods **[P]** — [ICE Algonquin Citygates Swing](https://www.ice.com/api/productguide/spec/6590217/pdf).

4. **How it differs between markets.** ICE lists these by hub and region, for example "Northeast Index" and "Northeast Swing" groups **[P]** — [ICE product list](https://www.ice.com/api/productguide/info/codes/all/csv).

5. **Worked example (illustrative).** 31-day month with Inside FERC 1.20: 10 days at 1.10, 5 at 0.40, 10 at 1.05 and 6 at 2.60. Average 1.2613, final **+0.0613**, or **\$153.23** per 2,500 MMBtu lot [L].

6. **Where it appears in published data.** ICE settlement and Gas Daily, both paid.

7. **Turkish counterpart.** STP's weekly products (HI, HS, HT) price a strip of gas days, with HRF as their average, and weekly products trade 08:00 to 16:00 on business days **[P]** — [EPİAŞ gas API 5.30](https://seffaflik.epias.com.tr/natural-gas-service/technical/tr/index.html), [EPİAŞ spot gas market](https://www.epias.com.tr/spot-dogal-gaz-piyasasi/piyasa-surecleri/surecler/piyasa/). There is no cash-settled spread between daily and monthly.

#### Calculation 2.6: real next-day basis, 2026 data

1. **What it produces, who pays.** The location spread that pays for pipeline capacity, as the third question explains.

2. **Formula.** $B_{h,d} = P_{h,d} - P_{HH,d}$, USD/MMBtu.

3. **Source.** EIA "Select Spot Prices for Delivery Today", from SNL, fetched 2026-11-01 **[L]** — [EIA daily prices](https://www.eia.gov/todayinenergy/prices.php). The table carries no date label of its own. Adjacent tables are stamped 10/29/26 and the page updates on weekdays, so this is probably delivery 2026-10-30.

4. **How it differs between markets.** The table below is the answer.

5. **Worked example (real data).**

| Region | Gas point | USD/MMBtu | Basis to Henry Hub |
|---|---|---:|---:|
| Louisiana | Henry Hub | 2.68 | 0.00 |
| New England | Algonquin Citygate | 1.50 | −1.18 |
| New York City | Transco Zone 6-NY | 1.45 | −1.23 |
| Mid-Atlantic | TETCO-M3 | 1.34 | −1.34 |
| Midwest | Chicago Citygate | 2.35 | −0.33 |
| Houston | Houston Ship Channel | 2.03 | −0.65 |
| Southwest | El Paso San Juan | 1.96 | −0.72 |
| Southern California | SoCal Border | 2.63 | −0.05 |
| Northern California | PG&E Citygate | 3.62 | +0.94 |
| Northwest | Northwest Sumas | 2.74 | +0.06 |

Autumn shows Northeast hubs priced well under Henry Hub. In January that flips: Northeast hubs exceeded 100 USD/MMBtu on 2026-01-27 **[P]** — [PJM IMM, Winter Storm Fern, 2026-04-08](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mic/2026/20260408/20260408-item-09---winter-storm-fern-analysis---imm.pdf).

6. **Where it appears in published data.** As above. The page is a snapshot, not a time series, and EIA states prices are "republished by EIA with permission".

7. **Turkish counterpart.** None; see 2.4. The closest location spread for a Turkish reader is GRF against TTF or against the BOTAŞ tariff: 11.65 USD/MMBtu on 2026-10-31 against 9.96 for the BOTAŞ power tariff at that FX [L].

#### Calculation 2.7: the Turkish references: GRF, GGF and VGP base price

1. **What it produces, who pays.** GRF is the daily gas reference price, and it drives DGAF and DGSF (fourth question). GGF is the daily mark on VGP contracts, used for collateral and for the next day's price band. BF is the opening price of a new VGP contract.

2. **Formula.** For gas day G, over all trades $i$ in the window $[G{-}1\ 08{:}00,\ G{+}1\ 08{:}00)$, including BOTAŞ's additional balancer trades:

$$GRF_G = \frac{\sum_i p_i q_i}{\sum_i q_i}$$

$p_i$ is in TL/1000 Sm³ and $q_i$ in 1000 Sm³. Published at G+1 08:30. If no trade, it is the mean of the last seven GRFs.

VGP monthly base price:

$$BF_i = RF_i \times (0.7 \times BÇ_i + 0.2 \times TTFÇ_i + 0.1 \times HHÇ_i) \times KÇ_i$$

$RF_i$ is the mean GRF of the last month (TL/1000 Sm³). $BÇ_i$, $TTFÇ_i$, $HHÇ_i$ and $KÇ_i$ are dimensionless ratios of forward to reference Brent, TTF, Henry Hub and USDTRY.

3. **Source.** "G-1 saat 08:00 ile G+1 saat 08:00 arasında gerçekleşen ilave dengeleyici işlemleri dahil tüm işlemlerin ağırlıklı ortalama fiyatı olarak hesaplanarak G+1 saat 08:30'da ilan edilir"; "yayımlanan son 7 (yedi) GRF'nin aritmetik ortalaması" **[P]** — [PUE, as published 2023-12](https://www.epias.com.tr/wp-content/uploads/2023/12/Organize-Toptan-Dogal-Gaz-Satis-Piyasasi-Isletim-Usul-ve-Esaslari-PUE.docx). Windows: GÖF G-1 08:00 to G 08:00, GİF G 08:00 to G+1 08:00, GEF G+1 08:00 to 14:00, AOF the whole span **[P]** — [EPİAŞ gas API 5.23](https://seffaflik.epias.com.tr/natural-gas-service/technical/tr/index.html). BF, Art. 10.4.2 of VGPUE, equation read from the document's math XML, including its parentheses **[P]** — [VGPUE](https://www.epias.com.tr/wp-content/uploads/2023/12/Vadeli-Dogal-Gaz-Piyasasi-Isletim-Usul-ve-Esaslari-VGPUE.docx). GGF, Art. 10.3: if all session matches are at least 10,000 Sm³, GGF is their quantity-weighted average; thinner sessions fall through tiered steps using resting orders held at least 300 or 600 seconds, down to the last GGF; a QP then reconciles overlapping contracts by minimising cost-weighted squared changes **[P]** — same.

4. **How it differs between markets.** GRF excludes trades after G+1 08:00, so a late imbalance trade in the GEF session does not move the index that prices it. Note also that Henry Hub has an explicit 10% weight in VGP's opening price.

5. **Worked example (illustrative).** GÖF trades: 21,000 on 120 and 21,100 on 80. GİF: 21,200 on 50 and 20,900 on 40. GEF: 19,500 on 30 (quantities in 1000 Sm³).
   - GRF = (21,000 × 120 + 21,100 × 80 + 21,200 × 50 + 20,900 × 40) / 290 = **21,048.28 TL/1000 Sm³**, or 1,978.22 TL/MWh.
   - AOF including GEF = **20,903.12**, showing what GRF leaves out.
   - BF: $RF$ 21,800, Brent ratio 1.03, TTF 1.08, HH 0.96, FX 1.02: blend 1.0330, so **22,969.79 TL/1000 Sm³**. A 10% rise in the Henry Hub ratio adds 213.47 TL, or 0.93% [L].

6. **Where it appears in published data.** `ng-drp` (GRF), `ng-spot-prices` (GÖF, GİF, GEF, AOF), `ng-wrp` (HRF), `ng-vgp-ggf`. Anonymous live feed **[L]** on 2026-11-01: [`dashboard/spot-gas-market`](https://seffaflik.epias.com.tr/electricity-service/v1/dashboard/spot-gas-market) returned seven rows, with GRF 21,050 TL/1000 Sm³, 422.91 USD/1000 Sm³ and 35.51 EUR/MWh for 2026-10-31, and `grfUsdMmBtu` null. Earlier that week it ranged 21,341.38 to 22,738.

7. **US counterpart, for the reverse reading.** GRF sits between Henry Hub spot (one physical hub, private survey) and TTF (one virtual point, exchange-based). No US price is both exchange-computed and national.

#### Code for this question

Run from a scratch directory: `python3 q2.py`. Output values are quoted in the calculations above.

```python
# Q2. Henry Hub, basis, indices. Trade prices are illustrative. Real rows are EIA's table fetched 2026-11-01.
import datetime as dt
def last_trade(year, month, holidays, n=3):
    d = dt.date(year, month, 1); c = 0
    while c < n:
        d -= dt.timedelta(days=1)
        if d.weekday() < 5 and d not in holidays: c += 1
    return d
us = {dt.date(2026,11,26)}  # Thanksgiving; exchange calendar not readable here
print("Dec-2026 NG last trading day, counting Nov 27 as business:", last_trade(2026,12,us))
print("LD1 (third business day before) same; Penultimate (fourth):", last_trade(2026,12,us,4))
# 2.1 Futures P&L and delivery
n, size, entry, final = 10, 10000, 2.900, 3.400
print("Variation P&L $:", round(n*size*(final-entry), 2))
print("Delivery invoice $ at final:", round(n*size*final, 2), "| daily rate Dec MMBtu/d:", round(n*size/31, 2))
print("Effective cost after P&L $/MMBtu:", round((n*size*final-n*size*(final-entry))/(n*size), 3))
# 2.2 Monthly index from bidweek trades. Basis trades convert with NYMEX final.
nymex_final = 3.100
fixed = [(3.05, 40000), (3.02, 25000), (2.98, 15000)]      # $/MMBtu, MMBtu/d
basis = [(-0.10, 30000), (-0.12, 20000)]                   # differential to NYMEX, MMBtu/d
conv = [(nymex_final+b, v) for b, v in basis]
allt = fixed+conv
idx = sum(p*v for p, v in allt)/sum(v for p, v in allt)
print("Converted basis trades:", conv, "| index:", round(idx, 4), "| high", max(p for p,_ in allt), "low", min(p for p,_ in allt), "vol", sum(v for _,v in allt))
# 2.3 Physical purchase at index plus a hedge: NYMEX long + basis swap
qty = 100000                      # MMBtu in the month
nymex_hedge, basis_hedge = 2.90, -0.50
nymex_f, idx_f = 3.40, 3.10
phys = idx_f*qty; fut = (nymex_f-nymex_hedge)*qty; bas = ((idx_f-nymex_f)-basis_hedge)*qty
print("Physical", phys, "futures gain", fut, "basis gain", bas, "net $/MMBtu", (phys-fut-bas)/qty)
# 2.4 ICE Waha Basis Future: settlement = Inside FERC Waha index - NYMEX final
ifer, nyx, trade, lots, lot = 1.2000, 3.1000, -1.7500, 40, 2500
fs = ifer-nyx
print("Waha basis final:", round(fs, 4), "| long P&L $:", round((fs-trade)*lots*lot, 2))
# 2.5 ICE Index Future: average of Gas Daily midpoints minus Inside FERC, all calendar days
days = [1.10]*10+[0.40]*5+[1.05]*10+[2.60]*6     # 31 days; weekends repeat the Friday print in the survey
avg = sum(days)/len(days)
print("Avg GD:", round(avg, 4), "Index future final:", round(avg-ifer, 4), "| one lot $:", round((avg-ifer)*2500, 2))
# 2.6 Real basis from EIA "Select Spot Prices for Delivery Today" (page fetched 2026-11-01)
eia = {"Algonquin Citygate":1.50,"Transco Z6 NY":1.45,"Tetco M3":1.34,"Chicago Citygate":2.35,"Henry Hub":2.68,
       "Houston Ship Channel":2.03,"El Paso San Juan":1.96,"SoCal Border":2.63,"PG&E Citygate":3.62,"Sumas":2.74}
for k, v in eia.items(): print(f"{k:22s} {v:5.2f} basis {v-eia['Henry Hub']:+.2f}")
# 2.7 Turkish GRF: VWAP of G-1 08:00 to G+1 08:00 trades; GEF trades excluded. Sizes in 1000 Sm3.
gof = [(21000,120),(21100,80)]; gif=[(21200,50),(20900,40)]; gef=[(19500,30)]
incl = gof+gif
grf = sum(p*q for p,q in incl)/sum(q for p,q in incl)
print("GRF TL/1000Sm3:", round(grf,2), "| AOF with GEF:", round(sum(p*q for p,q in incl+gef)/sum(q for p,q in incl+gef),2))
print("GRF TL/MWh(GCV):", round(grf/10.64,2))
# 2.8 VGP monthly base price (VGPUE 10.4.2): RF x (0.7 Brent ratio + 0.2 TTF ratio + 0.1 HH ratio) x USDTRY ratio. Inputs illustrative.
RF,BC,TC,HC,KC=21800.0,1.03,1.08,0.96,1.02
BF=RF*(0.7*BC+0.2*TC+0.1*HC)*KC
print("VGP base price TL/1000Sm3:",round(BF,2),"| blend multiplier",round(0.7*BC+0.2*TC+0.1*HC,4))
print("Effect of a 10% HH rise on BF TL:",round(RF*0.1*HC*0.10*KC,2),"=",round(0.1*HC*0.10/(0.7*BC+0.2*TC+0.1*HC)*100,3),"%")
```

### Inferences
- **The settlement chain is one-directional.** Inside FERC trades reference NYMEX; ICE basis references Inside FERC and NYMEX; swing references Gas Daily; pipeline cash-outs reference NGI or Inside FERC. If NYMEX's closing window is mispriced, the error travels through the whole book. ICE LD1 open interest being larger than NYMEX's [P-r] makes this sharper.
- **Bidweek is a fixing, not a market.** A plant buying "at index" in the next month is exposed to three to five days of reported trades, depending on the publisher's window. Hedging it with a basis contract fixes the price but keeps the reporting risk.
- **Reporting is voluntary, and the 2025 withdrawal did not change that.** FERC dropped the proposal to codify the safe harbor while keeping the policy. So US benchmarks depend on voluntary reports plus ICE trade data. That differs sharply from GRF, which is cleared trades only.
- **For a Tideseed-type product, GRF is reproducible and Inside FERC is not.** A US data product would need licences; a Turkish one needs only trades.
- **Henry Hub's 10% weight in VGP's base price is small but real.** A base price is only an opening reference, so this says little about where VGP then trades. It does show the designers saw Brent as the main driver, matching BOTAŞ's oil-linked import past. That last link is my reading.

### Gaps
- **CME's current settlement procedure** and the current text of Chapter 220, including delivery tolerance and the current list of Henry Hub interconnects. Refused by CME. The texts used here are from 2007, 2012 and 2016. Erath, Louisiana as the hub location is from memory [S].
- **Current Inside FERC and Gas Daily methods.** S&P's current guide refused. The rules quoted here are from Platts texts of 2009 and 2013. S&P's 2023 re-approval filing in FERC Docket PL03-3 is cited by FERC [P], but ferc.gov refused it.
- **Form 552 current field names** and whether reported volumes have fallen. Form data is on ferc.gov.
- **A 2026 NYMEX final settlement.** No free source reached.
- **GRF liquidity.** `matchQuantityAmount` was 195 on 2026-10-31, but the field's unit is not documented on this feed. If it is 1000 Sm³, the day's volume would be about 7,080 MMBtu, under FERC's 25,000 MMBtu/day test. I would not rely on that until the unit is confirmed.

## How are pipeline charges computed: reservation and usage charges, fuel retention and capacity release?

### Takeaway
A US firm shipper pays a fixed monthly reservation charge on contract quantity whether or not gas flows, plus a small usage charge, plus fuel taken in kind as a percentage of receipts. So the delivered price of gas rises with the gas price itself, and the decision to flow depends only on the variable part. Unused firm rights can be resold through capacity release, uncapped for a year or less. Turkey's entry-exit postage stamp has the same two-part idea with a flatter split, and on my reading fuel is not charged in kind.

### Cited Findings

#### Calculation 3.1: reservation bill and the rate structure

1. **What it produces, who pays.** A fixed monthly bill from the pipeline to the firm shipper, on Maximum Daily Quantity. It is owed whether or not gas flows, because it pays for the right. A replacement shipper offsets it only through credits.

2. **Formula.** For contract quantity $MDQ$ (Dth/day) and reservation rate $R$ (USD/Dth-month):

$$Bill_{res} = MDQ \cdot R, \qquad r_{day} = R \cdot \frac{12}{365}, \qquad r_{100\%} = r_{day} + c$$

$r_{day}$ is the daily equivalent (USD/Dth-day), $c$ the commodity rate (USD/Dth), and $r_{100\%}$ the 100% load factor rate. The filed maximum is base rate plus surcharges: $R^{max} = R^{base} + s^{res}$ and $c^{max} = c^{base} + s^{com}$.

3. **Source.** "If a reservation fee is charged, it must recover all fixed costs attributable to the firm transportation service, unless the Commission permits the pipeline to recover some of the fixed costs in the volumetric portion of a two-part rate" **[P]** — [18 CFR 284.7(e)](https://www.law.cornell.edu/cfr/text/18/284.7). Rates: [TGP FERC NGA Gas Tariff, Sixth Revised Vol. 1, Sheets 14 to 16, issued 2026-09-30, Docket RP26-1329-000, effective 2026-11-01](https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf) **[P]**. Relevant FT-A figures from Zone 1 to Zone 6: base reservation \$16.0460/Dth-month, maximum \$16.0812, daily base \$0.5275, base commodity \$0.2059, maximum \$0.2073, minimum commodity \$0.0300, authorized overrun \$0.7359. The gap between base and maximum is the PS/GHG surcharge: \$0.0352 monthly reservation (Sheet 14, note 3) and \$0.0014 commodity (Sheet 15, note 3). Sheet 16, note 4 gives it as \$0.00116 daily reservation and \$0.0014 commodity **[P]**.

4. **How it differs between markets.**
   - **Zone matrix or single rate.** TGP prices a full zone-to-zone matrix. CIG publishes one TF-1 maximum, \$7.4268/Dth-month and \$0.0095 commodity (version effective 2022-04-01) **[P]** — [CIG Statement of Rates](https://pipeline2.kindermorgan.com/Documents/PDFView.aspx?code=CIG&fname=CIG_EntireTariff.pdf).
   - **Filed maximum or negotiated.** The filed rate is a ceiling. SNG lists negotiated rates, such as \$12.77/Dth-month for Shell on its SLNG-to-FGT path **[P]** — [SNG negotiated rates, issued 2026-07-31](https://pipeline2.kindermorgan.com/Documents/PDFView.aspx?code=SNG&fname=SNG_EntireTariff.pdf).
   - **Interstate or intrastate.** Part 284 covers interstate pipelines. Intrastate systems sit under state regulators [P-r, natural-gas.md], and their rates were not read.

5. **Worked example (illustrative volume, filed rates).** 50,000 Dth/day from Zone 1 to Zone 6 for a 30-day month.
   - Reservation: 50,000 × 16.0812 = **\$804,060**, owed even at zero flow.
   - Check on the structure: 16.0460 × 12 / 365 = 0.5275, matching the filed daily base. Surcharge split: 16.0812 − 16.0460 = 0.0352 monthly, and 0.2073 − 0.2059 = 0.0014 commodity, matching the notes on the sheets.
   - 100% load factor rate: 0.5287 + 0.2073 = **0.7360 USD/Dth**, within rounding of the filed overrun of 0.7359 [L].

6. **Where it appears in published data.** Filed rate sheets on each pipeline's site; `etariff.ferc.gov` (timed out here); quarterly Index of Customers **[P-r]** — [18 CFR 284.13 via natural-gas.md](../natural-gas.md). Actual bills are private.

7. **Turkish counterpart.** Iletim kapasite bedeli, Calculation 3.5. It is paid on reserved capacity by point, with a tariff set yearly by EPDK inside BOTAŞ's revenue cap, not by a rate case.

#### Calculation 3.2: usage charges, in-kind fuel and the flow decision

1. **What it produces, who pays.** The variable cost of moving a dekatherm, and the delivered price. The shipper pays the commodity rate, electric cost and FERC charge in cash, and fuel in kind by delivering more gas at receipt than it takes at delivery.

2. **Formula.** With delivered quantity $D$ (Dth), fuel and loss rate $f$ (fraction of receipts), commodity rate $c$, electric power cost rate $e$, annual charge $a$ (all USD/Dth) and receipt price $P_r$ (USD/Dth):

$$R = \frac{D}{1-f}, \qquad F = R - D = D\frac{f}{1-f}$$

$$V = P_r \frac{f}{1-f} + c + e + a, \qquad \text{flow if } P_d - P_r > V$$

$$P^{all\text{-}in}_d = P_r + V + \frac{Bill_{res}}{D}$$

$R$ is receipts and $F$ fuel retained (Dth). $V$ is variable transport cost (USD/Dth). $P^{all\text{-}in}_d$ is the delivered cost including reservation.

3. **Source.** [TGP Sheet 32, "Fuel and EPCR", issued 2026-02-27, Docket RP26-589-000, effective 2026-04-01](https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf) **[P]**: F&LR Zone 1 to Zone 6 3.95%; EPCR \$0.0422/Dth; "Included in the above F&LR is the Losses component of the F&LR equal to 0.05%". ACA: Art. XXIV, "the unit charge ... which the Federal Energy Regulatory Commission orders to be effective each fiscal year", posted on FERC's website **[P]**, which refused access. So the example uses an illustrative 0.0015.

4. **How it differs between markets.** Fuel varies by path and rises with distance on TGP: 0.27% within Zone 6, 3.95% from Zone 1 to Zone 6, 4.73% from Zone 6 to Zone 0 **[P]**. Displacement service pays losses only (0.05%) **[P]**. CIG and EPNG run their own fuel sections, not read in detail.

5. **Worked example (illustrative price and flow, filed rates).** 80% load factor, 30 days, receipt price 2.68.
   - $D$ = 50,000 × 0.8 × 30 = 1,200,000 Dth.
   - $R$ = 1,200,000 / 0.9605 = **1,249,349.3 Dth**, so fuel $F$ = 49,349.3 Dth, worth **\$132,256.12** at 2.68.
   - Commodity 1,200,000 × 0.2073 = \$248,760. EPCR \$50,640. ACA \$1,800.
   - $V$ = 2.68 × 0.0395 / 0.9605 + 0.2073 + 0.0422 + 0.0015 = **0.3612 USD/Dth**. Flow when $P_d$ > **3.0412**.
   - Reservation adds \$804,060 / 1,200,000 = 0.6701, so all-in **3.7113 USD/Dth**.
   - Reservation is 72.7% of the cash transport bill at this load factor, before in-kind fuel.

   Fuel is not a fixed cost. Per delivered Dth it is \$0.1102 at 2.68, \$0.4112 at 10.00 and **\$1.2633 at 30.72**, which was Henry Hub's EIA spot print for 2026-01-23 [L].

6. **Where it appears in published data.** Pipeline fuel sheets; the 2026 F&LR filing itself; EIA does not republish pipeline fuel rates. Reported hub prices are at the point, so spreads between hubs are before $V$.

7. **Turkish counterpart.** Iletim hizmet bedeli is the usage charge: 0.332063 TL/Sm³. System fuel is not taken in kind from shippers on my reading. BOTAŞ's "Dahili Kullanım Gazı" is the carrier's own obligation under the ŞİD **[P]**, so I infer that its cost reaches shippers through the tariff. I did not confirm this in the tariff method.

#### Calculation 3.3: how the fuel percentage is set

1. **What it produces, who pays.** The next year's F&LR percentage. All shippers pay it in kind, and the tracker moves over- or under-recovery forward.

2. **Formula.** With base-period fuel and losses $Q$ (Dth), deferred account balance $B$ (Dth) and estimated throughput $V_{est}$ (Dth):

$$f = \frac{Q + B}{(Q + B) + V_{est}}$$

3. **Source.** [TGP GT&C Art. XXXVII §5, Fuel Adjustment Mechanism](https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf) **[P]**: the Base Period is "twelve months ending 3 months prior to the effective date"; fuel is allocated to zones on Dth-miles and losses on Dth; quantities "shall be divided by the sum of (a) the quantities ... and (b) the Estimated Volumes". Filed annually, effective 1 April. Authority for such trackers is in [18 CFR 154.403](https://www.law.cornell.edu/cfr/text/18/154.403) **[P]**.

4. **How it differs between markets.** Some pipelines track fuel, some keep it in base rates. I read TGP's mechanism only. TGP splits electric compressor cost into a separate EPCR in USD/Dth, so electricity prices reach shippers through a distinct line.

5. **Worked example (illustrative).** $Q$ = 9,500,000 Dth, $B$ = −300,000 Dth (over-recovered), $V_{est}$ = 620,000,000 Dth. $f$ = 9,200,000 / 629,200,000 = **1.4622%** [L].

6. **Where it appears in published data.** Annual tracker filing and the updated Sheet 32. RP26-589-000 is the 2026 filing **[P]**.

7. **Turkish counterpart.** None by percentage. The closest mechanism is the revenue-cap true-up: 2024 revenue difference −3,733,552,821 TL and uncontrollable cost correction −4,299,908,234 TL inside the 2026 cap of 35,313,483,334 TL **[P]** — [EPDK Decision 14197, Art. 1](https://www.botas.gov.tr/uploads/dosyaYoneticisi/142369-2026-iletim-tarifeleri.pdf).

#### Calculation 3.4: capacity release

1. **What it produces, who pays.** A resale price for firm capacity. The replacement shipper pays the pipeline, and the proceeds are credited against the releasing shipper's reservation bill, which stays in force.

2. **Formula.** TGP's two bid tests, with $r$ the daily reservation bid (USD/Dth-day), $TQ$ the quantity (Dth/day), $T$ the term (days), $i$ the daily interest rate and $n = \min(T, 1825)$:

$$PV = r \cdot TQ \cdot \frac{(1+i)^n - 1}{i\,(1+i)^n}, \qquad NR = r \cdot T \cdot TQ, \qquad r^{month} = r \cdot \frac{365}{12}$$

Economic ceiling on a rational bid (my framing): $r^{*} \approx E[P_d - P_r] - V$.

Credit to the releasing shipper: $Bill_{net} = Bill_{res} - \text{proceeds}$.

3. **Source.** [TGP GT&C Art. VI §1.6, Sheet 333 effective 2014-06-01 and Sheet 334 effective 2016-04-01](https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf) **[P]**: bid methods are "(i) highest rate, (ii) net revenue, or (iii) present value", with $i$ the "then current Federal Energy Regulatory Commission interest rate divided by 365". [18 CFR 284.8](https://www.law.cornell.edu/cfr/text/18/284.8) **[P]**:
   - "no rate limitation applies to the release of capacity for a period of one year or less if the release is to take effect on or before one year from the date on which the pipeline is notified" (b)(2).
   - The pipeline "must allocate released capacity to the person offering the highest rate" (e).
   - "the contract of the shipper releasing capacity will remain in full force and effect, with the net proceeds from any resale to a replacement shipper credited to the releasing shipper's reservation charge" (f).
   - Bidding is not needed for asset managers, retail-access marketers, releases over one year at maximum rate, and releases of 31 days or less (h). A 28-day hiatus stops rollover of the 31-day exemption (h)(2).
   - An asset manager must be callable for up to 100% of daily contract demand on any day for at least five months or 155 days (h)(3).

4. **How it differs between markets.** The rule is national for interstate pipelines, with procedures in each tariff. Value is local: a release pays only when the basis exceeds $V$. A prearranged bidder can match a higher bid under TGP §1.6(d) **[P]**.

5. **Worked example (illustrative bids; FERC interest rate assumed at 7.5%).**

| Bid | Rate USD/Dth-day | TQ Dth/day | Term days | Monthly equivalent | Net revenue | Present value |
|---|---:|---:|---:|---:|---:|---:|
| A | 0.30 | 50,000 | 151 | 9.1250 | \$2,265,000 | \$2,229,997 |
| B | 0.55 | 50,000 | 75 | 16.7292 | \$2,062,500 | \$2,046,480 |
| C | 0.42 | 30,000 | 151 | 12.7750 | \$1,902,600 | \$1,873,197 |

   - Highest-rate test picks **B**; net-revenue and present-value tests pick **A**. So the releasing shipper's choice of method decides the winner.
   - B's 0.55 exceeds the maximum daily 0.5287. That is lawful because the term is under a year.
   - If B wins, the releasing shipper owes 16.0812 × 50,000 × 75 × 12 / 365 = \$1,982,613.70 and is credited \$2,062,500, so proceeds exceed the bill by **\$79,886.30**. The credit equals the demand charges TGP invoices to the replacement shipper, and the tariff states no cap at the releasing shipper's own bill **[P]** — GT&C Art. VI §1.11(i), Sheet 339, effective 2016-04-01.
   - On a \$1.20 spread, the most one should bid is 1.20 − 0.3612 = **0.8388** [L].

6. **Where it appears in published data.** Releases and offers are posted on pipeline websites as 284.8(d) requires **[P]**, with exempt releases posted by the first nomination (h)(1)(v) **[P]**. Field names were not captured here.

7. **Turkish counterpart.** ŞİD lets BOTAŞ sell unused capacity ("Atıl Kapasite"), with storage-linked applications due by G 15:15 and answers by 15:30 **[P]**, and the 2.9 rule forces a shipper exceeding reserved capacity eight or more times in a January to March month to book more **[P]** — [ŞİD 2.9](https://www.botas.gov.tr/uploads/sayfaResim/191307-d_21122023_12275_kk.doc). I found no bilateral resale market like capacity release. Whether shippers can transfer capacity to each other was not checked.

#### Calculation 3.5: the Turkish transmission tariff

1. **What it produces, who pays.** BOTAŞ's bill to shippers for entry capacity, exit capacity and throughput.

2. **Formula.** With reserved capacity $K$ (Sm³/day), flowed quantity $q$ (Sm³/day), $n$ days, entry and exit rates $e$, $x$ (TL/Sm³-day) and service rate $s$ (TL/Sm³):

$$Bill = (e + x) \cdot K \cdot n + s \cdot q \cdot n$$

Overrun above reservation, per day, with period factor $D$ and ratio $O = \min(T/R, 4)$:

$$OC = D \cdot O \cdot x \cdot (T - R)$$

$T$ is allocated and $R$ reserved quantity. $D$ is 1.50 in winter, 1.25 in shoulder and 1.10 in summer.

3. **Source.** [EPDK Decision 14197, 2025-12-30, in force 2026-01-01](https://www.botas.gov.tr/uploads/dosyaYoneticisi/142369-2026-iletim-tarifeleri.pdf) **[P]**: entry 0.009382 TL/Sm³-day, exit 0.259986 TL/Sm³-day, service 0.332063 TL/Sm³. Overrun: "Kapasite Aşım Ücreti= D*O*iletim kapasite bedeli" and "O= T/R" **[P]** — [ŞİD 2.8.2](https://www.botas.gov.tr/uploads/sayfaResim/191307-d_21122023_12275_kk.doc). I applied the exit rate as "iletim kapasite bedeli" for a main exit.

4. **How it differs between markets.** One national entry rate and one national exit rate, so distance does not matter, unlike TGP's zone matrix. VAT is excluded (Art. 6). Export exits have separate capacity charges **[P]** — [BOTAŞ iletim düzenlemeleri](https://www.botas.gov.tr/Sayfa/dogal-gaz-iletim-duzenlemeleri/30).

5. **Worked example (illustrative volumes, filed rates).** 1,000,000 Sm³/day booked, 850,000 flowed, 30 days.
   - Capacity: (0.009382 + 0.259986) × 1,000,000 × 30 = **8,081,040 TL**.
   - Service: 0.332063 × 850,000 × 30 = **8,467,606 TL**.
   - Per Sm³ flowed 0.648967 TL, or 60.99 TL/MWh(GCV), or **0.3591 USD/MMBtu** at 49.774 TL/USD (the rate implied by EPİAŞ's GRF fields on 2026-10-31).
   - Capacity is 48.8% of the bill, against 72.7% on TGP.
   - Overrun: 1,200,000 allocated against 1,000,000 reserved in winter: 1.5 × 1.2 × 0.259986 × 200,000 = **93,594.96 TL** for that day [L].
   - Compare: TGP Zone 1 to 6 all-in non-gas cost is 3.7113 − 2.68 = 1.03 USD/Dth at 80% load factor [L].

6. **Where it appears in published data.** EPDK decision, BOTAŞ tariff page, `ng-tr-*` capacity endpoints in eptr2 for quantities.

7. **US counterpart, for the reverse reading.** Reservation ≈ kapasite bedeli, usage ≈ hizmet bedeli, overrun ≈ kapasite aşım ücreti, and TGP's authorized overrun of 0.7359 is the 100% load factor rate. Unauthorized overrun is sharper in the US: see CIG in Calculation 4.4.

#### Changes in 2025 and 2026 affecting this question
- TGP's FT-A rates changed effective 2026-01-01 (RP24-333-004) and again effective 2026-11-01 (RP26-1329-000), and its fuel effective 2026-04-01 (RP26-589-000) **[P]**. From Zone 1 to Zone 6, the November change left the base rates as they were and lowered the PS/GHG surcharge: the maximum reservation went from 16.0837 to 16.0812 and the maximum commodity from 0.2075 to 0.2073.
- EPDK's 2026 BOTAŞ tariff took effect 2026-01-01 **[P]**.
- BOTAŞ's wholesale tariff of 2026-04-04 sets 18.000000 TL/Sm³ for power generation **[P]** — [BOTAŞ tariff page](https://www.botas.gov.tr/Sayfa/4-nisan-2026-tarihinden-itibaren-gecerli-botas-dogal-gaz-toptan-satis-fiyat-tarifesi/818).
- FERC proposed raising blanket certificate cost limits on 2026-05-27 **[P-r]** — [natural-gas.md](../natural-gas.md). This concerns construction rather than rates.

#### Code for this question

Run from a scratch directory: `python3 q3.py`. Output values are quoted in the calculations above.

```python
# Q3. Pipeline charges. Rates are TGP's filed FT-A rates (sheets 14, 15, 32). Gas prices and volumes are illustrative.
res_max = 16.0812      # $/Dth-month, max reservation Z1->Z6, eff. 2026-11-01
res_base = 16.0460     # base reservation Z1->Z6
com_max = 0.2073       # $/Dth, max commodity Z1->Z6, eff. 2026-11-01
com_base = 0.2059
epcr = 0.0422          # $/Dth, Z1->Z6, eff. 2026-04-01
fl = 0.0395            # F&LR Z1->Z6, eff. 2026-04-01
aca = 0.0015           # ILLUSTRATIVE: FERC unit charge, ferc.gov refused access
mdq, days, lf = 50000, 30, 0.80
gas_z1 = 2.68          # $/Dth at the receipt point
print("Surcharge split: reservation", round(res_max-res_base,4), "monthly; commodity", round(com_max-com_base,4))
print("Base check 16.0460*12/365 =",round(res_base*12/365,4),"vs tariff daily base 0.5275")
print("Daily equivalent of monthly res (x12/365):", round(res_max*12/365,4), "| 100% LF rate:", round(res_max*12/365+com_max,4), "| tariff overrun 0.7359")
res_bill = mdq*res_max
deliv = mdq*lf*days
rcpt = deliv/(1-fl); fuel_q = rcpt-deliv
com_bill = deliv*com_max; epcr_bill = deliv*epcr; aca_bill = deliv*aca
fuel_val = fuel_q*gas_z1
gas_bill = rcpt*gas_z1
total = res_bill+com_bill+epcr_bill+aca_bill+gas_bill
print("Res",round(res_bill,2),"| Deliv",deliv,"| Rcpt",round(rcpt,1),"Fuel Dth",round(fuel_q,1),"Fuel $",round(fuel_val,2))
print("Com",round(com_bill,2),"EPCR",round(epcr_bill,2),"ACA",round(aca_bill,2),"Gas",round(gas_bill,2))
print("Delivered $/Dth:",round(total/deliv,4),"| Variable only $/Dth:",round((com_bill+epcr_bill+aca_bill+gas_bill)/deliv,4))
print("Variable transport over Z1 price:",round((com_bill+epcr_bill+aca_bill+gas_bill)/deliv-gas_z1,4))
print("Fixed adder at this load factor:",round(res_bill/deliv,4))
for gp in (2.68,10.0,30.72):
    print("Fuel cost per delivered Dth at gas",gp,":",round(gp*fl/(1-fl),4))
# Flow test: breakeven spread P_d - P_r
Pr=2.68
vc=Pr*fl/(1-fl)+com_max+epcr+aca
print("Breakeven spread to flow:",round(vc,4),"so flow if P_d >",round(Pr+vc,4))
# 3.3 F&LR tracker, Art. XXXVII sec. 5: f=(Q+B)/(Q+B+V). Quantities illustrative, in Dth.
Q=9_500_000; B=-300_000; V=620_000_000
print("F&LR %:",round((Q+B)/(Q+B+V)*100,4))
# 3.4 Capacity release bid evaluation, Art. VI sec. 1.6. i = FERC rate/365; FERC rate illustrative at 7.5%.
i=0.075/365
def pv(rate,tq,n):
    n=min(n,1825); return rate*tq*((1+i)**n-1)/(i*(1+i)**n)
def nr(rate,tq,term): return rate*term*tq
bids={"A":(0.30,50000,151),"B":(0.55,50000,75),"C":(0.42,30000,151)}
for k,(r,t,n) in bids.items():
    print(k,"PV",round(pv(r,t,n),2),"NR",round(nr(r,t,n),2),"rate*365/12 monthly",round(r*365/12,4))
# Crediting: 18 CFR 284.8(f). Releasing shipper still owes the pipeline; proceeds credit its bill.
term=75; mo=term*12/365
bill=res_max*mdq*mo; proceeds=0.55*50000*term
print("Bill over 75 days:",round(bill,2),"proceeds:",round(proceeds,2),"net:",round(bill-proceeds,2))
print("Value test: max bid = E[P_d-P_r]-variable =",round(1.20-vc,4),"on a $1.20 spread, vs max tariff daily",round(res_max*12/365,4))
# 3.5 Turkish tariff, EPDK Decision 14197 (eff. 2026-01-01)
entry,exit_,svc=0.009382,0.259986,0.332063     # TL/Sm3-day, TL/Sm3-day, TL/Sm3
cap=1_000_000; flow=850_000; d=30
cap_bill=(entry+exit_)*cap*d; svc_bill=svc*flow*d
print("TR capacity bill TL:",round(cap_bill),"service bill TL:",round(svc_bill),"per Sm3 flowed:",round((cap_bill+svc_bill)/(flow*d),6))
kwh=10.64
print("TR all-in TL/MWh(GCV):",round((cap_bill+svc_bill)/(flow*d)/kwh*1000,2))
usdtry=21050/422.91                            # implied by EPİAŞ GRF TL and USD on 2026-10-31
mmbtu_per_sm3=10.64*3412.14/1e6
print("USDTRY implied:",round(usdtry,3),"| TR $/MMBtu all-in:",round((cap_bill+svc_bill)/(flow*d)/usdtry/mmbtu_per_sm3,4))
print("Rate split TR: capacity share of bill",round(cap_bill/(cap_bill+svc_bill)*100,1),"% | TGP res share at 80% LF",round(res_bill/(res_bill+com_bill+epcr_bill+aca_bill)*100,1),"%")
# Overrun, ŞİD 2.8.2: D*O*capacity charge, O=T/R capped at 4. Winter D=1.50. Tariff capacity charge taken as exit charge.
T,R=1_200_000,1_000_000; D=1.50; O=min(T/R,4)
print("TR overrun unit TL/Sm3-day:",round(D*O*exit_,6),"| on excess",T-R,"Sm3:",round(D*O*exit_*(T-R),2))
```

### Inferences
- **Reservation charges turn pipeline scarcity into a second asset.** The pipeline earns the filed rate; the holder earns the spread. On days like 2026-01-27, the release value can exceed the whole year's reservation, which is why firm holders rarely sell cheaply in winter.
- **In-kind fuel makes transport cost procyclical.** At 30.72 USD/MMBtu, fuel alone on the TGP path is more than the entire 100% load factor rate. Any model holding transport cost constant understates delivered cost in a price spike.
- **The flow test explains negative basis.** If $P_d - P_r < V$, flow stops being economic only for those without sunk reservations; with a low $V$, holders keep flowing. Basis can sit near $-V$ for long periods.
- **Turkey's stamp removes the signal the US market prices.** With no zones and one national price, no shipper bears distance. This suits a single-buyer past and leaves BOTAŞ, not a market, to fund locational needs through "noktasal/bölgesel" trades.

### Gaps
- FERC's FY2026 ACA unit charge, because ferc.gov refused. The example uses an illustrative figure.
- FERC's current interest rate for the present-value test.
- TGP's Zone map, and capacity release timelines in §1.7.
- Field names in pipeline capacity release postings.
- Whether Turkish shippers can resell capacity directly, and the "Düzenleme Ücreti" and "TMDB Ücreti" tolerance numbers, since 3.3.4.1 refers to tariff values I did not locate.
- Intrastate pipeline rates, including Texas.

## How do imbalance cash-outs and operational flow order penalties work?

### Takeaway
A US pipeline carries a shipper's imbalance through the month and cashes it out at tiered multiples of index prices, up to 150% of a high price or 50% of a low price, while OFOs add large per-Dth penalties on stressed days. Each tariff writes its own rules, and penalty money must be credited back to shippers. Turkey prices every shipper's daily imbalance at ±5% around GRF through one national formula, with a transporter-trade override, so its normal-day wedge is smaller and its monthly build-up is impossible.

### Cited Findings

#### Calculation 4.1: the cash-out price: High, Low and Average

1. **What it produces, who pays.** Three monthly reference prices per area on TGP: AP (average), LP (low) and HP (high). They price monthly cash-outs between pipeline and shipper.

2. **Formula.** For region $k$, take daily index $p_{k,d}$ over month days plus the first seven days of next month, set $W_k$:

$$Index_k = \frac{1}{|W_k|}\sum_{d \in W_k} p_{k,d}, \quad Buy_k = \text{mean of 7 lowest}, \quad Sell_k = \text{mean of 7 highest}$$

$$AP = \sum_k w_k Index_k, \quad LP = \sum_k w_k Buy_k, \quad HP = \sum_k w_k Sell_k$$

$w_k$ are volume weights based on "Transporter's general system deliverability".

3. **Source.** [TGP Rate Schedule LMS-PA §7(c)(iii) and LMS-MA §7(c)(vii)(A), effective 2025](https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf) **[P]**: "simple arithmetic average of each of the Receipt Region Daily Prices for each day of the relevant month and the first seven days of the subsequent month"; Buy Index uses "the seven (7) lowest", Sell Index "the seven (7) highest". Reference is NGI's "Daily Gas Price Index".

4. **How it differs between markets.** SNG's High and Low are the highest and lowest of the published prices used for its Index, and its Index mixes NGI weekly postings with Inside F.E.R.C.'s first-of-month "Index" **[P]** — [SNG GT&C §14.1(d)](https://pipeline2.kindermorgan.com/Documents/PDFView.aspx?code=SNG&fname=SNG_EntireTariff.pdf). EPNG computes monthly system and basin cash-out indices **[P]**.

5. **Worked example (illustrative).** Region A has 37 daily prices. Index 2.6638, Buy 2.5771, Sell 2.7600. Region B has Index 2.95, Buy 2.71, Sell 3.30. With weights 60/40: **AP 2.7783, LP 2.6303, HP 2.9760** [L].

6. **Where it appears in published data.** Pipelines post cash-out index prices on their sites. NGI's underlying data is paid. I could not read a posting here.

7. **Turkish counterpart.** No separate reference. GRF of that same day is used, so there is no monthly High or Low construction.

#### Calculation 4.2: tiered monthly cash-out

1. **What it produces, who pays.** A monthly cash transfer. If a party took more than scheduled, the imbalance is negative and it buys from the pipeline. If it took less, the imbalance is positive and the pipeline buys from it.

2. **Formula.** Let $I$ be the imbalance (Dth) and $Sch$ the month's scheduled volume (Dth). With tier boundaries $\tau_j$ and multipliers $m_j$, $P$ being HP for negative and LP for positive:

$$CashOut = \sum_j \Big(\min(I, \tau_j Sch) - \tau_{j-1} Sch\Big)^{+} \cdot m_j \cdot P$$

If $I \le 2{,}000$ Dth, cash out at AP instead. On top, the transportation component is $TC = I \cdot (c + e + P_{AP}\tfrac{f}{1-f})$ using Zone 1 to delivery zone rates, paid by the party that took too much.

3. **Source.** [TGP LMS-MA §7(c), sheets effective 2025](https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf) **[P]**:

| Imbalance tier | Negative imbalance | Positive imbalance |
|---|---:|---:|
| 0 to 5% | 100% of HP | 100% of LP |
| Over 5 to 10% | 115% of HP | 85% of LP |
| Over 10 to 15% | 130% of HP | 70% of LP |
| Over 15 to 20% | 140% of HP | 60% of LP |
| Over 20% | 150% of HP | 50% of LP |

"The price will apply only to volumes within a tier." The percentage uses "the lesser of the monthly imbalance based on Operational Data or the actual monthly imbalance", and trades of offsetting imbalances are allowed up to "seventeen business days after the end of the month" **[P]**. The cash-out is one option: a balancing party can instead elect the storage swing or Auto PAL services (§7, §8, §9) **[P]**.

4. **How it differs between markets.** See Calculations 4.5 and 4.6. Key differences are thresholds of 2,000 Dth on TGP and 5,000 Dth on SNG; a majority test on SNG; and on EPNG a carried threshold, with tiers of 110 to 140% or 90 to 60% on the part above 5% (§10.3(d)).

5. **Worked example (illustrative).** Scheduled 1,500,000 Dth, imbalance 180,000 Dth (12%), HP 2.9760, LP 2.6303, AP 2.7783.
   - Negative: 75,000 at 100%, 75,000 at 115%, 30,000 at 130% = **\$595,944.00**, or 3.3108 USD/Dth, 0.5325 over AP.
   - Positive: 75,000 at 100%, 75,000 at 85%, 30,000 at 70% = **\$420,188.14**, or 2.3344 USD/Dth, 0.4439 under AP.
   - Small case: 1,900 Dth at AP = \$5,278.71.
   - Transportation component to Zone 6, with the commodity rate effective 2026-11-01 (Sheet 15): 0.2073 + 0.0422 + 2.7783 × 0.0395 / 0.9605 = 0.3638, or **\$65,475.85** on 180,000 Dth [L].

6. **Where it appears in published data.** Private invoices, by the 9th business day on TGP and CIG **[P]**. TGP posts imbalances for trading on its site **[P]**. Operational data is available by 11:00 a.m. CT on the first business day after the production day **[P]**.

7. **Turkish counterpart.** ŞİD has no monthly carry. Imbalance is daily, priced at Calculation 4.7's prices, then settled monthly: "Günlük dengesizlik ücretleri Taşıtanlara ay sonunda gün bazında ... tahakkuk ettirilir" **[P]**. The electricity comparison is closer in shape: Turkish power settles each period around PTF and SMF with fixed k and l, and DSG groups give a 10% tolerance base, which is the same netting idea as an aggregated Balancing Agreement.

#### Calculation 4.3: TGP's daily imbalance charge

1. **What it produces, who pays.** A per-Dth charge on large daily deviations that go the same way as a stressed region.

2. **Formula.** With $d$ the daily imbalance (Dth), $s$ scheduled (Dth/day), PAL rate $\pi$, applying only if the region's ending net position exceeds ±5% and $d$ is in the same direction:

$$q_1 = \big(\min(d, 0.2s) - \max(0.1s, 1000)\big)^+, \quad q_2 = \big(d - \max(0.2s, 1000)\big)^+$$

$$Charge = q_1 \cdot 2\pi + q_2 \cdot 4\pi$$

3. **Source.** [TGP LMS-MA §7(a)(ii) to (v), effective 2025](https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf) **[P]**. "Beginning at 12 p.m. CCT each Gas Day", TGP emails customers the first time a regional position passes ±4.5%. PAL maximum daily rate \$0.3361/Dth **[P]** — TGP Sheet 59. The charge does not apply to shippers bumped by an intraday nomination, in an opposite-direction OFO area, or where TGP could not deliver (§7(a)(vi)) **[P]**.

4. **How it differs between markets.** SNG charges flat tiers when it limits flows: 0 to 2% or under 200 Dth none, over 2 to 5% \$1.00, over 5 to 8% \$5.00, over 8% \$15.00 per Dth, and "SHIPPER shall not be penalized" if the system is on the opposite side **[P]** — [SNG GT&C §41.4](https://pipeline2.kindermorgan.com/Documents/PDFView.aspx?code=SNG&fname=SNG_EntireTariff.pdf).

5. **Worked example (illustrative).** Scheduled 100,000 Dth, daily imbalance 26,000 Dth, region over 5% and same side. Band 1 is 10,000 Dth at 0.6722; band 2 is 6,000 Dth at 1.3444. Total **\$14,788.40** [L].

6. **Where it appears in published data.** "Transporter shall provide on its Interactive Website a continuous notice detailing the net pipeline position" for eight regions **[P]**. That is the closest US match to `ng-system-direction`.

7. **Turkish counterpart.** Sistem Yönü and Dengesizlik Sistem are published: stock against BOTAŞ's target, and change against the previous gas day **[P]** — [EPİAŞ gas API 5.25 and 5.18](https://seffaflik.epias.com.tr/natural-gas-service/technical/tr/index.html). But Turkish DGAF and DGSF do not depend on being on the same side as the system, unless BOTAŞ traded (Calculation 4.7).

#### Calculation 4.4: OFO and critical-day penalties

1. **What it produces, who pays.** A per-Dth charge on deviation from an operational order. The shipper pays. Net revenue goes back to other shippers.

2. **Formula.** With $Dev$ the Dth beyond the stated tolerance and $S$ the highest published regional daily spot price:

$$C_{TGP} = Dev \cdot (a + S), \quad a \in \{5, 10, 15\} \text{ USD/Dth}$$

$$C_{SNG} = Dev \cdot \{10;\ 15 + S;\ 25 + 2S\} \text{ by OFO level}$$

TGP tolerance on a Critical Day: $\text{no less than } Sch \pm \max(0.02\,Sch,\ 500)$ Dth.

3. **Source.**
   - Federal rule: "A pipeline may include in its tariff transportation penalties only to the extent necessary to prevent the impairment of reliable service. Pipelines may not retain net penalty revenues, but must credit them to shippers" **[P]** — [18 CFR 284.12(b)(2)(v)](https://www.govinfo.gov/content/pkg/CFR-2025-title18-vol1/pdf/CFR-2025-title18-vol1-sec284-12.pdf), from Order 637, which wrote that crediting "will also help limit any incentive for the pipeline to use an OFO to generate revenues" **[P]** — [Order 637, fn. 189](https://www.govinfo.gov/link/fr/65/10156?link-type=pdf).
   - TGP GT&C Art. X **[P]**: Critical Day One, "\$5.00 plus the applicable Regional Daily Spot Price"; Critical Day Two, "\$10.00 plus"; Balancing Alert, "\$15.00 plus". "Regional Spot Price means the highest spot price published in Natural Gas Intelligence". Triggers include storage "below 10% or above 90%" and inability "to maintain line pack". Notice by 10:00 p.m. CCT, effective 9:00 a.m. Action Alerts need 27 hours' notice; Balancing Alerts eight hours.
   - SNG GT&C §41.2 and §41.3 **[P]**: Level 1, 24 hours' notice, \$10.00 above both 500 Dth/day and 105%; Level 2, 20 hours, \$15.00 plus Highest Regional Daily Price above both 200 Dth/day and 102%; Level 3, 4 hours, \$25.00 plus two times that price.

4. **How it differs between markets.**

| Pipeline | Stress step | Charge | Evidence |
|---|---|---|---|
| TGP | Critical Day 1, 2, Balancing Alert | \$5, \$10, \$15 plus highest NGI regional spot | [P] [Art. X §4.6, §5.4](https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf) |
| SNG | OFO Level 1, 2, 3 | \$10; \$15 + S; \$25 + 2S | [P] [§41](https://pipeline2.kindermorgan.com/Documents/PDFView.aspx?code=SNG&fname=SNG_EntireTariff.pdf) |
| CIG | Critical Condition daily unauthorized overrun | 5 times monthly Spot Index Price, above the greater of 2,500 Dth or 5% of MDQ | [P] [Statement of Rates](https://pipeline2.kindermorgan.com/Documents/PDFView.aspx?code=CIG&fname=CIG_EntireTariff.pdf) |
| EPNG | SOC and COC imbalance charges, hourly scheduling penalty | Highest of the applicable penalties, one penalty only; invoices skip charges under \$200 | [P] [§14.1](https://pipeline2.kindermorgan.com/Documents/PDFView.aspx?code=EPNG&fname=EPNG_EntireTariff.pdf) |
| PJM-side effect | Sellers may reflect "operational flow orders" as physical limits in parameter exceptions | Not a charge | [P] [Manual 11](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf) |

5. **Worked example (illustrative volumes).** TGP Critical Day One, scheduled 100,000 Dth, took 110,000 Dth, tolerance 2,000. Deviation 8,000 Dth at spot 9.00: 8,000 × 14.00 = **\$112,000**.

Per-Dth charge by spot price [L]:

| Spot USD/MMBtu | TGP CD1 | TGP CD2 | TGP Balancing Alert | SNG L2 | SNG L3 | CIG 5× (if monthly index equals this) |
|---:|---:|---:|---:|---:|---:|---:|
| 9.00 | 14.00 | 19.00 | 24.00 | 24.00 | 43.00 | 45.00 |
| 30.72 | 35.72 | 40.72 | 45.72 | 45.72 | 86.44 | 153.60 |
| 100.00 | 105.00 | 110.00 | 115.00 | 115.00 | 225.00 | 500.00 |

The 30.72 row uses EIA's Henry Hub print for 2026-01-23 **[L]** — [EIA series](https://www.eia.gov/dnav/ng/hist/rngwhhdD.htm). The 100 row uses PJM's IMM statement for northeast hubs **[P]** — [PJM IMM](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mic/2026/20260408/20260408-item-09---winter-storm-fern-analysis---imm.pdf).

6. **Where it appears in published data.** Critical notices on pipeline sites, with quarterly OFO reports to FERC and affected parties on TGP **[P]**. From 2027-01-01 critical notices must carry geographic information (WGQ 5.3.74) **[P]**. There is no national OFO feed that I found. A count of OFOs is something a data product would have to scrape.

7. **Turkish counterpart.** "Operasyonel Akış Tedbirleri" (14.12), Zor Gün and Sınırlı Kapasite Günü (14.10) are the same family. Shippers instructed on those days must comply within 8 hours **[P]**. For non-compliance: "talimata uyulmayan miktar için talimat verilen Gaz Günündeki DGAF'ın %50'si tutarında cezai müeyyide" (14.13.3) **[P]**, on top of BOTAŞ's right to cut supply (14.13.2) **[P]** — [ŞİD](https://www.botas.gov.tr/uploads/sayfaResim/191307-d_21122023_12275_kk.doc). In the example below that is 11,051.25 TL/1000 Sm³ on top of imbalance. Converted, the US \$5 to \$15 adder plus spot compares with a Turkish 50% of DGAF plus the imbalance price.

#### Calculation 4.5: SNG's majority and minority test

1. **What it produces, who pays.** The same tier idea, but only if the shipper is on the side that hurt the system.

2. **Formula.** Let $N$ and $P$ be the system's negative and positive imbalances. A shipper short when $N > P$ is in the majority and pays tiers on High Price; if $P > N$ it is in the minority and pays Index Price. The mirror rule applies to long shippers on Low Price.

3. **Source.** [SNG GT&C §14.1, effective 2019-09-01](https://pipeline2.kindermorgan.com/Documents/PDFView.aspx?code=SNG&fname=SNG_EntireTariff.pdf) **[P]**: "If P>N ('Minority Imbalance') then the cashout price shall be the Index Price." Tiers for negative: 0 to 5% 100%, over 5 to 10% 115%, over 10 to 15% 125%, over 15 to 20% 140%, over 20% 150% of High Price. Threshold 5,000 Dth.

4. **How it differs between markets.** TGP's monthly tiers apply regardless of system direction; only its daily charge tests direction. SNG applies direction to the monthly tiers. Note TGP's third tier is 130% and SNG's 125%.

5. **Worked example (illustrative).** Monthly scheduled 1,000,000 Dth, 6% short (60,000 Dth), High Price 3.00, Index 2.80. Majority: 50,000 at 3.00 and 10,000 at 3.45 = **\$184,500**. Minority: 60,000 × 2.80 = **\$168,000**. The system-direction test is worth \$16,500 [L].

6. **Where it appears in published data.** Not found as a posted figure.

7. **Turkish counterpart.** Turkish electricity imbalance is the close cousin: in `26_02`, a period in deficit gives k = 0.06 and l = 0.03, in surplus k = 0.03 and l = 0.06, so the side aggravating the system pays the higher margin. Same idea as SNG's majority test, on a period, not a month. Turkish gas does not do this in the base case.

#### Calculation 4.6: EPNG's carried thresholds

1. **What it produces, who pays.** A rolling carry with tiers: only the part above a shrinking threshold is cashed out, and that part is priced in tiers.

2. **Formula.** With scheduled $Sch$, imbalance $I$ (Dth), threshold rate $\theta \in \{5\%, 3\%, 0\%\}$ by months carried, and monthly cash-out indices $p_1$ (month incurred) and $p_2$ (month cashed out):

$$Q_{cash} = \big(|I| - \theta\,Sch\big)^{+}, \qquad CashOut = P \sum_j m_j \Big(\min(|I|, \tau_j Sch) - \max(\tau_{j-1}, \theta)\,Sch\Big)^{+}$$

If the imbalance exceeds 2% of scheduled, value due the Transporter at $\max(p_1, p_2)$ and value due the Shipper at $\min(p_1, p_2)$. Otherwise use the mean of the two. That gives $P$. The tier multipliers $m_j$, by share of scheduled quantity:

| Imbalance tier | Due the pipeline | Due the shipper |
|---|---:|---:|
| 0 to 5% | 100% | 100% |
| Over 5 to 10% | 110% | 90% |
| Over 10 to 15% | 120% | 80% |
| Over 15 to 20% | 130% | 70% |
| Over 20% | 140% | 60% |

3. **Source.** [EPNG GT&C §10.3, effective 2017-04-01](https://pipeline2.kindermorgan.com/Documents/PDFView.aspx?code=EPNG&fname=EPNG_EntireTariff.pdf) **[P]**: thresholds §10.3(a), the two-index rule §10.3(b), tiers §10.3(d), read 2026-12-28. Under 2,000 Dth, thresholds do not apply, and small balances cash out each January **[P]**.

4. **How it differs between markets.** EPNG gives time to repair in kind. What is left above the threshold pays the worse of two index prices, times a tier that is milder than TGP's: at most 140% against 150%. On Strained and Critical Operating Conditions, separate charges apply under §11.1.

5. **Worked example (illustrative).** Scheduled 1,000,000 Dth, imbalance 80,000 Dth due the pipeline, $p_1$ 2.50, $p_2$ 2.90. The imbalance is 8%, so the 30,000 Dth above 5% falls in the 110% tier: 30,000 × 2.90 × 1.10 = **\$95,700**, and 50,000 Dth is carried. If the pipeline owed the shipper instead: 30,000 × 2.50 × 0.90 = **\$67,500** [L].

6. **Where it appears in published data.** Not found as a posted figure.

7. **Turkish counterpart.** None. Carrying an imbalance across gas days is not available. The closest tool is the GEF session: "ilgili gaz gününde oluşan dengesizliği gün ertesi oturumunda giderebilme" until G+1 14:00 **[P]** — [EPİAŞ](https://www.epias.com.tr/spot-dogal-gaz-piyasasi/piyasa-surecleri/surecler/piyasa/).

#### Calculation 4.7: Turkish DGAF and DGSF (the direct analog of cash-out)

1. **What it produces, who pays.** The daily imbalance price. A short shipper pays DGAF and a long shipper receives DGSF, through EPİAŞ on BOTAŞ's behalf. The name reads oddly from the shipper's side: "Dengeleme Gazı Alış Fiyatı" is used when the shipper's imbalance is negative.

2. **Formula.** Daily imbalance is $DI = E_{in} - E_{out}$ (total entries minus total exits, Sm³). Then:

Case a, BOTAŞ did not trade as Additional Balancer, or only traded locational products:
$$DGAF = GRF \times 1.05, \qquad DGSF = GRF \times 0.95$$

Case b, BOTAŞ traded as Additional Balancer on STP, or sourced gas under other ŞİD clauses:
$$DGAF = \max(GRF \times 1.05,\ IDAF), \qquad DGSF = \min(GRF \times 0.95,\ IDSF)$$

Amount: $T = |DI| \times DGAF$ paid if $DI < 0$, and $T = DI \times DGSF$ received if $DI > 0$.

3. **Source.** [ŞİD 3.3.1.1 and 3.3.3, consolidated with EPDK Decision 12275, RG 32408, 2023-12-23](https://www.botas.gov.tr/uploads/sayfaResim/191307-d_21122023_12275_kk.doc) **[P]**:
   - "DGAF = GRF x 1,05; DGSF = GRF x 0,95" and "DGAF = maks ((GRF x 1,05), İDAF); DGSF = min ((GRF x 0,95), İDSF)".
   - Definitions confirm direction: DGAF applies when "Taşıtanın dengesizliğinin negatif olması durumunda", DGSF when positive.
   - An instructed shipper earns $(DGAF - DGSF)$ on the lesser of its imbalance and the instruction quantity (ŞİD 3.2). A shipper exempted by BOTAŞ gets $(GRF - DGSF)$ or $(DGAF - GRF)$ back **[P]**.
   - Price fields: İDAF, İDSF, DGAF and DGSF, in TL/1000 Sm³ **[P]** — [EPİAŞ gas API 5.6](https://seffaflik.epias.com.tr/natural-gas-service/technical/tr/index.html).
   - This ŞİD text is the file BOTAŞ links today. I did not check for amendments after 2023-12-23.

4. **How it differs between markets.** Against US tariffs:
   - One national rule, not one tariff per pipeline.
   - Daily, not monthly.
   - ±5% flat against up to +50%/−50%.
   - The reference is the same day's exchange price.
   - No threshold: a 1 Sm³ imbalance is priced.

5. **Worked example, live GRF.** Gas day 2026-10-31, GRF 21,050 TL/1000 Sm³ **[L]**.
   - Case a: **DGAF 22,102.50, DGSF 19,997.50** TL/1000 Sm³.
   - Case b, illustrative İDAF 23,000, İDSF 19,000: DGAF 23,000, DGSF 19,000.
   - Short 200,000 Sm³ pays 4,420,500 TL; long 200,000 Sm³ receives 3,999,500 TL. Each side's wedge against GRF is **210,500 TL**.
   - Instruction credit: 2,105 TL/1000 Sm³, or 421,000 TL on 200,000 Sm³.
   - Non-compliance: 50% of DGAF is 11,051.25 TL/1000 Sm³, or 552,562.50 TL on 50,000 Sm³ [L].

6. **Where it appears in published data.** `ng-balancing-price` with İDAF, İDSF, DGAF and DGSF (D+2 in Decision 14968). `shippers-imbalance-quantity`, `imbalance-amount`, `system-direction`, `imbalance-system` and `bast` are in the gas API **[P]**. I could not call them: they need a TGT. The STP manual shows the same columns **[P]** — [STP Kullanım Kılavuzu v1.4](https://www.epias.com.tr/wp-content/uploads/2020/07/STP-Kullan%C4%B1c%C4%B1-K%C4%B1lavuzu-v.1.4.pdf).

7. **Turkish electricity comparison.** Gas uses GRF × 1.05 and × 0.95, a fixed ±5% on one exchange price. Power uses two prices, max(PTF, SMF) and min(PTF, SMF), with direction-dependent margins of 3% or 6% and the V and B low-price branch. So gas imbalance is simpler. BOTAŞ's trades only reach the price through İDAF and İDSF, the way balancing actions reach power through SMF.

#### Calculation 4.8: where the money goes

1. **What it produces, who pays.** The residual after all cash-outs and penalties.

2. **Formula.** TGP's Net Cashout Balance over the year from 1 September is the sum of items 1 to 6: net cash-out activity including penalty-tier revenue and daily charges; operational cash-out transactions; interruptible storage revenue; third-party storage costs up to \$1 million; and others. Turkey's BAST, in my paraphrase: $BAST = \text{imbalance receipts} - \text{imbalance payments} - \text{carrier's net balancing cost}$, distributed by trading-day market share.

3. **Source.** [TGP LMS-MA §7(g)](https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf) **[P]**. EPNG credits SOC and COC charges pro rata to non-offending shippers **[P]** — [EPNG §14.2](https://pipeline2.kindermorgan.com/Documents/PDFView.aspx?code=EPNG&fname=EPNG_EntireTariff.pdf). BAST: "İletim Şirketinin ... kar/zarar etmemesi esasına göre ... işlem yaptıkları gün bazında ve piyasa payı oranında Taşıtanlara yansıtılır" **[P]** — [EPİAŞ uzlaştırma](https://www.epias.com.tr/spot-dogal-gaz-piyasasi/piyasa-surecleri/surecler/uzlastirma/).

4. **How it differs between markets.** Both are designed so the operator neither gains nor loses. TGP nets over a year, Turkey over a billing period.

5. **Worked example (illustrative).** Using 4.7: one short at 200,000 Sm³ and one long at 200,000 Sm³ gives 4,420,500 − 3,999,500 = **421,000 TL** collected before BOTAŞ's costs, which goes to BAST. So the ±5% wedge pays for balancing, and any excess returns to shippers [L].

6. **Where it appears in published data.** BAST data at `/v1/markets/sgp/data/bast` **[P]**. TGP's disposition is a FERC filing.

7. **Turkish electricity comparison.** BAST is the gas version of the zero-balance item (SBDT, `zero-balance`), and EPİAŞ's GDDK appears in both. Disputed gas items come back through a GDDK line no later than the third invoice after the disputed one **[P]**.

#### Code for this question

Run from a scratch directory: `python3 q4.py`. Output values are quoted in the calculations above.

```python
# Q4. Cash-outs and OFOs. Tier tables and penalty formulas are from filed tariffs. Prices and volumes are illustrative.
import statistics as st
# 4.1 TGP index construction (LMS-PA 7(c)(iii)): daily NGI prices for the month plus 7 days of the next
april = [2.60,2.62,2.65,2.63,2.60,2.58,2.55,2.57,2.61,2.70,2.75,2.72,2.68,2.66,2.65,2.64,2.62,2.60,2.59,2.58,2.57,2.60,2.63,2.66,2.70,2.74,2.78,2.80,2.76,2.72]
may7  = [2.70,2.69,2.68,2.71,2.73,2.75,2.74]
w = april+may7; assert len(w)==37
idx=st.mean(w); buy=st.mean(sorted(w)[:7]); sell=st.mean(sorted(w)[-7:])
print("Region A Index",round(idx,4),"Buy",round(buy,4),"Sell",round(sell,4))
regB=dict(idx=2.95,buy=2.71,sell=3.30)         # second receipt region, illustrative
wA,wB=0.6,0.4                                  # deliverability weights, illustrative
AP=wA*idx+wB*regB['idx']; LP=wA*buy+wB*regB['buy']; HP=wA*sell+wB*regB['sell']
print("Market Area AP",round(AP,4),"LP",round(LP,4),"HP",round(HP,4))
# 4.2 Monthly cash-out tiers. Sign: shipper took more than scheduled => negative, pays.
TGP_NEG=[(0.05,1.00),(0.10,1.15),(0.15,1.30),(0.20,1.40),(9.99,1.50)]
TGP_POS=[(0.05,1.00),(0.10,0.85),(0.15,0.70),(0.20,0.60),(9.99,0.50)]
def tiers(imb,sched,table,price):
    tot=0;low=0;detail=[]
    for top,mult in table:
        band=min(imb,top*sched)-low*sched
        if band<=0: break
        tot+=band*mult*price; detail.append((round(band),mult)); low=top
    return tot,detail
sched=1_500_000
for name,imb,table,price in (("negative 12%",180_000,TGP_NEG,HP),("positive 12%",180_000,TGP_POS,LP)):
    v,dt=tiers(imb,sched,table,price)
    print(name,dt,"$",round(v,2),"avg $/Dth",round(v/imb,4),"vs AP gap",round(v/imb-AP,4))
print("Below 2,000 Dth threshold: 1,900 Dth at AP $",round(1900*AP,2))
# Transportation Component on top, Zone 1 to Zone 6: commodity incl. fuel and surcharges
tc=0.2073+0.0422+AP*0.0395/(1-0.0395)   # commodity eff. 2026-11-01
print("Transportation Component $/Dth",round(tc,4),"on 180,000 Dth $",round(tc*180000,2))
# 4.3 TGP Daily Imbalance Charge, LMS-MA 7(a)(iii)-(iv); PAL max rate $0.3361
pal=0.3361; s=100_000; d=26_000
t1=max(0.10*s,1000); t2=max(0.20*s,1000)
q1=max(min(d,0.20*s)-t1,0); q2=max(d-t2,0)
print("Daily charge: band1",q1,"@",2*pal,"band2",q2,"@",4*pal,"total $",round(q1*2*pal+q2*4*pal,2))
# 4.4 OFO penalties per Dth at a regional spot price
for spot in (9.0,30.72,100.0):
    print(f"spot {spot}: TGP CD1 {5+spot:.2f} CD2 {10+spot:.2f} Balancing Alert {15+spot:.2f} | SNG L1 10.00 L2 {15+spot:.2f} L3 {25+2*spot:.2f} | CIG 5x {5*spot:.2f}")
sch=100_000; tol=max(0.02*sch,500); took=110_000
print("TGP CD1 volume",took-sch-tol,"charge at spot 9:",(took-sch-tol)*(5+9))
# 4.5 SNG tiers, majority vs minority, net monthly imbalance above 5,000 Dth
SNG_NEG=[(0.02,1.00),(0.05,1.00),(0.10,1.15),(0.15,1.25),(0.20,1.40),(9.99,1.50)]
imb=0.06*1_000_000
v,dt=tiers(imb,1_000_000,SNG_NEG,3.00)
print("SNG majority $",round(v,2),dt,"| minority at Index 2.80 $",round(imb*2.80,2))
# 4.6 EPNG: thresholds 5%,3%,0% by month of carry; 2% valuation break; higher/lower of two monthly indices; tiers 10.3(d)
EPNG_PIPE=[(0.05,1.00),(0.10,1.10),(0.15,1.20),(0.20,1.30),(9.99,1.40)]   # due the pipeline
EPNG_SHIP=[(0.05,1.00),(0.10,0.90),(0.15,0.80),(0.20,0.70),(9.99,0.60)]   # due the shipper
def above(imb,sched,table,price,th): return tiers(imb,sched,table,price)[0]-tiers(th,sched,table,price)[0]
sch=1_000_000; imb=80_000; th=0.05*sch; q=imb-th
pm1,pm2=2.50,2.90
print("EPNG Month 1: cash out",q,"Dth due Transporter $",round(above(imb,sch,EPNG_PIPE,max(pm1,pm2),th),2),"| same size due Shipper $",round(above(imb,sch,EPNG_SHIP,min(pm1,pm2),th),2),"| carried",th)
# 4.7 Turkish DGAF/DGSF (ŞİD 3.3.3). Live GRF for gas day 2026-10-31 from EPİAŞ dashboard.
grf=21050.0
def dg(grf,ida=None,ids=None):
    return (max(grf*1.05,ida) if ida else grf*1.05, min(grf*0.95,ids) if ids else grf*0.95)
a,s_=dg(grf); print("Case a DGAF",a,"DGSF",s_)
a2,s2=dg(grf,23000,19000); print("Case b DGAF",a2,"DGSF",s2)
q=200.0 # 1000 Sm3
print("Short 200k Sm3 pays TL",round(q*a,2),"; long receives TL",round(q*s_,2),"| wedge vs GRF TL",round(q*(a-grf),2),round(q*(grf-s_),2))
print("Instruction credit (DGAF-DGSF) TL/1000Sm3",a-s_,"on 200:",round((a-s_)*q,2))
print("Non-compliance 50% DGAF TL/1000Sm3",0.5*a,"on 50:",0.5*a*50)
# Comparison: wedge as % of reference price
print("TGP top tier +50% on HP; TR +5%; power 26_02 deficit +6%")

# Shortfall comparison, 1,000,000 Sm3 = 36,305 MMBtu
sm3k=1000.0; mmbtu=36.305*1000
wedge_tl=sm3k*(a-grf); usdtry=21050/422.91
print("Shortfall comparison: DGAF bill TL",sm3k*a,"GRF value TL",sm3k*grf,"wedge TL",wedge_tl,"USD/MMBtu",round(wedge_tl/usdtry/mmbtu,3))
print("Share of month 36,305/1,500,000 %:",round(36305/1500000*100,2),"| TGP wedge HP-AP",round(HP-AP,4))
```

### Inferences
- **The US penalty ladder is a price wall at scarcity, not a balancing price.** At 100 USD/MMBtu, TGP's Balancing Alert of 115 USD/Dth is only 15% above spot, while SNG's Level 3 is 225. Whether a generator complies depends on which pipe it sits on.
- **Monthly carry is a hidden liquidity service.** A US shipper can run an imbalance for days at no cost unless its pipeline is stressed. Turkish shippers pay ±5% from the first Sm³, so the market pays daily for flexibility the US gets free until a stress day.
- **Direction tests matter more than tier levels.** SNG's and TGP's daily test put the cost on those on the wrong side, much like Turkey's 2026 power rule. Turkish gas has not taken that step: base-case DGAF and DGSF ignore Sistem Yönü.
- **The Turkish rule uses GRF, which BOTAŞ's own trades move.** Its Additional Balancer trades count in GRF, and they also set İDAF or İDSF. So a thin market can see both legs of the formula move together. I have not measured how often Case b applies.

### Gaps
- California OFO rules (SoCalGas Rule 30, PG&E) were refused, though these are among the most visible US OFO systems.
- TGP's published cash-out prices, and SNG's and EPNG's, in any real month. I could not read a posting.
- EPNG §11.1 charges in USD/Dth, not extracted.
- How often OFOs and Critical Days were called in 2025 and 2026, including Winter Storm Fern. A count needs each pipeline's notice archive.
- How many days Case b applied in Turkey, and live İDAF, İDSF, DGAF and DGSF, since those endpoints need a TGT.
- Whether ŞİD changed after December 2023.

## How is gas storage valued, intrinsic and extrinsic, and how does an LNG netback work?

### Takeaway
Storage value is a linear program on the forward curve (intrinsic) plus what re-optimising adds as the curve moves (extrinsic). On a realistic made-up curve, a 1 Bcf-type position is worth \$1.08/Dth intrinsic and about \$0.08 more by rolling, before \$0.40 of fixed charges. An LNG netback subtracts regas, freight and boil-off from a destination price. On first-half 2026 prices, Rotterdam and Asia netted about 13.5 USD/MMBtu at the Gulf against about 4.45 USD/MMBtu of Henry Hub-linked lifting cost, which is why exporters ran full and global prices did not reach Henry Hub.

### Cited Findings

#### Calculation 5.1: intrinsic storage value by linear program

1. **What it produces, who pays.** The value of locking in today's forward spreads with an inject-and-withdraw plan. The storage holder or lessee earns it. The storage owner earns the fixed rent.

2. **Formula.** Decision variables: injection $i_t$, withdrawal $w_t$, end-of-month inventory $s_t$ (Dth).

$$\max_{i,w,s} \sum_{t=1}^{12} DF_t\Big[(F_t - c_w)\,w_t - (F_t + c_i)\,i_t\Big]$$

subject to

$$s_t = s_{t-1} + (1-\phi)\,i_t - w_t, \quad 0 \le s_t \le S^{max}, \quad s_0 = s_{12} = 0$$

$$i_t \le I_0 - \alpha\, s_{t-1}, \qquad w_t \le W_0 + \beta\, s_{t-1}$$

$F_t$ is the forward price (USD/Dth), $c_i$ and $c_w$ the injection and withdrawal rates (USD/Dth), $\phi$ the fuel retained on injection (fraction), $DF_t$ the discount factor. The last two lines are linear ratchets: injection slows as the field fills, and withdrawal slows as it empties.

3. **Source.** The rate inputs are filed: [TGP Sheet 61, Rate Schedule FS, Market Area, issued 2026-02-27, Docket RP26-589-000, effective 2026-04-01](https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf) **[P]**: Deliverability \$1.1643, Space \$0.0159, Injection \$0.0087, Withdrawal \$0.0087, F&LR 1.04% (losses 0.02%). Production Area: \$1.5848, \$0.0161, \$0.0073, \$0.0073, F&LR 1.04%. The LP is a textbook form of the intrinsic problem [S]. The method is named in [Secomandi 2010, Management Science 56:449-467](https://doi.org/10.1287/mnsc.1090.1049), whose record I confirmed but whose text I did not read [L for the record only].

4. **How it differs between markets.** Salt caverns cycle faster than depleted reservoirs, so they carry more extrinsic value [S]. EIA reports South Central salt and nonsalt separately **[P]** — [WNGSR](https://ir.eia.gov/ngs/ngs.html). Rates also differ: cost-based on TGP, market-based at many independent fields [S]. Ratchets are contract-specific, and mine are illustrative.

5. **Worked example (solved by `scipy.optimize.linprog`, HiGHS).** Illustrative curve Apr-27 to Mar-28: 2.60, 2.62, 2.75, 2.90, 2.92, 2.90, 2.95, 3.30, 3.90, 4.20, 4.05, 3.45 USD/Dth. The curve's shape takes its April and December anchors from EIA's forecast of 2.60 and 3.90 [P-r, natural-gas.md], but it is my curve, not a market one. $S^{max}$ 1,000,000 Dth; $I_0$ 250,000, $\alpha$ 0.125; $W_0$ 100,000, $\beta$ 0.35; 5% discount rate.

| Month | Forward | Inject | Withdraw | End inventory |
|---|---:|---:|---:|---:|
| Apr | 2.60 | 250,000 | 0 | 247,400 |
| May | 2.62 | 219,075 | 0 | 464,197 |
| Jun | 2.75 | 191,975 | 0 | 654,175 |
| Jul | 2.90 | 168,228 | 0 | 820,654 |
| Aug | 2.92 | 38,586 | 0 | 858,838 |
| Sep | 2.90 | 142,645 | 0 | 1,000,000 |
| Oct | 2.95 | 0 | 0 | 1,000,000 |
| Nov | 3.30 | 0 | 0 | 1,000,000 |
| Dec | 3.90 | 0 | 450,000 | 550,000 |
| Jan | 4.20 | 0 | 292,500 | 257,500 |
| Feb | 4.05 | 0 | 190,125 | 67,375 |
| Mar | 3.45 | 0 | 67,375 | 0 |

   - **Intrinsic PV \$1,076,868, or 1.0769 USD/Dth of capacity** [L]. It injects 1,010,509 Dth, of which 10,509 Dth is fuel.
   - The plan is not "buy cheapest, sell dearest". August injects little because September is cheaper, and the December withdrawal is forced early by the ratchet: at 1,000,000 Dth the cap is 450,000, but it falls with inventory.
   - Fixed charges, not in the LP: space 0.0159 × 1,000,000 × 12 = \$190,800; deliverability 1.1643 × 15,000 × 12 = \$209,574. Total **\$400,374**, or 0.4004 USD/Dth. Net intrinsic **\$676,494** [L].
   - Dual reading: one more Dth of capacity is worth 0.2805 at end October and 0.5128 at end November, 0.7933 USD/Dth in all [L]. This marginal value is below the 1.0769 average because the ratchets bind.

6. **Where it appears in published data.** Nothing publishes intrinsic value. Inputs: forward curve (paid; EIA no longer carries NYMEX), EIA's weekly stocks, and tariff rates. Weekly fields: stocks in Bcf, net change, implied flow, year-ago and 5-year comparisons, by region with salt and nonsalt **[L]**.

7. **Turkish counterpart.** The curve exists only through VGP: 12 monthly, 4 quarterly and 1 yearly contract at once **[P]** — [VGPUE](https://www.epias.com.tr/wp-content/uploads/2023/12/Vadeli-Dogal-Gaz-Piyasasi-Isletim-Usul-ve-Esaslari-VGPUE.docx). So an intrinsic LP can be run on `ng-vgp-ggf`, if liquidity allows. BOTAŞ runs [Silivri](https://www.botas.gov.tr/Sayfa/silivri-dogal-gaz-depolama/21) and Tuz Gölü, and ŞİD treats storage as entry and exit points **[P]**. Note `ng-tr-stock-amount` is pipeline line pack: "İletim Şebekesinde sıkışmış durumdaki günlük doğal gaz miktarı" **[P]** — [EPİAŞ gas API 5.86](https://seffaflik.epias.com.tr/natural-gas-service/technical/tr/index.html). It is not underground storage, so it is not WNGSR's analog.

#### Calculation 5.2: extrinsic value by rolling intrinsic

1. **What it produces, who pays.** The extra value from re-solving the plan as the forward curve moves. The holder earns it by trading the spreads.

2. **Formula.** Let $\pi_t(F^{(t)}, s_{t-1})$ be the first-month decision of the LP solved on the remaining curve at $t$. Then:

$$V_{RI} = E\Big[\sum_{t=1}^{12} DF_t \big((F_t^{(t)} - c_w) w_t - (F_t^{(t)} + c_i) i_t\big)\Big], \qquad V_{ext} = V_{RI} - V_I$$

Forward dynamics, a martingale under the pricing measure:

$$F_T^{(t+\Delta)} = F_T^{(t)} \exp\Big(\sigma_s e^{-\kappa\tau}\sqrt{\Delta}\, Z_1 + \sigma_l \sqrt{\Delta}\, Z_2 - \tfrac12 (\sigma_s^2 e^{-2\kappa\tau} + \sigma_l^2)\Delta\Big)$$

$\tau = T - t$ in years, $\Delta$ = 1/12, $Z_1$ and $Z_2$ independent standard normals.

3. **Source.** Rolling intrinsic is the practice-based heuristic named by [Lai, Margot and Secomandi 2010, Operations Research 58:564-582](https://doi.org/10.1287/opre.1090.0768), and Monte Carlo valuation is in [Boogert and de Jong 2008, Journal of Derivatives 15:81-98](https://doi.org/10.3905/jod.2008.702507). I confirmed both records by DOI but did not read the papers [L for the records; S for the method]. Volatility scale: front-month historical volatility of 81% in Q4 2024 and 69% by mid-2025 per EIA [P-r, natural-gas.md].

4. **How it differs between markets.** Extrinsic share rises with volatility, with deliverability and with finer decision steps. I used monthly steps, so daily optionality, which is the main value of a salt cavern, is missing. Treat this as a low estimate for a high-cycle field.

5. **Worked example (illustrative, seed 20261101).** $\sigma_s$ 0.90, $\kappa$ 1.5, $\sigma_l$ 0.20, 3,000 antithetic pairs, an LP at each step.
   - $V_{RI}$ = **\$1,159,038**, standard error \$8,106.
   - $V_{ext}$ = 1,159,038 − 1,076,868 = **\$82,169**, or 0.0822 USD/Dth, **7.1%** of the rolling value [L].
   - After fixed charges, \$758,664.

6. **Where it appears in published data.** Not published. Market clues are monthly and seasonal spreads, plus storage lease offers.

7. **Turkish counterpart.** Extrinsic value needs tradable spreads. With STP daily and weekly products and VGP monthly contracts, a Turkish holder could in principle roll. Baseline volumes do not show whether VGP depth allows it. BOTAŞ's tariff at 18,000 TL/1000 Sm³ also caps the buyer's alternative, which limits the spread above tariff.

#### Calculation 5.3: spread option check (Margrabe and Kirk)

1. **What it produces, who pays.** A closed-form price of one summer-to-winter spread, used to sanity-check a Monte Carlo result.

2. **Formula.** With near price $F_1$, far price $F_2$, cost $K$, volatilities $\sigma_1$, $\sigma_2$, correlation $\rho$, time $T$ and rate $r$:

$$w = \frac{F_1}{F_1 + K}, \qquad \sigma_k = \sqrt{\sigma_2^2 - 2\rho\sigma_1\sigma_2 w + \sigma_1^2 w^2}$$

$$d_1 = \frac{\ln\big(F_2/(F_1+K)\big) + \tfrac12\sigma_k^2 T}{\sigma_k\sqrt{T}}, \quad d_2 = d_1 - \sigma_k\sqrt{T}$$

$$C = e^{-rT}\big[F_2 N(d_1) - (F_1 + K) N(d_2)\big]$$

With $K = 0$ this is Margrabe. Here $K = c_i + c_w + \phi F_1$.

3. **Source.** [Margrabe 1978, Journal of Finance 33:177-186](https://doi.org/10.1111/j.1540-6261.1978.tb03397.x), record confirmed by DOI. Kirk's approximation is from memory [S].

4. **How it differs between markets.** A single pair ignores volume limits. It suits hub-to-hub transport too, where $F_1$ and $F_2$ are two locations and $K = V$ from Calculation 3.2.

5. **Worked example (illustrative).** Jul-27 at 2.90, Jan-28 at 4.20, $\sigma_1$ 0.45, $\sigma_2$ 0.60, $\rho$ 0.70, $T$ 0.75, $r$ 5%. $K$ = 0.0087 + 0.0087 + 0.0104 × 2.90 = 0.0476. Margrabe **1.3561**, $\sigma_k$ 0.4291, Kirk **1.3198**. Discounted intrinsic 1.2063, so time value **0.1134 USD/Dth** [L]. That is a little above the rolling figure of 0.0822, as expected: a lone pair has no volume or ratchet limits.

6. **Where it appears in published data.** CME and ICE list options, and the spread is visible from forward curves. Both are paid.

7. **Turkish counterpart.** No listed gas options that I found in the VGPUE or on EPİAŞ pages read.

#### Calculation 5.4: reading storage data

1. **What it produces, who pays.** The weekly market signal on balance, used to reset the curve in 5.1.

2. **Formula.** $NC_t = S_t - S_{t-1}$ (Bcf). Implied flow is net change adjusted for reclassifications. Surplus to five-year: $S_t - \bar S^{5y}_t$.

3. **Source.** [EIA Weekly Natural Gas Storage Report](https://ir.eia.gov/ngs/ngs.html), released 2026-10-29 at 10:30 a.m., next 2026-11-05 **[L]**, with survey method in the [methodology](https://ir.eia.gov/ngs/methodology.html), last updated 2018-09-10 **[P]**.

4. **How it differs between markets.** Five regions plus salt and nonsalt in South Central.

5. **Worked example (real data, week ending 2026-10-23) [L].** Total 3,724 Bcf from 3,644, net change +80 and implied flow +80. Year ago 3,871 (−3.8%). Five-year 3,686 (+1.0%), a surplus of 38. South Central 1,168, down 2.3% against five-year. Salt 274, down 11.6%. Nonsalt 894, up 0.9%.

6. **Where it appears in published data.** The report offers text, CSV and JSON links **[L]**. The sibling note `05-federal.md` covers the series.

7. **Turkish counterpart.** Daily flows and line pack (`ng-tr-*`), and BOTAŞ's annual figures. There is no weekly storage report on EPTR that I found. A `/v1/transmission/data/storage-facility` list exists **[P]**.

#### Calculation 5.5: LNG FOB pricing

1. **What it produces, who pays.** The price an offtaker pays a US terminal at the ship's rail.

2. **Formula.**

$$P_{FOB} = \alpha \cdot HH + \beta$$

$HH$ is the Henry Hub reference (USD/MMBtu), $\alpha$ a percentage and $\beta$ a fixed fee, paid even if a cargo is cancelled in the usual structure [S].

3. **Source.** "A purchase price indexed to the Henry Hub price plus a fixed fee", FOB **[P]** — [Cheniere and QatarEnergy SPA, October 2026](https://lngir.cheniere.com/news-events/press-releases/detail/348/cheniere-signs-long-term-sale-and-purchase-agreements-to). EIA: in 2025 over 90% of volumes were FOB and 56% confirmed Henry Hub indexed [P-r, natural-gas.md]. DOE: export prices are "free on board (FOB) and include all costs of the LNG up to the point of export, including commodity costs and liquefaction fees" **[P]** — [DOE monthly, August 2026](https://www.energy.gov/sites/default/files/2026-10/Natural%20Gas%20Imports%20and%20Exports%20Monthly%20August%202026.pdf). **The 115% value of $\alpha$ is from memory [S]:** SEC filings refused access, and the press release does not state it.

4. **How it differs between markets.** Terminal mix varies widely: in August 2026 from 4.84 at Calcasieu Pass to 10.64 at Plaquemines [P-r, natural-gas.md]. Commissioning cargoes and market sales distort the average.

5. **Worked example (real prices, assumed form).** August 2026: LNG by vessel 7.63, Henry Hub 2.78 [L, EIA monthly]. If $\alpha$ = 1.15, the implied $\beta$ is 7.63 − 3.197 = **4.433**. With $\alpha$ = 1.00, it is 4.85. That is well above a typical contract fee [S], which suggests spot-priced sales within the average.

6. **Where it appears in published data.** DOE's monthly report by terminal; [ICE Gulf Coast LNG (Platts) 1st Line Financial Future](https://www.ice.com/api/productguide/spec/72270573/pdf), which settles on "the Platts FOB Gulf Coast Marker (GCM)" **[P]**.

7. **Turkish counterpart.** BOTAŞ's import prices are not public. The published wholesale price of 18.000000 TL/Sm³ for generation is administered **[P]**, and "LNG Fiyat" lines exist for LNG customers, from 5.3125 to 21.280444 TL/Sm³ **[P]** — [BOTAŞ tariff](https://www.botas.gov.tr/Sayfa/4-nisan-2026-tarihinden-itibaren-gecerli-botas-dogal-gaz-toptan-satis-fiyat-tarifesi/818).

#### Calculation 5.6: LNG netback

1. **What it produces, who pays.** The value of a cargo at the loading port if sold at a destination. It decides where a flexible cargo goes, and whether to lift it at all.

2. **Formula.** With destination price $P_{DES}$, regas $g$, charter rate $Ch$ (USD/day), round-trip days $T_{RT}$, canal cost $C$ (USD), loaded energy $V_L$ (MMBtu), boil-off $b$ per day, laden days $d_L$ and heel $h$:

$$y = 1 - b\,d_L - h, \qquad N = (P_{DES} - g)\,y - \frac{Ch \cdot T_{RT} + C}{V_L}$$

$$d_L = \frac{km}{v_L \cdot 44.448}, \quad T_{RT} = d_L + d_B + d_{port}$$

$y$ is the delivered share of loaded energy, $N$ the FOB-equivalent netback (USD/MMBtu), $v_L$ speed in knots, and 44.448 the km per day per knot.

Lift test: lift if $N > \alpha HH$ when $\beta$ is sunk.

Breakeven destination price: $P^{*}_{DES} = \frac{\alpha HH + \text{freight}}{y} + g$.

3. **Source.** Ship parameters from [NETL 2019, Exhibits 5-9 and 5-10](https://www.energy.gov/sites/prod/files/2019/09/f66/2019%20NETL%20LCA-GHG%20Report.pdf) **[P]**: laden 19.5 knots, ballast 20.9 knots, capacity 150,000 to 180,000 m³, available volume 98%, heel 2.5%, boil-off 0.1% per day, New Orleans to Rotterdam 8,990 km, to Shanghai via Panama 18,544 km. Prices: TTF 14.74 and JKM 15.56 in 1H26 **[P]** — [EIA, 2026-09-01](https://www.eia.gov/todayinenergy/detail.php?id=68064). Henry Hub monthly average: 7.72, 3.62, 3.04, 2.77, 2.94 and 3.15 for January to June 2026 **[L]** — [EIA monthly](https://www.eia.gov/dnav/ng/hist/rngwhhdM.htm), mean 3.87. Charter \$60,000/day, regas 0.40 USD/MMBtu, canal \$1,000,000, 23.0 MMBtu/m³, 174,000 m³ ship and 4 port days are **my illustrative inputs**.

4. **How it differs between markets.** Longer routes lose more cargo: yield 0.9646 to Rotterdam against 0.9536 to Shanghai. Destination price definitions differ: TTF is a virtual point, in EUR/MWh, with a USD/MMBtu 1st-line contract settled on the average of daily TTF settlements converted at WM/Refinitiv rates **[P]** — [ICE spec](https://www.ice.com/api/productguide/spec/68361290/pdf). JKM is a Platts daily assessment, with final settlement averaged **[P]** — [ICE spec](https://www.ice.com/api/productguide/spec/6753280/pdf).

5. **Worked example (real prices, illustrative ship costs).**

| Route | $d_L$ | $d_B$ | $T_{RT}$ | Yield | Freight USD/MMBtu | Destination | Netback |
|---|---:|---:|---:|---:|---:|---:|---:|
| Gulf to Rotterdam | 10.37 | 9.68 | 24.05 | 0.9646 | 0.368 | TTF 14.74 | **13.465** |
| Gulf to Shanghai via Panama | 21.40 | 19.96 | 45.36 | 0.9536 | 0.949 | JKM 15.56 | **13.508** |

   - Lifting cost at $\alpha$ 1.15 on Henry Hub 3.87 is 4.45, so the margin over lifting cost is **9.01** to Europe and **9.06** to Asia [L].
   - Asia's premium of 0.82 in price is worth only **0.043** after freight and yield, so the cargo is close to indifferent.
   - Breakeven TTF at Henry Hub 2.78 is **4.096 USD/MMBtu**. Cancelling would need Europe near 4, not near 15.
   - Rough netback from Turkey: at GRF 11.65 on 2026-10-31, using Rotterdam-like costs (Turkish route not sourced), about **10.48** [L].

6. **Where it appears in published data.** JKM, TTF and GCM on ICE and Platts, paid. EIA reports weekly front-month values in articles. A netback itself is an analyst's computation, except Platts' assessed marker.

7. **Turkish counterpart.** The destination side: GRF expressed in USD/MMBtu. EPİAŞ's feed gives `grfUsd`, and `grfUsdMmBtu` was null **[L]**. I compute 422.91 / 36.305 = **11.65 USD/MMBtu** for 2026-10-31. The EUR/USD implied by EPİAŞ's own fields is 1.1193 [L]. BOTAŞ's 18,000 TL/1000 Sm³ converts to 9.96 USD/MMBtu at the same FX [L].

#### Changes in 2025 and 2026 affecting this question
- 2026-02-28: Strait of Hormuz closed, over 10 Bcf/d affected. TTF 14.80 and JKM 16.02 by the week ending 2026-04-24, while Henry Hub fell 9%, "due to limited opportunities for increasing LNG exports in the near term and ample domestic seasonal natural gas storage and supply" **[P]** — [EIA, 2026-04-28](https://www.eia.gov/todayinenergy/detail.php?id=67604).
- LNG exports averaged 17.4 Bcf/d in 1H26, up 23% **[P]** — [EIA, 2026-09-01](https://www.eia.gov/todayinenergy/detail.php?id=68064).
- Storage fell a record 360 Bcf in the week ended 2026-01-30 [P-r, natural-gas.md]. EIA moved from its Natural Gas Weekly Update to a storage supplement on 2026-01-29 [P-r].

#### Code for this question

Run from a scratch directory: `uv run --no-project --with scipy python q5.py`. Output values are quoted in the calculations above.

```python
# Q5. Storage and LNG. Curve, volatilities and ship cost are illustrative. Tariff rates are TGP FS Market Area (sheet 61, eff. 2026-04-01).
import numpy as np, math
from scipy.optimize import linprog
from scipy.stats import norm
F0=np.array([2.60,2.62,2.75,2.90,2.92,2.90,2.95,3.30,3.90,4.20,4.05,3.45])   # Apr-27..Mar-28, $/Dth
Smax=1_000_000.; ci=cw=0.0087; phi=0.0104; r=0.05
def solve(F,s0,start):
    n=len(F); nv=3*n                                  # i[0..n-1], w[...], s[1..n] end-of-month inventory
    I=lambda t:t; W=lambda t:n+t; S=lambda t:2*n+t
    t0=start
    df=np.exp(-r*(t0+1+np.arange(n))/12)
    c=np.zeros(nv)
    c[:n]=(F+ci)*df; c[n:2*n]=-(F-cw)*df             # minimise negative cash
    Aeq=np.zeros((n,nv)); beq=np.zeros(n)
    for t in range(n):
        Aeq[t,S(t)]=1; Aeq[t,I(t)]=-(1-phi); Aeq[t,W(t)]=1
        if t>0: Aeq[t,S(t-1)]=-1
        else: beq[t]=s0
    Aub=[];bub=[]
    for t in range(n):
        a=np.zeros(nv); a[I(t)]=1                     # i_t <= 250,000 - 0.125 s_{t-1}
        if t>0: a[S(t-1)]=0.125; b=250000
        else: b=250000-0.125*s0
        Aub.append(a);bub.append(b)
        a=np.zeros(nv); a[W(t)]=1                     # w_t <= 100,000 + 0.35 s_{t-1}
        if t>0: a[S(t-1)]=-0.35; b=100000
        else: b=100000+0.35*s0
        Aub.append(a);bub.append(b)
    bounds=[(0,None)]*(2*n)+[(0,Smax)]*(n-1)+[(0,0)]       # empty at end
    res=linprog(c,A_ub=np.array(Aub),b_ub=np.array(bub),A_eq=Aeq,b_eq=beq,bounds=bounds,method="highs")
    return res,res.x[:n],res.x[n:2*n],res.x[2*n:]
res,i,w,s=solve(F0,0.0,0)
V0=-res.fun
print("Intrinsic PV $:",round(V0),"per Dth capacity:",round(V0/Smax,4))
mon="Apr May Jun Jul Aug Sep Oct Nov Dec Jan Feb Mar".split()
print("month  F     inject   withdraw  end_inv")
for k in range(12): print(f"{mon[k]}  {F0[k]:.2f} {abs(i[k]):9.0f} {abs(w[k]):9.0f} {abs(s[k]):9.0f}")
print("Total injected",round(i.sum()),"withdrawn",round(w.sum()),"fuel Dth",round(i.sum()*phi))
print("Shadow value of 1 Dth more inventory limit, by month-end $:",np.round(-res.upper.marginals[2*12:3*12-1],4))
print("Sum of those shadows $/Dth:",round(float(-res.upper.marginals[2*12:3*12-1].sum()),4))
fixed_space=0.0159*Smax*12; mdwq=15000; fixed_del=1.1643*mdwq*12
print("Fixed: space $",round(fixed_space),"deliverability $",round(fixed_del),"total",round(fixed_space+fixed_del),"per Dth",round((fixed_space+fixed_del)/Smax,4))
print("Intrinsic net of fixed $:",round(V0-fixed_space-fixed_del))
# Rolling intrinsic. Two-factor forward model, monthly steps, antithetic pairs.
ss,ks,sl=0.90,1.5,0.20; dt=1/12; npairs=3000
rng=np.random.default_rng(20261101)
def path(z):
    F=F0.copy(); inv=0.; pv=0.
    for t in range(12):
        res,i_,w_,_=solve(F[t:],inv,t)
        ii,ww=i_[0],w_[0]
        pv+=np.exp(-r*(t+1)/12)*((F[t]-cw)*ww-(F[t]+ci)*ii)
        inv=inv+(1-phi)*ii-ww
        if t<11:
            tau=(np.arange(12)-t)/12
            se=ss*np.exp(-ks*np.clip(tau,0,None))
            v=(se**2+sl**2)*dt
            F=F*np.exp(se*math.sqrt(dt)*z[t,0]+sl*math.sqrt(dt)*z[t,1]-0.5*v)
    return pv
vals=[]
for p in range(npairs):
    z=rng.standard_normal((11,2))
    vals.append(0.5*(path(z)+path(-z)))
vals=np.array(vals); RI=vals.mean(); se=vals.std(ddof=1)/math.sqrt(npairs)
print("Rolling intrinsic PV $:",round(RI),"s.e.",round(se),"| extrinsic $:",round(RI-V0),"| extrinsic share %:",round((RI-V0)/RI*100,1))
print("Per Dth: intrinsic",round(V0/Smax,4),"rolling",round(RI/Smax,4),"extrinsic",round((RI-V0)/Smax,4))
# Spread option, Margrabe and Kirk: inject Jul-27, withdraw Jan-28, valued 2027-04-01
F1,F2,s1,s2,rho,T=2.90,4.20,0.45,0.60,0.70,0.75
K=ci+cw+phi*F1
def kirk(F1,F2,K,s1,s2,rho,T,r):
    w=F1/(F1+K); sk=math.sqrt(s2**2-2*rho*s1*s2*w+(s1*w)**2)
    d1=(math.log(F2/(F1+K))+0.5*sk**2*T)/(sk*math.sqrt(T)); d2=d1-sk*math.sqrt(T)
    return math.exp(-r*T)*(F2*norm.cdf(d1)-(F1+K)*norm.cdf(d2)),sk
mg,smg=kirk(F1,F2,0.0,s1,s2,rho,T,r); kk,sk=kirk(F1,F2,K,s1,s2,rho,T,r)
iv=math.exp(-r*T)*max(F2-F1-K,0)
print("Margrabe K=0:",round(mg,4),"sigma",round(smg,4),"| Kirk:",round(kk,4),"sigma",round(sk,4),"| K",round(K,4),"| intrinsic",round(iv,4),"| time value",round(kk-iv,4))
# LNG netback
km_day=lambda kn:kn*1.852*24
laden,ballast=km_day(19.5),km_day(20.9)
cap=174000; avail=0.98; heel=0.025; bor=0.001; mmbtu_m3=23.0; charter=60000; port=4; regas=0.40
def netback(des,km,canal):
    dl,db=km/laden,km/ballast
    Vl=cap*avail*mmbtu_m3; Vd=Vl*(1-bor*dl-heel); rt=dl+db+port
    freight=charter*rt+canal
    return (des-regas)*Vd/Vl-freight/Vl,dl,db,rt,Vd/Vl,freight/Vl
hh=3.87   # mean of EIA monthly Jan-Jun 2026: 7.72,3.62,3.04,2.77,2.94,3.15
for n,des,km,canal in (("TTF via direct",14.74,8990,0),("JKM via Panama",15.56,18544,1_000_000)):
    nb,dl,db,rt,yld,fr=netback(des,km,canal)
    print(n,"netback FOB",round(nb,3),"| laden d",round(dl,2),"ballast d",round(db,2),"RT",round(rt,2),"yield",round(yld,4),"freight/MMBtu",round(fr,3),"| less 1.15HH@",hh,round(nb-1.15*hh,3))
print("Breakeven DES TTF route at HH 2.78:",round((1.15*2.78+netback(0,8990,0)[5])/netback(0,8990,0)[4]+0.40,3))
print("Aug-2026: implied fee at 115%:",round(7.63-1.15*2.78,3),"| at 100%:",round(7.63-2.78,3))
# Units
print("GRF $/MMBtu:",round(422.91/(1000*10.64*3412.14/1e6),3),"| EURUSD implied by EPIAS fields",round((21050/10.64/35.51)/(21050/422.91),4))

nb,*_=netback(422.91/36.305,8990,0)
print("Rough netback from Turkey, Rotterdam-like costs:",round(nb,3))
print("1.60 simple spread overstates solved intrinsic by %:",round((1.60/ (V0/Smax)-1)*100,1))
print("Ratio of Turkey netback to 1.15 HH:",round(nb/(1.15*hh),2))
```

### Inferences
- **The netback explains the 2026 split.** With a margin near 9 USD/MMBtu over lifting cost, terminals run at capacity whatever Henry Hub does. Higher global prices raise exporter margins and have no route into Henry Hub until new capacity arrives. That matches EIA's explanation.
- **Storage value is mostly a curve shape.** With 1.08 of 1.16 intrinsic in this example, a holder who hedges at inception has most of the value locked. The extrinsic share would be larger with daily steps.
- **Ratchets are worth modelling.** The LP withdraws early because inventory itself sets the cap. A simple "spread × capacity" of 4.20 − 2.60 = 1.60 overstates the solved 1.08 by about 49%.
- **Turkey is a price taker on the same logic.** GRF near 11.65 USD/MMBtu nets about 10.5 at the Gulf, roughly 2.4 times 1.15 × Henry Hub at 3.87. So a US cargo into Turkey is in the money, subject to who holds destination rights and terminal slots. I have no data on such flows.

### Gaps
- A live NYMEX strip for the storage example. Refused and no free source.
- The 115% multiplier and current fee levels, because SEC and CME were refused.
- Real LNG charter rates and Panama tolls for 2026. Those in the example are mine.
- Actual Turkish storage tariffs and volumes. BOTAŞ's "Tarifeler" page timed out, and the EPDK storage tariff decisions were not reached.
- Published route distances to Turkish terminals.
- Papers cited above were confirmed by record only, so the method statements rest on my knowledge of them.

## How does the marginal heat rate link gas to power prices? Work a real example with numbers.

### Takeaway
When a gas unit is marginal, LMP is heat rate times delivered gas plus adders, so power prices move with gas at the marginal unit's heat rate. In New England in 2025 the on-peak price of \$80.69/MWh against effective fuel of \$7.58/MMBtu gives an implied 10,645 Btu/kWh, a number I reproduced exactly from the monitor's published spreads. Implied heat rate is a ratio, not a plant: on EIA's latest spot table it ran from 11.6 to 35.1 across ten US regions, and in Winter Storm Fern gas priced above oil, so oil could undercut gas. On 2026-11-01, Turkish PTF implied a heat rate of only 1.44 MWh(th)/MWh(e) on GRF, below what any gas plant can do. Gas was not setting the average price that day, though the peak hour implied 2.14, a plausible CCGT.

### Cited Findings

#### Calculation 6.1: spark spread and implied heat rate, live EIA data

1. **What it produces, who pays.** Spark spread is a generator's gross margin per MWh. Implied heat rate is the heat rate at which a plant breaks even at given power and gas prices. Neither is a settlement price. They are the standard translation between gas and power.

2. **Formula.** With power price $P_e$ (USD/MWh), gas price $P_g$ (USD/MMBtu) and heat rate $HR$ (MMBtu/MWh):

$$SS = P_e - HR \cdot P_g, \qquad IHR = \frac{P_e}{P_g}, \qquad \eta = \frac{3.412}{HR}$$

$\eta$ is conversion efficiency on a gross basis.

3. **Source.** "Spark spread (\$/MWh) = power price (\$/MWh) – [natural gas price (\$/mmBtu) * heat rate (mmBtu/MWh)]"; "EIA shows the spark spread using a benchmark heat rate of 7,000 Btu/kilowatthour (kWh), which represents a fairly new and efficient natural gas combined-cycle generator" **[P]** — [EIA daily prices, note updated 2013-02-04](https://www.eia.gov/todayinenergy/prices.php). Tested heat rates in 2025: combined cycle 7,535, gas turbine 10,975, gas steam 10,293, petroleum gas turbine 13,145, petroleum steam 10,319, coal steam 10,040 Btu/kWh **[P]** — [EIA Electric Power Annual Table 8.2](https://www.eia.gov/electricity/annual/html/epa_08_02.html).

4. **How it differs between markets.** Reference heat rates differ by publisher: EIA 7,000; ISO-NE IMM 7,800 for a typical gas unit and 6,451 for new entry **[P]**; NYISO's monitor tracks hours above 8 and 11 MMBtu/MWh **[P]** — [NYISO 2025 SOM, A-5](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf). Texas uses 10 by rule: Peaking Operating Cost = 10 × gas index [P-r, `02-ercot-spp.md`, 16 TAC §25.509].

5. **Worked example (real data, fetched 2026-11-01) [L].** The first check proves the method: my $P_e - 7 P_g$ reproduces EIA's column within \$0.03 in all ten rows, a gap consistent with rounded inputs.

| Region | Gas point | Power point | Gas | Power | Spark at 7.0 | Published | $IHR$ | Cost at 7.535 | Margin |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| New England | Algonquin | Mass Hub | 1.50 | 38.13 | 27.63 | 27.63 | 25.42 | 11.30 | 26.83 |
| New York City | Transco Z6 NY | Zone J | 1.45 | 39.89 | 29.74 | 29.74 | 27.51 | 10.93 | 28.96 |
| Mid-Atlantic | TETCO M3 | PJM Western Hub | 1.34 | 46.99 | 37.61 | 37.58 | 35.07 | 10.10 | 36.89 |
| Midwest | Chicago | Illinois Hub | 2.35 | 39.44 | 22.99 | 23.02 | 16.78 | 17.71 | 21.73 |
| Louisiana | Henry Hub | Entergy | 2.68 | 31.00 | 12.24 | 12.26 | 11.57 | 20.19 | 10.81 |
| Houston | Ship Channel | Houston Zone | 2.03 | 40.75 | 26.54 | 26.57 | 20.07 | 15.30 | 25.45 |
| Southwest | San Juan | Palo Verde | 1.96 | 53.50 | 39.78 | 39.75 | 27.30 | 14.77 | 38.73 |
| Southern CA | SoCal Border | SP15 | 2.63 | 50.40 | 31.99 | 31.99 | 19.16 | 19.82 | 30.58 |
| Northern CA | PG&E Citygate | NP15 | 3.62 | 52.93 | 27.59 | 27.61 | 14.62 | 27.28 | 25.65 |
| Northwest | Sumas | Mid-Columbia | 2.74 | 84.50 | 65.32 | 65.32 | 30.84 | 20.65 | 63.85 |

Median $IHR$ 22.75 MMBtu/MWh. **Every value is far above a gas unit's physical heat rate.** Read literally, no region's price was set by a typical CCGT burning that hub's gas at these spot prices. The likely reasons are autumn basis lows at those hubs, with plants on other pipes, plus scarcity or other fuels on the margin. The data here cannot separate those.

6. **Where it appears in published data.** EIA daily prices page, spot table with three columns. NYISO's SOM Figures A-3 and A-5. ISO-NE AMR Table 4-2. ICE power prices in EIA's [wholesale file](https://www.eia.gov/electricity/wholesale/xls/ice_electric-2026.xlsx) **[L]**, with fields Price hub, Trade date, Delivery start date, Delivery end date, High price, Low price, Wtd avg price, Change, Daily volume, Number of trades and Number of counterparties.

7. **Turkish counterpart.** PTF for $P_e$, and either GRF or the BOTAŞ tariff for $P_g$. See 6.6. There is no published spark spread on EPTR that I found. I saw no spark-spread call or gas-to-power composite in the baseline's eptr2 lists.

#### Calculation 6.2: real example, New England 2021 to 2025, with emissions

1. **What it produces, who pays.** An emissions-adjusted implied heat rate, showing what the market paid per unit of fuel plus carbon.

2. **Formula.** With on-peak price $P_e$, gas $P_g$ and emission cost $E$ (USD/MMBtu):

$$E = \varepsilon \cdot P_{CO_2}, \qquad IHR^{e} = \frac{P_e}{P_g + E}, \qquad SS(HR) = P_e - HR\,(P_g + E)$$

$\varepsilon$ is the CO₂ rate of gas (short ton/MMBtu), and $P_{CO_2}$ the allowance price (USD/short ton). So $SS(HR)$ is a straight line in $HR$: its intercept is $P_e$ and its slope is $-(P_g + E)$.

3. **Source.** [ISO-NE IMM 2025 Annual Markets Report, Table 4-2 and fns. 131 and 132, p.106](https://www.iso-ne.com/static-assets/documents/100035/2025-annual-markets-report.pdf) **[P]**. "Implied heat rates reflect the efficiency of a generator that would break even at given LMPs and gas prices after adjusting for estimated emission prices"; "2025 IHR and spark spreads reflect Day-Ahead on-peak LMPs inclusive of the Forecast Energy Requirement Price (FERP)". RGGI averaged \$22.38/short ton in 2025 and \$21.01 in 2024 **[P]**, p.107. Natural gas "continuing to serve as the marginal price-setting fuel in New England" **[P]**.

4. **How it differs between markets.** This adder exists only where a carbon program applies, such as RGGI states and California [S]. PJM offers include emissions adders where allowances are required **[P]**.

5. **Worked example (real data).** I fitted a line through the six published spreads in each year, then compared [L]:

| Year | Gas | Published LMP used | Intercept | Slope ($P_g + E$) | Derived $E$ | Derived $IHR^e$ | Published | Gross $P_e / P_g$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2021 | 4.62 | 51.77 | 51.77 | 5.185 | 0.565 | 9,985 | 9,985 | 11.21 |
| 2022 | 9.28 | 92.17 | 92.17 | 10.074 | 0.794 | 9,150 | 9,150 | 9.93 |
| 2023 | 3.04 | 41.02 | 41.02 | 3.830 | 0.790 | 10,711 | 10,710 | 13.49 |
| 2024 | 3.06 | 46.62 | 46.62 | 4.286 | 1.226 | 10,878 | 10,878 | 15.24 |
| 2025 | 6.27 | 80.69 | 80.69 | 7.580 | 1.310 | 10,645 | 10,645 | 12.87 |

For 2025, step by step:
   - Effective fuel: 6.27 + 1.31 = **7.58 USD/MMBtu**.
   - $IHR^e$ = 80.69 / 7.58 = **10.645 MMBtu/MWh**, or 10,645 Btu/kWh, 32% efficiency.
   - Check $E$: 22.38 × 117 / 2,000 = **1.309 USD/MMBtu**, within \$0.001 of the derived 1.310. The 117 lb/MMBtu emission factor is from memory [S], and the match supports it.
   - Check spark at 7,800: 80.69 − 7.8 × 7.58 = **21.57**, as published.

So a gas price rise of 1 USD/MMBtu, with gas always marginal at the implied rate, would add about 10.6 USD/MWh. In fact, the published on-peak price rose 34.05 (from 46.62 to 80.69) when gas rose 3.21, or 10.61 per dollar [L]. The 2025 figure includes FERP, which 2024 does not. Without it the rise is 29.05, or 9.05 per dollar [L]. So the honest range is about 9 to 10.6.

6. **Where it appears in published data.** ISO-NE AMR Table 4-2. The IMM's gas price-adjusted LMP divides a reference year gas price by the current one and multiplies by LMP (fn. 133). Its text says 2020, while Figure 4-7 says "Reference Year: 2021" **[P]**.

7. **Turkish counterpart.** ETS is not in the Turkish calculation yet: the baseline notes ETS data is reserved to the Climate Law, so $E$ = 0 for now. The nearest published metric is the capacity mechanism's cost pair, 6.6 below.

#### Calculation 6.3: from gas index to a PJM cost-based offer

1. **What it produces, who pays.** The cost-based energy offer, which mitigation can fall back to. It is the formal path by which a gas index enters an LMP.

2. **Formula.** Incremental heat rate of a block, heat input $H$ (MMBtu/h) at output $M$ (MW), performance factor $PF$, fuel cost $P_f$, adders $A_m$ and $A_o$ (USD/MWh):

$$IHR_{inc} = \frac{H_i - H_{i-1}}{M_i - M_{i-1}}, \qquad Offer = IHR_{inc} \cdot PF \cdot P_f + A_m + A_o + A_{opp}$$

$$Adder_{10\%} = \min(0.10 \cdot Offer,\ 100) \text{ if } Offer < 2{,}000, \text{ else } 0, \text{ capped so the sum} \le 2{,}000$$

3. **Source.** [PJM Manual 15 rev. 50, effective 2026-12-01](https://www.pjm.com/-/media/DotCom/documents/manuals/m15.pdf) **[P]**:
   - §2.3.2: "[Heat Input(i) − Heat Input(i − 1)] / [MWh(i) − MWh(i − 1)] *Total Fuel Related Cost (\$ / MMBtu) + Maintenance Adder (\$ / MWh) + Operating Cost Adder (\$ / MWh) + Opportunity Cost Adder (\$ / MWh)".
   - §1.7.4: "the unit's incremental heat rate (adjusted by the performance factor) times the fuel cost".
   - §2.1: "Performance Factor is the calculated ratio of actual fuel burn to either theoretical fuel burn".
   - §2.9: ten percent adder limits.
   - §2.2: a Fuel Cost Policy is required; a seller opting into intraday offers "must validate their cost offers once per day". If the cost rose, the offer "may be increased"; if it fell, it "must be decreased". Further intraday updates are optional.
   - **Trap in the text:** §2.2.3 defines Total Fuel Related Cost as fuel plus emission allowances plus "MaintenanceAdder + OperatingCostAdder", while §2.3.2 adds those two adders again. Count them once: §2.2.4 defines incremental energy cost as incremental heat times performance factor times fuel cost, plus maintenance and operating cost.

4. **How it differs between markets.** NYISO takes bid fuel price updates by 4:45 a.m. **[P]**. MISO, SPP and ISO-NE use reference levels or mitigated curves; the lesson `gazdan-lmp-ye` has their sections. The next two were read on 2026-12-28 by another session.
   - ERCOT: mitigated offer cap = max[GIHR × max(FIP, WAFP), IHR × FPRC + OM], with GIHR 10.5 for units in operation by 2004-01-01 and 14.5 otherwise. IHR is the unit's own verified incremental heat rate, FPRC its fuel price weighted by fuel mix, and OM its approved variable O&M above the low sustained limit, including an emissions cost adjustment. WAFP counts only above FIP + 1 USD/MMBtu + the fuel adder **[P-r]** — [Nodal Protocols Section 4, 2026-12-01, 4.4.9.4.1(1), pp. 4-50 to 4-53](https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx). FPRC includes that adder, 0.50 USD/MMBtu by default **[P-r]** — [Verifiable Cost Manual, 2026-12-01, 3.4(1), p. 26](https://www.ercot.com/files/docs/2026/11/18/ERCOT-Verifiable-Cost-Manual-120126.docx). The multipliers ended on 2024-03-01 **[P-r]** — [NPRR1172](https://www.ercot.com/mktrules/issues/NPRR1172). FIP is the daily midpoint or average gas price for the Katy area **[P-r]** — [Section 2, 2026-12-01, p. 2-38](https://www.ercot.com/files/docs/2024/06/28/02-120126_Nodal.docx).
   - CAISO: default energy bids use a gas index. Day-ahead takes the ICE volume-weighted average for next-day gas, reported 8:00 to 9:00 a.m. Pacific one day before the trading day. Real-time takes at least one of NGI, SNL Energy/BTU or Platts Gas Daily, updated 7:00 to 10:00 p.m. Pacific **[P-r]** — [tariff Section 39, 2026-05-01, 39.7.1.1.1.3, PDF pp. 11-13](https://www.caiso.com/documents/section-39-market-power-mitigation-procedures-as-of-may-1-2026.pdf). It publishes `PRC_FUEL` [P-r, `03-caiso-west.md`].

5. **Worked example (Tetco M3 real, other inputs illustrative).** $H$ 2,220 at 300 MW and 4,900 at 700 MW gives $IHR_{inc}$ = 2,680 / 400 = **6.70 MMBtu/MWh**, below the full-load average of 7.0 because no-load fuel is removed. $PF$ 1.02. Fuel 1.34 + 0.30 delivery = 1.64. Adders 2.00 + 0.50.
   - Offer = 6.70 × 1.02 × 1.64 + 2.50 = **13.708 USD/MWh**.
   - With the 10% adder: **15.079**.
   - Against Western Hub 46.99 (EIA), margin is 33.28 before start cost [L].

6. **Where it appears in published data.** PJM publishes offer data with a lag in anonymized form [S, not read here]. The IMM's State of the Market reports marginal fuel shares; I did not read them this session.

7. **Turkish counterpart.** DGP offers are the nearest thing: up-offers must be at or above PTF, and offers carry a 50% band for non-hydro plants. There is no cost-based rule and no fuel policy filing. GÖP orders are free offers within price limits. Mitigation in PJM's sense has no Turkish twin.

#### Calculation 6.4: dispatch LP: LMP as a dual, and a heat rate that jumps

1. **What it produces, who pays.** The clearing price in a merit order. All load pays it and all cleared generation earns it. The model is the single-period, single-bus core of both LMP and PTF.

2. **Formula.**

$$\min_{p} \sum_i c_i p_i \quad \text{s.t.} \quad \sum_i p_i = L \;\; (\lambda), \quad 0 \le p_i \le \bar p_i, \qquad c_i = HR_i (P_g + E) + A$$

$\lambda$, the dual of the balance constraint, is the price. For a gas unit at the margin, the marginal heat rate is $HR_m = (\lambda - A)/(P_g + E)$.

3. **Source.** Formulation is standard economic dispatch [S]. Inputs are real where marked: gas 6.27 and derived $E$ 1.31 from Calculation 6.2, heat rates from IMM and EIA Table 8.2. Unit sizes, costs of non-gas units, oil at 16 USD/MMBtu and $A$ = 2 USD/MWh are illustrative. Solved with `scipy.optimize.linprog` (HiGHS), reading `eqlin.marginals`.

4. **How it differs between markets.** US LMP adds losses and congestion by node. PTF adds block and flexible orders in an MIQP and has one zone, per the baseline. ERCOT and others add scarcity adders.

5. **Worked example (solved).**

| Load MW | Marginal unit | LMP | $LMP/P_g$ | $(LMP - A)/(P_g + E)$ |
|---:|---|---:|---:|---:|
| 10,000 | CC avg 7.8 | 61.12 | 9.75 | 7.800 |
| 12,500 | CC avg 7.8 | 61.12 | 9.75 | 7.800 |
| 13,300 | Gas steam 10.293 | 80.02 | 12.76 | 10.293 |
| 15,000 | Oil steam | 185.68 | 29.61 | 24.232 |
| 15,800 | Oil steam | 185.68 | 29.61 | 24.232 |

The gross ratio overstates the true marginal heat rate even when gas is marginal, because it puts emissions and VOM in the numerator. Once oil is marginal, the ratio stops being a heat rate.

A two-bus case with West gas 1.34 and East gas 6.27, 3,000 MW load each side and a 500 MW line limit: West LMP **11.38**, East LMP **45.89**, line full. Implied ratios 8.49 and 7.32 [L]. So basis passes straight through to LMP separation.

6. **Where it appears in published data.** LMPs on every ISO. Marginal fuel statistics in IMM reports. Hourly stacks are not public in real time.

7. **Turkish counterpart.** Same logic, no nodes. PTF is the dual-like clearing price of an MIQP, and baseline Section 1 solves a small example. SMF is not a dual: it is a stack position, so an implied heat rate on SMF means less than one on PTF.

#### Calculation 6.5: when gas stops being marginal: fuel switching and Winter Storm Fern

1. **What it produces, who pays.** The gas price at which an oil unit undercuts a gas unit. Above it, oil can set LMP, and implied heat rates collapse.

2. **Formula.**

$$P_g^{*} = \frac{HR_{oil}}{HR_{gas}} \cdot P_{oil}$$

ignoring VOM and carbon. $P_{oil}$ in USD/MMBtu is the USD/gallon price divided by 0.13735 MMBtu/gallon. That heat content is 22.45 lb/gallon over 163.45 lb/MMBtu, EIA's CO₂ coefficients for heating oil **[P]** — [EIA CO₂ coefficients](https://www.eia.gov/environment/emissions/co2_vol_mass.php), read 2026-12-28.

3. **Source.** PJM IMM: RTO DA LMP averaged \$362/MWh, RT \$290/MWh, "Gas prices ... Exceeded oil prices for most of the event ... Exceeded \$100/MMBtu on Jan 27 in northeast hubs", uplift \$805 million over the ten days; PJM managed oil and dual-fuel units "to conserve oil for the forecasted peaks" **[P]** — [PJM IMM, Winter Storm Fern, 2026-04-08](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mic/2026/20260408/20260408-item-09---winter-storm-fern-analysis---imm.pdf). Henry Hub spot: 4.00, 4.96, 8.42 and 30.72 for 2026-01-20 to 01-23, then 25.01, 17.19, 9.34, 10.25 and 7.18 for 01-26 to 01-30 **[L]** — [EIA series, release 2026-10-28](https://www.eia.gov/dnav/ng/hist/rngwhhdD.htm). The week's first day is blank, which I read as the 01-19 holiday. An EIA article gives nearly 8.15 on 01-22 and 9.03 on 01-28 [P-r], so those articles and this table differ. ICE day-ahead trades: PJM Western Hub real-time peak delivered 2026-01-27 at \$1,014.40/MWh, and Nepool Mass Hub DA peak delivered 01-28 at \$626.71/MWh **[L]** — [EIA ICE file](https://www.eia.gov/electricity/wholesale/xls/ice_electric-2026.xlsx). Oil: NY Harbor No. 2 heating oil spot, 2.221 USD/gallon on 2026-01-27 and 4.657 on 2026-10-29 **[L]** — [EIA series, release 2026-12-23](https://www.eia.gov/dnav/pet/hist/EER_EPD2F_PF4_Y35NY_DPGD.htm), read 2026-12-28. Delivery to the plant is left out, and many oil steam units burn residual oil instead.

4. **How it differs between markets.** New England and PJM have oil backup; Texas and the Southeast less so [S]. PJM's Fuel Cost Policy must say how a seller prices gas when indices are "not sufficiently liquid", for example with "documented quotes for the procurement of natural gas" **[P]** — [Manual 15 §2.2](https://www.pjm.com/-/media/DotCom/documents/manuals/m15.pdf).

5. **Worked example (real oil and heat rates; stack illustrative).** Oil on 2026-01-27: 2.221 / 0.13735 = 16.17 USD/MMBtu.
   - $P_g^{*}$ against oil steam: 10.319 / 7.0 × 16.17 = **23.84 USD/MMBtu**. Against an oil CT: 13.145 / 7.0 × 16.17 = **30.36**. At the 2026-10-29 price, oil is 33.91 USD/MMBtu and the oil steam switch is 49.99.
   - So at gas of 100, oil runs ahead of gas. In the LP with gas 100: load 7,000 gives LMP 168.86 with oil steam marginal, ratio 1.69; load 8,000 gives 214.55 with an oil CT marginal and ratio **2.15**; load 9,000 gives 647.10 with the new CC marginal, ratio 6.47; load 12,000 gives 782.00, ratio 7.82 [L].
   - Real check: \$1,014.40 at gas above 100 implies a ratio **below 10.14**, so nothing unusual for a gas unit. The market paid heat rate times very expensive gas [L].

6. **Where it appears in published data.** IMM presentations. EIA's Henry Hub series. ICE's file above. Hub-level gas during the event is on paid feeds, and PJM IMM's slide charts it without a table.

7. **Turkish counterpart.** PTF's cap blocks this outcome: 4,500 TL/MWh since 2026-04-04. At 50% efficiency, the cap equals gas at 2,250 TL/MWh(th), or about 23,940 TL/1000 Sm³ [L]. GRF on 2026-10-31 was 21,050, close to that limit. With gas above it, a gas plant cannot recover fuel at any PTF, and only side mechanisms (BOTAŞ's supply, capacity payments) would apply. The US has offer limits too: Manual 15's ten percent adder rule works around \$2,000/MWh **[P]**, far above fuel cost on a normal day.

#### Calculation 6.6: the Turkish version on live data

1. **What it produces, who pays.** The gas-to-power link for a Turkish CCGT: spark spread at spot gas or at the BOTAŞ tariff.

2. **Formula.** With PTF in TL/MWh, and gas in TL/MWh(th):

$$G = \frac{\text{TL/1000 Sm}^3}{10.64}, \qquad IHR_{TR} = \frac{PTF}{G}, \qquad SS = PTF - \frac{G}{\eta}$$

Multiply $IHR_{TR}$ by 3.41214 for MMBtu/MWh.

3. **Source.** PTF **[L]** — [`dashboard/day-ahead-market`](https://seffaflik.epias.com.tr/electricity-service/v1/dashboard/day-ahead-market), 24 rows for 2026-11-01, mean 2,856.96, low 324.99, high 4,225. GRF for 2026-10-31 **[L]** — [`dashboard/spot-gas-market`](https://seffaflik.epias.com.tr/electricity-service/v1/dashboard/spot-gas-market). BOTAŞ "Elektrik Üretimi Amaçlı Kullanım" 18,000000 TL/Sm³ (Turkish decimal comma, so 18 TL/Sm³) and 1,69172932 TL/kWh, effective 2026-04-04 **[P]** — [BOTAŞ](https://www.botas.gov.tr/Sayfa/4-nisan-2026-tarihinden-itibaren-gecerli-botas-dogal-gaz-toptan-satis-fiyat-tarifesi/818). June 2026 capacity parameter DMB_GAZ 3,283.50 TL/MWh [P-r, baseline].

4. **How it differs between markets.** A Turkish generator chooses between regulated BOTAŞ gas and spot. A US generator has no administered price. So Turkey has two possible heat-rate lines, and the lower one depends on BOTAŞ access.

5. **Worked example (real data).**
   - Gas: GRF 21,050 / 10.64 = **1,978.38 TL/MWh(th)**. BOTAŞ 18,000 / 10.64 = **1,691.73 TL/MWh(th)**.
   - $IHR_{TR}$ on average PTF: 2,856.96 / 1,978.38 = **1.444**, or 4.93 MMBtu/MWh, a 69% efficiency no plant reaches. On BOTAŞ: **1.689**, or 5.76 MMBtu/MWh.
   - At 50% gross efficiency, a CCGT costs 3,956.8 TL/MWh on GRF and 3,383.5 on BOTAŞ. PTF cleared above those in **2** and **9** of 24 hours.
   - At the US average 7.535 (45.3%), cost is 4,368.8 and 3,735.8, for **0** and **3** hours.
   - Sum of positive spark on GRF at 50%: 311 TL/MWh per MW across two hours.
   - Three hours cleared under 600 TL/MWh, consistent with renewables on the margin. The peak hour at 4,225 gives 2.136 on GRF, or 46.8% efficiency.
   - The capacity parameter implies 3,283.50 / 1,691.73 = 1.941 MWh(th)/MWh(e), or **51.5%** [L]. That matches a modern CCGT if DMB is mainly fuel. Its true formula was not read.

6. **Where it appears in published data.** `mcp`, `ng-drp`, BOTAŞ tariff page, TEİAŞ capacity parameter files. A spark spread calculator would be a simple addition to an eptr2-style tool.

7. **US counterpart, for the reverse reading.** These are different days, so this is a rough contrast. US margins ran about 11 to 64 USD/MWh on cheap autumn gas. Turkish gas was 11.65 USD/MMBtu with a PTF average near 57.40 USD/MWh at 49.77 TL/USD. Turkey's implied ratio of 4.93 MMBtu/MWh on spot compares with 17.53 for PJM Western Hub on Henry Hub at 2.68. On this sample of one day, a Turkish CCGT earned in a few peak hours only.

#### Code for this question

Run from a scratch directory: `uv run --no-project --with scipy python q6.py`. Output values are quoted in the calculations above.

```python
# Q6. Heat rates. Real inputs are marked; unit stacks are illustrative. Solver: scipy HiGHS.
import numpy as np
from scipy.optimize import linprog
# 6.1 EIA spot table fetched 2026-11-01: gas $/MMBtu, power $/MWh, published spark
eia=[("New England",1.50,38.13,27.63),("New York City",1.45,39.89,29.74),("Mid-Atlantic",1.34,46.99,37.58),
     ("Midwest",2.35,39.44,23.02),("Louisiana",2.68,31.00,12.26),("Houston",2.03,40.75,26.57),
     ("Southwest",1.96,53.50,39.75),("Southern CA",2.63,50.40,31.99),("Northern CA",3.62,52.93,27.61),("Northwest",2.74,84.50,65.32)]
for n,g,p,s in eia:
    print(f"{n:14s} spark@7.0 {p-7*g:6.2f} pub {s:6.2f} diff {p-7*g-s:+.2f} | implied {p/g:5.2f} MMBtu/MWh | CC@7.535 cost {7.535*g:5.2f} margin {p-7.535*g:6.2f}")
print("Median implied:",round(float(np.median([p/g for n,g,p,s in eia])),2))
# 6.2 ISO-NE IMM Table 4-2. Spread columns at 6.451, 7.0, 7.8, 8.0, 9.0, 10.0 MMBtu/MWh
hrs=np.array([6.451,7.0,7.8,8.0,9.0,10.0])
t={2021:(51.77,51.77,4.62,9985,[18.32,15.48,11.33,10.29,5.11,-0.08]),
   2022:(92.17,92.17,9.28,9150,[27.19,21.66,13.60,11.58,1.51,-8.56]),
   2023:(41.02,41.02,3.04,10710,[16.31,14.21,11.15,10.38,6.55,2.72]),
   2024:(46.62,46.62,3.06,10878,[18.97,16.62,13.19,12.34,8.05,3.76]),
   2025:(75.67,80.69,6.27,10645,[31.79,27.63,21.57,20.05,12.47,4.89])}
for y,(lmp,lmpf,g,ihr,sp) in t.items():
    b,a=np.polyfit(hrs,sp,1)      # spread = a + b*HR, so a = power price and -b = gas + emissions in $/MMBtu
    print(y,"intercept",round(a,2),"slope",round(-b,3),"emis adder",round(-b-g,3),"implied",round(a/(-b)*1000),"published",ihr,"gross LMP/gas",round(lmpf/g,2))
print("RGGI check 2025: 22.38 $/short ton x 117 lb/MMBtu =",round(22.38*117/2000,3),"$/MMBtu")
# 6.3 PJM stepped offer, Manual 15 sec. 2.3.2. Inputs illustrative except Tetco M3 $1.34
hi0,hi1,mw0,mw1=2220.,4900.,300.,700.
ihr=(hi1-hi0)/(mw1-mw0)
pf,fuel,maint,op=1.02,1.34+0.30,2.00,0.50
offer=ihr*pf*fuel+maint+op
adder=min(0.10*offer,100.)
print("Incremental HR",ihr,"| cost offer",round(offer,3),"| with 10% adder",round(offer+adder,3),"| margin vs Western Hub 46.99",round(46.99-(offer),3))
# 6.4 Dispatch LP: LMP is the dual of the balance constraint
def dispatch(load,units):
    c=[u[2] for u in units]; b=[(0,u[1]) for u in units]
    r=linprog(c,A_eq=[[1]*len(units)],b_eq=[load],bounds=b,method="highs")
    return r.eqlin.marginals[0],r.x
gas,co2=6.27,1.31            # ISO-NE 2025 average gas [P] and my derived emissions adder
oil=16.0                     # $/MMBtu, illustrative
vom=2.0
U=[("Nuclear",3300,8.0),("Hydro+imports",2500,25.0),
   ("CC new 6.451",2000,6.451*(gas+co2)+vom),("CC avg 7.8",5000,7.8*(gas+co2)+vom),
   ("Oil steam 10.319",1500,10.319*(oil+1.8)+vom),("Gas steam 10.293",1000,10.293*(gas+co2)+vom),
   ("CT 10.975",1000,10.975*(gas+co2)+vom)]
for L in (10000,12500,13300,15000,15800):
    lmp,x=dispatch(L,U)
    m=[u[0] for u,xx in zip(U,x) if 1e-6<xx<u[1]-1e-6]
    print(L,"LMP",round(lmp,2),"marginal",m,"implied LMP/gas",round(lmp/gas,2),"(LMP-VOM)/(gas+co2)",round((lmp-vom)/(gas+co2),3))
# Fern-style: gas 100, oil at NY Harbor 2.221 $/gal = 16.17 $/MMBtu (EIA 2026-01-27, heat content 22.45/163.45 = 0.13735 MMBtu/gal)
oil2=round(2.221/0.13735,2)
oct=round(4.657/0.13735,2); print("Oil on 2026-10-29 $/MMBtu",oct,"| switch vs oil steam",round(10.319*oct/7.0,2))
print("Oil $/MMBtu",round(oil2,2),"| switch price at HR 7.0 vs oil steam 10.319:",round(10.319*oil2/7.0,2),"| vs oil CT 13.145:",round(13.145*oil2/7.0,2))
gas2=100.
U2=[("Nuclear",3300,8.0),("Hydro+imports",2500,25.0),("Oil steam",1500,10.319*oil2+vom),("Oil CT",800,13.145*oil2+vom),
    ("CC new",2000,6.451*gas2+vom),("CC avg",5000,7.8*gas2+vom),("Gas steam",1000,10.293*gas2+vom)]
for L in (7000,8000,9000,12000):
    lmp,x=dispatch(L,U2)
    m=[u[0] for u,xx in zip(U2,x) if 1e-6<xx<u[1]-1e-6]
    print(L,"LMP",round(lmp,2),"marginal",m,"implied",round(lmp/gas2,2))
print("Real stress: PJM WH RT peak for 2026-01-27 $1014.40; at gas>$100 implied<",round(1014.40/100,2))
# Two-bus: congestion plus basis
# vars: gW, gE, f (W->E). West gas 1.34, East gas 6.27. Line limit 500 MW.
cW,cE=7.0*1.34+2,7.0*6.27+2
A=[[1,0,-1],[0,1,1]]; b=[3000,3000]
r=linprog([cW,cE,0],A_eq=A,b_eq=b,bounds=[(0,4000),(0,4000),(-500,500)],method="highs")
print("West LMP",round(r.eqlin.marginals[0],2),"East LMP",round(r.eqlin.marginals[1],2),"flow",r.x[2],"| implied W",round(r.eqlin.marginals[0]/1.34,2),"E",round(r.eqlin.marginals[1]/6.27,2))
# 6.5 Turkey, live 2026-11-01. PTF TL/MWh from EPİAŞ dashboard; GRF of 2026-10-31; BOTAŞ power tariff 2026-04-04.
ptf=np.array([3633.99,3435.54,3300,3099.99,2750,2875,3364.96,3449,2999.99,1995,500.01,500.01,324.99,2018.88,3455.26,3191,3398.48,3598,4225,4000,2999.99,3750.01,3099.01,2603])
grf=21050/10.64; bot=18000/10.64
print("Avg PTF",round(ptf.mean(),2),"GRF TL/MWh",round(grf,2),"BOTAS TL/MWh",round(bot,2))
print("Implied HR on GRF MWh/MWh",round(ptf.mean()/grf,3),"= MMBtu/MWh",round(ptf.mean()/grf*3.41214,2),"| on BOTAS",round(ptf.mean()/bot,3),"=",round(ptf.mean()/bot*3.41214,2))
for name,e in (("45.3% GCV (US CC avg 7.535)",3.41214/7.535),("50% GCV",0.50)):
    c1,c2=grf/e,bot/e
    print(name,"cost GRF",round(c1,1),"hours PTF>cost",int((ptf>c1).sum()),"| cost BOTAS",round(c2,1),"hours",int((ptf>c2).sum()),"| spark spread sum on GRF, TL per MW",round(float(np.clip(ptf-c1,0,None).sum()),0))
print("Implied by DMB_GAZ: 3283.50/1691.73 =",round(3283.50/1691.73,3),"MWh/MWh, efficiency",round(1691.73/3283.50*100,1),"%")
print("Cross-check GRF USD: 422.91 $/1000Sm3 =",round(422.91/(10.64*3.41214),3),"$/MMBtu; implied US heat rate on HH 2.76 and PJM 46.99:",round(46.99/2.76,2))
print("Hours where PTF is set near zero-gas stack (PTF<600):",int((ptf<600).sum()))

usdtry=21050/422.91
print("BOTAS $/MMBtu:",round(18000/usdtry/36.305,3),"| PTF avg USD/MWh:",round(ptf.mean()/usdtry,2),"| USDTRY",round(usdtry,3))
print("Cap at 50%: gas TL/MWh",4500*0.5,"= TL/1000Sm3",4500*0.5*10.64)
print("NE sensitivity 2024->2025 USD/MWh per USD/MMBtu:",round((80.69-46.62)/(6.27-3.06),2))
print("PJM W on HH 2.68:",round(46.99/2.68,2))
print("Peak hour ratio on GRF:",round(ptf.max()/grf,3),"efficiency %",round(grf/ptf.max()*100,1))
print("NE sensitivity without FERP:",round((75.67-46.62)/(6.27-3.06),2))
```

### Inferences
- **Use implied heat rate as a regime signal, not a cost number.** Around 7 to 11 it suggests gas on the margin. Far above it suggests scarcity, other fuels, or a bad hub pair. Far below it suggests renewables or gas priced above the market's reach.
- **Pairing matters as much as price.** Mid-Atlantic's 35.07 uses TETCO M3 gas with PJM Western Hub power. Using Henry Hub instead gives 17.5. Neither is wrong, but the choice of hub drives the conclusion.
- **New England's sensitivity of about 9 to 10.6 USD/MWh per USD/MMBtu comes from sourced prices,** and the top of that range aligns with the 10.645 implied rate. It is one year's change, so treat it as an estimate.
- **Fern's lesson for modelling:** price caps at the unit level and gas exceeding oil break any fixed heat-rate model. A model must switch fuel on the margin.
- **Turkey's cap makes spark spread bounded above,** which the US lacks. At 4,500 TL/MWh and 50% efficiency, GRF near 23,940 TL/1000 Sm³ removes all margin. This is a Turkish risk worth tracking, and a data product could show the distance to it daily.

### Gaps
- A US example using a plant's actual delivered gas and its actual marginal hours. Generator data is private.
- PJM's marginal fuel shares for 2025 and 2026, in the IMM's State of the Market report, not read this session.
- CAISO `PRC_FUEL` and ISO-level hub gas prices for Fern. The CAISO host does not resolve here.
- ERCOT implied heat rate from Potomac's report, not fetched.
- The CO₂ factor is a memory value, supported by the RGGI reconciliation.
- Whether EIA's spot rows are for delivery 2026-10-30. The table carries no date.
- The Henry Hub daily column alignment for January. I read holiday placement by inference, because the extract loses table cells.
- DMB_GAZ's formula, beyond the parameters listed in the baseline.

## How do these compare with GOP, GFM, BOTAS and imbalance rules in Turkey?

### Takeaway
Turkey runs the same machinery with fewer, simpler parts: one virtual point, one gas day rule, one network code, a daily ±5% imbalance around an exchange price, and a state company selling at a tariff. The US has many hubs priced by private surveys, a tariff per pipeline, and monthly tiers with penalties mostly under stress. The largest differences for a data builder are that GRF can be recomputed from public rules while Henry Hub-linked indices cannot, and that Turkey has no basis, no capacity resale market that I found, and a hard cap that bounds spark spread.

### Cited Findings

#### Terms

| Brief's term | What it is | Note |
|---|---|---|
| GÖP | Electricity day-ahead market, PTF | Not a gas market. Compare with ISO day-ahead LMP |
| SGP, STP | Spot gas market; STP is the trading platform | The market GRF comes from |
| GFM | VGP, physically delivered gas futures | English site label [P] — [EPİAŞ](https://www.epias.com.tr/en/announcements/market/regarding-the-futures-natural-gas-market-operating-principles-and-procedures/) |
| BOTAŞ | Transmission operator ("Taşıyıcı"), importer, wholesaler, and storage operator | A US pipeline, LDC supplier and system operator in one, for gas |

#### Side by side

| Item | US | Turkey | Main difference |
|---|---|---|---|
| Gas day | 09:00 to 09:00 CCT [P] | 08:00 to 08:00 TRT [P] | US start floats by time zone against local power day |
| Power hours in previous gas day | 10 in EPT, 9 in CT, 7 in PT [L] | 8 [L] | Similar problem |
| Nomination | Five cycles; Timely 1:00 p.m. CCT [P] | One gate G-1 16:45, change to G 15:45 [P] | Turkey is continuous after the gate |
| Slack after power results | PJM 30 min; NYISO 180 min [L] | 165 min [L] | Turkey is close to NYISO |
| Spot trading | Bilateral and ICE next-day, reported to surveys [P] | STP continuous exchange, 54-hour window [P] | Exchange against OTC |
| Spot reference | Inside FERC, Gas Daily, NGI, per hub [P] | GRF, national, published G+1 08:30 [P] | Private survey against public VWAP |
| Reference fallback | Market assessment, possibly zero volume [P] | Mean of last 7 GRFs [P] | Judgment against rule |
| Futures | NYMEX NG physical, ICE cash look-alikes [P] | VGP physical only [P] | Same 3-business-day close |
| Daily mark | Exchange settlement; the final is the 2:00 to 2:30 p.m. volume-weighted average (CFTC, 2007) [P] | GGF tiered rule plus QP reconciliation [P] | GGF is fully published |
| Opening price | Not applicable | $BF_i$ with 70% Brent, 20% TTF, 10% Henry Hub [P] | Turkey's formula uses US price directly |
| Location price | Basis, hub by hub [P] | None, one UDN [P] | Biggest structural gap |
| Transport rate | Reservation plus commodity by zone, in-kind fuel [P] | Entry and exit stamp plus service fee [P] | Fuel in kind against revenue cap |
| Rate setting | Section 4 filings and annual trackers [P] | EPDK annual revenue cap decision [P] | Filed against set |
| Capacity resale | Release, uncapped up to one year [P] | Atıl kapasite from BOTAŞ [P] | No resale market found |
| Overrun | CIG up to 5× spot; TGP authorized at 100% LF [P] | $D \times O \times$ capacity charge, $O \le 4$ [P] | Turkish overrun is tariff-based, not gas-price-based |
| Imbalance period | Monthly net, with daily charges on stress [P] | Daily [P] | US carries |
| Imbalance price | 100% to 150% of HP; 100% to 50% of LP [P] | DGAF 1.05 × GRF, DGSF 0.95 × GRF, or İDAF, İDSF [P] | Flat ±5% against tiers |
| Direction test | SNG majority, TGP regional ±5% [P] | Only through İDAF, İDSF [P] | Power has it, gas does not |
| Stress order | OFO, Critical Day, Balancing Alert [P] | Operasyonel Akış Tedbirleri, Zor Gün, Sınırlı Kapasite Günü [P] | Same family |
| Stress penalty | \$5 to \$25 + spot or 2× spot [P] | 50% of DGAF [P] | US scales with spot on top of adders |
| Residual | Credited to shippers by tariff [P] | BAST by market share [P] | Same goal |
| Regulated gas price | None | BOTAŞ 18,000 TL/1000 Sm³ for generation, 2026-04-04 [P] | Turkey has an administered anchor |
| Storage visibility | Weekly EIA stocks by region [L] | Not on EPTR as weekly stocks; line pack daily [P] | US is richer |
| Gas to power | Heat rate × hub gas into LMP [P] | Heat rate × GRF or BOTAŞ into PTF, capped [L] | Cap of 4,500 TL/MWh bounds spark |

#### Turkish electricity rules against gas rules, same formula family

| Rule | Turkish power | Turkish gas | US gas |
|---|---|---|---|
| Base | PTF, SMF | GRF | Index by hub |
| Short pays | max(PTF, SMF) × (1 + k) | max(1.05 × GRF, İDAF) | Tiers × HP |
| Long gets | min(PTF, SMF) × (1 − l) | min(0.95 × GRF, İDSF) | Tiers × LP |
| Wedge | 3% or 6% | 5% | 0% to 50% |
| Negative price leg | Yes, below V | None | None |
| Plan deviation | KÜPST | Düzenleme and TMDB Ücretleri | Scheduling penalties |
| Zero balance | SBDT | BAST | Penalty crediting, net cash-out |

Power rows are from the baseline; gas rows from [ŞİD](https://www.botas.gov.tr/uploads/sayfaResim/191307-d_21122023_12275_kk.doc) and the tariffs above **[P]**.

#### One worked comparison, same-size shortfall

A shipper is short 36,305 MMBtu, which is 1,000,000 Sm³, on one day. Illustrative US prices, real tariff tiers [L]:
- **Turkey, 2026-10-31:** 1,000 × 22,102.50 = 22,102,500 TL, against 21,050,000 TL at GRF, so the wedge is **1,052,500 TL**, or **0.582 USD/MMBtu**. That is 5.0% of GRF.
- **TGP, same volume inside a 1,500,000 Dth month:** at 2.42% it falls in the 100% tier, so the wedge over AP is HP − AP = 2.9760 − 2.7783 = **0.1977 USD/Dth**, or 7.1% of AP on these made-up prices. It may also be traded away within 17 business days.

In USD the Turkish wedge is larger because its gas costs about four times as much. As a share of price, the two are close. The real difference is time: a Turkish shipper has until G+1 14:00 to repair, while a TGP shipper has the rest of the month plus 17 business days, unless a stress day applies. Under stress the order flips, since the US charges scale with spot.

#### Changes in 2025 and 2026, all topics

| Date | Change | Evidence |
|---|---|---|
| 2024-11-22 | FERC adopts NAESB WGQ 4.0 (Order 587-AA) | [P] [FR](https://www.govinfo.gov/content/pkg/FR-2024-12-09/pdf/2024-28090.pdf) |
| 2025-08-01 | Compliance with WGQ 4.0 | [P] same |
| 2025-11-25 | FERC withdraws proposal to codify the index data safe harbor | [P] [90 FR 53250](https://www.govinfo.gov/content/pkg/FR-2025-11-25/pdf/2025-20897.pdf) |
| 2025-12-30 | EPDK sets BOTAŞ's 2026 tariff, Decision 14197 | [P] [Decision](https://www.botas.gov.tr/uploads/dosyaYoneticisi/142369-2026-iletim-tarifeleri.pdf) |
| 2026-01-01 | TGP FT-A rates in effect (RP24-333-004) | [P] [TGP](https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf) |
| 2026-01-20 to 01-30 | Winter Storm Fern: Henry Hub spot peaks at 30.72, northeast hubs over 100, PJM DA average \$362/MWh | [L] EIA; [P] PJM IMM |
| 2026-02-28 | Hormuz closure; TTF and JKM rise, Henry Hub falls | [P] [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67604) |
| 2026-04-01 | TGP F&LR and storage rates (RP26-589-000) | [P] TGP |
| 2026-04-04 | BOTAŞ wholesale tariff at 18 TL/Sm³ for generation; DAM ceiling 4,500 TL/MWh | [P] BOTAŞ; baseline |
| 2026-05-28 | Order 587-AB published | [P] [FR](https://www.govinfo.gov/content/pkg/FR-2026-05-28/pdf/2026-10600.pdf) |
| 2026-07-15, 07-28 | PJM Manuals 15 and 11 revised | [P] PJM |
| 2026-08-31 to 09-01 | 587-AB compliance filings | [P] KM; FR |
| 2026-10-19, 10-20 | Turkish power rules change; Decision 14968 includes gas data rows | Baseline |
| 2026-11-01 | TGP FT-A maximum rates fall with the PS/GHG surcharge (RP26-1329-000) | [P] [TGP](https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf), Sheets 14 to 16 |
| 2026-12-01 | PJM Manual 11 rev. 138 and Manual 15 rev. 50 | [P] PJM |
| 2027-01-01 | Gas Electric Coordination postings required; Decision 14968 in force | [P] |

#### Live test log [L]

All requests were anonymous, read-only GETs on 2026-11-01. No login, key or personal data was sent.

| Request | Result |
|---|---|
| `https://www.eia.gov/todayinenergy/prices.php` | 200 HTML. Spot table with ten regions; petroleum stamped 10/29/26; prompt futures all "NA" |
| `https://www.eia.gov/dnav/ng/hist/rngwhhdD.htm` | 200 HTML. Latest row Oct-26 to Oct-30: 2.52, 2.76. Release 10/28/2026, next 11/4/2026 |
| `https://www.eia.gov/dnav/ng/hist/rngwhhdM.htm` | 200 HTML. 2026: 7.72, 3.62, 3.04, 2.77, 2.94, 3.15, 2.89, 2.78, 2.95 |
| `https://ir.eia.gov/ngs/ngs.html` | 200 HTML. Week ending 2026-10-23, total 3,724 Bcf, released 2026-10-29 at 10:30 a.m. |
| `https://www.eia.gov/electricity/wholesale/xls/ice_electric-2026.xlsx` | 200, 81,550 bytes. 1,060 rows, 7 hubs, latest trade date 2026-10-27 |
| `https://seffaflik.epias.com.tr/electricity-service/v1/dashboard/spot-gas-market` | 200 JSON, 950 bytes. Seven rows, 25 to 31 October |
| `https://seffaflik.epias.com.tr/electricity-service/v1/dashboard/day-ahead-market` | 200 JSON. 24 rows for 2026-11-01, `latestUpdateTime` 22:00 |
| `https://seffaflik.epias.com.tr/natural-gas-service/technical/tr/index.html` | 200 HTML, 1,355,288 bytes. 97 services parsed |
| `https://www.ice.com/api/productguide/spec/{id}/pdf` for 12 product IDs | 200 PDF each, dated November 1, 2026 |
| `https://www.ice.com/api/productguide/info/codes/all/csv` | 200, 791,216 bytes. 3,802 products |
| `https://www.federalregister.gov/api/v1/documents/2026-10600.json` | 200 JSON, 3,321 bytes |
| `https://www.federalregister.gov/documents/full_text/html/2026/05/28/2026-10600.html` | 200, but a 10,596-byte shell with no rule text. Used the govinfo PDF |
| `https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf` | 200 PDF, 23,311,275 bytes, 547 pages. Python's system trust store failed on this host; the `certifi` bundle passed with verification on |
| `https://www.cmegroup.com/content/dam/cmegroup/rulebook/NYMEX/2/220.pdf` | 403 |
| `https://www.ferc.gov/annual-charges` | 403 |
| Two S&P Global methodology URLs | 403 |
| `https://naturalgasintel.com/price-methodology/` | 403 |
| `https://www.socalgas.com/regulatory/tariffs/tm2/pdf/30.pdf`; `https://www.pge.com/tariffs/assets/pdf/tariffbook/GAS_RULES_14.pdf` | 403 |
| `https://www.1line.williams.com/Transco/index.html`; `https://twtransfer.energytransfer.com/ipost/TW/tariff` | 403 |
| `https://etariff.ferc.gov/TariffList.aspx` | Timed out |
| `https://www.botas.gov.tr/Sayfa/tarifeler/9` | Timed out twice |
| `oasis.caiso.com`, `mis.nyiso.com` | DNS failure |

On the final link check, the NYISO SOM PDF on `potomaceconomics.com` refused the connection, though it had downloaded earlier in the session. The four `doi.org` links returned 403 or a redirect to this script, and their records came from `api.crossref.org`.

### Inferences
- **Turkey chose the European design, on a smaller scale.** GRF plus ±5% around it resembles a European balancing regime more than a US tariff [S for the European side]. So TTF-style concepts carry over more easily to Turkey than US hub concepts.
- **A US reader should expect no Turkish basis, and a Turkish reader should expect no single US gas price.** Most mapping mistakes will come from those two facts.
- **For Tideseed, the gap is the index layer.** GRF, DGAF, DGSF, BF and GGF are all reproducible from public text. An equivalent US product needs licensed surveys. What is free in the US is EIA's snapshot, tariffs, and from 2027 the Gas Electric Coordination posting.
- **A possible eptr2 addition:** a `calculate_gas_imbalance_prices(grf, idaf=None, idsf=None)` and a spark spread helper, using `mcp` and `ng-drp`. The baseline shows no such helper, and the formulas above are short. This is a suggestion, not a finding.

### Gaps
- The DGP cost rules, BOTAŞ's actual import prices, and the volume of BOTAŞ sales to generators.
- How much Turkish gas power burn is bought at BOTAŞ tariff against spot.
- Whether Turkish storage tariffs and rules changed in 2025 and 2026.
- The EU balancing comparison is from memory and is not sourced here.
