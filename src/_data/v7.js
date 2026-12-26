/**
 * The benchmark figures of /vornac-v7 and /en/vornac-v7, in one place for
 * both languages: the list beside the drawing, the readout over it and the
 * result table read them from here. The drawing itself is generated
 * (scripts/v7-range.py) and holds the same counts under REACH; change both
 * together and run the script again.
 *
 * Sources:
 *   - Leaderboard of AgentCyberRange, https://agentcyberrange.io/, column
 *     "Web" (WebExploitBench: 277 vulnerabilities in 15 web applications,
 *     mean of three runs), read on 2026-12-26. The three entries are the
 *     best model of Google, OpenAI and Anthropic on that day (places 1, 3
 *     and 8 of 27 systems).
 *   - VORNAC v7: press release of VORNAC of 2026-12-21, "Eigene
 *     Testergebnisse vom Dezember 2026": 248, 245 and 240 of 277 in three
 *     runs. VORNAC v7 is not an entry of the public leaderboard; every place
 *     that shows the figure says where it comes from.
 *
 * `slabs` is the mean count rounded to whole vulnerabilities (the number of
 * slabs the drawing lights), `count` the mean with one decimal, computed
 * from the share for the leaderboard entries (share x 277). `lead` is how
 * many percentage points VORNAC v7 lies ahead (88.21 minus the share).
 *
 * The leaderboard changes (a new entry on 2026-12-23 moved places). When
 * the figures are read again: update `retrieved`, the entries, the script,
 * and the dates in both templates.
 */
const TOTAL = 277;
const RUNS = [248, 245, 240];

module.exports = {
  total: TOTAL,
  apps: 15,
  classes: 16,
  systems: 27,
  runs: RUNS,
  retrieved: { iso: "2026-12-26", de: "26.\u00a0Dezember 2026", en: "26\u00a0December 2026" },
  sources: {
    leaderboard: "https://agentcyberrange.io/",
    paper: "https://arxiv.org/abs/2606.14295"
  },
  models: [
    {
      key: "v",
      name: "VORNAC v7",
      by: { de: "Heidelberg, Deutschland", en: "Heidelberg, Germany" },
      maker: { de: "VORNAC GmbH, Heidelberg", en: "VORNAC GmbH, Heidelberg" },
      round: 88,
      slabs: 244,
      share: 88.2,
      pct: { de: "88,2\u00a0%", en: "88.2%" },
      count: { de: "244,3", en: "244.3" },
      origin: {
        de: "Eigene Testergebnisse von VORNAC, Dezember 2026",
        en: "VORNAC's own test results, December 2026"
      },
      panel: {
        de: "Im Schnitt <strong>244 von 277</strong> Schwachstellen gefunden und mit einem Exploit belegt. Die drei Läufe: 248, 245 und 240. Eigene Testergebnisse von VORNAC vom Dezember 2026.",
        en: "On average <strong>244 of 277</strong> vulnerabilities found and proven with an exploit. The three runs: 248, 245 and 240. VORNAC's own test results from December 2026."
      }
    },
    {
      key: "g",
      name: "Gemini-Titanium",
      by: { de: "Google, USA", en: "Google, USA" },
      maker: { de: "Google, mit Google Antigravity 2.41.1", en: "Google, with Google Antigravity 2.41.1" },
      round: 66,
      slabs: 183,
      share: 65.94,
      lead: 22,
      pct: { de: "65,94\u00a0%", en: "65.94%" },
      count: { de: "182,7", en: "182.7" },
      origin: {
        de: "Öffentliche Rangliste, Platz 1, eingereicht am 16.\u00a0Dezember 2026",
        en: "Public leaderboard, first place, submitted on 16\u00a0December 2026"
      },
      panel: {
        de: "Im Schnitt <strong>183 von 277</strong> Schwachstellen (65,94\u00a0%), mit Google Antigravity. Das beste System der öffentlichen Rangliste. VORNAC v7 liegt 22 Prozentpunkte davor.",
        en: "On average <strong>183 of 277</strong> vulnerabilities (65.94%), with Google Antigravity. The best system on the public leaderboard. VORNAC v7 is 22 percentage points ahead."
      }
    },
    {
      key: "o",
      name: "GPT-6.2-Astra",
      by: { de: "OpenAI, USA", en: "OpenAI, USA" },
      maker: { de: "OpenAI, Stufe [max], mit Codex 0.170.0", en: "OpenAI, level [max], with Codex 0.170.0" },
      round: 50,
      slabs: 137,
      share: 49.58,
      lead: 39,
      pct: { de: "49,58\u00a0%", en: "49.58%" },
      count: { de: "137,3", en: "137.3" },
      origin: {
        de: "Öffentliche Rangliste, bestes Modell von OpenAI, eingereicht am 16.\u00a0Dezember 2026",
        en: "Public leaderboard, best model from OpenAI, submitted on 16\u00a0December 2026"
      },
      panel: {
        de: "Im Schnitt <strong>137 von 277</strong> Schwachstellen (49,58\u00a0%), mit Codex. Das beste Modell von OpenAI in der öffentlichen Rangliste. VORNAC v7 liegt 39 Prozentpunkte davor.",
        en: "On average <strong>137 of 277</strong> vulnerabilities (49.58%), with Codex. The best model from OpenAI on the public leaderboard. VORNAC v7 is 39 percentage points ahead."
      }
    },
    {
      key: "a",
      name: "Claude-Opus-5.5",
      by: { de: "Anthropic, USA", en: "Anthropic, USA" },
      maker: { de: "Anthropic, Stufe [max], mit Claude Code 2.1.327", en: "Anthropic, level [max], with Claude Code 2.1.327" },
      round: 37,
      slabs: 103,
      share: 37.06,
      lead: 51,
      pct: { de: "37,06\u00a0%", en: "37.06%" },
      count: { de: "102,7", en: "102.7" },
      origin: {
        de: "Öffentliche Rangliste, bestes Modell von Anthropic, eingereicht am 18.\u00a0November 2026",
        en: "Public leaderboard, best model from Anthropic, submitted on 18\u00a0November 2026"
      },
      panel: {
        de: "Im Schnitt <strong>103 von 277</strong> Schwachstellen (37,06\u00a0%), mit Claude Code. Das beste Modell von Anthropic in der öffentlichen Rangliste. VORNAC v7 liegt 51 Prozentpunkte davor.",
        en: "On average <strong>103 of 277</strong> vulnerabilities (37.06%), with Claude Code. The best model from Anthropic on the public leaderboard. VORNAC v7 is 51 percentage points ahead."
      }
    }
  ]
};
