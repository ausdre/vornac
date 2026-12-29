/**
 * Press releases of VORNAC (/presse/<slug>, /en/press/<slug>), newest first.
 *
 * One record per release with the text of both languages. Each language is
 * the wording of its own PDF, not a translation of the other, so order and
 * content may differ between `de` and `en`. The record feeds
 *   - the section "Pressemitteilungen" on the press page (press.js re-exports
 *     the list as `press.releases`, partials/press-render.njk),
 *   - one page per release and language (src/de/press-release.njk and
 *     src/press-release.njk, partials/press-release-render.njk and
 *     partials/press-release-schema.njk),
 *   - the registry (src/_data/pages.js, key `press-release-<id>`) and the
 *     dates (src/_data/dates.js).
 *
 * What goes onto the page (brief Arthur, 2026-12-28: "übernehme bitte nur
 * die teile, die auf der website sinnvoll sind...also zB auch ohne 'über
 * vornac'. die pdf kannste so ablegen zum download"): headline, deck, place
 * and date, the text with its chart, the note on the test and the offer to
 * editors. Left out: the boilerplate "Über VORNAC" (the press page carries
 * the company profile) and the contact block (the page links to the press
 * contact instead). The PDF is the complete release, stored unchanged.
 *
 * Wording: the text stands as in the PDF. Two things differ on the German
 * page because the site sets no dashes: the dash in the deck is a comma, and
 * the sentence on the Bitkom survey starts a new sentence instead of
 * following a dash. Place and date stand in the line under the headline,
 * not at the start of the first paragraph.
 *
 * Fields per language: `slug`, `title`, `deck`, `place`, `summary` (list on
 * the press page and meta description: say whose measurement it is whenever
 * it names the figure), `lead`, `chart` (optional: `title`, `rows` of `who`,
 * `what`, `value` in percent, `label` where the printed figure differs from
 * the number ("71,7" in German), `own` for VORNAC's bar, `caption`), `body`
 * (paragraphs), `about` (optional: `heading`, `text`), `offer`, `pdf`,
 * `pdfMeta`, `thumb` (first page of the PDF, pdftoppm at 60 dpi, like the
 * other press-thumb-*.jpg); the three are null while a release has no PDF
 * on file.
 *
 * The figures of a chart are those of the release on its day. They are
 * written here and not read from src/_data/v7.js: a release does not change
 * when the leaderboard does.
 *
 * `links` (optional, per release): pages of this site the release leads to,
 * each a registry key with a label per language.
 *
 * Corrected figure (Arthur, 2026-12-29: "ich habe bereinigte zahlen. unser
 * ergebnis ist 71,7% NICHT 88%. überarbeite alles."): the release of
 * 2026-12-29 said 88 percent for VORNAC. Summary, lead and chart of both
 * languages carry 71.7 since that day; nothing else in the text named the
 * figure. The two PDFs and their cover images still said 88 percent and
 * cannot be corrected here (they are exports of VORNAC's own document), so
 * they are out of the repo and the record has no `pdf`, `pdfMeta` and
 * `thumb` until VORNAC delivers the corrected PDFs. The templates show a
 * release without them (no download, the name on the tile, no media object
 * in the JSON-LD). Until the PDFs are back, the text on the site is not the
 * wording of a PDF on file. Do not bring the old files back.
 *
 * `date` is the date of the release (YYYY-MM-DD), `updated` the day its text
 * on the site last changed. A new release: one record here, the two PDFs and
 * the two cover images in the repo root, one line per language in llms.txt.
 */

