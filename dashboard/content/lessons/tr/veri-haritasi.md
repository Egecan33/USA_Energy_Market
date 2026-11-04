---
id: veri-haritasi
track: veriye-dokunma
title: "ABD veri haritası: neden tek platform yok"
minutes: 20
status: taslak
as_of: 2026-11-01
updated: 2026-11-04
labs: []
sources:
  - title: "Federal Power Act Section 220, 16 U.S.C. § 824t"
    url: "https://www.law.cornell.edu/uscode/text/16/824t"
    section: "(a)(1), (a)(2), (a)(4), (b)(1), (b)(2), (c)(2), (d), (f); 2026-11-01'de okundu"
  - title: "Natural Gas Act Section 23, 15 U.S.C. § 717t-2"
    url: "https://www.law.cornell.edu/uscode/text/15/717t-2"
    section: "(a)(1), (a)(2); gaz tarafındaki paralel hüküm"
  - title: "18 CFR 35.28, Open access and RTO rules"
    url: "https://www.law.cornell.edu/cfr/text/18/35.28"
    section: "(g)(4), (g)(5)(i)-(ii), (g)(10)(i)-(ii)"
  - title: "18 CFR 35.10b, Electric Quarterly Reports"
    url: "https://www.law.cornell.edu/cfr/text/18/35.10b"
    section: "(a), (b), (c), (d); metin yeni tarihleri gösterir, FERC henüz uygulamıyor"
  - title: "FERC Order 917, 91 FR 14306, 2026-03-24"
    url: "https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm"
    section: "PP 2, 35-39, 64-67, 86-92, 113, 117-136; yürürlük 2026-05-26"
  - title: "FERC Order 2001, 67 FR 31044, 2002"
    url: "https://www.govinfo.gov/content/pkg/FR-2002-05-08/html/02-10806.htm"
    section: "EQR'ın kuruluşu, 30-120 gün gecikme gerekçesi"
  - title: "FERC Order 889, 61 FR 21736, 1996"
    url: "https://www.govinfo.gov/content/pkg/FR-1996-05-10/html/96-10693.htm"
    section: "OASIS ve standards of conduct"
  - title: "FERC Order 719, 73 FR 64100, 2008"
    url: "https://www.govinfo.gov/content/pkg/FR-2008-10-28/html/E8-25246.htm"
    section: "Teklif verisi gecikmesi ve maskeleme"
  - title: "FERC Order 760, 77 FR 26674, 2012"
    url: "https://www.govinfo.gov/content/pkg/FR-2012-05-07/html/2012-9847.htm"
    section: "RTO verisinin FERC'e kamuya kapalı teslimi"
  - title: "FERC Order 768, 77 FR 61896, 2012"
    url: "https://www.govinfo.gov/content/pkg/FR-2012-10-11/html/2012-23746.htm"
    section: "EQR'ın 4,000,000 MWh üstü non-public utility'lere genişlemesi"
  - title: "FERC Order 844, 83 FR 18134, 2018"
    url: "https://www.govinfo.gov/content/pkg/FR-2018-04-25/html/2018-08609.htm"
    section: "Uplift ve operatör commitment raporları"
  - title: "Fifth Circuit, Order 720 iptal kararı, 2011-10-24"
    url: "https://www.ca5.uscourts.gov/Opinions/pub/10/10-60066-CV0.wpd.pdf"
    section: "Natural Gas Act yetki sınırı"
  - title: "18 CFR 37.5, 37.6, 37.7, OASIS"
    url: "https://www.law.cornell.edu/cfr/text/18/37.5"
    section: "37.5(a), (c), (d); 37.6; 37.7 saklama süreleri"
  - title: "40 CFR 75.64, Quarterly reports"
    url: "https://www.law.cornell.edu/cfr/text/40/75.64"
    section: "Çeyrek sonundan 30 gün sonrası son tarih"
  - title: "16 TAC §25.506, Texas protocols for market information"
    url: "https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-506"
    section: "D+2, D+3, D+7, D+60 takvimi; (d) 2025-05-28 değişikliği"
  - title: "18 CFR 284.13, Reporting requirements for interstate pipelines"
    url: "https://www.law.cornell.edu/cfr/text/18/284.13"
    section: "(d) kapasite ve program yayımı"
  - title: "EIA Wholesale Electricity Market Portal"
    url: "https://www.eia.gov/electricity/wholesalemarkets/"
    section: "Portal metni; dosyaların donmuş arşiv olduğu 2026-11-01'de sınandı"
  - title: "EIA wholesale fiyat sayfası"
    url: "https://www.eia.gov/electricity/wholesale/"
    section: "ICE hub dosyaları, iki haftalık güncelleme; 2026-10-29 arşiv kopyası"
  - title: "EIA-923 sayfası"
    url: "https://www.eia.gov/electricity/data/eia923/"
    section: "Ağustos 2026 verisi 2026-10-23'te çıktı"
  - title: "api.data.gov Developer Manual"
    url: "https://api.data.gov/docs/developer-manual/"
    section: "Varsayılan saatte 1,000 istek; hizmete göre değişebilir"
  - title: "EIA-930 form talimatları"
    url: "https://www.eia.gov/survey/form/eia_930/instructions.pdf"
    section: "Dosyalama saatleri, hour-ending kuralı, yeniden gönderim; onay 07/31/2029'a kadar; 2026-09-16 arşiv kopyası"
  - title: "EIA-930 Reference Tables"
    url: "https://www.eia.gov/electricity/930-content/EIA930_Reference_Tables.xlsx"
    section: "BA sayımı: 60 ABD BA'sı; 2026-11-01 güncellemesi"
  - title: "EIA-930 BALANCE dosyası, Temmuz-Aralık 2026"
    url: "https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_2026_Jul_Dec.csv"
    section: "Kolon adları; 2026-11-01 15:42 GMT sürümü"
  - title: "PUDL, EIA-930 hourly operations"
    url: "https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/stable/core_eia930__hourly_operations.parquet"
    section: "İkincil kopya; ERCO örneği ve Temmuz 2026 denge sınaması"
  - title: "PUDL, FERC EQR işlemleri 2026q2"
    url: "https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/ferceqr/core_ferceqr__transactions/2026q2.parquet"
    section: "İkincil kopya, CC-BY-4.0; Newark Energy Center, Haziran 2026"
  - title: "PUDL, EPA CEMS saatlik emisyon"
    url: "https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/stable/core_epacems__hourly_emissions.parquet"
    section: "İkincil kopya; Newark U001 ve U002, Haziran 2026"
  - title: "PUDL, EIA-923 aylık üretim ve yakıt"
    url: "https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/stable/core_eia923__monthly_generation_fuel.parquet"
    section: "İkincil kopya; EIA plant 58079, Haziran 2026"
  - title: "FERC EQR Data Dictionary v3.5"
    url: "https://www.ferc.gov/sites/default/files/2020-11/Data_Dictionary_V3_5_Clean.pdf"
    section: "Field 53, 56-58, 64-70"
  - title: "PJM Data Miner 2 API Guide"
    url: "https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf"
    section: "Anahtar, 50,000 satır sınırı; 2026-11-01'de okundu"
  - title: "PJM Data Miner 2 sayfası"
    url: "https://www.pjm.com/markets-and-operations/etools/data-miner-2"
    section: "Dakikada 600 ve 6 bağlantı; 2026-11-01'de okundu"
  - title: "PJM Data Availability"
    url: "https://www.pjm.com/markets-and-operations/etools/data-miner-2/data-availability"
    section: "Dört ay gecikmeli maskeli teklif; kapalı veri listesi"
  - title: "PJM Data Miner ve eData Terms of Use"
    url: "https://www.pjm.com/-/media/DotCom/etools/edatafeed/data-license-agreement-edata-feed-data-miner-2.pdf"
    section: "§1, yeniden yayım yasağı"
  - title: "PJM Manual 33, rev. 21, 2026-04-22"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m33.pdf"
    section: "Üyelik ücretleri"
  - title: "MISO Real-Time Data APIs bildirimi"
    url: "https://www.misoenergy.org/markets-and-operations/rtdataapis/"
    section: "2025-12-12'den beri yalnız JSON"
  - title: "MISO KA-01489, Data Exchange"
    url: "https://help.misoenergy.org/knowledgebase/article/KA-01489/en-us"
    section: "Dakikada 100, günde 24,000 çağrı; ABD dışı için IP whitelist"
  - title: "ERCOT Public API, Known Limitations"
    url: "https://developer.ercot.com/applications/pubapi/known-limits/"
    section: "Geographic Rate Limiting; dakikada 30 istek; 2026-11-01'de okundu"
  - title: "SPP Public Data Access v3, 2023-07-07"
    url: "https://www.spp.org/Documents/28853/SPP%20Public%20Data%20Access%2020230707.pdf"
    section: "Programatik erişim FTP ile"
  - title: "SPP Markets Public Data Guide v36, 2026-09-17"
    url: "https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip"
    section: "Teklifler: 'Published 90 days after OD'"
  - title: "SPP Terms and Conditions"
    url: "https://www.spp.org/terms-conditions/"
    section: "Ticari kullanım için önceden yazılı izin"
  - title: "NYISO Market Services Tariff"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "6.3 teklif yayımı; 4.2.5 programlar gizli; 2026-10-29 belgesi"
  - title: "ISO-NE Attachment D"
    url: "https://www.iso-ne.com/static-assets/documents/regulatory/tariff/attach_d/attachment_d.pdf"
    section: "Dördüncü takvim ayının ilk günü kuralı"
  - title: "ISO-NE Web Services Data"
    url: "https://www.iso-ne.com/participate/support/web-services-data"
    section: "Onaylı kullanıcı başvurusu"
  - title: "gridstatus README"
    url: "https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/README.md"
    section: "Kapsam ve 'minimally processed' tanımı; sürüm 0.37.0"
  - title: "gridstatus CHANGELOG"
    url: "https://raw.githubusercontent.com/gridstatus/gridstatus/main/CHANGELOG.md"
    section: "MISO sertifika düzeltmesi v.Next altında; 2026-11-01'de okundu"
  - title: "Grid Status Terms of Use"
    url: "https://www.gridstatus.io/legal/terms_of_use.pdf"
    section: "§1.1.1, §1.2, §4.1, §4.2, §4.4; güncelleme 2026-04-02"
  - title: "Grid Status fiyat sayfası bileşeni"
    url: "https://www.gridstatus.io/_mkt-assets/PricingPage-DVvwf1Gi.js"
    section: "Free: ayda 250 istek, 500,000 satır; dolar fiyatı yok"
  - title: "PUDL Data Access"
    url: "https://catalystcoop-pudl.readthedocs.io/en/nightly/data_access.html"
    section: "Kapsanan veri setleri; EQR ayrı paket"
  - title: "DOE FY2027 bütçe talebi, EIA"
    url: "https://www.energy.gov/documents/doe-fy-2027-volume-2-eia"
    section: "FTE, maaş ve platform taşıma satırları; Nisan 2026"
