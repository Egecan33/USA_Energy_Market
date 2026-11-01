---
id: scuc-sced
track: fiyat
title: "SCUC ve SCED: ünite kararı ve dağıtım"
minutes: 30
status: taslak
as_of: 2026-11-01
labs: []
sources:
  - title: "MISO BPM-002 Energy and Operating Reserve Markets, r26, Attachment B"
    url: "https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip"
    section: "§2 (süreç sırası); §4.1, §4.1.5 (SCUC amaç fonksiyonu, basamaklı teklif); §4.2.1.23, §4.2.1.38, §4.2.1.39 (minimum çalışma ve limit kısıtları); §4.2.5.1 (güç dengesi); §6.1, §6.2.1.7, §6.2.1.9 (SCED); §7.2.1.2, §7.2.1.4 (SCED-Pricing limitleri)"
    date: "2025-09-30"
  - title: "MISO BPM-002 r26, ana metin"
    url: "https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip"
    section: "Exhibit 2-1 (takvim); §5 (gerçek zaman motorları); Revision History"
    date: "2025-09-30"
  - title: "PJM Manual 11: Energy & Ancillary Services Market Operations, Rev. 137"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf"
    section: "§2.3.1 (takvim); §2.5.1 ile §2.5.3.3 (ASO, IT SCED, RT SCED, ATM, PDF s. 60-61); §2.5.4 (gün içi RAC); §2.7 (LPC); §5.2.6 (RSC, SPD, SFT, PDF s. 151)"
    date: "2026-07-28"
  - title: "PJM Operating Agreement, Schedule 1"
    url: "https://www.pjm.com/directory/merged-tariffs/oa.pdf"
    section: "§2.6(a) (day-ahead aşamaları)"
    date: "2023-06-01"
  - title: "PJM Manual 03: Transmission Operations"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m03.pdf"
    section: "Tek arıza sonrası yüklenme kuralı ve termik limit kademeleri"
    date: "Bölüm tarihi okunmadı"
  - title: "SPP Integrated Marketplace Protocols v120 (yürürlükteki metin)"
    url: "https://www.spp.org/Documents/78065/Integrated%20Marketplace%20Protocols%20120.zip"
    section: "§3.1.1 (dispatch ve pricing çözümü); §4.3.1 (09:30 CPT); §4.3.2, §4.3.2.3 (Day-Ahead RUC); §4.4.1 (Intra-Day RUC)"
    date: "Dosya 2026-10-16"
  - title: "NYISO Market Services Tariff"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "§4.2.5 (programların gizliliği); §17.1.2, §17.1.2.1 (RTC, RTD, geçişler); §21 Attachment F"
    date: "Yayım 2026-10-29"
  - title: "ISO-NE Market Rule 1"
    url: "https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf"
    section: "III.1.10.9, III.2.5, III.2.6, III.2.7A(e)"
    date: "2026-11-01"
  - title: "Potomac Economics, 2025 State of the Market Report for ERCOT (ikincil kaynak)"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf"
    section: "PDF s. 8-9, 30, 34, 74, 160-168"
    date: "2026-06"
  - title: "ERCOT public API spec"
    url: "https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json"
    section: "NP6-322-CD, NP4-523-CD, /np3-965-er/60_sced_smne_gen_res"
    date: "2026-11-01'de okundu"
  - title: "16 Texas Administrative Code §25.506"
    url: "https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-506"
    section: "(c) (60 gün sonra kaynak bazlı veri)"
    date: "2026-11-01'de okundu"
  - title: "SPP, RTO Expansion"
    url: "https://www.spp.org/western-services/rto-expansion/"
    section: "Batı Enterkoneksiyonu genişlemesi"
    date: "2026-04-01"
  - title: "PJM Data Miner 2 API Guide"
    url: "https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf"
    section: "da_hrl_lmps, rt_fivemin_hrl_lmps, five_min_itsced_lmps, ops_init_commit, energy_market_offers, gen_specific_uplift_credit"
    date: "2026-11-01'de okundu"
  - title: "MISO, Day-Ahead Cleared Offers Readers Guide"
    url: "https://docs.misoenergy.org/marketreports/Day-Ahead%20Cleared%20Offers_Day-Ahead%20Cleared%20Offers%20Readers%20Guide.pdf"
    section: "Maskeleme ve yayım gecikmesi"
    date: "2026-11-01'de okundu"
  - title: "PJM MRC ve MIC materyalleri (arama özeti, ikincil kaynak)"
    url: "https://www.pjm.com/-/media/DotCom/committees-groups/committees/mic/2026/20261007/20261007-item-04-3---wind--solar-resource-dispatch-in-real-time-market-clearing-engines---manual-11-revisions---executive-summary.pdf"
    section: "ER26-852-000, M11 Rev. 138 taslağı"
    date: "2026-10-07"
