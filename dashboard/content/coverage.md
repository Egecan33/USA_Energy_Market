# Hesap Kapsamı

Bu dosya 10 ile 16 arasındaki notların ABD piyasasını işleyen her bölümünü bir derse bağlar.
Sahibin isteği "bütün innerworkings ve hesaplamaları" olduğu için hiçbir ABD hesabı sessizce
atılmadı. Yalnız ABD dışını anlatan bölümler müfredatın dışındadır ve burada satırı yoktur.
Satırlar `tracks.yaml` içindeki `notes` alanıyla birebir eşleşir. Notlar değişirse ikisi
birlikte güncellenir.

Notlar `data/research_notes/EPTR benzeri ABD veri sistemleri/` altındadır. Durum 2026-11-01
tarihli notlara göredir.

## Özet

10 ile 16 arasındaki notlarda bu dosyanın izlediği 216 bölüm var. 165'i hesap, 51'i bağlam.
165 hesabın hepsi en az bir derse bağlı.

| Not | Bölüm | tam | kısmi | yapı | bağlam |
|---:|---:|---:|---:|---:|---:|
| 10 | 21 | 18 | 2 | 0 | 1 |
| 11 | 37 | 22 | 2 | 3 | 10 |
| 12 | 23 | 18 | 1 | 1 | 3 |
| 13 | 31 | 15 | 6 | 1 | 9 |
| 14 | 35 | 21 | 4 | 0 | 10 |
| 15 | 27 | 16 | 4 | 0 | 7 |
| 16 | 42 | 28 | 3 | 0 | 11 |
| Toplam | 216 | 138 | 22 | 5 | 51 |

Durumların anlamı:

- **tam**: Kural metni okundu. Formül ve çalıştırılmış örnek notta var. Ders doğrudan işler.
- **kısmi**: Formül notta var, ama kural metninin bir bölümü okunamadı, kaynak ikincil ya da bir
  girdi varsayım. Ders sınırı `dikkat` kutusunda söyler.
- **yapı**: Doğrulanmış formül yok. Ders doğrulanan yapıyı verir, denklemi kural gibi yazmaz.
- **bağlam**: Hesap değil. Kod, erişim kaydı, tarih ya da karşılaştırma tablosu. Ders bunları
  kaynak olarak kullanır.

"tam" dersin `dogrulandi` olduğu anlamına gelmez. `dogrulandi` için ders yazarı formülü birincil
belgeyle yeniden karşılaştırır. E01, A1, D3 gibi etiketler notlardaki örnek kodlarının adıdır.

## Derste Kesin Bilgi Olarak Verilmeyenler

Hiçbir ABD hesabı dersin dışında kalmadı. Şu beş şey ise bilerek kural ya da sonuç gibi yazılmaz:

1. **ERCOT hub ve Load Zone fiyatındaki bara ağırlıkları.** Okunmadı. 15 dakikalık denklemin kendisi
   artık kesindir: `uzlasma-araligi` ve `hub-bolge-fiyati` onu Nodal Protocols §6.6.1.1 ve
   §6.6.3.1(4)'ten verir (2026-12-01 metni). Not 10'daki E06 örneğinin hub ve zone satırları
   yalnız temsilîdir.
2. **Bellekten yazılmış ERCOT ve CAISO ayrıntıları.** Set Point Deviation toleransı,
   `RUCMWAMT`, CAISO charge code 6011, tarife §11.8 ve §11.23. Notlar bunları doğrulanmadı diye
   işaretliyor. 2026-12-28'deki okuma bu maddeleri kapsamadı. Kendi metinleri okununca derse girer.
3. **FTR Round 4 dual mutabakatı.** Marjinal değer çarpı limit toplamı yaklaşık $4,921 milyon, net
   gelir yaklaşık $931 milyon. Not farkı açıklayamadı, bu yüzden hesap olarak verilmez.
4. **ELCC tam ölçekli koşusu.** Not onu PJM'in kopyası olmadığını göstermek için tutuyor.
   `lole-elcc` mini sistemi işler, tam ölçekli koşuyu uyarı olarak anar.
5. **IMM Tablo 4-13'ün maksimum sütunu.** RTO deviation maksimumu kendi ortalamasının altındadır,
   Q3 2026 raporunda da öyledir (Tablo 4-15). Dersler yalnız ortalamaları kullanır.

## Notların Desteklemediği Yerler

Bunlar ders yazarlarının boşluk olarak bırakacağı, varsayımla doldurmayacağı konulardır.

- **ERCOT.** Nodal Protocols'ün 2, 4 ve 6. bölümleri 2026-12-28'de okundu (gerçek zaman fiyatı, RDPA,
  AORDC, rezerv takası). Kalan eksikler: hub ve Load Zone bara ağırlıkları, base point sapma bedeli, RUC tutarları,
  CRR §7 formülleri, son μ ve σ'nın sayıları, day-ahead AS ödülünü ödeyen bölüm. Uzlaştırma takvimi 9. bölümden okundu.
- **CAISO.** Tarifenin ve BPM'lerin yalnız şu parçaları 2026-12-28'de okundu: teklif tavanları ve tabanı,
  gaz endeksi (Appendix A, Section 30 ve 39), day-ahead saatleri (Appendix A, BPM for Market Instruments v96).
  Kalan eksikler: IFM, RUC ve HASP sırası, LMP'nin GHG bileşeni, bid cost recovery, rezerv eğrileri,
  convergence bid, CRR, mileage, LMPM, EDAM'ın etkisi.
- **Kaliforniya RA.** CPUC belgeleri açılmadı, bilgiler CEC raporu, meclis analizleri ve bir CAISO görüşünden.
  Eksik: depolamanın Slice of Day'de nasıl sayıldığı (Hesap 3.6).
