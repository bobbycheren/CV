"""Set title, author, subject and keywords inside each PDF so search engines index them well.

Run after build.py (which writes _src/catalog.json):  python3 _src/pdfmeta.py
Only the PDF's metadata changes; the pages are untouched.
"""
import html
import json
import os
import re

import pikepdf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cat = json.load(open(os.path.join(ROOT, "_src", "catalog.json")))
KEEP = {"/Title", "/Author", "/Subject", "/Keywords", "/Creator", "/Producer", "/CreationDate", "/ModDate"}
KW = "Robert D. Cheren; Bobby Cheren; bobbycheren.com"
for d in cat:
    path = os.path.join(ROOT, d["pdf"])
    cite = html.unescape(re.sub(r"<[^>]+>", "", d["cite"]))
    info = {"/Title": d["title"], "/Subject": f'{d["genre"]}: {cite}', "/Keywords": f'{d["genre"]}; {KW}'}
    if d["genre"] == "Law review article":
        info["/Author"] = "Peter M. Gerhart; Robert D. Cheren" if "Gerhart" in cite else "Robert D. Cheren"
    elif d["genre"] in ("Paper", "Guide"):
        info["/Author"] = "Robert D. Cheren"
    elif d["genre"] in ("Brief", "Regulatory comment"):
        info["/Author"] = "Robert D. Cheren, et al."
    tmp = path + ".tmp"
    with pikepdf.open(path, allow_overwriting_input=True) as pdf:
        # drop law-firm document-management fields and other private extras
        for k in list(pdf.docinfo.keys()):
            if k not in KEEP:
                del pdf.docinfo[k]
        if "/Metadata" in pdf.Root:
            del pdf.Root["/Metadata"]
        for k, v in info.items():
            pdf.docinfo[k] = v
        with pdf.open_metadata(set_pikepdf_as_editor=False) as meta:
            meta.load_from_docinfo(pdf.docinfo)
        pdf.save(tmp, linearize=True)
    os.replace(tmp, path)
print("metadata set on", len(cat), "PDFs")
