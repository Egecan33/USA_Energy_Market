---
id: piyasa-gucu
track: fiyat
title: "Maliyet bazlı teklif ve piyasa gücü testleri"
minutes: 30
status: dogrulandi
as_of: 2026-12-28
labs: []
sources:
  - title: "PJM Operating Agreement, Schedule 1 (yürürlük 2026-05-26)"
    url: "https://www.pjm.com/directory/merged-tariffs/oa.pdf"
    section: "Sch. 1 §6.4.1(a), (e)-(h), §6.4.2(a), PDF s. 452-456; §18.17.1(e)"
  - title: "PJM Manual 15: Cost Development Guidelines, Rev. 50 (2026-12-01)"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m15.pdf"
    section: "1.7.4, 2.1, 2.2, 2.2.3, 2.2.4, 2.3.2, 2.6, 2.9, Attachment B.2"
  - title: "PJM Manual 11: Energy and Ancillary Services Market Operations, Rev. 138 (2026-12-01)"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf"
    section: "2.3.6.1, 2.5.1, 2.5.2, 2.7.4, 2.17, 3.4"
  - title: "Monitoring Analytics, Technical Reference for PJM Markets, 2011-03-10"
    url: "https://www.monitoringanalytics.com/reports/Technical_References/docs/2010-som-pjm-technical-reference.pdf"
    section: "Three Pivotal Supplier Test, denklem 0-1 ile 0-6, PDF s. 45-47"
  - title: "MISO BPM-009: Market Monitoring and Mitigation, r25 (2026-07-09)"
    url: "https://cdn.misoenergy.org/BPM-009%20Market%20Monitoring%20and%20Mitigation49600.zip"
    section: "5.2.1, 5.2.3, 6.4, 6.5, 6.9.1, 7.1, 7.2, 8.1"
  - title: "NYISO Market Services Tariff (yayın 2026-10-29)"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "6.3, 23.3.1.2.1, 23.3.1.2.2, 23.3.1.4.1, 23.3.2.1, 23.4.2.2 (yürürlük 2024-04-16)"
  - title: "ISO-NE Market Rule 1, Appendix A (yürürlük 2026-10-22, ER26-3176-000)"
    url: "https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_append_a.pdf"
    section: "III.A.5.1 ile III.A.5.6, PDF s. 25-33"
  - title: "SPP Integrated Marketplace Protocols v121 (2026-11-03, yürürlükteki metin)"
    url: "https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip"
    section: "8.2.2.3, 8.2.2.7, 8.2.2.9, 8.2.2.10, PDF s. 347-360"
  - title: "SPP Integrated Marketplace Protocols v120a (2026-10-16, FERC onayı bekleyen redline)"
    url: "https://www.spp.org/Documents/78066/Integrated%20Marketplace%20Protocols%20120a.zip"
    section: "8.2.2.3, RR695, PDF s. 366"
  - title: "Potomac Economics, 2025 State of the Market Report for ERCOT"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf"
    section: "PDF s. 135-136, 142, 143-144"
  - title: "ERCOT Nodal Protocols, Section 4 (2026-12-01)"
    url: "https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx"
    section: "§4.4.9.4.1(1), s. 4-50 ile 4-53 (mitigated offer cap); 2026-12-28'de okundu"
  - title: "ERCOT Nodal Protocols, Section 6 (2026-12-01)"
    url: "https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx"
    section: "§6.5.7.3(14)(b)(i), bölüm s. 6-61'den başlar (ikinci SCED adımında teklif sınırı); 2026-12-28'de okundu"
  - title: "ERCOT Verifiable Cost Manual (2026-12-01)"
    url: "https://www.ercot.com/files/docs/2026/11/18/ERCOT-Verifiable-Cost-Manual-120126.docx"
    section: "§3.4(1), s. 26 (yakıt eki); 2026-12-28'de okundu"
  - title: "Monitoring Analytics, 2025 PJM State of the Market, Section 3"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec3.pdf"
    section: "PDF s. 4-6 (pivotal gün, markup, yerel piyasa gücü), s. 34 (parametre), s. 84, 142 (düzeltilmiş markup), s. 116"
  - title: "Monitoring Analytics, 2026 Quarterly State of the Market Report for PJM, January through September, Section 3"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec3.pdf"
    section: "PDF s. 4-6 (ilk dokuz ay), s. 15 (189 FERC 61,060 uygulanmadı)"
  - title: "Potomac Economics, MISO 2025 State of the Market"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf"
    section: "s. 10, fiyat-maliyet markup"
  - title: "Potomac Economics, MISO IMM Quarterly Report, Winter 2026"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/03/IMM-Quarterly-Report_Winter-2026-MSC.pdf"
    section: "s. 2, Fern sırasında 2,000 doların üstünde marjinal maliyet"
  - title: "FERC Order 831, 81 FR 87770 (2016)"
    url: "https://www.govinfo.gov/content/pkg/FR-2016-12-05/pdf/2016-28320.pdf"
    section: "1,000 ve 2,000 dolarlık teklif tavanları"
  - title: "ERCOT Public API spesifikasyonu"
    url: "https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json"
    section: "/np6-86-cd/shdw_prices_bnd_trns_const, CCTStatus; NP3-965-ER ve NP3-966-ER açıklamaları"
  - title: "PJM Data Miner 2 API Guide"
    url: "https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf"
    section: "energy_market_offers, da_hrl_lmps, rt_fivemin_hrl_lmps"
  - title: "SPP Markets Public Data Guide and Samples v36"
    url: "https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip"
    section: "Historical Offers yolu, DA-ENERGY-OFFERS örnek dosyası"
  - title: "EIA Today in Energy, Daily Prices (2026-12-23 tarihli tablo, 2026-12-28'de okundu)"
    url: "https://www.eia.gov/todayinenergy/prices.php"
    section: "Select Spot Prices, Mid-Atlantic satırı (TETCO-M3 ve Western Hub)"
