import { selectLabLanguage } from './lab-test-language.mjs';
// Expected values come from the Python-checked examples in the research notes:
//   data/research_notes, 13-calc-capacity-adequacy.md
//     Calculation 5.1, worked example and the Winter Storm Elliott check
//   data/research_notes, 18-verification-calc-b.md: C6 (bonus scheduling cap) and the Net CONE row
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import vm from 'node:vm';

function loadLab() {
  const source = readFileSync(new URL('../labs/pai-ceza.js', import.meta.url), 'utf8');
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
const expected = 500 * (122000 / 137000);

test('the lab registers itself with defaults and pure compute', () => {
  assert.equal(lab.id, 'pai-ceza');
  assert.equal(typeof lab.compute, 'function');
  assert.equal(typeof lab.mount, 'function');
  const before = JSON.stringify(lab.defaults);
  lab.compute(lab.defaults);
  assert.equal(JSON.stringify(lab.defaults), before, 'compute must not change its inputs');
});

test('note 13, 5.1: every line of the worked example', () => {
  const r = lab.compute(lab.defaults);
  close(r.rate, 3130.45, 0.005, 'rate $/MWh');
  close(r.perInterval, 260.87, 0.005, 'rate per interval');
  close(r.br, 0.8905, 0.00005, 'balancing ratio');
  close(r.expected, 445.26, 0.005, 'expected');
  close(r.short, 325.26, 0.005, 'shortfall');
  close(r.oneInterval, 84850, 0.5, 'one interval');
  close(r.hours, 24, 1e-9, 'hours');
  close(r.charge / 1e6, 24.44, 0.005, '288 intervals');
  close(r.limit / 1e6, 88.97, 0.005, 'annual limit');
  close(r.limit, 88968750, 1e-6, 'annual limit exact');
  close(r.revenue / 1e6, 59.31, 0.005, 'auction revenue');
  close(r.revenue, 59312500, 1e-6, 'auction revenue exact');
  close(r.nonCurtailment, 130.44, 0.005, 'DR Non-Curtailment rate');
  assert.equal(r.limitBinding, false);
  assert.equal(r.brCapped, false);
});

test('note 13, 5.1: a full outage reaches the limit after 766 intervals, about 64 hours', () => {
  const r = lab.compute(lab.defaults);
  assert.equal(Math.ceil(r.fullOutageIntervals), 766, 'first interval at the limit');
  close(r.fullOutageIntervals / 12, 64, 0.5, 'hours');
});

test('note 13, 5.1: the 2029/30 rate', () => {
  const r = lab.compute({ ...lab.defaults, netCone: 261.786 });
  close(r.rate, 3185.06, 0.005, 'rate');
  close(r.perInterval, 265.42, 0.005, 'per interval');
});

test('note 13, Elliott: implied Net CONE, $250.69 an interval and $1.80bn in total', () => {
  const r = lab.compute({
    ...lab.defaults,
    netCone: 247.26,
    genStor: 137000,
    netImports: 0,
    drBonus: 0,
    ucap: 25916,
    actual: 0,
    scheduled: 0,
    rcp: 2000,
    intervals: 277,
  });
  close(r.perInterval, 250.69, 0.005, 'per interval');
  close(r.charge / 1e6, 1799.6, 0.5, 'total charges, $m');
});

test('verification, open row: an LDA Net CONE moves the rate by a large factor', () => {
  const at = (rate) => lab.compute({ ...lab.defaults, netCone: (rate * 30) / 365 }).rate;
  close(at(5544.74), 5544.74, 1e-9, 'ComEd');
  close(at(1644.34), 1644.34, 1e-9, 'DOM');
});

test('balancing ratio: capped at 1, and net exports count as zero', () => {
  const high = lab.compute({ ...lab.defaults, genStor: 140000 });
  assert.equal(high.br, 1);
  assert.equal(high.brCapped, true);
  close(high.rawBr, 143500 / 137000, 1e-12, 'ratio before the cap');
  close(high.expected, 500, 1e-9, 'expected at the cap');

  const exact = lab.compute({ ...lab.defaults, genStor: 133500 });
  assert.equal(exact.br, 1);
  assert.equal(exact.brCapped, false, 'a ratio of exactly 1 is not cut by the cap');

  const exporting = lab.compute({ ...lab.defaults, netImports: -3000 });
  close(exporting.br, 119000 / 137000, 1e-12, 'exports do not reduce the numerator');
  const none = lab.compute({ ...lab.defaults, netImports: 0 });
  close(exporting.br, none.br, 1e-12, 'negative imports equal zero imports');
});

test('charge: the annual limit binds, and the shortfall never goes below zero', () => {
  const bound = lab.compute({ ...lab.defaults, actual: 0, intervals: 1000 });
  close(bound.uncapped, 445.2555 * 260.87 * 1000, 5000, 'before the limit');
  assert.equal(bound.limitBinding, true);
  assert.equal(bound.charge, bound.limit);

  const justUnder = lab.compute({ ...lab.defaults, actual: 0, intervals: 765 });
  assert.equal(justUnder.limitBinding, false);
  assert.ok(justUnder.charge < justUnder.limit);
  const justOver = lab.compute({ ...lab.defaults, actual: 0, intervals: 766 });
  assert.equal(justOver.limitBinding, true);
  assert.equal(justOver.charge, justOver.limit);

  const delivered = lab.compute({ ...lab.defaults, actual: 500 });
  assert.equal(delivered.short, 0);
  assert.equal(delivered.charge, 0);
});

test('zero cases: no intervals, no RCP, no capacity commitment', () => {
  const idle = lab.compute({ ...lab.defaults, intervals: 0 });
  assert.equal(idle.charge, 0);
  assert.equal(idle.credit, 0);
  assert.equal(idle.eventNet, 0);

  const noPrice = lab.compute({ ...lab.defaults, rcp: 0 });
  assert.equal(noPrice.limit, 0);
  assert.equal(noPrice.charge, 0, 'the limit is RCP based, so a zero price means no charge');
  assert.equal(noPrice.revenue, 0);

  const uncommitted = lab.compute({ ...lab.defaults, ucap: 0, actual: 40, scheduled: 100 });
  assert.equal(uncommitted.expected, 0, 'Expected is zero for a non-capacity resource');
  assert.equal(uncommitted.short, 0);
  assert.equal(uncommitted.bonusMw, 40, 'and all of its scheduled output counts as bonus');
  assert.equal(uncommitted.fullOutageIntervals, null);
});

test('a unit past its Expected pays nothing, so the bonus and the charge never meet', () => {
  const r = lab.compute({ ...lab.defaults, actual: expected + 150, scheduled: 900 });
  assert.equal(r.charge, 0);
  assert.ok(r.credit > 0);
  assert.equal(r.intervalsToLimit, null);
  assert.equal(r.intervalsToRevenue, null);
});

test('note 13, 5.1 and C6: bonus credit, with and without the scheduling cap', () => {
  const free = lab.compute({ ...lab.defaults, actual: expected + 150, scheduled: 900 });
  close(free.bonusMw, 150, 1e-9, 'bonus MW');
  close(free.credit / 1e6, 18.0, 1e-6, 'credit, not limited by schedule');

  const scheduled = lab.compute({
    ...lab.defaults,
    actual: expected + 150,
    scheduled: expected + 50,
  });
  close(scheduled.bonusMw, 50, 1e-9, 'C6: scheduled 50 MW above Expected');
  close(scheduled.credit / 1e6, 6.0, 1e-6, 'C6: credit');
});

test('bonus share never passes 100% when the system total is set too low', () => {
  const r = lab.compute({ ...lab.defaults, actual: expected + 150, scheduled: 900, totalBonus: 100 });
  close(r.credit, lab.defaults.pool, 1e-6, 'the unit takes the pool, no more');
});

test('year result: revenue less the charge plus the credit', () => {
  const short = lab.compute(lab.defaults);
  close(short.eventNet, -short.charge, 1e-9, 'event');
  close(short.yearNet, short.revenue - short.charge, 1e-9, 'year');
  close(short.revenueShare, short.charge / short.revenue, 1e-12, 'share of revenue');
  const over = lab.compute({ ...lab.defaults, actual: expected + 150 });
  close(over.yearNet, over.revenue + over.credit, 1e-9, 'year with a credit');
});

test('out-of-range and non-finite input gives a clear message', () => {
  const cases = [
    [{ sumUcap: 0 }, /UCAP/],
    [{ ucap: 30001 }, /UCAP/],
    [{ actual: -1 }, /üretim/i],
    [{ days: 364 }, /gün/i],
    [{ days: 365.5 }, /tam sayı/],
    [{ intervals: -1 }, /aralık/i],
    [{ intervals: 12.5 }, /tam sayı/],
    [{ netCone: Number.NaN }, /Net CONE/],
    [{ rcp: Number.POSITIVE_INFINITY }, /RCP/],
    [{ pool: -1 }, /ceza havuzu/i],
  ];
  for (const [change, message] of cases) {
    assert.throws(() => lab.compute({ ...lab.defaults, ...change }), message, JSON.stringify(change));
  }
});

// A stand-in for the runtime, so that every output closure runs against every preset.
function mountWith(values) {
  const outputs = [];
  const inputs = [];
  let presets = [];
  const format = {
    num: (value, digits) => Number(value).toFixed(digits === undefined ? 0 : digits),
    money: (value) => Number(value).toFixed(0),
    int: (value) => Number(value).toFixed(0),
  };
  const api = {
    values,
    format,
    example() {},
    presets(list) {
      presets = list;
    },
    group() {},
    number(key, options) {
      inputs.push({ key, options });
    },
    slider(key, options) {
      inputs.push({ key, options });
    },
    choice(key, options) {
      inputs.push({ key, options });
    },
    formula(fn) {
      outputs.push(['formula', fn]);
    },
    table(fn) {
      outputs.push(['table', fn]);
    },
    chart(fn) {
      outputs.push(['chart', fn]);
    },
    text(fn) {
      outputs.push(['text', fn]);
    },
    note() {},
  };
  lab.mount({}, api);
  return { inputs, outputs, presets };
}

function charts(state) {
  const { outputs } = mountWith(state);
  const result = lab.compute(state);
  return outputs.filter(([kind]) => kind === 'chart').map(([, fn]) => fn(state, result));
}

function render(state) {
  const { outputs } = mountWith(state);
  const tex = (value, digits) => Number(value).toFixed(digits === undefined ? 2 : digits);
  const result = lab.compute(state);
  const seen = [];
  for (const [kind, fn] of outputs) {
    const out = fn(state, result, tex);
    if (kind === 'chart') {
      if (!out) continue;
      for (const series of out.series) {
        assert.ok(series.points.length > 1, `${series.name}: has points`);
        for (const [x, y] of series.points) {
          assert.ok(Number.isFinite(x) && Number.isFinite(y), `${series.name}: ${x}, ${y}`);
        }
        // Array.from brings the values out of the vm realm, which strict deepEqual would reject.
        const xs = Array.from(series.points, (point) => point[0]);
        assert.deepEqual(xs, [...xs].sort((a, b) => a - b), `${series.name}: x ascending`);
      }
      seen.push(out.title, out.y.format(1234.5), out.x.format(10));
    } else {
      seen.push(JSON.stringify(out));
    }
  }
  return seen.join('\n');
}

const BAD_TEXT = /NaN|undefined|Infinity|null/;

test('every input shows a unit and its limits, and the defaults sit inside them', () => {
  const { inputs } = mountWith(lab.defaults);
  assert.ok(inputs.length >= 10);
  for (const { key, options } of inputs) {
    assert.ok(key in lab.defaults, `${key} has a default`);
    assert.ok(options.unit, `${key} shows a unit`);
    assert.equal(typeof options.min, 'number', `${key} has a lower limit`);
    assert.equal(typeof (typeof options.max === 'function' ? options.max(lab.defaults) : options.max), 'number', `${key} has an upper limit`);
  }
});

test('every preset and edge state renders finite numbers and no broken text', () => {
  const { presets } = mountWith(lab.defaults);
  assert.ok(presets.length >= 4);
  const states = [
    lab.defaults,
    ...presets.map((preset) => ({ ...lab.defaults, ...preset.values })),
    { ...lab.defaults, intervals: 0 },
    { ...lab.defaults, ucap: 0, actual: 0 },
    { ...lab.defaults, rcp: 0 },
    { ...lab.defaults, netCone: 0 },
    { ...lab.defaults, pool: 0, netCone: 0 },
    { ...lab.defaults, netImports: -3000 },
    { ...lab.defaults, genStor: 0, netImports: 0, drBonus: 0 },
    { ...lab.defaults, ucap: 10000, actual: 20000, intervals: 105120 },
    { ...lab.defaults, ucap: 30000, actual: 0 },
  ];
  for (const state of states) {
    const text = render(state);
    assert.ok(!BAD_TEXT.test(text), `broken output for ${JSON.stringify(state)}:\n${text.match(BAD_TEXT)}`);
  }
});

test('the presets show what their labels claim', () => {
  const { presets } = mountWith(lab.defaults);
  const named = (pattern) => {
    const preset = presets.find((one) => pattern.test(one.label));
    assert.ok(preset, `preset ${pattern}`);
    return lab.compute({ ...lab.defaults, ...preset.values });
  };
  assert.equal(named(/sınır/i).limitBinding, true);
  assert.equal(named(/BR/).brCapped, true);
  close(named(/Fazla/).credit / 1e6, 18.0, 0.001, 'bonus preset');
  close(named(/çizelge/i).credit / 1e6, 6.0, 0.001, 'scheduling preset');
  close(named(/ComEd/).rate, 5544.74, 1e-6, 'ComEd preset');
  close(named(/DOM/).rate, 1644.34, 1e-6, 'DOM preset');
});

test('payoff line: never falls with output, flat at the limit and past the schedule', () => {
  const state = { ...lab.defaults, intervals: 1000 };
  const r = lab.compute(state);
  const { points } = charts(state)[0].series[0];
  const at = (mw) => points.find(([x]) => x === mw)[1];
  for (let i = 1; i < points.length; i += 1) {
    assert.ok(points[i][1] >= points[i - 1][1] - 1e-6, `rises at ${points[i][0]} MW`);
  }
  close(at(0), -r.limit, 1e-6, 'zero output sits on the annual limit');
  close(at(r.expected), 0, 1e-6, 'zero at Expected');
  const top = points[points.length - 1];
  close(at(state.scheduled), top[1], 1e-6, 'no more credit past the schedule');
  const edge = r.expected - r.limit / (r.perInterval * state.intervals);
  close(at(edge), -r.limit, 1e-6, 'the limit lets go here');
});

test('duration chart: straight until the limit, then flat, and gone with no shortfall', () => {
  const state = { ...lab.defaults, actual: 0 };
  const r = lab.compute(state);
  const spec = charts(state)[1];
  const [owed] = spec.series;
  const crossing = owed.points.find(([x]) => x === r.intervalsToLimit);
  close(crossing[1], r.limit, 1e-6, 'meets the limit');
  close(owed.points[owed.points.length - 1][1], r.limit, 1e-6, 'stays there');
  assert.equal(charts({ ...lab.defaults, actual: 500 })[1], null);
});
