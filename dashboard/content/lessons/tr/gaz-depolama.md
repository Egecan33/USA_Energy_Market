---
id: gaz-depolama
track: gaz
title: "Depolama değeri: intrinsic ve extrinsic"
minutes: 30
status: dogrulandi
as_of: 2026-12-28
labs: []
sources:
  - title: "Tennessee Gas Pipeline FERC tarifesi, Rate Schedule FS (2026-04-01'den geçerli)"
    url: "https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf"
    section: "Sheet 61 (Docket RP26-589-000, düzenleme tarihi 2026-02-27); Rate Schedule FS §3.4, §4.1, §4.3, §5.1"
  - title: "EIA WNGSR geçmiş dosyası, beş yıllık istatistik ve standart hata dosyası (2026-12-23 yayını)"
    url: "https://ir.eia.gov/ngs/ngshistory.xls"
    section: "2026-10-16 ve 2026-10-23 haftaları; ngsstats.xls ve cvhistory.xls aynı klasördedir"
  - title: "EIA WNGSR metodolojisi (son güncelleme 2018-09-10)"
    url: "https://ir.eia.gov/ngs/methodology.html"
    section: "Örneklem, tahmin, beş yıllık ortalama"
  - title: "EIA WNGSR revizyon politikası (son güncelleme 2017-01-26)"
    url: "https://ir.eia.gov/ngs/revisions.html"
    section: "4 Bcf ve 10 Bcf eşikleri"
  - title: "EIA WNGSR notları"
    url: "https://ir.eia.gov/ngs/notes.html"
    section: "Implied flow ve yeniden sınıflandırma"
  - title: "EIA Short-Term Energy Outlook, Ekim 2026"
    url: "https://www.eia.gov/outlooks/steo/archives/oct26.pdf"
    section: "Natural gas prices: Nisan 2027 ve Aralık 2027 tahmini"
  - title: "EIA, The Basics of Underground Natural Gas Storage"
    url: "https://www.eia.gov/naturalgas/storage/basics/"
    section: "Depo tipleri, çevrim hızı"
  - title: "18 CFR 284.501-284.503, depolama için market-based rate"
    url: "https://www.law.cornell.edu/cfr/text/18/284.503"
    section: "Başvuru koşulu"
  - title: "EIA Today in Energy, depolama kapasitesi (2026-06-03)"
    url: "https://www.eia.gov/todayinenergy/detail.php?id=67745"
    section: "Lower 48 tasarım kapasitesi"
  - title: "EIA Today in Energy, Winter Storm Fern (2026)"
    url: "https://www.eia.gov/todayinenergy/detail.php?id=67124"
    section: "2026-01-30 ile biten haftada 360 Bcf çekiş"
  - title: "EIA Today in Energy (2026-04-28)"
    url: "https://www.eia.gov/todayinenergy/detail.php?id=67604"
    section: "Henry Hub ve bol depo stoku"
  - title: "Löhndorf ve Wozabal 2017, Gas Storage Valuation in Incomplete Markets"
    url: "https://optimization-online.org/wp-content/uploads/2017/02/5863.pdf"
    section: "Giriş ve §2.3: intrinsic, rolling intrinsic"
  - title: "Abudurexiti, He, Hu ve Sayit 2024, arXiv:2109.05431v3"
    url: "https://arxiv.org/pdf/2109.05431"
    section: "Appendix A, denklem 67-68: Kirk formülü ve Margrabe"
  - title: "Secomandi 2010, Management Science 56:449-467"
    url: "https://doi.org/10.1287/mnsc.1090.1049"
    section: "Intrinsic yöntem. Kayıt DOI ile doğrulandı, metin okunmadı"
  - title: "Lai, Margot ve Secomandi 2010, Operations Research 58:564-582"
    url: "https://doi.org/10.1287/opre.1090.0768"
    section: "Rolling intrinsic. Kayıt DOI ile doğrulandı, metin okunmadı"
  - title: "Boogert ve de Jong 2008, Journal of Derivatives 15:81-98"
    url: "https://doi.org/10.3905/jod.2008.702507"
    section: "Monte Carlo değerleme. Kayıt DOI ile doğrulandı, metin okunmadı"
  - title: "Margrabe 1978, Journal of Finance 33:177-186"
    url: "https://doi.org/10.1111/j.1540-6261.1978.tb03397.x"
    section: "Değişim opsiyonu. Kayıt DOI ile doğrulandı, metin okunmadı"
