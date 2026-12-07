#!/usr/bin/env python3
"""Builds the static Kumanda site: one landing page per language plus the legal pages.

Run from anywhere: `python3 build.py`. Output files are written next to this script and
are meant to be committed (GitHub Pages serves them as they are).
"""

import html
import re
from pathlib import Path

from i18n import EN_ONLY, LANGS

ROOT = Path(__file__).resolve().parent

# Full origin of the live site, e.g. "https://kumanda.example". Leave empty until the domain
# exists: canonical/hreflang tags need absolute URLs, so they are only written when this is set.
SITE_URL = "https://kumanda.site"

RELEASES = "https://github.com/duhanayan/kumanda-server/releases/latest/download"
WINDOWS_URL = f"{RELEASES}/Kumanda-windows.zip"
MAC_URL = f"{RELEASES}/Kumanda-macos.zip"
# Store listings: set to the store URL once the app is live; None shows a "coming soon" button.
APP_STORE_URL = None
PLAY_STORE_URL = None
GITHUB_URL = "https://github.com/duhanayan/kumanda-server"

# Riot's required legal notice, kept in its original English wording on every page.
RIOT_NOTICE = (
    "Kumanda isn't endorsed by Riot Games and doesn't reflect the views or opinions of Riot Games "
    "or anyone officially involved in producing or managing Riot Games properties. Riot Games, and "
    "all associated properties are trademarks or registered trademarks of Riot Games, Inc."
)

ICON_WINDOWS = ('<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M3 5.6l7.4-1v7H3z'
                'M11.4 4.5L21 3.2v8.4h-9.6zM3 12.4h7.4v7L3 18.4zM11.4 12.4H21v8.4l-9.6-1.3z"/></svg>')
ICON_APPLE = ('<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M16.37 12.6c-.02-2.3 '
              '1.88-3.4 1.97-3.46-1.07-1.57-2.74-1.78-3.33-1.8-1.42-.14-2.77.83-3.49.83-.72 0-1.83-.81-3.01-.79'
              '-1.55.02-2.98.9-3.78 2.29-1.61 2.8-.41 6.94 1.16 9.21.77 1.11 1.68 2.36 2.88 2.31 1.16-.05 1.59-.75 '
              '2.99-.75 1.4 0 1.79.75 3.01.72 1.24-.02 2.03-1.13 2.79-2.25.88-1.29 1.24-2.53 1.26-2.6-.03-.01-2.42'
              '-.93-2.45-3.71zM14.08 5.85c.64-.77 1.07-1.85.95-2.92-.92.04-2.03.61-2.69 1.38-.59.68-1.11 1.77-.97 '
              '2.82 1.02.08 2.07-.52 2.71-1.28z"/></svg>')
ICON_PLAY = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" '
             'aria-hidden="true"><path d="M5 3.6v16.8c0 .6.6.9 1.1.6l14.2-8.4c.5-.3.5-1 0-1.3L6.1 3c-.5-.3-1.1 0'
             '-1.1.6zM5.3 3.3l9.6 9.6M5.3 20.7l9.6-9.6"/></svg>')
ICON_GLOBE = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true">'
              '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9'
              'M12 3C9.5 5.6 8.2 8.6 8.2 12s1.3 6.4 3.8 9"/></svg>')

# Root-folder (English) pages only: sends the visitor to the language chosen earlier in the
# language menu, or, if none was chosen yet, to the browser's language. %(page)s is the file
# name of the current page ("" for the landing page), so /privacy.html goes to /de/privacy.html.
REDIRECT_JS = """<script>
(function(){try{
var sup=%(sup)s,page=%(page)s;
function go(p){if(p&&sup.indexOf(p)>=0)location.replace(p+'/'+page)}
var s=localStorage.getItem('kumandaLang');
if(s!==null){go(s);return}
function pick(t){t=(t||'').toLowerCase();
if(t.indexOf('zh')===0)return /(tw|hk|mo|hant)/.test(t)?'zh-tw':'zh-cn';
if(t.indexOf('es')===0)return(t==='es'||t==='es-es')?'es':'es-419';
if(t.indexOf('pt')===0)return'pt-br';
var b=t.split('-')[0];return sup.indexOf(b)>=0?b:null}
var ls=navigator.languages||[navigator.language];
for(var i=0;i<ls.length;i++){var p=pick(ls[i]);if(p===null)continue;if(p!=='en')go(p);return}
}catch(e){}})();
</script>"""

