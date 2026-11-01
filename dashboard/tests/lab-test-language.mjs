// Existing numerical/pedagogic examples explicitly select their original Turkish copy.
export function selectLabLanguage(lab, language = 'tr') {
  const mount = lab.mount;
  lab.mount = function localizedMount(element, api) {
    const copy = lab.strings[language];
    return mount.call(lab, element, {
      ...api,
      t: (key, params = {}) => copy[key].replace(/\{(\w+)\}/g, (_, name) => params[name] ?? `{${name}}`),
    });
  };
  return lab;
}
