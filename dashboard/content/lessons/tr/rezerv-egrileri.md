---
id: rezerv-egrileri
track: rezerv
title: "MISO, NYISO, SPP: rezerv talep eğrileri"
minutes: 25
status: dogrulandi
as_of: 2026-12-28
labs: []
sources:
  - title: "MISO Tariff Schedule 28, Demand Curves, 46.0.0 (yürürlük 2026-08-04)"
    url: "https://docs.misoenergy.org/miso12-legalcontent/Schedule_28_-_Demand_Curves_for_Operating_Reserve_and_Regulating_Reserve.pdf"
    section: "III ile VIII arası"
  - title: "FERC, 196 FERC ¶ 61,099, Docket ER26-2705-000 (2026-08-03)"
    url: "https://cdn.misoenergy.org/2026-08-03_196%20FERC%20%C2%B6%2061,099_Docket%20No.%20ER26-2705-000772634.pdf"
    section: "P 1"
  - title: "MISO başvurusu, Docket ER26-2705-000 (2026-06-01)"
    url: "https://cdn.misoenergy.org/2026-06-01%20Docket%20No.%20ER26-2705-000761282.pdf"
    section: "PDF s. 18, LOLP eğrisi"
  - title: "MISO BPM-002-r27: Energy and Operating Reserve Markets (yürürlük 2026-09-30)"
    url: "https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip"
    section: "4.2.4, 5.2, 5.2.1, 5.2.2, 5.2.2.1, 5.2.2.5, 5.2.3, 5.2.5.2, Attachment D 7.3.7"
  - title: "MISO BPM-005 Market Settlements, MS-OP-029-r61 (yürürlük 2026-11-11)"
    url: "https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip"
    section: "D.18 ile D.23 arası, D.34, D.35"
  - title: "Potomac Economics, 2025 State of the Market Report for MISO"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf"
    section: "s. 10, 30"
  - title: "Potomac Economics, MISO IMM Quarterly Report, Winter 2026"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/03/IMM-Quarterly-Report_Winter-2026-MSC.pdf"
    section: "s. 5"
  - title: "MISO ASM MCP dosyası, teslim 2026-10-30 (ex-post day-ahead)"
    url: "https://docs.misoenergy.org/marketreports/20261030_asm_expost_damcp.csv"
    section: "MCP Type, HE 1 ile HE 24, 2026-12-28'de okundu"
  - title: "MISO ASM MCP dosyası, teslim 2026-10-30 (real-time, final)"
    url: "https://docs.misoenergy.org/marketreports/20261030_asm_rtmcp_final.csv"
    section: "MCP Type, HE 1 ile HE 24, 2026-12-28'de okundu"
  - title: "NYISO Market Services Tariff, Rate Schedule 3 ve 4 (sayfa tarihi 2026-09-16)"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "2.21, 15.3.7, 15.4.4.3, 15.4.5.1, 15.4.6, 15.4.7, 21.4.1"
  - title: "NYISO başvuru mektubu, Uncertainty Reserves (2025-04-18)"
    url: "https://nyisoviewer.etariff.biz/viewerdoclibrary/Filing/Filing5304/Attachments/20250418_NYISOFlgLtr_UncrtntyRsrvs.pdf"
    section: "IV, s. 11"
  - title: "Potomac Economics, 2025 State of the Market Report for NYISO (2026-05)"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf"
    section: "PDF s. 21, 23, 85, 324"
  - title: "FERC, ISO-NE Capacity Performance Payment Rate kararı, Docket ER26-3047-000"
    url: "https://www.iso-ne.com/static-assets/documents/100038/er26-3047-000.pdf"
    section: "P 1, yürürlük 2026-09-01"
  - title: "SPP Integrated Marketplace Protocols, version 121 (2026-11-03)"
    url: "https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip"
    section: "4.1.5, 4.1.5.2, 4.1.5.3, 4.5.3.2, 8.2.5"
  - title: "SPP Integrated Marketplace Protocols, version 121a (2026-11-03, bekleyen metin işaretli)"
    url: "https://www.spp.org/Documents/78245/Integrated%20Marketplace%20Protocols%20121a.zip"
    section: "PDF s. 44, SCED dağıtım çözümü"
  - title: "SPP, RTO Expansion"
    url: "https://www.spp.org/western-services/rto-expansion/"
    section: "Batı genişlemesi, 2026-04-01"
  - title: "SPP Market Monitoring Unit, 2025 Annual State of the Market Report"
    url: "https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf"
    section: "PDF s. 107"
  - title: "Scott Harvey, Scarcity Pricing Background Discussion (2020-12-11)"
    url: "https://lmpmarketdesign.com/papers/ScarcityPricingBackgroundDiscussionHarvey-Presentation-Dec11_2020.pdf"
    section: "s. 4 ile 7 arası"
  - title: "SPP Markets Public Data Guide and Samples v36 (2026-09-17)"
    url: "https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip"
    section: "Portal sayfaları, FTP ağacı, SCARCITY-DEMAND örnek dosyaları (2026-01-30)"
  - title: "gridstatus istemci kodu, NYISO (ikincil kaynak)"
    url: "https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/nyiso.py"
    section: "rtasp, damasp"
  - title: "gridstatus istemci kodu, SPP (ikincil kaynak)"
    url: "https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/spp.py"
    section: "rtbm-mcp, da-mcp, operating-reserves"
  - title: "gridstatus istemci kodu, CAISO sabitleri (ikincil kaynak)"
    url: "https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/caiso/caiso_constants.py"
    section: "AS_REQ, PRC_AS, AS_RESULTS"
  - title: "18 CFR 35.28(g)(1)(iv)(A), kıtlık fiyatı tetikleyicisi"
    url: "https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-18?part=35&section=35.28"
    section: "(g)(1)(iv)(A)"
