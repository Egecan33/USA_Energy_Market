---
id: cash-out
track: gaz
title: "Gaz dengesizliği: kademeli cash-out"
minutes: 30
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: []
sources:
  - title: "Tennessee Gas Pipeline FERC tarifesi, Rate Schedule LMS-MA (sayfalar 248-253, 2025-10-01'den geçerli, RP25-1117; sayfalar 254-256, 2018-10-01, RP18-1122)"
    url: "https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf"
    section: "§7, §7(a), §7(b)(ii), §7(c), §7(d), §7(e), §7(g)"
  - title: "Tennessee Gas Pipeline FERC tarifesi, Rate Schedule LMS-PA (sayfalar 266-268, 2025-10-01'den geçerli, RP25-1117)"
    url: "https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf"
    section: "§7(c), §7(c)(iii), §7(d)"
  - title: "Tennessee Gas Pipeline FERC tarifesi, oran sayfaları"
    url: "https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf"
    section: "Sayfa 14-16 (2026-11-01, RP26-1329-000); Sayfa 32 (2026-04-01, RP26-589-000); Sayfa 59 (2022-11-01, RP19-351-006)"
  - title: "Tennessee Gas Pipeline FERC tarifesi, GT&C"
    url: "https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf"
    section: "Art. VII §1, NAESB 3.3.14 aktarımı"
  - title: "Southern Natural Gas FERC tarifesi, GT&C"
    url: "https://pipeline2.kindermorgan.com/Documents/PDFView.aspx?code=SNG&fname=SNG_EntireTariff.pdf"
    section: "§14.1 (2019-09-01'den geçerli); §41.4 (2018-12-01'den geçerli)"
  - title: "El Paso Natural Gas FERC tarifesi, GT&C"
    url: "https://pipeline2.kindermorgan.com/Documents/PDFView.aspx?code=EPNG&fname=EPNG_EntireTariff.pdf"
    section: "§10.2, §10.3 (2017-04-01'den geçerli); §11.1 (2023-08-01'den geçerli)"
  - title: "18 CFR 284.12, boru hattı ceza kuralı"
    url: "https://www.govinfo.gov/content/pkg/CFR-2025-title18-vol1/pdf/CFR-2025-title18-vol1-sec284-12.pdf"
    section: "§284.12(b)(2)(v)"
quiz:
  - q: "TGP'de Scheduled 1,500,000 Dth, shipper 330,000 Dth short, yani %22. HP 2.9760 dolar/Dth. Ortalama cash-out fiyatı kaçtır?"
    choices: ["2.9760 dolar/Dth", "3.6862 dolar/Dth", "4.4640 dolar/Dth", "3.8688 dolar/Dth"]
    answer: 1
    why: "Her çarpan yalnız kendi dilimine uygulanır. 75,000 Dth'lik dört dilim %100, %115, %130 ve %140 ile, kalan 30,000 Dth %150 ile fiyatlanır. Toplam 1,216,440.00 dolar eder, 330,000'e bölünce 3.6862 çıkar. 4.4640, %150'yi bütün hacme yayma hatasıdır. O hata 1,473,120.00 dolarlık fatura yazar."
  - q: "TGP Market Area'da bir taraf Scheduled'dan 180,000 Dth az çekti (%12). Zone 6 teslimatı, örnekteki fiyat ve oranlar geçerli. Cash-out ve Transportation Component birlikte ne yapar?"
    choices: ["Taraf 661,419.85 dolar öder", "Boru hattı 420,188.14 dolar öder, Transportation Component yoktur", "Boru hattı 354,712.29 dolar öder, çünkü taraf taşıma bedelini keser", "Boru hattı 485,664.00 dolar öder"]
    answer: 3
    why: "Az çeken taraf pozitif dengesizlik taşır. Boru hattı gazı LP dilimleriyle alır: 420,188.14 dolar. Transportation Component da iki yönlüdür. LMS-MA §7(c)(iii) teslimat az kaldıysa bunu boru hattının ödeyeceğini yazar: 65,475.85 dolar. Toplam 485,664.00 dolar eder."
  - q: "TGP'de bir delivery point günlük Scheduled 8,000 Dth, günlük dengesizlik 1,800 Dth. Bölge pozisyonu %6 ve dengesizlik aynı yönde. PAL azami oranı 0.3361 dolar/Dth. Daily Imbalance Charge kaçtır?"
    choices: ["0 dolar, çünkü 1,800 Dth küçük bir miktardır", "268.88 dolar", "672.20 dolar", "1,075.52 dolar"]
    answer: 2
    why: "Birinci eşik, %10 ile 1,000 Dth'ten büyüğüdür: 1,000 Dth. Birinci bandın tavanı %20 yani 1,600 Dth'tir. Bant 600 Dth, oran 0.6722: 403.32 dolar. İkinci bant 1,800 − 1,600 = 200 Dth, oran 1.3444: 268.88 dolar. Toplam 672.20 dolar. Bölge ters yönde olsaydı ücret sıfır olurdu."
  - q: "SNG'de net sistem dengesizliği bant dışında. Shipper 60,000 Dth long, tabanı 1,000,000 Dth. Low 2.55, Index 2.80 dolar/Dth. Sistemde N > P. Boru hattı ne öder?"
    choices: ["149,175.00 dolar", "153,000.00 dolar", "168,000.00 dolar", "184,500.00 dolar"]
    answer: 2
    why: "N > P sistem short demektir. Long shipper sisteme yardım eder, yani minority'dedir ve bütün hacim Index'ten fiyatlanır: 60,000 × 2.80 = 168,000.00 dolar. 149,175.00, P > N durumundaki majority fiyatıdır. Yön testi burada 18,825.00 dolar eder."
  - q: "EPNG'de Scheduled 1,000,000 Dth, Month 1 dengesizliği 80,000 Dth ve boru hattı shipper'a borçlu. Doğum ayı endeksi 2.50, cash-out ayı endeksi 2.90 dolar/Dth. Month 1 eşiğinden sonra ne olur?"
    choices: ["30,000 Dth 2.90'dan: 87,000.00 dolar, 50,000 Dth taşınır", "30,000 Dth 2.50'nin %90'ından: 67,500.00 dolar, 50,000 Dth taşınır", "80,000 Dth 2.50'den: 200,000.00 dolar", "30,000 Dth 2.50'den: 75,000.00 dolar, 50,000 Dth taşınır"]
    answer: 1
    why: "Yalnız %5 eşiğini aşan 30,000 Dth paraya döner. Dengesizlik %2'nin üstünde ve shipper alacaklı, bu yüzden iki aylık endeksin düşüğü geçer: 2.50. %5 ile %10 arasındaki kısım bu fiyatın %90'ından alınır: 30,000 × 2.25 = 67,500.00 dolar. 75,000.00 kademeyi unutur. 2.90 yüksek olan endekstir, borç boru hattına olsaydı %110'uyla o kullanılırdı."