quiz:
  - q: "Ana örnekte G2'nin no-load teklifi $300/h yerine $400/h olsun. Başka hiçbir şey değişmesin. Commitment, fiyatlar ve G2'nin make-whole ödemesi ne olur?"
    choices:
      - "Commitment ve fiyatlar aynı kalır, make-whole $2,900 olur"
      - "Saat 2 fiyatı $35'ten $35.83'e çıkar, make-whole $2,700 kalır"
      - "G2 commitment dışına çıkar, G3 onun yerine girer"
      - "Fiyatlar aynı kalır, make-whole $2,700 kalır"
    answer: 0
    why: "G2 iki saat çalışır, yani toplam maliyet $200 artar ve $25,800 olur. En iyi commitment yine aynıdır, ikinci aday $26,600'dır. No-load, SCED'in amaç fonksiyonunda yoktur, bu yüzden dual değişmez ve fiyatlar 20, 35, 20 kalır. G2'nin as-bid maliyeti $8,300, geliri $5,400'dür. Fark $2,900'dür. $35.83 şıkkı $100'lük artışı saat 2'nin 120 MWh'ine bölüp fiyata ekler. SCED bunu yapmaz."
  - q: "PJM RT SCED'de bir ünitenin önceki dispatch'i 180 MW, State Estimator çıktısı 150 MW, yukarı ramp 4 MW/dk, aşağı ramp 2 MW/dk. ATM kaç MW olur?"
    choices:
      - "180 MW, çünkü ATM önceki dispatch'tir"
      - "170 MW"
      - "150 MW, çünkü ünite orada duruyor"
      - "140 MW"
    answer: 1
    why: "Ulaşılabilir bant 150 - 2×5 = 140 ile 150 + 4×5 = 170 MW'tır. Önceki dispatch 180 MW bandın üstünde kalır, bu yüzden ATM bandın tavanına oturur. Formül: min(max(180, 140), 170) = 170. ATM önceki dispatch'e yalnız o değer bandın içindeyse eşittir."
  - q: "Gerçek zaman örneğinde yük 330 MW, G1'in ATM'si 235 MW, yukarı rampası 3 MW/dk ve fiyat $35. G1'in yukarı rampası 8 MW/dk olursa (aşağı ramp 3 kalır, önceki dispatch 240, SE 220) ne olur?"
    choices:
      - "ATM 235 kalır, G1 250 MW üretir, fiyat $35 kalır"
      - "ATM 240 olur, G1 270 MW, G2 60 MW üretir, fiyat $20 olur"
      - "ATM 260 olur, G1 280 MW üretir, fiyat $35 kalır"
      - "ATM 240 olur, G1 280 MW, G2 50 MW üretir, fiyat $20 olur"
    answer: 1
    why: "Bant 205 ile 260 MW olur, önceki dispatch 240 içeride kaldığı için ATM 240'tır. Bu aralıkta üst sınır 240 + 8×5 = 280 MW'tır. G2 Pmin'de 60 MW kalır, G1 kalan 270 MW'ı alır ve sınıra değmez. Bir sonraki MW G1'den gelir, fiyat $20 olur. Son şık G2'yi Pmin'in altına indirir, bu olurlu değildir."
  - q: "Bir ünitenin Pmin değeri 100 MW, Pmax değeri 300 MW. SCED ona 30 MW yukarı rezerv ve 20 MW aşağı regülasyon atıyor. Enerji baz noktası hangi aralıkta kalmalıdır?"
    choices:
      - "100 ile 300 MW"
      - "70 ile 300 MW, çünkü enerji artı rezerv Pmin'in üstünde kalmalıdır"
      - "100 ile 270 MW"
      - "120 ile 270 MW"
    answer: 3
    why: "Yukarı ürünler Pmax'tan pay alır: p + 30 ≤ 300, yani p ≤ 270. Aşağı ürün Pmin'den pay alır: p - 20 ≥ 100, yani p ≥ 120. MISO'nun limit kısıtları bu yöndedir (BPM-002 Ek B §7.2.1.2, §7.2.1.4). İkinci şık yaygın hatadır: rezervi alt sınıra eklersen enerji minimum yükün altına iner, ünite bunu fiziksel olarak yapamaz."
  - q: "Ana örneğin saat 3'ünde G2 $35'lik teklifle 60 MW çalışıyor, ama fiyat $20. Neden?"
    choices:
      - "G2 Pmin'de sabittir. Yük 1 MW artarsa bunu G1 karşılar, fiyatı G1 belirler. G2 o saatte $900 kaybeder"
      - "Fiyat çalışan birimlerin MW ağırlıklı ortalamasıdır"
      - "Rezerv kısıtı bağlayıcıdır ve fiyatı aşağı çeker"
      - "Bu bir hatadır. Çalışan en pahalı ünite her zaman fiyatı belirler"
    answer: 0
    why: "LMP, bir sonraki MW'ın maliyetidir. G2 alt sınırda durur, ek MW'ı G1 verir ve maliyet $20 artar. Çalışan en pahalı ünite fiyatı belirlemez. Fiyatı, iki yönde de hareket edebilen ünite belirler. G2 o saatte (35 - 20) × 60 = $900 kaybeder. Bu kayıp, $1,200 start-up ve $600 no-load ile birlikte $2,700'lük make-whole'u oluşturur."
---

