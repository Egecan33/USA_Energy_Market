---
id: ppa
track: ftr
title: "PPA ve sanal PPA: baz, şekil, hacim"
minutes: 30
status: taslak
as_of: 2026-11-01
updated: 2026-11-04
labs: [ppa-sekil]
sources:
  - title: "Norton Rose Fulbright, Corporate VPPAs: risks and sensitivities (Haziran 2020)"
    url: "https://www.projectfinance.law/publications/2020/june/corporate-vppas-risks-and-sensitivities"
    section: "VPPA tanımı, aylık uzlaşma, hub settlement, floor, ERCOT Ağustos 2019, day-ahead ve real-time endeksi"
  - title: "Norton Rose Fulbright, Financing projects with virtual PPAs (Ekim 2017)"
    url: "https://www.projectfinance.law/publications/2017/october/financing-projects-with-virtual-ppas"
    section: "VPPA'da nakit akışının yönü, notional hacim"
  - title: "Norton Rose Fulbright, Covariance risk: what it is and how to manage it (Haziran 2019)"
    url: "https://www.projectfinance.law/publications/2019/june/covariance-risk-what-it-is-and-how-to-manage-it"
    section: "Fixed-shape hedge, 50 MWh örneği, balance of hedge sigortası"
  - title: "J. Andrepont, ENGIE, University of Houston slaytları (2022)"
    url: "https://uh.edu/energy/_docs/andrepont-jordan-renewables-presentation-r1.pdf"
    section: "Physical busbar, swap settlement, fixed shape, basis impact, proxy revenue swap"
  - title: "Bartlett, RFF Working Paper 19-06"
    url: "https://www.rff.org/documents/2008/WP_19-06_Bartlett.pdf"
    section: "PDF s. 11-13, bank hedge, P99 hacim, synthetic PPA, proxy revenue swap"
  - title: "LevelTen, physical PPA or virtual PPA (2019)"
    url: "https://www.leveltenenergy.com/post/physical-power-purchase-agreement-or-virtual-ppa"
    section: "Physical PPA'nın retail choice ve aynı toptan piyasa koşulu, VPPA'da REC"
  - title: "LevelTen North American PPA Price Index, Q3 2026 (2026-10-20)"
    url: "https://www.leveltenenergy.com/post/levelten-north-american-ppa-price-index-q3-2026"
    section: "Core-Markets P25 solar ve wind, teklif tanımı, tarife etkisi"
  - title: "LBNL Utility-Scale Solar, 2026 Edition, slaytlar"
    url: "https://emp.lbl.gov/sites/default/files/2026-10/Utility%20Scale%20Solar%202026%20Edition%20Slides.pdf"
    section: "PPA fiyat aralıkları, 2025 solar piyasa değeri"
  - title: "LBNL Utility-Scale Solar sayfası"
    url: "https://emp.lbl.gov/utility-scale-solar"
    section: "Wholesale Market Value and Net Value, OEDI santral verisi (yalnızca başlık ve içindekiler okundu)"
  - title: "PJM Manual 28: Operating Agreement Accounting (2026-03-01'den geçerli)"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf"
    section: "§5.3.2.4, InSchedule Internal Bilateral Transactions"
  - title: "PJM Manual 6, Rev. 35 (2026-09-24'ten geçerli)"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf"
    section: "§6.1, FTR kayıpları hedge etmez"
  - title: "MISO IMM, 2025 State of the Market Report"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf"
    section: "Rüzgarın day-ahead'de eksik programlanması ve RSG riski"
  - title: "Norton Rose Fulbright, Cost of capital: 2026 outlook (2026-01-29)"
    url: "https://www.projectfinance.law/publications/cost-of-capital-2026-outlook"
    section: "Bankaların baz riskine fiyatlaması"
  - title: "Norton Rose Fulbright, M&A: current market conditions (2026-09-02)"
    url: "https://www.projectfinance.law/publications/ma-current-market-conditions"
    section: "Vade ve merchant dönem, yüke yakın yer seçimi, VPPA ile fiziksel arz farkı (panelist görüşleri)"
  - title: "91 FR, 2026-09-04: 2026 kredi tutarları"
    url: "https://www.govinfo.gov/content/pkg/FR-2026-09-04/pdf/2026-18105.pdf"
    section: "§45Y PTC, alternatif tutar 3.1¢/kWh"
  - title: "P.L. 119-21 (OBBBA)"
    url: "https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm"
    section: "§70512(a), (l)(4), rüzgar ve güneş için kredi sonu"
  - title: "16 Texas Administrative Code §25.509, LII kopyası (son değişiklik 2023-12-20)"
    url: "https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-509"
    section: "HCAP"
  - title: "ERCOT settlement kursu, CRR (2026, ikincil özet üzerinden)"
    url: "https://www.ercot.com/files/docs/2026/02/23/2026_09_Settlement_CRR.pdf"
    section: "Target Payment = (Sink DASPP − Source DASPP) × Quantity"
  - title: "NYISO Market Services Tariff, yayım 2026-10-29"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "§17.1.5, 11 zone ve LBMP"
  - title: "MISO day-ahead ex-post LMP dosyası, market date 2026-10-30"
    url: "https://docs.misoenergy.org/marketreports/20261030_da_expost_lmp.csv"
    section: "INDIANA.HUB ve EAI.WSTMMP.ARR, HE18, LMP, MCC, MLC"
  - title: "ISO-NE day-ahead LMP dosyası, 2026-10-30"
    url: "https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261030.csv"
    section: ".H.INTERNAL_HUB ve UN.ALTRESCO13.8ALTR, HE18"
  - title: "ICE ürün listesi (2026-11-01'de okundu)"
    url: "https://www.ice.com/api/productguide/info/codes/all/csv"
    section: "PJJ, HE1000-1700 7x, Western Hub"
  - title: "Nodal Exchange power sayfası"
    url: "https://www.nodalexchange.com/products/power/"
    section: "PJM ve ERCOT hub'larında saatlik kontratlar"
  - title: "FERC Order 917, 91 FR 14306 (2026-05-26'dan geçerli)"
    url: "https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm"
    section: "EQR sözleşme ve işlem verisi"
  - title: "18 CFR 35.10b"
    url: "https://www.law.cornell.edu/cfr/text/18/35.10b"
    section: "EQR kapsamı ve dolduranlar"
  - title: "16 USC 824t(f)"
    url: "https://www.law.cornell.edu/uscode/text/16/824t"
    section: "ERCOT içi işlemler EQR dışında"
