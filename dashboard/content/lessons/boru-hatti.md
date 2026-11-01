---
id: boru-hatti
track: gaz
title: "Boru hattı faturası: rezervasyon, yakıt, kapasite devri"
minutes: 30
status: taslak
as_of: 2026-11-01
labs: []
sources:
  - title: "Tennessee Gas Pipeline FERC NGA Gas Tariff, Sixth Revised Vol. 1, Sheets 14-16 (RP24-333-004, 2026-01-01'den geçerli)"
    url: "https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf"
    section: "FT-A oranları, Zone 1'den Zone 6'ya; Sheet 16 Not 4"
  - title: "Tennessee Gas Pipeline tarifesi, Sheet 32, Fuel and EPCR (RP26-589-000, 2026-04-01'den geçerli)"
    url: "https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf"
    section: "F&LR ve EPCR oranları"
  - title: "Tennessee Gas Pipeline tarifesi, General Terms and Conditions"
    url: "https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf"
    section: "Art. VI §1.6 (2014-05-22'de kabul edilen); Art. XXIV; Art. XXXVII §5"
  - title: "Colorado Interstate Gas Statement of Rates (2022-04-01'den geçerli sürüm)"
    url: "https://pipeline2.kindermorgan.com/Documents/PDFView.aspx?code=CIG&fname=CIG_EntireTariff.pdf"
    section: "TF-1 azami oranları"
  - title: "Southern Natural Gas negotiated rates (2026-07-31'de yayımlanan)"
    url: "https://pipeline2.kindermorgan.com/Documents/PDFView.aspx?code=SNG&fname=SNG_EntireTariff.pdf"
    section: "Shell, SLNG-FGT yolu"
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
  - title: "18 CFR 35.19a, FERC faiz oranı formülü"
    url: "https://www.law.cornell.edu/cfr/text/18/35.19a"
    section: "(a)(2)(iii)"
  - title: "FRED MPRIME, aylık prime rate (2026-11-01'de okundu)"
    url: "https://fred.stlouisfed.org/graph/fredgraph.csv?id=MPRIME&cosd=2025-01-01"
    section: "2026 Haziran, Temmuz, Ağustos"
  - title: "EIA Henry Hub günlük spot serisi (2026-10-28 yayını)"
    url: "https://www.eia.gov/dnav/ng/hist/rngwhhdD.htm"
    section: "2026-01-23 satırı"
  - title: "FERC NOPR, Revisions to the Blanket Certificate Program, RM25-12-001 (2026-05-27)"
    url: "https://www.federalregister.gov/documents/2026/05/27/2026-10498/revisions-to-the-blanket-certificate-program"
    section: "Maliyet limitleri önerisi"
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
  - q: "Devreden shipper 50.000 Dth/gün kapasiteyi 151 gün için 0,30 USD/Dth-gün ile devreder. Azami rezervasyon 16,0837 USD/Dth-ay. Bu 151 gün için boru hattına net borcu ne kalır?"
    choices: ["Sıfır, sözleşme yeni shipper'a geçti", "2.265.000 USD", "1.727.282,79 USD", "3.992.282,79 USD"]
    answer: 2
    why: "Sözleşme yürürlükte kalır, gelir fatura üstüne alacak yazılır. Fatura 16,0837 × 50.000 × 151 × 12 / 365 = 3.992.282,79 USD. Gelir 0,30 × 50.000 × 151 = 2.265.000 USD. Net 1.727.282,79 USD. Faturanın %56,7'si geri döner. 2.265.000 geliri borç sanır, 3.992.282,79 alacağı unutur."
---