quiz:
  - q: "MISO'da gereksinim 2,400 MW, MSSC 2,112 MW. Temizlenen rezerv 2,000 MW ve LOLP 0.02. Marjinal enerji teklifi 60 dolar, rezerv teklifi 3 dolar. LMP kaç dolar olur?"
    choices: ["757", "1,100", "1,157", "6,057"]
    answer: 2
    why: "35,000 × 0.02 = 700 dolardır, ama rezerv MSSC'nin altında olduğu için taban 1,100 dolardır. Eğri 1,100 dolar verir. LMP = 60 − 3 + 1,100 = 1,157. 757 tabanı unutur. 1,100 rezerv fiyatıdır, LMP değil."
  - q: "NYISO'da NYCA 30 dakika hedefi 2,620 MW, $U=150$ MW, temizlenen 2,000 MW. 10 dakika gereksinimi $U$ bandı içinde kısa, yani $SP_2=40$. Batı 10 dakika rezerv fiyatı kaç dolar?"
    choices: ["300", "340", "665", "750"]
    answer: 1
    why: "Eksik $d=620$ MW. Basamak sınırları $U$ kadar kayar: $435+U=585\\le 620<640=490+U$, yani $SP_1=300$. Batı 10 dakika $SP_1+SP_2=340$ olur. 665, $U$'yu unutup 620'yi 600 ile 655 basamağına koyar."
  - q: "SPP'de $B=50$ dolar. Reg-Up eksiği yüzde 40 ve eksik rampadan doğuyor (ramp scarcity). Marjinal kaynağın temizleme maliyeti 150 dolar. Eğri fiyatı kaç dolar olur?"
    choices: ["100", "150", "250", "600"]
    answer: 0
    why: "Yüzde 30 ile 50 arası çarpan 2 olduğundan $2\\times 50=100$. Marjinal maliyet yalnız capacity scarcity durumunda devreye girer. Eksik kapasiteden doğsaydı sonuç max(150, 100) = 150 olurdu. İkisi toplanmaz, 250 yanlıştır."
  - q: "MISO'da rezerv 400 MW'a düştü ve 35,000 × LOLP yaklaşık 11,493 dolar. Operating Reserve eğrisi hangi fiyatı verir?"
    choices: ["11,493", "10,000", "6,000", "35,000"]
    answer: 2
    why: "Eğri 6,000 dolarda kesilir. 35,000 dolar eğriyi ölçekler, fiyat değildir. 10,000 dolar ayrı bir değerdir: Pricing VOLL, fiyat tavanı ve EEA3 idari fiyatıdır."
  - q: "MISO'da $OR=100$, $RS=20$, $GOR=0$, $GRS=15$. Spinning Reserve fiyatı üretim kaynağına ve talep kaynağına kaç dolar olur?"
    choices: ["120 ve 120", "135 ve 120", "135 ve 135", "120 ve 100"]
    answer: 1
    why: "Üretim kaynağı $OR+RS+GOR+GRS=135$ alır. Talep kaynağı $OR+RS=120$ alır. Fark, üretime dayalı minimum gereksinimin gölge fiyatıdır. Talep kaynağı o minimuma sayılmadığı için bu terim ona yazılmaz."
---

Rezerv talep eğrisi (reserve demand curve), bir RTO'nun (Regional Transmission Organization, bölgesel sistem ve piyasa işletmecisi) rezervin her MW'ına biçtiği değerdir. Eğri, gereksinimin altına inilen her MW için ne kadar ödemeyi göze aldığını söyler. FERC bunu kuralla ister: 18 CFR 35.28(g)(1)(iv)(A), enerji veya rezerv eksiği görünen her fiyatlama aralığında shortage pricing (kıtlık fiyatı) tetiklenmesini şart koşar. Kuralın sonucu LMP'ye (Locational Marginal Price, düğüm fiyatı) doğrudan geçer. MISO'da 2025'te kıtlık aralığı ikiye katlanıp 70 oldu ve 2026 kışında iki aralık $10,000/MWh gördü. Bu ders üç ayrı cevabı hesaplar: MISO eğrisini kayıp yük olasılığından türetir, NYISO konuma göre sabit basamaklar koyar, SPP tekliflerden türeyen bir fiyatı çarpanlarla ölçekler. CAISO'nun tarifesi okunamadı. Bu yüzden CAISO için yalnız genel kural verilir, gerisi doğrulanamadı diye işaretlenir.

## Nasıl çalışır

**Yumuşak gereksinim.** Gerçek zamanlı dağıtım modeli SCED (Security-Constrained Economic Dispatch) enerji ile rezervi birlikte çözer. Rezerv gereksinimi sert bir sınır değildir. Model gereksinimin altına inebilir, ama eksik her MW için eğrinin değerini maliyet olarak yazar. Kıtlık yokken rezerv fiyatı arz tarafından belirlenir. Kıtlıkta roller değişir: fiyatı talep eğrisi, yalnız takas edilen miktarı arz belirler.

**Rezerv fiyatı LMP'ye neden geçer.** Sistem rezervde kısa olsun. Yük 1 MW artınca bir ünite tuttuğu rezervin 1 MW'ını enerjiye çevirir. Rezerv 1 MW daha eksilir ve model eğri değerini bir kez daha yazar. Bu yüzden 1 MW enerjinin marjinal maliyeti, enerji teklifi artı eğri değeri eksi artık tutulmayan rezervin teklifidir.

**Cascading (basamaklı toplama).** Rezervler kaliteye göre iç içedir. Hızlı rezerv, daha yavaş gereksinimlere de sayılır. Bu yüzden yüksek kaliteli ürünün fiyatı, saydığı her gereksinimin gölge fiyatının toplamıdır. NYISO tarifesi bunu açıkça yazar: yüksek kaliteli rezerv düşük kaliteli olanın yerine geçer ve fiyatı onun altına inemez. MISO ve SPP de aynı toplamı kullanır.

