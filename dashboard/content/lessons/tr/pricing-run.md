---
id: pricing-run
track: fiyat
title: "Dispatch run, pricing run ve fast-start"
minutes: 30
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: [fast-start]
sources:
  - title: "PJM Manual 11: Energy & Ancillary Services Market Operations, Rev. 138, yürürlük 2026-12-01"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf"
    section: "§2.1 (iki çalıştırma, integer relaxation), §2.1.1-2.1.3 (uygunluk), §2.3.6.3 (1,000 dolar üstü tarama), §2.7, §2.7.1 (real-time composite), §2.17 (iki çalıştırmada penalty factor), §5.2.7.1-5.2.7.2 (day-ahead composite)"
  - title: "PJM Operating Agreement, Schedule 1"
    url: "https://www.pjm.com/directory/merged-tariffs/oa.pdf"
    section: "§2.2 (Integer Relaxation, yürürlük 2022-05-01), §2.2A (fast-start testi, yürürlük 2021-09-01, ER19-2722-005), §2.4(b)-(d) (composite offer, 2,000 dolar sınırı), §2.5(d) (fiyat temeli)"
  - title: "PJM Manual 28: Operating Agreement Accounting, Rev. 105, yürürlük 2026-12-01"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf"
    section: "§5.2.6.1 (LOC), §5.2.9 (Dispatch Differential LOC), §5.3.6 (DDLOC'u kim öder)"
  - title: "MISO BPM-002 Energy and Operating Reserve Markets, r27, yürürlük 2026-09-30"
    url: "https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip"
    section: "§4.3, §5, §5.1, §9.1.3, §9.1.5, Exhibit 2-1; Attachment B §7, §7.1.2, §7.1.2.1, §7.1.2.2, §7.2.1.1, §7.2.1.2, §7.2.1.4 (PDF s. 254-262); Attachment D §6.1.2 (real-time, PDF s. 167-169)"
  - title: "MISO MS-OP-029 r61, Market Settlements 5 Minute Calculation Guide, BPM-005 r29 paketi"
    url: "https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip"
    section: "Real-time düzeltmeleri Ex-Post LMP'ye bağlar"
  - title: "NYISO Market Services Tariff, yayım 2026-10-29, §17.1 yürürlük 2026-09-16"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "§2.6 (Fast-Start Resource, Fixed Block Unit), §17.1.1.2 (Adjusted Dispatch Costs), §17.1.2.1.1, §17.1.2.1.2.2 (ikinci geçiş), PDF s. 29, 569-577"
  - title: "ISO-NE Market Rule 1, yürürlük 2026-11-01"
    url: "https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf"
    section: "III.2.3 (State Estimator), III.2.4 (Rapid Response Pricing Assets), III.2.5(a), PDF s. 104-107"
  - title: "ISO-NE Tariff, Section I (tanımlar), yürürlük 2026-11-01"
    url: "https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_1/sect_i.pdf"
    section: "I.2.2, Fast Start Generator, Rapid Response Pricing Asset"
  - title: "SPP Integrated Marketplace Protocols 121, 2026-11-03, yürürlükteki metin"
    url: "https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip"
    section: "§3.1.1, PDF s. 42-45"
  - title: "SPP Market Monitoring Unit, State of the Market 2025"
    url: "https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf"
    section: "Fast start resources, PDF s. 92 (uygunluk ölçütü)"
  - title: "Monitoring Analytics, 2026 Quarterly State of the Market Report for PJM, January through September, Section 3"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec3.pdf"
    section: "PDF s. 2 (5.6 milyar dolar tahmini), s. 13-14 (Fern, sıcak günler), s. 56-59 ve Table 3-32 (PLMP, DLMP, day-ahead farkı), s. 77-78 (virtual kârları)"
  - title: "Monitoring Analytics, 2026 Quarterly State of the Market Report for PJM, January through September, Section 4"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec4.pdf"
    section: "PDF s. 1 (uplift'e bağımlılık), Table 4-1 PDF s. 8, Table 4-2 PDF s. 9 (kim öder), Table 4-15 PDF s. 18, PDF s. 23 (Table 4-25, ünite adları), PDF s. 29 (3 ve 4 Temmuz)"
  - title: "Monitoring Analytics, 2025 State of the Market Report for PJM, Section 4"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec4.pdf"
    section: "PDF s. 2 (2025 uplift kalemleri)"
  - title: "Potomac Economics, 2025 State of the Market Report for the MISO Electricity Markets"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf"
    section: "PDF s. 13 ve 64-65 (ELMP etkisi 1.58 dolar/MWh, acil durum fiyatlaması dahil)"
  - title: "Potomac Economics, 2025 NYISO State of the Market Report"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf"
    section: "PDF s. 23, 24, 87, 192 (offline fast-start tavsiyesi)"
  - title: "Potomac Economics, ISO-NE 2025 External Market Monitor Report"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf"
    section: "PDF s. 14 (fiyat mantığı), s. 18 (CAISO'da fast-start fiyatlaması yok)"
  - title: "Potomac Economics, 2025 State of the Market Report for ERCOT"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf"
    section: "PDF s. 168 (RDPA ve karşı senaryo çalıştırması)"
  - title: "BPA, Day-Ahead Market final policy, 2025-05-09"
    url: "https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/20250509-dam-final-policy.pdf"
    section: "Markets+ ile CAISO karşılaştırması, fast-start satırı"
  - title: "FERC, Fast-Start Pricing NOPR, RM17-3-000, 81 FR 96391, 2016-12-30 (2017-12-29'da geri çekildi)"
    url: "https://www.govinfo.gov/content/pkg/FR-2016-12-30/pdf/2016-30971.pdf"
    section: "s. 96393-96394 (ISO'ların yöntemleri, dipnot 49: convex hull pricing)"
  - title: "PJM Data Miner 2 API Guide"
    url: "https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf"
    section: "LMP feed ve alan adları, gen_specific_uplift_credit"
  - title: "ERCOT EWS, RT 15-Minute Price Adders"
    url: "https://developer.ercot.com/applications/ews/Market%20Information%20Messages/RT%2015-Minute%20Price%20Adders/"
    section: "RTRDPA alanı"
  - title: "gridstatus, açık kaynak istemci kodu (nyiso.py, ikincil kaynak)"
    url: "https://github.com/gridstatus/gridstatus/blob/main/gridstatus/nyiso.py"
    section: "NYISO alan adları"
  - title: "MISO Market Reports, day-ahead ex-ante ve ex-post LMP dosyaları, 2026-11-01"
    url: "https://docs.misoenergy.org/marketreports/20261101_da_expost_lmp.csv"
    section: "2,628 düğüm, 24 saat; ex-ante dosyası 20261101_da_exante_lmp.csv, 2026-12-28'de yeniden okundu"