quiz:
  - q: "Örnekteki altı saatte K'yı $28'den $35'e çıkar. Hub ve düğüm fiyatları aynı, 270 MWh. Geliştirici hub'da üretime bağlı yapıda ve düz blokta kaç $/MWh alır?"
    choices: ["$35.00 ve $35.00", "$22.70 ve $9.85", "$22.70 ve $22.70", "$15.70 ve $2.85"]
    answer: 1
    why: "Baz ve şekil K'dan bağımsızdır, bu yüzden formül hızlıdır. Üretime bağlı: 35 − 12.2963 = 22.70. Düz blok: 35 − 12.2963 − 12.8519 = 9.85. CFD'den de aynı sonuç çıkar: üretime bağlı CFD −$3,650, geliştirici 2,480 + 3,650 = $6,130. Düz blok CFD 45 × (206 − 210) = −$180, geliştirici $2,660. K'nın her doları iki yapıya da tam bir dolar ekler."
  - q: "Solar bir ay, 100,000 MWh, hub-settled, K $45. Üretim ağırlıklı hub $38, üretim ağırlıklı düğüm $33, ATC hub $50. Üretime bağlı yapıda kim kime ne öder, düz blokta geliştirici kaç $/MWh alır?"
    choices: ["Geliştirici alıcıya $700,000 öder, düz blokta $45", "Alıcı geliştiriciye $700,000 öder, düz blokta $28", "Alıcı geliştiriciye $500,000 öder, düz blokta $40", "Geliştirici alıcıya $500,000 öder, düz blokta $33"]
    answer: 1
    why: "Üretime bağlı CFD = 100,000 × (38 − 45) = −$700,000. Negatif olduğu için alıcı öder, geliştirici 3,300,000 + 700,000 = $4,000,000, yani $40 alır: 45 + (33 − 38). Düz blokta CFD = 100,000 × (50 − 45) = +$500,000, bu kez geliştirici öder ve $2,800,000, yani $28 kalır: 45 + (33 − 38) + (38 − 50). Yakalama oranı %76, şekil −$12/MWh. Aynı üretim, aynı ay, aynı K. Fark $12, tam olarak şekildir."
  - q: "Bir modelci örnekteki projede bazı saatlik fiyatların basit ortalamasıyla, −$7.67 olarak alıyor. Üretime bağlı hub-settled gelirini ne kadar fazla gösterir?"
    choices: ["Hiç, ortalama baz yeterlidir", "$1,250, yani $4.63/MWh", "$3,320, yani $12.30/MWh", "$2,070, yani $7.67/MWh"]
    answer: 1
    why: "Gerçek baz üretim ağırlıklıdır: −3,320 / 270 = −$12.30. Basit ortalama −$7.67'dir. Fark $4.63/MWh, 270 MWh'te $1,250 eder. Baz en çok üretimin zirve yaptığı saat 3'te açılır: 90 MWh'te −$20. Model $20.33 gösterir, gerçek $15.70'tir. Fazlalık bir yuvarlama değildir. Üretim ile bazın kovaryansıdır."
  - q: "Fixed-shape swap, K $28. Üretim bütün saatlerde %40 düşüyor. Fiyatlar değişmezse geliştirici $3,248 alır, yani üretime bağlı yapının $2,544'ünden iyi durumdadır. Saat 2, 3 ve 4'te hub ve düğüm birlikte $25 artarsa ne olur?"
    choices: ["Sonuç aynı kalır, çünkü swap sabit hacimlidir", "Geliştirici fiyat artışından kazanır", "Geliştirici $948'e düşer, üretime bağlı yapı $2,544'te kalır", "Her iki yapı da $948'e düşer"]
    answer: 2
    why: "Üç terimli formülde son terim Σ(q − q̂)Pⁿ'dir. Düşük üretimde bu kısa pozisyondur: fiyatsız halde −0.4 × 2,480 = −$992, fiyat artınca −0.4 × 8,230 = −$3,292. Sonuç 7,560 − 3,320 − 3,292 = $948. Geliştirici üretmediği MWh için swap öder, onu da pahalı saatte karşılar. Üretime bağlı yapıda $2,544 değişmez, çünkü K ve baz değişmedi."
  - q: "ISO-NE, 2026-10-30, HE18: düğüm $38.45, hub $40.35. Enerji iki yerde 39.97, congestion iki yerde 0.01, kayıp −1.53 ve 0.37. Geliştirici düğümden hub'a FTR tutuyor. FTR bu saatte MWh başına ne öder?"
    choices: ["$1.90, çünkü baz odur", "$0, çünkü bazın tamamı kayıptır", "$1.53, çünkü düğüm kaybı odur", "$39.97, çünkü enerji bileşeni odur"]
    answer: 1
    why: "Baz −$1.90'ın congestion kısmı 0.00, kayıp kısmı −1.90'dır. FTR yalnızca day-ahead congestion farkını öder, kaybı hedge etmez (PJM M06 §6.1, ISO-NE'de de kayıp hakların dışındadır). Hacim de sorundur: FTR sabit MW'tır, üretim değişir. Örnekte 45 MW FTR baz maliyetinin $2,070'ini karşılar, $1,250 açık kalır, üstelik bu hesap bazın tamamını congestion sayar."
