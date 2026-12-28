# How US day-ahead and real-time electricity markets clear, and how LMPs are calculated

State of knowledge as of 2026-11-01. This note extends the [baseline](00-baseline-eptr2.md): every calculation ends with its closest Turkish counterpart, so a reader who can already derive PTF and SMF can rebuild each US number by hand.

Evidence tags: **[P]** confirmed by a primary source I read (tariff, manual, FERC rule in the Federal Register). **[L]** confirmed by my own live test on 2026-11-01. **[S]** secondary: a market monitor's report, an open-source client's code, or a page seen only as a search summary. **[U]** unconfirmed: my recollection only, never quote it. Lines under "Inferences" are my reasoning.

"Illustrative" means I invented the inputs and only the rule is sourced. Every worked example ran in Python and its output is pasted below it. Optimization used a real solver: HiGHS through SciPy 1.18.1, run from my scratch directory as `uv run --no-project --with scipy python eNN_name.py`. Prices are in \$/MWh, power in MW, money in \$.

**What I could not reach from this network on 2026-11-01. This limits the ERCOT and CAISO content, so read it first.**

| Operator | Result | Consequence |
|---|---|---|
| PJM, MISO, SPP (`www.spp.org`), ISO-NE | Reachable | Primary text read. ISO-NE Section I (definitions) and Appendix A (mitigation) could not be located; five guessed URLs returned 404 |
| NYISO | `nyiso.com`, `www.nyiso.com`, `mis.nyiso.com`: DNS failure. `nyisoviewer.etariff.biz` works | Tariff read, manuals and live data not |
| ERCOT | `www.ercot.com`, `data.ercot.com`, `api.ercot.com`: HTTP 403, body "Request unsuccessful. Incapsula incident ID: 338000190056903590-69282473956214003". `developer.ercot.com` works | **Nodal Protocols not read on that day.** ERCOT's API spec on GitHub, its developer pages and the market monitor's report read. Update 2026-12-28: parts of Sections 4 and 6 (edition of 2026-12-01) have since been read over a connection ERCOT accepts; the lines that rest on them cite the section and page |
| CAISO | `caiso.com`, `oasis.caiso.com`, `bpmcm.caiso.com`: DNS failure | **Tariff and BPM not read.** Only an open-source client's code |
| FERC, SPP portal | `www.ferc.gov` 403; `etariff.ferc.gov` and `portal.spp.org` timed out | FERC rules read through govinfo.gov instead |

The session's shared web search budget ran out after my first query, so everything else came from direct URLs and from links on operator pages. I did not use proxies, mirrors or archive services to get around any of this. These blocks are all from one network on one day, so a reader in the US may well get through. Six sibling notes (`01` to `06`) were written in this folder in parallel. Where one fills a gap of mine I cite it as **[S, note NN]**, and I rechecked at source anything that changes a claim here. Note 02 pointed me to an RDPA passage I had missed, which I then read in the PDF.

**Terms, with the Turkish equivalent.**

| US term | Closest Turkish term | How close |
|---|---|---|
| Day-ahead market (DAM) | GÖP | Same role, but financial nodal clearing against PTF's one price |
| Real-time market (RTM) | DGP plus imbalance settlement | Different mechanism: see the last key question |
| LMP (nodal price) | PTF, SMF | One national number against a price at each node |
| SCUC | No equivalent. KGÜP is the participant's own plan | The operator commits units in the US; in Turkey participants self-schedule |
| SCED | TEİAŞ instruction stack (YAL, YAT) | Optimizer against merit-order lookup |
| Congestion component of LMP | Kısıt maliyeti (`congestion-cost`, 1-coded instructions) | Price signal against a socialized cost |
| Loss component of LMP | İSKK (`iskk`) | US prices losses marginally; İSKK adjusts settlement quantities |
| Uplift, make-whole (BOR, RSG, NCPC, BPCG) | Fark Tutarı (`dam-diff`), Sıfır Bakiye (`zero-balance`) | Same purpose |
| Virtual bid | None | |
| FTR, CRR, TCC | None | No locational price, so nothing to hedge |
| Co-optimized reserves | PFK and SFK capacity auctions (`anc-pfk`, `anc-sfk`) | Separate auctions in Turkey |
| Offer cap, floor | Azami and asgari fiyat limiti | Turkey: 0 to 4,500 TL/MWh in GÖP |

## What are the SCUC and SCED problems, and what is the sequence of runs from day-ahead to real time in each ISO?

### Takeaway

The five ISOs whose rules I could read (PJM, MISO, SPP, NYISO, ISO-NE) all solve the same two problems. SCUC is a mixed-integer program that chooses which units run. SCED is a linear program that fixes those choices and chooses MW, and its dual variables are the prices. PTF is the opposite: a price found directly as a decision variable inside a surplus-maximizing MIQP with no network. The sequence is alike across those five: day-ahead clearing, a reliability recommitment against the operator's own forecast, then a 5-minute dispatch. Gate times differ, and PJM's day-ahead close is 11:00, half an hour after MISO's and ISO-NE's 10:30.

### Cited Findings

#### Calculation 1. SCUC, security-constrained unit commitment

1. **What it produces, who pays or receives.** Binary on/off schedules and a first dispatch for every unit, for each hour. Nobody is paid from SCUC directly. Its commitment feeds SCED, and any unit whose market revenue falls short of its as-bid cost gets a make-whole payment funded by the market.

2. **Formula.** The general form, written from MISO's published objective and constraint list:

$$
\min_{u,v,p,r}\ \sum_{t\in T}\sum_{g\in G}\Big[\,SU_g\,v_{g,t}+NL_g\,u_{g,t}+\sum_{s}c_{g,s}\,p_{g,s,t}+\sum_{a}\rho^{a}_{g,t}\,r^{a}_{g,t}\Big]-\sum_{t}\sum_{d}\sum_{s}B_{d,s}\,q_{d,s,t}+\Pi
$$

Terms: $t$ hour (1 h). $g$ resource. $u_{g,t}\in\{0,1\}$ on/off. $v_{g,t}\in\{0,1\}$ start-up flag. $p_{g,s,t}$ MW cleared on offer segment $s$. $r^{a}_{g,t}$ MW of reserve product $a$. $SU_g$ start-up offer (\$ per start). $NL_g$ no-load offer (\$/h). $c_{g,s}$ energy offer (\$/MWh). $\rho^{a}_{g,t}$ reserve offer (\$/MWh). $B_{d,s}$ demand bid value (\$/MWh) for cleared MW $q_{d,s,t}$. $\Pi$ penalty costs on any relaxed constraint.

Main constraints:

$$
\sum_{g}\sum_{s}p_{g,s,t}+\text{imports}+\text{virtual supply}=\sum_{d}\text{fixed demand}\,(1+\ell)+\sum_{d}\sum_{s}q_{d,s,t}+\text{exports}+\text{virtual demand}\qquad(\lambda_t)
$$

$$
\sum_{i}S_{i,k}\big(\text{net injection}_{i,t}\big)\le F_k\quad\forall k,t\qquad(\mu_{k,t})
$$

$$
P^{\min}_{g}u_{g,t}\le\sum_{s}p_{g,s,t}+\sum_{a}r^{a}_{g,t}\le P^{\max}_{g}u_{g,t},\qquad v_{g,t}\ge u_{g,t}-u_{g,t-1},\qquad\sum_{\tau=t}^{t+UT_g-1}u_{g,\tau}\ge UT_g\,v_{g,t}
$$

$$
\sum_{g}r^{a}_{g,t}\ge R^{a}_{t}\quad\forall a,t,\qquad\text{plus ramp, minimum down time, maximum starts, energy limits}
$$

Here $\ell$ is a loss rate, $S_{i,k}$ the shift factor of bus $i$ on constraint $k$, $F_k$ the MW limit, $R^{a}_{t}$ the reserve requirement, $UT_g$ the minimum run time in hours.