**Konum.** Rezerv yalnız bulunduğu yerin gereksinimlerine sayılır. NYISO'da New York City'deki bir MW şehir, güneydoğu, doğu ve eyalet gereksinimlerine sayılır. Batıdaki bir MW yalnız eyalet gereksinimine sayılır. Bu yüzden şehirdeki rezerv en uzun toplamı alır. MISO'da fiyatlar Reserve Zone bazında, SPP'de Balancing Authority Area veya Reserve Zone bazındadır.

**Üç eğri ailesi, 2026-12-28 itibarıyla.**

| | MISO | NYISO | SPP | CAISO |
|---|---|---|---|---|
| Biçim | Önce $600 basamağı, sonra taban ve tavanlı 35,000 × LOLP | Konuma göre sabit basamaklar | Çarpan × tavan veya çarpan × taban fiyat | Doğrulanamadı |
| Eğrinin girdisi | En ağır arıza ve kayıp yük olasılığı | Hedef MW ve belirsizlik payı $U$ | Offer cap'ler ve son üç ayın teklifleri | Doğrulanamadı |
| Üst rezerv değeri | $6,000 | $750, spin için $775 | $1,100 contingency, $600 Reg-Up | Doğrulanamadı |
| Ürünler arasında | Toplanır, toplam Pricing VOLL ile sınırlı | Toplanır (cascade) | Toplanır, "additive" | Doğrulanamadı |
| Enerji teklif tavanı | $1,000, doğrulanırsa $2,000 | $1,000, doğrulanırsa $2,000 | $1,000 safety net, doğrulanırsa $2,000 | Doğrulanamadı |
| Kural kaynağı | Tariff Schedule 28, 2026-08-04 | MST sayfaları, 2026-09-16 | Protocols v121, 2026-11-03 | Tarife okunamadı |

Üçünün ayırt edici yanı farklıdır. MISO, eğriyi ölçekleyen VOLL (Value of Lost Load, kayıp yükün değeri) ile fiyatı kesen VOLL'u ayırır. NYISO, eğri tanımına yüzde 95 güvenle hesaplanan bir belirsizlik payı yazar ve en çok konuma sahiptir. SPP'de fiyat tekliflerden türeyen bir tabana bağlıdır, bu yüzden eğri her ay gaz ve start maliyetleriyle oynar.

Eğrinin nereye kadar çıktığı piyasaya göre değişir. NYISO'nun piyasa izleyicisi 2025 raporunda kıtlık gelirini karşılaştırır: ISO-NE ve PJM'de görece küçük kıtlıkta \$4,000 ile \$12,000/MWh, NYISO'da derin kıtlıkta bile \$750 ile \$3,000/MWh. Üst rakamlar kapasite performans ödemelerini içerir. ISO-NE'nin performans ödeme oranını 2026-09-01'de \$9,337'den \$3,500/MWh'ye indirmesinden önceye aittir.

## Hesap

Üç piyasada ortak olan özdeşlik şudur. Türetimi ortak optimizasyon dersindedir.

::: formul
$$\lambda=c_i+\mu-o_i-\kappa_i$$

$$\text{kıtlıkta}\quad \mu=p_k$$
:::

| Terim | Anlamı | Birim |
|---|---|---|
| $\lambda$ | Bir MWh daha yükün marjinal maliyeti, kayıp ve tıkanıklık yoksa LMP | \$/MWh |
| $c_i$ | Marjinal ünitenin enerji teklifi | \$/MWh |
| $o_i$ | Aynı ünitenin rezerv teklifi | \$/MW |
| $\mu$ | Bir MW daha gereksinimin marjinal maliyeti, rezerv fiyatı | \$/MW |
| $p_k$ | Kısmen kullanılan eğri basamağının değeri | \$/MW |
| $\kappa_i$ | Ünitenin rezerv kapasitesi sınırının gölge fiyatı, ramp limiti gibi | \$/MW |

### MISO: ORDC

ORDC, Operating Reserve Demand Curve demektir. LOLP (Loss of Load Probability) kayıp yük olasılığıdır. MSSC (Most Severe Single Contingency) en ağır tekil arızadır.

::: formul
$$\mathrm{ORDC}(R)=\begin{cases}0 & R\ge Req\\ 600 & MSSC\le R<Req\\ \min\{6000,\ \max[1100,\ 35000\cdot\mathrm{LOLP}(R)]\} & R<MSSC\end{cases}$$

$$\mathrm{MCP}_{REG}=OR+RS+RR+GOR+GRS$$

$$\mathrm{MCP}_{SPIN,G}=OR+RS+GOR+GRS,\qquad \mathrm{MCP}_{SUPP,G}=OR+GOR$$

$$\mathrm{MCP}_{SPIN,D}=OR+RS,\qquad \mathrm{MCP}_{SUPP,D}=OR$$

$$\mathrm{MCP}_{URCP}=URCP,\qquad \mathrm{MCP}_{STR}=STR$$
:::

Kaynak: eğri için Tariff Schedule 28 Bölüm III (sürüm 46.0.0, yürürlük 2026-08-04), fiyat toplamları için BPM-002-r27 Bölüm 5.2.3. Tarife eğriyi kelimelerle anlatır, parçalı yazım bizimdir. LOLP, MSSC'nin üstünde hiç devreye girmez: orada fiyat düz \$600'dür. Tarife LOLP eğrisinin adını verir ama tablosunu basmaz. MISO onu 2026-06-01 tarihli başvurusunda grafikle gösterdi. Grafikten okunduğunda LOLP, hiç rezerv kalmadığında yaklaşık 0.6, 500 MW'ta yaklaşık 0.3, 1,000 MW'ta 0.1'in biraz üstündedir.

