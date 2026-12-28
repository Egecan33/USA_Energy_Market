---
id: sanal-islemler
track: ftr
title: "Sanal teklifler: INC, DEC, UTC"
minutes: 30
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: [sanal-teklif]
sources:
  - title: "Monitoring Analytics, PJM Q2 2026 State of the Market Report, Section 3"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf"
    section: "s. 245-246 (INC, DEC, UTC kârı ve uplift), Tablolar 3-31, 3-46, 3-47, 3-49, PDF s. 44, 47-51, 70, 73, 75-76"
    date: "2026"
  - title: "Monitoring Analytics, PJM Q2 2026 State of the Market Report, Section 4"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec4.pdf"
    section: "Tablo 4-13 (PDF s. 16), Tablo 4-14 (PDF s. 17)"
    date: "2026"
  - title: "Monitoring Analytics, PJM Q3 2026 State of the Market Report, Section 4"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec4.pdf"
    section: "s. 340, Tablo 4-15 (ocak-eylül oranları), Tablo 4-16"
    date: "2026"
  - title: "Monitoring Analytics, PJM Q2 2026 State of the Market Report, Section 1"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf"
    section: "PDF s. 36 (UTC, INC ve DEC kısıtlama önerileri), PDF s. 37-38 (2026-05-26 UTC kârı)"
    date: "2026"
  - title: "Monitoring Analytics, PJM Q2 2026 State of the Market Report, Section 13"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf"
    section: "PDF s. 79 (false arbitrage)"
    date: "2026"
  - title: "PJM Manual 28: Operating Agreement Accounting, Rev. 105"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf"
    section: "§3.8, §5.3.1, §5.3.2.1-§5.3.2.5, §5.3.6, §8.2.1, §8.2.2, §9.2.2; Rev. 84 notu (EL14-37)"
    date: "2026-12-01"
  - title: "PJM Manual 11: Energy & Ancillary Services Market Operations, Rev. 138"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf"
    section: "§2.3.2.2 (3,000 segment), §2.3.2.3 (UTC toplam LMP farkıyla temizlenir)"
    date: "2026-12-01"
  - title: "PJM Operating Agreement, Schedule 1"
    url: "https://www.pjm.com/pjmfiles/directory/merged-tariffs/oa.pdf"
    section: "§1.10.1A(c-1), (c-2), (c-3), damga 2026-12-01, dosya ER26-3759-000"
    date: "2026-12-01"
  - title: "PJM Manual 29: Billing, Rev. 32"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m29.pdf"
    section: "Operating Reserve (Day-ahead) ve (Balancing) fatura kalemleri"
    date: "2025-05-21"
  - title: "PJM Data Miner 2 API Guide"
    url: "https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf"
    section: "da_hrl_lmps, rt_hrl_lmps, rt_fivemin_hrl_lmps, hrl_da_incs_decs, day_inc_dec_utc, prelim_or_rates alanları; arşiv süreleri"
  - title: "MISO BPM-005 Market Settlements r29 ve MS-OP-029 r61"
    url: "https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip"
    section: "MS-OP-029 B.11, B.13, D.14, D.17 (s. 128-129, 287-307, 323); BPM-005 §2.8.3"
    date: "2026-11-11"
  - title: "MISO BPM-002 Energy and Operating Reserve Markets, r27"
    url: "https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip"
    section: "Attachment B §4.1 (amaç fonksiyonu), §4.2.5.1 (day-ahead denge denklemi), s. 124-125"
    date: "2026-09-30"
  - title: "SPP Integrated Marketplace Settlements Calculation Guide 3.1"
    url: "https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip"
    section: "§2.6.3, §2.7.3"
    date: "2026-09-18"
  - title: "SPP Integrated Marketplace Protocols 121"
    url: "https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip"
    section: "§4.2.2.6, s. 142 (Virtual Energy Offer verilebilen Settlement Location'lar)"
    date: "2026-11-03"
  - title: "SPP Markets Public Data Guide and Samples v36"
    url: "https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip"
    section: "Virtual Clearing by MOA, DA-VC örnek dosyası"
    date: "2026-09-17"
  - title: "NYISO Market Services Tariff"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "Tanımlar, §4.5.1, §4.5.4, §6.3"
    date: "2025-10-31"
  - title: "ISO-NE Market Rule 1"
    url: "https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf"
    section: "Scheduling kuralları madde (k) Virtuals, III.3.2.1(a), (d), (f), (g), PDF s. 80, 120-126"
    date: "2026-11-01"
  - title: "Potomac Economics, 2025 State of the Market Report for MISO"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf"
    section: "Tablo 2, Tablo 3, s. 36-37, PDF s. 14, 62-63, öneri 2012-5"
    date: "2026-07"
  - title: "Potomac Economics, 2025 State of the Market Report for ERCOT"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf"
    section: "s. 54-55 (PTP Obligation, PDF s. 76-77), PDF s. 74, 160-162 (virtual AS), öneri 2020-4"
    date: "2026-06"
  - title: "Potomac Economics, ISO-NE 2025 External Market Monitor Report"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf"
    section: "s. 24, Tablo 2"
    date: "2026-06"
  - title: "SPP Market Monitoring Unit, 2025 Annual State of the Market Report"
    url: "https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf"
    section: "s. 79"
    date: "2026"
  - title: "Jha ve Wolak, Can Forward Commodity Markets Improve Spot Market Performance?, AEJ: Policy, 2023"
    url: "https://doi.org/10.1257/pol.20200234"
    section: "Özet, 15(2), s. 292-330 (yayıncı sayfasından)"
    date: "2023-05"
  - title: "ERCOT api-specs, pubapi-apim-api.json"
    url: "https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json"
    section: "NP3-909-ER, NP3-966-ER, NP4-194-CD (PTP Obligation teklif ve ödülleri)"