# Download buttons sit two per row at equal width; when any label would not fit on one line,
# every button goes full width (one per row) so they all stay the same size.
FIT_JS = """<script>
(function(){var dl=document.querySelector('.dl');if(!dl)return;
function fit(){dl.classList.remove('stack');
var over=[].some.call(dl.querySelectorAll('.btn'),function(b){return b.scrollWidth>b.clientWidth+1});
if(over)dl.classList.add('stack')}
fit();if(document.fonts)document.fonts.ready.then(fit);
var t;addEventListener('resize',function(){cancelAnimationFrame(t);t=requestAnimationFrame(fit)})})();
</script>"""

# On a Windows or Mac computer, that system's download comes first and stays gold; the other one
# turns into a plain button. Phones, tablets (iPadOS reports itself as a Mac, so touch is checked),
# Linux and visitors without JavaScript keep both gold.
OS_JS = """<script>
(function(){var w=document.querySelector('[data-os=win]'),m=document.querySelector('[data-os=mac]');if(!w||!m)return;
var p=((navigator.userAgentData&&navigator.userAgentData.platform)||navigator.platform||navigator.userAgent||'').toLowerCase();
var os=/^win|windows/.test(p)?'win':(/mac/.test(p)&&!(navigator.maxTouchPoints>1))?'mac':null;
if(!os)return;var main=os==='win'?w:m,other=os==='win'?m:w;
other.classList.remove('btn-gold');other.classList.add('btn-ghost');
main.parentNode.insertBefore(main,main.parentNode.firstChild)})();
</script>"""

REMEMBER_JS = """<script>
document.querySelectorAll('[data-lang]').forEach(function(a){a.addEventListener('click',function(){
try{localStorage.setItem('kumandaLang',a.getAttribute('data-lang'))}catch(e){}})});
</script>"""


def esc(s):
    return html.escape(s, quote=True)


def prefix_for(path):
    return "" if path == "" else "../"


def head(t, title, desc, pre, lang_alts=""):
    return f"""<!doctype html>
<html lang="{t['code']}" dir="{t.get('dir', 'ltr')}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="theme-color" content="#0B1220">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="website">
<meta property="og:image" content="{SITE_URL}/img/og-icon.png">
<link rel="icon" href="{pre}img/favicon-32.png" sizes="32x32">
<link rel="apple-touch-icon" href="{pre}img/apple-touch-icon.png">
<link rel="preload" href="{pre}fonts/Marcellus.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{pre}style.css">
<script>document.documentElement.className+=" js"</script>
{lang_alts}</head>"""


def redirect_js(t, page):
    if t["path"]:
        return ""
    sup = repr([x["path"] for x in LANGS if x["path"]]).replace("'", '"')
    return REDIRECT_JS % {"sup": sup, "page": '"%s"' % page}


def lang_menu(current, pre, page=""):
    items = []
    for t in LANGS:
        href = pre + (t["path"] + "/" if t["path"] else "") + page
        cur = ' aria-current="true"' if t is current else ""
        items.append(f'<li><a href="{href or "./"}" lang="{t["code"]}" hreflang="{t["code"]}" '
                     f'data-lang="{t["path"]}"{cur}>{esc(t["name"])}</a></li>')
    return (f'<details class="langmenu"><summary aria-label="{esc(current["lang"])}">{ICON_GLOBE}'
            f'<span>{esc(current["name"])}</span></summary><ul>{"".join(items)}</ul></details>')


def header(t, pre, page=""):
    home = pre + (t["path"] + "/" if t["path"] else "")
    return f"""<header class="top">
<a class="brand" href="{home or './'}"><img src="{pre}img/logo.svg" alt="" width="40" height="40"><span>KUMANDA</span></a>
{lang_menu(t, pre, page)}
</header>"""


def footer(t, pre):
    return f"""<footer class="foot"><div class="in">
<p lang="en" dir="ltr">{esc(RIOT_NOTICE)}</p>
<nav><a href="privacy.html">{esc(t['privacy'])}</a><a href="terms.html">{esc(t['terms'])}</a><a href="support.html">{esc(t['support'])}</a><a href="{pre}code-signing.html" lang="en">Code signing</a><a href="{GITHUB_URL}">GitHub</a></nav>
</div></footer>"""


