---
id: gaz-gunu
track: gaz
title: "Gaz günü ve nominasyon: elektrik günüyle çakışma"
minutes: 25
status: dogrulandi
as_of: 2026-12-28
labs: []
sources:
  - title: "FERC Order 809, Coordination of the Scheduling Processes of Interstate Natural Gas Pipelines and Public Utilities, 80 FR 23198 (2015-04-24)"
    url: "https://www.govinfo.gov/content/pkg/FR-2015-04-24/pdf/2015-09275.pdf"
    section: "¶5, ¶28, ¶87; Tablo 7 ve 8, s. 23213-23215"
  - title: "Tennessee Gas Pipeline FERC tarifesi (sayfalar 2016-04-01'den geçerli)"
    url: "https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf"
    section: "GT&C Art. I (3), (30); Art. IV §2(d)-(i), Sheet 312-315, NAESB WGQ 1.3.2 aktarımı; Art. X §4.4; LMS-MA §7(a)(ii)"
  - title: "El Paso Natural Gas FERC tarifesi"
    url: "https://pipeline2.kindermorgan.com/Documents/PDFView.aspx?code=EPNG&fname=EPNG_EntireTariff.pdf"
    section: "GT&C §1.12; §14.1(b)(ii)"
  - title: "FERC Order 587-AB, 91 FR 31651 (2026-05-28)"
    url: "https://www.govinfo.gov/content/pkg/FR-2026-05-28/pdf/2026-10600.pdf"
    section: "¶20-22"
  - title: "FERC Order 587-AA (2024-12-09)"
    url: "https://www.govinfo.gov/content/pkg/FR-2024-12-09/pdf/2024-28090.pdf"
    section: "NAESB WGQ Version 4.0 uyum tarihleri"
  - title: "Colorado Interstate Gas, Order 587-AB uyum dosyası (2026-08-31)"
    url: "https://pipeline2.kindermorgan.com/Documents/CIG/RP26-1158-000_Order_No._587-AB_Compliance_Filing-20260831161755.pdf"
    section: "RP26-1158-000"
  - title: "18 CFR 284.12, Standards for pipeline business operations and communications (2025 baskısı)"
    url: "https://www.govinfo.gov/content/pkg/CFR-2025-title18-vol1/pdf/CFR-2025-title18-vol1-sec284-12.pdf"
    section: "§284.12(a)(1); (b)(1)(i)(A), (B)"
  - title: "18 CFR 284.13, boru hattı bilgi yayını yükümlülükleri"
    url: "https://www.law.cornell.edu/cfr/text/18/284.13"
    section: "§284.13"
  - title: "PJM Manual 11, Rev. 138 (2026-12-01'den geçerli)"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf"
    section: "s. 12; §2.3.1; §2.5.4"
  - title: "MISO BPM-002 r27 (2026-09-30'dan geçerli)"
    url: "https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip"
    section: "Exhibit 2-1"
  - title: "SPP Integrated Marketplace Protocols 121 (2026-11-03)"
    url: "https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip"
    section: "§4.3.1, §4.3.2"
  - title: "NYISO Market Services Tariff (2026-10-29'da yayımlanan)"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "§4.2.1.1, §4.2.5"
  - title: "ISO-NE Market Rule 1 (2026-11-01'den geçerli)"
    url: "https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf"
    section: "III.1.10.1A, III.1.10.8(b)"
  - title: "ERCOT Nodal Protocols, Section 4 (2026-12-01)"
    url: "https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx"
    section: "§4.5.1(1), s. 4-85; §4.5.2(1), (2), s. 4-90"
  - title: "CAISO tarifesi, Appendix A (2026-05-29)"
    url: "https://www.caiso.com/documents/appendix-a-master-definition-supplement-as-of-may-29-2026.pdf"
    section: "Market Close, PDF s. 128"
  - title: "CAISO BPM for Market Instruments, v96 (2026-12-07)"
    url: "https://bpmcm.caiso.com/BPM%20Document%20Library/Market%20Instruments/BPM_for_Market%20Instruments_V96_Clean.doc"
    section: "PDF s. 37-38, 133"
  - title: "NYISO 2025 State of the Market Report, Potomac Economics (2026-05-19)"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf"
    section: "s. 219, gaz günü başlangıcı"
  - title: "ISO-NE IMM 2025 Annual Markets Report"
    url: "https://www.iso-ne.com/static-assets/documents/100035/2025-annual-markets-report.pdf"
    section: "s. 33, gaz günü tanımı, HE11 başlangıcı"
