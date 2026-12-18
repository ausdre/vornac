/**
 * Campaign "500 kostenlose Pentests" (landing pages /gewinnspiel-2026 and /en/gewinnspiel-2026).
 *
 * The site is static, so nothing here counts by itself. The registrations
 * arrive by Formspree (same endpoint as the demo and application forms, told
 * apart by `_subject` and `source`); places, the queue and the 7-day signing
 * deadline are kept outside the site. Whoever keeps that list updates
 * `VERGEBEN` below and deploys. From `VERGEBEN >= TOTAL` on the page builds in
 * waiting-list mode: other headline, other form copy, other `_subject`, and
 * the explicit note that the waiting list promises no pentest.
 *
 * `vergeben` counts places that are reserved or signed. A place whose test
 * authorization (Freigabeerklärung) was not signed within `fristTage` is free again
 * and no longer counts.
 */
const TOTAL = 500;

// Reserved or signed places. Maintained by hand; 0 until the campaign starts.
const VERGEBEN = 0;

// Days a company has to sign the test authorization before its place is released.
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
  // "Das ist enthalten" only renders when this list has entries. The last
  // day for redeeming a place ("bis Ende 2027") also stands in the conditions
  // and in the FAQ of both templates: change all three together.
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
      de: { titel: "Ergebnis", text: "Der vollständige Bericht wie bei jedem Pentest von VORNAC: alle Befunde mit Proof of Concept und ausführlicher Beschreibung der Schwachstelle, dazu eine Management-Zusammenfassung." },
      en: { titel: "Result", text: "The full report, as with every VORNAC pentest: all findings with proof of concept and a detailed description of the vulnerability, plus an executive summary." }
    },
    {
      de: { titel: "Tempo", text: "Die Pentests der Aktion starten nicht alle gleichzeitig, sondern sobald Kapazität frei ist. Nach dem Start liegt der Bericht im Durchschnitt noch am selben Tag vor." },
      en: { titel: "Speed", text: "The pentests of the campaign do not all start at the same time, but as soon as capacity is free. Once a pentest has started, the report is ready the same day on average." }
    },
    {
      de: { titel: "Einlösung", text: "Das Unternehmen nennt den gewünschten Termin. Einlösbar ist der Pentest bis Ende 2027." },
      en: { titel: "Redeeming", text: "The company names the date it would like. The pentest can be redeemed until the end of 2027." }
    }
  ]
};
