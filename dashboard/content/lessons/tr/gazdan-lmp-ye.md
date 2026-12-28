---
id: gazdan-lmp-ye
track: gaz
title: "Gaz fiyatı LMP'ye nasıl geçer"
minutes: 25
status: dogrulandi
as_of: 2026-12-28
labs: []
sources:
  - title: "PJM Manual 15: Cost Development Guidelines, Rev. 50"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m15.pdf"
    section: "§1.7.4, §2.1, §2.2, §2.2.3, §2.2.4, §2.3.2, §2.9, Attachment B.2"
    date: "2026-12-01"
  - title: "PJM Operating Agreement, Schedule 1"
    url: "https://www.pjm.com/directory/merged-tariffs/oa.pdf"
    section: "§6.4.1 (three pivotal supplier), §6.4.2(a)(ii) (maliyet artı yüzde 10 tavanı)"
    date: "2026-05-26"
  - title: "PJM Manual 11: Energy & Ancillary Services Market Operations, Rev. 138"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf"
    section: "§2.3.6.2 (1,000 üstü teklif doğrulaması), §2.7.4 (LMP için 2,000 USD/MWh sınırı)"
    date: "2026-12-01"
  - title: "FERC Order 831, Offer Caps in Markets Operated by RTOs and ISOs, 81 FR 87770"
    url: "https://www.govinfo.gov/content/pkg/FR-2016-12-05/pdf/2016-28320.pdf"
    section: "18 CFR 35.28(g)(9): 1,000 ve 2,000 USD/MWh kuralı"
    date: "2016-12-05"
  - title: "PJM IMM, Winter Storm Fern analizi, MIC sunumu"
    url: "https://www.pjm.com/-/media/DotCom/committees-groups/committees/mic/2026/20260408/20260408-item-09---winter-storm-fern-analysis---imm.pdf"
    section: "Olay özeti: LMP, gaz ve petrol fiyatı, uplift"
    date: "2026-04-08"
  - title: "ISO-NE IMM, 2025 Annual Markets Report"
    url: "https://www.iso-ne.com/static-assets/documents/100035/2025-annual-markets-report.pdf"
    section: "Tablo 4-2, dipnot 131 ve 132, s. 106-107"
  - title: "EIA, Today in Energy günlük fiyatlar"
    url: "https://www.eia.gov/todayinenergy/prices.php"
    section: "Spot tablo, spark spread notu; 2026-11-01'de okundu, 2026-10-30 teslimi. Sayfa arşiv tutmaz"
    date: "2026-11-01"
  - title: "EIA, Electric Power Annual, Tablo 8.2"
    url: "https://www.eia.gov/electricity/annual/html/epa_08_02.html"
    section: "2025 test edilmiş ısı oranları"
  - title: "EIA, Henry Hub günlük spot fiyat serisi"
    url: "https://www.eia.gov/dnav/ng/hist/rngwhhdD.htm"
    section: "2026-01-27 ve 2026-10-29"
    date: "2026-12-23"
  - title: "EIA, New York Harbor No. 2 Heating Oil günlük spot fiyat serisi"
    url: "https://www.eia.gov/dnav/pet/hist/EER_EPD2F_PF4_Y35NY_DPGD.htm"
    section: "2026-01-27 ve 2026-10-29"
    date: "2026-12-23"
  - title: "EIA, Carbon Dioxide Emissions Coefficients"
    url: "https://www.eia.gov/environment/emissions/co2_vol_mass.php"
    section: "Heating oil ve natural gas satırları"
  - title: "EIA, ICE toptan elektrik fiyat dosyası, 2026"
    url: "https://www.eia.gov/electricity/wholesale/xls/ice_electric-2026.xlsx"
    section: "PJM Western Hub RT peak, teslim 2026-01-27"
    date: "2026-11-01"
  - title: "EIA, Today in Energy, New England kış karması"
    url: "https://www.eia.gov/todayinenergy/detail.php?id=67104"
    section: "2026 Ocak 24-26 petrol payı"
  - title: "MISO BPM-002 Energy and Operating Reserve Markets, r27"
    url: "https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip"
    section: "Attachment B §4.1 (amaç fonksiyonu); ana metin §4.5 (teklif aralığı), s. 187 (soft ve hard cap)"
    date: "2026-09-30"
  - title: "MISO BPM-009 Market Monitoring and Mitigation, r25"
    url: "https://cdn.misoenergy.org/BPM-009%20Market%20Monitoring%20and%20Mitigation49600.zip"
    section: "§6.9.1, Reference Levels"
    date: "2026-07-09"
  - title: "NYISO Market Services Tariff, yayım 2026-10-29"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "§4.2.1.1 (04:45 yakıt güncellemesi), §21.4.1, §23.3.1.4.6 (yakıt maliyeti)"
    date: "2026-10-29"
  - title: "SPP Integrated Marketplace Protocols 121"
    url: "https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip"
    section: "§3.1.1, §8.2.2.3, §8.2.2.10, §8.2.5"
    date: "2026-11-03"
  - title: "ISO-NE Market Rule 1"
    url: "https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf"
    section: "III.1.9.1.1, III.1.9.1.2"
    date: "2026-11-01"
  - title: "ISO-NE Market Rule 1, Appendix A"
    url: "https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_append_a.pdf"
    section: "III.A.3.4 (yakıt fiyatı), III.A.7.5.1 (maliyet formülü)"
    date: "2026-10-22"
  - title: "ERCOT Nodal Protocols, Section 4"
    url: "https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx"
    section: "§4.4.9.4.1(1), s. 4-50 ile 4-53 (mitigated offer cap); §4.4.11, §4.4.11.1, s. 4-78, 4-79 (teklif tavanları, peaker net margin)"
    date: "2026-12-01"
  - title: "ERCOT Nodal Protocols, Section 2"
    url: "https://www.ercot.com/files/docs/2024/06/28/02-120126_Nodal.docx"
    section: "s. 2-38, Fuel Index Price (FIP)"
    date: "2026-12-01"
  - title: "ERCOT Verifiable Cost Manual"
    url: "https://www.ercot.com/files/docs/2026/11/18/ERCOT-Verifiable-Cost-Manual-120126.docx"
    section: "§3.4(1), s. 26 (yakıt eki)"
    date: "2026-12-01"
  - title: "ERCOT NPRR1172 durum sayfası"
    url: "https://www.ercot.com/mktrules/issues/NPRR1172"
    section: "Çarpanların kaldırılması, 2024-03-01'den geçerli"
  - title: "CAISO tarifesi, Section 39"
    url: "https://www.caiso.com/documents/section-39-market-power-mitigation-procedures-as-of-may-1-2026.pdf"
    section: "§39.7.1.1.1.3, PDF s. 11-13 (gaz endeksi)"
    date: "2026-05-01"
  - title: "CAISO tarifesi, Appendix A"
    url: "https://www.caiso.com/documents/appendix-a-master-definition-supplement-as-of-may-29-2026.pdf"
    section: "Soft Energy Bid Cap, PDF s. 206; Hard Energy Bid Cap, PDF s. 102"
    date: "2026-05-29"
  - title: "16 TAC §25.509"
    url: "https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-509"
    section: "Peaking Operating Cost, 10 × gaz endeksi"
  - title: "Monitoring Analytics, PJM marjinal yakıt verisi"
    url: "https://www.monitoringanalytics.com/data/marginal_fuel.shtml"
    section: "Aylık dosyaların tanımı"
  - title: "PJM Data Directory"
    url: "https://www.pjm.com/markets-and-operations/data-dictionary"
    section: "Marjinal yakıt payları, feed tanımları"
  - title: "MISO Market Reports"
    url: "https://www.misoenergy.org/markets-and-operations/real-time--market-data/market-reports/"
    section: "_rt_mf.xlsx"
  - title: "Potomac Economics, 2025 NYISO State of the Market Report"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf"
    section: "Şekil A-3, A-5"
    date: "2026-05-19"
  - title: "gridstatus, açık kaynak istemci kodu (pjm.py, ikincil kaynak)"
    url: "https://github.com/gridstatus/gridstatus/blob/main/gridstatus/pjm.py"
    section: "PJM alan adları"
