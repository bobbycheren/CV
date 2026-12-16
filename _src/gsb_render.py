"""Clean a Substack post's body HTML for the full-text pages on this site.

clean(body_html) returns (html, markdown, word_count). Only plain article
structure survives: paragraphs, headings, lists, quotes, links, emphasis,
images with their captions, tables and footnotes. Subscribe buttons, share
widgets, forms, scripts and embeds are dropped; an embedded video or post
becomes a plain link to it. Standard library only.
"""
import html as H
import re
from html.parser import HTMLParser

KEEP = {"p", "h2", "h3", "h4", "h5", "h6", "blockquote", "ul", "ol", "li", "a", "em", "strong", "br", "hr",
        "figure", "figcaption", "img", "sup", "sub", "code", "pre", "table", "thead", "tbody", "tr", "th", "td"}
RENAME = {"i": "em", "b": "strong", "h1": "h2"}
DROP = {"script", "style", "form", "button", "svg", "noscript", "input", "select", "textarea", "source", "video", "audio"}
DROP_CLASS = ("subscription-widget", "subscribe-widget", "button-wrapper", "captioned-button", "share",
              "image-link-expand", "restack", "post-ufi", "digest-post-embed", "paywall", "community-chat")
VOID = {"br", "hr", "img", "source", "input"}


class Node:
    def __init__(self, tag, attrs=None, parent=None):
        self.tag, self.attrs, self.parent, self.kids = tag, attrs or {}, parent, []