quiz:
  - q: "Ders örneğindeki ratchet geçerli: aylık çekiş tavanı 100.000 + 0,35 × önceki ay sonu stok. Stok 600.000 Dth. İki ayda en çok kaç Dth çekersin?"
    choices: ["620.000 Dth", "600.000 Dth", "511.500 Dth", "410.000 Dth"]
    answer: 2
    why: "İlk ay tavan 100.000 + 0,35 × 600.000 = 310.000'dir. Stok 290.000'e iner. İkinci ay tavan 100.000 + 0,35 × 290.000 = 201.500'dür. Toplam 511.500 eder, 88.500 Dth depoda kalır. 620.000 tavanı sabit sanır. Oysa tavan, çektikçe düşer. Örnekteki planın Aralık'ta çekişe erken başlamasının nedeni budur."
  - q: "Örnekte intrinsic değer 1,0769 USD/Dth. Tüm aylarda 1 Dth ek kapasitenin toplam değeri 0,7933 USD/Dth. Biri aynı ratchet'lerle ek kapasiteyi 0,90 USD/Dth'ye kiralıyor. Yalnız intrinsic'e bakarsan ne yaparsın?"
    choices: ["Kiralarsın, çünkü 1,0769 > 0,90", "Kiralamazsın, çünkü ek Dth 0,7933 getirir ve 0,1067 kaybettirir", "Kiralarsın, çünkü sabit ücretler LP'nin dışındadır", "Kayıtsız kalırsın, çünkü ikisi de aynı planı üretir"]
    answer: 1
    why: "1,0769 ortalamadır, karar ise marjinal değere bakar. Ratchet'ler bağlayıcı olduğu için ek Dth ilk Dth kadar çevrilemez. 0,7933 − 0,90 = −0,1067 olur. Extrinsic bu kararı değiştirebilir, ama önce ayrıca hesaplanmalıdır. Ay bazında ayrım (Ekim ve Kasım) tek değildir. Yalnız toplam 0,7933 sağlamdır."
  - q: "Rolling intrinsic sonucu 1.159.038 USD, standart hata 8.106 USD. Intrinsic 1.076.868 USD, yani belirlidir. Extrinsic için hangi cümle doğrudur?"
    choices: ["Extrinsic tam 82.169 USD'dir ve hedge ile kilitlenmiştir", "Yaklaşık iki standart hata bandı 65.958 ile 98.381 USD'dir. Aylık adım günlük esnekliği görmediği için yüksek çevrimli depoda düşük tahmindir", "Extrinsic negatif olabilir, çünkü bant sıfırı kapsar", "Standart hata iki katına çıkarılır, çünkü iki sayı çıkarılıyor"]
    answer: 1
    why: "Intrinsic belirlidir, yani farkın belirsizliği yalnız Monte Carlo'dan gelir. Bant 82.169 ± 2 × 8.106, yani yuvarlanmamış girdilerle 65.958 ile 98.381 USD eder. Bağımsız bir denetim 1.500 çiftle 1.154.933 buldu, bu da 78.065 extrinsic demektir ve bant içindedir. Extrinsic kilitli değildir, spread'leri işleyerek kazanılır. Model aylık adımlı olduğu için salt cavern'in kullanabildiği günlük esnekliği ölçmez."
  - q: "Yaz bacağı 3,00, kış bacağı 4,00 USD/Dth. Injection ve withdrawal ücreti 0,0087, fuel payı 0,0104, faiz %5, vade 0,5 yıl. Kirk sonucu 1,0319. Time value kaçtır?"
    choices: ["0,0566", "0,0805", "0,1040", "0,0486"]
    answer: 2
    why: "K = 0,0087 + 0,0087 + 0,0104 × 3,00 = 0,0486. İskontolu intrinsic e^(−0,05 × 0,5) × (4,00 − 3,00 − 0,0486) = 0,9279 eder. 1,0319 − 0,9279 = 0,1040. 0,0805 intrinsic'i iskontolamayı unutur. 0,0566 K'yı unutur. 0,0486 K'nın kendisidir. Opsiyonla aynı tabanda kıyaslamazsan time value yanlış çıkar."
  - q: "Bir haftada stok 3.050 Bcf'ten 3.100 Bcf'e çıkıyor. Aynı hafta base gas'tan working gas'a 6 Bcf raporlanabilir yeniden sınıflandırma var. Gerçek enjeksiyonu ne gösterir?"
    choices: ["Net change, 50 Bcf", "Implied flow, 44 Bcf", "Implied flow, 56 Bcf", "Net change, 44 Bcf"]
    answer: 1
    why: "Net change stok farkıdır, 50 Bcf. Implied flow bundan raporlanabilir yeniden sınıflandırmayı çıkarır: 50 − 6 = 44 Bcf. Hiç gaz akmadan stok 6 Bcf artmış görünür. Piyasa beklentisini implied flow ile kıyasla. EIA yeniden sınıflandırmayı 4 Bcf ve üzerindeyse raporlar."
---

Gaz depolama, gazı ucuz aylarda yeraltına basıp pahalı aylarda geri çekme işidir. ABD'de Lower 48 (kıta eyaletleri) tasarım kapasitesi Kasım 2025'te 4.683 Bcf'ti. Bir depolama kontratının değeri iki parçadır. Intrinsic value (içsel değer), bugünkü forward eğrisinden kilitleyebileceğin kârdır. Extrinsic value (dışsal değer), eğri hareket ettikçe planı yeniden kurmanın eklediği beklenen kârdır. Bu ders ikisini de sayıya indirir. Elektrik okuru için konu şuradan önemlidir: gaz fiyatı güç fiyatına heat rate üzerinden geçer, haftalık stok verisi de gaz eğrisini yeniden kurar. Stok aynı zamanda kışın tamponudur. Winter Storm Fern döneminde, 2026-01-30 ile biten haftada, stok rekor 360 Bcf düştü.