quiz:
  - q: "PJM Doğu bölgesinde 20 MW INC. DA LMP 40.00 $/MWh, 12 aralığın RT ortalaması 36.50 $/MWh. Uplift oranı 3.121 $/MWh. İdari ücret yok. Net kâr kaç dolar?"
    choices: ["7.58", "70.00", "132.42"]
    answer: 0
    why: "INC, DA'da satar ve RT'de geri alır. Brüt 20 × (40.00 − 36.50) = 70.00 dolar. Uplift 20 × 3.121 = 62.42 dolar. Net 7.58 dolar. 3.50 dolarlık farkın neredeyse tamamını uplift yedi. 132.42, uplift'i maliyet yerine gelir sayınca çıkar."
  - q: "Aynı düğümde DA LMP 62.40 $/MWh. INC ve DEC uplift oranı 3.121 $/MWh. Hangi RT kapanış aralığında iki taraf da net kâr etmez?"
    choices: ["62.40 tek noktası", "59.28 ile 65.52 arası", "55.09 ile 62.40 arası"]
    answer: 1
    why: "INC ancak RT kapanış 62.40 − 3.121 = 59.28 altındaysa kazanır. DEC ancak RT kapanış 62.40 + 3.121 = 65.52 üstündeyse kazanır. Aradaki bant 6.24 dolar genişliğindedir. Uplift olmasa bant tek nokta olurdu."
  - q: "100 MW UTC için bid 5 $/MWh. Day-ahead'de varış eksi kaynak farkı 8 $/MWh çıkıyor. Real-time farkı 30 $/MWh oluyor. Kâr ne olur, uplift hariç?"
    choices: ["0, çünkü işlem temizlenmez", "2,200 dolar", "2,500 dolar"]
    answer: 0
    why: "Bid, ödenmeye razı olunan en yüksek DA farkıdır. 8, 5'in üstünde olduğu için işlem temizlenmez, pozisyon açılmaz ve RT farkının önemi kalmaz. 2,200 dolar, 100 × (30 − 8) ile işlem temizlenseydi kazanılacak tutardır. 2,500 dolar ise bid'i fiyat sanma hatasıdır: temizlenen işlem de bid üzerinden değil, DA farkı üzerinden uzlaşır."
  - q: "2026 ilk yarı ortalamalarıyla, PJM Doğu'da aynı iki noktayı bağlayan pozisyon için MWh başına uplift nedir?"
    choices: ["UTC 6.242, ayrı INC artı DEC 2.246", "İkisi de 3.121", "UTC 2.246, ayrı INC artı DEC 6.242"]
    answer: 2
    why: "UTC, yalnız varış noktasında ve DEC gibi sayılır, ama LOC ile canceled resources oranlarını ödemez: 0 + 1.288 + 0.958 = 2.246. Ayrı INC ve ayrı DEC ise her biri 3.121 öder, toplam 6.242. Aynı fiyat farkı için 100 MW'ta fark 399.60 dolardır."
  - q: "Bir LSE aynı zone'da 100 MW day-ahead yük ve 30 MW DEC temizledi. Saat boyu gerçek yük 125 MW. Çekiş sapması formülüne göre uplift tabanı kaç MWh olur?"
    choices: ["5", "25", "30"]
    answer: 0
    why: "Formül lokasyon içinde netleşir: |100 + 30 − 125| = 5 MWh. DEC olmasa sapma 25 MWh olurdu. Tek başına duran 30 MW DEC ise tamamen sapmadır. Aynı DEC, eksik programlanmış yükün yanında tabanı düşürür, yalnız başına tabanı artırır."
---

Sanal teklif (virtual bid), arkasında santral ya da yük olmayan bir day-ahead (DA) pozisyonudur. PJM'de üç biçimi vardır. INC (increment offer) DA'da satar ve real-time (RT) piyasada geri alır. DEC (decrement bid) DA'da alır ve RT'de geri satar. UTC (up-to congestion transaction) aynı MW ile bir noktada satar, başka noktada alır. Kazanç, DA ile RT fiyatı arasındaki farktır. Konu iki nedenle önemlidir. Birincisi, sanal teklif fiziksel tekliflerle aynı DA temizlemesine girer ve fiyatı oynatır. 2025'te MISO'da virtual talep de virtual arz da yükün yüzde 15.5'i kadardı. İkincisi, işlemin kârlı olup olmadığını çoğu zaman fiyat farkı değil uplift belirler. 2026'nın ilk yarısında PJM Doğu'da bir INC'nin ödediği günlük oranların ortalaması 3.121 dolar/MWh idi. Bu, birçok fiyat farkından büyüktür.

## Nasıl çalışır

### Pozisyon kendiliğinden kapanır

ABD piyasaları iki aşamada uzlaşır. DA'da temizlenen MW, DA LMP'siyle ödenir. RT'de fiili MW ile DA MW arasındaki fark, RT LMP'siyle ödenir. Sanal işlemde fiili MW sıfırdır. Bu yüzden DA pozisyonunun tamamı RT'de sapma olarak görünür ve ters yönde kapanır. Trader teslimat yapmaz, kapanış emri vermez.

MISO bunu açık yazar: RT sanal hacmi, DA hacminin eksi birle çarpımıdır ("multiplied by minus one"). SPP'nin uzlaştırma formülü de aynısını yapar: RT tutarı, temizlenen DA miktarı çarpı RT LMP çarpı −1'dir.

Karşı taraf bir kişi değildir, piyasanın kendisidir. Kâr etmek için geçilecek eşik (hurdle) uplift ve idari ücretlerdir.

### Day-ahead'de nasıl temizlenir

