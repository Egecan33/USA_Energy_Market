import { selectLabLanguage } from './lab-test-language.mjs';
// Expected values come from the Python-checked examples in the research notes:
//   note 15-calc-utility-retail-policy.md, Calculation 6 (ERCOT 4CP and the proposed 12CP)
//   note 18-verification-calc-b.md, C5 (12CP has its own rate) and C7 (1CP is the load at the
//     system peak, not the highest number in the series)
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import vm from 'node:vm';
import { loadLabRuntime } from './lab-runtime.mjs';
import { Element } from './lab-dom.mjs';

function loadLab() {
  const source = readFileSync(new URL('../labs/zirve-yuku.js', import.meta.url), 'utf8');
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

const SERIES = [70, 68, 66, 72, 80, 92, 95, 96, 90, 78, 70, 72];
const RATE = 5.956038;

function months(list) {
  return Object.fromEntries(list.map((mw, i) => [`m${i}`, mw]));
}

function state(overrides) {
  return { ...lab.defaults, ...overrides };
}

// JSON.stringify turns NaN into null, so the check walks the result itself.
function assertFinite(value, path) {
  if (typeof value === 'number') assert.ok(Number.isFinite(value), `${path} is ${value}`);
  else if (value && typeof value === 'object') {
    for (const [key, inner] of Object.entries(value)) assertFinite(inner, `${path}.${key}`);
  }
}

const noCuts = { hit5: 'no', hit6: 'no', hit7: 'no', hit8: 'no' };

// Note 15's Example 1: four peaks at 45, 46, 45 and 44 MW, cut to 5 MW.
const facility = state({ ...months([45, 45, 45, 45, 45, 45, 46, 45, 44, 45, 45, 45]), curtailTo: 5 });

test('the lab registers itself with defaults and pure compute', () => {
  assert.equal(lab.id, 'zirve-yuku');
  assert.equal(typeof lab.compute, 'function');
  assert.equal(typeof lab.mount, 'function');
  const before = JSON.stringify(lab.defaults);
  lab.compute(lab.defaults);
  assert.equal(JSON.stringify(lab.defaults), before, 'compute must not change its inputs');
});

test('the opening state is note 15, Example 2, with the real AEP Texas rate', () => {
  assert.equal(lab.defaults.rate, RATE);
  assert.equal(lab.defaults.curtailTo, 10);
  assert.deepEqual(SERIES.map((_, i) => lab.defaults[`m${i}`]), SERIES);
  assert.equal(lab.defaults.sys4, 75000);
  assert.equal(lab.defaults.sys12, 62000);
});

test('note 15, Example 1: 45 MW average 4CP', () => {
  const r = lab.compute(state({ ...months([45, 45, 45, 45, 45, 45, 46, 45, 44, 45, 45, 45]), ...noCuts }));
  close(r.cp.four.normal, 45, 1e-9, '4CP MW');
  close(r.bills.four.normal.monthly, 268022, 0.5, 'monthly');
  close(r.bills.four.normal.annual, 3216261, 0.5, 'annual');
});

test('note 15, Example 1: cut to 5 MW in all four intervals', () => {
  const r = lab.compute(facility);
  close(r.cp.four.curtailed, 5, 1e-9, '4CP MW');
  close(r.bills.four.curtailed.monthly, 29780, 0.5, 'monthly');
  close(r.bills.four.curtailed.annual, 357362, 0.5, 'annual');
  close(r.bills.four.saving, 2858898, 0.5, 'saving');
});

test('note 15, Example 1: one missed interval triples the bill', () => {
  const r = lab.compute({ ...facility, hit5: 'no' });
  assert.equal(r.hits, 3);
  close(r.cp.four.curtailed, 15, 1e-9, '4CP MW');
  close(r.bills.four.curtailed.annual, 1072087, 0.5, 'annual');
  close(r.bills.four.curtailed.annual - lab.compute(facility).bills.four.curtailed.annual, 714725, 0.5, 'cost of the miss');
});

test('note 15, Example 2: determinants, normal and curtailed', () => {
  const r = lab.compute(lab.defaults);
  close(r.cp.one.normal, 96, 1e-9, '1CP normal');
  close(r.cp.four.normal, 93.25, 1e-9, '4CP normal');
  close(r.cp.twelve.normal, 949 / 12, 1e-9, '12CP normal');
  close(r.cp.four.curtailed, 10, 1e-9, '4CP curtailed');
  close(r.cp.twelve.curtailed, 616 / 12, 1e-9, '12CP curtailed');
  close(r.cp.twelve.curtailed, 51.33, 0.005, '12CP curtailed, as printed');
});

test('correction C7: 1CP is the load at the system peak, so August gives 10 MW', () => {
  const r = lab.compute(lab.defaults);
  close(r.cp.one.curtailed, 10, 1e-9, '1CP curtailed');
  assert.equal(r.seriesMax, 80, 'the highest number left in the series is May');
});

test('correction C7: 80 MW holds only if the system peak moves to May', () => {
  const r = lab.compute(state({ peakMonth: '4' }));
  close(r.cp.one.normal, 80, 1e-9, '1CP normal');
  close(r.cp.one.curtailed, 80, 1e-9, '1CP curtailed');
  close(r.bills.one.saving, 0, 1e-9, 'the cut misses the peak, so it saves nothing');
});

test('correction C5: 12CP carries its own rate, 75,000 over 62,000', () => {
  const r = lab.compute(lab.defaults);
  close(r.rates.twelve, 7.205, 0.0005, 'rate');
  close(r.rates.twelve / r.rates.four, 1.21, 0.0005, 'ratio');
  close(r.bills.twelve.curtailed.annual, 4438209, 0.5, 'curtailer');
  close(r.bills.twelve.curtailed.annual / r.bills.four.curtailed.annual, 6.21, 0.005, 'rise');
});

test('note 15 with C5: the four-way table', () => {
  const r = lab.compute(lab.defaults);
  close(r.bills.four.normal.annual, 6664807, 0.5, '4CP normal');
  close(r.bills.four.curtailed.annual, 714725, 0.5, '4CP curtailed');
  close(r.bills.four.saving, 5950082, 0.5, '4CP saving');
  close(r.bills.twelve.normal.annual, 6837436, 0.5, '12CP normal');
  close(r.bills.twelve.saving, 2399227, 0.5, '12CP saving');
});

test('note 15, uncorrected: the shortcut at the old rate is still shown as a shortcut', () => {
  const r = lab.compute(lab.defaults);
  close(r.sameRateTwelve, 3668919, 0.5, 'same rate');
  const flat = lab.compute(state({ sys12: 75000 }));
  close(flat.bills.twelve.curtailed.annual, 3668919, 0.5, 'equal divisors give the same answer');
  close(flat.rates.twelve, RATE, 1e-12, 'equal divisors leave the rate alone');
});

test('the value of one MW in one interval: $17,868 under 4CP, $7,205 under 12CP', () => {
  const r = lab.compute(lab.defaults);
  close(r.perInterval.four, 17868, 0.5, '4CP');
  close(r.perInterval.twelve, 7205, 0.5, '12CP');
  close(r.perInterval.four * 4, 71472, 0.5, 'all four intervals');
});

test('the 1CP rate follows its own divisor', () => {
  const r = lab.compute(state({ sys1: 100000 }));
  close(r.rates.one, (RATE * 75000) / 100000, 1e-12, 'rate');
  close(r.bills.one.normal.annual, 96000 * r.rates.one * 12, 1e-6, 'bill');
});

test('note 15 with C5: a new large load bills on the contract, whatever it curtails', () => {
  const r = lab.compute(state({ largeLoad: 'on', contractMw: 100, ncpMw: 95 }));
  close(r.floor.normalMw, 100, 1e-9, 'normal determinant');
  close(r.floor.curtailedMw, 100, 1e-9, 'curtailed determinant');
  close(r.floor.curtailed.annual, 8645862, 0.5, 'bill at the 12CP rate');
  close(r.floor.saving, 0, 1e-9, 'curtailing saves nothing');
  const oldRate = lab.compute(state({ largeLoad: 'on', contractMw: 100, ncpMw: 95, sys12: 75000 }));
  close(oldRate.floor.curtailed.annual, 7147246, 0.5, 'note 15 figure at the old rate');
});

test('cap: the floor lets go once 12CP is the largest of the three', () => {
  const r = lab.compute(state({ largeLoad: 'on', contractMw: 20, ncpMw: 40 }));
  close(r.floor.normalMw, 949 / 12, 1e-9, 'normal stays on 12CP');
  close(r.floor.curtailedMw, 616 / 12, 1e-9, 'curtailed stays on 12CP');
  close(r.floor.saving, r.bills.twelve.saving, 1e-6, 'same saving as the plain 12CP');
});

test('the large load rule stays off unless it is asked for', () => {
  assert.equal(lab.compute(lab.defaults).floor, null);
});

test('an NCP under the highest monthly load is flagged, not silently used', () => {
  assert.equal(lab.compute(state({ largeLoad: 'on', contractMw: 100, ncpMw: 95 })).ncpLow, true);
  assert.equal(lab.compute(state({ largeLoad: 'on', contractMw: 100, ncpMw: 96 })).ncpLow, false);
  assert.equal(lab.compute(lab.defaults).ncpLow, false);
});

test('binding limit: a cut level above the load changes nothing, and never raises it', () => {
  const r = lab.compute(state({ curtailTo: 200 }));
  assert.deepEqual([...r.curtailed], SERIES);
  close(r.bills.four.saving, 0, 1e-9, '4CP');
  close(r.bills.twelve.saving, 0, 1e-9, '12CP');
});

test('binding limit: a cut level between the loads touches only the months above it', () => {
  const r = lab.compute(state({ curtailTo: 94 }));
  assert.deepEqual([...r.curtailed.slice(5, 9)], [92, 94, 94, 90]);
  close(r.cp.four.curtailed, 92.5, 1e-9, '4CP');
});

test('only the summer months can be cut', () => {
  const r = lab.compute(lab.defaults);
  assert.deepEqual([...r.curtailed.slice(0, 5)], SERIES.slice(0, 5));
  assert.deepEqual([...r.curtailed.slice(9)], SERIES.slice(9));
});

test('no interval hit: curtailed equals normal and nothing is saved', () => {
  const r = lab.compute(state(noCuts));
  assert.equal(r.hits, 0);
  close(r.cp.four.curtailed, r.cp.four.normal, 1e-9, '4CP');
  close(r.bills.twelve.saving, 0, 1e-9, '12CP');
});

test('zero: all loads at zero give zero bills and no division by zero', () => {
  const r = lab.compute(state(months(new Array(12).fill(0))));
  assert.equal(r.bills.four.normal.annual, 0);
  assert.equal(r.bills.twelve.curtailed.annual, 0);
  assert.equal(r.rise, null, 'no rise to report when the 4CP bill is zero');
  assertFinite(r, 'result');
});

test('zero: a zero rate gives zero bills', () => {
  const r = lab.compute(state({ rate: 0 }));
  assert.equal(r.bills.four.normal.annual, 0);
  assert.equal(r.bills.twelve.normal.annual, 0);
  assert.equal(r.perInterval.four, 0);
  assert.equal(r.cutBites, true, 'the load still falls; only the money is zero');
});

test('cutBites says whether the load moved, whatever the rate', () => {
  assert.equal(lab.compute(lab.defaults).cutBites, true);
  assert.equal(lab.compute(state({ curtailTo: 200 })).cutBites, false);
  assert.equal(lab.compute(state(noCuts)).cutBites, false);
});

test('zero: curtailing to zero clears the 4CP bill entirely', () => {
  const r = lab.compute(state({ curtailTo: 0 }));
  assert.equal(r.bills.four.curtailed.annual, 0);
  assert.equal(r.rise, null, 'no rise to report when the 4CP bill is zero');
  close(r.cp.twelve.curtailed, (949 - 373) / 12, 1e-9, '12CP keeps the other eight months');
});

const BAD = [
  ['a negative load', { m3: -1 }],
  ['a load past the limit', { m3: 2001 }],
  ['a load that is not a number', { m3: NaN }],
  ['a negative cut level', { curtailTo: -1 }],
  ['a negative rate', { rate: -0.01 }],
  ['a rate past the limit', { rate: 51 }],
  ['a system 4CP of zero', { sys4: 0 }],
  ['a system 12CP of zero', { sys12: 0 }],
  ['a system 1CP of zero', { sys1: 0 }],
  ['a system 1CP under the 4CP', { sys1: 74000 }],
  ['a system 1CP under the 12CP', { sys1: 61000, sys4: 60000 }],
  ['a peak month that does not exist', { peakMonth: '12' }],
  ['a peak month that is not a number', { peakMonth: 'august' }],
  ['a cut flag that is neither yes nor no', { hit7: 'maybe' }],
  ['a large load flag that is neither on nor off', { largeLoad: 'maybe' }],
  ['a negative contract', { largeLoad: 'on', contractMw: -1 }],
  ['a negative NCP', { largeLoad: 'on', ncpMw: -1 }],
];

for (const [name, change] of BAD) {
  test(`out of range gives a clear message: ${name}`, () => {
    assert.throws(() => lab.compute(state(change)), (error) => {
      assert.ok(error.message.length > 10, 'the message is written for the reader');
      assert.ok(!/NaN|undefined/.test(error.message), error.message);
      return true;
    });
  });
}

test('the sweep runs from zero to the top with kinks and the chosen level on it', () => {
  const points = lab.sweep(lab.defaults);
  assert.equal(points[0], 0);
  assert.equal(points[points.length - 1], 96);
  for (const level of [10, 90, 92, 95, 96]) assert.ok(points.includes(level), `has ${level}`);
  assert.deepEqual([...points], [...points].sort((a, b) => a - b));
  assert.equal(new Set(points).size, points.length, 'no repeated x');
});

test('the sweep reaches a cut level set above every load', () => {
  const points = lab.sweep(state({ curtailTo: 150 }));
  assert.equal(points[points.length - 1], 150);
});

test('the sweep stays usable with no load at all', () => {
  const points = lab.sweep(state({ ...months(new Array(12).fill(0)), curtailTo: 0 }));
  assert.ok(points.length > 1);
  assert.ok(points.every(Number.isFinite));
});

test('4CP falls faster than 12CP along the sweep', () => {
  const at = (curtailTo) => lab.compute(state({ curtailTo }));
  const drop4 = at(96).bills.four.curtailed.annual - at(0).bills.four.curtailed.annual;
  const drop12 = at(96).bills.twelve.curtailed.annual - at(0).bills.twelve.curtailed.annual;
  assert.ok(drop4 > drop12);
});

test('every preset computes, and the first preset is the opening state', () => {
  assert.ok(lab.presets.length >= 4);
  for (const preset of lab.presets) {
    assertFinite(lab.compute(preset.values), preset.label);
  }
  assert.deepEqual({ ...lab.presets[0].values }, { ...lab.defaults });
});

 test('English billing-demand choices distinguish applying the floor from leaving it off', () => {
  const { KB } = loadLabRuntime();
  const host = new Element();
  const stop = KB.mountLab(host, 'zirve-yuku', { instanceKey: 'test:billing-demand' });
  const select = host.querySelectorAll('select').find((control) => control.children.some((option) => option.getAttribute('value') === 'off'));
  assert.ok(select, 'the large-load billing-floor control is rendered');
  assert.deepEqual(select.children.map((option) => [option.getAttribute('value'), option.textContent]), [
    ['off', 'Do not apply'], ['on', 'Apply'],
  ]);
  const definition = KB.getLab('zirve-yuku');
  assert.equal(definition.defaults.largeLoad, 'off');
  assert.equal(definition.compute(definition.defaults).floor, null);
  assert.ok(definition.compute({ ...definition.defaults, largeLoad: 'on' }).floor);
  stop();
});