quiz:
  - q: "Çalışma günü 2026-03-10. ISO-NE'nin maskeli teklifleri hangi gün yayımlanır?"
    choices: ["2026-06-08", "2026-06-10", "2026-07-01", "2026-08-01"]
    answer: 2
    why: "ISO-NE gün saymaz. Kural, dördüncü takvim ayının ilk günüdür: Ocak verisi 1 Mayıs'ta çıkar, Mart verisi 1 Temmuz'da çıkar. Gecikme burada 113 gündür. 2026-06-08 MISO'nun D+90 cevabıdır. ISO-NE'de gecikme, aydaki güne göre 90 ile 123 gün arasında oynar. Bu yüzden zamanlayıcı ayın 1'ine kurulur, gün sayısına değil."
  - q: "Bir BA için net generation 40,000, total interchange +1,500 (net ihracat), bildirilen demand 37,800 MWh. Normalize artık kaçtır, %1 sınaması ne der?"
    choices: ["0.00%, geçer", "+1.75%, kalır", "+1.85%, kalır", "+9.79%, kalır"]
    answer: 2
    why: "Artık 40,000 - 1,500 - 37,800 = 700 MWh, bölen demand'dir: 700 / 37,800 = +1.85%. 1.75% bölen olarak üretimi kullanır. 9.79% interchange'i yanlış işaretle toplar. Sonuç bir veri hatası kanıtı değildir. PJM ve MISO Temmuz 2026'da bu sınamayı saatlerin çoğunda geçemez. Kalıcı artık çoğu zaman tanım farkına işaret eder, ama sebebi BA bazında sınanmalıdır."
  - q: "PJM üyesi değilsin. 1,000 node için 5 dakikalık veriyi 7 gün boyunca çekeceksin. Çağrı başına 50,000 satır, dakikada 6 bağlantı sınırı var. Bir çağrıyı bir bağlantı sayarsan süre yaklaşık kaçtır?"
    choices: ["4 saniye", "1 dakika", "6.8 dakika", "41 dakika"]
    answer: 2
    why: "R = 1,000 × 288 × 7 = 2,016,000 satır. C = tavan(2,016,000 / 50,000) = 41 çağrı. t = 41 / 6 = 6.83 dakika. 41 dakika, dakikada 6 bağlantıyı unutmaktır. 4 saniye üye hızıdır: 41 / 600 dakika. 1 dakika tek günlük çekimdir. Sınır satırda değil, çağrı ve dakika çarpımındadır, bu yüzden üye ile üye olmayan arasında 100 kat fark vardır."
  - q: "Bir analist ERCOT içinde satış yapan bir Teksas santralinin gelirini EQR'dan aramaya başlıyor ve kayıt bulamıyor. En doğru okuma hangisi?"
    choices: ["PUDL kopyası eksiktir, FERC'in kendi dosyası bu satırları taşır", "Satıcı dosyalamayı atlamıştır, FERC'e bildirilmelidir", "Beklenen sonuçtur: FPA 220(f) ERCOT içi işlemleri dışarıda bırakır, kaynak ERCOT'un 60 günlük raporlarıdır", "Veri bir çeyrek gecikmelidir, sonraki dosyada gelir"]
    answer: 2
    why: "Section 220 ERCOT alanı içindeki işlemlere uygulanmaz ve 18 CFR 35.10b ERCOT içinde satış yapan kuruluşları non-public utility tanımının dışında tutar. Federal şeffaflık yetki sınırında durur. Teksas'ta aynı bilgi 16 TAC §25.506 ile gelir: D+60'ta adı açık resource çıktısı ve teklif eğrileri. Yani boşluk bir veri hatası değil, haritanın kendisidir."
  - q: "Newark Energy Center, Haziran 2026: EQR 192,760 MWh, EIA-923 191,588 MWh, EPA CEMS 198,598 MWh. Analist CEMS'in yaklaşık %3 fazla olmasını veri hatası sayıyor. Doğru yorum hangisi?"
    choices: ["CEMS hatalıdır, EPA verisi kullanılmamalıdır", "Fark tanımdan gelir: CEMS gross MWge, EIA-923 net, EQR uzlaşan enerjidir; aynı santralde 2025 oranı da benzerdir", "EQR yanlıştır, çünkü üç node ile iki ünite eşleşmez", "Fark saat dilimi kaymasıdır ve bir aylık toplamda kalır"]
    answer: 1
    why: "EIA-923 / CEMS = 0.9647, Haziran 2025'te 0.9684 idi. Oran kararlıysa fark kaynaktan değil, tanımdan gelir: iç tüketim gross çıktıda vardır, net üretimde yoktur. EQR / EIA-923 = 1.0061, yani uzlaşan enerji ile net üretim yüzde 1 içindedir. Saat kayması aylık toplamı değiştirmez, saatlik korelasyonu bozar. Bu sınama tek santrallik bir sonuçtur, genel kural diye okunmamalıdır."