---

Cash-out, bir ABD boru hattının shipper'ın dengesizliğini (imbalance) paraya çevirmesidir. Dengesizlik, shipper'ın planlanan miktarı (scheduled quantity) ile fiilen çektiği ya da verdiği gaz arasındaki farktır. Boru hattı gazın sahibi değildir, taşıyıcıdır. Bu yüzden ay sonunda kalan farkı endekse bağlı bir fiyattan satar ya da alır. TGP'de fiyat, sapma büyüdükçe kademeyle kötüleşir: short taraf yüksek fiyatın %150'sine kadar öder, long taraf düşük fiyatın %50'sine kadar alır. Gaz santrali için bu önemlidir. Yakış planla tutmazsa fark doğrudan bu faturaya düşer. Ulusal bir kural yoktur. Her interstate (eyaletler arası) boru hattı kendi tarifesini FERC'e dosyalar. Bu ders üç tarifeyi, TGP, SNG ve EPNG'yi, hesap düzeyinde işler. Her boru hattının kuralı başkadır, bu üçü yalnız örnektir.

## Nasıl çalışır

**Dengesizlik birikir.** Her gaz gününde planlanan ile fiili arasındaki fark bir daily variance (günlük sapma) yazar. Aylık dengesizlik bunların net toplamıdır. Pazartesi 40,000 Dth fazla çekip cuma 40,000 Dth az çekersen ay toplamı sıfır olur. Boru hattı stres yaşamadığı sürece gün içi sapma tek başına faturaya dönüşmez.

**Kim sorumlu.** TGP'de muhatap Balancing Party'dir. Bu taraf bir delivery point için balancing agreement (dengeleme anlaşması) imzalar. Sapmalar noktadaki planlanan ile fiili arasından hesaplanır. Ana kuralların yanında iki seçenek daha vardır: Storage Swing Option ve Auto PAL Option. Bu seçenekleri alan taraf, seçeneğin geçerli olduğu günlerde §7'deki Cash Out Option'ın dışında kalır (LMS-MA §7).

**Önce düzeltme yolu.** Taraf ay içinde nomination'ını düzeltir. Düzeltmezse ve sistem bunu gerektirirse, TGP bir gün önceden haber vererek kalan ayın programını değiştirebilir (§7(b)(i)). Ay bitince taraflar birbirinin ters dengesizliğini takas eder (imbalance trade). Son tarih, ay sonundan sonra on yedinci iş günüdür (§7(b)(ii)). Kalan fark ayni (in kind) kapatılmak üzere karşılıklı anlaşılmamışsa paraya döner (§7(c)(ii)).

**Yön.** Short taraf aldığından fazlasını çekmiştir, boru hattı ona gaz satar. Long taraf eksik çekmiştir, boru hattı ondan gaz alır. Boru hattı long'dan ucuza alır, short'a pahalıya satar. Üç referans fiyat bunun içindir: High Price (HP), Low Price (LP) ve Average Price (AP).