| Terim | Anlamı | Birim |
|---|---|---|
| $R$ | Temizlenen rezerv | MW |
| $Req$ | Market-wide Operating Reserve gereksinimi | MW |
| $\mathrm{LOLP}(R)$ | $R$ düzeyinde kayıp yük olasılığı | Birimsiz |
| $MSSC$ | En ağır tekil arızayı karşılayan rezerv. LOLP'li kısım bu düzeyin altında geçerlidir | MW |
| 600 | MSSC üstündeki basamak: $500 Tier I acil durum teklif tabanı + $100 contingency reserve teklif tavanı | \$/MW |
| 1,100 | MSSC altındaki taban: $1,000 Tier II acil durum teklif tabanı + $100 | \$/MW |
| 35,000 | System VOLL. Eğriyi ölçekler, \$36,888'lik bileşik değerden gelir | \$/MWh |
| 6,000 | ORDC tavanı | \$/MW |
| $OR$ | Market-wide Operating Reserve dengesinin gölge fiyatı | \$/MW |
| $RS$ | Regulating + Spinning gereksiniminin gölge fiyatı | \$/MW |
| $RR$ | Regulating Reserve gölge fiyatı | \$/MW |
| $GOR,\ GRS$ | Üretime dayalı minimumların gölge fiyatları | \$/MW |
| $URCP,\ STR$ | Up Ramp Capability ve Short-Term Reserve gölge fiyatları | \$/MW |
| G, D | Üretim kaynağı (generation), talep kaynağı (demand) | |

MISO'nun diğer eğrileri, Schedule 28 Bölüm IV ile VIII arası. Gereksinim karşılanınca her fiyat sıfırdır.

| Eğri | Fiyat | Not |
|---|---|---|
| Regulating Reserve | max($100, aylık peaker fiyatı) | Peaker fiyatı = ortalama spot gaz fiyatı × yıllık proxy heat rate. Aydan 7 gün önce yayımlanır |
| Regulating + Spinning | $98 | 2026-08-04'ten beri her eksikte tek basamak. Öncesinde ilk %10 için $65 geçerliydi |
| Up Ramp Capability | $5 ile $96 arası | 2026-08-04'ten beri şu ikisinin büyüğü: Pricing VOLL × LOLP ve $98 × Regulating + Spinning gereksinimini kaçırma olasılığı |
| Down Ramp Capability | $0 | Ürün kapatıldı |
| Short-Term Reserve | Temizlenen 2,500 MW altında $500, 2,600'e kadar $478, 2,800'e kadar $434, 2,900'e kadar $394, 3,000'e kadar $393, 3,000 MW'tan gereksinime kadar $100 | Altı basamak |

FERC, 2026-08-04'teki iki değişikliği 196 FERC ¶ 61,099 kararıyla kabul etti (Docket ER26-2705-000). MISO bunları, rüzgar ve güneş üretimiyle birlikte ramp ve rezerv kıtlıkları arttığı için istedi.

**Pricing VOLL.** $10,000/MWh varsayılandır. Fiyat tavanı ve EEA3 (Energy Emergency Alert 3, yük atma aşaması) idari fiyatı olarak çalışır. İki circuit breaker onu düşürür. Dört saat EEA3 yük atmasından sonra veya kıtlık day-ahead kapanışında sürüyorsa $5,000'e iner. Sonraki kapanışta $2,000'e iner.

**Ödeme.** Tutarlar Asset Owner'a ödenir, maliyet Cost Distribution charge type'ları ile dağıtılır (MS-OP-029-r61). Ex post fiyatlar ELMP (Extended LMP) ile hesaplanır. ELMP, fast-start ünitelerin ve start ile no-load maliyetlerinin fiyat kurmasına izin verir.

::: dikkat
BPM-002-r27 (yürürlük 2026-09-30) üç yerde tarifeyle uyuşmaz, geçerli olan tarifedir. Regulating + Spinning için eski \$65 basamağını ve eski Up Ramp fiyatını hâlâ basar. Attachment D Bölüm 7.3.7 hâlâ VOLL'u \$3,500 yazar. Bölüm 5.2.2.1 bir cümlede Tier II tabanını \$1,100 yazar, Bölüm 5.2 ve Schedule 28 ise \$1,000 yazar. Eğrinin \$1,100 tabanı ona \$100 eklenerek çıkar.
:::

### NYISO: basamaklar ve cascade

Kaynak: MST Rate Schedule 4, Bölüm 15.4.4.3, 15.4.5.1, 15.4.7, yürürlük tarihi 2026-09-16 olan sayfalar. NYISO'nun LMP'si LBMP (Location-Based Marginal Price) adını taşır.

::: formul
$$P^{West}_{30}=SP_1,\quad P^{West}_{10}=SP_1+SP_2,\quad P^{West}_{Spin}=SP_1+SP_2+SP_3$$

$$P^{East}_{Spin}=SP_1+\dots+SP_6,\qquad P^{SENY}_{Spin}=SP_1+\dots+SP_9$$

$$P^{NYC}_{Spin}=SP_1+\dots+SP_{12},\qquad P^{LI}_{Spin}=\sum_{i=1}^{9}SP_i+SP_{13}+SP_{14}+SP_{15}$$

$$d=T-q$$
:::

| Terim | Anlamı | Birim |
|---|---|---|
| $SP_i$ | $i$. rezerv gereksiniminin gölge fiyatı. Örnekte $SP_1$ NYCA 30 dakika, $SP_2$ NYCA 10 dakika, $SP_3$ NYCA spin, $SP_4$ East 30 dakikadır | \$/MW |
| $P^{loc}_{prod}$ | Konum ve ürün fiyatı. Konumlar West, East, SENY (Southeast New York), NYC, LI (Long Island). Ürünler Spin, 10, 30 | \$/MW |
| $T$ | Hedef düzey | MW |
| $q$ | Temizlenen rezerv | MW |
| $U$ | Uncertainty Reserve Requirement | MW |
| $d$ | Eksik | MW |

