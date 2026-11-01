import { selectLabLanguage } from './lab-test-language.mjs';
// Expected values come from the Python-checked examples in the research notes:
//   10-calc-clearing-lmp.md, Calculation 13, example E08 (HiGHS, re-run in 17-verification-calc-a.md)
//   12-calc-reserves-scarcity-as.md, Calculation 3.1, the identity and MISO example E2
// Hand cases are marked as such in their test name.
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import vm from 'node:vm';

function loadLab() {
  const source = readFileSync(new URL('../labs/rezerv-kitlik.js', import.meta.url), 'utf8');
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
const base = lab.defaults;
const run = (changes) => lab.compute({ ...base, ...changes });

test('the lab registers itself with defaults and pure compute', () => {
  assert.equal(lab.id, 'rezerv-kitlik');
  assert.equal(typeof lab.compute, 'function');
  assert.equal(typeof lab.mount, 'function');
  const before = JSON.stringify(base);
  lab.compute(base);
  assert.equal(JSON.stringify(base), before, 'compute must not change its inputs');
});

test('the defaults are the E08 inputs', () => {
  assert.deepEqual(
    { ...base },
    {
      D: 150,
      cA: 20, capA: 100, limA: 30, rhoA: 0,
      cB: 50, capB: 100, limB: 20, rhoB: 0,
      w1: 25, v1: 850,
      w2: 10, v2: 300,
    },
  );
});

for (const row of [
  { D: 150, gA: 85, gB: 65, sA: 15, sB: 20, reserve: 35, lmp: 50, mcp: 30 },
  { D: 170, gA: 90, gB: 80, sA: 10, sB: 20, reserve: 30, lmp: 320, mcp: 300 },
  { D: 178, gA: 98, gB: 80, sA: 2, sB: 20, reserve: 22, lmp: 870, mcp: 850 },
]) {
  test(`note 10, E08 at load ${row.D}`, () => {
    const r = run({ D: row.D });
    for (const key of ['gA', 'gB', 'sA', 'sB', 'reserve', 'lmp', 'mcp']) {
      close(r[key], row[key], 1e-9, key);
    }
  });
}

test('E08: the identity and the reading of each case', () => {
  const at150 = run({ D: 150 });
  assert.equal(at150.regime, 'firsat');
  assert.equal(at150.anchor, 'A');
  close(at150.mcp, 0 + (at150.lmp - 20), 1e-9, 'MCP = rho + (LMP - c) on A');
  close(at150.units.B.kappa, 30, 1e-9, 'B sits at its reserve limit');
  assert.equal(at150.shortfall, 0);

  const at170 = run({ D: 170 });
  assert.equal(at170.regime, 'kitlik-2');
  close(at170.short2, 5, 1e-9, 'second step short');
  close(at170.lmp, 20 + 300 - 0, 1e-9, 'LMP = c + V - rho');

  const at178 = run({ D: 178 });
  assert.equal(at178.regime, 'kitlik-1');
  close(at178.short1, 3, 1e-9, 'first step short');
  close(at178.short2, 10, 1e-9, 'second step fully short');
  close(at178.lmp, 20 + 850 - 0, 1e-9, 'LMP = c + V - rho');
});

test('note 12, MISO E2 in one product: $1,100 shortage gives $1,117', () => {
  const r = lab.compute({
    D: 1475,
    cA: 20, capA: 800, limA: 150, rhoA: 3,
    cB: 25, capB: 800, limB: 150, rhoB: 9,
    w1: 150, v1: 1100,
    w2: 0, v2: 0,
  });
  close(r.gA, 675, 1e-9, 'G1 energy');
  close(r.gB, 800, 1e-9, 'G2 energy');
  close(r.reserve, 125, 1e-9, 'reserve on G1');
  close(r.short1, 25, 1e-9, 'shortage');
  close(r.lmp, 1117, 1e-9, 'LMP');
  close(r.mcp, 1100, 1e-9, 'MCP');
});

test('a reserve offer adds to MCP: rho + (LMP - c), by hand', () => {
  const r = run({ rhoA: 5 });
  close(r.lmp, 50, 1e-9, 'LMP');
  close(r.mcp, 35, 1e-9, 'MCP');
});

test('kinks: the price shown is that of the next MW, by hand', () => {
  const below = run({ D: 164.99 });
  close(below.lmp, 50, 1e-9, 'just under, LMP');
  close(below.mcp, 30, 1e-9, 'just under, MCP');
  assert.equal(below.atKink, false);

  const at = run({ D: 165 });
  assert.equal(at.atKink, true);
  close(at.lmpBefore, 50, 1e-9, 'the MW served last');
  close(at.lmp, 320, 1e-9, 'the next MW, LMP');
  close(at.mcp, 300, 1e-9, 'the next MW, MCP');
  close(at.reserve, 35, 1e-9, 'reserve still full at the kink');
  close(at.shortfall, 0, 1e-9, 'no shortage yet');

  const firstStep = run({ D: 175 });
  close(firstStep.lmp, 870, 1e-9, 'the second kink');
  close(firstStep.mcp, 850, 1e-9, 'the second kink, MCP');
  close(firstStep.reserve, 25, 1e-9, 'first step exactly met');
});

test('zero: no load', () => {
  const r = run({ D: 0 });
  close(r.gA + r.gB, 0, 1e-9, 'no energy');
  close(r.lmp, 20, 1e-9, 'the next MW comes from A');
  close(r.mcp, 0, 1e-9, 'reserve is free');
  close(r.reserve, 35, 1e-9, 'reserve is still met');
  assert.equal(r.lmpBefore, null);
  assert.equal(r.regime, 'bol');
});

test('zero: no reserve demand leaves plain merit order', () => {
  const none = { w1: 0, w2: 0, v1: 0, v2: 0 };
  const low = run({ ...none, D: 50 });
  close(low.lmp, 20, 1e-9, 'A marginal');
  close(low.mcp, 0, 1e-9, 'no reserve price');
  close(low.reserve, 0, 1e-9, 'no reserve');
  const high = run({ ...none, D: 150 });
  close(high.lmp, 50, 1e-9, 'B marginal');
  close(high.gA, 100, 1e-9, 'A runs flat out');
});

test('zero: curve values of zero give no scarcity', () => {
  const r = run({ v1: 0, v2: 0, D: 180 });
  close(r.reserve, 20, 1e-9, 'the spare headroom, worth nothing');
  close(r.lmp, 50, 1e-9, 'merit order');
  close(r.mcp, 0, 1e-9, 'no reserve price');
});

test('binding limit: full capacity, both units', () => {
  const r = run({ D: 200 });
  assert.equal(r.atCapacity, true);
  assert.equal(r.atKink, false);
  close(r.reserve, 0, 1e-9, 'no headroom');
  close(r.shortfall, 35, 1e-9, 'whole curve short');
  close(r.lmp, 50 + 850, 1e-9, 'the last MW served: B plus the first step');
  close(r.mcp, 850, 1e-9, 'first step');
});

test('binding limit: a reserve limit short of the curve leaves LMP alone, by hand', () => {
  const r = run({ limA: 0 });
  close(r.reserve, 20, 1e-9, 'only B can hold reserve');
  close(r.short1, 5, 1e-9, 'first step short');
  close(r.mcp, 850, 1e-9, 'MCP on the step');
  close(r.lmp, 50, 1e-9, 'no reserve is converted, so LMP stays');
  close(r.units.B.kappa, 850, 1e-9, 'the whole value sits on the limit');
  assert.equal(r.anchor, null);
});

test('binding limit: reserve limits add up to the curve exactly, by hand', () => {
  const r = run({ limA: 15, limB: 20, D: 100 });
  close(r.reserve, 35, 1e-9, 'reserve met');
  close(r.lmp, 50, 1e-9, 'LMP');
  close(r.mcp, 30, 1e-9, 'the lowest price that holds it there');
});

test('binding limit: a cheap second step is given up, by hand', () => {
  const r = run({ v2: 20 });
  close(r.reserve, 25, 1e-9, 'worth 20, costs 30');
  close(r.short2, 10, 1e-9, 'second step unserved');
  close(r.lmp, 50, 1e-9, 'LMP');
  close(r.mcp, 30, 1e-9, 'MCP between the steps');
});

test('the cheap unit may be either one', () => {
  const r = run({ cA: 50, limA: 20, cB: 20, limB: 30 });
  close(r.gB, 85, 1e-9, 'B is now the cheap unit');
  close(r.gA, 65, 1e-9, 'A is now the expensive unit');
  close(r.lmp, 50, 1e-9, 'LMP');
  close(r.mcp, 30, 1e-9, 'MCP');
  assert.equal(r.anchor, 'B');
});

test('cap: an energy offer at $2,000 stays under the PJM ceiling', () => {
  const r = run({ cA: 2000, cB: 2000, D: 178 });
  close(r.ceiling, 2000 + 2 * 850, 1e-9, 'note 10 ceiling');
  close(r.ceiling, 3700, 1e-9, 'note 10 ceiling');
  close(r.lmp, 2850, 1e-9, 'c + V');
  assert.ok(r.lmp <= r.ceiling);
  assert.throws(() => run({ cA: 2000.5 }), /2\.000/);
});

test('settlement: load pays what units receive', () => {
  const r = run({ D: 170 });
  close(r.loadPays, 170 * 320 + 30 * 300, 1e-9, 'load bill');
  close(r.units.A.energyRevenue + r.units.B.energyRevenue + r.units.A.reserveRevenue + r.units.B.reserveRevenue, r.loadPays, 1e-9, 'money balance');
  close(r.units.A.profit, 90 * 300 + 10 * 300, 1e-9, 'A margin');
});

test('primal and dual agree across the load range', () => {
  for (let D = 0; D <= 200; D += 1) {
    const r = run({ D });
    close(r.objective, r.dualObjective, 1e-6, `objective at ${D}`);
    close(r.gA + r.gB, D, 1e-9, `energy balance at ${D}`);
    close(r.sA + r.sB, r.x1 + r.x2, 1e-9, `reserve balance at ${D}`);
    assert.ok(r.gA + r.sA <= base.capA + 1e-9, `capacity A at ${D}`);
    assert.ok(r.gB + r.sB <= base.capB + 1e-9, `capacity B at ${D}`);
  }
});

test('the curve is a staircase with vertical steps at the kinks', () => {
  const points = lab.curve(base);
  points.forEach((p) => {
    assert.ok(Number.isFinite(p.lmp) && Number.isFinite(p.mcp));
  });
  for (let i = 1; i < points.length; i += 1) {
    assert.ok(points[i].D >= points[i - 1].D, 'load ascends');
    assert.ok(points[i].lmp >= points[i - 1].lmp - 1e-9, 'LMP never falls as load rises');
  }
  const levels = [...new Set(points.map((p) => p.lmp))].sort((a, b) => a - b);
  assert.deepEqual(levels, [20, 50, 320, 870, 900]);
  const jump = points.findIndex((p, i) => i > 0 && p.lmp === 320 && points[i - 1].lmp === 50);
  close(points[jump].D - points[jump - 1].D, 0, 1e-5, 'the $320 step is vertical');
  close(points[jump].D, 165, 1e-5, 'at load 165');
});

test('out of range input gives a clear message, never NaN', () => {
  assert.throws(() => run({ D: Number.NaN }), /Yük bir sayı olmalı/);
  assert.throws(() => run({ D: 'çok' }), /Yük bir sayı olmalı/);
  assert.throws(() => run({ D: -1 }), /Yük 0 ile 10\.000 MW arasında olmalı/);
  assert.throws(() => run({ D: 201 }), /toplam kapasiteyi \(200 MW\) aşıyor/);
  assert.throws(() => run({ capA: 0 }), /A kapasitesi/);
  assert.throws(() => run({ rhoB: -1 }), /B rezerv teklifi/);
  assert.throws(() => run({ v2: 900 }), /azalan olmalı/);
  assert.throws(() => run({ w2: Number.POSITIVE_INFINITY }), /İkinci basamak genişliği/);
});
