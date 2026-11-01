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
    id: 'rezerv-kitlik',
    title: 'Rezerv kıtlığı ve LMP',
    defaults: DEFAULTS,
    compute,
    curve,

    mount(el, api) {
      const { num } = api.format;
      const money = (value) => num(value, Number.isInteger(value) ? 0 : 2);
      const mw = (value) => num(value, Number.isInteger(value) ? 0 : 1);

      api.example('Örnek: iki ünite, tek rezerv ürünü. Üniteler öğretim için seçildi; $850 ve $300 PJM Manual 11 ceza faktörleridir.');
      api.presets(PRESETS);

      api.group('Yük');
      api.slider('D', {
        label: 'Yük, D',
        unit: 'MW',
        min: 0,
        max: (v) => v.capA + v.capB,
        step: 1,
        help: 'Enerji dengesi: gA + gB = D. Üst sınır toplam kapasitedir.',
      });

      api.group('Ünite A');
      api.number('cA', { label: 'Enerji teklifi, cA', unit: '$/MWh', min: 0, max: OFFER_CAP, step: 1, help: 'Fiyatlamada sayılan üst sınır $2.000/MWh.' });
      api.number('capA', { label: 'Kapasite, PmaxA', unit: 'MW', min: 1, max: 5000, step: 1 });
      api.number('limA', { label: 'Rezerv sınırı, limA', unit: 'MW', min: 0, max: 5000, step: 1, help: 'Genellikle rampa hızından gelir.' });
      api.number('rhoA', { label: 'Rezerv teklifi, ρA', unit: '$/MW-h', min: 0, max: 1000, step: 0.5 });

      api.group('Ünite B');
      api.number('cB', { label: 'Enerji teklifi, cB', unit: '$/MWh', min: 0, max: OFFER_CAP, step: 1 });
      api.number('capB', { label: 'Kapasite, PmaxB', unit: 'MW', min: 1, max: 5000, step: 1 });
      api.number('limB', { label: 'Rezerv sınırı, limB', unit: 'MW', min: 0, max: 5000, step: 1 });
      api.number('rhoB', { label: 'Rezerv teklifi, ρB', unit: '$/MW-h', min: 0, max: 1000, step: 0.5 });

      api.group('Rezerv talep eğrisi');
      api.number('w1', { label: 'Birinci basamak genişliği, W1', unit: 'MW', min: 0, max: 5000, step: 1 });
      api.number('v1', { label: 'Birinci basamak değeri, V1', unit: '$/MW-h', min: 0, max: 10000, step: 10, help: 'PJM Step 1 penalty factor: $850.' });
      api.number('w2', { label: 'İkinci basamak genişliği, W2', unit: 'MW', min: 0, max: 5000, step: 1 });
      api.number('v2', { label: 'İkinci basamak değeri, V2', unit: '$/MW-h', min: 0, max: 10000, step: 10, help: 'PJM Step 2 penalty factor: $300.' });

      api.text((v, r) => `LMP ${money(r.lmp)} $/MWh, MCP ${money(r.mcp)} $/MW-h, tutulan rezerv ${mw(r.reserve)} MW, açık ${mw(r.shortfall)} MW.`);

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
        if (r.atCapacity) return 'İki ünite de tam kapasitede ve rezerv tutacak boşluk kalmadı. Bir sonraki MW yok, fiyatlar son karşılanan MW içindir.';
        if (r.regime === 'kitlik-1' || r.regime === 'kitlik-2') {
          const tail = u
            ? ` Sonraki MW'ı ${u.name} rezervinden çevirerek üretir, bu yüzden LMP = ${money(u.c)} + ${money(r.mcp)} − ${money(u.rho)} = ${money(r.lmp)}.`
            : ' Enerjiye çevrilecek rezerv olmadığı için kıtlık LMP\'ye geçmiyor; rezerv sınırı bağlayıcı.';
          return `Rezerv ${mw(r.shortfall)} MW açık, MCP ${money(r.mcp)} oldu.${tail}`;
        }
        if (r.regime === 'firsat') {
          return `Kıtlık yok. MCP ${money(r.mcp)}: ${u.name} rezerv tutmak için ${money(u.margin)} $/MWh enerji marjından vazgeçiyor${u.rho ? `, üstüne ${money(u.rho)} teklifi var` : ''}.`;
        }
        return `Rezerv bol. Fırsat maliyeti oluşmuyor, MCP ${money(r.mcp)} kalıyor.`;
      });

      api.text((v, r) => (r.atKink
        ? `Tam kırılma noktası: bu MW'a kadar LMP ${money(r.lmpBefore)} idi, bir sonraki MW ${money(r.lmp)}. Sonuçlar bir sonraki MW'ı gösterir.`
        : ''));

      api.table((v, r) => {
        const { A, B } = r.units;
        const row = (label, read, format) => [label, format(read(A)), format(read(B))];
        const sum = (label, read) => [label, money(read(A)), money(read(B)), money(read(A) + read(B))];
        return {
          caption: 'Üniteler, bu saat için',
          columns: ['Kalem', 'A', 'B', 'Toplam'],
          rows: [
            [...row('Enerji g, MW', (u) => u.g, mw), mw(v.D)],
            [...row('Rezerv s, MW', (u) => u.s, mw), mw(r.reserve)],
            [...row('Enerji marjı LMP − c, $/MWh', (u) => u.margin, money), ''],
            [...row('Rezerv sınırının değeri κ, $/MW-h', (u) => u.kappa, money), ''],
            sum('Enerji geliri, $', (u) => u.energyRevenue),
            sum('Rezerv geliri, $', (u) => u.reserveRevenue),
            { total: true, cells: sum('Offer üstü marj, $', (u) => u.profit) },
          ],
        };
      });

      api.table((v, r) => ({
        caption: 'Rezerv talep eğrisi',
        columns: ['Basamak', 'Genişlik, MW', 'Değer, $/MW-h', 'Karşılanan, MW', 'Açık, MW'],
        rows: [
          ['Birinci', mw(v.w1), money(v.v1), mw(r.x1), mw(r.short1)],
          ['İkinci', mw(v.w2), money(v.v2), mw(r.x2), mw(r.short2)],
        ],
      }));

      api.chart((v) => {
        const points = curve(v);
        return {
          type: 'line',
          title: 'Yüke göre LMP ve MCP, $/MWh',
          x: { label: 'Yük, MW', format: (value) => num(value, 0) },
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
          title: 'Rezerv talep eğrisi ve MCP, $/MW-h',
          x: { label: 'Rezerv, MW', format: (value) => num(value, 0) },
          y: { format: (value) => num(value, 0) },
          series: [
            { name: 'Talep eğrisi', points: xs.map((q) => [q, demand(q)]) },
            { name: 'MCP', points: xs.map((q) => [q, r.mcp]) },
          ],
          marker: r.reserve,
        };
      });

      api.text((v) => `PJM enerji bileşeni tavanı, iki rezerv eğrisi birden kısa kalırsa: ${num(OFFER_CAP, 0)} + 2 × ${money(v.v1)} = ${money(OFFER_CAP + 2 * v.v1)} $/MWh. `
        + `Burada tek eğri var: teklif ${num(OFFER_CAP, 0)} olsa bile LMP en çok ${num(OFFER_CAP, 0)} + ${money(v.v1)} = ${money(OFFER_CAP + v.v1)} olur, tavan bağlamaz.`);

      api.note('Tek bölge, tek aralık, tek rezerv ürünü. Ağ, rampa zamanı ve iç içe rezerv ürünleri yok. Kıtlık, fiyatlama çalışmasının gördüğü kıtlıktır.');
    },
  });
})();
