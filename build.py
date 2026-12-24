#!/usr/bin/env python3
"""Builds the static League Remote site: one landing page per language plus the legal pages.

Run from anywhere: `python3 build.py`. Output files are written next to this script and
are meant to be committed (GitHub Pages serves them as they are).
"""

import html
import json
import re
from pathlib import Path

from i18n import EN_ONLY, LANGS
from landing_extra import EXTRA

ROOT = Path(__file__).resolve().parent

# Full origin of the live site, e.g. "https://kumanda.example". Leave empty until the domain
# exists: canonical/hreflang tags need absolute URLs, so they are only written when this is set.
SITE_URL = "https://leagueremote.com"

RELEASES = "https://github.com/duhanayan/league-remote-desktop/releases/latest/download"
# Desktop 1.7.3 and later: "LeagueRemote-*" files. Every release also carries the old "Kumanda-*" ones for the
# updater of older desktops; the site links only the new names.
# Windows visitors get the installer; the zip is for the updater.
WINDOWS_URL = f"{RELEASES}/LeagueRemote-Setup.exe"
MAC_URL = f"{RELEASES}/LeagueRemote-macos.zip"
# Store listings: set to the store URL once the app is live; None shows a "coming soon" button.
APP_STORE_URL = "https://apps.apple.com/app/id6844142869"
PLAY_STORE_URL = None
GITHUB_URL = "https://github.com/duhanayan/league-remote-desktop"

# Pairing link in the desktop app's QR code: https://kumanda.site/pair#v=1&hosts=...&key=... (older
# desktops; kumanda.site redirects here, see redirect/) or https://leagueremote.com/pair#...
# With the app installed, iOS (Universal Link) and Android (App Link) open it directly; otherwise
# /pair.html loads and offers the stores. The details sit after "#", so they never reach the server.
APPLE_APP_ID = "Q6W9UH774Z.com.duhanayan.kumanda"
ANDROID_PACKAGE = "com.duhanayan.leagueremote"
# SHA-256 fingerprints ("AB:CD:...", 32 bytes) of the certificates the installed Android app is signed with:
# Play Console → Test and release → App integrity → App signing → "App signing key certificate" (the key Google
# signs store installs with) and "Upload key certificate" (for builds sideloaded from the upload key).
# While this list is empty no assetlinks.json is written and Android falls back to the page, which hands
# the link to the app through an intent:// URL.
ANDROID_CERT_SHA256 = [
    # App signing key certificate (Google Play signs every store and test-track install with it).
    "38:53:88:20:0B:7D:5C:B3:DE:11:BF:E7:FD:F2:C5:0A:A3:05:9D:2F:01:A7:E2:80:FD:39:5D:24:76:4B:DD:CB",
]

# Riot's required legal notice, kept in its original English wording on every page.
RIOT_NOTICE = (
    "League Remote isn't endorsed by Riot Games and doesn't reflect the views or opinions of Riot Games "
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
# The browser's languages are tried in order and the first one the site has wins. English counts
# as one the site has (it is this page), although it is not in `sup`, the list of language folders:
# a visitor with ["en-US", "tr"] stays here instead of being sent to /tr/.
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
var b=t.split('-')[0];return b==='en'||sup.indexOf(b)>=0?b:null}
var ls=navigator.languages||[navigator.language];
for(var i=0;i<ls.length;i++){var p=pick(ls[i]);if(p===null)continue;if(p!=='en')go(p);return}
}catch(e){}})();
</script>"""

# Runs in <head> before anything is drawn: marks JavaScript as available and the visitor's system
# (os-win / os-mac / os-ios / os-android / os-other), so only the matching downloads show.
# iPadOS reports itself as a Mac, so touch support tells the two apart.
PLATFORM_JS = """<script>
(function(){var d=document.documentElement,n=navigator,ua=n.userAgent||'',
p=((n.userAgentData&&n.userAgentData.platform)||n.platform||'').toLowerCase(),os='other';
if(/android/i.test(ua))os='android';
else if(/iphone|ipad|ipod/i.test(ua)||(/mac/.test(p)&&n.maxTouchPoints>1))os='ios';
else if(/^win|windows/.test(p)||/windows/i.test(ua))os='win';
else if(/mac/.test(p))os='mac';
d.className+=' js os-'+os})();
</script>"""

REMEMBER_JS = """<script>
document.querySelectorAll('[data-lang]').forEach(function(a){a.addEventListener('click',function(){
try{localStorage.setItem('kumandaLang',a.getAttribute('data-lang'))}catch(e){}})});
document.addEventListener('click',function(e){document.querySelectorAll('details.langmenu[open]').forEach(function(m){if(!m.contains(e.target))m.open=false})});
document.addEventListener('keydown',function(e){if(e.key==='Escape')document.querySelectorAll('details.langmenu[open]').forEach(function(m){m.open=false;m.querySelector('summary').focus()})});
</script>"""


def esc(s):
    return html.escape(s, quote=True)


def prefix_for(path):
    return "" if path == "" else "../"


def head(t, title, desc, pre, lang_alts="", html_attrs=""):
    return f"""<!doctype html>