quiz:
  - q: "Bir shipper, 09:00 CCT'de başlayan gaz gününe sonradan 12.000 MMBtu eklemek istiyor. Intraday 2 ile akış 18:00 CCT'de başlıyor. Düz dağıtımla ek saatlik hız kaçtır?"
    choices: ["500,0 MMBtu/h", "631,6 MMBtu/h", "800,0 MMBtu/h", "1.090,9 MMBtu/h"]
    answer: 2
    why: "18:00 CCT, gaz gününün başlangıcından 9 saat sonradır. Yani h_e = 9 ve 24 − 9 = 15 saat kalır. 12.000 / 15 = 800. 500 tüm güne yaymaktır. 631,6 Intraday 1'in 19 saatini, 1.090,9 Intraday 3'ün 11 saatini kullanır. Geç kalan döngü aynı miktarı daha kısa süreye sıkıştırır."
  - q: "PJM'de bir santral power day D'nin HE8 saatinde yakıyor. Bu gaz hangi gaz gününe girer ve o gaz gününün Timely kapısı ne zaman kapanmıştır?"
    choices: ["Gaz günü D, kapı D-1 13:00 CCT", "Gaz günü D-1, kapı D-2 13:00 CCT", "Gaz günü D, kapı D 13:00 CCT", "Gaz günü D-1, kapı D-1 13:00 CCT"]
    answer: 1
    why: "Doğu pazarlarında gaz günü 10:00 EPT'de başlar. HE1 ile HE10 bir önceki gaz gününde kalır. HE8 gaz günü D-1'dedir. Onun Timely kapısı D-2 13:00 CCT'dir. D günü için day-ahead sonucu ise D-1 öğleden sonra çıkar. Bu yüzden her power day'in ilk on saati için gazı, o günün sonucunu görmeden aday gösterirsin."
  - q: "ISO-NE day-ahead sonuçlarını en geç 13:30 EPT'de yayımlar. Timely kapısı 13:00 CCT'dir. Sınır durumda sonuç ile kapı arasında ne kadar zaman kalır?"
    choices: ["Hiç kalmaz, sonuç kapıdan 30 dakika sonra gelir", "0 dakika", "30 dakika", "90 dakika"]
    answer: 2
    why: "Önce saatleri aynı dilime çevir. 13:30 EPT, 12:30 CCT eder. 13:00 − 12:30 = 30 dakika. İlk şık saat dilimini unutup 13:30 ile 13:00'ü doğrudan karşılaştırır. Çapraz piyasa hesaplarında en sık hata budur."
  - q: "Örnekteki santralin gaz günü toplamı doğru aday gösterilmiş olsun. HE22'de Δ_k = −10.720 MMBtu çıkıyor. Bu ne anlama gelir?"
    choices: ["Santral 10.720 MMBtu daha gaz satın almalı", "Santral düz akışın önünde gidiyor, gün sonunda fark sıfıra döner", "Santral gün sonunda 10.720 MMBtu dengesizlik öder", "Boru hattı 10.720 MMBtu'yu keser"]
    answer: 1
    why: "Δ_k gün içi şekil farkıdır, miktar açığı değildir. Düşük yükte santral düz hızın altında çeker ve fark toplamda kapanır. Örnekte Δ_24 = 0'dır. Gerçek açık, sürpriz durumundaki ΔQ'dur. O da 10.720 MMBtu çıkıyor, ama bu sayısal bir rastlantıdır. Biri şekildir, öteki eksik gazdır."
  - q: "Interruptible taşıma kullanan bir santral salı 15:00 CCT'de akşam zirvesi için çağrıldı. Boru hattı dolu. Standart döngülerle o akşam gaz alabilir mi?"
    choices: ["Evet, Intraday 2 ile, akış 18:00 CCT'de başlar", "Evet, Intraday 3 ile, firm olmayan akışları keserek", "Standart döngülerle hayır: Intraday 2 kapandı, Intraday 3'te akış 22:00'de başlar ve bumping yoktur", "Evet, Evening ile, akış aynı akşam başlar"]
    answer: 2
    why: "Intraday 2 kapısı 14:30'da, yani 30 dakika önce kapandı. Intraday 3'ün kapısı 19:00'dur ama akış 22:00'de başlar, çağrıdan 7 saat sonra. Bu döngüde kimseyi kesemezsin ve boru hattı dolu. Evening ise çarşambanın gaz gününe yazar, akış 09:00 CCT'de başlar. Tarife ek bir fırsat veriyorsa durum değişir, bu yüzden boru hattının kendi tarifesine bakmak gerekir."