ABD'nin organize elektrik piyasalarında fiyatı bir ihale defteri değil, iki optimizasyon üretir. **SCUC** (security-constrained unit commitment, güvenlik kısıtlı ünite kararı) hangi ünitelerin hangi saatlerde çalışacağına karar verir. **SCED** (security-constrained economic dispatch, güvenlik kısıtlı ekonomik dağıtım) bu kararı sabit alır, her üniteye MW verir ve dual değişkenleriyle fiyatı çıkarır. Yani LMP (locational marginal price, düğümsel marjinal fiyat) doğrudan çözülen bir sayı değildir, SCED'in yan ürünüdür. Bu iki problemi kurabilen biri, bir ünitenin neden çalıştığını, fiyatın neden o değerde olduğunu ve uplift'in nereden doğduğunu sayıyla açıklayabilir.

## Nasıl çalışır

**İki soru, iki matematik.** "Çalışsın mı?" sorusu evet ya da hayır ister, yani tam sayı değişkenidir. SCUC bu yüzden MILP'tir (mixed-integer linear program). "Kaç MW?" sorusu süreklidir, SCED bu yüzden LP'dir (linear program). Fiyatı ikincisi verir, çünkü dual değişken yalnız LP'de anlamlıdır. MISO kendi süreç sırasını şöyle yazar: Pre-SCUC, SCUC, Pre-SCED, SCED, SCED-Pricing, iletim contingency analizi, Post-SCED.

**Commitment nedir.** Commitment, ünitenin açık olma kararıdır. Bir ünite üç şeyi teklif eder: start-up (\$ başına çalıştırma), no-load (saatlik, üretimden bağımsız sabit maliyet) ve enerji eğrisi (\$/MWh). SCUC üçünü birlikte görür. Ayrıca üniteyi bağlayan fiziksel sınırları da görür: Pmin (ünite açıksa inemeyeceği minimum yük), Pmax, minimum çalışma süresi, ramp hızı, maksimum start sayısı.

**"Security-constrained" ne demek.** Model, normal akışın yanında bir arıza sonrası akışı da sınırlar. PJM hatları normal limitte tutar. Tek bir arızadan sonra kalanların emergency limitte kalmasını da arıza olmadan önce sağlar. Bu, arıza olmadan önce üretimi kaydırmak demektir. PJM'in day-ahead motorunda SFT (Simultaneous Feasibility Test) AC contingency analizi yapar, ihlalleri kısıt denklemine çevirir ve dispatch motoruna geri yollar.

**Bir gün boyunca koşu sırası.** Beş ISO'da (PJM, MISO, SPP, NYISO, ISO-NE) yapı aynıdır:

1. Day-ahead: SCUC teklifler ve bid'lerle commitment seçer. Virtual bid'ler de buradadır. Ardından SCED ve pricing çalışır, day-ahead LMP çıkar.
2. Reliability commitment: ISO, teklif edilen talebi değil kendi yük tahminini koyar. Eksik kapasite varsa ek ünite açar.
3. Gerçek zaman: Commitment büyük ölçüde sabittir. SCED 5 dakikada bir, ileri bir hedef zaman için MW ve fiyat üretir.

Saat saat takvim `piyasa-takvimi` dersindedir.

**Dispatch run ve pricing run.** Yayımlanan fiyat çoğu piyasada dispatch LP'sinin ham duali değildir. PJM'de RT SCED yalnız dispatch çözer: "RT SCED does not perform a pricing run solution". Fiyatı sonra LPC (Locational Pricing Calculator) hesaplar. MISO'da SCED'den sonra SCED-Pricing çalışır. Ayrıntı `pricing-run` dersindedir. Bu derste fiyat, dispatch LP'sinin dualidir.

**Piyasalar nasıl ayrılır (2026-11-01).**

| Piyasa | Day-ahead motoru | Reliability commitment | Gerçek zaman | Dispatch ve fiyat |
|---|---|---|---|---|
| PJM | RSC (MILP, 48 saat), SPD (LP), SFT | RAC, ayrıca 09:00, 14:15, 18:00 hedefli gün içi koşular | ASO 30 dakika, IT SCED 2 saat çok aralıklı, RT SCED 5 dakika | RT SCED dispatch, LPC fiyat |
| MISO | SCUC, SCED, SCED-Pricing (Ek B) | Post-DA RAC 18:00'a kadar, sonra Intra-Day RAC (Ek C) | UDS 5 dakikalık hedef, yaklaşık 4 saniyede bir setpoint (Ek D) | SCED, sonra SCED-Pricing |
| SPP | DA Market, kapanış 09:30 CPT | Day-Ahead RUC 13:45 CPT, Intra-Day RUC en az 4 saatte bir | RTBM SCED 5 dakika | "dispatch solution and pricing solution are executed independent of each other" |
| NYISO | Day-ahead | RTC 15 dakikalık adımlarla değerlendirir | RTD 5 dakika, 50-60 dakikaya yayılan 5 zaman noktası, yalnız ilki bağlar | Pass 1 ve 2. Pass 3 "reserved for future use" |
| ISO-NE | Day-ahead | Re-Offer Period, sonra reserve adequacy koşuları | Unit Dispatch System 5 dakika, sonra LMP programı | Fiyatlar aralığın State Estimator gerçekleşmelerini kullanır |
| ERCOT | DAM. Protokol metni bu ders için okunamadı | DRUC ve HRUC var (ikincil kaynak) | SCED, 2025-12-05'ten beri enerji ve yan hizmetleri birlikte optimize eder | Doğrulanmadı |
| CAISO | Tarife ve BPM bu ders için okunamadı | `RUC` koşusu veride görünür | Pazar adları: HASP, RTPD, RTM | Doğrulanmadı |