<html lang="{t['code']}" dir="{t.get('dir', 'ltr')}"{html_attrs}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="theme-color" content="#070B15">
<meta name="apple-itunes-app" content="app-id=6844142869">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="League Remote">
<meta property="og:image" content="{SITE_URL}/img/og-banner.png?v=2">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="{pre}img/logo.svg" type="image/svg+xml">
<link rel="icon" href="{pre}img/favicon-192.png" sizes="192x192" type="image/png">
<link rel="apple-touch-icon" href="{pre}img/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preload" href="{pre}fonts/Marcellus.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{pre}style.css">
{PLATFORM_JS}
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


def header(t, pre, page="", L=None):
    """Top bar. On the landing page (L given) it links to the page sections; elsewhere just home."""
    home = pre + (t["path"] + "/" if t["path"] else "")
    home = home or "./"
    on_landing = L is not None
    L = L or landing_copy(t)
    links = ""
    if on_landing:
        links = (f'<nav><a href="#features">{esc(L["nav_features"])}</a><a href="#how">{esc(L["nav_how"])}</a>'
                 f'<a href="#safe">{esc(L["nav_safe"])}</a><a href="#faq">{esc(L["nav_faq"])}</a></nav>')
    get = "#get" if on_landing else home + "#get"
    return f"""<header class="nav"><div class="wrap">
<a class="brand" href="{home}"><img src="{pre}img/logo.svg" alt="" width="38" height="38">LEAGUE REMOTE</a>
{links}
{lang_menu(t, pre, page)}
<a class="btn btn-gold btn-sm" href="{get}">{esc(L["get"])}</a>
</div></header>"""


