---
id: vergi-kredileri
track: tarife
title: "Vergi kredileri: 45Y, 48E, 45X ve yabancı varlık testi"
minutes: 30
status: dogrulandi
as_of: 2026-12-28
labs: []
sources:
  - title: "Public Law 119-21 (2025-07-04)"
    url: "https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm"
    section: "70509, 70512 to 70514, with their effective dates"
  - title: "91 FR 56942, 2026 Section 45Y amounts (2026-09-04)"
    url: "https://www.govinfo.gov/content/pkg/FR-2026-09-04/pdf/2026-18105.pdf"
    section: "Inflation factor, base and alternative amounts"
  - title: "26 USC 45Y"
    url: "https://www.law.cornell.edu/uscode/text/26/45Y"
    section: "45Y(a) to (d), (g)(7), (g)(11), (g)(13)"
  - title: "26 USC 48E"
    url: "https://www.law.cornell.edu/uscode/text/26/48E"
    section: "48E(a), (b)(3)(C), (d)(6), (e), (h)(1)"
  - title: "26 USC 48"
    url: "https://www.law.cornell.edu/uscode/text/26/48"
    section: "48(a)(12)(C), size of the domestic content increase"
  - title: "26 USC 50"
    url: "https://www.law.cornell.edu/uscode/text/26/50"
    section: "50(a)(4) recapture, 50(c)(1) and (3) basis reduction"
  - title: "26 USC 168"
    url: "https://www.law.cornell.edu/uscode/text/26/168"
    section: "168(e)(3)(B)(viii), 168(k)(1)(A), 168(k)(10)"
  - title: "IRS Publication 946"
    url: "https://www.irs.gov/pub/irs-pdf/p946.pdf"
    section: "Table A-1, 5-year property, half-year convention"
  - title: "IRS Notice 2026-11, bonus depreciation"
    url: "https://www.irs.gov/pub/irs-drop/n-26-11.pdf"
    section: "100% for property acquired after 2025-01-19"
  - title: "26 USC 45X"
    url: "https://www.law.cornell.edu/uscode/text/26/45X"
    section: "45X(b), (c)(1)(C), (d)(4)"
  - title: "26 USC 7701"
    url: "https://www.law.cornell.edu/uscode/text/26/7701"
    section: "7701(a)(51)(A), (C) to (E), (J); 7701(a)(52)(A) to (D), (F)"
  - title: "26 USC 6418"
    url: "https://www.law.cornell.edu/uscode/text/26/6418"
    section: "6418(b), (e)(2), (g)(2), (g)(5)"
  - title: "IRS Notice 2025-42 (2025-08)"
    url: "https://www.irs.gov/pub/irs-drop/n-25-42.pdf"
    section: "3.01 to 3.04, 4.04, 6, 7"
  - title: "IRS Notice 2026-15 (2026-02-12), interim"
    url: "https://www.irs.gov/pub/irs-drop/n-26-15.pdf"
    section: "2.03, 3, 3.01, 4, 4.04(4), 8.01, fn. 14"
  - title: "IRS Notice 2026-39, energy community lists (2026-06)"
    url: "https://www.irs.gov/pub/irs-drop/n-26-39.pdf"
    section: "Section 3, Appendices 1 to 3"
  - title: "Public Law 119-155, permitting, H.R. 2347 (enrolled text, signed 2026-12-03)"
    url: "https://www.govinfo.gov/content/pkg/BILLS-119hr2347enr/html/BILLS-119hr2347enr.htm"
    section: "Full text; in the tax code it amends only Section 104"
  - title: "NLR ATB 2025, equations and variables"
    url: "https://atb.nlr.gov/electricity/2025/equations_&_variables"
    section: "ProFinFactor, PVD, TR; same equations as in the 2024 edition"
  - title: "Lazard LCOE+ 2026, LCOE version 19.0"
    url: "https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf"
    section: "Page 8 notes, page 25"
  - title: "PJM market monitor, 2025 State of the Market, Section 3"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec3.pdf"
    section: "Marginal resources, PDF p. 80"
  - title: "Potomac Economics, 2025 State of the Market Report for ERCOT"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf"
    section: "Aggregated offer curves, PDF p. 31"
  - title: "Crux, 2026 mid-year market intelligence report (secondary, 2026-08-20)"
    url: "https://www.cruxclimate.com/blog/2026-mid-year-market-intelligence-report-5-takeaways-for-clean-energy-developers"
    section: "H1 2026 average prices, insurance"
  - title: "Crux, tax credit investors in H2 2026 (secondary, 2026-08-21)"
    url: "https://www.cruxclimate.com/blog/tax-credit-investors-need-to-know-in-h2-2026"
    section: "PFE premiums, volumes, indemnities"
  - title: "Crux, 45X tax credit (secondary)"
    url: "https://www.cruxclimate.com/blog/45x-tax-credit"
    section: "Quarterly 45X prices"
