export function currentLang(i18nLanguage) {
  return i18nLanguage?.startsWith("en") ? "en" : "tr";
}

export function pick(obj, field, lang) {
  return obj[`${field}_${lang}`];
}
