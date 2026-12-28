---
id: rpm-talep-egrisi
track: kapasite
title: "RPM talep eğrisi: gereksinim, Net CONE, VRR"
minutes: 30
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: [vrr-egrisi]
sources:
  - title: "PJM OATT Attachment DD, §5.10 sayfa damgası Effective Date 10/31/2026, Docket ER26-3661-000"
    url: "https://www.pjm.com/pjmfiles/directory/merged-tariffs/oatt.pdf"
    section: "§5.10(a), §5.10(a)(i) eğri, (ii) LDA, (iv) CONE, (v) ve (v-1) E&AS; tanımlar: Reference Resource, Variable Resource Requirement Curve, Updated VRR Curve"
  - title: "PJM Manual 18 Rev. 63, yürürlük 2026-09-24"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf"
    section: "§2.4.1, §2.4.2, §3.3.1 ila §3.3.3, §3.4, §3.4.1"
  - title: "PJM Manual 20A Rev. 3, yürürlük 2026-06-24"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m20a.pdf"
    section: "§2.9 ila §2.11"
  - title: "PJM 2026 ELCC/Reserve Requirement Study, 2026-10-30"
    url: "https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/2026-pjm-elcc-rrs.pdf"
    section: "Denklem 1 ila 3, IRM Subprocess, CBOT"
  - title: "PJM 2029/30 BRA Planning Parameters çalışma kitabı, revizyon 2026-10-27"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction.xlsx"
    section: "Sayfalar Planning Parameters ve Net CONE"
  - title: "PJM 2029/30 RPM BRA Planning Period Parameters raporu, 2026-09-03"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction-report.pdf"
    section: "PJM RTO Region Reliability Requirement, Locational Deliverability Areas"
  - title: "PJM 2029/30 ELCC Class Ratings"
    url: "https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/29-30-bra-elcc-class-ratings.pdf"
    section: "Gas CT Dual Fuel satırı"
  - title: "PJM 2028/29 BRA Planning Parameters çalışma kitabı"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-planning-period-parameters-for-base-residual-auction.xlsx"
    section: "Sayfa Planning Parameters"
  - title: "PJM 2029/2030 Base Residual Auction Report, 2026-12-22"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-bra-results-report.pdf"
    section: "PDF sayfaları: Executive Summary (s. 6), tavan ve taban (s. 8), Tablo 2 (s. 9)"
  - title: "PJM 2029/2030 BRA results çalışma kitabı, 2026-12-22"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-bra-results.xlsx"
    section: "BRA Load Pricing Results: RTO Reliability Requirement"
  - title: "PJM 2028/29 BRA Report, 2026-07-14"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf"
    section: "Table 2, sonuç özeti, collar'sız simülasyon"
  - title: "PJM RPM Auction Schedule"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.xlsx"
    section: "Sayfa 29-30 BRA Post"
  - title: "FERC, 194 FERC ¶ 61,049, ER26-455, 2026-01-21"
    url: "https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/8578/20260121-er26-455-000.pdf"
    section: "VRR eğrisi (1.15 × CONE − 0.75 × EAS), CONE değerleri, 67. yüzdelik; yürürlük 2026-01-23"
  - title: "FERC, 197 FERC ¶ 61,019, ER26-3515, 2026-10-09"
    url: "https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9207/20261009-er26-3515-000.pdf"
    section: "IRAS ve New Large Load kararı"
  - title: "MISO BPM-011 Resource Adequacy r35, yürürlük 2026-10-01"
    url: "https://cdn.misoenergy.org/BPM-011%20Resource%20Adequacy110405.zip"
    section: "Appendix G"
  - title: "NYISO Market Services Tariff, sayfa damgası 11/30/2026, ER26-3893-000"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "§5.14.1.2, §5.14.1.2.1"
  - title: "Potomac Economics, 2025 NYISO State of the Market Report, 2026-05-19"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf"
    section: "Appendix VI"
  - title: "ISO-NE CAR-SA Seasonal Payment Rate memo, 2026-05-08"
    url: "https://www.iso-ne.com/static-assets/documents/100035/a07g_2026_05_12-14_mc-rc_carsa_seasonal_payment_rate_calculation_memo.pdf"
    section: "Denklem 1 ila 4"
  - title: "ISO-NE Capacity Auction Reforms proje sayfası, okuma 2026-12-28"
    url: "https://www.iso-ne.com/committees/key-projects/capacity-auction-reforms-key-project"
    section: "Background: CAR-SA başvurusu 2026 4. çeyrek bekleniyor"
  - title: "SPP Resource Adequacy Workbook Instruction Manual v11, 2025-12-05"
    url: "https://www.spp.org/documents/45078/resource_adequacy_workbook_instruction_manual.docx"
    section: "RAR ve Deficient tanımları"
  - title: "Potomac Economics, 2025 State of the Market Report for ERCOT, 2026-06"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf"
    section: "Energy-only tasarım"