**Neden kademe var.** Küçük sapma cezasız sayılır. TGP'de ilk %5 tam HP ya da tam LP'den geçer. Daha büyük sapmanın üstündeki dilimler çarpanla kötüleşir. Amaç, boru hattını bedava depo olarak kullanmayı pahalı kılmaktır. Bu çıkarımdır, tarife amacı böyle yazmaz.

**Stres günü ayrı bir hesaptır.** TGP'de aylık kademeler sistem yönüne bakmaz. Günlük Daily Imbalance Charge bakar: bölge ±%5'i aşmışsa ve senin sapman aynı yöndeyse ücret yazar. OFO (operational flow order, işletme emri) cezaları bunların da üstündedir. Onlar ayrı derste işlenir: "OFO, kritik gün ve cezanın gittiği yer".

**Para boru hattında kalmaz.** 18 CFR 284.12(b)(2)(v) şöyle der: "Pipelines may not retain net penalty revenues, but must credit them to shippers". TGP'de cash-out ve daily charge net sonucu her yıl 1 Eylül'den 31 Ağustos'a kadar Net Cashout Balance'a yazılır. 4 milyon doları aşan artı bakiye, Non-Offending taraflara iade edilir. Daha küçük bakiye ve eksi bakiye sonraki döneme taşınır (§7(g)(iii)).

## Hesap

Tek bir ulusal formül yoktur. TGP tam hesap olarak işlenir, SNG ve EPNG ondan ayrıldığı yerlerde verilir. Bütün miktarlar Dth (dekatherm) ile yazılır. 1 Dth, sektörde 1 MMBtu sayılır.

### Referans fiyat

TGP her Receipt Region (alım bölgesi) için günlük NGI fiyatını alır. Pencere, dengesizlik ayı artı sonraki ayın ilk yedi günüdür. Tarife 12 bölge sayar. Bunların dördü kendi adına fiyat kullanmaz, başka bir NGI fiyatını alır. Örneğin Zone 6 300L, Transco Zone 6 NY fiyatını kullanır. NGI, Natural Gas Intelligence'ın "Daily Gas Price Index" yayınıdır.

::: formul
$$Index_k = \frac{1}{|W_k|}\sum_{d \in W_k} p_{k,d}$$

$$Buy_k = \text{en düşük 7 } p_{k,d} \text{ ortalaması}, \qquad Sell_k = \text{en yüksek 7 } p_{k,d} \text{ ortalaması}$$

$$AP = \sum_k w_k\, Index_k, \qquad LP = \sum_k w_k\, Buy_k, \qquad HP = \sum_k w_k\, Sell_k$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $p_{k,d}$ | $k$ bölgesinin $d$ günündeki NGI günlük ortalama fiyatı | dolar/Dth | LMS-PA §7(c)(iii)(a) |
| $W_k$ | Ayın günleri artı sonraki ayın ilk 7 günü. Nisan için 37 gün | gün | LMS-PA §7(c)(iii)(b) |
| $Index_k$ | Penceredeki basit aritmetik ortalama | dolar/Dth | LMS-PA §7(c)(iii)(b)(x) |
| $Buy_k$ | Buy Index Price: en düşük yedi fiyatın ortalaması | dolar/Dth | LMS-PA §7(c)(iii)(b)(y) |
| $Sell_k$ | Sell Index Price: en yüksek yedi fiyatın ortalaması | dolar/Dth | LMS-PA §7(c)(iii)(b)(z) |
| $w_k$ | "General system deliverability" hacim ağırlığı. 1 Ocak ve 1 Temmuz'da güncellenir | oran | LMS-MA §7(c)(iv) |
| $AP, LP, HP$ | Market Area fiyatları | dolar/Dth | LMS-MA §7(c)(vii)(A) |

Pooling Area tarafında ağırlık yoktur. LMS-PA §7(d)(i) bölgenin kendi Buy, Sell ve Index değerini LP, HP ve AP sayar.

### Aylık kademeler

::: formul
$$CashOut = P \sum_{j=1}^{5} m_j \Big(\min(|I|,\ \tau_j\,Sch) - \tau_{j-1}\,Sch\Big)^{+}$$

$$|I| \le 2{,}000 \text{ Dth ise} \quad CashOut = |I| \cdot AP$$

$$TC = |I| \Big(c + e + AP\,\frac{f}{1-f}\Big)$$
:::

