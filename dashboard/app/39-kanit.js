// Kanıt: mined claims, numbers and predictions. Every item cites its source, and the page says
// how many items it holds against how many exist.
(function () {
  'use strict';

  const KB = window.KB;
  const { h, fmt } = KB;

  const PAGE = 30;
  const KINDS = () => ({ claim: KB.t('view.claim'), number: KB.t('view.number'), prediction: KB.t('view.prediction') });
  const CONFIDENCE = () => ({ high: KB.t('view.high'), medium: KB.t('view.medium'), low: KB.t('view.low') });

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
        h('span', { class: 'muted' }, KB.t('view.source.2')),
        sourceLink(item),
        item.citation ? h('span', { class: 'muted', lang: 'en' }, ` (${item.citation})`) : null),
      KB.ui.facts([
        [KB.t('view.type'), KINDS()[item.kind] || item.kind],
        [KB.t('view.confidence'), CONFIDENCE()[item.confidence] || item.confidence],
        [KB.t('view.date'), fmt.date(item.as_of)],
        [KB.t('view.topic'), KB.ui.pillarList(item.pillars)],
      ]));
  }

  function totalsLine() {
    const { totals, shown } = KB.data.evidence;
    const total = totals.claims + totals.numbers + totals.predictions;
    const held = shown.claims + shown.numbers + shown.predictions;
    const parts = KB.t('view.evidence.parts', { claims: fmt.int(totals.claims), numbers: fmt.int(totals.numbers), predictions: fmt.int(totals.predictions) });
    if (held < total) {
      return KB.t('view.evidence.limited', { total: fmt.int(total), parts, held: fmt.int(held) });
    }
    return KB.t('view.evidence.total', { total: fmt.int(total), parts });
  }

  KB.route('kanit', {
    nav: 'kanit',
    title: () => KB.t('view.evidence'),
    render(main) {
      const { items } = KB.data.evidence;
      const sheet = h('div', { class: 'sheet' },
        KB.ui.pageHead(KB.t('view.evidence'), KB.t('view.claims.numbers.and.predictions.extracted.from.sources.a.quotation.show')));
      main.append(sheet);
      if (!items.length) {
        sheet.append(KB.ui.empty({
          title: KB.t('view.no.evidence.yet'),
          text: KB.t('view.the.list.is.empty.because.no.sources.have.been.mined.yet'),
          how: KB.t('view.kb.mined.todo.lists.the.next.sources.extractions.in.data.mined.appear.'),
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
        countLine.textContent = KB.t('view.evidence.count', { shown: fmt.int(found.length), total: fmt.int(items.length) });
        results.replaceChildren(
          found.length ? h('ul', { class: 'rows' }, found.slice(start, start + PAGE).map(row))
            : KB.ui.empty({ title: KB.t('view.no.matching.evidence'), text: KB.t('view.broaden.the.filters.or.try.another.spelling') }),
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
        options: [{ value: '', label: KB.t('view.all') }, ...values],
        onChange: (value) => {
          state[key] = value;
          refilter();
        },
      });
      sheet.append(
        h('p', { class: 'read-text' }, totalsLine()),
        h('div', { class: 'filters' },
          KB.ui.textField({
            label: KB.t('view.search.evidence'),
            placeholder: KB.t('view.word.or.source.name'),
            value: state.text,
            onInput: (value) => {
              state.text = value;
              refilter();
            },
          }),
          option('kind', KB.t('view.type'), Object.entries(KINDS()).map(([value, label]) => ({ value, label }))),
          option('pillar', KB.t('view.topic'), KB.data.pillars.map((pillar) => ({ value: pillar.id, label: pillar.name }))),
          option('confidence', KB.t('view.confidence'), Object.entries(CONFIDENCE()).map(([value, label]) => ({ value, label })))),
        countLine,
        results,
      );
      draw();
    },
  });
})();
