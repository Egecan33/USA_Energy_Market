---
id: ofo-cezalari
track: gaz
title: "OFO, kritik gün ve cezanın gittiği yer"
minutes: 20
status: dogrulandi
as_of: 2026-12-28
labs: []
sources:
  - title: "18 CFR 284.12, Standards for pipeline business operations and communications (2025 baskısı)"
    url: "https://www.govinfo.gov/content/pkg/CFR-2025-title18-vol1/pdf/CFR-2025-title18-vol1-sec284-12.pdf"
    section: "§284.12(b)(2)(iii), (iv), (v)"
  - title: "FERC Order 637, 65 FR 10156 (2000)"
    url: "https://www.govinfo.gov/link/fr/65/10156?link-type=pdf"
    section: "Dipnot 189, ceza kredisi gerekçesi"
  - title: "Tennessee Gas Pipeline FERC tarifesi (Art. X sayfaları 357, 359-361 2016-04-01'den, sayfa 358 2011-11-10'dan, Art. XXXV 2025-05-01'den, LMS-MA sayfa 253 2025-10-01'den geçerli)"
    url: "https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf"
    section: "GT&C Art. X §2 ile §5; Art. XXXV; LMS-MA §7(a), §7(g), §8; Rate Schedule FS §3.4(b)"
  - title: "Southern Natural Gas FERC tarifesi (Section 41 ve 17 sürümleri 2018-12-01'den, Section 14 2019-09-01'den geçerli)"
    url: "https://pipeline2.kindermorgan.com/Documents/PDFView.aspx?code=SNG&fname=SNG_EntireTariff.pdf"
    section: "GT&C §41.2, §41.3; §17.1; §14.2(b), (c)"
  - title: "Colorado Interstate Gas FERC tarifesi"
    url: "https://pipeline2.kindermorgan.com/Documents/PDFView.aspx?code=CIG&fname=CIG_EntireTariff.pdf"
    section: "Statement of Rates §1.1, TF-1 Daily Unauthorized Overrun Rate (2022-04-01'den geçerli); GT&C §15.1 (2026-02-25)"
  - title: "El Paso Natural Gas FERC tarifesi"
    url: "https://pipeline2.kindermorgan.com/Documents/PDFView.aspx?code=EPNG&fname=EPNG_EntireTariff.pdf"
    section: "Statement of Rates; GT&C §1.10A, §11.1 (2023-08-01'den geçerli), §14.1, §14.2 (2012-09-18)"
  - title: "FERC Order 587-AB, 91 FR 31651 (2026-05-28)"
    url: "https://www.govinfo.gov/content/pkg/FR-2026-05-28/pdf/2026-10600.pdf"
    section: "¶17, ¶22; WGQ 5.3.74"
  - title: "FERC, Combined Notice of Filings, 2026-24645 (2026-12-04)"
    url: "https://www.federalregister.gov/documents/2026/12/04/2026-24645/combined-notice-of-filings"
    section: "RP27-212-000, TGP Cashout Report 2025-2026"
  - title: "PJM Manual 11, Rev. 138 (2026-12-01'den geçerli)"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf"
    section: "§2.3.4"
  - title: "PJM IMM, Winter Storm Fern Analysis (2026-04-08)"
    url: "https://www.pjm.com/-/media/DotCom/committees-groups/committees/mic/2026/20260408/20260408-item-09---winter-storm-fern-analysis---imm.pdf"
    section: "Gaz fiyatı ve DA LMP özeti"
  - title: "EIA Henry Hub günlük spot fiyatı (2026-12-28'de okundu)"
    url: "https://www.eia.gov/dnav/ng/hist/rngwhhdD.htm"
    section: "2026-01-23 satırı"