quiz:
  - q: "Dersteki PJM ünitesinde artımlı ısı oranı 6.70, performance factor 1.02. Teslim gaz fiyatı 1 USD/MMBtu artıyor. Yüzde 10 eki olmayan maliyet teklifi kaç USD/MWh artar?"
    choices: ["6.70", "6.834", "7.00", "7.517"]
    answer: 1
    why: "Teklifin gaza göre eğimi artımlı ısı oranı çarpı performance factor'dür: 6.70 × 1.02 = 6.834. Sabit ekler eğime girmez. 7.00 tam yük ortalama ısı oranıdır. Teklifte kullanılmaz, çünkü no-load yakıtını da içerir. 7.517 yüzde 10 eki dahil eğimdir, soru eki dışarıda bıraktı."
  - q: "Dersteki yığında yük 15,000 MW, LMP 185.68 USD/MWh, gaz 6.27 USD/MMBtu. Petrol buhar ünitesi marjinal. Gaz 7.27 olursa LMP ne olur?"
    choices: ["215.29, çünkü LMP/gaz oranı 29.61", "195.97, çünkü ısı oranı 10.293", "185.68, yani değişmez"]
    answer: 2
    why: "Fiyatı kuran ünite petrol yakıyor, gaz değişince maliyeti değişmez. Kod aynı yükte gaz + 1 için fark olarak 0 verir. 29.61 bir ısı oranı değildir, yalnız iki fiyatın bölümüdür. Bu oranı duyarlılık gibi kullanma."
  - q: "Bağlı bir hattın iki yanında birer gaz ünitesi marjinal. İkisinin de ısı oranı 7.0, sabit eki aynı. Batı gazı 2.00, Doğu gazı 5.00 USD/MMBtu. LMP farkı kaç USD/MWh olur?"
    choices: ["3.00", "21.00", "37.00", "Shadow price bilinmeden söylenemez"]
    answer: 1
    why: "Her iki baranın LMP'si kendi marjinal ünitesinin maliyetidir, ek terimleri düşünce fark HR × basis olur: 7.0 × (5.00 - 2.00) = 21.00. Shadow price burada sonuçtur, girdi değildir. 37 Doğu'nun A = 2 iken fiyatıdır, fark değil. Gaz basis'i, MMBtu başına 3 dolar olarak değil, ısı oranıyla çarpılıp MWh başına 21 dolar olarak geçer."
  - q: "Heating oil 3.50 USD/galon, ısı içeriği 0.13735 MMBtu/galon. Petrol buhar ısı oranı 10.319, gaz ünitesi 7.0. Ek maliyetleri yok say. Gaz hangi fiyatın üstüne çıkınca petrol ünitesi gazın altına iner?"
    choices: ["25.48 USD/MMBtu, yani petrol fiyatının kendisi", "37.56 USD/MMBtu", "17.29 USD/MMBtu"]
    answer: 1
    why: "Petrol 3.50 / 0.13735 = 25.48 USD/MMBtu eder. Geçiş fiyatı (10.319 / 7.0) × 25.48 = 37.56 olur. Gaz ünitesi daha verimli olduğu için gaz MMBtu başına petrolü geçse bile bir süre daha ucuz kalır. 25.48 ile 37.56 arasında gaz petrolden pahalıdır, ama megavatsaati daha ucuzdur. 17.29 oran ters kurulunca çıkar."
  - q: "PJM'de aynı ünite, teslim gaz 300 USD/MMBtu. Doğrulanmış artımlı maliyet 2,052.70 USD/MWh. Ne olur?"
    choices: ["Yüzde 10 eki 100 USD/MWh olur, fiyat 2,152.70 çıkar", "Ek 0 olur, ünite merit order'da çalışır, LMP hesabında teklif 2,000'e sınırlanır", "Ünite dispatch dışına çıkar, çünkü teklif 2,000'i aştı"]
    answer: 1
    why: "M15 §2.9: 2,000 USD/MWh üstündeki artımlı teklifte yüzde 10 eki sıfırdır. M11 §2.7.4: bu üniteler merit order'da dispatch edilir, ama LMP hesabında 2,000 ile sınırlanır. Aradaki 52.70 USD/MWh fiyata girmez, make-whole ile uplift olarak ödenir. 100 MW bir saatte bu 5,270 dolar eder."
