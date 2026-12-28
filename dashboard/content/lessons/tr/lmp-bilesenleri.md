---
id: lmp-bilesenleri
track: fiyat
title: "LMP'nin üç bileşeni"
minutes: 25
status: dogrulandi
as_of: 2026-12-28
labs: [lmp-3bara]
sources:
  - title: "PJM Manual 11: Energy & Ancillary Services Market Operations, Rev. 138"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf"
    section: "§2.2 (ceza faktörü kuralı), §2.5.3.2 (N+1 marjinal kaynak), §2.9 ($3,700 tavanı), §2.17 (ceza değerleri)"
    date: "2026-12-01"
  - title: "PJM Operating Agreement, Schedule 1"
    url: "https://www.pjm.com/pjmfiles/directory/merged-tariffs/oa.pdf"
    section: "§2.5(c) (üç bileşenin tanımı, yürürlük 2023-06-01), §5.2.1(c) (day-ahead piyasasının yük ağırlıklı referans barası), §5.6.1 ve §5.6.2 (ceza faktörü, yürürlük 2023-06-01)"
    date: "2026-12-28"
  - title: "Monitoring Analytics, 2025 State of the Market Report for PJM"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec11.pdf"
    section: "Section 11, PDF s. 1-2 (yük ağırlıklı referans sabit bir yer değildir)"
  - title: "PJM Data Miner 2 API Guide"
    url: "https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf"
    section: "feed ve alan adları, LMP sürümleri, row_is_current"
  - title: "MISO BPM-002 Energy and Operating Reserve Markets, r27"
    url: "https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip"
    section: "§5.1.1, denklem 5-1 ile 5-11, PDF s. 198-203"
    date: "2026-09-30"
  - title: "SPP Integrated Marketplace Protocols 121"
    url: "https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip"
    section: "§4.5.3.1, PDF s. 225-226"
    date: "2026-11-03"
  - title: "NYISO Market Services Tariff, yayım 2026-10-29"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "§2.18 (Reference Bus), §17.1.1 (LBMP), §17.1.4 (Transmission Shortage Cost)"
    date: "2026-09-16"
  - title: "ISO-NE Market Rule 1"
    url: "https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf"
    section: "III.2.5(a) (real-time), III.2.6.1(a) (day-ahead)"
    date: "2026-11-01"
  - title: "ISO-NE Tariff, Section I (tanımlar)"
    url: "https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_1/sect_i.pdf"
    section: "I.2.2, Energy Component, Congestion Component, Loss Component"
    date: "2026-11-01"
  - title: "ISO-NE day-ahead LMP dosyası, 2026-11-02"
    url: "https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261102.csv"
    section: ".H.INTERNAL_HUB, HE18; 2026-12-28'de okundu"
    date: "2026-11-01"
  - title: "MISO day-ahead ex-post LMP dosyası, 2026-11-01"
    url: "https://docs.misoenergy.org/marketreports/20261101_da_expost_lmp.csv"
    section: "INDIANA.HUB, HE 18; 2026-12-28'de okundu"
    date: "2026-11-01"
  - title: "ISO-NE day-ahead LMP dosyası, 2026-10-30"
    url: "https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261030.csv"
    section: ".H.INTERNAL_HUB, HE18; 2026-12-28'de okundu"
    date: "2026-10-30"
  - title: "MISO day-ahead ex-post LMP dosyası, 2026-10-30"
    url: "https://docs.misoenergy.org/marketreports/20261030_da_expost_lmp.csv"
    section: "INDIANA.HUB, HE 18; 2026-12-28'de okundu"
    date: "2026-10-30"
  - title: "SPP Markets Public Data Guide and Samples v36"
    url: "https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip"
    section: "DA-LMP-B örnek dosyası, 2026-01-30 HE01"
  - title: "ERCOT public API spec"
    url: "https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json"
    section: "NP6-788-CD, NP6-787-CD, NP4-183-CD, NP6-86-CD"
  - title: "Potomac Economics, 2025 State of the Market Report for ERCOT"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf"
    section: "PDF s. 160 (enerji ve rezerv eş optimizasyonu, 2025-12-05)"
    date: "2026-06"
  - title: "NYISO LBMP eğitim sunumu, dosya tarihi 2026-10-06"
    url: "https://www.nyiso.com/documents/20142/3037451/3-LMBP.pdf/f7682e03-e921-eaab-09bf-690524b5ade6"
    section: "s. 8 ve 32: LBMP = Energy + Loss - Congestion. 2026-12-28'de ayrı bir oturumda okundu"
  - title: "EIA: NYISO saatlik day-ahead bölge fiyatları, 2025"
    url: "https://www.eia.gov/electricity/wholesalemarkets/csv/nyiso_lmp_da_hr_zones_2025.csv"
    section: "Congestion işaretinin sınaması, 11 bölge, 2024 dosyasıyla birlikte 2024-01-01 ile 2025-06-24 arası. Gerçek zaman: nyiso_lmp_rt_5min_zones_2025Q1 ve 2025Q2"
  - title: "gridstatus, açık kaynak istemci kodu (nyiso.py, ikincil kaynak)"
    url: "https://github.com/gridstatus/gridstatus/blob/main/gridstatus/nyiso.py"
    section: "NYISO alan adları"
  - title: "gridstatus, açık kaynak istemci kodu (caiso.py, ikincil kaynak)"
    url: "https://github.com/gridstatus/gridstatus/blob/main/gridstatus/caiso/caiso.py"
    section: "OASIS LMP_TYPE: LMP, MCE, MCC, MCL, MGHG"
  - title: "Utility Dive görüş yazısı, CAISO ve EDAM analizi (basın)"
    url: "https://www.utilitydive.com/news/caiso-edam-day-ahead-pacificorp-analysis/823240/"
    section: "Mayıs 2026 GHG bileşeni"
    date: "2026-06-25"
