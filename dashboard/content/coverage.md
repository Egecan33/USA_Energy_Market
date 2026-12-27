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
| 10 | 21 | 18 | 1 | 1 | 1 |
| 11 | 37 | 21 | 2 | 4 | 10 |
| 12 | 23 | 14 | 4 | 2 | 3 |
| 13 | 31 | 14 | 7 | 1 | 9 |
| 14 | 35 | 21 | 4 | 0 | 10 |
| 15 | 27 | 16 | 4 | 0 | 7 |
| 16 | 42 | 28 | 1 | 2 | 11 |
| Toplam | 216 | 132 | 23 | 10 | 51 |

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

1. **ERCOT 15 dakikalık fiyat denklemi.** Ağırlıklar ve −$251 tabanı bellekten yazılmış, notlar
   alıntılanmamasını istiyor (not 10 Gaps, E06; not 11 Calculation 2.2). `hub-bolge-fiyati` ve
   `uzlasma-araligi` doğrulanan yapıyı verir. E06 yalnız kıtlık değeri adder'dan LMP'nin içine
   geçince 15 dakikalık fiyatın değişmediğini göstermek için ve `dikkat` kutusunda kullanılır.
2. **Bellekten yazılmış ERCOT ve CAISO ayrıntıları.** `RTEIAMT`, Set Point Deviation toleransı,
   `RUCMWAMT`, CAISO charge code 6011, tarife §11.8 ve §11.23. Notlar bunları doğrulanmadı diye
   işaretliyor. Protokol ve tarife okununca derse girer.
3. **FTR Round 4 dual mutabakatı.** Marjinal değer çarpı limit toplamı yaklaşık $4,921 milyon, net
   gelir yaklaşık $931 milyon. Not farkı açıklayamadı, bu yüzden hesap olarak verilmez.
4. **ELCC tam ölçekli koşusu.** Not onu PJM'in kopyası olmadığını göstermek için tutuyor.
   `lole-elcc` mini sistemi işler, tam ölçekli koşuyu uyarı olarak anar.
5. **IMM Tablo 4-13 en küçük ve en büyük sütunları.** Not 14 bu sütunlarda imkânsız değerler
   buldu. `sanal-islemler` yalnız ortalamaları kullanır.

## Notların Desteklemediği Yerler

Bunlar ders yazarlarının boşluk olarak bırakacağı, varsayımla doldurmayacağı konulardır.

- **ERCOT.** Nodal Protocols okunamadı. Eksikler: gerçek zaman fiyat formülü, enerji RDPA'sı,
  base point sapma bedeli, RUC tutarları, CRR §7 formülleri, güncel μ, σ ve X, AORDC ve ASDC
  sayıları, day-ahead saatleri, uzlaştırma takvimi.
- **CAISO.** Tarife ve BPM'ler okunamadı. Eksikler: IFM, RUC ve HASP sırası, LMP'nin GHG bileşeni,
  bid cost recovery, rezerv eğrileri, convergence bid, CRR, mileage, LMPM, EDAM'ın etkisi.
- **Kaliforniya RA.** CPUC belgeleri açılmadı, bilgiler arama özetlerinden. Hesap 3.6 bir taslak.
- **NYISO.** Tarife okundu, manueller ve canlı veri yok. Eksikler: RTC çalışma sıklığı, dinamik
  tolerans, ICAP Manual, Yaz 2026 eğri değerleri. Yayımlanan tıkanıklık işareti gridstatus
  kodundan.
- **ISO-NE.** Ek A (azaltım), III.13 (kapasite) ve III.14 (regülasyon) okunamadı. CAR-SA öneridir.
- **SPP.** Attachment AA, güncel PRM, eksiklik dolar formülü, TCR ve ARR protokolleri.
- **PJM.** Kayıp duyarlılık denklemi, BORCA ayrıntısı, yıl sonu FTR uplift'i, Manual 21B.
  İki çelişki notta açık: §5.10 nokta 2 ve PAI oranındaki Net CONE.
- **MISO.** Module E-1, Schedule 28 LOLP tablosu, Schedule 29A.
- **Gaz.** CME Bölüm 220 ve Henry Hub son uzlaştırma yöntemi, Inside FERC ve Gas Daily
  algoritmaları, Kaliforniya OFO kuralları. Boru hattı kuralları dört Kinder Morgan tarifesinden
  geliyor, ulusal kural değil. Gerçek NYMEX eğrisi ve LNG charter oranları yok.
- **Riskten korunma.** CME kitabı, ICE marj kuralları, likidite rakamları, güncel PPA fiyatları.
  PPA kaynakları hukuk bürosu ve uygulamacı yazıları.