---

ABD'de elektrik verisinin tek bir adresi yoktur. Fiyatı RTO (Regional Transmission Organization) yayımlar. İstatistiği federal istatistik kurumu EIA (Energy Information Administration) toplar. İşlem kaydı federal düzenleyici FERC'e gider. Baca ölçümü çevre kurumu EPA'dadır. Birleşik görünümü özel şirketler satar. Bunun sebebi teknik değildir. Yasa düzeni böyle kurar: Federal Power Act Section 220, FERC'e önce özel fiyat yayıncılarına dayanmasını söyler ve ERCOT'u dışarıda bırakır. Bu yüzden ABD'de veri işi sorguyla başlamaz, üç soruyla başlar: bu rakamı hangi kurum yayımlar, hangi yasal amaçla toplar, kaç gün sonra açıklar? Bu ders o haritayı kurar ve dört hesabı öğretir: yayım gecikmesi, denge sınaması, satır bütçesi ve katmanlar arası uzlaştırma. Durum 2026-11-01 tarihlidir.

## Nasıl çalışır

### Yasa neden tek platform kurmaz

Federal Power Act (FPA), federal elektrik yasasıdır. Section 220'yi EPAct 2005 ekledi. Madde FERC'e fiyat şeffaflığını kolaylaştırma görevi verir, ama kendi platformunu kurmasını istemez:

- **(a)(4)**: FERC mevcut yayıncılara "shall rely on such publishers and services to the maximum extent possible". Yani özel fiyat yayıncılarına ve trade processing hizmetlerine olabildiğince dayanır. Kendi elektronik sistemini ancak bu yayınlar yetersiz kalırsa kurabilir.
- **(b)(1)**: Piyasanın işleyişine zarar verecek ya da sistem güvenliğini tehlikeye atacak bilgi kapsam dışıdır.
- **(b)(2)**: İşlem bazlı bilginin zamansız yayımı collusion (gizli anlaşma) kolaylaştırıyorsa kural buna karşı korur.
- **(c)(2)**: Türev düzenleyicisi CFTC'nin münhasır yetkisine dokunmaz.
- **(d)**: "De minimis market presence" olan kuruluşa raporlama yükü koymaz.
- **(f)**: ERCOT alanı içindeki işlemlere uygulanmaz.

Parçalanmanın dört sebebi vardır.

**Yetki parçalıdır.** ERCOT işlemleri FPA 220'nin dışındadır. Teksas kendi takvimini 16 TAC §25.506 ile yazar. Güneydoğu'da merkezi bir piyasa yoktur, bu yüzden yayımlanacak bir clearing price de yoktur. Oradaki kamu kaydı dört ince katmandır: SEEM'in (Southeast Energy Exchange Market) 15 dakikalık non-firm işlemleri, EIA-930 saatlik işletme verisi, FERC'in EQR işlem kayıtları ve utility'lerin OASIS iletim siteleri.

**Her kurum kendi yasal amacı için toplar.** EIA istatistik, FERC tarife dosyası, EPA emisyon uyumu, DOE acil durum, NERC güvenilirlik için veri ister. Aynı santral birkaç yerde farklı tanımla görünür.

**Her RTO kendi tarifesiyle yayımlar.** 18 CFR 35.28(g)(5)(i) her RTO'ya "must release its offer and bid data within three months" der, ama FERC farklı bir süreyi onaylayabilir. Bu yüzden gecikme PJM'de dört ay, MISO'da 90 gün, ISO-NE'de takvime bağlıdır.

**Gecikme bilinçlidir.** FERC, Order 2001'de işlem verisini toplulaştırmayı reddetti. Gerekçesi açıktır: raporlar "already create a lag of 30-120 days. This lag reduces any potential harm to competitors". ABD'nin pazarlığı şudur: ad ve fiyat görünür, bedeli zamandır.

Gazda da aynı desen vardır. Natural Gas Act Section 23, FPA 220'nin aynasıdır. Interstate pipeline'lar her noktada kapasite ve program yayımlar (18 CFR 284.13(d)). Sınırı ise mahkeme çizdi: Fifth Circuit 2011-10-24'te Order 720'yi FERC'in Natural Gas Act yetkisini aştığı için iptal etti.

### Yasal zincir

