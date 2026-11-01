// Pure helpers from dashboard/app: Turkish folding, number and date formats, the prefix
// index and the link filter. They load as classic scripts, the way the page loads them.
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import vm from 'node:vm';

function loadKB() {
  const context = { window: {}, URL };
  vm.createContext(context);
  for (const file of ['00-core.js', '01-text.js']) {
    vm.runInContext(readFileSync(new URL(`../app/${file}`, import.meta.url), 'utf8'), context);
  }
  context.window.KB.language = 'tr';
  return context.window.KB;
}

const KB = loadKB();

test('fold treats dotted, dotless and ASCII spellings alike', () => {
  const same = ['İstanbul', 'ISTANBUL', 'istanbul', 'ıstanbul'];
  for (const word of same) assert.equal(KB.fold(word), 'istanbul');
  assert.equal(KB.fold('Uzlaştırma'), 'uzlastirma');
  assert.equal(KB.fold('GÖP ve GİP'), 'gop ve gip');
  assert.equal(KB.fold('ÇĞÖŞÜ'), 'cgosu');
  assert.equal(KB.fold(null), '');
});

test('tokens split on punctuation, so suffixes after an apostrophe are separate', () => {
  assert.deepEqual([...KB.tokens("LMP'nin üç bileşeni")], ['lmp', 'nin', 'uc', 'bileseni']);
});

test('numbers use Turkish grouping and a true minus sign', () => {
  assert.equal(KB.fmt.int(44334), '44.334');
  assert.equal(KB.fmt.num(1234.5, 2), '1.234,50');
  assert.equal(KB.fmt.num(-2049.26, 2), '−2.049,26');
  assert.equal(KB.fmt.money(-0), '0');
  assert.equal(KB.fmt.money(-0.2), '0');
  assert.equal(KB.fmt.num(Number.NaN, 2), '');
});

test('compact keeps full numbers under 10.000', () => {
  assert.equal(KB.fmt.compact(9500), '9.500');
  assert.equal(KB.fmt.compact(350000), '350 bin');
  assert.equal(KB.fmt.compact(12500), '12,5 bin');
  assert.equal(KB.fmt.compact(-2000000), '−2 mn');
  assert.equal(KB.fmt.compact(1200000), '1,2 mn');
});

test('dates read in Turkish and survive partial or odd input', () => {
  assert.equal(KB.fmt.date('2026-11-01'), '1 Kasım 2026');
  assert.equal(KB.fmt.date('2024-02'), 'Şubat 2024');
  assert.equal(KB.fmt.date('2019'), '2019');
  assert.equal(KB.fmt.date(''), '');
  assert.equal(KB.fmt.date(null), '');
  assert.equal(KB.fmt.date('yakında'), 'yakında');
  assert.equal(KB.fmt.date('2026-13-01'), '2026-13-01');
});

test('safeUrl accepts http and https only', () => {
  assert.equal(KB.safeUrl('https://www.pjm.com/a?b=1'), 'https://www.pjm.com/a?b=1');
  assert.equal(KB.safeUrl('  http://example.com  '), 'http://example.com/');
  for (const bad of ['javascript:alert(1)', 'JaVaScRiPt:alert(1)', 'data:text/html,x', '//evil.test/x', 'ftp://x.test', '', null, 12]) {
    assert.equal(KB.safeUrl(bad), null, String(bad));
  }
  assert.equal(KB.safeUrl('java\nscript:alert(1)'), null);
});

function indexOf(docs) {
  const index = new KB.PrefixIndex();
  docs.forEach(([title, body], id) => index.add(id, title, body));
  return index.freeze();
}

const DOCS = [
  ["LMP'nin üç bileşeni", 'Enerji, tıkanıklık ve kayıp'],
  ['İki aşamalı uzlaştırma', 'Day-ahead ve real-time pozisyon'],
  ['Kapasite piyasası', 'LMP ile ilgisi yok ama geçiyor'],
  ['Uzlaştırma takvimi', ''],
];

test('a prefix finds whole words, with Turkish letters folded both ways', () => {
  const index = indexOf(DOCS);
  assert.deepEqual([...index.search('uzlas')].sort(), [1, 3]);
  assert.deepEqual([...index.search('UZLAŞ')].sort(), [1, 3]);
  assert.deepEqual([...index.search('tikan')], [0]);
});

test('every word must match', () => {
  const index = indexOf(DOCS);
  assert.deepEqual([...index.search('uzlas takvim')], [3]);
  assert.deepEqual([...index.search('uzlas kapasite')], []);
});

test('a title match outranks a body match', () => {
  const index = indexOf(DOCS);
  const hits = index.search('lmp');
  assert.equal(hits[0], 0);
  assert.ok(hits.includes(2));
});

test('an exact word outranks a longer word with the same prefix', () => {
  const index = indexOf([['uzlaştırma', ''], ['uz', '']]);
  assert.equal(index.search('uz')[0], 1);
});

test('stop words stay out of bodies but not titles', () => {
  const index = indexOf([['Düz başlık', 'the and of ve ile'], ['The Grid', '']]);
  assert.deepEqual([...index.search('the')], [1]);
});

test('empty and punctuation-only queries return nothing', () => {
  const index = indexOf(DOCS);
  assert.deepEqual([...index.search('')], []);
  assert.deepEqual([...index.search("'-")], []);
});

test('limit caps the result count', () => {
  const docs = Array.from({ length: 20 }, (_, i) => [`ders ${i}`, '']);
  assert.equal(indexOf(docs).search('ders', 5).length, 5);
});

test('a document repeated across fields keeps its best weight', () => {
  const index = new KB.PrefixIndex();
  index.add(0, 'kesici', 'kesici kesici');
  index.freeze();
  assert.equal(index.postings[0].length, 1);
  assert.equal(index.postings[0][0] & 3, 2);
});

// The rule from docs/dashboard.md: `$269.92/MW-day and $300` stays text.
test('inline math follows the Pandoc rule', () => {
  const source = readFileSync(new URL('../app/08-prose.js', import.meta.url), 'utf8');
  const match = /const INLINE_MATH = (\/.*\/g);/.exec(source);
  assert.ok(match, 'the pattern is where this test expects it');
  const pattern = new RegExp(match[1].slice(1, -2), 'g');
  const found = (text) => [...text.matchAll(pattern)].map((m) => m[1]);
  assert.deepEqual(found('$269.92/MW-day and $300'), []);
  assert.deepEqual(found('Fiyat $5 ile $6 arası'), []);
  assert.deepEqual(found('20$/MWh ve 30$/MWh'), []);
  assert.deepEqual(found('$\\pi_{SR}=850$ olur'), ['\\pi_{SR}=850']);
  assert.deepEqual(found('$a$ ve $b$'), ['a', 'b']);
  assert.deepEqual(found('$x\\$y$'), ['x\\$y']);
});
