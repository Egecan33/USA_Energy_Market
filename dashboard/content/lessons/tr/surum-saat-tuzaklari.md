---
id: surum-saat-tuzaklari
track: veriye-dokunma
title: "Run, sürüm ve saat tuzakları"
minutes: 20
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: []
sources:
  - title: "MISO BPM-002: Energy and Operating Reserve Markets, r27, effective 2026-09-30"
    url: "https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip"
    section: "§5.1 ex-ante ve ex-post; §9.1 doğrulama ve yeniden hesap; §9.1.4, §9.1.5.1 saatlik ağırlık, eksik aralık"
  - title: "MISO BPM-005: Market Settlements, r29, effective 2026-07-12; aynı pakette MS-OP-029, r61, effective 2026-11-11"
    url: "https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip"
    section: "§2 S7, S14, S55, S105; §2.20.5, §5.1.1 dispute ve resettlement sınırları; §3.1.1 salı faturası; MS-OP-029: RT_LMP_EN_INT"
  - title: "MISO BPM-010: Network and Commercial Models, r22, effective 2026-03-31"
    url: "https://cdn.misoenergy.org/BPM-010%20Network%20and%20Commerical%20Models49557.zip"
    section: "§4.2 CPNode başlangıç tarihi; §5.1 üç aylık model takvimi"
  - title: "MISO Market Reports, 20261101_da_expost_lmp.csv"
    url: "https://docs.misoenergy.org/marketreports/20261101_da_expost_lmp.csv"
    section: "Dosya başlığı: All Hours-Ending are Eastern Standard Time (EST); 24 sütun; 2026-12-28'de okundu"
  - title: "MISO Market Reports sayfası"
    url: "https://www.misoenergy.org/markets-and-operations/real-time--market-data/market-reports/"
    section: "Fiyat düzeltme paketleri, July 15 2026 Pricing Correction dahil; prelim ve final dosya damgaları; 2026-12-28'de okundu"
  - title: "MISO KA-01489: Data Exchange FAQ"
    url: "https://help.misoenergy.org/knowledgebase/article/KA-01489/en-us"
    section: "Prelim ve final yayın zamanları"
  - title: "PJM Manual 11: Energy & Ancillary Services Market Operations, Rev. 138, effective 2026-12-01"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf"
    section: "§2.10, §2.11 fiyat doğrulama ve yeniden hesap"
  - title: "PJM Operating Agreement, Schedule 1, ER26-3759-000, effective 2026-12-01"
    url: "https://www.pjm.com/pjmfiles/directory/merged-tariffs/oa.pdf"
    section: "§1.10.8(e) fiyat düzeltme süreleri, PDF s. 303-304"
  - title: "PJM Data Miner 2 API Guide"
    url: "https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf"
    section: "Sürüm 15, 2026-02-10: row_is_current, version_nbr; arşiv süzgeçleri; pnode feed'i"
  - title: "PJM Data Miner 2 Release Notes"
    url: "https://www.pjm.com/markets-and-operations/etools/data-miner-2/data-miner-2-release-notes.aspx"
    section: "Release 18.05 (2018) aylık yayın; release 25.11 (2025-11-19) ifade değişikliği"
  - title: "PJM Manual 28: Operating Agreement Accounting, Rev. 105, effective 2026-12-01"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf"
    section: "§3.9 load reconciliation; §12.1 meter hatası, iki yıl"
  - title: "PJM Manual 29: Billing, Rev. 32, effective 2025-05-21"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m29.pdf"
    section: "§1.1 haftalık ve aylık fatura"
  - title: "PJM, LMP Model Information"
    url: "https://www.pjm.com/markets-and-operations/energy/lmp-model-info.aspx"
    section: "Bus Model Updates: 2026 tarihleri; 2026-12-28'de okundu"
  - title: "SPP Integrated Marketplace Protocols 121, 2026-11-03"
    url: "https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip"
    section: "§3.1.1 dispatch ve pricing çözümü; §7.2.1 fiyat düzeltme; §4.5.11 settlement statement"
  - title: "SPP Markets Public Data Guide v36, 2026-09-17"
    url: "https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip"
    section: "DST dosya adları, GMT sütunu, ESTIMATED_PRICES_YYYYMM.csv"
  - title: "NYISO Market Services Tariff"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "§2.18, §4.4.1 RTC; Attachment B §17.1 fiyat hangi run'dan gelir; Attachment E §20.1-20.3 fiyat düzeltme; §7.2, §7.4.1 fatura ve inceleme; 2026-12-07 belgesi"
  - title: "ISO-NE Market Rule 1, Section III"
    url: "https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf"
    section: "III.2.9A(a), III.2.9B fiyat kesinleşmesi; III.3.6, III.3.7 meter ve düzeltme sınırı; 2026-11-01 damgalı belge"
  - title: "ISO-NE Billing Policy"
    url: "https://www.iso-ne.com/static-assets/documents/2017/09/sect_i_ex_id.pdf"
    section: "§2.1 saatlik kalemler, pazartesi ve çarşamba; §2.2 aylık fatura, resettlement"
  - title: "ISO-NE WW_DALMP_ISO_20261101.csv"
    url: "https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261101.csv"
    section: "30,175 satır, 25 saat, 02X etiketi; 2026-12-28'de okundu"
  - title: "ISO-NE WW_DALMP_ISO_20260308.csv"
    url: "https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20260308.csv"
    section: "27,853 satır, 23 saat, 03 etiketi yok; 2026-12-28'de okundu"
  - title: "ERCOT EWS Document Revisions"
    url: "https://developer.ercot.com/applications/ews/Document%20Revisions/"
    section: "2026-R7, 2026-07-30: SOGLMPsPC, DSTFlag yerine RepeatedHourFlag; 2026-12-28'de okundu"
  - title: "ERCOT ürün sayfaları: NP6-788-CD, NP6-905-CD, NP4-190-CD"
    url: "https://www.ercot.com/mp/data-products/data-product-details?id=NP6-788-CD"
    section: "Display Duration 5, 7 ve 31 gün; başka bir ağdan 2026-12-28'de okundu"
  - title: "NYISO MIS, P-2A dizin sayfası"
    url: "https://mis.nyiso.com/public/P-2Alist.htm"
    section: "Son on günün günlük CSV dosyaları; başka bir ağdan 2026-12-28'de okundu"
  - title: "ERCOT Public API OpenAPI spec"
    url: "https://github.com/ercot/api-specs/blob/main/pubapi/pubapi-apim-api.json"
    section: "NP4-196-M, NP4-197-M düzeltme ürünleri; tekrar bayrağının üç adı; 2026-12-04 sürümü"
  - title: "gridstatus CHANGELOG, commit e464ba1"
    url: "https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md"
    section: "2026 saat ve DST düzeltmeleri, PJM düğüm geçmişi, PJM Data Miner önbelleği, 2026-11-01 kaydı"
  - title: "gridstatus CHANGELOG, main, commit fc02dee"
    url: "https://github.com/gridstatus/gridstatus/blob/fc02dee6f6d1ea5b3caa5ad3530610c225077513/CHANGELOG.md"
    section: "v.Next altındaki düzeltmeler; REPORT_GENERATED'ın UTC olması; son yayın 0.37.0; 2026-12-28'de okundu"
  - title: "gridstatus kaynak kodu, commit e464ba1"
    url: "https://github.com/gridstatus/gridstatus/tree/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus"
    section: "pjm.py, miso.py, ercot.py, nyiso.py, isone.py, caiso/caiso.py, caiso/caiso_constants.py. CAISO run kodları için ikincil kaynak"
  - title: "Grid Status: Publish Time"
    url: "https://docs.gridstatus.io/developers/concepts/publish-time.md"
    section: "publish_time gramerı: latest, latest_before, window"
  - title: "Grid Status: LMP Dataset Overviews"
    url: "https://docs.gridstatus.io/data-guides/lmp-dataset-overviews.md"
    section: "Run ve veri seti eşlemesi"
  - title: "BPA, EIM 101 Workshop, 2018-09-13 (ikincil kaynak, CAISO advisory aralıkları)"
    url: "https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20180913-september-13-2018-eim-101-workshop.pdf"
    section: "FMM ve RTD advisory aralıkları"
  - title: "CAISO Tariff, Section 11, Settlements and Billing, 2026-07-22"
    url: "https://www.caiso.com/documents/section-11-california-iso-settlements-and-billing-as-of-jul-22-2026.pdf"
    section: "§11.29.7.1, s. 169 statement takvimi; §11.29.7.3.2, s. 171-172; §11.29.7.4, s. 172-173 eski takvim; §11.29.10, s. 189 fatura; §11.5, s. 32. Başka bir ağdan 2026-12-28'de okundu"
  - title: "CAISO Tariff, Section 34, Real-Time Market, 2026-05-01"
    url: "https://www.caiso.com/documents/section-34-real-time-market-as-of-may-1-2026.pdf"
    section: "§34.2.1, s. 8; §34.2.2, s. 9; §34.4, s. 12: HASP fiyat ve miktar. Başka bir ağdan 2026-12-28'de okundu"
  - title: "CAISO Tariff, Section 35, Market Validation and Price Correction, 2026-05-01"
    url: "https://www.caiso.com/documents/section-35-market-validation-and-price-correction-as-of-may-1-2026.pdf"
    section: "§35.2, s. 2 düzeltme pencereleri; §35.3, s. 2-4 istisnalar. Başka bir ağdan 2026-12-28'de okundu"
  - title: "CAISO Tariff, Section 33, Extended Day-Ahead Market, 2026-09-11"
    url: "https://www.caiso.com/documents/section-33-extended-day-ahead-market-as-of-sep-11-2026.pdf"
    section: "§33.35, s. 96: 10 iş günü, en çok 180 gün. Başka bir ağdan 2026-12-28'de okundu"
  - title: "CAISO Tariff, Section 29, Energy Imbalance Market, 2026-09-11"
    url: "https://www.caiso.com/documents/section-29-energy-imbalance-market-as-of-sep-11-2026.pdf"
    section: "§29.35, s. 96: 10 iş günü, en çok 90 gün. Başka bir ağdan 2026-12-28'de okundu"
  - title: "ERCOT Nodal Protocols, Section 9, Settlement and Billing, 2026-12-01"
    url: "https://www.ercot.com/files/docs/2023/06/01/09-120126_Nodal.docx"
    section: "§9.2.4, §9.5.4, §9.5.5, §9.5.8, s. 9-5 ve 9-15 ile 9-18: statement takvimi. Başka bir ağdan 2026-12-28'de okundu"
  - title: "ERCOT Nodal Protocols, Section 4, 2026-12-01"
    url: "https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx"
    section: "§4.5.2(5) ve (6), s. 4-92 ve 4-93: day-ahead fiyatın kesinleşmesi. Başka bir ağdan 2026-12-28'de okundu"
  - title: "ERCOT Nodal Protocols, Section 6, 2026-12-01"
    url: "https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx"
    section: "§6.3(5) ve (7): real-time fiyatın kesinleşmesi. Başka bir ağdan 2026-12-28'de okundu"
  - title: "BPA, Energy Imbalance Market Business Practice, Version 5, 2023-05-30 (ikincil kaynak, CAISO dispute günleri)"
    url: "https://www.bpa.gov/-/media/Aep/transmission/business-practices/tbp/eim-bp.pdf"
    section: "H.4, PDF s. 19-20: statement ve dispute günleri"
