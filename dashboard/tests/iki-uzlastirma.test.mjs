// Expected values come from the Python-checked examples in the research notes:
//   data/research_notes/EPTR benzeri ABD veri sistemleri/11-calc-settlement-uplift.md
//     Calculation 1.1 (example A1) and Calculation 7.1 (example F)
//   data/research_notes/EPTR benzeri ABD veri sistemleri/00-baseline-eptr2.md
//     the eq. (17) branch table, from eptr2 1.4.0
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
  return lab;
}

function close(actual, expected, tolerance, label) {
  assert.ok(
    Math.abs(actual - expected) <= tolerance,
    `${label || 'value'}: got ${actual}, expected ${expected} within ${tolerance}`,
  );
}

const lab = loadLab();
const FX = 3633.99 / 73.01;

test('the lab registers itself with defaults and pure compute', () => {
  assert.equal(lab.id, 'iki-uzlastirma');
  assert.equal(typeof lab.compute, 'function');
  assert.equal(typeof lab.mount, 'function');
  const before = JSON.stringify(lab.defaults);
  lab.compute(lab.defaults);
  assert.equal(JSON.stringify(lab.defaults), before, 'compute must not change its inputs');
});

test('single-price two settlement: day-ahead, balancing and total', () => {
  const r = lab.compute({ daMw: 100, daLmp: 50, rtMw: 94, rtLmp: 60 });
  close(r.daRevenue, 5000, 1e-9, 'daRevenue');
  close(r.deviation, -6, 1e-9, 'deviation');
  close(r.balancing, -360, 1e-9, 'balancing');
  close(r.total, 4640, 1e-9, 'total');
});

test('the identity: actual MWh at RT plus the position at the DA-RT spread', () => {
  const r = lab.compute({ daMw: 100, daLmp: 42, rtMw: 130, rtLmp: 57 });
  close(r.total, 130 * 57 + 100 * (42 - 57), 1e-9, 'identity');
});

test('note 11, A1: generator across twelve 5-minute intervals', () => {
  const rtLmp = [48, 47, 50, 62, 70, 75, 72, 66, 58, 52, 50, 49];
  const rtMw = [100, 100, 100, 90, 90, 85, 85, 90, 95, 100, 100, 100];
  const r = lab.compute({ daMw: 100, daLmp: 50, rtMw, rtLmp });
  close(r.daRevenue, 5000, 1e-9, 'DA credit');
  close(r.balancing, -372.92, 0.005, 'balancing total');
  close(r.total, 4627.08, 0.005, 'net revenue');
  close(r.metered, 94.583, 0.0005, 'metered MWh');
  close(r.deviation, -5.417, 0.0005, 'deviation MWh');
  close(r.rtAverage, 58.25, 1e-9, 'average RT LMP');
  close(r.intervals[5], -93.75, 1e-9, 'interval 6');
});

test('interval arrays must have the same length', () => {
  assert.throws(() => lab.compute({ daMw: 1, daLmp: 1, rtMw: [1, 2], rtLmp: [1] }));
});

// Note 11, Calculation 7.1, table "All cases".
// [name, plan, actual, PTF, SMF, Turkey net, PJM net in TL, gap, gap per deviated MWh]
const CASES = [
  ['short, system short', 100, 70, 3000, 3400, 187630, 193340, -5710, -190.3],
  ['short, system long', 100, 70, 3000, 2500, 203550, 220340, -16790, -559.7],
  ['long, system short', 100, 130, 3000, 3400, 383050, 397340, -14290, -476.3],
  ['long, system long', 100, 130, 3000, 2500, 366750, 370340, -3590, -119.7],
  ['short, within tolerance', 100, 97, 3000, 3400, 289188, 289800, -612, -204.0],
];

for (const [name, plan, actual, ptf, smf, trNet, usNet, gap, perMwh] of CASES) {
  test(`note 11, F: ${name}`, () => {
    const r = lab.compute({ daMw: plan, daLmp: ptf / FX, rtMw: actual, rtLmp: smf / FX });
    close(r.tr.ptf, ptf, 1e-6, 'PTF');
    close(r.tr.smf, smf, 1e-6, 'SMF');
    close(r.tr.total, trNet, 0.5, 'Turkey net');
    close(r.usNetTl, usNet, 0.5, 'PJM net TL');
    close(r.gapTl, gap, 0.5, 'gap');
    close(r.gapPerMwh, perMwh, 0.05, 'gap per MWh');
  });
}