quiz:
  - q: "$130M yatırımlı bir proje %30 ITC alıyor ve energy community bonusunu da hak ediyor. Kredi ne kadar?"
    choices: ["$39.00M", "$42.90M", "$52.00M", "$65.00M"]
    answer: 2
    why: "ITC bonusu yüzde puan ekler: %30 + 10 puan = %40, $130M × 0.40 = $52.00M. $42.90M, PTC mantığını ITC'ye taşıyan yanlış hesaptır. PTC'de bonus tutarı %10 büyütür (3.1¢ × 1.1 = 3.41¢), ITC'de orana 10 puan ekler."
  - q: "Aynı $130M projenin %30 ITC'si 92¢'ten satılıyor. Amortismana esas tutar (depreciable basis) kaç olur?"
    choices: ["$130.00M", "$112.06M", "$110.50M", "$104.00M"]
    answer: 2
    why: "Basis indirimi satış fiyatına değil, kredinin tamamına bağlıdır. $130M × (1 − 0.30/2) = $110.50M. $112.06M, kredi %27.6 imiş gibi hesaplanan yanlış sonuçtur. Satış yalnız nakdi düşürür, basis aynı kalır."
  - q: "Bir storage projesi inşaata 2026'da başladı. Total Direct Costs $100M, bunun $55M'ı PFE kaynaklı. Sonuç ne?"
    choices: ["Kredinin %45'ini alır", "Tüm krediyi kaybeder", "Testi geçer, çünkü oran %40'ın üstünde", "Kredi tutarı PFE payı kadar azalır"]
    answer: 1
    why: "MACR = (100 − 55) / 100 = %45. 2026 başlangıçlı storage için eşik %55. Oran eşiğin altında olduğu için kredi tamamen gider, kısmi hak yoktur. %40 eşiği storage için değil, qualified facility içindir: aynı %45 bir üretim tesisinde testi geçerdi."
  - q: "İki güneş projesi var. X inşaata 2026 Haziran'da fiziksel işle başladı, 2030'da devreye girecek. Y inşaata 2026 Ağustos'ta başladı, 2028 Mart'ta devreye girecek. Hangisi 45Y veya 48E alabilir?"
    choices: ["İkisi de", "Yalnız X", "Yalnız Y", "Hiçbiri"]
    answer: 1
    why: "X, 2026-07-04 sınırından önce başladı. Continuity safe harbor ona dört takvim yılı verir, yani 2030 sonuna kadar süresi var. Y sınırdan sonra başladı, bu yüzden 2027-12-31'e kadar devreye girmek zorundaydı. 2028 Mart çok geç. X'in ayrıca %40 MACR testini geçmesi gerekir."
  - q: "VOM ve REC sıfır, PTC $31/MWh, vergi oranı %21. Santralin kârla kayıtsız kaldığı en düşük teklif kaç? (Kuralın değil, türetilmiş formülün sonucu.)"
    choices: ["$0/MWh", "−$24.49/MWh", "−$31.00/MWh", "−$39.24/MWh"]
    answer: 3
    why: "Gelir vergilenir, kredi vergilenmez. Bu yüzden PTC'nin vergi öncesi değeri PTC/(1−t) olur: 31 / 0.79 = 39.24. Santral eksi $39.24'e kadar üretmeyi tercih eder. −$24.49, krediyi vergilenen gelir gibi işleyen yanlış sonuçtur (31 × 0.79)."
---

ABD'nin temiz enerji desteği federal gelir vergisi kanununda durur. Santral sahibi kWh başına kredi alır ya da yatırımının bir yüzdesini bir kerede kredi olarak alır. Fabrika da ürettiği birim başına kredi alır. Bu kredi, faturadan değil, alınmayan vergiden finanse edilir. Bir projenin ekonomisini baştan değiştirir: ATB formülüyle kurulan temsili bir güneş projesinde %30 kredi LCOE'yi $51.77'den $37.28/MWh'a indirir. 2025-07-04 tarihli bütçe yasası rüzgar ve güneşe son tarih koydu, yabancı varlık testini ekledi. Bu yüzden bugün bir kredi hesabı iki sorudan oluşur: kredi ne kadar ve proje onu hak ediyor mu?

## Nasıl çalışır

**Vergi kredisi nedir.** Vergi indirimi matrahı düşürür. Tax credit ise ödenecek verginin kendisini dolar dolar düşürür. $1 kredi, $1 vergi demektir. Bu yüzden kredinin değeri sahibinin vergi borcuna bağlıdır. Borcu yetmeyen sahip krediyi satar ya da yatırımcı getirir.

Bu derste dört parça var:

- **Section 45Y, production tax credit (PTC).** Tesis devreye girdikten sonra 10 yıl boyunca kWh başına kredi verir. Devreye girmeye placed in service denir.
- **Section 48E, investment tax credit (ITC).** Yatırım tutarının yüzdesi kadar kredi verir, bir kerede. Karşılığında amortisman matrahı küçülür.
- **Section 45X.** Santrale değil, fabrikaya gider. Üretilip satılan birim başına kredi verir.
- **Yabancı varlık testi.** Prohibited foreign entity (PFE), yasaklı yabancı varlık demektir. Hem kredi sahibinin statüsünü hem tedarik zincirini ölçer. Tedarik zinciri testi Material Assistance Cost Ratio (MACR) ile yapılır.

