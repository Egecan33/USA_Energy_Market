---
id: lole-elcc
track: kapasite
title: "LOLE, EUE ve ELCC: bir MW kaç MW sayılır"
minutes: 30
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: []
sources:
  - title: "PJM Manual 20A: Resource Adequacy Analysis, Rev. 3 (2026-06-24)"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m20a.pdf"
    section: "1.2, 1.3, 2.4, 2.5, 2.6, 2.7"
  - title: "PJM, 2026 ELCC and Reserve Requirement Study (2026-10-30)"
    url: "https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/2026-pjm-elcc-rrs.pdf"
    section: "Tablo 2, 3, 21 ile 26, 33, 34, 36; LOLP Model and ELCC Class Ratings; ELCC Resource Performance Adjustment; Accredited UCAP, Tablo 23, dipnot 5 ve 6; ileri yıl tablosu (havuz faktörü)"
  - title: "PJM, 2029/2030 BRA ELCC Class Ratings"
    url: "https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/29-30-bra-elcc-class-ratings.pdf"
    section: "Sınıf tablosu"
  - title: "PJM, 2028/2029 BRA ELCC Class Ratings"
    url: "https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/28-29-bra-elcc-class-ratings.pdf"
    section: "Sınıf tablosu"
  - title: "PJM, 2027/2028 BRA ELCC Class Ratings"
    url: "https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/2027-28-bra-elcc-class-ratings.pdf"
    section: "Sınıf tablosu"
  - title: "PJM, 2029/30 information for loss-of-load hours"
    url: "https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/29-30-info-for-loss-of-load-hours.xlsx"
    section: "Weight, Margin, LOLEFlag, Load, ActualTimeStampPerfDay sütunları"
  - title: "PJM, 2029/30 hourly load scenarios"
    url: "https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/29-30-hourly-load-scenarios.xlsx"
    section: "A1993 ile M2024 sütunları"
  - title: "PJM, 2029/2030 Planning Period Parameters for Base Residual Auction"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction-report.pdf"
    section: "Tavan, taban, Reference Resource AUCAP factor"
  - title: "PJM, 2028/2029 Base Residual Auction Results Report (2026-07-14)"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf"
    section: "Marjinal ELCC'nin 2025/26'dan beri kullanımı"
  - title: "PJM 2029/2030 Base Residual Auction Report, 2026-12-22"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-bra-results-report.pdf"
    section: "PDF sayfaları: Tablo 1 (s. 7), tavan ve taban (s. 8), Tablo 2 (s. 9)"
  - title: "PJM Manual 18: The Capacity Market, Rev. 63"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf"
    section: "5.7.2"
  - title: "PJM OATT, Attachment DD, §5.10 sayfa damgası 2026-10-31, ER26-3661-000"
    url: "https://www.pjm.com/pjmfiles/directory/merged-tariffs/oatt.pdf"
    section: "5.10(a)(i), collar ve bittiği yıl"
  - title: "PJM RPM auction schedule"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.xlsx"
    section: "2029/30 BRA penceresi, 2030/31 ön ELCC puanları"
  - title: "Monitoring Analytics, PJM 2025 State of the Market, Section 5"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec5.pdf"
    section: "ELCC eleştirisi"
  - title: "MISO BPM-011 Resource Adequacy, r35 (2026-10-01)"
    url: "https://cdn.misoenergy.org/BPM-011%20Resource%20Adequacy110405.zip"
    section: "LOLE ekindeki mevsim kriteri; Schedule 53 eki 1.2"
  - title: "MISO, PY 2026-2027 LOLE Study Report"
    url: "https://cdn.misoenergy.org/PY%202026-2027%20LOLE%20Study%20Report728909.pdf"
    section: "Tablo ES-1, ES-2; rüzgâr ve güneş ELCC"
  - title: "Potomac Economics, 2025 State of the Market Report for MISO"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf"
    section: "DLOL planı, mevcut güneş akreditasyonu"
  - title: "ISO-NE, CAR-SA design update (2026-09-08)"
    url: "https://www.iso-ne.com/static-assets/documents/100039/a04a_mc-rc-tc_2026_09_08-10_overview_summary_design_updates.pdf"
    section: "Mevsimsel LOLE bölüşümü, rMRI, MRIC"
  - title: "ISO-NE, CAR-SA updated proposal, NEPOOL Markets Committee, 2026-11-04"
    url: "https://www.iso-ne.com/static-assets/documents/100040/a03a_2026_11_4-5_car-sa_iso_updated_proposal_presentation.pdf"
    section: "Slayt 8: üç yıllık geçiş (öneri)"
  - title: "Potomac Economics, NYISO 2025 State of the Market Report"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf"
    section: "Appendix VI, CAF değerleri"
  - title: "16 Texas Administrative Code §25.508 (LII kopyası)"
    url: "https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-508"
    section: "ERCOT güvenilirlik standardı"
  - title: "Potomac Economics, 2025 State of the Market Report for ERCOT"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf"
    section: "V.E, System-Wide Offer Cap"
  - title: "SPP OATT Attachment AA, Section 4 (2026-04-01, ER26-1144-000)"
    url: "https://sppviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/5TariffSections/17047.pdf"
    section: "Base PRM ve LOLE ölçütü. Yükümlülük §5 (17048.pdf), akreditasyon §15 (27476.pdf) aynı klasörde"
  - title: "SPP, 2026 Winter Resource Adequacy Report (2026-12-15)"
    url: "https://www.spp.org/Documents/78603/2026%20SPP%20Winter%20Resource%20Adequacy%20Report.pdf"
    section: "2026/27 kışı base PRM ve ACAP PRM; PBA ve ELCC"
  - title: "SPP, 2026 Summer Resource Adequacy Report"
    url: "https://www.spp.org/Documents/76932/2026%20SPP%20Summer%20Resource%20Adequacy%20Report.pdf"
    section: "2026 yazı base PRM ve ACAP PRM"
