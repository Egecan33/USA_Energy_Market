// INC and DEC profit after uplift, for one hour at one PJM node.
// Formulas and numbers, from the research notes:
//   14-calc-ftr-virtuals-hedging.md, Calculations 10 and 12.
//   18-verification-calc-b.md, C15(o): what the mean rate hides.
(function () {
  'use strict';

  // PJM virtual offers and bids carry a $2,000/MWh price limit, OA Schedule 1 §1.10.1A.
  const VIRTUAL_PRICE_LIMIT = 2000;
  const INTERVALS = 12;
  const NEARLY = 1e-9;

  const RT_KEYS = Array.from({ length: INTERVALS }, (_, i) => `rt${i + 1}`);

  const RATE_LIMIT = { min: 0, max: 100, unit: '$/MWh' };
  const PRICE_LIMIT = { min: -1000, max: 10000, unit: '$/MWh' };

  // These bounds catch typing errors. They are not market rules.
  const LIMITS = {
    q: { label: 'Miktar', min: 0, max: 10000, unit: 'MW' },
    lmpDa: { label: 'Gün öncesi LMP', ...PRICE_LIMIT },
    rtoDev: { label: 'RTO deviation oranı', ...RATE_LIMIT },
    regional: { label: 'Bölgesel deviation oranı', ...RATE_LIMIT },
    loc: { label: 'Lost opportunity cost oranı', ...RATE_LIMIT },
    canceled: { label: 'Canceled resources oranı', ...RATE_LIMIT },
    daRate: { label: 'Day-ahead operating reserve oranı', ...RATE_LIMIT },
  };
  RT_KEYS.forEach((key, i) => {
    LIMITS[key] = { label: `Gerçek zamanlı LMP, ${i + 1}. aralık`, ...PRICE_LIMIT };
  });

  function validate(inputs) {
    for (const [key, { label, min, max, unit }] of Object.entries(LIMITS)) {
      const value = inputs[key];
      if (!Number.isFinite(value) || value < min || value > max) {
        const low = min.toLocaleString('tr-TR');
        const high = max.toLocaleString('tr-TR');
        throw new Error(`${label} ${low} ile ${high} ${unit} arasında olmalı.`);
      }
    }
  }

  const payoff = {
    inc: (q, da, rt, uInc) => q * (da - rt) - q * uInc,
    dec: (q, da, rt, uDec) => q * (rt - da) - q * uDec,
  };

  function compute(inputs) {
    validate(inputs);
    const { q, lmpDa } = inputs;

    const rtSum = RT_KEYS.reduce((sum, key) => sum + inputs[key], 0);
    const rtClose = rtSum / INTERVALS;
    const spread = lmpDa - rtClose;

    const uInc = inputs.rtoDev + inputs.regional + inputs.loc + inputs.canceled;
    const uDec = uInc + inputs.daRate;

    const incGross = q * spread;
    const decGross = -incGross;
    const incUplift = q * uInc;
    const decUplift = q * uDec;
    const incNet = payoff.inc(q, lmpDa, rtClose, uInc);
    const decNet = payoff.dec(q, lmpDa, rtClose, uDec);

    // A DEC is a bid to buy, so above the limit it cannot clear, whatever the sum says.
    const decCapped = lmpDa > VIRTUAL_PRICE_LIMIT;
    const incWins = q > 0 && incNet > NEARLY;
    const decPays = q > 0 && decNet > NEARLY;
    let winner = 'none';
    if (incWins) winner = 'inc';
    else if (decPays && !decCapped) winner = 'dec';

    return {
      q, rtSum, rtClose, spread, uInc, uDec,
      incGross, decGross, incUplift, decUplift, incNet, decNet,
      incShare: incGross > 0 ? incUplift / incGross : null,
      decShare: decGross > 0 ? decUplift / decGross : null,
      band: uInc + uDec,
      incBreakeven: lmpDa - uInc,
      decBreakeven: lmpDa + uDec,
      winner,
      decCapped,
      decBlocked: decPays && decCapped,
    };
  }

  const RT_EXAMPLE = [58.2, 57.9, 55.0, 54.6, 53.1, 52.8, 54.9, 55.2, 55.6, 55.0, 54.5, 54.3];
  const RT_VALUES = Object.fromEntries(RT_KEYS.map((key, i) => [key, RT_EXAMPLE[i]]));

  const RATES_EAST_2026 = { rtoDev: 1.288, regional: 0.958, loc: 0.875, canceled: 0, daRate: 0 };
  const RATES_WEST_2026 = { ...RATES_EAST_2026, regional: 0.034 };
  const RATES_EAST_2025 = { rtoDev: 0.545, regional: 0.158, loc: 0.114, canceled: 0, daRate: 0 };

  const DEFAULTS = {
    q: 50,
    lmpDa: 62.4,
    ...RT_VALUES,
    ...RATES_EAST_2026,
  };

  const PRESETS = [
    { label: 'PJM Doğu, 2026 ilk yarı', values: RATES_EAST_2026 },
    { label: 'PJM Batı, 2026 ilk yarı', values: RATES_WEST_2026 },
    { label: 'PJM Doğu, 2025 ilk yarı', values: RATES_EAST_2025 },
    { label: 'Fark bandın içinde', values: { lmpDa: 56.6, ...RT_VALUES, ...RATES_EAST_2026 } },
  ];

  // An evenly spaced sweep plus the points that must sit exactly on the line.
  function sweep(low, high, steps, exact) {
    const points = exact.filter((x) => x >= low && x <= high);
    for (let i = 0; i <= steps; i += 1) points.push(low + ((high - low) * i) / steps);
    return [...new Set(points)].sort((a, b) => a - b);
  }

  KB.registerLab({
    id: 'sanal-teklif',
    title: 'INC ve DEC kârı',
    defaults: DEFAULTS,
    compute,

    mount(el, api) {
      const { num } = api.format;
      const rate = (key, label, help) => {
        const { min, max } = LIMITS[key];
        api.number(key, { label, unit: '$/MWh', min, max, step: 0.001, decimals: 3, help });
      };

      api.example('Örnek: PJM Doğu bölgesinde bir düğümde 50 MW INC. Fiyatlar temsilî, uplift oranları 2026 ilk yarı ortalaması.');
      api.presets(PRESETS);

      api.group('Pozisyon');
      api.number('q', {
        label: 'Temizlenen miktar',
        unit: 'MW',
        min: LIMITS.q.min,
        max: LIMITS.q.max,
        step: 1,
      });
      api.slider('lmpDa', {
        label: 'Gün öncesi LMP',
        unit: '$/MWh',
        min: (v) => Math.min(0, v.lmpDa),
        max: (v) => Math.max(150, v.lmpDa),
        step: 0.01,
        decimals: 2,
        help: 'Kaydırınca fark ve kazanan taraf değişir.',
      });

      api.group('Gerçek zamanlı LMP, 12 beş dakikalık aralık');
      RT_KEYS.forEach((key, i) => {
        api.number(key, {
          label: `${i + 1}. aralık, ${i * 5}-${(i + 1) * 5}. dakika`,
          unit: '$/MWh',
          min: PRICE_LIMIT.min,
          max: PRICE_LIMIT.max,
          step: 0.01,
          decimals: 2,
        });
      });

      api.group('Uplift oranları');
      rate('rtoDev', 'RTO deviation');
      rate('regional', 'Bölgesel deviation', 'Doğu 0,958, Batı 0,034. Hazır düğmeler bu alanı doldurur.');
      rate('loc', 'Lost opportunity cost');
      rate('canceled', 'Canceled resources');
      rate('daRate', 'Day-ahead operating reserve', 'Yalnız DEC öder. 2026 ilk yarı ortalaması 0,000.');

      api.formula((v, r, tex) => {
        const signed = (value, decimals) => (value < 0 ? `(${tex(value, decimals)})` : tex(value, decimals));
        const sum = (a, b) => `${tex(a, 2)} ${b < 0 ? '+' : '-'} ${tex(Math.abs(b), 2)}`;
        const da = signed(v.lmpDa, 2);
        const rt = signed(r.rtClose, 4);
        return [
          String.raw`\overline{LMP}^{RT} = \tfrac{1}{12}\sum_{i=1}^{12} LMP^{RT}_i = \tfrac{${tex(r.rtSum, 2)}}{12} = ${tex(r.rtClose, 4)}`,
          String.raw`u^{INC} = r^{RTO}_{dev} + r^{reg}_{dev} + r_{LOC} + r_{canc} = ${tex(v.rtoDev, 3)} + ${tex(v.regional, 3)} + ${tex(v.loc, 3)} + ${tex(v.canceled, 3)} = ${tex(r.uInc, 3)}`,
          String.raw`u^{DEC} = u^{INC} + r_{DA} = ${tex(r.uInc, 3)} + ${tex(v.daRate, 3)} = ${tex(r.uDec, 3)}`,
          String.raw`\Pi^{INC} = q\,(LMP^{DA} - \overline{LMP}^{RT}) - q\,u^{INC}`,
          String.raw`= ${tex(v.q)} \times (${da} - ${rt}) - ${tex(v.q)} \times ${tex(r.uInc, 3)} = ${sum(r.incGross, r.incUplift)} = ${tex(r.incNet, 2)}\ \text{\$}`,
          String.raw`\Pi^{DEC} = q\,(\overline{LMP}^{RT} - LMP^{DA}) - q\,u^{DEC}`,
          String.raw`= ${tex(v.q)} \times (${rt} - ${da}) - ${tex(v.q)} \times ${tex(r.uDec, 3)} = ${sum(r.decGross, r.decUplift)} = ${tex(r.decNet, 2)}\ \text{\$}`,
          String.raw`\text{Bant} = u^{INC} + u^{DEC} = ${tex(r.uInc, 3)} + ${tex(r.uDec, 3)} = ${tex(r.band, 2)}\ \text{\$/MWh}`,
        ];
      });

      api.table((v, r) => ({
        caption: 'Aynı fiyatlarda iki yön, $',
        columns: ['Kalem', 'INC', 'DEC'],
        rows: [
          ['Brüt kâr', num(r.incGross, 2), num(r.decGross, 2)],
          ['Uplift oranı, $/MWh', num(r.uInc, 3), num(r.uDec, 3)],
          ['Uplift', num(-r.incUplift, 2), num(-r.decUplift, 2)],
          { total: true, cells: ['Net kâr', num(r.incNet, 2), num(r.decNet, 2)] },
          ['Başabaş RT kapanış, $/MWh', num(r.incBreakeven, 2), num(r.decBreakeven, 2)],
        ],
      }));

      api.text((v, r) => {
        const size = num(Math.abs(r.spread), 2);
        const gap = `DA ile RT kapanış farkı ${size} $/MWh, bant ${num(r.band, 2)} $/MWh.`;
        if (r.q === 0) return 'Miktar sıfır. Fiyat ne olursa olsun kâr da uplift da sıfır.';
        if (r.winner === 'inc') {
          const taken = r.incShare > 0 ? ` Uplift brüt kârın yüzde ${num(r.incShare * 100, 1)} kadarını aldı.` : '';
          return `${gap} INC kazanıyor.${taken}`;
        }
        if (r.winner === 'dec') {
          const taken = r.decShare > 0 ? ` Uplift brüt kârın yüzde ${num(r.decShare * 100, 1)} kadarını aldı.` : '';
          return `${gap} DEC kazanıyor.${taken}`;
        }
        if (r.decBlocked) return `${gap} DEC sütunu kâr gösteriyor, ama bu pozisyon açılamaz.`;
        return `${gap} Fark bandın içinde kaldığı için iki taraf da kazanmıyor.`;
      });

      api.text((v, r) => (r.decCapped
        ? `Gün öncesi LMP, PJM'in sanal teklif fiyat sınırı olan ${num(VIRTUAL_PRICE_LIMIT, 0)} $/MWh üstünde. DEC en fazla bu fiyattan verilebildiği için bu saatte temizlenmez. DEC sütunu yalnız aritmetiği gösterir.`
        : ''));

      api.chart((v, r) => {
        const half = Math.max(2 * r.band, 1.5 * Math.abs(r.spread), 10);
        const points = sweep(v.lmpDa - half, v.lmpDa + half, 40, [
          v.lmpDa, r.incBreakeven, r.decBreakeven, r.rtClose,
        ]);
        const hasBand = r.q > 0 && r.band > 0;
        return {
          type: 'line',
          title: hasBand
            ? 'RT kapanışına göre net kâr, $. İki çizgi sıfırın altında kesişir, aradaki boşluk banttır'
            : 'RT kapanışına göre net kâr, $',
          x: { label: 'RT kapanış, $/MWh', format: (x) => num(x, 2) },
          y: { format: (value) => num(value, 2) },
          series: [
            { name: 'INC, DA’da sat', points: points.map((x) => [x, payoff.inc(v.q, v.lmpDa, x, r.uInc)]) },
            { name: 'DEC, DA’da al', points: points.map((x) => [x, payoff.dec(v.q, v.lmpDa, x, r.uDec)]) },
          ],
          marker: r.rtClose,
        };
      });

      api.note('Uplift ortalaması günlük oranların basit ortalamasıdır. LOC oranı 2026 ilk yarıda 31,756 $/MWh ile zirve yaptı, tipik gün muhtemelen çok daha düşüktür. Oran işlemden sonra hesaplanır, teklif anında bilinmez.');
      api.note('Aynı lokasyondaki sapmalar netleşir, gerçek ödeme bu hesaptan düşük olabilir. PJM idari ücretleri dahil değildir. Ortalaması 0,002 $/MWh olan Dispatch Differential LOC oranı da dahil değildir, çünkü IMM Table 4-14 bu oranı kimin ödediğini listelemiyor.');
    },
  });
})();