quiz:
  - q: "TGP Critical Day Two ilan etti. Bildirim en dar toleransı kullanıyor. Scheduled 40.000 Dth, alınan 44.000 Dth, Regional Spot Price 12,00 USD/Dth. Ceza kaç USD?"
    choices: ["32.000", "38.400", "70.400", "88.000"]
    answer: 2
    why: "Tolerans max(0,02 × 40.000; 500) = 800 Dth. Sapma 4.000 − 800 = 3.200 Dth. Birim ceza 10 + 12 = 22 USD/Dth. 3.200 × 22 = 70.400 USD. 88.000 toleransı unutur. 38.400 yalnız spot kısmını, 32.000 yalnız ek bedeli alır."
  - q: "SNG Level 1 OFO'da küçük bir shipper'ın hakkı 5.000 Dth/gün, aldığı miktar 5.700 Dth. Elektronik ölçüm var. Ceza kaç USD?"
    choices: ["1.000", "2.000", "4.500", "7.000"]
    answer: 1
    why: "Tarife iki eşiği birden aşmayı ister: %105 ve 500 Dth/gün. Eşikler 5.250 ve 5.500 Dth'dir, büyük olan geçerlidir. Sapma 5.700 − 5.500 = 200 Dth, ceza 200 × 10 = 2.000 USD. 4.500 yalnız %105'i kullanır. 1.000, elektronik ölçüm olmayan noktaların 5 USD oranıdır. Küçük shipper için asıl sınır 500 Dth'dir."
  - q: "TGP'de Critical Day One cezası 112.000 USD tutuyor: 8.000 Dth, spot 9,00. Paranın ne kadarı Art. XXXV kredi havuzuna gider?"
    choices: ["Tamamı, 112.000 USD", "72.000 USD, kalanı boru hattında kalır", "40.000 USD, spot kısmı olan 72.000 USD cash-out mekanizmasına gider", "Hiçbiri, ceza boru hattının geliridir"]
    answer: 2
    why: "Spota bağlı kısım maliyet karşılığı sayılır ve Net Cashout Balance hesabına yazılır: 8.000 × 9 = 72.000 USD. Kalan ek bedel kredi havuzuna gider: 8.000 × 5 = 40.000 USD. Boru hattı net ceza gelirini tutamaz, 18 CFR 284.12(b)(2)(v) bunu yasaklar."
  - q: "Spot 100 USD/MMBtu'dur. TGP Balancing Alert 115, SNG Level 3 225 USD/Dth tutar. Bu fark neyi gösterir?"
    choices: ["İkisi de spotun aynı katıdır", "Sabit ek bedel spot yükseldikçe göreli olarak erir, spot çarpanı ise ölçeklenir", "TGP cezası tarife dışıdır", "SNG cezası yalnız Henry Hub'a bağlıdır"]
    answer: 1
    why: "TGP'nin 15 USD'si spotun %15'i kalır, oran 1,15'tir. SNG Level 3 spotu iki kez sayar, oran 2,25'tir. Spot 9,00 iken aynı oranlar 2,67 ve 4,78'dir. Uyum kararı bu yüzden santralin hangi boru hattında olduğuna bağlı olabilir."
  - q: "TGP'nin Annual Cashout Period sonunda Net Cashout Balance +3.200.000 USD çıkıyor. Ne olur?"
    choices: ["Non-Offending taraflara iade edilir", "Boru hattı gelir yazar", "Faiziyle sonraki döneme devreder", "Ceza ödeyenlere geri ödenir"]
    answer: 2
    why: "İade eşiği 4 milyon USD'dir. LMS-MA §7(g)(iii)(A) yalnız bunun üstündeki pozitif bakiyeyi Non-Offending taraflara dağıtır. Negatif bakiye ya da 4 milyon USD veya daha az pozitif bakiye, §7(g)(iii)(B) gereği faiziyle sonraki döneme taşınır."
---

Operational flow order (OFO), interstate boru hattının taşıma müşterisine verdiği bağlayıcı işletme emridir. Standart tanım, emrin sistem bütünlüğünü ya da firm hizmeti tehdit eden koşulları gidermek için çıktığını söyler. Normal günde shipper dengesizliğini çoğu tarifede ay sonuna taşır. OFO gününde bu rahatlık biter, sapma aynı gün ve Dth başına cezalanır. Ceza çoğu tarifede spot fiyata bağlıdır, bu yüzden en pahalı günde en ağır halini alır. Gaz santrali için bu rakam yakıt maliyetinin bir parçasıdır. Bu ders cezayı tarife formülüyle hesaplar, boru hatlarını karşılaştırır ve toplanan paranın kime döndüğünü izler.

