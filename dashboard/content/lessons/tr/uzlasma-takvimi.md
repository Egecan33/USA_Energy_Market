---
id: uzlasma-takvimi
track: uzlasma
title: "Uzlaştırma takvimi: ilk fatura, düzeltme, yeniden hesap"
minutes: 15
status: taslak
as_of: 2026-11-01
labs: []
sources:
  - title: "PJM Manual 29: Billing"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m29.pdf"
    section: "§1.1 (haftalık ve aylık fatura), §1.2 (ödeme temerrüdü), PDF s. 7"
    date: "2026-10-27"
  - title: "PJM Manual 28: Operating Agreement Accounting, Rev. 104"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf"
    section: "§3.4, §3.9 (load reconciliation, PDF s. 24, 29), §8.3, §9.3, §12.1 (sayaç hatası)"
    date: "2026-03-01"
  - title: "PJM Manual 11, Rev. 137"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf"
    section: "§2.10, §2.11 (fiyat gözden geçirme ve yeniden hesap)"
    date: "2026-07-28"
  - title: "PJM Data Miner 2 API Guide"
    url: "https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf"
    section: "LMP sürümleri: version_nbr, row_is_current"
  - title: "MISO BPM-005 Market Settlements, r29"
    url: "https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip"
    section: "§2, §2.20.5, PDF s. 26 (S7, S14, S55, S105, süre sınırları), revizyon geçmişi"
    date: "2026-07-12"
  - title: "MISO BPM-002 Energy and Operating Reserve Markets, r26"
    url: "https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip"
    section: "§9.1 (ex-post fiyatların günlük doğrulaması)"
    date: "2025-09-30"
  - title: "MISO Market Reports"
    url: "https://www.misoenergy.org/markets-and-operations/real-time--market-data/market-reports/"
    section: "Pricing Correction paketleri"
  - title: "SPP Integrated Marketplace Protocols, v120"
    url: "https://www.spp.org/Documents/78065/Integrated%20Marketplace%20Protocols%20120.zip"
    section: "§4.5.11-12 (statement takvimi, resettlement)"
    date: "2026-10-16"
  - title: "SPP Integrated Marketplace Protocols, v119"
    url: "https://www.spp.org/Documents/77252/Integrated%20Marketplace%20Protocols%20119%20-%20Active%20Version.zip"
    section: "§7.2 (fiyat düzeltmesi)"
  - title: "NYISO Market Services Tariff"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "§7.2, §7.4.1 (fatura ve inceleme), Att. E, 20.1-20.3 (fiyat düzeltmesi)"
    date: "2026-10-29"
  - title: "ISO-NE Market Rule 1, Section III"
    url: "https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf"
    section: "III.2.9A, III.2.9B, III.3.6, III.3.7"
    date: "2026-11-01"
  - title: "ISO-NE Manual M-28, Rev. 65"
    url: "https://www.iso-ne.com/static-assets/documents/100020/m_28_revision_65_effective_02_28_25.pdf"
    section: "§6 (Data Reconciliation Process)"
    date: "2025-02-28"
  - title: "ISO-NE Billing Policy"
    url: "https://www.iso-ne.com/static-assets/documents/2017/09/sect_i_ex_id.pdf"
    section: "§2.2"
  - title: "BPA EIM 101 Workshop (ikincil kaynak, CAISO takvimi değil)"
    url: "https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20180913-september-13-2018-eim-101-workshop.pdf"
    section: "s. 76 (T+3B ile T+36M arası sürümler)"
    date: "2018-09-13"
  - title: "BPA EIM Workshop, March 2022 (ikincil kaynak)"
    url: "https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20220331-eim-workshop.pdf"
    section: "s. 26-27 (T+7B, T+70B, boş sayaç değerinin ikamesi)"
    date: "2022-03-31"
  - title: "BPA EIM Workshop, May 2022 (ikincil kaynak)"
    url: "https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20220526-eim-workshop.pdf"
    section: "s. 25 (günlük statement, haftalık fatura)"
    date: "2022-05-26"
  - title: "BPA Day-Ahead Market Final Policy (ikincil kaynak)"
    url: "https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/20250509-dam-final-policy.pdf"
    section: "s. 65 (EDAM: 24 ay, beş statement)"
    date: "2025-05-09"
  - title: "REglobal, New US Western grid: EDAM markets (basın, ikincil kaynak)"
    url: "https://reglobal.org/new-us-western-grid-edam-markets-redefining-wholesale-power-across-the-west/"
    section: "CAISO fiyat düzeltme pencereleri"
    date: "2026-08-03"
  - title: "SPP Markets+ Protocols v1.0"
    url: "https://www.spp.org/Documents/73199/MarketsPlus%20Protocols%20-%20Combined%20-%20MPEC%20Approved%20as%20of%2020250131.pdf"
    section: "S7, S53, S120, R-statement, fiyat düzeltmesi"
    date: "2025-01-31"
  - title: "SPP Markets+"
    url: "https://www.spp.org/western-services/marketsplus/"
    section: "Hedeflenen başlangıç, Ekim 2027"
  - title: "ERCOT Public API Specification"
    url: "https://github.com/ercot/api-specs/blob/main/pubapi/pubapi-apim-api.json"
    section: "NP4-196-M, NP4-197-M düzeltme ürünleri"
  - title: "gridstatus istemci kaynak kodu (ikincil kaynak)"
    url: "https://github.com/gridstatus/gridstatus"
    section: "ercot.py, pjm.py, miso.py, isone.py, caiso/caiso.py: düzeltme ve sürüm alanları"
  - title: "Grid Status LMP dataset overview (ikincil kaynak)"
    url: "https://docs.gridstatus.io/data-guides/lmp-dataset-overviews.md"
    section: "MISO kesin fiyat zamanı, ERCOT düzeltme verileri"
