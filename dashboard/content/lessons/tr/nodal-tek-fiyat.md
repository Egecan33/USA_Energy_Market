---
id: nodal-tek-fiyat
track: gecis
title: "Neden düğümsel fiyat: iki baralı ilk örnek"
minutes: 15
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: []
source_metadata_lang: tr
sources:
  - title: "PJM Manual 11: Energy & Ancillary Services Market Operations, Rev. 138, yürürlük 2026-12-01"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf"
    section: "PDF s. 22 (LMP bileşenleri); PDF s. 23 (day-ahead amacı); §2.5.3.2, PDF s. 60 (N+1 marjinal kaynak); §2.17, PDF s. 81-82 (ceza faktörleri); §4.3.2, PDF s. 126 (reactive transfer interface)"
  - title: "PJM Manual 03: Transmission Operations"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m03.pdf"
    section: "PDF s. 28, 31 (normal ve emergency rating, kontenjans sonrası yüklenmenin kontrolü)"
  - title: "PJM Operating Agreement, Schedule 1"
    url: "https://www.pjm.com/directory/merged-tariffs/oa.pdf"
    section: "§2.5(c), PDF s. 334-335 (System Energy Price, Congestion Price ve Loss Price tanımı)"
  - title: "ISO-NE Internal Market Monitor, Markets Primer"
    url: "https://www.iso-ne.com/static-assets/documents/100023/imm-markets-primer.pdf"
    section: "PDF s. 22-23 (LMP bileşenleri; dipnot 15: referans, yük ağırlıklı ortalama)"
  - title: "MISO BPM-002 Energy and Operating Reserve Markets, r27, yürürlük 2026-09-30"
    url: "https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip"
    section: "§5.1.1, denklem 5-1 ile 5-11, PDF s. 197-203; §8.2.6.1 (Transmission Constraint Demand Curve); ana metnin r27 redline dosyası okundu"
  - title: "NYISO Market Services Tariff, yayım 2026-12-07, Attachment B yürürlük 2026-09-16"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "§2.18 (Reference Bus), §17.1.1 (LBMP), §17.1.4 (Transmission Shortage Cost)"
  - title: "SPP Integrated Marketplace Protocols 121 (Active Version), 2026-11-03"
    url: "https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip"
    section: "§4.5.3.1, PDF s. 225-226"
  - title: "PJM, LMP Bus Model, 2026-09-16"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/energy/lmp-model-info/lmp-bus-model-updates/lmp-bus-model.xlsx"
    section: "Düğüm listesi; 2026-12-28'de okundu"
  - title: "MISO, day-ahead ExPost LMP, 2026-11-01"
    url: "https://docs.misoenergy.org/marketreports/20261101_da_expost_lmp.csv"
    section: "HE1; hub ve düğüm değerleri"
  - title: "ISO-NE, day-ahead LMP dosyası, 2026-11-01"
    url: "https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261101.csv"
    section: "Alan adları ve lokasyon sayısı"
  - title: "Monitoring Analytics, 2025 State of the Market Report for PJM, Section 11"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec11.pdf"
    section: "Section 11 (tıkanıklık tanımı, yük ağırlıklı referans)"
  - title: "Monitoring Analytics, 2025 State of the Market Report for PJM, Volume 1"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-vol1.pdf"
    section: "s. 85 (2025 tıkanıklık maliyeti)"
  - title: "Monitoring Analytics, 2025 State of the Market Report for PJM, Section 13"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec13.pdf"
    section: "s. 2 (FTR'nin amacı), s. 5 (FTR sahipliği)"
  - title: "Monitoring Analytics, Q3 2026 State of the Market Report for PJM, Section 1"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec1.pdf"
    section: "PDF s. 36 (control limit ve ceza faktörü), s. 82-83 (ilk dokuz ay tıkanıklık, 2026/27 dengelemesi)"
  - title: "Monitoring Analytics, Q2 2026 State of the Market Report for PJM, Section 1"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf"
    section: "PDF s. 84 (2025/26 ARR ve FTR dengelemesi)"
  - title: "Monitoring Analytics, Q3 2026 State of the Market Report for PJM, Section 3"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec3.pdf"
    section: "PDF s. 57-58 ($30,000 ile $2,000 ayrımının sonuçları)"
  - title: "NERC, State of Reliability 2026 Technical Assessment"
    url: "https://www.nerc.com/globalassets/programs/rapa/pa/nerc_sor_2026_technical_assessment.pdf"
    section: "PDF s. 60 (IROL tanımı, 30 dakika sınırı)"
  - title: "gridstatus, pjm.py (ikincil kaynak: PJM alan adları)"
    url: "https://github.com/gridstatus/gridstatus/blob/main/gridstatus/pjm.py"
    section: "da_hrl_lmps alanları"
  - title: "NYISO LBMP eğitim sunumu, dosya tarihi 2026-10-06"
    url: "https://www.nyiso.com/documents/20142/3037451/3-LMBP.pdf/f7682e03-e921-eaab-09bf-690524b5ade6"
    section: "s. 8 ve 32: LBMP = Energy + Loss - Congestion. 2026-12-28'de ayrı bir oturumda okundu"
  - title: "EIA: NYISO saatlik day-ahead bölge fiyatları, 2025"
    url: "https://www.eia.gov/electricity/wholesalemarkets/csv/nyiso_lmp_da_hr_zones_2025.csv"
    section: "Congestion işaretinin sınaması, 11 bölge, 2024 dosyasıyla birlikte 2024-01-01 ile 2025-06-24 arası. Gerçek zaman: nyiso_lmp_rt_5min_zones_2025Q1 ve 2025Q2"
  - title: "gridstatus, nyiso.py (ikincil kaynak: NYISO alan adları)"
    url: "https://github.com/gridstatus/gridstatus/blob/main/gridstatus/nyiso.py"
    section: "damlbmp alanları"
  - title: "gridstatus, caiso.py (ikincil kaynak: CAISO bileşen adları)"
    url: "https://github.com/gridstatus/gridstatus/blob/main/gridstatus/caiso/caiso.py"
    section: "PRC_LMP bileşenleri"
  - title: "Potomac Economics, 2025 State of the Market Report for ERCOT"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf"
    section: "PDF s. 81 (LMP, congestion rent ve CRR); s. 84 (2025 shadow price cap'leri)"
  - title: "ERCOT public API spec"
    url: "https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json"
    section: "NP4-183-CD, NP6-86-CD, LMPs by Resource Nodes"