### 2025 ve 2026'da ne değişti

| Tarih | Piyasa | Değişiklik | Durum |
|---|---|---|---|
| 2025-09-30 | MISO | BPM-002 r26: VOLL (value of lost load) güncellemesi. Metin \$10,000 Pricing VOLL gösterir | Yürürlükte |
| 2025-12-05 | ERCOT | RTC+B: SCED enerji ve yan hizmeti birlikte çözer, ORDC adder yerine ASDC (ancillary service demand curve) gelir, ESR state of charge SCED'e girer | Yürürlükte (ikincil kaynak) |
| 2026-04-01 | SPP | Batı Enterkoneksiyonuna genişleme. Fiyatlama Balancing Authority Area bazında $MEC_b$ kullanır | Yürürlükte |
| 2026-05-01 | CAISO | EDAM PacifiCorp ile başladı, Portland General Electric 2026-10-01'de katıldı. LMP formülüne etkisi okunamadı | Basın kaynağı |
| 2026-07-28 | PJM | M11 Rev. 137 | Yürürlükte |
| 2026-10-16 | SPP | Protocols v120a: bekleyen değişiklikler | FERC onayı bekliyor. Bu ders yürürlükteki v120'yi kullanır |
| 2026 | PJM | Rüzgar ve güneşin gerçek zaman motorlarında dispatch'i (ER26-852-000) | Devam ediyor (arama özeti) |
| 2026-12-01 | PJM | M11 Rev. 138: Regulation Redesign Phase 2, Regulation-Up ve Regulation-Down ayrılır | Planlı. 2026-10-28 oylamasının sonucu doğrulanmadı |

## Hesap

Aşağıdaki biçim MISO'nun yayımladığı amaç fonksiyonu ve kısıt listesinden yazılmıştır. MISO formülasyonun tamamını yayımlar: Ek B day-ahead, Ek C reliability commitment, Ek D gerçek zaman.

::: formul
**SCUC amaç fonksiyonu**

$$\min_{u,v,p,r}\ \sum_{t}\sum_{g}\Big[SU_g\,v_{g,t}+NL_g\,u_{g,t}+\sum_{s}c_{g,s}\,p_{g,s,t}+\sum_{a}\rho^{a}_{g,t}\,r^{a}_{g,t}\Big]-\sum_{t}\sum_{d}\sum_{s}B_{d,s}\,q_{d,s,t}+\Pi$$

**Güç dengesi**

$$\sum_{g}\sum_{s}p_{g,s,t}+\text{imports}+\text{virtual supply}=\sum_{d}\text{fixed demand}\,(1+\ell)+\sum_{d}\sum_{s}q_{d,s,t}+\text{exports}+\text{virtual demand}\qquad(\lambda_t)$$

**İletim, her kısıt ve saat için**

$$\sum_{i}S_{i,k}\,\big(\text{net injection}_{i,t}\big)\le F_k\qquad(\mu_{k,t})$$

**Ünite limitleri, yöne göre ayrı**

$$\sum_{s}p_{g,s,t}+\sum_{a\in up}r^{a}_{g,t}\le P^{\max}_{g}\,u_{g,t},\qquad \sum_{s}p_{g,s,t}-r^{down}_{g,t}\ge P^{\min}_{g}\,u_{g,t}$$

**Zaman bağları**

$$v_{g,t}\ge u_{g,t}-u_{g,t-1},\qquad \sum_{\tau=t}^{t+UT_g-1}u_{g,\tau}\ge UT_g\,v_{g,t}$$

**Rezerv gereksinimi**

$$\sum_{g}r^{a}_{g,t}\ge R^{a}_{t}$$

Bunlara ramp, minimum down time, maksimum start ve enerji limitleri eklenir.

**SCED, binary'ler sabit**

$$\min_{p,r}\ \sum_{g}\sum_{s}c_{g,s}\,p_{g,s}+\sum_{g}\sum_{a}\rho^{a}_{g}\,r^{a}_{g}-\sum_{a}\sum_{m}V^{a}_{m}\,x^{a}_{m}+\Pi$$

**LMP**

$$LMP_i=\lambda-\sum_{k}S_{i,k}\,\mu_k$$

**PJM başlangıç noktası**

$$ATM=\min\big(\max(\text{previous dispatch},\ SE-RR^{dn}\times 5),\ SE+RR^{up}\times 5\big)$$

**Gerçek zaman ramp bandı**