quiz:
  - q: "MISO'nun 2026-07-15 tarihli day-ahead dosyasında HE18 var. ISO-NE'nin aynı tarihli dosyasında aynı zaman dilimini hangi etiket gösterir?"
    choices:
      - "HE17"
      - "HE18"
      - "HE19"
      - "HE20"
    answer: 2
    why: "MISO başlangıcı d + 17 + 5 = 22:00 UTC eder. ISO-NE yazın EDT kullanır, HE k başlangıcı d + (k − 1) + 4 eder. 22 = k + 3 denkleminden k = 19 çıkar. Etiketleri düz birleştirirsen 2026'da 8,760 saatin 5,711'inde komşu saatleri karşılaştırırsın."
  - q: "Doğu'da prevailing saatle yayın yapan beş dakikalık bir feed, 2026-03-08 günü tek bir düğüm için kaç satır vermelidir?"
    choices:
      - "276"
      - "288"
      - "292"
      - "300"
    answer: 0
    why: "Gün uzunluğunu UTC'de ölç: 03-08 05:00 ile 03-09 04:00 arası 23 saattir. 23 × 12 = 276. 288 normal gündür, 300 ise 2026-11-01 gibi 25 saatlik gündür. Satır sayısını sabit yazan bir kalite kontrol bu iki günde yanlış alarm verir ya da eksik veriyi kaçırır."
  - q: "Bir aralığın fiyat sürümleri: v1 08-12 17:05 UTC $61.20; v2 08-13 19:00 UTC $69.35; v3 08-21 17:00 UTC $64.05. Karar anı 2026-08-20 12:00 UTC. Backtest 20 MWh için latest sorgusu kullanırsa, doğru as-of değerine göre sonucu ne kadar kayar?"
    choices:
      - "−$106.00"
      - "+$57.00"
      - "$0.00"
      - "+$163.00"
    answer: 0
    why: "Karar anında yayımlanmış son sürüm v2'dir, v3 henüz yoktur. latest v3 döndürür. Fark 20 × (64.05 − 69.35) = −$106.00. +$57.00 v1 ile v3 farkıdır ve karar anında v2 yayımlıydı. Bu hataya look-ahead denir: backtest o gün bilinmeyen bir sayıyı kullanır."
  - q: "MISO'da bir saatin statement tutarları: S7 $3,840, S14 $3,840, S55 $3,960, S105 $3,940. Bu saatten elde edilen nihai tutar nedir?"
    choices:
      - "$15,580"
      - "$3,940"
      - "$3,960"
      - "$3,840"
    answer: 1
    why: "Her statement bütün günü baştan hesaplar ve yalnız farkı faturaya yansıtır. Farklar 3,840 + 0 + 120 − 20 = $3,940 eder, bu da son statement'ın tutarıdır. $15,580 dört tam tutarın toplamıdır ve geliri dört kat şişirir."
  - q: "Bir saatte on bir aralık yayımlandı: dokuzu $30, biri $60, öteki $60. İki $60, eksik yedinci aralığın komşularıdır. MISO'nun §9.1.5 kuralıyla saatlik fiyat kaçtır?"
    choices:
      - "$32.50"
      - "$35.45"
      - "$37.50"
      - "$40.00"
    answer: 2
    why: "Eksik aralığın beş dakikası iki komşuya 2.5'er dakika olarak gider: (9 × 5 × 30 + 2 × 7.5 × 60) / 60 = $37.50. $35.45, 11 aralığın düz ortalamasıdır ve komşuların ağırlığını küçültür. $32.50, eksik aralığı sıfır sayar."
