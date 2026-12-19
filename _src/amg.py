"""Angel Media Group page (angel-media-group/). Linked only from the About page, not the menu."""

PATH = "angel-media-group/"
TITLE = "Angel Media Group"
DESC = "Angel Media Group, the group Bobby Cheren ran during the pandemic to help produce music and television projects with friends from his Shaker Heights basement studio."

NYT = "https://www.nytimes.com/2007/12/21/arts/21cheren.html"
OBIT = "https://www.nysun.com/article/obituaries-mel-cheren-74-disco-pioneer-aids-funder"
MAD_SOLAR = "https://www.complex.com/pop-culture/2020/11/kid-cudi-launches-production-music-management-company-mad-solar"
APPLE = "https://music.apple.com/us/artist/b-landrum/1384184782"
WHATS_UP = "https://music.apple.com/us/album/whats-up/1616586810?i=1616586811"
NYU = "https://findingaids.library.nyu.edu/fales/mss_483"
SPOTIFY = "https://open.spotify.com/artist/5TLc3RfCmzItpHA4hML1hI"

SCRIPT = "angel-media-group/songs-for-summer-episode-one-script.pdf"
SCRIPT_MD = "songs-for-summer-episode-one.md"
X = (100, 550)

def _p(page, y0, y1, xr=X):
    return (xr[0], y0, xr[1], y1, page)

# Script excerpts: crops only, no highlights. Pieces are (x0, y0, x1, y1, page).
EXCERPTS = [
    {"key": "sfs-cover", "pdf": SCRIPT, "page": 1, "dpi": 160, "highlight": [], "pieces": [(150, 200, 462, 372)]},
    {"key": "sfs-rise", "pdf": SCRIPT, "page": 2, "dpi": 160, "highlight": [], "pieces": [_p(2, 118, 507)]},
    {"key": "sfs-destiny", "pdf": SCRIPT, "page": 4, "dpi": 160, "highlight": [], "pieces": [_p(4, 66, 156), _p(4, 518, 621)]},
    {"key": "sfs-gift", "pdf": SCRIPT, "page": 5, "dpi": 160, "highlight": [], "pieces": [_p(5, 420, 565)]},
    {"key": "sfs-take-this-gift", "pdf": SCRIPT, "page": 6, "dpi": 160, "highlight": [], "pieces": [_p(6, 512, 696)]},
    {"key": "sfs-horizons", "pdf": SCRIPT, "page": 9, "dpi": 160, "highlight": [], "pieces": [_p(9, 553, 720)]},
    {"key": "sfs-founding", "pdf": SCRIPT, "page": 14, "dpi": 160, "highlight": [], "pieces": [_p(14, 210, 558)]},
    {"key": "sfs-uncle-mel", "pdf": SCRIPT, "page": 14, "dpi": 160, "highlight": [], "pieces": [_p(14, 563, 722), _p(15, 66, 265)]},
    {"key": "sfs-basement", "pdf": SCRIPT, "page": 15, "dpi": 160, "highlight": [], "pieces": [_p(15, 268, 621)]},
    {"key": "sfs-dreams", "pdf": SCRIPT, "page": 16, "dpi": 160, "highlight": [], "pieces": [_p(16, 262, 429)]},
    {"key": "sfs-thats-hot", "pdf": SCRIPT, "page": 17, "dpi": 160, "highlight": [], "pieces": [_p(17, 92, 140), _p(17, 423, 551)]},
    {"key": "sfs-dj-please", "pdf": SCRIPT, "page": 20, "dpi": 160, "highlight": [], "pieces": [_p(20, 186, 418)]},
    {"key": "sfs-ending", "pdf": SCRIPT, "page": 24, "dpi": 160, "highlight": [], "pieces": [_p(24, 255, 423)]},
]


def fig(key, page, cap):
    return (f'<figure class="xcerpt script"><a href="songs-for-summer-episode-one-script.pdf#page={page}">'
            f'<img src="../assets/amg/{key}.webp" alt="Songs for Summer script excerpt: {cap}" loading="lazy" decoding="async"></a>'
            f'<figcaption>{cap}</figcaption></figure>')