test('note 11, F base case: every line of the worked table', () => {
  const r = lab.compute({ daMw: 100, daLmp: 3000 / FX, rtMw: 70, rtLmp: 3400 / FX });
  close(r.tr.gop, 300000, 1e-6, 'GÖP sale');
  close(r.tr.price, 3604, 1e-6, 'deviation price');
  close(r.tr.imbalance, -108120, 1e-6, 'EDT');
  close(r.tr.kupstMwh, 25, 1e-9, 'past tolerance');
  close(r.tr.kupst, 4250, 1e-6, 'KÜPST');
  close(r.daRevenue, 6027, 0.5, 'PJM DA');
  close(r.balancing, -2049, 0.5, 'PJM balancing');
  close(r.uplift.amount, 94, 0.5, 'PJM uplift');
  close(r.net, 3884, 0.5, 'PJM net');
});

test('uplift cliff: assessed past 5% and at least 5 MWh, in both directions', () => {
  const at = (rtMw) => lab.compute({ daMw: 100, daLmp: 60, rtMw, rtLmp: 60 }).uplift;
  assert.equal(at(95).amount, 0, 'exactly 5% stays inside');
  close(at(94).amount, 6 * 3.121, 1e-9, 'short past both tests');
  close(at(106).amount, 6 * 3.121, 1e-9, 'long past both tests');
  const small = lab.compute({ daMw: 40, daLmp: 60, rtMw: 36, rtLmp: 60 });
  assert.equal(small.uplift.amount, 0, '10% but under 5 MWh stays inside');
});

test('a plant with no day-ahead position does not divide by zero', () => {
  const r = lab.compute({ daMw: 0, daLmp: 50, rtMw: 10, rtLmp: 40 });
  close(r.balancing, 400, 1e-9, 'balancing');
  assert.ok(Number.isFinite(r.gapTl));
  assert.ok(Number.isFinite(r.tr.total));
});

test('no deviation: no gap per MWh and no imbalance', () => {
  const r = lab.compute({ daMw: 100, daLmp: 60, rtMw: 100, rtLmp: 60 });
  assert.equal(r.gapPerMwh, 0);
  assert.equal(r.tr.imbalance, 0);
  assert.equal(r.tr.kupst, 0);
});

// Baseline, "Every branch": PTF, SMF, optional tie label, positive price, negative price.
const BRANCHES = [
  ['deficit', 3000, 3400, undefined, 2910.0, 3604.0],
  ['surplus', 3000, 2500, undefined, 2350.0, 3090.0],
  ['tie, balanced', 3000, 3000, undefined, 2910.0, 3090.0],
  ['tie, deficit label', 3000, 3000, 'deficit', 2910.0, 3180.0],
  ['tie, surplus label', 3000, 3000, 'surplus', 2820.0, 3090.0],
  ['SMF at ceiling', 4000, 4500, undefined, 3880.0, 5008.5],
  ['below V, surplus', 80, 50, undefined, -106.0, 103.0],
  ['just above V, first 26_02 day', 120, 130, undefined, 116.4, 137.8],
];

for (const [name, ptf, smf, direction, pos, neg] of BRANCHES) {
  test(`baseline eq. (17): ${name}`, () => {
    const r = lab.compute({ daMw: 100, daLmp: ptf, rtMw: 100, rtLmp: smf, fx: 1, direction });
    close(r.tr.pos, pos, 1e-6, 'positive imbalance price');
    close(r.tr.neg, neg, 1e-6, 'negative imbalance price');
  });
}

test('a stated direction never overrides the prices, as in eptr2', () => {
  const r = lab.compute({ daMw: 100, daLmp: 3000, rtMw: 100, rtLmp: 3400, fx: 1, direction: 'surplus' });
  assert.equal(r.tr.direction, 'deficit');
});

test('Turkish prices stay inside the floor and the ceiling', () => {
  const negative = lab.compute({ daMw: 100, daLmp: 30, rtMw: 100, rtLmp: -20, fx: 1 });
  assert.equal(negative.tr.smf, 0);
  assert.equal(negative.tr.clamped, true);
  const high = lab.compute({ daMw: 100, daLmp: 30, rtMw: 100, rtLmp: 9000, fx: 1 });
  assert.equal(high.tr.smf, 4500);
  assert.equal(high.tr.clamped, true);
  assert.equal(lab.compute({ daMw: 100, daLmp: 30, rtMw: 100, rtLmp: 40, fx: 1 }).tr.clamped, false);
});

test('the US side keeps negative prices and pays no wedge', () => {
  const r = lab.compute({ daMw: 100, daLmp: 30, rtMw: 110, rtLmp: -20, fx: 1 });
  close(r.balancing, -200, 1e-9, 'long into a negative price pays');
});