ABD'de bir shipper (boru hattında taşıma hakkı tutan taraf) gaz taşımayı iki parçalı alır. Her ay sabit bir reservation charge (rezervasyon bedeli) öder, gaz aksın ya da akmasın. Üstüne akan her dekatherm için küçük bir kullanım bedeli öder ve yakıtı nakit değil gaz olarak verir. Bu yapı üç şeyi belirler. Sabit parça batık maliyettir, bu yüzden akıtma kararı yalnız değişken parçaya bakar. Yakıt gaz olarak alındığı için taşıma maliyeti gaz fiyatıyla birlikte yükselir. Kullanılmayan firm kapasite ise capacity release (kapasite devri) ile satılabilir ve bu satış bir yıla kadar oran sınırı tanımaz. Santralin teslim gaz maliyeti ve iki hub arasındaki fark bu hesaptan çıkar. Bu ders faturayı kuruşuna kadar kurar, yakıt yüzdesinin nasıl belirlendiğini gösterir ve devir tekliflerini tarifenin testleriyle sıralar.

## Nasıl çalışır

**Kapsam.** Federal düzenleyici FERC'in 18 CFR Part 284 kuralları eyaletler arası (interstate) boru hatlarını bağlar. Eyalet içi (intrastate) hatlar eyalet düzenleyicilerine bağlıdır ve burada ele alınmaz. Oranlar ve usuller her boru hattının kendi tarifesindedir. Bu ders Tennessee Gas Pipeline'ı (TGP) ve onun FT-A firm taşıma oran tablosunu örnek alır. Bunlar TGP'nin rakamlarıdır, ulusal kural değildir.

**Birim ve sözleşme.** Fatura Dth (dekatherm) ile yazılır. Sektörde 1 Dth = 1 MMBtu kabul edilir. Firm sözleşmenin ana büyüklüğü MDQ'dur (Maximum Daily Quantity), yani shipper'ın günlük hakkı.

**Rezervasyon.** Hat bir kez yapılınca maliyeti büyük ölçüde sabittir. Kural bunu faturaya yansıtır. Bir reservation fee alınıyorsa, FERC başka türlü izin vermedikçe firm hizmetin "all fixed costs" kalemini karşılamalıdır (18 CFR 284.7(e)). Fatura MDQ üzerinden kesilir. Akış sıfırsa da aynıdır, çünkü shipper hakkın kendisini ödemektedir.

**Azami oran bir tavandır.** Tarifedeki oran tavandır, tek fiyat değildir. Pazarlıklı (negotiated) oranlar da vardır. Örneğin SNG, SLNG-FGT yolunda Shell için 12,77 USD/Dth-ay listeler. TGP'de commodity oranının alt sınırı da bellidir: Zone 1'den Zone 6'ya asgari 0,0300, azami 0,2075 USD/Dth.

**Kullanım.** Her teslim edilen Dth için üç nakit kalem vardır. Commodity bedeli, TGP'de kompresör elektriğini ayrı taşıyan EPCR (electric power cost rate) ve FERC'in her mali yıl belirlediği birim bedeli taşıyan ACA (Annual Charge Adjustment). TGP'nin oran sayfaları "Rates stated above exclude the ACA Surcharge" der. Yani ACA ayrı eklenir, çift sayım olmaz.

**Yakıt ayni alınır.** Kompresörler gazın bir kısmını yakar, bir kısmı da kayıptır. Shipper bunu gaz olarak verir: alış noktasında teslimden fazla gaz sokar. TGP'de oran F&LR (fuel and losses) adını taşır ve Zone 1'den Zone 6'ya %3,95'tir. Bunun %0,05'i kayıptır. Oran mesafeyle artar: Zone 6 içinde %0,27, Zone 6'dan Zone 0'a %4,73. Displacement (ters yönde kâğıt üzerinde taşıma) hizmeti yalnız kaybı, yani %0,05'i öder.

**Yakıt yüzdesi nasıl belirlenir.** TGP oranı her yıl günceller, yeni oran 1 Nisan'da başlar. Taban dönem, geçerlilik tarihinden 3 ay önce biten 12 aydır. Boru hattı o dönemin yakıt ve kayıp miktarını alır, geçen dönemin fazla veya eksik toplamasını ekler ve hacme böler. Yakıt zonlara Dth-mil ile, kayıp Dth ile dağıtılır. Bu bir tracker'dır (otomatik takip mekanizması). Fazla toplanan gaz gelecek yılın oranını düşürür. Dayanağı 18 CFR 154.403'tür. Bazı boru hatları yakıtı takip eder, bazıları taban orana gömer. Burada yalnız TGP mekanizması okundu.