quiz:
  - q: "Bir MISO üreticisinin bir saatlik sayacı S7 ve S14'te 200 MWh, S55'te 205 MWh, S105'te 203.5 MWh. RT LMP bütün sürümlerde 30 $/MWh. Day-ahead pozisyonu yok. S105 statement'ı hangi tutarı ekler?"
    choices: ["-$45.00", "$105.00", "$6,105.00"]
    answer: 0
    why: "Her sürüm tutarı baştan hesaplar, ama yalnız önceki sürümle farkı gösterir. S55 tutarı 205 × 30 = $6,150, S105 tutarı 203.5 × 30 = $6,105. Fark -$45.00. $105.00 cevabı S105'i S7 ile kıyaslar, oysa S55 farkı zaten ödenmiştir. $6,105.00 sürümün tam tutarıdır. Onu yeniden faturalamak aynı parayı iki kez saymak olur."
  - q: "Üretici day-ahead'de 300 MWh'ı 45 $/MWh'tan sattı. RT LMP 60 $/MWh. Sayaç S7'de 290, S55'te 294 MWh. Fiyatlar değişmedi. S55 farkı kaçtır?"
    choices: ["$180.00", "$240.00", "$13,140.00"]
    answer: 1
    why: "DA satırı sayaca bağlı değildir, bu yüzden iki sürümde aynıdır ve farkta sadeleşir. Kalan (294 - 290) × 60 = $240.00. Sayaç düzeltmesi her zaman RT fiyatıyla döner. $180.00 cevabı farka DA fiyatını koyar. $13,140.00 ise S55'in tam tutarıdır: 300 × 45 + (294 - 300) × 60."
  - q: "PJM'de bir sayaç hatası düzeltmesinde tie tarafı +5 MWh, üretim tarafı -3 MWh. Aylık yük ağırlıklı RT LMP 44.00, üretimin pnode'undaki aylık üretim ağırlıklı RT LMP 36.50 $/MWh. Hatalı saatin LMP'si 52.00 $/MWh. Meter Correction Charge kaçtır?"
    choices: ["$104.00", "$110.50", "$329.50"]
    answer: 1
    why: "5 × 44.00 - 3 × 36.50 = 220.00 - 109.50 = $110.50. PJM bu düzeltmede saatin fiyatını kullanmaz, aylık ağırlıklı ortalamayı kullanır. $104.00 cevabı net 2 MWh'ı saatin 52.00 fiyatıyla çarpar. $329.50 cevabı üretim düzeltmesinin işaretini kaybeder."
  - q: "PJM load reconciliation hesabında fark 5,000 kWh, kayıp faktörü φ = 0.03, RT System Energy Price 40 $/MWh. Enerji satırı kaçtır?"
    choices: ["$194.00", "$200.00", "$194,000.00"]
    answer: 0
    why: "5,000 / 1000 = 5 MWh, 5 × (1 - 0.03) = 4.85 MWh, 4.85 × 40 = $194.00. φ düzeltmesi gerekir, çünkü LMP kaybı zaten taşır. $200.00 cevabı φ'yi atlar. $194,000.00 cevabı kWh'ı MWh'a çevirmeyi unutur."
  - q: "PJM'de işletme günü Perşembe 2026-07-09. Bu günün ilk haftalık faturası ne zaman çıkar?"
    choices: ["Salı 2026-07-14", "Salı 2026-07-21", "Beşinci iş günü, 2026-08-07"]
    answer: 1
    why: "Salı faturası önceki Çarşamba'ya kadar olan günleri kapsar. 2026-07-14 faturası 07-08'de durur, yani Perşembe 07-09 dışarıda kalır. Gün 2026-07-21 faturasına girer ve ödeme Cuma 07-24 öğlen, EPT saatiyle dolar. 2026-08-07, Temmuz'un aylık faturası için son gündür. O fatura haftalıkların son düzeltmesidir, ilk nakit değildir."