Sanal teklifler DA enerji dengesine fiziksel tekliflerle birlikte girer. MISO'nun denge kısıtı virtual supply ve virtual demand terimlerini açıkça taşır. INC bir arz teklifi gibi davranır, DEC bir talep teklifi gibi. ISO-NE de Decrement Bid'i Day-Ahead Load Obligation, Increment Offer'ı Day-Ahead Generation Obligation sayar.

PJM'in sınırları şunlardır (Operating Agreement damgası 2026-12-01):

- INC ve DEC, hub'larda, fiziksel üretim ya da yükün uzlaştığı düğümlerde, residual metered load (RML) noktalarında ve interface'lerde verilir.
- Fiyat sınırı 2,000 dolar/MWh'tır.
- PJM bir katılımcıyı 3,000 sanal segmentle sınırlayabilir.

Teklif ayrıca kredi eleğinden geçer. O hesap teminat ve müsadere dersindedir.

### Fiyatlar neden yakınlaşır

Trader RT'nin DA'nın altında kalacağını bekliyorsa INC verir. Ek arz DA fiyatını düşürür. RT'nin DA'nın üstüne çıkacağını bekliyorsa DEC verir. Ek talep DA fiyatını yükseltir. Her iki durumda fark daralır. MISO IMM (Independent Market Monitor) bu yüzden sanal işlemlerin faydasının kârla ölçülünce eksik göründüğünü söyler: fiyatlar yakınlaştıkça kâr düşer.

Fayda iddiasının kanıtı karışıktır. Jha ve Wolak, California'da finansal işlemler başladıktan sonra DA fiyatlarının RT'yi daha iyi yansıttığını buldu. MISO IMM 2025'te işlemlerin yüzde 57'sini verimliliği artıran olarak sınıfladı ve net yakınlaştırıcı kârı 22.5 milyon dolar olarak veriyor. Aynı tablonun toplam satırları 103.1 milyon dolarlık "rent seeking" kârı da gösterir, yani modellenmemiş kısıt ya da kayıp faktöründen gelen kâr.

### UTC: iki noktalı pozisyon

UTC, kaynakta (source) satış ve varışta (sink) aynı MW'lık alımı tek teklifte birleştirir. Teklifin fiyatı bir LMP değil, en yüksek DA farkıdır. Tarife bunu "+/- \$50/MWh" ile sınırlar. Aynı MW iki uçta eşleştiği için enerji fiyatı riski kalmaz. Geriye tıkanıklık ve kayıp farkı kalır.

UTC'nin yeri daralmıştır. Şubat 2018 tarihli FERC kararı onu hub, RML ve interface'lerle sınırladı, 46 aggregate kaldı. UTC'ler 2020-11-01'den beri uplift öder. Bu, EL14-37 dosyasına uyum değişikliğidir (M28 Rev. 84). 2026 ilk yarıda temizlenen UTC hacmi 33.6 milyon MWh oldu, bir önceki yılın aynı döneminden yüzde 23.5 düşük.

### Uplift neden sanal işleme biner

Uplift, ISO talimatıyla çalışıp piyasadan maliyetini çıkaramayan üniteye ödenen make-whole paradır. PJM buna operating reserves der, MISO RSG (Revenue Sufficiency Guarantee), ISO-NE NCPC (Net Commitment Period Compensation). Sanal işlem tanımı gereği DA programından sapar, bu yüzden sapma üzerinden dağıtılan havuza katılır.

Oran işlemden sonra, günlük olarak hesaplanır. Trader teklif verirken maliyetini bilmez.

### 2025 ve 2026'da ne değişti

- PJM deviation oranları 2026 ilk yarıda sert yükseldi. Rakamlar 7. örnektedir.
- 2026 ilk yarıda UTC teklif MW'ı yüzde 18.0, temizlenen MW yüzde 23.5 düştü.
- 2026-05-26: tek günde 24.5 milyon dolarlık UTC kârı. Ayrıntı aşağıdaki uyarıdadır.
- ERCOT'ta virtual ancillary service işlemleri RTC+B ile başladı.
- PJM OA Schedule 1 §1.10 damgası 2026-12-01'dir (dosya ER26-3759-000). Yukarıdaki sınırlar bu metinden okundu. Başvurunun kendisi okunmadı.

## Hesap

### INC ve DEC

::: formul
$$\Pi^{INC}_h=q_h\left(LMP^{DA}_{n,h}-\overline{LMP}^{RT}_{n,h}\right)-q_h\,u^{INC}_h-f$$

$$\Pi^{DEC}_h=q_h\left(\overline{LMP}^{RT}_{n,h}-LMP^{DA}_{n,h}\right)-q_h\,u^{DEC}_h-f$$

$$\overline{LMP}^{RT}_{n,h}=\frac{1}{12}\sum_{i=1}^{12}LMP^{RT}_{n,i}$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $\Pi_h$ | $h$ saatindeki net kâr | \$ | IMM Q2 2026 §3, s. 245 |
| $q_h$ | Temizlenen MW, pozitif. Bir saat tuttuğu için aynı sayı MWh'tır | MW | M28 §3.8 |
| $LMP^{DA}_{n,h}$ | $n$ noktasındaki DA LMP | \$/MWh | M28 §3.8 |
| $LMP^{RT}_{n,i}$ | $i$ beş dakikalık aralığındaki RT LMP | \$/MWh | M28 §8.2.1 |
| $\overline{LMP}^{RT}_{n,h}$ | RT kapanışı. PJM saatlik DA MW'ını 12 aralığa düz dağıtır, bu yüzden basit ortalamadır | \$/MWh | M28 §3.8, §8.2.1 |
| $u_h$ | Uplift oranı, aşağıda | \$/MWh | M28 §5.3, IMM Tablo 4-14 |
| $f$ | İdari ücretler | \$ | Bu derste yok, monitörün kâr tabloları da bunları dışarıda bırakır |

