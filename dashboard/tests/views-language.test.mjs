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
    const node = { tag, attrs: attrs || {}, dataset: Object.fromEntries(Object.entries(attrs || {}).filter(([key]) => key.startsWith('data-')).map(([key, value]) => [key.slice(5), value])), children: children.flat(Infinity).filter((x) => x !== null && x !== undefined),
      append(...items) { this.children.push(...items.flat(Infinity)); },
      replaceChildren(...items) { this.children = items.flat(Infinity).filter((x) => x !== null && x !== undefined); },
      setAttribute(key, value) { this.attrs[key] = value; },
      querySelectorAll(selector) { return findAll(this, (x) => x !== this && selector.startsWith('.') && String(x.attrs.class || '').split(' ').includes(selector.slice(1))); }, querySelector(selector) { return this.querySelectorAll(selector)[0] || null; },
      scrollIntoView() {}, focus() {} };
    return node;
  }
  const KB = { language: 'en', h, s: h, fold: (x) => String(x).toLowerCase(), tokens: (x) => String(x).toLowerCase().split(/\s+/).filter(Boolean), compare: (a, b) => String(a).localeCompare(String(b)), fmt: { int: String, date: String },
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
  return { KB, messages, routes, events, h, context };
}
function text(node) { return node && typeof node === 'object' ? (node.textContent ?? node.children.map(text).join(' ')) : String(node ?? ''); }
function findAll(node, predicate) { if (!node || typeof node !== 'object') return []; return [...(predicate(node) ? [node] : []), ...node.children.flatMap((x) => findAll(x, predicate))]; }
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

test('route labels resolve again after switching language', () => {
  const files = ['31-pano.js', '32-ders.js', '33-laboratuvar.js', '34-piyasalar.js', '35-veri.js', '36-rehberler.js', '37-sozluk.js', '38-kutuphane.js', '39-kanit.js', '40-nasil.js'];
  const { KB, routes } = setup(files);
  for (const [id, route] of routes) {
    if (id === 'pano') continue;
    assert.equal(typeof route.title, 'function', id);
    KB.language = 'en'; const en = route.title();
    KB.language = 'tr'; const tr = route.title();
    assert.notEqual(en, tr, id);
    assert.doesNotMatch(en, /^view\./, id);
  }
});

test('library preserves tab, machine filter values, search and pagination across switches', () => {
  const { KB, routes, h } = setup(['38-kutuphane.js']);
  KB.data.shows = [{ id: 'show', name: 'Power Show', tier: 'core' }];
  KB.idx.show = new Map([['show', KB.data.shows[0]]]);
  KB.data.documents = []; KB.data.datasets = []; KB.data.pillars = [];
  KB.data.episodes = Array.from({ length: 85 }, (_, i) => ({ id: `episode-${i}`, title: `Power ${String(i).padStart(2, '0')}`, show: 'show', transcript: true }));
  const render = () => { const main = h('main'); routes.get('kutuphane').render(main); return main; };
  const main = render();
  find(main, (x) => x.attrs['data-tab'] === 'episodes').attrs.onclick();
  find(main, (x) => x.tag === 'input').attrs.oninput({ target: { value: 'power' } });
  findAll(main, (x) => x.tag === 'select')[1].attrs.onchange({ target: { value: 'transcript' } });
  find(main, (x) => x.tag === 'button' && text(x) === 'Next').attrs.onclick();
  assert.match(text(main), /Power 40/);
  for (const language of ['tr', 'en', 'tr']) {
    KB.language = language;
    const next = render();
    assert.equal(find(next, (x) => x.tag === 'input').attrs.value, 'power');
    assert.equal(findAll(next, (x) => x.tag === 'select')[1].value, 'transcript');
    assert.equal(find(next, (x) => x.attrs['data-tab'] === 'episodes').attrs['aria-selected'], 'true');
    assert.match(text(next), /Power 40/);
    assert.doesNotMatch(text(next), /Power 00/);
    assert.match(text(next), language === 'tr' ? /Bölümler/ : /Episodes/);
  }
});