Bir proje için sırayla beş kapıdan geçilir: teknoloji, inşaata başlama tarihi, devreye girme tarihi, yabancı varlık testleri, krediyi paraya çevirme.

**Rüzgar ve güneş.** 2025-07-04 tarihli bütçe yasası (P.L. 119-21, piyasada OBBBA) kredilerin yapısını korudu ama bu iki teknolojiye son tarih koydu:

- İnşaata **2026-07-04'ten sonra** başlayan tesis, 2027-12-31'e kadar devreye girmezse kredi alamaz.
- 2026-07-04'e kadar başlayan tesis, continuity safe harbor kullanabilir. Safe harbor, kurala uyduğunu varsaydıran güvenli yoldur. Tesis, başlama yılından sonraki dört takvim yılının sonuna kadar devreye girerse süreklilik sağlanmış sayılır. 2026 başlangıcı 2030 sonuna, 2025 başlangıcı 2029 sonuna kadar süre alır. Mücbir sebep benzeri kurallar bu süreyi uzatmaz.
- Başlangıç testi fiziksel iştir: Notice 2025-42 bunu "the sole method" diye tanımlar. Test işin türüne bakar, tutarına değil. Yüzde 5 harcama yolu yalnız 1.5 MW AC'yi aşmayan güneşte kaldı. Tebliğ, 2025-09-02'den önce eski rehbere göre başlamış tesislere uygulanmaz.

**Öteki teknolojiler.** Depolama, nükleer ve jeotermal bu sınıra takılmaz. 48E(e)(4)(C) depolamayı açıkça dışarıda tutar, rüzgar veya güneş sahasında olsa bile. Başlangıç yılına göre oran şöyledir: 2033 sonuna kadar %100, 2034 %75, 2035 %50, sonrası %0.

**Yabancı varlık testi üç parçadır.**

1. **Sahiplik.** PFE ya specified foreign entity (SFE) ya da foreign-influenced entity (FIE) olur. Bir varlık şu durumlarda FIE sayılır: bir SFE doğrudan yönetim kurulu üyesi veya üst yönetici atayabiliyorsa, tek SFE en az %25 sahipse, SFE'ler toplam en az %40 sahipse veya borcun en az %15'i SFE'lere verilmişse. Statü vergi yılının son günü ölçülür. Nitelikli borsalarda işlem gören şirketlere daha dar bir test uygulanır: %25 ve %40 sınırları yalnız payını SEC kurallarına göre bildirmek zorunda olan SFE'leri sayar, %15 sınırı da yalnız borsada işlem gören borca bakar.
2. **Effective control.** Bir önceki yıl SFE'ye, ona fiili kontrol veren bir düzenleme için ödeme yapılmışsa kredi gider. Rehber çıkana kadar bu, üretim miktarını veya zamanını belirleme, alıcı seçme, veri veya saha erişimini kısıtlama ya da santralin bakımını, onarımını veya işletmesini tek başına yapma hakkı demektir. Lisans sözleşmeleri için ayrı ve daha uzun bir liste var.
3. **Material assistance.** Proje veya ürün maliyetinin ne kadarının PFE'den geldiğini ölçer. Formülü aşağıdadır.

**Krediyi paraya çevirme.** Üç yol var: doğrudan satış, tax equity ve preferred equity. Tax equity, krediyi kullanabilecek yatırımcıyı projeye ortak etmektir. Section 6418 ile kredi nakit karşılığı üçüncü kişiye satılır. Buna transferability denir ve 2025 yasasından sonra da yaşıyor. Satış bedeli satıcı için vergiye tabi değildir. Alıcı ödediğini gider yazamaz. Kredi bir kez satılır, ikinci kez satılamaz ve SFE'ye satılamaz. Satıcının kredisi fazla hesaplanmışsa bedeli alıcı öder: vergisi fazlalık kadar, makul neden gösteremezse ayrıca %20 artar (6418(g)(2)). Bu yüzden işlemlerin %94'ünde no-fault indemnity, yani kusursuz tazmin taahhüdü var (Crux, Ağustos 2026). 2026 ilk yarısında ortalama fiyat 2026 ITC için 91.3¢, PTC için 93.0¢ oldu (Crux, ikincil kaynak).

**Tarihler:**

| Tarih | Olay | Durum |
|---|---|---|
| 2025-07-04 | P.L. 119-21 yürürlüğe girdi | Yasa |
| 2025-08 | Notice 2025-42: fiziksel iş testi, 1.5 MW istisnası | Yürürlükte |
| 2025-12-31 | MACR'siz inşaata başlamanın son günü | Geçti |
| 2026-02-12 | Notice 2026-15: MACR için ara güvenli yollar | Geçici |
| 2026-07-04 | Rüzgar ve güneşte inşaat başlangıcı sınırı | Geçti |
| 2026-09-04 | 2026 Section 45Y tutarları yayımlandı | Yürürlükte |
| 2026-12-03 | İzin yasası P.L. 119-155 imzalandı | Bu kredileri değiştirmez |
| 2026-12-31 | Effective control rehberi ve yeni MACR tabloları için yasal son tarih | 2026-12-28 itibarıyla yayımlanmadı |
| 2027-12-31 | Geç başlayan rüzgar ve güneş için devreye girme sınırı | Gelecek |