LMP'nin üç bileşeni de (enerji, tıkanıklık, kayıp) uzlaşır. INC, teklif fiyatı DA LMP'sine eşit ya da altındaysa temizlenir. DEC, teklif fiyatı DA LMP'sine eşit ya da üstündeyse temizlenir. Temizlenen işlem teklif fiyatından değil, DA LMP'sinden uzlaşır.

PJM'de bir ayrıntı daha var. Fast-start fiyatlaması 2021-09-01'de başladığından beri sanal işlemler day-ahead **dispatch run** fiyatlarıyla temizlenir, ama **pricing run** fiyatlarıyla uzlaşır. İkisi genelde yakındır. Ayrıştıklarında bir DEC yayımlanan DA LMP'nin altında, bir INC de üstünde bir teklifle temizlenebilir.

### MISO ve SPP yazımı

Bu iki piyasa aynı hesabı işaretli hacimle yazar. Yükte hacim pozitif, arzda negatiftir. Pozitif tutar ödemedir. İlk satır MISO'nun DA kalemi, ikinci satır SPP'nin RT kalemidir.

::: formul
$$\text{DA\_VIRT\_EN\_HR}=\sum\left(\text{DA\_VSCHD}\times\text{DA\_LMP\_EN}\right)$$

$$\text{RtVEnergy5minAmt}=\left(\text{RtLmp5minPrc}\times\sum_t\frac{\text{DaClrdVHrlyQty}}{12}\right)(-1)$$
:::

NYISO'nun metni Load Zone için yazılmıştır. Sanal satışın fiili enjeksiyonunu sıfır sayar ve müşteri DA miktarı için zone'un Real-Time LBMP'sini öder (MST §4.5.1). Sanal alımda ödeme aynı biçimde ters yönde yapılır (§4.5.4).

### UTC

::: formul
$$\text{Temizlenir, eğer}\quad S^{DA}_h=LMP^{DA}_{k,h}-LMP^{DA}_{s,h}\le b_h,\qquad -50\le b_h\le 50$$

$$\Pi^{UTC}_h=q_h\left(S^{RT}_h-S^{DA}_h\right)-q_h\,u^{UTC}_h,\qquad S^{RT}_h=\overline{LMP}^{RT}_{k,h}-\overline{LMP}^{RT}_{s,h}$$

$$\Pi^{UTC}_h+q_h\,u^{UTC}_h=q_h\left(LMP^{DA}_{s,h}-\overline{LMP}^{RT}_{s,h}\right)+q_h\left(\overline{LMP}^{RT}_{k,h}-LMP^{DA}_{k,h}\right)$$

$$S_h=\left(C_{k,h}-C_{s,h}\right)+\left(L_{k,h}-L_{s,h}\right)$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $s$, $k$ | Kaynak ve varış noktası | | OA Sch. 1 §1.10.1A(c-1) |
| $b_h$ | Teklif edilen en yüksek fark | \$/MWh | Aynı yer, M11 §2.3.2.3 |
| $S^{DA}_h$, $S^{RT}_h$ | Toplam LMP farkı, varış eksi kaynak | \$/MWh | M11 §2.3.2.3: "cleared based on the total LMP price difference" |
| $C$, $L$ | Tıkanıklık ve kayıp fiyatı | \$/MWh | M28 §8.2.2, §9.2.2 |

Üçüncü satır, UTC'nin kaynakta INC artı varışta DEC olduğunu söyler. IMM de kârı iki bacağın neti olarak tanımlar. Son satır enerjinin neden düştüğünü gösterir: sistem enerji fiyatı iki uçta aynıdır. Temizleme eşitsizliği, OA kuralının sembolle yazılışıdır: PJM bir UTC'yi ancak fark katılımcının verdiği üst sınırın içindeyse ("within the maximum amount") programlar. UTC kısmen de temizlenebilir.

### PJM uplift oranı

Her oran bir havuzun bir hacme bölümüdür. Katılımcı payını öder.

::: formul
$$\text{DA OR charge}_p=C^{DA}\times\frac{D_p+DEC_p+UTC_p+X_p-DR_p}{\sum_j\left(D_j+DEC_j+UTC_j+X_j-DR_j\right)}$$

$$\text{BOR deviation charge}_{p,R}=C^{dev}_R\times\frac{\Delta_{p,R}}{\sum_j\Delta_{j,R}}$$

$$\Delta^{W}_{p,loc}=\sum_{i=1}^{12}\frac{\left\lvert D^{DA}+DEC+UTC^{sink}+X^{DA}-L^{RT}-X^{RT}-DR\right\rvert_i}{12}$$

$$\Delta^{I}_{p,loc}=\sum_{i=1}^{12}\frac{\left\lvert INC+M^{DA}-M^{RT}\right\rvert_i}{12}$$

$$u^{INC}=r^{RTO}_{dev}+r^{reg}_{dev}+r_{LOC}+r_{canc}$$