quiz:
  - q: "2029/30 kuralıyla referans kaynağın puanı 0.76'dan 0.70'e düşseydi, ICAP tavanı $256.75/MW-day sabitken UCAP tavanı ne olurdu ve referans CT bir ICAP MW başına ne kazanırdı?"
    choices: ["$337.83 UCAP, $256.75 ICAP", "$366.79 UCAP, $256.75 ICAP", "$366.79 UCAP, $278.76 ICAP", "$179.72 UCAP, $125.81 ICAP"]
    answer: 1
    why: "Tavan ICAP cinsinden sabittir, UCAP'a puana bölünerek geçer: 256.75 / 0.70 = 366.79. CT bu fiyatı 0.70 UCAP için alır: 0.70 × 366.79 = 256.75. Başlık fiyat yükselir, referans CT'nin geliri değişmez. Puanı düşmeyen bir kaynak ise daha yüksek UCAP fiyatının tamamını alır. $179.72 bölmek yerine çarpmaktan gelir."
  - q: "Collar'sız bir 2029/30 eğrisinde nokta 1 fiyatı $500/MW-day UCAP olsun. Tam Reliability Requirement noktasında fiyat kaçtır?"
    choices: ["$500", "$400", "$250", "Net CONE, tanım gereği"]
    answer: 1
    why: "Gereksinim, 0.99 RR ile 1.015 RR arasındaki parçanın yüzde 40'ındadır: 0.01 / 0.025 = 0.4. Bu parçada fiyat P1'den P1/2'ye iner, yani fiyat 0.8 × P1 = 400 olur. Eğri Net CONE'dan geçmek zorunda değildir. 2029/30 RTO'da bu nokta 475.58'dir, Net CONE ise 344.46'dır."
  - q: "Bir bölgede CONE $700 ve E&AS $1,000/MW-day ICAP, referans puanı 0.80 olsun. 2029/30 kuralıyla nokta 1 fiyatı kaçtır?"
    choices: ["$68.75", "$140.00", "$175.00", "$0, çünkü Net CONE negatif"]
    answer: 2
    why: "İlk kol 1.15 × 700 − 0.75 × 1,000 = 55, ikinci kol 0.2 × 700 = 140. Büyük olan seçilir ve puana bölünür: 140 / 0.80 = 175. E&AS maliyeti aştığında eğrinin sıfıra inmesini bu ikinci kol engeller. $140 puana bölmeyi unutur, $68.75 ikinci kolu atlar."
  - q: "2029/30 çalışma kitabında RTO Reliability Requirement 158,712.4 MW, FRR yükümlülüğü 10,932.9 MW. Yayımlanan RTO eğrisi hangi miktar üzerine kurulur?"
    choices: ["158,712.4 MW, brüt gereksinim", "147,779.5 MW, FRR düşülmüş gereksinim", "169,645.3 MW, gereksinim artı FRR", "171,915.5 MW, zirve tahmini"]
    answer: 1
    why: "Manual 18 FRR yükümlülüğünü düşer: 158,712.4 − 10,932.9 = 147,779.5. Yayımlanan (a) noktası, 149,491.7 MW, bu sayıdan çıkar. Brüt gereksinim üzerine kurulsaydı (a) 160,551.3 MW'ta, yaklaşık 11,060 MW sağda olurdu ve RPM-only arz eğrisi olduğundan daha açıkta görünürdü. Yalnızca miktarlar kayar, fiyatlar aynı kalır."
  - q: "2029/30 EMAAC satırında Point (b) fiyatı $181.91, miktarı 31,923.8 MW. Bu nokta nedir?"
    choices: ["Eğrinin kırılma noktası (P2, 1.015 RR)", "Taban ile ikinci eğimli çizginin kesiştiği nokta", "EMAAC'ın Reliability Requirement'ı", "Tavanın bittiği nokta"]
    answer: 1
    why: "EMAAC'ta P2 = 379.92, tavan 337.83'ün üstündedir. Kırılma tavanın üstünde kalır ve kaybolur. Eğri tavandan doğrudan ikinci çizgiye iner, tabana 31,923.8 MW'ta değer. Bu yüzden PJM'in (b) etiketi burada tabanı, (c) etiketi Q3'ü gösterir, (d) boştur. Satırı kırılma sanmak fiyatı yanlış okutur."
---

**RPM** (Reliability Pricing Model), PJM'in kapasite piyasasıdır. Talep tarafını alıcılar değil, tarife kurar. PJM bir güvenilirlik hedefini MW'a, yeni bir santralin maliyetini fiyata çevirir. İkisini **VRR curve** (Variable Resource Requirement Curve, değişken kaynak gereksinimi eğrisi) denen tek eğride birleştirir. Kapasite fiyatı, arz ile bu eğrinin kesişiminden çıkar. Son üç ana müzayede eğrinin geçici tavanında temizlendi ve hedefin altında kaldı. En yeni **BRA** (Base Residual Auction, ana müzayede) 2029/30 içindi: \$337.83/MW-day UCAP fiyatı ve yaklaşık \$16.2 milyar değerle bitti, PJM sonucu 2026-12-22'de yayımladı. Burada UCAP kredilendirilmiş MW demektir. Toplam taahhüt hedefin 16,313.3 MW UCAP altında kaldı. 2028/29 BRA'sında fiyat \$325.00, değer yaklaşık \$16.4 milyar, açık 6,831.3 MW idi.

## Nasıl çalışır

Zincir yedi halkadır. Her halka bir sonrakinin girdisini üretir.