quiz:
  - q: "PJM'de bir gaz biriminin bir bloğunda incremental heat rate 7.0 MMBtu/MWh, PF 1.00, teslim yakıt maliyeti 3.00 dolar/MMBtu. Maintenance ve operating adder toplamı 3.00 dolar/MWh. Yüzde 10 adder dahil maliyet bazlı teklif tavanı kaç dolar/MWh olur?"
    choices: ["24.00", "26.10", "26.40", "29.70"]
    answer: 2
    why: "IC = 7.0 × 1.00 × 3.00 + 3.00 = 24.00. Adder min(2.40, 100) = 2.40, teklif 26.40. 24.00 adder'ı unutur. 26.10 yüzde 10'u yalnız yakıt kısmına uygular, oysa OA tüm incremental maliyete uygular. 29.70, adder'ları iki kez sayar; M15 §2.2.3 ile §2.3.2 birlikte okunduğunda düşülen hata budur."
  - q: "PJM'de bir birimin incremental maliyeti 1,950 dolar/MWh. Maliyet bazlı teklif tavanı kaç dolar/MWh olur?"
    choices: ["1,950", "2,000", "2,050", "2,145"]
    answer: 1
    why: "Yüzde 10 195 dolar eder, 100 dolar sınırı devreye girer ve toplam 2,050 çıkar. Ama IC 2,000 doların altındayken toplam 2,000 doları aşamaz, bu yüzden adder 50 dolarda kalır. 2,000 doların üstündeki IC için kural değişir: adder sıfırdır ve teklif IC'nin kendisidir."
  - q: "PJM TPS. Bir kısıt 50 etkin MW istiyor. Eleğe giren sahipler: 80, 40, 30, 20, 15, 15 etkin MW. Hangi sahipler kaybeder?"
    choices: ["Hiçbiri, çünkü en küçük RSI3 1.00'dır", "Yalnız 30 MW'lık sahip", "80, 40 ve 30 MW'lık sahipler", "Altısı da"]
    answer: 2
    why: "Toplam 200. İlk ikisi çıkınca 80 kalır. 30 MW'lık sahip için RSI3 = (200 − 120 − 30) / 50 = 1.00 ve test 'küçük veya eşit' olduğu için kalır. 20 MW için 1.20, 15 MW için 1.30 çıkar, bunlar geçer. İlk iki sahip her zaman denklemdedir, üçüncü sahiple birlikte kaldıklarından onlar da teklif sınırına girer."
  - q: "MISO geniş alan (Broad Constrained Area). Reference level 35 dolar, teklif 140 dolar. LMP teklifle 160 dolar, reference level ile 110 dolar. Ne olur?"
    choices: ["Teklif durur, çünkü impact testini geçer", "Teklif 35 dolara iner, çünkü 135 dolarlık conduct çizgisini aştı", "Teklif 135 dolara iner", "Teklif 100 dolara iner"]
    answer: 0
    why: "Conduct çizgisi 35 + min(105, 100) = 135, teklif 140 ile bu testten kalır. Impact çizgisi min(220, 100) = 100, ölçülen fark 50, bu testi geçer. Azaltım için iki testten birden kalmak gerekir. Teklif hiçbir zaman çizgiye çekilmez: iki test de kalınırsa reference level'a veya ona en yakın Default Offer'a iner."
  - q: "ISO-NE'de reference level 55 dolar, teklif 90 dolar. LMP teklifle 90 dolar, reference level ile 55 dolar. Kaynak pivotal, zaman gerçek zaman. Genel testte ve constrained area testinde ne olur?"
    choices: ["İkisinde de durur", "Genel testte durur, constrained area testinde 55 dolara iner", "İkisinde de 55 dolara iner", "Genel testte iner, constrained area testinde durur"]
    answer: 1
    why: "Genel çizgiler 155 ve 100 dolardır, teklif 90 ve fark 35 ile ikisini de geçer. Constrained area çizgileri 55 + min(27.5, 25) = 80 ve min(27.5, 25) = 25 dolardır. Teklif 90 ve fark 35 ile ikisinden de kalır. Bu referansta conduct payı 100 dolardan 25 dolara iner."
---

Piyasa gücü azaltımı (market power mitigation), bir satıcının teklifini rekabetin izin vereceği düzeyin üstüne çıkarıp LMP'yi (düğümsel marjinal fiyatı) taşımasını önleyen kurallardır. Nodal piyasada bir iletim kısıtı bağlandığında o kısıtı yalnız birkaç santral çözebilir. O saatte satıcı yerel tekeldir. Offer cap (teklif tavanı) burada işe yaramaz. Bu dersin örneğinde, \$1,000'ın çok altındaki \$300'lük bir teklif, bir yük cebinin (load pocket, ithalatı kısıtlı bölge) faturasını dört kattan fazla büyütür. Bu yüzden ABD'deki ISO ve RTO'lar (bağımsız sistem ve bölgesel iletim işletmecileri) her kaynak için bir maliyet ölçüsü tutar ve bir test kalındığında teklifi bu ölçüye çeker. Konu önemsiz bir kenar durum değildir. PJM'in bağımsız piyasa monitörü (IMM), gerçek zamanda marjinal birim aralıklarının 2025'te %16.0'ında, 2026'nın ilk dokuz ayında %25.4'ünde marjinal birimin yerel piyasa gücü taşıdığını yazar.

## Nasıl çalışır

Sistem üç parçadan oluşur.

**Maliyet ölçüsü.** Her birim için "rekabette ne teklif ederdi" sorusunun yanıtı önceden tutulur. PJM buna cost-based offer der. Satıcı yakıtı nasıl fiyatladığını Fuel Cost Policy adlı bir belgede tanımlar. MISO, NYISO ve ISO-NE reference level (referans düzey), SPP Mitigated Energy Offer, ERCOT mitigated offer cap kullanır.

**Test.** ABD'de üç aile var:

- **Yapısal test.** Satıcının ne teklif ettiğine bakmaz, piyasanın yapısına bakar. PJM'in üç pivotal tedarikçi testi (three pivotal supplier test, TPS) budur. Pivotal, "o olmadan talep karşılanamıyor" demektir. Satıcı en büyük iki rakibiyle birlikte kısıtın çözümü için vazgeçilmezse, birimleri teklif sınırına girer: PJM onları piyasa bazlı teklif ile maliyet bazlı tekliften ucuz olanıyla çalıştırır.
- **Davranış ve etki testi.** Satıcının ne yaptığına bakar. MISO, NYISO ve SPP iki soru sorar. Conduct testi: teklif referansın eşik kadar üstünde mi? Impact testi: bu teklif LMP'yi gerçekten eşik kadar oynatıyor mu? İkisi de kalınmadan azaltım olmaz.
- **Karma.** ISO-NE'nin genel testi yalnız pivotal tedarikçilere uygulanır, sonra conduct ve impact sorar.

ERCOT ayrı bir yol izler. SCED (gerçek zamanlı dağıtım çözümü) önce yalnız rekabetçi kısıtlarla bir geçiş çözer. İkinci geçişte, rekabet testinden kalan birimin teklifini ilk geçişin düğüm fiyatı ile birimin mitigated offer cap'inin büyüğüyle sınırlar. Bu yalnız rekabetçi olmayan bir kısıt bağladığında uygulanır. ERCOT'ta ayrıca Voluntary Mitigation Plan (gönüllü azaltım planı) yolu vardır.