::: dikkat
**"Krediler 4 Temmuz'da bitti" yanlıştır.** 2026-07-04 bir devreye girme tarihi değil, inşaata başlama tarihidir. O tarihten önce başlayan rüzgar ve güneş 2030 sonuna kadar kredi alabilir. Depolama, nükleer ve jeotermal 2030'lara kadar devam eder. 45X de bitmedi: güneş, batarya ve inverter kredileri 2032'ye kadar sürer.

**Depolama da kurtulmuş değildir.** Son tarihten kaçtı, ama en sıkı proje MACR eşiği onda: 2026 başlangıcı için %55, üretimde %40.
:::

## Hesap

Vergi kredileri federaldir. Formüller PJM, ERCOT veya CAISO'da aynıdır. Piyasalar arasında fark olmaz. Yerden etkilenen tek terim energy community bonusudur, çünkü sahanın listede olup olmamasına bağlıdır.

### Section 45Y: üretim kredisi

::: formul
$$Credit_y = kWh_y \times A_y \times (1 + 0.10\,EC + 0.10\,DC) \times \phi$$

$$f_y = \frac{GDPD_{y-1}}{GDPD_{1992}}, \qquad A^{base}_y = \text{round}_{0.05}(0.3\,f_y), \qquad A^{alt}_y = \text{round}_{0.1}(1.5\,f_y)$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $Credit_y$ | $y$ yılının kredisi, 10 yıl boyunca | dolar | 26 USC 45Y |
| $kWh_y$ | Üretilip satılan elektrik. Bağımsız ölçülen tesiste satılan, tüketilen veya depolanan | kWh | 26 USC 45Y |
| $A_y$ | Applicable amount, yani kWh başına tutar | ¢/kWh | 91 FR 56942 |
| $EC$ | Energy community bonusu, varsa 1 | 0 veya 1 | 26 USC 45Y, Notice 2026-39 |
| $DC$ | Domestic content (yerli içerik) bonusu, varsa 1 | 0 veya 1 | 26 USC 45Y |
| $\phi$ | Phase-out yüzdesi: 2033 başlangıcına kadar 1, sonra 0.75, 0.50, 0 | oran | 26 USC 45Y(d) |
| $f_y$ | Enflasyon faktörü, 2026 için 2.0570 | oran | 91 FR 56942 |
| $GDPD$ | GDP implicit price deflator | endeks | 91 FR 56942 |

Yüksek tutar olan alternative amount üç durumda geçerlidir: tesis 1 MW AC altındaysa, prevailing wage and apprenticeship kurallarını karşılıyorsa (emsal ücret ve çıraklık şartı) veya inşaata yasadaki 60 günlük tarih olan 2023-01-29'dan önce başladıysa. Aksi halde base amount geçerlidir.

İki bonus birbirinin üstüne bindirilmez. Domestic content bonusu energy community bonusu hesaba katılmadan hesaplanır. Bu yüzden ikisi toplanır: 1 + 0.10 + 0.10.

### Section 48E: yatırım kredisi ve amortisman

::: formul
$$ITC = B \times (r + b_{EC} + b_{DC} + b_{LI})$$

$$DepBasis = B \times \left(1 - \frac{r+b}{2}\right)$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $B$ | Qualified investment, krediye esas yatırım | dolar | 26 USC 48E |
| $r$ | Temel oran: 6% veya ücret şartı ile 30% | oran | 26 USC 48E |
| $b_{EC}$, $b_{DC}$ | Energy community ve domestic content artışı: 2 veya 10 puan | puan | 26 USC 48E |
| $b_{LI}$ | Low-income artışı: tahsis alan, 5 MW AC altındaki tesiste 10 veya 20 puan. Bu ders 0 alır | puan | 26 USC 48E(h) |
| $b$ | Bonusların toplamı | puan | |
| $DepBasis$ | Amortismana esas tutar. Kredinin yarısı kadar düşer | dolar | 26 USC 50(c)(3) |

Üç bonus birden alınırsa oran %70'e çıkabilir: 30 + 10 + 10 + 20. Domestic content eşiği inşaat tarihine göre artar: 2025-06-16'dan önceki başlangıçlarda %40, 2025'in kalanında %45, 2026'da %50, sonrasında %55. Offshore wind basamakları daha düşüktür, başta %20, 2026'da %35: 48E(a)(3)(B). 2025 yasası bir geri alma kuralı da ekledi, bugün 50(a)(4). Kural, 2027-07-04'ten sonra başlayan bir vergi yılında 48E kredisi almış sahipleri kapsar. Böyle bir sahip, devreye girişten sonraki 10 yıl içinde bir SFE'ye effective control ödemesi yaparsa kredinin %100'ü geri alınır.