quiz:
  - q: "A barasında G1 $30/MWh, B barasında G2 $70/MWh teklif veriyor. Yükün tamamı B'de ve 600 MW. A'dan B'ye hat limiti 400 MW. Kayıp yok, iki ünitenin de kapasitesi yeterli. LMP'ler ve congestion rent nedir?"
    choices:
      - "A $30, B $70, rant $16,000"
      - "A $70, B $70, rant $0"
      - "A $30, B $70, rant $8,000"
      - "A $30, B $30, rant $16,000"
    answer: 0
    why: "G1 hattın izin verdiği 400 MW'ı, G2 kalan 200 MW'ı üretir. İkisi de kısmi yüklü, yani iki baranın da marjinal ünitesi var. LMP_A = 30, LMP_B = 70, gölge fiyat 40. Yük 600 × 70 = $42,000 öder, üreticiler 400 × 30 + 200 × 70 = $26,000 alır. Fark $16,000, yani 40 × 400. $8,000 şıkkı farkı akışla değil, G2'nin 200 MW'ıyla çarpar."
  - q: "İki baralı örnekte LMP_A = $25, LMP_B = $60. Referansı A'dan, ağırlıkları A %25 ve B %75 olan yük dağılımına taşıyorsun. Enerji bileşeni ve B'nin tıkanıklık bileşeni ne olur?"
    choices:
      - "Enerji $25, B'nin MCC'si +$35, referans LMP'yi değiştirmez ve bileşeni de değiştirmez"
      - "Enerji $51.25, B'nin MCC'si +$8.75, LMP_B yine $60"
      - "Enerji $42.50, B'nin MCC'si +$17.50, LMP_B yine $60"
      - "Enerji $51.25, B'nin MCC'si +$8.75, LMP_B $51.25 olur"
    answer: 1
    why: "Enerji bileşeni referansın ağırlıklı fiyatıdır: 0.25 × 25 + 0.75 × 60 = 51.25. B'nin bileşeni 60 − 51.25 = 8.75, A'nınki 25 − 51.25 = −26.25. LMP'ler değişmez. İki bara arasındaki fark da değişmez: 8.75 − (−26.25) = 35. Bu yüzden tek bir MCC sayısının kendi başına anlamı yoktur, anlam iki düğümün farkındadır."
  - q: "Örnekte hat limitini 500 MW'tan 600 MW'a çıkarıyorsun. Yük 800 MW, teklifler aynı. Ne olur?"
    choices:
      - "LMP farkı daralır, rant düşer, üretim maliyeti düşer"
      - "LMP'ler aynı kalır, rant $21,000'a çıkar, üretim maliyeti $27,000'a iner"
      - "LMP'ler aynı kalır, rant $17,500 kalır, üretim maliyeti $27,000'a iner"
      - "Hat artık dolu olmadığı için iki bara da $25 olur"
    answer: 1
    why: "Hat hâlâ dolu, çünkü G1 B'nin 800 MW'ının tamamını taşımak ister. G1 600, G2 200 MW üretir. İki baranın marjinal ünitesi aynı kaldığı için fiyatlar 25 ve 60, gölge fiyat 35 kalır. Rant 35 × 600 = $21,000 olur, yani arttı. Üretim maliyeti 600 × 25 + 200 × 60 = $27,000 oldu, yani düştü. Hatsız duruma göre fazladan maliyet $10,500'den $7,000'e iner. Rant ile tıkanıklığın gerçek maliyeti ters yöne gidebilir."
  - q: "Aynı örneği düşünce deneyi olarak tek fiyatla temizliyorsun. Fiyat $25, G1 800 MW satar. Operatör 300 MW'ı G1'den G2'ye kaydırır. G2'nin yukarı teklifi $60. G1'in aşağı teklifi $25 değil, $20. Redispatch maliyeti ne olur, neden?"
    choices:
      - "$10,500, çünkü maliyet yalnız ünitelerin gerçek üretim maliyetine bağlıdır"
      - "$18,000, çünkü yalnız yukarı yönlü ödeme sayılır"
      - "$12,000, çünkü 300 × (60 − 20) ödenir ve G1 üretmediği 300 MW'tan $1,500 kazanır"
      - "$12,000, çünkü fiyat $60 olur ve G1 de bu fiyattan geri öder"
    answer: 2
    why: "Maliyet 300 × 60 − 300 × 20 = $12,000 olur. G1, sattığı 300 MW'ı $25 alıp $20 geri ödediği için MWh başına $5 kazanır, toplam $1,500. Fiziksel üretim maliyeti $30,500'de kalır, yani bu para hiçbir fiziksel maliyeti karşılamaz. Düğümsel modelde bu kapı yoktur, çünkü G1 baştan 500 MW'ı $25'ten satar."
  - q: "Örnekte tek değişiklik şu: G1'in kapasitesi 1,000 MW değil, 450 MW. Limit 500 MW, yük 800 MW. Fiyatlar ve rant ne olur?"
    choices:
      - "A $25, B $60, rant $15,750, çünkü G1 kendi teklifini alır"
      - "A $25, B $60, rant $17,500, çünkü limit değişmedi"
      - "A $25, B $25, rant $0, çünkü G1 hâlâ en ucuz ünitedir"
      - "A $60, B $60, rant $0, çünkü hat dolmaz ve G1 kapasitesine dayanır"
    answer: 3
    why: "Akış 450 MW, limit 500 MW. Hat bağlamaz, gölge fiyat 0'dır ve iki bara aynı fiyatı görür. G1 tam kapasitede, yani marjinal değildir. Bir sonraki MW her iki barada da G2'den gelir, fiyat $60 olur. G1 teklifinin üstünde 450 × 35 = $15,750 marj kazanır, ama bu rant değildir. Üreticilerin aldığı $48,000, yükün ödediğine eşittir. Fiyat ayrışması için ucuz ünitenin sınırı değil, hattın sınırı gerekir."