## Nasıl çalışır

**Federal çerçeve.** FERC kuralı üç şey ister. Boru hattı OFO sayısını ve zararını azaltmak için makul her adımı atar. OFO'nun başlama ve bitiş ölçütlerini tarifesine açıkça yazar (18 CFR 284.12(b)(2)(iv)). Ceza da ancak güvenilir hizmeti korumaya yetecek ölçüde olabilir: "only to the extent necessary to prevent the impairment of reliable service" (§284.12(b)(2)(v)). Aynı madde net ceza gelirini boru hattına bırakmaz: "Pipelines may not retain net penalty revenues, but must credit them to shippers". Order 637 bunun gerekçesini yazar: kredi, OFO'yu gelir için kullanma teşvikini sınırlar. Rakamları ve basamakları ise federal kural koymaz. Her boru hattı kendi tarifesinde yazar.

**Emri kim alır.** TGP tarifesi OFO'yu shipper'lara, onların acentelerine, point operator'lara ve balancing agreement sahiplerine verir. Emir mümkün olduğunca yerel olmalıdır. Önce sorunu yaratanlara ve sorunlu bölgede taşıyanlara, sonra düzeltmeye yardım edebilecek bölgedekilere gider (Art. X §2.2).

**TGP basamakları.** Tarife adımları hafiften ağıra dizer.

| Adım | Ne zaman | Bildirim süresi | Ne isteyebilir | Uymama bedeli |
|---|---|---:|---|---:|
| Action Alert | Hava olayı, bilinen arıza, süren sorun | En az 27 saat | Giriş artır veya azalt, depodan çek, nomination'ı toleransa getir | 0,2198 USD/Dth |
| Critical Day One | Tahsise uyulmaması, operasyonel depo %10 altı veya %90 üstü, line pack (hat içi stok) kaybı | 22:00 CCT'ye kadar, ertesi gaz günü 09:00 CCT'de etkili | Toleransa gel, düz saatlik akış | 5 USD + S |
| Critical Day Two | Bu koşullardan iki veya fazlası ya da Critical Day One'ın yetmemesi | Aynı | Aynı | 10 USD + S |
| Balancing Alert | Önceki adımlar yetmedi ya da sistem bütünlüğü daha ağır tehdit altında | En az 8 saat | Akış planlananla eşit, nokta kısıtı, düz saatlik akış | 15 USD + S |

Critical Day'de bildirim için son an 22:00 CCT'dir, etki 09:00 CCT'de başlar. Bu 11 saat eder.

**SNG basamakları.** SNG her gaz günü 13:00 CCT'ye kadar durumu yayımlar: Normal, Level 1, Level 2, Level 3. Dört günlük görünümü de yazar. Level 1 tehdidi, Level 2 yakın tehdidi, Level 3 gerçekleşmiş olayı ifade eder. Bildirim gaz günü başlangıcından en az 24, 20 ve 4 saat öncedir. Emir kaldırılana kadar sürer (§41.2).

**Uymak zorunlu, ama istisnalar var.** TGP'de shipper, uymanın fiziksel kontrolü dışında olduğunu, üçüncü taraf sistemin, başkasıyla yaptığı bir sözleşmenin ya da mücbir sebebin engellediğini gösterirse muaf olur (Art. X §3.3, §4.5, §5.3). Ceza üç durumda da doğmaz: ceza yalnızca emre uyduğu için oluşmuşsa, uymaması sisteme yarar sağladıysa ya da hacim karşıt dengesizlikle takas edilmiş ve bunun sisteme yararı gösterilmişse (Art. X §4.6). Takas kuralı Balancing Alert maddesinde yoktur. O maddenin kendi kolaylığı vardır: elektronik akış ölçümü olmayan noktada 15 USD ilk gün alınmaz (§5.4).

**Ceza ödemek izin almak değildir.** SNG açıkça yazar: ödeme "shall not, under any circumstances, be considered as giving SHIPPER the right to take Unauthorized Overrun Gas" (§41.2(d)). TGP de uyulmazsa tek taraflı adım atabilir, buna firm hizmetin kesilmesi dahildir (Art. X §3.6, §5.6).

