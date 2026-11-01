// The course map: a one-line diagram drawn from data.tracks. Source, main busbar, one feeder
// per track through a transformer, one breaker per lesson, a load arrow at each feeder's end.
// Layout is computed for the measured width, then one painter draws either form:
// feeders side by side, or below 700 px strips stacked along a vertical bus.
(function () {
  'use strict';

  const KB = window.KB;
  const { h, s, fmt } = KB;

  const SOURCE_LABEL = () => KB.t('view.start');
  const LABEL_FONT = '600 14px "Barlow Semi Condensed", Barlow, system-ui, sans-serif';
  const LABEL_FONT_SMALL = '600 13px "Barlow Semi Condensed", Barlow, system-ui, sans-serif';
  const ROW_FONT = '500 15px Barlow, system-ui, sans-serif';
  const HEAD_FONT = '600 16px "Barlow Semi Condensed", Barlow, system-ui, sans-serif';
  const STRIP_BELOW = 700;
  const MIN_COLUMN = 64;
  const RUN_MS = 1800;
  // Power crosses the heavy bus faster than it runs down a feeder.
  const BUS_SPEED = 0.6;

  let measureContext = null;
  // Only serializable presentation choices survive a view remount; no DOM or listeners.
  let savedPresentation = null;

  function textWidth(text, font) {
    if (!measureContext) measureContext = document.createElement('canvas').getContext('2d');
    measureContext.font = font;
    return measureContext.measureText(text).width;
  }

  // Breaks a word only when it is wider than the whole line.
  function breakWord(word, width, font) {
    const pieces = [];
    let rest = word;
    while (textWidth(rest, font) > width && rest.length > 2) {
      let cut = rest.length - 1;
      while (cut > 1 && textWidth(`${rest.slice(0, cut)}-`, font) > width) cut -= 1;
      pieces.push(`${rest.slice(0, cut)}-`);
      rest = rest.slice(cut);
    }
    pieces.push(rest);
    return pieces;
  }

  function wrap(text, width, font, maxLines) {
    const lines = [];
    let line = '';
    for (const word of String(text).split(/\s+/).filter(Boolean)) {
      const trial = line ? `${line} ${word}` : word;
      if (textWidth(trial, font) <= width) {
        line = trial;
        continue;
      }
      if (line) lines.push(line);
      const pieces = breakWord(word, width, font);
      lines.push(...pieces.slice(0, -1));
      line = pieces[pieces.length - 1];
    }
    if (line) lines.push(line);
    if (lines.length <= maxLines) return lines;
    const kept = lines.slice(0, maxLines);
    let last = kept[maxLines - 1];
    while (last.length > 1 && textWidth(`${last}…`, font) > width) last = last.slice(0, -1);
    kept[maxLines - 1] = `${last}…`;
    return kept;
  }

  function stateOf(lesson) {
    if (KB.progress.isDone(lesson.id)) return 'closed';
    return lesson.status === 'plan' ? 'plan' : 'open';
  }

  const STATE_WORD = () => ({ closed: KB.t('view.complete'), open: KB.t('view.unread'), plan: KB.t('view.planned.text.pending') });

  // Walks a feeder from the bus. Power passes a breaker only when it is closed, so a section
  // stays dead behind any open breaker, even when a later lesson is already finished.
  function feederStates(track) {
    let live = true;
    return track.lessons.map((lesson) => {
      const entry = KB.idx.lessonMeta.get(lesson.id);
      const state = stateOf(entry);
      const row = { lesson: entry, state, liveBefore: live };
      live = live && state === 'closed';
      row.liveAfter = live;
      return row;
    });
  }

  function verticalSegment(x, y1, y2, live, future) {
    return { d: `M${x} ${y1}V${y2}`, length: Math.max(0, y2 - y1), live, future };
  }

  function layoutColumns(tracks, width, position) {
    const padLeft = 8;
    const padRight = 8;
    const column = Math.min(190, (width - padLeft - padRight) / tracks.length);
    const busTop = 78;
    const roomy = column >= 96;
    // Narrow columns give the label all the width up to the next feeder, in a smaller size.
    const labelFont = roomy ? LABEL_FONT : LABEL_FONT_SMALL;
    const textWidthMax = column - (roomy ? 28 : 17);
    const labels = tracks.map((track) => wrap(`${track.number} ${track.title}`, textWidthMax, labelFont, 5));
    const labelLines = Math.max(...labels.map((lines) => lines.length));
    const firstY = busTop + 28 + labelLines * 16 + 22;
    const longest = Math.max(...tracks.map((track) => track.lessons.length), 1);
    const step = Math.max(30, Math.min(44, 430 / longest));
    const feederX = (i) => Math.round(padLeft + column * i + 12);
    const sourceX = Math.round(feederX(0) + column / 2);
    const busEnd = Math.round(feederX(tracks.length - 1) + column - 12);

    const feeders = tracks.map((track, i) => {
      const x = feederX(i);
      const rows = feederStates(track);
      const transformerTop = busTop + 10;
      const transformerBottom = transformerTop + 23;
      const breakerY = (k) => Math.round(firstY + k * step);
      const lastY = rows.length ? breakerY(rows.length - 1) : transformerBottom + 8;
      const loadY = lastY + 22;
      const segments = [verticalSegment(x, busTop, transformerTop, true, false)];
      rows.forEach((row, k) => {
        const from = k === 0 ? transformerBottom : breakerY(k - 1) + 8;
        segments.push(verticalSegment(x, from, breakerY(k) - 8, row.liveBefore, row.state === 'plan'));
      });
      const lastRow = rows[rows.length - 1];
      segments.push(verticalSegment(x, rows.length ? lastY + 8 : transformerBottom, loadY,
        lastRow ? lastRow.liveAfter : true, lastRow ? lastRow.state === 'plan' : false));
      return {
        track,
        x,
        start: busTop - 44 + Math.abs(x - sourceX) * BUS_SPEED,
        segments,
        transformer: { cx: x, cy: transformerTop + 7, gap: 9, horizontal: false },
        load: { x, y: loadY, live: lastRow ? lastRow.liveAfter : true },
        label: { x: x + 14, y: transformerTop + 12, lines: labels[i], font: roomy ? 'cm-label' : 'cm-label cm-label--small', lineHeight: 16 },
        breakers: rows.map((row, k) => ({
          ...row,
          x,
          y: breakerY(k),
          col: i,
          row: k,
          hit: { x: x - 14, y: breakerY(k) - step / 2, width: column - 2, height: step },
          code: { x: x + 14, y: breakerY(k) + 4, text: row.lesson.code },
          flag: roomy && row.lesson === position ? { x: x + 40, y: breakerY(k) + 4 } : null,
        })),
      };
    });

    const height = Math.max(...feeders.map((feeder) => feeder.load.y)) + 20;
    return {
      mode: 'columns',
      width,
      height,
      feeders,
      source: { x: sourceX, y: 26, r: 18, labelX: sourceX + 28, labelY: 32 },
      lead: { d: `M${sourceX} 44V${busTop}`, length: busTop - 44 },
      bus: { x1: padLeft, x2: busEnd, y: busTop, sourceX },
    };
  }

  function layoutStrips(tracks, width, position, expanded) {
    const busX = 20;
    const feederX = 66;
    const textX = 82;
    const textWide = width - textX - 4;
    const rowLine = 19;
    const headLine = 20;
    const countRoom = 44;
    let y = 58;

    const feeders = tracks.map((track, i) => {
      const open = expanded.has(track.id);
      const title = wrap(`${track.number} ${track.title}`, textWide - countRoom, HEAD_FONT, 3);
      const headHeight = Math.max(44, title.length * headLine + 14);
      const branchY = Math.round(y + 22);
      const rows = feederStates(track);
      const segments = [
        { d: `M${busX} ${branchY}H30`, length: 10, live: true, future: false },
        { d: `M49 ${branchY}H${feederX}V${branchY + 12}`, length: feederX - 49 + 12, live: true, future: false },
      ];
      const breakers = [];
      let cursor = branchY + 12;
      let rowY = y + headHeight;
      const startRow = i * 1000 + 1;
      if (open) {
        rows.forEach((row, k) => {
          const lines = wrap(row.lesson.title, textWide, ROW_FONT, 4);
          const height = Math.max(44, lines.length * rowLine + 12);
          const cy = Math.round(rowY + height / 2);
          segments.push(verticalSegment(feederX, cursor, cy - 8, row.liveBefore, row.state === 'plan'));
          breakers.push({
            ...row,
            x: feederX,
            y: cy,
            col: 0,
            row: startRow + k,
            hit: { x: feederX - 22, y: rowY, width: width - feederX + 22, height },
            title: { x: textX, y: cy - ((lines.length - 1) * rowLine) / 2 + 5, lines, lineHeight: rowLine },
          });
          cursor = cy + 8;
          rowY += height;
        });
      }
      const lastRow = rows[rows.length - 1];
      const stubLive = open && lastRow ? lastRow.liveAfter : false;
      const loadY = open ? rowY + 8 : branchY + 26;
      segments.push(verticalSegment(feederX, cursor, loadY, stubLive || !rows.length,
        Boolean(open && lastRow && lastRow.state === 'plan')));
      const done = rows.filter((row) => row.state === 'closed').length;
      const feeder = {
        track,
        x: feederX,
        start: branchY - 36,
        segments,
        transformer: { cx: 34, cy: branchY, gap: 9, horizontal: true },
        load: { x: feederX, y: loadY, live: stubLive || !rows.length },
        label: { x: textX, y: branchY + 5 - (title.length > 1 ? 7 : 0), lines: title, font: 'cm-head', lineHeight: headLine },
        breakers,
        toggle: {
          open,
          col: 0,
          row: i * 1000,
          key: track.id,
          hit: { x: busX + 6, y, width: width - busX - 6, height: headHeight },
          count: { x: width - 4, y: branchY + 5, text: `${done}/${rows.length}` },
        },
        branchY,
      };
      y = open ? loadY + 22 : Math.max(y + headHeight, loadY + 6);
      return feeder;
    });

    const lastBranch = feeders.length ? feeders[feeders.length - 1].branchY : 70;
    return {
      mode: 'strips',
      width,
      height: y + 8,
      feeders,
      source: { x: busX, y: 22, r: 14, labelX: busX + 24, labelY: 28 },
      spine: { x: busX, y1: 36, y2: lastBranch },
    };
  }

  // Delay and duration for one drawn piece, so power reads as moving from the source outward.
  function timing(start, length, scale) {
    return { style: `--d:${Math.round(start * scale)}ms;--t:${Math.max(16, Math.round(length * scale))}ms` };
  }

  function livePath(d, run, start, length, scale, extra) {
    return s('path', {
      d,
      pathLength: '1',
      class: `${extra}${run ? ' cm-run' : ''}`,
      ...(run ? timing(start, length, scale) : {}),
    });
  }

  function transformer(spec, run, start, scale) {
    const second = spec.horizontal
      ? { cx: spec.cx + spec.gap, cy: spec.cy }
      : { cx: spec.cx, cy: spec.cy + spec.gap };
    return s('g', { class: 'cm-xfmr' },
      [{ cx: spec.cx, cy: spec.cy }, second].map((center, i) => s('circle', {
        ...center,
        r: 7,
        pathLength: '1',
        class: run ? 'cm-run' : null,
        ...(run ? timing(start + i * 14, 40, scale) : {}),
      })));
  }

  function loadArrow(load) {
    const { x, y, live } = load;
    return s('path', { class: live ? 'cm-load is-live' : 'cm-load', d: `M${x - 6} ${y}H${x + 6}L${x} ${y + 9}Z` });
  }

  function textLines(spec, cssClass) {
    return s('text', { class: cssClass, x: spec.x, y: spec.y },
      spec.lines.map((line, i) => s('tspan', { x: spec.x, dy: i ? spec.lineHeight : 0 }, line)));
  }

  function breakerMark(breaker, isPosition) {
    const size = breaker.state === 'plan' ? 7 : 8;
    return [
      isPosition ? s('rect', { class: 'cm-ring', x: breaker.x - 13, y: breaker.y - 13, width: 26, height: 26 }) : null,
      s('rect', {
        class: `cm-bk cm-bk--${breaker.state}`,
        x: breaker.x - size,
        y: breaker.y - size,
        width: size * 2,
        height: size * 2,
      }),
      s('rect', { class: 'cm-focus', x: breaker.x - 12, y: breaker.y - 12, width: 24, height: 24 }),
    ];
  }

  function ariaFor(breaker, isPosition) {
    const { lesson, state } = breaker;
    return `${lesson.code} ${lesson.title}, ${STATE_WORD()[state]}${isPosition ? KB.t('view.next.lesson') : ''}`;
  }

  function paint(geo, options) {
    const { position, run, focusKey, onToggle } = options;
    const svg = s('svg', {
      class: `cm cm--${geo.mode}`,
      viewBox: `0 0 ${geo.width} ${geo.height}`,
      width: geo.width,
      height: geo.height,
      role: 'group',
      'aria-label': KB.t('view.course.map.use.arrow.keys.to.move.between.lessons.and.enter.to.open.on'),
    });

    const liveLength = (feeder) => feeder.segments
      .filter((segment) => segment.live)
      .reduce((sum, segment) => sum + segment.length, 0);
    const leadLength = geo.lead ? geo.lead.length : 0;
    const furthest = Math.max(...geo.feeders.map((feeder) => feeder.start + liveLength(feeder)), leadLength, 1);
    const scale = RUN_MS / furthest;

    if (geo.lead) {
      svg.append(
        s('path', { class: 'cm-lead', d: geo.lead.d }),
        livePath(geo.lead.d, run, 0, geo.lead.length, scale, 'cm-lead is-live'),
      );
    }
    const { source } = geo;
    svg.append(s('g', { class: 'cm-source' },
      s('circle', { cx: source.x, cy: source.y, r: source.r }),
      s('path', {
        d: `M${source.x - source.r * 0.6} ${source.y}c${source.r * 0.3} ${-source.r * 0.9} ${source.r * 0.3} ${-source.r * 0.9} ${source.r * 0.6} 0s${source.r * 0.3} ${source.r * 0.9} ${source.r * 0.6} 0`,
      })));
    svg.append(s('text', { class: 'cm-source-name', x: source.labelX, y: source.labelY }, SOURCE_LABEL()));

    if (geo.bus) {
      const { x1, x2, y, sourceX } = geo.bus;
      svg.append(s('path', { class: 'cm-bus', d: `M${x1} ${y}H${x2}` }));
      for (const to of [x2, x1]) {
        svg.append(livePath(`M${sourceX} ${y}H${to}`, run, leadLength, Math.abs(to - sourceX) * BUS_SPEED, scale, 'cm-bus is-live'));
      }
    }
    if (geo.spine) {
      const { x, y1, y2 } = geo.spine;
      svg.append(
        s('path', { class: 'cm-bus', d: `M${x} ${y1}V${y2}` }),
        livePath(`M${x} ${y1}V${y2}`, run, 0, y2 - y1, scale, 'cm-bus is-live'),
      );
    }

    for (const feeder of geo.feeders) {
      const group = s('g', { class: 'cm-feeder', style: `--track:${feeder.track.hueVar}` });
      let at = feeder.start;
      for (const segment of feeder.segments) {
        group.append(s('path', { class: segment.future ? 'cm-line is-future' : 'cm-line', d: segment.d }));
      }
      for (const segment of feeder.segments) {
        if (segment.live && segment.length > 0) {
          group.append(livePath(segment.d, run, at, segment.length, scale, 'cm-line is-live'));
          at += segment.length;
        }
      }
      group.append(transformer(feeder.transformer, run, feeder.start, scale));
      group.append(loadArrow(feeder.load));
      group.append(textLines(feeder.label, feeder.label.font));

      if (feeder.toggle) {
        const { toggle } = feeder;
        const word = toggle.open ? KB.t('view.collapse') : KB.t('view.expand');
        const button = s('g', {
          class: 'cm-toggle',
          role: 'button',
          tabindex: focusKey === toggle.key ? '0' : '-1',
          'aria-expanded': String(toggle.open),
          'aria-label': KB.t('view.map.toggle', { number: feeder.track.number, title: feeder.track.title, count: toggle.count.text, action: word }),
          'data-col': toggle.col,
          'data-row': toggle.row,
          'data-key': toggle.key,
          onclick: () => onToggle(feeder.track.id),
          onkeydown: (event) => {
            if (event.key === 'Enter' || event.key === ' ') {
              event.preventDefault();
              onToggle(feeder.track.id);
            }
          },
        },
        s('rect', { class: 'cm-hit', ...toggle.hit }),
        s('text', { class: 'cm-count', x: toggle.count.x, y: toggle.count.y, 'text-anchor': 'end' }, toggle.count.text));
        group.append(button);
      }

      for (const breaker of feeder.breakers) {
        const isPosition = breaker.lesson === position;
        const link = s('a', {
          class: 'cm-link',
          href: `#ders-${breaker.lesson.id}`,
          tabindex: focusKey === breaker.lesson.id ? '0' : '-1',
          'aria-label': ariaFor(breaker, isPosition),
          'data-col': breaker.col,
          'data-row': breaker.row,
          'data-key': breaker.lesson.id,
          'data-lesson': breaker.lesson.id,
        },
        s('rect', { class: 'cm-hit', ...breaker.hit }),
        breakerMark(breaker, isPosition),
        breaker.code ? s('text', { class: 'cm-code', x: breaker.code.x, y: breaker.code.y }, breaker.code.text) : null,
        breaker.flag ? s('text', { class: 'cm-flag', x: breaker.flag.x, y: breaker.flag.y }, KB.t('view.next.2')) : null,
        breaker.title ? textLines(breaker.title, isPosition ? 'cm-title is-position' : 'cm-title') : null);
        group.append(link);
      }
      svg.append(group);
    }
    return svg;
  }

  function legendSymbol(cssClass) {
    return s('svg', { class: 'cm-key', viewBox: '0 0 18 18', width: 18, height: 18, 'aria-hidden': 'true' },
      s('rect', { class: cssClass, x: 2, y: 2, width: 14, height: 14 }));
  }

  function legendLine(cssClass, hue) {
    return s('svg', {
      class: 'cm-key',
      viewBox: '0 0 28 18',
      width: 28,
      height: 18,
      'aria-hidden': 'true',
      style: hue ? `--track:${hue}` : null,
    }, s('path', { class: cssClass, d: 'M0 9H28' }));
  }

  function legend() {
    const firstHue = KB.data.tracks[0] ? KB.data.tracks[0].hueVar : 'var(--ink)';
    return h('div', { class: 'cmap__legend' },
      h('ul', null,
        h('li', null, legendSymbol('cm-bk cm-bk--closed'), KB.t('view.closed.breaker.lesson.complete')),
        h('li', null, legendSymbol('cm-bk cm-bk--open'), KB.t('view.open.breaker.lesson.unread')),
        h('li', null, legendSymbol('cm-bk cm-bk--plan'), KB.t('view.dashed.outline.planned.lesson.text.pending')),
        h('li', null, legendLine('cm-line is-live', firstHue), KB.t('view.colored.line.energized.section')),
        h('li', null, legendLine('cm-line'), KB.t('view.gray.line.de.energized.section'))),
      h('p', null, KB.t('view.colors.follow.the.north.american.control.room.convention.red.means.clo')));
  }

  // The text equivalent of the drawing, also useful as a plain contents list.
  function textList() {
    return h('details', { class: 'cmap__list' },
      h('summary', null, KB.t('view.show.the.map.as.a.list')),
      h('ol', null, KB.data.tracks.map((track) => {
        const rows = feederStates(track);
        const done = rows.filter((row) => row.state === 'closed').length;
        return h('li', null,
          h('p', { class: 'cmap__list-track' }, KB.t('view.map.track.progress', { title: track.title, done: fmt.int(done), total: fmt.int(rows.length) })),
          h('ol', null, rows.map(({ lesson, state }) => h('li', null,
            h('a', { href: `#ders-${lesson.id}` }, lesson.title), ` (${STATE_WORD()[state]})`))));
      })));
  }

  function tipFor(lesson, state) {
    const minutes = lesson.minutes ? KB.t('view.minutes', { count: fmt.int(lesson.minutes) }) : '';
    return [
      h('strong', null, `${lesson.code} ${lesson.title}`),
      h('span', null, [STATE_WORD()[state], minutes].filter(Boolean).join(', ')),
    ];
  }

  KB.courseMap = function courseMap(host) {
    const draw = h('div', { class: 'cmap__draw' });
    const root = h('section', { class: 'cmap', 'aria-label': KB.t('view.course.map') }, draw, legend());
    let list = textList();
    list.open = Boolean(savedPresentation && savedPresentation.listOpen);
    root.append(list);
    host.append(root);

    const tracks = KB.data.tracks;
    const availableIds = new Set(tracks.map((track) => track.id));
    const expanded = new Set(savedPresentation
      ? savedPresentation.expanded.filter((id) => availableIds.has(id)) : []);
    const position = KB.progress.next();
    if (!savedPresentation) {
      if (position) expanded.add(position.track.id);
      else if (tracks[0]) expanded.add(tracks[0].id);
      if (tracks.length <= 3) tracks.forEach((track) => expanded.add(track.id));
    }

    let width = 0;
    let focusKey = position ? position.id : tracks[0] ? tracks[0].id : null;

    const render = (run, keepFocus) => {
      const available = draw.clientWidth;
      if (!available) return;
      width = available;
      const here = KB.progress.next();
      const strips = window.innerWidth < STRIP_BELOW || (available - 16) / tracks.length < MIN_COLUMN;
      const geo = strips
        ? layoutStrips(tracks, available, here, expanded)
        : layoutColumns(tracks, available, here);
      const keys = geo.feeders.flatMap((feeder) => [
        ...(feeder.toggle ? [feeder.toggle.key] : []),
        ...feeder.breakers.map((breaker) => breaker.lesson.id),
      ]);
      if (!keys.includes(focusKey)) [focusKey] = keys;
      const svg = paint(geo, {
        position: here,
        run,
        focusKey,
        onToggle: (trackId) => {
          if (expanded.has(trackId)) expanded.delete(trackId);
          else expanded.add(trackId);
          focusKey = trackId;
          render(false, true);
        },
      });
      draw.replaceChildren(svg);
      KB.ui.rovingGrid(svg, '[data-key]');
      if (keepFocus) {
        const target = svg.querySelector(`[data-key="${CSS.escape(String(focusKey))}"]`);
        if (target) target.focus();
      }
      svg.addEventListener('focusin', (event) => {
        const item = event.target instanceof Element ? event.target.closest('[data-key]') : null;
        if (item) focusKey = item.getAttribute('data-key');
      });
      if (geo.mode === 'columns') {
        const reveal = (event) => {
          const link = event.target instanceof Element ? event.target.closest('.cm-link') : null;
          if (!link) return;
          const lesson = KB.idx.lessonMeta.get(link.getAttribute('data-lesson'));
          KB.ui.tip.show(link.querySelector('.cm-bk'), tipFor(lesson, stateOf(lesson)));
        };
        svg.addEventListener('pointerover', reveal);
        svg.addEventListener('focusin', reveal);
        svg.addEventListener('pointerout', () => KB.ui.tip.hide());
        svg.addEventListener('focusout', () => KB.ui.tip.hide());
      }
    };

    const refresh = () => {
      render(false, false);
      const fresh = textList();
      fresh.open = list.open;
      list.replaceWith(fresh);
      list = fresh;
    };

    const stopProgress = KB.on('progress', refresh);

    let observer = null;
    if ('ResizeObserver' in window) {
      observer = new ResizeObserver(() => {
        if (draw.clientWidth && draw.clientWidth !== width) render(false, false);
      });
      observer.observe(draw);
    }
    const onResize = () => {
      if (draw.clientWidth) render(false, false);
    };
    window.addEventListener('resize', onResize);

    // The layout measures text, so the faces must be in before the first draw. Fonts are
    // embedded and decode in milliseconds; the timer only guards a browser that never answers.
    let started = false;
    const first = () => {
      if (started || !root.isConnected) return;
      started = true;
      render(!KB.reducedMotion() && KB.firstEnergisation(), false);
    };
    if (document.fonts && document.fonts.load) {
      Promise.all([LABEL_FONT, LABEL_FONT_SMALL, ROW_FONT, HEAD_FONT].map((font) => document.fonts.load(font))).then(first, first);
      window.setTimeout(first, 400);
    } else {
      first();
    }

    let stopped = false;
    return () => {
      if (stopped) return;
      stopped = true;
      savedPresentation = { expanded: [...expanded], listOpen: list.open };
      stopProgress();
      if (observer) observer.disconnect();
      window.removeEventListener('resize', onResize);
      KB.ui.tip.hide();
    };
  };
})();