$$ATM-RR^{dn}\,\Delta t\le p_g\le ATM+RR^{up}\,\Delta t$$
:::

Son satır, M11'in sözle anlattığı adımın denklem halidir. M11 bunu formül olarak vermez.

| Terim | Anlam | Birim | Kaynak |
|---|---|---|---|
| $t$, $g$, $s$, $a$, $d$ | Saat, kaynak, teklif basamağı, rezerv ürünü, talep | indis | BPM-002 Ek B §4.1 |
| $u_{g,t}$ | Açık ya da kapalı | 0 veya 1 | Ek B §4.2 |
| $v_{g,t}$ | Start-up bayrağı | 0 veya 1 | Ek B §4.2.1.12, §4.2.1.13 |
| $p_{g,s,t}$ | Teklif basamağında temizlenen enerji | MW | Ek B §4.1.5 |
| $r^{a}_{g,t}$ | Temizlenen rezerv | MW | Ek B §4.1.12, §4.1.13 |
| $q_{d,s,t}$ | Temizlenen fiyat duyarlı talep | MW | Ek B §4.1.6 |
| $SU_g$ | Start-up teklifi | \$ / start | Ek B §4.1.1 |
| $NL_g$ | No-load teklifi | \$/h | Ek B §4.1.3 |
| $c_{g,s}$ | Enerji teklifi, basamaklı eğriye çevrilir | \$/MWh | Ek B §4.1.5 |
| $\rho^{a}_{g,t}$ | Rezerv teklifi | \$/MWh | Ek B §4.1.12, §4.1.13 |
| $B_{d,s}$ | Talep bid değeri | \$/MWh | Ek B §4.1.6 |
| $\Pi$ | Gevşetilen kısıtların ceza maliyeti | \$ | Ek B §4.1.20. PJM: M11 §5.2.6 |
| $\ell$ | Kayıp oranı, sabit talebe uygulanır | oran | Ek B §4.2.5.1 |
| $\lambda_t$ | Güç dengesinin duali, enerji değeri | \$/MWh | BPM-002 denklem 5-1 ile 5-9 |
| $S_{i,k}$ | $i$ barasının $k$ kısıtındaki shift factor'ü | MW/MW | Aynı |
| $F_k$ | Kısıt limiti | MW | Aynı |
| $\mu_{k,t}$ | Kısıtın gölge fiyatı | \$/MWh | Aynı |
| $P^{\min}_g$, $P^{\max}_g$ | Alt ve üst limit | MW | Ek B §4.2.1.38, §4.2.1.39, §6.2.1.7, §6.2.1.9 |
| $r^{down}_{g,t}$ | Aşağı yönlü regülasyon | MW | Ek B §7.2.1.4 |
| $UT_g$ | Minimum çalışma süresi | saat | Ek B §4.2.1.23 |
| $R^{a}_t$ | Rezerv gereksinimi | MW | Ek B §3.29 ile §3.32 |
| $V^{a}_{m}$, $x^{a}_{m}$ | Rezerv talep eğrisinin basamak değeri ve o basamakta temizlenen miktar | \$/MWh, MW | Ek B §5.4, §6.1 |
| $ATM$ | Achievable Target MW | MW | PJM M11 §2.5.3.3 |
| $SE$ | State Estimator çıktısı | MW | Aynı |
| $RR^{up}$, $RR^{dn}$ | Çalışma anındaki ramp hızı | MW/dk | Aynı |
| $\Delta t$ | Ramp penceresi. PJM'de ikinci 5 dakikalık dilim | dk | Aynı |

**Yapının okunuşu.** SCUC amacında start-up ve no-load vardır. SCED amacında yoktur. BPM-002 §4.1 ile §6.1 yan yana okununca fark budur. MISO'nun SCUC listesi ayrıca DRR Type I shut-down ve curtailment maliyetleri, dispatchable import ve export, virtual, ramp capability ve acil durum cezalarını içerir. Enerji eğrisi önce basamaklara çevrilir: "The energy offer curve must be converted to an approximated stepped curve in order to linearize the SCUC optimization problem" (§4.1.5).

**Piyasalar nerede ayrılır.**

- PJM day-ahead üç aşamalıdır: Resource Scheduling and Commitment, daha tam kısıt setiyle ikinci aşama ve Three Pivotal Supplier testi, sonra Scheduling Pricing and Dispatch (Operating Agreement Sch. 1 §2.6(a)).
- PJM RSC, 48 saatlik pencerede çözer. MISO'nun day-ahead SCED'i tek saati çözer (§6.1).
- PJM RT SCED hedef zamanı, çalışmadan 8-10 dakika sonrasıdır ve 5 dakikalık dilime yuvarlanır. İlk dilimde ATM, ikincide ramp kullanılır.
- NYISO RTD çok noktalı çözer, yalnız ilk nokta bağlayıcıdır.
- Virtual bid'ler PJM, MISO, SPP, NYISO ve ISO-NE'nin day-ahead temizlemesine girer. ERCOT ve CAISO metni okunamadı.

## Örnek