$$u^{DEC}=u^{INC}+r_{DA},\qquad u^{UTC}=r_{DA}+r^{RTO}_{dev}+r^{reg}_{dev}$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $C^{DA}$ | Geri alınacak day-ahead operating reserve kredileri | \$ | M28 §5.3.1 |
| $C^{dev}_R$ | $R$ bölgesinde (RTO, East, West) sapmaya yazılan balancing kredileri | \$ | M28 §5.3.2 |
| $D$, $DEC$, $UTC$, $X$, $DR$ | Temizlenen DA talebi, DEC, UTC varışı, ihracat, DA yük tepkisi | MWh | M28 §5.3.1 |
| $\Delta^{W}$, $\Delta^{I}$ | Çekiş (withdrawal) ve enjeksiyon (injection) sapması | MWh | M28 §5.3.2.4-5 |
| $L^{RT}$ | Kayıplar hariç RT yükü | MWh | M28 §5.3.2.4-5 |
| $M$ | İthalat | MWh | M28 §5.3.2.4-5 |
| $loc$ | Zone, hub ya da interface. Sapmalar lokasyon içinde netleşir. Bir zone içinde kalan hub ve aggregate o zone ile netleşir | | M28 §5.3.2.4-5 |
| $r_{dev}$ | RTO ve bölgesel deviation oranı | \$/MWh | IMM Tablo 4-13, 4-14 |
| $r_{LOC}$ | Lost opportunity cost oranı | \$/MWh | Aynı yer |
| $r_{canc}$ | Canceled resources oranı | \$/MWh | Aynı yer |
| $r_{DA}$ | Day-ahead operating reserve oranı | \$/MWh | Aynı yer |

Formülden üç sonuç çıkar.

1. Salt sanal bir işlemde RT terimi yoktur. 50 MW INC için $\Delta^{I}=50$ MWh olur. Bu yüzden uplift kabaca $q\times u$ yazılır.
2. Aynı lokasyondaki fiziksel sapma, sanal işlemi netleştirebilir. Gerçek ödeme $q\times u$ altında kalabilir.
3. Yüzde 5 ve 5 MWh eşikleri jeneratör sapması içindir. Çekiş ve enjeksiyon formüllerinde böyle bir eşik yoktur.

Bir balancing kredisi her zaman sapmaya yazılmaz. PJM'in Balancing Operating Reserve Cost Analysis'i (BORCA) ünitenin neden çalıştığına bakar. Reliability sınıfına giren kredi RT yük artı ihracata yazılır, sanal işlem bu havuzda yer almaz.

### Piyasalar arasında fark

| Piyasa | Ürün | Nerede | Kapanış fiyatı | Kaynak |
|---|---|---|---|---|
| PJM | INC, DEC, UTC | Hub, uzlaşan düğüm, RML, interface. UTC yalnız hub, RML, interface | 12 beş dakikalık LMP'nin ortalaması | M28 §3.8, OA Sch. 1 §1.10.1A |
| MISO | Virtual Bid, Virtual Offer | CPNode. Asset Owner bazında netleşir | Saatlik RT Ex-Post LMP | MS-OP-029 r61 D.17, BPM-005 §2.8.3 |
| SPP | Virtual Energy Bid, Virtual Energy Offer | Teklif kabul eden her Settlement Location; iletim varlığı sayılan depolama ve West DC Tie'ların AC uçları hariç | 5 dakikalık LMP, DA miktarı 12'ye bölünür | Protocols 121 §4.2.2.6, Settlements Guide 3.1 §2.6.3, §2.7.3 |
| NYISO | Virtual Load, Virtual Supply | "a load bus specified for Virtual Transactions". Uzlaştırma metni Load Zone için | Zone Real-Time LBMP | MST tanımlar, §4.5.1 |
| ISO-NE | Increment Offer, Decrement Bid | Yalnız DA piyasası, teklifte miktar, yer ve varsa fiyat yazılır | DA pozisyonundan sapmaya 5 dakikalık RT LMP | Market Rule 1, madde (k), III.3.2.1(a), (d), (g) |
| ERCOT | DAM PTP Obligation ve "an energy-only, or virtual, bid or offer" | Settlement point | DA farkıyla alınır, RT farkıyla tasfiye edilir | ERCOT IMM, s. 54-55 |
| CAISO | Convergence bid | Doğrulanmadı: caiso.com bu ağı reddetti | Doğrulanmadı | Yok |

Spread ürünü de piyasaya göre değişir. MISO'da yoktur. MISO IMM "Introduce a virtual spread product" önerisini 2012-5 numarasıyla hâlâ listeler. Trader'lar eşleşmiş arz ve talep verir. IMM bunlara "matched" der. Bu işlemler RSG sapma ödemesinden kaçınır, enerji fiyatı riski taşımaz ve 2025'te ortalama 1,694 MW oldu. ERCOT'ta en yakın ürün PTP Obligation'dır. ERCOT IMM'e göre 2025'te RT'de DA maliyetinden yüzde 10.9 fazla ödedi. IMM'in açık önerisi 2020-4, PTP teklifine ücret koymaktır.

Uplift de değişir. MISO DA RSG'yi temizlenen virtual talep dahil talebe yazar, RT RSG'yi `CMC_DIST` ve `DDC_DIST` kanallarından dağıtır. MISO IMM, RSG dağıtımının daha verimli olmasını yüksek sanal hacimle ilişkilendirir ve virtual arzın brüt kazancının bu dağıtım yüzünden yüksek olduğunu söyler. ISO-NE'nin dış gözlemcisi ise piyasanın RT NCPC'yi sanal işlemlere fazla yazdığını ve bunun hacmi düşük tuttuğunu söyler. Aynı rapor oranı 2025 için ISO-NE'de 0.63, MISO'da 0.16, NYISO'da 0.10 altı dolar/MWh verir. Bu rakamlar PJM'in aşağıdaki oranlarıyla aynı ölçü değildir.

ERCOT'ta 2025-12-05'te RTC+B canlıya geçti. Virtual ancillary service işlemleri 2025-12-06'da başladı.

## Örnek

Bu bölümdeki fiyatlar temsilîdir. Uplift oranları gerçektir: PJM, IMM Tablo 4-13, ocak-haziran ortalamaları. Bütün hesaplar kodla çalıştırıldı.

::: ornek
**1. INC, PJM Doğu (fiyatlar temsilî).** Bir düğümde 50 MW. DA LMP 62.40 \$/MWh. 12 RT LMP: 58.2, 57.9, 55.0, 54.6, 53.1, 52.8, 54.9, 55.2, 55.6, 55.0, 54.5, 54.3.