## Nasıl çalışır

**Varlık.** Working gas (çalışan gaz), depodan çekilebilir gazdır. Base gas ise basıncı tutmak için içeride kalan gazdır. 2026-10-23'te working gas 3.724 Bcf idi. Bu, tasarım kapasitesinin yaklaşık %79,5'idir. Gerçek kullanılabilen tepe, yani demonstrated peak, genelde tasarımın altında kalır.

**İki depo tipi.** Salt cavern (tuz mağarası) hızlı çevrilir. Depleted reservoir (tükenmiş rezervuar) yavaş çevrilir. EIA'nın anlatımına göre mağaralar yılda birkaç kez doldurulup boşaltılabilir. Veri de bunu gösterir. 2026-10-23 haftasında South Central salt stoku 251'den 274 Bcf'e çıktı, yani bir haftada %9,2 arttı. Nonsalt stok %2,2 arttı.

**Kim ne kazanır.** Depo sahibi sabit kira alır. Kapasiteyi tutan taraf (holder veya lessee) spread'i, yani aylar arası fiyat farkını kazanır. Rate Schedule FS (Firm Storage), bir boru hattının filed (FERC'e dosyalanmış) firm depolama tarifesidir. TGP'de (Tennessee Gas Pipeline) iki sabit kalem, iki değişken kalem ve gazla ödenen bir yakıt payı vardır.

- **Space:** tutulan alan için aylık ücret.
- **Deliverability:** günlük çekiş hakkı için aylık ücret. MDWQ, en yüksek günlük çekiş miktarıdır.
- **Injection ve withdrawal:** basılan ve çekilen her Dth için ücret.
- **F&LR (yakıt ve kayıp payı):** enjeksiyonda alıkonan gaz payı. Nakit değil, gazın kendisiyle ödenir.

**Intrinsic.** Bugünkü forward eğrisine bakarsın. Hangi ay ne kadar basıp ne kadar çekeceğini bir linear program (LP, doğrusal program) ile bulursun. Sonra yaz aylarını alır, kış aylarını satarsın. Plan hedge edilirse kâr büyük ölçüde kilitlenir. Yapı bir batarya arbitrajına benzer: stok, şarj durumudur. $1-\phi$ ise enjeksiyon verimidir. Fark, adımın ay olması ve sınırların stoka bağlı olmasıdır.

**Ratchet.** Ratchet, hızın stokla değişmesidir. Depo doldukça basmak yavaşlar. Boşaldıkça çekmek yavaşlar. Bu yüzden plan "en ucuzda al, en pahalıda sat" değildir. Ratchet'ler kontrata özeldir ve bu dersteki doğrusal ratchet'ler temsilidir. TGP'nin FS tarifesi başka biçimdedir. Enjeksiyon, stok ne olursa olsun günde kapasitenin 1/150'siyle sınırlıdır. Conditional Deliverability alan shipper'ın üç çekiş kademesi vardır. Kademe, kapasitenin %30'unda ve %20'sinde değişir.

**Extrinsic.** Yarın eğri oynar. Yaz ile kış arasındaki fark açılır ya da kapanır. Holder eski hedge'i kapatıp yeni plana geçer. Rolling intrinsic (yuvarlanan içsel) yöntemi bunu taklit eder. Her ay eğri güncellenir, LP kalan aylar için yeniden çözülür, yalnız o ayın kararı uygulanır. Eski plan yeni eğride de geçerlidir. Yani yeniden çözmek planın değerini düşüremez. Forward'lar fiyatlama ölçüsünde martingale ise eski planın beklenen değeri intrinsic'e eşittir. Bu iki gerçek birlikte $V_{RI} \ge V_I$ verir.

**Opsiyon sağlaması.** Tek bir yaz-kış çifti bir spread option'dır. Margrabe ve Kirk formülleri bunu kapalı biçimde fiyatlar. Monte Carlo sonucunun mertebesini böyle kontrol edersin.

**Haftalık veri.** EIA'nın stok raporu arz talep dengesini ölçer. Sürpriz, eğriyi oynatır. Eğri oynayınca LP'nin girdisi değişir.

**Tarihli durum.**

| Tarih | Olay |
|---|---|
| 2026-01-22 | EIA son Natural Gas Weekly Update'ini yayımladı. 2026-01-29'dan itibaren bir WNGSR Supplement kullanıyor |
| 2026-01-30 ile biten hafta | Stok rekor 360 Bcf düştü |
| 2026-04-01 | TGP'nin bu dersteki FS oranları yürürlüğe girdi (Docket RP26-589-000) |
| 2026-04-28 | EIA, Henry Hub'daki 28 Şubat'tan beri %9 düşüşü LNG ihracatındaki sınırlı artış imkanı ve bol depo stokuyla açıkladı |
| 2026-10-23 | South Central salt stoku 274 Bcf, beş yıllık ortalamanın %11,6 altında |

Veri tarafında bir değişiklik daha var: EIA, NYMEX vadeli fiyatlarını Nisan 2024'ten beri güncellemiyor.

## Hesap

