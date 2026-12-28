// Two settlement for a generator, and the PJM deviation charge on the same hour.
// Formulas and numbers, from the research notes under data/research_notes/:
//   11-calc-settlement-uplift.md, Calculations 1.1 (A1), 2.1 (B1), 3.4 and 7.1 (F).
//   17-verification-calc-a.md, note 11 table (5 MWh boundary).
//   18-verification-calc-b.md, item o (what the mean rate hides).
(function () {
  'use strict';

  const INTERVALS = 12;
  const MINUTES = 5;
  // PJM H1 2026 means, $/MWh: RTO deviation + East deviation + LOC.
  const UPLIFT_RATE = 1.288 + 0.958 + 0.875;
  // M28 §5.3.2.3: not assessed at or under 5%, and not assessed under 5 MWh for the hour.
  const SHARE_TEST = 0.05;
  const MWH_TEST = 5;
  // Typed decimals land a hair off a boundary, and a boundary here moves money.
  const NEARLY = 1e-9;

  const MW_LIMIT = { min: 0, max: 5000, unit: 'MW' };
  const PRICE_LIMIT = { min: -1000, max: 10000, unit: '$/MWh' };

  // These bounds catch typing errors. They are not market rules.
  const SHARED = {
    daMw: { label: 'Day-ahead satış', ...MW_LIMIT },
    daLmp: { label: 'Day-ahead LMP', ...PRICE_LIMIT },
    rate: { label: 'Sapma payı oranı', min: 0, max: 100, unit: '$/MWh' },
  };
  const HOUR = {
    rtMw: { label: 'Real-time üretim', ...MW_LIMIT },
    rtLmp: { label: 'Real-time LMP', ...PRICE_LIMIT },
  };
  const STEPPED = {
    daCong: { label: 'Day-ahead congestion bileşeni', ...PRICE_LIMIT },
    daLoss: { label: 'Day-ahead loss bileşeni', ...PRICE_LIMIT },
    rtLoss: { label: 'Real-time loss bileşeni', ...PRICE_LIMIT },
  };

  // How far off the schedule a steady hour can run before the charge starts.
  const bandEdge = (daMw) => Math.max(daMw * SHARE_TEST, MWH_TEST);

  const minuteOf = (i) => (i + 1) * MINUTES;
  const SLOTS = Array.from({ length: INTERVALS }, (_, i) => i + 1);
  for (const slot of SLOTS) {
    const minute = minuteOf(slot - 1);
    STEPPED[`mw${slot}`] = { label: `Üretim, dakika ${minute}`, ...MW_LIMIT };
    STEPPED[`lmp${slot}`] = { label: `Real-time LMP, dakika ${minute}`, ...PRICE_LIMIT };
    STEPPED[`cong${slot}`] = { label: `Congestion, dakika ${minute}`, ...PRICE_LIMIT };
  }

  const shown = (value) => Number(value).toLocaleString('tr-TR');

  function check(limits, inputs) {
    for (const [key, { label, min, max, unit }] of Object.entries(limits)) {
      const value = inputs[key];
      if (typeof value !== 'number' || !Number.isFinite(value)) {
        throw new Error(`${label} bir sayı olmalı.`);
      }
      if (value < min || value > max) {
        throw new Error(`${label} ${shown(min)} ile ${shown(max)} ${unit} arasında olmalı. Girilen: ${shown(value)}.`);
      }
    }
  }

  const mean = (values) => values.reduce((sum, value) => sum + value, 0) / values.length;
  const sum = (values) => values.reduce((total, value) => total + value, 0);
  const slotted = (inputs, prefix) => SLOTS.map((slot) => inputs[`${prefix}${slot}`]);

  // Past the share test the whole interval counts, so this is a cliff and not an excess.
  function intervalDeviation(mw, daMw) {
    const size = Math.abs(mw - daMw);
    const past = daMw > 0 ? size / daMw > SHARE_TEST + NEARLY : size > 0;
    return past ? size : 0;
  }

  function assess(devs, rtMw, daMw, rate) {
    const hourly = mean(devs);
    const assessed = hourly >= MWH_TEST - NEARLY;
    const mwh = assessed ? hourly : 0;
    let reason = 'assessed';
    if (rtMw.every((mw) => mw === daMw)) reason = 'none';
    else if (devs.every((dev) => dev === 0)) reason = 'share';
    else if (!assessed) reason = 'mwh';
    const offSchedule = mean(rtMw.map((mw) => Math.abs(mw - daMw)));
    return {
      assessed, reason, hourly, mwh, rate,
      amount: mwh * rate,
      counted: devs.filter((dev) => dev > 0).length,
      // Not a PJM rule. The chart sets it beside the cliff to show what the cliff adds.
      excessOnly: Math.max(offSchedule - bandEdge(daMw), 0) * rate,
    };
  }

  // The DA total splits by the entered components. The RT energy component is what is left
  // of the LMP after congestion and loss, as in the note's example A1.
  function components(inputs, rtMw, rtLmp) {
    const { daMw, daLmp, daCong, daLoss, rtLoss } = inputs;
    const rtCong = slotted(inputs, 'cong');
    const balance = (price) => sum(rtMw.map((mw, i) => ((mw - daMw) * price(i)) / INTERVALS));
    const line = (dayAhead, balancing) => ({ dayAhead, balancing, total: dayAhead + balancing });
    return {
      energy: line(daMw * (daLmp - daCong - daLoss), balance((i) => rtLmp[i] - rtCong[i] - rtLoss)),
      congestion: line(daMw * daCong, balance((i) => rtCong[i])),
      loss: line(daMw * daLoss, balance(() => rtLoss)),
    };
  }

  function compute(inputs) {
    if (inputs.mode !== 'hour' && inputs.mode !== 'intervals') {
      throw new Error('Çözünürlük tek değer ya da 12 aralık olmalı.');
    }
    const stepped = inputs.mode === 'intervals';
    check(SHARED, inputs);
    check(stepped ? STEPPED : HOUR, inputs);

    const { daMw, daLmp, rate } = inputs;
    const rtMw = stepped ? slotted(inputs, 'mw') : [inputs.rtMw];
    const rtLmp = stepped ? slotted(inputs, 'lmp') : [inputs.rtLmp];
    const count = rtMw.length;

    const daRevenue = daMw * daLmp;
    let running = 0;
    const devs = rtMw.map((mw) => intervalDeviation(mw, daMw));
    const intervals = rtMw.map((mw, i) => {
      const amount = ((mw - daMw) * rtLmp[i]) / count;
      running += amount;
      return {
        minute: minuteOf(i), mw, lmp: rtLmp[i], delta: mw - daMw, amount,
        cumulative: running, dev: devs[i],
      };
    });

    const balancing = running;
    const metered = mean(rtMw);
    const rtAverage = mean(rtLmp);
    const deviation = metered - daMw;
    const total = daRevenue + balancing;
    const charge = assess(devs, rtMw, daMw, rate);

    // Order 825: the gap to hourly averages is the covariance of output and price.
    const hourlyBalancing = deviation * rtAverage;

    return {
      stepped, daRevenue, balancing, total, deviation, metered, rtAverage, intervals,
      uplift: charge,
      net: total - charge.amount,
      perMwh: metered > 0 ? total / metered : null,
      physical: sum(rtMw.map((mw, i) => (mw * rtLmp[i]) / count)),
      hedge: daMw * (daLmp - rtAverage),
      hourlyBalancing,
      shape: balancing - hourlyBalancing,
      shareOfPlan: daMw > 0 ? Math.abs(deviation) / daMw : null,
      parts: stepped ? components(inputs, rtMw, rtLmp) : null,
    };
  }

  const flatten = (prefix, list) => Object.fromEntries(list.map((value, i) => [`${prefix}${i + 1}`, value]));

  // Note 11, example A1. Congestion and the flat $1 loss come from the code under Question 1.
  const A1 = {
    daMw: 100,
    daLmp: 50,
    daCong: 3,
    daLoss: 1,
    rtLoss: 1,
    ...flatten('mw', [100, 100, 100, 90, 90, 85, 85, 90, 95, 100, 100, 100]),
    ...flatten('lmp', [48, 47, 50, 62, 70, 75, 72, 66, 58, 52, 50, 49]),
    ...flatten('cong', [2, 2, 2, 8, 12, 14, 13, 9, 5, 3, 2, 2]),
  };

  // Note 11, example F: the same plant across five outcomes.
  const flatHour = (rtMw, rtLmp) => ({ mode: 'hour', daMw: 100, daLmp: 60.27, rtMw, rtLmp });

  const PRESETS = [
    { label: 'Eksik üretim, RT pahalı', values: flatHour(70, 68.31) },
    { label: 'Eksik üretim, RT ucuz', values: flatHour(70, 50.23) },
    { label: 'Fazla üretim, RT pahalı', values: flatHour(130, 68.31) },
    { label: 'Fazla üretim, RT ucuz', values: flatHour(130, 50.23) },
    { label: 'Küçük sapma, bant içinde', values: flatHour(97, 68.31) },
    { label: '12 aralık, fiyat sıçraması', values: { mode: 'intervals', ...A1 } },
  ];

  const axisTop = (v) => Math.min(MW_LIMIT.max, Math.max(200, v.daMw * 2, v.rtMw));

  // Output grid for the charts, with points hugging both sides of the band edges so the jump
  // draws as a jump and not as a slope between two grid points.
  function sweep(v) {
    const top = axisTop(v);
    const edge = bandEdge(v.daMw);
    const step = top / 2000;
    const points = [v.rtMw, v.daMw];
    for (let i = 0; i <= 48; i += 1) points.push((top * i) / 48);
    for (const side of [-1, 1]) {
      for (const offset of [-step, 0, step]) points.push(v.daMw + side * (edge + offset));
    }
    return [...new Set(points)].filter((q) => q >= 0 && q <= top).sort((a, b) => a - b);
  }

  KB.registerLab({
    errorNumberLocale: 'tr',
    // BEGIN LANGUAGE COPY
    // Presentation catalogue; compute inputs and results keep their original values.
    strings: {
      "en": {
        "c0": "Hour",
        "c1": "Item",
        "c2": "Calculation",
        "c3": "Revenue",
        "c4": "Energy",
        "c5": "Minute",
        "c6": "Day-ahead sale",
        "c7": "Deviation charge rate",
        "c8": "Real-time generation",
        "c9": "Day-ahead congestion component",
        "c10": "Day-ahead loss component",
        "c11": "Real-time loss component",
        "c12": "Generation, minute {p0}",
        "c13": "Real-time LMP, minute {p0}",
        "c14": "Congestion, minute {p0}",
        "c15": "{p0} must be a number.",
        "c16": "{p0} must be between {p1} and {p2} {p3}. Entered: {p4}.",
        "c17": "Resolution must be one value or 12 intervals.",
        "c18": "Underproduction, expensive RT",
        "c19": "Underproduction, cheap RT",
        "c20": "Overproduction, expensive RT",
        "c21": "Overproduction, cheap RT",
        "c22": "Small deviation, within the band",
        "c23": "12 intervals, price spike",
        "c24": "Two-settlement system",
        "c25": "Example: a plant that sold 100 MW generates 70 MW while the real-time price exceeds the day-ahead price. The inputs illustrate the mechanism; they do not describe a real plant.",
        "c26": "Resolution",
        "c27": "Flat hour, one value",
        "c28": "12 five-minute intervals",
        "c29": "Day-ahead is hourly and spread evenly over 12 intervals. Generators settle real-time energy every five minutes.",
        "c30": "Day-ahead position",
        "c31": "Real-time, flat hour",
        "c32": "LMP components",
        "c33": "Held constant throughout the hour. The energy component equals LMP minus congestion minus loss.",
        "c34": "min {p0}, {p1}",
        "c35": "Generation, interval average",
        "c36": "Real-time congestion component",
        "c37": "Deviation charge",
        "c38": "PJM first-half 2026 averages, East region: RTO deviation 1.288 + East deviation 0.958 + LOC 0.875.",
        "c39": "Hourly settlement",
        "c40": "Sum of 12 intervals",
        "c41": "Two-settlement total",
        "c42": "Total − deviation charge",
        "c43": "The same total splits into two parts: the real-time value of generation, {p0} $, ",
        "c44": "and the day-ahead versus real-time value of the position, {p0} $. The first is physical revenue; the second is the financial hedge. ",
        "c45": "There is no separate imbalance price: each deviating MWh settles at the same real-time LMP as everyone else's energy.",
        "c46": "Generation is zero. The plant buys back its sale at the real-time price.",
        "c47": "Net revenue is {p0} $ per generated MWh. The day-ahead price is {p1} $.",
        "c48": "No deviation; the deviation charge is zero.",
        "c49": "The deviation is no more than 5% of the schedule; the charge is zero.",
        "c50": "The hourly deviation is {p0} MWh, below the 5 MWh threshold. The charge is zero.",
        "c51": "{p0} intervals exceeded 5%. ",
        "c52": "{p0}The threshold is crossed: the full {p1} MWh is charged, not just the excess.",
        "c53": "With a zero day-ahead schedule the 5% ratio is undefined. This model treats that test as passed; this is a modeling choice.",
        "c54": "Balancing across 12 intervals is {p0} $; using hourly averages it would be {p1} $. ",
        "c55": "The {p0} $ difference is the covariance of output and price.",
        "c56": "Output fell in the high-price intervals.",
        "c57": "Output rose in the high-price intervals.",
        "c58": "Real-time generation, MW",
        "c59": "Revenue by generation, $",
        "c60": "Net revenue",
        "c61": "Without a day-ahead sale",
        "c62": "Deviation charge by generation, $",
        "c63": "PJM rule: full deviation",
        "c64": "If only the excess were charged",
        "c65": "Cumulative balancing amount within the hour, $",
        "c66": "Five-minute settlement",
        "c67": "Hourly average",
        "c68": "Three components, same total",
        "c69": "Component",
        "c70": "Total, $",
        "c71": "Interval breakdown",
        "c72": "Deviation, MW",
        "c73": "Amount, $",
        "c74": "Credits are positive on this screen. PJM, MISO and SPP report the same balancing amount with its sign reversed as a charge; NYISO and ISO-NE report a negative credit. The cash flow is identical.",
        "c75": "The deviation charge uses PJM rules (Manual 28 §5.3.2.3, December 2026). The reference here is the day-ahead schedule, assuming a non-dispatchable unit. A dispatchable unit is counted only after crossing the 10% off-dispatch gate, with desired MW as its reference.",
        "c76": "3.121 $/MWh is the simple average of daily rates in the first half of 2026 (Monitoring Analytics, Q2 2026). A typical day may be lower: January 2026 alone held 91.0 of the 144.5 million dollars of first-half LOC credits. Dispatch Differential LOC, averaging 0.002, is excluded."
      },
      "tr": {
        "c0": "Saat",
        "c1": "Kalem",
        "c2": "Hesap",
        "c3": "Gelir",
        "c4": "Enerji",
        "c5": "Dakika",
        "c6": "Day-ahead satış",
        "c7": "Sapma payı oranı",
        "c8": "Real-time üretim",
        "c9": "Day-ahead congestion bileşeni",
        "c10": "Day-ahead loss bileşeni",
        "c11": "Real-time loss bileşeni",
        "c12": "Üretim, dakika {p0}",
        "c13": "Real-time LMP, dakika {p0}",
        "c14": "Congestion, dakika {p0}",
        "c15": "{p0} bir sayı olmalı.",
        "c16": "{p0} {p1} ile {p2} {p3} arasında olmalı. Girilen: {p4}.",
        "c17": "Çözünürlük tek değer ya da 12 aralık olmalı.",
        "c18": "Eksik üretim, RT pahalı",
        "c19": "Eksik üretim, RT ucuz",
        "c20": "Fazla üretim, RT pahalı",
        "c21": "Fazla üretim, RT ucuz",
        "c22": "Küçük sapma, bant içinde",
        "c23": "12 aralık, fiyat sıçraması",
        "c24": "İki uzlaştırma",
        "c25": "Örnek: 100 MW satmış santral 70 MW üretiyor ve real-time fiyat day-ahead fiyatın üstünde. Girdiler açıklama için seçildi, gerçek bir santrale ait değil.",
        "c26": "Çözünürlük",
        "c27": "Düz saat, tek değer",
        "c28": "12 beş dakikalık aralık",
        "c29": "Day-ahead saatliktir ve 12 aralığa düz dağıtılır. Üretici real-time tarafında beş dakikada bir uzlaşır.",
        "c30": "Day-ahead pozisyon",
        "c31": "Real-time, düz saat",
        "c32": "LMP bileşenleri",
        "c33": "Saat boyu sabit alınır. Enerji bileşeni LMP eksi congestion eksi loss olarak kalır.",
        "c34": "dk {p0}, {p1}",
        "c35": "Üretim, aralık ortalaması",
        "c36": "Real-time congestion bileşeni",
        "c37": "Sapma payı",
        "c38": "PJM, 2026 ilk yarısı ortalamaları, East bölgesi: RTO deviation 1,288 + East deviation 0,958 + LOC 0,875.",
        "c39": "Saatin uzlaştırması",
        "c40": "12 aralığın toplamı",
        "c41": "İki uzlaştırma toplamı",
        "c42": "Toplam − sapma payı",
        "c43": "Aynı toplam iki parçaya ayrılır: üretimin real-time değeri {p0} $ ",
        "c44": "ve pozisyonun day-ahead ile real-time farkı {p0} $. İlk parça fiziksel gelir, ikincisi finansal hedge. ",
        "c45": "Ayrı bir imbalance fiyatı yoktur: her sapma MWh'i herkesin aldığı real-time LMP ile kapanır.",
        "c46": "Üretim sıfır. Santral sattığı enerjiyi real-time fiyattan geri alıyor.",
        "c47": "Üretilen MWh başına {p0} $ kaldı. Day-ahead fiyat {p1} $.",
        "c48": "Sapma yok, sapma payı sıfır.",
        "c49": "Sapma plana göre %5'i geçmiyor, sapma payı sıfır.",
        "c50": "Saatlik sapma {p0} MWh, 5 MWh eşiğinin altında. Sapma payı sıfır.",
        "c51": "{p0} aralık %5'i geçti. ",
        "c52": "{p0}Eşik geçildi, {p1} MWh'in tamamı ücretlenir, yalnızca eşiği aşan kısım değil.",
        "c53": "Day-ahead planı sıfır olduğu için %5 oranı tanımsız. Burada test geçilmiş sayıldı, bu bir modelleme kararıdır.",
        "c54": "12 aralıkta balancing {p0} $, saat ortalamalarıyla {p1} $ olurdu. ",
        "c55": "Fark {p0} $, üretim ile fiyatın kovaryansıdır.",
        "c56": "Üretim, fiyatın yüksek olduğu aralıklarda düştü.",
        "c57": "Üretim, fiyatın yüksek olduğu aralıklarda arttı.",
        "c58": "Real-time üretim, MW",
        "c59": "Üretime göre gelir, $",
        "c60": "Net gelir",
        "c61": "Day-ahead satış yokken",
        "c62": "Üretime göre sapma payı, $",
        "c63": "PJM kuralı: tamamı",
        "c64": "Aşan kısım olsaydı",
        "c65": "Balancing tutarının saat içinde birikmesi, $",
        "c66": "Beş dakikalık",
        "c67": "Saat ortalaması",
        "c68": "Üç bileşen ayrı ayrı, toplam değişmez",
        "c69": "Bileşen",
        "c70": "Toplam, $",
        "c71": "Aralık aralık döküm",
        "c72": "Sapma, MW",
        "c73": "Tutar, $",
        "c74": "Bu ekranda kredi pozitiftir. Aynı balancing tutarını PJM, MISO ve SPP işaretini çevirip charge olarak, NYISO ve ISO-NE negatif kredi olarak yazar. Para aynıdır.",
        "c75": "Sapma payı PJM kuralıdır (Manual 28 §5.3.2.3, Aralık 2026). Burada referans day-ahead programıdır, yani programa bağlı (non-dispatchable) bir ünite varsayılır. Dispatch edilebilen ünite ancak %10 off-dispatch kapısını geçince sayılır ve referansı desired MW olur.",
        "c76": "3,121 $/MWh, 2026 ilk yarısı günlük oranlarının basit ortalamasıdır (Monitoring Analytics, Q2 2026). Tipik bir gün muhtemelen daha düşüktür: ilk yarının 144,5 milyon dolarlık LOC kredisinin 91,0 milyonu yalnız Ocak 2026'dadır. Ortalama 0,002 olan Dispatch Differential LOC oranı dahil değil."
      }
    },
    // END LANGUAGE COPY
    id: 'iki-uzlastirma',
    title: 'İki uzlaştırma',
    defaults: { ...A1, ...flatHour(70, 68.31), rate: UPLIFT_RATE },
    compute,

    mount(el, api) {
      const { num } = api.format;
      const usd = (value) => num(value, 2);
      const inputsBox = el.querySelector('.lab__inputs');
      const outputs = el.querySelector('.lab__outputs');
      const modal = [];

      const only = (node, mode) => {
        modal.push([node, mode]);
        return node;
      };
      const group = (title, mode) => {
        api.group(title);
        const node = inputsBox.lastElementChild;
        return mode ? only(node, mode) : node;
      };
      const number = (limits, key, options) => {
        const { label, unit, min, max } = limits[key];
        api.number(key, { label, unit, min, max, ...options });
      };

      api.example(api.t('c25'));
      api.presets(PRESETS);

      api.choice('mode', {
        label: api.t('c26'),
        options: [
          { value: 'hour', label: api.t('c27') },
          { value: 'intervals', label: api.t('c28') },
        ],
        help: api.t('c29'),
      });

      group(api.t('c30'));
      number(SHARED, 'daMw', { step: 1 });
      number(SHARED, 'daLmp', { step: 0.01, decimals: 4 });

      group(api.t('c31'), 'hour');
      api.slider('rtMw', {
        ...HOUR.rtMw,
        max: axisTop,
        step: 1,
      });
      number(HOUR, 'rtLmp', { step: 0.01, decimals: 4 });

      group(api.t('c32'), 'intervals');
      number(STEPPED, 'daCong', { step: 0.01, decimals: 4 });
      number(STEPPED, 'daLoss', { step: 0.01, decimals: 4 });
      number(STEPPED, 'rtLoss', {
        step: 0.01,
        decimals: 4,
        help: api.t('c33'),
      });

      // Twelve values in one column would run for several screens, so these sit in a grid.
      // The runtime gives a number field no unit cell narrow enough, so the unit is in the label.
      const grid = (title, prefix, unit, step, limits) => {
        const node = group(title, 'intervals');
        node.style.gridTemplateColumns = 'repeat(3, minmax(0, 1fr))';
        node.style.alignItems = 'end';
        for (const slot of SLOTS) {
          const key = `${prefix}${slot}`;
          const { min, max } = limits[key];
          api.number(key, { label: api.t('c34', { p0: minuteOf(slot - 1), p1: unit }), min, max, step, decimals: 4 });
        }
      };
      grid(api.t('c35'), 'mw', 'MW', 1, STEPPED);
      grid('Real-time LMP', 'lmp', '$/MWh', 0.01, STEPPED);
      grid(api.t('c36'), 'cong', '$/MWh', 0.01, STEPPED);

      group(api.t('c37'));
      number(SHARED, 'rate', {
        step: 0.001,
        decimals: 3,
        help: api.t('c38'),
      });

      api.formula((v, r, tex) => {
        // Every digit in use is printed, so the lines can be multiplied out by hand.
        const places = (value) => {
          for (let d = 0; d < 4; d += 1) {
            if (Math.abs(value - Number(value.toFixed(d))) < NEARLY) return d;
          }
          return 4;
        };
        const show = (value) => tex(value, places(value));
        const cash = (value) => tex(value, Math.max(2, places(value)));
        const term = (value) => (value < 0 ? `(${show(value)})` : show(value));
        const signed = (value) => `${value < 0 ? '-' : '+'} ${cash(Math.abs(value))}`;
        const u = r.uplift;
        const lines = [];

        if (r.stepped) {
          lines.push(String.raw`\text{Balancing} = \sum_{i=1}^{12} (q^{RT}_i - q^{DA})\,\lambda^{RT}_i \cdot \tfrac{1}{12}`);
          for (let start = 0; start < INTERVALS; start += 4) {
            const chunk = r.intervals.slice(start, start + 4)
              .map((row) => String.raw`(${show(row.mw)} - ${show(v.daMw)}) \times ${term(row.lmp)}`)
              .join(' + ');
            const open = start === 0 ? String.raw`= \tfrac{1}{12}[\,` : '+\\;';
            const close = start + 4 >= INTERVALS ? String.raw`\,]` : '';
            lines.push(`${open}${chunk}${close}`);
          }
          lines.push(`= ${cash(r.balancing)}\\ \\text{\\$}`);
          lines.push(String.raw`\text{Gelir} = q^{DA}\lambda^{DA} + \text{Balancing} = ${show(v.daMw)} \times ${term(v.daLmp)} ${signed(r.balancing)} = ${cash(r.total)}\ \text{\$}`);
          lines.push(String.raw`\text{Dev}_h = \tfrac{1}{12}\sum_{i=1}^{12} \text{Dev}_i = ${show(sum(r.intervals.map((row) => row.dev)))} / 12 = ${show(u.hourly)}\ \text{MWh}`);
        } else {
          lines.push(String.raw`\text{Gelir} = q^{DA}\lambda^{DA} + (q^{RT} - q^{DA})\lambda^{RT}`);
          lines.push(String.raw`= ${show(v.daMw)} \times ${term(v.daLmp)} + (${show(v.rtMw)} - ${show(v.daMw)}) \times ${term(v.rtLmp)}`);
          lines.push(`= ${cash(r.daRevenue)} ${signed(r.balancing)} = ${cash(r.total)}\\ \\text{\\$}`);
          if (r.shareOfPlan !== null) {
            const passed = r.shareOfPlan > SHARE_TEST + NEARLY;
            lines.push(String.raw`\lvert\Delta\rvert / q^{DA} = ${show(Math.abs(r.deviation))} / ${show(v.daMw)} = \%${show(r.shareOfPlan * 100)} ${passed ? '>' : String.raw`\le`} \%5`);
          }
        }

        lines.push(u.assessed
          ? String.raw`\text{Sapma payı} = ${show(u.mwh)} \times ${show(v.rate)} = ${cash(u.amount)}\ \text{\$}`
          : String.raw`\text{Sapma payı} = 0`);
        lines.push(String.raw`\text{Net} = ${cash(r.total)} - ${cash(u.amount)} = ${cash(r.net)}\ \text{\$}`);
        return lines;
      });

      api.table((v, r) => ({
        caption: api.t('c39'),
        columns: [api.t('c1'), api.t('c2'), '$'],
        rows: [
          [api.t('c6'), `${num(v.daMw, 2)} MW × ${num(v.daLmp, 2)}`, usd(r.daRevenue)],
          ['Balancing', r.stepped ? api.t('c40') : `${usd(r.deviation)} MW × ${num(v.rtLmp, 2)}`, usd(r.balancing)],
          [api.t('c41'), 'Day-ahead + balancing', usd(r.total)],
          [api.t('c37'), `${num(r.uplift.mwh, 3)} MWh × ${num(v.rate, 3)}`, usd(-r.uplift.amount)],
          { total: true, cells: ['Net', api.t('c42'), usd(r.net)] },
        ],
      }));

      api.text((v, r) => api.t('c43', { p0: usd(r.physical) })
        + api.t('c44', { p0: usd(r.hedge) })
        + api.t('c45'));

      api.text((v, r) => (r.perMwh === null
        ? api.t('c46')
        : api.t('c47', { p0: usd(r.perMwh), p1: usd(v.daLmp) })));

      api.text((v, r) => {
        const u = r.uplift;
        if (u.reason === 'none') return api.t('c48');
        if (u.reason === 'share') return api.t('c49');
        if (u.reason === 'mwh') {
          return api.t('c50', { p0: num(u.hourly, 3) });
        }
        const scope = r.stepped ? api.t('c51', { p0: u.counted }) : '';
        return api.t('c52', { p0: scope, p1: num(u.mwh, 3) });
      });

      api.text((v, r) => (r.uplift.assessed && v.daMw === 0
        ? api.t('c53')
        : ''));

      api.text((v, r) => {
        if (!r.stepped) return '';
        const lead = api.t('c54', { p0: usd(r.balancing), p1: usd(r.hourlyBalancing) })
          + api.t('c55', { p0: usd(r.shape) });
        if (Math.abs(r.shape) < 0.005) return lead;
        return `${lead} ${r.shape < 0 ? api.t('c56') : api.t('c57')}`;
      });

      const mwAxis = { label: api.t('c58'), format: (q) => num(q, Number.isInteger(q) ? 0 : 1) };

      // Both hour charts carry two series: the shape reads against its counterfactual, and the
      // chart runtime prints the word null in place of the legend on a single series.
      const netChart = (v) => {
        if (v.mode !== 'hour') return null;
        const at = sweep(v).map((q) => [q, compute({ ...v, rtMw: q })]);
        return {
          type: 'line',
          title: api.t('c59'),
          x: mwAxis,
          y: { format: usd },
          series: [
            { name: api.t('c60'), points: at.map(([q, r]) => [q, r.net]) },
            { name: api.t('c61'), points: at.map(([q, r]) => [q, r.physical]) },
          ],
          marker: v.rtMw,
        };
      };

      const chargeChart = (v) => {
        if (v.mode !== 'hour') return null;
        const at = sweep(v).map((q) => [q, compute({ ...v, rtMw: q }).uplift]);
        return {
          type: 'line',
          title: api.t('c62'),
          x: mwAxis,
          y: { format: usd },
          series: [
            { name: api.t('c63'), points: at.map(([q, u]) => [q, u.amount]) },
            { name: api.t('c64'), points: at.map(([q, u]) => [q, u.excessOnly]) },
          ],
          marker: v.rtMw,
        };
      };

      const buildChart = (v, r) => {
        if (!r.stepped) return null;
        const start = [[0, 0]];
        return {
          type: 'line',
          title: api.t('c65'),
          x: { label: api.t('c5'), format: (minute) => num(minute, 0) },
          y: { format: usd },
          series: [
            { name: api.t('c66'), points: start.concat(r.intervals.map((row) => [row.minute, row.cumulative])) },
            {
              name: api.t('c67'),
              points: start.concat(r.intervals.map((row, i) => [row.minute, (r.hourlyBalancing * (i + 1)) / INTERVALS])),
            },
          ],
        };
      };

      api.chart(netChart);
      only(outputs.lastElementChild, 'hour');
      api.chart(chargeChart);
      only(outputs.lastElementChild, 'hour');
      api.chart(buildChart);
      only(outputs.lastElementChild, 'intervals');

      const EMPTY = { columns: [], rows: [] };

      api.table((v, r) => {
        if (!r.parts) return EMPTY;
        const row = (label, part) => [label, usd(part.dayAhead), usd(part.balancing), usd(part.total)];
        const { energy, congestion, loss } = r.parts;
        return {
          caption: api.t('c68'),
          columns: [api.t('c69'), 'Day-ahead, $', 'Balancing, $', api.t('c70')],
          rows: [
            row(api.t('c4'), energy),
            row('Congestion', congestion),
            row('Loss', loss),
            { total: true, cells: ['LMP', usd(r.daRevenue), usd(r.balancing), usd(r.total)] },
          ],
        };
      });
      only(outputs.lastElementChild, 'intervals');

      api.table((v, r) => {
        if (!r.stepped) return EMPTY;
        return {
          caption: api.t('c71'),
          columns: [api.t('c5'), 'q, MW', api.t('c72'), 'LMP, $/MWh', api.t('c73'), 'Dev, MW'],
          rows: [
            ...r.intervals.map((row) => [
              String(row.minute), num(row.mw, 2), num(row.delta, 2), num(row.lmp, 2), usd(row.amount), num(row.dev, 2),
            ]),
            { total: true, cells: [api.t('c0'), num(r.metered, 3), num(r.deviation, 3), num(r.rtAverage, 2), usd(r.balancing), num(r.uplift.hourly, 3)] },
          ],
        };
      });
      only(outputs.lastElementChild, 'intervals');

      api.note(api.t('c74'));
      api.note(api.t('c75'));
      api.note(api.t('c76'));

      // Bound to the controls and not to the outputs: outputs stop updating while an input is
      // refused, and the fields of the chosen mode must still appear so it can be corrected.
      const syncMode = () => {
        for (const [node, mode] of modal) node.style.display = api.values.mode === mode ? '' : 'none';
      };
      el.addEventListener('change', syncMode);
      el.addEventListener('click', syncMode);
      api.onCleanup(() => {
        el.removeEventListener('change', syncMode);
        el.removeEventListener('click', syncMode);
      });
      syncMode();

      // The runtime leaves the last results up when compute refuses an input. A refused input
      // must not sit beside numbers from the input before it, so they hide with the message.
      const problem = el.querySelector('.lab__problem');
      if (problem && typeof MutationObserver === 'function') {
        const observer = new MutationObserver(() => {
          outputs.style.display = problem.hidden ? '' : 'none';
        });
        observer.observe(problem, { attributes: true, attributeFilter: ['hidden'] });
        api.onCleanup(() => observer.disconnect());
      }
    },
  });
})();