**Elektrik tarafı.** OFO, elektrik piyasasında fiyat değildir, fiziksel kısıttır. PJM Manual 11 §2.3.4, satıcının "operational flow orders" gibi fiziksel limitleri exception (istisna) talebiyle yansıtmasına izin verir. PJM ve IMM bunu inceler, onayı PJM verir.

**Tarih notu.**

| Tarih | Olay |
|---|---|
| 2016-04-01 | TGP Art. X'teki bugünkü ceza sayfaları yürürlükte (§3.4, §4.6, §5.4) |
| 2025-05-01 | TGP Art. XXXV sayfasının bugünkü sürümü yürürlükte |
| 2025-08-01 | NAESB WGQ 4.0 uyumu (Order 587-AA) |
| 2026-01-20 ile 01-30 | Winter Storm Fern. Henry Hub spot 2026-01-23'te 30,72. Kuzeydoğu hub'ları 01-27'de 100 USD/MMBtu üstü |
| 2026-05-28 | Order 587-AB yayımlandı. Yeni WGQ 5.3.74 kritik duyurulara coğrafi bilgi ekliyor |
| 2027-01-01 | Order 587-AB uyumu zorunlu. Henüz uygulanmıyor |

## Hesap

Hesap üç soruya cevap verir: sapma kaç Dth, Dth başına kaç USD, para nereye gider.

**1. Sapma.** Ceza tüm farka değil, yalnız toleransın dışındaki kısma işler. TGP Critical Day için bant şudur:

::: formul
$$Tol_{TGP} \ge \max(0.02 \cdot Sch,\ 500), \qquad Dev_{TGP} = \max\big(\lvert Q - Sch \rvert - Tol_{TGP},\ 0\big)$$
:::

SNG yalnız fazla çekişi ölçer. Miktar iki eşiği birden aşmalıdır, yani eşik büyük olandır:

::: formul
$$Dev_{SNG} = \max\Big(Q - \max\big(m \cdot E,\ E + b\big),\ 0\Big), \qquad (m, b) = \begin{cases}(1.05,\ 500) & \text{Level 1} \\ (1.02,\ 200) & \text{Level 2, 3}\end{cases}$$
:::

**2. Ceza.**

::: formul
$$C_{TGP} = Dev \cdot (a + S), \qquad a = 5,\ 10,\ 15 \text{ USD/Dth}$$

$$C_{SNG} = Dev \cdot \begin{cases} 10 & \text{Level 1} \\ 15 + S & \text{Level 2} \\ 25 + 2S & \text{Level 3} \end{cases}$$
:::

Action Alert'te spot yoktur: $C = Dev \cdot 0.2198$.

**3. Paranın bölünmesi.** TGP'de ceza iki parçadır. Spot kısmı maliyet karşılığı sayılır ve cash-out mekanizmasına yazılır. Ek bedel kredi havuzuna gider.

::: formul
$$C_{TGP} = \underbrace{Dev \cdot a}_{\text{kredi havuzu}} + \underbrace{Dev \cdot S}_{\text{cash-out mekanizması}}$$

$$Credit_i = Pool \cdot \frac{\sum_m v_{i,m}(1 - x_{i,m})}{\sum_j \sum_m v_{j,m}(1 - x_{j,m})}$$

$$NCB = \sum_{n=1}^{6} Item_n$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $Sch$ | Scheduled quantity, planlanan miktar | Dth/gün | TGP Art. X §4.4 |
| $Q$ | Gerçekleşen alış veya teslim | Dth/gün | TGP Art. X §4.4 |
| $Tol$ | Bildirimdeki tolerans. %2 veya 500 Dth'nin büyüğü, tabandır, daha geniş olabilir | Dth/gün | TGP Art. X §4.4 |
| $Dev$ | Tolerans dışı sapma, ceza tabanı | Dth | TGP Art. X §4.6 |
| $a$ | Sabit ek bedel: Critical Day One 5, Two 10, Balancing Alert 15 | USD/Dth | TGP Art. X §4.6, §5.4 |
| $S$ | TGP'de Regional Daily Spot Price: o gün ve bölge için NGI'de yayımlanan en yüksek spot. SNG'de Highest Regional Daily Price: üç NGI noktasının en yükseği | USD/Dth | TGP Art. X §4.6; SNG §41.2(d) |
| $E$ | Daily Entitlement ya da noktaya tahsis edilen miktar | Dth/gün | SNG §41.2(d) |
| $m$, $b$ | Yüzde ve miktar eşiği | oran, Dth/gün | SNG §41.2(d) |
| $Pool$ | Art. X ve Art. XXXV'in saydığı diğer tarife maddelerinden yıllık ceza geliri, eksi spot kısmı ve maliyetler, artı faiz | USD | TGP Art. XXXV |
| $v_{i,m}$ | $i$ tarafının $m$ ayındaki scheduled hacmi | Dth | TGP Art. XXXV |
| $x_{i,m}$ | $i$ o ay ceza aldıysa 1, almadıysa 0 | 0 veya 1 | TGP Art. XXXV |
| $Item_n$ | Net Cashout Balance'ın altı kalemi | USD | TGP LMS-MA §7(g)(i) |