**Sonuç.** Teklif değişir, piyasa yeni teklifle çözülür ve fiyatı bu çözüm yazar. Testin kendisi bir ödeme doğurmaz. Etki herkese yayılır: o konumdaki fiyat düşer ve dağıtım da değişebilir. PJM testi kalan birimlerin, sıcak ve soğuk hava uyarılarında ise bütün birimlerin çalışma parametrelerini de sınırlar. IMM bunun yalnız kısmen işlediğini yazar. 2025'te testi kalan day-ahead birim saatlerinin %28.0'ı, maliyet bazlı tekliften daha az esnek piyasa bazlı tekliflerle çalıştı. FERC, 2024-10-25'te testi kalan her birimi maliyet bazlı teklife geçiren bir düzeltmeyi kabul etti (189 FERC ¶ 61,060). IMM'in Ocak-Eylül 2026 raporuna göre bu düzeltme hâlâ uygulanmıyordu.

Zamanlama piyasaya göre değişir. PJM'de enerji TPS'i day-ahead takasında ilk unit commitment çözümünden sonra, gerçek zamanda ise IT SCED'de (2 saat ileri bakan ara dağıtım çalışması) çalışır. Regulation TPS'i her yarım saatte bir ASO'da (Ancillary Service Optimizer) çalışır. Impact testi ise ayrıca çözülmüş bir karşı senaryo ister, çünkü "teklif referansta olsaydı LMP ne olurdu" sorusunun yanıtı ancak ikinci bir çözümle bulunur. ISO-NE'nin day-ahead testi istisnadır: düğüm LMP'si ile Hub LMP'si arasındaki farkı alır.

### Güncel tablo ve tartışma

Monitörlerin okuması tek yöne gitmiyor.

- **Az azaltım görüşü.** PJM IMM'e göre üç tedarikçi 2025'te day-ahead günlerinin %95.3'ünde ortak pivotaldi, 2024'te bu oran %49.5'ti. 2026'nın ilk dokuz ayında %95.6 oldu. Toplam piyasa için bir azaltım kuralı yoktur. ERCOT monitörü, yük büyümesinin sistem düzeyinde fiyatı açığa çıkarabileceğini yazar ve sistem düzeyinde bir azaltım hükmü ister. ERCOT'ta 2025 sonunda ayakta kalan tek gönüllü plan Luminant'ınkiydi.
- **Görünür zarar yok görüşü.** PJM'de fiyatın maliyet bazlı teklifin üstünde kalan payını ölçen gerçek zamanlı düzeltilmemiş markup bileşeni 2025'te −\$0.16/MWh'ti. 2026'nın ilk dokuz ayında \$0.65'e çıktı. Yüzde 10 adder maliyet ölçüsünden çıkarılınca 2025 değeri \$2.94 olur. MISO'da 2025 fiyat-maliyet markup'ı %−1'dir.
- **Yakıt stresi.** Maliyet ölçüsü yakıtı izlediği için, gaz fırladığında teklif de fırlar. Ocak 2026'daki Winter Storm Fern sırasında MISO'da marjinal maliyetler \$2,000/MWh'i aştı ve Order 831 tavanını sınadı.

Monitörler pivotal testleri yoğunlaşma ölçülerine tercih eder, çünkü yoğunlaşma yükü ve rezerv yükümlülüklerini görmez.

## Hesap

### Maliyet bazlı teklif (PJM)

Basamaklı eğri kullanan bir gaz birimi için Manual 15 (M15) §2.3.2, performance factor §2.2.4'ten:

::: formul
$$IHR_{inc}=\frac{H_i-H_{i-1}}{M_i-M_{i-1}}$$

$$IC=IHR_{inc}\cdot PF\cdot TFRC+A_m+A_o+A_{opp}$$

$$\text{Teklif}=\begin{cases}\min\big(IC+\min(0.10\,IC,\ 100),\ 2000\big) & IC\le 2000\\ IC & IC>2000\end{cases}$$
:::

Heat input eğrisi ikinci dereceden verilmişse, $IC$ eğrinin türevinden gelir (M15 Attachment B.2):

::: formul
$$IC(MW)=\big(2a\,MW+b\big)\cdot PF\cdot\big(TFRC+VOM\big)$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $H_i$ | $i$ noktasında heat input (saatlik yakıt ısısı) | MMBtu/h | M15 §2.3.2 |
| $M_i$ | $i$ noktasında çıkış | MW | M15 §2.3.2 |
| $IHR_{inc}$ | Blok üzerindeki incremental heat rate | MMBtu/MWh | M15 §2.3.2 |
| $PF$ | Performance factor: gerçek yakıt yanmasının teorik yanmaya oranı | Birimsiz | M15 §2.1, §2.2.4 |
| $TFRC$ | Total Fuel Related Cost: yakıt ve emisyon izni maliyeti, varsa MMBtu başına verilen adder | \$/MMBtu | M15 §2.2.3 |
| $A_m$, $A_o$ | MWh başına verilen Maintenance Adder ve Operating Cost Adder | \$/MWh | M15 §2.3.2 |
| $A_{opp}$ | Opportunity Cost Adder | \$/MWh | M15 §2.3.2 |
| $a$, $b$ | Heat input eğrisi katsayıları | MMBtu/MW²h, MMBtu/MWh | M15 Attachment B.2 |
| $VOM$ | Değişken işletme ve bakım maliyeti. Bu formda yakıtla aynı birimde | \$/MMBtu | M15 Attachment B.2 |
| $0.10\,IC$, 100 | Yüzde 10 adder ve sınırı | \$/MWh | OA Sch. 1 §6.4.2(a)(ii), M15 §2.9 |
| 2000 | Toplamın üst sınırı | \$/MWh | OA Sch. 1 §6.4.2(a)(ii) |

OA §6.4.2(a) satıcıya, (i) bendinde LMP'ye dayalı bir teklif sınırı seçme yolu da verir. (iii) bendi sık azaltılan birimlere daha çok pay verir: maliyet artı yüzde 10 ile sabit tutarın büyüğü. Sabit tutar, çalışma saatlerinin en az yüzde 60, 70 ya da 80'inde sınırlanan birimler için \$20, \$30 ya da \$40'tır. PJM'in geçici yönteminin üstünde, sıfırdan farklı bir maliyet bazlı teklif için onaylı Fuel Cost Policy gerekir (M15 §2.2). Gün içi teklif seçen satıcı maliyet tekliflerini günde ya da iş gününde bir kez doğrular.