---

LMP (locational marginal price), şebekedeki belirli bir noktada 1 MW daha yük karşılamanın maliyetidir. ABD'nin organize piyasaları (PJM, MISO, SPP, NYISO, ISO-NE, ERCOT, CAISO) elektriği tek bir fiyatla değil, her düğüm için ayrı fiyatla temizler. Sebep fiziktir. Hat dolunca ucuz üretim yükün olduğu yere ulaşamaz, aynı saatte aynı elektrik iki farklı yerde iki farklı değer taşır. PJM'in piyasa izleyicisine göre PJM'de tıkanıklık maliyeti 2025'te \$3.17 milyardı, 2026'nın yalnız ilk dokuz ayında \$4.91 milyar oldu. Bu derste düğümsel fiyatı en küçük şebekede, iki bara ve tek hatla, elle ve solver ile kuruyoruz.

## Nasıl çalışır

Organize piyasayı bir RTO ya da ISO işletir (regional transmission organization, independent system operator). Bu kurum hem piyasayı temizler hem sistemi işletir. Düğüm (node, bus) şebekede bir elektrik noktasıdır. Bu derste bara ve düğüm aynı anlamda.

Temizleme dört adımdır:

1. Model bütün teklifleri (offer), her düğümün yükünü ve hat limitlerini birlikte alır. Toplam üretim maliyetini en aza indirir. PJM day-ahead piyasasını böyle kurar, enerji ile rezervi birlikte temizler (Manual 11, PDF s. 23).
2. En ucuz üretim hat limitine kadar akar.
3. Hat dolunca hattın arkasındaki düğüm ucuz üretime ulaşamaz. Bu duruma binding constraint, yani bağlayan kısıt denir. Bir sonraki MW orada yerel üniteden gelir. Artık iki marjinal ünite, dolayısıyla iki fiyat vardır.
4. İki fiyatın farkı kısıtın gölge fiyatıdır (shadow price). Limit 1 MW artsa toplam maliyetin ne kadar düşeceğini söyler.

Fiyat ayrışınca para da ayrışır. Yük pahalı düğümde öder, üretici ucuz düğümde alır. Aradaki fark RTO'da kalır. Buna congestion rent (tıkanıklık rantı) denir. Bu para FTR adlı finansal hakları fonlar. FTR (financial transmission right), iki düğüm arasındaki fiyat farkını ödeyen bir sözleşmedir. PJM tasarımında amacı yükün ödediği tıkanıklığı dengelemektir (PJM IMM 2025, §13, s. 2). ERCOT'ta aynı aracın adı CRR'dir.