::: ornek
**Örnektir. Girdiler uydurmadır, yalnız kural kaynaklıdır.** Üç ünite, üç saat, her saat 30 MW spinning reserve. Kod MILP'i HiGHS ile çözer, sonra 512 commitment'ın tamamını LP ile sayar. İki yol aynı sonucu verir.

| Ünite | Pmin MW | Pmax MW | Enerji \$/MWh | No-load \$/h | Start-up \$ | Başlangıç | Min. çalışma |
|---|---|---|---|---|---|---|---|
| G1 | 100 | 300 | 20 | 500 | 3,000 | Açık | 1 saat |
| G2 | 60 | 200 | 35 | 300 | 1,200 | Kapalı | 2 saat |
| G3 | 20 | 100 | 60 | 100 | 200 | Kapalı | 1 saat |

Yük: saat 1 260 MW, saat 2 420 MW, saat 3 300 MW. Rezerv, açık ünitelerin boş kapasitesiyle sağlanır: $\sum P^{\max}u-\sum p\ge 30$. Yük tek baradadır, kayıp yoktur.

**Adım 1. Arama uzayı.** 3 ünite × 3 saat, $2^9=512$ aday eder.

| Durum | Aday |
|---|---|
| Minimum çalışma kuralını bozan | 192 |
| Dispatch'i olursuz olan (kapasite, rezerv ya da Pmin yüzünden) | 294 |
| Olurlu | 26 |

100 ünite ve 24 saatte aday sayısı yaklaşık $10^{722}$ olur. Bu yüzden sayım yerine MILP kullanılır.

**Adım 2. En ucuz adaylar.** Sabit, no-load artı start-up toplamıdır.

| Sıra | G1 | G2 | G3 | Sabit \$ | Enerji \$ | Toplam \$ |
|---|---|---|---|---|---|---|
| 1 | 1,1,1 | 0,1,1 | 0,0,0 | 3,300 | 22,300 | **25,600** |
| 2 | 1,1,1 | 0,1,1 | 0,1,0 | 3,600 | 22,800 | 26,400 |
| 3 | 1,1,1 | 0,1,1 | 0,0,1 | 3,600 | 23,100 | 26,700 |
| 4 | 1,1,1 | 0,1,1 | 1,0,0 | 3,600 | 23,100 | 26,700 |
| 5 | 1,1,1 | 1,1,0 | 0,0,1 | 3,600 | 23,100 | 26,700 |
| 6 | 1,1,1 | 1,1,1 | 0,0,0 | 3,600 | 23,200 | 26,800 |

Kazanan tek toplamı üstten doğrular. G1: $(260+300+240)\times 20+3\times 500=$ \$17,500. G2: $(120+60)\times 35+2\times 300+1{,}200=$ \$8,100. Toplam \$25,600.

**Adım 3. Neden bu commitment.**

- Saat 2: Yük 420 MW. G1 ile G3 en çok 400 MW verir. G2 şarttır.
- Saat 3: G2'nin 2 saatlik minimum çalışması onu açık tutar. G1 en çok 240 MW alır, çünkü G2 60 MW'ın altına inemez.
- Saat 1: G1 tek başına yeter. Boş kapasite 40 MW, 30 MW rezervi karşılar.

**Adım 4. SCED, commitment sabit.**

| Saat | Yük MW | G1 MW | G2 MW | G3 MW | Boş kapasite MW | Fiyat \$/MWh | +1 MW maliyeti \$ |
|---|---|---|---|---|---|---|---|
| 1 | 260 | 260 | 0 | 0 | 40 | 20 | 20 |
| 2 | 420 | 300 | 120 | 0 | 80 | 35 | 35 |
| 3 | 300 | 240 | 60 | 0 | 200 | 20 | 20 |

Fiyat, LP'nin güç dengesi dualidir. Yükü 1 MW artırıp LP'yi yeniden çözmek aynı sayıyı verir. Enerji \$22,300, sabit \$3,300, toplam \$25,600.

Kısıt dualleri nedenini söyler:

- Saat 2: G1 Pmax'tadır, üst limit duali \$15. G1'in bir MW daha kapasitesi \$15 kazandırırdı.
- Saat 3: G2 Pmin'de durur, alt limit duali \$15. G2'nin Pmin'de kalması MW başına \$15'a mal olur.
- Rezerv kısıtı üç saatte de gevşektir (10, 50, 170 MW pay), duali sıfırdır. Rezerv seçilen commitment'ı fiyatlamaz, ama bazı adayları eler.

**Adım 5. Kim ne kazanır.**

| Ünite | MWh | Gelir \$ | Enerji \$ | No-load \$ | Start-up \$ | As-bid \$ | Make-whole \$ | Marj \$ |
|---|---|---|---|---|---|---|---|---|
| G1 | 800 | 20,500 | 16,000 | 1,500 | 0 | 17,500 | 0 | +3,000 |
| G2 | 180 | 5,400 | 6,300 | 600 | 1,200 | 8,100 | 2,700 | -2,700 |
| G3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