Amortisman takvimi MACRS'tir, yani ABD'nin hızlandırılmış vergi amortismanı. 45Y ve 48E varlıkları 5 yıllık varlıktır: 168(e)(3)(B)(viii). Section 70509 yalnız eski Section 48 yolunu kaldırdı, o da inşaatı 2024-12-31'den sonra başlayanlar için. Lazard'ın 2026 modeli de 5 yıllık MACRS kullanır. Altı yılda dağılır, çünkü yarım yıl kuralı son yılı uzatır (IRS Publication 946, Table A-1):

| Yıl | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| Pay | 20.00% | 32.00% | 19.20% | 11.52% | 11.52% | 5.76% |

Bonus depreciation, 2025-01-19'dan sonra edinilen varlıkta %100'dür: 168(k)(1)(A) ve Notice 2026-11. 168(k)(10), o tarihten sonra biten ilk vergi yılı için %40, üretim süresi uzun varlıkta %60 seçimine izin verir. Örneğimiz bonus depreciation kullanmaz. Bunların hiçbiri vergi görüşü değildir.

Yatırım tarafının gerçek değeri, kaybedilen vergi kalkanını da saymalıdır. ATB'nin ProFinFactor terimi bunu içerir. Aşağıdaki sadeleştirme ondan türetilmiştir:

::: formul
$$V_{ITC} = B \times \left(r - TR \times PVD \times \frac{r}{2}\right), \qquad PVD = \sum_y \frac{FD_y}{(1+k)^y}$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $V_{ITC}$ | Basis kaybı düşülmüş kredi değeri | dolar | Türetilmiş |
| $TR$ | Vergi oranı | oran | ATB |
| $PVD$ | Amortismanın bugünkü değer payı | oran | ATB |
| $FD_y$ | $y$ yılının MACRS payı | oran | ATB |
| $k$ | Nominal iskonto oranı | oran | ATB |

### PTC mi, ITC mi

Bir tesis ikisinden yalnız birini alır. Bir maddeden kredi tanındıktan sonra tesis, sonraki yıllarda da öteki maddenin dışında kalır: 45Y(b)(1)(E) ve 48E(b)(3)(C). Bu yüzden iki tarafı aynı anda modellemek gerekir:

::: formul
$$PV_{PTC} = \sum_{y=1}^{10}\frac{MWh_y \times A_y}{(1+k)^y} \qquad\text{karşısında}\qquad V_{ITC}$$
:::

PTC üretim riski taşır ve enflasyonla büyür. ITC bir kerede gelir ve basis keser. PTC'de basis kesintisi yoktur, çünkü Section 50(c) yalnız yatırım kredilerini kapsar. Yüksek kapasite faktörü PTC'yi, yüksek yatırım maliyeti ITC'yi öne çıkarır.

### Section 45X: imalat kredisi

::: formul
$$Credit_{45X} = Q \times u \times \phi_y$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $Q$ | Üretilip satılan birim | Wdc, Wac, kWh, kg, m² | 26 USC 45X |
| $u$ | Birim tutar, aşağıdaki tablo | dolar / birim | 26 USC 45X(b) |
| $\phi_y$ | Azalma oranı: 2029'a kadar 1, 2030 0.75, 2031 0.50, 2032 0.25, sonrası 0 | oran | 26 USC 45X(b) |

| Ürün | Tutar | Ürün | Tutar |
|---|---:|---|---:|
| PV hücre | 4¢/Wdc | Polisilikon | $3/kg |
| PV modül | 7¢/Wdc | Wafer | $12/m² |
| Batarya hücresi | $35/kWh | Batarya modülü | $10/kWh, hücresiz $45/kWh |
| Merkezi inverter | 0.25¢/Wac | Utility inverter | 1.5¢/Wac |
| Ticari inverter | 2¢/Wac | Konut inverteri | 6.5¢/Wac |
| Mikro inverter | 11¢/Wac | Torque tube | 87¢/kg |
| Yapısal bağlantı | $2.28/kg | Backsheet | 40¢/m² |
| Kritik mineraller | Maliyetin 10%'u | Metalurjik kömür | Maliyetin 2.5%'i |

P.L. 119-21 Section 70514 üç satırı farklı kapatır. Rüzgar bileşenleri 2027 sonrası biter. Kritik mineraller 2031'den itibaren azalır: 2031 %75, 2032 %50, 2033 %25, sonrası %0. Metalurjik kömür eklendi ve 2029 sonrası biter. Aynı fabrikada başka bir bileşenin içine giren bileşen de kendi kredisini alabilir. 2026'dan sonra başlayan vergi yıllarındaki satışlarda bunun için, son bileşenin doğrudan malzeme maliyetinin en az %65'i ABD yapımı bileşenlerden gelmelidir: 45X(d)(4). Yabancı varlık testleri 45X'te 2025-07-04 sonrası başlayan vergi yıllarına uygulanır.

### Yabancı varlık testi ve kredi satışı

::: formul
$$MACR = \frac{TDC - PFE_{TDC}}{TDC} \ge \tau_y$$

