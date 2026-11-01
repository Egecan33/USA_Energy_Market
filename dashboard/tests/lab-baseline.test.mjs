import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import vm from 'node:vm';

const baseline = JSON.parse(readFileSync(new URL('./fixtures/lab-baseline.json', import.meta.url), 'utf8'));
const encodeNumber = (_, value) => typeof value === 'number' && !Number.isFinite(value)
  ? { $number: String(value) } : Object.is(value, -0) ? { $number: '-0' } : value;
const hash = (value) => createHash('sha256').update(JSON.stringify(value, encodeNumber)).digest('hex');

for (const row of baseline.labs) test(`${row.id}: all original defaults, presets and invalid results remain exact`, () => {
  let lab;
  vm.runInNewContext(readFileSync(new URL(`../labs/${row.id}.js`, import.meta.url), 'utf8'), { KB: { registerLab: (definition) => { lab = definition; } } });
  assert.equal(JSON.stringify(lab.defaults), JSON.stringify(row.defaults));
  for (const scenario of row.cases) {
    const inputs = { ...lab.defaults, ...scenario.values };
    if (scenario.nonfinite) inputs[scenario.nonfinite.key] = Number(scenario.nonfinite.value);
    const before = hash(inputs);
    let outcome;
    try { outcome = { hash: hash(lab.compute(inputs)) }; } catch (error) { outcome = { error: error.message }; }
    assert.deepEqual(outcome, scenario.error === undefined ? { hash: scenario.hash } : { error: scenario.error }, scenario.name);
    assert.equal(hash(inputs), before, `${scenario.name}: pure compute`);
  }
});
