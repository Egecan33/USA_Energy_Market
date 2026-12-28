# ABD, EPTR'yi parçalara bölüp gecikmeyle açıyor

ABD'de EPTR'nin tek bir karşılığı yok. EPİAŞ'ın tek hesapla sunduğu veri ABD'de dört katmana dağılır: yedi ISO/RTO'nun kendi portalları fiyat ve operasyon verisini, EIA, FERC, EPA, CFTC ve NRC gecikmeli fiziksel kayıtları ve işlem dökümlerini, `gridstatus` ile PUDL bunları saran açık kodu, Yes Energy gibi satıcılar ise sensör, vintaj arşivi ve settlement yazılımını verir. eptr2'nin en yakın karşılığı tek ürün değil, Grid Status şirketinin ikilisidir: açık kaynak `gridstatus` 0.37.0, 13 sınıftaki 527 `get_*` metoduyla dokuz operatöre ve EIA'ya ulaşır; barındırılan API ile `gridstatusio` ise eptr2'nin `call(key, **params)` kalıbını `get_dataset(id, ...)` olarak verir. İkisinde de eptr2'nin maliyet hesaplayıcıları yok. Fiyatta ABD açık ara önde: saatlik day-ahead ve 5 dakikalık real-time fiyat nod bazında, energy, congestion ve loss bileşenleriyle yayımlanır. Planda Türkiye önde: KGÜP gibi teslimat öncesi ünite planı yayımlayan bir ABD piyasası bulunamadı, sürekli intraday piyasa yok, ayrı bir dengesizlik fiyatı yok. EAK'ın D-1 karşılığı da yok, ama isimli ve MW düzeyinde ünite durumu sonradan açılıyor: ERCOT'ta D+3, nükleerde EIA ile hafta içi aynı sabah. Tideseed için en sert sınır veri değil, erişim ve lisanstır: ERCOT ABD dışını kapatıyor, PJM üye olmayanın yeniden yayımlamasını yasaklıyor, Grid Status şartları rakip ürünü men ediyor. Canlı sonuçlar 2026-11-01'de Türkiye ağından, anahtarsız alındı. ABD içinden hiçbir test yapılmadı, bu yüzden ERCOT, CAISO, NYISO ve SPP'nin veri host'larından ve PJM API'sinden tek satır canlı veri okunmadı.

Durum tarihi 2026-11-01'dir. Etiketler: **[C]** araştırma ekibinin o gün yaptığı salt okunur canlı test, **[B]** okunan birincil kaynak (kanun, tarife, manuel, operatör dosyası), **[İ]** ikincil kaynak (bir operatör hakkında istemci kodu, satıcı metni, basın; istemcinin kendi davranışı için kodu birincil sayılır). Doğrulama notu yalnız [C] ve [B]'yi teyit sayar; yalnız [İ]'ye dayanan iddia, birincil metin okunana kadar kanıtlanmamış kabul edilmelidir. D teslimat günü, D-1 önceki gün, M+1 sonraki aydır (EPDK listelerindeki G ve A kodlarının karşılığı). Saatler aksi yazılmadıkça operatörün yerel saatidir.

Hesap bölümü de bu dosyadadır: clearing ve settlement'ın ardından rezerv, kapasite, iletim hakları, virtual ve hedge, tarifeler, teşvikler ve gazın formülleri gelir. Hesapların araştırma tarihi 2026-11-01, kurtarma ve yeniden hesap kontrolü 2026-11-02'dir. Açılmayan birincil metinler ve çözülemeyen uyuşmazlıklar ilgili hesapta belirtilir.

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
| PJM | [Data Miner](https://www.pjm.com/markets-and-operations/etools/data-miner-2), Data Viewer, RPM ve FTR dosyaları | 112 feed, 14.098 bus, 12 hub | Ücretsiz key ve PJM hesabı; üyeye 600, üye olmayana 6 bağlantı/dk; çağrı başına 50.000 satır | DA saatlik, RT 5 dk, pnode | DA 13:30 EPT D-1; unverified RT 5 dk |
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
| ERCOT | 10:00, en geç 13:30 CPT ([Section 4](https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx) §4.5.1, §4.5.2, s. 4-85, 4-90) **[B]** | DAM, RUC, SCED, RTD indicative | SCED LMP, 15 dk Settlement Point Price | NP4-196-M, NP4-197-M: orijinal ve düzeltilmiş | Settlement Point, Electrical Bus, Resource Name | DA 2. iş günü; RT 5., 55. ve 180. gün, en geç 365. gün ([Section 9](https://www.ercot.com/files/docs/2023/06/01/09-120126_Nodal.docx)) **[B]** |
| SPP | 09:30, 13:00 CPT | DA SCED, DA RUC, RTBM SCED; dispatch ve pricing çözümü ayrı | Tek yayım, tahmini veya düzeltilmiş işaretli | Dosya yeniden yayımı, versiyon alanı yok | PNode, Settlement Location, maskeli RCode | S7, S53, S120, `R<ddd>` 330 güne kadar |
| CAISO **[İ]** | 10:00, 13:00 PT ([Appendix A](https://www.caiso.com/documents/appendix-a-master-definition-supplement-as-of-may-29-2026.pdf), "Market Close", PDF s. 128) **[B]** | IFM, RUC, HASP, FMM, RTD | Binding ve advisory aralıklar | `PRC_CORR_GRP` | Resource ID ve PNode ayrı | T+9B, T+70B; gerekirse T+11M, T+21M, T+24M ([Section 11](https://www.caiso.com/documents/section-11-california-iso-settlements-and-billing-as-of-jul-22-2026.pdf) 11.29.7.1) **[B]** |
| NYISO | 05:00, 11:00 | SCUC, RTC, RTD | Rezerve edilmedikçe doğru sayılan fiyat | Tarifede bildirim süreci | PTID | 5 ay açık, yaklaşık 120. günde düzeltilmiş fatura |
| ISO-NE | 10:30, 13:30 | Eşzamanlı DA optimizasyonu; RT 5 dk | Prelim, final | Ayrı dosyalar, farklı şema | Location ID | Meter düzeltme sınırı 101 gün |

### Kimlik ve zaman kuralları istemcinin asıl işi

Türkiye'de `uevcb_id` tek başına üniteyi gösterir. ABD'de ünite, fiyat noktası ve şirket ayrı kimliklerdir ve aralarındaki bağ çoğu zaman yayımlanmaz. PJM koordinatı CEII sayar, resource ile node eşlemesi CAISO'da ad benzerliğinden okunamaz. Zaman tabanı da operatöre göre değişir, bu yüzden her feed'in etiket kuralı ayrı doğrulanmalıdır.

| Operatör | Kimlik örneği | Değişim izi | Zaman tabanı | Yaz saati işareti |
|---|---|---|---|---|
| PJM | `pnode_id` tamsayı; tip ve alt tip alanları | Üç ayda bir model (2026: 11 Mart, 10 Haziran, 16 Eylül); `effective_date`, `termination_date` | `_ept` yerel, anahtar `datetime_beginning_utc` | UTC ile süzülmeli; Data Miner tekrar eden saati standart saat okur **[İ]** |
| MISO | EPNode `U WEC PORTWAS0 PWASH_PW1`, CPNode `AMIL.BWSS_SF` | Üç ayda bir, ayın 1'inde; `Dead_Node_Report` | Yıl boyu EST, aralık sonu etiketi | Yok; 2026-11-01 dosyası 24 saat taşır |
| ERCOT | `HB_`, `LZ_`, `DC_` önekleri; tür `RES`, `LZ`, `HUB` | NP4-160-SG eşleme listesi | Texas prevailing time, offset ile | Bayrağın adı rapora göre değişir: NP4-190-CD ve NP6-905-CD'de `DSTFlag`, NP6-788-CD'de `repeatHourFlag` ([API spec](https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json)); `Hour Ending` içinde `*` |
| SPP | Settlement Location en çok 25 karakter; RCode `1_` offer, `0_` bid | Yeni hub 45 gün önceden; eşleme dosyası geçmiş tutmaz | GMT kolonu, `Interval` aralık sonu | Dosya adında `d` son eki |
| CAISO **[İ]** | `TH_SP15_GEN-APND`; `DLAP_` öneki, `-APND` soneki | `ATL_PNODE_MAP`, ağırlık okunamadı | Sorgu UTC, `-0000` son eki; `OPR_HR` saat sonu | İlkbaharda boş satır kalır |
| NYISO | PTID, örneğin `PJM_GEN_KEYSTONE` 24065 | Belge bulunamadı | `Time Zone` kolonu EDT veya EST | Tekrar eden saat lokasyon bazında çözülür **[İ]** |
| ISO-NE | `Location ID`: 4000 Hub, 4001 ile 4008 load zone | Bölge değişikliği FERC başvurusuyla | Yerel; rapor damgası EDT ve EST arasında değişir | `02X` saat etiketi |

Kaynaklar [API Guide](https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf), [BPM-010](https://cdn.misoenergy.org/BPM-010%20Network%20and%20Commerical%20Models49557.zip), [Data Guide v36](https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip), [MST](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) ve canlı [ISO-NE dosyasıdır](https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261101.csv) **[B, C]**. Bu kurallar üretimde kırılır. 25 saatlik günde 288 yerine 300 beş dakikalık aralık oluşur ve `gridstatus`'un 2026-11-01'deki son commit'i tam da ERCOT'un tekrar eden saat hatasıdır **[C]**. Aynı istemci, emekli nodları yanlış birleştirdiği için bir tarihsel saatte 13.018 yerine 11.681 nod döndürüyordu ([CHANGELOG](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md)) **[B]**.

### PJM: tek API, satır içi sürümler ve üye olmayana dar kapı

[Data Miner](https://www.pjm.com/markets-and-operations/etools/data-miner-2/data-availability) PJM'in kamu verisini topladığı depodur. API kökü `https://api.pjm.com/api/v1/`, kimlik başlığı `Ocp-Apim-Subscription-Key`, her feed için `/<feed>` ve `/<feed>/metadata` uçları vardır ([API Guide](https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf)) **[B]**. Key, EPİAŞ'taki TGT'nin işini görür. Üye olmayan kullanıcı ayrıca PJM'e e-postayla iç kullanım teyidi verir. Dakikada 6 bağlantı ve çağrı başına 50.000 satır, en çok 300.000 satır/dk eder; [Bus Model](https://www.pjm.com/-/media/DotCom/markets-ops/energy/lmp-model-info/lmp-bus-model-updates/lmp-bus-model.xlsx) ölçeğinde 14.098 × 288 = 4.060.224 satır olduğundan bir günlük 5 dakikalık nodal veri üye olmayana 13,5 dakika sürer. Hesap doğrulama notunda tekrarlandı, gerçek satır sayısı ölçülmedi. Bus sayısı PJM'in 2026-09-16 tarihli dosyasından 2026-12-28'de yeniden sayıldı; önceki 14.099 başlık satırını da saymıştı **[C]**.

Günlük döngü [M11 rev. 138](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf) (yürürlük 2026-12-01) ile sabittir **[B]**. D-1 11:00 EPT'de pencere kapanır; RSC 48 saatlik ufukta karma tamsayılı commitment yapar, SPD lineer programla dispatch ve LMP üretir, SFT AC contingency kontrolünden çıkan kısıtları SPD'ye geri besler, sonuç 13:30'dan önce `da_hrl_lmps` olarak çıkar. RT tarafında RT SCED her 5 dakikada dispatch eder, LPC aynı vakayı fast-start üniteler için integer relaxation ile yeniden fiyatlar, IT SCED iki saatlik ileri bakışla `five_min_itsced_lmps` üretir. EPTR'de bu ileri fiyatın karşılığı yoktur.

Aynı RT fiyatı üç durumdan geçer: `rt_unverified_fivemin_lmps`, doğrulanmış `rt_fivemin_hrl_lmps` ve `rt_hrl_lmps`, ay kapanışında `rt_fivemin_mnt_lmps` ile `rt_da_monthly_lmps`. Son adımın ayın dördüncü iş günü geldiği bilgisi en son 2018 tarihli [sürüm notunda](https://www.pjm.com/markets-and-operations/etools/data-miner-2/data-miner-2-release-notes.aspx) teyitlidir; 2025-11-19 sürümü bu alanı değiştirdi ve yeni metin okunamadı. Revizyon feed içindedir: `row_is_current` süzülmezse sorgu çift sayabilir. Saatlik LMP 731, 5 dakikalık LMP 186 gün sonra arşive geçer; arşiv sorgusu tek UTC takvim yılında kalır, sıralanamaz ve pnode ile süzülemez ([Historic Data Guide](https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-historic-data-guide.pdf)) **[B]**. `_ept` alanları yaz saatini izlediğinden zaman anahtarı `datetime_beginning_utc` olmalıdır. Data Miner daha önce hesapladığı sonuç kümesini yeniden verebilir; `gridstatus` bunun için sayfa başına `totalRows` kontrol eder ve `DataMinerSnapshotMismatch` atar ([CHANGELOG](https://github.com/gridstatus/gridstatus/blob/main/CHANGELOG.md)) **[İ]**.

PJM neyi kapattığını kendi sözleriyle yazar: tek generator çıktısı, nodal yük, RPM commitment'ları, ünite outage'ları, maskesiz offer, koordinatlar ve shape dosyaları ([Data Availability](https://www.pjm.com/markets-and-operations/etools/data-miner-2/data-availability)) **[B]**. Offer'lar dört ay sonra maskeli açılır. [M33 §6.1](https://www.pjm.com/-/media/DotCom/documents/manuals/m33.pdf) yayımlanan agregaların üçten fazla katılımcı ve en az transmission zone büyüklüğünde olmasını, fuel mix'in kategori başına en az üç kaynak içermesini ister. Buna karşılık iki isimli veri açıktır: `gen_specific_uplift_credit` feed'i `generator` alanı taşır, [FTR sonuçları](https://www.pjm.com/-/media/DotCom/markets-ops/ftr/annual-ftr-auction/2026-2027/2026-2027-annual-auction-round-1-results.xlsx) `Participant` kolonu taşır; 2026/27 yıllık round 1 dosyasında 117.990 satır ve 244 katılımcı vardır **[C]**.

### MISO: açık dosya ve JSON çalışıyor, anahtarlı kanal ABD dışına kapalı

MISO'nun üç kanalı vardır. `docs.misoenergy.org` üzerindeki statik dosyalar ile `public-api.misoenergy.org` üzerindeki JSON anahtarsızdır ve Türkiye'den çalışır **[C]**. Eski data broker bitti: [bildirim](https://www.misoenergy.org/markets-and-operations/rtdataapis/) "As of December 12, 2025, these data feeds are available in JSON format only" der, eski URL 200 ile `{"error": "no data", ...}` döndürür **[B, C]**. `public-api`, EPTR'nin anonim `dashboard/*` feed'lerine benzer: `FuelMix`, `RealTimeTotalLoad`, `GetRealTimeFiveMinExPost/{Current,Rolling}`, `BindingConstraints/RealTime`, `RealTimeRSGCommitments`, dakikada bir kibarlık limitiyle. Fiyat geçmişi en fazla dünü kapsar, `Rolling` öğleden sonra 25 MB olur **[C]**.

Dosya tarafında dizin listesi yoktur, ad inşa edilir. Günlük dosyalar 2023-01-01'de başlar, öncesi aylık ZIP'lerde 2005-04'e iner **[C]**. En sinsi tuzak ad tarihinin anlamıdır: `20261030_da_bc.xls` piyasa günü 10/31, `20261030_rt_pbc.csv` 10/29, `20261030_da_expost_lmp.csv` 10/30 demektir **[C]**. Saatler yıl boyu EST'dir, bu yüzden Mart ile Kasım arasında HE1 yerel saatte 01:00 ile 02:00'dır. `INTERVAL` etiketi aralık sonudur: 00:05 ile 01:00 etiketlerinin ortalaması prelim dosyadaki HE1'i 2.628 nodun hepsinde 0,005 içinde verdi, 00:00 ile 00:55 etiketleri ise $17,58'e kadar saptı **[C]**.

MISO iki DA fiyatı yayımlar. SCED ex-ante fiyatı üretir, SCED-Pricing ex-post fiyatı üretir ve settlement yalnız ex-post kullanır ([BPM-002 r27](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip)) **[B]**. Bu K.PTF ile PTF ilişkisi değildir: K.PTF aynı fiyatın erken koşusudur, ex-ante ve ex-post iki ayrı fiyatlama yöntemidir. 2026-11-01 DA'da 63.072 nod-saatin 39.963'ü en az yarım sent farklıydı, ortalama fark $0,071, en büyük fark $2,53 **[C]**. RT'de prelim D+1 öğlene kadar, final beşinci iş günü 17:00 EST'ye kadar çıkar; canlı örneklerde final D+4'te geldi. Final çıkınca prelim dosya silinir, yani revizyon ölçmek isteyen her gün kendisi kopyalamalıdır **[C]**. Sonradan düzeltmeler "July 15 2026 Pricing Correction" gibi adlı paketlerle gelir ([Market Reports](https://www.misoenergy.org/markets-and-operations/real-time--market-data/market-reports/)) **[B]**. Her gün S7, S14, S55 ve S105 ile yeniden hesaplanır; dispute için 120 gün, resettlement için bir yıl sınırı vardır ([BPM-005 r29](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip)) **[B]**. Bu GDDK'ya en yakın yapıdır, ama aylık değil günlük ve takvimlidir.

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

Takvim [Protocols 121](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip) (2026-11-03) ile sabittir: DA 09:30 CPT'de kapanır, dispatch sonucu 13:00'e kadar, LMP ve MCP ondan sonra çıkar, DA RUC en geç 13:45'te veya DA sonuçlarından 45 dakika sonra, hangisi geçse, başlar, RTBM 5 dakikada bir çalışır ve LMP interval bitiminden yaklaşık 5 dakika önce yayımlanır. SCED iki bağımsız çözüm üretir: settlement MW'ı dispatch çözümünden, fiyat ise pricing çözümünden gelir **[B]**. PTF tek takastan çıktığı için Türkiye'de bunun karşılığı yoktur. Geç fiyat düzeltmesinde eşik nettir: bildirim işletme gününden beş iş günü sonra 17:00'yi geçerse SPP FERC onayı ister. Statement'lar S7, S53 ve S120'de gelir, resettlement 330 güne kadar uzanır, fatura haftalıktır.

Dosya tuzakları SPP'nin kendi örneklerinde görülür **[B, C]**. Bazı başlıklarda baştaki boşluk vardır (` NSI`), tarih biçimi dosyaya göre değişir, `TCR_REF_PRICES_*` boru ayraçlıdır ve başlık satırı taşımaz, `Interval` aralık sonudur. Tek gün `RTBM-LMP-DAILY-BUS` 248,7 MB ve 2,59 milyon satırdır. `RAMP_SHARING.csv` gibi dosyalar üzerine yazılır, günlük yük dosyaları yıllık özetten sonra silinir. `SL_to_Pnode_to_Zone_with_Area.csv` tarih kolonu taşısa da tarih tutmaz: 296.791 satırın hepsi 12/31/2999'da biter, eski eşlemeyi kullanıcı saklamalıdır. 2026-04-01'den beri `SPP` tek alan değildir: RTO West ile [`SWPW`](https://www.spp.org/western-services/rto-expansion/) geldi, MEC alana göre değişir ve `BAA` her anahtarın parçası olmalıdır. [WEIS](https://www.spp.org/western-services/weis/) aynı gün bitti.

### CAISO: tek sorgu ucu, tüm uç nokta bilgisi ikincil

`caiso.com` Türkiye ağından DNS'te düştü: altı yetkili isim sunucusunun hiçbiri yanıt vermedi **[C]**. Bu alt başlıktaki her uç nokta bilgisi bu yüzden [`gridstatus` kodu](https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso.py), BPA belgeleri veya basından gelir ve doğrulanmış sayılmamalıdır **[İ]**. OASIS'in anahtarsız çalıştığı iddiası ile bid verisinin 90 gün sonra açıldığı iddiası doğrulama notunda açık kaldı.

OASIS, EPTR'den farklı olarak tek uçtur: `https://oasis.caiso.com/oasisapi/SingleZip` bir `queryname`, sabit bir `version` ve `market_run_id` alır, ZIP içinde CSV veya XML döndürür. `gridstatus` 37 veri seti tanımlar; OASIS'in kendi kataloğu okunamadı. Sürüm numarası rapora göre değişir (`PRC_LMP` 12, `PRC_INTVL_LMP` 3, `ENE_EIM_TRANSFER_TIE` 4) ve aynı run farklı raporlarda farklı adla geçer: 5 dakikalık RTD, `PRC_INTVL_LMP` içinde `RTM`, `PRC_SPTIE_LMP` içinde `RTD` olur. Fiyat kolonu da değişir: `PRC_LMP` içinde `MW`, `PRC_RTPD_LMP` içinde `PRC`, `PRC_INTVL_LMP` içinde `VALUE`. Pencereler dardır: tek nod 31 gün, tüm nodlar DA 1 gün, RT 1 saat. Bir kod yorumu limiti 5 saniyede 1 istek olarak verir, bu da tüm nod RT yılını rapor başına yaklaşık 12 saate çıkarır (8.760 × 5 sn).

En kötü hata sessizdir. "Veri yok" yanıtı HTTP 200 ile ZIP içinde XML olarak gelir ve `gridstatus`'ta tekrar sonrası kalan 429 boş DataFrame'e döner, yani rate limit ile henüz üretilmemiş rapor aynı görünür. Boş OASIS yanıtı hata sayılmalıdır. Düzeltmeler `PRC_CORR_GRP` raporuyla izlenir, normal pencere DAM için 3, RTM için 5 iş günüdür ([Section 35](https://www.caiso.com/documents/section-35-market-validation-and-price-correction-as-of-may-1-2026.pdf) 35.2, PDF s. 2) **[B]**. Yeni bölgede 10 iş gününe çıkar: DAM'da EDAM girişinden sonra en çok 180 gün ([33.35](https://www.caiso.com/documents/section-33-extended-day-ahead-market-as-of-sep-11-2026.pdf)), RTM'de EIM girişinden sonra en çok 90 gün ([29.35](https://www.caiso.com/documents/section-29-energy-imbalance-market-as-of-sep-11-2026.pdf)) **[B]**. Düzeltilmiş fiyatın eski değerin üzerine yazıp yazmadığı bilinmiyor. Resource ID ile PNode ayrı kimliklerdir: [BPA dosyasında](https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/BPA-EIM-Pricing-Nodes.zip) `ARW_2_RTLSNKRD_Z1` kaynağının PNode'u `RTLSNKRD_2_Z1GNODE`'dur **[B]**. WEIM ve EDAM verisi ayrı siteye değil OASIS'e gelir; EDAM'ın 2026-05-01'de PacifiCorp ile, PGE'nin 2026-10-01'de başladığı bilgisi birincil metinden okunamadı **[İ]**.

### NYISO: iki host arasında geçiş, hiçbir veri dosyası okunamadı

NYISO'dan canlı veri dosyası okunmadı. `*.nyiso.com` DNS'te düştü, `oasis-postings.prod.nysdi.com` CloudFront'un `IST50-P1` kenarından 403 döndürdü **[C]**. Bilinenler [MST tarifesi](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) **[B]** ve [`gridstatus` kodundan](https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/nyiso.py) **[İ]** gelir. Eski arşiv REST değil, ad kuralıdır: `csv/{dataset}/{YYYYMMDD}{dataset}{_zone or _gen}.csv`, yaklaşık son on gün düz CSV ([P-2A listesi](https://mis.nyiso.com/public/P-2Alist.htm), 2026-12-28'de on günlük dosya) **[B]**, daha eskisi aylık ZIP. `gridstatus` çoğu seriyi artık `{FOLDER}/CSV/{YYYY/MM/DD}/{filename}-{YYYYMMDD}.csv` kalıbıyla yeni host'tan okur. [PR #960](https://github.com/gridstatus/gridstatus/pull/960) ve [#961](https://github.com/gridstatus/gridstatus/pull/961), MIS'in `isolf` ve iki BTM dosyasını Ekim 2026'da güncellemeyi bıraktığını söyler **[İ]**. NYISO'nun kendi listeleri ([P-7](https://mis.nyiso.com/public/P-7list.htm), [P-70A](https://mis.nyiso.com/public/P-70Alist.htm), [P-70C](https://mis.nyiso.com/public/P-70Clist.htm)) ise üçünü de 2026-12-27 veya 2026-12-28'de güncellenmiş gösterir; MIS durmamıştır **[B]**. 0.37.0 sürümü fuel mix'i MIS'ten okur, main dalı 2026-12-28 itibarıyla onu da yeni host'a taşımıştır **[İ]**. NYISO'dan resmî geçiş bildirimi bulunamadı, bu yüzden tam taşınma iddiası doğrulanmadı.

Tarife tarafı nettir **[B]**. Bid'ler 05:00'te kapanır, SCUC DA LBMP'yi belirler, sonuç 11:00'e kadar çıkar ve "All schedules shall be considered proprietary" hükmü KGÜP'ün tam tersidir. MST 4.2.5 yine de eyalet geneli DA enerji programı ile toplam işletme kapasitesi tahminini OASIS'e koydurur; yani KGÜP ve EAK'ın eyalet toplamı D-1 vardır, dosya adı bilinmiyor. RTD 5 dakikada bir beş zaman noktası üzerinde çalışır, yalnız ilki bağlayıcıdır. RTC 15 dakikada bir, 15 dakika arayla on zaman noktası üzerinde çalışır; tarife bu süreyi §2.18'de iki saat on beş dakika, §4.4.1.1'de iki buçuk saat diye verir (2026-12-28'de okundu) **[B]**. Quick-start üniteleri devreye alır ve dış işlemleri programlar **[İ]**. Fiyat düzeltmesi rezervasyonla işler: RT için ertesi gün 17:00'ye, DA için işletme günü başlamadan önce bildirim gerekir, ardından DA 2, RT 4 iş günü içinde düzeltilir, sonrası yalnız FERC veya mahkeme kararıyla değişir. Bid'ler üç ay sonra isimsiz açılır (MST 6.3); dosyalar görülmedi. Resource-Specific Uplift Report her generator'ın aylık toplamını 90 gün içinde vermek zorundadır. Bir tuzak: `gridstatus`'a göre ham dosyada negatif congestion yüksek LMP demektir, istemci işareti çevirir **[İ]**.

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
| Dengesizlik fiyatı (`mcp-smp-imb`) | Yok. Sapma doğrudan RT LMP'den hesaplaşır, k, l, V, B yok; bedel DA ile RT farkıdır | Nod, RT | Yok | B; ERCOT [§6.6.3.1-6.6.3.3](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx), s. 6-167 ile 6-187 |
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

**Üç genel uyarı.** ERCOT Nodal Protocols 403, CAISO tarife ve BPM'leri DNS hatası verdi; bu iki piyasa için hiçbir formül kesinleşmiş sayılmamalıdır. İstisna, 2026-12-28'de okunan metinlerdir. CAISO'dan DA saatleri, offer cap (F14), settlement takvimi (S25) ve fiyat düzeltme pencereleri okundu. ERCOT'tan okunanlar: enerji fiyatları ve imbalance (F7, F9, S1, S6), offer cap (F14), settlement takvimi (S25), ASDC eğrisi (R2) ve rezervin RT settlement'ı (R3). SPP'de 2026-12-28'de yürürlükteki metin 2026-11-03 tarihli [v121](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip)'dir; bu raporun atıf yaptığı [v120](https://www.spp.org/Documents/78065/Integrated%20Marketplace%20Protocols%20120.zip)'nin yerini aldı. [v120a](https://www.spp.org/Documents/78066/Integrated%20Marketplace%20Protocols%20120a.zip) gibi "a" sürümleri FERC onayı bekleyen değişiklikleri taşır, bu yüzden yalnız bekleyen metin için kullanılmalıdır. FERC'in 2025 ve 2026 kararları okunamadı, bu yıllara ait her tarih operatör belgelerinden veya izleme raporlarından gelir. Hangi formülün birincil metinle karşılaştırıldığı ve hangi örneğin yeniden çalıştırıldığı bölüm sonundaki doğrulama tablolarındadır.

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

**Kaynak.** [MISO BPM-002 r27](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip), yürürlük 2026-09-30, Attachment B §4.1, §4.2.5.1, §7.2.1.2, §7.2.1.4 **[B]**. PJM aşamaları için [OA Sch. 1 §2.6(a)](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oa.pdf), yürürlük 2023-06-01 **[B]**.

**Piyasalar arası fark.** MISO tüm modeli Attachment B (DA), C (reliability) ve D (RT) içinde yayımlar. PJM üç aşama çalıştırır: Resource Scheduling and Commitment, TPS testini de yapan daha kısıtlı ikinci aşama, Scheduling Pricing and Dispatch. Virtual bid'ler PJM, MISO, SPP, NYISO ve ISO-NE DA takasına girer **[B]**. ERCOT ve CAISO'nun takas modeli okunmadı.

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

**Kaynak.** [PJM M11 Rev. 138](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf), yürürlük 2026-12-01, §2.5.3.1, §2.5.3.3 (ATM, PDF s. 61) **[B]**. BPM-002 r27 Attachment B §6.1 **[B]**.

**Piyasalar arası fark.**

| ISO | RT motoru | İleri bakış | Dispatch ve fiyat ayrımı |
|---|---|---|---|
| PJM | ASO, IT SCED, RT SCED, LPC | IT SCED 2 saatlik çok aralıklı; RT SCED tek hedef zaman | RT SCED dispatch eder, LPC fiyatlar **[B]** |
| MISO | UDS 5 dk hedefleri | Look-Ahead Commitment | SCED, sonra SCED-Pricing **[B]** |
| SPP | RTBM SCED 5 dk | Intra-Day RUC | Dispatch ve pricing çözümleri birbirinden bağımsız **[B]** |
| NYISO | RTC, RTD | RTD 50 ile 60 dk'lık 5 zaman noktası, yalnız ilki bağlayıcı | Pass 1 ve 2; pass 3 kullanılmıyor **[B]** |
| ISO-NE | UDS, sonra LMP programı | | Fiyat, aralığın State Estimator gerçekleşmesini kullanır **[B]** |
| ERCOT | SCED, 2025-12-05'ten beri enerji ve AS birlikte **[İ]** | Okunmadı | SCED dispatch eder; ayrı bir pricing run yalnız RDPA'yı verir ([§6.5.7.3.1(2)](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx), bölüm s. 6-78'den) **[B]** |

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

**Kaynak.** BPM-002 r27 §5.1.1, denklem 5-1 ile 5-9, PDF s. 197-202 **[B]**. [NYISO MST](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) §2.18, §17.1.1, yürürlük 2026-09-16 **[B]**. SPP Protocols §4.5.3.1 **[B]**. PJM ve ISO-NE metinleri kimliği sözle verir ([OA Sch. 1 §2.5(c)](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oa.pdf), [MR1 III.2.5(a)](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf)), PJM'in bileşen formülü ne M11'de ne OA'da yazılıdır **[B]**.

**Piyasalar arası fark.** Bileşen ISO'lar arasında karşılaştırılamaz, çünkü referans ve işaret değişir.

| ISO | Yayımlanan kimlik | Referans | Congestion işareti |
|---|---|---|---|
| PJM | `total_lmp = system_energy_price + congestion_price + marginal_loss_price` | Yük ağırlıklı, yüke göre değişen referans bara | Bileşen LMP'ye eklenir **[İ]** |
| MISO | LMP = MEC + MCC + MLC | Sabit piyasa yükü dağıtılmış referans; DA ağırlığı sabit talep bid'i, RT ağırlığı kısa vadeli tahmin | Eklenir **[B, C]** |
| SPP | LMP = MEC + MLC + MCC, MEC BA alanı bazında | Dağıtılmış yük barası | Eklenir **[B]** |
| NYISO | Tarifede $\gamma_i=\lambda_R+\gamma_{Li}+\gamma_{Ci}$ | Sabit bara: Marcy 345 kV | **Yayımlanan congestion ters işaretlidir:** LBMP = energy + loss − congestion **[B]**. 2026-12-28'de EIA'in NYISO bölge fiyatlarında sınandı: congestion olan 9.312 day-ahead saatin (Ocak 2024-Haziran 2025) ve 37.327 gerçek zaman aralığının (2025) hepsinde yalnız ters işaret bütün bölgelere aynı enerji fiyatını verir ([EIA day-ahead dosyası](https://www.eia.gov/electricity/wholesalemarkets/csv/nyiso_lmp_da_hr_zones_2025.csv)) |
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

**Kaynak.** BPM-002 r27 §5.1.1.1, denklem 5-5, 5-6 **[B]**. NYISO MST §17.1.1, §17.2.1.2 **[B]**. SPP §4.5.3.1.1 **[B]**. PJM iadesi [M28 Rev. 105](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf) §9.4, yürürlük 2026-12-01 **[B]**. Faktör 2 sonucu ikinci dereceden kayıp ve bağlayıcı olmayan kısıt için cebirle ve tam doğrusal olmayan çözümle doğrulandı. PJM'in kayıp duyarlılık formülü bulunamadı.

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

**Kaynak.** BPM-002 r27 §5.1.2, denklem 5-12 **[B]**. MR1 III.2.8(b), yürürlük 2026-11-01 **[B]**. [PJM LMP Hub Definitions](https://www.pjm.com/-/media/DotCom/markets-ops/energy/lmp-model-info/lmp-hub-definitions.xlsx), güncelleme 2026-09-16 **[C]**.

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

**Kaynak.** BPM-002 r27 §5.1.3, denklem 5-13 **[B]**. NYISO MST §17.1.5 **[B]**; tarife metni kongestion terimini $\gamma_{Li}$ ile basar, bunu dizgi hatası olarak okuyoruz. M28 Rev. 105 §3 **[B]**.

**Piyasalar arası fark.** MISO'da ağırlık tüm gün için sabittir ve işletme gününden yedi gün önceki 24 saatlik State Estimator ortalamasından gelir, yani zone fiyatı o günün yük şeklini yansıtmaz. PJM'de Residual Metered Load agregaları vardır, DA faktörleri varsayılan olarak final RT faktörleridir. NYISO zone içinde yükle ağırlıklandırır. ERCOT Load Zone formülü [Nodal Protocols Section 6](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx) §6.6.1.2'dedir (2026-12-01 metni, s. 6-142; 2026-12-28'de okundu) **[B]**; formül metni burada verilmedi.

**Örnek (temsilî).** F6'nın nodları, yük 120, 300, 60, 20 MW: ağırlık 0,24, 0,60, 0,12, 0,04. Zone $8,496+19,05+3,432+1,056=\$32,034$, MLC −0,066, MCC 2,10. NYISO'da aynı değer `Marginal Cost Congestion` kolonunda −2,10 görünür ve LBMP = 30 − 0,066 + 2,10 olur.

**Yayımlanan veri.** MISO `Type = Loadzone`, ISO-NE `.Z.MAINE`, `.Z.NEMASSBOST` **[C]**. 2026-11-02 HE18 DA'da ISO-NE'nin sekiz zone'u \$65,62 (Maine) ile \$69,09 (NEMA-Boston) arasındaydı **[C]**.

**Türkiye karşılığı.** PTF konuma göre ağırlıklandırılmaz. En yakın fikir profil katsayısı (`multiple-factor`) ve portföy ortalamasıdır. Profil katsayısı hesabı çalışılmadı.

#### F8. 5 dakikalık fiyattan saatlik RT fiyatı

**Ne üretir, kim öder.** Saatlik RT fiyatı PJM ve MISO'da yükün fiilen ödediği fiyattır, üretici için ise yalnız referanstır. MISO yükü `RT_LMP_EN` üzerinden hesaplaşır, PJM yükü saatlik MWh'i 12 aralığa düz yaydığı için aynı ortalamayı öder.

**Formül.**

$$
LMP^{RT}_{hour}=\frac{\sum_{y}\tau_y\,LMP_y}{\sum_{y}\tau_y}
$$

$\tau_y$ aralık $y$'nin dakikası. 12 temiz aralıkta bu basit ortalamadır. Eksik aralığın ağırlığı MISO'da son başarılı veya sonraki başarılı aralığa taşınır; saatin içinde tek aralık eksikse iki komşusu ağırlığı paylaşır, yani 12:25 yoksa 12:20 ve 12:30 aralıkları 7,5'er dakika sayılır.

**Kaynak.** BPM-002 r27 §9.1.5.1, PDF s. 321 **[B]**. [MS-OP-029 r61](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip), yürürlük 2026-11-11, PDF s. 190, 193 **[B]**. M28 Rev. 105 §1A.1, PDF s. 18 **[B]**. MR1 III.2.5(b) **[B]**.

**Piyasalar arası fark.** PJM, MISO, SPP, NYISO ve ISO-NE üreticiyi aralık bazında hesaplaştırır. Yük PJM ve MISO'da fiilen saatlik ortalamadan hesaplaşır. SPP ve NYISO yükü aralık bazında, ISO-NE ise 5 dakikalık sayacı olan Load Asset'leri aralık bazında hesaplaştırır. ERCOT 15 dakikadır **[İ]**.

**Örnek (canlı).** ISO-NE hub HE18, 2026-10-15, 12 fiyat: 74,84, 64,17, 62,56, 64,44, 90,14, 96,24, 96,24, 95,40, 101,92, 104,73, 99,57, 83,78. Ortalama \$86,1692, yayımlanan final saatlik \$86,17. 1.207 lokasyonda ortalama fark \$0,004, yüzde 99,9'u bir sent içinde **[C]**. Saat içi aralık \$62,56 ile \$104,73'tür, saatlik sayı bunu gizler.

**Yayımlanan veri.** ISO-NE `lmp_5min_YYYYMMDD_HH-HH.csv` ve `lmp_rt_final_YYYYMMDD.csv` **[C]**, PJM `rt_fivemin_hrl_lmps`, `rt_hrl_lmps` **[İ]**, MISO `YYYYMMDD_rt_lmp_final.csv` **[İ]**.

**Türkiye karşılığı.** Bugün saat içi SMF serisi yoktur. En erken 2027-01-01'de DGP 15 dakikaya iner ve dengesizlik formülü $SMF_N=\max(SMF_ç)$, $SMF_P=\min(SMF_ç)$ alır. Bu ters bir tercihtir: ABD yükü ortalamadan, Türkiye her tarafı en kötü alt dönemden hesaplaştıracaktır.

#### F9. ERCOT RT fiyatı: neyin doğrulandığı

**Ne üretir, kim öder.** Resource node, load zone ve hub için 15 dakikalık Settlement Point Price üretir. Üretici alır, yük öder.

**Formül.** RTC sonrası denklem [Nodal Protocols, Section 6](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx) §6.6.1.1'dedir (2026-12-01 metni, s. 6-139; 2026-12-28'de okundu) **[B]**. Resource node için:

$$
RTSPP=\max\Big[-251,\ \sum_yRNWF_y\,(RTLMP_y+RTRDPA_y)\Big]
$$

RTC öncesi biçim yalnız [ERCOT'un 2018 tarihli bir belgesinin arama özetinden](https://www.ercot.com/files/docs/2018/11/28/911NPRR-01_Improved_Calculation_of_Real-Time_LMPs_at_Logical_Resource_Nodes_for_On-Line_Combined_Cycle_Generation_Resources_112818.doc) teyitlidir **[İ]**:

$$
RTSPP_{\text{RTC öncesi}}=\max\Big[-251,\ \sum_yRNWF_y\,RTLMP_y+RTORPA+RTORDPA\Big],\qquad RNWF_y=\frac{TLMP_y}{\sum_yTLMP_y}
$$

$TLMP_y$ SCED aralığının saniyesi, $RTORPA$ ORDC adder'ı, $RTORDPA$ reliability deployment adder'ıdır, ikisi de \$/MWh ve zaman ağırlıklıdır. $RTRDPA_y$ RTC sonrası enerji RDPA'sıdır. Hub ve Load Zone içindeki bara ağırlıkları okunmadı. Doğrulanan diğer noktalar: ORDC adder'ı bitti, ASDC'ler yerini aldı **[İ]**; RDPA kaldı ve ürün bazında ayrıldı, ERCOT'un `RT15MinPriceAdders` mesajı `RTRDPA`, `RTRDPRU`, `RTRDPRD`, `RTRDPRRS`, `RTRDPECRS`, `RTRDPNS` alanlarını taşır, ORDC alanı taşımaz **[B]**. AS RDPA gerçek ve karşı-gerçek iki çalıştırmanın MCPC farkıdır **[İ]**. İşaret protokoldedir: pricing run fiyatı eksi dispatch fiyatı, fark pozitifse (§6.5.7.3.1(2)(o) ve (p), 2026-12-28'de okundu) **[B]**.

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

**Kaynak.** [OA Sch. 1 §2.2, §2.2A](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oa.pdf), yürürlük 2021-09-01 ve 2022-05-01 **[B]**. M11 Rev. 138 §2.1, §2.7.1, PDF s. 69-70 **[B]**. MR1 III.2.4, PDF s. 105 **[B]**. SPP Protocols 121 §3.1.1, PDF s. 42-45 **[B]**.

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

**Kaynak.** BPM-002 r27 §4.3, §5, §5.1, Attachment B §7, §7.1.2, §7.2.1.1, §7.2.1.4 **[B]**. MS-OP-029 r61 **[B]**.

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

**Kaynak.** M28 Rev. 105 §5.2.9, PDF s. 64-65 **[B]**.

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

**Kaynak.** OA Sch. 1 §2.5(a) **[B]**. M11 Rev. 138 §2.9, §4.3.3 **[B]**. [Order 825](https://www.govinfo.gov/content/pkg/FR-2016-06-30/pdf/2016-15196.pdf) ve [18 CFR 35.28(g)(1)(iv)(A)](https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-18?part=35&section=35.28): kıtlık fiyatı "for any interval in which a shortage of energy or operating reserves is indicated during the pricing of resources for that interval" **[B]**. Tetik sayaç gerçeği değil, pricing çalıştırmasıdır. Bu yüzden PJM'de short görünen 2.330 RT SCED aralığından yalnız 102'si kıtlık fiyatı üretti.

**Piyasalar arası fark.** Tam talep eğrisi matematiği R1 ile R8 arasındadır. PJM basamak \$850 ve \$300, energy bileşeni tavanı \$3.700. MISO VOLL \$10.000. ISO-NE RCPF \$250, \$1.000, \$250, \$1.500, \$50. ERCOT 2025-12-05'ten beri eğimli ASDC kullanır **[İ]**; System Lambda ve rezerv fiyatları VOLL'de, \$5.000'de durur ([Nodal Protocols §6.5.7.3(14)(d)](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx)) **[B]**. Offer cap gün öncesi tekliflerde \$5.000, gerçek zamanlı tekliflerde \$2.000'dir ([§4.4.11, s. 4-78](https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx), 2026-12-01 metni) **[B]**.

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

**Kaynak.** [Order 831, 81 FR 87770](https://www.govinfo.gov/content/pkg/FR-2016-12-05/pdf/2016-28320.pdf) **[B]**. M11 Rev. 138 §2.7.4, §2.9, PDF s. 71, 75 **[B]**.

**Piyasalar arası fark.**

| ISO | Offer cap ve LMP cap | Offer floor |
|---|---|---|
| PJM | \$1.000, doğrulanmışsa \$2.000; kıtlıkta energy bileşeni tavanı \$3.700 **[B]** | M11 ve OA'da sayısal değer bulunamadı |
| MISO | \$1.000 yumuşak, \$2.000 sert; \$9.999,99'a kadar offer kabul edilir **[B]** | −\$500 **[B]** |
| NYISO | \$1.000, doğrulanmışsa \$2.000 **[B]** | −\$1.000 **[B]** |
| ISO-NE | \$1.000, doğrulanmışsa \$2.000 **[B]** | [−\$150](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_1/sect_i.pdf); External Transaction Floor aynı, Coordinated External Transaction için −\$1.000 **[B]** |
| SPP | Yürürlükte (v121, 2026-11-03, §8.2.2.3(12), §8.2.5): \$1.000 Safety-Net; doğrulanmış offer \$2.000'de **capped** ve üstü make-whole. v120a'daki "not capped for dispatch" bekleyen metindir **[B]** | −\$500 **[B]** |
| ERCOT | Day-ahead \$5.000, real-time \$2.000; PNM 3 × CONE'u aşarsa day-ahead cap'i ve VOLL \$2.000'e iner ([Nodal Protocols §4.4.11, s. 4-78, 4-79](https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx); [16 TAC §25.509](https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-509)). System Lambda VOLL'de durur, ama congestion tek bir barayı üstüne çıkarabilir ([§6.5.7.3(14)(d)](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx)) **[B]** | −\$250 ([§4.4.9.3.1(2), s. 4-48](https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx)); real-time settlement point price'ın da tabanı vardır, −\$251 ([§6.6.1.1, s. 6-139](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx)) **[B]** |
| CAISO | \$1.000 yumuşak, \$2.000 sert ([tarife Appendix A, PDF s. 206, 102](https://www.caiso.com/documents/appendix-a-master-definition-supplement-as-of-may-29-2026.pdf)) **[B]** | −\$150 ([Section 39, PDF s. 5](https://www.caiso.com/documents/section-39-market-power-mitigation-procedures-as-of-may-1-2026.pdf)) **[B]** |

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

**Kaynak.** [OA Sch. 1 §6.4.2(a)(ii)](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oa.pdf), yürürlük 2026-05-26 **[B]**. [M15 Rev. 50](https://www.pjm.com/-/media/DotCom/documents/manuals/m15.pdf), yürürlük 2026-12-01, Attachment B.2 **[B]**, 2026-12-28'de okundu.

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

**Kaynak.** OA Sch. 1 §6.4.1(e)-(f), yürürlük 2026-05-26, PDF s. 452 **[B]**. M11 Rev. 138 §3.4, PDF s. 96-97 ve §2.17, PDF s. 81 **[B]**. Denklem M11'de Regulation için yazılıdır, enerjiye uygulanması bizim okumamızdır. Effective Cost denklemini M11 "can be approximated" diye verir.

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

**Kaynak.** Floor'lar F14'tedir. Ceza faktörleri: PJM M11 Rev. 138 §2.17, PDF s. 81: DA dispatch \$30.000, DA pricing \$2.000, RT iki çalıştırma \$2.000 **[B]**. NYISO MST §17.1.4: \$200, \$350, \$600, \$1.500, \$2.500, \$4.000 altı basamaklı ve Identified Facilities için \$100, \$250 iki basamaklı eğri **[B]**. ISO-NE Minimum Generation Emergency'de fiyatlar Energy Offer Floor'a çekilir (MR1 III.2.5(c)) **[B]**. Potomac: ERCOT'ta 2025 RT kapasitesinin yüzde 35'i \$0 veya altında teklif edildi, nedeni PTC **[İ]**.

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

**Kaynak.** Canlı dosyalar **[C]**. BPM-002 r27 PDF s. 37: kapı saatleri EPT, dosya saatleri EST **[B]**. Alan adları [gridstatus](https://github.com/gridstatus/gridstatus) **[İ]**.

**Piyasalar arası fark.** ISO-NE: DST bitiş günü 25 saat, `02X`. MISO: yıl boyu EST, 24 saat. PJM `datetime_beginning_utc`, SPP fiyat dosyalarında `GMTIntervalEnd` (aralığın sonu), CAISO `INTERVALSTARTTIME_GMT`, NYISO `Time Zone` kolonu, ERCOT'ta NP4-190-CD ve NP6-905-CD için `DSTFlag`, NP6-788-CD için `repeatHourFlag` ([API tanımı](https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json)).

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

**Kaynak.** [M28 Rev. 105](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf), yürürlük 2026-12-01, §1A.1, §3.8, §8.2.1, PDF s. 28-29, 94-95 **[B]**.

**Piyasalar arası fark.**

| ISO | Yazılı biçim | İşaret | Fark |
|---|---|---|---|
| PJM | Enerji, congestion, kayıp için üç satır | Ücret pozitif | Üretici saatlik veya 5 dk sayaç sunabilir **[B]** |
| MISO | DA: `DA_ASSET_EN_HR` $=\sum_{CN}[\text{DA\_ASSET\_VOL}\times\text{DA\_LMP\_EN}+\text{DA\_ESR\_REBATE}]$. RT: `RT_ASM_NXE_CPN` $=\sum_i[(\text{NXE}_i+\text{SCHD\_OFFSET\_VOL})\,\text{RT\_LMP\_EN\_INT}/12](-1)+\dots$ | Ücret pozitif, arz negatif | Üretici RT enerjisi `RT_ASSET_EN` içinde değildir, `RT_ASM_NXE` ve `RT_ASM_EXE` içindedir **[B]** |
| SPP | `#RtEnergy5minAmt` $=\text{RtLmp5minPrc}\times[(\text{RtBillMtr}-\text{DaClrd})+(\text{RtToaBillMtr}-\text{DaToaClrd})-\sum_t\text{RtEnFin}]/12$ | Ücret pozitif | Tek LMP satırı; ikili program tutarın içinde netleşir **[B]** |
| NYISO | $(\min(AE_{iu},RTS_{iu})-DAS_{hu})\times LBMP^{RT}_{iu}\times S_i/3600$; LBMP negatifse veya rezerv pickup'ta $\min$ yerine $AE_{iu}$ | Kredi pozitif | Ödeme RT program artı Compensable Overgeneration ile sınırlı **[B]** |
| ISO-NE | Lokasyon bazlı Real-Time Adjusted Net Interchange Deviation × her LMP bileşeni | Üretim pozitif | Settlement aralığı 5 dk **[B]** |
| ERCOT | Hub: `RTEIAMT` $=-RTSPP\times(SSSK+DAEP+RTQQEP-SSSR-DAES-RTQQES)/4$. Load Zone buna metered load'u ayrı bir fiyatla ($RTSPPEW$), Resource Node metered üretimi meter price ile (S6) ekler | Ücret pozitif | 15 dk, tek SPP satırı. $DAEP$, $DAES$: DA alış ve satış; $RTQQEP$, $RTQQES$: trade alış ve satış; $SSSK$, $SSSR$: self-schedule; hepsi MW ([§6.6.3.1-6.6.3.3](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx), s. 6-167 ile 6-187) **[B]** |
| CAISO | Üç katman, S4 | Belgeye göre değişir | BPA aktarımı **[İ]** |

Kaynaklar: [MS-OP-029 r61](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip) B.1.4, D.1, D.25; [SPP Guide 3.1](https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip) §2.6, §2.7.1, yayım 2026-09-18; NYISO MST §4.5.2.1.1-2; MR1 III.3.2.1(d),(g).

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

**Kaynak.** M28 Rev. 105 §1A.1, §3.4, §3.8, PDF s. 18, 24-29 **[B]**.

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

**Kaynak.** MS-OP-029 r61 B.13, D.17, yürürlük 2026-11-11 **[B]**. SPP Guide 3.1 §2.6.3, §2.7.3 **[B]**. M28 §3.3, §5.3.1, §5.3.2.4-5 **[B]**. MR1 III.3.2.1(a) **[B]**.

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

**Kaynak.** [BPA EIM 101, 2018-09-13](https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20180913-september-13-2018-eim-101-workshop.pdf), PDF s. 75, 95-96; kodlar [BPA Mayıs 2022](https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20220526-eim-workshop.pdf) s. 39 **[İ]**. CC 64600, 64700, 64750. CAISO, EDAM'ın başladığı 2026-05-01'de bazı charge code'ları yeniden numaraladı ([BPA BP-26E Record of Decision, 2026-11-10](https://www.bpa.gov/-/media/Aep/rates-tariff/bp-26e/bp-26e-a-01-bp-26e-rod.pdf), PDF s. 13); bu rapordaki CC numaraları BPA'nın 2018 ve 2022 belgelerindendir, yeni liste okunamadı **[İ]**.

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

**Ne üretir, kim öder.** 15 dakikalık settlement point fiyatı ve üzerine kurulan ödemeyi üretir. Program ve trade'ler F9'daki RTSPP ile uzlaşır. Sayaçtaki üretim base point ağırlıklı bir sayaç fiyatı alır ([Section 6](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx) §6.6.3.1(4), 2026-12-01 metni) **[B]**:

$$
RTRMPR=\max\Big[-251,\ \sum_yw_y\,RTLMP_y+RTRDP\Big],\qquad w_y=\frac{b_y\,TLMP_y}{\sum_yb_y\,TLMP_y},\qquad b_y=\max\Big(0{,}001,\ \sum_r\max(0,\,BP_{r,y})\Big)
$$

$BP_{r,y}$ SCED'in sayaçtaki $r$ kaynağına verdiği base point'tir (MW), $RTRDP$ yalnız saniyeyle ortalanan enerji RDPA'sıdır. Bu yüzden "MWh × RTSPP" genel kural değildir: ERCOT eğitim özetlerinde hub'da DAM alışı üzerinde negatif fiyatlı bir terim ve Load Zone'da enerji ağırlıklı RTSPPEW ile fiyatlanan ikinci bir terim görülür ([2024_09](https://www.ercot.com/files/docs/2024/05/14/2024_09_Settlement_Energy_and_PTP_Obligations.pdf)) **[İ]**.

**Örnek (temsilî).** Üç 5 dakikalık çalıştırma \$25, \$40, \$310, adder yok. Zaman ağırlıklı fiyat \$125,00, 10 MWh'lik trade \$1.250,00 alır. Base point'leri 0, 36 ve 84 MW olan üretici aynı 10 MWh'i 0, 3, 7 dağılımıyla üretir. Sayaç fiyatı $(0{,}001\times25+36\times40+84\times310)/120{,}001=$ \$228,9983 olur ve **\$2.289,98** alır. 5 dakikalık değer \$2.290,00'dir, iki sent 0,001 MW alt sınırından gelir. Yani dispatch'i izleyen üretim sıçramanın değerini alır, trade almaz. Bu raporun 2026-12-28 öncesi metni üretime de \$1.250,00 yazıyordu, yanlıştı.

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

Yüzen k eşdeğeri, 3.400 TL RT fiyatı üzerinde: sessiz gün yüzde 0,00, yalnız RTO sapması \$1,288 ile yüzde 1,89, üç oran \$3,121 ile yüzde 4,57. Türkiye'de bu sapma için k yüzde 6, KÜPST yüzde 4,17, toplam yüzde 10,17'dir. Ortalama oranda PJM kaması Türkiye'nin yaklaşık yarısıdır. Eşitlik için PJM oranlarının toplamı \$6,94 olmalıdır. \$3,121 günlük oranların basit ortalamasıdır ve para tek ayda toplanmıştır: ilk yarının \$144,5 milyonluk LOC kredisinin \$91,0 milyonu Ocak 2026'dadır (Tablo 4-6, PDF s. 13) **[İ]**. Sıradan gün büyük olasılıkla ortalamanın altındadır. Dispatch Differential LOC (ortalama \$0,002) dahil değildir. Monitor tablosunun maksimum sütunu bu raporda kullanılmaz: H1 2026 RTO deviation maksimumu (0,017) kendi ortalamasının (1,288) altındadır ve Canceled Resources satırını tekrarlar. Aynı hata [Q3 2026 raporunda](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec4.pdf) da vardır (Tablo 4-15, PDF s. 18). Batı bölgesinde oran \$2,197'dir.

**Yayımlanan veri.** Türkiye `mcp-smp-imb`, `imb-qty`, `imb-vol`, KÜPST için uç nokta yok. PJM `rt_fivemin_hrl_lmps`, oranlar monitor tablosunda. Türk fiyat ve KÜPST sayıları eptr2 1.4.0 ile tutar **[C]**.

**Türkiye karşılığı.** Bu hesabın kendisi karşılaştırmadır.

#### S8. SPP Uninstructed Resource Deviation

**Ne üretir, kim öder.** Operating Tolerance dışına çıkan kaynağa 5 dakikalık ücret üretir. Kaynak öder, tahsilat Asset Owner'lara RT load ratio share ile dağıtılır. Aynı URD MWh'leri RUC make-whole dağıtımına da girer.

**Formül.**

$$
\text{RtURD5minAmt}=\begin{cases}\dfrac{(|URD|-Tol)\,|\text{RtLmp5minPrc}|}{12}&|URD|>Tol\ \text{ve XmptDev5minFlg}=0\\0&\text{diğer}\end{cases}
$$

$$
Tol=\begin{cases}\min(20,\ \max(5,\ 0{,}05\,P^{\max}))&P^{\max}>50\text{ MW}\\0{,}10\,P^{\max}&P^{\max}\le50\text{ MW}\end{cases},\qquad\text{RtURDDistHrlyAmt}=\text{RtURDBaaHrlyAmt}\times\text{RtLoadRatioShareHrlyFct}\times(-1)
$$

$URD$ gerçek ortalama MW eksi ramp'lı Setpoint ortalaması (MW), $P^{\max}$ RTBM Maximum Emergency limiti (MW), LMP mutlak değerle alınır. Blok DR Economic limiti, depolama şarj ve deşarj limitinin büyüğünü kullanır.

**Kaynak.** [SPP Protocols v121](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip) §4.4.4.1, PDF s. 207-209, 2026-11-03 **[B]**. Guide 3.1 §2.7.40-41, PDF s. 374-375, 396 **[B]**. Cümle v108'de (2024-07-16) yok, v110'da (2025-01-21) var; v109 kontrol edilmedi.

**Piyasalar arası fark.** S12 tablosu.

**Örnek (temsilî).** 200 MW kaynak, Setpoint 150 MW, çıkış saat ortasında 125 MW'a düşer. Tolerans yüzde 5 × 200 = 10 MW. 4. aralık: çıkış 130, URD 20, aşım 10 MW, LMP \$52: $10\times52/12=\$43,33$. 5 ile 8. aralıklar \$75,00, \$77,50, \$58,00, \$20,83, kalanlar sıfır. Saatlik **\$274,67**. 8,917 MWh URD RUC dağıtımına girer. Yüzde 12 load ratio share'li Asset Owner \$32,96 alır.

**Yayımlanan veri.** `RtURD5minAmt`, `RtURDHrlyAmt`, `RtURDDistHrlyAmt`, özel ekstre **[B]**. Kamu serisi bulunamadı.

**Türkiye karşılığı.** KÜPST. Yapı aynıdır, eşit toleransta SPP $1/0,05=20$ kat fiyatlar.

| Terim | KÜPST | SPP URD |
|---|---|---|
| Referans | BUDÜP, talimat sonrası plan | Ramp'lı Setpoint, talimatın kendisi |
| Sapma | $\lvert(UEVM-UEÇM)-BUDÜP\rvert$ | $\lvert URD\rvert$ |
| Tolerans | $m\times BUDÜP$; termik %5, rüzgâr %15, güneş %8 | $P^{\max}$'ın %5'i, 5 ile 20 MW arası; 50 MW altı %10 |
| Yalnız aşım | Evet | Evet |
| Fiyat tabanı | $\max(750,NPTF,SMF)$ | $\lvert LMP\rvert$ |
| Katsayı | 0,05; arızada 0,08; depolamada 0,10 | 1 |
| Dönem | Saat | 5 dakika |
| Paranın gittiği yer | SBDT | Yük, load ratio share |
| Enerji settlement'ının üstüne biner mi? | Evet | Evet |

#### S9. MISO Excessive ve Deficient Energy

**Ne üretir, kim öder.** Bir saatte en az 4 ardışık kötü aralıkta MISO Failure to Follow Dispatch bayrağı koyar. Üst eşik üstü enerji az ödenir, dispatch dışı enerjiye congestion yazılır, regülasyon ve kısa vadeli rezerv ödemesi geri alınır, hacim RT RSG dağıtımına girer. Kaynak öder.

**Formül.** Generation Resource, aralık başına:

$$
Band_i=\min\Big(30,\ \max\big(6,\ \min(5\,RT\_RR_i,\ \%12\times AVG\_SP)\big)\Big)
$$

$$
EXE\_T_i=AVG\_SP_i+Band_i-\min(RAMP\_ADJ,0),\qquad DFE\_T_i=AVG\_SP_i-Band_i-\max(RAMP\_ADJ,0)
$$

$$
EXE\_INT=\max(-RES\_LP\_VOL-EXE\_T_i,0),\qquad DFE\_INT=\max\big(DFE\_T_i-\max(-RES\_LP\_VOL,0),0\big)
$$

$$
FFDF\_HRLY=1\iff\text{EXE\_INT veya DFE\_INT saat içinde en az 4 ardışık aralıkta sıfırdan farklı}
$$

Yalnız bayrak varken:

$$
NXE_i=\min(-RES\_LP\_VOL,\ EXE\_T_i),\qquad EXP_i=\min\big(RT\_LMP\_EN\_INT,\ \max(Offer@AVG\_BP,0)\big)
$$

$$
RT\_ASM\_EXE\_CPN=\sum_i\big(EXE_i\times EXP_i\times(-1)+EEW_i\times EWP_i\big)/12
$$

$$
FFDF\_CH_i=\begin{cases}-LMP\_CC\times EXE_i/12&EXE_i\ne0,\ LMP\_CC<0\\LMP\_CC\times DFE_i/12&DFE_i\ne0,\ LMP\_CC>0\end{cases}
$$

`AVG_SP` ortalama setpoint (MW), `RT_RR` ramp (MW/dk), `RAMP_ADJ` paylaşılan ramp düzeltmesi, `RES_LP_VOL` profilli hacim (enjeksiyonda negatif), `LMP_CC` congestion bileşeni, `EEW`, `EWP` depolama aşırı çekiş hacmi ve fiyatı. Dispatchable Intermittent Resource yüzde 4 ve tek aralık kullanır.

**Kaynak.** MS-OP-031 r51 §D.3, §E.1, yürürlük 2026-12-01, PDF s. 25, 33-38, 124 **[B]**. MS-OP-029 r61 D.24-D.26, yürürlük 2026-11-11 **[B]**.

**Piyasalar arası fark.** Önce kalıcılığı test eden ve enerji ödemesini yöne göre kesen tek ISO'dur. Kısa kalmanın balancing dışındaki doğrudan maliyeti yalnız congestion terimidir ve yalnız pozitifken doğar.

**Örnek (temsilî).** Setpoint 200 MW, ramp 4 MW/dk. Band $\min(30,\max(6,\min(20,24)))=20$, DFE_T 180, EXE_T 220. 4 ile 8. aralıkta çıkış 176, 172, 170, 171, 178: DFE_INT 4, 8, 10, 9, 2, beş ardışık, FFDF = 1. Saatlik DFE $33/12=2,750$ MWh. LMP_CC 9, 10, 10, 10, 9 ile FFDF_CH $(36+80+100+90+18)/12=324/12=$ **\$27,00**. Aşırı üretim varyantı: 5 aralıkta 240 MW, EXE_T 220, LMP \$55, offer \$38: 20 MW \$55 yerine \$38 alır, ödeme \$12.077,08'den \$11.935,42'ye iner, kesinti **\$141,67**. Bölünmüş varyant: altı kötü aralık 3 + 3 ise 4'e ulaşmaz, FFDF 0.

**Yayımlanan veri.** `FFDF_HRLY`, `RT_ASM_EXE`, `RT_ASM_NXE`, `RT_FFDF_CHG_HR` **[B]**. Kamu serisi bulunamadı.

**Türkiye karşılığı.** Fazla enerji kesintisi pozitif dengesizliğe benzer. Kalıcılık bayrağının en yakını Art. 102/A, 105/A'daki SMF ile YGSMF farkının yüklenmesi ve [Karar 14908](https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-9.pdf)'in yüzde 85, 80, 70 teslim oranlarıdır.

#### S10. NYISO persistent undergeneration ve Compensable Overgeneration

**Ne üretir, kim öder.** Base point altında kalan Supplier'a aralık başına ücret, üstünde kalana ödenmeyen enerji üretir.

**Formül.**

$$
Charge=EnergyDiff\times\max(MPRC^{DAM},MPRC^{RT})\times\frac{S}{3600},\qquad EnergyDiff=\begin{cases}BP-Actual&\text{tolerans üstü}\\0&\text{negatif veya tolerans içi}\end{cases}
$$

$BP$ RTD Base Point (MW), $Actual$ sağlanan enerji (MW), $MPRC$ regülasyon kapasite fiyatı (\$/MW-saat), $S$ saniye. Tolerans sabit kısım UOL'nin yüzde 3'ü artı dinamik kısımdır (zaman sabiti başlangıçta 15 dakika). Fiyat enerji değil **regülasyon** fiyatıdır. Fazla tarafta ödeme $RTS_{iu}$ ile sınırlıdır: RT program artı UOL'nin yüzde 3'ü.

**Kaynak.** NYISO MST Rate Schedule 3-A §15.3A.1, §15.3A.1.1, PDF s. 455, §2.3, §4.5.2.1.1 **[B]**. 70% UOL'ye ulaşmış Fixed Block Unit ve regülasyon sağlayan Supplier kapsam dışıdır. Rüzgâr ve güneş muaftır.

**Piyasalar arası fark.** Rezerv ürününden fiyatlanan tek ücrettir. Metin toleransın düşüleceğini söylemez, bu yüzden uçurum olarak okuyoruz.

**Örnek (temsilî, dinamik tolerans yok).** UOL 300, BP 250, gerçek 230, regülasyon \$12 DA, \$18 RT, 5 dk. Tolerans 9 MW, fark 20 MW, ücret $20\times18\times300/3600=$ **\$30,00**. 8 MW açıkta sıfır. Fazla: program 250, gerçek 270, DA 200, LBMP \$45: $RTS=259$, ödeme $(259-200)\times45/12=$ **\$221,25**, üst 11 MW \$41,25 ödenmez.

**Yayımlanan veri.** Özel ekstre.

**Türkiye karşılığı.** KÜPST biçim olarak, ama KÜPST toleransı düşer. Fazla tarafta Türkiye $\min(NPTF,SMF)(1-l)$ öder, NYISO yüzde 3 üstünde hiç ödemez.

#### S11. PJM ve ISO-NE: ceza yok, MWh uplift dağıtımına girer

**Ne üretir, kim öder.** Balancing Operating Reserve oranını taşıyan sapma MWh'i üretir. Ayrı ceza satırı yoktur.

**Formül.** PJM, 5 dakikalık aralık:

$$
Dev_i=\begin{cases}|MW^{RT}_i-MW^{ref}_i|&\text{dispatch dışı ve }|MW^{RT}_i-MW^{ref}_i|/MW^{ref}_i>\%5\\0&\text{diğer}\end{cases}
$$

$$
Dev^{gen}_h=\frac{1}{12}\sum_{i=1}^{12}Dev_i,\qquad\text{assessed}=\begin{cases}Dev^{gen}_h&Dev^{gen}_h\ge5\text{ MWh}\\0&\text{diğer}\end{cases}
$$

$MW^{ref}$ yüzde 10'dan fazla dispatch dışıysa ramp limitli desired MW, yüzde 20'den fazlaysa dispatch LMP desired MW, ünite düştüyse, çalışmadıysa veya dispatch edilemiyorsa DA program MW'ıdır. ISO-NE, saatlik: $Dev=|\text{sayaç}-\text{Desired Dispatch Point}|$, DDP'nin yüzde 5'i veya 5 MWh altında 0.

**Kaynak.** M28 Rev. 105 §5.3.2.3, PDF s. 68-69 **[B]**. [ISO-NE Appendix F](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_append_f.pdf) §III.F.3.2, yürürlük 2026-11-01 **[B]**.

**Piyasalar arası fark.** İki test de uçurumdur: bant içinde sapma sıfır, dışında tamamı sayılır. SPP ve KÜPST yalnız aşımı sayar. "5 MWh'ten az" ifadesi tam 5,000'in değerlendirildiği anlamına gelir.

**Örnek (temsilî, PJM, 100 MW DA programlı dispatch edilemez ünite).** Sabit 5 MW sapma yüzde 5,0, üstünde değil: 0. Sabit 6 MW: 6,000 MWh. 5 aralıkta 10 MW: saatlik 4,167, 5'in altında: 0. 6 aralıkta 10 MW: 5,000 MWh. Tüm saat 30 MW: $30\times3,121=$ **\$93,63**.

**Yayımlanan veri.** "Operating Reserve (Balancing) charges" **[B]**, oranlar monitor tablosunda.

**Türkiye karşılığı.** Kamanın maliyet paylaştıran kısmı. PJM oranı k'nin aynasıdır: k sabit ve havuz değişken, PJM'de havuz belli ve oran değişkendir.

#### S12. Aynı ıska her kuralda

**Ne üretir, kim öder.** S8 ile S11 ve T5'i tek ıskada karşılaştırır. ERCOT ve CAISO formülü okunamadığından tabloda yoktur: ERCOT'ta Base Point Deviation Charge vardır, tahsilat load ratio share ile yüke gider, 2026 içindekiler sayfası bölümü "Set Point Deviation Charge" olarak yeniden adlandırılmış gösterir ([NPRR 285](https://www.ercot.com/files/docs/2010/10/13/285nprr_01_generation_resource_base_point_deviation_charge_c.doc), [Protocols](https://www.ercot.com/files/docs/2026/05/29/June-1-2026-Nodal-Protocols.pdf)) **[İ]**. CAISO'da dispatch sapması RTD LMP'den CC 64750 ile hesaplaşır, CC 6045 Balancing Test'te başarısızlık ücretidir, CC 6046 günlük ortalama mutlak UIE yüzde 5'ten veya 2 MW'tan (hangisi büyükse) azsa alınan kredidir **[İ]**. Yani Batı'da KÜPST toleransının en yakını ücret değil kredidir.

**Örnek (temsilî).** 100 MW santral talimatını tam saat 30 MW ıskalar. RT LMP \$68,31, pozitif congestion \$8,00, regülasyon \$18,00.

| Kural | Tolerans | Ücretlenen MWh | Oran | Doğrudan maliyet | \$/MWh |
|---|---|---:|---:|---:|---:|
| SPP URD | 5 MW, aşım | 25 | 68,31 | **\$1.707,75** | 56,92 |
| NYISO | 3 MW, uçurum | 30 | 18,00 | **\$540,00** | 18,00 |
| MISO FFDF_CH | 12 MW, aşım | 18 | 8,00 | **\$144,00** | 4,80 |
| PJM sapma | Uçurum, %5 ve 5 MWh | 30 | 3,121 | **\$93,63** | 3,12 |
| KÜPST, aynı fiyat \$ | 5 MW, aşım | 25 | 3,4155 | **\$85,39** | 2,85 |

Hepsi normal balancing satırının üstüne biner. KÜPST'ün SPP'nin 20'de biri olması yanıltıcıdır: Türkiye aynı 30 MWh'e k kamasını da uygular (\$4,10/MWh) ve SPP 5 dakikalık bir kaçışı da ücretlendirir. Kama için RTO içinde eş yoktur, en yakını S27'deki Order 890 kademeleridir.

#### Uplift ölçeği

Bir fiyat, start ve no-load maliyeti olan üniteyi ödeyemediği için uplift doğar. Her ISO aynı niceliği hesaplar: $\max(0,\text{teklif edilen maliyet}-\text{piyasa geliri})$. Farklar netleşme penceresi, kimin ödediği ve hangi sapmanın sayıldığıdır.

| ISO | Kalem | Tutar | Kaynak |
|---|---|---:|---|
| PJM | Enerji uplift kredisi 2025 | \$764,8 milyon, +%183,4 | [Monitor 2025 §4](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec4.pdf) **[İ]** |
| MISO | DA RSG 2025 | \$47,8 milyon, +%55 | [Potomac 2025](https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf) **[İ]** |
| NYISO | Garanti ödemesi 2025 | \$81 milyon, +%102 | [Potomac 2025](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf) **[İ]** |
| SPP | Make-whole 2025 | \$257 milyon, %54 RUC | [SPP MMU 2025](https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf) **[İ]** |
| SPP | Revenue neutrality 2025 | \$290 milyon | Aynı **[İ]** |
| ERCOT | RUC make-whole 2025 | \$21 milyondan çok; clawback \$4,5 milyon | Potomac 2025 ERCOT, PDF s. 99 **[İ]** |

#### S13. PJM operating reserve kredisi ve ücreti

**Ne üretir, kim öder.** PJM'i izlerken para kaybeden kaynağa make-whole kredisi üretir. DA kredisi temizlenen DA talep, DEC, UTC sink ve ihracata yazılır. Balancing kredisi birimin neden çalıştığına göre sapmalara veya RT yük artı ihracata gider, kararı PJM'in BORCA analizi verir.

**Formül.**

$$
DA\ OR\ Credit_{u,d}=\max\Big(\sum_hOffer^{DA}_{u,h}-\sum_hq^{DA}_{u,h}\lambda^{DA}_{u,h},\ 0\Big)
$$

$$
BOR\ Credit_{u,seg}=\max\Big(\sum_{i\in seg}Offer^{RT}_{u,i}-V^{DA}-V^{Bal}-C^{DA\,OR}-R^{SR}-R^{NSR}-R^{Sec}+MRNO-C^{React},\ 0\Big)
$$

$$
DA\ OR\ Offset=\max(DA\ OR\ Target-BOR\ Target,\ 0)
$$

$$
Rate^{dev}_{r,d}=\frac{Credits^{dev}_{r,d}}{\sum_pDev_{p,r,d}},\qquad Charge^{dev}_{p,r,d}=Rate^{dev}_{r,d}\times Dev_{p,r,d}
$$

$$
Dev^W_{p,loc,h}=\frac{1}{12}\sum_i\Big|D^{DA}+DEC^{DA}+UTC^{DA}+X^{DA}-D^{RT}-X^{RT}-LR^{DA}\Big|_i
$$

$Offer$ start, no-load ve enerji offer'ı (\$). $V^{DA}$, $V^{Bal}$ DA ve balancing piyasa değeri, $C^{DA\,OR}$ ödenmiş DA kredisi, $R$ ürün bazında maliyet üstü rezerv geliri, $MRNO$ Market Revenue Neutrality Offset, $C^{React}$ reaktif make-whole (\$). $D$ talep, $DEC$ decrement, $UTC$ sink'teki UTC, $X$ ihracat, $LR$ DA load response (MW). $seg$ işletme segmenti, $r$ RTO, East, West. Withdrawal sapması "her zone, hub ve arayüz için ayrı" hesaplanır, aynı zone'daki uzun ve kısa pozisyon netleşir. H1 2026 oranları (\$/MWh, günlük oranların ortalaması): RTO reliability 1,471; East reliability 0,036; RTO deviation 1,288; East deviation 0,958; West deviation 0,034; LOC 0,875; DD LOC 0,002.

**Kaynak.** M28 Rev. 105 §5.2.1, §5.3.1-5.3.2.5, PDF s. 47-53, 66-71 **[B]**. Monitor Q2 2026 Tablo 4-13, 4-14 **[İ]**.

**Piyasalar arası fark.** S15 ile S20. PJM on ayrı oran hesaplar.

**Örnek (temsilî, HiGHS).** A 0-60 MW \$20. B 0-40 MW \$35. C 20-50 MW \$50, no-load \$200/h, start \$1.000. DA talep 70, 90, 98, 80: C kapalı, maliyet \$8.230, LMP her saat \$35. RT talep 72, 92, 112, 82: C yalnız 3. saatte 20 MW asgarisinde açılır, A 60, B 32, C 20, maliyet \$10.430. C sabitken B marjinal, LMP **\$35**. C $20\times35=\$700$ kazanır, maliyeti $1.000+200+20\times50=\$2.200$, kredi **\$1.500**. Günlük sapma LSE-1 14, LSE-2 6, INC 6, dispatch dışı üretici 4, toplam 30 MWh: oran **\$50,00/MWh**, sırasıyla \$700, \$300, \$300, \$200. BORCA reliability derse aynı \$1.500, 358 MWh yük ve ihracata **\$4,19/MWh** olur. Sınıflandırma gerçek para taşır.

**Yayımlanan veri.** "Operating Reserve (Day-ahead)", "(Balancing)" satırları **[B]**. PJM `gen_specific_uplift_credit` **[C]** yukarıda geçti. 18 CFR 35.28 raporları zone 20 gün, kaynak 90 gün.

**Türkiye karşılığı.** Fark Tutarı (T6). Aynı fikirdir ama iki sınırla: yalnız GÖP içindir ve hacme göre yazılır, sapmaya göre asla. Türkiye'de RT taahhüt make-whole'u yoktur, talimatlı ünite enerjide T2 ödemesini alır, start maliyeti settlement kalemi değildir.

#### S14. PJM LOC, fast-start uplift'i ve DA offset

**Ne üretir, kim öder.** Kârlı çıkışının altında tutulan üniteye kredi üretir. LOC balancing sapmalarına, Dispatch Differential LOC RT yük ve ihracata yazılır.

**Formül.**

$$
LOC\ Credit_{u,i}=\max\Big(\frac{LOC\ Dev_{u,i}\times\lambda^{RT}_{u,i}-Total\ LOC\ Offer_{u,i}}{12},\ 0\Big)
$$

Dispatch Differential biçimi F12'dedir. $LOC\ Dev$ son offer'daki desired MW eksi gerçek MW'tır.

**Kaynak.** M28 Rev. 105 §5.2.6, §5.2.9, PDF s. 56-61, 64-65 **[B]**. M11 §2.1, §2.7 **[B]**.

**Örnek (temsilî).** S13'ün 3. saati, C fast-start: composite $50+1.000/(50\times1)+200/50=\$74$. Pricing A 60, B 40, C 12, LMP \$74. C $20\times74=\$1.480$ alır, make-whole \$720'ye iner. B 32 MW'ta tutulur, \$74'te 40 ister: pricing RAC $40\times39=\$1.560$, dispatch RAC $32\times39=\$1.248$, DDLOC **\$312**. Piyasa dışı toplam \$1.032, ama saatin her MWh'i \$35 yerine \$74 öder. LOC: 40 MW kesinti, LMP \$62, offer \$45: aralık başına \$56,67, saatte **\$680,00**. Offset: DA hedefi \$1.000, BOR hedefi \$400, offset \$600, DA kredisi **\$400**.

**Yayımlanan veri.** Monitor kategorileri, "Lost Opportunity Cost" ve "Dispatch Differential".

**Türkiye karşılığı.** F12'ye bakınız.

#### S15. MISO Revenue Sufficiency Guarantee

**Ne üretir, kim öder.** MISO'nun taahhüt ettiği ünite için Total Production Cost'un geri kazanımını üretir. DA RSG DA çekişine, RT RSG üç kovaya gider.

**Formül.**

$$
DA\_ASOF\_MWP=\max(\text{Total Production Cost}-DA\_RSG\_EN\_VAL\_TOTAL,\ 0)
$$

$$
RT\_ASOF\_MWP=\max(\text{Total Production Cost}-RT\_RSG\_EN\_VAL\_CP,\ 0)\times(\text{tam ödeme kriterleri})
$$

$$
RT\_RSG\_DIST1\_HR=CMC\_DIST+DDC\_DIST+VLR\_DIST
$$

$$
MISO\_DDC\_RATE=\frac{DDC\_CREDIT}{\max(MISO\_DDC\_DEV\_VOL+HEADROOM,\ ECON\_COM\_CAP\_VOL)},\qquad DDC\_DIST=DDC\_DEV\_VOL\times MISO\_DDC\_RATE
$$

CMC Constraint Management Charge, DDC Day-Ahead Deviation and Headroom Charge, VLR Voltage and Local Reliability. `DDC_DEV_VOL` Asset Owner net pozitif sapması (MWh), `HEADROOM` RAC taahhütlü ünitelerin azami dispatch'i eksi çıkış ve rezervi (MWh), `ECON_COM_CAP_VOL` ekonomik taahhütlü kapasite (MWh). MS-OP-029 r61'den beri (yürürlük 2026-11-11, docket ER26-3755-000) bildirim son saatindeki kapasite sapması beş gün öncesi miktarı toplamaz; enerji + regülasyon + spinning + supplemental ile enerji + short-term reserve toplamlarından büyüğünü alır. Daha eski günlerin settlement'ında eski toplam geçerlidir. 2026-12-28'de okundu.

**Kaynak.** MS-OP-029 r61 B.11-B.12, D.14-D.15, PDF s. 298-307 **[B]**. MS-OP-031 r51 §D.7, PDF s. 49 **[B]**.

**Piyasalar arası fark.** DA'da netleşme günlük, RT'de Commitment Period bazındadır. İlk geçişte toplanamayan RT RSG ikinci geçişe, sonra load ratio share ile RNU'ya gider.

**Örnek (temsilî).** DDC kredisi \$1.500, sapma 300 MWh, headroom 50, ekonomik kapasite 200: oran $1.500/\max(350,200)=$ **\$4,2857/MWh**. 30 MWh'lik Asset Owner **\$128,57** öder.

**Yayımlanan veri.** `DA_RSG_MWP`, `RT_RSG_MWP`, `DA_RSG_DIST`, `RT_RSG_DIST1`, `MISO_DDC_RATE` **[B]**. Tahmin edilen kamu dosya adı 404 döndü **[C]**.

**Türkiye karşılığı.** DA kısmı için Fark Tutarı, RT kısmı için yok.

#### S16. MISO Price Volatility Make-Whole

**Ne üretir, kim öder.** 5 dakikalık sinyali izleyen kaynağı korur.

**Formül.**

$$
RT\_PV\_MWP\_HR=\sum_{Asset}\big[DA\_MAP\cdot PERF\_FCT\cdot RR\_FCT+RTORSGP\cdot PERF\_FCT\cdot RR\_FCT\big]
$$

`DA_MAP` enerji, regülasyon, spinning, supplemental, DRC, URC ve STR katkılarının toplamıdır, MISO işaretinde ödeme negatif olduğu için MIN ile sıfırda kesilir. `RTORSGP` gelir katkıları eksi maliyet, aynı kesme. `PERF_FCT` kaynağın dispatch'i ne kadar izlediğine göre uygun saatlik pay. Performans oranı %80'in üstündeyse 1, %20'nin altındaysa 0, arada doğrusaldır. `RR_FCT`, zaman ağırlıklı RT ramp hızının DA ramp hızına oranıdır ve 0 ile 1 arasında tutulur. Manual redispatch sırasında ikisi de 1'dir.

**Kaynak.** MS-OP-029 r61 D.16.3, PDF s. 322, yürürlük 2026-11-11 **[B]**. Çarpanlar: MS-OP-031 r51 §D.8.3-D.8.4, PDF s. 104-109, yürürlük 2026-12-01 **[B]**, 2026-12-28'de okundu.

**Örnek (temsilî).** DA_MAP −\$400, RTORSGP 0, iki faktör 1: MISO işaretiyle \$400. PERF_FCT 0,75: \$300.

**Yayımlanan veri.** `RT_PV_MWP` özel. Uplift `MISO_PV_MWP_UPLIFT` ile RNU içinde.

**Türkiye karşılığı.** Yoktur.

#### S17. ISO-NE NCPC

**Ne üretir, kim öder.** DA ve RT make-whole üretir, dağıtım kredi kategorisine bağlıdır.

**Formül.**

$$
DA\ NCPC_u=\max\Big(0,\ \sum_hCost^{\text{Enerji ve DA AS}}_{u,h}-\sum_h(\lambda^{DA}_h+FER\ Price_h)q_{u,h}-DA\ AS\ Revenue\Big)
$$

$$
RT\ Commitment\ NCPC=\max(0,\ Cost_{MinRun}-Rev_{MinRun})+\big[\max(0,\text{azami net gelir})-\text{gerçek net gelir}\big]_{\text{MinRun sonrası}}
$$

$FER\ Price$ Forecast Energy Requirement Price (\$/MWh), Day-Ahead Price'ın parçasıdır.

**Kaynak.** ISO-NE Appendix F §III.F.2.1.5-6, §III.F.2.2.2.5, §III.F.3.1.2, §III.F.3.2, yürürlük 2026-11-01 **[B]**.

**Piyasalar arası fark.** Kalan DA NCPC, DEC dahil Day-Ahead Load Obligation payına gider. RT kredisi Minimum Run Time'da ayrılır, sonrasında ünite en iyi durma noktasına göre ödenir. Birkaç RT kategorisi RT Load Obligation'a, yerel ikinci contingency §III.F.3.3'e, kalanı mutlak sapma payına gider.

**Örnek (temsilî).** Maliyet \$2.200, gelir \$700: NCPC **\$1.500**.

**Yayımlanan veri.** Zonal NCPC Report 20 gün, Resource-Specific NCPC Report 90 gün, Operator-Initiated Commitment Report (§III.F.4) **[B]**. Canlı `monthlyassetncpc` yukarıda **[C]**.

**Türkiye karşılığı.** Fark Tutarı. Kaynak bazlı raporun EPTR eşi yoktur.

#### S18. NYISO BPCG ve DAMAP

**Ne üretir, kim öder.** Teklif üretim maliyeti için günlük garanti ve ISO üniteyi aşağı çektiğinde DA marjını koruyan ödeme üretir.

**Formül.** DA BPCG:

$$
BPCG^{DA}_g=\max\Big(\sum_{h=1}^{N}\Big[\int_{MGH_{gh}}^{EH_{gh}}C_{gh}\,dE+MGC_{gh}MGH_{gh}+SUC_{gh}NSUH_{gh}-LBMP_{gh}EH_{gh}-NASR_{gh}\Big],\ 0\Big)
$$

DAMAP, enjeksiyon programlı ünite:

$$
DMAP_h=\max\Big(0,\ \sum_{i\in h}CDMAP_i\Big),\qquad CDMAP_i=CDMAP^{en}_i+\sum_pCDMAP^{res}_{ip}+CDMAP^{reg}_i
$$

$$
CDMAP^{en}_i=\Big[(DAS-LL_i)RTP_i-\int_{LL_i}^{DAS}DAB\,dq\Big]\frac{S_i}{3600}\quad\text{eğer }RTS_i<DAS
$$

$$
CDMAP^{en}_i=\min\Big\{\Big[(DAS-UL_i)RTP_i+\int_{DAS}^{UL_i}RTB\,dq\Big]\frac{S_i}{3600},\ 0\Big\}\quad\text{eğer }RTS_i\ge DAS
$$

$EH$ DA enerji, $MGH$ asgari üretim segmenti (MWh), $C$ artımsal bid, $MGC$ Minimum Generation Bid (\$/MWh), $SUC$ Start-Up Bid, $NSUH$ start sayısı, $NASR$ net yan hizmet geliri (\$). $DAS$ DA program, $RTS$ RT program, $RTP$ RT fiyat, $DAB$, $RTB$ DA ve RT bid'i. $UL_i=\min(RTS_i,\max(AE_i,EOP_i))$; $RTS_i<EOP_i$ ise $LL_i=\max(\min(\max(RTS_i,\min(AE_i,EOP_i)),DAS),0)$, değilse $LL_i=\max(\min(RTS_i,\max(AE_i,EOP_i),DAS),0)$. Integral yazımları PDF metin katmanı karıştığı için bizim çözümümüzdür; BPCG'de üstte $EH$, altta $MGH$ olduğu metin katmanından teyitlidir.

**Kaynak.** NYISO MST Attachment C §18.2.2, PDF s. 607; Attachment J §25.1-25.3, yürürlük 2025-10-31, ER26-1265-000 **[B]**. §25.4 ve §25.5 ödemeyi sınırlar, okunmadı.

**Piyasalar arası fark.** DA garantisi tüm günü netler. RT BPCG bid moduna göre uygunluk kuralları taşır. DAMAP PJM'in DA LOC'unun ve MISO DA_MAP'in eşidir.

**Örnek (temsilî).** BPCG: asgari üretim \$1.000, no-load \$200, start \$1.000, gelir \$700, net AS \$100: $\max(2.200-700-100,0)=$ **\$1.400**. DAMAP, düz bid'ler: DA 100 MW \$40. Dokuz aralık 70 MW'a, RTP \$60: $(30\times60-30\times40)/12=+\$50,00$. Üç aralık 130 MW, RTP \$50, RT bid \$45: $\min(-30\times50+30\times45,0)/12=-\$12,50$. Saat $450-37,50=$ **\$412,50**.

**Yayımlanan veri.** Monitor DAM, RT, DAMAP kategorileri **[İ]**.

**Türkiye karşılığı.** Fark Tutarı. DAMAP'ın eşi yoktur: aşağı talimatlı santral $\min(\text{offer},SMF)$ veya offer'ını öder.

#### S19. SPP make-whole ve dağıtım

**Ne üretir, kim öder.** DA load obligation ile fonlanan DA Make Whole Payment ve RTBM sapmalarıyla fonlanan RUC Make Whole Payment üretir.

**Formül.**

$$
\#\text{RtMwpDistHrlyAmt}=\text{RtMwpBaaDistRate}\times(\text{RtDevHrlyQty}+\text{RtDcTieMwpDistAdjHrlyQty})
$$

$$
\text{RtDevHrlyQty}=\text{RtNetSlDev}+\text{RtMinLimitDev}+\text{RtMaxLimitDev}+\text{RtOutageDev}+\text{RtStatusDev}+\text{RtRucScDev}+\text{RtRucCommitDev}+\text{RtURDDev}
$$

$$
\text{RtMwpBaaDistRate}=\frac{\sum\text{make-whole}-\text{yerel güvenilirlik ödemeleri}}{\sum\text{tüm Asset Owner RTBM MW sapmaları}}
$$

Sekiz terim tiplerine göre sapma MWh'idir, işletme limiti değişikliği de sapma sayılır.

**Kaynak.** SPP Guide 3.1 §2.6.12-13, §2.7.8, §2.7.10, 2026-09-18 **[B]**.

**Piyasalar arası fark.** RTO West'ten beri oranlar BA alanı bazındadır (East, West) ve DC tie düzeltmesi taşır.

**Örnek (kısmen gerçek).** 2025 RUC make-whole \$257 milyonun yüzde 54'ü, günlük ortalama \$380.219 **[İ]**. **Varsayılan** günlük 400.000 MWh sapmada oran \$0,9505/MWh, 1.500 MWh'lik Asset Owner **\$1.425,82** öder.

**Yayımlanan veri.** `RtMwpDistHrlyAmt`, `DaMwpMpAmt` özel, agrega MMU raporunda.

**Türkiye karşılığı.** T6.

#### S20. ERCOT RUC, CAISO BCR ve netleşme penceresi

**Ne üretir, kim öder.** ERCOT RUC garantisi ve fazla gelirin clawback'ini üretir. ERCOT maliyeti önce kapasite açığı olan QSE'lere, kalanı load ratio share ile tüm QSE'lere yazar **[İ]**.

**Formül (yalnız yapı; Protocols'ün RUC bölümü okunmadı).**

$$
\text{Make-whole}=\max(\text{Garanti}-\text{Gelir},\ 0),\qquad\text{Clawback}=\max(\text{Gelir}-\text{Garanti},\ 0)
$$

**Kaynak.** Potomac 2025 ERCOT SOM, PDF s. 99-102 **[İ]**. [Bildirim M-C110525-01](https://www.ercot.com/services/comm/mkt_notices/M-C110525-01) `RUCCBFR` ve `RUCCBFC` faktörlerinin kaldırıldığını, clawback'in yüzde 100 olduğunu söyler **[İ]**. İki metin kapsamda çelişir: biri opt-out kaynakları, öteki ücretin tamamını söyler, çözülemedi.

**Piyasalar arası fark.** PJM, MISO, SPP, NYISO ve ISO-NE metinlerinde clawback bulunmadı. CAISO BCR formülü bulunamadı, BPA yalnız WEIM uplift'lerinin ölçülen talebe göre yayıldığını ve kodları (6478, 64770, 67740, 69850) verir **[İ]**.

**Örnek (temsilî).** Garanti \$2.000. Gelir \$1.400: make-whole **\$600**. Gelir \$2.600: clawback **\$600**. Netleşme penceresi parayı değiştirir: bir ünite sabah maliyet \$2.200, gelir \$700; akşam maliyet \$1.800, gelir \$2.800. Commitment veya segment bazında (MISO RT, PJM balancing, ISO-NE MinRun, SPP RUC) ödeme \$1.500. Günlük netleşmede (NYISO DA, MISO DA) **\$500**.

**Yayımlanan veri.** ERCOT için doğrulanmadı.

**Türkiye karşılığı.** Yok. Simetri olarak en yakını negatif olabilen YEKBED'dir (D10).

#### T6. Fark Tutarı

**Ne üretir, kim öder.** Yuvarlama, blok ve esnek tekliflerden doğan GÖP farkını üretir. Satış teklifi uplift'i (SFT) GÖP alıcılarına alış payıyla, alış teklifi uplift'i (AFT) satıcılara satış payıyla, yuvarlama kalanı (YFT) iki tarafa hacimle yazılır.

**Formül.** Metin birim tutarı tanımlar, prosedür denklemleri görüntü olduğundan aşağıdaki yazım tanımlı terimlerden yeniden kurulmuştur:

$$
AOPTF=\frac{\sum PTF\times q}{\sum q},\qquad ÜFB_b=\max(P_b-AOPTF,\ 0),\qquad FT_i=SFT\times\frac{\text{Alış}_i}{\sum\text{Alış}}
$$

$AOPTF$ kabul edilen saatlerin ağırlıklı PTF'si, $ÜFB$ üretici fazlasını negatif olmayan tutan birim tutar, $q$ MWh, $FT_i$ alıcı $i$'nin payı (TL).

**Kaynak.** DUY Art. 53/A **[B]**. [Usul ve Esaslar Art. 12](https://www.epias.com.tr/wp-content/uploads/2022/09/Gun-Oncesi-Piyasasi-Tekliflerinin-Yapisi-ve-Tekliflerin-Degerlendirilmes....docx) (2022 kopyası) **[B]**. [Fark Tutarı Prosedürü](https://www.epias.com.tr/wp-content/uploads/2019/08/Fark-Tutar%C4%B1-Prosed%C3%BCr%C3%BC_v2_09.08.2019.docx) **[B]**.

**Örnek (temsilî).** T1 bloğu: $3.150-3.050=100$ TL/MWh, 2.000 MWh, 200.000 TL. GÖP alışlarının yüzde 10'una sahip alıcı 20.000 TL öder.

**Yayımlanan veri.** `dam-diff`.

**ABD karşılığı.** S13 ile S20. Fark Tutarı yalnız GÖP'tedir ve sapma bazlı dağıtımı yoktur.

#### S21. Congestion rent ve FTR fonlaması

**Ne üretir, kim öder.** Kısıt yüzünden yükün üreticiye ödenenin üstünde verdiği parayı üretir. Hedef tahsis oranında FTR sahiplerine gider.

**Formül.**

$$
CR_h=\sum_n(W_{n,h}-I_{n,h})\,\pi^C_{n,h}=\sum_k\mu_{k,h}F^{\max}_k,\qquad TA_{f,h}=Q_f\,(\pi^C_{sink,h}-\pi^C_{source,h})
$$

$$
Credit_{f,h}=\begin{cases}TA_{f,h}&\sum TA^{+}\le CR_h\\TA_{f,h}\times CR_h/\sum TA^{+}&\sum TA^{+}>CR_h\end{cases},\qquad Excess_h=\max\Big(CR_h-\sum TA^{+},\ 0\Big)
$$

$W$, $I$ çekiş ve enjeksiyon (MWh), $\pi^C$ congestion bileşeni, $\mu_k$ shadow price (\$/MWh), $F^{\max}_k$ limit (MW), $Q_f$ FTR miktarı (MW), $TA$ hedef tahsis (\$). İkinci eşitlik limitlere uyan kayıpsız dispatch için geçerlidir.

**Kaynak.** M28 Rev. 105 §8.1, §8.4, §8.4.2-8.4.4, PDF s. 92, 97-100 **[B]**.

**Piyasalar arası fark.**

| ISO | Rant kime | Açık | Fazla |
|---|---|---|---|
| PJM | FTR sahipleri, saatlik, orantılı | Saat içinde orantılı, Congestion Credit Deficiency taşınır, yıl sonu kalan FTR sahiplerine uplift | Beş aşama: ay, önceki aylar, ileri taşıma, ARR açığı, ARR sahipleri **[B]** |
| MISO | `FTR_HR_ALC`, sonra aylık ve yıllık tahsis | `FTR_GUL` uplift, `FTR_FFG` tam fonlama garantisi | Fazla congestion fonu **[B]** |
| SPP | TCR sahipleri, saatte tam fonlu | TCR sahiplerine günlük orantılı uplift | Ay sonuna taşınır, sonra ARR yolu **[B]** |
| NYISO | TCC sahipleri; Net Congestion Rents = Rents − TCC Payments − O/R-t-S ve U/D (Formula N-1) | Aynı formül | Net rant aylık Transmission Owner'lara ([OATT Att. N](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOOATT.pdf)) **[B]** |
| ISO-NE | FTR sahipleri, **aylık**, DA artı RT Congestion Revenue | Ay içinde orantılı | Yıl sonuna taşınır (MR1 III.5.2.5-6) **[B]** |
| ERCOT, CAISO | Doğrulanmadı | | |

**Örnek (temsilî, HiGHS).** Eşit reaktanslı üç bara. G1 bara 1 \$20, 400 MW. G2 bara 2 \$45, 300 MW. Yük bara 3'te 300 MW, hat 1-3 limiti 120 MW, shift factor 2/3 ve 1/3. Dispatch G1 60, G2 240, $\mu=\$75$. LMP 20, 45, 70. Yük \$21.000 öder, üretici $60\times20+240\times45=\$12.000$ alır, rant **\$9.000** $=75\times120$. Uygulanabilir FTR defteri: 100 MW 1→3 (\$5.000) ve 80 MW 2→3 (\$2.000), hat akışı 93,3 MW, toplam \$7.000, tam fonlu, **fazla \$2.000**. Fazla satılmış defter: 150 MW 1→3 ve 120 MW 2→3, akış 140 MW, hedef \$10.500, oran 0,8571, kredi **\$6.428,57** ve **\$2.571,43**. Ağın taşıyabildiğinden fazla FTR satmak underfunding'in kaynağıdır.

**Yayımlanan veri.** PJM "Transmission Congestion" satırları, MISO `FTR_HR_ALC`, `FTR_FFG`, `FTR_GUL`, SPP `TcrFundHrlyAmt`, `TcrUpliftDlyAmt` **[B]**. Bağlayıcı kısıtlar kamuya açıktır.

**Türkiye karşılığı.** Rant ve FTR yoktur. `congestion-cost` S22'dedir.

#### S22. Balancing congestion ve Türk alternatifi

**Ne üretir, kim öder.** DA ile RT arasındaki rant değişimini üretir. PJM'de RT yük artı ihracata yazılır.

**Formül.**

$$
BC_i=\sum_n\Big[\frac{(W^{RT}_{n,i}-W^{DA}_n)-(I^{RT}_{n,i}-I^{DA}_n)}{12}\Big]\pi^{C,RT}_{n,i}+\text{explicit}+\text{inadvertent}+JOA+\text{pseudo-tie iadesi}
$$

**Kaynak.** M28 Rev. 105 §8.2.1, §8.4.5-6, PDF s. 92-95, 100-101 **[B]**.

**Piyasalar arası fark.** ISO-NE RT Congestion Revenue'yu aynı aylık FTR havuzuna ekler, RT açığı FTR ödemesini düşürür. PJM FTR sahibini RT açığından korur. MISO'da `MISO_RT_HR_CG_FND` FTR fonlamasını besler. Bu fark bir FTR değerleme modelinin ISO'lar arasında taşınamayacağı anlamına gelir.

**Örnek (temsilî).** S21 ağı, hat RT'de 110 MW'a düşer. G1 30, G2 270, LMP değişmez. Üreticiye balancing $-30\times20+30\times45=+\$750$, RT rant \$8.250, DA'dan \$750 düşük. PJM bunu 300 MWh'e **\$2,50/MWh** yazar. Türkiye aynı ağda: 300 MW bara 1'de \$20 PTF. TEİAŞ 240 MW'ı baraya 2'ye taşır, yukarı \$45, aşağı \$20: 1 kodlu maliyet $240\times25=$ **\$6.000**. Tüketici $6.000+6.000=\$12.000$ öder. Nodal tarafta \$21.000 brüt eksi ARR ve FTR ile dönen \$9.000 = **\$12.000**. Fiziksel maliyet aynıdır, $75/MWh shadow price'ı kimin gördüğü ve rantın kime ait olduğu değişir.

**Yayımlanan veri.** "Transmission Congestion (Balancing)" **[B]**.

**Türkiye karşılığı.** 1 kodlu talimat maliyeti, `congestion-cost`, SBDT'ye akar (T7).

#### S23. Marjinal kayıp fazlası iadesi

**Ne üretir, kim öder.** Kaybı marjinalden fiyatlamanın fazlasını üretir. PJM'de yük ve ihracata, MISO ve SPP'de kayıp havuzlarına, ISO-NE'de Marginal Loss Revenue Load Obligation'a döner.

**Formül.** İki bara, karesel, kısıt yok ve PJM ile MISO iadesi:

$$
\lambda_A=\lambda_B(1-2rf),\qquad Surplus=L_B\lambda_B-\sum_gq_g\lambda_g=rf^2\lambda_B
$$

$$
Credit_{p,h}=TotalLossCharges_h\times\frac{Load_{p,h}+Exports_{p,h}}{\text{Total Load}_h+Exports_h}
$$

$$
RT\_LOSS\_DIST\_HR=\sum_{assets}(MISO\_LOSS\_SURPLUS\times LP\_FCT\times LP\_LRS\_FCT)
$$

$$
LP\_FCT=\frac{LP\_LOSS\_MLC}{MISO\_LOSS\_MLC},\quad LP\_LRS\_FCT=\frac{WDR\_MTR}{LP\_WDR\_MTR},\quad LP\_LOSS\_MLC=\min\Big(\sum_{LP}MLC\_ASSET+IMPORT\_LOSS\_FCT,\ 0\Big)
$$

$r$ hat direnç terimi (1/MW), $f$ akış (MW), `RT_OCL` fazla toplanan kayıp (\$), `WDR_MTR` çekiş sayacı (MWh), $MLC\_ASSET=(SCLD\_GEN-WDR\_MTR)\times RT\_LMP\_LS$.

**Kaynak.** M28 Rev. 105 §9.4, s. 110 **[B]**. MS-OP-029 r61 D.2, s. 194-202 **[B]**. SPP Guide §2.7.20 **[B]**. MR1 III.3.2.1(j)-(m) **[B]**.

**Piyasalar arası fark.** PJM tek havuzdur. MISO'da havuz faktörü sonra load ratio. SPP'de Settlement Area havuzları artı hub ve dış arayüz için BA havuzu. NYISO "Residual Loss Payment". ISO-NE'de katılımcı ikili işlemini bu yükümlülüğe seçebilir.

**Örnek (temsilî, tam KKT).** G_A $20a+0,01a^2$, G_B $30b+0,01b^2$, yük 1.000 MW B'de, kayıp $5\times10^{-5}a^2$. G_A 698,43, G_B 325,96 MW, kayıp 24,39 MWh, ortalama yüzde 3,49, marjinal yüzde 6,98. LMP_B \$36,5192, LMP_A \$33,9686. Yük \$36.519,21 öder, üretici \$35.628,50 alır, fazla **\$890,71**, $24,39\times36,5192$'ye eşit. PJM iadesi \$0,8907/MWh: 600 MWh LSE \$534,43, 300 MWh LSE \$267,21, 100 MWh ihracat \$89,07. MISO, havuz 0,75 ve 0,25: \$400,82, \$267,21, \$222,68.

**Yayımlanan veri.** "Transmission Losses credits", `RT_LOSS_DIST`, `LP_FCT` **[B]**.

**Türkiye karşılığı.** İSKK miktar katsayısıdır, marjinal fiyatlamaz, fazla üretmez.

#### S24. Revenue neutrality ve artıklar

**Ne üretir, kim öder.** Her şeyden sonra kalanı üretir, ISO her dönemi sıfırda kapatır.

**Formül.**

$$
Residual_{c,h}=(CustomerPayments_h-ISOPayments_h)\times\frac{WithdrawalUnits_{c,h}}{TotalWithdrawalUnits_h}
$$

$$
\#\text{RtRnuSppDistRate}_d=\frac{\text{RtRnuSppDlyAmt}_d}{\text{RtSppDlyQty}_d},\qquad\#\text{RtRnuHrlyAmt}_{a,s,h}=\Big(Rate_d\times\sum_b\text{RtSlHrlyQty}_{a,s,b,h}\Big)(-1)
$$

$$
MISO\_DA\_RI=MISO\_DA\_EC+DA\_FIN\_LS\_HR-DA\_OCL-MISO\_DA\_CC
$$

$$
MISO\_RT\_RI=MISO\_RT\_EC+RT\_FIN\_LS\_HR-RT\_OCL-DA\_OCL-MISO\_RT\_CC+MISO\_NI\_HR
$$

İlki NYISO (saatlik, pozitif müşteriye ödeme), ikincisi SPP (günlük), üçüncü ve dördüncüsü MISO. EC toplam enerji ücreti, CC congestion, OCL fazla toplanan kayıp, FIN_LS finansal program kaybı, NI net inadvertent (\$). SPP `RtSlHrlyQty` üretim, yük, interchange ve virtual MWh'lerini pozitif sayar.

**Kaynak.** NYISO OATT §6.1.8 Rate Schedule 1 **[B]**. SPP Guide §2.10, s. 784 **[B]**. MS-OP-029 r61 D.13, s. 253-262 **[B]**.

**Piyasalar arası fark.** SPP tabanı tüm piyasa faaliyetidir, MISO RNU load ratio share, NYISO Withdrawal Billing Units. PJM'de genel artık satırı bulunamadı. ERCOT RENA formülü doğrulanmadı.

**Örnek (temsilî).** NYISO saati: müşteriler \$4.250.000 ödedi, Supplier'lar \$4.180.000 aldı, artık \$70.000; 600.000 MWh'in 120.000'ine sahip müşteri **\$14.000** alır. SPP günü: −\$800.000, faaliyet 40.000.000 MWh, oran −\$0,02; 250.000 MWh'lik Asset Owner **\$5.000** öder.

**Yayımlanan veri.** MISO `RT_RNU`, SPP `RtRnuHrlyAmt`, NYISO Rate Schedule 1 **[B]**.

**Türkiye karşılığı.** T7.

#### T7. Sıfır bakiye düzeltme tutarı

**Ne üretir, kim öder.** Piyasa işletmecisinin ne kâr ne zarar etmesini sağlayan aylık tutarı üretir. Açık TEİAŞ'ın borcu, fazla alacağıdır (Art. 113).

**Formül.** DUY denklem (21):

$$
SBDT=\sum(KEYATT-KEYALT)-\sum EDT+\sum KÜPST
$$

$KEYATT$, $KEYALT$ kabul edilen aşağı ve yukarı talimat tutarı (TL), yalnız 0 ve 1 kodlu. $EDT$ burada dengeden sorumlu tarafların net alacağı olarak okunur (işaret okuması bizimdir).

**Kaynak.** [RG 31027](https://www.resmigazete.gov.tr/eskiler/2020/02/20200202-1.htm), DUY Art. 113 **[B]**.

**Örnek (temsilî).** KEYATT 1,0 milyon, KEYALT 1,5 milyon, ΣEDT −0,8 milyon, ΣKÜPST 0,1 milyon: $(1,0-1,5)+0,8+0,1=+0,4$ milyon TL, TEİAŞ tahsil eder.

**Yayımlanan veri.** `zero-balance`.

**ABD karşılığı.** S24. SBDT, ABD'nin kalıntı katmanlarının tamamını tek aylık sayıda toplar. Kısıt, kama ve KÜPST burada netleşir, bu kategorilere ayrılamaz.

#### S25. Takvim ve yeniden hesap

**Ne üretir, kim öder.** Bir işletme gününün yeniden hesaplanan tutarını üretir, yalnız fark faturalanır.

**Formül.**

$$
Incremental_v=Amount_v-Amount_{v-1},\qquad\text{Meter Correction Charge}=\text{Tie MWh}\times\bar\lambda^{\text{yük ağırlıklı}}+\text{Gen MWh}\times\bar\lambda^{\text{üretim ağırlıklı}}
$$

$\bar\lambda$ aylık ağırlıklı RT LMP'dir. Yük ağırlıklısı RTO geneli, üretim ağırlıklısı pnode'a özeldir.

**Kaynak ve piyasalar arası fark.**

| ISO | Sayaç | İlk nakit | Ekstre | Son sınır |
|---|---|---|---|---|
| PJM | InSchedule ve Power Meter günlük | Salı haftalık fatura, üç gün vade | Aylık fatura 5. iş günü; yük mutabakatı iki ay gecikmeli | Sayaç hatası ölçümden sonra iki yıl **[B]** |
| MISO | S105 öncesi final | S7'de faturalı | S7, S14, S55, S105 | Dispute 120 gün, resettlement bir yıl **[B]** |
| SPP | S7 için 4. gün öğlen, S53 için 48, S120 için 110 | Haftalık | S7, S53, S120; R-ekstreler | Resettlement 330 gün, tarife 365 gün **[B]** |
| NYISO | Üretici, tie 55 gün artı 5; LSE 70. gün | Haftalık ve aylık | Tavsiye 90. gün, düzeltilmiş fatura yaklaşık 120. gün | Beş ay inceleme penceresi **[B]** |
| ISO-NE | Correction Limit ay sonundan 101 gün | Okunmadı | Data Reconciliation, Requested Billing Adjustment | III.3.7(f) **[B]** |
| ERCOT | True-Up için interval sayaç verisi: BUSIDRRQ profilli ESI ID'lerin %99'u, en az 20 tanesi olan her sayaç okuma kurumunda %90 | DA ekstresi ve faturası 2. iş günü; ödeme faturadan sonraki 2. banka iş günü | RT Initial 5. gün, Final 55. gün, True-Up 180. gün (iş günü değilse izleyen iş günü) | True-Up en geç 365. gün **[B]** |
| CAISO | T+7B gönderim (BPA, 2022) **[İ]**; T+9B'de eksik üretim verisi beklenen enerjiyle dolar | Fatura her Çarşamba, vade 4 iş günü sonra | T+9B ve T+70B her zaman; T+11M, T+21M, T+24M (234, 446, 512 iş günü) gerekirse | T+24M'den sonra yalnız Governing Board veya FERC **[B]** |

Kaynaklar: M29 §1.1, M28 §3.9, §12.1; [BPM-005 r29](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip) §2, §2.20.5, yürürlük 2026-07-12; SPP v121 §4.5.11-12; MST §7.2, §7.4.1; MR1 III.3.6-3.7. ERCOT: [Section 9](https://www.ercot.com/files/docs/2023/06/01/09-120126_Nodal.docx), 2026-12-01 metni, s. 9-5 ile 9-20; gün, aksi yazmıyorsa takvim günüdür. CAISO: [Section 11](https://www.caiso.com/documents/section-11-california-iso-settlements-and-billing-as-of-jul-22-2026.pdf) 11.29.7.1 ve 11.29.10, 2026-07-22 metni, PDF s. 169-173 ve 189-190. İkisi de 2026-12-28'de okundu. BPA'nın 2018'de gösterdiği T+3B ile T+36M arası liste yalnız 2018-2020 işlem günleri içindir (11.29.7.4).

**Örnek (temsilî).** 100 MW saat, \$40,00, MISO: S7 96,0 MWh \$3.840,00; S14 aynı, artış \$0; S55 99,0 MWh, artış +\$120,00; S105 98,5 MWh, artış **−\$20,00**. PJM sayaç düzeltmesi: tie +12 MWh \$41,20, üretim −4 MWh \$38,75: $494,40-155,00=$ **\$339,40**.

**Yayımlanan veri.** Ekstre sürümleri özeldir. Fiyat da değişebilir: `rt_lmp_prelim`, `rt_lmp_final`, `rt_unverified_fivemin_lmps`. ERCOT fiyatı işletme gününden sonraki 2. iş günü kesinleşir: DA 10:00'da ([§4.5.2(6)](https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx), s. 4-93), RT 16:00'da ([§6.3(7)](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx)) **[B]**. Ondan sonra değişiklik kararı ERCOT Board'undur.

**Türkiye karşılığı.** Ön bildirim ayın 11'i, nihai 15'i (Art. 132/A), itiraz 60 gün (Art. 133(1)), geriye 12 fatura dönemi (Art. 133(5),(7)), GDDK ayı yeniden hesaplar (Art. 134). Türkiye tek hesapla ayda bir öder, ABD tahminle haftalık öder ve düzeltir, bu yüzden veri hattı ekstreye göre sürümlenmelidir.

#### S26. PJM load reconciliation

**Ne üretir, kim öder.** LSE'nin tahmini saatlik yükünün iki ay sonra sayaca çekilmesini üretir.

**Formül.**

$$
R^{E}_h=\frac{\Delta kWh_h}{1.000}(1-\phi_h)\,\pi^{E,RT}_h,\quad R^{C}_h=\frac{\Delta kWh_h}{1.000}(1-\phi_h)\,\pi^{C,RT}_h,\quad R^{L}_h=\frac{\Delta kWh_h}{1.000}(1-\phi_h)\,\pi^{L,RT}_h
$$

$\Delta kWh$ program ve sayaç farkı, $\phi$ EDC kayıp faktörü, $\pi^{E,RT}$ saatlik RT sistem enerji fiyatı.

**Kaynak.** M28 §3.4, §3.9, PDF s. 24, 29 **[B]** enerji için. Congestion ve kayıp terimleri §8.3, §9.3'ün aynı gecikmesinden ve §3.9 kalıbından bizim çıkarımımızdır.

**Piyasalar arası fark.** MISO ve SPP bunu S55, S105 veya S120 içinde yapar. PJM ayrı satır kullanır ve MWh farkını sistem enerji fiyatından fiyatlar.

**Örnek (temsilî).** Δ 2.000 kWh, $\phi=0,02$, enerji \$48,00, congestion \$6,00, kayıp \$1,50: 1,96 MWh; **\$94,08**, \$11,76, \$2,94, toplam \$108,78.

**Yayımlanan veri.** Fiyatlar açık, mutabakat özel. Satır: Load Reconciliation.

**Türkiye karşılığı.** GDDK. Türkiye ayı yeniden hesaplar, PJM yalnız MWh farkını fiyatlar.

#### S27. ABD neden k kullanmıyor

RTO içinde RT LMP zaten sapmanın marjinal maliyetidir. [Order 890](https://www.govinfo.gov/content/pkg/FR-2007-03-15/pdf/E7-3636.pdf) ¶670 bunu yazar: "LMP-based markets can provide an efficient and nondiscriminatory means of settling imbalances" **[B]**. Katsayı ABD'de ölü değildir, RTO dışı bölgelerde yaşar. Pro forma OATT Schedule 4 ve 9:

| Bant | Program payı | Hesaplaşma |
|---|---|---|
| 1 | %1,5'e kadar, veya 2 MW büyükse | Artımsal veya azalımsal maliyetin %100'ü, aylık netlenir |
| 2 | %1,5 ile %7,5 arası veya 2 ile 10 MW | Eksik programda artımsal maliyetin %110'u, fazla programda azalımsalın %90'ı |
| 3 | %7,5 üstü veya 10 MW üstü | %125 ve %75 |

$$
P^{-}=c^{inc}\times\{1{,}00;\ 1{,}10;\ 1{,}25\},\qquad P^{+}=c^{dec}\times\{1{,}00;\ 0{,}90;\ 0{,}75\}
$$

Türk gösterimiyle $1+k$ 1,10 veya 1,25, $1-l$ 0,90 veya 0,75'tir. İki kural da bir maliyet referansını sabit katsayıyla ölçekler. Türk k'si yönle, Order 890 katsayısı büyüklükle değişir. Kesintili kaynaklar 3. banttan muaftır (¶636, ¶663-667). NYISO OATT Schedule 4'te hizmet adıyla yaşar, katsayısızdır (§6.4.1) **[B]**. k'nin Türkiye'deki işlevlerinin ABD karşılıkları (bizim eşleştirmemiz): kendi kendini dengelemeyi ucuz tutmak için DA-RT makası, sistem maliyetini karşılamak için sapma uplift oranları, plan hatasını caydırmak için S8 ile S11, operatör nötrlüğü için S24. Virtual'a k uygulansa tam olarak fiyat yakınsamasını sağlayan pozisyonu vururdu.

### Rezerv ve kıtlık: aynı MW iki ürüne satılamaz

Bu bölümün dayanağı [rezerv araştırması](../research_notes/EPTR%20benzeri%20ABD%20veri%20sistemleri/12-calc-reserves-scarcity-as.md) ve onu düzelten [hesap denetimi A](../research_notes/EPTR%20benzeri%20ABD%20veri%20sistemleri/17-verification-calc-a.md)'dır. Parametrelerin durum tarihi 2026-11-01; aşağıdaki temsilî hesaplar kurtarma sırasında yeniden çalıştırıldı. **[B]**, önceki araştırmada okunan birincil metni gösterir; bu turda bütün tarifelerin yeniden indirildiği anlamına gelmez. Optimizasyon denklemleri, aksi belirtilmedikçe tarifeyi açıklayan küçültülmüş modellerdir.

#### R1. Eski ERCOT ORDC: olasılık fiyatın dışına ekleniyordu

ORDC, enerjinin yanında çevrimiçi ve çevrimdışı rezervin değerini hesaplıyordu. Enerji satan üretici çevrimiçi adder'ı LMP içinde, rezervde uzun QSE ise AS dengesizlik hesabında alıyordu. Bu tarihsel formül 2013 ERCOT/Hogan çalışmasına aittir; 2025 sonuna kadarki üretim parametrelerinin eksiksiz kopyası değildir.

$$
\pi_j(R)=\begin{cases}1-\Phi((R-X-\mu_j)/\sigma_j)&R\ge X\\1&R<X\end{cases},\quad
\mu_S=0{,}5\mu,\quad\sigma_S=\sigma/\sqrt2,\quad\mu_{NS}=\mu,\quad\sigma_{NS}=\sigma
$$

$$
v=VOLL-\lambda,\qquad P_{NS}=0{,}5v\pi_{NS}(R_{SNS}),\qquad
P_S=0{,}5v\pi_S(R_S)+P_{NS}
$$

$R_S$ çevrimiçi, $R_{SNS}$ çevrimiçi artı 30 dakikada gelebilen çevrimdışı rezerv, $X$ asgari contingency düzeyi, $\mu,\sigma$ rezerv tahmin hatasının ortalaması ve standart sapmasıdır; hepsi MW. $\Phi$ standart normal dağılım fonksiyonu, $VOLL,\lambda,P_S,P_{NS}$ \$/MWh. İki yarım saat için 0,5 ağırlığı kullanılır. $v$'nin lambda'yı çıkarması, iki olasılık da 1 olduğunda enerji fiyatını VOLL'de tutar.

**Kaynak.** [ERCOT/Hogan, 2013-03-21, s. 8, 17 ve 27](https://lmpmarketdesign.com/papers/Back_Cast_of_Interim_Solution_B_Improve_Real_Time_Scarcity_Pricing_Whitepaper.pdf) **[B]**. Sonraki değerler 2026-12-28'de doğrulandı: 2022-01-01'den itibaren $X=3.000$ MW ve VOLL 5.000 dolar; loss of load probability (LOLP) hesabındaki $\mu$, Mart 2019 ve Mart 2020'de iki adımda toplam $0{,}5\sigma$ artırıldı ([ERCOT 2026 biennial report, PDF s. 54](https://www.ercot.com/files/docs/2026/11/11/ERCOT-2026-Biennial-Report-on-ORDC-and-ASDC-2026.11.04-.pdf) **[B]**). ERCOT son mevsimlik $\mu,\sigma$ değerlerini yalnız grafikte gösterir, sayı vermez. Örnek, 2013'ün $\mu,\sigma$ değerlerini $X=2.000$ ve 5.000 dolarlık VOLL ile birleştirir; bunlar hiçbir zaman birlikte yürürlükte olmadı.

**Örnek.** Tarihsel $\mu=-270{,}54$, $\sigma=1.284{,}96$; temsilî $X=2.000$, $VOLL=5.000$, $\lambda=60$, $R_S=4.000$, $R_{SNS}=4.800$. $v=4.940$, $\pi_{NS}=0{,}00843$, $\pi_S=0{,}00939$; $P_{NS}=20{,}83$, $P_S=44{,}01$, enerji fiyatı **104,01 \$/MWh**. 20 MW uzun rezervin 15 dakikalık değeri yaklaşık **220,06 dolar**. Yuvarlama yalnız sonuçta yapılır.

**Veri ve Türkiye.** Tarihsel CDR alanları `SystemLambda`, `RTORPA`, `RTOFFPA`, `RTOLCAP`, `RTOFFCAP`, `RTORDPA`; rapor 13221. Güncel API şemasıyla aynı sanılmamalı. Türkiye'de PTF/SMF içine olasılığa bağlı rezerv fiyatı ekleyen bir karşılık yoktur.

#### R2. RTC+B: ASDC fiyatı optimizasyonun içinde

[ERCOT IMM 2025 raporu, Appendix A](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf), RTC'nin 2025-12-05'te ORDC adder'ını kaldırdığını, ASDC'lerin onun yerini aldığını anlatır **[İ]**. Eğrinin kendisi [Nodal Protocols Section 4](https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx), 4.4.12, s. 4-80 ile 4-84'tedir (2026-12-01 metni, 2026-12-28'de okundu) **[B]**. Her ürünün talep eğrisi $D_p(q)$, bu üründen alınan rezerv $Q_p$ ise ekonomik model:

$$
\min\left[\sum_i c_i g_i+\sum_{i,p}o_{ip}r_{ip}-\sum_p\int_0^{Q_p}D_p(q)dq\right],\quad
\sum_i g_i=L,\quad\sum_i r_{ip}=Q_p,\quad g_i+\sum_p r_{ip}\le\bar P_i
$$

$g,r,Q,L,\bar P$ MW, $c$ \$/MWh, $o,D$ \$/MW-saat. Bir saatlik amaç fonksiyonu dolar; beş dakikada her maliyet 1/12 ile ölçeklenir. Yük enerji ve AS maliyetini, sağlayıcı ödülü alır. Yukarı rezerv eğrileri, 3.000 MW'ın üstünde birlikte AORDC'ye (aggregate ORDC) eşittir. Bu, ürünlerin aynı MW'taki fiyatlarını toplama kuralı değildir: AORDC'nin her MW basamağı tek bir ürüne aittir. Toplam yukarı rezerv $R$ için:

$$
AORDC(R)=\begin{cases}VOLL&R<3.000\\\left[1-\Phi\left(\dfrac{R-3.000-\mu^*}{\sigma^*}\right)\right]VOLL&R\ge3.000\end{cases}
$$

VOLL 5.000 dolarken $\mu^*=675$ ve $\sigma^*=1.524$ MW; 2.000 dolarken 532 ve 1.634 MW ([ERCOT parametre dosyası, 2025-09-22](https://www.ercot.com/files/docs/2025/09/22/Aggregate-Operating-Reserve-Demand-Curve-AORDC-Regression-Fit-Parameters-for-RTC-B-Go-Live.xlsx) **[B]**).

| $R$, MW | 3.000 | 4.000 | 5.000 | 6.000 | 7.000 | 8.000 | 9.000 | 10.000 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| VOLL \$5.000 | 3.355,43 | 2.077,82 | 961,54 | 317,78 | 72,82 | 11,35 | 1,19 | 0,08 |
| VOLL \$2.000 | 1.255,26 | 774,56 | 368,97 | 130,94 | 33,80 | 6,25 | 0,82 | 0,08 |

AS Plan'dan sonra kalan her basamak, fiyat 0,01 dolara inene kadar Non-Spin'e gider: 10.702 MW'a kadar (VOLL 2.000 dolarken 10.749). 15 \$/MW-saat taban, eğrilerin yalnız AS Plan'ı karşılayan kısmı için geçerlidir. System Lambda ve rezerv fiyatları VOLL'de durur; VOLL'ü aşan bara LMP'si, VOLL ile LMP − (System Lambda − VOLL) değerlerinin büyüğüne iner ([Section 6](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx), 6.5.7.3(14)(d) **[B]**). 2026-12-28'de düzeltildi: IMM'nin andığı 10.000 MW eğrinin sonu değil, parametre hesabında kullanılan geçmiş aralıkların filtresidir.

**Örnek.** Temsilî enerji blokları 50.000 MW × \$25, 8.000 × \$60, 1.500 × \$300, 500 × \$1.000. Rezerv tek bir toplam üründür, VOLL 5.000 dolarken AORDC ile fiyatlanır; AS Plan temsilî olarak 8.600 MW'tır. 51.800 MW yükte ortak çözüm 8.200 MW rezervi 15 dolarlık tabanda tutar, LMP **75 dolar** olur. 53.800 MW yükte 50.000 ve 3.800 MW enerji ile 243,89 dolardan 6.200 MW rezerv verir, LMP **303,89 dolar** olur. 59.400 MW yükte 5.000 dolardan 600 MW rezerv kalır; 300 dolarlık marjinal teklifle toplam 5.300 eder, tavan LMP'yi **5.000 dolarda** tutar. 2026-12-28'de düzeltildi; önceki sürüm ERCOT'un olmayan, basamaklı bir eğri kullanıyordu. Bunlar ERCOT fiyat tahmini değildir.

**Veri.** Araştırmada istemci kodundan bulunan raporlar 24893 (`ASType`, `DemandCurvePoint`, `Quantity`, `Price`, `RepeatedHourFlag`), RT MCPC için 24891 ve 24898 **[İ]**. Dosyalar okunamadı. Türkiye'nin ayrı PFK/SFK ihalesinin PTF'ye böyle bir ortak kapasite kısıtıyla fiyat aktarması yoktur.

#### R3. AS'nin iki settlement'ı ve RDPA

Bir QSE'nin 15 dakikalık bir aralıktaki gerçek zamanlı Reg-Up tutarı, dolar; pozitifse QSE öder ([Nodal Protocols Section 6](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx), 6.7.2.2, s. 6-323, 2026-12-01 metni, 2026-12-28'de okundu **[B]**):

$$
RTRUIMBAMT_q=-\left[\sum_r\left(RTRUREV_{q,r}-\tfrac14PCRUR_{r,q}P\right)-\tfrac14DASARUQ_qP+\tfrac14(RUTP_q-RUTS_q)P\right]
$$

$$
RTRUREV_{q,r}=\tfrac14RTRUAWD_{q,r}\,RTMCPCRUR_{q,r},\qquad P=\sum_yRNWF_y(RTMCPCRUS_y+RTRDPARUS_y)
$$

$P$, 15 dakikalık Reg-Up fiyatıdır, \$/MW-saat: her SCED aralığının MCPC'si artı deployment adder'ı, aralığın süre payıyla ($RNWF$) ağırlıklanır. $RTRUAWD$ ve $PCRUR$, $r$ kaynağının RT ve DA award'ı; $DASARUQ$ self-arranged miktar; $RUTP$ ve $RUTS$ alınan ve satılan trade'lerdir, hepsi MW. $RTMCPCRUR$ aynı fiyatın award ile ağırlıklı hâlidir. Yalnız kaynak award'ı olan bir QSE için sonuç, alınan $\tfrac14(Q^{RT}-Q^{DA})P$ dolardır. Reg-Down, RRS, Non-Spin ve ECRS aynı biçimdedir (6.7.2.3 ile 6.7.2.6). Arkasında kaynak olmayan DA award'ı tümüyle geri ödenir. Net tutarı yük, load ratio share ile taşır (6.7.3, s. 6-343). DA ayağı, yani award çarpı DA MCPC, [IMM Appendix A, s. A-4](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf) metnine dayanır **[İ]**.

RDPA (Reliability Deployment Price Adder), pricing run fiyatı eksi dispatch fiyatıdır, fark pozitifse uygulanır (6.5.7.3.1(2)(o) ve (p) **[B]**). EEA Level 3'te firm load shed sürerken VOLL eksi SCED fiyatıdır. 2026-12-28'de düzeltildi; önceki sürüm basitleştirilmiş saatlik bir formül veriyor ve işareti doğrulanmamış sayıyordu.

Örnek: 50 MW DA, 40 MW RT; IMM'nin 2025-12-05–2026-02 dönemi Reg-Up ortalamaları 3,57 ve 1,20 dolar. DA alacağı 178,50 dolardır. Her 15 dakikada $-(12{,}00-15{,}00)=3{,}00$ dolar, saatte 12,00 dolar ödenir. 178,50 − 12,00 = **166,50 dolar/saat**, ortalama fiyatlarla temsilî pozisyon hesabı. Ürünün gerçek bir saatinin hesabı değildir. Türkiye'de rezerv için böyle bir RT geri alım ayağı yoktur.

#### R4. PJM'nin iç içe rezervleri ve tavanları

Synchronized rezerv, primary ve 30-minute gereğini de karşılar. Bu yüzden kaliteli ürünün fiyatında birden fazla kısıtın duali vardır:

$$
SR^{rel}=k_tLSC,\quad PR^{rel}=1{,}5SR^{rel},\quad M30^{rel}=\max(PR^{rel},3.000,G^{largest})
$$

$$
D_s(q)=\begin{cases}850&q\le s^{rel}\\300&s^{rel}<q\le s^{rel}+190+a\\0&\text{diğer}\end{cases}
$$

$$
SecRMCP=\pi_{30},\quad NSRMCP=\min(\pi_{30}+\pi_{PR},1.275),\quad
SRMCP=\min(\pi_{30}+\pi_{PR}+\pi_{SR},1.700)
$$

$LSC$ en büyük tek contingency, $G^{largest}$ en büyük gaz contingency'si, $a$ ek ağır yük rezervi; MW. $s$ üç gereğin her biri, $\pi$ ilgili kısıtın \$/MW-saat duali. [M11 Rev.138, 2026-12-01, §2.8–2.9, §4.3–4.4.5](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf) **[B]**. $k_t=1{,}20$ için tarih 2026-01-09; bu işletme ayarı [IMM Q2 2026 §10](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec10.pdf)'dan gelir **[İ]**, manuelin tablosu tek LSC yazar. M11'de lokasyon fiyatlarının üst üste binmesine ilişkin “greater of” cümlesi de vardır; burada basit RTO cap'i gösteriliyor.

**Örnek.** LSC 1.210 MW ve 1,20 çarpanıyla SR 1.452, PR 2.178, M30 3.000 MW. $\pi_{SR}=850$, $\pi_{PR}=850$, $\pi_{30}=300$ ise ham sync 2.000, capped sync **1.700**, non-sync **1.150**, secondary **300**. Marjinal teklif \$35 ve sıfır AS teklifiyle enerji bileşeni **2.035 \$/MWh** olur: tavanlar rezerve ödenen fiyatı sınırlar, LMP'yi sınırlamaz ([PJM, 2023-03-07, s. 4-6](https://www.pjm.com/-/media/DotCom/markets-ops/energy/real-time/reserve-shortage-pricing-paper.pdf) **[B]**). 2026-12-28'de 1.735'ten düzeltildi. 100 MW sync'in beş dakikalık ödemesi 100 × 1.700 / 12 = **14.166,67 dolar**. 2.000 enerji offer cap'i artı 1.700, sistem enerji bileşeninde 3.700 dolar verir; nodun congestion/loss'u ayrıca eklenir. PJM 3.700 tavanını optimizasyonun dışında, pricing run (LPC) sonucuna uygular ([IMM Q3 2026 §3, PDF s. 130](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec3.pdf) **[İ]**, 2026-12-28'de okundu).

**Settlement.** [M28 Rev.105, §6.2–6.3](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf) **[B]**:

$$
C^{DA}=Q^{DA}SRMCP^{DA},\quad C^{Bal}_i=(Q^{cap}_i-Q^{DA})SRMCP_i^{RT}/12
$$

$$
Q_i^{cap}=\min\{Q_i^{RT},\max[\min(EcoMax,SRMax)-MW_i^{RT},0]\}
$$

Olay olmayan aralıkta ödeme, gerçek headroom ile sınırlıdır. DA 40 MW × \$6 = 240; RT assigned 50 ama headroom 45 MW ve fiyat \$8: balancing 40, toplam **280 dolar**. Yükün maliyet payı:

$$
Charge_p=(\sum C^{DA}+\sum C^{Bal}-Shortfall)\frac{LRS_pQ^{tot}-Q_p^{buy}+Q_p^{sell}}{Q^{tot}}
$$

$LRS$ yük oranı, $Q^{tot}$ toplam assignment (RT sıfırsa DA); bilateral reserve alışı payı azaltır. 10.000 dolar maliyet, %10 yük, 1.000 MW toplam, 20 MW satın alma: %8 × 10.000 = **800 dolar**. Retroactive Penalty ve LOC ayrıca hesaplanır; bu örnek bunları içermez. Fiyat verisi `reserve_market_results`, assignment ve faturalar özel. Türk PKB/SKB'nin en yakın karşılığıdır, ancak burada DA-RT netleşmesi vardır.

#### R5. MISO: aynı VOLL iki farklı iş yapar

[BPM-002 r27, 2026-09-30, §5.2.2–5.2.5](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip) **[B]**:

$$
ORDC(R)=\begin{cases}0&R\ge Req\\600&MSSC\le R<Req\\\min\{6.000,\max[1.100,35.000\,LOLP(R)]\}&R<MSSC\end{cases}
$$

$R,Req,MSSC$ MW; eğri \$/MW-saat. Eğri [Tarife Schedule 28 §III'ten (46.0.0, yürürlük 2026-08-04)](https://docs.misoenergy.org/miso12-legalcontent/Schedule_28_-_Demand_Curves_for_Operating_Reserve_and_Regulating_Reserve.pdf) gelir **[B]**, 2026-12-28'de okundu: MSSC ile gerek arasında fiyat sabit 600 dolar, LOLP yalnız MSSC'nin altında devreye girer. 2026-12-28'de düzeltildi; önceki formül LOLP'yi eksikliğin tamamına uyguluyordu. System VOLL **35.000** eğriyi ölçekler; Pricing VOLL **10.000 \$/MWh** fiyatı sınırlar ve EEA3 idari fiyatıdır. Bunlar birbirinin yerine konamaz. Uzun kıtlıkta 5.000 ve ardından 2.000'e inen circuit breaker vardır. Ek D'deki eski 3.500 değeri güncel ana bölümle çelişir; ana bölüm kullanıldı. Schedule 28 LOLP eğrisinin adını verir, tablosunu basmaz; MISO eğriyi [2026-06-01 başvurusunda, PDF s. 18](https://cdn.misoenergy.org/2026-06-01%20Docket%20No.%20ER26-2705-000761282.pdf) çizdi **[B]**.

$$
MCP_{REG}=OR+RS+RR+GOR+GRS,\quad MCP_{SPIN,G}=OR+RS+GOR+GRS,\quad MCP_{SUPP,G}=OR+GOR
$$

$OR$ tüm operating reserve, $RS$ regulation+spin, $RR$ regulation, $GOR,GRS$ generation minimumlarının duali. Demand spin/supp için generation minimumları çıkar. Regulating Reserve eğrisi $\max(100,MonthlyPeakerProxy)$; 2026-08-04'ten beri Reg+Spin fiyatı her eksiklikte 98 dolar, up-ramp 5 ile 96 dolar arası (zone minimum 20). STR takas edilen MW'a göre altı basamaktır: 2.500 MW altında 500, 2.600'e kadar 478, 2.800'e kadar 434, 2.900'e kadar 394, 3.000'e kadar 393, oradan gereğe kadar 100 dolar ([Schedule 28 §V, §VI, §VIII](https://docs.misoenergy.org/miso12-legalcontent/Schedule_28_-_Demand_Curves_for_Operating_Reserve_and_Regulating_Reserve.pdf) **[B]**). 2026-12-28'de düzeltildi; eski değerler sırasıyla 65 ve 98, 5 ve 100 dolardı. BPM-002 r27 eski Reg+Spin (PDF s. 219) ve up-ramp (s. 220) değerlerini hâlâ basar; geçerli olan tarife ekidir. Gereğin karşılandığı bölüm sıfırdır.

**Yayımlanmış örnek.** 1.475 MW yük; iki 800 MW ünite, 50 MW regulation, 100 MW reg+spin, 150 MW total reserve. Hi GHS ile BPM §5.2.5.2 yeniden çözüldü: G1 675, G2 800 MW; G1 reserve 50 reg + 50 spin + 25 supp, eksik 25 MW. $OR=1.100$, $RS=0$, $RR=1$; regulation **1.101**, spin/supp **1.100**, LMP **1.117 dolar**. Bir MW daha yük, 20 dolar enerji ekler, 3 dolar supp tasarruf eder, 1.100 dolar eksik rezerv ekler: 20 − 3 + 1.100 = 1.117.

Veri `*_asm_expost_damcp.csv`, `*_asm_rtmcp_prelim.csv`, `*_asm_rtmcp_final.csv`; `GENREGMCP`, `GENSPINMCP`, `GENSUPPMCP`, demand varyantları ve RT `REGMILEAGEMCP`. 2026-10-30 prelim dosyası “Not settlement quality data” idi **[C, önceki test]**. Türkiye'nin idari fiyat sınırı böyle bir risk eğrisi değildir.

#### R6. NYISO: kalite ve coğrafya beraber kademelenir

[MST §15.3.7 ve §15.4.4–15.4.7, 2026-09-16 sayfaları](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) **[B]**. NYCA/West için $P_{30}=SP_1$, $P_{10}=SP_1+SP_2$, $P_{Spin}=SP_1+SP_2+SP_3$. East ek üç duali, SENY ek üç duali, NYC ek üç duali taşır; LI ilk dokuzun üzerine kendi 13–15 dualini ekler. MW kalitesi yükseldikçe fiyat düşmez.

$d=T-q$ eksiklik ve $U$ uncertainty gereği, MW. NYCA 30-minute eğrisi:

| $d$ aralığı, MW | Fiyat, \$/MW-saat |
|---|---:|
| $d\le0$ | 0 |
| $(0,U)$ | 20 |
| $[U,U+200)$ | 40 |
| $[U+200,U+325)$ | 100 |
| $[U+325,U+380)$ | 175 |
| $[U+380,U+435)$ | 225 |
| $[U+435,U+490)$ | 300 |
| $[U+490,U+545)$ | 375 |
| $[U+545,U+600)$ | 500 |
| $[U+600,U+655)$ | 625 |
| $[U+655,\infty)$ | 750 |

Total spin 775; total 10-minute uncertainty bandında 40, daha derin eksikte 750. East 10-minute için 40/775; East ve SENY spin 40; NYC/LI spin 25. East 30-minute 20/40; SENY 30-minute uncertainty bandı 20, ara bandı 40, ek SENY target altı 500. NYC/LI 10 ve 30-minute 20/25. Regulation eksikliği 0–25 MW'da 25, 25–80'de 525, 80 ve üstünde 775 dolar. Uncertainty gereği, tahmin hatalarının net etkisini %95 olasılıkla karşılamayı hedefler; gerçekleşmiş reserve miktarı değildir.

**Örnek.** $T=2.620$, $U=150$, $q=2.100$: $d=520$, $U+325\le d<U+380$, dolayısıyla 175. 10-minute 60 MW eksikliği 100 MW uncertainty içinde: 40. West 30 **175**, West 10/spin **215**, ek East 30 duali 20 ise East spin **235** dolar. Marjinal West spinner'ın enerji teklifi 70, reserve teklifi sıfır: LMP **285 dolar**. Fiyatlar `damasp`, `rtasp`; Türkiye'de PFK/SFK arasında kalite ve zone duali kademesi yoktur.

#### R7. ISO-NE: reserve cezası, DASI strike'ı ve kapasite ayrı hesaplar

[Market Rule 1 III.2.7A ve III.3.2.1(q), 2026-11-01 sayfaları](https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf) **[B]**. Reserve Constraint Penalty Factor: minimum total 1.000, ten-minute 1.500, zone 250, replacement içeren total 250, spin 50 \$/MW-saat. İç içe fiyatlar:

$$
P_{TMOR}=\pi_{MinTot},\quad P_{TMNSR}=\pi_{10}+P_{TMOR},\quad P_{TMSR}=\pi_{Spin}+P_{TMNSR}
$$

Minimum total ve total aynı kısa örnekte alternatif olarak ele alındı; iki ayrı 250/1.000 terimi otomatik toplanmadı. Üç gerek de kısaysa 1.000, 2.500, **2.550**; ayrıca zone duali 250 ise **2.800**. Kıtlık yokken fiyat redispatch'in en yüksek unit-specific fırsat maliyetidir. Kapasite scarcity tetikleyicisi minimum total, ten-minute veya zonal penalty'dir; tek başına spin veya replacement total penalty'si değildir. Ramp sınırlaması enerji dispatch'ini bağlamıyorsa istisna vardır.

DASI için $Q$ saatlik yükümlülük MWh, $\hat P_h$ tahminî RT hub, $F_d$ verimli distillate CT'nin emisyon dahil günlük maliyet tabanı, hepsi \$/MWh:

$$
K_h=\max(\hat P_h+10,0,F_d),\quad Credit=QP^{DA},\quad Closeout=Q\max(P_h^{hub,RT}-K_h,0)
$$

100 MWh × \$18 = 1.800; tahmin 62, floor 110, RT 260: strike 110, close-out 15.000; net **−13.200 dolar**. Ünite \$100/MWh maliyetle çalışırsa enerji marjı 16.000, toplam **+2.800 dolar**. Yük DA kredilerini ve ters yöndeki close-out'u RT load obligation payıyla taşır. Kamu raporu fiyatları verir; özel obligation olmadan bu faturayı çoğaltmak mümkün değildir. Türkiye'de rezerv award'ına bağlı hub strike'lı opsiyon hesabı yoktur. Kapasite performance hesabı K9'da ayrıca verilir.

#### R8. SPP ve CAISO'nun kanıt sınırı

[SPP Protocols v121, 2026-11-03, §4.1.5 ve §8.2.5](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip) **[B]**:

$$
P^{CR}=F^{CR}(1.000+100),\quad
P^{Reg}=\min\{600,\max[MC\,I_{cap},F^{Reg}B]\},\quad
B=\operatorname{avg}\frac{SU+MRT(NL+E_{min})}{P_{min}}
$$

$SU$ dolar/start, $MRT$ saat, $NL,E_{min}$ \$/saat; $B$ maliyet temelli referansın dönem toplamı, \$/MW. Bölümdeki saatlik demand-price uygulaması ilgili piyasa dönemiyle birlikte okunmalıdır. $I_{cap}$ yalnız capacity scarcity'de 1; ramp scarcity'de 0. CR çarpanı BAACRM üstündeki reserve-sharing gereğinin yarısına kadar 0,25, yarısıyla tamamı arasında 0,5, üstünde 1. Regulation eksikliği %0–30, 30–50, 50–70, 70–80, 80–90 için 1,2,3,4,5; %90 üstünde 600 dolar. BA ve zone eğrileri eklenebilir.

Ramp referansı aynı maliyet payının $P_{max}$'a bölümüdür; eksiklik %5,10,15,25,40 ve üstündeyken 1/6,1/3,1/2,2/3,5/6,1 seviyeleri, up minimum 10, down minimum 0. Uncertainty için %5,10,15,20 ve üstündeki katsayılar 0,05; 0,35; 0,55; 0,70; 0,95 ve minimum 10. **Örnek:** 900 MW gereğin 300/600/1.000 MW eksikliği CR fiyatını **275/550/1.100** yapar. $B=64$ ve %40 reg eksikliği **128**, %85 **320**, %95 **600** dolar. Ramp referansı $(9.000+800+2.000)/100=118$: basamaklar 19,67; 39,33; 59; 78,67; 98,33; 118. Uncertainty 10; 22,40; 35,20; 44,80; 60,80 dolar. Veri `rtbm-mcp`, `da-mcp`, `operating-reserves`; gerçek dosyalar önceki ağdan okunamadı.

**CAISO:** güncel penalty değerleri doğrulanmadı. Yalnız [Harvey'nin 2020 açıklaması](https://lmpmarketdesign.com/papers/ScarcityPricingBackgroundDiscussionHarvey-Presentation-Dec11_2020.pdf) **[İ]** için genel $P=c_m+penalty$ örneği 125+500=**625** dolar gösterilebilir. Bu, CAISO'nun güncel parametresi değildir. `PRC_AS`, `AS_REQ`, `AS_RESULTS` isimleri istemci kodundan gelir **[İ]**. Türk karşılığı için SPP'deki maliyet referansı SMB/DMB'ye benzer bir kurgu olsa da ödenen ürün ve fiyat tetikleyicisi farklıdır.

#### R9. Ortak optimizasyonun fiyat özdeşliği

F13'teki ortak enerji/rezerv modeline reserve ramp limiti eklenince:

$$
\lambda=c_i+\nu_i,\qquad\mu=o_i+\nu_i+\kappa_i,\qquad
\boxed{\mu=o_i+(\lambda-c_i)+\kappa_i}
$$

$\nu_i$ MW kapasite kısıtının, $\kappa_i$ reserve sunma limitinin dualidir; fiyat birimleri \$/MW-saat. $0<g_i$, $0<r_i<\bar r_i$ ve ilgili enerji sınırları bağlamıyorsa $\kappa_i=0$; reserve fiyatı teklif artı vazgeçilen enerji marjıdır. Kısmen kullanılan eksiklik basamağında $\mu=p_k$ ve $\lambda=c_i+p_k-o_i$. İkisini de üretmeyen veya limite çakılmış bir üniteye sade özdeşlik uygulanmaz. [MISO BPM-002 §5.2](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip) ortak MCP'nin fırsat maliyetini içerdiğini söyler **[B]**; denklem bu metnin LP dualitesinden türetilmesidir.

**Hi GHS örneği.** A/B/C: 600/400/200 MW, enerji teklifi 20/35/80; reserve teklifi 1/2/3; reserve limitleri 100/100/60 MW. Gerek 150; ilk 50 MW eksikliği 300, sonrası 1.000 dolar:

| Yük MW | Enerji A/B/C | Reserve A/B/C | Eksik MW | LMP | Reserve fiyatı |
|---:|---|---|---:|---:|---:|
| 700 | 600/100/0 | 0/100/50 | 0 | 35 | 3 |
| 950 | 600/310/40 | 0/90/60 | 0 | 80 | 47 |
| 1.060 | 600/320/140 | 0/80/60 | 10 | 333 | 300 |
| 1.120 | 600/380/140 | 0/20/60 | 70 | 1.033 | 1.000 |
| 1.170 | 600/400/170 | 0/0/30 | 120 | 1.077 | 1.000 |

950'de hiçbir reserve teklifi 3'ü aşmazken fiyat 47: B'yi bir MW geri çekip C'yi çalıştırmak 45 enerji marjı kaybettirir, 2 reserve teklifi eklenir. Fiyatların her biri yük ve reserve gereği 0,001 MW artırılıp yeniden çözülerek kontrol edildi. Türkiye'de sağlayıcı, ayrı ihale nedeniyle bu marjı teklifinde tahmin eder; PTF sonradan yükselirse otomatik telafi yoktur.

#### R10. PJM regulation: effective MW, mileage ve performans

[M11 Rev.138 §3.1, §3.5–3.10, PDF s. 86-87, 97-111](https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf), [M12 Rev.58 §4.4.5, PDF s. 47-48](https://www.pjm.com/-/media/DotCom/documents/manuals/m12.pdf), [M28 Rev.105 §4.2–4.3, PDF s. 32-43](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf), üçünün de yürürlüğü 2026-12-01 **[B]**. [Order 755](https://www.govinfo.gov/content/pkg/FR-2011-10-31/pdf/2011-27622.pdf) capacity ödemesinin marjinal fırsat maliyetini, performance ödemesinin doğru izlenen hizmeti içermesini ister. Bu her ISO'da aynı denklem demek değildir.

2026-12-01'den beri PJM iki ürün alır: RegUp ve RegDn. Tek sinyal sıfırdan bölünür; RegUp kaynağı sıfırın üstünü, RegDn kaynağı altını, ikisi birden atanan kaynak tamamını izler. Her ürünün kendi gereği, teklifi, clearing'i, fiyatı, skoru ve mileage oranı vardır; aşağıdaki formüller ürün başına bir kez çalışır, yalnız LOC kredisi kaynak başına tek toplamdır. 2025-10-01 ile 2026-11-30 arasında tek ürün vardı; o günler için formüller bir kez çalışır.

$$
M=\sum_i|Reg_i-Reg_{i-1}|,\quad
Rank_r=\frac{CapOffer_r+LOC_r+MileOffer_r\,HistMileage}{PS_r^{hist}},\quad EffMW_r=MW_rPS_r^{hist}
$$

$$
RMCP=\max_{cleared}Rank_r,\quad RMMCP=\max_{cleared}\frac{MileOffer_rHistMileage}{PS_r^{hist}},\quad RMCCP=RMCP-RMMCP
$$

Bu sade merit sırası fiyat örneğidir; ortak ASO/LPC'nin bütün şebeke kısıtları değildir. $PS^{hist}$ son 200 işletme aralığının tarihsel skoru; $HistMileage$ 30 günlük hareket oranı, $\Delta MW/MW$. Capability ve LOC \$/MW-saat, mileage offer \$/hareket-MW. Gerçek skor, 10 saniyelik örneklerle:

$$
\bar S=\frac1n\sum|S_i|,\quad PS=1-\frac1n\sum_i\frac{|R_i-S_i|}{0{,}5\bar S+0{,}5AReg}
$$

Sinyal $S$, yanıt $R$, assignment $AReg$ MW. Bir üründe skor %25 altındaysa o ürünün clearing price kredisi sıfır. LOC de skor %25 altındaysa sıfırdır; iki ürün birden atanmışsa MW ağırlıklı ortalama skora bakılır. Beş dakikalık kredi:

$$
C^{cap}=MW\,PS\,RMCCP/12,\quad C^{mile}=MW\,PS\,(M_t/M^{hist})RMMCP/12
$$

$$
LOC_{r,t}=PS_{r,t}\int_{SP}^{D^{lmp}}(LMP-c_r(q))dq,\quad
RR^{reduced}=\max(0,RR^{econ}-AREG/5\text{ min})
$$

$$
C^{LOC}=\max\{(Offer+OC^{intra}+OC^{shoulder})/12-C^{cap}-C^{mile},0\}
$$

$SP$ reg setpoint (Rev.105 bunu sinyalin aralıkta yukarı veya aşağı ne kadar kaydığına göre düzeltir), $D^{lmp}$ önceki desired MW'den tracking ramp ile erişilen desired MW; $OC$ ilgili kayıp enerji marjlarıdır. Böylece tek bir basit “LMP eksi maliyet” tüm shoulder ve ramp hesabının yerine geçmez. LOC kredisinde $Offer$, $C^{cap}$ ve $C^{mile}$ RegUp ile RegDn tutarlarının toplamıdır; self-scheduled regulation bu krediyi almaz. Yük, capability ve mileage kredilerini her ürünün obligation payıyla (ikili işlemlere göre düzeltilmiş load ratio share), LOC kredilerini net regulation alım payıyla öder.

**Örnek (tek ürün).** Historic mileage 12. R1: 200 MW, skor 0,95, cap offer 18, mileage 0,10, LOC 0 → rank 20,2105. R4: 100, 0,90, 30, 0,05, 8 → 42,8889. R2:150,0,85,25,0,05,20 →53,6471. R5:60,0,92,60,0,02,0 →65,4783. R3:200,0,80,15,0,02,45 →75,30. 550 effective MW gereğinde ilk dördü 462,7, R3 kalan 87,3 effective MW'ı karşılar. RMCP **75,30**, RMMCP **1,26316**, RMCCP **74,03684**. R1 gerçek skor 0,93 ve mileage ratio 1,15 ile 1.147,57+22,51=**1.170,09 dolar/beş dakika** alır. Sinyal örnekleri 10; 10; 8; 6; 7; 9, yanıtlar 9; 9,5; 8; 5; 6,5; 8,5 olduğunda, $AReg=10$ için skor **0,93636**.

**Tasarım tarihi.** 2025-10-01 ile 2026-11-30 arasında tek sinyal ve tek ürün, yarım saatlik clearing, precision-only skor. Eski Reg D'nin $EffMW=MW\,PS\,MBF$ kuralı artık güncel değildir. 1 MW, skor 1, MBF 0,5 ve 2 dolar teklif eski sistemde 0,5 effective MW ve 4 dolar/effective MW demekti. RegUp ve RegDn ayrımı (Phase 2) 2026-12-01'den beri yürürlüktedir (M11 Rev.138, M28 Rev.105). 2026-12-28'de düzeltildi; ilk metin bunu yalnız plan olarak biliyordu. Fiyat ve kredi serileri bu tarihte tek üründen iki ürüne ayrılır. IMM hem LOC hem skor tanımını eleştirir; operatör kuralıyla monitorün önerisi ayrı tutuldu. Veri `ancillary_services_fivemin_hrl`, `reg_zone_prelim_bill`; Türkiye'de SKB ve ikili KS vardır, mileage yoktur.

#### R11. NYISO, MISO ve SPP regulation'ı aynı ödeme değildir

**NYISO.** [MST §15.3.4–15.3.5, 2026-09-16](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) **[B]**:

$$
P^{cap}=SP^{Reg}-Bid_m^{Move}MM,\quad K_{PI}=(PI-PSF)/(1-PSF)
$$

$$
Pay^{DA}=Q^{DA}P^{cap,DA},\quad Bal_i=(Q_i^{RT}-Q^{DA})P_i^{cap,RT}\Delta t_i,\quad
Pay_i^{Move}=P_i^{Move}Move_iK_{PI,i}
$$

$$
Charge_i=-1{,}1(1-K_{PI,i})[RTRinc_iP_i^{RT}+(RTRcap_i-RTRinc_i)\max(P^{DA},P_i^{RT})]\Delta t_i
$$

$MM$ tarihsel movement multiplier, $Move$ altı saniyelik talimatların mutlak hareketi ($\Delta MW$), $PI$ performans indeksi, $PSF$ ödeme ölçekleme faktörü; $RTRinc$ RT assignment'ın DA üstündeki kısmı, $RTRcap$ toplam RT MW. $\Delta t$ saat. 30 MW DA=RT, DA fiyatı 14, RT 12, $Move=40$, hareket fiyatı 0,30, $PI=0,90$, $PSF=0$: beş dakikalık capacity 35, movement 10,80, performance charge −3,85; toplam **41,95 dolar**. PJM'deki az ödeme yerine burada 1,1 katsayılı geri alış vardır.

**MISO.** [BPM-002 r27 §5.2.3](https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip), [MS-OP-029 r61, 2026-11-11, D.18](https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip) **[B]**:

$$
Offer^{Reg}=Offer^{cap}+fOffer^{mile},\quad MCP^{mile}=\max_{eligible\ cleared}Offer_r^{mile}
$$

$$
RT\_REG\_AMT=\sum_i(Q_i^{RT}-Q^{DA})P_i^{RT}/12,\quad
ADD\_MIL\_AMT=\sum_i ADD\_MIL\_VOL_iP_i^{mile}
$$

$$
RT\_ASM\_REG=-RT\_REG\_AMT-ADD\_MIL\_AMT+MIL\_UNDP\_AMT-RT\_MIL\_TOT\_MWP
$$

Son satır MISO'nun charge-positive işaretidir; undeployed mileage charge ve mileage make-whole da vardır. $f$ aylık deployment factor. 2026-10-30 HE1 EST'nin DA 18,98, RT prelim 15,47, mileage 0,99 fiyatlarıyla temsilî 50 MW DA, 40 MW RT, 10 ek mileage hacmi: 949 −154,70 +9,90 = **804,20 dolar**, undeployment ve make-whole hariç. `REGMILEAGEMCP` yalnız RT'dedir.

**SPP.** [v121 §4.5.5, PDF s. 234-236](https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip) **[B]**: dört saniyelik telemetry'den enerji ve contingency rampı çıkarılır. $t$ örnek sayısı, $O$ MW:

$$
O_t^{Reg}=O_t^{tele}-O_0-t\Delta E/75-t\Delta CR/150
$$

Yönlü up/down talimatlarına karşı hareketler negatif sayılarak ilgili mileage'da toplanır; aralık sonucu sıfırın altına indirilmez. Sinyal değişim yönlerini atıp yalnız ilk ve son output'u çıkarmak mileage hesabı değildir. Başlangıç 100 MW, enerji +50, CR +10; ilk telemetry 100,9: 0,9−50/75−10/150=**0,16667 MW** reg hareketi. Her biri 0,2 MW olan dört doğru yönlü örnek, net output başlangıca dönse de **0,8 MW** mileage verir. Settlement Guide §2.7.4–2.7.5 ve Attachment AE'nin tam ödeme formülü okunmadı; para sonucu uydurulmadı. ISO-NE ve CAISO regulation formülleri de açık doğrulama işi olarak kalır.

#### R12. Demand response: önce baseline, sonra net fayda

[PJM OA Schedule 1 §3.3A.2–3.3A.3, 2026-02-02](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oa.pdf) **[B]**. Weekday CBL, son 45 günde uygun beş weekday'in event-hour tüketimine göre en yüksek dördünün ortalamasıdır. Tatil, event günü ve çok düşük tüketimli günler elenir; weekend/holiday için en yüksek 2/3 kullanılır. Simetrik same-day adjustment:

$$
CBL_h=\frac14\sum_{d\in D^4}L_{d,h},\quad
SAA=\frac13\sum_{h\in W}(L_h^{event}-CBL_h),\quad Red_h=CBL_h+SAA-L_h^{meter}
$$

$W$, event'ten bir saat önce biten üç saattir. kWh kullanıldıysa ödeme öncesi 1.000'e bölünür. Event HE15–16; $W$ için CBL 882,5/930/960, aynı gün 920/960/1.000: SAA **35,833 kWh**. Event CBL 1.001,25/992,5 ve meter 700/720 → **337,083/308,333 kWh** azaltım. 85/92 dolar fiyatla **57,02 dolar**. Baseline özel meter verisi olmadan kamu fiyatından çıkarılamaz. Türk temel tüketim kararının ayrıntısı okunmadığı için bire bir eşitlenmedi.

[Order 745, 76 FR 16658](https://www.govinfo.gov/content/pkg/FR-2011-03-24/pdf/2011-6490.pdf) ve [18 CFR 35.28(g)(1)(v)](https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-18?part=35&section=35.28) **[B]**, ekonomik DR'nin LMP alması için net benefits test ister. $L$ başlangıç yükü MWh, $d$ DR, $P_0,P_1$ öncesi/sonrası \$/MWh:

$$
Cost_{remaining}/MWh=LP_1/(L-d),\quad Benefit\iff(P_0-P_1)(L-d)>P_1d
$$

90 MWh, 40→38 dolar ve 5 MWh DR: kalan yüke 40,235 dolar/MWh, net maliyet. 100 MWh, 50→45 ve 5 DR: **47,368 dolar/MWh**, net fayda. Aylık threshold için arz eğrisinde $P(x)=xP'(x)$; yani fiyat azalmasının yüzdesi billing unit azalmasının yüzdesini geçmelidir. SPP'nin fit'i:

$$
P(x)=A+Bx+Cx^2+Dx^3+e^{Fx+G},\quad FAF=Futures_{study}/Spot_{reference},\quad FAO=0{,}1O+0{,}9FAF\,O
$$

[SPP NBT yöntemi](https://www.spp.org/documents/31617/Net%20Benefits%20Test%20Documentation%20and%20History.pdf) **[B]**; $x$ miktar, katsayıların birimleri kullanılan miktar ölçeğine bağlıdır. PJM önceki yılın aynı ay tekliflerinin %85'ini forward/spot oranıyla, SPP %90'ını ölçekler; PJM coal karması %20 Powder River, %50 Northern Appalachia, %30 Central Appalachia. ISO-NE $DRTP=P_{th}FPI_c/FPI_h$ kullanır; PDF'deki kesir çizgisi eksi işareti değildir. SPP'nin **Kasım 2026 threshold'u 29,18 dolar/MWh**, [aylık sonuç dosyasında](https://www.spp.org/documents/78008/Net%20Benefit%20Test%20Results%20Summary_All_hours_Nov2026.docx) yer alır **[B]**.

PJM [M28 §11](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf): $Credit=Q^{DA}LMP^{DA}$, ancak fiyat threshold altındaysa sıfır; RT farkı RT LMP ile. 10 MWh × 62 = **620 dolar**; threshold 30 iken 25 dolar fiyat ödeme vermez. Charge, fayda gören zone'larda load+export oranıyla dağılır: 1.200/30.000 pay **24,80 dolar**. MISO'da threshold altındaki maliyet DR'nin arkasındaki LSE'ye kayar; ISO-NE düşük teklifi threshold'a yükseltir. Aynı test her piyasada aynı dispatch sonucunu vermez.

#### T8. PFK/SFK capacity, SFK iadesi ve yerine getirmeme

[Yan Hizmetler Yönetmeliği m.18–19, 26–31](https://www.mevzuat.gov.tr/MevzuatMetin/yonetmelik/7.5.24112.pdf), denklemler [2017-11-26 RG görüntüleri](https://www.resmigazete.gov.tr/eskiler/2017/11/20171126-8.htm) ve [2025-12-29 m.28 değişikliği](https://www.resmigazete.gov.tr/eskiler/2025/12/20251229-3.htm) **[B]**:

$$
PFKT_{p,f}=\sum_{y,s}PRM_{p,f,y,s}PKB_{f,s}KS_{p,f,y,s},\quad
SFKT_{p,f}=\sum_{y,s}SRM_{p,f,y,s}SKB_{f,s}KS_{p,f,y,s}
$$

$PRM,SRM$ verilen MW, $PKB,SKB$ TL/MW-saat, $KS$ katılım doğrulanırsa 1, değilse 0. Normal ihalede fiyat en yüksek kabul edilen teklif, sonradan ek reserve kendi teklifidir. 200/250/300 TL tekliflerden 300 clearing; 50 MW'ın 24 saatin 23'ünde katılması **345.000 TL**. `anc-pfk`, `anc-pf-qty`, `anc-sfk`, `anc-sf-qty` kamu fiyat/hacim alanları; unit faturası özel.

SFK'nin AGC yüzünden oluşturduğu enerji sapması için:

$$
DM=\frac1{900}\sum_{i=1}^{900}\left(Pgen_i-\frac{MAXC_i+MINC_i}{2}\right)Ksfk_i\times1\,h,\quad
GÖDM=\operatorname{clip}(DM,-Rsfk\times1h,Rsfk\times1h)
$$

$$
DGÖ=\sum_{y,u}GÖDM_{y,u}\{(NPTF_u-NEDF_u)NDK_u+(NPTF_u-PEDF_u)PDK_u\}
$$

$Pgen,MAXC,MINC,Rsfk$ MW; $Ksfk$ tolerans içi yanıt göstergesi; 900 dört saniyelik örnek/saat. Saat çarpanı, yönetmeliğin saatlik MW ortalamasını MWh olarak kullanmasını görünür kılar. $NDK,PDK$ ünite SFK sapması ve katılımcı sapması aynı yöndeyse 1. $NEDF,PEDF$ **T4'ün bütün 2026 dallarıyla** hesaplanır; floor, ceiling ve 1,05 terimi atılmaz. $GÖDM=-12$ MWh, PTF 3.000, SMF 3.400, $k=0,06$: NEDF 3.604, iade **7.248 TL**. +8 MWh, SMF 2.500, $l=0,06$: PEDF 2.350, iade **5.200 TL**. −62 MWh ham sapma, 40 MW reserve'de −40 MWh'a kırpılır. PFK'de bu SFK iadesi yoktur.

Yerine getirmeme capacity ödemesinin kaybına eklenir:

$$
YGB=\max\left(PKB\,YGPRM/4,\ TEM\,YGPRM/TYGRM\right)
$$

SFK için $SKB,YGSRM$ kullanılır. $YGPRM$ katılmayan yükümlülük MW, $TEM$ yerine reserve temin maliyeti TL, $TYGRM$ toplam katılmayan MW. 50 MW, 300 TL; floor 3.750 TL. TEM 90.000, TYGRM 120: **37.500 TL**. “Ceza her zaman %25” demek replacement maliyeti dalını düşürür. 2027-01-01 için günlük ihalenin D-1 10:30'da bitmesi ve saatlik/blok teklifler [2025-01-21 değişikliğinde](https://www.resmigazete.gov.tr/eskiler/2025/01/20250121-5.htm) yazılıdır; bugünkü süreç gibi sunulmadı.

#### T9. Talep tarafı katılımı: kapasite ve aktivasyon iki ayrı fiyat

[2024-12-17 m.31/B–31/G](https://www.resmigazete.gov.tr/eskiler/2024/12/20241217-24.htm) ve [2026-10-19 m.31/E(3)](https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-4.htm) **[B]**:

$$
KBÖT=TTKKM\,TTKKB\,h/KAS+n\,TTKKM\,TTKKB\,ATS
$$

$$
ABÖT=\sum_s(TTKAYM_sTTKAB_s+TTKTM_sAFL_sk_s),\qquad
TTKÖT=KBÖT(1-c/p)+ABÖT
$$

$$
TTKYGB=\sum_{h,s}TTKARM_{h,s}TTKAB_{h,s}\,p_{h,s}\,k^{breach}
$$

$TTKKM$ alınan MW, $TTKKB$ own-bid TL/MW-saat, $h$ minimum kritik günlere ait azami aktivasyon saati, $KAS$ kritik ay sayısı, $n$ minimumun üstündeki günler, $ATS$ gün başına saat. $TTKAYM$ azaltılan MWh, $TTKAB$ en yüksek kabul edilen activation teklifinden TL/MWh; $TTKTM$ test MWh, $k_s$ test göstergesi. $c/p$ katılmadı saatlerinin talimat saatlerine oranı. Ceza denklemindeki $p$ başka bir değişkendir: katılmadı göstergesi; $k^{breach}$ tekrar katsayısı 1,1,2,3'tür, dördüncü ihlalde çıkarma da vardır.

20 MW × 3.000, $h=30,KAS=3,n=0$: capacity **600.000 TL**. 160 MWh × 5.000: activation **800.000 TL**. Sekiz talimat saatinin biri katılmadı: **1.325.000 TL**. İlk ihlalde 20 MW'lık iki saat yerine gelmediyse ceza **200.000 TL**, dördüncüde **600.000 TL** ve çıkarma. ABD ekonomik DR'sindeki aylık NBT yerine, burada kritik gün capacity ürünü ve TEİAŞ aktivasyonu vardır. Kamu yayını ve temel tüketim yöntem kararının ayrıntısı araştırmada doğrulanmadı.


### Kapasite: kurulu MW ile güvenilir MW aynı değil

Dayanak [kapasite araştırması](../research_notes/EPTR%20benzeri%20ABD%20veri%20sistemleri/13-calc-capacity-adequacy.md) ve [denetim B](../research_notes/EPTR%20benzeri%20ABD%20veri%20sistemleri/18-verification-calc-b.md). Para birimleri burada birbirine çevrilmedi: \$/MW-day ile \$/kW-month arasında 1.000 ve gün sayısı açıkça taşınmalı. Bir kapasite fiyatı, teslimat yılının ve accreditation'ın dışında anlamlı değildir.

#### K1. PJM'nin güvenilirlik gereği ve FRR uyuşmazlığı

[M18 Rev.63, 2026-09-24, §2.4](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf) ve [M20A Rev.3, 2026-06-24, §2.9–2.11](https://www.pjm.com/-/media/DotCom/documents/manuals/m20a.pdf) **[B]**:

$$
IRM=ICAP_{fleet}/L^{solved}-1-CBOT,\quad F_{pool}=\sum_r AUCAP_r/\sum_r ICAP_r,\quad FPR=(1+IRM)F_{pool}
$$

$$
RR_{RTO}=L^{forecast}FPR-\sum FRRObligation+Adj_{EE}-Adj_{PRD},\quad
RR_{LDA}=UCAP^{internal}+CETO-MinInt_{FRR}+Adj_{EE}-Adj_{PRD}
$$

$ICAP$ kurulu kapasite MW, $AUCAP$ accredited unforced kapasite MW, $L^{solved}$ filonun 0,1 gün/yıl LOLE'de taşıyabildiği 50/50 peak, $CBOT$ ties katkısı 0,015; $FPR$ boyutsuz. FRR, kendi kapasite gereğini dışarıda karşılayan kuruluşun yükümlülüğü; $EE,PRD$ enerji verimliliği ve price-responsive demand düzeltmeleri. $CETO$ LDA'nın güvenilirlik için ihtiyaç duyduğu ithalat MW; $CETL$ taşıyabildiği sınırdır, aynı sayı değildir.

**2029/30 örneği.** $(203.004/166.521-1)-0,015=0,2041$; yayımlanan IRM %20,4. $1,204×0,7668=0,92323$, yayımlanan FPR 0,9232. $171.915,5×0,9232=158.712,39$ UCAP MW. Ancak [planning workbook](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction.xlsx)'un “adjusted for FRR” satırı, **10.932,904 MW FRR obligation'ı çıkarmadan aynı 158.712,4'ü gösteriyor**. 2028/29 dosyasında çıkarma yapılmıştı. Denetimdeki alternatif $158.712,4-10.932,904=147.779,496$ MW'dır; **PJM'nin yayımladığı yeni eğri değildir**. RPM-only arzı, FRR dahil posted talep eğrisine karşı temizlemek yaklaşık 10,9 GW hata yapar. Repost veya açıklama bekleyen uyuşmazlık korunmalı.

Veri `Planning Parameters`: `IRM`, `Pool-Wide Accredited UCAP Factor`, `FPR`, `Preliminary Forecast Peak Load`, `Reliability Requirement adjusted for FRR`, `CETO`, `CETL`. Türkiye'de bütçeyi MW güvenilirlik hedefinden türeten yayımlanmış bir karşılık bulunmadı.

#### K2. Gross CONE, E&AS ve Net CONE

[M18 §3.3 ve OATT Attachment DD §5.10](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf) **[B]**. Referans yeni CT'nin yıllık maliyeti CONE, beklenen net enerji ve AS marjı EAS; ikisi \$/ICAP-MW-yıl. Yıllık güncelleme:

$$
\Delta I=0{,}15\Delta QCEW_{2371}+0{,}10\Delta PPI_{materials}+0{,}46\Delta PPI_{turbines}+0{,}29\Delta GDPdeflator
$$

$$
CONE_{a,y}=CONE_{a,y-1}(1+\Delta I_{a,y}),\quad
CONE_{5,y}=CONE_{5,y-1}(1+\Delta I_{5,y})ALF_y
$$

$$
CONE_{RTO}=\tfrac15\sum_a CONE_a,\quad EAS_{RTO}=P_{67}\{EAS_z\},\quad
NetCONE^{ICAP}=(CONE-EAS)/365,\quad NetCONE^{UCAP}=NetCONE^{ICAP}/R_{ref}
$$

Endeksler işçilik, malzeme, türbin ve genel fiyat değişimleri; $ALF$ Area 5 asset-life düzeltmesi (2029/30 için 1,025), $P_{67}$ zonal EAS'lerin 67. yüzdeliği; $R_{ref}$ referans CT'nin accreditation'ı. EAS her zone'da forward fiyatlara oturtulmuş üç tarihsel yıl simülasyonunun ortalamasıdır. Endeks ağırlıkları bütün bir finansman modelinin yerine geçen gerçek proje WACC'si değildir.

2029/30: CONE **233.111**, EAS **137.559**, fark 95.552 \$/MW-yıl. /365 = **261,7863 \$/ICAP-MW-day**; /0,76 = **344,4557 \$/UCAP-MW-day**. Kapasite ödemesi bu Net CONE'yi doğrudan almaz; eğriyi ve performance rate'i besler. Türkiye'nin SMB/DMB'si temsilî maliyet kullanır, fakat beklenen piyasa gelirini burada olduğu gibi ex ante tek yıllık fiyat anchor'ına indirmez.

#### K3. VRR, collar ve yayımlanan noktanın anlamı

[Attachment DD §5.10(a)(i), effective 2026-04-29](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oatt.pdf) **[B]**. 2028/29–2029/30 için, CONE ve EAS günlük ICAP birimindeyken:

$$
P_1=\max(1{,}15CONE-0{,}75EAS,0{,}2CONE)/R_{ref},\quad Q_1=0{,}99RR
$$

$$
P_2=P_1/2,\ Q_2=1{,}015RR,\ P_3=0,\ Q_3=1{,}06RR,\quad
P^{cap}=\min(256{,}75/R_{ref},P_1),\quad P^{floor}=138{,}25/R_{ref}
$$

$$
P^0(Q)=\begin{cases}P_1&Q\le Q_1\\P_1-(P_1-P_2)(Q-Q_1)/(Q_2-Q_1)&Q_1<Q\le Q_2\\P_2(Q_3-Q)/(Q_3-Q_2)&Q_2<Q\le Q_3\\0&Q>Q_3\end{cases}
$$

Collar uygulanabilir bölümde $P(Q)=\max(P^{floor},\min(P^{cap},P^0(Q)))$. Bu uzatılmış tabanın bütün sınırsız MW'ı satın alma zorunluluğu olduğu anlamı çıkarılamaz; clearing miktar sınırları tarifenin parçasıdır.

**Örnek.** K2 girdileriyle $P_1=594,4787$, $P_2=297,2394$, cap **337,8289**, floor **181,9079** \$/UCAP-MW-day. Posted RR=158.712,4 kullanılırsa $Q_1=157.125,276$, $Q_2=161.093,086$, $Q_3=168.235,144$. Cap'in eğriyle kesişimi **160.551,26**, floor'unki **163.864,27 MW**. Gereğin tam üzerinde uncapped 475,5830, capped 337,8289. **FRR çıkarılmış senaryoda** RR 147.779,496; kesişimler **149.491,69** ve **152.576,48**, kink **149.996,19**, son nokta **156.646,27 MW**. Fiyatlar değişmez; miktar ekseni değişir.

Tarifenin point 2 cümlesi literal okunursa ikinci bir accreditation bölmesi çıkar; posted workbook bir kez böler. Burada posted değerler izlendi, yorum uyuşmazlığı gizlenmedi. “Point (b)” her LDA'da kink değildir: cap kink'in altındaysa o nokta kaybolur; etiketler PRD tablosunda da tekrar eder. Parser yalnız satır adına güvenemez. Türkiye'de PTF tavanı vardır, fakat miktar arttıkça azalan kapasite talep eğrisi yoktur.

#### K4. Accredited UCAP ve offer cap

[2026 ELCC/RRS, 2026-10-30, Table 23 ve ilgili bölümler](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/2026-pjm-elcc-rrs.pdf) **[B]**:

$$
AUCAP_r=\min(CIR_r,C_rR_cPA_r),\qquad PA_r=\frac{\sum_{h,b}\rho_{h,b}A_{r,h,b}}{\sum_{h,b}\rho_{h,b}A_{c,h,b}}
$$

$CIR$ interconnection kapasite hakkı MW, $C$ ICAP veya etkin nameplate; $R_c$ class rating, $PA$ resource performance adjustment, $\rho$ saat ve sıcaklık bin'inin risk ağırlığı, $A$ availability. DR'de nominated ICAP ve ilgili istisnalar geçerlidir; M21B'nin bütün ayrıntısı okunmadı. 600 MW CC × %75 ×1,02=**459 MW UCAP**; CIR daha düşük değilse 337,83 dolar ve 365 günle **56,60 milyon dolar/yıl**. Aynı UCAP fiyatında 4-hour storage %57 →192,56; tracking solar %7 →23,65 \$/kurulu-MW-day. Class oranı capacity factor değildir.

Existing resource offer tavanı için [Attachment DD §6.4, §6.8 ve M18 §5.4](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oatt.pdf) **[B]**:

$$
ACR=AF(AOML+AAE+AFAE+AME+AVE+ATFI+ACC+ACLE)+ARPIR+APIR+CPQR
$$

$$
MSOC=\max(ACR-PPMR,CPQR),\quad NetACR^{UCAP}=(GrossACR-NetEAS)/(R_cPA_r)
$$

Birimler önce aynı yıllık kurulu-MW tabanına getirilir, günlük fiyat için 365'e ve sonra accreditation'a bölünür. $AF$ 1,10 ve 10 yıllık Handy-Whitman enflasyon düzeltmesi; AOML işçilik, AAE idare, AFAE yakıt erişimi, AME bakım, AVE değişken gider, ATFI vergi/harç/sigorta, ACC carrying charge, ACLE şirket gideri; ARPIR yatırım geri ödeme düzeltmesi, APIR yatırım × capital recovery factor, CPQR performance riski, PPMR öngörülen piyasa geliridir. Formüldeki risk maliyetini iki kere eklememek gerekir.

**Örnek.** İlk sekiz gider 33.500 \$/MW-yıl, AF 1,15, APIR 3.000, CPQR 4.000, ARPIR 0: ACR **45.525**. Piyasa geliri 35.000: net 10.525; risk floor 4.000'den büyük. /365/0,765 = **37,69 \$/UCAP-MW-day**. Default CC gross ACR 128,427 günlük ICAP ve varsayılan EAS 110 ise **24,09**. Tavanlar unit bazında özel; default workbook açık. Türkiye'de capacity offer ihalesi ve bu tavan yoktur; KKO/EAK aynı risk bazlı accreditation değildir.

#### K5. Auction, lokasyon fiyatı ve yükün günlük faturası

[M18 §5, §7, §9.2.1](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf) ve [Attachment DD §5.12](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oatt.pdf) **[B]**. Azaltılmış modelin amacı $\max\sum_jP_jd_j-\sum_io_ix_i$: $x_i$ cleared UCAP MW, $o_i$ offer \$/MW-day, $d_j$ VRR talep MW. Sistem balance duali $\lambda$, nested LDA kısıtlarının duali $\mu_L$ ise:

$$
RCP_L=\lambda+\sum_{L'\supseteq L}\mu_{L'}
$$

Her modeled LDA'nın kendi VRR eğrisi vardır. Yalnız $\sum_{i\in L}x_i\ge RR_L-CETL_L$ hard-floor'u kullanmak yerel miktarı fazla temizleyebilir. Araştırmanın basit hard-floor LP'si **150 dolar sistem +30 dolar LDA**, yerelde 450 MW veriyordu; denetimde son 50 MW'ı 25 dolar değerleyen yerel talep eğrisiyle **400 MW** ve aynı fiyatlar bulundu. Bu bir model kapsamı düzeltmesidir, gerçek auction sonucunu yeniden üretme iddiası değildir.

**Gerçek 2028/29 BRA.** [2026-07-14 sonuç raporu](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf) **[B]**: 138.317,8 MW RPM, 10.863,8 FRR, toplam 149.181,6; yayımlanan shortfall 6.831,3 UCAP MW. Bütün LDA'lar **325 \$/MW-day**, yıllık RPM değeri $138.317,8×325×365=$ **16,41 milyar dolar**. 2026/27 IRM için sonraki raporda %18,6, kendi dönem raporunda **%19,1/FPR 0,917** vardır; denetim ilgili auction için ikinciyi kullanır, fark açıklanamadı. 2026-10-29 Reliability Backstop dosyası bir **öneridir**, 15 yıllık teklif şartlarını kesinleşmiş auction gibi kullanmak doğru değildir.

Yük ödemesi BRA headline fiyatından doğrudan çıkmaz:

$$
LAOPL_z=ZLA_z\frac{ZWNSP_z}{ZPLDY_z-ZLA_z},\quad AdjZWNSP_z=ZWNSP_z+LAOPL_z
$$

$$
FinalSF_z=FinalZonalUCAPObligation_z/(AdjZWNSP_zFPR),\quad
DailyUCAP_p=OPL_pFinalSF_zFPR,\quad LRC_{p,d}=DailyUCAP_pFZCP_z
$$

$ZLA$ zonal load adjustment, $ZWNSP$ weather-normalized peak, $ZPLDY$ delivery-year forecast, $OPL$ müşteri obligation peak load; MW. $FinalSF$ boyutsuz, $FZCP$ final zonal \$/MW-day; incremental auction'lar ve make-whole sonrası çıkar. Zonal obligation, RTO final peak içindeki payla net cleared buy−sell miktarından gelir. CTR iadesi $FinalEconomicValueOfCTRs/FinalZonalUCAPObligation$ ile ayrıca düşer.

2028/29 BRA dosyasında DOM: ZWNSP 22.700, ZPLDY 28.023, ZLA 6.956 → adjusted **30.195,19**. SF 0,8844 ve FPR 0,9401, BRA 325 varsayımıyla bir PLC-MW için **270,21 dolar/gün**, 2,5 kW ticket için **246,57 dolar/yıl**. COMED SF 0,9224 →281,82 dolar/gün; aynı ticket **257,16 dolar/yıl**. Bunlar final fiyat değil, BRA üzerinden gösterimdir; workbook'ta final fiyat alanları TBD idi. Türkiye'de kapasite maliyeti iletim tarifesine girer, müşteri 1CP ticket'ı üzerinden bu formülle ödenmez.

#### K6. LOLE, LOLH, EUE ve ELCC

[M20A §1.2–2.7](https://www.pjm.com/-/media/DotCom/documents/manuals/m20a.pdf) **[B]**. Senaryo $s$ olasılığı $p_s$, saatlik supply−load marjı $M_{s,h}$ MW, gün $d$, saat uzunluğu $\Delta t_h$:

$$
LOLE=\sum_sp_s\sum_d1[\exists h\in d:M_{s,h}<0]\quad(gün/yıl)
$$

$$
LOLH=\sum_sp_s\sum_h1[M_{s,h}<0]\Delta t_h\quad(saat/yıl),\quad
EUE=\sum_sp_s\sum_h(-M_{s,h})^+\Delta t_h\quad(MWh/yıl)
$$

0,1 gün/yıl kriteri bir blackout takvimi değildir. [PJM 2029/30 lost-hours dosyası](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/29-30-info-for-loss-of-load-hours.xlsx)'nın önceki araştırmadaki yeniden hesabı **[C]**: 41.600 eşit ağırlıklı senaryo, 15.684 lost hour, 4.153 event day → **0,37702 saat/yıl**, **0,099832 gün/yıl**. Solved EUE 2.120 MWh; forecast/solved peak oranıyla $2.120×171.530/166.521=$ **2.183,77 MWh/yıl** (kaynakta yuvarlanmamış girdilerle 2.183,7). Gün başına ortalama 3,78 lost hour; LOLE aynı kalırken EUE büyüyebilir.

Marginal class accreditation:

$$
R_c=\frac{EUE^{base}-EUE^{+100MW,c}}{EUE^{base}-EUE^{+100MW,perfect}}
$$

Perfect, kesintisiz unlimited MW'dır; class eklemesi saatlik availability'yle yapılır. Table 25: base 2.183,70, perfect 2.138,41, onshore wind 2.166,83 →16,87/45,29=**%37,249** (posted %37). 4-hour storage 25,62/45,29=**%56,569**, tracking solar 3,37/45,29=**%7,441**. 100 MW her kaynağa 100 güvenilir MW vermez.

**Küçük bağımsız örnek.** İki bir saatlik yük kesiti 80 ve 100 MW. Birbirinden bağımsız iki 60 MW termik ünitenin availability'si %90; toplam available MW 0/60/120, olasılıklar 0,01/0,18/0,81. EUE $0,01(80+100)+0,18(20+40)=12,6$ MWh. 10 MW perfect eklenince 8,8; %50 olasılıkla 10 MW veren bağımsız class eklenince 10,7. EUE katkı oranı **%50**. Yeni yükü taşıma tanımındaki ELCC için yük, aynı LOLE/EUE kriterine geri gelecek şekilde ayrıca çözülür; bu sınıf oranı o yük artışının otomatik aynısı değildir. Türkiye'de yayımlanmış kapasite mekanizması bu olasılık ölçütünü kullanmaz.

#### K7. MISO: mevsimsel güvenilirlik eğrisi ve ZRC

[BPM-011 r35, 2026-10-01, Appendix G/M ve §5.3, §5.8](https://cdn.misoenergy.org/BPM-011%20Resource%20Adequacy110405.zip) **[B]**:

$$
SF=NetCONE^{annual}/MRI_{0.1},\quad P_s(q)=SF\,MRI_s(q)/days_s
$$

$MRI$ bir perfect MW'ın önlediği EUE, MWh/MW-yıl; küçük ilavede LOLH ile ilişkili, bütün miktarlar için sabit değildir. $SF$ \$/MWh; $P_s$ \$/MW-day. Temsilî Net CONE 90.000, yayımlanan seasonal LOLH 0,235/0,014/0,030/0,011 →toplam 0,290; SF **310.344,83**. 92/91/90/92 günle seasonal fiyat **792,73 /47,75 /103,45 /37,11**; günlerle çarpıp toplamak 90.000 dolar/yıl verir. Gerçek literal RBDC tablosu okunamadı; bu örnek fiyatın modelden nasıl geldiğini gösterir.

Clearing'in ex-ante/ex-post formu:

$$
ACP_k^{EA}=\min(SeasonalCONE_k,SP_{sys}+SP_{SRIC}+SP_{SREC}+SP_{LCR}+SP_{CIL}+SP_{CEL})
$$

$$
ACP_k^{EP}=\min(ACP_k^{EA},SP_{sys}+SP_{SRIC}+SP_{SREC}+CONE_k/N_k^S),\quad SeasonalCONE_k=CONE_k/days_s
$$

Dual'ler sistem balance, subregion import/export, local clearing, capacity import/export limitleridir. $N_k^S$ shortage günleri. North marjinal 120, South import duali 80 ise **120/200 dolar** zonal fiyat çıkar. $CONE=120.000$ yıllık dolar/MW ve yaz 92 günse seasonal cap **1.304,35** günlük; bir mevsimde yıllık gross CONE kadar ödeme yapabilir, dört mevsimde 4×. Yıllık CONE'yi önce dörde bölmek bu cap'i yanlış küçültür.

Schedule 53 için $ISAC=0,2ISAC_{T1}+0,8ISAC_{T2}$; $SAC=ISAC×Ratio_{UCAP/ISAC}$. T1 normal availability, T2 tight RA saatleri. 68/72 MW ve 0,99 ratio →71,2 ISAC, **70,488 SAC MW**; 424,30 dolar ×92 günle **2.751.541 dolar**. Bütün kaynakların bu Schedule 53 formülünü kullandığı varsayılmaz; wind/solar sınıf kuralları ayrıdır.

LSE deficiency ve opt-out:

$$
CDC=MW_{def}\,2{,}748(CONE^{annual}/365)days_s
$$

$$
FinalPRMR=\sum_{LBA}(CPD-FRP+FRS)(1+TL)(1+PRM+Adder_{optout})
$$

$CPD$ coincident peak, $FRP/FRS$ full-responsibility alış/satış, $TL$ kayıp oranı. 50 MW, 120.000 CONE, 92 gün →**4.155.879 dolar**. $(1.000-50)×1,025×1,1=$ **1.071,125 MW** opt-out örneği. Kamu verisi PRA Results, SAC/ratio ve opt-out postings; unit availability özel. Türkiye'de LSE'nin böyle bir seasonal MW obligation'ı yoktur.

#### K8. NYISO, ISO-NE, California ve SPP aynı kapasite ürünü değil

**NYISO.** [MST §5.11.5, §5.14.1.2, 2026-08-25](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf) **[B]**:

$$
REQ=(1+IRM)L^{peak},\ s=ICAP/REQ,\quad
P^{ICAP}(s)=\min\{P_{max},\max[0,P_{100}(Z-s)/(Z-1)]\},\quad
P^{UCAP}=P^{ICAP}/(1-d_{peaker})
$$

$P_{100}$ requirement'taki \$/kW-month, $Z$ zero-crossing oranı, $P_{max}=1,5C_{peaker,month}$, $d_{peaker}$ referans derating. Winter 2026/27 NYCA $P_{100}=4,13$, $Z=1,12$, cap 14,16. Arz requirement'ın %105,8'i ise **2,13383 \$/ICAP-kW-month**; temsilî derating %35 →**3,28282 UCAP**, 100 MW'a **328.282 dolar/ay**. Nested locality fiyatı parent'ın altına düşmez. Kaynağın CAF'ı ve peaker'ın fiyat dönüşüm derating'i karıştırılmaz. Kamu veri ICAP monthly spot reports/curves; Summer 2026 curve ve manual erişimi açık kaldı. Türkiye'de aylık bütçe olması aylık capacity clearing olduğu anlamına gelmez.

**ISO-NE.** [CAR-PD'yi kabul eden 2026-03-30 order](https://www.iso-ne.com/static-assets/documents/100033/er26-925-000.pdf) **[B]**: first ACA Mayıs 2028, delivery 2028/29; FCA 18 son forward auction. CAR-SA'nın seasonal MRI ayrıntıları ise 2026-11-01'de **öneri**. [2026-05-08 seasonal rate memo](https://www.iso-ne.com/static-assets/documents/100035/a07g_2026_05_12-14_mc-rc_carsa_seasonal_payment_rate_calculation_memo.pdf) **[B, öneri]**:

$$
P(q)=NetCONE\frac{MRI(q)}{MRI(NICR)},\quad MRIC=rMRI\,MCap
$$

$$
12NetCONE\,QC=6SPR_sMRIC_s+6SPR_wMRIC_w,\quad SPR_s/MRI_s=SPR_w/MRI_w
$$

$$
SPR_j=\frac{2NetCONE\,QC\,MRI_j}{MRIC_sMRI_s+MRIC_wMRI_w}
$$

$QC,MCap,MRIC$ aynı kapasite biriminde, $SPR$ \$/MRIC-kW-month. Net CONE 9,078, QC300 MW, seasonal MRIC270/200, MRI0,00024/0,00036 →**9,55579/14,33368**; iki mevsim **32.680,8 bin dolar**, yıllık $9,078×12×300.000$ ile aynı. Bu bir CAR-SA forecast fiyatı değildir.

Load tarafında [MR1 III.13.7.5](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_sec_13_14.pdf) **[B]**:

$$
Charge_{p,z}=CLO_{p,z}\,ZoneCosts_z/ZCO_z,\quad
ZoneCosts_z=TotalCosts\frac{ZCO_zCCP_z}{\sum_kZCO_kCCP_k}
$$

$ZCO=(\sum CSO+HQICC)×$ zonal coincident-peak payı; $CLO$ LSE'nin obligation'ı kW. FCA 18 için 31.556.000 kW×3,58=112.970.480 dolar/ay; HQICC1.041 MW eklenince toplam ZCO32.597 MW. Tek zone ve 1.000 MW CLO örneği **3.465.671 dolar/ay**. Reconfiguration ve diğer düzeltmeler hariç. Türkiye'nin iletim tarifesi üzerinden maliyet kurtarımıyla aynı dağıtım anahtarı değildir.

**California.** CPUC/CAISO belgeleri ağdan okunamadı. [Track 3 fact sheet](https://www.cpuc.ca.gov/-/media/cpuc-website/divisions/energy-division/documents/resource-adequacy-homepage/oga-fact-sheet-on-track-3-decision-final.pdf)'in arama özetinden gelen %18 PRM ve slice-of-day **[İ]**. Öğretici model:

$$
\forall h:\quad\sum_rCountedMW_{r,h}+Dis_h-Ch_h\ge L_h(1+PRM),\quad
SOC_{h+1}=SOC_h+\eta_cCh_h\Delta t-Dis_h\Delta t/\eta_d
$$

Counted MW resmi NQC'nin tam uygulanışı değildir; bu denklemler CPUC testinden daha sıkıdır. CPUC şablonu bataryayı her saat NQC'siyle, yani enerji / 4 ile sınırlar ve günün toplam fazlasını şarj enerjisiyle karşılaştırır ([User's Guide rev. 39](https://www.cpuc.ca.gov/-/media/cpuc-website/divisions/energy-division/documents/resource-adequacy-homepage/resource-adequacy-compliance-materials/guides-and-resources/sod-template-users-guide-version-39.pdf), s. 31-33). `muzayedesiz-yeterlilik` dersi hesabı gösterir. Temsilî peak 973 MW ×1,18=**1.148,14 MW**, 620 firm MW ile solar sıfırken gap 528,14; 120 MW battery tek saatte gap'i en fazla 120 azaltabilir, ertesi saatin enerjisi SOC'a bağlıdır. Araştırmanın tam 24 saat LP'si kendi varsayımlarıyla 434,32 MW flat alım bulmuştu; bu bir compliance doğrulaması veya kamu RA fiyatı değildir. RA sözleşmeleri bilateral, penalty/RAAIM güncel denklemi açık iş olarak kalır.

**SPP.** [Resource Adequacy Workbook v11, 2025-12-05](https://www.spp.org/documents/45078/resource_adequacy_workbook_instruction_manual.docx) **[B]**:

$$
NPD=Peak-FirmPurchases+FirmSales-DR,\quad RAR=NPD(1+PRM),\quad Deficiency=\max(RAR-TotalCapacity,0)
$$

2.000−100+40−60=1.880 MW; **varsayılan** %16 PRM →2.180,8; capacity 2.110 →**70,8 MW** eksik. Düzeltme, 2026-12-28 (Attachment AA §13 ve §14, yürürlük 2026-04-26, ER26-1489): ödeme = accredited MW açığı × 1.000 × CONE (139,85 \$/kW-yıl) × %125, %150 veya %200; bölge daraldıkça çarpan büyür. 70,8 MW açık 12,4, 14,9 veya 19,8 milyon dolar eder. %16 taban marjdır (yaz %16, kış %36). Tarife testi accredited marjı kullanır: 2026 yazı %7,06, 2026/27 kışı %15,28. Bu yüzden örnek gerçek bir fatura değil, hesabın gösterimidir. PBA/ELCC/Fuel Assurance dahil accreditation ile seasonal gereği aynı MW tabanına getirmek gerekir. Türkiye'de perakendeciye böyle bir compliance testi yoktur.

#### K9. PJM ve ISO-NE performance: aynı kısa aralık, farklı rate ve limit

**PJM.** [Attachment DD §10A–10B, 2026-06-27](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oatt.pdf), [M18 §8.4A, §9.1.10](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf) **[B]**. Hesap Emergency Action'ın kapsadığı alan içindir:

$$
BR_i=\min\left(\frac{Gen_i+Stor_i+\max(NetImports_i,0)+Bonus_i^{DR}+Bonus_i^{PRD}}{\sum UCAP^{gen+stor}},1\right)
$$

$$
Expected_{r,i}=UCAP_rBR_i,\quad Short_{r,i}=\max(Expected_{r,i}-Actual_{r,i},0),\quad
Rate=NetCONE^{ICAP}D/(30×12)
$$

$$
Charge=Short×Rate,\quad AnnualLimit=1{,}5RCP_{BRA}UCAP^{max}D
$$

DR expected kendi committed MW'ıdır. Actual, uygun enerji artı reserve/regulation assignment; excusal kuralları ayrıca uygulanır, aralıklar birbirine netlenmez. $D$ delivery-year gün sayısı, rate \$/MW-beş-dakika. 2028/29 RTO Net CONE 257,297 ile rate **260,87057**; $BR=122.000/137.000=0,890511$. 500 UCAP MW ve actual 120: short **325,25547**; charge **84.849,58 dolar/aralık**, 288 aralık **24,44 milyon**. Limit $1,5×325×500×365=$ **88.968.750 dolar**.

**Bütün bölgeye tek rate (düzeltme, 2026-12-28):** FERC 2025-02-14'te, 2026/27'den itibaren RTO Net CONE'a dayanan tek rate'i kabul etti (190 FERC ¶ 61,088, ER25-682), M18 de bunu uygular. PJM'in yayımladığı §10A sayfasında hâlâ "for the LDA" yazar. ComEd ve DOM dahil her LDA'da aynı rate geçerlidir. Bonus ayrıca scheduling cap'i taşır:

$$
Bonus_{r,i}=\max[\min(Actual_{r,i},Scheduled_{r,i})-Expected_{r,i},0],\quad
Credit=Pool\,Bonus_r/\sum Bonus
$$

150 MW fiziksel overperformance fakat yalnız 50 MW schedule üst payı, 2.000 MW bonus toplamı ve 240 milyon havuz →**6 milyon dolar**, 18 milyon değil. Self-scheduled kaynakta LMP Desired MW sınırı da vardır. 2028/29'dan itibaren PAI dışı DR/PRD Non-Curtailment charge yarım rate'dir. 100 MW kısa, 40 MW fazla, rate 260,87: pool 13.043,50; overperformers 5.217,40, LSE'ler 7.826,10 dolar. `ToOver=Pool×min(ΣBonus/ΣShort,1)`. Kısa kalanlar finanse eder; bu satırda kalan tutar yük tarafına döner.

**ISO-NE.** [MR1 III.13.7.2–13.7.4, effective 2026-10-01](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_sec_13_14.pdf) **[B]**:

$$
BR_t=\min[(Load_t+ReserveReq_t)/\sum CSO,1],\quad
Score_{r,t}=(Actual_r-BR_t\max(CSO_r,0))\Delta t,\quad CPP=Score×PPR
$$

$Actual$ enerji artı Reserve Quantity for Settlement MW, $CSO$ Capacity Supply Obligation MW, $\Delta t=5/60$ saat. Tarife output'u interval miktarı olarak kullanır; MW girdilerde saat dönüşümü görünür tutuldu. **PPR 2026-09-01'den sonra 3.500 \$/MWh**; FCM web sayfasının 9.337'si eskiydi. 23.000 yük, 2.300 reserve, 28.000 CSO →BR0,903571. 400 MW CSO tripped →**−105.416,67 dolar**, 300 MW CSO/actual 300 →**+8.437,50**, CSO0/actual 50 →**+14.583,33** bir aralıkta. 400 MW ünitenin iki saati −2,53 milyon; base 400.000 kW×3,58=1,432 milyon, net ay **−1,098 milyon**, bu örnekte monthly stop-loss'a gelmez.

Stop-loss hesabı, herhangi bir aralıkta Actual Capacity Provided miktarının kaynağın kendi CSO'sunu aşan kısmıyla ilişkili CPP'leri dışarıda bırakır (III.13.7.3.1 ve III.13.7.3.2(c)). Monthly charge sınırı $FCA_{starting}\,CSO$. Cumulative annual performance payment alt limiti, $MaxCSO$ kW iken:

$$
StopLoss=MaxCSO[3(FCA_{clearing}-FCA_{starting})-12FCA_{clearing}]
$$

400.000 kW, 3,58 ve 14,525 →**−30,318 milyon dolar gross performance**, 12 aylık base sonrası **−13,134 milyon net**. İkincisini gross charge limiti diye kullanmak hatalıdır. Deficiency pozitif skorlu kaynaklara ay bazında paylaştırılır; stop-loss kaynaklı gap limitte olmayan kaynaklara CSO payıyla yansır. Tam redistribution aşaması atlanarak 3.500 dolar tüm bonusların kesin nakit geliri sayılamaz.

System-Backed Export için $NetSBE^{gen}=\min(Output+RQS-Export,0)$; diğer satışlarda $\min(Purchases-Sales,0)$; $Charge=NetSBE×\Delta t×PPR$. 150 export, 100 output,20 reserve →**−8.750 dolar/aralık**. System-Backed Export Charge, açıkça aksi belirtilmedikçe CPP sayılmaz; resource stop-loss havuzuna otomatik eklenmez (III.13.7.2.A.2). Kamu veri scarcity summaries ve event reports; unit charge özel. Türk KÜPST'nin her saat plan sapmasıyla, kapasite mekanizmasının aylık %20 talimat testi bu acil durum performans transferinden ayrı ürünlerdir.

#### K10. Capacity deficiency ve ERCOT'un energy-only hesabı

PJM [M18 §9.1.3](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf) **[B]**: AUCAP düşüşünden gelen günlük shortage için rate WARCP; diğer shortage için $WARCP+\max(0,2WARCP,20)$ \$/MW-day. WARCP325, shortage 50 MW'ın 30'u accreditation düşüşü: $30×325+20×390=$ **17.550 dolar/gün**. Bu PAI cezası değildir; ayrı obligation açığıdır.

ERCOT'ta capacity auction yerine enerji/AS scarcity geliri vardır. 140 \$/kW-yıl varsayılan CT fixed-cost gereği, cap 5.000 ve değişken maliyet 40 ile $140.000/(5.000-40)=$ **28,23 saat/yıl** cap geliri gerektirir; bu bütün yılın fiyat simülasyonunun yerine geçmez.

[16 TAC §25.509](https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-509) **[B, mevzuat kopyası]** için circuit breaker:

$$
POC_d=10GasIndex_d,\quad PNM_y=\sum_t\max(RTEP_t-POC_d,0)minutes_t/60
$$

Gas Index \$/MMBtu, 10 MMBtu/MWh heat-rate proxy; PNM **\$/MW**, threshold 315 \$/kW-yıl =**315.000 \$/MW**. Gaz 3,20 ve dört 15 dakikalık fiyat 5.000/2.500/60/25 →**1.866 dolar/MW**. Eşik aşılırsa SWCAP5.000'den 2.000'e yılın kalanı için iner; 15 dakikalık veriyi saat çarpanı olmadan toplamak dört kat hata yapar. Daily PNM kamuya yayımlanmalıdır, fakat dosyası okunamadı.

[16 TAC §25.508](https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-508) reliability standardı **0,1 olay/yıl**, duration 12 saatin altında ve %1 exceedance tolerance; PJM'nin 0,1 **gün/yıl** birimiyle karıştırılmamalı. PCM ise [HB1500 §39.1594](https://capitol.texas.gov/tlodocs/88R/billtext/html/HB01500F.htm)'ün koşulladığı bir programdır **[B]**; uygulanmış clearing formülü yoktur. Merkezî, tek bölgesel fiyat; dispatchable availability, forward bid üst sınırı, nonperformance penalty, RTC önkoşulu ve yıllık net 1 milyar dolar sınırı şartları vardır. Basit ölçek örneği:80.000 MW×30 eligible saat için 1 milyar/(80.000×30)=**416,67 dolar/MWh-credit**, 500 MW×28 saat=**5,833 milyon**. Bu yasal tanımın tam settlement modeli değildir; gross/net maliyet farkı yüzünden 1 milyarı doğrudan tüm ödemelere tavan yapmak da kesinleşmiş kural sayılmaz. Programın rafta olduğu bilgisi tek trade-press kaynağından gelir **[İ]**, tarih birincil tutanakla doğrulanmadı. Türkiye'nin capacity top-up'ı düşük PTF'de büyür; PCM'nin sıkışık saat availability'sine ters yönde tetiklenir.

#### T10. Türk kapasite mekanizması: önce bütçe, sonra iki dağıtım

[Kapasite Mekanizması Yönetmeliği m.5,7–11, 2026-01-01 değişikliği dahil](https://www.mevzuat.gov.tr/MevzuatMetin/yonetmelik/7.5.39153.pdf) **[B]**. İlk %50'nin source ve plant dağıtımı:

$$
KAO_{i,f}=\frac{SMB_{i,f}KG_{i,f}KKO_i}{\sum_jSMB_{j,f}KG_{j,f}KKO_j},\qquad
KÖ_{i,p,f}=KAO_{i,f}B_f^{(1)}KG_{i,p,f}/KG_{i,f}
$$

İkinci %50'nin saatlik hesabı:

$$
KÖ_p^{raw}=KKO_i\sum_hKG_{p,h}\min[SMB_i,\max(TMB_i-PTF_h,0)]\Delta t_h,\quad TMB=SMB+DMB
$$

$SMB,DMB,PTF$ TL/MWh, $KG$ MW, $KKO$ boyutsuz, $B^{(1)},B^{(2)}$ aylık bütçenin yarıları TL. PTF≤DMB'de SMB'nin tamamı, DMB<PTF<TMB'de aradaki fark, PTF≥TMB'de sıfır. $KG$ EAK düşükse EAK'a iner, outage'da sıfır; kısmi aylarda uygun günlerin ortalaması alınır.

İkinci yol toplamı bütçeyi aşarsa önce yerli yakıt: yerli talep $Y\le B^{(2)}$ ise diğer ödemeler $KÖ_d^{raw}(B^{(2)}-Y)/\sum_dKÖ_d^{raw}$; $Y>B^{(2)}$ ise yalnız yerliler $KÖ_y^{raw}B^{(2)}/Y$, diğerleri 0. Bütçe 505 milyon, yerli 300/diğer 400 →diğer scale**0,5125**; yerli 600 →scale**0,841667**, diğer 0.

**Örnekler.** Haziran 2026 TEİAŞ parametreleri SMB420,396, DMB 3.283,50 →TMB**3.703,896**. Temsilî500 MW, KKO0,40; 13 saat DMB altında ve ara 8 saatin $(TMB-PTF)$ toplamı 1.995,938 TL/MWh ise $0,4×500×(13×420,396+1.995,938)=$ **1.492.217,20 TL**. Üç saat TMB üstünde sıfır. Girdilerin tam saatlik PTF dizisi baseline'dadır. İlk yol: gaz 12.000 MW, SMB420,396, KKO0,40; coal 3.000,500,0,55 →gaz payı**%70,9803**; 505 milyon yarım bütçe ve 800 MW gaz ünitesi **23.896.716 TL** alır.

[TEİAŞ Haziran2026 listesi](https://webim.teias.gov.tr/file/218f9d17-2d6b-40ba-b8b5-48b165c3b000?download) önceki araştırmada 17 gaz santrali, **1.009.999.999,97 TL** toplam verdi **[C]**. On santral 70,7 milyon, bütçenin tam%7'siydi; bu gözlemden bir **%7 yasal cap** çıkarılamaz, ilgili karar bulunamadı. [Parameter file](https://webim.teias.gov.tr/file/fef61557-c33a-4928-a6e1-ed9976e15df0?download) girdi değerlerini verir; endeks ağırlıkları ve bütün source KKO kararları okunmadı. Fiyat güncelleme formülü uydurulmadı. Sonuçlar EPTR yerine aylık TEİAŞ listelerinde, `Organizasyon`, `Santral`, `Yakıt Tip`, `Ödenecek Tutar(TL)` alanlarıyla; MW sütunu yoktur. 70,7 milyonun kurulu MW başına gelirini gerçek santral MW'ı olmadan hesaplamak mümkün değildir.


### FTR, virtual ve hedge: fiyatı bilmek ödeme oranını bilmek değildir

Bu bölüm [haklar ve hedge araştırmasını](../research_notes/EPTR%20benzeri%20ABD%20veri%20sistemleri/14-calc-ftr-virtuals-hedging.md), [denetim B'nin düzeltmeleriyle](../research_notes/EPTR%20benzeri%20ABD%20veri%20sistemleri/18-verification-calc-b.md) tamamlar. S21–S24 congestion fonunun muhasebesini açıklamıştı; burada hak nasıl doğar, alınıp satılır ve hangi riski açık bırakır soruları var.

#### H1. FTR obligation ve option

[PJM M06 Rev.35, 2026-09-24, §1.2, §6.1, §8.3](https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf) **[B]**:

$$
TA_h^{obl}=q(C_{sink,h}^{DA}-C_{source,h}^{DA})\Delta t_h,\quad
TA_h^{opt}=q\max(C_{sink,h}^{DA}-C_{source,h}^{DA},0)\Delta t_h
$$

$$
Profit=\sum_hActualCredit_h-qP_{auction}
$$

$q$ MW, $C$ yalnız DA congestion \$/MWh, $P_{auction}$ dönem için \$/MW; actual credit funding'e bağlıdır. Option negatif path spread'inde ödemez; obligation öder. Hak fiziksel teslimat gerektirmez ve kaybı hedge etmez. MISO yalnız obligation; NYISO adı TCC; ISO-NE'nin option hizmeti gerekli yazılım koşuluna bağlıdır. ERCOT CRR total DASPP farkını kullanır: sink eksi source, çarpı miktar ([ERCOT CRR settlement sunumu, Eylül 2026, s. 40](https://www.ercot.com/files/docs/2026/02/23/2026_09_Settlement_CRR.pdf), 2026-12-28'de okundu) **[B]**; sink bir resource node ise ödeme düşürülebilir (s. 38-46). CAISO CRR settlement'ı doğrulanmadı.

50 MW, Aralık 2026 352 peak saat, maliyet 4,20 dolar/MWh, gerçekleşen ortalama congestion spread 6,35: maliyet **73.920**, target **111.760**, full-funding kârı **37.840 dolar**. Bütün pozitif target'ların %95 ödendiği sade senaryoda kâr **32.252**. Negatif target'lar varsa tek bir ortalama funding katsayısı her saate uygulanamaz. Kamu PJM annual auction workbook'u `Cleared MW`, `Obligation MCP`, `Option MCP`, source/sink PNODEID alanlarını verir; gerçek holding'le eşleştirilmelidir. Türkiye'de tek PTF içinde nodal congestion spread yoktur; sınır aşan fiziksel kapasite hakkı aynı ürün değildir.

#### H2. SFT ve contingency: hakların arzı şebekenin kendisi

[M06 §9.1](https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf), [MISO BPM-004 r29, 2026-07-31, Appendix A](https://cdn.misoenergy.org/BPM-004%20FTR%20and%20ARR49548.zip) **[B]**:

$$
D_{l,k}=H_{l,source_k}-H_{l,sink_k},\quad
\sum_{obl}q_kD_{l,k}+\sum_{opt}q_k\max(D_{l,k},0)\le F_l-U_l
$$

Her yön ve contingency için ayrıca sınanır. $H,D$ dimensionless PTDF, $F$ normal rating, $U$ uncompensated parallel flow MW. Option counterflow'u kapasite yaratmış sayılmaz. Hat $c$ outage'ında:

$$
D_{l,k}^{(c)}=D_{l,k}+LODF_{l,c}D_{c,k},\quad LODF_{l,c}=D_{l,c}/(1-D_{c,c})
$$

Bu standart DC algebra'sıdır; islanding yaratan $D_{c,c}=1$ durumunda bu kesir kullanılmaz. Post-contingency rating $F_l^E$ ayrıca girer.

Eş reactance'lı A/B/C üçgeninde C slack; AC faktörleri A için 2/3, B için 1/3. A→C600 ve B→C300 MW hak, AC'de**500 MW** kullanır. A→B150 eklemek**550** yapar; C→A75 obligation eklemek**500**'e döndürür. Aynı counterflow option olsaydı rahatlatma sayılmazdı. BC outage'ında AC faktörleri 1/1 olur; ilk portföy**900 MW**, emergency rating 800 ise fail. Kamu `contingencies-modeled`, `transmission-outages`, `uncompensated-flow`, `Binding Constraints` dosyaları modelin girdisidir. Türkiye'nin NTC/zonlar arası kapasite kontrolü aynı fizik ailesindedir, bir finansal hak portföyü testi değildir.

#### H3. FTR auction duali ve dejenerasyon

[BPM-004 §10.1.3, §4.10.7](https://cdn.misoenergy.org/BPM-004%20FTR%20and%20ARR49548.zip) **[B]**:

$$
\max_x\sum_bp_bx_b-\sum_op_ox_o\quad\text{SFT ve }0\le x\le Q
$$

$$
P_k^{obl}=\sum_l(\mu_l^+-\mu_l^-)D_{l,k},\quad
P_k^{opt}=\sum_l\{\mu_l^+[D_{l,k}]^++\mu_l^-[-D_{l,k}]^+\}
$$

Bid/offer ve fiyatlar dönem başına \$/MW; dual $\mu$ hat kapasitesinin değeridir. Mevcut haklar sabit flow olarak kalır. Önceki araştırmanın beş teklifli örneğinde tek bağlayıcı AC limiti 500, dual**57**; AC fiyatı 38, BC19, AB19, CB−19, AC option 38. Gelir **28.500 dolar**, objective 29.300. Ancak awards tek değildir: AC obligation 650/BC0 ile AC400/BC500 aynı sonucu verir. Fiyat ve objective eşleşmesi tek bir cleared-MW portföyünün doğru olduğunu kanıtlamaz. İkinci kısıtta $D=-1/3$, dual 30 eklenirse obligation 38−10=**28**, option**38** kalır.

Önceki canlı kontrolde PJM round 4'ün 134.067 obligation satırı nodal sink−source fiyat farkına,5.296 option satırı option≥obligation koşuluna uydu **[C]**. Fakat round 4 dual×limit toplamı ile auction geliri, mevcut pozisyonlar ve round payları dikkate alınarak tam uzlaştırılamadı; teorik küçük örnek bu açığı kapatmaz. 2026/27 geliri 3.755,8 milyon dolar, 2025/26 geliri 1.895,3 milyon dolardır, artış **%98,1639** ([IMM Q2 2026 §13, Table 13-47](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf)). 2026-12-28 düzeltmesi: burada önce raporun yalnız özetinde geçen 1.875,3 kullanılmış ve %100,2773 bulunmuştu; izleme biriminin %98,2'si doğrudur. Türkiye'de PTF clearing ile ortak nokta optimizasyon; burada ürün MWh değil path hakkıdır.

#### H4. ARR allocation, self-schedule ve funding

[M06 §2.2, §4.2–4.5](https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf), [M28 §17.1](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf) **[B]**. Network peak $N$ MW için Stage 1A≤0,6N; 1B≤N−1A; Stage 2'nin iki round'unda kalan peak'in yarısı. Stage 1A'nın korunmasına ilişkin istisnalar vardır; aşağıdaki proration her aşamaya körlemesine uygulanmaz:

$$
a_i=F\frac{R_i}{\sum_jR_j}\frac1{e_i},\quad
TA_i^{ARR}=\sum_{round=1}^R(q_i/R)(P_{sink,round}-P_{source,round})
$$

$R_i$ requested MW, $e_i$ binding hat üzerindeki etki.50 MW hat; iki 200 MW request,0,50/0,25 etkiler →PJM awards**50/100 MW**. MISO'nun weighted least-squares reduction'ı $\min(r_1^2+r_2^2)/200$, $0,5r_1+0,25r_2\ge100$ →reductions 160/80, awards**40/120**. Aynı physical feasible set, farklı allocation adaleti.

PJM100 MW ARR'nin Western Hub→DOM dört annual round spread'i 101.123,40/101.616,00/98.782,99/101.775,77 dolar/MW; her birine 25 MW →**10.082.454 dolar** target. Self-scheduled FTR her round'da%25 satın alınarak aynı maliyete gelir; ARR target ile FTR cost eşitliği, funding açığını ortadan kaldırmaz. MISO conversion fiyatı:

$$
P=\frac{\sum_jP_jX_j+(X-\sum_jX_j)(\sum_jP_j/3)}X
$$

$X$ toplam ARR, $X_j$ round'da dönüştürülen MW. Exhibit toplamı 300.000 dolar/150 MW=**2.000 dolar/MW**.

Pozitif ARR target funding'i $\kappa=\min[1,(A-\sum_{TA<0}TA)/\sum_{TA>0}TA]$; negatifler tam tahsil edilir. +100, +80, −30 target ve 120 revenue →$\kappa=5/6$, krediler**83,333/66,667/−30**. FTR için S21'in $A_h=CR_h^{DA}+JOA_h^{DA}-\sum TA_h^-$ havuzu kullanılır; **yalnız DA JOA**, RT JOA balancing congestion'a gider.24.000 revenue, pozitif 24.000+10.000, negatif−4.000 →oran 28.000/34.000; krediler**19.764,71/8.235,29/−4.000**, açık 6.000. Ay içinde 4.500 ek fon →1.500 sonraki aşamaya kalır. MISO guarantee/uplift, ISO-NE monthly/year-end ve NYISO transmission-owner residual'ı aynı PJM waterfall'ı değildir. S21 bunları ayırır. Kamu ARR credits workbook'u hedefleri ve zonal toplamı verir; Türkiye'de buna karşılık gelen ARR yoktur.

#### H5. FTR ve virtual collateral: bedel ile teminat ayrı

[PJM Attachment Q §VI, effective2026-03-10](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oatt.pdf) **[B]**:

$$
CR^{FTR}=\max\{\max(IM-ARR-MTA,0{,}10MWh)-RG,0\}
$$

$IM$99% historical-simulation risk initial margin, $ARR$ ilgili credits, $MTA$ mark-to-auction, $RG$ ödenmemiş realized gain/loss; dolar.0,10 dolar/MWh volume floor. Balance-of-year obligation portföyünde%20 straight sum+%80 weighted root-sum-square, long-term'de straight sum; basit scalar IM bir Va R modelini yeniden üretmez. Option için $IM^{opt}=\sum(cost-HV)$; $HV=(0,5V_1+0,3V_2+0,2V_3)(1\pm0,10)$, counterflow yukarı, prevailing aşağı düzeltme.

IM1,3 m, ARR0,2 m, MTA−0,15 m, volume 2 m MWh, RG50.000 →**1.200.000 dolar collateral**. Option cost 20.000, yıllık 18/22/26 bin →HV20.800×0,9=18.720, contribution**1.280**. Bu teminatın tamamı gider değildir, finansman maliyeti giderdir.

Virtual için:

$$
VCE=\sum\max(Q^{bid},Q^{offer})NRP+\sum|Q^{bid,clr}-Q^{offer,clr}|NRP+E^{UTC}
$$

$$
E^{UTC}=\sum Q^{bid}(b-RP)+\sum\max[0,Q^{clr}(c-RP)]
$$

$NRP$ aynı iki aylık prior-year DA−RT farkının 97. yüzdeliği, $RP$ UTC historical spread reference; miktarlar MWh. UTC'nin negatif hourly contribution proviso'sunun ilk terime de uzanıp uzanmadığı metinde açık kalmıştı; örnek bütün terimler pozitif seçilmiştir.50 MW INC/30DEC×24 saat ve NRP38 →45.600 bid+18.240 prior-clear.100 MW UTC×24, bid 20/RP−3 →55.200; clear 13,5/RP1,5 →28.800; toplam**147.840 dolar**. NYISO load group credit support $CS=(1/3)P97_{1yr}+(2/3)P97_{5yr}$; 36/45→42,200 MW×16×42=**134.400 dolar** ([MST§26.4.2.6](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf),2026-10-21 **[B]**). Katılımcı exposure kamuya açık değildir. Türk GÖP/VEP teminatı benzer kredi riskini taşır, fakat bu spread yüzdelikleriyle aynı hesap değildir.

#### H6. INC, DEC ve UTC: gross spread'ten sonra uplift

[PJM OA Schedule1 §1.10.1A](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oa.pdf), [M28 §3.8,§5.3,§8.2,§9.2](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf) **[B]**:

$$
\Pi^{INC}=q(P^{DA}-\bar P^{RT})-qu^{INC},\quad
\Pi^{DEC}=q(\bar P^{RT}-P^{DA})-qu^{DEC}
$$

$$
\Pi^{UTC}=q[(P_{sink}^{RT}-P_{source}^{RT})-(P_{sink}^{DA}-P_{source}^{DA})]-qu^{UTC}
$$

$q$ saatlik MWh; PJM RT close twelve 5-minute LMP ortalaması. UTC clearance'ı total LMP spread'ine karşı −50/+50 dolar bid bandıyla yapılır; **congestion artı loss** farkı taşır. Enerji bileşeni eşit miktarlı iki uçta iptal olur. MISO virtual'ı CPNode'da hourly RT ex-post ile kapatır; spread ürünü aynı değildir. ERCOT PTP ekonomik olarak benzer ama protokol ayrıntısı okunmadı.

East INC50 MWh, DA62,40, RT ortalaması 55,091667 →gross**365,4167**. H1 2026 günlük oranların basit ortalamaları: RTO deviation 1,288+East 0,958+LOC0,875+canceled 0=3,121 →**209,3667 dolar**. DEC aynı yerde**−521,4667**. Bunlar her işlem gününün kesin fee'si değildir, oranlar gün gün belirlenir. Ortalaması 0,002 olan dispatch-differential LOC'yi virtual ödemez: M28 §5.3.6 onu real-time yük ve ihracata yazar **[B]**. Rate ve idari fee belirsizliği risk modelinde kalmalı.

UTC100 MWh; DA source 31,20/sink 44,70, RT30,10/50,90 →spread 13,50'den 20,80'e, gross 730. UTC rate 0+1,288+0,958=2,246 →**505,40 dolar**. İki ayrı INC+DEC gibi aynı uplift'ten ücretlenmez. Pool dağıtımı $Charge_p=C_{pool}Volume_p/\sum Volume$; volume aynı lokasyondaki netleme ve withdrawal/injection kurallarıyla bulunur. Kamu LMP feed'leri açık fiyatı verir; cleared trade ve daily statement olmadan net kâr yeniden üretilemez. Türkiye'de GÖP–GİP spread'i iki forward piyasa arasındadır; virtual'ın dispatch fiyatıyla otomatik kapanışı yoktur.

#### H7. FTR forfeiture: kendi virtual'ınla büyüttüğün kredi

[OA Schedule1 §5.2.1(b)–(c)](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oa.pdf), [M06 §8.6](https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf) **[B]**. Portföyün binding constraint üzerindeki virtual etkisi $\max(0{,}1\,MW,\;0{,}10F_l)$ eşiğini aşıyor ve DA path spread RT'den yüksekse, attributable congestion kredisinin, hourly FTR maliyeti üstündeki kârla sınırlı kısmı geri alınır:

$$
Forfeit=q\max\left[0,\min\left(\sum_{l\in trigger}|\mu_lD_{l,FTR}|,TA/q-P/H\right)\right]
$$

$P$ dönem \$/MW, $H$ saat, $TA/q$ bir saat için \$/MW. Bu metnin küçük örneğe indirgenmiş okumasıdır; portfolio trigger ve bütün istisnalar önemlidir. Hat 100 MW→eşik 10; virtual etkisi 14; DA22, RT6; dual 80 vedfax 0,25→20; maliyet 5, kâr 17.50 MW×min(20,17)=**850 dolar**. Forfeiture bir özel billing satırıdır, kamu monitor toplamı unit sonucu vermez. Türkiye'de otomatik FTR kredisi bulunmadığından doğrudan formül karşılığı yoktur.

#### H8. Basis, spark, dark ve heat rate

$$
Basis_{n,H}=P_n-P_H=(C_n-C_H)+(L_n-L_H),\quad P_H=\sum_iw_iP_i,\ \sum_iw_i=1
$$

Hub'dan forward alıp node'da DA tüketen ve tam MW hub→node FTR tutan yükün maliyeti $F+Basis-(C_n-C_H)+P_{FTR}/H=F+(L_n-L_H)+P_{FTR}/H$. RT sapması ve underfunding ayrıca kalır. [M06§6.1](https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf) ve [BPM-004§4.3](https://cdn.misoenergy.org/BPM-004%20FTR%20and%20ARR49548.zip) **[B]**.2026-10-30 HE18 ISO-NE hub 40,35/node 38,45; congestion ikisinde 0,01; losses 0,37/−1,53 →basis**−1,90**, FTR**0**. MISO aynı saat hub 77,34/node 109,48: basis**32,14**=35,93 congestion−3,79 loss. Forward 60 ile unhedged 92,14, full FTR sonrası**56,21**, FTR maliyeti hariç. Bunlar önceki araştırmada okunan fiyat satırlarıdır **[C]**.

[EIA spark tanımı](https://www.eia.gov/todayinenergy/detail.php?id=9911) **[B]**, genişletilmiş model:

$$
SS=P-HR(G+B_g)-V-HR\,e_gA,\quad
DS=P-HR_c(p_c/h_c)-V_c-HR_c e_cA
$$

$$
IHR=P/G,\quad IHR^{net}=(P-V)/(G+B_g),\quad\eta=3{,}412/HR
$$

$HR$ MMBtu/MWh; gaz/basis\$/MMBtu, VOM\$/MWh; coal$p_c$\$/short-ton, heat content$h_c$MMBtu/short-ton. Emisyon$e$ ile allowance$A$ **aynı ton türünde** olmalıdır. P64,89, G3,10, B0,45, HR 7, V3 →gross 43,19, delivered 40,04, net**37,04**. Temsilî RGGI22\$/short-ton ve doğal gaz 0,0583 short-ton/MMBtu ile carbon 8,9782, net**28,0618**.0,053 metric-ton'u RGGI short-ton fiyatıyla çarpmak hatalıydı. Coal 52/22, HR 10,5, V4,5 →**35,5718** carbon öncesi. IHR20,9323, net 17,4338, verim**%48,743**. Türkiye'de aynı yakıt marjı hesabı PTF ve uygun gaz fiyatıyla yapılır; nodal basis eklenmez. Kamu power ICE/EIA wholesale dosyası, yakıt EIA serileri; plant heat rate için EIA 923/860, temsili bir benchmark gerçek ünitenin marjı değildir.

#### H9. Tolling intrinsic ve commitment

Özel tolling sözleşmesinin ekonomik modeli; **tarife formülü değildir**. $K$MW, block saatleri$H_b$, forward$F_b$\$/MWh, delivered gas$F_g$\$/MMBtu, fee$f$\$/kW-month:

$$
V^I=K\sum_bH_b\max(F_b-HR F_g-V,0),\quad Profit=V^I-1.000Kf
$$

500 MW,352 peak/392 off,68/42 power, gas 3,55, HR 7, V3 →spreads 40,15/14,15 →**9.839.800 dolar**. Fee 9 →4,5 m ödeme, **5.339.800** kalan. Availability, AS ve capacity haklarının kimde olduğu sözleşmeye bağlıdır.

Gerçek dispatch için F1'in unit-commitment kısıtlarıyla:

$$
\max\sum_t[(P_t-HR G-V)p_t\Delta t-NL\,u_t\Delta t-SU\,v_t],\quad P^{min}u_t\le p_t\le P^{max}u_t
$$

Start bağlantısı ve minimum up-time ayrıca gerekir. Araştırmada MISO INDIANA. HUB2026-10-30 fiyatlarıyla 500 MW, Pmin 200, gas 5,10, HR 7, V3, NL450/saat, SU18.000, min-up 4 saat MILP'si: HE7–21 açık, midday 200 MW; margin 13.890−9.052+45.215−6.750−18.000=**25.303 dolar**. Friction'sız 59.105 veya yalnız evening 24.515 aynı model değildir. Ramp/fuel/outage dışarıda kaldı. Bu örneğin orijinal solver'ı denetimde dynamic programming ile kontrol edilmişti; kurtarma kontrolü ayrıca aynı fiyat dizisini yeniden çözer. Kamu fiyatlar var, gerçek plant parametreleri özel. Türkiye'de KGÜP planlamasının aynı ekonomik problemi vardır; imbalance/KÜPST ek recourse maliyetidir.

#### H10. Spread option ve elektrik opsiyonu

Kirk yaklaşımı, $F_1$power,$F_2=HRF_g$ fuel cost,$K$VOM, hepsi\$/MWh:

$$
a=F_2/(F_2+K),\quad\sigma^2=\sigma_1^2-2\rho\sigma_1\sigma_2a+(\sigma_2a)^2
$$

$$
d_1=\frac{\ln[F_1/(F_2+K)]+\sigma^2T/2}{\sigma\sqrt T},\quad d_2=d_1-\sigma\sqrt T,\quad
C=e^{-rT}[F_1N(d_1)-(F_2+K)N(d_2)]
$$

$T$yıl,$r$ yıllık continuous rate,$\sigma$ annual vol,$\rho$correlation.34 power, gas 3,90, HR 7, K3, vol 0,60/0,50, rho 0,60, T0,5, r 0,04 →**6,3696 dolar/MWh**. İskontolu intrinsic$e^{-0,02}×3,70=3,6267$; extrinsic **2,7429 PV**, undiscounted**2,7983**.6,37'den 3,70 çıkarıp sonucu “undiscounted” demek tutarsızdır. Kirk/Margrabe orijinal makaleleri araştırmada açılmadı **[İ]**; model simülasyonla denetlendi, market quote değildir.

Black 76 European future option için aynı$d_1,d_2$ bu kez$\ln(F/K)$ ile; $c=e^{-rT}[FN(d_1)-KN(d_2)]$, $p=c-e^{-rT}(F-K)$. F68, K75, vol 45%, T0,5, r 4% →call**5,8414**, put**12,7028 dolar/MWh**.352 MWh lot call**2.056,17 dolar**. [ICE PMI option](https://www.ice.com/products/6590526) **[B]** American ve futures'a exercise olur; bu European yaklaşım tam American valuation değildir. [ICE average-price option](https://www.ice.com/products/65898926) **[B]** delivery-month average'a European cash payoff verir. İkisi aynı risk değildir.

Average-price modelinde $A=n^{-1}\sum S_{t_i}$, $E[A^2]=F^2n^{-2}\sum_{i,j}e^{\sigma_d^2\min(t_i,t_j)}$, $\sigma_A^2=\ln(E[A^2]/F^2)/t_n$. Bu lognormal moment-matching yaklaşımıdır.22 fixing, flat F68, K75, günlük fixing'lerin yıllıklandırılmış volatility'si %60,0,5 yıldan başlayan 30 günlük averaging ile yaklaşık**8,92 dolar/MWh**; gerçek implied vol değildir. Negatif elektrik fiyatlarını lognormal varsayım doğrudan modelleyemez. Türkiye'de güncel listed elektrik option durumu araştırmada doğrulanmadı; 2018 VİOP belgesinin options saymaması 2026'da yokluğunu tek başına kanıtlamaz.

#### H11. Saat bloğu ve futures settlement

[ICE PMI](https://www.ice.com/products/6590369), [OPJ](https://www.ice.com/products/6590424) **[B,2026-11-01 okuması]**. PJM peak, NERC tatili olmayan weekdays HE08–23 EPT; ERCOT North HE07–22 CPT; MISO FTR HE07–22 **sabit EST**. NERC holiday takvimi ve saat dilimi ürünün parçasıdır:

$$
H^{peak}=16N^{eligibleWeekdays},\quad H^{total}=24D+\Delta DST,\quad H^{off}=H^{total}-H^{peak}
$$

Kasım 2026 **320/401/721**; Aralık 2026 **352/392/744**; Mart 2027 **368/375/743** peak/off/total saat. Aralık 68/42 forward ile hour-weighted ATC$(352×68+392×42)/744=$ **54,3011 dolar/MWh**. Günlük off-peak fiyatların eşit günlük ortalaması, saatlerin eşit ortalamasıyla aynı değildir. OPJ specification'ının eşit-gün okuması araştırmacı yorumudur; gerçek ICE settlement örneğiyle doğrulanmadı.22 weekday 30 dolar ve 9 holiday/weekend 36 →day-average**31,7419**, hour-average**33,3061**,392 MWh lot'ta fark**613,16 dolar**. Bu açık yorum kesin settle kuralı gibi kullanılmamalı.

$$
Profit=N_{lots}c_{MW}H_{block}(FSP-F_{trade})
$$

ICE PMI1 MW lot, Aralık 352 MWh; 10 lot 66,25'ten 71,40'a →**18.128 dolar**. Bu cash future fiziksel enerji yaratmaz. CME L1'nin 5 MW/80 MWh-per-peak-day ayrıntısı yalnız arama özetinden **[İ]**; kontrat rulebook'u 403 verdi. Ürün size'ını 1 MW ile ezberlemek yerine exact contract specification gerekir. Kamu ISO fixing fiyatını sağlar; forward settlement strip, open interest ve implied vol çoğunlukla ticari erişimdir.

#### H12. PPA: aynı strike, üç farklı gelir

Özel sözleşme modelleri [ENGIE/UH açıklaması](https://uh.edu/energy/_docs/andrepont-jordan-renewables-presentation-r1.pdf) ve [Norton Rose Fulbright VPPA analizi](https://www.projectfinance.law/publications/2020/june/corporate-vppas-risks-and-sensitivities) **[İ]**; evrensel tarife değildir. $q_t$ gerçekleşen MWh,$K$\$/MWh,$P^n,P^H$node/hub:

$$
R^{busbar}_{dev}=\sum q_tK,\quad CFD_{dev\to buyer}=\sum q_t(P_t^H-K),\quad
R^{hub}_{dev}=\sum q_tP_t^n-CFD=\sum q_tK+\sum q_t(P_t^n-P_t^H)
$$

CFD pozitifse developer öder. Strike aynı olsa bile basis developer'da kalır; RECs, curtailment, floors ve settlement index sözleşmede ayrıca tanımlanır. Floating floor varsa$P^H$yerine$\max(P^H,floor)$ girer.

Altı saat q 20/70/90/70/20/0; hub 32/22/14/20/48/70; node 30/14/−6/8/44/70; K28.270 MWh, hub revenue 5.800, node 2.480. Busbar developer**7.560**, node-valued buyer−5.080. Hub VPPA CFD**−1.760**, developer**4.240**, yani**15,7037 dolar/MWh**. Hub üçüncü saatte−10'a inerse CFD−3.920; zero floor−3.020, developer 900 dolar daha az alır.

$$
Capture=\sum q_tP_t/\sum q_t,\quad CaptureRate=Capture/\bar P^{ATC},\quad
CFD^{fixedShape}=\sum\hat q_t(P_t^H-K)
$$

Hub capture 21,4815, ATC34,3333 →**%62,5675**, shape−12,8519. Aynı 270 MWh'ı altı saate 45 MW flat hedge etmek CFD**+1.710**, developer**770 dolar** bırakır. Expected-shape hedge sabitken output%40 azalırsa node revenue 1.488, CFD−1.760 →**3.248 dolar/162 MWh**; fiyatlar da değişirse bu iyi sonuç tersine dönebilir. Bilateral/PPA fiyatları özel, capture için kamu node/hub LMP yeterlidir ama gerçek generation ve contract shape ayrıca gerekir. Türkiye'de shape ve volume riski vardır; tek PTF node-hub basis terimini kaldırır.

#### T11. VİOP, VEP, bilateral ve gömülü opsiyonlar

[Borsa İstanbul Mayıs2018 sözleşme belgesi](https://www.borsaistanbul.com/files/VIOP_Enerji_Emtia_Sozlesmeleri.pdf) **[B, eski]** için monthly cash future:

$$
FSP=H^{-1}\sum_hKPTF_h,\quad Size=0{,}1H\ MWh,\quad Profit=N0{,}1H(FSP-F_0)
$$

Haziran 720 saat:bir kontrat 157→160 =**216 TL**. Aralık 744 saat 100 kontrat 3.000→3.200 =**1.488.000 TL**. Güncel size ve ürün durumu 2018 belgesine dayanılarak operasyonel kabul edilmemelidir.

[EPİAŞ VEP contract summary](https://www.epias.com.tr/wp-content/uploads/2022/05/Aylik-Baz-Yuk-Elektrik-Kontrat-Ozet-Bilgiler.docx) **[B,2022 yüklemesi]**:1 lot 0,1 MW, fiziksel teslimat; $Payment=qH P^{match}$ ve$VEPM$enerji imbalance miktarına girer.100 lot=10 MW, Aralık 3.000 →**22.320.000 TL**. Bir saatte 8 MWh tüketim,10 MWh VEP alış ve başka kalem yoksa 2 MWh long imbalance; T4'ün deficit örneğindeki 2.910 fiyatıyla 5.820 TL alır, PTF'ye göre**180 TL** düşük. ABD cash future'ı bu fiziksel imbalance yaratmaz.

Bilateral 100 MWh×3.150, gerçek 88, short 12×3.604 →**271.752 TL**, KÜPST hariç. GÖP'te açıp imbalance'a bırakılan pozisyonun sonucu $q(PEDF-PTF)$ veya$q(PTF-NEDF)$; **PEDF/NEDF bütün T4 dallarıyla**. Deficit 3.000/3.400 →long−90, short−604 TL/MWh; surplus 3.000/2.500 →long−650, short−90. Ceiling dalında $4.500×1,05×1,06=$**5.008,50**; sadece$\max(PTF,SMF)(1+k)$ yazmak bu dalı kaybeder. GÖP'te 20 MWh 3.000 alıp GİP3.120 satmak ise**2.400 TL**; bu virtual değil fiziksel yükümlülüğü kapatan forward trade'dir.

Kapasite ikinci-yol top-up'ı T10'dan, bütçe kırpmasından önce:

$$
KÖ_h=KKO\,KG[(TMB-PTF_h)^+-(DMB-PTF_h)^+]\Delta t
$$

Yani iki put farkı. SMB900, DMB 2.800, TMB 3.700, KKO=1 ve 1 MW:PTF1.000/2.800/3.200/3.700/4.200 için ödeme**900/900/500/0/0 TL/saat**. Gerçek output'un market margin'i bununla ancak aynı miktar ve maliyet varsayımında toplanabilir; bütçe ve KKO etkisi atlanamaz.

YEKDEM'de $YEKBED_i=\sum_tq_{i,t}y_{i,t}(YEKF_{i,t}-j_{i,t}PTF_t)$. $y=j=1$ özel halinde market revenue ile toplam$\sum qYEKF$; node-settled as-generated Cf D şeklidir, bütün katılımcılar için sabit-price garanti değildir.400.000 MWh wind, YEKF2.600, PTF2.500 →**+40 m TL**; 200.000 solar, YEKF2.300 →**−40 m TL**. Public$ren-* $kalemleri ile aylık unit cost hesabı T12'de ayrılır. ABD corporate VPPA'sında CFD developer ödeme yönüyle tanımlanmıştı; YEKBED plant alacağı yönünde, işaretleri aynen kopyalanamaz.


### Tarife, vergi kredisi ve çevresel maliyet: LMP faturanın yalnız bir girdisi

Bu bölüm [tarife ve teşvik araştırmasına](../research_notes/EPTR%20benzeri%20ABD%20veri%20sistemleri/15-calc-utility-retail-policy.md) ve [denetim B'ye](../research_notes/EPTR%20benzeri%20ABD%20veri%20sistemleri/18-verification-calc-b.md) dayanır. Utility bazlı bir tarife, bütün ABD için fiyat değildir. Örneklerdeki tariff vintage, customer class, eski hizmet bölgesi ve billing determinant sonuçla birlikte tutuldu.

#### U1. Rate base, WACC ve revenue requirement

Cost-of-service utility'nin yıllık tahsil edebileceği gelir:

$$
RR=OM+Dep+T_{other}+T_{income}+R\,RB-RevenueCredits
$$

$$
RB=GrossPlant-AccumDep-ADIT+CWC+Materials+Prepayments+AllowedCWIP
$$

$$
R=w_dk_d+w_pk_p+w_ek_e,\quad
T=1-\frac{(1-SIT)(1-FIT)}{1-SIT\,FIT\,p}(1-TEP)
$$

$$
CIT=\frac{T}{1-T}(1-w_dk_d/R),\quad T_{income}=CIT\,R\,RB
$$

$RB$ dolar rate base, $RR,OM,Dep,T_{other},T_{income}$ dolar/yıl; $T$ boyutsuz efektif vergi oranı; capital weights $w$ boyutsuz, rates $k$ yıllık. ADIT deferred income-tax balance, faizsiz finansman olduğu için çıkar; CWC working capital. $FIT,SIT$ federal/state vergi oranı, $p$ federal verginin state açısından indirilebilen payı, $TEP$ tax-exempt ownership. Tercihli hisse ve diğer özel tax uygulamaları olmayan örnekte son terim $RBw_ek_eT/(1-T)$'ye iner; bu sadeleştirme her sermaye yapısına genellenmez.

[Transource West Virginia, PJM H-26 2027 formula template, lines1–35](https://www.pjm.com/-/media/DotCom/markets-ops/trans-service/jan-to-dec/2027/twv/attachment-b-2027-ptrr-template-pdf.pdf) **[B]**, örneğin şirketine özgü formüldür.13-month average balance gibi zaman kuralları gerekir. Gerçek filing: gross requirement 9.131.632, true-up−828.011 →**8.303.621 dolar**. Yuvarlatılmış debt rate 2,95% ile return'ı yeniden hesaplamak filing'den 159 dolar ayrılır; kaynak sakladığı hassasiyetle bire bir eşit sanılmadı.

**Temsilî utility, milyon dolar.** Gross plant 13.000, accumulated depreciation 4.500, ADIT 1.250, CWC 77,5, materials 200, prepay 30 →RB**7.557,5**. Debt%47×%5, equity%53×%9,8 →R**%7,544**. FIT 21%, SIT 6,5%, p=TEP=0 →T**%26,135**; return 570,1378, income-tax allowance 138,8877. Non-fuel O&M 620 ve fuel 900, yani formüldeki toplam OM 1.520; Dep 416, other tax 130, credits 40 →RR**2.735,0255 milyon**. 24.000 GWh satışta **11,3960¢/kWh**. Form 1 ve populated tariff workbook girdileri yayımlar; onaylanmış ROE tek başına faturayı vermez. Türkiye'nin revenue cap'iyle benzer maliyet kurtarımı amacı vardır; aynı tax gross-up ve company capital structure formülü doğrulanmadı.

#### U2. Formula rate, true-up ve AFUDC

H-26'nın kendi şablonunda:

$$
ATRR_{net}=GrossRR-RevenueCredits+PriorPeriodAdj+TrueUp,\quad
ATRR_{zonal}=ATRR_{net}-RR_{Schedule12}+Incentives
$$

$$
r^{year}_{PTP}=ATRR_{zonal}/NSPL,\quad
r^{month}=r^{year}/12,\quad r^{week}=r^{year}/52,\quad
r^{day,peak}=r^{year}/260,\quad r^{hour,peak}=r^{year}/4.160
$$

Off-peak day/hour bölenleri 365/8.760. Bu şablondaki NSPL ile başka utility'nin 12CP divisor'u karıştırılamaz. Gerçek H-26'da 8.303.621 doların tamamı Schedule 12'ye ayrılmıştı; zonal ATRR ve bu PTP satırı **0**. Bu, şirketin hiç revenue almadığı anlamına gelmez.

True-up'ın faizini “iki yıllık sabit%8” diye varsaymak yerine [18CFR35.19a(a)(2)(iii)](https://www.law.cornell.edu/cfr/text/18/35.19a) **[B]**:

$$
r_q=\tfrac13(Prime_{m-4}+Prime_{m-3}+Prime_{m-2}),\quad B_{q+1}=B_q(1+r_q/4)
$$

Quarter'ın ilk ayına göre önceki 4.,3.,2. aylardaki prime ortalaması; quarterly compounding. Denetimin FRED girdileriyle Q42026 **%6,75**.4 milyon under-recovery iki yıl boyunca aynı oran varsayılırsa $4(1+0,0675/4)^8=$ **4,57299 milyon**. Gerçekte her quarter kendi oranı; H-26 Attachment 3'ün bütün timing'i okunmadığından bu tam filed true-up replikası değildir.

İnşaat sırasında AFUDC [18CFRPart101 Electric Plant Instruction3(17)](https://www.law.cornell.edu/cfr/text/18/part-101) **[B]**:

$$
A_i=sS/W+d\frac D{D+P+C}(1-S/W),\quad
A_e=(1-S/W)\left[p\frac P{D+P+C}+c\frac C{D+P+C}\right]
$$

$S,D,P,C$ short-term debt, long-term debt, preferred, common equity dollar balances;$s,d,p,c$ rates;$W$average CWIP. S200, W1.000, D3.552, C4.006, P0 milyon; s=d 5%, c 9,8% →borrowed**%2,87986**, equity**%4,15547**, toplam**%7,03527**; capitalized **70,3527 milyon/yıl**. CWIP rate base'de current return alıyorsa aynı maliyeti AFUDC ile iki kere tahsil etmemek gerekir. Form 1 construction schedules ve tariff template yayımlanır. Türk GDDK estimate/correction mantığına benzer; current-return/AFUDC ayrıntısının yerel karşılığı araştırmada açılmadı.

#### U3. Gelir ihtiyacından class ve kWh fiyatına

[RAP Electricity Regulation in the US, chapter8](https://www.raponline.org/wp-content/uploads/2023/09/rap-lazar-electricity-regulation-US-june-2016.pdf) **[B,2016 yöntem kaynağı]**. Allocation standart bir fizik yasası değil, rate-case kararıdır:

$$
RR_c=\sum_fRR_fa_{f,c},\quad CC_c=RR_{customer}a_{customer,c}/(12N_c),\quad
p_c=(RR_c-12N_cCC_c)/E_c
$$

$f$energy/demand/customer fonksiyonları,$a$class payı,$N$müşteri sayısı,$E$kWh/yıl,$CC$\$/ay,$p$\$/kWh. Temsilî energy 960, demand 1.565, customer 210 milyon; residential payları%38/%48/%75 →**1.273,50 m**.1.050.000 müşteri ve 9.120 GWh ile fixed**12,50 dolar/ay**, volumetric**12,23684¢/kWh**; 1.000 kWh fatura**134,8684 dolar**. Bu U1'in yuvarlanmış toplamının dağıtımıdır; varsayımsal paylar gerçek tarifeye dönüşmez. Kamu cost-of-service filing ve EIA 861 revenue/sales değerlerini verir. Türkiye ulusal abone gruplarıyla benzer rate-design sorunu taşır, fakat burada aynı allocation tabanı doğrulanmadı.

#### U4. NITS, 1CP ve transmission cost allocation

[PJM M27 Rev.103,2025-07-23,§5.2–5.3](https://www.pjm.com/-/media/DotCom/documents/manuals/m27.pdf), [M19Rev.39,2026-06-30](https://www.pjm.com/-/media/DotCom/documents/manuals/m19.pdf) **[B]**:

$$
r_z=ATRR_z/NSPL_z,\quad DailyCharge_i=PLC_i^N r_z/days_y,\quad
Scaling_d=NSPL^{allocated}/\sum_iUpload_{i,d}
$$

NSPL/PLC MW, annual rate\$/MW-yıl. Network PLC önceki 12 ayın October 31'e kadarki zonal **1CP** katkısından gelir; capacity'nin 5CP ticket'ı değildir. AEP bölgesinin 2026 oranı [138.848,55 \$/MW-yıl](https://www.pjm.com/-/media/DotCom/markets-ops/settlements/network-integration-trans-service-january-2026.pdf) **[B]** ile 500 MW → **69.424.275 dolar/yıl**, 365 günde 190.203,49 dolar/gün. 2026-12-28'de düzeltildi: önceki 60.050,97 yalnız AEP'nin işletme şirketlerini kapsıyordu, bölgedeki öteki iletim sahipleri eksikti. FE South filing'de 150.009.602/8.937,6=**16.784,10NITS**; aynı revenue/7.677=**19.540,13PTP**. Divisor değişir; bütün PTP'yi otomatik 12CP veya NITS ile aynı kabul etmek hatalıdır. ISO-NE [OATTII.21](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_2/oatt/sect_ii.pdf) monthly coincident network peak kullanır **[B]**; bütün ISO'lar için tek denominator yoktur.

Yeni upgrade'ın regional cost share'i için [M14BRev.59,2026-04-22,AttachmentA](https://www.pjm.com/-/media/DotCom/documents/manuals/m14b.pdf) **[B]**:

$$
U_z=DFAX_zPeak_z,\quad |DFAX_z|<0{,}01\Rightarrow DFAX_z=0,\quad
S_z^{DFAX}=w_{sign(U_z)}|U_z|/\sum_{same\ sign}|U|
$$

İlgili ≥5 milyon dolarlık regional/necessary-lower-voltage projede $S_z=0,5LRS_z+0,5S_z^{DFAX}$; diğer lower-voltage≥5 m DFAX, altında host%100. $w$8.760 saatlik üretim-maliyet run'ından direction weight; bu case classification atlanamaz.130 m/yıl maliyet, A/B/C/D peak 20/15/10/5 GW, DFAX0,12/0,05/−0,08/0,004; direction%70/%30 →DFAX%53,333/%16,667/%30/0, load payı%40/%30/%20/%10. Final**%46,667/%23,333/%25/%5** →**60,6667/30,3333/32,5/6,5 m dolar/yıl**. Türkiye'de tek iletim tarife hattının bu beneficiary-DFAX formülüyle dağıldığı doğrulanmadı. MISO Schedule 26, SPP Highway/Byway, NYISO TSC/NTAC ve CAISO TAC exact formülleri kaynak açığıdır.

#### U5. ERCOT 4CP, TCRF ve 12CP

[16TAC25.192](https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-192), [25.193](https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-193) **[B]**:

$$
4CP=\tfrac14\sum_{m=Jun}^{Sep}D_m,\quad r_{TSP}=TCOS_{TSP}/4CP_{ERCOT},\quad C_{DSP,m}=\sum_{TSP}(r_{TSP}/12)4CP_{DSP,priorYear}
$$

$D_m$kW, bütün sistemin ilgili summer peak aralığındaki yük; wholesale storage load istisnası vardır. Annual TCOS\$/yıl→r\$/kW-yıl. Retail TCRF'de class'a aktarım:

$$
TCRF_c=\frac{0{,}5[\sum_iNWTR_iNL_i-\sum_iBWTR_iNL_i]ALLOC_c+ADJ}{BD_c}
$$

$$
ADJ=\sum_{p=1}^{6}[EXP_p-(REV_p-ADJP1_p-ADJP2_p)]
$$

$NWTR/BWTR$new/base annual wholesale rates,$NL$4CPkW,$ALLOC$class payı,$BD$6 aylık kWh/kW determinant; 0,5 annual'dan 6 aya geçiş.$ADJP1/2$önceki düzeltmelerin dönem payları. Temsilî1.160 m−300 m, ALLOC0,47309, ADJ2 m, BD12 bnkWh →**0,0171191 dolar/kWh**. Filed 0,017194'e yakın seçilmiş girdiler, gerçek rider replikası değildir.

[AEP Texas2026-09-29 tariff](https://www.aeptexas.com/lib/docs/ratesandtariffs/Texas/AEP_TEXAS_TARIFF_Eff_Sept_29_2026_RAR_ITR.pdf) transmission-service rate 5,956038\$/kW-month **[B]**.45.000 kW→**3.216.260,52 dolar/yıl**; dört summer interval'da 5.000'e inen müşteri→**357.362,28**, tasarruf**2.858.898,24**. Bu schedule-specific determinant gerçek fatura kurallarının yerine geçmez.

[2026-07-24 Texas Register Project58000](https://www.sos.texas.gov/sites/default/files/register/issue-603fee82-2026-07-24/html/July242026/Proposed%20Rules/16.ECONOMIC%20REGULATION.html) **[B, öneri]**,12 aylık 30-minute CP ve new-large-load minimumu$\max(contractPeak,NCP,12CP)$ önerir. **Durum, 2026-12-28:** [T&D World](https://www.tdworld.com/policy/news/55426106/puct-enacts-new-ercot-large-load-transmission-cost-rules-raising-btm-flexibility-concerns-ahead-2028-demand-surge), PUCT'un 12CP'yi 2026-12-17'de kabul ettiğini yazıyor **[İ]**. 2026-12-28'de ercot.com'da resmi bir metin bulunamadı, PUCT emri de okunmadı. Bu bölüm yöntemi öneri metnine göre verir: yük tanımı §25.192(b)(2)-(4), s. 10; başlangıç §25.192(l), s. 26 ([öneri, 37 sayfa](https://www.ercot.com/files/docs/2026/07/23/PUCT-Project-58000-pfp_adopted-9-July-2026.pdf) **[B, öneri]**). Öneri takvim tarihi vermez: 12CP, yıllık iletim bedellerini belirleyen bir sonraki dosyanın emriyle başlar. Aynı total cost için rate de değişir:

$$
r^{12CP}=r^{4CP}\frac{4CP_{system}}{12CP_{system}}
$$

Varsayılan 75 GW/62 GW ile monthly rate**7,204885**.51,3333 MW customer determinant→**4,438209 m/yıl**,100 MW minimum→**8,645862 m**. Eski 4CP rate'ini 12CP'ye aynen taşımak maliyeti eksik gösterir.1CP karşılaştırmasında customer'ın kendi aylık maksimumu kullanılmaz: zonal peak hâlâ summer'daysa curtailed customer's contribution 10 MW; 80 MW ancak zonal peak Mayıs'a taşınırsa. Türkiye'de peak reduction'ın bu billing formülüyle ödüllendirildiği doğrulanmadı; consumption KÜPST plan sapması ürünüdür.

#### U6. Residential ve commercial faturayı tariff'ten kurmak

**AEP Texas former Central residential.**Aynı 2026-09-29 tariff **[B]**; customer 1,27+meter 1,97=3,24 dolar. Distribution 3,2966, TCRF 1,7194, EECRF0,1101, DCRF0,3660, SRC0,1217, ADFIT−0,0070, Mobile TEEE0,0830; hepsi**¢/kWh**. Toplam 5,6898.1.000 kWh için **60,138 dolar delivery**; 9,5¢assumed supply eklenirse **155,138**, tax hariç. TC-3 refund (−0,1801¢) artık düşülmez: tarifenin [2026-11-06 baskısında](https://www.aeptexas.com/lib/docs/ratesandtariffs/Texas/AEP_TEXAS_TARIFF_Eff_Nov_6-2026-TC3.pdf) (§6.1.1.2.1.1) rider 2026-04-30'dan beri her sınıf için sıfır **[B]**, 2026-12-28'de okundu. NDC 0,0186¢ yalnız June olduğu için November'a eklenmedi. Önceki draft'ın 58,16 toplamındaki eksik rider'lar böyle kapatıldı.

**AEP demand-metered commercial.**$PF<0,95$ise$kW^{PF}=0,95kW/PF$;$kW^R=\max(kW_{NCP}^{PF},0,8\max_{prior11mo}kW_{NCP})$. Bu ratchet yalnız ilgili riders'a uygulanır, bütün satırlara değil:

$$
Bill=22+7{,}148kW_{NCP}^{PF}+6{,}232736kW_{4CP}^{PF}+(0{,}735577+0{,}17253)kW_{NCP}^{PF}+0{,}000743E+(0{,}347697-0{,}016619)kW^R
$$

Secondary>10 kW, former Central, non-June örneği:NCP 1.000 kW,4CP700, E365.000 kWh, PF 0,90, priorhigh 1.400 →NCP 1.055,556,4CP738,889, ratchet 1.120. Satırlar customer 22; distribution 7.545,11; TCRF 4.605,30; DCRF776,44; Mobile 182,11; EECRF271,20; SRC389,42; ADFIT−18,61 →**13.772,97 dolar** supply/tax öncesi. TC-3 refund burada da sıfır. PF 0,95'e düzeltme**689,95 dolar/ay** tasarruf.NCP≥700 kW premise kuralı ve 15-minute NCP ölçümü bu örneğin kapsamıdır.

**FPL bundled RS-1.**[TariffSheet8.201/8.030,effective2026-01-01](https://www.fpl.com/content/dam/fplgp/us/en/rates/pdf/electric-tariff-section8.pdf) **[B]**. Fixed 10,52; ilk 1.000 kWhbase 7,865+fuel 2,893, üstü 8,865+3,893; conservation 0,148, capacity 0,052, environment 0,345, storm 0,995¢/kWh.1.000 kWh→**133,50**,1.200→**162,096 dolar** tax/fees öncesi. Former Gulf transition rider'ı ayrıca; bu örnek ona uygulanmaz. Kamu tariff book, gerçek customer bill ve meter determinant'ı birlikte gerekir. Türkiye'nin aktif enerji+dağıtım+vergi ayrımı benzer toplam kurar, fakat ABD'nin her rider'ı aynı ulusal kalem değildir.

#### U7. Net metering, net billing ve storage

Bir simplified tariff hesabında:

$$
Bill_{NEM}=p\max(\sum imp-\sum exp,0)+F,\quad
Bill_{NBT}=\sum_tp_timp_t-\sum_te_texp_t+F
$$

$imp,exp$kWh,$p,e$\$/kWh,$F$fixeddolar. Gerçek NEM true-up, non-bypassable charges, export bank ve TOU kuralları ayrıca gerekir. California uygulamasının “miktar netleme yerine değer netleme” niteliği [2026-03-09 court opinion copy](https://biologicaldiversity.org/programs/energy-justice/pdfs/Court-of-Appeal-Decision-on-Remand-Net-Energy-Metering.pdf)'den **[B, tarafın barındırdığı mahkeme metni]**; actual utility Schedule NBT okunmadı.

Temsilî p 0,3925, e 0,039; import 700, export 550, solar 1.000, load 1.150 kWh. Solarsız**451,375**, NEM**58,875**, NBT**253,30 dolar**. Bu varsayılan fiyatlar bütün California'nın tariff'i değildir.

Battery için minimize$\sum(pimp-eexp)$;$imp-exp-ch+dis=L-PV$,$SOC_t=SOC_{t-1}+\eta_cch_t\Delta t-dis_t\Delta t/\eta_d$; SOC, powerlimits ve terminal SOC gerekir. Temsilî iki saat,1 kWhbatarya,100% efficiency, her saatte 1 kWhload, ilkinde 3 kWh PV, import 0,30/export 0,05:bataryasız 0,30−0,10=**0,20 dolar**; 1 kWhşarj edip sonra kullanınca 1 kWhexport−0,05 →**−0,05 dolar**, tasarruf 0,25. Bu küçük LP yeniden çözüldü; degradation ve capex hariç. Türk lisanssız surplus'ünün PTF'ye bağlı support kalemi, actual netting period ve tüketici bill'inin tamamının yerine geçmez.

#### U8. 45Y, 48E ve 45X: üç farklı matrah

Durum tarihi 2026-11-01. [P.L.119-21 §70512–70514](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm), [45Y](https://www.law.cornell.edu/uscode/text/26/45Y), [48E](https://www.law.cornell.edu/uscode/text/26/48E) ve [IRS Notice2026-15](https://www.irs.gov/pub/irs-drop/n-26-15.pdf) kurtarma turunda da açıldı. Aşağıdaki tutarlar, ilgili eligibility, wage/apprenticeship, ownership ve sourcing koşullarının sağlandığı örneklerdir. Tek bir hesap bütün uygunluk incelemesinin yerine geçmez.

**45Y üretim kredisi.** $Credit=kWh×A_{cents}/100×(1+0,10EC+0,10DC)×\phi$. $EC,DC$ uygunluk göstergeleri, $\phi$ phase-out oranıdır. [2026 notice, 91FR56942](https://www.govinfo.gov/content/pkg/FR-2026-09-04/pdf/2026-18105.pdf), önceki araştırmada base/alternative tutarlarını 0,6/3,1¢/kWh verdi **[B]**. 300 MW wind, %40 capacity factor ve 8.760 saat → 1.051.200 MWh; 31 \$/MWh ile **32.587.200 dolar/yıl**, iki %10 bonusla **39.104.640 dolar**. Bonuslar birbirine eklenir; 1,1×1,1 olarak çarpılmaz. On yıllık pencere placed-in-service'den başlar; her yılın inflation rate'i ayrıca güncellenir. Wind/solar için construction'ın 2026-07-04 sonrası **ve** service'in 2027-12-31 sonrası olması termination koşuludur. [Notice2025-42](https://www.irs.gov/pub/irs-drop/n-25-42.pdf)'nin physical-work ve continuity şartları ayrıca gerekir. Diğer uygun teknolojilerde construction 2033 için %100, 2034 için %75, 2035 için %50, sonrasında sıfırdır.

**48E yatırım kredisi.** $ITC=B(r+b)$, $DepBasis=B[1-(r+b)/2]$. $B$ qualified investment dolar, $r$ base %6 veya alternative %30, $b$ uygun bonus puanlarıdır. 130 milyon dolar basis ve %30 oran → **39 milyon kredi**, **110,5 milyon depreciation basis**. Kredi 92¢ ile devredilirse cash **35,88 milyon**, basis yine **110,5 milyon** kalır. Satış iskontosunu kredi oranını %27,6 yaparak basis'e uygulamak hatalıydı. %40 kredi: 52 milyon ve 104 milyon basis; %50: 65 milyon ve 97,5 milyon. Storage'a wind/solar termination'ı aynen uygulanmaz. [26USC168](https://www.law.cornell.edu/uscode/text/26/168) property class, acquisition ve service koşullarını ayrıca tanımlar. LCOE'deki beş yıllık MACRS varsayımı bütün projeler için tek bir depreciation kararı değildir.

**45X imalat kredisi.** [26USC45X(b)](https://www.law.cornell.edu/uscode/text/26/45X) **[B]**; $Credit=Quantity×UnitRate×Phaseout$. PV cell 0,04 \$/W, module 0,07; polysilicon 3 \$/kg, wafer 12 \$/m²; battery cell 35 \$/kWh, module 10, uygun cell-free durumda 45. Inverter'larda central 0,0025 \$/Wac, utility 0,015, commercial 0,02, residential 0,065, micro 0,11; torque tube 0,87 \$/kg, fastener 2,28 \$/kg, backsheet 0,40 \$/m². Critical minerals için uygun maliyetin %10'u, metallurgical coal için %2,5'i. Genel phase-out 2030'da %75, 2031'de %50, 2032'de %25; wind component, critical mineral ve coal için ayrı takvimler vardır. 1 GW module üretimi **70 milyon dolar**, cell **40 milyon**. 10 GWh cell+module üretimi 45 \$/kWh üzerinden **450 milyon**; genel 2030 oranıyla 337,5 milyon, 2032'de 112,5 milyon. Ödeme manufacturer'a gider; generator'ın power revenue'su değildir.

Unit bazında tax credit tutarları kamuya açık değildir; IRS statute ve notice parametreleri verir. Türk YEKDEM'i generator'a fiyat farkı öder, 45Y sabit üretim adder'ı sağlar. Yerli aksam desteği de 45X'in doğrudan factory'ye ödediği krediyle aynı alıcıya gitmez.

#### U9. Foreign-entity ratio ve transfer

[Notice2026-15 §3.01–4](https://www.irs.gov/pub/irs-drop/n-26-15.pdf) **[B, interim guidance]**:

$$
MACR=(TotalDirectCost-PFEDirectCost)/TotalDirectCost\ge\tau_y,\qquad Cash=Credit\pi
$$

Facility ve storage için ayrı, tanımlanmış direct-cost ve component kapsamıyla hesaplanır. Qualified facility construction'ı 2026/27/28/29 ve sonrası için threshold %40/45/50/55/60; storage için %55/60/65/70/75. 100 milyon maliyetin 55 milyonu PFE ise MACR **%45**: 2026 generation %40 testini geçer, storage %55 testini geçmez. Bu sonuç, diğer ownership/control koşullarının da sağlandığını göstermez.

[26USC6418](https://www.law.cornell.edu/uscode/text/26/6418) cash transfer şartlarını verir **[B]**. 39 milyon credit ×0,92 = **35,88 milyon cash**; alıcı 3,12 milyon discount karşılığında tax riskini taşır. 0,92 bir varsayımdır, bu günün kesin piyasa fiyatı değildir. Kamu transaction tape yoktur. YEKDEM alacağının aynı vergi aracı biçiminde devri bu araştırmada bulunmadı.

#### U10. LCOE: vergi ile nakit akışını aynı matrahta tutmak

[ATB2024 equations](https://atb.nlr.gov/electricity/2024/equations_&_variables) **[B]**. CAPEX \$/kW, FOM \$/kW-yıl iken MWh dönüşümü açıkça:

$$
LCOE=\frac{1.000(FCR\,CAPEX+FOM)}{CF\,8.760}+VOM+Fuel-PTC^{levelized}
$$

$$
CRF=\frac{r}{1-(1+r)^{-n}},\quad PVD=\sum_y\frac{FD_y}{[(1+r)(1+i)]^y},\quad
ProFin=\frac{1-TR\,PVD(1-ITC/2)-ITC}{1-TR},\quad FCR=CRF\,ProFin
$$

$$
PTC^{levelized}=\frac{PTC_{full}}{1-TR}\frac{CRF_n}{CRF_{10}}
$$

$r$ real WACC, $i$ inflation, $TR$ tax rate, $FD_y$ depreciation fraction, $ITC$ qualified-basis credit oranıdır. Nominal %7,7 ve inflation %2,5 → real $1,077/1,025-1=$ **%5,07317**. CAPEX 1.300 ×1,03 construction finance =1.339; CF %25, FOM 20, TR%25,7, 30 yıl, beş yıllık MACRS. LCOE, credit yokken **51,77**, ITC%30 ile **37,28**, ITC%40 ile **32,45**, PTC31 ile **30,71 dolar/MWh**. %30 ITC 92¢'ye satılırsa cash oranı %27,6, basis reduction yine %15: sonuç **38,58**, önceki notun 38,44'ü değil.

Cash-flow modelinde [Lazard v19, p.25](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf) **[B]**, aşağıdaki equity NPV denklemi fiyat $P$ için çözülür:

$$
\sum_y\frac{EBITDA_y(P)-DebtService_y-TR(EBITDA_y(P)-Dep_y-Interest_y)+Credits_y}{(1+k_e)^{y-0,5}}=InitialEquity
$$

Burada $EBITDA_y(P)=Generation×P-FOM_y$, $FOM_y=FOM_1(1+0,0225)^{y-1}$. Debt service yıllık eşit taksittir: $DS=D_0k_d/[1-(1+k_d)^{-30}]$; interest yıl başındaki kalan borç × $k_d$, principal $DS-Interest$ ve sonraki yıl bakiyesi bu principal kadar azalır. MACRS payları ilk altı yılda 0,20; 0,32; 0,192; 0,1152; 0,1152; 0,0576; sonra sıfırdır. ITC cash ilk yıl, PTC ilgili on yıllık üretim döneminde modele girer; ITC depreciation basis tam kredi üzerinden azaltılır. Vergi zararlarının aynı yılda kullanılabildiği varsayılır; tax appetite veya tax-equity kısıtı ayrıca modellenmedi.

300 MW wind, CF%55, CAPEX 1.900 \$/kW, FOM 24,5 \$/kW-yıl ve %2,25 escalation; %60 debt/%8 debt cost, %40 equity/%12 return; 30 yıl, TR%40, beş yıllık MACRS. Equity 228 milyon, generation 1.445.400 MWh/yıl. Root solve **36,69 dolar/MWh**, kaynakta 36,7. Aynı modelde 31 dolar PTC'nin 10 yıl, %2 escalation ile katkısı fiyatı **−2,28**'e; tax %25,7 kullanılırsa **9,50**'ye getirir. Negatif sübsidiyeli LCOE, negatif fiziksel maliyet değildir. %30 ITC'nin cash-transfer haircut'ı düzeltilince TR%40 örneği **20,20**, 19,91 değil. Bunlar tax-equity waterfall'ını içermeyen model sonuçlarıdır; Lazard'ın bütün subsidized case'lerini yeniden üretmez.

Türkiye'de YEKF target price ve SMB/DMB maliyet referansı farklı ödemelerdir. LCOE'yi PTF ile karşılaştırmak capture, shape, funding ve balance riskini kaldırmaz. LCOE kamu benchmark'ı olabilir; gerçek projenin merchant cash flow'u değildir.

#### U11. Karbon ve REC maliyeti

**RGGI.** [Auction 74, 2026-12-02](https://www.rggi.org/auctions/auction-results/prices-volumes) 38,52 \$/short-ton ve [EIA emission factors](https://www.eia.gov/environment/emissions/co2_vol_mass.php) natural gas 116,65 lb/MMBtu **[B]**:

$$
E^{shortton}=HR\,EF_{lb}/2.000,\quad CarbonAdder=E\,AllowancePrice
$$

CC7 MMBtu/MWh →0,408275 short-ton/MWh → **15,72675 dolar/MWh**. Gas 3,50 ve VOM 3: offer 24,50+3+15,72675 = **43,22675**. Coal HR 10 ve EF205,57 → **39,59278 dolar/MWh adder**. Fiyat 2026-12-28'de Auction 73'ün 37,65'inden güncellendi. State program scope ve allowance vintage ayrıca kontrol edilir. Bu maliyetin tamamen LMP'ye yansıdığı kanıtlanmış değildir.

**California.** [17CCR95111](https://www.law.cornell.edu/regulations/california/17-CCR-95111), [95852](https://www.law.cornell.edu/regulations/california/17-CCR-95852), [Auction 49, 2026-11-18](https://ww2.arb.ca.gov/sites/default/files/2026-11/nc-nov_2026_summary_results_report.pdf) **[B]**:

$$
Covered=Unspecified+(Specified-NotCovered)-RPSAdj-Linked,\quad
Unspecified=MWh×0{,}428×1{,}02
$$

0,428 metric-ton/MWh ve 1,02 transmission-loss çarpanı; allowance 32,88 \$/metric-ton → unspecified import **14,35409 dolar/MWh**. Gas HR 7 ×52,91 kg/MMBtu /1.000 ×32,88 → **12,17777**. Fiyat 2026-12-28'de Auction 48'in 32,48'inden güncellendi. RGGI short-ton ve California metric-ton aynı birim değildir. CFR kopyasının amendment gecikmesi ve CAISO GHG bid formation ayrıntıları açık kaynak işleridir.

**REC/RPS.** $ComplianceCost=Sales\sum_ks_kP_k$; sales MWh, obligation $s_k$ oran, $P_k$ \$/credit. Carve-out'lar eklenirken aynı solar volume iki defa sayılmaz. [PA2025 AEPS report](https://pennaeps.com/wp-content/uploads/2026/04/aeps-2025-report_2-5-25_final_-1.pdf) **[B, 2024-06–2025-05]**: solar 682.693×33,20; Tier I10.638.582×29,29; Tier II13.654.235×26,92. Yuvarlatılmış fiyatların çarpımları 701.841.480,58; filed toplam 701.874.446. Tier II'nin %10 obligation'ından türetilen sales 136.542.350 MWh → **5,140343 dolar/MWh**. Bu eyaletin yıllık maliyeti ulusal monthly adder değildir. Türk YEK-G voluntary certificate, YEKDEM ise consumer-funded support'tur; ikisi aynı ürün değildir.

#### U12. LCFS ve RIN: enerji değil yükümlülük miktarıyla çarp

[CARB LCFS final-order redline](https://ww2.arb.ca.gov/sites/default/files/barcu/regact/2024/lcfs2024/fro_atta-1.pdf), [September2026 credit report](https://ww2.arb.ca.gov/sites/default/files/2026-10/September%202026%20-%20Monthly%20LCFS%20Credit%20Transfer%20Activity.pdf) **[B]**:

$$
LCFS_{credits}=(CI_{standard}-CI_i/EER)(Energy_iEER)10^{-6},\quad
Cost_{gal}=(CI_i-CI_{standard})ED10^{-6}P_{LCFS}
$$

CI g CO2 e/MJ, energy MJ, ED MJ/gal, credit price \$/metric-ton. Redline'dan okunan 2026 CARBOB100,60/benchmark 75,16/ED119,53; diesel 105,76/80,17/134,47; price 81. Sonuç **0,246308/0,278728 dolar/gal**. EV1.000 kWh,3.600 MJ, EER3,4, 2026 grid CI65,07 ([CARB, 2026-03-17](https://ww2.arb.ca.gov/sites/default/files/classic/fuels/lcfs/fuelpathways/comments/2026_elec_update.pdf)) → **0,6857064 credit**, **55,54222 dolar** (2026-12-28'de düzeltildi; önce yönetmeliğin varsayılanı 81 kullanılmıştı); zero-CI power →0,9199584 credit ve **74,51663 dolar**. CARBOB/ULSD değerleri 2026-12-28'de [CARB'ın temiz metniyle](https://ww2.arb.ca.gov/sites/default/files/2025-08/2025_lcfs_fro_oal-approved_unofficial_08112025.pdf) teyit edildi. Örnek bu girdilere bağlıdır; güncel compliance kararı değildir.

[40CFR80.1405–80.1407](https://www.law.cornell.edu/cfr/text/40/80.1407), [2026-04-01 RFS rule](https://www.govinfo.gov/content/pkg/FR-2026-04-01/pdf/2026-06275.pdf) **[B]**:

$$
RVO_{k,i}=Std_{k,i}(GasolineGallons_i+DieselGallons_i)+Deficit_{k,i-1}
$$

$$
Std_{RF}=\frac{RFV_{RF}+SREReallocation_{RF}}{(G-RG)-GE+(D-RD)-DE}
$$

$Std$ oran olarak yazıldı; yüzde için 100 çarpanı gerekir. $G,D$ projected gasoline/diesel, $RG,RD$ renewable content, $GE,DE$ exempt volume. 2026 cellulosic%0,79, advanced%6,42, total%15,50. D4'ü diğer advanced fuel'lar için proxy fiyat alan sade model:

$$
Cost_{gal}=s_{cell}P_{D3}+(s_{advanced}-s_{cell})P_{D4}+(s_{total}-s_{advanced})P_{D6}
$$

Temsilî/ikincil D4=2,36, D6=2,25 →0,0563×2,36+0,0908×2,25 = **0,337168 dolar/obligated gallon**, D3 hariç. 1 milyar gallon için 155 milyon RIN total ve **337,168 milyon dolar +D3 satırı**. Biodiesel'in %5,24 altgereğini yeniden üstüne eklemek double count olur; bu price proxy bütün RIN eligibility'sini modellemez. Kamu çıktıları EPA EMTS dashboards ve CARB credit reports'tur. Türkiye yakıt standartlarının birebir hesapları bu araştırmada yoktur.

#### T12. YEKDEM unit cost ve Türk fatura toplamı

Baseline'ın türettiği sade muhasebe:

$$
u_{YEKDEM}=(YEKTOB-YG)/\sum UEÇM
$$

Maliyet ve gelir TL, settlement consumption MWh; sonuç TL/MWh. 2.390 milyon−2.255 milyon ve 20 milyon MWh → **6,75 TL/MWh**. Bu temsilî ay actual observation değildir. July–December 2026 forecast 423,99/450,45/581,14/526,39/488,86/393,75'in ortalaması **477,43 TL/MWh**. Baseline bunları Decision 14718'in **kamu yeniden yayımından** aldı **[İ]**. Actual version, `ren-unit-cost`, `ren-total-cost`, `ren-income` ve as-of kayıtlarıyla eşleştirilmelidir. PA'nin RPS annual cost'u başka takvim ve matrahın sonucudur.

Türk faturanın biçimi $Bill=E(AE+DB)+ETV+KDV$; $E$ kWh, $AE,DB$ TL/kWh. [EPDK SKTT FAQ](https://www.epdk.gov.tr/Detay/Icerik/16-38/son-kaynak-tedarik-tarifesi-sktt-sikca-sorulan-) kalemleri ayırır **[B]**. Aşağıdaki oranlar **varsayımdır**:250 kWh, AE2,60, DB1,00, ETV aktif enerjinin %5'i, KDV toplamın %20'si →650+250+32,50+186,50 = **1.119 TL**. Gerçek tüketici sınıfı için bugünkü vergi veya tarife iddiası değildir. ABD'de fixed, demand, energy, rider ve credit satırları da ayrıdır. PTF/LMP'yi kWh ile çarpmak her iki piyasada ham enerji satırını verir; tam faturayı vermez.


### Gaz: fiyat kadar saat, taşıma hakkı ve talimat yönü de para eder

Dayanak [gaz ve yakıt araştırması](../research_notes/EPTR%20benzeri%20ABD%20veri%20sistemleri/16-calc-gas-fuel.md), [denetim B'nin C13–C15 ve G5 düzeltmeleriyle](../research_notes/EPTR%20benzeri%20ABD%20veri%20sistemleri/18-verification-calc-b.md). TGP, Tennessee Gas Pipeline; SNG, Southern Natural Gas; EPNG, El Paso Natural Gas. Birinin tariff'ini diğerine taşımak, Türkiye'nin tek ŞİD kuralını bütün ABD'ye uygulamak kadar yanlış olur. Dth enerji birimidir: bu hesaplarda 1 Dth=1 MMBtu; Sm³ hacimdir ve ısıl değer verilmeden çevrilemez.

#### G1. Gas day ve nomination cycle

[FERC Order809, 80FR23198, Tables7–8](https://www.govinfo.gov/content/pkg/FR-2015-04-24/pdf/2015-09275.pdf), [TGP GT&C ArticleIV§2(d)](https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf) **[B]**. Interstate gas day 09:00 Central Clock Time'da başlar; saat prevailing clock'tur, sabit CST değildir. Aynı an Eastern'da 10:00, Pacific'te 07:00. Nomination saatini ve flow'un başladığı saati ayrı saklamak gerekir.

| Cycle | Shipper gönderir, CCT | Received / quick response / confirmation | Schedule | Flow başlangıcı |
|---|---|---|---|---|
| Timely D−1 | 13:00 | 13:15 /13:30 /16:30 | 17:00 | D09:00 |
| Evening D−1 | 18:00 | 18:15 /18:30 /20:30 | 21:00 | D09:00 |
| Intraday 1 D | 10:00 | 10:15 /10:30 /12:30 | 13:00 | 14:00 |
| Intraday 2 D | 14:30 | 14:45 /15:00 /17:00 | 17:30 | 18:00 |
| Intraday 3 D | 19:00 | 19:15 /19:30 /21:30 | 22:00 | 22:00 |

Son cycle interruptible service'i bump edemez; earlier-cycle secondary firm korumaları da vardır. Evening'in boş bırakılmış ara saatleri denetimde TGP metninden tamamlandı. Standart cycle, her pipeline'ın ek hourly scheduling hizmeti olmadığı anlamına gelmez. Intrastate Texas pipeline'larına bu tablo otomatik uygulanamaz.

Ratable kalan akış için basit model $q_{extra}=\Delta Q/(24-h_e)$; $h_e$ gas-day başlangıcından geçen saat, $\Delta Q$ Dth, çıktı Dth/saat. Intraday 2'de 9 saat geçmiş,15 kalmış; 10.720 Dth ek ihtiyaç →**714,667 Dth/saat**. Intraday 3'te 13 geçmiş,11 kalmış →**974,545**. Tariff'in bütün non-ratable servis hükümleri bu sade bölme değildir.

PJM DA sonucu 13:30EPT olduğunda Timely 13:00CCT'ye **30 dakika** vardır; sonuç gecikirse bu da garanti değildir. [Order587-AB¶20–22](https://www.govinfo.gov/content/pkg/FR-2026-05-28/pdf/2026-10600.pdf) **[B]**, 2027-01-01 compliance için “Gas Electric Coordination” postings getirir: cycle, gas day, effective time, plant location ve scheduled quantity gibi alanlar. Bu yeni görünürlük nomination saatini değiştirmez; henüz bütün pipeline'larda tek kamu feed'i oluştuğu iddia edilmedi. Türkiye'de ŞİD gas day 08:00, TMB/TMDB ve STP trade'lerinin nomination'a yazılması benzer işi farklı takvimle yapar.

#### G2. Bir power day iki gas day'e bölünür

$$
Burn_h=MW_hHR_h\Delta t_h,\quad Q_g=\sum_{h\in gasday}Burn_h,\quad \bar q=Q_g/24,\quad
Gap_k=\sum_{h=1}^k(\bar q\Delta t_h-Burn_h)
$$

$HR$MMBtu/MWh, $Q,Gap$MMBtu, $\bar q$MMBtu/saat. Negatif gap, pipe'tan ratable payın üstünde çekiştir. [Order809¶5](https://www.govinfo.gov/content/pkg/FR-2015-04-24/pdf/2015-09275.pdf) normal pipeline hizmetinin uniform hourly flow varsaydığını açıklar **[B]**.

700 MW CCGT, HE7–22'de 700 MW ve HR 7; diğer 8 saat 300 MW ve HR 7,4. Günlük high burn 4.900, low 2.220 MMBtu/saat.16×4.900+8×2.220=**96.160 MMBtu**, ratable**4.006,667**. Gas day'in ilk 12 full-load saatinden sonra gap **−10.720 MMBtu**. Power day'in Eastern ilk 10 saati önceki gas day'e aittir; bu örnekte 32.920/96.160=**%34,2346** yakıt. D+1'in HE7–10'u low beklenip high dispatch olursa 4×(4.900−2.220)=**10.720 MMBtu** unnominated olur.

Türkiye'nin 08:00 gas day'i aynı power profile'ın önceki güne düşen payını **%24,0433** yapar; aynı moment değil aynı yerel dispatch profili karşılaştırmasıdır. Gerçek burn/gas nomination özel bilgi; ISO fuel mix ve EIA 930 aggregate MW'ı unit'in gas contract obligation'ını vermez. Yeni 2027 postings de gerçekleşen burn ile aynı değildir.

#### G3. Henry Hub future ve basis hedge

NG future'ın 10.000 MMBtu size'ı ile $n$ kontrat, daily settlement$S_t$\$/MMBtu:

$$
VM_t=n10.000(S_t-S_{t-1}),\quad Invoice=n10.000S_{final},\quad q_{day}=n10.000/D
$$

10 contract 2,90'dan 3,40 final'e →**50.000 dolar variation margin**. Physical delivery invoice 340.000; 31 güne ratable**3.225,806 MMBtu/gün**; invoice−VM=290.000, giriş fiyatı 2,90'a döner. [ICE Henry LD1spec](https://www.ice.com/api/productguide/spec/6590258/pdf) **[B]** NYMEX final referansını ve üç iş günü expiry'yi doğrular. **NYMEX final settlement, son işlem gününde 14:00–14:30 arasındaki (closing range) işlemlerin volume-weighted average'ıdır:** [CFTC duyurusu 5359-07, 2007-07-25](https://www.cftc.gov/PressRoom/PressReleases/5359-07) **[B]**, 2006 kontratlarını anlatır. Teslimat kuralı 220104'ün 2016 metnine göre teslimat, alıcının Henry Hub'daki bağlantı noktasında F.O.B.'dir: [NYMEX Submission 16-080, 2016-07-11](https://www.cftc.gov/sites/default/files/filings/ptc/16/07/ptc071216nymexdcm001.pdf) **[B]**. CME'nin güncel settlement prosedürü okunamadı, [Rule 220](https://www.cmegroup.com/content/dam/cmegroup/rulebook/NYMEX/2/220.pdf) 403 verdi. Eski 2.500 MMBtu MNG filing'i güncel 10.000 MMBtu NG'nin bütün delivery şartlarının yerine geçmez. Örnek için exact holiday expiry tarihi kesinleştirilmedi.

[ICE Waha Basis Future spec](https://www.ice.com/api/productguide/spec/6590171/pdf) **[B]**,2.500 MMBtu lot ve monthly Inside FERC−NYMEX settlement:

$$
B_{final}=I^{IF}_m-S^{NYMEX}_{final},\quad PnL_{long}=(B_{final}-B_{trade})Lots×2.500
$$

Waha 1,20, NYMEX 3,10→basis−1,90; 40 lot−1,75 alış →**−15.000 dolar**. Physical index buyer, NYMEXF ve basis B long olursa:

$$
NetPrice=I-(S-F)-[(I-S)-B]=F+B
$$

100.000 MMBtu, NYMEX 2,90, basis−0,50→**2,40 fixed**. Final S3,40, index 3,10:physical 310.000−futures 50.000−basis 20.000=**240.000 dolar**. Pipeline transport, shape ve index mismatch halen açıktır. Türkiye'nin tek UDN reference'ında aynı domestic hub-to-hub basis market'i bulunmadı; VGP fiziksel teslimatı BOTAŞ'a gas-day net pozisyon olarak gider.

#### G4. Inside FERC, Gas Daily, index ve swing

[FERC2022PolicyStatement87FR25237¶11,¶92](https://www.govinfo.gov/link/fr/87/25237?link-type=pdf) **[B]** private index yayıncısının volume, transaction count, range ve weighted price açıklamasını ister; kendisi index üretmez. Genel arithmetic:

$$
I=\frac{\sum_i p_iv_i+\sum_j(S_{NYMEX}+b_j)v_j}{\sum_iv_i+\sum_jv_j}
$$

İkinci terim physical basis trade conversion'ıdır. **Yöntem, S&P'nin (o zamanki adıyla Platts) eski metinlerinden gelir; güncel S&P kılavuzu okunamadı.** [CFTC'ye 2009 mektubu](https://www.cftc.gov/sites/default/files/idc/groups/public/@lrfederalregister/documents/frcomment/09-013c003.pdf) ve [Temmuz 2013 kılavuzu, PDF s. 13–16](https://www.cftc.gov/sites/default/files/idc/groups/public/@otherif/documents/ifdocs/swapsubmissioncmegas11-6-13.pdf) **[B]**: başlangıç noktası volume-weighted average'dır. Basis deal'in fiyatı, vadesi dolan NYMEX kontratının final closing value'su artı farktır. Basis deal yalnız bidweek'in ilk üç gününden birinde anlaşıldıysa, Rocky Mountains'ın doğusundaysa ve Permian noktası değilse sayılır; bu yüzden Waha sabit fiyatlı işlemlerden çıkan bir index'ti. Günde 25.000 MMBtu'nun ya da beş işlemin altındaki noktada editör değerlendirmesi yayımlanabilir ya da fiyat hiç yayımlanmaz. Örnek, basis deal sayılan bir noktayı varsayar: fixed 3,05×40.000; 3,02×25.000; 2,98×15.000; basis−0,10×30.000 ve−0,12×20.000, NYMEX 3,10 →130.000 MMBtu/gün volume, index**3,013846\$/MMBtu**. Gas Daily “Midpoint” ile NGI “AVG” aynı yayın değildir. Midpoint, high ile low'un ortası değil, outlier'lar çıkarıldıktan sonra kalan işlemlerin en yakın yarım cent'e yuvarlanmış volume-weighted average'ıdır (2013 kılavuzu, PDF s. 14–15).

[ICE Waha Index](https://www.ice.com/api/productguide/spec/6590216/pdf),[Algonquin Swing](https://www.ice.com/api/productguide/spec/6590217/pdf) **[B]**:

$$
X^{index}=D^{-1}\sum_{calendarDays}I_d^{GasDaily}-I_m^{InsideFERC},\quad X_d^{swing}=I_d^{GasDaily}
$$

31 gün:10×1,10+5×0,40+10×1,05+6×2,60=39,10; average**1,261290**. Inside FERC 1,20 ise index final 0,061290; 2.500 MMBtu lot **153,2258 dolar**, trade price sıfır varsayımıyla. Weekday sayısıyla bölmek calendar-day contract'ını değiştirir. Kamu EIA spot snapshot bazı licensed index'leri yeniden yayımlar; index üretimini ve futures final'ini ücretsiz tam çoğaltmaz. 2026-11-01 fetch'inde HH 2,68/TETCO-M31,34 →next-day basis**−1,34**; bu monthly basis future fixing'i değildir. Türkiye'de GRF exchange trades'inden çıkar, private reported-trade survey'den değil.

#### G5. Reservation, commodity ve in-kind fuel

[TGP FT-A sheets 14–16, effective 2026-11-01 (RP26-1329-000); sheet 32, effective 2026-04-01 (RP26-589-000)](https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf) **[B]**, 2026-12-28'de yeniden okundu. Zone 1→6 maximum monthly reservation 16,0812\$/Dth-of-MDQ, commodity 0,2073\$/delivered Dth, fuel 3,95% of receipts, EPCR 0,0422. Kontrat MDQ 50.000 Dth/gün→reservation**804.060 dolar/ay**, hiç akış yokken de borçtur.

$$
Receipts=Delivered/(1-f),\quad Fuel=Delivered\,f/(1-f)
$$

$$
V=P_r f/(1-f)+c+e+a,\quad AllIn=P_r+V+ReservationBill/Delivered
$$

$P_r$receipt gas price\$/Dth,$c$commodity,$e$electric power cost,$a$ACA. $V$variable transport cost, reservation sunkken flow test$P_d-P_r>V$.30 gün, %80 load factor→D1.200.000; receipts**1.249.349,30**, fuel**49.349,30 Dth**. P2,68, ACA**varsayılan**0,0015:V**0,3612134**, flow break-even**3,0412134**, all-in**3,7112634\$/Dth**. Gaz 10'da yalnız fuel 0,411244; 30,72'de**1,263342**. Reservation'ı variable flow decision'a tekrar eklemek, rezervasyon zaten alınmışken yanlış dispatch teşviki verir.

Fuel tracker [TGPArticleXXXVII§5](https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf) **[B]**:

$$
f=(BaseFuelAndLoss+DeferredBalance)/(BaseFuelAndLoss+DeferredBalance+EstimatedThroughput)
$$

9,5  milyon fuel−0,3  milyon over-recovery,620  milyon throughput→**%1,46217**. Bu actual %3,95 path rate'ini yeniden üretme örneği değil; zonal allocation ve Dth-mile girdileri ayrıca gerekir. Filed rate, fuel tracker ve Index of Customers kamuya açık; gerçek bill özel. Türk entry/exit capacity ve hizmet bedeli aynı fixed/variable ayrımını taşır, fakat in-kind fuel uygulaması bu ŞİD okumasında doğrulanmadı.

#### G6. Capacity release'in kazananı seçilen ölçüte bağlı

[18CFR284.8](https://www.law.cornell.edu/cfr/text/18/284.8),[TGPArticleVI§1.6](https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf) **[B]**. Replacement shipper öder; original firm contract ayakta kalır, net resale proceeds reservation'a credit olur. Bir yıl veya daha kısa release'lerde belirtilen koşullarla rate cap yoktur; posting ve bidding exemption kuralları ayrıca uygulanır.

$$
NR=rQ T,\quad PV=rQ\frac{1-(1+i)^{-n}}i,\quad n=\min(T,1.825),\quad i=r_{FERC}/365
$$

$r$\$/Dth-gün,$Q$Dth/gün,$T,n$gün. Güncel denetim rate 6,75% ile üç temsilî teklif:

| Bid | r | Q | T | Net revenue | PV, dolar |
|---|---:|---:|---:|---:|---:|
| A | 0,30 | 50.000 | 151 | 2.265.000 | 2.233.464 |
| B | 0,55 | 50.000 | 75 | 2.062.500 | 2.048.075 |
| C | 0,42 | 30.000 | 151 | 1.902.600 | 1.876.110 |

Highest-rate B'yi, NR/PV A'yı seçer. B'nin 0,55'i günlük filed maximum üstünde olsa da short-term release kapsamında olabilir; rate yöntemini tariff ve offer koşulları belirler.75 gün reservation proration$16,0812×50.000×75×12/365=$**1.982.613,70**; proceeds farkı**79.886,30**. TGP, releasing shipper'a replacement shipper'a faturaladığı demand charge kadar credit yazar; tarife bu credit için releasing shipper'ın kendi faturası düzeyinde bir tavan koymaz (GT&C Article VI §1.11(i), sheet 339, effective 2016-04-01). Türk Atıl Kapasite tahsisiyle benzer amaç olsa da doğrudan shipper-to-shipper resale piyasası doğrulanmadı.

#### G7. TGP aylık cash-out: her dilim kendi çarpanıyla

[LMS-PA§7(c)(iii),LMS-MA§7(c)](https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf) **[B]**. Her region'da ilgili ay ve sonraki ayın ilk yedi gününün daily prices'ı alınır: Index aritmetik ortalama, Buy en düşük yedinin, Sell en yüksek yedinin ortalaması. System deliverability weights$w_k$ile$AP=\sum wIndex$,$LP=\sum wBuy$,$HP=\sum wSell$. Basit iki region örneği: A için 2,6638/2,5771/2,7600; B için 2,95/2,71/3,30; ağırlıklar %60/%40→**AP 2,77828, LP 2,63026, HP 2,976**. Price input'lar temsilî; paid NGI data olmadan actual posting yeniden üretilemez.

Mutlak imbalance$J=|I|$Dth, monthly scheduled$Sch$Dth,$\tau=(0;0,05;0,10;0,15;0,20;\infty)$:

$$
CashOut=\sum_j[\min(J,\tau_jSch)-\tau_{j-1}Sch]^+m_jP
$$

Short shipper HP öder×(1; 1,15; 1,30; 1,40; 1,50), long shipper LP alır×(1; 0,85; 0,70; 0,60; 0,50). J≤2.000 Dth küçük tutar durumu AP'den hesaplanır; monthly/operational data için lesser-of kuralı ve imbalance trading seçenekleri ayrıca. **Bütün J'yi son girilen dilimin oranıyla çarpmak yanlış.**

Sch 1,5 m, J180.000=%12:75.000 ilk,75.000 ikinci,30.000 üçüncü. HP 2,976  ile payable**595.944**; LP 2,63026  ile alacak**420.184,035 dolar**. Not 16'daki 420.188,14 dolar, burada açıkça verilen LP ile çoğaltılamıyor; bu rapor kendi yazılı girdileriyle hesaplanan sonucu kullanır.1.900×AP 2,77828=**5.278,732**. Short miktara eklenen transport component$J(c+e+APf/(1-f))$:c 0,2073 (sheet 15, effective 2026-11-01), e 0,0422, f 0,0395→**65.475,92 dolar**. Invoice özel; monthly cash-out indices pipeline postings'dedir, underlying NGI series ise ücretlidir. Türkiye daily imbalance'ı ay içinde netleyip aynı şekilde carry etmez.

#### G8. Daily imbalance ve OFO aynı charge değildir

[TGPLMS-MA§7(a)](https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf) **[B]**. Region ending net position %5 üstündeyse ve shipper aynı yöndeyse, absolute daily imbalance$d$, schedule$s$ için:

$$
q_1=[\min(d,0{,}2s)-\max(0{,}1s,1.000)]^+,\quad
q_2=[d-\max(0{,}2s,1.000)]^+,\quad Charge=2PAL\,q_1+4PAL\,q_2
$$

PAL 0,3361\$/Dth, s 100.000, d 26.000→q 1=10.000, q 2=6.000→**14.788,40 dolar**. Bumping, opposite-direction OFO ve pipeline'ın teslim edememesi istisnaları vardır; aylık cash-out ile aynı eligibility testi değildir.

[TGPArticleX§3.4,§4.6,§5.4](https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf) **[B]**: Action Alert 0,2198\$/Dth basamağı da vardır; yalnız Critical Day 1'den başlamak eksikti. Critical Day 1/2/Balancing Alert tolerans dışındaki$Dev$Dth'e$(5+S)/(10+S)/(15+S)$ uygular; $S$en yüksek regional NGI daily spot. Critical Day toleransı schedule'ın en az$\max(0{,}02Sch,500)$ Dth bandıdır.100.000 schedule, 110.000 actual, tolerance 2.000, spot 9→8.000×14=**112.000 dolar**.

SNG levels 1/2/3 için 10; 15+S; 25+2S **[B,GT&C§41](https://pipeline2.kindermorgan.com/Documents/PDFView.aspx?code=SNG&fname=SNG_EntireTariff.pdf)**. Spot 9→10/24/43. CIG critical unauthorized overrun tarifinde 5×monthly spot index ve ayrı volume exemption vardır; daily spot'u monthly index yerine koymak ancak boyut örneğidir. EPNG uygulanabilir penalty'lerin en yükseğini uygular, bazı küçük invoice eşikleri vardır; penalties otomatik üst üste toplanmaz. [18CFR284.12(b)(2)(v)](https://www.govinfo.gov/content/pkg/CFR-2025-title18-vol1/pdf/CFR-2025-title18-vol1-sec284-12.pdf) net penalty revenue'yi shippers'a credit etmeyi ister **[B]**. Kamu critical notices scope, time, direction ve tolerance verir; invoice özeldir. Türkiye'nin Zor Gün/Operasyonel Akış Tedbirleri en yakın ürün; ŞİD'de uymama cezası ilgili DGAF'ın%50'siyle ayrıca hesaplanır.

#### G9. SNG majority ve EPNG carry

[SNG§14.1](https://pipeline2.kindermorgan.com/Documents/PDFView.aspx?code=SNG&fname=SNG_EntireTariff.pdf) **[B]**. Short shipper sistemde short çoğunluğundaysa high-price katmanları %100/115/125/140/150; TGP'nin üçüncü 130'unun aynısı değil. Minority ise index price uygulanır. Schedule 1 milyon, short 60.000, HP 3, index 2,80:majority 50.000×3+10.000×3,45=**184.500 dolar**, minority**168.000**.5.000 Dth small-balance kuralı ve price window ayrıca uygulanır. Elektrik dengesizlik yön katsayısına ekonomik benzerlik var; zaman tabanı aylık.

[EPNG§10.3](https://pipeline2.kindermorgan.com/Documents/PDFView.aspx?code=EPNG&fname=EPNG_EntireTariff.pdf) **[B]**:

$$
Q_{cash}=[|I|-\theta Sch]^+,\quad \theta=0{,}05/0{,}03/0\text{ carry yaşına göre}
$$

%2 üstü imbalance'da pipeline alacağı$\max(p_1,p_2)$, shipper alacağı$\min(p_1,p_2)$; diğer uygun durumda ortalama kullanılır. Schedule 1 milyon, borç 80.000, threshold %5→30.000 cash,50.000 carry; p 1=2,50, p 2=2,90. Threshold üstü miktar ayrıca katmanla fiyatlanır (§10.3(d), yürürlük 2017-04-01, 2026-12-28'de okundu): pipeline alacağında %100/110/120/130/140, shipper alacağında %100/90/80/70/60; sınırlar %5, 10, 15 ve 20. 80.000 Dth %8'dir, yani 30.000 Dth ikinci katmandadır: 30.000×2,90×1,10=**95.700 dolar**. Aynı miktarı pipeline shipper'a borçluysa 30.000×2,50×0,90=**67.500 dolar**. Küçük tutarların ve January cash-out'un kuralları bu örneğin dışındadır. Tek bir ABD gaz katsayısı tablosu bu üç pipeline'ı temsil edemez.

#### G10. Storage intrinsic: forward spread kadar ratchet de bağlar

Ekonomik LP,$i,w,s$injection, withdrawal, inventory Dth; forward$F$\$/Dth, fees$c_i,c_w$, discount$DF$:

$$
\max\sum_tDF_t[(F_t-c_w)w_t-(F_t+c_i)i_t]
$$

$$
s_t=s_{t-1}+(1-\phi)i_t-w_t,\quad0\le s_t\le S^{max},\quad s_0=s_T=0
$$

$$
i_t\le I_0-\alpha s_{t-1},\quad w_t\le W_0+\beta s_{t-1}
$$

Akış sınırları ayrıca $i_t,w_t≥0$ içerir. Bu örnekte $DF_t=e^{-0{,}05t/12}$; $t=1,\ldots,12$, her ayın sonuna continuous discount uygulanır.

Rate inputs[TGPFSMarketAreasheet61,effective2026-04-01](https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf) **[B]**:injection/withdrawal 0,0087\$/Dth, fuel 1,04%, space 0,0159 monthly, deliverability 1,1643 monthly. **Ratchet eğrisi ve forward curve temsilîdir**, tariff'e ait sayılmaz.

Nisan 2027–Mart 2028 forward fiyatları 2,60/2,62/2,75/2,90/2,92/2,90/2,95/3,30/3,90/4,20/4,05/3,45. Capacity 1 m Dth, I0250.000, alpha 0,125, W0100.000, beta 0,35, rate 5%. Hi GHS:ilk 6 ay injections 250.000/219.075/191.975,422/168.228,063/38.585,599/142.645,213; sonra Oct–Nov hold 1 m, Dec–Mar withdraw 450.000/292.500/190.125/67.375. Toplam injection**1.010.509,30**, fuel 10.509,30. PV**1.076.868 dolar**; fixed space 190.800+deliverability 209.574=400.374→net**676.494**. Aylık rate, injection limit ve inventory ayrı birimlerdir; 15.000 Dth/gün deliverability fixed fee'si ile LP'nin monthly ratchet'ı aynı parametre sayılmaz.

October/November capacity dual'leri dejeneredir; tek bir directional step'e göre 0,2805/0,5128'i kesin aylık shadow value olarak raporlamak yanlıştır. Bütün aylarda 1 Dth capacity artışının toplam directional value'sı yaklaşık**0,7933 dolar** daha sağlamdır. Kamu stocks kaynağı EIA WNGSR'dir; forward curve çoğunlukla ücretlidir, lease value yayımlanmaz. Türkiye'de`ng-tr-stock-amount`pipeline **linepack**'idir; underground storage WNGSR ile birleştirilmez.

#### G11. Rolling intrinsic ve spread option

Her ay remaining curve ve inventory ile G10 LP'si tekrar çözülür, ilk ay kararı uygulanır:

$$
V_{RI}=E\sum_tDF_t[(F_t^{(t)}-c_w)w_t-(F_t^{(t)}+c_i)i_t],\quad V_{ext}=V_{RI}-V_I
$$

Temsilî pricing measure altında iki faktörlü lognormal forward model:

$$
F_T^{t+\Delta}=F_T^t\exp\{\sigma_se^{-\kappa\tau}\sqrt\Delta Z_1+\sigma_l\sqrt\Delta Z_2-\tfrac12(\sigma_s^2e^{-2\kappa\tau}+\sigma_l^2)\Delta\}
$$

$\Delta=1/12$yıl,$\tau=T-t$yıl,$Z$bağımsız normal değişkenler,$\sigma$yıllık volatility. Model negatif fiyatları içermeyen bir heuristic'tir, optimal stochastic control garantisi yoktur. Önceki araştırmada sigma_s 0,90; kappa 1,5; sigma_l 0,20; seed 20261101; 3.000 antithetic pair:RI**1.159.038±8.106 standarderror**, extrinsic yaklaşık**82.170 dolar**. Denetimin bağımsız seed 777 ve 1.500 pair ile çalıştırması 1.154.933±11.345 ile istatistiksel olarak uyumluydu. Bu tur Monte Carlo simülasyonu tekrarlanmadı; sonuç önceki araştırma ve denetimin kanıtı olarak tutuldu, yeni ölçüm sayılmadı. [Lai/Margot/Secomandi](https://doi.org/10.1287/opre.1090.0768) ve[Boogert/deJong](https://doi.org/10.3905/jod.2008.702507)bibliographicrecords görülmüştü; paper text okunmadığından yöntem dayanağı **[İ]**.

Kirk H10 formülünde buy-side$F_1=2,90$, sell-side$F_2=4,20$, cost$K=c_i+c_w+\phi F_1=0,04756$; sigma 0,45/0,60, rho 0,70, T0,75, r 5%→**1,3198\$/Dth**; K0Margrabe**1,3561**. Discountedintrinsic**1,2063**, timevalue**0,1134**. Bir spread option ratchet ve volume limitini atladığı için tam storage lease'inin value'sı değildir. VGP forward strip aynı intrinsic problemine girdi olabilir; gerçek market depth gösterilmedi.

#### G12. WNGSR ve LNG netback

[EIAWNGSR,2026-10-29yayını](https://ir.eia.gov/ngs/ngs.html) önceki canlı testinde week ending 2026-10-23 stocks 3.724 Bcf, önceki hafta 3.644, five-year 3.686 **[C]**. Netchange**+80**,5-yearsurplus**38 Bcf**. Implied flow reclassification düzeltmeleri içerebilir; her hafta$stock_t-stock_{t-1}$ile aynı olması zorunlu değildir. Bu bir survey estimate'tir, tariff inventory statement'ı değildir.

LNG FOB contract'ının sade formu$P_{FOB}=\alpha HH+\beta$. [CheniereSPAannouncement](https://lngir.cheniere.com/news-events/press-releases/detail/348/cheniere-signs-long-term-sale-and-purchase-agreements-to)index ve fixed fee'yi doğrular **[B]**, **%115 alpha'yı doğrulamaz**. EIA/DOE August 2026 average FOB 7,63, HH 2,78 ve varsayılan alpha 1,15→impliedbeta**4,433\$/MMBtu**. Bu ortalama, imzalanmış SPA'nın fixed fee'sini belirlemez; spot ve commissioning satışlarını içerir.

Netbackmodeli:

$$
d_L=km/(v_L×44{,}448),\quad T_{round}=d_L+d_B+d_{port},\quad y=1-bd_L-heel
$$

$$
Freight=(Charter×T_{round}+Canal)/V_{loaded},\quad
Netback=(P_{DES}-Regas)y-Freight
$$

$v$knots,44,448 km/gün/knot;$b$günlük boil-off oranı,$heel$fraction; charter\$/gün, VMMBtu. Doğrusal kayıp yaklaşımı temsilîdir; gerçek voyage boil-off, fuel consumption ve heel kuralları sözleşmeye bağlıdır. [NETL2019Exhibits5-9/5-10](https://www.energy.gov/sites/prod/files/2019/09/f66/2019%20NETL%20LCA-GHG%20Report.pdf)route/speed anchors **[B, eski]**; 174.000 m³×%98×23 MMBtu/m³=**3.921.960 MMBtu**loadedvarsayımı. Laden 19,5/ballast 20,9 knots, heel 2,5%, boiloff%0,1/gün, port 4 gün, charter 60.000/gün, regas 0,40; Rotterdam 8.990 km, canal 0, Asia 18.544 km, canal 1 m. Destination 14,74/15,56 **2026H1 average**, same-dayquote'değil.

| Route | Laden gün | Round-trip gün | Yield | Freight \$/MMBtu | Netback |
|---|---:|---:|---:|---:|---:|
| Gulf–Rotterdam | 10,3722 | 24,0497 | 0,964628 | 0,367925 | **13,46484** |
| Gulf–Shanghai, Panama | 21,3952 | 45,3573 | 0,953605 | 0,948871 | **13,50778** |

HH 2,78 ve varsayılan alpha 1,15 ile Europe break-even$P^*=(1,15HH+Freight)/y+Regas=$**4,09565**. Fixed beta zaten sunk ise lift decision Netback>alpha HH; contract fee'nin iptalde ödenmesi bu örneğin varsayımıdır. Asia'nın 0,82 destination premium'unun net farkı yalnız**0,04294**. Cargo choice, fixed fee ve full-project profit aynı hesap değildir. Kamu DOE terminal FOB averages ve EIA price articles girdileri sağlar; JKM/TTF/GCM fixing ve forward lisansları ayrıdır. Türkiye'ye Rotterdam rotası yakıştırılarak kesin LNG netback hesaplanmadı.

#### G13. Gaz fiyatı power offer'ına nasıl girer

H8'deki spark/IHR'e bir gerçek gözlem:2026-11-01 fetch'inde EIA Algonquin 1,50 ve Mass Hub 38,13→gross spark HR 7'de**27,63 dolar/MWh**, IHR**25,42 MMBtu/MWh**. Bu oran gerçek CT verimi değildir; fiyatların tek bir plant fuel point'ini temsil etmediğini, carbon, VOM ve diğer marginal fuel etkilerini de içerdiğini hatırlatır. Snapshot'ın kendi tarih satırı yoktu; yan tablolardan muhtemel 2026-10-30 delivery tarihi çıkarıldı, kesin tarih sunulmadı.

[ISO-NE2025AMRTable4-2](https://www.iso-ne.com/static-assets/documents/100035/2025-annual-markets-report.pdf) **[B]**:2025DAon-peak LMP80,69(FERPdahil), gas 6,27, spread fit'indenfuel+carbon 7,58. Carbon-adjusted IHR80,69/7,58=**10,64485**; HR 7,8 spark**21,566 dolar/MWh**. Emissions allowance 22,38\$/short-ton×EIA 116,65 lb/MMBtu/2.000=**1,3053135\$/MMBtu**; fit'ten 1,31 çıkması yuvarlatılmış girdilerden gelir.2024'ün 46,62LMP'sineartış**34,07**, not 16'daki 34,05 değil. Gazartışı 3,21'leorantı**10,6137 dolar/MWhper\$/MMBtu**; FERP değişikliği ve ortalamaların kullanılması yüzünden bu oran nedensel katsayı olarak gösterilemez.

[PJM M15 Rev. 50, effective 2026-12-01, §1.7.4, §2.2.3, §2.3.2, §2.9](https://www.pjm.com/-/media/DotCom/documents/manuals/m15.pdf) **[B]**, 2026-12-28'de okundu:

$$
HR_{inc}=(HeatInput_i-HeatInput_{i-1})/(MW_i-MW_{i-1}),\quad
Offer=HR_{inc}PF\,FuelCost+MaintenanceAdder+OperatingAdder+OpportunityAdder
$$

$$
Adder_{10\%}=\begin{cases}\min(0{,}10Offer,100,2.000-Offer)&Offer<2.000\\0&Offer\ge2.000\end{cases}
$$

Heat input MMBtu/saat, MW'a bölünür→MMBtu/MWh; PF actual/theoretical fuel-burn oranıdır. H2'nin 2.220@300MWve 4.900@700MWnoktaları→incremental**6,70**, full-load average 7,0 değildir. PF 1,02, fuel 1,34+delivery 0,30, adders 2+0,5→offer**13,70776**, %10 sonrası**15,078536 dolar/MWh**. M15 Rev. 50 (yürürlük 2026-12-01, PDF s. 24, 27) adder'ları hâlâ §2.2.3'teki toplam fuel cost'un içine koyar ve §2.3.2 formülünde yeniden ekler; §2.2.4 onları bir kere sayar, bu örnek de öyle yapar. Gerçek Fuel Cost Policy, metered heat curve ve offer eligibility gerekir.

Tek bus dispatch LP'si$\min\sum c_ip_i$, $\sum p_i=L$, $0\le p_i\le\bar p_i$; balance duali LMP'dir. Örnekte iki unit: 600 MW@20,400 MW@50, yük 800→dispatch 600/200, LMP**50**. İki ayrı bus'ın gazı 1,34/6,27 ve HR 7, VOM 2 ise, kısıt varlığında local cost**11,38/45,89**olabilir. LMP/gaz oranından network rent'i çıkarmadan“marjinalheat-rate”çıkarılamaz.

Fuel switch, carbon/VOMhariç$P_g^*=(HR_{oil}/HR_{gas})P_{oil}$. [EIAfactors](https://www.eia.gov/environment/emissions/co2_vol_mass.php)'dendenetim 22,45/163,45=**0,137351 MMBtu/gal**türetti **[B]**; 0,1387 hafıza girdisi düzeltildi.4,66\$/gal→**33,92771\$/MMBtu**. Oilsteam HR 10,319/gas 7→switch**50,01429**; oil CT13,145→**63,71139**. October 2026 oil quote'unu January Fern yakıtı gibi kullanmak yanlıştır; burada yalnız temsilî fuel-switch hesabıdır.

#### T13. GRF, GGF ve VGP opening price

[PUE,2023-12yayımı](https://www.epias.com.tr/wp-content/uploads/2023/12/Organize-Toptan-Dogal-Gaz-Satis-Piyasasi-Isletim-Usul-ve-Esaslari-PUE.docx),[VGPUE§10.3–10.4](https://www.epias.com.tr/wp-content/uploads/2023/12/Vadeli-Dogal-Gaz-Piyasasi-Isletim-Usul-ve-Esaslari-VGPUE.docx) **[B]**:

$$
GRF_G=\frac{\sum_{i\in[G-1\,08:00,G+1\,08:00)}p_iq_i}{\sum_iq_i},\quad
BF=RF(0{,}7BrentRatio+0{,}2TTFRatio+0{,}1HHRatio)FXRatio
$$

GRF'nin late GEF session trade'lerini dışarıda bırakan penceresi önemlidir; işlem yoksa önceki yedi GRF ortalaması fallback'tir. Price TL/1.000 Sm³, volume aynı birimde.21.000×120; 21.100×80; 21.200×50; 20.900×40→**21.048,27586GRF**. GEF19.500×30 eklenincefull AOF**20.903,125**. RF21.800, ratios 1,03/1,08/0,96, FX1,02→**22.969,788 TL/1.000 Sm³**. BF bir opening reference'tır, gerçek trade price veya forward prediction değildir.

GGF yeterli match volume olduğunda quantity-weighted trades kullanır. Thin market'te resting orders için 300/600 saniye eligibility ve previous GGF fallback adımları, ardından overlapping contracts için QP consistency ayarları vardır. Tam ağırlık/matris tablosu kaynak notunda çalıştırılmadığından “exact QP”diye yeniformülverilmedi. `ng-drp`,`ng-spot-prices`,`ng-wrp`,`ng-vgp-ggf`çıktı kanalları. ABD private index'iyle aynı veri üretim süreçleri değildirler.

#### T14. Türk gas transmission, imbalance ve BAST

[EPDKDecision14197,effective2026-01-01](https://www.botas.gov.tr/uploads/dosyaYoneticisi/142369-2026-iletim-tarifeleri.pdf),[ŞİD§2.8,§3.3,§14](https://www.botas.gov.tr/uploads/sayfaResim/191307-d_21122023_12275_kk.doc) **[B,2023 consolidated ŞİD; sonraki bütün amendment'lar taranmadı]**:

$$
Bill=(EntryRate+ExitRate)ReservedCapacity×Days+ServiceRate×Flow×Days
$$

Entry 0,009382, exit 0,259986 TL/Sm³-gün, service 0,332063 TL/Sm³.1 m Sm³/günreservation,850.000 flow,30 gün→capacity**8.081.040**, service**8.467.606,50**, toplam**16.548.646,50 TL**, VAT hariç. Kışın actual 1,2 milyon ve reserved 1 milyon için$D×\min(T/R,4)×ExitRate×(T-R)$,$D=1,5$→**93.594,96TLoverrun**. Exit rate'inin uygulanması main-exit varsayımıdır; entry/export özel rate'leri ayrıca uygulanır.

Daily DI = entry−exit, Sm³; short DGAF öder, long DGSF alır. BOTAŞ additional-balancer trade yapmadıysa veya yalnız locational trade varsa$DGAF=1,05GRF$,$DGSF=0,95GRF$; ilgili additional trade varsa:

$$
DGAF=\max(1{,}05GRF,IDAF),\quad DGSF=\min(0{,}95GRF,IDSF)
$$

2026-10-31GRF21.050 TL/1.000Sm³önceki canlı testinden **[C]**. Base DGAF**22.102,50**, DGSF**19.997,50**.200.000Sm³short→**4.420.500 TL**; long→**3.999.500**. **1.000'e bölme**field unit'i yüzünden gerekir. İki tarafın aynı miktardaki net makası**421.000 TL**. IDAF23.000/IDSF19.000 örneğindeprices 23.000/19.000'egenіşler.50.000Sm³noncompliance üzerine%50DGAF→**552.562,50 TL**, normal imbalance'a ek. Instructioncredit$\min(|DI|,Instruction)×(DGAF-DGSF)$uygun durumda 200.000Sm³için**421.000 TL**.

BAST, operatörün balancing'den kâr/zarar etmemesi için imbalance receipts−payments−net balancing cost'un tariff'te tanımlanan katılımcılara dağıtımıdır; bu ifade tam charge-type denklemi yerine muhasebe özetidir. Yukarıdaki 421.000 TL, balancing costs öncesi residual'dır, tamamının aynı anda ödeneceği garanti edilmez. [EPİAŞgas settlement açıklaması](https://www.epias.com.tr/spot-dogal-gaz-piyasasi/piyasa-surecleri/surecler/uzlastirma/) **[B]**, işlem yapılan gün ve market share bazını verir. Kamu`ng-balancing-price`,`imbalance-amount`,`bast`; TGT gerektiren kalemler önceki turda canlı çağrılmadı. Türk elektrik SBDT'siyle aynı neutrality amacını taşır; TGP annual Net Cashout Balance ile aynı takvim veya allocation değildir.

#### T15. PTF ile gazı aynı enerji birimine getirmek

$1.000Sm³=10,64MWh_{thermal}$ referansıyla:

$$
G_{TL/MWhth}=Price_{TL/1000Sm^3}/10{,}64,\quad IHR_{thermal}=PTF/G,\quad
Spark=PTF-G/\eta
$$

Bu referans GCVısıl değeridir; gerçek contract veya calorific value farklıysa aynı conversion kullanılmaz.2026-10-31GRF21.050→**1.978,38346 TL/MWhth**; 2026-04-04BOTAŞpower 18.000→**1.691,72932**.2026-11-01PTFortalaması 2.856,96 ilegross IHR**1,44409/1,68878MWhth/MWhe**; verim%50 varsayımında fuel cost**3.956,7669/3.383,4586 TL/MWh**, VOM, start ve transport hariç. İki fiyat ayrı günlere ve erişim koşullarına aittir; bu, plant'in gerçek profit'i değildir. June 2026 capacity DMB 3.283,50/BOTAŞ1.691,72932→thermal input**1,940914**, implied efficiency**%51,5221**; DMB tamamen fuel değilse bu çıkarım yaklaşıktır. Kamu PTF, GRF, BOTAŞ tariff ve TEİAŞ parameter files girdileri sağlar; eptr 2'dentekbir“gerçeksantralspark”serisiçıkmaz.


### Hesap kapsamı ve doğrulama sınırı

Bu raporun iki yazım aşaması vardı: sistemler ve hesaplar. Hesap yazımı settlement sonunda durmuştu. 2026-11-02'de kalan beş konu, korunmuş araştırma ve denetim notlarından tamamlandı. İlk sistem araştırmasının 2026-11-01 erişim sonuçları aşağıdaki bölümde aynen durur; bu kurtarma turu, 523 URL'nin tamamını yeniden sınamadı.

| Araştırma | Rapordaki hesaplar | Kanıtın sınırı |
|---|---|---|
| 00 ve 10: clearing, LMP, Türkiye tabanı | F1–F21, T1–T3 | Eski bölümler korundu; 17 numaralı denetimin düzeltmeleri esas |
| 11: settlement ve uplift | S1–S27, T4–T7 | Kamu fiyatları özel unit hesabını tek başına çoğaltmaz |
| 12: rezerv, regulation, DR | R1–R12, T8–T9 | ERCOT'un ASDC ve rezerv settlement metni 2026-12-28'de okundu; DA AS ödemesi hâlâ izleyici raporuna dayanır. ERCOT, CAISO ve ISO-NE regulation ayrıntıları açık |
| 13: kapasite ve güvenilirlik | K1–K10, T10 | FRR posting ve PJM penalty-rate kaynağı çelişkileri saklandı; California/SPP eksikleri işaretli |
| 14: haklar, virtual, hedge, PPA | H1–H12, T11 | Funding, schedule cap, degenerate awards ve off-peak yorum sınırı ayrı |
| 15: tarifeler ve teşvikler | U1–U12, T12 | Tariff vintage ve class'a bağlı; bütün eyalet ve vergi eligibility durumlarını kapsamaz |
| 16: gaz ve yakıt | G1–G13, T13–T15 | Pipeline'a özgü; Henry Hub final settlement'ı ve S&P index yöntemi 2007–2016 tarihli metinlerden, güncel CME ve S&P metinleri okunamadı |

Yeni hesaplarda yazılı girdilerin aritmetiği için **205 kontrol** geçti. Bunlara beş reserve rejiminde dual/finite-difference kontrolü, MISO'nun yayımlanmış kıtlık örneği, iki ASDC çözümü, ratchet'lı storage ve küçük net-billing battery LP'si dahildir. Yeni beş bölümde **617 LaTeX ifadesi** KaTeX ile render edildi. Ayrı bir turda önceki bağımsız denetimin aritmetik ve LP/DP script'leri de yeniden çalıştırıldı; not 13'teki bilinen, bu rapor örneğinde kullanılmayan Area2 yuvarlama farkı ayrıca kayıtlıdır. Yeniden çalıştırılmayan rolling-intrinsic Monte Carlo sonucu G11'de tarihsel araştırma sonucu olarak etiketlendi. Bu kontroller formülün piyasanın güncel hukukî kuralı olduğunu veya özel bir faturayı eksiksiz kopyaladığını kanıtlamaz.

Tekrarlanabilir kontrol kodu ve kapsam kaydı [kurtarma notundadır](../../docs/handoff/eptr-recovery.md). Birincil metin açılamadığında o boşluk formülle doldurulmadı: ERCOT'un RUC, Set Point Deviation, RENA ve CRR charge type'ları (enerji ve rezerv settlement'ı 2026-12-28'de okundu), CAISO'nun charge type'ları, SPP deficiency dolar formülü, GGF'nin tam QP ağırlıkları, utility'ler arası bütün rider'lar ve private index kuralları ayrıca tamamlanmalıdır. Bunlar tamamlanmış yazının açık doğrulama sınırlarıdır.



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

ERCOT 2025-12-05'te RTC+B ile, MISO 2025-12-12'de JSON geçişiyle, ISO-NE 2026-03-31'de [prompt capacity](https://www.iso-ne.com/static-assets/documents/100033/er26-925-000.pdf) ile, SPP 2026-04-01'de `SWPW` ile kırıldı **[B, C]**. ERCOT'un 2026-08-28 `Capped*` kolonları, MISO'nun 2026-10-22 sertifika değişikliği ve CAISO'da EDAM ile gelen yeni OASIS grupları istemci changelog'undan tarihlenir **[İ]**. Bu tablo eptr2'nin `pre_2026`, `26_01` ve `26_02` dönemlerinin ABD karşılığını gerektirir: her operatör için tarihli bir piyasa tasarımı takvimi. Çok yıllı boru hattı bu tarihleri tanımadan doğru çalışmaz.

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
