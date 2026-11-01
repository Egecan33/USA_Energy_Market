// Two settlement, and the same position under Turkish rules.
// Formulas and numbers: data/research_notes/EPTR benzeri ABD veri sistemleri/
//   11-calc-settlement-uplift.md, Calculations 1.1 and 7.1.
// Turkish parameters: 00-baseline-eptr2.md, period 26_02, in force from 2026-11-01.
(function () {
  'use strict';

  // TL/USD from the EPİAŞ dashboard row of 2026-11-01, as in note 11.
  const FX = 3633.99 / 73.01;
  // PJM H1 2026 means, $/MWh: RTO deviation + East deviation + LOC.
  const UPLIFT_RATE = 1.288 + 0.958 + 0.875;

  const TR = {
    v: 100,
    b: 100,
    ceiling: 4500,
    ceilingFactor: 1.05,
    kupstFloor: 750,
    m: 0.05,
    n: 0.05,
    coefficients: {
      deficit: { k: 0.06, l: 0.03 },
      surplus: { k: 0.03, l: 0.06 },
      balanced: { k: 0.03, l: 0.03 },
    },
  };

  const DIRECTION_NAMES = {
    deficit: 'Enerji açığı',
    surplus: 'Enerji fazlası',
    balanced: 'Dengede',
  };

  const mean = (values) => values.reduce((sum, value) => sum + value, 0) / values.length;
  const kurus = (value) => Math.round(value * 100) / 100;

  // eptr2 rule: when the prices differ they decide, and a label only settles a tie.
  function systemDirection(ptf, smf, label) {
    if (smf > ptf) return 'deficit';
    if (smf < ptf) return 'surplus';
    return label === 'deficit' || label === 'surplus' ? label : 'balanced';
  }

  function turkey(plan, actual, rawPtf, rawSmf, label) {
    const ptf = Math.min(Math.max(kurus(rawPtf), 0), TR.ceiling);
    const smf = Math.min(Math.max(kurus(rawSmf), 0), TR.ceiling);
    const direction = systemDirection(ptf, smf, label);
    const { k, l } = TR.coefficients[direction];
    const high = Math.max(ptf, smf);
    const low = Math.min(ptf, smf);
    const neg = high >= TR.ceiling
      ? TR.ceiling * TR.ceilingFactor * (1 + k)
      : Math.max(TR.v, high) * (1 + k);
    const pos = low < TR.v ? -TR.b * (1 + l) : low * (1 - l);
    const deviation = actual - plan;
    const price = deviation > 0 ? pos : neg;
    const imbalance = deviation * price;
    const kupstMwh = Math.max(Math.abs(deviation) - TR.m * plan, 0);
    const kupstBase = Math.max(TR.kupstFloor, ptf, smf);
    const kupst = kupstMwh * kupstBase * TR.n;
    const gop = plan * ptf;
    return {
      ptf, smf, direction, k, l, pos, neg, price, gop, imbalance, kupstMwh, kupstBase, kupst,
      total: gop + imbalance - kupst,
      clamped: ptf !== kurus(rawPtf) || smf !== kurus(rawSmf),
    };
  }

  // Assessed only past 5% and at least 5 MWh, and then on the whole deviation.
  function uplift(deviation, plan, rate) {
    const size = Math.abs(deviation);
    const pastShare = plan > 0 ? size / plan > 0.05 : size > 0;
    const assessed = pastShare && size >= 5;
    const mwh = assessed ? size : 0;
    return { assessed, mwh, rate, amount: mwh * rate };
  }

  // rtMw and rtLmp are one number, or arrays of equal length with one entry per interval.
  function compute(inputs) {
    const { daMw, daLmp } = inputs;
    const rtMw = Array.isArray(inputs.rtMw) ? inputs.rtMw : [inputs.rtMw];
    const rtLmp = Array.isArray(inputs.rtLmp) ? inputs.rtLmp : [inputs.rtLmp];
    if (rtMw.length !== rtLmp.length) {
      throw new Error('rtMw and rtLmp need one entry per interval');
    }
    const fx = inputs.fx === undefined ? FX : inputs.fx;
    const rate = inputs.rate === undefined ? UPLIFT_RATE : inputs.rate;

    const daRevenue = daMw * daLmp;
    const intervals = rtMw.map((mw, i) => ((mw - daMw) * rtLmp[i]) / rtMw.length);
    const balancing = intervals.reduce((sum, value) => sum + value, 0);
    const metered = mean(rtMw);
    const rtAverage = mean(rtLmp);
    const deviation = metered - daMw;
    const total = daRevenue + balancing;

    const charge = uplift(deviation, daMw, rate);
    const net = total - charge.amount;
    const tr = turkey(daMw, metered, daLmp * fx, rtAverage * fx, inputs.direction);
    const usNetTl = net * fx;
    const gapTl = tr.total - usNetTl;

    return {
      daRevenue, balancing, total, deviation, metered, rtAverage, intervals,
      uplift: charge, net, fx, tr, usNetTl, gapTl,
      gapPerMwh: deviation === 0 ? 0 : gapTl / Math.abs(deviation),
    };
  }

  const example = (rtMw, smf) => ({ daMw: 100, daLmp: 3000 / FX, rtMw, rtLmp: smf / FX });

  const PRESETS = [
    { label: 'Eksik üretim, sistem açık', values: example(70, 3400) },
    { label: 'Eksik üretim, sistem fazla', values: example(70, 2500) },
    { label: 'Fazla üretim, sistem açık', values: example(130, 3400) },
    { label: 'Fazla üretim, sistem fazla', values: example(130, 2500) },
    { label: 'Küçük sapma, tolerans içinde', values: example(97, 3400) },
  ];

  function sweep(v, top) {
    const steps = 48;
    const points = [];
    for (let i = 0; i <= steps; i += 1) points.push((top * i) / steps);
    points.push(v.daMw, v.daMw * 0.95, v.daMw * 1.05);
    return [...new Set(points)].filter((q) => q >= 0 && q <= top).sort((a, b) => a - b);
  }

  KB.registerLab({
    id: 'iki-uzlastirma',
    title: 'İki uzlaştırma',
    defaults: { ...example(70, 3400), fx: FX, rate: UPLIFT_RATE },
    compute,

    mount(el, api) {
      const { num, money } = api.format;

      api.example('Örnek: 100 MW satmış santral 70 MW üretiyor ve sistem açık. Sayılar temsilîdir.');
      api.presets(PRESETS);

      api.group('Pozisyon');
      api.number('daMw', { label: 'Gün öncesinde satılan', unit: 'MW', min: 0, step: 1 });
      api.number('daLmp', { label: 'Gün öncesi LMP', unit: '$/MWh', step: 0.01, decimals: 2 });
      api.slider('rtMw', {
        label: 'Gerçek zamanlı üretim',
        unit: 'MW',
        min: 0,
        max: (v) => Math.max(200, v.daMw * 2),
        step: 1,
      });
      api.number('rtLmp', { label: 'Gerçek zamanlı LMP', unit: '$/MWh', step: 0.01, decimals: 2 });

      api.group('Karşılaştırma varsayımları');
      api.number('fx', {
        label: 'Kur',
        unit: 'TL/USD',
        min: 0.01,
        step: 0.01,
        decimals: 2,
        help: 'PTF ve SMF, LMP çarpı bu kur alınarak bulunur.',
      });
      api.number('rate', {
        label: 'Sapma payı oranı',
        unit: '$/MWh',
        min: 0,
        step: 0.001,
        decimals: 3,
        help: 'PJM 2026 ilk yarı ortalaması, doğu bölgesi: 1,288 + 0,958 + 0,875.',
      });

      api.formula((v, r, tex) => {
        const sign = r.deviation < 0 ? '-' : '+';
        const size = Math.abs(r.deviation);
        return [
          String.raw`\text{Gelir} = q^{DA}\lambda^{DA} + (q^{RT} - q^{DA})\lambda^{RT}`,
          String.raw`= ${tex(v.daMw)} \times ${tex(v.daLmp, 2)} + (${tex(r.metered)} - ${tex(v.daMw)}) \times ${tex(r.rtAverage, 2)}`,
          String.raw`= ${tex(r.daRevenue, 2)} ${sign} ${tex(Math.abs(r.balancing), 2)} = ${tex(r.total, 2)}\ \text{\$}`,
          String.raw`\text{Net}^{TR} = q\,\text{PTF} ${sign} \lvert\Delta\rvert\,P - \text{KÜPST}`,
          String.raw`= ${tex(v.daMw)} \times ${tex(r.tr.ptf)} ${sign} ${tex(size)} \times ${tex(r.tr.price, 2)} - ${tex(r.tr.kupst)} = ${tex(r.tr.total)}\ \text{TL}`,
        ];
      });

      api.table((v, r) => ({
        caption: 'Aynı pozisyon, iki kural seti',
        columns: ['Kalem', 'ABD, $', 'ABD, TL', 'Türkiye, TL'],
        rows: [
          ['Gün öncesi satış', money(r.daRevenue), money(r.daRevenue * r.fx), money(r.tr.gop)],
          ['Sapmanın uzlaştırması', money(r.balancing), money(r.balancing * r.fx), money(r.tr.imbalance)],
          ['Sapma birim fiyatı', num(r.rtAverage, 2), num(r.rtAverage * r.fx, 2), num(r.tr.price, 2)],
          ['Uplift veya KÜPST', money(-r.uplift.amount), money(-r.uplift.amount * r.fx), money(-r.tr.kupst)],
          { total: true, cells: ['Net', money(r.net), money(r.usNetTl), money(r.tr.total)] },
        ],
      }));

      api.text((v, r) => {
        if (r.deviation === 0) return 'Sapma yok. İki kural seti de yalnızca gün öncesi satışı öder.';
        const more = r.gapTl < 0 ? 'az' : 'çok';
        return `Sistem durumu: ${DIRECTION_NAMES[r.tr.direction].toLowerCase()}. `
          + `Türkiye kuralları bu pozisyona ABD'den ${money(Math.abs(r.gapTl))} TL daha ${more} bırakıyor. `
          + `Saptığın MWh başına ${money(Math.abs(r.gapPerMwh))} TL.`;
      });

      api.text((v, r) => (r.tr.clamped
        ? `Türkiye'de PTF ve SMF 0 ile ${num(TR.ceiling, 0)} TL arasında kalır. Karşılaştırmada fiyat bu aralığa çekildi.`
        : ''));

      api.chart((v) => {
        const top = Math.max(200, v.daMw * 2);
        const points = sweep(v, top);
        const at = (q) => compute({ ...v, rtMw: q });
        return {
          type: 'line',
          title: 'Üretime göre net gelir, TL',
          x: { label: 'Gerçek zamanlı üretim, MW', format: (q) => num(q, 0) },
          y: { format: (value) => money(value) },
          series: [
            { name: 'ABD, iki uzlaştırma', points: points.map((q) => [q, at(q).usNetTl]) },
            { name: 'Türkiye, PTF ve SMF', points: points.map((q) => [q, at(q).tr.total]) },
          ],
          marker: v.rtMw,
        };
      });

      api.note('SMF saatlik ve ulusal, RT LMP ise beş dakikalık ve düğümseldir. Burada ikisini eşitlemek bir modelleme kolaylığıdır.');
    },
  });
})();