1. **Güvenilirlik hedefi.** PJM'in ölçütü **1-in-10**'dur. **LOLE** (Loss of Load Expectation, beklenen yük kaybı) yılda 0.1 günü geçmemelidir. Olasılıksal çalışma, verilen filonun bu ölçütle taşıyabileceği 50/50 zirveyi çözer. 50/50 zirve, aşılma olasılığı yüzde 50 olan zirvedir. Sonuç **IRM**'dir (Installed Reserve Margin, kurulu rezerv marjı).
2. **Birim değişimi.** **ICAP** kurulu MW'dır. **UCAP** (Unforced Capacity) kaynağın kredilendirilmiş MW'ıdır ve müzayede bununla yapılır. IRM kurulu güç cinsinden rezervdir. **FPR** (Forecast Pool Requirement) aynı rezervin UCAP karşılığıdır.
3. **Gereksinim.** Zirve tahmini × FPR, **Reliability Requirement**'ı verir. Bu sayıyı kimse doğrudan ödemez. Eğrinin yerini belirler. **FRR** (Fixed Resource Requirement) seçen yük sağlayıcılar kapasitesini müzayede dışında karşıladığı için, RPM'de alınacak miktardan düşülürler.
4. **Yerel gereksinim.** **LDA** (Locational Deliverability Area), iletim kısıtı olabilecek alt bölgedir. **CETO** (Capacity Emergency Transfer Objective) LDA'nın ithal etmesi gereken MW'dır. **CETL** (Capacity Emergency Transfer Limit) ithal edebileceği MW'dır. CETL < 1.15 × CETO ise veya LDA son üç BRA'dan birinde Locational Price Adder aldıysa ya da PJM'in ön analizi adder'ı olası buluyorsa, LDA kendi eğrisini alır. MAAC, EMAAC ve SWMAAC her zaman kendi eğrisini alır. PJM, güvenilirlik gerektirdiğinde başka bir LDA'yı da ekleyebilir.
5. **Maliyet çıpası.** **Reference Resource**, tek GE 7HA türbinli, çift yakıtlı bir **CT**'dir (combustion turbine, gaz türbini). **CONE** (Cost of New Entry) bu santralin levelized yıllık gelir ihtiyacıdır. **Net E&AS Revenue Offset** (Energy and Ancillary Services), santralin enerji ve yan hizmetlerden kazanacağı net gelirin simülasyonudur. **Net CONE** ikisinin farkıdır: kapasiteden gelmesi gereken para.
6. **Eğri.** Tarife üç nokta tanımlar. Fiyat, gereksinimin biraz altına kadar yüksek kalır. Düşüş gereksinimin hemen altında başlar ve iki eğimli çizgiyle gereksinimin üstünde sıfıra iner. OATT'nin tanımlar bölümü (Part I, §1) eğriyi "a series of maximum prices that can be cleared in a Base Residual Auction" olarak tanımlar: her miktar için ödenebilecek en yüksek fiyat. Attachment DD §5.10(a), temizlenen miktarın gereksinimi aşabileceğini açıkça kabul eder.
7. **Collar.** 2026/27'den 2029/30'a kadar tarife eğriyi yatay bir tavan ve tabanla keser. Tavan ve taban ICAP cinsinden sabittir: \$256.75 ve \$138.25/MW-day. UCAP fiyatı, referans kaynağın puanına bölünerek çıkar. Tarife 2030/31'den itibaren collar içermez. O yılın BRA penceresi 2027-05-12'de açılıyor. PJM'in 2026-12-22 tarihli raporu 2029/30'u mevcut kurallarla tavan ve tabanın son yılı sayar (s.8).

Arz tarafı, teklif tavanları ve takas bir sonraki dersin, RPM müzayedesinin konusudur. Burada yalnızca eğriyi kuruyoruz.

## Hesap

### 1. Reliability Requirement

::: formul
$$IRM=\left(\frac{ICAP_{portfolio}}{L^{solved}}-1\right)-CBOT$$

$$F_{pool}=\frac{\sum_r AUCAP_r}{\sum_r ICAP_r},\qquad FPR=(1+IRM)\times F_{pool}$$

$$RR_{RTO}=L^{fcst}\times FPR-\sum_{FRR}Oblig+Adj_{EE}-Adj_{PRD}$$

$$RR_{LDA}=UCAP^{int}_{LDA}+CETO_{LDA}-MinInt_{FRR}+Adj_{EE}-Adj_{PRD}$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $ICAP_{portfolio}$ | Varsayılan filonun kurulu gücü | MW | ELCC/RRS Denklem 1 ila 3 |
| $L^{solved}$ | Filonun 0.1 gün/yıl ile taşıdığı 50/50 zirve | MW | ELCC/RRS, IRM Subprocess |
| $CBOT$ | Capacity Benefit of Ties. Bağlantılardan beklenen katkı, idari olarak zirvenin %1.5'i | oran | ELCC/RRS |
| $AUCAP_r$ | $r$ kaynağının Accredited UCAP değeri | MW | Manual 20A §2.9 ila §2.11 |
| $F_{pool}$ | Pool-Wide Accredited UCAP Factor | oran | ELCC/RRS |
| $FPR$ | Rezervin UCAP karşılığı, 2025/26 BRA'sından beri bu formülle | oran | Parametre raporu |
| $L^{fcst}$ | 50/50 zirve tahmini | MW | Manual 18 §2.4.1 |
| $Oblig$ | FRR kuruluşlarının UCAP yükümlülüğü | MW UCAP | Manual 18 §2.4.1 |
| $Adj_{EE}$ | Enerji verimliliği eklemesi, 2025/26'ya kadar | MW | Manual 18 §2.4.5, §3.4.1 |
| $Adj_{PRD}$ | Price Responsive Demand indirimi | MW | Manual 18 §2.4.4 |
| $UCAP^{int}_{LDA}$ | LDA içindeki öngörülen kapasite | MW UCAP | Manual 18 §2.4.2 |
| $MinInt_{FRR}$ | LDA'daki FRR kuruluşları için asgari iç kaynak | MW UCAP | Manual 18 §2.4.2 |