**1. Intrinsic LP.** Karar değişkenleri aylık enjeksiyon $i_t$, çekiş $w_t$ ve ay sonu stok $s_t$'dir.

::: formul
$$V_I = \max_{i,w,s} \sum_{t=1}^{12} DF_t\Big[(F_t - c_w)\,w_t - (F_t + c_i)\,i_t\Big]$$
:::

Kısıtlar stok dengesi, kapasite ve ratchet'lerdir.

::: formul
$$s_t = s_{t-1} + (1-\phi)\,i_t - w_t, \qquad 0 \le s_t \le S^{max}, \qquad s_0 = s_{12} = 0$$
:::

::: formul
$$i_t \le I_0 - \alpha\, s_{t-1}, \qquad w_t \le W_0 + \beta\, s_{t-1}, \qquad DF_t = e^{-rt/12}$$
:::

**2. Sabit ücret.** LP'ye girmez, çünkü hiçbir kararı değiştirmez. Değerden sonra düşülür.

::: formul
$$C_{fix} = 12\,\big(r_s\, S^{max} + r_d\, MDWQ\big)$$
:::

**3. Rolling intrinsic ve extrinsic.** $(i_t, w_t)$, $t$ anındaki eğride çözülen LP'nin ilk ay kararıdır. $F_t^{(t)}$, $t$ ayının o andaki fiyatıdır.

::: formul
$$V_{RI} = E\Big[\sum_{t=1}^{12} DF_t \big((F_t^{(t)} - c_w)\, w_t - (F_t^{(t)} + c_i)\, i_t\big)\Big], \qquad V_{ext} = V_{RI} - V_I$$
:::

Forward'lar iki faktörlü bir modelle hareket eder. Kısa vadeli faktör vadeye yaklaştıkça güçlenir. Uzun vadeli faktör tüm eğriyi birlikte kaydırır. Son terim, ortalamayı sabit tutan düzeltmedir.

::: formul
$$F_T^{(t+\Delta)} = F_T^{(t)} \exp\Big(\sigma_s e^{-\kappa\tau}\sqrt{\Delta}\, Z_1 + \sigma_l \sqrt{\Delta}\, Z_2 - \tfrac12 \big(\sigma_s^2 e^{-2\kappa\tau} + \sigma_l^2\big)\Delta\Big)$$
:::

**4. Spread option.** $K = 0$ iken bu formül Margrabe'dir. $K > 0$ iken Kirk yaklaşımıdır.

::: formul
$$K = c_i + c_w + \phi F_1, \qquad w = \frac{F_1}{F_1 + K}, \qquad \sigma_k = \sqrt{\sigma_2^2 - 2\rho\sigma_1\sigma_2 w + \sigma_1^2 w^2}$$
:::

::: formul
$$d_1 = \frac{\ln\big(F_2/(F_1+K)\big) + \tfrac12\sigma_k^2 T}{\sigma_k\sqrt{T}}, \qquad d_2 = d_1 - \sigma_k\sqrt{T}$$
:::

::: formul
$$C = e^{-rT}\big[F_2 N(d_1) - (F_1 + K) N(d_2)\big], \qquad TV = C - e^{-rT}\max(F_2 - F_1 - K,\ 0)$$
:::

**5. Haftalık stok okuması.** $RC_t$, raporlanabilir yeniden sınıflandırmadır.