- **NYISO.** Tarife okundu, manueller ve canlı veri yok. Eksikler: RTC çalışma sıklığı, dinamik
  tolerans, ICAP Manual, Mayıs ve Haziran 2026 ICAP eğri değerleri. Yayımlanan tıkanıklık sütununun ters
  işareti artık boşluk değil: NYISO LBMP sunumunda yazar (s. 8, 32), EIA'in bölge fiyatı dosyalarında sınandı.
- **ISO-NE.** III.14 (regülasyon) okunmadı. Ek A (azaltım) 2026-12-28'de okundu, `piyasa-gucu` kullanır. CAR-SA öneridir.
- **SPP.** Boşluk kalmadı: TCR ve ARR kuralları Protocols 121 §5 ve Settlements Calculation Guide 3.1'den, `sft-muzayede`
  ve `arr-fonlama` derslerinde.
- **PJM.** Manual 21B okunmadı. Kayıp duyarlılığının denklemi PJM manuellerinde yok, yalnız sözle anlatılır;
  `marjinal-kayip` denklemi piyasa izleyicisinin 2011 metninden verir. BORCA `uplift-mantigi` dersinde (M11 Rev. 138 §2.14),
  yıl sonu FTR uplift'i `artik-paralar` dersinde (M28 Rev. 105 §8.4.4).
  Bir çelişki notta açık: §5.10 nokta 2.
- **MISO.** Schedule 29A. Module E-1 2026-12-28'de okundu, `miso-pra` kullanır.
- **Gaz.** CME Bölüm 220'nin ve S&P index kılavuzunun güncel metni (dersler CFTC'nin yayımladığı
  2007-2016 tarihli metinlere dayanır), Kaliforniya OFO kuralları. Boru hattı kuralları dört Kinder Morgan tarifesinden
  geliyor, ulusal kural değil. Gerçek NYMEX eğrisi ve LNG charter oranları yok.
- **Riskten korunma.** CME kitabı, ICE marj kuralları, likidite rakamları, güncel PPA fiyatları.
  PPA kaynakları hukuk bürosu ve uygulamacı yazıları.