---

ABD'de bir elektrik fiyatı tek bir sayı değildir. Aynı saat için birkaç **run** (hesap koşusu) çalışır ve her biri ayrı fiyat üretir. Bu fiyat önce ön değer olarak yayımlanır, sonra kesinleşir, bazen günler sonra düzeltilir. Saat etiketi de piyasaya göre başka bir anı gösterir: MISO yıl boyu EST kullanır, ISO-NE yerel saati izler, PJM UTC alanı verir. 2026-11-01'de ABD saatleri geri alındı ve gün 25 saat sürdü. Run, sürüm ve anı saklamayan bir veri hattı hata vermez, ama yanlış saatleri karşılaştırır, backtest'e geleceği gösterir ve statement toplamını şişirir.

## Nasıl çalışır

Her fiyat kaydında dört soruyu ayrı ayrı yanıtla: **hangi run**, **hangi sürüm**, **hangi an**, **hangi düğüm**.

### Run: fiyatı hangi hesap üretti

Bir run, belirli bir veri setiyle çalışan tek bir piyasa hesabıdır. Hesap aynı aralığı birkaç kez çözer ve yalnız biri uzlaştırmaya (settlement) girer. *Ex-ante* fiyat dispatch run'ının kendisinden çıkar. *Ex-post* fiyat, aynı girdilerle çalışan ayrı bir fiyatlama run'ından çıkar. *Advisory* aralık, bir run'ın ileriye dönük bağlayıcı olmayan değeridir.

| Piyasa | Run | Yayın | Uzlaştırmaya giren |
|---|---|---|---|
| PJM | RT SCED dağıtır, LPC fiyatlar | `rt_unverified_fivemin_lmps`, sonra `rt_fivemin_hrl_lmps` | Doğrulanmış fiyat |
| PJM | IT SCED, iki saatlik bakış | `five_min_itsced_lmps` | Yok, tahmindir |
| MISO DA | SCED, sonra SCED-Pricing | `_da_exante_lmp.csv`, `_da_expost_lmp.csv` | Ex-post |
| MISO RT | UDS, sonra Ex-Post Calculator | `GetExAnteLmp`, `GetRealTimeFiveMinExPost`, `_rt_lmp_prelim.csv`, `_rt_lmp_final.csv` | Final ex-post |
| ERCOT | SCED, tipik olarak beş dakikada bir | Hosted `ercot_lmp_by_settlement_point` | Yok. 15 dakikalık Settlement Point Price girer |
| NYISO | RTC, 15 dakikada bir, 2 saat 15 dakikaya yayılan on nokta (MST §2.18; §4.4.1.1 iki buçuk saat der) | Hosted `nyiso_lmp_real_time_15_min` | RTC fiyatları advisory'dir. Yalnız bazı aralıklarda proxy generator bus'larda uzlaşır (MST §4.4.1.1, §17.1) |
| NYISO | RTD | Hosted `nyiso_lmp_real_time_5_min` | RTD |
| ISO-NE | Beş dakikalık real-time | `_prelim`, sonra `_final` | Final |
| SPP | DA, RTBM SCED | `DA-LMP-B`, `RTBM-LMP-SL`, `RTBM-LMP-B` | Fiyat pricing çözümünden, MW dispatch çözümünden |
| CAISO | `DAM`, `RUC`, `HASP`, `RTPD`, `RTM` | `PRC_LMP`, `PRC_HASP_LMP`, `PRC_RTPD_LMP`, `PRC_INTVL_LMP` | HASP değil: uzlaştırma fiyatı üretmez (tarife §34.2.1). HASP'ta kabul edilen saatlik intertie bloğunun miktarı sabit kalır, fiyatı FMM'den gelir (§34.4, §11.5). 15 dakikalık teklifin HASP programı advisory'dir, FMM onun yerini alır (§34.2.2) |

MISO'da aynı day-ahead saatinin iki fiyatı vardır. 2026-11-01 day-ahead dosyalarında 63,072 düğüm-saatin 39,963'ü (yüzde 63.4) en az yarım sent farklıydı. Bu farklı satırlarda ortalama fark $0.071, en büyüğü $2.53 idi (CLEC.HOLCRKSOL, HE16). Küçük görünür, ama yanlış dosya yanlış run demektir. Ex-post, ELMP yöntemiyle hızlı devreye giren ünitelerin fiyat oluşturmasına izin verir ve yalnız o uzlaşır (BPM-002 §5.1).

CAISO'da run kodu rapora göre değişir. Beş dakikalık run, `PRC_INTVL_LMP` içinde `RTM`, `PRC_SPTIE_LMP` içinde `RTD` adını taşır. 15 dakikalık FMM ise `RTPD`, bazen `RTM` artı `execution_type=RTPD` olur. Yani `RTM` tek başına aralık uzunluğunu söylemez. Her FMM 4 ile 7, her RTD 9 ile 13 advisory aralık yayımlar (BPA 2018, ikincil kaynak). Saklanan ileri değer kesin fiyat değildir.

### Sürüm: fiyat sonradan nasıl değişir

Her piyasa revizyonu başka bir şekilde gösterir:

| Piyasa | Revizyon biçimi | Sürüm anahtarı |
|---|---|---|
| PJM | Aynı feed'de satır sürümü | `version_nbr`, `row_is_current` |
| MISO | Ayrı dosyalar. Final gelince prelim dosyası kalkar. Final sonrası düzeltme adlandırılmış paket olarak gelir | Dosyanın `Last-Modified` değeri |
| ERCOT | Ayrı raporlar: NP4-196-M (DA), NP4-197-M (RT). Eski ve yeni değer yan yana durur | `SPP Original`, `SPP Corrected`, `Price Correction Time` |
| ISO-NE | Dosya adında `prelim` ve `final`. Sütun şeması da değişir | Dosya adı, üretim damgası |
| CAISO | `PRC_CORR_GRP` raporu düzeltilen aralıkları özetler. Fiyatın üzerine yazılıp yazılmadığı doğrulanmadı | `REPORT_GENERATED`, UTC |
| SPP | Sürüm alanı yok. Yeniden hesaplanan fiyat olağan fiyatla aynı yoldan yayımlanır (Protocols §7.2.1), Data Guide da bir işaret tarif etmez | Kendi özetin (checksum) |