quiz:
  - q: "Fast-start ünite: teklif 40 dolar/MWh, EcoMax 60 MW, no-load 600 dolar/saat, start-up 1,800 dolar, minimum çalışma 30 dakika. Real-time composite offer kaç olur?"
    choices: ["PJM 80, SPP 80", "PJM 110, SPP 110", "PJM 110, SPP 120", "PJM 50, SPP 50"]
    answer: 2
    why: "Start-up terimi iki kuralda da 1,800 / (60 × 0.5) = 60 eder. PJM no-load'u yalnız EcoMax'a böler: 600 / 60 = 10, toplam 110. SPP no-load'u EcoMax × süreye böler: 600 / 30 = 20, toplam 120. 80 değeri start-up'ı bir saate yayar, yani minimum çalışma süresini unutur. 50 değeri start-up'ı atar. Bu değer minimum çalışma bittikten sonra doğrudur."
  - q: "Yük 150 MW, tek saat. A online, 25 dolar, 0-120 MW. F fast-start, 45 dolar, EcoMin 40, EcoMax 80, no-load 240, start-up 800, minimum çalışma 1 saat. Dağıtım A 110, F 40 MW. Pricing run fiyatıyla toplam uplift kaç dolar olur?"
    choices: ["520", "850", "1,840", "330"]
    answer: 1
    why: "Composite 45 + 800/80 + 240/80 = 58 dolar. Pricing run'da A 120 MW'a çıkar, F'nin son 30 MW'ı fiyatı 58 yapar. F'nin maliyeti 800 + 240 + 40 × 45 = 2,840, geliri 40 × 58 = 2,320, make-whole 520. A 58 dolarda 120 MW ister ama 110 MW üretir: (120 - 110) × (58 - 25) = 330. Toplam 850. 1,840 dispatch fiyatı olan 25 dolardaki uplift'tir. Yalnız 520 ya da yalnız 330 demek, kredilerden birini unutmaktır."
  - q: "Fiyat composite offer'a çıktı, yani F'nin EcoMax'taki ortalama maliyetine eşit. F yine de neden make-whole alıyor?"
    choices: ["F EcoMin'de çalışıyor ve bu çıkıştaki ortalama maliyeti composite'ten yüksek", "Pricing run F'ye 20 MW'lık başlatma emri verdiği için", "Composite yalnız start-up'ı kapsadığı için"]
    answer: 0
    why: "Composite 65 dolar, F'nin 100 MW'taki ortalama maliyetidir. Fiziksel F ise 50 MW üretiyor ve ortalama maliyeti 4,000 / 50 = 80 dolar. Fark 15 × 50 = 750 dolar. Pricing run'daki 20 MW fiyat hesabıdır, kimseye emir gitmez. Composite no-load'u da içerir."
  - q: "Bu derste dispatch fiyatı 30 dolardan pricing fiyatı 65 dolara geçince uplift 700 dolar düşüyor, yükün enerji faturası 7,700 dolar artıyor. Net 7,000 dolar nereye gidiyor?"
    choices: ["F'ye, başlatma maliyetini karşılamak için", "A'ya, 5,950 dolar enerji geliri ve 1,050 dolar LOC olarak", "ISO'ya, tıkanıklık rantı olarak", "Hiçbir yere, çünkü üretim maliyeti arttı"]
    answer: 1
    why: "F her iki durumda da sıfır kârla kapanır. Üretim maliyeti değişmez, 9,100 dolar kalır, çünkü dağıtım aynıdır. Artış A'nın marjıdır: 170 × 35 = 5,950 enerji, artı 1,050 DDLOC. Tek baralı örnekte rant yoktur. Uplift'in düşmesi yükün toplam ödemesinin düştüğü anlamına gelmez."
  - q: "MISO day-ahead'de bir alıcı INDIANA.HUB'da HE18 için 100 MWh aldı. O saat ex-ante LMP 68.27, ex-post LMP 68.36 dolar (2026-11-01). Enerji tutarı kaç dolar olur?"
    choices: ["6,827, çünkü ex-ante bağlayıcı fiyattır", "6,836, çünkü MISO ex-post ile uzlaşır", "6,827 artı ayrı bir 9 dolarlık uplift kalemi"]
    answer: 1
    why: "BPM-002 §4.3 day-ahead cleared talebi Ex Post LMP ile uzlaştırır. Ex-ante, ex-post'un taslağı değildir. İki ayrı optimizasyonun sonucudur ve normal işletmede ex-ante uzlaştırma fiyatı olmaz. 9 dolarlık fark ayrı bir kalem olarak doğmaz, doğrudan fiyatın içindedir."
---

ABD ISO'larının çoğu aynı aralık için iki optimizasyon çözer. **Dispatch run** ünitelere ne yapacaklarını söyler. **Pricing run** piyasanın kaça uzlaşacağını belirler. Bu ayrım, kapalıyken başlatması para tutan ve belli bir çıkışın altına inemeyen hızlı ünitelerden doğar. Bu ünitelere **fast-start** denir. Dispatch run'da fiyat koyamazlar, pricing run'da koyabilirler. Etkisi küçük değildir. PJM'in piyasa izleyicisi (IMM, Independent Market Monitor) 2026 Ocak-Eylül döneminde real-time pricing run ortalamasını \$74.98/MWh, dispatch ortalamasını \$66.07/MWh ölçtü. Fark \$8.90, yani yüzde 13.5. IMM bunu real-time yükle çarpıp \$5.6 milyar buluyor. Bu tek kaynağın tahminidir ve IMM kuralın eleştirmenidir. Her durumda, bir LMP'nin hangi çalıştırmadan geldiğini bilmeden fiyat okunamaz.

## Nasıl çalışır

