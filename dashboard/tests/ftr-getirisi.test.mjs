import { selectLabLanguage } from './lab-test-language.mjs';
// Expected values come from the Python-checked examples in the research notes:
//   14-calc-ftr-virtuals-hedging.md
//     Calculation 2 (the 50 MW December 2026 position) and Calculation 8 (the funding hour)
//   18-verification-calc-b.md, C15d: only the day-ahead JOA value enters the pool.
// Cases the note does not cover are worked by hand in the comment beside them.
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import vm from 'node:vm';

function loadLab() {
  const source = readFileSync(new URL('../labs/ftr-getirisi.js', import.meta.url), 'utf8');
  let lab = null;
  vm.runInNewContext(source, {
    KB: {
      registerLab(definition) {
        lab = definition;
      },
    },
  });
  return selectLabLanguage(lab, 'tr');
}

function close(actual, expected, tolerance, label) {
  assert.ok(
    Math.abs(actual - expected) <= tolerance,
    `${label || 'value'}: got ${actual}, expected ${expected} within ${tolerance}`,
  );
}

const lab = loadLab();
const run = (changes) => lab.compute({ ...lab.defaults, ...changes });

// 72 hours at -2.40 and 280 at +8.60 keep the note's mean: (280 * 8.6 - 72 * 2.4) / 352 = 6.35.
const MIXED = { negHours: 72, spread: 8.6, negSpread: -2.4 };

test('the lab registers itself with defaults and pure compute', () => {
  assert.equal(lab.id, 'ftr-getirisi');
  assert.equal(typeof lab.compute, 'function');
  assert.equal(typeof lab.mount, 'function');
  const before = JSON.stringify(lab.defaults);
  lab.compute(lab.defaults);
  assert.equal(JSON.stringify(lab.defaults), before, 'compute must not change its inputs');
});

test('note 14, Calculation 2: the opening state is the worked example', () => {
  const r = lab.compute(lab.defaults);
  close(r.meanSpread, 6.35, 1e-9, 'mean spread');
  close(r.obligation.cost, 73920, 1e-6, 'cost');
  close(r.obligation.target, 111760, 1e-6, 'target');
  close(r.obligation.profitFull, 37840, 1e-6, 'profit at full funding');
  close(r.rho, 0.95, 1e-12, 'payout');
  close(r.obligation.profit, 32252, 1e-6, 'profit at a 95% payout');
});

test('note 14, Calculation 8: the funding hour, line by line', () => {
  const f = lab.compute(lab.defaults).funding;
  close(f.available, 28000, 1e-9, 'A');
  close(f.positive, 34000, 1e-9, 'positive targets');
  close(f.negative, -4000, 1e-9, 'negative targets');
  close(f.rho, 28000 / 34000, 1e-12, 'rho');
  close(f.rho, 0.8235, 0.00005, 'rho as printed');
  const [p, q, r] = f.holders;
  close(p.credit, 19764.71, 0.005, 'P credit');
  close(q.credit, 8235.29, 0.005, 'Q credit');
  assert.equal(r.credit, -4000, 'R is charged in full');
  close(p.deficiency, 4235.29, 0.005, 'P deficiency');
  close(q.deficiency, 1764.71, 0.005, 'Q deficiency');
  assert.equal(r.deficiency, 0);
  close(f.deficiency, 6000, 1e-9, 'total deficiency');
});

test('note 14, Calculation 8: month-end top-ups and what stays unpaid', () => {
  const f = lab.compute(lab.defaults).funding;
  close(f.pool, 4500, 1e-9, 'pool');
  close(f.holders[0].topUp, 3176.47, 0.005, 'P top-up');
  close(f.holders[1].topUp, 1323.53, 0.005, 'Q top-up');
  assert.equal(f.holders[2].topUp, 0);
  close(f.unpaid, 1500, 1e-9, 'unpaid');
  assert.equal(f.carry, 0);
});

test('a pool larger than the gap closes it and carries the rest forward', () => {
  const f = run({ excess: 9000, auctionSurplus: 1000 }).funding;
  close(f.unpaid, 0, 1e-9, 'unpaid');
  close(f.carry, 4000, 1e-9, 'carry');
  close(f.holders[0].final, 24000, 1e-9, 'P made whole');
  close(f.holders[1].final, 10000, 1e-9, 'Q made whole');
});

test('with no negative hours the option target equals the obligation target', () => {
  const r = lab.compute(lab.defaults);
  close(r.option.target, r.obligation.target, 1e-9, 'target');
  close(r.option.cost, 50 * 352 * lab.defaults.optionPrice, 1e-9, 'option cost');
});

test('negative hours: same mean, different option value', () => {
  const r = run(MIXED);
  close(r.meanSpread, 6.35, 1e-9, 'mean is unchanged');
  close(r.obligation.target, 111760, 1e-6, 'obligation nets the bad hours');
  close(r.option.target, 120400, 1e-6, 'option skips them: 50 * 280 * 8.60');
  close(r.option.target - r.obligation.target, 50 * 72 * 2.4, 1e-6, 'gap is the avoided hours');
});