---

Gaz fiyatı LMP'ye tek bir kapıdan girer: marjinal ünitenin teklifinden. Bir gaz ünitesi marjinalse enerji fiyatı, ısı oranı (heat rate, 1 MWh için yakılan yakıt) çarpı santrale teslim edilmiş gaz fiyatı, artı eklerdir. New England'ın piyasa izleyicisi (IMM, independent market monitor) 2025 raporunda gazı bölgenin fiyat belirleyen yakıtı olarak tanımlar. EIA'nın 2025 ısı oranlarıyla 1 USD/MMBtu gaz, combined cycle (CC, gaz ve buhar türbinli santral) için yaklaşık 7.5, gas turbine (tek çevrimli gaz türbini) için yaklaşık 11 USD/MWh yakıt maliyeti demektir. Ama bu bağ her saat çalışmaz. Marjinal ünite gaz yakmıyorsa gaz değişir, fiyat değişmez. Ocak 2026'daki Winter Storm Fern'de gaz öyle pahalandı ki petrol üniteleri gazın altına indi. Bu ders zinciri gaz endeksinden teklife, tekliften dual fiyata, oradan iki bara arasındaki farka kadar sayılarla kurar, sonra zincirin koptuğu yeri gösterir.

## Nasıl çalışır

**Hub fiyatı santralin fiyatı değildir.** Henry Hub ulusal referanstır. Bölgesel fiyat Henry Hub artı basis'tir (basis, iki gaz noktası arasındaki fiyat farkı). Santral kendi boru hattındaki endeksten alır, üstüne teslim maliyeti biner. PJM buna "delivered fossil fuel cost" der ve hesap yöntemini satıcının Fuel Cost Policy belgesine bırakır.

**Yakıt, ısı oranıyla USD/MWh olur.** Gazın MMBtu fiyatı tek başına bir teklif değildir. Ek 1 MWh için ek ne kadar yakıt yandığı gerekir. Bu sayı artımlı ısı oranıdır (incremental heat rate). Toplam yakıt bölü toplam MW olan ortalama ısı oranı değildir. Ortalama, no-load yakıtını da içerir, yani üniteyi çalışır tutmak için yanan sabit yakıtı. Artımlı oran içermez.

**Teklifin iki yüzü vardır.** Satıcı market-based teklifi serbestçe yazar. Cost-based teklif ise Manual 15 kuralıyla kurulur. PJM'de three pivotal supplier testi bir kısıtta tedarikçilerin birlikte vazgeçilmez olup olmadığını sorar. Test başarısız olursa o kısıt için devreye alınan ünite, iki teklifinden sisteme daha ucuza gelenle çalışır. Yani maliyetin üstündeki market-based teklif artık fiyatı belirlemez. Bu işleme mitigation denir. Gaz endeksi teklife resmi olarak bu yoldan girer. Satıcının Fuel Cost Policy sunması zorunludur. Endeks yeterince likit değilse belge alternatifi yazmak zorundadır, örneğin belgelenmiş satın alma teklifleri.

**Teklif fiyata dual ile geçer.** ISO, yükü merit order ile, yani ucuzdan pahalıya sıralayarak karşılar. Enerji dengesi kısıtının dual değeri fiyattır, yani 1 MW daha yük eklemenin maliyetidir. Bu sayıyı kısmi yükte çalışan ünite belirler. Yığının altındaki gaz ünitesinin teklifi 1 dolar artarsa fiyat kımıldamaz. O ünite yalnız marj kaybeder.

**Eğim marjinal ısı oranıdır.** Marjinal ünite gaz yakıyorsa gaz fiyatındaki 1 dolar, LMP'yi o ünitenin ısı oranı kadar taşır. Yük artıp marjinal ünite değişince eğim sıçrar. Aynı gaz hareketi düşük yükte 7.8, yüksek yükte 11 USD/MWh eder.