NYCA (New York Control Area) 30 dakika eğrisi:

| Eksik $d$ | Fiyat, \$/MW |
|---|---:|
| $d\le 0$ | 0 |
| $0<d<U$ | 20 |
| $U\le d<200+U$ | 40 |
| $200+U\le d<325+U$ | 100 |
| $325+U\le d<380+U$ | 175 |
| $380+U\le d<435+U$ | 225 |
| $435+U\le d<490+U$ | 300 |
| $490+U\le d<545+U$ | 375 |
| $545+U\le d<600+U$ | 500 |
| $600+U\le d<655+U$ | 625 |
| $d\ge 655+U$ | 750 |

Diğer eğriler. Her fiyat hedefe kadar geçerlidir.

| Gereksinim | Hedef eksi $U$'nun altında | Hedefin $U$ yakınında |
|---|---:|---:|
| Total Spinning | $775, tek basamak | Yok |
| East Spinning, SENY Spinning | $40 | Yok |
| NYC Spinning, Long Island Spinning | $25 | Yok |
| Total 10-minute | $750 | $40 |
| East 10-minute | $775 | $40 |
| SENY 10-minute | $40 | Yok |
| NYC 10-minute, Long Island 10-minute | $25 | $20 |
| East 30-minute | $40 | $20 |
| SENY 30-minute | Ek SENY hedef bandının altında $500, bandın içinde $40 | $20 |
| NYC 30-minute, Long Island 30-minute | $25 | $20 |

Regülasyon eğrisi, Bölüm 15.3.7, saatlik hedefe göre eksik $d$: \$25 ($0<d<25$), \$525 ($25\le d<80$), \$775 ($d\ge 80$).

**Belirsizlik payı.** Tarife, $U$ gereksinimlerinin "a 95 percent probability" ile tahminlerdeki belirsizliğin net etkisini karşılayacak şekilde hesaplanmasını ister. Kural day-ahead 30 dakika ile real-time 10 ve 30 dakika gereksinimlerine uygulanır. NYISO kuralı 2025-04-18'de FERC'e sundu ve başlangıç tarihini yazılımı hazır olana kadar açık bıraktı. Bu gereksinimlerin tarifedeki tanımı 2026-09-16 yürürlük tarihini taşır.