---

Gas Day (gaz günü), ABD'deki eyaletler arası (interstate) boru hatlarının gazı saydığı 24 saatlik gündür. 09:00 Central Clock Time'da (CCT, ABD Merkez saati) başlar. Nomination (aday gösterme), shipper'ın bu güne kaç MMBtu akıtacağını boru hattına bildirmesidir. Gaz santrali iki takvimle yaşar. Elektrik programını power day (elektrik günü) belirler, gaz hakkını gas day belirler. İki gün aynı saatte başlamaz. PJM'de her power day'in ilk 10 saati önceki gaz gününe düşer. Day-ahead sonucu da ana gaz kapısından sınırda yalnız 30 dakika önce gelir. Bu yüzden santral gazın bir kısmını programını görmeden seçer. Bu ders bölünmeyi saat saat hesaplar ve geç kalan nomination'ın boru hattında ne kadar ek saatlik hız istediğini gösterir.

## Nasıl çalışır

**Gas Day.** Gün 09:00 CCT'de başlar, ertesi gün 09:00 CCT'de biter. Saat interstate boru hatları için ulusaldır: 18 CFR 284.12(b)(1)(i)(B) belirler. Federal düzenleyici FERC, bu saati Order 809 ile (2015) ele aldı ve değiştirmedi: "we will not revise the nationwide Gas Day in this proceeding". Aynı karar Timely kapısını 11:30'dan 13:00 CCT'ye aldı ve üçüncü intraday (gün içi) döngüyü ekledi.

**Birim.** ABD faturası Dth (dekatherm) ile yazılır. Fiyat MMBtu ile verilir. Sektörde 1 Dth = 1 MMBtu kabul edilir. Bu derste miktarlar MMBtu, hızlar MMBtu/h'dir.

**Nomination.** Taşıma hakkı olan taraf, yani shipper, boru hattına bir günlük miktar bildirir. Boru hattı iki ucu teyit eder (confirmation). Sonra scheduled quantity (planlanan miktar) çıkar. Bu miktarın kendisi için kimse ödeme yapmaz. Ama shipper'ın ne kadar akıtabileceğini, kimin kesileceğini ve sonraki dengesizlik hesabının tabanını bu miktar belirler. Dengesizlik faturası ayrı derste anlatılır.

**Beş standart döngü.** Saatler, sektörün standart kuruluşu NAESB'nin bir standardıdır. 18 CFR 284.12(a) bu standardı interstate boru hatları için bağlayıcı yapar, bugünkü saatleri Order 809 getirdi. NAESB metninin kendisi ücretlidir, bu yüzden tablo onu aktaran TGP tarifesine dayanır. Kapılar, yayın saatleri ve akış başlangıçları Order 809'un Tablo 7 ve 8'iyle aynıdır. Hepsi CCT'dir. D gaz günüdür.

| Döngü | Gönderim | Boru hattına ulaşma | Hızlı yanıt (quick response) | Teyit | Planlanan miktar | Akış başlar | Bumping |
|---|---|---|---|---|---|---|---|
| Timely (D-1) | 13:00 | 13:15 | 13:30 | 16:30 | 17:00 | 09:00 D | Önceki akış yok |
| Evening (D-1) | 18:00 | 18:15 | 18:30 | 20:30 | 21:00 | 09:00 D | Yalnız interruptible |
| Intraday 1 (D) | 10:00 | 10:15 | 10:30 | 12:30 | 13:00 | 14:00 | Yalnız interruptible |
| Intraday 2 (D) | 14:30 | 14:45 | 15:00 | 17:00 | 17:30 | 18:00 | Yalnız interruptible |
| Intraday 3 (D) | 19:00 | 19:15 | 19:30 | 21:30 | 22:00 | 22:00 | Yok |