class Tree(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("root")
        self.cur = self.root
        self.skip = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls = a.get("class") or ""
        if self.skip:
            if tag not in VOID:
                self.skip += 1
            return
        if tag == "iframe":
            src = a.get("src") or ""
            if src.startswith("http"):
                m = re.search(r"youtube(?:-nocookie)?\.com/embed/([\w-]+)", src)
                if m:
                    src = "https://www.youtube.com/watch?v=" + m.group(1)
                n = Node("embed", {"href": src}, self.cur)
                self.cur.kids.append(n)
            self.skip = 1
            return
        if tag in DROP or any(c in cls for c in DROP_CLASS):
            if tag not in VOID:
                self.skip = 1
            return
        n = Node(RENAME.get(tag, tag), a, self.cur)
        self.cur.kids.append(n)
        if tag not in VOID:
            self.cur = n

    def handle_endtag(self, tag):
        if self.skip:
            self.skip -= 1
            return
        tag = RENAME.get(tag, tag)
        n = self.cur
        while n is not self.root and n.tag != tag:
            n = n.parent
        if n is not self.root:
            self.cur = n.parent

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID and not self.skip:
            self.handle_endtag(tag)

    def handle_data(self, data):
        if not self.skip and data:
            self.cur.kids.append(data)


def esc(s):
    return H.escape(s, quote=True)


def safe_href(h):
    h = (h or "").strip()
    return h if re.match(r"^(https?:|mailto:|#)", h) else ""


def to_html(n):
    out = []
    for k in n.kids:
        if isinstance(k, str):
            out.append(esc(k))
            continue
        inner = to_html(k)
        t = k.tag
        if t == "embed":
            label = "Watch the video" if "youtube.com" in k.attrs["href"] else "Open the embedded item"
            out.append(f'<p class="embed"><a href="{esc(k.attrs["href"])}">{label}</a></p>')
        elif t == "img":
            src = k.attrs.get("src") or ""
            if src.startswith("https://"):
                out.append(f'<img src="{esc(src)}" alt="{esc(k.attrs.get("alt") or "")}" loading="lazy" decoding="async">')
        elif t == "a":
            href = safe_href(k.attrs.get("href"))
            if k.attrs.get("id", "").startswith("footnote"):
                out.append(f'<a id="{esc(k.attrs["id"])}" href="{esc(href)}">{inner}</a>' if href else inner)
            else:
                out.append(f'<a href="{esc(href)}">{inner}</a>' if href else inner)
        elif t in ("br", "hr"):
            out.append(f"<{t}>")
        elif t in KEEP:
            idattr = f' id="{esc(k.attrs["id"])}"' if k.attrs.get("id", "").startswith("footnote") else ""
            if t in ("p", "li", "figcaption", "h2", "h3", "h4", "h5", "h6") and not inner.strip():
                continue
            out.append(f"<{t}{idattr}>{inner}</{t}>")
        else:  # div, span, picture and other wrappers: keep what is inside
            cls = (k.attrs.get("class") or "").split()
            if k.tag == "div" and "footnote" in cls:
                out.append(f'<div class="fn">{inner}</div>')
            else:
                out.append(inner)
    return "".join(out)


def text_of(n):
    return "".join(k if isinstance(k, str) else text_of(k) for k in n.kids)


def to_md(n, depth=0):
    out = []
    for k in n.kids:
        if isinstance(k, str):
            out.append(re.sub(r"\s+", " ", k))
            continue
        t = k.tag
        inner = to_md(k, depth + (1 if t in ("ul", "ol") else 0))
        if t == "p":
            out.append("\n\n" + inner.strip() + "\n\n")
        elif t in ("h2", "h3", "h4", "h5", "h6"):
            out.append("\n\n" + "#" * int(t[1]) + " " + inner.strip() + "\n\n")
        elif t == "blockquote":
            body = inner.strip()
            out.append("\n\n" + "\n".join("> " + ln if ln.strip() else ">" for ln in body.splitlines()) + "\n\n")
        elif t in ("ul", "ol"):
            items = [c for c in k.kids if not isinstance(c, str) and c.tag == "li"]
            lines = []
            for i, li in enumerate(items, 1):
                mark = f"{i}." if t == "ol" else "-"
                lines.append("  " * depth + f"{mark} " + re.sub(r"\s*\n\s*", " ", to_md(li, depth + 1).strip()))
            out.append("\n\n" + "\n".join(lines) + "\n\n")
        elif t == "li":
            out.append(inner)
        elif t == "a":
            href = safe_href(k.attrs.get("href"))
            only_img = all(isinstance(c, str) and not c.strip() or (not isinstance(c, str) and c.tag in ("img", "div", "picture", "span")) for c in k.kids) and "Image:" in inner
            if "footnote-number" in (k.attrs.get("class") or ""):
                out.append(inner.strip() + ". ")
            elif href.startswith("#footnote"):
                out.append(f"[{inner.strip()}]")
            elif only_img or href.startswith("#"):
                out.append(inner)
            else:
                out.append(f"[{inner.strip()}]({href})" if href and inner.strip() else inner)
        elif t == "em":
            out.append(f"*{inner.strip()}*" if inner.strip() else "")
        elif t == "strong":
            out.append(f"**{inner.strip()}**" if inner.strip() else "")
        elif t == "br":
            out.append("  \n")
        elif t == "hr":
            out.append("\n\n---\n\n")
        elif t == "img":
            alt = (k.attrs.get("alt") or "").strip()
            if alt:
                out.append(f"\n\n[Image: {alt}]\n\n")
        elif t == "figcaption":
            out.append(f"\n\n*{inner.strip()}*\n\n" if inner.strip() else "")
        elif t == "embed":
            label = "Video" if "youtube.com" in k.attrs["href"] else "Embedded item"
            out.append(f"\n\n[{label}]({k.attrs['href']})\n\n")
        elif t in ("tr",):
            cells = [re.sub(r"\s+", " ", to_md(c).strip()) for c in k.kids if not isinstance(c, str)]
            out.append("\n| " + " | ".join(cells) + " |")
        elif t == "table":
            out.append("\n\n" + inner.strip() + "\n\n")
        elif t == "div" and "footnote" in (k.attrs.get("class") or "").split():
            out.append("\n\n" + re.sub(r"\s*\n\s*", " ", inner.strip()) + "\n\n")
        else:
            out.append(inner)
    return "".join(out)


def clean(body_html):
    tr = Tree()
    tr.feed(body_html or "")
    tr.close()
    h = to_html(tr.root)
    md = re.sub(r"[ \t]+\n", "\n", to_md(tr.root))
    md = re.sub(r"\n[ \t]+", "\n", md)
    md = re.sub(r"\n{3,}", "\n\n", md).strip() + "\n"
    words = len(re.findall(r"\b\w+\b", text_of(tr.root)))
    return h, md, words
