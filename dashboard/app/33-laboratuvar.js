// Laboratuvar: calculators by track, and one page per calculator.
(function () {
  'use strict';

  const KB = window.KB;
  const { h } = KB;

  function metaEntries() {
    const entries = KB.data.labs.filter((lab) => lab && lab.id).map((lab) => ({ ...lab, ready: Boolean(KB.getLab(lab.id)) }));
    // Code with no entry in labs.yaml still shows up.
    const listed = new Set(entries.map((entry) => entry.id));
    for (const [id, lab] of KB.labs) {
      if (!listed.has(id)) entries.push({ id, title: KB.labText(lab, lab.title), summary: KB.labText(lab, lab.summary || ''), track: '', lesson: '', ready: true });
    }
    return entries;
  }

  function row(lab) {
    const lesson = lab.lesson ? KB.idx.lessonMeta.get(lab.lesson) : null;
    return h('li', { class: 'row' },
      h('h3', { class: 'row__title' }, h('a', { href: `#lab-${lab.id}` }, lab.title || lab.id)),
      lab.summary ? h('p', null, lab.summary) : null,
      KB.ui.facts([
        [KB.t('view.status'), lab.ready ? KB.t('view.ready') : KB.t('view.code.pending')],
        [KB.t('view.lesson'), lesson ? h('a', { href: `#ders-${lesson.id}` }, lesson.title) : ''],
      ]));
  }

  function group(title, hue, labs) {
    return h('section', { class: 'lab-track' },
      h('h2', { style: hue ? `--track-hue:${hue}` : null, class: hue ? 'keyed' : null }, title),
      h('ul', { class: 'rows' }, labs.map(row)));
  }

  KB.route('laboratuvar', {
    nav: 'laboratuvar',
    title: () => KB.t('view.lab'),
    render(main) {
      const entries = metaEntries();
      const sheet = h('div', { class: 'sheet' },
        KB.ui.pageHead(KB.t('view.lab'), KB.t('view.explore.the.calculations.each.calculator.opens.with.a.realistic.exampl')));
      main.append(sheet);
      if (!entries.length) {
        sheet.append(KB.ui.empty({
          title: KB.t('view.no.labs.yet'),
          text: KB.t('view.no.calculators.are.available.yet'),
          how: KB.t('view.add.entries.to.dashboard.content.labs.yaml.and.calculator.files.under.'),
        }));
        return;
      }
      for (const track of KB.data.tracks) {
        const labs = entries.filter((entry) => entry.track === track.id);
        if (labs.length) sheet.append(group(track.title, track.hueVar, labs));
      }
      const known = new Set(KB.data.tracks.map((track) => track.id));
      const rest = entries.filter((entry) => !known.has(entry.track));
      if (rest.length) sheet.append(group(KB.t('view.other.calculators'), null, rest));
    },
  });

  KB.routePrefix('lab-', {
    nav: 'laboratuvar',
    title: () => KB.t('view.lab'),
    render(main, id) {
      const meta = KB.idx.lab.get(id);
      const lab = KB.getLab(id);
      if (!meta && !lab) {
        main.append(h('div', { class: 'sheet' }, KB.ui.empty({
          title: KB.t('view.calculator.not.found'),
          page: true,
          text: KB.t('view.no.calculator.with.this.name.was.found'),
          action: h('a', { class: 'btn', href: '#laboratuvar' }, KB.t('view.back.to.labs')),
        })));
        return null;
      }
      const title = (meta && meta.title) || (lab && KB.labText(lab, lab.title)) || id;
      KB.setTitle(title);
      const lesson = meta && meta.lesson ? KB.idx.lessonMeta.get(meta.lesson) : null;
      if (lesson) KB.shell.setTrack(lesson.track, lesson.id);
      const host = h('div', { class: 'lab-page' });
      main.append(h('div', { class: 'sheet' },
        KB.ui.pageHead(title, (meta && meta.summary) || (lab && KB.labText(lab, lab.summary)) || '',
          lesson ? h('p', null, KB.t('view.lesson.2'), h('a', { href: `#ders-${lesson.id}` }, lesson.title)) : null),
        host));
      return KB.mountLab(host, id, { title, instanceKey: `page:${id}` });
    },
  });
})();