---

ABD'de bir işletme gününün (operating day) parası tek seferde kesinleşmez. ISO önce tahmini veri ve ön sayaçla hesaplar, haftalar içinde parayı döndürür, sonra aylarca düzeltir. Bir üretici için "Temmuz gelirim" sorusunun tek cevabı yoktur. Cevap hangi statement (hesap özeti) sürümüne baktığına bağlıdır. Bu yüzden takvim bir muhasebe ayrıntısı değildir. Nakit akışını, teminat riskini ve bir veri hattının neyi saklaması gerektiğini o belirler.

## Nasıl çalışır

**Üç aile var.** MISO ve SPP işletme gününden sayılan sabit bir takvim kullanır: MISO S7, S14, S55 ve S105, SPP S7, S53 ve S120. S'den sonraki sayı, işletme gününden kaç gün sonra olduğunu söyler. PJM, NYISO ve ISO-NE haftalık ve aylık faturalar, sonra load reconciliation (yükün sayaca göre düzeltilmesi), sayaç düzeltmesi veya iki ila beş aylık inceleme penceresiyle kapatır. CAISO üçüncü ailedir: iş günü ve ay sayan, en uzun takvim onda bildirilir. Ama CAISO'nun güncel takvimi bu ders için birincil kaynaktan okunamadı.

**Sürüm baştan hesaplanır, fark faturalanır.** Her sürüm ücret kalemlerini yeni veriyle yeniden hesaplar. MISO'da her statement tam bir yeniden hesaptır ve artış olarak görünür. SPP'de S53 ve S120 önceki statement üzerindeki "net changes" değerini yansıtır. Yani S55'te bütün tutar yeniden ödenmez, yalnız farkı ödenir.

**Statement ile fatura aynı şey değildir.** Statement bir işletme gününün hesabıdır. Fatura (invoice) ödenecek paradır. SPP günlük uzlaştırır ve haftalık faturalar. MISO faturaları 2011-10-01'den beri S7'ye dayanır. BPA'nın 2022 anlatımına göre CAISO'da statement günlük, fatura haftalıktır.

**Yeniden hesabı çoğunlukla sayaç tetikler.** MISO'da S55 ve S105 esas olarak yeni sayaç verisi alır. S105 son olağan sürümdür. SPP sayaç verisini S7 için 4. gün öğlene, S53 için 48. güne, S120 için 110. güne kadar ister.

**Fiyat ayrı bir katmandır.** Statement sayacı düzeltirken fiyat da değişebilir. ISO'lar ön fiyatı yayımlar, doğrular, gerekirse düzeltir. Hatalı fiyat için sıkı ve kısa pencereler vardır. Pencere geçince SPP, NYISO ve ISO-NE'de düzeltme FERC'e gider.

**Yeniden uzlaştırmanın dar kapıları vardır.** SPP'de resettlement (takvim bittikten sonra yeniden uzlaştırma) yalnız yazılım veya veri hatası, kabul edilen itiraz (dispute) veya mahkeme ve FERC kararıyla açılır. Bu statement'lar güne göre adlanır: R200, işletme gününden 200 gün sonrasıdır. ISO-NE'de çizelge veya dispatch'i etkileyen yazılım ve operatör kararları "not subject to retroactive correction and resettlement" kapsamındadır.

**Hızlı nakit teminat ister.** ABD modeli erken öder ve sonra düzeltir. Bu çıkarımdır: tutar S105 veya S120'ye kadar değişebildiği için bu riski teminat taşır. PJM'de bir katılımcı temerrüde düşerse net satıcılara oransal az ödeme yapılabilir. Takvim bu yüzden kredi riskinin de takvimidir.

## Hesap

::: formul
$$\text{Incremental}_{v}=\text{Amount}_{v}-\text{Amount}_{v-1},\qquad\text{Amount}_{v}=f(\text{meter data}_{v},\ \text{prices},\ \text{bids})$$