**Net Cashout Balance'ın kalemleri.** Dönem 1 Eylül ile 31 Ağustos arasıdır. Item 1 net cash-out faaliyetidir, ceza kademesi gelirini ve günlük dengesizlik ücretlerini içerir. Item 2 operasyonel alım satımdır. Item 3 interruptible depolama gelirleridir. Item 4 üçüncü taraf depolama maliyetidir, en çok 1 milyon USD. Item 5 önceki yılın bakiyesidir. Item 6 yıl sonu dengeleme kaydıdır. Art. XXXV cezanın spot kısmını §7(g)(i) hesabına yazar, hangi kaleme gireceğini söylemez. Pozitif bakiye 4 milyon USD'nin üstündeyse faiziyle Non-Offending taraflara commodity hacimlerine göre iade edilir. Negatif bakiye ya da 4 milyon USD veya altı pozitif bakiye sonraki yıla geçer (§7(g)(iii)). Non-Offending, dönemin bir ayında dengesizliği %0 ile %5 ya da 1.000 Dth içinde kalan taraftır.

**Boru hatları nasıl ayrılır.**

| Boru hattı | Stres adımı | Bedel | Tolerans | Kredi |
|---|---|---|---|---|
| TGP | Action Alert; Critical Day 1, 2; Balancing Alert | 0,2198; 5 + S; 10 + S; 15 + S | Critical Day: %2 veya 500 Dth tabanı. Balancing Alert: sıfır olabilir | Ek bedel havuza, spot cash-out'a |
| SNG | OFO Level 1, 2, 3 (§41.2) | 10; 15 + S; 25 + 2S. Elektronik ölçüm yoksa 5 | %105 ve 500 Dth; %102 ve 200 Dth | Maliyet düşülünce Storage Cost Reconciliation hesabına (§14.2(b)) |
| SNG | Scheduling penalty (§41.3) | Noktada kısıt da varsa 15 USD/Dth | %4, bildirilen yönde | Aynı hesaba |
| CIG | Critical Condition, daily unauthorized overrun | 5 kat aylık Spot Index Price | 2.500 Dth veya MDQ'nun (maximum daily quantity, günlük azami sözleşme miktarı) %5'inin büyüğü | Maliyeti aşan firm overrun geliri bütün firm shipper'lara, rezervasyon gelirine göre (§15.1) |
| EPNG | SOC ve COC Daily Imbalance Charge | Critical Condition Rate'in 1,5, 2 veya 2,5 katı | SOC eşiği %4 ile %10 veya 2.000 Dth. Non-Emergency COC: tüm dengesizlik | Suçsuz shipper'lara, pro rata. Bazı durumlarda önce bir tutar boru hattında kalır |

SNG'nin hesabı, depo gazının kazanç ve kaybını da toplar. Bakiye Ekim sonunda 500.000 USD'yi aşarsa SNG bunu sonraki takvim yılı için Dth başına daha düşük ya da daha yüksek bir orana çevirir (§14.2(c)). Yani SNG'de kredi, ceza ödeyenler dahil her taşıma müşterisine oran üzerinden ulaşır. SNG ayrıca bir ay için §41.2, §41.3 ve §41.4 toplamlarından yalnız en büyüğünü alır (§17.1). CIG krediyi, Eylül'de biten yılın ardından gelen Ocak faturasına kadar öder.

