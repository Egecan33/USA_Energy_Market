import { selectLabLanguage } from './lab-test-language.mjs';
// Expected values come from the Python-checked examples in the research notes:
//   data/research_notes/, 11-calc-settlement-uplift.md
//     Calculation 1.1 (A1), 2.1 (B1), 3.4 (the deviation cliff), 7.1 (F, PJM column)
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import vm from 'node:vm';

function loadLab() {
  const source = readFileSync(new URL('../labs/iki-uzlastirma.js', import.meta.url), 'utf8');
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

function everyNumberFinite(value, path = 'result') {
  if (typeof value === 'number') assert.ok(Number.isFinite(value), `${path} is ${value}`);
  else if (value && typeof value === 'object') {
    for (const [key, item] of Object.entries(value)) everyNumberFinite(item, `${path}.${key}`);
  }
}

const lab = loadLab();

const flat = (key, values) => Object.fromEntries(values.map((value, i) => [`${key}${i + 1}`, value]));
const hour = (inputs) => lab.compute({ ...lab.defaults, mode: 'hour', ...inputs });
const stepped = (daMw, daLmp, rtMw, rtLmp, more) => lab.compute({
  ...lab.defaults,
  mode: 'intervals',
  daMw,
  daLmp,
  ...flat('mw', rtMw),
  ...flat('lmp', rtLmp),
  ...more,
});
// n intervals at offMw off a 100 MW schedule, the rest on it, at a flat $60.
const off = (n, offMw) => stepped(
  100,
  60,
  Array.from({ length: 12 }, (_, i) => (i < n ? 100 - offMw : 100)),
  Array(12).fill(60),
);

const A1_MW = [100, 100, 100, 90, 90, 85, 85, 90, 95, 100, 100, 100];
const A1_LMP = [48, 47, 50, 62, 70, 75, 72, 66, 58, 52, 50, 49];
const A1_CONG = [2, 2, 2, 8, 12, 14, 13, 9, 5, 3, 2, 2];
const a1 = () => stepped(100, 50, A1_MW, A1_LMP, { ...flat('cong', A1_CONG), daCong: 3, daLoss: 1, rtLoss: 1 });

test('the lab registers itself with defaults and pure compute', () => {
  assert.equal(lab.id, 'iki-uzlastirma');
  assert.equal(typeof lab.compute, 'function');
  assert.equal(typeof lab.mount, 'function');
  const before = JSON.stringify(lab.defaults);
  lab.compute(lab.defaults);
  assert.equal(JSON.stringify(lab.defaults), before, 'compute must not change its inputs');
});

test('the lab opens on the note 11 F example', () => {
  assert.equal(lab.defaults.mode, 'hour');
  const r = lab.compute(lab.defaults);
  close(r.daRevenue, 6027, 1e-9, 'day-ahead');
  close(r.net, 3884.07, 0.005, 'net');
});

test('the rate is the sum of the three PJM means', () => {
  close(lab.defaults.rate, 3.121, 1e-9, 'rate');
});

test('single-price two settlement: day-ahead, balancing and total', () => {
  const r = hour({ daMw: 100, daLmp: 50, rtMw: 94, rtLmp: 60 });
  close(r.daRevenue, 5000, 1e-9, 'daRevenue');
  close(r.deviation, -6, 1e-9, 'deviation');
  close(r.balancing, -360, 1e-9, 'balancing');
  close(r.total, 4640, 1e-9, 'total');
});

test('the identity: actual MWh at RT plus the position at the DA-RT spread', () => {
  const r = hour({ daMw: 100, daLmp: 42, rtMw: 130, rtLmp: 57 });
  close(r.total, 130 * 57 + 100 * (42 - 57), 1e-9, 'identity');
  close(r.physical, 130 * 57, 1e-9, 'physical');
  close(r.hedge, 100 * (42 - 57), 1e-9, 'hedge');
  close(r.physical + r.hedge, r.total, 1e-9, 'parts add up');
});

test('note 11, A1: generator across twelve 5-minute intervals', () => {
  const r = a1();
  close(r.daRevenue, 5000, 1e-9, 'DA credit');
  close(r.balancing, -372.92, 0.005, 'balancing total');
  close(r.total, 4627.08, 0.005, 'net revenue');
  close(r.metered, 94.583, 0.0005, 'metered MWh');
  close(r.deviation, -5.417, 0.0005, 'deviation MWh');
  close(r.rtAverage, 58.25, 1e-9, 'average RT LMP');
  close(r.intervals[5].amount, -93.75, 1e-9, 'interval 6');
  close(r.perMwh, 48.92, 0.005, 'per metered MWh');
});

test('note 11, A1: the three components sum to the same balancing total', () => {
  const r = a1();
  close(r.parts.energy.balancing, -307.5, 0.005, 'energy');
  close(r.parts.congestion.balancing, -60, 0.005, 'congestion');
  close(r.parts.loss.balancing, -5.42, 0.005, 'loss');
  close(r.parts.energy.balancing + r.parts.congestion.balancing + r.parts.loss.balancing, r.balancing, 1e-9, 'sum');
  close(r.parts.energy.dayAhead, 4600, 1e-9, 'DA energy');
  close(r.parts.congestion.dayAhead, 300, 1e-9, 'DA congestion');
  close(r.parts.loss.dayAhead, 100, 1e-9, 'DA loss');
  close(r.parts.energy.total + r.parts.congestion.total + r.parts.loss.total, r.total, 1e-9, 'all lines');
});

test('the defaults carry the A1 intervals, so the interval fields never open empty', () => {
  const r = lab.compute({ ...lab.defaults, mode: 'intervals', daLmp: 50 });
  close(r.total, 4627.08, 0.005, 'defaults hold A1');
});

test('A1 deviation runs on 5-minute absolutes, not on the net hour', () => {
  const r = a1();
  // Five intervals are past 5%. The 95 MW interval sits exactly on it and does not count.
  assert.equal(r.uplift.counted, 5);
  assert.equal(r.intervals[8].dev, 0, 'exactly 5% off is not past 5%');
  close(r.uplift.mwh, 5, 1e-9, 'assessed MWh');
  close(r.uplift.amount, 5 * 3.121, 1e-9, 'charge');
  close(r.net, r.total - 15.605, 1e-9, 'net');
});

test('note 11, 7.1, F base case: every line of the PJM column', () => {
  const r = hour({ daMw: 100, daLmp: 60.27, rtMw: 70, rtLmp: 68.31 });
  close(r.daRevenue, 6027, 0.5, 'DA');
  close(r.balancing, -2049, 0.5, 'balancing');
  close(r.uplift.amount, 94, 0.5, 'uplift');
  close(r.net, 3884, 0.5, 'net');
  close(r.deviation, -30, 1e-9, 'deviation');
  close(r.shareOfPlan, 0.3, 1e-12, 'share');
  assert.equal(r.uplift.reason, 'assessed');
});

// Note 11, Calculation 7.1 output, PJM total in USD. The note ran unrounded prices, so the
// first figure is within a dollar; the second is exact on the two-decimal prices used here.
const CASES = [
  ['short, RT above DA', 70, 68.31, 3884, 3884.07, 93.63],
  ['short, RT below DA', 70, 50.23, 4427, 4426.47, 93.63],
  ['long, RT above DA', 130, 68.31, 7983, 7982.67, 93.63],
  ['long, RT below DA', 130, 50.23, 7440, 7440.27, 93.63],
  ['short, inside both tests', 97, 68.31, 5822, 5822.07, 0],
];

for (const [name, rtMw, rtLmp, noted, exact, charge] of CASES) {
  test(`note 11, F: ${name}`, () => {
    const r = hour({ daMw: 100, daLmp: 60.27, rtMw, rtLmp });
    close(r.net, noted, 0.75, 'note figure');
    close(r.net, exact, 1e-6, 'exact');
    close(r.uplift.amount, charge, 1e-9, 'uplift');
  });
}

test('note 11, 3.4: steady 5 MW off is 5.0%, so nothing is assessed', () => {
  const r = hour({ daMw: 100, daLmp: 60, rtMw: 95, rtLmp: 60 });
  assert.equal(r.uplift.mwh, 0);
  assert.equal(r.uplift.reason, 'share');
});

test('note 11, 3.4: steady 6 MW off assesses all 6 MWh', () => {
  close(hour({ daMw: 100, daLmp: 60, rtMw: 94, rtLmp: 60 }).uplift.mwh, 6, 1e-9, 'short');
  close(hour({ daMw: 100, daLmp: 60, rtMw: 106, rtLmp: 60 }).uplift.mwh, 6, 1e-9, 'long');
});

test('note 11, 3.4: 10 MW off in 5 intervals is 4.167 MWh, under the gate', () => {
  const r = off(5, 10);
  close(r.uplift.hourly, 4.167, 0.0005, 'hourly');
  assert.equal(r.uplift.mwh, 0);
  assert.equal(r.uplift.reason, 'mwh');
});

test('note 11, 3.4: 10 MW off in 6 intervals is exactly 5.000 MWh and is assessed', () => {
  const r = off(6, 10);
  close(r.uplift.mwh, 5, 1e-9, 'exactly 5 MWh counts');
  assert.equal(r.uplift.assessed, true);
});

test('note 11, 3.4: 30 MW off all hour costs $93.63', () => {
  close(off(12, 30).uplift.amount, 93.63, 1e-9, 'charge');
  close(hour({ daMw: 100, daLmp: 60, rtMw: 70, rtLmp: 60 }).uplift.amount, 93.63, 1e-9, 'same on a flat hour');
});

test('the 5 MWh gate binds on a small plan, whatever the share', () => {
  const r = hour({ daMw: 40, daLmp: 60, rtMw: 36, rtLmp: 60 });
  assert.equal(r.uplift.amount, 0, '10% but under 5 MWh stays inside');
  assert.equal(r.uplift.reason, 'mwh');
  close(hour({ daMw: 40, daLmp: 60, rtMw: 35, rtLmp: 60 }).uplift.mwh, 5, 1e-9, 'exactly 5 MWh');
});

test('the band edge survives a decimal schedule', () => {
  // 0.05 × 123.4 = 6.17. Floating point must not push this over the share test.
  assert.equal(hour({ daMw: 123.4, daLmp: 60, rtMw: 123.4 - 6.17, rtLmp: 60 }).uplift.mwh, 0);
});

test('offsetting intervals net to zero in energy but not in the deviation test', () => {
  const r = stepped(100, 60, Array.from({ length: 12 }, (_, i) => (i < 6 ? 130 : 70)), Array(12).fill(60));
  close(r.deviation, 0, 1e-9, 'net deviation');
  close(r.balancing, 0, 1e-9, 'balancing at a flat price');
  close(r.uplift.mwh, 30, 1e-9, 'absolute values do not net');
});

test('note 11, 2.1, B1: 5-minute pay against hourly averages is the covariance', () => {
  const mw = [0, 0, 0, 0, 60, 60, 60, 0, 0, 0, 0, 0];
  const lmp = [30, 30, 30, 30, 300, 300, 300, 30, 30, 30, 30, 30];
  const r = stepped(0, 50, mw, lmp);
  close(r.balancing, 4500, 1e-9, '5-minute pay');
  close(r.hourlyBalancing, 1462.5, 1e-9, 'hourly pay');
  close(r.shape, 3037.5, 1e-9, 'lost to averaging');
});

test('A1: the shape term equals the population covariance', () => {
  const r = a1();
  const q = A1_MW.reduce((sum, value) => sum + value, 0) / 12;
  const p = A1_LMP.reduce((sum, value) => sum + value, 0) / 12;
  const cov = A1_MW.reduce((sum, value, i) => sum + (value - q) * (A1_LMP[i] - p), 0) / 12;
  close(r.shape, cov, 1e-9, 'covariance');
  assert.ok(r.shape < 0, 'output fell into the price spike');
});

test('a flat hour has no shape term', () => {
  const r = hour({ daMw: 100, daLmp: 60.27, rtMw: 70, rtLmp: 68.31 });
  assert.equal(r.shape, 0);
  assert.equal(r.stepped, false);
  assert.equal(r.parts, null);
});

test('the flat mode and twelve equal intervals agree', () => {
  const one = hour({ daMw: 100, daLmp: 60, rtMw: 70, rtLmp: 68 });
  const twelve = stepped(100, 60, Array(12).fill(70), Array(12).fill(68));
  close(twelve.net, one.net, 1e-9, 'net');
  close(twelve.uplift.mwh, one.uplift.mwh, 1e-9, 'assessed');
});

test('a plant with no day-ahead position does not divide by zero', () => {
  const r = hour({ daMw: 0, daLmp: 50, rtMw: 10, rtLmp: 40 });
  close(r.balancing, 400, 1e-9, 'balancing');
  assert.equal(r.shareOfPlan, null);
  everyNumberFinite(r);
});

test('zero output and zero sale leave nothing undefined', () => {
  const r = hour({ daMw: 0, daLmp: 50, rtMw: 0, rtLmp: 40 });
  assert.equal(r.net, 0);
  assert.equal(r.perMwh, null);
  assert.equal(r.uplift.reason, 'none');
  everyNumberFinite(r);
});

test('a tripped unit buys its whole sale back at RT', () => {
  const r = hour({ daMw: 100, daLmp: 60, rtMw: 0, rtLmp: 80 });
  close(r.total, -2000, 1e-9, 'total');
  close(r.uplift.mwh, 100, 1e-9, 'assessed');
  assert.equal(r.perMwh, null);
  everyNumberFinite(r);
});

test('a zero rate switches the charge off but not the assessment', () => {
  const r = hour({ daMw: 100, daLmp: 60, rtMw: 70, rtLmp: 60, rate: 0 });
  assert.equal(r.uplift.assessed, true);
  assert.equal(r.uplift.amount, 0);
});

test('no deviation: balancing and charge are zero, day-ahead stands', () => {
  const r = hour({ daMw: 100, daLmp: 60, rtMw: 100, rtLmp: 900 });
  assert.equal(r.balancing, 0);
  assert.equal(r.uplift.reason, 'none');
  assert.equal(r.net, 6000);
});

test('negative prices stay negative: long into them pays, short into them earns', () => {
  close(hour({ daMw: 100, daLmp: 30, rtMw: 110, rtLmp: -20 }).balancing, -200, 1e-9, 'long');
  close(hour({ daMw: 100, daLmp: 30, rtMw: 90, rtLmp: -20 }).balancing, 200, 1e-9, 'short');
});

test('values on the input caps are accepted and past them refused with a message', () => {
  close(hour({ daMw: 5000, daLmp: 10000, rtMw: 5000, rtLmp: 10000 }).net, 5e7, 1e-6, 'at the cap');
  assert.doesNotThrow(() => hour({ rtLmp: -1000 }));
  assert.throws(() => hour({ rtLmp: 10000.01 }), /Real-time LMP/);
  assert.throws(() => hour({ rtLmp: -1000.01 }), /Real-time LMP/);
  assert.throws(() => hour({ daMw: 5001 }), /Day-ahead satış/);
  assert.throws(() => hour({ rtMw: -1 }), /Real-time üretim/);
  assert.throws(() => hour({ rate: 101 }), /Sapma payı oranı/);
  assert.throws(() => hour({ rate: -0.1 }), /Sapma payı oranı/);
});

test('a non-number is refused, never carried into a result', () => {
  assert.throws(() => hour({ daLmp: Number.NaN }), /bir sayı olmalı/);
  assert.throws(() => hour({ rtMw: undefined }), /bir sayı olmalı/);
  assert.throws(() => hour({ rate: Number.POSITIVE_INFINITY }), /bir sayı olmalı/);
  assert.throws(() => hour({ rtLmp: '60' }), /bir sayı olmalı/);
});

test('an interval field is named in its message, and only checked in its mode', () => {
  assert.throws(() => lab.compute({ ...lab.defaults, mode: 'intervals', lmp4: 20000 }), /dakika 20/);
  assert.throws(() => lab.compute({ ...lab.defaults, mode: 'intervals', mw12: -5 }), /dakika 60/);
  assert.throws(() => lab.compute({ ...lab.defaults, mode: 'intervals', cong1: Number.NaN }), /dakika 5/);
  assert.doesNotThrow(() => lab.compute({ ...lab.defaults, mode: 'hour', lmp4: 20000 }));
  assert.doesNotThrow(() => lab.compute({ ...lab.defaults, mode: 'intervals', rtLmp: 20000 }));
});

test('an unknown mode is refused', () => {
  assert.throws(() => lab.compute({ ...lab.defaults, mode: 'quarter' }), /Çözünürlük/);
});

test('the excess-only line starts at the band edge, and the cliff sits above it', () => {
  const at = (daMw, rtMw) => hour({ daMw, daLmp: 60, rtMw, rtLmp: 60 }).uplift;
  close(at(100, 70).excessOnly, 25 * 3.121, 1e-9, '30 off, 5 of band');
  close(at(100, 70).amount - at(100, 70).excessOnly, 5 * 3.121, 1e-9, 'the cliff adds the band');
  assert.equal(at(100, 95).excessOnly, 0, 'inside the band');
  close(at(40, 30).excessOnly, 5 * 3.121, 1e-9, 'the 5 MWh gate sets the edge on a small plan');
  close(at(1000, 900).excessOnly, 50 * 3.121, 1e-9, 'the 5% test sets it on a large plan');
});