Adder'ın üç bölgesi vardır. $IC\le 1000$ iken adder $0.10\,IC$'dir. \$1,000 ile \$1,900 arasında adder \$100'de sabitlenir. \$1,900'ün üstünde \$2,000 sınırı adder'ı keser. $IC$ \$2,000'ı aşarsa adder sıfırdır. Bu durumda teklif $IC$ olur, ama FERC Order 831 (2016) gereği LMP'yi yazabilecek değer \$2,000'da kalır. PJM birimi yine merit order'da dağıtır (M11 §2.7.4) ve aradaki fark uplift'ten (fiyat dışı telafi ödemesi) döner.

::: dikkat
M15'te bir çift sayım tuzağı var. §2.2.3, Total Fuel Related Cost'u yakıt, emisyon izni, MaintenanceAdder ve OperatingCostAdder toplamı olarak tanımlar. §2.3.2 ise aynı iki adder'ı formülün sonunda yeniden ekler. Çözüm birimlerdedir. §2.6'ya göre bir adder \$/MMBtu ya da \$/MWh olarak verilebilir. MMBtu başına verilen adder $TFRC$'nin içine girer. MWh başına verilen adder formülün sonuna girer. İki durumda da bir maliyet bir kez sayılır. Bu dersin gaz örneğinde adder'lar MWh başınadır. Manuelin kendi buhar biriminde VOM, MMBtu başınadır ve yakıtın yanında durur.
:::

Diğer piyasalarda maliyet ölçüsü farklı kurulur. MISO'da Reference Level için beş yöntem ve bir öncelik sırası vardır. İlki, birimin son 90 günde rekabetçi dönemlerde kabul edilen tekliflerinin ortalaması ile medyanından küçük olanıdır ve yakıta göre düzeltilir (BPM-009 §6.9.1). NYISO da böyle başlar. Maliyetten giderse reference level şudur: heat rate × yakıt maliyeti, artı emisyon oranı × izin fiyatı, artı diğer değişken maliyet, artı fırsat maliyeti (MST §23.3.1.4.1). SPP'de katılımcı, kısa dönem marjinal maliyetten bir Mitigated Energy Offer Curve gönderir (§8.2.2.3, §8.2.2.10).

### Mitigated offer cap (ERCOT)

ERCOT tavanı yakıt fiyatından kurar; her saat ve teklif eğrisinin her noktası için ayrı değer çıkar (Nodal Protocols §4.4.9.4.1(1)). Maliyeti onaylı ve teklif eğrisi verilmiş birim için biçimi şudur:

::: formul
$$MOC=\max\big[\,GIHR\cdot\max(FIP,\ WAFP),\ \ IHR\cdot FPRC+OM\,\big]$$

$$FPRC=\max(WAFP,\ FIP+FA)\cdot\frac{G}{100}+FOP\cdot\frac{O}{100}$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $MOC$ | Mitigated offer cap | \$/MWh | §4.4.9.4.1(1) |
| $GIHR$ | Genel artımlı ısı oranı: 2004-01-01'e kadar ticari işletmeye giren birimde 10.5, ötekilerde 14.5 | MMBtu/MWh | §4.4.9.4.1(1) |
| $FIP$, $FOP$ | Gaz (Katy) ve fuel oil endeks fiyatı | \$/MMBtu | §4.4.9.4.1(1) |
| $WAFP$ | Birimin o saat için hacim ağırlıklı kendi yakıt fiyatı. Yalnız $FIP$ + \$1 + $FA$ üstündeyse sayılır | \$/MMBtu | §4.4.9.4.1(1)(f)(i) |
| $IHR$ | Birimin onaylı artımlı ısı oranı | MMBtu/MWh | §4.4.9.4.1(1) |
| $FPRC$ | Birimin yakıt karışımıyla ağırlıklı yakıt fiyatı | \$/MMBtu | §4.4.9.4.1(1) |
| $OM$ | Low sustained limit üstündeki onaylı değişken işletme ve bakım maliyeti, emisyon maliyeti düzeltmesi dahil | \$/MWh | §4.4.9.4.1(1) |
| $FA$ | Yakıt eki: birimin endeksin üstünde ortalama ne ödediği. Varsayılanı \$0.50 | \$/MMBtu | Verifiable Cost Manual §3.4(1) |
| $G$, $O$ | Teklif eğrisiyle bildirilen gaz ve petrol payı (RTPERFIP, RTPERFOP) | yüzde | §4.4.9.4.1(1) |

İlk terim, maliyet dosyası gerektirmeyen bir tabandır. 2010'dan beri çalışan temsilî bir gaz birimi alın: $FIP$ \$3.00, $IHR$ 7.0, $OM$ \$3.00, varsayılan $FA$, yakıtın tamamı gaz, $WAFP$ yok. Genel taraf 14.5 × 3.00 = \$43.50 verir. Maliyet tarafı 7.0 × 3.50 + 3.00 = \$27.50 verir. Tavan \$43.50'dir ve birimin maliyetinin epey üstündedir.

İkinci geçişte teklif, ilk geçişin fiyatının biraz üstünde de durabilir: en çok, low sustained limit'teki tavanın %1'i kadar (§6.5.7.3(14)(b)(i)). Depolama, quick-start ve hidro birimlerin §4.4.9.4.1(1)(a) ile (e) arasında ayrı kuralları vardır.

### Üç pivotal tedarikçi testi (PJM)

Test her bağlayıcı kısıt için ayrı çalışır. Önce ilgili piyasa kurulur, sonra sahipler sınanır.

::: formul
$$P^{e}_i=\frac{\text{Offer}_i-SMP}{dfax_i}$$

$$\text{İlgili piyasa: }\ |dfax_i|\ge 0.03\quad\text{ve}\quad P^{e}_i\le 1.5\,P_c$$

