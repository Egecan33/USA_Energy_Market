---
id: henry-hub
track: gaz
title: "Henry Hub, Inside FERC ve Gas Daily"
minutes: 30
status: taslak
as_of: 2026-11-01
updated: 2026-11-04
labs: []
sources:
  - title: "NYMEX Submission 12-044, Chapter 1156 (2.500 MMBtu MNG kontratı), CFTC'ye dosyalama 2012-02-09"
    url: "https://cftc.gov/stellent/groups/public/@rulesandproducts/documents/ifdocs/rul020912nymex003.pdf"
    section: "Son işlem günü, teslimat, final settlement, ödeme. Chapter 220 yerine okunan en yakın metin"
  - title: "ICE Henry LD1, sözleşme metni (2026-11-01'de okundu)"
    url: "https://www.ice.com/api/productguide/spec/6590258/pdf"
    section: "Büyüklük, son işlem günü, final settlement"
  - title: "ICE Henry Penultimate, sözleşme metni (2026-11-01'de okundu)"
    url: "https://www.ice.com/api/productguide/spec/6590264/pdf"
    section: "Son işlem günü, final settlement"
  - title: "FERC Revised Policy Statement, fiyat index'leri, 87 FR 25237 (2022)"
    url: "https://www.govinfo.gov/link/fr/87/25237?link-type=pdf"
    section: "¶11, ¶92; dipnot 3, 4, 5, 42, 98"
  - title: "FERC, safe harbor teklifinin geri çekilmesi, 90 FR 53250 (2025-11-25)"
    url: "https://www.govinfo.gov/content/pkg/FR-2025-11-25/pdf/2025-20897.pdf"
    section: "Geri çekme gerekçesi; dipnot 10"
  - title: "FERC Order 704, Form No. 552, 73 FR 1014 (2008)"
    url: "https://www.govinfo.gov/link/fr/73/1014?link-type=pdf"
    section: "Yıllık hacim raporu"
  - title: "ICE Waha Basis Future, sözleşme metni (2026-11-01'de okundu)"
    url: "https://www.ice.com/api/productguide/spec/6590171/pdf"
    section: "Uzlaşma tanımı, son işlem günü, son ödeme günü"
  - title: "ICE Waha Index Future, sözleşme metni (2026-11-01'de okundu)"
    url: "https://www.ice.com/api/productguide/spec/6590216/pdf"
    section: "Reference Price A ve B"
  - title: "ICE Waha Physical Gas Daily Monthly, sözleşme metni (2026-11-01'de okundu)"
    url: "https://www.ice.com/api/productguide/spec/34598275/pdf"
    section: "Uzlaşma tanımı"
  - title: "ICE Algonquin Citygates Swing Future, sözleşme metni (2026-11-01'de okundu)"
    url: "https://www.ice.com/api/productguide/spec/6590217/pdf"
    section: "Uzlaşma tanımı, son işlem günü"
  - title: "Tennessee Gas Pipeline FERC tarifesi (2025'ten geçerli sayfalar)"
    url: "https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf"
    section: "LMS-PA §7(c)(iii), LMS-MA §7(c)(vii)(A)"
  - title: "Southern Natural Gas FERC tarifesi"
    url: "https://pipeline2.kindermorgan.com/Documents/PDFView.aspx?code=SNG&fname=SNG_EntireTariff.pdf"
    section: "GT&C §14.1(d)"
  - title: "CFTC Commitments of Traders, Natural Gas, 2026-10-27"
    url: "https://www.cftc.gov/dea/futures/nat_gas_lf.htm"
    section: "Open interest, sözleşme büyüklükleri"
  - title: "EIA Today in Energy, 2024-07-29"
    url: "https://www.eia.gov/todayinenergy/detail.php?id=62605"
    section: "Fiziksel teslimata giden kontrat payı"
  - title: "EIA, Select Spot Prices for Delivery Today (2026-11-01'de okundu)"
    url: "https://www.eia.gov/todayinenergy/prices.php"
    section: "On bölgesel nokta, SNL verisi"
  - title: "EIA Henry Hub günlük spot serisi (2026-10-28 yayını)"
    url: "https://www.eia.gov/dnav/ng/hist/rngwhhdD.htm"
    section: "RNGWHHD, Ocak ve Ekim 2026 satırları"
  - title: "EIA Henry Hub aylık spot serisi"
    url: "https://www.eia.gov/dnav/ng/hist_xls/RNGWHHDm.xls"
    section: "Ocak ve Ağustos-Eylül 2026"
  - title: "EIA Natural Gas Weekly Update, Ocak 2026 sayıları"
    url: "https://www.eia.gov/naturalgas/weekly/"
    section: "2026-01-16 ve 2026-01-21 fiyatları"
  - title: "EIA Today in Energy, Winter Storm Fern, Ocak 2026"
    url: "https://www.eia.gov/todayinenergy/detail.php?id=67046"
    section: "2026-01-22 Henry Hub"
  - title: "EIA Short-Term Energy Outlook, Ekim 2026, Tablo 5b"
    url: "https://www.eia.gov/outlooks/steo/archives/oct26.pdf"
    section: "2025 Henry Hub, USD/Mcf"
  - title: "NGI, 2026-10-30 (yalnız giriş paragrafı okundu)"
    url: "https://naturalgasintel.com/news/winter-on-the-ropes-natural-gas-bulls-feel-the-punch/"
    section: "Aralık NYMEX düzeyi"