**Bumping.** Yüksek öncelikli bir nomination, düşük öncelikli planlı akışı keser. Firm, rezerve edilmiş kesintisiz taşıma hakkıdır. Secondary firm, firm shipper'ın sözleşmedeki birincil noktası dışında kullandığı haktır. Interruptible hizmet, kapasite kalırsa akan hizmettir, ilk o kesilir. Evening'de planlanmış secondary firm hizmet kesilemez: "already scheduled secondary firm service cannot be bumped". Intraday 3'te bumping yoktur. TGP tarifesi bunu "Bumping is not allowed" diye yazar. Tablo standardı gösterir, tarife daha ileri gidebilir. TGP'de firm depolama müşterisi Intraday 1 ve 2'de secondary firm hizmeti kesebilir (Art. IV §2(f)). Boru hattı döngü ekleyebilir. TGP ayrıca boru hattı ve iki uçtaki bağlı taraflar kabul ederse 23:00 ile 08:00 CCT arasında saatlik nomination alır (§2(e)).

**Düz akış varsayımı.** Order 809 ¶5 şöyle der: "pipeline services are generally based on the assumption of uniform hourly flows over the Gas Day". Yani hizmet, günlük miktarın 24 saate eşit yayıldığını varsayar. Buna ratable flow (eşit oranlı akış) denir. Gaz santrali ise rampayla çalışır. Boru hattı bu sapmaya tarifesi izin verdiği kadar göz yumar. TGP, Critical Day (kritik gün) ilan edince "uniform hourly quantities" isteyebilir. EPNG, saatlik planlamada bir güvenli bandın üstünü cezalandırır. Bant, saatlik hakkın %13'ü ile 200 Dth/h'den büyük olanıdır.

**Elektrik günüyle çakışma.** Dört sorun üst üste biner.

1. Gaz günü sabah rampasını ortadan böler. Elektrik tarafından görüş verenler FERC'e 09:00 başlangıcının şunu yaptığını söyledi: "splits the morning electric load ramp into two Gas Days" (Order 809 ¶28). Tek bir nomination iki power day'in parçalarını kapsar.
2. Power day D'nin ilk saatleri gaz günü D-1'dedir. O gaz gününün Timely kapısı D-2'de kapanır. Day-ahead sonucu D-1 öğleden sonra çıkar. Yani bu saatlerin gazını sonucu görmeden seçersin.
3. Sonuç ile bir sonraki gaz gününün Timely kapısı arasındaki boşluk bazı pazarlarda dakikalarla ölçülür. ERCOT ve CAISO'da sonuç kapıdan sonra gelir.
4. Güvenilirlik amaçlı devreye alma (reliability commitment) çoğu zaman Timely'den sonra gelir. PJM'in RAC çalışması 14:15 EPT'dedir, yani kapıdan 15 dakika sonra. SPP'nin Day-Ahead RUC çalışması 13:45 CPT'ye kadar başlar, sonuçlar gecikirse sonuçtan 45 dakika sonraya kayar. 13:45 CPT kapıdan 45 dakika sonradır. MISO, Post-DA RAC çalışmasını 18:00 EPT'ye kadar yapar ve devreye girme bildirimlerini o saatten gece yarısına kadar gönderir. 18:00 EPT, 17:00 CCT eder. Yani ilk bildirimler Evening kapısından 60 dakika önce gelir, sonrakiler kapıyı kaçırabilir.

Santral sonucu beklemeden gaz alırsa ters risk doğar. Order 809 bunu şöyle anlatır: fazla gazı ve kapasiteyi "less liquid Evening or intraday Nomination Cycles" içinde satmak zorunda kalabilir. Bazı pazarlar kendi tarafından önlem alır. NYISO, teklifteki yakıt türünü ve fiyatını dispatch gününden önceki gün 04:45'e kadar güncelletir. PJM, gün içi güvenilirlik çalışmalarını (reliability recommitment) 09:00, 14:15 ve 18:00 EPT'ye koyar ve bunları gaz döngüleriyle hizalar.

**Son değişiklikler.** Aşağıdaki kurallar görünürlüğü değiştirir, saatleri değiştirmez. Order 587-AB üç standardı değiştirir. Hiçbiri bir nomination kapısını ya da gaz günü başlangıcını belirlemez.

| Tarih | Olay |
|---|---|
| 2025-08-01 | NAESB WGQ Version 4.0 için uyum tarihi (Order 587-AA) |
| 2026-05-28 | Order 587-AB yayımlandı: yeni WGQ 0.3.30, yeni 5.3.74, revize 4.3.23 |
| 2026-07-27 | Order 587-AB yürürlüğe girdi |
| 2026-08-31 | Bir Kinder Morgan boru hattı olan CIG uyum tarifesini dosyaladı (RP26-1158). Son tarih 2026-09-01 idi |
| 2027-01-01 | Order 587-AB'ye uyum zorunlu |