quiz:
  - q: "Dersteki üçgen şebekede yalnız teklifler değişiyor: bara 1 için 30, bara 2 için 50 $/MWh. Limit yine bağlı, iki ünite yine kısmi yükte. Bara 3'ün LMP'si kaç olur?"
    choices: ["50", "60", "70", "80"]
    answer: 2
    why: "Bara 3'e 1 MW eklemek için bara 2'yi 2 MW artırıp bara 1'i 1 MW kısmak gerekir: 2 × 50 - 30 = 70. Çözücü de μ = 60, λ = 70 ve LMP 30, 50, 70 veriyor. 50 en yüksek tekliftir, ama bir bara en yüksek tekliften pahalı olabilir. 60 da μ değeridir, fiyat değildir."
  - q: "LMP'ler 20, 40 ve 60. Bir RTO referans ağırlıklarını 0.5, 0.5, 0 olarak tanımlıyor. Enerji bileşeni ile bara 3'ün tıkanıklık bileşeni ne olur?"
    choices: ["Enerji 60, MCC3 0", "Enerji 30, MCC3 +30", "Enerji 40, MCC3 +20", "Enerji 30, MCC3 -30"]
    answer: 1
    why: "Enerji bileşeni referans ağırlıklarıyla alınan LMP ortalamasıdır: 0.5 × 20 + 0.5 × 40 = 30. MCC3 = 60 - 30 = +30. Kaydırılmış faktörlerle hesap da aynı sonucu verir: MCC = -S' × μ sırasıyla -10, +10, +30. LMP'ler değişmez. Bu yüzden tek başına bir MCC değeri, referans bilinmeden yorumlanamaz."
  - q: "NYISO dosyasında bir satır: energy 40.00, losses -1.20, congestion -10.00. Bu satırın LBMP değeri kaçtır?"
    choices: ["28.80, çünkü üç sütunu toplamak yeterlidir", "48.80, çünkü yayımlanan congestion ters işaretlidir", "38.80, çünkü congestion toplama girmez"]
    answer: 1
    why: "Tarife γ = λ + γL + γC der, ama yayımlanan sütun ters işaretlidir. LBMP = energy + loss - posted congestion = 40 - 1.20 + 10 = 48.80. NYISO'nun LBMP eğitim sunumu aynı formülü yazar (s. 8, 32), EIA'in bölge fiyatı kopyası da bunu doğrular. Yeni bir dosyada yine önce LBMP sütununu kullanarak işareti kontrol et."
  - q: "Yük bara 3'te 900 MW. Bara 1 20, bara 2 40 $/MWh teklif veriyor, ikisi de 1,000 MW. 1-3 hattının limiti 500 MW. Çözüm g1 = 600, g2 = 300, μ = 60. Tıkanıklık rantı ne kadar ve nereden kontrol edilir?"
    choices: ["30,000 dolar, μ × limit = 60 × 500 ile aynı", "20,000 dolar, 1,000 MW × (40 - 20)", "54,000 dolar, yükün toplam ödemesi"]
    answer: 0
    why: "Yük 900 × 60 = 54,000 öder, üreticiler 600 × 20 + 300 × 40 = 24,000 alır. Fark 30,000'dir ve μ × F = 60 × 500 ile aynıdır. Eşitlik kayıpsız durumda ve hat tam limitindeyken geçerlidir. Bu para FTR ödemelerini fonlar. Yükün ödemesi rantın kendisi değildir, üreticilere giden kısım düşülür."
  - q: "Üçgen şebekede tek kısıt bağlı. Bara 2'nin LMP'si 15, bara 3'ünki 40 $/MWh, bütün teklifler pozitif. Bara 1'in LMP'si kaç olur ve bara 1'de 5 $/MWh teklif veren ünite çalışır mı?"
    choices: ["5, ünite marjinal kalır", "-10, ünite çalışmaz", "15, iki bara aynı fiyatı alır"]
    answer: 1
    why: "Tek kısıtta LMP = λ - S × μ ve S değerleri 2/3, 1/3, 0 eşit aralıklıdır, yani LMP'ler aritmetik dizi oluşturur: LMP1 = 2 × 15 - 40 = -10. Teklifler pozitifken fiyat negatif olabilir, çünkü bara 1'e 1 MW yük eklemek hattı rahatlatır ve daha pahalı üretimi azaltır. Ünite 5 dolar ister, fiyat -10 olduğu için üretimi sıfır kalır."
