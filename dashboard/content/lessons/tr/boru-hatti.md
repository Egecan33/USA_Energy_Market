---
id: boru-hatti
track: gaz
title: "Boru hattı faturası: rezervasyon, yakıt, kapasite devri"
minutes: 30
status: dogrulandi
as_of: 2026-12-28
labs: []
sources:
  - title: "Tennessee Gas Pipeline FERC NGA Gas Tariff, Sixth Revised Vol. 1, Sheets 14-16 (RP26-1329-000, 2026-11-01'den geçerli)"
    url: "https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf"
    section: "FT-A oranları, Zone 1'den Zone 6'ya; Sheet 16 Not 4"
  - title: "Tennessee Gas Pipeline tarifesi, Sheet 32, Fuel and EPCR (RP26-589-000, 2026-04-01'den geçerli)"
    url: "https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf"
    section: "F&LR ve EPCR oranları"
  - title: "Tennessee Gas Pipeline tarifesi, General Terms and Conditions"
    url: "https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf"
    section: "Art. VI §1.6 (2014-06-01'den geçerli), §1.11(d), (i); Art. XXIV; Art. XXXVII §2, §3, §5 (2012-02-01 ve 2015-09-01'den geçerli)"
  - title: "Colorado Interstate Gas FERC tarifesi, Statement of Rates ve GT&C"
    url: "https://pipeline2.kindermorgan.com/Documents/PDFView.aspx?code=CIG&fname=CIG_EntireTariff.pdf"
    section: "§1.1 TF-1 (2022-04-01'den geçerli); §2 Fuel and L&U (2026-10-01); GT&C §13.1, §13.2 (2018-11-01)"
  - title: "Southern Natural Gas FERC tarifesi, Statement of Rates ve GT&C"
    url: "https://pipeline2.kindermorgan.com/Documents/PDFView.aspx?code=SNG&fname=SNG_EntireTariff.pdf"
    section: "§2.1 FT Contesting (2026-10-01'den geçerli); §2.1.1 FT Settlement ve §2.7 Negotiated Rates, Dalton Utilities (2026-11-01); GT&C §34.1 (2016-09-01), §35.2 (2025-07-01)"
  - title: "El Paso Natural Gas FERC tarifesi, Statement of Rates"
    url: "https://pipeline2.kindermorgan.com/Documents/PDFView.aspx?code=EPNG&fname=EPNG_EntireTariff.pdf"
    section: "§3 Fuel, L&U ve EPC (2026-01-01'den geçerli)"
  - title: "18 CFR 284.7, firm taşıma ve reservation fee"
    url: "https://www.law.cornell.edu/cfr/text/18/284.7"
    section: "(e), (f)"
  - title: "18 CFR 284.8, firm kapasitenin devri"
    url: "https://www.law.cornell.edu/cfr/text/18/284.8"
    section: "(b)(2), (d), (e), (f), (h)"
  - title: "18 CFR 284.13, boru hattı bilgi yayını yükümlülükleri"
    url: "https://www.law.cornell.edu/cfr/text/18/284.13"
    section: "(c), (d)(1)"
  - title: "18 CFR 154.403, periyodik maliyet takip başvuruları"
    url: "https://www.law.cornell.edu/cfr/text/18/154.403"
    section: "§154.403"
  - title: "18 CFR 154.501, FERC faiz oranı formülü"
    url: "https://www.law.cornell.edu/cfr/text/18/154.501"
    section: "(d)(1)"
  - title: "FRED MPRIME, aylık prime rate (2026-12-28'de okundu)"
    url: "https://fred.stlouisfed.org/graph/fredgraph.csv?id=MPRIME&cosd=2025-01-01"
    section: "2026 Haziran-Kasım"
  - title: "EIA Henry Hub günlük spot serisi (2026-12-28'de okundu)"
    url: "https://www.eia.gov/dnav/ng/hist/rngwhhdD.htm"
    section: "2026-01-23 satırı"
  - title: "FERC NOPR, Revisions to the Blanket Certificate Program, RM25-12-001 (2026-05-27)"
    url: "https://www.federalregister.gov/documents/2026/05/27/2026-10498/revisions-to-the-blanket-certificate-program"
    section: "Maliyet limitleri önerisi"
  - title: "FERC, blanket certificate önerisi için çevresel değerlendirme duyurusu, 2026-26209 (2026-12-23)"
    url: "https://www.federalregister.gov/d/2026-26209"
    section: "RM25-12-001, kural henüz öneri"
