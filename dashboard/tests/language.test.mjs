import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, existsSync } from 'node:fs';
import vm from 'node:vm';

function runtime(stored, blocked = false) {
  const writes = new Map();
  const listeners = new Map();
  const root = { lang: '', setAttribute(k,v) { this[k] = v; } };
  const window = {
    addEventListener: (name, fn) => listeners.set(name, fn),
    localStorage: {
      getItem() { if (blocked) throw Error('blocked'); return stored; },
      setItem(k, v) { if (blocked) throw Error('blocked'); writes.set(k,v); },
    },
  };
  const document = { documentElement: root, getElementById: () => null };
  const context = vm.createContext({ window, document, URL });
  for (const file of ['00-core.js', '01-language.js', '01-text.js', '02-data.js']) {
    const path = new URL(`../app/${file}`, import.meta.url);
    if (existsSync(path)) vm.runInContext(readFileSync(path, 'utf8'), context);
  }
  return { KB: window.KB, root, writes, listeners, document };
}
const plain = (value) => JSON.parse(JSON.stringify(value));

for (const value of [null, '', 'fr', 'TR', 'undefined']) {
  test(`missing/invalid language ${value} defaults to English`, () => {
    const { KB, root } = runtime(value);
    assert.equal(KB.language, 'en');
    assert.equal(root.lang, 'en');
  });
}
test('persisted Turkish and blocked storage both switch safely', () => {
  const stored = runtime('tr');
  assert.equal(stored.KB.language, 'tr');
  assert.equal(stored.KB.setLanguage('en'), true);
  assert.equal(stored.writes.get('kb-lang'), 'en');
  const blocked = runtime(null, true);
  assert.equal(blocked.KB.language, 'en');
  assert.equal(blocked.KB.setLanguage('tr'), true);
  assert.equal(blocked.root.lang, 'tr');
  assert.equal(blocked.KB.setLanguage('fr'), false);
  assert.equal(blocked.KB.language, 'tr');
});
test('messages interpolate once as text and fall back to English', () => {
  const { KB } = runtime('tr');
  KB.addMessages({ en: { test: 'Read {name}: {n}', only: 'English' }, tr: { test: '{name} oku: {n}' } });
  assert.equal(KB.t('test', {name:'<img src=x onerror=1>{n}', n:3}), '<img src=x onerror=1>{n} oku: 3');
  assert.equal(KB.t('only'), 'English');
  assert.equal(KB.t('missing'), 'missing');
  assert.equal(KB.t('test', {}), '{name} oku: {n}');
});

