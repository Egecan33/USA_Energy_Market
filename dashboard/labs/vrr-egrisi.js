// The PJM VRR curve with its collar, for the 2028/29 and 2029/30 Delivery Years.
// Formulas and numbers: research note 13-calc-capacity-adequacy.md, Calculations 1.1, 1.2, 1.3.
// Correction: research note 18-verification-calc-b.md, C2, on the FRR subtraction.
// Rule: OATT Attachment DD §5.10(a)(i), stamped 4/29/2026, ER26-1556-000.
(function () {
  'use strict';

  const DAYS = 365;
  const CAP_ICAP = 256.75;
  const FLOOR_ICAP = 138.25;

  const LIMITS = {
    cost: { min: 0, max: 2000000 },
    rref: { min: 0.05, max: 1 },
    rr: { min: 1, max: 500000 },
    supply: { min: 0, max: 600000 },
  };

  // The curve lives within a few percent of the requirement, so the slider stays near it.
  const SLIDER = { low: 0.9, high: 1.12 };

  const DEFAULTS = {
    coneYear: 233111,
    easYear: 137559,
    rref: 0.76,
    rr: 158712.4,
    supply: 158712.4,
    collar: 'var',
  };

  function within(value, limit, message) {
    if (typeof value !== 'number' || !Number.isFinite(value) || value < limit.min || value > limit.max) {
      throw new Error(message);
    }
  }

  function validate(inputs) {
    within(inputs.coneYear, LIMITS.cost, 'CONE 0 ile 2.000.000 $/MW-yr arasında olmalı.');
    within(inputs.easYear, LIMITS.cost, 'E&AS 0 ile 2.000.000 $/MW-yr arasında olmalı.');
    within(inputs.rref, LIMITS.rref, 'ELCC sınıf puanı 0,05 ile 1 arasında olmalı.');
    within(inputs.rr, LIMITS.rr, 'Güvenilirlik gereksinimi 1 ile 500.000 MW arasında olmalı.');
    within(inputs.supply, LIMITS.supply, 'Arz 0 ile 600.000 MW arasında olmalı.');
  }

  // The two sloped lines before any collar, flat at P1 to the left of Q1.
  function lineAt(curve, q) {
    const { p1, p2, q1, q2, q3 } = curve;
    if (q <= q1) return p1;
    if (q <= q2) return p1 - ((p1 - p2) / (q2 - q1)) * (q - q1);
    if (q <= q3) return (p2 * (q3 - q)) / (q3 - q2);
    return 0;
  }

  // The floor goes last, so a cap under the floor leaves the curve flat at the floor.
  const priceAt = (curve, q) => Math.max(curve.floor, Math.min(curve.cap, lineAt(curve, q)));

  // Where a price falls on the sloped lines. Works for a cap or floor on either line.
  function quantityAt(curve, p) {
    const { p1, p2, q1, q2, q3 } = curve;
    if (p >= p1) return q1;
    if (p <= 0) return q3;
    if (p >= p2) return q1 + ((p1 - p) / (p1 - p2)) * (q2 - q1);
    return q2 + ((p2 - p) / p2) * (q3 - q2);
  }

  // The corners PJM posts, in order. With the cap under P2 the kink is gone, so point (b)
  // becomes the floor intersection and point (c) the end of the curve. Note 13, 1.3, item 6.
  function postedPoints(curve) {
    const { cap, floor, p2, q2, q3, qa, qc, flat } = curve;
    const corners = [];
    if (flat) {
      corners.push({ price: Math.max(cap, floor), mw: q3 });
    } else {
      corners.push({ price: cap, mw: qa });
      if (floor < p2 && p2 < cap) corners.push({ price: p2, mw: q2 });
      corners.push({ price: floor, mw: qc });
      if (qc < q3) corners.push({ price: floor, mw: q3 });
    }
    return corners.map((corner, i) => ({ ...corner, id: 'abcd'[i] }));
  }

  function segmentOf(curve, q) {
    if (curve.flat) return 'flat';
    if (q <= curve.qa) return 'cap';
    if (q >= curve.qc) return 'floor';
    return q <= curve.q2 ? 'upper' : 'lower';
  }

  function compute(inputs) {
    validate(inputs);
    const { coneYear, easYear, rref, rr, supply } = inputs;
    const collared = inputs.collar !== 'yok';

    const coneDay = coneYear / DAYS;
    const easDay = easYear / DAYS;
    const branchNet = 1.15 * coneDay - 0.75 * easDay;
    const branchCone = 0.2 * coneDay;
    const p1 = Math.max(branchNet, branchCone) / rref;
    const p2 = 0.5 * p1;
    const dollarCap = CAP_ICAP / rref;

    const curve = {
      p1,
      p2,
      q1: 0.99 * rr,
      q2: 1.015 * rr,
      q3: 1.06 * rr,
      cap: collared ? Math.min(dollarCap, p1) : p1,
      floor: collared ? FLOOR_ICAP / rref : 0,
    };
    curve.flat = curve.floor >= curve.cap;
    curve.qa = curve.flat ? curve.q3 : quantityAt(curve, curve.cap);
    curve.qc = curve.flat ? curve.q3 : quantityAt(curve, curve.floor);

    const price = priceAt(curve, supply);
    const uncappedPrice = lineAt(curve, supply);
    const uncappedAtTarget = lineAt(curve, rr);
    const cleared = Math.min(supply, curve.q3);

    return {
      ...curve,
      points: postedPoints(curve),
      collared,
      coneDay,
      easDay,
      branchNet,
      branchCone,
      p1Branch: branchNet >= branchCone ? 'net' : 'cone',
      dollarCap,
      capIsPoint1: collared && p1 <= dollarCap,
      inverted: curve.floor > curve.cap,
      literalP2: p2 / rref,
      netConeIcap: coneDay - easDay,
      netConeUcap: (coneDay - easDay) / rref,
      grossConeUcap: coneDay / rref,
      rr,
      supply,
      segment: segmentOf(curve, supply),
      price,
      uncappedPrice,
      priceAtTarget: priceAt(curve, rr),
      uncappedAtTarget,
      capBindsAtTarget: collared && !curve.flat && uncappedAtTarget > curve.cap,
      cleared,
      shortfall: rr - cleared,
      beyondCurve: supply > curve.q3,
      annual: cleared * price * DAYS,
    };
  }

  const PRESETS = [
    { label: '2029/30 RTO, ilan edilen', values: { ...DEFAULTS } },
    { label: '2029/30, FRR düşülmüş', values: { ...DEFAULTS, rr: 147779.5, supply: 147779.5 } },
    {
      // Posted UCAP CONE 776.14 and E&AS 450.448, times 0.79 and 365, rounded to the dollar.
      label: '2028/29 gerçek sonuç',
      values: { coneYear: 223800, easYear: 129887, rref: 0.79, rr: 145149.085, supply: 138317.8, collar: 'var' },
    },
    { label: 'Bol arz, tabanda', values: { ...DEFAULTS, supply: 165000 } },
    { label: 'Collar yok, 2030/31 şekli', values: { ...DEFAULTS, collar: 'yok' } },
  ];

  function sweep(r) {
    const low = Math.min(0.97 * r.rr, r.supply);
    const high = Math.max(r.q3, r.supply);
    const steps = 64;
    const points = [];
    for (let i = 0; i <= steps; i += 1) points.push(low + ((high - low) * i) / steps);
    points.push(r.q1, r.q2, r.q3, r.qa, r.qc, r.rr, r.supply);
    return [...new Set(points)].filter((q) => q >= low && q <= high).sort((a, b) => a - b);
  }

  KB.registerLab({
    id: 'vrr-egrisi',
    title: 'PJM VRR eğrisi',
    defaults: DEFAULTS,
    compute,

    mount(el, api) {
      const { num } = api.format;
      const dollars = (value) => `$${num(value, 2)}`;
      const mw = (value) => num(value, 1);
      const billions = (value) => `$${num(value / 1e9, 2)} milyar`;

      api.example('Örnek: PJM 2029/30 RTO parametreleri. Arz temsilîdir, gereksinime eşit alındı. 2029/30 BRA penceresi 2026-12-09 ile 2026-12-15 arası, yani bu fiyat gerçek sonuç değil.');
      api.presets(PRESETS);

      api.group('Maliyet');
      api.number('coneYear', {
        label: 'Gross CONE',
        unit: '$/MW-yr ICAP',
        ...LIMITS.cost,
        step: 1,
        decimals: 0,
        help: 'Referans santral: tek GE 7HA türbinli CT. 2029/30 RTO değeri beş CONE bölgesinin ortalaması.',
      });
      api.number('easYear', {
        label: 'Net E&AS Revenue Offset',
        unit: '$/MW-yr ICAP',
        ...LIMITS.cost,
        step: 1,
        decimals: 0,
        help: 'Referans santralin enerji ve yan hizmet geliri. RTO değeri 21 bölgenin 67. yüzdeliği.',
      });

      api.group('Eğrinin yeri');
      api.slider('rref', {
        label: 'Referans kaynağın ELCC sınıf puanı',
        unit: 'oran',
        ...LIMITS.rref,
        step: 0.01,
        decimals: 2,
        help: 'ICAP fiyatını UCAP fiyatına çevirir. Puan düşerse tavan ve taban yükselir.',
      });
      api.number('rr', {
        label: 'Reliability Requirement',
        unit: 'MW UCAP',
        ...LIMITS.rr,
        step: 0.1,
        decimals: 1,
        help: 'Eğri bu miktara göre yerleşir. Bir LDA için kendi gereksinimini, CONE ve E&AS değerini gir.',
      });

      api.group('Arz ve kural');
      api.slider('supply', {
        label: 'Teklif edilen arz',
        unit: 'MW UCAP',
        min: (v) => Math.floor(SLIDER.low * v.rr),
        max: (v) => Math.ceil(SLIDER.high * v.rr),
        step: 0.1,
        decimals: 1,
        help: 'Bütün teklifler eğrinin altında varsayılır, fiyat eğriden okunur. Kaydırıcı gereksinimin yüzde 90 ile 112 aralığını tarar, kutuya 0 ile 600.000 MW arası yazılabilir.',
      });
      api.choice('collar', {
        label: 'Collar',
        options: [
          { value: 'var', label: 'Var: 2028/29, 2029/30' },
          { value: 'yok', label: 'Yok: 2030/31 ve sonrası' },
        ],
        help: 'Collar tavan ve taban demek. Tarife onu 2030/31 teslimat yılından itibaren kaldırıyor.',
      });

      api.formula((v, r, tex) => {
        const n = (value) => tex(value, 2);
        const q = (value) => tex(value, 1);
        const a = tex(1.15, 2);
        const b = tex(0.75, 2);
        const c = tex(0.2, 1);
        const unit = String.raw`\ \text{\$/MW-day}`;
        const lines = [
          String.raw`P_1 = \dfrac{\max(${a}\,\text{CONE} - ${b}\,\text{E\&AS},\ ${c}\,\text{CONE})}{R_{ref}}`,
          String.raw`= \dfrac{\max(${a} \times ${tex(r.coneDay, 3)} - ${b} \times ${tex(r.easDay, 3)},\ ${c} \times ${tex(r.coneDay, 3)})}{${n(v.rref)}}`,
          String.raw`= \dfrac{\max(${tex(1.15 * r.coneDay, 3)} - ${tex(0.75 * r.easDay, 3)},\ ${tex(r.branchCone, 3)})}{${n(v.rref)}} = ${n(r.p1)}${unit}`,
          String.raw`P_2 = ${tex(0.5, 1)} \times ${n(r.p1)} = ${n(r.p2)}${unit}`,
          String.raw`Q_1 = ${tex(0.99, 2)} \times ${q(v.rr)} = ${q(r.q1)}\ \text{MW}`,
          String.raw`Q_2 = ${tex(1.015, 3)} \times ${q(v.rr)} = ${q(r.q2)}\ \text{MW}`,
          String.raw`Q_3 = ${tex(1.06, 2)} \times ${q(v.rr)} = ${q(r.q3)}\ \text{MW}`,
        ];

        if (r.collared) {
          lines.push(
            String.raw`\overline P = \min\left(\dfrac{${tex(CAP_ICAP, 2)}}{${n(v.rref)}},\ ${n(r.p1)}\right) = \min(${n(r.dollarCap)},\ ${n(r.p1)}) = ${n(r.cap)}${unit}`,
            String.raw`\underline P = \dfrac{${tex(FLOOR_ICAP, 2)}}{${n(v.rref)}} = ${n(r.floor)}${unit}`,
          );
        }

        if (r.collared && !r.flat) {
          if (r.capIsPoint1) {
            lines.push(String.raw`Q_a = Q_1 = ${q(r.qa)}\ \text{MW}`);
          } else if (r.cap >= r.p2) {
            lines.push(String.raw`Q_a = Q_1 + \dfrac{P_1 - \overline P}{P_1 - P_2}(Q_2 - Q_1) = ${q(r.q1)} + \dfrac{${n(r.p1)} - ${n(r.cap)}}{${n(r.p1 - r.p2)}} \times ${q(r.q2 - r.q1)} = ${q(r.qa)}\ \text{MW}`);
          } else {
            lines.push(String.raw`Q_a = Q_2 + \dfrac{P_2 - \overline P}{P_2}(Q_3 - Q_2) = ${q(r.q2)} + \dfrac{${n(r.p2)} - ${n(r.cap)}}{${n(r.p2)}} \times ${q(r.q3 - r.q2)} = ${q(r.qa)}\ \text{MW}`);
          }
          if (r.floor >= r.p2) {
            lines.push(String.raw`Q_c = Q_1 + \dfrac{P_1 - \underline P}{P_1 - P_2}(Q_2 - Q_1) = ${q(r.q1)} + \dfrac{${n(r.p1)} - ${n(r.floor)}}{${n(r.p1 - r.p2)}} \times ${q(r.q2 - r.q1)} = ${q(r.qc)}\ \text{MW}`);
          } else {
            lines.push(String.raw`Q_c = Q_2 + \dfrac{P_2 - \underline P}{P_2}(Q_3 - Q_2) = ${q(r.q2)} + \dfrac{${n(r.p2)} - ${n(r.floor)}}{${n(r.p2)}} \times ${q(r.q3 - r.q2)} = ${q(r.qc)}\ \text{MW}`);
          }
        }

        const S = q(v.supply);
        const slope = String.raw`${n(r.p1)} - \dfrac{${n(r.p1 - r.p2)}}{${q(r.q2 - r.q1)}} \times (${S} - ${q(r.q1)})`;
        const tail = String.raw`\dfrac{${n(r.p2)} \times (${q(r.q3)} - ${S})}{${q(r.q3 - r.q2)}}`;
        if (r.segment === 'flat') {
          lines.push(String.raw`\text{VRR}(${S}) = ${n(r.price)}${unit}`);
        } else if (r.segment === 'cap') {
          const corner = r.collared ? 'Q_a' : 'Q_1';
          lines.push(String.raw`${S} \le ${corner} = ${q(r.qa)}\ \Rightarrow\ \text{VRR}(${S}) = ${n(r.price)}${unit}`);
        } else if (r.segment === 'upper') {
          lines.push(String.raw`\text{VRR}(${S}) = P_1 - \dfrac{P_1 - P_2}{Q_2 - Q_1}(Q - Q_1) = ${slope} = ${n(r.price)}${unit}`);
        } else if (r.segment === 'lower') {
          lines.push(String.raw`\text{VRR}(${S}) = P_2\,\dfrac{Q_3 - Q}{Q_3 - Q_2} = ${tail} = ${n(r.price)}${unit}`);
        } else {
          const corner = r.collared ? 'Q_c' : 'Q_3';
          lines.push(String.raw`${S} \ge ${corner} = ${q(r.qc)}\ \Rightarrow\ \text{VRR}(${S}) = ${n(r.price)}${unit}`);
        }

        lines.push(String.raw`\text{Yıllık değer} = ${q(r.cleared)} \times ${n(r.price)} \times ${tex(DAYS, 0)} = ${tex(r.annual / 1e9, 2)}\ \text{milyar \$}`);
        return lines;
      });

      api.text((v, r) => {
        const lead = `Takas fiyatı ${dollars(r.price)}/MW-day.`;
        if (r.segment === 'flat') return `${lead} Eğri bu girdilerde tek fiyatta düz.`;
        if (r.segment === 'cap') {
          if (!r.collared || r.capIsPoint1) return `${lead} Arz Q₁ noktasında ya da solunda, fiyat P₁ üzerinde duruyor.`;
          return `${lead} Arz tavan bölgesinde. Collar'sız çizgi ${dollars(r.uncappedPrice)} derdi, tavan ${dollars(r.uncappedPrice - r.price)} kesiyor.`;
        }
        if (r.segment === 'floor') {
          if (!r.collared) return `${lead} Arz eğrinin sonunda, fiyat sıfıra indi.`;
          return `${lead} Arz taban bölgesinde. Collar'sız çizgi ${dollars(r.uncappedPrice)} derdi, taban fiyatı burada tutuyor.`;
        }
        if (!r.collared) return `${lead} Arz eğik bölümde.`;
        return `${lead} Arz eğik bölümde, tavan ve taban bu noktada bağlayıcı değil.`;
      });

      api.text((v, r) => {
        const gap = Math.abs(r.shortfall);
        if (gap < 0.05) return 'Temizlenen miktar gereksinime eşit.';
        const side = r.shortfall > 0 ? 'altında' : 'üstünde';
        return `Temizlenen miktar gereksinimin ${mw(gap)} MW ${side}.`;
      });

      api.text((v, r) => (r.capBindsAtTarget
        ? `Tavan hedefin kendisinde bağlıyor: gereksinim noktasında çizgi ${dollars(r.uncappedAtTarget)}, tavanlı fiyat ${dollars(r.priceAtTarget)}.`
        : ''));

      api.text((v, r) => (r.collared && !r.flat && r.cap < r.netConeUcap
        ? `Tavan, Net CONE değerinin altında: ${dollars(r.cap)} ve ${dollars(r.netConeUcap)}, ikisi de UCAP.`
        : ''));

      api.text((v, r) => (r.beyondCurve
        ? `Arz Q₃ noktasını (${mw(r.q3)} MW) geçti. PJM'in ilan ettiği eğri burada bitiyor, bu yüzden fazlası temizlenmiş sayılmadı.`
        : ''));

      api.text((v, r) => (r.inverted
        ? `Tavan (${dollars(r.cap)}) tabanın (${dollars(r.floor)}) altına düştü. Tarife bu durumu tanımlamıyor. Burada taban geçerli sayıldı, yani eğri taban fiyatında düz.`
        : ''));

      api.table((v, r) => ({
        caption: 'Takas sonucu',
        columns: ['Kalem', 'Değer', 'Birim'],
        rows: [
          ['Takas fiyatı', num(r.price, 2), '$/MW-day UCAP'],
          ...(r.collared ? [["Collar'sız çizginin fiyatı", num(r.uncappedPrice, 2), '$/MW-day UCAP']] : []),
          ['Temizlenen miktar', mw(r.cleared), 'MW UCAP'],
          ['Gereksinim eksi temizlenen', mw(r.shortfall), 'MW UCAP'],
          ['Net CONE', num(r.netConeUcap, 2), '$/MW-day UCAP'],
          ['Gross CONE', num(r.grossConeUcap, 2), '$/MW-day UCAP'],
          { total: true, cells: ['Yıllık değer', billions(r.annual), 'temizlenen × fiyat × 365'] },
        ],
      }));

      api.table((v, r) => ({
        caption: 'Eğrinin noktaları',
        columns: ['Nokta', 'Fiyat, $/MW-day', 'Miktar, MW UCAP'],
        rows: [
          ['Point 1, RR × 0,99', num(r.p1, 2), mw(r.q1)],
          ['Point 2, RR × 1,015', num(r.p2, 2), mw(r.q2)],
          ['Point 3, RR × 1,06', num(0, 2), mw(r.q3)],
          ...r.points.map((point) => [`PJM Point (${point.id})`, num(point.price, 2), mw(point.mw)]),
        ],
      }));

      api.chart((v, r) => {
        const points = sweep(r);
        const at = (q) => compute({ ...v, supply: q });
        const collarLine = { name: 'VRR, tavan ve tabanlı', points: points.map((q) => [q, at(q).price]) };
        const bareLine = { name: r.collared ? "Collar'sız çizgi" : 'VRR', points: points.map((q) => [q, at(q).uncappedPrice]) };
        const lastQ = points[points.length - 1];
        return {
          type: 'line',
          title: 'VRR eğrisi, $/MW-day UCAP. Dikey çizgi arzı gösterir.',
          // The axis rounds up past the data, and that last tick sits under the end label.
          x: { label: 'UCAP, MW', format: (q) => (q > lastQ ? '' : num(q, 0)) },
          y: { format: (value) => num(value, 2) },
          // Later series paint on top, and the two lines share the slope. The collared curve
          // goes last so it stays whole.
          series: r.collared ? [bareLine, collarLine] : [bareLine],
          marker: v.supply,
        };
      });

      api.text((v, r) => `Attachment DD §5.10 nokta (2) metni Point 2 fiyatını ikinci kez ELCC puanına böler gibi okunuyor: ${dollars(r.literalP2)}. PJM'in ilan ettiği eğriler tek böler, burada da ${dollars(r.p2)} kullanıldı.`);

      api.note("FRR uyarısı, 2026-11-01 itibarıyla: 2029/30 RTO satırındaki 158.712,4 MW, FRR yükümlülüğü düşülmemiş görünüyor. Düşülürse gereksinim 147.779,5 MW olur ve eğri yaklaşık 11.060 MW sola kayar, fiyatlar değişmez. PJM yeniden ilan edebilir. RPM'e özgü bir arzı ilan edilen 2029/30 noktalarıyla kıyaslama. Güncel eğri BRA'dan 30 gün önce bekleniyor ve IRAS kararına (ER26-3515) bağlı.");
      api.note('Arz dikey bir çizgi olarak alındı: teklif fiyatları, LDA kısıtları ve collar kalkınca devreye girecek ek arz modelde yok. Manual 18 de arz eğriyi ıskaladığında arzı dikey uzatır ve fiyatı VRR eğrisinden okur.');
      api.note('Tasarım: VRR hedefin ötesindeki miktara da düşen bir fiyat öder, bu yüzden dikey bir hedef çizgisi değil, yönetimsel olarak çizilmiş parça parça doğrusal bir eğridir. NYISO Net CONE ile sıfır noktasından geçen tek doğru kullanır, MISO ve ISO-NE dış bükey bir marjinal güvenilirlik eğrisini ölçekler.');
    },
  });
})();