G2'nin \$2,700'lük açığı üç parçadır: start-up \$1,200, no-load \$600, saat 3 enerji kaybı $(35-20)\times 60=$ \$900. MWh başına maliyeti \$45, ortalama geliri \$30'dur. G1'in +\$3,000'i saat 2 kârı $(35-20)\times 300=$ \$4,500 eksi \$1,500 no-load'dur.

**Adım 6. Para kapanır mı.** Yük \$25,900 öder, üreticiler \$25,900 alır. Make-whole \$2,700 eklenince toplam ödeme \$28,600 olur. As-bid maliyet \$25,600'dür. Fark \$3,000, G1'in marjıdır.

**Adım 7. Hangi kısıt ne kadar değerli.** Kuralları tek tek gevşetip yeniden çözelim.

| G2 min. çalışma | Rezerv MW | Maliyet \$ | Değişen | Make-whole \$ |
|---|---|---|---|---|
| 2 saat | 30 | 25,600 | Temel durum | 2,700 |
| 1 saat | 30 | 25,500 | Saat 3: G2 kapanır, G1 280 MW, G3 20 MW | 2,600 |
| 2 saat | 0 | 25,600 | Değişmez | 2,700 |
| 1 saat | 0 | 24,400 | Saat 3: G1 tek başına 300 MW | 1,500 |

İki kural tek tek \$100 ve \$0 kazandırır, birlikte \$1,200 kazandırır. Saat 3'te ikisi de G1'in tek başına çalışmasını engeller. Biri kalkınca öteki yine engeller. Son satırda G1 tam Pmax'tadır, saat 3'ün duali tek anlamlı değildir, bu yüzden fiyat yazmıyoruz.

**Adım 8. Güvenlik kısıtını ekle.** G1 A barasında, G2, G3 ve yük B barasında olsun. A'dan B'ye iki hat var. Biri düşerse kalan hat $F$ MW taşır, yani $p_{G1}\le F$ ve $S_{A}=1$. Referans B'dir.

| | $F=280$ MW | $F=250$ MW |
|---|---|---|
| Olurlu commitment | 26 | 22 |
| Değişen commitment | Yok | G3 saat 1'de açılır |
| G1 MW, saat 1-3 | 260, 280, 240 | 240, 250, 240 |
| G2 MW, saat 1-3 | 0, 140, 60 | 0, 170, 60 |
| G3 MW, saat 1-3 | 0, 0, 0 | 20, 0, 0 |
| Toplam maliyet \$ | 25,900 (+300) | 27,450 (+1,850) |
| $\lambda$ (B fiyatı) \$/MWh | 20, 35, 20 | 20, 35, 20 |
| $\mu$ \$/MWh | 0, 15, 0 | 0, 15, 0 |
| $LMP_A$ \$/MWh | 20, 20, 20 | 20, 20, 20 |
| Tıkanıklık rantı \$ | 4,200 | 3,750 |

$LMP_A=\lambda-S_A\mu=35-1\times 15=$ \$20. $F=250$ durumu asıl dersi verir. G1 saat 1'de 260 MW basamaz, G3 Pmin'de 20 MW ile girer ve G1 240'a iner. Hat o saatte bağlamaz, fiyat \$20 kalır. Maliyet \$1,850 artar ama fiyat tablosu aynıdır. Fark uplift'e gider: G1 \$1,500, G2 \$2,700, G3 \$1,100, toplam \$5,300. Kontrol: üretici geliri \$22,150 artı uplift \$5,300 eder \$27,450, as-bid toplamına eşittir. Yük \$25,900 öder, fark \$3,750 rant olarak kalır. Make-whole burada üç saatlik pencerede hesaplandı.

**Adım 9. Gerçek zamana geç, ATM.** G1 için $RR^{up}=RR^{dn}=3$ MW/dk, önceki dispatch 240 MW.

| SE MW | Bant MW | İç max | ATM MW | Durum |
|---|---|---|---|---|
| 238 | 223 ile 253 | 240 | 240 | Önceki dispatch bant içinde |
| 220 | 205 ile 235 | 240 | 235 | Üstünde kaldı, tavana oturur |
| 262 | 247 ile 277 | 247 | 247 | Altında kaldı, tabana oturur |

**Adım 10. Ramp fiyatı nasıl değiştirir.** Saat 3'teyiz. Commitment sabit: G1 ve G2. G1 geride kaldı, $SE=220$, ATM 235, ikinci dilim için bant 220 ile 250 MW. G2 için ATM 60, ramp 10 MW/dk, bant 60 ile 110 MW. Örnek sadeleştirilmiştir: rezerv yok, ramp bandı iki yöne 5 dakikadır.

| Hedef yük MW | Ramp | G1 MW | G2 MW | $\lambda$ \$/MWh | Enerji maliyeti \$/h | Bağlayan |
|---|---|---|---|---|---|---|
| 300 | Var | 240 | 60 | 20 | 6,900 | G2 Pmin |
| 330 | Var | 250 | 80 | 35 | 7,800 | G1 ramp üst sınırı, dual \$15 |
| 330 | Yok | 270 | 60 | 20 | 7,500 | G2 Pmin |