$$\sum_{k=1}^{v}\text{Incremental}_{k}=\text{Amount}_{v},\qquad\text{Amount}_{0}=0$$

$$\text{Amount}_{v}=q^{DA}\lambda^{DA}+\bigl(q^{RT}_{v}-q^{DA}\bigr)\lambda^{RT}_{v}$$

$$\text{Meter Correction Charge}=\text{Tie Correction MWh}\times\bar{\lambda}^{\text{load-weighted}}+\text{Gen Correction MWh}\times\bar{\lambda}^{\text{gen-weighted}}$$

$$R^{E}_{h}=\frac{\Delta kWh_h}{1000}(1-\phi_h)\,\pi^{E,RT}_h,\quad R^{C}_{h}=\frac{\Delta kWh_h}{1000}(1-\phi_h)\,\pi^{C,RT}_h,\quad R^{L}_{h}=\frac{\Delta kWh_h}{1000}(1-\phi_h)\,\pi^{L,RT}_h$$

$$\text{Paid}_{s}=\text{Due}_{s}\times\frac{\text{Recovered}}{\text{Due}_{\text{total}}}$$
:::

Birinci satır bütün takvimin kuralıdır. İkinci satır ondan çıkar: farkların toplamı son sürümün tutarına eşittir. Üçüncü satır iki aşamalı uzlaştırmanın sade halidir, bir saat ve tek fiyatla yazılmıştır. Fiyat değişmediyse $\text{Incremental}_{v}=(q^{RT}_{v}-q^{RT}_{v-1})\lambda^{RT}$ olur, çünkü DA satırı sadeleşir. Dördüncü satır PJM sayaç hatası düzeltmesidir. Beşinci satır PJM load reconciliation hesabıdır. Altıncı satır PJM'in temerrütte net satıcılara oransal ödemesidir.

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $v$ | Sürüm: S7, S14, S55, S105 gibi | sıra | MISO BPM-005 §2 |
| $\text{Amount}_{v}$ | $v$ sürümünde o işletme günü için hesaplanan tutar | \$ | MISO BPM-005 §2 |
| $\text{Incremental}_{v}$ | O sürümün eklediği fark | \$ | MISO BPM-005 §2 |
| $q^{DA}$ | Day-ahead temizlenen miktar | MWh | PJM M28 §3.8 |
| $q^{RT}_{v}$ | $v$ sürümünde kullanılan RT sayaç miktarı | MWh | MISO BPM-005 §2 |
| $\lambda^{DA},\lambda^{RT}_{v}$ | DA LMP ve $v$ sürümünde geçerli RT LMP | \$/MWh | PJM M28 §3.8 |
| Tie Correction MWh | Tie hattı sayaç hatasının düzeltmesi | MWh | PJM M28 §12.1 |
| Gen Correction MWh | Üretim sayaç hatasının düzeltmesi | MWh | PJM M28 §12.1 |
| $\bar{\lambda}^{\text{load-weighted}}$ | Aylık yük ağırlıklı RT LMP, RTO geneli | \$/MWh | PJM M28 §12.1 |
| $\bar{\lambda}^{\text{gen-weighted}}$ | Aylık üretim ağırlıklı RT LMP, pnode'a özel | \$/MWh | PJM M28 §12.1 |
| $\Delta kWh_h$ | InSchedule (yük sorumluluğu sistemi) ile sayaç arasındaki fark | kWh | PJM M28 §3.9 |
| $\phi_h$ | EDC (electric distribution company) kayıp faktörü: toplam iletim kaybı bölü kayıp dahil toplam yük | boyutsuz | PJM M28 §3.4 |
| $\pi^{E,RT}_h$ | Saatlik RT System Energy Price | \$/MWh | PJM M28 §3.9 |
| $\pi^{C,RT}_h,\pi^{L,RT}_h$ | RT tıkanıklık ve kayıp fiyatı. §8.3 ve §9.3 aynı gecikmeyi koyar, ama fiyat terimleri §3.9 kalıbından çıkarımdır | \$/MWh | PJM M28 §8.3, §9.3 |
| $\text{Due}_{s}$, $\text{Paid}_{s}$ | Net satıcı $s$ için ödenecek ve ödenen tutar | \$ | PJM M29 §1.2 |
| $\text{Recovered}$, $\text{Due}_{\text{total}}$ | Tahsil edilen ve ödenmesi gereken toplam | \$ | PJM M29 §1.2 |

