import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, existsSync } from 'node:fs';
import vm from 'node:vm';

const source = (file) => readFileSync(new URL(`../app/${file}`, import.meta.url), 'utf8');
function setup(files = []) {
  const messages = { en: {}, tr: {} };
  const routes = new Map();
  const events = new Map();
  function h(tag, attrs, ...children) {
    const node = { tag, attrs: attrs || {}, children: children.flat(Infinity).filter((x) => x !== null && x !== undefined),
      append(...items) { this.children.push(...items.flat(Infinity)); },
      replaceChildren(...items) { this.children = items.flat(Infinity).filter((x) => x !== null && x !== undefined); },
      setAttribute(key, value) { this.attrs[key] = value; },
      querySelectorAll() { return []; }, querySelector() { return null; } };
    return node;
  }
  const KB = { language: 'en', h, s: h, fold: (x) => String(x).toLowerCase(), fmt: { int: String, date: String },
    addMessages(value) { for (const lang of ['en', 'tr']) Object.assign(messages[lang], value[lang]); },
    t(key, params = {}) { return (messages[this.language][key] ?? key).replace(/\{(\w+)\}/g, (_, name) => params[name] ?? `{${name}}`); },
    on(key, callback) { events.set(key, callback); return () => {}; },
    route(key, value) { routes.set(key, value); }, routePrefix(key, value) { routes.set(key, value); },
    data: { lessons: {}, terms: [], guides: [], tracks: [], markets: [], atlas: { systems: [], crosswalk: [] } },
    idx: { lessonMeta: new Map(), market: new Map(), system: new Map(), lab: new Map() },
    progress: { answer: () => null, isDone: () => false }, shell: { setTrack() {} },
    setTitle() {}, richText: (x) => x, renderMath() {}, courseNeighbours: () => ({}),
    prose: { fill: () => () => {} }, pillarName: (x) => x,
  };
  const context = vm.createContext({ window: { KB }, document: {}, CSS: { escape: String } });
  assert.ok(existsSync(new URL('../app/01-view-copy.js', import.meta.url)), 'the view message catalogue exists');
  for (const file of ['01-view-copy.js', '05-ui.js', ...files]) vm.runInContext(source(file), context);
  return { KB, messages, routes, events, h };
}
function text(node) { return node && typeof node === 'object' ? node.children.map(text).join(' ') : String(node ?? ''); }
function find(node, predicate) { if (!node || typeof node !== 'object') return null; if (predicate(node)) return node; return node.children.map((x) => find(x, predicate)).find(Boolean); }

test('view messages have matching language keys and named placeholders', () => {
  const { messages } = setup();
  assert.ok(Object.keys(messages.en).length > 100);
  assert.deepEqual(Object.keys(messages.en).sort(), Object.keys(messages.tr).sort());
  for (const key of Object.keys(messages.en)) {
    const names = (value) => [...value.matchAll(/\{(\w+)\}/g)].map((x) => x[1]).sort();
    assert.deepEqual(names(messages.en[key]), names(messages.tr[key]), key);
  }
});
test('shared controls read labels when rendered after a language switch', () => {
  const { KB } = setup();
  const pager = () => text(KB.ui.pager({ page: 0, size: 10, total: 24, onPage() {} }));
  assert.match(pager(), /Previous.*1.*10.*24.*Next/);
  assert.equal(KB.ui.statusName('taslak'), 'Draft');
  KB.language = 'tr';
  assert.match(pager(), /Önceki.*1.*10.*24.*Sonraki/);
  assert.equal(KB.ui.statusName('taslak'), 'Taslak');
});
test('lesson fallback states the actual content language and keeps article lang accurate', () => {
  const { KB, routes, h } = setup(['32-ders.js']);
  KB.data.lessons.example = { id: 'example', title: 'Kaynak ders', html: '<p>Kaynak metin</p>', status: 'taslak', contentLanguage: 'tr', isFallback: true };
  const main = h('main');
  routes.get('ders-').render(main, 'example');
  assert.equal(find(main, (x) => x.tag === 'article').attrs.lang, 'tr');
  assert.match(text(main), /English.*not.*available.*Turkish/);
  KB.language = 'tr';
  KB.data.lessons.example = { ...KB.data.lessons.example, title: 'English lesson', contentLanguage: 'en' };
  const second = h('main');
  routes.get('ders-').render(second, 'example');
  assert.equal(find(second, (x) => x.tag === 'article').attrs.lang, 'en');
  assert.match(text(second), /Türkçe.*İngilizce/);
});
test('market and atlas editorial content is visibly identified as Turkish in English mode', () => {
  const { KB, routes, h } = setup(['34-piyasalar.js', '35-veri.js']);
  for (const route of ['piyasalar', 'veri']) {
    const main = h('main'); routes.get(route).render(main);
    assert.match(text(main), /Turkish/);
    KB.language = 'tr'; const second = h('main'); routes.get(route).render(second);
    assert.doesNotMatch(text(second), /Turkish/); KB.language = 'en';
  }
});