def store_button(url, icon, label, soon):
    if url:
        return f'<a class="btn btn-ghost" href="{url}">{icon}{label}</a>'
    return f'<span class="btn btn-ghost" role="link" aria-disabled="true">{icon}{label}</span>'


def alternates():
    if not SITE_URL:
        return ""
    out = []
    for t in LANGS:
        out.append(f'<link rel="alternate" hreflang="{t["code"]}" href="{SITE_URL}/{t["path"] + "/" if t["path"] else ""}">')
    out.append(f'<link rel="alternate" hreflang="x-default" href="{SITE_URL}/">')
    return "\n".join(out) + "\n"


def landing(t):
    pre = prefix_for(t["path"])
    steps = []
    for i, key in enumerate(("s1", "s2", "s3"), 1):
        bar = '<span class="bar"></span>' if i < 3 else ""
        steps.append(f'<li><span class="mark"><span class="dia"><b>{i}</b></span>{bar}</span>'
                     f'<span class="txt">{esc(t[key])}</span></li>')
    canonical = f'<link rel="canonical" href="{SITE_URL}/{t["path"] + "/" if t["path"] else ""}">\n' if SITE_URL else ""
    redirect = redirect_js(t, "")
    return f"""{head(t, "Kumanda", t['lead'], pre, canonical + alternates())}
<body>
<div class="page">
{header(t, pre)}
<main class="hero">
<div class="copy">
<div>
<h1>{esc(t['h1a'])}<br><em>{esc(t['h1b'])}</em></h1>
<p class="lead">{esc(t['lead'])}</p>
</div>
<ol class="steps">{''.join(steps)}</ol>
<div class="dl">
<div class="row">
<a class="btn btn-gold" data-os="win" href="{WINDOWS_URL}">{ICON_WINDOWS}{esc(t['win'])}</a>
<a class="btn btn-gold" data-os="mac" href="{MAC_URL}">{ICON_APPLE}{esc(t['mac'])}</a>
</div>
<div class="row">
{store_button(APP_STORE_URL, ICON_APPLE, 'App Store', t['soon'])}
{store_button(PLAY_STORE_URL, ICON_PLAY, 'Google Play', t['soon'])}
</div>
<p class="sign" lang="en" dir="ltr">Windows code signing: free certificate from <a href="https://signpath.io">SignPath.io</a>, provided by <a href="https://signpath.org">SignPath Foundation</a> (application in progress). <a href="{pre}code-signing.html">Code signing policy</a></p>
</div>
</div>
<div class="phones">
<img class="back" src="{pre}img/ready-check.jpg" alt="{esc(t['alt_ready'])}" width="560" height="1212">
<img class="front" src="{pre}img/champ-select.jpg" alt="{esc(t['alt_champ'])}" width="560" height="1212">
</div>
</main>
{footer(t, pre)}
</div>
{redirect}{OS_JS}{FIT_JS}{REMEMBER_JS}
</body>
</html>
"""


# --- minimal Markdown for the legal pages (headings, paragraphs, lists, rules, inline marks) ---