$(x)^{+}$, $x$ ile sıfırın büyüğüdür. Boş dilim sıfır yazar.

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $\lvert I\rvert$ | Aylık dengesizliğin büyüklüğü. Daily variance net toplamı, make-up ve takas sonrası | Dth | LMS-MA §7(c)(i) |
| $Sch$ | Aydaki toplam planlanan miktar. Yüzdenin tabanı | Dth | LMS-MA §7(c)(ii) |
| $\tau_j$ | Kademe üst sınırı: 0.05, 0.10, 0.15, 0.20, sonsuz. $\tau_0=0$ | oran | LMS-MA §7(c)(vii)(C), (D) |
| $m_j$ | Kademe çarpanı, aşağıdaki tablo | oran | Aynı yer |
| $P$ | Negatif dengesizlikte HP, pozitifte LP | dolar/Dth | Aynı yer |
| $TC$ | Transportation Component: cash-out'un üstüne biner | dolar | LMS-MA §7(c)(iii) |
| $c$ | Rate Schedule FT-A commodity oranı, Zone 1'den teslimat bölgesine. Zone 1 → Zone 6: 0.2073, PS/GHG sürşarjı dahil | dolar/Dth | Sayfa 14-16, 2026-11-01 |
| $e$ | EPCR, elektrik maliyeti oranı. Zone 1 → Zone 6: 0.0422 | dolar/Dth | Sayfa 32, 2026-04-01 |
| $f$ | F&LR, yakıt ve kayıp oranı. Zone 1 → Zone 6: 3.95% | oran | Sayfa 32, 2026-04-01 |

| Kademe | Negatif (short) | Pozitif (long) |
|---|---:|---:|
| 0 ile %5 | HP'nin %100'ü | LP'nin %100'ü |
| %5 üstü, %10'a kadar | HP'nin %115'i | LP'nin %85'i |
| %10 üstü, %15'e kadar | HP'nin %130'u | LP'nin %70'i |
| %15 üstü, %20'ye kadar | HP'nin %140'ı | LP'nin %60'ı |
| %20 üstü | HP'nin %150'si | LP'nin %50'si |

Tarife aynı tabloyu LMS-MA §7(c)(vii) ve LMS-PA §7(d) içinde tekrar eder. "The price will apply only to volumes within a tier". Tarifenin kendi örneğinde %7'lik dengesizliğin ilk %5'i %100'den, kalan %2'si %115'ten geçer.

$TC$ formülünde yakıtın AP ile paraya çevrilmesi bir hesap varsayımıdır. Tarife burada "commodity rate (including fuel and surcharges)" der, yakıtın parayla değerini yazmaz. ACA sürşarjı da dosyalanmış oranlara dahil değildir. FERC yıllık belirler. Örnek onu dışarıda bırakır.

### Günlük ücret

Bu formül TGP içindir. İki koşul birlikte aranır. Gün sonundaki bölgesel net pozisyon ±%5'i aşmalı. Tarafın Daily Imbalance'ı da aynı yönde olmalı.

::: formul
$$R = \frac{B_{MA} + B_{PA}}{S_{MA} + S_{PA}}$$

$$q_1 = \big(\min(d,\ 0.2s) - \max(0.1s,\ 1000)\big)^{+}, \qquad q_2 = \big(d - \max(0.2s,\ 1000)\big)^{+}$$

$$Charge = 2\pi\, q_1 + 4\pi\, q_2$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $R$ | Regional net pipeline position. Sekiz bölge için hesaplanır | oran | LMS-MA §7(a)(ii) |
| $B_{MA}, B_{PA}$ | Bölgedeki LMS-MA ve LMS-PA noktalarının toplam birikmiş pozitif ya da negatif dengesizliği | Dth | LMS-MA §7(a)(ii) |
| $S_{MA}, S_{PA}$ | Aynı noktaların toplam planlanan miktarı | Dth | LMS-MA §7(a)(ii) |
| $d$ | Günlük dengesizliğin büyüklüğü | Dth | LMS-MA §7(a)(i) |
| $s$ | O günün planlanan miktarı | Dth | LMS-MA §7(a)(iii) |
| $q_1$ | Birinci bant miktarı | Dth | LMS-MA §7(a)(iii) |
| $q_2$ | İkinci bant miktarı | Dth | LMS-MA §7(a)(iv) |
| $\pi$ | Rate Schedule PAL azami günlük oranı: 0.3361 | dolar/Dth | Sayfa 59, 2022-11-01 |

Tarife üç istisna yazar: nominasyonu intraday değişiklikle bumped olan taraf, bölge pozisyonunun tersi yönde OFO olan alan, TGP'nin teslim edemediği miktar (§7(a)(vi)). TGP, her gaz günü 12:00 CCT'den başlayarak bölge ilk kez ±%4.5'i geçince e-posta atar. Bu erken uyarıdır, ücret eşiği ±%5'tir.

### SNG: çoğunluk ve azınlık

