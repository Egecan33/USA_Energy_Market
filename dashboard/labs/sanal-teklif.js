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
    errorNumberLocale: 'tr',
    // BEGIN LANGUAGE COPY
    // Presentation catalogue; compute inputs and results keep their original values.
    strings: {
      "en": {
        "c0": "Item",
        "c1": "Position",
        "c2": "Band",
        "c3": "Quantity",
        "c4": "Day-ahead LMP",
        "c5": "RTO deviation rate",
        "c6": "Regional deviation rate",
        "c7": "Lost opportunity cost rate",
        "c8": "Canceled resources rate",
        "c9": "Day-ahead operating reserve rate",
        "c10": "Real-time LMP, interval {p0}",
        "c11": "{p0} must be between {p1} and {p2} {p3}.",
        "c12": "PJM East, first half of 2026",
        "c13": "PJM West, first half of 2026",
        "c14": "PJM East, first half of 2025",
        "c15": "Spread within the band",
        "c16": "INC and DEC profit",
        "c17": "Example: a 50 MW INC at a PJM East node. Prices are illustrative; uplift rates are first-half 2026 averages.",
        "c18": "Cleared quantity",
        "c19": "Moving this changes the spread and which side wins.",
        "c20": "Real-time LMP, 12 five-minute intervals",
        "c21": "Interval {p0}, minutes {p1}–{p2}",
        "c22": "Uplift rates",
        "c23": "Regional deviation",
        "c24": "East 0.958; West 0.034. The presets fill this field.",
        "c25": "Paid only by DEC. The first-half 2026 average is 0.000.",
        "c26": "Both directions at the same prices, $",
        "c27": "Gross profit",
        "c28": "Uplift rate, $/MWh",
        "c29": "Net profit",
        "c30": "Break-even RT settlement price, $/MWh",
        "c31": "The DA minus RT settlement spread is {p0} $/MWh; the band is {p1} $/MWh.",
        "c32": "Quantity is zero. Profit and uplift are zero at any price.",
        "c33": " Uplift takes {p0}% of gross profit.",
        "c34": "{p0} INC is profitable.{p1}",
        "c35": "{p0} DEC is profitable.{p1}",
        "c36": "{p0} The DEC column shows a profit, but this position cannot clear.",
        "c37": "{p0} Neither side wins because the spread is inside the band.",
        "c38": "Day-ahead LMP exceeds PJM's virtual offer price cap of {p0} $/MWh. A DEC bid cannot exceed that price, so it does not clear in this hour. The DEC column shows arithmetic only.",
        "c39": "Net profit by RT settlement price, $. Both lines intersect below zero; the gap is the band",
        "c40": "Net profit by RT settlement price, $",
        "c41": "RT settlement price, $/MWh",
        "c42": "INC, sell DA",
        "c43": "DEC, buy DA",
        "c44": "Uplift averages are simple averages of daily rates. January 2026 alone held 91.0 of the 144.5 million dollars of first-half LOC credits, so a typical day may be much lower. The rate is calculated after the trade and is unknown when bidding.",
        "c45": "Deviations at the same location net out, so the actual charge can be lower. PJM administrative fees are excluded. Dispatch Differential LOC, averaging 0.002 $/MWh, is also excluded because real-time load and exports pay it (Manual 28 §5.3.6)."
      },
      "tr": {
        "c0": "Kalem",
        "c1": "Pozisyon",
        "c2": "Bant",
        "c3": "Miktar",
        "c4": "Gün öncesi LMP",
        "c5": "RTO deviation oranı",
        "c6": "Bölgesel deviation oranı",
        "c7": "Lost opportunity cost oranı",
        "c8": "Canceled resources oranı",
        "c9": "Day-ahead operating reserve oranı",
        "c10": "Gerçek zamanlı LMP, {p0}. aralık",
        "c11": "{p0} {p1} ile {p2} {p3} arasında olmalı.",
        "c12": "PJM Doğu, 2026 ilk yarı",
        "c13": "PJM Batı, 2026 ilk yarı",
        "c14": "PJM Doğu, 2025 ilk yarı",
        "c15": "Fark bandın içinde",
        "c16": "INC ve DEC kârı",
        "c17": "Örnek: PJM Doğu bölgesinde bir düğümde 50 MW INC. Fiyatlar temsilî, uplift oranları 2026 ilk yarı ortalaması.",
        "c18": "Temizlenen miktar",
        "c19": "Kaydırınca fark ve kazanan taraf değişir.",
        "c20": "Gerçek zamanlı LMP, 12 beş dakikalık aralık",
        "c21": "{p0}. aralık, {p1}-{p2}. dakika",
        "c22": "Uplift oranları",
        "c23": "Bölgesel deviation",
        "c24": "Doğu 0,958, Batı 0,034. Hazır düğmeler bu alanı doldurur.",
        "c25": "Yalnız DEC öder. 2026 ilk yarı ortalaması 0,000.",
        "c26": "Aynı fiyatlarda iki yön, $",
        "c27": "Brüt kâr",
        "c28": "Uplift oranı, $/MWh",
        "c29": "Net kâr",
        "c30": "Başabaş RT kapanış, $/MWh",
        "c31": "DA ile RT kapanış farkı {p0} $/MWh, bant {p1} $/MWh.",
        "c32": "Miktar sıfır. Fiyat ne olursa olsun kâr da uplift da sıfır.",
        "c33": " Uplift brüt kârın yüzde {p0} kadarını aldı.",
        "c34": "{p0} INC kazanıyor.{p1}",
        "c35": "{p0} DEC kazanıyor.{p1}",
        "c36": "{p0} DEC sütunu kâr gösteriyor, ama bu pozisyon açılamaz.",
        "c37": "{p0} Fark bandın içinde kaldığı için iki taraf da kazanmıyor.",
        "c38": "Gün öncesi LMP, PJM'in sanal teklif fiyat sınırı olan {p0} $/MWh üstünde. DEC en fazla bu fiyattan verilebildiği için bu saatte temizlenmez. DEC sütunu yalnız aritmetiği gösterir.",
        "c39": "RT kapanışına göre net kâr, $. İki çizgi sıfırın altında kesişir, aradaki boşluk banttır",
        "c40": "RT kapanışına göre net kâr, $",
        "c41": "RT kapanış, $/MWh",
        "c42": "INC, DA’da sat",
        "c43": "DEC, DA’da al",
        "c44": "Uplift ortalaması günlük oranların basit ortalamasıdır. İlk yarının 144,5 milyon dolarlık LOC kredisinin 91,0 milyonu yalnız Ocak 2026'dadır, tipik gün muhtemelen çok daha düşüktür. Oran işlemden sonra hesaplanır, teklif anında bilinmez.",
        "c45": "Aynı lokasyondaki sapmalar netleşir, gerçek ödeme bu hesaptan düşük olabilir. PJM idari ücretleri dahil değildir. Ortalaması 0,002 $/MWh olan Dispatch Differential LOC oranı da dahil değildir, çünkü onu gerçek zamanlı yük ve ihracat öder (Manual 28 §5.3.6)."
      }
    },
    // END LANGUAGE COPY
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

      api.example(api.t('c17'));
      api.presets(PRESETS);

      api.group(api.t('c1'));
      api.number('q', {
        label: api.t('c18'),
        unit: 'MW',
        min: LIMITS.q.min,
        max: LIMITS.q.max,
        step: 1,
      });
      api.slider('lmpDa', {
        label: api.t('c4'),
        unit: '$/MWh',
        min: (v) => Math.min(0, v.lmpDa),
        max: (v) => Math.max(150, v.lmpDa),
        step: 0.01,
        decimals: 2,
        help: api.t('c19'),
      });

      api.group(api.t('c20'));
      RT_KEYS.forEach((key, i) => {
        api.number(key, {
          label: api.t('c21', { p0: i + 1, p1: i * 5, p2: (i + 1) * 5 }),
          unit: '$/MWh',
          min: PRICE_LIMIT.min,
          max: PRICE_LIMIT.max,
          step: 0.01,
          decimals: 2,
        });
      });

      api.group(api.t('c22'));
      rate('rtoDev', 'RTO deviation');
      rate('regional', api.t('c23'), api.t('c24'));
      rate('loc', 'Lost opportunity cost');
      rate('canceled', 'Canceled resources');
      rate('daRate', 'Day-ahead operating reserve', api.t('c25'));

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
        caption: api.t('c26'),
        columns: [api.t('c0'), 'INC', 'DEC'],
        rows: [
          [api.t('c27'), num(r.incGross, 2), num(r.decGross, 2)],
          [api.t('c28'), num(r.uInc, 3), num(r.uDec, 3)],
          ['Uplift', num(-r.incUplift, 2), num(-r.decUplift, 2)],
          { total: true, cells: [api.t('c29'), num(r.incNet, 2), num(r.decNet, 2)] },
          [api.t('c30'), num(r.incBreakeven, 2), num(r.decBreakeven, 2)],
        ],
      }));

      api.text((v, r) => {
        const size = num(Math.abs(r.spread), 2);
        const gap = api.t('c31', { p0: size, p1: num(r.band, 2) });
        if (r.q === 0) return api.t('c32');
        if (r.winner === 'inc') {
          const taken = r.incShare > 0 ? api.t('c33', { p0: num(r.incShare * 100, 1) }) : '';
          return api.t('c34', { p0: gap, p1: taken });
        }
        if (r.winner === 'dec') {
          const taken = r.decShare > 0 ? api.t('c33', { p0: num(r.decShare * 100, 1) }) : '';
          return api.t('c35', { p0: gap, p1: taken });
        }
        if (r.decBlocked) return api.t('c36', { p0: gap });
        return api.t('c37', { p0: gap });
      });

      api.text((v, r) => (r.decCapped
        ? api.t('c38', { p0: num(VIRTUAL_PRICE_LIMIT, 0) })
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
            ? api.t('c39')
            : api.t('c40'),
          x: { label: api.t('c41'), format: (x) => num(x, 2) },
          y: { format: (value) => num(value, 2) },
          series: [
            { name: api.t('c42'), points: points.map((x) => [x, payoff.inc(v.q, v.lmpDa, x, r.uInc)]) },
            { name: api.t('c43'), points: points.map((x) => [x, payoff.dec(v.q, v.lmpDa, x, r.uDec)]) },
          ],
          marker: r.rtClose,
        };
      });

      api.note(api.t('c44'));
      api.note(api.t('c45'));
    },
  });
})();
