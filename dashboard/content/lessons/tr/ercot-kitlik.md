---
id: ercot-kitlik
track: rezerv
title: "ERCOT: ORDC'den ASDC'ye"
minutes: 30
status: taslak
as_of: 2026-11-01
updated: 2026-12-28
labs: []
sources:
  - title: "ERCOT staff ve W. Hogan, Back Cast of Interim Solution B to Improve Real-Time Scarcity Pricing (2013-03-21)"
    url: "https://lmpmarketdesign.com/papers/Back_Cast_of_Interim_Solution_B_Improve_Real_Time_Scarcity_Pricing_Whitepaper.pdf"
    section: "s. 8, 9, 17, Tablo 11, ek s. 27, denklem (8). Son protokol değil, geriye dönük çalışma"
  - title: "W. Hogan ve S. Pope, Priorities for the Evolution of an Energy-Only Electricity Market Design in ERCOT (2017-05-09)"
    url: "https://lmpmarketdesign.com/papers/Hogan_Pope_ERCOT_050917.pdf"
    section: "s. 15, X 2,000 MW ve VOLL 9,000 dolar (2017 itibarıyla)"
  - title: "Potomac Economics, 2025 State of the Market Report for the ERCOT Electricity Markets (2026-06)"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf"
    section: "s. xi, 7-8, 12, 13, 20, 23, 25, 43, 49, 119, 125, 127, 129, 134, A-4, A-6 ile A-10 (PDF s. 160-168), Tablo A1 ile A3"
  - title: "Potomac Economics, FY2025-26 Q3 IMM Quarterly Market Report (2026-07)"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/07/FY2025-26-Q3-IMM_Quarterly_Market_Report.pdf"
    section: "s. 4, açık adder artık üretilmiyor"
  - title: "16 Texas Administrative Code §25.509, LII kopyası (son değişiklik 2023-12-20)"
    url: "https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-509"
    section: "HCAP, LCAP ve Peaker Net Margin"
  - title: "ERCOT Current Day Reports şeması"
    url: "https://raw.githubusercontent.com/ercot/api-specs/main/cdr/Current_Day_Reports.xsd"
    section: "SystemLambda, RTORPA, RTOFFPA, RTOLCAP, RTOFFCAP, RTORDPA"
  - title: "ERCOT EWS mesajı: RT 15-Minute Price Adders"
    url: "https://developer.ercot.com/applications/ews/Market%20Information%20Messages/RT%2015-Minute%20Price%20Adders/"
    section: "RTRDPA, RTRDPRU, RTRDPRD, RTRDPRRS, RTRDPECRS, RTRDPNS"
  - title: "ERCOT EWS mesajı: RT SCED Price Adders"
    url: "https://developer.ercot.com/applications/ews/Market%20Information%20Messages/RT%20SCED%20Price%20Adders/"
    section: "SCED aralığı başına adder alanları"
  - title: "ERCOT Public API sürüm notları"
    url: "https://developer.ercot.com/applications/pubapi/relnotes/"
    section: "2025-R11, RTC+B canlıya geçişi ve yeni raporlar"
  - title: "ERCOT Public API şartnamesi"
    url: "https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json"
    section: "NP4-188-CD, NP6-322-CD, NP6-788-CD, NP6-905-CD yolları. RTC+B'nin gerisinde"
  - title: "gridstatus istemci kodu, ercot.py"
    url: "https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/ercot.py"
    section: "Rapor tipleri 13221, 24889, 24891, 24893, 24898, 26382-26384"
  - title: "gridstatus CHANGELOG"
    url: "https://github.com/gridstatus/gridstatus/blob/main/CHANGELOG.md"
    section: "2026-08-27, NPRR1290 ve NPRR1323 ile capped ve uncapped fiyatlar"
  - title: "Energy Capital Podcast, The New Rules Behind ERCOT Prices with Andrew Reimers (2026-02-18)"
    url: "https://www.texasenergyandpower.com/p/the-secret-rules-behind-ercot-prices"
    section: "20:36, 40:38, 41:32, 43:25. Monitörün ERCOT müdür yardımcısı konuşuyor; ERCOT'un görüşü bölümde yok"
  - title: "Energy Choice Matters, PUCT'nin NPRR 1309 kararı (2026-07-09)"
    url: "https://www.energychoicematters.com/stories/20260709c.html"
    section: "NPRR 1309 (DRRS) onayı. Basın haberi, karar metni okunmadı"