**Akış kararı.** Rezervasyon ödenmiştir. Firm shipper'ın sorusu tek şeydir: teslim ile alış arasındaki fark, değişken taşıma maliyetini geçiyor mu? Çıkarım: hat dolu değilse iki noktanın farkı bu değişken maliyete yakın durabilir, çünkü hakkını tutan shipper fark bunu geçtiği sürece akıtır. Hat dolunca fark yükselir ve aradaki para kapasitenin değeri olur.

**Kapasite devri.** Boş firm hak satılabilir. Releasing shipper (devreden) kapasiteyi ilan eder, replacement shipper (devralan) teklif verir. Devralan boru hattına öder. Devredenin sözleşmesi bitmez. 18 CFR 284.8(f) açıktır: sözleşme "will remain in full force and effect" ve net gelir devredenin rezervasyon bedeline alacak yazılır.

- **Oran sınırı.** Bir yıl veya daha kısa devirde, devir bildirimden sonraki bir yıl içinde başlıyorsa oran sınırı yoktur (284.8(b)(2)). Daha uzun devirde sınır geçerlidir.
- **Tahsis.** Boru hattı kapasiteyi en yüksek orana verir (284.8(e)). TGP'de bunu "highest rate", "net revenue" veya "present value" yöntemiyle ölçer (GT&C Art. VI §1.6). Yöntemi devreden seçer. Önceden anlaşmalı (prearranged) teklif sahibi, daha yüksek teklifi eşleyebilir (§1.6(d)).
- **İhale istisnaları.** Asset manager (varlık yöneticisi) devirleri, perakende erişim pazarlamacılarına devirler, azami oranla bir yıldan uzun devirler ve 31 gün veya daha kısa devirler ihaleye çıkmaz (284.8(h)). 31 gün istisnasını yenilemek için 28 günlük ara gerekir. Asset manager, günlük hakkın %100'üne kadar, en az beş ay veya 155 gün boyunca her gün geri çağrılabilir olmalıdır.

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
| $R$ | Aylık rezervasyon oranı. Azami 16,0837 | USD/Dth-ay | TGP Sheets 14-16 |
| $r_{day}$ | Oranın günlük karşılığı | USD/Dth-gün | TGP Sheets 14-16 |
| $c$ | Commodity oranı. Azami 0,2075, asgari 0,0300 | USD/Dth | TGP Sheets 14-16 |
| $r_{100\%}$ | Sözleşme her gün tam kullanılınca birim oran (100% load factor rate). MDQ üstü izinli akışın oranı olan authorized overrun, 0,7361 ile buna yakındır | USD/Dth | TGP Sheets 14-16 |
| $R^{base}$, $c^{base}$ | Taban oranlar: 16,0460 ve 0,2059 | USD/Dth-ay, USD/Dth | TGP Sheets 14-16 |
| $s^{res}$, $s^{com}$ | Oranın içindeki ek bedeller: 0,0377 aylık ve 0,0016. Sheet 16 Not 4, PS/GHG ek bedelini günlük rezervasyonda 0,0012 ve commodity'de 0,0016 olarak verir | USD/Dth-ay, USD/Dth | TGP Sheet 16 Not 4 |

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
| $a$ | ACA birim bedeli. Her FERC mali yılı için belirlenir. Bu derste temsilî 0,0015 kullanılır, gerçek değer okunamadı | USD/Dth | TGP GT&C Art. XXIV |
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

FERC faiz oranı burada okunmadı, formülle hesaplandı. 18 CFR 35.19a(a)(2)(iii)'e göre 2026'nın dördüncü çeyreği için oran, Haziran, Temmuz ve Ağustos 2026 prime rate ortalamasıdır: %6,75. Oranı çeyrek başında yeniden kontrol et.

### Piyasalar nasıl ayrılır

