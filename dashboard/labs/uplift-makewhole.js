// Make-whole credit, who pays it, and how the netting window changes it.
// Formulas and numbers, from the research notes folder:
//   11-calc-settlement-uplift.md, Calculation 3.4, Calculation 4.1 and
//   "Why the netting window matters".
//   10-calc-clearing-lmp.md, Calculation 14, for the offer and price limits.
(function () {
  'use strict';

  // The runtime sets min and max on the box but lets any number through, so compute enforces
  // these limits itself and reports what it changed.
  const LIMITS = {
    pmin: { label: 'Pmin', unit: 'MW', min: 0, max: 2000, step: 1 },
    pmax: { label: 'Pmax', unit: 'MW', min: 1, max: 2000, step: 1 },
    mw: { label: 'Üretim (q)', unit: 'MW', min: 0, max: 2000, step: 1 },
    hours: { label: 'Çalışma süresi (h)', unit: 'saat', min: 1, max: 24, step: 1 },
    offer: { label: 'Enerji teklifi (c)', unit: '$/MWh', min: 0, max: 2000, step: 1 },
    noLoad: { label: 'Yüksüz maliyet, no-load (N)', unit: '$/saat', min: 0, max: 100000, step: 10 },
    start: { label: 'Başlatma maliyeti, start-up (S)', unit: '$', min: 0, max: 1000000, step: 100 },
    lmp: { label: 'LMP (λ)', unit: '$/MWh', min: -500, max: 3700, step: 1 },
    devLse1: { label: 'LSE-1 sapması', unit: 'MWh', min: 0, max: 1000000, step: 1 },
    devLse2: { label: 'LSE-2 sapması', unit: 'MWh', min: 0, max: 1000000, step: 1 },
    devInc: { label: 'Sanal INC sapması', unit: 'MWh', min: 0, max: 1000000, step: 1 },
    devGen: { label: 'Üretici sapması', unit: 'MWh', min: 0, max: 1000000, step: 1 },
    load: { label: 'Yük + ihracat', unit: 'MWh', min: 0, max: 100000000, step: 1 },
    secondCost: { label: 'Akşam maliyeti', unit: '$', min: 0, max: 1000000, step: 100 },
    secondRevenue: { label: 'Akşam geliri', unit: '$', min: -1000000, max: 1000000, step: 100 },
  };

  const DEFAULTS = {
    mw: 20,
    pmin: 20,
    pmax: 50,
    hours: 1,
    offer: 50,
    noLoad: 200,
    start: 1000,
    lmp: 35,
    devLse1: 14,
    devLse2: 6,
    devInc: 6,
    devGen: 4,
    load: 358,
    secondCost: 1800,
    secondRevenue: 2800,
  };

  const DEVIATIONS = [
    ['devLse1', 'LSE-1'],
    ['devLse2', 'LSE-2'],
    ['devInc', 'Sanal INC'],
    ['devGen', 'Üretici (dispatch dışı)'],
  ];

  const plain = (value) => new Intl.NumberFormat('tr-TR', { maximumFractionDigits: 2 }).format(value);
  const clamp = (value, low, high) => Math.min(Math.max(value, low), high);

  // Out of range is corrected and reported. Not a number at all stops the calculation.
  function readInputs(raw) {
    const merged = { ...DEFAULTS, ...raw };
    const warnings = [];
    const read = (key, low = LIMITS[key].min, high = LIMITS[key].max) => {
      const { label, unit } = LIMITS[key];
      const value = merged[key];
      if (typeof value !== 'number' || !Number.isFinite(value)) throw new Error(`${label} bir sayı olmalı.`);
      const used = clamp(value, low, high);
      if (used !== value) {
        warnings.push(`${label} ${plain(low)} ile ${plain(high)} ${unit} arasında olmalı. Hesap ${plain(used)} ${unit} ile yapıldı.`);
      }
      return used;
    };

    const pmin = read('pmin');
    const pmax = read('pmax', Math.max(LIMITS.pmax.min, pmin));
    const inputs = {
      pmin,
      pmax,
      mw: read('mw', pmin, pmax),
      hours: read('hours'),
      offer: read('offer'),
      noLoad: read('noLoad'),
      start: read('start'),
      lmp: read('lmp'),
      devLse1: read('devLse1'),
      devLse2: read('devLse2'),
      devInc: read('devInc'),
      devGen: read('devGen'),
      load: read('load'),
      secondCost: read('secondCost'),
      secondRevenue: read('secondRevenue'),
    };
    return { inputs, warnings };
  }

  function unitAt(i, lmp) {
    const noLoadCost = i.hours * i.noLoad;
    const energyCost = i.hours * i.mw * i.offer;
    const cost = i.start + noLoadCost + energyCost;
    const revenue = i.hours * i.mw * lmp;
    return { noLoadCost, energyCost, cost, revenue, gap: cost - revenue, credit: Math.max(cost - revenue, 0) };
  }

  function compute(raw) {
    const { inputs: i, warnings } = readInputs(raw);
    const unit = unitAt(i, i.lmp);
    const secondGap = i.secondCost - i.secondRevenue;
    const second = { cost: i.secondCost, revenue: i.secondRevenue, gap: secondGap, credit: Math.max(secondGap, 0) };

    const byPeriod = unit.credit + second.credit;
    const byDay = Math.max(unit.gap + second.gap, 0);
    // The day's charge covers every period the unit lost money in, the PJM segment window.
    const allocated = byPeriod;

    const deviationTotal = DEVIATIONS.reduce((sum, [key]) => sum + i[key], 0);
    const rate = deviationTotal > 0 ? allocated / deviationTotal : 0;
    const deviations = DEVIATIONS.map(([key, label]) => ({ key, label, mwh: i[key], share: i[key] * rate }));
    const mwh = i.hours * i.mw;

    return {
      inputs: i,
      warnings,
      ...unit,
      second,
      energyMargin: mwh * (i.lmp - i.offer),
      breakeven: mwh > 0 ? unit.cost / mwh : null,
      atPmin: i.mw === i.pmin,
      atPmax: i.mw === i.pmax,
      byPeriod,
      byDay,
      allocated,
      deviations,
      deviationTotal,
      rate,
      unallocated: deviationTotal > 0 ? 0 : allocated,
      reliabilityRate: i.load > 0 ? allocated / i.load : 0,
      net: unit.revenue + unit.credit - unit.cost,
    };
  }

  // The tick rule of 06-chart.js at its five-tick width.
  function tickStep(range) {
    const raw = range / 5;
    const magnitude = 10 ** Math.floor(Math.log10(raw));
    const scaled = raw / magnitude;
    return (scaled <= 1 ? 1 : scaled <= 2 ? 2 : scaled <= 5 ? 5 : 10) * magnitude;
  }

  // Grows the range to whole ticks, so the lines run to the axis ends and the end labels
  // sit on them. The chart would widen its axis to these values anyway.
  function snapRange(from, to) {
    let low = from;
    let high = to;
    for (let pass = 0; pass < 4; pass += 1) {
      const step = tickStep(high - low);
      low = Math.floor(low / step) * step;
      high = Math.ceil(high / step) * step;
    }
    return { low, high };
  }

  // Cost, revenue and credit against LMP. Break-even and the current LMP are always points,
  // so the kink is sharp and the marker sits on the line.
  function sweep(r) {
    const i = r.inputs;
    const anchor = r.breakeven === null ? 0 : r.breakeven * 1.5;
    const { low, high: top } = snapRange(
      Math.min(0, i.lmp),
      Math.min(Math.max(anchor, i.lmp * 1.25, i.offer * 1.5, 100), LIMITS.lmp.max),
    );
    const steps = 48;
    const prices = [i.lmp];
    for (let n = 0; n <= steps; n += 1) prices.push(low + ((top - low) * n) / steps);
    if (r.breakeven !== null) prices.push(r.breakeven);
    return [...new Set(prices)].filter((price) => price >= low && price <= top).sort((a, b) => a - b);
  }

  const state = (changes) => ({ ...DEFAULTS, ...changes });

  const PRESETS = [
    { label: 'Not örneği', values: state({}) },
    { label: 'LMP başabaşın üstünde', values: state({ lmp: 120 }) },
    { label: "Pmax'ta çalışıyor", values: state({ mw: 50, lmp: 60 }) },
    { label: 'Akşam da zararda', values: state({ secondRevenue: 1000 }) },
    { label: 'Hiç sapma yok', values: state({ devLse1: 0, devLse2: 0, devInc: 0, devGen: 0 }) },
  ];

  KB.registerLab({
    id: 'uplift-makewhole',
    title: 'Make-whole ve uplift dağıtımı',
    defaults: DEFAULTS,
    compute,

    mount(el, api) {
      const { num, money } = api.format;

      // Every box says its range, since the browser shows min and max only on submit.
      const field = (key, extra) => {
        const limit = LIMITS[key];
        const range = `Aralık: ${plain(limit.min)} ile ${plain(limit.max)} ${limit.unit}.`;
        return { ...limit, help: extra ? `${extra} ${range}` : range };
      };

      api.example('Örnek: C ünitesi tek saat için devreye giriyor ve Pmin\'de, 20 MW üretiyor. LMP\'yi B ünitesi 35 $ yapıyor. Sayılar temsilîdir.');
      api.presets(PRESETS);

      api.group('Sabah dönemi: C ünitesi');
      api.slider('mw', {
        ...LIMITS.mw,
        min: (v) => v.pmin,
        max: (v) => Math.max(v.pmax, v.pmin),
        help: 'Pmin ile Pmax arasında olmalı.',
      });
      api.number('pmin', field('pmin'));
      api.number('pmax', field('pmax'));
      api.number('hours', field('hours'));
      api.number('offer', field('offer', 'Üst sınır FERC Order 831\'in doğrulanmış maliyet tavanı. Üstündeki maliyet bu hesapta yok.'));
      api.number('noLoad', field('noLoad'));
      api.number('start', field('start'));
      api.slider('lmp', {
        ...field('lmp', 'Taban MISO ve SPP teklif tabanı, tavan PJM enerji bileşeni kıtlık tavanı.'),
        min: (v) => Math.min(-50, v.lmp),
        max: (v) => Math.max(200, v.lmp),
      });

      api.group('Akşam dönemi: aynı ünite, aynı gün');
      api.number('secondCost', field('secondCost'));
      api.number('secondRevenue', field('secondRevenue'));

      api.group('Krediyi kim öder');
      api.number('devLse1', field('devLse1'));
      api.number('devLse2', field('devLse2'));
      api.number('devInc', field('devInc'));
      api.number('devGen', field('devGen', 'PJM M28: %5 ve saatte 5 MWh eşiğini geçince sapmanın tamamı sayılır.'));
      api.number('load', field('load', 'Güvenilirlik sınıfının tabanı.'));

      api.text((v, r) => (r.warnings.length ? `Aralık dışı girdi. ${r.warnings.join(' ')}` : ''));

      api.formula((v, r, tex) => {
        const i = r.inputs;
        // tex drops the decimals of a whole number, so these lines stay short.
        const value = (number) => (number < 0 ? `(${tex(number)})` : tex(number));
        const devSum = r.deviations.map((row) => tex(row.mwh)).join(' + ');
        // The rule and its numbers sit on separate lines, so a phone shows the result too.
        return [
          String.raw`\text{Maliyet} = S + h\,(N + q\,c)`,
          String.raw`= ${tex(i.start)} + ${tex(i.hours)} \times (${tex(i.noLoad)} + ${tex(i.mw)} \times ${tex(i.offer)}) = ${tex(r.cost)}\ \text{\$}`,
          String.raw`\text{Gelir} = h\,q\,\lambda = ${tex(i.hours)} \times ${tex(i.mw)} \times ${value(i.lmp)} = ${tex(r.revenue)}\ \text{\$}`,
          String.raw`\text{Kredi} = \max(\text{Maliyet} - \text{Gelir},\ 0)`,
          String.raw`= \max(${tex(r.cost)} - ${value(r.revenue)},\ 0) = ${tex(r.credit)}\ \text{\$}`,
          String.raw`\text{Net} = \text{Gelir} + \text{Kredi} - \text{Maliyet}`,
          String.raw`= ${value(r.revenue)} + ${tex(r.credit)} - ${tex(r.cost)} = ${tex(r.net)}\ \text{\$}`,
          r.breakeven === null
            ? String.raw`q = 0,\ \text{başabaş LMP yok}`
            : String.raw`\lambda^{*} = \frac{\text{Maliyet}}{h\,q} = \frac{${tex(r.cost)}}{${tex(i.hours)} \times ${tex(i.mw)}} = ${tex(r.breakeven)}\ \text{\$/MWh}`,
          String.raw`\text{Dönem dönem} = \sum_{p} \max(\text{Maliyet}_p - \text{Gelir}_p,\ 0)`,
          String.raw`= \max(${tex(r.gap)},\ 0) + \max(${tex(r.second.gap)},\ 0) = ${tex(r.byPeriod)}\ \text{\$}`,
          String.raw`\text{Gün bazında} = \max\Bigl(\sum_{p} (\text{Maliyet}_p - \text{Gelir}_p),\ 0\Bigr)`,
          String.raw`= \max(${value(r.gap)} + ${value(r.second.gap)},\ 0) = ${tex(r.byDay)}\ \text{\$}`,
          ...(r.deviationTotal > 0
            ? [
              String.raw`\text{Oran} = \frac{\text{Günün kredisi}}{\sum \text{sapma}}`,
              String.raw`= \frac{${tex(r.allocated)}}{${devSum}} = ${tex(r.rate)}\ \text{\$/MWh}`,
            ]
            : [String.raw`\sum \text{sapma} = 0,\ \text{oran tanımsız}`]),
          ...(i.load > 0
            ? [
              String.raw`\text{Güvenilirlik oranı} = \frac{\text{Günün kredisi}}{\text{Yük + ihracat}}`,
              String.raw`= \frac{${tex(r.allocated)}}{${tex(i.load)}} = ${tex(r.reliabilityRate)}\ \text{\$/MWh}`,
            ]
            : [String.raw`\text{Yük} = 0,\ \text{güvenilirlik oranı tanımsız}`]),
        ];
      });

      api.text((v, r) => {
        const i = r.inputs;
        const even = r.breakeven === null
          ? 'Ünite 0 MW üretiyor, hiçbir LMP maliyetini karşılamaz.'
          : `Başabaş LMP ${num(r.breakeven, 2)} $/MWh.`;
        const start = r.credit > 0
          ? `C ünitesine ${money(r.credit)} $ kredi ödenir. ${even}`
          : `Gelir maliyeti karşılıyor, kredi yok ve ${money(-r.gap)} $ fazlası ünitede kalır. ${even}`;
        let position = '';
        if (i.lmp < i.offer) {
          position = r.atPmin
            ? ' Ünite Pmin\'de, marjinal olan başka ünite. LMP teklifin altında kalıyor, çünkü C fiyat koyamıyor.'
            : ` LMP teklifin altında ama ünite Pmin'in üstünde. SCED bu MW'ı seçmezdi: her ek MWh krediyi ${num(i.offer - i.lmp, 2)} $ büyütür.`;
        } else if (r.atPmax && i.lmp > i.offer) {
          position = ` Ünite Pmax'ta ve LMP teklifinin üstünde. ${money(r.energyMargin)} $ enerji marjı başlatma ve yüksüz maliyetin bir kısmını karşılar.`;
        }
        const evening = r.second.credit > 0
          ? ` Akşam dönemi için ${money(r.second.credit)} $ daha ödenir, günün kredisi ${money(r.allocated)} $ olur.`
          : '';
        return start + position + evening;
      });

      api.table((v, r) => ({
        caption: `Günün kredisi ${money(r.allocated)} $, sapma payına göre`,
        columns: ['Katılımcı', 'Sapma, MWh', 'Oran, $/MWh', 'Pay, $'],
        rows: [
          ...r.deviations.map((row) => [row.label, num(row.mwh, 1), r.deviationTotal > 0 ? num(r.rate, 2) : 'tanımsız', money(row.share)]),
          ...(r.unallocated > 0 ? [['Dağıtılamayan', num(0, 1), '', money(r.unallocated)]] : []),
          { total: true, cells: ['Toplam', num(r.deviationTotal, 1), r.deviationTotal > 0 ? num(r.rate, 2) : 'tanımsız', money(r.allocated)] },
        ],
      }));

      api.text((v, r) => (r.unallocated > 0
        ? `Sapma yok, bu yüzden ${money(r.unallocated)} $ bu tabana dağıtılamıyor. Oran yerine yük tabanına bak.`
        : ''));

      api.table((v, r) => ({
        caption: 'Aynı kredi, iki taban. Hangisinin geçerli olduğuna PJM\'in BORCA analizi karar verir',
        columns: ['Sınıf', 'Taban, MWh', 'Oran, $/MWh'],
        rows: [
          ['Sapma', num(r.deviationTotal, 1), r.deviationTotal > 0 ? num(r.rate, 2) : 'tanımsız'],
          ['Güvenilirlik (yük + ihracat)', num(r.inputs.load, 1), r.inputs.load > 0 ? num(r.reliabilityRate, 2) : 'tanımsız'],
        ],
      }));

      api.table((v, r) => ({
        caption: 'Netleştirme penceresi, bir gün iki çalışma',
        columns: ['Pencere', 'Geçerli olduğu kural', 'Ödeme, $'],
        rows: [
          ['Dönem dönem', 'PJM balancing, MISO real-time, ISO-NE (Minimum Run Time), SPP RUC', money(r.byPeriod)],
          ['Gün bazında', 'NYISO day-ahead, MISO day-ahead', money(r.byDay)],
          { total: true, cells: ['Fark', '', money(r.byPeriod - r.byDay)] },
        ],
      }));

      api.chart((v, r) => {
        const prices = sweep(r);
        const at = (price) => unitAt(r.inputs, price);
        return {
          type: 'line',
          title: 'Sabah dönemi: LMP\'ye göre maliyet, gelir ve kredi, $',
          x: { label: 'LMP, $/MWh', format: (price) => num(price, 0) },
          y: { format: (value) => money(value) },
          series: [
            { name: 'Maliyet', points: prices.map((price) => [price, at(price).cost]) },
            { name: 'Gelir', points: prices.map((price) => [price, at(price).revenue]) },
            { name: 'Kredi', points: prices.map((price) => [price, at(price).credit]) },
          ],
          marker: r.inputs.lmp,
        };
      });

      api.note('Oran bir oyuncak pazardan geliyor, bu yüzden 50 $/MWh büyük. PJM\'de 2026 ilk yarısında RTO deviation oranının ortalaması 1,288 $/MWh, East deviation ve LOC ile birlikte 3,121 $/MWh idi. Hesap sadeleştirilmiştir: gün öncesi kredisi, rezerv geliri, MRNO ve LOC burada yoktur.');
    },
  });
})();