def footer(t, pre):
    home = pre + (t["path"] + "/" if t["path"] else "")
    return f"""<footer class="foot"><div class="wrap">
<a class="brand" href="{home or './'}"><img src="{pre}img/logo.svg" alt="" width="38" height="38">LEAGUE REMOTE</a>
<nav><a href="privacy.html">{esc(t['privacy'])}</a><a href="terms.html">{esc(t['terms'])}</a><a href="support.html">{esc(t['support'])}</a><a href="{GITHUB_URL}">GitHub</a></nav>
<p lang="en" dir="ltr">{esc(RIOT_NOTICE)}</p>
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


_COPY = {}


def landing_copy(t):
    """Landing-page texts for a language (content/landing/<folder>.json, English as fallback)."""
    key = t["path"] or "en"
    if key not in _COPY:
        en = json.loads((ROOT / "content" / "landing" / "en.json").read_text(encoding="utf-8"))
        f = ROOT / "content" / "landing" / f"{key}.json"
        d = dict(en)
        if f.exists():
            d.update(json.loads(f.read_text(encoding="utf-8")))
        d["play_small"], d["pc_far"] = EXTRA.get(key, EXTRA["en"])
        _COPY[key] = d
    return _COPY[key]


def md(s):
    """Copy markup: **bold**, *gold highlight*, \n line break."""
    s = esc(s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"\*([^*]+)\*", r'<em class="g">\1</em>', s)
    return s.replace("\n", "<br>")


def bdi(s):
    """Escape, isolating the native language names so mixed scripts keep their order."""
    s = esc(s)
    for name in ("العربية", "日本語", "English", "Türkçe"):
        s = s.replace(name, f"<bdi>{name}</bdi>")
    return s


def eyebrow(text):
    return f'<span class="eyebrow"><i>{esc(text)}</i></span>'


ICON_ARROW_DOWN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M12 5v14M6 13l6 6 6-6"/></svg>'
STRIP_ICONS = {
    "wifi": '<path d="M2 9a15 15 0 0 1 20 0M5.5 12.5a10 10 0 0 1 13 0M9 16a5 5 0 0 1 6 0"/><circle cx="12" cy="19.5" r="1"/>',
    "menus": '<path d="M4 6h16v10H4zM9 20h6M12 16v4"/>',
    "free": '<path d="M12 3l2.6 5.6 6 .7-4.5 4.1 1.2 6L12 16.5 6.7 19.4l1.2-6L3.4 9.3l6-.7z"/>',
    "lang": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9M12 3C9.5 5.6 8.2 8.6 8.2 12s1.3 6.4 3.8 9"/>',
}


def qr_svg(L):
    svg = (ROOT / "img" / "qr-appstore.svg").read_text(encoding="utf-8").strip()
    return svg.replace('class="segno"', f'role="img" aria-label="{esc(L["qr_alt"])}"', 1)


def pc_block(t, L, pre, note_cls):
    """Desktop download for the visitor's system; phones get links to use on the computer instead."""
    win = f'<a class="btn btn-gold dlwin" href="{WINDOWS_URL}" data-show="win other">{ICON_WINDOWS}{esc(t["win"])}</a>'
    mac = f'<a class="btn btn-gold dlwin" href="{MAC_URL}" data-show="mac">{ICON_APPLE}{esc(t["mac"])}</a>'
    far = (f'<span class="pcfar" data-show="ios android">{esc(L["pc_far"])}'
           f'<span><a href="{WINDOWS_URL}">Windows</a><a href="{MAC_URL}">macOS</a></span></span>')
    also_mac = L["also_for"].replace("{os}", f'<a href="{MAC_URL}">macOS</a>')
    also_win = L["also_for"].replace("{os}", f'<a href="{WINDOWS_URL}">Windows</a>')
    note = (f'<span class="{note_cls}" data-show="win other">{esc_keep(also_mac)}</span>'
            f'<span class="{note_cls}" data-show="mac">{esc_keep(also_win)}</span>')
    return win + mac + far + note


def esc_keep(s):
    """Escape a text that already contains one trusted <a> tag."""
    parts = re.split(r"(<a [^>]+>[^<]*</a>)", s)
    return "".join(p if p.startswith("<a ") else esc(p) for p in parts)


def phone_block(t, L, note_cls):
    badge = (f'<a class="btn s-badge" href="{APP_STORE_URL}">{ICON_APPLE}'
             f'<span class="two"><small>{esc(L["store_small"])}</small><b>App Store</b></span></a>')
    ios = f'<span class="s-qrwrap" data-show="win mac other ios">{badge}<span class="s-qr" tabindex="0" data-show="win mac other">{qr_svg(L)}</span></span>'
    if PLAY_STORE_URL:
        play = (f'<a class="btn s-badge" href="{PLAY_STORE_URL}" data-show="android">{ICON_PLAY}'
                f'<span class="two"><small>Get it on</small><b>Google Play</b></span></a>')
        notes = ""
    else:
        play = (f'<span class="btn s-badge off" role="link" aria-disabled="true" data-show="android">{ICON_PLAY}'
                f'<span class="two"><small>{esc(L["play_small"])}</small><b>Google Play</b></span></span>')
        notes = (f'<span class="{note_cls}" data-show="win mac other"><span class="qrhint">{esc(L["qr_hint"])}</span>{esc(L["android_soon"])}</span>'
                 f'<span class="{note_cls}" data-show="android">{esc(L["android_soon"])}</span>')
    return ios + play + notes