### 2. CONE, E&AS ve Net CONE

::: formul
$$CONE_{a,y}=CONE_{a,y-1}\times(1+\Delta I_{a,y}),\qquad CONE_{5,y}=CONE_{5,y-1}\times(1+\Delta I_{5,y})\times ALF_y$$

$$\Delta I=0.15\,\Delta QCEW_{2371}+0.10\,\Delta PPI_{mat}+0.46\,\Delta PPI_{turb}+0.29\,\Delta GDPdefl$$

$$CONE_{RTO}=\frac15\sum_{a=1}^{5}CONE_a,\qquad EAS_{RTO}=P_{67}\{EAS_z\}$$

$$NetCONE^{ICAP}=\frac{CONE_{RTO}-EAS_{RTO}}{365},\qquad NetCONE^{UCAP}=\frac{NetCONE^{ICAP}}{R_{ref}}$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $a$ | Beş CONE Area. Alan 5 ComEd'dir | endeks | Manual 18 §3.3.1 |
| $\Delta I$ | 12 aylık bileşik maliyet endeksi değişimi. 2029/30 ağırlıkları eski 40/45/15 ağırlıklarının yerini aldı | oran | Manual 18 §3.3.1 |
| $QCEW_{2371}$ | BLS Quarterly Census of Employment and Wages, Utility System Construction (NAICS 2371). Eyalet alana göre değişir: NJ, MD, OH, PA, IL | endeks | Manual 18 §3.3.1 |
| $PPI_{mat}$, $PPI_{turb}$ | BLS inşaat malzemesi ve türbin üretici fiyat endeksleri | endeks | Manual 18 §3.3.1 |
| $GDPdefl$ | BEA GSYH deflatörü, 2017=100 | endeks | Manual 18 §3.3.1 |
| $ALF_y$ | ComEd için asset life factor: 2029/30'dan 2031/32'ye 1.025, 1.054, 1.088 | çarpan | Manual 18 §3.3.1 |
| $EAS_z$ | $z$ bölgesinin net enerji ve yan hizmet geliri. Forward fiyatlar, önceki üç takvim yılının şekilleriyle üç simülasyon. Çalışma kitabı bölge başına tek değer verir | \$/MW-yr ICAP | Manual 18 §3.3.2, OATT §5.10(a)(v), (v-1) |
| $P_{67}$ | 21 bölge üzerinde 67. yüzdelik, doğrusal aralama | \$/MW-yr ICAP | Manual 18 §3.3.3 |
| $R_{ref}$ | Reference Resource'un ELCC (Effective Load Carrying Capability) Class Rating değeri, 2029/30 için 0.76 | oran | ELCC Class Ratings |

LDA için, 2028/29'dan itibaren: çok bölgeli bir LDA'nın CONE'u bölgelerinin ortalamasıdır, E&AS'ı bölgelerinin 67. yüzdeliğidir. Bölge altı LDA bölgesinin değerini kullanır (OATT §5.10(a)(ii), Manual 18 §3.3.3). Bu yüzden her LDA'nın eğrisi farklı bir tepeye sahiptir.

### 3. VRR eğrisi ve collar, 2028/29 ve 2029/30

$CONE$ ve $EAS$ burada \$/MW-day ICAP'tır.

::: formul
$$P_1=\frac{\max(1.15\,CONE-0.75\,EAS,\;0.2\,CONE)}{R_{ref}},\qquad Q_1=0.99\,RR$$

$$P_2=0.5\,P_1,\qquad Q_2=1.015\,RR$$

$$P_3=0,\qquad Q_3=1.06\,RR$$

$$\overline P=\min\left(\frac{256.75}{R_{ref}},P_1\right),\qquad \underline P=\frac{138.25}{R_{ref}}$$

$$VRR(Q)=\begin{cases}\overline P & Q\le Q_a\\[4pt] P_1-\dfrac{P_1-P_2}{Q_2-Q_1}(Q-Q_1) & Q_a<Q\le Q_2\\[8pt] P_2\,\dfrac{Q_3-Q}{Q_3-Q_2} & Q_2<Q\le Q_c\\[8pt] \underline P & Q>Q_c\end{cases}$$

$$Q_a=Q_1+\frac{P_1-\overline P}{P_1-P_2}(Q_2-Q_1),\qquad Q_c=Q_2+\frac{P_2-\underline P}{P_2}(Q_3-Q_2)$$
:::