G1'in 50 MW boş kapasitesi vardır ama ramp izin vermez, \$35'lik G2 marjinal olur. Bedel \$300/h, 5 dakikada \$25'tir. Kapasite yetmesine rağmen fiyat sıçrar.
:::

::: dikkat
**Fiyat maliyetin tamamını taşımaz.** SCED amacında start-up ve no-load yoktur, bu yüzden dual onları göremez. Ana örnekte G2'nin maliyeti \$45/MWh, çalıştığı saatlerdeki fiyatlar \$35 ve \$20'dir. Fark piyasa fiyatından değil, make-whole'dan gelir. Adı piyasaya göre değişir (RSG, NCPC, BPCG gibi). Hesap `uplift-mantigi` dersindedir.
:::

::: dikkat
**Çalışan en pahalı ünite fiyatı belirlemez.** Fiyatı, bir sonraki MW'ı verebilen ünite belirler. Pmin'de duran, Pmax'ta duran ya da ramp sınırına dayanan ünite marjinal değildir. Saat 3'te \$35'lik ünite çalışırken fiyat \$20'dir. Adım 10'da tersi olur: \$20'lik ünitenin boş kapasitesi varken fiyat \$35'tir.
:::

::: dikkat
**Rezerv alt sınıra eklenmez.** $P^{\min}u\le p+r\le P^{\max}u$ yazmak yanlıştır, enerji minimum yükün altına iner. Yukarı rezerv üst sınıra, aşağı regülasyon alt sınıra girer. MISO metni: `ClearedEnergy(r,h) − ClearedRegRes1(r,h) ≥ On(r,h)*MinLimit(r,h) − MinLimitViolation(r,h)`.
:::

## Veride nerede görürsün

::: veri
**SCED'in sonucu, enerji değeri ve LMP.**

| Sistem | Rapor | Alan | Not |
|---|---|---|---|
| PJM Data Miner 2 | `da_hrl_lmps` | `total_lmp_da`, `system_energy_price_da` (alan adları gridstatus üzerinden, ikincil) | Saatlik, `pnode_id` bazında |
| PJM Data Miner 2 | `rt_fivemin_hrl_lmps` | Enerji, tıkanıklık, kayıp sütunları | 5 dakika. Doğrulanmamış canlı hali `rt_unverified_fivemin_lmps` |
| PJM Data Miner 2 | `five_min_itsced_lmps` | IT SCED ileriye dönük LMP | Tahmin, uzlaştırma fiyatı değil |
| ERCOT | NP6-322-CD | `sced_system_lambda` | Her SCED koşusu |
| ERCOT | NP4-523-CD | `/dam_system_lambda` | Day-ahead |
| SPP | RTBM-MC | `SMP` | 5 dakika |
| MISO | Ex-post LMP dosyaları | MEC yayımlanmaz, çıkarmayla bulunur | Bileşen hesabı `lmp-bilesenleri` dersinde |

**Ünite başına commitment ve baz nokta.** Hiçbir ABD piyasası teslimattan önce ünite bazlı üretim planı yayımlamaz. Bu bir negatif sonuçtur, okunan belgelere dayanır ve CAISO tarafı ikincil kaynaktır. NYISO: "All schedules shall be considered proprietary" (MST §4.2.5). Görebildiklerin:

| Sistem | Rapor | Alan | Gecikme |
|---|---|---|---|
| ERCOT | NP3-965-ER, Generation Resource Data | Base Point, HSL, LSL, Telemetered Net Output, Output Schedule, SCED eğrileri, start-up ve minimum generation teklifleri | 60 gün, isimli |
| ERCOT | NP3-966-ER | Awarded Quantity, Resource Status, HSL, LSL | 60 gün, isimli |
| ERCOT | NP3-991-EX | Tüm COP revizyonları: status, HSL, LSL | 60 gün, isimli |
| MISO | `_da_co.zip`, `_rt_co.zip` | Unit Code (maskeli), limitler, cleared MW, 10 fiyat ve MW çifti. RT dosyasında saatte 12 cleared-MW sütunu | 90 gün |
| PJM | `energy_market_offers` | `unit_code`, MW ve fiyat çiftleri, no-load, cold, intermediate, hot start, min run time | 4 ay, maskeli |
| PJM | `ops_init_commit` | Bölge, eco max, sebep | Ünite değil, bölge düzeyi |
| MISO | `RealTimeRSGCommitments` | Kısıt metni, toplam eco max, `NUM_RESOURCES` | Ünite değil, küme |
| NYISO, ISO-NE | Maskeli teklif dosyaları | İsimsiz teklifler | 3 ile 4 ay |

**Make-whole.** PJM `gen_specific_uplift_credit` kaynak bazlıdır, aylıktır, bir ay gecikir. MISO `_Total_Uplift_by_Resource.xlsx` CPNode adıyla yayımlar. Commitment görünmese bile uplift satırı, bir ünitenin fiyatın desteklemediği bir saatte çalıştığını ele verir.

**SPP.** Day-Ahead RUC sonuçları katılımcılara iletilir (§4.3.2.3), bu dersin okuduğu kamuya açık fiyat dosyalarında ünite bazlı commitment yoktur.
:::
