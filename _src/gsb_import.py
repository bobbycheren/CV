"""Load Greenbrier Street Brief posts from a Substack export.

Substack refuses automated requests from GitHub's servers, so the archive is
filled from the export Substack makes under Settings > Exports: a zip with
posts.csv and one HTML file per post. Run:

    python3 _src/gsb_import.py path/to/export.zip   (or an unpacked folder)

Only published posts are read, and only the posts open to everyone keep
their text. Nothing else in the export (such as the subscriber list) is read.
Each post is saved as _src/gsb/<slug>.json, the same form gsb_archive.py
writes, and build.py turns those into the archive pages.
"""
import csv
import datetime
import io
import json
import os
import sys
import zipfile
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "gsb")
SITE = "https://greenbrierstreetbrief.substack.com"
ET = ZoneInfo("America/New_York")


def reader(src):
    if os.path.isdir(src):
        def read(name):
            p = os.path.join(src, name)
            return open(p, encoding="utf-8").read() if os.path.exists(p) else None
    else:
        z = zipfile.ZipFile(src)
        names = set(z.namelist())

        def read(name):
            return z.read(name).decode("utf-8") if name in names else None
    return read


def main(src):
    read = reader(src)
    rows = list(csv.DictReader(io.StringIO(read("posts.csv"))))
    os.makedirs(OUT, exist_ok=True)
    saved = kept = 0
    for row in rows:
        if row.get("is_published", "").lower() != "true" or not row.get("post_date"):
            continue
        pid = row["post_id"]
        slug = pid.split(".", 1)[1] if "." in pid else pid
        when = datetime.datetime.fromisoformat(row["post_date"].replace("Z", "+00:00"))
        audience = row.get("audience") or "everyone"
        rec = {
            "slug": slug,
            "title": (row.get("title") or "").strip(),
            "subtitle": (row.get("subtitle") or "").strip(),
            "date": when.astimezone(ET).date().isoformat(),
            "updated_at": row["post_date"],
            "url": f"{SITE}/p/{slug}",
            "audience": audience,
            "type": row.get("type") or "newsletter",
        }
        if audience == "everyone":
            body = read(f"posts/{pid}.html")
            if body and body.strip():
                rec["body_html"] = body
                kept += 1
        with open(os.path.join(OUT, slug + ".json"), "w", encoding="utf-8") as f:
            json.dump(rec, f, ensure_ascii=False, indent=1)
        saved += 1
    print(f"{saved} published posts saved, {kept} with full text")


if __name__ == "__main__":
    main(sys.argv[1])
