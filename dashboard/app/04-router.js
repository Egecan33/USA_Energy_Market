// Hash routes. A view is { nav, title, render(main, id) }. render may return a cleanup function.
(function () {
  'use strict';

  const KB = window.KB;
  const { h } = KB;

  const exact = new Map();
  const prefixes = [];
  const scrollPositions = new Map();

  let main = null;
  let cleanup = null;
  let firstRender = true;
  let fromLink = false;
  let navigation = 0;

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
      title: KB.t('router.missingTitle'),
      page: true,
      text: KB.t('router.missingText'),
      action: h('a', { class: 'btn', href: '#pano' }, KB.t('router.back')),
    })));
  }

  KB.setTitle = function setTitle(title) {
    const site = KB.t('site.title');
    document.title = title ? `${title} | ${site}` : site;
  };

  function render(options = {}) {
    if (options.reason !== 'language') navigation += 1;
    if (cleanup) {
      cleanup();
      cleanup = null;
    }
    if (options.reason !== 'language') KB.emit('route');
    KB.clear(main);
    const route = currentRoute();
    const match = resolve(route);
    const title = match ? match.view.title : KB.t('router.missingTitle');
    KB.setTitle(typeof title === 'function' ? title(match.id) : title);
    if (KB.dataProblem) {
      main.append(h('div', { class: 'sheet' }, KB.ui.empty({
        title: KB.t('data.errorTitle'), page: true, text: KB.dataProblem, how: KB.t('data.rebuild'),
      })));
      firstRender = false;
      return;
    }
    if (match) {
      KB.shell.setActive(match.view.nav);
      try {
        const result = match.view.render(main, match.id);
        if (typeof result === 'function') cleanup = result;
      } catch (error) {
        console.error(error);
        KB.clear(main);
        main.append(h('div', { class: 'sheet' }, KB.ui.empty({
          title: KB.t('router.errorTitle'),
          page: true,
          text: KB.t('router.errorText'),
          action: h('a', { class: 'btn', href: '#pano' }, KB.t('router.back')),
        })));
      }
    } else {
      KB.shell.setActive(null);
      notFound(main);
    }
    const saved = fromLink ? undefined : scrollPositions.get(route);
    window.scrollTo(0, saved || 0);
    fromLink = false;
    if (!firstRender && options.focus !== false) {
      const heading = main.querySelector('h1');
      if (heading) {
        heading.setAttribute('tabindex', '-1');
        heading.focus({ preventScroll: true });
      }
    }
    firstRender = false;
  }

  // Capture meaning rather than DOM position: language notices can add/remove siblings,
  // and generated input IDs change on every mount. Search uses the same resolver while
  // its dialog covers a view that may be remounted more than once.
  KB.captureFocus = function captureFocus(element) {
    const inView = Boolean(main && element && main.contains(element));
    const route = currentRoute();
    const version = navigation;
    const selection = element && typeof element.selectionStart === 'number'
      ? [element.selectionStart, element.selectionEnd] : null;
    const key = element && element.getAttribute('data-focus-key');
    const id = element && element.id;
    const href = element && element.getAttribute('href');
    const sameControl = (candidate) => candidate.tagName === element.tagName
      && candidate.type === element.type && candidate.getAttribute('name') === element.getAttribute('name');
    return function restoreFocus() {
      if (!element || (inView && (route !== currentRoute() || version !== navigation))) return false;
      let target = element.isConnected ? element : null;
      if (!target && inView) {
        const candidates = Array.from(main.querySelectorAll('*')).filter(sameControl);
        // An explicit identity is authoritative. Never substitute an unrelated control
        // if its action disappeared. Generic unnamed filters are safe only when unique.
        const matches = key ? candidates.filter((item) => item.getAttribute('data-focus-key') === key)
          : id && candidates.some((item) => item.id === id) ? candidates.filter((item) => item.id === id)
            : href ? candidates.filter((item) => item.getAttribute('href') === href)
              : candidates;
        if (matches.length === 1) target = matches[0];
      }
      if (!target || target.disabled) return false;
      if (element.getAttribute('tabindex') === '-1') target.setAttribute('tabindex', '-1');
      target.focus({ preventScroll: true });
      if (selection && target.setSelectionRange) target.setSelectionRange(...selection);
      return document.activeElement === target;
    };
  };

  // Re-draw the current view in place, keeping scroll, for changes such as a reset.
  KB.refreshView = function refreshView(options = {}) {
    if (!main) return;
    const top = window.scrollY;
    const active = document.activeElement;
    const restoreFocus = active && main.contains(active) ? KB.captureFocus(active) : null;
    fromLink = true;
    render(options);
    if (options.reason === 'language' && restoreFocus && !restoreFocus()) {
      const heading = main.querySelector('h1');
      if (heading) {
        heading.setAttribute('tabindex', '-1');
        heading.focus({ preventScroll: true });
      }
    }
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