test('glossary invalidates projected records while preserving filters and page', () => {
  const { KB, routes, events, h } = setup(['37-sozluk.js']);
  KB.data.pillars = [];
  KB.data.terms = Array.from({ length: 55 }, (_, i) => ({ id: `term-${i}`, name: `Test ${String(i).padStart(2, '0')}`, definition: 'English definition' }));
  const render = () => { const main = h('main'); routes.get('sozluk').render(main); return main; };
  const main = render();
  find(main, (x) => x.tag === 'input').attrs.oninput({ target: { value: 'test' } });
  find(main, (x) => x.tag === 'button' && text(x) === 'Next').attrs.onclick();
  KB.data.terms = KB.data.terms.map((term) => ({ ...term, name: `${term.name} refreshed` }));
  KB.language = 'tr'; events.get('language')();
  const next = render();
  assert.equal(find(next, (x) => x.tag === 'input').attrs.value, 'test');
  assert.match(text(next), /Test 50 refreshed/);
  assert.doesNotMatch(text(next), /Test 00/);
});

test('quiz choice order and saved answer indices survive language refreshes', () => {
  const { KB, routes, h } = setup(['32-ders.js']);
  let saved = 1;
  KB.progress.answer = (id, index) => { assert.equal(id, 'quiz'); assert.equal(index, 0); return saved; };
  KB.data.lessons.quiz = { id: 'quiz', title: 'Quiz', contentLanguage: 'en', quiz: [{ q: 'Question', choices: ['First', 'Second', 'Third'], answer: 2, why: 'Explanation' }] };
  for (const language of ['en', 'tr', 'en']) {
    KB.language = language;
    const main = h('main'); routes.get('ders-').render(main, 'quiz');
    const choices = findAll(main, (x) => x.tag === 'button' && String(x.attrs.class || '').startsWith('quiz__choice'));
    assert.equal(choices.length, 3);
    assert.match(text(choices[0]), /First/); assert.match(text(choices[1]), /Second/); assert.match(text(choices[2]), /Third/);
    assert.equal(choices[1].attrs['aria-pressed'], 'true');
    assert.match(choices[1].attrs.class, /is-wrong/); assert.match(choices[2].attrs.class, /is-right/);
    assert.ok(choices.every((x) => x.attrs.disabled));
    assert.equal(saved, 1);
  }
});

test('embedded labs retain stable per-lesson keys, including repeated instances', () => {
  const { KB, h } = setup(['08-prose.js']);
  KB.idx.lab.set('alpha', { title: 'Alpha' }); KB.idx.lab.set('beta', { title: 'Beta' });
  KB.getLab = () => ({}); KB.trustedHtml = () => {};
  const mounts = [];
  KB.mountLab = (_, id, options) => { mounts.push([id, options.instanceKey]); return () => {}; };
  const root = h('div');
  root.querySelectorAll = (selector) => selector === '.lab-embed' ? ['alpha', 'beta', 'alpha'].map((id) => ({ getAttribute: () => id })) : [];
  KB.prose.fill(root, '', { lessonId: 'example' });
  KB.language = 'tr'; KB.prose.fill(root, '', { lessonId: 'example' });
  const expected = [['alpha', 'lesson:example:alpha:0'], ['beta', 'lesson:example:beta:0'], ['alpha', 'lesson:example:alpha:1']];
  assert.deepEqual(mounts.slice(0, 3), expected); assert.deepEqual(mounts.slice(3), expected);
});

test('lesson interface metadata uses the selected language around fallback source text', () => {
  const { KB, routes, h } = setup(['32-ders.js']);
  KB.extLink = (_, title) => title;
  KB.data.lessons.example = { id: 'example', title: 'Kaynak', contentLanguage: 'tr', isFallback: true, sources: [{ title: 'English source', url: 'https://example.com' }] };
  const main = h('main'); routes.get('ders-').render(main, 'example');
  assert.equal(find(main, (x) => x.attrs.class === 'facts').attrs.lang, 'en');
  assert.equal(find(main, (x) => x.attrs.class === 'sources').attrs.lang, 'en');
});

