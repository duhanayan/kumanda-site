# Kumanda website

Static site for Kumanda, the League of Legends phone remote. Served as-is by GitHub Pages.

## Layout

- `index.html` (English) and one folder per language (`tr/`, `de/`, …), each with the landing page and
  `privacy.html`, `terms.html`, `support.html`. All generated.
- Legal pages come from `content/*.md` (English, then a Turkish part after a `---` line). Other
  languages show the English text with a short "English only" note.
- The language picked in the menu is saved in `localStorage` (`kumandaLang`); pages in the root folder
  forward to it, or to the browser's language on a first visit.
- `style.css`, `img/`, `fonts/` (Inter and Marcellus, subset to woff2, SIL OFL; licenses alongside).

## Editing

1. Change copy in `i18n.py` (landing page, every language) or `content/*.md` (legal pages).
2. Run `python3 build.py` and commit the generated files.

`build.py` also holds the download links, the store links (`None` shows "coming soon") and
`SITE_URL`, which turns on canonical and hreflang tags once the domain is set.

`content/privacy.md` is a copy of `docs/PRIVACY.md` from kumanda-server; keep them in sync.