## Hesap

Hesap beş adımdır. Önce power saatini doğru gaz gününe koyarsın. Sonra yakışı toplar ve düz akıştan sapmayı ölçersin. Sonra planla gerçek arasındaki açığı bulursun. Sonra açığı kalan saatlere yayarsın. Son olarak sonuç ile kapı arasındaki boşluğu ölçersin.

**1. Power saatini gaz gününe ata.** $H_0$, gaz gününün yerel başlangıç saatidir. HE $h$, $h-1$ ile $h$ saatleri arasındaki saattir (hour ending).

::: formul
$$GD(D, h) = D - 1 \quad (h \le H_0), \qquad GD(D, h) = D \quad (h > H_0)$$
:::

Gaz gününün Timely kapısı, o gaz gününden bir önceki gün 13:00 CCT'dedir.

**2. Gaz günü miktarı ve düz akıştan sapma.** $k$, gaz gününün saatidir. Doğu pazarında $k = 1$ saati HE11'dir.

::: formul
$$b_k = MW_k \cdot HR_k, \qquad Q_g = \sum_{k=1}^{24} b_k, \qquad \bar q = \frac{Q_g}{24}, \qquad \Delta_k = \sum_{j=1}^{k} (\bar q - b_j)$$
:::

**3. Plan ile gerçek arasındaki açık.** $A$, plandan sapan saatlerin kümesidir.

::: formul
$$\Delta Q = \sum_{k \in A} \left( b_k^{fiili} - b_k^{plan} \right)$$
:::

**4. Gün içi değişiklik.** Sonraki döngü yalnız günün kalanını değiştirir. Planlı hız $h_e$ saatine kadar eskisidir, sonra yükselir.

::: formul
$$h_e = T_{flow} - 9, \qquad q_{extra} = \frac{\Delta Q}{24 - h_e}$$
:::

::: formul
$$p_k = \bar q_{plan} \quad (k \le h_e), \qquad p_k = \bar q_{plan} + q_{extra} \quad (k > h_e), \qquad G_k = \sum_{j=1}^{k} (p_j - b_j)$$
:::

**5. Sonuç ile kapı arasındaki boşluk.** İki saati de CCT'ye çevirip çıkar.

::: formul
$$S_{slack} = T_{Timely} - T_{DA}$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $D$ | Power day | gün | ISO takvimi |
| $h$ | Power saati, hour ending | 1 ile 24 arası | ISO takvimi |
| $H_0$ | Gaz gününün yerel başlangıcı | saat | 18 CFR 284.12(b)(1)(i)(B); NYISO SOM s. 219 |
| $GD$ | Saatin düştüğü gaz günü | gün | Tanım |
| $k$ | Gaz günü saati, 1 ile 24 arası | saat | Order 809, Gas Day |
| $MW_k$ | Santralin $k$ saatindeki çıkışı | MW | Santral programı |
| $HR_k$ | Heat rate (ısı oranı), o yükteki yakıt tüketimi | MMBtu/MWh | Santral verisi |
| $b_k$ | $k$ saatindeki yakış | MMBtu/h | Tanım |
| $Q_g$ | Gaz günü miktarı, nomination'a giren sayı | MMBtu | TGP GT&C Art. IV |
| $\bar q$ | Düz saatlik hız | MMBtu/h | Order 809 ¶5 |
| $\Delta_k$ | Düz akıştan birikimli sapma. Eksi, santralin payından fazla çektiğini gösterir | MMBtu | Tanım |
| $b_k^{plan}$, $b_k^{fiili}$ | Nomination anındaki ve son programdaki yakış | MMBtu/h | Tanım |
| $\Delta Q$ | Eklenecek miktar | MMBtu | Tanım |
| $T_{flow}$ | Döngünün akış başlangıcı | saat, CCT | Order 809 Tablo 7-8 |
| $h_e$ | Değişikliğin yürürlük saati, 09:00 CCT'den sayılır | saat | Order 809 Tablo 7-8 |
| $q_{extra}$ | Kalan saatlere eklenen hız | MMBtu/h | Tanım, düz dağıtım |
| $\bar q_{plan}$ | Değişiklikten önceki planlı düz hız | MMBtu/h | Tanım |
| $p_k$ | $k$ saatindeki planlı hız | MMBtu/h | Tanım |
| $G_k$ | Yeni plandan birikimli sapma | MMBtu | Tanım |
| $T_{Timely}$ | Timely kapısı, 13:00 CCT | saat | Order 809 |
| $T_{DA}$ | Day-ahead sonuç saati, CCT'ye çevrilmiş | saat | Aşağıdaki tablo |
| $S_{slack}$ | Sonuç ile kapı arasındaki boşluk | dakika | Tanım |