quiz:
  - q: "Bir model 1,000 eşit olasılıklı yıl simüle ediyor. 40 yılda açık çıkıyor. Bu yılların her birinde 2 açık günü, her günde 5 saat, her saatte 300 MW açık var. LOLE, LOLH ve EUE nedir?"
    choices:
      - "0.04 gün/yıl, 0.2 saat/yıl, 60 MWh/yıl"
      - "0.08 gün/yıl, 0.4 saat/yıl, 120 MWh/yıl"
      - "0.08 gün/yıl, 0.4 saat/yıl, 300 MWh/yıl"
      - "2 gün/yıl, 10 saat/yıl, 3,000 MWh/yıl"
    answer: 1
    why: "Hepsi tüm yıllar üzerinden ortalamadır, yalnız kötü yıllar üzerinden değil. LOLE = 40 × 2 / 1,000 = 0.08. LOLH = 40 × 2 × 5 / 1,000 = 0.4. EUE = 40 × 2 × 5 × 300 / 1,000 = 120. Son seçenek açık yaşanan yılın değeridir, beklenen değer değildir."
  - q: "PJM 2029/30 Table 25: Portfolio EUE 2,183.70 MWh. 100 MW perfect capacity sonrası EUE 2,138.41 MWh. 100 MW landfill gas sonrası EUE 2,161.15 MWh. Sınıf puanı kaçtır?"
    choices:
      - "%49.8"
      - "%99.0"
      - "%101.1"
      - "%1.0"
    answer: 0
    why: "Puan iki azalmanın oranıdır, iki EUE seviyesinin oranı değil. Landfill azalması 2,183.70 − 2,161.15 = 22.55 MWh. Perfect azalması 45.29 MWh. 22.55 / 45.29 = %49.8, PJM %50 yayımlar. %99.0 seviyeleri böler, %1.0 azalmayı toplam EUE'ye böler."
  - q: "Bir Gas CC'nin ICAP'i 400 MW, sınıf puanı %75, performans düzeltmesi 1.02, CIR'ı 300 MW. Fiyat $337.83/MW-day UCAP. Yıllık kapasite geliri ne olur?"
    choices:
      - "$27.74m"
      - "$36.99m"
      - "$37.73m"
      - "$49.32m"
    answer: 1
    why: "Önce formül: 400 × 0.75 × 1.02 = 306 MW. CIR bunu 300 MW'a keser, çünkü AUCAP = min(CIR, formül). 300 × $337.83 × 365 = $36.99m. $37.73m tavanı unutur. $27.74m puanı CIR'a da uygular. $49.32m ICAP'i UCAP sanır."
  - q: "PJM'de 2028/29'dan 2029/30'a LOLE 0.1 gün/yılda kaldı. LOLH 0.348'den 0.377'ye, EUE 1,793.5'ten 2,183.7 MWh'e çıktı. Doğru okuma hangisi?"
    choices:
      - "LOLE aynı kaldığı için risk aynı kaldı. EUE'deki artış ölçüm hatasıdır."
      - "Sistem bir yıl sonra 1-in-10 kriterini aşıyor."
      - "LOLE her çalışmada yük ölçeklenerek 0.1'e çözülür. Bu yüzden risk süre ve derinlikte, yani LOLH ve EUE'de görünür."
      - "LOLE ve EUE aynı kaynağa dayanmadığı için karşılaştırılamaz."
    answer: 2
    why: "LOLE tasarım gereği 0.1'dir, PJM de bunu söyler. Sabit bir sayı yıldan yıla değişimi gösteremez. Aynı kriterde açık günü başına süre 3.48 saatten 3.77 saate, açık günü başına enerji 17,935 MWh'ten 21,837 MWh'e çıktı. Bu yüzden izlenecek sayılar LOLH, EUE ve mevsim paylarıdır."
  - q: "Gas CT'nin PJM kayıp saatlerindeki kullanılabilirliği yazın %97.2, kışın %56.6. Kayıp saatlerin kış payı %80'den %95'e çıkarsa kullanılabilirliğin risk ağırlıklı ortalaması ne yapar?"
    choices:
      - "Değişmez, çünkü santral aynıdır."
      - "Yaklaşık 6 puan düşer."
      - "Yaklaşık 6 puan artar."
      - "Yaklaşık 41 puan düşer."
    answer: 1
    why: "Ortalama, riskin düştüğü saatlere göre ağırlıklıdır. %80 kışta 0.2 × 97.2 + 0.8 × 56.6 = %64.7. %95 kışta 0.05 × 97.2 + 0.95 × 56.6 = %58.6. Fark 6.1 puan. PJM'de EUE'nin kış payı %90.2'den %96.3'e çıkarken Gas CT puanı %67'den %59'a indi. PJM ikinci bir neden de sayar: sınıftaki üniteler değişti."
---

Kapasite piyasası satıcıya MW başına para öder. Oysa 100 MW güneş ile 100 MW nükleer, soğuk bir kış sabahında aynı işi görmez. ABD piyasaları bu farkı olasılık modeliyle ölçer. LOLE (loss of load expectation) yılda kaç gün arz açığı beklendiğini söyler. LOLH (loss of load hours) kaç saat, EUE (expected unserved energy) kaç MWh karşılanamayacağını söyler. ELCC (Effective Load Carrying Capability) ise bir kaynağın bu riski, kusursuz bir kaynağa göre ne kadar azalttığını yüzde olarak verir. PJM'de bu yüzde kurulu kapasiteyi (ICAP, Installed Capacity) satılabilir kapasiteye (UCAP, Unforced Capacity) çevirir. 2029/30 için nükleer %96, gaz türbini %59, tracking solar %7 alır. Aynı kapasite fiyatı böylece kurulu MW başına çok farklı gelire dönüşür. Kimse LOLE için ödeme yapmaz. Ama bu sayılar hem kapasite ihtiyacını hem de her kaynağın gelirini belirler.

## Nasıl çalışır

Örnek çalışma PJM'in 2026-10-30 tarihli ELCC ve Reserve Requirement Study raporudur. Rapor 2029/30 teslim yılını şöyle hesaplar.

1. **Yılları simüle et.** 32 hava yılı, 13 hava rotasyonu (aynı yükün takvimde kaydırılmış biçimi) ve gün başına 100 kaynak performansı çekilişi vardır. 32 × 13 × 100 = 41,600 senaryo eder. Her senaryo bir yıldır ve ağırlığı eşittir. Model her saat için marjini, yani arz eksi yükü yazar.
2. **Açıkları üç biçimde say.** Aynı açık saatlerini üç ölçü farklı sayar. LOLE en az bir açık saati olan günleri, LOLH açık saatlerini, EUE açık MWh'lerini sayar.
3. **Yükü çöz.** Portföy sabit kalır. Model yükü, LOLE tam 0.1 gün/yıl olana kadar ölçekler. Çıkan zirveye solved peak denir. 2029/30 için bu 166,521 MW'tır. Tahmin edilen zirve 171,530 MW'tır. Yani 0.1 bir sonuç değil, hedeftir.
4. **100 MW ekle.** Aynı portföye önce 100 MW kusursuz kaynak (perfect capacity), sonra 100 MW sınıf kapasitesi eklenir. Perfect capacity, hiç arızası olmayan bir Unlimited Resource'tur. Sınıf ise kendi saatlik kullanılabilirliğiyle gelir. PJM'in örneği şudur: sınıf bir saatte %40 kullanılabilirse, eklenen 100 MW'ın o saatte yalnız 40 MW'ı çalışır.
5. **Oranı al.** Sınıfın EUE azalması bölü perfect capacity'nin EUE azalması, sınıf puanıdır (ELCC Class Rating). Puan marjinaldir. Filonun tamamı yerindeyken, kriter noktasında ölçülür. PJM marjinal ELCC'yi 2025/26'dan beri kullanır.
6. **Birime indir.** Sınıf puanı, ünitenin kendi geçmiş performansıyla düzeltilir. Sonuç Accredited UCAP'tir (AUCAP), yani PJM'in kapasite piyasası RPM'de (Reliability Pricing Model) satılabilen MW.