| Yıl | Araç | Ne yaptı |
|---|---|---|
| FPA 205(c) | Yasa | Tarifeler dosyada ve kamuya açık. FERC, EQR'ı bu görevin yerine getirilme yolu sayar |
| 1996 | Order 889 | OASIS'i (Open Access Same-Time Information System) kurdu: iletim kapasitesi ve fiyatı için elektronik bilgi |
| 2002 | Order 2001 | EQR'ı (Electric Quarterly Report) kurdu. Her satış sözleşme ve işlem satırıyla bildirilir |
| 2005 | EPAct 2005 | FPA 220 ve NGA 23 eklendi |
| 2008 | Order 719 | Teklif verisi gecikmesini üç aya indirdi, kimlikleri maskeledi |
| 2012 | Order 760 | RTO'lar teklif, ödül, çıktı, shift factor ve FTR (financial transmission right) verisini FERC'e sürekli verir. Bu teslim kamuya kapalıdır |
| 2012 | Order 768 | EQR'ı yıllık 4,000,000 MWh üstü non-public utility'lere genişletti |
| 2018 | Order 844 | Uplift (piyasa fiyatının karşılamadığı maliyet ödemesi) ve operatör commitment raporlarını getirdi |
| 2026 | Order 917 | EQR için XBRL-CSV ve RTO raporları. 2026-05-26'da yürürlüğe girdi, yeni pencere henüz işlemiyor |

Order 760 önemli bir ayrımı gösterir. FERC çoğu veriyi görür, kamu görmez. Regülatörün elinde bir merkezi depo oluşur, ama bu depo yayın platformu değildir.

### Federal katman

D çalışma gününü, M ayı gösterir. M+2, ay bittikten yaklaşık iki ay sonra demektir. EPT, Eastern Prevailing Time'dır.

| Sistem, kurum | Yasal amaç | Tane | Gecikme | Fiyat |
|---|---|---|---|---|
| EIA-930 | İstatistik | BA, saat | Talep operasyon saatinden sonra 60 dakika içinde. Günlük dosya ertesi gün 07:00 EPT | Yok |
| EIA-923 | İstatistik | Santral, ay | Yaklaşık M+2. Ağustos 2026 verisi 2026-10-23'te çıktı | Yok |
| EIA ICE hub dosyaları | İstatistik | Yedi hub, gün | İki haftada bir | Var, izinle yayımlanır |
| FERC EQR | Tarife dosyası | İşlem, teslim noktası | Çeyrek sonu artı bir ay | Var |
| FERC Form 714 | Düzenleyici rapor | BA, saat | Yıllık, 1 Haziran | Yok |
| OASIS | Open access | Yol, saat | Sürekli, ama tek bir URL yoktur. ATC ve TTC yalnız 20 gün çevrimiçi kalır | İletim fiyatı |
| EPA CAMPD | Emisyon uyumu | Ünite, saat | Rapor çeyrek artı 30 gün, kamuya yaklaşık 2-3 ay | Yok |
| DOE-417 | Acil durum | Olay | Yıllık özetler | Yok |
| NERC GADS | Güvenilirlik | Ünite | Ünite verisi gizli | Yok |

BA (balancing authority), kendi alanında üretim ve tüketimi dengede tutan kurumdur. EIA'nın 2026-11-01 referans tablosu 68 aktif kod listeler, 60'ı ABD'dedir. Bu 60 kodun 53'ü talep verir, 7'si yalnız üretim yapar. Federal Register'daki 63 ve portaldaki 64 eski sayımlar gibi görünür, 60'ı kullan.

Federal katmanda saatlik ulusal piyasa fiyatı yoktur. EIA'nın Wholesale Electricity Market Portal'ı bu boşluğu kapatır gibi görünür, ama 2026-11-01 itibarıyla dosyaları donmuş arşivdir: 2025 dosyalarının `Last-Modified` tarihi 2025-06-24'tür.

### Operatör katmanı ve erişim testi

Ortak protokol yoktur. Her operatör ayrı bir entegrasyondur. Aşağıdaki test 2026-11-01'de iki turda yapıldı: ilk tur yaklaşık 18:15-18:45 UTC arasında, doğrulama turu daha sonra. İkisi de tek ağdan, hesapsız, anahtarsız ve tarayıcısız istemciyle çalıştı. ABD adresinden tekrarlanmadı, çıkış ülkesi doğrulanmadı. Bir ret kalıcı kuralı kanıtlamaz, yalnız o anki sonucu gösterir.

| Sistem | Erişim kuralı | Test edilen host | Sonuç |
|---|---|---|---|
| PJM | Ücretsiz anahtar ve PJM hesabı. Üye olmayan, iç kullanımı e-postayla onaylar | `api.pjm.com` | 403, Radware, anahtar kontrolünden önce. Sebep belirsiz |
| MISO, açık | Anahtar yok. 2025-12-12'den beri yalnız JSON, dakikada bir çağrı ricası | `public-api.misoenergy.org` | 200 JSON |
| MISO, anahtarlı | Ücretsiz subscription key. ABD dışından yalnız IP whitelist | `apim.misoenergy.org` | 403, Azure Application Gateway |
| ERCOT | API: kullanıcı, parola, subscription key. Belge: "regions outside the United States of America are restricted" | `api.ercot.com`, `www.ercot.com` | 19 yolun 19'unda 403. `developer.ercot.com` 200 |
| SPP | Belgeli REST yok, programatik erişim FTP ile | `portal.spp.org/file-browser-api/` | Zaman aşımı |
| CAISO | Anahtarsız olduğu yalnız client kodunda görülüyor, birincil metin okunmadı | `oasis.caiso.com` | Yerel DNS hatası. `dns.google` adı çözdü |
| NYISO | Bilinen anahtar yok | `oasis-postings.prod.nysdi.com` | 403, CloudFront |
| ISO-NE, web | Hesap yok, oturum çerezi gerekli | `www.iso-ne.com/transform/csv/` | Soğuk 403. Çerezle 7 raporun 7'si 200 |
| ISO-NE, API | Onaylı kullanıcı, HTTP Basic | `webservices.iso-ne.com` | 401 |
| EIA | API için ücretsiz anahtar. Altı aylık CSV ve bulk dosyaları anahtarsız | `api.eia.gov/v2/`, `www.eia.gov` | API 403 `API_KEY_MISSING`. CSV önce 403, sonra 200 |
| FERC | Kamuya açık | `www.ferc.gov`, `eqrreportviewer.ferc.gov` | 403 Cloudflare, zaman aşımı |
| EPA CAM | data.gov anahtarı | `api.epa.gov/easey/` | 403 `API_KEY_MISSING` |
| CFTC | Anahtar yok | `publicreporting.cftc.gov` | 200 |
| PUDL | Hesap yok | `s3.us-west-2.amazonaws.com/pudl.catalyst.coop` | 200 |
| Grid Status | Hesap ve anahtar | `api.gridstatus.io/v1/datasets` | 401 `Missing API Key.` |