BODY = f"""
<article class="history-page">
<h1>Angel Media Group</h1>
<p class="lede">Angel Media Group was an informal creative production group I organized during the COVID-19 pandemic. Its origins, however, go back to a home recording studio in my parents&rsquo; basement in Shaker Heights, Ohio, where some of my most cherished and longstanding friendships began in high school.</p>
<p>Two decades later, those relationships brought me back into music, a high-profile entertainment transaction and the development of an animated musical television project.</p>

<figure class="amg-logo"><img src="../assets/amg/amg-logo.webp" alt="AMG, Angel Media Group, in yellow letters on black" width="900" height="540" loading="lazy" decoding="async"><figcaption>Brandon Landrum had this logo made for me.</figcaption></figure>
<p>I ran the group, which was never incorporated, while I took a break from practicing law, to help produce and assist the projects we were working on. The name is a nod to Michael Ovitz&rsquo;s AMG.</p>

<h2>The basement</h2>
<p>The studio began in the early days of home recording. My first cousin once removed, Mel Cheren, was in the record business. When he died in 2007, <i>The New York Times</i> ran <a href="{NYT}">his obituary</a>, and <a href="{OBIT}"><i>The New York Sun</i>&rsquo;s</a> described him as &ldquo;a founder of West End Records, a spearhead of disco from the mid-1970s.&rdquo; New York University&rsquo;s Fales Library keeps the <a href="{NYU}">Larry Levan and Mel Cheren Collection on the Paradise Garage</a>, photographs, flyers, clippings and other papers from the club and their work in New York&rsquo;s dance music industry. Mel had given me $1,000 for my bar mitzvah, and then the stock market tanked. To make up for it, he offered to buy me DJ equipment, because at the time I thought I wanted to be a DJ. It came to somewhere between $1,000 and $1,500 of gear.</p>
<p>I only did a couple of paid DJ gigs. But I learned to record sets at home, and that turned out to matter more.</p>
<p>One day at Shaker Heights High School, where I spent my freshman and sophomore years, I met Brandon Landrum and Eric Tolbert in the small auditorium. They had a keyboard and were playing a beat they had made. I invited them to come record it at my house. We made a song that first night, and we got it played at a school dance.</p>
<p>That led to a lot of people making music in my basement: R&amp;B, hip hop and gospel. It was a formative experience, and it gave me great relationships that have lasted.</p>

<h2>Dennis Cummings and Mad Solar</h2>
<p>I represented Dennis Cummings as his lawyer in negotiating the Mad Solar deal, in which he was a partner, while I was at BakerHostetler and after I left. Dennis was part of that basement circle. Kid Cudi is connected to Shaker Heights too, and Dennis later became Kid Cudi&rsquo;s manager. Mad Solar, Kid Cudi and Dennis&rsquo;s production and management company, launched with Bron Studios. <i>Complex</i> covered the launch in <a href="{MAD_SOLAR}">&ldquo;Kid Cudi Launches Production and Music Management Company Mad Solar&rdquo;</a> (Nov. 18, 2020).</p>

<h2>Songs for Summer</h2>
<p>During the pandemic I reconnected with Eric and Brandon. I worked mainly with Brandon, and a little with Eric, on producing pilots for animated, <i>Hamilton</i>-style television shows.</p>
<p>We produced one full-length audio pilot: the first episode of <i>Songs for Summer</i>, an autobiographical show about Brandon. That episode tells the basement story, how we met and made the first song, and it ends with the song playing at the school dance.</p>
<p>Brandon now records as B Landrum. His music is on <a href="{APPLE}">Apple Music</a> and <a href="{SPOTIFY}">Spotify</a>.</p>

<h2>The script</h2>
<p>With Brandon&rsquo;s permission, I&rsquo;m releasing the script for the first episode of <i>Songs for Summer</i> here, for the first time.</p>
{fig("sfs-cover", 1, "The title page.")}
<p>The episode, &ldquo;The Beginning,&rdquo; is told almost entirely in song. It opens on a Sunday morning, with Brandon&rsquo;s mom singing him and his brother out of bed for church. After a sermon on destiny, his grandad gives him a keyboard synthesizer and tells him, in song, to take the gift and share it.</p>
<p>In Act Two, his dad drives the boys to school singing about the horizon. Brandon freezes in front of Destiny, the girl whose locker is next to his, and stumbles through math, history and chemistry. After school he carries the new keyboard to the small auditorium, where he and Eric meet me. I take them back to my house, explain how Mel set me up with the equipment, and we make our first song in the basement.</p>
<p>In Act Three, the song goes around the halls on burned CDs, Dennis calls it hot, and Brandon talks the DJ into playing it at the dance for Destiny. She dances with him, but in the last song she tells him she has to follow the path her family has planned for her. The episode ends with Brandon asking, &ldquo;What do I do now?&rdquo;</p>
<p>Some of my favorite parts:</p>
{fig("sfs-rise", 2, "Act One opens: Mom sings the boys out of bed.")}
{fig("sfs-destiny", 4, "The sermon on destiny, and Brandon&rsquo;s answer.")}
{fig("sfs-gift", 5, "Grandad brings the gift.")}
{fig("sfs-take-this-gift", 6, "Brandon takes the gift.")}
{fig("sfs-horizons", 9, "Dad, on the drive to school.")}
{fig("sfs-founding", 14, "The small auditorium, where we met.")}
{fig("sfs-uncle-mel", 14, "My verse about Mel and the equipment.")}
{fig("sfs-basement", 15, "The basement.")}
{fig("sfs-dreams", 16, "Making the first song.")}
{fig("sfs-thats-hot", 17, "The next day at school, with Dennis.")}
{fig("sfs-dj-please", 20, "The DJ plays it at the dance.")}
<p>The song Brandon sings to Destiny at the dance is &ldquo;What&rsquo;s Up.&rdquo; He released it as a single under the name B Landrum, and you can hear it <a href="{WHATS_UP}">on Apple Music</a>.</p>
<iframe class="music-embed" title="&ldquo;What&rsquo;s Up&rdquo; by B Landrum on Apple Music" loading="lazy" allow="autoplay *; encrypted-media *; fullscreen *; clipboard-write" height="175" sandbox="allow-forms allow-popups allow-same-origin allow-scripts allow-storage-access-by-user-activation allow-top-navigation-by-user-activation" src="https://embed.music.apple.com/us/album/whats-up/1616586810?i=1616586811"></iframe>
{fig("sfs-ending", 24, "How the episode ends.")}
<p class="cta"><a class="button" href="songs-for-summer-episode-one-script.pdf">Read the full script (PDF)</a> <a class="button ghost" href="songs-for-summer/">Read it as a web page</a> <a class="button ghost" href="{SCRIPT_MD}">Full text in Markdown</a></p>
<p>I&rsquo;m not sharing the audio. The pilot was full length, but it didn&rsquo;t have final instrumentation, vocals or mastering, and we don&rsquo;t want to post it. If you&rsquo;re interested in producing <i>Songs for Summer</i>, <a href="mailto:bobbycheren@gmail.com">reach out to me</a> and I&rsquo;ll connect you with Brandon.</p>
<p class="small">&copy; Brandon Landrum. All rights reserved. <i>Songs for Summer</i>, Episode One, &ldquo;The Beginning,&rdquo; written by Brandon Landrum, is posted here with his permission. No part of the script may be reproduced, performed, recorded or adapted without his permission.</p>

<p class="crosslink"><a href="../about/">Back to About</a></p>
</article>
"""