Kriter ile puan farklı ölçüler kullanır. Gereksinimi LOLE belirler. Sınıf puanını EUE belirler. Bu ayrım ilerideki birçok sonucu açıklar.

### 1-in-10 ne demek, ne demek değil

PJM'in ölçütü "1 day in 10 years, or 0.1 days per year" der. 2029/30 çalışmasında bunun anlamı şudur.

- 41,600 yılın 3,589'unda açık vardır, yani yılların %8.63'ünde. Bu yıllar ortalama 1.16 açık günü taşır.
- Açık günlerinin ortanca tepe açığı 3,818 MW, en kötüsü 32,304 MW'tır.
- Toplam EUE, yıllık enerjinin (992.9 TWh) milyonda 2.14'üdür.
- Tek bir hava yılı, 1993/94, LOLE'nin %24.4'ünü taşır.
- Yazın açık saatlerinin %88.5'i 18:00 ve 19:00 saatlerine düşer. Kışın açıklar 06:00 ile 08:00 arasında ve 18:00 ile 19:00'da toplanır.

::: dikkat
1-in-10, on yılda bir karartma demek değildir. Modelde bir gün, tek saatte bir MW açık olsa bile sayılır. Ortanca açık günü, 166,521 MW'lık zirveye karşı 3,818 MW'lık bir açıktır.

LOLE'yi sıkılık göstergesi diye de okumayın. Yük ölçeklendiği için LOLE her çalışmada 0.1 çıkar. 2028/29'dan 2029/30'a LOLE aynı kaldı, ama LOLH 0.348'den 0.377'ye, EUE 1,793.5'ten 2,183.7 MWh'e çıktı. Değişim bu iki sayıda görünür.
:::

## Hesap

### Üç risk ölçüsü

::: formul
$$LOLE=\sum_s p_s\sum_d \mathbb{1}\left[\exists h\in d:\;M_{s,h}<0\right]$$

$$LOLH=\sum_s p_s\sum_h \mathbb{1}\left[M_{s,h}<0\right]$$

$$EUE=\sum_s p_s\sum_h\max(-M_{s,h},\,0)$$

$$EUE^{port}=\frac{EUE^{solved}}{L^{solved}/L^{fcst}}$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $s$, $d$, $h$ | Senaryo, gün, saat | | Manual 20A §2.4 |
| $p_s$ | Senaryo olasılığı. PJM 2029/30: $1/41{,}600$ | yıl başına ağırlık | ELCC/RRS, Tablo 21, 22 |
| $M_{s,h}$ | Marjin: arz eksi yük | MW | Dosyada `Margin` |
| $\mathbb{1}[\cdot]$ | Koşul doğruysa 1, değilse 0 | | |
| $LOLE$ | En az bir açık saati olan günlerin beklenen sayısı | gün/yıl | Manual 20A §1.2, §2.4 |
| $LOLH$ | Açık saatlerinin beklenen sayısı | saat/yıl | ELCC/RRS, Tablo 24, 26 |
| $EUE$ | Karşılanamayan enerjinin beklenen değeri | MWh/yıl | Manual 20A §2.4 |
| $EUE^{solved}$ | Yük 0.1 LOLE'ye ölçeklenmişken EUE | MWh/yıl | Manual 20A §2.5 |
| $EUE^{port}$ | Portfolio EUE: tahmin zirvesine taşınmış EUE. Puanların tabanı | MWh/yıl | Manual 20A §1.3, §2.5 |
| $L^{solved}$ | Solved peak. 2029/30: 166,521 MW | MW | ELCC/RRS, Tablo 24 |
| $L^{fcst}$ | 50/50 tahmin zirvesi. 2029/30: 171,530 MW | MW | ELCC/RRS, Tablo 2 |

Üçü birbirine bölünerek okunur. $LOLH/LOLE$ açık günü başına saattir. $EUE/LOLH$ açık saatinin ortalama derinliğidir, birimi MW'tır.

LDA'lar (Locational Deliverability Area) başka bir testten geçer. Ölçüt, "40% times Portfolio EUE times Annual Energy Normalizing Factor" biçiminde normalize bir EUE'dir (Manual 20A §1.3).

### ELCC sınıf puanı

::: formul
$$R_c=\frac{EUE^{port}-EUE^{+100\,MW\;c}}{EUE^{port}-EUE^{+100\,MW\;perfect}}$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $R_c$ | $c$ sınıfının ELCC Class Rating değeri | oran | Manual 20A §2.6 |
| $EUE^{+100\,MW\;c}$ | 100 MW sınıf eklenmiş çalışmanın EUE'si. Değişken ve limited duration sınıflarda 100 MW ENC'dir | MWh/yıl | ELCC/RRS, Tablo 25 |
| $EUE^{+100\,MW\;perfect}$ | 100 MW kusursuz kaynak eklenmiş çalışmanın EUE'si | MWh/yıl | ELCC/RRS, Tablo 25 |

Kendi puanı olmayan sınıflar resource-specific ELCC alır. Combination Resources, Non-Pumped Storage hidrosu, Complex Hybrid ve Other Unlimited Resource bu gruptadır (ELCC/RRS dipnot 5). Hesap aynı orandır (Manual 20A §2.7).

Limited duration kaynaklar modelde sırayla çalışır: Demand Resources, 10, 8 ve 6 saatlik depolama, Non-Pumped Storage hidrosu, açık sonra kapalı döngülü güneş-depolama hibritleri, en son 4 saatlik depolama.

### Kurulu MW'tan satılabilir MW'a

::: formul
$$AUCAP_r=\min\left(CIR_r,\;C_r\times R_c\times PA_r\right)$$