Peki limit nereden gelir? Örnekteki sabit sayı gerçek hayatta katmanlıdır. PJM hatları normal rating içinde tutar. Tek bir arızadan sonra kalan tesislerin de emergency rating içinde kalmasını sağlar. Bunu arıza olmadan önce, redispatch dahil araçlarla yapar (Manual 03). Yani bağlayan kısıt çoğu zaman bir hattın bugünkü akışı değil, başka bir hat düşerse oluşacak akıştır. AP South gibi reaktif transfer arayüzleri de ayrı bir kısıt sınıfıdır (Manual 11). IROL (Interconnection Reliability Operating Limit) ise aşılırsa kararsızlık, kontrolsüz ayrılma ya da kaskad riski doğuran limittir ve en çok 30 dakika aşılabilir (NERC, 2026).

Düğüm sayısı büyüktür. PJM'in Bus Model dosyası 16 Eylül 2026 itibarıyla 14,098 düğüm listeler. MISO 2026-11-01 için 2,628 CPNode'un saatlik fiyatını yayımladı. ISO-NE'nin aynı güne ait day-ahead dosyasında 1,207 lokasyon vardır.

## Hesap

::: formul
$$LMP_{n,t}=\lambda_t+MCC_{n,t}+MLC_{n,t}$$

$$MCC_{n,t}=-\sum_{k}S_{n,k}\,\mu_{k,t}$$

İki bara, tek hat için temizleme problemi:

$$\min_{g_A,\,g_B}\ c_A\,g_A+c_B\,g_B$$

$$g_A+g_B=d_A+d_B\ \ [\lambda],\qquad g_A-d_A\le\bar F\ \ [\mu\ge 0],\qquad 0\le g_i\le\bar g_i$$

Lagrangian, kapasite sınırları dışında:

$$\mathcal{L}=c_Ag_A+c_Bg_B+\lambda\,(d_A+d_B-g_A-g_B)+\mu\,(g_A-d_A-\bar F)$$

LMP, en düşük maliyetin yüke göre türevidir:

$$LMP_A=\frac{\partial C^{*}}{\partial d_A}=\lambda-\mu,\qquad LMP_B=\frac{\partial C^{*}}{\partial d_B}=\lambda$$

Kısmi yüklü ünite için türev sıfırdır:

$$c_A-\lambda+\mu=0,\qquad c_B-\lambda=0\quad\Rightarrow\quad\lambda=c_B,\quad\mu=c_B-c_A$$

Referansı $r$ barasından $w$ ağırlıklı bir yük dağılımına taşımak:

$$S^{(w)}_{i,k}=S^{(r)}_{i,k}-\sum_j w_j S^{(r)}_{j,k},\qquad\lambda^{(w)}=\sum_j w_j\,LMP_j$$

Tıkanıklık rantı:

$$R=\sum_{i}LMP_i\,(d_i-g_i)=\sum_{k}\mu_k\,F_k$$
:::

| Terim | Anlamı | Birim | Tanımlandığı yer |
|---|---|---|---|
| $LMP_{n,t}$ | $n$ düğümünde $t$ aralığının fiyatı | \$/MWh | PJM M11 PDF s. 22; MISO BPM-002 §5.1.1 denklem 5-1; NYISO MST §17.1.1; SPP §4.5.3.1 |
| $\lambda_t$ | Enerji bileşeni. Her düğümde aynı, referansta ölçülür | \$/MWh | MISO'da $MEC_r$, denklem 5-2 ve 5-9. PJM'de system energy price. Rezerv kıtlığında ceza faktörünün bir bölümünü taşıyabilir (M11 PDF s. 22) |
| $MCC_{n,t}$ | Tıkanıklık bileşeni (marginal congestion component) | \$/MWh | MISO denklem 5-7, 5-10; SPP §4.5.3.1. MISO'da rezerv tedarik terimleri de içerir |
| $MLC_{n,t}$ | Marjinal kayıp bileşeni. Bu derste 0 kabul edildi | \$/MWh | Aynı bölümler, ayrıntısı `marjinal-kayip` dersinde |
| $S_{n,k}$ | Shift factor. $n$'ye 1 MW basıp referanstan çekince $k$ kısıtından geçen MW | MW/MW | NYISO'da $GF_{ik}$, MISO ve SPP'de $Sens_{ik}$ |
| $\mu_{k,t}$ | $k$ kısıtının gölge fiyatı | \$/MWh | NYISO $\mu_k$, SPP $SP_k$ |
| $w_j$ | Referans ağırlığı, toplamı 1 | birimsiz | MISO'da yük payı, denklem 5-9 |
| $c_i$ | Ünitenin enerji teklifi | \$/MWh | Teklif verisi |
| $g_i$, $\bar g_i$ | Üretim ve üst sınırı | MW | Model değişkeni |
| $d_i$ | Baradaki yük | MW | Girdi |
| $F_k$, $\bar F$ | Kısıttaki akış ve limit | MW | Girdi |
| $C^{*}$ | Optimum toplam maliyet | \$/h | Model çıktısı |
| $R$ | Congestion rent | \$/h | Tanım: "load pays more for energy than generation is paid to produce that energy", PJM IMM 2025, Section 11 |