MISO ve SPP yükü de aynı statement içinde düzeltir: S55, S105 veya S120 bütün hesabı yeniden koşar. PJM ayrı bir fatura satırı kullanır. Bu satır sayaç farkını RT fiyatıyla fiyatlar, bu yüzden saatin nodal görünümü gerekmez. PJM sayaç hatası ise o saatin LMP'sine hiç dönmez, aylık ortalama kullanır.

Takvimler ISO'ya göre şöyle ayrılır. Tablo 2026-11-01 durumunu gösterir.

| ISO | Sayaç verisi | İlk para | Sonraki sürümler | Son sınır |
|---|---|---|---|---|
| PJM | InSchedule ve Power Meter günlük. Sayaç hatası düzeltmesi izleyen ayın son iş gününe kadar | Her Salı haftalık fatura: ay başından önceki Çarşamba'ya kadar. Ödeme üç gün sonra öğlen, EPT | Aylık fatura beşinci iş gününe kadar, haftalıkların "final true up" hesabı. Load reconciliation iki ay gecikmeli: Ocak verisi 31 Mart'a kadar | Sayaç hatası, ölçümden "more than two years" sonra bulunursa kabul edilmez. Billing adjustment ilk faturadan itibaren iki yıl |
| MISO | Kesin sayaç verisi S105'ten önce | S7'ye dayalı fatura, 2011-10-01'den beri | S7, S14, S55, S105, her biri tam yeniden hesap | 120 takvim günü itiraz sınırı, bir yıl resettlement sınırı. Süren hatalarda 12 aylık etki, günlük brüt piyasa faaliyetinin %0.5'iyle ölçülür |
| SPP | S7 için 4. gün öğlen (hafta sonuysa önceki Cuma), S53 için 48. gün, S120 için 110. gün | Haftalık fatura, 08:00 CPT'ye kadar | S7 "preliminary", S53, S120 "final". Sonra R-statement. Statement günün sonunda veya izleyen iş gününde çıkar | Resettlement 330. günde durur, Tariff'in 365 günlük sınırından önce itiraz süresi kalır |
| NYISO | Üretici, tie ve alt bölge sayaçları ilk faturadan 55 gün artı 5 gün incelenir. LSE (load-serving entity, yük tedarikçisi) bara verisi 70. güne kadar, 75. günde yayım | Haftalık fatura Çarşamba dolayında, aylık fatura 5 iş günü içinde | 90. güne kadar advisory settlement (bilgi amaçlı hesap), 120. gün dolayında düzeltilmiş fatura. Kesin LSE verisi 130. gün, yayım 135. gün, artı 10 ve 5 gün | İlk faturadan beş ay inceleme, sonra "finalized" |
| ISO-NE | Correction Limit: ayın son işletme gününden 101 gün. Düzeltilen sayaç enerji, NCPC, regülasyon, rezerv, ARR ve FCM hesabını yeniden yapar | Saatlik kalemler haftada iki kez, saatlik olmayanlar aylık | Data Reconciliation Process, sonra Requested Billing Adjustment. Resettlement, 9'undan sonraki ilk Pazartesi çıkan aylık statement'ta görünür | III.3.7(f) kriterleri |
| ERCOT | Doğrulanmadı | Doğrulanmadı | Doğrulanmadı | Doğrulanmadı |
| CAISO (BPA üzerinden, ikincil) | İlk statement için T+7B (2022) | Statement günlük, fatura haftalık (2022) | 2018: "at least 3, and up to 7, versions", T+3B, T+12B, T+55B, T+9M, T+18M, T+33M, T+36M. 2022: ilk yeniden hesap T+70B | 2018 takvimi 36 aya uzanır. EDAM: "24-months with five settlement statements" (2025) |

Kural metni okunan beş ISO yaklaşık bir yıl içinde kapanır. İstisna PJM'in iki yıllık sınırlarıdır. T+nB, işletme gününden n iş günü sonrasıdır. T+nM ay sayar. BPA kaynakları yedi yıla yayılır ve birbirini tam tutmaz: ilk yeniden hesap bir yerde T+55B, başka yerde T+70B'dir. ERCOT satırı bilerek boştur. Takvimi Protocols §9.5'tedir ve bu ders için okunamadı.

Fiyat düzeltme kuralları da ayrıdır.