test('a single mean would understate the option, which is why the hours are split', () => {
  const r = run(MIXED);
  assert.ok(r.option.target > 50 * 352 * Math.max(r.meanSpread, 0));
});

test('rho scales positive targets only: negative targets are paid in full', () => {
  const r = run({ ...MIXED, rho: 0.95 });
  // 0.95 * 120,400 - 8,640 = 105,740, then less the 73,920 cost.
  close(r.obligation.positive, 120400, 1e-6, 'positive');
  close(r.obligation.negative, -8640, 1e-6, 'negative');
  close(r.obligation.credit, 105740, 1e-6, 'credit');
  close(r.obligation.profit, 31820, 1e-6, 'profit');
  close(r.obligation.deficiency, 6020, 1e-6, 'deficiency');
  close(r.option.credit, 114380, 1e-6, 'option credit');
});

test('zero payout: a holder still pays negative targets and gets nothing back', () => {
  const r = run({ ...MIXED, rho: 0 });
  close(r.obligation.credit, -8640, 1e-6, 'credit');
  assert.equal(r.option.credit, 0);
});

test('a prevailing-flow position that only loses still pays in full at any rho', () => {
  const at = (rho) => run({ negHours: 352, spread: 0, negSpread: -3, rho }).obligation;
  close(at(1).credit, -52800, 1e-9, 'full funding: 50 * 352 * -3');
  close(at(0.2).credit, -52800, 1e-9, 'rho does not soften it');
});

test('counterflow: a negative price is received up front', () => {
  // 50 * 352 * 4.20 = 73,920 received, 50 * 352 * 3 = 52,800 paid.
  const r = run({ price: -4.2, negHours: 352, spread: 0, negSpread: -3 });
  close(r.obligation.cost, -73920, 1e-6, 'cost');
  close(r.obligation.profit, 21120, 1e-6, 'profit');
  assert.equal(r.option.target, 0, 'an option never pays below zero');
});

test('the option floor: all hours negative costs exactly the premium', () => {
  const r = run({ negHours: 352, spread: 0, negSpread: -9 });
  assert.equal(r.option.target, 0);
  close(r.option.profit, -r.option.cost, 1e-9, 'loss is the premium');
  assert.ok(r.obligation.profit < r.option.profit);
});

test('zero spread leaves the cost, and zero size leaves nothing', () => {
  const flat = run({ spread: 0 });
  assert.equal(flat.obligation.target, 0);
  close(flat.obligation.profit, -73920, 1e-6, 'cost alone');
  const empty = run({ q: 0 });
  assert.equal(empty.obligation.cost, 0);
  assert.equal(empty.obligation.target, 0);
  assert.equal(empty.obligation.profit, 0);
  assert.equal(empty.option.profit, 0);
});

test('zero price: the profit is the credit', () => {
  const r = run({ price: 0, optionPrice: 0 });
  assert.equal(r.obligation.cost, 0);
  close(r.obligation.profit, r.obligation.credit, 1e-9, 'profit');
});

test('the cap: rho stops at 1 and the extra money is reported', () => {
  const f = run({ cr: 50000 }).funding;
  assert.equal(f.rho, 1);
  close(f.surplus, 20000, 1e-9, 'A 54,000 less 34,000 of positive targets');
  assert.equal(f.deficiency, 0);
  assert.equal(f.holders[0].credit, 24000);
});

test('the boundary: a pool exactly equal to positive targets pays in full with no surplus', () => {
  const f = run({ cr: 30000 }).funding;
  assert.equal(f.rho, 1);
  assert.equal(f.surplus, 0);
  assert.equal(f.deficiency, 0);
});

test('the floor: a negative pool gives zero, never a negative ratio', () => {
  const f = run({ cr: 0, joa: -10000, targetR: 0 }).funding;
  close(f.available, -10000, 1e-9, 'A');
  assert.equal(f.rho, 0);
  close(f.deficiency, 34000, 1e-9, 'all positive targets unpaid');
});

test('no positive targets: no division by zero', () => {
  const f = run({ targetP: 0, targetQ: 0 }).funding;
  assert.equal(f.rho, 1);
  assert.equal(f.positive, 0);
  assert.equal(f.deficiency, 0);
  assert.ok(Number.isFinite(f.surplus));
});

test('day-ahead JOA adds to the pool', () => {
  const f = run({ joa: 3000 }).funding;
  close(f.available, 31000, 1e-9, 'A');
  close(f.rho, 31000 / 34000, 1e-12, 'rho');
});

test('funding mode carries the funding ratio into the position', () => {
  const r = run({ rhoMode: 'funding' });
  close(r.rho, 28000 / 34000, 1e-12, 'rho');
  close(r.obligation.credit, 111760 * (28000 / 34000), 1e-6, 'credit');
  close(run({ rhoMode: 'manual' }).rho, 0.95, 1e-12, 'manual keeps the input');
});