quiz:
  - q: "5 NYMEX NG kontratını 3,200'den long aldın. Birinci gün settlement 3,350, ikinci gün 3,100. İkinci günün variation margin'i ve iki günün toplamı kaçtır?"
    choices: ["+7.500 USD, toplam +7.500 USD", "−12.500 USD, toplam −5.000 USD", "−5.000 USD, toplam −5.000 USD", "−12.500 USD, toplam −12.500 USD"]
    answer: 1
    why: "Günlük hesap önceki settlement'tan yapılır, giriş fiyatından değil. 5 × 10.000 = 50.000 MMBtu. Birinci gün 50.000 × 0,150 = +7.500. İkinci gün 50.000 × (3,100 − 3,350) = −12.500. Toplam 50.000 × (3,100 − 3,200) = −5.000. Toplam her zaman son fiyat eksi giriş fiyatını verir. Ama nakit her gün ayrı akar, bu yüzden düşüş gününde teminat çağrısı toplamın değil o günün tutarı kadardır."
  - q: "10 NYMEX NG kontratını 2,900'den long aldın ve teslimata kadar tuttun. Final 3,400. Fatura 340.000 USD geliyor. Bu gazın sana birim maliyeti kaçtır?"
    choices: ["2,900 USD/MMBtu", "3,150 USD/MMBtu", "3,400 USD/MMBtu", "3,900 USD/MMBtu"]
    answer: 0
    why: "Fatura final fiyattan kesilir. Ama yol boyunca 50.000 USD variation margin aldın. (340.000 − 50.000) / 100.000 = 2,900. Yanlış sezgi faturadaki 3,400'ü maliyet sanmaktır. Formülde final fiyat sadeleşir: P_net = S_final − (S_final − F) = F. Hedge'in anlamı budur. Bu sonuç teminatın faiz maliyetini saymaz."
  - q: "Haziran 2027 NG kontratının son işlem günü hangisidir? 1 Haziran salıdır. 31 Mayıs pazartesi Memorial Day tatilidir ve pencerede başka tatil yok say."
    choices: ["2027-05-25", "2027-05-26", "2027-05-27", "2027-05-28"]
    answer: 1
    why: "Ayın ilk takvim gününden geriye iş günü say. 31 Mayıs tatildir, sayılmaz. 28 Mayıs cuma 1, 27 Mayıs perşembe 2, 26 Mayıs çarşamba 3. Tatili unutursan 2027-05-27 çıkar. Gerçek işlemde borsanın kendi takvimine bakmak gerekir. Bu ders o takvimi okuyamadı."
  - q: "Bir noktada bidweek işlemleri şöyle: sabit fiyat 3,00 üzerinden 60.000 MMBtu/d, physical basis −0,20 üzerinden 40.000 MMBtu/d. NYMEX final 3,25. Varsayılan formda index kaçtır ve NYMEX referansı 0,05 artsa index ne kadar oynar?"
    choices: ["1,72, referans etkisi yok", "3,00, referans etkisi yok", "3,02, index 0,02 artar", "3,05, index 0,05 artar"]
    answer: 2
    why: "Önce basis işlemini fiyata çevir: 3,25 − 0,20 = 3,05. Sonra hacimle ağırlıkla: (3,00 × 60.000 + 3,05 × 40.000) / 100.000 = 3,02. Index'in referansa duyarlılığı basis hacminin payıdır: 0,40 × 0,05 = 0,02. 1,72 basis farkını fiyat gibi ortalamaya sokar. 3,00 basis işlemlerini atar. 3,05 yalnız çevrilmiş işlemin fiyatıdır."
  - q: "Bir santralin boru hattı tarifesi günlük cash-out girdisini NGI ortalamasından tanımlıyor. Santral aynı nokta için günlük riskini Gas Daily'ye bağlı bir ICE swing ile hedge ediyor. Hangi ifade doğrudur?"
    choices: ["Nokta aynı olduğu için iki fiyat aynıdır, hedge tamdır", "İki ayrı yayıncı iki ayrı fiyat basabilir, aradaki fark hedge dışında kalır", "FERC iki yayıncıyı tek fiyata bağlar", "Fark yalnız aylık index'te oluşur, günlük fiyatta oluşmaz"]
    answer: 1
    why: "TGP tarifesi girdisini NGI'ın günlük average'ından alır. SNG'nin OFO cezası NGI'ın AVG sütununu kullanır. ICE ise Gas Daily'nin Midpoint sütununda uzlaşır. Aynı nokta, aynı gün, iki anket. FERC bu anketleri işletmez, yalnız asgari standart koyar. Hedge'in referansı ile faturanın referansı ayrıysa kalan fark senindir."
