/**
 * Page registry: maps each logical page to its EN and DE URLs.
 *
 * Used by:
 *   - hreflang tag generation (every page links to its counterpart)
 *   - footer language switcher (links to the right counterpart, not just /)
 *   - smart auto-redirect script (knows where to send a German user
 *     who landed on the English version of this page)
 *   - sitemap.xml generation
 *
 * NOTE: keys must match the `i18nKey` declared in each page's front-matter.
 *
 * Dynamic entries: per-research-domain pages are appended at the bottom by
 * deriving from src/_data/research.js. Each gets the key `research-<id>`
 * matching the i18nKey set in the paginated template. Press releases come
 * from src/_data/pressReleases.js the same way (key `press-release-<id>`,
 * one slug per language under /presse and /en/press).
 */
const research = require("./research.js");
const pressReleases = require("./pressReleases.js");

// URL scheme: German is the root locale, English is prefixed with /en.
//   de: "/pentesting"   en: "/en/pentesting"
const EN = "/en";
const STATIC_PAGES = [
  { key: "index",                              en: `${EN}`,                                     de: "/" },
  { key: "pentesting",                         en: `${EN}/pentesting`,                         de: "/pentesting" },
  { key: "ot-pentesting",                      en: `${EN}/ot-pentesting`,                      de: "/ot-pentesting" },
  { key: "ctem",                               en: `${EN}/ctem`,                               de: "/ctem" },
  { key: "research",                           en: `${EN}/research`,                           de: "/research" },
  { key: "glossary",                           en: `${EN}/glossary`,                           de: "/glossary" },
  { key: "about",                              en: `${EN}/about`,                              de: "/about" },
  { key: "press",                              en: `${EN}/press`,                              de: "/presse" },
  { key: "customers",                          en: `${EN}/customers`,                          de: "/customers" },
  { key: "apply",                              en: `${EN}/apply`,                              de: "/apply" },
  { key: "industries",                         en: `${EN}/industries`,                         de: "/industries" },
  { key: "industries-automotive",              en: `${EN}/industries-automotive`,              de: "/industries-automotive" },
  { key: "industries-critical-infrastructure", en: `${EN}/industries-critical-infrastructure`, de: "/industries-critical-infrastructure" },
  { key: "industries-enterprise",              en: `${EN}/industries-enterprise`,              de: "/industries-enterprise" },
  { key: "industries-financial-services",      en: `${EN}/industries-financial-services`,      de: "/industries-financial-services" },
  { key: "industries-insurance",               en: `${EN}/industries-insurance`,               de: "/industries-insurance" },
  { key: "faq",                                en: `${EN}/faq`,                                de: "/faq" },
  { key: "legal",                              en: `${EN}/legal`,                              de: "/legal" },
  // Vulnerability reporting: the Policy URLs in well-known/security.txt point here.
  { key: "security",                           en: `${EN}/security`,                           de: "/security" },
  // Vendor Assessment (on the German page: Lieferantenprüfung): rating and penetration test of suppliers and service providers.
  { key: "vendor-assessment",                  en: `${EN}/vendor-assessment`,                  de: "/vendor-assessment" },
  // BAS (Breach and Attack Simulation): internal attack simulation over VPN or with the On-Premises Device on site.
  // Until 2026-12-29 the offer was called ABS (Assumed Breach Simulation) and lived at /abs; vercel.json redirects.
  // Styles, partials and scripts keep their abs- names.
  { key: "bas",                                en: `${EN}/bas`,                                de: "/bas" },
  // VORNAC v7: the AI model behind the pentests, with its result in the AgentCyberRange benchmark.
  { key: "vornac-v7",                          en: `${EN}/vornac-v7`,                          de: "/vornac-v7" },
  // Wissen (German first; `en: null` until the English version exists).
  { key: "wissen",                             en: null,                                       de: "/wissen" },
  { key: "wissen-nis2-wirksamkeitspruefung",   en: null,                                       de: "/wissen/nis2-wirksamkeitspruefung" },
  { key: "wissen-automatisierte-penetrationstests", en: null,                                  de: "/wissen/automatisierte-penetrationstests" },
  { key: "wissen-nis2-anbieter",               en: null,                                       de: "/wissen/nis2-anbieter" },
  { key: "wissen-dora-resilienztests",         en: null,                                       de: "/wissen/dora-resilienztests" },
  { key: "wissen-breach-and-attack-simulation", en: null,                                      de: "/wissen/breach-and-attack-simulation" },
  { key: "wissen-ctem-in-der-praxis",          en: null,                                       de: "/wissen/ctem-in-der-praxis" },
  // Vergleiche (German only): hub plus one page per competitor keyword.
  { key: "vergleich",                          en: null,                                       de: "/vergleich" },
  { key: "vergleich-pentera-alternative",      en: null,                                       de: "/vergleich/pentera-alternative" },
  { key: "vergleich-horizon3-alternative",     en: null,                                       de: "/vergleich/horizon3-alternative" },
  { key: "vergleich-cymulate-alternative",     en: null,                                       de: "/vergleich/cymulate-alternative" },
  { key: "vergleich-picus-alternative",        en: null,                                       de: "/vergleich/picus-alternative" },
  { key: "vergleich-xbow-alternative",         en: null,                                       de: "/vergleich/xbow-alternative" },
  { key: "vergleich-fleuret-alternative",      en: null,                                       de: "/vergleich/fleuret-alternative" },
  // Campaign "500 kostenlose Pentests". noindex: reached from the campaign links, not from search.
  // offline since 2026-12-23 (brief of that day: take the page offline, do not delete it):
  // both URLs answer 404. Remove `offline: true` to put the pages back.
  { key: "gewinnspiel-2026",                       en: `${EN}/gewinnspiel-2026`,                       de: "/gewinnspiel-2026", noindex: true, offline: true }
  // An entry may carry `noindex: true` (page with meta noindex): it stays out of the sitemap and gets no Markdown twin.
  // An entry may carry `offline: true`: templates, styles and data stay in the repo, but the build
  // writes no page for either language (src/src.11tydata.js, `permalink`), so the URLs answer 404.
];

const RESEARCH_DOMAIN_PAGES = research.domains.map((d) => ({
  key: `research-${d.id}`,
  en: `${EN}/research/${d.id}`,
  de: `/research/${d.id}`
}));

const RESEARCH_NOTE_PAGES = research.allNotes.map((n) => ({
  key: `research-note-${n.id}`,
  en: `${EN}/research/${n.domain}/${n.id}`,
  de: `/research/${n.domain}/${n.id}`
}));

const PRESS_RELEASE_PAGES = pressReleases.list.map((r) => ({
  key: r.key,
  en: r.url.en,
  de: r.url.de
}));

module.exports = [
  ...STATIC_PAGES,
  ...PRESS_RELEASE_PAGES,
  ...RESEARCH_DOMAIN_PAGES,
  ...RESEARCH_NOTE_PAGES
];
