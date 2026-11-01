// Glossary links inside lesson text: the first use of each term links to its #terim route and
// shows the definition on hover and on focus. Matching walks words, so it stays fast with
// thousands of terms, and term text only ever reaches the page through text nodes.
(function () {
  'use strict';

  const KB = window.KB;
  const { h } = KB;

  const SKIP = 'a, code, pre, kbd, h1, h2, h3, h4, h5, h6, .math, .katex, .lab-embed, button, label, summary, table caption';
  const WORD = /[\p{L}\p{N}]+/gu;
  const GAP = /^[\s -]{1,2}$/;

  let table = null;
  KB.on('language', () => {
    table = null;
    KB.ui.tip.hide();
  });

  function addName(term, name, blocked) {
    const raw = String(name || '').trim();
    if (!raw || blocked.has(KB.fold(raw))) return;
    const words = KB.tokens(raw);
    if (!words.length) return;
    const acronym = /^[A-Z0-9]{3,8}$/.test(raw);
    if (words.length === 1 && !acronym && words[0].length < 4) return;
    // Markets+ or O&M differ from plain words only by a sign, so the sign must be in the text.
    const entry = { term, words, exact: acronym ? raw : null, literal: /[+&]/.test(raw) ? raw : null };
    if (!table.has(words[0])) table.set(words[0], []);
    table.get(words[0]).push(entry);
  }

  function build() {
    table = new Map();
    for (const term of KB.data.terms) {
      if (!term || !term.id) continue;
      const blocked = new Set((Array.isArray(term.no_autolink) ? term.no_autolink : []).map(KB.fold));
      addName(term, term.name, blocked);
      for (const alias of Array.isArray(term.aliases) ? term.aliases : []) addName(term, alias, blocked);
    }
    // Longest name first, so "capacity market" wins over "capacity".
    for (const entries of table.values()) entries.sort((a, b) => b.words.length - a.words.length);
  }

  function matchAt(text, words, index, used) {
    const candidates = table.get(KB.fold(words[index].text));
    if (!candidates) return null;
    for (const candidate of candidates) {
      if (used.has(candidate.term.id)) continue;
      if (candidate.exact && candidate.exact !== words[index].text) continue;
      if (candidate.literal && !text.startsWith(candidate.literal, words[index].start)) continue;
      let good = true;
      for (let k = 1; k < candidate.words.length; k += 1) {
        const word = words[index + k];
        const previous = words[index + k - 1];
        if (!word || KB.fold(word.text) !== candidate.words[k] || !GAP.test(word.gap(previous))) {
          good = false;
          break;
        }
      }
      if (good) return { term: candidate.term, length: candidate.words.length };
    }
    return null;
  }

  function linkNode(node, used) {
    const text = node.nodeValue;
    const words = [];
    for (const match of text.matchAll(WORD)) {
      words.push({
        text: match[0],
        start: match.index,
        end: match.index + match[0].length,
        gap(previous) {
          return text.slice(previous.end, this.start);
        },
      });
    }
    const pieces = [];
    let cursor = 0;
    for (let i = 0; i < words.length; i += 1) {
      const found = matchAt(text, words, i, used);
      if (!found) continue;
      const last = words[i + found.length - 1];
      used.add(found.term.id);
      pieces.push(text.slice(cursor, words[i].start));
      pieces.push(h('a', { class: 'term', href: `#terim-${found.term.id}`, 'data-term': found.term.id }, text.slice(words[i].start, last.end)));
      cursor = last.end;
      i += found.length - 1;
    }
    if (!pieces.length) return;
    pieces.push(text.slice(cursor));
    node.replaceWith(...pieces.map((piece) => (typeof piece === 'string' ? document.createTextNode(piece) : piece)));
  }

  function card(term) {
    const definition = term.definition || '';
    return [
      h('strong', null, term.name),
      term.tr ? h('span', { lang: 'tr' }, term.tr) : null,
      definition ? h('p', { class: 'tip__text', lang: term.definition_lang || 'en' }, definition) : null,
    ].filter(Boolean);
  }

  KB.terms = {
    link(root) {
      if (!KB.data.terms.length) return () => {};
      if (!table) build();
      const used = new Set();
      const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, {
        acceptNode(node) {
          return node.parentElement.closest(SKIP) ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT;
        },
      });
      const nodes = [];
      while (walker.nextNode()) nodes.push(walker.currentNode);
      nodes.forEach((node) => linkNode(node, used));

      const termOf = (event) => (event.target instanceof Element ? event.target.closest('a.term') : null);
      const show = (event) => {
        const link = termOf(event);
        if (!link) return;
        const term = KB.idx.term.get(link.getAttribute('data-term'));
        if (!term) return;
        link.setAttribute('aria-describedby', 'kb-tip');
        KB.ui.tip.show(link, card(term));
      };
      const hide = (event) => {
        if (termOf(event)) KB.ui.tip.hide();
      };
      root.addEventListener('pointerover', show);
      root.addEventListener('focusin', show);
      root.addEventListener('pointerout', hide);
      root.addEventListener('focusout', hide);
      return () => KB.ui.tip.hide();
    },
  };
})();