---

Henry Hub, Louisiana'daki fiziksel bir gaz teslim noktasıdır. ABD gazının ulusal fiyat seviyesi burada ve onun futures eğrisinde oluşur. Ama "gaz fiyatı" tek sayı değildir. Üç ayrı fiyat katmanı vardır. NYMEX Henry Hub futures, teslimat ayından önce kapanan borsa kontratıdır. Inside FERC, her noktada bir ay için basılan first-of-month (ay başı) index'tir. Gas Daily ise her nokta için günlük index'tir. Basis kontratları, boru hattı cash-out'ları ve santrallerin maliyet teklifleri bu üç fiyata bağlanır. Teklifler LMP'ye girdiği için bu hesap elektrik fiyatının da girdisidir. Ölçek büyüktür. Spot Henry Hub 2026-10-27'de 2,76 USD/MMBtu idi, 2026-01-23'te ise 30,72 USD/MMBtu basmıştı. Bu ders her fiyatın nasıl üretildiğini sayılarla hesaplar ve hangi adımların doğrulanamadığını açıkça söyler.

## Nasıl çalışır

**Üç fiyat, üç soru.** Her biri farklı bir soruya yanıt verir.

| Fiyat | Yanıtladığı soru | Üreten | Belli olduğu an | Uzlaştırdığı işlemler |
|---|---|---|---|---|
| NYMEX Henry Hub (NG) | Gelecek ay Henry Hub'da gaz kaç para? | Borsa | Her gün settlement, sonunda final | Kendisi, ICE look-alike, basis'in NYMEX ayağı |
| Inside FERC | Gelecek ay bu noktada gaz kaç para? | S&P'nin anketi | Ayın ilk yayın günü | Index'ten fiziksel alımlar, ICE basis |
| Gas Daily | Yarın bu noktada gaz kaç para? | S&P'nin anketi | Her işlem günü | Günlük index alımları, swing ve index futures |

NGI (Natural Gas Intelligence) aynı iki işi yapan rakip yayıncıdır. FERC, Argus, NGI, Natural Gas Week ve S&P Global Platts'ı index üreticisi olarak sayar.

**NYMEX kontratı.** Bir kontrat 10.000 MMBtu'dur. Fiyat USD/MMBtu ile yazılır. Her gün bir settlement fiyatı çıkar ve kaybeden kazanana takas (clearing) üzerinden öder. Buna variation margin denir. Teslimat ayının ilk gününden üç iş günü önce işlem durur. Kontratı o güne kadar kapatmayan short gazı teslim eder, long faturayı öder. Pratikte kontratların %2'sinden azı teslimata gider (EIA, 2024-07-29).

