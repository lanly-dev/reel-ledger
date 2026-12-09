# The Reel Ledger

Static, searchable snapshot of the insta-research fact-check log — every shared
reel/post checked for real-or-not, with verdicts and summaries.

- `index.html` — the whole dashboard (data embedded, no build step, no backend)
- `entries.json` — the entry data the page is built from
- `build.py` — regenerates `index.html` from `entries.json`

Hosted on GitHub Pages from this repo. The live working copy remains the
Reel Ledger app in Muse; this page is re-synced when new entries post.

Live: https://lanly-dev.github.io/reel-ledger/