401 ve `API_KEY_MISSING` iyi haberdir: host erişilebilir, yalnız kimlik ister. Kenar güvenlik duvarından gelen 403 ise anahtar almanın çözmeyeceği bir ret olabilir. MISO ve NYISO'nun yeni host'larında bir adım daha vardır: Python'un varsayılan sertifika deposunda GlobalSign Root R46 yoktur, bu yüzden istek önce TLS'te kalır. Yukarıdaki 403'ler bu kök eklendikten sonraki sonuçtur.

### Özel katman

Yasanın boş bıraktığı yeri özel şirketler ve açık projeler doldurur.

- **`gridstatus`** açık kaynak Python istemcisidir. 0.37.0 sürümü 13 sınıf ve 527 `get_*` metodu taşır. ABD tarafı 11 sınıf ve 462 metottur. README'si kendini "minimally processed data" diye tanımlar. Depolama katmanı yoktur, gecikmesi kaynağın gecikmesidir.
- **Grid Status API** aynı şirketin barındırılan ürünüdür. Ortak şema, arşiv ve sürüm sorgusu satar. Fiyat listesi yayımlanmaz. Free plan ayda 250 istek ve 500,000 satırdır.
- **PUDL** (Public Utility Data Liberation) federal veriyi Parquet olarak düzenler. EIA, FERC ve EPA verisi hesapsız açıktır, EQR paketi CC-BY-4.0'dır. RTO'ların nodal fiyatını, yani LMP'yi (locational marginal price) taşımaz.

Federal katman için PUDL, RTO katmanı için `gridstatus` bir arada çalışır. Tek platform yerine iki ayrı toplayıcı oluşur.

### Zemin hareket ediyor

- **EQR.** Order 917 yeni XBRL-CSV sistemi kurar. Pencere çeyrek sonrasına dört aya çıkacak, ama FERC takvim vermedi. 2026-05-26'da index publisher ve broker alanları, `BA-Billing Adjustment` sınıfı ve kapasite devir alanı kalktı. Order 917 P 113, bazı resettlement'ların (sonradan düzeltilen uzlaştırma) EQR'a anlamlı yazılamayacağını da kabul eder.
- **EIA.** Federal personel (FTE), FY2025'te 353'ten FY2026'da 246'ya indi, yani yüzde 30.3 azaldı. FY2027 talebi maaş kalemini yüzde 13.5 düşürür ve eski sistemlerden yeni platforma geçişi fonlar. Temel anketler sürüyor. Route ve dosya düzeni değişikliği beklemek bir çıkarımdır, bütçe belgesi bunu söylemez.
- **Kodlar.** 2026-04-01'de SPP'nin RTO West genişlemesiyle `SWPW` açıldı, `WACM` ve `WAUW` kapandı. Uzun EIA-930 serisi bu kırılmayı içerir.
- **İstemci.** MISO 2026-10-22'de sertifika zincirini değiştirdi. PyPI'daki `gridstatus` 0.37.0 anahtarlı MISO ağ geçidine bu yüzden ulaşamaz. Düzeltme yalnız `main` dalındadır.

## Hesap

Bu derste tek bir piyasa formülü yoktur. Dört küçük hesap vardır, her biri haritanın bir sorusunu yanıtlar.

### 1. Rakam ne zaman yayımlanır

::: formul
$$
T_s(d) =
\begin{cases}
d + k_s & \text{fixed day rule} \\
\mathrm{EOM}(d) + k_s & \text{monthly rule} \\
\mathrm{EOQ}(d) + k_s & \text{quarterly rule} \\
\mathrm{FOM}(d, 4) & \text{ISO-NE}
\end{cases}
\qquad
L_s(d) = T_s(d) - d
$$
:::

| Terim | Anlam | Birim |
|---|---|---|
| $d$ | Çalışma günü ya da işlem günü | Tarih |
| $s$ | Veri kaynağı ve ürünü | Etiket |
| $k_s$ | O kaynağın kural gecikmesi | Gün ya da takvim ayı |
| $\mathrm{EOM}(d)$ | $d$ gününün ayının son günü | Tarih |
| $\mathrm{EOQ}(d)$ | $d$ gününün takvim çeyreğinin son günü | Tarih |
| $\mathrm{FOM}(d,4)$ | $d$ ayından dört takvim ayı sonraki ayın ilk günü | Tarih |
| $T_s(d)$ | Kuralın izin verdiği yayım günü | Tarih |
| $L_s(d)$ | Gözlem ile yayım arasındaki gecikme | Gün |

$k_s$ kaynağa göre değişir. Piyasalar burada ayrılır.

| Kaynak | Ürün | Kural | Tanımlayan metin |
|---|---|---|---|
| ERCOT | Toplulaştırılmış teklif ve çıktı | D+2 | 16 TAC §25.506 |
| ERCOT | Seçilen en yüksek teklif, adıyla | D+3 | 16 TAC §25.506 |
| ERCOT | 50 × gaz endeksi üstü teklifler | D+7, koşullu | 16 TAC §25.506 |
| ERCOT | Adı açık teklif ve resource çıktısı | D+60 | 16 TAC §25.506(c) |
| MISO | Maskeli teklifler | D+90. `20260803_da_co.zip` 2026-11-01'de çıktı | Canlı dosya, MISO rehberi üç ay der |
| SPP | Maskeli teklifler | "Published 90 days after OD" | Data Guide v36 |
| NYISO | İsimsiz teklifler | "three months after the Bids are submitted" | MST 6.3. Dosyanın kendisi görülmedi |
| ISO-NE | Maskeli teklifler | Dördüncü takvim ayının ilk günü | Attachment D |
| PJM | Maskeli teklifler | "four month delay" | Data Availability |
| FERC'e bağlı RTO'lar | Bölge ve gün bazında uplift | EOM + 20 takvim günü | 18 CFR 35.28(g)(10)(i) |
| FERC'e bağlı RTO'lar | Kaynak bazında aylık uplift | EOM + 90 gün | 18 CFR 35.28(g)(10)(i) |
| FERC EQR | Satıcı dosyası, bugün | EOQ + bir ay | Order 917 P 64 |
| FERC EQR | Satıcı dosyası, yeni sistemle | EOQ + dört ay | Order 917 PP 64-67, takvimsiz |
| EPA | Ünite raporu | EOQ + 30 gün, kamuya daha geç | 40 CFR 75.64 |

CAISO'nun 90 gün kuralı yalnız client kodunda görülüyor, tarife metni okunmadı. Bu yüzden tabloda yok. ISO-NE'de gecikme sabit değildir: 2020-2030 arasındaki her gün için 90 ile 123 gün arasında oynar. EQR'da bugünkü gecikme 2026 boyunca 30 ile 122 gün arasındadır. Bu sonuç Order 2001'in "30-120 days" ifadesiyle uyuşur. Yeni pencereyle aralık 120 ile 214 güne çıkar.

