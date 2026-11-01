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
    errorNumberLocale: 'tr',
    // BEGIN LANGUAGE COPY
    // Presentation catalogue; compute inputs and results keep their original values.
    strings: {
      "en": {
        "c0": "Load",
        "c1": "hours",
        "c2": "Total",
        "c3": "Difference",
        "c4": "Ratio",
        "c5": "Revenue",
        "c6": "Cost",
        "c7": "Credit",
        "c8": "Deviation",
        "c9": "deviation",
        "c10": "Window",
        "c11": "Output (q)",
        "c12": "Run time (h)",
        "c13": "Energy offer (c)",
        "c14": "No-load cost (N)",
        "c15": "$/hour",
        "c16": "Start-up cost (S)",
        "c17": "LSE-1 deviation",
        "c18": "LSE-2 deviation",
        "c19": "Virtual INC deviation",
        "c20": "Generator deviation",
        "c21": "Load + exports",
        "c22": "Evening cost",
        "c23": "Evening revenue",
        "c24": "Virtual INC",
        "c25": "Generator (off dispatch)",
        "c26": "{p0} must be a number.",
        "c27": "{p0} must be between {p1} and {p2} {p3}. The calculation used {p4} {p5}.",
        "c28": "Research-note example",
        "c29": "LMP above break-even",
        "c30": "Running at Pmax",
        "c31": "Evening loss too",
        "c32": "No deviations",
        "c33": "Make-whole and uplift allocation",
        "c34": "Range: {p0} to {p1} {p2}.",
        "c35": "Example: unit C starts for one hour and generates 20 MW at Pmin. Unit B sets LMP at $35. The numbers are illustrative.",
        "c36": "Morning period: unit C",
        "c37": "Must be between Pmin and Pmax.",
        "c38": "The upper bound is FERC Order 831's verified-cost cap. Costs above it are excluded here.",
        "c39": "The floor is the MISO and SPP offer floor; the cap is the PJM energy-component scarcity cap.",
        "c40": "Evening period: same unit, same day",
        "c41": "Who pays for the credit?",
        "c42": "PJM M28: once both the 5% and 5 MWh/hour thresholds are crossed, the full deviation counts.",
        "c43": "The allocation base for the reliability category.",
        "c44": "Input outside the range. {p0}",
        "c45": "no break-even LMP",
        "c46": "Period by period",
        "c47": "Daily netting",
        "c48": "Daily credit",
        "c49": "rate undefined",
        "c50": "Reliability rate",
        "c51": "reliability rate undefined",
        "c52": "The unit generates 0 MW; no LMP can cover its cost.",
        "c53": "Break-even LMP is {p0} $/MWh.",
        "c54": "Unit C receives a {p0} $ credit. {p1}",
        "c55": "Revenue covers cost: no credit, and the unit keeps a {p0} $ surplus. {p1}",
        "c56": " The unit is at Pmin and another unit is marginal. LMP stays below its offer because C cannot set the price.",
        "c57": " LMP is below the offer while the unit is above Pmin. SCED would not choose this output: each additional MWh raises the credit by {p0} $.",
        "c58": " The unit is at Pmax with LMP above its offer. Its {p0} $ energy margin covers part of start-up and no-load cost.",
        "c59": " The evening period adds {p0} $, bringing the daily credit to {p1} $.",
        "c60": "Daily credit of {p0} $, allocated by deviation",
        "c61": "Participant",
        "c62": "Deviation, MWh",
        "c63": "Rate, $/MWh",
        "c64": "Share, $",
        "c65": "undefined",
        "c66": "Unallocated",
        "c67": "There are no deviations, so {p0} $ cannot be allocated to this base. Look at the load-based rate instead.",
        "c68": "Same credit, two allocation bases. PJM's BORCA analysis determines which applies",
        "c69": "Category",
        "c70": "Base, MWh",
        "c71": "Reliability (load + exports)",
        "c72": "Netting window: one day, two runs",
        "c73": "Rules that use it",
        "c74": "Payment, $",
        "c75": "Morning period: cost, revenue and credit by LMP, $",
        "c76": "The rate comes from a toy market, which explains the large 50 $/MWh value. In PJM's first half of 2026, RTO deviation averaged 1.288 $/MWh, or 3.121 $/MWh including East deviation and LOC. This simplified calculation omits day-ahead credits, reserve revenue, MRNO and LOC."
      },
      "tr": {
        "c0": "Yük",
        "c1": "saat",
        "c2": "Toplam",
        "c3": "Fark",
        "c4": "Oran",
        "c5": "Gelir",
        "c6": "Maliyet",
        "c7": "Kredi",
        "c8": "Sapma",
        "c9": "sapma",
        "c10": "Pencere",
        "c11": "Üretim (q)",
        "c12": "Çalışma süresi (h)",
        "c13": "Enerji teklifi (c)",
        "c14": "Yüksüz maliyet, no-load (N)",
        "c15": "$/saat",
        "c16": "Başlatma maliyeti, start-up (S)",
        "c17": "LSE-1 sapması",
        "c18": "LSE-2 sapması",
        "c19": "Sanal INC sapması",
        "c20": "Üretici sapması",
        "c21": "Yük + ihracat",
        "c22": "Akşam maliyeti",
        "c23": "Akşam geliri",
        "c24": "Sanal INC",
        "c25": "Üretici (dispatch dışı)",
        "c26": "{p0} bir sayı olmalı.",
        "c27": "{p0} {p1} ile {p2} {p3} arasında olmalı. Hesap {p4} {p5} ile yapıldı.",
        "c28": "Not örneği",
        "c29": "LMP başabaşın üstünde",
        "c30": "Pmax'ta çalışıyor",
        "c31": "Akşam da zararda",
        "c32": "Hiç sapma yok",
        "c33": "Make-whole ve uplift dağıtımı",
        "c34": "Aralık: {p0} ile {p1} {p2}.",
        "c35": "Örnek: C ünitesi tek saat için devreye giriyor ve Pmin'de, 20 MW üretiyor. LMP'yi B ünitesi 35 $ yapıyor. Sayılar temsilîdir.",
        "c36": "Sabah dönemi: C ünitesi",
        "c37": "Pmin ile Pmax arasında olmalı.",
        "c38": "Üst sınır FERC Order 831'in doğrulanmış maliyet tavanı. Üstündeki maliyet bu hesapta yok.",
        "c39": "Taban MISO ve SPP teklif tabanı, tavan PJM enerji bileşeni kıtlık tavanı.",
        "c40": "Akşam dönemi: aynı ünite, aynı gün",
        "c41": "Krediyi kim öder",
        "c42": "PJM M28: %5 ve saatte 5 MWh eşiğini geçince sapmanın tamamı sayılır.",
        "c43": "Güvenilirlik sınıfının tabanı.",
        "c44": "Aralık dışı girdi. {p0}",
        "c45": "başabaş LMP yok",
        "c46": "Dönem dönem",
        "c47": "Gün bazında",
        "c48": "Günün kredisi",
        "c49": "oran tanımsız",
        "c50": "Güvenilirlik oranı",
        "c51": "güvenilirlik oranı tanımsız",
        "c52": "Ünite 0 MW üretiyor, hiçbir LMP maliyetini karşılamaz.",
        "c53": "Başabaş LMP {p0} $/MWh.",
        "c54": "C ünitesine {p0} $ kredi ödenir. {p1}",
        "c55": "Gelir maliyeti karşılıyor, kredi yok ve {p0} $ fazlası ünitede kalır. {p1}",
        "c56": " Ünite Pmin'de, marjinal olan başka ünite. LMP teklifin altında kalıyor, çünkü C fiyat koyamıyor.",
        "c57": " LMP teklifin altında ama ünite Pmin'in üstünde. SCED bu MW'ı seçmezdi: her ek MWh krediyi {p0} $ büyütür.",
        "c58": " Ünite Pmax'ta ve LMP teklifinin üstünde. {p0} $ enerji marjı başlatma ve yüksüz maliyetin bir kısmını karşılar.",
        "c59": " Akşam dönemi için {p0} $ daha ödenir, günün kredisi {p1} $ olur.",
        "c60": "Günün kredisi {p0} $, sapma payına göre",
        "c61": "Katılımcı",
        "c62": "Sapma, MWh",
        "c63": "Oran, $/MWh",
        "c64": "Pay, $",
        "c65": "tanımsız",
        "c66": "Dağıtılamayan",
        "c67": "Sapma yok, bu yüzden {p0} $ bu tabana dağıtılamıyor. Oran yerine yük tabanına bak.",
        "c68": "Aynı kredi, iki taban. Hangisinin geçerli olduğuna PJM'in BORCA analizi karar verir",
        "c69": "Sınıf",
        "c70": "Taban, MWh",
        "c71": "Güvenilirlik (yük + ihracat)",
        "c72": "Netleştirme penceresi, bir gün iki çalışma",
        "c73": "Geçerli olduğu kural",
        "c74": "Ödeme, $",
        "c75": "Sabah dönemi: LMP'ye göre maliyet, gelir ve kredi, $",
        "c76": "Oran bir oyuncak pazardan geliyor, bu yüzden 50 $/MWh büyük. PJM'de 2026 ilk yarısında RTO deviation oranının ortalaması 1,288 $/MWh, East deviation ve LOC ile birlikte 3,121 $/MWh idi. Hesap sadeleştirilmiştir: gün öncesi kredisi, rezerv geliri, MRNO ve LOC burada yoktur."
      }
    },
    // END LANGUAGE COPY
    id: 'uplift-makewhole',
    title: 'Make-whole ve uplift dağıtımı',
    defaults: DEFAULTS,
    compute,

    mount(el, api) {
      const localNumber = (value) => api.format.num(value, Number.isInteger(value) ? 0 : 2);
      const { num, money } = api.format;

      // Every box says its range, since the browser shows min and max only on submit.
      const field = (key, extra) => {
        const limit = LIMITS[key];
        const range = api.t('c34', { p0: localNumber(limit.min), p1: localNumber(limit.max), p2: limit.unit });
        return { ...limit, help: extra ? `${extra} ${range}` : range };
      };

      api.example(api.t('c35'));
      api.presets(PRESETS);

      api.group(api.t('c36'));
      api.slider('mw', {
        ...LIMITS.mw,
        min: (v) => v.pmin,
        max: (v) => Math.max(v.pmax, v.pmin),
        help: api.t('c37'),
      });
      api.number('pmin', field('pmin'));
      api.number('pmax', field('pmax'));
      api.number('hours', field('hours'));
      api.number('offer', field('offer', api.t('c38')));
      api.number('noLoad', field('noLoad'));
      api.number('start', field('start'));
      api.slider('lmp', {
        ...field('lmp', api.t('c39')),
        min: (v) => Math.min(-50, v.lmp),
        max: (v) => Math.max(200, v.lmp),
      });

      api.group(api.t('c40'));
      api.number('secondCost', field('secondCost'));
      api.number('secondRevenue', field('secondRevenue'));

      api.group(api.t('c41'));
      api.number('devLse1', field('devLse1'));
      api.number('devLse2', field('devLse2'));
      api.number('devInc', field('devInc'));
      api.number('devGen', field('devGen', api.t('c42')));
      api.number('load', field('load', api.t('c43')));

      api.text((v, r) => (r.warnings.length ? api.t('c44', { p0: r.warnings.join(' ') }) : ''));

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
          ? api.t('c52')
          : api.t('c53', { p0: num(r.breakeven, 2) });
        const start = r.credit > 0
          ? api.t('c54', { p0: money(r.credit), p1: even })
          : api.t('c55', { p0: money(-r.gap), p1: even });
        let position = '';
        if (i.lmp < i.offer) {
          position = r.atPmin
            ? api.t('c56')
            : api.t('c57', { p0: num(i.offer - i.lmp, 2) });
        } else if (r.atPmax && i.lmp > i.offer) {
          position = api.t('c58', { p0: money(r.energyMargin) });
        }
        const evening = r.second.credit > 0
          ? api.t('c59', { p0: money(r.second.credit), p1: money(r.allocated) })
          : '';
        return start + position + evening;
      });

      api.table((v, r) => ({
        caption: api.t('c60', { p0: money(r.allocated) }),
        columns: [api.t('c61'), api.t('c62'), api.t('c63'), api.t('c64')],
        rows: [
          ...r.deviations.map((row) => [row.label, num(row.mwh, 1), r.deviationTotal > 0 ? num(r.rate, 2) : api.t('c65'), money(row.share)]),
          ...(r.unallocated > 0 ? [[api.t('c66'), num(0, 1), '', money(r.unallocated)]] : []),
          { total: true, cells: [api.t('c2'), num(r.deviationTotal, 1), r.deviationTotal > 0 ? num(r.rate, 2) : api.t('c65'), money(r.allocated)] },
        ],
      }));

      api.text((v, r) => (r.unallocated > 0
        ? api.t('c67', { p0: money(r.unallocated) })
        : ''));

      api.table((v, r) => ({
        caption: api.t('c68'),
        columns: [api.t('c69'), api.t('c70'), api.t('c63')],
        rows: [
          [api.t('c8'), num(r.deviationTotal, 1), r.deviationTotal > 0 ? num(r.rate, 2) : api.t('c65')],
          [api.t('c71'), num(r.inputs.load, 1), r.inputs.load > 0 ? num(r.reliabilityRate, 2) : api.t('c65')],
        ],
      }));

      api.table((v, r) => ({
        caption: api.t('c72'),
        columns: [api.t('c10'), api.t('c73'), api.t('c74')],
        rows: [
          [api.t('c46'), 'PJM balancing, MISO real-time, ISO-NE (Minimum Run Time), SPP RUC', money(r.byPeriod)],
          [api.t('c47'), 'NYISO day-ahead, MISO day-ahead', money(r.byDay)],
          { total: true, cells: [api.t('c3'), '', money(r.byPeriod - r.byDay)] },
        ],
      }));

      api.chart((v, r) => {
        const prices = sweep(r);
        const at = (price) => unitAt(r.inputs, price);
        return {
          type: 'line',
          title: api.t('c75'),
          x: { label: 'LMP, $/MWh', format: (price) => num(price, 0) },
          y: { format: (value) => money(value) },
          series: [
            { name: api.t('c6'), points: prices.map((price) => [price, at(price).cost]) },
            { name: api.t('c5'), points: prices.map((price) => [price, at(price).revenue]) },
            { name: api.t('c7'), points: prices.map((price) => [price, at(price).credit]) },
          ],
          marker: r.inputs.lmp,
        };
      });

      api.note(api.t('c76'));
    },
  });
})();
