# ABD, EPTR'yi parçalara bölüp gecikmeyle açıyor

ABD'de EPTR'nin tek bir karşılığı yok. EPİAŞ'ın tek hesapla sunduğu veri ABD'de dört katmana dağılır: yedi ISO/RTO'nun kendi portalları fiyat ve operasyon verisini, EIA, FERC, EPA, CFTC ve NRC gecikmeli fiziksel kayıtları ve işlem dökümlerini, `gridstatus` ile PUDL bunları saran açık kodu, Yes Energy gibi satıcılar ise sensör, vintaj arşivi ve settlement yazılımını verir. eptr2'nin en yakın karşılığı tek ürün değil, Grid Status şirketinin ikilisidir: açık kaynak `gridstatus` 0.37.0, 13 sınıftaki 527 `get_*` metoduyla dokuz operatöre ve EIA'ya ulaşır; barındırılan API ile `gridstatusio` ise eptr2'nin `call(key, **params)` kalıbını `get_dataset(id, ...)` olarak verir. İkisinde de eptr2'nin maliyet hesaplayıcıları yok. Fiyatta ABD açık ara önde: saatlik day-ahead ve 5 dakikalık real-time fiyat nod bazında, energy, congestion ve loss bileşenleriyle yayımlanır. Planda Türkiye önde: KGÜP gibi teslimat öncesi ünite planı yayımlayan bir ABD piyasası bulunamadı, sürekli intraday piyasa yok, ayrı bir dengesizlik fiyatı yok. EAK'ın D-1 karşılığı da yok, ama isimli ve MW düzeyinde ünite durumu sonradan açılıyor: ERCOT'ta D+3, nükleerde EIA ile hafta içi aynı sabah. Tideseed için en sert sınır veri değil, erişim ve lisanstır: ERCOT ABD dışını kapatıyor, PJM üye olmayanın yeniden yayımlamasını yasaklıyor, Grid Status şartları rakip ürünü men ediyor. Canlı sonuçlar 2026-11-01'de Türkiye ağından, anahtarsız alındı. ABD içinden hiçbir test yapılmadı, bu yüzden ERCOT, CAISO, NYISO ve SPP'nin veri host'larından ve PJM API'sinden tek satır canlı veri okunmadı.

Durum tarihi 2026-11-01'dir. Etiketler: **[C]** araştırma ekibinin o gün yaptığı salt okunur canlı test, **[B]** okunan birincil kaynak (kanun, tarife, manuel, operatör dosyası), **[İ]** ikincil kaynak (bir operatör hakkında istemci kodu, satıcı metni, basın; istemcinin kendi davranışı için kodu birincil sayılır). Doğrulama notu yalnız [C] ve [B]'yi teyit sayar; yalnız [İ]'ye dayanan iddia, birincil metin okunana kadar kanıtlanmamış kabul edilmelidir. D teslimat günü, D-1 önceki gün, M+1 sonraki aydır (EPDK listelerindeki G ve A kodlarının karşılığı). Saatler aksi yazılmadıkça operatörün yerel saatidir.

## Tek hesabın yerinde dört katman var, çünkü ABD yasası özel yayıncılara yaslanıyor