PJM'de doğrulama kuralı açıktır (M11 §2.10, §2.11). Veri girişi, program ya da kayıt hatası yeniden hesap gerektirir. Bir kısıt kaydı dört LPC aralığından kısa gecikmeyle girdiyse fiyat yeniden hesaplanmaz. Dört ve üstünde hesaplanır. Otomatik kontrolü geçemeyen aralık "Price-Bounding Violation" işareti alır, ama fiyat yayımlanır ve işaret fiyatın yanlış olduğunu tek başına göstermez.

MISO'da aralık fiyatı günlük doğrulamaya kadar ön değerdir. Çalışanlar işaretlenen ve rastgele aralıkları denetler, gerekirse yeniden çözer ve çıktıyı değiştirir (BPM-002 §9.1).

Revizyon boyutu çoğu gün sıfıra yakındır. ISO-NE'de Ekim 2026'dan 10 günde prelim ve final saatlik dosyaları karşılaştırıldı: 286,059 lokasyon-saatin 2'si değişti, en büyük fark $0.11 oldu, Hub hiç değişmedi. Bu tek piyasa ve kısa bir örnektir. MISO'nun "July 15 2026 Pricing Correction" paketi gibi olaylar nadir ama büyük olabilir.

İki saat başka işler. **Fiyat düzeltmesi** yayımlanan sayıyı değiştirir. **Resettlement** ise uzlaştırma tutarını yeniden hesaplar, çoğunlukla yeni meter verisiyle ve fiyat aynı kalırken. Fiyat kamuya açıktır. Statement katılımcıya özeldir ve toplayıcıların (aggregator) sunduğu veride bulunmaz.

### Saat: etiket hangi anı gösterir

Bir zaman damgası üç bilgi taşır: saat dilimi, etiketin aralığın başı mı sonu mu olduğu, tekrar eden saatin nasıl işaretlendiği. **HE** (hour ending) etiketi saatin bitişidir: HE1, 00:00 ile 01:00 arasıdır. **EPT** ve **CPT**, Doğu ve Merkez bölgesinin o günkü yürürlükteki (prevailing) saatidir, yazın EDT ve CDT, kışın EST ve CST olur.

| Piyasa | Taban | 2026-11-01 davranışı | Birleştirme anahtarı | Kanıt |
|---|---|---|---|---|
| ISO-NE | Prevailing Eastern | 25 saat, `02X` etiketi | Yerel etiket artı tekrar bilgisi | Canlı dosya |
| MISO | Yıl boyu EST | 24 saat | Sabit −5 saat | Canlı dosya |
| PJM | UTC alanı var | `datetime_beginning_utc` | UTC | İstemci kodu |
| SPP | GMT alanı var, aralık sonu | `GMTIntervalEnd` (kısa vadeli yük ve rüzgâr tahmini dosyalarında `GMTInterval`), ikinci saat dosyalarında `d` eki | UTC | Rehber, istemci kodu |
| CAISO | GMT alanı var | `INTERVALSTARTTIME_GMT` | UTC | İstemci kodu |
| NYISO | `Time Zone` sütunu, EDT ya da EST | Sütun yoksa tekrar lokasyon bazında çıkarılır | Sütun | İstemci kodu |
| ERCOT | Tekrar bayrağı | `Hour Ending` içinde `*`, `DSTFlag`, `RepeatedHourFlag`, `repeatHourFlag` | Bayrak | İstemci kodu, API spec |

MISO'da iki saat yan yana yaşar. Day-ahead kapıları EPT ile verilir; dosya saatleri ve fiyat yayın sınırları EST'dir. MISO'nun etiketi yazın Merkez saatine eşittir, çünkü EST ile CDT aynı ofsettir. Kışın bir saat ayrılır. Canlı 13:20 EST damgası 18:20 UTC'dir ve 2026-11-01'de 12:20 CST eder.

::: dikkat
**2026'da düzeltilen hatalar.** Hepsi `gridstatus` CHANGELOG'undan, gerçek üretim hatalarıdır.

- **MISO.** Real-time beş dakikalık aralıklar beş dakika geç duruyordu. MISO aralığı bitişiyle etiketler.
- **NYISO.** Real-time LMP aralık sonuyla, day-ahead aralık başıyla etiketlenir. Limiting constraint verisi beş dakika kaymıştı. Bakımcılar bunu LBMP congestion ile 109 vakanın 108'inde eşleştirerek kanıtladı. Bir damgayı başka bir veri setiyle doğrulayabilirsin. 15 dakikalık RTC diye etiketlenen beş dakikalık RTD satırı da 05:25-05:40 gibi ızgaraya oturmayan aralık üretti.

- **PJM.** Data Miner, tekrar eden saatte verilen EPT zamanını standart saat okur. 01:00 EDT sorgusu 01:00 EST saatini döndürdü. UTC ile filtrele.
- **PJM.** Data Miner daha önce yanıtladığı bir sorguya o anki sonucu tekrar verebilir, bu yüzden tek çekimde eski ve yeni satır karışabilir. İstemci artık açık `startRow`, rastgele sayfa boyu ve çift okuma kullanıyor.
- **SPP.** 2026-11-01'de gece yarısına 24 saat eklemek günü 23:00 CST'de bitirdi. Bir sonraki yerel gece yarısını kullan.
- **SPP.** Tekrar eden saatin beş dakikalık dosyaları `0100d` ile `0155d` adını alır. Saatlik dosyada ikinci 01:00 saatinde yayımlanan `0200`, 02:00 saatindeki `0200d` adını taşır. Dosya adını saatten türetemezsin.
- **ERCOT.** `DSTFlag` adı, bus bazında LMP düzeltme raporunda 2026-09-01'den, EWS'in `SOGLMPsPC` mesajında 2026-R7'den (2026-07-30) itibaren `RepeatedHourFlag` oldu. Ad rapora göre değişir. 2026-12-04 tarihli API spec'inde `np6-788-cd` `repeatHourFlag`, `np6-787-cd` `repeatedHourFlag`, `np6-905-cd` ve `np4-190-cd` ise `DSTFlag` taşır. Yedi günlük planlı kesinti raporu 2026-11-01 için hour ending 1'i dört kez listeledi. Kod yorumu, `PublishDate` ofsetinin o saatte yanlış olabileceğini söyler. `gridstatus`'un RUC damgası düzeltmesi tam 2026-11-01'de geldi.
- **CAISO.** Birden çok sebep taşıyan düzeltme satırındaki tırnaksız satır sonu, 2026-10-13 işlem gününü içeren `PRC_CORR_GRP` çekimlerini 2026-10-23'ten itibaren bozdu. İstemci ayrıca `REPORT_GENERATED` alanını Pasifik saati sanıyordu, oysa OASIS UTC verir; her düzeltme 7 ya da 8 saat geç görünüyordu. Düzeltme feed'i de kırılabilir.

2026-12-28'de en yeni yayın 0.37.0'dı. Bu listedeki CAISO, ERCOT kesinti, limiting constraint, PJM UTC filtresi ve SPP düzeltmeleri yalnız `main` dalındaydı.
:::