$$Cash = Credit \times \pi, \qquad \rho = \frac{1-\pi}{\pi}$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $TDC$ | Total Direct Costs: üretilmiş ürün ve bileşenlerin doğrudan maliyeti | dolar | Notice 2026-15, 3.01 |
| $PFE_{TDC}$ | Bu maliyetin PFE kaynaklı kısmı | dolar | Notice 2026-15, 3.01 |
| $\tau_y$ | Yıla göre eşik | oran | 26 USC 7701(a)(52) |
| $\pi$ | Kredinin dolarına ödenen fiyat | dolar / kredi doları | Crux, ikincil |
| $\rho$ | Alıcının ödediği para üzerinden kazancı | oran | Türetilmiş |

MACR **her tesis veya her depolama teknolojisi için ayrı** hesaplanır. Eşik, projelerde inşaat başlangıç yılına, bileşenlerde satış yılına bakar. 45X bileşeninde oran aynı biçimdedir, ama toplam doğrudan maliyet yerine doğrudan malzeme maliyetini kullanır:

| Asgari MACR | 2026 | 2027 | 2028 | 2029 | Sonrası | Ölçüt |
|---|---:|---:|---:|---:|---:|---|
| Qualified facility | 40% | 45% | 50% | 55% | 60% | İnşaat başlangıcı |
| Energy storage | 55% | 60% | 65% | 70% | 75% | İnşaat başlangıcı |
| Güneş bileşenleri | 50% | 60% | 70% | 80% | 85% | Satış yılı |
| Rüzgar bileşenleri | 85% | 90% | yok | yok | yok | Satış yılı |
| İnverter | 50% | 55% | 60% | 65% | 70% | Satış yılı |
| Batarya bileşenleri | 60% | 65% | 70% | 80% | 85% | Satış yılı |

Kritik minerallerde eşik 2029 sonuna kadar %0, 2030'da %25'tir ve 2032'den sonra %50'ye çıkar.

45Y ve 48E'de MACR, 2025-12-31 sonrası inşaata başlayan tesise uygulanır. Kredinin üretildiği yıla değil, başlangıç tarihine bakılır. Bu testin başlangıç saati de farklıdır: Notice 2025-42 değil, 2025-01-01 itibarıyla geçerli Notice 2013-29 ve 2018-59 kullanılır. Bu yüzden iki test aynı projede farklı sonuç verebilir.

MACR için üç ara güvenli yol var. Notice 2026-15 ile geldiler ve geçicidirler:

- **Identification.** Ürün listesini 2023-2025 domestic content tabloları tanımlar.
- **Cost Percentage.** Atanmış yüzdeler kullanılır. Liste kapalıdır.
- **Certification.** Maliyet verisi yerine tedarikçi beyanı kullanılır. Beyan yalan yere yemin cezası altında imzalanır ve en az 6 yıl saklanır.

Bölüm 4'teki bu yollara, yeni tablolar yayımlandıktan 60 gün sonrasına kadar inşaata başlayan projeler güvenebilir. MACR hatalarında IRS'in vergiyi tarh etmek için 6 yılı vardır. Eksik beyan cezası da ödenecek verginin %10'u yerine %1'inden başlar.

### PTC ve negatif teklif

Gelir vergilenir, kredi vergilenmez. Bu yüzden 1 dolar kredi, vergi öncesi 1/(1−t) dolar gelire denktir. Santralin kârla kayıtsız kaldığı teklif şöyle türetilir. Bu bir tarife kuralı değil, türetmedir:

::: formul
$$(P - VOM + REC)(1-t) + PTC = 0 \quad\Rightarrow\quad P_{taban} = VOM - REC - \frac{PTC}{1-t}$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $P_{taban}$ | Üretmeyi hâlâ tercih ettiren en düşük fiyat | \$/MWh | Türetilmiş |
| $VOM$ | Değişken işletme maliyeti | \$/MWh | Varsayım |
| $REC$ | Renewable energy credit geliri | \$/MWh | Varsayım |
| $PTC$ | Kredi, 2026'da 31 | \$/MWh | 91 FR 56942 |
| $t$ | Vergi oranı | oran | Varsayım |

::: dikkat
**MACR bir uçurumdur, kaydırmalı ölçek değildir.** Eşiğin altında kalan proje krediyi orantılı almaz, tamamen kaybeder, çünkü yasa onu artık qualified facility saymaz: 45Y(b)(1)(E) ve Notice 2026-15, Section 3. Test geçilmezse kredinin değeri sıfırdır. Bu risk sigortayla da kapanmaz, çünkü sigortalar PFE riskini genelde dışarıda bırakır (Crux). ABD'de merkezli olmak da yetmez: bir SFE'nin kontrol ettiği ABD şirketi de 7701(a)(51)(C)(v) gereği PFE'dir.

**Kredi satışı basis'i kurtarmaz.** Basis kesintisi kredinin tamamına uygulanır. %30 ITC 92¢'ten satılınca nakit %27.6'ya iner, ama basis yine %15 kesilir. Modelde ITC oranını 0.276 yapmak bu yüzden yanlıştır.