$S$ değerini iki bara için açıkça yazalım. Hat A'dan B'ye. Referans B ise A'ya basılan 1 MW hattın tamamından geçer, $S_A=1$ ve $S_B=0$ olur. Formül şunu verir: $LMP_B=\lambda$ ve $LMP_A=\lambda-\mu$. Lagrangian'ın verdiği sonuçla aynıdır.

İki durum vardır:

- **Hat boş:** $\mu=0$, $LMP_A=LMP_B=\lambda$. Fark yoktur.
- **Hat dolu, iki barada da kısmi yüklü ünite var:** $LMP_A=c_A$, $LMP_B=c_B$, $\mu=c_B-c_A$.

İkinci durum genel kuralın en küçük hâlidir. $N$ bağlayan kısıt için $N+1$ marjinal kaynak gerekir, PJM de çözücüsü için aynı sayımı kullanır (M11 §2.5.3.2). Bir kısıt, iki marjinal ünite: bu iki denklem $\lambda$ ve $\mu$ değerini verir. Üç baralı şebekede $S$ kesirli olur. O durum `lmp-bilesenleri` dersindedir.

$\mu$ sınırsız değildir. Akış kontrol edilemezse kısıt ihlal edilir ve ceza faktörü (penalty factor) $\mu$'nün değeri olur. Piyasalar burada ayrılır. Tablo 2026-12-28 durumunu verir:

| Piyasa | Kural | Kaynak |
|---|---|---|
| PJM | Varsayılan day-ahead dispatch run'da \$30,000/MWh, day-ahead pricing run'da ve gerçek zamanda \$2,000/MWh | M11 Rev. 138, §2.17, PDF s. 81 |
| NYISO | Çoğu kısıt için altı basamaklı Transmission Shortage Cost: \$200, \$350, \$600, \$1,500, \$2,500, \$4,000. Belirlenmiş, çıkışı kısıtlı tesislerde iki basamak var: \$100 ve \$250 | MST §17.1.4 |
| MISO | Marginal Value Limit taşıyan Transmission Constraint Demand Curve | BPM-002 §8.2.6.1 |
| ERCOT | 2025'te kısıt türüne göre shadow price cap: base-case kısıtta \$5,251/MW, 345 kV'ta \$4,500, 138 kV'ta \$3,500, 69 kV'ta \$2,800 | ERCOT 2025 State of the Market, PDF s. 84 |

Bu parametre tartışmalıdır. PJM'in piyasa izleyicisi \$30,000 ile \$2,000 ayrımının dispatch run ile pricing run arasında tutarsızlık yarattığını söylüyor (Q3 2026, §3, PDF s. 57). Aynı izleyiciye göre düşürülen control limit'ler ceza faktörlerini gereksiz yere tetikliyor. Ceza faktörlerinin 2026'nın ilk dokuz ayındaki katkısını \$9.0 milyar olarak veriyor (Q3 2026, §1, PDF s. 36). Bu tek bir tarafın tahminidir. PJM'in karşı savunması bu dersin kaynaklarında yok.

**Piyasalar LMP'yi nasıl ayırıyor:**

| Piyasa | Kimlik | Referans | Tıkanıklık işareti |
|---|---|---|---|
| PJM | `total_lmp = system_energy_price + congestion_price + marginal_loss_price` | Yük ağırlıklı, sabit bir yer değil | Bileşen eklenir |
| MISO | LMP = MEC + MCC + MLC | Sabit piyasa yükü dağılımı. Day-ahead ağırlığı fixed demand bid, gerçek zaman ağırlığı kısa vadeli tahmin | Bileşen eklenir |
| SPP | LMP = MEC + MLC + MCC | Dağıtılmış yük barası, MEC Balancing Authority alanına göre | Bileşen eklenir |
| NYISO | $\gamma_i=\lambda_R+\gamma_{Li}+\gamma_{Ci}$ | Sabit bara: Marcy 345 kV | **Yayımlanan işaret ters:** LBMP = enerji + kayıp − yayımlanan tıkanıklık (NYISO LBMP sunumu, s. 8, 32) |
| ISO-NE | LMP = Energy + Congestion + Marginal Loss | Bütün düğüm fiyatlarının yük ağırlıklı ortalaması, sabit bir yer değil. Enerji bileşeni saat başına tek sayıdır | Bileşen eklenir |
| ERCOT | `LMPs by Resource Nodes` yalnız LMP verir | Doğrulanmadı: ERCOT protokolleri açılmadı | Bu raporda bileşen yok |
| CAISO | LMP = MCE + MCC + MCL + MGHG (ikincil kaynak) | Doğrulanmadı: CAISO tarifesi açılmadı | Doğrulanmadı |