$Q_a$ ve $Q_c$ formülleri $\overline P>P_2>\underline P$ iken geçerlidir, yani kırılma tavanla taban arasındaysa. Tavan $P_2$'nin altındaysa kırılma kaybolur, tavan da ikinci çizgiye değer: $Q_a=Q_2+(P_2-\overline P)(Q_3-Q_2)/P_2$.

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $P_1$, $Q_1$ | Nokta 1. Kol 2, E&AS çok yüksek olduğunda eğriyi korur | \$/MW-day UCAP, MW UCAP | OATT §5.10(a)(i), Manual 18 §3.4 |
| $P_2$, $Q_2$ | Nokta 2, eğimin değiştiği kırılma | \$/MW-day UCAP, MW UCAP | Aynı |
| $P_3$, $Q_3$ | Nokta 3, fiyatın sıfıra ulaştığı miktar | \$/MW-day UCAP, MW UCAP | Aynı |
| $\overline P$ | Geçici tavan | \$/MW-day UCAP | Aynı |
| $\underline P$ | Geçici taban | \$/MW-day UCAP | Aynı |
| $Q_a$ | Tavanın eğimli çizgiye değdiği miktar | MW UCAP | Aynı, yayımlanan Point (a) |
| $Q_c$ | Tabanın eğimli çizgiye değdiği miktar | MW UCAP | Aynı, yayımlanan Point (c) |

Formülden iki sonuç çıkar. İkisi de cebirdir.

- Nokta 1'i Net CONE'a göre yazabilirsin: $P_1=(NetCONE^{ICAP}+0.15\,CONE+0.25\,EAS)/R_{ref}$. E&AS'taki her 1 dolar, Net CONE'u 1 dolar, tepeyi 0.75 dolar düşürür (ICAP tarafında).
- Tam gereksinimde fiyat her zaman $0.8\,P_1$'dir, çünkü $RR$, birinci parçanın yüzde 40'ındadır. Collar $0.8\,P_1>\overline P$ olduğunda gereksinim noktasında bağlayıcıdır.

PRD onaylıysa eğri, Nominal PRD × FPR kadar sola kayar. Bu kayma yalnızca PRD Reservation Price'ın üstündeki parçalar için geçerlidir (Manual 18 §3.4.1). 2029/30 için Nominated PRD Value sıfırdır. BRA sonrasındaki Incremental Auction'lar, gereksinim değişimini yansıtan **Updated VRR Curve** kullanır.

Kuralın şekli her birkaç yılda değişti. Eski bir rakamı yeni formülle yeniden üretemezsin.

| Teslim yılı | Nokta 1 | Nokta 2 | Nokta 3 | Collar |
|---|---|---|---|---|
| 2025/26 | max(CONE, 1.5 × Net CONE) / R, %98.9 | 0.75 × Net CONE / R, %101.6 | 0, %106.8 | Yok |
| 2026/27, 2027/28 | max(CONE, 1.75 × Net CONE) / R, %99 | 0.75 × Net CONE / R, %101.5 | 0, %104.5 | \$256.75 ve \$138.25 ICAP |
| 2028/29, 2029/30 | max(1.15 CONE − 0.75 EAS, 0.2 CONE) / R, %99 | 0.5 × P1, %101.5 | 0, %106 | \$256.75 ve \$138.25 ICAP, tavan en fazla P1 |
| 2030/31 ve sonrası | Aynı | Aynı | Aynı | Tarifede yok |

Kaynak: OATT §5.10(a)(i), sayfa damgası 2026-10-31. Yeni CONE değerleri, 1.15/0.75 şekli ve 67. yüzdelik kuralı ER26-455 dosyasından gelir, FERC 2026-01-21'de onayladı (194 FERC ¶ 61,049). Collar'ı 2028/29 ve 2029/30'a uzatan metin ER26-1556 ile geldi, yürürlük 2026-04-29.

### Diğer ABD piyasalarında talep eğrisi

Her piyasa aynı soruyu farklı çözer. PJM'in eğrisi idari bir şekildir, hesaplanmış bir güvenilirlik değeri değildir.

| Piyasa | Talep tarafı | Çıpa | Kaynak |
|---|---|---|---|
| MISO | RBDC (Reliability-Based Demand Curve): mevsim başına dışbükey eğri, $P_s(q)=SF\times MRI_s(q)/days_s$. MRI, Marginal Reliability Impact'tır | $SF=NetCONE/MRI@0.1\,LOLE$. Tavan mevsimde 1 × CONE, dört mevsimde 4 × CONE. İlk kullanım 2025 Planning Resource Auction | BPM-011 r35 Appendix G |
| NYISO | Bölge başına aylık tek doğru: $P=\min[P_{max},\max(0,P_{100}(Z-s)/(Z-1))]$. $s$ gereksinime oranı, $Z$ sıfır noktası | $P_{max}=1.5\times$ aylık peaker maliyeti. Mayıs 2025'ten beri referans 2 saatlik batarya | MST §5.14.1.2 ve §5.14.1.2.1, NYISO SOM Appendix VI |
| ISO-NE | Bugün MRI eğrisi, Net CONE'a ölçekli. CAR-SA reformu mevsimlik eğri öneriyor. ISO-NE'nin proje sayfası 2026-12-28'de FERC başvurusunu hâlâ 2026 4. çeyrekte bekliyordu, henüz kural değil | Forward Capacity Auction 18 Net CONE \$9.078/kW-month | CAR-SA memo, 2026-05-08 |
| SPP | Müzayede yok. Load Responsible Entity başına mevsimlik test: $RAR=NPD\times(1+PRM)$. NPD net zirve talebi, PRM planlama rezerv marjıdır | Eksik MW için deficiency ödemesi | Workbook manual v11 |
| ERCOT | Kapasite ürünü yok. Yatırım sinyali kıtlık fiyatlamasıdır | Yok | 2025 State of the Market |