def pair(t, L, pre, id_=""):
    ida = f' id="{id_}"' if id_ else ""
    return f"""<div class="pair2"{ida}>
<div class="pick pc"><span class="lbl"><b><i class="n-d">1</i><i class="n-m">2</i></b>{esc(L["on_pc"])}</span>{pc_block(t, L, pre, "note")}</div>
<span class="plus" aria-hidden="true">+</span>
<div class="pick ph"><span class="lbl"><b><i class="n-d">2</i><i class="n-m">1</i></b>{esc(L["on_phone"])}</span>{phone_block(t, L, "note")}</div>
</div>"""


def scene(name, L, label_key):
    return (f'<div class="stage" data-scene="{name}" role="img" aria-label="{esc(L[label_key])}" '
            f'data-turn="{esc(L["tag_turn"])}" data-selected="{esc(L["tag_selected"])}"></div>')


def structured_data(t, L):
    """schema.org data for search engines: the site name shown above the result, the logo and the app."""
    url = f"{SITE_URL}/{t['path'] + '/' if t['path'] else ''}"
    data = [
        {"@context": "https://schema.org", "@type": "WebSite", "name": "League Remote",
         "alternateName": ["LeagueRemote"], "url": f"{SITE_URL}/"},
        {"@context": "https://schema.org", "@type": "Organization", "name": "League Remote",
         "url": f"{SITE_URL}/", "logo": f"{SITE_URL}/img/og-icon.png"},
        {"@context": "https://schema.org", "@type": "MobileApplication", "name": "League Remote",
         "operatingSystem": "iOS", "applicationCategory": "GameApplication", "inLanguage": t["code"],
         "url": url, "description": L["meta_desc"], "image": f"{SITE_URL}/img/og-icon.png",
         "installUrl": "https://apps.apple.com/app/id6844142869",
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}},
    ]
    body = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return f'<script type="application/ld+json">{body}</script>\n'


