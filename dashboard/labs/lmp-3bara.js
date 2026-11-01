// Three-bus LMP: dispatch, shadow price, congestion rent and the choice of reference.
// Formulas and numbers: research note 10-calc-clearing-lmp.md, Calculation 3 (E02) and
// Calculation 18 (E11). 17-verification-calc-a.md re-ran both and confirmed them.
//
// compute returns { ok: false, problem } instead of throwing. An infeasible case is a normal
// state of this lab, and the runtime keeps the old outputs on screen after a throw.
(function () {
  'use strict';

  // MW on line 1-3 per MW injected at the bus and withdrawn at reference bus 3.
  const SHIFT = [2 / 3, 1 / 3, 0];
  const BUSES = [0, 1, 2];
  const OFFER = { min: -1000, max: 2000 };
  const MW = { min: 0, max: 5000 };
  const EPS = 1e-7;
  const NEXT_MW = 1e-3;

  const NAMES = {
    c: 'Teklif',
    cap: 'Kapasite',
    d: 'Yük',
  };

  const sum = (values) => values.reduce((total, value) => total + value, 0);
  const tidy = (value) => Math.round(value * 1e7) / 1e7 + 0;
  const text = (value) => value.toLocaleString('tr-TR', { maximumFractionDigits: 2 }).replace('-', '−');
  const fail = (problem, extra) => ({ ok: false, problem, ...extra });

  const net = (g, d) => BUSES.map((i) => g[i] - d[i]);
  const flow13 = (g, d) => {
    const p = net(g, d);
    return SHIFT[0] * p[0] + SHIFT[1] * p[1];
  };

  function lineFlows(g, d) {
    const [p1, p2] = net(g, d);
    return {
      f12: tidy((p1 - p2) / 3),
      f13: tidy((2 * p1 + p2) / 3),
      f23: tidy((p1 + 2 * p2) / 3),
    };
  }

  function check(inputs) {
    const fields = [];
    for (const bus of [1, 2, 3]) {
      fields.push(['c', bus, OFFER], ['cap', bus, MW], ['d', bus, MW]);
    }
    for (const [name, bus, range] of fields) {
      const value = inputs[`${name}${bus}`];
      if (typeof value !== 'number' || !Number.isFinite(value)) {
        return `Bara ${bus} için ${NAMES[name].toLowerCase()} değeri sayı olmalı.`;
      }
      if (value < range.min || value > range.max) {
        const unit = name === 'c' ? '$/MWh' : 'MW';
        return `Bara ${bus} için ${NAMES[name].toLowerCase()}, ${text(range.min)} ile ${text(range.max)} ${unit} arasında olmalı.`;
      }
    }
    const { limit } = inputs;
    if (typeof limit !== 'number' || !Number.isFinite(limit)) return 'Hat limiti sayı olmalı.';
    if (limit < MW.min || limit > MW.max) {
      return `Hat limiti ${text(MW.min)} ile ${text(MW.max)} MW arasında olmalı.`;
    }
    return '';
  }

  // Corners of the feasible set. With g3 = D - g1 - g2 every limit is a line a g1 + b g2 = e, so
  // the set is a polygon in the (g1, g2) plane and an LP optimum sits on one of its corners.
  function corners(cap, d, limit) {
    const total = sum(d);
    const base = SHIFT[0] * d[0] + SHIFT[1] * d[1];
    const edges = [
      [1, 0, 0],
      [1, 0, cap[0]],
      [0, 1, 0],
      [0, 1, cap[1]],
      [1, 1, total],
      [1, 1, total - cap[2]],
    ];
    if (limit !== null) {
      edges.push([SHIFT[0], SHIFT[1], base + limit], [SHIFT[0], SHIFT[1], base - limit]);
    }
    const found = [];
    for (let i = 0; i < edges.length; i += 1) {
      for (let j = i + 1; j < edges.length; j += 1) {
        const [a1, b1, e1] = edges[i];
        const [a2, b2, e2] = edges[j];
        const det = a1 * b2 - a2 * b1;
        if (Math.abs(det) > 1e-12) {
          const g1 = (e1 * b2 - e2 * b1) / det;
          const g2 = (a1 * e2 - a2 * e1) / det;
          const g = [g1, g2, total - g1 - g2];
          const inside = BUSES.every((k) => g[k] >= -EPS && g[k] <= cap[k] + EPS);
          if (inside && (limit === null || Math.abs(flow13(g, d)) <= limit + EPS)) found.push(g);
        }
      }
    }
    return found;
  }

  function cheapest(c, cap, d, limit) {
    const costOf = (g) => sum(BUSES.map((i) => c[i] * g[i]));
    const options = corners(cap, d, limit);
    if (!options.length) return null;
    let best = options[0];
    for (const g of options) {
      if (costOf(g) < costOf(best) - 1e-7) best = g;
    }
    const tied = options.some((g) => Math.abs(costOf(g) - costOf(best)) <= 1e-7
      && BUSES.some((i) => Math.abs(g[i] - best[i]) > 1e-6));
    return { g: best, cost: costOf(best), tied };
  }

  // The dual is a concave piecewise linear function of (lambda, mu). Its kinks are the lines
  // c_i = lambda - S_i mu of units that have capacity, and mu = 0, so its maximum sits where
  // two of those meet. When several points tie the price is not unique: take the smallest mu,
  // then the highest lambda, which reads as the cost of the next MW.
  function prices(c, cap, d, limit) {
    const active = BUSES.filter((i) => cap[i] > 0);
    const candidates = active.map((i) => ({ lambda: c[i], signed: 0, pair: [i] }));
    active.forEach((i, position) => {
      for (const j of active.slice(position + 1)) {
        const signed = (c[j] - c[i]) / (SHIFT[i] - SHIFT[j]);
        candidates.push({ lambda: c[i] + SHIFT[i] * signed, signed, pair: [i, j] });
      }
    });

    const total = sum(d);
    const onLine = SHIFT[0] * d[0] + SHIFT[1] * d[1];
    const value = ({ lambda, signed }) => lambda * total - signed * onLine - Math.abs(signed) * limit
      + sum(BUSES.map((i) => cap[i] * Math.min(0, c[i] - (lambda - SHIFT[i] * signed))));

    const scored = candidates.map((candidate) => ({ ...candidate, value: value(candidate) }));
    const top = Math.max(...scored.map((candidate) => candidate.value));
    const slack = 1e-9 * (1 + Math.abs(top));
    const optimal = scored
      .filter((candidate) => candidate.value >= top - slack)
      .sort((a, b) => Math.abs(a.signed) - Math.abs(b.signed) || b.lambda - a.lambda);
    const best = optimal[0];
    const lmpOf = (candidate) => BUSES.map((i) => candidate.lambda - SHIFT[i] * candidate.signed);
    const first = lmpOf(best);
    const degenerate = optimal.some((candidate) => lmpOf(candidate)
      .some((price, i) => Math.abs(price - first[i]) > 1e-6));
    return { ...best, degenerate, value: top };
  }

  // With two marginal units a and b, one more MW at bus i must leave line 1-3 where it is.
  function nextMwRecipes(a, b) {
    const span = SHIFT[a] - SHIFT[b];
    return BUSES.map((i) => ({
      moves: [
        { bus: a, mw: tidy((SHIFT[i] - SHIFT[b]) / span) },
        { bus: b, mw: tidy((SHIFT[a] - SHIFT[i]) / span) },
      ],
    }));
  }

  function reference(weights, lmp, signed, fallback) {
    const pull = sum(BUSES.map((j) => weights[j] * SHIFT[j]));
    const shift = SHIFT.map((value) => tidy(value - pull));
    const lambda = tidy(sum(BUSES.map((j) => weights[j] * lmp[j])));
    const mcc = BUSES.map((i) => tidy(-(SHIFT[i] - pull) * signed));
    return { weights, shift, lambda, mcc, lmp: mcc.map((value) => tidy(lambda + value)), fallback };
  }

  // True when one more MW at some bus has no feasible dispatch. The dual then has a ray, so no
  // single price exists there, and a kink search cannot see it. Only a sold-out system or a line
  // at its limit can get here.
  function nextMwBlocked(c, cap, d, limit) {
    return BUSES.some((i) => !cheapest(c, cap, BUSES.map((j) => d[j] + (j === i ? NEXT_MW : 0)), limit));
  }

  // The lowest limit any dispatch can meet: the size of the smallest flow on line 1-3.
  function lowestLimit(cap, d) {
    const flows = corners(cap, d, null).map((g) => flow13(g, d));
    if (!flows.length) return 0;
    const [low, high] = [Math.min(...flows), Math.max(...flows)];
    return low <= 0 && high >= 0 ? 0 : tidy(Math.min(Math.abs(low), Math.abs(high)));
  }

  function compute(inputs) {
    const problem = check(inputs);
    if (problem) return fail(problem);

    const c = [inputs.c1, inputs.c2, inputs.c3];
    const cap = [inputs.cap1, inputs.cap2, inputs.cap3];
    const d = [inputs.d1, inputs.d2, inputs.d3];
    const { limit } = inputs;
    const total = sum(d);
    const capacity = sum(cap);

    if (capacity <= 0) return fail('Hiçbir barada kapasite yok. Fiyat için en az bir üniteye kapasite gir.');
    if (total > capacity + EPS) {
      return fail(`Toplam yük ${text(total)} MW, toplam kapasite ${text(capacity)} MW. Yükü azalt ya da kapasite ekle.`);
    }

    const minLimit = lowestLimit(cap, d);
    const primal = cheapest(c, cap, d, limit);
    if (!primal) {
      return fail(
        `Bu yük ve kapasiteyle 1-3 hattından en az ${text(minLimit)} MW geçmek zorunda. `
        + 'Limiti yükselt ya da hattın iki yanındaki üretimi değiştir. '
        + 'Gerçek bir ISO çözümü yine üretir: limit aşılır ve μ ceza faktörüne gider. '
        + 'Bu model ceza faktörünü hesaplamıyor.',
        { minLimit },
      );
    }

    const dual = prices(c, cap, d, limit);
    const g = primal.g.map(tidy);
    const signed = tidy(dual.signed);
    const lambda = tidy(dual.lambda);
    const lmp = BUSES.map((i) => tidy(lambda - SHIFT[i] * signed));
    const flows = lineFlows(g, d);
    const loadPays = tidy(sum(BUSES.map((i) => lmp[i] * d[i])));
    const genRevenue = BUSES.map((i) => tidy(lmp[i] * g[i]));
    const genReceive = tidy(sum(genRevenue));
    const binding = Math.abs(signed) > EPS;
    const pair = dual.pair.length === 2 ? dual.pair : null;

    const loadWeights = total > 0 ? d.map((value) => value / total) : [0, 0, 1];
    const free = cheapest(c, cap, d, null);
    const atLimit = Math.abs(Math.abs(flows.f13) - limit) <= 1e-6;
    const exhausted = (total >= capacity - EPS || atLimit) && nextMwBlocked(c, cap, d, limit);

    return {
      ok: true,
      limit,
      offers: c.filter((value, i) => cap[i] > 0),
      g,
      flows,
      lambda,
      mu: Math.abs(signed),
      signed,
      direction: Math.sign(signed) + 0,
      binding,
      atLimit,
      lmp,
      pair: binding ? pair : null,
      setter: dual.pair[0],
      marginal: BUSES.filter((i) => g[i] > 1e-6 && g[i] < cap[i] - 1e-6),
      nextMw: binding && pair ? nextMwRecipes(pair[0], pair[1]) : null,
      cost: tidy(primal.cost),
      freeCost: tidy(free.cost),
      congestionCost: tidy(primal.cost - free.cost),
      dualValue: tidy(dual.value),
      loadPays,
      genRevenue,
      genReceive,
      rent: tidy(loadPays - genReceive),
      degenerate: dual.degenerate || exhausted,
      exhausted,
      tied: primal.tied,
      references: {
        bus3: reference([0, 0, 1], lmp, signed, false),
        bus1: reference([1, 0, 0], lmp, signed, false),
        load: reference(loadWeights, lmp, signed, total <= 0),
      },
      minLimit,
      freeFlow: tidy(Math.abs(flow13(free.g, d))),
    };
  }

  const FIRST = {
    c1: 20, cap1: 500, d1: 0,
    c2: 40, cap2: 300, d2: 100,
    c3: 80, cap3: 0, d3: 300,
    limit: 200,
  };

  const PRESETS = [
    { label: 'Hat bağlı', values: FIRST },
    { label: 'Hat gevşek', values: { ...FIRST, limit: 300 } },
    { label: 'Ucuz ünite kapasitede', values: { ...FIRST, cap1: 250 } },
    {
      label: 'Negatif LMP',
      values: {
        c1: 5, cap1: 100, d1: 0,
        c2: 15, cap2: 500, d2: 0,
        c3: 40, cap3: 500, d3: 400,
        limit: 100,
      },
    },
    {
      label: 'Ters yönde akış',
      values: {
        c1: 80, cap1: 0, d1: 300,
        c2: 40, cap2: 300, d2: 100,
        c3: 20, cap3: 500, d3: 0,
        limit: 200,
      },
    },
  ];

  const SHIFT_TEX = [String.raw`\tfrac{2}{3}`, String.raw`\tfrac{1}{3}`, '0'];
  const totalLoad = (v) => v.d1 + v.d2 + v.d3;
  const limitTop = (v) => Math.max(100, Math.ceil(totalLoad(v)), v.limit);

  // A sweep of the limit, kept to limits a dispatch can meet. The two points around the free
  // flow draw the jump as a jump.
  function sweep(v, r) {
    const top = limitTop(v);
    const low = r.minLimit;
    const steps = 64;
    const points = [v.limit, r.freeFlow, r.freeFlow - 0.01];
    for (let i = 0; i <= steps; i += 1) points.push(low + ((top - low) * i) / steps);
    return [...new Set(points)]
      .filter((limit) => limit >= low && limit <= top)
      .sort((a, b) => a - b)
      .map((limit) => ({ limit, r: compute({ ...v, limit }) }))
      .filter((point) => point.r.ok);
  }

  const parens = (value, tex) => (value < 0 ? `(${tex})` : tex);

  KB.registerLab({
    id: 'lmp-3bara',
    title: '3 baralı LMP',
    defaults: { ...FIRST },
    compute,

    mount(el, api) {
      const { num, money } = api.format;
      const price = (value) => num(value, 2);
      const mw = (value) => num(value, Number.isInteger(value) ? 0 : 2);
      const tp = (value, tex) => parens(value, tex(value, 2));
      const unitName = (bus) => `Bara ${bus + 1} ünitesi`;

      api.example('Örnek: eşit reaktanslı üçgen şebeke, limit 1-3 hattında. Sayılar temsilîdir.');
      api.presets(PRESETS);

      const offerHelp = `${num(OFFER.min, 0)} ile ${num(OFFER.max, 0)} $/MWh arası. Kapasite 0 ise hesaba girmez.`;
      const sizeHelp = `0 ile ${num(MW.max, 0)} MW arası.`;

      for (const bus of [1, 2, 3]) {
        api.group(`Bara ${bus}`);
        api.number(`c${bus}`, {
          label: 'Teklif', unit: '$/MWh', min: OFFER.min, max: OFFER.max, step: 1, decimals: 2, help: offerHelp,
        });
        api.number(`cap${bus}`, {
          label: 'Kapasite', unit: 'MW', min: MW.min, max: MW.max, step: 10, decimals: 2, help: sizeHelp,
        });
        api.number(`d${bus}`, {
          label: 'Yük', unit: 'MW', min: MW.min, max: MW.max, step: 10, decimals: 2, help: sizeHelp,
        });
      }

      api.group('Hat');
      api.slider('limit', {
        label: '1-3 hat limiti',
        unit: 'MW',
        min: 0,
        max: limitTop,
        step: 1,
        decimals: 2,
        help: `0 ile ${num(MW.max, 0)} MW arası. Limit iki yönde de geçerli, diğer iki hat sınırsız.`,
      });

      api.text((v, r) => (r.ok ? '' : `Hesap yapılamadı. ${r.problem}`));

      api.text((v, r) => {
        if (!r.ok) return '';
        const f = Math.abs(r.flows.f13);
        if (r.binding) {
          const reverse = r.direction < 0 ? ' ters yönde' : '';
          return `1-3 hattı${reverse} limitte: akış ${mw(f)} MW, shadow price μ ${price(r.mu)} $/MWh. `
            + `En ucuz ve en pahalı bara arasında ${price(Math.max(...r.lmp) - Math.min(...r.lmp))} $/MWh fark var.`;
        }
        return `Hat bağlı değil: akış ${mw(f)} MW, limit ${mw(r.limit)} MW. μ sıfır, her barada LMP ${price(r.lmp[0])} $/MWh.`;
      });

      api.formula((v, r, tex) => {
        if (!r.ok) return [];
        const { g, lmp, flows } = r;
        const lines = [
          String.raw`F_{13}=\tfrac{2}{3}(g_1-d_1)+\tfrac{1}{3}(g_2-d_2)=\tfrac{2}{3}(${tex(g[0])}-${tex(v.d1)})+\tfrac{1}{3}(${tex(g[1])}-${tex(v.d2)})=${tex(flows.f13)}\ \text{MW}`,
        ];
        const sign = r.direction < 0 ? '+' : '-';
        const back = r.direction < 0 ? '-' : '+';
        if (r.binding && r.pair) {
          const [a, b] = r.pair;
          const offers = [v.c1, v.c2, v.c3];
          lines.push(
            String.raw`c_${a + 1}=\lambda${sign}S_${a + 1}\mu,\quad c_${b + 1}=\lambda${sign}S_${b + 1}\mu`,
            String.raw`\mu=\left|\frac{c_${b + 1}-c_${a + 1}}{S_${a + 1}-S_${b + 1}}\right|=\left|\frac{${tex(offers[b], 2)}-${tp(offers[a], tex)}}{${SHIFT_TEX[a]}-${SHIFT_TEX[b]}}\right|=${tex(r.mu, 2)}`,
            String.raw`\lambda=c_${a + 1}${back}S_${a + 1}\mu=${tex(offers[a], 2)}${back}${SHIFT_TEX[a]}\times ${tex(r.mu, 2)}=${tex(r.lambda, 2)}`,
          );
        } else {
          lines.push(String.raw`\mu=0,\quad\lambda=c_${r.setter + 1}=${tex(r.lambda, 2)}`);
        }
        lines.push(
          String.raw`LMP_i=\lambda${sign}S_i\mu`,
          ...[0, 1, 2].map((i) => String.raw`LMP_${i + 1}=${tex(r.lambda, 2)}${sign}${SHIFT_TEX[i]}\times${tex(r.mu, 2)}=${tex(lmp[i], 2)}`),
          String.raw`\text{Rent}=\sum_i LMP_i(d_i-g_i)=${tex(r.loadPays, 2)}-${tp(r.genReceive, tex)}=${tex(r.rent, 2)}`,
          String.raw`\text{Rent}=\mu\,\lvert F_{13}\rvert=${tex(r.mu, 2)}\times${tex(Math.abs(flows.f13), 2)}=${tex(r.mu * Math.abs(flows.f13), 2)}`,
        );
        const { load } = r.references;
        if (!load.fallback) {
          const weighted = load.weights.map((w, i) => String.raw`${tex(w, 3)}\times${tp(lmp[i], tex)}`).join('+');
          lines.push(
            String.raw`\lambda^{(w)}=\sum_j w_j LMP_j`,
            String.raw`=${weighted}=${tex(load.lambda, 2)}`,
          );
        }
        return lines;
      });

      api.table((v, r) => {
        if (!r.ok) return { columns: [], rows: [] };
        const cap = [v.cap1, v.cap2, v.cap3];
        const d = [v.d1, v.d2, v.d3];
        return {
          caption: 'Baralar',
          columns: ['Bara', 'Üretim, MW', 'Yük, MW', 'LMP, $/MWh', 'Yük öder, $', 'Üretici alır, $'],
          rows: [
            ...[0, 1, 2].map((i) => [
              cap[i] > 0 ? `Bara ${i + 1}` : `Bara ${i + 1}, ünite yok`,
              mw(r.g[i]),
              mw(d[i]),
              price(r.lmp[i]),
              money(r.lmp[i] * d[i]),
              money(r.genRevenue[i]),
            ]),
            { total: true, cells: ['Toplam', mw(sum(r.g)), mw(sum(d)), '', money(r.loadPays), money(r.genReceive)] },
          ],
        };
      });

      api.text((v, r) => {
        if (!r.ok || !r.nextMw || r.exhausted) return '';
        const costly = r.lmp.indexOf(Math.max(...r.lmp));
        const moves = r.nextMw[costly].moves.filter(({ mw: size }) => Math.abs(size) > EPS);
        const offers = [v.c1, v.c2, v.c3];
        const steps = moves.map(({ bus, mw: size }) => `${unitName(bus)} ${size > 0 ? '+' : '−'}${mw(Math.abs(size))} MW`);
        const sumText = moves.map(({ bus, mw: size }, i) => {
          const joiner = size < 0 ? ' − ' : ' + ';
          return `${i ? joiner : ''}${mw(i ? Math.abs(size) : size)} × ${price(offers[bus])}`;
        }).join('');
        return `Hattı yerinde tutarak bara ${costly + 1} yüküne 1 MW eklemek için: ${steps.join(', ')}. `
          + `Maliyet ${sumText} = ${price(r.lmp[costly])} $/MWh.`;
      });

      api.text((v, r) => {
        if (!r.ok) return '';
        const peak = Math.max(...r.lmp);
        const bottom = Math.min(...r.lmp);
        const parts = [];
        if (r.offers.length && peak > Math.max(...r.offers) + 1e-6) {
          parts.push(`Bara ${r.lmp.indexOf(peak) + 1} fiyatı ${price(peak)} $/MWh, hiçbir teklif bu kadar yüksek değil.`);
        }
        if (bottom < 0 && r.offers.every((offer) => offer >= 0)) {
          parts.push(`Bara ${r.lmp.indexOf(bottom) + 1} fiyatı negatif, oysa bütün teklifler sıfır veya pozitif. Orada yük hattı rahatlatır, bu yüzden yüke para ödenir.`);
        }
        return parts.join(' ');
      });

      api.table((v, r) => {
        if (!r.ok) return { columns: [], rows: [] };
        const { bus3, bus1, load } = r.references;
        const line = (label, view) => [label, price(view.lambda), price(view.mcc[0]), price(view.mcc[1]), price(view.mcc[2])];
        return {
          caption: 'Referans seçimi: enerji ve tıkanıklık bileşeni kayar, LMP değişmez ($/MWh)',
          columns: ['Referans', 'Enerji (λ)', 'MCC 1', 'MCC 2', 'MCC 3'],
          rows: [
            line('Bara 3', bus3),
            line('Bara 1', bus1),
            line(load.fallback ? 'Yük ağırlıklı (yük yok, bara 3)' : 'Yük ağırlıklı', load),
          ],
        };
      });

      api.table((v, r) => {
        if (!r.ok) return { columns: [], rows: [] };
        return {
          caption: 'Para ve maliyet, $',
          columns: ['Kalem', 'Tutar'],
          rows: [
            ['Yükün ödediği', money(r.loadPays)],
            ['Üreticilerin aldığı', money(r.genReceive)],
            ['Congestion rent, FTR ve ARR sahiplerine', money(r.rent)],
            ['Üretim maliyeti, hat limitiyle', money(r.cost)],
            ['Üretim maliyeti, hat limiti olmasa', money(r.freeCost)],
            { total: true, cells: ['Kısıtın üretim maliyeti', money(r.congestionCost)] },
          ],
        };
      });

      api.text((v, r) => {
        if (!r.ok || !r.binding) return '';
        return `Hat limiti üretim maliyetini ${money(r.freeCost)} $ değerinden ${money(r.cost)} $ değerine çıkarıyor, `
          + `gerçek ek maliyet ${money(r.congestionCost)} $. Congestion rent ise ${money(r.rent)} $: bu tutar sistemden çıkmaz, `
          + 'yükten alınıp FTR ve ARR sahiplerine gider.';
      });

      api.text((v, r) => {
        if (!r.ok) return '';
        const parts = [];
        if (r.exhausted) {
          parts.push('Bir baraya 1 MW daha yük eklenirse çözüm kalmıyor, kapasite ya da hat tükendi. Bu noktada fiyat yukarı doğru tek değil, tablo çözümü destekleyen fiyatlardan birini gösterir. Gerçek bir ISO burada kıtlık fiyatı ya da ceza faktörü kullanır.');
        } else if (r.degenerate) {
          parts.push('Bu noktada fiyat tek değil, birden çok fiyat aynı çözümü destekliyor. Tablo en küçük μ değerini, sonra en yüksek λ değerini gösterir.');
        }
        if (r.tied) parts.push('Eşit teklifler yüzünden aynı maliyette başka dağıtımlar da var. Tablo birini gösterir.');
        return parts.join(' ');
      });

      api.chart((v, r) => {
        if (!r.ok) return null;
        const points = sweep(v, r);
        if (points.length < 2) return null;
        return {
          type: 'line',
          title: 'Hat limitine göre LMP, $/MWh',
          x: { label: '1-3 hat limiti, MW', format: (q) => num(q, 0) },
          y: { format: (value) => price(value) },
          series: [0, 1, 2].map((i) => ({
            name: `Bara ${i + 1}`,
            points: points.map((point) => [point.limit, point.r.lmp[i]]),
          })),
          marker: v.limit,
        };
      });

      api.chart((v, r) => {
        if (!r.ok) return null;
        const points = sweep(v, r);
        if (points.length < 2) return null;
        return {
          type: 'line',
          title: 'Hat limitine göre tıkanıklık parası, $',
          x: { label: '1-3 hat limiti, MW', format: (q) => num(q, 0) },
          y: { format: (value) => money(value) },
          series: [
            { name: 'Congestion rent', points: points.map((point) => [point.limit, point.r.rent]) },
            { name: 'Kısıtın üretim maliyeti', points: points.map((point) => [point.limit, point.r.congestionCost]) },
          ],
          marker: v.limit,
        };
      });

      api.note('Model kayıpsız DC ve tek saatlik. Ünitelerin tek kademeli teklifi, minimum üretimi ve başlatma maliyeti yok.');
      api.note('Congestion rent yükün ödediği ile üreticinin aldığı arasındaki farktır, el değiştiren paradır. Kısıtın üretim maliyeti ise pahalı üniteye geçmenin gerçek ek maliyetidir, rent geri dağıtılsa da kalır.');
    },
  });
})();
