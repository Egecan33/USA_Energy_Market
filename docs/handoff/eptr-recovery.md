# EPTR report recovery and checks

Recovered and completed 2026-11-02. Deliverable: [EPTR benzeri ABD veri sistemleri.md](../../data/reports/EPTR%20benzeri%20ABD%20veri%20sistemleri.md).

## What survived and what was completed

Repository checkpoints `46d5b32` and `215b13c` hold earlier stages. The working tree also held 620 later additions. All original systems text and calculations F1–F21, S1–S27 were retained. The unfinished marker was the insertion point used by the interrupted calculations writer, not evidence that its source research was missing.

The original local workflow `eptr-us-data-systems-wf_87261051-16d.js` explicitly specifies one Turkish report with two writers: systems, then calculations. The earlier `wf_dbf3f45a-899` workflow covered systems only. These records establish a second writing stage, not a separate second report filename. `eptr2` in the baseline is the client being compared. Memory retrieval failed in both guided and automatic mode; this recovery used repository history and the exact local workflow records instead.

Completed sections: R1–R12/T8–T9 (reserves, regulation, DR); K1–K10/T10 (adequacy, capacity, penalties); H1–H12/T11 (FTR/ARR, virtuals, credit, hedging, PPA); U1–U12/T12 (rates, bills, tax credits, environmental costs); G1–G13/T13–T15 (gas schedules, prices, transport, cash-out, storage, LNG, gas-to-power). Notes12–16 survived with code; audits17 and18 override them. The report now includes a coverage table and no unfinished calculations marker.

## Evidence and limits

- Fresh report arithmetic/solver checks:205/205. Five reserve regimes with finite-difference dual checks, published MISO shortage example, two ASDC cases, storage with monthly ratchets, and a two-hour battery LP are included.
- New chapter LaTeX:617 expressions rendered with vendored KaTeX, zero parse errors.
- Surviving independent audit scripts rerun:note13 174/175;note14 105/105;note15 141/141;note16 105/105. The sole note13 difference is documented in audit18: a truncated inflation factor gives227825.28 versus a printed227824 for Area2. This figure is not used as a new worked report example.
- Independent LP/DP audit rerun reproduced LMP20/40/60, FTR auction objective29300 and constraint price57, nonunique awards, and commitment-constrained tolling25303. The historical Monte Carlo valuation was not rerun and is labelled as prior evidence in G11.
- Independent read-only reviewers checked reserve/capacity/hedge and tariff/gas arithmetic, units and definitions. Corrections include PPR3500, FRR scenario separation, bonus scheduling cap, NCP700kW eligibility, stop-loss/export scope, credit-transfer depreciation basis, quarterly interest, and storage nonnegative bounds/discounting.
- Current tax primary documents45Y/48E, P.L.119-21 and IRS Notice2026-15 were opened on recovery. This is not a new audit of all523 original URLs or every current tariff.
- Open primary-source gaps on 2026-11-02 were: ERCOT and CAISO detailed settlement/protocol text; SPP deficiency dollars; private gas index methodology and Henry Hub final fixing; full GGF QP; certain tax eligibility details; current clean LCFS text; all-market transmission charges. Posting disputes are preserved, not silently resolved.
- Closed on 2026-12-28, for the lessons (audits in `data/research_notes/audits/lessons-2026-12-28-*.md`):
  - Gas. The Henry Hub final settlement is a volume-weighted average of 14:00 to 14:30 on the last trading day, as the CFTC described it in 2007. The index method comes from Platts texts of 2009 and 2013 that the CFTC posted: a volume-weighted average, with the median or an assessment when trades are few. **Still open:** CME's current rule and S&P's current method guide were not read, so the lessons give the date of the text they use.
  - ERCOT Nodal Protocols Sections 2, 4 and 6: energy prices, offer caps, mitigated offer cap, ASDCs and real-time reserve settlement. RUC make-whole, base point deviation and CRR formulas are still open.
  - CAISO: bid caps, day-ahead times and the gas index only. Settlement text is still open.
  - SPP deficiency payment (Attachment AA §13, §14.2) and the LCFS regulation, in CARB's unofficial complete text effective 2025-07-01.