1. RT kapanış: 661.10 / 12 = 55.0917 \$/MWh.
2. DA satış geliri: 50 × 62.40 = \$3,120.00. RT geri alım: 50 × 55.0917 = \$2,754.58.
3. Brüt: 50 × (62.40 − 55.0917) = \$365.42.
4. Uplift oranı: 1.288 + 0.958 + 0.875 + 0.000 = 3.121 \$/MWh. Tutar: 50 × 3.121 = \$156.05.
5. Net: 365.42 − 156.05 = **\$209.37**, idari ücretler hariç.

Uplift brüt kârın yüzde 42.7'sini aldı. Aynı işlem PJM Batı'da 2.197 \$/MWh öder ve **\$255.57** net bırakır.
:::

::: ornek
**2. Aynı fiyatlarda DEC ve ölü bant (fiyatlar temsilî).** 2026 ilk yarıda ortalama $r_{DA}$ 0.000 olduğu için $u^{DEC}$ de 3.121 \$/MWh'tır.

1. DEC brüt: 50 × (55.0917 − 62.40) = −\$365.42.
2. DEC net: −365.42 − 156.05 = **−\$521.47**.
3. INC başabaş RT kapanış: 62.40 − 3.121 = 59.28 \$/MWh. DEC başabaş: 62.40 + 3.121 = 65.52 \$/MWh.
4. Kimsenin kazanmadığı bant: 3.121 + 3.121 = 6.24 \$/MWh.
:::

::: ornek
**3. İki bacak, 12 aralıkla (fiyatlar temsilî).** Bu örnek brüt kârın işaretini gösterir. RT LMP dizisi 48, 47, 50, 62, 70, 75, 72, 66, 58, 52, 50, 49, ortalaması 58.25 \$/MWh. Hub dört dolar aşağıda, ortalaması 54.25 \$/MWh.

| Kalem | INC, düğüm | DEC, hub |
|---|---:|---:|
| MW | 50 | 30 |
| DA LMP, \$/MWh | 50.00 | 44.00 |
| RT kapanış, \$/MWh | 58.25 | 54.25 |
| Brüt, \$ | −412.50 | +307.50 |
| Uplift, 3.121 \$/MWh, \$ | −156.05 | −93.63 |
| Net, \$ | **−568.55** | **+213.87** |

Uplift kaybı büyüttü ve DEC'in brüt kârının yüzde 30.4'ünü aldı.

MISO ve SPP işaretiyle aynı hesap (pozitif tutar ödemedir):

- INC, hacim −50: DA tutarı −50 × 50.00 = −2,500.00. RT tutarı +2,912.50. Toplam **+412.50**, yani \$412.50 ödeme.
- DEC, hacim +30: DA tutarı 30 × 44.00 = +1,320.00. RT tutarı −1,627.50. Toplam **−307.50**, yani \$307.50 alacak.
:::

::: ornek
**4. Kendi fiyat etkisi (arz yığını temsilî).** 1. örnekte fiyatları sabit aldık. Büyük bir teklif için bu varsayım tutmaz. DA'da 1,050 MW talep var. Arz: A 980 MW, 45.00 \$/MWh. B 50 MW, 55.00 \$/MWh. C 100 MW, 62.40 \$/MWh.

1. INC yok: A 980 MW, B 50 MW, C 20 MW alır. DA LMP 62.40 \$/MWh.
2. 50 MW INC, teklif 50.00 \$/MWh: A 980 MW, INC 50 MW, B 20 MW alır. C dışarıda kalır. DA LMP **55.00 \$/MWh**.
3. RT kapanış 55.0917 kalırsa brüt 50 × (55.00 − 55.0917) = −\$4.58, uplift sonrası **−\$160.63**.

INC farkı kapattı ve kendi kârını sildi. Fiyat farkını gören tek kişi olmadığında aynı şey birçok teklifin toplamıyla olur.
:::

::: ornek
**5. UTC, PJM (fiyatlar temsilî).** 100 MW, bid 20 \$/MWh. Varış Doğu'da.

| | Enerji | Kaynak $C$ | Kaynak $L$ | Kaynak LMP | Varış $C$ | Varış $L$ | Varış LMP |
|---|---:|---:|---:|---:|---:|---:|---:|
| DA | 30.00 | 1.00 | 0.20 | 31.20 | 14.20 | 0.50 | 44.70 |
| RT | 29.00 | 0.90 | 0.20 | 30.10 | 21.30 | 0.60 | 50.90 |

1. DA farkı: 44.70 − 31.20 = 13.50 \$/MWh. Bid 20 altında, temizlenir. Bid 10 olsaydı temizlenmezdi ve kâr sıfır kalırdı.
2. RT farkı: 50.90 − 30.10 = 20.80 \$/MWh.
3. Brüt: 100 × (20.80 − 13.50) = \$730.00.
4. Bacak kontrolü: kaynakta INC 100 × (31.20 − 30.10) = \$110.00. Varışta DEC 100 × (50.90 − 44.70) = \$620.00. Toplam \$730.00.
5. Bileşen kontrolü: tıkanıklık 100 × (20.40 − 13.20) = \$720.00. Kayıp 100 × (0.40 − 0.30) = \$10.00. Enerji iki uçta aynı olduğu için düşer. Toplam \$730.00.
6. Uplift oranı: 0.000 + 1.288 + 0.958 = 2.246 \$/MWh. Tutar \$224.60.
7. Net: **\$505.40**.

Aynı pozisyonu ayrı INC ve DEC ile kursaydın uplift oranı 3.121 + 3.121 = 6.242 \$/MWh, tutar \$624.20 olurdu. Net **\$105.80** kalırdı. Fark \$399.60.
:::

