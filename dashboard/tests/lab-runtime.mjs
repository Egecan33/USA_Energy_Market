import vm from 'node:vm';
import { readFileSync, readdirSync } from 'node:fs';
import { documentStub } from './lab-dom.mjs';

export function loadLabRuntime() {
  const context = { window: {}, document: documentStub(), URL, console };
  vm.createContext(context);
  const run = (file) => vm.runInContext(readFileSync(new URL(`../${file}`, import.meta.url), 'utf8'), context);
  run('app/00-core.js');
  const KB = context.window.KB; context.KB = KB;
  KB.language = 'en';
  const messages = { en: {}, tr: {} };
  KB.addMessages = (rows) => Object.keys(rows).forEach((lang) => Object.assign(messages[lang], rows[lang]));
  KB.t = (key, params = {}) => (messages[KB.language][key] || key).replace(/\{(\w+)\}/g, (_, name) => params[name] ?? `{${name}}`);
  KB.ui = { nextId: (() => { let id = 0; return () => `test-${++id}`; })() };
  run('app/01-text.js');
  // The test explicitly loads the calculator copy when it exists, so missing copy is a failure.
  if (readdirSync(new URL('../app/', import.meta.url)).includes('01-zlab-copy.js')) run('app/01-zlab-copy.js');
  run('app/06-chart.js');
  run('app/07-lab.js');
  for (const file of readdirSync(new URL('../labs/', import.meta.url))) run(`labs/${file}`);
  return { KB, context };
}