test('break-even spread on the positive hours', () => {
  const r = lab.compute(lab.defaults);
  close(r.obligation.breakEven, 4.2 / 0.95, 1e-9, 'obligation');
  close(r.option.breakEven, lab.defaults.optionPrice / 0.95, 1e-9, 'option');
  // Setting the spread to the break-even must give zero profit.
  close(run({ spread: r.obligation.breakEven }).obligation.profit, 0, 1e-6, 'obligation at break-even');
  const mixed = run(MIXED);
  close(run({ ...MIXED, spread: mixed.obligation.breakEven }).obligation.profit, 0, 1e-6, 'with bad hours');
  assert.equal(run({ rho: 0 }).obligation.breakEven, null);
  assert.equal(run({ negHours: 352 }).option.breakEven, null);
  assert.equal(run({ price: -4.2 }).obligation.breakEven, 0, 'a counterflow needs no spread');
});

test('an option priced under the obligation is flagged, not refused', () => {
  assert.equal(run({ optionPrice: 3 }).optionBelowObligation, true);
  assert.equal(lab.compute(lab.defaults).optionBelowObligation, false);
});

test('the curve passes through the current position at its mean spread', () => {
  for (const changes of [{}, MIXED, { ...MIXED, rho: 0.6 }, { negHours: 200, spread: 0.8, negSpread: -3 }]) {
    const r = run(changes);
    const point = r.curve.find(([x]) => x === r.meanSpread);
    assert.ok(point, 'the mean is on the curve');
    close(point[1], r.obligation.profit, 1e-6, 'obligation');
    close(point[2], r.option.profit, 1e-6, 'option');
  }
});

test('the curve keeps its shape: option floor, and a kink at zero from rho', () => {
  const r = run({ rho: 0.8 });
  r.curve.forEach(([x], i) => assert.ok(i === 0 || x > r.curve[i - 1][0], 'sorted by spread'));
  const below = r.curve.filter(([x]) => x < 0);
  for (const [, , option] of below) close(option, -r.option.cost, 1e-6, 'option floor');
  // Under zero a dollar of spread is a full dollar, above zero it is rho.
  const obligation = (x) => 50 * 352 * (x < 0 ? x : 0.8 * x) - 73920;
  for (const [x, value] of r.curve) close(value, obligation(x), 1e-6, `obligation at ${x}`);
});

test('nothing in the result is ever NaN, across corners of the input range', () => {
  const corners = [
    { hours: 1, negHours: 1, q: 0 },
    { hours: 1, negHours: 0, spread: 5000 },
    { hours: 8784, negHours: 8784, negSpread: -5000 },
    { rho: 0, cr: 0, targetP: 0, targetQ: 0, targetR: 0 },
    { price: 0, optionPrice: 0, spread: 0, negSpread: 0 },
  ];
  const walk = (value, path) => {
    if (typeof value === 'number') assert.ok(Number.isFinite(value), `${path} is ${value}`);
    else if (value && typeof value === 'object') {
      for (const [key, item] of Object.entries(value)) walk(item, `${path}.${key}`);
    }
  };
  for (const changes of corners) walk(run(changes), JSON.stringify(changes));
});

const REFUSED = [
  ['q', -1, /Pozisyon büyüklüğü/],
  ['q', 20000, /Pozisyon büyüklüğü/],
  ['hours', 0, /Saat sayısı/],
  ['hours', 9000, /Saat sayısı/],
  ['hours', 12.5, /tam sayı/],
  ['negHours', 400, /Negatif saat sayısı/],
  ['negHours', -1, /Negatif saat sayısı/],
  ['spread', -1, /Pozitif saatlerin/],
  ['negSpread', 1, /Negatif saatlerin/],
  ['price', 9000, /Obligation fiyatı/],
  ['optionPrice', -1, /Option fiyatı/],
  ['rho', 1.2, /Ödeme oranı/],
  ['rho', -0.1, /Ödeme oranı/],
  ['excess', -1, /Diğer saatlerin/],
  ['auctionSurplus', -1, /müzayede/],
  ['q', Number.NaN, /sayı olmalı/],
  ['rho', undefined, /sayı olmalı/],
  ['cr', Number.POSITIVE_INFINITY, /sayı olmalı/],
];

for (const [key, value, message] of REFUSED) {
  test(`out of range gives a message: ${key} = ${value}`, () => {
    assert.throws(() => run({ [key]: value }), message);
  });
}

test('an unknown payout mode is refused', () => {
  assert.throws(() => run({ rhoMode: 'tahmin' }), /Ödeme oranı kaynağı/);
});

test('the limit itself is accepted', () => {
  assert.doesNotThrow(() => run({ hours: 8784, negHours: 8784, rho: 1, q: 10000 }));
  assert.doesNotThrow(() => run({ hours: 1, negHours: 0, rho: 0, q: 0 }));
});

test('the first preset restores the whole opening position, size and hours included', () => {
  const changed = { ...lab.defaults, q: 120, hours: 744, negHours: 72, price: 9 };
  const restored = { ...changed, ...lab.presets[0].values };
  assert.deepEqual({ ...restored }, { ...lab.defaults });
});

test('every preset computes', () => {
  assert.ok(lab.presets.length >= 4);
  for (const preset of lab.presets) {
    const r = run(preset.values);
    assert.ok(Number.isFinite(r.obligation.profit), preset.label);
    assert.ok(Number.isFinite(r.option.profit), preset.label);
  }
});