quiz:
  - q: "ORDC döneminde bir SCED aralığı. VOLL 5,000 dolar, $\\lambda$ 100 dolar, $\\pi_S=0.20$, $\\pi_{NS}=0.10$. Enerji fiyatı kaç dolar/MWh olur?"
    choices: ["590", "835", "1,570", "5,000"]
    answer: 1
    why: "v = 4,900. $P_{NS}$ = 4,900 × 0.5 × 0.10 = 245. $P_S$ = 4,900 × 0.5 × 0.20 + 245 = 735. Fiyat 100 + 735 = 835. 590, $P_{NS}$ terimini unutur. Oysa online rezerv ikinci yarım saatte de değerlidir. 1,570 ise 0.5 çarpanını atar."
  - q: "ORDC döneminde $\\lambda$ 300 dolar. Hem $R_S$ hem $R_{SNS}$, X'in altında. VOLL 5,000 dolar. Enerji fiyatı kaç dolardır?"
    choices: ["4,700", "5,000", "5,300", "9,700"]
    answer: 1
    why: "İki olasılık da 1 olur, $P_S=v=4{,}700$ çıkar. Fiyat 300 + 4,700 = 5,000. v'nin VOLL eksi $\\lambda$ olmasının nedeni budur: toplam fiyat VOLL'de durur. 5,300, adder'ı VOLL sanan hatadır."
  - q: "RTC sonrası bir aralık. Marjinal ünitenin enerji teklifi 60 dolar, rezerv teklifi 5 dolar. Ünite iki ürünü de iç noktada üretiyor. ASDC'nin kısmen dolu basamağı 1,000 dolar. LMP kaç dolar olur?"
    choices: ["1,000", "1,055", "1,060", "1,065"]
    answer: 1
    why: "$\\lambda=c_i+\\mathrm{MCPC}-o_i$ = 60 + 1,000 − 5 = 1,055. Yük 1 MW artınca ünite 1 MW enerjiye geçer (+60), rezerv teklifinden kurtulur (−5), eksik rezerv 1 MW büyür (+1,000). Üstüne ayrıca kıtlık adder'ı eklenmez, çünkü değer zaten LMP'nin içindedir."
  - q: "Sanal yan hizmet satıcısı DAM'de 100 MW NSRS'i 3.94 dolardan sattı. Gerçek zamanda hiç rezerv tutmadı ve MCPC 1.10 dolar çıktı. Saatlik net tutar kaç dolardır?"
    choices: ["+110", "+284", "+394", "+504"]
    answer: 1
    why: "Net = 100 × 3.94 + (0 − 100) × 1.10 = 394 − 110 = 284. Day-ahead ödülü finansal bir pozisyondur, geri alımı gerçek zaman fiyatından yapılır. +394 geri alımı unutur. Aynı pozisyon, RT MCPC 1,000 dolar olduğunda ağır zarar yazar."
  - q: "Sakin bir saatte NSRS ödülleri AS Plan'ın 1,400 MW üstünde çıkıyor. En doğru okuma hangisi?"
    choices: ["Sistem sıkılaşıyor, operatör fazladan rezerv istiyor", "AORDC 10,000 MW uzunluğunda olduğu için fark NSRS eğrisine yazılır, bu bir model sonucudur", "Sanal teklifler NSRS gereksinimini artırmıştır", "Reg-Up eğrisi NSRS'e kaymıştır"]
    answer: 1
    why: "Dört yukarı yönlü eğrinin toplamı sabit AORDC'ye eşit olmak zorundadır. Plan 10,000 MW'ın altındaysa artan hacim NSRS eğrisine gider. Monitör 2025-12-05 ile Şubat 2026 arasında ortalama yaklaşık 1,400 MW ölçtü. Bu hacmi sıkılık işareti saymak hatadır."
---

ERCOT, Texas sisteminin operatörüdür ve kapasite piyasası yoktur. Sabit maliyeti karşılayan sinyal enerji ve rezerv fiyatlarının kendisidir. Monitörün (IMM, bağımsız piyasa izleyicisi) sözüyle kıtlık geliri, bu tasarımda "the primary mechanism that drives revenue and signals investment decisions" konumundadır. O yüzden rezerv azaldığında fiyatın nasıl yükseldiği, ERCOT'ta yalnız işletme ayrıntısı değil, yatırım kararının formülüdür. ERCOT bu fiyatı 2014'ten 2025-12-05'e kadar ORDC adder ile, o tarihten beri ASDC eğrileriyle üretir. Bu ders iki hesabı, takası ve eski seriyi yenisine bağlarken yapılan hatayı öğretir.

## Nasıl çalışır

**Ortak fikir.** Rezerv inceldikçe yük atma olasılığı artar. Bir MW rezervin değeri, o MW'ın önlediği beklenen yük atma kaybıdır. Yani olasılık çarpı VOLL (Value of Lost Load, karşılanmayan yükün değeri).

**Eski tasarım: ORDC adder (emekli).** ORDC, Operating Reserve Demand Curve, rezerv talep eğrisidir. SCED (Security-Constrained Economic Dispatch, gerçek zaman dağıtım modeli) enerjiyi çözerken yan hizmet (AS, ancillary service) miktarları sabitti. Dağıtım bittikten sonra ERCOT kalan rezerve bakar, iki fiyat hesaplardı: online rezerv adder'ı $P_S$ ve offline rezerv adder'ı $P_{NS}$. $P_S$ enerji fiyatına eklenirdi. Değer dağıtımın dışında hesaplandığı için dağıtımı değiştiremezdi.

Saat iki yarım saate bölünür. İlk yarım saatte yalnız online rezerv yetişir. İkinci yarım saatte offline üniteler de yetişir. Bu yüzden online rezerv iki terimi de kazanır, offline rezerv yalnız ikinciyi.

Üretim adder'ı daha yüksek enerji fiyatı olarak alırdı. Dağıtılmayan rezerv ise AS imbalance takası ile alırdı. QSE (Qualified Scheduling Entity, ERCOT ile işlem yapan temsilci) rezervde uzun ise adder'ı alır, kısa ise öderdi.