---

LMP (locational marginal price), şebekedeki bir baraya (bus, fiyatlanan düğüm) bir megavat daha teslim etmenin sistem maliyetidir. ABD'nin organize piyasalarını işleten ISO ve RTO'lar (bağımsız sistem ve piyasa işletmecileri) bu fiyatı her bara ve her aralık için üretir. Yük çektiği enerjiyi bu fiyattan öder, üretici verdiği enerjinin karşılığını bu fiyattan alır. Virtual ve ikili pozisyonlar LMP farkları üzerinden kapanır. FTR (financial transmission right, tıkanıklık farkına yazılan finansal hak) tıkanıklık bileşeninin farkıyla ödenir. LMP bir teklif değildir. Optimizasyon probleminin dual değişkenidir, bu yüzden bir bara piyasadaki bütün tekliflerden pahalı çıkabilir. ISO'lar bu sayıyı üç parçaya böler: energy (enerji), congestion (tıkanıklık) ve losses (kayıp). Bu ders parçaların nereden geldiğini, hangi işaretle toplandığını ve hangisinin fiziksel anlam taşıdığını sayılarla gösterir.

## Nasıl çalışır

ISO, teklifleri ve yükü alır, en ucuz üretim planını şebeke limitleri altında bulur. Bu işe SCED (security-constrained economic dispatch) denir. Çözücü tek tek megavatlara fiyat yazmaz. Her kısıt için bir dual değer üretir. LMP bu dual değerlerden kurulur.

**Enerji bileşeni.** Sistemde bir megavat daha enerji üretmenin referans noktasındaki fiyatıdır. Aynı aralıkta her barada aynı sayıdır. Referans sabit bir bara ya da yük ağırlıklı bir bara kümesi olabilir.

**Tıkanıklık bileşeni.** Bir hat ya da kısıt limitine dayandığında bağlıdır (binding). Limiti 1 MW gevşetmenin toplam maliyette yarattığı düşüş, o kısıtın shadow price değeridir ($\mu$). Her baranın kısıta katkısı shift factor ile ölçülür: baraya verilen 1 MW'ın kaç MW'ı o kısıttan geçer. Tıkanıklık bileşeni bu ikisinin çarpımından gelir. Kısıt bağlı değilse $\mu = 0$ olur ve tıkanıklık bileşeni kaybolur.

**Kayıp bileşeni.** Baraya verilen 1 MW sistem kaybını artırıyor ya da azaltıyorsa, bu etki enerji fiyatıyla çarpılıp LMP'ye eklenir. Kaybın ayrıntısı bir sonraki dersin konusudur. Burada yalnız toplamdaki yerini görüyoruz.

**Fiziksel olan yalnız toplamdır.** Referansı değiştirirsen enerji ve tıkanıklık bileşenleri kayar, LMP değişmez. İki bara arasındaki LMP farkı da değişmez. FTR ve virtual gibi ürünlerin farklara yazılması bu yüzden sağlamdır.

**Elle çözümün mantığı.** $n$ kısıt bağlıysa $n+1$ marjinal kaynak gerekir. Marjinal kaynak, kısmi yükte çalışan ve fiyatı teklifine eşit olan ünitedir. Bu $n+1$ denklem $\lambda$ ve $\mu$ değerlerini verir. PJM kendi çözücüsünde aynı sayımı kullanır: Manual 11 §2.5.3.2 marjinal kaynak sayısını "N+1" ile karşılaştırır.