Tablodaki birçok tarih son başvuru tarihidir, yayım anı değildir. EQR ve EPA'da dosyanın kamuya ve aynalara ulaşması daha sonra olur. Örneğin 2026q2 EQR dosyası PUDL'a çeyrek sonundan 64 gün sonra geldi.

::: dikkat
CFR metnine güvenme. Cornell'deki 18 CFR 35.10b, Q1 için 31 Temmuz yazar. Fakat FERC, Order 917 P 64'te "we will not implement this change until the new XBRL-CSV system is operational" der. Bugünkü son tarihler çeyrek sonrası bir aydır: 30 Nisan, 31 Temmuz, 31 Ekim, 31 Ocak. Yeni takvim sistem açılınca işler ve FERC tarih vermedi.
:::

### 2. EIA-930 kendi içinde tutuyor mu

EIA-930 formu, talep, üretim ve tie flow (komşu alanla hat akışı) değerlerinin "balance hourly" olmasını bekler. Formül işaretini canlı değerlerden alır: pozitif interchange, BA'nın net ihracatıdır.

::: formul
$$D_{b,h} = NG_{b,h} - TI_{b,h}$$

$$\varepsilon_{b,h} = \frac{NG_{b,h} - TI_{b,h} - D_{b,h}}{D_{b,h}}$$

$$e_{b,h} = \frac{F_{b,h} - D_{b,h}}{D_{b,h}}$$
:::

| Terim | Anlam | Birim | Kolon |
|---|---|---|---|
| $b$, $h$ | BA kodu ve hour-ending saat | Etiket, UTC | `Balancing Authority`, `UTC Time at End of Hour` |
| $D_{b,h}$ | Bildirilen talep | MWh | `Demand (MW)` |
| $NG_{b,h}$ | Net üretim. Depolamaya giren enerji negatif görünür | MWh | `Net Generation (MW)` |
| $TI_{b,h}$ | Toplam interchange | MWh | `Total Interchange (MW)` |
| $F_{b,h}$ | Bir gün önceki talep tahmini | MWh | `Demand Forecast (MW)` |
| $\varepsilon_{b,h}$ | Normalize denge artığı | Oran | Hesaplanır |
| $e_{b,h}$ | Tahmin hatası | Oran | Hesaplanır |

Kolon başlıkları MW der, form ise "hourly integrated values" tanımlar. Değerleri MWh oku. Hata toleransı form talimatında yazılıdır: bir saatte 10 MWh'yi aşan beklenmedik hata 30 gün içinde yeniden gönderilir.

Denge her yerde tutmaz. Temmuz 2026, bildirilen değerler, sınama: artığın mutlak değeri talebin yüzde 1'ini aşıyor mu?

| BA | Ortalama talep (MWh/h) | Ortalama $\varepsilon$ | Aralık | Yüzde 1'i aşan saatler |
|---|---:|---:|---:|---:|
| PJM | 115,070 | +3.02% | −2.85% ile +7.67% | 88.58% |
| MISO | 93,166 | +2.01% | +1.23% ile +3.09% | 99.87% |
| CISO | 31,470 | −11.27% | −39.77% ile −0.11% | 99.60% |
| TVA | 22,862 | −0.46% | −1.55% ile +0.31% | 23.12% |
| SWPP | 43,347 | +0.06% | −0.01% ile +12.49% | 0.67% |
| ERCO | 69,184 | 0.00% | 0.00% ile +0.01% | 0.00% |

CISO, EIA-930'daki CAISO BA kodudur, ERCO ise ERCOT'un. PJM'in +3.02%'si ortalama talepte yaklaşık 3,475 MW, CISO'nun −11.27%'si yaklaşık −3,547 MW eder. Bu gürültü değildir, kalıcı bir sapmadır. Sebep doğrulanmadı. Sayaç arkası (behind-the-meter) ya da yalnız uzlaştırmada görünen (settlement-only) kaynaklar bir tahmindir. `(Adjusted)` kolonları sonucu pek değiştirmez: PJM 88.58%, MISO 100.00%. Imputed ve Adjusted algoritmalarını tanımlayan bir belge bulunamadı.

### 3. Veriyi çekmek ne kadar sürer

::: formul
$$R = N \times I \times G$$

$$C = \left\lceil \frac{R}{r} \right\rceil$$

$$t = \frac{C}{c}$$
:::

| Terim | Anlam | Birim | Kaynak |
|---|---|---|---|
| $N$ | Lokasyon sayısı. PJM Bus Model 14,099 satır, Eylül 2026 | Node | PJM Bus Model |
| $I$ | Günlük aralık sayısı: 5 dakikalıkta 288, saatlikte 24 | Aralık/gün | Çözünürlük |
| $G$ | Gün sayısı. PJM tarih aralığı 366 günden kısa olmalı | Gün | Data Miner 2 API Guide |
| $R$ | Toplam satır | Satır | Hesaplanır |
| $r$ | Çağrı başına satır sınırı | Satır/çağrı | Tablo aşağıda |
| $C$ | Gerekli çağrı sayısı, yukarı yuvarlanır | Çağrı | Hesaplanır |
| $c$ | Hız sınırı | Çağrı/dakika | Tablo aşağıda |
| $t$ | Toplam süre | Dakika | Hesaplanır |

PJM sınırı dakikada bağlantı olarak yazar. Hesap bir çağrıyı bir bağlantı sayar.

| Sistem | Hız | Satır veya ay kotası | Kaynak |
|---|---|---|---|
| PJM, üye | 600/dakika | 50,000/çağrı | Data Miner sayfası, API Guide |
| PJM, üye olmayan | 6/dakika | 50,000/çağrı | Aynı |
| ERCOT API | 30/dakika | 1,000 dosya/indirme | Known Limitations |
| MISO Data Exchange | 100/dakika, 24,000/gün | Belirtilmedi | KA-01489 |
| MISO açık JSON | Dakikada bir, rica | Yok | MISO bildirimi |
| EPA, data.gov varsayılan | 1,000/saat | Yok | api.data.gov. CAM'e özel sınır doğrulanmadı |
| Grid Status Free | Tier belirsiz | 250 istek ve 500,000 satır/ay | Fiyat bileşeni |

### 4. Üç kayıt aynı MWh mi

Aynı santralin enerjisi üç federal kaynakta üç tanımla görünür. Oran, farkın tanımdan mı yoksa hatadan mı geldiğini ayırır.

::: formul
$$E^{EQR} = E^{DA} + E^{RT}$$

$$\rho_{a/b} = \frac{E_a}{E_b}$$

$$F_{70} = F_{64} \times F_{65} + F_{69}$$
:::