$$PA_r=\frac{\sum_{h,b}\rho_{h,b}\,A_{r,h,b}}{\sum_{h,b}\rho_{h,b}\,A_{c,h,b}}$$

$$\text{Gelir}=AUCAP_r\times P\times 365$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $AUCAP_r$ | Kaynağın satabileceği Accredited UCAP | MW | ELCC/RRS, Tablo 23 |
| $CIR_r$ | Capacity Interconnection Rights. Geçici ve kış CIR dahil üst sınır | MW | ELCC/RRS, dipnot 6 |
| $C_r$ | Unlimited kaynakta ICAP. Variable ve Limited Duration kaynakta Effective Nameplate Capacity (ENC). Demand Resource'ta nominated ICAP | MW | ELCC/RRS, Tablo 23 |
| $PA_r$ | ELCC Resource Performance Adjustment. Demand Resource için yoktur | oran | ELCC/RRS, Accredited UCAP bölümü |
| $h$, $b$ | Saat ve sıcaklık dilimi (temperature bin) | | ELCC/RRS |
| $\rho_{h,b}$ | Sistem riskinin o saat ve dilimdeki payı. Toplamı 1'dir | oran | ELCC/RRS |
| $A_{r,h,b}$, $A_{c,h,b}$ | Kaynağın ve sınıfın o hücredeki ortalama kullanılabilirliği | oran | ELCC/RRS |
| $P$ | RPM'de takas olan kapasite fiyatı | \$/MW-day UCAP | Manual 18 §5.7.2 |

Birim bazlı ayrıntı Manual 21B'dedir. Bu ders o manuele dayanmaz.

### Piyasalar arasındaki fark

| Piyasa | Kriter | Akreditasyon | Durum |
|---|---|---|---|
| PJM | Yıllık 0.1 gün/yıl. Kış ağırlığı kuraldan değil sonuçtan gelir | Marjinal ELCC sınıf puanı × performans düzeltmesi | 2025/26'dan beri yürürlükte |
| MISO | 0.1 gün/yıl. Yaz dışı mevsimlerde taban 0.01: "1-day-in-10 for Summer and 1-day-in-100 for other seasons" | Termik için kademeli kullanılabilirlik. Rüzgâr için mevsimsel ELCC. Güneş ELCC'si yalnız gereksinimde kullanılır, akreditasyonda değil | Marjinal DLOL (Direct Loss of Load) akreditasyonu 2028/29 için planlanıyor |
| ISO-NE | CAR-SA (mevsimsel kapasite ve akreditasyon reformu) önerisinde .10 LOLE idari olarak bölünür: yaz .05, kış .05 | Bugün Qualified Capacity (QC). Öneride $MRIC=rMRI\times MCap$. $rMRI$, kusursuz kaynağa göre EUE azalmasıdır | Öneri, 2026-12-28'de FERC onayı yok. Kasım 2026 halinde geçiş: 2028/29'da 3/4 QC, 2029/30'da 1/2, 2030/31'de 1/4, 2031/32'de tam MRIC |
| NYISO | Gereksinim IRM (Installed Reserve Margin) olarak verilir. 2025'te %24.4 | EFORd (zorunlu çıkış oranı) türü düşüm × Capacity Accreditation Factor (CAF). 2026/27 non-firm gaz ve petrol CAF'leri: Rest of State ve GHI %55, NYC %59, Long Island %95 | CAF değerleri piyasa gözlemcisi raporundan |
| ERCOT | 0.1 olay/yıl. Gün değil, olay. Ayrıca süre 12 saatin altında, büyüklük rotatable load'un altında. Her biri için %1.00 aşım toleransı | Kapasite piyasası yok | 16 TAC §25.508 |
| SPP | 0.1 gün/yıl, yaz ve kış birlikte. Çalışmanın sonucu base Planning Reserve Margin (PRM): 2026 yazı için %16, 2026/27 kışı için %36 | Rüzgâr, güneş ve depolama için ELCC. Konvansiyonel üniteler için Performance-Based Accreditation (PBA). Base PRM akredite terime çevrilir (ACAP PRM): aynı iki mevsim için %7.06 ve %15.28 | Yük tarafına yükümlülük, müzayede yok. Attachment AA §4, §5, §15, 2026-04-01 |

MISO'nun termik formülü PJM'inkinden farklıdır:

::: formul
$$ISAC=0.20\times ISAC_{T1}+0.80\times ISAC_{T2},\qquad SAC=ISAC\times Ratio_{UCAP/ISAC}$$
:::

$ISAC_{T1}$ RA dışı saatlerde üç yıllık ortalama arz edilen kullanılabilirliktir. $ISAC_{T2}$ sıkı RA saatlerindeki ortalamadır, mevsim başına 65 saat. Ağırlıklar 2025/26'dan beri 20/80'dir. Bu formül model saatlerine değil, ünitenin arz ettiği geçmiş saatlere bakar. Girdileri uydurma bir örnek: $T1$ 68 MW, $T2$ 72 MW ve oran 0.99 ile ISAC 71.2 MW, SAC 70.49 MW olur.

## Örnek

### Altı üniteli küçük sistem

Bu sistem örnektir, gerçek değildir. Yalnız sınıf kullanılabilirlikleri gerçektir: PJM'in yayımladığı serilerden, 2029/30 kayıp saatleri için hesaplanmıştır. Amaç her adımı elle izleyebilmektir.

::: ornek
**Adım 1: kapasite tablosu.** Termik filo 300, 300, 200, 200, 100 ve 100 MW'lık altı üniteden oluşur, toplam 1,200 MW. Her ünitenin arıza olasılığı 0.05'tir ve üniteler bağımsızdır. $2^6=64$ durum 13 kapasite seviyesine iner. $C$, rastgele kullanılabilir kapasitedir.

| $C$, MW | $P(C)$ | Bu seviye veya altı |
|---:|---:|---:|
| 1,200 | 0.735092 | 1.000000 |
| 1,100 | 0.077378 | 0.264908 |
| 1,000 | 0.079414 | 0.187530 |
| 900 | 0.085523 | 0.108116 |
| 800 | 0.010396 | 0.022593 |
| 700 | 0.008574 | 0.012197 |
| 600 | 0.002899 | 0.003623 |
| 500 | 0.000451 | 0.000724 |
| 400 | 0.000243 | 0.000273 |
| 300 ve altı | 0.000030 | 0.000030 |

Beklenen kapasite 1,140 MW'tır. Bu, tepedeki yükten bol fazladır. Risk kuyruktadır.