- **Tarife.** MISO, SPP, NYISO ve CAISO iletim bedeli formülleri, NARUC kılavuzu, ERCOT 12CP'nin
  son hali.
- **Veriye dokunma.** 2026-11-01'de bu ağdan PJM API ve ERCOT 403 döndü, CAISO ve NYISO DNS'te
  kaldı, `portal.spp.org` zaman aşımına uğradı. MISO açık dosyaları ve ISO-NE CSV çalıştı.
  Dersler komutu çalışmış gibi anlatmaz, hangi host'un test edildiğini ve sonucunu yazar.

## 10-calc-clearing-lmp.md

| Bölüm başlığı | Ders | Durum | Not |
|---|---|---|---|
| Calculation 1. SCUC, security-constrained unit commitment | `scuc-sced` | tam | E01 |
| Calculation 2. SCED, security-constrained economic dispatch | `scuc-sced` | tam | E01 |
| Sequence of runs | `piyasa-takvimi` | kısmi | ERCOT ve CAISO saatleri yalnız bellekten, derste doğrulanmadı diye işaretlenir |
| Calculation 3. LMP from dual variables, with congestion | `lmp-bilesenleri`, `lmp-dogrulama` | tam | E02, canlı kontrol E13. ERCOT ve CAISO referans kuralı okunamadı |
| Calculation 4. Marginal losses and the loss surplus | `marjinal-kayip` | tam | E03. PJM'in kayıp duyarlılık denklemi bulunamadı, MISO ve NYISO metni kullanılır |
| Calculation 5. Congestion surplus and two-settlement dollars | `iki-asamali-uzlasma`, `artik-paralar` | tam | E04. Rant kısmı `artik-paralar`, dolar hesabı `iki-asamali-uzlasma` |
| Calculation 6. Hub price | `hub-bolge-fiyati` | tam | E05 |
| Calculation 7. Load zone and load-weighted aggregate | `hub-bolge-fiyati` | tam | E05. PJM bölge ağırlıkları okunmadı |
| Calculation 8. Hourly real-time price from 5-minute prices | `hub-bolge-fiyati`, `lmp-dogrulama` | tam | ISO-NE 1.207 noktada canlı doğrulandı |
| Calculation 9. ERCOT real-time prices: what is confirmed | `hub-bolge-fiyati` | yapı | E06 Gaps içinde. Denklem bellekten, not alıntılanmasın diyor. Ders doğrulanan yapıyı verir |
| Calculation 10. Fast-start pricing: integer relaxation and composite offers | `pricing-run` | tam | E07, lab `fast-start`. CAISO ve ERCOT'ta bu kural okunamadı |
| Calculation 11. ELMP, and ex-ante against ex-post prices | `pricing-run` | tam | E07, MISO canlı karşılaştırma |
| Calculation 12. Lost opportunity cost credits | `kayip-firsat` | tam | E07 ve M28 §5.2.9 |
| Calculation 13. Co-optimized reserves and shortage pricing | `ortak-optimizasyon` | tam | E08, lab `rezerv-kitlik` |
| Calculation 14. Offer caps | `teklif-siniri-negatif` | tam | E09. ERCOT, CAISO tabanları okunamadı |
| Calculation 15. Cost-based offers | `piyasa-gucu` | tam | E09, PJM M15 Ek B.2 |
| Calculation 16. Three pivotal supplier test (PJM) | `piyasa-gucu` | tam | E10 |
| Calculation 17. Conduct and impact tests | `piyasa-gucu` | tam | E10. ISO-NE Ek A ve CAISO LMPM okunamadı |
| Calculation 18. Negative LMP | `teklif-siniri-negatif` | tam | E11, lab `lmp-3bara` ikinci örnek |
| Calculation 19. The same case under single-zone clearing with redispatch | `nodal-tek-fiyat` | tam | E12. Redispatch formülü ve dolar örneği, LMP'nin neye karşı kazandığını gösterir |
| What changed in 2025 and 2026? | `scuc-sced` | bağlam | Tarih tablosu, hesap değil. İlgili derslerde tarihli kaynak olur |

## 11-calc-settlement-uplift.md