**Para nereye gider.** Yük pahalı barada öder, üretici ucuz barada alır. ISO'da kalan fark tıkanıklık gelirini (congestion revenue) oluşturur. FTR ödemeleri bu paradan fonlanır.

## Hesap

::: formul
$$LMP_i=\lambda+MLC_i+MCC_i$$

$$MCC_i=-\sum_k S_{i,k}\,\mu_k$$

$$MLC_i=(DF_i-1)\,\lambda=-\frac{\partial L}{\partial P_i}\,\lambda$$

$$S^{(w)}_{i,k}=S^{(r)}_{i,k}-\sum_j w_j S^{(r)}_{j,k},\qquad \lambda^{(w)}=\sum_j w_j\,LMP_j$$

$$CR=\sum_i LMP_i\,d_i-\sum_i LMP_i\,g_i=\sum_k\mu_k F_k$$
:::

Üçüncü satır kayıplı durumdur, son satır kayıpsız durum içindir ve hat tam limitindeyken geçerlidir.

Formül şuradan gelir. Kayıpsız ISO problemi tek enerji dengesi ve shift factor'lı akış limitleri içerir:

$$C^{*}(d)=\min_{g}\ \sum_i c_i g_i\quad\text{s.t.}\quad\sum_i g_i=\sum_i d_i\ (\lambda),\qquad\sum_i S_{i,k}(g_i-d_i)\le F_k\ (\mu_k\ge 0),\qquad 0\le g_i\le\bar g_i$$

Lagrangian şöyledir:

$$\mathcal{L}=\sum_i c_i g_i+\lambda\Big(\sum_i d_i-\sum_i g_i\Big)+\sum_k\mu_k\Big(\sum_i S_{i,k}(g_i-d_i)-F_k\Big)+\dots$$

Zarf teoremi, optimal maliyetin $d_i$ türevini doğrudan verir: $LMP_i=\partial C^{*}/\partial d_i=\lambda-\sum_k S_{i,k}\mu_k$. Marjinal ünite için $c_i=LMP_i$ geçerlidir. Rant eşitliği için LMP'yi yerine koyarsın: $\sum_i(d_i-g_i)=0$ olduğundan $\lambda$ terimi düşer, geriye $\sum_k\mu_k\sum_i S_{i,k}(g_i-d_i)$ kalır. $\mu_k$ yalnız akış limite eşitken sıfırdan farklıdır, bu yüzden toplam $\sum_k\mu_k F_k$ olur.

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $LMP_i$ | Bara $i$'nin fiyatı, $\partial C^{*}/\partial d_i$ | \$/MWh | MISO BPM-002 eq. 5-1, NYISO MST §17.1.1 ($\gamma_i$), SPP Protocols §4.5.3.1 |
| $\lambda$ | Enerji bileşeni. MISO ve SPP'de MEC, PJM'de System Energy Price, NYISO'da $\lambda_R$ | \$/MWh | BPM-002 eq. 5-2, 5-9; MST §17.1.1 |
| $MCC_i$ | Tıkanıklık bileşeni (marginal congestion component). NYISO'da $\gamma_{Ci}$ | \$/MWh | BPM-002 eq. 5-7; SPP §4.5.3.1 |
| $MLC_i$ | Kayıp bileşeni (marginal loss component). NYISO'da $\gamma_{Li}$ | \$/MWh | BPM-002 eq. 5-5, 5-6; MST §17.1.1 |
| $S_{i,k}$ | Shift factor: $i$'ye verilip referanstan çekilen 1 MW'ın kısıt $k$ üzerindeki akışı. MISO ve SPP'de $Sens_{ik}$, NYISO'da $GF_{ik}$ | MW/MW | BPM-002 eq. 5-7; MST §17.1.1 |
| $\mu_k$ | Kısıt $k$'nin shadow price değeri, $\mu_k\ge 0$. Limiti gevşeten 1 MW'ın maliyet etkisi | \$/MWh | BPM-002 eq. 5-7; SPP'de $SP_k$ |
| $F_k$ | Bağlı kısıtın limiti | MW | Model girdisi |
| $g_i$, $d_i$ | Temizlenen üretim ve yük | MW | Model çıktısı ve girdisi |
| $c_i$, $\bar g_i$ | Teklif ve kapasite | \$/MWh, MW | Teklif verisi |
| $DF_i$ | Delivery factor, $DF_i=1-\partial L/\partial P_i$ | MW/MW | MST §17.1.1 |
| $\partial L/\partial P_i$ | Marjinal kayıp duyarlılığı. MISO ve SPP'de $MLSF_i$ | MW/MW | BPM-002 eq. 5-5, 5-6; SPP §4.5.3.1 |
| $w_j$ | Referans ağırlığı, toplamı 1 | birimsiz | BPM-002 eq. 5-9 |
| $CR$ | Tıkanıklık geliri, bir aralık için | \$/h | Türetme, kayıpsız durum |

