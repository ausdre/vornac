/**
 * UI strings by locale.
 *
 * Strings here are pulled from the current EN/DE HTML files verbatim
 * unless a string was demonstrably wrong (e.g. the DE footer "Legal"
 * heading rendering in English on a German page). Those are fixed here
 * and flagged in the migration notes for review.
 */
module.exports = {
  en: {
    htmlLang: "en",
    nav: {
      home: "Home",
      pentesting: "Pentesting",
      otPentesting: "OT Pentesting",
      ctem: "Exposure Management",
      vendorAssessment: "Vendor Assessment",
      bas: "Breach and Attack Simulation",
      industries: "Industries",
      customers: "Customers",
      research: "Research",
      glossary: "Glossary",
      faq: "FAQ",
      wissen: "Knowledge",
      vergleich: "Comparisons",
      about: "About",
      company: "Company",
      careers: "Careers",
      press: "Press",
      bookDemo: "Book Demo",
      contact: "Contact"
    },
    /** URL fragments used in the About dropdown — anchor IDs in /about. */
    aboutAnchors: {
      company: "company",
      careers: "careers"
    },
    /** Anchor IDs on the bilingual /legal page (differ per locale). */
    legalAnchors: {
      imprint: "imprint",
      privacy: "privacy"
    },
    /** Mega-menu section headings (small uppercase labels above each column).
        A heading names the column, not the menu entry: the entry itself, on
        desktop, in the mobile menu and in the footer, always takes its label
        from `nav` above, so the three navigations call a thing by one name
        (decision André, 2026-12-10). Where a heading and an entry mean the
        same thing, they use the same word. */
    navHeadings: {
      pentesting: "Services",
      research: "Research domains",
      industries: "Industries",
      about: "About",
      glossary: "Reference",
      legal: "Legal"
    },
    /** Entries of the Pentesting dropdown (desktop) and group (mobile): the five offers. */
    pentestingNav: [
      { key: "pentesting",        label: "Pentesting" },
      { key: "ot-pentesting",     label: "OT Pentesting" },
      { key: "ctem",              label: "Exposure Management" },
      { key: "vendor-assessment", label: "Vendor Assessment" },
      { key: "bas",               label: "Breach and Attack Simulation" }
    ],
    navOverview: "All industries",
    navResearchHome: "Research index",
    /** Industries shown in the Industries dropdown. `fw` is the regulator/framework
        tag rendered as a small caption next to the link, mirroring /industries. */
    industriesNav: [
      { key: "industries-insurance",               label: "Insurance",              fw: "DORA" },
      { key: "industries-financial-services",      label: "Financial services",     fw: "DORA" },
      { key: "industries-critical-infrastructure", label: "Critical infrastructure", fw: "KRITIS · NIS2" },
      { key: "industries-automotive",              label: "Automotive",             fw: "TISAX" },
      { key: "industries-enterprise",              label: "Enterprise",             fw: "NIS2" }
    ],
    announcement: {
      label: "Announcement",
      tag: "New",
      body: "The 2026 Continuous Validation Methodology Paper is now available.",
      cta: "Read the paper →",
      ctaHref: "/CaseStudy_VORNAC_0526.pdf",
      dismiss: "Dismiss announcement"
    },
    consent: {
      title: "We use cookies",
      body: "We use cookies on our website. Some of them are essential, while others help us improve this website and your experience. You can find more information in our",
      privacy: "Privacy Policy",
      accept: "Accept all",
      decline: "Essential only"
    },
    /** Inline "Book a demo" pill (partials/hero-demo-button.njk). */
    heroDemo: {
      sent: "Request sent",
      error: "That did not go through. Please try again, or write to {email}."
    },
    footer: {
      tagline: "Enterprise-grade autonomous security testing for continuous assurance and compliance.",
      navHeading: "Navigation",
      legalHeading: "Legal",
      legalLinks: {
        privacy: "Privacy Policy",
        imprint: "Imprint",
        security: "Report a vulnerability",
        cookies: "Cookie settings"
      },
      socialsHeading: "Socials",
      socialLinks: {
        linkedin: "LinkedIn",
        gartner: "Gartner Peer Insights"
      },
      copyright: "© 2026 VORNAC GmbH. All rights reserved.",
      langLabel: "Language"
    },
    /** Visible "Stand" line on content pages (partials/page-meta-line.njk). */
    metaLine: {
      updated: "Last updated",
      published: "Published",
      author: "Author"
    },
    a11y: {
      siteHome: "VORNAC home",
      skip: "Skip to content",
      mainNav: "Main navigation",
      menu: "Menu",
      langNav: "Language",
      langNavMenu: "Language (menu)",
      langNavFooter: "Language (footer)",
      langSwitchTo: "Switch to German",
      menuLabel: "Site navigation",
      closeMenu: "Close menu",
      openMenu: "Open menu"
    }
  },

  de: {
    htmlLang: "de",
    nav: {
      home: "Home",
      pentesting: "Pentesting",
      otPentesting: "OT Pentesting",
      ctem: "Exposure Management",
      vendorAssessment: "Vendor Assessment",
      bas: "Breach and Attack Simulation",
      industries: "Industrien",
      customers: "Kunden",
      research: "Research",
      glossary: "Glossar",
      faq: "FAQ",
      wissen: "Wissen",
      vergleich: "Vergleiche",
      about: "Über uns",
      company: "Unternehmen",
      careers: "Karriere",
      press: "Presse",
      bookDemo: "Demo buchen",
      contact: "Kontakt"
    },
    aboutAnchors: {
      company: "unternehmen",
      careers: "karriere"
    },
    legalAnchors: {
      imprint: "impressum",
      privacy: "datenschutz"
    },
    navHeadings: {
      pentesting: "Leistungen",
      research: "Research-Domänen",
      industries: "Industrien",
      about: "Über uns",
      glossary: "Referenz",
      legal: "Rechtliches"
    },
    pentestingNav: [
      { key: "pentesting",        label: "Pentesting" },
      { key: "ot-pentesting",     label: "OT Pentesting" },
      { key: "ctem",              label: "Exposure Management" },
      { key: "vendor-assessment", label: "Vendor Assessment" },
      { key: "bas",               label: "Breach and Attack Simulation" }
    ],
    navOverview: "Alle Industrien",
    navResearchHome: "Research-Übersicht",
    industriesNav: [
      { key: "industries-insurance",               label: "Versicherung",            fw: "DORA" },
      { key: "industries-financial-services",      label: "Finanzdienstleistungen",  fw: "DORA" },
      { key: "industries-critical-infrastructure", label: "Kritische Infrastruktur", fw: "KRITIS · NIS2" },
      { key: "industries-automotive",              label: "Automotive",              fw: "TISAX" },
      { key: "industries-enterprise",              label: "Enterprise",              fw: "NIS2" }
    ],
    announcement: {
      label: "Hinweis",
      tag: "Neu",
      body: "Das Whitepaper zur kontinuierlichen Sicherheitsvalidierung 2026 ist verfügbar.",
      cta: "Whitepaper lesen →",
      ctaHref: "/CaseStudy_VORNAC_0526.pdf",
      dismiss: "Hinweisleiste schließen"
    },
    consent: {
      title: "Wir verwenden Cookies",
      body: "Wir verwenden Cookies auf unserer Website. Einige von ihnen sind essenziell, während andere uns helfen, diese Website und Ihre Erfahrung zu verbessern. Weitere Informationen finden Sie in unserer",
      privacy: "Datenschutzerklärung",
      accept: "Alle akzeptieren",
      decline: "Nur essenzielle Cookies"
    },
    /** Inline "Book a demo" pill (partials/hero-demo-button.njk). */
    heroDemo: {
      sent: "Anfrage gesendet",
      error: "Das hat nicht geklappt. Bitte erneut versuchen oder an {email} schreiben."
    },
    footer: {
      tagline: "Autonome Sicherheitsvalidierung auf Enterprise-Niveau für kontinuierliche Absicherung und Compliance.",
      navHeading: "Navigation",
      // FIX: current DE site renders "Legal" in English. German label is "Rechtliches".
      legalHeading: "Rechtliches",
      legalLinks: {
        privacy: "Datenschutz",
        imprint: "Impressum",
        security: "Schwachstelle melden",
        cookies: "Cookie-Einstellungen"
      },
      socialsHeading: "Social Media",
      socialLinks: {
        linkedin: "LinkedIn",
        gartner: "Gartner Peer Insights"
      },
      copyright: "© 2026 VORNAC GmbH. Alle Rechte vorbehalten.",
      langLabel: "Sprache"
    },
    metaLine: {
      updated: "Stand",
      published: "Veröffentlicht",
      author: "Autor"
    },
    a11y: {
      siteHome: "VORNAC Startseite",
      skip: "Zum Inhalt springen",
      mainNav: "Hauptnavigation",
      menu: "Menü",
      langNav: "Sprache",
      langNavMenu: "Sprache (Menü)",
      langNavFooter: "Sprache (Fußzeile)",
      langSwitchTo: "Auf Englisch wechseln",
      menuLabel: "Seiten-Navigation",
      closeMenu: "Menü schließen",
      openMenu: "Menü öffnen"
    }
  }
};