### Düğüm: aynı kimlik her zaman aynı yer değildir

Düğüm kimlikleri model güncellemeleriyle değişir. PJM modeli üç ayda bir yeniler (2026: 11 Mart, 10 Haziran, 16 Eylül, 16 Aralık). `pnode` feed'i her geçerlilik penceresi için bir satır tutar: `effective_date`, `termination_date`. MISO güncellemeleri 1 Mart, 1 Haziran, 1 Eylül, 1 Aralık'ta üretime geçer. Yeni CPNode ayın ilkinde başlamak zorundadır, çünkü FTR'ler buna dayanır.

`gridstatus` eskiden yalnız etkin düğümlerle birleştirme yapıyordu ve teslim tarihinden sonra emekli olan düğümün bütün geçmişi kayboluyordu. Düzeltmeden sonra bir tarihsel saat 11,681 yerine 13,018 düğüm döndürdü. 1,337 düğüm, yani yüzde 10.3, sessizce düşüyordu. Birleştirmeyi fiyat tarihindeki geçerlilik penceresine göre yap. CAISO'da kaynak kimliği ile PNode farklı olabilir: `ARW_2_RTLSNKRD_Z1` ile `RTLSNKRD_2_Z1GNODE` aynı varlığı gösterir.

### Saklama süresi ve dosya biçimi

Geçmiş her zaman aynı yerde durmaz.

- **ERCOT.** Display Duration ürüne göre değişir: `np6-788-cd` 5 gün, `np6-905-cd` 7 gün, `np4-190-cd` 31 gün, 60 günlük disclosure 1,462 gün (ERCOT ürün sayfaları; ilk üçü 2026-12-28'de, disclosure 2026-10-22'de okundu).
- **PJM.** Arşiv sınırının gerisinde (beş dakikalık veri 186 gün, saatlik 731 gün) düğüm filtresi sunucuda çalışmaz, önce bütün veri iner.
- **NYISO.** Yalnız yaklaşık son on gün düz CSV'dir, eski günler aylık zip içindedir. 2026-12-28'de `mis.nyiso.com` üzerindeki bir LBMP dizin sayfası on günlük dosya listeliyordu: 12-19 ile 12-28 arası.
- **"Veri yok" farklı görünür.** Henüz var olmayan bir dosya için ISO-NE'nin `static-transform` adresi HTTP 200 ve 31 baytlık metin, doğrudan `histRpts` adresi ise HTTP 404 döndürür (2026-12-28'de bir teklif dosyası ve bir real-time final dosyasıyla sınandı). OASIS boş sorguda CSV yerine XML ZIP verir. ERCOT API'si Haziran ile Ağustos 2026 arasında üç üründe HTTP 200 ve `totalRecords: 0` döndürdü, oysa MIS yayını sürüyordu.

## Hesap

Ders fiyat üretmez, fiyatı doğru ana, doğru sürüme ve doğru tutara bağlar. Altı küçük formül bunu yapar.

**1. Etiketten UTC anına.**

::: formul
$$t^{UTC}_{start}=\ell-e\,\Delta-\omega(f)$$
:::

| Terim | Anlam | Birim |
|---|---|---|
| $t^{UTC}_{start}$ | Aralığın başladığı an | UTC anı |
| $\ell$ | Etiketin duvar saati değeri. HE $h$ için $d+h$ saat | yerel zaman |
| $e$ | Etiket aralığın sonuysa 1, başıysa 0 | 0 ya da 1 |
| $\Delta$ | Aralık uzunluğu | saat |
| $\omega$ | Aralık başındaki UTC ofseti: EDT −4, EST −5, CDT −5, CST −6 | saat |
| $f$ | Tekrar eden saatin ikinci geçişi mi. `02X`, `*`, `d` eki bunu söyler | 0 ya da 1 |

Yıl boyu sabit ofsetli MISO'da formül kısalır: $t^{UTC}_{start}=d+(h-1)+5$ saat. Bu, dosya başlığındaki "All Hours-Ending are Eastern Standard Time (EST)" ifadesinden gelir. ISO-NE'de $\omega$, yerel etiketten ve tekrar bilgisinden okunur. `int(hour)` kullanma, çünkü `02X` tam sayı değildir.

**2. Bir günde kaç satır olmalı.**

::: formul
$$N_d=\frac{t^{UTC}_{00}(d+1)-t^{UTC}_{00}(d)}{\Delta}$$
:::

| Terim | Anlam | Birim |
|---|---|---|
| $N_d$ | $d$ gününde bir lokasyon için beklenen satır | adet |
| $t^{UTC}_{00}(d)$ | $d$ gününün yerel gece yarısının UTC anı | UTC anı |
| $\Delta$ | Aralık uzunluğu | saat |

| Gün türü (Doğu, 2026) | Saat | Beş dakikalık | 15 dakikalık |
|---|---:|---:|---:|
| 2026-03-08, ileri alma | 23 | 276 | 92 |
| Normal gün | 24 | 288 | 96 |
| 2026-11-01, geri alma | 25 | 300 | 100 |

MISO her gün 24 saat ve 288 aralık verir. 2027'de değişim günleri 14 Mart ve 7 Kasım'dır.

**3. As-of seçimi.** Bu ifade "o anda ne biliniyordu" sorusunu yanıtlar. Yayın zamanına *vintage* de denir.

::: formul
$$v^{*}(t,c)=\arg\max_{v}\{\tau_v(t):\tau_v(t)\le c\},\qquad P^{as\text{-}of}(t,c)=P_{v^{*}}(t)$$
:::

| Terim | Anlam | Birim |
|---|---|---|
| $t$ | Fiyatın ait olduğu aralık | UTC anı |
| $v$ | Sürüm | sıra no |
| $\tau_v(t)$ | $v$ sürümünün yayın zamanı | UTC anı |
| $c$ | Karar anı, yani kesim (cut-off) | UTC anı |
| $P_v(t)$ | $v$ sürümündeki fiyat | \$/MWh |

$c=\infty$ en son değeri verir. PJM'de `row_is_current=TRUE`, Grid Status'ta `publish_time=latest` budur ve backtest'e sonradan öğrenilen bilgiyi sokar. Grid Status gramerinde `latest_before:-6 hours` $c=t-6$ saat demektir. `latest_before:-1 day@10:30:00` önceki gün 10:30'dur ve `timezone=market` ile piyasa saatine bağlanır.

Sürümün parasal etkisi:

::: formul
$$\Delta R=q\,\bigl(P_{b}(t)-P_{a}(t)\bigr)$$
:::

$q$ aralıktaki MWh, $a$ ve $b$ karşılaştırılan iki sürümdür. $P$ \$/MWh, $\Delta R$ dolardır.

**4. Beş dakikalıktan saatliğe.**

::: formul
$$\bar P_h=\frac{1}{60}\sum_{i\in I_h} m_i\,P_i,\qquad \sum_{i\in I_h} m_i=60$$
:::