---

PPA (power purchase agreement), bir üreticiyle alıcı arasındaki uzun vadeli, sabit fiyatlı elektrik sözleşmesidir. Virtual PPA (VPPA) aynı ekonomiyi elektrik teslim etmeden kurar: taraflar sabit fiyatla piyasa fiyatının farkını nakit öder. ABD'de proje geliştiricisi bu sabit nakit akışıyla borç bulur. LevelTen, PPA'yı çoğu zaman finansmanın ön koşulu sayar, ama LevelTen bu işlemi satan taraftır. Sözleşme tipik olarak 15-20 yıl sürer, 40 yıllık bir varlıkta geri kalan dönem merchant risktir (panelist, 2026-09-02). Sözleşmenin başlığındaki fiyat ise tek başına az şey söyler. Bu dersin örneğinde aynı \$28/MWh sözleşme, yalnızca uzlaşma noktası ve hacim tanımı değiştiği için geliştiriciye \$28.00, \$15.70 veya \$2.85/MWh bırakır. Nodal bir piyasada bu üç sonucun nedeni üç ayrı risktir: baz, şekil ve hacim.

Fiyat seviyesi için iki referans var, ikisi de farklı şey ölçer. LevelTen'in 2026 Q3 Core-Markets P25 değeri solar için \$64.23/MWh, wind için \$68.27/MWh'tir (2026-10-20). Bunlar geliştiricilerin verdiği tekliflerdir, imzalanmış fiyat değildir, ve dolar serisi Q3'te değişti. LBNL ise solar PPA'ların 2022'den beri CAISO ve ISO dışı Batı'da tipik olarak \$25-35, başka yerlerde \$45-80/MWh olduğunu yazar.

## Nasıl çalışır

Her PPA üç soruya cevap verir. Fiyat bu cevaplar kesinleşmeden karşılaştırılamaz.

1. **Nerede uzlaşıyor?** Projenin düğümünde mi, hub'da mı? Düğüm (node), projenin LMP aldığı noktadır. Hub, likit işlem gören ağırlıklı ortalama fiyattır.
2. **Hangi hacim üzerinden?** Gerçekleşen üretim (as-generated) mi, önceden yazılmış sabit profil (fixed shape) mi, düz blok mu?
3. **Hangi fiyat endeksine göre?** Day-ahead mi, real-time mi?

### Physical PPA

Alıcı veya temsilcisi elektriğin mülkiyetini bir teslim noktasında alır. Bu yol alıcının bulunduğu yerde retail choice (tedarikçi seçme hakkı) olmasına ve projenin alıcıyla aynı toptan piyasada olmasına bağlıdır. ENGIE'nin sunumuna göre physical busbar PPA genellikle utility'lerle yapılır.

- **Busbar PPA.** Teslim projenin çıkışındadır. Geliştirici her MWh için $K$ alır. Düğüm fiyatının bütün riski alıcıdadır.
- **Hub-delivered PPA.** Teslim hub'dadır. Geliştirici düğümden hub'a taşımanın farkını öder.

ISO piyasasında physical PPA ISO'nun LMP'si üzerinden akar. PJM ikili işlemleri InSchedule sisteminde Internal Bilateral Transaction olarak kaydeder. Bu kayıtlar 2018-11-01'den beri balancing deviation hesabına girmez (M28 §5.3.2.4). ISO dışındaki bölgelerde physical PPA utility tarifesine dayanır. Bu ders o tarifeleri kapsamaz.

### Virtual PPA

VPPA'da alıcıya elektrik akmaz. Proje üretimini ISO'ya kendi düğümünde satar. Ayrıca alıcıyla bir swap yapar:

- Hub fiyatı $K$'nın üstündeyse geliştirici farkı alıcıya öder.
- Hub fiyatı $K$'nın altındaysa alıcı farkı geliştiriciye öder.
- REC'ler (renewable energy certificate, bkz. [REC dersi](#ders-rec-rps-yakit)) çoğunlukla alıcıya geçer.

Uzlaşma tipik olarak aylıktır. Hesap saatlik yapılır, fatura aylık kesilir. Sözleşme alıcının gerçek tüketiminden ve yükünün yerinden etkilenmez. Yani alıcı faturasını olduğu gibi öder, CFD onun yanında ayrı bir nakit akışıdır.

