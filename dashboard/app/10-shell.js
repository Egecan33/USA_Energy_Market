// Persistent frame. Language changes update labels and track strips without adding listeners.
(function () {
  'use strict';
  const KB = window.KB;
  const { h, s } = KB;
  const NAV = ['pano', 'laboratuvar', 'piyasalar', 'veri', 'rehberler', 'sozluk', 'kutuphane', 'kanit', 'nasil'];
  const ICONS = {
    search: 'M10.5 3a7.5 7.5 0 1 0 4.6 13.4l4.8 4.8 1.4-1.4-4.8-4.8A7.5 7.5 0 0 0 10.5 3zm0 2a5.5 5.5 0 1 1 0 11 5.5 5.5 0 0 1 0-11z',
    menu: 'M3 6h18v2H3zM3 11h18v2H3zM3 16h18v2H3z',
    close: 'M6.4 5 5 6.4 10.6 12 5 17.6 6.4 19l5.6-5.6 5.6 5.6 1.4-1.4-5.6-5.6L19 6.4 17.6 5 12 10.6z',
  };
  const icon = (name) => s('svg', { viewBox: '0 0 24 24', 'aria-hidden': 'true' }, s('path', { d: ICONS[name], fill: 'currentColor' }));
  const bindings = [];
  const navLists = [];
  const trackHosts = [];
  const themeInputs = [];
  const languageInputs = [];
  let activeTrack = null;
  let activeLesson = null;
  let menu = null;

  function text(tag, attrs, key) {
    const el = h(tag, attrs, KB.t(key));
    bindings.push(() => { el.textContent = KB.t(key); });
    return el;
  }
  function label(el, key) {
    bindings.push(() => el.setAttribute('aria-label', KB.t(key)));
    el.setAttribute('aria-label', KB.t(key));
    return el;
  }
  function languageSwitch(compact) {
    const select = label(h('select', {
      class: 'language-select', value: KB.language,
      onchange: (event) => KB.setLanguage(event.target.value),
    }, h('option', { value: 'en', selected: KB.language === 'en', lang: 'en' }, 'English'),
    h('option', { value: 'tr', selected: KB.language === 'tr', lang: 'tr' }, 'Türkçe')), 'shell.language');
    languageInputs.push(select);
    return h('label', { class: compact ? 'language-switch language-switch--compact' : 'language-switch' },
      text('span', { class: compact ? 'sr-only' : null }, 'shell.language'), select);
  }
  function navList(onPick) {
    const list = h('ul', { class: 'nav-list' }, NAV.map((route) => h('li', null,
      text('a', { href: `#${route}`, 'data-nav': route, onclick: onPick || null }, `nav.${route}`))));
    navLists.push(list);
    return list;
  }
  function themeSwitch(name) {
    return h('fieldset', { class: 'seg' }, text('legend', { class: 'sr-only' }, 'theme.label'),
      ['system', 'light', 'dark'].map((value) => {
        const input = h('input', { type: 'radio', name, value, checked: KB.theme.value === value, onchange: () => KB.theme.set(value) });
        themeInputs.push(input);
        return h('label', null, input, text('span', null, `theme.${value}`));
      }));
  }
  function trackStrip() {
    const fallback = KB.progress.next();
    const track = activeTrack || (fallback ? fallback.track : null);
    if (!track) return null;
    let live = true;
    return h('section', { class: 'track-rail', style: `--track-hue:${track.hueVar}`, 'aria-label': KB.t('shell.track', { title: track.title }) },
      h('a', { class: 'track-rail__title', href: '#pano' }, track.title),
      h('ol', null, track.lessons.map((lesson) => {
        const entry = KB.idx.lessonMeta.get(lesson.id);
        const done = KB.progress.isDone(lesson.id);
        const cls = done ? 'bk bk--closed' : entry.status === 'plan' ? 'bk bk--plan' : 'bk';
        const row = h('li', { class: live ? 'is-live' : null },
          h('a', { href: `#ders-${lesson.id}`, 'aria-current': lesson.id === activeLesson ? 'page' : null }, lesson.title),
          h('span', { class: cls, 'aria-hidden': 'true' }));
        live = live && done;
        return row;
      })));
  }
  function drawTrackStrips() {
    for (const host of trackHosts) host.replaceChildren(...[trackStrip()].filter(Boolean));
  }
  function openMenu() { if (!menu.open) menu.showModal(); }
  function closeMenu() { if (menu.open) menu.close(); }
  function railContents() {
    const host = h('div');
    trackHosts.push(host);
    return h('div', { class: 'rail__inner' },
      text('a', { class: 'brand', href: '#pano' }, 'site.title'),
      h('button', { class: 'search-trigger', type: 'button', onclick: () => KB.search.open() },
        text('span', null, 'shell.search'), h('kbd', null, KB.search.shortcutLabel())),
      label(h('nav', null, navList()), 'shell.mainMenu'), host,
      h('div', { class: 'rail__foot' }, languageSwitch(false), themeSwitch('theme-rail')));
  }
  function menuSheet() {
    const host = h('div');
    trackHosts.push(host);
    menu = label(h('dialog', { class: 'menu-sheet' },
      h('div', { class: 'menu-sheet__head' },
        text('a', { class: 'brand', href: '#pano', onclick: closeMenu }, 'site.title'),
        label(h('button', { class: 'icon-btn', type: 'button', onclick: closeMenu }, icon('close')), 'shell.closeMenu')),
      h('div', { class: 'menu-sheet__body' }, label(h('nav', null, navList(closeMenu)), 'shell.mainMenu'), host,
        languageSwitch(false), themeSwitch('theme-menu'))), 'shell.menu');
    host.addEventListener('click', (event) => {
      if (event.target instanceof Element && event.target.closest('a')) closeMenu();
    });
    return menu;
  }
  KB.shell = {
    mount(root) {
      const main = h('main', { class: 'main', id: 'main', tabindex: '-1' });
      const app = h('div', { class: 'app' },
        h('header', { class: 'topbar' }, text('a', { class: 'brand topbar__brand', href: '#pano' }, 'site.title'),
          languageSwitch(true),
          label(h('button', { class: 'icon-btn', type: 'button', onclick: () => KB.search.open() }, icon('search')), 'shell.search'),
          label(h('button', { class: 'icon-btn', type: 'button', onclick: openMenu }, icon('menu')), 'shell.openMenu')),
        h('aside', { class: 'rail' }, railContents()), main);
      root.append(text('button', { class: 'skip', type: 'button', onclick: () => main.focus() }, 'shell.skip'), app, menuSheet());
      KB.on('progress', drawTrackStrips);
      KB.on('theme', () => { for (const input of themeInputs) input.checked = input.value === KB.theme.value; });
      KB.on('route', () => { activeTrack = null; activeLesson = null; });
      drawTrackStrips();
      return main;
    },
    refreshLanguage() {
      for (const refresh of bindings) refresh();
      for (const select of languageInputs) select.value = KB.language;
      activeTrack = activeTrack ? KB.idx.track.get(activeTrack.id) || null : null;
      drawTrackStrips();
    },
    setActive(route) {
      for (const list of navLists) {
        for (const link of list.querySelectorAll('a')) {
          if (link.dataset.nav === route) link.setAttribute('aria-current', 'page');
          else link.removeAttribute('aria-current');
        }
      }
      drawTrackStrips();
    },
    setTrack(track, lessonId) { activeTrack = track; activeLesson = lessonId; drawTrackStrips(); },
  };
})();