test('provided how-to content retains its source language in English mode', () => {
  const { KB, routes, h } = setup(['40-nasil.js']);
  KB.data.howto = { html: '<p>Türkçe kaynak metin</p>' };
  const main = h('main'); routes.get('nasil').render(main);
  assert.equal(find(main, (x) => x.attrs.class === 'prose').attrs.lang, 'tr');
  assert.match(text(main), /Turkish/);
});

test('library detail headings keep their English source language in Turkish mode', () => {
  const { KB, routes, h } = setup(['38-kutuphane.js']);
  KB.language = 'tr';
  KB.idx.document = new Map(); KB.idx.episode = new Map(); KB.idx.show = new Map();
  KB.idx.dataset = new Map([['sample', { id: 'sample', name: 'English source title' }]]);
  KB.safeUrl = () => false;
  const main = h('main'); routes.get('kaynak-').render(main, 'sample');
  assert.ok(find(main, (x) => x.attrs.lang === 'en' && find(x, (child) => child.tag === 'h1')));
});

test('registered calculator fallbacks use their catalogues without YAML metadata', () => {
  const { KB, routes, h, context } = setup(['07-lab.js', '08-prose.js', '33-laboratuvar.js']);
  context.KB = KB;
  vm.runInContext(readFileSync(new URL('../labs/gelir-hesabi.js', import.meta.url), 'utf8'), context);
  KB.registerLab({ id: 'metadata-example', title: 'Örnek', summary: 'Türkçe açıklama', strings: { en: { title: 'Example', summary: 'English summary' }, tr: { title: 'Örnek', summary: 'Türkçe açıklama' } } });
  KB.data.labs = [];
  const mounts = [];
  KB.mountLab = (_, id, options) => { mounts.push({ id, ...options }); return () => {}; };
  KB.trustedHtml = () => {};
  const titles = [];
  KB.setTitle = (title) => titles.push(title);
  const lab = KB.getLab('gelir-hesabi');
  for (const language of ['en', 'tr', 'en']) {
    KB.language = language;
    const title = language === 'en' ? 'Revenue requirement' : 'Gelir gereksinimi';
    const summary = language === 'en' ? 'English summary' : 'Türkçe açıklama';
    const index = h('main'); routes.get('laboratuvar').render(index);
    assert.match(text(index), new RegExp(title)); assert.match(text(index), new RegExp(summary));
    const detail = h('main'); routes.get('lab-').render(detail, 'gelir-hesabi');
    assert.equal(text(find(detail, (x) => x.tag === 'h1')), title);
    assert.equal(titles.at(-1), title);
    assert.equal(mounts.at(-1).title, title);
    assert.equal(mounts.at(-1).instanceKey, 'page:gelir-hesabi');
    const summaryDetail = h('main'); routes.get('lab-').render(summaryDetail, 'metadata-example');
    assert.match(text(summaryDetail), new RegExp(summary));
    const embedded = h('div');
    embedded.querySelectorAll = (selector) => selector === '.lab-embed' ? [{ getAttribute: () => 'gelir-hesabi' }] : [];
    KB.prose.fill(embedded, '', { lessonId: 'fallback' });
    assert.equal(mounts.at(-1).title, title);
    assert.equal(mounts.at(-1).instanceKey, 'lesson:fallback:gelir-hesabi:0');
  }
  assert.equal(lab.title, 'Gelir gereksinimi');
  assert.equal(KB.getLab('metadata-example').summary, 'Türkçe açıklama');
});

function effectiveLanguage(root, wanted, inherited = 'en') {
  if (!root || typeof root !== 'object') return null;
  const language = root.attrs.lang || inherited;
  if (root === wanted) return language;
  for (const child of root.children) {
    const found = effectiveLanguage(child, wanted, language);
    if (found) return found;
  }
  return null;
}

