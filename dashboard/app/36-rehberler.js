// Rehberler: the field guides, read as they are, in English.
(function () {
  'use strict';

  const KB = window.KB;
  const { h, fmt } = KB;

  const NOTE = () => KB.t('view.field.guides.are.source.texts.in.english.lessons.offer.the.teaching.ma');

  KB.route('rehberler', {
    nav: 'rehberler',
    title: () => KB.t('view.field.guides'),
    render(main) {
      const guides = KB.data.guides.filter((guide) => guide && guide.id)
        .sort((a, b) => KB.compare(a.title, b.title));
      const sheet = h('div', { class: 'sheet' }, KB.ui.pageHead(KB.t('view.field.guides'), NOTE()));
      main.append(sheet);
      if (!guides.length) {
        sheet.append(KB.ui.empty({
          title: KB.t('view.no.field.guides.yet'),
          text: KB.t('view.field.guides.have.not.been.built.yet'),
          how: KB.t('view.run.kb.dashboard.build.to.include.notes.from.vault.70.field.guides.her'),
        }));
        return;
      }
      sheet.append(h('ul', { class: 'rows' }, guides.map((guide) => h('li', { class: 'row' },
        h('h2', { class: 'row__title', lang: 'en' }, h('a', { href: `#rehber-${guide.id}` }, guide.title)),
        KB.ui.facts([
          [KB.t('view.topic'), KB.ui.pillarList(guide.pillars)],
          [KB.t('view.date'), fmt.date(guide.as_of)],
        ])))));
    },
  });

  KB.routePrefix('rehber-', {
    nav: 'rehberler',
    title: () => KB.t('view.field.guide'),
    render(main, id) {
      const guide = KB.idx.guide.get(id);
      if (!guide) {
        main.append(h('div', { class: 'sheet' }, KB.ui.empty({
          title: KB.t('view.field.guide.not.found'),
          page: true,
          text: KB.t('view.no.field.guide.with.this.name.was.found'),
          action: h('a', { class: 'btn', href: '#rehberler' }, KB.t('view.back.to.field.guides')),
        })));
        return null;
      }
      KB.setTitle(guide.title);
      const body = h('div', { class: 'prose prose--source', lang: 'en' });
      const grid = h('div', { class: 'read-grid' },
        h('article', { class: 'lesson' },
          h('p', { class: 'lesson-where' }, h('a', { href: '#rehberler' }, KB.t('view.field.guides'))),
          h('h1', { lang: 'en' }, guide.title),
          KB.ui.facts([
            [KB.t('view.language'), KB.t('view.english.source.text')],
            [KB.t('view.topic'), KB.ui.pillarList(guide.pillars)],
            [KB.t('view.date'), fmt.date(guide.as_of)],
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