| Terim | Anlam | Birim | Kaynak |
|---|---|---|---|
| $E^{DA}$ | EQR'da day-ahead `H` satırları, uzlaşan satış | MWh | Data Dictionary v3.5, Field 64 |
| $E^{RT}$ | EQR'da real-time `5` satırları. Net sapma olarak okumak bir çıkarımdır | MWh | Aynı |
| $E_a$, $E_b$ | Karşılaştırılan iki kaynağın dönem toplamı | MWh | EQR, EIA-923, CEMS |
| $\rho_{a/b}$ | Kaynaklar arası oran | Oran | Hesaplanır |
| $F_{64}$ | Transaction Quantity | MWh | Field 64 |
| $F_{65}$ | Price. Ortalaması alınamaz, toplulaştırılamaz | \$/MWh | Field 65 |
| $F_{69}$ | Total Transmission Charge | \$ | Field 69 |
| $F_{70}$ | Total Transaction Charge | \$ | Field 70 |

Son satır EQR'ın kendi kimliğidir ve satır kalitesini sınar. 2026q2 dosyasının ilk 2,000,000 satırında ENERGY ürününün yüzde 100.0'ı bu kimliği yüzde 1 artı \$0.02 içinde tutar. Bu dilim alfabetik olarak erken 180 satıcıdır, rastgele örnek değildir.

## Örnek

::: ornek
Bu örnekte yayım tarihleri kuraldan hesaplandı. Adım 2 ve adım 4'teki sayılar gerçektir, PUDL kopyasından alındı. Adım 3 gerçek sınırları kullanır, çekim yapılmadı.

**Adım 1. Bir gün seç, haritayı tarihe çevir.** Çalışma günü $d$ = 2026-07-15. $\mathrm{EOM}$ = 2026-07-31, $\mathrm{EOQ}$ = 2026-09-30. Soru şu: 2026-11-01'de bu gün hakkında kim konuştu?

| Katman | Kural | Tarih | $L$ (gün) | 2026-11-01'de çıktı mı |
|---|---|---|---:|---|
| EIA-930 günlük dosya | D+1, 07:00 EPT | 2026-07-16 | 1 | Evet |
| ERCOT toplulaştırılmış | D+2 | 2026-07-17 | 2 | Evet |
| ERCOT en yüksek teklif, adıyla | D+3 | 2026-07-18 | 3 | Evet |
| Bölge bazında uplift | EOM + 20 | 2026-08-20 | 36 | Evet |
| ERCOT adı açık | D+60 | 2026-09-13 | 60 | Evet |
| MISO, SPP maskeli teklif | D+90 | 2026-10-13 | 90 | Evet |
| NYISO teklif | Üç ay | 2026-10-15 | 92 | Evet |
| Kaynak bazında uplift | EOM + 90 | 2026-10-29 | 106 | Evet |
| EQR satıcı dosyası | EOQ + bir ay | 2026-10-31 | 108 | Son tarih geçti |
| ISO-NE maskeli teklif | Dördüncü ayın 1'i | 2026-11-01 | 109 | Evet |
| PJM maskeli teklif | Dört ay | 2026-11-15 | 123 | Hayır |
| EPA CEMS | EOQ + 2-3 ay | 2026-11-30 ile 2026-12-31 | 138-169 | Hayır |
| EQR, yeni pencere | EOQ + dört ay | 2027-01-31 | 200 | Yürürlükte değil |

NYISO kuralı teklifin girildiği günden sayar, tablo $d$'yi kullanır. EQR ve uplift tarihleri son tarihtir, gerçek yayım daha erken ya da daha geç olabilir. Bugünkü kurallarla bu tablodaki ilk dosya D+1'de gelir; EIA-930'un saatlik talebi ise saat içinde yayımlanır. Son kayıt EPA CEMS'tir: yaklaşık D+138 ile D+169 arası. CEMS'in 2-3 aylık gecikmesi ikincil kaynaktan gelir ve 2026 Q2 sürüm tarihiyle uyuşur. ERCOT satırları yalnız ERCOT içindir, ERCOT içi işlem EQR'da görünmez.

**Adım 2. Hızlı katmanı sına.** ERCO, 2026-07-15 21:00 UTC. Bu hour-ending değerdir, Central saatle 16:00 biter.

$NG$ = 65,771, $TI$ = 822, $D$ = 64,949.

$$\varepsilon = \frac{65{,}771 - 822 - 64{,}949}{64{,}949} = \frac{0}{64{,}949} = 0.00\%$$

Kaynak toplamı: gas 27,532 + solar 18,899 + coal 8,756 + wind 7,848 + nuclear 4,996 + other 52 + hydro 0 + battery −2,311 = 65,772. Bu, $NG$'den 1 MWh farklıdır, yuvarlamadır. Batarya negatiftir, o saatte şarj oluyordur.

Tahmin 71,385 idi:

$$e = \frac{71{,}385 - 64{,}949}{64{,}949} = \frac{6{,}436}{64{,}949} = +9.91\%$$

Tahmin gerçekleşenin 6,436 MWh üstünde kaldı. Bu hatanın fiyata etkisini burada göremezsin: EIA-930 fiyat taşımaz.

**Adım 3. Derin katmanın bedelini ölç.** PJM'de tüm node'lar, 5 dakikalık, bir gün.

$R$ = 14,099 × 288 × 1 = 4,060,512 satır.

$C$ = tavan(4,060,512 / 50,000) = 82 çağrı.

$t$ = 82 / 6 = 13.67 dakika, üye olmayan için. Üye için 82 / 600 dakika = 8.2 saniye. Yuvarlama yapılmazsa üye olmayan sonuç 13.54 dakikadır.

| Çekim | $R$ (satır) | $C$ | Üye olmayan | Üye |
|---|---:|---:|---:|---:|
| Tüm node, 5 dakika, 1 gün | 4,060,512 | 82 | 13.67 dakika | 8.2 saniye |
| Tüm node, 5 dakika, 365 gün | 1,482,086,880 | 29,642 | 82.3 saat | 49.4 dakika |
| 12 hub, 5 dakika, 365 gün | 1,261,440 | 26 | 4.3 dakika | 2.6 saniye |

Yıllık tüm node çekimi 3.43 gün sürer. 12 hub aynı işi 4.3 dakikada bitirir, çünkü node sayısının yüzde 0.085'idir. Soruyu hub'la çözebiliyorsan nodal çekme.

Barındırılan API'de kısıt zaman değil, aylık kotadır. Grid Status Free, 13,018 node ile hesaplanırsa: day-ahead 13,018 × 24 = 312,432 satır/gün, yani kota 1.6 gün yeter. 5 dakikalık 13,018 × 288 = 3,749,184 satır/gün, yani kota 3.2 saat yeter. Tek hub, 5 dakika, bir yıl 105,120 satırdır, kota 4.76 hub-yıl taşır.