3. **Source.** [MISO BPM-002 r27, Attachment B §4.1](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip) states the objective as "MINIMIZE { Start Up Costs + DRRI Shut Down Costs + No Load Costs + DRRI Hourly Curtailment Costs + Resource Energy Costs - Price Sensitive Demand Value + Dispatchable Import Costs - Dispatchable Export Value + Virtual Supply Costs - Virtual Demand Value ..." and lists reserve costs, emergency penalties and opposing-constraint penalties **[P]**. §4.1.5 notes "The energy offer curve must be converted to an approximated stepped curve in order to linearize the SCUC optimization problem" **[P]**. §4.2.5.1 gives the global power balance with `FixedDemBidMW(tr,h) * [1 + LossRate]` **[P]**. [PJM Operating Agreement Sch. 1, §2.6(a), eff. 2023-06-01](https://www.pjm.com/directory/merged-tariffs/oa.pdf) gives PJM's stages: Resource Scheduling and Commitment, a second stage that "solves with a more complete set of constraints/contingencies and performs the Three Pivotal Supplier test", then Scheduling Pricing and Dispatch **[P]**.

4. **Across markets.** MISO publishes the whole formulation, in Attachments B (day-ahead), C (reliability commitment) and D (real-time) **[P]** — [MISO BPM-002 r27, eff. 2026-09-30](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip). PJM runs three stages **[P]**. Virtual bids enter PJM, MISO, SPP, NYISO and ISO-NE day-ahead clearing **[P]** — [PJM Operating Agreement Sch. 1, §2.6(a)](https://www.pjm.com/directory/merged-tariffs/oa.pdf), [MISO BPM-002 r27, Attachment B §4.1](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip), [SPP Marketplace Protocols 121, 2026-11-03, §3](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip), [NYISO MST, published 2026-10-29, §21 Attachment F](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf), [ISO-NE Market Rule 1, eff. 2026-11-01, III.2.6](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf). I could not read ERCOT's or CAISO's text.

5. **Worked example, illustrative.** Three units, three hours, 30 MW of reserve each hour, solved as a MILP. G2 has a 2-hour minimum run time. The code also enumerates every commitment as an independent check.

```python
# E01: toy SCUC (MILP) then SCED (LP with commitment fixed). All inputs illustrative.
import itertools
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds, linprog

units = [  # name, Pmin, Pmax, $/MWh, no-load $/h, start-up $, on at t=0, min-up hours
    ("G1", 100, 300, 20, 500, 3000, 1, 1),
    ("G2", 60, 200, 35, 300, 1200, 0, 2),
    ("G3", 20, 100, 60, 100, 200, 0, 1),
]
load = [260, 420, 300]
R = 30  # spinning reserve requirement, MW, each hour
G, T = len(units), len(load)
ip = lambda g, t: g * T + t          # p[g,t]
iu = lambda g, t: G * T + g * T + t  # u[g,t]
iv = lambda g, t: 2 * G * T + g * T + t  # v[g,t]
n = 3 * G * T
c = np.zeros(n)
for g, (_, pmin, pmax, mc, nl, su, u0, ut) in enumerate(units):
    for t in range(T):
        c[ip(g, t)], c[iu(g, t)], c[iv(g, t)] = mc, nl, su
rows, lo, hi = [], [], []
def add(coefs, l, h):
    r = np.zeros(n)
    for i, v in coefs:
        r[i] += v
    rows.append(r); lo.append(l); hi.append(h)
for t in range(T):
    add([(ip(g, t), 1) for g in range(G)], load[t], load[t])             # power balance
    add([(iu(g, t), units[g][2]) for g in range(G)] +
        [(ip(g, t), -1) for g in range(G)], R, np.inf)                   # reserve headroom
    for g, (_, pmin, pmax, *_rest) in enumerate(units):
        add([(ip(g, t), 1), (iu(g, t), -pmax)], -np.inf, 0)              # p <= Pmax*u
        add([(ip(g, t), 1), (iu(g, t), -pmin)], 0, np.inf)               # p >= Pmin*u
for g, (*_, u0, ut) in enumerate(units):
    for t in range(T):
        prev = [(iu(g, t - 1), 1)] if t else []
        add([(iv(g, t), 1), (iu(g, t), -1)] + prev, -u0 if t == 0 else 0, np.inf)  # v >= u_t-u_{t-1}
        span = range(t, min(t + ut, T))
        add([(iu(g, k), 1) for k in span] + [(iv(g, t), -len(span))], 0, np.inf)   # min up time
integrality = np.array([0] * (G * T) + [1] * (2 * G * T))
ub = np.array([units[g][2] for g in range(G) for _ in range(T)] + [1] * (2 * G * T), float)
res = milp(c, constraints=LinearConstraint(np.array(rows), lo, hi), integrality=integrality,
           bounds=Bounds(np.zeros(n), ub), options={"mip_rel_gap": 0})
u = np.array([[round(res.x[iu(g, t)]) for t in range(T)] for g in range(G)])
print("SCUC status", res.status, "cost", round(res.fun, 2))
print("u\n", u)
print("p\n", np.round([[res.x[ip(g, t)] for t in range(T)] for g in range(G)], 2))

def sced(ug):
    """LP with commitment fixed. Returns cost including no-load/start, prices, dispatch."""
    N = G * T
    cost = np.array([units[g][3] for g in range(G) for _ in range(T)], float)
    Aeq = np.zeros((T, N))
    Aub = np.zeros((T, N))
    bub = np.zeros(T)
    for t in range(T):
        for g in range(G):
            Aeq[t, g * T + t] = 1
            Aub[t, g * T + t] = 1                 # sum p <= sum(Pmax*u) - R
            bub[t] += units[g][2] * ug[g][t]
        bub[t] -= R
    bounds = [(units[g][1] * ug[g][t], units[g][2] * ug[g][t]) for g in range(G) for t in range(T)]
    r = linprog(cost, A_ub=Aub, b_ub=bub, A_eq=Aeq, b_eq=load, bounds=bounds, method="highs")
    if r.status != 0:
        return None
    fixed = sum(units[g][4] * ug[g][t] for g in range(G) for t in range(T))
    for g in range(G):
        prev = units[g][6]
        for t in range(T):
            fixed += units[g][5] * max(ug[g][t] - prev, 0)
            prev = ug[g][t]
    return r.fun + fixed, r.eqlin.marginals, r.x.reshape(G, T)

# Independent check: enumerate all 2^9 commitments, respecting min-up time.
best = None
for bits in itertools.product([0, 1], repeat=G * T):
    ug = np.array(bits).reshape(G, T)
    ok = True
    for g in range(G):
        prev, ut = units[g][6], units[g][7]
        for t in range(T):
            if ug[g][t] and not prev and not ug[g][t:min(t + ut, T)].all():
                ok = False
            prev = ug[g][t]
    if ok:
        s = sced(ug)
        if s and (best is None or s[0] < best[0] - 1e-9):
            best = (s[0], ug.copy())
print("enumeration best", round(best[0], 2), "same commitment:", (best[1] == u).all())

total, price, disp = sced(u)
print("SCED prices $/MWh", np.round(price, 2), "dispatch\n", np.round(disp, 2))
for g, (name, _, _, mc, nl, su, u0, _) in enumerate(units):
    rev = (disp[g] * price).sum()
    starts = sum(max(u[g][t] - (u[g][t - 1] if t else u0), 0) for t in range(T))
    cost = (disp[g] * mc).sum() + nl * u[g].sum() + su * starts
    print(f"{name}: revenue {rev:,.0f} as-bid cost {cost:,.0f} make-whole {max(cost - rev, 0):,.0f}")
```

Output:

```text
SCUC status 0 cost 25600.0
u
 [[1 1 1]
 [0 1 1]
 [0 0 0]]
p
 [[260. 300. 240.]
 [  0. 120.  60.]
 [  0.   0.   0.]]
enumeration best 25600.0 same commitment: True
SCED prices $/MWh [20. 35. 20.] dispatch
 [[260. 300. 240.]
 [  0. 120.  60.]
 [  0.   0.   0.]]
G1: revenue 20,500 as-bid cost 17,500 make-whole 0
G2: revenue 5,400 as-bid cost 8,100 make-whole 2,700
G3: revenue 0 as-bid cost 0 make-whole 0
```

By hand: G1 cost is $(260+300+240)\times 20+3\times 500=$ \$17,500. G2 cost is $(120+60)\times 35+2\times 300+1{,}200=$ \$8,100. The sum is \$25,600, matching the solver. G2 is not profitable at the SCED prices, since it earns $120\times 35+60\times 20=$ \$5,400, so it gets a make-whole of **\$2,700**.

6. **Published data.** None of the public price files I opened carries unit-level commitment. SPP communicates Day-Ahead RUC results to participants [SPP Marketplace Protocols 121, 2026-11-03, §4.3.2.3](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip) **[P]**. Whether any ISO publishes commitment, and with what delay, is outside what I checked, so it stays a question for the data-system notes.

7. **Closest Turkish calculation.** The GÖP clearing of [baseline](00-baseline-eptr2.md) section 1, a mixed-integer quadratic program with block and flexible orders. What differs:
   - GÖP maximizes surplus, with the price $p_t$ as a decision variable. SCUC minimizes as-bid cost, and the price is not a variable at all.
   - GÖP has no network, reserves, minimum run times or start costs. Those are hidden inside participants' block orders.
   - GÖP constraint (g) forces acceptance of an in-the-money block. SCUC has no such rule: a unit that is uneconomic at the final price stays on and gets uplift, or is left off.

#### Calculation 2. SCED, security-constrained economic dispatch

1. **What it produces, who pays or receives.** MW base points and reserve assignments for each resource, and the shadow prices that become LMPs. Loads pay and generators receive those prices.

2. **Formula.** SCED is SCUC with the binaries fixed, so it becomes a linear program:

$$
\min_{p,r}\ \sum_{g}\sum_{s}c_{g,s}\,p_{g,s}+\sum_{g}\sum_{a}\rho^{a}_{g}\,r^{a}_{g}-\sum_{a}\sum_{m}V^{a}_{m}\,x^{a}_{m}+\Pi\quad\text{s.t. the constraints above, with }u_{g}\text{ fixed}
$$

$V^{a}_{m}$ is the value of step $m$ on the demand curve for reserve product $a$ (\$/MWh), and $x^{a}_{m}$ the MW cleared on that step. In real time the limits also include ramp from the current output. PJM's rule for the start point of a resource is:

$$
ATM=\min\big(\max(\text{previous dispatch},\ SE-RR^{dn}\times 5),\ SE+RR^{up}\times 5\big)
$$

$ATM$ is the Achievable Target MW, $SE$ the state estimator output in MW, $RR$ the ramp rate in MW/min.

3. **Source.** [PJM Manual 11 Rev. 138, eff. 2026-12-01, §2.5.3.1](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.ashx?la=en) says RT SCED "develop[s] an optimized dispatch using a common computer algorithm utilizing Linear Programming (LP)" **[P]**. [PJM Manual 11 Rev. 138, eff. 2026-12-01, §2.5.3.3](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.ashx?la=en) gives the ATM formula and a target time "eight (8) to ten (10) minutes from the program's execution time rounded up to the nearest five (5) minute segment" **[P]**. [MISO BPM-002 r27, Attachment B §6.1](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip) gives the SCED objective **[P]**.

4. **Across markets.**

| | Real-time engine | Look-ahead | Dispatch or pricing split |
|---|---|---|---|
| PJM | ASO, IT SCED, RT SCED, then LPC | IT SCED 2-hour multi-interval; RT SCED single target time | RT SCED dispatches, LPC prices **[P]** [PJM Manual 11 Rev. 138, eff. 2026-12-01, §2.5, §2.7](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.ashx?la=en) |
| MISO | UDS 5-minute targets | Look-Ahead Commitment | SCED, then SCED-Pricing **[P]** [MISO BPM-002 r27, eff. 2026-09-30, §5, Exhibit 2-1](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip) |
| SPP | RTBM SCED every 5 minutes | Intra-Day RUC | "dispatch solution and pricing solution are executed independent of each other" **[P]** [SPP Marketplace Protocols 121, 2026-11-03, §3.1.1](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip) |
| NYISO | RTC, RTD | Each RTD has 5 time points over 50 to 60 minutes; only the first binds | Passes 1 and 2; pass 3 "reserved for future use" **[P]** [NYISO MST, published 2026-10-29, §17.1.2.1](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) |
| ISO-NE | Unit Dispatch System, then an LMP program | | Prices use State Estimator actuals for the interval **[P]** [ISO-NE Market Rule 1, eff. 2026-11-01, III.2.5, III.2.7A(e)](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf) |
| ERCOT | SCED, co-optimizing energy and reserves since 2025-12-05 | Not read | A separate pricing run only yields the RDPA. **[S]** [Potomac Economics, 2025 ERCOT State of the Market, PDF p. 160](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf); **[P]** [Nodal Protocols, Section 6](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx), §6.5.7.3.1(2)(o) and (p), section from p. 6-78 |

5. **Worked example.** E01 above gives the SCED prices \$20, \$35 and \$20. Those are `eqlin.marginals` from the LP with commitment fixed. E02 below adds the network.

6. **Published data.** Base points are private. System-wide marginal value appears in `sced_system_lambda` at ERCOT (`NP6-322-CD`) **[P]** — [ERCOT public API spec](https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json), and as the energy component elsewhere.

7. **Closest Turkish calculation.** The Art. 109 SMF lookup of [baseline](00-baseline-eptr2.md) section 2. TEİAŞ walks a stack to the net volume NTH and reads a price, hourly. SCED solves an LP every 5 minutes. I show below that on one bus they give the same number, and they differ once a network or a time-coupling constraint binds.

#### Sequence of runs

| ISO | Day-ahead close | Day-ahead results | Reliability recommitment | Real time | Evidence |
|---|---|---|---|---|---|
| PJM | **11:00** | Before 13:30 | Offers reopen to 14:15, then the RAC run. Three intraday runs at 09:00, 14:15 and 18:00, aligned to gas cycles | ASO 30 minutes, IT SCED, RT SCED and LPC every 5 minutes | **[P]** [PJM Manual 11 Rev. 138, eff. 2026-12-01, §2.3.1, §2.5.4](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.ashx?la=en) |
| MISO | 10:30 EPT | 13:30 ex-ante, by 16:30 ex-post | Rebid 13:30 to 14:30, Post-DA RAC by 18:00, Intra-Day RAC after | Market closes 30 minutes before the hour. UDS every 5 minutes, setpoints about every 4 seconds | **[P]** [MISO BPM-002 r27, eff. 2026-09-30, Exhibit 2-1](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip) |
| SPP | 09:30 CPT | By 13:00 CPT | Day-Ahead RUC starts at 13:45 CPT or 45 minutes after the day-ahead results, whichever is later (corrected 2026-12-28). Intra-Day RUC at least every 4 hours, short-term RUC every 15 minutes as conditions require | RTBM every 5 minutes | **[P]** [SPP Marketplace Protocols 121, 2026-11-03, §4.3.1, §4.3.2, §4.4.1](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip) |
| NYISO | 05:00 | 11:00 | RTC evaluates in 15-minute steps | RTD every 5 minutes | **[P]** [NYISO MST, published 2026-10-29, §4.2, §4.4.2, §17.1.2](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) |
| ISO-NE | 10:30 | By 13:30 | Re-Offer Period, then reserve adequacy runs | 5-minute Unit Dispatch System | **[P]** [ISO-NE Market Rule 1, eff. 2026-11-01, III.1.10.1A, III.1.10.8, III.1.10.9, III.2.5](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf) |
| ERCOT | 10:00 Central | No later than 13:30 Central | DRUC and HRUC exist | SCED | **[P]** times, [Nodal Protocols, Section 4](https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx), §4.5.1(1), p. 4-85, §4.5.2(1), (2), p. 4-90; **[S]** [Potomac Economics, 2025 ERCOT State of the Market, PDF p. 8-9, 74](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf) |
| CAISO | Not read | Not read | Not read | Market names only: DAM, HASP, RTPD, RTM | **[S]** [gridstatus caiso.py](https://github.com/gridstatus/gridstatus/blob/main/gridstatus/caiso/caiso.py) |

`[baseline]` timing to compare: GÖP orders by 12:30, final PTF at 14:00, KGÜP and DGP offers by 15:30, GİP to 1 hour before delivery **[P]** — [baseline](00-baseline-eptr2.md).

### Inferences

- **The US day-ahead close is earlier than Turkey's,** and the gap to the first dispatch is longer. The reason is that the ISO has to run a commitment and then a reliability recheck, which a self-scheduling market does not.
- **PJM's 11:00 close is a trap for anyone relying on older material.** The M11 revision log records a change to §2.3.1 in Rev. 131 of 2024-06-27 under the EGCSTF package, which may be when it moved. I did not open the older revision.

### Gaps

- **ERCOT and CAISO run times.** The day-ahead times were read on 2026-12-28: ERCOT 10:00 and 13:30 Central (table above), CAISO 10:00 and 13:00 Pacific ([Appendix A](https://www.caiso.com/documents/appendix-a-master-definition-supplement-as-of-may-29-2026.pdf), "Market Close", PDF p. 128) **[P]**. From memory only **[U]**: ERCOT's DRUC near 14:30 and HRUC hourly; CAISO's order of MPM, IFM and RUC day-ahead, then HASP hourly, a 15-minute market and a 5-minute dispatch. Verify those before use.
- **ISO-NE's reserve adequacy timing** was not traced beyond the Re-Offer Period.
- **NYISO's RTC cycle time:** the tariff text I read implies 15-minute steps, but I did not find its exact run frequency.

## How does LMP split into energy, congestion and loss components?

### Takeaway

An LMP is the change in total system cost from serving 1 MW more at a bus, so it is a dual variable and not an offer. The split is $LMP_i=\lambda+\lambda(DF_i-1)-\sum_k S_{i,k}\mu_k$. Only the sum is physical: moving the reference changes the energy and congestion components but never the LMP, and my three-bus LP shows this exactly. A node can price above every offer in the market, as bus 3 does at \$60 with offers of \$20 and \$40.

### Cited Findings

Foundations **[S, bibliographic metadata only; I did not read the texts]**: [Schweppe, Caramanis, Tabors and Bohn, Spot Pricing of Electricity, 1988](https://doi.org/10.1007/978-1-4613-1683-1); [Hogan, Contract networks for electric power transmission, J. Regulatory Economics 4, 1992](https://doi.org/10.1007/BF00133621); [Litvinov et al., Marginal Loss Modeling in LMP Calculation, IEEE TPWRS 19, 2004](https://doi.org/10.1109/TPWRS.2004.825894).

#### Calculation 3. LMP from dual variables, with congestion

1. **What it produces, who pays or receives.** One price per bus per interval. Loads pay it on withdrawals, generators receive it on injections, and virtual and bilateral positions settle on differences of it.

2. **Formula, derived.** Start from the lossless ISO form. Generators $g_i$, loads $d_i$, shift factors $S_{i,k}$ (MW on constraint $k$ per MW injected at $i$ and withdrawn at the reference), limits $F_k$:

$$
C^{*}(d)=\min_{g}\ \sum_i c_i g_i\quad\text{s.t.}\quad\sum_i g_i=\sum_i d_i\ \ (\lambda),\qquad\sum_i S_{i,k}(g_i-d_i)\le F_k\ \ (\mu_k\ge 0),\qquad 0\le g_i\le\bar g_i
$$

The Lagrangian is:

$$
\mathcal{L}=\sum_i c_i g_i+\lambda\Big(\sum_i d_i-\sum_i g_i\Big)+\sum_k\mu_k\Big(\sum_i S_{i,k}(g_i-d_i)-F_k\Big)+\dots
$$

The envelope theorem gives the price at bus $i$ as the partial derivative with respect to $d_i$:

$$
LMP_i=\frac{\partial C^{*}}{\partial d_i}=\lambda-\sum_k S_{i,k}\,\mu_k
$$

So the energy component is $\lambda$ and the congestion component is $MCC_i=-\sum_k S_{i,k}\mu_k$. A generator at bus $i$ that is marginal satisfies $c_i=LMP_i$. With $n$ binding constraints you need $n+1$ marginal resources, and those $n+1$ equations are how you solve the duals by hand. PJM states the same counting rule for its solver: "If the number of Marginal resources is less than N+1 (N is the number of binding or violated constraint(s))" [PJM Manual 11 Rev. 138, eff. 2026-12-01, §2.5.3.2](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.ashx?la=en) **[P]**.

Changing the reference from a bus to a weighted set $w$ shifts every factor by the same amount, per constraint:

$$
S^{(w)}_{i,k}=S^{(r)}_{i,k}-\sum_j w_j S^{(r)}_{j,k},\qquad\lambda^{(w)}=\sum_j w_j\,LMP_j
$$

3. **Source.**
   - MISO's equations, verbatim: "(5-1) LMPi = MECr + MLCi + MCCi", "(5-2) LMPr = MECr", "(5-3) MLCr = 0", "(5-4) MCCr = 0", with MCC built from $-\sum Sens_{ik}\,\mu_k$ plus reserve-procurement terms (5-7), and MEC from (5-9), $MEC_r=\sum_i(Demand_i\,LMP_i)/\sum_i Demand_i$ [MISO BPM-002 r27, eff. 2026-09-30, §5.1.1](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip) **[P]**.
   - NYISO, verbatim: $\gamma_i=\lambda_R+\gamma_{Li}+\gamma_{Ci}$, $\gamma_{Li}=(DF_i-1)\lambda_R$, $DF_i=1-\partial L/\partial P_i$, $\gamma_{Ci}=-\sum_{k\in K}GF_{ik}\mu_k$ [NYISO MST, published 2026-10-29, §17.1.1, eff. 2026-09-16](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) **[P]**.
   - SPP: "LMPi = MECb + MLCi + MCCi", $MLC_i=-MLSF_i\times MEC_b$, $MCC_i=-\sum_k Sens_{ik}\times SP_k$ [SPP Marketplace Protocols 121, 2026-11-03, §4.5.3.1](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip) **[P]**.
   - PJM's definitions, in words: the Congestion Price is "the effect on transmission congestion costs (whether positive or negative)" and the Loss Price the same for losses [PJM Operating Agreement Sch. 1, §2.5(c)](https://www.pjm.com/directory/merged-tariffs/oa.pdf) **[P]**. PJM's formula itself is in neither M11 nor the OA.
   - ISO-NE, in words: "the sum of: (1) the price at which the Market Participant has offered ... (2) the effect on Congestion Costs ... (5) the effect on transmission losses" [ISO-NE Market Rule 1, eff. 2026-11-01, III.2.5(a)](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf) **[P]**.

4. **Across markets: reference and sign.**

| ISO | Published identity | Reference | Congestion sign | Evidence |
|---|---|---|---|---|
| PJM | `total_lmp = system_energy_price + congestion_price + marginal_loss_price` | Load-weighted reference bus. "not a fixed location but varies with the distribution of load" | Component adds to LMP | **[S]** [Monitoring Analytics, 2025 PJM SOM, Section 11](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec11.pdf); field names [gridstatus pjm.py](https://github.com/gridstatus/gridstatus/blob/main/gridstatus/pjm.py) |
| MISO | LMP = MEC + MCC + MLC | "fixed market Load distributed Reference Bus". Day-ahead weights are fixed demand bids, real-time weights the short-term forecast | Component adds; $MCC_i=-\sum Sens_{ik}\mu_k$ | **[P]** [MISO BPM-002 r27, eff. 2026-09-30, §5.1.1](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip); **[L]** below |
| SPP | LMP = MEC + MLC + MCC, MEC by Balancing Authority Area | "the applicable network Distributed Load Bus" | Component adds | **[P]** [SPP Marketplace Protocols 121, 2026-11-03, §4.5.3.1](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip) |
| NYISO | Tariff: $\gamma_i=\lambda_R+\gamma_{Li}+\gamma_{Ci}$ | **A fixed bus:** "The NYPA Marcy 345 kV transmission substation is designated as the Reference Bus" | **Posted congestion has the opposite sign.** LBMP = energy + loss − posted congestion | Tariff **[P]** [NYISO MST, published 2026-10-29, §2.18, §17.1.1](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf). Posted sign, updated 2026-12-28: **[P]** [NYISO LBMP deck, pp. 8 and 32](https://www.nyiso.com/documents/20142/3037451/3-LMBP.pdf/f7682e03-e921-eaab-09bf-690524b5ade6), read from another network; **[L]** [EIA copy of the real-time zone prices](https://www.eia.gov/electricity/wholesalemarkets/csv/nyiso_lmp_rt_5min_zones_2025Q1.csv), 37,327 of 37,327 intervals |
| ISO-NE | LMP = Energy + Congestion + Marginal Loss | Energy Component is one number across all 1,207 locations in each hour **[L]**. The definition sits in Section I, which I could not open | Component adds | **[L]** below |
| ERCOT | LMP only. `LMPs by Resource Nodes` has `SCEDTimestamp`, `settlementPoint`, `LMP` and no component fields | Not read | Not published in that report | **[P]** [ERCOT public API spec](https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json) |
| CAISO | LMP = MCE + MCC + MCL + MGHG | Not read | Not read | **[S]** [gridstatus caiso.py](https://github.com/gridstatus/gridstatus/blob/main/gridstatus/caiso/caiso.py) |

MISO computes the identity in a different order in each market: day-ahead the LMP is the shadow price and MCC is the residual, $MCC_i=LMP_i-MEC_r-MLC_i$ (5-10); real-time MEC is the shadow price and LMP is the sum (5-11) [MISO BPM-002 r27, eff. 2026-09-30, §5.1.1.5](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip) **[P]**. Published numbers are the same either way.

5. **Worked example, illustrative.** Triangle of three equal reactances. Gen A at bus 1, \$20, 500 MW. Gen B at bus 2, \$40, 300 MW. Load 100 MW at bus 2 and 300 MW at bus 3. Line 1-3 limited to 200 MW.

By hand:
   1. In a triangle of equal reactances, a MW from bus 1 to bus 3 goes 2/3 on the direct line and 1/3 around. So $F_{13}=\tfrac{2}{3}P_1+\tfrac{1}{3}P_2$.
   2. Set $F_{13}=200$ and $g_A+g_B=400$, with $P_1=g_A$ and $P_2=g_B-100$. Then $\tfrac{1}{3}g_A+100=200$, so $g_A=300$ and $g_B=100$.
   3. Both units are partly loaded, so both are marginal: $20=\lambda-\tfrac{2}{3}\mu$ and $40=\lambda-\tfrac{1}{3}\mu$.
   4. Subtract: $\tfrac{1}{3}\mu=20$, so $\mu=60$ and $\lambda=60$. That gives **LMP = \$20, \$40, \$60**.

Bus 3 pays \$60 although no unit offers above \$40. Serving 1 MW more there means raising B by 2 MW and cutting A by 1 MW to hold the line at its limit: $2\times 40-20=60$.

The code solves it two independent ways: the nodal $B\theta$ form, where the bus balance duals are LMPs, and the shift-factor form an ISO uses, where LMP is rebuilt from $\lambda$, $S$ and $\mu$. It asserts they agree.

```python
# E02: three-bus DC-OPF. LMPs from nodal duals, then rebuilt from shift factors and shadow price.
import numpy as np
from scipy.optimize import linprog

lines = [(0, 1, 0.1, 9999), (0, 2, 0.1, 200), (1, 2, 0.1, 9999)]  # from, to, x (pu), limit MW
gens = [(0, 20.0, 500), (1, 40.0, 300)]                           # bus, $/MWh, Pmax
load = np.array([0.0, 100.0, 300.0])
nb, nl, ng = 3, len(lines), len(gens)
c = np.array([g[1] for g in gens])

# Form A, the textbook nodal form: variables are g and theta. Dual of bus balance = LMP.
b = np.array([1 / l[2] for l in lines])
A = np.zeros((nl, nb))
for k, (i, j, *_ ) in enumerate(lines):
    A[k, i], A[k, j] = 1, -1
Bf = np.diag(b) @ A           # flow = Bf * theta
Bbus = A.T @ Bf               # net injection = Bbus * theta
Aeq = np.zeros((nb + 1, ng + nb))
for k, (bus, *_ ) in enumerate(gens):
    Aeq[bus, k] = 1
Aeq[:nb, ng:] = -Bbus         # g - Bbus*theta = load
Aeq[nb, ng + 2] = 1           # theta_3 = 0 (angle reference only)
beq = np.r_[load, 0]
lim = np.array([l[3] for l in lines])
Aub = np.vstack([np.c_[np.zeros((nl, ng)), Bf], np.c_[np.zeros((nl, ng)), -Bf]])
bub = np.r_[lim, lim]
cost = np.r_[c, np.zeros(nb)]
bounds = [(0, g[2]) for g in gens] + [(None, None)] * nb
r = linprog(cost, A_ub=Aub, b_ub=bub, A_eq=Aeq, b_eq=beq, bounds=bounds, method="highs")
lmp_nodal = r.eqlin.marginals[:nb]
print("Form A status", r.status, "cost", r.fun, "g", r.x[:ng])
print("flows", np.round(Bf @ r.x[ng:], 3))
print("LMP from nodal duals", np.round(lmp_nodal, 4))
print("line duals (<=0 in scipy)", np.round(r.ineqlin.marginals, 4))

# Form B, the ISO form: one energy balance plus shift-factor flow limits.
def ptdf(weights):
    """Shift factors for injection at bus i and withdrawal spread by `weights`."""
    keep = [0, 1]
    X = np.zeros((nb, nb))
    X[np.ix_(keep, keep)] = np.linalg.inv(Bbus[np.ix_(keep, keep)])
    H = Bf @ X                                   # slack at bus 3
    return H - (H @ weights)[:, None]            # move the withdrawal to `weights`

def solve_sf(weights):
    H = ptdf(weights)
    Ag = np.zeros((nb, ng))
    for k, (bus, *_ ) in enumerate(gens):
        Ag[bus, k] = 1
    aub = np.vstack([H @ Ag, -H @ Ag])
    bu = np.r_[lim + H @ load, lim - H @ load]
    res = linprog(c, A_ub=aub, b_ub=bu, A_eq=np.ones((1, ng)), b_eq=[load.sum()],
                  bounds=[(0, g[2]) for g in gens], method="highs")
    lam = res.eqlin.marginals[0]
    mu = -(res.ineqlin.marginals[:nl] - res.ineqlin.marginals[nl:])  # mu>0 = upper limit binds
    mcc = -H.T @ mu
    return lam, mu, H, mcc, lam + mcc, res

w3 = np.array([0, 0, 1.0])
w1 = np.array([1.0, 0, 0])
wd = load / load.sum()
for name, w in [("reference bus 3", w3), ("reference bus 1", w1), ("load-weighted", wd)]:
    lam, mu, H, mcc, lmp, res = solve_sf(w)
    print(f"{name:16s} MEC={lam:7.3f} MCC={np.round(mcc, 3)} LMP={np.round(lmp, 3)}")
    print(f"{'':16s} SF on line 1-3 = {np.round(H[1], 4)}  mu={mu[1]:.3f}")

lam, mu, H, mcc, lmp, res = solve_sf(w3)
g = res.x
pay = load @ lmp
recv = lmp[0] * g[0] + lmp[1] * g[1]
print("load pays", pay, "gens receive", recv, "surplus", pay - recv, "mu*limit", mu[1] * 200)
assert np.allclose(lmp, lmp_nodal), "two formulations disagree"
print("Hand check: LMP3 = 2*LMP2 - LMP1 =", 2 * lmp[1] - lmp[0])
```

Output:

```text
Form A status 0 cost 10000.0 g [300. 100.]
flows [100. 200. 100.]
LMP from nodal duals [20. 40. 60.]
line duals (<=0 in scipy) [ -0. -60.  -0.  -0.  -0.  -0.]
reference bus 3  MEC= 60.000 MCC=[-40. -20.   0.] LMP=[20. 40. 60.]
                 SF on line 1-3 = [0.6667 0.3333 0.    ]  mu=60.000
reference bus 1  MEC= 20.000 MCC=[ 0. 20. 40.] LMP=[20. 40. 60.]
                 SF on line 1-3 = [ 0.     -0.3333 -0.6667]  mu=60.000
load-weighted    MEC= 55.000 MCC=[-35. -15.   5.] LMP=[20. 40. 60.]
                 SF on line 1-3 = [ 0.5833  0.25   -0.0833]  mu=60.000
load pays 22000.0 gens receive 9999.999999999998 surplus 12000.000000000002 mu*limit 12000.0
Hand check: LMP3 = 2*LMP2 - LMP1 = 60.0
```

The result in one table:

| Reference | Energy component | MCC bus 1 | MCC bus 2 | MCC bus 3 | LMP |
|---|---:|---:|---:|---:|---|
| Bus 3 | 60 | −40 | −20 | 0 | 20, 40, 60 |
| Bus 1 | 20 | 0 | +20 | +40 | 20, 40, 60 |
| Load-weighted (0.25, 0.75) | 55 | −35 | −15 | +5 | 20, 40, 60 |

Live confirmation of the identity **[L]**, using MISO and ISO-NE files fetched today (E13):

```python
# E13: read-only live checks against published files. No account, no key. Run 2026-11-01.
import csv
import io
import statistics as st
import urllib.request

UA = "Mozilla/5.0 (research notes; read-only)"
def get(u):
    return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA}), timeout=90).read()

# ISO-NE day-ahead: is the energy component one number per hour, and do the parts add up?
u = "https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261102.csv"
rows = [r for r in csv.reader(io.StringIO(get(u).decode())) if r and r[0] == "D"]
by_hour = {}
err = 0.0
for r in rows:
    p, e, c, l = map(float, r[6:10])
    by_hour.setdefault(r[2], set()).add(e)
    err = max(err, abs(p - e - c - l))
print("ISO-NE DA rows", len(rows), "locations", len({r[3] for r in rows}))
print("  distinct energy components per hour:", sorted({len(v) for v in by_hour.values()}), " max |LMP-E-C-L|", round(err, 4))
hub = [r for r in rows if r[4] == ".H.INTERNAL_HUB" and r[2] == "18"][0]
print("  .H.INTERNAL_HUB HE18:", hub[6:10])

# ISO-NE real time: is the hourly price the mean of the twelve 5-minute prices?
day = "20261015"
u = f"https://www.iso-ne.com/static-transform/csv/histRpts/rt-lmp/lmp_rt_final_{day}.csv"
hr = {r[3]: float(r[6]) for r in csv.reader(io.StringIO(get(u).decode())) if r and r[0] == "D" and r[2] == "18"}
u = f"https://www.iso-ne.com/static-transform/csv/histRpts/5min-rt-prelim/lmp_5min_{day}_17-18.csv"
five = {}
for r in csv.reader(io.StringIO(get(u).decode())):
    if r and r[0] == "D":
        five.setdefault(r[1], []).append(float(r[6]))
gaps = [abs(st.mean(v) - hr[k]) for k, v in five.items() if k in hr and len(v) == 12]
print("ISO-NE RT HE18", day, "hub 5-min mean", round(st.mean(five["4000"]), 4), "hourly final", hr["4000"])
print("  locations", len(gaps), "mean gap", round(st.mean(gaps), 4), "share within 1 cent", round(sum(g <= 0.0101 for g in gaps) / len(gaps), 3))

# MISO day-ahead: back out MEC, and compare ex-ante with ex-post.
def miso(kind):
    L = get(f"https://docs.misoenergy.org/marketreports/20261101_da_{kind}_lmp.csv").decode().splitlines()
    return {(r[0], r[2]): [float(x) for x in r[3:27]] for r in csv.reader(L[5:]) if len(r) >= 27 and r[3]}
post, ante = miso("expost"), miso("exante")
nodes = sorted({k[0] for k in post})
mec = {round(post[(n, "LMP")][17] - post[(n, "MCC")][17] - post[(n, "MLC")][17], 2) for n in nodes}
print("MISO DA ex-post nodes", len(nodes), "implied MEC at HE18:", mec)
gap = [abs(post[(n, "LMP")][h] - ante[(n, "LMP")][h]) for n in nodes for h in range(24)]
print("  ex-post vs ex-ante: mean abs gap", round(st.mean(gap), 3), "max", round(max(gap), 2), "share differing", round(sum(g > 0.005 for g in gap) / len(gap), 3))
print("  INDIANA.HUB HE18 ante", ante[("INDIANA.HUB", "LMP")][17], "post", post[("INDIANA.HUB", "LMP")][17],
      "MCC", post[("INDIANA.HUB", "MCC")][17], "MLC", post[("INDIANA.HUB", "MLC")][17])
neg = [x for n in nodes for x in post[(n, "LMP")] if x < 0]
print("  negative node-hours", len(neg), "lowest LMP", min(neg))
```

Output:

```text
ISO-NE DA rows 28968 locations 1207
  distinct energy components per hour: [1]  max |LMP-E-C-L| 0.0
  .H.INTERNAL_HUB HE18: ['68.48', '67.85', '0.01', '0.62']
ISO-NE RT HE18 20261015 hub 5-min mean 86.1692 hourly final 86.17
  locations 1207 mean gap 0.004 share within 1 cent 0.999
MISO DA ex-post nodes 2628 implied MEC at HE18: {60.74}
  ex-post vs ex-ante: mean abs gap 0.045 max 2.53 share differing 0.634
  INDIANA.HUB HE18 ante 68.27 post 68.36 MCC 5.72 MLC 1.9
  negative node-hours 193 lowest LMP -22.09
```

6. **Published data.**

| ISO | Report | Fields |
|---|---|---|
| ISO-NE | `WW_DALMP_ISO_YYYYMMDD.csv`, `lmp_rt_final_YYYYMMDD.csv`, `lmp_rt_prelim_...`, `lmp_5min_YYYYMMDD_HH-HH.csv` | `Locational Marginal Price`, `Energy Component`, `Congestion Component`, `Marginal Loss Component` **[L]** |
| MISO | `YYYYMMDD_da_expost_lmp.csv`, `YYYYMMDD_da_exante_lmp.csv`, `..._rt_lmp_final.csv` | Rows `Node, Type, Value`, then `HE 1` to `HE 24`, where `Value` is `LMP`, `MCC` or `MLC`. MEC is not a row: take LMP − MCC − MLC **[L]** |
| PJM | Data Miner 2 `da_hrl_lmps`, `rt_hrl_lmps`, `rt_fivemin_hrl_lmps`, `rt_unverified_fivemin_lmps` | `total_lmp_da`, `system_energy_price_da`, `congestion_price_da`, `marginal_loss_price_da` and `_rt` **[S]** [gridstatus pjm.py](https://github.com/gridstatus/gridstatus/blob/main/gridstatus/pjm.py). The API needs a key, so I did not call it |
| SPP | `DA-LMP-SL-*.csv`, `RTBM-LMP-SL-*.csv`, by bus `RTBM-LMP-B-*` | `LMP`, `MLC`, `MCC`, `MEC` **[S]** [gridstatus spp.py](https://github.com/gridstatus/gridstatus/blob/main/gridstatus/spp.py). Portal timed out |
| NYISO | `damlbmp`, `realtime` CSV | `LBMP ($/MWHr)`, `Marginal Cost Losses ($/MWHr)`, `Marginal Cost Congestion ($/MWHr)` **[S]** [gridstatus nyiso.py](https://github.com/gridstatus/gridstatus/blob/main/gridstatus/nyiso.py) |
| ERCOT | `NP6-788-CD` LMPs, `NP6-787-CD` by bus, `NP4-183-CD` DAM hourly, `NP6-86-CD` shadow prices | `LMP`, `SCEDTimestamp`, `shadowPrice`, `constraintName`, `busName` **[P]** [ERCOT public API spec](https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json) |
| CAISO | OASIS `PRC_LMP`, `PRC_RTPD_LMP`, `PRC_INTVL_LMP`, `PRC_HASP_LMP` | Components `MCE`, `MCC`, `MCL`, `MGHG` **[S]** [gridstatus caiso.py](https://github.com/gridstatus/gridstatus/blob/main/gridstatus/caiso/caiso.py) |

7. **Closest Turkish calculation.** PTF ([baseline](00-baseline-eptr2.md) section 1). What differs:
   - PTF has one value for all buses, because it has no $S_{i,k}$ term. It is the same as the case $\mu=0$, where every LMP equals $\lambda$.
   - The rulebook still carries a bidding-zone index: a single provisional KPTF is computed ignoring inter-zone limits, and if flows do not fit, zone prices are set **[P]** — [baseline](00-baseline-eptr2.md). So a zonal split exists on paper, which is the nearest Turkish analogue of congestion components.
   - PTF is a primal variable that must satisfy rules (g) and (h), while LMP is a dual that needs no acceptance rule.

#### Calculation 4. Marginal losses and the loss surplus

1. **What it produces, who pays or receives.** The loss component of each LMP, and a surplus, because charging every MW at the marginal rate collects about twice the actual cost of quadratic losses. That surplus is returned. In PJM it goes to load and exports **[P]**. NYISO's tariff is plain about it: "This over collection is termed residual loss payments" **[P]**.

2. **Formula.** Add losses $L(P)$ to the energy balance: $\sum_i g_i-\sum_i d_i-L(g-d)=0$. Differentiating gives, with the same steps as before:

$$
LMP_i=\lambda\Big(1-\frac{\partial L}{\partial P_i}\Big)-\sum_k S_{i,k}\mu_k=\lambda\,DF_i-\sum_k S_{i,k}\mu_k
$$

where $LF_i=\partial L/\partial P_i$ is the marginal loss factor for an injection at $i$ with withdrawal at the reference, and $DF_i=1-LF_i$ the delivery factor. For line losses $L=\sum_k r_k f_k^2$ with $f_k=\sum_i S_{i,k}P_i$:

$$
LF_i=\sum_k 2\,r_k f_k S_{i,k},\qquad\sum_i LF_i\,P_i=2L
$$

So the surplus is $\sum_i LMP_i(d_i-g_i)=\lambda L$ when nothing binds. In MISO's form, relative to the distributed reference:

$$
MLC_i=-MLSF_i\times MEC_r,\qquad MLSF_i=\frac{\partial\,\text{Loss}}{\partial P_i}
$$

Units: $r_k$ in MW per MW², $f_k$ and $P_i$ in MW, $LF_i$ dimensionless, $\lambda$ in \$/MWh.

3. **Source.** [MISO BPM-002 r27, eff. 2026-09-30, §5.1.1.1, eq. 5-5, 5-6](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip) **[P]**. [NYISO MST, published 2026-10-29, §17.1.1](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) for $DF_i$ **[P]**. [SPP Marketplace Protocols 121, 2026-11-03, §4.5.3.1.1](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip) **[P]**. PJM refund: "The total amount of both day-ahead and balancing hourly transmission losses charges ... is allocated among the PJM market participants in proportion to their real-time load (de-rated for transmission losses) plus their real-time PJM exports" [PJM Manual 28 Rev. 105, eff. 2026-12-01, §9.4](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.ashx?la=en) **[P]**. NYISO: "The accounting for losses at the margin may result in the collection of more revenue than is required to compensate Generators and Aggregations for the Energy they produced to supply the actual losses" [NYISO MST, published 2026-10-29, §17.2.1.2](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) **[P]**. The factor-of-2 result is the standard one in [Litvinov et al., 2004](https://doi.org/10.1109/TPWRS.2004.825894) **[S, metadata only]**; here I derive and check it numerically.

4. **Across markets.** PJM, MISO, SPP, NYISO and ISO-NE all publish a loss component **[P, L]**. NYISO anchors losses at Marcy, while the others use distributed load. MISO states the convention that "The industry convention is to ignore the effect of losses in the determination of Sensik" [MISO BPM-002 r27, eff. 2026-09-30, §5.1.1.2](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip) **[P]**. ERCOT's LMP reports carry no loss field **[P]** [ERCOT public API spec](https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json), and the IMM report I read does not describe marginal losses at all. That ERCOT excludes marginal losses from LMP is my recollection **[U]**.

5. **Worked example, illustrative.** The E02 network with $r=5\times 10^{-5}$ per MW on each line. Each LP linearizes losses around the last solution, and the loop repeats until the dispatch stops moving.

```python
# E03: marginal losses by successive linear programming on the E02 network.
import numpy as np
from scipy.optimize import linprog

x = 0.1
H = np.array([[1/3, -1/3, 0.0],   # line 1-2  (slack: bus 3)
              [2/3, 1/3, 0.0],    # line 1-3
              [1/3, 2/3, 0.0]])   # line 2-3
r = np.array([5e-5, 5e-5, 5e-5])  # loss coefficient: L_k = r_k * f_k^2, MW per MW^2
load = np.array([0.0, 100.0, 300.0])
c = np.array([20.0, 40.0])        # gen A at bus 1, gen B at bus 2
Pmax = np.array([500.0, 300.0])
gbus = [0, 1]

def run(limit13=None, verbose=True):
    g = np.array([400.0, 0.0])
    for it in range(50):
        P = -load.copy()
        for k, b in enumerate(gbus):
            P[b] += g[k]
        f = H @ P
        L = (r * f**2).sum()
        LF = 2 * (r * f) @ H          # dL/dP_i for injection at i, withdrawal at bus 3
        DF = 1 - LF
        rhs = DF @ load + L - LF @ P  # linearised balance: sum DF_i*g_i = rhs
        aeq = np.array([[DF[b] for b in gbus]])
        kw = dict(A_eq=aeq, b_eq=[rhs], bounds=[(0, Pmax[0]), (0, Pmax[1])], method="highs")
        if limit13:
            a = H[1, gbus][None, :]
            kw.update(A_ub=a, b_ub=[limit13 + H[1] @ load])
        res = linprog(c, **kw)
        if np.abs(res.x - g).max() < 1e-9:
            break
        g = res.x
    lam = res.eqlin.marginals[0] * 1.0
    mu = -res.ineqlin.marginals[0] if limit13 else 0.0
    lmp = lam * DF - mu * H[1]
    return dict(it=it, g=g, f=f, L=L, LF=LF, DF=DF, lam=lam, mu=mu, lmp=lmp, P=P)

s = run()
print("iterations", s["it"], "g", np.round(s["g"], 3), "flows", np.round(s["f"], 3), "loss MW", round(s["L"], 4))
print("LF", np.round(s["LF"], 5), "DF", np.round(s["DF"], 5))
print("lambda at bus 3", round(s["lam"], 4), "LMP", np.round(s["lmp"], 4))
w = load / load.sum()
mec = w @ s["lmp"]
mlc = s["lmp"] - mec
mlsf = -mlc / mec
print("Load-weighted MEC", round(mec, 4), "MLC", np.round(mlc, 4), "MLSF", np.round(mlsf, 5))
print("Check MISO (5-5): -MLSF*MEC =", np.round(-mlsf * mec, 4))
pay = load @ s["lmp"]
gen_pay = s["lmp"][0] * s["g"][0] + s["lmp"][1] * s["g"][1]
print("load pays", round(pay, 2), "gens paid", round(gen_pay, 2), "loss surplus", round(pay - gen_pay, 2))
print("lambda*L =", round(s["lam"] * s["L"], 2), " sum(LF_i*P_i) =", round(s["LF"] @ s["P"], 3), " 2L =", round(2 * s["L"], 3))

t = run(limit13=200)
print("\nWith line 1-3 limit 200: g", np.round(t["g"], 3), "flows", np.round(t["f"], 3), "loss", round(t["L"], 4))
print("lambda", round(t["lam"], 4), "mu", round(t["mu"], 4), "LMP", np.round(t["lmp"], 4))
print("energy+loss", np.round(t["lam"] * t["DF"], 4), "congestion", np.round(-t["mu"] * H[1], 4))
print("gen marginal check: LMP1 - 20 =", round(t["lmp"][0] - 20, 6), " LMP2 - 40 =", round(t["lmp"][1] - 40, 6))
```

Output:

```text
iterations 2 g [404.438   0.   ] flows [168.146 236.292  68.146] loss MW 4.4375
LF [0.02363 0.00681 0.     ] DF [0.97637 0.99319 1.     ]
lambda at bus 3 20.484 LMP [20.     20.3444 20.484 ]
Load-weighted MEC 20.4491 MLC [-0.4491 -0.1047  0.0349] MLSF [ 0.02196  0.00512 -0.00171]
Check MISO (5-5): -MLSF*MEC = [-0.4491 -0.1047  0.0349]
load pays 8179.65 gens paid 8088.75 loss surplus 90.9
lambda*L = 90.9  sum(LF_i*P_i) = 8.875  2L = 8.875

With line 1-3 limit 200: g [296.999 106.002] flows [ 96.999 200.    103.001] loss 3.0009
lambda 60.036 mu 58.253 LMP [20.    40.    60.036]
energy+loss [58.8353 59.4177 60.036 ] congestion [-38.8353 -19.4177  -0.    ]
gen marginal check: LMP1 - 20 = 0.0  LMP2 - 40 = 0.0
```

Reading the first case by hand: A serves all 400 MW plus 4.44 MW of losses. Gen A is marginal at \$20 and $DF_1=0.97637$, so $\lambda=20/0.97637=$ \$20.484 at bus 3. Bus 2 is $20.484\times 0.99319=$ \$20.344. The load-weighted reference is $0.25\times 20.344+0.75\times 20.484=$ \$20.449, which is what MISO would call MEC. The surplus is \$90.90, which equals $\lambda L=20.484\times 4.4375$, as the formula predicts.

6. **Published data.** Same files as Calculation 3: `Marginal Loss Component`, `MLC`, `marginal_loss_price_da`, `Marginal Cost Losses`, `MCL`.

7. **Closest Turkish calculation.** İSKK (`iskk`, published M+1, row r92) in [baseline](00-baseline-eptr2.md). Turkey treats losses as a quantity adjustment in settlement, the same factor for everyone in an hour, with no price signal by location. US markets put the signal in the price. I did not work through the İSKK equation, as the baseline also records it as a gap.

#### Calculation 5. Congestion surplus and two-settlement dollars

1. **What it produces, who pays or receives.** Day-ahead positions settle at the DA LMP. Differences between real time and day-ahead settle at the RT LMP. Because loads pay more than generators receive when a constraint binds, a congestion surplus equal to $\sum_k\mu_k F_k$ arises, and it funds FTRs.

2. **Formula.**

$$
\text{Surplus}=\sum_i LMP_i(d_i-g_i)=\sum_k\mu_k F_k
$$

$$
\text{DA charge}=q^{DA}\times LMP^{DA},\qquad\text{Balancing charge}=\sum_{y=1}^{12}\big(q^{RT}_y-q^{DA}\big)\times LMP^{RT}_y\div 12
$$

$q$ in MW, each of the 12 intervals is 5 minutes, so the division by 12 converts \$/MWh and MW into \$ for 5 minutes.

3. **Source.** PJM's balancing form: "Balancing Spot Market Energy Charge = [ (Five minute Real − time withdrawals – Five minute Day − ahead scheduled withdrawals ) * (Five minute Real − time System Energy Price) ÷ 12 ]" minus the matching injection term, and congestion and losses are charged separately on the same pattern [PJM Manual 28 Rev. 105, eff. 2026-12-01, §3, §9.2](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.ashx?la=en) **[P]**. Monitor's view: "load pays more for energy than generation is paid to produce that energy. The difference is congestion", and "CLMPs are just an artificial deconstruction of LMP based on a selected reference bus" [Monitoring Analytics, 2025 PJM SOM, Section 11](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec11.pdf) **[S]**.

4. **Across markets.** FERC requires settling real-time energy "at the same time interval it dispatches energy" [FERC Order 825, 81 FR 42882](https://www.govinfo.gov/content/pkg/FR-2016-06-30/pdf/2016-15196.pdf) **[P]**, so PJM and MISO settle at 5 minutes **[P]** — [PJM Manual 28 Rev. 105, eff. 2026-12-01, §3](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.ashx?la=en), [MISO MS-OP-029 r61, in the BPM-005 r29 package](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip). MISO's real-time deviations settle on the Real-Time Ex-Post LMP, and PJM's on the LPC price **[P]** — [MISO MS-OP-029 r61, in the BPM-005 r29 package](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip), [PJM Manual 11 Rev. 138, eff. 2026-12-01, §2.1.5](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.ashx?la=en). ERCOT settles in 15-minute intervals **[S]** — [Potomac Economics, 2025 ERCOT State of the Market, PDF p. 27](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf). As far as I know the FERC rule does not cover ERCOT, which answers to the PUCT **[U]**.

5. **Worked example, illustrative.** E02 gives the surplus: load pays \$22,000, generators receive \$10,000, surplus \$12,000, equal to $\mu\times F=60\times 200$. Then one hour of a generator and a load settling against 12 five-minute prices:

```python
# E04: two-settlement arithmetic, PJM M28 form, for one operating hour. Illustrative inputs.
# DA: hourly quantity x hourly LMP. Balancing: (RT MW - DA MW) x 5-minute RT LMP / 12.
da_lmp_gen, da_lmp_load = 40.0, 60.0          # from E02: bus 2, bus 3
da_gen, da_load = 100.0, 300.0                # DA cleared MW (MW for one hour = MWh)
rt_lmp_gen = [38, 42, 44, 45, 47, 50, 52, 55, 60, 58, 52, 47]    # 12 five-minute LMPs, $/MWh
rt_lmp_load = [58, 63, 66, 68, 71, 75, 79, 83, 90, 87, 78, 70]
rt_gen = [100, 100, 98, 95, 92, 90, 90, 90, 90, 92, 95, 98]      # metered MW each interval
rt_load = [298, 300, 302, 305, 308, 310, 312, 315, 318, 316, 312, 308]

gen_da = da_gen * da_lmp_gen
gen_bal = sum((m - da_gen) * p / 12 for m, p in zip(rt_gen, rt_lmp_gen))
load_da = da_load * da_lmp_load
load_bal = sum((m - da_load) * p / 12 for m, p in zip(rt_load, rt_lmp_load))
print(f"Generator: DA credit {gen_da:,.2f}  balancing {gen_bal:,.2f}  net {gen_da + gen_bal:,.2f}")
print(f"Load: DA charge {load_da:,.2f}  balancing {load_bal:,.2f}  net {load_da + load_bal:,.2f}")
print("Hourly RT LMP, simple mean of 12:", round(sum(rt_lmp_load) / 12, 4), round(sum(rt_lmp_gen) / 12, 4))
wavg = sum(m * p for m, p in zip(rt_load, rt_lmp_load)) / sum(rt_load)
print("Load-weighted RT LMP at that bus:", round(wavg, 4))
```

Output:

```text
Generator: DA credit 4,000.00  balancing -306.42  net 3,693.58
Load: DA charge 18,000.00  balancing 697.92  net 18,697.92
Hourly RT LMP, simple mean of 12: 74.0 49.1667
Load-weighted RT LMP at that bus: 74.1833
```

6. **Published data.** Prices as in Calculation 3. Position data is private.

7. **Closest Turkish calculation.** The imbalance settlement of [baseline](00-baseline-eptr2.md) sections 4 and 5. The structures differ:
   - In the US the deviation pays the actual real-time price with no wedge. A 10 MWh short generator buys back at the RT LMP.
   - In Turkey it pays $\max(PTF,SMF)\times(1+k)$ or receives $\min(PTF,SMF)\times(1-l)$, by a designed penalty wedge, plus KÜPST past tolerance.
   - The US uses 5-minute deviations, and Turkey an hourly settlement period with 15-minute DGP periods from 2027-01-01 at the earliest.
   - The US congestion surplus has no Turkish analogue: congestion in Turkey is a cost in the zero-balance account, not a surplus.

### Inferences

- **Never compare a congestion component across ISOs without checking the reference and sign.** PJM's and MISO's float with load each interval, and NYISO's is against Marcy and posted with the opposite sign. Only LMP differences between two nodes in the same interval compare cleanly.
- **A single published "energy" number is a modeling choice.** The live MISO result, one implied MEC of \$60.74 across 2,628 nodes, is a useful data-quality test: if a parser finds more than one MEC in an hour, its joins are wrong.
- **For Tideseed, a nodal data model needs three things eptr2 does not have:** a node dimension, a component dimension, and an ISO-specific sign and reference table.

### Gaps

- PJM's loss sensitivity formula. M11 lists "Loss Penalty Factors" as an RT SCED input and says "a normalized distribution of system losses to a network location" [PJM Manual 11 Rev. 138, eff. 2026-12-01, §2.5.3.5, §2.7](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.ashx?la=en) **[P]**, but I found no equation.
- Answered: the NYISO posted sign first rested on an open-source client's comment. Tested 2026-12-28 on EIA's copies of NYISO's zone prices: only the reversed sign gives every zone the same energy price, in 9,312 of 9,312 congested day-ahead hours (January 2024 to June 2025) and 37,327 of 37,327 real-time intervals of 2025 ([EIA day-ahead file](https://www.eia.gov/electricity/wholesalemarkets/csv/nyiso_lmp_da_hr_zones_2025.csv)). NYISO's LBMP training deck states it too (pp. 8 and 32).
- ERCOT's treatment of losses in LMP, and CAISO's reference and component rules, which need the blocked documents.

## How are hub, zone, aggregate and load-weighted prices computed, and how does ERCOT turn 5-minute SCED prices into 15-minute settlement point prices?

### Takeaway

Hub and zone prices are weighted averages of nodal LMPs, and the only real differences are where the weights come from: fixed at MISO hubs, equal at ISO-NE's hub, load-based for zones. Published hourly real-time prices really are the mean of the 5-minute prices: at ISO-NE I confirmed this across 1,207 locations, with a mean gap of \$0.004. For ERCOT the 15-minute equation at a resource node is in Nodal Protocols §6.6.1.1, read on 2026-12-28 and given in Calculation 9; the bus weights inside hubs and Load Zones were not read. Real-time co-optimization went live on 2025-12-05, ASDCs replaced the ORDC adder, and the Reliability Deployment Price Adder stays, now split by product.

### Cited Findings

#### Calculation 6. Hub price

1. **What it produces, who pays or receives.** A liquid trading point. Bilateral contracts, futures and virtual bids reference it. No physical unit settles there unless it chooses to.

2. **Formula.**

$$
LMP_{Hub}=\sum_{i=1}^{I}W_i\,LMP_i,\qquad\sum_i W_i=1
$$

$W_i$ is the dimensionless weight of node $i$. Components average the same way: $MCC_{Hub}=\sum_i W_i\,MCC_i$ and $MLC_{Hub}=\sum_i W_i\,MLC_i$, while MEC is unchanged.

3. **Source.** [MISO BPM-002 r27, eff. 2026-09-30, §5.1.2, eq. 5-12](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip): "These hub LMPs are the weighted average of the LMPs at the EPNodes that comprise the hub. For most Hubs, the weights are pre-determined and remain fixed" **[P]**. [ISO-NE Market Rule 1, eff. 2026-11-01, III.2.8(b)](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf): Hub Prices are "based upon the arithmetic average of the Locational Marginal Prices of the nodes that comprise the Hub" **[P]**.

4. **Across markets.**

| ISO | Weights | Evidence |
|---|---|---|
| MISO | Fixed for most hubs. ARR hubs use load-zone-style weights | **[P]** [MISO BPM-002 r27, eff. 2026-09-30, §5.1.2](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip) |
| ISO-NE | Equal, with criteria for node selection in III.2.8(a) | **[P]** [ISO-NE Market Rule 1, eff. 2026-11-01, III.2.8](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf) |
| SPP | Weighting factors set by SPP when a Trading Hub is created | **[P]** [SPP Marketplace Protocols 121, 2026-11-03, §4.3.1](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip) |
| PJM | Fixed bus factors. 12 hubs in the file updated for 2026-09-16, with factors summing to 1 within rounding, for example 25 buses at `AEP GEN HUB` and 89 at pnode 51288 | **[L]** [PJM LMP Hub Definitions, updated 2026-09-16](https://www.pjm.com/-/media/DotCom/markets-ops/energy/lmp-model-info/lmp-hub-definitions.xlsx). "Fixed Weighted Average Aggregate Definitions" are served as `agg_definitions` with `bus_pnode_factor` **[P]** [PJM Data Miner 2 API Guide](https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf) |
| NYISO | No hubs in the tariff text: settlement uses 11 internal zones | **[P]** [NYISO MST, published 2026-10-29, §17.1.5](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) |
| ERCOT | Hub settlement points exist, for example `settlementPointType` in the API | **[P]** field [ERCOT public API spec](https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json); weights not read |
| CAISO | Trading hubs such as `TH_SP15_GEN-APND` | **[S]** [gridstatus caiso.py](https://github.com/gridstatus/gridstatus/blob/main/gridstatus/caiso/caiso.py) |

5. **Worked example, illustrative.** Four nodes with MEC \$30. See E05 under Calculation 7: fixed-weight hub \$32.045, equal-weight hub \$30.5375. Live **[L]**: ISO-NE `.H.INTERNAL_HUB` HE18 for 2026-11-02 is $67.85+0.01+0.62=$ \$68.48. MISO `INDIANA.HUB` HE18 for 2026-11-01 is $60.74+5.72+1.90=$ \$68.36.

6. **Published data.** ISO-NE: `Location Name = .H.INTERNAL_HUB`, `Location Type` in the same file **[L]**. MISO: `Type = Hub` rows, for example `INDIANA.HUB`, `MINN.HUB`, `TEXAS.HUB` **[L]**. ERCOT: `NP6-905-CD` with `settlementPointType` **[P]** [ERCOT public API spec](https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json).

7. **Closest Turkish calculation.** None needed. PTF already is a hub price for the whole country, which is exactly why Turkey has no basis risk between delivery points. A hub in the US does for a region what PTF does nationally, but it stays a contract reference, and physical units still earn their own node's LMP.

#### Calculation 7. Load zone and load-weighted aggregate

1. **What it produces, who pays or receives.** The price retail suppliers and non-nodal loads pay. It spreads a bus-level load across the buses of its zone.

2. **Formula.**

$$
LMP_{Zone,j}=\sum_{i=1}^{I}W_i\,LMP_i,\qquad W_i=\frac{D_i}{\sum_{i}D_i}
$$

NYISO writes it by component: $\gamma_{Z_j}=\lambda_R+\gamma_{L,Z_j}+\gamma_{C,Z_j}$, with $\gamma_{L,Z_j}=\sum_i W_i\gamma_{Li}$ and $\gamma_{C,Z_j}=\sum_i W_i\gamma_{Ci}$. $D_i$ is load at bus $i$ in MW.

3. **Source.** [MISO BPM-002 r27, eff. 2026-09-30, §5.1.3, eq. 5-13](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip): weight is "the ratio of the Load Zone Demand at that EPNode to the total Demand of the Load Zone", and "a common set of weighting factors is used for all 24 hours of the operating day and is based on the average of the 24 hourly State Estimator, seven days prior to the Operating Day" **[P]**. [NYISO MST, published 2026-10-29, §17.1.5](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf): "An eleven (11) zone model", "LBMP for a zone will be calculated as a Load weighted average of the Load bus LBMP components in the zone" **[P]**. As printed, the tariff defines the congestion term with $\gamma_{Li}$ instead of $\gamma_{Ci}$. I read that as a typo, since the text calls it the Congestion Component. [PJM Manual 28 Rev. 105, eff. 2026-12-01, §3](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.ashx?la=en): "During the settlements process, load assigned to an LSE at a specified aggregate is further assigned to individual load buses based on the aggregate definition" **[P]**.

4. **Across markets.** MISO's weights are fixed for the day, from load 7 days earlier **[P]**. PJM has Residual Metered Load aggregates with day-ahead factors defaulting to final real-time factors **[P]** — [PJM Manual 28 Rev. 105, eff. 2026-12-01, §3](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.ashx?la=en). NYISO weights by load inside each zone **[P]**. ERCOT's Load Zone price is in [Nodal Protocols, Section 6](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx), §6.6.1.2, p. 6-142 **[P]**; the bus weights inside a zone were not read. The IMM reports load-weighted averages by zone **[S]** [Potomac Economics, 2025 ERCOT State of the Market, PDF p. 29](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf). Do not confuse a zone's published price with a retail bill's load-weighted average over time, which also weights by each interval's MW.

5. **Worked example, illustrative.**

```python
# E05: hub and zone prices. Illustrative nodes; component arithmetic follows each ISO's text.
import numpy as np

mec = 30.00
nodes = ["N1", "N2", "N3", "N4"]
mlc = np.array([0.40, -0.25, 0.10, -0.60])
mcc = np.array([5.00, 2.00, -1.50, -3.00])
lmp = mec + mlc + mcc
print("node LMP", dict(zip(nodes, np.round(lmp, 2))))

w_hub = np.array([0.40, 0.30, 0.20, 0.10])    # MISO (5-12): fixed weights summing to 1
print("MISO-style fixed-weight hub:", round(w_hub @ lmp, 4),
      "MCC", round(w_hub @ mcc, 4), "MLC", round(w_hub @ mlc, 4))
print("ISO-NE-style arithmetic average:", round(lmp.mean(), 4))

load = np.array([120.0, 300.0, 60.0, 20.0])   # MW used for the weights
w_zone = load / load.sum()
zone = w_zone @ lmp
print("Load weights", np.round(w_zone, 4), "zone LMP", round(zone, 4),
      "zone MLC", round(w_zone @ mlc, 4), "zone MCC", round(w_zone @ mcc, 4))
print("Identity check: MEC + zone MLC + zone MCC =", round(mec + w_zone @ mlc + w_zone @ mcc, 4))

# NYISO publishes congestion with the opposite sign (NYISO LBMP deck, pp. 8 and 32).
gamma_c = w_zone @ mcc
pub = -gamma_c
print(f"NYISO-style: tariff gamma_C {gamma_c:.4f}, published column {pub:.4f}, "
      f"LBMP = energy + loss - published = {mec + w_zone @ mlc - pub:.4f}")

# Live rows read on 2026-11-01.
print("ISO-NE .H.INTERNAL_HUB HE18:", round(67.85 + 0.01 + 0.62, 2), "(published 68.48)")
print("MISO INDIANA.HUB HE18:", round(60.74 + 5.72 + 1.90, 2), "(published 68.36)")
```

Output:

```text
node LMP {'N1': 35.4, 'N2': 31.75, 'N3': 28.6, 'N4': 26.4}
MISO-style fixed-weight hub: 32.045 MCC 2.0 MLC 0.045
ISO-NE-style arithmetic average: 30.5375
Load weights [0.24 0.6  0.12 0.04] zone LMP 32.034 zone MLC -0.066 zone MCC 2.1
Identity check: MEC + zone MLC + zone MCC = 32.034
NYISO-style: tariff gamma_C 2.1000, published column -2.1000, LBMP = energy + loss - published = 32.0340
ISO-NE .H.INTERNAL_HUB HE18: 68.48 (published 68.48)
MISO INDIANA.HUB HE18: 68.36 (published 68.36)
```

6. **Published data.** MISO `Type = Loadzone`, ISO-NE `.Z.MAINE`, `.Z.NEMASSBOST`, etc. with `Location Type = LOAD ZONE` **[L]**. NYISO `damlbmp` zone files **[S]** [gridstatus nyiso.py](https://github.com/gridstatus/gridstatus/blob/main/gridstatus/nyiso.py). For 2026-11-02 HE18 day-ahead, ISO-NE's eight zones ran from \$65.62 in Maine to \$69.09 in NEMA-Boston **[L]**.

7. **Closest Turkish calculation.** PTF needs no load weighting by location. The nearest idea is the profile coefficients (`multiple-factor`) and the portfolio average: a retailer's realized cost weights hourly PTF by its consumption. The baseline records profile coefficients as not worked through.

#### Calculation 8. Hourly real-time price from 5-minute prices

1. **What it produces, who pays or receives.** A reporting price. Settlement is at 5 minutes in PJM and MISO, so the hourly figure is for reference. ISO-NE's text says hourly nodal prices are integrated from 5-minute prices.

2. **Formula.**

$$
LMP^{RT}_{hour}=\frac{\sum_{y}\tau_y\,LMP_y}{\sum_{y}\tau_y}
$$

$\tau_y$ is the length of interval $y$ in minutes. With 12 clean intervals this is the simple mean.

3. **Source.** [MISO BPM-002 r27, eff. 2026-09-30, §9.1.5.1](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip): "Hourly average LMPs are computed to be the time-weighted average of 5-minute interval Real-Time Ex-Post LMPs. Each interval is assigned a 5-minute weight. For instances where an interval is not available, the weight for the missing interval will be assigned to the last successful interval or the next successful Dispatch interval" **[P]**. Added 2026-12-28 from r27: the example in the same section splits the weight. If 12:25 is missing, 12:20 and 12:30 count 7.5 minutes each. One neighbour takes all of it only at the edge of an hour: if 13:00 is missing, 12:55 counts ten minutes **[P]** — [MISO BPM-002 r27, §9.1.5.1, PDF p. 321](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip). [ISO-NE Market Rule 1, eff. 2026-11-01, III.2.5(b)](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf): "The prices produced at five-minute intervals during an hour will be integrated to determine the nodal Real-Time Prices for that hour" **[P]**.

4. **Across markets.** PJM settles each 5-minute interval, and a market suspension has its own hourly rules [PJM Operating Agreement Sch. 1, §2.5.2](https://www.pjm.com/directory/merged-tariffs/oa.pdf) **[P]**. MISO re-weights missing intervals, normally half to each neighbour. ERCOT uses 15-minute settlement intervals **[S]** [Potomac Economics, 2025 ERCOT State of the Market, PDF p. 27](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf).

5. **Worked example, live.** ISO-NE hub HE18 on 2026-10-15, twelve published 5-minute LMPs: 74.84, 64.17, 62.56, 64.44, 90.14, 96.24, 96.24, 95.40, 101.92, 104.73, 99.57, 83.78. Their mean is \$86.1692 and the published hourly final is \$86.17 **[L]**. Across 1,207 locations the mean gap is \$0.004, and 99.9% are within one cent **[L]**, as printed by E13 above. The 5-minute file is the prelim series and the hourly file is the final one, so the few gaps above one cent could be corrections. Traced 2026-12-28: the one location above a cent is `.I.ROSETON 345 1`, off by \$0.74. The final 5-minute file lowers its congestion by 2.96 in three intervals, and 3 × 2.96 / 12 = 0.74 **[L]**. With the final file, averaging and rounding each component to a cent and then adding them gives all 1,207 published prices exactly **[L]**.

6. **Published data.** ISO-NE `lmp_5min_YYYYMMDD_HH-HH.csv` with columns `Location ID, Local Time, Energy Component, Congestion Component, Loss Component, LMP`, and `lmp_rt_final_YYYYMMDD.csv` **[L]**. The schema varies by file: `lmp_rt_prelim_...` has `Date, Hour Ending, Location, LMP, Energy, Congestion, Loss`, while `lmp_rt_final_...` matches the day-ahead columns **[L]**. PJM `rt_fivemin_hrl_lmps`, `rt_hrl_lmps` **[S]** [gridstatus pjm.py](https://github.com/gridstatus/gridstatus/blob/main/gridstatus/pjm.py). MISO `YYYYMMDD_rt_lmp_final.csv` **[S]** [gridstatus miso.py](https://github.com/gridstatus/gridstatus/blob/main/gridstatus/miso.py).

7. **Closest Turkish calculation.** Hourly SMF has no sub-hourly series today. From 2027-01-01 at the earliest, DGP moves to 15-minute periods and the imbalance formula takes $SMF_N=\max(SMF_{ç})$ and $SMF_P=\min(SMF_{ç})$ **[P]** — [baseline](00-baseline-eptr2.md). That is the opposite design choice. The US averages sub-hourly prices, and Turkey will take the worst sub-period for each side.

#### Calculation 9. ERCOT real-time prices: what is confirmed

1. **What it produces, who pays or receives.** Settlement Point Prices for 15-minute intervals at resource nodes, load zones and hubs. Generators are paid and loads charged on them.

2. **Confirmed structure.**
   - The API separates the two series. `NP6-788-CD` LMPs are keyed by `SCEDTimestamp`, and `NP6-905-CD` Settlement Point Prices by `deliveryDate`, `deliveryHour`, `deliveryInterval`, `settlementPoint`, `settlementPointType`, `settlementPointPrice`, `DSTFlag` **[P]** — [ERCOT public API spec](https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json).
   - The IMM describes "settlement point prices for energy in each 15-minute settlement interval" **[S]** — [Potomac Economics, 2025 ERCOT State of the Market, PDF p. 27](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf).
   - "In ERCOT's market design before RTC went live on December 5, 2025, ERCOT did this by adding an ORDC price adder to energy and reserve prices when reserves were low" **[S]** — [Potomac Economics, 2025 ERCOT State of the Market, PDF p. 30](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf).
   - "These ASDCs effectively replace the ORDC price adder used to produce scarcity pricing in the previous market design" **[S]** — [Potomac Economics, 2025 ERCOT State of the Market, PDF p. 165](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf).
   - RTC+B also models battery state of charge in SCED, and day-ahead AS awards "now function as financial positions" with virtual AS allowed from 2025-12-06 **[S]** — [Potomac Economics, 2025 ERCOT State of the Market, PDF p. 161-162](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf).
   - ASDCs are required to conform to an Aggregate ORDC defined to 10,000 MW, with a \$15/MWh floor on shortages under NPRR 1269 **[S]** — [Potomac Economics, 2025 ERCOT State of the Market, PDF p. 71, 165](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf). The protocol runs the curve further, until its price falls to \$0.01/MWh, and applies the \$15 floor only to the part that covers the AS Plan **[P]** — [Section 4](https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx), §4.4.12(6), (9), pp. 4-80 to 4-84. Note 12 has the numbers.
   - "The Reliability Deployment Price Adder, which accounts for the price suppression effects of out-of-market actions by ERCOT operators, remains after RTC is implemented but includes a new feature. The RDPA process now produces separate price adders for energy and each AS product" **[S]** — [Potomac Economics, 2025 ERCOT State of the Market, PDF p. 168](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf).
   - "The real-time market is run in two instances: one based on realized operating conditions and one counterfactual, as if no reliability actions had been taken. The AS RDPA is the difference in MCPCs for each AS product between these two runs" **[S]** — [Potomac Economics, 2025 ERCOT State of the Market, PDF p. 168](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf).
   - ERCOT's own message definition for 15-minute adders lists `RTRDPA`, `RTRDPRU`, `RTRDPRD`, `RTRDPRRS`, `RTRDPECRS` and `RTRDPNS`, with no ORDC field **[P]** — [ERCOT EWS message, RT 15-Minute Price Adders](https://developer.ercot.com/applications/ews/Market%20Information%20Messages/RT%2015-Minute%20Price%20Adders/). So after RTC+B the 15-minute price is the LMP average plus RDPA, and shortage value sits inside the LMP. The protocol text says the same (item 5).

3. **Source.** As above for the structure. The formula is in [ERCOT Nodal Protocols, Section 6](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx), edition of 2026-12-01 **[P]**: §6.6.1.1, p. 6-139, for a resource node; §6.6.1.2, p. 6-142, for a Load Zone; §6.6.3.1 to §6.6.3.3, pp. 6-167 to 6-187, for the amounts settled at these prices. It was read on 2026-12-28 over a connection ERCOT accepts. On 2026-11-01 the site returned 403 here, and until 2026-12-28 this note gave the formula from memory.

4. **Across markets.** Other ISOs settle at 5 minutes because Order 825 requires it for RTOs [FERC Order 825, 81 FR 42882](https://www.govinfo.gov/content/pkg/FR-2016-06-30/pdf/2016-15196.pdf) **[P]**. ERCOT is overseen by the PUCT under PURA **[S]** [Potomac Economics, 2025 ERCOT State of the Market, PDF p. 143](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf), and as far as I know the FERC rule does not cover it **[U]**.

5. **Formula and worked example.** At a resource node, since RTC+B **[P]**:

$$
RTSPP=\max\Big[-251,\ \sum_{y}RNWF_y\,(RTLMP_y+RTRDPA_y)\Big],\qquad RNWF_y=\frac{TLMP_y}{\sum_y TLMP_y}
$$

$TLMP_y$ is the length of SCED interval $y$ in seconds, $RTLMP_y$ its LMP and $RTRDPA_y$ its energy deployment adder. Prices are in \$/MWh. A Load Zone price has the same −\$251 floor (§6.6.1.2). These prices settle trades and day-ahead positions. Metered generation settles at a meter price that also weights by base point, and metered load at an energy-weighted zone price; [note 11](11-calc-settlement-uplift.md), Calculation 2.2, has both.

Before RTC+B two adders stood outside the average, one for reserves and one for reliability deployment. That form is known here only from a search summary of [ERCOT's 2018 document on NPRR 911](https://www.ercot.com/files/docs/2018/11/28/911NPRR-01_Improved_Calculation_of_Real-Time_LMPs_at_Logical_Resource_Nodes_for_On-Line_Combined_Cycle_Generation_Resources_112818.doc) **[S]**:

$$
RTSPP_{\text{pre-RTC}}=\max\Big[-251,\ \sum_{y}RNWF_y\,RTLMP_y+RTORPA+RTORDPA\Big]
$$

The example shows one thing: moving a shortage value from an adder into the LMP leaves the 15-minute price unchanged if the value is the same. The hub and Load Zone lines only illustrate a simple mean and a load-weighted mean. They are not ERCOT's rule, because its bus weights were not read.

```python
# E06: ERCOT 15-minute price from SCED-interval LMPs. Inputs are illustrative.
# Weights, floor and the post-RTC form: Nodal Protocols 6.6.1.1, p. 6-139, edition of 2026-12-01.
# The pre-RTC form rests on a search summary of a 2018 ERCOT document.
secs = [298, 302, 300]                     # length of each SCED interval in the 15 minutes, s
lmp = [28.40, 31.10, 190.00]               # bus or settlement-point LMP for each SCED run
ordc = [0.00, 0.00, 12.50]                 # pre-RTC real-time reserve adder, by interval
rdpa = [0.00, 0.00, 3.00]                  # reliability deployment adder, by interval
FLOOR = -251.0

weights = [s / sum(secs) for s in secs]
tw_lmp = sum(w * p for w, p in zip(weights, lmp))
tw_ordc = sum(w * a for w, a in zip(weights, ordc))
tw_rdpa = sum(w * a for w, a in zip(weights, rdpa))
pre = max(FLOOR, tw_lmp + tw_ordc + tw_rdpa)
print("weights", [round(w, 5) for w in weights])
print("time-weighted LMP", round(tw_lmp, 4), "adders", round(tw_ordc, 4), round(tw_rdpa, 4))
print("pre-RTC style price (LMP + ORDC + RDPA):", round(pre, 2))

# After RTC+B the shortage value sits inside the SCED shadow price, so LMP3 already carries it.
lmp_rtc = [28.40, 31.10, 202.50]
post = max(FLOOR, sum(w * (p + a) for w, p, a in zip(weights, lmp_rtc, rdpa)))   # RDPA stays
print("post-RTC style price (LMP with shortage inside, plus RDPA):", round(post, 2))

# AS RDPA: pricing-run MCPC minus dispatch MCPC, when positive (6.5.7.3.1(2)(o) and (p)).
dispatch, pricing = 12.0, 40.0
print("AS RDPA =", max(0.0, pricing - dispatch), "$/MW")

# Hub and load zone inside one SCED interval. Illustration only: ERCOT's bus weights were not read.
hub_bus = [30.10, 29.80, 31.00, 30.50]
print("Hub interval LMP, simple mean of hub buses:", round(sum(hub_bus) / 4, 4))
zone_bus, zone_mw = [30.0, 34.0, 28.0], [500.0, 300.0, 200.0]
z = sum(p * m for p, m in zip(zone_bus, zone_mw)) / sum(zone_mw)
print("Load-zone interval LMP, load-weighted:", round(z, 4))
```

Output:

```text
weights [0.33111, 0.33556, 0.33333]
time-weighted LMP 83.1727 adders 4.1667 1.0
pre-RTC style price (LMP + ORDC + RDPA): 88.34
post-RTC style price (LMP with shortage inside, plus RDPA): 88.34
AS RDPA = 28.0 $/MW
Hub interval LMP, simple mean of hub buses: 30.35
Load-zone interval LMP, load-weighted: 30.8
```

6. **Published data.**

| Report | Path | Key fields |
|---|---|---|
| Settlement Point Prices, 15-minute | `/np6-905-cd/spp_node_zone_hub` | `settlementPoint`, `deliveryInterval`, `settlementPointPrice` |
| LMPs, each SCED | `/np6-788-cd/lmp_node_zone_hub` | `SCEDTimestamp`, `settlementPoint`, `LMP` |
| LMP by bus, each SCED | `/np6-787-cd/lmp_electrical_bus` | `electricalBus`, `LMP` |
| System lambda | `/np6-322-cd/sced_system_lambda` | `systemLambda` |
| Shadow prices | `/np6-86-cd/shdw_prices_bnd_trns_const` | `shadowPrice`, `maxShadowPrice`, `limit`, `value`, `violatedMW`, `CCTStatus` |
| DAM SPP, hourly | `/np4-190-cd/dam_stlmnt_pnt_prices` | `hourEnding`, `settlementPoint`, `settlementPointPrice` |
| RTD indicative | `/np6-970-cd/rtd_lmp_node_zone_hub` | `RTDTimestamp`, `intervalEnding`, `LMP` |
| RT 15-minute adders, EWS message `RT15MinPriceAdders` | `DeliveryDate`, `DeliveryHour`, `DeliveryInterval`, `RTRDPA`, `RTRDPRU`, `RTRDPRD`, `RTRDPRRS`, `RTRDPECRS`, `RTRDPNS`, `RepeatedHourFlag` | [ERCOT EWS message, RT 15-Minute Price Adders](https://developer.ercot.com/applications/ews/Market%20Information%20Messages/RT%2015-Minute%20Price%20Adders/) |

The first seven rows are **[P]** from [ERCOT public API spec](https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json). The only `RTORPA` field in the spec is a filter on `/np4-197-m/rtm_price_corrections_soglmp`, a price-correction report **[P]**. The API needs a subscription key, so I did not call it.

7. **Closest Turkish calculation.** ERCOT's old ORDC adder on top of a cleared price is the closest US cousin of the Turkish imbalance wedge, since both add an administered amount to a market price. The difference is the trigger: the adder responded to reserves, and Turkey's $k$ and $l$ respond to system direction.

### Inferences

- **Weights are data, not rules.** A hub price cannot be rebuilt from nodal LMPs without the weight file, and weights change. Any Tideseed nodal store should version them.
- **MISO's 7-day-old zone weights mean a zone's price does not reflect today's load shape.** The zone price can differ from a true load-weighted price on days when load moves within the zone.
- **Hourly US prices can hide the whole story.** In the ISO-NE hour above, the 5-minute prices run from \$62.56 to \$104.73 around an \$86.17 mean. Anyone migrating from hourly PTF thinking should keep the 5-minute series.

### Gaps

- **ERCOT's bus weights inside hubs and Load Zones,** and the weights behind the energy-weighted Load Zone price. The formulas themselves were read on 2026-12-28 (Calculation 9).
- **ERCOT's ORDC and ASDC numbers.** I have the shape from the IMM report, not the curve parameters. Note 12 goes further on these.
- **PJM zone aggregates.** I read the hub file, but not the zone and Residual Metered Load factors, which change over time.

## How do pricing runs differ from dispatch runs: ex-ante and ex-post pricing, fast-start pricing, ELMP, and lost opportunity cost?

### Takeaway

A dispatch run tells units what to do, and a pricing run decides what to pay. The gap exists because block-loaded units cannot set a marginal price in an LP. Relaxing them lets their start-up and no-load costs reach the price, which raises the LMP and lowers uplift. In my example the LMP goes from \$30 to \$65 and total uplift falls from \$2,500 to \$1,800, and that \$1,800 equals the duality gap at the convex hull price. The ISOs differ mostly in who is eligible, how costs are amortized and whether offline units count. MISO publishes both prices, and on 2026-11-01 they differed by a mean of \$0.045 across its nodes.

### Cited Findings

#### Calculation 10. Fast-start pricing: integer relaxation and composite offers

1. **What it produces, who pays or receives.** The LMP used for settlement, which can exceed the dispatch-run marginal cost. Loads pay more through the energy price and less through uplift. Inframarginal generators earn more.

2. **Formula.** In the pricing run, for an eligible fast-start unit, the commitment is relaxed to $0\le u\le 1$, and the offer becomes:

$$
c^{comp}_{g,s}=c_{g,s}+\frac{SU_g}{P^{\max}_g\times MRT_g}+\frac{NL_g}{P^{\max}_g}
$$

$c^{comp}$ composite offer (\$/MWh). $SU_g$ start-up cost (\$). $NL_g$ no-load cost (\$/h). $P^{\max}_g$ Economic Maximum (MW). $MRT_g$ minimum run time (h). The start-up term applies only during the minimum run time.

3. **Source.** [PJM Operating Agreement Sch. 1, §2.2, eff. 2022-05-01](https://www.pjm.com/directory/merged-tariffs/oa.pdf): "Integer Relaxation allows the commitment state of a committed Eligible Fast-Start Resource to be lowered to any value between 0 and 1, inclusive of 0 and 1" **[P]**. [PJM Manual 11 Rev. 138, eff. 2026-12-01, §2.7.1](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.ashx?la=en) gives the amortization, with "The amortized Start-Up Cost is included in the resource's Composite Energy Offer during the resource's Minimum Run Time rounded up to the nearest twelfth of an hour" **[P]**. [PJM Manual 11 Rev. 138, eff. 2026-12-01, §2.1](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.ashx?la=en): "Resources cannot be committed in the pricing run if they were not committed in the dispatch run" **[P]**. Fast-start in PJM took effect 2021-09-01 under Docket ER19-2722-005 **[P]** [PJM Operating Agreement Sch. 1, §2.2A](https://www.pjm.com/directory/merged-tariffs/oa.pdf).

4. **Across markets.**

| ISO | Eligibility | Cost treatment | Offline units in pricing? | Evidence |
|---|---|---|---|---|
| PJM | Notification plus start-up 1 hour or less, and minimum run or down time 1 hour or less | Composite offer. EcoMin relaxed through the commitment state | No | **[P]** [PJM Operating Agreement Sch. 1, §2.2A](https://www.pjm.com/directory/merged-tariffs/oa.pdf), [PJM Manual 11 Rev. 138, eff. 2026-12-01, §2.1, §2.7.1](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.ashx?la=en) |
| MISO | Start, synchronize and inject within 10 minutes, minimum run 1 hour or less, not fuel limited | $On\times(SU/N+NL)$ in the objective, $On$ continuous, limits $On\times Min$ to $On\times Max$ | Yes, if requirements are not met or a transmission violation exists and the unit's GSF is at least 6% in absolute value | **[P]** [MISO BPM-002 r27, Attachment B §7](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip) |
| NYISO | Respond within 30 minutes, minimum run 1 hour or less, submits start or minimum generation bids | "Adjusted Dispatch Costs": the minimum average as-bid cost, at the "cost-minimizing output level" | Yes. The second pass, which sets settlement prices, treats 10-minute Fixed Block Units not committed by RTC as flexible, 0 to full output | **[P]** [NYISO MST, published 2026-10-29, §2.6, §17.1.1.2, §17.1.2.1.2.2](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) |
| ISO-NE | Rapid Response Pricing Asset, committed, dispatchable, not self-scheduled | Offer + Start-Up Fee ÷ (EcoMax × Minimum Run Time) + No-Load Fee ÷ EcoMax. EcoMin set to 0. Minimum run floored at 15 minutes. Adjusted offer not above \$2,000 | Not stated in III.2.4 | **[P]** [ISO-NE Market Rule 1, eff. 2026-11-01, III.2.4](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf) |
| SPP | FSRs committed by SPP, not self-committed | Composite offer, amortized over EcoMax and minimum run time rounded up to an interval | Not stated in the text read | **[P]** [SPP Marketplace Protocols 121, 2026-11-03, §3.1.1](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip) |
| ERCOT, CAISO | Not read | | | |

NYISO's monitor says NYISO "was the first market to adopt fast-start pricing" and calls it "an essential element of an efficient wholesale market design". It still recommends that NYISO "eliminate offline fast-start pricing from the real-time dispatch model", saying correcting this "would have increased average LBMPs by up to \$3.7 per MWh in 2025" on Long Island. It also notes that units with minimum run offers above one hour are excluded from setting price **[S]** — [Potomac Economics, 2025 NYISO State of the Market, PDF p. 23, 24, 87, 88](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf).

SPP's text has an oddity. Its worked example gives a composite of \$30 in the day-ahead market and \$45 in the RTBM for the same unit, because the hourly No-Load Offer of \$50/h is divided by $10\ \text{MW}\times 6/12$ for RTBM, which gives \$10/MWh against \$5/MWh in the day-ahead market. I reproduce both numbers below. The start-up doubling follows from the shorter run, but I cannot see why no-load per MWh should double, and I would ask SPP.

5. **Worked example, illustrative.** Load 220 MW for one hour. Unit A: online, \$30, 0 to 200 MW. Unit F: fast start, \$50, EcoMin 50 MW, EcoMax 100 MW, no-load \$500/h, start-up \$1,000, minimum run 1 hour.

By hand:
   - Dispatch: F must run at 50 MW or not at all, and 200 MW from A cannot serve 220 MW. So F is on at 50 MW and A at 170 MW. A is the only unit that can move, so **LMP = \$30**.
   - Pricing: composite offer $=50+\frac{1000}{100\times 1}+\frac{500}{100}=$ \$65. With EcoMin relaxed, A runs to 200 MW and F supplies the last 20 MW, so **LMP = \$65**.
   - The dispatch does not change. Only the price does.

```python
# E07: dispatch run vs pricing run with a block-loaded fast-start unit. Illustrative, one hour.
import numpy as np
from scipy.optimize import linprog, milp, LinearConstraint, Bounds

D = 220.0
ca, A_max = 30.0, 200.0        # online steam unit
cf, Fmin, Fmax = 50.0, 50.0, 100.0   # fast-start unit: $/MWh, EcoMin, EcoMax
NL, SU, MRT = 500.0, 1000.0, 1.0     # no-load $/h, start-up $, minimum run time h

# True commitment problem. Variables pA, pF, u.
res = milp([ca, cf, NL + SU], integrality=[0, 0, 1], bounds=Bounds([0, 0, 0], [A_max, Fmax, 1]),
           constraints=[LinearConstraint([[1, 1, 0]], D, D),
                        LinearConstraint([[0, 1, -Fmax]], -np.inf, 0),
                        LinearConstraint([[0, 1, -Fmin]], 0, np.inf)])
pA, pF, u = res.x
print("MILP cost", res.fun, "pA", pA, "pF", pF, "u", u)

# Dispatch run: commitment fixed, F held in [EcoMin, EcoMax]. Dual = dispatch price.
d = linprog([ca, cf], A_eq=[[1, 1]], b_eq=[D], bounds=[(0, A_max), (Fmin, Fmax)], method="highs")
p_disp = d.eqlin.marginals[0]
print("Dispatch run: pA", d.x[0], "pF", d.x[1], "LMP", p_disp)

# PJM-style pricing run: EcoMin relaxed to 0, offer replaced by the Composite Energy Offer.
comp = cf + SU / (Fmax * MRT) + NL / Fmax
p = linprog([ca, comp], A_eq=[[1, 1]], b_eq=[D], bounds=[(0, A_max), (0, Fmax)], method="highs")
print("Composite offer", comp, "pricing-run MW", p.x, "LMP", p.eqlin.marginals[0])

# MISO ELMP-style pricing run: commitment variable relaxed to [0,1], cost kept explicit.
# Limits scale with the relaxed status, as in BPM-002 Att. B 7.2.1.2 and 7.2.1.4: On*Min <= p <= On*Max.
e = linprog([ca, cf, NL + SU / MRT], A_eq=[[1, 1, 0]], b_eq=[D],
            A_ub=[[0, 1, -Fmax], [0, -1, Fmin]], b_ub=[0, 0],
            bounds=[(0, A_max), (0, None), (0, 1)], method="highs")
print("ELMP-style LP: pA,pF,u", np.round(e.x, 3), "price", e.eqlin.marginals[0])

# Convex hull check: maximise the Lagrangian dual over a price grid (no LP involved).
def dual(lam):
    a = min(0.0, (ca - lam) * A_max)
    f = min(0.0, NL + SU + min((cf - lam) * q for q in (Fmin, Fmax)))
    return lam * D + a + f
grid = np.arange(0, 120.0001, 0.01)
vals = np.array([dual(x) for x in grid])
best = grid[vals.argmax()]
print("Hull price by grid search", round(best, 2), "dual value", round(vals.max(), 2),
      "duality gap", round(res.fun - vals.max(), 2))

def uplift(lmp):
    # Unit F: as-bid cost less revenue at dispatched MW.
    f_short = max(cf * pF + NL + SU - lmp * pF, 0)
    # Unit A: profit it would have had at this price, less profit at dispatched MW.
    a_want = A_max if lmp > ca else 0
    a_loc = max((lmp - ca) * a_want - (lmp - ca) * pA, 0)
    return f_short, a_loc, f_short + a_loc

for name, lmp in [("dispatch price", p_disp), ("pricing-run price", comp)]:
    fs, loc, tot = uplift(lmp)
    print(f"{name}: LMP {lmp}: load pays {lmp * D:,.0f}; F make-whole {fs:,.0f}; A LOC {loc:,.0f}; total uplift {tot:,.0f}")

# PJM Manual 28 5.2.9 formula, one 5-minute interval at the pricing-run LMP.
lmp = comp
exp = A_max
pr_above = exp * lmp - exp * ca
dr_above = max(pA * lmp, pA * lmp) - min(pA * ca, pA * ca)
print("M28 hourly-equivalent LOC", pr_above - dr_above, " per 5-minute interval", round((pr_above - dr_above) / 12, 2))

print("\nOther ISOs' fast-start cost adders, same unit:")
print(" ISO-NE, 15-minute floor on MRT, MRT=0.25h:", cf + SU / (Fmax * 0.25) + NL / Fmax)
# NYISO: minimum average cost, here with a rising energy curve.
seg = [(80.0, 50.0), (20.0, 58.0)]
def avg(q):
    e1 = min(q, seg[0][0]) * seg[0][1]
    e2 = max(q - seg[0][0], 0) * seg[1][1]
    return (SU + NL + e1 + e2) / q
qs = np.arange(Fmin, Fmax + 0.5, 0.5)
ac = [avg(q) for q in qs]
print(" NYISO min average cost:", round(min(ac), 4), "at", qs[int(np.argmin(ac))], "MW")
print(" PJM composite on same curve: seg1", 50 + 15, "seg2", 58 + 15)
print(" SPP protocol example DA:", 15 + 100 / (10 * 1) + 50 / 10, "RTBM:", 15 + 100 / (10 * 6 / 12) + 50 / (10 * 6 / 12))
```

Output:

```text
MILP cost 9100.0 pA 170.0 pF 50.0 u 1.0
Dispatch run: pA 170.0 pF 50.0 LMP 30.0
Composite offer 65.0 pricing-run MW [200.  20.] LMP 65.0
ELMP-style LP: pA,pF,u [200.   20.    0.2] price 65.0
Hull price by grid search 65.0 dual value 7300.0 duality gap 1800.0
dispatch price: LMP 30.0: load pays 6,600; F make-whole 2,500; A LOC 0; total uplift 2,500
pricing-run price: LMP 65.0: load pays 14,300; F make-whole 750; A LOC 1,050; total uplift 1,800
M28 hourly-equivalent LOC 1050.0  per 5-minute interval 87.5

Other ISOs' fast-start cost adders, same unit:
 ISO-NE, 15-minute floor on MRT, MRT=0.25h: 95.0
 NYISO min average cost: 66.6 at 100.0 MW
 PJM composite on same curve: seg1 65 seg2 73
 SPP protocol example DA: 30.0 RTBM: 45.0
```

6. **Published data.** The settled LMP is the pricing-run value in the fields of Calculation 3. SPP also has a dispatch-solution price, DLMP, in its text [SPP Marketplace Protocols 121, 2026-11-03, §3.1.1](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip) **[P]**. PJM's and NYISO's dispatch-run marginal prices are not in the files I looked at. MISO publishes both as ex-ante and ex-post.

7. **Closest Turkish calculation.** The GÖP block order and Fark Tutarı ([baseline](00-baseline-eptr2.md) sections 1 and 10). GÖP does the reverse. A block's commitment cost is embedded in one block price, the block may be accepted paradoxically, and the shortfall is paid as a side payment charged to the other side of the market. PTF stays lower, as the dispatch-run price does here. The US fast-start rule instead pushes the cost into the price itself. So Turkey keeps the price low and pays uplift, and fast-start pricing raises the price and trims uplift.

#### Calculation 11. ELMP, and ex-ante against ex-post prices

1. **What it produces, who pays or receives.** Two prices for each node and interval at MISO. Ex-ante comes from the SCED that dispatched the system, and ex-post from SCED-Pricing. **Settlement uses ex-post**: "Cleared Day-Ahead Demand Bids are settled using the Day Ahead Ex Post LMPs" [MISO BPM-002 r27, eff. 2026-09-30, §4.3](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip) **[P]**, and real-time adjustments reference the Real-Time Ex-Post LMP [MISO MS-OP-029 r61, in the BPM-005 r29 package](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip) **[P]**.

2. **Formula.** MISO's SCED-Pricing, in simplified form:

$$
\min\ \sum_r\sum_s c_{r,s}\,p_{r,s}+\sum_{r\in FSR}On_r\Big(\frac{SU_r}{N_r}+NL_r\Big)+\dots
$$

$$
\text{s.t. }\ 0\le On_r\le 1,\qquad On_r\,Min_r\le p_r\le On_r\,Max_r,\qquad\text{same balance and transmission constraints}
$$

$N_r$ is the minimum run time in hours, rounded up. ELMP approximates the convex hull price, defined by:

$$
\lambda^{CH}=\arg\max_{\lambda}\Big\{\lambda D+\sum_{g}\min_{(u,p)\in X_g}\big[C_g(u,p)-\lambda p\big]\Big\}
$$

$X_g$ is the unit's true nonconvex feasible set and $C_g$ its cost. The gap between the optimal cost and this maximum is the duality gap.

3. **Source.** [MISO BPM-002 r27, eff. 2026-09-30, §5, §5.1](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip): "The Ex Ante LMP does this in a manner that respects the physical and operational limitations of generation and transmission facilities while the Ex Post LMP does not necessarily respect the physical limit of Fast Start Resources" **[P]**. [MISO BPM-002 r27, Attachment B §7, §7.1.2, §7.2.1.1, §7.2.1.4](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip): "SCED-Pricing algorithm requires that on(r,h) satisfy 0 ≤ on(r,h) ≤ 1", and `ClearedEnergy(r,h) − ClearedRegRes1(r,h) ≥ On(r,h)*MinLimit(r,h) - MinLimitViolation(r,h)` **[P]**. It "uses a Linear Programming (LP) solver as described in Schedule 29A of the Tariff" **[P]**. Convex hull pricing background: [Schiro, Zheng, Zhao and Litvinov, IEEE TPWRS 31, 2016](https://doi.org/10.1109/TPWRS.2015.2486380) **[S, metadata only]**.

4. **Across markets: when is the price computed?**

| ISO | Price basis | Evidence |
|---|---|---|
| MISO | Ex-ante from SCED and ex-post from SCED-Pricing, both published | **[P]** [MISO BPM-002 r27, eff. 2026-09-30, §5](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip) |
| PJM | "based on forecasted system conditions and the latest approved PJM security-constrained economic dispatch solution", computed in LPC shortly after dispatch | **[P]** [PJM Operating Agreement Sch. 1, §2.5(d)](https://www.pjm.com/directory/merged-tariffs/oa.pdf) |
| NYISO | "System marginal costs will be utilized in an ex ante computation to produce Day-Ahead and Real-Time LBMP bus prices" | **[P]** [NYISO MST, published 2026-10-29, §17.1.1](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) |
| ISO-NE | "based on the system conditions described by the power flow solution produced by the State Estimator for the pricing interval", that is, actuals | **[P]** [ISO-NE Market Rule 1, eff. 2026-11-01, III.2.5(a)](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf) |
| SPP | Dispatch solution gives DLMP, pricing solution gives LMP | **[P]** [SPP Marketplace Protocols 121, 2026-11-03, §3.1.1](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip) |
| ERCOT | Each SCED's LMP, plus advisory RTD prices. RDPA comes from a second, counterfactual run with reliability actions removed, the closest ERCOT comes to a pricing run | **[P]** report structure [ERCOT public API spec](https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json); **[S]** [Potomac Economics, 2025 ERCOT State of the Market, PDF p. 168](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf) |

5. **Worked example.** E07 above prints the ELMP-style LP. With the unit's limits scaled by $On$, it gives $On=0.2$, $p_F=20$ and price \$65. The grid search over the Lagrangian dual, which involves no LP, gives the same \$65 and a dual value of \$7,300 against the true cost of \$9,100, so the duality gap is **\$1,800**.

Live **[L]**, MISO day-ahead for 2026-11-01: 2,628 nodes × 24 hours. Ex-post and ex-ante differ in 63.4% of cases, by a mean of \$0.045 and a maximum of \$2.53. `INDIANA.HUB` HE18 was \$68.27 ex-ante and \$68.36 ex-post (E13 output above). On this mild day the two prices are nearly the same.

6. **Published data.** MISO `YYYYMMDD_da_exante_lmp.csv` and `YYYYMMDD_da_expost_lmp.csv` **[L]**. Ex-post is posted between 13:30 and 16:30 EPT on the day before **[P]** [MISO BPM-002 r27, eff. 2026-09-30, Exhibit 2-1](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip). Real-time final `YYYYMMDD_rt_lmp_final.csv` **[S]** [gridstatus miso.py](https://github.com/gridstatus/gridstatus/blob/main/gridstatus/miso.py).

7. **Closest Turkish calculation.** K.PTF and PTF ([baseline](00-baseline-eptr2.md), `interim-mcp` and `mcp`). They look alike as a first and a second number, but the mechanism differs. K.PTF becomes PTF after an objection window, and changes only if the operator erred. MISO's two prices come from two different optimizations on purpose, and differ in normal operation.

#### Calculation 12. Lost opportunity cost credits

1. **What it produces, who pays or receives.** A credit to a resource that the dispatch held below what the pricing-run LMP would justify, so that it keeps following dispatch instructions. In PJM it is part of Operating Reserve credits, and the cost is recovered through Operating Reserve charges.

2. **Formula.** PJM's Dispatch Differential LOC, for each 5-minute interval:

$$
LOC=\max\big(R^{price}-R^{disp},\ 0\big)
$$

$$
R^{price}=Q^{exp}\times LMP-\int_{0}^{Q^{exp}}\text{offer}\qquad
R^{disp}=\max\big(Q^{disp}LMP,\ Q^{meter}LMP\big)-\min\Big(\int_{0}^{Q^{disp}}\text{offer},\ \int_{0}^{Q^{meter}}\text{offer}\Big)
$$

$Q^{exp}$ is the Desired MW at the LMP on the final offer. $Q^{disp}$ the SCED set point. $Q^{meter}$ the 5-minute revenue meter MW. In practice the amounts are per interval. My example shows both the hourly equivalent and $\div 12$.

3. **Source.** [PJM Manual 28 Rev. 105, eff. 2026-12-01, §5.2.9](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.ashx?la=en): "This results in the need for a lost opportunity cost credit to ensure that resources dispatched down in the security-constrained economic dispatch continue to follow PJM's dispatch instructions to address the inflexibility of Fast-Start resources", and "Dispatch Differential Lost Opportunity Cost Credit = Max(Pricing Run Revenue Above Cost – Dispatch Run Revenue Above Cost, 0)" **[P]**. Eligibility: "Only pool-scheduled or dispatchable self-scheduled resources that are dispatched for energy only by PJM" **[P]**.

4. **Across markets.** PJM has separate reserve versions: "Synchronized Reserve Lost Opportunity Cost Credit = Max(Synchronized Reserve Cost – Synchronized Reserve Credit, 0)" [PJM Manual 28 Rev. 105, eff. 2026-12-01, §6](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.ashx?la=en) **[P]**. NYISO has Day-Ahead Margin Assurance Payments and BPCGs **[P]** [NYISO MST, published 2026-10-29, §23.3.2.1](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf). MISO has RSG make-whole payments **[P]** [MISO BPM-009 r25, §7](https://cdn.misoenergy.org/BPM-009%20Market%20Monitoring%20and%20Mitigation49600.zip). SPP has make-whole payments **[P]** [SPP Marketplace Protocols 121, 2026-11-03, §8.2.2.9](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip). I did not derive their formulas.

5. **Worked example, illustrative.** From E07, at LMP \$65: A would like 200 MW but dispatch holds it at 170 MW. $R^{price}=200\times 65-200\times 30=$ \$7,000. $R^{disp}=170\times 65-170\times 30=$ \$5,950. So LOC = **\$1,050** on an hourly basis, or \$87.50 for one interval. F's make-whole is $4{,}000-3{,}250=$ \$750. Total \$1,800, equal to the duality gap.

| Price used | Load pays | Make-whole to F | LOC to A | Total uplift |
|---|---:|---:|---:|---:|
| \$30, dispatch run | \$6,600 | \$2,500 | \$0 | \$2,500 |
| \$65, pricing run | \$14,300 | \$750 | \$1,050 | \$1,800 |

6. **Published data.** Credits are settlement items. PJM's aggregate uplift appears in the IMM's reporting [Monitoring Analytics, 2025 PJM SOM, Section 4](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec4.pdf) **[S]**. Unit-level amounts are private.

7. **Closest Turkish calculation.** There is no LOC. A unit dispatched down in DGP has already sold at PTF and buys back at its own down-offer, so it keeps the spread. What resembles it is the rule that an out-of-the-money GÖP block may receive an uplift ÜFB ([baseline](00-baseline-eptr2.md) section 10), but that covers a cost shortfall, not a lost profit. The difference is that a US generator is promised the margin the price implied, and a Turkish one is promised only no loss on an accepted block.

#### Calculation 13. Co-optimized reserves and shortage pricing

1. **What it produces, who pays or receives.** A reserve price and an LMP that reflect each other. When a MW of energy costs a MW of reserves, the LMP rises by the reserve's value. Loads pay this in energy. Reserve sellers receive the clearing price.

2. **Formula.** For a unit at its capacity limit holding both products, with capacity dual $\pi$:

$$
\lambda-c=\pi,\qquad MCP-\rho=\pi\quad\Longrightarrow\quad MCP=\rho+(\lambda-c)
$$

So the reserve price is the reserve offer plus the lost energy margin. In shortage, MCP equals the demand-curve step $V$, and for the unit that gives up reserve to make energy:

$$
\lambda=c+V-\rho
$$

$c$ energy offer. $\rho$ reserve offer. $V$ value on the reserve demand curve (\$/MWh). $\lambda$ LMP.

3. **Source.** [PJM Operating Agreement Sch. 1, §2.5(a)](https://www.pjm.com/directory/merged-tariffs/oa.pdf): "When the marginal energy megawatts is provided by converting a megawatts of reserves into a megawatts of energy, the resulting Locational Marginal Price takes into account the opportunity cost of that exchange" **[P]**. [PJM Manual 11 Rev. 138, eff. 2026-12-01, §4.3.3](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.ashx?la=en): Step 1 penalty factor \$850/MWh at the Reliability Requirement, Step 2 \$300/MWh above it **[P]**. [PJM Manual 11 Rev. 138, eff. 2026-12-01, §2.9](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.ashx?la=en): "The maximum energy component of LMP achievable during a Reserve Shortage is the \$2,000/MWh energy offer cap, plus \$1,700/MWh (two times the Penalty Factors from the first step on the demand curves)" **[P]**. [FERC Order 825, 81 FR 42882](https://www.govinfo.gov/content/pkg/FR-2016-06-30/pdf/2016-15196.pdf) requires shortage pricing "for any interval in which a shortage of energy or operating reserves occurs" **[P]**.

4. **Across markets.**

| ISO | Shortage price design | Evidence |
|---|---|---|
| PJM | Stepped curves, \$850 and \$300, on three reserve products. Energy component ceiling \$3,700 | **[P]** [PJM Manual 11 Rev. 138, eff. 2026-12-01, §2.9, §4.3.3](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.ashx?la=en) |
| MISO | Scarcity prices from Reserve Demand Curves, capped at VOLL. "In the unlikely event of an Energy deficiency, all LMPs and MCPs will be set equal to the VOLL". Pricing VOLL \$10,000 in r27 | **[P]** [MISO BPM-002 r27, eff. 2026-09-30, §4.3, §5.2](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip) |
| ISO-NE | Penalty factors: Zonal \$250, Minimum Total \$1,000, Total including Replacement \$250, Ten-Minute \$1,500, Ten-Minute Spinning \$50, stacking through cascading | **[P]** [ISO-NE Market Rule 1, eff. 2026-11-01, III.2.7A(c)](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf) |
| NYISO | Operating Reserve and Scarcity Reserve Demand Curves in Rate Schedule 4 | **[P]** [NYISO MST, published 2026-10-29, §17.1](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) |
| SPP | MCPs sum applicable shadow prices ("price-cascading") plus scarcity | **[P]** [SPP Marketplace Protocols 121, 2026-11-03, §4.5.3.2](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip) |
| ERCOT | Sloped ASDCs since 2025-12-05. Offer cap \$5,000 day-ahead, dropping to \$2,000 if peaker net margin exceeds 3 × CONE, \$315/kW-year; \$2,000 in real time (Calculation 14) | **[S]** [Potomac Economics, 2025 ERCOT State of the Market, PDF p. 125, 165](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf) |
| CAISO | Not read | |

The full demand-curve math, including MISO's LOLP-based curve, ERCOT's old ORDC and ISO-NE's cascading, is in the sibling [note 12](12-calc-reserves-scarcity-as.md). Its PJM, MISO, ISO-NE and ERCOT figures agree with the ones here on every value I compared.

5. **Worked example, illustrative.** A: \$20, 100 MW, up to 30 MW reserve. B: \$50, 100 MW, up to 20 MW reserve. Reserve demand: 25 MW at \$850 and 10 MW more at \$300.

```python
# E08: energy and reserve co-optimisation with a stepped reserve demand curve. Illustrative.
# Variables: gA, gB, sA, sB, x1, x2. x1 and x2 are reserve MW counted against the two demand steps.
import numpy as np
from scipy.optimize import linprog

cA, cB = 20.0, 50.0
cap = 100.0
sA_max, sB_max = 30.0, 20.0
step = [(25.0, 850.0), (10.0, 300.0)]   # MW, $/MWh. PJM-style penalty factors.

def solve(D):
    # Minimise energy cost minus reserve value. x_k has benefit v_k up to its step width.
    c = [cA, cB, 0, 0, -step[0][1], -step[1][1]]
    Aeq = [[1, 1, 0, 0, 0, 0],      # energy balance, dual = LMP
           [0, 0, 1, 1, -1, -1]]    # reserves supplied = reserves valued, dual = MCP
    Aub = [[1, 0, 1, 0, 0, 0],      # gA + sA <= cap
           [0, 1, 0, 1, 0, 0]]      # gB + sB <= cap
    r = linprog(c, A_eq=Aeq, b_eq=[D, 0], A_ub=Aub, b_ub=[cap, cap],
                bounds=[(0, cap), (0, cap), (0, sA_max), (0, sB_max), (0, step[0][0]), (0, step[1][0])],
                method="highs")
    lmp, mcp = r.eqlin.marginals[0], r.eqlin.marginals[1]
    return r.x, lmp, mcp

for D in (150.0, 170.0, 178.0):
    x, lmp, mcp = solve(D)
    print(f"D={D:.0f}: gA {x[0]:.1f} gB {x[1]:.1f} sA {x[2]:.1f} sB {x[3]:.1f} "
          f"reserve {x[2] + x[3]:.1f}  LMP {lmp:.2f}  reserve price {mcp:.2f}  "
          f"check LMP - cB = {lmp - cB:.2f}, LMP - cA = {lmp - cA:.2f}")

print("PJM ceiling on LMP in shortage: 2000 + 2*850 =", 2000 + 2 * 850)
```

Output:

```text
D=150: gA 85.0 gB 65.0 sA 15.0 sB 20.0 reserve 35.0  LMP 50.00  reserve price 30.00  check LMP - cB = 0.00, LMP - cA = 30.00
D=170: gA 90.0 gB 80.0 sA 10.0 sB 20.0 reserve 30.0  LMP 320.00  reserve price 300.00  check LMP - cB = 270.00, LMP - cA = 300.00
D=178: gA 98.0 gB 80.0 sA 2.0 sB 20.0 reserve 22.0  LMP 870.00  reserve price 850.00  check LMP - cB = 820.00, LMP - cA = 850.00
PJM ceiling on LMP in shortage: 2000 + 2*850 = 3700
```

Reading the three cases:
   - **D = 150.** Reserves fully met. B sets energy at \$50. One more MW of reserve must come from A, which gives up $50-20=$ \$30 of margin. So MCP = \$30 although reserve offers are \$0. That is pure opportunity cost.
   - **D = 170.** Only 30 MW of headroom, so the \$300 step is short. MCP = \$300 and LMP $=20+300=$ \$320. The next MW comes from A and costs a MW of \$300 reserve.
   - **D = 178.** Only 22 MW of headroom, so the \$850 step is short. MCP = \$850 and LMP $=20+850=$ \$870.

A small unit at \$20 sets a price of \$870 without anyone offering more than \$50.

6. **Published data.** Reserve prices: ERCOT `/np4-188-cd/dam_clear_price_for_cap` with `ancillaryType`, `MCPC` **[P]** [ERCOT public API spec](https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json). MISO: MCP reports (not opened). The LMP itself carries the shortage in every field above.

7. **Closest Turkish calculation.** PFK and SFK capacity prices (`anc-pfk`, `anc-sfk`, [baseline](00-baseline-eptr2.md) section 9): "the highest accepted bid", in a separate auction, paid uniformly. There is no opportunity-cost link between reserves and PTF inside the optimization, and no scarcity adder. In a tight hour PTF stops at the 4,500 TL/MWh cap and buys are cut pro rata, where PJM would add up to \$1,700 of shortage value. The nearest Turkish scarcity signal is the 1.05 multiplier in the imbalance ceiling case.

### Inferences

- **Total uplift equals the duality gap at the hull price, in my example.** At \$65 the sum of make-whole and LOC is \$1,800, exactly the duality gap, and at \$30 it is \$2,500. This is one example, not a proof, but it matches the design intent of convex hull pricing: choose the price that makes uplift smallest.
- **Fast-start pricing moves money more than it moves uplift.** Uplift fell \$700 but the load's energy bill rose \$7,700 in my example. A's profit is the main beneficiary. That is the argument in favor (a better investment signal) and against (higher bills).
- **A data pipeline must store which price it has.** MISO `da_expost` and `da_exante` differ, ISO-NE `prelim` and `final` differ, and PJM has `rt_unverified_fivemin_lmps`. In eptr2 terms this is K.PTF against PTF, but for every interval.

### Gaps

- MISO's Tariff Schedule 29A itself, which I saw only by reference.
- NYISO's second-pass detail for fixing Adjusted Dispatch Costs by interval. I read the first pages of §17.1.1.2.
- CAISO has no fast-start rule in my notes, and from memory it has not adopted this form **[U]**.
- ERCOT has no fast-start pricing in anything I could read. The IMM says RUC units get a \$250/MWh offer floor **[S]** [Potomac Economics, 2025 ERCOT State of the Market, PDF p. 101](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf) and RDPA handles the price suppression from reliability actions **[S]** [Potomac Economics, 2025 ERCOT State of the Market, PDF p. 168](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf).
- Whether make-whole and LOC formulas outside PJM reach the same identity.

## How do offer caps, cost-based offers and market power mitigation work?

### Takeaway

FERC-regulated markets cap offers at the higher of \$1,000/MWh or verified cost, and cap verified cost at \$2,000/MWh for pricing. Mitigation then comes in two families. PJM's test is structural: if a constraint's suppliers are jointly pivotal, they lose their market-based offers. MISO, NYISO and SPP test behavior: an offer must exceed a threshold above its reference and also move the price. The families behave very differently. In my load-pocket example a \$300 offer falls to \$60.50 under PJM and to \$55 under MISO, while a \$150 offer stays at \$150 under MISO because it passes both tests.

### Cited Findings

#### Calculation 14. Offer caps

1. **What it produces, who pays or receives.** The offer value allowed to enter pricing. Above the cap a unit may still run, with the difference recovered through make-whole, which is uplift paid by the market.

2. **Formula.**

$$
c^{LMP}_{g}=\min\Big(c_g,\ \max\big(1000,\ \min(\hat c_g,\ 2000)\big)\Big)
$$

$c_g$ submitted incremental offer (\$/MWh). $\hat c_g$ verified cost-based incremental offer (\$/MWh). With no verified cost the inner cap is \$1,000.

3. **Source.** [FERC Order 831, 81 FR 87770](https://www.govinfo.gov/content/pkg/FR-2016-12-05/pdf/2016-28320.pdf): "Cap each resource's incremental energy offer at the higher of \$1,000/megawatt-hour (MWh) or that resource's verified cost-based incremental energy offer; and cap verified cost-based incremental energy offers at \$2,000/MWh when calculating locational marginal prices (LMP)" **[P]**. [PJM Manual 11 Rev. 138, eff. 2026-12-01, §2.7.4](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.ashx?la=en): units above \$2,000/MWh "are dispatched in economic merit order but are capped at \$2,000/MWh for the purposes of calculating LMP" **[P]**.

4. **Across markets.**

| ISO | Offer cap and LMP cap | Offer floor | Evidence |
|---|---|---|---|
| PJM | \$1,000, verified to \$2,000. Shortage ceiling on the energy component \$3,700 | No numeric floor found in M11 or the OA | **[P]** [PJM Manual 11 Rev. 138, eff. 2026-12-01, PDF p. 34, §2.7.4, §2.9](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.ashx?la=en) |
| MISO | \$1,000 soft, \$2,000 hard. Offers accepted up to \$9,999.99, verified by the IMM to set price | −\$500 | **[P]** [MISO BPM-002 r27, eff. 2026-09-30, §4.2, p. 119, and §4.5, p. 195](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip) |
| NYISO | \$1,000, verified to \$2,000 | −\$1,000 | **[P]** [NYISO MST, published 2026-10-29, §21 Attachment F](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) |
| ISO-NE | \$1,000, verified to \$2,000 | "Energy Offer Floor". Value is in Section I, not reached | **[P]** [ISO-NE Market Rule 1, eff. 2026-11-01, III.1.9.1.2, III.2.4](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf) |
| SPP | "Safety-Net Energy Offer Cap = \$1000/MWh", \$2,000 for a verified offer, and the excess goes to make-whole. Corrected 2026-12-28: "not capped for dispatch" is text of edition 120a that waits for FERC, not the rule in force | "Energy Offer Floor = Negative \$500/MWh" | **[P]** [SPP Marketplace Protocols 121, 2026-11-03, §8.2.2.3(12), §8.2.5](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip) |
| ERCOT | \$5,000 day-ahead, \$2,000 real-time. The day-ahead cap and VOLL fall to \$2,000 once peaker net margin passes \$315,000/MW | Offers −\$250; the real-time settlement point price is floored at −\$251 | **[P]** [Nodal Protocols, Section 4](https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx), §4.4.11, pp. 4-78 to 4-79, §4.4.9.3.1(2), p. 4-48; [Section 6](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx), §6.6.1.1, p. 6-139 |
| CAISO | \$1,000 soft, \$2,000 hard | −\$150 | **[P]** [Appendix A](https://www.caiso.com/documents/appendix-a-master-definition-supplement-as-of-may-29-2026.pdf), PDF pp. 206, 102; [Section 39](https://www.caiso.com/documents/section-39-market-power-mitigation-procedures-as-of-may-1-2026.pdf), PDF p. 5, read 2026-12-28 |

5. **Worked example, illustrative.**

```python
# E09: offer caps (FERC Order 831) and PJM cost-based offer level. Illustrative unless noted.
SOFT, HARD = 1000.0, 2000.0

def offer_for_lmp(offer, verified_cost=None):
    """Offer that may set LMP under the Order 831 rule."""
    cap = SOFT if verified_cost is None else max(SOFT, min(verified_cost, HARD))
    return min(offer, cap)

for offer, cost in [(850, None), (1500, None), (1500, 1350), (1800, 1900), (2400, 2400)]:
    print(f"offer {offer}, verified cost {cost}: offer used for LMP = {offer_for_lmp(offer, cost)}")

# A verified $2,400 unit dispatched in merit order, but LMP capped at $2,000 (PJM M11 2.7.4).
mw, cost, lmp = 100, 2400, 2000
print("Shortfall recovered outside LMP, 1 h at 100 MW: $", mw * (cost - lmp))

def pjm_cost_offer(inc):
    """OA Sch.1 6.4.2(a)(ii): cost + min(10%, $100), not above $2,000 for offers <= $2,000."""
    return inc if inc > HARD else min(inc + min(0.10 * inc, 100), HARD)

for inc in (30, 142.10, 1000, 1500, 1950, 2300):
    print(f"incremental cost {inc}: cost-based offer ceiling {pjm_cost_offer(inc):.2f}")

# PJM Manual 15, Attachment B.2 worked unit: the published 50 MW incremental cost.
k = 11476 / 795.12         # PerformanceFactor*(TFRC+VOM), backed out of the manual's table
inc = (2 * 0.00156391 * 50 + 9.6894) * k
print("PF*(TFRC+VOM) implied", round(k, 4), " incremental cost at 50 MW", round(inc, 2), "(manual: 142.10)")
print("Manual arithmetic check, (27381-11476)/(160-50) =", round((27381 - 11476) / 110, 2), "(manual: 144.59)")

print("PJM maximum LMP in shortage, before congestion and losses:", HARD + 2 * 850)
```

Output:

```text
offer 850, verified cost None: offer used for LMP = 850
offer 1500, verified cost None: offer used for LMP = 1000.0
offer 1500, verified cost 1350: offer used for LMP = 1350
offer 1800, verified cost 1900: offer used for LMP = 1800
offer 2400, verified cost 2400: offer used for LMP = 2000.0
Shortfall recovered outside LMP, 1 h at 100 MW: $ 40000
incremental cost 30: cost-based offer ceiling 33.00
incremental cost 142.1: cost-based offer ceiling 156.31
incremental cost 1000: cost-based offer ceiling 1100.00
incremental cost 1500: cost-based offer ceiling 1600.00
incremental cost 1950: cost-based offer ceiling 2000.00
incremental cost 2300: cost-based offer ceiling 2300.00
PF*(TFRC+VOM) implied 14.433  incremental cost at 50 MW 142.1 (manual: 142.10)
Manual arithmetic check, (27381-11476)/(160-50) = 144.59 (manual: 144.59)
PJM maximum LMP in shortage, before congestion and losses: 3700.0
```

6. **Published data.** Offers appear with a lag in each ISO's masked offer data, which belongs to the data-system notes. Caps show up in prices, for example an LMP of exactly \$2,000 plus adders.

7. **Closest Turkish calculation.** The administered GÖP cap: 4,500 TL/MWh, and 4,635 for GİP from 2026-04-04, with a floor of 0 ([baseline](00-baseline-eptr2.md) section 10). What differs:
   - The Turkish cap is one number, set by the regulator, with no cost verification route above it.
   - The US cap is a soft limit that a verified cost can lift.
   - On paper the Turkish cap comes from peaker fixed costs and a 20-hour rule, though in practice it is administered.

#### Calculation 15. Cost-based offers

1. **What it produces, who pays or receives.** A reference for what a unit's offer would be under competition. It is used as the mitigated offer in PJM, and as a reference level elsewhere.

2. **Formula.** PJM's Incremental Cost for a unit with a quadratic heat input curve, and the offer ceiling:

$$
IC(MW)=\big(2aMW+b\big)\times PF\times\big(TFRC+VOM\big)
$$

$$
\text{Cost offer}=IC+\min\big(0.10\,IC,\ 100\big),\quad\text{not above }2000\text{ if }IC\le 2000
$$

$a$, $b$ heat input curve coefficients (MMBtu/MW²h and MMBtu/MWh). $PF$ performance factor. $TFRC$ total fuel-related cost (\$/MMBtu). $VOM$ variable operating and maintenance (\$/MMBtu in that example).

3. **Source.** [PJM Operating Agreement Sch. 1, §6.4.2(a)(ii), eff. 2026-05-26](https://www.pjm.com/directory/merged-tariffs/oa.pdf): "the incremental operating cost of the generation resource ... plus up to the lesser of 10% of such costs or \$100 MWh, the sum of which shall not exceed \$2,000/MWh; and, for offers greater than \$2,000/MWh, the incremental cost" **[P]**. [PJM Manual 15 Rev. 50, eff. 2026-12-01, Attachment B.2, PDF pp. 130-131](https://www.pjm.com/-/media/DotCom/documents/manuals/m15.pdf) (same formula and values as in Rev. 48; compared 2026-12-28): "Incremental Cost(\$/MWh) = (2*0.00156391*MW + 9.6894)*PerformanceFactor*(TFRC + VOM)", 142.10 at 50 MW **[P]**. [PJM Operating Agreement Sch. 1, §6.4.2(a)](https://www.pjm.com/directory/merged-tariffs/oa.pdf) also lets a seller specify an LMP-based cap under (i), and has further rules for frequently mitigated units under (iii) **[P]**.

4. **Across markets.** MISO uses Reference Levels with "five methods" [MISO BPM-009 r25, §6.9](https://cdn.misoenergy.org/BPM-009%20Market%20Monitoring%20and%20Mitigation49600.zip) **[P]**. NYISO uses reference levels with opportunity cost [NYISO MST, published 2026-10-29, §23.3.1](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) **[P]**. SPP has participant-submitted Mitigated Energy Offer Curves [SPP Marketplace Protocols 121, 2026-11-03, §8.2.2.3, §8.2.2.10](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip) **[P]**. ERCOT uses mitigated offer caps [Potomac Economics, 2025 ERCOT State of the Market, PDF p. 141](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf) **[S]**.

5. **Worked example.** E09 above reproduces M15's own 142.10 and 144.59 from the manual's table, then applies the 10% rule: a cost of \$142.10 gives a ceiling of \$156.31, and \$1,950 gives \$2,000.

6. **Published data.** Not published. Fuel Cost Policies and cost-based offers are confidential. Masked offer files show the offers.

7. **Closest Turkish calculation.** The capacity mechanism's reference costs: $SMB$ and $DMB$, with June 2026 gas values of 420.396 and 3,283.50 TL/MWh **[P]** — [baseline](00-baseline-eptr2.md) section 8. Those are regulator parameters for a capacity payment, not a limit on a specific unit's energy offer. Turkey has no unit-specific cost offer.

#### Calculation 16. Three pivotal supplier test (PJM)

1. **What it produces, who pays or receives.** Pass or fail for each supplier on each binding constraint. A failing supplier's units that are dispatched for the constraint go on the cost-based offer. No payment flows from the test, but the price falls for everyone at that location.

2. **Formula.** Rank suppliers by effective supply $S$. The first two are always included. For each other supplier $j$:

$$
RSI3_j=\frac{\sum_{i=1}^{n}S_i-\sum_{i=1}^{2}S_i-S_j}{D}
$$

$S_i$ effective MW of supplier $i$. $D$ the MW needed to solve the constraint. $n$ the number of suppliers in the relevant market. If $RSI3_j\le 1.0$, the three are jointly pivotal and fail.

The relevant market includes supply with $|dfax|$ at or above the operators' cut-off, up to:

$$
\text{effective cost}\le 1.5\times\text{cost-based clearing price}
$$

Effective cost of using a resource on a constraint:

$$
\text{Effective Cost}=\left|\frac{\text{Energy Price}+\text{Loss Price}+\text{Congestion Price}-\text{Incremental Cost}}{dfax}\right|
$$

Prices and cost in \$/MWh, $dfax$ the unit's distribution factor on the constraint. The Congestion Price covers all binding constraints.

3. **Source.** [PJM Operating Agreement Sch. 1, §6.4.1(e)-(f), eff. 2026-05-26](https://www.pjm.com/directory/merged-tariffs/oa.pdf): caps are suspended where "(1) there are not three or fewer generation suppliers available for redispatch ... that are jointly pivotal ... and (2) the Market Seller of the generation resource, when combined with the two largest other generation suppliers, is not pivotal". "The three pivotal supplier test will include in the definition of the relevant market incremental supply up to and including all such supply available at an effective cost equal to 150% of the cost-based clearing price". PJM "will post ... the dfax value used by operators with respect to a constraint when it varies from three percent" **[P]**. The RSI3 equation and the iteration are written out for Regulation in [PJM Manual 11 Rev. 138, eff. 2026-12-01, §3.4](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.ashx?la=en), and the OA gives the 1.0 threshold for Regulation **[P]**. For energy the OA states the test in words. Reading the two together is my step. The Effective Cost equation is [PJM Manual 11 Rev. 138, eff. 2026-12-01, §2.17](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.ashx?la=en), which says it "can be approximated" this way. The same section also gives a simpler "\$/MW" form using only the System Energy Price, for judging relief against a penalty factor **[P]**.

4. **Across markets.** Energy TPS runs in the second stage of day-ahead clearing, and in IT SCED **[P]** — [PJM Operating Agreement Sch. 1, §2.6(a)](https://www.pjm.com/directory/merged-tariffs/oa.pdf), [PJM Manual 11 Rev. 138, eff. 2026-12-01, §2.5.2](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.ashx?la=en). Regulation TPS runs in ASO **[P]** — [PJM Manual 11 Rev. 138, eff. 2026-12-01, §2.5.1](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.ashx?la=en). MISO uses a pivotal test only to define an area: an NCA needs a constraint binding "more than 500 hours" a year and "At least one supplier is pivotal" [MISO BPM-009 r25, §5.2.1](https://cdn.misoenergy.org/BPM-009%20Market%20Monitoring%20and%20Mitigation49600.zip) **[P]**. CAISO's dynamic competitive path test is from memory **[U]**. PJM's monitor found that "the marginal unit had local market power in 16.0 percent of all real-time marginal unit intervals in 2025", and 17.1% of those had a positive markup **[S]** — [Monitoring Analytics, 2025 PJM SOM, Section 3](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec3.pdf).

5. **Worked example, illustrative.** A constraint needs 60 effective MW. The test ranks supply, finds a clearing effective cost, screens at 150%, then tests each owner.

```python
# E10: three pivotal supplier test, conduct and impact tests, and the price effect. Illustrative.
import numpy as np
from scipy.optimize import linprog

# ---- A. Three pivotal supplier test for one constraint -------------------------------------
smp = 30.0       # system energy price, $/MWh
need = 60.0      # MW of relief the constraint needs (effective MW)
limit_dfax = 0.03
units = [  # supplier, incremental MW, cost-based offer $/MWh, dfax (relief per MW)
    ("A", 200, 70, 0.30), ("A", 100, 90, 0.30),
    ("B", 150, 75, 0.30), ("C", 100, 60, 0.30),
    ("D", 80, 66, 0.25), ("E", 60, 69, 0.25),
    ("F", 40, 60, 0.25), ("G", 100, 80, 0.02),
]
rows = []
for s, mw, cost, dfax in units:
    if abs(dfax) < limit_dfax:          # OA 6.4.1(f)(i): below the dfax cut-off the MW do not count
        continue
    # M11 2.17: |(Energy + Loss + Congestion price - incremental cost) / dfax|. Loss and congestion are 0 here.
    rows.append((s, mw * dfax, abs((smp + 0 + 0 - cost) / dfax)))   # effective MW, effective cost
rows.sort(key=lambda r: r[2])
print("supplier  eff MW  eff $/MW of relief")
for r in rows:
    print(f"  {r[0]}     {r[1]:6.1f}  {r[2]:8.2f}")
cum, clear = 0.0, None
for s, mw, ec in rows:
    cum += mw
    if cum >= need:
        clear = ec
        break
screen = 1.5 * clear
print(f"clearing effective cost {clear:.2f}; 150% screen {screen:.2f}")
supply = {}
for s, mw, ec in rows:
    if ec <= screen:
        supply[s] = supply.get(s, 0) + mw
order = sorted(supply.items(), key=lambda kv: -kv[1])
print("supply by owner, eff MW", {k: round(v, 1) for k, v in order})
total = sum(supply.values())
top1, top2 = order[0][1], order[1][1]
failed = []
for j, (name, sj) in enumerate(order[2:], start=3):
    rsi = (total - top1 - top2 - sj) / need
    print(f"j={j} ({name}): RSI3 = ({total:.1f} - {top1:.1f} - {top2:.1f} - {sj:.1f}) / {need:.0f} = {rsi:.3f}", "FAIL" if rsi <= 1 else "pass")
    if rsi <= 1:
        failed.append(name)
if failed:
    failed = [order[0][0], order[1][0]] + failed
print("owners failing, so offer capped:", failed)

# ---- B. Price effect in a load pocket: the E02 network with a local unit at bus 3 ------------
H = np.array([[1/3, -1/3, 0], [2/3, 1/3, 0], [1/3, 2/3, 0]])
lim = np.array([9999.0, 200.0, 150.0])
load = np.array([0.0, 100.0, 380.0])
Pmax = np.array([500.0, 300.0, 150.0])
gbus = [0, 1, 2]

def clear(offer_c):
    c = [20.0, 40.0, offer_c]
    Ag = H[:, gbus]
    aub = np.vstack([Ag, -Ag])
    bu = np.r_[lim + H @ load, lim - H @ load]
    r = linprog(c, A_ub=aub, b_ub=bu, A_eq=np.ones((1, 3)), b_eq=[load.sum()],
                bounds=[(0, p) for p in Pmax], method="highs")
    lam = r.eqlin.marginals[0]
    mu = -(r.ineqlin.marginals[:3] - r.ineqlin.marginals[3:])
    return r.x, lam - H.T @ mu, mu

print("\nPocket unit C at bus 3: cost $55, offer $300, or capped")
for name, off in [("as offered", 300.0), ("PJM cap: cost+10%", 60.5), ("reference level", 55.0), ("offer $150", 150.0)]:
    g, lmp, mu = clear(off)
    print(f"{name:20s} offer {off:6.1f}: g {np.round(g, 1)} LMP {np.round(lmp, 2)} mu {np.round(mu, 2)} load bill {load @ lmp:,.0f}")

# ---- C. Conduct and impact tests ------------------------------------------------------------
def miso_bca(ref, offer, lmp_asoffered, lmp_ref):
    conduct = ref + min(3.00 * ref, 100.0)            # BPM-009 6.4
    c_fail = offer > conduct and offer >= 25
    impact = min(2.00 * lmp_ref, 100.0)               # BPM-009 7.1
    i_fail = (lmp_asoffered - lmp_ref) > impact
    return conduct, c_fail, impact, i_fail

print("\nBPM-009 own examples: ref 32 ->", 32 + min(96, 100), " ref 35 ->", 35 + min(105, 100))
ref = 55.0
for off in (300.0, 150.0):
    _, l1, _ = clear(off)
    _, l0, _ = clear(ref)
    t = miso_bca(ref, off, l1[2], l0[2])
    print(f"MISO BCA offer {off}: conduct line {t[0]:.0f} fail={t[1]}; impact {l1[2] - l0[2]:.2f} vs {t[2]:.0f} fail={t[3]};",
          "mitigate to reference" if t[1] and t[3] else "no mitigation")

def spp(ref, offer, lmp_as, lmp_mit, fca=False, pending=False):
    pct = 0.175 if fca else 0.25
    line = ref * (1 + pct)
    if pending:                       # redline awaiting FERC approval and implementation
        line = ref + max(ref * pct, 3.72 if fca else 5.0)
    return line, offer > line and offer >= 25, lmp_as - lmp_mit >= 25
_, l1, _ = clear(300.0)
_, l0, _ = clear(55.0)
print("SPP non-FCA, in force:", spp(55, 300, l1[2], l0[2]))
print("SPP FCA, in force:", spp(55, 300, l1[2], l0[2], fca=True))
print("SPP pending text, ref $16 non-FCA conduct line:", spp(16, 300, 0, 0, pending=True)[0], " in force:", spp(16, 300, 0, 0)[0])

naf, hrs = 75000.0, 1500.0
print("MISO NCA threshold = Net annual fixed cost / constrained hours =", naf / hrs, "$/MWh; at the 2000 h cap:", naf / 2000)
```

Output:

```text
supplier  eff MW  eff $/MW of relief
  C       30.0    100.00
  F       10.0    120.00
  A       60.0    133.33
  D       20.0    144.00
  B       45.0    150.00
  E       15.0    156.00
  A       30.0    200.00
clearing effective cost 133.33; 150% screen 200.00
supply by owner, eff MW {'A': 90.0, 'B': 45.0, 'C': 30.0, 'D': 20.0, 'E': 15.0, 'F': 10.0}
j=3 (C): RSI3 = (210.0 - 90.0 - 45.0 - 30.0) / 60 = 0.750 FAIL
j=4 (D): RSI3 = (210.0 - 90.0 - 45.0 - 20.0) / 60 = 0.917 FAIL
j=5 (E): RSI3 = (210.0 - 90.0 - 45.0 - 15.0) / 60 = 1.000 FAIL
j=6 (F): RSI3 = (210.0 - 90.0 - 45.0 - 10.0) / 60 = 1.083 pass
owners failing, so offer capped: ['A', 'B', 'C', 'D', 'E']

Pocket unit C at bus 3: cost $55, offer $300, or capped
as offered           offer  300.0: g [250. 200.  30.] LMP [ 20.  40. 300.] mu [ -0. 300. 240.] load bill 118,000
PJM cap: cost+10%    offer   60.5: g [250. 200.  30.] LMP [20.  40.  60.5] mu [-0.  60.5  0.5] load bill 26,990
reference level      offer   55.0: g [350.   0. 130.] LMP [20.  37.5 55. ] mu [-0.  52.5 -0. ] load bill 24,650
offer $150           offer  150.0: g [250. 200.  30.] LMP [ 20.  40. 150.] mu [ -0. 150.  90.] load bill 61,000

BPM-009 own examples: ref 32 -> 128  ref 35 -> 135
MISO BCA offer 300.0: conduct line 155 fail=True; impact 245.00 vs 100 fail=True; mitigate to reference
MISO BCA offer 150.0: conduct line 155 fail=False; impact 95.00 vs 100 fail=False; no mitigation
SPP non-FCA, in force: (68.75, True, True)
SPP FCA, in force: (64.625, True, True)
SPP pending text, ref $16 non-FCA conduct line: 21.0  in force: 20.0
MISO NCA threshold = Net annual fixed cost / constrained hours = 50.0 $/MWh; at the 2000 h cap: 37.5
```

Reading part A, with loss and congestion prices set to zero for simplicity: clearing effective cost \$133.33, so the screen is \$200. Owner G is dropped because its dfax of 0.02 is under the 3% cut-off. Total qualifying supply is 210 MW and the two largest are 90 and 45. Owner C gives $(210-90-45-30)/60=0.75$, a fail. Owner E gives exactly 1.00, which still fails, because the test is "less than or equal to". Owner F gives 1.083 and passes. So **A, B, C, D and E are capped, and F is not**.

Reading part B, the price effect: pocket unit C at bus 3 offers \$300 against a cost of \$55. As offered, LMP at bus 3 is \$300 and load pays \$118,000. Capped at \$60.50, the dispatch does not change, the LMP is \$60.50, and the bill falls to \$26,990. Check by hand with the capped offer: $\lambda=60.5$ and $40=60.5-\tfrac{1}{3}\mu_{13}-\tfrac{2}{3}\mu_{23}$, $20=60.5-\tfrac{2}{3}\mu_{13}-\tfrac{1}{3}\mu_{23}$ give $\mu_{13}=60.5$, $\mu_{23}=0.5$, as the solver prints.

6. **Published data.** PJM posts market-power results to participants in Markets Gateway, for example a "TPS Result column on the product specific Regulation Award tab" [PJM Manual 11 Rev. 138, eff. 2026-12-01, §3.4](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.ashx?la=en) **[P]**. Monitors publish summaries [Monitoring Analytics, 2025 PJM SOM, Section 3](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec3.pdf) **[S]**.

7. **Closest Turkish calculation.** There is none. Turkey has no structural test on offers. The nearest rules are:
   - Decision 14910: for non-hydro plants, the gap between highest and lowest offer in a direction may not exceed 50% of the lowest up-offer or the highest down-offer **[P]** — [baseline](00-baseline-eptr2.md) section 2.
   - The market abuse regulation in force 2026-06-01, which works after the fact.
   - With one national price, local pivotality shows up as 1-coded instructions paid as bid, not as a clearing price.

#### Calculation 17. Conduct and impact tests

1. **What it produces, who pays or receives.** A replacement of an offer by a reference level or default offer, only when both tests fail. Nobody is paid. The mitigated offer sets the price.

2. **Formula.** MISO, Broad Constrained Area:

$$
\text{Conduct fails if }\ c_g>R_g+\min(3.00\,R_g,\ 100)\ \text{ and }\ c_g\ge 25
$$

$$
\text{Impact fails if }\ LMP^{as}-LMP^{mit}>\min(2.00\,LMP^{mit},\ 100)
$$

Narrow Constrained Area threshold:

$$
T^{NCA}=\frac{\text{Net Annual Fixed Cost}}{\text{Constrained Hours}},\qquad\text{Constrained Hours}\le 2000
$$

$R_g$ reference level (\$/MWh). Net Annual Fixed Cost of a new peaker (\$/MW-year), net of market and capacity revenue. Constrained Hours in the prior 12 months.

3. **Source.** [MISO BPM-009 r25, §6.4, r25 eff. 2026-07-09](https://cdn.misoenergy.org/BPM-009%20Market%20Monitoring%20and%20Mitigation49600.zip): "A 300% increase or a \$100 per MWh increase above the Reference Level, whichever is lower. Energy Offers or minimum Generation Offers below \$25 per MWh are not considered economic withholding", with its own example: reference \$32 gives a threshold of \$96, "so an offer over \$128/MWh fails the conduct test"; reference \$35 gives \$100, so "an offer over \$135/MWh fails" **[P]**. [MISO BPM-009 r25, §7.1](https://cdn.misoenergy.org/BPM-009%20Market%20Monitoring%20and%20Mitigation49600.zip): "(1) an increase of 200% or (2) \$100 per MWh, whichever is lower, in an hourly Day-Ahead or Real-Time Energy LMP at any location" **[P]**. [MISO BPM-009 r25, §7.2](https://cdn.misoenergy.org/BPM-009%20Market%20Monitoring%20and%20Mitigation49600.zip) for the NCA formula **[P]**. [MISO BPM-009 r25, §8.1](https://cdn.misoenergy.org/BPM-009%20Market%20Monitoring%20and%20Mitigation49600.zip): "the Default Offer's substituted values are set equal to or as close to the Reference Level values as possible" **[P]**.

4. **Across markets.**

| ISO | Conduct | Impact | Evidence |
|---|---|---|---|
| MISO, broad | 300% or \$100 above reference, lower of. Under \$25 exempt | 200% or \$100, lower of | **[P]** [MISO BPM-009 r25, §6.4, §7.1](https://cdn.misoenergy.org/BPM-009%20Market%20Monitoring%20and%20Mitigation49600.zip) |
| MISO, narrow | $T^{NCA}$ | $T^{NCA}$ | **[P]** [MISO BPM-009 r25, §7.2](https://cdn.misoenergy.org/BPM-009%20Market%20Monitoring%20and%20Mitigation49600.zip) |
| NYISO | "An increase exceeding 300 percent or \$100 per MWh, whichever is lower", under \$25 exempt. Start-up 200%. Stricter rules for Constrained Areas, not read | 200% or \$100, lower of | **[P]** [NYISO MST, published 2026-10-29, §23.3.1.2.1.1, §23.3.2.1.1](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) |
| SPP | Above Mitigated Offer by 25%, or 17.5% in a Frequently Constrained Area. Offers of \$25 or more. **Edition 120a (2026-10-16), awaiting FERC approval and implementation,** would make these the greater of the percentage or \$5, and \$3.72 in an FCA | LMP or MCP at least \$25 higher than the mitigated run, or make-whole up \$25/MWh | **[P]** [SPP Marketplace Protocols 121, 2026-11-03, §8.2.2.3, §8.2.2.9](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip) |
| PJM | None: structural test instead | | **[P]** [PJM Operating Agreement Sch. 1, §6.4.1](https://www.pjm.com/directory/merged-tariffs/oa.pdf) |
| ISO-NE | Appendix A not reached | | |
| ERCOT | Two-step: first pass with competitive constraints only, then offers capped at the higher of the first-pass price at the node and the unit's mitigated offer cap | Applies "only when a non-competitive transmission constraint is active and binding" | **[S]** [Potomac Economics, 2025 ERCOT State of the Market, PDF p. 143-144](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf) |
| CAISO | Not read | | |

SPP adds a local market power gate before conduct: the resource must be in a binding Frequently Constrained Area, or have a Resource-to-Load Distribution factor at or below −5% on a binding constraint, or be in a binding Reserve Zone, or be committed for a Local Reliability Issue [SPP Marketplace Protocols 121, 2026-11-03, §8.2.2.7](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip) **[P]**.

5. **Worked example, illustrative.** E10 part C, on the same pocket.

| Rule | Offer | Conduct line | Conduct | Impact measured | Impact line | Outcome | LMP at bus 3 |
|---|---:|---:|---|---:|---:|---|---:|
| MISO broad | \$300 | \$155 | Fail | \$245 | \$100 | Mitigated to \$55 | **\$55.00** |
| MISO broad | \$150 | \$155 | Pass | \$95 | \$100 | Stands | **\$150.00** |
| SPP, not FCA | \$300 | \$68.75 | Fail | \$245 | \$25 | Mitigated | **\$55.00** |
| PJM, failed TPS | \$300 | n/a | n/a | n/a | n/a | Capped at cost + 10% | **\$60.50** |

At \$55 the dispatch also changes: B drops out, A rises to 350 MW, and C rises to 130 MW. So mitigation moves MW as well as money.

6. **Published data.** Mitigation flags are private to the unit. ERCOT publishes `CCTStatus` on shadow prices, which marks the competitiveness test result by constraint **[P]** [ERCOT public API spec](https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json).

7. **Closest Turkish calculation.** The 50% DGP offer band ([baseline](00-baseline-eptr2.md) section 2). It is the closest thing to a conduct test: a limit on offers set in advance. The differences:
   - It measures an offer against other offers from the same plant, not against cost.
   - It has no impact test.
   - It applies to DGP offers and not to GÖP. Up-offers must also sit at or above final PTF, and down-offers at or below it.

### Inferences

- **\$150 surviving under MISO while \$300 does not shows the headroom.** A unit in a broad area can carry an offer up to \$100 above reference indefinitely with no mitigation. PJM's structural test gives no such headroom when the supplier is pivotal, but gives unlimited room when it is not.
- **SPP's conduct and impact thresholds are the tightest of the ones I read,** at 25% and \$25, while its text keeps mitigation behind a local-market-power gate.
- **The mitigated run is a counterfactual that needs a full second market solve.** Turkey's simple band is cheap to run but cannot measure price impact.

### Gaps

- ISO-NE's conduct, impact and pivotal rules are in Appendix A (Section III.A), which I could not locate. MR1 references it, for example III.A.7.5 for cost-based Reference Levels.
- CAISO's local market power mitigation. Not read.
- NYISO's Constrained Area thresholds (§23.3.1.2.2), which depend on a formula I did not read in full.
- MISO's Dynamic NCA, which I saw only as a heading.
- ERCOT's mitigated offer cap was open on 2026-11-01 and has since been read: [Section 4](https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx), §4.4.9.4.1(1), pp. 4-50 to 4-53. The two-step method is still in the text of 2026-12-01 ([Section 6](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx), §6.5.7.3(14)(b), section from p. 6-61) **[P]**. This note does not work through the formula.

## How do negative prices arise, and what do offer floors do?

### Takeaway

An LMP goes negative by three routes: an offer below zero is marginal, a constraint makes extra load at a bus valuable, or a penalty factor sets the shadow price. Floors limit what can be offered and do not limit the LMP, so a bus can price below the floor. The second and third need no negative offer at all: in my example all offers are positive and bus 1 prices at −\$10. Turkey cannot do any of this in PTF or SMF, whose floor is 0, but its positive imbalance price still reaches −106 TL/MWh by formula.

### Cited Findings

#### Calculation 18. Negative LMP

1. **What it produces, who pays or receives.** A price below zero. A generator injecting there pays the market, and a load withdrawing there is paid.

2. **Formula.** Nothing new: the same LMP identity, $LMP_i=\lambda-\sum_k S_{i,k}\mu_k$. Three cases:

$$
\text{(1)}\ LMP_i=c_m<0\qquad\text{(2)}\ \sum_k S_{i,k}\mu_k>\lambda\qquad\text{(3)}\ \mu_k=\text{penalty factor}
$$

In a triangle of equal reactances with one binding constraint, the three LMPs are in arithmetic sequence, so $LMP_1=2LMP_2-LMP_3$.

3. **Source.**
   - Floors: "Energy Offer Floor = Negative \$500/MWh" [SPP Marketplace Protocols 121, 2026-11-03, §8.2.5](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip) **[P]**; "-\$500 >= Energy Bids and Offers <= \$9999.99" [MISO BPM-002 r27, eff. 2026-09-30, §4.5](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip) **[P]**; "restricted to a Bid Price of no less than -\$1,000/MWh" [NYISO MST, published 2026-10-29, §21 Attachment F](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) **[P]**.
   - Why offers go negative: "35% of real-time generation capacity was offered at less than or equal to \$0 in 2025 ... primarily associated with wind and solar resources that are incentivized to produce even when prices are negative because many receive federal production tax credits" [Potomac Economics, 2025 ERCOT State of the Market, PDF p. 31](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf) **[S]**.
   - Penalty route: PJM: "the Congestion Price is set to the specified transmission constraint penalty factor in the event a transmission constraint cannot be controlled below the penalty factor value" [PJM Manual 11 Rev. 138, eff. 2026-12-01, §2.2](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.ashx?la=en). Defaults are \$30,000/MWh in the day-ahead dispatch run, \$2,000/MWh in the day-ahead pricing run, and \$2,000/MWh in both real-time runs [PJM Manual 11 Rev. 138, eff. 2026-12-01, §2.17](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.ashx?la=en) **[P]**. NYISO: "this Shadow Price shall not exceed the Transmission Shortage Cost", with steps to \$4,000/MWh [NYISO MST, published 2026-10-29, §17.1.1, §17.1.4](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) **[P]**. MISO: Transmission Constraint Demand Curves with Marginal Value Limits [MISO BPM-002 r27, eff. 2026-09-30, §8.2.6.1](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip) **[P]**.
   - Administrative floor: during a Minimum Generation Emergency, "the affected nodal Real-Time Prices ... shall be set equal to the Energy Offer Floor for all Nodes" [ISO-NE Market Rule 1, eff. 2026-11-01, III.2.5(c)](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf) **[P]**.

4. **Across markets.** See the floors in Calculation 14. PJM's text gives no numeric floor. ERCOT floors both: offers at −\$250 ([Section 4](https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx), §4.4.9.3.1(2), p. 4-48) and the real-time settlement point price at −\$251 ([Section 6](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx), §6.6.1.1, p. 6-139) **[P]**.

5. **Worked example, illustrative.**

```python
# E11: three routes to a negative LMP. Illustrative inputs.
import numpy as np
from scipy.optimize import linprog

# Route 1, offer-driven: one bus, nuclear inflexible, wind marginal at a negative offer.
D, nuke = 1100.0, 900.0
r = linprog([-25.0, 25.0], A_eq=[[1, 1]], b_eq=[D - nuke], bounds=[(0, 300), (0, 400)], method="highs")
print("Route 1: wind, gas", r.x, "LMP", r.eqlin.marginals[0])
ptc = 30.0
print(f"  wind net of an assumed ${ptc}/MWh credit: {-25 + ptc}/MWh; nuclear revenue {nuke * r.eqlin.marginals[0]:,.0f}")

# Route 2, network-driven: every offer is positive and the LMP at bus 1 is still negative.
H = np.array([[1/3, -1/3, 0], [2/3, 1/3, 0], [1/3, 2/3, 0]])
lim = np.array([9999.0, 100.0, 9999.0])
load = np.array([0.0, 0.0, 400.0])
c = [5.0, 15.0, 40.0]                  # W at bus 1, B at bus 2, C at bus 3
Pmax = [100.0, 500.0, 500.0]
aub = np.vstack([H, -H])
bu = np.r_[lim + H @ load, lim - H @ load]
r = linprog(c, A_ub=aub, b_ub=bu, A_eq=np.ones((1, 3)), b_eq=[load.sum()],
            bounds=[(0, p) for p in Pmax], method="highs")
lam = r.eqlin.marginals[0]
mu = -(r.ineqlin.marginals[:3] - r.ineqlin.marginals[3:])
lmp = lam - H.T @ mu
print("Route 2: g", np.round(r.x, 2), "flow 1-3", round(H[1] @ (np.array([r.x[0], r.x[1], r.x[2]]) - load), 2),
      "mu", round(mu[1], 2), "LMP", np.round(lmp, 2))
print("  hand check LMP1 = 2*LMP2 - LMP3 =", 2 * lmp[1] - lmp[2])

# Route 3, penalty-driven: a constraint is violated, so the shadow price is the penalty factor.
pen = 2000.0
sf_gen, ref = -0.10, 30.0
print("Route 3: LMP = MEC - SF*mu, generator SF", 0.40, ":", ref - 0.40 * pen, "  relieving generator SF -0.10:", ref + 0.10 * pen)

# Floors bind offers, not LMPs: show an LMP below a -$500 offer floor.
print("  LMP below a -$500 offer floor with mu=$2000, SF 0.40, MEC 30:", 30 - 0.40 * 2000)
```

Output:

```text
Route 1: wind, gas [200.   0.] LMP -25.0
  wind net of an assumed $30.0/MWh credit: 5.0/MWh; nuclear revenue -22,500
Route 2: g [  0. 300. 100.] flow 1-3 100.0 mu 75.0 LMP [-10.  15.  40.]
  hand check LMP1 = 2*LMP2 - LMP3 = -10.0
Route 3: LMP = MEC - SF*mu, generator SF 0.4 : -770.0   relieving generator SF -0.10: 230.0
  LMP below a -$500 offer floor with mu=$2000, SF 0.40, MEC 30: -770.0
```

Route 2 by hand. W at bus 1 offers \$5, B at bus 2 offers \$15, C at bus 3 offers \$40. Load is 400 MW at bus 3, and line 1-3 is limited to 100 MW. B's output splits 2/3 and 1/3, with 1/3 going via bus 1 onto line 1-3, so B can run only to 300 MW. C covers the other 100 MW. B and C are marginal, so $15=40-\tfrac{1}{3}\mu$, $\mu=75$. Bus 1 is $40-\tfrac{2}{3}\times 75=$ **−\$10**. W offers \$5 and stays off. A load at bus 1 would be paid \$10/MWh, because each MW it takes relieves line 1-3, which lets cheaper B replace C.

Route 3 shows the floor does not hold an LMP: with $\mu=$ \$2,000 and a shift factor of 0.40, LMP is \$30 − \$800 = −\$770, below any floor above.

Live **[L]**: MISO's day-ahead for 2026-11-01 had 193 negative node-hours, the lowest −\$22.09 (E13 output above). ISO-NE's day-ahead for 2026-11-02 had none.

6. **Published data.** Same price fields. A negative `LMP` needs no flag. Check loaders do not treat negatives as errors.

7. **Closest Turkish calculation.** The positive imbalance price, low-price case, Art. 110(1) ([baseline](00-baseline-eptr2.md) section 4): if $\min(NPTF,SMF_P)<V$ then $EDT(+)=EDM(+)\times(-1)\times B\times(1+l)$. On 2026-11-01 at 09:00, with PTF 1,995 and SMF 0, this gave −106 TL/MWh **[L, baseline]**. What differs:
   - The Turkish negative price is a formula applied to one side of the imbalance account.
   - PTF and SMF themselves cannot go below 0.
   - Turkey has no negative price at which consumers get paid in GÖP.
   - A long party pays a fixed 106 TL, however deep the oversupply.

### Inferences

- **The negative-offer route depends on US tax policy.** The IMM ties negative offers to production tax credits, so any change to those credits changes the offer stack. Turkey's YEKDEM route has no offer price of this kind, since plants sell into the market and YEKBED settles the difference.
- **Floors are a collar on behavior, not on outcomes.** SPP's and MISO's −\$500 and NYISO's −\$1,000 bound the offer, and shift factors can multiply through.

### Gaps

- PJM's offer floor, if one exists outside M11 and the OA. M11's revision log mentions "generators with negative offers" in a Minimum Generation context, so negative offers are possible.
- ISO-NE's Energy Offer Floor value.
- The current value of the federal production tax credit. My \$30 in E11 is an assumption.

## How does all this compare with PTF clearing under a single national zone, and with how SMF emerges from balancing instructions?

### Takeaway

Run the same three-bus case both ways and production cost is identical at \$10,000, while the money is nothing alike. Single-zone clearing plus redispatch bills load \$8,000 for energy plus \$2,000 of socialized congestion. LMP bills load \$22,000 and leaves \$12,000 of congestion rent to be returned through FTRs and ARRs. PTF is a primal price that hides the network, and congestion reaches the price signal only through instruction volumes. On one bus, SMF's stack lookup and an LP dual give the same number, which is a fair way to see SMF: it is what a single-node, after-the-fact, as-bid SCED would produce.

### Cited Findings

#### Calculation 19. The same case under single-zone clearing with redispatch

1. **What it produces, who pays or receives.** Side-by-side money flows. PTF side: all energy at one price, with redispatch costs socialized. LMP side: nodal prices, with the congestion surplus going to rights holders.

2. **Formula.** Redispatch volume to clear an overload $\Delta F$ by moving $x$ MW from bus $a$ to bus $b$, and its cost:

$$
x=\frac{\Delta F}{S_{a,k}-S_{b,k}},\qquad\text{Congestion cost}=x\,(O^{up}_b-O^{dn}_a)
$$

$O^{up}$ up-offer, $O^{dn}$ down-offer (price per MWh).

3. **Source.** Turkish rules: [baseline](00-baseline-eptr2.md) sections 1, 2 and 10. `congestion-cost` is "the total congestion cost of up and down regulation instructions with code 1", and zero balance puts residuals on TEİAŞ's account. US rules: as in Calculations 3 and 5.

4. **Across markets.** Design comparison:

| | GÖP, PTF | US day-ahead LMP |
|---|---|---|
| Objective | Maximize surplus | Minimize as-bid cost, net of demand value |
| Class | MIQP | MILP for commitment, LP for prices |
| Where the price comes from | Decision variable $p_t$ | Dual of balance and flow constraints |
| Network | None. Inter-zone check on KPTF | Full, with contingencies |
| Who commits units | Participants | The ISO |
| Offer form | Hourly, block, linked, flexible | Three-part, plus virtuals |
| Non-convexity | Rules g and h, paradoxical acceptance, Fark Tutarı | Uplift, fast-start pricing |
| Losses | Not in price. İSKK in settlement | Marginal component |
| Reserves | Separate auctions | Co-optimized |
| Solve path | Heuristics, then a solver, then repair | MIP and LP solvers |
| Cap, floor | 4,500 and 0 TL/MWh | \$1,000 to \$2,000, −\$500 to −\$1,000 |

5. **Worked example, illustrative.** Offers are in \$ so that the two columns compare directly.

```python
# E12: the E02 case under PTF-style single-zone clearing plus redispatch, compared with LMP.
# Illustrative. Offers are in $/MWh so the same numbers compare; read them as TL if you prefer.
import numpy as np

H13 = np.array([2/3, 1/3, 0.0])
load = np.array([0.0, 100.0, 300.0])
limit = 200.0

# Step 1, PTF-style: merit order, no network. A (20) has 500 MW, so it clears all 400 MW.
ptf = 20.0
g_da = np.array([400.0, 0.0])
flow = H13 @ (np.array([g_da[0], g_da[1], 0.0]) - load)
print(f"Single-zone schedule: A {g_da[0]:.0f} B {g_da[1]:.0f}; PTF {ptf}; flow on 1-3 {flow:.2f} vs limit {limit:.0f}")

# Step 2, redispatch: move x MW from bus 1 to bus 2. Each MW lowers the flow by 2/3-1/3 = 1/3.
x = (flow - limit) / (H13[0] - H13[1])
print(f"Redispatch needed x = {flow - limit:.2f} / (2/3 - 1/3) = {x:.1f} MW")
yal_offer, yat_offer = 40.0, 20.0     # up offer of B; down offer of A taken at PTF for clarity
cost = x * yal_offer - x * yat_offer
print(f"Tag-1 up {x:.0f} MW paid {x * yal_offer:,.0f}; tag-1 down {x:.0f} MW repays {x * yat_offer:,.0f}; congestion cost {cost:,.0f}")
print(f"Net up minus down = {x - x:.0f}, so the system counts as balanced and SMF = PTF = {ptf}")

load_ptf = load.sum() * ptf
print("\n                       single-zone+redispatch     LMP (from E02)")
print(f"Generator A revenue    {400 * ptf - x * yat_offer:>12,.0f}            {300 * 20:>12,.0f}")
print(f"Generator B revenue    {x * yal_offer:>12,.0f}            {100 * 40:>12,.0f}")
print(f"Load energy bill       {load_ptf:>12,.0f}            {100 * 40 + 300 * 60:>12,.0f}")
print(f"Socialised congestion  {cost:>12,.0f}            {0:>12,.0f}")
print(f"Congestion rent to rights holders {0:>6,.0f}            {60 * 200:>12,.0f}")
print(f"Total production cost  {300 * 20 + 100 * 40:>12,.0f}            {300 * 20 + 100 * 40:>12,.0f}")

# Art. 109-style SMF lookup versus a dual: the baseline's own stack.
stack = [("A", 3100, 100), ("B", 3200, 150), ("C", 3350, 200), ("D", 3600, 300)]
nth, cum = 280, 0
for name, price, mw in stack:
    cum += mw
    if cum >= nth:
        print(f"\nBaseline SMF stack: NTH {nth} falls in {name}, SMF = {price}")
        break
# The same stack as a one-bus LP: the dual of the balance equals the same number.
from scipy.optimize import linprog
r = linprog([s[1] for s in stack], A_eq=[[1] * 4], b_eq=[nth], bounds=[(0, s[2]) for s in stack], method="highs")
print("Same stack as an LP: dual =", r.eqlin.marginals[0], "MW", r.x)
```

Output:

```text
Single-zone schedule: A 400 B 0; PTF 20.0; flow on 1-3 233.33 vs limit 200
Redispatch needed x = 33.33 / (2/3 - 1/3) = 100.0 MW
Tag-1 up 100 MW paid 4,000; tag-1 down 100 MW repays 2,000; congestion cost 2,000
Net up minus down = 0, so the system counts as balanced and SMF = PTF = 20.0

                       single-zone+redispatch     LMP (from E02)
Generator A revenue           6,000                   6,000
Generator B revenue           4,000                   4,000
Load energy bill              8,000                  22,000
Socialised congestion         2,000                       0
Congestion rent to rights holders      0                  12,000
Total production cost        10,000                  10,000

Baseline SMF stack: NTH 280 falls in C, SMF = 3350
Same stack as an LP: dual = 3350.0 MW [100. 150.  30.   0.]
```

By hand, the single-zone side. A clears all 400 MW at \$20. The flow on 1-3 would be $\tfrac{2}{3}\times 400+\tfrac{1}{3}\times(-100)=233.33$, so it is 33.33 MW over. Each MW moved from bus 1 to bus 2 lowers it by $\tfrac{2}{3}-\tfrac{1}{3}=\tfrac{1}{3}$, so $x=100$ MW. B is paid its up-offer of \$40 on 100 MW, and A buys back 100 MW at \$20. Congestion cost $=100\times(40-20)=$ \$2,000.

| Item | Single zone + redispatch | LMP |
|---|---:|---:|
| Generator A | \$6,000 | \$6,000 |
| Generator B | \$4,000 | \$4,000 |
| Load, energy | \$8,000 | \$22,000 |
| Socialized congestion | \$2,000 | \$0 |
| Rent to rights holders | \$0 | \$12,000 |
| Production cost | \$10,000 | \$10,000 |

If rights fully return to load, load's net bill under LMP is \$10,000, the same as under single-zone. Generators are paid the same in this case, because B was marginal and I took A's down-offer at PTF. With a down-offer below PTF, A would keep a margin that the LMP would not give it. That margin is the origin of the well-known "inc-dec" concern in zonal designs.

6. **Published data.** PTF side: `mcp`, `congestion-cost`, `bpm-up`, `bpm-down`, `zero-balance` ([baseline](00-baseline-eptr2.md)). LMP side: the reports in Calculation 3.

7. **Closest Turkish calculation.** This whole item is the comparison. The location signal in Turkey sits in KGÜP, instructions and `congestion-cost` by city (r93), which is why a US mapping replaces much of that data with LMPs, as the baseline also notes.

#### Calculation 20. SMF as a stack lookup against a real-time dual

1. **What it produces, who pays or receives.** SMF prices the net balancing need. In a deficit, up-offers at or below SMF get SMF, and those above get their own price. RT LMP pays every MW the same nodal price.

2. **Formula.** Art. 109, in deficit:

$$
SMF=\min\Big\{p:\ \sum_{o:\,p_o\le p}q_o\ge NTH\Big\},\qquad NTH=\Big|\sum YALM-\sum YATM\Big|
$$

Written as an LP on one bus, this is the dual:

$$
\min_{0\le x_o\le q_o}\ \sum_o p_o x_o\quad\text{s.t.}\quad\sum_o x_o=NTH\quad(\lambda)
$$

3. **Source.** Art. 109 as read in [baseline](00-baseline-eptr2.md) section 2: start from the cheapest up-offer and take the highest price matching NTH. Art. 109(2): "Bir teklif fiyatının Sistem Marjinal Fiyatının belirlenmesinde dikkate alınması için talimat almış olması şartı aranmaz". US: [PJM Operating Agreement Sch. 1, §2.5](https://www.pjm.com/directory/merged-tariffs/oa.pdf), [MISO BPM-002 r27, eff. 2026-09-30, §5.1.1.4](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip) **[P]**.

4. **Across markets.**

| | SMF | US real-time LMP |
|---|---|---|
| Computed | After delivery, within 4 hours | Every 5 minutes, just before or after the interval |
| Method | Stack lookup at NTH | LP dual |
| Instruction required to set price? | No | Must be in the optimization, and marginal |
| Interval | Hour, DGP 15 minutes from 2027 at the earliest | 5 minutes |
| Payment | Mixed: SMF or own offer | One price per node |
| Constraint actions | Tag 1, paid as bid, outside the price | Inside the price |
| Who pays deviations | Imbalance wedge, then KÜPST | RT LMP, no wedge |
| Price range seen on 2026-11-01 | 0 to 3,634 TL/MWh **[L, baseline]** | MISO DA hubs \$38 to \$69 at HE18 **[L]** |

5. **Worked example.** E12 runs the baseline's own stack (A 3,100 × 100, B 3,200 × 150, C 3,350 × 200, D 3,600 × 300) with NTH 280. The lookup gives 3,350. As an LP, the dual of the balance also gives 3,350, with dispatch 100, 150, 30, 0. The two agree on the price. They disagree on the payment and the MW. The baseline's stack also dispatched D for a constraint at 3,600 and C at 100 MW, which an LP with a network would explain through a shadow price and a higher LMP at D's node, and the Turkish rule pays as bid.

6. **Published data.** `smp`, `smp-dir`, `bpm-up`, `bpm-down` ([baseline](00-baseline-eptr2.md)) against the LMP reports above.

7. **Closest Turkish calculation.** This is it. A US reader's shortcut: SMF ≈ a single-node ex-post SCED price with a mixed pay rule.

### Inferences

- **Moving a Turkish analyst to US data is a change in what the price means.** A PTF is a market quote that can be read alone. An LMP is one output of a model and only makes sense with its node, its reference, its interval and whether it is prelim or final.
- **"Why is this bus expensive?" has an answer in US data and not in Turkish data.** The shadow price report plus shift factors decomposes it. In Turkey the same question ends at a daily city-level congestion cost.
- **If Turkey ever moved to zones, the KPTF logic already exists,** so the legal step is smaller than the data step. eptr2 assumes one price per hour in many places. This is my reading of the baseline, not a forecast.
- **The "inc-dec" remark above is general market-design knowledge** that I did not source here. Confirm it before using it in the report.

### Gaps

- No live SMF is compared with a live US price here beyond the range line. The two are in different currencies and systems, and comparing levels would not say anything useful.
- I did not model GÖP block orders against US three-part offers in the same example. The baseline's section 1 and E01 here are the two halves.

## What changed in 2025 and 2026?

### Takeaway

The largest change is ERCOT's real-time co-optimization on 2025-12-05, which ended the ORDC adder. Elsewhere the rules moved in small steps: a MISO VOLL update in September 2025, PJM's Regulation redesign in two phases, and hundreds of SPP protocol edits still awaiting FERC. I could date many tariff sections but could not always say what changed in them.

### Cited Findings

| Date | Market | Change | Evidence |
|---|---|---|---|
| 2025-04-23 | PJM | M11 Rev. 134, cover-to-cover periodic review | **[P]** [PJM Manual 11 Rev. 137, eff. 2026-07-28, Revision History](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.ashx?la=en) |
| 2025-07-23 | PJM | M11 Rev. 135: Market Suspension (ER23-1431), Hybrids Phase 3 (ER25-1095) | **[P]** [PJM Manual 11 Rev. 137, eff. 2026-07-28, Revision History](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.ashx?la=en) |
| 2025-09-30 | MISO | BPM-002 r26: "updates for VOLL and UDE", retires Temperature Sensitive Max Limits. Text shows \$10,000 Pricing VOLL | **[P]** [MISO BPM-002 r26, eff. 2025-09-30, Revision History, §4.3](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip) |
| 2025-10-01 | PJM | M11 Rev. 136: Regulation Redesign Phase 1 (ER24-1772), Economic DR parameters (ER24-3135) | **[P]** [PJM Manual 11 Rev. 137, eff. 2026-07-28, Revision History](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.ashx?la=en) |
| 2025-12-05 | ERCOT | RTC+B live: SCED co-optimizes energy and AS, ASDCs replace the ORDC adder, RDPA stays but splits by product, ESR state of charge in SCED, operators stop manual ECRS deployment | **[S]** [Potomac Economics, 2025 ERCOT State of the Market, PDF p. 30, 34, 160-168](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf) |
| 2025-12-06 | ERCOT | Virtual ancillary services in the DAM | **[S]** [Potomac Economics, 2025 ERCOT State of the Market, PDF p. 162](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf) |
| 2026-01-21 to 27 | ERCOT | Winter Storm Fern: about 45% of NSRS shortage volume since go-live fell in this event | **[S]** [Potomac Economics, 2025 ERCOT State of the Market, PDF p. 163, 165](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf) |
| 2026-03-01 | PJM | M28 Rev. 104 in force | **[P]** [PJM Manual 28 Rev. 104, eff. 2026-03-01](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.ashx?la=en) |
| 2026-04-01 | SPP | Expansion into the Western Interconnection: "the first regional transmission organization (RTO) with services spanning two interconnections". The Protocols now price by Balancing Authority Area with $MEC_b$ | **[P]** [SPP, RTO Expansion](https://www.spp.org/western-services/rto-expansion/), [SPP Marketplace Protocols 120a, 2026-10-16, §4.5.3](https://www.spp.org/Documents/78066/Integrated%20Marketplace%20Protocols%20120a.zip) |
| 2026-04 | ERCOT | Board approves NPRR 1313 (RMR standby cost). NPRR 1330 proposed for RMR mitigated offer caps | **[S]** [Potomac Economics, 2025 ERCOT State of the Market, PDF p. 109](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf) |
| 2026-05-01 | CAISO | EDAM live with PacifiCorp, with Portland General Electric joining 2026-10-01. Effect on LMP formulas not read | **[S, note 03, from press]** [note 03](03-caiso-west.md) |
| 2026-05-26 | PJM | OA Sch. 1 §6.4 current text in force (ER26-527-001). Content of the change not traced | **[P]** [PJM Operating Agreement Sch. 1](https://www.pjm.com/directory/merged-tariffs/oa.pdf) |
| 2026-07-09, 07-12, 07-15 | MISO, PJM | BPM-009 r25, BPM-005 r29, M15 Rev. 48 in force | **[P]** [MISO BPM-009 r25](https://cdn.misoenergy.org/BPM-009%20Market%20Monitoring%20and%20Mitigation49600.zip), [MISO MS-OP-029 r59, in the BPM-005 r29 package](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip), [PJM Manual 15 Rev. 48, eff. 2026-07-15](https://www.pjm.com/-/media/DotCom/documents/manuals/m15.ashx?la=en) |
| 2026-07-28 | PJM | M11 Rev. 137 in force | **[P]** [PJM Manual 11 Rev. 137, eff. 2026-07-28](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.ashx?la=en) |
| 2026-09-16 | NYISO | MST §17.1 current text in force (ER26-2567-002). Content not traced | **[P]** [NYISO MST, published 2026-10-29](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) |
| 2026-10-16 | SPP | Protocols 120a. 1,072 tracked insertions and 217 deletions, with about 320 comments reading "Awaiting FERC Approval and Implementation" or similar, including the conduct floors in Calculation 17 | **[P]** [SPP Marketplace Protocols 120a, 2026-10-16](https://www.spp.org/Documents/78066/Integrated%20Marketplace%20Protocols%20120a.zip), my count of the DOCX |
| 2026-11-01 | ISO-NE | Market Rule 1 §III.2 current text in force (ER26-105-000). Content not traced | **[P]** [ISO-NE Market Rule 1, eff. 2026-11-01](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf) |
| 2026-12-01 | PJM | M11 Rev. 138 and M28 Rev. 105 in force: Regulation Redesign Phase 2 (ER24-1772) splits regulation into RegUp and RegDn. Updated 2026-12-28; the first version had it as a plan | **[P]** [PJM Manual 11 Rev. 138, eff. 2026-12-01, PDF pp. 8, 86](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.ashx?la=en), [PJM Manual 28 Rev. 105, eff. 2026-12-01, PDF pp. 32-43](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.ashx?la=en) |
| 2026, in progress | PJM | Wind and solar dispatch in real-time clearing engines (ER26-852-000) | **[S]** [PJM MIC materials via search summary](https://www.pjm.com/-/media/DotCom/committees-groups/committees/mic/2026/20261007/20261007-item-04-3---wind--solar-resource-dispatch-in-real-time-market-clearing-engines---manual-11-revisions---executive-summary.pdf) |
| 2028, planned | NYISO | "Dynamic Reserve" project | **[S]** [Potomac Economics, 2025 NYISO State of the Market, PDF p. 21](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf) |

Background still in force from earlier years, for reference: Orders 825 and 831 of 2016 **[P]** — [FERC Order 825, 81 FR 42882](https://www.govinfo.gov/content/pkg/FR-2016-06-30/pdf/2016-15196.pdf), [FERC Order 831, 81 FR 87770](https://www.govinfo.gov/content/pkg/FR-2016-12-05/pdf/2016-28320.pdf). PJM fast-start from 2021-09-01 **[P]** — [PJM Operating Agreement Sch. 1, §2.2A](https://www.pjm.com/directory/merged-tariffs/oa.pdf). Turkish changes in the same window are in the [baseline](00-baseline-eptr2.md).

### Inferences

- **ERCOT is the one to watch for data-model breakage.** A tool that keeps adding an ORDC adder would double-count after RTC+B, since shortage value now sits inside the LMP. A tool that drops all adders would miss RDPA, which stays as `RTRDPA`. The protocol equation confirms both: it has `RTRDPA` and no ORDC term (§6.6.1.1, Calculation 9).
- **"Current text in force" dates are not change logs.** A date on a tariff section only says when the sheet last changed. Do not read a substantive rule change into it.

### Gaps

- **CAISO's Extended Day-Ahead Market.** Note 03 reports it live, from press sources. I could not read how it changes CAISO's LMP, such as the GHG component.
- **ISO-NE's Day-Ahead Ancillary Services.** MR1 has them, with a Forecast Energy Requirement Price **[P]** [ISO-NE Market Rule 1, eff. 2026-11-01, III.2.6.2](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf), and from memory they began in 2025 **[U]**.
- **PJM's Rev. 137 contents.** The search summary mentions a day-ahead "switch to cost" flag and Economic Load Response (Regulation Only) under ER26-846, which I did not read in the manual's log.
- **FERC orders from 2025 and 2026.** `www.ferc.gov` returned 403 and eTariff timed out, so I could not read any. The list above comes from what operators' documents cite.
