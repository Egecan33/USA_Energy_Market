---
id: ercot-kitlik
track: rezerv
title: "ERCOT: ORDC'den ASDC'ye"
minutes: 30
status: dogrulandi
as_of: 2026-12-28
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
  - title: "Potomac Economics, 2021 State of the Market Report for the ERCOT Electricity Markets (2022-05)"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2022/05/2021-State-of-the-Market-Report.pdf"
    section: "PDF s. 53-54, 123-124: ORDC değişiklikleri, 0.25 sigma kaydırmalar, X 3,000 MW"
  - title: "Potomac Economics, 2023 State of the Market Report for the ERCOT Electricity Markets (2024-05)"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2024/05/2023-State-of-the-Market-Report_Final.pdf"
    section: "PDF s. 50-51, 116: tek birleşik eğri, X 3,000 MW, VOLL 5,000 dolar, 10 ve 20 dolarlık taban"
  - title: "Potomac Economics, FY2025-2026 Q4 IMM Quarterly Report (2026-11)"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/11/IMM_Quarterly_Report_FY2025-2026Q4.pdf"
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
    section: "2025-R11 (2025-12-05), RTC+B canlıya geçişi, yeni raporlar ve kimlikleri"
  - title: "ERCOT Public API şartnamesi"
    url: "https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json"
    section: "NP4-188-CD, NP4-212-CD, NP6-322, 323, 324, 331, 332, 788 ve 905-CD yolları"
  - title: "gridstatus istemci kodu, ercot.py"
    url: "https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/ercot.py"
    section: "Rapor tipleri 24889, 24891, 24898, 26382-26384"
  - title: "ERCOT Nodal Protocols, Section 4 (2026-12-01)"
    url: "https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx"
    section: "4.4.11 tablosu, (1)(a)(i) ve (2), s. 4-76 ile 4-78; 4.4.11.1(3), s. 4-79; 4.4.12(4), (6), (7), (9), s. 4-80 ile 4-84"
  - title: "ERCOT Nodal Protocols, Section 6 (2026-12-01)"
    url: "https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx"
    section: "6.5.7.3(14)(d); 6.5.7.3.1(2)(o) ve (p), bölüm s. 6-78 itibarıyla; 6.6.1.1, s. 6-139; 6.6.1.6(1), s. 6-151; 6.7.1, s. 6-317; 6.7.2.2 ile 6.7.2.8, s. 6-323 ile 6-342; 6.7.3, s. 6-343"
  - title: "ERCOT Nodal Protocols, Section 2 (2026-12-01)"
    url: "https://www.ercot.com/files/docs/2024/06/28/02-120126_Nodal.docx"
    section: "s. 2-65, kutulu metin: Non-Spin için iki saat, henüz yürürlükte değil"
  - title: "ERCOT, AORDC regresyon parametreleri (2025-09-22)"
    url: "https://www.ercot.com/files/docs/2025/09/22/Aggregate-Operating-Reserve-Demand-Curve-AORDC-Regression-Fit-Parameters-for-RTC-B-Go-Live.xlsx"
    section: "B3:B5 ve E3:E5 hücreleri, VOLL 5,000 ve 2,000 dolar için ortalama ve standart sapma"
  - title: "ERCOT, ASDC üretme ve görselleştirme aracı (2025-10-08)"
    url: "https://www.ercot.com/files/docs/2025/10/08/Ancillary-Service-Demand-Curve-ASDC-Generator-and-Visualization-Tool.xlsm"
    section: "Ürün başına eğri, 9,453 MW plan örneği"
  - title: "ERCOT, 2026 Biennial Report on ORDC and ASDC (2026-11-04)"
    url: "https://www.ercot.com/files/docs/2026/11/11/ERCOT-2026-Biennial-Report-on-ORDC-and-ASDC-2026.11.04-.pdf"
    section: "PDF s. 11, 13 (not 8), 54, 55"
  - title: "ERCOT, ORDC metodolojisi (2024-10-01)"
    url: "https://www.ercot.com/files/docs/2022/05/26/Methodology%20for%20Implementing%20ORDC%20to%20Calculate%20Real-Time%20Reserve%20Price%20Adder.zip"
    section: "§4.1 ve §4.2, X ve VOLL"
  - title: "ERCOT, NPRR1269 PUCT Report (2025-05-15)"
    url: "https://www.ercot.com/files/docs/2025/05/19/1269NPRR-18-PUCT-Report-051525.docx"
    section: "ASDC tabanı, MW başına saatte 15 dolar"
  - title: "ERCOT, NPRR1309 PUCT Report (2026-07-09)"
    url: "https://www.ercot.com/files/docs/2026/07/11/1309NPRR-35-PUCT-Report-070926.docx"
    section: "DRRS, Non-Spin için iki saat, 20 ile 30 aylık uygulama projesi"
  - title: "ERCOT, NPRR1290 durum sayfası"
    url: "https://www.ercot.com/mktrules/issues/NPRR1290"
    section: "Phase 2 yürürlük tarihi 2026-08-28"
  - title: "ERCOT, NPRR1323 durum sayfası"
    url: "https://www.ercot.com/mktrules/issues/NPRR1323"
    section: "Yürürlük tarihi 2026-08-28"
  - title: "ERCOT ürün sayfası, NP6-323-CD"
    url: "https://www.ercot.com/mp/data-products/data-product-details?id=NP6-323-CD"
    section: "Rapor tipi 13221"
  - title: "ERCOT ürün sayfası, NP4-212-CD"
    url: "https://www.ercot.com/mp/data-products/data-product-details?id=NP4-212-CD"
    section: "Rapor tipi 24893"
  - title: "ERCOT ürün sayfası, NP4-412-CD"
    url: "https://www.ercot.com/mp/data-products/data-product-details?id=NP4-412-CD"
    section: "Rapor tipi 24885, Emergency Pricing Program saatleri"
  - title: "Energy Capital Podcast, The New Rules Behind ERCOT Prices with Andrew Reimers (2026-02-18)"
    url: "https://www.texasenergyandpower.com/p/the-secret-rules-behind-ercot-prices"
    section: "20:36, 40:38, 41:32, 43:25. Monitörün ERCOT müdür yardımcısı konuşuyor; ERCOT'un görüşü bölümde yok"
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
    why: "Net = 100 × 3.94 + (0 − 100) × 1.10 = 394 − 110 = 284. Day-ahead ödülü finansal bir pozisyondur. Arkasında kaynak yoksa ERCOT onu 15 dakikalık dilimlerle tamamen geri tahsil eder: ¼ × 100 × 1.10 = 27.50 dolar, dört kez. +394 geri alımı unutur. Aynı pozisyon, RT MCPC 1,000 dolar olduğunda ağır zarar yazar."
  - q: "Sakin bir saatte NSRS ödülleri AS Plan'ın 1,400 MW üstünde çıkıyor. En doğru okuma hangisi?"
    choices: ["Sistem sıkılaşıyor, operatör fazladan rezerv istiyor", "AORDC, AS Plan'ın ötesine uzanır ve kalan basamakları NSRS eğrisine yazılır, bu bir model sonucudur", "Sanal teklifler NSRS gereksinimini artırmıştır", "Reg-Up eğrisi NSRS'e kaymıştır"]
    answer: 1
    why: "AORDC planda bitmez. VOLL 5,000 dolarken 10,702 MW'a kadar sürer. Planın üstündeki her basamak düşük fiyatla NSRS eğrisine gider: 8,600 MW'lık planın hemen üstünde yaklaşık 3 dolar, sonunda bir sent. SCED bu MW'ları, tutma maliyeti bu fiyatın altındaysa alır. Monitör 2025-12-05 ile Şubat 2026 arasında planın üstünde ortalama 1,400 MW'a yakın ödül ölçtü. Bu hacmi sıkılık işareti saymak hatadır."
