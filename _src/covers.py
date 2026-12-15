"""Render page 1 of each document to a small WebP cover in assets/covers/.

Run from the repository root:  python3 _src/covers.py [extra_sources.json]
Needs pdftoppm (poppler) and Pillow. Covers already made are kept.
extra_sources.json maps an entry id to a PDF outside the repository, for
documents the site links to elsewhere (the journal copies of the articles).
"""
import json, os, subprocess, sys, tempfile
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ex = json.load(open(os.path.join(ROOT, "_src", "extras.json")))
extra = json.load(open(sys.argv[1])) if len(sys.argv) > 1 else {}
out_dir = os.path.join(ROOT, "assets", "covers")
os.makedirs(out_dir, exist_ok=True)

sources = {}
for key, links in ex["links"].items():
    for l in links:
        h = l["href"]
        if h.endswith(".pdf") and not h.startswith("http") and "/outcomes/" not in h:
            sources.setdefault(key, os.path.join(ROOT, h.split("../")[-1]))
            break
sources.update(extra)

made = 0
for key, pdf in sorted(sources.items()):
    out = os.path.join(out_dir, key + ".webp")
    if os.path.exists(out):
        continue
    with tempfile.TemporaryDirectory() as td:
        subprocess.run(["pdftoppm", "-f", "1", "-l", "1", "-png", "-scale-to", "520", pdf,
                        os.path.join(td, "p")], check=True)
        png = [f for f in os.listdir(td) if f.endswith(".png")][0]
        im = Image.open(os.path.join(td, png)).convert("RGB")
        w = 320
        im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        im.save(out, "WEBP", quality=62, method=6)
        made += 1
print("covers made:", made, "total:", len(os.listdir(out_dir)))