**Adım 2: tek saat.** $x_t$, o saatte termik filoya düşen net yüktür. Yani yükten rüzgâr, güneş ve diğer kaynaklar çıkmıştır. Kış sabahı 07:00'de $x_t=880$ MW olsun.

$$LOLP_t=P(C<x_t),\qquad EUE_t=E\left[(x_t-C)^+\right]$$

$C<880$ demek $C\le 800$ demektir. Tablodan $LOLP=0.022593$ okunur. EUE, her durumun açığı çarpı olasılığıdır:

| $C$, MW | Açık, MW | Olasılık | Çarpım, MW |
|---:|---:|---:|---:|
| 800 | 80 | 0.010396 | 0.8317 |
| 700 | 180 | 0.008574 | 1.5433 |
| 600 | 280 | 0.002899 | 0.8118 |
| 500 | 380 | 0.000451 | 0.1715 |
| 400 | 480 | 0.000243 | 0.1164 |
| 300 ve altı | | | 0.0181 |
| **Toplam** | | | **3.4928** |

**Adım 3: yıl.** Yılda 4 soğuk kış günü ve 1 sıcak yaz günü riskli olsun. Çıkış durumu gün içinde sabit kalsın.

| Gün | Saat | Yılda gün | $x_t$, MW | $LOLP_t$ | $EUE_t$, MW | Yıllık saat | Yıllık MWh |
|---|---:|---:|---:|---:|---:|---:|---:|
| Kış | 07:00 | 4 | 880 | 0.022593 | 3.4928 | 0.090370 | 13.9711 |
| Kış | 08:00 | 4 | 860 | 0.022593 | 3.0409 | 0.090370 | 12.1637 |
| Kış | 18:00 | 4 | 840 | 0.022593 | 2.5891 | 0.090370 | 10.3563 |
| Kış | 19:00 | 4 | 790 | 0.012197 | 1.5634 | 0.048787 | 6.2536 |
| Yaz | 18:00 | 1 | 760 | 0.012197 | 1.1975 | 0.012197 | 1.1975 |
| Yaz | 19:00 | 1 | 780 | 0.012197 | 1.4414 | 0.012197 | 1.4414 |

Kışın günlük olasılık, günün en yüksek saatinden gelir: $P(C<880)=0.022593$. Yazın $P(C<780)=0.012197$.

- LOLE = 4 × 0.022593 + 1 × 0.012197 = **0.1026 gün/yıl**
- LOLH = sütun toplamı = **0.3443 saat/yıl**. Kış 0.319897, yaz 0.024394.
- EUE = sütun toplamı = **45.38 MWh/yıl**
- LOLH / LOLE = 3.36 saat, EUE / LOLH = 131.8 MW
- Günler bağımsız sayılırsa yılda en az bir açık günü olasılığı %9.85'tir. Yani 0.1 gün/yıl, yılların yaklaşık onda birine yayılır.

Kapasite 100 MW'lık basamaklarla ilerlediği için LOLE tam 0.1000'e oturmaz. Gerçek filoda çok sayıda ünite bu basamakları yumuşatır.

**Adım 4: 10 MW perfect capacity.** 07:00 saatinde $x_t$ 870 MW'a iner. $EUE_t$ 3.4928'den 3.2668'e düşer. Azalma 0.2259 MW'tır ve bu tam olarak $10\times LOLP_t$ eder. Her açık saatinde eklenen MW açığı bir bir kapatır. Altı saatin toplamı:

$$\Delta EUE^{perfect}=10\times LOLH=10\times0.344291=3.4429\ \text{MWh}$$

**Adım 5: sınıf çalışmaları.** Bir sınıf 10 MW'ın yalnız kullanılabilir kısmını getirir. Kullanılabilirlik $a$ mevsime göre değişir:

$$\Delta EUE^{c}=10\times\left(a_{yaz}\times0.024394+a_{kis}\times0.319897\right)$$

Gas CC için 10 × (0.962 × 0.024394 + 0.734 × 0.319897) = 2.5827 MWh. Puan 2.5827 / 3.4429 = %75.0.

| Sınıf | $a_{yaz}$ | $a_{kis}$ | Sonraki EUE | $\Delta EUE$ | Puan | PJM 2029/30 |
|---|---:|---:|---:|---:|---:|---:|
| Perfect | %100.0 | %100.0 | 41.9407 | 3.4429 | %100.0 | %100 |
| Nuclear | %97.4 | %96.1 | 42.0718 | 3.3118 | %96.2 | %96 |
| Coal | %88.0 | %85.6 | 42.4306 | 2.9530 | %85.8 | %84 |
| Gas CC | %96.2 | %73.4 | 42.8009 | 2.5827 | %75.0 | %75 |
| Gas CT | %97.2 | %56.6 | 43.3359 | 2.0477 | %59.5 | %59 |
| Onshore wind | %9.3 | %39.2 | 44.1069 | 1.2767 | %37.1 | %37 |
| Tracking solar | %19.2 | %2.2 | 45.2664 | 0.1172 | %3.4 | %7 |

Küçük sistemin riski %92.9 kıştadır, PJM'in LOLH'si %89.4. Puanların bu kadar yakın çıkmasının nedeni budur. Puan, aslında kullanılabilirliğin riskli saatlere göre ağırlıklı ortalamasıdır.

**Adım 6: LOLE'nin körlüğü.** Her saatin yükünü 15 MW artıralım. LOLE 0.1026'da kalır. LOLH 0.3859'a, EUE 50.76 MWh'e çıkar. Yük 21 MW artarsa 07:00 saati 901 MW olur, 900 MW basamağını geçer ve LOLE 0.4551'e sıçrar. Üstelik 10 MW'lık sınıf eklemeleri LOLE'yi hiç oynatmaz, EUE'yi ise her sınıf için ayrı ayrı oynatır. Küçük sistemin bu basamakları PJM'de yoktur. Ama ders aynıdır: gün sayısı, derinliği görmez.
:::

### PJM 2029/30: gerçek kayıtlardan

Aşağıdaki sayılar gerçektir. PJM'in `29-30-info-for-loss-of-load-hours.xlsx` dosyası her simüle kayıp saatini listeler ve her satırın ağırlığı 1/41,600'dür. Tüm metrikler bu dosyadan yeniden hesaplandı.