| ISO | Ön fiyattan kesine | Düzeltme kapısı |
|---|---|---|
| PJM | Beş dakikalık LMP'ler ve yan hizmet fiyatları (MCP) uzlaştırmadan önce gözden geçirilir (M11 §2.10-2.11) | Veri girişi, program ve kayıt hataları. Kısıt kaydı dört LPC (Locational Pricing Calculator) aralığından az gecikirse yeniden hesap yok, dört ve üzeriyse var |
| MISO | Aralık ex-post fiyatları günlük doğrulama bitene kadar önceldir (BPM-002 §9.1) | Son halden sonraki düzeltmeler Market Reports'ta adlı paketlerle çıkar, örneğin "July 15 2026 Pricing Correction" |
| SPP | Düzeltilen fiyatlar SPP tarafından işaretlenir ("are flagged by SPP"), dosyada sürüm alanı bulunamadı | Yalnız yazılım veya veri hatası ve "significant" etki. Bildirim işletme gününden beş iş günü sonra 17:00'yi geçerse SPP FERC onayı ister. DA düzeltmesi özgün commitment'ı korur |
| NYISO | Fiyat, saklı tutulmadıkça doğru sayılır | RT için bildirim işletme gününü izleyen takvim günü 17:00'ye kadar, DA için işletme günü başlamadan önce. Düzeltme DA'da 2, RT'de 4 iş günü içinde. Sonrası yalnız FERC veya mahkeme |
| ISO-NE | RT fiyatı provisional yayımlanır. Kesin hal "shall not exceed five business days" (III.2.9A) | Sınır aşılırsa acil FERC başvurusu. DA sonucu yayımlanınca kesindir, işletme günü 00:01'den önce bildirim yoksa. Düzeltme 3 iş günü içinde (III.2.9B) |
| ERCOT | Üzerine yazmaz, ayrı düzeltme raporu yayımlar | NP4-196-M (DAM), NP4-197-M (RTM). Süre kuralı okunmadı |
| CAISO (basın, ikincil) | Normal pencere DAM için 3, RTM için 5 iş günü | EDAM'ı oturtmak için 180 gün boyunca 10 iş gününe çıkarıldı. Uzatmanın başlangıç tarihi doğrulanmadı |

ISO-NE'nin saatlik RT dosyalarında Ekim 2026'nın on örnek gününde Hub fiyatı ön halden kesin hale hiç değişmedi. Kesin dosya on günün dokuzunda izleyen iş günü geldi. Yalnız bir günde iki lokasyon-saat satırı değişti, en çok \$0.11. Bu kısa bir örneklemdir, kural değildir.

Takvimin ve hesapladığı kalemlerin yakın tarihli değişiklikleri:

| Tarih | ISO | Değişiklik | Durum |
|---|---|---|---|
| 2024-12-16 ile 2025-07-19 arası | MISO | BPM-005 r27: ER25-117-000 ile resettlement süre sınırı. r28: ER25-1729-000 ile sayaç verisi | Yürürlükte |
| 2025-03 | ISO-NE | Day-ahead rezerv piyasaları, NCPC gelirine yeni terim | Yürürlükte |
| 2025-12-05 | ERCOT | RTC+B başladı, ORDC adder bitti | Yürürlükte |
| 2026-03-01 | PJM | M28 Rev. 104: çevrimdışı temizlenen birimlerde Secondary Reserve fırsat maliyeti \$0 | Yürürlükte |
| 2026-04-01 | SPP | RTO West: East ve West Balancing Authority Area bazında uzlaştırma | Yeni |
| 2026-05-01 | CAISO | EDAM PacifiCorp ile başladı, PGE 2026-10-01'de katıldı | Yeni |
| 2026-07-17 | SPP | Protocols v119: formüller Settlements Calculation Guide'a taşındı | Yeni |
| 2026-11-01 | ISO-NE | Section III güncel metni yürürlükte, ER26-105-000 | Yeni |
| 2027 ilk yarı, beklenen | PJM | FERC'in 2025-12-05'te onayladığı uplift için dispatch izleme testi | Onaylı, uygulanmadı |
| 2027-10, hedef | Markets+ | S7, S53, S120, 330 güne kadar R-statement | Henüz çalışmıyor |

::: dikkat
"Final" kelimesinin tek anlamı yoktur. MISO'nun iki fiyat dosyası ve dört statement'ı vardır. `rt_lmp_final` kesin fiyattır, S105 kesin para hesabıdır, ikisi ayrı şeydir. Üstelik sonradan çıkan bir Pricing Correction paketi doğru değerleri tutarken günlük `rt_lmp_final` dosyası ilk haliyle kalabilir. Eski dosyanın üzerine yazılıp yazılmadığı doğrulanamadı. Bu yüzden kamu verisinden kurulan gelir iyi bir yaklaşıktır, statement tutarı değildir.
:::

