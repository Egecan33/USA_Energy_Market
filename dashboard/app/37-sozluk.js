// Sözlük: searchable terms with their Turkish equivalents, and one page per term.
(function () {
  'use strict';

  const KB = window.KB;
  const { h, fmt } = KB;

  const PAGE = 50;
  const filters = { text: '', pillar: '', page: 0 };
  let sorted = null;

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
      term.tr ? h('p', { class: 'term-tr' }, term.tr) : null,
      definitionOf(term) ? h('p', { class: 'muted', lang: 'en' }, definitionOf(term)) : null);
  }

  KB.route('sozluk', {
    nav: 'sozluk',
    title: 'Sözlük',
    render(main) {
      const sheet = h('div', { class: 'sheet' },
        KB.ui.pageHead('Sözlük', 'ABD terimleri İngilizce kalır. Türkçe karşılığı varsa yanında yazar. Tanımlar kaynak dilindedir.'));
      main.append(sheet);
      if (!KB.data.terms.length) {
        sheet.append(KB.ui.empty({
          title: 'Sözlük boş',
          text: 'Terimler henüz derlenmedi.',
          how: 'registry/taxonomy.yaml veya registry/shards/taxonomy/ dolunca terimler buraya gelir.',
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
            : KB.ui.empty({ title: 'Eşleşen terim yok', text: 'Başka bir yazım dene ya da konu süzgecini kaldır.' }),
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
            label: 'Terim ara',
            placeholder: 'LMP, uplift, kapasite',
            value: filters.text,
            onInput: (value) => {
              filters.text = value;
              filters.page = 0;
              draw();
            },
          }),
          KB.ui.select({
            label: 'Konu',
            value: filters.pillar,
            options: [{ value: '', label: 'Bütün konular' }, ...KB.data.pillars.map((pillar) => ({ value: pillar.id, label: pillar.name }))],
            onChange: (value) => {
              filters.pillar = value;
              filters.page = 0;
              draw();
            },
          })),
        h('p', { class: 'muted count-line num' }, `${fmt.int(KB.data.terms.length)} terim`),
        results,
      );
      draw();
    },
  });

  KB.routePrefix('terim-', {
    nav: 'sozluk',
    title: 'Terim',
    render(main, id) {
      const term = KB.idx.term.get(id);
      if (!term) {
        main.append(h('div', { class: 'sheet' }, KB.ui.empty({
          title: 'Bu terim yok',
          page: true,
          text: 'Sözlükte bu adla bir terim bulunamadı.',
          action: h('a', { class: 'btn', href: '#sozluk' }, 'Sözlüğe dön'),
        })));
        return;
      }
      KB.setTitle(term.name);
      const aliases = Array.isArray(term.aliases) ? term.aliases.filter(Boolean) : [];
      const definition = definitionOf(term);
      main.append(h('div', { class: 'sheet' },
        h('article', { class: 'read-column' },
          h('p', { class: 'lesson-where' }, h('a', { href: '#sozluk' }, 'Sözlük')),
          h('h1', { lang: 'en' }, term.name),
          term.tr ? h('p', { class: 'lede' }, term.tr) : null,
          definition ? h('p', { class: 'term-definition', lang: 'en' }, definition)
            : h('p', { class: 'muted' }, 'Bu terimin tanımı henüz yazılmadı. Tanım taksonomi kaydından gelir.'),
          KB.ui.facts([
            ['Diğer adlar', aliases.join(', ')],
            ['Konu', KB.ui.pillarList(term.pillars)],
          ]))));
    },
  });
})();