| Bölüm başlığı | Ders | Durum | Not |
|---|---|---|---|
| Calculation 1.1: generator | `iki-asamali-uzlasma` | tam | A1, A4, lab `iki-uzlastirma`. ERCOT ve CAISO day-ahead metni okunamadı |
| Calculation 1.2: load-serving entity (LSE) | `iki-asamali-uzlasma` | tam | A2, laboratuvarda yok, derste elle işlenir |
| Calculation 1.3: virtual trader | `sanal-islemler` | tam | A3 |
| Calculation 1.4: CAISO Western EIM resource, three layers of imbalance | `uzlasma-araligi` | kısmi | H. Kaynak BPA 2018, CAISO tarifesi değil |
| Code and output for Question 1 | `iki-asamali-uzlasma`, `uzlasma-araligi`, `sanal-islemler` | bağlam | Kod ve çıktı, örneklerin ham kaydı |
| Calculation 2.1: five-minute settlement against hourly integration | `uzlasma-araligi` | tam | B1, B2 |
| Calculation 2.2: ERCOT 15-minute interval | `hub-bolge-fiyati`, `uzlasma-araligi` | yapı | B3. Formül bellekten, yalnız yapı |
| Code and output for Question 2 | `uzlasma-araligi` | bağlam | Kod ve çıktı, örneklerin ham kaydı |
| Calculation 3.1: SPP Uninstructed Resource Deviation (URD) | `talimat-sapmasi` | tam | C1. Muafiyetler (Attachment AE) okunamadı |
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
| Calculation 6.1: timeline by ISO | `uzlasma-takvimi` | kısmi | G. ERCOT ve güncel CAISO takvimi doğrulanmadı |
| What changed in 2025 and 2026 | `uzlasma-takvimi` | bağlam | Tarih tablosu |
| Code and output for Question 6 | `uzlasma-takvimi`, `lmp-dogrulama` | bağlam | Kod, çıktı ve canlı dosya testleri |
| Calculation 7.1: the same plant, the same deviation | `iki-asamali-uzlasma` | tam | F. Yalnız PJM tarafı: sapma payı ve ρ, lab `iki-uzlastirma` |
| Why no k: the evidence | `talimat-sapmasi` | bağlam | Order 890 ve pro forma OATT Schedule 4 ve 9 bantları |
| Code and output for Question 7 | `iki-asamali-uzlasma` | bağlam | Kod ve çıktı. Yalnız PJM tarafı kullanılır |

## 12-calc-reserves-scarcity-as.md