EPNG'de Critical Condition Rate, Daily Mid-Point Spot Price ile Monthly System Cash Out Index Price'ın yüksek olanıdır (§1.10A). Kat, miktar kademesi ile yüzde kademesinin düşüğüne göre seçilir (Statement of Rates). Shipper tek ceza öder, en yükseğini (§14.1). 200 USD altı tutar faturalanmaz. Emergency COC'de ilk gün yalnız %3 veya 2.000 Dth'nin büyüğünü aşan kısım ücretlenir, sonraki günler tüm dengesizlik ücretlenir (§11.1(b)(viii)). EPNG krediyi rezervasyon ve kullanım gelirine göre dağıtır, o ay ceza alan shipper o ayın kredisini alamaz (§14.2(a)). Kredi takvim yılı için en geç Mart faturasında gelir.

**Dth başına ceza, spot fiyata göre.** Hesaplanmıştır. 30,72 satırı Henry Hub'ın 2026-01-23 değeridir. 100 satırı PJM IMM'nin kuzeydoğu hub'ları için verdiği eşiktir. Gerçek $S$ boru hattının kendi NGI noktasından gelir, yani bu satırlar yalnız ölçek verir.

| Spot, USD/MMBtu | TGP CD1 | TGP CD2 | TGP Balancing Alert | SNG L1 | SNG L2 | SNG L3 | CIG 5 kat |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 9,00 | 14,00 | 19,00 | 24,00 | 10,00 | 24,00 | 43,00 | 45,00 |
| 30,72 | 35,72 | 40,72 | 45,72 | 10,00 | 45,72 | 86,44 | 153,60 |
| 100,00 | 105,00 | 110,00 | 115,00 | 10,00 | 115,00 | 225,00 | 500,00 |

CIG sütunu, aylık indeksin bu spota eşit olduğunu varsayar. Oysa CIG aylık indeks kullanır, TGP ve SNG günlük fiyat kullanır.

::: dikkat
**Sabit ek bedel erir.** Spot 9,00 iken TGP Balancing Alert spotun 2,67 katıdır, spot 100'de 1,15 katı olur. SNG Level 3 aynı iki noktada 4,78 ve 2,25 kattır. Level 1'in 10 USD'si spot 100'de spotun onda biridir. Yani kıtlıkta ceza dengesizlik fiyatı gibi değil, boru hattına göre değişen bir duvar gibi davranır. Bu bir çıkarımdır, tarifede yazmaz.

**$S$ Henry Hub değildir.** TGP'de o gün ve bölge için NGI'deki en yüksek spot, SNG'de üç noktanın en yükseğidir. Hub ortalamasıyla hesaplarsan cezayı eksik bulursun.

**Ucuz alert, pahalı depo.** Action Alert 0,2198 USD/Dth görünür. Ama aynı alert altında FS depo müşterisi, asgari bakiyenin altına izinsiz çekişte 25 USD/Dth öder (Rate Schedule FS §3.4(b)).

**Ceza dengesizliği silmeyebilir.** SNG cezayı "in addition to the charges applicable under the respective rate schedules" diye yazar. TGP de Storage Swing Option kullanan balancing party'yi Critical Day bildiriminden ve cezasından muaf saymaz (LMS-MA §8). Aynı Dth'nin ayrıca aylık cash-out görüp görmediğini okunan maddeler açıkça çözmüyor. Tahmin yerine boru hattının faturasına bak.
:::

## Örnek

::: ornek
Örnektir. Hacimler, spot fiyatlar, kredi ve bakiye rakamları temsilidir. Tarife oranları gerçektir. Hesaplar kodla çalıştırıldı.

**Durum.** Bir santral TGP'de 100.000 Dth planladı, 110.000 Dth aldı. Spot 9,00 USD/Dth. Fark 10.000 Dth'dir.

**Adım 1: tolerans.** Critical Day One bildirimi en dar toleransı kullanıyor.

$$Tol = \max(0.02 \times 100{,}000,\ 500) = 2{,}000$$

Bant 98.000 ile 102.000 Dth arasıdır. Sapma $10{,}000 - 2{,}000 = 8{,}000$ Dth'dir.

