// Inline SVG charts for labs. Marks follow the dataviz spec: 2px lines, hairline solid grid,
// value at the tip, a legend for two or more series, text in text tokens, a table twin, and
// the same readout on hover and on keyboard focus.
(function () {
  'use strict';

  const KB = window.KB;
  const { h, s, fmt } = KB;

  const PLOT_HEIGHT = 230;
  const AXIS_BAND = 44;
  const TOP = 10;

  const seriesColor = (index) => `var(--series-${(index % 3) + 1})`;

  function niceStep(range, count) {
    const raw = range / count;
    const magnitude = 10 ** Math.floor(Math.log10(raw));
    const scaled = raw / magnitude;
    const step = scaled <= 1 ? 1 : scaled <= 2 ? 2 : scaled <= 5 ? 5 : 10;
    return step * magnitude;
  }

  function ticks(low, high, count) {
    if (low === high) {
      const pad = Math.abs(low) * 0.1 || 1;
      return ticks(low - pad, high + pad, count);
    }
    const step = niceStep(high - low, count);
    const start = Math.floor(low / step) * step;
    const end = Math.ceil(high / step) * step;
    const values = [];
    for (let i = 0; start + i * step <= end + step / 2; i += 1) values.push(start + i * step);
    return values;
  }

  function lineChart(host, spec, state) {
    const { series } = spec;
    const width = Math.max(260, host.clientWidth || 520);
    const xs = series[0] ? series[0].points.map((point) => point[0]) : [];
    if (!xs.length) return;

    const allY = series.flatMap((one) => one.points.map((point) => point[1]));
    const yTicks = ticks(Math.min(...allY), Math.max(...allY), 4);
    const xTicks = ticks(Math.min(...xs), Math.max(...xs), width < 420 ? 3 : 5);
    const yMin = yTicks[0];
    const yMax = yTicks[yTicks.length - 1];
    const xMin = xTicks[0];
    const xMax = xTicks[xTicks.length - 1];
    const large = Math.max(Math.abs(yMin), Math.abs(yMax)) >= 10000;
    const tickText = spec.y.tick || (large ? fmt.compact : fmt.int);
    const left = Math.max(...yTicks.map((value) => tickText(value).length)) * 7.4 + 10;
    const labelRoom = width >= 560 && series.length <= 4 ? 132 : 12;
    const right = width - labelRoom;
    const bottom = TOP + PLOT_HEIGHT;
    const x = (value) => left + ((value - xMin) / (xMax - xMin || 1)) * (right - left);
    const y = (value) => bottom - ((value - yMin) / (yMax - yMin || 1)) * PLOT_HEIGHT;
    const xText = spec.x.format || fmt.int;
    const yText = spec.y.format || fmt.int;

    const svg = s('svg', {
      class: 'chart__svg',
      viewBox: `0 0 ${width} ${bottom + AXIS_BAND}`,
      width,
      height: bottom + AXIS_BAND,
      tabindex: '0',
      'data-focus-key': state.focusKey ? `${state.focusKey}:svg` : null,
      role: 'img',
      'aria-label': KB.t('chart.keyboard', { title: spec.title }),
    });

    for (const value of yTicks) {
      svg.append(
        s('line', { class: value === 0 ? 'chart__base' : 'chart__grid', x1: left, x2: right, y1: y(value), y2: y(value) }),
        s('text', { class: 'chart__tick', x: left - 8, y: y(value) + 4, 'text-anchor': 'end' }, tickText(value)),
      );
    }
    for (const value of xTicks) {
      svg.append(s('text', { class: 'chart__tick', x: x(value), y: bottom + 18, 'text-anchor': 'middle' }, xText(value)));
    }
    if (spec.x.label) {
      svg.append(s('text', { class: 'chart__tick', x: right, y: bottom + 38, 'text-anchor': 'end' }, spec.x.label));
    }

    series.forEach((one, index) => {
      const d = one.points.map((point, i) => `${i ? 'L' : 'M'}${x(point[0]).toFixed(1)} ${y(point[1]).toFixed(1)}`).join('');
      svg.append(s('path', { class: 'chart__line', d, stroke: seriesColor(index) }));
    });

    // Direct end labels, dropped when two would collide. The legend still names both.
    if (labelRoom > 12) {
      const ends = series.map((one, index) => {
        const last = one.points[one.points.length - 1];
        return { index, name: one.name, y: y(last[1]), value: last[1] };
      }).sort((a, b) => a.y - b.y);
      const roomy = ends.every((end, i) => i === 0 || end.y - ends[i - 1].y >= 32);
      if (roomy) {
        for (const end of ends) {
          svg.append(
            s('circle', { class: 'chart__dot', cx: right, cy: end.y, r: 4, fill: seriesColor(end.index) }),
            s('text', { class: 'chart__end', x: right + 9, y: end.y - 1 }, yText(end.value)),
            end.name.length <= 22 ? s('text', { class: 'chart__tick', x: right + 9, y: end.y + 13 }, end.name) : null,
          );
        }
      }
    }

    const nearestIndex = (value) => {
      let best = 0;
      xs.forEach((candidate, i) => {
        if (Math.abs(candidate - value) < Math.abs(xs[best] - value)) best = i;
      });
      return best;
    };

    const crosshair = s('g', { class: 'chart__cross' });
    svg.append(crosshair);
    const readout = h('div', { class: 'chart__readout', hidden: true });

    function drawCross(group, index, cssClass) {
      group.replaceChildren();
      const position = x(xs[index]);
      group.append(s('line', { class: cssClass, x1: position, x2: position, y1: TOP, y2: bottom }));
      series.forEach((one, i) => {
        if (!one.points[index]) return;
        group.append(s('circle', {
          class: 'chart__dot',
          cx: position,
          cy: y(one.points[index][1]),
          r: 4,
          fill: seriesColor(i),
        }));
      });
    }

    function showAt(index) {
      state.cursor = xs[index];
      state.visible = true;
      drawCross(crosshair, index, 'chart__hair');
      readout.replaceChildren(
        h('p', { class: 'chart__readout-x' }, `${spec.x.label || ''}: ${xText(xs[index])}`),
        ...series.filter((one) => one.points[index]).map((one) => h('p', { class: 'chart__readout-row' },
          h('span', { class: 'key-line', style: `background:${seriesColor(series.indexOf(one))}` }),
          h('strong', { class: 'num' }, yText(one.points[index][1])),
          ` ${one.name}`)),
      );
      readout.hidden = false;
      const position = x(xs[index]);
      const flip = position > width * 0.6;
      readout.style.left = flip ? 'auto' : `${position + 12}px`;
      readout.style.right = flip ? `${width - position + 12}px` : 'auto';
    }

    function hideReadout() {
      crosshair.replaceChildren();
      readout.hidden = true;
      state.visible = false;
    }

    if (spec.marker !== undefined && spec.marker !== null) {
      const fixed = s('g', { class: 'chart__marker' });
      svg.insertBefore(fixed, crosshair);
      drawCross(fixed, nearestIndex(spec.marker), 'chart__mark-line');
    }

    let keyIndex = nearestIndex(state.cursor ?? spec.marker ?? xs[0]);
    if (state.visible) showAt(keyIndex);

    svg.addEventListener('pointermove', (event) => {
      const box = svg.getBoundingClientRect();
      const px = ((event.clientX - box.left) / box.width) * width;
      keyIndex = nearestIndex(xMin + ((px - left) / (right - left || 1)) * (xMax - xMin));
      showAt(keyIndex);
    });
    svg.addEventListener('pointerleave', hideReadout);
    svg.addEventListener('focus', () => showAt(keyIndex));
    svg.addEventListener('blur', hideReadout);
    svg.addEventListener('keydown', (event) => {
      const delta = { ArrowRight: 1, ArrowLeft: -1 }[event.key];
      if (event.key === 'Escape') {
        hideReadout();
        return;
      }
      if (!delta) return;
      event.preventDefault();
      keyIndex = Math.max(0, Math.min(xs.length - 1, keyIndex + delta));
      showAt(keyIndex);
    });

    host.replaceChildren(
      h('p', { class: 'chart__title' }, spec.title),
      series.length > 1 ? h('ul', { class: 'chart__legend' }, series.map((one, i) => h('li', null,
        h('span', { class: 'key-line', style: `background:${seriesColor(i)}` }), one.name))) : null,
      h('div', { class: 'chart__plot' }, svg, readout),
      tableTwin(spec, xs, xText, yText, state),
    );
  }

  // The table view: every series at a thinned-out set of x values.
  function tableTwin(spec, xs, xText, yText, state) {
    const stride = Math.max(1, Math.ceil(xs.length / 12));
    const rows = xs.map((value, i) => ({ value, i })).filter((row) => row.i % stride === 0);
    const details = h('details', { class: 'chart__table' },
      h('summary', { 'data-focus-key': state.focusKey ? `${state.focusKey}:table` : null }, KB.t('chart.table')),
      h('div', { class: 'table-wrap' },
        h('table', { class: 'data-table' },
          h('thead', null, h('tr', null,
            h('th', { scope: 'col' }, spec.x.label || ''),
            spec.series.map((one) => h('th', { scope: 'col', class: 'is-right' }, one.name)))),
          h('tbody', null, rows.map((row) => h('tr', null,
            h('th', { scope: 'row' }, xText(row.value)),
            spec.series.map((one) => h('td', { class: 'is-right' }, one.points[row.i] ? yText(one.points[row.i][1]) : ''))))))));
    details.open = Boolean(state.tableOpen);
    details.addEventListener('toggle', () => { state.tableOpen = details.open; });
    return details;
  }

  // Horizontal bars from one zero baseline. Labels and values are always printed.
  function barChart(host, spec) {
    const items = spec.items || [];
    if (!items.length) return;
    const format = spec.format || fmt.int;
    const peak = Math.max(...items.map((item) => Math.abs(item.value)), 1);
    const hasNegative = items.some((item) => item.value < 0);
    const rows = items.map((item) => {
      const share = (Math.abs(item.value) / peak) * (hasNegative ? 42 : 84);
      const start = hasNegative ? (item.value < 0 ? 50 - share : 50) : 0;
      return h('tr', null,
        h('th', { scope: 'row' }, item.label),
        h('td', null, h('div', { class: 'bars__track' },
          h('span', {
            class: item.value < 0 ? 'bars__bar is-negative' : 'bars__bar',
            style: `left:${start.toFixed(2)}%;width:${share.toFixed(2)}%`,
          }))),
        h('td', { class: 'bars__value num' }, format(item.value)));
    });
    host.replaceChildren(
      h('p', { class: 'chart__title' }, spec.title),
      h('table', { class: 'bars' }, h('tbody', null, rows)),
    );
  }

  function save(host, state) {
    const details = host.querySelector('.chart__table');
    if (details) state.tableOpen = details.open;
  }

  KB.chart = {
    save,
    draw(host, spec, state = {}) {
      // A resize can redraw immediately after the router restores language focus.
      // Reuse its semantic resolver so replacing the chart cannot strand that focus.
      const active = document.activeElement;
      const restoreFocus = active && host.contains(active) && KB.captureFocus
        ? KB.captureFocus(active) : null;
      save(host, state);
      if (!spec) {
        host.replaceChildren();
        return;
      }
      if (spec.type === 'bar') barChart(host, spec);
      else lineChart(host, spec, state);
      if (restoreFocus) restoreFocus();
    },
  };
})();