$$RSI3_j=\frac{\sum_{i=1}^{n}S_i-\sum_{i=1}^{2}S_i-S_j}{D},\qquad RSI3_j\le 1.0\ \Rightarrow\ \text{kalır}$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $dfax_i$ | Birimin kısıt üzerindeki dağıtım faktörü: 1 MW üretimin kısıtı ne kadar rahatlattığı | Birimsiz | OA Sch. 1 §6.4.1(f)(i) |
| $\text{Offer}_i$ | Birimin maliyet bazlı teklifi | \$/MWh | OA Sch. 1 §6.4.1(f)(i) |
| $SMP$ | Sistem marjinal fiyatı, tıkanıklıksız enerji fiyatı | \$/MWh | IMM 0-2 |
| $P^{e}_i$ | Effective cost: kısıtta 1 MW rahatlamanın maliyeti | \$/MW rahatlama | IMM 0-3 |
| $P_c$ | Cost-based clearing price: kümülatif etkin arzın ihtiyacı karşıladığı $P^{e}$ | \$/MW rahatlama | OA Sch. 1 §6.4.1(f)(ii), IMM 0-2 |
| 0.03 | Varsayılan dfax kesimi. Operatörün farklı değer kullandığı kısıtlarda PJM değeri yayımlar | Birimsiz | OA Sch. 1 §6.4.1(f)(i) |
| 1.5 | Elek: cost-based clearing price'ın %150'sine kadarki arz sayılır, eşit olan dahil | Birimsiz | OA Sch. 1 §6.4.1(f)(ii) |
| $S_i$ | $i$ sahibinin etkin arzı, MW × dfax, bağlı şirketler dahil. Sahipler büyükten küçüğe sıralanır | Etkin MW | IMM 0-1, 0-4 |
| $D$ | Kısıtı çözmek için gereken rahatlama | Etkin MW | IMM 0-6 |
| $n$ | İlgili piyasadaki sahip sayısı | Adet | IMM 0-5 |

İlk iki sahip her zaman paydan düşer. Sonra sıradaki her $j$ için bir $RSI3$ hesaplanır. $S_j$ küçüldükçe $RSI3_j$ büyür, yani en küçük değer üçüncü sahipte çıkar. Üçüncü sahip geçerse herkes geçer. Üçüncü sahip kalırsa ilk iki sahip de kalır. Kalan sahiplerin kısıt için dağıtılan birimleri teklif sınırına girer. Geçen sahip piyasa bazlı teklifini korur.

Sınıra giren birim her zaman maliyet bazlı teklife geçmez. PJM ucuz olan programı seçer (OA §6.4.1(a), (g)). Gerçek zamanda Economic Minimum'daki teklif çarpı Economic Minimum artı no-load maliyetini, birim devreye alınırken start-up maliyetini de ekleyerek karşılaştırır. Bu yüzden minimumda ucuz, üstünde dik bir teklif sınırdan kurtulabilir.

::: dikkat
Enerji için OA testi sözle tanımlar (Sch. 1 §6.4.1(e)-(f)). Yukarıdaki denklemler IMM'in Technical Reference belgesinden gelir (2011, denklem 0-1 ile 0-6). IMM'in 2025 raporu bu belgeye hâlâ atıf yapar. M11 §3.4 aynı $RSI3$ denklemini aynı 1.0 eşiğiyle Regulation için yazar. M11 §2.17'de kayıp ve tıkanıklık fiyatını da ekleyen daha geniş bir effective cost formülü vardır. O formül bu testi değil, transmission constraint penalty factor'ı anlatır.
:::

### Conduct ve impact testleri

MISO, Broad Constrained Area (BPM-009 §6.4, §7.1) ve Narrow Constrained Area (§6.5, §7.2):

::: formul
$$\text{Conduct kalır: }\ c_g>R_g+\min(3.00\,R_g,\ 100)\ \ \text{ve}\ \ c_g\ge 25$$

$$\text{Impact kalır: }\ LMP^{as}-LMP^{mit}>\min(2.00\,LMP^{mit},\ 100)$$

$$T^{NCA}=\frac{\text{Net Annual Fixed Cost}}{\text{Constrained Hours}},\qquad\text{Constrained Hours}\le 2000$$
:::

