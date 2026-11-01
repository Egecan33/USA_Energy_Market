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

      api.example('Örnek: 100 MW satmış santral 70 MW üretiyor ve real-time fiyat day-ahead fiyatın üstünde. Girdiler açıklama için seçildi, gerçek bir santrale ait değil.');
      api.presets(PRESETS);

      api.choice('mode', {
        label: 'Çözünürlük',
        options: [
          { value: 'hour', label: 'Düz saat, tek değer' },
          { value: 'intervals', label: '12 beş dakikalık aralık' },
        ],
        help: 'Day-ahead saatliktir ve 12 aralığa düz dağıtılır. Üretici real-time tarafında beş dakikada bir uzlaşır.',
      });

      group('Day-ahead pozisyon');
      number(SHARED, 'daMw', { step: 1 });
      number(SHARED, 'daLmp', { step: 0.01, decimals: 4 });

      group('Real-time, düz saat', 'hour');
      api.slider('rtMw', {
        ...HOUR.rtMw,
        max: axisTop,
        step: 1,
      });
      number(HOUR, 'rtLmp', { step: 0.01, decimals: 4 });

      group('LMP bileşenleri', 'intervals');
      number(STEPPED, 'daCong', { step: 0.01, decimals: 4 });
      number(STEPPED, 'daLoss', { step: 0.01, decimals: 4 });
      number(STEPPED, 'rtLoss', {
        step: 0.01,
        decimals: 4,
        help: 'Saat boyu sabit alınır. Enerji bileşeni LMP eksi congestion eksi loss olarak kalır.',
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
          api.number(key, { label: `dk ${minuteOf(slot - 1)}, ${unit}`, min, max, step, decimals: 4 });
        }
      };
      grid('Üretim, aralık ortalaması', 'mw', 'MW', 1, STEPPED);
      grid('Real-time LMP', 'lmp', '$/MWh', 0.01, STEPPED);
      grid('Real-time congestion bileşeni', 'cong', '$/MWh', 0.01, STEPPED);

      group('Sapma payı');
      number(SHARED, 'rate', {
        step: 0.001,
        decimals: 3,
        help: 'PJM, 2026 ilk yarısı ortalamaları, East bölgesi: RTO deviation 1,288 + East deviation 0,958 + LOC 0,875.',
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
        caption: 'Saatin uzlaştırması',
        columns: ['Kalem', 'Hesap', '$'],
        rows: [
          ['Day-ahead satış', `${num(v.daMw, 2)} MW × ${num(v.daLmp, 2)}`, usd(r.daRevenue)],
          ['Balancing', r.stepped ? '12 aralığın toplamı' : `${usd(r.deviation)} MW × ${num(v.rtLmp, 2)}`, usd(r.balancing)],
          ['İki uzlaştırma toplamı', 'Day-ahead + balancing', usd(r.total)],
          ['Sapma payı', `${num(r.uplift.mwh, 3)} MWh × ${num(v.rate, 3)}`, usd(-r.uplift.amount)],
          { total: true, cells: ['Net', 'Toplam − sapma payı', usd(r.net)] },
        ],
      }));

      api.text((v, r) => `Aynı toplam iki parçaya ayrılır: üretimin real-time değeri ${usd(r.physical)} $ `
        + `ve pozisyonun day-ahead ile real-time farkı ${usd(r.hedge)} $. İlk parça fiziksel gelir, ikincisi finansal hedge. `
        + 'Ayrı bir imbalance fiyatı yoktur: her sapma MWh\'i herkesin aldığı real-time LMP ile kapanır.');

      api.text((v, r) => (r.perMwh === null
        ? 'Üretim sıfır. Santral sattığı enerjiyi real-time fiyattan geri alıyor.'
        : `Üretilen MWh başına ${usd(r.perMwh)} $ kaldı. Day-ahead fiyat ${usd(v.daLmp)} $.`));

      api.text((v, r) => {
        const u = r.uplift;
        if (u.reason === 'none') return 'Sapma yok, sapma payı sıfır.';
        if (u.reason === 'share') return 'Sapma plana göre %5\'i geçmiyor, sapma payı sıfır.';
        if (u.reason === 'mwh') {
          return `Saatlik sapma ${num(u.hourly, 3)} MWh, 5 MWh eşiğinin altında. Sapma payı sıfır.`;
        }
        const scope = r.stepped ? `${u.counted} aralık %5'i geçti. ` : '';
        return `${scope}Eşik geçildi, ${num(u.mwh, 3)} MWh'in tamamı ücretlenir, yalnızca eşiği aşan kısım değil.`;
      });

      api.text((v, r) => (r.uplift.assessed && v.daMw === 0
        ? 'Day-ahead planı sıfır olduğu için %5 oranı tanımsız. Burada test geçilmiş sayıldı, bu bir modelleme kararıdır.'
        : ''));

      api.text((v, r) => {
        if (!r.stepped) return '';
        const lead = `12 aralıkta balancing ${usd(r.balancing)} $, saat ortalamalarıyla ${usd(r.hourlyBalancing)} $ olurdu. `
          + `Fark ${usd(r.shape)} $, üretim ile fiyatın kovaryansıdır.`;
        if (Math.abs(r.shape) < 0.005) return lead;
        return `${lead} ${r.shape < 0 ? 'Üretim, fiyatın yüksek olduğu aralıklarda düştü.' : 'Üretim, fiyatın yüksek olduğu aralıklarda arttı.'}`;
      });

      const mwAxis = { label: 'Real-time üretim, MW', format: (q) => num(q, Number.isInteger(q) ? 0 : 1) };

      // Both hour charts carry two series: the shape reads against its counterfactual, and the
      // chart runtime prints the word null in place of the legend on a single series.
      const netChart = (v) => {
        if (v.mode !== 'hour') return null;
        const at = sweep(v).map((q) => [q, compute({ ...v, rtMw: q })]);
        return {
          type: 'line',
          title: 'Üretime göre gelir, $',
          x: mwAxis,
          y: { format: usd },
          series: [
            { name: 'Net gelir', points: at.map(([q, r]) => [q, r.net]) },
            { name: 'Day-ahead satış yokken', points: at.map(([q, r]) => [q, r.physical]) },
          ],
          marker: v.rtMw,
        };
      };

      const chargeChart = (v) => {
        if (v.mode !== 'hour') return null;
        const at = sweep(v).map((q) => [q, compute({ ...v, rtMw: q }).uplift]);
        return {
          type: 'line',
          title: 'Üretime göre sapma payı, $',
          x: mwAxis,
          y: { format: usd },
          series: [
            { name: 'PJM kuralı: tamamı', points: at.map(([q, u]) => [q, u.amount]) },
            { name: 'Aşan kısım olsaydı', points: at.map(([q, u]) => [q, u.excessOnly]) },
          ],
          marker: v.rtMw,
        };
      };

      const buildChart = (v, r) => {
        if (!r.stepped) return null;
        const start = [[0, 0]];
        return {
          type: 'line',
          title: 'Balancing tutarının saat içinde birikmesi, $',
          x: { label: 'Dakika', format: (minute) => num(minute, 0) },
          y: { format: usd },
          series: [
            { name: 'Beş dakikalık', points: start.concat(r.intervals.map((row) => [row.minute, row.cumulative])) },
            {
              name: 'Saat ortalaması',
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
          caption: 'Üç bileşen ayrı ayrı, toplam değişmez',
          columns: ['Bileşen', 'Day-ahead, $', 'Balancing, $', 'Toplam, $'],
          rows: [
            row('Enerji', energy),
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
          caption: 'Aralık aralık döküm',
          columns: ['Dakika', 'q, MW', 'Sapma, MW', 'LMP, $/MWh', 'Tutar, $', 'Dev, MW'],
          rows: [
            ...r.intervals.map((row) => [
              String(row.minute), num(row.mw, 2), num(row.delta, 2), num(row.lmp, 2), usd(row.amount), num(row.dev, 2),
            ]),
            { total: true, cells: ['Saat', num(r.metered, 3), num(r.deviation, 3), num(r.rtAverage, 2), usd(r.balancing), num(r.uplift.hourly, 3)] },
          ],
        };
      });
      only(outputs.lastElementChild, 'intervals');

      api.note('Bu ekranda kredi pozitiftir. Aynı balancing tutarını PJM, MISO ve SPP işaretini çevirip charge olarak, NYISO ve ISO-NE negatif kredi olarak yazar. Para aynıdır.');
      api.note('Sapma payı PJM kuralıdır (Manual 28 §5.3.2.3, Mart 2026). Burada referans day-ahead programıdır, yani programa bağlı (non-dispatchable) bir ünite varsayılır. Dispatch edilebilen ünite ancak %10 off-dispatch kapısını geçince sayılır ve referansı desired MW olur.');
      api.note('3,121 $/MWh, 2026 ilk yarısı günlük oranlarının basit ortalamasıdır (Monitoring Analytics, Q2 2026). Tipik bir gün muhtemelen daha düşüktür: LOC oranı tek başına 31,756 $/MWh\'e çıktı. Ortalama 0,002 olan Dispatch Differential LOC oranı dahil değil.');

      // Bound to the controls and not to the outputs: outputs stop updating while an input is
      // refused, and the fields of the chosen mode must still appear so it can be corrected.
      const syncMode = () => {
        for (const [node, mode] of modal) node.style.display = api.values.mode === mode ? '' : 'none';
      };
      el.addEventListener('change', syncMode);
      el.addEventListener('click', syncMode);
      syncMode();

      // The runtime leaves the last results up when compute refuses an input. A refused input
      // must not sit beside numbers from the input before it, so they hide with the message.
      const problem = el.querySelector('.lab__problem');
      if (problem && typeof MutationObserver === 'function') {
        new MutationObserver(() => {
          outputs.style.display = problem.hidden ? '' : 'none';
        }).observe(problem, { attributes: true, attributeFilter: ['hidden'] });
      }
    },
  });
})();