def landing(t):
    pre = prefix_for(t["path"])
    L = landing_copy(t)
    canonical = f'<link rel="canonical" href="{SITE_URL}/{t["path"] + "/" if t["path"] else ""}">\n' if SITE_URL else ""
    redirect = redirect_js(t, "")
    strip = "".join(
        f'<div class="it" data-reveal style="--d:{i * .08:.2f}s"><span class="ico"><svg viewBox="0 0 24 24" aria-hidden="true">{STRIP_ICONS[k]}</svg></span>'
        f'<span><b>{esc(L["s_" + k + "_t"])}</b><small>{bdi(L["s_" + k + "_d"])}</small></span></div>'
        for i, k in enumerate(("wifi", "menus", "free", "lang")))
    steps = f"""<div class="step" data-reveal>
<div class="head"><div class="num"><b>1</b></div><h3>{esc(L["st1_t"])}</h3></div>
<p>{esc(L["st1_p"])}</p>
<div class="act">{pc_block(t, L, pre, "sub")}</div>
</div>
<div class="step" data-reveal style="--d:.1s">
<div class="head"><div class="num"><b>2</b></div><h3>{esc(L["st2_t"])}</h3></div>
<p>{esc(L["st2_p"])}</p>
<div class="act">{phone_block(t, L, "sub")}</div>
</div>
<div class="step" data-reveal style="--d:.2s">
<div class="head"><div class="num"><b>3</b></div><h3>{esc(L["st3_t"])}</h3></div>
<p>{esc(L["st3_p"])}</p>
<div class="act"><a class="btn btn-ghost" href="#features">{esc(L["st3_btn"])}{ICON_ARROW_DOWN}</a><span class="sub">{esc(L["st3_sub"])}</span></div>
</div>"""

    def feat(n, name, rev=False):
        lis = "".join(f"<li>{esc(L[f'f{n}_l{i}'])}</li>" for i in (1, 2, 3))
        return f"""<div class="feat{' rev' if rev else ''}">
<div class="txt" data-reveal>{eyebrow(L[f"f{n}_eb"])}<h2>{md(L[f"f{n}_h"])}</h2><p>{esc(L[f"f{n}_p"])}</p><ul>{lis}</ul></div>
{scene(name, L, "stage_" + name).replace('class="stage"', 'class="stage" data-reveal')}
</div>"""

    minis = "".join(
        f'<div class="mini" data-reveal style="--d:{(i - 1) * .08:.2f}s"><div class="shot" style="background-image:url({pre}img/app/{img})"></div>'
        f'<h3>{esc(L[f"m{i}_t"])}</h3><p>{esc(L[f"m{i}_p"])}</p></div>'
        for i, img in enumerate(("06-analysis.jpg", "07-auto-mode.jpg", "02-lobby.jpg", "09-friends.jpg"), 1))
    checks = "".join(f'<div><b>{esc(L[f"c{i}_t"])}</b><small>{esc(L[f"c{i}_p"])}</small></div>' for i in (1, 2, 3, 4))
    faq = "".join(f'<details{" open" if i == 1 else ""}><summary>{esc(L[f"q{i}"])}</summary><p>{esc(L[f"a{i}"])}</p></details>'
                  for i in range(1, 6))
    return f"""{head(t, L['meta_title'], L['meta_desc'], pre, canonical + alternates() + structured_data(t, L), f' data-img="{pre}img/"')}
<body>
{header(t, pre, "", L)}
<main>
<section class="hero">
<div class="art"></div><div class="shade"></div>
<img class="emblem" src="{pre}img/logo.svg" alt="">
<div class="wrap">
<div class="copy">
{eyebrow(L["eyebrow"])}
<h1>{md(L["h1"])}</h1>
<p class="lead">{md(L["lead"])}</p>
{pair(t, L, pre, "get")}
<div class="trust"><span>{esc(L["t_free"])}</span><span>{esc(L["t_noads"])}</span><span>{esc(L["t_noaccount"])}</span><span>{esc(L["t_open"])}</span></div>
</div>
{scene("hero", L, "stage_hero")}
</div>
</section>

<section class="strip"><div class="wrap">{strip}</div></section>

<section class="sec" id="how"><div class="wrap">
<div class="sec-head" data-reveal>{eyebrow(L["how_eb"])}<h2>{md(L["how_h"])}</h2><p>{esc(L["how_p"])}</p></div>
<div class="steps">{steps}</div>
</div></section>

<section id="features"><div class="wrap">
{feat(1, "ready")}
{feat(2, "champ", True)}
{feat(3, "skins")}
<div class="sec-head" data-reveal style="margin-top:80px">{eyebrow(L["more_eb"])}<h2>{md(L["more_h"])}</h2></div>
<div class="grid4">{minis}</div>
</div></section>

<section class="sec" id="safe"><div class="wrap">
<div class="safe" data-reveal>
<div class="shield" aria-hidden="true"><span class="d"></span><span class="d d2"></span><img src="{pre}img/logo.svg" alt=""></div>
<div>{eyebrow(L["safe_eb"])}<h2>{md(L["safe_h"])}</h2><div class="checks">{checks}</div></div>
</div>
</div></section>

<section class="cta">
<div class="art"></div><div class="shade"></div>
<div class="wrap" data-reveal>
<h2>{md(L["cta_h"])}</h2>
<p>{esc(L["cta_p"])}</p>
{pair(t, L, pre)}
</div>
</section>

<section class="sec" id="faq" style="padding-top:110px"><div class="wrap">
<div class="sec-head" data-reveal>{eyebrow(L["faq_eb"])}<h2>{md(L["faq_h"])}</h2></div>
<div class="faq" data-reveal>{faq}</div>
</div></section>
</main>
{footer(t, pre)}
{redirect}<script src="{pre}site.js" defer></script>{REMEMBER_JS}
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
    own = ROOT / "content" / "legal" / (t["path"] or "en") / f"{kind}.md"
    if t["code"] not in ("en", "tr") and own.exists():
        content_lang, md = t["code"].split("-")[0], own.read_text(encoding="utf-8")
    else:
        content_lang, md = legal_markdown(kind, t["code"])
    body = markdown(md).replace(f'href="../{kind}.html"', f'href="../{kind}.html" hreflang="en" data-lang=""')
    note = ""
    if content_lang != t["code"].split("-")[0] and t["code"] != "en":
        note = f'<p class="en-only">{esc(EN_ONLY[t["code"]])}</p>\n'
        body = f'<div lang="en" dir="ltr">{body}</div>'
    title = f'{t[kind]} · League Remote'
    html_page = f"""{head(t, title, title, pre)}