**Negatif teklif formülü bir sınır verir, gözlenen teklifi değil.** Gözlenen teklifler formülün işaretine uyar. PJM'de 2025'te marjinal rüzgar ünitelerinin %71.9'u negatif teklif vermişti (piyasa gözlemcisi). ERCOT'ta 2025'te gerçek zamanlı kapasitenin %35'i $0 veya altında teklif edildi. Piyasa gözlemcisi bu teklifleri başlıca, birçoğu production tax credit alan rüzgar ve güneşe bağlıyor. İki rapor da tek bir santralin teklifini kredisiyle karşılaştırmaz.
:::

## Örnek

::: ornek
**Temsili örnek.** Gerçek olanlar 2026 oranları, MACR eşikleri, 45X tutarları, IRS'in MACR örneği ve H1 2026 satış fiyatlarıdır. Santraller, fabrikalar ve 92¢ fiyatı temsilidir. Sayılar Python ile çalıştırıldı.

**A. 45Y, 300 MW rüzgar, kapasite faktörü %40**

1. Enflasyon faktörü: 128.986 / 62.707 = 2.05696, yuvarlanınca 2.0570.
2. Base amount: 0.3 × 2.0570 = 0.6171, en yakın 0.05'e yuvarlanınca 0.60¢.
3. Alternative amount: 1.5 × 2.0570 = 3.0855, en yakın 0.1'e yuvarlanınca 3.1¢.
4. Üretim: 300,000 kW × 0.40 × 8,760 saat = 1,051,200 MWh.
5. Yıllık kredi:

| Durum | ¢/kWh | \$/MWh | Yıllık kredi |
|---|---:|---:|---:|
| Base, ücret şartı yok | 0.60 | 6.0 | $6.31M |
| Alternative | 3.10 | 31.0 | $32.59M |
| Alternative, bir bonus | 3.41 | 34.1 | $35.85M |
| Alternative, iki bonus | 3.72 | 37.2 | $39.10M |

Ücret şartı krediyi 5.17 kat değiştirir. Sabit 3.1¢ ile 10 yıllık toplam $325.87M olur. Gerçek tutar her yıl yeni tebliğle güncellenir.

**B. 48E, $130M proje**

| Oran | Kredi | Basis | 92¢ satış |
|---:|---:|---:|---:|
| 6% | $7.80M | $126.10M | $7.18M |
| 30% | $39.00M | $110.50M | $35.88M |
| 40% | $52.00M | $104.00M | $47.84M |
| 50% | $65.00M | $97.50M | $59.80M |

%30 satırının adımları:

1. Kredi: $130M × 0.30 = $39.00M.
2. Basis: $130M × (1 − 0.30/2) = $110.50M.
3. Amortisman, %25.7 vergi oranıyla:

| Yıl | MACRS | Amortisman | Vergi tasarrufu |
|---:|---:|---:|---:|
| 1 | 20.00% | $22.100M | $5.680M |
| 2 | 32.00% | $35.360M | $9.088M |
| 3 | 19.20% | $21.216M | $5.453M |
| 4 | 11.52% | $12.730M | $3.272M |
| 5 | 11.52% | $12.730M | $3.272M |
| 6 | 5.76% | $6.365M | $1.636M |

4. %7.7 iskontoyla PVD = 0.8173.
5. Vergi kalkanının bugünkü değeri: $130M basis ile $27.31M, $110.50M basis ile $23.21M. Basis kesintisinin maliyeti $4.10M.
6. Net değer: $39.00M − $4.10M = $34.90M. Bu, yatırımın dolarına 0.2685 demektir, 0.30 değil.

**C. PTC mi, ITC mi: 100 MW güneş, $150M, kapasite faktörü %25**

1. Üretim 219,000 MWh, yılda $6.789M PTC.
2. %8 ile 10 yıllık anüite faktörü 6.7101. Sabit PTC'nin bugünkü değeri $45.55M.
3. PTC yılda %2 büyürse bugünkü değer $49.26M olur. %2 varsayımdır.
4. ITC %30: $45.00M. %8 ile PVD 0.8113, basis maliyeti $4.69M, net $40.31M.
5. Satış fiyatlarıyla: ITC 91.3¢ ile $41.09M nakit, basis maliyeti sonrası $36.39M. Sabit PTC 93.0¢ ile $42.37M.
6. Başa baş kapasite faktörü, sabit PTC ile net ITC arasında %22.12. Basis maliyeti sayılmazsa %24.70. Bu projede PTC önde, ama fark üretim riskini taşımaya değer mi sorusu ayrı.

**D. 45X**

| Yıl | $\phi_y$ | 1 GW modül hattı | 1 GW hücre hattı | 10 GWh batarya, hücre ve modül |
|---|---:|---:|---:|---:|
| 2029'a kadar | 100% | $70.0M | $40.0M | $450.0M |
| 2030 | 75% | $52.5M | $30.0M | $337.5M |
| 2031 | 50% | $35.0M | $20.0M | $225.0M |
| 2032 | 25% | $17.5M | $10.0M | $112.5M |
| 2033 ve sonrası | 0% | $0.0M | $0.0M | $0.0M |

Modül hattı: 1,000,000,000 W × $0.07 = $70M. Batarya satırı $35 + $10 = $45/kWh ile hesaplandı: 10,000,000 kWh × $45 = $450M. Modül kredisi Q2 2026 ortalaması olan 92.5¢ ile satılırsa $64.75M eder.