### Sorun: blok ünite marjinal olamaz

LMP (locational marginal price), bir baradan alınacak bir sonraki MWh'in maliyetidir. Bu tanım sürekli bir optimizasyonda çalışır. Ama bir gaz türbini iki sebeple sürekli değildir.

- **EcoMin.** Ünite açıksa belli bir çıkışın (economic minimum) altına inemez. O MW blok gibi sisteme girer.
- **Commitment maliyeti.** Başlatma (start-up) ve boşta çalışma (no-load) maliyeti MWh başına değildir. Ünite açıldığı için ödenir.

Sonuç şudur: türbin açılmak zorunda kalır, EcoMin'de oturur ve sistemi hareket ettirmez. Bir sonraki MWh'i daha ucuz bir ünite karşılar. Fiyat o ucuz ünitede kalır. Türbin ise maliyetini fiyattan alamaz. Aradaki para uplift olur. Uplift, piyasa fiyatının dışında ödenen yan paradır.

### İki çalıştırma

PJM kuralı açıkça yazar. Day-ahead ve real-time piyasalar önce dispatch run, sonra ayrı bir pricing run çalıştırır. İkisi de aynı iletim kısıtlarını ve rezerv ihtiyacını değerlendirir (M11 §2.1). Real-time'da pricing run'ı LPC (Locational Pricing Calculator) yapar, her 5 dakikada bir (M11 §2.7). Kısıtların aynı olması ceza fiyatının aynı olduğu anlamına gelmez. Day-ahead'de ihlal edilen bir iletim kısıtı varsayılan olarak dispatch run'da \$30,000/MWh, pricing run'da \$2,000/MWh ile fiyatlanır. Real-time'da iki çalıştırma da aynı değeri kullanır, varsayılan \$2,000/MWh (M11 §2.17).

| | Dispatch run | Pricing run |
|---|---|---|
| Ünite limiti | EcoMin ile EcoMax arası | Fast-start için 0 ile EcoMax arası |
| Commitment değişkeni | 0 ya da 1, sabit | 0 ile 1 arası, sürekli |
| Fast-start teklifi | Enerji teklifi | Composite offer |
| Çıktı | MW set point | LMP |
| Uzlaştırmada kullanılan | MW | Fiyat |

Son satır işin özüdür. SPP bunu tek cümleyle söyler: uzlaştırmadaki MW dispatch çözümünden, fiyat pricing çözümünden gelir (Protocols 121 §3.1.1).

### Integer relaxation ve composite offer

**Integer relaxation**, commitment değişkeninin 0 ile 1 arasında bir değer almasına izin vermektir. PJM metni bunu şöyle tanımlar: online bir Eligible Fast-Start Resource'un commitment durumu 0 ile 1 arasına indirilebilir (OA Sch. 1 §2.2). Böylece model ünitenin EcoMin altındaki bir parçasını kullanır ve o parça fiyat koyar.

Bu yetmez, çünkü enerji teklifi hâlâ start-up ve no-load'u içermez. **Composite offer**, bu iki maliyeti MWh'e yayar ve enerji teklifine ekler. Birlikte çalıştıklarında ünite hem esnek görünür hem de gerçek maliyetini fiyata taşır.

PJM'de üç kural yön verir:

- Pricing run yeni ünite açamaz. Dispatch run'da kapalı olan ünite orada da kapalıdır (M11 §2.1).
- Start-up terimi yalnız minimum çalışma süresi boyunca girer, süre 1/12 saate yukarı yuvarlanır. Süre dolunca terim düşer. No-load terimi ünite pool-scheduled olduğu sürece, yani PJM onu programladığı sürece kalır (M11 §2.7.1).
- Bu yolla fiyat koymak için üretim ünitesi, bildirim artı başlatma süresi en çok 1 saat ve minimum çalışma süresi en çok 1 saat olan bir teklifle commit edilmiş olmalıdır. Load response'ta bunun yerine minimum kapalı kalma süresine bakılır (OA Sch. 1 §2.2A(d)). CT, dizel, hidro, batarya, güneş ve rüzgâr varsayılan olarak buna elverişli sayılır. Sahibinin kendi programına koyduğu (self-scheduled) ünite kapsam dışıdır, dinamik programlanan (dynamically scheduled) ünite de öyle (M11 §2.1.1, §2.1.3).

### Bedel: fiyat dağıtımdan kopar

Pricing run'daki MW fiziksel değildir. Model ucuz üniteyi tam yüke çıkarır, gerçekte ise o ünite daha aşağıda kalır. Bu yüzden ucuz ünite yeni fiyatta daha çok üretmek ister ama dispatch onu tutar. Ünitenin talimata uyması için bir kredi gerekir. PJM buna **Dispatch Differential Lost Opportunity Cost** (DDLOC) der ve gerekçesini fast-start ünitelerin esnek olmamasına bağlar (M28 §5.2.9).

Böylece pricing run uplift'i iki kaleme böler. Fast-start ünitenin make-whole'u düşer. Ucuz ünitenin DDLOC'u doğar.

### Ex-ante ve ex-post

MISO aynı fikri ELMP (Extended LMP) adıyla uygular ve iki fiyatı da yayımlar. **Ex-ante LMP** SCED'den (security-constrained economic dispatch) gelir ve fiziksel limitlere uyar. **Ex-post LMP** SCED-Pricing'den gelir ve fast-start limitlerine uymak zorunda değildir (BPM-002 §5.1). Uzlaştırma ex-post iledir (BPM-002 §4.3). PJM ve NYISO fiyatı ileriye dönük hesaplar (M11 §2.7, MST §17.1.2.1.1), ISO-NE ise fiyat aralığının State Estimator çözümüyle hesaplar (MR1 III.2.3). Bu yüzden ex-ante ve ex-post sözcükleri her ISO'da aynı şeyi anlatmaz.

::: dikkat
**Ex-ante taslak, ex-post nihai fiyat değildir.** İkisi iki farklı optimizasyondur ve normal işletmede de ayrışır. Ex-post, düzeltilmiş bir ex-ante olarak okunursa hata yapılır. Ters yönde de hata vardır: MISO'nun real-time ex-post fiyatı önce ön fiyattır ve uzlaştırmaya doğrulamadan sonra gider (BPM-002 §9.1.3).
:::