::: formul
$$NC_t = S_t - S_{t-1}, \qquad IF_t = NC_t - RC_t, \qquad D^{5y}_t = S_t - \bar S^{5y}_t$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $F_t$ | $t$ ayının forward fiyatı | USD/Dth | Forward eğrisi (ücretli), burada temsili |
| $c_i$, $c_w$ | Injection ve withdrawal ücreti | USD/Dth | TGP Sheet 61 |
| $\phi$ | Enjeksiyonda alıkonan pay (F&LR) | oran | TGP Sheet 61 |
| $i_t$, $w_t$ | Aylık enjeksiyon ve çekiş | Dth/ay | Karar değişkeni |
| $s_t$ | Ay sonu stok | Dth | Karar değişkeni |
| $S^{max}$ | Kapasite | Dth | Kontrat |
| $I_0$, $\alpha$ | Boş depoda enjeksiyon tavanı ve eğimi | Dth/ay, 1/ay | Kontrat, burada temsili |
| $W_0$, $\beta$ | Boş depoda çekiş tavanı ve eğimi | Dth/ay, 1/ay | Kontrat, burada temsili |
| $DF_t$ | İskonto çarpanı, ay sonuna göre | oran | Tanım |
| $r$ | Sürekli bileşik faiz | 1/yıl | Varsayım |
| $V_I$ | Intrinsic değer | USD | Löhndorf ve Wozabal 2017 |
| $r_s$ | Space ücreti | USD/Dth/ay | TGP Sheet 61 |
| $r_d$ | Deliverability ücreti | USD/Dth MDWQ/ay | TGP Sheet 61 |
| $MDWQ$ | En yüksek günlük çekiş miktarı | Dth/gün | Kontrat |
| $C_{fix}$ | Yıllık sabit ücret | USD | Tanım |
| $V_{RI}$, $V_{ext}$ | Rolling değer ve extrinsic | USD | Löhndorf ve Wozabal 2017 |
| $\sigma_s$, $\kappa$ | Kısa vadeli oynaklık ve sönüm hızı | 1/√yıl, 1/yıl | Model parametresi |
| $\sigma_l$ | Uzun vadeli oynaklık | 1/√yıl | Model parametresi |
| $\tau$, $\Delta$ | Vadeye kalan süre ve adım | yıl | $\tau = T - t$, $\Delta = 1/12$ |
| $Z_1$, $Z_2$ | Bağımsız standart normal şoklar | yok | Model varsayımı |
| $F_1$, $F_2$ | Yakın ve uzak bacak fiyatı | USD/Dth | Forward eğrisi |
| $K$ | Bacaklar arası değişken maliyet | USD/Dth | Tanım |
| $\sigma_1$, $\sigma_2$, $\rho$ | Bacak oynaklıkları ve korelasyon | 1/√yıl, yok | Model parametresi |
| $T$ | Opsiyon vadesi | yıl | Tanım |
| $N(\cdot)$ | Standart normal dağılım fonksiyonu | yok | Tanım |
| $C$, $TV$ | Opsiyon değeri ve time value | USD/Dth | arXiv:2109.05431, denklem 68 |
| $S_t$ | Haftalık working gas stoku | Bcf | EIA WNGSR |
| $NC_t$ | Net change, stok farkı | Bcf | EIA WNGSR |
| $RC_t$ | Base ve working gas arası raporlanabilir yeniden sınıflandırma | Bcf | EIA WNGSR notları |
| $IF_t$ | Implied flow, gerçek akışın tahmini | Bcf | EIA WNGSR notları |
| $\bar S^{5y}_t$ | Önceki beş yılın aynı takvim günü ortalaması | Bcf | EIA metodolojisi |
| $D^{5y}_t$ | Beş yıllık ortalamaya göre fark | Bcf | Tanım |

Beş yıllık ortalama, ham rapor değerlerinin ortalaması değildir. EIA önce rapor günleri arasında günlük doğrusal interpolasyon yapar. Sonra aynı takvim gününün önceki beş yıldaki ortalamasını alır. Yıl önceki değer de interpolasyonludur, yani o yılın yayımlanan rakamıyla tutmayabilir.

