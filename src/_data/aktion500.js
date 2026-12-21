/**
 * Campaign "500 kostenlose Pentests" (landing pages /gewinnspiel-2026 and /en/gewinnspiel-2026).
 *
 * The registrations arrive by Formspree (same endpoint as the demo and
 * application forms, told apart by `_subject` and `source`).
 *
 * No count (brief of 2026-12-22): the pages show no number of free places
 * and nothing counts the registrations. A live counter stood on the pages
 * for a few hours that day (a Vercel function with a Redis store) and was
 * taken down again; in its place the hero says "Beeil dich, um unter den
 * ersten 500 zu sein." Formspree is the list of the registrations.
 *
 * `BEENDET` ends the campaign by hand: set it to true once all places are
 * given out. The pages are then built without the form and say that the
 * campaign is over because all pentest tickets are given out (wording of
 * 2026-12-22; it replaces the waiting list of 2026-12-18).
 */
const TOTAL = 500;

const BEENDET = false;

module.exports = {
  total: TOTAL,
  ausgebucht: BEENDET,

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
