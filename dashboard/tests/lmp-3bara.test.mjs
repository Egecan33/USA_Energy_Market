import { selectLabLanguage } from './lab-test-language.mjs';
// Expected values come from the Python-checked examples in research note
// 10-calc-clearing-lmp.md: Calculation 3 (E02) and Calculation 18 (E11, route 2).
// 17-verification-calc-a.md re-ran both and confirmed them.
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import vm from 'node:vm';

function loadLab() {
  const source = readFileSync(new URL('../labs/lmp-3bara.js', import.meta.url), 'utf8');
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

function closeAll(actual, expected, tolerance, label) {
  assert.equal(actual.length, expected.length, `${label}: length`);
  actual.forEach((value, i) => close(value, expected[i], tolerance, `${label}[${i}]`));
}

const lab = loadLab();
const TOL = 1e-6;

// Note 10, Calculation 3. Bus 3 has no unit, so its offer must not matter.
const EX1 = {
  c1: 20, cap1: 500, d1: 0,
  c2: 40, cap2: 300, d2: 100,
  c3: 80, cap3: 0, d3: 300,
  limit: 200,
};

// Note 10, Calculation 18, route 2.
const EX2 = {
  c1: 5, cap1: 100, d1: 0,
  c2: 15, cap2: 500, d2: 0,
  c3: 40, cap3: 500, d3: 400,
  limit: 100,
};

test('the lab registers itself and compute leaves its inputs alone', () => {
  assert.equal(lab.id, 'lmp-3bara');
  assert.equal(typeof lab.compute, 'function');
  assert.equal(typeof lab.mount, 'function');
  const before = JSON.stringify(lab.defaults);
  lab.compute(lab.defaults);
  assert.equal(JSON.stringify(lab.defaults), before, 'compute must not change its inputs');
});

test('the lab opens on the note 10 example', () => {
  assert.deepEqual(JSON.parse(JSON.stringify(lab.defaults)), EX1);
});

test('note 10, E02: dispatch, flows, shadow price and LMP', () => {
  const r = lab.compute(EX1);
  assert.equal(r.ok, true);
  closeAll(r.g, [300, 100, 0], TOL, 'g');
  close(r.flows.f12, 100, TOL, 'F12');
  close(r.flows.f13, 200, TOL, 'F13');
  close(r.flows.f23, 100, TOL, 'F23');
  close(r.mu, 60, TOL, 'mu');
  close(r.lambda, 60, TOL, 'lambda');
  closeAll(r.lmp, [20, 40, 60], TOL, 'LMP');
  assert.equal(r.binding, true);
  close(r.cost, 10000, TOL, 'production cost');
});

test('note 10, E02: load pays, generators receive, rent', () => {
  const r = lab.compute(EX1);
  close(r.loadPays, 22000, TOL, 'load pays');
  close(r.genReceive, 10000, TOL, 'generators receive');
  close(r.rent, 12000, TOL, 'rent');
  close(r.mu * r.limit, 12000, TOL, 'mu times limit');
});

test('note 10, E02: one more MW at bus 3 is 2 MW of B less 1 MW of A', () => {
  const r = lab.compute(EX1);
  const bus3 = r.nextMw[2];
  assert.ok(bus3, 'two marginal units give a recipe');
  const units = Object.fromEntries(bus3.moves.map((move) => [move.bus, move.mw]));
  close(units[0], -1, TOL, 'unit at bus 1');
  close(units[1], 2, TOL, 'unit at bus 2');
  close(2 * 40 - 20, r.lmp[2], TOL, 'hand check');
});

test('note 10, E02: all three references give the same LMP', () => {
  const { bus3, bus1, load } = lab.compute(EX1).references;
  close(bus3.lambda, 60, TOL, 'bus 3 energy');
  closeAll(bus3.mcc, [-40, -20, 0], TOL, 'bus 3 MCC');
  closeAll(bus3.shift, [2 / 3, 1 / 3, 0], TOL, 'bus 3 shift');
  close(bus1.lambda, 20, TOL, 'bus 1 energy');
  closeAll(bus1.mcc, [0, 20, 40], TOL, 'bus 1 MCC');
  closeAll(bus1.shift, [0, -1 / 3, -2 / 3], TOL, 'bus 1 shift');
  close(load.lambda, 55, TOL, 'load-weighted energy');
  closeAll(load.mcc, [-35, -15, 5], TOL, 'load-weighted MCC');
  closeAll(load.shift, [0.5833, 0.25, -0.0833], 0.0001, 'load-weighted shift');
  closeAll(load.weights, [0, 0.25, 0.75], TOL, 'load weights');
  for (const view of [bus3, bus1, load]) closeAll(view.lmp, [20, 40, 60], TOL, 'rebuilt LMP');
});

test('note 10, E11: every offer positive, LMP negative at bus 1', () => {
  const r = lab.compute(EX2);
  closeAll(r.g, [0, 300, 100], TOL, 'g');
  close(r.flows.f13, 100, TOL, 'F13');
  close(r.mu, 75, TOL, 'mu');
  closeAll(r.lmp, [-10, 15, 40], TOL, 'LMP');
  close(2 * r.lmp[1] - r.lmp[2], -10, TOL, 'arithmetic sequence');
  assert.ok(r.lmp[0] < 0 && r.offers.every((offer) => offer > 0), 'negative with no negative offer');
});

test('note 10, E11: a load at bus 1 is paid because it relieves the line', () => {
  const units = Object.fromEntries(lab.compute(EX2).nextMw[0].moves.map((move) => [move.bus, move.mw]));
  close(units[1], 2, TOL, 'B rises');
  close(units[2], -1, TOL, 'C falls');
  close(2 * 15 - 40, -10, TOL, 'hand check');
});

test('E02: the limit adds $2,000 of production cost and moves $12,000 of rent', () => {
  const r = lab.compute(EX1);
  closeAll(r.genRevenue, [6000, 4000, 0], TOL, 'generator revenue');
  close(r.freeCost, 8000, TOL, 'cost with no limit');
  close(r.cost, 10000, TOL, 'cost with the limit');
  close(r.congestionCost, 2000, TOL, 'production cost of the constraint');
  close(r.freeFlow, 233.3333, 0.0001, 'flow with no limit');
});

test('E11: the limit costs $3,500 by keeping $5 energy off and running $40 energy', () => {
  const r = lab.compute(EX2);
  close(r.freeCost, 5000, TOL, 'cost with no limit');
  close(r.cost, 8500, TOL, 'cost with the limit');
  close(r.congestionCost, 3500, TOL, 'production cost of the constraint');
  closeAll(r.genRevenue, [0, 4500, 4000], TOL, 'generator revenue');
});

test('no congestion: one price everywhere, no rent, no added cost', () => {
  const r = lab.compute({ ...EX1, limit: 300 });
  closeAll(r.g, [400, 0, 0], TOL, 'g');
  close(r.flows.f13, 233.3333, 0.0001, 'F13');
  close(r.mu, 0, TOL, 'mu');
  closeAll(r.lmp, [20, 20, 20], TOL, 'LMP');
  close(r.rent, 0, TOL, 'rent');
  assert.equal(r.binding, false);
  assert.equal(r.nextMw, null);
  close(r.congestionCost, 0, TOL, 'no congestion cost');
});

test('binding limit: prices jump as soon as the line binds, then hold', () => {
  const free = 700 / 3;
  closeAll(lab.compute({ ...EX1, limit: free + 0.01 }).lmp, [20, 20, 20], TOL, 'just loose');
  closeAll(lab.compute({ ...EX1, limit: free - 0.01 }).lmp, [20, 40, 60], TOL, 'just binding');
  closeAll(lab.compute({ ...EX1, limit: 150 }).lmp, [20, 40, 60], TOL, 'tighter');
  closeAll(lab.compute({ ...EX1, limit: 150 }).g, [150, 250, 0], TOL, 'tighter dispatch');
  close(lab.compute({ ...EX1, limit: 150 }).rent, 9000, TOL, 'rent is mu times limit');
});

test('a line exactly at its limit with no cost to relieve is not called binding', () => {
  const r = lab.compute({ ...EX1, limit: 700 / 3 });
  assert.equal(r.atLimit, true);
  assert.equal(r.binding, false);
  close(r.mu, 0, TOL, 'mu');
  closeAll(r.lmp, [20, 20, 20], TOL, 'LMP');
  assert.equal(r.degenerate, true);
});

test('binding in the reverse direction flips the sign and keeps the rent positive', () => {
  const r = lab.compute({
    c1: 80, cap1: 0, d1: 300,
    c2: 40, cap2: 300, d2: 100,
    c3: 20, cap3: 500, d3: 0,
    limit: 200,
  });
  closeAll(r.g, [0, 100, 300], TOL, 'g');
  close(r.flows.f13, -200, TOL, 'F13');
  assert.equal(r.direction, -1);
  close(r.mu, 60, TOL, 'mu is a size');
  closeAll(r.lmp, [60, 40, 20], TOL, 'LMP');
  close(r.rent, 12000, TOL, 'rent');
  close(r.congestionCost, 2000, TOL, 'congestion cost');
});

test('capacity cap: the cheap unit runs out and the next offer sets one price', () => {
  const r = lab.compute({ ...EX1, cap1: 250 });
  closeAll(r.g, [250, 150, 0], TOL, 'g');
  close(r.flows.f13, 183.3333, 0.0001, 'F13');
  close(r.mu, 0, TOL, 'mu');
  closeAll(r.lmp, [40, 40, 40], TOL, 'LMP');
});

test('capacity cap: load equal to all capacity prices at the last offer', () => {
  const r = lab.compute({ ...EX1, cap1: 100, limit: 400 });
  closeAll(r.g, [100, 300, 0], TOL, 'g');
  close(r.lambda, 40, TOL, 'lambda');
  assert.equal(r.exhausted, true);
  assert.equal(r.degenerate, true);
});

test('binding limit: a line with no room left for the next MW is flagged', () => {
  const r = lab.compute({ ...EX1, limit: 400 / 3 });
  assert.equal(r.ok, true);
  closeAll(r.g, [100, 300, 0], TOL, 'the only feasible dispatch');
  assert.equal(r.exhausted, true);
  assert.equal(r.degenerate, true);
});

test('binding limit: the note example still has room for the next MW', () => {
  const r = lab.compute(EX1);
  assert.equal(r.exhausted, false);
  assert.equal(r.degenerate, false);
});

test('offer limits: the edges compute and one step past them is refused', () => {
  assert.equal(lab.compute({ ...EX1, c1: -1000 }).ok, true);
  assert.equal(lab.compute({ ...EX1, c2: 2000 }).ok, true);
  for (const bad of [{ c1: -1001 }, { c2: 2001 }, { limit: -1 }, { d3: 5001 }, { cap1: -1 }]) {
    const r = lab.compute({ ...EX1, ...bad });
    assert.equal(r.ok, false, JSON.stringify(bad));
    assert.match(r.problem, /arasında/);
  }
});

test('a missing or broken input gives a message, not NaN', () => {
  for (const bad of [{ c1: NaN }, { d2: Infinity }, { limit: undefined }, { cap3: '10' }]) {
    const r = lab.compute({ ...EX1, ...bad });
    assert.equal(r.ok, false);
    assert.equal(typeof r.problem, 'string');
  }
});

test('load above capacity is reported with both numbers', () => {
  const r = lab.compute({ ...EX1, d3: 900 });
  assert.equal(r.ok, false);
  assert.match(r.problem, /1\.000 MW/);
  assert.match(r.problem, /800 MW/);
});

test('a limit the units cannot meet names the lowest one that works', () => {
  const r = lab.compute({ ...EX1, limit: 100 });
  assert.equal(r.ok, false);
  close(r.minLimit, 400 / 3, 1e-6, 'lowest workable limit');
  assert.match(r.problem, /133,33 MW/);
  close(lab.compute({ ...EX1, limit: 134 }).flows.f13, 134, TOL, 'just above it solves');
});

test('zero: limit 0 solves when bus 3 can serve itself', () => {
  const r = lab.compute({
    c1: 20, cap1: 500, d1: 0,
    c2: 40, cap2: 300, d2: 0,
    c3: 60, cap3: 500, d3: 300,
    limit: 0,
  });
  closeAll(r.g, [0, 0, 300], TOL, 'g');
  close(r.flows.f13, 0, TOL, 'F13');
  assert.equal(r.lmp.every(Number.isFinite), true);
  close(r.rent, 0, TOL, 'no flow, no rent');
});

test('zero: no load prices the next MW and earns nothing', () => {
  const r = lab.compute({ ...EX1, d2: 0, d3: 0 });
  assert.equal(r.ok, true);
  closeAll(r.g, [0, 0, 0], TOL, 'g');
  closeAll(r.lmp, [20, 20, 20], TOL, 'next MW at the cheapest unit');
  close(r.loadPays, 0, TOL, 'load pays');
  assert.equal(r.references.load.fallback, true);
});

test('zero: no capacity at all is reported', () => {
  const r = lab.compute({ ...EX1, cap1: 0, cap2: 0, cap3: 0, d2: 0, d3: 0 });
  assert.equal(r.ok, false);
  assert.match(r.problem, /kapasite/i);
});

test('zero: a unit with no capacity cannot set a price', () => {
  const low = lab.compute({ ...EX1, c3: -500 });
  const high = lab.compute({ ...EX1, c3: 1500 });
  closeAll(low.lmp, [20, 40, 60], TOL, 'cheap ghost');
  closeAll(high.lmp, [20, 40, 60], TOL, 'dear ghost');
});

test('a negative offer that sets the price carries through to LMP', () => {
  const r = lab.compute({ ...EX1, c1: -25, limit: 400 });
  closeAll(r.lmp, [-25, -25, -25], TOL, 'LMP goes negative');
  close(r.genReceive, -10000, TOL, 'generators pay to run');
});

test('equal offers still solve, and the tie is flagged', () => {
  const r = lab.compute({ ...EX1, c2: 20 });
  closeAll(r.lmp, [20, 20, 20], TOL, 'LMP');
  close(r.cost, 8000, TOL, 'cost');
  assert.equal(r.tied, true);
});

test('over a grid: finite numbers, duality gap zero, rent identity, LMP order', () => {
  const offers = [-100, 0, 7.5, 20, 40, 300];
  const sizes = [0, 50, 137.5, 400];
  const limits = [0, 25, 100, 233.25, 1000];
  let solved = 0;
  for (const c1 of offers) for (const c2 of offers) for (const c3 of offers) {
    for (const cap1 of sizes) for (const cap2 of sizes) for (const cap3 of sizes) {
      for (const limit of limits) {
        const r = lab.compute({ c1, cap1, d1: 40, c2, cap2, d2: 90, c3, cap3, d3: 120, limit });
        assert.equal(JSON.stringify(r).includes('null,null'), false);
        if (!r.ok) {
          assert.ok(r.problem.length > 0);
          continue;
        }
        solved += 1;
        for (const value of [...r.g, ...r.lmp, r.mu, r.lambda, r.rent, r.congestionCost]) {
          assert.ok(Number.isFinite(value), 'finite');
        }
        close(r.dualValue, r.cost, 1e-3, 'strong duality');
        close(r.rent, r.mu * Math.abs(r.flows.f13), 1e-3, 'rent identity');
        close(r.lmp[0], 2 * r.lmp[1] - r.lmp[2], 1e-6, 'arithmetic sequence');
        assert.ok(r.congestionCost >= -1e-6, 'a limit never lowers production cost');
        for (const view of Object.values(r.references)) closeAll(view.lmp, r.lmp, 1e-6, 'reference');
      }
    }
  }
  assert.ok(solved > 1000, `solved ${solved}`);
});
