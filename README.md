# bobbycheren.com

Personal site of Robert D. (Bobby) Cheren, built as plain static pages for GitHub Pages.

- Content lives in `_src/cv.json` (public entries from the CV Master Record) and `_src/extras.json` (bio, links, document map).
- `python3 _src/covers.py` renders the cover thumbnails in `assets/covers/` (needs poppler and Pillow).
- `python3 _src/build.py` writes the pages, `sitemap.xml` and `robots.txt`.
- The Opportunity Engine page is `_src/opportunity-engine/body.html`, with its styles in `assets/opportunity-engine.css`.
- Filed copies of briefs and comments are in `pdf/`.

## Search and AI crawlers

`python3 _src/build.py` also writes a page for every document (`documents/`), `sitemap.xml` (with cover images), `robots.txt` (open to all crawlers, AI crawlers named), `llms.txt` and `llms-full.txt`. After a build, `python3 _src/pdfmeta.py` sets the title, author, subject and keywords inside each PDF.