| Terim | Anlam | Birim |
|---|---|---|
| $\bar P_h$ | Saatlik real-time LMP | \$/MWh |
| $I_h$ | Saatteki geçerli aralıklar | küme |
| $m_i$ | Aralığın ağırlığı: normalde 5, tek eksik aralığın yanında 7.5, art arda iki eksiğin ya da saatin eksik ilk veya son aralığının yanında 10 | dakika |
| $P_i$ | Beş dakikalık ex-post LMP | \$/MWh |

Kural BPM-002 §9.1.5'tedir. Eksik 12:25 aralığında 12:20 ve 12:30 yedişer buçuk dakika sayılır. Bir saatte 11 ya da daha az aralık başarısızsa ağırlık aynı saatteki önceki ve sonraki sağlam aralığa gider (§9.1.4). Bütün saat başarısızsa ve sistem kısıtsız, kıtlıksızsa ex-ante ex-post'un yerini alır. Kısıt varsa fiyat en iyi kaynaklardan yeniden kurulur.

Hiçbir aralık eksik değilse formül düz ortalamaya iner. Saatlik fiyat MISO'da üretici gelirini vermez: üretici beş dakikalık `RT_LMP_EN_INT` ile uzlaşır, `rt_lmp_final` ise saatliktir. Geliri beş dakikalık veriden kur.

**5. Statement farkı.**

::: formul
$$A_k=\sum_{i} q_{k,i}\,P_{k,i},\qquad \Delta A_k=A_k-A_{k-1},\qquad A_K=\sum_{k=1}^{K}\Delta A_k$$
:::

| Terim | Anlam | Birim |
|---|---|---|
| $k$ | Statement sırası, $A_0=0$ | sıra no |
| $A_k$ | $k$. statement'ın baştan hesapladığı tutar | \$ |
| $q_{k,i}$, $P_{k,i}$ | O statement'taki miktar ve fiyat | MWh, \$/MWh |
| $\Delta A_k$ | Faturaya giren fark | \$ |

Takvimler işletme gününden sayılır:

| Piyasa | Statement takvimi | Son sınır | Kural |
|---|---|---|---|
| MISO | S7, S14, S55, S105. Her biri baştan hesaplar, farkı gösterir. Fatura S7'den başlar (2011-10-01'den beri) | Dispute 120 takvim günü, resettlement 1 yıl | BPM-005 §2, §2.20.5, §5.1.1 |
| SPP | S7, S53, S120. Meter verisi 4, 48 ve 110. gün öğlene kadar | Resettlement 330 gün, tarife sınırı 365 gün | Protocols §4.5.11 |
| PJM | Haftalık fatura salı, aylık fatura 5. iş gününe kadar. Load reconciliation iki ay gecikmeli ayrı satırdır | Meter hatası 2 yıl | M29 §1.1, M28 §3.9, §12.1 |
| NYISO | Haftalık ve aylık. Düzeltilmiş fatura yaklaşık 120. gün | İnceleme penceresi ilk faturadan 5 ay | MST §7.2, §7.4.1 |
| ISO-NE | Saatlik kalemler haftada iki kez, resettlement aylık | Meter düzeltmesi ayın son işletme gününden 101 gün | MR1 III.3.6, III.3.7; Billing Policy §2.1, §2.2 |
| CAISO | T+9B ve T+70B her zaman; T+11M (234 iş günü), T+21M (446) ve T+24M (512) gerekirse. B iş günü, M aydır. Fatura çarşamba çıkar. Daha eski liste, T+3B ile T+36M arası, yalnız 2018-2020 işlem günlerini kapsar | Dispute statement'tan sonra 22 iş günü: T+31B, T+92B, T+256B, T+468B (BPA v5, ikincil). T+24M'den sonra yeni statement'ı yalnız CAISO'nun Governing Board'u ya da FERC isteyebilir | Tarife §11.29.7.1, §11.29.7.3.2, §11.29.7.4, §11.29.10 |
| ERCOT | Day-ahead: tek statement, 2. iş günü. Real-time: initial 5. gün, final 55. gün, true-up 180. gün; gerekirse sonraki iş gününe kayar. Final ve true-up yalnız farkı gösterir | True-up meter verisini bekler, en geç 365. gün | Protocols §9.2.4, §9.5.4, §9.5.5, §9.5.8 |

**6. Fiyat ne zaman donar.** Veri hattının bir günü yeniden çekmeyi bırakacağı an:

::: formul
$$T^{freeze}_{m}=D+n_m\ \text{iş günü}$$
:::

$D$ işletme günü, $n_m$ piyasanın kuralıdır. Bazı sınırlar takvim günü sayar, tablo hangisi olduğunu söyler. İş gününün tanımı tarifeye bağlıdır.

| Piyasa | Real-time | Day-ahead | Sonrası | Kural |
|---|---|---|---|---|
| MISO | Prelim OD+1 12:00 EST'ye kadar. Final 5. iş günü 17:00 EST'ye kadar ya da OASIS bildiriminden 13 takvim günü sonra | Ex-post 13:30 ile 16:30 EPT arası | Adlandırılmış düzeltme paketleri | BPM-002 §9.1 |
| SPP | Bildirim 5 iş günü sonra 17:00'ye kadar | Aynı | Sonrası FERC onayı ister | Protocols 121 §7.2.1.1 |
| NYISO | Bildirim ertesi takvim günü 17:00'ye kadar, düzeltme 4 iş günü içinde | Bildirim işletme gününden önce, düzeltme 2 iş günü içinde | Yalnız FERC ya da mahkeme | MST Att. E §20.3 |
| ISO-NE | Final en geç 5 iş günü | Yayında final, 00:01'den önce bildirim varsa 3 iş günü içinde düzeltme | Acil FERC başvurusu | MR1 III.2.9A(a), III.2.9B |
| CAISO | 5. iş gününün sonu. Yeni bir EIM katılımcısının ilk gününden sonra en çok 90 gün boyunca 10 iş günü | 3. iş gününün sonu. Yeni bir EDAM katılımcısının ilk gününden sonra en çok 180 gün boyunca 10 iş günü | FERC kararı ya da CAISO'nun pencere içinde kaydettiği işleme hatası: 20 iş günü, bir EDAM ya da EIM bölgesi piyasadan ayrıldıysa 30 | Tarife §35.2, §35.3, §29.35, §33.35 |
| PJM | Bildirim 2. iş günü 12:00'ye, değişikliğin açıklaması 5. iş günü 17:00'ye, düzeltilmiş sonuç 10. takvim günü 17:00'ye kadar. Bir süre kaçarsa ilk sonuç kesinleşir | Bildirim ilk yayından sonraki 2. iş günü 17:00'ye, açıklama 5. iş günü 17:00'ye kadar, 10 gün sınırı aynı | FERC incelemesi sürerken bu süreler işlemez | OA Schedule 1 §1.10.8(e) |
| ERCOT | 2. iş günü 16:00'da kesinleşir | 2. iş günü 10:00'da kesinleşir | Yalnız ERCOT Board değiştirebilir, o da piyasa işletme gününden sonraki 30 gün içinde uyarıldıysa. PUCT yine de düzeltme emredebilir | Protocols §6.3(7), §4.5.2(6) |