quiz:
  - q: "Bir yolda fuel oranı alışın %5'idir. Shipper 100.000 Dth teslim almak istiyor. Alış noktasında gaz 4,00 USD/Dth. Boru hattının aldığı gaz kaç Dth'dir ve yakıt teslim edilen Dth başına kaça gelir?"
    choices: ["5.000 Dth, 0,2000 USD/Dth", "5.263,2 Dth, 0,2105 USD/Dth", "5.500 Dth, 0,2200 USD/Dth", "4.750 Dth, 0,1900 USD/Dth"]
    answer: 1
    why: "Oran teslime değil, alışa uygulanır. R = 100.000 / 0,95 = 105.263,2 Dth ve F = 5.263,2 Dth. Birim yakıt 4,00 × 0,05 / 0,95 = 0,2105 USD/Dth olur. İlk şık oranı teslime uygular. Fark küçük görünür, ama fiyat yükseldikçe büyür."
  - q: "Firm shipper'ın alış fiyatı 3,00 USD/Dth, f = %3, c = 0,20, e = 0,04, a = 0,0015 USD/Dth. Rezervasyon teslim edilen Dth başına 0,70 USD'ye geliyor. Teslim noktası alıştan 0,40 USD/Dth pahalı. Shipper gazı akıtmalı mı?"
    choices: ["Hayır, tam maliyet 1,0343 USD/Dth, fark bunu karşılamıyor", "Hayır, çünkü fark 0,70 USD/Dth rezervasyonun altında", "Evet, V = 0,3343 USD/Dth ve akış Dth başına 0,0657 USD kazandırır", "Evet, ama yalnız rezervasyon sıfırsa"]
    answer: 2
    why: "Rezervasyon akış olsa da olmasa da ödenir, yani karara girmez. V = 3,00 × 0,03 / 0,97 + 0,20 + 0,04 + 0,0015 = 0,3343. Fark 0,40 bunu geçer, kalan 0,0657 rezervasyonun bir kısmını geri getirir. Akıtmamak zararı büyütür. Tam maliyet sözleşmeyi almaya değer mi sorusunun cevabıdır, bugün akıtma sorusunun değil."
  - q: "Fuel tracker'da Q = 9.500.000 Dth, tahmini hacim 620.000.000 Dth. Geçen dönem boru hattı az topladı, yani B = +300.000 Dth. Yeni oran kaçtır?"
    choices: ["%1,4622", "%1,5091", "%1,5560", "%1,5806"]
    answer: 2
    why: "f = 9.800.000 / (9.800.000 + 620.000.000) = %1,5560. %1,4622 işareti ters alır, bu fazla toplama durumudur. %1,5091 bakiyeyi yok sayar. %1,5806 paydaya yakıtı eklemeyi unutur. Eksik toplanan gaz gelecek yılın oranına biner, boru hattı kaybı kendi üstünde tutmaz."
  - q: "İki teklif de aynı kapasite için gelir, ikisinin de miktarı 30.000 Dth/gün. D: 0,40 USD/Dth-gün, 300 gün. E: 0,60 USD/Dth-gün, 200 gün. Faiz yıllık %6,75. İkisinin de net geliri 3.600.000 USD'dir. Present value testinde hangisi kazanır?"
    choices: ["D, çünkü süre daha uzun", "E, çünkü aynı parayı daha erken öder: 3.533.917 USD karşı 3.501.644 USD", "Eşitlik olur, çünkü net gelir aynı", "Hiçbiri, çünkü 0,60 azami oranı aştığı için E geçersizdir"]
    answer: 1
    why: "Net gelir zamanı görmez, present value görür. E aynı nakdi 200 güne sığdırır ve iskonto daha az yer. Azami oran itirazı da tutmaz: bir yıl veya daha kısa devirde 18 CFR 284.8(b)(2) oran sınırı koymaz. Sonuç yöntem seçimine ve faize bağlıdır, sezgiye değil."
  - q: "Devreden shipper 50.000 Dth/gün kapasiteyi 151 gün için 0,30 USD/Dth-gün ile devreder. Azami rezervasyon 16,0812 USD/Dth-ay. Bu 151 gün için boru hattına net borcu ne kalır?"
    choices: ["Sıfır, sözleşme yeni shipper'a geçti", "2.265.000 USD", "1.726.662,25 USD", "3.991.662,25 USD"]
    answer: 2
    why: "Sözleşme yürürlükte kalır, gelir fatura üstüne alacak yazılır. Fatura 16,0812 × 50.000 × 151 × 12 / 365 = 3.991.662,25 USD. Gelir 0,30 × 50.000 × 151 = 2.265.000 USD. Net 1.726.662,25 USD. Faturanın %56,7'si geri döner. 2.265.000 geliri borç sanır, 3.991.662,25 alacağı unutur."