**Basis, baralar arasına geçer.** Bağlı bir hattın iki yanında farklı gaz yakılıyorsa iki LMP ayrılır. Fark, ısı oranı çarpı gaz basis'idir. Gazın coğrafyası böylece elektriğin coğrafyasına dönüşür.

**Zincir üç yerde kopar.** Birincisi, marjinal ünite gaz yakmaz. İkincisi, kıtlık fiyatı devreye girer. Üçüncüsü, gaz öyle pahalanır ki petrol üniteleri yığında gazın altına geçer. Fern üçüncü durumun gerçek örneğidir. PJM IMM'e göre gaz fiyatları olayın büyük bölümünde petrolün üstündeydi ve 27 Ocak'ta kuzeydoğu hub'larında 100 USD/MMBtu'yu aştı.

## Hesap

::: formul
$$P_f = P_{HH} + B + T$$

$$IHR_{inc,i}=\frac{H_i-H_{i-1}}{M_i-M_{i-1}}$$

$$Offer_i = IHR_{inc,i}\cdot PF\cdot(P_f+E) + A_m + A_o + A_{opp}$$

$$Adder=\begin{cases}\min(0.10\,Offer,\ 100,\ 2000-Offer) & Offer<2000\\ 0 & Offer\ge 2000\end{cases}$$

$$c^{LMP}=\min\big(c,\ \max(1000,\ \min(\hat c,\ 2000))\big)$$

$$\min_{p}\sum_i c_i p_i\quad\text{s.t.}\quad\sum_i p_i=L\ \ (\lambda),\qquad 0\le p_i\le\bar p_i,\qquad c_i=HR_i(P_g+E)+A$$

$$HR_m=\frac{\lambda-A}{P_g+E},\qquad \frac{\partial\lambda}{\partial P_g}=\begin{cases}HR_m & \text{gaz marjinal}\\ 0 & \text{gaz marjinal değil}\end{cases}$$

$$LMP_E-LMP_W=HR\,(P_{g,E}-P_{g,W})\quad\text{(hat bağlı, iki yanda aynı HR ve A)}$$

$$P_g^{*}=\frac{HR_{oil}}{HR_{gas}}\,P_{oil},\qquad P_{oil}=\frac{P_{gal}}{0.13735}$$
:::

$P_g^{*}$ formülü değişken ek maliyetleri ve karbonu yok sayar. İki ünitenin $A$ değeri aynıysa zaten birbirini götürür.

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $P_{HH}$ | Henry Hub spot fiyatı | USD/MMBtu | EIA serisi |
| $B$ | Basis: bölgesel endeks eksi Henry Hub | USD/MMBtu | EIA spot tablosu |
| $T$ | Hub'dan santrale teslim maliyeti | USD/MMBtu | Satıcının Fuel Cost Policy belgesi, M15 §2.2 |
| $P_f$ | Teslim yakıt maliyeti | USD/MMBtu | M15 §2.2 |
| $E$ | Emisyon maliyeti: izin fiyatı çarpı emisyon oranı | USD/MMBtu | M15 §2.2.5, ISO-NE AMR s. 107 |
| $H_i$ | Blok sonundaki ısı girişi | MMBtu/h | M15 §2.1, §2.3.2 |
| $M_i$ | Blok sonundaki çıkış | MW | M15 §2.3.2 |
| $IHR_{inc,i}$ | Blokun artımlı ısı oranı | MMBtu/MWh | M15 §2.3.2 |
| $PF$ | Performance factor: gerçek yakıt bölü teorik yakıt | birimsiz | M15 §2.1 |
| $A_m$, $A_o$ | Bakım ve işletme ekleri | USD/MWh | M15 §2.6, §2.6.8 |
| $A_{opp}$ | Opportunity cost eki | USD/MWh | M15 §12 |
| $Offer_i$ | Blokun cost-based artımlı teklifi | USD/MWh | M15 §2.3.2 |
| $Adder$ | Yüzde 10 eki | USD/MWh | M15 §2.9, OA Sch. 1 §6.4.2(a)(ii) |
| $c$, $\hat c$ | Sunulan teklif, doğrulanmış maliyet. Doğrulanmış maliyet yoksa üst sınır 1,000'dir | USD/MWh | FERC Order 831 |
| $c^{LMP}$ | Fiyat hesabına giren teklif | USD/MWh | Order 831, M11 §2.7.4 |
| $L$, $p_i$, $\bar p_i$ | Yük, dağıtım, kapasite | MW | Model |
| $\lambda$ | Enerji dengesinin duali, fiyat | USD/MWh | Standart ekonomik dağıtım, MISO BPM-002 Att. B §4.1 |
| $HR_i$, $HR_m$ | Ünitenin ve marjinal ünitenin ısı oranı | MMBtu/MWh | EIA Tablo 8.2 |
| $A$ | Yakıt dışı değişken maliyet | USD/MWh | Model |
| $P_{gal}$ | Petrol fiyatı | USD/galon | EIA günlük fiyatlar |
| $P_g^{*}$ | Petrolün gazın altına indiği gaz fiyatı | USD/MMBtu | Türetme |

PJM'in iki metni aynı fikri farklı yazar. §2.3.2 formülünde $PF$ görünmez, ama §1.7.4 ısı oranının "adjusted by the performance factor" olduğunu söyler. Attachment B.2 örneği ise $(2aMW+b)\times PF\times(TFRC+VOM)$ biçimindedir ve VOM'u USD/MMBtu olarak parantez içine koyar. Yukarıdaki biçim ekleri USD/MWh olarak parantez dışında tutar. Tek bir kez sayılmak koşuluyla ikisi de geçerlidir.