CAISO'nun uzun day-ahead penceresi 2026-12-28'de hâlâ açık. Portland General Electric EDAM'a 2026-10-01'de katıldı, 180 günü en geç 2027-03-30'da dolar. Tarife uzun pencerenin bütün day-ahead fiyatları mı, yalnız yeni bölgeninkileri mi kapsadığını yazmaz.

ERCOT her hatayı düzeltmez. Süre dolmadan şu durumlarda düzeltir: bir düğüm ya da yan hizmet fiyatı 0.05 dolar/MWh'ten çok oynarsa, bir hub ya da load zone fiyatı 0.02 dolar/MWh'ten çok oynarsa, day-ahead'de 10'dan, real-time'da 50'den çok fiyat değişirse. Real-time'da sayaçlı enerjinin fiyatına 500 dolardan büyük etki de yeter (§4.5.2(5), §6.3(5)). Yani küçük bir hata kesin fiyatta kalabilir.

PJM uzlaştırma için doğrulanmış saatlik LMP'leri ayrıca ayda bir yayımlar. 18.05 sürümü (2018) zamanı 4. iş günü 10:00 olarak verdi, 25.11 sürümü (2025-11-19) bu ifadeyi değiştirdi.

MISO'nun gerçek yayınları kuraldan erkendir. 2026-12-28'de prelim dosyaları ertesi günün 11:19 UTC (06:19 EST) damgasını taşıyordu; 12-15 ile 12-22 arasındaki işletme günlerine ait beş final dosyasının damgası D+4 (iki kez), D+3 (iki kez) ve D+2 idi. Bu bir gözlemdir. Hattı kurala göre kur.

## Örnek

::: ornek
**Örnektir.** "Gerçek" yazan sayılar yayımlanmış verilerdir. Geri kalanı hesabı göstermek için seçildi. Adım 5'teki fiyat sapmaları bilerek büyüktür, gerçekte çoğu gün sıfıra yakındır.

**Adım 1. Satır kontrolü (gerçek).** ISO-NE day-ahead dosyaları 1,207 lokasyon taşır:

| Tarih | Satır | Satır / 1,207 |
|---|---:|---:|
| 2026-10-31 | 28,968 | 24 |
| 2026-11-01 | 30,175 | 25 |
| 2026-11-02 | 28,968 | 24 |

30,175 doğru sayıdır, yinelenmiş veri değildir. Gün uzunluğu: 11-01 04:00 UTC ile 11-02 05:00 UTC arası 25 saattir.

Aynı kontrol ISO-NE'nin prelim ve final karşılaştırmasında da işe yarar. Ekim 2026'daki iki gün 28,968 yerine 26,554 ve 27,761 satırda eşleşti. Bu sayılar 1,207'nin tam katıdır: 22 ve 23 saat. Yani tek tek satırlar değil, bütün saatler eşleşmedi. Nedeni dosyalarda görülür: 10-20'nin prelim dosyasında HE17 ve HE18, 10-15'inkinde HE14 yoktur. Final dosyalarında 24 saatin hepsi vardır.

**Adım 2. UTC indeksi, 2026-11-01 (gerçek fiyatlar, `.H.INTERNAL_HUB`).**

| ISO-NE etiketi | Yerel başlangıç | $\omega$ | UTC başlangıç | Aynı saatin MISO etiketi | Day-ahead LMP |
|---|---|---:|---|---|---:|
| HE01 | 00:00 EDT | −4 | 04:00 | 10-31 HE24 | $40.33 |
| HE02 | 01:00 EDT | −4 | 05:00 | HE1 | $37.10 |
| HE02X | 01:00 EST | −5 | 06:00 | HE2 | $39.49 |
| HE03 | 02:00 EST | −5 | 07:00 | HE3 | $39.33 |

MISO HE2 için kontrol: $d+(2-1)+5$ = 06:00 UTC. Bu, duvar saatindeki ikinci 01:00'dir. Temmuzda ise MISO HE18 22:00 UTC'de başlar, ISO-NE'de bu an HE19'dur. 2026'da 8,760 saatin 5,711'i (yüzde 65.2) EDT'dir, yani düz etiket birleştirmesi yılın o kısmında bir saat kaydırır.

**Adım 3. Tekrar eden saati yanlış işlemenin bedeli (100 MW sabit alım, temsili).** Doğru tutar dört saat ve 400 MWh üzerinden:

$$100\times(40.33+37.10+39.49+39.33)$$

| Yöntem | MWh | Tutar | Fark |
|---|---:|---:|---:|
| Doğru: dört saat | 400 | $15,625.00 | 0 |
| Tekrarı sil, ilkini tut | 300 | $11,676.00 | −$3,949.00 |
| Tekrarı sil, sonuncuyu tut | 300 | $11,915.00 | −$3,710.00 |
| İkisinin ortalamasını al ($38.295) | 300 | $11,795.50 | −$3,829.50 |

Üç yöntem de 100 MWh kaybeder. Saatlik ortalama da değişir: dört saat $39.0625, tekrar silinince $38.92.

**Adım 4. Eksik aralık (gerçek fiyat şeridi, temsili senaryo).** ISO-NE hub, HE18, 2026-10-15, on iki beş dakikalık LMP:

74.84, 64.17, 62.56, 64.44, 90.14, 96.24, 96.24, 95.40, 101.92, 104.73, 99.57, 83.78

Ortalama $86.1692, yayımlanan saatlik final $86.17. Şimdi dokuzuncu aralık ($101.92) eksik olsun. Ağırlık kuralı MISO'nundur, burada örnek için kullanılıyor. Sekizinci ve onuncu aralık 7.5 dakika sayılır:

$$\bar P=\frac{5{,}160.875}{60}=86.0146$$

| Yöntem | Saatlik fiyat | Hata |
|---|---:|---:|
| Tam veri | $86.1692 | 0 |
| Komşu ağırlığı | $86.0146 | −$0.1546 |
| Eksik satırı at, 11 ile böl | $84.7373 | −$1.4319 |
| Eksiği sıfır say, 12 ile böl | $77.6758 | −$8.4933 |

Eksiği sıfır saymak 50 MWh'te −$424.67 eder, komşu ağırlığı −$7.73.

**Adım 5. Sürüm ve as-of (temsili).** Aralık $t$ = 2026-08-12 17:00 UTC, $q$ = 10 MWh.

| Sürüm | $\tau_v$ (UTC) | Fiyat | Tutar | Önceki sürüme göre $\Delta R$ |
|---|---|---:|---:|---:|
| v1, ilk yayın | 08-12 17:05 | $61.20 | $612.00 | |
| v2, doğrulama | 08-13 19:00 | $69.35 | $693.50 | +$81.50 |
| v3, düzeltme | 08-21 17:00 | $64.05 | $640.50 | −$53.00 |

| Kesim $c$ | $v^*$ |
|---|---|
| 08-12 16:00 | Yok, fiyat henüz yayımlanmadı |
| 08-12 18:00 | v1 |
| 08-15 17:00 | v2 |
| 09-11 17:00 ya da `latest` | v3 |