$q_{extra}$ düz dağıtımdır ve bir basitleştirmedir. Sınırları TGP tarifesi koyar. Nomination her zaman günlük miktardır ve son geçerli olan öncekilerin yerine geçer. Boru hattı, saatlik akışta aşırı değişim isteyen ya da o gün akması çoktan planlanmış miktarın altına inen bir değişikliği reddedebilir (Art. IV §2(h)). TGP akışı erken değiştirmeyi kabul ederse saatlik adım, sözleşmedeki günlük azaminin 1/24'üyle sınırlıdır (§2(d)). Formüller 24 saatlik günü varsayar. Saat değişen günlerde gaz günü yine saat 09:00'dan 09:00'a gider, yani 23 ya da 25 saattir ve 24'ün yerine o sayı konur. EPNG tarifesi bunu açıkça yazar (GT&C §1.12).

Döngülere göre kalan saat. Son sütun Doğu pazarındaki ilk etkilenen power saatidir.

| Döngü | Akış başlar (CCT) | $h_e$ | $24 - h_e$ | İlk etkilenen $k$ | Doğu saati |
|---|---|---|---|---|---|
| Timely, Evening | 09:00 | 0 | 24 | 1 | HE11 |
| Intraday 1 | 14:00 | 5 | 19 | 6 | HE16 |
| Intraday 2 | 18:00 | 9 | 15 | 10 | HE20 |
| Intraday 3 | 22:00 | 13 | 11 | 14 | HE24 |

**Pazarlar nasıl ayrılır.** Gaz saati ulusaldır, elektrik saati değildir. Birinci fark önceki gaz gününe düşen saat sayısı, yani $H_0$'dır.

| Saat dilimi | Yerel gaz günü başlangıcı ($H_0$) | Önceki gaz gününe düşen power saati | Yeni gaz gününün ilk saati |
|---|---|---|---|
| Doğu (EPT): PJM, NYISO, ISO-NE | 10:00 | 10 | HE11 |
| Merkez (CPT): SPP, ERCOT | 09:00 | 9 | HE10 |
| Pasifik (PPT): CAISO | 07:00 | 7 | HE8 |

İkinci fark $S_{slack}$'tir. Doğu saati CCT'nin bir saat ilerisindedir.

| Pazar | Day-ahead kapanış | Sonuç | CCT'de sonuç | Timely'ye kalan |
|---|---|---|---|---|
| PJM | 11:00 EPT | 13:30 EPT'den önce, "or as soon as practicable thereafter" | 12:30 | 30 dk |
| MISO | 10:30 EPT | 13:30 EPT, ön sonuç (ex-ante) | 12:30 | 30 dk |
| ISO-NE | 10:30 EPT | En geç 13:30 EPT. Yayınlar çoğunlukla 13:00 civarı | 12:30, tipik 12:00 | 30 dk sınır, yaklaşık 60 dk tipik |
| NYISO | 05:00 EPT | 11:00 EPT | 10:00 | 180 dk |
| SPP | 09:30 CPT | Programlar 13:00 CPT'ye kadar, fiyatlar ondan sonra | 13:00 | Sınırda 0 dk |
| ERCOT | 10:00 CPT | En geç 13:30 CPT | 13:30 | Sınırda −30 dk |
| CAISO | 10:00 PPT | 13:00 PPT, kılavuzunun bir yerinde "approximately" | 15:00 | −120 dk |

Süreler sınır saatlerden hesaplanmıştır. Sonuç erken gelirse boşluk büyür. Eksi işaret, Timely kapısının sonuçtan önce kapandığını gösterir.

::: dikkat
**Sayılar aynı, anlamları farklı.** Örnekte $\Delta_{12}$ de sürpriz $\Delta Q$ de 10.720 MMBtu çıkar. Bu rastlantıdır, 16 ve 8 saatlik programdan doğar. $\Delta_k$ gün içi şekildir ve gün sonunda sıfırdır. Boru hattı izin veriyorsa ek gaz gerekmez. $\Delta Q$ ise satın alınmamış, aday gösterilmemiş gazdır.

