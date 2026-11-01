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
    errorNumberLocale: 'tr',
    // BEGIN LANGUAGE COPY
    // Presentation catalogue; compute inputs and results keep their original values.
    strings: {
      "en": {
        "c0": "Load",
        "c1": "Item",
        "c2": "Total",
        "c3": "Amount",
        "c4": "Capacity",
        "c5": "Bus",
        "c6": "Buses",
        "c7": "Line",
        "c8": "Reference",
        "c9": "Offer",
        "c10": "Bus {p0}: {p1} must be a number.",
        "c11": "Bus {p0}: {p1} must be between {p2} and {p3} {p4}.",
        "c12": "The line limit must be a number.",
        "c13": "The line limit must be between {p0} and {p1} MW.",
        "c14": "No bus has any capacity. Enter capacity for at least one unit to calculate a price.",
        "c15": "Total load is {p0} MW; total capacity is {p1} MW. Reduce load or add capacity.",
        "c16": "At least {p0} MW must flow through line 1–3 with this load and capacity. ",
        "c17": "Raise the limit or change generation on either side of the line. ",
        "c18": "An actual ISO still produces a solution: it exceeds the limit and μ reaches the penalty factor. ",
        "c19": "This model does not calculate the penalty factor.",
        "c20": "Binding line",
        "c21": "Non-binding line",
        "c22": "Cheap unit at capacity",
        "c23": "Negative LMP",
        "c24": "Reverse flow",
        "c25": "Three-bus LMP",
        "c26": "Unit at bus {p0}",
        "c27": "Example: a triangle network with equal reactance and a limit on line 1–3. The numbers are illustrative.",
        "c28": "Between {p0} and {p1} $/MWh. A unit with zero capacity is excluded.",
        "c29": "Between 0 and {p0} MW.",
        "c30": "Bus {p0}",
        "c31": "Line 1–3 limit",
        "c32": "Between 0 and {p0} MW. The limit applies in both directions; the other two lines are unconstrained.",
        "c33": "Cannot calculate. {p0}",
        "c34": " in reverse",
        "c35": "Line 1–3{p0} is binding: flow {p1} MW, shadow price μ {p2} $/MWh. ",
        "c36": "The highest and lowest bus prices differ by {p0} $/MWh.",
        "c37": "The line is not binding: flow {p0} MW, limit {p1} MW. μ is zero; every bus has an LMP of {p2} $/MWh.",
        "c38": "Generation, MW",
        "c39": "Load, MW",
        "c40": "Load pays, $",
        "c41": "Generators receive, $",
        "c42": "Bus {p0}, no unit",
        "c43": "Adding 1 MW of load at bus {p0} while holding the line flow constant requires: {p1}. ",
        "c44": "Cost {p0} = {p1} $/MWh.",
        "c45": "The price at bus {p0} is {p1} $/MWh, above every offer.",
        "c46": "The price at bus {p0} is negative even though all offers are nonnegative. Load there relieves the line, so it is paid to consume.",
        "c47": "Reference choice shifts energy and congestion components; LMP is unchanged ($/MWh)",
        "c48": "Energy (λ)",
        "c49": "Bus 3",
        "c50": "Bus 1",
        "c51": "Load weighted (no load; bus 3)",
        "c52": "Load weighted",
        "c53": "Payments and costs, $",
        "c54": "Load payment",
        "c55": "Generator receipts",
        "c56": "Congestion rent, to FTR and ARR holders",
        "c57": "Production cost with the line limit",
        "c58": "Production cost without the line limit",
        "c59": "Production cost of the constraint",
        "c60": "The line limit raises production cost from {p0} $ to {p1} $, ",
        "c61": "a real additional cost of {p0} $. Congestion rent is {p1} $: it does not leave the system, ",
        "c62": "but transfers from load to FTR and ARR holders.",
        "c63": "Adding 1 MW of load at one bus makes the problem infeasible: capacity or the line is exhausted. The upward price is not unique here; the table shows one price supporting the solution. An actual ISO uses scarcity pricing or a penalty factor.",
        "c64": "The price is not unique at this point: several prices support the same solution. The table chooses the smallest μ, then the largest λ.",
        "c65": "Equal offers allow other dispatches at the same cost. The table shows one.",
        "c66": "LMP by line limit, $/MWh",
        "c67": "Line 1–3 limit, MW",
        "c68": "Congestion rent by line limit, $",
        "c69": "This is a lossless, one-hour DC model. Units have single-block offers, no minimum output and no start-up cost.",
        "c70": "Congestion rent is the difference between load payments and generator receipts: a cash transfer. The production cost of the constraint is the real cost of switching to more expensive generation; it remains even when rent is redistributed.",
        "c71": "offer",
        "c72": "capacity",
        "c73": "load"
      },
      "tr": {
        "c0": "Yük",
        "c1": "Kalem",
        "c2": "Toplam",
        "c3": "Tutar",
        "c4": "Kapasite",
        "c5": "Bara",
        "c6": "Baralar",
        "c7": "Hat",
        "c8": "Referans",
        "c9": "Teklif",
        "c10": "Bara {p0} için {p1} değeri sayı olmalı.",
        "c11": "Bara {p0} için {p1}, {p2} ile {p3} {p4} arasında olmalı.",
        "c12": "Hat limiti sayı olmalı.",
        "c13": "Hat limiti {p0} ile {p1} MW arasında olmalı.",
        "c14": "Hiçbir barada kapasite yok. Fiyat için en az bir üniteye kapasite gir.",
        "c15": "Toplam yük {p0} MW, toplam kapasite {p1} MW. Yükü azalt ya da kapasite ekle.",
        "c16": "Bu yük ve kapasiteyle 1-3 hattından en az {p0} MW geçmek zorunda. ",
        "c17": "Limiti yükselt ya da hattın iki yanındaki üretimi değiştir. ",
        "c18": "Gerçek bir ISO çözümü yine üretir: limit aşılır ve μ ceza faktörüne gider. ",
        "c19": "Bu model ceza faktörünü hesaplamıyor.",
        "c20": "Hat bağlı",
        "c21": "Hat gevşek",
        "c22": "Ucuz ünite kapasitede",
        "c23": "Negatif LMP",
        "c24": "Ters yönde akış",
        "c25": "3 baralı LMP",
        "c26": "Bara {p0} ünitesi",
        "c27": "Örnek: eşit reaktanslı üçgen şebeke, limit 1-3 hattında. Sayılar temsilîdir.",
        "c28": "{p0} ile {p1} $/MWh arası. Kapasite 0 ise hesaba girmez.",
        "c29": "0 ile {p0} MW arası.",
        "c30": "Bara {p0}",
        "c31": "1-3 hat limiti",
        "c32": "0 ile {p0} MW arası. Limit iki yönde de geçerli, diğer iki hat sınırsız.",
        "c33": "Hesap yapılamadı. {p0}",
        "c34": " ters yönde",
        "c35": "1-3 hattı{p0} limitte: akış {p1} MW, shadow price μ {p2} $/MWh. ",
        "c36": "En ucuz ve en pahalı bara arasında {p0} $/MWh fark var.",
        "c37": "Hat bağlı değil: akış {p0} MW, limit {p1} MW. μ sıfır, her barada LMP {p2} $/MWh.",
        "c38": "Üretim, MW",
        "c39": "Yük, MW",
        "c40": "Yük öder, $",
        "c41": "Üretici alır, $",
        "c42": "Bara {p0}, ünite yok",
        "c43": "Hattı yerinde tutarak bara {p0} yüküne 1 MW eklemek için: {p1}. ",
        "c44": "Maliyet {p0} = {p1} $/MWh.",
        "c45": "Bara {p0} fiyatı {p1} $/MWh, hiçbir teklif bu kadar yüksek değil.",
        "c46": "Bara {p0} fiyatı negatif, oysa bütün teklifler sıfır veya pozitif. Orada yük hattı rahatlatır, bu yüzden yüke para ödenir.",
        "c47": "Referans seçimi: enerji ve tıkanıklık bileşeni kayar, LMP değişmez ($/MWh)",
        "c48": "Enerji (λ)",
        "c49": "Bara 3",
        "c50": "Bara 1",
        "c51": "Yük ağırlıklı (yük yok, bara 3)",
        "c52": "Yük ağırlıklı",
        "c53": "Para ve maliyet, $",
        "c54": "Yükün ödediği",
        "c55": "Üreticilerin aldığı",
        "c56": "Congestion rent, FTR ve ARR sahiplerine",
        "c57": "Üretim maliyeti, hat limitiyle",
        "c58": "Üretim maliyeti, hat limiti olmasa",
        "c59": "Kısıtın üretim maliyeti",
        "c60": "Hat limiti üretim maliyetini {p0} $ değerinden {p1} $ değerine çıkarıyor, ",
        "c61": "gerçek ek maliyet {p0} $. Congestion rent ise {p1} $: bu tutar sistemden çıkmaz, ",
        "c62": "yükten alınıp FTR ve ARR sahiplerine gider.",
        "c63": "Bir baraya 1 MW daha yük eklenirse çözüm kalmıyor, kapasite ya da hat tükendi. Bu noktada fiyat yukarı doğru tek değil, tablo çözümü destekleyen fiyatlardan birini gösterir. Gerçek bir ISO burada kıtlık fiyatı ya da ceza faktörü kullanır.",
        "c64": "Bu noktada fiyat tek değil, birden çok fiyat aynı çözümü destekliyor. Tablo en küçük μ değerini, sonra en yüksek λ değerini gösterir.",
        "c65": "Eşit teklifler yüzünden aynı maliyette başka dağıtımlar da var. Tablo birini gösterir.",
        "c66": "Hat limitine göre LMP, $/MWh",
        "c67": "1-3 hat limiti, MW",
        "c68": "Hat limitine göre tıkanıklık parası, $",
        "c69": "Model kayıpsız DC ve tek saatlik. Ünitelerin tek kademeli teklifi, minimum üretimi ve başlatma maliyeti yok.",
        "c70": "Congestion rent yükün ödediği ile üreticinin aldığı arasındaki farktır, el değiştiren paradır. Kısıtın üretim maliyeti ise pahalı üniteye geçmenin gerçek ek maliyetidir, rent geri dağıtılsa da kalır.",
        "c71": "teklif",
        "c72": "kapasite",
        "c73": "yük"
      }
    },
    // END LANGUAGE COPY
    id: 'lmp-3bara',
    title: '3 baralı LMP',
    defaults: { ...FIRST },
    compute,

    mount(el, api) {
      const { num, money } = api.format;
      const price = (value) => num(value, 2);
      const mw = (value) => num(value, Number.isInteger(value) ? 0 : 2);
      const tp = (value, tex) => parens(value, tex(value, 2));
      const unitName = (bus) => api.t('c26', { p0: bus + 1 });

      api.example(api.t('c27'));
      api.presets(PRESETS);

      const offerHelp = api.t('c28', { p0: num(OFFER.min, 0), p1: num(OFFER.max, 0) });
      const sizeHelp = api.t('c29', { p0: num(MW.max, 0) });

      for (const bus of [1, 2, 3]) {
        api.group(api.t('c30', { p0: bus }));
        api.number(`c${bus}`, {
          label: api.t('c9'), unit: '$/MWh', min: OFFER.min, max: OFFER.max, step: 1, decimals: 2, help: offerHelp,
        });
        api.number(`cap${bus}`, {
          label: api.t('c4'), unit: 'MW', min: MW.min, max: MW.max, step: 10, decimals: 2, help: sizeHelp,
        });
        api.number(`d${bus}`, {
          label: api.t('c0'), unit: 'MW', min: MW.min, max: MW.max, step: 10, decimals: 2, help: sizeHelp,
        });
      }

      api.group(api.t('c7'));
      api.slider('limit', {
        label: api.t('c31'),
        unit: 'MW',
        min: 0,
        max: limitTop,
        step: 1,
        decimals: 2,
        help: api.t('c32', { p0: num(MW.max, 0) }),
      });

      api.text((v, r) => (r.ok ? '' : api.t('c33', { p0: r.problem })));

      api.text((v, r) => {
        if (!r.ok) return '';
        const f = Math.abs(r.flows.f13);
        if (r.binding) {
          const reverse = r.direction < 0 ? api.t('c34') : '';
          return api.t('c35', { p0: reverse, p1: mw(f), p2: price(r.mu) })
            + api.t('c36', { p0: price(Math.max(...r.lmp) - Math.min(...r.lmp)) });
        }
        return api.t('c37', { p0: mw(f), p1: mw(r.limit), p2: price(r.lmp[0]) });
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
          caption: api.t('c6'),
          columns: [api.t('c5'), api.t('c38'), api.t('c39'), 'LMP, $/MWh', api.t('c40'), api.t('c41')],
          rows: [
            ...[0, 1, 2].map((i) => [
              cap[i] > 0 ? api.t('c30', { p0: i + 1 }) : api.t('c42', { p0: i + 1 }),
              mw(r.g[i]),
              mw(d[i]),
              price(r.lmp[i]),
              money(r.lmp[i] * d[i]),
              money(r.genRevenue[i]),
            ]),
            { total: true, cells: [api.t('c2'), mw(sum(r.g)), mw(sum(d)), '', money(r.loadPays), money(r.genReceive)] },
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
        return api.t('c43', { p0: costly + 1, p1: steps.join(', ') })
          + api.t('c44', { p0: sumText, p1: price(r.lmp[costly]) });
      });

      api.text((v, r) => {
        if (!r.ok) return '';
        const peak = Math.max(...r.lmp);
        const bottom = Math.min(...r.lmp);
        const parts = [];
        if (r.offers.length && peak > Math.max(...r.offers) + 1e-6) {
          parts.push(api.t('c45', { p0: r.lmp.indexOf(peak) + 1, p1: price(peak) }));
        }
        if (bottom < 0 && r.offers.every((offer) => offer >= 0)) {
          parts.push(api.t('c46', { p0: r.lmp.indexOf(bottom) + 1 }));
        }
        return parts.join(' ');
      });

      api.table((v, r) => {
        if (!r.ok) return { columns: [], rows: [] };
        const { bus3, bus1, load } = r.references;
        const line = (label, view) => [label, price(view.lambda), price(view.mcc[0]), price(view.mcc[1]), price(view.mcc[2])];
        return {
          caption: api.t('c47'),
          columns: [api.t('c8'), api.t('c48'), 'MCC 1', 'MCC 2', 'MCC 3'],
          rows: [
            line(api.t('c49'), bus3),
            line(api.t('c50'), bus1),
            line(load.fallback ? api.t('c51') : api.t('c52'), load),
          ],
        };
      });

      api.table((v, r) => {
        if (!r.ok) return { columns: [], rows: [] };
        return {
          caption: api.t('c53'),
          columns: [api.t('c1'), api.t('c3')],
          rows: [
            [api.t('c54'), money(r.loadPays)],
            [api.t('c55'), money(r.genReceive)],
            [api.t('c56'), money(r.rent)],
            [api.t('c57'), money(r.cost)],
            [api.t('c58'), money(r.freeCost)],
            { total: true, cells: [api.t('c59'), money(r.congestionCost)] },
          ],
        };
      });

      api.text((v, r) => {
        if (!r.ok || !r.binding) return '';
        return api.t('c60', { p0: money(r.freeCost), p1: money(r.cost) })
          + api.t('c61', { p0: money(r.congestionCost), p1: money(r.rent) })
          + api.t('c62');
      });

      api.text((v, r) => {
        if (!r.ok) return '';
        const parts = [];
        if (r.exhausted) {
          parts.push(api.t('c63'));
        } else if (r.degenerate) {
          parts.push(api.t('c64'));
        }
        if (r.tied) parts.push(api.t('c65'));
        return parts.join(' ');
      });

      api.chart((v, r) => {
        if (!r.ok) return null;
        const points = sweep(v, r);
        if (points.length < 2) return null;
        return {
          type: 'line',
          title: api.t('c66'),
          x: { label: api.t('c67'), format: (q) => num(q, 0) },
          y: { format: (value) => price(value) },
          series: [0, 1, 2].map((i) => ({
            name: api.t('c30', { p0: i + 1 }),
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
          title: api.t('c68'),
          x: { label: api.t('c67'), format: (q) => num(q, 0) },
          y: { format: (value) => money(value) },
          series: [
            { name: 'Congestion rent', points: points.map((point) => [point.limit, point.r.rent]) },
            { name: api.t('c59'), points: points.map((point) => [point.limit, point.r.congestionCost]) },
          ],
          marker: v.limit,
        };
      });

      api.note(api.t('c69'));
      api.note(api.t('c70'));
    },
  });
})();