<body>
<div class="page-sub">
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


# The pairing page reads the details from the fragment, drops them from the address bar and
# history, then: Android hands them to the app (intent:// with a fallback to this page without
# details); every system offers "Open League Remote" (kumanda://pair?...) for app versions that don't
# know the https link yet. The texts follow the language chosen on the site or the browser's.
PAIR_JS = """<script>
(function(){
var T=%(texts)s,sup=Object.keys(T);
function pick(t){t=(t||'').toLowerCase();
if(t.indexOf('zh')===0)return /(tw|hk|mo|hant)/.test(t)?'zh-tw':'zh-cn';
if(t.indexOf('es')===0)return(t==='es'||t==='es-es')?'es':'es-419';
if(t.indexOf('pt')===0)return'pt-br';
var b=t.split('-')[0];return sup.indexOf(b)>=0?b:null}
var lang=null;try{lang=localStorage.getItem('kumandaLang')}catch(e){}
if(lang===null||!T[lang||'en']){lang='en';var ls=navigator.languages||[navigator.language];
for(var i=0;i<ls.length;i++){var p=pick(ls[i]);if(p!==null){lang=p;break}}}
var t=T[lang||'en']||T.en;
document.documentElement.lang=t.code;document.documentElement.dir=t.dir;
document.querySelectorAll('[data-t]').forEach(function(el){el.textContent=t[el.getAttribute('data-t')]});
var q=location.hash.replace(/^#/,'');
if(q)try{history.replaceState(null,'',location.pathname)}catch(e){}
var open=document.getElementById('open');
if(!/(^|&)key=/.test(q)){open.hidden=true;return}
open.href='kumanda://pair?'+q;
var ua=navigator.userAgent||'';
// iPhone: the app would have opened this link (Universal Link), so it is not installed: straight to the App Store.
if(/iPhone|iPod/i.test(ua)){location.replace(%(appstore)s);return}
var app=document.querySelector('[data-store=app]'),play=document.querySelector('[data-store=play]');
if(/Android/i.test(ua)){play.parentNode.insertBefore(play,app);
location.replace('intent://pair?'+q+'#Intent;scheme=kumanda;package=%(pkg)s;S.browser_fallback_url='+encodeURIComponent(location.origin+location.pathname)+';end')}
})();
</script>"""


