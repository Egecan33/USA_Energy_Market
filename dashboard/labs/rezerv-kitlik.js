// Energy and one reserve product co-optimized on two units, with a stepped reserve demand curve.
// Formulas and numbers, in the research notes:
//   10-calc-clearing-lmp.md, Calculation 13, example E08.
//   12-calc-reserves-scarcity-as.md, Calculation 3.1, the opportunity cost identity.
//
// The primal comes from the vertices of the polytope. LMP and MCP come from the dual function,
// so they are exact and carry no finite-difference noise. At a kink several prices are optimal,
// and the pair shown is the one for the next MW of load: the largest optimal LMP.
(function () {
  'use strict';

  // FERC Order 831: verified cost offers count for pricing only up to $2,000/MWh.
  const OFFER_CAP = 2000;
  const EPSILON = 1e-9;
  const TIE = 1e-6;
  const PRICE_TIE = 1e-7;

  const LIMITS = {
    D: { label: 'Yük', min: 0, max: 10000, unit: 'MW' },
    cA: { label: 'A enerji teklifi', min: 0, max: OFFER_CAP, unit: '$/MWh' },
    capA: { label: 'A kapasitesi', min: 1, max: 5000, unit: 'MW' },
    limA: { label: 'A rezerv sınırı', min: 0, max: 5000, unit: 'MW' },
    rhoA: { label: 'A rezerv teklifi', min: 0, max: 1000, unit: '$/MW-h' },
    cB: { label: 'B enerji teklifi', min: 0, max: OFFER_CAP, unit: '$/MWh' },
    capB: { label: 'B kapasitesi', min: 1, max: 5000, unit: 'MW' },
    limB: { label: 'B rezerv sınırı', min: 0, max: 5000, unit: 'MW' },
    rhoB: { label: 'B rezerv teklifi', min: 0, max: 1000, unit: '$/MW-h' },
    w1: { label: 'Birinci basamak genişliği', min: 0, max: 5000, unit: 'MW' },
    v1: { label: 'Birinci basamak değeri', min: 0, max: 10000, unit: '$/MW-h' },
    w2: { label: 'İkinci basamak genişliği', min: 0, max: 5000, unit: 'MW' },
    v2: { label: 'İkinci basamak değeri', min: 0, max: 10000, unit: '$/MW-h' },
  };

  const plain = (value) => String(value).replace(/\B(?=(\d{3})+(?!\d))/g, '.');

  function validate(v) {
    for (const [key, limit] of Object.entries(LIMITS)) {
      const value = v[key];
      if (typeof value !== 'number' || !Number.isFinite(value)) {
        throw new Error(`${limit.label} bir sayı olmalı.`);
      }
      if (value < limit.min || value > limit.max) {
        throw new Error(`${limit.label} ${plain(limit.min)} ile ${plain(limit.max)} ${limit.unit} arasında olmalı.`);
      }
    }
    if (v.v2 > v.v1) {
      throw new Error('Rezerv talep eğrisi azalan olmalı: ikinci basamak birinciden pahalı olamaz.');
    }
    if (v.D > v.capA + v.capB) {
      throw new Error(`Yük toplam kapasiteyi (${plain(v.capA + v.capB)} MW) aşıyor. Bu model enerji açığını fiyatlamaz.`);
    }
  }

  // Least value of (c - lmp) g + (rho - mcp) s over the unit's polygon, read at its four corners.
  function unitDual(lmp, mcp, c, rho, cap, lim) {
    const most = Math.min(lim, cap);
    const energy = c - lmp;
    const reserve = rho - mcp;
    return Math.min(0, cap * energy, most * reserve, (cap - most) * energy + most * reserve);
  }

  function dualValue(v, lmp, mcp) {
    return lmp * v.D
      + unitDual(lmp, mcp, v.cA, v.rhoA, v.capA, v.limA)
      + unitDual(lmp, mcp, v.cB, v.rhoB, v.capB, v.limB)
      + v.w1 * Math.min(0, mcp - v.v1)
      + v.w2 * Math.min(0, mcp - v.v2);
  }

  // The dual is concave and piecewise linear in (lmp, mcp) with kinks along lmp = c,
  // mcp = rho, mcp = V, mcp = 0 and lmp - c = mcp - rho. Its best points are crossings of those.
  function candidates(v) {
    const energy = [v.cA, v.cB];
    const reserve = [0, v.rhoA, v.rhoB, v.v1, v.v2];
    const gaps = [v.cA - v.rhoA, v.cB - v.rhoB];
    const pairs = [];
    for (const lmp of energy) for (const mcp of reserve) pairs.push([lmp, mcp]);
    for (const gap of gaps) {
      for (const lmp of energy) pairs.push([lmp, lmp - gap]);
      for (const mcp of reserve) pairs.push([mcp + gap, mcp]);
    }
    return pairs.filter((pair) => pair[1] >= 0);
  }

  function solvePrices(v) {
    const scored = candidates(v).map(([lmp, mcp]) => ({ lmp, mcp, value: dualValue(v, lmp, mcp) }));
    const best = Math.max(...scored.map((point) => point.value));
    const optimal = scored.filter((point) => point.value >= best - TIE);
    const lmps = optimal.map((point) => point.lmp);
    const high = Math.max(...lmps);
    const low = Math.min(...lmps);
    const atCapacity = v.D >= v.capA + v.capB;
    // At full capacity no next MW exists, so the price is the one for the last MW served.
    const lmp = atCapacity ? low : high;
    const mcp = Math.min(...optimal.filter((point) => Math.abs(point.lmp - lmp) <= PRICE_TIE).map((point) => point.mcp));
    return {
      lmp,
      mcp,
      value: best,
      atCapacity,
      atKink: v.D > 0 && !atCapacity && high - low > PRICE_TIE,
      lmpBefore: v.D > 0 ? low : null,
    };
  }

  function det3(a, b, c) {
    return a[0] * (b[1] * c[2] - b[2] * c[1])
      - a[1] * (b[0] * c[2] - b[2] * c[0])
      + a[2] * (b[0] * c[1] - b[1] * c[0]);
  }

  // Three planes meet in one point, or return null when they do not.
  function crossing(p, q, r) {
    const size = det3(p, q, r);
    if (Math.abs(size) < EPSILON) return null;
    const rhs = [p[3], q[3], r[3]];
    const column = (i) => [p, q, r].map((row, k) => row.map((value, j) => (j === i ? rhs[k] : value)));
    return [0, 1, 2].map((i) => det3(...column(i)) / size);
  }

  const snap = (value) => Math.round(value * 1e9) / 1e9;

  // Variables gA, sA and R, with gB = D - gA and sB = R - sA. Each row reads a g + b s + c R <= d.
  function solveDispatch(v) {
    const value = (R) => v.v1 * Math.min(R, v.w1) + v.v2 * Math.max(R - v.w1, 0);
    const cost = (gA, sA, R) => v.cA * gA + v.cB * (v.D - gA) + v.rhoA * sA + v.rhoB * (R - sA) - value(R);
    let best = null;
    for (const [bottom, top] of [[0, v.w1], [v.w1, v.w1 + v.w2]]) {
      const planes = [
        [1, 0, 0, v.capA],
        [-1, 0, 0, 0],
        [1, 0, 0, v.D],
        [-1, 0, 0, v.capB - v.D],
        [0, 1, 0, v.limA],
        [0, -1, 0, 0],
        [0, -1, 1, v.limB],
        [0, 1, -1, 0],
        [1, 1, 0, v.capA],
        [-1, -1, 1, v.capB - v.D],
        [0, 0, 1, top],
        [0, 0, -1, -bottom],
      ];
      for (let i = 0; i < planes.length; i += 1) {
        for (let j = i + 1; j < planes.length; j += 1) {
          for (let k = j + 1; k < planes.length; k += 1) {
            const point = crossing(planes[i], planes[j], planes[k]);
            if (point && planes.every((p) => p[0] * point[0] + p[1] * point[1] + p[2] * point[2] <= p[3] + EPSILON)) {
              const [gA, sA, R] = point.map(snap);
              const objective = cost(gA, sA, R);
              const better = !best || objective < best.objective - TIE
                || (objective < best.objective + TIE && (R > best.R + EPSILON || (Math.abs(R - best.R) <= EPSILON && sA > best.sA + EPSILON)));
              if (better) best = { gA, sA, R, objective };
            }
          }
        }
      }
    }
    return best;
  }

  function settleUnit(name, g, s, c, rho, cap, lim, prices) {
    const rent = Math.max(prices.lmp - c, 0);
    const most = Math.min(lim, cap);
    return {
      name,
      g,
      s,
      c,
      rho,
      margin: prices.lmp - c,
      rent,
      kappa: s > 0 ? Math.max(prices.mcp - rho - rent, 0) : 0,
      atCapacity: g + s >= cap - EPSILON,
      atLimit: s >= most - EPSILON && most > 0,
      energyRevenue: g * prices.lmp,
      reserveRevenue: s * prices.mcp,
      profit: g * (prices.lmp - c) + s * (prices.mcp - rho),
    };
  }

  function compute(inputs) {
    const v = inputs;
    validate(v);
    const prices = solvePrices(v);
    const { gA, sA, R, objective } = solveDispatch(v);
    const gB = snap(v.D - gA);
    const sB = snap(R - sA);
    const x1 = Math.min(R, v.w1);
    const x2 = snap(R - x1);
    const short1 = snap(v.w1 - x1);
    const short2 = snap(v.w2 - x2);
    const unitA = settleUnit('A', gA, sA, v.cA, v.rhoA, v.capA, v.limA, prices);
    const unitB = settleUnit('B', gB, sB, v.cB, v.rhoB, v.capB, v.limB, prices);
    // The identity is read on a unit holding both products with its reserve limit not binding.
    const anchor = [unitA, unitB].find((u) => u.g > EPSILON && u.s > EPSILON && !u.atLimit) || null;
    const shortage = short1 > EPSILON || short2 > EPSILON;
    let regime = 'bol';
    if (short1 > EPSILON) regime = 'kitlik-1';
    else if (short2 > EPSILON) regime = 'kitlik-2';
    else if (anchor && anchor.margin > PRICE_TIE) regime = 'firsat';
    return {
      gA, gB, sA, sB, x1, x2,
      reserve: R,
      short1, short2,
      shortfall: snap(short1 + short2),
      shortage,
      regime,
      lmp: prices.lmp,
      mcp: prices.mcp,
      lmpBefore: prices.lmpBefore,
      atKink: prices.atKink,
      atCapacity: prices.atCapacity,
      objective,
      dualObjective: prices.value,
      units: { A: unitA, B: unitB },
      anchor: anchor ? anchor.name : null,
      loadPays: v.D * prices.lmp + R * prices.mcp,
      ceiling: OFFER_CAP + 2 * v.v1,
    };
  }

  // LMP and MCP over the whole load range. Prices are flat between kinks, so each kink is found
  // by bisection and appears as a vertical step.
  function curve(inputs) {
    validate(inputs);
    const top = inputs.capA + inputs.capB;
    const at = (D) => {
      const { lmp, mcp } = solvePrices({ ...inputs, D });
      return { D, lmp, mcp };
    };
    const same = (a, b) => Math.abs(a.lmp - b.lmp) <= PRICE_TIE && Math.abs(a.mcp - b.mcp) <= PRICE_TIE;
    const points = [];
    function refine(a, b) {
      if (same(a, b)) return;
      if (b.D - a.D < 1e-6) {
        points.push(a, b);
        return;
      }
      const middle = at((a.D + b.D) / 2);
      refine(a, middle);
      refine(middle, b);
    }
    const steps = 96;
    let previous = at(0);
    points.push(previous);
    for (let i = 1; i <= steps; i += 1) {
      const next = at((top * i) / steps);
      refine(previous, next);
      points.push(next);
      previous = next;
    }
    return points.sort((a, b) => a.D - b.D);
  }

  // The chart stretches its axis to the next tick, so a line ending there reaches its end label.
  function roundAxis(value) {
    const raw = value / 5;
    const magnitude = 10 ** Math.floor(Math.log10(raw));
    const scaled = raw / magnitude;
    const step = (scaled <= 1 ? 1 : scaled <= 2 ? 2 : scaled <= 5 ? 5 : 10) * magnitude;
    return Math.ceil(value / step) * step;
  }

  const DEFAULTS = {
    D: 150,
    cA: 20, capA: 100, limA: 30, rhoA: 0,
    cB: 50, capB: 100, limB: 20, rhoB: 0,
    w1: 25, v1: 850,
    w2: 10, v2: 300,
  };

  const PRESETS = [
    { label: 'Yük 150, rezerv tam', values: { D: 150 } },
    { label: 'Yük 165, tam eşikte', values: { D: 165 } },
    { label: 'Yük 170, $300 basamağı', values: { D: 170 } },
    { label: 'Yük 178, $850 basamağı', values: { D: 178 } },
  ];

  KB.registerLab({
    errorNumberLocale: 'tr',
    // BEGIN LANGUAGE COPY
    // Presentation catalogue; compute inputs and results keep their original values.
    strings: {
      "en": {
        "c0": "Load",
        "c1": "Item",
        "c2": "Total",
        "c3": "Cost",
        "c4": "Step",
        "c5": "First",
        "c6": "A energy offer",
        "c7": "A capacity",
        "c8": "A reserve limit",
        "c9": "A reserve offer",
        "c10": "B energy offer",
        "c11": "B capacity",
        "c12": "B reserve limit",
        "c13": "B reserve offer",
        "c14": "First-step width",
        "c15": "First-step value",
        "c16": "Second-step width",
        "c17": "Second-step value",
        "c18": "{p0} must be a number.",
        "c19": "{p0} must be between {p1} and {p2} {p3}.",
        "c20": "The reserve demand curve must slope downward: the second step cannot be more expensive than the first.",
        "c21": "Load exceeds total capacity ({p0} MW). This model does not price an energy shortfall.",
        "c22": "Load 150, reserves fully met",
        "c23": "Load 165, at the breakpoint",
        "c24": "Load 170, $300 step",
        "c25": "Load 178, $850 step",
        "c26": "Reserve scarcity and LMP",
        "c27": "Example: two units and one reserve product. The units are teaching examples; $850 and $300 are PJM Manual 11 penalty factors.",
        "c28": "Load, D",
        "c29": "Energy balance: gA + gB = D. Total capacity sets the upper bound.",
        "c30": "Unit A",
        "c31": "Energy offer, cA",
        "c32": "The offer cap used in pricing is $2,000/MWh.",
        "c33": "Capacity, PmaxA",
        "c34": "Reserve limit, limA",
        "c35": "Usually determined by ramp capability.",
        "c36": "Reserve offer, ρA",
        "c37": "Unit B",
        "c38": "Energy offer, cB",
        "c39": "Capacity, PmaxB",
        "c40": "Reserve limit, limB",
        "c41": "Reserve offer, ρB",
        "c42": "Reserve demand curve",
        "c43": "First-step width, W1",
        "c44": "First-step value, V1",
        "c45": "Second-step width, W2",
        "c46": "Second-step value, V2",
        "c47": "LMP {p0} $/MWh, MCP {p1} $/MW-h, reserves held {p2} MW, shortfall {p3} MW.",
        "c48": "Value",
        "c49": "Both units are at full capacity with no headroom for reserves. There is no next MW; prices describe the last MW served.",
        "c50": " {p0} supplies the next MW by converting reserves into energy, so LMP = {p1} + {p2} − {p3} = {p4}.",
        "c51": " There are no reserves to convert into energy, so scarcity does not pass into LMP; the reserve limit binds.",
        "c52": "Reserves are short by {p0} MW; MCP is {p1}.{p2}",
        "c53": "No scarcity. MCP is {p0}: {p1} gives up {p2} $/MWh of energy margin to hold reserves{p3}.",
        "c54": ", plus its {p0} offer",
        "c55": "Reserves are abundant. There is no opportunity cost; MCP stays at {p0}.",
        "c56": "Exactly at a breakpoint: LMP was {p0} up to this MW; the next MW costs {p1}. Results show the next MW.",
        "c57": "Units, this hour",
        "c58": "Energy g, MW",
        "c59": "Reserves s, MW",
        "c60": "Energy margin LMP − c, $/MWh",
        "c61": "Reserve-limit value κ, $/MW-h",
        "c62": "Energy revenue, $",
        "c63": "Reserve revenue, $",
        "c64": "Margin above offer, $",
        "c65": "Width, MW",
        "c66": "Value, $/MW-h",
        "c67": "Served, MW",
        "c68": "Shortfall, MW",
        "c69": "Second",
        "c70": "LMP and MCP by load, $/MWh",
        "c71": "Load, MW",
        "c72": "Reserve demand curve and MCP, $/MW-h",
        "c73": "Reserves, MW",
        "c74": "Demand curve",
        "c75": "PJM energy-component cap when both reserve curves are short: {p0} + 2 × {p1} = {p2} $/MWh. ",
        "c76": "There is only one curve here: even with an offer of {p0}, LMP reaches at most {p1} + {p2} = {p3}, so the cap does not bind.",
        "c77": "One zone, one interval and one reserve product. No network, ramp timing or nested reserve products. Scarcity is the scarcity seen by the pricing run."
      },
      "tr": {
        "c0": "Yük",
        "c1": "Kalem",
        "c2": "Toplam",
        "c3": "Maliyet",
        "c4": "Basamak",
        "c5": "Birinci",
        "c6": "A enerji teklifi",
        "c7": "A kapasitesi",
        "c8": "A rezerv sınırı",
        "c9": "A rezerv teklifi",
        "c10": "B enerji teklifi",
        "c11": "B kapasitesi",
        "c12": "B rezerv sınırı",
        "c13": "B rezerv teklifi",
        "c14": "Birinci basamak genişliği",
        "c15": "Birinci basamak değeri",
        "c16": "İkinci basamak genişliği",
        "c17": "İkinci basamak değeri",
        "c18": "{p0} bir sayı olmalı.",
        "c19": "{p0} {p1} ile {p2} {p3} arasında olmalı.",
        "c20": "Rezerv talep eğrisi azalan olmalı: ikinci basamak birinciden pahalı olamaz.",
        "c21": "Yük toplam kapasiteyi ({p0} MW) aşıyor. Bu model enerji açığını fiyatlamaz.",
        "c22": "Yük 150, rezerv tam",
        "c23": "Yük 165, tam eşikte",
        "c24": "Yük 170, $300 basamağı",
        "c25": "Yük 178, $850 basamağı",
        "c26": "Rezerv kıtlığı ve LMP",
        "c27": "Örnek: iki ünite, tek rezerv ürünü. Üniteler öğretim için seçildi; $850 ve $300 PJM Manual 11 ceza faktörleridir.",
        "c28": "Yük, D",
        "c29": "Enerji dengesi: gA + gB = D. Üst sınır toplam kapasitedir.",
        "c30": "Ünite A",
        "c31": "Enerji teklifi, cA",
        "c32": "Fiyatlamada sayılan üst sınır $2.000/MWh.",
        "c33": "Kapasite, PmaxA",
        "c34": "Rezerv sınırı, limA",
        "c35": "Genellikle rampa hızından gelir.",
        "c36": "Rezerv teklifi, ρA",
        "c37": "Ünite B",
        "c38": "Enerji teklifi, cB",
        "c39": "Kapasite, PmaxB",
        "c40": "Rezerv sınırı, limB",
        "c41": "Rezerv teklifi, ρB",
        "c42": "Rezerv talep eğrisi",
        "c43": "Birinci basamak genişliği, W1",
        "c44": "Birinci basamak değeri, V1",
        "c45": "İkinci basamak genişliği, W2",
        "c46": "İkinci basamak değeri, V2",
        "c47": "LMP {p0} $/MWh, MCP {p1} $/MW-h, tutulan rezerv {p2} MW, açık {p3} MW.",
        "c48": "Değer",
        "c49": "İki ünite de tam kapasitede ve rezerv tutacak boşluk kalmadı. Bir sonraki MW yok, fiyatlar son karşılanan MW içindir.",
        "c50": " Sonraki MW'ı {p0} rezervinden çevirerek üretir, bu yüzden LMP = {p1} + {p2} − {p3} = {p4}.",
        "c51": " Enerjiye çevrilecek rezerv olmadığı için kıtlık LMP'ye geçmiyor; rezerv sınırı bağlayıcı.",
        "c52": "Rezerv {p0} MW açık, MCP {p1} oldu.{p2}",
        "c53": "Kıtlık yok. MCP {p0}: {p1} rezerv tutmak için {p2} $/MWh enerji marjından vazgeçiyor{p3}.",
        "c54": ", üstüne {p0} teklifi var",
        "c55": "Rezerv bol. Fırsat maliyeti oluşmuyor, MCP {p0} kalıyor.",
        "c56": "Tam kırılma noktası: bu MW'a kadar LMP {p0} idi, bir sonraki MW {p1}. Sonuçlar bir sonraki MW'ı gösterir.",
        "c57": "Üniteler, bu saat için",
        "c58": "Enerji g, MW",
        "c59": "Rezerv s, MW",
        "c60": "Enerji marjı LMP − c, $/MWh",
        "c61": "Rezerv sınırının değeri κ, $/MW-h",
        "c62": "Enerji geliri, $",
        "c63": "Rezerv geliri, $",
        "c64": "Offer üstü marj, $",
        "c65": "Genişlik, MW",
        "c66": "Değer, $/MW-h",
        "c67": "Karşılanan, MW",
        "c68": "Açık, MW",
        "c69": "İkinci",
        "c70": "Yüke göre LMP ve MCP, $/MWh",
        "c71": "Yük, MW",
        "c72": "Rezerv talep eğrisi ve MCP, $/MW-h",
        "c73": "Rezerv, MW",
        "c74": "Talep eğrisi",
        "c75": "PJM enerji bileşeni tavanı, iki rezerv eğrisi birden kısa kalırsa: {p0} + 2 × {p1} = {p2} $/MWh. ",
        "c76": "Burada tek eğri var: teklif {p0} olsa bile LMP en çok {p1} + {p2} = {p3} olur, tavan bağlamaz.",
        "c77": "Tek bölge, tek aralık, tek rezerv ürünü. Ağ, rampa zamanı ve iç içe rezerv ürünleri yok. Kıtlık, fiyatlama çalışmasının gördüğü kıtlıktır."
      }
    },
    // END LANGUAGE COPY
    id: 'rezerv-kitlik',
    title: 'Rezerv kıtlığı ve LMP',
    defaults: DEFAULTS,
    compute,
    curve,

    mount(el, api) {
      const { num } = api.format;
      const money = (value) => num(value, Number.isInteger(value) ? 0 : 2);
      const mw = (value) => num(value, Number.isInteger(value) ? 0 : 1);

      api.example(api.t('c27'));
      api.presets(PRESETS);

      api.group(api.t('c0'));
      api.slider('D', {
        label: api.t('c28'),
        unit: 'MW',
        min: 0,
        max: (v) => v.capA + v.capB,
        step: 1,
        help: api.t('c29'),
      });

      api.group(api.t('c30'));
      api.number('cA', { label: api.t('c31'), unit: '$/MWh', min: 0, max: OFFER_CAP, step: 1, help: api.t('c32') });
      api.number('capA', { label: api.t('c33'), unit: 'MW', min: 1, max: 5000, step: 1 });
      api.number('limA', { label: api.t('c34'), unit: 'MW', min: 0, max: 5000, step: 1, help: api.t('c35') });
      api.number('rhoA', { label: api.t('c36'), unit: '$/MW-h', min: 0, max: 1000, step: 0.5 });

      api.group(api.t('c37'));
      api.number('cB', { label: api.t('c38'), unit: '$/MWh', min: 0, max: OFFER_CAP, step: 1 });
      api.number('capB', { label: api.t('c39'), unit: 'MW', min: 1, max: 5000, step: 1 });
      api.number('limB', { label: api.t('c40'), unit: 'MW', min: 0, max: 5000, step: 1 });
      api.number('rhoB', { label: api.t('c41'), unit: '$/MW-h', min: 0, max: 1000, step: 0.5 });

      api.group(api.t('c42'));
      api.number('w1', { label: api.t('c43'), unit: 'MW', min: 0, max: 5000, step: 1 });
      api.number('v1', { label: api.t('c44'), unit: '$/MW-h', min: 0, max: 10000, step: 10, help: 'PJM Step 1 penalty factor: $850.' });
      api.number('w2', { label: api.t('c45'), unit: 'MW', min: 0, max: 5000, step: 1 });
      api.number('v2', { label: api.t('c46'), unit: '$/MW-h', min: 0, max: 10000, step: 10, help: 'PJM Step 2 penalty factor: $300.' });

      api.text((v, r) => api.t('c47', { p0: money(r.lmp), p1: money(r.mcp), p2: mw(r.reserve), p3: mw(r.shortfall) }));

      api.formula((v, r, tex) => {
        const t = (value) => tex(value, Number.isInteger(value) ? 0 : 2);
        const offers = v.cA * r.gA + v.cB * r.gB + v.rhoA * r.sA + v.rhoB * r.sB;
        const worth = v.v1 * r.x1 + v.v2 * r.x2;
        const lines = [
          String.raw`\min\ c_A g_A + c_B g_B + \rho_A s_A + \rho_B s_B - V_1 x_1 - V_2 x_2`,
          String.raw`\text{Maliyet} = ${t(v.cA)} \times ${t(r.gA)} + ${t(v.cB)} \times ${t(r.gB)} + ${t(v.rhoA)} \times ${t(r.sA)} + ${t(v.rhoB)} \times ${t(r.sB)} = ${t(offers)}`,
          String.raw`\text{Değer} = ${t(v.v1)} \times ${t(r.x1)} + ${t(v.v2)} \times ${t(r.x2)} = ${t(worth)}`,
          String.raw`\text{Maliyet} - \text{Değer} = ${t(offers)} - ${t(worth)} = ${t(r.objective)}`,
          String.raw`g_A + g_B = ${t(r.gA)} + ${t(r.gB)} = ${t(v.D)} = D`,
          String.raw`s_A + s_B = ${t(r.sA)} + ${t(r.sB)} = ${t(r.reserve)} = ${t(r.x1)} + ${t(r.x2)} = x_1 + x_2`,
        ];
        if (r.anchor) {
          const u = r.units[r.anchor];
          const n = r.anchor;
          lines.push(
            String.raw`\text{MCP} = \rho_${n} + (\text{LMP} - c_${n}) = ${t(u.rho)} + (${t(r.lmp)} - ${t(u.c)}) = ${t(r.mcp)}`,
            String.raw`\text{LMP} = c_${n} + \text{MCP} - \rho_${n} = ${t(u.c)} + ${t(r.mcp)} - ${t(u.rho)} = ${t(r.lmp)}`,
          );
        }
        return lines;
      });

      api.text((v, r) => {
        const u = r.anchor ? r.units[r.anchor] : null;
        if (r.atCapacity) return api.t('c49');
        if (r.regime === 'kitlik-1' || r.regime === 'kitlik-2') {
          const tail = u
            ? api.t('c50', { p0: u.name, p1: money(u.c), p2: money(r.mcp), p3: money(u.rho), p4: money(r.lmp) })
            : api.t('c51');
          return api.t('c52', { p0: mw(r.shortfall), p1: money(r.mcp), p2: tail });
        }
        if (r.regime === 'firsat') {
          return api.t('c53', { p0: money(r.mcp), p1: u.name, p2: money(u.margin), p3: u.rho ? api.t('c54', { p0: money(u.rho) }) : '' });
        }
        return api.t('c55', { p0: money(r.mcp) });
      });

      api.text((v, r) => (r.atKink
        ? api.t('c56', { p0: money(r.lmpBefore), p1: money(r.lmp) })
        : ''));

      api.table((v, r) => {
        const { A, B } = r.units;
        const row = (label, read, format) => [label, format(read(A)), format(read(B))];
        const sum = (label, read) => [label, money(read(A)), money(read(B)), money(read(A) + read(B))];
        return {
          caption: api.t('c57'),
          columns: [api.t('c1'), 'A', 'B', api.t('c2')],
          rows: [
            [...row(api.t('c58'), (u) => u.g, mw), mw(v.D)],
            [...row(api.t('c59'), (u) => u.s, mw), mw(r.reserve)],
            [...row(api.t('c60'), (u) => u.margin, money), ''],
            [...row(api.t('c61'), (u) => u.kappa, money), ''],
            sum(api.t('c62'), (u) => u.energyRevenue),
            sum(api.t('c63'), (u) => u.reserveRevenue),
            { total: true, cells: sum(api.t('c64'), (u) => u.profit) },
          ],
        };
      });

      api.table((v, r) => ({
        caption: api.t('c42'),
        columns: [api.t('c4'), api.t('c65'), api.t('c66'), api.t('c67'), api.t('c68')],
        rows: [
          [api.t('c5'), mw(v.w1), money(v.v1), mw(r.x1), mw(r.short1)],
          [api.t('c69'), mw(v.w2), money(v.v2), mw(r.x2), mw(r.short2)],
        ],
      }));

      api.chart((v) => {
        const points = curve(v);
        return {
          type: 'line',
          title: api.t('c70'),
          x: { label: api.t('c71'), format: (value) => num(value, 0) },
          y: { format: (value) => num(value, 0) },
          series: [
            { name: 'LMP', points: points.map((p) => [p.D, p.lmp]) },
            { name: 'MCP', points: points.map((p) => [p.D, p.mcp]) },
          ],
          marker: v.D,
        };
      });

      api.chart((v, r) => {
        const wide = v.w1 + v.w2;
        const top = roundAxis(Math.max(wide * 1.25, r.reserve * 1.25, 1));
        const step = 1e-6;
        const demand = (q) => {
          if (q <= v.w1) return v.v1;
          return q <= wide ? v.v2 : 0;
        };
        const xs = [...new Set([0, v.w1, v.w1 + step, wide, wide + step, top, r.reserve])].sort((a, b) => a - b);
        return {
          type: 'line',
          title: api.t('c72'),
          x: { label: api.t('c73'), format: (value) => num(value, 0) },
          y: { format: (value) => num(value, 0) },
          series: [
            { name: api.t('c74'), points: xs.map((q) => [q, demand(q)]) },
            { name: 'MCP', points: xs.map((q) => [q, r.mcp]) },
          ],
          marker: r.reserve,
        };
      });

      api.text((v) => api.t('c75', { p0: num(OFFER_CAP, 0), p1: money(v.v1), p2: money(OFFER_CAP + 2 * v.v1) })
        + api.t('c76', { p0: num(OFFER_CAP, 0), p1: num(OFFER_CAP, 0), p2: money(v.v1), p3: money(OFFER_CAP + v.v1) }));

      api.note(api.t('c77'));
    },
  });
})();