---

ABD'de bir shipper (boru hattında taşıma hakkı tutan taraf) gaz taşımayı iki parçalı alır. Her ay sabit bir reservation charge (rezervasyon bedeli) öder, gaz aksın ya da akmasın. Üstüne akan her dekatherm için küçük bir kullanım bedeli öder ve yakıtı nakit değil gaz olarak verir. Bu yapı üç şeyi belirler. Sabit parça batık maliyettir, bu yüzden akıtma kararı yalnız değişken parçaya bakar. Yakıt gaz olarak alındığı için taşıma maliyeti gaz fiyatıyla birlikte yükselir. Kullanılmayan firm kapasite ise capacity release (kapasite devri) ile satılabilir ve bu satış bir yıla kadar oran sınırı tanımaz. Santralin teslim gaz maliyeti ve iki hub arasındaki fark bu hesaptan çıkar. Bu ders faturayı kuruşuna kadar kurar, yakıt yüzdesinin nasıl belirlendiğini gösterir ve devir tekliflerini tarifenin testleriyle sıralar.

## Nasıl çalışır

**Kapsam.** Federal düzenleyici FERC'in 18 CFR Part 284 kuralları eyaletler arası (interstate) boru hatlarını bağlar. Eyalet içi (intrastate) hatlar eyalet düzenleyicilerine bağlıdır ve burada ele alınmaz. Oranlar ve usuller her boru hattının kendi tarifesindedir. Bu ders Tennessee Gas Pipeline'ı (TGP) ve onun FT-A firm taşıma oran tablosunu örnek alır. Bunlar TGP'nin rakamlarıdır, ulusal kural değildir.

**Birim ve sözleşme.** Fatura Dth (dekatherm) ile yazılır. Sektörde 1 Dth = 1 MMBtu kabul edilir. Firm sözleşmenin ana büyüklüğü MDQ'dur (Maximum Daily Quantity), yani shipper'ın günlük hakkı.

**Rezervasyon.** Hat bir kez yapılınca maliyeti büyük ölçüde sabittir. Kural bunu faturaya yansıtır. Bir reservation fee alınıyorsa, FERC başka türlü izin vermedikçe firm hizmetin "all fixed costs" kalemini karşılamalıdır (18 CFR 284.7(e)). Fatura MDQ üzerinden kesilir. Akış sıfırsa da aynıdır, çünkü shipper hakkın kendisini ödemektedir.

**Azami oran yalnız standart oranın tavanıdır.** Shipper ile boru hattı pazarlıklı (negotiated) oran da imzalayabilir ve bu oran azaminin üstünde olabilir. SNG (Southern Natural Gas) bunu tarifesinde yazar (GT&C §34.1) ve anlaşmaları listeler. Dalton Utilities 2036-09-30'a kadar 20,38 USD/Dth-ay öder. SNG'nin yayımladığı en yüksek FT azamisi 12,77'dir. Oran uzlaşmasının taraflarında, 2016 genişlemesi dışında, 9,94'tür. TGP'de commodity oranının alt sınırı da bellidir: Zone 1'den Zone 6'ya asgari 0,0300, azami 0,2073 USD/Dth.

**Kullanım.** Her teslim edilen Dth için üç nakit kalem vardır. Commodity bedeli, TGP'de kompresör elektriğini ayrı taşıyan EPCR (electric power cost rate) ve FERC'in her mali yıl belirlediği birim bedeli taşıyan ACA (Annual Charge Adjustment). TGP'nin oran sayfaları "Rates stated above exclude the ACA Surcharge" der. Yani ACA ayrı eklenir, çift sayım olmaz.

**Yakıt ayni alınır.** Kompresörler gazın bir kısmını yakar, bir kısmı da kayıptır. Shipper bunu gaz olarak verir: alış noktasında teslimden fazla gaz sokar. TGP'de oran F&LR (fuel and losses) adını taşır ve Zone 1'den Zone 6'ya %3,95'tir. Bunun %0,05'i kayıptır. Oran mesafeyle artar: Zone 6 içinde %0,27, Zone 6'dan Zone 0'a %4,73. Displacement (ters yönde kâğıt üzerinde taşıma) hizmeti yalnız kaybı, yani %0,05'i öder.