Piyasalar özdeşlikte birleşir, ama referansta ve işarette ayrılır.

| Piyasa | Özdeşlik | Referans | Dikkat |
|---|---|---|---|
| PJM | `total_lmp` = system energy + congestion + marginal loss. M11 ve OA üç bileşeni sözle tanımlar, $S$ ve $\mu$ denklemini vermez | Yük ağırlıklı. OA Schedule 1 §5.2.1(c) ona "load weighted reference bus" der. Yükün dağılımıyla yer değiştirir (Monitoring Analytics) | Bileşen LMP'ye eklenir |
| MISO | LMP = MEC + MCC + MLC | "fixed market Load distributed Reference Bus". Day-ahead ağırlığı sabit talep teklifleri, real-time ağırlığı kısa vadeli tahmin | Dosyada MEC satırı yok |
| SPP | LMP = MEC + MLC + MCC | Dağıtılmış yük barası | MEC, Balancing Authority Area (dengeleme alanı) bazındadır, yani tek sayı olmayabilir |
| NYISO | $\gamma_i=\lambda_R+\gamma_{Li}+\gamma_{Ci}$ | **Sabit bara:** NYPA Marcy 345 kV | Yayımlanan congestion sütunu **ters işaretlidir**: LBMP = energy + loss - posted congestion (NYISO LBMP sunumu, s. 8, 32) |
| ISO-NE | LMP = Energy + Congestion + Marginal Loss | Tek bir referans noktası. Tarife enerji bileşenini bu noktadaki LMP olarak tanımlar, noktanın yerini yazmaz (I.2.2) | Real-time LMP rezerv etkilerini de taşır (III.2.5(a)). Day-ahead LMP yan hizmet maliyetini de taşır (III.2.6.1(a)) |
| ERCOT | Raporda yalnız LMP var, bileşen alanı yok | Okunamadı | `ercot.com` açılamadı, bileşen formülü burada verilmiyor |
| CAISO | LMP = MCE + MCC + MCL + MGHG | Kaynaklarda okunamadı | Dördüncü parça sera gazı (greenhouse gas) bileşenidir. Toplam veride test edilemedi |

MISO aynı özdeşliği iki piyasada farklı sırayla kurar. Day-ahead'de LMP shadow price'tır ve MCC artıktır: $MCC_i=LMP_i-MEC_r-MLC_i$ (5-10). Real-time'da MEC shadow price'tır ve LMP toplamdır (5-11). Yayımlanan sayılar aynıdır.

Yalın formül gerçek hesabın tamamı değildir. MISO'nun 5-7 denklemi rezerv tedarik terimleri içerir. PJM'de rezerv kıtlığı enerji bileşenine girer ve M11 §2.9 bu bileşenin tavanını \$3,700/MWh olarak koyar (\$2,000 + \$1,700), tıkanıklık ve kayıp bunun üzerine artı ya da eksi eklenir. M11 §2.2'ye göre Congestion Price da rezerv ceza faktörlerinin bir kısmını taşıyabilir. IMM raporuna göre ERCOT 2025-12-05'ten beri enerji ve rezervi SCED içinde birlikte optimize eder. Bu tarihin iki yanındaki fiyatları aynı yapıda sayma.

::: dikkat
**$\mu$ sınırsız değildir.** Kısıt çözülemiyorsa fiyatı ceza faktörü belirler. PJM M11 §2.2: Congestion Price "is set to the specified transmission constraint penalty factor". Varsayılanlar (Rev. 138, §2.17): day-ahead dispatch run \$30,000/MWh, day-ahead pricing run \$2,000/MWh, real-time iki run \$2,000/MWh. Komşu RTO ile ortak yönetilen real-time kısıtta varsayılan \$1,000/MWh ya da anlaşılan değerdir (OA Schedule 1 §5.6.2), PJM tek bir kısıt için değeri değiştirebilir. §5.6.1'e göre faktör shadow price'ı yalnız real-time piyasasında belirler, day-ahead'de çözümü mümkün kılmaya yarar. NYISO'da kısıtın fiyatı Transmission Shortage Cost ile sınırlıdır, tesislerin çoğunda altı adımla: \$200, \$350, \$600, \$1,500, \$2,500, \$4,000 (MST §17.1.4, yürürlük 2026-09-16). Bu durumda LMP'yi ekonomi değil idari sayı belirler.
:::

