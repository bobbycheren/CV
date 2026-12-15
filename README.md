# bobbycheren.com

Personal site of Robert D. (Bobby) Cheren, built as plain static pages for GitHub Pages.

- Content lives in `_src/cv.json` (public entries from the CV Master Record) and `_src/extras.json` (bio, links, document map).
- `python3 _src/covers.py` renders the cover thumbnails in `assets/covers/` (needs poppler and Pillow).
- `python3 _src/build.py` writes the pages, `sitemap.xml` and `robots.txt`.
- Filed copies of briefs and comments are in `pdf/`.