def inline(s):
    s = esc(s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", s)
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', s)
    s = re.sub(r"&lt;(https?://[^&]+)&gt;", r'<a href="\1">\1</a>', s)
    return s


def slug(text):
    text = re.sub(r"[^\w\s-]", "", text.lower(), flags=re.UNICODE)
    return re.sub(r"\s+", "-", text.strip())


def markdown(md):
    out, para = [], []
    items = []  # [text, [sub items]]
    kind = [None]  # "ul" or "ol"

    def flush():
        if para:
            out.append(f"<p>{inline(' '.join(para))}</p>")
            para.clear()
        if items:
            lis = []
            for text, subs in items:
                sub = "<ul>" + "".join(f"<li>{inline(x)}</li>" for x in subs) + "</ul>" if subs else ""
                lis.append(f"<li>{inline(text)}{sub}</li>")
            out.append(f"<{kind[0]}>" + "".join(lis) + f"</{kind[0]}>")
            items.clear()

    for line in md.splitlines():
        s = line.strip()
        indented = line.startswith("  ")
        m = re.match(r"^(#{1,3})\s+(.*)$", s)
        ol = re.match(r"^\d+\.\s+(.*)$", s)
        if m:
            flush()
            n, text = len(m.group(1)), m.group(2)
            out.append(f'<h{n} id="{slug(text)}">{inline(text)}</h{n}>')
        elif s == "---":
            flush()
            out.append("<hr>")
        elif s.startswith("- ") and indented and items:
            items[-1][1].append(s[2:])
        elif (s.startswith("- ") or ol) and not indented:
            new_kind = "ol" if ol else "ul"
            if para or (items and kind[0] != new_kind):
                flush()
            kind[0] = new_kind
            items.append([ol.group(1) if ol else s[2:], []])
        elif not s:
            flush()
        elif items and indented:
            target = items[-1][1] if items[-1][1] else None
            if target:
                target[-1] += " " + s
            else:
                items[-1][0] += " " + s
        else:
            para.append(s)
    flush()
    return "\n".join(out)


LEGAL_TR_TITLES = {"privacy": "Gizlilik Politikası", "terms": "Kullanım Şartları", "support": "Destek"}


def legal_markdown(kind, lang_code):
    """English or Turkish part of content/<kind>.md (the file holds both, split by a '---' line)."""
    src = (ROOT / "content" / f"{kind}.md").read_text(encoding="utf-8")
    en, _, tr = src.partition("\n---\n")
    en_lines = [ln for ln in en.splitlines() if not ln.startswith(("A Turkish translation", "A Turkish version"))]
    if lang_code != "tr":
        return "en", "\n".join(en_lines)
    date = re.search(r"Effective date: \*\*([^*]+)\*\*", en)
    lines = [f"# {LEGAL_TR_TITLES[kind]}", ""]
    if date:
        lines += [f"Yürürlük tarihi: **{date.group(1)}**", ""]
    skipped_title = False
    for ln in tr.splitlines():
        if not skipped_title and ln.startswith("## "):
            skipped_title = True
            continue
        if ln.startswith("*Turkish translation of"):
            continue
        lines.append(ln[1:] if ln.startswith("### ") else ln)
    return "tr", "\n".join(lines)


def legal(kind, t):
    pre = prefix_for(t["path"])
    page = f"{kind}.html"
    content_lang, md = legal_markdown(kind, t["code"])
    body = markdown(md)
    note = ""
    if content_lang != t["code"].split("-")[0] and t["code"] != "en":
        note = f'<p class="en-only">{esc(EN_ONLY[t["code"]])}</p>\n'
        body = f'<div lang="en" dir="ltr">{body}</div>'
    title = f'{t[kind]} — Kumanda'
    html_page = f"""{head(t, title, title, pre)}
<body>
<div class="page">
{header(t, pre, page)}
<main class="doc">
{note}{body}
</main>
{footer(t, pre)}
</div>
{redirect_js(t, page)}{REMEMBER_JS}
</body>
</html>
"""
    out = ROOT / t["path"] / page if t["path"] else ROOT / page
    out.write_text(html_page, encoding="utf-8")


def code_signing():
    """English-only code signing policy page at the site root (linked from every language)."""
    t = LANGS[0]
    title = "Code signing policy — Kumanda"
    body = markdown((ROOT / "content" / "code-signing.md").read_text(encoding="utf-8"))
    html_page = f"""{head(t, title, title, "")}
<body>
<div class="page">
{header(t, "")}
<main class="doc">
{body}
</main>
{footer(t, "")}
</div>
{REMEMBER_JS}
</body>
</html>
"""
    (ROOT / "code-signing.html").write_text(html_page, encoding="utf-8")


def main():
    for t in LANGS:
        out = ROOT / t["path"] / "index.html" if t["path"] else ROOT / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(landing(t), encoding="utf-8")
        for kind in ("privacy", "terms", "support"):
            legal(kind, t)
    code_signing()
    if SITE_URL:
        urls = []
        for page in ("", "privacy.html", "terms.html", "support.html"):
            for t in LANGS:
                loc = f'{SITE_URL}/{t["path"] + "/" if t["path"] else ""}{page}'
                urls.append(f"<url><loc>{loc}</loc></url>")
        urls.append(f"<url><loc>{SITE_URL}/code-signing.html</loc></url>")
        (ROOT / "sitemap.xml").write_text(
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(urls) + "\n</urlset>\n",
            encoding="utf-8")
        (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n", encoding="utf-8")
    print(f"built {len(LANGS)} languages: landing page + 3 legal pages each")


if __name__ == "__main__":
    main()