::: ornek
| Metrik | Hesap | Sonuç | PJM |
|---|---|---:|---:|
| Kayıp saat | satır sayısı | 15,684 | |
| Açık günü | gün sayısı | 4,153 | |
| LOLH | 15,684 / 41,600 | 0.3770 saat/yıl | 0.377 |
| LOLE | 4,153 / 41,600 | 0.0998 gün/yıl | 0.1 |
| $EUE^{solved}$ | Σ(−Margin) / 41,600 | 2,119.98 MWh/yıl | |
| $EUE^{port}$ | 2,119.98 × 171,530 / 166,521 | 2,183.75 MWh/yıl | 2,183.7 |
| Kış payı: LOLE, LOLH, EUE | | %77.9, %89.4, %96.3 | Aynı |
| Yaz payı: LOLE, LOLH, EUE | | %22.1, %10.6, %3.7 | Aynı |

Oranlar: 0.377 / 0.0998 = 3.78 saat açık günü başına. 2,120 / 0.377 = 5,623 MW ortalama derinlik. Ortalama bir kayıp saatinde yük 161,736 MW'tır. Arz 132,178 MW unlimited, 8,237 MW variable, 7,398 MW limited duration ve 8,301 MW DR'dir. Fark yaklaşık 5,623 MW eder.

Sınıf puanları Table 25'ten gelir. Portfolio EUE 2,183.70, perfect çalışması 2,138.41 MWh'tir. Azalma 45.29 MWh'tir. Onshore wind çalışması 2,166.83 MWh verir, azalma 16.87 MWh, puan 16.87 / 45.29 = %37.2. PJM %37 yayımlar. Tablonun tamamı aynı işlemle çıkar:

| Sınıf | $\Delta EUE$ 29/30, MWh | Hesap | Yayımlanan 29/30 | 28/29 | 27/28 |
|---|---:|---:|---:|---:|---:|
| Perfect Capacity | 45.29 | %100.0 | %100 | %100 | |
| Nuclear | 43.33 | %95.7 | %96 | %96 | %95 |
| Diesel Utility | 41.68 | %92.0 | %92 | %93 | %92 |
| Demand Resource | 40.55 | %89.5 | %90 | %91 | %92 |
| Coal | 38.17 | %84.3 | %84 | %85 | %83 |
| Waste to Energy Steam | 37.46 | %82.7 | %83 | %84 | %83 |
| Oil-Fired CT | 36.64 | %80.9 | %81 | %83 | %80 |
| Storage 10 saat | 34.58 | %76.4 | %76 | %78 | %78 |
| Gas CT Dual Fuel | 34.34 | %75.8 | %76 | %79 | %77 |
| Steam | 34.08 | %75.2 | %75 | %75 | %72 |
| Gas Combined Cycle | 33.75 | %74.5 | %75 | %78 | %74 |
| Storage 8 saat | 31.20 | %68.9 | %69 | %71 | %70 |
| Storage 6 saat | 30.03 | %66.3 | %66 | %68 | %67 |
| Offshore Wind | 29.25 | %64.6 | %65 | %60 | %67 |
| Gas Combustion Turbine | 26.79 | %59.2 | %59 | %67 | %61 |
| Storage 4 saat | 25.62 | %56.6 | %57 | %59 | %58 |
| Intermittent Landfill Gas | 22.55 | %49.8 | %50 | %50 | %48 |
| Onshore Wind | 16.87 | %37.2 | %37 | %34 | %41 |
| Intermittent Hydropower | 15.57 | %34.4 | %34 | %35 | %39 |
| Tracking Solar | 3.37 | %7.4 | %7 | %10 | %8 |
| Fixed-Tilt Solar | 2.83 | %6.2 | %6 | %7 | %7 |

21 sınıfın hepsi iki yılda da yayımlanan değere yuvarlanır, sapma yoktur.

**Puanı ilk ilkelerden okumak.** Dosya, her kayıp saati için filo performansını veren tarihi söyler (`ActualTimeStampPerfDay`). O tarihteki sınıf kullanılabilirliğine bakılır. Unlimited sınıfta bu 1 eksi forced outage eksi ambient derate'tir. Değişken sınıfta sınıfın çıktısıdır. Sonra 100 MW'ın kapattığı açık, perfect'in kapattığı açığa bölünür.

$$\hat R_c=\frac{\sum_h w\,\min(100\,a_{c,h},\,S_h)}{\sum_h w\,\min(100,\,S_h)}$$

$w$ satır ağırlığı, $a_{c,h}$ sınıfın o saatteki kullanılabilirliği, $S_h$ saatin MW açığıdır. 14 sınıfta ortalama mutlak fark 1.8 puan, korelasyon 0.996'dır. En büyük sapma intermittent hydro'dadır (%43.0, PJM %34), çünkü Manual 20A onu performans çekilişiyle değil yıl eşleşmesiyle modeller.

| Sınıf | Tahmin | PJM | Yaz kayıp saatleri | Kış kayıp saatleri |
|---|---:|---:|---:|---:|
| Nuclear | %96.3 | %96 | %97.4 | %96.1 |
| Coal | %86.0 | %84 | %88.0 | %85.6 |
| Gas CC | %75.9 | %75 | %96.2 | %73.4 |
| Gas CT | %61.0 | %59 | %97.2 | %56.6 |
| Onshore wind | %36.3 | %37 | %9.3 | %39.2 |
| Tracking solar | %4.0 | %7 | %19.2 | %2.2 |

Gas CT'nin puanı yaz ile kış arasındaki bu 40 puanlık uçurumdan gelir. PJM'in raporu yön için aynı şeyi söyler: 2028/29'da kış riski azaldı ve Gas CT en çok yükselen sınıf oldu, 2029/30'da kış payı arttı ve yükselişler büyük ölçüde geri döndü. EUE'nin kış payı %90.2'den %96.3'e çıkarken Gas CT %67'den %59'a indi. Rapor bu sınıf için ikinci bir neden verir: sınıftaki üniteler değişti (Tablo 33). Yani 8 puanın tamamı kışa yazılamaz. Rüzgâr ters yöne gitti: %34'ten %37'ye.

**Perfect MW'ın değeri.** Küçük sistemde perfect 1 MW, LOLH kadar EUE azaltıyordu. PJM'de LOLH 0.377, ama perfect 1 MW 0.4529 MWh azaltır. Saatlik açığa göre üstten kesilmiş doğrudan etki, dosyada 100 MW için 37.37 MWh'tir. Bu, PJM'in raporladığı 45.29 MWh'in %82.5'idir. PJM'in kendi ayrımı da bunu verir: Tablo 34'e göre EUE azalmasının %82.51'i kayıp saatlerinde, %17.49'u enerjinin kısıtlı olduğu günlerin diğer saatlerinde oluşur. O diğer saatlerde firm kapasite depolamayı şarj eder ya da kullanımını geciktirir, depolama da açık sırasında daha çok verir.