::: dikkat
İlk statement'taki sapma gerçek sapma olmayabilir. BPA'nın 2022 anlatımına göre T+7B'de sayaç gelmezse CAISO boş değerin yerine Total Expected Energy koyar. İlk statement bu yüzden çok az uninstructed imbalance (talimat dışı sapma) gösterir veya hiç göstermez. Gerçek fark T+70B'de gelir. Bu ikincil bir kaynaktır, kural metni okunmadı.
:::

## Örnek

::: ornek
**Temsilî örnek.** Tutarlar gerçek bir statement değildir. Tarihler kuralların 2026-07-08 Çarşamba işletme gününe uygulanmasıdır. Sadelik için tek saat ve saat boyunca tek fiyat alınmıştır. Hesap Python ile çalıştırıldı.

**1. MISO sürümleri, day-ahead pozisyonu yok.** 100 MW'lık bir üreticinin bir saati, RT LMP \$40.00.

| Statement | Sayaç MWh | Tutar | Fark |
|---|---:|---:|---:|
| S7 | 96.0 | \$3,840.00 | \$3,840.00 |
| S14 | 96.0 | \$3,840.00 | \$0.00 |
| S55 | 99.0 | \$3,960.00 | \$120.00 |
| S105 | 98.5 | \$3,940.00 | **-\$20.00** |

Farkların toplamı \$3,940.00'dır, yani S105 tutarı. Üretici S55'te \$120.00 alır, S105'te \$20.00 geri verir.

**2. Aynı saat, day-ahead'de 100 MWh \$38.00'dan satılmış.** DA satırı her sürümde \$3,800.00 kalır.

| Statement | Sayaç MWh | DA | Balancing | Tutar | Fark |
|---|---:|---:|---:|---:|---:|
| S7 | 96.0 | \$3,800.00 | -\$160.00 | \$3,640.00 | \$3,640.00 |
| S14 | 96.0 | \$3,800.00 | -\$160.00 | \$3,640.00 | \$0.00 |
| S55 | 99.0 | \$3,800.00 | -\$40.00 | \$3,760.00 | \$120.00 |
| S105 | 98.5 | \$3,800.00 | -\$60.00 | \$3,740.00 | -\$20.00 |

Tutarlar değişti, S14'ten sonraki farklar değişmedi. Toplam \$3,740.00'dır. Sayaç düzeltmesi RT fiyatıyla döner.

**3. Fiyat da düzelirse.** S55'te sayaç 99.0 MWh olurken RT LMP \$41.00'a düzelsin. Tutar 3,800.00 + (99 - 100) × 41.00 = \$3,759.00. Fark \$119.00 olur: sayaçtan +\$120.00, fiyattan -\$1.00. Üretici 1 MWh kısa olduğu için yüksek fiyat onu az da olsa üzer.

**4. Takvim, işletme günü 2026-07-08.**

| ISO | Olay | Tarih |
|---|---|---|
| PJM | Haftalık fatura, önceki Çarşamba'ya kadar | Salı 2026-07-14 |
| PJM | Ödeme | Cuma 2026-07-17, öğlen EPT |
| PJM | Temmuz aylık faturası için son gün | Cuma 2026-08-07 |
| PJM | Temmuz sayaç hatası düzeltmesi için son gün | Pazartesi 2026-08-31 |
| PJM | Temmuz load reconciliation verisi için son gün | Çarşamba 2026-09-30 |
| MISO | S7, S14, S55, S105 | 07-15, 07-22, 09-01, 10-21 |
| SPP | S7 sayacı: 4. gün Pazar, bu yüzden önceki Cuma öğlen | Cuma 2026-07-10 |
| SPP | S7 | Çarşamba 2026-07-15 |
| SPP | S53 sayacı, 48. gün | Salı 2026-08-25 |
| SPP | S53: 53. gün Pazar, bu yüzden izleyen iş günü | Pazartesi 2026-08-31 |
| SPP | S120 sayacı, 110. gün | Pazartesi 2026-10-26 |
| SPP | S120 | Perşembe 2026-11-05 |
| SPP | Son resettlement, 330. gün | Perşembe 2027-06-03 |
| SPP | Tariff sınırı, 365. gün | Perşembe 2027-07-08 |
| ISO-NE | Temmuz için Correction Limit: 07-31 artı 101 gün | Pazartesi 2026-11-09 |

