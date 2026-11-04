---
id: talep-tarafi
track: rezerv
title: "Talep tarafı: Order 745 ve net fayda testi"
minutes: 20
status: taslak
as_of: 2026-11-01
updated: 2026-11-04
labs: []
sources:
  - title: "18 CFR 35.28, demand response compensation in energy markets"
    url: "https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-18?part=35&section=35.28"
    section: "(g)(1)(v)"
  - title: "FERC Order No. 745, 76 FR 16658, 2011-03-24, yürürlük 2011-04-25"
    url: "https://www.govinfo.gov/content/pkg/FR-2011-03-24/pdf/2011-6490.pdf"
    section: "76 FR 16671, dipnot 161"
  - title: "FERC v. Electric Power Supply Association, ABD Yüksek Mahkemesi, 2016-01-25"
    url: "https://www.law.cornell.edu/supremecourt/text/14-840"
    section: "Karar metni"
  - title: "William Hogan, demand response pricing, 2016-02-15 (ikincil kaynak)"
    url: "https://lmpmarketdesign.com/papers/Hogan_DR_pricing_021516.pdf"
    section: "LMP ve LMP eksi perakende fiyat"
  - title: "SPP Net Benefits Test Documentation and History, Mayıs 2012"
    url: "https://www.spp.org/documents/31617/Net%20Benefits%20Test%20Documentation%20and%20History.pdf"
    section: "Eğri formu, FAF, FAO, ek örnekler"
  - title: "SPP Net Benefit Test Results Summary, All Hours, Kasım 2026"
    url: "https://www.spp.org/documents/78008/Net%20Benefit%20Test%20Results%20Summary_All_hours_Nov2026.docx"
    section: "Aylık eşik serisi, Kasım 2025 ile Kasım 2026"
  - title: "SPP Net Benefits Test sayfası, 2026-11-01'de okundu"
    url: "https://www.spp.org/markets-operations/net-benefits-test/"
    section: "Aylık sonuçlar"
  - title: "PJM Manual 11: Energy and Ancillary Services Market Operations, Rev. 137, 2026-07-28"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf"
    section: "10.2.5, 10.3.4, PDF s. 191-192"
  - title: "PJM Manual 28: Operating Agreement Accounting, Rev. 104, 2026-03-01"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf"
    section: "11"
  - title: "PJM Operating Agreement, Schedule 1, sayfa yürürlüğü 2026-02-02, ER26-284-000"
    url: "https://www.pjm.com/pjmfiles/directory/merged-tariffs/oa.pdf"
    section: "3.3A.2, 3.3A.3, 3.3A.4"
  - title: "ISO-NE Market Rule 1, Section III.1, sayfa yürürlüğü 2026-11-01, ER26-105-000"
    url: "https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf"
    section: "III.1.10.1A, Demand Reduction Offers ve Demand Reduction Threshold Price, PDF s. 79"
  - title: "MISO BPM-026 Demand Response, r14"
    url: "https://cdn.misoenergy.org/BPM-026%20Demand%20Response49596.zip"
    section: "Net Benefits Price Threshold, maliyet dağıtımı"
  - title: "MISO BPM-002 Energy and Operating Reserve Markets, r26, 2025-09-30"
    url: "https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip"
    section: "Energy Offer Price Floor, DRR Type I ve II"
  - title: "NYISO Market Administration and Control Area Services Tariff"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "4.5.7.1"
  - title: "Monitoring Analytics, PJM State of the Market Q2 2026, Section 6"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec6.pdf"
    section: "Demand response gelirleri, ödeme yapısı, s. 488-489"
  - title: "Potomac Economics, 2025 State of the Market Report for MISO"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf"
    section: "s. xvi"
  - title: "Potomac Economics, 2025 State of the Market Report for ERCOT"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf"
    section: "s. 14, 37"
  - title: "PJM Inside Lines, Providing reliable electricity in a new reality, 2026-10-15"
    url: "https://insidelines.pjm.com/providing-reliable-electricity-in-a-new-reality/"
    section: "2026 demand response günleri"
  - title: "ISO-NE Day-Ahead LMP dosyası, 2026-10-01"
    url: "https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261001.csv"
    section: "Demand response zone satırları"
  - title: "PJM Data Miner"
    url: "https://dataminer2.pjm.com/list"
    section: "da_hrl_lmps, rt_hrl_lmps"
  - title: "Utility Dive, Google ve Voltus, PJM DR gelirleri, 2025 (ikincil kaynak)"
    url: "https://www.utilitydive.com/news/google-voltus-vpp-virtual-power-pjm/833717/"
    section: "523.5 milyon dolar"
  - title: "Utility Dive, FERC ve MISO LMR cezaları, 2026-10-28 (ikincil kaynak)"
    url: "https://www.utilitydive.com/news/ferc-miso-penalties-demand-side-resource-lmr/873006/"
    section: "Yeni cezalar, başlangıç 2027-06-01"
  - title: "RFF, US Electricity Markets 101 (ikincil kaynak)"
    url: "https://www.rff.org/publications/explainers/us-electricity-markets-101/"
    section: "ERCOT ve FERC yetkisi"
  - title: "lmpmarketdesign.com, demand response makaleleri (ikincil kaynak)"
    url: "https://lmpmarketdesign.com/demand_response.php"
    section: "Dinamik net fayda testi seçeneği, Harvey"