## Örnek

::: ornek
**Gerçek veri, 2029/30 RTO.** Girdiler PJM'in 2026-10-27 tarihli revizyonlu çalışma kitabındandır (2026-11-04'te okundu). 7. adımdaki miktarlar temsilîdir. Müzayedenin 2026-12-22'de yayımlanan gerçek sonucu 10. adımın sonundadır. Hesap Python ile çalıştırıldı.

**Adım 1, IRM.** $ICAP_{portfolio}$ 203,004 MW, $L^{solved}$ 166,521 MW.
(203,004 / 166,521 − 1) − 0.015 = 0.219089 − 0.015 = 0.204089. Yayımlanan: %20.4.

**Adım 2, FPR ve gereksinim.** 1.204 × 0.7668 = 0.92323, yayımlanan 0.9232. Zirve tahmini 171,915.5 MW.
171,915.5 × 0.9232 = **158,712.4 MW UCAP**. Yayımlanan değerle aynı. Yuvarlanmamış FPR ile 158,717.1 çıkardı, yani PJM yuvarlanmış FPR kullanır. 10,932.9 MW FRR yükümlülüğü düşülünce **147,779.5 MW UCAP** kalır, yayımlanan `Reliability Requirement adjusted for FRR` değeri budur. RTO eğrisi bu sayıya oturur.

**Adım 3, CONE.** Her alan bir önceki yılın değeri çarpı endekstir.

| CONE Area | 2028/29, \$/MW-yr | Çarpan | 2029/30, \$/MW-yr |
|---|---:|---:|---:|
| 1 | 218,000 | 1.03045 | 224,637.9 |
| 2 | 222,000 | 1.02624 | 227,824.2 |
| 3 | 215,000 | 1.02994 | 221,437.3 |
| 4 | 216,000 | 1.03098 | 222,691.5 |
| 5 (ComEd) | 248,000 | 1.05808 × 1.025 | 268,963.6 |

Beşinin ortalaması **\$233,110.89/MW-yr ICAP**, yani 638.660/MW-day. Yayımlanan 233,110.892.

**Adım 4, E&AS.** 21 bölge değeri küçükten büyüğe dizilir. En düşük PSEG 46,132, en yüksek BGE 182,000. Sıra konumu 0.67 × 20 = 13.4, sıfırdan sayarak. 13. eleman ATSI 136,148.65, 14. eleman PENELEC 139,674.55.
136,148.65 + 0.4 × (139,674.55 − 136,148.65) = **\$137,559.01/MW-yr ICAP**, yani 376.874/MW-day. Yayımlanan aynı.

**Adım 5, Net CONE.** (233,110.89 − 137,559.01) / 365 = **\$261.786/MW-day ICAP**. 0.76'ya bölünce **\$344.46/MW-day UCAP**. Her ikisi de yayımlanan değerdir. E&AS, CONE'un %59.0'ını karşılar.

**Adım 6, eğri noktaları.**

- Kol 1: 1.15 × 638.660 − 0.75 × 376.874 = 734.459 − 282.656 = 451.803. Kol 2: 0.2 × 638.660 = 127.732. Kol 1 seçilir.
- $P_1$ = 451.803 / 0.76 = **\$594.48**, $Q_1$ = 0.99 × 147,779.5 = **146,301.7 MW**.
- $P_2$ = 0.5 × 594.478 = **\$297.24**, $Q_2$ = 1.015 × 147,779.5 = **149,996.2 MW**. Yayımlanan (b) noktası aynı.
- $P_3$ = 0, $Q_3$ = 1.06 × 147,779.5 = **156,646.3 MW**. Yayımlanan (d) noktası aynı.
- Tavan: 256.75 / 0.76 = **\$337.83**, taban: 138.25 / 0.76 = **\$181.91**.
- Eğimler: (594.478 − 297.239) / 3,694.5 = 0.08045 ve 297.239 / 6,650.1 = 0.04470 \$/MW-day/MW.
- $Q_a$ = 146,301.7 + (594.478 − 337.829) / 0.08045 = 146,301.7 + 3,190.0 = **149,491.7 MW**. Yayımlanan (a) noktası aynı.
- $Q_c$ = 149,996.2 + (297.239 − 181.908) / 0.04470 = 149,996.2 + 2,580.3 = **152,576.5 MW**. Yayımlanan (c) noktası aynı.

**Adım 7, fiyat okuma (miktarlar temsilî).**

| Miktar, MW UCAP | Q / RR | Ham eğri, \$ | Collar sonrası, \$ | Parça |
|---:|---:|---:|---:|---|
| 144,000 | 0.9744 | 594.48 | 337.83 | Tavan |
| 147,779.5 | 1.0000 | 475.58 | 337.83 | Tavan, tam gereksinim |
| 149,800 | 1.0137 | 313.02 | 313.02 | 1. eğim |
| 151,000 | 1.0218 | 252.37 | 252.37 | 2. eğim |
| 153,000 | 1.0353 | 162.98 | 181.91 | Taban |

