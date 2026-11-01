// Rehberler: the field guides, read as they are, in English.
(function () {
  'use strict';

  const KB = window.KB;
  const { h, fmt } = KB;

  const NOTE = 'Rehberler kaynak metindir ve İngilizcedir. Türkçe anlatım derslerde.';

  KB.route('rehberler', {
    nav: 'rehberler',
    title: 'Rehberler',
    render(main) {
      const guides = KB.data.guides.filter((guide) => guide && guide.id)
        .sort((a, b) => KB.compare(a.title, b.title));
      const sheet = h('div', { class: 'sheet' }, KB.ui.pageHead('Rehberler', NOTE));
      main.append(sheet);
      if (!guides.length) {
        sheet.append(KB.ui.empty({
          title: 'Rehber yok',
          text: 'Saha rehberleri henüz derlenmedi.',
          how: 'vault/70 Field Guides/ altındaki notlar kb dashboard build ile buraya gelir.',
        }));
        return;
      }
      sheet.append(h('ul', { class: 'rows' }, guides.map((guide) => h('li', { class: 'row' },
        h('h2', { class: 'row__title', lang: 'en' }, h('a', { href: `#rehber-${guide.id}` }, guide.title)),
        KB.ui.facts([
          ['Konu', KB.ui.pillarList(guide.pillars)],
          ['Tarih', fmt.date(guide.as_of)],
        ])))));
    },
  });

  KB.routePrefix('rehber-', {
    nav: 'rehberler',
    title: 'Rehber',
    render(main, id) {
      const guide = KB.idx.guide.get(id);
      if (!guide) {
        main.append(h('div', { class: 'sheet' }, KB.ui.empty({
          title: 'Bu rehber yok',
          page: true,
          text: 'Listede bu adla bir rehber bulunamadı.',
          action: h('a', { class: 'btn', href: '#rehberler' }, 'Rehberlere dön'),
        })));
        return null;
      }
      KB.setTitle(guide.title);
      const body = h('div', { class: 'prose prose--source', lang: 'en' });
      const grid = h('div', { class: 'read-grid' },
        h('article', { class: 'lesson' },
          h('p', { class: 'lesson-where' }, h('a', { href: '#rehberler' }, 'Rehberler')),
          h('h1', { lang: 'en' }, guide.title),
          KB.ui.facts([
            ['Dil', 'İngilizce kaynak metin'],
            ['Konu', KB.ui.pillarList(guide.pillars)],
            ['Tarih', fmt.date(guide.as_of)],
          ]),
          body));
      main.append(h('div', { class: 'sheet' }, grid));
      const stopProse = KB.prose.fill(body, guide.html);
      const toc = KB.ui.toc(Array.isArray(guide.headings) ? guide.headings : [], body);
      if (toc.element) grid.append(toc.element);
      return () => {
        stopProse();
        toc.destroy();
      };
    },
  });
})();
