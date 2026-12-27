/**
 * The benchmark figures of /vornac-v7 and /en/vornac-v7, in one place for
 * both languages: the list beside the drawing and the readout over it read
 * them from here. The drawing itself is generated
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
 * slabs the drawing lights); for the leaderboard entries it is computed
 * from the share (share x 277: 182.7, 137.3, 102.7), which the note under
 * the list says. The texts in `panel` name how many percentage points
 * VORNAC v7 lies ahead (88.21 minus the share).
 *
 * Until 2026-12-26 the page also had a result section (the three runs as
 * figures, a table per model) and a section on the test; Arthur removed
 * both that day, and the fields only they read went with them. The paper
 * behind the benchmark is arXiv 2606.14295 (https://arxiv.org/abs/2606.14295).
 *
 * The leaderboard changes (a new entry on 2026-12-23 moved places). When
 * the figures are read again: update `retrieved`, the entries, the script,
 * and the dates in both templates.
 */
const TOTAL = 277;

module.exports = {
  total: TOTAL,
  retrieved: { iso: "2026-12-26", de: "26.\u00a0Dezember 2026", en: "26\u00a0December 2026" },
  sources: {
    leaderboard: "https://agentcyberrange.io/"
  },
  models: [
    {
      key: "v",
      name: "VORNAC v7",
      // Company and country, like the three models of the leaderboard
      // (Arthur 2026-12-27: "schreib bei und VORNAC, Deutschland"; before:
      // the city).
      by: { de: "VORNAC, Deutschland", en: "VORNAC, Germany" },
      round: 88,
      slabs: 244,
      share: 88.2,
      panel: {
        de: "Im Schnitt <strong>244 von 277</strong> Schwachstellen gefunden und mit einem Exploit belegt. Eigene Testergebnisse von VORNAC vom Dezember 2026.",
        en: "On average <strong>244 of 277</strong> vulnerabilities found and proven with an exploit. VORNAC's own test results from December 2026."
      }
    },
    {
      key: "g",
      name: "Gemini-Titanium",
      by: { de: "Google, USA", en: "Google, USA" },
      round: 66,
      slabs: 183,
      share: 65.94,
      panel: {
        de: "Im Schnitt <strong>183 von 277</strong> Schwachstellen (65,94\u00a0%), mit Google Antigravity. Das beste System der öffentlichen Rangliste. VORNAC v7 liegt 22 Prozentpunkte davor.",
        en: "On average <strong>183 of 277</strong> vulnerabilities (65.94%), with Google Antigravity. The best system on the public leaderboard. VORNAC v7 is 22 percentage points ahead."
      }
    },
    {
      key: "o",
      name: "GPT-6.2-Astra",
      by: { de: "OpenAI, USA", en: "OpenAI, USA" },
      round: 50,
      slabs: 137,
      share: 49.58,
      panel: {
        de: "Im Schnitt <strong>137 von 277</strong> Schwachstellen (49,58\u00a0%), mit Codex. Das beste Modell von OpenAI in der öffentlichen Rangliste. VORNAC v7 liegt 39 Prozentpunkte davor.",
        en: "On average <strong>137 of 277</strong> vulnerabilities (49.58%), with Codex. The best model from OpenAI on the public leaderboard. VORNAC v7 is 39 percentage points ahead."
      }
    },
    {
      key: "a",
      name: "Claude-Opus-5.5",
      by: { de: "Anthropic, USA", en: "Anthropic, USA" },
      round: 37,
      slabs: 103,
      share: 37.06,
      panel: {
        de: "Im Schnitt <strong>103 von 277</strong> Schwachstellen (37,06\u00a0%), mit Claude Code. Das beste Modell von Anthropic in der öffentlichen Rangliste. VORNAC v7 liegt 51 Prozentpunkte davor.",
        en: "On average <strong>103 of 277</strong> vulnerabilities (37.06%), with Claude Code. The best model from Anthropic on the public leaderboard. VORNAC v7 is 51 percentage points ahead."
      }
    }
  ]
};