Bir saat sonrasını simüle eden strateji v1'i görmeliydi. `latest` kullanırsan 10 × (64.05 − 61.20) = +$28.50 kadar sonradan öğrenilmiş bilgi taşırsın.

Kesim zamanını da UTC'ye çevir. Grid Status belgesindeki örnekte işletme saati 2024-01-02 14:00 UTC'dir. `latest_before:-6 hours` kesimi 08:00 UTC olur. `latest_before:-1 day@10:30:00` ve `timezone=America/Chicago` kesimi 10:30 CST, yani 2024-01-01 16:30 UTC olur.

**Adım 6. Statement farkı (temsili).** 100 MW'lık bir üretici saati, $40.00, MISO, işletme günü 2026-11-01.

| Statement | Takvim günü | Metered MWh | $A_k$ | $\Delta A_k$ | Kümülatif |
|---|---|---:|---:|---:|---:|
| S7 | 2026-11-08 | 96.0 | $3,840.00 | $3,840.00 | $3,840.00 |
| S14 | 2026-11-15 | 96.0 | $3,840.00 | $0.00 | $3,840.00 |
| S55 | 2026-12-26 | 99.0 | $3,960.00 | $120.00 | $3,960.00 |
| S105 | 2027-02-14 | 98.5 | $3,940.00 | −$20.00 | $3,940.00 |

Nihai tutar $3,940.00'dır. Dört $A_k$ değerini toplarsan $15,580.00 bulursun, yani $11,640.00 fazla. S7 pazara denk gelir. SPP ve ERCOT böyle bir statement'ı sonraki iş gününe kaydırır. MISO takvim günü sayar, statement pazar günü kalır; cumartesiden cumaya yayımlanan statement'ların faturası izleyen salı çıkar (BPM-005 §3.1.1).

**Adım 7. Donma tarihi (D = pazar 2026-11-01).** Beş iş günü cuma 2026-11-06'ya denk gelir. Yani MISO final, ISO-NE real-time final ve SPP'nin bildirim sınırı aynı gündür. NYISO'da real-time bildirim sınırı 2026-11-02 17:00'dir. PJM'de bu sınır salı 11-03 12:00'dir ve düzeltilmiş sonuç en geç 11-11 17:00'de yayımlanır. ERCOT'ta iki fiyat da salı 11-03'te donar: day-ahead 10:00'da, real-time 16:00'da. CAISO'nun real-time penceresi 11-06'da biter; önceki 90 günde bir EIM katılımcısı girdiyse uzar, bu kontrol edilmedi. Day-ahead penceresi normalde 11-04'te biter. On iş günlük istisnada 11-16'ya uzar, çünkü Veterans Day (11-11) iş günü değildir. Pratik öneri: son 14 günü her gün yeniden çek ve farkı kaydet. Bu süre PJM'in 10 takvim gününü kapsar, ama CAISO'nun istisnasını kapsamaz: federal tatillerle birlikte on iş günü, 2027-03-30'a kadarki işlem günlerinde 18 takvim gününe kadar çıkar. O tarihe kadar CAISO day-ahead fiyatlarında 18 gün kullan. MISO'nun 13 takvim günü OASIS bildirimiyle başlar, bildirim çıkarsa pencereyi uzat. Bir kural değil, bu dersin önerisidir.
:::

::: dikkat
**Sürüm kelimesi her yerde aynı şeyi demez.** CAISO OASIS'teki `version` parametresi fiyatın revizyonu değil, raporun format numarasıdır: `PRC_LMP` için 12, `PRC_INTVL_LMP` için 3, `PRC_CORR_GRP` için 1. PJM'de `version_nbr` ise gerçekten satır revizyonudur. Birini ötekiyle karıştırma.

**Prelim ve final dosyalarının sütunları da farklıdır.** ISO-NE'de `LMP` sütunu final dosyada `Locational Marginal Price` olur, `Location` da `Location ID` ve `Location Name` diye ikiye ayrılır.

**Bahar etiketi.** 2026-03-08'de 02:00 ile 03:00 arası yoktur ve piyasalar kayıp saati farklı adlandırır. ISO-NE'nin o günkü dosyalarında 23 saat vardır, eksik etiket `03`'tür. SPP rehberine göre dosya adlarında HE02 kullanılmaz, adlar `0155`'ten `0300`'e atlar. İkisi aynı anı anlatır: ISO-NE değişimden önceki saate `02` der, SPP o saatin sonunu yeni saate göre adlandırır. Etiketi varsayma, gerçek bir bahar dosyasını oku.

**Yıl içinde kurallar da değişir.** ERCOT'ta RTC+B (2025-12-05) ve `CappedLMP` sütunları (2026-08-28, NPRR1290 ve NPRR1323) yapıyı değiştirdi. Veri hattı piyasa tasarımı için de tarihli bir takvim tutmalıdır.
:::

## Veride nerede görürsün

::: veri
Fiyatlar kamuya açıktır, statement'lar katılımcıya özeldir. Bir fiyat satırını şu anahtarla sakla: lokasyon, UTC başlangıç, run, sürüm, kendi indirme zamanın. CAISO ve SPP'de sürüm çoğu zaman verinin içinde yoktur, kendi yakalama zamanın tek vintage kaydıdır.

| Sistem | Rapor ya da feed | Alan |
|---|---|---|
| PJM Data Miner | `rt_fivemin_hrl_lmps`, `rt_unverified_fivemin_lmps`, `rt_hrl_lmps`, `pnode` | `datetime_beginning_utc`, `version_nbr`, `row_is_current`, `effective_date`, `termination_date` |
| MISO Market Reports | `YYYYMMDD_da_exante_lmp.csv`, `_da_expost_lmp.csv`, `_rt_lmp_prelim.csv`, `_rt_lmp_final.csv`, `Dead_Node_Report` | `Type` satırları `LMP`, `MCC`, `MLC`; `HE 1` ile `HE 24` sütunları; dosyanın `Last-Modified` değeri |
| ISO-NE | `WW_DALMP_ISO_YYYYMMDD.csv`, `lmp_rt_prelim_...`, `lmp_rt_final_YYYYMMDD.csv` | `Hour Ending` içinde `02X` |
| ERCOT | NP4-196-M, NP4-197-M, `ercot_spp_real_time_price_corrections` (Grid Status) | `SPP Original`, `SPP Corrected`, `Price Correction Time`, `DSTFlag` |
| CAISO OASIS | `PRC_LMP`, `PRC_INTVL_LMP`, `PRC_RTPD_LMP`, `PRC_CORR_GRP` | `INTERVALSTARTTIME_GMT`, `HOUR_ENDING`, `CORRECTION_REASON`, `REPORT_GENERATED` |
| SPP | `RTBM-LMP-SL`, `ESTIMATED_PRICES_YYYYMM.csv` | `GMTIntervalEnd`, dosya adındaki `d` eki |
| NYISO | LBMP dosyaları | `Time Zone` |
| Grid Status | `/datasets/{id}/audit`, `/dataset-updates/{id}`, `publish_time` parametresi | `number_of_datapoints`, unique publish times |
:::