| Bölüm başlığı | Ders | Durum | Not |
|---|---|---|---|
| Calculation 1.1: the ORDC price adders (ERCOT, 2014 to 2025-12-05, now retired) | `ercot-kitlik` | kısmi | 2013 ERCOT makalesi. Sonraki μ, σ, X değerleri okunamadı. Kural 2025-12-05'te kalktı |
| Calculation 1.2: ASDC shortage prices under real-time co-optimization (ERCOT, from 2025-12-05) | `ercot-kitlik` | yapı | Protokol okunamadı, form izleyici raporundan türetildi. E4 eğrisi iki sayı dışında temsili |
| Calculation 1.3: settlement after RTC, and the Reliability Deployment Price Adder | `ercot-kitlik` | kısmi | İzleyici raporunun okunuşu, RDPA işareti yoruma dayalı |
| Calculation 2.1: PJM reserve penalty factors and shortage LMP | `ceza-faktorleri` | tam | E5 |
| Calculation 2.2: MISO ORDC and the other reserve demand curves | `rezerv-egrileri` | tam | Tarife Schedule 28 LOLP tablosu okunmadı |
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
| Calculation 4.6: SPP mileage | `regulasyon-diger` | kısmi | Mileage kuralı okundu, uzlaştırma kılavuzu okunmadı |
| Calculation 5.1: the billing unit effect and the net benefit condition | `talep-tarafi` | tam | Order 745 |
| Calculation 5.2: the monthly threshold | `talep-tarafi` | tam | SPP eşiği Kasım 2026 için $29.18. Öteki ISO değerleri bulunamadı |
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
| Calculation 3.1: Reliability-Based Demand Curve | `miso-pra` | tam | Module E-1 okunamadı, BPM-011 kullanılır |
| Calculation 3.2: PRA clearing, the ACP and accreditation | `miso-pra` | tam | Appendix M LP |
| Calculation 3.3: Capacity Deficiency Charge and RBDC Opt-Out | `miso-pra` | tam | BPM-011 §5.8 |
| NYISO | `nyiso-isone-kapasite` | bağlam | Bölge ve sonuç özeti, izleyici raporundan |
| Calculation 3.4: ICAP demand curve and monthly spot price | `nyiso-isone-kapasite` | kısmi | Tarife okundu. ICAP Manual ve Yaz 2026 değerleri yok. P100 formülü notun cebiri |
| ISO-NE | `nyiso-isone-kapasite` | bağlam | CAR-PD kararı, 194 FERC ¶ 61,249 |
| Calculation 3.5: MRI demand curve and CAR-SA seasonal payment rates | `nyiso-isone-kapasite` | kısmi | MR1 III.13 okunamadı. CAR-SA öneridir |
| California | `muzayedesiz-yeterlilik` | bağlam | Yalnız arama özetleri |
| Calculation 3.6: Slice-of-day test | `muzayedesiz-yeterlilik` | yapı | Notun kendi okuması, taslak. Örnek LP temsili |
| SPP | `muzayedesiz-yeterlilik` | bağlam | Attachment AA erişilemedi |
| Calculation 3.7: SPP requirement and deficiency | `muzayedesiz-yeterlilik` | kısmi | PRM %16 varsayım, dolar formülü erişilemedi |
| Code and output: other markets | `performans-cezalari`, `miso-pra`, `nyiso-isone-kapasite`, `muzayedesiz-yeterlilik` | bağlam | e_other_markets.py |
| Calculation 4.1: Shortage pricing | `ercot-kitlik`, `muzayedesiz-yeterlilik` | kısmi | 2013 parametreleri, 2026 eğrileri yok. `ercot-kitlik` asıl ders |
| Calculation 4.2: Peaker Net Margin | `muzayedesiz-yeterlilik` | kısmi | Eşik izleyiciden, formülün biçimi ve ısı oranı bellekten |
| Calculation 4.3: The Performance Credit Mechanism | `muzayedesiz-yeterlilik` | kısmi | Yürürlükte değil. Yasa metni okundu, E3 tasarım sayıları tek haberden |
| Calculation 5.1: PJM Performance Assessment Intervals | `performans-cezalari` | tam | Lab `pai-ceza`. Net CONE için tarife ve manuel çelişkisi notta açık |
| Calculation 5.2: ISO-NE Pay-for-Performance | `performans-cezalari` | kısmi | III.13.7.2 metni ve stop-loss tanımı tam okunmadı |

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
| 19. Spread option value of a toll (Kirk approximation) | `tolling` | tam | Kirk yaklaşımı Monte Carlo ile denendi, girdiler temsili |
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
| Calculation 2: FERC formula rate and true-up | `iletim-bedeli` | tam | True-up faizi (Ek 3) okunmadı |
| Calculation 3: AFUDC, the return during construction | `gelir-gereksinimi` | tam | 18 CFR 101 |
| Calculation 4: from revenue requirement to a rate per kWh | `gelir-gereksinimi` | kısmi | Yapı standart uygulama, NARUC kılavuzu okunmadı, örnek temsili |
| Code and output for this question **[L]** | `gelir-gereksinimi`, `iletim-bedeli` | bağlam | Soru 1: gelir gereksinimi |
| Calculation 5: network integration transmission service (NITS) and point-to-point rates | `iletim-bedeli` | tam | Üç dosyalanmış sayı. MISO, SPP, NYISO, CAISO formülü yok |
| Calculation 6: ERCOT 4CP and the proposed 12CP | `zirve-bedelleri` | tam | Lab `zirve-yuku`. 12CP öneri, nihai karar doğrulanamadı |
| Calculation 7: PJM peak load contribution and the capacity charge | `zirve-bedelleri` | tam | Nihai bölge fiyatı yerine BRA fiyatı |
| Calculation 8: regional cost allocation (PJM DFAX, Order 1920) | `iletim-bedeli` | tam | PJM Manual 14B ve 27 |
| Code and output for this question **[L]** | `iletim-bedeli`, `zirve-bedelleri` | bağlam | Soru 2: iletim bedelleri |
| Calculation 9: restructured bill | `perakende-fatura` | tam | AEP Texas teslimat kalemleri. Teksas dışında gerçek tam fatura yok |
| Calculation 10: vertically integrated bill | `perakende-fatura` | tam | FPL, vergiler hariç |
| Calculation 11: net metering and net billing | `net-metering` | kısmi | Kaliforniya saatlik ihracat oranları okunamadı, ay örneği temsili, batarya LP çözüldü |
| Code and output for this question **[L]** | `perakende-fatura`, `net-metering` | bağlam | Soru 3: perakende fatura |
| Calculation 12: Section 45Y production credit | `vergi-kredileri` | tam | 91 FR 56942 |
| Calculation 13: Section 48E investment credit and depreciation | `vergi-kredileri` | tam | Yerli katkı merdiveni kısmen okundu |
| Calculation 14: Section 45X manufacturing credit | `vergi-kredileri` | tam | 26 USC 45X |
| Calculation 15: foreign-entity test and transferability | `vergi-kredileri` | kısmi | Notice 2026-15 geçici, kalan kılavuzlar bekleniyor |
| Calculation 16: LCOE with and without credits | `lcoe` | tam | Lazard $36.69 ve ATB $51.77 yeniden üretildi |
| Code and output for this question **[L]** | `vergi-kredileri`, `lcoe` | bağlam | Soru 4: vergi kredileri ve LCOE |
| Calculation 17: emissions rate × allowance price, RGGI | `karbon-fiyati` | tam | Marjinal ünite payı doğrulanmadı |
| Calculation 18: California cap-and-invest | `karbon-fiyati` | tam | 17 CCR, Cornell kopyası |
| Calculation 19: RECs and RPS | `rec-rps-yakit` | tam | Yalnız Pennsylvania |
| Calculation 20: LCFS and RINs | `rec-rps-yakit` | kısmi | CARB metni redline, D3 RIN birincil kaynaktan yok |
| Code and output for this question **[L]** | `karbon-fiyati`, `rec-rps-yakit` | bağlam | Soru 5: çevre araçları |
| What changed in 2025 and 2026 | `vergi-kredileri` | bağlam | Tarih tablosu |
| Live fetch log, 2026-11-01 **[L]** | `karbon-fiyati` | bağlam | Erişim kaydı |

