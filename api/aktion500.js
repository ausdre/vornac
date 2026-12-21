/**
 * Live counter of the campaign "500 kostenlose Pentests"
 * (/gewinnspiel-2026 and /en/gewinnspiel-2026). Brief of 2026-12-22: the
 * count goes down with every submitted form, starts at 424 of 500, and at 0
 * the pages accept no more registrations.
 *
 * The site itself is static, so the count lives in a Redis store that is
 * reached over its REST API (Upstash, connected to the Vercel project; the
 * integration sets the environment variables read below). Without the store
 * this function answers 503 and the pages fall back to the number they were
 * built with.
 *
 *   GET  /api/aktion500   current count
 *   POST /api/aktion500   one registration was sent: count one place
 *
 * The count is: places taken before the counter started (`vergeben` in
 * src/_data/aktion500.js, the start value) plus the registrations counted
 * here. The registrations themselves go from the browser to Formspree, as
 * before; this function only counts. Formspree stays the record of who
 * registered: if the two ever differ, set the key below in the store by hand.
 *
 * Each environment counts for itself (production, preview, development), so
 * that a test on a preview deployment takes no place from the campaign.
 *
 * A POST is only counted when it comes from a page of the same host, and one
 * address counts at most LIMIT registrations per hour. The address is kept
 * as a salted hash for that hour and nowhere else.
 */
const crypto = require("crypto");
const aktion = require("../src/_data/aktion500.js");

const STORE_URL = process.env.KV_REST_API_URL || process.env.UPSTASH_REDIS_REST_URL || "";
const STORE_TOKEN = process.env.KV_REST_API_TOKEN || process.env.UPSTASH_REDIS_REST_TOKEN || "";
const ENV = process.env.VERCEL_ENV || "development";
const KEY = `aktion500:${ENV}:registrierungen`;
const LIMIT = 5;
const WINDOW_SECONDS = 3600;

async function store(commands) {
  const response = await fetch(`${STORE_URL.replace(/\/$/, "")}/pipeline`, {
    method: "POST",
    headers: { Authorization: `Bearer ${STORE_TOKEN}`, "Content-Type": "application/json" },
    body: JSON.stringify(commands)
  });
  if (!response.ok) throw new Error(`store answered ${response.status}`);
  const results = await response.json();
  return results.map(function (entry) {
    if (entry.error) throw new Error(entry.error);
    return entry.result;
  });
}

function state(registrierungen, extra) {
  const vergeben = Math.max(0, Math.min(aktion.total, aktion.vergeben + (Number(registrierungen) || 0)));
  return Object.assign({ total: aktion.total, vergeben: vergeben, frei: aktion.total - vergeben, beendet: vergeben >= aktion.total }, extra);
}

function send(res, status, body, cache) {
  res.setHeader("Content-Type", "application/json; charset=utf-8");
  res.setHeader("Cache-Control", cache || "no-store");
  res.setHeader("X-Robots-Tag", "noindex, nofollow");
  res.statusCode = status;
  res.end(JSON.stringify(body));
}

function sameHost(req) {
  const origin = req.headers.origin;
  const host = req.headers["x-forwarded-host"] || req.headers.host;
  if (!origin || !host) return false;
  try { return new URL(origin).host === host; } catch (e) { return false; }
}

module.exports = async function handler(req, res) {
  if (req.method !== "GET" && req.method !== "POST") {
    res.setHeader("Allow", "GET, POST");
    return send(res, 405, { error: "method not allowed" });
  }
  if (!STORE_URL || !STORE_TOKEN) {
    // No store connected: the pages keep the number they were built with.
    return send(res, 503, state(0, { live: false }));
  }

  try {
    if (req.method === "GET") {
      const [registrierungen] = await store([["GET", KEY]]);
      // A few seconds at the CDN keep the store quiet under load; the check
      // right before a submit asks with `?t=` and always gets a fresh count.
      const fresh = /[?&]t=/.test(req.url || "");
      return send(res, 200, state(registrierungen, { live: true }), fresh ? "no-store" : "public, max-age=0, s-maxage=3");
    }

    if (!sameHost(req)) return send(res, 403, { error: "forbidden" });

    const address = String(req.headers["x-forwarded-for"] || "").split(",")[0].trim() || "unknown";
    const hash = crypto.createHash("sha256").update(`${address}|${STORE_TOKEN.slice(0, 16)}`).digest("hex").slice(0, 32);
    const limitKey = `aktion500:${ENV}:limit:${hash}`;
    const [, seen] = await store([["SET", limitKey, "0", "EX", String(WINDOW_SECONDS), "NX"], ["INCR", limitKey]]);
    if (Number(seen) > LIMIT) {
      const [registrierungen] = await store([["GET", KEY]]);
      return send(res, 200, state(registrierungen, { live: true, gezaehlt: false }));
    }

    const [registrierungen] = await store([["INCR", KEY]]);
    if (aktion.vergeben + Number(registrierungen) > aktion.total) {
      // All places were gone already: take the count back, nothing is counted.
      await store([["DECR", KEY]]);
      return send(res, 200, state(aktion.total, { live: true, gezaehlt: false }));
    }
    return send(res, 200, state(registrierungen, { live: true, gezaehlt: true }));
  } catch (error) {
    console.error("aktion500:", error && error.message);
    return send(res, 503, state(0, { live: false }));
  }
};
