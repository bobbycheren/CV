// video-plays: counts how many times each video on bobbycheren.com starts playing.
// Stores only the video's name, the day (Eastern time) and a count. No IP addresses,
// cookies or other details about the viewer are kept.
//
//   POST /play?v=<video>   called by assets/site.js when a video starts playing
//   GET  /counts[?days=N]  per-video totals, plus per-day counts for the last N days (default 7)

const ALLOWED = new Set(["https://bobbycheren.com", "https://www.bobbycheren.com"]);
const NAME = /^[a-z0-9][a-z0-9._\/-]{0,119}$/;

function today() {
  return new Intl.DateTimeFormat("en-CA", { timeZone: "America/New_York" }).format(new Date());
}

function json(obj) {
  return new Response(JSON.stringify(obj, null, 1), {
    headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store" },
  });
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname === "/play" && request.method === "POST") {
      const origin = request.headers.get("origin") || "";
      const ref = request.headers.get("referer") || "";
      const fromSite = ALLOWED.has(origin) || [...ALLOWED].some((o) => ref.startsWith(o + "/"));
      const v = (url.searchParams.get("v") || "").toLowerCase();
      if (!fromSite || !NAME.test(v)) return new Response(null, { status: 204 });
      await env.DB.prepare(
        "INSERT INTO plays (video, day, n) VALUES (?1, ?2, 1) ON CONFLICT (video, day) DO UPDATE SET n = n + 1"
      ).bind(v, today()).run();
      return new Response(null, { status: 204 });
    }
    if (url.pathname === "/counts" && request.method === "GET") {
      const days = Math.min(Math.max(parseInt(url.searchParams.get("days") || "7", 10) || 7, 1), 366);
      const since = new Intl.DateTimeFormat("en-CA", { timeZone: "America/New_York" })
        .format(new Date(Date.now() - (days - 1) * 86400000));
      const totals = await env.DB.prepare(
        "SELECT video, SUM(n) AS plays FROM plays GROUP BY video ORDER BY plays DESC"
      ).all();
      const byDay = await env.DB.prepare(
        "SELECT day, video, n AS plays FROM plays WHERE day >= ?1 ORDER BY day DESC, plays DESC"
      ).bind(since).all();
      return json({ today: today(), totals: totals.results, by_day: byDay.results });
    }
    return new Response("Not found", { status: 404 });
  },
};