## 16-calc-gas-fuel.md

Aynı adlı kod ve değişiklik başlıkları notta birkaç kez geçer. Not sütunu hangi soruya ait
olduğunu söyler.

| Bölüm başlığı | Ders | Durum | Not |
|---|---|---|---|
| Calculation 1.1: the nomination cycle and intraday re-nomination rate | `gaz-gunu` | tam | NAESB metni FERC tarifesinden. Evening satırı eksik |
| Calculation 1.2: splitting a power schedule across two gas days | `gaz-gunu` | tam | Q1 kodu |
| Changes in 2025 and 2026 affecting this question | `gaz-gunu` | bağlam | Soru 1: tarih tablosu |
| Code for this question | `gaz-gunu` | bağlam | Soru 1: kod ve çıktı |
| Calculation 2.1: NYMEX Henry Hub expiry, cash flows and delivery | `henry-hub` | kısmi | CME Bölüm 220 okunamadı, son uzlaştırma yöntemi doğrulanmadı |
| Calculation 2.2: Inside FERC first-of-month index | `henry-hub` | yapı | Varsayılan genel form, S&P metni değil |
| Calculation 2.3: Gas Daily and NGI daily indices | `henry-hub` | yapı | Midpoint tanımı doğrulanmadı |
| Calculation 2.4: basis, and the ICE basis future | `gaz-bazi` | tam | ICE sözleşme metni |
| Calculation 2.5: index and swing futures (daily against monthly) | `gaz-bazi` | tam | ICE sözleşme metni |
| Calculation 2.6: real next-day basis, 2026 data | `gaz-bazi` | tam | EIA tablosu, tarih etiketi yok |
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
| Calculation 5.5: LNG FOB pricing | `lng-netback` | tam | %115 katsayısı SEC ve CME'den doğrulanamadı |
| Calculation 5.6: LNG netback | `lng-netback` | tam | Fiyatlar gerçek, gemi maliyetleri temsili |
| Changes in 2025 and 2026 affecting this question | `gaz-depolama`, `lng-netback` | bağlam | Soru 5: tarih listesi |
| Code for this question | `gaz-depolama`, `lng-netback` | bağlam | Soru 5: kod ve çıktı |
| Calculation 6.1: spark spread and implied heat rate, live EIA data | `spark-isi-orani` | tam | Canlı EIA, lab `spark-spread` |
| Calculation 6.2: real example, New England 2021 to 2025, with emissions | `spark-isi-orani` | tam | ISO-NE IMM Tablo 4-2 |
| Calculation 6.3: from gas index to a PJM cost-based offer | `piyasa-gucu`, `gazdan-lmp-ye` | tam | PJM M15. `piyasa-gucu` de kullanır |
| Calculation 6.4: dispatch LP: LMP as a dual, and a heat rate that jumps | `gazdan-lmp-ye` | tam | HiGHS |
| Calculation 6.5: when gas stops being marginal: fuel switching and Winter Storm Fern | `gazdan-lmp-ye` | tam | 0.1387 MMBtu/galon bellekten |
| Code for this question | `spark-isi-orani`, `gazdan-lmp-ye` | bağlam | Soru 6: kod ve çıktı |
| One worked comparison, same-size shortfall | `ofo-cezalari` | tam | Yalnız TGP kademe örneği |
| Changes in 2025 and 2026, all topics | `ofo-cezalari` | bağlam | Tarih tablosu |
| Live test log [L] | `ofo-cezalari` | bağlam | Erişim kaydı |