0.13735 MMBtu/galon sayısı EIA'nın heating oil CO₂ katsayılarından çıkar: 22.45 / 163.45.

Yüzde 10 kuralı yukarıdaki biçimiyle Rev. 50'de (yürürlük 2026-12-01) ve Operating Agreement'ın 2026-05-26 metnindedir. Order 831 kuralı 2016 tarihlidir. 2,000 üstündeki üniteler merit order'da dispatch edilir, ama LMP hesabında 2,000 ile sınırlanır (M11 §2.7.4). Aradaki fark make-whole ödemesiyle kapanır, yani uplift olur (uplift, piyasa fiyatının karşılamadığı maliyet için yapılan yan ödemedir).

Piyasalar teklifin gaza bağlanma biçiminde ayrılır.

| Piyasa | Gaz teklife nasıl girer | Teklif ve fiyat sınırı | Tarih |
|---|---|---|---|
| PJM | Cost-based teklif, Fuel Cost Policy. Intraday Offers seçen satıcı günde bir kez doğrular | 1,000, doğrulanmışsa 2,000 USD/MWh | M15 Rev. 50, 2026-12-01 |
| MISO | Reference Levels, "five methods" (BPM-009 §6.9.1). IMM bunları spot yakıt fiyatına göre düzeltir | 1,000 yumuşak, 2,000 sert. Teklif 9,999.99'a kadar kabul edilir, fiyat belirlemesi için IMM doğrular | BPM-002 r27, 2026-09-30 |
| NYISO | Reference level. Teklifte yakıt fiyatı güncellemesi D-1 04:45'e kadar (§4.2.1.1) | 1,000, doğrulanmışsa 2,000 | MST, 2026-10-29 |
| SPP | Mitigated Energy Offer Curves (§8.2.2.3, §8.2.2.10) | Safety-net 1,000, LMP için 2,000 | Protocols 121, 2026-11-03 |
| ISO-NE | Reference Level: artımlı ısı oranı × yakıt maliyeti + emisyon + değişken maliyet + fırsat maliyeti (III.A.7.5.1). Satıcı kendi yakıt fiyatını bildirebilir (III.A.3.4) | 1,000, doğrulanmışsa 2,000 (III.1.9.1.2) | Market Rule 1, 2026-11-01 |
| ERCOT | Mitigated offer cap = max[GIHR × max(FIP, WAFP), IHR × FPRC + OM] (§4.4.9.4.1). FIP, yani yakıt endeksi fiyatı, Katy bölgesinin günlük midpoint ya da ortalama gaz fiyatıdır. WAFP ünitenin kendi ağırlıklı ortalama yakıt fiyatıdır; ancak FIP + 1 USD/MMBtu + yakıt ekinin üstündeyse sayılır. GIHR, yani genel ısı oranı, 2004-01-01'e kadar işletmeye giren ünitede 10.5, ötekilerde 14.5'tir. IHR ünitenin doğrulanmış artımlı ısı oranı, FPRC yakıt karışımıyla ağırlıklı yakıt fiyatı (içinde yakıt eki var, varsayılanı 0.50 USD/MMBtu), OM ise low sustained limit üstündeki onaylı değişken O&M maliyetidir; emisyon maliyeti düzeltmesini de içerir. 2024-03-01'den beri tavanda çarpan yoktur (NPRR1172). Peaking Operating Cost = 10 × FIP (§4.4.11.1, 16 TAC §25.509) | Teklif: day-ahead 5,000, gerçek zaman 2,000. Peaker net margin eşiği aşılınca day-ahead tavanı 2,000'e iner (§4.4.11) | Protocols, 2026-12-01 |
| CAISO | Maliyet bazlı referansı olan default energy bid gaz endeksi kullanır (§39.7.1.1.1.3). Day-ahead: ertesi gün gazının ICE hacim ağırlıklı ortalaması, işlem gününden bir gün önce 08:00-09:00 PPT arasında bildirilen. Gerçek zaman: NGI, SNL Energy/BTU ve Platts Gas Daily'den en az biri, 19:00-22:00 PPT arasında güncellenir. Yakıt bölgesi gaz fiyatını `PRC_FUEL` yayımlar | 1,000 yumuşak, 2,000 sert. 1,000 üstü teklifte maliyet doğrulaması gerekir | Section 39, 2026-05-01 |

::: dikkat
**Manual 15 metninde bir çift sayım tuzağı var.** §2.2.3 Total Fuel Related Cost tanımına bakım ve işletme eklerini koyar. §2.3.2 aynı ekleri sonuna bir kez daha yazar. İki metni harfi harfine birleştirirsen örnek ünitenin teklifi 13.708 yerine 30.793 USD/MWh çıkar, üstelik USD/MWh ile USD/MMBtu toplanmış olur. Ekleri bir kez say. Aynı manual'ın §2.2.4 bölümü bunu sözle yazar: artımlı ısı çarpı performance factor çarpı yakıt maliyeti, artı bakım ve işletme maliyeti.

§2.2 teklifin gün içinde nasıl değiştiğini de söyler. Intraday Offers'ı seçen satıcı maliyetini günde bir kez kontrol eder. Maliyet arttıysa teklifi yükseltebilir. Düştüyse indirmek zorundadır.
:::