**Yakıt yüzdesi nasıl belirlenir.** TGP oranı her yıl günceller, yeni oran 1 Nisan'da başlar. Taban dönem, geçerlilik tarihinden 3 ay önce biten 12 aydır. Boru hattı o dönemin yakıt ve kayıp miktarını alır, geçen dönemin fazla veya eksik toplamasını ekler ve hacme böler. Yakıt zonlara Dth-mil ile, kayıp Dth ile dağıtılır. Bu bir tracker'dır (otomatik takip mekanizması). Fazla toplanan gaz gelecek yılın oranını düşürür. Dayanağı 18 CFR 154.403'tür. Takvim hatta göre değişir: CIG taşıma yakıtı yüzdesini her 1 Nisan ve 1 Ekim'de yeniler (GT&C §13.1), SNG de FT yüzdelerini yılda iki kez günceller (GT&C §35.2).

**Akış kararı.** Rezervasyon ödenmiştir. Firm shipper'ın sorusu tek şeydir: teslim ile alış arasındaki fark, değişken taşıma maliyetini geçiyor mu? Çıkarım: hat dolu değilse iki noktanın farkı bu değişken maliyete yakın durabilir, çünkü hakkını tutan shipper fark bunu geçtiği sürece akıtır. Hat dolunca fark yükselir ve aradaki para kapasitenin değeri olur.

**Kapasite devri.** Boş firm hak satılabilir. Releasing shipper (devreden) kapasiteyi ilan eder, replacement shipper (devralan) teklif verir. Devralan boru hattına öder. Devredenin sözleşmesi bitmez. 18 CFR 284.8(f) açıktır: sözleşme "will remain in full force and effect" ve net gelir devredenin rezervasyon bedeline alacak yazılır.

- **Oran sınırı.** Bir yıl veya daha kısa devirde, devir, boru hattına yapılan bildirimden sonraki bir yıl içinde başlıyorsa oran sınırı yoktur (284.8(b)(2)). Daha uzun devirde sınır geçerlidir.
- **Tahsis.** Boru hattı kapasiteyi en yüksek orana verir (284.8(e)). TGP'de bunu "highest rate", "net revenue" veya "present value" yöntemiyle ölçer (GT&C Art. VI §1.6). Yöntemi devreden seçer. Önceden anlaşmalı (prearranged) teklif sahibi, daha yüksek teklifi eşleyebilir (§1.6(d)).
- **İhale istisnaları.** Asset manager (varlık yöneticisi) devirleri, perakende erişim pazarlamacılarına devirler, azami oranla bir yıldan uzun devirler ve 31 gün veya daha kısa devirler ihaleye çıkmaz (284.8(h)). 31 gün istisnasını aynı devralanla yenilemek için 28 günlük ara gerekir. Asset manager, asgari bir dönemin her gününde günlük hakkın %100'üne kadar gaz teslim etmeye veya almaya hazır olmalıdır. Bir yıla kadar devirde bu dönem beş aydır (155 gün), süre daha kısaysa sürenin tamamıdır.

## Hesap

Birimler USD ve Dth'dir. Tüm oran ve madde numaraları TGP'ye aittir. FERC kuralları ayrıca belirtilmiştir.

### Rezervasyon faturası ve oran yapısı

::: formul
$$Bill_{res} = MDQ \cdot R$$

$$r_{day} = R \cdot \frac{12}{365}, \qquad r_{100\%} = r_{day} + c$$

$$R^{max} = R^{base} + s^{res}, \qquad c^{max} = c^{base} + s^{com}$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $Bill_{res}$ | Aylık rezervasyon faturası | USD/ay | 18 CFR 284.7(e) |
| $MDQ$ | Sözleşme günlük miktarı | Dth/gün | Sözleşme |
| $R$ | Aylık rezervasyon oranı. Azami 16,0812 | USD/Dth-ay | TGP Sheets 14-16 |
| $r_{day}$ | Oranın günlük karşılığı | USD/Dth-gün | TGP Sheets 14-16 |
| $c$ | Commodity oranı. Azami 0,2073, asgari 0,0300 | USD/Dth | TGP Sheets 14-16 |
| $r_{100\%}$ | Sözleşme her gün tam kullanılınca birim oran (100% load factor rate). MDQ üstü izinli akışın oranı olan authorized overrun, 0,7359 ile buna yakındır | USD/Dth | TGP Sheets 14-16 |
| $R^{base}$, $c^{base}$ | Taban oranlar: 16,0460 ve 0,2059 | USD/Dth-ay, USD/Dth | TGP Sheets 14-16 |
| $s^{res}$, $s^{com}$ | Oranın içindeki ek bedeller: 0,0352 aylık ve 0,0014. Sheet 16 Not 4, PS/GHG ek bedelini günlük rezervasyonda 0,00116 ve commodity'de 0,0014 olarak verir | USD/Dth-ay, USD/Dth | TGP Sheet 16 Not 4 |

