// Ders: one lesson, or its plan when the text is not written yet.
(function () {
  'use strict';

  const KB = window.KB;
  const { h, fmt } = KB;

  const STATUS_NOTE = {
    taslak: 'Taslak: formüller ve örnekler henüz birincil belgelerle karşılaştırılmadı.',
    dogrulandi: 'Doğrulandı: formüller ve örnekler birincil belgelerle karşılaştırıldı.',
  };

  function trackLine(meta) {
    if (!meta) return null;
    return h('p', { class: 'lesson-where' },
      h('a', { href: '#pano' }, meta.track.title),
      `, ders ${fmt.int(meta.position + 1)} / ${fmt.int(meta.track.lessons.length)}`);
  }

  function pager(id) {
    const { previous, next } = KB.courseNeighbours(id);
    if (!previous && !next) return null;
    return h('nav', { class: 'lesson-pager', 'aria-label': 'Önceki ve sonraki ders' },
      previous ? h('a', { href: `#ders-${previous.id}` }, h('span', null, 'Önceki ders'), previous.title) : h('span'),
      next ? h('a', { href: `#ders-${next.id}` }, h('span', null, 'Sonraki ders'), next.title) : h('span'));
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
          ['Durum', KB.ui.statusName('plan')],
          ['Süre', meta.minutes ? `${fmt.int(meta.minutes)} dakika` : ''],
        ]),
        KB.ui.empty({
          title: 'Bu dersin metni henüz yok',
          text: meta.bridge || meta.track.summary || '',
          how: `Metin dashboard/content/lessons/${meta.id}.md dosyasına yazılınca kb dashboard build dersi buraya koyar.`,
        }),
        labs.length ? h('section', null, h('h2', { class: 'section-title' }, 'Bu dersin laboratuvarı'), h('ul', { class: 'plain-list' }, labs)) : null,
        pager(meta.id))));
  }

  function question(lesson, item, index, onAnswer) {
    const saved = KB.progress.answer(lesson.id, index);
    const answered = saved !== null;
    const correct = Number(item.answer);
    return h('fieldset', { class: 'quiz__q' },
      h('legend', null, `${index + 1}. `, KB.richText(item.q)),
      h('ul', { class: 'quiz__choices' }, item.choices.map((choice, c) => {
        const right = answered && c === correct;
        const wrong = answered && c === saved && c !== correct;
        return h('li', null,
          h('button', {
            class: `quiz__choice${right ? ' is-right' : ''}${wrong ? ' is-wrong' : ''}`,
            type: 'button',
            disabled: answered,
            'aria-pressed': String(c === saved),
            onclick: () => onAnswer(index, c),
          },
          right || wrong ? h('span', { class: 'quiz__mark' }, right ? 'Doğru cevap' : 'Senin cevabın') : null,
          h('span', null, KB.richText(choice))));
      })),
      answered ? h('p', { class: 'quiz__why', role: 'status' },
        h('strong', null, saved === correct ? 'Doğru. ' : 'Yanlış. '),
        KB.richText(item.why)) : null);
  }

  function quiz(lesson) {
    const items = (Array.isArray(lesson.quiz) ? lesson.quiz : [])
      .filter((item) => item && Array.isArray(item.choices) && item.choices.length);
    if (!items.length) return null;
    const box = h('section', { class: 'quiz', 'aria-labelledby': 'quiz-title' });

    const draw = () => {
      const given = items.filter((_, i) => KB.progress.answer(lesson.id, i) !== null).length;
      const right = items.filter((item, i) => KB.progress.answer(lesson.id, i) === Number(item.answer)).length;
      box.replaceChildren(
        h('h2', { id: 'quiz-title' }, 'Kendini sına'),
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
          `${fmt.int(items.length)} sorunun ${fmt.int(given)} tanesini cevapladın, ${fmt.int(right)} tanesi doğru. `,
          h('button', {
            class: 'linkish',
            type: 'button',
            onclick: () => {
              KB.progress.clearAnswers(lesson.id);
              draw();
            },
          }, 'Yeniden çöz')) : null,
      );
      KB.renderMath(box);
    };
    draw();
    return box;
  }

  function sources(lesson) {
    const items = Array.isArray(lesson.sources) ? lesson.sources : [];
    if (!items.length) return null;
    return h('section', { class: 'sources' },
      h('h2', null, 'Kaynaklar'),
      h('ol', null, items.map((source) => h('li', { lang: 'en' },
        KB.extLink(source.url, source.title || source.url || ''),
        source.section ? h('span', { class: 'sources__section' }, source.section) : null,
        source.date ? h('span', { class: 'sources__section', lang: 'tr' }, fmt.date(source.date)) : null))));
  }

  // Power reaches a breaker only through every breaker before it on the feeder.
  function upstreamOpen(meta) {
    return Boolean(meta) && meta.track.lessons.slice(0, meta.position).some((lesson) => !KB.progress.isDone(lesson.id));
  }

  function finishButton(id, meta) {
    const box = h('div', { class: 'lesson-done' });
    const draw = () => {
      const done = KB.progress.isDone(id);
      box.replaceChildren(
        h('button', {
          class: done ? 'btn' : 'btn btn--primary',
          type: 'button',
          'aria-pressed': String(done),
          onclick: () => KB.progress.setDone(id, !done),
        }, done ? 'Bitti işaretini kaldır' : 'Dersi bitirdim'),
        done ? h('p', { role: 'status' }, upstreamOpen(meta)
          ? 'Kesici kapandı. Bu hatta daha önceki bir kesici açık, bu yüzden enerji buraya henüz ulaşmıyor.'
          : 'Kesici kapandı. Enerji bu dersin arkasına geçti.') : null,
      );
    };
    draw();
    const stop = KB.on('progress', draw);
    return { element: box, stop };
  }

  function written(main, id, lesson, meta) {
    if (meta) KB.shell.setTrack(meta.track, id);
    const body = h('div', { class: 'prose' });
    const done = finishButton(id, meta);
    const article = h('article', { class: 'lesson' },
      trackLine(meta),
      h('h1', null, lesson.title || (meta && meta.title) || id),
      KB.ui.facts([
        ['Durum', KB.ui.statusName(lesson.status)],
        ['Tarih', fmt.date(lesson.as_of)],
        ['Süre', lesson.minutes ? `${fmt.int(lesson.minutes)} dakika` : ''],
      ]),
      STATUS_NOTE[lesson.status] ? h('p', { class: 'lesson-status' }, STATUS_NOTE[lesson.status]) : null,
      body,
      quiz(lesson),
      sources(lesson),
      done.element,
      pager(id));
    const grid = h('div', { class: 'read-grid' }, article);
    main.append(h('div', { class: 'sheet' }, grid));

    const stopProse = KB.prose.fill(body, lesson.html, { terms: true });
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
    title: 'Ders',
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
        title: 'Bu ders yok',
        page: true,
        text: 'Müfredatta bu adla bir ders bulunamadı.',
        action: h('a', { class: 'btn', href: '#pano' }, 'Panoya dön'),
      })));
      return null;
    },
  });
})();