---

ERCOT, Texas sisteminin operatörüdür ve kapasite piyasası yoktur. Sabit maliyeti karşılayan sinyal enerji ve rezerv fiyatlarının kendisidir. Monitörün (IMM, bağımsız piyasa izleyicisi) sözüyle kıtlık geliri, bu tasarımda "the primary mechanism that drives revenue and signals investment decisions" konumundadır. O yüzden rezerv azaldığında fiyatın nasıl yükseldiği, ERCOT'ta yalnız işletme ayrıntısı değil, yatırım kararının formülüdür. ERCOT bu fiyatı 2014'ten 2025-12-05'e kadar ORDC adder ile, o tarihten beri ASDC eğrileriyle üretir. Bu ders iki hesabı, takası ve eski seriyi yenisine bağlarken yapılan hatayı öğretir.

## Nasıl çalışır

**Ortak fikir.** Rezerv inceldikçe yük atma olasılığı artar. Bir MW rezervin değeri, o MW'ın önlediği beklenen yük atma kaybıdır. Yani olasılık çarpı VOLL (Value of Lost Load, karşılanmayan yükün değeri).

**Eski tasarım: ORDC adder (emekli).** ORDC, Operating Reserve Demand Curve, rezerv talep eğrisidir. SCED (Security-Constrained Economic Dispatch, gerçek zaman dağıtım modeli) enerjiyi çözerken yan hizmet (AS, ancillary service) miktarları sabitti. Dağıtım bittikten sonra ERCOT kalan rezerve bakar, iki fiyat hesaplardı: online rezerv adder'ı $P_S$ ve offline rezerv adder'ı $P_{NS}$. $P_S$ enerji fiyatına eklenirdi. Değer dağıtımın dışında hesaplandığı için dağıtımı değiştiremezdi.

Saat iki yarım saate bölünür. İlk yarım saatte yalnız online rezerv yetişir. İkinci yarım saatte offline üniteler de yetişir. Bu yüzden online rezerv iki terimi de kazanır, offline rezerv yalnız ikinciyi.

2019'dan itibaren altı saat dilimi kaldırıldı ve her mevsim için tek dağılım kullanıldı ([ERCOT 2026 iki yıllık raporu](https://www.ercot.com/files/docs/2026/11/11/ERCOT-2026-Biennial-Report-on-ORDC-and-ASDC-2026.11.04-.pdf), PDF s. 55). Monitör sonucu tek bir birleşik eğri diye anar.

Üretim adder'ı daha yüksek enerji fiyatı olarak alırdı. Dağıtılmayan rezerv ise AS imbalance takası ile alırdı. QSE (Qualified Scheduling Entity, ERCOT ile işlem yapan temsilci) rezervde uzun ise adder'ı alır, kısa ise öderdi.