| Konu | Bir örnek | Başka örnek |
|---|---|---|
| Oran yapısı | TGP tam bir zondan zona matrisi fiyatlar | CIG tek bir TF-1 azamisi yayımlar: 7,4268 USD/Dth-ay ve 0,0095 USD/Dth commodity (2022-04-01'den geçerli sürüm) |
| Fiyat | Tarife azamisi tavandır | SNG pazarlıklı oran listeler: 12,77 USD/Dth-ay |
| Yakıt | TGP tracker ile her yıl günceller | Bazı boru hatları yakıtı taban orana gömer |
| Elektrik | TGP elektriği ayrı EPCR satırıyla geçirir | CIG ve EPNG kendi yakıt bölümlerini kullanır, ayrıntıları okunmadı |
| Düzenleyici | Interstate: FERC Part 284 | Intrastate: eyalet düzenleyicisi, oranlar okunmadı |
| Değer | Devir kuralı interstate için ulusaldır | Devrin değeri yereldir: fark $V$'yi geçmezse devir para etmez |

### 2025 ve 2026'da ne değişti

| Tarih | Olay | Durum |
|---|---|---|
| 2026-01-01 | TGP FT-A oranları değişti (RP24-333-004) | Yürürlükte. Sebebi okunmadı |
| 2026-04-01 | TGP F&LR ve EPCR oranları değişti (RP26-589-000) | Yürürlükte. Yıllık tracker başvurusu |
| 2026-05-27 | FERC, blanket certificate maliyet limitlerini yükseltmeyi önerdi (RM25-12-001) | Öneri. Oranları değil, inşaatı ilgilendirir. Kesinleşip kesinleşmediği doğrulanmadı |

::: dikkat
Yakıtı $P_r \cdot f$ diye hesaplamak yanlıştır. Düşük fiyatta hata küçüktür: 2,68 USD/Dth'de 0,1059 yerine 0,1102. Asıl tuzak bu rakamı sabit sanmaktır. Yakıt gaz fiyatıyla büyür. 30,72 USD/Dth'de, yani EIA serisinde Henry Hub'ın 2026-01-23 spot değerinde, aynı yolda 1,2633 USD/Dth eder. Bu, tüm 100% load factor oranı olan 0,7363'ten fazladır. Taşıma maliyetini sabit tutan bir model fiyat sıçramasında teslim maliyetini eksik gösterir. Henry Hub burada yalnız fiyat düzeyi olarak kullanıldı, TGP alış noktasının fiyatı değildir.
:::

## Örnek

::: ornek
**Bu bir örnektir, gerçek shipper değildir.** Oranlar TGP'nin yürürlükteki Zone 1-Zone 6 FT-A ve yakıt oranlarıdır. Hacim, gaz fiyatları ve teklifler temsilîdir. ACA 0,0015 USD/Dth temsilîdir. Sayılar Python ile çalıştırıldı.

Shipper'ın MDQ'su 50.000 Dth/gün. Ay 30 gündür. Yük faktörü %80. Alış fiyatı 2,68 USD/Dth.

**Adım 1, oran yapısını kontrol et.** Taban: 16,0460 × 12 / 365 = 0,5275. Tarifenin günlük tabanı da 0,5275'tir. Azami: $r_{day}$ = 16,0837 × 12 / 365 = 0,5288. $r_{100\%}$ = 0,5288 + 0,2075 = 0,7363. Tarifedeki authorized overrun 0,7361'dir. Fark 0,0002 yuvarlama düzeyindedir. Ek bedeller: 16,0837 − 16,0460 = 0,0377 ve 0,2075 − 0,2059 = 0,0016.

**Adım 2, rezervasyon.** 50.000 × 16,0837 = 804.185 USD. Sıfır akışta da aynıdır.

**Adım 3, miktarlar.** $D$ = 50.000 × 0,8 × 30 = 1.200.000 Dth. $R_q$ = 1.200.000 / 0,9605 = 1.249.349,3 Dth. $F$ = 49.349,3 Dth. Bu yakıtın değeri 2,68 USD/Dth'de 132.256,12 USD'dir.

**Adım 4, nakit kullanım.** Commodity: 1.200.000 × 0,2075 = 249.000 USD. EPCR: 1.200.000 × 0,0422 = 50.640 USD. ACA: 1.200.000 × 0,0015 = 1.800 USD. Toplam 301.440 USD. Rezervasyonla birlikte nakit taşıma faturası 1.105.625 USD olur. Rezervasyon bunun %72,7'sidir, ayni yakıt hariç.

**Adım 5, değişken maliyet ve akış testi.**

$V$ = 2,68 × 0,041124 + 0,2075 + 0,0422 + 0,0015 = 0,1102 + 0,2075 + 0,0422 + 0,0015 = 0,3614 USD/Dth. Akış eşiği $P_d$ = 2,68 + 0,3614 = 3,0414 USD/Dth.

| $P_d$ (USD/Dth) | Fark | Fark − $V$ | Karar |
|---|---:|---:|---|
| 2,95 | 0,27 | −0,0914 | Akıtma |
| 3,05 | 0,37 | +0,0086 | Akıt |
| 3,40 | 0,72 | +0,3586 | Akıt |

3,05'te tam maliyet karşılanmaz. Ama akıtmak yine doğrudur. Ay sonucu akışla −793.881,12 USD, akışsız −804.185 USD olur. Akış 10.303,88 USD kazandırır.

**Adım 6, rezervasyon dahil maliyet.** 804.185 / 1.200.000 = 0,6702 USD/Dth. $P^{all\text{-}in}_d$ = 2,68 + 0,3614 + 0,6702 = 3,7116 USD/Dth. Kontrol: rezervasyon, nakit kullanım ve 1.249.349,3 Dth gaz toplam 4.453.881,12 USD eder. 1.200.000'e bölününce yine 3,7116 çıkar.

**Adım 7, yük faktörü.** Aynı sabit fatura daha az Dth'ye bölünür.

| Yük faktörü | Rezervasyon (USD/Dth) | Tam maliyet (USD/Dth) |
|---:|---:|---:|
| %100 | 0,5361 | 3,5775 |
| %80 | 0,6702 | 3,7116 |
| %50 | 1,0722 | 4,1137 |
| %20 | 2,6806 | 5,7220 |
| %5 | 10,7225 | 13,7639 |

%100 satırındaki 0,5361, Adım 1'in 0,5288'inden büyüktür. Sebep ayın uzunluğudur. Aylık oran 30 güne bölünür, ortalama ay ise 30,4167 gündür.

**Adım 8, gaz fiyatı değişince.**

| Alış fiyatı (USD/Dth) | Yakıt (USD/Dth) | $V$ (USD/Dth) |
|---:|---:|---:|
| 2,68 | 0,1102 | 0,3614 |
| 10,00 | 0,4112 | 0,6624 |
| 30,72 | 1,2633 | 1,5145 |

Oran aynı kalsa da $V$ dört katını geçer. Yol da önemlidir. 2,68 USD/Dth'de birim yakıt, displacement'ta 0,0013, Zone 6 içinde 0,0073, Zone 6'dan Zone 0'a 0,1331 USD/Dth olur.

**Adım 9, yakıt yüzdesi (ayrı temsilî veri).** $Q$ = 9.500.000 Dth, $B$ = −300.000 Dth, $V_{est}$ = 620.000.000 Dth.

$f$ = 9.200.000 / 629.200.000 = %1,4622. Bakiye olmasaydı %1,5091 çıkardı. Bakiye +300.000 Dth olsaydı %1,5560 çıkardı. Kontrol: 620.000.000 / (1 − 0,014622) = 629.200.000 Dth, yani fark 9.200.000 Dth'dir.

**Adım 10, devir teklifleri.** Faiz %6,75, yani $i$ = 0,0675 / 365 = 0,00018493. Süreler 1.825 günün altında, yani $n = T$. İskonto çarpanı 151 gün için 148,8976, 75 gün için 74,4754.

| Teklif | $r$ (USD/Dth-gün) | $TQ$ (Dth/gün) | $T$ (gün) | $r^{month}$ (USD/Dth-ay) | $NR$ (USD) | $PV$ (USD) |
|---|---:|---:|---:|---:|---:|---:|
| A | 0,30 | 50.000 | 151 | 9,1250 | 2.265.000 | 2.233.464 |
| B | 0,55 | 50.000 | 75 | 16,7292 | 2.062.500 | 2.048.075 |
| C | 0,42 | 30.000 | 151 | 12,7750 | 1.902.600 | 1.876.110 |

Highest rate testi B'yi seçer. Net revenue ve present value testleri A'yı seçer. Yani kazananı devredenin seçtiği yöntem belirler. B'nin 0,55'i azami günlük 0,5288'i aşar. Süre bir yılın altında olduğu için bu serbesttir.

**Adım 11, alacak.**

| Kazanan | Dönem faturası (USD) | Gelir (USD) | Net (USD) |
|---|---:|---:|---:|
| A (151 gün) | 3.992.282,79 | 2.265.000,00 | 1.727.282,79 borç |
| B (75 gün) | 1.982.921,92 | 2.062.500,00 | 79.578,08 fazla |

Dönem faturası 16,0837 × 50.000 × $T$ × 12 / 365'tir. A, faturanın %56,7'sini geri getirir. B faturayı aşar. Notlar bu fazlanın nasıl ödendiğini doğrulamadı.

**Adım 12, teklif tavanı.** Beklenen fark 1,20 USD/Dth ise $r^{*}$ = 1,20 − 0,3614 = 0,8386 USD/Dth-gün. Aylık karşılığı 25,5070 USD/Dth-ay eder. Bu, azami oran olan 16,0837'nin üstündedir. Bir yıla kadar devirde bu da serbesttir.
:::

::: dikkat
Hub'lar arasındaki fark kapasitenin değeri değildir. Yayımlanan fiyatlar noktadadır, yani fark $V$'den öncedir. 1,20 USD/Dth fark bu yolda 0,8386 eder. Fark $V$'nin altındaysa kapasite o gün değersizdir, rezervasyon ise yine ödenir.
:::

## Veride nerede görürsün

::: veri
**Tarifeli oranlar.** Her boru hattının kendi tarife dosyasıdır. TGP'de Sheets 14-16 FT-A oranlarını, Sheet 32 F&LR ve EPCR oranlarını verir. Kaynak Kinder Morgan'ın yayın sitesidir. Dosyada HEAD isteği 404 döndü, aralıklı GET çalıştı. FERC'in `etariff.ferc.gov` sitesi notlarda zaman aşımına uğradı.

**Yakıt yüzdesi.** Yıllık tracker başvurusu ve güncellenen Sheet 32'dir. 2026 başvurusu RP26-589-000'dur. EIA boru hattı yakıt oranlarını yayımlamaz.

**Kapasite ve akış.** Her interstate boru hattının kendi EBB'si (electronic bulletin board) vardır. Tek bir ulusal EBB yoktur. 18 CFR 284.13(d)(1) şunları ister: alış noktalarında, ana hatta, teslim noktalarında ve depolamada müsait kapasite, her nokta için "total design capacity" ve "the amount scheduled". Örnek siteler Enbridge InfoPost ve TC eConnects InfoPost'tur.

**Sözleşmeler.** Üç ayda bir index of customers, yani firm müşteri listesi (18 CFR 284.13(c)). Pazarlıklı oranlar tarifede listelenebilir, SNG örneği gibi.

**Devirler.** Devir ilanları ve teklifler boru hattı sitesinde yayımlanır (18 CFR 284.8(d)). İhale istisnalı devirler ilk nomination'a kadar yayımlanır (284.8(h)(1)(v)). Sütun adları notlarda yoktur, sitede kendin oku.

**Görünmeyen.** Gerçek faturalar özeldir. Alış ve teslim fiyatı için hub fiyatları gerekir ve onlar $V$'den öncedir. ACA birim bedeli FERC sitesindedir, burada okunamadı.
:::