## Örnek

::: ornek
**Örnek. Ünite yığınları ve ünite parametreleri temsilîdir.** Gerçek girdiler: EIA spot tablosundaki Tetco M3 1.34, Henry Hub 2.68, PJM Western Hub 46.99 (2026-11-01'de okundu, 2026-10-29'da işlem gördü), ISO-NE 2025 ortalama gazı 6.27, EIA 2025 ısı oranları. Bütün sayılar kodda çalıştırıldı.

**Adım 1, teslim yakıt.** Basis: $B=1.34-2.68=-1.34$ USD/MMBtu. Teslim maliyeti temsilî olarak 0.30.

$$P_f=2.68-1.34+0.30=1.64\ \text{USD/MMBtu}$$

**Adım 2, artımlı ısı oranı.** 700 MW'lık combined cycle ünitesi 300 MW'ta 2,220, 700 MW'ta 4,900 MMBtu/h yakıyor.

$$IHR_{inc}=\frac{4900-2220}{700-300}=\frac{2680}{400}=6.70\ \text{MMBtu/MWh}$$

Ortalama oran 300 MW'ta 7.40, 700 MW'ta 7.00'dır. Artımlı oran ikisinden de düşüktür, çünkü no-load yakıtı dışarıda kalır.

**Adım 3, teklif.** $PF=1.02$, $A_m=2.00$, $A_o=0.50$, $E=0$, $A_{opp}=0$.

$$Offer=6.70\times1.02\times1.64+2.00+0.50=11.208+2.50=13.708\ \text{USD/MWh}$$

Ortalama oran 7.00 kullanılsaydı sonuç 14.21 olurdu, yani 0.50 USD/MWh fazla.

**Adım 4, yüzde 10 eki.** $\min(1.371,\ 100,\ 1986.3)=1.371$. Tavan **15.079 USD/MWh**.

**Adım 5, bu teklif fiyatı belirliyor mu?** Hayır. Western Hub 46.99 iken ünite, yüzde 10 eksiz teklifinin 33.28 USD/MWh üstünde kazanıyor, start maliyetinden önce. Bu ünite altta çalışıyor. Gaz 1 USD artarsa teklifi 6.834 artar, ama fiyat bu yüzden oynamaz.

**Adım 6, fiyatı kuran yığın.** Şimdi ayrı bir yığın. Gaz 6.27 ve $E=1.31$, yani yakıt artı karbon 7.58 USD/MMBtu. $E$, ISO-NE Tablo 4-2'nin spread sütunlarından türetildi. Kontrol: RGGI (kuzeydoğu eyaletlerinin CO₂ izin piyasası) 2025 ortalaması 22.38 USD/short ton çarpı EIA'nın 116.65 lb/MMBtu katsayısı bölü 2,000, 1.305 eder. $A=2$. Petrol buhar yakıtı temsilî 16 artı 1.80 USD/MMBtu ektir.

| Ünite | MW | Isı oranı | Maliyet USD/MWh | Kümülatif MW |
|---|---:|---:|---:|---:|
| Nuclear | 3,300 | | 8.00 | 3,300 |
| Hydro ve ithalat | 2,500 | | 25.00 | 5,800 |
| Yeni CC | 2,000 | 6.451 | 50.90 | 7,800 |
| Ortalama CC | 5,000 | 7.800 | 61.12 | 12,800 |
| Gaz buhar | 1,000 | 10.293 | 80.02 | 13,800 |
| Gas turbine | 1,000 | 10.975 | 85.19 | 14,800 |
| Petrol buhar | 1,500 | 10.319 | 185.68 | 16,300 |

Ortalama CC için: $7.8\times7.58+2=61.12$. LP'yi HiGHS ile çözdük ve dengenin dualini okuduk. Son iki sütun tanımı sınar: toplam maliyeti yük + 1 MW ile ve gaz + 1 USD ile yeniden hesapladık.

| Yük MW | Marjinal ünite | $\lambda$ | $\lambda/P_g$ | $(\lambda-A)/(P_g+E)$ | Yük + 1 MW maliyet farkı | Gaz + 1 ile $\lambda$ farkı |
|---:|---|---:|---:|---:|---:|---:|
| 7,000 | Yeni CC | 50.90 | 8.12 | 6.451 | 50.90 | 6.451 |
| 10,000 | Ortalama CC | 61.12 | 9.75 | 7.800 | 61.12 | 7.800 |
| 12,500 | Ortalama CC | 61.12 | 9.75 | 7.800 | 61.12 | 7.800 |
| 13,300 | Gaz buhar | 80.02 | 12.76 | 10.293 | 80.02 | 10.293 |
| 14,500 | Gas turbine | 85.19 | 13.59 | 10.975 | 85.19 | 10.975 |
| 15,000 | Petrol buhar | 185.68 | 29.61 | 24.232 | 185.68 | 0.000 |
| 15,800 | Petrol buhar | 185.68 | 29.61 | 24.232 | 185.68 | 0.000 |

Üç şey okunur. Birincisi, dual gerçekten bir sonraki megavatın maliyetidir. Toplam maliyet 13,300 MW'ta 536,327.63 USD/h'tir ve 1 MW sonra tam 80.02 artar. İkincisi, $\lambda/P_g$ gerçek ısı oranından hep yüksektir, çünkü pay karbon ve $A$ taşır. 7.8'lik ünite marjinalken oran 9.75'tir. Üçüncüsü, petrol marjinal olunca oran 29.61'e çıkar, ama gaza duyarlılık sıfırdır.