PJM'in shift factor'lü denklemi ne Manual 11'de ne Operating Agreement'ta açıkça yazılıdır. PJM bileşenleri sözle tanımlar (OA Schedule 1, §2.5(c)). Denklem biçimi MISO, NYISO ve SPP metinlerinde açıktır. MISO kimliği iki piyasada farklı sırayla hesaplar. Day-ahead'de LMP gölge fiyattır ve MCC artıktır (denklem 5-10). Gerçek zamanda MEC gölge fiyattır ve LMP toplamdır (denklem 5-11). Yayımlanan sayılar aynı kimliği sağlar.

"Neden düğümsel" sorusunu sınamak için bir karşı kurgu gerekiyor. Şebekeyi fiyatın dışında bırakan bir tasarım düşün. Önce tek fiyat bulunur, sonra operatör aşımı kaydırarak (redispatch) temizler. $a$ barasından $b$ barasına kaydırılan $x$ MW, $\Delta F$ kadarlık aşımı siler:

::: formul
$$x=\frac{\Delta F}{S_{a,k}-S_{b,k}},\qquad \text{Redispatch maliyeti}=x\,\bigl(O^{up}_b-O^{dn}_a\bigr)$$
:::

| Terim | Anlamı | Birim | Tanımlandığı yer |
|---|---|---|---|
| $x$ | Kaydırılan üretim | MW | Bu dersin düşünce deneyi, tarife terimi değil |
| $\Delta F$ | Limit aşımı | MW | Aynı |
| $O^{up}_b$ | $b$ barasındaki ünitenin yukarı teklifi | \$/MWh | Aynı |
| $O^{dn}_a$ | $a$ barasındaki ünitenin aşağı teklifi, yani üretmediği MWh için geri ödediği fiyat | \$/MWh | Aynı |

## Örnek

::: ornek
**Bu sayılar örnektir, piyasa verisi değildir.** Kurallar kaynaklıdır. Fiyatlar scipy ile HiGHS'ın verdiği dual değerlerdir, elle yazılmadı. Örnek tek aralıklıdır, rezerv ve kayıp içermez.

| Girdi | Değer |
|---|---|
| G1, A barasında | \$25/MWh, 1,000 MW (kapasite varsayım) |
| G2, B barasında | \$60/MWh, 1,000 MW (kapasite varsayım) |
| Yük | 800 MW, tamamı B'de |
| A'dan B'ye hat limiti | 500 MW |
| Kayıp | Yok |

**Adım 1. Şebekeyi yok say.** G1 800 MW üretir, G2 hiç üretmez. Fiyat iki barada da \$25. Yük 800 × 25 = \$20,000 öder, üretici \$20,000 alır. Rant 0.

**Adım 2. Hattı kontrol et.** Akış 800 MW, limit 500 MW. Aşım $\Delta F$ = 300 MW. Bu dağıtım fiziksel olarak mümkün değil.

**Adım 3. Limitle çöz.** Solver sonucu:

| Çıktı | Değer |
|---|---|
| G1 | 500 MW |
| G2 | 300 MW |
| Hat akışı | 500 MW |
| $\mu$ | \$35/MWh |
| $LMP_A$ | \$25/MWh |
| $LMP_B$ | \$60/MWh |

**Adım 4. Fiyatları sına.** Bir dual, küçük bir değişikliğin maliyetidir. Problemi üç kez daha çözdüm:

| Değişiklik | Toplam maliyet farkı | Hangi sayı |
|---|---|---|
| B'de yük +1 MW | +\$60 | $LMP_B$ |
| A'da yük +1 MW | +\$25 | $LMP_A$ |
| Hat limiti +1 MW | −\$35 | $-\mu$ |

**Adım 5. Parayı say.**

| Kalem | Hesap | \$ |
|---|---|--:|
| Yük öder | 800 × 60 | 48,000 |
| G1 alır | 500 × 25 | 12,500 |
| G2 alır | 300 × 60 | 18,000 |
| Üreticiler toplam | 12,500 + 18,000 | 30,500 |
| Congestion rent, fark | 48,000 − 30,500 | 17,500 |
| Congestion rent, $\mu F$ | 35 × 500 | 17,500 |
| Rant, $\sum LMP_i(d_i-g_i)$ | 25 × (0 − 500) + 60 × (800 − 300) | 17,500 |

Üç yol aynı sonucu verir. 500 MW'lık A'dan B'ye FTR 500 × 35 = \$17,500 öder. Bu FTR yükün elindeyse net maliyeti 48,000 − 17,500 = \$30,500 olur. Bu sayı üretim maliyetine eşittir.

Rant yükün yerine değil, akışa bağlıdır. Aynı 800 MW'ı A'da 200, B'de 600 olarak böl. Solver G1'e 700, G2'ye 100 MW verir, fiyatlar değişmez. Yük \$41,000 öder, üreticiler \$23,500 alır, rant yine \$17,500'dür, yani 35 × 500.

**Adım 6. Bileşenlere ayır.** LMP'ler sabit kalır, ayrım referansa bağlıdır. Bu tabloyu referans değiştirme formülü verdi:

| Referans ağırlığı (A, B) | $S_A$ | $S_B$ | $\lambda$ | $MCC_A$ | $MCC_B$ | $LMP_A$ | $LMP_B$ | $MCC_B-MCC_A$ |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| (1, 0) | 0 | −1 | 25.00 | 0.00 | +35.00 | 25 | 60 | 35 |
| (0, 1) | 1 | 0 | 60.00 | −35.00 | 0.00 | 25 | 60 | 35 |
| (0.5, 0.5) | 0.5 | −0.5 | 42.50 | −17.50 | +17.50 | 25 | 60 | 35 |
| (0.25, 0.75) | 0.75 | −0.25 | 51.25 | −26.25 | +8.75 | 25 | 60 | 35 |

**Adım 7. Aynı dağıtıma tek fiyatla ulaş.** Bu adım bir düşünce deneyidir, bir piyasanın kuralı değildir. Fiyat \$25, G1 800 MW satar. Operatör aşımı kaydırır: $x$ = 300 / (1 − 0) = 300 MW. G2'ye yukarı teklifi \$60 ödenir, G1 de üretmediği MWh için aşağı teklifini geri öder. Aşağı teklif sadelik için \$25 alındı.

| Kalem, \$ | Tek fiyat + redispatch | Düğümsel |
|---|--:|--:|
| Üretim | G1 500, G2 300 | G1 500, G2 300 |
| Üretim maliyeti | 30,500 | 30,500 |
| G1 net geliri | 800 × 25 − 300 × 25 = 12,500 | 500 × 25 = 12,500 |
| G2 net geliri | 300 × 60 = 18,000 | 300 × 60 = 18,000 |
| Enerji faturası | 800 × 25 = 20,000 | 800 × 60 = 48,000 |
| Redispatch maliyeti | 300 × 35 = 10,500 | 0 |
| Congestion rent | 0 | 17,500 |
| Yükün neti | 30,500 | 30,500 |

Son satır iki varsayıma dayanır. Soldaki sütunda redispatch maliyetinin tamamı yüke yansır. Sağdaki sütunda rantın tamamı FTR ile yüke döner.

Fizik ve toplam maliyet aynı. Değişen fiyat sinyalidir. Düğümsel modelde B'deki herkes \$60 görür, yani 1 MW daha yükün gerçek maliyetini görür (Adım 4). Tek fiyatlı ekranda aynı saatte \$25 görür, oysa B'deki bir sonraki MW \$25'e üretilemez. Düğümsel fiyatın kazancı budur: şebeke, sonradan yapılan bir düzeltme değil, fiyatın içindedir.

**Adım 8. Fiyatın sıçradığı yer.** Teklifleri ve limiti sabit tut, B'deki yükü değiştir:

| Yük, MW | G1 | G2 | $LMP_A$ | $LMP_B$ | $\mu$ |
|--:|--:|--:|--:|--:|--:|
| 300 | 300 | 0 | 25 | 25 | 0 |
| 499 | 499 | 0 | 25 | 25 | 0 |
| 501 | 500 | 1 | 25 | 60 | 35 |
| 800 | 500 | 300 | 25 | 60 | 35 |

Yük 2 MW artınca fiyat \$35 sıçrar. Tam 500 MW'ta dual tek değildir. Maliyet soldan \$25, sağdan \$60 eğimle değişir, bu aralıktaki her değer geçerlidir. Solver \$60 raporladı.

**Ek: ceza faktörü.** G2'nin kapasitesi yalnız 200 MW olsun, ceza \$2,000/MWh. B'de en çok 200 MW üretilir, kalan 600 MW hattan gelmek zorundadır. Hat 100 MW aşılır. $\mu$ = \$2,000, $LMP_A$ = \$25, $LMP_B$ = \$2,025. Ceza \$30,000 olsaydı $LMP_B$ = \$30,025 çıkardı. Bu fiyatları hiçbir teklif koymadı, parametre koydu.
:::

::: dikkat
**Rant, tıkanıklığın maliyeti değildir.** Örnekte iki farklı sayı var. Limit yüzünden artan üretim maliyeti 30,500 − 20,000 = \$10,500, yani 35 × 300. Rant ise \$17,500, yani 35 × 500. Limit 600 MW'a çıksa maliyet farkı \$7,000'e iner, rant \$21,000'e çıkar. Yayımlanan "congestion" dolar rakamlarını okurken hangisinin kastedildiğine bak.

**FTR yükün parasını kendiliğinden geri getirmez.** Adım 5 ve 7'deki \$30,500 eşitliği, FTR'lerin tamamı yükteyse geçerlidir. PJM'de ARR ve self-scheduled FTR'ler tıkanıklığın 2025/26 planlama döneminde %55.7'sini, 2026/27'nin ilk dört ayında %72.8'ini dengeledi. ARR (auction revenue right), FTR ihalesinin gelirini yük tarafına taşıyan haktır. İzleyicinin 2025 raporuna göre PJM FTR'lerinin %89.1'i finansal katılımcıların elindedir (PJM IMM, Q2 2026 §1 PDF s. 84; Q3 2026 §1 PDF s. 83; 2025 §13 PDF s. 5). PJM'in izleyicisi bu oranı yetersiz buluyor.

