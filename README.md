# League Remote website

Static site for League Remote (formerly Kumanda), the League of Legends phone remote. Served as-is by GitHub Pages.

## Layout

- `index.html` (English) and one folder per language (`tr/`, `de/`, …), each with the landing page and
  `privacy.html`, `terms.html`, `support.html`. All generated.
- Legal pages come from `content/*.md` (English, then a Turkish part after a `---` line) and, for the
  other 20 languages, from `content/legal/<language>/*.md`. A language without its own file shows the
  English text with a short "English only" note.
- The language picked in the menu is saved in `localStorage` (`kumandaLang`); pages in the root folder
  forward to it, or to the browser's language on a first visit.
- `style.css`, `img/`, `fonts/` (Inter and Marcellus, subset to woff2, SIL OFL; licenses alongside).

## Editing

1. Change copy in `content/landing/<language>.json` (landing page), `i18n.py` (shared strings) or
   `content/*.md` and `content/legal/` (legal pages). A change to a legal page goes into every language.
2. Run `python3 build.py` and commit the generated files.

The product name is "League Remote" in every language, and from desktop 1.7.3 on in file names too
(`League Remote.exe`, `League Remote.app`, `LeagueRemote-Setup.exe`). "Kumanda" stays only in technical
names: `KUMANDA_*` variables, the `kumanda://` scheme, the bundle id and the `kumandaLang` storage key. Releases
still carry `Kumanda-*.zip` for the updater of older desktops; the site never links them.

`build.py` also holds the download links, the store links (`None` shows "coming soon") and
`SITE_URL`, which turns on canonical and hreflang tags once the domain is set.

`content/privacy.md` is a copy of `docs/PRIVACY.md` from league-remote-desktop; keep them in sync.

## Domains

The site is served at **leagueremote.com** (`CNAME`). The old domain **kumanda.site** is a Cloudflare
Worker (`redirect/`) that sends every page to the same path on leagueremote.com with a 301, but serves
`/.well-known/apple-app-site-association` itself: Apple fetches that file without following redirects,
and phone app 1.6.0 and desktop QR codes from 1.6.4 and earlier only know kumanda.site. `build.py`
writes the same file to `redirect/aasa.json`. Android's App Link file works the same way:
`/.well-known/assetlinks.json` is written from `ANDROID_CERT_SHA256` in `build.py` (the Play app signing
certificate; with an empty list no file is published) and copied to `redirect/assetlinks.json` for
kumanda.site, so redeploy the Worker whenever the list changes.

Deploy the redirect from `redirect/` with `npx wrangler deploy` after deleting the GitHub Pages
records of kumanda.site and www.kumanda.site in Cloudflare (the Worker custom domains replace them).
Tests: `deno test` in `redirect/`. `push.kumanda.site` (the push relay) is a separate Worker and stays.
