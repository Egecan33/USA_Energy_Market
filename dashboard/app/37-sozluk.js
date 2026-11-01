// Sözlük: searchable terms with their Turkish equivalents, and one page per term.
(function () {
  'use strict';

  const KB = window.KB;
  const { h, fmt } = KB;

  const PAGE = 50;
  const filters = { text: '', pillar: '', page: 0 };
  let sorted = null;
  KB.on('language', () => { sorted = null; });

  function allTerms() {
    if (!sorted) {
      sorted = KB.data.terms.filter((term) => term && term.id).map((term) => ({
        term,
        hay: KB.fold([term.name, term.tr, ...(Array.isArray(term.aliases) ? term.aliases : [])].join(' ')),
      })).sort((a, b) => KB.compare(a.term.name, b.term.name));
    }
    return sorted;
  }

  function matches() {
    const words = KB.tokens(filters.text);
    return allTerms().filter(({ term, hay }) => {
      if (filters.pillar && !(Array.isArray(term.pillars) && term.pillars.includes(filters.pillar))) return false;
      return words.every((word) => hay.includes(word));
    });
  }

  const definitionOf = (term) => term.definition || '';

  function row(term) {
    return h('li', { class: 'row row--tight' },
      h('h2', { class: 'row__title', lang: 'en' }, h('a', { href: `#terim-${term.id}` }, term.name)),
      term.tr ? h('p', { class: 'term-tr', lang: 'tr' }, term.tr) : null,
      definitionOf(term) ? h('p', { class: 'muted', lang: term.definition_lang || 'en' }, definitionOf(term)) : null);
  }

  KB.route('sozluk', {
    nav: 'sozluk',
    title: () => KB.t('view.glossary'),
    render(main) {
      const sheet = h('div', { class: 'sheet' },
        KB.ui.pageHead(KB.t('view.glossary'), KB.t('view.us.terms.retain.their.english.names.turkish.equivalents.appear.alongsi')));
      main.append(sheet);
      if (!KB.data.terms.length) {
        sheet.append(KB.ui.empty({
          title: KB.t('view.the.glossary.is.empty'),
          text: KB.t('view.terms.have.not.been.built.yet'),
          how: KB.t('view.add.terms.to.registry.taxonomy.yaml.or.registry.shards.taxonomy.to.pop'),
        }));
        return;
      }
      const results = h('div', { 'aria-live': 'polite' });
      const draw = () => {
        const found = matches();
        const pages = Math.max(1, Math.ceil(found.length / PAGE));
        filters.page = Math.min(filters.page, pages - 1);
        const start = filters.page * PAGE;
        results.replaceChildren(
          found.length ? h('ul', { class: 'rows' }, found.slice(start, start + PAGE).map(({ term }) => row(term)))
            : KB.ui.empty({ title: KB.t('view.no.matching.terms'), text: KB.t('view.try.another.spelling.or.remove.the.topic.filter') }),
          found.length > PAGE ? KB.ui.pager({
            page: filters.page,
            size: PAGE,
            total: found.length,
            onPage: (page) => {
              filters.page = page;
              draw();
              sheet.scrollIntoView();
            },
          }) : null,
        );
      };
      sheet.append(
        h('div', { class: 'filters' },
          KB.ui.textField({
            label: KB.t('view.search.terms'),
            placeholder: KB.t('view.lmp.uplift.capacity'),
            value: filters.text,
            onInput: (value) => {
              filters.text = value;
              filters.page = 0;
              draw();
            },
          }),
          KB.ui.select({
            label: KB.t('view.topic'),
            value: filters.pillar,
            options: [{ value: '', label: KB.t('view.all.topics') }, ...KB.data.pillars.map((pillar) => ({ value: pillar.id, label: pillar.name }))],
            onChange: (value) => {
              filters.pillar = value;
              filters.page = 0;
              draw();
            },
          })),
        h('p', { class: 'muted count-line num' }, KB.t('view.glossary.count', { count: fmt.int(KB.data.terms.length) })),
        results,
      );
      draw();
    },
  });

  KB.routePrefix('terim-', {
    nav: 'sozluk',
    title: () => KB.t('view.term'),
    render(main, id) {
      const term = KB.idx.term.get(id);
      if (!term) {
        main.append(h('div', { class: 'sheet' }, KB.ui.empty({
          title: KB.t('view.term.not.found'),
          page: true,
          text: KB.t('view.no.term.with.this.name.was.found.in.the.glossary'),
          action: h('a', { class: 'btn', href: '#sozluk' }, KB.t('view.back.to.glossary')),
        })));
        return;
      }
      KB.setTitle(term.name);
      const aliases = Array.isArray(term.aliases) ? term.aliases.filter(Boolean) : [];
      const definition = definitionOf(term);
      main.append(h('div', { class: 'sheet' },
        h('article', { class: 'read-column' },
          h('p', { class: 'lesson-where' }, h('a', { href: '#sozluk' }, KB.t('view.glossary'))),
          h('h1', { lang: 'en' }, term.name),
          term.tr ? h('p', { class: 'lede', lang: 'tr' }, term.tr) : null,
          definition ? h('p', { class: 'term-definition', lang: term.definition_lang || 'en' }, definition)
            : h('p', { class: 'muted' }, KB.t('view.no.definition.has.been.written.for.this.term.yet.definitions.come.from')),
          KB.ui.facts([
            [KB.t('view.aliases'), aliases.join(', ')],
            [KB.t('view.topic'), KB.ui.pillarList(term.pillars)],
          ]))));
    },
  });
})();