Solar tahmininin PJM'in altında kalması da bununla açıklanır. Tablo 36 iki saat kümesindeki ortalama performansı verir. Tracking solar için bunlar %3.99 ve %23.61'dir: 0.8251 × 3.99 + 0.1749 × 23.61 = %7.4. 4 saatlik depolamada %69.49 ve −%4.32'dir, çünkü depolama o diğer saatlerde şarj olur: sonuç %56.6'dır.
:::

::: dikkat
**Bir MWh'lik kriter kaça gelir?** Net CONE (yeni bir santralin enerji gelirinden sonra kalan maliyeti) \$344.46/MW-day UCAP, yılda \$125,728/MW eder. Bir perfect MW 0.4529 MWh azalttığına göre, önlenen bir MWh örtük olarak \$277,606'dır. ERCOT'un enerji fiyat tavanı \$5,000/MWh'tir. Bu kaba bir hesaptır ve yukarıdaki depolama etkisine duyarlıdır, ama büyüklük mertebesi önemlidir. 1-in-10 bir fayda-maliyet optimumu değil, planlama geleneğidir.
:::

::: dikkat
**Puan bir taahhüt değildir.** Gas CT üç müzayedede %61, %67, %59 aldı. Onshore wind %41, %34, %37 aldı. 100 MW Gas CT için %67'den %59'a düşüş, \$337.83 fiyatında yılda \$986,464 demektir. Puan marjinaldir, filo değiştikçe değişir. Bir projenin finansmanını bu yılın puanıyla kurmak hatadır. PJM ileri yıl tahminini ayrıca yayımlar: havuz faktörü %78.34'ten (2028/29) %68.43'e (2036/37) düşüyor.

**Tartışma açık.** PJM'in piyasa gözlemcisi (Monitoring Analytics, 2025 SOM) ELCC'nin gerçek saatlik ünite kullanılabilirliğine dayalı bir yöntemle değiştirilmesini ister. Puanların, az sayıda temsil gücü düşük saate dayandığını söyler ve yaz ile kış riskinin daha dengeli ağırlıklanmasını önerir. Bu, 2025 tarihli bir raporda tek bir kurumun görüşüdür.
:::

### Küçük ama gerçek şekilli çalışma

Bu çalışma örnektir: filo uydurmadır, girdiler gerçektir. PJM'in 2012/13 ile 2024/25 arası 13 yıllık kaydırılmamış saatlik yük şekli ve sınıf çıkış, rüzgâr ve güneş serileri kullanıldı. Filo, PJM'in 2029/30 karışımının 170'te biridir ve 13 termik üniteye sıkıştırılmıştır. Çıkış tablosu tam konvolüsyondur, örnekleme hatası yoktur.

::: ornek
$$x_t=L_t-W_t-PV_t-DR-Imports-S_t+Planned$$

$$LOLP_t=P(C<x_t),\quad EUE_t=E\left[(x_t-C)^+\right],\quad LOLE=\sum_{d}P\left(C<\max_{t\in d}x_t\right)$$

$L_t$ yük, $W_t$ rüzgâr, $PV_t$ güneş, $DR$ talep kaynağı, $Imports$ ithalat, $Planned$ planlı bakım, hepsi MW. $S_t$ filonun birlikte hareket eden salınımıdır: sınıfların o saatteki çıkış ve ambient derate oranlarının ortalamadan farkı. Soğukta birçok ünite aynı anda düştüğü için riski yalnız bağımsız arızalar taşımaz.

Yük, kök bulma ile LOLE = 0.1000 olana kadar ölçeklendi. Sonuç: ortanca zirve 833.3 MW, LOLH 0.8644 saat/yıl, EUE 32.27 MWh/yıl, açık günü başına 8.64 saat, ortalama derinlik 37.3 MW, yılda en az bir açık olasılığı %8.88. Sonra 10 MW eklendi. İki puan yan yana hesaplandı. Marjinal EUE puanı PJM'in yöntemidir. LOLE puanı ise sınıfın, LOLE 0.1'de kalırken perfect'e göre ne kadar ek yük taşıdığını sorar. 10 MW perfect 11.03 MW ek zirve taşır.

| Sınıf | $\Delta EUE$, MWh | EUE puanı | LOLE puanı | PJM |
|---|---:|---:|---:|---:|
| Perfect | 7.693 | %100.0 | %100.0 | |
| Nuclear | 7.486 | %97.3 | %98.1 | %96 |
| Coal | 6.861 | %89.2 | %90.9 | %84 |
| Gas CC | 6.589 | %85.7 | %94.3 | %75 |
| Gas CT | 5.839 | %75.9 | %91.1 | %59 |
| 4 saat depolama | 3.429 | %44.6 | %74.8 | %57 |
| Onshore wind | 2.416 | %31.4 | %20.8 | %37 |
| Tracking solar | 0.785 | %10.2 | %8.6 | %7 |

Ölçü seçimi para seçimidir. 10 MW 4 saatlik depolama \$337.83 tavanında EUE puanıyla 10 × 0.446 × \$337.83 × 365 = \$549,953/yıl, LOLE puanıyla \$922,343/yıl kazanır. Rüzgâr ters yöndedir. Bunun bir çıkarım olan nedeni şudur: depolama sığ olayı kırpar, bu da bir LOLE gününü bitirir, ama derin olayda az MWh kurtarır.

Blok büyüdükçe ortalama puan düşer. LOLE tabanlı, +10, +50, +100 ve +200 MW için: solar %8.6, %5.6, %4.1, %3.3. 4 saat depolama %74.8, %71.7, %58.8, %46.4. Bu, marjinal puanın neden tüm filoya ait bir ortalama olmadığını gösterir.
:::

::: dikkat
Bu mini çalışma öğretim modelidir, PJM'in kopyası değildir. %38.8 rezerv marjı ister, PJM'de bu %20.4'tür. Sebep büyük ölçüde 190 MW'lık tek ünitenin sistemin %19'u olmasıdır. Gas CC ve Gas CT puanları PJM'den belirgin yüksek çıkar. Bu sütunları PJM tahmini diye okumayın.

Aynı model tam PJM ölçeğinde de çalıştırıldı ve PJM'i tekrarlamadı. Çözülen zirve 150,845 MW çıktı, PJM'de 166,521 MW. LOLE'nin tamamı tek hava yılına, 2013/14'e düştü, çünkü 13 tarihe kilitli yılda yeniden örnekleme yoktur. Nuclear (%95.8), coal (%84.6) ve CC (%70.9) PJM'e yakın durur, ama wind (%42.6) ve solar (%0.8) tek olaya dayanır. Bu koşuyu doğrulama diye göstermeyin. Doğrulanmış sonuçlar yukarıdaki iki PJM hesabıdır.
:::