Aynı gün PJM'de altı günde faturaya girer, MISO'da yedi günde S7'ye ulaşır. Son olağan MISO sürümü ise 105 gün sonradır.

**5. PJM sayaç düzeltmesi.** Tie tarafı +12 MWh, aylık yük ağırlıklı fiyat \$41.20. Üretim tarafı -4 MWh, aylık üretim ağırlıklı fiyat \$38.75.

$$12\times 41.20+(-4)\times 38.75=494.40-155.00=339.40$$

Sonuç \$339.40. Üretim düzeltmesi hatalı saatin LMP'si \$72.00 ile fiyatlansaydı -\$288.00 olurdu. Kural -\$155.00 verir. Aradaki \$133.00, aylık ortalama kullanmanın sonucudur.

**6. PJM load reconciliation.** Fark 2,000 kWh, $\phi=0.02$, enerji \$48.00, tıkanıklık \$6.00, kayıp \$1.50. Düzeltilmiş miktar 2,000 / 1000 × 0.98 = 1.96 MWh.

| Satır | Hesap | Tutar |
|---|---|---:|
| Enerji | 1.96 × 48.00 | \$94.08 |
| Tıkanıklık | 1.96 × 6.00 | \$11.76 |
| Kayıp | 1.96 × 1.50 | \$2.94 |
| Toplam | | \$108.78 |

**7. PJM temerrüdünde oransal ödeme.** Tahsilat alacağın %97'si olsun: \$10,000,000 borca karşı \$9,700,000. \$250,000 alacaklı net satıcıya 250,000 × 0.97 = \$242,500 ödenir, \$7,500 eksik kalır. Kalan temerrüt tutarı Default Allocation Assessment ile dağıtılır.
:::

## Veride nerede görürsün

::: veri
**Para tarafı özeldir.** Statement sürümleri yalnız katılımcıya görünür. SPP statement'ı türü (S7, S53, S120, `R<ddd>`), sürümü ve tekil kimliği taşır. PJM faturasında Load Reconciliation ayrı satırdır, Billing Adjustment "ADJ" sütununda "A" ile işaretlenir ve özgün tutardan netlenir. Bu veriler kamu aggregator'larında yoktur. gridstatus barındırılan API'sinin 40 yolundan hiçbiri uzlaştırma ücreti içermez. En yakın iz ERCOT'un `get_hourly_load_post_settlements` çağrısıdır.

**Fiyat tarafı kamuya açıktır.**

| Sistem | Ürün | Alan |
|---|---|---|
| PJM Data Miner 2 | `rt_fivemin_hrl_lmps`, `rt_unverified_fivemin_lmps` | `version_nbr`, `row_is_current`. Doğrulanmamış feed `row_is_current` desteklemez |
| PJM Data Miner 2 | `hrl_load_prelim`, `hrl_load_estimated`, `hrl_load_metered` | `is_verified` |
| MISO | `{date}_rt_lmp_prelim.csv`, `{date}_rt_lmp_final.csv` | Dosya adındaki durum. Keyed API'de `prelim_or_final` |
| MISO | Market Reports | Pricing Correction paketleri |
| ISO-NE | `lmp_rt_prelim_YYYYMMDD.csv`, `lmp_rt_final_YYYYMMDD.csv` | Dosya adındaki durum |
| ERCOT | NP4-196-M, NP4-197-M | `SPPOriginal`, `SPPCorrected`, `PriceCorrectionTime`. LMP varyantında `SCED Timestamp`, `LMP Original`, `LMP Corrected` |
| CAISO OASIS | `PRC_CORR_GRP` | `TRADE_DATE`, `CORRECTION_METHOD`, `CORRECTION_REASON`, `REPORT_GENERATED` |
| SPP | `ESTIMATED_PRICES_YYYYMM.csv` | Tahmini fiyatlı aralıklar, BAA bazında. Dosyalarda sürüm alanı bulunamadı |

2026-11-01'de canlı deneme: MISO'nun 2026-10-30 için prelim dosyası vardı, final dosyası 404 döndü, 2026-10-01 finali vardı. ISO-NE'nin `lmp_rt_final_20261030.csv` dosyası "No data exists for this period." yazıyordu. Veri hattı bu durumu hata değil, henüz yayımlanmamış sayfa olarak okumalıdır.

Pratik kural: PJM için `version_nbr`, MISO için dosyanın `Last-Modified` değerini sakla, ERCOT'ta düzeltme raporunu özgün seriye bindir. SPP'de sürüm alanı olmadığı için yakın günleri yeniden çek ve sağlama toplamıyla karşılaştır.
:::
