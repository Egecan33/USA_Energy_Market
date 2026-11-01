// Kanıt: mined claims, numbers and predictions. Every item cites its source, and the page says
// how many items it holds against how many exist.
(function () {
  'use strict';

  const KB = window.KB;
  const { h, fmt } = KB;

  const PAGE = 30;
  const KINDS = { claim: 'İddia', number: 'Sayı', prediction: 'Tahmin' };
  const CONFIDENCE = { high: 'Yüksek', medium: 'Orta', low: 'Düşük' };

  const state = { kind: '', pillar: '', confidence: '', text: '', page: 0 };
  const folded = new WeakMap();

  function hay(item) {
    if (!folded.has(item)) folded.set(item, KB.fold(`${item.text} ${item.source_title} ${item.citation}`));
    return folded.get(item);
  }

  function matches(items) {
    const words = KB.tokens(state.text);
    return items.filter((item) => {
      if (!item) return false;
      if (state.kind && item.kind !== state.kind) return false;
      if (state.confidence && item.confidence !== state.confidence) return false;
      if (state.pillar && !(Array.isArray(item.pillars) && item.pillars.includes(state.pillar))) return false;
      return words.every((word) => hay(item).includes(word));
    });
  }

  function sourceLink(item) {
    const label = item.source_title || item.source || '';
    const known = KB.idx.document.has(item.source) || KB.idx.episode.has(item.source) || KB.idx.show.has(item.source);
    return known ? h('a', { href: `#kaynak-${item.source}`, lang: 'en' }, label) : h('span', { lang: 'en' }, label);
  }

  function row(item) {
    return h('li', { class: 'row' },
      h('p', { class: 'evidence__text', lang: 'en' }, item.text || ''),
      h('p', { class: 'evidence__source' },
        h('span', { class: 'muted' }, 'Kaynak: '),
        sourceLink(item),
        item.citation ? h('span', { class: 'muted', lang: 'en' }, ` (${item.citation})`) : null),
      KB.ui.facts([
        ['Tür', KINDS[item.kind] || item.kind],
        ['Güven', CONFIDENCE[item.confidence] || item.confidence],
        ['Tarih', fmt.date(item.as_of)],
        ['Konu', KB.ui.pillarList(item.pillars)],
      ]));
  }

  function totalsLine() {
    const { totals, shown } = KB.data.evidence;
    const total = totals.claims + totals.numbers + totals.predictions;
    const held = shown.claims + shown.numbers + shown.predictions;
    const parts = `${fmt.int(totals.claims)} iddia, ${fmt.int(totals.numbers)} sayı, ${fmt.int(totals.predictions)} tahmin`;
    if (held < total) {
      return `Bilgi tabanında toplam ${fmt.int(total)} kanıt var: ${parts}. Dosya boyutu sınırı yüzünden sayfada en değerli ${fmt.int(held)} tanesi duruyor.`;
    }
    return `Bilgi tabanında toplam ${fmt.int(total)} kanıt var: ${parts}.`;
  }

  KB.route('kanit', {
    nav: 'kanit',
    title: 'Kanıt',
    render(main) {
      const { items } = KB.data.evidence;
      const sheet = h('div', { class: 'sheet' },
        KB.ui.pageHead('Kanıt', 'Kaynaklardan çıkarılan iddialar, sayılar ve tahminler. Bir alıntı birinin bunu söylediğini kanıtlar, doğru olduğunu değil.'));
      main.append(sheet);
      if (!items.length) {
        sheet.append(KB.ui.empty({
          title: 'Henüz kanıt yok',
          text: 'Madencilik tamamlanan kaynak olmadığı için liste boş.',
          how: 'kb mined todo sıradaki kaynakları gösterir. data/mined/ doldukça kanıtlar bir sonraki derlemede burada görünür.',
        }));
        return;
      }
      const results = h('div', { 'aria-live': 'polite' });
      const countLine = h('p', { class: 'muted count-line num' });
      const draw = () => {
        const found = matches(items);
        const pages = Math.max(1, Math.ceil(found.length / PAGE));
        state.page = Math.min(state.page, pages - 1);
        const start = state.page * PAGE;
        countLine.textContent = `${fmt.int(items.length)} kanıttan ${fmt.int(found.length)} tanesi gösteriliyor`;
        results.replaceChildren(
          found.length ? h('ul', { class: 'rows' }, found.slice(start, start + PAGE).map(row))
            : KB.ui.empty({ title: 'Eşleşen kanıt yok', text: 'Süzgeçleri gevşet ya da başka bir yazım dene.' }),
          found.length > PAGE ? KB.ui.pager({
            page: state.page,
            size: PAGE,
            total: found.length,
            onPage: (page) => {
              state.page = page;
              draw();
              sheet.scrollIntoView();
            },
          }) : null,
        );
      };
      const refilter = () => {
        state.page = 0;
        draw();
      };
      const option = (key, label, values) => KB.ui.select({
        label,
        value: state[key],
        options: [{ value: '', label: 'Hepsi' }, ...values],
        onChange: (value) => {
          state[key] = value;
          refilter();
        },
      });
      sheet.append(
        h('p', { class: 'read-text' }, totalsLine()),
        h('div', { class: 'filters' },
          KB.ui.textField({
            label: 'Kanıtlarda ara',
            placeholder: 'Sözcük veya kaynak adı',
            value: state.text,
            onInput: (value) => {
              state.text = value;
              refilter();
            },
          }),
          option('kind', 'Tür', Object.entries(KINDS).map(([value, label]) => ({ value, label }))),
          option('pillar', 'Konu', KB.data.pillars.map((pillar) => ({ value: pillar.id, label: pillar.name }))),
          option('confidence', 'Güven', Object.entries(CONFIDENCE).map(([value, label]) => ({ value, label })))),
        countLine,
        results,
      );
      draw();
    },
  });
})();