## Örnek

::: ornek
**Örnek, rakamlar temsilîdir.** Eşit reaktanslı üç hatlı bir üçgen. A ünitesi bara 1'de \$20/MWh, 500 MW. B ünitesi bara 2'de \$40/MWh, 300 MW. Yük bara 2'de 100 MW, bara 3'te 300 MW. 1-3 hattının limiti 200 MW, öteki hatlar serbest.

**Adım 1, shift factor.** Referans bara 3. Reaktans matrisinden çıkan faktörler:

| Hat | Bara 1'e 1 MW | Bara 2'ye 1 MW | Bara 3 |
|---:|---:|---:|---:|
| 1-2 | 0.3333 | -0.3333 | 0 |
| 1-3 | 0.6667 | 0.3333 | 0 |
| 2-3 | 0.3333 | 0.6667 | 0 |

Bara 1'den bara 3'e giden 1 MW'ın 2/3'ü doğrudan hattan, 1/3'ü bara 2 üzerinden gider. Bu yüzden $F_{13}=\tfrac23(g_1-d_1)+\tfrac13(g_2-d_2)$.

**Adım 2, kısıtsız plan.** En ucuz çözüm A'dan 400 MW, B'den 0 MW alır. Maliyet \$8,000. Ama $F_{13}=\tfrac23(400)+\tfrac13(-100)=233.33$ MW. Limit 33.33 MW aşılıyor.

**Adım 3, kısıtlı plan.** $F_{13}=200$ ve $g_1+g_2=400$ birlikte $g_1=300$, $g_2=100$ verir. Maliyet \$10,000. Akışlar 1-2'de 100, 1-3'te 200, 2-3'te 100 MW.

**Adım 4, dual değerler.** İki ünite de kısmi yükte, yani ikisi de marjinal. Bir kısıt, iki marjinal kaynak:

$$20=\lambda-\tfrac23\mu,\qquad 40=\lambda-\tfrac13\mu$$

Çıkarınca $\tfrac13\mu=20$, yani $\mu=60$ ve $\lambda=60$. Fiyatlar:

$$LMP_1=60-\tfrac23(60)=20,\qquad LMP_2=60-\tfrac13(60)=40,\qquad LMP_3=60-0=60$$

Bara 3, \$60 öder. Oysa hiçbir ünite \$40'ın üstünde teklif vermiyor.

**Adım 5, tanımı sına.** Modeli yeniden çözüyoruz:

| Değişiklik | Yeni dağıtım A, B | Maliyet farkı |
|---|---:|---:|
| Bara 1'de +1 MW yük | 301, 100 | +\$20 |
| Bara 2'de +1 MW yük | 300, 101 | +\$40 |
| Bara 3'te +1 MW yük | 299, 102 | +\$60 |
| 1-3 limiti 201 MW | 303, 97 | -\$60 |

Bara 3'teki ek 1 MW, B'yi 2 MW artırıp A'yı 1 MW kısmayı gerektirir: $2\times40-20=60$. Limit satırı da $\mu=60$ değerinin ne demek olduğunu gösterir.

**Adım 6, referansı değiştir.** LMP aynı kalır, bileşenler kayar. Yük ağırlıklı satır $w=(0,\ 0.25,\ 0.75)$ kullanır, $\sum_j w_jS_j=0.0833$ ve kaydırılmış faktörler 0.5833, 0.25, -0.0833 olur.

| Referans | Enerji | MCC 1 | MCC 2 | MCC 3 | LMP | MCC3 - MCC1 |
|---|---:|---:|---:|---:|---|---:|
| Bara 3 | 60 | -40 | -20 | 0 | 20, 40, 60 | 40 |
| Bara 1 | 20 | 0 | +20 | +40 | 20, 40, 60 | 40 |
| Yük ağırlıklı | 55 | -35 | -15 | +5 | 20, 40, 60 | 40 |

Yük ağırlıklı enerji bileşeni MISO'nun 5-9 denklemiyle de çıkar: $(100\times40+300\times60)/400=55$.

**Adım 7, para.** Yük $100\times40+300\times60=$ \$22,000 öder. Üreticiler $300\times20+100\times40=$ \$10,000 alır. Fark **\$12,000** ve $\mu F=60\times200$ ile aynıdır. A ve B'nin kârı sıfırdır, çünkü ikisi de teklifinden ödeme alır.