SNG (GT&C §14.1, 2019-09-01'den geçerli) aynı kademe fikrini kullanır, ama sistem yönüne bağlar. Ek olarak bir de sistem bandı vardır.

::: formul
$$P_{cash} = \begin{cases} Index & \lvert I\rvert \le 5{,}000 \text{ Dth} \\ Index & -100{,}000 \le NSI \le 200{,}000 \\ Index & \text{shipper minority ise} \\ \text{kademeli High ya da Low} & \text{shipper majority ise} \end{cases}$$

$$Majority_{short} \iff N > P_{sys}, \qquad Majority_{long} \iff P_{sys} > N$$

$$Pct = \frac{\lvert I\rvert}{\min(Rec,\ Del)}$$

$$Index = \frac{\sum_i x_i}{n}, \qquad High = \max_i x_i, \qquad Low = \min_i x_i$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $I$ | Net Monthly Imbalance: tahsis edilen alım ile teslim farkı, anlaşmalar arasında netlenmiş | Dth | §14.1(a) |
| $NSI$ | Net sistem dengesizliği. Artı değer boru hattına, eksi değer shipper'lara borçlu gazdır | Dth | §14.1(e) |
| $N$ | System Negative Imbalance: bütün negatif dengesizliklerin mutlak toplamı | Dth | §14.1(d) |
| $P_{sys}$ | System Positive Imbalance: bütün pozitif dengesizliklerin mutlak toplamı. Tarifede $P$ diye yazılır | Dth | §14.1(d) |
| $Rec, Del$ | Aydaki fiili alım ve fiili teslim | Dth | §14.1(a) |
| $x_i$ | NGI haftalık fiyatları ile Inside F.E.R.C. ay başı "Index" fiyatları, sonraki ayın ilk fiyatı dahil | dolar/Dth | §14.1(d) |
| $n$ | Kullanılan fiyat sayısı | adet | §14.1(d) |

| Kademe | Negatif, High'ın | Pozitif, Low'un |
|---|---:|---:|
| 0 ile %5 | %100 | %100 |
| %5 üstü, %10'a kadar | %115 | %85 |
| %10 üstü, %15'e kadar | %125 | %75 |
| %15 üstü, %20'ye kadar | %140 | %60 |
| %20 üstü | %150 | %50 |

Tarife ilk satırı 0 ile %2 ve %2 üstü %5 diye ikiye böler, ikisinin de fiyatı aynıdır. Yüzdede tahmini ve fiili orandan düşüğü geçer (§14.1(b)(1)). SNG'nin High ve Low'u tek bir fiyattır, TGP'deki gibi yedi fiyatın ortalaması değildir.

Günlük ceza SNG'de ayrı yazılır. Boru hattı akışı sınırlayan bildirim verdiyse ve shipper buna rağmen dengesizlik biriktirdiyse, tahsis edilen teslimatın yüzdesine göre şu tablo işler (§41.4, 2018-12-01'den geçerli): 0 ile %2 ya da 200 Dth altı ceza yok, %2 üstü %5'e kadar 1.00, %5 üstü %8'e kadar 5.00, %8 üstü 15.00 dolar/Dth. Sistem bildirimin tersi yöndeyse ceza yoktur.

### EPNG: taşınan eşik