### Kullanım bedeli, yakıt ve akış testi

::: formul
$$R_q = \frac{D}{1-f}, \qquad F = R_q - D = D\,\frac{f}{1-f}$$

$$V = P_r\,\frac{f}{1-f} + c + e + a$$

$$\text{akıt, eğer } P_d - P_r > V$$

$$P^{all\text{-}in}_d = P_r + V + \frac{Bill_{res}}{D}$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $D$ | Teslim edilen miktar | Dth | Akış |
| $f$ | Yakıt ve kayıp oranı, alışın payı. Zone 1'den Zone 6'ya 0,0395 | kesir | TGP Sheet 32 (RP26-589-000) |
| $R_q$ | Alış noktasından sokulan miktar | Dth | Türetilmiş |
| $F$ | Boru hattının aldığı gaz | Dth | Türetilmiş |
| $P_r$, $P_d$ | Alış ve teslim noktası fiyatı | USD/Dth | Piyasa |
| $e$ | EPCR. Zone 1'den Zone 6'ya 0,0422 | USD/Dth | TGP Sheet 32 |
| $a$ | ACA birim bedeli. Her FERC mali yılı için belirlenir. FERC onu kendi sitesinde yayımlar, okunmadı. Bu derste temsilî 0,0015 kullanılır | USD/Dth | TGP GT&C Art. XXIV |
| $V$ | Teslim edilen Dth başına değişken taşıma maliyeti | USD/Dth | Türetilmiş |
| $P^{all\text{-}in}_d$ | Rezervasyon dahil teslim maliyeti | USD/Dth | Türetilmiş |

Burada $V$'nin ilk terimi yakıttır. Yakıtın faktörü $f$ değil, $f/(1-f)$'dir, çünkü oran alışa uygulanır, sen ise teslim edilen Dth başına ölçersin.

### Yakıt yüzdesi

::: formul
$$f = \frac{Q + B}{(Q + B) + V_{est}}$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $Q$ | Taban dönem yakıt ve kayıp miktarı | Dth | TGP GT&C Art. XXXVII §5 |
| $B$ | Ertelenmiş hesap bakiyesi. Eksi: fazla toplandı. Artı: eksik toplandı | Dth | TGP GT&C Art. XXXVII §5 |
| $V_{est}$ | Tahmini hacim (Estimated Volumes) | Dth | TGP GT&C Art. XXXVII §5 |

Payda yakıtı da içerir. $V_{est}$'i teslim hacmi gibi okursan, bu formül yukarıdaki $F/R_q$ ile aynı şeydir: oran alışın payıdır.

### Kapasite devri

::: formul
$$PV = r \cdot TQ \cdot \frac{(1+i)^n - 1}{i\,(1+i)^n}, \qquad n = \min(T,\ 1825)$$

$$NR = r \cdot T \cdot TQ, \qquad r^{month} = r \cdot \frac{365}{12}$$

$$Bill_{net} = Bill_{res} - \text{proceeds}$$

$$r^{*} \approx E[P_d - P_r] - V$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $r$ | Günlük rezervasyon teklifi | USD/Dth-gün | TGP GT&C Art. VI §1.6 |
| $TQ$ | Devredilen miktar | Dth/gün | TGP GT&C Art. VI §1.6 |
| $T$ | Süre | gün | TGP GT&C Art. VI §1.6 |
| $n$ | İskonto süresi, en çok 1.825 gün | gün | TGP GT&C Art. VI §1.6 |
| $i$ | Günlük faiz: yürürlükteki FERC faiz oranı / 365 | 1/gün | TGP GT&C Art. VI §1.6 |
| $PV$, $NR$ | Present value ve net revenue testleri | USD | TGP GT&C Art. VI §1.6 |
| $r^{month}$ | Teklifin aylık karşılığı | USD/Dth-ay | Türetilmiş |
| $Bill_{net}$ | Devir sonrası devredenin faturası | USD | 18 CFR 284.8(f) |
| $r^{*}$ | Akılcı teklifin ekonomik üst sınırı. Bu bir tarife kuralı değildir, bizim çerçevemizdir | USD/Dth-gün | Türetilmiş |