Sabitlenmiş rezervin ne kadar pahalıya gelebildiğini 2023 yazında ECRS gösterdi. Ürün binlerce MW'ı dağıtımın dışında tuttu. Kapasite rezervde beklerken SCED kıtlık gördü ([Energy Capital Podcast, 2026-02-18, 20:36](https://www.texasenergyandpower.com/p/the-secret-rules-behind-ercot-prices)). Monitör, operatörlerin ECRS'yi çoğu kez ancak kıtlık fiyatı başladıktan sonra serbest bıraktığını ekler. Fazla maliyeti 2023 için yaklaşık \$12 milyar, 2024 için \$720 milyon, 2025 için \$90 milyon olarak tahmin eder ([2025 raporu, PDF s. 156](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf#page=156)).

**Yeni tasarım: RTC+B ve ASDC.** RTC+B, Real-Time Co-optimization plus Batteries, 2025-12-05'te canlıya geçti. SCED artık enerji ve rezervi aynı problemde çözer. Bataryanın şarj durumu da modele girer. ORDC yerine her ürün için bir ASDC (Ancillary Service Demand Curve) gelir. Eğri, o ürünün eksiğine biçilen ceza fiyatını tanımlar. Monitörün sözüyle "the real-time market can go short on AS in favor of energy when system conditions are tight". Optimizasyon, 1 MW'ı enerjide mi rezervde mi tutacağına aynı fiyat listesiyle karar verir. Kıtlık değeri LMP'nin içine doğal yoldan girer ve ayrı bir adder çıkmaz.

Yukarı yönlü dört ürün vardır: Reg-Up (yukarı regülasyon), RRS (Responsive Reserve Service), ECRS (ERCOT Contingency Reserve Service), NSRS (Non-Spinning Reserve Service). Eğrilerini dört kural biçimlendirir:

1. **Toplam kural.** Komisyon politikası gereği dört eğri birlikte sabit bir AORDC'yi (Aggregate ORDC) verir. AORDC, ORDC'nin Haziran 2014 ile Ağustos 2025 arasındaki sonuçlarından regresyonla çıkarılmış bir eğridir. Kural yalnız 3,000 MW'lık minimum contingency level'ın üstünde geçerlidir. İlk 3,000 MW'ın içinde ürün eğrileri VOLL'den veya daha yukarıdan başlar ([Nodal Protocols](https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx), 4.4.12(4) ve (7), s. 4-80 ile 4-82).
2. **Kalan hacim.** Dört ürünün AS Plan'ından sonra kalan her AORDC basamağı, fiyat 0.01 dolara inene kadar NSRS eğrisine gider. VOLL 5,000 dolarken son basamak 10,702 MW'tadır. Kalan hacmin fiyatı düşüktür ve taban ona uygulanmaz. [ERCOT'un kendi aracında](https://www.ercot.com/files/docs/2025/10/08/Ancillary-Service-Demand-Curve-ASDC-Generator-and-Visualization-Tool.xlsm) 9,453 MW'lık plan 1,250 MW bırakır, fiyatı yaklaşık 0.37 dolardan 0.01 dolara iner.
3. **Taban.** NPRR 1269, her ASDC için MW başına saatte 15 dolarlık taban koydu. Hem day-ahead hem gerçek zamanda geçerlidir. Yalnız eğrinin AS Plan'ı karşılayan bölümünü kapsar (4.4.12(9), s. 4-84). Reg-Up ve RRS zaten 250 ve 100 dolarda biter, bu yüzden taban ECRS ve NSRS için önemlidir.
4. **Tavan.** System Lambda ve rezerv fiyatları yürürlükteki VOLL ile sınırlanır ([Nodal Protocols](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx), 6.5.7.3(14)(d)). VOLL'ü aşan bir bara LMP'si, VOLL ile LMP eksi (System Lambda − VOLL) değerlerinden büyüğüne iner. Yani bir barayı VOLL'ün üstünde yalnız kısıt (congestion) tutabilir.

**Eğrilerin arkasındaki VOLL düşebilir.** İki kural onu 5,000 dolardan 2,000 dolara indirir. Emergency Pricing Program, gerçek zamandaki System Lambda artı enerji deployment adder'ı kayan 24 saatin içinde toplam 12 saat 5,000 doların altına inmediğinde devreye girer. İndirim, ERCOT'un yetişebildiği ilk işletme saatinde başlar. Değişiklikten 24 saat sonra veya ERCOT'un EEA'dan (Energy Emergency Alert) çıkışından 24 saat sonra biter, hangisi geçse (4.4.11(1)(a)(i), s. 4-76 ile 4-77). İkinci kural Peaker Net Margin eşiğidir: düşük tavan, eşiğin aşılmasından sonraki ikinci günden yıl sonuna kadar uygulanır (4.4.11.1(3), s. 4-79).

**Takas.** Day-ahead AS ödülleri artık finansal pozisyondur: "function as financial positions, like energy awards". Gerçek zaman ile aradaki fark, ürün ürün ve 15 dakikada bir, gerçek zaman fiyatından kapanır. Kalanı yük, sistem yükündeki payına göre taşır. Sanal (virtual) AS teklifleri 2025-12-06'dan beri DAM (Day-Ahead Market) içindedir.

**RDPA kaldı.** Reliability Deployment Price Adder, operatörün piyasa dışı işlemlerinin fiyatı bastırmasını düzeltir. RUC (Reliability Unit Commitment) bunun örneğidir. Bu adder RTC ile bitmedi, enerji ve her AS ürünü için ayrı üretilir hale geldi. Piyasa iki kez çalışır: biri gerçek koşullarla, biri güvenilirlik işlemleri yokmuş gibi. AS RDPA, bu iki çalışmanın MCPC farkıdır ve pozitifse sayılır. MCPC, Market Clearing Price for Capacity, kapasite takas fiyatıdır. EEA Level 3'te firm yük atılırken adder bunun yerine VOLL eksi SCED fiyatıdır ([Nodal Protocols](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx), 6.5.7.3.1(2)(o) ve (p)).

### Durum ve tartışma (2026-12-28)

| Tarih | Olay | Durum |
|---|---|---|
| 2014 | ORDC adder başladı | Tarihsel |
| 2019-03-01, 2020-03-01 | LOLP eğrisi iki kez 0.25 standart sapma kaydırıldı. 2019'dan itibaren mevsim başına tek dağılım | Tarihsel |
| 2022-01-01 | $X$ 3,000 MW'a çıktı, VOLL ve yüksek teklif tavanı 9,000 dolardan 5,000 dolara indi | 2025-12-04'e kadar yürürlükte |
| 2023-11 | Adder tabanları: online rezerv 6,500 ile 7,000 MW arasında 10 dolar, 6,500 MW altında 20 dolar | 2025-12-04'e kadar yürürlükte |
| 2025 | ORDC 57 saat aktif, yıllık ortalamaya 0.02 dolar/MWh ekledi | Son tam yıl |
| 2025-12-05 | RTC+B canlı, ORDC bitti, ASDC ve bugünkü Emergency Pricing Program başladı | Yürürlükte |
| 2025-12-06 | DAM içinde sanal AS | Yürürlükte |
| 2026-01-21 ile 27 | Winter Storm Fern, Aralık 2025 ile Şubat 2026 arasındaki NSRS kıtlık hacminin yaklaşık %45'i | Ölçüm |
| 2026-07-09 | PUCT, DRRS'yi (Dispatchable Reliability Reserve Service) kuran [NPRR 1309'u](https://www.ercot.com/files/docs/2026/07/11/1309NPRR-35-PUCT-Report-070926.docx) onayladı | Onaylandı, "upon system implementation" uygulanacak |
| 2026-08-20 | PUCT, ASDC'lerin AORDC'ye bağlı kalmasının gerekmediğine karar verdi ([2026 iki yıllık raporu](https://www.ercot.com/files/docs/2026/11/11/ERCOT-2026-Biennial-Report-on-ORDC-and-ASDC-2026.11.04-.pdf), PDF s. 11). ERCOT 2027'de değişiklik önermeyi bekliyor | Karar alındı, eğriler şimdilik aynı |
| 2026-08-28 | [NPRR1290](https://www.ercot.com/mktrules/issues/NPRR1290) Phase 2 ve [NPRR1323](https://www.ercot.com/mktrules/issues/NPRR1323) ile capped yanında uncapped fiyat yayımı | Yürürlükte |

Monitörün eleştirisi nettir. ASDC'lerin arkasındaki VOLL, 1-in-10 güvenilirlik standardının ima ettiği değerin çok altındadır. Monitör derin kıtlığın 5,000 dolarda kaldığını söyler ve sığ segmentler için 35,000 ile 40,000 dolar önerir. AORDC'ye bağlı eğrilerin önemli kıtlık geliri üretmesini "virtually impossible" bulur. Bu bir öneridir, kural değildir. Aynı rapor düşük net gelirli yılları olağan sayar ve yeterliliği tehdit etmediğini söyler. ERCOT'un monitöre verdiği yanıt bu derste yer almıyor.

İlk ölçüm, 2025-12-05 ile Şubat 2026 arası, monitörün Tablo A1 ile A3'ten:

| Ürün | Batarya süre kuralı | Ort. day-ahead | Ort. gerçek zaman | Kıtlık saati | Ort. MW eksik | Kıtlıkta ort. MCPC |
|---|---|---:|---:|---:|---:|---:|
| Reg-Up | 30 dk | 3.57 | 1.20 | yok | yok | yok |
| Reg-Down | listelenmemiş | 1.79 | 1.13 | yok | yok | yok |
| RRS | 30 dk | 3.30 | 0.41 | 1.6 | 35.2 | 131.6 |
| ECRS | 1 saat | 3.67 | 0.71 | 4.0 | 214.6 | 78.0 |
| NSRS | 4 saat | 3.94 | 1.10 | 25.9 | 702.2 | 22.5 |
| Enerji | 5 dk | 50.21 | 37.03 | | | |

Fiyatlar \$/MW-saat, enerji \$/MWh. Monitör, RUC taahhütlerinin bir yıl öncesine göre %80 düştüğünü ve toplam AS ödüllerinin %10'undan fazlasının tek bir SCED aralığında kaynak değiştirebildiğini yazar. Genel kanısı: sistem büyük bozukluk olmadan beklendiği gibi çalışıyor, ASDC biçimi ve süre kısıtlarında sorun var, en çok NSRS'te. Bu veri yalnız üç aylıktır. Monitörün Kasım 2026'ya kadarki sonraki çeyreklik ve aylık raporları AS fiyatlarını grafikle verir, kıtlık tablosu vermez.

**Dört saat kuralı bataryaya ne yapar.** Batarya, bir rezervi ancak o ürünün istediği süre boyunca sürdürebileceği kadar satabilir: $r_{\max}=\min(P,\ E/H)$. Burada $P$ MW cinsinden güç, $E$ MWh cinsinden depolanmış enerji, $H$ saat cinsinden süre kuralıdır. Monitörde ERCOT üzerine çalışan Andrew Reimers 100 MW, 100 MWh'lik bir batarya örneği verir. Bu batarya bir saat boyunca 100 MW enerji ya da $100/4=25$ MW NSRS satabilir. O saat için NSRS'nin tercih edilmesi, enerji fiyatının $100/25=4$ katından fazla ödemesine bağlıdır. Batarya bu yüzden enerji satar ve kıtlık uzarsa boş kalır ([Energy Capital Podcast, 2026-02-18, 43:25](https://www.texasenergyandpower.com/p/the-secret-rules-behind-ercot-prices)). Monitörün raporu aynı gerekçeyi kurar ve bir saatlik kural önerir ([PDF s. 149](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf#page=149)).

Bu okumanın üç sınırı var:

- Dört katsayısı tek bir saati karşılaştırır. NSRS ödülü devreye alınmayan batarya şarjını korur ve sonraki saatte yeniden satabilir. Bu bizim notumuzdur, monitörün değil.
- Monitör, NSRS'nin ortalamada ECRS'nin dört, RRS'nin sekiz katı fiyattan kapandığını ve bunun süre kurallarıyla uyumlu olduğunu yazar ([PDF s. 167](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf#page=167)). Yukarıdaki tablonun ortalamalarını bölmek ise yalnız 1.5 ve 2.7 verir. Oranların ortalaması, ortalamaların oranı değildir. İkisini karıştırma.
- ERCOT şimdilik dört saat kuralını koruyor. NPRR 1309 bunu iki saate indirir ([Nodal Protocols](https://www.ercot.com/files/docs/2024/06/28/02-120126_Nodal.docx), s. 2-65, kutulu metin). Başlangıç tarihi belirlenmedi: değişiklik "upon system implementation" uygulanacak ve PUCT raporu 20 ile 30 aylık bir proje öngörüyor. İki saatte aynı batarya 50 MW satabilir ve katsayı ikiye düşer.

Monitörün daha geniş çözümü çok aralıklı (multi-interval) gerçek zaman piyasasıdır. Bu piyasa en az otuz dakika ileriye bakar ve şarjı daha değerli bir aralık için tutabilir ([PDF s. 151](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf#page=151)). Bu bir öneridir. Reimers, önerinin ERCOT'un paydaş sürecinden geçmesinin çok uzun süreceğini söyler.

## Hesap

::: dikkat
**Kanıt (2026-12-28).** ERCOT'un kendi metinleri bu tarihte okundu: Nodal Protocols Section 2, 4 ve 6 (1 Aralık 2026), AORDC parametre dosyası (2025-09-22), ASDC aracı (2025-10-08) ve 2026 iki yıllık raporu (2026-11-04). Aşağıdaki eğri, tavan, taban ve takas formülleri bunlardan gelir. ORDC adder formülü ise 2013 ERCOT personel makalesinden gelir. Bu makale geriye dönük bir çalışmadır, son protokol değildir; iki yıllık rapor ilk yarım saatin $\mu'$ ve $\sigma'$ terimlerini doğrular (PDF s. 54). ERCOT son mevsimlik $\mu$ ve $\sigma$ değerlerini çizer (PDF s. 55, Şekil 32) ama sayı basmaz, bu yüzden burada verilmiyor. 2. bölümdeki optimizasyon standart biçimdir, ERCOT'un kendi notasyonu değildir.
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
| $\mu,\sigma$ | Saatlik rezerv hatasının ortalaması ve standart sapması: saat öncesi tahmini rezerv eksi saat içinde bulunan rezerv. Çalışmada 4 mevsim × 6 dört saatlik blok, 24 çift, 2019'dan itibaren mevsim başına tek dağılım | MW | Aynı, s. 17, Tablo 11 |
| $\Phi$ | Standart normal birikimli dağılım | yok | Aynı |
| $\lambda$ | Enerjinin marjinal maliyeti, SCED system lambda | \$/MWh | Aynı |
| VOLL | Karşılanmayan yükün değeri. Çalışmada sistem teklif tavanına eşit | \$/MWh | Aynı |
| $v$ | Net yük kesintisi değeri | \$/MWh | Aynı, s. 8 |
| $\delta$ | Saatin online rezervin tek başına kaldığı payı | saat | Aynı, ek s. 27, denklem (8) |
| $P_S,P_{NS}$ | Online ve offline rezerv adder'ı | \$/MWh | Aynı |
| $R^{RT}-R^{\text{yük.}}$ | QSE'nin gerçek zamandaki rezervi eksi yükümlülüğü. Uzunsa alır, kısaysa öder | MW | Aynı, s. 9. Formül biçimi bizim okumamız |
| $\Delta t$ | Takas aralığı, 15 dakikada 0.25 | saat | Örnek okuması |

$\lambda$ neden VOLL'den çıkar? Makalenin sözüyle, nihai enerji maliyeti tavanı aşmasın diye. İki rezerv de $X$'in altındaysa $P_S=v$ olur ve $\lambda+P_S=\mathrm{VOLL}$ çıkar.

| Parametre | Değer | Tarih | Kanıt |
|---|---|---|---|
| $X$, geriye dönük testte | 1,375 ve 1,750 MW | 2013 | 2013 makalesi |
| $X$ | 2,000 MW | 2017 itibarıyla | Hogan ve Pope, 2017 |
| $X$ | 3,000 MW | 2022-01-01 ile 2025-12-04 | ERCOT metodolojisi §4.1; monitör, 2021 ve 2023 raporları |
| VOLL | 9,000 dolar/MWh | Başlangıçtan 2021-12-31'e | Monitör, 2021 raporu |
| VOLL | 5,000 dolar/MWh | 2022-01-01 ile 2025-12-04 | ERCOT metodolojisi §4.2; monitör, 2021 ve 2023 raporları |
| LOLP kaydırması | 0.25 $\sigma$, sonra bir 0.25 $\sigma$ daha | 2019-03-01 ve 2020-03-01 | 2026 iki yıllık raporu, PDF s. 54; monitör, 2021 raporu |
| HCAP, yüksek teklif tavanı | Day-ahead teklifleri için 5,000 dolar/MWh ve 5,000 dolar/MW-saat | 2026-12-01 metni | Nodal Protocols 4.4.11(2), s. 4-78; 16 TAC §25.509 |
| Gerçek zaman tekliflerinin tavanı | 2,000 dolar/MWh | 2026-12-01 metni | Nodal Protocols 4.4.11(2), s. 4-78 |
| LCAP, düşük teklif tavanı | 2,000 dolar/MWh | Peaker Net Margin üç kat CONE'u geçtikten sonraki ikinci günden yıl sonuna kadar. Burada kullanılan CONE hâlâ 105 dolar/kW-yıl, yani eşik 315 dolar | Nodal Protocols 4.4.11.1(3), s. 4-79; monitör, 2025 raporu, s. 103 |
| $\mu,\sigma$, yaz, saat 15 ile 18 | −270.54 ve 1,284.96 MW | 2013 çalışması | Tablo 11 |

Peaker Net Margin hesabı `muzayedesiz-yeterlilik` dersindedir. §25.509'un LII kopyası hâlâ ORDC'den söz eder. Monitör ise eğrinin kalktığını yazar. Kural metni tasarımın gerisinde kalmış olabilir.

### 2. ASDC ve ortak optimizasyon (2025-12-05'ten beri)

::: formul
$$\min\ \sum_i c_i g_i+\sum_{i,p} o_{ip} r_{ip}-\sum_p\int_0^{Q_p} D_p(q)\,dq$$

$$\text{kısıtlar:}\quad \sum_i g_i=L\ [\lambda],\qquad \sum_i r_{ip}=Q_p\ [\mathrm{MCPC}_p],\qquad g_i+\sum_p r_{ip}\le \bar P_i$$

$$\lambda=c_i+\mathrm{MCPC}_p-o_{ip}\qquad\text{(sınırlarına dayanmamış, iki ürünü de üreten ünite)}$$

$$\mathrm{AORDC}(R)=\begin{cases}\mathrm{VOLL}, & R<3{,}000\\ \left[1-\Phi\!\left(\dfrac{R-3{,}000-\mu^*}{\sigma^*}\right)\right]\mathrm{VOLL}, & R\ge 3{,}000\end{cases}$$

$$\sum_{p\in\{\text{Reg-Up, RRS, ECRS, NSRS}\}} q_p(\pi)=\mathrm{AORDC}^{-1}(\pi)\qquad\text{taban uygulanmadan önce, } R\ge 3{,}000\text{ için}$$

$$\text{NSRS'e kalan}=\max\Big(R_{0.01}-\sum_p \text{AS Plan}_p,\ 0\Big)$$

$$\lambda^{\text{capped}}=\min(\lambda,\mathrm{VOLL}),\qquad \mathrm{LMP}_b^{\text{capped}}=\max\big(\mathrm{VOLL},\ \mathrm{LMP}_b-(\lambda-\mathrm{VOLL})\big)\ \text{ eğer }\mathrm{LMP}_b>\mathrm{VOLL}$$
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
| AORDC | Aggregate ORDC, toplam yukarı rezerv $R$ üzerinde sabit eğri | \$/MW-saat, MW | Nodal Protocols 4.4.12(6), s. 4-80 ile 4-81 |
| $\mu^*,\sigma^*$ | ERCOT'un regresyonla bulduğu parametreler: VOLL 5,000 dolarken 675 ve 1,524; 2,000 dolarken 532 ve 1,634 | MW | [AORDC dosyası](https://www.ercot.com/files/docs/2025/09/22/Aggregate-Operating-Reserve-Demand-Curve-AORDC-Regression-Fit-Parameters-for-RTC-B-Go-Live.xlsx), B3:B5 ve E3:E5 hücreleri |
| $q_p(\pi)$ | $p$ ürününün eğrisinde fiyatı $\pi$ veya üstü olan MW. Gösterim bizim | MW | Nodal Protocols 4.4.12(4), (7) |
| $R_{0.01}$ | Fiyatı 0.01 dolar veya üstü olan son MW: VOLL 5,000 dolarken 10,702, 2,000 dolarken 10,749 | MW | Formülden yeniden hesaplandı |
| $\mathrm{LMP}_b$ | $b$ barasındaki LMP | \$/MWh | Nodal Protocols 6.5.7.3(14)(d) |
| AS Plan | ERCOT'un ürün başına rezerv planı | MW | Monitör, s. A-7 |
| 15 | Her eğrinin AS Plan'ı karşılayan bölümünün taban fiyatı | \$/MW-saat | Nodal Protocols 4.4.12(9), s. 4-84 |

**Sayılarla eğri.** Her değeri formülden yeniden hesapladık. Fiyatlar \$/MW-saat, rezerv MW:

| VOLL | 3,000 | 4,000 | 5,000 | 6,000 | 7,000 | 8,000 | 9,000 | 10,000 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| \$5,000 | 3,355.43 | 2,077.82 | 961.54 | 317.78 | 72.82 | 11.35 | 1.19 | 0.08 |
| \$2,000 | 1,255.26 | 774.56 | 368.97 | 130.94 | 33.80 | 6.25 | 0.82 | 0.08 |

3,000 MW'ta fiyat sıçrar: hemen altında değer VOLL'ün tamamıdır. Monitör AORDC'yi 10,000 MW'a kadar tanımlı diye anlatır. Protokolde 10,000 MW eğrinin sonu değildir, regresyonda kullanılan geçmiş aralıkları seçen bir filtredir.

**Eğri nasıl bölünür**, VOLL 5,000 dolarken (4.4.12(7)(a), s. 4-82):

| Ürün | En yüksek fiyat, \$/MW-saat | Planın ilk 3,000 MW içine giren payı |
|---|---:|---|
| Reg-Up | 9,052 | %90 |
| RRS | 7,051 | en çok %90 |
| ECRS | 5,050 | en çok %30, en az 40 MW |
| NSRS | 5,000 | en az 10 MW |

Üç üründe en yüksek fiyat VOLL'ün üstündedir, ama takas fiyatları VOLL ile sınırlanır. Reg-Down AORDC'nin dışındadır, eğrisi VOLL düzeyinde düzdür. Fiyat kimliğinin türetimi `ortak-optimizasyon` dersindedir.

### 3. RTC sonrası takas ve RDPA

::: formul
$$\mathrm{RTRUIMBAMT}_q=-\Big[\sum_r\Big(\mathrm{RTRUREV}_{q,r}-\tfrac14\,\mathrm{PCRUR}_{r,q}\,P\Big)-\tfrac14\,\mathrm{DASARUQ}_q\,P+\tfrac14\,(\mathrm{RUTP}_q-\mathrm{RUTS}_q)\,P\Big]$$

$$\mathrm{RTRUREV}_{q,r}=\tfrac14\,\mathrm{RTRUAWD}_{q,r}\,\mathrm{RTMCPCRUR}_{q,r},\qquad P=\sum_y \mathrm{RNWF}_y\,(\mathrm{RTMCPCRUS}_y+\mathrm{RTRDPARUS}_y)$$

$$\mathrm{RTRUOAMT}_q=\tfrac14\,\mathrm{DARUOAWD}_q\,P,\qquad \mathrm{RTRUTOAMT}_q=\tfrac14\,\mathrm{RTRUTO}_q\,P$$

$$\mathrm{LARTRUAMT}_q=-\mathrm{LRS}_q\sum_k\big(\mathrm{RTRUIMBAMT}_k+\mathrm{RTRUOAMT}_k+\mathrm{RTRUTOAMT}_k\big)$$

$$\mathrm{RDPA}=\max\big(\mathrm{Fiyat}^{\text{pricing run}}-\mathrm{Fiyat}^{\text{dispatch}},\ 0\big)$$

$$\mathrm{RTSPP}=\max\Big(-251,\ \sum_y \mathrm{RNWF}_y\,(\mathrm{RTLMP}_y+\mathrm{RTRDPA}_y)\Big)$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| RTRUIMBAMT | $q$ QSE'sinin gerçek zaman Reg-Up imbalance tutarı. Pozitifse QSE öder | 15 dakika başına \$ | 6.7.2.2, s. 6-323 |
| $P$ | RTMCPCRU, 15 dakikalık Reg-Up fiyatı | \$/MW-saat | 6.6.1.6(1), s. 6-151 |
| RTMCPCRUS, RTRDPARUS | $y$ SCED aralığının MCPC'si ve deployment adder'ı | \$/MW-saat | 6.7.2.2 |
| RNWF | Aralığın 15 dakika içindeki payı, saniye üzerinden | yok | 6.7.2.2 |
| RTRUAWD | $r$ kaynağının zaman ağırlıklı gerçek zaman ödülü | MW | 6.7.2.2 |
| RTMCPCRUR | Aynı fiyat, $r$ kaynağı için ödül × saniye ile ağırlıklı | \$/MW-saat | 6.7.2.2 |
| PCRUR | $r$ kaynağının day-ahead ödülü | MW | 6.7.2.2 |
| DASARUQ | QSE'nin kendi karşıladığı (self-arranged) miktar | MW | 6.7.2.2 |
| RUTP, RUTS | İkili işlemle alınan ve satılan Reg-Up (AS trade) | MW | 6.7.2.2 |
| DARUOAWD | Arkasında kaynak olmayan day-ahead ödülü, yani sanal satış | MW | 6.7.2.2 |
| RTRUTO | İkili işlem fazlası (trade overage) | MW | 6.7.2.2 |
| LARTRUAMT, LRS | Yüke yazılan tutar ve QSE'nin yük payı | \$, yok | 6.7.3, s. 6-343 |
| RTLMP, RTRDPA | Aralığın LMP'si ve enerji deployment adder'ı | \$/MWh | 6.6.1.1, s. 6-139 |

Bölüm numaraları [Nodal Protocols Section 6](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx)'dan, 2026-12-01 metninden gelir. Reg-Down (6.7.2.3), RRS (6.7.2.4), Non-Spin (6.7.2.5) ve ECRS (6.7.2.6) aynı biçimi kendi fiyatıyla kullanır. ¼, saatlik fiyatı 15 dakikalık tutara çevirir.

Self-arranged miktar ve ikili işlem yoksa, düz bir kaynak ödülü için ilk formül tek satıra iner: QSE $\tfrac14\,(Q^{RT}-Q^{DA})\,P$ alır, gerçek zaman ödülü daha küçükse öder. Day-ahead bacağı, yani ödül çarpı day-ahead MCPC, ayrı ödenir. Bu bacak için protokolün ödeme bölümüne değil monitöre dayanıyoruz (s. A-4 ve Tablo A2).

**Kim öder.** 6.7.1 (s. 6-317), day-ahead AS maliyetini her QSE'nin gerçek zamandaki saatlik yük payıyla yeniden dağıtır. Gerçek zaman tutarlarının neti de aynı payla, ürün başına bir satır olarak yüke gider (6.7.3). 6.7.2.7 ve 6.7.2.8 (s. 6-339 ile 6-342), düşürülen (derated) AS kapasitesi için bir ödeme ekler. Onu da yük taşır.

Protokol RDPA için "positive difference" der, max ile yazım bizimdir. RTSPP, Real-Time Settlement Point Price'tır ve tabanı −251 dolar/MWh'dir.

### 4. Kıtlık gelirinden yatırım sinyaline

::: formul
$$H=\frac{\mathrm{CONE}\times 1{,}000}{P^{\text{tavan}}-c}$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $H$ | Sabit maliyeti tek başına karşılayan, tavandaki saat sayısı | saat/yıl | Bizim hesabımız |
| CONE | Cost of New Entry. Planlama değeri 140 dolar/kW-yıl (Temmuz 2024). Eski değer olan 105, Peaker Net Margin eşiğini hâlâ belirler. ERCOT'un 2026 incelemesi 200'ün üstünü getirebilir | \$/kW-yıl | Monitör, 2025 raporu |
| $P^{\text{tavan}}$ | Fiyat tavanı: System Lambda'yı sınırlayan VOLL, 5,000 dolar | \$/MWh | Nodal Protocols 6.5.7.3(14)(d) |
| $c$ | Santralin marjinal maliyeti | \$/MWh | Temsili |

### Piyasalar nasıl ayrılır

| Piyasa | Kıtlık biçimi (2026-12-28) | Rezerv optimizasyonda mı |
|---|---|---|
| ERCOT, 2025-12-05 öncesi | LOLP çarpı (VOLL − $\lambda$), dağıtım dışında | Hayır |
| ERCOT, bugün | Ürün başına eğimli ASDC, 3,000 MW'ın üstünde birlikte AORDC'ye eşit | Evet |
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
**Girdi.** 2013 parametreleri, yaz, saat 15 ile 18: $\mu=-270.54$, $\sigma=1{,}284.96$. VOLL 5,000 dolar, $X$ 2,000 MW, $\lambda$ 60 dolar, $R_S$ 4,000 MW, $R_{SNS}$ 4,800 MW. Bu karışım gerçek bir günü temsil etmez: 2,000 MW'lık $X$ 2021'e kadar 9,000 dolarlık VOLL ile, 5,000 dolarlık VOLL ise 3,000 MW ile birlikte uygulandı. Tablonun son satırı bu ikinci çifti kullanır. $\sigma$ kaydırmaları ve adder tabanları hesaba katılmadı.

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
- **Son satır 2022 değişikliğini gösterir.** $X$'i 2,000 MW'tan 3,000 MW'a çıkarmak, aynı rezerv ve aynı VOLL ile adder'ı 8.94 katına çıkarır. Monitör, 2022 değişikliklerinin o yıl kıtlık gelirini 1.7 milyar dolar artırdığını tahmin eder.

VOLL 9,000 dolar alınırsa ikinci satırda $v=8{,}940$, $P_S=79.61$, enerji fiyatı 139.61 dolar olur. Adder $v$ ile doğru orantılıdır.
:::

### Örnek 2: aynı sistem, adder'dan ortak optimizasyona

::: ornek
**Girdi.** Enerji blokları: A 50,000 MW, 25 dolar. B 8,000 MW, 60 dolar. C 1,500 MW, 300 dolar. D 500 MW, 1,000 dolar. Toplam 60,000 MW. Rezerv teklifleri sıfır. Tek bir toplu rezerv ürünü var.

Eğri, VOLL 5,000 dolarken ERCOT'un AORDC'sidir, 1 MW'lık basamaklarla. AS Plan 8,600 MW alındı, bu rakam temsilidir. Planın içinde 15 dolar taban uygulanır. Taban 7,863 ile 8,600 MW arasında önem taşır, çünkü orada formül 15 doların altını verir. Planın üstünde eğri tabansız olarak 10,702 MW'a kadar sürer. Dört ürünü tek ürün saymak bizim sadeleştirmemizdir.

**HiGHS çözümü.** LMP sonlu farktır: yükü 1 MW artır, yeniden çöz, amaç farkını al. Yedi satırın hepsinde bu değer, marjinal teklif artı takas edilen miktardaki eğri değerine eşittir. Son sütun ERCOT'un tavanını uygular.

| Yük | Enerji dağıtımı | Boş kapasite | Takas rezerv | MCPC | Tavan öncesi LMP | Tavan sonrası System Lambda |
|---:|---|---:|---:|---:|---:|---:|
| 48,000 | A 48,000 | 12,000 | 10,702 | 0 | 25 | 25 |
| 50,500 | A 50,000, B 500 | 9,500 | 9,500 | 0.33 | 60.33 | 60.33 |
| 51,800 | A 50,000, B 1,800 | 8,200 | 8,200 | 15 | 75 | 75 |
| 53,800 | A 50,000, B 3,800 | 6,200 | 6,200 | 243.89 | 303.89 | 303.89 |
| 55,500 | A 50,000, B 5,500 | 4,500 | 4,500 | 1,470.69 | 1,530.69 | 1,530.69 |
| 57,500 | A 50,000, B 7,500 | 2,500 | 2,500 | 5,000 | 5,060 | 5,000 |
| 59,400 | A 50,000, B 8,000, C 1,400 | 600 | 600 | 5,000 | 5,300 | 5,000 |

**55,500 MW satırı, adım adım.**

1. Boş kapasite: $60{,}000-55{,}500=4{,}500$ MW.
2. Eğride: $z=(4{,}500-3{,}000-675)/1{,}524=0.5413$, $1-\Phi(z)=0.29414$, yani $\mathrm{MCPC}=0.29414\times 5{,}000=1{,}470.69$.
3. Yük 1 MW artsın. B 1 MW daha üretir, maliyet 60 dolar artar.
4. Rezerv 1 MW azalır, 1,470.69 dolarlık değer kaybolur.
5. $\lambda=60+1{,}470.69-0=$ **1,530.69 dolar**. Sonlu fark aynı sonucu verir.

**Aynı yük, eski tasarım.** 53,800 MW yükte 6,000 MW AS'nin B bloğuna sabitlendiğini varsay. Dağıtım B'nin geri kalan 2,000 MW'ını kullanır, sonra yığına tırmanır.

| Tasarım | Enerji dağıtımı | Saatlik enerji maliyeti | Marjinal teklif | Eklenen rezerv değeri | Enerji fiyatı |
|---|---|---:|---:|---:|---:|
| RTC öncesi | A 50,000, B 2,000, C 1,500, D 300 | 2,120,000 | 1,000 | 0.50 | 1,000.50 |
| RTC sonrası | A 50,000, B 3,800 | 1,478,000 | 60 | 243.89 | 303.89 |

Dağıtım maliyeti farkı saatte **642,000 dolar**. İlk satırdaki adder, Örnek 1'in formülüyle, 2013 parametreleriyle ve $X=2{,}000$ ile, 6,200 MW'ın tamamı online ve $\lambda=1{,}000$ varsayılarak bulundu. İkinci satır 3,000 MW'tan başlayan AORDC'yi kullanır. Bu yüzden iki rezerv değerini değil, dağıtım maliyetini karşılaştır. Satır bilerek uçtur, çünkü bütün AS ucuz bloğa oturtuldu. Monitörün dediği budur: eski kısıt "often resulted in significantly more expensive energy dispatch solutions".

**Son iki satıra dikkat.** Model 5,060 ve 5,300 dolar verir, ama ERCOT System Lambda'yı VOLL ile sınırlar ve fiyat 5,000 dolar olur. Kısıt yine de tek bir barayı daha yukarıda bırakabilir. $\lambda$ 5,300 ve bir baranın tavan öncesi LMP'si 5,450 ise o bara $\max(5{,}000,\ 5{,}450-300)=$ **5,150 dolardan** fiyatlanır.

**Aynı sistem, VOLL 2,000 dolar.** Emergency Pricing Program veya düşük tavan yürürlükteyse 53,800 MW satırı alçak eğriyi kullanır: $\mathrm{MCPC}=102.51$ olur ve LMP 303.89 yerine **162.51 dolar** çıkar.

**NSRS'e kalan.** Plan 8,600 MW iken eğrinin $10{,}702-8{,}600=$ **2,102 MW**'ı NSRS'e gider, fiyatı 3.07 dolardan 0.01 dolara iner. Bu bir taleptir, ödül değildir: bir MW ancak tutma maliyeti eğrinin ödediğinden azsa ödül alır. Monitör planın üstünde ortalama 1,400 MW'a yakın ödül ölçtü.
:::

### Örnek 3: Reg-Up takası

::: ornek
**Girdi.** Gerçek ortalama fiyatlar, 2025-12-05 ile Şubat 2026: Reg-Up $\mathrm{MCPC}^{DA}=3.57$, $\mathrm{MCPC}^{RT}=1.20$. MW temsili: 50 MW day-ahead, 40 MW gerçek zaman.

1. Day-ahead kredi: $50\times 3.57=178.50$ dolar.
2. Gerçek zaman imbalance'ı, 15 dakika için: $\mathrm{RTRUREV}=\tfrac14\times 40\times 1.20=12.00$ ve $\tfrac14\times 50\times 1.20=15.00$, yani $\mathrm{RTRUIMBAMT}=-(12.00-15.00)=+3.00$. Pozitif işaret QSE'nin 3.00 dolar ödediğini gösterir. Dört aralıkta 12.00 dolar öder.
3. Saatlik net: $178.50-12.00=$ **166.50 dolar**.

**Sanal satıcı.** 50 MW'ın arkasında kaynak yoksa ödülün tamamı geri tahsil edilir: aralık başına $\mathrm{RTRUOAMT}=\tfrac14\times 50\times 1.20=15.00$, saatte 60.00 dolar. Net $178.50-60.00=$ **118.50 dolar** olur. Aynı pozisyonda gerçek zaman MCPC 1,000 dolar olursa $178.50-50{,}000=$ **−49,821.50 dolar** yazılır. Ortalama fark, kuyruk riskinin karşılığıdır.

**Yükün tarafı.** Aralıkta tutarı olan yalnız bu iki QSE olsun: $3.00+15.00=18.00$. Yükün %10'unu taşıyan QSE $-0.10\times 18.00=-1.80$ alır, yani **1.80 dolar** alacak yazılır.

| Ürün | Day-ahead | Gerçek zaman | Fark |
|---|---:|---:|---:|
| Reg-Up | 3.57 | 1.20 | 2.37 |
| Reg-Down | 1.79 | 1.13 | 0.66 |
| RRS | 3.30 | 0.41 | 2.89 |
| ECRS | 3.67 | 0.71 | 2.96 |
| NSRS | 3.94 | 1.10 | 2.84 |

Fark sütunu bizim hesabımızdır, ortalamalar üzerinden.

**RDPA ve 15 dakikalık fiyat, temsili.** NSRS MCPC'si dispatch run'da 12 dolar, pricing run'da 40 dolar: $40-12=$ **28 dolar/MW-saat**. Enerji için eşit uzunlukta üç SCED aralığı al. LMP'ler 40, 60 ve 200, RTRDPA 0, 0 ve 10 olsun. O zaman $\mathrm{RTSPP}=(40+60+210)/3=$ **103.33 dolar/MWh** olur.
:::

### Örnek 4: kaç saat kıtlık gerekir

::: ornek
**Girdi.** Temsili CT (gaz türbini), marjinal maliyet 40 dolar/MWh. Tavan 5,000 dolar.

1. CONE 140 dolar/kW-yıl: $H=140{,}000/4{,}960=$ **28.2 saat**.
2. CONE 200 dolar/kW-yıl: $H=200{,}000/4{,}960=$ **40.3 saat**.

**Gerçekle karşılaştır.** Bir CT'nin 2025 net geliri 52.59 dolar/kW-yıl oldu, 140 doların %38'i. ORDC adder'ı 2025'te yıllık ortalamaya 0.02 dolar/MWh ekledi. Yılın her saatinde üreten 1 MW için bu $0.02\times 8{,}760=175.2$ dolar/MW-yıl, yani 0.18 dolar/kW-yıl eder. Aynı yıl RDPA 0.41 dolar/MWh ve AS maliyeti yük başına 0.39 dolar/MWh idi.

Bu rakamlar ortalama bir yılı göstermez. 2025'in büyük bölümü RTC öncesidir ve ORDC katkısı 2014'ten beri en düşük düzeydeydi. Gösterdiği şey şudur: sinyal az sayıda saatte toplanır, o saatler gelmezse sabit maliyet karşılanmaz.
:::

## Veride nerede görürsün

::: veri
| Sonuç | Sistem | Rapor | Alan |
|---|---|---|---|
| Eski ORDC adder'ları (2025-12-04'e kadar) | ERCOT MIS, CDR | Rapor tipi 13221, "Real-Time ORDC and Reliability Deployment Price Adders and Reserves by SCED Interval". API kimliği NP6-323-CD | `SystemLambda`, `RTORPA`, `RTOFFPA`, `RTOLCAP`, `RTOFFCAP`, `RTORDPA` |
| Bugünkü SCED adder'ları | ERCOT EWS, API | Aynı kimlik, yeni ad "Real-Time Price Adders by SCED Interval", mesaj RT SCED Price Adders | `SystemLambda`, `RTRDPA` türevleri, `RTRRUC`, `RTDLL` ve başkaları. Sayfa alanları yalnız bir XML örneğinde gösterir. Rezerv fiyatı ve adder terimlerini Nodal Protocols 6.7.2.2 ile 6.7.2.6 tanımlar |
| 15 dakikalık RDPA | ERCOT EWS, API | `RT15MinPriceAdders`, NP6-324-CD | `RTRDPA` (enerji), `RTRDPRU`, `RTRDPRD`, `RTRDPRRS`, `RTRDPECRS`, `RTRDPNS` |
| ASDC eğrileri | ERCOT MIS, API | Rapor tipi 24893, "DAM and SCED Ancillary Service Demand Curves". NP4-212-CD, `/np4-212-cd/dam_sced_as_demand_curves` | `ASType`, `DemandCurvePoint`, `Quantity`, `Price`, `RepeatedHourFlag` |
| RUC AS eğrileri | ERCOT MIS | Rapor tipleri 26382, 26383, 26384, saatlik, günlük, haftalık | Aynı biçim |
| Gerçek zaman MCPC | ERCOT API, MIS | NP6-332-CD SCED aralığı (rapor tipi 24891), NP6-331-CD 15 dakika (24898), NP6-329-CD RTD indicative (24889) | Ürün başına fiyat |
| Day-ahead MCPC | ERCOT API | NP4-188-CD, `/np4-188-cd/dam_clear_price_for_cap` | `ancillaryType`, `MCPCFrom`, `MCPCTo` filtreleri |
| LMP, her SCED | ERCOT API | NP6-788-CD, `/np6-788-cd/lmp_node_zone_hub` | `SCEDTimestamp`, `settlementPoint`, `LMP` |
| 15 dakikalık SPP | ERCOT API | NP6-905-CD, `/np6-905-cd/spp_node_zone_hub` | `deliveryInterval`, `settlementPoint`, `settlementPointPrice` |
| System lambda | ERCOT API | NP6-322-CD, `/np6-322-cd/sced_system_lambda` | `systemLambda` |
| Teklif tavanları | ERCOT API | NP4-791-CD, Day-Ahead and Real-Time System Wide-Offer Caps | |
| Emergency Pricing Program'a sayılan saatler | ERCOT API, MIS | NP4-412-CD (rapor tipi 24885) | Birikimli saat |
| Kıtlık saatleri ve MW | Potomac Economics | Yıllık State of the Market, Tablo A1 ile A3 | Tablo sütunları |

13221, 24893 ve 24885 rapor tiplerini ERCOT'un ürün sayfaları verir. Diğer tip numaraları gridstatus istemci kodundan gelir. Ürün kimlikleri ERCOT'un kendi sürüm notlarından ve API şartnamesinden gelir. API anahtar ister, dosyaların kendisi açılmadı. ASDC'nin sayısal noktaları burada yayımlanır. Alan adlarının 2026 üretimini yansıttığını doğrula. Fiyat düzeltmeleri NP4-197-M altında `rtm_price_corrections_mcpc_spp` ve `rtm_price_corrections_mcpc_sced` dosyalarındadır.
:::

::: dikkat
**Rejim bayrağı koy.** 2025-12-05'i geçen her back testte `RTORPA` serisinin devamı yoktur. Monitörün cümlesi: "With implementation of RTC, there is no longer an explicit shortage price adder calculated or produced by the market software". Rapor tipi 13221 aynı numarayla iki farklı kolon düzeni taşır. Yeni LMP'ye hesaplanmış bir ORDC adder'ı eklersen kıtlığı iki kez sayarsın. Bütün adder'ları atarsan RDPA'yı kaçırırsın.

**15 dolar sıkılık demek değildir.** Sistem AS Plan'ın biraz altında rezerv tutarken fiyat 15 dolarlık tabanda oluşabilir ve LMP'yi marjinal teklifin üstüne taşır. Örnek 2'nin 51,800 MW satırı budur. NSRS ödülünün plan üstünde çıkması da sıkılık işareti değil, AORDC'nin planın ötesine uzanmasının sonucudur. Bunun gerçekte ne sıklıkta bağladığı ölçülmedi.

**Birim.** ABD belgeleri rezerv fiyatını çoğu kez \$/MWh yazar. Anlamı MW başına saatliktir. 15 dakikalık aralıkta 0.25 ile çarp.

**Capped ve uncapped.** 2026-08-28'den beri uncapped fiyatlar da yayımlanır (NPRR1290 Phase 2, NPRR1323). Tavan yalnız VOLL'ün üstünde çalışır, bu yüzden iki seri yalnız orada ayrışır. Hangisini kullandığını sabitle.

**Tablo hatası.** Monitörün Tablo A2'si dönem başını yanlışlıkla "December 5, 2026" yazar. Doğrusu 2025'tir.
:::