EPNG (GT&C §10.3, 2017-04-01'den geçerli) yalnız eşiği aşan kısmı paraya çevirir, kalanı sonraki aya taşır. Eşiği aşan kısım kademeyle fiyatlanır (§10.3(d)).

::: formul
$$Q_{cash} = \big(\lvert I\rvert - \theta\,Sch\big)^{+}$$

$$CashOut = \text{Fiyat} \sum_{j=1}^{5} m_j \Big(\min(\lvert I\rvert,\ \tau_j\,Sch) - \max(\tau_{j-1},\ \theta)\,Sch\Big)^{+}$$

$$\text{Fiyat} = \begin{cases} \tfrac{1}{2}(p_1 + p_2) & \lvert I\rvert \le 0.02\,Sch \\ \max(p_1, p_2) & \lvert I\rvert > 0.02\,Sch,\ \text{borç boru hattına} \\ \min(p_1, p_2) & \lvert I\rvert > 0.02\,Sch,\ \text{borç shipper'a} \end{cases}$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $\lvert I\rvert$ | Çözülmemiş ay sonu dengesizliği | Dth | §10.2(a), §10.3(a) |
| $\theta$ | Eşik: Month 1 %5, Month 2 %3, Month 3 %0 | oran | §10.3(a)(ii) |
| $Sch$ | İlgili aydaki toplam planlanan miktar | Dth | §10.3(a)(ii) |
| $Q_{cash}$ | Paraya dönen miktar. Kalan taşınır | Dth | §10.3(a)(i) |
| $\tau_j$, $m_j$ | TGP'deki kademe sınırları ve aşağıdaki tablodaki çarpanlar | oran | §10.3(d) |
| $p_1$ | Dengesizliğin doğduğu ayın Monthly Cash Out Index Price'ı | dolar/Dth | §10.3(b) |
| $p_2$ | Paraya döndüğü ayın aynı endeksi | dolar/Dth | §10.3(b) |

| Kademe | Borç boru hattına | Borç shipper'a |
|---|---:|---:|
| 0 ile %5 | %100 | %100 |
| %5 üstü, %10'a kadar | %110 | %90 |
| %10 üstü, %15'e kadar | %120 | %80 |
| %15 üstü, %20'ye kadar | %130 | %70 |
| %20 üstü | %140 | %60 |

Tarife ilk satırı %2'den böler, iki yanda da çarpan aynıdır. Month 1'den sonra en çok %5 kalır, bu yüzden Month 2 ve Month 3 adımları normalde %100'den geçer. Önceki döneme ait ölçüm düzeltmesinden gelen miktar da %100'den geçer (§10.2(h)).

Endeks havza bazlıdır: Monthly San Juan, Monthly Permian ya da Monthly System (§10.3(c)). Tek havzası olan shipper o havzanın, birden çok havzası olan System fiyatını kullanır. Havza endeksleri NGI günlük fiyatlarının aylık ortalamasıdır. System, bu iki endeks ile California Border endeksinin ağırlıklı ortalamasıdır ve ağırlıklar çeyrekte bir güncellenir. 2,000 Dth altındaki TSA (taşıma sözleşmesi) dengesizliği eşiğe tabi değildir. Bunlar her ocakta önceki aralık System fiyatının %100'ünden kapanır (§10.3(a)(iii)). Strained ve Critical Operating Condition günlerinde ayrı ücretler işler (§11.1).

### Üç tarife yan yana

| Konu | TGP | SNG | EPNG |
|---|---|---|---|
| Küçük dengesizlik | 2,000 Dth'e kadar AP | 5,000 Dth'e kadar Index | 2,000 Dth altı ocakta kapanır |
| Aylık kademe | Beş kademe | Beş fiyat kademesi | Beş kademe, yalnız eşiği aşan kısımda; kalan taşınır |
| Üçüncü kademe | HP %130, LP %70 | High %125, Low %75 | Endeksin %120'si ya da %80'i |
| Sistem yönü, aylık | Bakmaz | Bakar | Bakmaz |
| Yüzde tabanı | Planlanan | Alım ve teslimin düşüğü | Planlanan |
| Fiyat | 37 günlük penceredeki 7 uç ortalaması | Birkaç yayın fiyatının ucu | İki aylık endeksin kötüsü |

## Örnek

Bu örnekteki fiyat ve hacimler temsilîdir. Kademe tabloları ve TGP oranları dosyalanmış tarifeden gelir. Sayılar ABD yazımıyla verilir: virgül binlik, nokta ondalık ayırır. Hesaplar Python ile çalıştırıldı.

### 1. TGP referans fiyatları

::: ornek
**Girdi.** A bölgesinde Nisan'ın 30 günü ile Mayıs'ın ilk 7 günü, toplam 37 günlük fiyat. Fiyat toplamı 98.56.

1. Index: $98.56 / 37 =$ **2.6638**.
2. En düşük yedi fiyat: 2.55, 2.57, 2.57, 2.58, 2.58, 2.59, 2.60. Buy: **2.5771**.
3. En yüksek yedi fiyat: 2.74, 2.74, 2.75, 2.75, 2.76, 2.78, 2.80. Sell: **2.7600**.
4. B bölgesi: Index 2.95, Buy 2.71, Sell 3.30. Ağırlıklar 60/40.
5. $AP = 0.6 \times 2.6638 + 0.4 \times 2.95 =$ **2.7783**.
6. $LP = 0.6 \times 2.5771 + 0.4 \times 2.71 =$ **2.6303**.
7. $HP = 0.6 \times 2.7600 + 0.4 \times 3.30 =$ **2.9760**.
:::

### 2. TGP aylık kademe

::: ornek
**Girdi.** Scheduled 1,500,000 Dth. Dengesizlik 180,000 Dth, yani %12. Bir kademe genişliği $0.05 \times 1{,}500{,}000 = 75{,}000$ Dth.

**Short taraf.** Boru hattına ödeme yapar.

| Dilim | Miktar (Dth) | Çarpan | Fiyat (dolar/Dth) | Tutar (dolar) |
|---|---:|---:|---:|---:|
| 0 ile %5 | 75,000 | 1.00 | 2.9760 | 223,200.00 |
| %5 ile %10 | 75,000 | 1.15 | 3.4224 | 256,680.00 |
| %10 ile %12 | 30,000 | 1.30 | 3.8688 | 116,064.00 |
| Toplam | 180,000 | | 3.3108 | **595,944.00** |

**Long taraf.** Boru hattından ödeme alır.

| Dilim | Miktar (Dth) | Çarpan | Fiyat (dolar/Dth) | Tutar (dolar) |
|---|---:|---:|---:|---:|
| 0 ile %5 | 75,000 | 1.00 | 2.6303 | 197,271.43 |
| %5 ile %10 | 75,000 | 0.85 | 2.2357 | 167,680.71 |
| %10 ile %12 | 30,000 | 0.70 | 1.8412 | 55,236.00 |
| Toplam | 180,000 | | 2.3344 | **420,188.14** |

**Fark.** Aynı hacim AP'den 500,088.65 dolar ederdi. Short 95,855.35 dolar fazla öder, Dth başına AP'nin 0.5325 üstünde. Long 79,900.51 dolar eksik alır, Dth başına AP'nin 0.4439 altında.

**Transportation Component, Zone 6.**

1. Yakıt: $2.7783 \times 0.0395 / 0.9605 = 0.1143$.
2. Toplam oran: $0.2073 + 0.0422 + 0.1143 = 0.3638$ dolar/Dth.
3. Tutar: $0.3638 \times 180{,}000 =$ **65,475.85** dolar. Bu tutar yuvarlanmamış oranla hesaplandı.

**Nihai nakit.** Short 661,419.85 dolar öder, Dth başına 3.6746. Long 485,664.00 dolar alır, Dth başına 2.6981.

**Küçük dengesizlik.** 1,900 Dth, 2,000 Dth eşiğinin altındadır. Bütün miktar AP'den geçer: **5,278.71** dolar.
:::

### 3. TGP günlük ücret

::: ornek
**Bölge.** LMS-MA noktaları −70,000 Dth, LMS-PA noktaları −32,000 Dth. Planlanan 1,200,000 ve 500,000 Dth. $R = -102{,}000 / 1{,}700{,}000 = -6.00\%$. Eşik aşıldı.

**Taraf.** Scheduled 100,000 Dth, günlük dengesizlik 26,000 Dth, bölgeyle aynı yönde.

1. Birinci eşik: $\max(10{,}000,\ 1{,}000) = 10{,}000$ Dth. Birinci bant tavanı 20,000 Dth.
2. $q_1 = 20{,}000 - 10{,}000 = 10{,}000$ Dth, $2\pi = 0.6722$ dolar/Dth: 6,722.00 dolar.
3. $q_2 = 26{,}000 - 20{,}000 = 6{,}000$ Dth, $4\pi = 1.3444$ dolar/Dth: 8,066.40 dolar.
4. Toplam **14,788.40** dolar.

**Küçük nokta.** 1,000 Dth tabanı küçük programlarda şekli değiştirir.

| $s$ (Dth) | $d$ (Dth) | $q_1$ | $q_2$ | Ücret (dolar) |
|---:|---:|---:|---:|---:|
| 8,000 | 1,800 | 600 | 200 | 672.20 |
| 5,000 | 1,800 | 0 | 800 | 1,075.52 |

İkinci satırda birinci bant kaybolur. %10 ve %20 sınırlarının ikisi de 1,000 Dth'e eşit ya da altındadır.
:::

### 4. SNG: yön testinin değeri

::: ornek
**Endeks.** NGI haftalık 2.70, 2.75, 2.85, 2.85, 2.90 ve Inside F.E.R.C. 2.55, 3.00. Index **2.80**, High **3.00**, Low **2.55**.

**Girdi.** Taban 1,000,000 Dth, dengesizlik 60,000 Dth, yani %6. Net sistem dengesizliği bant dışında.

| Durum | Hesap | Tutar (dolar) |
|---|---|---:|
| Short, majority | 50,000 × 3.00 + 10,000 × 3.45 | **184,500.00** |
| Short, minority | 60,000 × 2.80 | **168,000.00** |
| Long, majority | 50,000 × 2.55 + 10,000 × 2.1675 | **149,175.00** |
| Long, minority | 60,000 × 2.80 | **168,000.00** |

Yön testi short taraf için 16,500.00, long taraf için 18,825.00 dolar eder. Net sistem bandın içindeyse dört satır da 168,000.00 dolar olur.
:::

### 5. EPNG: üç ayda erime

::: ornek
**Girdi.** Scheduled her ay 1,000,000 Dth varsayıldı. Month 1 dengesizliği 80,000 Dth, borç boru hattına. Shipper hiç payback yapmıyor. Doğum ayı endeksi $p_1 = 2.50$. Üç cash-out adımının endeksi 2.90, 3.10 ve 2.70.

| Adım | Eşik | Eşik miktarı | Paraya dönen (Dth) | Fiyat | Tutar (dolar) | Taşınan (Dth) |
|---|---:|---:|---:|---:|---:|---:|
| Month 1 | %5 | 50,000 | 30,000 | 2.90 × 1.10 = 3.19 | **95,700.00** | 50,000 |
| Month 2 | %3 | 30,000 | 20,000 | 3.10 | 62,000.00 | 30,000 |
| Month 3 | %0 | 0 | 30,000 | 2.70 | 81,000.00 | 0 |
| Toplam | | | 80,000 | 2.984 | 238,700.00 | |

Dengesizlik %2'nin üstünde olduğu için her adımda iki endeksin yükseği geçer. Month 1'de dengesizlik %8'dir, yani %5'i aşan 30,000 Dth %110 kademesine düşer. Hepsi $p_1$'den kapansaydı 200,000.00 dolar ederdi. Fark 38,700.00 dolardır. Shipper bu yükü payback ile azaltabilir. Boru hattı shipper'a borçlu olsaydı ilk adım 30,000 × 2.50 × 0.90 = 67,500.00 dolar yazardı.
:::

### 6. Aynı pozisyon, üç tarife

::: ornek
**Girdi.** Taban 1,000,000 Dth, %6 short, yani 60,000 Dth. High ya da HP 3.00, Index 2.80. EPNG için $p_1 = 2.80$, $p_2 = 3.00$. Tutarlar Transportation Component hariçtir.

| Boru hattı | Sonuç | Nakit (dolar) | Taşınan (Dth) |
|---|---|---:|---:|
| TGP | İlk 50,000 HP, kalan 10,000 %115 | 184,500.00 | 0 |
| SNG, majority | Aynı dilimler | 184,500.00 | 0 |
| SNG, minority ya da band içi | Tamamı Index | 168,000.00 | 0 |
| EPNG | Yalnız eşik üstü 10,000 Dth, 3.00'ün %110'undan | 33,000.00 | 50,000 |

Aynı short pozisyon, tarifeye göre ay sonunda çok farklı nakit çıkarır.
:::

::: dikkat
**Negatif, tarafın zararı demek değildir.** Etiket yönü söyler. LMS-MA'da negatif, teslimatın planı aşmasıdır. LMS-PA'da negatif, alımın planın altında kalmasıdır (§7(c)). İkisinde de taraf boru hattından gaz satın alır.

**%150 bütün hacme uygulanmaz.** Çarpan yalnız kendi dilimine gider. Örneğin %22'lik short 1,216,440.00 dolar eder, ortalama 3.6862. Bütün hacmi 4.4640'tan yazarsan 1,473,120.00 dolar çıkar, yani 256,680.00 dolar fazla.

**Yüzde tabanı aynı değildir.** TGP ve EPNG planlanan miktarı kullanır. SNG fiili alım ve teslimin düşüğünü kullanır. Bir tarifenin çizelgesini başka birine taşırsan kademe kayar.

**Miktar ve kademe farklı veriden gelebilir.** TGP cash-out'u fiili dengesizlik üstünden yapar. Ama kademe yüzdesi, Operational Data ile fiili dengesizlikten küçük olanından gelir (§7(c)(ii), §7(d)). 180,000 Dth fiili, 140,000 Dth operasyonel ise yüzde %12 değil, %9.33 sayılır.

**Ay bitince fiyat belli değildir.** TGP penceresi sonraki ayın yedinci gününe kadar sürer. Son takas tarihi on yedinci iş günüdür. Yani takas son tarihine geldiğinde HP ve LP'yi hesaplayacak fiyatlar yayımlanmış olur. Bu çıkarımdır.

**Transportation Component iki yönlüdür.** Fazla çeken öder, ama eksik çekene boru hattı öder (§7(c)(iii)). Kaba bir hesap bunu ceza sayarsa long tarafın nakdini 65,475.85 dolar eksik yazar.

**Boru hattı kusuru ve mücbir sebep.** Article XII olayları ya da taşıyıcının eyleminden doğan dengesizlik, yüzde hesabına girmez (§7(e)). Ayın son yedi gününde sadece TGP'nin teslim edememesinden doğan bir kısım, aylık dengesizliğin %40'ını aşıyorsa dengesizlik sonraki aya devreder (§7(c)(i)).
:::

## Veride nerede görürsün

::: veri
**TGP.** Market Area AP, LP ve HP'yi Interactive Website'ta yayımlar (LMS-MA §7(c)(iv)). Girdisi olan NGI günlük fiyatı ücretlidir. Sekiz bölgenin net pozisyonu aynı sitede sürekli bir bildirimdir (§7(a)(ii)). Taraflar dengesizliklerini takas için orada ilan eder (§7(b)(ii)). Operational Data, üretim gününden sonraki ilk tam iş günü en geç 11:00 Central'da hazır olur (§7(d)).

**Fatura.** Dengesizlik dökümü (imbalance statement) faturayla ya da ondan önce gelir. Fatura üretim ayını izleyen 9. iş gününe kadar kesilir (Art. VII §1, NAESB 3.3.14). Taraf bazlı rakamlar bu özel belgelerdedir.

**Yıllık rapor.** TGP, 1 Eylül'den 31 Ağustos'a giden dönem için Cashout Report'u en geç kasım sonunda FERC'e dosyalar. Rapor Item 1-4'ün aylık dökümünü ve shipper bazlı aylık dengesizlikleri içerir (§7(g)(iv)).

**SNG.** Shipper isterse Net Monthly Imbalance'ı ya da yalnız short veya long bilgisini sitede ilan eder. İlan, ayın bitiminden sonraki dokuzuncu iş gününden ya da talep tarihinden sonra gelenine kadar yapılır (§14.1(f)).

**EPNG.** Nihai Cash Out Index Prices, önceki iş ayı için her ayın 15. gününe kadar EBB'de (elektronik bülten) yayımlanır (§10.3(c)(vi)).

**Eksik.** Bu ders için gerçek bir ayın cash-out fiyat ilanı okunamadı. Örneklerdeki fiyatlar bu yüzden temsilîdir.
:::
