/**
 * Terms for the free pentest of the campaign "500 kostenlose Pentests"
 * (section "Teilnahmebedingungen" on /gewinnspiel-2026 and /en/gewinnspiel-2026).
 *
 * `de` is the text as VORNAC supplied it on 2026-12-18, word for word: do not
 * reword it, replace it as a whole when a new version arrives. The paragraph
 * numbers "(1)", "(2)" come from the template (position in `absaetze`).
 *
 * `en` is a translation by the implementation for readers of the English
 * page, not reviewed. The English page says that the German text applies.
 *
 * The text calls the document the company signs "Freigabeerklärung"; the
 * whole page uses that word (decision of 2026-12-18), English "test
 * authorization". The text governs the pentest, not the campaign: the
 * templates say so in the line above § 1.
 */
module.exports = {
  de: [
    {
      titel: "§ 1 Vertragsgegenstand",
      absaetze: [
        "Die VORNAC GmbH (nachfolgend „VORNAC”) erbringt gegenüber dem begünstigten Unternehmen (nachfolgend „Kunde”) einen Penetrationstest nach Maßgabe der nachstehenden Bedingungen.",
        "Gegenstand des Penetrationstests ist ausschließlich eine einzelne Anwendung, die öffentlich über das Internet erreichbar ist (nachfolgend „Testobjekt”). Als Testobjekt kommen insbesondere Webanwendungen, eigenständige Programmierschnittstellen (API) sowie Backend-Systeme mobiler Anwendungen in Betracht.",
        "Vom Leistungsumfang ausgeschlossen sind Systeme in internen Netzwerken, über ein Virtual Private Network (VPN) angebundene Ressourcen sowie Ziele, deren Erreichbarkeit eine vorherige Freigabe von IP-Adressen voraussetzt."
      ]
    },
    {
      titel: "§ 2 Abgrenzung des Testobjekts",
      absaetze: [
        "Das Testobjekt muss eine logische Einheit bilden. Eine logische Einheit liegt insbesondere vor bei einer Webanwendung einschließlich der ihr funktional zugehörigen Schnittstellen unter einer Hauptdomain.",
        "Mehrere voneinander unabhängige Anwendungen, Subdomains mit eigenständiger Funktion sowie vollständige IP-Adressbereiche gelten nicht als einzelnes Testobjekt im Sinne dieser Bedingungen und sind nicht Bestandteil der Leistung."
      ]
    },
    {
      titel: "§ 3 Art und Umfang der Prüfung",
      absaetze: [
        "Der Penetrationstest wird als Blackbox-Test durchgeführt. VORNAC werden hierfür weder Zugangsdaten noch Quellcode oder sonstige interne Informationen zur Verfügung gestellt.",
        "Die Prüfung erfolgt aus der Perspektive eines externen Angreifers, dem ausschließlich öffentlich zugängliche Informationen vorliegen.",
        "Nicht Gegenstand der Leistung sind Lasttests, Denial-of-Service-Angriffe, Maßnahmen des Social Engineering sowie physische Sicherheitsprüfungen."
      ]
    },
    {
      titel: "§ 4 Autorisierung durch den Kunden",
      absaetze: [
        "Voraussetzung für die Durchführung des Penetrationstests ist eine schriftliche Freigabeerklärung des Kunden. Die Freigabeerklärung ist von einer zur Vertretung des Kunden berechtigten Person zu unterzeichnen, insbesondere von einem Mitglied der Geschäftsführung, einer Person mit Prokura oder einer Person, deren Bevollmächtigung nachgewiesen ist.",
        "Mit der Freigabeerklärung versichert der Kunde, dass er über sämtliche erforderlichen Rechte am Testobjekt verfügt und der Durchführung des Penetrationstests zustimmt.",
        "Wird das Testobjekt bei einem Hosting- oder Cloud-Anbieter betrieben, obliegt es dem Kunden, vor Testbeginn sicherzustellen, dass die Nutzungsbedingungen des jeweiligen Anbieters die Durchführung von Sicherheitstests zulassen.",
        "Liegt keine vollständige und ordnungsgemäß unterzeichnete Freigabeerklärung vor, ist VORNAC nicht zur Durchführung des Penetrationstests verpflichtet."
      ]
    },
    {
      titel: "§ 5 Vertraulichkeit und Datenverarbeitung",
      absaetze: [
        "VORNAC behandelt sämtliche im Rahmen des Penetrationstests gewonnenen Erkenntnisse und Ergebnisse vertraulich.",
        "Die Verarbeitung aller Daten erfolgt ausschließlich in der Bundesrepublik Deutschland auf der eigenen Infrastruktur von VORNAC."
      ]
    }
  ],

  en: [
    {
      titel: "§ 1 Subject matter",
      absaetze: [
        "VORNAC GmbH (hereinafter \"VORNAC\") performs a penetration test for the beneficiary company (hereinafter \"Customer\") in accordance with the following conditions.",
        "The subject of the penetration test is exclusively a single application that is publicly reachable over the internet (hereinafter \"Test Object\"). Test Objects may in particular be web applications, standalone application programming interfaces (APIs) and backend systems of mobile applications.",
        "Excluded from the scope of the service are systems in internal networks, resources connected through a virtual private network (VPN) and targets that can only be reached after IP addresses have been cleared in advance."
      ]
    },
    {
      titel: "§ 2 Delimitation of the Test Object",
      absaetze: [
        "The Test Object must form a logical unit. A logical unit exists in particular in the case of a web application including the interfaces that functionally belong to it under one main domain.",
        "Several applications that are independent of one another, subdomains with a function of their own and complete IP address ranges do not count as a single Test Object within the meaning of these conditions and are not part of the service."
      ]
    },
    {
      titel: "§ 3 Type and scope of the test",
      absaetze: [
        "The penetration test is carried out as a black-box test. For this purpose VORNAC is given neither access credentials nor source code nor other internal information.",
        "The test is carried out from the perspective of an external attacker who has only publicly available information.",
        "Load tests, denial-of-service attacks, social engineering measures and physical security tests are not part of the service."
      ]
    },
    {
      titel: "§ 4 Authorization by the Customer",
      absaetze: [
        "The penetration test requires a written test authorization (Freigabeerklärung) from the Customer. The test authorization must be signed by a person entitled to represent the Customer, in particular a member of the management, a person holding a Prokura (general commercial power of attorney under German law) or a person whose authorization has been evidenced.",
        "With the test authorization the Customer warrants that it holds all necessary rights to the Test Object and consents to the penetration test being carried out.",
        "If the Test Object is operated with a hosting or cloud provider, it is for the Customer to ensure before the test begins that the terms of use of that provider permit security tests.",
        "If no complete and duly signed test authorization has been provided, VORNAC is not obliged to carry out the penetration test."
      ]
    },
    {
      titel: "§ 5 Confidentiality and data processing",
      absaetze: [
        "VORNAC treats all findings and results obtained in the course of the penetration test as confidential.",
        "All data is processed exclusively in the Federal Republic of Germany on VORNAC's own infrastructure."
      ]
    }
  ]
};