Türkiye'de görev tek kurumda toplanır. [2026 tarihli yönetmeliğin](https://www.resmigazete.gov.tr/eskiler/2026/02/20260214-5.htm) 6(1) maddesi Şeffaflık Platformu'nu EPİAŞ'a verir, [Karar 14968](https://www.resmigazete.gov.tr/eskiler/2026/10/20261020-12.pdf) ise 2027-01-01'den itibaren 151 satırda her verinin kaynağını, çözünürlüğünü ve yayın zamanını yazar **[B]**. ABD yasası ters uçtan başlar. [FPA 220(a)(4)](https://www.law.cornell.edu/uscode/text/16/824t) FERC'e mevcut fiyat yayıncılarına "to the maximum extent possible" dayanmasını söyler ve federal elektronik sisteme ancak onlar yetersiz kalırsa izin verir; aynı maddenin (f) fıkrası ERCOT içindeki işlemleri kapsam dışı bırakır **[B]**. Sonuç olarak ortak liste, ortak login veya tek yayıncı yoktur: her form ve her tarife kendi verisini tanımlar.

Federal kurallar yine de birkaç taban koyar. [18 CFR 35.28](https://www.law.cornell.edu/cfr/text/18/35.28) ISO/RTO'lardan offer ve bid verisini üç ay içinde ve kimlikleri maskeli yayımlamasını, uplift'i zone, gün ve kategori bazında ay sonundan 20 gün içinde, kaynak bazlı aylık toplamı 90 gün içinde sitesine koymasını, operatörün başlattığı her commitment'ı 30 gün içinde açıklamasını ister **[B]**. [18 CFR 37.5](https://www.law.cornell.edu/cfr/text/18/37.5) OASIS'i iletim sağlayıcılarına, tek başına veya ortak işletilmek üzere yükler, bu yüzden tek bir OASIS adresi de yoktur **[B]**. Teksas kendi yolunu izler: [16 TAC §25.506](https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-506) tarih tarih yayın takvimi koyar ve Karar 14968'e en çok benzeyen ABD metnidir, ama çok daha kısadır **[B]**.

Coğrafya da parçalıdır. PJM, MISO, ERCOT, SPP, CAISO, NYISO ve ISO-NE organize piyasa işletir; Güneydoğu ile Batı'nın bir bölümünde merkezî takas yoktur. [EIA-930 referans tablosu](https://www.eia.gov/electricity/930-content/EIA930_Reference_Tables.xlsx) 81 kod listeler: 68'i aktif, 13'ü emekli; aktiflerin 60'ı ABD'de, 8'i komşu ülkelerde; 60 ABD kodunun 53'ü talep raporlar, 7'si yalnız üretim yapar **[B]**. Notlardaki 63 ve 64 sayıları eski görünüyor, kullanılacak sayı 60'tır. Alaska, Hawaii ve Porto Riko'da piyasa yoktur ve EIA-930 bölgelerinin dışındadır.

| Katman | Sistemler | Verdiği şey | Tipik gecikme |
|---|---|---|---|
| ISO/RTO portalları | Data Miner, Market Reports, EMIL, SPP Portal, OASIS, MIS, ISO Express | Nod fiyatı, yük, fuel mix, kısıt, maskeli offer, uplift | Dakikalar ile dört ay arası |
| Federal kaynaklar | EIA, FERC, EPA, CFTC, NRC, DOE | İsimli santral, fiyatlı işlem, trader sınıfı pozisyonu | Saatler ile bir çeyrek arası |
| Açık kod | `gridstatus`, PUDL, Open Grid Emissions | Ortak dil, sürümlü kopya | Kaynağın gecikmesi |
| Ticari satıcılar | Yes Energy, Hitachi, Wood Mackenzie, Argus, ICE, Modo, Tyba | Sensör, vintaj arşivi, tahmin, bid-to-bill yazılımı, referans fiyat | Satıcıya bağlı |

EPTR kullanan bir ekip için ABD terimlerinin en yakın Türk kavramları şöyledir. Eşleşmelerin çoğu rol benzerliğidir, aynı hesap anlamına gelmez.

| ABD terimi | Anlamı | En yakın Türk kavramı |
|---|---|---|
| Day-ahead (DA) market | Ertesi gün için tam şebeke modeliyle takas | GÖP, ama tek fiyat yerine nod fiyatı |
| Real-time (RT) market | 5 dakikalık dispatch ve fiyat | SMF ve DGP birlikte, ayrı dengesizlik fiyatı olmadan |
| LMP (NYISO'da LBMP) | Bir nodun $/MWh fiyatı | DA'da PTF, RT'de SMF, ama lokasyon bazında |
| Pnode, CPNode, Settlement Point, PTID | Fiyat lokasyonu kimliği | Gevşek olarak UEVÇB, ama lisanslı ünite değil şebeke noktası |
| Hub | Nod fiyatlarının sabit ağırlıklı ortalaması | Yok, Türkiye'de tek fiyat var |
| Virtual (INC, DEC, UTC) | RT'ye karşı hesaplaşan finansal DA pozisyonu | Yok |
| Uplift (Operating Reserve, RSG, BPCG, NCPC) | Operatörün devreye aldığı üniteye maliyet telafisi | Ruhen Fark Tutarı |
| FTR, ARR, TCC, CRR | İki nod arası DA congestion gelirine alınıp satılan hak | Yok |
| RPM, PRA, ICAP, FCM | Kapasite ihaleleri | Kapasite Mekanizması, ama ihaleyle temizlenir |
| Resettlement (S7, S55, S105 gibi) | Geçmiş günün takvimli yeniden hesabı | GDDK, ama gün bazında ve sabit takvimle |

## Yedi operatör aynı fiyatı yedi farklı arayüzle yayımlıyor

PJM tek bir REST API, MISO statik dosya ile JSON, ERCOT katalog ile API, SPP dosya ağacı, CAISO tek sorgu ucu, NYISO dosya yolu, ISO-NE ise CSV ile oturumlu API kullanır. Bir PJM istemcisi sayfalama, key ve arşiv kurallarıyla uğraşır; bir MISO istemcisi dosya adı, tarih anlamı ve `.xls` başlık satırlarıyla. eptr2'nin çağrı kalıbı PJM ve ERCOT'a oturur, MISO ve SPP'de ise önce bir dosya çözücü katman gerekir.

| Operatör | Ana kamu sistemleri | Ölçek | Erişim ve limit | Fiyat çözünürlüğü | Yayın gecikmesi |
|---|---|---|---|---|---|
| PJM | [Data Miner](https://www.pjm.com/markets-and-operations/etools/data-miner-2), Data Viewer, RPM ve FTR dosyaları | 112 feed, 14.099 bus satırı, 12 hub | Ücretsiz key ve PJM hesabı; üyeye 600, üye olmayana 6 bağlantı/dk; çağrı başına 50.000 satır | DA saatlik, RT 5 dk, pnode | DA 13:30 EPT D-1; unverified RT 5 dk |
| MISO | [Market Reports](https://www.misoenergy.org/markets-and-operations/real-time--market-data/market-reports/), [`public-api`](https://public-api.misoenergy.org/), [Data Exchange](https://help.misoenergy.org/knowledgebase/article/KA-01489/en-us) | 235 rapor adı, 2.628 CPNode | Dosya ve JSON açık; Data Exchange key ile 100 çağrı/dk, 24.000/gün, ABD dışı yalnız IP whitelist | DA saatlik, RT 5 dk | Ex-ante 13:30 EPT, ex-post 16:30'a kadar; RT prelim D+1, final yaklaşık D+4 |
| ERCOT | [EMIL](http://web.archive.org/web/20261022062255/https://www.ercot.com/mp/data-products/), [Public API](https://developer.ercot.com/applications/pubapi/user-guide/using-api/), 60-day disclosure | En az 208 ürün kimliği; 18.000+ bus, 1.000'den az settlement point | Ücretsiz key ve Bearer token; 30 istek/dk; indirmede 1.000 dosya; ABD dışı kısıtlı | DAM saatlik, SCED LMP yaklaşık 5 dk, settlement fiyatı 15 dk | Run başına; disclosure D+2, D+3, D+7, D+60; gecikme ölçülemedi |
| SPP | [Portal ve FTP](https://www.spp.org/Documents/28853/SPP%20Public%20Data%20Access%2020230707.pdf) | 63 rapor, 21 grafik; BAA `SPP` ve `SWPW` | Anonim web ve FTP; belgelenmiş REST yok; limit yazmıyor | DA saatlik, RTBM 5 dk | DA 13:00 CPT sonrası; RTBM interval bitiminden yaklaşık 5 dk önce |
| CAISO | OASIS, Today's Outlook, günlük raporlar **[İ]** | 3 trading hub, PNode, APNode, LAP; WEIM ve EDAM alanları | ZIP içinde CSV veya XML; key doğrulanmadı; 5 saniyede 1 istek yalnız kod yorumu | DA saatlik, FMM 15 dk, RTD 5 dk | DA hedefi 13:00 PT; RT ölçülmedi |
| NYISO | MIS arşivi, `oasis-postings` **[İ]** | 11 load zone, 4 dış zone, jeneratör bus'ları | Anonim dosya yolu; REST sözleşmesi yok; limit bulunamadı | DA saatlik, RT 5 dk | DA 11:00 D-1 (tarife); RT her RTD |
| ISO-NE | [ISO Express](https://www.iso-ne.com/isoexpress/), [Web Services](https://webservices.iso-ne.com/docs/v1.1/) | 1.207 lokasyon; yaklaşık 90 kaynak grubu, 490 yol | CSV açık, `/transform/csv/` için oturum cookie'si; API onaylı login | DA saatlik, RT 5 dk | DA yaklaşık 13:00; RT prelim yakın zamanlı; final çoğunlukla sonraki iş günü |

İkinci tablo iç işleyişi yan yana koyar. Run adları, fiyat statüleri ve revizyon yöntemleri operatörler arasında ortak değildir, bu yüzden saat başına tek değer saklayan EPTR tarzı bir boru hattı ABD'de tasarım gereği yanlış olur.

| Operatör | DA kapanış, sonuç | Run zinciri | Fiyat statüleri | Revizyon izi | Lokasyon kimliği | Settlement döngüsü |
|---|---|---|---|---|---|---|
| PJM | 11:00, 13:30 EPT | RSC, SPD, SFT; RT SCED, LPC, IT SCED | Unverified, verified, settlements verified | `version_nbr`, `row_is_current` | `pnode_id`, üç ayda bir model | Haftalık ve aylık fatura, düzeltme iki yıl |
| MISO | 10:30, 13:30 EPT | SCUC, SCED, SCED-Pricing; UDS, Ex-Post Calculator | Ex-ante, prelim ex-post, final ex-post | Ayrı dosyalar, prelim silinir, düzeltme paketleri | EPNode, CPNode | S7, S14, S55, S105 |
| ERCOT | Okunamadı (Protocols engelli) | DAM, RUC, SCED, RTD indicative | SCED LMP, 15 dk Settlement Point Price | NP4-196-M, NP4-197-M: orijinal ve düzeltilmiş | Settlement Point, Electrical Bus, Resource Name | Okunamadı |
| SPP | 09:30, 13:00 CPT | DA SCED, DA RUC, RTBM SCED; dispatch ve pricing çözümü ayrı | Tek yayım, tahmini veya düzeltilmiş işaretli | Dosya yeniden yayımı, versiyon alanı yok | PNode, Settlement Location, maskeli RCode | S7, S53, S120, `R<ddd>` 330 güne kadar |
| CAISO **[İ]** | Kapanış doğrulanmadı, 13:00 PT | IFM, RUC, HASP, FMM, RTD | Binding ve advisory aralıklar | `PRC_CORR_GRP` | Resource ID ve PNode ayrı | Kaynaklar çelişiyor (BPA 2018, 2022, 2025) |
| NYISO | 05:00, 11:00 | SCUC, RTC, RTD | Rezerve edilmedikçe doğru sayılan fiyat | Tarifede bildirim süreci | PTID | 5 ay açık, yaklaşık 120. günde düzeltilmiş fatura |
| ISO-NE | 10:30, 13:30 | Eşzamanlı DA optimizasyonu; RT 5 dk | Prelim, final | Ayrı dosyalar, farklı şema | Location ID | Meter düzeltme sınırı 101 gün |

### Kimlik ve zaman kuralları istemcinin asıl işi

Türkiye'de `uevcb_id` tek başına üniteyi gösterir. ABD'de ünite, fiyat noktası ve şirket ayrı kimliklerdir ve aralarındaki bağ çoğu zaman yayımlanmaz. PJM koordinatı CEII sayar, resource ile node eşlemesi CAISO'da ad benzerliğinden okunamaz. Zaman tabanı da operatöre göre değişir, bu yüzden her feed'in etiket kuralı ayrı doğrulanmalıdır.

| Operatör | Kimlik örneği | Değişim izi | Zaman tabanı | Yaz saati işareti |
|---|---|---|---|---|
| PJM | `pnode_id` tamsayı; tip ve alt tip alanları | Üç ayda bir model (2026: 11 Mart, 10 Haziran, 16 Eylül); `effective_date`, `termination_date` | `_ept` yerel, anahtar `datetime_beginning_utc` | UTC ile süzülmeli; Data Miner tekrar eden saati standart saat okur **[İ]** |
| MISO | EPNode `U WEC PORTWAS0 PWASH_PW1`, CPNode `AMIL.BWSS_SF` | Üç ayda bir, ayın 1'inde; `Dead_Node_Report` | Yıl boyu EST, aralık sonu etiketi | Yok; 2026-11-01 dosyası 24 saat taşır |
| ERCOT | `HB_`, `LZ_`, `DC_` önekleri; tür `RES`, `LZ`, `HUB` | NP4-160-SG eşleme listesi | Texas prevailing time, offset ile | `DSTFlag` yerine `RepeatedHourFlag`; `Hour Ending` içinde `*` |
| SPP | Settlement Location en çok 25 karakter; RCode `1_` offer, `0_` bid | Yeni hub 45 gün önceden; eşleme dosyası geçmiş tutmaz | GMT kolonu, `Interval` aralık sonu | Dosya adında `d` son eki |
| CAISO **[İ]** | `TH_SP15_GEN-APND`; `DLAP_` öneki, `-APND` soneki | `ATL_PNODE_MAP`, ağırlık okunamadı | Sorgu UTC, `-0000` son eki; `OPR_HR` saat sonu | İlkbaharda boş satır kalır |
| NYISO | PTID, örneğin `PJM_GEN_KEYSTONE` 24065 | Belge bulunamadı | `Time Zone` kolonu EDT veya EST | Tekrar eden saat lokasyon bazında çözülür **[İ]** |
| ISO-NE | `Location ID`: 4000 Hub, 4001 ile 4008 load zone | Bölge değişikliği FERC başvurusuyla | Yerel; rapor damgası EDT ve EST arasında değişir | `02X` saat etiketi |

Kaynaklar [API Guide](https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf), [BPM-010](https://cdn.misoenergy.org/BPM-010%20Network%20and%20Commerical%20Models49557.zip), [Data Guide v36](https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip), [MST](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) ve canlı [ISO-NE dosyasıdır](https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261101.csv) **[B, C]**. Bu kurallar üretimde kırılır. 25 saatlik günde 288 yerine 300 beş dakikalık aralık oluşur ve `gridstatus`'un 2026-11-01'deki son commit'i tam da ERCOT'un tekrar eden saat hatasıdır **[C]**. Aynı istemci, emekli nodları yanlış birleştirdiği için bir tarihsel saatte 13.018 yerine 11.681 nod döndürüyordu ([CHANGELOG](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md)) **[B]**.

### PJM: tek API, satır içi sürümler ve üye olmayana dar kapı

[Data Miner](https://www.pjm.com/markets-and-operations/etools/data-miner-2/data-availability) PJM'in kamu verisini topladığı depodur. API kökü `https://api.pjm.com/api/v1/`, kimlik başlığı `Ocp-Apim-Subscription-Key`, her feed için `/<feed>` ve `/<feed>/metadata` uçları vardır ([API Guide](https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf)) **[B]**. Key, EPİAŞ'taki TGT'nin işini görür. Üye olmayan kullanıcı ayrıca PJM'e e-postayla iç kullanım teyidi verir. Dakikada 6 bağlantı ve çağrı başına 50.000 satır, en çok 300.000 satır/dk eder; [Bus Model](https://www.pjm.com/-/media/DotCom/markets-ops/energy/lmp-model-info/lmp-bus-model-updates/lmp-bus-model.xlsx) ölçeğinde 14.099 × 288 = 4.060.512 satır olduğundan bir günlük 5 dakikalık nodal veri üye olmayana 13,5 dakika sürer. Hesap doğrulama notunda tekrarlandı, gerçek satır sayısı ölçülmedi.

Günlük döngü [M11 rev. 137](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf) ile sabittir **[B]**. D-1 11:00 EPT'de pencere kapanır; RSC 48 saatlik ufukta karma tamsayılı commitment yapar, SPD lineer programla dispatch ve LMP üretir, SFT AC contingency kontrolünden çıkan kısıtları SPD'ye geri besler, sonuç 13:30'dan önce `da_hrl_lmps` olarak çıkar. RT tarafında RT SCED her 5 dakikada dispatch eder, LPC aynı vakayı fast-start üniteler için integer relaxation ile yeniden fiyatlar, IT SCED iki saatlik ileri bakışla `five_min_itsced_lmps` üretir. EPTR'de bu ileri fiyatın karşılığı yoktur.

Aynı RT fiyatı üç durumdan geçer: `rt_unverified_fivemin_lmps`, doğrulanmış `rt_fivemin_hrl_lmps` ve `rt_hrl_lmps`, ay kapanışında `rt_fivemin_mnt_lmps` ile `rt_da_monthly_lmps`. Son adımın ayın dördüncü iş günü geldiği bilgisi en son 2018 tarihli [sürüm notunda](https://www.pjm.com/markets-and-operations/etools/data-miner-2/data-miner-2-release-notes.aspx) teyitlidir; 2025-11-19 sürümü bu alanı değiştirdi ve yeni metin okunamadı. Revizyon feed içindedir: `row_is_current` süzülmezse sorgu çift sayabilir. Saatlik LMP 731, 5 dakikalık LMP 186 gün sonra arşive geçer; arşiv sorgusu tek UTC takvim yılında kalır, sıralanamaz ve pnode ile süzülemez ([Historic Data Guide](https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-historic-data-guide.pdf)) **[B]**. `_ept` alanları yaz saatini izlediğinden zaman anahtarı `datetime_beginning_utc` olmalıdır. Data Miner daha önce hesapladığı sonuç kümesini yeniden verebilir; `gridstatus` bunun için sayfa başına `totalRows` kontrol eder ve `DataMinerSnapshotMismatch` atar ([CHANGELOG](https://github.com/gridstatus/gridstatus/blob/main/CHANGELOG.md)) **[İ]**.

PJM neyi kapattığını kendi sözleriyle yazar: tek generator çıktısı, nodal yük, RPM commitment'ları, ünite outage'ları, maskesiz offer, koordinatlar ve shape dosyaları ([Data Availability](https://www.pjm.com/markets-and-operations/etools/data-miner-2/data-availability)) **[B]**. Offer'lar dört ay sonra maskeli açılır. [M33 §6.1](https://www.pjm.com/-/media/DotCom/documents/manuals/m33.pdf) yayımlanan agregaların üçten fazla katılımcı ve en az transmission zone büyüklüğünde olmasını, fuel mix'in kategori başına en az üç kaynak içermesini ister. Buna karşılık iki isimli veri açıktır: `gen_specific_uplift_credit` feed'i `generator` alanı taşır, [FTR sonuçları](https://www.pjm.com/-/media/DotCom/markets-ops/ftr/annual-ftr-auction/2026-2027/2026-2027-annual-auction-round-1-results.xlsx) `Participant` kolonu taşır; 2026/27 yıllık round 1 dosyasında 117.990 satır ve 244 katılımcı vardır **[C]**.

### MISO: açık dosya ve JSON çalışıyor, anahtarlı kanal ABD dışına kapalı

MISO'nun üç kanalı vardır. `docs.misoenergy.org` üzerindeki statik dosyalar ile `public-api.misoenergy.org` üzerindeki JSON anahtarsızdır ve Türkiye'den çalışır **[C]**. Eski data broker bitti: [bildirim](https://www.misoenergy.org/markets-and-operations/rtdataapis/) "As of December 12, 2025, these data feeds are available in JSON format only" der, eski URL 200 ile `{"error": "no data", ...}` döndürür **[B, C]**. `public-api`, EPTR'nin anonim `dashboard/*` feed'lerine benzer: `FuelMix`, `RealTimeTotalLoad`, `GetRealTimeFiveMinExPost/{Current,Rolling}`, `BindingConstraints/RealTime`, `RealTimeRSGCommitments`, dakikada bir kibarlık limitiyle. Fiyat geçmişi en fazla dünü kapsar, `Rolling` öğleden sonra 25 MB olur **[C]**.

Dosya tarafında dizin listesi yoktur, ad inşa edilir. Günlük dosyalar 2023-01-01'de başlar, öncesi aylık ZIP'lerde 2005-04'e iner **[C]**. En sinsi tuzak ad tarihinin anlamıdır: `20261030_da_bc.xls` piyasa günü 10/31, `20261030_rt_pbc.csv` 10/29, `20261030_da_expost_lmp.csv` 10/30 demektir **[C]**. Saatler yıl boyu EST'dir, bu yüzden Mart ile Kasım arasında HE1 yerel saatte 01:00 ile 02:00'dır. `INTERVAL` etiketi aralık sonudur: 00:05 ile 01:00 etiketlerinin ortalaması prelim dosyadaki HE1'i 2.628 nodun hepsinde 0,005 içinde verdi, 00:00 ile 00:55 etiketleri ise $17,58'e kadar saptı **[C]**.

MISO iki DA fiyatı yayımlar. SCED ex-ante fiyatı üretir, SCED-Pricing ex-post fiyatı üretir ve settlement yalnız ex-post kullanır ([BPM-002 r26](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip)) **[B]**. Bu K.PTF ile PTF ilişkisi değildir: K.PTF aynı fiyatın erken koşusudur, ex-ante ve ex-post iki ayrı fiyatlama yöntemidir. 2026-11-01 DA'da 63.072 nod-saatin 39.963'ü en az yarım sent farklıydı, ortalama fark $0,071, en büyük fark $2,53 **[C]**. RT'de prelim D+1 öğlene kadar, final beşinci iş günü 17:00 EST'ye kadar çıkar; canlı örneklerde final D+4'te geldi. Final çıkınca prelim dosya silinir, yani revizyon ölçmek isteyen her gün kendisi kopyalamalıdır **[C]**. Sonradan düzeltmeler "July 15 2026 Pricing Correction" gibi adlı paketlerle gelir ([Market Reports](https://www.misoenergy.org/markets-and-operations/real-time--market-data/market-reports/)) **[B]**. Her gün S7, S14, S55 ve S105 ile yeniden hesaplanır; dispute için 120 gün, resettlement için bir yıl sınırı vardır ([BPM-005 r29](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip)) **[B]**. Bu GDDK'ya en yakın yapıdır, ama aylık değil günlük ve takvimlidir.

Data Exchange gerçek zamanlı değildir: veriler günde bir yenilenir, DA yaklaşık 18:45 GMT, RT yaklaşık 08:45 GMT. MISO "correct" değer olarak API'yi işaret eder, Market Reports dosyaları tek seferlik görüntüdür. Dış erişim için [SSS](https://help.misoenergy.org/knowledgebase/article/KA-01489/en-us) açıktır: IP'ler whitelist edilir, "We do not provide global access otherwise" **[B]**. Doğru CA deposuyla iki host da Azure Application Gateway'den 403 döndürdü **[C]**. Python'un varsayılan deposunda GlobalSign Root R46 olmadığından önce TLS hatası görülür, ağ araya girmesi yoktur **[C]**. MISO raporları siteden kaldırma planını [durdurdu](https://www.misoenergy.org/markets-and-operations/real-time--market-data/market-reports/), ama aynı SSS hâlâ "will eventually discontinue" diyor ve iki metin de tarihsiz **[B]**. Türkiye'den çalışan iki nodal fiyat kanalından biri bu plana bağlıdır, diğeri ISO-NE'dir.

Offer dosyaları tam 90. gün açılır: `20260803_da_co.zip` 2026-11-01 07:04:44 GMT damgasıyla 200, `20260804_da_co.zip` 404 döndürdü **[C]**. Birim kodları maskeli ama günler arasında tutarlıdır. FTR sonuçları isimlidir: Kasım 2026 MPMA dosyası 121.159 satır ve 147 katılımcı içerir **[C]**. Uplift de isimlidir: `_Total_Uplift_by_Resource.xlsx` CPNode adı verir **[C]**.

### ERCOT: arayüzü eptr2'ye en yakın sistem, ama Türkiye'ye kapalı

ERCOT yapı olarak EPTR'ye en çok benzeyen sistemdir. [EMIL](http://web.archive.org/web/20261022062255/https://www.ercot.com/mp/data-products/) kataloğu her ürüne sabit bir kimlik, frekans, kural ve saklama süresi yazar; [Public API](https://developer.ercot.com/applications/pubapi/user-guide/using-api/) aynı ürünleri `https://api.ercot.com/api/public-reports/{emilId}/{artifact}` altında sayfalı JSON verir **[B]**. Fark giriş kapısındadır: [Known Limitations](https://developer.ercot.com/applications/pubapi/known-limits/) "regions outside the United States of America are restricted" der ve testte ERCOT'un 19 host ve yolunun 19'u 403 döndürdü, yalnız `developer.ercot.com` açıktı **[B, C]**. Bu alt başlıktaki ERCOT bilgileri belge, açık spec ve istemci kodundan gelir, hiçbir veri satırı canlı okunmadı.

Kimlik iki parçalıdır: `Ocp-Apim-Subscription-Key` ve Azure B2C'den alınan `Authorization: Bearer` token. Token bir saat yaşar ve yenilenmez. EPİAŞ'ın 2 saatlik TGT'si ise tek başlıkla çalışır. EPTR'den farklı olarak limit yayımlanmıştır: dakikada 30 istek, üstünde 429, geçmiş indirmede 1.000 dosya. Saklama ürüne göre değişir: `np6-788-cd` 5 gün, `np6-905-cd` 7 gün, `np4-190-cd` 31 gün, 60 günlük disclosure 1.462 gün ([arşiv kopyası](http://web.archive.org/web/20261022044344/https://www.ercot.com/mp/data-products/data-product-details?id=NP6-788-CD)); API arşivi en az yedi yıl vaat eder ([sürüm notları](https://developer.ercot.com/applications/pubapi/relnotes/)) **[B]**. Gerçek katalog `GET /` yanıtıdır, çünkü açık [OpenAPI dosyası](https://github.com/ercot/api-specs/blob/main/pubapi/pubapi-apim-api.json) en son 2024-02-21'de işlendi ve RTC+B ürünlerini içermez. 200 yanıtı veri garantisi vermez: 2026-06 ile 2026-08 arasında NP6-331-CD, NP5-525-CD ve NP3-914-EX `totalRecords: 0` döndürürken MIS yayımlamayı sürdürdü ([issue 146](https://github.com/ercot/api-specs/issues/146)) **[B]**.

Fiyat zinciri iki adımlıdır. SCED normalde 5 dakikada bir LMP üretir (NP6-788-CD), settlement ise 15 dakikalık Settlement Point Price ile yapılır (NP6-905-CD). [Grid Status rehberi](https://docs.gridstatus.io/data-guides/lmp-dataset-overviews.md) ERCOT verisinde LMP bileşeni olmadığını ve "ERCOT ignores losses" diye yazar, congestion'ı hub farkıyla yaklaşık gösterir **[İ]**. Düzeltmeler üzerine yazılmaz, ayrı ürün olur: NP4-196-M ve NP4-197-M orijinal ve düzeltilmiş değeri yan yana taşır, EWS'te [`value1` orijinal, `value2` düzeltilmiş](https://developer.ercot.com/applications/ews/Market%20Information%20Messages/Market%20LMPs%2C%20SPPs%2C%20Price%20Corrected%20LMPs%20and%20Price%20Corrected%20SPPs/) fiyattır **[B]**. [RTC+B](https://developer.ercot.com/applications/pubapi/relnotes/) 2025-12-05'te canlıya geçti: SCED enerji ve yan hizmeti birlikte optimize eder, ORDC bitti, batarya tek ESR modeline taşındı ve şarj MW'ı talepten çıktı ([issue 121](https://github.com/ercot/api-specs/issues/121)) **[B]**. Bu tarih çok yıllı her ERCOT serisinde şema kırılmasıdır. DAM kapanış saati ve settlement döngüsü Nodal Protocols içinde, dosyalar engelli olduğundan okunamadı.

ABD'nin en derin isimli verisi burada, gecikmeyle açılır ve kuralı Texas hukukundadır, FERC tarifesinde değil:

| Zaman | Yayımlanan | Biçim | Rapor (ad eşlemesi) |
|---|---|---|---|
| D+2 | Enerji ve yan hizmet offer eğrileri, kaynak çıktısı, gerçekleşen yük, bid eğrileri | Agrega | NP3-907-EX, NP3-908-ER, NP3-909-ER, NP3-910-ER, NP3-911-ER |
| D+3 | Her aralıkta seçilen en yüksek fiyatlı offer, şirket adıyla | Şirket bazlı | NP3-914-EX, NP3-915-EX |
| Kesinti bitiminden en geç 3 iş günü sonra | Forced outage ve derate: ad, rating, kesintide kullanılabilir MW, başlangıç, bitiş, neden | Kaynak adıyla | NP1-346-ER; uygulamada D+3 **[İ]** |
| D+7 | Takas fiyatı 50 × gaz endeksini aşarsa o değerin üstündeki offer'lar | Şirket bazlı | NP3-987-EX |
| D+60 | Offer eğrileri, kaynak çıktısı, dinamik program, State Estimator akışları | Şirket ve kaynak adıyla | NP3-965-ER, NP3-966-ER, NP3-991-EX |

Tablonun kuralları [§25.506](https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-506) metnindendir; forced outage fıkrası 2025-05-28'de eklendi **[B]**. NP1-346-ER'nin her işletme gününden sonraki üçüncü günde çıktığı bilgisi [ERCOT bildirimi M-C012723-01](https://www.ercot.com/services/comm/mkt_notices/M-C012723-01) arama özetinden ve istemci kodundan gelir **[İ]**. NP3-965-ER içinde HSL, LSL, Base Point ve Telemetered Net Output vardır; Settlement Metered Net Energy 15 dakikalık ve kaynak bazlıdır (`/np3-965-er/60_sced_smne_gen_res`). Dosyanın kendisi okunmadı, birimi belirtilmemiştir **[B]**. COP dosyası `60_cop_all_updates` durum, HSL, LSL ve yan hizmet alanları taşır, MW programı alanı taşımaz; bu tespit RTC+B öncesi 2024 spec'ine dayanır **[B]**.

### SPP: REST yok, gerçek arayüz dosya ağacı

SPP'nin [Public Data Access](https://www.spp.org/Documents/28853/SPP%20Public%20Data%20Access%2020230707.pdf) belgesi açıktır: "Programmatic (API) access to public data is via FTP". [Data Guide v36](https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip) (2026-09-17) her rapor için Portal ve FTP yolu verir **[B]**. `gridstatus`'un kullandığı `file-browser-api` belgesizdir ve SPP resmî arayüz dışındaki erişimi "neither supported nor encouraged" diye niteler ([Interfaces guide](https://www.spp.org/media/2598/spp-system-interfaces-stakeholder-reference-guide.pdf)) **[B]**. Yani bir eptr2 benzeri SPP'de anahtar eşleme değil, katalog ve ayrıştırıcı katmanı olur. Veri host'ları Türkiye'den zaman aşımına düştü, neden bilinmiyor **[C]**.

Takvim [Protocols 119](https://www.spp.org/Documents/77252/Integrated%20Marketplace%20Protocols%20119%20-%20Active%20Version.zip) ile sabittir: DA 09:30 CPT'de kapanır, dispatch sonucu 13:00'e kadar, LMP ve MCP ondan sonra çıkar, DA RUC 13:45'e kadar başlar, RTBM 5 dakikada bir çalışır ve LMP interval bitiminden yaklaşık 5 dakika önce yayımlanır. SCED iki bağımsız çözüm üretir: settlement MW'ı dispatch çözümünden, fiyat ise pricing çözümünden gelir **[B]**. PTF tek takastan çıktığı için Türkiye'de bunun karşılığı yoktur. Geç fiyat düzeltmesinde eşik nettir: bildirim işletme gününden beş iş günü sonra 17:00'yi geçerse SPP FERC onayı ister. Statement'lar S7, S53 ve S120'de gelir, resettlement 330 güne kadar uzanır, fatura haftalıktır.

Dosya tuzakları SPP'nin kendi örneklerinde görülür **[B, C]**. Bazı başlıklarda baştaki boşluk vardır (` NSI`), tarih biçimi dosyaya göre değişir, `TCR_REF_PRICES_*` boru ayraçlıdır ve başlık satırı taşımaz, `Interval` aralık sonudur. Tek gün `RTBM-LMP-DAILY-BUS` 248,7 MB ve 2,59 milyon satırdır. `RAMP_SHARING.csv` gibi dosyalar üzerine yazılır, günlük yük dosyaları yıllık özetten sonra silinir. `SL_to_Pnode_to_Zone_with_Area.csv` tarih kolonu taşısa da tarih tutmaz: 296.791 satırın hepsi 12/31/2999'da biter, eski eşlemeyi kullanıcı saklamalıdır. 2026-04-01'den beri `SPP` tek alan değildir: RTO West ile [`SWPW`](https://www.spp.org/western-services/rto-expansion/) geldi, MEC alana göre değişir ve `BAA` her anahtarın parçası olmalıdır. [WEIS](https://www.spp.org/western-services/weis/) aynı gün bitti.

### CAISO: tek sorgu ucu, tüm uç nokta bilgisi ikincil

`caiso.com` Türkiye ağından DNS'te düştü: altı yetkili isim sunucusunun hiçbiri yanıt vermedi **[C]**. Bu alt başlıktaki her uç nokta bilgisi bu yüzden [`gridstatus` kodu](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso.py), BPA belgeleri veya basından gelir ve doğrulanmış sayılmamalıdır **[İ]**. OASIS'in anahtarsız çalıştığı iddiası ile bid verisinin 90 gün sonra açıldığı iddiası doğrulama notunda açık kaldı.

OASIS, EPTR'den farklı olarak tek uçtur: `https://oasis.caiso.com/oasisapi/SingleZip` bir `queryname`, sabit bir `version` ve `market_run_id` alır, ZIP içinde CSV veya XML döndürür. `gridstatus` 37 veri seti tanımlar; OASIS'in kendi kataloğu okunamadı. Sürüm numarası rapora göre değişir (`PRC_LMP` 12, `PRC_INTVL_LMP` 3, `ENE_EIM_TRANSFER_TIE` 4) ve aynı run farklı raporlarda farklı adla geçer: 5 dakikalık RTD, `PRC_INTVL_LMP` içinde `RTM`, `PRC_SPTIE_LMP` içinde `RTD` olur. Fiyat kolonu da değişir: `PRC_LMP` içinde `MW`, `PRC_RTPD_LMP` içinde `PRC`, `PRC_INTVL_LMP` içinde `VALUE`. Pencereler dardır: tek nod 31 gün, tüm nodlar DA 1 gün, RT 1 saat. Bir kod yorumu limiti 5 saniyede 1 istek olarak verir, bu da tüm nod RT yılını rapor başına yaklaşık 12 saate çıkarır (8.760 × 5 sn).

En kötü hata sessizdir. "Veri yok" yanıtı HTTP 200 ile ZIP içinde XML olarak gelir ve `gridstatus`'ta tekrar sonrası kalan 429 boş DataFrame'e döner, yani rate limit ile henüz üretilmemiş rapor aynı görünür. Boş OASIS yanıtı hata sayılmalıdır. Düzeltmeler `PRC_CORR_GRP` raporuyla izlenir, normal pencere DAM için 3, RTM için 5 iş günüdür; EDAM başlangıcında 180 gün boyunca 10 iş gününe çıkarıldı ([REglobal](https://reglobal.org/new-us-western-grid-edam-markets-redefining-wholesale-power-across-the-west/)). Düzeltilmiş fiyatın eski değerin üzerine yazıp yazmadığı bilinmiyor. Resource ID ile PNode ayrı kimliklerdir: [BPA dosyasında](https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/BPA-EIM-Pricing-Nodes.zip) `ARW_2_RTLSNKRD_Z1` kaynağının PNode'u `RTLSNKRD_2_Z1GNODE`'dur **[B]**. WEIM ve EDAM verisi ayrı siteye değil OASIS'e gelir; EDAM'ın 2026-05-01'de PacifiCorp ile, PGE'nin 2026-10-01'de başladığı bilgisi birincil metinden okunamadı **[İ]**.

### NYISO: iki host arasında geçiş, hiçbir veri dosyası okunamadı

NYISO'dan canlı veri dosyası okunmadı. `*.nyiso.com` DNS'te düştü, `oasis-postings.prod.nysdi.com` CloudFront'un `IST50-P1` kenarından 403 döndürdü **[C]**. Bilinenler [MST tarifesi](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) **[B]** ve [`gridstatus` kodundan](https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/nyiso.py) **[İ]** gelir. Eski arşiv REST değil, ad kuralıdır: `csv/{dataset}/{YYYYMMDD}{dataset}{_zone or _gen}.csv`, son 7 gün düz CSV, daha eskisi aylık ZIP. `gridstatus` çoğu seriyi artık `{FOLDER}/CSV/{YYYY/MM/DD}/{filename}-{YYYYMMDD}.csv` kalıbıyla yeni host'tan okur. [PR #960](https://github.com/gridstatus/gridstatus/pull/960) ve [#961](https://github.com/gridstatus/gridstatus/pull/961), MIS'in `isolf` ve iki BTM dosyasını Ekim 2026'da güncellemeyi bıraktığını söyler; fuel mix MIS'te kalır. NYISO'dan resmî geçiş bildirimi bulunamadı, bu yüzden tam taşınma iddiası doğrulanmadı.

Tarife tarafı nettir **[B]**. Bid'ler 05:00'te kapanır, SCUC DA LBMP'yi belirler, sonuç 11:00'e kadar çıkar ve "All schedules shall be considered proprietary" hükmü KGÜP'ün tam tersidir. MST 4.2.5 yine de eyalet geneli DA enerji programı ile toplam işletme kapasitesi tahminini OASIS'e koydurur; yani KGÜP ve EAK'ın eyalet toplamı D-1 vardır, dosya adı bilinmiyor. RTD 5 dakikada bir beş zaman noktası üzerinde çalışır, yalnız ilki bağlayıcıdır. RTC 15 dakikada bir 2,5 saatlik ufukla quick-start üniteleri devreye alır ve dış işlemleri programlar **[İ]**. Fiyat düzeltmesi rezervasyonla işler: RT için ertesi gün 17:00'ye, DA için işletme günü başlamadan önce bildirim gerekir, ardından DA 2, RT 4 iş günü içinde düzeltilir, sonrası yalnız FERC veya mahkeme kararıyla değişir. Bid'ler üç ay sonra isimsiz açılır (MST 6.3); dosyalar görülmedi. Resource-Specific Uplift Report her generator'ın aylık toplamını 90 gün içinde vermek zorundadır. Bir tuzak: `gridstatus`'a göre ham dosyada negatif congestion yüksek LMP demektir, istemci işareti çevirir **[İ]**.

### ISO-NE: Türkiye'den en açık sistem, tek bir cookie ile

Tüm CSV kataloğu Türkiye'den çalışır, ama soğuk istek 403 alır. Herhangi bir kamu sayfası, örneğin [`/isoexpress/web/reports/pricing`](https://www.iso-ne.com/isoexpress/web/reports/pricing), `dtCookie`, `AWSALB`, `AWSALBCORS` ve `isox_token` çerezlerini kurar; aynı oturumda yedi `/transform/csv/` raporunun yedisi 200 `text/csv` döndürdü, login gerekmedi **[C]**. `/static-transform/csv/histRpts/...` çerez istemez. Hangi çerezin izni taşıdığı test edilmedi. [Web Services v1.1](https://webservices.iso-ne.com/docs/v1.1/) HTTP Basic kullanır, hesap [başvuruyla](https://www.iso-ne.com/participate/support/web-services-data) açılır ve belgede limit yazmaz **[C, B]**.

DA teklifleri 10:30'da kapanır, sonuç en geç 13:30'da çıkar, örneklenen dosya damgaları 12:42 ile 13:24 arasındadır, tek aykırı örnek 14:42'dir ([Market Rule 1](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf)) **[B, C]**. Her satır LMP, energy, congestion ve loss taşır; 2026-10-01'de 1.207 lokasyon, 28.968 DA ve 28.968 RT satırında LMP = energy + congestion + loss eşitliği sıfır hatayla tuttu **[C]**. Dosya biçimi satır etiketlidir: `C` yorum, `H` başlık, `D` veri, `T` kapanış. Prelim ve final şemaları farklıdır. Gelecek tarihli offer dosyası 200 ile "No data exists for this period." döndürür, henüz final olmayan RT dosyası 404 verir. Yaz saati dönüş gününde saat etiketi `02X` olur.

Prelim ile final arasındaki fark ölçülebildi. Ekim 2026'dan 10 günde birleştirilen 286.059 lokasyon-saatin yalnız 2'si değişti, en büyük fark $0,11, Hub hiç değişmedi; final 10 günün 9'unda sonraki iş günü geldi **[C]**. Bu sakin günler için rahatlatıcıdır, stresli günleri kanıtlamaz. Kural üst sınırı beş iş günüdür, sonrası acil FERC başvurusu ister **[B]**. Disclosure takvimi [Attachment D](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/attach_d/attachment_d.pdf) ile dördüncü takvim ayının ilk günüdür, bu yüzden gecikme 90 ile 123 gün arasında değişir; sabit gün sayısı değil ayın 1'i planlanmalıdır **[B]**. Maskeli kimlikler dayanıklıdır: 2026-07-31 ile 2025-07-01 arasında 369 varlığın 355'i, 110 katılımcının 100'ü aynı kaldı **[C]**. Maskenin dışında kalan veri de var: [`monthlyassetncpc`](https://www.iso-ne.com/transform/csv/monthlyassetncpc?month=202606) varlığı adıyla verir, örneğin `MANCHESTER 10/10A CC` için 2026-06-01'de $5.579,39 RT kredisi **[C]**.

### Güneydoğu ve piyasa dışı Batı'da takas fiyatı yok

Güneydoğu'da fiyat dört ince katmanda görülür **[B]**. [SEEM](https://southeastenergymarket.com/faq/) 15 dakikalık non-firm enerji platformudur, 4 MW minimumla çalışır, 2025'te 1.303.000 MWh işlemiştir ([2025 denetim raporu](https://southeastenergymarket.com/wp-content/uploads/2025-Annual-Report.pdf)). Bir emir defteri değildir, Türkiye'deki GİP'e rol olarak benzer. [Market Rules](https://southeastenergymarket.com/wp-content/uploads/SEEM-Market-Rules-1.pdf) saatlik raporda 15 dakika sonra hacim, günlük raporda D+1 06:00 CT'de saatlik ağırlıklı ortalama fiyat, aylık raporda aralık ve dört ay gecikmeli maskeli emirler ister. "Public Data" ücretsiz [hesap](https://southeastenergymarket.com/my-account/) arkasındadır **[C]**. FERC'in 2026-01-05'te kabul ettiği [uzlaşma](https://southeastenergymarket.com/wp-content/uploads/FERC-Accepts-Southeast-Energy-Exchange-Market-Settlement.pdf) önceki saatin ortalama fiyatını kamuya açar; [WRI](https://www.wri.org/technical-perspectives/southeast-energy-market-missed-cost-savings) yayının başladığını söyler, biz görmedik **[İ]**. Geri kalanı EIA-930 işletme verisi, FERC EQR işlem kayıtları ve OATI üzerindeki OASIS siteleridir; OASIS siteleri Türkiye'den zaman aşımına düştü **[C]**. EIA'nın hub dosyasında Güneydoğu yoktur.

Batı'da organize piyasa dışı fiziksel veri iyidir, fiyat zayıftır. [BPA](https://transmission.bpa.gov/Business/Operations/) anahtarsız, düz dosyalarla yük ve üretim verir: [`baltwg.txt`](https://transmission.bpa.gov/Business/Operations/Wind/baltwg.txt) 5 dakikalık, yedi günlük kayan dosyadır ve test anında yaklaşık 9 dakika gerideydi, yıllık dosyalar [2007'ye iner](https://transmission.bpa.gov/Business/Operations/Wind/default.aspx) **[C, B]**. Mid-C ve Palo Verde için kamuya açık saatlik fiyat bulunamadı; açık kayıt, EIA'nın iki haftada bir yayımladığı günlük peak blok ile EQR'dır **[C]**. Markets+ henüz canlı değildir: [SPP](https://www.spp.org/western-services/marketsplus/) hedefi Ekim 2027'dir ve yayımlanmış piyasa verisi yoktur **[B]**.

## Federal katman yavaş ama isimli: plan yok, kimin ne sattığı var

Federal veri tek platform değildir, her koleksiyon kendi yasal amacı için kurulmuştur: EIA istatistik, FERC tarife dosyalaması, EPA emisyon uyumu, DOE acil durum, NERC güvenilirlik içindir. Hızlı satırlar EIA-930 ve haftalık gaz verisidir, ünite detayı veya fiyat taşıyan her şey bir aydan bir yıla kadar geç gelir.

| Kaynak | EPTR karşılığı | Kapsam ve çözünürlük | Gecikme | Erişim, test |
|---|---|---|---|---|
| [EIA-930](https://www.eia.gov/electricity/gridmonitor/) | `rt-gen`, `rt-cons`, `load-plan` | 60 ABD BA'sı; saatlik talep, DA tahmin, net üretim, kaynak bazlı üretim, interchange; fiyat yok | Talep H+1 içinde dosyalanır, günlük dosya 07:00 ET, komşu akışı iki gün geriden | CSV anahtarsız, API ücretsiz key **[C]** |
| [EIA-860](https://www.eia.gov/electricity/data/eia860/), [860M](https://www.eia.gov/electricity/data/eia860m/) | `pp-list`, `lic-pp-list` | 1 MW ve üstü jeneratör; anahtar plant code ve generator ID | Yıllık final 2025 verisi 2026-09-10; 860M aylık | ZIP anahtarsız **[C]** |
| [EIA-923](https://www.eia.gov/electricity/data/eia923/) | `uevm`, yakıt tüketimi | Santral ve prime mover, aylık | Yaklaşık M+2; Ağustos 2026 verisi 2026-10-23 | ZIP anahtarsız **[C]** |
| [`NUC_STATUS`](https://www.eia.gov/opendata/bulk/NUC_STATUS.zip) | Nükleerde `eak`, `mms` | Her reaktör; günlük kapasite, outage MW, yüzde; 2007'den | Hafta içi aynı sabah | ZIP anahtarsız **[C]** |
| [EIA ICE dosyası](https://www.eia.gov/electricity/wholesale/xls/ice_electric-2026.xlsx) | Hub fiyatı, rol olarak AOF | Yedi ürün, günlük peak blok; Texas yok | İki haftada bir | Excel anahtarsız, lisansa dikkat **[C]** |
| [FERC EQR](https://www.law.cornell.edu/cfr/text/18/35.10b) | `bi-long`, `bi-short`, kısmen `uevm` | Satıcı, müşteri, nod, miktar, fiyat; ERCOT hariç | Çeyrek sonu artı yaklaşık 1 ay, PUDL kopyası yaklaşık 2 ay | FERC host'ları 403 veya zaman aşımı, PUDL açık **[C]** |
| [FERC Form 714](https://www.law.cornell.edu/cfr/text/18/141.51) | `uecm`, uzun dönem talep | BA ve planlama alanı, saatlik, yıllık dosya | Her yıl 1 Haziran | PUDL üzerinden **[C]** |
| [OASIS](https://www.law.cornell.edu/cfr/text/18/37.6) | `line-capacities`, `capacity-demand` | Her iletim sağlayıcısı ayrı; ATC, TTC, rezervasyon | Güncel; ATC ve TTC yalnız 20 gün çevrimiçi | Denenen host'lar zaman aşımı **[C]** |
| [EPA CAMPD](https://campd.epa.gov/) | Santral `rt-gen`, şekil olarak `uevm` | Yakıt yakan ünite, saatlik gross load, emisyon | Çeyrek sonu artı 30 gün dosyalama | Web açık, API ücretsiz key **[C]** |
| [NRC raporu](https://www.nrc.gov/documents-reports/document-collections/events-reports-associated-with/power-reactor-status-reports/PowerReactorStatusForLast365Days.txt) | Nükleerde `rt-gen`, `eak` | Reaktör, yüzde güç, son 365 gün | Hafta içi aynı sabah | 200, sonra 403; yedeksiz planlanmamalı **[C]** |
| [CFTC COT](https://www.cftc.gov/MarketReports/CommitmentsofTraders/index.htm) | `vep-open-positions`, `ng-vgp-open-positions` | Güç ve gaz vadeli, trader sınıfı | Salı pozisyonu, Cuma 15:30 ET | Token gerekmedi **[C]** |
| [WNGSR](https://ir.eia.gov/ngs/ngs.html) | Yakın olarak `ng-tr-stock-amount` | Yeraltı depolama, bölge, haftalık | Cuma görüntüsü, Perşembe 10:30 ET | Açık **[C]** |
| [Boru hattı EBB](https://www.law.cornell.edu/cfr/text/18/284.13) | `ng-tr-actual-*` | Her interstate hat ayrı, nokta bazlı | Programlanan miktar anlık, no-notice üç gün | Hatta göre değişir **[C]** |
| [NERC GADS](https://www.nerc.com/programs/reliability-assessment--performance-analysis/generating-availability-data-system) | Ünite bazlı EAK | Ünite performansı | Yayımlanmaz | Gizli **[B]** |

**EIA-930** bir ankettir, piyasa feed'i değildir. [Form talimatına](https://www.eia.gov/survey/form/eia_930/instructions.pdf) göre BA talebi saat bitiminden 60 dakika içinde, önceki günün üretim ve tahminini 07:00 ET'ye kadar, komşu interchange'ini iki gün geriden dosyalar; beklenmeyen hata 10 MWh'i aşarsa 30 gün içinde düzeltir **[B]**. Etiketli bir final durumu yoktur. Talep, net üretim eksi interchange demektir, ama bu denge her yerde tutmaz: Temmuz 2026'da saatlerin %88,58'inde PJM, %99,87'sinde MISO, %99,60'ında CISO %1 sapma sınırını aştı, ERCO'da oran %0,00 kaldı ([PUDL kopyasından hesap](https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/stable/core_eia930__hourly_operations.parquet)) **[C]**. CISO'da `Battery Storage` boştur, `Other` −7.795 ile +7.566 MW arasında salınır ve talep şarjı içeriyor görünür; bu yorum bizim çıkarımımızdır, EIA'nın açıklaması okunamadı. Bu yüzden CISO talebiyle eğitilen bir tahmin modeli öğlen yaklaşık 7.500 MW'lık sahte hata öğrenir. Toplu dosya tuzakları da vardır: `EBA` bulk paketi ["Older Than 7 Days"](https://www.eia.gov/opendata/bulk/manifest.txt) başlığını taşır, altı aylık CSV ise saatlik değil tamamlanmış yerel günlerle ilerler **[C]**. API satır sınırı JSON'da 5.000, resmî rehber saatte 9.000 ve saniyede 5 isteğin altında kalmayı söyler ([SSS](https://www.eia.gov/opendata/faqs.php)) **[B]**.

**EIA-923** UEVM'nin ABD geneli en yakın kamu karşılığıdır, ama aylık ve geç gelir. Aylık anket yaklaşık 3.034 santrali kapsar, kalan santraller yıllık finalde girer ve EIA bunları tahmin eder ([teknik notlar](https://www.eia.gov/electricity/monthly/pdf/technotes.pdf)) **[B]**. Mart 2025'te aylık kopya final toplamın %84,15'iydi, oysa her iki kopyada bulunan 3.151 santralin toplamı 227.329.902 MWh'ten 227.324.438 MWh'e neredeyse hiç oynamadı **[C]**. Yani fark revizyon değil kapsamdır. PUDL tablosunda Plant 3 (Barry) için Haziran 2025 satırı yoktur ve boşluğun EIA'dan mı PUDL'dan mı geldiği belirlenemedi; yıl toplamadan önce eksik santral-ay aranmalıdır **[C]**.

**FERC EQR** Türkiye'nin yayımlamadığı şeyi yayımlar: ikili işlemin fiyatını. Public utility'ler ile yıllık 4.000.000 MWh üstündeki non-public satıcılar sözleşme ve işlem satırı dosyalar; ISO satışlarında satırlar settlement artışını izler, 5 dakikalık satırlar dahil ([Order 917](https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm)) **[B]**. [2026q2 dosyası](https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/ferceqr/core_ferceqr__transactions/2026q2.parquet) 151.747.687 satırdır, 2013q3'te bu sayı 17.295.315'ti **[C]**. Satır satıcıyı, müşteriyi, çoğu zaman nodu, miktarı ve fiyatı verir; İlk 2 milyon satırın ENERGY kısmında miktar × fiyat + iletim = toplam tutar eşitliği, %1 artı $0,02 toleransla satırların %100,0'ında tuttu **[C]**. PUDL kopyaları üzerinden yapılan Newark Energy Center Haziran 2026 mutabakatı kaynağın gücünü gösterir: EQR 192.760,3 MWh, EIA-923 191.588 MWh, CEMS gross 198.598 MWh; EQR/EIA-923 oranı 1,0061, EQR ile CEMS'in saatlik korelasyonu 0,9997 **[C]**. Bu tek santraldir, nod bazlı raporlamanın ne kadar yaygın olduğu ölçülmedi. Takvimde tuzak var: [güncel CFR](https://www.law.cornell.edu/cfr/text/18/35.10b) yeni tarihleri gösterir, ama FERC değişikliği yeni XBRL-CSV sistemi çalışana kadar uygulamaz. Bugünkü son tarih çeyrek sonundan 30 ile 31 gün sonradır, sistem canlıya geçince 120 ile 123 güne çıkar **[B]**. PUDL'ın 2026q2 kopyası çeyrek sonundan 64 gün sonra güncellendi **[C]**. EQR ERCOT'u yasa gereği dışarıda bırakır, ERCOT'un SMNE dosyası ise yalnız ERCOT'u kapsar, yani ikisi birbirinin yerine geçmez. PUDL'ın `core_ferceqr__quarterly_identity` tablosunda kişi adı, telefon ve e-posta vardır, ürüne alınmamalıdır **[C]**.

**EPA CAMPD** saatlik, ünite bazlı ve isimlidir, ama gross ölçer ve yalnız yakıt yakan üniteleri kapsar. Kural çeyrek sonundan 30 gün içinde dosyalamadır ([40 CFR 75.64](https://www.law.cornell.edu/cfr/text/40/75.64)) **[B]**. Test edilen santrallerde net/gross oranı 0,93 ile 0,974 arasındaydı. PUDL kopyasının damgası saat başlangıcı gibi davranır, EIA-930 ise saat sonudur: bir saat kaydırmak ERCOT kömür karşılaştırmasında korelasyonu 0,915'ten 0,986'ya çıkardı **[C]**. EPA ve EIA santral kodları her zaman aynı değildir. Yani saatlik şekli CEMS'ten, seviyeyi EIA-923'ten almak mantıklıdır, ama bu UEVM değil, geç gelen bir yaklaşıktır.

**Nükleer** en temiz istisnadır. `NUC_STATUS` 107 jeneratör serisi taşır ve anahtar istemez. 2026-10-30 için ABD toplamı 100.056,7 − 17.542,627 = 82.514,073 MW kullanılabilir kapasite, %17,53 kesintidir; Oconee 1 için 890,0 − 115,7 = 774,3 MW **[C]**. 2026-10-30 08:06 EDT damgalı dosya aynı günü içeriyordu. Fiyat tarafında federal kaynak şaşırtıcı derecede incedir. [Wholesale Portal](https://www.eia.gov/electricity/wholesalemarkets/) hâlâ açılır, ama dosyaları 2025-06-24'te donmuştur ve 2026 adı 200 ile HTML döndürür, yani durum kodu değil içerik türü kontrol edilmelidir **[C]**. ICE dosyasında sayfanın yazdığı ERCOT North hiç yoktur, 2026 satır sayıları PJM West 192, Mid-C 189, Palo Verde 189, SP15 187, Nepool 172, NP15 90, Indiana 41'dir **[C]**. Sayfa ICE verisini "with permission" yayımladığı için kamu malı varsayılmamalıdır.

**Gaz** tarafında şeffaflığın çekirdeği ücretsizdir, fiyat katmanı değildir. [WNGSR](https://ir.eia.gov/ngs/methodology.html) istatistiksel bir tahmindir: 2026-10-29 raporunda Lower 48 stoğu 3.724 Bcf, haftalık değişim +80 Bcf **[C]**. Sabit `/ngs/` adresi her istekte imzalı bir adrese yönlenir ve imzanın penceresi yayın anında, 10:30 ET'de başlar; imzalı adres saklanmamalıdır **[C]**. Pipeline EBB'leri kural gereği nokta bazlı veri yayımlar, ama [18 CFR 284.13](https://www.law.cornell.edu/cfr/text/18/284.13) her hattı ayrı bıraktığı için BOTAŞ'ın tek sisteminin yerine onlarca kazıyıcı gerekir **[B]**. Henry Hub spot EIA'da haftalık görünür ve kaynağı LSEG'dir, NYMEX vadelileri EIA'da 2024-04-05'te durdu **[B, C]**. `ng-drp` gibi piyasa işletmecisinin yayımladığı bir referans fiyat bulunamadı. CFTC COT güç sözleşmelerini de içerir: 2026-10-27'de PJM Western Hub RT Peak Mini açık pozisyonu 402.808 sözleşmedir **[C]**.

Notlarda eksik kalan analist ihtiyaçları da doğrulama sırasında bulundu ve anahtarsız yanıt verdi **[C]**: su verisi için [USACE CWMS](https://cwms-data.usace.army.mil/cwms-data/offices?format=json), [Reclamation RISE](https://data.usbr.gov/rise/api/) ve [USGS](https://waterservices.usgs.gov/nwis/iv/?format=json&sites=14105700&parameterCd=00060&period=PT2H), hava için [NWS](https://api.weather.gov/) ve [HRRR](https://noaa-hrrr-bdp-pds.s3.amazonaws.com/index.html), dağıtım kesintisi için [EAGLE-I](https://eagle-i.doe.gov/) ve [ODIN](https://odin.ornl.gov/), rüzgâr filosu için [USWTDB](https://energy.usgs.gov/api/uswtdb/v1/turbines?limit=1), perakende tarife için [OpenEI USURDB](https://apps.openei.org/USURDB/). Bu kaynakların erişimi test edildi, içeriği ayrıntılı okunmadı. Kurumsal risk de not edilmelidir: EIA'nın FTE sayısı 2025 ile 2026 arasında 353'ten 246'ya düştü (−%30,3), FY2027 maaş satırı %13,5 azalıyor ve platform taşınıyor ([DOE bütçesi](https://www.energy.gov/documents/doe-fy-2027-volume-2-eia)) **[B]**. Beklenen kırılma anketin ölmesi değil, rota ve dosya düzeninin değişmesidir. Bu son cümle bizim yorumumuzdur.

## eptr2'nin karşılığı bir çift: `gridstatus` ve barındırılan Grid Status API

[eptr2](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/README.md) tek API'yi sarar: bir login, bir şema stili, 234 anahtar. [`gridstatus`](https://github.com/gridstatus/gridstatus) ise 13 ayrı entegrasyonu sarar: açık JSON, abonelik anahtarlı gateway'ler, Azure B2C token akışı, HTTP Basic, ZIP indirme, dosya tarayıcıları, CSV arşivleri. Metod sayıları bu parçalanmayı gösterir: ERCOT 92 ve `ErcotAPI` 35, CAISO 67, PJM 66, IESO 43, `ISONEAPI` 41, SPP 39, `MISOAPI` 39, MISO 33, NYISO 28, AESO 22, ISO-NE 15, EIA 7; toplam 527 **[B]**. Sürüm 0.37.0'dır, changelog 2026-10-22, PyPI yüklemesi 2026-10-23T03:34 UTC der; kod BSD-3-Clause'dur, GitHub'da 452 yıldız ve 2026-11-01'de aynı gün push vardır **[C]**. eptr2'de bu sayılar 36 yıldız, 1.4.0 ve Apache-2.0'dır **[C, B]**.

`gridstatus` en yakın açık karşılıktır, ama kalıbı farklıdır. Tek çağrı yerine veri seti başına metod sunar, [v0.37.0](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md) altı operatörde birleşik `get_lmp`'yi kaldırılacak olarak işaretledi ve `save_to`'yu sildi. Depolama katmanı yoktur, gecikme ve limit kaynağın kendisidir; normalleştirme bilerek sığdır ve [README](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/README.md) tutarlı kolon ve DST işini barındırılan ürünün avantajı olarak yazar **[B]**. eptr2'nin `call(key, **params)` kalıbının gerçek eşi [`gridstatusio`](https://github.com/gridstatus/gridstatusio/blob/409698c85c5726239532c350b66a8f868b4c5dde/README.md) içindeki `get_dataset(id, start, end)` çağrısıdır; [OpenAPI](https://api.gridstatus.io/openapi.json) 40 yol listeler **[C]**. [Publish time grameri](https://docs.gridstatus.io/developers/concepts/publish-time.md) burada kopyalanmaya değer tek fikirdir: `latest_report`, `latest`, `latest_before:-1 day@10:30:00` ve `window:-24 hours` ile geçmişte o an bilinen değer sorgulanır. eptr2'de bunun genel biçimi yoktur, yalnız `kgup-v1` ile `kgup` çifti vardır.

Dört uyarı Tideseed'i doğrudan ilgilendirir. Birincisi, PyPI'daki 0.37.0 MISO'nun anahtarlı gateway'ine ulaşamaz: paket GlobalSign Root R3 taşır, `apim.misoenergy.org` Root R46'ya geçti, `openssl` doğrulaması kod 19 ile düşer; düzeltme yalnız `main` üzerindedir **[C]**. Bu ancak ABD veya whitelist IP'sinden önem kazanır. İkincisi, `error="ignore"` varsayılanı tarih aralığında [başarısız günü sessizce düşürür](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/decorators.py) **[B]**. Üçüncüsü, [`base.py`](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/base.py) SPP için TLS'i tüm süreçte `ALL:@SECLEVEL=1` yapar **[B]**. Dördüncüsü, `pjm.py` kodda sabitlenmiş bir PJM key'i taşır; kullanılmadı ve Tideseed ürününe girmemelidir **[B]**.

Barındırılan API'nin Free planı ayda 250 istek ve 500.000 satırdır, Professional 50 milyon satırdır, fiyat [hiçbir yerde](https://www.gridstatus.io/_mkt-assets/PricingPage-DVvwf1Gi.js) yazmıyor **[C]**. PJM tüm nod DA günde 312.432 satır olduğundan Free plan 1,6 günde biter. Asıl sınır [2026-04-02 tarihli şartlardır](https://www.gridstatus.io/legal/terms_of_use.pdf) **[B]**: §1.2 "competing service or product" için kullanımı yasaklar, §4.1 veriyi Grid Status'un ticari sırrı sayar, §4.2 türevlerin tersine mühendislik yapılamayacak kadar farklı olmasını ister, §4.4 atıf ister. Mühendislik okumasıyla (hukuki görüş değil) bu API iç analizi ve yeterince dönüştürülmüş çıktıyı destekler, Tideseed'in yeniden dağıttığı bir ABD veri ürününün tabanı olamaz. Açık kod bu şartlara tabi değildir, ama o zaman her operatörün kendi şartları geçerlidir.

| Özellik | eptr2 1.4.0 | `gridstatus` 0.37.0 | Barındırılan API ve `gridstatusio` | Diğerleri |
|---|---|---|---|---|
| Tek çağrı | `EPTR2.call`, 234 anahtar | Yok; 527 ayrı metod | `get_dataset(id, ...)` | Tyba, Modo REST, EIA v2 |
| Keşif | `list`, `search`, `describe`, makine okur şema | `list_isos()`, `lmp_config` | `list_datasets`, metadata, OpenAPI | PUDL Data Dictionary |
| Bileşik fonksiyon | 36 | Yok | `/block-pricing`, `/reports/daily_peak`, kısıt istatistikleri | Satıcı panoları |
| Maliyet hesaplayıcı | 54 public fonksiyon, saat bazında tarihli kural tablosu | Yok | Yok; ERCOT 4CP Monitor uygulaması var | Yalnız ticari: PowerCore, SettleCore |
| Yerel arşiv | Yok | `save_to` kaldırıldı | Bulk CSV yaklaşık 1 TB, Snowflake | PUDL S3, DuckDB, Zenodo |
| CLI | 12 alt komut | Yok | Yok | PUDL için AWS CLI |
| MCP | 18 araç, 2 kaynak | Yok | Yok | Yes Energy, GridTracker ticari; ince açık sarmalayıcılar 2026-08'den beri |
| Agent skill | 7 | Yok | `llms.txt`, `ai-plugin.json` | PUDL skill, deneysel |
| As-of sorgu | Genel biçim yok | Veri setinde `Publish Time` | Tam gramer | Yes Energy, Tyba |
| 429 yönetimi | Yok | Kaynak bazlı backoff | 429 ve 5xx tekrar | |
| Mevzuat parametreleri | Saat bazında tarihli | Yok | Yok | Ticari araçlarda, doğrulanmadı |

Tablonun eptr2 sütunu [`costs.py`](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/util/costs.py), [`cli.py`](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/cli.py) ve [`mcp/server.py`](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/mcp/server.py) kodundan sayıldı **[B]**. MCP satırı ilk nottan düzeltildi. Açık depolar artık var: `pipeworx-io/mcp-pjm`, `mcp-miso`, `mcp-spp`, `jalcodev/gridhub-mcp`, `Tume-AI/tume-ai-mcp`, `inframaporg/mcp`, PyPI'da `aeso-mcp` ve dört EIA sunucusu. Çoğu 2026-08 ile 2026-10 arasında çıktı, 0 ile 3 yıldız arasındadır, hiçbiri çalıştırılmadı ve büyük ISO'ları LMP ile kapsayan, kendi sunucunda barındırılabilen açık bir proje bulunamadı **[C]**. Grid Status'un [`llms.txt`](https://www.gridstatus.io/llms.txt) dosyasında "MCP" geçmez **[C]**.

Diğer açık projeler farklı bir işe bakar. [PUDL](https://docs.catalyst.coop/pudl/en/nightly/data_access.html) piyasa değil başvuru verisidir: EIA-860, 861, 923, 930, EPA CEMS, FERC formları ve EQR'ı Parquet olarak, anahtarsız S3'te sunar; kod MIT, veri CC-BY-4.0'dır, LMP içermez **[B, C]**. Tarihli sürümleri revizyon ölçmeye yarar, nitekim yukarıdaki EIA-923 karşılaştırması ondan çıktı. `catalyst-cooperative/agent-skills` altında deneysel bir [PUDL skill](https://raw.githubusercontent.com/catalyst-cooperative/agent-skills/main/skills/pudl/SKILL.md) vardır **[B]**. [Open Grid Emissions](https://singularity.energy/open-grid-emissions) saatlik emisyon verisi üretir. [`pyiso`](https://pypi.org/pypi/pyiso/json) 2017'de kalmıştır ve eski bağlantılarda karşınıza çıkar **[C]**. Çok ISO'lu bakımlı açık istemci tektir, sahibi de barındırılan alternatifi satan şirkettir. BSD lisansı fork'u korur, bakım emeğini korumaz.

## Ücretli katman veriyi değil, portalların vermediği beş şeyi satıyor

Liste fiyatı yayımlayan satıcı bulunamadı; aşağıdaki sayılar satıcı beyanıdır, doğrulanmadı **[İ]**. Değer beş katmana ayrılır: başka kimsenin göremediği sensör, vintajlı geçmiş ve proje hatları, tahmin, bid-to-bill iş akışı, referans fiyat. Grid Status ikinci katmanda alttan rekabet eder.

| Satıcı | Ürün | Portalların vermediği şey | Teslim | Fiyat izi |
|---|---|---|---|---|
| Yes Energy | [DataSignals](https://www.yesenergy.com/products/datasignals), [PowerSignals](https://www.yesenergy.com/products/power-signals) | Günde 175M+ satır, 15+ yıl, vintajlı seri; 90.000+ nod | API, Snowflake, web | Demo |
| Yes Energy | [Live Power](https://www.yesenergy.com/products/live-power) | 60 saniyelik sensör verisi, 600 GW, 7 ISO | Web | Demo |
| Yes Energy | [PowerCore](https://www.yesenergy.com/products/powercore) | Bid-to-bill, settlement doğrulama, dispute | Yazılım | Demo |
| Yes Energy | [Yes Energy AI](https://www.yesenergy.com/solutions/yes-energy-ai) | Güvenli MCP bağlantısı | MCP | Demo |
| Hitachi Energy | [Market Insights (Velocity Suite)](https://www.hitachienergy.com/products-and-solutions/energy-portfolio-management/market-intelligence-services/velocity-suite) | 30+ yıl, 3.000+ kaynak, coğrafi bağlar | Bulut | Fiyat yok |
| Wood Mackenzie | [Lens Power](https://www.woodmac.com/lens/power/) | Congestion, tahmin, gerçek zamanlı izleme | Lens, API | Demo |
| Argus | [US Electricity](https://www.argusmedia.com/en/solutions/products/argus-us-electricity) | 25+ hub fiziksel fiyat, forward eğri | Rapor | Deneme |
| ICE | [Elektrik vadelileri](https://www.ice.com/products/Futures-Options/Energy/Electricity) | İşlem gören forward | Borsa verisi | Okunmadı |
| Modo Energy | [Plans](https://modoenergy.com/pricing) | Depolama gelir benchmark'ı | Terminal, API | Ücretli planlar 36 ay |
| Tyba | [API](https://docs.tybaenergy.com/api/) | Proje simülasyonu, vintajlı fiyat tahmini | Python, web | Yayımlanmamış |
| LevelTen | [PPA Index](https://www.leveltenenergy.com/post/levelten-north-american-ppa-price-index-q3-2026) | PPA teklif fiyatı | Abone raporu | Abonelik |
| GridTracker | [MCP](https://www.gridtracker.io/mcp), [Interconnection.fyi](https://www.interconnection.fyi/) | Kuyruk ve regülasyon verisi | Web, uzak MCP | Demo |
| Power Settlements | [Site](https://www.powersettlements.com/) | Bidding, e-Tagging, SettleCore settlement | Yazılım | Yayımlanmamış |

S&P Global ve Enverus'un güç ürünleri okunamadı, Vendr sayfaları 404 döndü, Genscape varlıklarının sahibi belirlenemedi **[C]**. Türkiye'den bakınca en ilginç satır Live Power'dır: ABD'li analistlerin sensöre para ödediği bilgi, KGÜP ve santral bazlı `rt-gen` ile EPTR'de zaten yayımlanır.

## Aynı verinin yedi adı ve EPTR'de hiç olmayan ABD verileri

İlk tablo aynı işi gören veri setlerinin operatöre göre adını verir. Bu adlar eptr2'deki anahtarların ABD karşılığıdır ve bir istemci tasarımında anahtar sözlüğünün başlangıcıdır.

| Operatör | DA fiyatı | RT fiyatı | Yük | Üretim karışımı | Maskeli offer | Kaynak bazlı uplift |
|---|---|---|---|---|---|---|
| PJM | `da_hrl_lmps` | `rt_fivemin_hrl_lmps` | `inst_load` | `gen_by_fuel` | `energy_market_offers`, 4 ay | `gen_specific_uplift_credit` |
| MISO | `_da_expost_lmp.csv` | `GetRealTimeFiveMinExPost`, `_rt_lmp_final.csv` | `/api/RealTimeTotalLoad` | `/api/FuelMix` | `_da_co.zip`, 90 gün | `_Total_Uplift_by_Resource.xlsx` |
| ERCOT | NP4-190-CD | NP6-905-CD, NP6-788-CD | NP6-345-CD | Fuel mix dashboard | NP3-966-ER, isimli, D+60 | Doğrulanmadı |
| SPP | `DA-LMP-SL` | `RTBM-LMP-SL` | `OP-STLF` içinde `Actual` | `GenMix2Hour_SPP` | `DA-ENERGY-OFFERS`, 90 gün | Resource Uplift raporu, isim durumu okunmadı |
| CAISO **[İ]** | `PRC_LMP` | `PRC_INTVL_LMP` | `demand.csv` | `fuelsource.csv` | `PUB_DAM_GRP`, 90 gün, doğrulanmadı | Bulunamadı |
| NYISO | `damlbmp` | `realtime` | `pal` | `rtfuelmix` | Bid verisi, 3 ay, dosya görülmedi | Resource-Specific Uplift Report |
| ISO-NE | `WW_DALMP_ISO_YYYYMMDD.csv` | `lmp_5min_*` | `hourlysystemdemand` | `genfuelmix` | `hbdayaheadenergyoffer`, 90 ile 123 gün | `monthlyassetncpc` |

İkinci tablo ters yöne bakar. Türkiye'nin yayımladığı plan verisinin yerine ABD analisti bunları kullanır; bir ABD ürününün ana girdileri de bunlardır.

| ABD verisi | Örnek | Türkiye'den bakınca |
|---|---|---|
| LMP bileşenleri | PJM energy, congestion, loss kolonları; MISO LMP, MCC, MLC | Türkiye'de congestion fiyatın dışında, 1 kodlu talimattadır |
| Shadow price, binding constraint | PJM `rt_marginal_value`, MISO `_rt_bc.xls`, ERCOT NP6-86-CD | Kısıt maliyeti yalnız şehir toplamıdır |
| İsimli FTR sonuçları | PJM `Participant`, MISO `MarketParticipant` | `org_id` mantığının ABD'de yaşadığı tek piyasa verisi |
| Virtual işlemler | SPP `DA-VC`, MISO `_bids_cb.zip` içinde I ve D | Karşılığı yok |
| İleri fiyat | PJM `five_min_itsced_lmps`, ERCOT RTD indicative, SPP `MDFC-LMP-SL` | EPTR'de yayımlanmış fiyat tahmini yok |
| İsimli offer eğrisi | ERCOT NP3-965-ER, NP3-966-ER, D+60 | GÖP ve DGP offer'ı santral bazında yayımlanmaz |
| Maskeli, sürekli kimlikli offer | ISO-NE `Masked Asset ID`, MISO `Unit Code` | Üç aylık merit-order çalışması, ticaret sinyali değil |
| Fiyatlı ikili işlem | FERC EQR | İkili anlaşmada yalnız hacim yayımlanır |
| Nedene göre kısıntı | CAISO daily renewable report **[İ]** | EPTR anahtarı yok |
| Scarcity eğrileri | SPP Scarcity Demand Curve, ERCOT NP4-212-CD | Karşılığı yok |
| Kapasite ihalesi | PJM RPM, MISO PRA, ISO-NE FCA, NYISO ICAP | TEİAŞ ödeme listeleri, EPTR dışında |

## Fiyat eşleşiyor, plan eşleşmiyor: EPTR verilerinin ABD haritası

Tablo "karşılığı yok" ifadesini üçe ayırır, çünkü üç farklı durum vardır. **Yok**: piyasa tasarımında böyle bir nesne yok (GİP, sistem yönü). **Özel**: nesne var ama katılımcı ekstresinde veya gizli (dispatch, dengesizlik miktarı). **Gecikmeli**: nesne var, teslimattan sonra açılır (ERCOT D+60). **Var** aynı işi görür, **Kısmi** yalnız bir bölgede, yakıtta veya agrega düzeyinde vardır. Kanıt sütunu C, B ve İ etiketlerini kullanır. Negatif satırlar okunan metinlere dayanır, tek bir dosya onları çürütebilir.

| EPTR verisi (eptr2) | ABD'deki en yakın karşılık | Çözünürlük, gecikme | Durum | Kanıt |
|---|---|---|---|---|
| **Gün öncesi** | | | | |
| PTF (`mcp`) | DA LMP: PJM `da_hrl_lmps`, MISO `_da_expost_lmp.csv`, ISO-NE `WW_DALMP_ISO`. Bölge tek fiyatı için energy bileşeni | Saatlik, nod; D-1, NYISO 11:00 ile MISO 16:30 EPT arası | Var | C [MISO](https://docs.misoenergy.org/marketreports/20261101_da_expost_lmp.csv), [ISO-NE](https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261001.csv); CAISO İ |
| K.PTF (`interim-mcp`) | Karşılığı yok. MISO ex-ante benzer görünür ama ayrı yöntemdir. NYISO ve ISO-NE'de yalnız bildirim süreci | D-1 | Yok | B [BPM-002](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip) |
| GÖP eşleşme (`dam-clearing`) | Bölge toplamı: MISO `_da_ex_rg.xlsx`, ERCOT NP4-192-CD, ISO-NE `hourlydayaheaddemand`, NYISO eyalet toplamı. Şirket: ERCOT NP3-966-ER, EQR | Saatlik, D-1; şirket D+60 veya çeyreklik | Var, şirkette Gecikmeli | C, B [MST](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) |
| GÖP hacmi (`dam-volume`) | Yayımlanmış toplam yok, fiyat × miktar türetilir. PJM'de IMM raporu, MISO `_sr_ctsl.pdf` | Aylık veya rapor | Kısmi | B |
| Arz-talep (`supply-demand`) | D-1 eğrisi yok. Maskeli offer'dan yeniden kurulur; ERCOT agrega eğri NP3-907-EX | MISO, SPP 90 gün; NYISO 3 ay; PJM 4 ay; ISO-NE 90 ile 123 gün; ERCOT D+2 | Gecikmeli | C MISO, ISO-NE; B diğerleri |
| Teklif hacmi (`dam-bid`, `dam-offer`, `pi-*`) | MISO `_bids_cb.zip` (tip F sabit), SPP `Cleared Fixed Demand Bid`, ISO-NE `Must Take Energy` | Bid düzeyi; SPP sabit talep D-1, diğerleri gecikmeli | Gecikmeli | C, B |
| Blok, esnek (`dam-block-*`, `dam-flexible-*`) | Tasarımda yok: SCUC üç parçalı offer'dan commitment çözer. ERCOT Energy Only Offers içinde blok göstergesi var | ERCOT D+60 | Yok | B |
| GÖP Fark Tutarı (`dam-diff`) | Uplift: PJM `gen_specific_uplift_credit`, MISO `_Total_Uplift_by_Resource.xlsx`, ISO-NE `monthlyassetncpc`, SPP Make Whole | Zone ve gün 20 gün, kaynak ayı 90 gün; kural [35.28](https://www.law.cornell.edu/cfr/text/18/35.28) | Var, EPTR'den isimli | C, B |
| **Gün içi** | | | | |
| GİP (`wap`, `idm-*`) | Hiçbir ABD operatörü sürekli intraday işletmiyor. Rol olarak ileri fiyatlar (`five_min_itsced_lmps`, `GetExAnteLmp`, CAISO FMM) ve [SEEM](https://southeastenergymarket.com/faq/) 15 dk platformu | SEEM saatlik ortalama D+1 | Yok | B, negatif bulgu |
| **Dengeleme** | | | | |
| SMF (`smp`) | RT LMP: PJM `rt_fivemin_hrl_lmps`, MISO `GetRealTimeFiveMinExPost`, ERCOT NP6-905-CD, SPP `RTBM-LMP-SL`, ISO-NE `lmp_5min_*` | 5 dk, nod; ERCOT settlement 15 dk; dakikalar içinde | Var, ama LP çıktısıdır, yığın pozisyonu değil | C MISO, ISO-NE; B diğerleri |
| Sistem yönü (`smp-dir`) | Tasarımda yok. Yakın gösterge: ACE, shadow price, ISO-NE `Marginal Flag` | MISO ACE 30 sn | Yok | B, C |
| Dengesizlik fiyatı (`mcp-smp-imb`) | Yok. Sapma doğrudan RT LMP'den hesaplaşır, k, l, V, B yok; bedel DA ile RT farkıdır | Nod, RT | Yok | B; ERCOT kuralı okunamadı |
| YAL, YAT, talimat (`bpm-*`) | Ünite dispatch'i gizli. ERCOT Base Point, operatör commitment raporları, MISO `RealTimeRSGCommitments` | ERCOT 5 dk, D+60; rapor 30 gün | Özel | B, C |
| Dengesizlik (`imb-qty`, `imb-vol`, `imb-qty-g`) | Katılımcı ekstresinde. EQR `5` satırları sapmayı satıcı bazında gösterir. DSG kavramı bulunamadı | 5 dk, çeyreklik | Özel | B, C |
| KÜPST (anahtar yok) | Kamu serisi yok. Kural olarak: SPP URD charge, MISO Excessive/Deficient Energy Deployment Charge, CAISO CC 6045 ve 6046 | Katılımcı ekstresi | Özel | B; CAISO İ |
| Kısıt maliyeti (`congestion-cost`) | PJM `da_marginal_value`, MISO `_da_bc.xls`, SPP Congestion by Constraint, ISO-NE `realtimeconstraints`, ERCOT NP6-86-CD | Kısıt, aralık; toplam IMM raporunda | Var, EPTR'den zengin | C, B |
| İSKK (`iskk`) | LMP içinde marginal loss bileşeni. ERCOT'ta bileşen yok. eGRID yıllık grid gross loss | Nod, aralık | Var | C, B; ERCOT İ |
| Sıfır bakiye (`zero-balance`) | SPP Revenue Neutrality Uplift, MISO `SRW Revenue Neutrality Uplift`, ISO-NE NCPC dağıtımı; PJM feed'i bulunamadı | Rapor | Kısmi | B |
| GDDK (`ra-*`) | Fiyat düzeltmesi: ERCOT NP4-197-M, CAISO `PRC_CORR_GRP`, MISO paketleri. Settlement düzeltmesi özel ekstrede | Olay bazlı | Kısmi | B; CAISO İ |
| **Üretim** | | | | |
| KGÜP, ünite D-1 (`kgup`, `kgup-v1`, `dpp-bulk`) | Bulunamadı. NYISO "All schedules shall be considered proprietary" der | Teslimat öncesi yok | Yok | B; CAISO İ |
| KGÜP, agrega | NYISO eyalet toplamı DA programı, CAISO `ENE_SLRS` | Eyalet, zone; D-1 | Kısmi | B; CAISO İ |
| KGÜP, sonradan | ERCOT `60_cop_all_updates`, NP3-966-ER DAM award | Kaynak, saatlik; COP'ta MW planı yok; D+60 | Gecikmeli | B |
| KUDÜP (`kudup`) | ERCOT Base Point; talimattır, plan değil | 5 dk, D+60 | Gecikmeli | B |
| EAK, ünite (`eak`) | ERCOT [NP1-346-ER](https://www.ercot.com/services/comm/mkt_notices/M-C012723-01), CAISO Curtailed and Non-Operational Generator raporları, EIA `NUC_STATUS` | İsimli, MW; D+3, aynı sabah ve D+1, hafta içi aynı sabah; yalnız sonradan | Kısmi | B ve İ; İ; C |
| EAK, tüm filo | ERCOT HSL, NP3-965-ER | Kaynak, 5 dk, D+60 | Gecikmeli | B |
| EAK, agrega | PJM `day_gen_capacity`, MISO offered ECOMAX, ISO-NE `nextdayoperationalcapacityreport` | Sistem; D-1 veya yakın | Var | Notlar, yeniden test edilmedi |
| PMS (`mms`) | Saat içi karşılığı yok. CAISO ve ERCOT'ta aynı gün ile D+3 arası isimli; PJM, MISO, NYISO, ISO-NE, SPP'de yalnız agrega; nükleerde EIA ve NRC günlük | Olay, kaynak | Kısmi | B, C; CAISO İ |
| Üretim, kaynak bazlı (`rt-gen`) | PJM `gen_by_fuel`, MISO `/api/FuelMix`, ISO-NE `genfuelmix`, SPP GenMix, EIA-930 tüm BA'lar | 5 dk ile saatlik; dakikalar ile D+1 | Var | C MISO, ISO-NE, EIA; B diğerleri |
| Üretim, santral bazlı (`rt-gen`, `rt-gen-bulk`) | NRC ve EIA nükleer; ERCOT Telemetered Net Output; EPA CAMPD gross load | Reaktör günlük; kaynak 5 dk D+60; ünite saatlik, çeyreklik | Kısmi | C; B |
| UEVM (`uevm`) | ERCOT SMNE; başka yerde EIA-923, EPA CAMPD, nod raporlanan yerde EQR. SMNE ile EQR kapsamları örtüşmez | 15 dk D+60; aylık M+2; saatlik çeyreklik; işlem çeyrek artı 1 ay | Gecikmeli | B; C EIA, EQR |
| Lisanslı santral (`lic-pp-list`) | EIA-860, 860M, PJM RPM kaynak listesi, operatör kuyrukları | Jeneratör, aylık ve yıllık | Var | C, B |
| **Tüketim, ikili** | | | | |
| RT tüketim (`rt-cons`) | PJM `inst_load`, MISO `/api/RealTimeTotalLoad`, ISO-NE `fiveminutesystemload`, CAISO `demand.csv`, EIA-930 Demand | 5 dk, bölge; EIA-930 saatlik | Var | C MISO, ISO-NE, EIA |
| Yük tahmini (`load-plan`) | PJM `load_frcstd_7_day`, ERCOT NP3-565-CD, CAISO `SLD_FCST`, NYISO `isolf`, ISO-NE `reliabilityregionloadforecast` | Birden çok ufuk, 7 güne kadar | Var, EPTR'den çok ufuklu | C ISO-NE; B; CAISO, NYISO İ |
| UEÇM (`uecm`) | PJM `hrl_load_metered`, ISO-NE `whlsecost/hourly`, FERC 714, EIA-861M. Sayaç noktası yok | Zone saatlik, M+1; yıllık | Kısmi | B, C |
| Serbest tüketici (`st-uecm`, `su-uecm`) | ISO'da yok, perakende eyalet işidir. EIA-861 utility bazlı | Yıllık | Yok | B |
| Uzun dönem talep | PJM Load Report, ISO-NE CELT, NYISO Gold Book, FERC 714, EIA AEO | Yıllık | Var | B |
| İkili anlaşma (`bi-long`, `bi-short`) | ISO içi program gizli. [EQR](https://www.law.cornell.edu/cfr/text/18/35.10b) satıcı, müşteri ve fiyatla yayımlar; ERCOT hariç | İşlem; çeyrek artı 1 ay | Var, EPTR'den zengin ama geç | C, B |
| EÜAŞ ikili (`bi-euas`) | Yakın karşılık yok; EQR uzun vadeli sözleşme satırları | Sözleşme, çeyreklik | Kısmi | B |
| **Yenilenebilir** | | | | |
| YEKDEM maliyet (`ren-*`) | Merkezî destek havuzu bulunamadı | Yok | Yok | B, negatif bulgu |
| YEKDEM üretim (`ren-rt-gen`) | Tüm filo: MISO `getwindactual`, PJM `wind_gen`, EIA-930 SUN ve WND kodları | 5 dk ile saatlik | Var | C, B |
| RİTM (`wind-forecast`) | PJM `hourly_wind_power_forecast`, MISO `getwindforecast`, ERCOT NP4-732-CD, SPP STRF, ISO-NE `wphf` | Saatlik ve 5 dk; okunan feed'lerde Q5 ile Q95 yok | Var | C, B |
| Lisanssız üretim (`ren-ul-*`) | NYISO `btmactualforecast`, ISO-NE zonal BTM solar; yalnız hacim | Tahmin, aynı gün veya D+1 | Kısmi | C ISO-NE; NYISO İ |
| **Yan hizmet, kapasite, iletim** | | | | |
| PFK (`anc-pfk`, `anc-pf-qty`) | Fiyatlı primary frequency ürünü bulunamadı; en yakını spinning reserve | Saatlik DA, 5 dk RT | Yok | B |
| SFK (`anc-sfk`, `anc-sf-qty`) | Regulation: PJM `reg_prices`, MISO `GetAncillaryServicesMcp`, ERCOT NP4-188-CD, SPP `DA-MCP`, ISO-NE `fiveminrcp` | Saatlik DA, 5 dk RT | Var | C, B |
| Kapasite Mekanizması (EPTR dışı) | PJM RPM, MISO PRA, NYISO ICAP, ISO-NE FCM; ERCOT energy-only, ihale yok | $/MW-day veya $/kW-month; ihale başına | Var, ihaleli | C, B |
| Dağıtım kesintisi (`planned-outages`) | [EAGLE-I](https://eagle-i.doe.gov/), [ODIN](https://odin.ornl.gov/), DOE-417 büyük olaylar | Erişim test edildi, içerik okunmadı | Kısmi | C |
| Hat kapasitesi (`line-capacities`, `tcat-*`) | OASIS ATC ve TTC, ISO-NE `totaltransfercapability`, PJM `transfer_limits_and_flows` | Saatlik; ileri 7 gün; OASIS 20 gün saklar | Var | C ISO-NE; B |
| Kapasite talebi (`capacity-demand`) | Sınır ihalesi yok. OASIS rezervasyonları; congestion hakkı FTR ile | Talep bazlı | Kısmi | B |
| Nomine kapasite (`nominal-capacity`) | PJM `rt_scheduled_interchange`, MISO `GetNsi`, EIA-930 interchange | 5 dk ile saatlik; EPTR'nin M+1'inden hızlı | Var | B, C |
| Katılımcı, UEVÇB listeleri | EIA-860 plant code ve generator ID, PJM `pnode`, ERCOT NP4-160-SG, NYISO `generatorname.csv`. Tek sicil yok | Referans | Kısmi | B |
| EIC kodları (`eic-*`) | Yok. BA kodları e-Tag sisteminden gelir | Referans | Yok | B |
| **Vadeli, gaz, sertifika, hidro** | | | | |
| VEP, VİOP | ISO vadeli işletmez. ICE, Nodal, CME; ISO'nun forward ürünü FTR'dir. [COT](https://publicreporting.cftc.gov/resource/72hh-3qpy.json) açık pozisyon verir, uzlaşma fiyatı ücretsiz doğrulanamadı | Haftalık | Kısmi | C |
| GRF, SGP (`ng-drp`, `ng-spot-prices`) | Henry Hub spot (kaynak LSEG), EIA ICE gaz alt kümesi. Operatör referans fiyatı yok | Günlük; haftalık ve iki haftalık yayım | Kısmi | B |
| Gaz dengeleme, yön | Ulusal yok, her boru hattının tarifesi | Hat bazlı | Yok | B |
| VGP (`ng-vgp-*`) | COT açık pozisyon; fiyat ücretli | Haftalık | Kısmi | C |
| Gaz akışı, stok (`ng-tr-*`) | EBB nokta hacimleri; WNGSR depolama verir, linepack vermez | Nokta; haftalık | Kısmi | B, C |
| YEK-G (`yek-g-*`) | Bölgesel kayıtlar: PJM GATS, CleanCounts, NEPOOL GIS, WREGIS, NYGATS, Texas REC. Kamu fiyatı bulunamadı | Kayıt | Kısmi | C GATS; diğerleri okunmadı |
| Barajlar (`dams-*`) | [USACE CWMS](https://cwms-data.usace.army.mil/cwms-data/offices?format=json), [RISE](https://data.usbr.gov/rise/api/), USGS, BPA spill flag. Su verisidir, santral MW'ı değildir | Anlık ile günlük | Kısmi | C |

## ABD'de fiyat bir optimizasyonun duali, Türkiye'de sapma bedeli hazır bir formül

LMP bir teklif değildir. Bir maliyet minimizasyonunun dual değişkenidir: o bara 1 MW daha yük eklemenin sistem maliyeti. PTF ise GÖP'ün MIQP modelinde doğrudan karar değişkenidir, SMF TEİAŞ'ın yığın okumasıdır, dengesizlik fiyatı ile KÜPST bu iki fiyatın üstüne yazılmış sabit formüllerdir. Sonuçlar bu farktan çıkar. ABD'de sapma RT LMP'den kamasız hesaplaşır ve şebeke kısıtı fiyatın içindedir. Türkiye'de sapma k, l, V, B ve KÜPST'ten geçer, kısıt ise talimat maliyeti olarak sıfır bakiyeye yazılır. ABD'nin hesap yükü fiyatın kendisinde, Türkiye'ninki fiyatın sonrasındadır.

**Okuma kuralları.** Her hesap yedi başlıkla verilir: ne ürettiği ve kimin ödediği, formül ve terimler, kaynak ve yürürlük tarihi, piyasalar arası fark, adım adım sayısal örnek, sonucun yayımlandığı veri, Türkiye karşılığı. Bir başlığın içeriği başka bir hesapta veriliyorsa oraya gönderme yapılır. Etiketler raporun başındakilerdir. **Temsilî** örnekte girdileri ekip seçmiştir, yalnız kural kaynaklıdır. **Canlı** örnek 2026-11-01'de okunan gerçek veridir. Fiyatlar aksi yazılmadıkça \$/MWh, güç MW, para \$ birimindedir. Ondalık ayracı virgül, binlik ayracı noktadır. Tarihli bir büyüklük kendi tarihinin kuruyla çevrilir: 2026-11-01 için USDTRY 49,774 (3.633,99 / 73,01), Haziran 2026 için TEİAŞ parametresi 46,2878.

**Üç genel uyarı.** ERCOT Nodal Protocols 403, CAISO tarife ve BPM'leri DNS hatası verdi; bu iki piyasa için hiçbir formül kesinleşmiş sayılmamalıdır. SPP'de yürürlükteki metin [v120](https://www.spp.org/Documents/78065/Integrated%20Marketplace%20Protocols%20120.zip), [v120a](https://www.spp.org/Documents/78066/Integrated%20Marketplace%20Protocols%20120a.zip) ise FERC onayı bekleyen değişiklikleri taşır, bu yüzden v120a yalnız bekleyen metin için kullanılmalıdır. FERC'in 2025 ve 2026 kararları okunamadı, bu yıllara ait her tarih operatör belgelerinden veya izleme raporlarından gelir. Hangi formülün birincil metinle karşılaştırıldığı ve hangi örneğin yeniden çalıştırıldığı bölüm sonundaki doğrulama tablolarındadır.

### Fiyat: SCUC kimin çalışacağını, SCED kaça satacağını belirler

Beş ISO (PJM, MISO, SPP, NYISO, ISO-NE) aynı iki problemi çözer. SCUC bir karma tamsayılı programdır ve üniteleri seçer. SCED bu seçimleri sabitleyen bir lineer programdır ve dual değişkenleri fiyattır. Metni okunabilen bu beş piyasada fiyat, teklif yığınından okunmaz, hesaplanır.

#### F1. SCUC: hangi ünite çalışacak

**Ne üretir, kim öder.** Her ünite ve saat için açık/kapalı kararı ile ilk dispatch'i üretir. SCUC'tan doğrudan ödeme çıkmaz. Kararı SCED'e geçer, piyasa geliri teklif edilen maliyetini karşılamayan ünite make-whole alır ve bunu piyasa fonlar.

**Formül.** MISO'nun yayımlanmış amaç fonksiyonu ve kısıt listesinden genel biçim:

$$
\min_{u,v,p,r}\ \sum_{t}\sum_{g}\Big[SU_g v_{g,t}+NL_g u_{g,t}+\sum_{s}c_{g,s}\,p_{g,s,t}+\sum_{a}\rho^{a}_{g,t}\,r^{a}_{g,t}\Big]-\sum_{t}\sum_{d}\sum_{s}B_{d,s}\,q_{d,s,t}+\Pi
$$

$$
\sum_{g}\sum_{s}p_{g,s,t}+\text{ithalat}+\text{virtual arz}=\sum_{d}\text{sabit talep}\,(1+\ell)+\sum_{d}\sum_{s}q_{d,s,t}+\text{ihracat}+\text{virtual talep}\qquad(\lambda_t)
$$

$$
\sum_{i}S_{i,k}\,(\text{net enjeksiyon}_{i,t})\le F_k\qquad(\mu_{k,t})
$$

$$
\sum_{s}p_{g,s,t}+\sum_{a\in up}r^{a}_{g,t}\le P^{\max}_{g}u_{g,t},\qquad\sum_{s}p_{g,s,t}-r^{down}_{g,t}\ge P^{\min}_{g}u_{g,t}
$$

$$
v_{g,t}\ge u_{g,t}-u_{g,t-1},\qquad\sum_{\tau=t}^{t+UT_g-1}u_{g,\tau}\ge UT_g\,v_{g,t},\qquad\sum_{g}r^{a}_{g,t}\ge R^{a}_{t}
$$

$t$ saat, $g$ kaynak, $u_{g,t}\in\{0,1\}$ açık/kapalı, $v_{g,t}\in\{0,1\}$ start bayrağı, $p_{g,s,t}$ offer segmenti $s$ üzerinde temizlenen MW, $r^{a}_{g,t}$ rezerv ürünü $a$ MW'ı, $SU_g$ start-up teklifi (\$/start), $NL_g$ no-load teklifi (\$/h), $c_{g,s}$ enerji teklifi (\$/MWh), $\rho^{a}_{g,t}$ rezerv teklifi (\$/MWh), $B_{d,s}$ talep bid değeri (\$/MWh), $q_{d,s,t}$ temizlenen talep MW'ı, $\Pi$ gevşetilen kısıtların ceza maliyeti, $\ell$ kayıp oranı, $S_{i,k}$ bara $i$'nin kısıt $k$ üzerindeki shift factor'ü, $F_k$ MW limiti, $R^{a}_{t}$ rezerv gereksinimi, $UT_g$ saat cinsinden asgari çalışma süresidir. Ramp, asgari duruş, azami start ve enerji limitleri de kısıttır. Alt limit satırı bir ilk nottaki hatayı düzeltir: enerji eksi aşağı rezerv $P^{\min}$'in altına inemez, MISO metni de budur (`ClearedEnergy − ClearedRegRes1 ≥ On*MinLimit − MinLimitViolation`).

**Kaynak.** [MISO BPM-002 r26](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip), yürürlük 2025-09-30, Attachment B §4.1, §4.2.5.1, §7.2.1.2, §7.2.1.4 **[B]**. PJM aşamaları için [OA Sch. 1 §2.6(a)](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oa.pdf), yürürlük 2023-06-01 **[B]**.

**Piyasalar arası fark.** MISO tüm modeli Attachment B (DA), C (reliability) ve D (RT) içinde yayımlar. PJM üç aşama çalıştırır: Resource Scheduling and Commitment, TPS testini de yapan daha kısıtlı ikinci aşama, Scheduling Pricing and Dispatch. Virtual bid'ler PJM, MISO, SPP, NYISO ve ISO-NE DA takasına girer **[B]**. ERCOT ve CAISO metni okunamadı.

**Örnek (temsilî).** Üç saat, saat başına 30 MW rezerv, yük 260, 420, 300 MW. G1: 100-300 MW, \$20, no-load \$500/h, start \$3.000, başlangıçta açık. G2: 60-200 MW, \$35, no-load \$300/h, start \$1.200, kapalı, asgari çalışma 2 saat. G3: 20-100 MW, \$60, no-load \$100/h, start \$200, kapalı. MILP çözümü ve 512 taahhüdün tek tek taranması aynı sonucu verir: toplam maliyet \$25.600, G1 üç saat açık (260, 300, 240 MW), G2 ikinci ve üçüncü saat açık (120, 60 MW), G3 kapalı. SCED fiyatları \$20, \$35, \$20'dir. El kontrolü: G1 maliyeti $800\times20+3\times500=\$17.500$, G2 maliyeti $180\times35+2\times300+1.200=\$8.100$, toplam \$25.600. G2 geliri $120\times35+60\times20=\$5.400$ olduğundan **\$2.700 make-whole** alır. G1 geliri \$20.500, maliyeti \$17.500'dür ve make-whole almaz.

**Yayımlanan veri.** Kamuya açık fiyat dosyalarında ünite bazlı commitment görülmedi. SPP DA RUC sonuçlarını katılımcılara iletir (Protocols §4.3.2.3) **[B]**.

**Türkiye karşılığı.** Doğrudan karşılığı yoktur: KGÜP katılımcının kendi planıdır. En yakın hesap T1'deki GÖP takasıdır. GÖP fazlayı maksimize eder ve fiyat modelin değişkenidir. SCUC teklif edilen maliyeti minimize eder ve fiyat modelde hiç yoktur. GÖP'te şebeke, rezerv, asgari çalışma ve start maliyeti yoktur; bunlar katılımcının blok teklifinin içine gömülür.

#### F2. SCED: MW ve fiyat

**Ne üretir, kim öder.** Kaynak başına MW base point'i, rezerv ataması ve LMP'ye dönüşen shadow price'lar üretir. Yük bu fiyatı öder, üretici alır.

**Formül.** Binary'ler sabitlenince problem LP olur:

$$
\min_{p,r}\ \sum_{g}\sum_{s}c_{g,s}\,p_{g,s}+\sum_{g}\sum_{a}\rho^{a}_{g}\,r^{a}_{g}-\sum_{a}\sum_{m}V^{a}_{m}\,x^{a}_{m}+\Pi
$$

$V^{a}_{m}$ rezerv ürünü $a$ talep eğrisinin $m$. basamağının değeri (\$/MWh), $x^{a}_{m}$ o basamakta temizlenen MW'tır. RT'de kısıtlara mevcut çıkıştan ramp da eklenir. PJM başlangıç noktası kuralı:

$$
ATM=\min\big(\max(\text{önceki dispatch},\ SE-RR^{dn}\times5),\ SE+RR^{up}\times5\big)
$$

$ATM$ Achievable Target MW, $SE$ state estimator çıkışı (MW), $RR$ ramp hızı (MW/dk).

**Kaynak.** [PJM M11 Rev. 137](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf), yürürlük 2026-07-28, §2.5.3.1, §2.5.3.3 (ATM, PDF s. 61) **[B]**. BPM-002 r26 Attachment B §6.1 **[B]**.

**Piyasalar arası fark.**

| ISO | RT motoru | İleri bakış | Dispatch ve fiyat ayrımı |
|---|---|---|---|
| PJM | ASO, IT SCED, RT SCED, LPC | IT SCED 2 saatlik çok aralıklı; RT SCED tek hedef zaman | RT SCED dispatch eder, LPC fiyatlar **[B]** |
| MISO | UDS 5 dk hedefleri | Look-Ahead Commitment | SCED, sonra SCED-Pricing **[B]** |
| SPP | RTBM SCED 5 dk | Intra-Day RUC | Dispatch ve pricing çözümleri birbirinden bağımsız **[B]** |
| NYISO | RTC, RTD | RTD 50 ile 60 dk'lık 5 zaman noktası, yalnız ilki bağlayıcı | Pass 1 ve 2; pass 3 kullanılmıyor **[B]** |
| ISO-NE | UDS, sonra LMP programı | | Fiyat, aralığın State Estimator gerçekleşmesini kullanır **[B]** |
| ERCOT | SCED, 2025-12-05'ten beri enerji ve AS birlikte | Doğrulanmadı | **[İ]** |

Güvenilirlik katmanı da farklıdır. PJM'de DA kapanışından sonra offer'lar 14:15'e kadar açılır, ardından RAC gelir, gün içi çalıştırmalar 09:00, 14:15 ve 18:00'de gaz döngüsüne hizalanır. MISO'da rebid 13:30 ile 14:30 EPT arasıdır, Post-DA RAC 18:00'e kadar çalışır. SPP'de DA RUC en geç 13:45 CPT'de başlar, Intra-Day RUC en az dört saatte birdir. NYISO'da RTC 15 dakikalık adımlarla değerlendirir **[B]**. Kapanış ve sonuç saatleri yukarıdaki iç işleyiş tablosundadır.

**Örnek.** F1'in \$20, \$35, \$20 fiyatları taahhüt sabitken LP'nin balance dualidir. Şebekeli örnek F3'tedir.

**Yayımlanan veri.** Base point gizlidir (ERCOT D+60 istisnası yukarıda). Sistem marjinal değeri ERCOT'ta `sced_system_lambda` (`NP6-322-CD`), diğerlerinde energy bileşeni olarak görünür **[B]**.

**Türkiye karşılığı.** T2'deki Art. 109 yığın okuması. TEİAŞ saatte bir bir yığını NTH'ye kadar yürür, SCED 5 dakikada bir LP çözer. F21 tek barada ikisinin aynı sayıyı verdiğini gösterir.

#### F3. LMP: dual değişkenden bileşenlere

**Ne üretir, kim öder.** Bara ve aralık başına tek fiyat üretir. Yük çekişte öder, üretici enjeksiyonda alır, virtual ve ikili pozisyonlar fiyat farkından hesaplaşır.

**Formül.** Kayıpsız ISO biçimi:

$$
C^{*}(d)=\min_{g}\sum_i c_i g_i\quad\text{öyle ki}\quad\sum_i g_i=\sum_i d_i\ (\lambda),\quad\sum_i S_{i,k}(g_i-d_i)\le F_k\ (\mu_k\ge0),\quad0\le g_i\le\bar g_i
$$

$$
\mathcal{L}=\sum_i c_ig_i+\lambda\Big(\sum_i d_i-\sum_i g_i\Big)+\sum_k\mu_k\Big(\sum_i S_{i,k}(g_i-d_i)-F_k\Big)+\dots
$$

Zarf teoremi bara $i$'deki fiyatı verir:

$$
LMP_i=\frac{\partial C^{*}}{\partial d_i}=\lambda-\sum_k S_{i,k}\,\mu_k,\qquad MCC_i=-\sum_k S_{i,k}\mu_k
$$

Marjinal üretici için $c_i=LMP_i$'dir. $n$ bağlayıcı kısıt varsa $n+1$ marjinal kaynak gerekir ve dualler elle bu denklemlerden çözülür. Referans bir baradan ağırlıklı $w$ kümesine taşınınca:

$$
S^{(w)}_{i,k}=S^{(r)}_{i,k}-\sum_j w_jS^{(r)}_{j,k},\qquad\lambda^{(w)}=\sum_j w_j\,LMP_j
$$

$c_i$ \$/MWh, $g_i$, $d_i$, $F_k$ MW, $S_{i,k}$ boyutsuz, $\lambda$ ve $\mu_k$ \$/MWh'tir. Üç bileşenli yayımlanan kimlik $LMP_i=MEC_r+MCC_i+MLC_i$'dir, NYISO yazımıyla $\gamma_i=\lambda_R+\gamma_{Li}+\gamma_{Ci}$, $\gamma_{Li}=(DF_i-1)\lambda_R$, $DF_i=1-\partial L/\partial P_i$, $\gamma_{Ci}=-\sum_{k}GF_{ik}\mu_k$.

**Kaynak.** BPM-002 r26 §5.1.1, denklem 5-1 ile 5-9, PDF s. 185-188 **[B]**. [NYISO MST](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) §2.18, §17.1.1, yürürlük 2026-09-16 **[B]**. SPP Protocols §4.5.3.1 **[B]**. PJM ve ISO-NE metinleri kimliği sözle verir ([OA Sch. 1 §2.5(c)](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oa.pdf), [MR1 III.2.5(a)](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf)), PJM'in bileşen formülü ne M11'de ne OA'da yazılıdır **[B]**.

**Piyasalar arası fark.** Bileşen ISO'lar arasında karşılaştırılamaz, çünkü referans ve işaret değişir.

| ISO | Yayımlanan kimlik | Referans | Congestion işareti |
|---|---|---|---|
| PJM | `total_lmp = system_energy_price + congestion_price + marginal_loss_price` | Yük ağırlıklı, yüke göre değişen referans bara | Bileşen LMP'ye eklenir **[İ]** |
| MISO | LMP = MEC + MCC + MLC | Sabit piyasa yükü dağıtılmış referans; DA ağırlığı sabit talep bid'i, RT ağırlığı kısa vadeli tahmin | Eklenir **[B, C]** |
| SPP | LMP = MEC + MLC + MCC, MEC BA alanı bazında | Dağıtılmış yük barası | Eklenir **[B]** |
| NYISO | Tarifede $\gamma_i=\lambda_R+\gamma_{Li}+\gamma_{Ci}$ | Sabit bara: Marcy 345 kV | **Yayımlanan congestion ters işaretlidir:** LBMP = energy + loss − congestion **[B]**, işaret **[İ]** |
| ISO-NE | LMP = Energy + Congestion + Marginal Loss | Saatte tek energy değeri, 1.207 lokasyon **[C]** | Eklenir **[C]** |
| ERCOT | Yalnız LMP; bileşen alanı yok | Okunamadı | Yayımlanmıyor **[B]** |
| CAISO | LMP = MCE + MCC + MCL + MGHG | Okunamadı | Okunamadı **[İ]** |

MISO hesap sırasını da piyasaya göre değiştirir: DA'da LMP shadow price'tır ve $MCC_i=LMP_i-MEC_r-MLC_i$ kalandır (5-10), RT'de MEC shadow price'tır ve LMP toplamdır (5-11) **[B]**.

**Örnek (temsilî).** Eşit reaktanslı üçgen. Bara 1'de A \$20, 500 MW. Bara 2'de B \$40, 300 MW. Yük bara 2'de 100, bara 3'te 300 MW. Hat 1-3 limiti 200 MW. Adımlar:

1. Eşit reaktanslı üçgende 1'den 3'e giden MW'ın 2/3'ü doğrudan hattan, 1/3'ü dolaşarak gider: $F_{13}=\tfrac23P_1+\tfrac13P_2$.
2. $F_{13}=200$, $g_A+g_B=400$, $P_1=g_A$, $P_2=g_B-100$ yazılırsa $\tfrac13g_A+100=200$, yani $g_A=300$, $g_B=100$.
3. İki ünite de kısmi yüklü ve marjinaldir: $20=\lambda-\tfrac23\mu$, $40=\lambda-\tfrac13\mu$.
4. Çıkarma $\tfrac13\mu=20$ verir: $\mu=60$, $\lambda=60$. **LMP = \$20, \$40, \$60.**

Bara 3 \$60 öder, oysa kimse \$40'ın üstünde teklif vermemiştir. Oraya 1 MW daha servis etmek için B 2 MW artar, A 1 MW düşer: $2\times40-20=60$. Referans değişince bileşenler değişir, LMP değişmez:

| Referans | Energy | MCC 1 | MCC 2 | MCC 3 | LMP |
|---|---:|---:|---:|---:|---|
| Bara 3 | 60 | −40 | −20 | 0 | 20, 40, 60 |
| Bara 1 | 20 | 0 | +20 | +40 | 20, 40, 60 |
| Yük ağırlıklı (0,25; 0,75) | 55 | −35 | −15 | +5 | 20, 40, 60 |

Canlı kontrol **[C]**: ISO-NE 2026-11-02 DA dosyasında 28.968 satır, 1.207 lokasyon, her saatte tek energy değeri, en büyük $|LMP-E-C-L|$ 0,0; `.H.INTERNAL_HUB` HE18 $67,85+0,01+0,62=68,48$. MISO 2026-11-01 DA ex-post dosyasında LMP − MCC − MLC, 2.628 nodun tamamında HE18 için tek değer verir: \$60,74. `INDIANA.HUB` HE18 $60,74+5,72+1,90=68,36$. Bir parser saatte birden çok MEC buluyorsa birleştirmesi hatalıdır.

**Yayımlanan veri.** ISO-NE `WW_DALMP_ISO_YYYYMMDD.csv`, `lmp_rt_final_*`, `lmp_5min_*` içinde `Locational Marginal Price`, `Energy Component`, `Congestion Component`, `Marginal Loss Component` **[C]**. MISO `YYYYMMDD_da_expost_lmp.csv`, `_da_exante_lmp.csv`, `_rt_lmp_final.csv` içinde `LMP`, `MCC`, `MLC` satırları; MEC satır olarak yoktur **[C]**. PJM `da_hrl_lmps`, `rt_hrl_lmps`, `rt_fivemin_hrl_lmps` içinde `total_lmp_da`, `system_energy_price_da`, `congestion_price_da`, `marginal_loss_price_da` **[İ]**. SPP `DA-LMP-SL`, `RTBM-LMP-SL` içinde `LMP`, `MLC`, `MCC`, `MEC` **[İ]**. NYISO `damlbmp`, `realtime` **[İ]**. ERCOT `NP6-788-CD`, `NP6-787-CD`, `NP6-86-CD` shadow price **[B]**. CAISO `PRC_LMP`, `PRC_INTVL_LMP` içinde `MCE`, `MCC`, `MCL`, `MGHG` **[İ]**.

**Türkiye karşılığı.** PTF, $\mu=0$ durumudur: her bara $\lambda$ alır. DUY'daki KPTF bölgesel kontrolü kâğıtta bir bölge ayrımı bırakır, congestion bileşeninin en yakın Türk eşi budur. PTF rule g ve h'yi sağlamak zorunda olan primal bir değişkendir, LMP kabul kuralı gerektirmeyen bir dualdir.

#### F4. Marjinal kayıp ve kayıp fazlası

**Ne üretir, kim öder.** Her LMP'nin kayıp bileşenini ve bir fazla üretir. Her MW marjinal orandan fiyatlanınca karesel kaybın gerçek maliyetinin yaklaşık iki katı tahsil edilir, fazla iade edilir. PJM'de iade RT yük ve ihracata gider, NYISO buna "residual loss payments" der **[B]**.

**Formül.** Balance $\sum_ig_i-\sum_id_i-L(g-d)=0$ olur ve aynı türev:

$$
LMP_i=\lambda\Big(1-\frac{\partial L}{\partial P_i}\Big)-\sum_kS_{i,k}\mu_k=\lambda\,DF_i-\sum_kS_{i,k}\mu_k
$$

$$
L=\sum_kr_kf_k^2,\quad f_k=\sum_iS_{i,k}P_i,\quad LF_i=\sum_k2r_kf_kS_{i,k},\quad\sum_iLF_iP_i=2L
$$

Hiçbir kısıt bağlayıcı değilse fazla $\sum_iLMP_i(d_i-g_i)=\lambda L$ olur. MISO biçiminde dağıtılmış referansa göre:

$$
MLC_i=-MLSF_i\times MEC_r,\qquad MLSF_i=\frac{\partial\,Loss}{\partial P_i}
$$

$LF_i$ marjinal kayıp faktörü, $DF_i=1-LF_i$ teslim faktörüdür, ikisi de boyutsuzdur. $r_k$ MW/MW², $f_k$ ve $P_i$ MW'tır.

**Kaynak.** BPM-002 r26 §5.1.1.1, denklem 5-5, 5-6 **[B]**. NYISO MST §17.1.1, §17.2.1.2 **[B]**. SPP §4.5.3.1.1 **[B]**. PJM iadesi [M28 Rev. 104](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf) §9.4, yürürlük 2026-03-01 **[B]**. Faktör 2 sonucu ikinci dereceden kayıp ve bağlayıcı olmayan kısıt için cebirle ve tam doğrusal olmayan çözümle doğrulandı. PJM'in kayıp duyarlılık formülü bulunamadı.

**Piyasalar arası fark.** PJM, MISO, SPP, NYISO ve ISO-NE kayıp bileşeni yayımlar. NYISO kaybı Marcy'ye, diğerleri dağıtılmış yüke bağlar. ERCOT LMP raporlarında kayıp alanı yoktur **[B]**, "ERCOT ignores losses" ifadesi Grid Status rehberindendir **[İ]**.

**Örnek (temsilî).** F3 ağı, her hatta $r=5\times10^{-5}$ MW/MW². Kısıt bağlayıcı değilken A 404,438 MW üretir, hat akışları 168,146, 236,292, 68,146 MW, kayıp 4,4375 MW olur. $DF_1=0,97637$, $DF_2=0,99319$. A marjinaldir, bu yüzden bara 3'te $\lambda=20/0,97637=20,484$, bara 2'de $20,484\times0,99319=20,344$. Yük ağırlıklı MEC $0,25\times20,344+0,75\times20,484=20,449$. MLC −0,4491, −0,1047, +0,0349 olur, MISO'nun 5-5 denklemi aynı sayıları verir. Yük \$8.179,65 öder, üretici \$8.088,75 alır, fazla \$90,90'dır ve $\lambda L=20,484\times4,4375$'e eşittir. $\sum LF_iP_i=8,875=2L$. Hat 1-3 limiti 200 MW iken $g=(296,999;\ 106,002)$, kayıp 3,0009 MW, $\lambda=60,036$, $\mu=58,253$, LMP 20, 40, 60,036 olur.

**Yayımlanan veri.** F3'teki dosyalarda `Marginal Loss Component`, `MLC`, `marginal_loss_price_da`, `Marginal Cost Losses`, `MCL`.

**Türkiye karşılığı.** İSKK (`iskk`). Türkiye kaybı settlement'ta miktar düzeltmesi olarak ele alır, bir saatte herkes için aynı katsayı geçerlidir, konum sinyali yoktur. İSKK denklemi çalışılmadı ve bu açık taban notunda da kayıtlıdır.

#### F5. Congestion fazlası

**Ne üretir, kim öder.** Bir kısıt bağlayıcıyken yük, üreticiye ödenenden fazla öder. Fark FTR'lerin fon kaynağıdır (H4 ve H5).

**Formül.**

$$
\text{Fazla}=\sum_iLMP_i(d_i-g_i)=\sum_k\mu_kF_k
$$

**Kaynak.** Tamamlayıcı gevşeklikten türer; kayıpsız ve limitlerinde dispatch için cebirle doğrulandı. [Monitoring Analytics 2025 SOM Section 11](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec11.pdf) aynı şeyi "load pays more for energy than generation is paid" diye yazar ve "CLMPs are just an artificial deconstruction of LMP based on a selected reference bus" der **[İ]**.

**Piyasalar arası fark.** Eşitlik hepsinde aynıdır, dağıtım FTR kurallarına göre değişir (H4 ve H5).

**Örnek (temsilî).** F3: yük $100\times40+300\times60=\$22.000$ öder, üreticiler $300\times20+100\times40=\$10.000$ alır, fazla \$12.000'dir ve $\mu F=60\times200$'e eşittir.

**Yayımlanan veri.** Fiyatlar F3'teki dosyalarda, shadow price'lar `da_marginal_value`, MISO `_da_bc.xls`, ERCOT `NP6-86-CD` içindedir. Pozisyon verisi gizlidir.

**Türkiye karşılığı.** Yoktur. Türkiye'de congestion fazla değil maliyettir ve sıfır bakiyeye yazılır (F20).

#### F6. Hub fiyatı

**Ne üretir, kim öder.** Likit bir işlem noktası üretir. İkili sözleşme, futures ve virtual bid buna bağlanır. Fiziksel ünite orada hesaplaşmayı seçmedikçe hub'dan para almaz.

**Formül.**

$$
LMP_{Hub}=\sum_{i=1}^{I}W_i\,LMP_i,\qquad\sum_iW_i=1,\qquad MCC_{Hub}=\sum_iW_iMCC_i,\qquad MLC_{Hub}=\sum_iW_iMLC_i
$$

$W_i$ nod $i$'nin boyutsuz ağırlığıdır, MEC değişmez.

**Kaynak.** BPM-002 r26 §5.1.2, denklem 5-12 **[B]**. MR1 III.2.8(b), yürürlük 2026-11-01 **[B]**. [PJM LMP Hub Definitions](https://www.pjm.com/-/media/DotCom/markets-ops/energy/lmp-model-info/lmp-hub-definitions.xlsx), güncelleme 2026-09-16 **[C]**.

**Piyasalar arası fark.** MISO'da ağırlıklar çoğu hub için sabittir, ARR hub'ları load zone tarzı ağırlık kullanır. ISO-NE hub'ı aritmetik ortalamadır. SPP ağırlığı hub kurulurken belirler (§4.3.1). PJM'de 12 hub vardır ve ağırlıklar `agg_definitions` içinde `bus_pnode_factor` alanındadır, örneğin `AEP GEN HUB` 25 bara. NYISO tarifesinde hub yoktur, settlement 11 iç zone üzerinden yürür. ERCOT `settlementPointType` alanı verir, ağırlıklar okunamadı. CAISO `TH_SP15_GEN-APND` gibi hub'lar **[İ]**.

**Örnek (temsilî).** MEC \$30 olan dört nod. MLC 0,40, −0,25, 0,10, −0,60. MCC 5,00, 2,00, −1,50, −3,00. LMP 35,40, 31,75, 28,60, 26,40. Ağırlık 0,40, 0,30, 0,20, 0,10 ise hub $14,16+9,525+5,72+2,64=\$32,045$ (MCC 2,00, MLC 0,045). Eşit ağırlıkla \$30,5375.

**Yayımlanan veri.** ISO-NE `.H.INTERNAL_HUB`, MISO `Type = Hub` satırları (`INDIANA.HUB`, `MINN.HUB`, `TEXAS.HUB`) **[C]**, ERCOT `NP6-905-CD` **[B]**.

**Türkiye karşılığı.** Gerekmez. PTF ülke çapında bir hub fiyatıdır ve bu yüzden Türkiye'de teslimat noktası arası baz riski yoktur. ABD'de hub bölge için aynı işi yapar ama sözleşme referansı olarak kalır, fiziksel ünite kendi nodunun LMP'sini alır.

#### F7. Load zone ve yük ağırlıklı agrega

**Ne üretir, kim öder.** Perakende tedarikçi ve nodal olmayan yükün ödediği fiyatı üretir.

**Formül.**

$$
LMP_{Zone,j}=\sum_{i=1}^{I}W_iLMP_i,\qquad W_i=\frac{D_i}{\sum_iD_i}
$$

$D_i$ bara $i$'deki yük (MW). NYISO bileşen bazında yazar: $\gamma_{Z_j}=\lambda_R+\gamma_{L,Z_j}+\gamma_{C,Z_j}$.

**Kaynak.** BPM-002 r26 §5.1.3, denklem 5-13 **[B]**. NYISO MST §17.1.5 **[B]**; tarife metni kongestion terimini $\gamma_{Li}$ ile basar, bunu dizgi hatası olarak okuyoruz. M28 Rev. 104 §3 **[B]**.

**Piyasalar arası fark.** MISO'da ağırlık tüm gün için sabittir ve işletme gününden yedi gün önceki 24 saatlik State Estimator ortalamasından gelir, yani zone fiyatı o günün yük şeklini yansıtmaz. PJM'de Residual Metered Load agregaları vardır, DA faktörleri varsayılan olarak final RT faktörleridir. NYISO zone içinde yükle ağırlıklandırır. ERCOT load zone formülü okunamadı.

**Örnek (temsilî).** F6'nın nodları, yük 120, 300, 60, 20 MW: ağırlık 0,24, 0,60, 0,12, 0,04. Zone $8,496+19,05+3,432+1,056=\$32,034$, MLC −0,066, MCC 2,10. NYISO'da aynı değer `Marginal Cost Congestion` kolonunda −2,10 görünür ve LBMP = 30 − 0,066 + 2,10 olur.

**Yayımlanan veri.** MISO `Type = Loadzone`, ISO-NE `.Z.MAINE`, `.Z.NEMASSBOST` **[C]**. 2026-11-02 HE18 DA'da ISO-NE'nin sekiz zone'u \$65,62 (Maine) ile \$69,09 (NEMA-Boston) arasındaydı **[C]**.

**Türkiye karşılığı.** PTF konuma göre ağırlıklandırılmaz. En yakın fikir profil katsayısı (`multiple-factor`) ve portföy ortalamasıdır. Profil katsayısı hesabı çalışılmadı.

#### F8. 5 dakikalık fiyattan saatlik RT fiyatı

**Ne üretir, kim öder.** Saatlik RT fiyatı PJM ve MISO'da yükün fiilen ödediği fiyattır, üretici için ise yalnız referanstır. MISO yükü `RT_LMP_EN` üzerinden hesaplaşır, PJM yükü saatlik MWh'i 12 aralığa düz yaydığı için aynı ortalamayı öder.

**Formül.**

$$
LMP^{RT}_{hour}=\frac{\sum_{y}\tau_y\,LMP_y}{\sum_{y}\tau_y}
$$

$\tau_y$ aralık $y$'nin dakikası. 12 temiz aralıkta bu basit ortalamadır. Eksik aralığın ağırlığı MISO'da son başarılı veya sonraki başarılı aralığa taşınır.

**Kaynak.** BPM-002 r26 §9.1.5.1 **[B]**. [MS-OP-029 r59](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip), yürürlük 2026-07-01, PDF s. 190, 193 **[B]**. M28 Rev. 104 §1A.1, PDF s. 18 **[B]**. MR1 III.2.5(b) **[B]**.

**Piyasalar arası fark.** PJM, MISO, SPP, NYISO ve ISO-NE üreticiyi aralık bazında hesaplaştırır. Yük PJM ve MISO'da fiilen saatlik ortalamadan hesaplaşır. SPP ve NYISO yükü aralık bazında, ISO-NE ise 5 dakikalık sayacı olan Load Asset'leri aralık bazında hesaplaştırır. ERCOT 15 dakikadır **[İ]**.

**Örnek (canlı).** ISO-NE hub HE18, 2026-10-15, 12 fiyat: 74,84, 64,17, 62,56, 64,44, 90,14, 96,24, 96,24, 95,40, 101,92, 104,73, 99,57, 83,78. Ortalama \$86,1692, yayımlanan final saatlik \$86,17. 1.207 lokasyonda ortalama fark \$0,004, yüzde 99,9'u bir sent içinde **[C]**. Saat içi aralık \$62,56 ile \$104,73'tür, saatlik sayı bunu gizler.

**Yayımlanan veri.** ISO-NE `lmp_5min_YYYYMMDD_HH-HH.csv` ve `lmp_rt_final_YYYYMMDD.csv` **[C]**, PJM `rt_fivemin_hrl_lmps`, `rt_hrl_lmps` **[İ]**, MISO `YYYYMMDD_rt_lmp_final.csv` **[İ]**.

**Türkiye karşılığı.** Bugün saat içi SMF serisi yoktur. En erken 2027-01-01'de DGP 15 dakikaya iner ve dengesizlik formülü $SMF_N=\max(SMF_ç)$, $SMF_P=\min(SMF_ç)$ alır. Bu ters bir tercihtir: ABD yükü ortalamadan, Türkiye her tarafı en kötü alt dönemden hesaplaştıracaktır.

#### F9. ERCOT RT fiyatı: neyin doğrulandığı

**Ne üretir, kim öder.** Resource node, load zone ve hub için 15 dakikalık Settlement Point Price üretir. Üretici alır, yük öder.

**Formül.** Formül Nodal Protocols §6.6'dadır ve okunamadı. RTC öncesi biçim yalnız [ERCOT'un 2018 tarihli bir belgesinin arama özetinden](https://www.ercot.com/files/docs/2018/11/28/911NPRR-01_Improved_Calculation_of_Real-Time_LMPs_at_Logical_Resource_Nodes_for_On-Line_Combined_Cycle_Generation_Resources_112818.doc) teyitlidir **[İ]**:

$$
RTSPP_{\text{RTC öncesi}}=\max\Big[-251,\ \sum_yRNWF_y\,RTLMP_y+RTORPA+RTORDPA\Big],\qquad RNWF_y=\frac{TLMP_y}{\sum_yTLMP_y}
$$

$TLMP_y$ SCED aralığının saniyesi, $RTORPA$ ORDC adder'ı, $RTORDPA$ reliability deployment adder'ıdır, ikisi de \$/MWh ve zaman ağırlıklıdır. 2025-12-05 sonrası denklem doğrulanmadı ve kullanılmamalıdır. Doğrulananlar şunlardır: ORDC adder'ı bitti, ASDC'ler yerini aldı **[İ]**; RDPA kaldı ve ürün bazında ayrıldı, ERCOT'un `RT15MinPriceAdders` mesajı `RTRDPA`, `RTRDPRU`, `RTRDPRD`, `RTRDPRRS`, `RTRDPECRS`, `RTRDPNS` alanlarını taşır, ORDC alanı taşımaz **[B]**. AS RDPA gerçek ve karşı-gerçek iki çalıştırmanın MCPC farkıdır **[İ]**, işaret bizim okumamızdır.

**Kaynak.** [ERCOT API spec](https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json), [EWS mesajı](https://developer.ercot.com/applications/ews/Market%20Information%20Messages/RT%2015-Minute%20Price%20Adders/) **[B]**. [Potomac 2025 ERCOT SOM](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf), PDF s. 27, 30, 165, 168 **[İ]**.

**Piyasalar arası fark.** Diğer ISO'lar Order 825 gereği 5 dakikada hesaplaşır, ERCOT PUCT'ye bağlıdır ve Order 825 metninde ERCOT geçmez **[B]**.

**Örnek (yalnız yapı, temsilî).** Üç SCED aralığı 298, 302, 300 saniye, LMP 28,40, 31,10, 190,00, üçüncü aralıkta adder'lar 12,50 ve 3,00. Ağırlıklı LMP 83,1727, adder'lar 4,1667 ve 1,00, toplam \$88,34. Kıtlık değeri LMP'nin içine taşınırsa üçüncü LMP 202,50 olur, RDPA 1,00 kalır, toplam yine \$88,34. Bu örnek tek bir şeyi gösterir: değer aynıysa adder'ı LMP'ye taşımak 15 dakikalık fiyatı değiştirmez. RTC öncesi ve sonrası seriyi birleştiren araç ORDC'yi çift sayar, tüm adder'ları atan araç RDPA'yı kaçırır.

**Yayımlanan veri.** `NP6-905-CD` (`settlementPointPrice`), `NP6-788-CD` (`LMP`, `SCEDTimestamp`), `NP6-787-CD`, `NP6-322-CD`, `NP6-86-CD`, `NP4-190-CD`, `NP6-970-CD` RTD indicative **[B]**.

**Türkiye karşılığı.** Eski ORDC adder'ı Türk dengesizlik kamasının en yakın ABD akrabasıdır: ikisi de piyasa fiyatına idari bir tutar ekler. Tetikleyici farklıdır: adder rezerve, k ve l sistem yönüne bakar.

#### F10. Fast-start fiyatı ve composite offer

**Ne üretir, kim öder.** Settlement'ta kullanılan ve dispatch çalıştırmasının marjinal maliyetini aşabilen LMP üretir. Yük enerjide daha çok, uplift'te daha az öder, inframarjinal üretici daha çok kazanır.

**Formül.** Pricing çalıştırmasında uygun fast-start ünitenin taahhüdü $0\le u\le1$'e gevşetilir ve offer şuna dönüşür:

$$
c^{comp}_{g,s}=c_{g,s}+\frac{SU_g}{P^{\max}_g\,MRT_g}+\frac{NL_g}{P^{\max}_g}\quad(\text{PJM, ISO-NE}),\qquad c^{comp}_{g,s}=c_{g,s}+\frac{SU_g}{P^{\max}_g\,MRT_g}+\frac{NL_g}{P^{\max}_g\,MRT_g}\quad(\text{SPP})
$$

$SU_g$ \$, $NL_g$ \$/h, $P^{\max}_g$ MW, $MRT_g$ saat. $MRT=1$ iken iki biçim aynıdır. Start terimi yalnız asgari çalışma süresi boyunca geçerlidir.

**Kaynak.** [OA Sch. 1 §2.2, §2.2A](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oa.pdf), yürürlük 2021-09-01 ve 2022-05-01 **[B]**. M11 Rev. 137 §2.1, §2.7.1, PDF s. 68-69 **[B]**. MR1 III.2.4, PDF s. 105 **[B]**. SPP §3.1.1, v120a PDF s. 44-45, metin yürürlüktedir **[B]**.

**Piyasalar arası fark.**

| ISO | Uygunluk | Maliyet | Kapalı ünite fiyata girer mi? |
|---|---|---|---|
| PJM | Bildirim artı start ≤ 1 saat, asgari çalışma veya duruş ≤ 1 saat | Composite, MRT 1/12 saate yuvarlanır | Hayır |
| MISO | 10 dakikada start, sync, enjeksiyon; asgari çalışma ≤ 1 saat; yakıt limiti yok | $On\times(SU/N+NL)$ amaçta, $On$ sürekli | Evet, gereksinim karşılanmıyorsa veya GSF ≥ %6 |
| NYISO | 30 dakikada yanıt, asgari çalışma ≤ 1 saat | Adjusted Dispatch Cost: asgari ortalama teklif maliyeti | Evet, ikinci pass'ta |
| ISO-NE | Rapid Response Pricing Asset | Composite, MRT tabanı 15 dk, üst sınır \$2.000 | III.2.4'te yazmıyor |
| SPP | SPP'nin taahhüt ettiği FSR | Composite, MRT aralığa yuvarlanır | Okunan metinde yok |
| ERCOT, CAISO | Okunamadı | | |

NYISO'nun izleyicisi kapalı fast-start fiyatlamasının kaldırılmasını önerir ve bunun Long Island'da 2025 ortalama LBMP'sini \$3,7/MWh'e kadar artıracağını yazar **[İ]**.

**Örnek (temsilî).** Yük 220 MW. A: online, \$30, 0-200 MW. F: fast start, \$50, EcoMin 50, EcoMax 100 MW, no-load \$500/h, start \$1.000, asgari çalışma 1 saat. Dispatch: F 50 MW'ın altına inemez ve A tek başına yetmez, bu yüzden F 50, A 170 MW çalışır ve hareket edebilen tek ünite A olduğundan **LMP = \$30**. Pricing: composite $50+\frac{1.000}{100\times1}+\frac{500}{100}=\$65$. EcoMin gevşer, A 200 MW'a, F 20 MW'a gider, **LMP = \$65**. Dispatch değişmez, yalnız fiyat değişir. Aynı ünite ISO-NE'de MRT 15 dakika olsaydı $50+1.000/(100\times0,25)+5=\$95$ olurdu. Ayrı örnek: SU \$100, NL \$50/h, $P^{\max}$ 10 MW, offer \$15, MRT 0,5 saat PJM ve ISO-NE'de **\$40**, SPP'de **\$45** verir.

**Yayımlanan veri.** Settle edilen LMP pricing çalıştırmasının değeridir ve F3'teki alanlardadır. SPP metninde dispatch fiyatı DLMP'dir. MISO her ikisini yayımlar (F11).

**Türkiye karşılığı.** GÖP blok teklifi ve Fark Tutarı. GÖP tersini yapar: maliyet blok fiyatına gömülür, blok paradoksal kabul edilebilir, açık diğer tarafa yazılır. Türkiye fiyatı düşük tutup yan ödeme yapar, fast-start fiyatlaması fiyatı yükseltip uplift'i kırpar.

#### F11. ELMP, ex-ante ve ex-post

**Ne üretir, kim öder.** MISO'da her nod ve aralık için iki fiyat üretir. Ex-ante dispatch eden SCED'den, ex-post SCED-Pricing'den gelir. **Settlement ex-post kullanır.**

**Formül.** Basitleştirilmiş SCED-Pricing ve convex hull fiyatı:

$$
\min\sum_r\sum_sc_{r,s}p_{r,s}+\sum_{r\in FSR}On_r\Big(\frac{SU_r}{N_r}+NL_r\Big)+\dots\quad\text{öyle ki}\quad0\le On_r\le1,\quad On_rMin_r\le p_r\le On_rMax_r
$$

$$
\lambda^{CH}=\arg\max_{\lambda}\Big\{\lambda D+\sum_g\min_{(u,p)\in X_g}\big[C_g(u,p)-\lambda p\big]\Big\}
$$

$N_r$ yukarı yuvarlanmış asgari çalışma (saat), $X_g$ ünitenin gerçek konveks olmayan uygulanabilir kümesi, $C_g$ maliyeti, $D$ yük (MW). Optimal maliyet ile bu maksimum arasındaki fark duality gap'tir.

**Kaynak.** BPM-002 r26 §4.3, §5, §5.1, Attachment B §7, §7.1.2, §7.2.1.1, §7.2.1.4 **[B]**. MS-OP-029 r59 **[B]**.

**Piyasalar arası fark.** MISO'da ex-ante ve ex-post ikisi de yayımlanır. PJM fiyatı tahmini koşullar ve son onaylı SCED çözümüyle LPC'de hesaplar. NYISO ex ante hesaplar. ISO-NE fiyatı State Estimator'ın aralık gerçekleşmesine dayandırır. SPP'de dispatch çözümü DLMP, pricing çözümü LMP verir. ERCOT'ta RDPA'nın karşı-gerçek çalıştırması bir pricing çalıştırmasına en yakın şeydir **[B, İ]**.

**Örnek.** F10: LP $On=0,2$, $p_F=20$, fiyat \$65 verir. Lagrangian dual üzerinde ızgara araması aynı \$65'i ve \$7.300 dual değeri bulur, gerçek maliyet \$9.100'dür, **duality gap \$1.800**. Canlı **[C]**: MISO 2026-11-01 DA, 2.628 nod × 24 saat, satırların yüzde 63,4'ünde ex-post ile ex-ante farklı, tüm satırlarda ortalama fark \$0,045, en büyük \$2,53. Yukarıdaki \$0,071 yalnız farklı olan satırların ortalamasıdır ($0,045/0,634$). `INDIANA.HUB` HE18 ex-ante \$68,27, ex-post \$68,36.

**Yayımlanan veri.** `YYYYMMDD_da_exante_lmp.csv`, `YYYYMMDD_da_expost_lmp.csv` **[C]**.

**Türkiye karşılığı.** K.PTF ve PTF benzer görünür ama mekanizma farklıdır. K.PTF itiraz süresi sonunda PTF olur ve yalnız işletmeci hatasında değişir. MISO'nun iki fiyatı bilerek iki ayrı optimizasyondan gelir.

#### F12. Lost opportunity cost

**Ne üretir, kim öder.** Dispatch'in pricing LMP'sinin haklı kılacağı noktanın altında tuttuğu kaynağa kredi üretir, böylece talimata uymayı sürdürür. PJM'de Operating Reserve kredisinin parçasıdır ve Operating Reserve ücretleriyle geri alınır.

**Formül.** PJM Dispatch Differential LOC, her 5 dakikalık aralık için:

$$
LOC=\max\big(R^{price}-R^{disp},\ 0\big)
$$

$$
R^{price}=Q^{exp}\,LMP-\int_0^{Q^{exp}}\text{offer},\qquad R^{disp}=\max\big(Q^{disp}LMP,\ Q^{meter}LMP\big)-\min\Big(\int_0^{Q^{disp}}\text{offer},\ \int_0^{Q^{meter}}\text{offer}\Big)
$$

$Q^{exp}$ LMP'de Desired MW, $Q^{disp}$ SCED set point, $Q^{meter}$ 5 dakikalık sayaç MW'ı. Tutarlar aralık bazındadır.

**Kaynak.** M28 Rev. 104 §5.2.9, PDF s. 60-61 **[B]**.

**Piyasalar arası fark.** PJM'in rezerv versiyonları ayrıdır: Synchronized Reserve LOC. NYISO'da DAMAP ve BPCG (S10, S12), MISO'da RSG ve RT_PV_MWP, SPP'de make-whole vardır.

**Örnek.** F10, LMP \$65. A 200 MW ister, dispatch 170 MW'ta tutar. $R^{price}=200\times65-200\times30=\$7.000$, $R^{disp}=170\times65-170\times30=\$5.950$, **LOC = \$1.050** saatlik eşdeğer, aralık başına \$87,50. F'nin make-whole'u $4.000-3.250=\$750$. Toplam \$1.800, duality gap'e eşittir.

| Fiyat | Yük öder | F make-whole | A LOC | Toplam uplift |
|---|---:|---:|---:|---:|
| \$30, dispatch | \$6.600 | \$2.500 | \$0 | \$2.500 |
| \$65, pricing | \$14.300 | \$750 | \$1.050 | \$1.800 |

Uplift \$700 düştü, yükün enerji faturası \$7.700 arttı. Fast-start fiyatlaması uplift'ten çok para taşır. Toplam uplift'in duality gap'e eşitliği bu tek örnekte görülür, bir ispat değildir.

**Yayımlanan veri.** Kredi settlement kalemidir, agrega rakam izleme raporundadır, ünite tutarı gizlidir.

**Türkiye karşılığı.** LOC yoktur. Aşağı talimat alan ünite PTF'den satmıştır ve enerji fazlasında $\min(\text{teklif},SMF)$, diğer yönlerde kendi teklifini öder (T2), yani spread'i kendisi tutar. En yakın kural GÖP bloğunun ÜFB'sidir, o da kaybı karşılar, kaçan kârı değil.

#### F13. Enerji ve rezervin birlikte optimizasyonu, kıtlık fiyatı

**Ne üretir, kim öder.** Birbirini yansıtan rezerv fiyatı ve LMP üretir. Bir MW enerji bir MW rezerve mal oluyorsa LMP rezervin değeri kadar yükselir. Yük bunu enerjide öder, rezerv satıcısı MCP alır.

**Formül.** Kapasite limitinde ikisini de taşıyan ünite, kapasite duali $\pi$:

$$
\lambda-c=\pi,\qquad MCP-\rho=\pi\quad\Longrightarrow\quad MCP=\rho+(\lambda-c)
$$

Kıtlıkta MCP talep eğrisi basamağı $V$'ye eşittir ve rezervden enerjiye geçen ünite için $\lambda=c+V-\rho$ olur. $c$ enerji teklifi, $\rho$ rezerv teklifi, $V$ eğri değeri, hepsi \$/MWh.

**Kaynak.** OA Sch. 1 §2.5(a) **[B]**. M11 Rev. 137 §2.9, §4.3.3 **[B]**. [Order 825](https://www.govinfo.gov/content/pkg/FR-2016-06-30/pdf/2016-15196.pdf) ve [18 CFR 35.28(g)(1)(iv)(A)](https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-18?part=35&section=35.28): kıtlık fiyatı "for any interval in which a shortage of energy or operating reserves is indicated during the pricing of resources for that interval" **[B]**. Tetik sayaç gerçeği değil, pricing çalıştırmasıdır. Bu yüzden PJM'de short görünen 2.330 RT SCED aralığından yalnız 102'si kıtlık fiyatı üretti.

**Piyasalar arası fark.** Tam talep eğrisi matematiği R1 ile R8 arasındadır. PJM basamak \$850 ve \$300, energy bileşeni tavanı \$3.700. MISO VOLL \$10.000. ISO-NE RCPF \$250, \$1.000, \$250, \$1.500, \$50. ERCOT 2025-12-05'ten beri eğimli ASDC, offer cap \$5.000 **[İ]**.

**Örnek (temsilî).** A \$20, 100 MW, en çok 30 MW rezerv. B \$50, 100 MW, en çok 20 MW rezerv. Rezerv talebi 25 MW \$850, 10 MW daha \$300.

| Yük | gA | gB | sA | sB | Rezerv | LMP | MCP | Okuma |
|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 150 | 85 | 65 | 15 | 20 | 35 | 50 | 30 | B marjinal; rezerv A'nın $50-20$ marjından gelir, teklif \$0 |
| 170 | 90 | 80 | 10 | 20 | 30 | 320 | 300 | \$300 basamağı kısa; $20+300$ |
| 178 | 98 | 80 | 2 | 20 | 22 | 870 | 850 | \$850 basamağı kısa; $20+850$ |

\$20'lik küçük bir ünite, kimse \$50'den fazla teklif etmeden \$870 fiyat koyar. PJM tavanı $2.000+2\times850=3.700$.

**Yayımlanan veri.** LMP kıtlığı her alanda taşır. Rezerv fiyatı ERCOT `/np4-188-cd/dam_clear_price_for_cap` içinde `MCPC` **[B]**, diğerleri R bölümünde.

**Türkiye karşılığı.** PFK ve SFK ayrı ihaledir (R12). Rezerv ile PTF arasında optimizasyon içi fırsat maliyeti bağı ve kıtlık adder'ı yoktur. Sıkışık saatte PTF 4.500 TL/MWh'te durur ve alışlar orantılı kesilir. En yakın Türk kıtlık sinyali dengesizlik tavan durumundaki 1,05 çarpanıdır.

#### F14. Offer cap ve floor

**Ne üretir, kim öder.** Fiyata girebilecek offer değerini belirler. Cap'in üstündeki ünite çalışabilir, fark make-whole ile geri alınır ve piyasa öder.

**Formül.**

$$
c^{LMP}_g=\min\Big(c_g,\ \max\big(1.000,\ \min(\hat c_g,\ 2.000)\big)\Big)
$$

$c_g$ sunulan artımsal offer, $\hat c_g$ doğrulanmış maliyet bazlı offer (\$/MWh). Doğrulanmış maliyet yoksa iç cap \$1.000'dir.

**Kaynak.** [Order 831, 81 FR 87770](https://www.govinfo.gov/content/pkg/FR-2016-12-05/pdf/2016-28320.pdf) **[B]**. M11 Rev. 137 §2.7.4, §2.9, PDF s. 74 **[B]**.

**Piyasalar arası fark.**

| ISO | Offer cap ve LMP cap | Offer floor |
|---|---|---|
| PJM | \$1.000, doğrulanmışsa \$2.000; kıtlıkta energy bileşeni tavanı \$3.700 **[B]** | M11 ve OA'da sayısal değer bulunamadı |
| MISO | \$1.000 yumuşak, \$2.000 sert; \$9.999,99'a kadar offer kabul edilir **[B]** | −\$500 **[B]** |
| NYISO | \$1.000, doğrulanmışsa \$2.000 **[B]** | −\$1.000 **[B]** |
| ISO-NE | \$1.000, doğrulanmışsa \$2.000 **[B]** | [−\$150](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_1/sect_i.pdf); External Transaction Floor aynı, Coordinated External Transaction için −\$1.000 **[B]** |
| SPP | Yürürlükte (v120, PDF s. 350): \$1.000 Safety-Net; doğrulanmış offer \$2.000'de **capped** ve üstü make-whole. v120a'daki "not capped for dispatch" bekleyen metindir **[B]** | −\$500 **[B]** |
| ERCOT | Sistem cap'i \$5.000, PNM 3 × CONE'u aşarsa \$2.000 ([16 TAC §25.509](https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-509)) **[B]** | Okunamadı |
| CAISO | Okunamadı | Okunamadı |

**Örnek (temsilî).**

| Offer | Doğrulanmış maliyet | Fiyata giren offer |
|---:|---:|---:|
| 850 | Yok | 850 |
| 1.500 | Yok | 1.000 |
| 1.500 | 1.350 | 1.350 |
| 1.800 | 1.900 | 1.800 |
| 2.400 | 2.400 | 2.000 |

Son satırda 100 MW ve bir saat için $100\times(2.400-2.000)=\$40.000$ LMP dışında geri alınır.

**Yayımlanan veri.** Offer'lar gecikmeli maskeli dosyalarda, cap'in etkisi fiyatta görünür.

**Türkiye karşılığı.** GÖP'te 4.500 TL/MWh (2026-11-01 kuruyla \$90,41), GİP'te $4.500\times(1+\min(k,l))=4.635$, taban 0. Kuralda cap puant ünitenin sabit maliyetinden gelir ve GÖP bir ayda 20 saat cap'e değerse yüzde 20 düşer, ama [Usul ve Esaslar](https://www.epias.com.tr/wp-content/uploads/2023/07/Gun-Oncesi-Piyasasinda-ve-Dengeleme-Guc-Piyasasinda-Asgari-ve-Azami-Fiyat-Limitlerinin-Belirlenmesine-Iliskin-Usul-ve-Esaslar.docx) geçici maddesi bu kuralı askıya alır **[B]**. Pratikte idari bir sayıdır: 2.700 (2023-07-04), 3.000 (2024-07-01), 3.400 (2025-04-05), 4.500 (2026-04-04) **[C]**. ABD cap'inden farkı, doğrulanmış maliyetle aşılabilir bir yol olmamasıdır.

#### F15. Maliyet bazlı offer

**Ne üretir, kim öder.** Rekabette ünitenin teklifinin ne olacağına dair bir referans üretir. PJM'de mitigasyon sonrası offer, diğerlerinde reference level olarak kullanılır.

**Formül.** PJM, ikinci dereceden ısı girdi eğrisi:

$$
IC(MW)=(2a\,MW+b)\times PF\times(TFRC+VOM),\qquad\text{Maliyet offer'ı}=IC+\min(0{,}10\,IC,\ 100)
$$

$IC\le2.000$ ise toplam 2.000'i aşamaz, $IC>2.000$ ise offer $IC$'dir. $a$ MMBtu/MW²h, $b$ MMBtu/MWh, $PF$ performance factor, $TFRC$ toplam yakıt maliyeti (\$/MMBtu), $VOM$ değişken işletme bakım (M15 örneğinde \$/MMBtu).

**Kaynak.** [OA Sch. 1 §6.4.2(a)(ii)](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oa.pdf), yürürlük 2026-05-26 **[B]**. [M15 Rev. 48](https://www.pjm.com/-/media/DotCom/documents/manuals/m15.pdf), yürürlük 2026-07-15, Attachment B.2 **[B]**.

**Piyasalar arası fark.** MISO beş yöntemli Reference Level kullanır (BPM-009 r25 §6.9), NYISO fırsat maliyetli reference level (MST §23.3.1), SPP katılımcı sunumlu Mitigated Energy Offer Curve, ERCOT mitigated offer cap **[İ]**.

**Örnek.** M15 birimi: $IC(50)=(2\times0{,}00156391\times50+9{,}6894)\times14{,}433=\$142,10$; burada $PF(TFRC+VOM)=14,433$ manuelin tablosundan geri çözüldü. Ardışık MW maliyeti $(27.381-11.476)/110=\$144,59$. Tavan: \$30 → \$33,00; \$142,10 → \$156,31; \$1.000 → \$1.100; \$1.500 → \$1.600; \$1.950 → \$2.000; \$2.300 → \$2.300.

**Yayımlanan veri.** Yayımlanmaz. Fuel Cost Policy ve maliyet offer'ı gizlidir.

**Türkiye karşılığı.** Kapasite mekanizmasının SMB ve DMB parametreleri (K20). Bunlar kapasite ödemesi için düzenleyici parametresidir, ünite offer'ını sınırlamaz. Türkiye'de ünite özel maliyet offer'ı yoktur.

#### F16. Üç pivotal tedarikçi testi

**Ne üretir, kim öder.** Her tedarikçi ve bağlayıcı kısıt için geçti/kaldı üretir. Kalan tedarikçinin kısıt için dispatch edilen üniteleri maliyet offer'ına düşer. Testten ödeme çıkmaz, ama o lokasyonda fiyat herkes için düşer.

**Formül.** Tedarikçiler etkin arza göre sıralanır, ilk ikisi her testte vardır:

$$
RSI3_j=\frac{\sum_{i=1}^{n}S_i-\sum_{i=1}^{2}S_i-S_j}{D},\qquad RSI3_j\le1{,}0\Rightarrow\text{kaldı}
$$

İlgili piyasa, $|dfax|$ eşiğini aşan ve şu koşulu sağlayan arzdır:

$$
\text{etkin maliyet}\le1{,}5\times\text{maliyet bazlı takas fiyatı},\qquad\text{Effective Cost}=\left|\frac{\text{Energy Price}+\text{Loss Price}+\text{Congestion Price}-\text{Incremental Cost}}{dfax}\right|
$$

$S_i$ etkin MW, $D$ kısıtı çözmek için gereken MW, $n$ tedarikçi sayısı, $dfax$ ünitenin kısıt üzerindeki dağılım faktörüdür.

**Kaynak.** OA Sch. 1 §6.4.1(e)-(f), yürürlük 2026-05-26, PDF s. 452 **[B]**. M11 Rev. 137 §3.4, PDF s. 95 ve §2.17, PDF s. 81 **[B]**. Denklem M11'de Regulation için yazılıdır, enerjiye uygulanması bizim okumamızdır. Effective Cost denklemini M11 "can be approximated" diye verir.

**Piyasalar arası fark.** Enerji TPS'i DA'nın ikinci aşamasında ve IT SCED'de, Regulation TPS'i ASO'da çalışır. MISO pivotal testi yalnız bir alan tanımlamak için kullanır: NCA, yılda 500 saatten çok bağlayıcı kısıt ve en az bir pivotal tedarikçi ister. ISO-NE yapısal ve davranışsal testi birleştirir (F17).

**Örnek (temsilî).** Sistem enerji fiyatı \$30, gereken 60 etkin MW. Birimler (sahip, MW, maliyet, dfax): A 200, \$70, 0,30; A 100, \$90, 0,30; B 150, \$75, 0,30; C 100, \$60, 0,30; D 80, \$66, 0,25; E 60, \$69, 0,25; F 40, \$60, 0,25; G 100, \$80, 0,02. G, dfax'ı yüzde 3'ün altında olduğu için düşer. Etkin maliyet sırası: C \$100, F \$120, A \$133,33, D \$144, B \$150, E \$156, A \$200. Kümülatif 30, 40, 100 MW olduğundan takas \$133,33, eleme \$200. Sahip bazında etkin arz A 90, B 45, C 30, D 20, E 15, F 10, toplam 210 MW.

| $j$ | Hesap | RSI3 | Sonuç |
|---|---|---:|---|
| C | $(210-90-45-30)/60$ | 0,750 | Kaldı |
| D | $(210-90-45-20)/60$ | 0,917 | Kaldı |
| E | $(210-90-45-15)/60$ | 1,000 | Kaldı, test "≤" |
| F | $(210-90-45-10)/60$ | 1,083 | Geçti |

A, B, C, D ve E cap'lenir, F cap'lenmez. Fiyat etkisi: F3 ağı, hat 1-3 limiti 200, hat 2-3 limiti 150 MW, yük bara 2'de 100, bara 3'te 380 MW, bara 3'te maliyeti \$55 olan 150 MW'lık C. Offer \$300 iken üretim 250, 200, 30 MW, LMP 20, 40, 300, yük \$118.000 öder. \$60,50'ye cap'lenince dispatch değişmez, bara 3 \$60,50 olur, fatura \$26.990'a iner.

**Yayımlanan veri.** PJM sonucu Markets Gateway'de katılımcıya gösterir. Monitor özeti: 2025'te RT marjinal ünite aralıklarının yüzde 16,0'ında marjinal ünitede yerel piyasa gücü vardı ([SOM Section 3](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec3.pdf)) **[İ]**.

**Türkiye karşılığı.** Yapısal test yoktur. Tek fiyat altında yerel pivotal konum fiyat değil, 1 kodlu talimat olarak görünür. Piyasa bozucu eylem yönetmeliği (2026-06-01) olay sonrası çalışır.

#### F17. Conduct ve impact testleri

**Ne üretir, kim öder.** İki test de kalınırsa offer'ın reference level veya default offer ile değiştirilmesini üretir. Ödeme doğmaz, mitige offer fiyatı belirler.

**Formül.** MISO Broad Constrained Area ve Narrow Constrained Area:

$$
\text{Conduct: }c_g>R_g+\min(3{,}00\,R_g,\ 100)\ \text{ ve }\ c_g\ge25;\qquad\text{Impact: }LMP^{as}-LMP^{mit}>\min(2{,}00\,LMP^{mit},\ 100)
$$

$$
T^{NCA}=\frac{\text{Net Annual Fixed Cost}}{\text{Constrained Hours}},\qquad\text{Constrained Hours}\le2.000
$$

ISO-NE:

$$
\text{Genel, yalnız pivotal tedarikçi ve RT: }c>R+\min(3R,100),\ c\ge25;\quad\Delta LMP>\min(2\,LMP,100)
$$

$$
\text{Constrained area: }c>R+\min(0{,}5R,25);\quad\Delta LMP>\min(0{,}5\,LMP,25)
$$

$R_g$ reference level (\$/MWh), Net Annual Fixed Cost yeni peaker'ın piyasa ve kapasite geliri sonrası sabit maliyeti (\$/MW-yıl), Constrained Hours önceki 12 ay. ISO-NE'de bir kaynak RT'de bağlayıcı kısıtın ithalat kısıtlı tarafındaysa, DA'da nod LMP'si hub'ı \$25'ten fazla aşıyorsa constrained area içindedir. Yüzde impact satırının tabanı mitige fiyat varsayımıdır, III.A.5.3 ve III.A.5.4 okunmadı.

**Kaynak.** [BPM-009 r25](https://cdn.misoenergy.org/BPM-009%20Market%20Monitoring%20and%20Mitigation49600.zip), yürürlük 2026-07-09, §6.4, §7.1, §7.2, §8.1, PDF s. 34-35, 47, 50 **[B]**. [ISO-NE Appendix A](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_append_a.pdf) III.A.5.2.1, III.A.5.2.2, III.A.5.5.1, III.A.5.5.2, yürürlük 2026-10-22, ER26-3176-000 **[B]**. NYISO MST §23.3.1.2.1.1, §23.3.2.1.1 **[B]**. SPP §8.2.2.3, §8.2.2.7, §8.2.2.9 **[B]**.

**Piyasalar arası fark.** NYISO genel eşiği MISO ile aynıdır. SPP'de yerel piyasa gücü kapısından geçen kaynakta conduct, Mitigated Offer'ın yüzde 25 üstü (Frequently Constrained Area'da yüzde 17,5), impact \$25'tir; v120a'nın "yüzde veya \$5" metni bekleyen metindir. PJM'de conduct testi yoktur. ISO-NE pivotal kapısıyla iki aile arasında bir melezdir. SPP en sıkı eşik değildir: ISO-NE constrained area çizgisi $R>\$100$ üstünde, impact çizgisi LMP \$50'nin altında daha sıkıdır. ERCOT iki adımlıdır: önce yalnız rekabetçi kısıtlarla geçiş, sonra offer ilk geçiş fiyatı ile mitigated offer cap'in büyüğüne sınırlanır **[İ]**.

**Örnek (temsilî).** F16'nın cebi, reference \$55. BPM-009'un kendi örneği: reference \$32 için \$128, \$35 için \$135 conduct çizgisidir.

| Kural | Offer | Conduct çizgisi | Impact | Impact çizgisi | Sonuç | Bara 3 LMP |
|---|---:|---:|---:|---:|---|---:|
| MISO geniş | \$300 | \$155 | \$245 | \$100 | \$55'e mitige | \$55,00 |
| MISO geniş | \$150 | \$155 | \$95 | \$100 | Kalır | \$150,00 |
| SPP, FCA değil | \$300 | \$68,75 | \$245 | \$25 | Mitige | \$55,00 |
| SPP, FCA | \$300 | \$64,625 | \$245 | \$25 | Mitige | \$55,00 |
| ISO-NE genel | \$150 | \$155 | \$95 | \$100 | Kalır | \$150,00 |
| ISO-NE constrained | \$150 | \$80 | \$95 | \$25 | \$55'e mitige | \$55,00 |
| PJM, TPS'ten kaldı | \$300 | Yok | Yok | Yok | Maliyet + %10 | \$60,50 |

\$55'te dispatch de değişir: B çıkar, A 350, C 130 MW olur, yük \$24.650 öder. \$150'de yük \$61.000 öder. MISO NCA örneği: net sabit maliyet \$75.000/MW-yıl ve 1.500 saatte eşik \$50, 2.000 saat sınırında \$37,50.

**Yayımlanan veri.** Mitigasyon ünite bazında gizlidir. ERCOT shadow price kaydında `CCTStatus` kısıtın rekabet testini gösterir **[B]**.

**Türkiye karşılığı.** [Karar 14910](https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-9.pdf): hidro dışı santralde bir yöndeki en yüksek ve en düşük offer farkı en düşük yukarı veya en yüksek aşağı offer'ın yüzde 50'sini aşamaz, yani $\max YALTF-\min YALTF\le0{,}5\min YALTF$ **[B]**. Offer'ı maliyetle değil aynı santralin başka offer'ıyla ölçer, impact testi yoktur, GÖP'e uygulanmaz.

#### F18. Negatif LMP

**Ne üretir, kim öder.** Sıfır altı fiyat üretir. O noktada enjekte eden üretici piyasaya öder, çeken yük para alır.

**Formül.** Yeni bir formül gerekmez. Aynı kimliğin üç yolu:

$$
(1)\ LMP_i=c_m<0\qquad(2)\ \sum_kS_{i,k}\mu_k>\lambda\qquad(3)\ \mu_k=\text{ceza faktörü}
$$

Eşit reaktanslı üçgende tek bağlayıcı kısıtla $LMP_1=2LMP_2-LMP_3$.

**Kaynak.** Floor'lar F14'tedir. Ceza faktörleri: PJM M11 §2.17, PDF s. 81: DA dispatch \$30.000, DA pricing \$2.000, RT iki çalıştırma \$2.000 **[B]**. NYISO MST §17.1.4: \$200, \$350, \$600, \$1.500, \$2.500, \$4.000 altı basamaklı ve Identified Facilities için \$100, \$250 iki basamaklı eğri **[B]**. ISO-NE Minimum Generation Emergency'de fiyatlar Energy Offer Floor'a çekilir (MR1 III.2.5(c)) **[B]**. Potomac: ERCOT'ta 2025 RT kapasitesinin yüzde 35'i \$0 veya altında teklif edildi, nedeni PTC **[İ]**.

**Piyasalar arası fark.** Floor offer'ı bağlar, LMP'yi bağlamaz.

**Örnek (temsilî).** Yol 1: yük 1.100, esnemeyen nükleer 900 MW, rüzgâr −\$25, gaz +\$25: rüzgâr 200 MW, LMP −\$25, nükleer −\$22.500 alır. Varsayımsal \$30 kredide rüzgâr net +\$5 kazanır. Yol 2: W bara 1 \$5, B bara 2 \$15, C bara 3 \$40, yük bara 3'te 400 MW, hat 1-3 limiti 100 MW. B 300 MW'a, C 100 MW'a çıkar. $15=40-\tfrac13\mu$ ile $\mu=75$, bara 1 $=40-\tfrac23\times75=$ **−\$10**. Bütün offer'lar pozitiftir. Yol 3: $\mu=\$2.000$, shift factor 0,40, MEC \$30 ise LMP $30-800=$ **−\$770**, her floor'un altındadır. Canlı **[C]**: MISO 2026-11-01 DA'da 193 negatif nod-saat, en düşük −\$22,09; ISO-NE 2026-11-02 DA'da yok.

**Yayımlanan veri.** Aynı fiyat alanları. Negatif değerde bayrak yoktur, yükleyici bunu hata saymamalıdır.

**Türkiye karşılığı.** PTF ve SMF 0'ın altına inemez. Pozitif dengesizlik fiyatı ise formülle negatif olur: $\min(NPTF,SMF_P)<V$ ise fazla taraf $B(1+l)$ öder. 2026-11-01 09:00'da PTF 1.995, SMF 0 iken −106 TL/MWh **[C]**. Fark: fazlalık ne kadar derin olursa olsun sabit 106 TL'dir ve GÖP'te tüketiciye para ödenmez.

#### F19. Zaman indeksi ve 25 saatlik gün

**Ne üretir, kim öder.** Her fiyatın UTC anını üretir. Yanlış indeks fiyatı sessizce bir saat kaydırır ve bütün settlement'ı bozar.

**Formül.** MISO, tarih $d$, saat sonu $h$, yılın her günü:

$$
t^{UTC}_{start}=d+(h-1)\text{ h}+5\text{ h},\qquad t^{UTC}_{end}=t^{UTC}_{start}+1\text{ h}
$$

ISO-NE saat etiketi yerel Eastern'dır ve tekrar eden saat `02X` olur. Etiket DST fold ile çözülmelidir, `int(hour)` ile değil.

**Kaynak.** Canlı dosyalar **[C]**. BPM-002 PDF s. 25: kapı saatleri EPT, dosya saatleri EST **[B]**. Alan adları [gridstatus](https://github.com/gridstatus/gridstatus) **[İ]**.

**Piyasalar arası fark.** ISO-NE: DST bitiş günü 25 saat, `02X`. MISO: yıl boyu EST, 24 saat. PJM `datetime_beginning_utc`, SPP `GMTInterval`, CAISO `INTERVALSTARTTIME_GMT`, NYISO `Time Zone` kolonu, ERCOT `RepeatedHourFlag`.

**Örnek (canlı).** MISO HE18, 2026-07-15, 17:00-18:00 EST yani 18:00-19:00 EDT: yazın MISO HE18, PJM ve ISO-NE'nin HE19'udur. ISO-NE `.H.INTERNAL_HUB` 2026-11-01: HE01 \$40,33, HE02 \$37,10, HE02X \$39,49, HE03 \$39,33. O günün dosyası 30.175 satırdır, bu tekrar değil doğru sayıdır **[C]**.

**Yayımlanan veri.** Yukarıdaki alanlar ve raporun kimlik tablosu.

**Türkiye karşılığı.** PTF ve SMF tek sabit ofsette çalışır, dashboard damgası `+03:00` taşır **[C]**. DUY Art. 60(5) 23 ve 25 saatlik kuralları kâğıtta tutar.

#### T1. PTF: GÖP takası

**Ne üretir, kim öder.** EPİAŞ DUY Art. 58 ile 60 gereği saatlik tek fiyat üretir. Tek geçici fiyat (KPTF) bölge limitleri yok sayılarak hesaplanır, akış sığarsa NPTF olur.

**Formül.** Model karma tamsayılı ikinci dereceden programdır (MIQP). Metin amaç fonksiyonunu sözle verir, aşağıdaki yazım bizimdir:

$$
\max_{x,y,z,p}\ \sum_t\sum_{o}\text{Fazla}_{o,t}(x_{o,t})+\sum_by_b\,\text{Fazla}_b+\sum_f\sum_tz_{f,t}\,\text{Fazla}_{f,t}
$$

Kısıtlar: (a) her dönemde arz = talep, (b) saatlik teklif $p_t$'deki doğru üzerinde eşleşir, (c, d) blok hep ya da hiç ve bağ kuralı, (e, f) esnek hep ya da hiç ve en çok bir başlangıç, (g) fiyatı uygun blok kabul edilmek zorundadır:

$$
P_b\le\frac{\sum_t\delta_{bt}\,p_t\,Q_{bt}}{\sum_t\delta_{bt}\,Q_{bt}}\ \Rightarrow\ y_b=1,
$$

alışta aynası, (h) esnek için aynısı. Kesinti Oranı $=(Talep(P_{\max})-Arz(P_{\max}))/Talep(P_{\max})$. $x$ saatlik kabul, $y_b$ blok kabulü, $z$ esnek başlangıç, $p_t$ fiyat, $P_b$ blok fiyatı (TL/MWh), $Q_{bt}$ blok miktarı, $\delta_{bt}$ saat göstergesidir.

**Kaynak.** [EPİAŞ PTF yöntemi](https://www.epias.com.tr/wp-content/uploads/2025/03/Gun-Oncesi-Elektrik-Piyasasi-PTF-Belirleme-Yontemi.pdf), revizyon 2025-02-20 **[B]**. [DUY](https://www.mevzuat.gov.tr/MevzuatMetin/yonetmelik/7.5.12985.pdf) Art. 58-60 **[B]**.

**Örnek (temsilî).** $S(p)=10.000+4p$, $D_1=26.000-p$, $D_2=27.000-p$. Blok iki saatte 1.000 MWh, 3.150 TL. Esnek 500 MWh, 3.050 TL.

| Blok | Esnek | PTF 1 | PTF 2 | Blok ağırlıklı PTF | Fazla (TL) | Rule g, h |
|---|---|---:|---:|---:|---:|---|
| Hayır | Yok | 3.200 | 3.400 | 3.300 | 163.750.000 | İkisi de kalır |
| Hayır | S1 | 3.100 | 3.400 | 3.250 | 163.800.000 | g kalır |
| Hayır | S2 | 3.200 | 3.300 | 3.250 | 163.900.000 | g kalır |
| Evet | Yok | 3.000 | 3.200 | 3.100 | 163.850.000 | h kalır |
| Evet | S1 | 2.900 | 3.200 | 3.050 | 163.800.000 | Geçer |
| **Evet** | **S2** | **3.000** | **3.100** | **3.050** | **163.900.000** | **Seçilir** |

S1 için: $10.000+4p+1.000=26.000-p$, $p=3.000$. Blok paradoksal kabul edilir: $1.000(3.000-3.150)+1.000(3.100-3.150)=-200.000$ TL. "Blok yok, esnek S2" fazlada eşittir ama 3.150 < 3.250 olduğundan rule g yasaklar. Bu 200.000 TL Fark Tutarı olur (S17).

**Yayımlanan veri.** `mcp`, `interim-mcp`, `supply-demand`, `dam-block-*`, `dam-flexible-*`, `dam-diff`.

**ABD karşılığı.** F1, F2 ve F3. ABD tasarımında fiyat bir kabul kuralı gerektirmez, ama konveks olmama uplift olarak geri gelir.

#### T2. SMF ve talimat ödemesi

**Ne üretir, kim öder.** TEİAŞ dönem bitiminden sonra 4 saat içinde SMF ve sistem yönünü üretir. Talimat ödemesi bu fiyata bağlıdır.

**Formül.** Art. 101 ve 109, enerji açığında:

$$
NTH=\Big|\sum YALM-\sum YATM\Big|,\qquad SMF=\min\Big\{p:\ \sum_{o:\,p_o\le p}q_o\ge NTH\Big\}
$$

Fazlada en yüksek aşağı offer'dan başlanır ve NTH'yi karşılayan en düşük fiyat alınır, dengede $SMF=NPTF$. NTH'ye 0, 1 ve 2 etiketli talimatların hepsi girer, yani kısıt talimatı SMF'yi hareket ettirir. Ödeme Art. 103 ve 106:

$$
YALF=\begin{cases}\max(YALTF,\ SMF)&\text{enerji açığı}\\YALTF&\text{denge veya fazla}\end{cases}\qquad YATF=\begin{cases}\min(YATTF,\ SMF)&\text{enerji fazlası}\\YATTF&\text{denge veya açık}\end{cases}
$$

$YALM$, $YATM$ yük alma ve atma miktarı (MWh), $YALTF$, $YATTF$ offer fiyatı (TL/MWh). Bu ödeme kuralı etiket ayırmaz, yani "1 kodlu talimat teklif fiyatından ödenir" genellemesi yanlıştır. Bir offer'ın SMF'yi belirlemesi için talimat alması gerekmez (Art. 109(2)), 2026-10-19'dan beri Art. 72(3) kapsamındaki talimatsız soğuk veya sıcak yedek offer'ları hariçtir. Teslim edilmeyen talimat için ikinci fiyat YGSMF hesaplanır (Art. 102/A, 105/A). Acil talimat dönemin en yüksek yukarı veya en düşük aşağı fiyatından, yoksa geçen ayın ortalama offer'ından hesaplaşır (Art. 75(2)).

**Kaynak.** DUY Art. 68, 70, 75, 78, 101, 103, 106, 109 ve [RG 33405](https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-2.pdf) **[B]**.

**Örnek (temsilî).** Nihai PTF 3.000. Yukarı yığın A 3.100 × 100, B 3.200 × 150, C 3.350 × 200, D 3.600 × 300. Kabul: A 100, B 150, C 100, kısıt için D 50; aşağı Z 2.900'de 120. $\sum YALM=400$, $\sum YATM=120$, açık, NTH = 280. Yığın 100, 250, 450: NTH C içinde, **SMF = 3.350**. Yalnız 0 etiketiyle NTH 230 ve SMF 3.200 olurdu. A, B, C 3.350 alır, D kendi 3.600'ünü alır, Z kendi 2.900'ünü öder. Yön değişince: SMF 2.500 fazlada aşağı offer 2.900 öder 2.500, aşağı offer 2.400 öder 2.400; fazlada yukarı offer 3.100 alır 3.100.

**Yayımlanan veri.** `smp`, `smp-dir`, `bpm-up`, `bpm-down`. Canlı 2026-11-01: 09:00'da SMF 0, PTF 1.995; 15:00'te SMF 3.634, PTF 3.191 **[C]**.

**ABD karşılığı.** F2, F3. ABD RT'de tek nodda tek fiyat öder, Türkiye SMF ile kendi offer'ını karıştırır.

#### T3. AOF: GİP ağırlıklı ortalaması

**Ne üretir, kim öder.** GİP kontratı başına hacim ağırlıklı fiyat üretir. Kimse bu fiyattan ödemez, referans olarak yayımlanır.

**Formül.** $AOF_c=\sum_ip_iq_i/\sum_iq_i$. $p_i$ işlem fiyatı (emir defterine önce giren emrin fiyatı, Art. 66/F), $q_i$ lot (0,1 MWh).

**Kaynak.** [Karar 14968, satır 16](https://www.resmigazete.gov.tr/eskiler/2026/10/20261020-12.pdf) **[B]**.

**Örnek (temsilî).** 100 lot 3.000, 300 lot 3.100, 100 lot 2.950: $(300.000+930.000+295.000)/500=3.050$, hacim 50 MWh, eptr2 TAD değeri 60 **[C]**.

**Yayımlanan veri.** `wap`, `idm-log`.

**ABD karşılığı.** Yoktur. Sürekli intraday piyasa bulunamadı.

#### F20. Aynı ağ, iki tasarım: tek bölge ve redispatch, LMP

**Ne üretir, kim öder.** Yan yana para akışı üretir. PTF tarafında bütün enerji tek fiyattan satılır, redispatch toplumsallaşır. LMP tarafında fiyat nodaldır, congestion fazlası hak sahibine gider.

**Formül.** $\Delta F$ aşımını $a$'dan $b$'ye $x$ MW kaydırarak gidermenin hacmi ve maliyeti:

$$
x=\frac{\Delta F}{S_{a,k}-S_{b,k}},\qquad\text{Kısıt maliyeti}=x\,(O^{up}_b-O^{dn}_a)
$$

$O^{up}$ yukarı, $O^{dn}$ aşağı offer (birim fiyat).

**Kaynak.** F3, F5, T1, T2 ve Türk `congestion-cost` tanımı (1 kodlu talimatların toplam maliyeti) **[B]**.

**Piyasalar arası fark.** GÖP fazla maksimize eder, ABD DA maliyet minimize eder. GÖP MIQP'dir, ABD MILP ve LP. Fiyat birinde karar değişkeni, ötekinde dual. GÖP'te şebeke yok, ABD'de contingency'lerle tam ağ var. Taahhüdü GÖP'te katılımcı, ABD'de ISO yapar. Kayıp fiyatta değil İSKK'dadır, ABD'de marjinal bileşendir. Rezerv ayrı ihale, ABD'de birlikte optimizasyon.

**Örnek (temsilî).** F3 ağı, offer'lar karşılaştırma için \$. Tek bölge: A 400 MW'ın tamamını \$20'den temizler. Hat 1-3 akışı $\tfrac23\times400+\tfrac13\times(-100)=233,33$, yani 33,33 MW aşım. Bir MW'ı 1'den 2'ye taşımak aşımı $\tfrac23-\tfrac13$ kadar azaltır, $x=100$ MW. B \$40'tan 100 MW alır, A \$20'den 100 MW geri alır, kısıt maliyeti \$2.000. Net yukarı eksi aşağı 0 olduğundan sistem dengededir ve SMF = PTF = 20.

| Kalem | Tek bölge + redispatch | LMP |
|---|---:|---:|
| A geliri | \$6.000 | \$6.000 |
| B geliri | \$4.000 | \$4.000 |
| Yük enerji faturası | \$8.000 | \$22.000 |
| Toplumsallaşan kısıt | \$2.000 | \$0 |
| Hak sahibine rant | \$0 | \$12.000 |
| Üretim maliyeti | \$10.000 | \$10.000 |

Üretim maliyeti aynıdır, para akışı değildir. Haklar yüke dönerse yükün net faturası LMP'de de \$10.000 olur. A'nın aşağı offer'ı PTF'nin altındaysa A, LMP'nin vermeyeceği bir marj tutar.

**Yayımlanan veri.** `mcp`, `congestion-cost`, `bpm-up`, `bpm-down`, `zero-balance`; karşısında F3 dosyaları.

**Türkiye karşılığı.** Bu hesabın kendisi karşılaştırmadır. Konum sinyali Türkiye'de KGÜP, talimat ve şehir bazlı `congestion-cost` içinde kalır.

#### F21. SMF yığını ile RT dual'ı

**Ne üretir, kim öder.** SMF net dengeleme ihtiyacını fiyatlar, RT LMP her MW'a aynı nodal fiyatı öder.

**Formül.** T2'deki SMF tek barada şu LP'nin dualidir:

$$
\min_{0\le x_o\le q_o}\ \sum_op_ox_o\quad\text{öyle ki}\quad\sum_ox_o=NTH\quad(\lambda)
$$

**Kaynak.** Art. 109 **[B]**, OA Sch. 1 §2.5, BPM-002 §5.1.1.4 **[B]**.

**Piyasalar arası fark.**

| | SMF | ABD RT LMP |
|---|---|---|
| Hesap | Teslimattan sonra, 4 saat içinde | 5 dakikada bir |
| Yöntem | NTH'de yığın okuma | LP duali |
| Fiyat için talimat gerekir mi? | Hayır | Optimizasyonda ve marjinal olmalı |
| Dönem | Saat, DGP en erken 2027'de 15 dk | 5 dk |
| Ödeme | SMF veya kendi offer'ı, yöne göre | Nodda tek fiyat |
| Kısıt eylemi | NTH'ye girer, ödemede ayrı etiket yok | Fiyatın içinde |
| Sapma | Kama ve KÜPST | RT LMP, kama yok |

**Örnek.** T2'nin yığını, NTH 280. Yığın okuması 3.350 verir, LP duali de 3.350 verir, MW'lar 100, 150, 30, 0 olur. Fiyatta anlaşırlar, ödeme ve MW'ta ayrılırlar: T2'deki gerçek talimatlarda C 100 ve D 50 MW'tır, D kendi 3.600'ünü alır. Ağı olan bir LP bunu shadow price ve D'nin nodunda daha yüksek LMP ile açıklardı.

**Yayımlanan veri.** T2 ve F3.

**Türkiye karşılığı.** ABD'li bir okur için kısa yol: SMF, tek nodlu, olay sonrası, karışık ödeme kurallı bir SCED fiyatıdır.

### Settlement: ABD'de iki satırlı hesap, Türkiye'de kamalı dengesizlik

Doğrulanan her ISO aynı iki satırlı hesabı yürütür: DA pozisyonu DA fiyatından, gerçekleşen eksi DA pozisyonu RT fiyatından. 100 satıp 94,6 üreten santral 100'ün parasını DA'dan alır, 5,4'ü RT'den geri alır. Ayrı bir dengesizlik fiyatı yoktur. "Dengesizlik" kelimesi Türk okuru yanıltır: ABD'de RT artıkların hesaplaştığı ayrı bir piyasa değil, ikinci piyasanın kendisidir ve sapma ISO'nun herkese ödediği fiyatla işlem görür.

#### S1. Üretici

**Ne üretir, kim öder.** Üreticinin saatlik net enerji gelirini üretir. ISO settlement'ı öder, balancing terimi negatifse tahsil eder.

**Formül.** Kredi olarak genel biçim:

$$
Net_{g,h}=q^{DA}_{g,h}\,\lambda^{DA}_{g,h}+\sum_{i=1}^{12}\big(q^{RT}_{g,i}-q^{DA}_{g,h}\big)\,\lambda^{RT}_{g,i}\,\frac{1}{12},\qquad\lambda=\pi^E+\pi^C+\pi^L
$$

PJM aynı şeyi çekiş eksi enjeksiyon için, her bileşene bir satır olarak ücret biçiminde yazar:

$$
\text{Balancing Spot Market Energy Charge}_i=\frac{(W^{RT}_i-W^{DA}_i)\,\pi^{E,RT}_i}{12}-\frac{(I^{RT}_i-I^{DA}_i)\,\pi^{E,RT}_i}{12}
$$

$q^{DA}_{g,h}$ DA'da temizlenen MWh, 12 aralığa düz yayıldığı için MW gibi okunur. $q^{RT}_{g,i}$ aralık ortalaması MW. $\lambda$ \$/MWh. $1/12$ aralık başına saattir ve MW × \$/MWh'i \$'a çevirir. $W$ çekiş, $I$ enjeksiyon (MW). $\pi^E,\pi^C,\pi^L$ sistem enerjisi, congestion ve kayıp bileşenleridir.

**Kaynak.** [M28 Rev. 104](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf), yürürlük 2026-03-01, §1A.1, §3.8, §8.2.1, PDF s. 28-29, 90-91 **[B]**.

**Piyasalar arası fark.**

| ISO | Yazılı biçim | İşaret | Fark |
|---|---|---|---|
| PJM | Enerji, congestion, kayıp için üç satır | Ücret pozitif | Üretici saatlik veya 5 dk sayaç sunabilir **[B]** |
| MISO | DA: `DA_ASSET_EN_HR` $=\sum_{CN}[\text{DA\_ASSET\_VOL}\times\text{DA\_LMP\_EN}+\text{DA\_ESR\_REBATE}]$. RT: `RT_ASM_NXE_CPN` $=\sum_i[(\text{NXE}_i+\text{SCHD\_OFFSET\_VOL})\,\text{RT\_LMP\_EN\_INT}/12](-1)+\dots$ | Ücret pozitif, arz negatif | Üretici RT enerjisi `RT_ASSET_EN` içinde değildir, `RT_ASM_NXE` ve `RT_ASM_EXE` içindedir **[B]** |
| SPP | `#RtEnergy5minAmt` $=\text{RtLmp5minPrc}\times[(\text{RtBillMtr}-\text{DaClrd})+(\text{RtToaBillMtr}-\text{DaToaClrd})-\sum_t\text{RtEnFin}]/12$ | Ücret pozitif | Tek LMP satırı; ikili program tutarın içinde netleşir **[B]** |
| NYISO | $(\min(AE_{iu},RTS_{iu})-DAS_{hu})\times LBMP^{RT}_{iu}\times S_i/3600$; LBMP negatifse veya rezerv pickup'ta $\min$ yerine $AE_{iu}$ | Kredi pozitif | Ödeme RT program artı Compensable Overgeneration ile sınırlı **[B]** |
| ISO-NE | Lokasyon bazlı Real-Time Adjusted Net Interchange Deviation × her LMP bileşeni | Üretim pozitif | Settlement aralığı 5 dk **[B]** |
| ERCOT | Doğrulanmadı | | 15 dk **[İ]** |
| CAISO | Üç katman, S4 | Belgeye göre değişir | BPA aktarımı **[İ]** |

Kaynaklar: [MS-OP-029 r59](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip) B.1.4, D.1, D.25; [SPP Guide 3.1](https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip) §2.6, §2.7.1, yayım 2026-09-18; NYISO MST §4.5.2.1.1-2; MR1 III.3.2.1(d),(g).

**Örnek (temsilî, PJM biçimi).** Santral 100 MW'ı DA'da \$50,00'dan temizledi (energy 46, congestion 3, loss 1), sonra fiyat yükselirken programın altında kaldı.

1. DA kredisi: $100\times50,00=\$5.000,00$.
2. Balancing aralık aralık $(q^{RT}_i-100)\lambda_i/12$. Örneğin 6. aralık: $(85-100)\times75/12=-\$93,75$. 12 aralık toplamı −\$372,92.
3. Bileşene göre: energy −\$307,50, congestion −\$60,00, loss −\$5,42. Toplam aynı.
4. Net $5.000,00-372,92=$ **\$4.627,08**, sayaçlı 94,583 MWh için \$48,92/MWh.
5. Tarifelerin kendi işaretiyle aynı tutar MISO, SPP ve PJM'de +\$372,92 ücret, NYISO ve ISO-NE'de −\$372,92 negatif kredidir. Bir veri ürünü ISO başına işaret ve ücret tipi haritası taşımalıdır.

**Yayımlanan veri.** PJM fatura satırları "Spot Market Energy (Day-ahead)", "(Balancing)", "Transmission Congestion", "Transmission Losses" ([M29](https://www.pjm.com/-/media/DotCom/documents/manuals/m29.pdf)) **[B]**. MISO `DA_ASSET_EN`, `RT_ASM_NXE`, `RT_ASM_EXE` **[B]**. Tutarlar her yerde katılımcıya özeldir, kamuya açık olan fiyattır. Canlı kimlik kontrolü **[C]**: ISO-NE 2026-10-30 DA 28.968 satırda bir sent üstünde hata yok; MISO 2026-10-30 ex-ante HE18'de üç hub için LMP − MCC − MLC hep 69,68.

**Türkiye karşılığı.** GÖP satışı ve EDT (T4). Üç fark var. ABD her sapmaya tek fiyat uygular, Türkiye fazlaya ve açığa iki ayrı fiyat. ABD 5 dakikada nodal, Türkiye saatlik ulusal hesaplaşır. Türkiye sapmayı dengeden sorumlu tarafın net pozisyonunda ölçer, ABD bara veya varlık bazında.

#### S2. Load-serving entity

**Ne üretir, kim öder.** LSE'nin saatlik enerji faturasını üretir, LSE ISO'ya öder.

**Formül.**

$$
Cost_{L,h}=D^{DA}_h\,\lambda^{DA}_{z,h}+\sum_{i=1}^{12}\big(D^{RT}_h-D^{DA}_h\big)\,\lambda^{RT}_{z,i}\,\frac{1}{12},\qquad D^{RT}_h=(1-\phi_{EDC,h})\,Q^{InSchedule}_h
$$

$D^{DA}_h$ temizlenen talep ve decrement bid MWh'i, $D^{RT}_h$ kayıptan arındırılmış RT yük MWh'i, $\phi_{EDC,h}$ boyutsuz kayıp faktörü (toplam iletim kaybı bölü kayıp dahil toplam yük), $Q^{InSchedule}_h$ kayıp dahil yük sorumluluğu (MWh), $\lambda_z$ yük agregası veya zone LMP'sidir. Kayıp arındırılır, çünkü LMP zaten kayıp bileşeni taşır.

**Kaynak.** M28 Rev. 104 §1A.1, §3.4, §3.8, PDF s. 18, 24-29 **[B]**.

**Piyasalar arası fark.** PJM'de saatlik miktar 5 dakikalık fiyatlara düz yayılır, yani yük saatin basit ortalamasını öder. MISO `RT_ASSET_EN_HR` $=\sum_{CN}[\text{RT\_ASSET\_VOL}\times\text{RT\_LMP\_EN}+\text{FOA\_LOAD\_ADJ}]$, hacim × saatlik fiyat. SPP üreticiyle aynı satır, 5 dakikalık determinant. NYISO $(AEW_{icz}-DAS_{hcz})\,LBMP^{RT}_{iz}\,S_i/3600$, RTD aralığı ve Load Zone. ISO-NE 5 dakikalık sayacı olan Load Asset'te aralık bazında, saatlik sayaçta düz profil **[B]**.

**Örnek (temsilî, PJM).** InSchedule 1.060 MWh, faktör 0,02: $D^{RT}=0,98\times1.060=1.038,80$. DA $1.000\times52,00=\$52.000,00$. Balancing 38,8 MWh × \$60,25 ortalama = \$2.337,70. Toplam **\$54.337,70**, yani \$52,31/MWh, RT ortalaması \$60,25'e karşı. İkinci örnek, saat içi yük şekliyle: DA 300 MW \$60,00; RT yük 298 ile 318 MW arasında, saatlik ortalama 308,6667 MW; RT fiyat 12 aralık ortalaması \$74,00. Doğrusu düz yük: $(308,6667-300)\times74=$ **\$641,33**, net **\$18.641,33**. Her aralığın MW'ını kendi fiyatıyla çarpmak \$697,92 verir ve faturayı \$56,58 şişirir. PJM yükü yük ağırlıklı \$74,18'i değil basit ortalamayı öder.

**Yayımlanan veri.** S1 satırları, ayrıca "Transmission Losses credits" ve FTR kredileri. Zone fiyatı F7.

**Türkiye karşılığı.** Tedarikçinin GÖP alışı ve UEÇM farkının dengesizlikten hesaplaşması. ABD LSE'si kama ödemez: eksik alım tam RT fiyatına mal olur, ikinci maliyet uplift üzerinden gelir (S13). Türk tedarikçinin tahmin hatası 2027-01-01'den itibaren KÜPST'e de girer (T5).

#### S3. Virtual işlemci

**Ne üretir, kim öder.** RT'de otomatik kapanan DA pozisyonunun kârını üretir. Arkasında varlık yoktur. INC DA'da satar, RT'de geri alır. DEC DA'da alır, RT'de geri satar.

**Formül.**

$$
\Pi^{INC}=\sum_h\Big[q_h\lambda^{DA}_{n,h}-\sum_iq_h\lambda^{RT}_{n,i}\tfrac{1}{12}\Big]-\text{uplift},\qquad\Pi^{DEC}=\sum_h\Big[\sum_iq_h\lambda^{RT}_{n,i}\tfrac{1}{12}-q_h\lambda^{DA}_{n,h}\Big]-\text{uplift}
$$

MISO ve SPP işaretli hacimle iki ücret tipi yazar:

$$
\text{DA\_VIRT\_EN\_HR}=\sum(\text{DA\_VSCHD}\times\text{DA\_LMP\_EN}),\qquad\#\text{RtVEnergy5minAmt}=\Big(\text{RtLmp5minPrc}\times\sum_t\frac{\text{DaClrdVHrlyQty}}{12}\Big)(-1)
$$

$q_h$ nod $n$'de temizlenen virtual MWh'tir.

**Kaynak.** MS-OP-029 r59 B.13, D.17, yürürlük 2026-07-01 **[B]**. SPP Guide 3.1 §2.6.3, §2.7.3 **[B]**. M28 §3.3, §5.3.1, §5.3.2.4-5 **[B]**. MR1 III.3.2.1(a) **[B]**.

**Piyasalar arası fark.** PJM'de ayrıca UTC vardır ve yalnız kaynak-hedef congestion farkını öder (H9). NYISO metni Load Zone için yazılıdır. Uplift payı keskin ayrılır: PJM DEC'e DA Operating Reserve oranını, iki tarafa deviation oranını yükler, MISO virtual'ı `DDC_NDL_VIRT_VOL` içine alır. ISO-NE izleyicisi NCPC'nin sapmaya aşırı yazılmasını virtual hacmin yükün yaklaşık yüzde 11'inde kalmasına bağlar, NYISO ve MISO'da bu pay yüzde 14 ile 31'dir ([EMM 2025](https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf), PDF s. 24) **[İ]**.

**Örnek (temsilî).** INC 50 MW, DA \$50,00, RT ortalama \$58,25: $50\times(50,00-58,25)=-\$412,50$. DEC 30 MW hub, DA \$44,00, RT \$54,25: $30\times10,25=+\$307,50$. PJM H1 2026 ortalama sapma oranı $1,288+0,958+0,875=\$3,121$. Uplift sonrası INC **−\$568,55**, DEC **+\$213,87**.

**Yayımlanan veri.** MISO `DA_VIRT_EN`, `RT_VIRT_EN`, SPP `DaVEnergyHrlyAmt`, `RtVEnergy5minAmt` **[B]**. NYISO bid'leri üç ay sonra isimsiz yayımlar **[B]**.

**Türkiye karşılığı.** Tam karşılığı yoktur. En yakın davranış GÖP'te alıp GİP'te satmaktır. Teslimatta açık kalan Türk işlemci kamalı dengesizlik öder, ABD virtual'ı uplift dışında kama ödemez.

#### S4. CAISO WEIM: üç katmanlı dengesizlik

**Ne üretir, kim öder.** 15 dakikalık piyasa, 5 dakikalık dispatch ve sayaç boyunca RT settlement'ı üretir. CAISO'nun kendi metni okunamadı, kaynak BPA'dır.

**Formül.**

$$
FMM\ IIE=\frac{(q^{FMM}-q^{BS})\lambda^{FMM}}{4},\qquad RTD\ IIE_i=\frac{(q^{RTD}_i-q^{FMM})\lambda^{RTD}_i}{12},\qquad UIE_i=\frac{(q^{meter}_i-q^{RTD}_i)\lambda^{RTD}_i}{12}
$$

$q^{BS}$ base schedule, $q^{FMM}$ 15 dakikalık program, $q^{RTD}_i$ 5 dakikalık dispatch, $q^{meter}_i$ sayaç (MW), $\lambda$ o çalıştırmanın LMP'sidir. 4 ve 12 MW'ı MWh'e çevirir.

**Kaynak.** [BPA EIM 101, 2018-09-13](https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20180913-september-13-2018-eim-101-workshop.pdf), PDF s. 75, 95-96; kodlar [BPA Mayıs 2022](https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20220526-eim-workshop.pdf) s. 39 **[İ]**. CC 64600, 64700, 64750.

**Piyasalar arası fark.** Üç katman vardır, çünkü base schedule ile 5 dakikalık dispatch arasında finansal olarak bağlayıcı bir 15 dakikalık çalıştırma durur. EDAM'ın eklediği DA katmanı okunamadı.

**Örnek (BPA girdileri, yeniden hesap).** Base 350, FMM 385 MW, \$22,50: FMM IIE $35\times22,50/4=+196,875$. Dispatch 400, 355, 320, fiyat 23,50, 20,75, 17,50: RTD IIE +29,375, −51,875, −94,792. Sayaç 405, 360, 310: UIE +9,792, +8,646, −14,583. Toplam **+\$83,44** (BPA yuvarlanmış terimlerle \$83,45 yazar).

**Yayımlanan veri.** CC 64600, 64700, 64750, OASIS `PRC_INTVL_LMP`, `PRC_RTPD_LMP`, `PRC_LMP` **[İ]**.

**Türkiye karşılığı.** KGÜP, GİP sonrası KUDÜP, sonra teslimat zinciri. Katman mantığı benzer, fiyat farklı: burada her katman çarpansız LMP'dir, Türkiye son farkın tamamını tek dengesizlik fiyatına sokar.

#### S5. Aralık uzunluğu: 5 dakika ve saatlik entegrasyon

**Ne üretir, kim öder.** Kaynağın RT ödemesini üretir. Aralık uzunluğu, pahalı dakikada yanıt veren ünitenin pahalı fiyatı alıp almayacağını belirler.

**Formül.**

$$
Pay^{5dk}=\sum_{i=1}^{12}q_i\lambda_i\frac{1}{12},\qquad Pay^{saatlik}=\Big(\frac{1}{12}\sum_iq_i\Big)\Big(\frac{1}{12}\sum_i\lambda_i\Big),\qquad Pay^{5dk}-Pay^{saatlik}=\text{cov}(q,\lambda)
$$

$q_i$ MW, $\lambda_i$ \$/MWh, kovaryans 12 aralık üzerinden popülasyon kovaryansıdır ve saatlik \$ verir. Düz yük etkilenmez, puant ünite etkilenir.

**Kaynak.** [Order 825, 81 FR 42882](https://www.govinfo.gov/content/pkg/FR-2016-06-30/pdf/2016-15196.pdf) **[B]**, [18 CFR 35.28(g)(1)(vi)](https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-18?part=35&section=35.28) **[B]**. M28 §1A.1, MS-OP-029 D.1, D.25, SPP Guide §2.7.1, NYISO MST §4.5.2-3, MR1 III.3.2.1.1 **[B]**. Kuralın PJM'e girişi M28 Rev. 79, 2018-04-01'dir; devreye alma tarihleri PJM ve MISO için doğrulanmadı.

**Piyasalar arası fark.** F8'deki tablo. Saatlik sayaç PJM'de telemetri veya state estimator ile şekillenir; iki kaynak yüzde 20'den ve 10 MWh'ten fazla ayrılırsa saat düz profile düşer. ISO-NE aynı testi kullanır. ERCOT ayar dönemi dispatch aralığından uzun olan tek ISO'dur (S6).

**Örnek (temsilî).** LMP dokuz aralıkta \$30, üç aralıkta \$300. Hızlı ünite yalnız bu üç aralıkta 60 MW çalışır, 15 MWh, maliyet \$90/MWh. 5 dakikada $3\times60\times300/12=$ **\$4.500,00**. Saatlikte $15\times97,50=$ **\$1.462,50**. Fark \$3.037,50, kovaryansa eşittir. Marj \$3.150,00'den \$112,50'ye düşer. Düz 100 MW yük iki yöntemde de \$9.750,00 öder.

**Yayımlanan veri.** PJM `rt_fivemin_hrl_lmps`, `rt_hrl_lmps` **[İ]**. MISO'nun kamu `rt_lmp_final` dosyası saatliktir **[C]**, üretici geliri için 5 dakikalık seri gerekir.

**Türkiye karşılığı.** Bugün her şey saatliktir. En erken 2027-01-01'den sonra $SMF_N$ ve $SMF_P$ bir saatin en kötü alt dönem fiyatını saatin tüm dengesizliğine uygular. Bu Order 825 mantığının tersidir.

#### S6. ERCOT 15 dakikalık aralık

**Ne üretir, kim öder.** 15 dakikalık settlement point fiyatı ve üzerine kurulan ödemeyi üretir. Formül F9'daki nedenle doğrulanmadı. "MWh × RTSPP" genel kural değildir: ERCOT eğitim özetlerinde hub'da DAM alışı üzerinde negatif fiyatlı bir terim ve Load Zone'da enerji ağırlıklı RTSPPEW ile fiyatlanan ikinci bir terim görülür ([2024_09](https://www.ercot.com/files/docs/2024/05/14/2024_09_Settlement_Energy_and_PTP_Obligations.pdf)) **[İ]**.

**Örnek (yalnız yapı, temsilî).** Üç 5 dakikalık çalıştırma \$25, \$40, \$310. Zaman ağırlıklı fiyat \$125,00. Düz 10 MWh \$1.250,00 alır. Aynı 10 MWh sıçramaya doğru 0, 3, 7 dağılımıyla üretilirse yine \$1.250,00 alır, 5 dakikalık değeri \$2.290,00'dir. Order 825 argümanı ERCOT için de geçerlidir.

**Yayımlanan veri.** `NP6-905-CD`. ERCOT ağı Türkiye'den kapalı olduğu için test edilmedi.

**Türkiye karşılığı.** Planlanan 15 dakikalık DGP dönemi. `wind-forecast` zaten 15 dakikalıktır.

#### T4. Dengesizlik fiyatı, miktarı ve tutarı

**Ne üretir, kim öder.** Dengeden sorumlu tarafın saatlik fazla veya açık miktarını ve TL tutarını üretir. Fazla taraf alır (düşük fiyat durumunda öder), açık taraf öder.

**Formül.** DUY Art. 110(1), denklem (17), yürürlük 2026-01-01:

$$
EDT(-)=\begin{cases}EDM(-)\times AFL\times1{,}05\times(1+k)&\max(NPTF,SMF_N)=AFL\\EDM(-)\times\max(V,NPTF,SMF_N)\times(1+k)&\text{diğer durumlar}\end{cases}
$$

$$
EDT(+)=\begin{cases}EDM(+)\times(-1)\times B\times(1+l)&\min(NPTF,SMF_P)<V\\EDM(+)\times\min(NPTF,SMF_P)\times(1-l)&\text{diğer durumlar}\end{cases}
$$

$$
SMF_N=\max_ç SMF_ç,\qquad SMF_P=\min_ç SMF_ç
$$

$$
EDM=\sum(UEVM-UEÇM)+UEİAM+GİPM+VEPM+\Big(\sum SAM-\sum SSM\Big)+\Big(\sum KEYATM-\sum KEYALM\Big)
$$

$$
EDTA=\sum\sum\max(EDT(+);0),\qquad EDTB=\sum\sum EDT(-)-\sum\sum\min(EDT(+);0)
$$

$NPTF$ nihai PTF, $AFL$ azami fiyat limiti, $ç$ dönem içindeki 15 dakikalık DGP alt dönemleri (TL/MWh). $k$, $l$ kama katsayıları, $V$ eşik, $B$ düşük fiyat tutarı. $UEVM$ uzlaştırmaya esas veriş, $UEÇM$ çekiş, $UEİAM$ ikili net, $GİPM$, $VEPM$ net alış, $SAM$, $SSM$ GÖP alış ve satış, $KEYATM$, $KEYALM$ teslim edilen aşağı ve yukarı talimat (MWh). EDM pozitifse taraf fazladadır. 15 dakikalık kural 2027-01-01'den önce başlayamaz, bugün $SMF_N=SMF_P=SMF$'tir. EDTA ve EDTB'nin dönem bazlı biçimi 2026-10-19'da yürürlüğe girdi.

| Parametre | `pre_2026` | 2026-01-01 ile 10-31 | 2026-11-01'den |
|---:|---|---|---|
| Formül | neg $=\max(PTF,SMF)(1+k)$; pos $=\min(PTF,SMF)(1-l)$ | Denklem 17 | Denklem 17 |
| k, l enerji açığı | 0,03; 0,03 | 0,06; 0,03 | 0,06; 0,03 |
| k, l enerji fazlası | 0,03; 0,03 | 0,03; 0,06 | 0,03; 0,06 |
| k, l denge | 0,03; 0,03 | 0,03; 0,03 | 0,03; 0,03 |
| V (TL/MWh) | Yok | 150 | 100 |
| B (TL/MWh) | Yok | 100 | 100 |
| AFL (TL/MWh) | Formülde yok | 3.400, 2026-04-04'ten 4.500 | 4.500 |

Grup toleransı (Art. 111(3)-(5)):

$$
PH=\max(NAM,NSM),\quad NAM=UEVM+\max(TAM-TSM,0),\quad NSM=UEÇM+\max(TSM-TAM,0),\quad DO=\Big|\frac{BEDM}{PH}\Big|
$$

$TAM=VEPAM+KEYATM+İAAM+SAM+GİPAM$, $TSM=VEPSM+KEYALM+İASM+SSM+GİPSM$. DO ≤ yüzde 10 ise bireysel dengesizlik grupta kalır, üstünde PH'nin yüzde 10'una kadarı kalır ve kalanı Art. 110(1)'den hesaplaşır.

**Kaynak.** [RG 33122](https://www.resmigazete.gov.tr/eskiler/2025/12/20251229-1.htm), [RG 33405](https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-2.pdf), [DUY](https://www.mevzuat.gov.tr/MevzuatMetin/yonetmelik/7.5.12985.pdf) Art. 110, 111 **[B]**. k, l [Karar 14030](https://www.resmigazete.gov.tr/eskiler/2025/12/20251229-19.pdf), V = 100 [Karar 14911](https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-9.pdf) **[B]**. 2026 öncesi k, l ve AFL tarihleri yalnız [eptr2 `costs.py`](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/util/costs.py) koduna dayanır. Bir uyarı: Karar 14030, 14029 ve 14911 taramalı metinlerdir, doğrulama notu bunları yeniden okumadı, parametreler eptr2 ile örtüşür.

**Örnek (temsilî, eptr2 1.4.0, 12 satırın hepsi yeniden hesaplandı).** "Max(PTF,SMF)(1+k)" kısaltması iki dalı düşürür: tavanda kama AFL'nin yüzde 6'sı değil yüzde 11,3'üdür.

| Durum | Kontrat | PTF | SMF | Pos | Neg |
|---|---|---:|---:|---:|---:|
| Açık, güncel | PH26110110 | 3.000 | 3.400 | 2.910,00 | 3.604,00 |
| Fazla, güncel | PH26110110 | 3.000 | 2.500 | 2.350,00 | 3.090,00 |
| Eşitlik, denge | PH26110110 | 3.000 | 3.000 | 2.910,00 | 3.090,00 |
| Eşitlik, "Enerji Açığı" | PH26110110 | 3.000 | 3.000 | 2.910,00 | 3.180,00 |
| Eşitlik, "Enerji Fazlası" | PH26110110 | 3.000 | 3.000 | 2.820,00 | 3.090,00 |
| SMF tavanda | PH26110110 | 4.000 | 4.500 | 3.880,00 | 5.008,50 |
| V altında, fazla | PH26110112 | 80 | 50 | −106,00 | 103,00 |
| V duyarlılığı, 26_01 son gün | PH26103112 | 120 | 130 | −103,00 | 159,00 |
| Aynı fiyat, 26_02 ilk gün | PH26110112 | 120 | 130 | 116,40 | 137,80 |
| Eski tavanda | PH26031512 | 3.400 | 3.400 | 3.298,00 | 3.784,20 |
| 2026 öncesi, açık | PH25123112 | 3.000 | 3.400 | 2.910,00 | 3.502,00 |
| 2026 öncesi, fazla | PH25123112 | 3.000 | 2.500 | 2.425,00 | 3.090,00 |

SMF tavan satırı: $4.500\times1,05\times1,06=5.008,50$. V altı satırı: fazla taraf $100\times1,06=106$ öder. Açık taraf $\max(100,80,50)\times1,03=103$ öder.

Canlı 2026-11-01 **[C]**. Yön dashboard'daki YAL + YAT işaretinden okundu, bu bizim okumamızdır. Yayımlanmış dengesizlik fiyatı karşılaştırılamadı.

| Saat | PTF | SMF | YAL | YAT | Yön | Pos | Neg |
|---|---:|---:|---:|---:|---|---:|---:|
| 00:00 | 3.633,99 | 2.600,00 | 0 | −288,7 | Fazla | 2.444,00 | 3.743,01 |
| 07:00 | 3.449,00 | 3.449,00 | 104,5 | −186,8 | Fazla | 3.242,06 | 3.552,47 |
| 09:00 | 1.995,00 | 0,00 | 0 | −2.380,8 | Fazla | −106,00 | 2.054,85 |
| 12:00 | 324,99 | 100,00 | 0 | −250,3 | Fazla | 94,00 | 334,74 |
| 13:00 | 2.018,88 | 2.981,00 | 456,5 | −21,9 | Açık | 1.958,31 | 3.159,86 |
| 14:00 | 3.455,26 | 3.455,26 | 741,8 | −11,7 | Açık | 3.351,60 | 3.662,58 |
| 15:00 | 3.191,00 | 3.634,00 | 932,6 | −171,8 | Açık | 3.095,27 | 3.852,04 |

14:00'te PTF = SMF iken yön bilgisi açık tarafın fiyatını 103,66 TL/MWh oynatır: `system_direction` verilmeden 3.558,92, verilince 3.662,58. EDTA kuralı (temsilî): +10 MWh 2.910, +5 MWh −106, −8 MWh 3.604 için aylık toplam biçimi 28.570 ve 28.832, dönem bazlı biçim 29.100 ve 29.362 verir, net ikisinde de −262 TL. Grup toleransı: 88 MWh üretim, 100 MWh satış, PH 100, DO yüzde 12: 10 MWh grupta, 2 MWh bireysel. eptr2 aynı girdide yüzde 5 × üretim kullanır, 4,4 tolerans verir ve bu yüzde 5 kodda kaynaksızdır. Portföy netleşmesi: A −20, B +15 MWh ayrı ayrı $20\times604+15\times90=13.430$ TL, netlenmiş −5 MWh $5\times604=3.020$ TL, yüzde 77,5 tasarruf.

**Yayımlanan veri.** `mcp-smp-imb`, `imb-qty`, `imb-vol`, `imb-qty-g`.

**ABD karşılığı.** Yoktur. Sapma doğrudan S1 ile RT LMP'den hesaplaşır.

#### T5. KÜPST

**Ne üretir, kim öder.** Santralin bekleneni üretmemesinin tutarını üretir. Santral öder, tutar sıfır bakiyeye girer. Tolerans üstündeki MWh hem kama hem KÜPST öder.

**Formül.**

$$
BUDÜP=KUDÜP+\Big(\sum YALM-\sum YATM\Big)+SRDM+SFHM
$$

$$
UDÜPS=\big|(UEVM-UEÇM)-BUDÜP\big|,\qquad KÜPSM=\begin{cases}UDÜPS-m\times BUDÜP&UDÜPS>m\times BUDÜP\\0&\text{diğer}\end{cases}
$$

$$
KÜPST_p=\sum\sum\sum KÜPSM\times\max(750,\ NPTF,\ SMF)\times n
$$

$BUDÜP$ beklenen plan, $KUDÜP$ kesinleşmiş plan, $SRDM$ sekonder frekans dengesizliği, $SFHM$ sınırlı frekans hassasiyeti rezervi (MWh), $m$ tolerans, $n$ çarpan. 750 tabanı TL/MWh'tir ve RG 32755 ile 2025-01-01'de yürürlüğe girdi. Karar 14029'da $UDÜPS=|UEVM-BUDÜP|$ idi, UEÇM terimi 2026-11-01'de geldi. Lisanssız santral yalnız üretim, çok kaynaklı santral ana kaynak toleransı, topluluk kapasite ağırlıklı tolerans kullanır.

| Kategori | m, n (Karar 14029, 2026-01 ile 10) | m, n (Karar 14907, 2026-11-01'den) |
|---|---|---|
| Rüzgâr | 0,15; 0,05, ≥ 30 arızada 0,08 | Aynı |
| Güneş | 0,08; 0,05, ≥ 30 arızada 0,08 | Aynı |
| Diğer yenilenebilir | 0,05; 0,05, ≥ 30 arızada 0,08 | Aynı |
| Diğer kaynak | 0,05; 0,05, ≥ 25 arızada 0,08 | Aynı |
| Depolamalı üretim | 0,05; 0,10 | Aynı |
| Lisanssız, iletim | 0,20; 0,02 santral bazında | Aynı |
| Lisanssız, dağıtım | Yok | 0,25; 0,01 katılımcı bazında |
| Bağımsız depolama | Yok | 0,20; 0,02 |
| Tüketim, DUY 17(2)(a)-(ç) | Yok | 0,75; 0,01, 2027-01-01'den |
| Diğer tüketim | Yok | 0,30; 0,01, 2027-01-01'den |

**Kaynak.** [Karar 14907, RG 33405](https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-9.pdf), sayfa görüntüsünden denklem denklem okundu **[B]**. [Karar 14029](https://www.resmigazete.gov.tr/eskiler/2025/12/20251229-18.pdf) **[B]**.

**Örnek (eptr2 `calculate_kupst_cost_by_contract`, PH26110110, PTF 3.000, SMF 3.400, plan 100, gerçekleşen 70, fiyat tabanı 3.400).**

| Kategori | Tolerans | KÜPSM | Birim TL | KÜPST TL |
|---|---:|---:|---:|---:|
| Rüzgâr | 15 | 15 | 170 | 2.550 |
| Rüzgâr, arıza çarpanı | 15 | 15 | 272 | 4.080 |
| Güneş | 8 | 22 | 170 | 3.740 |
| Diğer | 5 | 25 | 170 | 4.250 |
| Depolamalı üretim | 5 | 25 | 340 | 8.500 |
| Lisanssız, iletim | 20 | 10 | 68 | 680 |
| Lisanssız, dağıtım | 25 | 5 | 34 | 170 |
| Bağımsız depolama | 20 | 10 | 68 | 680 |

Taban: PTF 100, SMF 200, rüzgâr: taban 750, birim 37,5, 562,50 TL. BUDÜP farkı: KUDÜP 100, 20 MWh YAL, UEVM 118 ise BUDÜP 120, KÜPSM 0; `calculate_kupsm(actual, KUDÜP)` yanlışlıkla 3 verir. eptr2 ancak çağıran BUDÜP verirse doğrudur. Tek saat toplam maliyet: rüzgâr, plan 100, gerçek 70: dengesizlik $30\times604=18.120$, KÜPST 2.550, toplam 20.670 TL.

**Yayımlanan veri.** EPTR uç noktası yoktur.

**ABD karşılığı.** S8 (SPP URD) terim terim en yakınıdır. S12 aynı ıskayı beş kuralda fiyatlar.

#### S7. Aynı santral, aynı sapma: Türkiye ve PJM yan yana

**Ne üretir, kim öder.** 100 MWh satıp sapan aynı termik santralin iki kural kitabındaki net gelirini üretir. Santral iki durumda da alır veya öder.

**Formül.** Türkiye, 2026-11-01 parametreleri, tavan ve düşük fiyat dalları bu örnekte devreye girmez:

$$
Net^{TR}=q^{GÖP}PTF+EDM^{+}P^{+}-EDM^{-}P^{-}-KÜPST
$$

$$
P^{-}=\max(V,PTF,SMF)(1+k),\quad P^{+}=\min(PTF,SMF)(1-l),\quad KÜPST=\max\big(|(UEVM-UEÇM)-BUDÜP|-m\,BUDÜP,\ 0\big)\max(750,PTF,SMF)\,n
$$

PJM:

$$
Net^{PJM}=q^{DA}\lambda^{DA}+(q^{RT}-q^{DA})\lambda^{RT}-\mathbb{1}\big[|\Delta|/q^{DA}>\%5\ \wedge\ |\Delta|\ge5\big]\,|\Delta|\,\rho
$$

$\Delta=q^{RT}-q^{DA}$ (MWh). $\rho$ sapma ve LOC oranlarının toplamıdır: Doğu bölgesi H1 2026 ortalamaları $1,288+0,958+0,875=3,121$ \$/MWh. Türkiye'de UEÇM 0, BUDÜP 100 MWh, $V=100$, açıkta $k=0,06$, $l=0,03$, fazlada $k=0,03$, $l=0,06$, $m=0,05$, $n=0,05$.

**Kaynak.** T4, T5, M28 §3.8, §5.3.2 **[B]**, [Monitor Q2 2026 Tablo 4-13](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec4.pdf), PDF s. 16 **[İ]**.

**Piyasalar arası fark.** MISO, SPP ve NYISO'da taban aynı tek fiyat mantığıdır, ek olarak S12'deki kalemler gelir.

**Örnek (temsilî).** PTF 3.000 TL, SMF 3.400 veya 2.500 TL. PJM için DA LMP = PTF, RT LMP = SMF, kur 49,7739: 3.000 TL = \$60,27, 3.400 TL = \$68,31, 2.500 TL = \$50,23. Aynı sayılar bir modelleme aracıdır: SMF saatlik ulusal yığın fiyatı, RT LMP 5 dakikalık nodal fiyattır.

| Adım (30 MWh açık, sistem açık) | Türkiye | PJM |
|---|---:|---:|
| 100 MWh DA satış | +300.000 TL | +\$6.027 |
| Sapma fiyatı | $3.400\times1,06=3.604$ TL | \$68,31 |
| −30 MWh hesaplaşma | −108.120 TL | −\$2.049 |
| Eşik | $30-5=25$ MWh, muafiyetli | 30 MWh, uçurum |
| Ek ücret | $25\times3.400\times0,05=-4.250$ TL | $30\times3,121=-\$94$ |
| **Net** | **187.630 TL** | **\$3.884 = 193.340 TL** |

| Durum | Türkiye net TL | PJM net TL | Fark TL | Sapan MWh başına TL |
|---|---:|---:|---:|---:|
| Açık, sistem açık (SMF 3.400) | 187.630 | 193.340 | −5.710 | −190 |
| Açık, sistem fazla (SMF 2.500) | 203.550 | 220.340 | −16.790 | −560 |
| Fazla, sistem açık (SMF 3.400) | 383.050 | 397.340 | −14.290 | −476 |
| Fazla, sistem fazla (SMF 2.500) | 366.750 | 370.340 | −3.590 | −120 |
| 3 MWh açık, tolerans içi | 289.188 | 289.800 | −612 | −204 |

En geniş fark sapmanın **yardım ettiği** durumdadır. Sistem fazlayken açık kalan santral fazlayı azaltır. PJM onu düşük RT fiyatından geri aldırır, santral 70 MWh'i PTF'den satmaktan (210.000 TL) daha çok, 220.340 TL kazanır. Türkiye SMF ne kadar düşerse düşsün PTF üstünde 3.090 TL alır. Türk kuralı tek yönlü bir mandaldır: sapma DA fiyatını geçemez. Bu yardım eden sapmanın ödülünü de imbalance spekülasyonunu da kaldırır. İkincisinin amaç olup olmadığına dair düzenleyici gerekçesi bulunamadı.

Yüzen k eşdeğeri, 3.400 TL RT fiyatı üzerinde: sessiz gün yüzde 0,00, yalnız RTO sapması \$1,288 ile yüzde 1,89, üç oran \$3,121 ile yüzde 4,57, Doğu maksimum günü artı RTO ve LOC ortalamaları \$7,967 ile yüzde 11,66. Türkiye'de bu sapma için k yüzde 6, KÜPST yüzde 4,17, toplam yüzde 10,17'dir. Ortalama oranda PJM kaması Türkiye'nin yaklaşık yarısıdır, kötü günde daha büyüktür. \$3,121 günlük oranların basit ortalamasıdır; LOC oranı H1 2026'da \$31,756'ya çıkmıştır, sıradan gün çok daha düşüktür. Dispatch Differential LOC (ortalama \$0,002) dahil değildir. Monitor tablosunda RTO deviation maksimumu (0,017) Canceled Resources satırıyla aynıdır, baskı hatasıdır ve kullanılmamalıdır. Batı bölgesinde oran \$2,197'dir.

**Yayımlanan veri.** Türkiye `mcp-smp-imb`, `imb-qty`, `imb-vol`, KÜPST için uç nokta yok. PJM `rt_fivemin_hrl_lmps`, oranlar monitor tablosunda. Türk fiyat ve KÜPST sayıları eptr2 1.4.0 ile tutar **[C]**.

**Türkiye karşılığı.** Bu hesabın kendisi karşılaştırmadır.

<!-- HESAPLAMALAR -->

## Testler 523 URL'yi kapsadı, ama hiçbiri ABD içinden yapılmadı

Bütün canlı testler 2026-11-01'de Türkiye ağından yapıldı, ABD sistemleri için yaklaşık 18:10 ile 20:30 UTC arasında. Hiçbir yere kayıt olunmadı, login yapılmadı, e-posta veya key gönderilmedi, proxy veya VPN ile blok aşılmadı. ERCOT EMIL sayfaları ile bazı EIA ve FERC sayfaları, site reddettiği için tarihli Internet Archive kopyalarından okundu; arama bütçesi bitince bu yöntem de durduruldu. Doğrulama turu 523 ayrı URL'yi yokladı: 200 × 392, yanıtsız × 60, 403 × 53, 404 × 11, 401 × 4, 400 × 2, 405 × 1. 200 yanıtı yalnız host'un dosyayı sunduğunu kanıtlar. Notlardaki 40 iddianın 26'sı doğrulandı, 10'u düzeltildi, 4'ü doğrulanamadı. Aşağıdaki matris Türkiye'den görüleni gösterir; aynı host'ların ABD'den nasıl davrandığı bilinmiyor.

| Sistem | Türkiye'den açık | Key veya login gerekli | Reddedildi veya ulaşılamadı | Neden biliniyor mu? |
|---|---|---|---|---|
| PJM | `www.pjm.com` dosyaları, Data Viewer guest sayfaları, GATS raporu | API, key | `api.pjm.com` 403; `edart`, `oasis`, `dataminer` zaman aşımı | Hayır |
| MISO | `public-api`, `docs.misoenergy.org`, `www`, `cdn` | Data Exchange, key | `apim`, `data-exchange` 403 | Evet, yazılı: ABD veya whitelist IP |
| ERCOT | Yalnız `developer.ercot.com` | API: key ve token | Diğer tüm `*.ercot.com` 403 | Evet, yazılı: ABD dışı kısıtlı |
| SPP | `www.spp.org`, `marketsplus.org` | Kamu verisi için yok | `portal`, `pubftp`, `transoutage`, `pricecontourmap` zaman aşımı | Hayır |
| CAISO | Hiçbiri | Bilinmiyor | Tüm `caiso.com` DNS hatası | Hayır |
| NYISO | `oasis.prod.nysdi.com` kabuğu, tarife PDF'i | Bilinmiyor | `*.nyiso.com` DNS hatası; `oasis-postings` 403, kenar `IST50-P1`; `api`, `icap` bağlantı reddi | Hayır |
| ISO-NE | Tüm CSV, `/transform/csv/` için cookie | Web Services, login | Yok | Gerekmiyor |
| EIA | `www`, `ir`, bulk dosyalar | API v2, ücretsiz key | Bugün yok; önceki 403'ler geçiciydi | Kısmen |
| EPA | `campd.epa.gov`, `www.epa.gov` | CAM API, ücretsiz key | Yok | Gerekmiyor |
| FERC | Hiçbiri | Geçerli değil | `www`, `elibrary`, `data` 403; `eqrreportviewer` zaman aşımı | Hayır |
| CFTC, PUDL, BPA | Test edilenlerin tümü | Yok | Yok | Gerekmiyor |
| Grid Status | `openapi.json`, `llms.txt`, şartlar PDF'i | API, key | `/v1/datasets` tasarım gereği 401 | Gerekmiyor |

Canlı okunan veri şunlardır: MISO fiyat ve offer dosyaları, ISO-NE fiyat, disclosure ve uplift dosyaları, EIA-930, `NUC_STATUS`, ICE ve bulk dosyaları, CFTC API'si, WNGSR, BPA dosyaları ve PUDL Parquet kopyaları. Hiç canlı veri okunmayanlar ERCOT, SPP veri host'ları, CAISO, NYISO, PJM API'si, FERC'in kendi host'ları ve tüm anahtarlı API'lerdir. Bu sistemler için rapor belge, örnek dosya veya istemci koduna dayanır, SPP'nin yayımlanmış örnek dosyaları da canlı piyasa verisi sayılmamalıdır.

Dört iddia açık kaldı ve kanıtlanmamış sayılmalıdır: CAISO OASIS'in key istememesi, NYISO arşivinin `mis.nyiso.com`'dan `oasis-postings`'e taşınması, EDAM ve PGE tarihleri, CAISO bid'lerinin 90 gün sonra açılması. Çözülemeyen diğer sorular PJM'in 403 nedeni ve Data Miner arayüzünün Türkiye'den gerçekten çalışıp çalışmadığı, CAISO ve NYISO veri şartları, OASIS rate limit'i, RTC+B sonrası COP alanları ve SMNE birimi, CAISO outage kolonları, NYISO bid dosya adları, FERC 714 system lambda'nın Güneydoğu için fiyat vekili olup olmadığı, satıcı fiyatları ve HIFLD katmanlarının akıbetidir. Doğrulama 40 iddiayı kapsar, her satırı değil; 01 ile 04 notlarındaki hesaplar burada gösterilen aritmetik dışında yeniden türetilmedi, eptr2 tabanı ise yalnız nokta kontrolü aldı.

Bazı dayanaklar eskidir veya tek taraftan gelir. PJM'in ay kapanış feed zamanı 2018'den, SPP Public Data Access 2023-07'den, ERCOT OpenAPI dosyası 2024-02'den, SEEM Market Rules 2024-05'ten, BPA'nın CAISO anlatımları 2018, 2022 ve 2025'ten gelir. Texas kuralları PUCT yerine Cornell kopyasından okundu. CAISO ve NYISO kanallarının çoğu, barındırılan ürünü satan şirketin `gridstatus` koduna dayanır; satıcı sayıları satıcı beyanıdır.

## Lisans, coğrafi bloktan daha kalıcı bir sınır

Coğrafi erişim bir barındırma kararıdır, lisans ise metin ve izin ister. Aşağıdaki okuma mühendislik okumasıdır, hukuki görüş değildir. EPTR'nin kendi kullanım ve yeniden dağıtım şartları da okunamadı, yani karşılaştırmanın Türkiye tarafı da açıktır.

| Kaynak | Metin | Tideseed için anlamı |
|---|---|---|
| PJM | [Terms §1](https://www.pjm.com/-/media/DotCom/etools/edatafeed/data-license-agreement-edata-feed-data-miner-2.pdf): "non-members are specifically prohibited from republishing data"; sayfa "internal use" der; Associate üyelik yılda $2.500, Full $5.000 ([M33](https://www.pjm.com/-/media/DotCom/documents/manuals/m33.pdf)) | Barındırılan PJM verisi en az Associate üyelik ister **[B]** |
| MISO | [Site şartları](https://www.misoenergy.org/meet-miso/legal-and-privacy/) yayımı, türevi ve dağıtımı yasaklar; piyasa verisi istisnası görünmez | Dağıtımdan önce hukuki inceleme **[B]** |
| SPP | [Şartlar](https://www.spp.org/terms-conditions/): "Any commercial use of these materials requires prior, express written authorization"; Portal verisini kapsayıp kapsamadığı yazmaz | Yazılı izin istenmeli **[B]** |
| ISO-NE | [Site metni](https://www.iso-ne.com/legal-privacy) kişisel olmayan kullanımın ihlal olabileceğini söyler; [Information Policy](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/attach_d/attachment_d.pdf) kamu bilgisinin açık tutulabileceğini söyler | Lisans yanıtı gerekiyor **[B]** |
| ERCOT | Genel şartların değiştirmeden yeniden dağıtıma izin verdiği aktarılır; API ve Data Portal şartları okunamadı | Açık soru **[İ]** |
| CAISO, NYISO | Metin okunamadı | Açık soru |
| EIA | [Kamu malı, atıf ister](https://www.eia.gov/about/copyrights_reuse.php); ICE ve LSEG kaynaklı seriler istisna olabilir | ICE dosyası ayrı değerlendirilmeli **[B]** |
| PUDL | [Kod MIT, veri CC-BY-4.0](https://raw.githubusercontent.com/catalyst-cooperative/pudl/main/README.rst) | Atıfla kullanılabilir **[B]** |
| Grid Status | [Şartlar](https://www.gridstatus.io/legal/terms_of_use.pdf) rakip ürünü ve yeniden satışı yasaklar | İç analiz evet, dağıtılan veri ürünü hayır **[B]** |

En güvenli yapı, kullanıcının kendi key'iyle çektiği ve Tideseed'in veri değil kod dağıttığı istemcidir. `gridstatus` bir örnektir, izin kaynağı değildir: `MISOAPI` sınıfının birden çok key döndürmesi MISO şartlarına uyuyor mu bilinmiyor, kopyalanmamalıdır.

## ABD şemaları sürekli kırılıyor, PJM ve EPTR değişiklikleri bir ay arayla geliyor

ERCOT 2025-12-05'te RTC+B ile, MISO 2025-12-12'de JSON geçişiyle, ISO-NE 2026-03-31'de [prompt capacity](https://www.iso-ne.com/static-assets/documents/100033/er26-925-000.pdf) ile, SPP 2026-04-01'de `SWPW` ile kırıldı **[B, C]**. ERCOT'un 2026-08-27 `Capped*` kolonları, MISO'nun 2026-10-22 sertifika değişikliği ve CAISO'da EDAM ile gelen yeni OASIS grupları istemci changelog'undan tarihlenir **[İ]**. Bu tablo eptr2'nin `pre_2026`, `26_01` ve `26_02` dönemlerinin ABD karşılığını gerektirir: her operatör için tarihli bir piyasa tasarımı takvimi. Çok yıllı boru hattı bu tarihleri tanımadan doğru çalışmaz.

| Tarih | Sistem | Değişiklik | Kanıt |
|---|---|---|---|
| 2026-12-01 | PJM | [RegUp ve RegDn ayrımı](https://www.pjm.com/-/media/DotCom/markets-ops/ancillary/regulation-redesign-phase-2-faqs.pdf), [Data Miner 26.12](https://www.pjm.com/markets-and-operations/etools/data-miner-2/data-miner-2-release-notes.aspx), dört yeni feed | B |
| 2026-12 başı | BPA | [Day-ahead taslak kararı](https://www.rtoinsider.com/150279-bpa-to-issue-draft-day-ahead-market-decision-in-early-december/), final 2027-02; Northwest fiyatlarının OASIS'te mi Markets+'ta mı kalacağını belirler | İ |
| 2026-12-10 | PJM | [2029/30 BRA](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.xlsx) | B |
| 2027-01-01 | EPTR | [Karar 14968](https://www.resmigazete.gov.tr/eskiler/2026/10/20261020-12.pdf) yürürlükte; şirket bazlı hacim ifadesi listede yok (metin karşılaştırması); 15 dakikalık DGP en erken bu tarih | B |
| 2027-01-28 | ERCOT | [NPRR1188](https://developer.ercot.com/applications/ews/Document%20Revisions/): `EnergyBidCurve` | B |
| 2027-10-01 | Markets+ | [Wave 1](https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/2026/bpa-proposed-decision-to-join-Markets-plus-letter-031626.pdf), ayrı portal | B |
| 2028-10-01 | Markets+ | Wave 2, BPA kararına bağlı | B |
| Tarihsiz | FERC EQR | [XBRL-CSV](https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm) ve dört aylık pencere | B |
| Tarihsiz | MISO | Market Reports kaldırma planı duraklatıldı, iptal edilmedi | B |

## Sonuç

"EPTR'nin ABD karşılığı hangisi?" sorusunun yanıtı bir ürün adı değil, bir gecikme eğrisidir. Aynı santral için Türkiye'de bilgi teslimattan önce plan olarak gelir, ABD'de teslimattan sonra kademe kademe açılır: agrega D+2, isimli kesinti D+3, isimli ayrıntı D+60, maskeli offer yaklaşık 90 gün, fiyatlı işlem çeyrek artı bir ay. FERC bunu [Order 2001](https://www.govinfo.gov/content/pkg/FR-2002-05-08/html/02-10806.htm) metninde açıkça savunur: "This lag reduces any potential harm to competitors". Bu yüzden "bu santral yarın ne yapacak" ürününün ABD'de girdisi yoktur, "fiyat neden böyle oluştu" ürününün girdisi EPTR'den çok daha zengindir. Türkiye'nin 2027 listesi için de ders budur: ABD spot şirket pozisyonunu saklar ama EQR ile gecikmeli isim verir. Şirket bazlı satırlar Türkiye'de gerçekten kalkarsa, geride gecikmeli isimli bir kayıt da kalmaz. Bu okuma metin karşılaştırmasıdır, EPİAŞ'ın bu yönde bir duyurusu bulunamadı.

Tideseed için yeni bir çok ISO'lu fetch istemcisi yazmak en zayıf seçenektir, `gridstatus` BSD lisanslıdır ve 2026-11-01'in yaz saati hatasını aynı gün yamalamıştır. Tek başına MCP sunucusu da artık boşluk değildir. Açık alan hesap katmanıdır: tarife ve docket bazlı, tarihli bir settlement kural tablosu ile `publish_time` benzeri as-of defteri. Bulunan hesaplayıcılar yalnız ticari yazılımlardır, ama bu soru ayrıca aranmadı, kesin sayılmamalıdır. Vintaj geriye dönük doldurulamadığı için defter ilk günden başlamalıdır ve hesap katmanı `gridstatus`'a bağımlı olmamalı, düz DataFrame veya Parquet almalıdır. İlk adım ucuzdur: bir ABD runner'dan tek gün CAISO `TH_SP15_GEN-APND`, anahtarlı tek PJM çağrısı, bir NYISO `oasis-postings` dosyası ve bir ERCOT raporu, bu raporun en büyük açıklarını bir öğleden sonrada kapatır. ABD'de runner kullanmak sahibinin kararıdır ve önce her operatörün şartları okunmalıdır.