test('Turkish lesson citation metadata keeps its source language around localized UI', () => {
  const { KB, routes, h } = setup(['32-ders.js']);
  const title = 'Texas HB 1500, 88. Yasama Dönemi, kabul edilen metin';
  const section = 'POC, PNM, HCAP, LCAP, günlük yayım';
  KB.extLink = (_, label) => h('a', null, label);
  KB.data.lessons.source = { id: 'source', title: 'Kaynak ders', contentLanguage: 'tr', isFallback: true, sources: [{ title, section, url: 'https://example.com' }, { title: 'Explicit English source', section: 'English section', lang: 'en' }] };
  for (const language of ['en', 'tr']) {
    KB.language = language;
    const main = h('main'); routes.get('ders-').render(main, 'source');
    const link = find(main, (x) => x.tag === 'a' && text(x) === title);
    const sourceSection = find(main, (x) => x.attrs.class === 'sources__section' && text(x) === section);
    assert.equal(effectiveLanguage(main, link), 'tr');
    assert.equal(effectiveLanguage(main, sourceSection), 'tr');
    assert.equal(effectiveLanguage(main, find(main, (x) => x.tag === 'h2' && /Sources|Kaynaklar/.test(text(x)))), language);
    assert.equal(effectiveLanguage(main, find(main, (x) => x.tag === 'a' && text(x) === 'Explicit English source')), 'en');
  }
});

test('mixed crosswalk entry names use explicit name language and safe legacy defaults', () => {
  const { KB, routes, h } = setup(['35-veri.js']);
  const name = 'Doğrudan kamu eşdeğeri bulunmadı';
  KB.data.atlas.crosswalk = [{ topic: 'Ayrı dengesizlik fiyatı ve sapma cezası', eptr: 'mcp-smp-imb / KÜPST', us: [
    { system: '', name, name_lang: 'tr' },
    { name: 'Day-Ahead LMP CSV', name_lang: 'en' },
    { name: 'Statewide DA energy schedule' },
    { name: 'Invalid metadata field', name_lang: 'unrecognized' },
  ] }];
  for (const language of ['en', 'tr']) {
    KB.language = language;
    const main = h('main'); routes.get('veri').render(main);
    const field = find(main, (x) => x.attrs.class === 'cross__field' && text(x).trim() === name);
    assert.equal(effectiveLanguage(main, field), 'tr');
    for (const name of ['Day-Ahead LMP CSV', 'Statewide DA energy schedule', 'Invalid metadata field']) {
      const english = find(main, (x) => x.attrs.class === 'cross__field' && text(x).trim() === name);
      assert.equal(effectiveLanguage(main, english), 'en', `${language}: ${name}`);
    }
  }
});

test('dashboard pipeline uses English singular and plural quantities with unchanged Turkish counts', () => {
  const { KB, routes, h } = setup(['31-pano.js']);
  KB.progress.summary = () => ({ total: 1, written: 1, done: 0, minutesLeft: 1 });
  KB.progress.next = () => null; KB.progress.persisted = true;
  for (const count of [0, 1, 120]) {
    KB.data.stats = { shows_with_feed: count, shows: count, selected: count, episodes: count, selected_hours: count, transcripts: count, mined_episodes: count, mined_documents: 1, notes: count, terms: count, guides: count, lessons_written: count, lessons_planned: count };
    for (const language of ['en', 'tr']) {
      KB.language = language;
      const main = h('main'); routes.get('pano').render(main);
      const notes = findAll(main, (x) => x.attrs.class === 'pipeline__note').map(text);
      const plural = count === 1 ? '' : 's';
      assert.deepEqual(notes, language === 'en' ? [
        `out of ${count} show${plural}`, `out of ${count} episode${plural}, ${count} hour${plural}`,
        'stored across the library', `${count} episode${plural}, 1 document`, `${count} term${plural}, ${count} guide${plural}`, `${count} lesson${plural} planned`,
      ] : [
        `${count} program içinden`, `${count} bölüm içinden, ${count} saat`, 'kütüphanede kayıtlı', `${count} bölüm, 1 belge`, `${count} terim, ${count} rehber`, `${count} ders planlı`,
      ]);
      if (language === 'en') {
        assert.match(text(main), /0 of 1 lesson complete/);
        assert.match(text(main), /1 minute left to read/);
      }
    }
  }
});