### Kurulu MW'tan gelire

Ünite ve performans düzeltmesi örnektir. Sınıf puanı ve fiyat gerçektir. \$337.83/MW-day UCAP, 2029/30 BRA'nın (Base Residual Auction, ana müzayede) 2026-12-22'de yayımlanan takas fiyatıdır. Aynı zamanda o müzayedenin tavanıdır. Müzayede 1-in-10 hedefine ulaşmadı: toplam yedek marjı %8.0 çıktı, bu çalışmanın istediği %20.4'tür. Tavan ve taban geçicidir: OATT Att. DD §5.10(a)(i) metnine göre (sayfa damgası 2026-10-31) 2030/31'den itibaren collar yoktur.

::: ornek
**Adım 1: performans düzeltmesi.** 600 MW ICAP'lik bir Gas CC'nin riskli saatlerdeki kullanılabilirliği sınıfından biraz iyi olsun.

| Hücre | $\rho$ | Ünite $A_r$ | Sınıf $A_c$ |
|---|---:|---:|---:|
| Kış sabahı, çok soğuk | 0.50 | 0.76 | 0.74 |
| Kış akşamı, soğuk | 0.30 | 0.84 | 0.82 |
| Yaz akşamı, sıcak | 0.20 | 0.96 | 0.96 |

$$PA_r=\frac{0.8240}{0.8080}=1.0198\approx1.02$$

**Adım 2: AUCAP.** 600 × 0.75 × 1.02 = **459.0 MW**. CIR bunun üstündeyse sınır bağlamaz.

**Adım 3: gelir.** 459.0 × \$337.83 × 365 = **\$56,598,349/yıl**, yani \$56.60m. ICAP MW-gün başına \$258.44 eder. Düzeltme olmasaydı 0.75 × \$337.83 = \$253.37 olurdu.

**Adım 4: CIR bağlarsa.** CIR 440 MW olsun. AUCAP = min(440, 459.0) = 440 MW. Gelir \$54,255,498'e iner, \$2,342,851 kaybolur. Santralin etkin puanı 440 / 600 = %73.3 olur.

**Adım 5: aynı fiyat, farklı kurulu MW geliri.**

| Sınıf | Puan 29/30 | \$/ICAP-MW-day | 100 MW, yıllık |
|---|---:|---:|---:|
| Nuclear | %96 | 324.32 | \$11,837,563 |
| Coal | %84 | 283.78 | \$10,357,868 |
| Gas CT Dual Fuel | %76 | 256.75 | \$9,371,404 |
| Gas CC | %75 | 253.37 | \$9,248,096 |
| Gas CT | %59 | 199.32 | \$7,275,169 |
| Storage 4 saat | %57 | 192.56 | \$7,028,553 |
| Onshore wind | %37 | 125.00 | \$4,562,394 |
| Tracking solar | %7 | 23.65 | \$863,156 |

Tablo performans düzeltmesini 1 alır ve 2029/30 takas fiyatını kullanır.
:::

Puan fiyatı da değiştirir. PJM'in tavanı ICAP cinsinden \$256.75/MW-day'dir. Referans kaynağın AUCAP faktörü %79'dan %76'ya inince UCAP tavanı 256.75 / 0.79 = \$325.00'den 256.75 / 0.76 = \$337.83'e çıktı. ICAP tavanı değişmedi. Portföy tarafında 203,004 MW ICAP, 155,663 MW AUCAP'e iner, havuz faktörü 0.7668'dir. Forecast Pool Requirement (FPR) = 1.204 × 0.7668 = 0.9232. Bu sayıların gereksinime nasıl girdiği RPM talep eğrisi dersindedir.

## Veride nerede görürsün

::: veri
| Sonuç | Sistem | Dosya veya rapor | Alan |
|---|---|---|---|
| LOLE, LOLH, EUE, mevsim payları | PJM | `2026-pjm-elcc-rrs.pdf` | Tablo 24, 26 |
| Sınıf puanı ve $EUE$ çalışmaları | PJM | `2026-pjm-elcc-rrs.pdf` | Tablo 3, 25 |
| Müzayedede kullanılan puanlar | PJM | `29-30-bra-elcc-class-ratings.pdf` | Sınıf tablosu |
| İleri yıl puanları | PJM | `preliminary-elcc-class-ratings-for-period-dy28-dy42-elcc.pdf` | Sınıf tablosu |
| Her kayıp saati | PJM | `29-30-info-for-loss-of-load-hours.xlsx` | `Weight`, `Margin`, `LOLEFlag`, `Load`, `TotalUnlimitedOutput`, `TotalVariableOutput`, `TotalLimitedDurationAndCombinationOutput`, `DROutput`, `PlannedOutagesMW`, `ActualTimeStampPerfDay` |
| Yük şekilleri | PJM | `29-30-hourly-load-scenarios.xlsx` | `A1993` ile `M2024` sütunları |
| Değişken sınıf serileri | PJM | `29-30-variable-classes-hourly-time-series.xlsx` | `ONSHORE_WIND`, `SOLAR_FIXED`, `SOLAR_TRACKING`, `LANDFILL_INTERMITTENT`, `HYDRO_INTERMITTENT` |
| Termik sınıf serileri | PJM | `29-30-unlimited-classes-hourly-time-series-forced-outage.xlsx` ve ambient derate eşi | `FO_RATE_*`, `Ambient_RATE_*` |
| Portföy | PJM | `29-30-assumed-resource-mix.xlsx` | ICAP ve ENC |
| Kaynak listesi | PJM | `2029-2030-rpm-existing-resource-list.xlsx` | Kaynak satırları |
| Birim bazlı puan ve düzeltme | PJM | Üye araçları | Herkese açık değil |
| Mevsim LOLE, LOLH, EUE | MISO | `PY 2026-2027 LOLE Study Report` | Tablo ES-1, ES-2 |
| Akreditasyon girdileri | MISO | Appendix K takvimindeki yayınlar | `Initial UCAP/ISAC ratio`, `Initial SAC Values`. Örnek: PY 2027/28 için 2026-12-15 |

Takvim: 2030/31 için ön ELCC sınıf puanları 2027-01-11'de bekleniyor. LOLE'yi grafiğe koymayın, 0.1'de sabittir. EUE, LOLH ve mevsim paylarını izleyin.
:::