**Aşağı teklif, üretim maliyeti değildir.** Adım 7'de G1'in aşağı teklifini \$25 aldık. \$20 olsaydı redispatch maliyeti 300 × (60 − 20) = \$12,000 olurdu. Fiziksel maliyet \$30,500'de kalır. Aradaki \$1,500 G1'in cebine girer, yükün neti \$32,000 olur. Fiyatın dışındaki düzeltme, üreticiye fiyatın içinde olmayan bir marj açar.

**Enerji bileşeni "ABD'nin tek fiyatı" değildir.** $\lambda$ referansa bağlıdır, Adım 6'da 25 ile 60 arasında dört değer aldı. Tek bir MCC'nin de kendi başına anlamı yoktur. PJM'in piyasa izleyicisi bileşenlere "artificial deconstruction" der. Anlam iki düğümün farkındadır.

**Ucuz ünite dolunca fiyat ayrışmaz.** G1'in kapasitesi 450 MW olsa akış 450 MW kalır, hat bağlamaz. İki bara da \$60 olur, rant 0'dır. G1 yine de 450 × 35 = \$15,750 marj kazanır. Bu marj ile rant farklı şeylerdir.
:::

## Veride nerede görürsün

::: veri
| Sistem | Rapor veya feed | Alanlar |
|---|---|---|
| PJM Data Miner 2 | `da_hrl_lmps`, her `pnode_id` için | `total_lmp_da`, `system_energy_price_da`, `congestion_price_da`, `marginal_loss_price_da` |
| PJM Data Miner 2 | `da_marginal_value`, `da_transconstraints` | Kısıt tarafı. Alan adları okunmadı |
| ISO-NE | `WW_DALMP_ISO_YYYYMMDD.csv` | `Locational Marginal Price`, `Energy Component`, `Congestion Component`, `Marginal Loss Component` |
| MISO | `YYYYMMDD_da_expost_lmp.csv` | `Value` sütunu `LMP`, `MCC`, `MLC`. MEC satırı yok: LMP − MCC − MLC |
| MISO | `YYYYMMDD_da_bc.xls` | Day-ahead bağlayan kısıtlar |
| SPP | `DA-LMP-SL-*.csv` | `LMP`, `MLC`, `MCC`, `MEC` |
| NYISO | `damlbmp` | `LBMP ($/MWHr)`, `Marginal Cost Losses ($/MWHr)`, `Marginal Cost Congestion ($/MWHr)` |
| ERCOT | `NP4-183-CD` DAM saatlik LMP, `NP6-86-CD` SCED gölge fiyatı | `LMP`, `shadowPrice`, `constraintName` |
| CAISO | OASIS `PRC_LMP` | `MCE`, `MCC`, `MCL`, `MGHG` |

**Kaynak notu:** PJM, SPP, NYISO ve CAISO alan adları gridstatus kodundan geliyor, ikincildir. NYISO'nun ters congestion işareti, EIA'in bölge fiyatı kopyasında sınandı. Day-ahead'de congestion, Ocak 2024 ile Haziran 2025 arasında 9,312 saatte bölgeler arasında en az 5 cent ayrıldı ve hepsinde yalnız ters işaret her bölgeye aynı enerji fiyatını verdi. 2025'in 37,327 beş dakikalık gerçek zaman aralığında da sonuç aynıdır. PJM API'si anahtar istediği için çağrılmadı. 2026-11-01 tarihli ISO-NE ve MISO dosyaları 2026-12-28'de yeniden okundu. ERCOT alanları kendi API şemasından.

**Gerçek bir okuma, MISO day-ahead, 2026-11-01, HE1 (saat sonu 1):**

| Hub | LMP | MCC | MLC | Türetilen MEC |
|---|--:|--:|--:|--:|
| INDIANA.HUB | 33.41 | 4.72 | 1.51 | 27.18 |
| ILLINOIS.HUB | 28.77 | 1.70 | −0.11 | 27.18 |
| MINN.HUB | 19.65 | −5.70 | −1.83 | 27.18 |
| ARKANSAS.HUB | 14.85 | −11.53 | −0.80 | 27.18 |

MEC, 2,628 düğümün hepsinde 27.18 çıktı. Yani örnekteki $\lambda$ gerçek dosyada da her düğümde aynıdır. Indiana eksi Arkansas 18.56'dır. Bunun 16.25'i tıkanıklık, 2.31'i kayıp farkıdır. Bu, Adım 6'daki son sütunun gerçek hâlidir, fark tek tek MCC değerlerinden daha anlamlıdır.

**İlk deneme:** Aynı saat için iki PJM düğümünün `total_lmp_da` farkını al. `congestion_price_da` farkıyla karşılaştır. Kalan fark kayıp bileşenidir.
:::
