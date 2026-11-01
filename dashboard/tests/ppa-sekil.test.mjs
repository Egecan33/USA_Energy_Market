import { selectLabLanguage } from './lab-test-language.mjs';
// Expected values come from the Python-checked examples in the research notes:
//   14-calc-ftr-virtuals-hedging.md: Calculations 23, 24, 25 and the q5 code output
//   18-verification-calc-b.md: no correction to these
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import vm from 'node:vm';

function loadLab() {
  const source = readFileSync(new URL('../labs/ppa-sekil.js', import.meta.url), 'utf8');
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

const NOTE = {
  K: 28,
  q: [20, 70, 90, 70, 20, 0],
  hub: [32, 22, 14, 20, 48, 70],
  node: [30, 14, -6, 8, 44, 70],
};

// The note's arrays as the flat keys the lab's inputs use.
function flat({ K, q, hub, node, ...rest }) {
  const values = { K, floorOn: 'yok', floor: 0, factor: 100 };
  q.forEach((value, i) => {
    values[`q${i + 1}`] = value;
    values[`hub${i + 1}`] = hub[i];
    values[`node${i + 1}`] = node[i];
  });
  return { ...values, ...rest };
}

const noteCase = (rest) => flat({ ...NOTE, ...rest });
const withHub3 = (value) => ({ ...NOTE, hub: [32, 22, value, 20, 48, 70] });

test('the lab registers itself with defaults and pure compute', () => {
  assert.equal(lab.id, 'ppa-sekil');
  assert.equal(typeof lab.compute, 'function');
  assert.equal(typeof lab.mount, 'function');
  const before = JSON.stringify(lab.defaults);
  lab.compute(lab.defaults);
  assert.equal(JSON.stringify(lab.defaults), before, 'compute must not change its inputs');
});

test('the defaults are the note example', () => {
  const r = lab.compute(lab.defaults);
  close(r.nodeSettled.developer, 7560, 1e-9, 'node');
  close(r.hubSettled.developer, 4240, 1e-9, 'hub');
  close(r.flat.developer, 770, 1e-9, 'flat');
});

test('note 14, 23: volume and revenue at the hub and at the node', () => {
  const r = lab.compute(noteCase());
  close(r.actualMwh, 270, 1e-9, 'total MWh');
  close(r.hubRevenue, 5800, 1e-9, 'hub revenue');
  close(r.nodeRevenue, 2480, 1e-9, 'node revenue');
});

test('note 14, 23: busbar developer and offtaker', () => {
  const r = lab.compute(noteCase());
  close(r.nodeSettled.developer, 7560, 1e-9, 'developer');
  close(r.nodeSettled.perMwh, 28, 1e-9, 'per MWh');
  close(r.nodeSettled.buyer, -5080, 1e-9, 'offtaker');
});

test('note 14, 24: hub-settled as-generated VPPA', () => {
  const r = lab.compute(noteCase());
  close(r.hubSettled.cfd, -1760, 1e-9, 'CFD');
  close(r.hubSettled.buyer, -1760, 1e-9, 'buyer');
  close(r.hubSettled.developer, 4240, 1e-9, 'developer');
  close(r.hubSettled.perMwh, 15.7037, 0.00005, 'per MWh');
  close(28 + r.basis, r.hubSettled.perMwh, 1e-9, 'K plus basis');
});

test('note 14, 25: capture, capture rate, shape and basis', () => {
  const r = lab.compute(noteCase());
  close(r.hubAverage, 34.3333, 0.00005, 'ATC hub');
  close(r.capture, 21.4815, 0.00005, 'hub capture');
  close(r.nodeCapture, 9.1852, 0.00005, 'node capture');
  close(r.captureRate, 0.6257, 0.00005, 'capture rate');
  close(r.shape, -12.8519, 0.00005, 'shape');
  close(r.basis, -12.2963, 0.00005, 'basis per MWh');
  close(r.basisTotal, -3320, 1e-9, 'basis total');
});

test('note 14, 25: flat block of the same 270 MWh', () => {
  const r = lab.compute(noteCase());
  close(r.hatQ, 45, 1e-9, 'flat MW');
  close(r.flat.cfd, 1710, 1e-9, 'CFD');
  close(r.flat.buyer, 1710, 1e-9, 'buyer');
  close(r.flat.developer, 770, 1e-9, 'developer');
  close(r.flat.perMwh, 2.8519, 0.00005, 'per MWh');
});

test('output-weighted basis is worse than the simple average, as the note infers', () => {
  const r = lab.compute(noteCase());
  close(r.simpleBasis, -7.6667, 0.00005, 'simple basis');
  assert.ok(r.basis < r.simpleBasis);
});

test('the two steps down from node to flat add up', () => {
  const r = lab.compute(noteCase());
  close(r.basisStep, -3320, 1e-9, 'node to hub');
  close(r.shapeStep, -3470, 1e-9, 'hub to flat');
  close(r.nodeSettled.developer + r.basisStep + r.shapeStep, r.flat.developer, 1e-9, 'sum');
});

test('note 14, 25: output 40% low with prices unchanged', () => {
  const r = lab.compute(noteCase({ factor: 60 }));
  close(r.actualMwh, 162, 1e-9, 'MWh');
  close(r.nodeRevenue, 1488, 1e-9, 'physical revenue');
  close(r.fixed.cfd, -1760, 1e-9, 'fixed shape CFD stays');
  close(r.fixed.developer, 3248, 1e-9, 'fixed shape developer');
  close(r.fixed.perMwh, 20.0494, 0.00005, 'fixed shape per MWh');
  close(r.hubSettled.perMwh, 15.7037, 0.00005, 'as-generated per MWh');
});

test('volume does not move the shape measures, and the block stays at expected MW', () => {
  const r = lab.compute(noteCase({ factor: 60 }));
  close(r.capture, 21.4815, 0.00005, 'capture');
  close(r.captureRate, 0.6257, 0.00005, 'rate');
  close(r.hatQ, 45, 1e-9, 'flat MW');
  close(r.flat.cfd, 1710, 1e-9, 'CFD');
  close(r.flat.developer, 1488 - 1710, 1e-9, 'developer');
});

test('at full volume the fixed shape equals as-generated', () => {
  const r = lab.compute(noteCase());
  close(r.fixed.developer, r.hubSettled.developer, 1e-9, 'developer');
});

test('note 14, 24: hub at -10 in hour 3, no floor', () => {
  const r = lab.compute(flat(withHub3(-10)));
  close(r.hubSettled.cfd, -3920, 1e-9, 'CFD');
  assert.equal(r.floorBinds, false);
});

test('note 14, 24: a binding $0 floor costs the developer $900', () => {
  const open = lab.compute(flat(withHub3(-10)));
  const floored = lab.compute(flat({ ...withHub3(-10), floorOn: 'var', floor: 0 }));
  close(floored.hubSettled.cfd, -3020, 1e-9, 'CFD');
  close(open.hubSettled.developer - floored.hubSettled.developer, 900, 1e-9, 'developer loses');
  assert.equal(floored.floorBinds, true);
  close(floored.floorCost, 900, 1e-9, 'floor cost');
});

test('a floor changes the swap only, not the node settlement or the capture', () => {
  const open = lab.compute(flat(withHub3(-10)));
  const floored = lab.compute(flat({ ...withHub3(-10), floorOn: 'var', floor: 0 }));
  close(floored.nodeSettled.developer, open.nodeSettled.developer, 1e-9, 'node');
  close(floored.capture, open.capture, 1e-9, 'capture');
  close(floored.hubRevenue, open.hubRevenue, 1e-9, 'hub revenue');
});

test('a floor reaches the flat block too', () => {
  const r = lab.compute(flat({ ...withHub3(-10), floorOn: 'var', floor: 0 }));
  close(r.flat.cfd, 45 * (192 - 168), 1e-9, 'CFD on the floored hub');
});

test('a floor below every hub price does not bind', () => {
  const r = lab.compute(noteCase({ floorOn: 'var', floor: 0 }));
  close(r.hubSettled.cfd, -1760, 1e-9, 'CFD');
  assert.equal(r.floorBinds, false);
  assert.equal(r.floorCost, 0);
});

test('a switched-off floor is ignored, even when out of range', () => {
  const r = lab.compute(noteCase({ floorOn: 'yok', floor: 5000 }));
  close(r.hubSettled.cfd, -1760, 1e-9, 'CFD');
});

test('no basis: hub and node equal, node and hub settlement pay the same', () => {
  const r = lab.compute(flat({ ...NOTE, node: NOTE.hub }));
  close(r.basisTotal, 0, 1e-9, 'basis');
  close(r.hubSettled.developer, r.nodeSettled.developer, 1e-9, 'equal');
  close(r.flat.developer, 4090, 1e-9, 'flat');
});

test('a flat profile with a flat price has no shape', () => {
  const r = lab.compute(flat({
    K: 28, q: [50, 50, 50, 50, 50, 50], hub: [30, 30, 30, 30, 30, 30], node: [30, 30, 30, 30, 30, 30],
  }));
  close(r.shape, 0, 1e-9, 'shape');
  close(r.captureRate, 1, 1e-9, 'rate');
  close(r.flat.developer, r.hubSettled.developer, 1e-9, 'flat equals as-generated');
});

test('zero output: every per-MWh figure is empty, none is NaN', () => {
  const r = lab.compute(flat({ ...NOTE, q: [0, 0, 0, 0, 0, 0] }));
  assert.equal(r.actualMwh, 0);
  assert.equal(r.capture, null);
  assert.equal(r.nodeCapture, null);
  assert.equal(r.captureRate, null);
  assert.equal(r.shape, null);
  assert.equal(r.basis, null);
  assert.equal(r.nodeSettled.perMwh, null);
  assert.equal(r.flat.perMwh, null);
  close(r.flat.cfd, 0, 1e-9, 'no block to settle');
  close(r.flat.developer, 0, 1e-9, 'no result');
});

test('volume at zero: the block is still owed, as-generated owes nothing', () => {
  const r = lab.compute(noteCase({ factor: 0 }));
  close(r.flat.developer, -1710, 1e-9, 'flat');
  close(r.fixed.developer, 1760, 1e-9, 'fixed shape');
  close(r.hubSettled.developer, 0, 1e-9, 'hub');
  close(r.nodeSettled.developer, 0, 1e-9, 'node');
  assert.equal(r.flat.perMwh, null);
  close(r.capture, 21.4815, 0.00005, 'capture still reads the profile');
});

test('zero average hub price: the capture rate is undefined, not infinite', () => {
  const r = lab.compute(flat({ ...NOTE, hub: [0, 0, 0, 0, 0, 0] }));
  assert.equal(r.captureRate, null);
  close(r.capture, 0, 1e-9, 'capture');
});

test('negative average hub price: the capture rate stays undefined', () => {
  const r = lab.compute(flat({ ...NOTE, hub: [-5, -5, -5, -5, -5, -5] }));
  assert.equal(r.captureRate, null);
});

test('K at zero: the buyer pays nothing fixed', () => {
  const r = lab.compute(noteCase({ K: 0 }));
  close(r.nodeSettled.developer, 0, 1e-9, 'node');
  close(r.hubSettled.cfd, 5800, 1e-9, 'CFD');
  close(r.hubSettled.developer, 2480 - 5800, 1e-9, 'hub');
});

test('note 14, 24: the $9,000 hub and $1,000 node spike lands on the hub-settled seller', () => {
  const zero = [0, 0, 0, 0, 0, 0];
  const r = lab.compute(flat({
    K: 28, q: [100, 0, 0, 0, 0, 0], hub: [9000, ...zero.slice(1)], node: [1000, ...zero.slice(1)],
  }));
  close(r.hubSettled.cfd, 897200, 1e-6, 'developer pays on the swap');
  close(r.hubSettled.developer, -797200, 1e-6, 'developer');
  close(r.hubSettled.developer, 100 * 28 + r.basisTotal, 1e-6, 'K plus basis');
  close(r.nodeSettled.developer, 2800, 1e-9, 'node-settled keeps K');
});

test('hub at the $10,000 input cap still settles exactly', () => {
  const r = lab.compute(noteCase({ hub6: 10000, node6: 10000 }));
  close(r.hubAverage, (136 + 10000) / 6, 1e-9, 'ATC');
  close(r.hubSettled.cfd, -1760, 1e-9, 'no output in hour 6, so as-generated is untouched');
  close(r.flat.cfd, 45 * (10136 - 168), 1e-6, 'the block owes the spike');
  close(r.flat.developer, 2480 - 448560, 1e-6, 'developer');
});

test('a floor at the $300 input cap replaces every hub price in the swap', () => {
  const r = lab.compute(noteCase({ floorOn: 'var', floor: 300 }));
  assert.equal(r.floorHours, 6);
  close(r.hubSettled.cfd, 270 * (300 - 28), 1e-9, 'CFD');
  close(r.flat.cfd, 45 * 6 * (300 - 28), 1e-9, 'block CFD');
  close(r.floorCost, 270 * 300 - 5800, 1e-9, 'floor cost');
});

test('inputs at their limits are accepted', () => {
  for (const change of [
    { K: 0 }, { K: 300 }, { factor: 0 }, { factor: 150 },
    { q1: 0 }, { q1: 1000 }, { hub1: -1000 }, { hub1: 10000 }, { node6: -1000 }, { node6: 10000 },
    { floorOn: 'var', floor: -200 }, { floorOn: 'var', floor: 300 },
  ]) {
    assert.doesNotThrow(() => lab.compute(noteCase(change)), JSON.stringify(change));
  }
});

const BAD = [
  [{ K: -1 }, /Sözleşme fiyatı K/],
  [{ K: 301 }, /Sözleşme fiyatı K/],
  [{ factor: -1 }, /Gerçekleşen üretim/],
  [{ factor: 151 }, /Gerçekleşen üretim/],
  [{ q3: -1 }, /Saat 3 üretimi/],
  [{ q3: 1001 }, /Saat 3 üretimi/],
  [{ hub2: -1001 }, /Saat 2 hub fiyatı/],
  [{ hub2: 10001 }, /Saat 2 hub fiyatı/],
  [{ node5: -1001 }, /Saat 5 düğüm fiyatı/],
  [{ node5: 10001 }, /Saat 5 düğüm fiyatı/],
  [{ floorOn: 'var', floor: -201 }, /Taban/],
  [{ floorOn: 'var', floor: 301 }, /Taban/],
  [{ K: Number.NaN }, /sayı olmalı/],
  [{ q1: Number.POSITIVE_INFINITY }, /sayı olmalı/],
  [{ hub1: undefined }, /sayı olmalı/],
];

for (const [change, message] of BAD) {
  test(`out of range gives a clear message: ${JSON.stringify(change)}`, () => {
    assert.throws(() => lab.compute(noteCase(change)), message);
  });
}

// Runs every output the lab declares, so a null or a NaN cannot reach the screen.
function outputsOf(values) {
  const fixed = (value, decimals) => {
    assert.equal(typeof value, 'number', 'a formatter got a non-number');
    return value.toFixed(decimals === undefined ? 0 : decimals);
  };
  const seen = [];
  const declared = { formula: [], table: [], chart: [], text: [] };
  const api = {
    values,
    format: { num: fixed, money: (value) => fixed(value, 0), int: (value) => fixed(value, 0) },
    example: (text) => seen.push(text),
    presets: (list) => { declared.presets = list; },
    group: (text) => seen.push(text),
    number: (key, options) => { seen.push(options.label, options.unit); assert.ok(options.unit, key); },
    slider: (key, options) => { seen.push(options.label, options.unit); assert.ok(options.unit, key); },
    choice: (key, options) => seen.push(options.label),
    formula: (fn) => declared.formula.push(fn),
    table: (fn) => declared.table.push(fn),
    chart: (fn) => declared.chart.push(fn),
    text: (fn) => declared.text.push(fn),
    note: (text) => seen.push(text),
  };
  lab.mount(null, api);
  const r = lab.compute(values);
  for (const fn of declared.formula) seen.push(fn(values, r, (value, decimals) => fixed(value, decimals === undefined ? 2 : decimals)));
  for (const fn of declared.text) seen.push(fn(values, r));
  for (const fn of declared.table) seen.push(fn(values, r));
  for (const fn of declared.chart) seen.push(fn(values, r));
  return { seen, presets: declared.presets, charts: declared.chart.map((fn) => fn(values, r)) };
}

const clean = (seen) => {
  const text = JSON.stringify(seen);
  assert.ok(!/NaN|Infinity|undefined|null/.test(text), `bad value on screen: ${text.slice(0, 400)}`);
};

test('every preset is a full, valid state and draws cleanly', () => {
  const { presets } = outputsOf(noteCase());
  assert.ok(presets.length >= 4);
  for (const preset of presets) {
    assert.deepEqual(Object.keys(preset.values).sort(), Object.keys(lab.defaults).sort(), preset.label);
    clean(outputsOf(JSON.parse(JSON.stringify(preset.values))).seen);
  }
});

test('edge states draw cleanly on every output', () => {
  clean(outputsOf(noteCase()).seen);
  clean(outputsOf(noteCase({ factor: 0 })).seen);
  clean(outputsOf(flat({ ...NOTE, q: [0, 0, 0, 0, 0, 0] })).seen);
  clean(outputsOf(flat({ ...NOTE, hub: [0, 0, 0, 0, 0, 0] })).seen);
  clean(outputsOf(flat({ ...NOTE, hub: [-5, -5, -5, -5, -5, -5], floorOn: 'var', floor: 0 })).seen);
});

test('the volume chart has three series ending in the payoff lines', () => {
  const { charts } = outputsOf(noteCase({ factor: 60 }));
  const volume = charts[charts.length - 1];
  assert.equal(volume.series.length, 3, 'the chart palette has three colours');
  const xs = volume.series[0].points.map((point) => point[0]);
  assert.ok(xs.includes(60), 'the marker sits on a plotted point');
  assert.equal(JSON.stringify(xs), JSON.stringify([...xs].sort((a, b) => a - b)));
  const at = (series, x) => volume.series[series].points.find((point) => point[0] === x)[1];
  close(at(0, 0), 0, 1e-9, 'node at zero');
  close(at(2, 0), -1710, 1e-9, 'flat at zero');
  close(at(2, 100), 770, 1e-9, 'flat at full');
  close(at(1, 60), 2544, 1e-9, 'hub at 60%');
});

test('every hour appears in the price chart', () => {
  const { charts } = outputsOf(noteCase());
  const prices = charts[0];
  assert.equal(prices.series.length, 3);
  assert.equal(prices.series[0].points.length, 6);
  assert.equal(prices.series[2].points[5][1], 28, 'K is the flat line');
});