::: ornek
**6. ERCOT PTP Obligation (fiyatlar temsilî).** 80 MW. DA: varış 38.00, kaynak 24.50, fark 13.50 \$/MWh. RT: varış 96.00, kaynak 21.00, fark 75.00 \$/MWh.

1. Maliyet: 80 × 13.50 = \$1,080.
2. RT değeri: 80 × 75.00 = \$6,000.
3. Kâr: 80 × (75.00 − 13.50) = **\$4,920**. Bu rakama teklif ya da işlem ücreti girmedi.
:::

::: ornek
**7. Uplift oranları (gerçek oranlar, PJM).** Ocak-haziran ortalamaları, \$/MWh, IMM Tablo 4-13:

| Oran | 2025 ilk yarı | 2026 ilk yarı |
|---|---:|---:|
| Day-ahead | 0.000 | 0.000 |
| RTO deviation | 0.545 | 1.288 |
| East deviation | 0.158 | 0.958 |
| West deviation | 0.018 | 0.034 |
| Lost opportunity cost | 0.114 | 0.875 |
| Canceled resources | 0.000 | 0.000 |

| Pozisyon | 2025 ilk yarı | 2026 ilk yarı |
|---|---:|---:|
| INC, Doğu | 0.817 | **3.121** |
| INC, Batı | 0.677 | **2.197** |
| UTC, varış Doğu | 0.703 | **2.246** |
| UTC, varış Batı | 0.563 | **1.322** |

Doğu INC eşiği bir yılda 3.82 katına çıktı. IMM yüksek reliability oranını Winter Storm Fern'e bağlıyor. Deviation oranındaki artışın ne kadarının aynı olaydan geldiği ayrıştırılmadı.
:::

::: ornek
**8. Oran nasıl oluşur (minik pazar, temsilî).** Bir günde üniteye \$1,500 balancing kredisi ödendi. Sapmalar: LSE-1 14 MWh, LSE-2 6 MWh, sanal INC 6 MWh, üretici 4 MWh. Toplam 30 MWh.

1. Oran: 1,500 / 30 = 50.00 \$/MWh. Hacim küçük olduğu için oran büyüktür.
2. Paylar: \$700, \$300, INC \$300, üretici \$200.
3. BORCA aynı krediyi reliability sayarsa kredi 358 MWh yük ve ihracata yazılır: 4.19 \$/MWh. INC'nin payı \$300'den sıfıra iner.

Netleşme etkisi, aynı temsilî mantıkla:

| Durum | Hesap | Taban, MWh |
|---|---|---:|
| Salt INC 50 MW | $\lvert 50\rvert$ | 50 |
| INC 50 MW, aynı yerde RT ithalat 20 MW | $\lvert 50+0-20\rvert$ | 30 |
| Yük DA 100, RT 125, DEC yok | $\lvert 100-125\rvert$ | 25 |
| Yük DA 100, RT 125, DEC 30 | $\lvert 100+30-125\rvert$ | 5 |
| Salt DEC 30 MW | $\lvert 30\rvert$ | 30 |
:::

::: dikkat
**3.121 dolar eşik değildir, geçmiş ortalamadır.** Bu sayı, gün gün ve işlemden sonra belirlenen oranların ortalamasıdır. Döneme göre değişir: ocak-eylül 2026 için aynı toplam Doğu INC'de 3.092, Batı INC'de 2.152 \$/MWh'tır. Günlük dağılımı görmeden ortalamayı teklif eşiği olarak kullanma. Data Miner'daki `prelim_or_rates` feed'i bu oranların bir kısmını gün gün verir. Bu ders tablonun en düşük ve en yüksek sütunlarını kullanmaz, çünkü orada basılı RTO Deviation en yüksek değeri kendi ortalamasının altındadır. Dispatch Differential LOC oranı (ortalaması 0.002 \$/MWh) toplama bilerek girmedi: M28 §5.3.6 bunu sanal işlemlere değil, real-time yüke ve ihracata yazar.
:::

::: dikkat
**"UTC uplift için DEC gibidir" cümlesi eksiktir.** IMM UTC'yi varış noktasında DEC gibi saydığını yazar. Ama Tablo 4-14'e göre UTC, LOC ve canceled resources oranlarını ödemez. Oran 3.121 değil, 2.246 \$/MWh'tır. "UTC yalnız tıkanıklık farkı öder" cümlesi de eksiktir. M28 §9.2.2 kayıp farkını da ekler. 5. örnekte kayıp \$10.00 tutuyor.
:::

::: dikkat
**Her fark yakınlaşma fırsatı değildir.** DA ve RT modelleri farklıysa işlem fiyatları yakınlaştırmadan kâr edebilir. PJM IMM buna "false arbitrage" der. Fast-start fiyatlaması 2021-09-01 ile 2026-06-30 arasında birikimli sanal kârı INC'de −504.3, DEC'te +615.7, UTC'de +22.1 milyon dolar oynattı. PJM IMM, az fiziksel varlığı olan düğümlerde UTC'nin ve model sorunlarından kâr sağlayan düğümlerde INC, DEC ve UTC'nin kaldırılmasını öneriyor. Bu bir öneridir, yürürlükteki kural değildir. Kârlı UTC'nin faturası da vardır. 2026-05-26'da Data Center Alley'deki bir iletim kesintisinde UTC'ler tek günde 24.5 milyon dolar kazandı. IMM bunun müşterilere daha yüksek fiyat ya da balancing congestion olarak yansıdığını yazıyor. Sanal işlem FTR tutan katılımcının elinde başka bir kurala takılır, bkz. teminat ve müsadere dersi.
:::

## Laboratuvar

DA LMP'yi 56.60 dolara çek, farkın banda düşünce iki tarafın da zarar ettiğini gör, sonra hazır düğmeyle 2025 oranlarına geç ve bandın daraldığını izle.