**Adım 8, kayıp da eklenince.** Ayrı bir bara: $\lambda=40$, $DF=0.97$, tek kısıtta $GF=-0.20$, $\mu=50$.

- Kayıp: $(0.97-1)\times40=-1.20$. MISO biçimi aynı sayıyı verir: $MLSF=0.03$, $MLC=-0.03\times40=-1.20$.
- Tıkanıklık: $-(-0.20\times50)=+10.00$.
- LMP: $40-1.20+10.00=$ **48.80**. NYISO dosyasında congestion sütunu burada -10.00 görünürdü.

**Adım 9, ceza faktörü.** İlk şebekede limiti 100 MW yap. B tam kapasitede (300 MW) ve A en az 100 MW üretmek zorunda. Akış en az 133.33 MW, limit 33.33 MW aşılıyor. Kısıtı \$2,000/MWh cezayla yumuşatınca $\mu=2{,}000$ olur. Tek marjinal ünite A olduğu için $20=\lambda-\tfrac23(2{,}000)$, yani $\lambda=1{,}353.33$. LMP'ler 20.00, 686.67 ve 1,353.33 çıkar. Teklifler hâlâ \$20 ve \$40. Bu sade modelde fiyatı ceza sayısı belirliyor.
:::

Kodda aynı sonuç iki bağımsız yoldan çıktı: bara dengesi dualleri (B-theta biçimi) ve shift factor'lı ISO biçimi.

::: dikkat
**Tıkanıklık rantı, tıkanıklık maliyeti değildir.** Örnekte hat, üretim maliyetini \$8,000'den \$10,000'e çıkarır. Gerçek kayıp \$2,000'dir. Rant ise \$12,000'dir. Rant, yük ile üretici arasındaki bir aktarımdır, kaynak israfı değildir. Limit 150 MW olunca rant \$9,000, 230 MW olunca \$13,800 olur, 240 MW'ta kısıt düşer ve rant sıfırlanır. Fiyatlar 150 ile 230 MW arasında hiç değişmez, çünkü marjinal üniteler aynıdır.

**Negatif MCC ucuz anlamına gelmez.** Tablonun her satırında işaret değişti. Referans bara 1 iken bütün MCC'ler sıfır ya da pozitif, bara 3 iken sıfır ya da negatif. Bir MCC'yi yorumlarken referansı bil. Karşılaştırılabilir olan, aynı piyasadaki iki bara arasındaki farktır. Farklı referanslı iki piyasanın enerji bileşenleri de bu yüzden aynı şeyi ölçmez.

**Fiyat teklif aralığının dışına çıkabilir.** Lab'ın negatif LMP ayarında teklifler \$5, \$15 ve \$40, yük bara 3'te 400 MW, limit 100 MW. Sonuç $\mu=75$ ve LMP -10, 15, 40. Bara 1'e eklenen yük hattı rahatlattığı için fiyat negatife iner. Teklif negatif değildir.
:::

## Laboratuvar

"Hat bağlı" ayarıyla başla, limiti 150 MW'tan 240 MW'a çek, LMP'lerin sabit kaldığını, rantın büyüdüğünü ve 233.33 MW'ı geçince her şeyin \$20'ye düştüğünü izle, sonra referans tablosunda MCC'lerin kaymasına bak.

{{lab:lmp-3bara}}

## Veride nerede görürsün

::: veri
Her ISO bileşenleri kendi adıyla yayımlar.

