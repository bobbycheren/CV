// Cloudflare Worker "gsb-feed": every two hours it reads the Greenbrier Street
// Brief feed on Substack and saves any new post as _src/gsb/<slug>.json in the
// CV repository. That commit starts the repository's "Greenbrier Street Brief
// archive" workflow, which rebuilds the site. Substack refuses GitHub's
// servers, which is why the reading happens here.
//
// Secret GITHUB_TOKEN: a fine-grained GitHub token for bobbycheren/CV only,
// with Contents read and write. Without it the Worker only records whether the
// feed answered (KV key "last_check").
const SITE = "https://greenbrierstreetbrief.substack.com";
const UA = "bobbycheren.com archive (+https://bobbycheren.com/)";
const REPO = "bobbycheren/CV";
const DIR = "_src/gsb";
const RECENT_DAYS = 3; // re-check posts this new for edits

const ENT = { "&lt;": "<", "&gt;": ">", "&quot;": '"', "&#39;": "'", "&apos;": "'", "&amp;": "&" };
function unent(s) {
  return s.replace(/&#(\d+);/g, (_, n) => String.fromCodePoint(+n))
          .replace(/&#x([0-9a-f]+);/gi, (_, n) => String.fromCodePoint(parseInt(n, 16)))
          .replace(/&(lt|gt|quot|#39|apos|amp);/g, m => ENT[m]);
}
function tag(xml, name) {
  const m = xml.match(new RegExp(`<${name}(?:\\s[^>]*)?>([\\s\\S]*?)</${name}>`));
  if (!m) return "";
  const v = m[1].trim();
  const c = v.match(/^<!\[CDATA\[([\s\S]*?)\]\]>$/);
  return c ? c[1] : unent(v);
}
function etDate(d) {
  return new Intl.DateTimeFormat("en-CA", { timeZone: "America/New_York", year: "numeric", month: "2-digit", day: "2-digit" }).format(d);
}
function b64(str) {
  const bytes = new TextEncoder().encode(str);
  let bin = "";
  for (let i = 0; i < bytes.length; i += 0x8000) bin += String.fromCharCode(...bytes.subarray(i, i + 0x8000));
  return btoa(bin);
}
function unb64(s) {
  const bin = atob(s.replace(/\n/g, ""));
  return new TextDecoder().decode(Uint8Array.from(bin, c => c.charCodeAt(0)));
}

// Substack's archive list (JSON) is tried first. The RSS feed is the fallback:
// Substack started answering the feed with HTTP 429 from Cloudflare in Dec 2026.
async function archivePosts() {
  const r = await fetch(`${SITE}/api/v1/archive?sort=new&offset=0&limit=12`, { headers: { "User-Agent": UA, "Accept": "application/json" } });
  if (!r.ok) throw new Error(`archive answered HTTP ${r.status}`);
  const list = await r.json();
  return (Array.isArray(list) ? list : []).filter(j => j.slug).map(j => ({
    slug: j.slug, link: j.canonical_url || `${SITE}/p/${j.slug}`, title: j.title || "", subtitle: j.subtitle || "",
    pub: j.post_date || "", body: "" }));
}

async function rssPosts() {
  const r = await fetch(`${SITE}/feed`, { headers: { "User-Agent": UA, "Accept": "application/rss+xml, application/xml" } });
  if (!r.ok) throw new Error(`feed answered HTTP ${r.status}`);
  const xml = await r.text();
  return [...xml.matchAll(/<item>([\s\S]*?)<\/item>/g)].map(m => {
    const it = m[1];
    const link = tag(it, "link");
    const slug = (link.match(/\/p\/([^/?#]+)/) || [])[1];
    return { slug, link, title: tag(it, "title"), subtitle: tag(it, "description"),
             pub: tag(it, "pubDate"), body: tag(it, "content:encoded") };
  }).filter(p => p.slug);
}

async function feedPosts() {
  try { return await archivePosts(); }
  catch (e) {
    try { return await rssPosts(); }
    catch (e2) { throw new Error(`${e.message}; ${e2.message}`); }
  }
}

async function record(p, apiOnly) {
  let rec = null;
  try {
    const r = await fetch(`${SITE}/api/v1/posts/${p.slug}`, { headers: { "User-Agent": UA, "Accept": "application/json" } });
    if (r.ok) {
      const j = await r.json();
      const when = new Date(j.post_date || p.pub);
      rec = { slug: p.slug, title: (j.title || p.title).trim(), subtitle: (j.subtitle || "").trim(),
              date: etDate(when), updated_at: j.updated_at || j.post_date || when.toISOString(),
              url: `${SITE}/p/${p.slug}`, audience: j.audience || "everyone", type: j.type || "newsletter" };
      if (rec.audience === "everyone" && j.body_html) rec.body_html = j.body_html;
    }
  } catch (e) { /* fall back to the feed */ }
  if (!rec && !p.body) return null; // no copy of the post yet; try again next run
  if (!rec && apiOnly) return null; // edits are taken only from the post itself, so the feed's copy can't flip it back
  if (!rec) {
    const when = new Date(p.pub);
    rec = { slug: p.slug, title: p.title.trim(), subtitle: p.subtitle.trim(), date: etDate(when),
            updated_at: when.toISOString(), url: `${SITE}/p/${p.slug}`, audience: "everyone", type: "newsletter" };
    if (p.body) rec.body_html = p.body;
  }
  return rec;
}

async function gh(env, path, init = {}) {
  const r = await fetch(`https://api.github.com/repos/${REPO}/${path}`, { ...init, headers: {
    "Authorization": `Bearer ${env.GITHUB_TOKEN}`, "Accept": "application/vnd.github+json",
    "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "bobbycheren-gsb-feed", ...(init.headers || {}) } });
  if (!r.ok && r.status !== 404) throw new Error(`GitHub ${path}: HTTP ${r.status} ${(await r.text()).slice(0, 200)}`);
  return r.status === 404 ? null : r.json();
}

async function run(env) {
  const out = { at: new Date().toISOString() };
  try {
    const posts = await feedPosts();
    out.feed = `ok, ${posts.length} posts, newest: ${posts[0] ? posts[0].title : "none"}`;
    if (!env.GITHUB_TOKEN) { out.github = "no token yet"; return out; }
    const have = new Map(((await gh(env, `contents/${DIR}?ref=main`)) || []).map(f => [f.name.replace(/\.json$/, ""), f.sha]));
    const cutoff = Date.now() - RECENT_DAYS * 864e5;
    out.added = []; out.updated = [];
    for (const p of posts) {
      const isNew = !have.has(p.slug);
      if (!isNew && new Date(p.pub).getTime() < cutoff) continue;
      const rec = await record(p, !isNew);
      if (!rec) continue;
      const text = JSON.stringify(rec, null, 1);
      let sha;
      if (!isNew) {
        const cur = await gh(env, `contents/${DIR}/${p.slug}.json?ref=main`);
        if (!cur) continue;
        const old = JSON.parse(unb64(cur.content));
        const norm = x => String(x || "").replace(/<[^>]*>/g, " ").replace(/&[a-z#0-9]+;/gi, " ").replace(/\s+/g, " ").trim();
        if (norm(old.body_html) === norm(rec.body_html) && norm(old.title) === norm(rec.title) && norm(old.subtitle) === norm(rec.subtitle)) continue;
        sha = cur.sha;
      }
      await gh(env, `contents/${DIR}/${p.slug}.json`, { method: "PUT", body: JSON.stringify({
        message: `Brief archive: ${isNew ? "add" : "update"} “${rec.title}”`, content: b64(text), branch: "main", ...(sha ? { sha } : {}) }) });
      (isNew ? out.added : out.updated).push(p.slug);
    }
  } catch (e) {
    out.error = String(e && e.message || e);
  }
  return out;
}

export default {
  async scheduled(event, env, ctx) {
    const out = await run(env);
    if (env.STATE) await env.STATE.put("last_check", JSON.stringify(out));
    console.log(JSON.stringify(out));
  },
};
