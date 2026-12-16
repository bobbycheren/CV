"""Archive Greenbrier Street Brief posts from Substack into _src/gsb/.

Run from the repository root:  python3 _src/gsb_archive.py
Uses only the Python standard library, so it runs as is in a GitHub Action.

For every post on greenbrierstreetbrief.substack.com it saves one JSON file,
_src/gsb/<slug>.json, with the title, subtitle, date, Substack address, who
can read it (everyone or paid subscribers) and, for posts that everyone can
read, the body HTML as Substack serves it. build.py turns those files into the
full-text pages under writing/gsb/ and the Markdown copies under text/gsb/.

Posts already saved are fetched again only when Substack reports a newer
update time or when they are under two weeks old (to pick up edits), so a
scheduled run makes a handful of requests.
Paid-only posts are listed with a link and no text.
"""
import datetime
import json
import os
import sys
import time
import urllib.request
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "_src", "gsb")
SITE = "https://greenbrierstreetbrief.substack.com"
UA = "bobbycheren.com archive (+https://bobbycheren.com/)"


def get(url, tries=4):
    for n in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json, application/xml"})
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read()
        except Exception as e:  # network hiccup or rate limit: wait and retry
            if n == tries - 1:
                raise
            print(f"retrying {url}: {e}", file=sys.stderr)
            time.sleep(5 * (n + 1))


def archive_list():
    """Every post in the publication's archive, newest first."""
    posts, offset = [], 0
    while True:
        batch = json.loads(get(f"{SITE}/api/v1/archive?sort=new&offset={offset}&limit=50"))
        if not batch:
            break
        posts += batch
        offset += len(batch)
        if len(batch) < 50:
            break
        time.sleep(1)
    return posts


def feed_list():
    """Fallback: the RSS feed (about the twenty newest posts)."""
    root = ET.fromstring(get(f"{SITE}/feed"))
    out = []
    for it in root.iter("item"):
        link = it.findtext("link") or ""
        out.append({"slug": link.rstrip("/").rsplit("/", 1)[-1], "title": it.findtext("title"),
                    "canonical_url": link, "post_date": it.findtext("pubDate")})
    return out


def main():
    os.makedirs(OUT, exist_ok=True)
    try:
        listing = archive_list()
    except Exception as e:
        print(f"archive listing failed ({e}); using the RSS feed", file=sys.stderr)
        listing = feed_list()
    changed = 0
    for p in listing:
        slug = p.get("slug")
        if not slug or p.get("type") not in (None, "newsletter", "podcast", "video", "thread"):
            continue
        path = os.path.join(OUT, slug + ".json")
        old = json.load(open(path)) if os.path.exists(path) else None
        stamp = p.get("updated_at") or p.get("post_date")
        recent = (p.get("post_date") or "")[:10] >= (datetime.date.today() - datetime.timedelta(days=14)).isoformat()
        if old and old.get("updated_at") == stamp and not recent:
            continue  # unchanged; posts from the last two weeks are checked again for edits
        time.sleep(1)
        try:
            full = json.loads(get(f"{SITE}/api/v1/posts/{slug}"))
        except Exception as e:
            print(f"skipping {slug}: {e}", file=sys.stderr)
            continue
        audience = full.get("audience") or p.get("audience") or "everyone"
        rec = {
            "slug": slug,
            "title": full.get("title") or p.get("title") or slug,
            "subtitle": full.get("subtitle") or p.get("subtitle") or "",
            "date": (full.get("post_date") or p.get("post_date") or "")[:10],
            "updated_at": stamp,
            "url": full.get("canonical_url") or p.get("canonical_url") or f"{SITE}/p/{slug}",
            "audience": audience,
            "type": full.get("type") or p.get("type") or "newsletter",
            "body_html": full.get("body_html") if audience == "everyone" else None,
        }
        if old == rec:
            continue
        with open(path, "w") as f:
            json.dump(rec, f, ensure_ascii=False, indent=1)
            f.write("\n")
        changed += 1
        print("saved", slug)
    print(f"{changed} posts saved or updated; {len(listing)} in the archive")


if __name__ == "__main__":
    main()