**Adım 7, gerçek veriyle kontrol.** New England'da 2024'ten 2025'e on-peak fiyat 34.07 USD/MWh, gaz 3.21 USD/MMBtu arttı. Oran 10.61'dir. Bu 2025 fiyatı FERP (Forecast Energy Requirement Price) içerir, 2024 fiyatı içermez. FERP olmadan artış 29.05, oran 9.05'tir. Doğru aralık yaklaşık 9 ile 10.6 arasıdır. Bu aralık, tablodaki gaz ünitelerinin 6.451 ile 10.975 arasındaki eğiminin içinde kalır. Tek bir yılın farkı olduğu için tahmin olarak oku.

**Adım 8, basis baraya geçer.** İki bara, 500 MW hat. Batı'da gaz 1.34, Doğu'da 6.27. Her iki yanda 3,000 MW yük ve 4,000 MW kapasite, $HR=7.0$, $A=2$.

$$c_W=7.0\times1.34+2=11.38,\qquad c_E=7.0\times6.27+2=45.89$$

Çözüm: Batı 3,500 MW, Doğu 2,500 MW, hat 500 MW ile dolu. LMP'ler **11.38** ve **45.89**. Fark 34.51 USD/MWh'tir ve $7.0\times(6.27-1.34)$ ile aynıdır. Yük 171,810 USD öder, üreticiler 154,555 USD alır. Kalan 17,255 USD tıkanıklık gelirine eşittir: $34.51\times500$. Oranlar 8.49 ve 7.32 çıkar. İkisi de 7.0 değildir, çünkü LMP $A$'yı da içerir ve gaz ucuzken $A$'nın ağırlığı büyür.

**Adım 9, petrol gazın altına geçer.** Petrol fiyatı gerçektir: NY Harbor heating oil 2026-01-27'de 2.221 USD/galon idi (EIA). Santralin ödediği fiyatın yerine kullanıyoruz. Teslim maliyeti dışarıdadır, ayrıca birçok petrol buhar ünitesi residual oil yakar.

$$P_{oil}=\frac{2.221}{0.13735}=16.17\ \text{USD/MMBtu}$$

$$P_g^{*}=\frac{10.319}{7.0}\times16.17=23.84\quad(\text{petrol buhar}),\qquad P_g^{*}=\frac{13.145}{7.0}\times16.17=30.36\quad(\text{petrol CT})$$

Kuzeydoğu hub'larında gaz o gün 100'ü geçti, yani ikisinin de çok üstündeydi.

Gaz 100 iken yığın ters döner. Bu senaryoda $E=0$, $A=2$.

| Ünite | MW | Maliyet USD/MWh |
|---|---:|---:|
| Nuclear | 3,300 | 8.00 |
| Hydro ve ithalat | 2,500 | 25.00 |
| Petrol buhar | 1,500 | 168.86 |
| Petrol CT (combustion turbine) | 800 | 214.55 |
| Yeni CC | 2,000 | 647.10 |
| Ortalama CC | 5,000 | 782.00 |
| Gaz buhar | 1,000 | 1,031.30 |

| Yük MW | Marjinal ünite | $\lambda$ | $\lambda/P_g$ | Gaz + 1 ile $\lambda$ farkı |
|---:|---|---:|---:|---:|
| 7,000 | Petrol buhar | 168.86 | 1.69 | 0.000 |
| 8,000 | Petrol CT | 214.55 | 2.15 | 0.000 |
| 9,000 | Yeni CC | 647.10 | 6.47 | 6.451 |
| 12,000 | Ortalama CC | 782.00 | 7.82 | 7.800 |

8,000 MW'ta oran 2.15'tir. Hiçbir gaz ünitesi bu verimle çalışamaz. Bu sayı bir ısı oranı değil, marjinal yakıtın değiştiğinin işaretidir.

**Adım 10, aynı gaz gününde PJM teklifi.** Adım 3'teki ünite teslim gaz 100'de 685.90 USD/MWh teklif eder, yüzde 10 ekiyle 754.49. Teklif 145.96 USD/MMBtu'da 1,000'e, 292.29'da 2,000'e ulaşır. İlk sınırı geçmek doğrulanmış maliyet ister. İkincisinden sonra ek sıfırdır ve fiyat hesabındaki teklif 2,000'de durur.

**Adım 11, Fern'in gerçek sayıları.** PJM RTO day-ahead LMP ortalaması 362, real-time 290 USD/MWh oldu. Uplift on günde 805 milyon USD'ye ulaştı. ICE'ta 2026-01-27 teslimli PJM Western Hub real-time peak işlemi 1,014.40 USD/MWh idi. Bu bir LMP değil, ICE'ta işlem gören ürünün fiyatıdır. Western Hub'un o saatteki gaz noktası bilinmiyor. Gazın IMM'in kuzeydoğu hub'ları için verdiği gibi 100'ün üstünde olduğunu varsayarsak oran $1014.40/100=10.14$'ün altındadır. Bir gaz ünitesi için sıradan bir sayıdır. Bu varsayımla piyasa çok pahalı gaz çarpı normal bir ısı oranı ödedi. Henry Hub aynı gün 17.19'du. Oranı Henry Hub ile kurarsan 59.01 çıkar, bu sayı hiçbir santrali anlatmaz. Kuzeydoğu hub'ı ile Henry Hub arasındaki fark o gün en az 82.81 USD/MMBtu idi.
:::

