// Minimal DOM surface for the real runtime; events and text follow the browser API.
export class Element {
  constructor(tag = 'div', text = '') { this.tagName = tag; this.nodeType = tag === '#text' ? 3 : 1; this.children = []; this.attrs = {}; this.events = {}; this.style = {}; this.hidden = false; this._text = text; this.clientWidth = 600; this.classList = { add: (...names) => { this.attrs.class = [...new Set([...(this.attrs.class || '').split(' '), ...names])].join(' ').trim(); }, toggle: (name, on) => { const names = new Set((this.attrs.class || '').split(' ')); if (on) names.add(name); else names.delete(name); this.attrs.class = [...names].join(' '); } }; }
  appendChild(child) { this.children.push(child); child.parentNode = this; return child; }
  append(...children) { for (const child of children.flat(Infinity)) if (child !== null && child !== undefined) this.appendChild(typeof child === 'object' ? child : new Element('#text', String(child))); }
  replaceChildren(...children) { this.children = []; this._text = ''; this.append(...children); }
  insertBefore(child, before) { const i = this.children.indexOf(before); if (i < 0) this.appendChild(child); else this.children.splice(i, 0, child); }
  setAttribute(key, value) { this.attrs[key] = String(value); if (key === 'hidden') this.hidden = true; if (key === 'open') this.open = true; }
  getAttribute(key) { return this.attrs[key] ?? null; }
  removeAttribute(key) { delete this.attrs[key]; }
  addEventListener(key, fn) { (this.events[key] ||= []).push(fn); }
  removeEventListener(key, fn) { this.events[key] = (this.events[key] || []).filter((listener) => listener !== fn); }
  dispatch(key, extra = {}) { for (const fn of this.events[key] || []) fn({ target: this, preventDefault() {}, ...extra }); }
  get textContent() { return this._text + this.children.map((child) => child.textContent).join(''); }
  set textContent(text) { this._text = String(text); this.children = []; }
  get lastElementChild() { return this.children.filter((child) => child.nodeType === 1).at(-1); }
  get lastChild() { return this.children.at(-1); }
  get valueAsNumber() { return this.value === '' ? NaN : Number(this.value); }
  getBoundingClientRect() { return { left: 0, width: this.clientWidth }; }
  querySelectorAll(selector) { const match = (el) => selector.startsWith('.') ? (el.attrs.class || '').split(' ').includes(selector.slice(1)) : el.tagName === selector; return this.children.flatMap((child) => [...(match(child) ? [child] : []), ...child.querySelectorAll(selector)]); }
  querySelector(selector) { return this.querySelectorAll(selector)[0] || null; }
}
export const documentStub = () => ({ createElement: (tag) => new Element(tag), createElementNS: (_, tag) => new Element(tag), createTextNode: (text) => new Element('#text', text), activeElement: null });