def markdown(root):
    """Full text of the script for AI readers, page by page, with the rights notice."""
    import os, subprocess
    pdf = os.path.join(root, SCRIPT)
    n = int(subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout.split("Pages:")[1].split()[0])
    out = ["---",
           'title: "Songs for Summer, Episode One: The Beginning"',
           "author: Brandon Landrum",
           "rights: \"© Brandon Landrum. All rights reserved. Posted with his permission. No part of the script may be reproduced, performed, recorded or adapted without his permission.\"",
           "pdf: https://bobbycheren.com/" + SCRIPT,
           "page: https://bobbycheren.com/" + PATH,
           "---", "",
           "# Songs for Summer, Episode One: \"The Beginning\"", "",
           "Written by Brandon Landrum. © Brandon Landrum. All rights reserved. Posted on bobbycheren.com with his permission.", "",
           "_Text extracted from the PDF; the PDF is the authoritative copy._", ""]
    for p in range(1, n + 1):
        t = subprocess.run(["pdftotext", "-layout", "-f", str(p), "-l", str(p), pdf, "-"], capture_output=True, text=True).stdout
        t = "\n".join(l.rstrip() for l in t.splitlines()).strip("\n")
        out += [f"## PDF page {p} of {n}", "", "```text", t, "```", ""]
    with open(os.path.join(root, PATH, SCRIPT_MD), "w", encoding="utf-8") as f:
        f.write("\n".join(out))


