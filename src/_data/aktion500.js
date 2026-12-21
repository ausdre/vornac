/**
 * Campaign "500 kostenlose Pentests" (landing pages /gewinnspiel-2026 and /en/gewinnspiel-2026).
 *
 * The registrations arrive by Formspree (same endpoint as the demo and
 * application forms, told apart by `_subject` and `source`).
 *
 * The count (brief of 2026-12-22): the pages show the free places, the number
 * goes down with every submitted form and starts at 424 of 500. `VERGEBEN`
 * below is that start value: the places taken before the counter started.
 * The pages are built with it; in the browser, the script replaces it with
 * the live count from /api/aktion500 (api/aktion500.js), which adds the
 * registrations counted since. Do not raise `VERGEBEN` to follow the
 * registrations: they would be counted twice.
 *
 * At 0 free places the campaign is over: the pages take no more
 * registrations and say that all pentest tickets are given out (brief of
 * 2026-12-22; this replaces the waiting list of 2026-12-18). The live count
 * switches the open page over in the browser. `VERGEBEN >= TOTAL` builds the
 * pages in that state without a form: set it once the campaign has ended.
 */
const TOTAL = 500;

// Places taken before the live counter started: 424 of 500 are free at the start.
const VERGEBEN = 76;

// Days a company has to sign the test authorization before its place is released.
// Since 2026-12-21 no template prints this figure: the deadline was taken off
// both pages (brief of that day). Whether it still applies is kept outside the site.
const FRIST_TAGE = 7;

const vergeben = Math.max(0, Math.min(TOTAL, VERGEBEN));

module.exports = {
  total: TOTAL,
  vergeben,
  frei: TOTAL - vergeben,
  ausgebucht: vergeben >= TOTAL,
  // Share of places taken, for the bar under the figure (0 to 100).
  prozent: Math.round((vergeben / TOTAL) * 1000) / 10,
  fristTage: FRIST_TAGE,

  // Formspree endpoint. Shared with the demo and application forms; a separate
  // form or an own backend only needs this URL changed.
  endpoint: "https://formspree.io/f/meoyrzog",

  // Campaign tag for every link from the campaign pages to another page of
  // the site (brief of 2026-12-18): partials/aktion500-form-script.njk appends
  // these parameters, so that the pages a visitor opens from here show the
  // campaign as their source. The same `utm_campaign` belongs on the links
  // that lead to the campaign pages (heise, newsletters, ads).
  utm: {
    utm_source: "500heisegiveaway",
    utm_medium: "landingpage",
    utm_campaign: "500heisegiveaway"
  },

  // Seasonal hero (brief of 2026-12-18: the page mentions Christmas). Only
  // shown while places are free. Set to false after the holidays: the hero
  // then falls back to "500 Pentests. Kostenlos." / "500 pentests. Free."
  weihnachten: true,

  // What one free pentest covers (brief of 2026-12-18; scope and kind of test
  // follow § 1 to § 3 of the terms in aktion500Bedingungen.js). The section
  // "Das ist enthalten" only renders when this list has entries. The entries
  // "Tempo" (start when capacity is free, report the same day on average) and
  // "Einlösung" (date named by the company, until the end of 2027) were
  // removed on 2026-12-21 (brief of that day). The last day for redeeming
  // ("bis März 2027", brief of 2026-12-21, before that "bis Ende 2027")
  // stands in the rules of the campaign of both templates only: the pages
  // have had no FAQ since 2026-12-21 (brief of that day).
  // "Ergebnis": VORNAC reports vulnerabilities only and delivers no
  // audit-ready report (brief of 2026-12-21). The entry therefore no longer
  // promises "the full report as with every VORNAC pentest" or an executive
  // summary, as the brief of 2026-12-18 had it. The same statement stands in
  // the rules of the campaign in both templates.
  umfang: [
    {
      de: { titel: "Umfang", text: "Eine einzelne Anwendung, die öffentlich über das Internet erreichbar ist: eine Webanwendung, eine eigenständige API oder das Backend einer mobilen App." },
      en: { titel: "Scope", text: "A single application that is publicly reachable over the internet: a web application, a standalone API or the backend of a mobile app." }
    },
    {
      de: { titel: "Prüfung", text: "Blackbox-Test aus der Sicht eines externen Angreifers, ohne Zugangsdaten und ohne Quellcode." },
      en: { titel: "Test", text: "Black-box test from the perspective of an external attacker, without access credentials and without source code." }
    },
    {
      de: { titel: "Ergebnis", text: "Alle Befunde mit Proof of Concept und ausführlicher Beschreibung der Schwachstelle. Kein auditfähiger Bericht." },
      en: { titel: "Result", text: "All findings with proof of concept and a detailed description of the vulnerability. No audit-ready report." }
    }
  ]
};
