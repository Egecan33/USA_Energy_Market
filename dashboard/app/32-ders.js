// Ders: one lesson, or its plan when the text is not written yet.
(function () {
  'use strict';

  const KB = window.KB;
  const { h, fmt } = KB;

  const STATUS_NOTE = () => ({
    taslak: KB.t('view.draft.formulas.and.examples.have.not.yet.been.checked.against.primary.'),
    dogrulandi: KB.t('view.verified.formulas.and.examples.have.been.checked.against.primary.docum'),
  });

  function trackLine(meta) {
    if (!meta) return null;
    return h('p', { class: 'lesson-where', lang: KB.language },
      h('a', { href: '#pano' }, meta.track.title),
      KB.t('view.lesson.position', { position: fmt.int(meta.position + 1), total: fmt.int(meta.track.lessons.length) }));
  }

  function pager(id) {
    const { previous, next } = KB.courseNeighbours(id);
    if (!previous && !next) return null;
    return h('nav', { class: 'lesson-pager', lang: KB.language, 'aria-label': KB.t('view.previous.and.next.lessons') },
      previous ? h('a', { href: `#ders-${previous.id}` }, h('span', null, KB.t('view.previous.lesson')), previous.title) : h('span'),
      next ? h('a', { href: `#ders-${next.id}` }, h('span', null, KB.t('view.next.lesson.3')), next.title) : h('span'));
  }

  function planned(main, meta) {
    KB.shell.setTrack(meta.track, meta.id);
    const labs = (meta.labs || []).map((labId) => {
      const lab = KB.idx.lab.get(labId);
      return h('li', null, h('a', { href: `#lab-${labId}` }, lab && lab.title ? lab.title : labId));
    });
    main.append(h('div', { class: 'sheet' },
      h('article', { class: 'lesson' },
        trackLine(meta),
        h('h1', null, meta.title),
        KB.ui.facts([
          [KB.t('view.status'), KB.ui.statusName('plan')],
          [KB.t('view.duration'), meta.minutes ? KB.t('view.minutes', { count: fmt.int(meta.minutes) }) : ''],
        ]),
        KB.ui.empty({
          title: KB.t('view.this.lesson.has.not.been.written.yet'),
          text: meta.bridge || meta.track.summary || '',
          how: KB.t('view.lesson.planned.path', { language: KB.language, id: meta.id }),
        }),
        labs.length ? h('section', null, h('h2', { class: 'section-title' }, KB.t('view.this.lesson.s.lab')), h('ul', { class: 'plain-list' }, labs)) : null,
        pager(meta.id))));
  }

  function question(lesson, item, index, onAnswer) {
    const saved = KB.progress.answer(lesson.id, index);
    const answered = saved !== null;
    const correct = Number(item.answer);
    return h('fieldset', { class: 'quiz__q', lang: lesson.contentLanguage || KB.language },
      h('legend', null, `${index + 1}. `, KB.richText(item.q)),
      h('ul', { class: 'quiz__choices' }, item.choices.map((choice, c) => {
        const right = answered && c === correct;
        const wrong = answered && c === saved && c !== correct;
        return h('li', null,
          h('button', {
            class: `quiz__choice${right ? ' is-right' : ''}${wrong ? ' is-wrong' : ''}`,
            type: 'button',
            'data-focus-key': `lesson:${lesson.id}:quiz:${index}:choice:${c}`,
            disabled: answered,
            'aria-pressed': String(c === saved),
            onclick: () => onAnswer(index, c),
          },
          right || wrong ? h('span', { class: 'quiz__mark', lang: KB.language }, right ? KB.t('view.correct.answer') : KB.t('view.your.answer')) : null,
          h('span', null, KB.richText(choice))));
      })),
      answered ? h('p', { class: 'quiz__why', role: 'status', 'data-focus-key': `lesson:${lesson.id}:quiz:${index}:why` },
        h('strong', { lang: KB.language }, saved === correct ? KB.t('view.correct') : KB.t('view.incorrect')),
        KB.richText(item.why)) : null);
  }

  function quiz(lesson) {
    const items = (Array.isArray(lesson.quiz) ? lesson.quiz : [])
      .filter((item) => item && Array.isArray(item.choices) && item.choices.length);
    if (!items.length) return null;
    const box = h('section', { class: 'quiz', lang: KB.language, 'aria-labelledby': 'quiz-title' });

    const draw = () => {
      const given = items.filter((_, i) => KB.progress.answer(lesson.id, i) !== null).length;
      const right = items.filter((item, i) => KB.progress.answer(lesson.id, i) === Number(item.answer)).length;
      box.replaceChildren(
        h('h2', { id: 'quiz-title' }, KB.t('view.test.yourself')),
        ...items.map((item, i) => question(lesson, item, i, (index, choice) => {
          KB.progress.setAnswer(lesson.id, index, choice);
          draw();
          const answers = box.querySelectorAll('.quiz__q')[index].querySelector('.quiz__why');
          if (answers) {
            answers.setAttribute('tabindex', '-1');
            answers.focus({ preventScroll: true });
          }
        })),
        given ? h('p', { class: 'quiz__score' },
          KB.t('view.quiz.score', { given: fmt.int(given), total: fmt.int(items.length), right: fmt.int(right) }),
          h('button', {
            class: 'linkish',
            type: 'button',
            'data-focus-key': `lesson:${lesson.id}:quiz:reset`,
            onclick: () => {
              KB.progress.clearAnswers(lesson.id);
              draw();
            },
          }, KB.t('view.try.again'))) : null,
      );
      KB.renderMath(box);
    };
    draw();
    return box;
  }

  function sources(lesson) {
    const items = Array.isArray(lesson.sources) ? lesson.sources : [];
    if (!items.length) return null;
    const metadataLanguage = ['en', 'tr'].includes(lesson.source_metadata_lang)
      ? lesson.source_metadata_lang : lesson.contentLanguage || KB.language;
    return h('section', { class: 'sources', lang: KB.language },
      h('h2', null, KB.t('view.sources')),
      h('ol', null, items.map((source) => h('li', { lang: source.contentLanguage || source.lang || metadataLanguage },
        KB.extLink(source.url, source.title || source.url || ''),
        source.section ? h('span', { class: 'sources__section' }, source.section) : null,
        source.date ? h('span', { class: 'sources__section', lang: KB.language }, fmt.date(source.date)) : null))));
  }

  // Power reaches a breaker only through every breaker before it on the feeder.
  function upstreamOpen(meta) {
    return Boolean(meta) && meta.track.lessons.slice(0, meta.position).some((lesson) => !KB.progress.isDone(lesson.id));
  }

  function finishButton(id, meta) {
    const box = h('div', { class: 'lesson-done', lang: KB.language });
    const draw = () => {
      const done = KB.progress.isDone(id);
      box.replaceChildren(
        h('button', {
          class: done ? 'btn' : 'btn btn--primary',
          type: 'button',
          'data-focus-key': `lesson:${id}:done`,
          'aria-pressed': String(done),
          onclick: () => KB.progress.setDone(id, !done),
        }, done ? KB.t('view.mark.incomplete') : KB.t('view.mark.complete')),
        done ? h('p', { role: 'status' }, upstreamOpen(meta)
          ? KB.t('view.breaker.closed.an.earlier.breaker.on.this.feeder.is.open.so.power.has.')
          : KB.t('view.breaker.closed.power.now.flows.past.this.lesson')) : null,
      );
    };
    draw();
    const stop = KB.on('progress', draw);
    return { element: box, stop };
  }

  function written(main, id, lesson, meta) {
    if (meta) KB.shell.setTrack(meta.track, id);
    const contentLanguage = lesson.contentLanguage || KB.language;
    const body = h('div', { class: 'prose', lang: contentLanguage });
    const done = finishButton(id, meta);
    const article = h('article', { class: 'lesson', lang: contentLanguage },
      trackLine(meta),
      lesson.isFallback ? h('p', { class: 'source-language', lang: KB.language, role: 'note' }, KB.t(`view.lesson.fallback.${contentLanguage}`)) : null,
      h('h1', null, lesson.title || (meta && meta.title) || id),
      KB.ui.facts([
        [KB.t('view.status'), KB.ui.statusName(lesson.status)],
        [KB.t('view.date'), fmt.date(lesson.as_of)],
        [KB.t('view.duration'), lesson.minutes ? KB.t('view.minutes', { count: fmt.int(lesson.minutes) }) : ''],
      ]),
      STATUS_NOTE()[lesson.status] ? h('p', { class: 'lesson-status', lang: KB.language }, STATUS_NOTE()[lesson.status]) : null,
      body,
      quiz(lesson),
      sources(lesson),
      done.element,
      pager(id));
    const grid = h('div', { class: 'read-grid' }, article);
    main.append(h('div', { class: 'sheet' }, grid));

    const stopProse = KB.prose.fill(body, lesson.html, { terms: true, lessonId: id });
    const toc = KB.ui.toc(Array.isArray(lesson.headings) ? lesson.headings : [], body);
    if (toc.element) grid.append(toc.element);
    return () => {
      stopProse();
      toc.destroy();
      done.stop();
    };
  }

  KB.routePrefix('ders-', {
    nav: 'pano',
    title: () => KB.t('view.lesson'),
    render(main, id) {
      const lesson = KB.data.lessons[id];
      const meta = KB.idx.lessonMeta.get(id);
      if (lesson) {
        KB.setTitle(lesson.title);
        return written(main, id, lesson, meta);
      }
      if (meta) {
        KB.setTitle(meta.title);
        return planned(main, meta);
      }
      main.append(h('div', { class: 'sheet' }, KB.ui.empty({
        title: KB.t('view.lesson.not.found'),
        page: true,
        text: KB.t('view.no.lesson.with.this.name.was.found.in.the.curriculum'),
        action: h('a', { class: 'btn', href: '#pano' }, KB.t('view.back.to.dashboard')),
      })));
      return null;
    },
  });
})();