**TGP FS oranları (2026-04-01'den geçerli).** Aynı boru hattında iki bölgenin oranı ayrıdır.

| Kalem | Birim | Market Area | Production Area |
|---|---|---:|---:|
| Deliverability | USD/Dth MDWQ/ay | 1,1643 | 1,5848 |
| Space | USD/Dth/ay | 0,0159 | 0,0161 |
| Injection | USD/Dth | 0,0087 | 0,0073 |
| Withdrawal | USD/Dth | 0,0087 | 0,0073 |
| F&LR | % | 1,04 | 1,04 |

Sabit ücretler kontrattaki MDWQ ve kapasite üzerinden işler, kullanılsın ya da kullanılmasın. Elektrik ücreti (EPCR) ikisinde de sıfırdır.

**Pazarlar nasıl ayrılır.**

| Boyut | Fark |
|---|---|
| Fiyat yapısı | TGP cost-based (maliyet esaslı) dosyalı tarife kullanır. Piyasa gücü olmadığını FERC'e gösteren bir depo işletmecisi market-based (piyasa esaslı) fiyat uygulayabilir (18 CFR 284.503) |
| Depo tipi | Salt hızlı çevrilir. Planı yeniden kurma fırsatı çoktur, bu yüzden extrinsic payı normalde daha yüksektir. Depleted reservoir yavaş çevrilir |
| Bölge | EIA beş bölge yayımlar. South Central'ı salt ve nonsalt diye ayırır |
| Ratchet | Her kontratta ayrıdır. Bu dersin örneğinde değerin 318.228 USD'sini alır |
| Karar adımı | Daha ince adım, daha yüksek oynaklık ve daha yüksek deliverability extrinsic payını büyütür |

Spread option mantığı hub'dan hub'a taşımaya da uyar. O zaman $F_1$ ve $F_2$ iki konumun fiyatıdır, $K$ ise değişken taşıma maliyetidir.

::: dikkat
**Spread çarpı kapasite değer değildir.** 4,20 − 2,60 = 1,60 USD/Dth, örnekte çözülen 1,0769 değerinden %48,6 yüksektir.

**Ortalama ile marjinal aynı şey değildir.** Kapasite kararında ek Dth'nin değerine bak. Örnekte bu 0,7933'tür.

**Bcf hacim, Dth enerjidir.** EIA stok verir, tarife Dth faturalar. Yaklaşık 1,04 MMBtu/Mcf ile 1 Bcf yaklaşık 1,04 milyon Dth eder. 1 Dth = 1 MMBtu kabul edilir. Örnekteki 1.000.000 Dth yaklaşık 0,96 Bcf'tir.

**Hedge edilmemiş intrinsic kilitli değildir.** Plan yalnız forward'lar işlenirse kâra dönüşür. Aksi halde eğri riskini taşırsın.

**Kirk'ün tek $T$ değeri bir basitleştirmedir.** Formül iki bacağı aynı anda kapatır. Gerçekte Temmuz'da basarsın, Ocak'ı henüz görmeden. Bu yüzden Kirk sonucu bir sağlamadır, depo değeri değildir. Bu ders o farkın etkisini ölçmez.
:::

## Örnek

::: ornek
**Bu bir örnektir.** Forward eğrisi, ratchet'ler, faiz ve oynaklıklar temsilidir. Eğri piyasa eğrisi değildir. Nisan ve Aralık noktaları EIA'nın Ekim 2026 tahmininden (2,60 ve 3,90) gelir, kalanı temsilidir. Tahmin de forward değildir. Tarife oranları gerçektir: TGP FS Market Area. Son adımdaki stok verisi gerçektir. Tüm sayılar Python ile çalıştırıldı (`scipy.optimize.linprog`, HiGHS).

**Adım 1, girdiler.** Dönem Nisan 2027 ile Mart 2028 arasıdır. $S^{max}$ = 1.000.000 Dth, $I_0$ = 250.000, $\alpha$ = 0,125, $W_0$ = 100.000, $\beta$ = 0,35, $c_i = c_w$ = 0,0087, $\phi$ = 0,0104, $r$ = %5.

**Adım 2, ilk iki ayı elle izle.** Nisan'da stok sıfırdır, tavan 250.000 − 0,125 × 0 = 250.000'dir. Plan 250.000 Dth basar. Depoya 250.000 × (1 − 0,0104) = 247.400 Dth girer. 2.600 Dth yakıt olarak gider. Nakit −(2,60 + 0,0087) × 250.000 = −652.175 USD'dir. Bugünkü değeri −652.175 × 0,99584 = −649.463 USD eder. Mayıs tavanı 250.000 − 0,125 × 247.400 = 219.075 olur.

**Adım 3, LP'nin planı.** Son sütun o ayı neyin sınırladığını söyler.

| Ay | $F_t$ | $DF_t$ | $i_t$ | $w_t$ | $s_t$ | PV nakit (USD) | Bağlayan sınır |
|---|---:|---:|---:|---:|---:|---:|---|
| Nis | 2,60 | 0,99584 | 250.000 | 0 | 247.400 | −649.463 | Enjeksiyon tavanı |
| May | 2,62 | 0,99170 | 219.075 | 0 | 464.197 | −571.103 | Enjeksiyon tavanı |
| Haz | 2,75 | 0,98758 | 191.975 | 0 | 654.175 | −523.024 | Enjeksiyon tavanı |
| Tem | 2,90 | 0,98347 | 168.228 | 0 | 820.654 | −481.237 | Enjeksiyon tavanı |
| Ağu | 2,92 | 0,97938 | 38.586 | 0 | 858.838 | −110.676 | Yok, tavan 147.418 |
| Eyl | 2,90 | 0,97531 | 142.645 | 0 | 1.000.000 | −404.668 | Tavan ve $S^{max}$ |
| Eki | 2,95 | 0,97125 | 0 | 0 | 1.000.000 | 0 | $S^{max}$ |
| Kas | 3,30 | 0,96722 | 0 | 0 | 1.000.000 | 0 | $S^{max}$ |
| Ara | 3,90 | 0,96319 | 0 | 450.000 | 550.000 | 1.686.635 | Çekiş tavanı |
| Oca | 4,20 | 0,95919 | 0 | 292.500 | 257.500 | 1.175.923 | Çekiş tavanı |
| Şub | 4,05 | 0,95520 | 0 | 190.125 | 67.375 | 733.931 | Çekiş tavanı |
| Mar | 3,45 | 0,95123 | 0 | 67.375 | 0 | 220.550 | Depo boşalır, tavan 123.581 |

**Adım 4, toplam.** Alımların PV'si 2.740.171 USD, satışların PV'si 3.817.039 USD'dir. Fark **1.076.868 USD**, yani **1,0769 USD/Dth**'dir. Bu değer bağımsız bir LP ile doğrulandı. Plan 1.010.509 Dth basar ve 1.000.000 Dth çeker. 10.509 Dth yakıt gider. İskontosuz nakit 1.202.347 USD'dir.

**Adım 5, plan neden sezgiye aykırı.** Ağustos az basar, çünkü Eylül daha ucuzdur. Basmanın PV'si Ağustos'ta 2,8683, Eylül'de 2,8369 USD/Dth'dir. Eylül'ün tavanı 250.000 − 0,125 × 858.838 = 142.645'tir ve depoyu tam doldurur. Ağustos yalnız kalan boşluğu kapatır. Ocak en pahalı aydır, ama çekiş Aralık'ta başlar. Stok 1.000.000 iken tavan 450.000'dir. Stok düştükçe tavan da düşer: 292.500, sonra 190.125. Depoyu bahar gelmeden boşaltmak erken başlamayı gerektirir.

**Adım 6, 1,60'tan 1,0769'a.** Basit spread 4,20 − 2,60 = 1,60'tır. Yakıt, değişken ücret ve iskontoyu ekle, ratchet'leri kaldır. LP bu durumda her şeyi Nisan'da basar, Ocak'ta çeker ve 1.395.096 USD (1,3951) verir. Ratchet'ler bunun 318.228 USD'sini alır. Kalan 1,0769'dur. 1,60 bu sonucu %48,6 yüksek gösterir. Planın ortalama alış-satış farkı da 3,9860 − 2,7373 = 1,2487 USD/Dth'dir, 1,60 değildir.

**Adım 7, sabit ücretler.** Space 0,0159 × 1.000.000 × 12 = 190.800 USD. MDWQ 450.000 / 30 = 15.000 Dth/gün alınır. Deliverability 1,1643 × 15.000 × 12 = 209.574 USD. Toplam 400.374 USD, yani 0,4004 USD/Dth. Net intrinsic **676.494 USD**.

**Adım 8, ek kapasitenin değeri.** Tüm aylarda 1 Dth daha alan açmak LP değerini 0,7933 USD/Dth artırır. Sonlu farkla ±1.000 Dth adımında iki yönde de aynı sonuç çıktı. Bu rakam 1,0769 ortalamasının altındadır, çünkü ratchet'ler bağlayıcıdır. Ay bazında dual tek değildir: Ekim [0,2795, 0,3309], Kasım [0,4624, 0,5128]. Karşılaştırma için space ücreti yılda 0,0159 × 12 = 0,1908 USD/Dth'dir.

**Adım 9, tek bir rolling adımı.** Nisan kararı uygulandı. Stok 247.400 Dth. Model parametreleri $\sigma_s$ = 0,90, $\kappa$ = 1,5, $\sigma_l$ = 0,20, $\Delta$ = 1/12. Şimdi bir şok seç: $Z_1$ = +1, $Z_2$ = 0. Bu, örnek için seçilmiş tek bir patikadır.

- Mayıs kontratı, $\tau$ = 1/12: $\sigma_s e^{-\kappa\tau}$ = 0,7942. Şok terimi 0,7942 × 0,2887 = 0,2293. Düzeltme 0,0280. Üs 0,2013, çarpan 1,223. Yeni fiyat 2,62 × 1,223 = 3,2043.
- Ocak kontratı, $\tau$ = 9/12: $\sigma_s e^{-\kappa\tau}$ = 0,2922. Çarpan 1,0823. Yeni fiyat 4,20 × 1,0823 = 4,5458.

Yakın ay daha çok yükseldi, yani yaz-kış farkı daraldı. Eski plan yeni eğride 1.013.629 USD eder. Yeniden çözülen plan 1.036.696 USD eder, yani 23.067 USD fazla. Plan Temmuz enjeksiyonunu 168.228'den 0'a indirir, çünkü Temmuz artık 3,406'dır. Ekim 3,305'tir ve 142.645 Dth basar. Ağustos ve Eylül de yükselir: 44.032 ve 162.781.

Ters şok $Z_1$ = −1 için eski plan 1.134.789 USD, yeni plan 1.138.138 USD eder. Kazanç 3.349 USD'dir. Fark bu kez açıldı. Plan Aralık çekişini 450.000'den 245.335'e indirir. Stok yüksek kaldığı için sonraki tavanlar da yükselir. Ocak 364.133, Şubat 236.686, Mart 153.846 olur. Eski plan iki yönde de geçerliydi. Yeniden çözmek iki yönde de ekledi.

**Adım 10, Monte Carlo.** Tohum 20261101, 3.000 antitetik çift, her adımda bir LP.

| Sonuç | USD | USD/Dth |
|---|---:|---:|
| $V_I$ | 1.076.868 | 1,0769 |
| $V_{RI}$ (standart hata 8.106) | 1.159.038 | 1,1590 |
| $V_{ext}$ | 82.169 | 0,0822 |
| Rolling değer, sabit ücret sonrası | 758.664 | 0,7587 |

Extrinsic, rolling değerin %7,1'idir. İki standart hata bandı 65.958 ile 98.381 USD'dir. Bağımsız denetim 1.500 çift ve başka tohumla 1.154.933 USD buldu (standart hata 11.345), yani 78.065 USD extrinsic. 800 çiftlik üçüncü bir koşu 1.168.250 USD verdi (standart hata 16.726). Sonuçlar uyuşur. Adımlar aylıktır, yani günlük esneklik yoktur. Yüksek çevrimli bir depo için bunu düşük tahmin say.

**Adım 11, spread option sağlaması.** Temmuz 2027 alışı, Ocak 2028 satışı, değerleme 2027-04-01. $F_1$ = 2,90, $F_2$ = 4,20, $\sigma_1$ = 0,45, $\sigma_2$ = 0,60, $\rho$ = 0,70, $T$ = 0,75, $r$ = %5.

- $K$ = 0,0087 + 0,0087 + 0,0104 × 2,90 = 0,0476.
- $w$ = 2,90 / 2,9476 = 0,9839. $\sigma_k$ = 0,4291.
- $d_1$ = 1,1387, $d_2$ = 0,7671. $N(d_1)$ = 0,8726, $N(d_2)$ = 0,7785.
- İskonto $e^{-rT}$ = 0,9632.
- Kirk $C$ = **1,3198 USD/Dth**. Margrabe, $K = 0$ ile, 1,3561 verir ($\sigma$ = 0,4295).
- İskontolu intrinsic 0,9632 × (4,20 − 2,90 − 0,0476) = 1,2063. Time value **0,1134 USD/Dth**.

2.000.000 çekilişlik Monte Carlo 1,3188 verdi (standart hata 0,0011). Kirk'ün sonucu bunun bir standart hatası içindedir. Formül yayımlanmış biçimiyle aynıdır (arXiv:2109.05431, denklem 68). Orada iki bacağın adı ters sıradadır.

0,1134, rolling extrinsic 0,0822'nin biraz üstündedir. Beklenen de budur. Tek çiftin hacim sınırı ve ratchet'i yoktur.

**Adım 12, gerçek stok verisi.** Bu adım gerçektir: EIA, 2026-10-29 yayını, 2026-10-23 ile biten hafta, Bcf.

| Bölge | 10-23 | 10-16 | Net change | Implied flow | Yıl önce | Beş yıl |
|---|---:|---:|---:|---:|---:|---:|
| East | 913 | 900 | 13 | 13 | 911 | 892 |
| Midwest | 1.088 | 1.065 | 23 | 23 | 1.081 | 1.068 |
| Mountain | 258 | 257 | 1 | 1 | 285 | 248 |
| Pacific | 297 | 297 | 0 | 0 | 315 | 281 |
| South Central | 1.168 | 1.125 | 43 | 43 | 1.278 | 1.196 |
| Salt | 274 | 251 | 23 | 23 | 334 | 310 |
| Nonsalt | 894 | 875 | 19 | 19 | 945 | 886 |
| Toplam | 3.724 | 3.644 | 80 | 80 | 3.871 | 3.686 |

- $NC_t$ = 3.724 − 3.644 = +80 Bcf. Implied flow da 80'dir, yani raporlanabilir yeniden sınıflandırma yok.
- Yıl önceye göre 3.724 − 3.871 = −147 Bcf, yani %−3,8.
- Beş yıllığa göre $D^{5y}_t$ = 3.724 − 3.686 = +38 Bcf, yani %+1,0.
- Salt, beş yıllığa göre %−11,6 ve yıl öncesine göre %−18,0'dir. Nonsalt %+0,9'dur. South Central toplamda %−2,3'tür.
- Salt 23 + nonsalt 19 = 42 eder, ama South Central 43 yazar. EIA her rakamı bağımsız yuvarlar.

Ulusal olarak fazla, hızlı depoda açık vardır. Toplam rakam bunu göstermez.
:::

## Veride nerede görürsün

::: veri
**Stok.** EIA Weekly Natural Gas Storage Report (WNGSR). Perşembe 10:30 ET'de çıkar, tatil istisnaları vardır. Stok, önceki haftanın Cuma 09:00 CST değeridir, yani veri altı gün sonra yayımlanır. Form EIA-912 ile yaklaşık 80-85 operatörden örneklem alınır. Toplam haftalık değişimin standart hatası 2026-10-23 için 1,1 Bcf'tir.

**Dosyalar.** [Rapor](https://ir.eia.gov/ngs/ngs.html), [JSON](https://ir.eia.gov/ngs/wngsr.json), [CSV](https://ir.eia.gov/ngs/wngsr.csv), [geçmiş](https://ir.eia.gov/ngs/ngshistory.xls), [beş yıllık istatistik](https://ir.eia.gov/ngs/ngsstats.xls), [standart hatalar](https://ir.eia.gov/ngs/cvhistory.xls). Tablo sütunları bölge, bu hafta, geçen hafta, net change, implied flow, yıl önce ve beş yıllık ortalamadır. JSON'u kullan. Seri kimlikleri `png.nw2_epg0_swo_r48_bcf.w` biçimindedir. Her seride `revision_flag_*` ve `reclassification_flag_*` alanları vardır. CSV'de BOM, CRLF, tırnaklı binlik ayırıcı ve boş sütunlar çıkar. `/secure/` adresli imzalı URL'yi saklama, sabit `/ngs/` adresinden yeniden çek.

**Revizyon.** Operatörlerin bildirdiği düzeltmeler bir bölgede veya Lower 48'de toplam 4 Bcf veya üzeriyse EIA revizyon yayımlar. 10 Bcf veya üzerinde döngü dışı yayın yapar: bildirim 13:00-13:10 ET, yayın 14:00 ET. Yeniden sınıflandırma, büyüklüğü ne olursa olsun olağan raporu bekler. Aylık kaynak EIA-191'dir ve 60 gün gecikmeli gelir.

**Oranlar.** TGP tarifesi, Sheet 61. Her boru hattı kendi tarifesini yayımlar.

**Forward eğrisi ve opsiyonlar.** CME ve ICE'tadır, ücretlidir. EIA'nın vadeli tablosunda 1-4. kontratlar 2024'te durur. Bu örnekteki eğri bu yüzden temsilidir.

**Intrinsic ve extrinsic.** Hiçbir sistem yayımlamaz. Kendin hesaplarsın. Piyasadaki ipuçları aylık ve sezonluk spread'ler ile depolama kiralama teklifleridir.
:::
