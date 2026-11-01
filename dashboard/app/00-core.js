// KB namespace: DOM builders, events and safe insertion.
// Every other file hangs off window.KB and is wrapped in its own function, because the
// generator concatenates them into one classic script.
(function () {
  'use strict';

  const KB = (window.KB = window.KB || {});
  const SVG_NS = 'http://www.w3.org/2000/svg';

  // Links accept http and https only. Anything else from the data becomes plain text.
  KB.safeUrl = function safeUrl(value) {
    if (typeof value !== 'string') return null;
    const text = value.trim();
    if (!/^https?:\/\//i.test(text)) return null;
    try {
      return new URL(text).href;
    } catch (error) {
      return null;
    }
  };

  function safeHref(value) {
    if (typeof value !== 'string') return null;
    return value.startsWith('#') ? value : KB.safeUrl(value);
  }

  function append(parent, children) {
    for (const child of children) {
      if (child === null || child === undefined || child === false) continue;
      if (Array.isArray(child)) append(parent, child);
      else if (typeof child === 'object' && 'nodeType' in child) parent.appendChild(child);
      else parent.appendChild(document.createTextNode(String(child)));
    }
    return parent;
  }

  function setAttributes(el, attrs) {
    if (!attrs) return;
    for (const [key, value] of Object.entries(attrs)) {
      if (value === null || value === undefined || value === false) continue;
      if (typeof value === 'function' && key.startsWith('on')) {
        el.addEventListener(key.slice(2).toLowerCase(), value);
      } else if (key === 'href') {
        const href = safeHref(value);
        if (href) el.setAttribute('href', href);
      } else {
        el.setAttribute(key, value === true ? '' : String(value));
      }
    }
  }

  // Text children always become text nodes. No helper here can parse a string as markup.
  KB.h = function h(tag, attrs, ...children) {
    const el = document.createElement(tag);
    setAttributes(el, attrs);
    return append(el, children);
  };

  KB.s = function s(tag, attrs, ...children) {
    const el = document.createElementNS(SVG_NS, tag);
    setAttributes(el, attrs);
    return append(el, children);
  };

  // The one door for markup. Only the generator's own html fields and KaTeX output use it.
  KB.trustedHtml = function trustedHtml(el, html) {
    el.innerHTML = typeof html === 'string' ? html : '';
    return el;
  };

  KB.clear = function clear(el) {
    el.replaceChildren();
    return el;
  };

  // A link out of the page, or plain text when the address fails the check.
  KB.extLink = function extLink(url, label, attrs) {
    const href = KB.safeUrl(url);
    if (!href) return KB.h('span', attrs, label);
    return KB.h('a', { ...attrs, href, target: '_blank', rel: 'noopener noreferrer' }, label);
  };

  const listeners = new Map();

  KB.on = function on(name, handler) {
    if (!listeners.has(name)) listeners.set(name, new Set());
    listeners.get(name).add(handler);
    return () => listeners.get(name).delete(handler);
  };

  KB.emit = function emit(name, payload) {
    const handlers = listeners.get(name);
    if (!handlers) return;
    for (const handler of [...handlers]) handler(payload);
  };

  KB.reducedMotion = function reducedMotion() {
    return Boolean(window.matchMedia) && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  };
})();