149,800 satırı: 594.478 − 297.239 × 3,498.3 / 3,694.5 = 594.478 − 281.454 = 313.024. 151,000 satırı: 297.239 × 5,646.3 / 6,650.1 = 252.37. Birinci eğimde 100 MW ek miktar fiyatı \$8.05/MW-day düşürür.

**Adım 8, para.** FRR düşülmüş gereksinim tavanda bir yıl: 147,779.5 × 337.83 × 365 = \$18.22 milyar. Tabanda \$9.81 milyar. FRR yükünü de içeren brüt gereksinim tavanda \$19.57 milyar ederdi, ama FRR yükü müzayededen almaz.

**Adım 9, referans CT başabaş mı?** ICAP MW başına günlük: tavan 256.75 + E&AS 376.87 = 633.62, CONE 638.66. Açık \$5.04/MW-day, yani \$1,838/MW-yr. Tabanda açık \$123.54/MW-day, \$45,091/MW-yr. Tavan, Net CONE'un çok az altındadır. PJM'in idari hesabına göre, tavanda bile CT yıllık maliyetini tam çıkaramaz.

**Adım 10, gerçek sonuçla sağlama: 2028/29.** Bu kez sonuç gerçektir. $R_{ref}$ 0.79, CONE 776.14 ve E&AS 450.448 \$/MW-day UCAP, FRR düşülmüş gereksinim 145,149.1 MW.
$P_1$ = 1.15 × 776.14 − 0.75 × 450.448 = **\$554.72**, $Q_1$ = 143,697.6 MW, $Q_a$ = 146,703.1 MW, yayımlanan 146,703.0. Temizlenen 138,317.8 MW, $Q_1$'in 5,379.8 MW solundadır. Arz bitince dikey uzatılır ve eğriye yükselir, fiyat tavana takılır: **\$325.00**. 138,317.8 × 325 × 365 = \$16.41 milyar, rapor \$16.4 milyar. PJM'in collar'sız simülasyonu \$554.72 buldu. Bu, $P_1$'in tam kendisidir.

**Aynı kontrol, 2029/30.** Müzayede 147,779.5 MW gereksinime karşı 131,466.2 MW temizledi, yani $Q_1$'in 14,835.5 MW solunda. Ham eğri orada $P_1$ = \$594.48'dedir, tavan fiyatı **\$337.83**'te tutar. 131,466.2 × 337.83 × 365 = \$16.21 milyar, rapor \$16.2 milyar. PJM 2026-12-28'e kadar collar'sız simülasyon yayımlamadı.

**Adım 11, kırılmasız eğri: 2029/30 EMAAC.** RR 30,741.7 MW, CONE 809.80 ve E&AS 228.564 \$/MW-day UCAP. $P_1$ = \$759.85, $P_2$ = \$379.92. Tavan 337.83, $P_2$'nin altındadır. Eğri tavandan ikinci çizgiye iner. $Q_a$ = 31,356.1 MW, tabanla kesişim 31,923.8 MW, $Q_3$ = 32,586.2 MW. Üçü de yayımlanan (a), (b), (c) satırlarıdır. 18 eğrinin altısında durum böyledir: EMAAC, PS, PS NORTH, COMED, PL, JCPL.

Aynı kodla 2028/29 ve 2029/30'un yayımlanmış 35 eğrisi yeniden üretildi. En büyük hata \$0.0072/MW-day ve 0.1 MW'tır.
:::

::: dikkat
**Fiyat, gereksinimde Net CONE değildir.** 2029/30 RTO'da ham eğri gereksinimde \$475.58 verir. Bu, Net CONE'un 1.38 katıdır. Ham eğri Net CONE'a ancak 149,409 MW'ta, yani gereksinimin %101.1'inde iner. Collar'lı eğride fiyat \$344.46'ya hiç ulaşmaz, çünkü tavan \$337.83'tür.

**UCAP tavanının yükselmesi daha fazla para demek değildir.** \$325.00'tan \$337.83'e geçiş %3.9'luk bir politika artışı değildir. ICAP tavanı 2026/27'den 2029/30'a dört teslim yılında da \$256.75'tir: 0.78 ile \$329.17, 0.77 ile \$333.44, 0.79 ile \$325.00, 0.76 ile \$337.83. Referans CT'nin 1,000 MW ICAP için geliri iki yılda da \$93.7 milyondur. Puanı düşmeyen kaynak ise farkı kazanır.

**Puan, sade gaz türbininin değildir.** $R_{ref}$ çift yakıtlı CT'nin 0.76 puanıdır. Sade Gas CT 0.59'dur. Çalışma kitabının Net CONE sayfası başlığı UCAP'a Pool-Wide Factor ile geçildiğini yazar, oysa rakamlar 0.76 ile bölünmüştür. 0.7668 ile bölersen \$341.40 bulursun, yayımlanan \$344.46'dır.