test('dashboard dates describe newest content rather than assembly time', () => {
  const { KB, routes, h } = setup(['31-pano.js']);
  KB.data.as_of = '2026-10-30';
  KB.data.stats = { shows: 0, terms: 0, guides: 0 };
  KB.progress.summary = () => ({ total: 0 }); KB.progress.next = () => null; KB.progress.persisted = true;
  for (const language of ['en', 'tr']) {
    KB.language = language;
    const main = h('main'); routes.get('pano').render(main);
    assert.match(text(main), language === 'en' ? /Newest content date: 2026-10-30/ : /En yeni içerik tarihi: 2026-10-30/);
    assert.doesNotMatch(text(main), /Last build:|Son derleme:/);
  }
});

test('English lesson can retain Turkish bibliography annotations with explicit metadata language', () => {
  const { KB, routes, h } = setup(['32-ders.js']);
  KB.extLink = (_, label) => h('a', null, label);
  KB.data.lessons.source = { id: 'source', title: 'English lesson', contentLanguage: 'en', source_metadata_lang: 'tr', sources: [{ title: 'Türkçe kaynak açıklaması', section: 'İlgili bölüm', url: 'https://example.com' }] };
  for (const language of ['en', 'tr']) {
    KB.language = language;
    const main = h('main'); routes.get('ders-').render(main, 'source');
    const citation = find(main, (x) => x.tag === 'a' && text(x) === 'Türkçe kaynak açıklaması');
    assert.equal(effectiveLanguage(main, citation), 'tr');
    assert.equal(find(main, (x) => x.tag === 'article').attrs.lang, 'en');
    assert.equal(effectiveLanguage(main, find(main, (x) => x.tag === 'h2' && /Sources|Kaynaklar/.test(text(x)))), language);
  }
});


test('invalid bibliography language falls back to actual prose language', () => {
  const { KB, routes, h } = setup(['32-ders.js']); KB.extLink = (_, label) => h('a', null, label);
  for (const invalid of ['fr', null, ['tr'], true]) {
    KB.data.lessons.source = { id: 'source', title: 'Lesson', contentLanguage: 'en', source_metadata_lang: invalid, sources: [{ title: 'Source', section: 'Section' }] };
    const main = h('main'); routes.get('ders-').render(main, 'source');
    assert.equal(effectiveLanguage(main, find(main, (x) => x.tag === 'a' && text(x) === 'Source')), 'en');
  }
});


test('Turkish prose can carry English bibliography annotations independently', () => {
  const { KB, routes, h } = setup(['32-ders.js']); KB.extLink = (_, label) => h('a', null, label);
  KB.data.lessons.source = { id: 'source', title: 'Türkçe ders', contentLanguage: 'tr', source_metadata_lang: 'en', sources: [{ title: 'English annotation', section: 'English section' }] };
  for (const language of ['en', 'tr']) {
    KB.language = language; const main = h('main'); routes.get('ders-').render(main, 'source');
    assert.equal(effectiveLanguage(main, find(main, (x) => x.tag === 'a' && text(x) === 'English annotation')), 'en');
    assert.equal(find(main, (x) => x.tag === 'article').attrs.lang, 'tr');
  }
});


test('dashboard transcript station describes the global library count when selection differs', () => {
  const { KB, routes, h } = setup(['31-pano.js']);
  KB.progress.summary = () => ({ total: 0 });
  KB.progress.next = () => null; KB.progress.persisted = true;
  KB.data.stats = { shows_with_feed: 1, shows: 1, selected: 2, episodes: 10, selected_hours: 3, transcripts: 7, mined_episodes: 0, mined_documents: 0, notes: 0, terms: 0, guides: 0, lessons_written: 0, lessons_planned: 0 };
  KB.data.episodes = [{ id: 'selected-with-text', transcript: true }, { id: 'selected-without-text', transcript: false }];
  for (const language of ['en', 'tr']) {
    KB.language = language;
    const main = h('main'); routes.get('pano').render(main);
    const station = find(main, (node) => node.tag === 'li' && node.children.some((child) => child?.attrs?.class === 'pipeline__label' && text(child) === (language === 'en' ? 'Transcript' : 'Transkript')));
    assert.ok(station, 'the transcript station is present');
    assert.equal(text(find(station, (node) => node.attrs.class === 'pipeline__count')), '7');
    assert.equal(text(find(station, (node) => node.attrs.class === 'pipeline__note')), language === 'en' ? 'stored across the library' : 'kütüphanede kayıtlı');
  }
});