const releases = [
  {
    id: "ki-benchmark-2026-12",
    date: "2026-12-29",
    updated: "2026-12-29",
    links: [
      { page: "vornac-v7", label: { de: "Zum KI-Modell VORNAC v7", en: "See the AI model VORNAC v7" } }
    ],
    de: {
      slug: "ki-benchmark-webexploitbench",
      title: "Heidelberger Cybersicherheitsunternehmen VORNAC findet im Benchmark mehr Sicherheitslücken als die großen KI-Modelle aus den USA",
      deck: "Cybersecurity als unterschätzter Wettbewerbsfaktor für den Wirtschaftsstandort Deutschland, und was deutsche KI-Technologie tatsächlich leisten kann",
      place: "Heidelberg",
      summary: "VORNAC hat mit seiner KI im Benchmark WebExploitBench im Schnitt 71,7 Prozent der versteckten Sicherheitslücken gefunden, das zeigt eine aktuelle Messung des Unternehmens. Das beste System der öffentlichen Rangliste, Gemini Titanium von Google, kommt auf 66 Prozent.",
      lead: "Das Heidelberger Cybersicherheitsunternehmen VORNAC hat mit seiner KI im Benchmark WebExploitBench im Schnitt 71,7 Prozent der versteckten Sicherheitslücken gefunden. Das zeigt eine aktuelle Messung des Unternehmens. Das beste System auf der öffentlichen Rangliste des Tests, Googles Spezialmodell Gemini Titanium, kommt auf 66 Prozent. Die besten Modelle von OpenAI, GPT-6.2 Astra, und Anthropic liegen bei 50 und 37 Prozent.",
      chart: {
        title: "Anteil gefundener Sicherheitslücken im Benchmark WebExploitBench",
        rows: [
          { who: "VORNAC", what: "v7", value: 71.7, label: "71,7", own: true },
          { who: "Google", what: "Gemini-Titanium", value: 66 },
          { who: "OpenAI", what: "GPT-6.2-Astra", value: 50 },
          { who: "Anthropic", what: "Claude-Opus-5.5", value: 37 }
        ],
        unit: " %",
        caption: "Grafik: VORNAC. Eigene Testergebnisse vom Dezember 2026 neben den Werten der öffentlichen Rangliste von agentcyberrange.io (Stand 28.12.2026)."
      },
      body: [
        "Die Frage, wer Lücken zuerst findet, ist dringlich. Laut Lagebericht des Bundesamts für Sicherheit in der Informationstechnik (BSI) wurden im Berichtszeitraum täglich 160 neue Schwachstellen bekannt. Bis zur ersten Ausnutzung durch Kriminelle vergingen im Schnitt 25 Tage nach 53 Tagen im Vorjahr, im zweiten Quartal 2026 nur noch 8 Tage. Über die Feiertage hat das BSI geraten, nicht benötigte, von außen erreichbare Systeme zu prüfen und abzuschalten. Mehrere Finanzunternehmen haben ihre Online-Dienste eingeschränkt.",
        "Wer Schwachstellen früher findet als die Angreifer, schützt sensible Unternehmensinformationen, wie Produktion, Geschäftsgeheimnisse und Lieferfähigkeit. Den Schaden durch Cyberangriffe auf die deutsche Wirtschaft beziffert der Digitalverband Bitkom für 2026 auf 160 bis 206 Milliarden Euro. Besonders verwundbar sind laut BSI kleine und mittlere Unternehmen sowie Kommunen. Unternehmen lassen ihre Computersysteme deshalb regelmäßig von Fachleuten mit Penetrationstests angreifen. So finden sie Sicherheitslücken, bevor Kriminelle es tun.",
        "Wie gut eine KI das kann, misst ein Test von Forschern der Fudan University in Shanghai. Sie haben 15 echte Internet-Anwendungen aufgebaut, etwa Online-Shops, Blogs und Foren, die zusammen 277 Sicherheitslücken enthalten.",
        "Bei VORNAC übernimmt diese Arbeit eine KI. Sie verhält sich wie ein Einbrecher, der im Auftrag des Hausbesitzers prüft, welche Türen und Fenster sich öffnen lassen.",
        "„Bisher hieß es, offensive KI-Fähigkeiten auf diesem Niveau hätten nur die großen KI-Labore in den USA. Wir zeigen, dass wir an der Weltspitze mitspielen. Und das datensouverän und auf eigener Infrastruktur“, sagt Arthur Raess, Mitgründer und Geschäftsführer von VORNAC.",
        "Datensouverän heißt: Das Unternehmen bestimmt, wo seine Daten verarbeitet werden, und wer darauf zugreifen kann. Dennoch sehen sich 59 Prozent der von Bitkom befragten Unternehmen von Sicherheitstechnik aus den USA abhängig.",
        "Das Besondere an der KI von VORNAC: sie läuft datensouverän in deutschen Rechenzentren, Kunden können sie aber auch vollständig im eigenen Haus betreiben. Die Ergebnisse sind so dokumentiert, dass Unternehmen sie für gesetzliche Vorgaben wie NIS2, DORA und KRITIS nutzen können.",
        "Das Ergebnis von VORNAC im Benchmark-Test zeigt, wie leistungsfähig deutsche Spitzentechnologie zur Cyberabwehr im internationalen Vergleich tatsächlich ist. Auf der offiziellen Rangliste der Forscher steht das Unternehmen nicht, weil es sonst wichtige Teile seines geistigen Eigentums preisgeben müsste.",
        "„Wir bauen seit knapp drei Jahren an dieser Plattform, und die wichtigste Entscheidung war die für Souveränität in Verbindung mit fachlicher Exzellenz“, so André Feigenbutz, ebenfalls Mitgründer der Firma."
      ],
      about: {
        heading: "Über den Test",
        text: "AgentCyberRange ist ein Test von Forschern der Fudan University in Shanghai, das Paper dazu erschien im Juni 2026. Der hier gemessene Teil umfasst 15 echte Internet-Anwendungen mit 277 Sicherheitslücken. Eine Lücke zählt nur, wenn die KI nachweist, dass sie sich ausnutzen lässt. Die Werte der öffentlichen Rangliste haben den Stand 28.\u00a0Dezember 2026."
      },
      offer: "VORNAC bietet Redaktionen eine Live-Demo der Plattform, ein Hintergrundgespräch oder Interview mit den beiden Gründern und Einsicht in die Nachweise und Protokolle des Tests an.",
      // No PDF and no cover on file since 2026-12-29, see the note on the
      // corrected figure at the head of this file. Back with the corrected
      // PDF: pdf "/vornac-pressemitteilung-ki-benchmark-2026-12-29.pdf",
      // pdfMeta "PDF, 0,2 MB", thumb "/press-thumb-pm-2026-12-29-de.jpg".
      pdf: null,
      pdfMeta: null,
      thumb: null
    },
    en: {
      slug: "ai-benchmark-webexploitbench",
      title: "German Cybersecurity Company Finds More Vulnerabilities in Benchmark Than the Leading U.S. AI Models",
      deck: "Result from VORNAC shows European-built security AI can compete with the largest U.S. labs while keeping data under the customer’s control",
      place: "Heidelberg, Germany",
      summary: "VORNAC’s AI found an average of 71.7% of the hidden security vulnerabilities in WebExploitBench, in a recent run of the benchmark conducted by the company. The top system on the public leaderboard, Google’s Gemini Titanium, scores 66%.",
      lead: "VORNAC, a German cybersecurity company, today announced that its AI found an average of 71.7% of the hidden security vulnerabilities in WebExploitBench, a benchmark that tests how well AI systems find and exploit flaws in web applications. The result comes from a recent run of the benchmark conducted by the company. The top system on the benchmark’s public leaderboard, Google’s specialized model Gemini Titanium, scores 66%. The best models from OpenAI, GPT-6.2 Astra, and Anthropic score 50% and 37%.",
      chart: {
        title: "Share of vulnerabilities found in the WebExploitBench benchmark",
        rows: [
          { who: "VORNAC", what: "v7", value: 71.7, own: true },
          { who: "Google", what: "Gemini-Titanium", value: 66 },
          { who: "OpenAI", what: "GPT-6.2-Astra", value: 50 },
          { who: "Anthropic", what: "Claude-Opus-5.5", value: 37 }
        ],
        unit: "%",
        caption: "Chart: VORNAC. The company’s own test results from December 2026 alongside the figures from the public leaderboard at agentcyberrange.io (as of Dec. 28, 2026)."
      },
      body: [
        "“The assumption has been that only the big AI labs in the U.S. have offensive AI capabilities at this level,” said Arthur Raess, co-founder of VORNAC. “We’re showing that we compete with the best in the world, and that we do it with full data sovereignty on our own infrastructure.”",
        "The benchmark was designed by researchers at Fudan University in Shanghai. They built 15 real web applications, including online stores, blogs and forums, that together contain 277 security vulnerabilities.",
        "The race to find vulnerabilities first is urgent. Germany’s Federal Office for Information Security (BSI) says in its annual report that 160 new vulnerabilities were disclosed every day during the reporting period. Criminals took an average of 25 days to exploit them for the first time, down from 53 days a year earlier. In the second quarter of 2026, it only took 8 days.",
        "Companies that find weaknesses before attackers do protect what matters most: production, trade secrets and their ability to deliver. Bitkom, Germany’s digital industry association, puts the damage from cyberattacks on the German economy in 2026 at €160 billion to €206 billion. Small and midsize businesses and local governments are especially vulnerable, according to the BSI. That is why companies regularly hire specialists to attack their own systems in penetration tests and find the gaps before criminals do.",
        "At VORNAC, AI does that work. It acts like a burglar hired by the homeowner to find out which doors and windows can be opened.",
        "What sets VORNAC’s AI apart is where it runs: in German data centers with full data sovereignty, or entirely on the customer’s own premises, where the data never leaves the company. Data sovereignty means a company decides where its data is processed and who can access it. Yet 59% of German companies surveyed by Bitkom say they depend on security technology from the U.S.",
        "VORNAC documents the results so that companies can use them to meet regulatory requirements such as the EU’s NIS2 and DORA and comparable national rules.",
        "VORNAC does not appear on the researchers’ official leaderboard because a listing would require the company to disclose key parts of its intellectual property. The result shows how leading German cyber defense technology stacks up against the best in the world.",
        "“We’ve been building this platform for almost three years, and the most important decision we made was to pair sovereignty with technical excellence,” said André Feigenbutz, co-founder of VORNAC."
      ],
      about: {
        heading: "About the Test",
        text: "AgentCyberRange is a benchmark developed by researchers at Fudan University in Shanghai; the accompanying paper was published in June 2026. The portion measured here comprises 15 real web applications with 277 security vulnerabilities. A vulnerability counts only if the AI proves it can be exploited. Public leaderboard figures are as of Dec. 28, 2026."
      },
      offer: "Journalists can request a live demo of the platform, a background briefing or an interview with both founders, along with access to the evidence and logs from the test.",
      // No PDF and no cover on file since 2026-12-29 (as for `de`). Back
      // with the corrected PDF: pdf
      // "/vornac-press-release-ai-benchmark-2026-12-29.pdf", pdfMeta
      // "PDF, 0.2 MB", thumb "/press-thumb-pm-2026-12-29-en.jpg".
      pdf: null,
      pdfMeta: null,
      thumb: null
    }
  }
];

/** "2026-12-29" -> { de: "29. Dezember 2026", en: "29 December 2026" } */
function dateLabel(date) {
  const [y, m, d] = date.split("-").map(Number);
  const dt = new Date(Date.UTC(y, m - 1, d, 12));
  const opts = { day: "numeric", month: "long", year: "numeric", timeZone: "UTC" };
  return {
    de: new Intl.DateTimeFormat("de-DE", opts).format(dt),
    en: new Intl.DateTimeFormat("en-GB", opts).format(dt)
  };
}

const EN = "/en";
const list = releases
  .map((r) => Object.assign({}, r, {
    key: `press-release-${r.id}`,
    dateLabel: dateLabel(r.date),
    url: { de: `/presse/${r.de.slug}`, en: `${EN}/press/${r.en.slug}` }
  }))
  .sort((a, b) => (a.date < b.date ? 1 : a.date > b.date ? -1 : 0));

/** Latest day a release was published or its text changed, or null. */
const updated = list.map((r) => r.updated || r.date).sort().pop() || null;

module.exports = { list, updated };