quiz:
  - q: "L = 100 MWh, P0 = 30 dolar/MWh, P1 = 29 dolar/MWh, d = 5 MWh. Hepsine yeni fiyat ödeniyor. Kalan yük için bu demand response dispatch'i net fayda mı, net maliyet mi?"
    choices: ["Net fayda, çünkü toplam ödeme 3,000 dolardan 2,900 dolara düştü", "Net maliyet, çünkü kalan yük MWh başına 30.53 dolar öder", "Net sıfır, çünkü fiyat düşüşünü DR ödemesi tam karşılar", "Net fayda, çünkü LMP düştü ve Order 745 ödemesi yalnız LMP'ye bağlıdır"]
    answer: 1
    why: "Doğru karşılaştırma, kalan 95 MWh'in eski ve yeni maliyetidir. Eski fiyatla 2,850 dolar, yeni durumda 2,900 dolar. MWh başına 2,900 / 95 = 30.53, yani 30'un üstünde. Test biçimiyle de aynı sonuç: (30 − 29) × 95 = 95, 29 × 5 = 145 ve 95 < 145. 3,000 dolarlık eski toplam, tüketilmeyen 5 MWh'i de sayar, bu yüzden yanlış kıyastır."
  - q: "Düzleştirilmiş arz eğrisinde x = 20 GW noktasında P = 40 dolar/MWh ve P' = 1.5 dolar/MWh/GW. Bu nokta eşiğin neresinde?"
    choices: ["Eşiğin altında, çünkü xP' = 30 ve bu P'den küçük", "Eşiğin üstünde, çünkü P pozitif ve eğri yükseliyor", "Tam eşikte, çünkü esneklik 1.5 ile eğim aynı", "Bu verilerle karar verilemez, gerçek saatlik LMP gerekir"]
    answer: 0
    why: "Eşik P(x) = xP'(x) noktasıdır. Burada xP' = 20 × 1.5 = 30, P = 40. Esneklik 40 / 30 = 1.33, yani 1'in üstünde. Fiyat miktardan daha az oranda düşer, billing unit etkisi fiyat faydasını yener. Net fayda bölgesi esnekliğin 1'in altına indiği yerden başlar."
  - q: "PJM'de bir ayın NBT değeri 30 dolar/MWh. Bir saatte zone'un day-ahead LMP'si 31 dolar/MWh ve CSP 8 MWh clear etti. Aynı zone'un real-time ortalama LMP'si 28 dolar/MWh. Ne olur?"
    choices: ["Kredi sıfırdır, çünkü real-time LMP eşiğin altında", "CSP 248 dolar alır ve bu zone'un alıcıları maliyet dağıtımına girmez", "CSP 248 dolar alır ve maliyeti bu zone'un alıcıları öder", "CSP 224 dolar alır, çünkü real-time fiyat day-ahead fiyatın yerine geçer"]
    answer: 1
    why: "İki ayrı test var. Kredi day-ahead LMP'ye bakar: 31 ≥ 30, yani 8 × 31 = 248 dolar. Dağıtım real-time ortalamaya bakar: 28 < 30, yani bu zone Z kümesine girmez ve kredi öteki uygun zone'lara dağılır. Clear olan miktardan sapma varsa o ayrıca real-time LMP ile uzlaşır."
  - q: "Bir olay saatinde CBL 1,000 kWh. Olaydan önceki pencerede müşterinin ortalaması 960 kWh, aynı saatlerin CBL ortalaması 900 kWh. Sayaç 750 kWh okuyor. LMP 80 dolar/MWh ve eşiğin üstünde. Ödeme kaç dolar?"
    choices: ["20.00 dolar", "24.80 dolar", "15.20 dolar", "60.00 dolar"]
    answer: 1
    why: "SAA = 960 − 900 = +60 kWh. Azaltım = 1,000 + 60 − 750 = 310 kWh = 0.310 MWh. Ödeme 0.310 × 80 = 24.80 dolar. 20.00 dolar SAA'yı atlar. Müşteri o gün normalinden fazla tüketiyorsa, düzeltme baseline'ı yukarı taşır. kWh'i MWh'e çevirmeyi unutmak da sık yapılan hatadır."
  - q: "SPP yöntemiyle bir teklif 40 dolar/MWh ve FAF = 0.8, yani çalışma ayında gaz daha ucuz bekleniyor. Düzeltilmiş teklif kaçtır?"
    choices: ["32.00 dolar/MWh, çünkü teklifin tamamı FAF ile çarpılır", "32.80 dolar/MWh, çünkü teklifin yüzde 10'u sabit kalır", "33.20 dolar/MWh, çünkü teklifin yüzde 85'i ölçeklenir", "40.00 dolar/MWh, çünkü geçmiş teklifler değişmez"]
    answer: 1
    why: "FAO = 0.1 × 40 + 0.9 × 0.8 × 40 = 32.80. Yüzde 10'luk kısım yakıta bağlı olmayan pay gibi durur. 33.20, PJM'in yüzde 85'lik kuralıdır ve SPP'ye ait değildir. 32.00 tüm teklifi ölçekler; ISO-NE'de ise tek tek teklif değil eşiğin kendisi endeks oranıyla çarpılır."