**E. MACR**

| TDC | PFE maliyeti | MACR | Üretim 2026 (40%) | Storage 2026 (55%) | Storage 2028 (65%) |
|---:|---:|---:|---|---|---|
| $100M | $55M | 45.00% | Geçer | Kalır | Kalır |
| $3,000 | $1,080 | 64.00% | Geçer | Geçer | Kalır |
| $3,000 | $1,900 | 36.67% | Kalır | Kalır | Kalır |

İkinci satır IRS'in Notice 2026-15, 4.04(4) örneğidir: $2,400 modül ve $600 tracker ile inverter. Hesap: ($3,000 − $1,080) / $3,000 = 64%. Üretim tesisinde PFE payı en fazla %60, 2026 storage için en fazla %45 olabilir. $3,000 projede sınır $1,800 ve $1,350'dir. Üçüncü satır C projesine denk gelirse tedarikçi karışımındaki değişim $45M krediyi siler.

**F. Kredi satışı**

1. $39.00M ITC, 92¢ ile: $35.88M nakit, vergisiz.
2. Alıcı $3.12M kazanır: para üzerinden %8.70. Bu, vergi riskini almanın karşılığıdır.
3. Basis $110.50M'da kalır. Satış onu düzeltmez.
4. H1 2026 ortalaması 91.3¢ ile: $35.61M nakit, alıcıya %9.53.
5. PFE kurallarının dışındaki ITC için 1.5¢ prim: $39.00M üzerinde $585,000.
6. Yıllık $32.59M PTC, 93.0¢ ile: $30.31M nakit.
7. Etki: ATB güneş örneğinde 92¢ satış LCOE'yi $37.28'den $38.58/MWh'a çıkarır, $1.30/MWh. Ayrıntı LCOE dersinde.

**G. Negatif teklif tabanı, PTC 31 \$/MWh**

| Vergi oranı | Yalnız PTC | VOM 4, REC 5 ile |
|---:|---:|---:|
| 21% | −39.24 | −40.24 |
| 25.7% | −41.72 | −42.72 |
| 40% | −51.67 | −52.67 |

%21 satırı: 31 / 0.79 = 39.24. VOM ve REC ile: 4 − 5 − 39.24 = −40.24 \$/MWh.

**H. Kredili maliyet vergi oranına bağlıdır**

Lazard'ın 2026 raporundaki kara rüzgarı düşük vakası: 300 MW, kapasite faktörü %55, $1,900/kW, %60 borç. Kendi nakit akışı modelimiz kredisiz durumda Lazard'ın $36.7/MWh değerini $36.69 ile yakaladı. PTC 10 yıl boyunca yılda %2 büyür. Bu model tax equity katmanı içermez, bu yüzden Lazard'ın kredili rakamları değildir.

| Vaka, \$/MWh | Vergi 40% | Vergi 25.7% |
|---|---:|---:|
| Kredisiz | 36.69 | 40.97 |
| PTC | −2.28 | 9.50 |
| ITC 30% | 18.45 | 25.19 |

Aynı kredi, varsayılan vergi oranına göre $11.78/MWh fark yaratır. Kredili bir LCOE, vergi oranı yanında yazılmadan okunmamalıdır.
:::

## Veride nerede görürsün

::: veri
**Kredi tutarı.** IRS her yıl Federal Register'da yayımlar. 2026 için 91 FR 56942 (2026-09-04): enflasyon faktörü 2.0570, base 0.6¢, alternative 3.1¢. Tebliğin bir cümlesi "calendar year 2025" der, ama sayılar ve devamı 2026 içindir.

**Energy community.** IRS Notice 2026-39 listeleri. Appendix 1'deki ilçe (county) listesi 2026-06-10'dan bir sonraki yıllık güncellemeye kadar geçerlidir. Kömür kapanışı bölgeleri önceki tebliğlerin listelerine eklenir.

**Rüzgar ve güneş kuralları.** Notice 2025-42. MACR için Notice 2026-15, geçici. Effective control rehberi ve yeni MACR tabloları 2026-12-28'de çıkmamıştı: 2026-72'ye kadar yayımlanan IRS tebliğlerinde ve 2026-52'ye (2026-12-21) kadarki Internal Revenue Bulletin sayılarında yok.

**Satış fiyatı.** Crux piyasa raporları, ortalama ITC ve PTC fiyatı. İkincil kaynaktır. Herkese açık işlem kaydı yok. H1 2026'da ITC 91.3¢, PTC 93.0¢, 45X Q2 2026'da 92.5¢ oldu. PFE'ye açık krediler yaklaşık $4bn ile piyasanın %20'siydi. Q2 2026 satış hacmi $14.9B ile rekordu.

**Tesis bazında kredi.** Yayımlanmaz. 45X için de fabrika bazında veri yok, yalnız şirket raporları var.

**Maliyet etkisi.** Kredili ve kredisiz LCOE için yıllık NLR ATB ve Lazard LCOE+ raporları.
:::