{{lab:sanal-teklif}}

## Veride nerede görürsün

::: veri
| Sistem | Rapor ya da feed | Alan | Kontrol |
|---|---|---|---|
| PJM, fiyat | Data Miner 2 `da_hrl_lmps`, `rt_fivemin_hrl_lmps`, `rt_hrl_lmps` | `total_lmp_da`, `congestion_price_da`, `marginal_loss_price_da` ve `_rt` sürümleri, `pnode_id` | API anahtarı gerekir, çağrılmadı. Alan adları PJM'in API kılavuzundan. Beş dakikalık LMP'ler 186, saatlik feed'ler 731 gün sonra arşive gider |
| PJM, teklif | `hrl_da_incs_decs`, `day_inc_dec_utc` | Fiyat noktası bazında toplam, kimlik yok. İkincisi günlük sanal MWh | Düğüm bazında temizlenen sanal işlem için açık feed bulunamadı |
| PJM, uplift oranı | Data Miner 2 `prelim_or_rates` | `operating_reserve_date`, `da_operating_reserve_rate`, `rto_bal_op_res_dev_rate`, `east_bal_op_res_dev_rate`, `west_bal_op_res_dev_rate` | Günlük ve ön değer. Alan listesinde LOC ve canceled resources oranı yok |
| PJM, uplift faturası | Kalemler "Operating Reserve (Day-ahead) charges", "Operating Reserve (Balancing) charges" | Katılımcıya özel | M29 Rev. 32 |
| PJM, istatistik | IMM Tablolar 3-31, 3-46, 3-47, 3-49, 4-13, 4-14 | Hacim, kârlı işlem payı, oranlar | Rapor okundu. Tablo 4-13'te RTO Deviation en yüksek değeri ortalamanın altında, bu yüzden yalnız ortalamaları kullan |
| MISO | `YYYYMMDD_bids_cb.zip`, 90 gün sonra | `Market Participant Code` (maskeli), `MW`, `LMP`, tip D decrement, I increment | 2026-09-01 dosyası açıldı. Harfler veriyle uyuşuyor: D satırı teklif LMP'ye eşit ya da üstündeyse, I satırı eşit ya da altındaysa temizleniyor |
| MISO | `YYYYMMDD_da_ex_rg.xlsx` | Temizlenen talep ve arz, fiziksel ve virtual, saatlik | 2026-11-01 dosyası açıldı. Virtual sütunları her bölge satırında sistem toplamını tekrarlıyor |
| MISO | Uzlaştırma kalemleri | `DA_VIRT_EN`, `RT_VIRT_EN` | Katılımcı verisi |
| SPP | `Markets/DA/VirtualClearingByMOA/`, `DA-VC-YYYYMMDDHHMM.csv` | Saat ve MOA (Member Operating Area) bazında `Cleared Virtual Bid` ve `Cleared Virtual Offer` | SPP'nin veri kılavuzundan ve örnek dosyasından. Canlı portal yanıt vermedi. Uzlaştırma kalemleri: `DaVEnergyHrlyAmt`, `RtVEnergy5minAmt` |
| NYISO | Teklif verisi, isimsiz, üç ay gecikmeli | Virtual Transaction teklifleri | MST §6.3 |
| ERCOT | NP3-966-ER (60 günlük PTP Obligation teklif ve ödülleri), NP3-909-ER (2 günlük teklifler), NP4-194-CD (settlement point bazında sonuç) | Teklif ve ödül | Rapor numaraları ERCOT'un api-specs dosyasından |

**PJM kapanışını kendin kur.** `rt_fivemin_hrl_lmps` içinden `total_lmp_rt` değerini 12 aralık için al, basit ortalamasını çıkar, aynı düğümün `total_lmp_da` değerinden çıkar. Sonuç, MWh başına brüt INC kârıdır.

**Ölçek.** 2025 için hacim ve ortalama kâr, MISO IMM Tablo 2:

| Piyasa | Virtual talep, yükün yüzdesi | Ortalama kâr, \$/MWh | Virtual arz, yükün yüzdesi | Ortalama kâr, \$/MWh |
|---|---:|---:|---:|---:|
| MISO | 15.5 | −0.30 | 15.5 | 1.49 |
| NYISO | 6.1 | 3.39 | 7.7 | 1.25 |
| ISO-NE | 4.5 | −3.19 | 8.0 | 2.67 |
| SPP | 11.6 | 1.80 | 16.7 | 3.60 |
| PJM | 5.9 | 1.01 | 6.0 | 1.24 |

PJM 2026 ilk yarı, IMM: temizlenen 2,768,804 INC'nin yüzde 55.1'i, 2,379,925 DEC'in yüzde 31.2'si, 3,344,926 UTC'nin yüzde 42.1'i kârlıydı, idari ücretler hariç. UTC'lerin yüzde 64.2'si kaynakta, yüzde 33.3'ü varışta, yüzde 9.4'ü iki uçta kârlıydı. Kâr INC'de 58.1, DEC'te 26.7, UTC'de 77.2 milyon dolar. Ödenen uplift sırasıyla 29.8, 39.9, 49.1 milyon dolar. Kâr rakamları zaten uplift sonrasıdır, bu yüzden bir daha çıkarma. UTC satırı bunu gösterir: kaynak bacağı 76.0 artı varış bacağı 50.2 eksi uplift 49.1, yuvarlamayla 77.2 eder. SPP'de 2025 sanal kârı brüt 261 milyon, net 123.3 milyon dolardı. Brüt kârın yüzde 52.8'i ücret ve uplift'e gitti.

PJM'de temizlenen INC ve DEC MWh'ının yüzde 96.6'sı finansal katılımcılardandır (2026 ilk yarı).
:::