**Teslimatın kuralları.** NG'nin kendi metni olan CME Rule Chapter 220 okunamadı. En yakın okunabilen metin, NG'ye toplanan 2.500 MMBtu'luk kardeş MNG kontratının 2012 tarihli kuralıdır. Oradaki kurallar şöyledir:

- Teslimat F.O.B. olur, yani long tarafın Henry Hub'daki bağlantı noktasında el değiştirir.
- Final settlement fiyatı teslimatın fiyat temelidir.
- Akış ay boyunca olabildiğince eşit saatlik ve günlük hızda olur.
- Henry Hub teyitlerini Sabine Pipe Line Co. verir.
- Ödeme, teslimat ayını izleyen ayın 20'sinde yapılır.

Bu metin 14 yaşındadır ve başka bir kontrata aittir. Güncel kural diye okuma.

**ICE look-alike'lar.** ICE Henry LD1 nakit uzlaşır, teslimat yoktur. 2.500 MMBtu'dur ve fiyatını NYMEX'in son işlem günü settlement'ından alır. Open interest 2026-10-27'de NYMEX'te 1.681.043 kontrat, yani 16,8 milyar MMBtu idi. LD1'de 7.877.583 kontrat, yani 19,7 milyar MMBtu idi. Yani fiziksel kontrattan büyük bir nakit piyasası tek bir NYMEX kapanışına bağlıdır.

**Bidweek ve Inside FERC.** Bidweek, FERC'in tanımıyla "her ayın son beş iş günü"dür. Gelecek ay kontratlarının çoğu bu pencerede el değiştirir. İki tür işlem yapılır. Fixed-price (sabit fiyatlı) işlemde taraflar fiyatı USD/MMBtu olarak yazar. Physical basis işleminde NYMEX'e göre bir fark yazar. Şirketler işlemlerini gönüllü olarak S&P'ye bildirir. S&P ayın ilk yayın gününde nokta başına bir index basar. Inside FERC özel bir ankettir, borsa fiyatı değildir.

**FERC'in rolü.** FERC anketi işletmez, asgari standart koyar. 2022 tarihli politika beyanı, üreticinin toplam hacmi, işlem sayısını, yüksek-düşük aralığını ve ağırlıklı ortalamayı yayımlamasını ister. İşlem azsa üretici "market assessment" kullanabilir. Bu, o noktadaki işlemler dışındaki piyasa bilgisidir. Bu yüzden hacmi sıfır olan bir index bile basılabilir. FERC 2025-11-25'te veri sağlayıcıları için safe harbor'ı (güvenli liman) kurala bağlama teklifini geri çekti. Politika yürürlükte kaldı, raporlama gönüllü kaldı.

**Gas Daily.** Mantık aynıdır, pencere dardır. Index, bir işlem gününde yapılan next-day (ertesi gün) sabit fiyatlı işlemlerden çıkar. FERC'e göre bazı üreticiler ICE'ın sabit fiyatlı işlemlerini de katarak index'i güçlendirdi.

**Zincir tek yönlüdür.** Fiyatlar birbirine bağlanır:

1. NYMEX final, ICE LD1'i uzlaştırır.
2. NYMEX final, varsayılan formda bidweek basis işlemlerini fiyata çevirir ve Inside FERC'e girer.
3. Inside FERC eksi NYMEX final, ICE basis kontratını uzlaştırır.
4. Gas Daily, swing ve index futures'ı uzlaştırır.
5. NGI veya Inside FERC, boru hattı cash-out girdilerine geçer.