SCRIPT_PATH = PATH + "songs-for-summer/"
SCRIPT_TITLE = "Songs for Summer, Episode One: “The Beginning”"
SCRIPT_DESC = "The script for the first episode of Songs for Summer, “The Beginning,” written by Brandon Landrum, as a web page. Posted with his permission."
RIGHTS_HTML = ("&copy; Brandon Landrum. All rights reserved. <i>Songs for Summer</i>, Episode One, &ldquo;The Beginning,&rdquo; "
               "written by Brandon Landrum, is posted here with his permission. No part of the script may be reproduced, "
               "performed, recorded or adapted without his permission.")


def _tc(t):
    return " ".join(w if w == "DJ" else w[:1] + w[1:].lower() for w in t.split())


def script_html(root):
    """Screenplay as HTML, classified from the PDF's own text positions."""
    import os, re, subprocess, html as H
    pdf = os.path.join(root, SCRIPT)
    out = subprocess.run(["pdftotext", "-bbox-layout", pdf, "-"], capture_output=True, text=True).stdout
    pages = re.findall(r"<page [^>]*>(.*?)</page>", out, re.S)
    esc = lambda t: H.escape(t, quote=False)
    blocks = []  # (kind, text)
    for pg in pages[1:]:
        rows = {}
        for x0, y0, body in re.findall(r'<line xMin="([\d.]+)" yMin="([\d.]+)"[^>]*>(.*?)</line>', pg, re.S):
            x0, y0 = float(x0), float(y0)
            if y0 > 735:
                continue
            words = [(float(a), H.unescape(w)) for a, w in re.findall(r'<word xMin="([\d.]+)"[^>]*>(.*?)</word>', body)]
            rows.setdefault(round(y0), []).extend(words)
        for y in sorted(rows):
            ws = sorted(rows[y])
            x = ws[0][0]
            text = " ".join(w for _, w in ws).strip()
            if not text:
                continue
            if x > 290 and text.startswith("ACT "):
                kind = "act"
            elif 115 < x < 140:
                kind = "song"
            elif x < 115:
                if re.match(r"(INT|EXT)\.", text):
                    kind = "scene"
                elif text in ("FADE IN:", "FADE OUT."):
                    kind = "trans"
                else:
                    kind = "action"
            elif x >= 245:
                kind = "cue"
            elif x >= 215 and (text.startswith("(") or (blocks and blocks[-1][0] == "paren" and not blocks[-1][1].endswith(")"))):
                kind = "paren"
            else:
                kind = "line"
            if blocks and blocks[-1][0] == kind and kind in ("action", "line", "paren") and y - blocks[-1][2] < 18:
                blocks[-1] = (kind, blocks[-1][1] + " " + text, y)
            else:
                blocks.append((kind, text, y))
    parts, speech = [], []
    def flush():
        if speech:
            parts.append('<div class="sp-speech">' + "".join(speech) + "</div>")
            speech.clear()
    for kind, text, _ in blocks:
        t = esc(text)
        if kind == "cue":
            flush(); speech.append(f'<p class="sp-cue">{t}</p>')
        elif kind == "paren":
            speech.append(f'<p class="sp-paren">{t}</p>')
        elif kind == "line":
            speech.append(f'<p class="sp-line">{t}</p>')
        else:
            flush()
            if kind == "act":
                parts.append(f'<h2 class="sp-act">{_tc(t)}</h2>')
            elif kind == "song":
                parts.append(f'<h3 class="sp-song">{_tc(t)}</h3>')
            elif kind == "scene":
                parts.append(f'<p class="sp-scene">{t}</p>')
            elif kind == "trans":
                parts.append(f'<p class="sp-trans">{t}</p>')
            else:
                parts.append(f'<p class="sp-action">{t}</p>')
    flush()
    head = ('<header class="sp-title"><p class="sp-show">Songs for Summer</p><h1>Episode One: &ldquo;The Beginning&rdquo;</h1>'
            '<p class="sp-by">Written by Brandon Landrum</p></header>')
    nav = ('<p class="sp-links"><a href="../">Angel Media Group</a> &middot; <a href="../songs-for-summer-episode-one-script.pdf">PDF</a> &middot; '
           f'<a href="../{SCRIPT_MD}">Markdown</a></p>')
    foot = f'<p class="sp-rights">{RIGHTS_HTML}</p><p class="crosslink"><a href="../">Back to Angel Media Group</a></p>'
    return '<article class="screenplay">' + head + nav + "\n".join(parts) + foot + "</article>"