**Adım 2: ceza.**

$$C = 8{,}000 \times (5 + 9) = 112{,}000$$

Ceza 112.000 USD'dir.

**Adım 3: aynı gün, TGP'nin diğer basamakları.** Action Alert'in aynı bandı kullandığı varsayıldı. Balancing Alert'te tolerans bildirimle belirlenir, bu yüzden iki durum gösterildi.

| Basamak | Sapma, Dth | Birim, USD/Dth | Ceza, USD |
|---|---:|---:|---:|
| Action Alert | 8.000 | 0,2198 | 1.758,40 |
| Critical Day One | 8.000 | 14,00 | 112.000 |
| Critical Day Two | 8.000 | 19,00 | 152.000 |
| Balancing Alert, aynı bant | 8.000 | 24,00 | 192.000 |
| Balancing Alert, sıfır tolerans | 10.000 | 24,00 | 240.000 |

**Adım 4: aynı miktar, SNG.** $E = 100{,}000$ Dth.

| Level | Eşik, Dth | Sapma, Dth | Birim, USD/Dth | Ceza, USD |
|---|---:|---:|---:|---:|
| 1 | max(105.000; 100.500) = 105.000 | 5.000 | 10,00 | 50.000 |
| 2 | max(102.000; 100.200) = 102.000 | 8.000 | 24,00 | 192.000 |
| 3 | 102.000 | 8.000 | 43,00 | 344.000 |

Elektronik ölçüm olmayan noktada Level 1 tutarı 5.000 × 5 = 25.000 USD'dir. Küçük shipper için yüzde eşiği değil 500 Dth eşiği bağlar: 5.000 Dth'lik hakta Level 1 eşiği 5.250 değil 5.500 Dth'dir.

**Adım 5: Critical Day One cezasının bölünmesi.** Ek bedel 8.000 × 5 = 40.000 USD. Spot kısmı 8.000 × 9 = 72.000 USD. Toplam 112.000 USD. 72.000 USD cash-out mekanizmasına gider. 40.000 USD kredi havuzuna girer.

**Adım 6: kredi.** Yıl boyunca havuzda yalnız bu 40.000 USD var, faiz ve maliyet yok. A, cezayı ocakta aldı. Metin, ceza alanın hacmini yalnız o ay için dışlar.

| Taraf | Yıllık hacim, Dth | Dışlanan, Dth | Sayılan, Dth | Pay | Kredi, USD |
|---|---:|---:|---:|---:|---:|
| A | 12.000.000 | 1.500.000 | 10.500.000 | %46,67 | 18.666,67 |
| B | 8.000.000 | 0 | 8.000.000 | %35,56 | 14.222,22 |
| C | 4.000.000 | 0 | 4.000.000 | %17,78 | 7.111,11 |
| Toplam | 24.000.000 | 1.500.000 | 22.500.000 | %100 | 40.000,00 |

A'nın net maliyeti 112.000 − 18.666,67 = 93.333,33 USD olur. Gerçekte havuz herkesin cezasını toplar. Örnek tek ceza ile mekanizmayı gösterir.

**Adım 7: yıl sonu bakiyesi.** Rakamlar USD'dir.

| Kalem | Tutar |
|---|---:|
| Item 1, net cash-out faaliyeti | 3.250.000 |
| Item 2, operasyonel işlemler | −420.000 |
| Item 3, interruptible depolama gelirleri | 180.000 |
| Item 4, üçüncü taraf depolama | −600.000 |
| Item 5, önceki yıl bakiyesi | 1.900.000 |
| Item 6, yıl sonu dengeleme kaydı | −110.000 |
| Net Cashout Balance | 4.200.000 |

Bakiye 4 milyon USD'yi aştı, faiz hariç 4.200.000 USD iade edilir. Non-Offending taraflar 9 ve 27 milyon Dth ise 1.050.000 ve 3.150.000 USD alır, Dth başına 0,1167 USD. Item 1 bir milyon USD düşük olsaydı bakiye 3.200.000 USD olurdu ve kimseye iade yapılmaz, sonraki yıla geçerdi.

