// Hash routes. A view is { nav, title, render(main, id) }. render may return a cleanup function.
(function () {
  'use strict';

  const KB = window.KB;
  const { h } = KB;

  const SITE = 'ABD Elektrik Piyasası';
  const exact = new Map();
  const prefixes = [];
  const scrollPositions = new Map();

  let main = null;
  let cleanup = null;
  let firstRender = true;
  let fromLink = false;

  KB.route = (name, view) => exact.set(name, view);
  KB.routePrefix = (prefix, view) => prefixes.push({ prefix, view });

  function currentRoute() {
    const hash = window.location.hash.slice(1);
    try {
      return decodeURIComponent(hash) || 'pano';
    } catch (error) {
      return hash || 'pano';
    }
  }

  function resolve(route) {
    if (exact.has(route)) return { view: exact.get(route), id: null };
    for (const { prefix, view } of prefixes) {
      if (route.startsWith(prefix) && route.length > prefix.length) {
        return { view, id: route.slice(prefix.length) };
      }
    }
    return null;
  }

  function notFound(root) {
    root.append(h('div', { class: 'sheet' }, KB.ui.empty({
      title: 'Bu sayfa yok',
      page: true,
      text: 'Adres eski bir bağlantıdan gelmiş olabilir.',
      action: h('a', { class: 'btn', href: '#pano' }, 'Panoya dön'),
    })));
  }

  KB.setTitle = function setTitle(title) {
    document.title = title ? `${title} | ${SITE}` : SITE;
  };

  function render() {
    if (cleanup) {
      cleanup();
      cleanup = null;
    }
    KB.emit('route');
    KB.clear(main);
    const route = currentRoute();
    const match = resolve(route);
    KB.setTitle(match ? match.view.title : 'Sayfa yok');
    if (match) {
      KB.shell.setActive(match.view.nav);
      try {
        const result = match.view.render(main, match.id);
        if (typeof result === 'function') cleanup = result;
      } catch (error) {
        console.error(error);
        KB.clear(main);
        main.append(h('div', { class: 'sheet' }, KB.ui.empty({
          title: 'Bu görünüm açılamadı',
          page: true,
          text: 'Görünüm çizilirken bir hata oluştu. Ayrıntı tarayıcı konsolunda.',
          action: h('a', { class: 'btn', href: '#pano' }, 'Panoya dön'),
        })));
      }
    } else {
      KB.shell.setActive(null);
      notFound(main);
    }
    const saved = fromLink ? undefined : scrollPositions.get(route);
    window.scrollTo(0, saved || 0);
    fromLink = false;
    if (!firstRender) {
      const heading = main.querySelector('h1');
      if (heading) {
        heading.setAttribute('tabindex', '-1');
        heading.focus({ preventScroll: true });
      }
    }
    firstRender = false;
  }

  // Re-draw the current view in place, keeping scroll, for changes such as a reset.
  KB.refreshView = function refreshView() {
    const top = window.scrollY;
    fromLink = true;
    render();
    window.scrollTo(0, top);
  };

  function rememberScroll(event) {
    const old = event.oldURL ? event.oldURL.split('#')[1] : '';
    scrollPositions.set(old || 'pano', KB.lastScroll || 0);
  }

  KB.startRouter = function startRouter(mainElement) {
    main = mainElement;
    window.addEventListener('hashchange', (event) => {
      rememberScroll(event);
      render();
    });
    window.addEventListener('scroll', () => {
      KB.lastScroll = window.scrollY;
    }, { passive: true });

    // A link to a heading inside the open page scrolls there and leaves the route alone.
    document.addEventListener('click', (event) => {
      const link = event.target instanceof Element ? event.target.closest('a[href^="#"]') : null;
      if (!link) return;
      const target = link.getAttribute('href').slice(1);
      if (!resolve(target) && target) {
        const element = document.getElementById(target);
        if (element) {
          event.preventDefault();
          element.scrollIntoView();
          return;
        }
      }
      fromLink = true;
    });

    render();
  };
})();