const raw = {
  pillars: [{ id:'grid-fundamentals', name:'Grid fundamentals' }],
  tracks: [{ id:'track', title:'Prices', title_tr:'Fiyatlar', lessons:[{id:'one',title:'Price',title_tr:'Fiyat',minutes:20},{id:'two',title:'Other'},{id:'planned',title:'Planned'}] }],
  lessons: {
    one: { id:'one', en:{id:'one',title:'Price',html:'<p>English</p>',status:'taslak',quiz:[{answer:1}]}, tr:{id:'one',title:'Fiyat',html:'<p>Türkçe</p>',status:'taslak',quiz:[{answer:1}]} },
    two: { id:'two', en:{title:'Empty',html:'  '}, tr:{id:'two',title:'Diğer',html:'<p>İçerik</p>',status:'taslak'} },
    planned: {id:'planned',en:null,tr:null},
  },
  labs: [{id:'lab',title:'Dispatch',title_tr:'Dağıtım',summary:'English',summary_tr:'Türkçe'}],
};
test('projection chooses requested prose, labels and unique IDs without mutating canonical data', () => {
  const { KB } = runtime();
  const before = JSON.stringify(raw);
  const en = KB.projectData(raw, 'en');
  const tr = KB.projectData(raw, 'tr');
  assert.equal(en.lessons.one.html, '<p>English</p>');
  assert.equal(en.lessons.one.contentLanguage,'en');
  assert.equal(en.lessons.one.isFallback,false);
  assert.equal(tr.lessons.one.html,'<p>Türkçe</p>');
  assert.equal(tr.lessons.one.contentLanguage,'tr');
  assert.equal(tr.tracks[0].title,'Fiyatlar');
  assert.equal(tr.tracks[0].lessons[0].title,'Fiyat');
  assert.equal(en.pillars[0].name,'Grid fundamentals');
  assert.equal(tr.pillars[0].name,'Şebeke temelleri');
  assert.equal(tr.labs[0].title,'Dağıtım');
  assert.equal(tr.labs[0].summary,'Türkçe');
  assert.equal(en.lessons.planned,undefined);
  assert.deepEqual(Object.keys(en.lessons),['one','two']);
  assert.equal(JSON.stringify(raw), before);
  tr.tracks[0].lessons[0].title='changed';
  tr.lessons.one.quiz[0].answer=0;
  assert.equal(JSON.stringify(raw),before);
});
test('missing or empty translation falls back with accurate metadata; absent versions remain planned', () => {
  const { KB } = runtime();
  const en=KB.projectData(raw,'en');
  assert.equal(en.lessons.two.contentLanguage,'tr');
  assert.equal(en.lessons.two.isFallback,true);
  assert.equal(en.lessons.two.title,'Diğer');
  assert.equal(en.lessons.two.status,'taslak');
  assert.equal(en.tracks[0].lessons[2].status,'plan');
});
test('load and repeated switches rebuild indexes but retain canonical data, stable IDs and state', async () => {
  const { KB, document }=runtime();
  document.getElementById=()=>({textContent:JSON.stringify(raw)});
  await KB.loadData();
  const before=JSON.stringify(KB.rawData);
  const observed=[];
  KB.on('language',()=>observed.push(KB.language));
  let refreshed=0;
  KB.shell={refreshLanguage:()=>refreshed++};
  KB.search={invalidate:({keepQuery})=>assert.equal(keepQuery,true)};
  KB.refreshView=({reason,focus})=>{assert.equal(reason,'language');assert.equal(focus,false);};
  KB.progress={sentinel:true};
  assert.equal(KB.idx.course[0].title,'Price');
  KB.setLanguage('tr');
  assert.equal(KB.idx.course[0].title,'Fiyat');
  assert.equal(KB.idx.course[0].code,'1.1');
  KB.setLanguage('en');
  assert.equal(KB.idx.course[0].title,'Price');
  assert.equal(KB.progress.sentinel,true);
  assert.equal(JSON.stringify(KB.rawData),before);
  assert.deepEqual(observed,['tr','en']);
  assert.equal(refreshed,2);
  assert.equal(KB.setLanguage('en'),false);
});
test('captured formatter functions follow the active locale', () => {
  const {KB}=runtime();
  const {num,date,compact}=KB.fmt;
  assert.equal(num(1234.5,2),'1,234.50');
  assert.equal(date('2026-11-02'),'November 2, 2026');
  assert.equal(compact(350000),'350k');
  KB.setLanguage('tr');
  assert.equal(num(1234.5,2),'1.234,50');
  assert.equal(date('2026-11-02'),'2 Kasım 2026');
  assert.equal(compact(350000),'350 bin');
});

test('asynchronous decoding completes before selected data/indexes are installed', async () => {
  const { KB, document }=runtime();
  document.getElementById=()=>({textContent:'{"encoding":"test"}'});
  let release;
  KB.decodeData=()=>new Promise((resolve)=>{release=resolve;});
  const loaded=KB.loadData();
  assert.equal(KB.idx,undefined);
  release(raw);
  await loaded;
  assert.equal(KB.idx.course[0].id,'one');
  assert.equal(KB.data.lessons.one.html,'<p>English</p>');
});
test('corrupt transport shows a localized data error and remains switchable', async () => {
  const {KB,document}=runtime();
  document.getElementById=()=>({textContent:'{"encoding":"corrupt"}'});
  KB.decodeData=async()=>{throw Error('corrupt');};
  await KB.loadData();
  assert.equal(KB.dataProblem,'The data block could not be read.');
  assert.deepEqual(plain(KB.data.lessons),{});
  KB.setLanguage('tr');
  assert.equal(KB.dataProblem,'Veri bloğu okunamadı.');
});
