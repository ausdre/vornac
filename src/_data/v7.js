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
 *     and 8 of 27 systems). Read again on 2026-12-29: the three values and
 *     places are unchanged, the list has 29 entries.
 *   - VORNAC v7: 71.7 % on average, VORNAC's own test results from December
 *     2026 (Arthur, 2026-12-29: "ich habe bereinigte zahlen. unser ergebnis
 *     ist 71,7% NICHT 88%. überarbeite alles."). Until that day the page
 *     showed 88.2 % with the runs 248, 245 and 240 of 277 (press release of
 *     VORNAC of 2026-12-21); those figures are withdrawn, do not bring them
 *     back. The base stays 277 vulnerabilities (Arthur, 2026-12-29: "ja
 *     277 bleibt"). Known are the share and the base, not the counts per
 *     run. VORNAC v7 is not an
 *     entry of the public leaderboard; every place that shows the figure
 *     says where it comes from.
 *
 * `pct` is the share as the page prints it, one decimal for every model
 * (71,7 / 65,9 / 49,6 / 37,1), so VORNAC's figure and the leaderboard's
 * stand at the same precision. `share` is the exact value (the width of the
 * bar). `slabs` is the mean count rounded to whole vulnerabilities (the
 * number of slabs the drawing lights). For all four models it is computed
 * from the share (share x 277: 198.6, 182.7, 137.3, 102.7), which the note
 * under the list says. The texts in `panel` name how many percentage points
 * VORNAC v7 lies ahead (71.7 minus the share: 5.76, 22.12, 34.64).
 *
 * Until 2026-12-26 the page also had a result section (the three runs as
 * figures, a table per model) and a section on the test; Arthur removed
 * both that day, and the fields only they read went with them. The paper
 * behind the benchmark is arXiv 2606.14295 (https://arxiv.org/abs/2606.14295).
 *
 * The leaderboard changes (a new entry on 2026-12-23 moved places). When
 * the figures are read again: update `retrieved`, the entries, the script,
 * and the dates in both templates. VORNAC v7 is 5.76 points ahead of the
 * best entry: if an entry passes 71.7 %, the hero, the teaser on the
 * homepage and the press release no longer hold.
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
      pct: { de: "71,7", en: "71.7" },
      slabs: 199,
      share: 71.7,
      panel: {
        de: "Im Schnitt <strong>199 von 277</strong> Schwachstellen (71,7\u00a0%) gefunden und mit einem Exploit belegt. Eigene Testergebnisse von VORNAC vom Dezember 2026.",
        en: "On average <strong>199 of 277</strong> vulnerabilities (71.7%) found and proven with an exploit. VORNAC's own test results from December 2026."
      }
    },
    {
      key: "g",
      name: "Gemini-Titanium",
      by: { de: "Google, USA", en: "Google, USA" },
      pct: { de: "65,9", en: "65.9" },
      slabs: 183,
      share: 65.94,
      panel: {
        de: "Im Schnitt <strong>183 von 277</strong> Schwachstellen (65,94\u00a0%), mit Google Antigravity. Das beste System der öffentlichen Rangliste. VORNAC v7 liegt knapp 6 Prozentpunkte davor.",
        en: "On average <strong>183 of 277</strong> vulnerabilities (65.94%), with Google Antigravity. The best system on the public leaderboard. VORNAC v7 is just under 6 percentage points ahead."
      }
    },
    {
      key: "o",
      name: "GPT-6.2-Astra",
      by: { de: "OpenAI, USA", en: "OpenAI, USA" },
      pct: { de: "49,6", en: "49.6" },
      slabs: 137,
      share: 49.58,
      panel: {
        de: "Im Schnitt <strong>137 von 277</strong> Schwachstellen (49,58\u00a0%), mit Codex. Das beste Modell von OpenAI in der öffentlichen Rangliste. VORNAC v7 liegt 22 Prozentpunkte davor.",
        en: "On average <strong>137 of 277</strong> vulnerabilities (49.58%), with Codex. The best model from OpenAI on the public leaderboard. VORNAC v7 is 22 percentage points ahead."
      }
    },
    {
      key: "a",
      name: "Claude-Opus-5.5",
      by: { de: "Anthropic, USA", en: "Anthropic, USA" },
      pct: { de: "37,1", en: "37.1" },
      slabs: 103,
      share: 37.06,
      panel: {
        de: "Im Schnitt <strong>103 von 277</strong> Schwachstellen (37,06\u00a0%), mit Claude Code. Das beste Modell von Anthropic in der öffentlichen Rangliste. VORNAC v7 liegt knapp 35 Prozentpunkte davor.",
        en: "On average <strong>103 of 277</strong> vulnerabilities (37.06%), with Claude Code. The best model from Anthropic on the public leaderboard. VORNAC v7 is just under 35 percentage points ahead."
      }
    }
  ]
};