**Ek gereksinimler.** EDRP ve SCR (NYISO'nun talep tarafı acil durum programları) devreye girdiğinde Scarcity Reserve Requirements eklenir ve ayrı eğriler uygulanır (15.4.6.1.1, 15.4.6.2).

**Düzeyler.** Taban gereksinimler 10 dakika için 1,310 MW, 30 dakika için 2,620 MW'tır (izleyici, 2025). İzleyici eğrilerin yükseltilmesini önerir. Dynamic Reserves'in 2028'i hedeflediğini aktarır.

**Ödeme.** Sağlayıcıya day-ahead programı üzerinden ödenir. Real-time programıyla arasındaki fark real-time rezerv fiyatından uzlaştırılır (15.4.6.3).

::: dikkat
Eğrideki sınırlar $U$ kadar kayar. Tablodaki 200, 325 ve 380 sabit MW değildir. $U=150$ iken \$175 basamağı 475 ile 530 MW arasındadır. 10 dakika gereksiniminde de eşik sert: eksik $U$'yu geçince \$40'tan \$750'ye atlar.
:::

### SPP: çarpanlar ve taban fiyat

Kaynak: Integrated Marketplace Protocols v121 (2026-11-03), Bölüm 4.1.5, 4.1.5.2, 4.1.5.3, 8.2.5. Eğriler Contingency Reserve, Regulation-Up, Regulation-Down, Ramp Capability Up ve Down, Uncertainty Reserve için DA Market ve RTBM'de (Real-Time Balancing Market) geçerlidir.

::: formul
$$P^{CR}=F^{CR}\times(\text{Safety-Net Energy Offer Cap}+\text{CR Offer Cap})=F^{CR}\times(1000+100)$$

$$P^{RegUp}=\min\big(600,\ \max[MC\cdot I_{cap},\ F^{Reg}\cdot B]\big)$$

$$B=\text{ortalama}\ \frac{SU+MRT\,(NL+E_{min})}{P_{min}}$$

$$MCP_{RegUp}=SP_{RegUp}+SP_{RegUp+Spin}+SP_{OR}$$

$$MCP_{Spin}=SP_{RegUp+Spin}+SP_{OR},\qquad MCP_{Supp}=SP_{OR}$$
:::

Cascade formülü aynı sürümün Bölüm 4.5.3.2'sinden gelir. Her $SP$, BAA ve zonal gölge fiyatların toplamıdır. Ramp Up, Ramp Down ve Uncertainty fiyatı kendi kısıtının gölge fiyatıdır. Reg-Down cascade dışındadır.

| Terim | Anlamı | Birim |
|---|---|---|
| $F^{CR}$ | Contingency Reserve çarpanı, aşağıdaki tablo | Birimsiz |
| $F^{Reg}$ | Regülasyon çarpanı, aşağıdaki tablo | Birimsiz |
| $B$ | Regulation Base Demand Price. Her Balancing Authority Area için ayrı, aylık. Cold start süresi en çok 10 dakika olan ünitelerin son üç aylık tekliflerinden | \$/MW |
| $MC$ | Marjinal kaynağın temizleme maliyeti | \$/MW |
| $I_{cap}$ | Eksik kapasiteden doğuyorsa 1, rampadan doğuyorsa 0 | Birimsiz |
| $SU$ | Cold start maliyeti | \$ |
| $MRT$ | Minimum run time | h |
| $NL,\ E_{min}$ | Ortalama no-load maliyeti, minimumda ortalama enerji maliyeti | \$/h |
| $P_{min}$ | Minimum çıkış | MW |
| BAACRM | Balancing Authority Area Contingency Reserve Methodology | MW |

| Eksik | Çarpan |
|---|---:|
| Contingency Reserve, BAACRM üstü Reserve Sharing Group gereksiniminin yarısına kadar | 0.25 |
| Yarısından tamamına kadar | 0.5 |
| Tamamının üstünde | 1 |
| Regülasyon, gereksinimin %30'una kadar | 1 |
| %30 ile %50 arası | 2 |
| %50 ile %70 arası | 3 |
| %70 ile %80 arası | 4 |
| %80 ile %90 arası | 5 |
| %90 üstü | Azami, $600 |

**Ramp Capability.** Azami kıtlık fiyatı, cold start süresi en çok 10 dakika ve minimum run time'ı en çok 60 dakika olan ünitelerde şu toplamın ortalamasıdır: cold start, artı minimum run time çarpı no-load, artı minimumda enerji, hepsi azami kapasiteye bölünür. Düzeyler %5, %10, %15, %25, %40'a kadar eksikte ve üstünde azaminin 1/6, 1/3, 1/2, 2/3, 5/6 ve 1 katıdır, en yakın dolara yuvarlanır. Minimum yukarı yönde $10, aşağı yönde $0.

**Uncertainty Reserve.** %5, %10, %15, %20'ye kadar eksikte ve üstünde $B$'nin 0.05, 0.35, 0.55, 0.70 ve 0.95 katıdır, en yakın dolara yuvarlanır. Minimum $10.

**Tavanlar (8.2.5).** Enerji safety net $1,000, sanal teklif $2,000, regülasyon $500, contingency $100, uncertainty $1,000. Enerji tabanı −$500. $1,100 tepe = 1,000 + 100, $600 tepe = 500 + 100. Doğrulanmış enerji teklifi $2,000'in üstündeyse takasta $2,000'e kesilir ve kaynak make-whole alabilir. "Dağıtım için kesilmez" diyen ifade yalnız v121a'daki bekleyen metindir, yürürlükte değildir.

**Eksik türü.** Regülasyon kıtlığı nedenine göre ayrılır. Ramp scarcity yalnız çarpanı kullanır. Capacity scarcity, çarpan fiyatı ile marjinal maliyetin büyüğünü alır.

**İki alan.** SPP 2026-04-01'de Western Interconnection'a genişledi ve o tarihten beri iki Balancing Authority Area'sı var: SPP (doğu) ve SWPW (batı). BAA ve zonal eğriler toplanır. Protocols "twelve Demand Curves" der ve altı eğri listeler. Biz bunu iki alanın her birinde altı eğri diye okuyoruz.

Protocols'un kendi örneği cascade'i gösterir (4.1.5(2)(a)): 50 MW Supplemental Reserve eksiği Supplemental fiyatını \$1,100/MW'a çıkarır ve aynı \$1,100 Spinning, Regulation-Up ve enerji LMP'sinde de görünür.

**Ne sıklıkta.** 2025'te real-time piyasada ayda ortalama 63 aralıkta Regulation-Up eksikti, ortalama kıtlık fiyatı \$282/MW idi. Contingency Reserve ayda 9 aralıkta eksikti, ortalama \$546/MW ile (SPP Market Monitoring Unit). Day-ahead'de ikisi için de hiç kıtlık yoktu.

### CAISO: doğrulanabilen kadarı

Tarife, işletme kılavuzu ve OASIS 2026-12-28'de bizim ağımızdan açılmadı. Elimizde yalnız genel kural var. Kaynak, o tarihte CAISO Market Surveillance Committee üyesi olan Scott Harvey'in 2020-12-11 tarihli sunumudur, yani altı yıllıktır.

::: formul
$$P=c_m+\text{penalty}$$
:::

| Terim | Anlamı | Birim |
|---|---|---|
| $P$ | Rezerv kısayken enerji fiyatı | \$/MWh |
| $c_m$ | En ucuz enerji teklifi | \$/MWh |
| penalty | Rezerv ceza fiyatı | \$/MW |

Harvey iki şey söyler. Birincisi, CAISO scheduling pass'te pricing pass'ten daha yüksek ceza fiyatı kullanır. İkincisi, real-time dispatch rezervi keyfi yüksek cezalarla korur, bu yüzden rezerv kısalmadan önce power balance ihlali oluşur. Bu, 2020 itibarıyla yukarıda MISO, NYISO ve SPP için anlatılan sıranın tersidir. Doğrulanmadı: CAISO'nun güncel ceza değerleri, imbalance reserve ve EDAM (Extended Day-Ahead Market) değişikliklerinin durumu.

## Örnek

### MISO: yayımlanmış kıtlık örneği

::: ornek
**Kaynak.** MISO'nun kendi örneği, BPM-002-r27 Bölüm 5.2.5.2. Sayılar kurgusaldır ama yayımlanmıştır. Aynı LP'yi HiGHS ile çözdük ve yayımlanan her sayı tuttu.

**Girdi.** Yük 1,475 MW. Kıtlık değeri $1,100.

| Ünite | Kapasite | Enerji | Regülasyon | Spin | Supplemental |
|---|---:|---:|---:|---:|---:|
| G1 | 800 MW | $20 | $4 | $3 | $3 |
| G2 | 800 MW | $25 | $10 | $9 | Teklif yok |

Gereksinimler iç içedir: regülasyon 50 MW, regülasyon + spin 100 MW, toplam 150 MW.

**Adım 1, eksik.** Kapasite 1,600 MW, yük 1,475 MW, kalan 125 MW. Gereksinim 150 MW. Eksik 25 MW.

**Adım 2, çözüm.** G1 675 MW enerji, 50 MW regülasyon, 50 MW spin, 25 MW supplemental üretir. Toplamı 800 MW eder. G2 800 MW enerji üretir.

**Adım 3, gölge fiyatlar.** $OR=1{,}100$, $RS=0$, $RR=1$.

**Adım 4, rezerv fiyatları.** Regülasyon $1,100+0+1=$ **\$1,101**. Spin ve supplemental **\$1,100**.

**Adım 5, LMP.** Marjinal MW, G1'in \$3'lük supplemental rezervinden gelir: $20+1{,}100-3=$ **\$1,117**.

**Kontrol.** Yükü 1 MW artırıp LP'yi yeniden çözdük. Amaç fonksiyonu 61,425.00'dan tam 1,117.00 arttı.
:::

### MISO: eğrinin şekli

::: ornek
**Temsili.** Gereksinim 2,400 MW. MSSC bunun yüzde 88'i, 2,112 MW. Bu, BPM-002'nin eğriyi gösterdiği kendi şeklindeki orandır (Exhibit 5-2). LOLP uydurmadır: ortalaması 0, $\sigma=900$ MW olan normal dağılımın kuyruğu. Biçimi MISO'nun grafiğine kabaca benzer. LMP sütununda enerji teklifi \$60, rezerv teklifi \$3.

| $R$, MW | LOLP | 35,000 × LOLP | ORDC, \$/MW | Fiyatı kuran | LMP, \$/MWh |
|---:|---:|---:|---:|---|---:|
| 2,300 | 0.0053 | 186 | 600 | \$600 basamağı | 657 |
| 2,112 | 0.0095 | 331 | 600 | \$600 basamağı, son MW | 657 |
| 2,000 | 0.0131 | 460 | 1,100 | Taban | 1,157 |
| 1,500 | 0.0478 | 1,673 | 1,673 | LOLP | 1,730 |
| 1,100 | 0.1108 | 3,878 | 3,878 | LOLP | 3,935 |
| 700 | 0.2184 | 7,642 | 6,000 | Tavan | 6,057 |
| 400 | 0.3284 | 11,493 | 6,000 | Tavan | 6,057 |

**Geçişler.** Rezerv MSSC'nin altına iner inmez fiyat \$600'den \$1,100'e atlar. \$1,100 tabanı $R=1{,}674.2$ MW'a kadar sürer. Orada 35,000 × LOLP \$1,100'e ulaşır, LOLP 0.0314 olur. Oradan sonra fiyatı LOLP belirler. $R=853.7$ MW'ta \$6,000 tavanına değer, LOLP 0.1714 olur.

**Cascade.** $R=1{,}500$ satırında $OR=1{,}673$ olsun. Temsili olarak $RS=98$ ve $RR=100$ alalım. Regülasyon **\$1,871**, spin **\$1,771**, supplemental **\$1,673** olur.
:::

### NYISO: basamak ve cascade

::: ornek
**Temsili.** Yalnız iki hedef gerçektir: 2,620 MW ve 1,310 MW. Diğer girdiler uydurmadır.

**Adım 1, 30 dakika.** $T=2{,}620$, $U=150$, temizlenen 2,100. Eksik $d=520$. Basamak $325+U=475\le 520<530=380+U$, yani $SP_1=175$.

**Adım 2, 10 dakika.** Hedef 1,310, $U_{10}=100$, temizlenen 1,250. Eksik $d=60<100$, yani $SP_2=40$.

**Adım 3, diğerleri.** Spin karşılandı, $SP_3=0$. East 30 dakika $U$ içinde, $SP_4=20$. $SP_5=SP_6=0$.

**Adım 4, fiyatlar.**

| Konum ve ürün | Toplam | \$/MW |
|---|---|---:|
| West 30 | $SP_1$ | 175 |
| West 10 | $SP_1+SP_2$ | 215 |
| West Spin | $SP_1+SP_2+SP_3$ | 215 |
| East 30 | $SP_1+SP_4$ | 195 |
| East Spin | $SP_1+\dots+SP_6$ | 235 |

**Adım 5, LBMP.** Marjinal enerji teklifi \$70, sıfır availability teklifli batı spinner: $70+215=$ **\$285/MWh**.

**Regülasyon.** 50 MW eksik, $25\le d<80$ basamağı: **\$525/MW**.

**Eşik etkisi.** 10 dakika temizlenen 1,190 olsaydı $d=120\ge 100$ olurdu. $SP_2=750$, West 10 **\$925**, LBMP **\$995**. 60 MW daha eksik, fiyatı \$710 artırır.

**Üst sınır fikri.** $SP_1=750$, $SP_2=750$, $SP_3=775$ olsa West Spin \$2,275 olurdu. Bu tarifeden türetilmiş toplamdır, gözlenmiş fiyat değildir. Rate Schedule 4'te bu toplam için bir tavan bulmadık. İzleyici derin kıtlıkta \$750 ile \$3,000 arasını rapor eder.
:::

### SPP: çarpanlar

::: ornek
**Temsili.** BAACRM üstü gereksinim 900 MW, $B=64$ dolar.

**Contingency Reserve.** Tepe $1{,}000+100=1{,}100$ dolar.

| Eksik, MW | Çarpan | Fiyat, \$/MW |
|---:|---:|---:|
| 300 | 0.25 | 275 |
| 600 | 0.5 | 550 |
| 1,000 | 1 | 1,100 |

**Reg-Up.**

| Eksik | Çarpan | Fiyat, \$/MW |
|---:|---:|---:|
| %20 | 1 | 64 |
| %40 | 2 | 128 |
| %60 | 3 | 192 |
| %75 | 4 | 256 |
| %85 | 5 | 320 |
| %95 | Azami | 600 |

Capacity scarcity içinde %40 eksik ve $MC=200$ ise fiyat max(200, 128) = \$200 olur.

**Ramp.** Tek ünite, cold start \$9,000, $MRT=1$ h, no-load \$800/h, minimumda enerji \$2,000/h, azami kapasite 100 MW: $(9{,}000+1\times 800+2{,}000)/100=118$ dolar. Düzeyler, en yakın dolara: \$20, \$39, \$59, \$79, \$98, \$118.

**Uncertainty.** $B$ katları, en yakın dolara: \$3, \$22, \$35, \$45, \$61. İlki \$10 minimumuna çıkar.

**Cascade.** CR 300 MW eksik, Reg-Up %40 eksik olsun: $SP_{OR}=275$, $SP_{RegUp}=128$, $SP_{RegUp+Spin}=0$. Reg-Up **\$403**, Spin **\$275**, Supplemental **\$275**. Enerji teklifi \$40, rezerv teklifi \$5 ise LMP $40+275-5=$ **\$310** olur.
:::

### CAISO: genel kural

::: ornek
Harvey'in kendi sayıları. CAISO değeri değildir. 10 dakika rezerv cezası \$500, en ucuz enerji teklifi \$125: $125+500=$ **\$625**.
:::

## Veride nerede görürsün

::: veri
**MISO.** Market Reports altında ASM MCP dosyaları. Giriş gerekmez.

- `YYYYMMDD_asm_exante_damcp.csv`, `_asm_expost_damcp.csv`, `_asm_rtmcp_prelim.csv`, `_asm_rtmcp_final.csv`
- Kolonlar: düğüm veya bölge, `MCP Type`, `HE 1` ile `HE 24`, EST saatiyle.
- `MCP Type`: `GENREGMCP`, `DEMREGMCP`, `GENSPINMCP`, `DEMSPINMCP`, `GENSUPPMCP`, `DEMSUPPMCP`, `SERREGMCP`, real-time'da `REGMILEAGEMCP`.
- Ramp ve STR fiyatları bu iki dosyada yok.
- Real-time dosya önce `prelim` olarak çıkar. `final` yayımlanınca `prelim` adresi 404 döner. İkisi de "Not settlement quality data" der.

2026-10-30 teslimi, MISO geneli, gerçek değerler (\$/MW):

| Tip | Day-ahead ort., min, max | Real-time final ort., min, max |
|---|---:|---:|
| `GENREGMCP` | 20.08, 17.16, 28.03 | 17.07, 12.57, 24.86 |
| `GENSPINMCP` | 2.82, 0.50, 7.00 | 1.16, 0.18, 3.85 |
| `GENSUPPMCP` | 0.26, 0.18, 1.35 | 0.16, 0.15, 0.17 |
| `REGMILEAGEMCP` | Dosyada yok | 1.00, 0.66, 1.65 |

Bu günde spin fiyatı tek hanelidir. \$600 basamağının ne kadar uzakta olduğunu buradan okursun.

**NYISO.** MIS dosyaları `damasp` ve `rtasp`, gridstatus istemcisindeki adları `DAM_ASP` ve `RT_ASP`. Bu adlar ikincil kaynaktandır, kolon adları doğrulanmadı.

**SPP.** Marketplace Portal klasörleri `rtbm-mcp`, `da-mcp`, `operating-reserves`. Eğriler FTP ağacında `Markets/Scarcity_Demand_Curve/` altındadır. Fiyatlar Reserve Zone bazındadır. SPP'nin örnek dosyası formülü doğrular: Reg-Up gereksinimi 343 MW iken kırılmalar 102.9, 171.5, 240.1, 274.4, 308.7 MW'tadır ve fiyatlar \$174, \$348, \$522, \$600, \$600'dür. Bu, $B=174$ ve \$600 tavanı ile tutar. Contingency tarafı SPP alanında 101, 201 ve 1,555 MW'ta \$275, \$550, \$1,100 gösterir. Batı alanının taban fiyatı ayrıdır, \$196. Uncertainty fiyatları olan \$10, \$69, \$108, \$137 ve \$186 beş çarpanla tutar. Örnekler 2026-01-30 tarihlidir, yani batı alanı devreye girmeden iki ay öncesine aittir. Onları biçim için oku, piyasa geçmişi olarak değil.

**CAISO.** OASIS sorguları `PRC_AS`, `AS_REQ`, `AS_RESULTS`. Bunlar da ikincil kaynaktandır.

**Erişim kaydı, 2026-12-28.** Sonuçlar ABD dışındaki tek bir makineden okundu. ABD'deki bir okuyucu farklı sonuç alabilir.

| İstek | Sonuç |
|---|---|
| MISO `20261030_asm_expost_damcp.csv` | 200, 698,196 bayt, gerçek fiyat |
| MISO `20261030_asm_rtmcp_prelim.csv` | 404, yerine final dosya geçti |
| MISO `20261030_asm_rtmcp_final.csv` | 200, 817,594 bayt, gerçek fiyat |
| MISO `20261226_asm_rtmcp_prelim.csv` | 200, 820,243 bayt, gerçek fiyat |
| MISO Data Broker `getexantelmp` | 200, `{"error": "no data"}` ve yeni API sayfasına yönlendirme |
| SPP `portal.spp.org`, NYISO `mis.nyiso.com`, CAISO `oasis.caiso.com` | Bağlantı kurulamadı |
:::

::: dikkat
Rezerv fiyatı \$/MW bir saat başınadır, ABD belgeleri bunu sık sık \$/MWh yazar. Yine de LMP'ye eğri değerinin tamamı eklenmez. Marjinal birimin rezerv teklifi düşülür: $\lambda=c+\mu-o$. MISO'nun \$1,117'si bu yüzden 20 + 1,100 değil, 20 + 1,100 − 3'tür.
:::