**Timely kapısı son söz değildir.** 13:00'te göndermek akış garantisi vermez. Teyit 16:30'a, planlanan miktar 17:00'ye kadar sürer. PJM'de sonuçtan sonra 30 dakikada nomination girsen bile miktarını sonradan kaybedebilirsin.

**Saatleri karıştırma.** Her karşılaştırmadan önce CCT'ye çevir. MISO fiyat dosyalarının saatleri yıl boyu EST'dir, ama kapı saatleri EPT'dir. Aynı pazarda iki saat vardır. Örneğin kışın 09:00 CST, 10:00 EST eder ve yeni gaz günü dosyadaki HE11 ile başlar. Yazın 09:00 CDT, 09:00 EST eder ve başlangıç dosyadaki HE10 olur. CCT yaz saatini izler (TGP GT&C Art. I, tanım 30).

**Her boru hattı interstate değildir.** Bu takvim FERC'in interstate kuralıdır. 18 CFR 284.12 yalnız interstate boru hatlarını bağlar. Teksas'ın büyük bölümündeki gibi eyalet içi (intrastate) bir hat kendi takvimini kullanabilir, bu ders onu kapsamaz. TGP de ulusal kural değil, örnektir. Her hattın kendi tarifesi geçerlidir.
:::

## Örnek

::: ornek
**Bu bir örnektir, gerçek santral değildir.** Program temsilidir. Saat kuralları yukarıdaki kaynaklardan gelir. Sayılar Python ile çalıştırıldı.

700 MW'lık bir CCGT (kombine çevrim santrali) PJM'dedir. HE7 ile HE22 arası 700 MW ve 7,0 MMBtu/MWh ile çalışır. Diğer saatlerde 300 MW ve 7,4 MMBtu/MWh ile çalışır. D ve D+1 günlerinin programı aynıdır.

**Adım 1, yakış.** Tam yük: 700 × 7,0 = 4.900 MMBtu/h. Düşük yük: 300 × 7,4 = 2.220 MMBtu/h. Fark 2.680 MMBtu/h.

**Adım 2, saatleri gaz gününe koy.** Gaz günü D, D günü 10:00 EPT'de başlar. İçinde D'nin HE11-HE24 saatleri ve D+1'in HE1-HE10 saatleri vardır. Tam yükte 12 + 4 = 16 saat, düşük yükte 2 + 6 = 8 saat olur.

**Adım 3, günlük miktar.** $Q_g$ = 16 × 4.900 + 8 × 2.220 = 96.160 MMBtu. $\bar q$ = 96.160 / 24 = 4.006,67 MMBtu/h. Zirve yakış düz hızın %122,3'üdür. EPNG'nin %13'lük bandıyla ölçersen sınır 4.527,53 MMBtu/h olur ve zirve bunu 372,47 MMBtu/h aşar. Bu yalnız ölçek içindir. Saatlik hakkın düz hıza eşit olduğunu varsayar ve santral EPNG'de değildir.

**Adım 4, düz akıştan sapma.**

| $k$ | Saat | $b_k$ (MMBtu/h) | $\Delta_k$ (MMBtu) |
|---|---|---|---|
| 1 | HE11, D | 4.900 | −893,33 |
| 12 | HE22, D | 4.900 | −10.720 |
| 13 | HE23, D | 2.220 | −8.933,33 |
| 20 | HE6, D+1 | 2.220 | +3.573,33 |
| 21 | HE7, D+1 | 4.900 | +2.680 |
| 24 | HE10, D+1 | 4.900 | 0 |

22:00 EPT'de santral düz akışın 10.720 MMBtu önündedir. Gece bunu geri verir. En büyük ters fark +3.573,33 MMBtu'dur.

**Adım 5, power gününün bölünmesi.** Power day D'nin toplam yakışı 96.160 MMBtu'dur. İlk 10 saat 6 × 2.220 + 4 × 4.900 = 32.920 MMBtu eder. Yani yakışın %34,23'ü önceki gaz günündedir. Aynı yerel program başka saat dilimlerinde daha az bölünür:

| Saat dilimi | Önceki gaz gününe düşen saat | MMBtu | Pay |
|---|---|---|---|
| Doğu | 10 | 32.920 | %34,23 |
| Merkez | 9 | 28.020 | %29,14 |
| Pasifik | 7 | 18.220 | %18,95 |