Hub settlement'ın mantığı Norton Rose'un cümlesinde açıktır: proje düğümde sattığı hacmi hub'dan almış gibi uzlaşır. Hub fiyatı düğümün üstündeyse proje zarar eder.

### Üç risk

**Baz (basis).** Düğüm ile hub arasındaki farktır. Fiziği [baz riski dersinde](#ders-baz-riski). Kümelenmiş rüzgarda düğüm, rüzgarlı saatlerde hub'ın altına düşer. Bankalar baz riski taşıyan projeye daha yüksek fiyat koyar (Norton Rose, 2026-01-29). Bir panelist, yeni yüke yakın yer seçiminin bazı projelerde baz riskini azalttığını söylüyor (2026-09-02).

**Şekil (shape).** Üretim profilinin fiyat profiliyle uyumsuzluğudur. Solar öğlen üretir. Fiyat öğlen düşen bir piyasada projenin yakaladığı ortalama fiyat, 24 saatlik ortalamanın altında kalır. Şeklin büyüklüğü hub'daki kaynak karışımına bağlıdır.

**Hacim (volume).** Beklenen üretimin gerçekleşmemesidir. Sabit hacimli swap'ta geliştirici üretmediği MWh için de öder.

Aynı fiyat bu riskleri farklı taraflara dağıtır:

| Yapı | Baz | Şekil | Hacim |
|---|---|---|---|
| Busbar physical veya düğümde uzlaşan VPPA | Alıcı | Alıcı | Alıcı |
| Hub'da uzlaşan, üretime bağlı | Geliştirici | Alıcı | Alıcı |
| Hub'da uzlaşan, düz blok | Geliştirici | Geliştirici | Geliştirici |

### Sabit hacimli yapılar

Finansal alıcılar genellikle üretime bağlı değil, sabit saatlik blok alır. Bartlett'in RFF çalışması en çok denenmiş yapıyı şöyle anlatır:

- **Bank hedge.** Merchant rüzgarda yaygındır, özellikle ERCOT'ta. Proje düğümde satar, swap'ı hub'da uzlaştırır, üretse de üretmese de sabit saatlik hacim borçludur. Hacim tipik olarak P99 saatlik profildir, yani üretimin yüzde 99 olasılıkla aştığı seviye.
- **Synthetic PPA.** Gerçek üretimin bir yüzdesi üzerinden ödenir. Hacim, şekil ve curtailment riskini kaldırır, düğümde de uzlaşabilir.
- **Proxy revenue swap.** Verilen rüzgar hızı veya ışınım için beklenen üretim üzerinden uzlaşır. Rüzgar riskini de hedge eder.

### Floor

Negatif fiyat saatinde VPPA alıcısı $K$'dan fazlasını öder. Hub −\$10 ise alıcı \$28'lik sözleşmede MWh başına \$38 öder. Alıcılar bunu sınırlamak için floor (taban) ister. Norton Rose'a göre solar'da floor tipik olarak \$0'dır. Tax equity'li rüzgarda PTC değerine eşit negatif bir tutardır. PTC (production tax credit) üretim başına vergi kredisidir. Bkz. [vergi kredileri dersi](#ders-vergi-kredileri).

### FTR bu riski neden kapatmaz

FTR (financial transmission right) düğümle hub arasındaki congestion farkını öder. Üç eksiği vardır. Kayıp bileşenini hedge etmez. Sabit MW'tır, oysa üretim değişir. Day-ahead congestion'a bakar, real-time farkı açık kalır. Sabit bir FTR, solar santrale takıldığında kendisi bir şekil uyumsuzluğudur.

## Hesap

Hiçbir ISO VPPA tanımlamaz. Aşağıdaki formüller sözleşme uygulamasından gelir. Kaynaklar hukuk bürosu ve uygulamacı yazılarıdır, ISO tarifesi değil. Fiyatlar ise ISO'nun yayımladığı LMP'lerdir.

**Physical PPA.** İlk satır busbar, ikinci satır hub-delivered. Sol sütun geliştirici, sağ sütun alıcıdır.

::: formul
$$R^{busbar}_{dev}=\sum_t q_t K,\qquad \Pi^{busbar}_{off}=\sum_t q_t\,(P^{n}_t-K)$$

$$R^{hub}_{dev}=\sum_t q_t K+\sum_t q_t\,(P^{n}_t-P^{H}_t),\qquad \Pi^{hub}_{off}=\sum_t q_t\,(P^{H}_t-K)$$
:::

**Hub'da uzlaşan VPPA, üretime bağlı.** $CFD$ pozitifse geliştirici alıcıya öder.

::: formul
$$CFD=\sum_t q_t\,(P^{H}_t-K)$$

$$R_{dev}=\sum_t q_t P^{n}_t-CFD=\sum_t q_t K+\sum_t q_t\,(P^{n}_t-P^{H}_t)$$

$$\Pi_{buyer}=CFD+\text{REC değeri}$$
:::

Alıcının sonucu perakende faturasının üstüne eklenir, faturayı değiştirmez. Düğümde uzlaşan VPPA'da formüldeki $P^{H}_t$ yerine $P^{n}_t$ girer, geliştirici $\sum_t q_t K$ alır. Hub-delivered physical ile hub-settled VPPA, REC hariç, iki tarafa da aynı parayı bırakır. Fark teslimatın olup olmamasıdır.

**Floor.** Floor yalnızca swap'ın değişken ayağına uygulanır:

::: formul
$$CFD^{floor}=\sum_t q_t\,\bigl(\max(P^{H}_t,\underline P)-K\bigr)$$
:::

**Şekil ölçüleri.** Yakalama fiyatı (capture price) üretim ağırlıklı fiyattır. ATC (around the clock) bütün saatlerin basit ortalamasıdır.

::: formul
$$\bar P^{cap}=\frac{\sum_t q_t P_t}{\sum_t q_t},\qquad \bar P^{ATC}=\frac{1}{T}\sum_t P_t,\qquad CR=\frac{\bar P^{cap}}{\bar P^{ATC}},\qquad \text{Shape}=\bar P^{cap}-\bar P^{ATC}$$
:::

**Sabit profilli swap.** Hacim $\hat q_t$ sözleşmede yazılıdır, gerçek üretimden bağımsızdır.

::: formul
$$CFD^{fs}=\sum_t \hat q_t\,(P^{H}_t-K),\qquad R_{dev}=\sum_t q_t P^{n}_t-CFD^{fs}$$

$$\text{Basis impact}=\sum_t \hat q_t\,(P^{H}_t-P^{n}_t)$$
:::

Bu ikisini açınca sonucun neden oluştuğu görünür. Aşağıdaki iki özdeşlik cebirdir, doğrudan kaynaktan alınmadı. İkisi de kodda doğrulandı.

::: formul
$$R_{dev}=\underbrace{\sum_t \hat q_t K}_{\text{sözleşme}}-\underbrace{\sum_t \hat q_t\,(P^{H}_t-P^{n}_t)}_{\text{basis impact}}+\underbrace{\sum_t (q_t-\hat q_t)\,P^{n}_t}_{\text{açık pozisyon}}$$
:::

Son terim hacim ve şekil riskinin oturduğu yerdir. Üretim profilin altındaysa $q_t-\hat q_t$ negatiftir, yani geliştirici o saatte düğümde kısa kalır. Fiyat yükseldikçe zarar büyür.

Düz blokta $\hat q_t=Q/T$ ve üretim beklendiği gibiyse sonuç MWh başına temiz bir toplama dönüşür:

::: formul
$$\frac{R_{dev}}{Q}=K+\underbrace{\bigl(\bar P^{n,cap}-\bar P^{H,cap}\bigr)}_{\text{baz}}+\underbrace{\bigl(\bar P^{H,cap}-\bar P^{H,ATC}\bigr)}_{\text{şekil}}$$
:::

Üretime bağlı yapıda son terim yoktur, kalan $K$ artı üretim ağırlıklı bazdır.

**Bazın içi.** Çoğu piyasada enerji bileşeni düğümde ve hub'da aynıdır, bu yüzden baz congestion ve kayıptan oluşur. İstisnalar var: SPP'de MEC balancing area'lar arasında farklılaşabilir, CAISO'da dördüncü bir bileşen (MGHG) bulunur. Ayrıntısı [baz riski dersinde](#ders-baz-riski).

::: formul
$$B_t=P^{n}_t-P^{H}_t=\bigl(C^{n}_t-C^{H}_t\bigr)+\bigl(L^{n}_t-L^{H}_t\bigr)$$
:::

**Endeks farkı.** Proje real-time'da satıp swap'ı day-ahead hub'a bağlarsa üçüncü bir terim doğar. Bu da cebirdir ve projenin bütün üretimini real-time'da sattığını varsayar.

::: formul
$$R_{dev}=\sum_t q_t K+\sum_t q_t\,\bigl(P^{n,RT}_t-P^{H,RT}_t\bigr)+\sum_t q_t\,\bigl(P^{H,RT}_t-P^{H,DA}_t\bigr)$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $q_t$ | $t$ saatindeki gerçek üretim | MWh | ENGIE slaytları; ISO metre verisi |
| $\hat q_t$ | Sözleşmede yazılı saatlik hacim | MWh | ENGIE, "Fixed Shape MW" |
| $Q$, $T$ | Toplam MWh, saat sayısı | MWh, saat | Tanım |
| $K$ | Sözleşme fiyatı (strike) | \$/MWh | Sözleşme |
| $P^{n}_t$ | Proje düğümünde LMP | \$/MWh | ISO fiyat dosyası |
| $P^{H}_t$ | Hub LMP'si | \$/MWh | ISO fiyat dosyası |
| $\underline P$ | Floor | \$/MWh | Norton Rose 2020 |
| $CFD$ | Dönem uzlaşması, pozitifse geliştirici öder | \$ | Norton Rose 2020; işaret bu derste sabit |
| $R_{dev}$ | Geliştiricinin toplam geliri | \$ | ENGIE, Norton Rose 2020 |
| $\Pi_{off}$, $\Pi_{buyer}$ | Alıcının sonucu, REC ve fatura hariç | \$ | Bu ders |
| $\bar P^{cap}$ | Üretim ağırlıklı fiyat | \$/MWh | Standart tanım |
| $CR$ | Capture rate | Oran | Standart tanım |
| $C$, $L$ | LMP'nin congestion ve kayıp bileşeni | \$/MWh | ISO fiyat dosyası |

Piyasalar bu formülü değiştirmez, ama içine giren fiyatı ve riski değiştirir:

| Piyasa | Tipik referans | PPA hesabına etkisi | Kaynak |
|---|---|---|---|
| PJM | Western Hub | FTR congestion'ı karşılar, kayıp açık kalır. Bilateral kayıt InSchedule'dadır | M06 §6.1; M28 §5.3.2.4 |
| MISO | `INDIANA.HUB` | Rüzgar tedarikçileri day-ahead'de eksik programlar. IMM bunu sözleşmelere ve fazla programlanan rüzgarın RSG (uplift) riskine bağlar | MISO IMM 2025 |
| ERCOT | Trading hub, örneğin ERCOT North | CRR, Settlement Point Price farkını öder, ayrı kayıp bileşeni yoktur. Bank hedge yaygındır. Kümelenmiş rüzgarda düğüm rüzgarlı saatlerde hub'ın altına düşer | ERCOT CRR kursu 2026; Bartlett; Norton Rose 2020 |
| ISO-NE | `.H.INTERNAL_HUB` | FTR'da kayıp yoktur | Baz riski dersi |
| CAISO | `TH_SP15_GEN-APND` | LBNL'e göre solar PPA'lar en düşük aralıktadır, \$25-35/MWh | LBNL 2026 |
| NYISO | Zone LBMP | Tarifede hub yoktur, 11 iç zone vardır | MST §17.1.5 |
| ISO dışı | Mid C, Palo Verde gibi ikili hub'lar | Yayımlanmış LMP ayrışması yoktur. Baz burada araştırılmadı | ICE verisi |

Endeks seçimi her piyasada aynı gerilimi taşır. Norton Rose'a göre kurumsal alıcılar day-ahead fiyatını daha yüksek ve öngörülebilir görür, geliştiriciler ise fiziksel satışlarıyla eşleşen real-time ister.

::: dikkat
**İşaret tuzağı.** Bu derste $CFD$ pozitifse geliştirici öder. Kaynakların bir kısmı tersini yazar. ENGIE slaytı swap settlement'ı $(K-P^{H})\times MW$ olarak tanımlar, sonra bir satırda "ISO revenue − swap settlement" der. Bu tanımla işaret yanlıştır, slaytın sonraki sayfası artı kullanır. Sözleşmeyi okurken önce kimin ödediğini sayıyla sına: hub \$14, $K$ \$28 ise alıcı öder.
:::

## Örnek

::: ornek
**Temsilî örnek.** Sayılar gerçek bir projeye ait değildir. Solar santral, altı örnek saat, $K=$ \$28/MWh. Bütün sayılar Python ile hesaplandı, laboratuvarın `compute` fonksiyonuyla aynı sonucu verdi.

| Saat | $q$, MWh | Hub, \$/MWh | Düğüm, \$/MWh | Baz, \$/MWh |
|---:|---:|---:|---:|---:|
| 1 | 20 | 32 | 30 | −2 |
| 2 | 70 | 22 | 14 | −8 |
| 3 | 90 | 14 | −6 | −20 |
| 4 | 70 | 20 | 8 | −12 |
| 5 | 20 | 48 | 44 | −4 |
| 6 | 0 | 70 | 70 | 0 |

**Adım 1, temel toplamlar.** $Q=270$ MWh. Hub'da değer: $640+1{,}540+1{,}260+1{,}400+960+0=$ \$5,800. Düğümde değer: $600+980-540+560+880+0=$ \$2,480. Sözleşme değeri: $270\times28=$ \$7,560.

**Adım 2, busbar physical veya düğümde uzlaşan VPPA.** Geliştirici \$7,560 alır, yani \$28.00/MWh. Alıcının sonucu $2{,}480-7{,}560=$ −\$5,080, yani −\$18.81/MWh.

**Adım 3, hub'da uzlaşan VPPA, üretime bağlı.** Saat saat:

| Saat | $P^H-K$ | $CFD$, \$ | Düğümde satış, \$ | Geliştirici, \$ |
|---:|---:|---:|---:|---:|
| 1 | 4 | 80 | 600 | 520 |
| 2 | −6 | −420 | 980 | 1,400 |
| 3 | −14 | −1,260 | −540 | 720 |
| 4 | −8 | −560 | 560 | 1,120 |
| 5 | 20 | 400 | 880 | 480 |
| 6 | 42 | 0 | 0 | 0 |
| Toplam | | **−1,760** | 2,480 | **4,240** |

$CFD$ negatif, yani alıcı geliştiriciye \$1,760 öder. Geliştirici $4{,}240/270=$ \$15.70/MWh alır. Saat 3'e bak: düğüm negatif, proje piyasaya \$540 öder, ama swap \$1,260 getirir. Hub-delivered physical PPA da tam aynı sonucu verir: geliştirici \$4,240, alıcı −\$1,760.

**Adım 4, baz.** Yakalama fiyatları: hub $5{,}800/270=$ \$21.48, düğüm $2{,}480/270=$ \$9.19. Üretim ağırlıklı baz −\$12.30/MWh, toplam −\$3,320. Sağlama: $28-12.2963=15.7037$.

**Adım 5, şekil.** ATC hub $=206/6=$ \$34.33. Capture rate $21.48/34.33=$ %62.6. Şekil $21.48-34.33=$ −\$12.85/MWh.

**Adım 6, düz blok.** Aynı 270 MWh, her saat 45 MW:

| Saat | $CFD$, \$ | Düğümde satış, \$ | Geliştirici, \$ |
|---:|---:|---:|---:|
| 1 | 180 | 600 | 420 |
| 2 | −270 | 980 | 1,250 |
| 3 | −630 | −540 | 90 |
| 4 | −360 | 560 | 920 |
| 5 | 900 | 880 | −20 |
| 6 | 1,890 | 0 | −1,890 |
| Toplam | **+1,710** | 2,480 | **770** |

$CFD=45\times(206-168)=$ +\$1,710, bu kez geliştirici öder. Sonuç \$770, yani \$2.85/MWh. Gerçek VPPA aylık uzlaşır, blok burada altı saate kısaltıldı. Saat 6'da üretim sıfırken geliştirici \$1,890 öder. Sağlama: $28-12.2963-12.8519=2.8519$. Üç terimli formülle: $7{,}560-2{,}070-4{,}720=$ \$770.

**Adım 7, özet.** Düğümden hub'a geçiş \$3,320, hub'dan düz bloğa geçiş \$3,470 götürür.

| Yapı | Geliştirici, \$ | \$/MWh | Alıcı, \$ |
|---|---:|---:|---:|
| Düğümde | 7,560 | 28.00 | −5,080 |
| Hub, üretime bağlı | 4,240 | 15.70 | −1,760 |
| Hub, düz blok | 770 | 2.85 | +1,710 |

**Adım 8, hacim.** Üretim her saat %40 düşük, 162 MWh, düğümde satış \$1,488. Fiyatlar aynı.

| Yapı | $CFD$, \$ | Geliştirici, \$ | \$/MWh |
|---|---:|---:|---:|
| Düğümde | −3,048 | 4,536 | 28.00 |
| Hub, üretime bağlı | −1,056 | 2,544 | 15.70 |
| Beklenen profilde fixed shape | −1,760 | 3,248 | 20.05 |
| Düz blok | +1,710 | −222 | −1.37 |

Fixed shape burada iyi görünür: üç terimli formülde $7{,}560-3{,}320-992=$ \$3,248. Bu yalnızca fiyat değişmediği içindir. Şimdi saat 2, 3 ve 4'te hub ve düğüm \$25 artsın. Bu artış temsilîdir. Fixed shape'te $CFD=$ +\$3,990 olur, geliştirici $4{,}938-3{,}990=$ **\$948**, yani \$5.85/MWh alır. Formülle: $7{,}560-3{,}320-3{,}292=$ \$948. Üretime bağlı yapı \$2,544'te kalır, çünkü $K$ ve baz değişmedi. Geliştirici üretmediği MWh'i pahalı saatte karşılar.

**Adım 9, floor.** Saat 3'te hub −\$10 olsun, düğüm −\$6 kalsın. Floor yoksa $CFD=$ −\$3,920, geliştirici \$6,400. Saat 3'te alıcı MWh başına \$38 öder. \$0 floor ile $CFD=$ −\$3,020, geliştirici \$5,500. Alıcı saat 3'te MWh başına \$28 öder. Floor geliştiriciye $90\times10=$ \$900'a mal olur.

Tax equity'li rüzgarda floor PTC değerindedir. 2026'da §45Y alternatif tutarı 3.1¢/kWh, yani \$31/MWh, bu yüzden böyle bir floor −\$31/MWh civarı olur. Bu uygulama temsilîdir. P.L. 119-21, 2026-07-04'ten sonra inşaatına başlanan ve 2027-12-31'den sonra devreye giren rüzgar ve güneş için krediyi kapatır, yani bu floor yeni projelerde değişecektir.

**Adım 10, FTR.** Düğümden hub'a 45 MW FTR alalım ve bazın tamamını congestion sayalım. Bu en iyimser varsayımdır. FTR $45\times46=$ \$2,070 öder. Baz maliyeti \$3,320'dir. \$1,250 açık kalır. FTR'ın alım bedeli bu hesaba dahil değildir.

**Aylık ölçek.** 20,000 MWh, hub-settled, üretim ağırlıklı hub \$42, düğüm \$36. Bu ikisi temsilîdir. Strike olarak LevelTen'in \$64.23 değeri yer tutucu kullanılır.

1. Alıcı öder: $(64.23-42)\times20{,}000=$ \$444,600.
2. Piyasa geliri: $36\times20{,}000=$ \$720,000.
3. Toplam \$1,164,600, yani \$58.23/MWh. Aradaki \$6 bazdır.
4. Hub −\$10 olan bir saatte floor yoksa alıcı MWh başına \$74.23 öder.
5. LBNL'in 2025 solar piyasa değeri \$41/MWh'tir. \$64.23 ile fark kabaca \$23/MWh eder. Sepetler aynı değildir, bu yüzden bu sayı yalnızca büyüklük verir. Alıcı REC ve uzun vadeli hedge için para öder.

**Gerçek bir baz uç noktası.** Ağustos 2019'da ERCOT North hub'ı \$9,000/MWh'e çıktı, düğüm fiyatları \$1,000'de kaldı (Norton Rose). O dönemin tavanı \$9,000'dı, bugünkü HCAP \$5,000'dır. Üretime bağlı, temsilî \$28'lik hub-settled sözleşmede o saat $28+(1{,}000-9{,}000)=$ −\$7,972/MWh eder. Sabit bloğun tuzağı da aynı döneme ait: 50 MWh'i \$20'ye satmış ve üretememiş bir proje, açığı \$9,000'dan kapatınca bir saatte $50\times8{,}980=$ \$449,000 kaybeder (Norton Rose, 2019).

**Gerçek fiyatla baz ayrışması, 2026-10-30, HE18.** MISO'da `EAI.WSTMMP.ARR` 109.48, `INDIANA.HUB` 77.34. Baz +\$32.14 = congestion +35.93 + kayıp −3.79. ISO-NE'de `UN.ALTRESCO13.8ALTR` 38.45, `.H.INTERNAL_HUB` 40.35. Baz −\$1.90 = congestion 0.00 + kayıp −1.90. Bu düğümler proje değildir, yalnızca bazın iki yönde ve iki bileşenle çıkabildiğini gösterir.
:::

::: dikkat
**Ortalama baz riski küçük gösterir.** Örnekte basit ortalama baz −\$7.67, üretim ağırlıklı baz −\$12.30/MWh'tir. Baz en çok üretimin zirve yaptığı saatte açılır. Ortalama ile model kurarsan gelir \$20.33 çıkar, gerçek \$15.70'tir. 270 MWh'te fark \$1,250'dir. Baz ve şekli ayrı ayrı ortalamayıp toplama. Saatlik hesapla.
:::

::: dikkat
**VPPA faturayı hedge etmez.** Sözleşme alıcının tüketimine bakmaz, başka bir bölgedeki hub'a bağlı olabilir. Alıcının sonucu CFD'dir, faturası aynen durur. Hyperscaler'lar da bu ayrımı yapıyor: 2026-09-02 tarihli bir panelde VPPA, veri merkezinin "gerçekten dayanmayacağı" bir sözleşme olarak anıldı.
:::

## Laboratuvar

Fiyatları ve üretimi değiştir, "Üretim %40 düşük" ve "Hub −10, taban 0" hazır ayarlarını dene, aynı \$28 sözleşmenin üç yapıda nasıl ayrıldığını izle.

{{lab:ppa-sekil}}

## Veride nerede görürsün

Sözleşme fiyatları özeldir. Uzlaşma noktası, floor, curtailment ve teminat şartları da yayımlanmaz. Hesabın girdileri ise herkese açıktır: hub ve düğüm LMP'si.

::: veri
| Ne | Sistem | Rapor | Alan |
|---|---|---|---|
| Hub ve düğüm fiyatı | PJM Data Miner 2 | `da_hrl_lmps`, `rt_hrl_lmps` | `pnode_id`, `total_lmp_da`, `congestion_price_da`, `marginal_loss_price_da` |
| Hub ve düğüm fiyatı | MISO | `YYYYMMDD_da_expost_lmp.csv`, `YYYYMMDD_rt_lmp_final.csv` | `Node`, `Type`, `Value` (`LMP`, `MCC`, `MLC`), `HE 1`-`HE 24` |
| Hub ve düğüm fiyatı | ISO-NE | `WW_DALMP_ISO_YYYYMMDD.csv`, `lmp_rt_final_YYYYMMDD.csv` | `Locational Marginal Price`, `Congestion Component`, `Marginal Loss Component` |
| Hub ve düğüm fiyatı | ERCOT | `NP4-190-CD`, `NP6-905-CD` | `settlementPoint`, `settlementPointPrice` |
| Hub ve düğüm fiyatı | SPP | `DA-LMP-SL-*.csv`, `RTBM-LMP-SL-*.csv` | `LMP`, `MEC`, `MCC`, `MLC` |
| Hub ve düğüm fiyatı | CAISO OASIS | `PRC_LMP`, `TH_SP15_GEN-APND` | `MCE`, `MCC`, `MCL` |
| Zone fiyatı | NYISO | `damlbmp`, `realtime` | `LBMP ($/MWHr)` |
| PPA fiyat seviyesi | LBNL | Utility-Scale Solar, 2026 Edition | PPA fiyatları, Wholesale Market Value and Net Value |
| Teklif fiyatları | LevelTen | Quarterly PPA Price Index | Core-Markets P25. Tamamı abonelere açıktır |
| Santral düzeyinde değer | OEDI | LBNL'in saatlik değer verisi | Bu kaynağın yalnızca başlığı okundu |
| Solar şeklinde forward | ICE, Nodal Exchange | ICE PJJ, HE1000-1700 7x Western Hub. Nodal saatlik kontratlar | Fiyat, ay |
| Physical satış kayıtları | FERC EQR, PUDL aynası | `core_ferceqr__transactions` | Satır düğümü adlandırır. ERCOT içi işlemler kapsam dışıdır. Tek tek PPA eşleştirmesi denenmedi |
:::

Kendi yakalama oranını hesaplamak için tek gereken saatlik üretim profili ve yukarıdaki fiyat dosyalarıdır. $\bar P^{cap}$ formülünü hub için bir kez, düğüm için bir kez uygula. Aradaki fark üretim ağırlıklı bazdır.