def pair_page():
    """Root /pair.html: landing spot of the desktop app's pairing QR when the phone app is missing."""
    t = LANGS[0]
    texts = {}
    for x in LANGS:
        texts[x["path"] or "en"] = {"code": x["code"], "dir": x.get("dir", "ltr"), "h": x["pair_h"], "p": x["pair_p"],
                                    "open": x["pair_open"], "soon": x["soon"]}
    import json
    js = PAIR_JS % {"texts": json.dumps(texts, ensure_ascii=False), "pkg": ANDROID_PACKAGE,
                    "appstore": json.dumps(APP_STORE_URL)}
    app = store_button(APP_STORE_URL, ICON_APPLE, "App Store", t["soon"]).replace("btn-ghost", "btn-gold").replace('<a ', '<a data-store="app" ', 1).replace('<span ', '<span data-store="app" ', 1)
    play = store_button(PLAY_STORE_URL, ICON_PLAY, "Google Play", t["soon"]).replace('<a ', '<a data-store="play" ', 1).replace('<span ', '<span data-store="play" ', 1)
    page = f"""{head(t, "League Remote", t['pair_p'], "").replace('<meta name="description"', '<meta name="robots" content="noindex">\n<meta name="description"', 1)}
<body>
<div class="page-sub">
<header class="nav"><div class="wrap">
<a class="brand" href="./"><img src="img/logo.svg" alt="" width="38" height="38">LEAGUE REMOTE</a>
</div></header>
<main class="doc pair">
<h1 data-t="h">{esc(t['pair_h'])}</h1>
<p class="lead" data-t="p">{esc(t['pair_p'])}</p>
<div class="dl">
<div class="row">{app}{play}</div>
<div class="row one"><a id="open" class="btn btn-ghost" href="kumanda://pair" data-t="open">{esc(t['pair_open'])}</a></div>
</div>
</main>
{footer(t, "")}
</div>
{js}
</body>
</html>
"""
    (ROOT / "pair.html").write_text(page, encoding="utf-8")


def well_known():
    """Files that let iOS and Android open https://leagueremote.com/pair links in the app."""
    import json
    paths = ["/pair", "/pair/", "/pair.html"]
    aasa = {"applinks": {"details": [{
        "appIDs": [APPLE_APP_ID],
        "components": [{"/": x, "comment": "pairing QR code"} for x in paths],
        "appID": APPLE_APP_ID,
        "paths": paths,
    }]}}
    d = ROOT / ".well-known"
    d.mkdir(exist_ok=True)
    (d / "apple-app-site-association").write_text(json.dumps(aasa, indent=2) + "\n", encoding="utf-8")
    # The kumanda.site redirect Worker serves the same file: phones with app 1.6.0 only trust kumanda.site.
    (ROOT / "redirect" / "aasa.json").write_text(json.dumps(aasa, indent=2) + "\n", encoding="utf-8")
    links = d / "assetlinks.json"
    statements = [{
        "relation": ["delegate_permission/common.handle_all_urls"],
        "target": {"namespace": "android_app", "package_name": ANDROID_PACKAGE,
                   "sha256_cert_fingerprints": ANDROID_CERT_SHA256},
    }] if ANDROID_CERT_SHA256 else []
    if statements:
        links.write_text(json.dumps(statements, indent=2) + "\n", encoding="utf-8")
    elif links.exists():
        links.unlink()
    # Android verifies App Links per domain without following redirects either, and the app also opens
    # kumanda.site/pair: the redirect Worker serves this copy (an empty list = 404 there).
    (ROOT / "redirect" / "assetlinks.json").write_text(json.dumps(statements, indent=2) + "\n", encoding="utf-8")


def main():
    for t in LANGS:
        out = ROOT / t["path"] / "index.html" if t["path"] else ROOT / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(landing(t), encoding="utf-8")
        for kind in ("privacy", "terms", "support"):
            legal(kind, t)
    pair_page()
    well_known()
    if SITE_URL:
        urls = []
        for page in ("", "privacy.html", "terms.html", "support.html"):
            for t in LANGS:
                loc = f'{SITE_URL}/{t["path"] + "/" if t["path"] else ""}{page}'
                urls.append(f"<url><loc>{loc}</loc></url>")
        (ROOT / "sitemap.xml").write_text(
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(urls) + "\n</urlset>\n",
            encoding="utf-8")
        (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n", encoding="utf-8")
    print(f"built {len(LANGS)} languages: landing page + 3 legal pages each")


if __name__ == "__main__":
    main()