- Transmission charges: the charge determinants of SPP and CAISO were still not read. Full GGF QP and the tax eligibility details were not checked again for this list.

The original main report's systems access results remain dated2026-11-01. Older method sources and interested-party material remain visibly labelled. This report is not upgraded to a verified vault note, and no commit, push or publication was performed by this task.

## Replay the new arithmetic checks

The Python block below is the complete check script. It verifies the displayed worked-example inputs and reduced optimization models, not the truth of every source claim. Extract the first Python fence to a temporary `.py` file and run it with NumPy and SciPy, for example `uv run --no-project --with numpy --with scipy python /private/tmp/eptr-report-replay.py`. The script is self-contained and makes no network requests.

```python
import math
from statistics import NormalDist
import numpy as np
from scipy.optimize import linprog

rows=[]
def check(label,actual,expected,tol=0.01):
    ok=abs(actual-expected)<=tol
    rows.append((label,actual,expected,tol,ok))
    if not ok: print(f'MISMATCH {label}: actual={actual:.10f}, printed={expected}, tolerance={tol}')

N=NormalDist().cdf
# R: reserve examples
mu,sigma,X,v=-270.54,1284.96,2000,4940
pns=.5*v*(1-N((4800-X-mu)/sigma))
ps=pns+.5*v*(1-N((4000-X-.5*mu)/(sigma/math.sqrt(2))))
check('R1 offline',pns,20.83);check('R1 online',ps,44.01);check('R1 energy',60+ps,104.01)
check('R1 QSE',20*ps*.25,220.06,.04)
check('R3 AS',50*3.57+(40-50)*1.2,166.5)
for name,a,e in [('R4 SR',1210*1.2,1452),('R4 PR',1210*1.2*1.5,2178),('R4 SRcredit',100*1700/12,14166.67),('R4 two-settlement',40*6+(45-40)*8,280),('R4 LSE',10000*(.1*1000-20)/1000,800),('R6 westspin',175+40,215),('R6 eastspin',175+40+20,235),('R6 LMP',70+215,285),('R7 no-run',100*18-100*(260-110),-13200),('R7 run',100*(260-100)+1800-15000,2800),('R8 ramp', (9000+800+2000)/100,118)]:check(name,a,e)
scores=[.95,.9,.85,.92,.8];mw=[200,100,150,60,200];cap=[18,30,25,60,15];mile=[.1,.05,.05,.02,.02];loc=[0,8,20,0,45]
ranks=[(c+m*12+l)/p for c,m,l,p in zip(cap,mile,loc,scores)]
check('R10 effective first four',sum(p*q for p,q in zip(scores[:4],mw[:4])),462.7)
rmcp=max(ranks);rmmcp=max(m*12/p for m,p in zip(mile,scores));rmccp=rmcp-rmmcp
check('R10 RMCP',rmcp,75.3);check('R10 RMMCP',rmmcp,1.26316,.00001);check('R10 RMCCP',rmccp,74.03684,.00001)
check('R10 cap credit',200*.93*rmccp/12,1147.57)
check('R10 mile credit',200*.93*1.15*rmmcp/12,22.51)
check('R10 total',200*.93*(rmccp+1.15*rmmcp)/12,1170.09)
sig=np.array([10,10,8,6,7,9]);resp=np.array([9,9.5,8,5,6.5,8.5]);score=1-np.mean(abs(resp-sig))/(.5*np.mean(abs(sig))+.5*10)
check('R10 performance',score,.93636,.00001)
check('R11 NYISO',30*14/12+.3*40*.9-1.1*.1*30*14/12,41.95)
check('R11 MISO',50*18.98-10*15.47+10*.99,804.2)
check('R11 SPP',.9-50/75-10/150,.16667,.00001)
saa=960-(882.5+930+960)/3
check('R12 SAA',saa,35.833,.001)
check('R12 CBL$',(1001.25+saa-700)*85/1000+(992.5+saa-720)*92/1000,57.02)
check('R12 bad-benefit',90*38/85,40.235,.001);check('R12 good-benefit',100*45/95,47.368,.001)
check('T8 cap',50*300*23,345000);check('T8 refundshort',-12*(3000-3400*1.06),7248);check('T8 refundlong',8*(3000-2500*.94),5200)
check('T8 non-delivery',max(300*50/4,90000*50/120),37500)
check('T9 payment',20*3000*30/3*(1-1/8)+160*5000,1325000)
# K: capacity
fpr=1.204*.7668;check('K1 FPR',fpr,.92323,.00001)
check('K1 RR',171915.5*.9232,158712.39,.01)
rr=158712.4;frr=10932.904
check('K1 RPM only',rr-frr,147779.496,.00001)
cone=233111/365;eas=137559/365
check('K2 neticap',(233111-137559)/365,261.7863,.0001);check('K2 netucap',(233111-137559)/365/.76,344.4557,.0001)
p1=max(1.15*cone-.75*eas,.2*cone)/.76;p2=p1/2;cap=256.75/.76;floor=138.25/.76
check('K3 P1',p1,594.4787,.0001);check('K3 cap',cap,337.8289,.0001);check('K3 floor',floor,181.9079,.0001)
for name,R in [('posted',rr),('FRRadjusted',rr-frr)]:
 q1,q2,q3=.99*R,1.015*R,1.06*R;qa=q1+(p1-cap)/p2*(q2-q1);qc=q2+(p2-floor)/p2*(q3-q2)
 print(f'K3 {name}: QA={qa:.5f},Q2={q2:.5f},QC={qc:.5f},Q3={q3:.5f}')
check('K4 AUCAP',600*.75*1.02,459);check('K4 specific ACR',(45525-35000)/365/.765,37.69)
check('K5 RPM total',138317.8*325*365/1e9,16.41,.01)
check('K5 adjusted peak',22700+6956*22700/(28023-6956),30195.19,.01)
check('K5 DOM annual',.0025*.8844*.9401*325*365,246.57,.01)
check('K6 LOLE',4153/41600,.099832,.000001);check('K6 LOLH',15684/41600,.37702,.00001)
check('K6 EUE',2120*171530/166521,2183.77,.01)
for n,a,e in [('wind',16.87/45.29*100,37.249),('storage',25.62/45.29*100,56.569),('solar',3.37/45.29*100,7.441)]:check('K6 '+n,a,e,.002)
check('K6 toy base',.01*(80+100)+.18*(20+40),12.6)
check('K6 toy perfect',.01*(70+90)+.18*(10+30),8.8)
check('K6 toy variable',(12.6+8.8)/2,10.7)
for n,hr,days,e in [('summer',.235,92,792.73),('fall',.014,91,47.75),('winter',.03,90,103.45),('spring',.011,92,37.11)]:check('K7 '+n,90000/.290*hr/days,e)
check('K7 SAC revenue',(68*.2+72*.8)*.99*424.3*92,2751541,.6)
check('K7 CDC',50*2.748*120000/365*92,4155879,1)
check('K7 optout',950*1.025*1.1,1071.125,.001)
check('K8 NY UCAP',4.13*(1.12-1.058)/.12/.65,3.28282,.00001)
den=270*.00024+200*.00036
check('K8 SPRs',2*9.078*300*.00024/den,9.55579,.00001)
check('K8 SPRw',2*9.078*300*.00036/den,14.33368,.00001)
check('K8 ISOne CLO',31556000*3.58/32597000*1000000,3465671,1)
rate=257.297*365/(30*12);BR=122000/137000;short=500*BR-120
check('K9 rate',rate,260.87057,.00001);check('K9 short',short,325.25547,.00001);check('K9 charge',short*rate,84849.58,.01)
check('K9 scheduled bonus',240e6*50/2000,6e6)
BRne=25300/28000
check('K9 NE gas',-400*BRne/12*3500,-105416.67,.01);check('K9 NE CC',(300-300*BRne)/12*3500,8437.5)
check('K9 stoploss',400000*(3*(3.58-14.525)-12*3.58),-30318000,.01)
check('K10 deficiency',30*325+20*390,17550)
check('K10 cap hours',140000/(5000-40),28.23,.01)
check('K10 PNM',sum(max(p-32,0)*.25 for p in [5000,2500,60,25]),1866)
check('T10 budget gas',420.396*12000*.4/(420.396*12000*.4+500*3000*.55)*505e6*800/12000,23896716,1)
check('T10 hourly topup',.4*500*(13*420.396+1995.938),1492217.2,.01)
# H: hedges
check('H1 FTR profit',50*352*(6.35-4.2),37840);check('H1 haircut',50*352*(6.35*.95-4.2),32252)
check('H3 growth',(3755.8/1895.3-1)*100,98.1639,.001)  # base corrected 2026-12-28, IMM Q2 2026 Table 13-47
check('H4 ARR',25*sum([101123.4,101616,98782.99,101775.77]),10082454)
check('H5 collateral',max(max(1300000-200000-(-150000),.1*2000000)-50000,0),1200000)
check('H5 virtual',max(50,30)*24*38+20*24*38+100*24*23+100*24*12,147840)
rt=np.mean([58.2,57.9,55,54.6,53.1,52.8,54.9,55.2,55.6,55,54.5,54.3])
check('H6 INC',50*(62.4-rt-3.121),209.3667,.0001);check('H6 DEC',50*(rt-62.4-3.121),-521.4667,.0001)
check('H6 UTC',100*((50.9-30.1)-(44.7-31.2)-2.246),505.4)
check('H7 forfeit',50*min(80*.25,22-5),850)
check('H8 net spark',64.89-7*3.55-3,37.04);check('H8 carbon spark',37.04-7*.0583*22,28.0618,.0001)
check('H8 dark',64.89-10.5*52/22-4.5,35.5718,.0001)
check('H9 toll',500*(352*(68-7*3.55-3)+392*(42-7*3.55-3)),9839800)
def kirk(F1,F2,K,s1,s2,rho,T,r):
 a=F2/(F2+K);sig=math.sqrt(s1*s1-2*rho*s1*s2*a+(s2*a)**2)
 d1=(math.log(F1/(F2+K))+.5*sig**2*T)/(sig*math.sqrt(T));d2=d1-sig*math.sqrt(T)
 return math.exp(-r*T)*(F1*N(d1)-(F2+K)*N(d2))
C=kirk(34,27.3,3,.6,.5,.6,.5,.04)
check('H10 Kirk',C,6.3696,.0001);check('H10 PV ext',C-math.exp(-.02)*3.7,2.7429,.0001);check('H10 undis ext',C*math.exp(.02)-3.7,2.7983,.0001)
call=kirk(68,0,75,.45,0,0,.5,.04)
check('H10 call',call,5.8414,.0001);check('H10 put',call-math.exp(-.02)*(68-75),12.7028,.0001)
check('H11 ATC',(68*352+42*392)/744,54.3011,.0001)
check('H11 offpeak gap',((22*8*30+9*24*36)/392-(22*30+9*36)/31)*392,613.16,.01)
check('H11 future',10*352*(71.4-66.25),18128)
q=np.array([20,70,90,70,20,0]);hub=np.array([32,22,14,20,48,70]);node=np.array([30,14,-6,8,44,70])
check('H12 hub value',q@hub,5800);check('H12 node value',q@node,2480);check('H12 VPPA',q@node-q@(hub-28),4240)
check('H12 flat swap',45*sum(hub-28),1710);check('H12 capture%',(q@hub/q.sum())/hub.mean()*100,62.5675,.0001)
check('T11 VIOP',100*.1*744*200,1488000)
check('T11 bilateral',100*3150-12*3604,271752)
check('T11 ceiling',4500*1.05*1.06,5008.5)
# U tariffs
T=1-.935*.79;RB=7557.5;R=.47*.05+.53*.098;tax=RB*.53*.098*T/(1-T)
check('U1 ratebase',13000-4500-1250+77.5+200+30,RB)
check('U1 return',RB*R,570.1378,.0001);check('U1 tax',tax,138.8877,.0001)
check('U1 RR',620+900+416+130+RB*R+tax-40,2735.0255,.0001)
check('U2 trueup',4*(1+.0675/4)**8,4.57299,.00001)
ai=.05*.2+.05*3552/7558*.8;ae=.8*.098*4006/7558
check('U2 AFUDCi',ai*100,2.87986,.00001);check('U2 AFUDCe',ae*100,4.15547,.00001)
check('U3 class',960*.38+1565*.48+210*.75,1273.5)
check('U3 bill',12.5+(1273.5-157.5)*1e6/9.12e9*1000,134.8684,.0001)
check('U5 rate12',5.956038*75/62,7.204885,.000001)
check('U5 cost12',5.956038*75/62*(616/12)*1000*12,4438209,.5)
check('U5 newload',5.956038*75/62*100000*12,8645862,.5)
check('U6 residential',3.24+1000*sum([.032966,.017194,.001101,.003660,.001217,-.000070,.000830]),60.138,.0001)
kw=1000*.95/.9;cp=700*.95/.9;ratchet=1120
bill=22+7.148*kw+6.232736*cp+(.735577+.17253)*kw+.000743*365000+(.347697-.016619)*ratchet
check('U6 commercial',bill,13772.97,.01)
check('U6 FPL1000',10.52+1000*sum([.07865,.02893,.00148,.00052,.00345,.00995]),133.5)
check('U6 FPL1200',10.52+1000*(.07865+.02893)+200*(.08865+.03893)+1200*(.00148+.00052+.00345+.00995),162.096,.0001)
check('U8 PTC',300000*.4*8760*.031,32587200)
check('U9 ITC transfer',130e6*.30*.92,35.88e6)
fd=np.array([.2,.32,.192,.1152,.1152,.0576]);r=1.077/1.025-1;crf=r/(1-(1+r)**-30);pvd=sum(fd/(1.077)**np.arange(1,7));TR=.257
def lcoe(credit,cash=None):
 if cash is None:cash=credit
 pf=(1-TR*pvd*(1-credit/2)-cash)/(1-TR)
 return (crf*pf*1339+20)/(.25*8.76)
check('U10 noITC',lcoe(0),51.77,.01);check('U10 ITC',lcoe(.3),37.28,.01);check('U10 transfer',lcoe(.3,.3*.92),38.58,.01)
check('U11 RGGI',7*116.65/2000*38.52,15.72675,.00001)  # price updated 2026-12-28 from 37.65 (Auction 73) to 38.52, RGGI Auction 74 of 2026-12-02
check('U11 coal',10*205.57/2000*38.52,39.59278,.00001)  # same price update, 2026-12-28
check('U11 CA import',.428*1.02*32.88,14.35409,.0001);check('U11 CA gas',7*.05291*32.88,12.17777,.00001)  # price updated 2026-12-28 from 32.48 (Auction 48) to 32.88, CARB Auction 49 of 2026-11-18
check('U11 RPS products',682693*33.2+10638582*29.29+13654235*26.92,701841480.58,.01)
check('U11 RPS unit',701874446/136542350,5.140343,.000001)
check('U12 CARBOB',(100.6-75.16)*119.53*1e-6*81,.246308,.000001)
check('U12 ULSD',(105.76-80.17)*134.47*1e-6*81,.278728,.000001)
check('U12 EV',(75.16-65.07/3.4)*3600*3.4*1e-6*81,55.54222,.00001)  # grid CI corrected 2026-12-28 from the default 81 to CARB's 2026 value 65.07 (notice of 2026-03-17)
check('U12 RIN',(.0642-.0079)*2.36+(.155-.0642)*2.25,.337168,.000001)
check('T12 YEK average',np.mean([423.99,450.45,581.14,526.39,488.86,393.75]),477.43,.01)
# G: gas
for n,a,e in [('extraID2',10720/15,714.667),('extraID3',10720/11,974.545),('burn',16*4900+8*2220,96160),('splitEPT',(6*2220+4*4900)/96160*100,34.2346),('splitTR',(6*2220+2*4900)/96160*100,24.0433),('index',(3.05*40000+3.02*25000+2.98*15000+3*30000+2.98*20000)/130000,3.013846),('swing',(39.1/31-1.2)*2500,153.2258)]:check('G '+n,a,e,.001)
P,f,c,e,a=2.68,.0395,.2073,.0422,.0015  # c updated 2026-12-28 from .2075, reservation from 804185 to 804060: TGP tariff sheets 14-16, effective 2026-11-01
V=P*f/(1-f)+c+e+a
check('G5 fuel',1200000*f/(1-f),49349.30,.01);check('G5 V',V,.3612134,.0000001);check('G5 allin',P+V+804060/1200000,3.7112634,.0000001)
check('G5 tracker',9.2/629.2*100,1.46217,.00001)
for label,rr,Q,days,expected in [('A',.3,50000,151,2233464),('B',.55,50000,75,2048075),('C',.42,30000,151,1876110)]:
 i=.0675/365;check('G6 PV'+label,rr*Q*(1-(1+i)**(-days))/i,expected,1)
AP=.6*2.6638+.4*2.95;LP=.6*2.5771+.4*2.71;HP=.6*2.76+.4*3.3
check('G7 short',HP*(75000+75000*1.15+30000*1.3),595944)
check('G7 long',LP*(75000+75000*.85+30000*.7),420184.035,.001)
check('G7 TC',180000*(c+e+AP*f/(1-f)),65475.92,.01)
check('G8 daily',10000*2*.3361+6000*4*.3361,14788.4)
check('G11 Kirk',kirk(4.2,2.9,.0087*2+.0104*2.9,.6,.45,.7,.75,.05),1.3198,.0001)
loaded=174000*.98*23
for label,km,canal,price,expected in [('EU',8990,0,14.74,13.46484),('Asia',18544,1e6,15.56,13.50778)]:
 laden=km/(19.5*44.448);ballast=km/(20.9*44.448);rt=laden+ballast+4;y=1-.001*laden-.025;freight=(60000*rt+canal)/loaded;net=(price-.4)*y-freight
 print(f'G12 {label}: laden={laden:.7f},round={rt:.7f},yield={y:.7f},freight={freight:.7f},netback={net:.7f}')
 check('G12 '+label,net,expected,.00001)
 if label=='EU':check('G12 break-even',(1.15*2.78+freight)/y+.4,4.09565,.00001)
check('G13 carbon',22.38*116.65/2000,1.3053135,.0000001)
check('G13 offer',6.7*1.02*1.64+2.5,13.70776,.00001)
heat=22.45/163.45;oil=4.66/heat
check('G13 oil',oil,33.92771,.00001);check('G13 switchsteam',10.319/7*oil,50.01429,.00001);check('G13 switchCT',13.145/7*oil,63.71139,.00001)
check('T13 GRF',(21000*120+21100*80+21200*50+20900*40)/290,21048.27586,.00001)
check('T13 BF',21800*(.7*1.03+.2*1.08+.1*.96)*1.02,22969.788,.00001)
check('T14 flowbill',(.009382+.259986)*1e6*30+.332063*850000*30,16548646.5,.01)
check('T15 eta',1691.72932/3283.5*100,51.5221,.0001)

# Independently solve reserve system and test every dual with finite difference.
def reserve(load,req):
 # energy3, reserves3, shortages2
 costs=[20,35,80,1,2,3,300,1000]
 A=[];b=[]
 for i,P in enumerate([600,400,200]):
  row=np.zeros(8);row[i]=row[i+3]=1;A.append(row);b.append(P)
 row=np.zeros(8);row[3:]=-1;A.append(row);b.append(-req)
 eq=np.zeros((1,8));eq[0,:3]=1
 return linprog(costs,A_ub=A,b_ub=b,A_eq=eq,b_eq=[load],bounds=[(0,None)]*3+[(0,100),(0,100),(0,60),(0,50),(0,None)],method='highs')
for load,lam,mcp in [(700,35,3),(950,80,47),(1060,333,300),(1120,1033,1000),(1170,1077,1000)]:
 out=reserve(load,150);assert out.success
 check(f'R9 LMP {load}',out.eqlin.marginals[0],lam,.00001)
 check(f'R9 MCP {load}',-out.ineqlin.marginals[-1],mcp,.00001)
 check(f'R9 FDload {load}',(reserve(load+.001,150).fun-out.fun)/.001,lam,.0001)
 check(f'R9 FDreserve {load}',(reserve(load,150.001).fun-out.fun)/.001,mcp,.0001)

print(f'NEW REPORT CHECKS: {sum(r[-1] for r in rows)}/{len(rows)} passed')
if any(not r[-1] for r in rows):raise SystemExit(1)

# Published MISO scarcity example, independently formulated as a nested reserve LP.
c=[20,25,4,10,3,9,3,0,1100]
A=[];b=[]
for i in range(2):
 row=np.zeros(9);row[i]=row[2+i]=row[4+i]=row[6+i]=1;A.append(row);b.append(800)
for inds,target in [([2,3],50),([2,3,4,5],100),([2,3,4,5,6,7,8],150)]:
 row=np.zeros(9);row[inds]=-1;A.append(row);b.append(-target)
eq=np.zeros((1,9));eq[0,:2]=1
miso=linprog(c,A_ub=A,b_ub=b,A_eq=eq,b_eq=[1475],bounds=[(0,None)]*7+[(0,0),(0,None)],method='highs')
assert miso.success
check('R5 published MISO LMP',miso.eqlin.marginals[0],1117,.00001)
check('R5 published MISO G1',miso.x[0],675,.00001)
check('R5 published MISO shortage',miso.x[-1],25,.00001)

# Storage LP with monthly ratchets and independently built sparse coefficients.
F=np.array([2.60,2.62,2.75,2.90,2.92,2.90,2.95,3.30,3.90,4.20,4.05,3.45]);n=len(F)
df=np.exp(-.05*np.arange(1,n+1)/12);cost=np.r_[df*(F+.0087),-df*(F-.0087),np.zeros(n)]
Aeq=np.zeros((n,3*n));beq=np.zeros(n);Aub=[];bub=[]
for t in range(n):
 Aeq[t,t]=-.9896;Aeq[t,n+t]=1;Aeq[t,2*n+t]=1
 if t:Aeq[t,2*n+t-1]=-1
 row=np.zeros(3*n);row[t]=1
 if t:row[2*n+t-1]=.125
 Aub.append(row);bub.append(250000)
 row=np.zeros(3*n);row[n+t]=1
 if t:row[2*n+t-1]=-.35
 Aub.append(row);bub.append(100000)
bounds=[(0,None)]*(2*n)+[(0,1e6)]*(n-1)+[(0,0)]
storage=linprog(cost,A_ub=Aub,b_ub=bub,A_eq=Aeq,b_eq=beq,bounds=bounds,method='highs')
assert storage.success
check('G10 storage PV',-storage.fun,1076868,1)
check('G10 injections',sum(storage.x[:n]),1010509.30,.01)
check('G10 fixed',.0159*1e6*12+1.1643*15000*12,400374,.01)
print('G10 injection schedule',np.round(storage.x[:6],3).tolist())

# Toy net-billing battery; two one-hour periods, no capex, unit efficiency.
# Variables import[2], export[2], charge[2], discharge[2], end-SOC[2].
cost=[.3,.3,-.05,-.05,0,0,0,0,0,0]
eq=np.zeros((4,10));rhs=np.array([-2,1,0,0],dtype=float)
for t in range(2):
 eq[t,t]=1;eq[t,2+t]=-1;eq[t,4+t]=-1;eq[t,6+t]=1
 eq[2+t,8+t]=1;eq[2+t,4+t]=-1;eq[2+t,6+t]=1
 if t:eq[2+t,8+t-1]=-1
bat=linprog(cost,A_eq=eq,b_eq=rhs,bounds=[(0,None)]*4+[(0,1)]*5+[(0,0)],method='highs')
assert bat.success
check('U7 battery bill',bat.fun,-.05,.00001)

# ASDC example with four capacity blocks and ERCOT's AORDC in 1 MW steps.
# Curve changed 2026-12-28: the invented seven-step curve (LMP 75 at 53,800 MW, 1,060 at 57,500 MW) is replaced by
# Nodal Protocols 4.4.12(6), text of 2026-12-01, with ERCOT's parameters of 2025-09-22. Checked loads: 53,800 and 59,400 MW.
def aordc(R,VOLL=5000,mu=675,sigma=1524):
 return float(VOLL) if R<3000 else VOLL*(1-N((R-3000-mu)/sigma))
for args,row,end in [((5000,675,1524),[3355.43,2077.82,961.54,317.78,72.82,11.35,1.19,.08],10702),((2000,532,1634),[1255.26,774.56,368.97,130.94,33.80,6.25,.82,.08],10749)]:
 assert all(abs(aordc(1000*(k+3),*args)-e)<=.005 for k,e in enumerate(row))
 assert aordc(end,*args)>=.01>aordc(end+1,*args)
ds=[max(aordc(k),15) if k<=8600 else aordc(k) for k in range(1,10703)]  # $15 floor inside an illustrative 8,600 MW AS Plan
def asdc(load):
 caps=[50000,8000,1500,500];prices=[25,60,300,1000];n=8+len(ds)
 c=prices+[0]*4+[-x for x in ds]
 A=[];b=[]
 for j,P in enumerate(caps):
  row=np.zeros(n);row[j]=row[4+j]=1;A.append(row);b.append(P)
 eq=np.zeros((2,n));eq[0,:4]=1;eq[1,4:8]=1;eq[1,8:]=-1
 return linprog(c,A_ub=A,b_ub=b,A_eq=eq,b_eq=[load,0],bounds=[(0,None)]*8+[(0,1)]*len(ds),method='highs')
def asdc_lmp(load):  # cost of one more MW of load, before the cap at VOLL
 out=asdc(load);more=asdc(load+1);assert out.success and more.success
 return more.fun-out.fun,sum(out.x[4:8])
low=asdc_lmp(51800);assert abs(low[0]-75)<=.01 and abs(low[1]-8200)<=.001
for load,price,req in [(53800,303.89,6200),(59400,5300,600)]:
 lmp,held=asdc_lmp(load)
 check(f'R2 ASDC LMP before cap {load}',lmp,price)
 check(f'R2 ASDC reserves {load}',held,req,.00001)
print(f'FINAL NEW REPORT CHECKS: {sum(r[-1] for r in rows)}/{len(rows)} passed')
if any(not r[-1] for r in rows):raise SystemExit(1)
```
