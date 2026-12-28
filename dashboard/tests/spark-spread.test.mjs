import { selectLabLanguage } from './lab-test-language.mjs';
// Expected values come from the Python-checked examples in the research notes:
//   14-calc-ftr-virtuals-hedging.md, Calculation 16: spark, dark and implied heat rate
//   16-calc-gas-fuel.md, Calculations 6.1 and 6.2: EIA spot table and ISO-NE 2021 to 2025
//   15-calc-utility-retail-policy.md, RGGI Auction 73
//   18-verification-calc-b.md, C15(j): 0.053 is metric, and RGGI prices short tons
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import vm from 'node:vm';

function loadLab() {
  const source = readFileSync(new URL('../labs/spark-spread.js', import.meta.url), 'utf8');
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
const LB_PER_METRIC_TON = 2204.62262;

// The note's inputs. Its factors are metric tons per MMBtu, so they enter as lb/MMBtu here.
const NOTE = {
  P: 64.89,
  G: 3.1,
  Bg: 0.45,
  hr: 7,
  V: 3,
  egLb: 0.053 * LB_PER_METRIC_TON,
  A: 22,
  pc: 52,
  hc: 22,
  hrc: 10.5,
  Vc: 4.5,
  ecLb: 0.0956 * LB_PER_METRIC_TON,
  carbonUnit: 'metric',
};

const run = (changes) => lab.compute({ ...lab.defaults, ...changes });

test('the lab registers itself with defaults and pure compute', () => {
  assert.equal(lab.id, 'spark-spread');
  assert.equal(typeof lab.compute, 'function');
  assert.equal(typeof lab.mount, 'function');
  const before = JSON.stringify(lab.defaults);
  lab.compute(lab.defaults);
  assert.equal(JSON.stringify(lab.defaults), before, 'compute must not change its inputs');
});

test('note 14 Calc 16: gas ladder from gross to clean spark', () => {
  const r = lab.compute(NOTE);
  close(r.spreadHub, 43.19, 0.005, 'EIA-style gross');
  close(r.spreadDelivered, 40.04, 0.005, 'delivered gas');
  close(r.spreadAfterVom, 37.04, 0.005, 'after VOM');
  close(r.emissions, 0.371, 0.0005, 'emissions per MWh');
  close(r.clean, 28.88, 0.005, 'with carbon');
});

test('note 14 Calc 16: implied heat rates and efficiency', () => {
  const r = lab.compute(NOTE);
  close(r.ihr, 20.93, 0.005, 'gross IHR');
  close(r.ihrNet, 17.43, 0.005, 'net IHR');
  close(r.efficiency, 0.487, 0.0005, 'efficiency');
  close(r.efficiency, 3.412 / 7, 1e-12, 'note 16 form of the same formula');
});

test('note 14 Calc 16: coal', () => {
  const r = lab.compute(NOTE);
  close(r.coalPrice, 2.364, 0.0005, 'coal $/MMBtu');
  close(r.dark, 35.57, 0.005, 'dark spread');
  close(r.cleanDark, 13.49, 0.005, 'with carbon');
});

test('note 18 C15(j): the opening example prices carbon in short tons', () => {
  const r = lab.compute(lab.defaults);
  close(r.eg, 0.0583, 0.00005, 'gas factor in short tons');
  close(r.spreadHub, 43.19, 0.005, 'EIA-style gross');
  close(r.spreadAfterVom, 37.04, 0.005, 'after VOM');
  close(r.carbon, 8.98, 0.005, 'carbon cost');
  close(r.clean, 28.06, 0.005, 'clean spark');
  close(r.ihr, 20.93, 0.005, 'gross IHR');
  close(r.ihrNet, 17.43, 0.005, 'net IHR');
});

test('note 18 C15(j): the metric factor at a short ton price is about 10% low', () => {
  const short = run({ carbonUnit: 'short' });
  const metric = run({ carbonUnit: 'metric' });
  close(short.carbon / metric.carbon, 2204.62262 / 2000, 1e-6, 'adder ratio');
  close(metric.eg, 0.0529, 0.00005, 'EIA factor in metric tons');
  close(metric.clean, 28.89, 0.005, 'clean spark on a metric price');
});

test('note 18: EIA bituminous factor gives the default coal column', () => {
  const r = lab.compute(lab.defaults);
  close(r.ec, 0.102785, 1e-9, 'coal factor in short tons');
  close(r.coalCarbon, 10.5 * 0.102785 * 22, 1e-9, 'coal carbon cost');
  close(r.cleanDark, 11.83, 0.005, 'clean dark spread');
});

test('note 15, RGGI Auction 73: a 7.0 unit pays 15.37 $/MWh', () => {
  const r = run({ A: 37.65 });
  close(r.emissions, 0.4083, 0.00005, 'short tons per MWh');
  close(r.carbon, 15.37, 0.005, 'carbon cost');
});

// Note 16, Calculation 6.1. [region, gas, power, spark at 7.0, IHR, cost at 7.535, margin]
const EIA_ROWS = [
  ['New England', 1.5, 38.13, 27.63, 25.42, 11.30, 26.83],
  ['New York City', 1.45, 39.89, 29.74, 27.51, 10.93, 28.96],
  ['Mid-Atlantic', 1.34, 46.99, 37.61, 35.07, 10.10, 36.89],
  ['Midwest', 2.35, 39.44, 22.99, 16.78, 17.71, 21.73],
  ['Louisiana', 2.68, 31.0, 12.24, 11.57, 20.19, 10.81],
  ['Houston', 2.03, 40.75, 26.54, 20.07, 15.30, 25.45],
  ['Southwest', 1.96, 53.5, 39.78, 27.30, 14.77, 38.73],
  ['Southern CA', 2.63, 50.4, 31.99, 19.16, 19.82, 30.58],
  ['Northern CA', 3.62, 52.93, 27.59, 14.62, 27.28, 25.65],
  ['Northwest', 2.74, 84.5, 65.32, 30.84, 20.65, 63.85],
];

for (const [name, gas, power, spark, ihr, cost, margin] of EIA_ROWS) {
  test(`note 16 Calc 6.1: ${name}`, () => {
    const at = (hr) => run({ P: power, G: gas, Bg: 0, V: 0, A: 0, hr });
    close(at(7).spreadHub, spark, 0.0051, 'spark at 7.0');
    close(at(7).ihr, ihr, 0.0051, 'IHR');
    close(at(7.535).fuelHub, cost, 0.0051, 'fuel cost at 7.535');
    close(at(7.535).spreadHub, margin, 0.0051, 'margin at 7.535');
  });
}

// Note 16, Calculation 6.2. [year, gas, LMP, derived E, IHR with emissions in Btu/kWh, gross]
const ISO_NE = [
  [2021, 4.62, 51.77, 0.565, 9985, 11.21],
  [2022, 9.28, 92.17, 0.794, 9150, 9.93],
  [2023, 3.04, 41.02, 0.79, 10711, 13.49],
  [2024, 3.06, 46.62, 1.226, 10878, 15.24],
  [2025, 6.27, 80.69, 1.31, 10645, 12.87],
];

for (const [year, gas, lmp, adder, withCarbon, gross] of ISO_NE) {
  test(`note 16 Calc 6.2: ISO-NE ${year} emissions-adjusted heat rate`, () => {
    // egLb 100 is 0.05 short ton/MMBtu, so A = 20 E feeds the derived E straight through.
    const r = run({ P: lmp, G: gas, Bg: 0, V: 0, egLb: 100, A: adder * 20 });
    close(r.carbonPerMmbtu, adder, 1e-9, 'E');
    close(r.ihrCarbon * 1000, withCarbon, 1, 'IHR with emissions');
    close(r.ihr, gross, 0.005, 'gross IHR');
  });
}

test('note 16 Calc 6.2: 2025 spark at 7,800 matches the published 21.57', () => {
  const r = run({ P: 80.69, G: 6.27, Bg: 0, V: 0, hr: 7.8, egLb: 100, A: 1.31 * 20 });
  close(r.clean, 21.57, 0.005, 'published spark');
  close(r.efficiency, 3.412 / 7.8, 1e-12, 'efficiency');
});

test('note 18: RGGI 2025 average and EIA factor give 1.305 $/MMBtu', () => {
  const r = run({ A: 22.38 });
  close(r.carbonPerMmbtu, 1.305, 0.0005, 'E');
});

test('Winter Storm Fern preset: costly gas brings IHR back to a physical heat rate', () => {
  const r = run({ P: 1014.4, G: 100, Bg: 0, A: 0 });
  close(r.ihr, 10.144, 1e-9, 'IHR');
  close(r.clean, 311.4, 1e-9, 'spark at 7.0 after VOM');
});

test('the break-even heat rate is where the all-in line crosses zero', () => {
  const v = { ...lab.defaults };
  const r = lab.compute(v);
  close(lab.compute({ ...v, hr: r.ihrCarbon <= 20 ? r.ihrCarbon : 20 }).clean, 0, 1e-9, 'margin at break-even');
  close(r.ihrCarbon, 61.89 / (3.55 + r.carbonPerMmbtu), 1e-12, 'definition');
});

test('the ladder adds up to the clean spark and a coal unit to the clean dark', () => {
  const r = run({ P: 91.3, G: 4.2, Bg: -0.7, hr: 8.4, V: 2.25, A: 13 });
  close(91.3 - r.fuelHub - r.fuelBasis - 2.25 - r.carbon, r.clean, 1e-9, 'gas ladder');
  close(91.3 - r.coalFuel - 4.5 - r.coalCarbon, r.cleanDark, 1e-9, 'coal ladder');
});

test('carbon switch: the two units are level at the switch price', () => {
  const r = run({ G: 4 });
  close(r.switchCarbon, 7.2, 0.01, 'switch price');
  assert.equal(r.leader, 'gas');
  const level = run({ G: 4, A: r.switchCarbon });
  close(level.clean, level.cleanDark, 1e-9, 'level');
  assert.equal(run({ G: 4, A: 0 }).leader, 'coal', 'coal leads with no carbon');
});

test('the note example has gas ahead before any carbon is priced', () => {
  const r = run({ A: 0 });
  assert.equal(r.leader, 'gas');
  close(r.clean - r.cleanDark, 1.47, 0.005, 'gap');
  assert.ok(r.switchCarbon < 0, 'no positive carbon price flips this pair');
});

test('zero carbon: clean spreads equal the after-VOM spreads', () => {
  const r = run({ A: 0 });
  assert.equal(r.carbon, 0);
  assert.equal(r.clean, r.spreadAfterVom);
  assert.equal(r.cleanDark, r.dark);
});

test('zero everything that can be zero stays finite', () => {
  const r = lab.compute({
    P: 0, G: 0, Bg: 0, hr: 7, V: 0, egLb: 0, A: 0, pc: 0, hc: 22, hrc: 10.5, Vc: 0, ecLb: 0, carbonUnit: 'short',
  });
  assert.equal(r.clean, 0);
  assert.equal(r.cleanDark, 0);
  assert.equal(r.runs, false);
  assert.equal(r.earned, 0);
  assert.equal(r.ihr, null);
  assert.equal(r.ihrNet, null);
  assert.equal(r.ihrCarbon, null);
  assert.equal(r.switchCarbon, null);
  assert.equal(r.leader, 'tie');
});

test('free or negative gas leaves implied heat rate undefined, not infinite', () => {
  const free = run({ G: 0, Bg: 0.45 });
  assert.equal(free.ihr, null);
  close(free.ihrNet, 61.89 / 0.45, 1e-9, 'net IHR uses delivered gas');
  const negative = run({ G: -2, Bg: 0.45, A: 0 });
  assert.equal(negative.ihr, null);
  assert.equal(negative.ihrNet, null);
  assert.equal(negative.ihrCarbon, null);
  close(negative.clean, 64.89 + 7 * 1.55 - 3, 1e-9, 'negative fuel adds to the margin');
});

test('a unit below the money stays off, so its margin floors at zero', () => {
  const r = run({ P: 20 });
  assert.ok(r.clean < 0, 'spread is negative');
  assert.equal(r.runs, false);
  assert.equal(r.earned, 0);
  close(run({ P: 64.89 }).earned, run({ P: 64.89 }).clean, 0, 'above the money it earns the spread');
});

test('negative power price keeps its sign in the spread', () => {
  const r = run({ P: -50, A: 0 });
  close(r.clean, -50 - 24.85 - 3, 1e-9, 'clean spark');
  assert.ok(r.ihr < 0, 'a negative ratio is printed as computed');
  assert.equal(r.runs, false);
});

test('each limit accepts its edge and refuses a value past it', () => {
  const limits = {
    P: [-1000, 10000],
    G: [-10, 1500],
    Bg: [-20, 1000],
    hr: [5, 20],
    V: [0, 50],
    egLb: [0, 300],
    A: [0, 300],
    pc: [0, 500],
    hc: [5, 35],
    hrc: [8, 20],
    Vc: [0, 50],
    ecLb: [0, 400],
  };
  for (const [key, [low, high]] of Object.entries(limits)) {
    assert.doesNotThrow(() => run({ [key]: low }), `${key} at its low edge`);
    assert.doesNotThrow(() => run({ [key]: high }), `${key} at its high edge`);
    assert.throws(() => run({ [key]: low - 1 }), /arasında olmalı/, `${key} below`);
    assert.throws(() => run({ [key]: high + 1 }), /arasında olmalı/, `${key} above`);
  }
});

test('a missing or non-numeric input gives a message, never NaN', () => {
  assert.throws(() => run({ P: NaN }), /sayı olmalı/);
  assert.throws(() => run({ G: Infinity }), /sayı olmalı/);
  assert.throws(() => run({ hr: undefined }), /sayı olmalı/);
  assert.throws(() => run({ A: '22' }), /sayı olmalı/);
  assert.throws(() => run({ carbonUnit: 'tonne' }), /short ton veya metric ton/);
});

// A stand-in for api that runs every output, so a mount error or a bad string fails here.
function mountOutputs() {
  const outputs = [];
  const declared = [];
  let presets = [];
  const api = {
    format: {
      num: (value, decimals) => value.toFixed(decimals),
      money: (value) => value.toFixed(0),
      int: (value) => value.toFixed(0),
    },
    example: () => {},
    presets: (list) => {
      presets = list;
    },
    group: () => {},
    number: (key, options) => declared.push({ key, ...options }),
    slider: (key, options) => declared.push({ key, ...options }),
    choice: (key, options) => declared.push({ key, ...options }),
    formula: (fn) => outputs.push(fn),
    table: (fn) => outputs.push(fn),
    chart: (fn) => outputs.push(fn),
    text: (fn) => outputs.push(fn),
    note: () => {},
  };
  lab.mount(null, api);
  return { outputs, presets, declared };
}

// Charts carry functions, which JSON drops, so each one is also run over its x values.
function render(outputs, v) {
  const r = lab.compute(v);
  const tex = (value, decimals) => value.toFixed(decimals === undefined ? 2 : decimals);
  return outputs.map((fn) => {
    const out = fn(v, r, tex);
    if (out && out.series) {
      for (const one of out.series) {
        assert.ok(one.points.length > 1, 'a chart line has points');
        for (const [x, y] of one.points) {
          assert.ok(Number.isFinite(x) && Number.isFinite(y), `${one.name} at ${x}`);
        }
      }
      assert.ok(out.series[0].points.some(([x]) => x === out.marker), 'marker sits on a point');
    }
    return JSON.stringify(out);
  }).join('\n');
}

function assertClean(text, label) {
  assert.doesNotMatch(text, /NaN|undefined|Infinity|null/, label);
}

test('every input declares a unit or a choice, and limits where it is numeric', () => {
  const { declared } = mountOutputs();
  const keys = declared.map((one) => one.key).sort();
  assert.deepEqual([...keys], Object.keys(lab.defaults).sort());
  for (const one of declared) {
    if (one.options) continue;
    assert.ok(one.unit, `${one.key} has a unit`);
    assert.ok(one.min !== undefined && one.max !== undefined, `${one.key} has limits`);
  }
});

test('the opening state and every preset render with no bad value', () => {
  const { outputs, presets } = mountOutputs();
  assert.ok(presets.length >= 4);
  assertClean(render(outputs, { ...lab.defaults }), 'defaults');
  for (const preset of presets) assertClean(render(outputs, preset.values), preset.label);
});

test('awkward states render with no bad value', () => {
  const { outputs } = mountOutputs();
  const states = [
    { G: 0, Bg: 0, A: 0 },
    { G: -5, Bg: 0.45 },
    { P: -500 },
    { P: 10000, G: 1500, Bg: 1000 },
    { A: 300, carbonUnit: 'metric' },
    { egLb: 0, ecLb: 0 },
    { hr: 20, hrc: 8, egLb: 300, ecLb: 0 },
    { pc: 0 },
    { P: 0, V: 0, G: 0, Bg: 0, egLb: 0, A: 0 },
  ];
  for (const state of states) assertClean(render(outputs, { ...lab.defaults, ...state }), JSON.stringify(state));
});

test('chart lines reach a round axis end, so the end labels sit on them', () => {
  const { outputs, presets } = mountOutputs();
  const charts = (v) => outputs.map((fn) => fn(v, lab.compute(v), (x) => String(x))).filter((out) => out && out.series);
  const states = [lab.defaults, ...presets.map((preset) => preset.values), { ...lab.defaults, G: 0.05, Bg: 0, A: 0 }, { ...lab.defaults, A: 300 }];
  for (const state of states) {
    const [heat, carbon] = charts(state);
    const end = (chart) => chart.series[0].points.at(-1)[0];
    assert.equal(heat.series[0].points[0][0], 0);
    assert.ok([20, 30, 40].includes(end(heat)), `heat rate axis ends at ${end(heat)}`);
    assert.ok([60, 100, 200, 300].includes(end(carbon)), `carbon axis ends at ${end(carbon)}`);
    assert.equal(heat.series[0].points[0][1], state.P, 'at zero heat rate the gross line starts at P');
  }
});

test('the plain-language lines fit the numbers they describe', () => {
  const { outputs, presets } = mountOutputs();
  const named = (text) => presets.find((preset) => preset.label.includes(text)).values;
  const said = (v) => render(outputs, v);
  assert.match(said(lab.defaults), /görünmüyor/, 'break-even above a gas turbine is flagged');
  assert.doesNotMatch(said(named('ISO-NE')), /görünmüyor/, 'gas is marginal in ISO-NE, note 16 Calc 6.2');
  assert.doesNotMatch(said(named('Fern')), /Sıra 1004|görünmüyor/, 'no carbon price beyond the input limit');
  assert.match(said(named('Fern')), /sınırının dışında/, 'a switch past the limit is named as such');
  assert.match(said(named('sırayı')), /Sıra 7\.20/, 'a reachable switch is priced');
});

test('preset values match the notes they quote', () => {
  const { presets } = mountOutputs();
  const named = (text) => presets.find((preset) => preset.label.includes(text)).values;
  close(lab.compute(named('Karbon yok')).clean, 37.04, 0.005, 'no carbon');
  close(lab.compute(named('Auction 73')).carbon, 15.37, 0.005, 'RGGI');
  close(lab.compute(named('ISO-NE')).clean, 21.6, 0.01, 'ISO-NE with the EIA factor');
  // Newer than note 16: EIA Daily Prices, page dated 2026-12-23, which prints this spread.
  close(lab.compute(named('Western Hub')).spreadHub, 19.63, 0.005, 'EIA Mid-Atlantic row');
  close(lab.compute(named('Fern')).ihr, 10.144, 1e-9, 'Fern');
  assert.equal(lab.compute(named('sırayı')).leader, 'gas', 'carbon has flipped the pair');
});