---

Demand response (DR), tüketicinin sistem istediğinde yükünü kısması ve bu kısıntının bir arz kaynağı gibi piyasada para kazanmasıdır. ABD'de kuralın omurgası FERC'in 2011 tarihli Order 745 kararıdır: RTO veya ISO, dengeleme yapabilen DR'a tam LMP öder, ama yalnız aylık bir test bunu maliyet etkin bulursa. Konu önemlidir, çünkü burada santral olmayan bir kaynağa enerji fiyatı ödenir ve bu paranın nereden çıktığı hesapla gösterilmelidir. PJM'de CSP'ler üzerinden akan DR ödemesi 2025'te 523.5 milyon dolardı. 2026'nın ilk yarısında 387.8 milyon dolara ulaştı ve bunun yüzde 85'i emergency DR idi. PJM 2026'da DR'ı dokuz gün çağırdı.

## Nasıl çalışır

DR teklif veren müşteri elektrik satmaz, tüketmediği elektrik için para alır. Teklifi müşteri ya da onu temsil eden bir aracı verir. PJM bu aracıya Curtailment Service Provider (CSP) der. Sistem kısıntıyı bir santral gibi dispatch eder, yük düşer ve LMP arz eğrisinde aşağı iner. Hesap üç soruya iner: ödeme yapılacak mı, kaç MWh için yapılacak, parayı kim verecek.

**Ödeme yapılacak mı.** 18 CFR 35.28(g)(1)(v) iki şart koyar. DR'ın "capability to balance supply and demand" olması gerekir ve ödeme, FERC'in kabul ettiği bir net benefits test ile "cost-effective" bulunmalıdır. Testin nedeni billing unit etkisidir. DR'a ödenen para kalan alıcılardan toplanır. Yük azaldığı için aynı toplam fatura daha az MWh'e bölünür. LMP'nin düşmesi alıcıya kazandırır, fatura tabanının daralması kaybettirir. İkisinin farkı testin konusudur.

**Eşik aylıktır.** Her RTO, ayın gerçek saatlerine bakmaz. Geçen yılın aynı ayındaki teklifleri alır, yakıt beklentisine göre ayarlar, düzgün bir arz eğrisi çıkarır ve bu eğride tek bir fiyat bulur. O fiyatın altındaki saatlerde fayda maliyeti karşılamaz. PJM (OA Schedule 1 3.3A.4), NYISO (MST 4.5.7.1), MISO ve ISO-NE değeri bir önceki ayın 15'ine kadar yayımlamak zorundadır. SPP'nin kendi 2012 belgesi aynı sınırı koyar, ama güncel Attachment AE metni okunmadı. CAISO'nun yayım kuralı da okunmadı, çünkü caiso.com 2026-11-04'te çözümlenmedi. Her durumda eşik, saatlik durumu göremeyen önceden konmuş bir kuraldır.

**Kaç MWh.** Sayaç yalnız tüketimi ölçer, kısıntıyı ölçmez. Kısıntı, müşterinin DR olmasa tüketeceği tahmini miktarla sayacın farkıdır. Bu tahmine customer baseline load (CBL) denir. Bütün ödeme bu karşı varsayıma dayanır.

**Parayı kim verir.** PJM'de DR enerji ödemesi LMP'nin içinde değildir, uplift olarak toplanır. Fatura, net fayda testini geçen zone'lardaki real-time alıcılara ve export'lara gider.

Hukuki tarafta FERC v. EPSA (2016-01-25) kararı FERC'in toptan piyasada DR ödemesini düzenleyebileceğini söyledi. Gerekçe, kuralın toptan ödemeyi yönetmesi ve FERC'in "has not regulated retail sales" olmasıdır. Karar, LMP eksi perakende fiyat yerine tam LMP ödemesini de ayakta tuttu.

::: dikkat
**Order 745, ABD'deki DR'ın tamamı değildir.** Bu test yalnız enerji piyasasındaki economic DR içindir. Paranın çoğu başka yerdedir. PJM'de 2026 ilk yarı DR gelirinin yüzde 85'i emergency DR'dan geldi. MISO'da DR'ın yaklaşık yüzde 95'i Load Modifying Resource'tur ve ancak emergency ilanından sonra kullanılabilir. MISO'nun bu kaynaklar için FERC'ten 2026-10-23'te büyük ölçüde onay alan yeni cezaları 2027-06-01'de başlıyor. ERCOT, FERC'in tarife yetkisi dışındadır ve yük orada ağırlıkla reserve ile çalışır: 2025 sonunda 505 non-controllable load resource 10,550 MW tutuyor, ortalama 1,480 MW RRS sağlıyordu. Kapasite tarafındaki DR, kapasite dersinin konusudur.
:::