Sabitlenmiş rezervin ne kadar pahalıya gelebildiğini 2023 yazında ECRS gösterdi. Ürün binlerce MW'ı dağıtımın dışında tuttu. Kapasite rezervde beklerken SCED kıtlık gördü ([Energy Capital Podcast, 2026-02-18, 20:36](https://www.texasenergyandpower.com/p/the-secret-rules-behind-ercot-prices)). Monitör, operatörlerin ECRS'yi çoğu kez ancak kıtlık fiyatı başladıktan sonra serbest bıraktığını ekler. Fazla maliyeti 2023 için yaklaşık \$12 milyar, 2024 için \$720 milyon, 2025 için \$90 milyon olarak tahmin eder ([2025 raporu, PDF s. 156](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf#page=156)).

**Yeni tasarım: RTC+B ve ASDC.** RTC+B, Real-Time Co-optimization plus Batteries, 2025-12-05'te canlıya geçti. SCED artık enerji ve rezervi aynı problemde çözer. Bataryanın şarj durumu da modele girer. ORDC yerine her ürün için bir ASDC (Ancillary Service Demand Curve) gelir. Eğri, o ürünün eksiğine biçilen ceza fiyatını tanımlar. Monitörün sözüyle "the real-time market can go short on AS in favor of energy when system conditions are tight". Optimizasyon, 1 MW'ı enerjide mi rezervde mi tutacağına aynı fiyat listesiyle karar verir. Kıtlık değeri LMP'nin içine doğal yoldan girer ve ayrı bir adder çıkmaz.

Yukarı yönlü dört ürün vardır: Reg-Up (yukarı regülasyon), RRS (Responsive Reserve Service), ECRS (ERCOT Contingency Reserve Service), NSRS (Non-Spinning Reserve Service). Üç kural eğrileri bağlar:

1. **Toplam kural.** Dört eğri, Komisyon politikası gereği, sabit bir AORDC'ye (Aggregate ORDC) toplanmak zorundadır. AORDC, ORDC'nin RTC öncesi fiyat sonuçlarından türetilmiş sabit bir eğridir ve 10,000 MW'a kadar tanımlıdır.
2. **Artık hacim.** Dört ürünün AS Plan toplamı 10,000 MW'ın altındaysa fark NSRS eğrisine yazılır. Böylece NSRS bir artık kalem olur.
3. **Taban.** NPRR 1269 ile AS eksikleri için 15 dolar/MWh taban fiyat geldi. Hem day-ahead hem gerçek zamanda geçerlidir.

**Takas.** Day-ahead AS ödülleri artık finansal pozisyondur: "function as financial positions, like energy awards". Gerçek zaman ile aradaki fark gerçek zaman fiyatından kapanır. Sanal (virtual) AS teklifleri 2025-12-06'dan beri DAM (Day-Ahead Market) içindedir.

**RDPA kaldı.** Reliability Deployment Price Adder, operatörün piyasa dışı işlemlerinin fiyatı bastırmasını düzeltir. RUC (Reliability Unit Commitment) bunun örneğidir. Bu adder RTC ile bitmedi, enerji ve her AS ürünü için ayrı üretilir hale geldi. Piyasa iki kez çalışır: biri gerçek koşullarla, biri güvenilirlik işlemleri yokmuş gibi. AS RDPA, bu iki çalışmanın MCPC farkıdır. MCPC, Market Clearing Price for Capacity, kapasite takas fiyatıdır.

### Durum ve tartışma (2026-11-01)

| Tarih | Olay | Durum |
|---|---|---|
| 2014 | ORDC adder başladı | Tarihsel |
| 2025 | ORDC 57 saat aktif, yıllık ortalamaya 0.02 dolar/MWh altı | Son tam yıl |
| 2025-12-05 | RTC+B canlı, ORDC bitti, ASDC başladı | Yürürlükte |
| 2025-12-06 | DAM içinde sanal AS | Yürürlükte |
| 2026-01-21 ile 27 | Winter Storm Fern, NSRS kıtlık hacminin %45'i | Ölçüm |
| 2026 | "ASDC Review", ERCOT'un 2026 RTC listesinde ilk öncelik | Açık, sonuç notlarda yok |
| 2026-07-09 | PUCT, DRRS'yi (Dispatchable Reliability Reserve Service) kuran [NPRR 1309'u](https://www.energychoicematters.com/stories/20260709c.html) onayladı | Onaylandı, henüz uygulanmadı |
| 2026-08-27 | NPRR1290 ve NPRR1323 ile capped yanında uncapped fiyat yayımı | Yeni |

Monitörün eleştirisi nettir. ASDC'lerin arkasındaki VOLL, 1-in-10 güvenilirlik standardının ima ettiği değerin çok altındadır. Monitör derin kıtlığın 5,000 dolarda kaldığını söyler ve sığ segmentler için 35,000 ile 40,000 dolar önerir. AORDC'ye bağlı eğrilerin önemli kıtlık geliri üretmesini "virtually impossible" bulur. Bu bir öneridir, kural değildir. Aynı rapor düşük net gelirli yılları olağan sayar ve yeterliliği tehdit etmediğini söyler. ERCOT'un kendi savunması okunan belgelerde yok.

İlk ölçüm, 2025-12-05 ile Şubat 2026 arası, monitörün Tablo A1 ile A3'ten:

| Ürün | Batarya süre kuralı | Ort. day-ahead | Ort. gerçek zaman | Kıtlık saati | Ort. MW eksik | Kıtlıkta ort. MCPC |
|---|---|---:|---:|---:|---:|---:|
| Reg-Up | 30 dk | 3.57 | 1.20 | yok | yok | yok |
| Reg-Down | listelenmemiş | 1.79 | 1.13 | yok | yok | yok |
| RRS | 30 dk | 3.30 | 0.41 | 1.6 | 35.2 | 131.6 |
| ECRS | 1 saat | 3.67 | 0.71 | 4.0 | 214.6 | 78.0 |
| NSRS | 4 saat | 3.94 | 1.10 | 25.9 | 702.2 | 22.5 |
| Enerji | 5 dk | 50.21 | 37.03 | | | |

Fiyatlar \$/MW-saat, enerji \$/MWh. Monitör, RUC taahhütlerinin bir yıl öncesine göre %80 düştüğünü ve toplam AS ödüllerinin %10'undan fazlasının tek bir SCED aralığında kaynak değiştirebildiğini yazar. Genel kanısı: sistem büyük bozukluk olmadan beklendiği gibi çalışıyor, ASDC biçimi ve süre kısıtlarında sorun var, en çok NSRS'te. Bu veri yalnız üç aylıktır. Sonraki aylar için notlarda eşdeğer tablo yok.

**Dört saat kuralı bataryaya ne yapar.** Batarya, bir rezervi ancak o ürünün istediği süre boyunca sürdürebileceği kadar satabilir: $r_{\max}=\min(P,\ E/H)$. Burada $P$ MW cinsinden güç, $E$ MWh cinsinden depolanmış enerji, $H$ saat cinsinden süre kuralıdır. Monitörde ERCOT üzerine çalışan Andrew Reimers 100 MW, 100 MWh'lik bir batarya örneği verir. Bu batarya bir saat boyunca 100 MW enerji ya da $100/4=25$ MW NSRS satabilir. O saat için NSRS'nin tercih edilmesi, enerji fiyatının $100/25=4$ katından fazla ödemesine bağlıdır. Batarya bu yüzden enerji satar ve kıtlık uzarsa boş kalır ([Energy Capital Podcast, 2026-02-18, 43:25](https://www.texasenergyandpower.com/p/the-secret-rules-behind-ercot-prices)). Monitörün raporu aynı gerekçeyi kurar ve bir saatlik kural önerir ([PDF s. 149](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf#page=149)).

Bu okumanın üç sınırı var:

- Dört katsayısı tek bir saati karşılaştırır. NSRS ödülü devreye alınmayan batarya şarjını korur ve sonraki saatte yeniden satabilir. Bu bizim notumuzdur, monitörün değil.
- Monitör, NSRS'nin ortalamada ECRS'nin dört, RRS'nin sekiz katı fiyattan kapandığını ve bunun süre kurallarıyla uyumlu olduğunu yazar ([PDF s. 167](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf#page=167)). Yukarıdaki tablonun ortalamalarını bölmek ise yalnız 1.5 ve 2.7 verir. Oranların ortalaması, ortalamaların oranı değildir. İkisini karıştırma.
- ERCOT şimdilik dört saat kuralını koruyor. NPRR 1309'un ERCOT Technical Advisory Committee'nin onayladığı hali, DRRS başlayınca kuralı iki saate indirir ([PDF s. 65](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf#page=65)). İki saatte aynı batarya 50 MW satabilir ve katsayı ikiye düşer. PUCT, NPRR 1309'u 2026-07-09'da onayladı. Karar metni okunmadığı için iki saat hükmü ve başlangıç tarihi doğrulanmadı.

Monitörün daha geniş çözümü çok aralıklı (multi-interval) gerçek zaman piyasasıdır. Bu piyasa en az otuz dakika ileriye bakar ve şarjı daha değerli bir aralık için tutabilir ([PDF s. 151](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf#page=151)). Bu bir öneridir. Reimers, önerinin ERCOT'un paydaş sürecinden geçmesinin çok uzun süreceğini söyler.

## Hesap

::: dikkat
**Kanıt sınırı.** ERCOT Nodal Protocols, ORDC metodoloji belgesi ve NPRR metinleri notlar yazılırken erişilemedi (HTTP 403). ORDC formülü 2013 ERCOT personel makalesinden gelir. Bu makale geriye dönük bir çalışmadır, son protokol değildir. ASDC formu, monitörün tarifinden türetilmiş standart biçimdir, ERCOT'un kendi notasyonu değildir. Sayısal AORDC ve ASDC değerleri okunmadı. Protokol bölümü gösterilemeyen yerde tablo bunu söyler.
:::

### 1. ORDC adder (2014 ile 2025-12-05, emekli)

::: formul
$$\pi(R)=\begin{cases}\mathrm{LOLP}(R-X), & R-X\ge 0\\ 1, & R-X<0\end{cases}$$

$$\mathrm{LOLP}_{NS}(y)=1-\Phi\!\left(\frac{y-\mu}{\sigma}\right),\qquad \mathrm{LOLP}_{S}(y)=1-\Phi\!\left(\frac{y-\mu'}{\sigma'}\right)$$

$$\mu'=\delta\mu=0.5\,\mu,\qquad \sigma'=\frac{\delta}{\sqrt{\delta^{2}+(1-\delta)^{2}}}\,\sigma=0.707\,\sigma,\qquad \delta=0.5\ \text{saat}$$

$$v=\mathrm{VOLL}-\lambda$$

$$P_{NS}=v\,(1-0.5)\,\pi_{NS}(R_{SNS}),\qquad P_{S}=v\cdot 0.5\cdot\pi_{S}(R_{S})+P_{NS}$$

$$\text{Enerji fiyatı}=\lambda+P_S,\qquad \text{AS imbalance}=(R^{RT}-R^{\text{yük.}})\cdot P\cdot\Delta t$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $R_S$ | Online rezerv: SCED'deki ünitelerin HSL'ye (High Sustained Limit, sürdürülebilir üst sınır) kadar yüklenmemiş kapasitesi artı RRS sağlayan Load Resource'lar | MW | 2013 makalesi, s. 8 |
| $R_{SNS}$ | $R_S$ artı Non-Spin sağlayan veya 30 dakikada soğuk kalkabilen offline üniteler | MW | Aynı |
| $X$ | Minimum contingency level. Bunun altında LOLP 1 sayılır | MW | Aynı |
| $\mu,\sigma$ | Saatlik rezerv hatasının ortalaması ve standart sapması: saat öncesi tahmini rezerv eksi saat içinde bulunan rezerv. 4 mevsim × 6 dört saatlik blok, 24 çift | MW | Aynı, s. 17, Tablo 11 |
| $\Phi$ | Standart normal birikimli dağılım | yok | Aynı |
| $\lambda$ | Enerjinin marjinal maliyeti, SCED system lambda | \$/MWh | Aynı |
| VOLL | Karşılanmayan yükün değeri. Çalışmada sistem teklif tavanına eşit | \$/MWh | Aynı |
| $v$ | Net yük kesintisi değeri | \$/MWh | Aynı, s. 8 |
| $\delta$ | Saatin online rezervin tek başına kaldığı payı | saat | Aynı, ek s. 27, denklem (8) |
| $P_S,P_{NS}$ | Online ve offline rezerv adder'ı | \$/MWh | Aynı |
| $R^{RT}-R^{\text{yük.}}$ | QSE'nin gerçek zamandaki rezervi eksi yükümlülüğü. Uzunsa alır, kısaysa öder | MW | Aynı, s. 9. Formül biçimi notların okuması |
| $\Delta t$ | Takas aralığı, 15 dakikada 0.25 | saat | Örnek okuması |

$\lambda$ neden VOLL'den çıkar? Makalenin sözüyle, nihai enerji maliyeti tavanı aşmasın diye. İki rezerv de $X$'in altındaysa $P_S=v$ olur ve $\lambda+P_S=\mathrm{VOLL}$ çıkar.

| Parametre | Değer | Tarih | Kanıt |
|---|---|---|---|
| $X$, geriye dönük testte | 1,375 ve 1,750 MW | 2013 | 2013 makalesi |
| $X$, uygulamada | 2,000 MW | 2017 itibarıyla | Hogan ve Pope, ikincil |
| VOLL | 9,000 dolar/MWh | 2017 itibarıyla | Hogan ve Pope, ikincil |
| HCAP, yüksek teklif tavanı | 5,000 dolar/MWh ve 5,000 dolar/MW-saat | Güncel kural metni | 16 TAC §25.509 |
| LCAP, düşük teklif tavanı | 2,000 dolar/MWh | Peaker Net Margin üç kat CONE'u geçince yılın kalanında | 16 TAC §25.509 |
| $\mu,\sigma$, yaz, saat 15 ile 18 | −270.54 ve 1,284.96 MW | 2013 çalışması | Tablo 11 |

Peaker Net Margin hesabı `muzayedesiz-yeterlilik` dersindedir. §25.509'un LII kopyası hâlâ ORDC'den söz eder. Monitör ise eğrinin kalktığını yazar. Kural metni tasarımın gerisinde kalmış olabilir.

### 2. ASDC ve ortak optimizasyon (2025-12-05'ten beri)

::: formul
$$\min\ \sum_i c_i g_i+\sum_{i,p} o_{ip} r_{ip}-\sum_p\int_0^{Q_p} D_p(q)\,dq$$

$$\text{kısıtlar:}\quad \sum_i g_i=L\ [\lambda],\qquad \sum_i r_{ip}=Q_p\ [\mathrm{MCPC}_p],\qquad g_i+\sum_p r_{ip}\le \bar P_i$$

$$\lambda=c_i+\mathrm{MCPC}_p-o_{ip}\qquad\text{(sınırlarına dayanmamış, iki ürünü de üreten ünite)}$$

$$\sum_{p\in\{\text{Reg-Up, RRS, ECRS, NSRS}\}} D_p(\cdot)=\mathrm{AORDC}(\cdot)$$

$$\text{NSRS fazlası}=\max\Big(10{,}000-\sum_p \text{AS Plan}_p,\ 0\Big)$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $c_i,o_{ip}$ | Ünitenin enerji teklifi ve $p$ ürünü için rezerv teklifi | \$/MWh, \$/MW-saat | Standart form |
| $g_i,r_{ip}$ | Enerji ve rezerv ödülü | MW | Standart form |
| $L$ | Yük | MW | Standart form |
| $\bar P_i$ | Ünite kapasitesi | MW | Standart form |
| $D_p(q)$ | $p$ ürününün ASDC'si: $q$ MW'taki rezervin değeri | \$/MW-saat | Monitör, s. 125 |
| $Q_p$ | Takas edilen rezerv | MW | Standart form |
| $\lambda$ | Yük kısıtının gölge fiyatı, tek bölgede LMP | \$/MWh | Standart form |
| $\mathrm{MCPC}_p$ | Rezerv kısıtının gölge fiyatı | \$/MW-saat | Monitör, s. A-6 |
| AORDC | Aggregate ORDC, sabit eğri, 10,000 MW'a kadar | \$/MW-saat, MW | Monitör, s. A-7 |
| AS Plan | ERCOT'un ürün başına rezerv planı | MW | Monitör, s. A-7 |
| 15 | Eğrinin taban fiyatı, NPRR 1269 | \$/MWh | Monitör, s. 49 |

Monitör "aggregate" der. Toplamanın tam kuralı ve sayısal eğri okunmadı. NPRR 1268 de ASDC tanımlar, metni okunmadı. Kimlik türetimi `ortak-optimizasyon` dersindedir.

### 3. RTC sonrası takas ve RDPA

::: formul
$$\text{Net}=Q^{DA}\cdot\mathrm{MCPC}^{DA}+(Q^{RT}-Q^{DA})\cdot\mathrm{MCPC}^{RT}$$

$$\mathrm{RDPA}^{AS}_p=\mathrm{MCPC}^{\text{işlem yok}}_p-\mathrm{MCPC}^{\text{gerçek}}_p$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $Q^{DA}$ | Day-ahead AS ödülü, finansal pozisyon | MW | Monitör, s. A-4 |
| $Q^{RT}$ | Gerçek zaman AS ödülü | MW | Okuma |
| $\mathrm{MCPC}^{DA},\mathrm{MCPC}^{RT}$ | Day-ahead ve gerçek zaman takas fiyatı | \$/MW-saat | Monitör, Tablo A2 |
| $\mathrm{MCPC}^{\text{işlem yok}}$ | Güvenilirlik işlemi yokmuş gibi çalışan karşı senaryo | \$/MW-saat | Monitör, s. A-10 |

İki formül de notların okumasıdır. Monitör RDPA için yalnız "the difference" der, işaret yorumdur. Gerçek zaman AS takasının resmi tutar formülleri Protocols §6.7.5 ve §6.7.6'dadır ve okunmadı. Tasarım ilkesi ürün başına ve 15 dakikalık imbalance'tır. Enerji RDPA formülü, 15 dakikalık RTSPP (Real-Time Settlement Point Price) denklemi ve kimin hangi AS maliyetini taşıdığı da okunmadı. Bu yüzden burada verilmiyor.

### 4. Kıtlık gelirinden yatırım sinyaline

::: formul
$$H=\frac{\mathrm{CONE}\times 1{,}000}{P^{\text{tavan}}-c}$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $H$ | Sabit maliyeti tek başına karşılayan, tavandaki saat sayısı | saat/yıl | Notların hesabı |
| CONE | Cost of New Entry. Planlama değeri 140 dolar/kW-yıl (Temmuz 2024). Eski değer 105. Brattle incelemesi 200'ün üstünü getirebilir | \$/kW-yıl | Monitör, 2025 raporu |
| $P^{\text{tavan}}$ | Fiyat tavanı, burada HCAP | \$/MWh | 16 TAC §25.509 |
| $c$ | Santralin marjinal maliyeti | \$/MWh | Temsili |

### Piyasalar nasıl ayrılır

| Piyasa | Kıtlık biçimi (2026-11-01) | Rezerv optimizasyonda mı |
|---|---|---|
| ERCOT, 2025-12-05 öncesi | LOLP çarpı (VOLL − $\lambda$), dağıtım dışında | Hayır |
| ERCOT, bugün | Ürün başına eğimli ASDC, toplamı AORDC'ye eşit | Evet |
| PJM | Hizmet başına iki basamak | Evet |
| MISO | Toplam rezerv üzerinde tek eğimli eğri, System VOLL 35,000 dolar ile ölçekli LOLP | Evet |
| NYISO | Basamaklar | Evet |
| ISO-NE | Sabit RCPF değerleri | Evet |
| SPP | Scarcity factor | Evet |

Her ürün için ayrı eğimli eğri kullanıp bir hedef şekle toplayan tek piyasa ERCOT'tur. Ayrıntı `ceza-faktorleri` ve `rezerv-egrileri` derslerindedir. Bir fark daha var: PJM'de sabit maliyet sinyalini kapasite piyasası taşır, ERCOT'ta kıtlık fiyatı taşır.

## Örnek

Bütün örnekler **temsilidir**, kod ile çalıştırıldı (scipy, doğrusal program için HiGHS). Örnek 3'teki fiyatlar gerçektir, MW değerleri temsilidir.

### Örnek 1: ORDC adder

::: ornek
**Girdi.** 2013 parametreleri, yaz, saat 15 ile 18: $\mu=-270.54$, $\sigma=1{,}284.96$. VOLL 5,000 dolar, $X$ 2,000 MW, $\lambda$ 60 dolar, $R_S$ 4,000 MW, $R_{SNS}$ 4,800 MW. Bu karışım gerçek bir günü temsil etmez: 2013'ün $\mu,\sigma$ değerleri, 2017'nin $X$ değeri ve bugünün HCAP'i birlikte hiç uygulanmamış olabilir.

1. $v=5{,}000-60=4{,}940$.
2. Offline taraf: $y=4{,}800-2{,}000=2{,}800$, $z=(2{,}800+270.54)/1{,}284.96=2.3896$, $\pi_{NS}=0.00843$.
3. Online taraf: $\mu'=-135.27$, $\sigma'=908.47$, $y=2{,}000$, $z=(2{,}000+135.27)/908.47=2.3504$, $\pi_S=0.00938$.
4. $P_{NS}=4{,}940\times 0.5\times 0.00843=$ **20.83 dolar/MWh**.
5. $P_S=23.16+20.83=$ **43.99 dolar/MWh**.
6. Enerji fiyatı: $60+43.99=$ **103.99 dolar/MWh**.
7. Takas: 15 dakikada 20 MW online rezerv uzun olan QSE $20\times 43.99\times 0.25=$ **219.95 dolar** alır. Aynı MW yalnız offline olsaydı **104.15 dolar** alırdı.

**Rezerv inerken.**

| $R_S$ | $R_{SNS}$ | $X$ | $\pi_S$ | $\pi_{NS}$ | $P_{NS}$ | $P_S$ | Enerji fiyatı |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 6,000 | 6,800 | 2,000 | 0.00000 | 0.00004 | 0.10 | 0.10 | 60.10 |
| 4,000 | 4,800 | 2,000 | 0.00938 | 0.00843 | 20.83 | 43.99 | 103.99 |
| 2,800 | 3,300 | 2,000 | 0.15162 | 0.11081 | 273.69 | 648.20 | 708.20 |
| 1,900 | 2,600 | 2,000 | 1.00000 | 0.24905 | 615.15 | 3,085.15 | 3,145.15 |
| 1,500 | 1,800 | 2,000 | 1.00000 | 1.00000 | 2,470.00 | 4,940.00 | 5,000.00 |
| 4,000 | 4,800 | 3,000 | 0.10571 | 0.05355 | 132.27 | 393.38 | 453.38 |

**Üç şeyi oku.**

- **$X$'te sıçrama var.** $y=0$'da LOLP 1 değildir: $\pi_{NS}=0.41662$, $\pi_S=0.44082$. İki rezerv 2,000 MW iken $P_S=2{,}117.87$. 1,999 MW'a inince $P_S=4{,}940$.
- **Beşinci satır tavanı gösterir.** İki rezerv $X$'in altında, fiyat tam 5,000 dolar.
- **Son satır duyarlılıktır.** $X$'te 1,000 MW artış aynı rezervde adder'ı 8.94 katına çıkarır. Sonraki yıllarda $X$'in değiştiği doğrulanamadı.

VOLL 9,000 dolar alınırsa ikinci satırda $v=8{,}940$, $P_S=79.61$, enerji fiyatı 139.61 dolar olur. Adder $v$ ile doğru orantılıdır.
:::

### Örnek 2: aynı sistem, adder'dan ortak optimizasyona

::: ornek
**Girdi.** Enerji blokları: A 50,000 MW, 25 dolar. B 8,000 MW, 60 dolar. C 1,500 MW, 300 dolar. D 500 MW, 1,000 dolar. Toplam 60,000 MW. Rezerv teklifleri sıfır. Tek bir toplu rezerv ürünü var.

Toplu eğri **uydurmadır**. Yalnız 15 dolar taban ve 10,000 MW uzunluk monitörden gelir:

| Kümülatif rezerv, MW | 0-1,000 | 1,000-2,000 | 2,000-3,000 | 3,000-4,000 | 4,000-5,000 | 5,000-6,000 | 6,000-10,000 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Fiyat, \$/MW-saat | 5,000 | 3,000 | 1,000 | 300 | 100 | 40 | 15 |

**HiGHS çözümü.** Her satırda LMP'yi bir de sonlu farkla kontrol ettik: yükü 1 MW artır, yeniden çöz, amaç farkını al. Altı satırda da iki değer aynı çıktı.

| Yük | Enerji dağıtımı | Boş kapasite | Takas rezerv | MCPC | LMP | LMP − MCPC |
|---:|---|---:|---:|---:|---:|---:|
| 48,000 | A 48,000 | 12,000 | 10,000 | 0 | 25 | 25 |
| 53,800 | A 50,000, B 3,800 | 6,200 | 6,200 | 15 | 75 | 60 |
| 55,500 | A 50,000, B 5,500 | 4,500 | 4,500 | 100 | 160 | 60 |
| 57,500 | A 50,000, B 7,500 | 2,500 | 2,500 | 1,000 | 1,060 | 60 |
| 58,500 | A 50,000, B 8,000, C 500 | 1,500 | 1,500 | 3,000 | 3,300 | 300 |
| 59,400 | A 50,000, B 8,000, C 1,400 | 600 | 600 | 5,000 | 5,300 | 300 |

**57,500 MW satırı, adım adım.**

1. Boş kapasite: $60{,}000-57{,}500=2{,}500$ MW.
2. 2,500 MW eğrinin üçüncü basamağına düşer, $\mathrm{MCPC}=1{,}000$.
3. Yük 1 MW artsın. B 1 MW daha üretir, maliyet 60 dolar artar.
4. Rezerv 1 MW azalır, 1,000 dolarlık değer kaybolur.
5. $\lambda=60+1{,}000-0=$ **1,060 dolar**. Çözücü 1,060.00, sonlu fark 1,060.00.

**Aynı yük, eski tasarım.** 53,800 MW yükte 6,000 MW AS'nin B bloğuna sabitlendiğini varsay. Dağıtım B'nin geri kalan 2,000 MW'ını kullanır, sonra yığına tırmanır.

| Tasarım | Enerji dağıtımı | Saatlik enerji maliyeti | $\lambda$ | Adder | Enerji fiyatı |
|---|---|---:|---:|---:|---:|
| RTC öncesi | A 50,000, B 2,000, C 1,500, D 300 | 2,120,000 | 1,000 | 0.50 | 1,000.50 |
| RTC sonrası | A 50,000, B 3,800 | 1,478,000 | 60 | yok | 75 |

Fark saatte **642,000 dolar**. Adder satırı, Örnek 1'in formülüyle ve 6,200 MW'ın tamamı online, $\lambda=1{,}000$ varsayımıyla bulundu. Satır bilerek uçtur, çünkü bütün AS ucuz bloğa oturtuldu. Monitörün dediği budur: eski kısıt "often resulted in significantly more expensive energy dispatch solutions".

**Son satıra dikkat.** LMP 5,300 dolar, yani 5,000 doların üstünde. Bu, uydurma eğrinin ve basit modelin sonucudur. 5,000 dolarlık ASDC noktası enerji teklifiyle toplanınca tavanın nasıl bağladığı notlarda çözülmedi. Gerçek bir fiyat iddiası değildir.

**Artık hacim.** AS Plan toplamı 8,600 MW olsun. Eğri 10,000 MW olduğundan NSRS eğrisine $10{,}000-8{,}600=$ **1,400 MW** yazılır. Plan rakamı temsilidir. Sonuç, monitörün ölçtüğü ortalama fazla olan yaklaşık 1,400 MW'a denk gelsin diye seçildi.
:::

### Örnek 3: Reg-Up takası

::: ornek
**Girdi.** Gerçek ortalama fiyatlar, 2025-12-05 ile Şubat 2026: Reg-Up $\mathrm{MCPC}^{DA}=3.57$, $\mathrm{MCPC}^{RT}=1.20$. MW temsili: 50 MW day-ahead, 40 MW gerçek zaman.

1. Day-ahead kredi: $50\times 3.57=178.50$ dolar.
2. Gerçek zaman kapanışı: $(40-50)\times 1.20=-12.00$ dolar. 15 dakikalık aralıkta bu, $-3.00$ doların dört kez yazılmasıdır.
3. Saatlik net: **166.50 dolar**.

**Sanal satıcı.** $Q^{RT}=0$ ise tutar $50\times(3.57-1.20)=$ **118.50 dolar** olur. Aynı pozisyonda gerçek zaman MCPC 1,000 dolar olursa $178.50-50{,}000=$ **−49,821.50 dolar** yazılır. Ortalama fark, kuyruk riskinin karşılığıdır.

| Ürün | Day-ahead | Gerçek zaman | Fark |
|---|---:|---:|---:|
| Reg-Up | 3.57 | 1.20 | 2.37 |
| Reg-Down | 1.79 | 1.13 | 0.66 |
| RRS | 3.30 | 0.41 | 2.89 |
| ECRS | 3.67 | 0.71 | 2.96 |
| NSRS | 3.94 | 1.10 | 2.84 |

Fark sütunu bizim hesabımızdır, ortalamalar üzerinden.

**AS RDPA, temsili.** NSRS MCPC'si gerçek çalışmada 12 dolar, karşı senaryoda 40 dolar: $40-12=$ **28 dolar/MW-saat**. İşaret notların okumasıdır.
:::

### Örnek 4: kaç saat kıtlık gerekir

::: ornek
**Girdi.** Temsili CT (gaz türbini), marjinal maliyet 40 dolar/MWh. Tavan 5,000 dolar.

1. CONE 140 dolar/kW-yıl: $H=140{,}000/4{,}960=$ **28.2 saat**.
2. CONE 200 dolar/kW-yıl: $H=200{,}000/4{,}960=$ **40.3 saat**.

**Gerçekle karşılaştır.** Bir CT'nin 2025 net geliri 52.59 dolar/kW-yıl oldu, 140 doların %38'i. ORDC adder'ı 2025'te yıllık ortalamaya 0.02 dolar/MWh altında ekledi. Bunu yılın her saatinde üreten 1 MW için üst sınıra çevirirsek $0.02\times 8{,}760=175.2$ dolar/MW-yıl, yani 0.18 dolar/kW-yıl eder. Aynı yıl RDPA 0.41 dolar/MWh ve AS maliyeti yük başına 0.39 dolar/MWh idi.

Bu rakamlar ortalama bir yılı göstermez. 2025'in büyük bölümü RTC öncesidir ve ORDC katkısı 2014'ten beri en düşük düzeydeydi. Gösterdiği şey şudur: sinyal az sayıda saatte toplanır, o saatler gelmezse sabit maliyet karşılanmaz.
:::

## Veride nerede görürsün

::: veri
| Sonuç | Sistem | Rapor | Alan |
|---|---|---|---|
| Eski ORDC adder'ları (2025-12-04'e kadar) | ERCOT MIS, CDR | Rapor tipi 13221, "Real-Time ORDC and Reliability Deployment Price Adders and Reserves by SCED Interval". API kimliği NP6-323-CD | `SystemLambda`, `RTORPA`, `RTOFFPA`, `RTOLCAP`, `RTOFFCAP`, `RTORDPA` |
| Bugünkü SCED adder'ları | ERCOT EWS, API | Aynı kimlik, yeni ad "Real-Time Price Adders by SCED Interval", mesaj RT SCED Price Adders | `SystemLambda`, `RTRDPA` türevleri, `RTRRUC`, `RTDLL` ve başkaları. Alan anlamları sayfada tanımlı değil |
| 15 dakikalık RDPA | ERCOT EWS | `RT15MinPriceAdders` | `RTRDPA` (enerji), `RTRDPRU`, `RTRDPRD`, `RTRDPRRS`, `RTRDPECRS`, `RTRDPNS` |
| ASDC eğrileri | ERCOT MIS, API | Rapor tipi 24893, "DAM and SCED Ancillary Service Demand Curves". API listesinde NP4-212-CD | `ASType`, `DemandCurvePoint`, `Quantity`, `Price`, `RepeatedHourFlag` |
| RUC AS eğrileri | ERCOT MIS | Rapor tipleri 26382, 26383, 26384, saatlik, günlük, haftalık | Aynı biçim |
| Gerçek zaman MCPC | ERCOT MIS | 24891 SCED aralığı, 24898 15 dakika, 24889 RTD indicative | Ürün başına fiyat |
| Day-ahead MCPC | ERCOT API | NP4-188-CD, `/np4-188-cd/dam_clear_price_for_cap` | `ancillaryType`, `MCPCFrom`, `MCPCTo` filtreleri |
| LMP, her SCED | ERCOT API | NP6-788-CD, `/np6-788-cd/lmp_node_zone_hub` | `SCEDTimestamp`, `settlementPoint`, `LMP` |
| 15 dakikalık SPP | ERCOT API | NP6-905-CD, `/np6-905-cd/spp_node_zone_hub` | `deliveryInterval`, `settlementPoint`, `settlementPointPrice` |
| System lambda | ERCOT API | NP6-322-CD, `/np6-322-cd/sced_system_lambda` | `systemLambda` |
| Teklif tavanları | ERCOT API | NP4-791-CD, Day-Ahead and Real-Time System Wide-Offer Caps | |
| Kıtlık saatleri ve MW | Potomac Economics | Yıllık State of the Market, Tablo A1 ile A3 | Tablo sütunları |

Rapor tipi numaraları gridstatus istemci kodundan gelir, ERCOT belgesinden değil. Yayımlanan API şartnamesinde ASDC yolu yok, yani şartname RTC+B'nin gerisinde. ERCOT API'si testte 403 döndü, dosyaların kendisi açılmadı. Alan adlarının 2026 üretimini yansıttığını doğrula. Fiyat düzeltmeleri NP4-197-M altında `rtm_price_corrections_mcpc_spp` ve `rtm_price_corrections_mcpc_sced` dosyalarındadır.
:::

::: dikkat
**Rejim bayrağı koy.** 2025-12-05'i geçen her geri testte `RTORPA` serisinin devamı yoktur. Monitörün cümlesi: "With implementation of RTC, there is no longer an explicit shortage price adder calculated or produced by the market software". Rapor tipi 13221 aynı numarayla iki farklı kolon düzeni taşır. Yeni LMP'ye hesaplanmış bir ORDC adder'ı eklersen kıtlığı iki kez sayarsın. Bütün adder'ları atarsan RDPA'yı kaçırırsın.

**15 dolar sıkılık demek değildir.** Sakin bir saatte AS 15 dolardan çözülebilir ve LMP'yi marjinal teklifin üstüne taşır. Örnek 2'nin 53,800 MW satırı budur. NSRS ödülünün plan üstünde çıkması da sıkılık işareti değil, AORDC'nin 10,000 MW uzunluğunun sonucudur. Bunun gerçekte ne sıklıkta bağladığı ölçülmedi.

**Birim.** ABD belgeleri rezerv fiyatını çoğu kez \$/MWh yazar. Anlamı MW başına saatliktir. 15 dakikalık aralıkta 0.25 ile çarp.

**Capped ve uncapped.** 2026-08-27'den beri uncapped fiyatlar da yayımlanır. İkincil kaynağa göre iki seri yalnız VOLL üstünde ayrışır. Hangisini kullandığını sabitle.

**Tablo hatası.** Monitörün Tablo A2'si dönem başını yanlışlıkla "December 5, 2026" yazar. Doğrusu 2025'tir.
:::