| Sistem | Rapor veya feed | Alan |
|---|---|---|
| PJM Data Miner 2 (API anahtarı gerekir) | `da_hrl_lmps`, `rt_hrl_lmps`, `rt_fivemin_hrl_lmps`, `rt_unverified_fivemin_lmps` | `total_lmp_da`, `system_energy_price_da`, `congestion_price_da`, `marginal_loss_price_da`, real-time için `_rt` |
| PJM, kısıtlar | `da_marginal_value`, `rt_marginal_value`, `da_transconstraints` | Bağlı kısıtlar ve shadow price |
| MISO Market Reports | `YYYYMMDD_da_expost_lmp.csv`, `YYYYMMDD_da_exante_lmp.csv`, `YYYYMMDD_rt_lmp_final.csv` | `Node`, `Type`, `Value`, `HE 1` ile `HE 24`. `Value` şunlardan biridir: `LMP`, `MCC`, `MLC`. MEC = LMP - MCC - MLC |
| MISO, kısıtlar | `YYYYMMDD_da_bc.xls` | Bağlı kısıtlar |
| SPP portalı | `DA-LMP-SL-*.csv`, `RTBM-LMP-SL-*.csv`, bara bazında `RTBM-LMP-B-*` | `LMP`, `MLC`, `MCC`, `MEC` |
| NYISO MIS | `damlbmp`, `realtime` CSV | `LBMP ($/MWHr)`, `Marginal Cost Losses ($/MWHr)`, `Marginal Cost Congestion ($/MWHr)` |
| ISO-NE | `WW_DALMP_ISO_YYYYMMDD.csv`, `lmp_rt_final_YYYYMMDD.csv`, `lmp_5min_YYYYMMDD_HH-HH.csv` | `Locational Marginal Price`, `Energy Component`, `Congestion Component`, `Marginal Loss Component` |
| ERCOT | `NP6-788-CD`, `NP6-787-CD`, `NP4-183-CD`; kısıtlar `NP6-86-CD` | `LMP`, `SCEDTimestamp`, `settlementPoint`, `busName`; kısıtta `shadowPrice`, `constraintName`. Bileşen alanı yok |
| CAISO OASIS | `PRC_LMP`, `PRC_RTPD_LMP`, `PRC_INTVL_LMP`, `PRC_HASP_LMP` | `LMP_TYPE`: `LMP`, `MCE`, `MCC`, `MCL`, `MGHG` |

PJM adları PJM'in Data Miner 2 API kılavuzundan gelir. NYISO ve CAISO adları ikincil bir kaynaktan, `gridstatus` istemcisinin kodundan gelir. Bu üç sistemin canlı satırı bu ders için açılmadı. NYISO'nun ters congestion işareti, EIA'in bölge fiyatı kopyasında sınandı. Day-ahead'de congestion, Ocak 2024 ile Haziran 2025 arasında 9,312 saatte bölgeler arasında en az 5 cent ayrıldı ve hepsinde yalnız ters işaret her bölgeye aynı enerji fiyatını verdi. 2025'in 37,327 beş dakikalık gerçek zaman aralığında da sonuç aynıdır. PJM'de LMP satırları sürümlüdür, `row_is_current=true` kullanmazsan çift sayarsın.

Gerçek satırlar, yayımlanan dosyalardan 2026-12-28'de okundu (HE, hour ending, saat bitişi):

| Dosya | Konum | Enerji | Tıkanıklık | Kayıp | LMP |
|---|---|---:|---:|---:|---:|
| ISO-NE DA, 2026-11-02 HE18 | `.H.INTERNAL_HUB` | 67.85 | 0.01 | 0.62 | 68.48 |
| MISO DA ex-post, 2026-11-01 HE18 | `INDIANA.HUB` | 60.74 (hesaplanan) | 5.72 | 1.90 | 68.36 |
| ISO-NE DA, 2026-10-30 HE18 | `.H.INTERNAL_HUB` | 39.97 | 0.01 | 0.37 | 40.35 |
| MISO DA ex-post, 2026-10-30 HE18 | `INDIANA.HUB` | 69.73 (hesaplanan) | 6.47 | 1.14 | 77.34 |

Üç tutarlılık testi uygula. ISO-NE'nin 2026-11-02 dosyasındaki 28,968 satırda LMP'den üç bileşen çıkınca kalan sıfırdır ve 1,207 lokasyonda her saat tek bir enerji bileşeni vardır. MISO'nun 2026-11-01 dosyasında 2,628 düğümün hepsi HE18 için aynı MEC'i verir: 60.74. MISO'da `INDIANA.HUB` için HE18 ex-ante LMP 68.27, ex-post LMP 68.36'dır, yani iki dosya aynı şey değildir.

Hub satırındaki kayıp bileşeninden örtük duyarlılık da çıkar: $-1.90/60.74=-0.0313$. Yani bu noktaya 1 MW enerji vermek, referansa göre kaybı ortalama 0.03 MW azaltır.

SPP'nin yayımladığı örnek dosya özdeşliği de gösterir, ama 2026-01-30 tarihli bu dosya test ortamından gelir, piyasa geçmişi değildir. `CSWS112_WGORLD1` düğümünde DA HE01: $26.9317+0.2877+22.5090=49.7284$. Aynı saatte MEC doğuda 26.93, batıda 23.45 idi, yani fark 3.48 \$/MWh. Enerji bileşeni orada alan bazındadır.

CAISO'nun gün öncesi GHG bileşeni mayıs 2026'da ortalama yaklaşık \$2.28/MWh oldu, öğle bloğunda \$0.14 kaldı (basın kaynağı). Temsilî bir satır: $30.00+4.50+0.80+2.28=37.58$ \$/MWh.
:::