**Adım 6, sürpriz.** Santral gaz günü D için Timely'yi D-1'de verdi. O gün D+1'in HE7-HE10 saatlerini düşük yük saydı. Bildirdiği miktar 12 × 4.900 + 12 × 2.220 = 85.440 MMBtu, düz hızı 3.560 MMBtu/h oldu. D günü 13:30 EPT'de D+1 sonucu tam yük geldi. Açık:

$\Delta Q$ = 4 × (4.900 − 2.220) = 10.720 MMBtu. Bildirilen miktarın %12,55'idir.

**Adım 7, hangi döngü açık.** 13:30 EPT, 12:30 CCT eder. Intraday 1 kapısı (10:00) 150 dakika önce kapandı. Intraday 2 kapısına 120, Intraday 3 kapısına 390 dakika var. Aynı anda gaz günü D+1'in Timely kapısı için 30 dakikan kaldı. Santral iki işi birden yapar: bugünü onarır, yarını aday gösterir.

**Adım 8, onarımın bedeli saatlik hız olarak.**

| Döngü | Kalan saat | $q_{extra}$ (MMBtu/h) | Yeni planlı hız (MMBtu/h) | Artış | $G_{12}$, HE22 (MMBtu) | Bumping |
|---|---|---|---|---|---|---|
| Intraday 2 | 15 | 714,67 | 4.274,67 | %20,1 | −13.936 | Var |
| Intraday 3 | 11 | 974,55 | 4.534,55 | %27,4 | −16.080 | Yok |

Sağlama: 9 × 3.560 + 15 × 4.274,67 = 96.160 MMBtu. Intraday 2'yi kaçırırsan, aynı gaz için saatte 259,88 MMBtu daha fazla kapasite gerekir. Üstelik kimseyi kesemezsin. Boru hattı doluysa ve hakkın firm değilse gaz gelmeyebilir.

$G_{12}$ neden büyüyor? Intraday 2'de yeni hız $k = 10$ saatinde başlar, yani HE22'ye kadar 3 saat işler. Intraday 3'te $k = 14$ saatinde başlar ve HE22'den sonradır. Bu yüzden Intraday 3 ile santral HE22'ye eski 3.560 MMBtu/h hızıyla gelir ve boru hattından plana göre 16.080 MMBtu fazla çekmiş olur.
:::

## Veride nerede görürsün

::: veri
**Bugün.** Ulusal bir nomination akışı yoktur. 18 CFR 284.13, interstate boru hatlarına kullanılabilir kapasiteyi, tasarım miktarlarını ve planlanan miktarları yayımlatır. Her boru hattı bunları kendi informational postings (bilgi sayfaları) bölümünde verir. Stres duyuruları critical notices (kritik duyurular) bölümündedir. TGP, pooling ve bölgesel pozisyon bildirimlerini Interactive Website'ta verir (LMS-MA §7(a)(ii)).

**2027-01-01'den sonra.** Order 587-AB, "Gas Electric Coordination" adlı yeni bir yayın kategorisi getirir. Doğrudan boru hattına bağlı santraller için örnek alanlar şunlardır: Cycle Indicator (Cycle), Effective Gas Day, Effective Time, santral konumu, ölçüm esası, yayın tarihi ve saati, scheduled quantity. Standart bunları "examples of the data that could be posted" diye listeler. Boru hatları aynı alanları yayımlamayabilir. Kural yenidir, henüz uygulanmıyor.

**Santral yakışı.** Buradaki kaynakların hiçbiri bunu günlük yayımlamaz. Yakıta göre saatlik üretimi EIA-930 (federal saatlik şebeke verisi) ve ISO'ların fuel mix (yakıt karışımı) akışlarında görürsün. Yakışı bunlardan tahmin edersin.

**Day-ahead sonucu.** $T_{DA}$'yı fiyat yayınlarından okursun. PJM Data Miner'da `da_hrl_lmps`, MISO'da `YYYYMMDD_da_exante_lmp.csv`, NYISO'da `damlbmp_zone`, ISO-NE'de `WW_DALMP_ISO_YYYYMMDD.csv`. ISO-NE dosyasındaki damga, dosyanın ne zaman üretildiğini gösterir. 2026-09-14 ile 2026-12-28 arasındaki günlere ait on dosyanın dokuzunda damga 12:42 ile 13:24 Doğu saati arasındadır. Biri 14:42'dir, 2026-09-14'te.
:::