SPP (v121, yürürlükte, §8.2.2.3 ve §8.2.2.9), ISO-NE (Appendix A, 2026-10-22'den beri, III.A.5.2 ile III.A.5.5) ve NYISO'nun Constrained Area'ları (MST §23.3.1.2.2, §23.3.2.1.3):

::: formul
$$\text{SPP conduct: }\ c_g>R_g(1+p),\quad p=0.25\ \text{ya da FCA'da }0.175,\quad c_g\ge 25$$

$$\text{SPP impact: }\ LMP^{as}-LMP^{mit}\ge 25$$

$$\text{ISO-NE genel: }\ c>R+\min(3R,100),\ c\ge 25;\quad \Delta LMP>\min(2\,LMP,100)$$

$$\text{ISO-NE constrained: }\ c>R+\min(0.5R,25);\quad \Delta LMP>\min(0.5\,LMP,25)$$

$$T^{NY}=\frac{0.02\times\bar P\times 8760}{\text{Constrained Hours}}$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $c_g$ | Birimin enerji teklifi | \$/MWh | BPM-009 §6.4 |
| $R_g$ | Reference level. SPP'de Mitigated Offer | \$/MWh | BPM-009 §6.4, SPP §8.2.2.3 |
| 25 | Bu değerin altındaki teklif ekonomik saklama sayılmaz | \$/MWh | BPM-009 §6.4 |
| $LMP^{as}$ | Teklif olduğu gibi kalırken LMP | \$/MWh | BPM-009 §7.1 |
| $LMP^{mit}$ | Teklif reference level'dayken LMP | \$/MWh | BPM-009 §7.1 |
| $T^{NCA}$ | Dar alanın conduct ve impact eşiği | \$/MWh | BPM-009 §6.5, §7.2 |
| Net Annual Fixed Cost | Yeni bir peaker'ın (pik santrali) piyasa ve kapasite geliri düşülmüş yıllık sabit maliyeti | \$/MW-yıl | BPM-009 §7.2 |
| Constrained Hours | Son 12 ayda kısıtlı saat. MISO'da üst sınır 2000 | Saat | BPM-009 §7.2, MST §23.3.1.2.2.1 |
| $T^{NY}$ | NYISO Constrained Area'nın conduct ve impact eşiği | \$/MWh | MST §23.3.1.2.2.1, §23.3.2.1.3 |
| $\bar P$ | Constrained Area'da son 12 ayın yakıta göre düzeltilmiş ortalama fiyatı | \$/MWh | MST §23.3.1.2.2.1 |
| FCA | Frequently Constrained Area, SPP'nin sık kısıtlanan alanı | | SPP §8.2.2.7.1 |

İki test de kalınırsa teklif değiştirilir. MISO'da Default Offer, reference level'a eşit veya ona olabildiğince yakın olur (§8.1). NYISO, reference level'a eşit bir default bid koyar (§23.4.2.2). ISO-NE'de teklif reference level ile teklifin küçüğüne iner, start-up ve no-load (sıfır çıkışta yakıt) maliyeti dahil.

MISO'nun kendi örnekleri: reference \$32 için eşik \$96'dır, \$128 üstü conduct'tan kalır. Reference \$35 için eşik \$100'dür, \$135 üstü kalır. $R_g$ yaklaşık \$33.33'ü geçince \$100 sınırı bağlar.

Bir MISO kısıtının dar alan sayılması için yılda 500 saatten fazla bağlaması ve en az bir tedarikçinin pivotal olması gerekir (§5.2.1). Kısıt ne kadar sık bağlarsa $T^{NCA}$ o kadar düşer, çünkü peaker'ın sabit maliyeti daha çok saate bölünür. MISO, yeni sık bağlamaya başlayan bir kısıt için Dynamic NCA da açabilir: ölçü, beş günlük bir dönemin saatlerinin en az %15'idir. Impact eşiği \$25/MWh'tir (§5.2.3).

NYISO'nun $T^{NY}$ eşiği aynı biçimde işler: kısıtlı saat arttıkça eşik düşer. Gerçek zamanda conduct çizgisi, $T^{NY}$ ile geniş eşiğin küçüğüdür. Start-up eşiği %200'den %50'ye iner.

ISO-NE'de kaynak gerçek zamanda bağlayıcı bir kısıtın ithalat kısıtlı tarafındaysa constrained area'dadır. Day-ahead'de ise düğüm LMP'si Hub'ın \$25/MWh'ten fazla üstündeyse bu tanıma girer. Genel test yalnız pivotal tedarikçilere ve yalnız gerçek zamana uygulanır. Gerçek zamanda impact, kaynağın düğümündeki iki LMP'nin farkıdır: biri verilen tekliflerle, öbürü conduct'tan kalan teklifler reference level'a indirilerek hesaplanır (III.A.5.4). Yüzdelik çizgideki $LMP$ ikincisidir, çünkü kural bir artıştan söz eder. Day-ahead'de ikinci çözüm yoktur: impact, düğüm LMP'si eksi Hub LMP'sidir (III.A.5.3). Orada yalnız Capacity Supply Obligation taşıyan kaynaklar sınanır (III.A.5.1).

SPP, conduct'tan önce bir yerel piyasa gücü kapısı koyar (§8.2.2.7). Kaynak bağlayıcı bir FCA'da olmalı veya bağlayıcı kısıtta Resource-to-Load Distribution faktörü −%5 ya da altında olmalı. Ya da bağlayıcı bir Reserve Zone'da veya Local Reliability Issue için devreye alınmış olmalı. Bu son durumda impact testi yoktur: \$25 ve üstü teklif, Mitigated Offer'ın %10 üstüyle sınırlanır (§8.2.2.3(4)). Impact testi make-whole ödemesinin (maliyeti tamamlayan ödeme) \$25/MWh artmasıyla da kalınabilir.

::: dikkat
SPP'nin v120a metni (2026-10-16), FERC onayı ve uygulama bekleyen bir redline taşır: RR695. Yürürlükteki v121'de (2026-11-03) bu metin yoktur. Redline conduct eşiğini oranın ya da sabit tutarın büyüğü yapar: FCA dışında $\max(0.25R,5)$, FCA'da $\max(0.175R,3.72)$. \$25 muafiyetini de siler. FCA dışında \$16 reference ve \$24 teklif alın. Bugün teklif muaftır, çünkü \$25'in altındadır. Redline ile çizgi \$21 olur ve teklif conduct'tan kalır. \$55'te bir şey değişmez.
:::

### Piyasalar nasıl ayrılır

| Piyasa | Test | Conduct | Impact | Sonuç teklifi |
|---|---|---|---|---|
| PJM | Yapısal, TPS | Yok | Yok | Piyasa bazlı teklif ile maliyet + min(%10, \$100) içinden ucuzu |
| MISO geniş | Davranış | %300 veya \$100, küçüğü. \$25 altı muaf | %200 veya \$100, küçüğü | Default Offer |
| MISO dar | Davranış | $T^{NCA}$ | $T^{NCA}$ | Default Offer |
| NYISO | Davranış | %300 veya \$100, küçüğü. \$25 altı muaf. Start-up %200 | %200 veya \$100, küçüğü | Reference level |
| NYISO Constrained Area | Davranış | $T^{NY}$. Start-up %50 | $T^{NY}$ | Reference level |
| SPP | Kapı + davranış | %25, FCA %17.5. \$25 altı muaf | \$25 | Mitigated Offer |
| ISO-NE genel | Pivotal + davranış, yalnız RT | %300 veya \$100, küçüğü. \$25 altı muaf | %200 veya \$100, küçüğü | Reference level ile teklifin küçüğü |
| ISO-NE constrained | Davranış | %50 veya \$25, küçüğü | %50 veya \$25, küçüğü. DA: düğüm eksi Hub | Reference level ile teklifin küçüğü |
| ERCOT | İki adımlı çözüm | Yok | Yalnız rekabetçi olmayan kısıt bağlıyken | İlk geçiş fiyatı ile mitigated offer cap'in büyüğü |

CAISO'nun yerel azaltımı dışarıda kaldı, çünkü kural metni okunmadı. ERCOT satırı 2026-12-01 tarihli Nodal Protocols'e (§4.4.9.4.1, §6.5.7.3(14)) ve monitörün Haziran 2026 raporuna dayanır.

## Örnek

### Gazdan maliyet bazlı teklife

::: ornek
**Örnek.** TETCO-M3 fiyatı ve PJM Western Hub fiyatı gerçektir: EIA'nın 2026-12-23 tarihli günlük tablosu, Mid-Atlantic satırı. Kalan girdiler temsilîdir.

Birim 300 MW'ta 2,220 MMBtu/h, 700 MW'ta 4,900 MMBtu/h yakıyor. $PF$ 1.02. Gaz \$1.22/MMBtu, teslim maliyeti \$0.30/MMBtu. Maintenance \$2.00/MWh, operating \$0.50/MWh.

1. Incremental heat rate: $(4900-2220)/(700-300)=6.70$ MMBtu/MWh. Tam yükte ortalama heat rate 7.00'dır. No-load yakıtı düştüğü için incremental olan daha küçüktür.
2. $PF$ düzeltmesi: $6.70\times 1.02=6.834$ MMBtu/MWh.
3. Teslim yakıt: $1.22+0.30=1.52$ \$/MMBtu.
4. Yakıt kısmı: $6.834\times 1.52=10.3877$ \$/MWh.
5. $IC=10.3877+2.50=12.8877$ \$/MWh.
6. Adder: $\min(1.2888,\ 100)=1.2888$ \$/MWh.
7. Maliyet bazlı teklif: $12.8877+1.2888=14.18$ \$/MWh.

Western Hub \$28.17 iken $IC$ üzerinden marj \$15.28/MWh, start maliyeti öncesi. Adder'lar iki kez sayılsaydı $IC$ \$15.39 çıkardı. Aynı birim gaz \$10.00/MMBtu iken $IC$ \$72.89, teklif \$80.18 verir. Gaz \$100.00 iken $IC$ \$687.95, teklif \$756.75 olur.
:::

### Yüzde 10 kuralı ve manuelin kendi birimi

::: ornek
**Kural tablosu, temsilî değerler.**

| $IC$ (\$/MWh) | Adder (\$/MWh) | Teklif (\$/MWh) | Hangi sınır bağlar |
|---:|---:|---:|---|
| 30.00 | 3.00 | 33.00 | %10 |
| 142.10 | 14.21 | 156.31 | %10 |
| 1,000.00 | 100.00 | 1,100.00 | İkisi eşit |
| 1,500.00 | 100.00 | 1,600.00 | \$100 |
| 1,950.00 | 50.00 | 2,000.00 | \$2,000 |
| 2,300.00 | 0.00 | 2,300.00 | $IC>2000$, LMP'ye en çok \$2,000 |

**M15 Attachment B.2, manuelin kendi birimi.** Eğri $(2\times 0.00156391\times MW+9.6894)\cdot PF\cdot(TFRC+VOM)$. 50 MW'ta parantez $9.8458$ eder. Manuelin tablosundan $PF\cdot(TFRC+VOM)=11476/795.12=14.433$ çıkar. Çarpım \$142.10/MWh'tir ve manueldeki değerle aynıdır. 50 ile 160 MW arasındaki blok için tablo $(27381-11476)/(160-50)=144.59$ verir, bu da manuelle aynıdır. Yüzde 10 adder'la 142.10, \$156.31 olur.
:::

### TPS, adım adım

::: ornek
**Örnek, temsilî rakamlar.** Bir kısıt 60 etkin MW rahatlama istiyor. $SMP$ \$30/MWh. Maliyetler, birimlerin maliyet bazlı teklifleridir.

| Sahip | MW | Maliyet (\$/MWh) | dfax | Etkin MW | Effective Cost | Kümülatif |
|---|---:|---:|---:|---:|---:|---:|
| C | 100 | 60 | 0.30 | 30.0 | 100.00 | 30.0 |
| F | 40 | 60 | 0.25 | 10.0 | 120.00 | 40.0 |
| A | 200 | 70 | 0.30 | 60.0 | 133.33 | 100.0 |
| D | 80 | 66 | 0.25 | 20.0 | 144.00 | 120.0 |
| B | 150 | 75 | 0.30 | 45.0 | 150.00 | 165.0 |
| E | 60 | 69 | 0.25 | 15.0 | 156.00 | 180.0 |
| A | 100 | 90 | 0.30 | 30.0 | 200.00 | 210.0 |

1. Satır kurma: C için etkin MW $100\times 0.30=30$, Effective Cost $(60-30)/0.30=100$. G sahibinin 100 MW'lık birimi dfax 0.02 ile %3 kesiminin altında kalır ve sayılmaz.
2. Takas: kümülatif 60 MW'a A'nın ilk satırında ulaşır. Cost-based clearing price 133.33.
3. Elek: $1.5\times 133.33=200.00$. A'nın ikinci satırı tam 200.00'dadır ve girer, çünkü kural "eşit olan dahil" der. Girmeseydi A'nın arzı 60 etkin MW kalırdı.
4. Sahip toplamları: A 90, B 45, C 30, D 20, E 15, F 10. Toplam 210. İlk ikisi çıkınca 75 kalır.
5. Test:

| $j$ | Hesap | $RSI3_j$ | Sonuç |
|---|---|---:|---|
| C | $(210-90-45-30)/60$ | 0.750 | Kalır |
| D | $(210-90-45-20)/60$ | 0.917 | Kalır |
| E | $(210-90-45-15)/60$ | 1.000 | Kalır |
| F | $(210-90-45-10)/60$ | 1.083 | Geçer |

A, B, C, D ve E teklif sınırına girer. F girmez. E tam 1.000 ile kalır, çünkü kural "küçük veya eşit" der. Aynı arzla kısıt 45 etkin MW isteseydi en küçük $RSI3$ 1.000 çıkardı ve yalnız A, B ve C kalırdı. 80 etkin MW isteseydi F dahil herkes kalırdı (0.812).
:::

### Yük cebinde fiyat etkisi

::: ornek
**Örnek, temsilî rakamlar.** Üç baralı, eşit empedanslı ağ. Hat limitleri: 1-3 hattı 200 MW, 2-3 hattı 150 MW, 1-2 hattı pratikte sınırsız. Yük: bara 2'de 100 MW, bara 3'te 380 MW. Üretim: bara 1'de 500 MW \$20'dan, bara 2'de 300 MW \$40'tan, bara 3'te cep birimi C, 150 MW, gerçek maliyet \$55. Her sonuç LP ile çözüldü ve LMP'ler yükü ±0.01 MW oynatarak sonlu farkla doğrulandı.

| Durum | C teklifi | Üretim 1 / 2 / 3 (MW) | LMP 1 / 2 / 3 (\$/MWh) | Yük faturası (\$/h) | C kârı (\$/h) |
|---|---:|---:|---:|---:|---:|
| Teklif olduğu gibi | 300.00 | 250 / 200 / 30 | 20 / 40 / 300 | 118,000 | 7,350 |
| Azaltım yok, \$150 teklif | 150.00 | 250 / 200 / 30 | 20 / 40 / 150 | 61,000 | 2,850 |
| PJM, TPS kaldı, maliyet + %10 | 60.50 | 250 / 200 / 30 | 20 / 40 / 60.50 | 26,990 | 165 |
| Reference level | 55.00 | 350 / 0 / 130 | 20 / 37.50 / 55 | 24,650 | 0 |

Fatura $100\times 40+380\times 300=118{,}000$ dolardır. C yalnız 30 MW üretir, ama fiyatı bara 3'teki 380 MW'ın tamamına yazar. \$60.50 durumuna göre yük \$91,010 fazla öder. C'nin kârı bu farkın yalnız \$7,185'ini alır. Kalan \$83,825 tıkanıklık rantına gider, çünkü üretim ve dağıtım iki durumda aynıdır ve yalnız fiyat değişir.

Dağıtım \$60'ta sıçrar. 2 numaralı birimden 200 MW alıp 1 ve 3 numaralılara 100'er MW vermek toplam maliyeti $100c-6000$ dolar değiştirir. Bu ifade $c=60$'ta sıfırdır. Bu yüzden \$60.50 fiyatı indirir ama dağıtımı değiştirmez, \$55 ise ikisini de değiştirir. Gerçek maliyetle ölçülünce ilk dağıtım \$14,650/h, ikincisi \$14,150/h tutar. Yani %10 adder bu örnekte fiyatın yanında \$500/h verimlilik kaybı da bırakır.
:::

### Aynı cep, conduct ve impact

::: ornek
**Örnek, temsilî rakamlar.** Yukarıdaki cep, reference \$55. Testten kalmak, çizgiyi aşmak demektir. $LMP^{mit}=55$. Impact, $LMP^{as}-55$ ile ölçülür: \$300 teklifte 245, \$150 teklifte 95.

| Kural | Teklif | Conduct çizgisi | Conduct | Impact çizgisi | Impact | Sonuç | Bara 3 LMP |
|---|---:|---:|---|---:|---|---|---:|
| MISO geniş, NYISO, ISO-NE genel | \$300 | \$155 | Kalır | \$100 | Kalır | \$55'e iner | \$55.00 |
| MISO geniş, NYISO, ISO-NE genel | \$150 | \$155 | Geçer | \$100 | Geçer | Durur | \$150.00 |
| ISO-NE constrained | \$300 | \$80 | Kalır | \$25 | Kalır | \$55'e iner | \$55.00 |
| ISO-NE constrained | \$150 | \$80 | Kalır | \$25 | Kalır | \$55'e iner | \$55.00 |
| SPP, FCA dışı | \$300 | \$68.75 | Kalır | \$25 | Kalır | \$55'e iner | \$55.00 |
| SPP, FCA dışı | \$150 | \$68.75 | Kalır | \$25 | Kalır | \$55'e iner | \$55.00 |
| SPP, FCA | \$150 | \$64.63 | Kalır | \$25 | Kalır | \$55'e iner | \$55.00 |

ISO-NE satırları gerçek zaman içindir ve genel olanlar kaynağın pivotal olduğunu varsayar. SPP satırları kaynağın yerel piyasa gücü kapısından geçtiğini varsayar.

MISO'da $T^{NCA}$ için: Net Annual Fixed Cost \$75,000/MW-yıl ve 1,500 kısıtlı saat, eşik \$50/MWh verir. 2,000 saatlik üst sınırda eşik \$37.50/MWh'tir. Saat 4,000 olsa da eşik \$37.50'de kalır.

NYISO'da $T^{NY}$ için: ortalama fiyat \$50 ve 1,500 kısıtlı saat, $0.02\times 50\times 8760/1500=5.84$ \$/MWh verir. 300 saatte eşik \$29.20/MWh'tir. Yukarıdaki NYISO satırında duran \$150 teklif iki durumda da kalırdı.
:::

::: dikkat
\$150 teklif MISO'nun geniş testinden geçer. Bu bir açık değil, tasarımın payıdır: geniş alanda birim referansın \$100 üstünü süresiz taşıyabilir. PJM pivotal satıcıya bu payı vermez, ama pivotal olmayan satıcıya tavana kadar yer bırakır. Aynı cepte \$300 teklif PJM'de \$60.50'ye, MISO'da \$55'e iner. \$150 teklif MISO'nun geniş testinde durur, ISO-NE constrained area'da \$55'e iner. Bir azaltım eşiği konuşulurken önce hangi piyasa ve hangi alan olduğu sorulmalıdır.
:::

## Veride nerede görürsün

::: veri
Azaltım kararı birime özeldir ve bu ders onun için açık bir feed bulamadı. Fuel Cost Policy kamuya değil, PJM'e ve monitöre gider. Dışarıdan görülen şey maskeli teklifler, fiyatın sonucu ve monitör özetleridir.

| Sonuç | Sistem | Rapor veya feed | Alan ve gecikme |
|---|---|---|---|
| PJM Regulation TPS sonucu | Markets Gateway | Regulation Award sekmesi | `TPS Result` kolonu. Yalnız katılımcı görür |
| PJM dfax kesimi | PJM web sitesi | Rapor adına bakılmadı | %3'ten farklı değer kullanıldığında yayımlanır (OA §6.4.1(f)) |
| PJM teklifleri | Data Miner 2 | `energy_market_offers` | Yaklaşık dört ay gecikmeli, maskeli (OA §18.17.1(e)) |
| PJM fiyat etkisi | Data Miner 2 | `da_hrl_lmps`, `rt_fivemin_hrl_lmps` | Energy, congestion ve loss kolonları, `pnode_id` bazında |
| PJM yerel piyasa gücü payı | IMM | State of the Market, Section 3 | Metin ve tablolar |
| MISO teklifleri | MISO Market Reports | `_da_co.zip`, `_rt_co.zip` | 90 gün, maskeli birim kodları |
| SPP teklifleri | `Markets/HistoricalOffers/` | `DA-ENERGY-OFFERS`, `RTBM-ENERGY-OFFERS` | 90 gün, maskeli `RCode` |
| ISO-NE teklifleri | ISO Express | `hbdayaheadenergyoffer` | 3 ile 4 ay, maskeli Asset ID |
| NYISO teklifleri | NYISO bid data | Dosya yoluna bakılmadı | 3 ay, teklif sahibinin adı verilmez (MST §6.3) |
| ERCOT kısıt rekabetçiliği | Public API | `/np6-86-cd/shdw_prices_bnd_trns_const` | `CCTStatus`, SCED başına |
| ERCOT teklifleri | ERCOT | NP3-966-ER, NP3-965-ER | 60 gün, isimli kaynak |
| Gaz ve Hub referansı | EIA | Daily Prices | TETCO-M3, PJM Western Hub |

Monitörlerin ölçtüğü oranlar: PJM'de yerel piyasa gücü taşıyan marjinal birim aralıklarının %17.1'inde pozitif markup vardı (2025). Yani oralarda maliyet bazlı teklif kullanılmadı. Bir LMP tam \$55 gibi bir reference'a oturuyorsa bu dışarıdan azaltım gibi görünür, ama kanıt değildir. Birim gerçekten o maliyetle teklif vermiş olabilir.
:::
