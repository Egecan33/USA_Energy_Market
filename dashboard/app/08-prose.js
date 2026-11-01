// Turns the generator's html into the reading page: wide tables scroll, math renders, labs
// mount, and links out open safely.
(function () {
  'use strict';

  const KB = window.KB;
  const { h } = KB;

  const WRAPPERS = [
    [/^\s*\$\$([\s\S]*)\$\$\s*$/, 1],
    [/^\s*\$([\s\S]*)\$\s*$/, 1],
    [/^\s*\\\[([\s\S]*)\\\]\s*$/, 1],
    [/^\s*\\\(([\s\S]*)\\\)\s*$/, 1],
  ];

  function texOf(element) {
    const source = element.getAttribute('data-tex') || element.textContent;
    for (const [pattern, group] of WRAPPERS) {
      const match = pattern.exec(source);
      if (match) return match[group];
    }
    return source;
  }

  function isDisplay(element) {
    const list = element.classList;
    return list.contains('display') || list.contains('math-display') || list.contains('math-block')
      || list.contains('block') || element.tagName === 'DIV';
  }

  KB.renderMath = function renderMath(root) {
    for (const element of root.querySelectorAll('.math')) {
      if (element.hasAttribute('data-rendered')) continue;
      element.setAttribute('data-rendered', '');
      if (!window.katex) {
        element.classList.add('math--plain');
        continue;
      }
      const tex = texOf(element);
      try {
        window.katex.render(tex, element, {
          displayMode: isDisplay(element),
          throwOnError: false,
          strict: false,
        });
      } catch (error) {
        element.classList.add('math--plain');
        element.textContent = tex;
      }
    }
  };

  // Plain strings such as quiz text can hold inline math. Pandoc's rule keeps "$5 and $6" as
  // text, and like the generator a digit before the opening sign keeps "20$/MWh" as text too.
  // The result is text nodes and .math spans, so the string never becomes markup.
  const INLINE_MATH = /(?<!\d)\$(?=\S)((?:\\.|[^$\\])+?)(?<=\S)\$(?!\d)/g;

  KB.richText = function richText(text) {
    const source = text === null || text === undefined ? '' : String(text);
    const nodes = [];
    let cursor = 0;
    for (const match of source.matchAll(INLINE_MATH)) {
      nodes.push(source.slice(cursor, match.index), h('span', { class: 'math' }, match[1]));
      cursor = match.index + match[0].length;
    }
    nodes.push(source.slice(cursor));
    return nodes.filter((node) => node !== '');
  };

  function labIdOf(element) {
    return element.getAttribute('data-lab') || element.getAttribute('data-id') || '';
  }

  function mountLabs(root, options) {
    const occurrences = new Map();
    const stops = [];
    for (const element of root.querySelectorAll('.lab-embed')) {
      const id = labIdOf(element);
      if (!id) continue;
      const meta = KB.idx.lab.get(id);
      const lab = KB.getLab(id);
      const title = (meta && meta.title) || (lab && KB.labText(lab, lab.title)) || id;
      const occurrence = occurrences.get(id) || 0;
      occurrences.set(id, occurrence + 1);
      const instanceKey = options && options.lessonId ? `lesson:${options.lessonId}:${id}:${occurrence}` : undefined;
      stops.push(KB.mountLab(element, id, { title, instanceKey }));
    }
    return () => stops.forEach((stop) => stop());
  }

  function wrapTables(root) {
    for (const table of root.querySelectorAll('table')) {
      if (table.parentElement && table.parentElement.classList.contains('table-wrap')) continue;
      const wrap = h('div', { class: 'table-wrap', tabindex: '0', role: 'region', 'aria-label': KB.t('view.table') });
      table.replaceWith(wrap);
      wrap.append(table);
    }
  }

  function openLinksSafely(root) {
    for (const link of root.querySelectorAll('a[href]')) {
      if (/^https?:/i.test(link.getAttribute('href'))) {
        link.setAttribute('target', '_blank');
        link.setAttribute('rel', 'noopener noreferrer');
      }
    }
  }

  KB.prose = {
    // Fills root with generator html. Returns a function that stops what it mounted.
    fill(root, html, options) {
      KB.trustedHtml(root, html);
      wrapTables(root);
      openLinksSafely(root);
      const stopTerms = options && options.terms ? KB.terms.link(root) : () => {};
      KB.renderMath(root);
      const stopLabs = mountLabs(root, options);
      return () => {
        stopTerms();
        stopLabs();
      };
    },
  };
})();