**Adım 8: aynı açık, üç farklı gün.** Shipper 1.500.000 Dth'lik ayda bir gün 36.305 Dth fazla çekti. Bu ayın %2,42'sidir, ama 50.000 Dth'lik günlük planın %72,6'sıdır. AP ve HP, TGP'nin aylık ortalama ve yüksek cash-out fiyatıdır (LMS-MA §7(c)). Değerler temsilidir: AP 2,7783, HP 2,9760 USD/Dth. Kademeli cash-out dersi bunları türetir.

| Gün | Kural | Hesap | Bedel, USD |
|---|---|---|---:|
| Normal | Aylık %100 kademesi, AP üstü fark | 36.305 × (2,9760 − 2,7783) | 7.177,50 |
| Bölge ±%5 dışında, aynı yönde | LMS-MA §7(a) günlük ücret | 5.000 × 0,6722 + 26.305 × 1,3444 | 38.725,44 |
| Critical Day One, spot 9,00 | Art. X §4.6 | 35.305 × 14,00 | 494.270,00 |
| Critical Day One, spot 30,72 | Art. X §4.6 | 35.305 × 35,72 | 1.261.094,60 |
| Critical Day One, spot 100,00 | Art. X §4.6 | 35.305 × 105,00 | 3.707.025,00 |

İlk satırdaki fark ayrıca takas edilebilir, süre ay sonundan 17 iş günüdür. Critical Day One'da tolerans 1.000 Dth'dir. Spot 9,00 iken bedel normal günün 68,9 katı, spot 100'de 516,5 katıdır. Satırlar birbirine eklenmedi, çünkü ceza ile cash-out'un örtüşmesi açık kalıyor.

**Adım 9: santral gözüyle.** Isı oranı 7,0 MMBtu/MWh olsun. Ceza tek başına TGP Critical Day One spot 9,00'da 98 USD/MWh, Balancing Alert spot 100'de 805 USD/MWh, SNG Level 3 spot 100'de 1.575 USD/MWh eder. Ölçek için: PJM IMM'ye göre Fern'in 10 günlük RTO DA LMP ortalaması 362 USD/MWh idi. Bu bir dönem ortalamasıdır, tek gün değildir.
:::

## Veride nerede görürsün

::: veri
**Emir.** Her boru hattının sitesindeki critical notices bölümü. TGP, OFO'yu Interactive Website'ta yayımlar. Critical Day bildirimi şu alanları taşır: yayın tarihi ve saati, etki tarihi ve saati, Critical Day One veya Two, etkilenen alan, istenen işlem, beklenen süre (Art. X §4.3). SNG durum sütununu her gaz günü 13:00 CCT'ye kadar yayımlar (§41.2(b)). Ulusal bir OFO akışı bulunmadı. OFO sayısı gerekiyorsa her boru hattının duyuru arşivi taranmalıdır.

**2027-01-01'den sonra.** WGQ 5.3.74 kritik duyurulara coğrafi bilgi ekletir. Kural yenidir, henüz uygulanmıyor.

**Sistem pozisyonu.** TGP, LMS-MA §7(a) gereği sekiz bölgenin net pozisyonunu sitesinde sürekli gösterir.

**Spot.** $S$, NGI Daily Gas Price Index'ten gelir ve ücretlidir. Ücretsiz karşılaştırma için EIA'nın Henry Hub günlük serisi vardır, ama bu aynı fiyat değildir. Gerçek ceza için NGI'nin bölgesel satırı gerekir.

**Rapor.** TGP etkilenen tarafa ve FERC'e üç aylık OFO raporu verir (Art. X §2.1, §4.3). Cashout Report ise FERC'e her yıl Kasım sonuna kadar dosyalanır (LMS-MA §7(g)(iv)). Fern'i içeren 2025-09-01 ile 2026-08-31 döneminin raporu 2026-11-30'da dosyalandı (RP27-212-000). Rakamları burada okunmadı. Bu rapor dönem bakiyesini gösterir, tek shipper cezasını değil. Tek bir shipper'ın ceza tutarı için kamuya açık bir akış bulunmadı.

**Kapsam dışı.** California'daki dağıtım şirketi OFO kuralları (SoCalGas ve PG&E) bu derste yoktur.
:::