### Tartışma

Kural 2026 itibarıyla tartışmalıdır ve izleyiciler aynı tarafta değildir. Aşağıdaki görüşler ilgili izleyicinin 2025 ya da 2026 raporlarından gelir.

- **PJM IMM (karşı).** Fast-start fiyatı dağıtımdan koparır ve fiyat sinyali yerine uplift'e bağımlılığı artırır. İzleyici 2026'daki geniş fark için iki sebep sayıyor: Winter Storm Fern'de (Ocak) fast-start CT no-load tekliflerindeki yakıt, ve temmuz ile eylüldeki sıcak günler. O günlerde pricing run, dispatch run'da olmayan kısıt ihlalleri ve rezerv açıkları gösterdi. Temmuzda real-time fark \$29.21/MWh, yani yüzde 40.1 oldu. PJM'de kural 2021-09-01'de başladı (Docket ER19-2722-005).
- **MISO IMM (lehte).** ELMP verimli fiyat oluşumunda "key role" oynar. 2025'te real-time fiyata etkisi, acil durum fiyatlaması dahil \$1.58/MWh. Aynı rapor, büyük LMR (Load Modifying Resource, MISO'nun acil durumda çağırdığı kaynak) çağrılarında fiyatın olduğundan yüksek çıkabildiğini de kabul eder.
- **NYISO MMU (kısmen).** NYISO'nun kuralı ilk uygulayan piyasa olduğunu ve kuralın temel olduğunu söyler. Yine de offline fast-start fiyatlamasının kaldırılmasını ister. Üniteler uyamayacakları schedule alıyor. İzleyici düzeltmenin 2025'te Long Island'da ortalama LBMP'yi (NYISO'nun LMP için kullandığı ad) \$3.7/MWh'e kadar artıracağını hesaplıyor.
- **ISO-NE EMM (kısmen).** Mantığın belli koşullarda rezerv ve enerji fiyatını olduğundan yüksek gösterme eğiliminde olduğunu söyler, çünkü fiyat modeli EcoMin altındaki programlanmamış kapasiteyi saymaz. Kaldırılmasını değil düzeltilmesini önerir.

Kural virtual tekliflerin (fiziksel varlık olmadan verilen finansal teklifler) parasını da taşır. PJM IMM'e göre 2021-09-01 ile 2026-09-30 arasında kümülatif etki INC (sanal arz) tarafında -\$586.8 milyon, DEC (sanal talep) tarafında +\$742.9 milyon, UTC (up-to-congestion) tarafında +\$21.5 milyondur. İzleyicinin verdiği sebep, kuralın real-time fiyatı day-ahead fiyattan daha çok artırmasıdır. DEC day-ahead'de alır, real-time'da satar, bu yüzden kazanır. INC tersini yapar.

## Hesap

### Dispatch run ve pricing run

::: formul
Dispatch run, commitment $u_g\in\{0,1\}$ sabit:

$$\min_{p}\ \sum_g c_g\,p_g\quad\text{s.t.}\quad\sum_g p_g=D\ \ (\lambda),\qquad u_g P^{\min}_g\le p_g\le u_g P^{\max}_g$$

Pricing run, fast-start ünite $F$ için $u_F$ sürekli, teklif composite:

$$\min_{p}\ \sum_{g\ne F} c_g\,p_g+c^{comp}_F\,p_F\quad\text{s.t.}\quad\sum_g p_g=D\ \ (\lambda),\qquad 0\le p_F\le u^{disp}_F P^{\max}_F$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $p_g$ | Ünitenin MW'ı | MW | Dispatch run'da set point, pricing run'da yalnız hesap değeri |
| $c_g$ | Enerji teklifi | \$/MWh | M11 §2.7.1 |
| $D$ | Yük, burada tek baralı | MW | Gerçekte aynı denge ve iletim kısıtları, M11 §2.1 |
| $\lambda$ | Denge kısıtının gölge fiyatı, tek barada LMP | \$/MWh | Pricing run'daki değer uzlaşır |
| $P^{\min}_g$, $P^{\max}_g$ | EcoMin, EcoMax | MW | M11 §2.1 |
| $u^{disp}_F$ | Dispatch run'daki commitment | 0 ya da 1 | PJM'de 0 ise pricing run'da da 0 kalır, M11 §2.1 |

Gerçek problem rezervleri, kayıpları ve iletim kısıtlarını da taşır. Burada sadeleştirilmiş tek baralı biçim var.

### Composite offer

::: formul
$$c^{comp}_{g,s}=c_{g,s}+\frac{SU_g}{P^{\max}_g\times MRT_g}+\frac{NL_g}{P^{\max}_g}$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $c^{comp}_{g,s}$ | $s$ teklif dilimindeki composite offer | \$/MWh | M11 §2.7.1, §5.2.7.2 |
| $c_{g,s}$ | Incremental Energy Offer | \$/MWh | Aynı |
| $SU_g$ | Start-Up Cost | \$ | Yalnız minimum çalışma süresince girer |
| $NL_g$ | No-Load Cost | \$/saat | Ünite çalıştığı sürece girer |
| $P^{\max}_g$ | EcoMax. PJM acil durum ilan ederse Emergency Max | MW | M11 §2.7.1 |
| $MRT_g$ | Minimum Run Time | saat | PJM real-time'da 5 dakikadan kısa süre 5 dakika sayılır. Day-ahead'de 1 saat alınır, M11 §5.2.7.2 |

Bu formül tek değildir. No-load'u yayma biçimi, süre yuvarlaması ve tavan piyasaya göre değişir.

| ISO | Uygunluk | Maliyet biçimi | Süre ve tavan | Offline ünite fiyatta | Kaynak |
|---|---|---|---|---|---|
| PJM | Bildirim + başlatma en çok 1 saat, minimum çalışma en çok 1 saat (load response'ta minimum kapalı kalma) | Yukarıdaki formül. Day-ahead ve real-time | \$1,000 üstü composite taranır. \$2,000'ı aşarsa amortize start-up, sonra no-load kısılabilir | Hayır | M11 §2.1, §2.3.6.3, §2.7.1, §5.2.7.2 |
| MISO | 10 dakikada başlayıp enerji verir, minimum çalışma en çok 1 saat, yakıt kısıtlı değil | $On\times(SU/N+NL)$ amaç fonksiyonunda, day-ahead ve real-time | $SU/N$ yalnız commitment'tan sonraki $N$ saatte; real-time'da $N$ 5 dakikaya yukarı yuvarlanır. Doğrulanmış teklif en çok \$2,000/MWh ile fiyat koyar | Evet, koşullu | BPM-002 §4.3, Att. B §7, §7.1.2, Att. D §6.1.2 |
| NYISO | 30 dakikada yanıt, minimum çalışma en çok 1 saat, flexible teklif | Adjusted Dispatch Costs: minimum ortalama teklif maliyeti. Üstünde teklif eğrisi. Day-ahead ve real-time | Maliyeti en aza indiren çıkışa kadar düz. Start-up day-ahead'de başlatma saatinde, real-time'da yaklaşık ilk 15 dakikada girer | Evet, 10 dakikalık Fixed Block üniteler ikinci geçişte esnek sayılır | MST §2.6, §17.1.1.2, §17.1.2.1.2.2 |
| ISO-NE | Rapid Response Pricing Asset (üretim ünitesinde bildirim + başlatma en çok 30 dakika, minimum çalışma ve minimum kapalı kalma en çok 1 saat), ISO commit etmiş, dispatchable, self-schedule değil | $c+SU/(P^{\max}MRT)+NL/P^{\max}$, yalnız real-time | Süre tabanı 15 dakika, sonuç en çok \$2,000/MWh | Metin yalnız commit edilmişten söz eder | MR1 III.2.4, Section I.2.2 |
| SPP | FSR (Fast-Start Resource): bildirimden sonra 10 dakika içinde minimum çıkışta, minimum çalışma en çok 1 saat; SPP commit etmiş, self-commit değil | $c+SU/(P^{\max}MRT)+NL/(P^{\max}MRT)$, day-ahead ve RTBM (real-time piyasa) | Süre aralığa yukarı yuvarlanır, day-ahead'de 1 saat. Enerji teklif tavanı composite'e uygulanır | Metin yalnız commit edilmişten söz eder | Protocols 121 §3.1.1; SPP MMU 2025 |
| CAISO | 2026-06 itibarıyla fast-start fiyatlaması yok. Markets+ içerir | | | | Potomac ISO-NE EMM 2025 ve BPA 2025, iki ikincil kaynak |
| ERCOT | Burada öğretilmiyor: ERCOT protokolleri bu ağdan açılmıyor. Okuyabildiğimiz en yakın yapı RDPA'dır (reliability deployment price adder), ikinci bir karşı senaryo çalıştırmasından gelir | | | | Potomac ERCOT 2025, ikincil |

MISO'da offline fast-start ünite şu iki koşuldan biri varsa pricing'e girer: SCED enerji ya da rezerv ihtiyacını karşılayamazsa, ya da MISO'nun izlediği bir kısıt ihlal edilmişse ve ünitenin shift factor'ü mutlak değerde en az yüzde 6 ise (Att. B §7.1.2). Real-time'da böyle bir ünitenin commitment maliyeti, minimum çalışma süresi ile 1/3 saatten kısa olanına yayılır (Att. D §6.1.2.2).

### ELMP biçimi

MISO composite yazmaz. Commitment değişkenini doğrudan amaç fonksiyonuna koyar. Aşağıdaki saatlik day-ahead biçimidir. Real-time'da aralık 5 dakika olduğu için maliyet terimleri ayrıca 12'ye bölünür (Att. D §6.1.2.1).

::: formul
$$\min\ \sum_r\sum_s c_{r,s}\,p_{r,s}+\sum_{r\in FSR}On_r\Big(\frac{SU_r}{N_r}+NL_r\Big)+\dots$$

$$0\le On_r\le 1,\qquad On_r\,Min_r\le p_r\le On_r\,Max_r$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $On_r$ | Sürekli commitment payı | 0 ile 1 arası | BPM-002 Att. B §7.2.1.1 |
| $N_r$ | Minimum çalışma süresi. Day-ahead'de offline ünitenin süresi saate, real-time'da süre 5 dakikaya yukarı yuvarlanır | saat | Att. B §7.1.2.1, §7.1.2.2, Att. D §6.1.2 |
| $Min_r$, $Max_r$ | Ünite limitleri, $On_r$ ile ölçeklenir | MW | Att. B §7.2.1.2, §7.2.1.4 |

Düz bir teklifte bir MW'ın maliyeti $c+(SU/N+NL)/Max$ olur. $N=1$ iken bu, PJM composite'inin aynısıdır.

### Convex hull fiyatı ve duality gap

Bu tür fiyatın kuramsal bir ölçütü vardır: **convex hull fiyatı**. FERC'in 2016'daki, sonra geri çektiği önerisi bunu start-up ve no-load maliyetlerinin fiyatı etkilemesini sağlayan bir matematik tekniği olarak anar (81 FR 96394). Bu fiyat, ünitelerin gerçek ve konveks olmayan maliyet yapısından türetilen Lagrange fonksiyonunu en büyük yapan fiyattır.

::: formul
$$L(\lambda)=\lambda D+\sum_g\min_{(u,p)\in X_g}\big[C_g(u,p)-\lambda p\big],\qquad \lambda^{CH}=\arg\max_\lambda L(\lambda)$$

$$\text{Uplift}(\lambda)=\sum_g\big[\pi^{*}_g(\lambda)-\pi_g(\lambda)\big]=C^{*}-L(\lambda)$$
:::

| Terim | Anlamı | Birim |
|---|---|---|
| $X_g$ | Ünitenin gerçek olanak kümesi: kapalı ya da EcoMin ile EcoMax arası | |
| $C_g$ | Start-up, no-load ve enerji dahil maliyet | \$ |
| $C^{*}$ | Gerçek commitment probleminin optimum maliyeti | \$ |
| $\pi^{*}_g(\lambda)$ | Ünitenin $\lambda$ fiyatında en iyi kârı | \$ |
| $\pi_g(\lambda)$ | Dağıtılan MW'taki gerçek kârı | \$ |
| $C^{*}-L(\lambda^{CH})$ | Duality gap | \$ |

İkinci satır bu hesabın neden önemli olduğunu gösterir. Yük $\lambda D$ öderse ve bu para üreticilere giderse, fiyatın bıraktığı toplam "kaçırılan kâr" tam olarak $C^{*}-L(\lambda)$ olur. Hull fiyatı bu farkı en küçük yapan fiyattır. Uplift sıfır olmaz, çünkü gerçek sistem konveks değildir. Bu eşitlik cebirsel bir sonuçtur ve örnekte kodla kontrol edildi. Gerçek ISO verisiyle test edilmedi.

Tek dönemde ve düz teklifte, $On$ değişkenini 0 ile 1 arasında serbest bırakmak, ünitenin olanak kümesini convex hull'u ile değiştirmekle aynıdır. O zaman gevşetilmiş fiyat ile hull fiyatı aynı çıkar, aşağıdaki A, B ve C bölümlerinde olduğu gibi. Gerçek kurallar yalnız fast-start üniteleri gevşetir ve start-up'ı saatlere yayar, bu yüzden orada aynı çıkmaları gerekmez. Bu paragraf dersin kendi türetmesidir, tarife kuralı değildir.

### Uplift kalemleri

::: formul
Make-whole, tek pencere için sadeleştirilmiş:

$$MW_F=\max\big(SU+NL\,h+c_F\,p_F\,h-LMP\,p_F\,h,\ 0\big)$$

PJM Dispatch Differential LOC, 5 dakikalık aralıkta:

$$RAC^{price}=Q^{exp}\times LMP-\text{Offer}(Q^{exp})$$

$$RAC^{disp}=\max(Q^{disp}LMP,\ Q^{meter}LMP)-\min\big(\text{Cost}(Q^{disp}),\ \text{Cost}(Q^{meter})\big)$$

$$DDLOC=\max(RAC^{price}-RAC^{disp},\ 0)$$

PJM genel LOC, pool-scheduled ünite, 5 dakikalık aralıkta:

$$LOC=\max\Big(\frac{LOC\ Dev\times LMP-\text{Total LOC Offer}}{12},\ 0\Big)$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $h$ | Pencere süresi | saat | Gerçek netleme ISO'ya göre değişir |
| $Q^{exp}$ | LMP'de Final Offer'a göre Desired MW, stability limit ile sınırlı | MW | M28 §5.2.9 |
| $Q^{disp}$ | SCED set point | MW | Aynı |
| $Q^{meter}$ | 5 dakikalık revenue data MW | MW | Aynı |
| $\text{Offer}(Q)$, $\text{Cost}(Q)$ | Final Offer altında $Q$'ya kadar integral | \$ | Aynı |
| $RAC$ | Revenue above cost | \$ | Aynı |
| $LOC\ Dev$ | Desired MW eksi gerçek çıkış | MW | M28 §5.2.6.1 |
| Total LOC Offer | Committed Offer ile Final Offer'dan yüksek olanın LOC Dev boyunca integrali | \$/saat, 12'ye bölünür | Aynı |

DDLOC yalnız balancing piyasasında hesaplanır. Yalnız enerji için dağıtılan pool-scheduled ya da dispatchable self-scheduled ünite alır. Regülasyon ya da yan hizmet için dağıtılan, ya da iletim için elle yönlendirilen ünite alamaz (M28 §5.2.9). Faturası RTO genelinde, kayıplar ve Direct Charging Energy hariç real-time yük artı export payına göre kesilir (M28 §5.3.6). Genel LOC ise virtual teklifler dahil sapmalara (deviation) yazılır (IMM 2026 Q3 Section 4, Table 4-2).

::: dikkat
**LOC ile DDLOC iki ayrı kalemdir.** LOC, PJM bir üniteyi iletim ya da güvenilirlik için kıstığında ödenir. DDLOC, ünite yalnız pricing run ile dispatch run ayrıştığı için geride kaldığında ödenir. 2025'te PJM'de LOC \$43.0 milyon, DDLOC \$2.1 milyondu. 2026 Ocak-Eylül'de \$208.9 milyon ve \$6.9 milyon oldu. İkisini toplayıp fast-start'a yazma.
:::

## Örnek

::: ornek
**Sayıların türü.** A, B, C, D, E ve F bölümleri örnektir, piyasa verisi değildir. G bölümünde sayılar gerçektir ve tarihlidir. Hesaplar Python ile çalıştırıldı, LP'ler HiGHS ile çözüldü.

**A. Bir saat, iki ünite (örnek).** Yük 220 MW. A online, \$30, 0-200 MW. F fast-start, \$50, EcoMin 50 MW, EcoMax 100 MW, no-load \$500/saat, start-up \$1,000, MRT 1 saat.

1. **Commitment.** A tek başına 200 MW verir, 220 MW'a yetmez. F açılır. F 50 MW'ın altına inemez, bu yüzden A 170 MW'a düşer.
2. **Maliyet.** A 5,100, F enerji 2,500, no-load 500, start-up 1,000. Toplam $C^{*}$ = **\$9,100**. F'nin payı \$4,000, yani 50 MW'ta ortalama \$80/MWh.
3. **Dispatch run.** F EcoMin'de sabit. Hareket edebilen tek ünite A. **LMP \$30**.
4. **Composite.** Start-up terimi 1,000 / (100 × 1) = 10. No-load terimi 500 / 100 = 5. Toplam 50 + 10 + 5 = **\$65**. Bu, F'nin 100 MW'taki ortalama maliyetidir.
5. **Pricing run.** F 0-100 MW esnek, teklifi \$65. A 200 MW'a çıkar, F son 20 MW'ı verir. **LMP \$65**. Fiziksel dağıtım A 170, F 50 olarak kalır.
6. **Make-whole, \$65'te.** F'nin geliri 50 × 65 = 3,250, maliyeti 4,000. Make-whole **\$750**.
7. **DDLOC, \$65'te.** A \$65'te 200 MW ister, 170 MW üretir. $RAC^{price}$ = 200 × 65 - 200 × 30 = 7,000. $RAC^{disp}$ = 170 × 65 - 170 × 30 = 5,950. Fark **\$1,050** saatlik eşdeğer, 5 dakikalık aralıkta \$87.50.

| Fiyat | Yük öder | A enerji geliri | F enerji geliri | Make-whole | DDLOC | Toplam uplift | Yük + uplift |
|---|---:|---:|---:|---:|---:|---:|---:|
| \$30, dispatch | 6,600 | 5,100 | 1,500 | 2,500 | 0 | **2,500** | 9,100 |
| \$65, pricing | 14,300 | 11,050 | 3,250 | 750 | 1,050 | **1,800** | 16,100 |
| Fark | +7,700 | +5,950 | +1,750 | -1,750 | +1,050 | **-700** | +7,000 |

Uplift \$700 düşer. Yükün enerji faturası \$7,700 artar. Net \$7,000 A'nın marjıdır: 5,950 enerji ve 1,050 DDLOC. F her iki satırda da sıfır kârla kapanır. Üretim maliyeti \$9,100'de kalır, çünkü dağıtım değişmez.

**B. Aynı saat, MISO biçimi (örnek).** Değişkenler $p_A$, $p_F$, $On$. Amaç 30 $p_A$ + 50 $p_F$ + 1,500 $On$. Kısıtlar 50 $On$ ≤ $p_F$ ≤ 100 $On$.

1. 20 MW için $On$ 0.2 ile 0.4 arasında olabilir. En ucuzu 0.2.
2. F'den bir MW 50 + 1,500 / 100 = \$65 tutar.
3. LP sonucu $p_A$ = 200, $p_F$ = 20, $On$ = 0.2, fiyat **\$65**, amaç 7,300.

**C. Hull fiyatı ve uplift (örnek).** $L(\lambda)$ dual'ı LP'siz, 0-120 aralığında 1 sentlik ızgarada tarandı. Tepe \$65'te, değer **\$7,300**. Gap 9,100 - 7,300 = **\$1,800**.

| $\lambda$ | $L(\lambda)$ | $C^{*}-L$ | A'nın kaçırdığı | F'nin kaçırdığı |
|---:|---:|---:|---:|---:|
| 30 | 6,600 | 2,500 | 0 | 2,500 |
| 40 | 6,800 | 2,300 | 300 | 2,000 |
| 50 | 7,000 | 2,100 | 600 | 1,500 |
| 60 | 7,200 | 1,900 | 900 | 1,000 |
| **65** | **7,300** | **1,800** | **1,050** | **750** |
| 70 | 6,900 | 2,200 | 1,200 | 1,000 |
| 80 | 6,100 | 3,000 | 1,500 | 1,500 |

Her satırda iki sütunun toplamı $C^{*}-L$ eder. \$65'e kadar F sütunu make-whole'dur. \$65'in üstünde F sütununa F'nin kaçırdığı kâr da girer, çünkü F artık 100 MW istemektedir. $L$'nin eğimi \$65'in altında +20 MW, üstünde -80 MW'tır. Bunlar yük eksi gevşetilmiş arzdır: 220 - 200 ve 220 - 300. Hull fiyatı bu farkın işaret değiştirdiği yerdir.

**D. Sonraki saat ve başka yük (örnek).**

1. Yük ikinci saat de 220 MW kalsın. MRT doldu, start-up terimi düşer. Composite 50 + 5 = **\$55**. Yük \$12,100 öder. Make-whole 3,000 - 2,750 = \$250, DDLOC (55 - 30) × 30 = \$750, uplift **\$1,000**.
2. Yük 270 MW olsun. F EcoMin'den kurtulur: A 200, F 70. Dispatch LMP **\$50**, pricing LMP **\$65**. Make-whole \$1,500'den \$450'ye iner. A zaten tam yükte, DDLOC sıfır. Gap \$450, yine uplift'e eşit.
3. Yük 190 MW olsun. A tek başına yeter. F açılmaz (5,700 dolara karşı 8,200 dolar), pricing run onu kullanamaz, LMP \$30 kalır.

**E. Üç ünite, sıkışık saat (örnek).** Yük 112 MW. A \$20, 0-60 MW. B \$35, 0-40 MW. C fast-start, \$50, EcoMin 20, EcoMax 50, no-load \$200, start-up \$1,000, MRT 1 saat.

1. Dispatch: A 60, B 32, C 20. LMP **\$35**. C'nin maliyeti 2,200, geliri 700, make-whole \$1,500.
2. Composite 50 + 1,000 / 50 + 200 / 50 = **\$74**.
3. Pricing: A 60, B 40, C 12. LMP **\$74**.
4. C'nin geliri 20 × 74 = 1,480, make-whole **\$720**.
5. B \$74'te 40 MW ister, 32 MW üretir. $RAC^{price}$ = 40 × 39 = 1,560, $RAC^{disp}$ = 32 × 39 = 1,248. DDLOC **\$312**.
6. Toplam uplift 1,032, yani \$468 düşüş. Gap sağlaması: 4,520 - 3,488 = 1,032.
7. Yük 112 MW için \$3,920 yerine \$8,288 öder, \$4,368 fazla.

**F. Genel LOC (örnek).** PJM bir üniteyi iletim için 40 MW kısıyor. LMP \$62, teklif \$45. Aralık başına (40 × 62 - 40 × 45) / 12 = **\$56.67**. Bir saatte **\$680.00**.

**Aynı ünite, farklı kurallar (örnek).** A bölümündeki F, düz \$50 teklifle.

| Minimum çalışma | PJM real-time, ISO-NE | SPP | PJM day-ahead |
|---:|---:|---:|---:|
| 1 saat | \$65 | \$65 | \$65 |
| 0.5 saat | \$75 | \$80 | \$65 |
| 0.25 saat | \$95 | \$110 | \$65 |

ISO-NE'de 6 dakikalık MRT de 15 dakikaya tamamlanır, sonuç yine \$95 olur. SPP'nin kendi örneği de farkı gösterir: offer \$15, start-up \$100, no-load \$50, EcoMax 10 MW, MRT 26 dakika. Day-ahead \$30, RTBM \$45. PJM biçimi aynı üniteye real-time'da \$40 verirdi. Bu bir yazım hatası değildir, SPP kuralı no-load'u bilerek süreye de böler.

NYISO eğriye bakar. Day-ahead'de başlatma saatini al. F'nin teklifi ilk 80 MW \$50, son 20 MW \$58 olsun. Minimum ortalama maliyet 100 MW'ta **\$66.60**, 80 MW'ta \$68.75. Eğri düz \$66.60 olur. PJM biçimi aynı dilimlere \$65 ve \$73 verir.

**G. Gerçek sayılar.**

1. PJM real-time, 2026 Ocak-Eylül, yük ağırlıklı: PLMP (pricing run LMP) \$74.98, DLMP (dispatch LMP) \$66.07. İzleyicinin kendi yuvarlamasıyla fark **\$8.90**. Day-ahead'de işaret döner: PLMP \$72.73, DLMP \$74.39, fark **-\$1.66**. Bunun sebebi fast-start değildir. Sebep penalty factor'dür: dispatch run'da \$30,000, pricing run'da \$2,000. 2026-01-27 günü 7:00'de başlayan saatte day-ahead dispatch fiyatı pricing fiyatının \$5,060 üstündeydi.
2. MISO day-ahead, 2026-11-01: 2,628 düğüm × 24 saat = 63,072 düğüm-saat. Ex-ante ve ex-post 39,963 satırda (yüzde 63.4) en az yarım sent ayrışıyor. Bu satırlarda ortalama fark \$0.071, bütün satırlarda \$0.045. En büyük fark \$2.53, `CLEC.HOLCRKSOL` HE16. `INDIANA.HUB` HE18 ex-ante \$68.27, ex-post \$68.36, fark \$0.09. Bu tek bir ılıman gündür. Dar farkı sıkışık günlere genelleme.
3. PJM uplift, 2025: toplam \$764.8 milyon, bunun \$2.1 milyonu DDLOC, yani yüzde 0.27. 2026 Ocak-Eylül: \$1,405.8 milyon ve \$6.9 milyon, yani yüzde 0.49. Bu DDLOC'un \$5.1 milyonu iki günden geldi, 3 ve 4 Temmuz. O dokuz ayda DDLOC oranı ortalama \$0.010/MWh, günlük en çok \$0.851/MWh oldu. Oyuncak örnekte DDLOC uplift'in yüzde 58.3'üdür. Bu oran gerçeği temsil etmez. Mekanizmayı gösterir, ölçeği göstermez.
:::

::: dikkat
**"Fast-start uplift'i düşürür" eksik bir cümledir.** Örnekte uplift \$700 düşerken yükün faturası \$7,700 artar. PJM'de 2026 Ocak-Eylül için DDLOC \$6.9 milyon, izleyicinin fiyat etkisi tahmini \$5.6 milyardır. Asıl kalem fiyattır. MISO IMM'in savunması da burada durur: fiyat oluşumu daha verimli olur. Bu ders o tartışmayı kapatmaz.

**Fiyat 20 MW'ı işaret ediyor diye F 20 MW üretmez.** Pricing run'ın MW'ı kimseye emir olarak gitmez. Uzlaştırmadaki MW dispatch'ten gelir. Bu yüzden F'nin make-whole'u sıfıra inmez: composite EcoMax'taki ortalama maliyettir, F ise EcoMin'de çalışır.
:::

## Laboratuvar

Yükü 190, 220 ve 270 MW yap, sonra hazır ISO-NE ve SPP ayarlarıyla kısa minimum çalışma süresinin composite'i ve uplift'i nasıl değiştirdiğini izle.

{{lab:fast-start}}

## Veride nerede görürsün

::: veri
| Sistem | Dispatch tarafı fiyat | Uzlaşan fiyat | Alan |
|---|---|---|---|
| MISO day-ahead | `YYYYMMDD_da_exante_lmp.csv` | `YYYYMMDD_da_expost_lmp.csv`, 13:30-16:30 EPT arası | Satırlar `Node`, `Value` = `LMP`, `MCC`, `MLC`, sütunlar `HE 1` - `HE 24`, saatler hep EST |
| MISO real-time | `YYYYMMDD_5min_exante_lmp.xlsx`, API `GetExAnteLmp` | API `GetRealTimeFiveMinExPost`, `YYYYMMDD_rt_lmp_prelim.csv`, `YYYYMMDD_rt_lmp_final.csv` | Saatlik değer 5 dakikalık ex-post'un süre ağırlıklı ortalamasıdır |
| MISO canlı özet | `GetLmpConsolidatedTable` bloğu `DayAheadExAnteLMP` | Aynı API, `DayAheadExPostLMP` | 2026-12-28'de 316 düğüm |
| PJM | Data Miner 2 API kılavuzunda DLMP feed'i yok. Aylık ortalamalar IMM 2026 Q3 raporu Section 3, Table 3-32'de | Data Miner 2 `da_hrl_lmps`, `rt_unverified_fivemin_lmps`, `rt_fivemin_hrl_lmps`, `rt_hrl_lmps` | `total_lmp_da` ve real-time karşılığı |
| SPP | DLMP protokolde tanımlı, yayımlanan dosyası bulunamadı | `DA-LMP-SL`, `RTBM-LMP-SL` | `LMP`, `MEC`, `MCC`, `MLC` |
| NYISO | Bulunamadı | `damlbmp`, `realtime` | `LBMP ($/MWHr)` |
| ISO-NE | Bulunamadı | `lmp_5min_YYYYMMDD_HH-HH.csv`, `lmp_rt_final_YYYYMMDD.csv` | `LMP` |
| ERCOT | Bu derste yok | `NP6-788-CD`, EWS `RT15MinPriceAdders` | `RTRDPA` karşı senaryo adder'ıdır |
| PJM uplift | | IMM 2026 Q3 Section 4, Table 4-15 | `Lost opportunity cost` ve `Dispatch differential LOC` oranları, \$/MWh |

Yayımlanan LMP uzlaşan fiyattır, yani pricing run değeridir. Bu ders için bakılan feed'lerde iki fiyatı yan yana yalnız MISO yayımlıyor. PJM'de ünite bazında uplift gizli değildir: Data Miner 2'de `gen_specific_uplift_credit` feed'i vardır (üretici, zone, kredi türü, tutar) ve izleyici en çok DDLOC alan on üniteyi adıyla yazar (Table 4-25). PJM alan adları Data Miner 2 API kılavuzundan, ERCOT'unki geliştirici sayfalarından gelir. NYISO'nunki `gridstatus` istemcisinin kodundandır, ikincil kaynaktır. Bu üçünden canlı satır açılmadı. MISO dosyaları 2026-12-28'de yeniden okundu.
:::