**Adım 4. Yavaş katmanları uzlaştır.** PUDL'daki son EQR dosyası 2026q2'dir, 2026-07-15 henüz orada yoktur. Bu yüzden son tam ay kullanılır. Newark Energy Center, EIA plant 58079, New Jersey, PJM, Haziran 2026.

| Kaynak | Tanım | MWh |
|---|---|---:|
| EQR day-ahead `H` | Uzlaşan day-ahead satış, üç node | 189,502.0 |
| EQR real-time `5` | Net sapmalar | +3,258.3 |
| **EQR toplam** | **PJM Settlement'a uzlaşan enerji** | **192,760.3** |
| EIA-923 | CA 71,059 + CT 120,529, durum `incremental_ytd` | **191,588** |
| EPA CEMS | U001 95,099 + U002 103,499, gross | **198,598** |

$\rho_{EQR/923}$ = 192,760.3 / 191,588 = 1.0061.

$\rho_{923/CEMS}$ = 191,588 / 198,598 = 0.9647.

$\rho_{EQR/CEMS}$ = 192,760.3 / 198,598 = 0.9706.

EQR ile EIA-923 arasındaki fark 1,172.3 MWh, yani yüzde 1'in içindedir. CEMS ile EIA-923 arasındaki fark 7,010 MWh, CEMS'in yüzde 3.53'üdür. Haziran 2025 oranı 174,703 / 180,398 = 0.9684 idi. Oran kararlı olduğu için bu bir hata değil, gross ile net farkıdır. Enerji değeri \$10,144,215, ortalama fiyat 10,144,215 / 192,760.3 = \$52.63/MWh.

Bu tek santral ve tek aylık bir sınamadır. Oran santrale göre değişir: W. A. Parish için 2025'te 0.9300, Forney için 0.9728 çıkar. Genel bir çevirme katsayısı yoktur.
:::

## Veride nerede görürsün

::: veri
**EIA-930.** Altı aylık CSV: `www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_2026_Jul_Dec.csv`. Kolonlar: `Demand (MW)`, `Demand Forecast (MW)`, `Net Generation (MW)`, `Total Interchange (MW)`, `Sum(Valid DIBAs) (MW)` ve `(Imputed)`, `(Adjusted)` sürümleri. API route'ları: `electricity/rto/region-data`, `fuel-type-data`, `interchange-data`, `region-sub-ba-data`.

**EQR.** Alanlar: Field 53 Trade Date, 56 Time Zone, 57 PODBA, 58 PODSL, 64 Quantity, 65 Price, 69 Transmission Charge, 70 Total Charge. Hesapsız kopya: PUDL `core_ferceqr__transactions`. Satırlar node adını taşır, örneğin `NEWARKEC18 KV   CTG11`.

**EIA-923 ve CEMS.** PUDL `core_eia923__monthly_generation_fuel` ve `core_epacems__hourly_emissions`. CEMS'te gross load MWge cinsindendir.

**Maskeli teklifler.** PJM `energy_market_offers`. MISO `{tarih}_da_co.zip` ve `{tarih}_rt_co.zip`. ISO-NE `hbdayaheadenergyoffer` ve `hbdayaheaddemandbid`. SPP'de Data Guide v36 her rapor için Portal ve FTP yolu verir.

**ERCOT adı açık veri.** D+60 ailesi: NP3-965-ER, NP3-966-ER, NP3-991-EX. D+2 ailesi: NP3-906-EX, NP3-907-EX, NP3-908-ER, NP3-909-ER, NP3-910-ER, NP3-911-ER. Rapor eşleşmesi ada dayalıdır, rapor içi alanlar bu derste doğrulanmadı.

**Uplift.** ISO-NE `monthlyassetncpc`, MISO `{tarih}_Total_Uplift_by_Resource.xlsx`, PJM `gen_specific_uplift_credit`.

**Fiyat.** PJM `da_hrl_lmps` ve `rt_fivemin_hrl_lmps`. MISO `public-api.misoenergy.org/api/MarketPricing/GetRealTimeFiveMinExPost/Current`, başlıklar `INTERVAL, CPNODE, LMP, MLC, MCC`.
:::

::: dikkat
Erişmek, yeniden yayımlama hakkı vermez. PJM Terms §1: "non-members are specifically prohibited from republishing data". Aynı metin ticari kullanımdan söz ederken sayfa "internal use only" der, bu yüzden üyeliksiz dağıtım yapma. Üyelik yılda Associate \$2,500, Full \$5,000'dür (M33 rev. 21, 2026-04-22). SPP ticari kullanım için önceden yazılı izin ister. Grid Status §1.1.1 lisansı iç kullanım ve Licensee Materials ile sınırlar, §1.2 rakip ürünü yasaklar, §4.2 türev işin tersine mühendislikle çözülemeyecek kadar farklı olmasını ister. Açık `gridstatus` kodu BSD-3-Clause'dur, ama bu yalnız kodu kapsar, veri hakları operatörde kalır. CAISO ve NYISO veri koşulları bulunamadı. Bu paragraf mühendislik okumasıdır, hukuki görüş değildir.
:::

::: dikkat
HTTP 200 veri demek değildir. EIA'nın var olmayan 2026 dosyaları 200 döner, ama gövde 55,902 baytlık `text/html` sayfadır. `Content-Type` kontrol et. `Last-Modified` da yayım anı değildir: EIA-923 ZIP'leri sayfadaki tarihten bir ile üç gün önceki damgayı taşır. Damgayı yeni dosyayı bulmak için kullan, piyasanın veriyi gördüğü an diye kaydetme.
:::

::: dikkat
Saat damgasını kaynaktan kaynağa çevirmeden birleştirme. EIA-930 hour-ending'dir: 2017-03-01 01:00 EST biten saat `2017-03-01T06:00:00.000Z` olur. PUDL'daki CEMS damgası hour-beginning gibi davranır. Temmuz 2025 ERCOT kömürü sınamasında ham birleştirme korelasyonu 0.915 verir, bir saat kaydırınca 0.9857 çıkar, hata iki kattan fazla düşer. EQR'da saat dilimi her satırdadır: Haziran 2026'da EP + 4 saat = UTC hizası 0.9997 korelasyon verir, +3 saatte 0.617'ye düşer. Yerel kolonlar yaz saati geçişinde boşluk ve tekrar içerir, UTC kullan. 2026-11-01 geri alma günüdür, yani yerel gün 25 saattir.
:::

::: dikkat
$N$ sabit değildir. PJM'de node'lar emekli olur. `gridstatus` eskiden aktif node'larla inner-merge yapıyordu ve geçmiş bir saatte 11,681 node dönüyordu. Düzeltme sonrası aynı saat 13,018 node döndürür, aradaki 1,337 node yüzde 10.27 eder. Sessiz bir eleme, emekli node'un bütün geçmişini siler.
:::