Zincir bu sayılarda sonuna kadar görünüyor, ama gerçekte petrol sınırsız değildir. PJM IMM'e göre operatör petrol ve dual-fuel üniteleri "to conserve oil for the forecasted peaks" yönetti. EIA'ya göre petrol, 24 Ocak öğle saatlerinden 26 Ocak sabahının erken saatlerine kadar New England'da en büyük kaynaktı. Stok sınırlı bir ünite formülün söylediği her saatte çalışmaz. Sabit ısı oranlı bir model bu günleri yakalayamaz. Model marjinal yakıtı değiştirebilmeli ve stok sınırını hesaba katmalıdır.

::: dikkat
**$LMP/P_g$ bir ısı oranı değildir.** Yalnız iki fiyatın bölümüdür. EIA'nın 2026-11-01'de okunan tablosunda Western Hub 46.99 ile Tetco M3 1.34 oran olarak 35.07, Henry Hub 2.68 ile 17.53 verir. Hub seçimi sonucu iki kat değiştirir. Oran 7 ile 11 arasındaysa gaz marjinal olabilir. Çok üstündeyse kıtlık, başka yakıt ya da yanlış hub eşleşmesi düşün. Çok altındaysa fiyatı yenilenebilir üretim ya da gazın altına geçen başka bir yakıt belirliyor olabilir.

**Gaz petrolü geçti demek petrol ucuz demek değildir.** Gaz 20 USD/MMBtu, petrol 16.17 iken gaz MMBtu başına daha pahalıdır. Ama 7.0'lık gaz ünitesi 140.00, 10.319'luk petrol ünitesi 166.86 USD/MWh yakıt maliyeti taşır. Karşılaştırma MWh üzerinden yapılır. Geçiş bu örnekte 16.17'de değil 23.84'tedir.

**Geçiş fiyatı tek sayı değildir.** 16.17 USD/MMBtu petrolde, petrol buhar ünitesi 10.293'lük gaz buhara karşı 16.21'de, 6.451'lik yeni CC'ye karşı 25.87'de geçer. Hangi çifti seçtiğini söyle.

**Geçiş fiyatı petrolle birlikte oynar.** 2026-10-29'da aynı heating oil 4.657 USD/galon, yani 33.91 USD/MMBtu idi. 7.0'lık üniteye karşı petrol buharın geçiş fiyatı o gün 49.99'du. Bu, Ocak rakamının yaklaşık iki katıdır.
:::

## Veride nerede görürsün

::: veri
Yığın ve teklifler gerçek zamanda açık değildir. Fiyat, gaz ve marjinal yakıt ayrı yerlerden birleştirilir.

| Sistem | Rapor veya feed | Alan |
|---|---|---|
| PJM Data Miner 2 | `da_hrl_lmps`, `rt_hrl_lmps`, `rt_fivemin_hrl_lmps` | `total_lmp_da`, `system_energy_price_da`, `congestion_price_da`, `marginal_loss_price_da`, real-time için `_rt` |
| PJM Data Miner 2 | `energy_market_offers` | Teklifler dört ay sonra, maskeli yayımlanır |
| Monitoring Analytics (PJM IMM) | `data/marginal_fuel.shtml` | Saatlik marjinal yakıt payı, beş dakikalık sayımdan |
| MISO Market Reports | `_rt_mf.xlsx`, Real-Time Fuel on the Margin | Marjinal yakıt |
| SPP portalı | `FUEL-ON-MARGIN`; maskeli teklifler D+90: `DA-ENERGY-OFFERS`, `RTBM-ENERGY-OFFERS` | Günlük dosya |
| ISO-NE | `/transform/csv/genfuelmix` | `Marginal Flag`; yıllık kontrol için AMR Tablo 4-2 |
| NYISO | IMM SOM raporu, Şekil A-3 ve A-5 | 8 ve 11 MMBtu/MWh üstündeki saatler |
| CAISO OASIS | `PRC_FUEL`, `fuel_region_id=ALL` | Yakıt bölgesine göre gaz fiyatı |
| EIA günlük fiyatlar | Spot tablo | Gaz, elektrik, 7,000 Btu/kWh'te spark spread (elektrik fiyatı eksi yakıt maliyeti) |
| EIA Henry Hub | `rngwhhdD` | Günlük spot, USD/MMBtu |
| EIA ICE dosyası | `ice_electric-2026.xlsx` | `Price hub`, `Trade date`, `Delivery start date`, `Delivery end date`, `Wtd avg price` |

Fuel Cost Policy belgeleri ve cost-based teklifler yayımlanmaz. Hub bazında günlük gaz fiyatı ücretli feed'lerdedir. Fern sırasında PJM IMM bunu tablo olarak değil grafik olarak verdi.

PJM alan adları `gridstatus` istemcisinin kodundan gelir. PJM satırları sürümlüdür, `row_is_current=true` kullanmazsan çift sayarsın. SPP ve ISO-NE dosya adlarına son kez 2026-11-01'de bakıldı.

Pratik okuma: ilgili bara için LMP'yi al, aynı boru hattındaki endeksi eşleştir, $(LMP-A)/(P_g+E)$ hesapla ve marjinal yakıt dosyasıyla karşılaştır. Dosya gaz diyorsa ve oran 7 ile 11 arasındaysa zincir o saat çalışıyordur. Dosya gaz demiyorsa oranı ısı oranı gibi okuma.
:::