## Hesap

### Billing unit etkisi ve net fayda şartı

::: formul
$$\text{Total}=(L-d)P_1+dP_1=LP_1,\qquad \text{Per MWh}=\frac{LP_1}{L-d}$$

$$\text{Net benefit}\iff \frac{LP_1}{L-d}<P_0\iff (P_0-P_1)(L-d)>P_1 d$$

$$\frac{P_0-P_1}{P_1}>\frac{d}{L-d},\qquad \frac{\Delta P}{P}>\frac{\Delta Q}{Q}\iff \varepsilon=\frac{P}{Q\,P'(Q)}<1$$
:::

| Terim | Anlam | Birim | Kaynak |
|---|---|---|---|
| $L$ | DR'dan önceki yük | MWh | SPP NBT belgesi |
| $d$ | Dispatch edilen DR | MWh | SPP NBT belgesi |
| $P_0$ | DR'dan önceki LMP | \$/MWh | SPP NBT belgesi |
| $P_1$ | DR sonrası LMP. Santrale de DR'a da bu ödenir | \$/MWh | 18 CFR 35.28(g)(1)(v) |
| $(P_0-P_1)(L-d)$ | Kalan yükün fiyattan kazancı. SPP'de $\Delta LIP\times$ tüketilen MWh | \$ | SPP NBT belgesi |
| $P_1 d$ | DR'a ödenen para. SPP'de $LIP_{new}\times CLR$, yani yeni fiyat çarpı kesilen yük | \$ | SPP NBT belgesi |
| $\varepsilon$ | Arzın fiyat esnekliği | birimsiz | Order 745 dipnot 161, SPP NBT belgesi |

Üçüncü satır dipnot 161'in cümlesidir. FERC, bir megavatlık azaltımın miktardan daha büyük yüzdeyle fiyat düşürdüğü noktayı arar. Satırın ilk parçası tam eşitliktir ve taban $L-d$'dir, $L$ değil. İkinci parça $d$ küçükken geçerlidir.

::: dikkat
**Yanlış kıyas: $LP_1$ ile $LP_0$.** $P_1<P_0$ ise bu kıyas her zaman tasarruf gösterir, dolayısıyla test olmaktan çıkar. $LP_0$, artık tüketilmeyen $d$ MWh'i de sayar. Doğru kıyas, kalan yükün $(L-d)P_0$ tutarı ile yeni fatura $LP_1$ arasındadır.
:::

### Aylık eşik

Eşik, net fayda koşulunun tam sınırıdır. Yük tarafının MWh başına maliyeti $L\,P(x)/x$ biçimindedir, o yüzden kritik nokta $P(x)/x$'in en küçük olduğu yerdir.

::: formul
$$P(x)=A+Bx+Cx^2+Dx^3+e^{Fx+G}$$

$$P(x^*)=x^*\,P'(x^*)\qquad\Longleftrightarrow\qquad \varepsilon(x^*)=1$$

$$FAF=\frac{\text{Futures for study month}}{\text{Avg spot in reference month}},\qquad FAO=0.1\,O+0.9\,FAF\cdot O$$

$$DRTP=P_{th}\times\frac{FPI_c}{FPI_h}$$
:::

| Terim | Anlam | Birim | Kaynak |
|---|---|---|---|
| $x$ | Arz eğrisinde kümülatif miktar | GW | SPP NBT belgesi |
| $P(x)$ | Düzleştirilmiş arz eğrisi | \$/MWh | SPP NBT belgesi, PJM M11 10.3.4 |
| $A,B,C,D,F,G$ | Regresyon katsayıları. SPP'nin formu üçüncü derece polinom artı üstel terimdir | $x$ birimine bağlı | SPP NBT belgesi |
| $x^*$ | Eşik miktarı | GW | PJM M11 10.3.4: "the price elasticity of supply is equal to 1" |
| $P(x^*)$ | Eşik fiyatı, yani ayın tek değeri | \$/MWh | PJM M11 10.3.4 |
| $O$ | Referans ayındaki teklif | \$/MWh | SPP NBT belgesi |
| $FAF$ | Fuel adjustment factor: çalışma ayı futures fiyatı bölü referans ayı spot ortalaması | birimsiz | SPP NBT belgesi |
| $FAO$ | Yakıta göre ayarlanmış teklif. SPP katsayıları 2012 belgesinden | \$/MWh | SPP NBT belgesi |
| $P_{th}$ | ISO-NE'nin geçmiş eğriden bulduğu eşik | \$/MWh | ISO-NE MR1 III.1.10.1A |
| $FPI_h$ | Geçen yılın aynı ayının yakıt fiyat endeksi | endeks | ISO-NE MR1 III.1.10.1A |
| $FPI_c$ | Güncel ayın yakıt fiyat endeksi | endeks | ISO-NE MR1 III.1.10.1A |

PJM adımları M11 10.3.4'te altı maddedir:

1. Geçen yılın aynı takvim ayının tekliflerini al.
2. Yakıt oranını bul: çalışma ayı forward bölü referans ayı spot. Gazda Henry Hub, No. 2 yağda New York Harbor, kömürde yüzde 20 Powder River, yüzde 50 Northern Appalachia ve yüzde 30 Central Appalachia karışımı kullanılır. Oranı her teklifin yüzde 85'ine uygula.
3. Günlük arz eğrilerini kur.
4. Tek bir aylık eğriye ortala.
5. Non-linear least squares ile düzleştir.
6. Arz esnekliğinin 1 olduğu noktayı bul.

M11 metninde "reference spot to study forward" ifadesi geçer, ama kılavuzun kendi örneği forward bölü spot kullanır. Bu derste örnekteki yön esas alındı.

| Piyasa | Adı | Yakıt ayarı | Ölçeklenen pay | Eşiğin altında | Kaynak |
|---|---|---|---|---|---|
| PJM | Net Benefits Threshold | Forward bölü spot, üç yakıt | Teklifin %85'i | Day-ahead LMP altındaysa "will not be compensated" | M11 10.3.4, M28 11 |
| SPP | Demand Reduction Threshold Price | Futures bölü spot: kömür, gaz, yağ | Teklifin %90'ı | Attachment AE metni okunmadı | SPP NBT belgesi |
| ISO-NE | Demand Reduction Threshold Price | Gaz ve heating oil endekslerinin küçüğü | Eşiğin tamamı | Eşikten düşük teklif, LMP hesabında eşiğe eşit sayılır | MR1 III.1.10.1A |
| MISO | Net Benefits Price Threshold | Okunmadı | Okunmadı | DRR Type I ve II için Energy Offer Price Floor. Maliyet DRR'ın arkasındaki LSE'ye kalır | BPM-026 r14, BPM-002 r26 |
| NYISO | Monthly Net Benefit Threshold | "changes in fuel prices" | Belirtilmemiş | "not cost-effective" | MST 4.5.7.1 |

ISO-NE eşiği bir önceki ayın 15'ine kadar, kullandığı endeks değerleriyle birlikte yayımlar. Endeksler, yürürlük ayından önceki ayın başlangıcından üç iş günü önce hesaplanır. MISO da aynı 15. gün sınırını kullanır. PJM ("no later than the 15th day of the preceding calendar month", OA Schedule 1 3.3A.4) ve NYISO ("by the 15th of the preceding month", MST 4.5.7.1) da öyle. SPP için bu sınır tarife metninden değil, 2012 tarihli Net Benefits Test belgesinden gelir.

### PJM CBL: kaç MWh azaltıldı

Aşağıdaki biçim bir hafta içi olayı içindir. Birim kWh'tir.

::: formul
$$CBL_h=\frac14\sum_{d\in D^{4}}L_{d,h}$$

$$SAA=\frac13\sum_{h\in W}L^{event}_{h}-\frac13\sum_{h\in W}CBL_h$$

$$Red_h=CBL_h+SAA-L^{meter}_h$$
:::

| Terim | Anlam | Birim | Kaynak |
|---|---|---|---|
| $D^4$ | Son 45 gün içindeki en yakın 5 uygun hafta içi gününden, olay saatlerindeki kullanımı en yüksek 4'ü | gün kümesi | OA Sch. 1 3.3A.2 |
| Hariç günler | NERC tatilleri, hafta sonları, olay günleri ve beş gün ortalamasının %25'inin altında kalan günler | | OA Sch. 1 3.3A.2 |
| $L_{d,h}$ | $d$ gününün $h$ saatindeki tüketimi | kWh | OA Sch. 1 3.3A.2 |
| $CBL_h$ | $h$ saati için baseline | kWh | OA Sch. 1 3.3A.2 |
| $W$ | Olay başlamadan 1 saat önce biten 3 saatlik pencere | saat kümesi | OA Sch. 1 3.3A.3 |
| $L^{event}_h$ | Olay gününde pencere saatlerindeki tüketim | kWh | OA Sch. 1 3.3A.3 |
| $SAA$ | Symmetric Additive Adjustment: olay günündeki olay öncesi seviyeye göre baseline düzeltmesi | kWh | OA Sch. 1 3.3A.3, M11 10.2.5 |
| $L^{meter}_h$ | Olay saatindeki sayaç değeri | kWh | OA Sch. 1 3.3A.2 |
| $Red_h$ | Ödemeye esas azaltım | kWh | OA Sch. 1 3.3A.2 |

Hafta sonu ve tatillerde en yüksek 3 günün 2'si kullanılır. M11 10.2.5 bu yönteme "3 Day Type with Symmetric Additive Adjustment" der ve baseline hatasının göreli ölçüsü RRMSE için yüzde 20 üst sınır koyar. Yöntemin bu sayfası 2026-02-02'de ER26-284-000 ile yürürlüğe girdi. Kullanım sıralamasının olay saatleri üzerinden yapılması, "average daily event period usage" ifadesinin yorumudur. MISO, NYISO, ISO-NE ve SPP baseline kuralları bu derste işlenmedi.

### PJM kredi ve maliyet dağıtımı

::: formul
$$Credit=\begin{cases}Q^{DA}\cdot LMP^{DA} & LMP^{DA}\ge NBT\\ 0 & \text{otherwise}\end{cases}$$

$$Charge_p=\text{Total Credits}\times\frac{Load_p+Exports_p}{\sum_{z\in Z}Load_z+Exports},\qquad Z=\{z:\ \overline{LMP}^{RT}_z> NBT\}$$
:::

| Terim | Anlam | Birim | Kaynak |
|---|---|---|---|
| $Q^{DA}$ | Day-ahead'de clear olan azaltım | MWh | M28 11 |
| $LMP^{DA}$ | Geçerli zonal veya aggregate day-ahead LMP | \$/MWh | M28 11 |
| $NBT$ | O ayın Net Benefits Threshold değeri | \$/MWh | M11 10.3.4, M28 11 |
| $Load_p$ | Katılımcı $p$'nin uygun zone'lardaki real-time yükü | MWh | M28 11 |
| $Exports_p$ | Katılımcı $p$'nin real-time export'u | MWh | M28 11 |
| $Z$ | Real-time ortalama LMP'si eşiğin üstünde olan zone'lar | zone kümesi | M28 11 |
| $Charge_p$ | Katılımcıya kesilen pay | \$ | M28 11 |

Day-ahead programından sapan miktar real-time LMP ile uzlaşır. Piyasalar burada ayrılır. PJM eşiğin altında hiç ödemez. MISO DR'ı dispatch etmeye devam eder ama maliyeti taşıyanı değiştirir: LMP eşikteyse veya üstündeyse fayda gören Reserve Zone'lardaki real-time alıcılar öder, altındaysa DRR'ın arkasındaki LSE öder.

M11 Rev. 136 economic DR parametrelerini ER24-3135 ile, Rev. 137 ise regulation-only economic load response kurallarını ER26-846 ile değiştirdi. Bu ikinci kuralı FERC 2026-05-05'te onayladı. İki revizyonun bu derste kullanılan metne etkisi madde madde karşılaştırılmadı.

::: dikkat
**LMP, müşterinin kazancının tamamı değildir.** Müşteri kısınca o MWh için perakende faturası da düşer. Örnek olarak perakende enerji fiyatı \$70/MWh ve LMP \$62/MWh ise müşterinin kısma teşviki \$132/MWh olur. LMP eksi perakende fiyat ödemesini savunanların itirazı buradan çıkar. Order 745 ve FERC v. EPSA tam LMP'yi korudu. Ödeme CBL'e bağlı olduğu için baseline hatası da doğrudan paraya dönüşür.
:::

## Örnek

::: ornek
**1. Billing unit etkisi, SPP'nin kendi ek örneği.** Bu sayılar piyasa verisi değil, SPP'nin yayımladığı öğretici durumlardır.

| | Durum 1 | Durum 2 |
|---|---:|---:|
| $L$, MWh | 90 | 100 |
| $P_0$, \$/MWh | 40 | 50 |
| $P_1$, \$/MWh | 38 | 45 |
| $d$, MWh | 5 | 5 |
| Kalan yük $L-d$, MWh | 85 | 95 |
| Santrale ödenen $(L-d)P_1$, \$ | 3,230 | 4,275 |
| DR'a ödenen $dP_1$, \$ | 190 | 225 |
| Toplam $LP_1$, \$ | 3,420 | 4,500 |
| MWh başına, \$ | 40.24 | 47.37 |
| Kalan yükün eski faturası $(L-d)P_0$, \$ | 3,400 | 4,750 |
| Fatura değişimi, \$ | +20 | −250 |
| $(P_0-P_1)(L-d)$, \$ | 170 | 475 |
| $P_1 d$, \$ | 190 | 225 |
| Fiyat değişimi $(P_0-P_1)/P_1$ | %5.26 | %11.11 |
| Miktar değişimi $d/(L-d)$ | %5.88 | %5.26 |
| Sonuç | **Net maliyet** | **Net fayda** |

Durum 1'de LMP düştü, ama kalan yük \$20 fazla ödedi. 170 < 190. Durum 2'de kalan yük \$250 kazandı. 475 > 225. İki durumun farkı arz eğrisinin eğimidir, çünkü $d$ ikisinde de 5 MWh'tir.
:::

::: ornek
**2. Eşiği bulmak, sentetik eğri.** Arz fiyatları uydurmadır, gerçek bir ayın eğrisi değildir. Katsayılar $x$ GW iken: $A=10.96$, $B=0.940$, $C=-0.0394$, $D=0.00176$, $F=0.3627$, $G=-6.687$.

Kök bulma $P(x)-xP'(x)=0$ denklemini çözer. Tek kök çıkar.

$$x^*=17.60\ \text{GW},\qquad P(x^*)=25.63\ \text{\$/MWh},\qquad P'(x^*)=1.4564$$

Sağlama: $x^*P'(x^*)=25.63$, esneklik 1.0000. Ayrıca $P(x)/x$ ızgarada en küçük değerini 17.60 GW'ta alır ve bu değer 1.4564'tür. Yani eşikte orijinden çizilen doğru eğriye teğet olur.

| $x$, GW | $P$, \$/MWh | $P'$ | $xP'$ | $\varepsilon$ | Bölge |
|---:|---:|---:|---:|---:|---|
| 10.0 | 18.23 | 0.697 | 6.97 | 2.615 | Eşik altı |
| 14.6 | 22.01 | 1.005 | 14.68 | 1.500 | Eşik altı |
| 17.6 | 25.63 | 1.456 | 25.63 | 1.000 | Eşik |
| 20.6 | 31.18 | 2.352 | 48.46 | 0.644 | Eşik üstü |
| 28.0 | 77.12 | 14.513 | 406.36 | 0.190 | Eşik üstü |

İşareti gerçek bir azaltımla sına. $d=50$ MW alınır.

| $L$, GW | $P_0$ | $P_1$ | Yükün MWh maliyeti | Fark | $(P_0-P_1)(L-d)$ | $P_1 d$ |
|---:|---:|---:|---:|---:|---:|---:|
| 14.6 | 22.012 | 21.961 | 22.037 | +0.025 | \$729 | \$1,098 |
| 20.6 | 31.181 | 31.064 | 31.140 | −0.041 | \$2,406 | \$1,553 |

İşaret, teorinin dediği gibi eşikte değişir.
:::

::: ornek
**3. Yakıt ayarı, örnektir.** $O$ = \$30/MWh ve $FAF$ = 1.2 al.

| Kural | Hesap | Sonuç, \$/MWh |
|---|---|---:|
| SPP | 0.1 × 30 + 0.9 × 1.2 × 30 | 35.40 |
| PJM | 0.15 × 30 + 0.85 × 1.2 × 30 | 35.10 |
| Hepsini ölçekleseydin | 1.2 × 30 | 36.00 |

ISO-NE teklif değil eşik ölçekler. Geçmiş eşik \$30 ve endeks oranı 1.2 ise $DRTP$ = \$36.00/MWh olur.
:::

::: ornek
**4. Gerçek seri: SPP eşikleri.** Bu sayılar gerçektir. Referans ay Kasım 2024 ile Kasım 2025 arası, çalışma ayı Kasım 2025 ile Kasım 2026 arasıdır. Bütün saatler, \$/MWh.

| Kas-25 | Ara-25 | Oca-26 | Şub-26 | Mar-26 | Nis-26 | May-26 | Haz-26 | Tem-26 | Ağu-26 | Eyl-26 | Eki-26 | Kas-26 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 35.13 | 41.30 | 34.96 | 32.24 | 35.20 | 39.50 | 54.53 | 41.25 | 31.24 | 36.52 | 25.19 | 32.48 | **29.18** |

On üç değerin ortalaması \$36.06. En düşük \$25.19, en yüksek \$54.53, oran 2.16 kat. Kasım 2026 için SPP'nin ölçütü \$29.18'dir. Eşik bir yıl içinde iki katından fazla oynuyor.
:::

::: ornek
**5. CBL'den dolara, örnektir.** Bütün sayılar temsilidir. Olay HE15 ve HE16, başlangıç 14:00. Pencere $W$ bu yüzden HE11 ile HE13 arasıdır.

| Gün | HE11 | HE12 | HE13 | HE14 | HE15 | HE16 | Olay ortalaması |
|---|---:|---:|---:|---:|---:|---:|---:|
| G1 | 900 | 950 | 980 | 1,000 | 1,020 | 1,010 | 1,015.0 |
| G2 | 860 | 900 | 930 | 950 | 970 | 960 | 965.0 |
| G3 | 880 | 930 | 960 | 990 | 1,000 | 995 | 997.5 |
| G4 | 700 | 720 | 740 | 760 | 770 | 765 | 767.5 |
| G5 | 890 | 940 | 970 | 995 | 1,015 | 1,005 | 1,010.0 |

**a. Günleri seç.** Beş günün olay ortalaması 951.0 kWh, %25 sınırı 237.75. Hiçbir gün elenmez. En düşük olan G4 düşer.

**b. CBL.** Kalan dört günün ortalaması:

| HE11 | HE12 | HE13 | HE14 | HE15 | HE16 |
|---:|---:|---:|---:|---:|---:|
| 882.50 | 930.00 | 960.00 | 983.75 | 1,001.25 | 992.50 |

**c. SAA.** Olay günü pencerede 920, 960 ve 1,000 kWh tüketim var, ortalama 960.00. CBL'in pencere ortalaması 924.17. SAA = 960.00 − 924.17 = +35.83 kWh.

**d. Azaltım.** Sayaç HE15'te 700, HE16'da 720 kWh okuyor.

| Saat | $CBL_h$ | $SAA$ | $L^{meter}_h$ | $Red_h$, kWh | LMP, \$/MWh | Ödeme, \$ |
|---|---:|---:|---:|---:|---:|---:|
| HE15 | 1,001.25 | 35.83 | 700 | 337.08 | 85 | 28.65 |
| HE16 | 992.50 | 35.83 | 720 | 308.33 | 92 | 28.37 |
| Toplam | | | | 645.42 | | 57.02 |

LMP'lerin NBT'nin üstünde olduğu varsayılır. SAA olmasaydı azaltım 301.25 ve 272.50 kWh, ödeme \$50.68 olurdu. Fark \$6.34'tür.

**e. Day-ahead programıyla uzlaşma.** Aynı müşteri day-ahead'de HE15 için 0.300 MWh'i \$80'den, HE16 için 0.350 MWh'i \$88'den clear etsin. İki saat de eşiğin üstünde.

| Saat | Day-ahead kredi, \$ | Sapma, MWh | RT LMP, \$/MWh | Dengeleme, \$ | Saat toplamı, \$ |
|---|---:|---:|---:|---:|---:|
| HE15 | 24.00 | +0.03708 | 85 | +3.15 | 27.15 |
| HE16 | 30.80 | −0.04167 | 92 | −3.83 | 26.97 |
| Toplam | | | | | 54.12 |

HE16'da müşteri eksik kaldı. Eksik miktarı real-time fiyatla geri almış gibi uzlaşır.
:::

::: ornek
**6. Kredi ve dağıtım, örnektir.** Bir saatte 10 MWh, \$62'den clear oldu. NBT \$30.

$Credit$ = 10 × 62 = \$620. LMP \$25 olsaydı PJM'de kredi \$0 olurdu. MISO'da bu durumda 10 MWh'in \$250'si DRR'ın arkasındaki LSE'ye kalırdı.

Real-time ortalaması eşiğin üstünde olan iki zone'da yük 18,000 ve 12,000 MWh, toplam 30,000 MWh. Üçüncü zone'da 10,000 MWh var ama ortalama eşiğin altında, bu yüzden paydaya girmez. 1,200 MWh'lik katılımcının payı %4.

$$Charge_p=620\times\frac{1{,}200}{30{,}000}=\$24.80$$

Üçüncü zone yanlışlıkla paydaya girseydi sonuç \$18.60 çıkardı.
:::

::: dikkat
**Aylık eşik saati görmez.** Eşik tek bir aylık eğriden çıkar. Bir saatin LMP'si eşiğin üstünde olabilir ama o saatin yerel arz eğrisi düz olabilir, bu durumda gerçek billing unit hesabı net maliyet verir. FERC 2011'de RTO'lardan daha dinamik bir test seçeneğini de incelemelerini istedi. Eşiği geçmek ödemeye hak kazandırır, o saatte alıcının kazandığını kanıtlamaz.
:::

::: dikkat
**Kredi ve dağıtım farklı fiyata bakar.** Kredi $LMP^{DA}$ ile test edilir, dağıtım kümesi $Z$ ise real-time ortalamayla kurulur. Bir zone'un DR'ı kredi alırken aynı zone dağıtımın dışında kalabilir.
:::

## Veride nerede görürsün

::: veri
**SPP.** [Net Benefits Test sayfası](https://www.spp.org/markets-operations/net-benefits-test/) ayda bir sonuç yayımlar. Dosya: `Net Benefit Test Results Summary_All_hours_Nov2026.docx`. Alan: aylık eşik, bütün saatler, \$/MWh. Kasım 2026 değeri \$29.18.

**PJM.** Eşik pjm.com'da yayımlanır. Karşılaştıracağın fiyat Data Miner 2'de `da_hrl_lmps` ve `rt_hrl_lmps` feed'lerindedir: saatlik, `pnode_id` bazında, enerji, congestion ve loss sütunlarıyla. Kredi ve dağıtım tutarları ise katılımcının settlement statement'ında kalır, kamuya açık değildir. CBL girdileri de özeldir. Kamuya açık toplam için [Monitoring Analytics Section 6](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec6.pdf) raporuna bak: DR gelirleri, emergency payı ve ödeme yapısı orada.

**MISO.** NBPT, market settlements başlığı altında ve önceki ayın 15'ine kadar yayımlanır.

**ISO-NE.** Eşik endeks değerleriyle birlikte sitede, önceki ayın 15'ine kadar yayımlanır. DR fiyat noktaları day-ahead LMP dosyasındadır: `WW_DALMP_ISO_20261001.csv` içinde 2026-10-01 için 1,207 konumun 20'si demand response zone'dur.
:::