NYMEX kapanışındaki bir bozulma bu yüzden bütün defteri dolaşır. Basis hesabı [gaz bazı dersinde](#ders-gaz-bazi), cash-out [cash-out dersinde](#ders-cash-out) anlatılır.

## Hesap

### NYMEX: günlük nakit, fatura, net maliyet

::: formul
$$VM_t = n \cdot C \cdot (S_t - S_{t-1}), \qquad S_0 = F$$

$$\sum_{t} VM_t = n \cdot C \cdot (S_{final} - F)$$

$$\text{Invoice} = n \cdot C \cdot S_{final}, \qquad q_{day} = \frac{n \cdot C}{D}$$

$$P_{net} = \frac{\text{Invoice} - \sum_{t} VM_t}{n \cdot C} = F$$
:::

Son işlem günü $T_{last}$, teslimat ayının ilk takvim gününden geriye sayılan üçüncü iş günüdür.

| Terim | Anlam | Birim | Kaynak |
|---|---|---|---|
| $VM_t$ | $t$ gününün variation margin'i, long için işaretli | USD | Borsa genel mekanizması; NG metni okunamadı |
| $n$ | Kontrat sayısı | adet | |
| $C$ | Kontrat büyüklüğü | 10.000 MMBtu | CFTC COT, 2026-10-27 |
| $S_t$ | $t$ gününün settlement fiyatı | USD/MMBtu | Yayın: CME sayfası, okunamadı |
| $S_{final}$ | Son işlem gününün final settlement fiyatı | USD/MMBtu | Yöntem doğrulanmadı, aşağıya bak |
| $F$ | Giriş fiyatı | USD/MMBtu | |
| Invoice | Teslimat faturası, long öder | USD | MNG Ch. 1156: final, teslimatın temelidir |
| $q_{day}$ | Eşit dağıtılmış günlük teslimat | MMBtu/gün | MNG Ch. 1156: eşit hız |
| $D$ | Teslimat ayının gün sayısı | gün | |
| $P_{net}$ | Teslim alınan gazın VM sonrası birim maliyeti | USD/MMBtu | Yukarıdaki formüllerden türer |

Dördüncü satırdaki sonuç bir sadeleşmedir. $S_{final}$ fatura ile VM arasında birbirini götürür. Hesap teminatın faizini saymaz. Başlangıç teminatı (initial margin) tutarı da okunan kaynaklarda yoktur.

Kontratlar şöyle ayrılır:

| Kontrat | Uzlaşma | Büyüklük | Son işlem | Final fiyat |
|---|---|---|---|---|
| NYMEX NG | Henry Hub'da fiziksel | 10.000 MMBtu | 3 iş günü önce | Borsanın final settlement'ı |
| ICE Henry LD1 | Nakit | 2.500 MMBtu | 3 iş günü önce | NYMEX, NG'nin son işlem günü |
| ICE Henry Penultimate | Nakit | 2.500 MMBtu | 4 iş günü önce | NYMEX, bir iş günü önce |

LD1'in fiyat adımı 0,001 USD/MMBtu'dur. Bir adım 2.500 × 0,001 = 2,50 USD eder.

::: dikkat
$S_{final}$'ın nasıl hesaplandığı doğrulanmadı. CME Rule Chapter 220'ye erişilemedi (403). "Son işlem gününün son 30 dakikasının hacim ağırlıklı ortalaması" bilgisi bellekten gelir, okunan hiçbir belgede yazmaz. Bu dersteki hesaplar $S_{final}$'ı verilmiş bir sayı olarak alır. Son işlem kuralı için dayanak NG'nin kendisi değil, ICE LD1 metni ve 2012 MNG metnidir.
:::

### Inside FERC: first-of-month index

Aşağıdaki form S&P'nin metni değildir. S&P metodolojisine erişilemedi (403). Hacim ağırlığını FERC'in ¶11 gereği destekler. Basis işlemlerini NYMEX final ile fiyata çevirme adımı bellekten gelir, doğrulanmadı.

::: formul
$$p_j^{conv} = S_{final} + b_j$$

$$I = \frac{\sum_i p_i v_i + \sum_j p_j^{conv} v_j}{\sum_i v_i + \sum_j v_j}$$

$$\frac{\partial I}{\partial S_{final}} = w_b = \frac{\sum_j v_j}{\sum_i v_i + \sum_j v_j}$$
:::

| Terim | Anlam | Birim | Kaynak |
|---|---|---|---|
| $p_i$ | Gelecek ay teslimatlı sabit fiyatlı işlemin fiyatı | USD/MMBtu | 87 FR 25237, dipnot 5 |
| $v_i$, $v_j$ | İşlem hacmi | MMBtu/gün | Aynı yer |
| $b_j$ | Physical basis işleminin NYMEX'e farkı | USD/MMBtu | Aynı yer; çevrim bellekten |
| $p_j^{conv}$ | Basis işleminin fiyata çevrilmiş hali | USD/MMBtu | Varsayılan form |
| $I$ | Nokta ve ay için index | USD/MMBtu | ¶11: ağırlıklı ortalama |
| $w_b$ | Basis hacminin payı, index'in NYMEX referansına duyarlılığı | oran | Formülden türer |

Aykırı değer kuralları, asgari veri kuralları ve kesin çevrim referansı doğrulanmadı.

### Gas Daily ve NGI: günlük index

::: formul
$$I^{GD}_{d} = \frac{\sum_i p_{i,d} \, v_{i,d}}{\sum_i v_{i,d}}$$

$$P_m = \frac{1}{D}\sum_{d=1}^{D} I^{GD}_{d} + k$$
:::

| Terim | Anlam | Birim | Kaynak |
|---|---|---|---|
| $I^{GD}_{d}$ | $d$ günü için günlük index. Form varsayılandır | USD/MMBtu | ICE, Midpoint sütununda uzlaşır |
| $p_{i,d}$, $v_{i,d}$ | Next-day sabit fiyatlı işlem | USD/MMBtu, MMBtu/gün | Varsayılan form |
| $P_m$ | ICE fiziksel Gas Daily aylık ürününün fiyatı | USD/MMBtu | ICE Waha Physical Gas Daily Monthly |
| $k$ | Contract Price, ortalamaya eklenen fark | USD/MMBtu | Aynı yer |
| $D$ | Ayın takvim günü sayısı | gün | Aynı yer: "each calendar day" |

"Midpoint"in S&P'de nasıl tanımlandığı doğrulanmadı. Bellekteki bilgi onun hacim ağırlıklı ortalama olduğu yönündedir. Örnekte bunun neden önemli olduğu sayıyla görünür.

### Pazarlar ve yayıncılar nerede ayrılır

| Kullanım | Referans | Kaynak |
|---|---|---|
| ICE basis | Inside FERC index eksi NYMEX final | ICE Waha Basis |
| ICE index future | Gas Daily Midpoint ay ortalaması eksi Inside FERC | ICE Waha Index |
| ICE swing | Bir günün Gas Daily fiyatı | ICE Algonquin Swing |
| TGP cash-out girdisi | NGI günlük "average" | TGP LMS-PA §7(c)(iii) |
| SNG index | NGI haftalık yayınları ile Inside F.E.R.C. "Index" ortalaması | SNG GT&C §14.1(d) |
| SNG OFO cezası | NGI "AVG" sütunu | SNG tarifesi |

FERC'in bir index'in tarifede kullanılabilmesi için 2022'de kabul ettiği testler şöyledir. Bakılan dönem, son 365 günün içindeki 180 kesintisiz gündür. Üç koşuldan biri yeter.

| Index | Ortalama hacim | İşlem sayısı | Karşı taraf sayısı |
|---|---|---|---|
| Aylık | 25.000 MMBtu/gün | ayda 10 | ayda 10 |
| Günlük | 25.000 MMBtu/gün | günde 5 | günde 5 |

## Örnek

::: ornek
**Temsili örnek.** İşlem fiyatları ve hacimler uydurmadır. Giriş fiyatı 2,900, Ekim 2026 sonundaki Aralık NYMEX düzeyine yakındır (NGI, 2026-10-30: 2,85 altına inip toparlandı). Tarihler gerçek takvimdendir. Hesaplar Python ile çalıştırıldı.

**Adım 1: Aralık 2026 takvimi.** Teslimat ayı salı 2026-12-01'de başlar. Geriye say: pazartesi 11-30 (1), cuma 11-27 (2), perşembe 11-26 Thanksgiving sayılmaz, çarşamba 11-25 (3).

| Olay | Tarih |
|---|---|
| Bidweek, son beş iş günü | 11-23, 11-24, 11-25, 11-27, 11-30 |
| ICE Penultimate son işlem | 2026-11-24 |
| NYMEX NG ve ICE LD1 son işlem | 2026-11-25 |
| ICE basis son işlem | 2026-11-30 |
| Ödeme, 2012 MNG kuralına göre | 2027-01-20 |

NYMEX bidweek'in ortasında kapanır. Bidweek'in iki günü, 11-27 ve 11-30, final bilindikten sonra işler. Hesap 11-27'yi iş günü sayar ve pencerede tek tatil varsayar. Borsa takvimi okunamadı. 11-27 iş günü değilse son işlem 11-24'e kayar.

**Adım 2: variation margin.** 10 kontrat long, $F$ = 2,900. Yani $n \cdot C$ = 100.000 MMBtu. Beş temsili settlement:

| Gün | $S_t$ | Fark | $VM_t$ (USD) | Kümülatif (USD) |
|---:|---:|---:|---:|---:|
| 1 | 2,950 | +0,050 | +5.000 | +5.000 |
| 2 | 2,880 | −0,070 | −7.000 | −2.000 |
| 3 | 3,050 | +0,170 | +17.000 | +15.000 |
| 4 | 3,210 | +0,160 | +16.000 | +31.000 |
| 5 (final) | 3,400 | +0,190 | +19.000 | +50.000 |

Kontrol: 100.000 × (3,400 − 2,900) = **+50.000 USD**. İkinci gün pozisyon kârda değil, 7.000 USD nakit çıkışı var.

**Adım 3: teslimat.** Long kalırsan fatura 100.000 × 3,400 = **340.000 USD** olur. Akış 100.000 / 31 = **3.225,81 MMBtu/gün** olur. Net maliyet (340.000 − 50.000) / 100.000 = **2,900 USD/MMBtu**. Giriş fiyatına döndün.

**Adım 4: nakit eşdeğeri.** Aynı hacim LD1'de 100.000 / 2.500 = 40 lottur. Getiri aynıdır: 40 × 2.500 × 0,500 = +50.000 USD. Fark şudur: gaz gelmez, fiziksel gazı başka yerden alırsın.

**Adım 5: Inside FERC.** Aynı bidweek'te bir noktada şu işlemler raporlanır. $S_{final}$ = 3,400.

| İşlem | Fiyat veya fark | Hacim (MMBtu/gün) | Çevrilmiş fiyat | $p \times v$ |
|---|---:|---:|---:|---:|
| Sabit | 3,35 | 40.000 | 3,35 | 134.000 |
| Sabit | 3,32 | 25.000 | 3,32 | 83.000 |
| Sabit | 3,28 | 15.000 | 3,28 | 49.200 |
| Basis | −0,10 | 30.000 | 3,30 | 99.000 |
| Basis | −0,12 | 20.000 | 3,28 | 65.600 |
| Toplam | | 130.000 | | 430.800 |

$I$ = 430.800 / 130.000 = **3,3138 USD/MMBtu**. Yüksek 3,35, düşük 3,28. Karşılaştırma için basit ortalama 3,3060, yalnız sabit işlemlerin hacim ağırlıklı ortalaması 3,3275 olurdu. Hacim 130.000 MMBtu/gün, FERC'in 25.000 eşiğinin üstündedir. Beş işlem ise 10'un altındadır. Koşullardan biri yeter, ama tek ay 180 günlük testi kanıtlamaz.

**Adım 6: NYMEX referansının etkisi.** Basis payı $w_b$ = 50.000 / 130.000 = 0,3846. Çevrimde kullanılan referans 3,400 yerine 3,350 olsaydı index 3,2946 olurdu. Fark −0,0192'dir ve 0,3846 × (−0,05) ile aynıdır. 10.000 MMBtu/gün alan bir santral için aylık fatura 31 günde 1.027.292,31 USD'dir (yuvarlanmamış index ile). Referans farkı bu faturada 5.961,54 USD eder. Çevrim referansı doğrulanmadığı için bu hesap belirsizliğin büyüklüğünü gösterir.

**Adım 7: Gas Daily.** Bir işlem gününde aynı noktada dört next-day işlem raporlanır.

| Fiyat | Hacim (MMBtu/gün) | $p \times v$ |
|---:|---:|---:|
| 3,42 | 30.000 | 102.600 |
| 3,45 | 15.000 | 51.750 |
| 3,38 | 10.000 | 33.800 |
| 3,60 | 5.000 | 18.000 |
| Toplam | 60.000 | 206.150 |

Hacim ağırlıklı ortalama 206.150 / 60.000 = **3,4358 USD/MMBtu**. Yüksek ile düşüğün ortası ise (3,60 + 3,38) / 2 = **3,49 USD/MMBtu**. Fark 0,0542 USD/MMBtu, 10.000 MMBtu/gün için günde 541,67 USD eder. Tek 5.000 MMBtu'luk 3,60 işlemi çıkarsa ortalama 3,4209'a iner. "Midpoint" tanımının önemi budur.

**Adım 8: gerçek Ocak 2026 verisi.** Bu adım temsili değildir. EIA Henry Hub günlük spot serisi 2026-01-20'den 01-30'a şöyle gitti: 4,00; 4,96; 8,42; 30,72; 25,01; 17,19; 9,34; 10,25; 7,18. Tepe 2026-01-23'teki 30,72'dir. Dokuz baskının ortalaması 13,01'dir. Ayın spot ortalaması 7,72'dir. Tepe, ay ortalamasının 3,98 katıdır. 10.000 MMBtu/gün için tepe günü 307.200 USD eder, ay ortalamasıyla 77.200 USD ederdi. Fark 230.000 USD'dir. Günlük index'e bağlı alıcı bu riski taşır. Ocak 2026'nın Inside FERC değeri veya NYMEX finali notlarda yoktur, bu yüzden ay başı index'iyle gerçek kıyas yapılamaz.
:::

::: dikkat
**Dört sayı dört ayrı şeydir.** NYMEX finali, Inside FERC index'i, Gas Daily ve EIA spotu aynı şeyi ölçmez. 2026-01-21'de EIA'ya göre Henry Hub spotu 4,98 USD/MMBtu, Şubat kontratı 4,875, 12 aylık şerit ise 3,97 idi.

**Henry Hub senin fiyatın değildir.** 2026-01-16'da New York 12,92 USD/MMBtu iken Henry Hub 3,13 idi.

**Mcf ile MMBtu karışır.** EIA 2025 Henry Hub için bir sayfada 3,53 USD/MMBtu, Tablo 5b'de 3,66 USD/Mcf yazar. İkisi aynı fiyattır. Oran 1,0368 MMBtu/Mcf çıkar.

**Aynı kurum, aynı gün, iki sayı.** EIA'nın günlük serisi 2026-01-22 için 8,42 verir, aynı olay için EIA'nın yazısı "yaklaşık 8,15" der. Notlar farkın nedenini açıklamıyor. Kaynak ve kapsam yazmadan sayı aktarma.
:::

## Veride nerede görürsün

::: veri
| Sonuç | Sistem ve rapor | Alan | Erişim |
|---|---|---|---|
| NYMEX settlement, $S_{final}$ | CME settlement sayfası | Kontrat ayı settlement | 403 ile reddedildi. 2026 finali için ücretsiz resmi kaynağa ulaşılamadı |
| NYMEX seri geçmişi | EIA `RNGC1d.xls` | Yakın vade serisi | 2024-04-05'te bitti. EIA günlük sayfası vadeli satırları "NA" gösteriyor |
| Open interest | [CFTC Commitments of Traders](https://www.cftc.gov/dea/futures/nat_gas_lf.htm) | Hub ve kontrat başına open interest | Haftalık, ücretsiz |
| ICE look-alike ve basis settlement | ICE settlement dosyaları | Kontrat settlement | Ücretli |
| Inside FERC index | S&P Inside FERC's Gas Market Report | `Monthly Bidweek Spot Gas Prices ($/MMBtu): Southwest: Waha : Index` | Ücretli. Ayın ilk yayın günü |
| Gas Daily index | S&P Gas Daily | `Daily Price Survey ($/MMBtu): Southwest: Waha: Midpoint` | Ücretli. Başlıklar ICE sözleşmelerinden alındı |
| NGI index | NGI Daily Gas Price Index | "average" sütunu | Ücretli |
| Bölgesel spot | [EIA Select Spot Prices](https://www.eia.gov/todayinenergy/prices.php) | On nokta, SNL verisi | Ücretsiz. Anlık tablodur, kendi tarih etiketi yok |
| Henry Hub spot | [EIA RNGWHHD](https://www.eia.gov/dnav/ng/hist/rngwhhdD.htm) | Tarih satırındaki gün sütunu | Haftalık yayın. Son 2026-10-28, sonraki 2026-11-04 |
| Fiyat değil, hacim | FERC Form No. 552 | Yıllık sabit fiyatlı ve index'li hacimler | Şirket bazında toplam. Güncel alan adları okunmadı |

EIA tablosunda 2026-11-01'de okunan Henry Hub değeri 2,68 USD/MMBtu idi. Komşu tablolar 10/29/26 damgalı olduğundan bu büyük olasılıkla 2026-10-30 teslimatıdır. Boru hatları cash-out index fiyatlarını kendi sitelerinde yayımlar.
:::