**Tarife metni çift bölme yazar.** OATT Attachment DD §5.10(a)(i) nokta 2'yi "[0.5 times the price calculated for point 1] divided by (the applicable ELCC Class Rating of the Reference Resource)" diye verir. Manual 18 §3.4 "The price is equal to 50% of point 1 divided by (the applicable ELCC Class Rating of the Reference Resource)" der. Nokta 1 zaten bölünmüştür. Harfiyen okunursa 2029/30 $P_2$ = \$391.10 olurdu. PJM'in yayımladığı değer \$297.24'tür ve bütün eğriler tek bölmeyle üretilir. Aynı ifade 2030/31 metninde de durur. Hesabı yayımlanan eğriye göre yap, metindeki çelişkiyi bil.

**2029/30 dosyasının eski kopyalarında RTO satırı FRR düşülmeden durur.** Bu dersin ilk okuduğu, 2026-10-26 etiketli kopya FRR yükümlülüğünü 10,932.904 MW gösteriyordu, ama `Reliability Requirement adjusted for FRR` yine 158,712.4 ve (a) 160,551.3 idi. 2026-11-04'te okunan 2026-10-27 tarihli dosya 147,779.5 MW, (a) 149,491.7, (b) 149,996.2, (c) 152,576.5, (d) 156,646.3 gösterir. 2028/29'da aynı satır 145,149.085'ti ve eğri ona otururdu. Fiyatlar değişmedi, miktarlar yaklaşık 11,060 MW kaydı. Eski kopya artık yayımda değil, rakamları okuma notlarımızdan gelir; dosyanın kendi değişiklik notu 2026-10-27 FRR güncellemesini doğrular. Dosyayı yeniden yayımlanmadan önce kaydettiysen tekrar indir.
:::

## Laboratuvar

Referans puanını 0.76'dan aşağı çek, UCAP tavanı yükselirken eğrinin nasıl değiştiğini izle, sonra "Collar yok, 2030/31 şekli" hazır ayarıyla gereksinimdeki fiyatın \$475.58'e çıktığını gör.

{{lab:vrr-egrisi}}

## Veride nerede görürsün

::: veri
**Sistem:** PJM sitesi, teslim yılı klasörü `rpm-auction-info/2029-2030/`. Giriş gerekmez.

**Dosya:** `2029-2030-planning-period-parameters-for-base-residual-auction.xlsx`. Bu ders 2026-11-04'te indirilen 2026-10-27 tarihli revizyonu okur. Değişiklik notuna göre bu revizyon nihai FRR yükümlülüklerini ekledi, Virginia'nın RGGI karbon programına dönüşü için DOM CONE ve VRR verilerini güncelledi.

| Sonuç | Sayfa | Alan |
|---|---|---|
| IRM, FPR, puanlar | `Planning Parameters` | `Installed Reserve Margin (IRM)`, `Pool-Wide Accredited UCAP Factor`, `Forecast Pool Requirement (FPR)`, `Reference Resource AUCAP Factor` |
| Zirve ve gereksinim | `Planning Parameters` | `Preliminary Forecast Peak Load`, `Reliability Requirement`, `Reliability Requirement adjusted for FRR`, `Preliminary FRR Obligation` |
| Collar | `Planning Parameters` | `Price Cap ($/MW-ICAP)`, `Price Floor ($/MW-ICAP)` |
| Yerel limitler | `Planning Parameters` | `CETO`, `CETL` |
| Eğri | `Planning Parameters` | `Point (a) UCAP Price, $/MW-Day` ile `Point (d)`, `Point (a) UCAP Level, MW` ile `Point (d)` |
| CONE ve Net CONE | `Net CONE` | `Gross CONE, $/MW-Day, UCAP Price`, `Forward Net E&AS Revenue Offset, $/MW-Year, ICAP`, `Net CONE, $/MW-Day, ICAP Price`, `Net CONE, $/MW-Day, UCAP Price` |

**Sonuçlar:** her BRA'nın results report dosyası, örneğin 2026-12-22'de yayımlanan `2029-2030-bra-results-report.pdf`, Table 2.

**Ayrıştırma tuzağı.** Posted (b) her zaman kırılma değildir. 2029/30'da altı LDA'da (b) taban kesişimi, (c) $Q_3$, (d) boştur. Aynı etiketler aşağıda PRD bloğunda yeniden geçer. Etikete göre okuyan bir ayrıştırıcı değerlerin üstüne boş yazar. Satır okuyucu değil, eğri modeli kur.

**Yerel darboğaz.** 2029/30'da CETL/CETO oranı ComEd için 0.718 (500 / 696), DOM için 0.707 (5,717 / 8,087). PJM WEST 1.050 ile ilk kez modellendi. Çalışma kitabı iç kapasiteyi yayımlamaz, ama LDA formülü geri verir. FRR yükü olmayan ComEd'de: 22,663 − 696 = 21,967 MW.

**Takip et.** Çalışma kitabının dipnotu, eğri noktalarının ER26-3515'teki IRAS (Interim Resource Adequacy Service) kabulüne bağlı olduğunu ve güncel eğrilerin BRA'dan 30 gün önce yayımlanacağını söyler, yani yaklaşık 2026-11-09. FERC 2026-10-09'da IRAS'ı ve New Large Load'un VRR eğrisinden çıkarılmasını reddetti (197 FERC ¶ 61,019). Dipnot 2026-10-27 revizyonunda yine de duruyor ve 2026-12-28'de yayımdaki dosya hâlâ buydu. Yeni eğri gelmedi: sonuç çalışma kitabı aynı 147,779.5 MW gereksinimi kullanır.
:::