- **Tarife.** MISO, SPP, NYISO ve CAISO iletim bedeli formülleri, NARUC kılavuzu, ERCOT 12CP için
  PUCT emri (T&D World 2026-12-17'de kabul edildiğini yazıyor; 2026-12-28'de ercot.com'da resmi metin bulunamadı).
  Dersler 12CP'yi öneri metnine göre anlatır.
- **Veriye dokunma.** 2026-11-01'de bu ağdan PJM API ve ERCOT 403 döndü, CAISO ve NYISO DNS'te
  kaldı, `portal.spp.org` zaman aşımına uğradı. MISO açık dosyaları ve ISO-NE CSV çalıştı.
  Dersler komutu çalışmış gibi anlatmaz, hangi host'un test edildiğini ve sonucunu yazar.

## 10-calc-clearing-lmp.md

| Bölüm başlığı | Ders | Durum | Not |
|---|---|---|---|
| Calculation 1. SCUC, security-constrained unit commitment | `scuc-sced` | tam | E01 |
| Calculation 2. SCED, security-constrained economic dispatch | `scuc-sced` | tam | E01 |
| Sequence of runs | `piyasa-takvimi` | kısmi | ERCOT saatleri Nodal Protocols §4.5.1 ve §4.5.2'den (2026-12-01), CAISO saatleri tarife Appendix A ve BPM'den (2026-12-28'de okundu). CAISO'nun RUC ve HASP sırası istemci kodundan |
| Calculation 3. LMP from dual variables, with congestion | `lmp-bilesenleri`, `lmp-dogrulama` | tam | E02, canlı kontrol E13. ERCOT ve CAISO referans kuralı okunamadı |
| Calculation 4. Marginal losses and the loss surplus | `marjinal-kayip` | tam | E03. PJM'in ceza faktörü denklemi piyasa izleyicisinin Technical Reference metninden (2011), MISO, SPP ve NYISO kendi metninden |
| Calculation 5. Congestion surplus and two-settlement dollars | `iki-asamali-uzlasma`, `artik-paralar` | tam | E04. Rant kısmı `artik-paralar`, dolar hesabı `iki-asamali-uzlasma` |
| Calculation 6. Hub price | `hub-bolge-fiyati` | tam | E05 |
| Calculation 7. Load zone and load-weighted aggregate | `hub-bolge-fiyati` | tam | E05. PJM bölge ağırlıkları M28 Rev. 105 §3.7'den |
| Calculation 8. Hourly real-time price from 5-minute prices | `hub-bolge-fiyati`, `lmp-dogrulama` | tam | ISO-NE 1.207 noktada canlı doğrulandı |
| Calculation 9. ERCOT real-time prices: what is confirmed | `hub-bolge-fiyati` | kısmi | Resource Node fiyatı ve sayaç fiyatı Nodal Protocols §6.6.1.1 ve §6.6.3.1(4)'ten (2026-12-01), formüller `uzlasma-araligi` dersinde. E06 örneği notta, 2026-12-28'de bu metne göre düzeltildi, derste yok. Hub ve Load Zone bara ağırlıkları okunmadı |
| Calculation 10. Fast-start pricing: integer relaxation and composite offers | `pricing-run` | tam | E07, lab `fast-start`. CAISO'da fast-start fiyatlaması yok (2026-06, iki ikincil kaynak). ERCOT kuralı okunamadı |
| Calculation 11. ELMP, and ex-ante against ex-post prices | `pricing-run` | tam | E07, MISO canlı karşılaştırma |
| Calculation 12. Lost opportunity cost credits | `kayip-firsat` | tam | E07 ve M28 §5.2.9 |
| Calculation 13. Co-optimized reserves and shortage pricing | `ortak-optimizasyon` | tam | E08, lab `rezerv-kitlik` |
| Calculation 14. Offer caps | `teklif-siniri-negatif` | tam | E09. ERCOT ve CAISO tavan ile tabanları 2026-12-28'de okundu (Protocols Section 4 ve 6, tarife Appendix A ve Section 39) |
| Calculation 15. Cost-based offers | `piyasa-gucu` | tam | E09, PJM M15 Rev. 50 Ek B.2 (2026-12-01). ERCOT'un mitigated offer cap formülü Nodal Protocols §4.4.9.4.1'den (2026-12-01) |
| Calculation 16. Three pivotal supplier test (PJM) | `piyasa-gucu` | tam | E10 |
| Calculation 17. Conduct and impact tests | `piyasa-gucu` | tam | E10. ISO-NE Ek A 2026-12-28'de okundu. CAISO LMPM okunamadı |
| Calculation 18. Negative LMP | `teklif-siniri-negatif` | tam | E11, lab `lmp-3bara` ikinci örnek |
| Calculation 19. The same case under single-zone clearing with redispatch | `nodal-tek-fiyat` | tam | E12. Redispatch formülü ve dolar örneği, LMP'nin neye karşı kazandığını gösterir |
| What changed in 2025 and 2026? | `scuc-sced` | bağlam | Tarih tablosu, hesap değil. İlgili derslerde tarihli kaynak olur |

## 11-calc-settlement-uplift.md

| Bölüm başlığı | Ders | Durum | Not |
|---|---|---|---|
| Calculation 1.1: generator | `iki-asamali-uzlasma` | tam | A1, A4, lab `iki-uzlastirma`. ERCOT satırı Nodal Protocols §4.6.2 ve §6.6.3'ten (2026-12-01). CAISO kural metni okunamadı |
| Calculation 1.2: load-serving entity (LSE) | `iki-asamali-uzlasma` | tam | A2, laboratuvarda yok, derste elle işlenir |
| Calculation 1.3: virtual trader | `sanal-islemler` | tam | A3 |
| Calculation 1.4: CAISO Western EIM resource, three layers of imbalance | `uzlasma-araligi` | kısmi | H. Kural BPA'nın 2025-10-01'den beri geçerli tarife cetvelinden (BP-26, IV.A-B), örnek BPA 2018'den. CAISO tarifesi okunamadı |
| Code and output for Question 1 | `iki-asamali-uzlasma`, `uzlasma-araligi`, `sanal-islemler` | bağlam | Kod ve çıktı, örneklerin ham kaydı |
| Calculation 2.1: five-minute settlement against hourly integration | `uzlasma-araligi` | tam | B1, B2 |
| Calculation 2.2: ERCOT 15-minute interval | `hub-bolge-fiyati`, `uzlasma-araligi` | kısmi | `uzlasma-araligi` formülü Nodal Protocols §6.6.1.1 ve §6.6.3'ten verir (2026-12-01). B3 örneği 2026-12-28'de düzeltildi: sayaçtaki üretim, en az 0.001 MW sayılan base point × saniye ile ağırlıklı fiyat alır. Hub ve Load Zone fiyatının kuruluşu işlenmedi |
| Code and output for Question 2 | `uzlasma-araligi` | bağlam | Kod ve çıktı, örneklerin ham kaydı |
| Calculation 3.1: SPP Uninstructed Resource Deviation (URD) | `talimat-sapmasi` | tam | C1. Muafiyetler Attachment AE §6.4.1.1'den, SPP'nin ER24-1754 başvurusundaki metin (2024-04-15). Sonraki değişiklikler kontrol edilmedi |
| Calculation 3.2: MISO excessive and deficient energy | `talimat-sapmasi` | tam | C2 |
| Calculation 3.3: NYISO persistent undergeneration and Compensable Overgeneration | `talimat-sapmasi` | tam | C3. Dinamik tolerans okunamadı, örnek yalnız %3 |
| Calculation 3.4: PJM and ISO-NE: no penalty, but the MWh join the uplift allocation | `talimat-sapmasi` | tam | C4 |
| ERCOT and CAISO: what the evidence supports | `talimat-sapmasi` | yapı | Örnek yok, çünkü doğrulanmış formül yok |
| The same miss under every rule | `talimat-sapmasi` | tam | C5, karşılaştırma tablosu |
| Code and output for Question 3 | `talimat-sapmasi` | bağlam | Kod ve çıktı, örneklerin ham kaydı |
| Scale, for orientation | `uplift-mantigi` | bağlam | Ölçek tablosu |
| Calculation 4.1: PJM operating reserve credit and charge | `uplift-mantigi` | tam | D1, D2, D6, lab `uplift-makewhole` |
| Calculation 4.2: PJM lost opportunity cost and fast-start pricing | `pricing-run`, `kayip-firsat` | tam | D3, D4 |
| Calculation 4.3: MISO Revenue Sufficiency Guarantee (RSG) | `uplift-isolar` | tam | D9. RT_ASOF ödeme ölçütleri işlenmedi |
| Calculation 4.4: ISO-NE Net Commitment Period Compensation (NCPC) | `uplift-isolar` | tam | D8 |
| Calculation 4.5: NYISO Bid Production Cost Guarantee (BPCG) and Day-Ahead Margin Assurance (DAMAP) | `uplift-isolar` | tam | D8 |
| Why the netting window matters | `uplift-mantigi` | tam | D5, lab `uplift-makewhole` |
| Calculation 4.6: SPP make-whole payments and distribution | `uplift-isolar` | tam | D10 |
| Calculation 4.7: ERCOT RUC make-whole and clawback | `uplift-isolar` | yapı | D7. Yalnız yapı, Protokol formülü doğrulanmadı |
| CAISO bid cost recovery | `uplift-isolar` | yapı | Formül yok, BPA dosyalarının söyledikleri verilir |
| Code and output for Question 4 | `uplift-mantigi`, `uplift-isolar`, `kayip-firsat` | bağlam | Kod ve çıktı, örneklerin ham kaydı |
| Calculation 5.1: congestion rent and FTR funding | `artik-paralar`, `arr-fonlama` | tam | E1, E2 |
| Calculation 5.2: balancing congestion | `artik-paralar` | tam | E3. Yalnız PJM ve ISO-NE tarafı |
| Calculation 5.3: marginal loss surplus | `marjinal-kayip`, `artik-paralar` | tam | E5. MISO DA_OCL işareti çalıştırılmadı |
| Calculation 5.4: revenue neutrality and residuals | `artik-paralar` | tam | E6 |
| Code and output for Question 5 | `artik-paralar` | bağlam | Kod ve çıktı, örneklerin ham kaydı |
| Calculation 6.1: timeline by ISO | `uzlasma-takvimi` | tam | G. ERCOT takvimi Nodal Protocols Section 9'dan (2026-12-01), CAISO takvimi tarife Section 11'den (2026-07-22). CAISO'nun sayaç ve itiraz süreleri BPA'dan |
| What changed in 2025 and 2026 | `uzlasma-takvimi` | bağlam | Tarih tablosu |
| Code and output for Question 6 | `uzlasma-takvimi`, `lmp-dogrulama` | bağlam | Kod, çıktı ve canlı dosya testleri |
| Calculation 7.1: the same plant, the same deviation | `iki-asamali-uzlasma` | tam | F. Yalnız PJM tarafı: sapma payı ve ρ, lab `iki-uzlastirma` |
| Why no k: the evidence | `talimat-sapmasi` | bağlam | Order 890 ve pro forma OATT Schedule 4 ve 9 bantları |
| Code and output for Question 7 | `iki-asamali-uzlasma` | bağlam | Kod ve çıktı. Yalnız PJM tarafı kullanılır |

## 12-calc-reserves-scarcity-as.md

| Bölüm başlığı | Ders | Durum | Not |
|---|---|---|---|
| Calculation 1.1: the ORDC price adders (ERCOT, 2014 to 2025-12-05, now retired) | `ercot-kitlik` | kısmi | 2013 ERCOT makalesi ve izleyici raporları. X 2022-01-01'den kural 2025-12-05'te kalkana kadar 3,000 MW, VOLL $5,000 (ERCOT metodolojisi §4.1 ve §4.2). Adder formülü 2013 makalesinden, son protokolden değil. ERCOT son μ ve σ'yı yalnız grafik olarak veriyor |
| Calculation 1.2: ASDC shortage prices under real-time co-optimization (ERCOT, from 2025-12-05) | `ercot-kitlik` | tam | E4. Eğri, taban ve tavan Nodal Protocols §4.4.12 ve §6.5.7.3(14)(d)'den (2026-12-01). AORDC değerleri formülden yeniden hesaplandı |
| Calculation 1.3: settlement after RTC, and the Reliability Deployment Price Adder | `ercot-kitlik` | tam | Formül Nodal Protocols §6.7.2.2'den, RDPA §6.5.7.3.1(2)'den, yük payı §6.7.3'ten (2026-12-01). Day-ahead bacağı izleyici raporuna dayanıyor |
| Calculation 2.1: PJM reserve penalty factors and shortage LMP | `ceza-faktorleri` | tam | E5 |
| Calculation 2.2: MISO ORDC and the other reserve demand curves | `rezerv-egrileri` | tam | Tarife Schedule 28 (46.0.0, 2026-08-04) 2026-12-28'de okundu. Tarifede LOLP tablosu yok, eğri MISO'nun başvurusundaki grafikte |
| Calculation 2.3: NYISO operating reserve demand curves and cascading | `rezerv-egrileri` | tam | NYISO MST |
| Calculation 2.4: ISO-NE reserve constraint penalty factors, capacity performance and DASI | `ceza-faktorleri`, `performans-cezalari` | tam | RCPF, performans ve DASI |
| Calculation 2.5: SPP scarcity pricing | `rezerv-egrileri` | tam | SPP Protocols |
| Calculation 2.6: CAISO, what could and could not be confirmed | `rezerv-egrileri` | yapı | CAISO doğrulanamadı, yalnız genel kural |
| What changed in 2025 and 2026 | `ceza-faktorleri` | bağlam | Tarih tablosu |
| Live endpoint tests, 2026-11-01 | `rezerv-egrileri` | bağlam | Erişim kaydı |
| Calculation 3.1: the opportunity cost identity | `ortak-optimizasyon` | tam | E1, E2 MISO'nun yayımladığı örnekler, E3, lab `rezerv-kitlik` |
| A note on the limits of the identity | `ortak-optimizasyon` | tam | E3'ün iki rejimi |
| Calculation 4.1: the Order 755 requirement | `regulasyon-pjm` | tam | Kural, denklem değil |
| Calculation 4.2: PJM regulation today (Phase 1 rules, since 2025-10-01) | `regulasyon-pjm` | tam | E6. Ders 2026-12-28'de Phase 2 kurallarına geçti, Phase 1 tarih tablosunda |
| Calculation 4.3: the PJM redesign | `regulasyon-pjm` | tam | M11 Rev. 138, M12 Rev. 58, M28 Rev. 105, yürürlük 2026-12-01 |
| Calculation 4.4: NYISO regulation capacity and movement | `regulasyon-diger` | tam | NYISO MST |
| Calculation 4.5: MISO regulation and mileage | `regulasyon-diger` | tam | RDF güncel değeri bulunamadı |
| Calculation 4.6: SPP mileage | `regulasyon-diger` | tam | Protocols 121, Settlements Calculation Guide 3.1 ve Attachment AE 1.1 (tolerans %5) 2026-12-28'de okundu. Mileage make-whole anlatılır, hesabı işlenmez |
| Calculation 5.1: the billing unit effect and the net benefit condition | `talep-tarafi` | tam | Order 745 |
| Calculation 5.2: the monthly threshold | `talep-tarafi` | tam | SPP ve PJM eşikleri Ocak 2026 ile Ocak 2027 arası derste (Ocak 2027: SPP $55.56, PJM $19.80). MISO, NYISO ve ISO-NE değerleri yok |
| Calculation 5.3: paying and allocating demand response | `talep-tarafi` | tam | PJM M28 §11. CBL hesabı işlenmedi |
| Code | `ortak-optimizasyon`, `ercot-kitlik`, `ceza-faktorleri`, `regulasyon-pjm` | bağlam | lp_coopt.py ve arith.py, örneklerin ham kaydı |

## 13-calc-capacity-adequacy.md

| Bölüm başlığı | Ders | Durum | Not |
|---|---|---|---|
| Calculation 1.1: Reliability Requirement, IRM and FPR | `rpm-talep-egrisi` | tam | Gerçek 2029/30 parametreleri, 158712.4 MW |
| Calculation 1.2: Gross CONE, E&AS offset and Net CONE | `rpm-talep-egrisi` | tam | Gerçek 2029/30 parametreleri |
| Calculation 1.3: The VRR curve and the collar | `rpm-talep-egrisi` | tam | 35 yayımlanmış eğri yeniden üretildi, lab `vrr-egrisi`. §5.10 nokta 2 çelişkisi notta açık |
| Calculation 1.4: ICAP to Accredited UCAP | `lole-elcc` | tam | 459.0 MW UCAP. Manual 21B okunmadı |
| Calculation 1.5: Offer caps, ACR and Net ACR | `rpm-muzayede` | tam | ACR bileşenleri |
| Calculation 1.6: Auction clearing and locational prices | `rpm-muzayede` | tam | Küçük LP notun indirgemesi, PJM'in yayımladığı form değil |
| Calculation 1.7: What load pays | `rpm-muzayede` | tam | Yük faturası |
| Calculation 1.8: Capacity Resource Deficiency Charge | `rpm-muzayede` | tam | Eksiklik bedeli |
| Other PJM mechanics | `rpm-muzayede` | bağlam | Backstop tetikleri ve sonuç kontrolü |
| Code and output: PJM | `rpm-talep-egrisi`, `rpm-muzayede` | bağlam | d_pjm_rpm.py |
| Calculation 2.1: LOLE, LOLH, EUE and 1-in-10 | `lole-elcc` | tam | PJM 2029/30 dosyalarından yeniden üretildi |
| Calculation 2.2: ELCC class rating | `lole-elcc` | tam | 21 sınıf puanı yeniden üretildi |
| Code and output: ELCC | `lole-elcc` | bağlam | Mini sistem derste kullanılır. Tam ölçekli koşu yalnız uyarı olarak anılır |
| MISO | `miso-pra` | bağlam | Sonuç tablosu ve mevsim verisi |
| Calculation 3.1: Reliability-Based Demand Curve | `miso-pra` | tam | BPM-011 r35 (2026-10-01) ve Module E-1 §69A.7.1 (2026-03-01) |
| Calculation 3.2: PRA clearing, the ACP and accreditation | `miso-pra` | tam | Appendix M LP |
| Calculation 3.3: Capacity Deficiency Charge and RBDC Opt-Out | `miso-pra` | tam | BPM-011 §5.8 |
| NYISO | `nyiso-isone-kapasite` | bağlam | Bölge ve sonuç özeti, izleyici raporundan |
| Calculation 3.4: ICAP demand curve and monthly spot price | `nyiso-isone-kapasite` | kısmi | Tarife okundu, Yaz 2026 noktaları NYISO'nun 2026-06-22 modelinden, Mayıs ve Haziran için doğrulanmadı. ICAP Manual yok. P100 formülü notun cebiri, tarife ayrıca %35 ile %65 arası mevsim payı uygular |
| ISO-NE | `nyiso-isone-kapasite` | bağlam | CAR-PD kararı, 194 FERC ¶ 61,249 |
| Calculation 3.5: MRI demand curve and CAR-SA seasonal payment rates | `nyiso-isone-kapasite` | kısmi | MR1 III.13.2 2026-12-28'de okundu. CAR-SA hâlâ öneri |
| California | `muzayedesiz-yeterlilik` | bağlam | CEC raporu, meclis analizleri ve CAISO görüşü 2026-12-28'de okundu. CPUC kararları okunmadı |
| Calculation 3.6: Slice-of-day test | `muzayedesiz-yeterlilik` | yapı | Saatlik kural eyalet belgelerinden. Depolamanın nasıl sayıldığı yalnız danışman sunumundan, ders bu yüzden taslak. Örnek LP temsili |
| SPP | `muzayedesiz-yeterlilik` | bağlam | Attachment AA 2026-12-28'de okundu |
| Calculation 3.7: SPP requirement and deficiency | `muzayedesiz-yeterlilik` | kısmi | Attachment AA §5, §13, §14 okundu, CONE 139.85 $/kW-yr. Notun örneği eski %16 ile, tarife formüllü örnek derste |
| Code and output: other markets | `performans-cezalari`, `miso-pra`, `nyiso-isone-kapasite`, `muzayedesiz-yeterlilik` | bağlam | e_other_markets.py |
| Calculation 4.1: Shortage pricing | `ercot-kitlik`, `muzayedesiz-yeterlilik` | kısmi | 2013 parametreleri, 2026 eğrileri yok. `ercot-kitlik` asıl ders |
| Calculation 4.2: Peaker Net Margin | `muzayedesiz-yeterlilik` | tam | 16 TAC §25.509 ve Nodal Protocols 4.4.11 (2026-12-01). Tavan aşımdan sonraki ikinci gün iner |
| Calculation 4.3: The Performance Credit Mechanism | `muzayedesiz-yeterlilik` | kısmi | Yürürlükte değil. Yasa metni okundu, E3 tasarım sayıları tek haberden |
| Calculation 5.1: PJM Performance Assessment Intervals | `performans-cezalari` | tam | Lab `pai-ceza`. Oran 2026/27'den beri RTO Net CONE, 190 FERC ¶ 61,088 (2025-02-14) |
| Calculation 5.2: ISO-NE Pay-for-Performance | `performans-cezalari` | kısmi | MR1 III.13.7 ve stop-loss tanımı 2026-12-28'de okundu |

## 14-calc-ftr-virtuals-hedging.md

| Bölüm başlığı | Ders | Durum | Not |
|---|---|---|---|
| Live tests for this note | `ftr-temelleri` | bağlam | Erişim kaydı |
| 1. The congestion component of LMP, the number everything settles on | `lmp-bilesenleri`, `ftr-temelleri` | tam | `fiyat` izinde LMP ile, `ftr` izinde ödeme hesabıyla |
| 2. FTR payoff and position value (obligation and option) | `ftr-temelleri` | tam | Lab `ftr-getirisi`. Gerçek 2026/27 müzayede fiyatları |
| 3. The simultaneous feasibility test (SFT) | `sft-muzayede` | tam | q1 kodu |
| 4. FTR auction clearing | `sft-muzayede` | tam | Round 4 dual mutabakatı yapılmadı, derste verilmez |
| 5. ARR allocation | `arr-fonlama` | tam | PJM ve MISO. ERCOT, CAISO okunamadı |
| 6. ARR settlement and self-scheduling | `arr-fonlama` | tam | q1 kodu |
| 7. Revenue adequacy | `sft-muzayede` | tam | Hogan 2002 eşitsizliği |
| 8. Underfunding and the funding waterfall | `arr-fonlama` | tam | Lab `ftr-getirisi`, PJM IMM tabloları |
| 9. FTR credit requirement | `teminat-kurallari` | tam | Attachment Q |
| What changed in 2025 and 2026 for transmission rights | `arr-fonlama` | bağlam | Tarih listesi |
| Code for question 1 | `ftr-temelleri`, `sft-muzayede`, `arr-fonlama`, `teminat-kurallari`, `lmp-dogrulama` | bağlam | Kod ve çıktı |
| 10. INC and DEC profit and loss | `sanal-islemler` | tam | Lab `sanal-teklif` |
| 11. Up-to-congestion transactions (UTC) | `sanal-islemler` | tam | Tarife cümlesinin bir hükmü belirsiz, notta açık |
| 12. Uplift exposure | `sanal-islemler` | tam | IMM Tablo 4-13 ortalamaları |
| 13. Credit exposure on virtuals | `teminat-kurallari` | tam | PJM Attachment Q |
| 14. FTR forfeiture rule | `teminat-kurallari` | tam | OA Schedule 1 §1.10 |
| What changed in 2025 and 2026 for virtuals | `sanal-islemler` | bağlam | Tarih listesi |
| Code for question 2 | `sanal-islemler`, `teminat-kurallari` | bağlam | Kod ve çıktı |
| 15. Hub-to-node basis | `baz-riski` | tam | Gerçek ISO-NE saati |
| 16. Spark spread, dark spread and implied heat rate | `spark-isi-orani` | tam | Lab `spark-spread` |
| 17. Tolling value: block intrinsic | `tolling` | kısmi | Piyasa uygulaması, işletmeci belgesi yok |
| 18. Tolling value: commitment-constrained intrinsic, solved with a MILP | `tolling` | tam | Gerçek MISO günü, HiGHS |
| 19. Spread option value of a toll (Kirk approximation) | `tolling` | tam | Kirk yaklaşımı sayısal integralle denendi, girdiler temsili |
| Code for question 3 | `baz-riski`, `spark-isi-orani`, `tolling` | bağlam | Kod ve çıktı |
| 20. Block definitions and hours | `vadeli-urunler` | tam | NERC tatilleri, saat değişimi |
| 21. Monthly futures: size, settlement and profit | `vadeli-urunler` | tam | ICE metni. CME kitabı okunamadı |
| 22. Options: monthly, average-price and daily | `vadeli-urunler` | tam | Black-76 ve ortalama fiyat opsiyonu |
| What changed in 2025 and 2026 for forwards | `vadeli-urunler` | bağlam | Tarih listesi |
| Code for question 4 | `vadeli-urunler` | bağlam | Kod ve çıktı |
| 23. Physical PPA settlement | `ppa` | kısmi | Kaynak uygulamacı sunumu |
| 24. Virtual PPA (contract for differences) | `ppa` | kısmi | Kaynak hukuk bürosu yazıları. Lab `ppa-sekil` |
| 25. Shape and volume risk | `ppa` | kısmi | Kaynak uygulamacı sunumu. Lab `ppa-sekil` |
| What changed in 2025 and 2026 for PPAs | `ppa` | bağlam | Tarih listesi |
| Code for question 5 | `ppa` | bağlam | Kod ve çıktı |

## 15-calc-utility-retail-policy.md

Aynı adlı kod başlıkları notta birkaç kez geçer. Not sütunu hangi soruya ait olduğunu söyler.

| Bölüm başlığı | Ders | Durum | Not |
|---|---|---|---|
| Calculation 1: the revenue requirement (rate base, WACC, depreciation, taxes) | `gelir-gereksinimi` | tam | Gerçek H-26 dosyası yeniden üretildi, lab `gelir-hesabi` |
| Calculation 2: FERC formula rate and true-up | `iletim-bedeli` | tam | True-up faizi H-26 Ek 3, 6 ve 6a'dan, 2026-12-28'de okundu |
| Calculation 3: AFUDC, the return during construction | `gelir-gereksinimi` | tam | 18 CFR 101 |
| Calculation 4: from revenue requirement to a rate per kWh | `gelir-gereksinimi` | kısmi | Yapı RAP kılavuzundan (2016, bölüm 9). NARUC kılavuzu okunmadı, örnek temsili |
| Code and output for this question **[L]** | `gelir-gereksinimi`, `iletim-bedeli` | bağlam | Soru 1: gelir gereksinimi |
| Calculation 5: network integration transmission service (NITS) and point-to-point rates | `iletim-bedeli` | tam | Dosyalanmış sayılar. AEP bölgesi 2026 oranı 138,848.55 $/MW-yıl (PJM tablosu); 60,050.97 yalnız işletme şirketleri. MISO, SPP, NYISO, CAISO formülü yok |
| Calculation 6: ERCOT 4CP and the proposed 12CP | `zirve-bedelleri` | tam | Lab `zirve-yuku`. 12CP öneri metnine göre. T&D World kabulü 2026-12-17 olarak yazıyor, PUCT emri okunmadı |
| Calculation 7: PJM peak load contribution and the capacity charge | `zirve-bedelleri` | tam | 2026/27 nihai değerleri derste (FPR 0.9291, fiyat $329.08). Sonraki yıllar BRA fiyatıyla |
| Calculation 8: regional cost allocation (PJM DFAX, Order 1920) | `iletim-bedeli` | tam | PJM Manual 14B ve 27 |
| Code and output for this question **[L]** | `iletim-bedeli`, `zirve-bedelleri` | bağlam | Soru 2: iletim bedelleri |
| Calculation 9: restructured bill | `perakende-fatura` | tam | AEP Texas teslimat kalemleri, 2026-11-06 baskısı. PJM yığını 2026/27 nihai kapasite değerleriyle. Teksas dışında gerçek tam fatura yok |
| Calculation 10: vertically integrated bill | `perakende-fatura` | tam | FPL, vergiler hariç. Sayfalar 2026-11-01'de okundu, site 2026-12-28'de açılmadı |
| Calculation 11: net metering and net billing | `net-metering` | kısmi | Kural 52 Pa. Code §75.13 ve TEP Rider-14'ten. Kaliforniya saatlik ihracat oranları okunamadı, batarya LP çözüldü |
| Code and output for this question **[L]** | `perakende-fatura`, `net-metering` | bağlam | Soru 3: perakende fatura |
| Calculation 12: Section 45Y production credit | `vergi-kredileri` | tam | 91 FR 56942 |
| Calculation 13: Section 48E investment credit and depreciation | `vergi-kredileri` | tam | Yerli katkı merdiveni 26 USC 48E(a)(3)(B)'den tam okundu, 2026-12-28 |
| Calculation 14: Section 45X manufacturing credit | `vergi-kredileri` | tam | 26 USC 45X |
| Calculation 15: foreign-entity test and transferability | `vergi-kredileri` | kısmi | Notice 2026-15 geçici, kalan kılavuzlar bekleniyor |
| Calculation 16: LCOE with and without credits | `lcoe` | tam | Lazard $36.69 ve ATB $51.77 yeniden üretildi |
| Code and output for this question **[L]** | `vergi-kredileri`, `lcoe` | bağlam | Soru 4: vergi kredileri ve LCOE |
| Calculation 17: emissions rate × allowance price, RGGI | `karbon-fiyati` | tam | Fiyat Auction 74, 38.52 $ (2026-12-02). Marjinal ünite payı varsayım |
| Calculation 18: California cap-and-invest | `karbon-fiyati` | tam | 17 CCR, Cornell kopyası. Fiyat Auction #49, 32.88 $ (2026-11-18). CAISO'nun MGHG tanımı okunamadı |
| Calculation 19: RECs and RPS | `rec-rps-yakit` | tam | Hesap Pennsylvania için. Ülke ortalaması perakende faturanın yaklaşık %5'i (Berkeley Lab, 2026) |
| Calculation 20: LCFS and RINs | `rec-rps-yakit` | kısmi | CARB yönetmeliğinin temiz metni ve 40 CFR 80 okundu, 2026-12-28. RIN fiyatları ikincil kaynaktan, D3 fiyatı yok |
| Code and output for this question **[L]** | `karbon-fiyati`, `rec-rps-yakit` | bağlam | Soru 5: çevre araçları |
| What changed in 2025 and 2026 | `vergi-kredileri` | bağlam | Tarih tablosu |
| Live fetch log, 2026-11-01 **[L]** | `karbon-fiyati` | bağlam | Erişim kaydı |

## 16-calc-gas-fuel.md

Aynı adlı kod ve değişiklik başlıkları notta birkaç kez geçer. Not sütunu hangi soruya ait
olduğunu söyler.

| Bölüm başlığı | Ders | Durum | Not |
|---|---|---|---|
| Calculation 1.1: the nomination cycle and intraday re-nomination rate | `gaz-gunu` | tam | NAESB metni FERC tarifesinden. Evening ara saatleri 2026-12-28'de nota da eklendi (TGP GT&C Art. IV §2(d)) |
| Calculation 1.2: splitting a power schedule across two gas days | `gaz-gunu` | tam | Q1 kodu |
| Changes in 2025 and 2026 affecting this question | `gaz-gunu` | bağlam | Soru 1: tarih tablosu |
| Code for this question | `gaz-gunu` | bağlam | Soru 1: kod ve çıktı |
| Calculation 2.1: NYMEX Henry Hub expiry, cash flows and delivery | `henry-hub` | kısmi | Son uzlaştırma 14:00-14:30 hacim ağırlıklı ortalama (CFTC, 2007), teslim kuralı 220104 (NYMEX, 2016). Güncel CME metni okunamadı |
| Calculation 2.2: Inside FERC first-of-month index | `henry-hub` | kısmi | Platts mektubu (2009) ve kılavuzu (2013). Güncel S&P kılavuzu okunamadı |
| Calculation 2.3: Gas Daily and NGI daily indices | `henry-hub` | kısmi | Midpoint hacim ağırlıklı ortalamadır (Platts kılavuzu, 2013). Güncel S&P kılavuzu okunamadı |
| Calculation 2.4: basis, and the ICE basis future | `gaz-bazi` | tam | ICE sözleşme metni |
| Calculation 2.5: index and swing futures (daily against monthly) | `gaz-bazi` | tam | ICE sözleşme metni |
| Calculation 2.6: real next-day basis, 2026 data | `gaz-bazi` | tam | EIA tablosu, 2026-10-30 teslimi. Tarih, Henry Hub 2.68'in günlük seriyle eşleşmesinden |
| Code for this question | `henry-hub`, `gaz-bazi` | bağlam | Soru 2: kod ve çıktı |
| Calculation 3.1: reservation bill and the rate structure | `boru-hatti` | tam | TGP tarifesi örnektir, ulusal kural değil |
| Calculation 3.2: usage charges, in-kind fuel and the flow decision | `boru-hatti` | tam | ACA birim bedeli temsili |
| Calculation 3.3: how the fuel percentage is set | `boru-hatti` | tam | TGP GT&C Art. XXXVII |
| Calculation 3.4: capacity release | `boru-hatti` | tam | FERC faiz oranı temsili |
| Changes in 2025 and 2026 affecting this question | `boru-hatti` | bağlam | Soru 3: tarih listesi |
| Code for this question | `boru-hatti` | bağlam | Soru 3: kod ve çıktı |
| Calculation 4.1: the cash-out price: High, Low and Average | `cash-out` | tam | TGP LMS-PA |
| Calculation 4.2: tiered monthly cash-out | `cash-out` | tam | Fiyatlar temsili, kademeler dosyalanmış |
| Calculation 4.3: TGP's daily imbalance charge | `cash-out` | tam | TGP LMS-MA |
| Calculation 4.4: OFO and critical-day penalties | `ofo-cezalari` | tam | Kaliforniya OFO kuralları okunamadı |
| Calculation 4.5: SNG's majority and minority test | `cash-out` | tam | SNG GT&C §14.1 |
| Calculation 4.6: EPNG's carried thresholds | `cash-out` | tam | EPNG GT&C §10.3 |
| Calculation 4.8: where the money goes | `ofo-cezalari` | tam | BAST ifadesi notun özetlemesi |
| Code for this question | `cash-out`, `ofo-cezalari` | bağlam | Soru 4: kod ve çıktı |
| Calculation 5.1: intrinsic storage value by linear program | `gaz-depolama` | tam | Eğri temsili, tarife gerçek |
| Calculation 5.2: extrinsic value by rolling intrinsic | `gaz-depolama` | tam | Monte Carlo, Q5 kodu |
| Calculation 5.3: spread option check (Margrabe and Kirk) | `gaz-depolama` | tam | Margrabe ve Kirk |
| Calculation 5.4: reading storage data | `gaz-depolama` | tam | EIA haftalık rapor |
| Calculation 5.5: LNG FOB pricing | `lng-netback` | tam | %115 ve iptalde ödenen ücret Cheniere Partners 2025 10-K'dan |
| Calculation 5.6: LNG netback | `lng-netback` | tam | Fiyatlar gerçek, gemi maliyetleri temsili |
| Changes in 2025 and 2026 affecting this question | `gaz-depolama`, `lng-netback` | bağlam | Soru 5: tarih listesi |
| Code for this question | `gaz-depolama`, `lng-netback` | bağlam | Soru 5: kod ve çıktı |
| Calculation 6.1: spark spread and implied heat rate, live EIA data | `spark-isi-orani` | tam | Canlı EIA, lab `spark-spread` |
| Calculation 6.2: real example, New England 2021 to 2025, with emissions | `spark-isi-orani` | tam | ISO-NE IMM Tablo 4-2 |
| Calculation 6.3: from gas index to a PJM cost-based offer | `piyasa-gucu`, `gazdan-lmp-ye` | tam | PJM M15. `piyasa-gucu` de kullanır |
| Calculation 6.4: dispatch LP: LMP as a dual, and a heat rate that jumps | `gazdan-lmp-ye` | tam | HiGHS |
| Calculation 6.5: when gas stops being marginal: fuel switching and Winter Storm Fern | `gazdan-lmp-ye` | tam | Ders ve not 0.13735 MMBtu/galon (EIA CO₂ katsayıları) ve 2026-01-27 petrol fiyatını kullanır |
| Code for this question | `spark-isi-orani`, `gazdan-lmp-ye` | bağlam | Soru 6: kod ve çıktı |
| One worked comparison, same-size shortfall | `ofo-cezalari` | tam | Yalnız TGP kademe örneği |
| Changes in 2025 and 2026, all topics | `ofo-cezalari` | bağlam | Tarih tablosu |
| Live test log [L] | `ofo-cezalari` | bağlam | Erişim kaydı |