TGP, FERC faiz oranını 18 CFR 154.501(d)'den alır. Oran, çeyrek başlamadan önceki dördüncü, üçüncü ve ikinci ayın prime rate ortalamasıdır ve 0,01 puana yuvarlanır. 2026'nın dördüncü çeyreği için bu aylar Haziran, Temmuz ve Ağustos'tur: %6,75. 2027'nin ilk çeyreği için Eylül, Ekim ve Kasım'dır: %6,87, %7,00 ve %7,00, yani %6,96. İkisi de burada Federal Reserve serisinden hesaplandı.

### Piyasalar nasıl ayrılır

| Konu | Bir örnek | Başka örnek |
|---|---|---|
| Oran yapısı | TGP tam bir zondan zona matrisi fiyatlar | CIG tek bir TF-1 azamisi yayımlar: 7,4268 USD/Dth-ay ve 0,0095 USD/Dth commodity (2022-04-01'den geçerli sürüm) |
| Fiyat | TGP'nin Zone 1-Zone 6 azamisi: 16,0812 USD/Dth-ay | SNG'nin Dalton Utilities pazarlıklı oranı: 20,38 USD/Dth-ay, SNG'nin en yüksek FT azamisi 12,77'nin üstünde |
| Yakıt | TGP: her zon çifti için ayrı yüzde, yılda bir güncellenir. Zone 1'den Zone 6'ya %3,95 | CIG: tek sistem yüzdesi, %0,45 yakıt artı %0,33 kayıp (2026-10-01). EPNG (El Paso Natural Gas): %2,08 ana hat yakıtı artı %0,22 kayıp, havzaya göre ek yüzdeler (2026-01-01) |
| Elektrik | TGP: USD/Dth olarak ayrı EPCR satırı | EPNG: ayrı bedel, Permian Basin'de 0,0015 USD/Dth. CIG: maliyeti cash-out endeksiyle gaza çevirir ve kayıp yüzdesine ekler (GT&C §13.2) |
| Düzenleyici | Interstate: FERC Part 284 | Intrastate: eyalet düzenleyicisi, burada ele alınmaz |
| Değer | Devir kuralı interstate için ulusaldır | Devrin değeri yereldir: fark $V$'yi geçmezse devir para etmez |

### 2025 ve 2026'da ne değişti

| Tarih | Olay | Durum |
|---|---|---|
| 2026-04-01 | TGP F&LR ve EPCR oranları değişti (RP26-589-000) | Yürürlükte. Yıllık tracker başvurusu |
| 2026-05-27 | FERC, blanket certificate maliyet limitlerini yükseltmeyi önerdi (RM25-12-001) | FERC'in çevresel değerlendirmesini duyurduğu 2026-12-23'te hâlâ öneriydi. Oranları değil, inşaatı ilgilendirir |
| 2026-11-01 | TGP FT-A oranları değişti (RP26-1329-000) | Yürürlükte. Bu dersteki taban oranlar değişmedi; PS/GHG ek bedeli aylık 0,0352'ye ve commodity oranında 0,0014'e indi |

::: dikkat
Yakıtı $P_r \cdot f$ diye hesaplamak yanlıştır. Düşük fiyatta hata küçüktür: 2,68 USD/Dth'de 0,1059 yerine 0,1102. Asıl tuzak bu rakamı sabit sanmaktır. Yakıt gaz fiyatıyla büyür. 30,72 USD/Dth'de, yani EIA serisinde Henry Hub'ın 2026-01-23 spot değerinde, aynı yolda 1,2633 USD/Dth eder. Bu, tüm 100% load factor oranı olan 0,7360'ten fazladır. Taşıma maliyetini sabit tutan bir model fiyat sıçramasında teslim maliyetini eksik gösterir. Henry Hub burada yalnız fiyat düzeyi olarak kullanıldı, TGP alış noktasının fiyatı değildir.
:::

## Örnek

::: ornek
**Bu bir örnektir, gerçek shipper değildir.** Oranlar TGP'nin yürürlükteki Zone 1-Zone 6 FT-A ve yakıt oranlarıdır. Hacim, gaz fiyatları ve teklifler temsilîdir. ACA 0,0015 USD/Dth temsilîdir. Sayılar Python ile çalıştırıldı.

Shipper'ın MDQ'su 50.000 Dth/gün. Ay 30 gündür. Yük faktörü %80. Alış fiyatı 2,68 USD/Dth.

**Adım 1, oran yapısını kontrol et.** Taban: 16,0460 × 12 / 365 = 0,5275. Tarifenin günlük tabanı da 0,5275'tir. Azami: $r_{day}$ = 16,0812 × 12 / 365 = 0,5287. $r_{100\%}$ = 0,5287 + 0,2073 = 0,7360. Tarifedeki authorized overrun 0,7359'dir. Fark 0,0001 yuvarlama düzeyindedir. Ek bedeller: 16,0812 − 16,0460 = 0,0352 ve 0,2073 − 0,2059 = 0,0014.

**Adım 2, rezervasyon.** 50.000 × 16,0812 = 804.060 USD. Sıfır akışta da aynıdır.

**Adım 3, miktarlar.** $D$ = 50.000 × 0,8 × 30 = 1.200.000 Dth. $R_q$ = 1.200.000 / 0,9605 = 1.249.349,3 Dth. $F$ = 49.349,3 Dth. Bu yakıtın değeri 2,68 USD/Dth'de 132.256,12 USD'dir.

**Adım 4, nakit kullanım.** Commodity: 1.200.000 × 0,2073 = 248.760 USD. EPCR: 1.200.000 × 0,0422 = 50.640 USD. ACA: 1.200.000 × 0,0015 = 1.800 USD. Toplam 301.200 USD. Rezervasyonla birlikte nakit taşıma faturası 1.105.260 USD olur. Rezervasyon bunun %72,7'sidir, ayni yakıt hariç.

**Adım 5, değişken maliyet ve akış testi.**

$V$ = 2,68 × 0,041124 + 0,2073 + 0,0422 + 0,0015 = 0,1102 + 0,2073 + 0,0422 + 0,0015 = 0,3612 USD/Dth. Akış eşiği $P_d$ = 2,68 + 0,3612 = 3,0412 USD/Dth.

| $P_d$ (USD/Dth) | Fark | Fark − $V$ | Karar |
|---|---:|---:|---|
| 2,95 | 0,27 | −0,0912 | Akıtma |
| 3,05 | 0,37 | +0,0088 | Akıt |
| 3,40 | 0,72 | +0,3588 | Akıt |

3,05'te tam maliyet karşılanmaz. Ama akıtmak yine doğrudur. Ay sonucu akışla −793.516,12 USD, akışsız −804.060 USD olur. Akış 10.543,88 USD kazandırır.

**Adım 6, rezervasyon dahil maliyet.** 804.060 / 1.200.000 = 0,6701 USD/Dth. $P^{all\text{-}in}_d$ = 2,68 + 0,3612 + 0,6701 = 3,7113 USD/Dth. Kontrol: rezervasyon, nakit kullanım ve 1.249.349,3 Dth gaz toplam 4.453.516,12 USD eder. 1.200.000'e bölününce yine 3,7113 çıkar.

**Adım 7, yük faktörü.** Aynı sabit fatura daha az Dth'ye bölünür.

| Yük faktörü | Rezervasyon (USD/Dth) | Tam maliyet (USD/Dth) |
|---:|---:|---:|
| %100 | 0,5360 | 3,5773 |
| %80 | 0,6701 | 3,7113 |
| %50 | 1,0721 | 4,1133 |
| %20 | 2,6802 | 5,7214 |
| %5 | 10,7208 | 13,7620 |

%100 satırındaki 0,5360, Adım 1'in 0,5287'inden büyüktür. Sebep ayın uzunluğudur. Aylık oran 30 güne bölünür, ortalama ay ise 30,4167 gündür.

**Adım 8, gaz fiyatı değişince.**

| Alış fiyatı (USD/Dth) | Yakıt (USD/Dth) | $V$ (USD/Dth) |
|---:|---:|---:|
| 2,68 | 0,1102 | 0,3612 |
| 10,00 | 0,4112 | 0,6622 |
| 30,72 | 1,2633 | 1,5143 |

Oran aynı kalsa da $V$ dört katını geçer. Yol da önemlidir. 2,68 USD/Dth'de birim yakıt, displacement'ta 0,0013, Zone 6 içinde 0,0073, Zone 6'dan Zone 0'a 0,1331 USD/Dth olur.

**Adım 9, yakıt yüzdesi (ayrı temsilî veri).** $Q$ = 9.500.000 Dth, $B$ = −300.000 Dth, $V_{est}$ = 620.000.000 Dth.

$f$ = 9.200.000 / 629.200.000 = %1,4622. Bakiye olmasaydı %1,5091 çıkardı. Bakiye +300.000 Dth olsaydı %1,5560 çıkardı. Kontrol: 620.000.000 / (1 − 0,014622) = 629.200.000 Dth, yani fark 9.200.000 Dth'dir.

**Adım 10, devir teklifleri.** Faiz %6,75, yani $i$ = 0,0675 / 365 = 0,00018493. Süreler 1.825 günün altında, yani $n = T$. İskonto çarpanı 151 gün için 148,8976, 75 gün için 74,4754.

| Teklif | $r$ (USD/Dth-gün) | $TQ$ (Dth/gün) | $T$ (gün) | $r^{month}$ (USD/Dth-ay) | $NR$ (USD) | $PV$ (USD) |
|---|---:|---:|---:|---:|---:|---:|
| A | 0,30 | 50.000 | 151 | 9,1250 | 2.265.000 | 2.233.464 |
| B | 0,55 | 50.000 | 75 | 16,7292 | 2.062.500 | 2.048.075 |
| C | 0,42 | 30.000 | 151 | 12,7750 | 1.902.600 | 1.876.110 |

Highest rate testi B'yi seçer. Net revenue ve present value testleri A'yı seçer. Yani kazananı devredenin seçtiği yöntem belirler. B'nin 0,55'i azami günlük 0,5287'i aşar. Süre bir yılın altında olduğu için bu serbesttir.

**Adım 11, alacak.**

| Kazanan | Dönem faturası (USD) | Gelir (USD) | Net (USD) |
|---|---:|---:|---:|
| A (151 gün) | 3.991.662,25 | 2.265.000,00 | 1.726.662,25 borç |
| B (75 gün) | 1.982.613,70 | 2.062.500,00 | 79.886,30 fazla |

Dönem faturası 16,0812 × 50.000 × $T$ × 12 / 365'tir. A, faturanın %56,7'sini geri getirir. B faturayı aşar. TGP, devralana kestiği talep bedelinin tamamını devredene alacak yazar ve tarife bunu devredenin kendi faturasıyla sınırlamaz (GT&C Art. VI §1.11(i)). Pazarlıklı bir sözleşme başka türlü yazabilir: SNG'nin birkaç anlaşması, shipper'ın kendi oranını aşan gelirin yalnız yarısını alacak yazar (§2.7).

**Adım 12, teklif tavanı.** Beklenen fark 1,20 USD/Dth ise $r^{*}$ = 1,20 − 0,3612 = 0,8388 USD/Dth-gün. Aylık karşılığı 25,5131 USD/Dth-ay eder. Bu, azami oran olan 16,0812'nin üstündedir. Bir yıla kadar devirde bu da serbesttir.
:::

::: dikkat
Hub'lar arasındaki fark kapasitenin değeri değildir. Yayımlanan fiyatlar noktadadır, yani fark $V$'den öncedir. 1,20 USD/Dth fark bu yolda 0,8388 eder. Fark $V$'nin altındaysa kapasite o gün değersizdir, rezervasyon ise yine ödenir.
:::

## Veride nerede görürsün

::: veri
**Tarifeli oranlar.** Her boru hattının kendi tarife dosyasıdır. TGP'de Sheets 14-16 FT-A oranlarını, Sheet 32 F&LR ve EPCR oranlarını verir. Kaynak Kinder Morgan'ın yayın sitesidir. TGP dosyasının son sayfaları her sayfayı geçerlilik tarihi ve dosya numarasıyla listeler, yani neyin değiştiğini oradan görürsün.

**Yakıt yüzdesi.** Yıllık tracker başvurusu ve güncellenen Sheet 32'dir. 2026 başvurusu RP26-589-000'dur.

**Kapasite ve akış.** Her interstate boru hattının kendi EBB'si (electronic bulletin board) vardır. Tek bir ulusal EBB yoktur. 18 CFR 284.13(d)(1) şunları ister: alış noktalarında, ana hatta, teslim noktalarında ve depolamada müsait kapasite, her nokta için "total design capacity" ve "the amount scheduled". Örneğin TC Energy, hatlarını TC eConnects InfoPost'ta yayımlar.

**Sözleşmeler.** Üç ayda bir index of customers, yani firm müşteri listesi (18 CFR 284.13(c)). Pazarlıklı oranlar tarifede listelenebilir, SNG örneği gibi.

**Devirler.** Devir ilanları ve teklifler boru hattı sitesinde yayımlanır (18 CFR 284.8(d)). İhale istisnalı devirler ilk nomination'a kadar yayımlanır (284.8(h)(1)(v)). Sütun adlarını sitenin kendisinden oku.

**Görünmeyen.** Gerçek faturalar özeldir. Alış ve teslim fiyatı için hub fiyatları gerekir ve onlar $V$'den öncedir. ACA birim bedeli FERC sitesindedir ve okunmadı.
:::
